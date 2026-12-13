"""Coverage and recall audit tests (stdlib unittest). Run after building the Explorer."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "explorer"))
from audit_coverage import audit
from build_explorer import build, validate_structure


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
        self.assertEqual(len({(e["from"], e["to"]) for e in edges}), len(edges))
        units = {u["u"]: u for u in self.data["sections"]}
        for edge in edges:
            source, target = units[edge["from"]], units[edge["to"]]
            self.assertEqual(source["kd"], "pebble")
            self.assertNotEqual(target["kd"], "pebble")
            self.assertEqual(source.get("f"), target.get("f"))
        self.assertIn({"from": "law-oxygen-requirements-pebble", "relation": "recalls",
                       "to": "law-oxygen-oxyg-ne-car-605-31-32"}, edges)
        for guide, view in self.result["recall_views"].items():
            ids = [x["pebble"] for x in view]
            self.assertEqual(len(ids), len(set(ids)), guide)
            for cue in view:
                self.assertTrue(set(cue["matched"]) <= set(cue["all_targets"]))


class StructureTest(unittest.TestCase):
    def test_current_structure(self):
        _, data, _ = build()
        self.assertEqual(validate_structure(data["concepts"], data["sections"], data["guides"]), [])

    def test_cycles(self):
        self.assertTrue(validate_structure(
            [{"id": "a", "broader": ["b"]}, {"id": "b", "broader": ["a"]}], [], []))

    def test_invalid_items(self):
        base = {"n": 1, "en": "topic", "s": "P", "u": ["unit"], "gap": "missing detail"}
        for change in ({"s": "E"}, {"s": ""}, {"s": "CP"}, {"u": []},
                       {"u": ["unit", "unit"]}, {"gap": ""},
                       {"s": "M"}, {"s": "C"}, {"n": True}, {"en": ""},
                       {"u": "unit"}, {"gap": None}):
            with self.subTest(change=change):
                guide = {"id": "test", "groups": [{"code": "A", "items": [dict(base, **change)]}]}
                self.assertTrue(validate_structure([], [], [guide]))

    def test_duplicate_group_and_item(self):
        item = {"n": 1, "en": "topic", "s": "M", "u": [], "gap": ""}
        group = {"code": "A", "items": [item, item]}
        errors = validate_structure([], [], [{"id": "test", "groups": [group, group]}])
        self.assertTrue(any("duplicate group" in e for e in errors))
        self.assertTrue(any("duplicate item" in e for e in errors))

    def test_canonical_file_and_pebble(self):
        first = {"f": "kb/test/a.md", "c": ["a"], "h": "Topic", "kd": "knowledge"}
        pebble = dict(first, h="Pebble", kd="pebble")
        self.assertFalse(validate_structure([], [first, pebble], []))
        self.assertTrue(validate_structure([], [pebble, first], []))
        self.assertTrue(validate_structure([], [first], []))
        self.assertTrue(validate_structure([], [first, pebble, dict(pebble, f="kb/test/b.md")], []))


if __name__ == "__main__":
    unittest.main()
