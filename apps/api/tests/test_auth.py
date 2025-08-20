#!/usr/bin/env python3
"""
Comprehensive Authentication Test Suite

This test suite covers all aspects of the JWT OAuth2 authentication system:
- User authentication and login
- JWT token creation and validation
- Protected endpoint access
- Security features and error handling
- User management
"""

import requests
import json
import time
from typing import Dict, Any, Optional
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000"


class AuthTestSuite:
    """Comprehensive authentication test suite"""
    
    def __init__(self):
        self.test_users = {
            "active_user": {
                "username": "johndoe",
                "password": "secret",
                "email": "johndoe@example.com",
                "full_name": "John Doe"
            },
            "disabled_user": {
                "username": "alice",
                "password": "secret2",
                "email": "alice@example.com",
                "full_name": "Alice Wonderson"
            }
        }
        self.test_results = []
    
    def log_test(self, test_name: str, success: bool, details: str = ""):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        result = {
            "test": test_name,
            "status": status,
            "success": success,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        print(f"{status} {test_name}")
        if details:
            print(f"   {details}")
    
    def test_server_health(self) -> bool:
        """Test server health endpoint"""
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=5)
            if response.status_code == 200:
                data = response.json()
                self.log_test("Server Health Check", True, f"Status: {data.get('status')}")
                return True
            else:
                self.log_test("Server Health Check", False, f"Status code: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Server Health Check", False, f"Error: {str(e)}")
            return False
    
    def test_user_login(self, user_type: str) -> Optional[str]:
        """Test user login and return JWT token"""
        user = self.test_users[user_type]
        
        try:
            response = requests.post(
                f"{BASE_URL}/token",
                data={
                    "username": user["username"],
                    "password": user["password"]
                },
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=5
            )
            
            if response.status_code == 200:
                token_data = response.json()
                token = token_data.get("access_token")
                token_type = token_data.get("token_type")
                
                if token and token_type == "bearer":
                    self.log_test(
                        f"Login - {user_type}", 
                        True, 
                        f"Token length: {len(token)} chars"
                    )
                    return token
                else:
                    self.log_test(
                        f"Login - {user_type}", 
                        False, 
                        "Invalid token response format"
                    )
                    return None
            else:
                self.log_test(
                    f"Login - {user_type}", 
                    False, 
                    f"Status code: {response.status_code}"
                )
                return None
                
        except Exception as e:
            self.log_test(f"Login - {user_type}", False, f"Error: {str(e)}")
            return None
    
    def test_jwt_token_structure(self, token: str) -> bool:
        """Test JWT token structure and decode payload"""
        try:
            # Check if token has 3 parts (header.payload.signature)
            parts = token.split('.')
            if len(parts) != 3:
                self.log_test("JWT Token Structure", False, "Token doesn't have 3 parts")
                return False
            
            # Try to decode payload
            import base64
            payload = parts[1]
            # Add padding if needed
            payload_padded = payload + '=' * (4 - len(payload) % 4)
            decoded_payload = base64.urlsafe_b64decode(payload_padded)
            payload_data = json.loads(decoded_payload)
            
            # Check required fields
            required_fields = ["sub", "exp"]
            missing_fields = [field for field in required_fields if field not in payload_data]
            
            if missing_fields:
                self.log_test("JWT Token Structure", False, f"Missing fields: {missing_fields}")
                return False
            
            # Check expiration
            exp_time = datetime.fromtimestamp(payload_data["exp"])
            now = datetime.now()
            
            if exp_time <= now:
                self.log_test("JWT Token Structure", False, "Token has expired")
                return False
            
            self.log_test(
                "JWT Token Structure", 
                True, 
                f"Subject: {payload_data['sub']}, Expires: {exp_time}"
            )
            return True
            
        except Exception as e:
            self.log_test("JWT Token Structure", False, f"Error: {str(e)}")
            return False
    
    def test_protected_endpoint(self, token: str, endpoint: str, expected_status: int = 200) -> bool:
        """Test accessing a protected endpoint"""
        try:
            headers = {"Authorization": f"Bearer {token}"}
            response = requests.get(f"{BASE_URL}{endpoint}", headers=headers, timeout=5)
            
            if response.status_code == expected_status:
                self.log_test(
                    f"Protected Endpoint - {endpoint}", 
                    True, 
                    f"Status: {response.status_code}"
                )
                return True
            else:
                self.log_test(
                    f"Protected Endpoint - {endpoint}", 
                    False, 
                    f"Expected {expected_status}, got {response.status_code}"
                )
                return False
                
        except Exception as e:
            self.log_test(f"Protected Endpoint - {endpoint}", False, f"Error: {str(e)}")
            return False
    
    def test_invalid_token(self) -> bool:
        """Test access with invalid token"""
        try:
            headers = {"Authorization": "Bearer invalid_token_here"}
            response = requests.get(f"{BASE_URL}/users/me", headers=headers, timeout=5)
            
            if response.status_code == 401:
                self.log_test("Invalid Token Rejection", True, "Correctly rejected invalid token")
                return True
            else:
                self.log_test(
                    "Invalid Token Rejection", 
                    False, 
                    f"Expected 401, got {response.status_code}"
                )
                return False
                
        except Exception as e:
            self.log_test("Invalid Token Rejection", False, f"Error: {str(e)}")
            return False
    
    def test_missing_token(self) -> bool:
        """Test access without token"""
        try:
            response = requests.get(f"{BASE_URL}/users/me", timeout=5)
            
            if response.status_code == 401:
                self.log_test("Missing Token Rejection", True, "Correctly rejected missing token")
                return True
            else:
                self.log_test(
                    "Missing Token Rejection", 
                    False, 
                    f"Expected 401, got {response.status_code}"
                )
                return False
                
        except Exception as e:
            self.log_test("Missing Token Rejection", False, f"Error: {str(e)}")
            return False
    
    def test_wrong_password(self) -> bool:
        """Test login with wrong password"""
        try:
            response = requests.post(
                f"{BASE_URL}/token",
                data={
                    "username": "johndoe",
                    "password": "wrongpassword"
                },
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=5
            )
            
            if response.status_code == 401:
                self.log_test("Wrong Password Rejection", True, "Correctly rejected wrong password")
                return True
            else:
                self.log_test(
                    "Wrong Password Rejection", 
                    False, 
                    f"Expected 401, got {response.status_code}"
                )
                return False
                
        except Exception as e:
            self.log_test("Wrong Password Rejection", False, f"Error: {str(e)}")
            return False
    
    def test_nonexistent_user(self) -> bool:
        """Test login with nonexistent user"""
        try:
            response = requests.post(
                f"{BASE_URL}/token",
                data={
                    "username": "nonexistent",
                    "password": "anypassword"
                },
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=5
            )
            
            if response.status_code == 401:
                self.log_test("Nonexistent User Rejection", True, "Correctly rejected nonexistent user")
                return True
            else:
                self.log_test(
                    "Nonexistent User Rejection", 
                    False, 
                    f"Expected 401, got {response.status_code}"
                )
                return False
                
        except Exception as e:
            self.log_test("Nonexistent User Rejection", False, f"Error: {str(e)}")
            return False
    
    def test_disabled_user_access(self, token: str) -> bool:
        """Test that disabled user cannot access protected endpoints"""
        try:
            headers = {"Authorization": f"Bearer {token}"}
            response = requests.get(f"{BASE_URL}/users/me", headers=headers, timeout=5)
            
            if response.status_code == 400:
                error_data = response.json()
                if "Inactive user" in error_data.get("detail", ""):
                    self.log_test("Disabled User Block", True, "Correctly blocked disabled user")
                    return True
                else:
                    self.log_test("Disabled User Block", False, "Wrong error message")
                    return False
            else:
                self.log_test(
                    "Disabled User Block", 
                    False, 
                    f"Expected 400, got {response.status_code}"
                )
                return False
                
        except Exception as e:
            self.log_test("Disabled User Block", False, f"Error: {str(e)}")
            return False
    
    def test_user_creation(self) -> bool:
        """Test creating a new user"""
        try:
            # Create unique username
            timestamp = int(time.time())
            username = f"testuser_{timestamp}"
            
            response = requests.post(
                f"{BASE_URL}/users/create",
                params={
                    "username": username,
                    "password": "testpassword",
                    "email": f"{username}@example.com",
                    "full_name": f"Test User {timestamp}"
                },
                timeout=5
            )
            
            if response.status_code == 200:
                user_data = response.json()
                if user_data.get("username") == username:
                    self.log_test("User Creation", True, f"Created user: {username}")
                    
                    # Test login with new user
                    login_response = requests.post(
                        f"{BASE_URL}/token",
                        data={
                            "username": username,
                            "password": "testpassword"
                        },
                        headers={"Content-Type": "application/x-www-form-urlencoded"},
                        timeout=5
                    )
                    
                    if login_response.status_code == 200:
                        self.log_test("New User Login", True, "New user can login successfully")
                        return True
                    else:
                        self.log_test("New User Login", False, "New user cannot login")
                        return False
                else:
                    self.log_test("User Creation", False, "Wrong username in response")
                    return False
            else:
                self.log_test("User Creation", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("User Creation", False, f"Error: {str(e)}")
            return False
    
    def test_duplicate_user_creation(self) -> bool:
        """Test creating a user with existing username"""
        try:
            response = requests.post(
                f"{BASE_URL}/users/create",
                params={
                    "username": "johndoe",  # Existing user
                    "password": "anypassword",
                    "email": "test@example.com"
                },
                timeout=5
            )
            
            if response.status_code == 400:
                error_data = response.json()
                if "already exists" in error_data.get("detail", ""):
                    self.log_test("Duplicate User Rejection", True, "Correctly rejected duplicate username")
                    return True
                else:
                    self.log_test("Duplicate User Rejection", False, "Wrong error message")
                    return False
            else:
                self.log_test(
                    "Duplicate User Rejection", 
                    False, 
                    f"Expected 400, got {response.status_code}"
                )
                return False
                
        except Exception as e:
            self.log_test("Duplicate User Rejection", False, f"Error: {str(e)}")
            return False
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all authentication tests"""
        print("🚀 Starting Authentication Test Suite")
        print("=" * 60)
        
        # Test server health first
        if not self.test_server_health():
            print("❌ Server is not available. Please start the server first.")
            return {"success": False, "tests": self.test_results}
        
        # Test active user login
        active_token = self.test_user_login("active_user")
        if active_token:
            # Test JWT token structure
            self.test_jwt_token_structure(active_token)
            
            # Test protected endpoints
            self.test_protected_endpoint(active_token, "/users/me")
            self.test_protected_endpoint(active_token, "/users/me/items")
            self.test_protected_endpoint(active_token, "/items/")
        
        # Test disabled user
        disabled_token = self.test_user_login("disabled_user")
        if disabled_token:
            self.test_disabled_user_access(disabled_token)
        
        # Test security features
        self.test_invalid_token()
        self.test_missing_token()
        self.test_wrong_password()
        self.test_nonexistent_user()
        
        # Test user management
        self.test_user_creation()
        self.test_duplicate_user_creation()
        
        # Calculate results
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - passed_tests
        
        print("\n" + "=" * 60)
        print("📊 Test Results Summary")
        print("=" * 60)
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests == 0:
            print("\n🎉 All tests passed! Authentication system is working correctly.")
        else:
            print(f"\n⚠️  {failed_tests} test(s) failed. Please check the implementation.")
        
        return {
            "success": failed_tests == 0,
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": (passed_tests/total_tests)*100,
            "tests": self.test_results
        }


def main():
    """Main test runner"""
    test_suite = AuthTestSuite()
    results = test_suite.run_all_tests()
    
    # Exit with appropriate code
    exit(0 if results["success"] else 1)


if __name__ == "__main__":
    main()
