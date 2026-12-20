# Auth Log Analyzer

A lightweight Python project for parsing authentication and security log entries into structured JSON, with an initial focus on reliable log processing and input validation.

> **Status:** Final validation and release preparation.
> **Target release:** v0.1 — Reliable Parser

## Overview

Auth Log Analyzer is a security event analysis project initially focused on Linux authentication and security logs.

The current implementation reads a sample dataset, parses structured log entries, extracts event attributes, validates their values, and prints the resulting events as formatted JSON.

**Important:** The current `samples/auth.log` file contains 34 synthetic log entries using a custom structured format. It does not reproduce the native Linux `auth.log` format.

The initial real-world target is Linux authentication logging, particularly SSH authentication attempts, successful and failed logins, user sessions, and `sudo` activity. Support for native Linux log entries is planned for a future release.

The project is being developed incrementally as a learning and portfolio project focused on Python, software engineering, log parsing, and Blue Team / Detection Engineering concepts.

Detection rules, incident analysis, a configurable command-line interface, and other planned capabilities are not implemented yet.

## Current Features

- Reads the included synthetic sample log file.
- Extracts timestamps, log levels, and event names.
- Collects dynamic `key=value` fields as event attributes.
- Validates the timestamp format and calendar validity.
- Accepts the configured log levels: `INFO`, `WARN`, `WARNING`, `ERROR`, and `DEBUG`.
- Validates IP addresses using Python's `ipaddress` module.
- Validates port values as numeric values within the range of 1–65535.
- Preserves invalid attribute values in `invalid_fields`.
- Preserves repeated attributes in `duplicate_fields`.
- Preserves malformed tokens in `malformed_fields`.
- Rejects entries with invalid or incomplete headers.
- Produces a consistent event structure.
- Includes automated tests using Python's `unittest`.
- Prints parsed events as formatted JSON.

Invalid attributes do not automatically invalidate an otherwise valid event. This allows the parser to preserve potentially relevant information instead of silently discarding it.

## Current Input Format

The current parser supports a custom structured format:

```text
2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip=192.168.1.10
```

The expected structure is:

```text
TIMESTAMP LEVEL EVENT key=value ...
```

The first four fields contain the date, time, log level, and event name. Additional attributes are extracted dynamically from `key=value` pairs.

Different event types may contain different attributes. The parser does not assume that every event includes a `user` or `ip` field.

### Header validation

The parser requires:

- A timestamp in `YYYY-MM-DD HH:MM:SS` format.
- A valid calendar date and time.
- A recognized log level.
- A non-empty event name.

Entries that fail these requirements are rejected.

### Attribute validation and preservation

The parser classifies additional fields into four categories:

| Field | Responsibility |
|---|---|
| `attributes` | Contains unique attributes that passed validation. |
| `invalid_fields` | Contains identifiable attributes whose values failed validation. |
| `duplicate_fields` | Contains attributes with repeated occurrences. |
| `malformed_fields` | Contains tokens with an empty attribute key. |

Tokens without an assignment separator are also preserved and classified through the attribute collection process.

When an attribute is duplicated, all its occurrences are preserved in `duplicate_fields`. No occurrence is arbitrarily selected as the trusted value.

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
  },
  "invalid_fields": {},
  "duplicate_fields": {},
  "malformed_fields": []
}
```

All parsed events follow the same external structure, even when their attributes differ.

## Requirements

- Python 3
- No third-party runtime dependencies

## Getting Started

Run the parser from the project root:

```bash
python src/authlog/parser.py
```

The parser reads `samples/auth.log` and writes formatted JSON to standard output.

### Running tests

Run the automated test suite from the project root:

```bash
python -m unittest discover -s tests -v
```

## Project Structure

```text
.
├── docs/
│   ├── DIR_STRUCTURE.md
│   └── PROJECT_STATE.md
├── samples/
│   └── auth.log
├── src/
│   └── authlog/
│       ├── __init__.py
│       └── parser.py
├── tests/
│   └── test_parser.py
├── LICENSE.md
└── README.md
```

## Current Limitations

- The input file is currently fixed to `samples/auth.log`.
- The parser supports only the current synthetic log format.
- Native Linux `auth.log` entries are not supported yet.
- The parser uses whitespace-based tokenization and does not support arbitrary spaces inside attribute values.
- There is no configurable CLI.
- There is no detection engine or incident analysis functionality yet.
- There is no REST API or web dashboard.

## Roadmap

Development is planned in incremental releases:

| Release | Objective |
|---|---|
| v0.1 | Reliable Parser for the synthetic dataset |
| v0.2 | Linux Authentication Parser: native SSH and sudo log support |
| v0.3 | Deterministic Detection Engine |
| v0.4 | Local Application: SQLite and CLI |
| v0.5 | Backend API: FastAPI |
| v0.6 | AI Analyst Integration |
| v0.7 | Web Dashboard |
| v0.9 | Production Readiness |
| v1.0 | Stable Release |

The initial priority is to establish a reliable parsing foundation before expanding log source support or introducing additional application components.

The long-term objective is to normalize events from supported sources into a consistent representation that can be consumed by deterministic detection rules.

AI integration will serve as an analytical assistant for incident triage and investigation. It will not replace deterministic detection or independently establish security findings.

## License

This project is licensed under the Apache License 2.0. See [LICENSE.md](LICENSE.md) for the full license text.