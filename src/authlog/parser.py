import json
from pathlib import Path

# Locate the sample authentication log relative to the project root.
log_path = Path(__file__).resolve().parents[2] / "samples" / "auth.log"
events = []

# Read the log as UTF-8 and split it into individual lines.
with log_path.open("r", encoding="utf-8") as f:
    content = f.read()

division_log = content.splitlines()


def parse_log(line):
    """Parse one log line into a structured event, or return None if incomplete."""
    filtered_line = line.split()

    # A valid event requires at least a timestamp, level, and event name.
    if len(filtered_line) < 4:
        return None

    attribute = {}

    # Parse key=value fields following the event name.
    for pair in filtered_line[4:]:
        key, separator, value = pair.partition("=")
        if separator == "=":
            attribute[key] = value

    return {
        "timestamp": filtered_line[0] + " " + filtered_line[1],
        "level": filtered_line[2],
        "event": filtered_line[3],
        "attributes": attribute,
    }


# Keep only lines that produce valid structured events.
for item in division_log:
    event = parse_log(item)
    if event is not None:
        events.append(event)

# Print the parsed events as readable JSON.
print(json.dumps(events, indent=2, ensure_ascii=False))