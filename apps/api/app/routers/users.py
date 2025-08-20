"""
Users router for the FastAPI application.

This module contains user-related endpoints:
- GET /users/me: Get current user information
- GET /users/me/items: Get items owned by current user
"""

from typing import Annotated, List, Dict, Any

from fastapi import APIRouter, Depends

from ..dependencies.auth import get_current_active_user
from ..models.user import User, UserInDB

# Create router instance
router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={401: {"description": "Unauthorized"}},
)


@router.get("/me", response_model=User)
async def read_users_me(
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> User:
    """
    Get current user information.
    
    This endpoint requires authentication and returns the current user's data.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        User object with user information
    """
    return current_user


@router.get("/me/items", response_model=List[Dict[str, Any]])
async def read_own_items(
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> List[Dict[str, Any]]:
    """
    Get items owned by the current user.
    
    This endpoint requires authentication and returns user-specific items.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        List of items owned by the user
    """
    return [
        {"item_id": "Foo", "owner": current_user.username},
        {"item_id": "Bar", "owner": current_user.username},
    ]
