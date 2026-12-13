"""Pilot constraints are not evidence of semantic truth."""
import copy
import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "explorer"))
from assurance import REGISTRY, report, impact, explorer_flags
from build_explorer import build

class AssuranceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.data, _ = build()
        cls.registry = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_pilot_is_explicitly_unverified(self):
        rows = report(self.data, self.registry)
        self.assertEqual(len(rows), len(self.registry["units"]))
        self.assertTrue(all(r["effective_status"] == "needs_review" for r in rows))
        self.assertTrue(all(r["applicability"] == "unknown_without_context" for r in rows))
        self.assertEqual(rows, report(self.data, self.registry))

    def test_source_impact_includes_unknown_versions(self):
        rows = impact(report(self.data, self.registry), "cap-gen", "future-edition")
        self.assertIn("ifr-alternate-minima", {r["unit"] for r in rows})
        self.assertIn("ifr-departure-takeoff-minima", {r["unit"] for r in rows})
        self.assertTrue(all(r["downstream_candidates"] for r in rows))

    def test_evidence_and_provisional_flags(self):
        rows = report(self.data, self.registry)
        flags = explorer_flags(self.data, self.registry)
        for r in rows:
            self.assertTrue(r["review_matches_content"], r["unit"])
            self.assertFalse(r["downstream_changed"], r["unit"])
            self.assertTrue(r["context_cases"])
            self.assertEqual(flags[r["unit"]], "provisional")
            for target in r["downstream_candidates"]:
                self.assertEqual(flags[target], "provisional")
        self.assertEqual(flags, self.data["assurance"])

    def test_invalid_context_assessment_rejected(self):
        reg = copy.deepcopy(self.registry)
        reg["units"][0]["context_cases"][0]["assessment"] = "universal"
        with self.assertRaises(ValueError):
            report(self.data, reg)

    def test_unknown_source_version_rejected(self):
        reg = copy.deepcopy(self.registry)
        reg["units"][0]["sources"][0]["version"] = "invented"
        with self.assertRaises(ValueError):
            report(self.data, reg)

    def test_verified_without_evidence_rejected(self):
        reg = copy.deepcopy(self.registry)
        reg["units"][0]["status"] = "verified_within_scope"
        with self.assertRaises(ValueError):
            report(self.data, reg)

    def test_stale_review_detected(self):
        # Synthetic test only; no aviation verification is asserted.
        reg = copy.deepcopy(self.registry)
        rec = next(x for x in reg["units"] if x["unit"] == "pa30-speeds")
        rec["status"] = "verified_within_scope"
        rec["review"] = {"date":"2026-12-13","digest":"0"*64,"evidence":"synthetic",
                         "reviewer":"test fixture","scope":"synthetic"}
        row = next(r for r in report(self.data, reg) if r["unit"] == rec["unit"])
        self.assertEqual(row["effective_status"], "needs_review")

    def test_dangling_candidate_rejected(self):
        reg = copy.deepcopy(self.registry)
        reg["units"][0]["downstream_candidates"].append("nonexistent")
        with self.assertRaises(ValueError):
            report(self.data, reg)

if __name__ == "__main__":
    unittest.main()
