"""Coordinate the registered deterministic detection rules."""

from authlog.detection.rules.ssh_failures import detect_repeated_ssh_failures


RULES = (detect_repeated_ssh_failures,)


def detect(events):
    """Run all registered rules against parsed events and return alerts."""
    alerts = []
    for rule in RULES:
        alerts.extend(rule(events))
    return alerts
