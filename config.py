"""
Configuration management for MiMo Code Sentinel.
"""

import os
from pathlib import Path
from typing import Optional
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class MiMoConfig(BaseModel):
    """MiMo API configuration."""
    api_key: str = Field(default_factory=lambda: os.getenv("MIMO_API_KEY", ""))
    model: str = Field(default_factory=lambda: os.getenv("MIMO_MODEL", "mimo-v2-pro"))
    base_url: str = Field(default_factory=lambda: os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1"))
    max_tokens: int = 4096
    temperature: float = 0.3


class AnalysisConfig(BaseModel):
    """Analysis configuration."""
    enable_security: bool = True
    enable_performance: bool = True
    enable_quality: bool = True
    enable_docs_generation: bool = True
    max_file_size_mb: int = Field(default_factory=lambda: int(os.getenv("MAX_FILE_SIZE_MB", "5")))
    timeout: int = Field(default_factory=lambda: int(os.getenv("ANALYSIS_TIMEOUT", "300")))
    default_language: str = Field(default_factory=lambda: os.getenv("DEFAULT_LANGUAGE", "python"))
    ignore_patterns: list = Field(default_factory=lambda: [
        "**/__pycache__/**",
        "**/node_modules/**",
        "**/.git/**",
        "**/venv/**",
        "**/*.pyc",
        "**/*.pyo"
    ])


class ReportConfig(BaseModel):
    """Report generation configuration."""
    default_format: str = Field(default_factory=lambda: os.getenv("DEFAULT_FORMAT", "html"))
    include_suggestions: bool = Field(default_factory=lambda: os.getenv("INCLUDE_SUGGESTIONS", "true").lower() == "true")
    include_metrics: bool = Field(default_factory=lambda: os.getenv("INCLUDE_METRICS", "true").lower() == "true")
    output_dir: str = "reports"


class AppConfig(BaseModel):
    """Main application configuration."""
    mimo: MiMoConfig = Field(default_factory=MiMoConfig)
    analysis: AnalysisConfig = Field(default_factory=AnalysisConfig)
    report: ReportConfig = Field(default_factory=ReportConfig)
    log_level: str = Field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    log_file: Optional[str] = Field(default_factory=lambda: os.getenv("LOG_FILE"))


def load_config() -> AppConfig:
    """Load configuration from environment variables."""
    return AppConfig()
