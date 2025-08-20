"""
Middleware module for the FastAPI application.

This module contains custom middleware functions for:
- Process time tracking
- Request logging
- Security headers
- CORS configuration
"""

import time
import logging
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware

from .config import settings

# Configure logging
logger = logging.getLogger(__name__)


def get_cors_middleware():
    """
    Get CORS middleware configuration.
    
    Returns:
        CORSMiddleware class with configured settings
    """
    return CORSMiddleware(
        allow_origins=settings.cors_origins,
        allow_credentials=settings.cors_allow_credentials,
        allow_methods=settings.cors_allow_methods,
        allow_headers=settings.cors_allow_headers,
    )


async def add_process_time_header(request: Request, call_next):
    """
    Add X-Process-Time header to track request processing time.
    
    Args:
        request: FastAPI request object
        call_next: Next middleware/route handler
        
    Returns:
        Response with process time header
    """
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


async def log_requests(request: Request, call_next):
    """
    Log all incoming requests with method, path, and status code.
    
    Args:
        request: FastAPI request object
        call_next: Next middleware/route handler
        
    Returns:
        Response with logging information
    """
    start_time = time.perf_counter()
    
    # Log request
    logger.info(f"Request: {request.method} {request.url.path}")
    
    response = await call_next(request)
    
    # Calculate process time
    process_time = time.perf_counter() - start_time
    
    # Log response
    logger.info(f"Response: {response.status_code} - {request.method} {request.url.path} - {process_time:.4f}s")
    
    return response


async def add_security_headers(request: Request, call_next):
    """
    Add security headers to all responses.
    
    Args:
        request: FastAPI request object
        call_next: Next middleware/route handler
        
    Returns:
        Response with security headers
    """
    response = await call_next(request)
    
    # Add security headers
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    
    return response
