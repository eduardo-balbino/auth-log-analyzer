import json
import ipaddress
import re
from datetime import datetime
from pathlib import Path


VALID_LEVELS = {"INFO", "WARN", "WARNING", "ERROR", "DEBUG"}


def is_valid_header(filtered_line):
    """Validate the event timestamp and log level."""

    if len(filtered_line) < 4:
        return False

    timestamp = filtered_line[0] + " " + filtered_line[1]

    # Check the exact timestamp format.
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", timestamp):
        return False

    try:
        datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return False

    # Reject unknown log levels.
    if filtered_line[2] not in VALID_LEVELS:
        return False

    return bool(filtered_line[3])


def is_valid_attribute(key, value):
    """Check whether an attribute contains a valid value."""

    if not key or not value:
        return False

    if key == "ip":
        try:
            ipaddress.ip_address(value)
        except ValueError:
            return False

    elif key == "port":
        if not value.isdigit():
            return False

        port = int(value)

        if not 1 <= port <= 65535:
            return False
        
    return True


def parse_log(line):

    filtered_line = line.split()

    # Reject events with an invalid header.
    if not is_valid_header(filtered_line):
        return None

    occurrences = {}
    invalid_fields = {}
    duplicate_fields = {}
    malformed_fields = []

    for pair in filtered_line[4:]:
        key, separator, value = pair.partition("=")

        # Preserve tokens without an assignment separator.
        if separator != "=":
            occurrences.setdefault(pair, []).append(None)
            continue

        # Preserve tokens with an empty key.
        if not key:
            malformed_fields.append(pair)
            continue

        # Collect every occurrence before validating the attribute.
        occurrences.setdefault(key, []).append(value)

    attributes = {}

    # Classify attributes after collecting all occurrences.
    for key, values in occurrences.items():

        # Repeated attributes are considered ambiguous.
        if len(values) > 1:
            duplicate_fields[key] = values
            continue

        value = values[0]

        if is_valid_attribute(key, value):
            attributes[key] = value
        else:
            invalid_fields[key] = value

    event = {
        "timestamp": filtered_line[0] + " " + filtered_line[1],
        "level": filtered_line[2],
        "event": filtered_line[3],
        "attributes": attributes,
        "invalid_fields": invalid_fields,
        "duplicate_fields": duplicate_fields,
        "malformed_fields": malformed_fields,
    }

    return event


def parse_file(log_path):
    """Read a log file and parse each line into structured events."""

    events = []

    with log_path.open("r", encoding="utf-8") as file:
        for line in file:
            event = parse_log(line)

            if event is not None:
                events.append(event)

    return events


def main():
    # Resolve the sample log file relative to the project structure.
    log_path = Path(__file__).resolve().parents[2] / "samples" / "auth.log"

    events = parse_file(log_path)

    # Display parsed events as formatted JSON.
    print(json.dumps(events, indent=2, ensure_ascii=False))


# Run the application only when this file is executed directly.
if __name__ == "__main__":
    main()
