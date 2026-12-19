# Auth Log Analyzer — Project State

> **Last updated:** 2026-12-19  
> **Current release:** v0.1 — Reliable Parser  
> **Status:** Parser development in progress  
> **Current Work:** Input Validation

## 1. Project Overview

Auth Log Analyzer is a security event analysis platform designed to process authentication and security logs, identify relevant patterns and eventually assist incident investigations through deterministic detection rules and AI-assisted analysis.

### Long-term objectives

- Demonstrate software engineering and backend development skills.
- Build practical experience with Python.
- Develop a security-oriented project aligned with Blue Team and Detection Engineering.
- Integrate AI as an analytical assistant, not as the primary detection mechanism.
- Produce a professional, documented and reproducible GitHub portfolio project.

### Architectural direction

- Modular monolith.
- Python backend.
- CLI and REST API.
- Web dashboard.
- SQLite initially, PostgreSQL later.
- AI-assisted incident triage.

These are long-term decisions. They must not dictate premature implementation.

## 2. Current Development Stage

### v0.1 — Reliable Parser

**Current priority: Build a reliable log parser.**

The parser must eventually:

1. Read log files.
2. Identify timestamps, log levels and event types.
3. Extract dynamic `key=value` attributes.
4. Support different event structures.
5. Handle malformed or incomplete lines.
6. Produce consistent event representations.
7. Be covered by automated tests.

### Current dataset

File: `samples/auth.log`

The dataset contains 34 synthetic log entries.

Event categories:

- Authentication: LOGIN_SUCCESS, LOGIN_FAILED.
- File operations: FILE_ACCESS, FILE_DELETE.
- Network: CONNECTION_ALLOWED, CONNECTION_BLOCKED.
- Services: SERVICE_RUNNING, SERVICE_UNAVAILABLE.
- Account operations: LOGOUT, PASSWORD_CHANGE_SUCCESS.
- Permissions: PERMISSION_DENIED.

Different events contain different attributes. The parser must not assume every event has `user` or `ip`.

## 3. Current Code Status

### Concepts already practiced

- File reading using `Path.open()`.
- Reading file contents with `read()`.
- Separating lines using `splitlines()`.
- Separating fields using `split()`.
- Accessing list elements through indexes and slicing.
- Creating and modifying dictionaries.
- Iterating through lists using `for`.
- Conditional statements using `if`.
- Skipping iterations with `continue`.
- Adding elements to lists with `append()`.
- Iterating through dictionary entries using `items()`.
- Extracting dynamic attributes using `partition("=")`.
- Creating functions using `def`.
- Passing parameters.
- Returning values using `return`.
- Separating file reading from line interpretation.

### Current parser structure

File: `src/authlog/parser.py`

The last shared implementation follows this structure:

1. Imports JSON and Path.
2. Locates and reads `samples/auth.log`.
3. Separates the file into individual lines.
4. Defines `parse_log(line)`.
5. Extracts the fixed header fields.
6. Extracts dynamic attributes.
7. Builds and returns an event dictionary.
8. Calls the function for each line.
9. Stores the returned events in a list.
10. Displays the results using `json.dumps()`.

### Current event representation

```python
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

### Known limitations

- Assumes the first four fields always follow the expected structure.
- Does not validate whether a line contains enough fields.
- Does not validate malformed `key=value` attributes.
- Does not explicitly define how invalid lines should be handled.
- Does not have automated tests.
- Does not yet use a formal event model.

The parser is functional in its intended basic structure, but reliability is not yet established.

## 4. Completed Missions

### Mission 05 — Dynamic Attributes

**Status: Completed**

Learned and implemented:

- Dynamic attribute extraction.
- `partition("=")`.
- Dictionary keys generated from variables.
- Separation between fixed fields and variable attributes.
- Integration with the complete log-processing loop.

### Mission 06 — Parsing Functions

**Status: Completed**

Learned and implemented:

- Function declaration with `def`.
- Parameters.
- `return`.
- Reusable parsing logic.
- Separation between file reading and line interpretation.

The `parse_log(line)` function can receive an individual string without needing to know its original source.

## 5. Current Mission

### Mission 07 — Input Validation

**Folder:** `src/authlog/`  
**File:** `parser.py`

**Objective:** Make the parser handle malformed or incomplete entries predictably.

Learning objectives:

- Understand the minimum structure required by a log entry.
- Validate the number of fields before accessing list indexes.
- Distinguish valid events from malformed entries.
- Understand how `return` can communicate that an entry is invalid.
- Prevent invalid entries from being added to the events list.
- Introduce basic validation of `key=value` attributes.

Implementation sequence:

1. Identify the minimum required header fields.
2. Validate the structure before accessing indexes.
3. Define how `parse_log()` communicates invalid input.
4. Adapt the main processing loop to handle invalid results.
5. Validate individual dynamic attributes.
6. Test valid and invalid examples.

Do not introduce advanced exception handling, external libraries or classes during this mission.

## 6. Planned Parser Evolution

| Step | Objective | Status |
|---|---|---|
| 1 | Read log files | Learned |
| 2 | Separate lines and fields | Learned |
| 3 | Build a list of dictionaries | Implemented |
| 4 | Extract dynamic attributes | Completed |
| 5 | Separate parsing from file reading | Completed |
| 6 | Introduce basic functions | Completed |
| 7 | Handle malformed entries | In progress |
| 8 | Establish consistent event representation | Planned |
| 9 | Add automated tests | Planned |

## 7. Learning Profile and Development Methodology

The learner is at an early stage of Python development. Knowledge of Python must not be assumed beyond concepts already demonstrated.

The learner has some familiarity with programming logic and other languages, but Python-specific concepts must be explained before requiring their use.

### Teaching principles

1. The learner implements independently before receiving a complete solution.
2. Explain new concepts in the context of the actual project code.
3. Prefer small, incremental modifications to the existing implementation.
4. Review actual code rather than replacing it unnecessarily.
5. Explain why an implementation works or fails.
6. Encourage experimentation and debugging.
7. Avoid introducing multiple unfamiliar concepts simultaneously.
8. Do not provide complete implementations unless explicitly requested or pedagogically necessary.
9. Ask conceptual questions when they genuinely help develop engineering reasoning.
10. Adjust difficulty according to demonstrated understanding.

### Important teaching preference

Exercises should be integrated into the actual `auth.log` extraction and parser implementation whenever possible.

Avoid disconnected exercises that demonstrate concepts without showing where they belong in the project.

The preferred teaching approach is:

- Identify a real problem in the current code.
- Explain the relevant Python concept.
- Show where that concept applies.
- Ask the learner to implement the modification.
- Review and debug the actual implementation.

### Important project constraint

Do not increase implementation complexity merely to satisfy the long-term roadmap.

Professional quality does not require premature abstraction or unnecessary dependencies.

The learner wants to understand and defend every meaningful technical decision.

## 8. Git and Version Control

Git should be used throughout development.

Recommended commit convention:

- `feat:` New functionality.
- `fix:` Bug fixes.
- `refactor:` Internal restructuring.
- `test:` Automated tests.
- `docs:` Documentation.

Suggested commits for completed work:

```text
feat: implement dynamic log attributes
refactor: separate log parsing into function
```

The actual commit and remote synchronization status must be confirmed before assuming they are complete.

## 9. Long-Term Roadmap

| Release | Objective |
|---|---|
| v0.1 | Reliable Parser |
| v0.2 | Detection Engine |
| v0.3 | Local Application: SQLite and CLI |
| v0.4 | Backend API: FastAPI |
| v0.5 | AI Analyst Integration |
| v0.6 | Web Dashboard |
| v0.9 | Production Readiness |
| v1.0 | Stable Release |

### AI integration principles

The AI Analyst will eventually support incident summaries, event interpretation, investigation suggestions and incident report generation.

The detection engine must remain deterministic.

AI must not independently confirm attacks, invent evidence, change detection severity or execute system operations.

## 10. Definition of Success

The v0.1 release will be considered successful when:

- The parser handles every event type in the current dataset.
- Attributes are extracted independently of their position.
- Invalid entries are handled predictably.
- Event representations are consistent.
- Automated tests verify expected behavior.
- The learner understands the implementation and can explain its decisions.

**Guiding principle: Build a professional project while developing the knowledge required to create it independently.**