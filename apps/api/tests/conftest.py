#!/usr/bin/env python3
"""
Pytest configuration and shared fixtures for the NumbersMadeEasy API tests

This file contains:
- Shared fixtures for authentication
- Test data setup
- Common test utilities
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """TestClient fixture for making requests to the FastAPI application"""
    return TestClient(app)


@pytest.fixture
def auth_token(client):
    """Fixture that provides an authentication token for testing protected endpoints"""
    response = client.post(
        "/token",
        data={"username": "johndoe", "password": "secret"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 200
    return response.json()["access_token"]


@pytest.fixture
def auth_headers(auth_token):
    """Fixture that provides authentication headers for testing protected endpoints"""
    return {"Authorization": f"Bearer {auth_token}"}


@pytest.fixture
def test_user_data():
    """Fixture that provides test user data for user creation tests"""
    import time
    timestamp = int(time.time())
    return {
        "username": f"testuser_{timestamp}",
        "password": "testpassword",
        "email": f"testuser_{timestamp}@example.com",
        "full_name": f"Test User {timestamp}"
    }


@pytest.fixture
def notification_data():
    """Fixture that provides test notification data"""
    return {
        "email": "test@example.com",
        "message": "Test notification message"
    }


@pytest.fixture
def user_activity_data():
    """Fixture that provides test user activity data"""
    return {
        "action": "test_action",
        "details": "Test activity details"
    }


@pytest.fixture
def cleanup_data():
    """Fixture that provides test cleanup data"""
    return {
        "temp_files": ["file1.txt", "file2.txt", "file3.txt"]
    }


@pytest.fixture
def statistics_data():
    """Fixture that provides test statistics data"""
    return {
        "action_type": "test_statistics"
    }
