#!/usr/bin/env python3
"""
Test Runner for Authentication and Middleware Tests

Usage:
    python run_tests.py or poetry run pytest                    # Run all tests
    python run_tests.py --auth             # Run only authentication tests
    python run_tests.py --middleware       # Run only middleware tests
    python run_tests.py --verbose          # Run with verbose output
    python run_tests.py --json             # Output results as JSON
"""

import sys
import json
import argparse
from test_auth import AuthTestSuite
from test_middleware import MiddlewareTestSuite
from test_background_tasks import BackgroundTasksTestSuite
from test_static_files import StaticFilesTestSuite


def main():
    """Main test runner with command line options"""
    parser = argparse.ArgumentParser(description="Run authentication, middleware, background tasks, and static files tests")
    parser.add_argument("--auth", action="store_true", help="Run only authentication tests")
    parser.add_argument("--middleware", action="store_true", help="Run only middleware tests")
    parser.add_argument("--background-tasks", action="store_true", help="Run only background tasks tests")
    parser.add_argument("--static-files", action="store_true", help="Run only static files tests")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--json", "-j", action="store_true", help="Output results as JSON")
    parser.add_argument("--output", "-o", help="Save results to file")
    
    args = parser.parse_args()
    
    all_results = {}
    
    # Run authentication tests
    if not any([args.middleware, args.background_tasks, args.static_files]):
        print("🔐 Running Authentication Tests")
        print("=" * 60)
        auth_suite = AuthTestSuite()
        auth_results = auth_suite.run_all_tests()
        all_results["authentication"] = auth_results
    
    # Run middleware tests
    if not any([args.auth, args.background_tasks, args.static_files]):
        print("\n🔧 Running Middleware Tests")
        print("=" * 60)
        middleware_suite = MiddlewareTestSuite()
        middleware_results = middleware_suite.run_all_tests()
        all_results["middleware"] = middleware_results
    
    # Run background tasks tests
    if not any([args.auth, args.middleware, args.static_files]):
        print("\n🔄 Running Background Tasks Tests")
        print("=" * 60)
        background_tasks_suite = BackgroundTasksTestSuite()
        background_tasks_results = background_tasks_suite.run_all_tests()
        all_results["background_tasks"] = background_tasks_results
    
    # Run static files tests
    if not any([args.auth, args.middleware, args.background_tasks]):
        print("\n📁 Running Static Files Tests")
        print("=" * 60)
        static_files_suite = StaticFilesTestSuite()
        static_files_results = static_files_suite.run_all_tests()
        all_results["static_files"] = static_files_results
    
    # Calculate overall results
    total_tests = 0
    total_passed = 0
    total_failed = 0
    
    for test_type, results in all_results.items():
        total_tests += results.get("total_tests", 0)
        total_passed += results.get("passed_tests", 0)
        total_failed += results.get("failed_tests", 0)
    
    overall_success = total_failed == 0
    overall_success_rate = (total_passed / total_tests * 100) if total_tests > 0 else 0
    
    # Print overall summary
    print("\n" + "=" * 60)
    print("📊 Overall Test Results Summary")
    print("=" * 60)
    print(f"Total Tests: {total_tests}")
    print(f"✅ Passed: {total_passed}")
    print(f"❌ Failed: {total_failed}")
    print(f"Success Rate: {overall_success_rate:.1f}%")
    
    if overall_success:
        print("\n🎉 All tests passed! System is working correctly.")
    else:
        print(f"\n⚠️  {total_failed} test(s) failed. Please check the implementation.")
    
    # Handle output format
    if args.json:
        output_data = {
            "summary": {
                "success": overall_success,
                "total_tests": total_tests,
                "passed_tests": total_passed,
                "failed_tests": total_failed,
                "success_rate": overall_success_rate
            },
            "test_suites": all_results
        }
        
        if args.output:
            with open(args.output, 'w') as f:
                json.dump(output_data, f, indent=2)
            print(f"Results saved to {args.output}")
        else:
            print(json.dumps(output_data, indent=2))
    else:
        # Standard output
        if args.verbose:
            print("\n" + "=" * 60)
            print("📋 Detailed Test Results")
            print("=" * 60)
            
            for test_type, results in all_results.items():
                print(f"\n{test_type.upper()} TESTS:")
                for test in results.get("tests", []):
                    print(f"{test['status']} {test['test']}")
                    if test['details']:
                        print(f"   {test['details']}")
                    print(f"   Timestamp: {test['timestamp']}")
                    print()
    
    # Exit with appropriate code
    exit(0 if overall_success else 1)


if __name__ == "__main__":
    main()
