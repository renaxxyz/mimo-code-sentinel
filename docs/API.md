# API Reference

## Core Classes

### CodeSentinel

Main entry point for code analysis operations.

```python
from code_sentinel import CodeSentinel

sentinel = CodeSentinel(api_key="your_api_key")
```

#### Methods

##### `analyze_file(file_path: str) -> AnalysisResult`

Analyze a single code file.

**Parameters:**
- `file_path` (str): Path to the file to analyze

**Returns:**
- `AnalysisResult`: Analysis results containing issues, suggestions, and metrics

**Example:**
```python
result = sentinel.analyze_file("src/main.py")
print(f"Issues found: {len(result.issues)}")
print(f"Quality score: {result.quality_score}")
```

##### `analyze_directory(dir_path: str, recursive: bool = True) -> List[AnalysisResult]`

Analyze all code files in a directory.

**Parameters:**
- `dir_path` (str): Path to the directory
- `recursive` (bool): Whether to analyze recursively (default: True)

**Returns:**
- `List[AnalysisResult]`: List of analysis results for each file

**Example:**
```python
results = sentinel.analyze_directory("./src", recursive=True)
for result in results:
    print(f"{result.file_path}: {len(result.issues)} issues")
```

##### `security_scan(path: str, severity: str = "medium") -> SecurityReport`

Run security-focused analysis.

**Parameters:**
- `path` (str): Path to analyze
- `severity` (str): Minimum severity level ("low", "medium", "high", "critical")

**Returns:**
- `SecurityReport`: Security analysis results

**Example:**
```python
report = sentinel.security_scan("./src", severity="high")
print(f"Vulnerabilities found: {len(report.vulnerabilities)}")
```

##### `generate_docs(path: str, output_dir: str) -> Dict[str, Any]`

Generate documentation for code.

**Parameters:**
- `path` (str): Path to document
- `output_dir` (str): Output directory for docs

**Returns:**
- `Dict`: Documentation generation results

**Example:**
```python
result = sentinel.generate_docs("./src", output_dir="./docs")
print(f"Files documented: {result['files_documented']}")
```

##### `get_metrics(path: str) -> CodeMetrics`

Calculate code metrics.

**Parameters:**
- `path` (str): Path to analyze

**Returns:**
- `CodeMetrics`: Code metrics and statistics

**Example:**
```python
metrics = sentinel.get_metrics("./src")
print(f"Total files: {metrics.total_files}")
print(f"Average complexity: {metrics.avg_complexity}")
```

##### `export_report(results: List[AnalysisResult], format: str = "html", output: str = None)`

Export analysis results to file.

**Parameters:**
- `results` (List[AnalysisResult]): Analysis results to export
- `format` (str): Output format ("html" or "json")
- `output` (str): Output file path

**Example:**
```python
results = sentinel.analyze_directory("./src")
sentinel.export_report(results, format="html", output="report.html")
```

---

## Data Classes

### AnalysisResult

Result of code analysis for a single file.

**Attributes:**
- `file_path` (str): Path to the analyzed file
- `language` (str): Programming language
- `issues` (List[Dict]): List of issues found
- `suggestions` (List[Dict]): List of improvement suggestions
- `metrics` (Dict): Code metrics
- `security_score` (float): Security score (0-100)
- `quality_score` (float): Quality score (0-100)
- `performance_score` (float): Performance score (0-100)

### SecurityReport

Aggregated security analysis results.

**Attributes:**
- `vulnerabilities` (List[Dict]): List of vulnerabilities
- `risk_score` (float): Overall risk score (0-100)
- `severity_counts` (Dict[str, int]): Count by severity level
- `recommendations` (List[str]): Security recommendations

### CodeMetrics

Code metrics and statistics.

**Attributes:**
- `total_files` (int): Total number of files
- `total_lines` (int): Total lines of code
- `avg_complexity` (float): Average cyclomatic complexity
- `maintainability` (float): Maintainability index (0-100)
- `test_coverage` (float): Estimated test coverage (0-100)
- `documentation_score` (float): Documentation score (0-100)

---

## Analyzers

### SecurityAnalyzer

Detects security vulnerabilities in code.

```python
from code_sentinel.analyzers import SecurityAnalyzer

analyzer = SecurityAnalyzer()
vulnerabilities = analyzer.analyze(code, "python")
```

**Detection Capabilities:**
- Hardcoded secrets and credentials
- SQL injection vulnerabilities
- Command injection risks
- Insecure random number generation
- Path traversal vulnerabilities
- OWASP Top 10 issues

### QualityAnalyzer

Evaluates code quality and style.

```python
from code_sentinel.analyzers import QualityAnalyzer

analyzer = QualityAnalyzer()
issues = analyzer.analyze(code, "python")
```

**Checks:**
- Function complexity
- Naming conventions
- Documentation quality
- Code style consistency
- Line length limits

### PerformanceAnalyzer

Identifies performance bottlenecks.

```python
from code_sentinel.analyzers import PerformanceAnalyzer

analyzer = PerformanceAnalyzer()
issues = analyzer.analyze(code, "python")
```

**Detection:**
- Nested loops (O(n²) complexity)
- String concatenation in loops
- Memory-intensive operations
- Database query patterns
- Missing caching opportunities
