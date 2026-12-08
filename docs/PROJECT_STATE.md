# Auth Log Analyzer — Project State

> **Last updated:** 2026-12-08  
> **Current release:** v0.1 — Reliable Parser  
> **Status:** Parser development in progress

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

The current dataset contains 34 synthetic log entries, including:

| Event category | Examples |
|---|---|
| Authentication | LOGIN_SUCCESS, LOGIN_FAILED |
| File operations | FILE_ACCESS, FILE_DELETE |
| Network | CONNECTION_ALLOWED, CONNECTION_BLOCKED |
| Services | SERVICE_RUNNING, SERVICE_UNAVAILABLE |
| Account operations | LOGOUT, PASSWORD_CHANGE_SUCCESS |
| Permissions | PERMISSION_DENIED |

Different events contain different attributes. The parser must not assume every event has `user` or `ip`.

Examples:

**Authentication**
```text
2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip=192.168.1.10
```

**Network**
```text
2026-12-03 08:25:10 INFO CONNECTION_ALLOWED src=192.168.1.10 dst=192.168.1.1 port=443
```

**File operation**
```text
2026-12-03 08:20:11 INFO FILE_ACCESS user=edu ip=192.168.1.10 file=report.pdf
```

## 3. Current Code Status

### Concepts already practiced

- File reading using `with open()`.
- Reading file contents with `read()`.
- Separating lines using `splitlines()`.
- Separating fields using `split()`.
- Accessing list elements through indexes.
- Creating dictionaries.
- Iterating through lists using `for`.
- Conditional statements using `if`.
- Skipping iterations with `continue`.
- Adding elements to lists with `append()`.
- Iterating through dictionary entries using `items()`.

### Last shared parser implementation

```python
eventos = []

with open("../../samples/auth.log", "r", encoding="utf-8") as f:
    conteudo = f.read()
    divisao_log = conteudo.splitlines()

    for item in divisao_log:
        filtro_log = item.split()

        if len(filtro_log) < 6:
            continue

        evento = {
            "timestamp": filtro_log[0] + " " + filtro_log[1],
            "level": filtro_log[2],
            "event": filtro_log[3],
            "user": filtro_log[4],
            "ip": filtro_log[5]
        }

        eventos.append(evento)

for item in eventos:
    for chave, valor in item.items():
        print(f"{chave}: {valor}")
    print("-" * 20)
```

### Known limitations

- Assumes fixed field positions.
- Assumes every event contains `user` and `ip`.
- Does not extract dynamic attributes correctly.
- The length check does not validate event structure.
- File reading and event parsing are still coupled.
- No automated tests yet.

This implementation is a learning milestone, not a finished parser.

## 4. Immediate Next Task

### Mission 05 — Dynamic Attributes

**Folder:** `src/authlog/`  
**File:** `parser.py`

Learn to extract variable `key=value` fields.

Example input:

```text
user=edu
```

Expected conceptual result:

```python
{
    "user": "edu"
}
```

Another example:

```text
src=192.168.1.10 dst=192.168.1.1 port=443
```

Expected conceptual result:

```python
{
    "src": "192.168.1.10",
    "dst": "192.168.1.1",
    "port": "443"
}
```

### Learning objectives

- Understand `split("=")`.
- Access the resulting list elements.
- Insert dynamically extracted keys and values into dictionaries.
- Distinguish fixed fields from variable attributes.

### Implementation sequence

1. Experiment with a single `key=value` string.
2. Convert the separated parts into a dictionary entry.
3. Repeat for multiple attributes.
4. Apply the concept to one authentication event.
5. Apply it to one network event.
6. Only then integrate it into the complete file-processing loop.

Do not introduce functions, classes or external libraries in this mission.

## 5. Planned Parser Evolution

| Step | Objective | Status |
|---|---|---|
| 1 | Read log files | Learned |
| 2 | Separate lines and fields | Learned |
| 3 | Build a list of dictionaries | First implementation |
| 4 | Extract dynamic attributes | Next |
| 5 | Separate parsing from file reading | Planned |
| 6 | Introduce basic functions | Planned |
| 7 | Handle malformed entries | Planned |
| 8 | Establish consistent event representation | Planned |
| 9 | Add automated tests | Planned |

The sequence can change if a different order better supports learning or produces a more reliable implementation.

## 6. Learning Profile and Development Methodology

**IMPORTANT: Preserve this section when continuing the project in another conversation.**

The learner is currently at an early stage of Python development. Python knowledge is limited, and even fundamental concepts such as reading files required initial explanation and experimentation.

The learner has some familiarity with JavaScript and programming fundamentals, but Python-specific knowledge must never be assumed without verification.

### Teaching principles

1. The learner implements independently before receiving complete solutions.
2. Explain new concepts before requiring their use.
3. Prefer small, incremental exercises.
4. Review actual code rather than replacing it unnecessarily.
5. Explain why an implementation works or fails.
6. Encourage experimentation and debugging.
7. Avoid introducing multiple unfamiliar concepts simultaneously.
8. Do not provide complete implementations unless explicitly requested or pedagogically necessary.
9. Ask conceptual questions when they genuinely help develop engineering reasoning.
10. Adjust difficulty according to demonstrated understanding.

### Important project constraint

**Do not increase implementation complexity merely to satisfy the long-term roadmap.**

The learner is still developing fundamental Python skills. Professional quality remains the objective, but professional quality does not require premature abstraction, advanced architecture or unnecessary dependencies.

Introduce concepts only when the current implementation justifies them.

For example:

- Do not introduce classes before the learner understands why a structured event model needs one.
- Do not introduce Pydantic before understanding basic data structures and validation.
- Do not introduce external parsing libraries to avoid teaching string manipulation.
- Do not introduce complex exception handling before understanding basic errors.
- Do not implement the entire architecture before the parser works reliably.

The learner wants to understand and defend every meaningful technical decision.

## 7. Git and Version Control

Git should be used throughout development, not only after features are completed.

Recommended commit convention:

- `feat:` New functionality.
- `fix:` Bug fixes.
- `refactor:` Internal restructuring.
- `test:` Automated tests.
- `docs:` Documentation.

Examples:

```text
feat: implement dynamic log attributes
fix: handle incomplete log entries
refactor: separate file reading from parsing
test: add parser unit tests
docs: document parser behavior
```

The initial commit was recommended, but its actual completion and remote GitHub synchronization have not been confirmed. Verify repository status before assuming either is complete.

## 8. Long-Term Roadmap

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

Preparation for AI integration should happen when the underlying architecture justifies it, not by introducing unnecessary abstractions into the current parser.

## 9. Instructions for the Next Conversation

When this document is provided in a new conversation:

1. Read this document first.
2. Ask for the current `parser.py` if the latest version is not available.
3. Preserve the learner's current Python level.
4. Resume at Mission 05 — Dynamic Attributes.
5. Do not restart previously completed exercises unnecessarily.
6. Do not assume the repository or Git state has changed without confirmation.
7. Continue working incrementally toward v0.1.
8. Review the actual dataset before making assumptions about supported event formats.

**Immediate next action:** Help the learner understand and implement extraction of `key=value` attributes from a single log entry.

## 10. Definition of Success

The project will be considered successful not merely when it runs, but when:

- The parser handles every event type in the current dataset.
- Attributes are extracted independently of their position.
- Invalid entries are handled predictably.
- Event representations are consistent.
- Automated tests verify expected behavior.
- The learner understands the implementation and can explain its decisions.

**Guiding principle: Build a professional project while developing the knowledge required to create it independently.**
