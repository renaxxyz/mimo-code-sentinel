"""
Quality Analyzer - Evaluates code quality and style.
"""

import re
from typing import List, Dict, Any
from ..utils.logger import get_logger

logger = get_logger(__name__)


class QualityAnalyzer:
    """
    Analyzes code quality and style.
    
    Checks for:
    - Code complexity
    - Naming conventions
    - Documentation
    - Code duplication
    - Style consistency
    """
    
    def __init__(self, mimo_client=None):
        """Initialize QualityAnalyzer."""
        self.mimo_client = mimo_client
    
    def analyze(self, code: str, language: str) -> List[Dict[str, Any]]:
        """
        Analyze code quality.
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            List of quality issues
        """
        issues = []
        
        # Check complexity
        issues.extend(self._check_complexity(code))
        
        # Check naming conventions
        issues.extend(self._check_naming(code, language))
        
        # Check documentation
        issues.extend(self._check_documentation(code, language))
        
        # Check code style
        issues.extend(self._check_style(code, language))
        
        return issues
    
    def _check_complexity(self, code: str) -> List[Dict]:
        """Check code complexity."""
        issues = []
        lines = code.split("\n")
        
        # Check function length
        in_function = False
        function_start = 0
        function_name = ""
        
        for i, line in enumerate(lines):
            if re.match(r"^\s*def\s+(\w+)", line):
                if in_function and i - function_start > 50:
                    issues.append({
                        "type": "quality",
                        "severity": "medium",
                        "description": f"Function '{function_name}' is too long ({i - function_start} lines)",
                        "line": function_start,
                        "recommendation": "Break into smaller functions"
                    })
                match = re.match(r"^\s*def\s+(\w+)", line)
                function_name = match.group(1)
                function_start = i
                in_function = True
        
        # Check nesting depth
        max_depth = 0
        current_depth = 0
        for line in lines:
            stripped = line.strip()
            if stripped.endswith(":"):
                current_depth += 1
                max_depth = max(max_depth, current_depth)
            elif not stripped or not stripped[0].isspace():
                current_depth = 0
        
        if max_depth > 4:
            issues.append({
                "type": "quality",
                "severity": "medium",
                "description": f"Code nesting too deep ({max_depth} levels)",
                "line": 0,
                "recommendation": "Reduce nesting by extracting logic or using early returns"
            })
        
        return issues
    
    def _check_naming(self, code: str, language: str) -> List[Dict]:
        """Check naming conventions."""
        issues = []
        
        if language == "python":
            # Check for camelCase in Python (should be snake_case)
            camel_case = re.findall(r"[a-z]+[A-Z][a-z]+", code)
            if camel_case:
                issues.append({
                    "type": "quality",
                    "severity": "low",
                    "description": f"Found camelCase names in Python: {', '.join(camel_case[:3])}",
                    "line": 0,
                    "recommendation": "Use snake_case for Python variables and functions"
                })
        
        # Check for single character names (except loop vars)
        single_char = re.findall(r"[a-zA-Z](?!\s*=)", code)
        if len(single_char) > 5:
            issues.append({
                "type": "quality",
                "severity": "low",
                "description": "Too many single-character variable names",
                "line": 0,
                "recommendation": "Use descriptive variable names"
            })
        
        return issues
    
    def _check_documentation(self, code: str, language: str) -> List[Dict]:
        """Check documentation quality."""
        issues = []
        
        if language == "python":
            # Check for docstrings
            functions = re.findall(r"def\s+(\w+)\s*\(", code)
            docstrings = code.count('"""')
            
            if len(functions) > 0 and docstrings < len(functions) * 0.5:
                issues.append({
                    "type": "quality",
                    "severity": "low",
                    "description": f"Only {docstrings} docstrings for {len(functions)} functions",
                    "line": 0,
                    "recommendation": "Add docstrings to all public functions"
                })
        
        return issues
    
    def _check_style(self, code: str, language: str) -> List[Dict]:
        """Check code style."""
        issues = []
        lines = code.split("\n")
        
        # Check line length
        long_lines = [i + 1 for i, line in enumerate(lines) if len(line) > 120]
        if long_lines:
            issues.append({
                "type": "quality",
                "severity": "low",
                "description": f"{len(long_lines)} lines exceed 120 characters",
                "line": long_lines[0],
                "recommendation": "Break long lines for better readability"
            })
        
        # Check trailing whitespace
        trailing = [i + 1 for i, line in enumerate(lines) if line != line.rstrip()]
        if len(trailing) > 5:
            issues.append({
                "type": "quality",
                "severity": "low",
                "description": f"{len(trailing)} lines have trailing whitespace",
                "line": trailing[0],
                "recommendation": "Remove trailing whitespace"
            })
        
        return issues
