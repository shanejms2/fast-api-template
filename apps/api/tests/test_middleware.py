#!/usr/bin/env python3
"""
Middleware Test Suite

This test suite validates the middleware functionality including:
- Process time tracking
- Security headers
- CORS configuration
- Request logging
"""

import requests
import json
import time
from typing import Dict, Any, Optional
from datetime import datetime

BASE_URL = "http://localhost:8000"


class MiddlewareTestSuite:
    """Middleware functionality test suite"""
    
    def __init__(self):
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
    
    def test_process_time_header(self) -> bool:
        """Test that X-Process-Time header is present and valid"""
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=5)
            
            if response.status_code == 200:
                process_time = response.headers.get('x-process-time')
                if process_time:
                    try:
                        float(process_time)
                        self.log_test("Process Time Header", True, f"Value: {process_time}s")
                        return True
                    except ValueError:
                        self.log_test("Process Time Header", False, "Invalid numeric value")
                        return False
                else:
                    self.log_test("Process Time Header", False, "Header not present")
                    return False
            else:
                self.log_test("Process Time Header", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Process Time Header", False, f"Error: {str(e)}")
            return False
    
    def test_security_headers(self) -> bool:
        """Test that security headers are present"""
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=5)
            
            if response.status_code == 200:
                required_headers = {
                    'x-content-type-options': 'nosniff',
                    'x-frame-options': 'DENY',
                    'x-xss-protection': '1; mode=block',
                    'referrer-policy': 'strict-origin-when-cross-origin'
                }
                
                missing_headers = []
                for header, expected_value in required_headers.items():
                    actual_value = response.headers.get(header)
                    if actual_value != expected_value:
                        missing_headers.append(f"{header}: expected '{expected_value}', got '{actual_value}'")
                
                if not missing_headers:
                    self.log_test("Security Headers", True, "All security headers present and correct")
                    return True
                else:
                    self.log_test("Security Headers", False, f"Missing/incorrect: {', '.join(missing_headers)}")
                    return False
            else:
                self.log_test("Security Headers", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Security Headers", False, f"Error: {str(e)}")
            return False
    
    def test_cors_headers(self) -> bool:
        """Test CORS headers are present"""
        try:
            headers = {"Origin": "http://localhost:3000"}
            response = requests.get(f"{BASE_URL}/health", headers=headers, timeout=5)
            
            if response.status_code == 200:
                cors_headers = ['access-control-allow-origin', 'access-control-allow-credentials']
                missing_headers = []
                
                for header in cors_headers:
                    if header not in response.headers:
                        missing_headers.append(header)
                
                if not missing_headers:
                    self.log_test("CORS Headers", True, "CORS headers present")
                    return True
                else:
                    self.log_test("CORS Headers", False, f"Missing: {', '.join(missing_headers)}")
                    return False
            else:
                self.log_test("CORS Headers", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("CORS Headers", False, f"Error: {str(e)}")
            return False
    
    def test_process_time_accuracy(self) -> bool:
        """Test that process time is reasonable"""
        try:
            # Test multiple endpoints to check process time variations
            endpoints = ["/health", "/users/me", "/items/"]
            all_reasonable = True
            
            for endpoint in endpoints:
                response = requests.get(f"{BASE_URL}{endpoint}", timeout=5)
                process_time = response.headers.get('x-process-time')
                
                if process_time:
                    try:
                        time_value = float(process_time)
                        # Process time should be reasonable (less than 1 second for simple endpoints)
                        if time_value > 1.0:
                            self.log_test(f"Process Time Accuracy - {endpoint}", False, f"Too high: {time_value}s")
                            all_reasonable = False
                        elif time_value < 0:
                            self.log_test(f"Process Time Accuracy - {endpoint}", False, f"Negative: {time_value}s")
                            all_reasonable = False
                    except ValueError:
                        self.log_test(f"Process Time Accuracy - {endpoint}", False, "Invalid numeric value")
                        all_reasonable = False
                else:
                    self.log_test(f"Process Time Accuracy - {endpoint}", False, "Header missing")
                    all_reasonable = False
            
            if all_reasonable:
                self.log_test("Process Time Accuracy", True, "All process times are reasonable")
                return True
            else:
                return False
                
        except Exception as e:
            self.log_test("Process Time Accuracy", False, f"Error: {str(e)}")
            return False
    
    def test_middleware_on_different_endpoints(self) -> bool:
        """Test middleware works on different types of endpoints"""
        try:
            endpoints_to_test = [
                ("/health", "GET", 200),
                ("/token", "POST", 401),  # No credentials provided
                ("/users/me", "GET", 401),  # No auth
            ]
            
            all_working = True
            
            for endpoint, method, expected_status in endpoints_to_test:
                if method == "GET":
                    response = requests.get(f"{BASE_URL}{endpoint}", timeout=5)
                elif method == "POST":
                    # For /token endpoint, we need to send form data
                    if endpoint == "/token":
                        response = requests.post(
                            f"{BASE_URL}{endpoint}",
                            data={"username": "test", "password": "test"},
                            headers={"Content-Type": "application/x-www-form-urlencoded"},
                            timeout=5
                        )
                    else:
                        response = requests.post(f"{BASE_URL}{endpoint}", timeout=5)
                
                # Check if middleware headers are present
                middleware_headers = ['x-process-time', 'x-content-type-options', 'x-frame-options']
                missing_headers = [h for h in middleware_headers if h not in response.headers]
                
                if missing_headers:
                    self.log_test(f"Middleware on {endpoint}", False, f"Missing headers: {missing_headers}")
                    all_working = False
                elif response.status_code != expected_status:
                    self.log_test(f"Middleware on {endpoint}", False, f"Expected {expected_status}, got {response.status_code}")
                    all_working = False
            
            if all_working:
                self.log_test("Middleware on Different Endpoints", True, "All endpoints have middleware headers")
                return True
            else:
                return False
                
        except Exception as e:
            self.log_test("Middleware on Different Endpoints", False, f"Error: {str(e)}")
            return False
    
    def test_authentication_with_middleware(self) -> bool:
        """Test that authentication still works with middleware"""
        try:
            # Login to get token
            login_response = requests.post(
                f"{BASE_URL}/token",
                data={"username": "johndoe", "password": "secret"},
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=5
            )
            
            if login_response.status_code == 200:
                token_data = login_response.json()
                token = token_data.get("access_token")
                
                if token:
                    # Test protected endpoint with token
                    headers = {"Authorization": f"Bearer {token}"}
                    response = requests.get(f"{BASE_URL}/users/me", headers=headers, timeout=5)
                    
                    if response.status_code == 200:
                        # Check middleware headers are present
                        if 'x-process-time' in response.headers:
                            self.log_test("Authentication with Middleware", True, "Auth works with middleware headers")
                            return True
                        else:
                            self.log_test("Authentication with Middleware", False, "Missing middleware headers")
                            return False
                    else:
                        self.log_test("Authentication with Middleware", False, f"Protected endpoint failed: {response.status_code}")
                        return False
                else:
                    self.log_test("Authentication with Middleware", False, "No token received")
                    return False
            else:
                self.log_test("Authentication with Middleware", False, f"Login failed: {login_response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Authentication with Middleware", False, f"Error: {str(e)}")
            return False
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all middleware tests"""
        print("🔧 Starting Middleware Test Suite")
        print("=" * 60)
        
        # Test server health first
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=5)
            if response.status_code != 200:
                print("❌ Server is not available. Please start the server first.")
                return {"success": False, "tests": self.test_results}
        except Exception:
            print("❌ Server is not available. Please start the server first.")
            return {"success": False, "tests": self.test_results}
        
        # Run all middleware tests
        self.test_process_time_header()
        self.test_security_headers()
        self.test_cors_headers()
        self.test_process_time_accuracy()
        self.test_middleware_on_different_endpoints()
        self.test_authentication_with_middleware()
        
        # Calculate results
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - passed_tests
        
        print("\n" + "=" * 60)
        print("📊 Middleware Test Results Summary")
        print("=" * 60)
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests == 0:
            print("\n🎉 All middleware tests passed! Middleware is working correctly.")
        else:
            print(f"\n⚠️  {failed_tests} test(s) failed. Please check the middleware implementation.")
        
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
    test_suite = MiddlewareTestSuite()
    results = test_suite.run_all_tests()
    
    # Exit with appropriate code
    exit(0 if results["success"] else 1)


if __name__ == "__main__":
    main()
