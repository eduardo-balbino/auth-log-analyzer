# Auth Log Analyzer

A lightweight Python CLI for parsing synthetic security logs and a subset of traditional Linux authentication logs.

> **Package version:** 0.2.0 · **Status:** Merged into `main`; GitHub Release publication pending verification

## Requirements

- Python 3.10 or newer
- No third-party runtime dependencies

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
# For end users with a cloned repository, omit -e: python -m pip install .
python -m pip install -e .
authlog --help
```

## Usage

Run commands from the repository root after installation.

```bash
authlog samples/linux_auth.log --format linux
authlog samples/linux_auth.log --format linux --output report.json
authlog samples/linux_auth.log --format linux --export csv --output report.csv
authlog samples/auth.log --format synthetic
```

| Argument | Description |
|---|---|
| input | Path to the input log |
| `--format` | Required: `linux` or `synthetic` |
| `--output` | Optional report path; defaults to stdout |
| `--export` | `json` (default) or `csv` |
| `--version` | Show installed version |

The CLI returns 0 on successful execution, 1 for handled I/O or encoding errors, and 2 for invalid arguments.

## Supported inputs

### Traditional Linux syslog

Example (synthetic fixture, not a real host record):

```text
Dec  3 10:15:32 host sshd[42]: Accepted publickey for edu from 192.168.1.2 port 22 ssh2
```

Recognized events include SSH login success, failed login, invalid user, sudo command and sudo authentication failure. Valid headers with unsupported messages become `UNKNOWN`. Traditional timestamps have no year; the original timestamp is preserved without inferring one.

### Synthetic structured format

`samples/auth.log` is a custom dataset, not a native Linux auth.log:

```text
2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip=192.168.1.10
```

The synthetic parser validates headers, IP addresses and ports, and preserves invalid, duplicate and malformed attributes.

## Output

JSON contains the complete analysis: format, summary, accepted events and rejected lines. CSV contains accepted events only; nested dictionaries and lists are encoded as JSON cells. Use JSON to retain rejected lines and summary statistics.

```bash
python -m unittest discover -s tests -v
```

The analyzer tracks total, accepted and rejected lines. Unknown events with valid headers are accepted. A rejected line retains its line number and original text.

## Limitations

- Traditional syslog support is a subset, not universal Linux log compatibility.
- Journald, RFC 5424 and detection rules are not implemented.
- Linux and synthetic events have different source-specific fields.
- Results are accumulated in memory.
- Existing output files are overwritten; choose a distinct output path.
- CSV does not include rejected lines or summary metadata.

## Project structure

```text
src/authlog/       CLI, analyzer, parsers and exporter
tests/             unittest suites
samples/           synthetic example logs
docs/              project documentation
```

## Roadmap

See [Project State](docs/PROJECT_STATE.md) for validation and release status.

Future work includes deterministic detection rules, persistence, API, AI-assisted triage and dashboard integration. AI is intended to assist analysis, not replace deterministic detection.

## License

Apache License 2.0; see [LICENSE.md](LICENSE.md).
