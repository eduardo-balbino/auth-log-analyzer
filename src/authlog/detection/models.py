"""Shared data structures for detection results."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Alert:
    """A finding produced by a detection rule, linked to source events."""

    rule_id: str
    name: str
    severity: str
    source_ip: str
    count: int
    window_seconds: int
    first_seen: str
    last_seen: str
    event_indices: tuple[int, ...]

    def to_dict(self):
        """Return a JSON-serializable representation."""
        result = asdict(self)
        result["event_indices"] = list(self.event_indices)
        return result
