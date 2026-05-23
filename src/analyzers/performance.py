"""
Performance Analyzer - Identifies performance bottlenecks.
"""

import re
from typing import List, Dict, Any
from ..utils.logger import get_logger

logger = get_logger(__name__)


class PerformanceAnalyzer:
    """
    Analyzes code for performance issues.
    
    Checks for:
    - Inefficient algorithms
    - Memory leaks
    - Unnecessary operations
    - Database query optimization
    - Caching opportunities
    """
    
    def __init__(self, mimo_client=None):
        """Initialize PerformanceAnalyzer."""
        self.mimo_client = mimo_client
    
    def analyze(self, code: str, language: str) -> List[Dict[str, Any]]:
        """
        Analyze code for performance issues.
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            List of performance issues
        """
        issues = []
        
        # Check for inefficient patterns
        issues.extend(self._check_inefficient_patterns(code))
        
        # Check for memory issues
        issues.extend(self._check_memory_issues(code))
        
        # Check for database issues
        issues.extend(self._check_database_issues(code))
        
        # Check for caching opportunities
        issues.extend(self._check_caching(code))
        
        return issues
    
    def _check_inefficient_patterns(self, code: str) -> List[Dict]:
        """Check for inefficient code patterns."""
        issues = []
        
        # Nested loops
        if "for" in code and code.count("for") > 1:
            nested = re.findall(r"for.*:\s*
\s+for", code)
            if nested:
                issues.append({
                    "type": "performance",
                    "severity": "medium",
                    "description": "Nested loops detected - O(n²) complexity",
                    "line": 0,
                    "recommendation": "Consider using dictionary lookups or list comprehensions"
                })
        
        # String concatenation in loops
        if re.search(r"for.*:\s*
\s+\w+\s*\+=", code):
            issues.append({
                "type": "performance",
                "severity": "medium",
                "description": "String concatenation in loop",
                "line": 0,
                "recommendation": "Use list.append() and ''.join() instead"
            })
        
        # Repeated regex compilation
        regex_count = len(re.findall(r"re\.(match|search|findall)\(", code))
        if regex_count > 3:
            issues.append({
                "type": "performance",
                "severity": "low",
                "description": f"Multiple regex operations ({regex_count})",
                "line": 0,
                "recommendation": "Compile regex patterns with re.compile()"
            })
        
        return issues
    
    def _check_memory_issues(self, code: str) -> List[Dict]:
        """Check for potential memory issues."""
        issues = []
        
        # Large list creation
        if "range(1000000" in code or "range(10000000" in code:
            issues.append({
                "type": "performance",
                "severity": "medium",
                "description": "Large range() may consume excessive memory",
                "line": 0,
                "recommendation": "Use generators or itertools for large sequences"
            })
        
        # Global mutable state
        if re.search(r"^[A-Z_]+\s*=\s*\[", code, re.MULTILINE):
            issues.append({
                "type": "performance",
                "severity": "low",
                "description": "Global mutable state detected",
                "line": 0,
                "recommendation": "Avoid global mutable state to prevent memory leaks"
            })
        
        return issues
    
    def _check_database_issues(self, code: str) -> List[Dict]:
        """Check for database performance issues."""
        issues = []
        
        # N+1 query pattern
        if re.search(r"for.*:\s*
\s+.*\.query\(", code):
            issues.append({
                "type": "performance",
                "severity": "high",
                "description": "Potential N+1 query pattern detected",
                "line": 0,
                "recommendation": "Use eager loading or batch queries"
            })
        
        # Missing indexes hint
        if "WHERE" in code and "INDEX" not in code.upper():
            issues.append({
                "type": "performance",
                "severity": "low",
                "description": "Consider adding database indexes for WHERE clauses",
                "line": 0,
                "recommendation": "Add indexes to frequently queried columns"
            })
        
        return issues
    
    def _check_caching(self, code: str) -> List[Dict]:
        """Check for caching opportunities."""
        issues = []
        
        # Repeated calculations
        if code.count("def ") > 3 and "@cache" not in code and "@lru_cache" not in code:
            issues.append({
                "type": "performance",
                "severity": "low",
                "description": "Consider using caching for expensive computations",
                "line": 0,
                "recommendation": "Use functools.lru_cache or custom caching"
            })
        
        return issues
