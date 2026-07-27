"""
Health API

Contains health check endpoints.
"""

from fastapi import APIRouter

router = APIRouter()

print(type(APIRouter))

@router.get("/")
def health_check():
    """
    Health check endpoint.

    Returns:
        dict: API status.
    """
    return {
        "message": "Enterprise HRMS API is Running 🚀"
    }