# Auth Log Analyzer — Project State

> **Last updated:** 2026-12-20  
> **Target release:** v0.1 — Reliable Parser  
> **Status:** Final validation and release preparation  
> **Current milestone:** Reliable synthetic log parser

## 1. Project Overview

Auth Log Analyzer is a security event analysis project initially focused on authentication and security events from Linux systems.

Its long-term purpose is to process system logs, identify relevant patterns, and assist incident investigations through deterministic detection rules and AI-assisted analysis.

### Initial real-world scope

The first real-world log source will be Linux authentication logs, particularly:

- SSH authentication attempts.
- Successful and failed logins.
- User sessions.
- Account authentication.
- `sudo` usage and privilege-related events.

The project will prioritize authentication events before expanding to other system log formats.

### Current dataset vs. real-world target

The current file `samples/auth.log` contains 34 synthetic log entries.

Despite its filename, the dataset does not reproduce the native Linux `auth.log` format. It uses a custom structured format:

```text
2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip=192.168.1.10
```

The dataset includes authentication, file operations, network events, services, account operations, and permissions.

It is a controlled learning environment for the initial parser. It must not be treated as evidence that native Linux authentication logs are already supported.

A future parser will target actual Linux authentication entries, including syslog-style timestamps, hostnames, process names, PIDs, and event descriptions.

## 2. Architectural Direction

Long-term architectural direction:

- Modular monolith.
- Python backend.
- CLI and REST API.
- Web dashboard.
- SQLite initially, PostgreSQL later.
- Deterministic detection engine.
- AI-assisted incident triage.
- Common event representation for supported log sources.

These are long-term decisions. They must not cause premature abstractions or unnecessary implementation complexity.

The detection engine must remain deterministic. AI will assist analysis and investigation but will not independently establish security findings or replace detection rules.

## 3. Current Development Stage

### v0.1 — Reliable Parser

**Objective:** Build a reliable parser for the existing synthetic dataset.

The v0.1 scope includes:

1. Read the sample log file.
2. Identify timestamps, log levels, and event types.
3. Extract dynamic `key=value` attributes.
4. Support different event structures.
5. Handle malformed and incomplete entries predictably.
6. Preserve invalid and ambiguous attribute information.
7. Produce consistent event representations.
8. Verify behavior through automated tests.
9. Document the supported format and limitations.

### Dataset

File: `samples/auth.log`

Total entries: 34.

Event categories include:

- Authentication: `LOGIN_SUCCESS`, `LOGIN_FAILED`.
- File operations: `FILE_ACCESS`, `FILE_DELETE`.
- Network: `CONNECTION_ALLOWED`, `CONNECTION_BLOCKED`.
- Services: `SERVICE_RUNNING`, `SERVICE_UNAVAILABLE`.
- Account operations: `LOGOUT`, `PASSWORD_CHANGE_SUCCESS`.
- Permissions: `PERMISSION_DENIED`.

Different event types contain different attributes. The parser must not assume that every event has `user` or `ip`.

## 4. Current Implementation

### Main file

`src/authlog/parser.py`

### Implemented functions

- `is_valid_header(filtered_line)`
- `is_valid_attribute(key, value)`
- `parse_log(line)`
- `main()`

### Header validation

The parser validates:

- Minimum header length.
- Timestamp structure: `YYYY-MM-DD HH:MM:SS`.
- Calendar and time validity through `datetime.strptime()`.
- Log level membership in `VALID_LEVELS`.
- Non-empty event name.

Current accepted levels:

- `INFO`
- `WARN`
- `WARNING`
- `ERROR`
- `DEBUG`

An entry with an invalid header returns `None` and is not added to the parsed event collection.

### Attribute validation

The parser currently applies these rules