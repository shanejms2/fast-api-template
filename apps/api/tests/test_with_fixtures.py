#!/usr/bin/env python3
"""
Example tests using pytest fixtures

This file demonstrates how to use the shared fixtures defined in conftest.py
for cleaner, more maintainable tests.
"""

import pytest


class TestAuthenticationWithFixtures:
    """Test authentication using fixtures"""
    
    def test_login_success(self, client):
        """Test successful user login using client fixture"""
        response = client.post(
            "/token",
            data={"username": "johndoe", "password": "secret"},
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
    
    def test_protected_endpoint_with_fixture(self, client, auth_headers):
        """Test protected endpoint using auth_headers fixture"""
        response = client.get("/users/me", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "johndoe"
    
    def test_create_user_with_fixture(self, client, test_user_data):
        """Test user creation using test_user_data fixture"""
        response = client.post("/users/create", json=test_user_data)
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == test_user_data["username"]


class TestBackgroundTasksWithFixtures:
    """Test background tasks using fixtures"""
    
    def test_notification_with_fixtures(self, client, auth_headers, notification_data):
        """Test notification background task using fixtures"""
        response = client.post(
            "/demo/notification",
            headers=auth_headers,
            json=notification_data
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == notification_data["email"]
        assert "message" in data
    
    def test_user_activity_with_fixtures(self, client, auth_headers, user_activity_data):
        """Test user activity background task using fixtures"""
        response = client.post(
            "/demo/user-activity",
            headers=auth_headers,
            json=user_activity_data
        )
        assert response.status_code == 200
        data = response.json()
        assert data["action"] == user_activity_data["action"]
    
    def test_cleanup_with_fixtures(self, client, auth_headers, cleanup_data):
        """Test cleanup background task using fixtures"""
        response = client.post(
            "/demo/cleanup",
            headers=auth_headers,
            json=cleanup_data
        )
        assert response.status_code == 200
        data = response.json()
        assert data["files_count"] == len(cleanup_data["temp_files"])
    
    def test_statistics_with_fixtures(self, client, auth_headers, statistics_data):
        """Test statistics background task using fixtures"""
        response = client.post(
            "/demo/statistics",
            headers=auth_headers,
            json=statistics_data
        )
        assert response.status_code == 200
        data = response.json()
        assert data["action_type"] == statistics_data["action_type"]


class TestStaticFilesWithFixtures:
    """Test static files using fixtures"""
    
    def test_static_files_serving(self, client):
        """Test static file serving using client fixture"""
        # Test CSS file
        response = client.get("/static/css/style.css")
        assert response.status_code == 200
        assert "text/css" in response.headers["content-type"]
        
        # Test JavaScript file
        response = client.get("/static/js/app.js")
        assert response.status_code == 200
        assert "text/javascript" in response.headers["content-type"]
        
        # Test SVG file
        response = client.get("/static/images/logo.svg")
        assert response.status_code == 200
        assert "image/svg+xml" in response.headers["content-type"]
    
    def test_static_demo_pages(self, client):
        """Test static demo pages using client fixture"""
        # Test main demo page
        response = client.get("/static-demo/")
        assert response.status_code == 200
        assert "Static Files Demonstration" in response.text
        
        # Test health demo page
        response = client.get("/static-demo/health")
        assert response.status_code == 200
        assert "Interactive Health Check" in response.text
        
        # Test docs demo page
        response = client.get("/static-demo/docs")
        assert response.status_code == 200
        assert "API Documentation" in response.text


class TestMiddlewareWithFixtures:
    """Test middleware using fixtures"""
    
    def test_middleware_headers(self, client):
        """Test middleware headers using client fixture"""
        response = client.get("/health")
        assert response.status_code == 200
        
        # Check process time header
        assert "x-process-time" in response.headers
        assert float(response.headers["x-process-time"]) >= 0
        
        # Check security headers
        assert response.headers["x-content-type-options"] == "nosniff"
        assert response.headers["x-frame-options"] == "DENY"
        assert response.headers["x-xss-protection"] == "1; mode=block"
        assert response.headers["referrer-policy"] == "strict-origin-when-cross-origin"
    
    def test_cors_headers(self, client):
        """Test CORS headers using client fixture"""
        response = client.get(
            "/health",
            headers={"Origin": "http://localhost:3000"}
        )
        assert response.status_code == 200
        assert "access-control-allow-origin" in response.headers
        assert "access-control-allow-credentials" in response.headers


@pytest.mark.slow
class TestSlowTests:
    """Example of slow tests that can be skipped with -m 'not slow'"""
    
    def test_slow_operation(self, client):
        """Example slow test"""
        import time
        time.sleep(0.1)  # Simulate slow operation
        response = client.get("/health")
        assert response.status_code == 200


@pytest.mark.integration
class TestIntegrationTests:
    """Example of integration tests"""
    
    def test_full_user_workflow(self, client, test_user_data):
        """Test complete user workflow: create, login, access protected endpoint"""
        # Create user
        create_response = client.post("/users/create", json=test_user_data)
        assert create_response.status_code == 200
        
        # Login with new user
        login_response = client.post(
            "/token",
            data={
                "username": test_user_data["username"],
                "password": test_user_data["password"]
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        
        # Access protected endpoint
        protected_response = client.get(
            "/users/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert protected_response.status_code == 200
        user_data = protected_response.json()
        assert user_data["username"] == test_user_data["username"]
