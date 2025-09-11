from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt
from langgraph.checkpoint.memory import MemorySaver
from models import ArtworkState, ExhibitionState
from adapters import vcs, llm
from agent_bios import CuratorAgent, CriticAgent


# Initialize agent biographies
curator = CuratorAgent()
critic = CriticAgent()


# ---------------- Shared helpers ----------------
def need_human(state: ArtworkState, agent_bio, custom_message: str = None):
    """Request human review using agent bio configuration"""
    message = agent_bio.get_human_review_prompt()
    if custom_message:
        message = f"{message}\n\nAdditional notes: {custom_message}"

    # Log the human review request
    print(f"[HUMAN REVIEW] {message}")

    decision = interrupt("Human review required")
    return {"human_decision": decision}


def curatorial_analysis_agent(state: ArtworkState) -> ArtworkState:
    """Curatorial analysis agent using structured bio configuration"""

    # Generate instruction using agent bio
    instruction = curator.get_generation_instruction({
        'subject': f"{state.get('title', 'Untitled')} by {state.get('artist_name', 'Unknown Artist')}",
        'description': state.get('description', ''),
        'focus_area': 'curatorial analysis and exhibition planning'
    })

    # Get LLM response with curator's system prompt
    draft = llm.require_json_with_system_prompt(
        curator.get_system_prompt(),
        instruction
    )

    # Log curatorial analysis completion
    print(f"[CURATORIAL] Analysis completed for: {state.get('title', 'Untitled')}")
    if state.get("submission_id"):
        print(f"[CURATORIAL] Submission ID: {state['submission_id']}")

    # Update state with curatorial analysis
    state["curatorial_statement"] = draft.get("curatorial_statement", "")
    state["exhibition_recommendations"] = draft.get("exhibition_plan", {}).get("highlights", [])
    state["stage"] = "CURATORIAL_REVIEW"
    state["human_review_required"] = True
    return state


def curatorial_review(state: ArtworkState) -> ArtworkState:
    """Request human review for curatorial analysis"""
    return need_human(state, curator)


def critical_analysis_agent(state: ArtworkState) -> ArtworkState:
    """Critical analysis agent using structured bio configuration"""

    # Generate instruction using critic bio
    instruction = critic.get_generation_instruction({
        'subject': f"{state.get('title', 'Untitled')} by {state.get('artist_name', 'Unknown Artist')}",
        'description': state.get('description', ''),
        'critical_focus': 'comprehensive aesthetic and cultural analysis'
    })

    # Get LLM response with critic's system prompt
    draft = llm.require_json_with_system_prompt(
        critic.get_system_prompt(),
        instruction
    )

    # Log critical analysis completion
    print(f"[CRITICAL] Analysis completed for: {state.get('title', 'Untitled')}")
    if state.get("submission_id"):
        print(f"[CRITICAL] Submission ID: {state['submission_id']}")

    # Update state with critical analysis
    state["critical_analysis"] = draft.get("critical_assessment", "")
    state["cultural_significance"] = draft.get("cultural_interpretation", {}).get("cultural_context", "")
    state["stage"] = "CRITICAL_ANALYSIS"
    state["human_review_required"] = True
    return state


def critical_review(state: ArtworkState) -> ArtworkState:
    """Request human review for critical analysis"""
    return need_human(state, critic)


def critical_gate(state: ArtworkState) -> Command:
    """Gate to check human approval and route to next stage"""
    if state.get("human_decision") == "approve":
        # Log completion of critical analysis
        print(f"[CRITICAL_GATE] Analysis completed for {state.get('submission_id')}")
        return Command(goto=END)  # End workflow after critical analysis
    return Command(goto="critical_analysis_agent")


def curatorial_gate(state: ArtworkState) -> Command:
    """Gate to check human approval and route to next stage"""
    print(f"[CURATORIAL_GATE] Processing decision for {state.get('submission_id')}")
    print(f"[CURATORIAL_GATE] Human decision: {state.get('human_decision')}")
    print(f"[CURATORIAL_GATE] State keys: {list(state.keys())}")

    if state.get("human_decision") == "approve":
        print(f"[CURATORIAL_GATE] Approved - moving to critical analysis")
        return Command(goto="critical_analysis_agent")

    print(f"[CURATORIAL_GATE] Rejected - returning to curatorial analysis")
    return Command(goto="curatorial_analysis_agent")


# ---------------- Helper Functions ----------------
# Removed Confluence formatting functions as they are no longer needed


# ---------------- Graph ----------------
g = StateGraph(ArtworkState)
g.add_node("curatorial_analysis_agent", curatorial_analysis_agent)
g.add_node("curatorial_review", curatorial_review)
g.add_node("curatorial_gate", curatorial_gate)

# Add critical analysis nodes
g.add_node("critical_analysis_agent", critical_analysis_agent)
g.add_node("critical_review", critical_review)
g.add_node("critical_gate", critical_gate)

g.add_edge(START, "curatorial_analysis_agent")
g.add_edge("curatorial_analysis_agent", "curatorial_review")
g.add_edge("curatorial_review", "curatorial_gate")

# Add critical analysis edges
g.add_edge("critical_analysis_agent", "critical_review")
g.add_edge("critical_review", "critical_gate")

# Create checkpointer and compile app
checkpointer = MemorySaver()
app = g.compile(checkpointer=checkpointer)


def create_artwork_analysis_workflow(state, config=None):
    """Create and execute artwork analysis workflow"""
    artwork_g = StateGraph(ArtworkState)
    artwork_g.add_node("curatorial_analysis_agent", curatorial_analysis_agent)
    artwork_g.add_node("curatorial_review", curatorial_review)
    artwork_g.add_node("critical_analysis_agent", critical_analysis_agent)
    artwork_g.add_node("critical_review", critical_review)

    artwork_g.add_edge(START, "curatorial_analysis_agent")
    artwork_g.add_edge("curatorial_analysis_agent", "curatorial_review")
    artwork_g.add_edge("curatorial_review", "critical_analysis_agent")
    artwork_g.add_edge("critical_analysis_agent", "critical_review")

    artwork_app = artwork_g.compile(checkpointer=checkpointer)
    return artwork_app.invoke(state, config=config)