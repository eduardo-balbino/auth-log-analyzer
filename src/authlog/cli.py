"""Command-line interface for Auth Log Analyzer."""

import argparse
from importlib.metadata import version


def main() -> int:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Analyze Linux authentication logs.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {version('auth-log-analyzer')}")
    parser.parse_args()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
