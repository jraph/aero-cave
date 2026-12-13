"""Coverage and recall audit tests (stdlib unittest). Run after building the Explorer."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "explorer"))
from audit_coverage import audit
from build_explorer import build


class CoverageAuditTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.data, _ = build()
        cls.result = audit(cls.data)

    def test_complete_inventory(self):
        expected = sum(len(gr["items"]) for g in self.data["guides"] for gr in g["groups"])
        self.assertEqual(self.result["summary"]["items"], expected)
        self.assertEqual(self.result["summary"]["units"], len(self.data["sections"]))
        self.assertFalse(self.result["summary"]["unresolved"])
        self.assertFalse(self.result["summary"]["duplicate_item_ids"])

    def test_bidirectional_syllabus_links(self):
        units = {s["id"]: s for s in self.result["units"]}
        for item in self.result["items"]:
            for u in item["u"]:
                self.assertIn(item["id"], units[u]["assessed_by"])
            self.assertTrue(all(c["unit"] not in item["u"] for c in item["candidates"]))

    def test_recall_pilot(self):
        edges = self.result["recall_edges"]
        self.assertEqual(len({e["from"] for e in edges}), 4)
        self.assertIn({"from": "law-oxygen-requirements-pebble", "relation": "recalls",
                       "to": "law-oxygen-oxyg-ne-car-605-31-32"}, edges)
        for guide, view in self.result["recall_views"].items():
            ids = [x["pebble"] for x in view]
            self.assertEqual(len(ids), len(set(ids)), guide)
            for cue in view:
                self.assertTrue(set(cue["matched"]) <= set(cue["all_targets"]))


if __name__ == "__main__":
    unittest.main()
