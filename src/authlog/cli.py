"""Command-line interface for Auth Log Analyzer."""

import argparse
import sys
from importlib.metadata import version
from pathlib import Path

from authlog.analyzer import analyze_file
from authlog.exporter import export_csv, export_json


def main(argv=None):
    """Analyze a log file and write the requested report."""
    parser = argparse.ArgumentParser(description="Analyze authentication logs.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {version('auth-log-analyzer')}")
    parser.add_argument("input", type=Path, help="input log file")
    parser.add_argument("--format", required=True, choices=("linux", "synthetic"), help="input log format")
    parser.add_argument("--output", type=Path, help="output file (default: stdout)")
    parser.add_argument("--export", choices=("json", "csv"), default="json", help="output format (default: json)")
    args = parser.parse_args(argv)
    exporter = export_json if args.export == "json" else export_csv
    try:
        if args.output is not None and args.input.resolve() == args.output.resolve():
            parser.error("input and output must be different files")
        analysis = analyze_file(args.input, args.format)
        if args.output is None:
            exporter(analysis, sys.stdout)
        else:
            with args.output.open("w", encoding="utf-8", newline="") as stream:
                exporter(analysis, stream)
    except (OSError, UnicodeError) as error:
        print(f"authlog: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
