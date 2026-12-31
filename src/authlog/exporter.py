"""Serialize authentication log analysis results."""

import csv
import json


def export_json(analysis, stream):
    """Write the complete analysis to a text stream."""
    json.dump(analysis, stream, indent=2, ensure_ascii=False)
    stream.write("\n")


def export_csv(analysis, stream):
    """Write accepted events with a stable union of their top-level fields."""
    events = analysis["events"]
    fields = list(dict.fromkeys(key for event in events for key in event))
    if not fields:
        fields = ["timestamp", "event", "attributes"]
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    for event in events:
        writer.writerow({
            key: json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else value
            for key, value in event.items()
        })
