# Auth Log Analyzer — Project State

> **Milestone:** v0.2.0 Linux authentication CLI
> **Status:** Release candidate preparation; final checks pending
> **Target release:** v0.2.0

## Current implementation

- Python CLI packaged with setuptools; development version 0.2.0.dev0.
- Separate synthetic and traditional Linux syslog parsers.
- SSH success, failure and invalid-user events; sudo commands and authentication failures.
- Analyzer selects the input format and records accepted and rejected lines.
- JSON exports the complete analysis; CSV exports accepted events.
- CLI supports input path, explicit format, output path, JSON/CSV and version.

## Validation recorded during development

The maintainer reported all suites passing after each implementation stage: 24 tests after Linux parser, 28 after analyzer, 32 after exporter and successful CLI integration checks. Re-run the complete suite and manual commands against the final commit before release. These results are maintainer-reported, not CI results.

## Release checklist

- [ ] Re-run automated tests on the final commit.
- [ ] Install in a clean virtual environment.
- [ ] Verify help, version, both input formats, JSON and CSV.
- [ ] Review documentation and supported-format limitations.
- [ ] Review git diff and remove generated artifacts.
- [ ] Set package version to 0.2.0 and verify installed version.
- [ ] Merge approved changes and create release tag.

## Known limitations

Traditional syslog support is partial; no journald, RFC 5424, detection engine or API. Syslog timestamps do not supply a year. Results are accumulated in memory. CSV omits summary and rejected lines. Existing output files can be overwritten.

## Next milestone

Deterministic detection rules (v0.3), after v0.2 release checks are complete.
