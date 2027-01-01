import unittest

from authlog.detection.rules.ssh_failures import detect_repeated_ssh_failures


def failed(timestamp, ip="192.0.2.10", event="SSH_LOGIN_FAILED"):
    return {
        "timestamp": timestamp,
        "event": event,
        "attributes": {"ip": ip},
        "invalid_fields": {},
    }


class SSHFailureDetectionTests(unittest.TestCase):
    def test_four_failures_do_not_alert(self):
        events = [failed(f"Dec  3 10:00:0{i}") for i in range(4)]
        self.assertEqual(detect_repeated_ssh_failures(events), [])

    def test_fifth_failure_triggers_alert(self):
        events = [failed(f"Dec  3 10:00:0{i}") for i in range(5)]
        alerts = detect_repeated_ssh_failures(events)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["rule_id"], "DET-001")
        self.assertEqual(alerts[0]["severity"], "MEDIUM")
        self.assertEqual(alerts[0]["count"], 5)
        self.assertEqual(alerts[0]["event_indices"], [1, 2, 3, 4, 5])

    def test_different_ips_are_not_grouped(self):
        events = [failed(f"Dec  3 10:00:0{i}", ip=f"192.0.2.{i}") for i in range(5)]
        self.assertEqual(detect_repeated_ssh_failures(events), [])

    def test_success_and_invalid_user_are_ignored(self):
        events = [failed(f"Dec  3 10:00:0{i}", event="SSH_LOGIN_SUCCESS") for i in range(5)]
        events += [failed(f"Dec  3 10:00:0{i}", event="SSH_LOGIN_INVALID_USER") for i in range(5)]
        self.assertEqual(detect_repeated_ssh_failures(events), [])

    def test_invalid_ip_is_ignored(self):
        events = [
            {"timestamp": f"Dec  3 10:00:0{i}", "event": "SSH_LOGIN_FAILED",
             "attributes": {}, "invalid_fields": {"ip": "bad-ip"}}
            for i in range(5)
        ]
        self.assertEqual(detect_repeated_ssh_failures(events), [])

    def test_outside_window_does_not_alert(self):
        events = [failed(f"Dec  3 10:00:0{i}") for i in range(4)]
        events.append(failed("Dec  3 10:05:01"))
        self.assertEqual(detect_repeated_ssh_failures(events), [])

    def test_exact_window_boundary_is_included(self):
        events = [failed("Dec  3 10:00:00")]
        events += [failed(f"Dec  3 10:0{i}:00") for i in range(1, 5)]
        events[-1] = failed("Dec  3 10:05:00")
        alerts = detect_repeated_ssh_failures(events)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["count"], 5)

    def test_one_alert_per_continuous_burst(self):
        events = [failed(f"Dec  3 10:00:0{i}") for i in range(7)]
        self.assertEqual(len(detect_repeated_ssh_failures(events)), 1)

    def test_new_alert_after_previous_window_expires(self):
        events = [failed(f"Dec  3 10:00:0{i}") for i in range(5)]
        events += [failed("Dec  3 10:10:00")]
        events += [failed(f"Dec  3 10:10:0{i}") for i in range(1, 5)]
        self.assertEqual(len(detect_repeated_ssh_failures(events)), 2)

    def test_midnight_and_year_rollover(self):
        events = [failed(f"Dec 31 23:5{i}:00") for i in range(5)]
        events += [failed(f"Jan  1 00:0{i}:00") for i in range(1, 2)]
        alerts = detect_repeated_ssh_failures(events)
        self.assertEqual(len(alerts), 1)

    def test_out_of_order_timestamp_is_skipped(self):
        events = [failed("Dec  3 10:00:00"), failed("Dec  3 09:59:00")]
        events += [failed(f"Dec  3 10:00:0{i}") for i in range(1, 5)]
        self.assertEqual(len(detect_repeated_ssh_failures(events)), 1)


if __name__ == "__main__":
    unittest.main()
