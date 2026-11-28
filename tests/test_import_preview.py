from pathlib import Path
import tempfile
import unittest

from import_preview import preview


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class ImportPreviewTests(unittest.TestCase):
    def test_documented_example(self):
        result = preview(EXAMPLES / "baseline.csv", EXAMPLES / "incoming.csv",
                         "sku", date_columns=["received"])
        self.assertEqual(result["summary"], {
            "baseline_rows": 3, "incoming_rows": 6, "new": 1, "changed": 1,
            "unchanged": 1, "blocked": 3, "issues": 2,
        })
        self.assertEqual(result["changed"][0]["changes"]["price"],
                         {"before": "12.00", "after": "12.50"})

    def test_destination_collisions_and_multiline_records(self):
        with tempfile.TemporaryDirectory() as directory:
            baseline = Path(directory) / "old.csv"
            incoming = Path(directory) / "new.csv"
            baseline.write_text("id,text\n1,a\n1,b\n", encoding="utf-8")
            incoming.write_text('id,text\n1,"x\ny"\n,z\n', encoding="utf-8-sig")
            result = preview(baseline, incoming, "id")
        self.assertEqual(result["blocked"], [
            {"line": 2, "key": "1", "reasons": ["duplicate_key"]},
            {"line": 4, "key": "", "reasons": ["blank_key"]},
        ])
        self.assertEqual(result["issues"][0]["lines"], [2, 3])
