import json
from pathlib import Path

log_path = Path(__file__).resolve().parents[2] / "samples" / "auth.log"
events = []

with log_path.open("r", encoding="utf-8") as f:
    content = f.read()

division_log = content.splitlines()

def parse_log(line):
    filtered_line = line.split()

    attribute = {}

    for pair in filtered_line[4:]:
        key, _, value = pair.partition("=")
        attribute[key] = value

    struct = {
        "timestamp": filtered_line[0] + " " + filtered_line[1],
        "level": filtered_line[2],
        "event": filtered_line[3],
        "attributes": attribute,
    }

    return struct

for item in division_log:
    event = parse_log(item)
    events.append(event)

print(json.dumps(events, indent=2, ensure_ascii=False))