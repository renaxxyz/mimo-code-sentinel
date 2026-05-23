# Architecture

## System Overview

MiMo Code Sentinel is designed as a modular code analysis system with the following key components:

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLI Interface                           │
│                    (Click-based commands)                       │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      CodeSentinel Core                          │
│              (Orchestration & Coordination)                     │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│    Parser     │    │   Analyzers   │    │   Reporters   │
│    Module     │    │    Module     │    │    Module     │
└───────────────┘    └───────────────┘    └───────────────┘
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│  File I/O     │    │  MiMo API     │    │  HTML/JSON    │
│  Operations   │    │  Integration  │    │  Generation   │
└───────────────┘    └───────────────┘    └───────────────┘
```

## Component Details

### 1. CLI Interface

Built with Click library, provides command-line access to all features:

- `analyze` - Run code analysis
- `security` - Security-focused scan
- `docs` - Generate documentation
- `metrics` - Calculate code metrics

### 2. CodeSentinel Core

Main orchestration class that:
- Manages configuration
- Coordinates analyzers
- Handles file discovery
- Generates reports

### 3. Parser Module

Handles:
- File reading and encoding detection
- Language detection based on file extensions
- AST parsing for Python files
- Basic syntax validation

### 4. Analyzers Module

Three specialized analyzers:

#### SecurityAnalyzer
- Pattern-based vulnerability detection
- AI-powered analysis via MiMo API
- OWASP Top 10 compliance checking
- Severity classification

#### QualityAnalyzer
- Code complexity analysis
- Naming convention checks
- Documentation coverage
- Style consistency

#### PerformanceAnalyzer
- Algorithm efficiency detection
- Memory usage patterns
- Database query optimization
- Caching opportunities

### 5. Reporters Module

Generates reports in multiple formats:
- HTML with interactive charts
- JSON for programmatic access
- Terminal output for quick review

### 6. MiMo API Integration

Provides AI-powered capabilities:
- Deep code understanding
- Context-aware analysis
- Natural language explanations
- Improvement suggestions

## Data Flow

```
Input Files
     │
     ▼
┌─────────┐
│ Parser  │ ──→ Language Detection
└─────────┘
     │
     ▼
┌─────────┐
│ Code    │ ──→ Raw Code Content
│ Content │
└─────────┘
     │
     ├──────────────────────────────────────┐
     ▼                                      ▼
┌─────────────┐                    ┌─────────────┐
│ Pattern     │                    │ MiMo API    │
│ Matching    │                    │ Analysis    │
└─────────────┘                    └─────────────┘
     │                                      │
     └──────────────────────────────────────┘
                    │
                    ▼
            ┌─────────────┐
            │  Aggregate  │
            │   Results   │
            └─────────────┘
                    │
                    ▼
            ┌─────────────┐
            │  Generate   │
            │   Report    │
            └─────────────┘
                    │
                    ▼
              Output Files
```

## Design Principles

### 1. Modularity
Each component is independent and can be extended or replaced without affecting others.

### 2. Extensibility
New analyzers and reporters can be added by implementing the corresponding interfaces.

### 3. Configuration-Driven
All behavior can be customized through configuration files or environment variables.

### 4. AI-Enhanced
Pattern matching is combined with AI analysis for comprehensive coverage.

### 5. Performance
File operations are optimized, and API calls are batched when possible.

## Technology Stack

- **Language:** Python 3.8+
- **CLI:** Click
- **AI:** OpenAI SDK (MiMo API)
- **Reporting:** Jinja2, Rich
- **Testing:** Pytest
- **Linting:** Built-in pattern matching

## Extension Points

### Adding New Analyzers

1. Create a new class in `src/analyzers/`
2. Implement the `analyze(code, language)` method
3. Register in `src/analyzers/__init__.py`
4. Add to `CodeSentinel` class

### Adding New Reporters

1. Create a new class in `src/reporters/`
2. Implement the `generate(results, output)` method
3. Register in `src/reporters/__init__.py`
4. Add format option to CLI

### Adding Language Support

1. Add extension mapping in `src/core/parser.py`
2. Add language-specific patterns in analyzers
3. Update documentation
