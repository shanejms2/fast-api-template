"""
Static files demonstration router for the FastAPI application.

This module contains endpoints that demonstrate static file serving:
- GET /static-demo: HTML page demonstrating static file usage
- GET /static-demo/health: Interactive health check page
- GET /static-demo/docs: Documentation page with static assets
"""

from typing import Dict, Any
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

# Create router instance
router = APIRouter(
    prefix="/static-demo",
    tags=["static-files"],
    responses={200: {"description": "Static file demonstration"}},
)


@router.get("/", response_class=HTMLResponse)
async def static_demo_page(request: Request) -> str:
    """
    Main static files demonstration page.
    
    This page demonstrates how to use static files (CSS, JS, images)
    in a FastAPI application.
    
    Args:
        request: FastAPI request object
        
    Returns:
        HTML page with static file references
    """
    base_url = str(request.base_url).rstrip('/')
    
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>NumbersMadeEasy API - Static Files Demo</title>
        <link rel="stylesheet" href="{base_url}/static/css/style.css">
        <link rel="icon" type="image/svg+xml" href="{base_url}/static/images/logo.svg">
    </head>
    <body>
        <div class="header">
            <div class="container">
                <img src="{base_url}/static/images/logo.svg" alt="NumbersMadeEasy Logo" style="height: 60px; margin-bottom: 1rem;">
                <h1>Static Files Demonstration</h1>
                <p>This page demonstrates static file serving in FastAPI</p>
            </div>
        </div>

        <div class="container">
            <div class="card">
                <h2>🎯 What are Static Files?</h2>
                <p>Static files are assets that don't change and can be served directly to the browser:</p>
                <ul>
                    <li><strong>CSS</strong> - Stylesheets for styling</li>
                    <li><strong>JavaScript</strong> - Client-side functionality</li>
                    <li><strong>Images</strong> - Logos, icons, and graphics</li>
                    <li><strong>Documents</strong> - PDFs, documentation, etc.</li>
                </ul>
            </div>

            <div class="card">
                <h2>📁 Static File Structure</h2>
                <p>The static files are organized in the following structure:</p>
                <pre><code>static/
├── css/
│   └── style.css          # Main stylesheet
├── js/
│   └── app.js            # JavaScript utilities
├── images/
│   └── logo.svg          # Application logo
└── docs/
    └── README.md         # Documentation</code></pre>
            </div>

            <div class="card">
                <h2>🔧 FastAPI Implementation</h2>
                <p>Static files are served using FastAPI's <code>StaticFiles</code> class:</p>
                <pre><code>from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")</code></pre>
                <p>This mounts the <code>static</code> directory at the <code>/static</code> URL path.</p>
            </div>

            <div class="card">
                <h2>🚀 Demo Pages</h2>
                <p>Explore these demonstration pages:</p>
                <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
                    <a href="{base_url}/static-demo/health" class="btn btn-primary">Health Check Demo</a>
                    <a href="{base_url}/static-demo/docs" class="btn btn-secondary">Documentation Demo</a>
                    <a href="{base_url}/docs" class="btn btn-secondary" target="_blank">API Documentation</a>
                </div>
            </div>

            <div class="card">
                <h2>📊 Static File URLs</h2>
                <p>Access static files directly:</p>
                <ul>
                    <li><a href="{base_url}/static/css/style.css" target="_blank">CSS Stylesheet</a></li>
                    <li><a href="{base_url}/static/js/app.js" target="_blank">JavaScript File</a></li>
                    <li><a href="{base_url}/static/images/logo.svg" target="_blank">Logo Image</a></li>
                    <li><a href="{base_url}/static/docs/README.md" target="_blank">Documentation</a></li>
                </ul>
            </div>

            <div class="card">
                <h2>⚡ Benefits</h2>
                <ul>
                    <li><strong>Performance</strong> - Static files are cached by browsers</li>
                    <li><strong>Scalability</strong> - Can be served by CDNs</li>
                    <li><strong>Organization</strong> - Clean separation of concerns</li>
                    <li><strong>Maintenance</strong> - Easy to update and manage</li>
                </ul>
            </div>
        </div>

        <div class="footer">
            <div class="container">
                <p>&copy; 2024 NumbersMadeEasy API. Built with FastAPI and static file serving.</p>
            </div>
        </div>

        <script src="{base_url}/static/js/app.js"></script>
    </body>
    </html>
    """


@router.get("/health", response_class=HTMLResponse)
async def interactive_health_page(request: Request) -> str:
    """
    Interactive health check page with JavaScript functionality.
    
    This page demonstrates how static JavaScript files can be used
    to create interactive functionality.
    
    Args:
        request: FastAPI request object
        
    Returns:
        HTML page with interactive health check
    """
    base_url = str(request.base_url).rstrip('/')
    
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Interactive Health Check - NumbersMadeEasy API</title>
        <link rel="stylesheet" href="{base_url}/static/css/style.css">
        <link rel="icon" type="image/svg+xml" href="{base_url}/static/images/logo.svg">
    </head>
    <body>
        <div class="header">
            <div class="container">
                <h1>🏥 Interactive Health Check</h1>
                <p>Test the API health with interactive JavaScript functionality</p>
            </div>
        </div>

        <div class="container">
            <div class="card">
                <h2>🔍 API Health Status</h2>
                <p>Click the button below to check the API health status in real-time:</p>
                
                <button id="health-check" class="btn btn-primary">
                    Check API Health
                </button>
                
                <div id="health-result" style="margin-top: 1rem;"></div>
            </div>

            <div class="card">
                <h2>📋 API Information</h2>
                <p>Quick access to API documentation and endpoints:</p>
                
                <div style="display: flex; gap: 1rem; flex-wrap: wrap; margin-top: 1rem;">
                    <button id="api-docs" class="btn btn-secondary">Open Swagger UI</button>
                    <button id="redoc-docs" class="btn btn-secondary">Open ReDoc</button>
                </div>
            </div>

            <div class="card">
                <h2>🔧 How it Works</h2>
                <p>This page demonstrates:</p>
                <ul>
                    <li><strong>Static CSS</strong> - Styling loaded from <code>/static/css/style.css</code></li>
                    <li><strong>Static JavaScript</strong> - Functionality from <code>/static/js/app.js</code></li>
                    <li><strong>API Integration</strong> - JavaScript making requests to API endpoints</li>
                    <li><strong>Dynamic Content</strong> - Real-time updates without page refresh</li>
                </ul>
            </div>

            <div class="card">
                <h2>📊 Response Example</h2>
                <p>When you click "Check API Health", the JavaScript will:</p>
                <ol>
                    <li>Make a GET request to <code>/health</code></li>
                    <li>Display a loading spinner</li>
                    <li>Show the response with proper formatting</li>
                    <li>Display a success/error notification</li>
                </ol>
            </div>
        </div>

        <div class="footer">
            <div class="container">
                <p>&copy; 2024 NumbersMadeEasy API. Interactive health check demonstration.</p>
            </div>
        </div>

        <script src="{base_url}/static/js/app.js"></script>
    </body>
    </html>
    """


@router.get("/docs", response_class=HTMLResponse)
async def documentation_page(request: Request) -> str:
    """
    Documentation page with static assets.
    
    This page demonstrates serving documentation with static files
    and proper styling.
    
    Args:
        request: FastAPI request object
        
    Returns:
        HTML documentation page
    """
    base_url = str(request.base_url).rstrip('/')
    
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Documentation - NumbersMadeEasy API</title>
        <link rel="stylesheet" href="{base_url}/static/css/style.css">
        <link rel="icon" type="image/svg+xml" href="{base_url}/static/images/logo.svg">
    </head>
    <body>
        <div class="header">
            <div class="container">
                <img src="{base_url}/static/images/logo.svg" alt="NumbersMadeEasy Logo" style="height: 60px; margin-bottom: 1rem;">
                <h1>📚 API Documentation</h1>
                <p>Comprehensive guide to the NumbersMadeEasy API</p>
            </div>
        </div>

        <div class="container">
            <div class="card">
                <h2>🎯 Overview</h2>
                <p>The NumbersMadeEasy API is a comprehensive REST API built with FastAPI that provides mathematical operations, user management, and background task processing capabilities.</p>
            </div>

            <div class="card">
                <h2>🔐 Authentication</h2>
                <ul>
                    <li>JWT-based authentication</li>
                    <li>OAuth2 password flow</li>
                    <li>User registration and management</li>
                    <li>Secure password hashing with bcrypt</li>
                </ul>
            </div>

            <div class="card">
                <h2>📊 Mathematical Operations</h2>
                <ul>
                    <li>Basic arithmetic operations</li>
                    <li>Advanced mathematical functions</li>
                    <li>Statistical calculations</li>
                    <li>Data processing utilities</li>
                </ul>
            </div>

            <div class="card">
                <h2>🔄 Background Tasks</h2>
                <ul>
                    <li>Asynchronous task processing</li>
                    <li>Email notifications</li>
                    <li>User activity logging</li>
                    <li>File cleanup operations</li>
                    <li>Statistics updates</li>
                </ul>
            </div>

            <div class="card">
                <h2>🛡️ Security Features</h2>
                <ul>
                    <li>CORS middleware</li>
                    <li>Security headers</li>
                    <li>Request logging</li>
                    <li>Process time tracking</li>
                </ul>
            </div>

            <div class="card">
                <h2>🔗 Quick Links</h2>
                <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
                    <a href="{base_url}/docs" class="btn btn-primary" target="_blank">Swagger UI</a>
                    <a href="{base_url}/redoc" class="btn btn-secondary" target="_blank">ReDoc</a>
                    <a href="{base_url}/openapi.json" class="btn btn-secondary" target="_blank">OpenAPI JSON</a>
                    <a href="{base_url}/static/docs/README.md" class="btn btn-secondary" target="_blank">Full Documentation</a>
                </div>
            </div>

            <div class="card">
                <h2>🚀 Getting Started</h2>
                <p>To get started with the API:</p>
                <ol>
                    <li>Install dependencies: <code>poetry install</code></li>
                    <li>Run the server: <code>poetry run python main_new.py</code></li>
                    <li>Access documentation at <a href="{base_url}/docs" target="_blank">/docs</a></li>
                    <li>Create a user and get an access token</li>
                    <li>Start making API calls!</li>
                </ol>
            </div>
        </div>

        <div class="footer">
            <div class="container">
                <p>&copy; 2024 NumbersMadeEasy API. Documentation page with static assets.</p>
            </div>
        </div>

        <script src="{base_url}/static/js/app.js"></script>
    </body>
    </html>
    """
