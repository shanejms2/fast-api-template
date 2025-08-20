"""
Items router for the FastAPI application.

This module contains item-related endpoints:
- GET /items: Get all items (requires authentication)
"""

from typing import Annotated, Dict, Any

from fastapi import APIRouter, Depends

from ..dependencies.auth import get_current_active_user
from ..models.user import UserInDB

# Create router instance
router = APIRouter(
    prefix="/items",
    tags=["items"],
    responses={401: {"description": "Unauthorized"}},
)


@router.get("/", response_model=Dict[str, Any])
async def read_items(
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> Dict[str, Any]:
    """
    Get all items (example protected endpoint).
    
    This endpoint requires authentication and returns items with user information.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        Dictionary containing items and user information
    """
    return {
        "items": [
            {"item_id": 1, "name": "Item 1"},
            {"item_id": 2, "name": "Item 2"},
        ],
        "user": current_user.username
    }
