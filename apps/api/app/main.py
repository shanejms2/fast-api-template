"""
Main FastAPI application module.

This module creates and configures the FastAPI application with:
- All routers and endpoints
- Middleware configuration
- CORS settings
- Security headers
- Request logging
"""

import logging
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .core.config import settings
from .core.middleware import (
    add_process_time_header,
    log_requests,
    add_security_headers
)
from .routers import auth, users, items, health, background_demo, static_demo

# Configure logging
logging.basicConfig(level=getattr(logging, settings.log_level))
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=settings.cors_allow_credentials,
    allow_methods=settings.cors_allow_methods,
    allow_headers=settings.cors_allow_headers,
)

# Add custom middleware
@app.middleware("http")
async def process_time_middleware(request, call_next):
    """Add process time tracking to all requests."""
    return await add_process_time_header(request, call_next)


@app.middleware("http")
async def logging_middleware(request, call_next):
    """Add request logging to all requests."""
    return await log_requests(request, call_next)


@app.middleware("http")
async def security_middleware(request, call_next):
    """Add security headers to all responses."""
    return await add_security_headers(request, call_next)


# Mount static files
# Check if static directory exists before mounting
static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
    logger.info(f"Static files mounted at /static from {static_dir}")
else:
    logger.warning(f"Static directory not found: {static_dir}")

# Include routers
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(items.router)
app.include_router(background_demo.router)
app.include_router(static_demo.router)


@app.get("/", tags=["root"])
async def root():
    """
    Root endpoint for the API.
    
    Returns:
        Welcome message and API information
    """
    return {
        "message": "Welcome to NumbersMadeEasy API",
        "version": settings.app_version,
        "docs": "/docs",
        "health": "/health"
    }


@app.on_event("startup")
async def startup_event():
    """Application startup event handler."""
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")
    logger.info("Application startup complete")


@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown event handler."""
    logger.info("Application shutdown complete")
