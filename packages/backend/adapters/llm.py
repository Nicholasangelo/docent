import openai, os, json
from dotenv import load_dotenv

load_dotenv()

def require_json(schema_name, instruction):
    """Legacy function for backward compatibility"""
    return require_json_with_system_prompt(
        "You are a requirements generator. Generate JSON with 'acceptance_criteria' (array) and 'requirements' (string) fields.",
        instruction
    )

def require_json_with_system_prompt(system_prompt, instruction):
    """Generate JSON response from OpenAI based on instruction"""
    
    # Check API key validity
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or "=" in api_key or len(api_key) < 40:
        print(f"[LLM] Invalid or missing OpenAI API key, using mock response")
        print(f"[LLM] System prompt: {system_prompt[:50]}..., Instruction: {instruction[:100]}...")
        
        # Generate a realistic mock based on the instruction
        if "curator" in instruction.lower() or "exhibition" in instruction.lower():
            return {
                "curatorial_statement": "This exhibition explores the intersection of contemporary digital art and traditional craftsmanship, highlighting how modern artists are reimagining age-old techniques through technological innovation.",
                "thematic_analysis": "Digital transformation, traditional craft revival, technological integration",
                "historical_context": "Building on the Arts and Crafts movement's emphasis on handmade quality while embracing 21st-century digital tools",
                "exhibition_plan": {
                    "concept": "Bridging Past and Future: Digital Craft in Contemporary Art",
                    "sections": ["Traditional Foundations", "Digital Innovations", "Hybrid Practices", "Future Visions"],
                    "flow": "Chronological progression from historical craft traditions to contemporary digital interpretations",
                    "highlights": ["Interactive digital loom installation", "3D printed ceramic vessels", "Augmented reality tapestries"]
                },
                "educational_components": ["Artist talks", "Digital craft workshops", "Historical timeline display"]
            }
        elif "critic" in instruction.lower() or "analysis" in instruction.lower():
            return {
                "critical_assessment": "This work demonstrates a sophisticated understanding of color theory and spatial relationships, creating a compelling dialogue between abstraction and representation.",
                "aesthetic_analysis": {
                    "formal_elements": "Bold use of complementary colors creates visual tension while maintaining compositional balance",
                    "artistic_innovation": "Novel approach to layering transparent and opaque media",
                    "aesthetic_merit": "Achieves both visual impact and contemplative depth"
                },
                "cultural_interpretation": {
                    "themes": ["Identity", "Memory", "Transformation"],
                    "cultural_context": "Reflects contemporary discussions about cultural identity in a globalized world",
                    "theoretical_frameworks": ["Post-colonial theory", "Phenomenology", "Color field painting tradition"]
                },
                "contemporary_relevance": "Addresses current concerns about cultural preservation and adaptation"
            }

        return {
            "analysis": "General art analysis completed",
            "recommendations": ["Further research needed", "Consider additional context", "Review with expert"],
            "summary": "Basic art analysis for development and testing purposes"
        }
    
    try:
        client = openai.OpenAI(api_key=api_key)
        # Call OpenAI w/ JSON mode
        resp = client.chat.completions.create(
            model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
            messages=[{"role":"system","content":system_prompt},
                      {"role":"user","content":instruction}],
            response_format={"type":"json_object"}
        )
        
        return json.loads(resp.choices[0].message.content)
    except Exception as e:
        print(f"[LLM] Error calling OpenAI: {e}")
        print(f"[LLM] Falling back to mock response")
        
        # Determine response type based on system prompt content
        if "Technical Architect" in system_prompt or "technical design" in instruction.lower():
            # Technical design fallback
            return {
                "technical_overview": "Mock technical design for development and testing purposes",
                "system_architecture": {
                    "components": ["Frontend Application", "Backend API", "Database Layer"],
                    "interactions": "Frontend communicates with Backend API via RESTful endpoints, Backend connects to Database for data persistence",
                    "data_flow": "User requests flow from Frontend → Backend API → Database, with responses following the reverse path"
                },
                "technology_stack": {
                    "frontend": "React.js with TypeScript",
                    "backend": "Python FastAPI",
                    "database": "PostgreSQL",
                    "infrastructure": "Docker containers, AWS deployment"
                },
                "data_model": {
                    "entities": ["User", "Feature", "Configuration"],
                    "schema_considerations": "Normalized database design with proper indexing and constraints"
                },
                "api_design": {
                    "endpoints": ["/api/features", "/api/users", "/api/config"],
                    "authentication": "JWT token-based authentication with role-based access control",
                    "data_formats": "JSON request/response format with OpenAPI documentation"
                },
                "security_considerations": ["Input validation", "SQL injection prevention", "Authentication and authorization"],
                "performance_considerations": ["Database query optimization", "Caching strategy", "API response compression"],
                "scalability_plan": "Horizontal scaling with load balancers and database replication",
                "implementation_phases": ["Phase 1: Core backend setup", "Phase 2: Frontend development", "Phase 3: Integration and testing"],
                "technical_tasks": ["Set up development environment", "Implement core API endpoints", "Create database schema", "Build frontend components"],
                "risks_and_mitigation": ["Technology compatibility - conduct proof of concept", "Performance bottlenecks - implement monitoring and optimization"]
            }
        else:
            # Requirements analysis fallback
            return {
                "acceptance_criteria": ["Basic functionality implemented"],
                "requirements": "Generated requirements based on the provided instruction"
            }
