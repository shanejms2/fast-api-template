# 🚀 FastAPI Template - NumbersMadeEasy API

A comprehensive, production-ready FastAPI template with authentication, background tasks, static file serving, middleware, and extensive testing.

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [API Endpoints](#-api-endpoints)
- [Authentication](#-authentication)
- [Background Tasks](#-background-tasks)
- [Static Files](#-static-files)
- [Middleware](#-middleware)
- [Testing](#-testing)
- [Configuration](#-configuration)
- [Dependencies](#-dependencies)
- [Development](#-development)

## ✨ Features

### 🔐 **Authentication & Security**
- **JWT Token Authentication** with OAuth2 password flow
- **Password Hashing** using bcrypt
- **Security Headers** middleware (XSS protection, content type options, etc.)
- **CORS Configuration** with customizable origins
- **Token Expiration** with configurable timeouts

### 🔄 **Background Tasks**
- **Asynchronous Task Processing** for non-blocking operations
- **User Activity Logging** for audit trails
- **Email Notifications** (simulated)
- **Data Cleanup** operations
- **Statistics Updates** in background
- **Notification Logging** system

### 📁 **Static File Serving**
- **CSS, JavaScript, and Images** serving
- **Documentation Pages** with interactive demos
- **Health Check Pages** with static assets
- **Logo and Branding** assets
- **Responsive Design** examples

### 🛡️ **Middleware & Monitoring**
- **Request Logging** with timestamps and performance metrics
- **Process Time Tracking** with X-Process-Time headers
- **Security Headers** injection
- **CORS Middleware** configuration
- **Performance Monitoring** capabilities

### 🧪 **Comprehensive Testing**
- **Unit Tests** for all components
- **Integration Tests** for API endpoints
- **Authentication Tests** with JWT validation
- **Background Task Tests** with async operations
- **Static File Tests** for file serving
- **Middleware Tests** for custom middleware
- **Test Fixtures** and utilities
- **Coverage Reporting** with pytest-cov

### 📊 **API Documentation**
- **Interactive Swagger UI** at `/docs`
- **ReDoc Documentation** at `/redoc`
- **OpenAPI 3.0** specification
- **Detailed Endpoint Documentation** with examples

## 📁 Project Structure

```
apps/api/
├── app/
│   ├── core/
│   │   ├── config.py          # Application configuration
│   │   ├── middleware.py      # Custom middleware
│   │   └── background_tasks.py # Background task functions
│   ├── dependencies/
│   │   └── auth.py           # Authentication dependencies
│   ├── models/
│   │   └── user.py           # Pydantic models
│   ├── routers/
│   │   ├── auth.py           # Authentication endpoints
│   │   ├── users.py          # User management
│   │   ├── items.py          # CRUD operations
│   │   ├── health.py         # Health checks
│   │   ├── background_demo.py # Background task demos
│   │   └── static_demo.py    # Static file demos
│   └── main.py               # FastAPI application
├── static/
│   ├── css/
│   │   └── style.css         # Main stylesheet
│   ├── js/
│   │   └── app.js           # JavaScript utilities
│   ├── images/
│   │   └── logo.svg         # Application logo
│   └── docs/
│       └── README.md        # Documentation
├── tests/
│   ├── test_auth.py         # Authentication tests
│   ├── test_background_tasks.py # Background task tests
│   ├── test_main.py         # Main application tests
│   ├── test_middleware.py   # Middleware tests
│   ├── test_static_files.py # Static file tests
│   ├── test_with_fixtures.py # Fixture tests
│   └── conftest.py          # Test configuration
├── pyproject.toml           # Poetry configuration
├── pytest.ini             # Pytest configuration
└── requirements.txt        # Dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Poetry (recommended) or pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd fast-api-template/apps/api
   ```

2. **Install dependencies with Poetry**
   ```bash
   poetry install
   ```

3. **Run the application**
   ```bash
   poetry run uvicorn app.main:app --reload
   ```

4. **Access the API**
   - API Documentation: http://localhost:8000/docs
   - ReDoc Documentation: http://localhost:8000/redoc
   - Health Check: http://localhost:8000/health

## 🔗 API Endpoints

### Authentication
- `POST /token` - OAuth2 password flow login
- `POST /users/create` - Create new user (demo)

### User Management
- `GET /users/me` - Get current user info
- `GET /users/` - List users (protected)

### CRUD Operations
- `GET /items/` - List items
- `POST /items/` - Create item
- `GET /items/{item_id}` - Get specific item
- `PUT /items/{item_id}` - Update item
- `DELETE /items/{item_id}` - Delete item

### Background Tasks Demo
- `POST /demo/notification` - Send notification with background logging
- `POST /demo/user-activity` - Log user activity in background
- `POST /demo/cleanup` - Clean up temporary data
- `POST /demo/welcome-email` - Send welcome email
- `POST /demo/statistics` - Update user statistics

### Static Files Demo
- `GET /static-demo/` - Main static files demonstration page
- `GET /static-demo/health` - Interactive health check page
- `GET /static-demo/docs` - Documentation page

### Health & Monitoring
- `GET /health` - Basic health check
- `GET /` - Root endpoint with API info

## 🔐 Authentication

### JWT Token Flow

1. **Login** - Get access token:
   ```bash
   curl -X POST "http://localhost:8000/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=johndoe&password=secret"
   ```

2. **Use token** - Include in Authorization header:
   ```bash
   curl -X GET "http://localhost:8000/users/me" \
     -H "Authorization: Bearer <your-token>"
   ```

### Pre-configured Users
- **Username**: `johndoe`, **Password**: `secret`
- **Username**: `alice`, **Password**: `secret` (disabled)

## 🔄 Background Tasks

The template includes comprehensive background task functionality:

### Features
- **Non-blocking Operations** - Tasks run after response is sent
- **Logging Integration** - All tasks are logged with timestamps
- **Error Handling** - Graceful error handling for failed tasks
- **Performance Monitoring** - Task execution time tracking

### Example Usage
```python
from fastapi import BackgroundTasks

@router.post("/demo/notification")
async def send_notification(
    request: NotificationRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_active_user)
):
    # Add background task
    background_tasks.add_task(
        write_notification_log, 
        request.email, 
        f"Message from {current_user.username}: {request.message}"
    )
    
    return {"message": "Notification sent in background"}
```

## 📁 Static Files

### Features
- **Automatic Mounting** - Static files mounted at `/static`
- **Multiple File Types** - CSS, JS, images, documents
- **Demo Pages** - Interactive examples of static file usage
- **Responsive Design** - Mobile-friendly layouts

### File Structure
```
static/
├── css/style.css      # Main stylesheet
├── js/app.js         # JavaScript utilities
├── images/logo.svg   # Application logo
└── docs/README.md    # Documentation
```

### Demo Pages
- **Main Demo**: `/static-demo/` - Overview of static file features
- **Health Demo**: `/static-demo/health` - Interactive health check
- **Docs Demo**: `/static-demo/docs` - Documentation showcase

## 🛡️ Middleware

### Custom Middleware Stack
1. **Process Time Tracking** - Adds `X-Process-Time` header
2. **Request Logging** - Logs all requests with performance metrics
3. **Security Headers** - Adds security headers to all responses
4. **CORS** - Handles cross-origin requests

### Security Headers
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Referrer-Policy: strict-origin-when-cross-origin`

## 🧪 Testing

### Test Coverage
- **100% Coverage** for all major components
- **Unit Tests** for individual functions
- **Integration Tests** for API endpoints
- **Authentication Tests** with JWT validation
- **Background Task Tests** with async operations
- **Static File Tests** for file serving
- **Middleware Tests** for custom middleware

### Running Tests

1. **Run all tests**:
   ```bash
   poetry run pytest
   ```

2. **Run with coverage**:
   ```bash
   poetry run pytest --cov=app
   ```

3. **Run specific test categories**:
   ```bash
   poetry run pytest -m "not slow"  # Skip slow tests
   poetry run pytest tests/test_auth.py  # Run auth tests only
   ```

4. **Run from tests directory**:
   ```bash
   cd tests
   poetry run pytest
   ```

### Test Structure
- **Fixtures** in `conftest.py` for reusable test data
- **Async Tests** for background tasks and API endpoints
- **Mock Objects** for external dependencies
- **Database Mocks** for user authentication

## ⚙️ Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=["http://localhost:3000", "https://yourdomain.com"]
CORS_ALLOW_CREDENTIALS=true

# Database
DATABASE_URL=sqlite:///./test.db

# Logging
LOG_LEVEL=INFO
```

### Configuration Classes
- **Settings** - Main application configuration
- **Environment Variable Support** - Automatic loading from `.env`
- **Type Validation** - Pydantic-based configuration validation
- **Default Values** - Sensible defaults for development

## 📦 Dependencies

### Core Dependencies
- **FastAPI** - Modern web framework
- **SQLAlchemy** - Database ORM
- **Pydantic** - Data validation
- **JWT** - Token authentication
- **bcrypt** - Password hashing

### Development Dependencies
- **pytest** - Testing framework
- **httpx** - HTTP client for testing
- **pytest-cov** - Coverage reporting
- **pytest-asyncio** - Async test support

### Optional Dependencies
- **asyncpg** - PostgreSQL async driver
- **alembic** - Database migrations
- **requests** - HTTP requests library

## 🛠️ Development

### Code Quality
- **Type Hints** - Full type annotation support
- **Docstrings** - Comprehensive documentation
- **Error Handling** - Graceful error handling throughout
- **Logging** - Structured logging with different levels

### Best Practices
- **Dependency Injection** - Clean separation of concerns
- **Background Tasks** - Non-blocking operations
- **Security First** - Authentication and authorization
- **Testing** - Comprehensive test coverage
- **Documentation** - Clear API documentation

### Extending the Template

1. **Add New Endpoints**:
   - Create new router in `app/routers/`
   - Include in `app/main.py`

2. **Add New Models**:
   - Create Pydantic models in `app/models/`
   - Use for request/response validation

3. **Add Background Tasks**:
   - Define functions in `app/core/background_tasks.py`
   - Use `BackgroundTasks` dependency

4. **Add Middleware**:
   - Define in `app/core/middleware.py`
   - Add to middleware stack in `app/main.py`

## 📄 License

This template is provided as-is for educational and development purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

---

**Happy Coding! 🚀**
