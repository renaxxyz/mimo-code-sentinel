"""
Main CodeSentinel class - orchestrates all analysis operations.
"""

from pathlib import Path
from typing import List, Optional, Dict, Any
from dataclasses import dataclass
import json

from .config import AppConfig, load_config
from .core.mimo_client import MiMoClient
from .core.parser import CodeParser
from .analyzers.security import SecurityAnalyzer
from .analyzers.quality import QualityAnalyzer
from .analyzers.performance import PerformanceAnalyzer
from .reporters.html_reporter import HTMLReporter
from .reporters.json_reporter import JSONReporter
from .utils.logger import get_logger

logger = get_logger(__name__)


@dataclass
class AnalysisResult:
    """Result of code analysis for a single file."""
    file_path: str
    language: str
    issues: List[Dict[str, Any]]
    suggestions: List[Dict[str, Any]]
    metrics: Dict[str, Any]
    security_score: float
    quality_score: float
    performance_score: float


@dataclass
class SecurityReport:
    """Aggregated security analysis results."""
    vulnerabilities: List[Dict[str, Any]]
    risk_score: float
    severity_counts: Dict[str, int]
    recommendations: List[str]


@dataclass
class CodeMetrics:
    """Code metrics and statistics."""
    total_files: int
    total_lines: int
    avg_complexity: float
    maintainability: float
    test_coverage: float
    documentation_score: float


class CodeSentinel:
    """
    Main entry point for code analysis operations.
    
    This class orchestrates all analysis operations including:
    - Code quality analysis
    - Security vulnerability detection
    - Performance optimization
    - Documentation generation
    """
    
    def __init__(self, api_key: str = None, config: AppConfig = None):
        """
        Initialize CodeSentinel.
        
        Args:
            api_key: MiMo API key (optional, can use env var)
            config: Application configuration (optional)
        """
        self.config = config or load_config()
        if api_key:
            self.config.mimo.api_key = api_key
        
        self.mimo_client = MiMoClient(self.config.mimo)
        self.parser = CodeParser()
        self.security_analyzer = SecurityAnalyzer(self.mimo_client)
        self.quality_analyzer = QualityAnalyzer(self.mimo_client)
        self.performance_analyzer = PerformanceAnalyzer(self.mimo_client)
        
        logger.info("CodeSentinel initialized successfully")
    
    def analyze_file(self, file_path: str) -> AnalysisResult:
        """
        Analyze a single code file.
        
        Args:
            file_path: Path to the file to analyze
            
        Returns:
            AnalysisResult containing all analysis results
        """
        logger.info(f"Analyzing file: {file_path}")
        
        # Parse the file
        code, language = self.parser.parse_file(file_path)
        
        # Run all analyzers
        security_issues = self.security_analyzer.analyze(code, language)
        quality_issues = self.quality_analyzer.analyze(code, language)
        performance_issues = self.performance_analyzer.analyze(code, language)
        
        # Calculate scores
        security_score = self._calculate_security_score(security_issues)
        quality_score = self._calculate_quality_score(quality_issues)
        performance_score = self._calculate_performance_score(performance_issues)
        
        # Generate suggestions
        suggestions = self._generate_suggestions(code, language, security_issues + quality_issues + performance_issues)
        
        # Calculate metrics
        metrics = self._calculate_metrics(code, language)
        
        return AnalysisResult(
            file_path=file_path,
            language=language,
            issues=security_issues + quality_issues + performance_issues,
            suggestions=suggestions,
            metrics=metrics,
            security_score=security_score,
            quality_score=quality_score,
            performance_score=performance_score
        )
    
    def analyze_directory(self, dir_path: str, recursive: bool = True) -> List[AnalysisResult]:
        """
        Analyze all code files in a directory.
        
        Args:
            dir_path: Path to the directory
            recursive: Whether to analyze recursively
            
        Returns:
            List of AnalysisResult for each file
        """
        logger.info(f"Analyzing directory: {dir_path} (recursive={recursive})")
        
        results = []
        path = Path(dir_path)
        
        # Get all code files
        patterns = ["*.py", "*.js", "*.ts", "*.java", "*.go", "*.rs", "*.cpp", "*.c", "*.h"]
        files = []
        for pattern in patterns:
            if recursive:
                files.extend(path.rglob(pattern))
            else:
                files.extend(path.glob(pattern))
        
        # Filter out ignored patterns
        files = [f for f in files if not self._should_ignore(f)]
        
        # Analyze each file
        for file_path in files:
            try:
                result = self.analyze_file(str(file_path))
                results.append(result)
            except Exception as e:
                logger.error(f"Error analyzing {file_path}: {e}")
        
        return results
    
    def security_scan(self, path: str, severity: str = "medium") -> SecurityReport:
        """
        Run security-focused analysis.
        
        Args:
            path: Path to analyze
            severity: Minimum severity level to report
            
        Returns:
            SecurityReport with all vulnerabilities
        """
        logger.info(f"Running security scan on: {path}")
        
        # Analyze all files
        results = self.analyze_directory(path)
        
        # Aggregate vulnerabilities
        all_vulnerabilities = []
        for result in results:
            for issue in result.issues:
                if issue.get("type") == "security":
                    all_vulnerabilities.append(issue)
        
        # Filter by severity
        severity_levels = {"low": 0, "medium": 1, "high": 2, "critical": 3}
        min_level = severity_levels.get(severity, 1)
        filtered_vulns = [
            v for v in all_vulnerabilities
            if severity_levels.get(v.get("severity", "low"), 0) >= min_level
        ]
        
        # Calculate risk score
        risk_score = self._calculate_risk_score(filtered_vulns)
        
        # Count by severity
        severity_counts = {}
        for v in filtered_vulns:
            sev = v.get("severity", "low")
            severity_counts[sev] = severity_counts.get(sev, 0) + 1
        
        # Generate recommendations
        recommendations = self._generate_security_recommendations(filtered_vulns)
        
        return SecurityReport(
            vulnerabilities=filtered_vulns,
            risk_score=risk_score,
            severity_counts=severity_counts,
            recommendations=recommendations
        )
    
    def generate_docs(self, path: str, output_dir: str) -> Dict[str, Any]:
        """
        Generate documentation for code.
        
        Args:
            path: Path to document
            output_dir: Output directory for docs
            
        Returns:
            Documentation generation results
        """
        logger.info(f"Generating documentation for: {path}")
        
        # Analyze files
        results = self.analyze_directory(path)
        
        # Generate documentation using MiMo
        docs_generated = 0
        for result in results:
            try:
                self._generate_file_docs(result, output_dir)
                docs_generated += 1
            except Exception as e:
                logger.error(f"Error generating docs for {result.file_path}: {e}")
        
        return {
            "files_documented": docs_generated,
            "total_pages": docs_generated * 2,  # Estimate
            "output_dir": output_dir
        }
    
    def get_metrics(self, path: str) -> CodeMetrics:
        """
        Calculate code metrics.
        
        Args:
            path: Path to analyze
            
        Returns:
            CodeMetrics with all statistics
        """
        logger.info(f"Calculating metrics for: {path}")
        
        results = self.analyze_directory(path)
        
        total_files = len(results)
        total_lines = sum(r.metrics.get("lines", 0) for r in results)
        avg_complexity = sum(r.metrics.get("complexity", 0) for r in results) / max(total_files, 1)
        maintainability = sum(r.quality_score for r in results) / max(total_files, 1)
        test_coverage = self._estimate_test_coverage(path)
        documentation_score = self._calculate_documentation_score(results)
        
        return CodeMetrics(
            total_files=total_files,
            total_lines=total_lines,
            avg_complexity=avg_complexity,
            maintainability=maintainability,
            test_coverage=test_coverage,
            documentation_score=documentation_score
        )
    
    def export_report(self, results: List[AnalysisResult], format: str = "html", output: str = None):
        """Export analysis results to file."""
        if format == "html":
            reporter = HTMLReporter()
        elif format == "json":
            reporter = JSONReporter()
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        reporter.generate(results, output)
    
    def _should_ignore(self, path: Path) -> bool:
        """Check if path should be ignored."""
        for pattern in self.config.analysis.ignore_patterns:
            if path.match(pattern):
                return True
        return False
    
    def _calculate_security_score(self, issues: List[Dict]) -> float:
        """Calculate security score from issues."""
        if not issues:
            return 100.0
        penalty = sum(10 if i.get("severity") == "critical" else 5 if i.get("severity") == "high" else 2 for i in issues)
        return max(0, 100 - penalty)
    
    def _calculate_quality_score(self, issues: List[Dict]) -> float:
        """Calculate quality score from issues."""
        if not issues:
            return 100.0
        penalty = len(issues) * 3
        return max(0, 100 - penalty)
    
    def _calculate_performance_score(self, issues: List[Dict]) -> float:
        """Calculate performance score from issues."""
        if not issues:
            return 100.0
        penalty = len(issues) * 5
        return max(0, 100 - penalty)
    
    def _generate_suggestions(self, code: str, language: str, issues: List[Dict]) -> List[Dict]:
        """Generate improvement suggestions using MiMo."""
        if not issues:
            return []
        
        try:
            prompt = f"Based on these issues in {language} code, provide improvement suggestions:\n"
            for issue in issues[:5]:  # Limit to 5 issues
                prompt += f"- {issue.get('description', 'Unknown issue')}\n"
            
            response = self.mimo_client.chat([
                {"role": "system", "content": "You are a code improvement expert. Provide concise, actionable suggestions."},
                {"role": "user", "content": prompt}
            ])
            
            return [{"type": "ai_suggestion", "content": response}]
        except Exception as e:
            logger.error(f"Error generating suggestions: {e}")
            return []
    
    def _calculate_metrics(self, code: str, language: str) -> Dict[str, Any]:
        """Calculate basic code metrics."""
        lines = code.split("\n")
        return {
            "lines": len(lines),
            "characters": len(code),
            "complexity": self._estimate_complexity(code),
            "functions": code.count("def ") + code.count("function "),
            "classes": code.count("class ")
        }
    
    def _estimate_complexity(self, code: str) -> int:
        """Estimate cyclomatic complexity."""
        complexity = 1
        keywords = ["if ", "elif ", "else:", "for ", "while ", "except ", "case "]
        for keyword in keywords:
            complexity += code.count(keyword)
        return complexity
    
    def _calculate_risk_score(self, vulnerabilities: List[Dict]) -> float:
        """Calculate overall risk score."""
        if not vulnerabilities:
            return 0.0
        total_risk = sum(
            100 if v.get("severity") == "critical" else
            75 if v.get("severity") == "high" else
            50 if v.get("severity") == "medium" else 25
            for v in vulnerabilities
        )
        return min(100, total_risk / len(vulnerabilities))
    
    def _generate_security_recommendations(self, vulnerabilities: List[Dict]) -> List[str]:
        """Generate security recommendations."""
        recommendations = []
        if any(v.get("severity") == "critical" for v in vulnerabilities):
            recommendations.append("Immediately address critical vulnerabilities")
        if len(vulnerabilities) > 10:
            recommendations.append("Consider implementing automated security scanning in CI/CD")
        return recommendations
    
    def _generate_file_docs(self, result: AnalysisResult, output_dir: str):
        """Generate documentation for a single file."""
        # Implementation for doc generation
        pass
    
    def _estimate_test_coverage(self, path: str) -> float:
        """Estimate test coverage based on test files."""
        # Simple estimation based on test file existence
        test_files = list(Path(path).rglob("test_*.py"))
        source_files = list(Path(path).rglob("*.py"))
        if not source_files:
            return 0.0
        return min(100, (len(test_files) / len(source_files)) * 100)
    
    def _calculate_documentation_score(self, results: List[AnalysisResult]) -> float:
        """Calculate documentation score."""
        if not results:
            return 0.0
        scores = [r.metrics.get("documentation", 50) for r in results]
        return sum(scores) / len(scores)
