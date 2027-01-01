"""Analyze log streams using the selected parser and detection rules."""

from pathlib import Path

from authlog.detection import detect
from authlog.linux_parser import parse_linux_log
from authlog.parser import parse_log


PARSERS = {"linux": parse_linux_log, "synthetic": parse_log}


def analyze_lines(lines, log_format):
    """Parse each input line, preserve rejects, and detect supported patterns."""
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

    alerts = detect(events) if log_format == "linux" else []
    return {
        "format": log_format,
        "summary": {
            "total": total,
            "accepted": len(events),
            "rejected": len(rejected_lines),
            "alerts": len(alerts),
        },
        "events": events,
        "alerts": alerts,
        "rejected_lines": rejected_lines,
    }


def analyze_file(path, log_format):
    """Read a UTF-8 log file and return its analysis."""
    with Path(path).open(encoding="utf-8") as file:
        return analyze_lines(file, log_format)
