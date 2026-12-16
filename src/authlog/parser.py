import json
from pathlib import Path

log_path = Path(__file__).resolve().parents[2] / "samples" / "auth.log"
events = []

with log_path.open("r", encoding="utf-8") as f:
    content = f.read()

division_log = content.splitlines()

for item in division_log:
    filter_log = item.split()

    if len(filter_log) < 6:
        continue
    
    attribute = {
        "user": filter_log[4],
        "ip": filter_log[5]
    }
 
    event = {
        "timestamp": filter_log[0] + " " + filter_log[1],
        "level": filter_log[2],
        "event": filter_log[3],
        "attributes": {
            "user": attribute["user"].split("=", 1)[1],
            "ip": attribute["ip"].split("=", 1)[1],
        } 
    } 

    events.append(event)

print(json.dumps(events, indent=2, ensure_ascii=False))