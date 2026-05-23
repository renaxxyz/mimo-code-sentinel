"""
Tests for the main CodeSentinel class.
"""

import pytest
from unittest.mock import Mock, patch
from pathlib import Path

from code_sentinel import CodeSentinel
from code_sentinel.config import AppConfig


@pytest.fixture
def config():
    """Create test configuration."""
    return AppConfig()


@pytest.fixture
def sentinel(config):
    """Create CodeSentinel instance for testing."""
    return CodeSentinel(config=config)


class TestCodeSentinel:
    """Test cases for CodeSentinel class."""
    
    def test_initialization(self, sentinel):
        """Test CodeSentinel initialization."""
        assert sentinel is not None
        assert sentinel.mimo_client is not None
        assert sentinel.parser is not None
    
    def test_analyze_file(self, sentinel, tmp_path):
        """Test file analysis."""
        # Create a test file
        test_file = tmp_path / "test.py"
        test_file.write_text("def hello():\n    print('Hello, World!')\n")
        
        result = sentinel.analyze_file(str(test_file))
        
        assert result is not None
        assert result.file_path == str(test_file)
        assert result.language == "python"
        assert isinstance(result.issues, list)
    
    def test_analyze_directory(self, sentinel, tmp_path):
        """Test directory analysis."""
        # Create test files
        (tmp_path / "test1.py").write_text("def func1():\n    pass\n")
        (tmp_path / "test2.py").write_text("def func2():\n    pass\n")
        
        results = sentinel.analyze_directory(str(tmp_path))
        
        assert len(results) == 2
        assert all(r.language == "python" for r in results)
    
    def test_security_scan(self, sentinel, tmp_path):
        """Test security scanning."""
        # Create file with security issue
        test_file = tmp_path / "insecure.py"
        test_file.write_text("password = 'hardcoded123'\n")
        
        report = sentinel.security_scan(str(tmp_path))
        
        assert report is not None
        assert isinstance(report.vulnerabilities, list)
    
    def test_get_metrics(self, sentinel, tmp_path):
        """Test metrics calculation."""
        # Create test files
        (tmp_path / "test.py").write_text("def hello():\n    pass\n")
        
        metrics = sentinel.get_metrics(str(tmp_path))
        
        assert metrics is not None
        assert metrics.total_files == 1
        assert metrics.total_lines > 0
    
    def test_ignore_patterns(self, sentinel, tmp_path):
        """Test ignore patterns."""
        # Create files that should be ignored
        cache_dir = tmp_path / "__pycache__"
        cache_dir.mkdir()
        (cache_dir / "test.pyc").write_bytes(b"")
        
        # Create file that should not be ignored
        (tmp_path / "test.py").write_text("pass")
        
        results = sentinel.analyze_directory(str(tmp_path))
        
        assert len(results) == 1
        assert results[0].file_path.endswith("test.py")


class TestMiMoClient:
    """Test cases for MiMoClient."""
    
    @patch("code_sentinel.core.mimo_client.OpenAI")
    def test_client_initialization(self, mock_openai):
        """Test MiMoClient initialization."""
        from code_sentinel.core.mimo_client import MiMoClient
        
        client = MiMoClient()
        assert client is not None
    
    @patch("code_sentinel.core.mimo_client.OpenAI")
    def test_chat(self, mock_openai):
        """Test chat method."""
        from code_sentinel.core.mimo_client import MiMoClient
        
        # Mock response
        mock_response = Mock()
        mock_response.choices = [Mock(message=Mock(content="Test response"))]
        mock_openai.return_value.chat.completions.create.return_value = mock_response
        
        client = MiMoClient()
        response = client.chat([{"role": "user", "content": "test"}])
        
        assert response == "Test response"


class TestSecurityAnalyzer:
    """Test cases for SecurityAnalyzer."""
    
    def test_detect_hardcoded_secrets(self):
        """Test detection of hardcoded secrets."""
        from code_sentinel.analyzers.security import SecurityAnalyzer
        
        analyzer = SecurityAnalyzer()
        code = "api_key = 'sk-1234567890abcdef'"
        
        vulnerabilities = analyzer.analyze(code, "python")
        
        assert len(vulnerabilities) > 0
        assert any(v.get("subtype") == "hardcoded_secret" for v in vulnerabilities)
    
    def test_detect_sql_injection(self):
        """Test detection of SQL injection."""
        from code_sentinel.analyzers.security import SecurityAnalyzer
        
        analyzer = SecurityAnalyzer()
        code = "cursor.execute(f'SELECT * FROM users WHERE id = {user_id}')"
        
        vulnerabilities = analyzer.analyze(code, "python")
        
        assert len(vulnerabilities) > 0


class TestParser:
    """Test cases for CodeParser."""
    
    def test_parse_python_file(self, tmp_path):
        """Test parsing Python file."""
        from code_sentinel.core.parser import CodeParser
        
        parser = CodeParser()
        test_file = tmp_path / "test.py"
        test_file.write_text("def hello():\n    pass\n")
        
        code, language = parser.parse_file(str(test_file))
        
        assert code == "def hello():\n    pass\n"
        assert language == "python"
    
    def test_detect_language(self):
        """Test language detection."""
        from code_sentinel.core.parser import CodeParser
        from pathlib import Path
        
        parser = CodeParser()
        
        assert parser.detect_language(Path("test.py")) == "python"
        assert parser.detect_language(Path("test.js")) == "javascript"
        assert parser.detect_language(Path("test.ts")) == "typescript"
        assert parser.detect_language(Path("test.java")) == "java"
        assert parser.detect_language(Path("test.go")) == "go"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
