"""Coverage and recall audit tests (stdlib unittest). Run after building the Explorer."""
import math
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

    def test_airspeed_limitations_use_regulatory_note(self):
        items = {item["id"]: item for item in self.result["items"]}
        for item_id in ("tp12880/LOPS/27", "tp12881/LOPS/30", "tp13524/LOPS/10"):
            with self.subTest(item_id=item_id):
                item = items[item_id]
                self.assertEqual(item["s"], "C")
                self.assertIn("law-airspeed-limitations-car-602-32", item["u"])
        self.assertTrue(items["tp12881/LOPS/30"]["e"])

    def test_instrument_approach_types_badge(self):
        approach_types = next(unit for unit in self.data["sections"]
                              if unit["u"] == "ifr-approach-types")
        self.assertEqual(approach_types["p"], ["IR"])
        assessed_by = {item["id"] for item in self.result["items"]
                       if approach_types["u"] in item["u"]}
        self.assertTrue({"tp691/APP/10", "tp691/APP/11", "tp691/APP/12"} <= assessed_by)
        self.assertTrue(assessed_by.isdisjoint(
            {"tp12880/LGEN/1", "tp12881/LGEN/1", "tp13524/LGEN/1", "tp691/LIC/1"}))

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
        for target in ("law-700-augmented-crew", "law-700-reserve"):
            self.assertIn({"from": "law-fatigue-pebble", "relation": "recalls", "to": target}, edges)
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
        for change, expected in (
                ({"s": "E"}, "invalid status"), ({"s": ""}, "invalid status"),
                ({"s": "CP"}, "invalid status"), ({"u": []}, "C/P needs references"),
                ({"u": ["unit", "unit"]}, "duplicate unit reference"),
                ({"gap": " "}, "P needs gap"), ({"s": "M"}, "M cannot cite units"),
                ({"s": "C"}, "C cannot have gap"), ({"n": True}, "invalid item number"),
                ({"en": ""}, "item label required"), ({"u": "unit"}, "unit references must be a list of IDs"),
                ({"gap": None}, "gap must be text")):
            with self.subTest(change=change):
                item = dict(base, **change)
                guide = {"id": "test", "groups": [{"code": "A", "items": [item]}]}
                self.assertEqual(validate_structure([], [], [guide]), [f"test/A/{item['n']}: {expected}"])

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
        self.assertTrue(validate_structure([], [first, pebble, dict(pebble, f="kb/ifr/recall.md")], []))
        self.assertTrue(validate_structure([], [first, pebble, pebble], []))


class NumericalEvidenceTest(unittest.TestCase):
    """Independent calculation fixtures, not an operational calculator.
    Source: canonical derived formulas in the cited units (see M2 batch 2 report).
    """
    @classmethod
    def setUpClass(cls):
        _, data, _ = build()
        cls.units = {u["u"]: u["md"] for u in data["sections"]}

    def test_wind_quadrants(self):
        note = self.units["nav-crosswind-headwind"]
        self.assertIn("headwind = wind speed × cos(angle)", note)
        self.assertIn("crosswind = wind speed × sin(angle)", note)
        correction = self.units["nav-wind-correction-nav-triangle"]
        self.assertIn("sin(WCA) = crosswind/TAS", correction)
        self.assertIn("wind from right blows left ⇒ crab right", correction)
        # Wind FROM relative to desired track; right crosswind and headwind positive.
        for angle, hw, xw in [(0, 20, 0), (30, 17.320508, 10),
                              (90, 0, 20), (120, -10, 17.320508),
                              (180, -20, 0), (270, 0, -20), (330, 17.320508, -10)]:
            with self.subTest(angle=angle):
                self.assertAlmostEqual(20 * math.cos(math.radians(angle)), hw, places=5)
                self.assertAlmostEqual(20 * math.sin(math.radians(angle)), xw, places=5)
        for crosswind, expected in [(20, 11.536959), (-20, -11.536959), (0, 0)]:
            with self.subTest(crosswind=crosswind):
                self.assertAlmostEqual(math.degrees(math.asin(crosswind / 100)), expected, places=5)

    def test_heading_wrap(self):
        note = self.units["nav-true-magnetic-compass"]
        self.assertIn("TC ± WCA = TH", note)
        self.assertIn("TH ± variation = MH", note)
        self.assertIn("MH ± deviation = CH", note)
        self.assertIn("east is least, west is best", note)
        for tc, wca, east_var, east_dev, expected in [
                (350, 15, 10, -2, 357), (5, -10, 5, 2, 348),
                (355, 10, -5, 0, 10)]:
            with self.subTest(tc=tc):
                self.assertEqual((tc + wca - east_var - east_dev) % 360, expected)

    def test_gradient(self):
        note = self.units["agk-climb-descent-gradient"]
        self.assertIn("ft/NM = ROC(fpm) × 60 / GS", note)
        self.assertIn("ROC/ROD(fpm)=GS × gradient(ft/NM)/60", note)
        self.assertIn("at `90 kt`, `300 ft/NM` needs `450 fpm`; at `120 kt`, needs `600 fpm`", note)
        for gs, gradient, roc in [(90, 300, 450), (120, 300, 600), (150, 200, 500)]:
            with self.subTest(gs=gs):
                self.assertEqual(gs * gradient / 60, roc)
                self.assertEqual(roc * 60 / gs, gradient)

    def test_rate_one(self):
        note = self.units["agk-rate-one-turn-turn-geometry"]
        self.assertIn("rate-one bank ≈ `atan(3 × TAS / 1091)`", note)
        self.assertIn("`3°/sec`; 360° in `2 min`", note)
        for tas, rounded in [(90, 14), (100, 15), (120, 18)]:
            with self.subTest(tas=tas):
                bank = math.degrees(math.atan(3 * tas / 1091))
                speed_m_s = tas * 1852 / 3600
                bank_si = math.degrees(math.atan(speed_m_s * math.radians(3) / 9.80665))
                # The published 1091 approximation differs by under 0.02° in these cases.
                self.assertAlmostEqual(bank, bank_si, delta=0.02)
                self.assertEqual(round(bank), rounded)

    def test_augmented_table(self):
        note = self.units["law-700-augmented-crew"]
        rows = [line for line in note.splitlines() if line.startswith(("| 1 |", "| 2 |"))]
        self.assertEqual(rows, ["| 1 | 3 | 14 h |", "| 1 | 1 or 2 | 15 h |",
                                "| 2 | 3 | 15 h 15 min |", "| 2 | 2 | 16 h 30 min |",
                                "| 2 | 1 | 18 h |"])
        self.assertIn("≤3 flights", note)
        self.assertIn("one flight → all crew get in-flight rest in a rest facility", note)
        self.assertIn("first scheduled <105 min", note)
        self.assertIn("final landing ≥2 consecutive h and all others ≥90 consecutive min", note)
        self.assertIn("whichever longer", note)

    def test_reserve_boundaries(self):
        note = self.units["law-700-reserve"]
        bands = next(line for line in note.splitlines() if line.startswith("- Baseline reserve duty limit"))
        self.assertEqual(bands.split(": ", 1)[1],
                         "02:00–17:59 = 18 h; 18:00–18:59 = 17 h; 19:00–20:59 = 16 h; "
                         "21:00–22:59 = 15 h; 23:00–01:59 = 14 h.")
        self.assertIn("≤14 consecutive h", note)
        self.assertIn("≥10 consecutive h", note)
        self.assertIn("shorter of applicable reserve duty maximum under (7)/(8) and .28 FDP maximum", note)
        self.assertIn("notice ≥24 h before FDP start, notice given outside 22:30–07:30", note)
        self.assertIn("no duties assigned from notice to FDP start", note)
        self.assertIn("Reserve duty ≠ FDP", note)


if __name__ == "__main__":
    unittest.main()
