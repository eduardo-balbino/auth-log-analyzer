import json
from pathlib import Path

log_path = Path(__file__).resolve().parents[2] / "samples" / "auth.log"
events = []

with log_path.open("r", encoding="utf-8") as f:
    content = f.read()

division_log = content.splitlines()

for item in division_log:
    filter_log = item.split()

    if len(filter_log) < 5:
        continue
 
    attribute = {}
    
    for pair in filter_log[4:]:
        key, _, value = pair.partition("=")
        attribute[key] = value

    event = {
        "timestamp": filter_log[0] + " " + filter_log[1],
        "level": filter_log[2],
        "event": filter_log[3],
        "attributes": attribute,
    } 

    events.append(event)

print(json.dumps(events, indent=2, ensure_ascii=False))