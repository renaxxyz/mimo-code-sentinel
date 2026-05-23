#!/usr/bin/env python3
"""
MiMo Code Sentinel - AI-Powered Code Analysis & Security Scanner
Main entry point for the application.
"""

import sys
import click
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

from code_sentinel import CodeSentinel
from code_sentinel.config import load_config
from code_sentinel.utils.logger import setup_logging

console = Console()


@click.group()
@click.option("--api-key", envvar="MIMO_API_KEY", help="MiMo API key")
@click.option("--model", envvar="MIMO_MODEL", default="mimo-v2-pro", help="MiMo model to use")
@click.option("--verbose", "-v", is_flag=True, help="Enable verbose output")
@click.pass_context
def cli(ctx, api_key, model, verbose):
    """MiMo Code Sentinel - AI-Powered Code Analysis & Security Scanner"""
    ctx.ensure_object(dict)
    ctx.obj["api_key"] = api_key
    ctx.obj["model"] = model
    ctx.obj["verbose"] = verbose
    setup_logging("DEBUG" if verbose else "INFO")


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--recursive", "-r", is_flag=True, help="Analyze recursively")
@click.option("--format", "-f", type=click.Choice(["html", "json", "terminal"]), default="terminal")
@click.option("--output", "-o", type=click.Path(), help="Output file path")
@click.pass_context
def analyze(ctx, path, recursive, format, output):
    """Analyze code files for quality, security, and performance issues."""
    config = load_config()
    config.mimo.api_key = ctx.obj["api_key"]
    config.mimo.model = ctx.obj["model"]

    sentinel = CodeSentinel(config=config)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Analyzing code...", total=None)

        path_obj = Path(path)
        if path_obj.is_file():
            results = [sentinel.analyze_file(str(path_obj))]
        else:
            results = sentinel.analyze_directory(str(path_obj), recursive=recursive)

        progress.update(task, completed=True)

    if format == "terminal":
        display_terminal_report(results)
    elif format == "html":
        sentinel.export_report(results, format="html", output=output or "report.html")
        console.print(f"[green]✓[/green] Report saved to {output or 'report.html'}")
    elif format == "json":
        sentinel.export_report(results, format="json", output=output or "report.json")
        console.print(f"[green]✓[/green] Report saved to {output or 'report.json'}")


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--severity", "-s", type=click.Choice(["low", "medium", "high", "critical"]), default="medium")
@click.pass_context
def security(ctx, path, severity):
    """Run security-focused analysis on code."""
    config = load_config()
    config.mimo.api_key = ctx.obj["api_key"]
    config.mimo.model = ctx.obj["model"]

    sentinel = CodeSentinel(config=config)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Running security scan...", total=None)
        report = sentinel.security_scan(path, severity=severity)
        progress.update(task, completed=True)

    display_security_report(report)


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--output", "-o", type=click.Path(), default="./docs")
@click.pass_context
def docs(ctx, path, output):
    """Generate documentation for code."""
    config = load_config()
    config.mimo.api_key = ctx.obj["api_key"]
    config.mimo.model = ctx.obj["model"]

    sentinel = CodeSentinel(config=config)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Generating documentation...", total=None)
        report = sentinel.generate_docs(path, output_dir=output)
        progress.update(task, completed=True)

    console.print(f"[green]✓[/green] Documentation generated in {output}")
    console.print(f"  Files documented: {report.files_documented}")
    console.print(f"  Total pages: {report.total_pages}")


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.pass_context
def metrics(ctx, path):
    """Display code metrics and statistics."""
    config = load_config()
    config.mimo.api_key = ctx.obj["api_key"]
    config.mimo.model = ctx.obj["model"]

    sentinel = CodeSentinel(config=config)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Calculating metrics...", total=None)
        code_metrics = sentinel.get_metrics(path)
        progress.update(task, completed=True)

    display_metrics(code_metrics)


def display_terminal_report(results):
    """Display analysis results in terminal format."""
    table = Table(title="MiMo Code Sentinel Report")
    table.add_column("File", style="cyan")
    table.add_column("Language", style="magenta")
    table.add_column("Issues", justify="right", style="red")
    table.add_column("Score", justify="right", style="green")

    total_issues = 0
    for result in results:
        table.add_row(
            result.file_path,
            result.language,
            str(len(result.issues)),
            f"{result.quality_score:.1f}/100"
        )
        total_issues += len(result.issues)

    console.print(table)
    console.print(f"\nTotal Issues Found: {total_issues}")


def display_security_report(report):
    """Display security scan results."""
    panel = Panel(
        f"[red]Vulnerabilities Found: {len(report.vulnerabilities)}[/red]\n"
        f"[yellow]Risk Score: {report.risk_score:.1f}/100[/yellow]\n\n"
        "\n".join([f"• {v.severity}: {v.description}" for v in report.vulnerabilities[:10]]),
        title="Security Scan Results",
        border_style="red" if report.vulnerabilities else "green"
    )
    console.print(panel)


def display_metrics(metrics):
    """Display code metrics."""
    table = Table(title="Code Metrics")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", justify="right", style="green")

    table.add_row("Total Files", str(metrics.total_files))
    table.add_row("Total Lines", str(metrics.total_lines))
    table.add_row("Average Complexity", f"{metrics.avg_complexity:.2f}")
    table.add_row("Maintainability Index", f"{metrics.maintainability:.1f}/100")
    table.add_row("Test Coverage (est.)", f"{metrics.test_coverage:.1f}%")
    table.add_row("Documentation Score", f"{metrics.documentation_score:.1f}/100")

    console.print(table)


if __name__ == "__main__":
    cli()
