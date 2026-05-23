"""
MiMo API Client - Integration with Xiaomi's MiMo AI Model.

This module provides a client for interacting with Xiaomi's MiMo API,
enabling intelligent code analysis, security detection, and documentation
generation powered by advanced AI capabilities.
"""

import os
from typing import Optional, List, Dict, Any
from openai import OpenAI
from ..utils.logger import get_logger

logger = get_logger(__name__)


class MiMoClient:
    """
    Client for Xiaomi MiMo API integration.
    
    This class provides methods to interact with MiMo's AI capabilities
    for code analysis, security detection, and documentation generation.
    
    Usage:
        client = MiMoClient(api_key="your_api_key")
        response = client.analyze_code(code, "python")
    """
    
    def __init__(self, config=None):
        """
        Initialize MiMo client.
        
        Args:
            config: MiMoConfig instance or will use environment variables
        """
        if config:
            self.api_key = config.api_key
            self.model = config.model
            self.base_url = config.base_url
            self.max_tokens = config.max_tokens
            self.temperature = config.temperature
        else:
            self.api_key = os.getenv("MIMO_API_KEY", "")
            self.model = os.getenv("MIMO_MODEL", "mimo-v2-pro")
            self.base_url = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
            self.max_tokens = 4096
            self.temperature = 0.3
        
        # Initialize OpenAI client with MiMo configuration
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
        
        logger.info(f"MiMoClient initialized with model: {self.model}")
    
    def chat(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """
        Send chat completion request to MiMo API.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            **kwargs: Additional parameters for the API call
            
        Returns:
            Generated response text
            
        Raises:
            Exception: If API call fails
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=kwargs.get("max_tokens", self.max_tokens),
                temperature=kwargs.get("temperature", self.temperature)
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"MiMo API call failed: {e}")
            raise
    
    def analyze_code(self, code: str, language: str, task: str = "analyze") -> str:
        """
        Analyze code using MiMo's understanding capabilities.
        
        Args:
            code: Source code to analyze
            language: Programming language
            task: Type of analysis (analyze, security, performance, quality)
            
        Returns:
            Analysis results as text
        """
        system_prompts = {
            "analyze": f"You are an expert code analyst. Analyze this {language} code for quality, best practices, and potential improvements.",
            "security": f"You are a security expert. Analyze this {language} code for security vulnerabilities, focusing on OWASP Top 10, injection attacks, and authentication flaws.",
            "performance": f"You are a performance optimization expert. Analyze this {language} code for bottlenecks, memory leaks, and efficiency improvements.",
            "quality": f"You are a code quality expert. Analyze this {language} code for readability, maintainability, and adherence to best practices.",
            "document": f"You are a technical documentation expert. Generate comprehensive documentation for this {language} code."
        }
        
        messages = [
            {"role": "system", "content": system_prompts.get(task, system_prompts["analyze"])},
            {"role": "user", "content": f"```{language}\n{code}\n```"}
        ]
        
        return self.chat(messages)
    
    def detect_vulnerabilities(self, code: str, language: str) -> List[Dict[str, Any]]:
        """
        Detect security vulnerabilities in code.
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            List of vulnerability dictionaries
        """
        prompt = f"""Analyze this {language} code for security vulnerabilities.
        
Return a JSON array of vulnerabilities found. Each vulnerability should have:
- severity: critical/high/medium/low
- type: vulnerability type (e.g., sql_injection, xss, hardcoded_secret)
- description: detailed description
- line: approximate line number
- recommendation: how to fix

Code:
```{language}
{code}
```

Return ONLY the JSON array, no other text."""

        response = self.chat([
            {"role": "system", "content": "You are a security vulnerability detector. Return only valid JSON."},
            {"role": "user", "content": prompt}
        ])
        
        try:
            import json
            # Try to extract JSON from response
            response = response.strip()
            if response.startswith("```json"):
                response = response[7:]
            if response.endswith("```"):
                response = response[:-3]
            return json.loads(response.strip())
        except:
            return [{"severity": "info", "type": "analysis", "description": response, "line": 0, "recommendation": "Review manually"}]
    
    def generate_documentation(self, code: str, language: str) -> str:
        """
        Generate documentation for code.
        
        Args:
            code: Source code to document
            language: Programming language
            
        Returns:
            Generated documentation
        """
        return self.analyze_code(code, language, task="document")
    
    def suggest_improvements(self, code: str, language: str, issues: List[Dict]) -> str:
        """
        Suggest code improvements based on issues found.
        
        Args:
            code: Source code
            language: Programming language
            issues: List of issues found
            
        Returns:
            Improvement suggestions
        """
        issues_text = "\n".join([f"- {i.get('description', 'Unknown')}" for i in issues[:10]])
        
        prompt = f"""Based on these issues found in {language} code, provide specific improvement suggestions:

Issues:
{issues_text}

Code:
```{language}
{code}
```

Provide actionable suggestions with code examples where applicable."""

        return self.chat([
            {"role": "system", "content": "You are a code improvement expert. Provide practical, actionable suggestions."},
            {"role": "user", "content": prompt}
        ])
