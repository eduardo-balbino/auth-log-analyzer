import unittest

from src.authlog.parser import parse_log


class TestParseLog(unittest.TestCase):

    def test_valid_event(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip=192.168.1.10"

        result = parse_log(line)

        self.assertIsNotNone(result)
        self.assertEqual(result["attributes"]["user"], "edu")
        self.assertEqual(result["attributes"]["ip"], "192.168.1.10")
        self.assertEqual(result["invalid_fields"], {})
        self.assertEqual(result["duplicate_fields"], {})

    def test_invalid_ip(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip=999.1.1"

        result = parse_log(line)

        self.assertIsNotNone(result)
        self.assertEqual(result["attributes"]["user"], "edu")
        self.assertEqual(result["invalid_fields"]["ip"], "999.1.1")

    def test_attribute_without_separator(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu ip"

        result = parse_log(line)

        self.assertIsNotNone(result)
        self.assertEqual(result["invalid_fields"]["ip"], None)

    def test_incomplete_header(self):
        line = "2026-12-03 10:15:32 INFO"

        result = parse_log(line)

        self.assertIsNone(result)

    # Duplicate attribute tests

    def test_two_valid_duplicate_attributes(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu user=admin"

        result = parse_log(line)

        self.assertNotIn("user", result["attributes"])
        self.assertEqual(
            result["duplicate_fields"]["user"],
            ["edu", "admin"]
        )

    def test_three_duplicate_attributes(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu user=admin user=root"

        result = parse_log(line)

        self.assertNotIn("user", result["attributes"])
        self.assertEqual(
            result["duplicate_fields"]["user"],
            ["edu", "admin", "root"]
        )

    def test_invalid_then_valid_duplicate(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS ip=999.1.1 ip=192.168.1.10"

        result = parse_log(line)

        self.assertNotIn("ip", result["attributes"])
        self.assertNotIn("ip", result["invalid_fields"])
        self.assertEqual(
            result["duplicate_fields"]["ip"],
            ["999.1.1", "192.168.1.10"]
        )

    def test_valid_then_invalid_duplicate(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS ip=192.168.1.10 ip=999.1.1"

        result = parse_log(line)

        self.assertNotIn("ip", result["attributes"])
        self.assertNotIn("ip", result["invalid_fields"])
        self.assertEqual(
            result["duplicate_fields"]["ip"],
            ["192.168.1.10", "999.1.1"]
        )

    def test_duplicate_does_not_affect_other_attributes(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu user=admin ip=192.168.1.10"

        result = parse_log(line)

        self.assertNotIn("user", result["attributes"])
        self.assertEqual(result["attributes"]["ip"], "192.168.1.10")
        self.assertEqual(
            result["duplicate_fields"]["user"],
            ["edu", "admin"]
        )
    
    def test_empty_key(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS =edu"

        result = parse_log(line)

        self.assertIsNotNone(result)
        self.assertEqual(result["malformed_fields"], ["=edu"])
        self.assertEqual(result["attributes"], {})

    def test_empty_value(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user="

        result = parse_log(line)

        self.assertIsNotNone(result)
        self.assertEqual(result["invalid_fields"]["user"], "")

    def test_value_containing_separator(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu=admin"

        result = parse_log(line)

        self.assertIsNotNone(result)
        self.assertEqual(result["attributes"]["user"], "edu=admin")
        self.assertEqual(result["invalid_fields"], {})


    def test_repeated_empty_keys(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS =edu =admin"

        result = parse_log(line)

        self.assertEqual(
            result["malformed_fields"],
            ["=edu", "=admin"]
        )
        self.assertEqual(result["duplicate_fields"], {})

    def test_repeated_tokens_without_separator(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS ip ip"

        result = parse_log(line)

        self.assertNotIn("ip", result["attributes"])
        self.assertNotIn("ip", result["invalid_fields"])
        self.assertEqual(
            result["duplicate_fields"]["ip"],
            [None, None]
        )


    def test_invalid_timestamp(self):
        line = "2026-13-03 10:15:32 INFO LOGIN_SUCCESS user=edu"

        result = parse_log(line)

        self.assertIsNone(result)

    def test_invalid_timestamp_format(self):
        line = "2026/12/03 10:15:32 INFO LOGIN_SUCCESS user=edu"

        result = parse_log(line)

        self.assertIsNone(result)

    def test_invalid_log_level(self):
        line = "2026-12-03 10:15:32 CRITICAL LOGIN_SUCCESS user=edu"

        result = parse_log(line)

        self.assertIsNone(result)

    def test_all_allowed_log_levels(self):
        levels = ["INFO", "WARNING", "ERROR", "DEBUG"]

        for level in levels:
            with self.subTest(level=level):
                line = f"2026-12-03 10:15:32 {level} LOGIN_SUCCESS user=edu"

                result = parse_log(line)

                self.assertIsNotNone(result)
                self.assertEqual(result["level"], level)


if __name__ == "__main__":
    unittest.main()