from typing import Literal, List, TypedDict, Dict, Optional

# Art analysis stages
AnalysisStage = Literal["SUBMISSION", "CURATORIAL_REVIEW", "CRITICAL_ANALYSIS", "RESEARCH", "DOCUMENTATION", "PUBLICATION"]
Decision = Literal["PENDING", "APPROVED", "REJECTED", "NEEDS_REVISION"]
ArtworkType = Literal["PAINTING", "SCULPTURE", "PHOTOGRAPHY", "DIGITAL", "INSTALLATION", "PERFORMANCE", "VIDEO", "MIXED_MEDIA", "OTHER"]
AnalysisType = Literal["CURATORIAL", "CRITICAL", "HISTORICAL", "CONSERVATION", "ACQUISITION"]

class ArtworkState(TypedDict, total=False):
    """State for artwork analysis and documentation workflow"""
    thread_id: str
    submission_id: str
    stage: AnalysisStage
    title: str
    artist_name: str
    description: str
    artwork_type: ArtworkType
    creation_date: Optional[str]
    medium: str
    dimensions: str
    provenance: str
    condition_notes: str
    analysis_type: AnalysisType
    curatorial_statement: str
    critical_analysis: str
    historical_context: str
    cultural_significance: str
    exhibition_recommendations: List[str]
    conservation_notes: str
    acquisition_recommendation: str
    documentation_urls: List[str]
    image_urls: List[str]
    human_review_required: bool
    human_decision: Decision
    human_feedback: str
    expert_notes: Dict[str, str]
    metadata: Dict[str, str]

class ExhibitionState(TypedDict, total=False):
    """State for exhibition planning and curation workflow"""
    thread_id: str
    exhibition_id: str
    stage: AnalysisStage
    title: str
    concept: str
    description: str
    curator_name: str
    venue: str
    start_date: Optional[str]
    end_date: Optional[str]
    theme: str
    artworks: List[Dict[str, str]]  # List of artwork references
    curatorial_statement: str
    exhibition_plan: Dict[str, str]
    educational_components: List[str]
    marketing_materials: List[str]
    budget_considerations: str
    logistics_notes: str
    human_review_required: bool
    human_decision: Decision
    human_feedback: str
    metadata: Dict[str, str]
