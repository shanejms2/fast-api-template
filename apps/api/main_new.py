#!/usr/bin/env python3
"""
Main entry point for the NumbersMadeEasy API.

This file serves as the entry point for running the FastAPI application.
It imports the restructured application from the app package.
"""

import uvicorn
from app.main import app

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
