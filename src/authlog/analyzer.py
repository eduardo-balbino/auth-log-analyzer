"""Analyze log streams using the selected parser."""

from pathlib import Path

from authlog.linux_parser import parse_linux_log
from authlog.parser import parse_log


PARSERS = {"linux": parse_linux_log, "synthetic": parse_log}


def analyze_lines(lines, log_format):
    """Parse each input line and preserve rejected line numbers and text."""
    parser = PARSERS[log_format]
    events = []
    rejected_lines = []
    total = 0

    for number, line in enumerate(lines, start=1):
        total += 1
        event = parser(line)
        if event is None:
            rejected_lines.append({
                "line_number": number,
                "content": line.rstrip("\r\n"),
            })
        else:
            events.append(event)

    return {
        "format": log_format,
        "summary": {
            "total": total,
            "accepted": len(events),
            "rejected": len(rejected_lines),
        },
        "events": events,
        "rejected_lines": rejected_lines,
    }


def analyze_file(path, log_format):
    """Read a UTF-8 log file and return its analysis."""
    with Path(path).open(encoding="utf-8") as file:
        return analyze_lines(file, log_format)
