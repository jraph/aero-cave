# M1 — Bilingual CAR evidence review

Review date: 2026-12-13. Related #27 #28 #19 #31.

## Evidence
Local project copies of SOR-96-433.xml (en) and DORS-96-433.xml (fr), both Justice Canada XML, consolidation 2026-11-30, root lastAmendedDate 2026-11-19. These are identified snapshots, not independently verified as current after that date. Raw-file SHA-256 and canonicalized section XML SHA-256 are recorded in assurance-pilot.json. The public repository does not contain the raw uploads. Legal provision number is the cross-language key; LIMS IDs are language-specific. Section hashes include XML metadata/markup and may change without a legal meaning change; never equate byte inequality with legal amendment. The same legal section can appear in multiple successive consolidations. Do not assume a root amendment changes all sections.

## Substantive comparison — partial review, not whole-unit verification

### Oxygen: CAR 605.31 and 605.32
- Both languages support the altitude boundaries (>10,000 and <=13,000; >13,000), the separate supply and use requirements, and the mask thresholds at/above FL250 (without quick-donning masks) versus above FL410 (with them).
- 605.32(1)–(2) expressly requires wearing a mask and using supplemental oxygen. The existing note and Pebble abbreviate this to use only. Preserve both requirements in the canonical note and recall.
- 605.31(1) table and 605.32(1) use distinct wording for duration; preserve that distinction and avoid implying an automatic reset after brief altitude changes. Both language versions reviewed.
- The pressurized supply table in 605.31(2) adds emergency descent and minimum supply requirements depending on service/type certificate. The existing note points to it but is not a comprehensive statement of the table. Review at claim level; do not generalize unpressurized quantities.
- Existing unit remains needs_review until corrections, scope and downstream recall are reviewed. No complete operational applicability assessment.

### Takeoff visibility: CAR 602.126
- Both language versions agree on precedence: reported RVR at or above the applicable minimum; ground visibility if RVR below, straddles or is not reported; PIC-observed runway visibility only if both reports are absent.
- The inverse case mentioned by the trap is supportable for an at/above-minimum RVR with lower ground visibility. Avoid using the lowest value of a variable RVR as the sole decision rule: the straddling condition is explicit in (2)(b)(ii). Do not infer permission from missing reports where neither branch supports it.
- Source of minima: Part VII AOC, special authorization under 604.05(2), otherwise CAP. Confirm CAP edition and any relevant operational constraints separately. Passing the visibility test is not a general takeoff authorization.
- Existing departure unit and downstream trap/Pebble remain review candidates. No new canonical statements introduced in this PR.

## Reproduce locally
    python3 explorer/car_xml_inventory.py /path/to/SOR-96-433.xml /path/to/DORS-96-433.xml

The standard-library parser inventories selected sections and rejects unmatched snapshot dates. No runtime dependency or external upload. This report does not infer bilingual semantic equivalence; that remains editorial review. The existing pilot report can now filter by the recorded CAR snapshot version. Future change detection should compare provision fingerprints and separately adjudicate legal meaning; provenance candidates are not asserted derivation.

The three other pilot areas (VOR, alternate minima, PA-30) still require source-specific review. Keep #27/#28 open.

## Follow-up

See [M1 source-scoped pilot review](m1-pilot-review.md) for subsequent canonical corrections and scoped evidence. The review described above preceded those corrections; the current pilot retains provisional flags and maintainer acceptance remains pending.
