#!/usr/bin/env python3
"""
Security scanning example for MiMo Code Sentinel.
"""

from code_sentinel import CodeSentinel
from code_sentinel.analyzers import SecurityAnalyzer


def main():
    """Demonstrate security scanning capabilities."""
    
    # Initialize the sentinel
    sentinel = CodeSentinel()
    
    # Example 1: Scan a single file
    print("=" * 60)
    print("Example 1: Security scan on a single file")
    print("=" * 60)
    
    # Create a sample file with security issues
    sample_code = """
import os
import sqlite3

# Hardcoded credentials (BAD!)
DATABASE_PASSWORD = "admin123"
API_KEY = "sk-1234567890abcdef"

def get_user(user_id):
    # SQL injection vulnerability (BAD!)
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cursor.fetchone()

def run_command(cmd):
    # Command injection vulnerability (BAD!)
    os.system(cmd)

def process_data(data):
    # eval() is dangerous (BAD!)
    return eval(data)
"""
    
    # Analyze the code
    analyzer = SecurityAnalyzer()
    vulnerabilities = analyzer.analyze(sample_code, "python")
    
    print(f"Found {len(vulnerabilities)} vulnerabilities:")
    for vuln in vulnerabilities:
        print(f"  [{vuln.get('severity', 'unknown').upper()}] {vuln.get('description', 'No description')}")
    print()
    
    # Example 2: Scan entire project
    print("=" * 60)
    print("Example 2: Project-wide security scan")
    print("=" * 60)
    
    report = sentinel.security_scan("./src", severity="low")
    
    print(f"Total vulnerabilities: {len(report.vulnerabilities)}")
    print(f"Risk Score: {report.risk_score:.1f}/100")
    print()
    
    # Show severity breakdown
    print("Severity breakdown:")
    for severity, count in report.severity_counts.items():
        print(f"  {severity}: {count}")
    print()
    
    # Show recommendations
    if report.recommendations:
        print("Recommendations:")
        for rec in report.recommendations:
            print(f"  - {rec}")


if __name__ == "__main__":
    main()
