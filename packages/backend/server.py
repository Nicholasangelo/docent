from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import random
from app import app as lang_app, create_artwork_analysis_workflow
from agent_bios import CuratorAgent, CriticAgent
from adapters import llm
from typing import Optional, List
from models import ArtworkType, AnalysisType

api = FastAPI()

# Add CORS middleware for frontend
api.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agents
curator = CuratorAgent()
critic = CriticAgent()

# Met Museum API base URL
MET_API_BASE = "https://collectionapi.metmuseum.org/public/collection/v1"

def get_mock_paintings(limit: int = 20):
    """Return mock painting data when Met API is unavailable"""
    mock_paintings = [
        {
            "objectID": 436532,
            "title": "The Starry Night",
            "artistDisplayName": "Vincent van Gogh",
            "primaryImage": "https://images.metmuseum.org/CRDImages/ep/original/DT1567.jpg",
            "primaryImageSmall": "https://images.metmuseum.org/CRDImages/ep/web-large/DT1567.jpg",
            "department": "European Paintings",
            "objectDate": "1889",
            "medium": "Oil on canvas",
            "dimensions": "73.7 cm × 92.1 cm (29 in × 36¼ in)",
            "culture": "French",
            "period": "Post-Impressionism",
            "isPublicDomain": True,
            "objectURL": "https://www.metmuseum.org/art/collection/search/436532"
        },
        {
            "objectID": 437133,
            "title": "Wheat Field with Cypresses",
            "artistDisplayName": "Vincent van Gogh",
            "primaryImage": "https://images.metmuseum.org/CRDImages/ep/original/DT1567.jpg",
            "primaryImageSmall": "https://images.metmuseum.org/CRDImages/ep/web-large/DT1567.jpg",
            "department": "European Paintings",
            "objectDate": "1889",
            "medium": "Oil on canvas",
            "dimensions": "73 cm × 93.4 cm (28¾ in × 36¾ in)",
            "culture": "French",
            "period": "Post-Impressionism",
            "isPublicDomain": True,
            "objectURL": "https://www.metmuseum.org/art/collection/search/437133"
        },
        {
            "objectID": 438817,
            "title": "Self-Portrait with a Straw Hat",
            "artistDisplayName": "Vincent van Gogh",
            "primaryImage": "https://images.metmuseum.org/CRDImages/ep/original/DT1567.jpg",
            "primaryImageSmall": "https://images.metmuseum.org/CRDImages/ep/web-large/DT1567.jpg",
            "department": "European Paintings",
            "objectDate": "1887",
            "medium": "Oil on canvas",
            "dimensions": "40.6 cm × 31.8 cm (16 in × 12½ in)",
            "culture": "French",
            "period": "Post-Impressionism",
            "isPublicDomain": True,
            "objectURL": "https://www.metmuseum.org/art/collection/search/438817"
        }
    ]

    return {
        "paintings": mock_paintings[:limit],
        "total": len(mock_paintings[:limit]),
        "department_id": 11,
        "note": "Mock data - Met Museum API temporarily unavailable"
    }


class SubmitArtworkRequest(BaseModel):
    title: str
    artist_name: str
    description: str
    artwork_type: ArtworkType
    medium: str
    dimensions: Optional[str] = ""
    creation_date: Optional[str] = ""
    analysis_type: AnalysisType = "CURATORIAL"

class MetArtwork(BaseModel):
    objectID: int
    title: str
    artistDisplayName: Optional[str] = ""
    primaryImage: Optional[str] = ""
    primaryImageSmall: Optional[str] = ""
    department: Optional[str] = ""
    objectDate: Optional[str] = ""
    medium: Optional[str] = ""
    dimensions: Optional[str] = ""
    culture: Optional[str] = ""
    period: Optional[str] = ""
    isPublicDomain: bool = False
    objectURL: Optional[str] = ""

class AskAgentRequest(BaseModel):
    artwork_id: int
    question: str
    agent_type: str  # "curator" or "critic"


@api.post("/artwork/submit")
async def submit_artwork(request: SubmitArtworkRequest):
    """Submit artwork for expert analysis and kick off the workflow"""

    try:
        # Generate initial curatorial analysis using Curator agent
        instruction = curator.get_generation_instruction({
            'subject': f"{request.title} by {request.artist_name}",
            'description': request.description,
            'focus_area': f'{request.analysis_type.lower()} analysis'
        })

        # Get initial analysis from LLM
        analysis_data = llm.require_json_with_system_prompt(
            curator.get_system_prompt(),
            instruction
        )

        # Generate a simple submission ID for tracking
        import time
        submission_id = f"ART-{int(time.time())}"

        return {
            "success": True,
            "submission_id": submission_id,
            "initial_analysis": analysis_data,
            "workflow_status": "submitted_for_review",
            "message": f"Artwork {submission_id} submitted for {request.analysis_type.lower()} analysis. Initial curatorial review completed."
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Failed to submit artwork for analysis"
        }


# JIRA endpoints removed - no longer needed

# Removed JIRA-dependent processSubmissions endpoint


# Removed JIRA-dependent artwork comment webhook endpoint


# Met Museum API Endpoints

@api.get("/met/departments")
async def get_departments():
    """Get all Met Museum departments"""
    try:
        response = requests.get(f"{MET_API_BASE}/departments", timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[MET API] Departments API failed: {e}")
        # Return mock departments if API is down
        return {
            "departments": [
                {"departmentId": 11, "displayName": "European Paintings"},
                {"departmentId": 21, "displayName": "American Paintings and Sculpture"},
                {"departmentId": 1, "displayName": "American Decorative Arts"},
                {"departmentId": 6, "displayName": "Asian Art"},
                {"departmentId": 14, "displayName": "Egyptian Art"},
                {"departmentId": 4, "displayName": "Medieval Art"}
            ]
        }


@api.get("/met/paintings")
async def get_paintings(
    department_id: Optional[int] = 11,  # European Paintings by default
    limit: int = 20,
    has_images: bool = True
):
    """Get paintings from Met Museum with images"""
    try:
        # Try different search approaches if the main one fails
        search_params_list = [
            # Try without medium filter first
            {
                "departmentId": department_id,
                "hasImages": str(has_images).lower()
            },
            # Try with q parameter instead
            {
                "q": "painting",
                "departmentId": department_id,
                "hasImages": str(has_images).lower()
            },
            # Try just department
            {
                "departmentId": department_id
            }
        ]

        search_data = None
        for search_params in search_params_list:
            try:
                print(f"[MET API] Trying search with params: {search_params}")
                search_response = requests.get(f"{MET_API_BASE}/search", params=search_params, timeout=10)
                search_response.raise_for_status()
                search_data = search_response.json()
                if search_data.get("objectIDs"):
                    print(f"[MET API] Success with {len(search_data['objectIDs'])} objects")
                    break
            except Exception as e:
                print(f"[MET API] Search failed with params {search_params}: {e}")
                continue

        if not search_data or not search_data.get("objectIDs"):
            # Return mock data if API is down
            return get_mock_paintings(limit)

        # Randomly sample object IDs to get variety
        object_ids = search_data["objectIDs"]
        sample_size = min(limit * 3, len(object_ids))  # Get more than needed to filter
        sampled_ids = random.sample(object_ids, sample_size)

        paintings = []
        for object_id in sampled_ids:
            if len(paintings) >= limit:
                break

            try:
                obj_response = requests.get(f"{MET_API_BASE}/objects/{object_id}")
                obj_response.raise_for_status()
                obj_data = obj_response.json()

                # Filter for paintings with good data
                if (obj_data.get("primaryImage") and
                    obj_data.get("title") and
                    obj_data.get("artistDisplayName")):

                    painting = MetArtwork(
                        objectID=obj_data["objectID"],
                        title=obj_data.get("title", ""),
                        artistDisplayName=obj_data.get("artistDisplayName", ""),
                        primaryImage=obj_data.get("primaryImage", ""),
                        primaryImageSmall=obj_data.get("primaryImageSmall", ""),
                        department=obj_data.get("department", ""),
                        objectDate=obj_data.get("objectDate", ""),
                        medium=obj_data.get("medium", ""),
                        dimensions=obj_data.get("dimensions", ""),
                        culture=obj_data.get("culture", ""),
                        period=obj_data.get("period", ""),
                        isPublicDomain=obj_data.get("isPublicDomain", False),
                        objectURL=obj_data.get("objectURL", "")
                    )
                    paintings.append(painting)

            except Exception as e:
                print(f"Error fetching object {object_id}: {e}")
                continue

        return {
            "paintings": paintings,
            "total": len(paintings),
            "department_id": department_id
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch paintings: {str(e)}")


@api.get("/met/artwork/{object_id}")
async def get_artwork_details(object_id: int):
    """Get detailed information about a specific artwork"""
    try:
        response = requests.get(f"{MET_API_BASE}/objects/{object_id}")
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch artwork details: {str(e)}")


@api.post("/met/ask-agent")
async def ask_agent_about_artwork(request: AskAgentRequest):
    """Ask curator or critic agent about a specific artwork"""
    try:
        # First get the artwork details
        artwork_response = requests.get(f"{MET_API_BASE}/objects/{request.artwork_id}")
        artwork_response.raise_for_status()
        artwork_data = artwork_response.json()

        # Prepare context for the agent
        artwork_context = {
            'subject': f"{artwork_data.get('title', 'Unknown Title')} by {artwork_data.get('artistDisplayName', 'Unknown Artist')}",
            'description': f"""
            Medium: {artwork_data.get('medium', 'Unknown')}
            Date: {artwork_data.get('objectDate', 'Unknown')}
            Dimensions: {artwork_data.get('dimensions', 'Unknown')}
            Department: {artwork_data.get('department', 'Unknown')}
            Culture: {artwork_data.get('culture', 'Unknown')}
            Period: {artwork_data.get('period', 'Unknown')}
            """,
            'question': request.question
        }

        # Select the appropriate agent
        if request.agent_type.lower() == "curator":
            agent = curator
            focus_area = "curatorial analysis and exhibition planning"
        elif request.agent_type.lower() == "critic":
            agent = critic
            focus_area = "critical analysis and aesthetic evaluation"
        else:
            raise HTTPException(status_code=400, detail="Agent type must be 'curator' or 'critic'")

        # Generate instruction for the agent
        instruction = f"""
        The user is asking about the artwork: {artwork_context['subject']}

        Artwork Details:
        {artwork_context['description']}

        User's Question: {request.question}

        Please provide a detailed response from your expertise in {focus_area}.
        Focus on answering their specific question while providing relevant context and insights.
        """

        # Get response from the agent
        response_data = llm.require_json_with_system_prompt(
            agent.get_system_prompt(),
            instruction
        )

        return {
            "success": True,
            "agent_type": request.agent_type,
            "artwork": {
                "id": request.artwork_id,
                "title": artwork_data.get('title'),
                "artist": artwork_data.get('artistDisplayName'),
                "image": artwork_data.get('primaryImageSmall')
            },
            "question": request.question,
            "response": response_data,
            "agent_name": agent.get_name()
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get agent response: {str(e)}")