"""
Background tasks module for the FastAPI application.

This module contains background task functions for operations that should be
performed after the response is sent to the client.

Note: These are for small background tasks. For heavy background computation,
consider using Celery with message queues like RabbitMQ or Redis.
"""

import logging
import time
from datetime import datetime
from typing import Optional

logger = logging.getLogger(__name__)


def write_notification_log(email: str, message: str = ""):
    """
    Write notification to log file (simulates sending email).
    
    This is a small background task suitable for FastAPI BackgroundTasks.
    For heavy email processing, consider using Celery.
    
    Args:
        email: Recipient email address
        message: Notification message
    """
    try:
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] Notification for {email}: {message}\n"
        
        with open("notification_log.txt", mode="a") as log_file:
            log_file.write(log_entry)
        
        logger.info(f"Notification logged for {email}")
    except Exception as e:
        logger.error(f"Failed to write notification log: {e}")


def process_user_activity_log(username: str, action: str, details: Optional[str] = None):
    """
    Log user activity for audit purposes.
    
    This is a small background task suitable for FastAPI BackgroundTasks.
    For heavy analytics processing, consider using Celery.
    
    Args:
        username: Username of the user
        action: Action performed (login, logout, data_access, etc.)
        details: Additional details about the action
    """
    try:
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] User: {username}, Action: {action}"
        if details:
            log_entry += f", Details: {details}"
        log_entry += "\n"
        
        with open("user_activity_log.txt", mode="a") as log_file:
            log_file.write(log_entry)
        
        logger.info(f"User activity logged: {username} - {action}")
    except Exception as e:
        logger.error(f"Failed to log user activity: {e}")


def cleanup_temp_data(user_id: str, temp_files: list):
    """
    Clean up temporary data after user operations.
    
    This is a small background task suitable for FastAPI BackgroundTasks.
    For heavy file processing, consider using Celery.
    
    Args:
        user_id: ID of the user
        temp_files: List of temporary files to clean up
    """
    try:
        # Simulate cleanup process
        time.sleep(0.1)  # Small delay to simulate work
        
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] Cleaned up {len(temp_files)} temp files for user {user_id}\n"
        
        with open("cleanup_log.txt", mode="a") as log_file:
            log_file.write(log_entry)
        
        logger.info(f"Cleanup completed for user {user_id}")
    except Exception as e:
        logger.error(f"Failed to cleanup temp data: {e}")


def send_welcome_email(email: str, username: str):
    """
    Send welcome email to new users.
    
    This is a small background task suitable for FastAPI BackgroundTasks.
    For heavy email processing with templates, consider using Celery.
    
    Args:
        email: User's email address
        username: Username of the new user
    """
    try:
        # Simulate email sending
        time.sleep(0.2)  # Small delay to simulate email server connection
        
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] Welcome email sent to {email} for user {username}\n"
        
        with open("email_log.txt", mode="a") as log_file:
            log_file.write(log_entry)
        
        logger.info(f"Welcome email sent to {email}")
    except Exception as e:
        logger.error(f"Failed to send welcome email: {e}")


def update_user_statistics(username: str, action_type: str):
    """
    Update user statistics for analytics.
    
    This is a small background task suitable for FastAPI BackgroundTasks.
    For heavy analytics processing, consider using Celery.
    
    Args:
        username: Username of the user
        action_type: Type of action (login, api_call, etc.)
    """
    try:
        # Simulate statistics update
        time.sleep(0.1)  # Small delay to simulate database update
        
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] Updated stats for {username}: {action_type}\n"
        
        with open("statistics_log.txt", mode="a") as log_file:
            log_file.write(log_entry)
        
        logger.info(f"Statistics updated for {username}")
    except Exception as e:
        logger.error(f"Failed to update statistics: {e}")


# ⚠️ IMPORTANT CAVEAT ⚠️
"""
BACKGROUND TASKS CAVEAT:

FastAPI BackgroundTasks are suitable for SMALL background operations like:
- Sending simple email notifications
- Logging user activities
- Cleaning up temporary files
- Simple data processing

For HEAVY background computation, consider using Celery instead:
- Large file processing
- Complex data analysis
- Heavy email campaigns
- Long-running computations
- Tasks that need to run across multiple servers

Celery provides:
- Distributed task processing
- Message queue management (RabbitMQ, Redis)
- Task scheduling and retry mechanisms
- Better error handling and monitoring
- Horizontal scaling capabilities

Use BackgroundTasks for simple operations that don't require:
- Complex error handling
- Task scheduling
- Distributed processing
- Heavy resource usage
"""
