#!/usr/bin/env python3
"""
FastAPI TestClient-based tests for the NumbersMadeEasy API

This module uses the recommended FastAPI testing approach with:
- TestClient from fastapi.testclient
- pytest conventions
- Direct application import
- Standard assert statements
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestHealth:
    """Test health and status endpoints"""
    
    def test_read_main(self):
        """Test the root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "NumbersMadeEasy API" in data["message"]
    
    def test_health_check(self):
        """Test the health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "message" in data
        assert "version" in data


class TestAuthentication:
    """Test authentication endpoints"""
    
    def test_login_success(self):
        """Test successful user login"""
        response = client.post(
            "/token",
            data={"username": "johndoe", "password": "secret"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert len(data["access_token"]) > 0
    
    def test_login_wrong_password(self):
        """Test login with wrong password"""
        response = client.post(
            "/token",
            data={"username": "johndoe", "password": "wrongpassword"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_login_nonexistent_user(self):
        """Test login with nonexistent user"""
        response = client.post(
            "/token",
            data={"username": "nonexistent", "password": "anypassword"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_create_user_success(self):
        """Test successful user creation"""
        import time
        timestamp = int(time.time())
        username = f"testuser_{timestamp}"
        
        response = client.post(
            "/users/create",
            json={
                "username": username,
                "password": "testpassword",
                "email": f"{username}@example.com",
                "full_name": f"Test User {timestamp}"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == username
        assert "message" in data
        assert "User created successfully" in data["message"]
    
    def test_create_duplicate_user(self):
        """Test creating user with existing username"""
        response = client.post(
            "/users/create",
            json={
                "username": "johndoe",  # Existing user
                "password": "anypassword",
                "email": "test@example.com",
                "full_name": "Test User"
            }
        )
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
        assert "already exists" in data["detail"]


class TestProtectedEndpoints:
    """Test endpoints that require authentication"""
    
    def get_auth_token(self):
        """Helper method to get authentication token"""
        response = client.post(
            "/token",
            data={"username": "johndoe", "password": "secret"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert response.status_code == 200
        return response.json()["access_token"]
    
    def test_users_me_with_token(self):
        """Test accessing /users/me with valid token"""
        token = self.get_auth_token()
        response = client.get(
            "/users/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "johndoe"
        assert "email" in data
        assert "full_name" in data
    
    def test_users_me_without_token(self):
        """Test accessing /users/me without token"""
        response = client.get("/users/me")
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_users_me_with_invalid_token(self):
        """Test accessing /users/me with invalid token"""
        response = client.get(
            "/users/me",
            headers={"Authorization": "Bearer invalid_token"}
        )
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_users_me_items_with_token(self):
        """Test accessing /users/me/items with valid token"""
        token = self.get_auth_token()
        response = client.get(
            "/users/me/items",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
        assert "item_id" in data[0]
        assert "owner" in data[0]
    
    def test_items_with_token(self):
        """Test accessing /items/ with valid token"""
        token = self.get_auth_token()
        response = client.get(
            "/items/",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert isinstance(data["items"], list)


class TestBackgroundTasks:
    """Test background tasks functionality"""
    
    def get_auth_token(self):
        """Helper method to get authentication token"""
        response = client.post(
            "/token",
            data={"username": "johndoe", "password": "secret"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert response.status_code == 200
        return response.json()["access_token"]
    
    def test_notification_background_task(self):
        """Test notification background task"""
        token = self.get_auth_token()
        response = client.post(
            "/demo/notification",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "email": "test@example.com",
                "message": "Test notification from background task"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "Notification sent in the background" in data["message"]
        assert data["email"] == "test@example.com"
        assert "sender" in data
    
    def test_user_activity_background_task(self):
        """Test user activity background task"""
        token = self.get_auth_token()
        response = client.post(
            "/demo/user-activity",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "action": "test_action",
                "details": "Test activity details"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "background" in data["message"].lower()
        assert data["action"] == "test_action"
    
    def test_cleanup_background_task(self):
        """Test cleanup background task"""
        token = self.get_auth_token()
        response = client.post(
            "/demo/cleanup",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "temp_files": ["file1.txt", "file2.txt", "file3.txt"]
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "background" in data["message"].lower()
        assert data["files_count"] == 3
    
    def test_welcome_email_background_task(self):
        """Test welcome email background task"""
        token = self.get_auth_token()
        response = client.post(
            "/demo/welcome-email",
            headers={"Authorization": f"Bearer {token}"},
            json={}
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "background" in data["message"].lower()
        assert "email" in data
    
    def test_statistics_background_task(self):
        """Test statistics background task"""
        token = self.get_auth_token()
        response = client.post(
            "/demo/statistics",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "action_type": "test_statistics"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "background" in data["message"].lower()
        assert data["action_type"] == "test_statistics"
    
    def test_background_task_logs_endpoint(self):
        """Test the background task logs endpoint"""
        token = self.get_auth_token()
        response = client.get(
            "/demo/logs",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "logs" in data
        assert isinstance(data["logs"], dict)
        assert "message" in data
        assert "Background task logs" in data["message"]


class TestStaticFiles:
    """Test static files functionality"""
    
    def test_css_file_serving(self):
        """Test CSS file serving"""
        response = client.get("/static/css/style.css")
        assert response.status_code == 200
        assert response.headers["content-type"] == "text/css; charset=utf-8"
        content = response.text
        assert "NumbersMadeEasy API" in content
        assert ":root" in content
    
    def test_javascript_file_serving(self):
        """Test JavaScript file serving"""
        response = client.get("/static/js/app.js")
        assert response.status_code == 200
        assert "text/javascript" in response.headers["content-type"]
        content = response.text
        assert "NumbersMadeEasy API" in content
        assert "class APIUtils" in content
    
    def test_svg_image_serving(self):
        """Test SVG image serving"""
        response = client.get("/static/images/logo.svg")
        assert response.status_code == 200
        assert "image/svg+xml" in response.headers["content-type"]
        content = response.text
        assert "<svg" in content
        assert "NumbersMadeEasy" in content
    
    def test_documentation_file_serving(self):
        """Test documentation file serving"""
        response = client.get("/static/docs/README.md")
        assert response.status_code == 404  # File was deleted during consolidation
    
    def test_nonexistent_file_handling(self):
        """Test handling of nonexistent static files"""
        response = client.get("/static/nonexistent/file.txt")
        assert response.status_code == 404
    
    def test_static_demo_main_page(self):
        """Test static demo main page"""
        response = client.get("/static-demo/")
        assert response.status_code == 200
        content = response.text
        assert "<html" in content
        assert "Static Files Demonstration" in content
        assert "/static/css/style.css" in content
        assert "/static/js/app.js" in content
    
    def test_static_demo_health_page(self):
        """Test static demo health page"""
        response = client.get("/static-demo/health")
        assert response.status_code == 200
        content = response.text
        assert "<html" in content
        assert "Interactive Health Check" in content
        assert "health-check" in content
    
    def test_static_demo_docs_page(self):
        """Test static demo documentation page"""
        response = client.get("/static-demo/docs")
        assert response.status_code == 200
        content = response.text
        assert "<html" in content
        assert "API Documentation" in content
        assert "NumbersMadeEasy API" in content


class TestMiddleware:
    """Test middleware functionality"""
    
    def test_process_time_header(self):
        """Test that X-Process-Time header is present"""
        response = client.get("/health")
        assert response.status_code == 200
        assert "x-process-time" in response.headers
        process_time = response.headers["x-process-time"]
        assert float(process_time) >= 0
    
    def test_security_headers(self):
        """Test that security headers are present"""
        response = client.get("/health")
        assert response.status_code == 200
        
        # Check security headers
        assert response.headers["x-content-type-options"] == "nosniff"
        assert response.headers["x-frame-options"] == "DENY"
        assert response.headers["x-xss-protection"] == "1; mode=block"
        assert response.headers["referrer-policy"] == "strict-origin-when-cross-origin"
    
    def test_cors_headers(self):
        """Test CORS headers are present"""
        response = client.get("/health", headers={"Origin": "http://localhost:3000"})
        assert response.status_code == 200
        assert "access-control-allow-origin" in response.headers
        assert "access-control-allow-credentials" in response.headers
    
    def test_middleware_on_different_endpoints(self):
        """Test middleware works on different types of endpoints"""
        endpoints = ["/health", "/users/me", "/items/"]
        
        for endpoint in endpoints:
            response = client.get(endpoint)
            # Check if middleware headers are present
            assert "x-process-time" in response.headers
            assert "x-content-type-options" in response.headers
            assert "x-frame-options" in response.headers


class TestErrorHandling:
    """Test error handling and edge cases"""
    
    def test_404_not_found(self):
        """Test 404 error handling"""
        response = client.get("/nonexistent-endpoint")
        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
    
    def test_method_not_allowed(self):
        """Test method not allowed error"""
        response = client.post("/health")
        assert response.status_code == 405
        data = response.json()
        assert "detail" in data
    
    def test_validation_error(self):
        """Test validation error handling"""
        response = client.post(
            "/users/create",
            json={"invalid": "data"}
        )
        assert response.status_code == 422
        data = response.json()
        assert "detail" in data


if __name__ == "__main__":
    pytest.main([__file__])
