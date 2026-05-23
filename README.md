# MiMo Code Sentinel

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MiMo Powered](https://img.shields.io/badge/AI-MiMo-green.svg)](https://api.xiaomimimo.com)

## 🚀 Overview

**MiMo Code Sentinel** is an advanced AI-powered code analysis and security scanning tool built on top of Xiaomi's MiMo API. It provides intelligent code review, vulnerability detection, performance optimization suggestions, and automated documentation generation.

Unlike traditional static analysis tools, Code Sentinel leverages MiMo's deep understanding of code semantics to provide context-aware insights that go beyond pattern matching. It understands code intent, identifies complex security vulnerabilities, and suggests meaningful improvements.

## ✨ Key Features

- **🔍 Intelligent Code Review**: Deep semantic analysis of code quality, style, and best practices
- **🛡️ Security Vulnerability Detection**: Identifies OWASP Top 10, injection attacks, authentication flaws
- **⚡ Performance Optimization**: Detects bottlenecks, memory leaks, and inefficient algorithms
- **📝 Auto Documentation**: Generates comprehensive docstrings, README files, and API documentation
- **🔄 Refactoring Suggestions**: Recommends code improvements with before/after examples
- **📊 Code Metrics**: Calculates complexity scores, test coverage estimates, maintainability index
- **🌐 Multi-Language Support**: Python, JavaScript, TypeScript, Java, Go, Rust, C++
- **🎯 Context-Aware Analysis**: Understands project structure and dependencies

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    MiMo Code Sentinel                   │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │   Scanner    │  │   Parser     │  │   Analyzer   │  │
│  │   Engine     │──│   Module     │──│   Core       │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│         │                │                   │          │
│         ▼                ▼                   ▼          │
│  ┌─────────────────────────────────────────────────┐   │
│  │              MiMo API Integration               │   │
│  │         (Semantic Understanding Layer)          │   │
│  └─────────────────────────────────────────────────┘   │
│         │                │                   │          │
│         ▼                ▼                   ▼          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Security    │  │  Performance │  │  Quality     │  │
│  │  Analyzer    │  │  Analyzer    │  │  Analyzer    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│         │                │                   │          │
│         └────────────────┼───────────────────┘          │
│                          ▼                              │
│  ┌─────────────────────────────────────────────────┐   │
│  │              Report Generator                   │   │
│  │     (HTML, JSON, Markdown, Terminal)            │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/renaxxyz/mimo-code-sentinel.git
cd mimo-code-sentinel

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Set up configuration
cp .env.example .env
# Edit .env with your MiMo API key
```

## 🔧 Configuration

Create a `.env` file in the project root:

```bash
# MiMo API Configuration
MIMO_API_KEY=your_api_key_here
MIMO_MODEL=mimo-v2-pro
MIMO_BASE_URL=https://api.xiaomimimo.com/v1

# Analysis Settings
MAX_FILE_SIZE_MB=5
ANALYSIS_TIMEOUT=300
DEFAULT_LANGUAGE=python

# Report Settings
DEFAULT_FORMAT=html
INCLUDE_SUGGESTIONS=true
INCLUDE_METRICS=true
```

## 💻 Usage

### Command Line Interface

```bash
# Analyze a single file
python -m code_sentinel analyze path/to/file.py

# Analyze entire directory
python -m code_sentinel analyze ./src --recursive

# Security-focused scan
python -m code_sentinel security ./src --severity high

# Generate documentation
python -m code_sentinel docs ./src --output ./docs

# Performance analysis
python -m code_sentinel performance ./src --threshold 0.8
```

### Python API

```python
from code_sentinel import CodeSentinel
from code_sentinel.analyzers import SecurityAnalyzer, QualityAnalyzer

# Initialize the sentinel
sentinel = CodeSentinel(api_key="your_api_key")

# Analyze a file
results = sentinel.analyze_file("src/main.py")

# Run security scan
security_results = sentinel.security_scan("./src", severity="high")

# Generate documentation
sentinel.generate_docs("./src", output_dir="./docs")

# Get code metrics
metrics = sentinel.get_metrics("./src")
print(f"Complexity Score: {metrics.complexity}")
print(f"Maintainability: {metrics.maintainability}")
```

### Advanced Usage

```python
from code_sentinel import CodeSentinel
from code_sentinel.config import AnalysisConfig

# Custom configuration
config = AnalysisConfig(
    enable_security=True,
    enable_performance=True,
    enable_quality=True,
    ai_model="mimo-v2-pro",
    max_depth=5,
    ignore_patterns=["**/test_*", "**/__pycache__/**"]
)

sentinel = CodeSentinel(config=config)

# Batch analysis
files = ["src/module1.py", "src/module2.py", "src/module3.py"]
results = sentinel.analyze_batch(files)

# Export reports
sentinel.export_report(results, format="html", output="report.html")
sentinel.export_report(results, format="json", output="report.json")
```

## 📚 API Reference

### Core Classes

#### `CodeSentinel`
Main entry point for code analysis operations.

```python
class CodeSentinel:
    def __init__(self, api_key: str = None, config: AnalysisConfig = None)
    def analyze_file(self, file_path: str) -> AnalysisResult
    def analyze_directory(self, dir_path: str, recursive: bool = True) -> List[AnalysisResult]
    def security_scan(self, path: str, severity: str = "medium") -> SecurityReport
    def performance_analysis(self, path: str) -> PerformanceReport
    def generate_docs(self, path: str, output_dir: str) -> DocumentationReport
    def get_metrics(self, path: str) -> CodeMetrics
```

#### `AnalysisResult`
Contains analysis results for a single file.

```python
class AnalysisResult:
    file_path: str
    language: str
    issues: List[Issue]
    suggestions: List[Suggestion]
    metrics: CodeMetrics
    security_score: float
    quality_score: float
```

#### `SecurityReport`
Aggregated security analysis results.

```python
class SecurityReport:
    vulnerabilities: List[Vulnerability]
    risk_score: float
    severity_counts: Dict[str, int]
    recommendations: List[str]
```

### Analyzers

#### `SecurityAnalyzer`
Detects security vulnerabilities in code.

```python
class SecurityAnalyzer:
    def analyze(self, code: str, language: str) -> List[Vulnerability]
    def check_owasp_top10(self, code: str) -> List[Issue]
    def detect_injection_risks(self, code: str) -> List[Issue]
```

#### `QualityAnalyzer`
Evaluates code quality and style.

```python
class QualityAnalyzer:
    def analyze(self, code: str, language: str) -> QualityReport
    def check_complexity(self, code: str) -> ComplexityReport
    def check_style(self, code: str) -> StyleReport
```

#### `PerformanceAnalyzer`
Identifies performance bottlenecks.

```python
class PerformanceAnalyzer:
    def analyze(self, code: str, language: str) -> PerformanceReport
    def detect_memory_leaks(self, code: str) -> List[Issue]
    def find_bottlenecks(self, code: str) -> List[Issue]
```

## 🧪 Testing

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest tests/ --cov=code_sentinel --cov-report=html

# Run specific test suite
python -m pytest tests/test_security.py -v

# Run integration tests
python -m pytest tests/integration/ -v
```

## 📊 Sample Output

### Terminal Report
```
╔══════════════════════════════════════════════════════════════╗
║                 MiMo Code Sentinel Report                   ║
╠══════════════════════════════════════════════════════════════╣
║  Project: my_project                                        ║
║  Files Analyzed: 24                                         ║
║  Analysis Date: 2026-05-22 14:30:00                         ║
╠══════════════════════════════════════════════════════════════╣
║  SUMMARY                                                    ║
║  ───────────────────────────────────────────────────────────║
║  Security Score:    85/100  ████████████████░░░░  Good      ║
║  Quality Score:     92/100  ██████████████████░░  Excellent ║
║  Performance Score: 78/100  ████████████████░░░░  Good      ║
╠══════════════════════════════════════════════════════════════╣
║  CRITICAL ISSUES (2)                                        ║
║  ───────────────────────────────────────────────────────────║
║  [CRITICAL] src/auth.py:45 - SQL Injection vulnerability    ║
║  [CRITICAL] src/api.py:112 - Hardcoded API key detected     ║
╠══════════════════════════════════════════════════════════════╣
║  WARNINGS (5)                                               ║
║  ───────────────────────────────────────────────────────────║
║  [WARNING] src/utils.py:23 - Function complexity too high   ║
║  [WARNING] src/models.py:67 - Missing type hints            ║
║  [WARNING] src/handlers.py:89 - No error handling           ║
║  [WARNING] src/config.py:12 - Insecure default values       ║
║  [WARNING] src/db.py:34 - Connection not properly closed    ║
╚══════════════════════════════════════════════════════════════╝
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Xiaomi MiMo team for the powerful AI API
- OWASP for security vulnerability classifications
- Python AST module for code parsing
- All contributors who help improve this tool

## 📧 Contact

- GitHub: [@renaxxyz](https://github.com/renaxxyz)
- Project Link: https://github.com/renaxxyz/mimo-code-sentinel
