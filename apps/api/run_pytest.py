#!/usr/bin/env python3
"""
Pytest-based test runner for the NumbersMadeEasy API

This script provides a convenient way to run tests using pytest with various options.
It replaces the custom test runner with the industry-standard pytest approach.
"""

import subprocess
import sys
import argparse
import os


def run_pytest(args):
    """Run pytest with the given arguments"""
    cmd = ["poetry", "run", "pytest"]
    
    # Add pytest arguments
    if args.verbose:
        cmd.append("-v")
    if args.quiet:
        cmd.append("-q")
    if args.coverage:
        cmd.append("--cov=app")
        cmd.append("--cov-report=term-missing")
        cmd.append("--cov-report=html")
    if args.failed:
        cmd.append("--lf")
    if args.new:
        cmd.append("--nf")
    if args.markers:
        cmd.extend(["-m", args.markers])
    if args.k:
        cmd.extend(["-k", args.k])
    if args.x:
        cmd.append("-x")
    if args.maxfail:
        cmd.extend(["--maxfail", str(args.maxfail)])
    if args.tb:
        cmd.extend(["--tb", args.tb])
    
    # Add test paths
    if args.test_paths:
        cmd.extend(args.test_paths)
    else:
        cmd.append("tests/")
    
    print(f"Running: {' '.join(cmd)}")
    print("=" * 60)
    
    try:
        result = subprocess.run(cmd, check=False)
        return result.returncode
    except KeyboardInterrupt:
        print("\nTest run interrupted by user")
        return 1
    except Exception as e:
        print(f"Error running tests: {e}")
        return 1


def main():
    """Main function to parse arguments and run tests"""
    parser = argparse.ArgumentParser(
        description="Run pytest for the NumbersMadeEasy API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_pytest.py                    # Run all tests
  python run_pytest.py -v                 # Run with verbose output
  python run_pytest.py --coverage         # Run with coverage report
  python run_pytest.py -m "not slow"      # Skip slow tests
  python run_pytest.py -k "auth"          # Run only tests with "auth" in name
  python run_pytest.py tests/test_main.py # Run specific test file
  python run_pytest.py --failed           # Run only failed tests from last run
        """
    )
    
    # Output options
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
    parser.add_argument("-q", "--quiet", action="store_true", help="Quiet output")
    parser.add_argument("--tb", choices=["auto", "long", "short", "line", "no"], 
                       default="short", help="Traceback style")
    
    # Test selection
    parser.add_argument("-m", "--markers", help="Only run tests matching given marker expression")
    parser.add_argument("-k", help="Only run tests which match the given substring expression")
    parser.add_argument("--failed", action="store_true", help="Run only the tests that failed at the last run")
    parser.add_argument("--new", action="store_true", help="Run only the tests that have not been run since the last failure")
    
    # Execution control
    parser.add_argument("-x", action="store_true", help="Exit instantly on first error or failed test")
    parser.add_argument("--maxfail", type=int, help="Exit after first num failures or errors")
    
    # Coverage
    parser.add_argument("--coverage", action="store_true", help="Generate coverage report")
    
    # Test paths
    parser.add_argument("test_paths", nargs="*", help="Test paths to run")
    
    args = parser.parse_args()
    
    # Check if we're in the right directory
    if not os.path.exists("pyproject.toml"):
        print("Error: pyproject.toml not found. Please run this script from the apps/api directory.")
        return 1
    
    # Check if poetry is available
    try:
        subprocess.run(["poetry", "--version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: Poetry not found. Please install Poetry first.")
        return 1
    
    # Install dependencies if needed
    print("Installing dependencies...")
    try:
        subprocess.run(["poetry", "install"], check=True)
    except subprocess.CalledProcessError:
        print("Error: Failed to install dependencies")
        return 1
    
    # Run tests
    return run_pytest(args)


if __name__ == "__main__":
    sys.exit(main())
