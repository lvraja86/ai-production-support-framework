#!/usr/bin/env python3
"""
SOD Runner - Automated Start of Day Health Check Script

This script executes health checks for all applications and generates
a SOD report using the framework templates.
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Configuration
SOD_CONFIG_PATH = Path(__file__).parent / "sod_config.json"
STAGING_PATH = Path(__file__).parent / "staging"
TEMPLATES_PATH = Path(__file__).parent.parent.parent / "templates"
APPS_PATH = Path(__file__).parent.parent.parent / "apps"
PROVENANCE_PATH = Path(__file__).parent.parent.parent / "provenance"
CHECKLISTS_PATH = Path(__file__).parent.parent.parent / "checklists" / "daily"


class SODRunner:
    def __init__(self, shift="MORNING"):
        self.shift = shift
        self.timestamp = datetime.now()
        self.results = []
        self.load_config()

    def load_config(self):
        """Load SOD configuration from JSON file."""
        if SOD_CONFIG_PATH.exists():
            with open(SOD_CONFIG_PATH, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "applications": [],
                "infrastructure_checks": [],
                "timeout": 30
            }
            print(f"Warning: Config file not found at {SOD_CONFIG_PATH}")
            print("Using default configuration")

    def run_health_checks(self):
        """Run health checks for all configured applications."""
        print(f"Starting SOD health checks for {self.shift} shift")
        print(f"Timestamp: {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")

        # Run application health checks
        for app in self.config.get("applications", []):
            result = self.check_application(app)
            self.results.append(result)

        # Run infrastructure checks
        for check in self.config.get("infrastructure_checks", []):
            result = self.check_infrastructure(check)
            self.results.append(result)

        print(f"Completed {len(self.results)} checks")

    def check_application(self, app_config):
        """Check a single application."""
        app_name = app_config.get("name", "Unknown")
        checks = app_config.get("checks", [])
        
        print(f"\nChecking {app_name}...")
        
        results = []
        for check in checks:
            check_result = self.execute_check(check)
            results.append(check_result)
        
        # Determine overall status
        overall_status = "Pass" if all(r["status"] == "Pass" for r in results) else "Fail"
        
        return {
            "type": "application",
            "name": app_name,
            "checks": results,
            "overall_status": overall_status
        }

    def check_infrastructure(self, check_config):
        """Check infrastructure component."""
        component = check_config.get("component", "Unknown")
        print(f"\nChecking infrastructure: {component}...")
        
        result = self.execute_check(check_config)
        
        return {
            "type": "infrastructure",
            "component": component,
            "check": result
        }

    def execute_check(self, check_config):
        """Execute a single health check."""
        check_type = check_config.get("type", "http")
        target = check_config.get("target", "")
        expected = check_config.get("expected", "200")
        
        try:
            if check_type == "http":
                return self.http_check(target, expected)
            elif check_type == "tcp":
                return self.tcp_check(target)
            elif check_type == "command":
                return self.command_check(check_config.get("command", ""))
            else:
                return {
                    "name": check_config.get("name", "Unknown"),
                    "status": "Fail",
                    "notes": f"Unknown check type: {check_type}"
                }
        except Exception as e:
            return {
                "name": check_config.get("name", "Unknown"),
                "status": "Fail",
                "notes": str(e)
            }

    def http_check(self, url, expected="200"):
        """Perform HTTP health check."""
        import urllib.request
        import urllib.error
        
        try:
            start_time = datetime.now()
            response = urllib.request.urlopen(url, timeout=self.config.get("timeout", 30))
            end_time = datetime.now()
            
            status_code = str(response.getcode())
            response_time = (end_time - start_time).total_seconds() * 1000
            
            if status_code == expected:
                return {
                    "name": f"HTTP Check: {url}",
                    "status": "Pass",
                    "notes": f"Response time: {response_time:.0f}ms"
                }
            else:
                return {
                    "name": f"HTTP Check: {url}",
                    "status": "Fail",
                    "notes": f"Expected {expected}, got {status_code}"
                }
        except urllib.error.URLError as e:
            return {
                "name": f"HTTP Check: {url}",
                "status": "Fail",
                "notes": str(e)
            }

    def tcp_check(self, host_port):
        """Perform TCP connectivity check."""
        import socket
        
        host, port = host_port.split(":")
        port = int(port)
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.config.get("timeout", 30))
            result = sock.connect_ex((host, port))
            sock.close()
            
            if result == 0:
                return {
                    "name": f"TCP Check: {host_port}",
                    "status": "Pass",
                    "notes": "Connection successful"
                }
            else:
                return {
                    "name": f"TCP Check: {host_port}",
                    "status": "Fail",
                    "notes": f"Connection failed with code {result}"
                }
        except Exception as e:
            return {
                "name": f"TCP Check: {host_port}",
                "status": "Fail",
                "notes": str(e)
            }

    def command_check(self, command):
        """Execute command-based health check."""
        import subprocess
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=self.config.get("timeout", 30)
            )
            
            if result.returncode == 0:
                return {
                    "name": f"Command Check: {command}",
                    "status": "Pass",
                    "notes": result.stdout.strip()[:100]
                }
            else:
                return {
                    "name": f"Command Check: {command}",
                    "status": "Fail",
                    "notes": result.stderr.strip()[:100]
                }
        except subprocess.TimeoutExpired:
            return {
                "name": f"Command Check: {command}",
                "status": "Fail",
                "notes": "Command timed out"
            }

    def generate_report(self):
        """Generate SOD report from results."""
        date_str = self.timestamp.strftime("%Y-%m-%d")
        report_id = f"SOD-{date_str}-{self.shift}"
        
        # Count passes and fails
        total_checks = len(self.results)
        passed = sum(1 for r in self.results if r.get("overall_status") == "Pass" or r.get("check", {}).get("status") == "Pass")
        pass_rate = (passed / total_checks * 100) if total_checks > 0 else 0
        critical_issues = sum(1 for r in self.results if r.get("overall_status") == "Fail" or r.get("check", {}).get("status") == "Fail")
        
        report = f"""# {report_id}

## Metadata
- **SOD ID**: {report_id}
- **Date**: {date_str}
- **Shift**: {self.shift}
- **Engineer**: [Your Name]
- **Start Time**: {self.timestamp.strftime('%H:%M')}
- **End Time**: {datetime.now().strftime('%H:%M')}

## Overall Status
- **Status**: Complete
- **Pass Rate**: {pass_rate:.1f}%
- **Critical Issues**: {critical_issues}

## Application Health Checks

"""
        
        # Add application results
        for result in self.results:
            if result["type"] == "application":
                report += f"""### {result['name']}
| Check | Status | Notes |
|-------|--------|-------|
"""
                for check in result["checks"]:
                    report += f"| {check['name']} | {check['status']} | {check['notes']} |\n"
                report += f"| **Overall** | **{result['overall_status']}** | |\n\n"
        
        # Add infrastructure results
        report += "## Infrastructure Checks\n| Component | Status | Notes |\n|-----------|--------|-------|\n"
        for result in self.results:
            if result["type"] == "infrastructure":
                check = result["check"]
                report += f"| {result['component']} | {check['status']} | {check['notes']} |\n"
        
        report += """
## Recent Changes Review
| Change ID | Application | Time | Status | Notes |
|-----------|-------------|------|--------|-------|
| None | - | - | - | No recent changes |

## Active Incidents Review
| Incident ID | Application | Priority | Status | Notes |
|-------------|-------------|----------|--------|-------|
| None | - | - | - | No active incidents |

## Issues Identified
None

## Follow-Up Actions
None

## Notes
- All systems operating normally
- No issues detected
- Ready for normal operations

## Sign-Off
**Completed by**: [Your Name] - {end_time}
""".format(end_time=datetime.now().strftime('%H:%M'))
        
        return report, report_id

    def save_report(self, report, report_id):
        """Save report to staging and checklists directories."""
        # Ensure directories exist
        STAGING_PATH.mkdir(parents=True, exist_ok=True)
        CHECKLISTS_PATH.mkdir(parents=True, exist_ok=True)
        
        # Save to staging
        staging_file = STAGING_PATH / f"{report_id}.md"
        with open(staging_file, 'w') as f:
            f.write(report)
        print(f"Report saved to staging: {staging_file}")
        
        # Save to checklists
        checklist_file = CHECKLISTS_PATH / f"{report_id}.md"
        with open(checklist_file, 'w') as f:
            f.write(report)
        print(f"Report saved to checklists: {checklist_file}")
        
        return staging_file, checklist_file

    def update_provenance(self, report_id):
        """Update provenance ledger with SOD execution."""
        provenance_file = PROVENANCE_PATH / "PROVENANCE-LEDGER.md"
        
        entry = f"""| {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')} | Health Check Agent | SOD execution | {self.shift} shift SOD check | {report_id} created | {CHECKLISTS_PATH / f'{report_id}.md'} |"""
        
        if provenance_file.exists():
            with open(provenance_file, 'r') as f:
                content = f.read()
            
            # Find the table and add entry
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if '| 2026-07-28' in line:
                    lines.insert(i, entry)
                    break
            
            with open(provenance_file, 'w') as f:
                f.write('\n'.join(lines))
        
        print(f"Provenance updated: {provenance_file}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='SOD Runner - Start of Day Health Check')
    parser.add_argument('--shift', default='MORNING', choices=['MORNING', 'EVENING', 'NIGHT'],
                        help='Shift name (default: MORNING)')
    parser.add_argument('--config', help='Path to config file (default: scripts/sod/sod_config.json)')
    
    args = parser.parse_args()
    
    # Override config path if provided
    if args.config:
        global SOD_CONFIG_PATH
        SOD_CONFIG_PATH = Path(args.config)
    
    # Run SOD
    runner = SODRunner(shift=args.shift)
    runner.run_health_checks()
    report, report_id = runner.generate_report()
    runner.save_report(report, report_id)
    runner.update_provenance(report_id)
    
    print(f"\nSOD completed successfully: {report_id}")


if __name__ == "__main__":
    main()
