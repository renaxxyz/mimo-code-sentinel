"""
JSON Reporter - Generates JSON reports for code analysis results.
"""

import json
from typing import List, Any
from pathlib import Path
from datetime import datetime
from ..utils.logger import get_logger

logger = get_logger(__name__)


class JSONReporter:
    """Generates JSON reports for code analysis results."""
    
    def generate(self, results: List[Any], output_path: str = None):
        """
        Generate JSON report from analysis results.
        
        Args:
            results: List of AnalysisResult objects
            output_path: Path to save JSON file
        """
        # Calculate aggregate scores
        total_files = len(results)
        security_score = sum(r.security_score for r in results) / max(total_files, 1)
        quality_score = sum(r.quality_score for r in results) / max(total_files, 1)
        performance_score = sum(r.performance_score for r in results) / max(total_files, 1)
        
        # Build report
        report = {
            "metadata": {
                "tool": "MiMo Code Sentinel",
                "version": "1.0.0",
                "generated_at": datetime.now().isoformat(),
                "total_files": total_files
            },
            "scores": {
                "security": round(security_score, 2),
                "quality": round(quality_score, 2),
                "performance": round(performance_score, 2)
            },
            "files": [
                {
                    "path": r.file_path,
                    "language": r.language,
                    "issues": r.issues,
                    "suggestions": r.suggestions,
                    "metrics": r.metrics,
                    "scores": {
                        "security": r.security_score,
                        "quality": r.quality_score,
                        "performance": r.performance_score
                    }
                }
                for r in results
            ],
            "summary": {
                "total_issues": sum(len(r.issues) for r in results),
                "critical_issues": sum(1 for r in results for i in r.issues if i.get("severity") == "critical"),
                "high_issues": sum(1 for r in results for i in r.issues if i.get("severity") == "high"),
                "medium_issues": sum(1 for r in results for i in r.issues if i.get("severity") == "medium"),
                "low_issues": sum(1 for r in results for i in r.issues if i.get("severity") == "low")
            }
        }
        
        # Save to file
        if output_path:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, "w") as f:
                json.dump(report, f, indent=2)
            logger.info(f"JSON report saved to {output_path}")
        
        return report
