"""Parse a conservative subset of traditional Linux authentication logs."""

import ipaddress
import re
from datetime import datetime

HEADER = re.compile(r"^(?P<timestamp>[A-Z][a-z]{2}\s+\d{1,2} \d{2}:\d{2}:\d{2}) (?P<host>\S+) (?P<process>[\w.-]+)(?:\[(?P<pid>\d+)\])?: (?P<message>.+)$")
SSH = re.compile(r"^(Accepted|Failed) (\S+) for (invalid user )?(\S+) from (\S+) port (\d+)(?: (\S+))?$")
SUDO = re.compile(r"^\s*(\S+) : (.+)$")


def parse_linux_log(line):
    """Return a normalized event, or None for an invalid syslog header."""
    match = HEADER.fullmatch(line.rstrip("\r\n"))
    if not match:
        return None
    parts = match.groupdict()
    try:
        datetime.strptime(parts["timestamp"], "%b %d %H:%M:%S")
    except ValueError:
        return None
    event = {
        "timestamp": parts["timestamp"], "hostname": parts["host"],
        "process": parts["process"], "pid": int(parts["pid"]) if parts["pid"] else None,
        "event": "UNKNOWN", "attributes": {}, "invalid_fields": {},
        "message": parts["message"],
    }
    attrs = event["attributes"]
    if parts["process"] == "sshd":
        ssh = SSH.fullmatch(parts["message"])
        if ssh:
            result, method, invalid_user, user, ip, port, transport = ssh.groups()
            event["event"] = "SSH_LOGIN_SUCCESS" if result == "Accepted" else (
                "SSH_LOGIN_INVALID_USER" if invalid_user else "SSH_LOGIN_FAILED")
            attrs.update(user=user, method=method)
            if transport:
                attrs["transport"] = transport
            try:
                ipaddress.ip_address(ip)
                attrs["ip"] = ip
            except ValueError:
                event["invalid_fields"]["ip"] = ip
            if 1 <= int(port) <= 65535:
                attrs["port"] = int(port)
            else:
                event["invalid_fields"]["port"] = port
    elif parts["process"] == "sudo":
        sudo = SUDO.fullmatch(parts["message"])
        if sudo:
            user, details = sudo.groups()
            if "authentication failure" in details.lower():
                event["event"] = "SUDO_AUTH_FAILED"
                attrs["user"] = user
            elif "COMMAND=" in details:
                fields = {}
                for field in details.split(" ; "):
                    key, sep, value = field.strip().partition("=")
                    if sep and key in {"TTY", "PWD", "USER", "COMMAND"} and key not in fields:
                        fields[key] = value
                if "COMMAND" in fields:
                    event["event"] = "SUDO_COMMAND"
                    attrs.update(user=user, command=fields["COMMAND"])
                    for key in ("TTY", "PWD", "USER"):
                        if key in fields:
                            attrs[key.lower()] = fields[key]
    return event
