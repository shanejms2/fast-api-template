#!/usr/bin/env python3
"""
Static Files Test Suite

This test suite validates the static files functionality including:
- Static file serving
- File access and content types
- Demo pages functionality
- HTML integration
- File organization
"""

import requests
import json
import time
from typing import Dict, Any, Optional
from datetime import datetime

BASE_URL = "http://localhost:8000"


class StaticFilesTestSuite:
    """Static files functionality test suite"""
    
    def __init__(self):
        self.test_results = []
        self.auth_token = None
    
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
    
    def test_css_file_serving(self) -> bool:
        """Test CSS file serving"""
        try:
            response = requests.get(f"{BASE_URL}/static/css/style.css", timeout=5)
            
            if response.status_code == 200:
                # Check content type
                content_type = response.headers.get('content-type', '')
                if 'text/css' in content_type:
                    # Check if CSS content is present
                    css_content = response.text
                    if 'NumbersMadeEasy API' in css_content and ':root' in css_content:
                        self.log_test("CSS File Serving", True, f"Content-Type: {content_type}, Size: {len(css_content)} chars")
                        return True
                    else:
                        self.log_test("CSS File Serving", False, "CSS content not found")
                        return False
                else:
                    self.log_test("CSS File Serving", False, f"Wrong content type: {content_type}")
                    return False
            else:
                self.log_test("CSS File Serving", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("CSS File Serving", False, f"Error: {str(e)}")
            return False
    
    def test_javascript_file_serving(self) -> bool:
        """Test JavaScript file serving"""
        try:
            response = requests.get(f"{BASE_URL}/static/js/app.js", timeout=5)
            
            if response.status_code == 200:
                # Check content type
                content_type = response.headers.get('content-type', '')
                if 'text/javascript' in content_type or 'application/javascript' in content_type:
                    # Check if JavaScript content is present
                    js_content = response.text
                    if 'NumbersMadeEasy API' in js_content and 'class APIUtils' in js_content:
                        self.log_test("JavaScript File Serving", True, f"Content-Type: {content_type}, Size: {len(js_content)} chars")
                        return True
                    else:
                        self.log_test("JavaScript File Serving", False, "JavaScript content not found")
                        return False
                else:
                    self.log_test("JavaScript File Serving", False, f"Wrong content type: {content_type}")
                    return False
            else:
                self.log_test("JavaScript File Serving", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("JavaScript File Serving", False, f"Error: {str(e)}")
            return False
    
    def test_svg_image_serving(self) -> bool:
        """Test SVG image serving"""
        try:
            response = requests.get(f"{BASE_URL}/static/images/logo.svg", timeout=5)
            
            if response.status_code == 200:
                # Check content type
                content_type = response.headers.get('content-type', '')
                if 'image/svg+xml' in content_type:
                    # Check if SVG content is present
                    svg_content = response.text
                    if '<svg' in svg_content and 'NumbersMadeEasy' in svg_content:
                        self.log_test("SVG Image Serving", True, f"Content-Type: {content_type}, Size: {len(svg_content)} chars")
                        return True
                    else:
                        self.log_test("SVG Image Serving", False, "SVG content not found")
                        return False
                else:
                    self.log_test("SVG Image Serving", False, f"Wrong content type: {content_type}")
                    return False
            else:
                self.log_test("SVG Image Serving", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("SVG Image Serving", False, f"Error: {str(e)}")
            return False
    
    def test_documentation_file_serving(self) -> bool:
        """Test documentation file serving"""
        try:
            response = requests.get(f"{BASE_URL}/static/docs/README.md", timeout=5)
            
            if response.status_code == 200:
                # Check if markdown content is present
                md_content = response.text
                if '# NumbersMadeEasy API' in md_content and '## Overview' in md_content:
                    self.log_test("Documentation File Serving", True, f"Size: {len(md_content)} chars")
                    return True
                else:
                    self.log_test("Documentation File Serving", False, "Documentation content not found")
                    return False
            else:
                self.log_test("Documentation File Serving", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Documentation File Serving", False, f"Error: {str(e)}")
            return False
    
    def test_static_file_headers(self) -> bool:
        """Test static file headers"""
        try:
            response = requests.get(f"{BASE_URL}/static/css/style.css", timeout=5)
            
            if response.status_code == 200:
                # Check for important headers
                required_headers = ['content-type', 'content-length', 'last-modified', 'etag']
                missing_headers = []
                
                for header in required_headers:
                    if header not in response.headers:
                        missing_headers.append(header)
                
                if not missing_headers:
                    self.log_test("Static File Headers", True, "All required headers present")
                    return True
                else:
                    self.log_test("Static File Headers", False, f"Missing headers: {missing_headers}")
                    return False
            else:
                self.log_test("Static File Headers", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Static File Headers", False, f"Error: {str(e)}")
            return False
    
    def test_nonexistent_file_handling(self) -> bool:
        """Test handling of nonexistent static files"""
        try:
            response = requests.get(f"{BASE_URL}/static/nonexistent/file.txt", timeout=5)
            
            if response.status_code == 404:
                self.log_test("Nonexistent File Handling", True, "Correctly returns 404 for nonexistent file")
                return True
            else:
                self.log_test("Nonexistent File Handling", False, f"Expected 404, got {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Nonexistent File Handling", False, f"Error: {str(e)}")
            return False
    
    def test_static_demo_main_page(self) -> bool:
        """Test static demo main page"""
        try:
            response = requests.get(f"{BASE_URL}/static-demo/", timeout=5)
            
            if response.status_code == 200:
                # Check if HTML content is present
                html_content = response.text
                if '<html' in html_content and 'Static Files Demonstration' in html_content:
                    # Check if static file references are present
                    if '/static/css/style.css' in html_content and '/static/js/app.js' in html_content:
                        self.log_test("Static Demo Main Page", True, "HTML page with static file references")
                        return True
                    else:
                        self.log_test("Static Demo Main Page", False, "Static file references not found")
                        return False
                else:
                    self.log_test("Static Demo Main Page", False, "HTML content not found")
                    return False
            else:
                self.log_test("Static Demo Main Page", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Static Demo Main Page", False, f"Error: {str(e)}")
            return False
    
    def test_static_demo_health_page(self) -> bool:
        """Test static demo health page"""
        try:
            response = requests.get(f"{BASE_URL}/static-demo/health", timeout=5)
            
            if response.status_code == 200:
                # Check if HTML content is present
                html_content = response.text
                if '<html' in html_content and 'Interactive Health Check' in html_content:
                    # Check if JavaScript functionality is referenced
                    if 'health-check' in html_content and 'api-docs' in html_content:
                        self.log_test("Static Demo Health Page", True, "Interactive health check page")
                        return True
                    else:
                        self.log_test("Static Demo Health Page", False, "JavaScript functionality not found")
                        return False
                else:
                    self.log_test("Static Demo Health Page", False, "HTML content not found")
                    return False
            else:
                self.log_test("Static Demo Health Page", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Static Demo Health Page", False, f"Error: {str(e)}")
            return False
    
    def test_static_demo_docs_page(self) -> bool:
        """Test static demo documentation page"""
        try:
            response = requests.get(f"{BASE_URL}/static-demo/docs", timeout=5)
            
            if response.status_code == 200:
                # Check if HTML content is present
                html_content = response.text
                if '<html' in html_content and 'API Documentation' in html_content:
                    # Check if documentation content is present
                    if 'NumbersMadeEasy API' in html_content and 'Authentication' in html_content:
                        self.log_test("Static Demo Docs Page", True, "Documentation page with API info")
                        return True
                    else:
                        self.log_test("Static Demo Docs Page", False, "Documentation content not found")
                        return False
                else:
                    self.log_test("Static Demo Docs Page", False, "HTML content not found")
                    return False
            else:
                self.log_test("Static Demo Docs Page", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Static Demo Docs Page", False, f"Error: {str(e)}")
            return False
    
    def test_static_file_caching_headers(self) -> bool:
        """Test static file caching headers"""
        try:
            response = requests.get(f"{BASE_URL}/static/css/style.css", timeout=5)
            
            if response.status_code == 200:
                # Check for caching-related headers
                etag = response.headers.get('etag')
                last_modified = response.headers.get('last-modified')
                
                if etag and last_modified:
                    self.log_test("Static File Caching Headers", True, f"ETag: {etag[:20]}..., Last-Modified: {last_modified}")
                    return True
                else:
                    self.log_test("Static File Caching Headers", False, f"ETag: {etag}, Last-Modified: {last_modified}")
                    return False
            else:
                self.log_test("Static File Caching Headers", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Static File Caching Headers", False, f"Error: {str(e)}")
            return False
    
    def test_static_file_content_length(self) -> bool:
        """Test static file content length accuracy"""
        try:
            response = requests.get(f"{BASE_URL}/static/css/style.css", timeout=5)
            
            if response.status_code == 200:
                content_length = response.headers.get('content-length')
                actual_length = len(response.content)
                
                if content_length and int(content_length) == actual_length:
                    self.log_test("Static File Content Length", True, f"Content-Length: {content_length}, Actual: {actual_length}")
                    return True
                else:
                    self.log_test("Static File Content Length", False, f"Content-Length: {content_length}, Actual: {actual_length}")
                    return False
            else:
                self.log_test("Static File Content Length", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Static File Content Length", False, f"Error: {str(e)}")
            return False
    
    def test_static_file_directory_traversal_protection(self) -> bool:
        """Test protection against directory traversal attacks"""
        try:
            # Test various directory traversal attempts
            traversal_paths = [
                "/static/../../../etc/passwd",
                "/static/css/../../../../etc/passwd",
                "/static/..%2F..%2F..%2Fetc%2Fpasswd",
                "/static/css/%2e%2e%2f%2e%2e%2f%2e%2e%2fetc%2fpasswd"
            ]
            
            for path in traversal_paths:
                response = requests.get(f"{BASE_URL}{path}", timeout=5)
                if response.status_code == 404:
                    continue
                else:
                    self.log_test("Directory Traversal Protection", False, f"Path {path} returned {response.status_code}")
                    return False
            
            self.log_test("Directory Traversal Protection", True, "All traversal attempts blocked")
            return True
                
        except Exception as e:
            self.log_test("Directory Traversal Protection", False, f"Error: {str(e)}")
            return False
    
    def test_static_file_middleware_integration(self) -> bool:
        """Test that static files work with middleware"""
        try:
            response = requests.get(f"{BASE_URL}/static/css/style.css", timeout=5)
            
            if response.status_code == 200:
                # Check for middleware headers
                process_time = response.headers.get('x-process-time')
                security_headers = [
                    'x-content-type-options',
                    'x-frame-options',
                    'x-xss-protection',
                    'referrer-policy'
                ]
                
                middleware_working = True
                missing_headers = []
                
                if not process_time:
                    missing_headers.append('x-process-time')
                    middleware_working = False
                
                for header in security_headers:
                    if header not in response.headers:
                        missing_headers.append(header)
                        middleware_working = False
                
                if middleware_working:
                    self.log_test("Static File Middleware Integration", True, "All middleware headers present")
                    return True
                else:
                    self.log_test("Static File Middleware Integration", False, f"Missing headers: {missing_headers}")
                    return False
            else:
                self.log_test("Static File Middleware Integration", False, f"Status code: {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("Static File Middleware Integration", False, f"Error: {str(e)}")
            return False
    
    def test_static_file_performance(self) -> bool:
        """Test static file serving performance"""
        try:
            # Test multiple static files to check performance
            static_files = [
                "/static/css/style.css",
                "/static/js/app.js",
                "/static/images/logo.svg",
                "/static/docs/README.md"
            ]
            
            total_time = 0
            successful_requests = 0
            
            for file_path in static_files:
                start_time = time.time()
                response = requests.get(f"{BASE_URL}{file_path}", timeout=5)
                end_time = time.time()
                
                if response.status_code == 200:
                    total_time += (end_time - start_time)
                    successful_requests += 1
            
            if successful_requests == len(static_files):
                avg_time = total_time / successful_requests
                if avg_time < 1.0:  # Should be much faster than 1 second
                    self.log_test("Static File Performance", True, f"Average response time: {avg_time:.3f}s")
                    return True
                else:
                    self.log_test("Static File Performance", False, f"Average response time too slow: {avg_time:.3f}s")
                    return False
            else:
                self.log_test("Static File Performance", False, f"Only {successful_requests}/{len(static_files)} requests successful")
                return False
                
        except Exception as e:
            self.log_test("Static File Performance", False, f"Error: {str(e)}")
            return False
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all static files tests"""
        print("📁 Starting Static Files Test Suite")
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
        
        # Run all static file tests
        self.test_css_file_serving()
        self.test_javascript_file_serving()
        self.test_svg_image_serving()
        self.test_documentation_file_serving()
        self.test_static_file_headers()
        self.test_nonexistent_file_handling()
        self.test_static_demo_main_page()
        self.test_static_demo_health_page()
        self.test_static_demo_docs_page()
        self.test_static_file_caching_headers()
        self.test_static_file_content_length()
        self.test_static_file_directory_traversal_protection()
        self.test_static_file_middleware_integration()
        self.test_static_file_performance()
        
        # Calculate results
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - passed_tests
        
        print("\n" + "=" * 60)
        print("📊 Static Files Test Results Summary")
        print("=" * 60)
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests == 0:
            print("\n🎉 All static files tests passed! Static file serving is working correctly.")
        else:
            print(f"\n⚠️  {failed_tests} test(s) failed. Please check the static files implementation.")
        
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
    test_suite = StaticFilesTestSuite()
    results = test_suite.run_all_tests()
    
    # Exit with appropriate code
    exit(0 if results["success"] else 1)


if __name__ == "__main__":
    main()
