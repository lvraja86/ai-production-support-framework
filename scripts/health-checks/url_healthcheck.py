#!/usr/bin/env python3
"""
URL Health Check Script

Simple script to check HTTP/HTTPS endpoints and return status.
Can be used standalone or integrated with SOD runner.
"""

import sys
import urllib.request
import urllib.error
from datetime import datetime


def check_url(url, timeout=30, expected_status="200"):
    """
    Check a URL and return status information.
    
    Args:
        url: URL to check
        timeout: Timeout in seconds
        expected_status: Expected HTTP status code
    
    Returns:
        dict with status, response_time, and details
    """
    result = {
        "url": url,
        "timestamp": datetime.now().isoformat(),
        "status": "unknown",
        "response_time": None,
        "status_code": None,
        "message": ""
    }
    
    try:
        start_time = datetime.now()
        response = urllib.request.urlopen(url, timeout=timeout)
        end_time = datetime.now()
        
        result["status_code"] = str(response.getcode())
        result["response_time"] = (end_time - start_time).total_seconds() * 1000
        
        if result["status_code"] == expected_status:
            result["status"] = "pass"
            result["message"] = f"OK - Response time: {result['response_time']:.0f}ms"
        else:
            result["status"] = "fail"
            result["message"] = f"Expected {expected_status}, got {result['status_code']}"
            
    except urllib.error.HTTPError as e:
        result["status"] = "fail"
        result["status_code"] = str(e.code)
        result["message"] = f"HTTP Error: {e.code} - {e.reason}"
        
    except urllib.error.URLError as e:
        result["status"] = "fail"
        result["message"] = f"URL Error: {e.reason}"
        
    except Exception as e:
        result["status"] = "fail"
        result["message"] = f"Error: {str(e)}"
    
    return result


def main():
    """Main entry point for command-line usage."""
    import argparse
    
    parser = argparse.ArgumentParser(description='URL Health Check')
    parser.add_argument('url', help='URL to check')
    parser.add_argument('--timeout', type=int, default=30, help='Timeout in seconds')
    parser.add_argument('--expected', default='200', help='Expected status code')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    
    result = check_url(args.url, args.timeout, args.expected)
    
    if args.json:
        import json
        print(json.dumps(result, indent=2))
    else:
        if result["status"] == "pass":
            print(f"✓ {result['url']}: {result['message']}")
            sys.exit(0)
        else:
            print(f"✗ {result['url']}: {result['message']}")
            sys.exit(1)


if __name__ == "__main__":
    main()
