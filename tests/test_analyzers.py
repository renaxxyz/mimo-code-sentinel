"""
Tests for analyzer modules.
"""

import pytest
from code_sentinel.analyzers.security import SecurityAnalyzer
from code_sentinel.analyzers.quality import QualityAnalyzer
from code_sentinel.analyzers.performance import PerformanceAnalyzer


class TestSecurityAnalyzer:
    """Test SecurityAnalyzer."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.analyzer = SecurityAnalyzer()
    
    def test_hardcoded_password(self):
        """Test detection of hardcoded passwords."""
        code = 'password = "supersecret123"'
        issues = self.analyzer.analyze(code, "python")
        assert any(i.get("subtype") == "hardcoded_secret" for i in issues)
    
    def test_sql_injection(self):
        """Test detection of SQL injection."""
        code = 'cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")'
        issues = self.analyzer.analyze(code, "python")
        assert any(i.get("subtype") == "sql_injection" for i in issues)
    
    def test_command_injection(self):
        """Test detection of command injection."""
        code = 'os.system(user_input)'
        issues = self.analyzer.analyze(code, "python")
        assert any(i.get("subtype") == "command_injection" for i in issues)
    
    def test_clean_code(self):
        """Test that clean code has no issues."""
        code = '''
def hello():
    """Say hello."""
    print("Hello, World!")
'''
        issues = self.analyzer.analyze(code, "python")
        security_issues = [i for i in issues if i.get("type") == "security"]
        assert len(security_issues) == 0


class TestQualityAnalyzer:
    """Test QualityAnalyzer."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.analyzer = QualityAnalyzer()
    
    def test_long_function(self):
        """Test detection of long functions."""
        code = "def long_function():\n" + "\n".join(["    pass"] * 60)
        issues = self.analyzer.analyze(code, "python")
        assert any("too long" in i.get("description", "").lower() for i in issues)
    
    def test_camel_case_in_python(self):
        """Test detection of camelCase in Python."""
        code = "def myFunction():\n    pass\n"
        issues = self.analyzer.analyze(code, "python")
        assert any("camelCase" in i.get("description", "") for i in issues)
    
    def test_long_lines(self):
        """Test detection of long lines."""
        code = "x = " + "'" + "a" * 150 + "'"
        issues = self.analyzer.analyze(code, "python")
        assert any("exceed 120" in i.get("description", "") for i in issues)


class TestPerformanceAnalyzer:
    """Test PerformanceAnalyzer."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.analyzer = PerformanceAnalyzer()
    
    def test_nested_loops(self):
        """Test detection of nested loops."""
        code = """
for i in range(10):
    for j in range(10):
        print(i, j)
"""
        issues = self.analyzer.analyze(code, "python")
        assert any("nested" in i.get("description", "").lower() for i in issues)
    
    def test_string_concatenation_in_loop(self):
        """Test detection of string concatenation in loop."""
        code = """
result = ""
for i in range(100):
    result += str(i)
"""
        issues = self.analyzer.analyze(code, "python")
        assert any("concatenation" in i.get("description", "").lower() for i in issues)
    
    def test_large_range(self):
        """Test detection of large range."""
        code = "x = list(range(10000000))"
        issues = self.analyzer.analyze(code, "python")
        assert any("range" in i.get("description", "").lower() for i in issues)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
