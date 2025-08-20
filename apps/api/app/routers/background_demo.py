"""
Background tasks demonstration router for the FastAPI application.

This module contains endpoints that demonstrate background task usage:
- POST /demo/notification: Send notification with background logging
- POST /demo/user-activity: Log user activity in background
- POST /demo/cleanup: Clean up temporary data in background
- POST /demo/welcome-email: Send welcome email in background
- POST /demo/statistics: Update user statistics in background
"""

from typing import Annotated, Dict, Any, Optional

from fastapi import APIRouter, BackgroundTasks, Depends
from pydantic import BaseModel

from ..core.background_tasks import (
    write_notification_log,
    process_user_activity_log,
    cleanup_temp_data,
    send_welcome_email,
    update_user_statistics
)
from ..dependencies.auth import get_current_active_user
from ..models.user import UserInDB

# Request models
class NotificationRequest(BaseModel):
    email: str
    message: str

class UserActivityRequest(BaseModel):
    action: str
    details: Optional[str] = None

class CleanupRequest(BaseModel):
    temp_files: list

class StatisticsRequest(BaseModel):
    action_type: str

# Create router instance
router = APIRouter(
    prefix="/demo",
    tags=["background-tasks"],
    responses={401: {"description": "Unauthorized"}},
)


@router.post("/notification", response_model=Dict[str, Any])
async def send_notification_with_background_logging(
    request: NotificationRequest,
    background_tasks: BackgroundTasks,
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> Dict[str, Any]:
    """
    Send notification with background logging.
    
    This endpoint demonstrates how to use background tasks for logging
    operations that don't need to block the response.
    
    Args:
        email: Recipient email address
        message: Notification message
        background_tasks: FastAPI BackgroundTasks object
        current_user: Current authenticated user
        
    Returns:
        Dictionary with success message
    """
    # Add background task to log the notification
    background_tasks.add_task(
        write_notification_log, 
        request.email, 
        f"Message from {current_user.username}: {request.message}"
    )
    
    # Add background task to log user activity
    background_tasks.add_task(
        process_user_activity_log,
        current_user.username,
        "send_notification",
        f"Sent notification to {request.email}"
    )
    
    return {
        "message": "Notification sent in the background",
        "email": request.email,
        "sender": current_user.username,
        "note": "Check notification_log.txt and user_activity_log.txt for background task results"
    }


@router.post("/user-activity", response_model=Dict[str, Any])
async def log_user_activity_in_background(
    request: UserActivityRequest,
    background_tasks: BackgroundTasks,
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> Dict[str, Any]:
    """
    Log user activity in background.
    
    This endpoint demonstrates background task usage in dependencies.
    
    Args:
        action: Action to log
        details: Additional details about the action
        background_tasks: FastAPI BackgroundTasks object
        current_user: Current authenticated user
        
    Returns:
        Dictionary with success message
    """
    # Add background task to log user activity
    background_tasks.add_task(
        process_user_activity_log,
        current_user.username,
        request.action,
        request.details
    )
    
    # Add background task to update statistics
    background_tasks.add_task(
        update_user_statistics,
        current_user.username,
        f"activity_{request.action}"
    )
    
    return {
        "message": "User activity logged in background",
        "user": current_user.username,
        "action": request.action,
        "note": "Check user_activity_log.txt and statistics_log.txt for background task results"
    }


@router.post("/cleanup", response_model=Dict[str, Any])
async def cleanup_temp_data_in_background(
    request: CleanupRequest,
    background_tasks: BackgroundTasks,
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> Dict[str, Any]:
    """
    Clean up temporary data in background.
    
    This endpoint demonstrates background task for cleanup operations.
    
    Args:
        temp_files: List of temporary files to clean up
        background_tasks: FastAPI BackgroundTasks object
        current_user: Current authenticated user
        
    Returns:
        Dictionary with success message
    """
    # Add background task to clean up temporary data
    background_tasks.add_task(
        cleanup_temp_data,
        current_user.username,
        request.temp_files
    )
    
    return {
        "message": "Cleanup scheduled in background",
        "user": current_user.username,
        "files_count": len(request.temp_files),
        "note": "Check cleanup_log.txt for background task results"
    }


@router.post("/welcome-email", response_model=Dict[str, Any])
async def send_welcome_email_in_background(
    background_tasks: BackgroundTasks,
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> Dict[str, Any]:
    """
    Send welcome email in background.
    
    This endpoint demonstrates background task for email operations.
    
    Args:
        background_tasks: FastAPI BackgroundTasks object
        current_user: Current authenticated user
        
    Returns:
        Dictionary with success message
    """
    # Add background task to send welcome email
    background_tasks.add_task(
        send_welcome_email,
        current_user.email or f"{current_user.username}@example.com",
        current_user.username
    )
    
    # Add background task to log the activity
    background_tasks.add_task(
        process_user_activity_log,
        current_user.username,
        "welcome_email_sent",
        f"Welcome email sent to {current_user.email}"
    )
    
    return {
        "message": "Welcome email sent in background",
        "user": current_user.username,
        "email": current_user.email or f"{current_user.username}@example.com",
        "note": "Check email_log.txt and user_activity_log.txt for background task results"
    }


@router.post("/statistics", response_model=Dict[str, Any])
async def update_user_statistics_in_background(
    request: StatisticsRequest,
    background_tasks: BackgroundTasks,
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> Dict[str, Any]:
    """
    Update user statistics in background.
    
    This endpoint demonstrates background task for analytics operations.
    
    Args:
        action_type: Type of action for statistics
        background_tasks: FastAPI BackgroundTasks object
        current_user: Current authenticated user
        
    Returns:
        Dictionary with success message
    """
    # Add background task to update statistics
    background_tasks.add_task(
        update_user_statistics,
        current_user.username,
        request.action_type
    )
    
    return {
        "message": "Statistics updated in background",
        "user": current_user.username,
        "action_type": request.action_type,
        "note": "Check statistics_log.txt for background task results"
    }


@router.get("/logs", response_model=Dict[str, Any])
async def get_background_task_logs(
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> Dict[str, Any]:
    """
    Get background task log files (for demonstration purposes).
    
    This endpoint shows the results of background tasks by reading log files.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        Dictionary with log contents
    """
    logs = {}
    
    # Read various log files
    log_files = [
        "notification_log.txt",
        "user_activity_log.txt", 
        "cleanup_log.txt",
        "email_log.txt",
        "statistics_log.txt"
    ]
    
    for log_file in log_files:
        try:
            with open(log_file, "r") as f:
                logs[log_file] = f.read().strip()
        except FileNotFoundError:
            logs[log_file] = "Log file not found (no background tasks run yet)"
    
    return {
        "message": "Background task logs",
        "user": current_user.username,
        "logs": logs,
        "note": "These logs show the results of background tasks that were executed"
    }
