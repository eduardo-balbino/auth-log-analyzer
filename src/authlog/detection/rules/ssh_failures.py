"""Detect repeated failed SSH authentications from one source IP."""

from collections import defaultdict, deque
from datetime import datetime

from authlog.detection.models import Alert

RULE_ID = "DET-001"
RULE_NAME = "Repeated SSH Authentication Failures"
SEVERITY = "MEDIUM"
THRESHOLD = 5
WINDOW_SECONDS = 300


def _timeline(events):
    """Yield (event index, event, comparable datetime) for chronological syslog data.

    Traditional syslog timestamps omit the year. A year is inferred only at a
    December-to-January transition; other backwards jumps are treated as
    out-of-order input and skipped rather than assigned a guessed date.
    """
    year = 2000
    previous = None
    for index, event in enumerate(events, start=1):
        raw = event.get("timestamp")
        if not isinstance(raw, str):
            continue
        try:
            current = datetime.strptime(f"{year} {raw}", "%Y %b %d %H:%M:%S")
        except ValueError:
            continue
        if previous is not None and current < previous:
            if previous.month == 12 and current.month == 1:
                year += 1
                current = datetime.strptime(f"{year} {raw}", "%Y %b %d %H:%M:%S")
            else:
                continue
        previous = current
        yield index, event, current


def detect_repeated_ssh_failures(events):
    """Return one alert per threshold-crossing burst for each valid source IP."""
    windows = defaultdict(deque)
    active = set()
    alerts = []

    for index, event, timestamp in _timeline(events):
        if event.get("event") != "SSH_LOGIN_FAILED":
            continue
        attributes = event.get("attributes") or {}
        source_ip = attributes.get("ip")
        if not isinstance(source_ip, str):
            continue
        window = windows[source_ip]
        while window and (timestamp - window[0][1]).total_seconds() > WINDOW_SECONDS:
            window.popleft()
        if len(window) < THRESHOLD:
            active.discard(source_ip)
        window.append((index, timestamp, event["timestamp"]))
        if len(window) >= THRESHOLD and source_ip not in active:
            active.add(source_ip)
            alerts.append(Alert(
                rule_id=RULE_ID,
                name=RULE_NAME,
                severity=SEVERITY,
                source_ip=source_ip,
                count=len(window),
                window_seconds=WINDOW_SECONDS,
                first_seen=window[0][2],
                last_seen=window[-1][2],
                event_indices=tuple(item[0] for item in window),
            ).to_dict())
    return alerts
