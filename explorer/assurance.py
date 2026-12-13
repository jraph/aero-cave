#!/usr/bin/env python3
"""Read-only M1 assurance inventory; never infer truth or applicability."""
import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path

REGISTRY = Path(__file__).with_name("assurance-pilot.json")
STATUSES = {"unreviewed", "needs_review", "verified_within_scope", "disputed", "incorrect"}
APPLICABILITY = {"applicable", "not_applicable", "conditional", "unknown"}
SCOPE_STATES = {"specified", "unknown", "unrestricted", "not_applicable"}
FACETS = {"jurisdiction", "operator", "flight_rules", "aircraft", "phase", "conditions", "crew", "effective_period"}
def digest(unit):
    # Semantic review binds both heading and Markdown body, not generated HTML.
    return hashlib.sha256((unit["h"] + "\n" + unit["md"]).encode("utf-8")).hexdigest()

def report(data, registry):
    if registry.get("schema") != 1:
        raise ValueError("unsupported assurance schema")
    units = {s["u"]: s for s in data["sections"]}
    sources = registry["sources"]
    versions = {}
    for key, source in sources.items():
        if not source.get("issuer") or not source.get("locator"):
            raise ValueError(f"{key}: issuer and locator required")
        ids = [v["id"] for v in source["versions"]]
        if len(ids) != len(set(ids)) or any(not x for x in ids):
            raise ValueError(f"{key}: invalid version IDs")
        versions[key] = set(ids)
    assessed = {}
    for g in data["guides"]:
        for grp in g["groups"]:
            for it in grp["items"]:
                for u in it["u"]:
                    assessed.setdefault(u, set()).add(f"{g['id']}/{grp['code']}/{it['n']}")
    rows, seen = [], set()
    for record in registry["units"]:
        u = record["unit"]
        if u not in units or u in seen:
            raise ValueError(f"{u}: missing or duplicate pilot unit")
        seen.add(u)
        status = record["status"]
        if status not in STATUSES:
            raise ValueError(f"{u}: invalid status")
        scope = record.get("scope", {})
        if not scope or not set(scope) <= FACETS or any(not isinstance(v, str) or not v.strip() for v in scope.values()):
            raise ValueError(f"{u}: explicit scope required")
        # A described facet is not an applicability decision; omitted facets are unknown.
        scope_states = {key: {"state": "specified", "value": scope[key]} if key in scope
                        else {"state": "unknown"} for key in sorted(FACETS)}
        for key, state in record.get("scope_overrides", {}).items():
            if key not in FACETS or state.get("state") not in SCOPE_STATES or not state.get("reason"):
                raise ValueError(f"{u}: invalid explicit scope state")
            if state["state"] == "specified" and key not in scope:
                raise ValueError(f"{u}: specified scope needs a value")
            if state["state"] != "specified" and key in scope:
                raise ValueError(f"{u}: conflicting scope fields")
            scope_states[key].update(state)
        refs = record["sources"]
        if not refs:
            raise ValueError(f"{u}: source candidates required")
        for ref in refs:
            key, version = ref["id"], ref["version"]
            if key not in versions or (version is not None and version not in versions[key]):
                raise ValueError(f"{u}: unknown source/version")
        candidates = record["downstream_candidates"]
        if u in candidates or len(candidates) != len(set(candidates)) or any(x not in units for x in candidates):
            raise ValueError(f"{u}: invalid downstream candidate")
        current = digest(units[u])
        effective = status
        review = record.get("review")
        if review:
            if any(not review.get(k) for k in ("date", "digest", "evidence", "reviewer", "scope")):
                raise ValueError(f"{u}: incomplete review evidence")
            date.fromisoformat(review["date"])
            if not re.fullmatch(r"[0-9a-f]{64}", review["digest"]):
                raise ValueError(f"{u}: invalid reviewed digest")
            for ref in review.get("sources_used", []):
                if ref["id"] not in versions or ref["version"] not in versions[ref["id"]]:
                    raise ValueError(f"{u}: review must use an identified source version")
            for ref in review.get("source_candidates", []):
                if ref["id"] not in versions or (ref["version"] is not None and ref["version"] not in versions[ref["id"]]):
                    raise ValueError(f"{u}: invalid historical candidate reference")
            for target, recorded in review.get("downstream_digests", {}).items():
                if target not in candidates or not re.fullmatch(r"[0-9a-f]{64}", recorded):
                    raise ValueError(f"{u}: invalid downstream review digest")
        cases = record.get("context_cases", [])
        for case in cases:
            if case.get("assessment") not in APPLICABILITY or not case.get("context") or not case.get("reason"):
                raise ValueError(f"{u}: invalid contextual assessment")
        def ref_keys(items):
            return {(ref["id"], ref["version"]) for ref in items}
        review_matches_sources = bool(review and "source_candidates" in review
                                      and ref_keys(review["source_candidates"]) == ref_keys(refs))
        if status == "verified_within_scope":
            if not review or review.get("outcome") != "verified_within_scope":
                raise ValueError(f"{u}: verified status needs an explicit verified review outcome")
            if not review.get("source_candidates") or ref_keys(review.get("sources_used", [])) != ref_keys(review["source_candidates"]):
                raise ValueError(f"{u}: verified review needs all its identified sources")
            if any(ref["version"] is None for ref in review["source_candidates"]):
                raise ValueError(f"{u}: verified review needs identified source versions")
            if review["digest"] != current or not review_matches_sources:
                effective = "needs_review"
        # Exact textual unit-ID references are discovery candidates, not proven derivation.
        rx = re.compile(r"(?<![a-z0-9-])" + re.escape(u) + r"(?![a-z0-9-])")
        linked = sorted(k for k, unit in units.items() if k != u and rx.search(unit["md"]))
        rows.append({"unit":u, "status":status, "effective_status":effective,
                     "content_sha256":current, "scope":scope, "scope_states":scope_states, "sources":refs,
                     "questions":record.get("questions", []), "review":review,
                     "review_matches_content": bool(review and review["digest"] == current),
                     "review_matches_sources": review_matches_sources,
                     "downstream_changed": sorted(target for target, recorded in (review or {}).get("downstream_digests", {}).items() if digest(units[target]) != recorded),
                     "context_cases": cases,
                     "applicability":"unknown_without_context",
                     "downstream_candidates":sorted(candidates),
                     "cross_reference_candidates":linked,
                     "assessed_by":sorted(assessed.get(u, set())),
                     "candidate_assessed_by":sorted({i for c in set(candidates) | set(linked) for i in assessed.get(c, set())})})
    return sorted(rows, key=lambda row: row["unit"])

def impact(rows, source, version=None):
    """Potential impacts only: source references and editorial candidate links."""
    return [row for row in rows if any(ref["id"] == source and
            (version is None or ref["version"] in (None, version)) for ref in row["sources"])]

def explorer_flags(data, registry):
    """Only pilot units and editorial downstream candidates; no automatic approval."""
    flags = {}
    for row in report(data, registry):
        if row["effective_status"] != "verified_within_scope":
            flags[row["unit"]] = "provisional"
            for u in row["downstream_candidates"]:
                flags[u] = "provisional"
        for u in row["downstream_changed"]:
            flags[u] = "provisional"
    return dict(sorted(flags.items()))

def main():
    from build_explorer import build
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", help="source identity to inspect for potential impacts")
    parser.add_argument("--version", help="affected prior source version; unknown references remain candidates")
    args = parser.parse_args()
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    _, data, _ = build()
    rows = report(data, registry)
    if args.version and not args.source:
        parser.error("--version requires --source")
    if args.source:
        if args.source not in registry["sources"]:
            parser.error("unknown source identity")
        rows = impact(rows, args.source, args.version)
    print(json.dumps({"schema":1, "mode":"potential-impact" if args.source else "inventory",
                      "units":rows}, ensure_ascii=False, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
