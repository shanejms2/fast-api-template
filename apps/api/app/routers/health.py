"""
Health router for the FastAPI application.

This module contains health check endpoints:
- GET /health: Health check endpoint
"""

from typing import Dict, Any

from fastapi import APIRouter

# Create router instance
router = APIRouter(
    tags=["health"],
    responses={200: {"description": "Healthy"}},
)


@router.get("/health", response_model=Dict[str, Any])
async def health_check() -> Dict[str, Any]:
    """
    Health check endpoint that doesn't require authentication.
    
    Returns:
        Dictionary with health status and message
    """
    return {
        "status": "healthy", 
        "message": "API is running",
        "version": "1.0.0"
    }
