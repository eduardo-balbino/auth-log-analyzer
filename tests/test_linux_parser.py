import unittest

from authlog.linux_parser import parse_linux_log


class LinuxParserTests(unittest.TestCase):
    def test_ssh_success(self):
        event = parse_linux_log("Dec  3 10:15:32 host sshd[42]: Accepted publickey for edu from 192.168.1.2 port 22 ssh2")
        self.assertEqual(event["event"], "SSH_LOGIN_SUCCESS")
        self.assertEqual(event["attributes"]["ip"], "192.168.1.2")
        self.assertEqual(event["pid"], 42)

    def test_failed_and_invalid_user(self):
        for prefix, expected in [("Failed password for edu", "SSH_LOGIN_FAILED"), ("Failed password for invalid user guest", "SSH_LOGIN_INVALID_USER")]:
            event = parse_linux_log(f"Dec  3 10:15:32 host sshd[42]: {prefix} from ::1 port 22 ssh2")
            self.assertEqual(event["event"], expected)

    def test_invalid_fields_preserved(self):
        event = parse_linux_log("Dec  3 10:15:32 host sshd[42]: Failed password for edu from bad-ip port 99999 ssh2")
        self.assertEqual(event["invalid_fields"], {"ip": "bad-ip", "port": "99999"})

    def test_sudo(self):
        event = parse_linux_log("Dec  3 10:15:32 host sudo[12]: edu : TTY=pts/0 ; PWD=/home/edu ; USER=root ; COMMAND=/usr/bin/id")
        self.assertEqual(event["event"], "SUDO_COMMAND")
        self.assertEqual(event["attributes"]["command"], "/usr/bin/id")

    def test_sudo_failure(self):
        event = parse_linux_log("Dec  3 10:15:32 host sudo[12]: edu : 3 incorrect password attempts ; authentication failure")
        self.assertEqual(event["event"], "SUDO_AUTH_FAILED")

    def test_unknown_and_invalid(self):
        self.assertEqual(parse_linux_log("Dec  3 10:15:32 host sshd[1]: Connection closed")["event"], "UNKNOWN")
        self.assertIsNone(parse_linux_log("not a syslog entry"))
        self.assertIsNone(parse_linux_log("Dec  3 25:15:32 host sshd[1]: message"))
        self.assertEqual(parse_linux_log("Dec  3 10:15:32 host sshd: message")["timestamp"], "Dec  3 10:15:32")


if __name__ == "__main__":
    unittest.main()
