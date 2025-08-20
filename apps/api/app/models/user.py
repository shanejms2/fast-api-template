"""
User models for the FastAPI application.

This module contains Pydantic models for user-related data validation:
- User: Basic user information
- UserInDB: User with hashed password
- Token: JWT token response
- TokenData: JWT token payload
"""

from typing import Union, Optional
from pydantic import BaseModel, EmailStr


class User(BaseModel):
    """Basic user model for API responses."""
    
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    disabled: Optional[bool] = None


class UserInDB(User):
    """User model with hashed password for database operations."""
    
    hashed_password: str


class Token(BaseModel):
    """JWT token response model."""
    
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """JWT token payload data model."""
    
    username: Union[str, None] = None


class UserCreate(BaseModel):
    """User creation request model."""
    
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    password: str
