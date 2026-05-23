"""
Security Analyzer - Detects security vulnerabilities in code.
"""

import re
from typing import List, Dict, Any
from ..utils.logger import get_logger

logger = get_logger(__name__)


class SecurityAnalyzer:
    """
    Analyzes code for security vulnerabilities.
    
    Uses both pattern matching and AI-powered analysis to detect:
    - SQL Injection
    - XSS vulnerabilities
    - Hardcoded secrets
    - Insecure configurations
    - Authentication flaws
    - OWASP Top 10 issues
    """
    
    # Common patterns for security issues
    PATTERNS = {
        "hardcoded_secret": [
            r"password\s*=\s*['"][^'"]+['"]",
            r"api_key\s*=\s*['"][^'"]+['"]",
            r"secret\s*=\s*['"][^'"]+['"]",
            r"token\s*=\s*['"][^'"]+['"]",
            r"PRIVATE_KEY\s*=\s*['"][^'"]+['"]",
        ],
        "sql_injection": [
            r"execute\(\s*['"].*%s",
            r"execute\(\s*f['"]",
            r"execute\(\s*['"].*\+",
            r"execute\(\s*['"].*\.format\(",
            r"cursor\.execute\(\s*['"].*%",
        ],
        "command_injection": [
            r"os\.system\(",
            r"subprocess\.call\(\s*['"]",
            r"subprocess\.Popen\(\s*['"]",
            r"eval\(",
            r"exec\(",
        ],
        "insecure_random": [
            r"import random",
            r"random\.randint\(",
            r"random\.choice\(",
        ],
        "path_traversal": [
            r"open\(\s*['"].*\.\.",
            r"open\(\s*.*\+",
            r"Path\(\s*.*\+",
        ],
    }
    
    def __init__(self, mimo_client=None):
        """
        Initialize SecurityAnalyzer.
        
        Args:
            mimo_client: MiMoClient instance for AI-powered analysis
        """
        self.mimo_client = mimo_client
    
    def analyze(self, code: str, language: str) -> List[Dict[str, Any]]:
        """
        Analyze code for security vulnerabilities.
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            List of vulnerability dictionaries
        """
        vulnerabilities = []
        
        # Pattern-based detection
        pattern_results = self._pattern_scan(code)
        vulnerabilities.extend(pattern_results)
        
        # AI-powered detection (if client available)
        if self.mimo_client:
            try:
                ai_results = self.mimo_client.detect_vulnerabilities(code, language)
                vulnerabilities.extend(ai_results)
            except Exception as e:
                logger.warning(f"AI security analysis failed: {e}")
        
        # Deduplicate results
        vulnerabilities = self._deduplicate(vulnerabilities)
        
        return vulnerabilities
    
    def _pattern_scan(self, code: str) -> List[Dict[str, Any]]:
        """
        Scan code for known vulnerability patterns.
        
        Args:
            code: Source code to scan
            
        Returns:
            List of found vulnerabilities
        """
        vulnerabilities = []
        lines = code.split("\n")
        
        for vuln_type, patterns in self.PATTERNS.items():
            for pattern in patterns:
                for line_num, line in enumerate(lines, 1):
                    if re.search(pattern, line, re.IGNORECASE):
                        vulnerabilities.append({
                            "type": "security",
                            "subtype": vuln_type,
                            "severity": self._get_severity(vuln_type),
                            "description": self._get_description(vuln_type),
                            "line": line_num,
                            "code": line.strip(),
                            "recommendation": self._get_recommendation(vuln_type)
                        })
        
        return vulnerabilities
    
    def _get_severity(self, vuln_type: str) -> str:
        """Get severity level for vulnerability type."""
        severity_map = {
            "hardcoded_secret": "critical",
            "sql_injection": "critical",
            "command_injection": "critical",
            "insecure_random": "medium",
            "path_traversal": "high",
        }
        return severity_map.get(vuln_type, "medium")
    
    def _get_description(self, vuln_type: str) -> str:
        """Get description for vulnerability type."""
        descriptions = {
            "hardcoded_secret": "Hardcoded secret or credential detected. Secrets should be stored in environment variables or secure vaults.",
            "sql_injection": "Potential SQL injection vulnerability. Use parameterized queries instead of string formatting.",
            "command_injection": "Potential command injection vulnerability. Avoid using os.system() or eval() with user input.",
            "insecure_random": "Use of insecure random number generator. Use secrets module for security-sensitive operations.",
            "path_traversal": "Potential path traversal vulnerability. Validate and sanitize file paths.",
        }
        return descriptions.get(vuln_type, "Security issue detected")
    
    def _get_recommendation(self, vuln_type: str) -> str:
        """Get recommendation for fixing vulnerability."""
        recommendations = {
            "hardcoded_secret": "Move secrets to environment variables: os.getenv('SECRET_KEY')",
            "sql_injection": "Use parameterized queries: cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))",
            "command_injection": "Use subprocess with list arguments: subprocess.run(['ls', '-la'], capture_output=True)",
            "insecure_random": "Use secrets module: import secrets; token = secrets.token_hex(32)",
            "path_traversal": "Use pathlib and validate paths: Path(user_input).resolve().is_relative_to(allowed_dir)",
        }
        return recommendations.get(vuln_type, "Review and fix the security issue")
    
    def _deduplicate(self, vulnerabilities: List[Dict]) -> List[Dict]:
        """Remove duplicate vulnerabilities."""
        seen = set()
        unique = []
        for vuln in vulnerabilities:
            key = (vuln.get("type"), vuln.get("line"), vuln.get("description"))
            if key not in seen:
                seen.add(key)
                unique.append(vuln)
        return unique
    
    def check_owasp_top10(self, code: str) -> List[Dict[str, Any]]:
        """
        Check for OWASP Top 10 vulnerabilities.
        
        Args:
            code: Source code to analyze
            
        Returns:
            List of OWASP-related vulnerabilities
        """
        owasp_checks = [
            ("A01:2021 - Broken Access Control", self._check_access_control),
            ("A02:2021 - Cryptographic Failures", self._check_crypto),
            ("A03:2021 - Injection", self._check_injection),
            ("A04:2021 - Insecure Design", self._check_design),
            ("A05:2021 - Security Misconfiguration", self._check_config),
            ("A06:2021 - Vulnerable Components", self._check_components),
            ("A07:2021 - Auth Failures", self._check_auth),
            ("A08:2021 - Data Integrity Failures", self._check_integrity),
            ("A09:2021 - Logging Failures", self._check_logging),
            ("A10:2021 - SSRF", self._check_ssrf),
        ]
        
        vulnerabilities = []
        for name, check_func in owasp_checks:
            try:
                results = check_func(code)
                for result in results:
                    result["owasp_category"] = name
                    vulnerabilities.append(result)
            except Exception as e:
                logger.error(f"Error in OWASP check {name}: {e}")
        
        return vulnerabilities
    
    def _check_access_control(self, code: str) -> List[Dict]:
        """Check for access control issues."""
        issues = []
        if "admin" in code.lower() and "role" not in code.lower():
            issues.append({"type": "security", "severity": "medium", "description": "Admin references without role-based access control"})
        return issues
    
    def _check_crypto(self, code: str) -> List[Dict]:
        """Check for cryptographic failures."""
        issues = []
        weak_algos = ["md5", "sha1", "des", "rc4"]
        for algo in weak_algos:
            if algo in code.lower():
                issues.append({"type": "security", "severity": "high", "description": f"Use of weak cryptographic algorithm: {algo}"})
        return issues
    
    def _check_injection(self, code: str) -> List[Dict]:
        """Check for injection vulnerabilities."""
        return self._pattern_scan(code)  # Reuse pattern scanning
    
    def _check_design(self, code: str) -> List[Dict]:
        """Check for insecure design patterns."""
        issues = []
        if "TODO" in code or "FIXME" in code or "HACK" in code:
            issues.append({"type": "quality", "severity": "low", "description": "TODO/FIXME comments may indicate incomplete security implementation"})
        return issues
    
    def _check_config(self, code: str) -> List[Dict]:
        """Check for security misconfiguration."""
        issues = []
        if "debug=True" in code or "DEBUG = True" in code:
            issues.append({"type": "security", "severity": "medium", "description": "Debug mode enabled - disable in production"})
        return issues
    
    def _check_components(self, code: str) -> List[Dict]:
        """Check for vulnerable components."""
        return []  # Requires dependency analysis
    
    def _check_auth(self, code: str) -> List[Dict]:
        """Check for authentication failures."""
        issues = []
        if "session" in code.lower() and "timeout" not in code.lower():
            issues.append({"type": "security", "severity": "medium", "description": "Session management without timeout detected"})
        return issues
    
    def _check_integrity(self, code: str) -> List[Dict]:
        """Check for data integrity failures."""
        return []  # Complex analysis required
    
    def _check_logging(self, code: str) -> List[Dict]:
        """Check for logging failures."""
        issues = []
        if "password" in code.lower() and "log" in code.lower():
            issues.append({"type": "security", "severity": "high", "description": "Possible password logging detected"})
        return issues
    
    def _check_ssrf(self, code: str) -> List[Dict]:
        """Check for SSRF vulnerabilities."""
        issues = []
        if "requests.get(" in code and "user" in code.lower():
            issues.append({"type": "security", "severity": "high", "description": "Potential SSRF vulnerability with user-controlled URLs"})
        return issues
