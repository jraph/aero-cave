# M1 — Knowledge assurance pilot

Issues #27 and #28; roadmap #35. This is a bounded pilot, not a certification of aviation content. Markdown remains canonical. The companion JSON is a review register, not another knowledge store or an operational decision engine.

## Review rubric
For every scoped statement, compare the exact primary source and its effective edition, not a topic label or a secondary summary. Check meaning, modality (must/may/recommended), units, inclusive/exclusive thresholds, conditions, exceptions, prerequisites, EN/FR meaning, and whether the Pebble preserves all material qualifications. Separate current regulation from historical exam references. Record counterexamples and unresolved disagreements. A review may cover only part of a unit: do not mark the whole unit verified in that case. Use the questions field to record remaining work. Applicability is evaluated against an explicitly specified context; missing metadata means unknown, not unrestricted.

## Data contract
- Source identity: issuer, section locator, official link if known. Versions identify specific editions, not mere access dates. Null is unknown. Source references in the pilot are candidates reported by the notes, not verified lineage.
- Unit identity: existing permanent ID. Current version digest binds heading and Markdown body; review digest must match before a recorded whole-unit verification can be considered current. Metadata and source changes also require editorial review; digest alone is not sufficient.
- Scope fields are concise review context, not machine-executable predicates. Omitted fields are unknown; unrestricted must be explicit and supported. Applicability and coverage remain independent of review status.
- Review status: unreviewed / needs_review / verified_within_scope / disputed / incorrect. Whole-unit verification requires dated evidence, accountable reviewer, reviewed scope, digest and identified source versions. No historical reviewer is invented.
- Downstream candidates are editorial review leads, not established derivation. Syllabus backlinks are read from the existing builder. Unlisted dependencies are unknown, not absent. The report is not exhaustive and never auto-invalidates knowledge.

## PROV-O alignment
W3C PROV-O (https://www.w3.org/TR/prov-o/): stable source and unit identities can have version-specific prov:Entity instances linked with prov:specializationOf. A documented review is a prov:Activity which prov:used identified source and knowledge versions. A responsible reviewer may be a prov:Agent when evidenced. Only assert prov:wasDerivedFrom when actual derivation is established; candidate source and downstream links are not PROV derivation assertions. Use prov:wasRevisionOf only for known revisions. No RDF export or runtime is required for the pilot.

## Findings and scope
The existing alternate-minima canonical note explicitly flags the LNAV/VNAV classification as not supported by a current primary source; the corresponding Pebble presents it without the caveat. Review and correct under #19/#27 before treating the claim as verified. Canadian/FAA VOR rules, oxygen boundaries, takeoff visibility and PA-30 configuration remain open. The online CAR section pages could not be fully retrieved during this pass; no new regulatory claim or source currency is certified. Existing cited editions are candidate evidence only.

## Run
    python3 explorer/assurance.py
    python3 explorer/assurance.py --source cap-gen
    python3 -m unittest discover -s tests -p test_assurance.py

Output is deterministic JSON. The existing Explorer is unchanged; the pilot does not yet expose statuses in the UI or automatically traverse all procedures/recall edges. Those, review-event history, richer claim-level scope and source-version change detection require further review and are not represented as complete. Keep #27/#28 open pending primary-source verification and maintainer review. Integration with #29/#31 should follow the pilot.
