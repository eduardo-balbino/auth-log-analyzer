# Auth Log Analyzer

A lightweight Python project for parsing authentication and security log entries into structured JSON.

> **Status:** Early development — parser reliability and input validation are in progress.

## Overview

Auth Log Analyzer currently reads a sample log file, parses each entry, and prints the resulting events as formatted JSON. It is being developed as a learning project focused on Python, log parsing, and security-oriented event analysis.

The current version provides a basic parser. Detection rules, incident analysis, a command-line interface, and other planned capabilities are not implemented yet.

## Current Features

- Reads the included sample authentication log.
- Extracts the timestamp, severity level, and event name.
- Collects dynamic `key=value` fields as event attributes.
- Skips lines that do not contain enough fields for the current parser.
- Prints parsed events as JSON.

## Requirements

- Python 3
- No third-party dependencies

## Getting Started

Run the parser from the project root:

```bash
python src/authlog/parser.py
```

The parser reads `samples/auth.log` and writes formatted JSON to standard output.

## Example

A log entry such as:

```text
2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip=192.168.1.10
```

is parsed into:

```json
{
  "timestamp": "2026-12-03 10:15:32",
  "level": "INFO",
  "event": "LOGIN_SUCCESS",
  "attributes": {
    "user": "edu",
    "ip": "192.168.1.10"
  }
}
```

## Project Structure

```text
.
├── docs/
│   ├── DIR_STRUCTURE.md
│   └── PROJECT_STATE.md
├── samples/
│   └── auth.log
└── src/
    └── authlog/
        ├── __init__.py
        └── parser.py
```

## Current Limitations

- The input file is currently fixed to `samples/auth.log`.
- The parser supports the sample log format and does not yet validate all malformed entries.
- There is no configurable CLI, detection engine, or automated test suite yet.

See [PROJECT_STATE.md](docs/PROJECT_STATE.md) for the development status and roadmap.

## Roadmap

The project is being developed incrementally. Planned work includes improving input validation, standardizing event handling, and adding automated tests. Longer-term directions include deterministic detection rules, a CLI, and additional analysis capabilities.

## License

This project is licensed under the Apache License 2.0. See [LICENSE.md](LICENSE.md) for the full license text.