"""
HTML Reporter - Generates HTML reports for code analysis results.
"""

from typing import List, Any
from pathlib import Path
from jinja2 import Template
from ..utils.logger import get_logger

logger = get_logger(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MiMo Code Sentinel Report</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px; margin-bottom: 20px; }
        .header h1 { font-size: 2em; margin-bottom: 10px; }
        .header p { opacity: 0.9; }
        .card { background: white; border-radius: 10px; padding: 20px; margin-bottom: 20px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .card h2 { color: #333; margin-bottom: 15px; font-size: 1.3em; }
        .score-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 20px; }
        .score-card { text-align: center; padding: 20px; border-radius: 10px; }
        .score-card.security { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
        .score-card.quality { background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); }
        .score-card.performance { background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); }
        .score-value { font-size: 2.5em; font-weight: bold; color: white; }
        .score-label { color: rgba(255,255,255,0.9); margin-top: 5px; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #eee; }
        th { background: #f8f9fa; font-weight: 600; color: #555; }
        .severity-critical { color: #dc3545; font-weight: bold; }
        .severity-high { color: #fd7e14; font-weight: bold; }
        .severity-medium { color: #ffc107; }
        .severity-low { color: #28a745; }
        .badge { display: inline-block; padding: 3px 10px; border-radius: 15px; font-size: 0.8em; font-weight: 500; }
        .badge-critical { background: #f8d7da; color: #721c24; }
        .badge-high { background: #ffeaa7; color: #856404; }
        .badge-medium { background: #fff3cd; color: #856404; }
        .badge-low { background: #d4edda; color: #155724; }
        .file-path { color: #667eea; font-family: monospace; }
        .suggestion { background: #e8f4f8; border-left: 4px solid #667eea; padding: 15px; margin: 10px 0; border-radius: 0 5px 5px 0; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 MiMo Code Sentinel Report</h1>
            <p>AI-Powered Code Analysis & Security Scanner</p>
            <p>Files Analyzed: {{ total_files }} | Generated: {{ timestamp }}</p>
        </div>
        
        <div class="score-grid">
            <div class="score-card security">
                <div class="score-value">{{ security_score }}</div>
                <div class="score-label">Security Score</div>
            </div>
            <div class="score-card quality">
                <div class="score-value">{{ quality_score }}</div>
                <div class="score-label">Quality Score</div>
            </div>
            <div class="score-card performance">
                <div class="score-value">{{ performance_score }}</div>
                <div class="score-label">Performance Score</div>
            </div>
        </div>
        
        <div class="card">
            <h2>📋 Issues Summary</h2>
            <table>
                <thead>
                    <tr>
                        <th>Severity</th>
                        <th>Count</th>
                        <th>Description</th>
                    </tr>
                </thead>
                <tbody>
                    {% for issue in issues %}
                    <tr>
                        <td><span class="badge badge-{{ issue.severity }}">{{ issue.severity | upper }}</span></td>
                        <td>{{ issue.line }}</td>
                        <td>{{ issue.description }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        
        <div class="card">
            <h2>📁 File Analysis</h2>
            <table>
                <thead>
                    <tr>
                        <th>File</th>
                        <th>Language</th>
                        <th>Issues</th>
                        <th>Score</th>
                    </tr>
                </thead>
                <tbody>
                    {% for result in results %}
                    <tr>
                        <td class="file-path">{{ result.file_path }}</td>
                        <td>{{ result.language }}</td>
                        <td>{{ result.issues | length }}</td>
                        <td>{{ "%.1f" | format(result.quality_score) }}/100</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        
        {% if suggestions %}
        <div class="card">
            <h2>💡 AI Suggestions</h2>
            {% for suggestion in suggestions %}
            <div class="suggestion">
                {{ suggestion.content }}
            </div>
            {% endfor %}
        </div>
        {% endif %}
    </div>
</body>
</html>"""


class HTMLReporter:
    """Generates HTML reports for code analysis results."""
    
    def generate(self, results: List[Any], output_path: str = None):
        """
        Generate HTML report from analysis results.
        
        Args:
            results: List of AnalysisResult objects
            output_path: Path to save HTML file
        """
        from datetime import datetime
        
        # Calculate aggregate scores
        total_files = len(results)
        security_score = sum(r.security_score for r in results) / max(total_files, 1)
        quality_score = sum(r.quality_score for r in results) / max(total_files, 1)
        performance_score = sum(r.performance_score for r in results) / max(total_files, 1)
        
        # Collect all issues
        all_issues = []
        for result in results:
            all_issues.extend(result.issues)
        
        # Collect all suggestions
        all_suggestions = []
        for result in results:
            all_suggestions.extend(result.suggestions)
        
        # Render template
        template = Template(HTML_TEMPLATE)
        html = template.render(
            total_files=total_files,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            security_score=f"{security_score:.0f}",
            quality_score=f"{quality_score:.0f}",
            performance_score=f"{performance_score:.0f}",
            issues=all_issues,
            results=results,
            suggestions=all_suggestions
        )
        
        # Save to file
        if output_path:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, "w") as f:
                f.write(html)
            logger.info(f"HTML report saved to {output_path}")
        
        return html
