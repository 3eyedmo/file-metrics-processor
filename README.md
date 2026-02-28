# File Metrics Processor

A clean, test-driven Python project for processing large CSV/JSON files and extracting statistical metrics in a scalable, maintainable way.

## Features

- Clean modular architecture
- Centralized error handling
- Structured logging
- Test-driven development (pytest)
- Designed for large-scale data processing

## Design Decisions

- **Separation of concerns**: validation, metrics extraction, logging, and processing logic are isolated.
- **Explicit exceptions**: custom exception classes for precise error handling.
- **Test coverage**: critical logic is fully unit tested.
- **Scalability mindset**: processing pipeline designed for extension (streaming, chunked reading, distributed workloads).

## Run

```bash
pip install -r requirements.txt
python run.py data.csv
```

## Example

```bash
python run.py data/sample_report.csv
```