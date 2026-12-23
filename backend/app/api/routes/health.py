
from fastapi import APIRouter
# APIRouter allows us to group related API endpoints together

# creates a router object
router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "TravelMate AI"
    }
