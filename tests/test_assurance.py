"""Pilot constraints are not evidence of semantic truth."""
import copy
import json
import sys
import unittest
import tempfile
import hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "explorer"))
from assurance import REGISTRY, report, impact, explorer_flags
from build_explorer import build
from car_xml_inventory import inventory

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
        # Simulate an unknown candidate edition, without altering the historical review.
        reg = copy.deepcopy(self.registry)
        rec = next(x for x in reg["units"] if x["unit"] == "ifr-departure-takeoff-minima")
        next(x for x in rec["sources"] if x["id"] == "cap-gen")["version"] = None
        rows = impact(report(self.data, reg), "cap-gen", "2026-03-19")
        self.assertIn("ifr-alternate-minima", {r["unit"] for r in rows})
        self.assertIn("ifr-departure-takeoff-minima", {r["unit"] for r in rows})
        self.assertTrue(all(r["downstream_candidates"] for r in rows))

    def test_evidence_and_provisional_flags(self):
        rows = report(self.data, self.registry)
        flags = explorer_flags(self.data, self.registry)
        for r in rows:
            self.assertTrue(r["review_matches_content"], r["unit"])
            self.assertTrue(r["review_matches_sources"], r["unit"])
            self.assertTrue(r["scope_states"])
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
        del reg["units"][0]["review"]
        with self.assertRaises(ValueError):
            report(self.data, reg)

    def test_partial_review_cannot_be_promoted(self):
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
                         "reviewer":"test fixture","scope":"synthetic", "outcome":"verified_within_scope",
                         "source_candidates":copy.deepcopy(rec["sources"]), "sources_used":copy.deepcopy(rec["sources"])}
        row = next(r for r in report(self.data, reg) if r["unit"] == rec["unit"])
        self.assertEqual(row["effective_status"], "needs_review")

    def test_source_change_marks_verified_review_stale(self):
        reg = copy.deepcopy(self.registry)
        rec = next(x for x in reg["units"] if x["unit"] == "pa30-speeds")
        rec["status"] = "verified_within_scope"
        rec["review"]["outcome"] = "verified_within_scope"  # synthetic promotion only
        self.assertEqual(next(r for r in report(self.data, reg) if r["unit"] == rec["unit"])["effective_status"], "verified_within_scope")
        reg["sources"]["pa30-handbook"]["versions"].append({"id":"synthetic-new-version"})
        rec["sources"][0]["version"] = "synthetic-new-version"
        row = next(r for r in report(self.data, reg) if r["unit"] == rec["unit"])
        self.assertFalse(row["review_matches_sources"])
        self.assertEqual(row["effective_status"], "needs_review")

    def test_distinct_scope_states(self):
        reg = copy.deepcopy(self.registry)
        rec = reg["units"][0]
        rec["scope_overrides"] = {"phase":{"state":"unrestricted","reason":"synthetic test"},
                                  "flight_rules":{"state":"not_applicable","reason":"synthetic test"}}
        row = next(r for r in report(self.data, reg) if r["unit"] == rec["unit"])
        self.assertEqual(row["scope_states"]["phase"]["state"], "unrestricted")
        self.assertEqual(row["scope_states"]["flight_rules"]["state"], "not_applicable")
        self.assertEqual(row["scope_states"]["operator"]["state"], "unknown")

    def test_xml_inventory_fixture(self):
        # Synthetic structure only; no legal text or source redistribution.
        xml = """<Regulation xmlns:lims="http://justice.gc.ca/lims" xml:lang="en" lims:lastAmendedDate="2026-11-19"><Identification><InstrumentNumber>SOR/96-433</InstrumentNumber><ConsolidationDate><Date><YYYY>2026</YYYY><MM>11</MM><DD>30</DD></Date></ConsolidationDate></Identification><Section lims:id="fixture" lims:lastAmendedDate="2006-03-22"><Label>605.32</Label><Text>synthetic</Text></Section></Regulation>"""
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "fixture.xml"
            f.write_text(xml, encoding="utf-8")
            a = inventory(f, ["605.32"])
            self.assertEqual(a["consolidation"], "2026-11-30")
            self.assertEqual(a["document_sha256"], hashlib.sha256(f.read_bytes()).hexdigest())
            self.assertEqual(a["sections"]["605.32"]["lims_id"], "fixture")
            self.assertEqual(a, inventory(f, ["605.32"]))
            with self.assertRaises(ValueError):
                inventory(f, ["602.126"])

    def test_dangling_candidate_rejected(self):
        reg = copy.deepcopy(self.registry)
        reg["units"][0]["downstream_candidates"].append("nonexistent")
        with self.assertRaises(ValueError):
            report(self.data, reg)

if __name__ == "__main__":
    unittest.main()
