"""Coverage and recall audit tests (stdlib unittest). Run after building the Explorer."""
import sys
import math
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


class NumericalEvidenceTest(unittest.TestCase):
    """Independent calculation fixtures, not an operational calculator.
    Source: canonical derived formulas in the cited units (see M2 batch 2 report).
    """
    @classmethod
    def setUpClass(cls):
        _, data, _ = build()
        cls.units = {u["u"]: u["md"] for u in data["sections"]}

    def test_wind_quadrants(self):
        self.assertIn("cos(angle)", self.units["nav-crosswind-headwind"])
        self.assertIn("sin(angle)", self.units["nav-crosswind-headwind"])
        # Wind FROM relative to desired track; right crosswind and headwind positive.
        for angle, hw, xw in [(0, 20, 0), (30, 17.320508, 10),
                              (90, 0, 20), (120, -10, 17.320508),
                              (180, -20, 0), (270, 0, -20), (330, 17.320508, -10)]:
            with self.subTest(angle=angle):
                self.assertAlmostEqual(20 * math.cos(math.radians(angle)), hw, places=5)
                self.assertAlmostEqual(20 * math.sin(math.radians(angle)), xw, places=5)
        self.assertAlmostEqual(math.degrees(math.asin(20/100)), 11.536959, places=5)
        self.assertAlmostEqual(math.sqrt(100**2-20**2), 97.979590, places=5)

    def test_heading_wrap(self):
        self.assertIn("east is least", self.units["nav-true-magnetic-compass"])
        for tc, wca, east_var, east_dev, expected in [
                (350, 15, 10, -2, 357), (5, -10, 5, 2, 348),
                (355, 10, -5, 0, 10)]:
            with self.subTest(tc=tc):
                self.assertEqual((tc+wca-east_var-east_dev) % 360, expected)

    def test_gradient(self):
        note = self.units["agk-climb-descent-gradient"]
        self.assertIn("450 fpm", note)
        self.assertIn("600 fpm", note)
        for gs, gradient, roc in [(90, 300, 450), (120, 300, 600), (150, 200, 500)]:
            with self.subTest(gs=gs):
                self.assertEqual(gs*gradient/60, roc)
                self.assertEqual(roc*60/gs, gradient)

    def test_rate_one(self):
        self.assertIn("1091", self.units["agk-rate-one-turn-turn-geometry"])
        for tas, rounded in [(90, 14), (100, 15), (120, 18)]:
            self.assertEqual(round(math.degrees(math.atan(3*tas/1091))), rounded)
        self.assertEqual(360/3, 120)

    def test_augmented_table(self):
        note = self.units["law-700-augmented-crew"]
        for row in ["| 1 | 3 | 14 h |", "| 1 | 1 or 2 | 15 h |",
                    "| 2 | 3 | 15 h 15 min |", "| 2 | 2 | 16 h 30 min |",
                    "| 2 | 1 | 18 h |"]:
            self.assertIn(row, note)
        self.assertIn("≤3 flights", note)
        self.assertIn("<105 min", note)
        self.assertIn("90 consecutive min", note)
        self.assertIn("whichever longer", note)

    def test_reserve_boundaries(self):
        note = self.units["law-700-reserve"]
        bands = [(120, 1079, 18), (1080, 1139, 17), (1140, 1259, 16),
                 (1260, 1379, 15), (1380, 1559, 14)]
        for start, end, limit in bands:
            fmt = lambda m: f"{(m % 1440)//60:02d}:{m % 60:02d}"
            self.assertIn(f"{fmt(start)}–{fmt(end)} = {limit} h", note)
        self.assertIn("≤14 consecutive h", note)
        self.assertIn("≥10 consecutive h", note)
        self.assertIn("shorter of", note)
        self.assertIn("Reserve duty ≠ FDP", note)


if __name__ == "__main__":
    unittest.main()
