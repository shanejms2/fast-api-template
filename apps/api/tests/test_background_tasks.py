#!/usr/bin/env python3
"""
Background Tasks Test Suite

This test suite validates the background tasks functionality including:
- Background task execution
- Log file creation
- Task integration with authentication
- Multiple background tasks
- Error handling
"""

import requests
import json
import time
import os
from typing import Dict, Any, Optional
from datetime import datetime

BASE_URL = "http://localhost:8000"


class BackgroundTasksTestSuite:
    """Background tasks functionality test suite"""
    
    def __init__(self):
        self.test_results = []
        self.auth_token = None
        self.log_files = [
            "notification_log.txt",
            "user_activity_log.txt", 
            "cleanup_log.txt",
            "email_log.txt",
            "statistics_log.txt"
        ]
    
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
    
    def authenticate_user(self) -> bool:
        """Authenticate user and get token for testing"""
        try:
            response = requests.post(
                f"{BASE_URL}/token",
                data={"username": "johndoe", "password": "secret"},
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=5
            )
            
            if response.status_code == 200:
                token_data = response.json()
                self.auth_token = token_data.get("access_token")
                if self.auth_token:
                    self.log_test("User Authentication", True, "Successfully authenticated")
                    return True
                else:
                    self.log_test("User Authentication", False, "No token received")
                    return False
            else:
                self.log_test("User Authentication", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("User Authentication", False, f"Error: {str(e)}")
            return False
    
    def check_log_file_exists(self, filename: str) -> bool:
        """Check if a log file exists and has content"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    content = f.read().strip()
                    if content:
                        return True
                    else:
                        return False
            return False
        except Exception:
            return False
    
    def get_log_file_content(self, filename: str) -> str:
        """Get content of a log file"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    return f.read().strip()
            return ""
        except Exception:
            return ""
    
    def test_notification_background_task(self) -> bool:
        """Test notification background task"""
        try:
            if not self.auth_token:
                self.log_test("Notification Background Task", False, "No authentication token")
                return False
            
            # Send notification request
            response = requests.post(
                f"{BASE_URL}/demo/notification",
                headers={
                    "Authorization": f"Bearer {self.auth_token}",
                    "Content-Type": "application/json"
                },
                json={
                    "email": "test@example.com",
                    "message": "Test notification from background task"
                },
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background task to complete
                time.sleep(0.5)
                
                # Check if log file was created
                if self.check_log_file_exists("notification_log.txt"):
                    log_content = self.get_log_file_content("notification_log.txt")
                    if "test@example.com" in log_content and "Test notification" in log_content:
                        self.log_test("Notification Background Task", True, "Log file created with correct content")
                        return True
                    else:
                        self.log_test("Notification Background Task", False, "Log content doesn't match")
                        return False
                else:
                    self.log_test("Notification Background Task", False, "Log file not created")
                    return False
            else:
                self.log_test("Notification Background Task", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Notification Background Task", False, f"Error: {str(e)}")
            return False
    
    def test_user_activity_background_task(self) -> bool:
        """Test user activity background task"""
        try:
            if not self.auth_token:
                self.log_test("User Activity Background Task", False, "No authentication token")
                return False
            
            # Send user activity request
            response = requests.post(
                f"{BASE_URL}/demo/user-activity",
                headers={
                    "Authorization": f"Bearer {self.auth_token}",
                    "Content-Type": "application/json"
                },
                json={
                    "action": "test_action",
                    "details": "Test activity details"
                },
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background task to complete
                time.sleep(0.5)
                
                # Check if log files were created
                activity_log_exists = self.check_log_file_exists("user_activity_log.txt")
                stats_log_exists = self.check_log_file_exists("statistics_log.txt")
                
                if activity_log_exists and stats_log_exists:
                    activity_content = self.get_log_file_content("user_activity_log.txt")
                    stats_content = self.get_log_file_content("statistics_log.txt")
                    
                    if "test_action" in activity_content and "activity_test_action" in stats_content:
                        self.log_test("User Activity Background Task", True, "Both log files created with correct content")
                        return True
                    else:
                        self.log_test("User Activity Background Task", False, "Log content doesn't match")
                        return False
                else:
                    self.log_test("User Activity Background Task", False, "Log files not created")
                    return False
            else:
                self.log_test("User Activity Background Task", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("User Activity Background Task", False, f"Error: {str(e)}")
            return False
    
    def test_cleanup_background_task(self) -> bool:
        """Test cleanup background task"""
        try:
            if not self.auth_token:
                self.log_test("Cleanup Background Task", False, "No authentication token")
                return False
            
            # Send cleanup request
            response = requests.post(
                f"{BASE_URL}/demo/cleanup",
                headers={
                    "Authorization": f"Bearer {self.auth_token}",
                    "Content-Type": "application/json"
                },
                json={
                    "temp_files": ["file1.txt", "file2.txt", "file3.txt"]
                },
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background task to complete
                time.sleep(0.5)
                
                # Check if log file was created
                if self.check_log_file_exists("cleanup_log.txt"):
                    log_content = self.get_log_file_content("cleanup_log.txt")
                    if "3 temp files" in log_content and "johndoe" in log_content:
                        self.log_test("Cleanup Background Task", True, "Log file created with correct content")
                        return True
                    else:
                        self.log_test("Cleanup Background Task", False, "Log content doesn't match")
                        return False
                else:
                    self.log_test("Cleanup Background Task", False, "Log file not created")
                    return False
            else:
                self.log_test("Cleanup Background Task", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Cleanup Background Task", False, f"Error: {str(e)}")
            return False
    
    def test_welcome_email_background_task(self) -> bool:
        """Test welcome email background task"""
        try:
            if not self.auth_token:
                self.log_test("Welcome Email Background Task", False, "No authentication token")
                return False
            
            # Send welcome email request
            response = requests.post(
                f"{BASE_URL}/demo/welcome-email",
                headers={
                    "Authorization": f"Bearer {self.auth_token}",
                    "Content-Type": "application/json"
                },
                json={},
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background task to complete
                time.sleep(0.5)
                
                # Check if log files were created
                email_log_exists = self.check_log_file_exists("email_log.txt")
                activity_log_exists = self.check_log_file_exists("user_activity_log.txt")
                
                if email_log_exists and activity_log_exists:
                    email_content = self.get_log_file_content("email_log.txt")
                    activity_content = self.get_log_file_content("user_activity_log.txt")
                    
                    if "welcome_email_sent" in activity_content and "johndoe@example.com" in email_content:
                        self.log_test("Welcome Email Background Task", True, "Both log files created with correct content")
                        return True
                    else:
                        self.log_test("Welcome Email Background Task", False, "Log content doesn't match")
                        return False
                else:
                    self.log_test("Welcome Email Background Task", False, "Log files not created")
                    return False
            else:
                self.log_test("Welcome Email Background Task", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Welcome Email Background Task", False, f"Error: {str(e)}")
            return False
    
    def test_statistics_background_task(self) -> bool:
        """Test statistics background task"""
        try:
            if not self.auth_token:
                self.log_test("Statistics Background Task", False, "No authentication token")
                return False
            
            # Send statistics request
            response = requests.post(
                f"{BASE_URL}/demo/statistics",
                headers={
                    "Authorization": f"Bearer {self.auth_token}",
                    "Content-Type": "application/json"
                },
                json={
                    "action_type": "test_statistics"
                },
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background task to complete
                time.sleep(0.5)
                
                # Check if log file was created
                if self.check_log_file_exists("statistics_log.txt"):
                    log_content = self.get_log_file_content("statistics_log.txt")
                    if "test_statistics" in log_content and "johndoe" in log_content:
                        self.log_test("Statistics Background Task", True, "Log file created with correct content")
                        return True
                    else:
                        self.log_test("Statistics Background Task", False, "Log content doesn't match")
                        return False
                else:
                    self.log_test("Statistics Background Task", False, "Log file not created")
                    return False
            else:
                self.log_test("Statistics Background Task", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Statistics Background Task", False, f"Error: {str(e)}")
            return False
    
    def test_background_task_logs_endpoint(self) -> bool:
        """Test the background task logs endpoint"""
        try:
            if not self.auth_token:
                self.log_test("Background Task Logs Endpoint", False, "No authentication token")
                return False
            
            # Get logs
            response = requests.get(
                f"{BASE_URL}/demo/logs",
                headers={"Authorization": f"Bearer {self.auth_token}"},
                timeout=5
            )
            
            if response.status_code == 200:
                logs_data = response.json()
                
                # Check if logs are present
                if "logs" in logs_data and isinstance(logs_data["logs"], dict):
                    log_files = logs_data["logs"]
                    
                    # Check if at least some log files have content
                    files_with_content = 0
                    for filename, content in log_files.items():
                        if content and content != "Log file not found (no background tasks run yet)":
                            files_with_content += 1
                    
                    if files_with_content > 0:
                        self.log_test("Background Task Logs Endpoint", True, f"Found {files_with_content} log files with content")
                        return True
                    else:
                        self.log_test("Background Task Logs Endpoint", False, "No log files with content found")
                        return False
                else:
                    self.log_test("Background Task Logs Endpoint", False, "Invalid response format")
                    return False
            else:
                self.log_test("Background Task Logs Endpoint", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Background Task Logs Endpoint", False, f"Error: {str(e)}")
            return False
    
    def test_authentication_with_background_tasks(self) -> bool:
        """Test that authentication endpoints include background tasks"""
        try:
            # Test login with background task
            response = requests.post(
                f"{BASE_URL}/token",
                data={"username": "johndoe", "password": "secret"},
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background task to complete
                time.sleep(0.5)
                
                # Check if user activity log was created
                if self.check_log_file_exists("user_activity_log.txt"):
                    log_content = self.get_log_file_content("user_activity_log.txt")
                    if "login" in log_content and "johndoe" in log_content:
                        self.log_test("Authentication with Background Tasks", True, "Login background task executed")
                        return True
                    else:
                        self.log_test("Authentication with Background Tasks", False, "Login background task not found in logs")
                        return False
                else:
                    self.log_test("Authentication with Background Tasks", False, "User activity log not created")
                    return False
            else:
                self.log_test("Authentication with Background Tasks", False, f"Login failed: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Authentication with Background Tasks", False, f"Error: {str(e)}")
            return False
    
    def test_user_creation_with_background_tasks(self) -> bool:
        """Test user creation with background tasks"""
        try:
            # Create unique username
            timestamp = int(time.time())
            username = f"testuser_{timestamp}"
            
            # Create user
            response = requests.post(
                f"{BASE_URL}/users/create",
                headers={"Content-Type": "application/json"},
                json={
                    "username": username,
                    "password": "testpassword",
                    "email": f"{username}@example.com",
                    "full_name": f"Test User {timestamp}"
                },
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background task to complete
                time.sleep(0.5)
                
                # Check if background task logs were created
                email_log_exists = self.check_log_file_exists("email_log.txt")
                activity_log_exists = self.check_log_file_exists("user_activity_log.txt")
                
                if email_log_exists and activity_log_exists:
                    email_content = self.get_log_file_content("email_log.txt")
                    activity_content = self.get_log_file_content("user_activity_log.txt")
                    
                    if username in email_content and "user_created" in activity_content:
                        self.log_test("User Creation with Background Tasks", True, "Background tasks executed for user creation")
                        return True
                    else:
                        self.log_test("User Creation with Background Tasks", False, "Background task content doesn't match")
                        return False
                else:
                    self.log_test("User Creation with Background Tasks", False, "Background task logs not created")
                    return False
            else:
                self.log_test("User Creation with Background Tasks", False, f"User creation failed: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("User Creation with Background Tasks", False, f"Error: {str(e)}")
            return False
    
    def test_multiple_background_tasks(self) -> bool:
        """Test that multiple background tasks can be executed in one request"""
        try:
            if not self.auth_token:
                self.log_test("Multiple Background Tasks", False, "No authentication token")
                return False
            
            # Send notification request (which triggers multiple background tasks)
            response = requests.post(
                f"{BASE_URL}/demo/notification",
                headers={
                    "Authorization": f"Bearer {self.auth_token}",
                    "Content-Type": "application/json"
                },
                json={
                    "email": "multi@example.com",
                    "message": "Test multiple background tasks"
                },
                timeout=5
            )
            
            if response.status_code == 200:
                # Wait a moment for background tasks to complete
                time.sleep(0.5)
                
                # Check if multiple log files were created
                notification_log_exists = self.check_log_file_exists("notification_log.txt")
                activity_log_exists = self.check_log_file_exists("user_activity_log.txt")
                
                if notification_log_exists and activity_log_exists:
                    notification_content = self.get_log_file_content("notification_log.txt")
                    activity_content = self.get_log_file_content("user_activity_log.txt")
                    
                    if "multi@example.com" in notification_content and "send_notification" in activity_content:
                        self.log_test("Multiple Background Tasks", True, "Multiple background tasks executed successfully")
                        return True
                    else:
                        self.log_test("Multiple Background Tasks", False, "Not all background tasks executed")
                        return False
                else:
                    self.log_test("Multiple Background Tasks", False, "Not all log files created")
                    return False
            else:
                self.log_test("Multiple Background Tasks", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Multiple Background Tasks", False, f"Error: {str(e)}")
            return False
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all background tasks tests"""
        print("🔄 Starting Background Tasks Test Suite")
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
        
        # Authenticate user first
        if not self.authenticate_user():
            print("❌ Authentication failed. Cannot run background task tests.")
            return {"success": False, "tests": self.test_results}
        
        # Run all background task tests
        self.test_notification_background_task()
        self.test_user_activity_background_task()
        self.test_cleanup_background_task()
        self.test_welcome_email_background_task()
        self.test_statistics_background_task()
        self.test_background_task_logs_endpoint()
        self.test_authentication_with_background_tasks()
        self.test_user_creation_with_background_tasks()
        self.test_multiple_background_tasks()
        
        # Calculate results
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - passed_tests
        
        print("\n" + "=" * 60)
        print("📊 Background Tasks Test Results Summary")
        print("=" * 60)
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests == 0:
            print("\n🎉 All background tasks tests passed! Background tasks are working correctly.")
        else:
            print(f"\n⚠️  {failed_tests} test(s) failed. Please check the background tasks implementation.")
        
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
    test_suite = BackgroundTasksTestSuite()
    results = test_suite.run_all_tests()
    
    # Exit with appropriate code
    exit(0 if results["success"] else 1)


if __name__ == "__main__":
    main()
