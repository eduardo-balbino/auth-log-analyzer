import contextlib
import csv
import io
import json
import tempfile
import unittest
from pathlib import Path

from authlog.cli import main


class CLITests(unittest.TestCase):
    def test_json_stdout(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.log"
            source.write_text("invalid\n", encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                status = main([str(source), "--format", "linux"])
            self.assertEqual(status, 0)
            self.assertEqual(json.loads(output.getvalue())["summary"]["rejected"], 1)

    def test_csv_file(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.log"
            target = Path(directory) / "report.csv"
            source.write_text("2026-12-03 10:15:32 INFO LOGIN_SUCCESS user=edu\n", encoding="utf-8")
            self.assertEqual(main([str(source), "--format", "synthetic", "--export", "csv", "--output", str(target)]), 0)
            with target.open(encoding="utf-8", newline="") as stream:
                self.assertEqual(next(csv.DictReader(stream))["event"], "LOGIN_SUCCESS")

    def test_missing_input(self):
        with tempfile.TemporaryDirectory() as directory:
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main([str(Path(directory) / "missing"), "--format", "linux"]), 1)

    def test_same_input_and_output(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.log"
            source.write_text("invalid\n", encoding="utf-8")
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                main([str(source), "--format", "linux", "--output", str(source)])
            self.assertEqual(error.exception.code, 2)
            self.assertEqual(source.read_text(encoding="utf-8"), "invalid\n")

    def test_invalid_format(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            main(["input.log", "--format", "unknown"])
        self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
