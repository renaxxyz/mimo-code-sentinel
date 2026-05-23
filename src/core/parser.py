"""
Code parser module - handles file parsing and language detection.
"""

from pathlib import Path
from typing import Tuple, Optional
from ..utils.logger import get_logger

logger = get_logger(__name__)

# Language detection by file extension
LANGUAGE_MAP = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "typescript",
    ".jsx": "javascript",
    ".tsx": "typescript",
    ".java": "java",
    ".go": "go",
    ".rs": "rust",
    ".cpp": "cpp",
    ".c": "c",
    ".h": "c",
    ".hpp": "cpp",
    ".rb": "ruby",
    ".php": "php",
    ".swift": "swift",
    ".kt": "kotlin",
    ".cs": "csharp",
    ".scala": "scala",
    ".r": "r",
    ".m": "objective-c",
}


class CodeParser:
    """
    Parses code files and detects programming language.
    
    This class handles reading code files from disk and detecting
    their programming language based on file extension.
    """
    
    def __init__(self):
        """Initialize the code parser."""
        pass
    
    def parse_file(self, file_path: str) -> Tuple[str, str]:
        """
        Parse a code file and detect its language.
        
        Args:
            file_path: Path to the code file
            
        Returns:
            Tuple of (code_content, language)
            
        Raises:
            FileNotFoundError: If file doesn't exist
            UnicodeDecodeError: If file can't be decoded
        """
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Detect language
        language = self.detect_language(path)
        
        # Read file content
        try:
            with open(path, "r", encoding="utf-8") as f:
                code = f.read()
        except UnicodeDecodeError:
            # Try with latin-1 encoding as fallback
            with open(path, "r", encoding="latin-1") as f:
                code = f.read()
        
        logger.debug(f"Parsed {file_path} ({language}, {len(code)} chars)")
        return code, language
    
    def detect_language(self, path: Path) -> str:
        """
        Detect programming language from file extension.
        
        Args:
            path: Path object for the file
            
        Returns:
            Detected programming language string
        """
        suffix = path.suffix.lower()
        return LANGUAGE_MAP.get(suffix, "unknown")
    
    def get_file_info(self, file_path: str) -> dict:
        """
        Get information about a code file.
        
        Args:
            file_path: Path to the file
            
        Returns:
            Dictionary with file information
        """
        path = Path(file_path)
        code, language = self.parse_file(file_path)
        
        lines = code.split("\n")
        return {
            "path": str(path),
            "name": path.name,
            "language": language,
            "size_bytes": path.stat().st_size,
            "lines": len(lines),
            "characters": len(code),
            "functions": code.count("def ") + code.count("function "),
            "classes": code.count("class "),
            "imports": sum(1 for line in lines if line.strip().startswith(("import ", "from ")))
        }
