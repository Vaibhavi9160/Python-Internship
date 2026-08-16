# Advanced Python Library

A modular Python library demonstrating advanced Python programming concepts including decorators, generators, context managers, metaclasses, validation, serialization, testing, benchmarking, and a command-line interface.

## Features

- Custom decorators
  - Memoization
  - Retry logic
  - Execution timing
  - Input validation
- Generator-based processing
  - Lazy pipelines
  - CSV processing
  - JSONL processing
  - Text-file processing
  - Batch processing
  - Fibonacci generator
- Context managers
  - Temporary working-directory changes
- Metaclasses
  - Singleton implementation
- Validation utilities
- JSON serialization and deserialization
- Command-line interface
- Comprehensive automated tests
- Type checking with mypy
- Code formatting with Black
- Import sorting with isort
- Performance benchmarks
- Example programs

## Project Structure

```text
advanced-python-lib/
│
├── src/
│   └── advanced_python_lib/
│       ├── core/
│       │   ├── context_managers.py
│       │   ├── decorators.py
│       │   ├── generators.py
│       │   └── metaclasses.py
│       │
│       ├── serialization/
│       │   └── serializer.py
│       │
│       ├── validation/
│       │   └── validators.py
│       │
│       ├── cli.py
│       ├── exceptions.py
│       └── __init__.py
│
├── tests/
├── examples/
├── benchmarks/
├── docs/
├── pyproject.toml
└── README.md