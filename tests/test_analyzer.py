import tempfile
import unittest
from pathlib import Path

from authlog.analyzer import analyze_file, analyze_lines


class AnalyzerTests(unittest.TestCase):
    def test_mixed_linux_lines(self):
        lines = [
            "Dec  3 10:15:32 host sshd[1]: Connection closed\n",
            "invalid line\n",
            "Dec  3 10:15:33 host sshd[2]: Accepted password for edu from ::1 port 22 ssh2\n",
        ]
        result = analyze_lines(lines, "linux")
        self.assertEqual(result["summary"], {"total": 3, "accepted": 2, "rejected": 1})
        self.assertEqual(result["events"][0]["event"], "UNKNOWN")
        self.assertEqual(result["rejected_lines"], [{"line_number": 2, "content": "invalid line"}])

    def test_synthetic_and_empty(self):
        line = "2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu\n"
        self.assertEqual(analyze_lines([line], "synthetic")["summary"]["accepted"], 1)
        self.assertEqual(analyze_lines([], "linux")["summary"]["total"], 0)

    def test_file_and_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "auth.log"
            path.write_text("invalid\n", encoding="utf-8")
            self.assertEqual(analyze_file(path, "linux")["summary"]["rejected"], 1)
            with self.assertRaises(FileNotFoundError):
                analyze_file(path.parent / "missing", "linux")

    def test_unknown_format(self):
        with self.assertRaises(KeyError):
            analyze_lines([], "unsupported")


if __name__ == "__main__":
    unittest.main()
