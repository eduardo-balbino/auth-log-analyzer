# Auth Log Analyzer — Project State

> **Milestone:** v0.2.0 Linux authentication CLI
> **Status:** Merged into main; tag and GitHub Release publication not verified
> **Target release:** v0.2.0

## Current implementation

- Python CLI packaged with setuptools; package version 0.2.0.
- Separate synthetic and traditional Linux syslog parsers.
- SSH success, failure and invalid-user events; sudo commands and authentication failures.
- Analyzer selects the input format and records accepted and rejected lines.
- JSON exports the complete analysis; CSV exports accepted events.
- CLI supports input path, explicit format, output path, JSON/CSV and version.

## Validation recorded during development

The maintainer reported all suites passing after each implementation stage: 24 tests after Linux parser, 28 after analyzer, 32 after exporter and successful CLI integration checks. Maintainer subsequently confirmed final version and tests passed. Exact test count and CI results not independently verified. These results are maintainer-reported, not CI results.

## Release checklist

- [x] Automated tests rerun; maintainer reports all passed.
- [ ] Clean virtual environment independently verified.
- [x] Maintainer confirmed requested local validation.
- [x] Documentation and limitations reviewed.
- [ ] Review git diff and remove generated artifacts.
- [x] Package metadata is 0.2.0; maintainer confirmed version validation.
- [x] Merge reported complete; changes visible on main.
- [ ] Verify tag v0.2.0 points to intended release commit.
- [ ] Verify GitHub Release publication and release notes.

## Known limitations

Traditional syslog support is partial; no journald, RFC 5424, detection engine or API. Syslog timestamps do not supply a year. Results are accumulated in memory. CSV omits summary and rejected lines. Existing output files can be overwritten.

## Next milestone

Deterministic detection rules (v0.3), after v0.2 release checks are complete.
