#!/usr/bin/env python3
"""Read-only coverage and knowledge-graph audit. No status changes or content merges."""
import argparse
import json
import re
from collections import Counter, defaultdict
from build_explorer import build


def norm(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.casefold()))


def audit(data):
    units = {s["u"]: s for s in data["sections"]}
    items = []
    backlinks = defaultdict(list)
    peers = defaultdict(list)
    headings = defaultdict(list)
    for s in units.values():
        if s["kd"] not in ("pebble", "source", "glossary"):
            headings[norm(s["h"])].append(s["u"])
    for g in data["guides"]:
        for group in g["groups"]:
            for it in group["items"]:
                row = dict(it, id=f"{g['id']}/{group['code']}/{it['n']}",
                           guide=g["id"], concept=group["concept"])
                items.append(row)
                for u in it["u"]:
                    backlinks[u].append(row["id"])
                peers[(group["concept"], norm(it["en"]))].append(row)
    report = []
    for row in items:
        reasons = defaultdict(set)
        for peer in peers[(row["concept"], norm(row["en"]))]:
            if peer["guide"] != row["guide"]:
                for u in peer["u"]:
                    reasons[u].add("same concept and item label in " + peer["guide"])
        for u in headings[norm(row["en"])]:
            reasons[u].add("matching unit heading")
        # Explicit section numbers only; avoid matching 602.12 against 602.121.
        nums = re.findall(r"(?<![\d.])\d{3}\.\d{2,3}(?!\d)", row["en"])
        for n in nums:
            rx = re.compile(r"(?<![\d.])" + re.escape(n) + r"(?!\d)")
            for u, unit in units.items():
                if unit["kd"] not in ("pebble", "source", "glossary") and rx.search(unit["h"] + "\n" + unit["md"]):
                    reasons[u].add("explicit section number " + n)
        # Concept-level discovery is intentionally broad; it is not semantic equivalence.
        same_concept = sorted(u for u, s in units.items()
                              if row["concept"] in s["c"] and s["kd"] in ("knowledge", "formula", "procedure", "trap")
                              and u not in row["u"])
        row["candidates"] = [{"unit": u, "reasons": sorted(rs)} for u, rs in sorted(reasons.items())
                             if u not in row["u"] and u in units]
        row["same_concept_unlinked"] = same_concept
        report.append(row)
    # Exact lines only, retaining numbers, units, signs, case and scope. Ignore Pebbles,
    # tables' structural separators and short boilerplate; candidates always need review.
    exact = defaultdict(set)
    for u, s in units.items():
        if s["kd"] != "knowledge":
            continue
        for line in s["md"].splitlines():
            key = " ".join(line.strip().split())
            if len(key) >= 50 and not key.startswith(("[", "- Sources:", "- `SRC:`")):
                exact[key].add(u)
    duplicates = [{"text": k, "units": sorted(v)} for k, v in sorted(exact.items()) if len(v) > 1]
    recall = [{"from": u, "relation": "recalls", "to": target}
              for u, s in units.items() for target in s.get("recalls", [])]
    # Traversal deduplicates a Pebble by ID, not by wording. A file-level Pebble can
    # recall extra material outside a particular exam; retain explicit targets.
    recall_views = {}
    for g in data["guides"]:
        mapped = {u for row in items if row["guide"] == g["id"] for u in row["u"]}
        recall_views[g["id"]] = [{"pebble": u, "matched": sorted(set(s.get("recalls", [])) & mapped),
                                  "all_targets": sorted(s.get("recalls", []))}
                                 for u, s in sorted(units.items()) if set(s.get("recalls", [])) & mapped]
    return {
        "summary": {"units": len(units), "items": len(items),
                    "guides": {g["id"]: dict(Counter(r["s"] for r in items if r["guide"] == g["id"]))
                               for g in data["guides"]},
                    "uncited_by_kind": dict(Counter(s["kd"] for u, s in units.items() if not backlinks[u])),
                    "unresolved": sorted(set(backlinks) - set(units)),
                    "duplicate_item_ids": sorted(k for k, v in Counter(r["id"] for r in items).items() if v > 1)},
        "items": report,
        "units": [{"id": u, "heading": s["h"], "kind": s["kd"], "concepts": s["c"],
                   "source": s.get("f") or s["card"], "assessed_by": sorted(backlinks[u])}
                  for u, s in sorted(units.items())],
        "exact_duplicate_candidates": duplicates,
        "recall_edges": recall,
        "recall_views": recall_views,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--json", action="store_true", help="emit all item candidates and backlinks")
    args = p.parse_args()
    _, data, _ = build()
    result = audit(data)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(json.dumps(result["summary"], ensure_ascii=False, indent=2))
        print("Exact duplicate candidates:", len(result["exact_duplicate_candidates"]))
        print("Explicit recall edges:", len(result["recall_edges"]))
        print("Use --json for per-item candidates, per-unit backlinks and recall views.")
    if result["summary"]["unresolved"] or result["summary"]["duplicate_item_ids"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
