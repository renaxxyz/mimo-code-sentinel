#!/usr/bin/env python3
"""
Basic usage example for MiMo Code Sentinel.
"""

from code_sentinel import CodeSentinel


def main():
    """Demonstrate basic usage of Code Sentinel."""
    
    # Initialize the sentinel
    # You can set MIMO_API_KEY environment variable or pass it directly
    sentinel = CodeSentinel()
    
    # Example 1: Analyze a single file
    print("=" * 60)
    print("Example 1: Analyzing a single file")
    print("=" * 60)
    
    result = sentinel.analyze_file("src/main.py")
    print(f"File: {result.file_path}")
    print(f"Language: {result.language}")
    print(f"Issues found: {len(result.issues)}")
    print(f"Security Score: {result.security_score:.1f}/100")
    print(f"Quality Score: {result.quality_score:.1f}/100")
    print()
    
    # Example 2: Analyze entire directory
    print("=" * 60)
    print("Example 2: Analyzing entire directory")
    print("=" * 60)
    
    results = sentinel.analyze_directory("./src", recursive=True)
    print(f"Files analyzed: {len(results)}")
    
    for r in results:
        if r.issues:
            print(f"  {r.file_path}: {len(r.issues)} issues")
    print()
    
    # Example 3: Security scan
    print("=" * 60)
    print("Example 3: Security scan")
    print("=" * 60)
    
    report = sentinel.security_scan("./src", severity="medium")
    print(f"Vulnerabilities found: {len(report.vulnerabilities)}")
    print(f"Risk Score: {report.risk_score:.1f}/100")
    
    if report.recommendations:
        print("\nRecommendations:")
        for rec in report.recommendations:
            print(f"  - {rec}")
    print()
    
    # Example 4: Get metrics
    print("=" * 60)
    print("Example 4: Code metrics")
    print("=" * 60)
    
    metrics = sentinel.get_metrics("./src")
    print(f"Total files: {metrics.total_files}")
    print(f"Total lines: {metrics.total_lines}")
    print(f"Average complexity: {metrics.avg_complexity:.2f}")
    print(f"Maintainability: {metrics.maintainability:.1f}/100")
    print()
    
    # Example 5: Generate HTML report
    print("=" * 60)
    print("Example 5: Generate HTML report")
    print("=" * 60)
    
    results = sentinel.analyze_directory("./src")
    sentinel.export_report(results, format="html", output="code_report.html")
    print("HTML report generated: code_report.html")


if __name__ == "__main__":
    main()
