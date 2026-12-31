import csv
import io
import json
import unittest

from authlog.exporter import export_csv, export_json


class ExporterTests(unittest.TestCase):
    def setUp(self):
        self.analysis = {
            "summary": {"total": 2, "accepted": 1, "rejected": 1},
            "events": [{"timestamp": "Dec  3", "event": "UNKNOWN", "attributes": {"user": "José, Jr."}}],
            "rejected_lines": [{"line_number": 2, "content": "bad"}],
        }

    def test_json_roundtrip(self):
        stream = io.StringIO()
        export_json(self.analysis, stream)
        self.assertEqual(json.loads(stream.getvalue()), self.analysis)

    def test_csv_roundtrip(self):
        stream = io.StringIO()
        export_csv(self.analysis, stream)
        stream.seek(0)
        row = next(csv.DictReader(stream))
        self.assertEqual(row["event"], "UNKNOWN")
        self.assertEqual(json.loads(row["attributes"]), {"user": "José, Jr."})

    def test_csv_union_and_empty(self):
        self.analysis["events"].append({"event": "OTHER", "extra": ["a", "b"]})
        stream = io.StringIO()
        export_csv(self.analysis, stream)
        stream.seek(0)
        rows = list(csv.DictReader(stream))
        self.assertEqual(rows[0]["extra"], "")
        self.assertEqual(json.loads(rows[1]["extra"]), ["a", "b"])
        self.analysis["events"] = []
        stream = io.StringIO()
        export_csv(self.analysis, stream)
        self.assertIn("timestamp", stream.getvalue())

    def test_empty_json(self):
        stream = io.StringIO()
        export_json({"events": [], "rejected_lines": []}, stream)
        self.assertEqual(json.loads(stream.getvalue())["events"], [])


if __name__ == "__main__":
    unittest.main()
