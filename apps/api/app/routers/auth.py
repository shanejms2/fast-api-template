"""
Authentication router for the FastAPI application.

This module contains authentication-related endpoints:
- POST /token: OAuth2 password flow for login
- POST /users/create: User creation (for testing/demo)
"""

from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, HTTPException, status, Depends, BackgroundTasks
from fastapi.security import OAuth2PasswordRequestForm

from ..core.config import settings
from ..core.background_tasks import process_user_activity_log, send_welcome_email
from ..dependencies.auth import authenticate_user, create_access_token, fake_users_db, get_password_hash
from ..models.user import Token, User, UserCreate

# Create router instance
router = APIRouter(
    tags=["authentication"],
    responses={401: {"description": "Unauthorized"}},
)


@router.post("/token", response_model=Token)
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    background_tasks: BackgroundTasks
) -> Token:
    """
    OAuth2 password flow endpoint with JWT tokens.
    
    Accepts username and password as form data and returns a JWT access token.
    This endpoint is compatible with OAuth2 specifications.
    
    Args:
        form_data: OAuth2 password form data
        
    Returns:
        Token object with access token and type
        
    Raises:
        HTTPException: If authentication fails
    """
    # Authenticate user
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token with expiration
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    # Add background task to log user login activity
    background_tasks.add_task(
        process_user_activity_log,
        user.username,
        "login",
        f"User logged in successfully"
    )
    
    return Token(access_token=access_token, token_type="bearer")


@router.post("/users/create", response_model=dict)
async def create_user(
    user_data: UserCreate,
    background_tasks: BackgroundTasks
) -> dict:
    """
    Create a new user with properly hashed password.
    
    This is a utility endpoint for testing. In production, you'd want
    proper user registration with email verification, etc.
    
    Args:
        user_data: User creation data
        
    Returns:
        Dictionary with creation status and user info
        
    Raises:
        HTTPException: If username already exists
    """
    if user_data.username in fake_users_db:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Hash the password
    hashed_password = get_password_hash(user_data.password)
    
    # Create user
    user_dict = {
        "username": user_data.username,
        "email": user_data.email,
        "full_name": user_data.full_name,
        "hashed_password": hashed_password,
        "disabled": False,
    }
    
    fake_users_db[user_data.username] = user_dict
    
    # Add background task to send welcome email
    if user_data.email:
        background_tasks.add_task(
            send_welcome_email,
            user_data.email,
            user_data.username
        )
    
    # Add background task to log user creation
    background_tasks.add_task(
        process_user_activity_log,
        user_data.username,
        "user_created",
        f"New user account created"
    )
    
    return {
        "message": "User created successfully",
        "username": user_data.username,
        "email": user_data.email,
        "note": "Welcome email and activity logging scheduled in background"
    }
