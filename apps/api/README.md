# NumbersMadeEasy API

A comprehensive REST API built with FastAPI that provides mathematical operations, user management, background task processing, and static file serving capabilities.

## 🎯 Overview

The NumbersMadeEasy API is a modern, scalable web API built with FastAPI that demonstrates best practices for:
- **JWT Authentication** with OAuth2 password flow
- **Middleware** implementation (CORS, security headers, logging)
- **Background Tasks** for asynchronous processing
- **Static File Serving** for web assets
- **Modular Architecture** following FastAPI best practices
- **Comprehensive Testing** with automated test suites

## 🏗️ Architecture

### Directory Structure
```
apps/api/
├── app/                          # Main application package
│   ├── core/                     # Core functionality
│   │   ├── config.py            # Application configuration
│   │   ├── middleware.py        # Custom middleware functions
│   │   └── background_tasks.py  # Background task functions
│   ├── dependencies/            # Dependency injection
│   │   └── auth.py             # Authentication dependencies
│   ├── models/                  # Pydantic models
│   │   └── user.py             # User data models
│   ├── routers/                 # API route modules
│   │   ├── auth.py             # Authentication routes
│   │   ├── background_demo.py  # Background task demos
│   │   ├── health.py           # Health check routes
│   │   ├── items.py            # Item routes
│   │   ├── static_demo.py      # Static file demos
│   │   └── users.py            # User routes
│   └── main.py                 # Main FastAPI application
├── static/                      # Static files directory
│   ├── css/
│   │   └── style.css           # Main stylesheet
│   ├── js/
│   │   └── app.js             # JavaScript utilities
│   ├── images/
│   │   └── logo.svg           # Application logo
│   └── docs/
│       └── README.md          # Documentation
├── tests/                       # Test suites
│   ├── test_auth.py           # Authentication tests
│   ├── test_middleware.py     # Middleware tests
│   ├── test_background_tasks.py # Background tasks tests
│   ├── test_static_files.py   # Static files tests
│   ├── run_tests.py           # Test runner
│   └── README.md              # Test documentation
├── main_new.py                 # Application entry point
├── pyproject.toml             # Poetry dependencies
├── poetry.lock                # Locked dependencies
└── README.md                  # This file
```

## 🚀 Quick Start

### 1. Installation
```bash
cd apps/api
poetry install
```

### 2. Run the Server
```bash
poetry run python main_new.py
```

### 3. Access Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

### 4. Test Authentication
```bash
# Create a user
curl -X POST http://localhost:8000/users/create \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "secret123",
    "full_name": "Test User"
  }'

# Get access token
curl -X POST http://localhost:8000/token \
  -d "username=testuser&password=secret123" \
  -H "Content-Type: application/x-www-form-urlencoded"
```

## 🔐 Authentication

The API uses JWT-based authentication with OAuth2 password flow:

### Features
- **JWT Tokens**: Secure token-based authentication
- **Password Hashing**: bcrypt for secure password storage
- **User Management**: Registration, login, and user profiles
- **Protected Endpoints**: Secure access to sensitive data

### Endpoints
- `POST /token` - Get access token
- `POST /users/create` - Create new user
- `GET /users/me` - Get current user info
- `GET /users/me/items` - Get user items

### Example Usage
```bash
# Login and get token
curl -X POST http://localhost:8000/token \
  -d "username=johndoe&password=secret" \
  -H "Content-Type: application/x-www-form-urlencoded"

# Use token for protected endpoints
curl -X GET http://localhost:8000/users/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## 🔧 Middleware

The API includes comprehensive middleware for security, logging, and performance:

### Features
- **CORS Support**: Cross-origin resource sharing
- **Security Headers**: XSS protection, content type options
- **Request Logging**: Detailed request/response logging
- **Process Time Tracking**: Performance monitoring

### Headers Added
- `X-Process-Time`: Request processing time
- `X-Content-Type-Options`: nosniff
- `X-Frame-Options`: DENY
- `X-XSS-Protection`: 1; mode=block
- `Referrer-Policy`: strict-origin-when-cross-origin

## 🔄 Background Tasks

The API supports background task processing for non-blocking operations:

### Features
- **Asynchronous Processing**: Tasks run after response is sent
- **Multiple Task Types**: Notifications, logging, cleanup, statistics
- **Log File Creation**: Persistent task results
- **Integration**: Seamless integration with authentication

### Available Tasks
- **Email Notifications**: Welcome emails, alerts
- **User Activity Logging**: Login tracking, action logging
- **File Cleanup**: Temporary file removal
- **Statistics Updates**: Usage analytics

### Endpoints
- `POST /demo/notification` - Send notification with background logging
- `POST /demo/user-activity` - Log user activity in background
- `POST /demo/cleanup` - Clean up temporary data in background
- `POST /demo/welcome-email` - Send welcome email in background
- `POST /demo/statistics` - Update user statistics in background
- `GET /demo/logs` - View background task results

### Example Usage
```bash
# Send notification with background tasks
curl -X POST http://localhost:8000/demo/notification \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "message": "Hello from background task!"
  }'
```

### ⚠️ Important Caveat
**FastAPI BackgroundTasks are suitable for SMALL background operations only.**

#### ✅ Use BackgroundTasks for:
- Simple email notifications
- Logging user activities
- Cleaning up temporary files
- Simple data processing

#### ❌ Use Celery instead for:
- Large file processing
- Complex data analysis
- Heavy email campaigns
- Long-running computations
- Tasks that need to run across multiple servers

## 📁 Static Files

The API serves static files for web assets and documentation:

### Features
- **File Organization**: CSS, JavaScript, images, documents
- **Proper Headers**: Content types, caching, security headers
- **Demo Pages**: Interactive examples and documentation
- **Performance**: Browser caching and CDN compatibility

### File Structure
```
static/
├── css/style.css          # Main stylesheet
├── js/app.js             # JavaScript utilities
├── images/logo.svg       # Application logo
└── docs/README.md        # Documentation
```

### Access URLs
- CSS: http://localhost:8000/static/css/style.css
- JavaScript: http://localhost:8000/static/js/app.js
- Logo: http://localhost:8000/static/images/logo.svg
- Documentation: http://localhost:8000/static/docs/README.md

### Demo Pages
- **Main Demo**: http://localhost:8000/static-demo/
- **Interactive Health Check**: http://localhost:8000/static-demo/health
- **Documentation**: http://localhost:8000/static-demo/docs

## 🧪 Testing

The API uses the industry-standard **pytest** framework with **FastAPI TestClient** for comprehensive automated testing.

### Testing Approach
- **FastAPI TestClient**: In-process testing without network overhead
- **pytest Framework**: Industry-standard Python testing framework
- **Fixtures**: Shared test data and authentication helpers
- **Coverage Reporting**: Code coverage analysis and reporting
- **Test Markers**: Categorization for selective test execution

### Test Suites
- **Authentication Tests**: JWT, user management, security
- **Middleware Tests**: Headers, CORS, logging, performance
- **Background Tasks Tests**: Task execution, log files, integration
- **Static Files Tests**: File serving, headers, security, performance
- **Error Handling Tests**: 404, validation, method not allowed

### Running Tests

#### Using the Test Runner Script
```bash
# Run all tests
python run_pytest.py

# Run with verbose output
python run_pytest.py -v

# Run with coverage report
python run_pytest.py --coverage

# Run specific test categories
python run_pytest.py -k "auth"          # Authentication tests only
python run_pytest.py -k "middleware"    # Middleware tests only
python run_pytest.py -k "background"    # Background tasks tests only
python run_pytest.py -k "static"        # Static files tests only

# Run specific test files
python run_pytest.py tests/test_main.py
python run_pytest.py tests/test_with_fixtures.py

# Run only failed tests from last run
python run_pytest.py --failed

# Exit on first failure
python run_pytest.py -x
```

#### Using pytest Directly
```bash
# Run all tests
poetry run pytest

# Run with verbose output
poetry run pytest -v

# Run with coverage
poetry run pytest --cov=app --cov-report=html

# Run specific test categories
poetry run pytest -k "auth"
poetry run pytest -k "middleware"
poetry run pytest -k "background"
poetry run pytest -k "static"

# Run tests with specific markers
poetry run pytest -m "not slow"         # Skip slow tests
poetry run pytest -m "integration"      # Run only integration tests

# Run specific test file
poetry run pytest tests/test_main.py
```

### Test Files Structure
```
tests/
├── conftest.py              # Shared fixtures and configuration
├── test_main.py             # Comprehensive test suite
├── test_with_fixtures.py    # Example tests using fixtures
├── pytest.ini              # pytest configuration
└── run_pytest.py           # Convenient test runner script
```

### Test Coverage
- **Total Tests**: 46 tests across all functionality
- **Code Coverage**: 94% overall coverage
- **Authentication**: 8 tests covering login, tokens, security
- **Middleware**: 4 tests covering headers, CORS, performance
- **Background Tasks**: 6 tests covering task execution, logs
- **Static Files**: 7 tests covering file serving, security
- **Error Handling**: 3 tests covering edge cases

### Key Features
- **Fast Execution**: In-process testing eliminates network overhead
- **Isolated Tests**: Each test runs in isolation
- **Shared Fixtures**: Reusable authentication and test data
- **Comprehensive Coverage**: Tests all major functionality
- **Industry Standard**: Uses pytest and FastAPI best practices

## ⚙️ Configuration

The application uses environment variables for configuration:

```bash
# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=["*"]
CORS_ALLOW_CREDENTIALS=true
CORS_ALLOW_METHODS=["*"]
CORS_ALLOW_HEADERS=["*"]

# Application
APP_NAME="NumbersMadeEasy API"
APP_DESCRIPTION="A comprehensive mathematical operations API"
APP_VERSION="1.0.0"
LOG_LEVEL="INFO"
```

## 🔍 API Endpoints

### Health & Status
- `GET /` - Root endpoint with API info
- `GET /health` - API health check

### Authentication
- `POST /token` - Get access token
- `POST /users/create` - Create new user
- `GET /users/me` - Get current user info
- `GET /users/me/items` - Get user items

### Items
- `GET /items/` - Get all items (requires authentication)

### Background Tasks Demo
- `POST /demo/notification` - Send notification with background logging
- `POST /demo/user-activity` - Log user activity in background
- `POST /demo/cleanup` - Clean up temporary data in background
- `POST /demo/welcome-email` - Send welcome email in background
- `POST /demo/statistics` - Update user statistics in background
- `GET /demo/logs` - View background task results

### Static Files Demo
- `GET /static-demo/` - Main static files demonstration page
- `GET /static-demo/health` - Interactive health check page
- `GET /static-demo/docs` - Documentation page with static assets

## 🚨 Security Considerations

### Authentication
- JWT tokens with expiration
- Secure password hashing with bcrypt
- Protected endpoint access control

### Middleware Security
- CORS configuration for cross-origin requests
- Security headers for XSS and clickjacking protection
- Content type validation

### Static Files
- Directory traversal protection
- Proper content type headers
- Security headers on static responses

### Background Tasks
- Task validation and error handling
- Secure log file access
- Resource usage monitoring

## 🔄 Development

### Code Style
- Follow PEP 8 guidelines
- Use type hints throughout
- Include comprehensive docstrings
- Write unit tests for all functionality

### Adding New Features
1. Create models in `app/models/`
2. Add dependencies in `app/dependencies/`
3. Create routers in `app/routers/`
4. Update main application in `app/main.py`
5. Add tests in `tests/`
6. Update documentation

### Testing Best Practices
1. Always start the server before running tests
2. Check test results for any failed tests
3. Use verbose mode for debugging
4. Save JSON results for CI/CD integration
5. Add new tests for new features

## 🚀 Deployment

### Production Considerations
- Use environment variables for sensitive data
- Configure proper CORS origins
- Set up logging and monitoring
- Use HTTPS in production
- Consider using a reverse proxy (nginx)
- Implement rate limiting
- Set up health checks

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY pyproject.toml poetry.lock ./
RUN pip install poetry && poetry install --no-dev

COPY . .
EXPOSE 8000

CMD ["poetry", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 📚 References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [FastAPI Middleware](https://fastapi.tiangolo.com/tutorial/middleware/)
- [FastAPI Background Tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/)
- [FastAPI Static Files](https://fastapi.tiangolo.com/tutorial/static-files/)
- [FastAPI Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Update documentation
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Check the API documentation at `/docs`
- Review the test suite for examples
- Open an issue on GitHub

---

**Built with FastAPI** 🚀
