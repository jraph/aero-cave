# Knowledge graph and recall — design proposal

Status: partial pilot on the IATRA draft branch, 2026-12-12. Four existing Pebbles now declare explicit unit-level recall links; the builder validates them and the read-only audit derives guide recall views. Fact-level IDs, interactive recall UI, semantic adjudication and learner state are not implemented. Extend the existing offline Explorer; no graph database, external service, or duplicate IATRA content collection.

## Current graph
Concepts (SKOS-style) → broader/related; permanent units → concepts; TC guide items → unit IDs; retired IDs → live IDs. Markdown remains authoritative. Existing derived relationships and guide views remain intact.

## Proposed recall layer
- A knowledge unit is the canonical home of one coherent rule, definition, calculation or procedure. Split only when independently reusable, not mechanically at every bullet.
- A fact identifier is optional and scoped to a unit; introduce only for independently recalled thresholds or formulas. Stable identity, applicability, units, exceptions and source edition stay together.
- Explicit relationships: unit → concept (about), unit → unit (requires / contrastsWith / appliesTo / references), Pebble → unit or fact (recalls), syllabus item → unit (assessedBy), source locator → unit (supports). Distinguish asserted links from derived co-occurrence.
- Use lightweight ID references in Markdown metadata; generate graph/index from source. Start with recalls and references. Do not duplicate prose in ontology.json or create a parallel fact store. Optional JSON-LD export later; no RDF runtime needed.
- A recall cue is a lossy retrieval aid, not the canonical claim. A cue can recall several facts; several cues can reference the same fact. Never collapse conditions, units, negations or source-specific scopes just because wording resembles another cue.
- Keep existing final Pebble per file; generate exam-specific recall views by traversing syllabus → canonical units → recall cues, deduplicating by stable ID, not text. Preserve ordered procedures and aircraft-specific limitations as separate contextual representations.
- Personal memory is a separate local layer keyed by stable recall IDs (last reviewed, accuracy, difficulty, due date); do not put learner history in Git or couple mastery to syllabus coverage. Offline first; export/import optional later.

## Example
CAR 605.32 unit → oxygen concept; IATRA, INRAT and CPAER guide items → same canonical unit. Pebble recalls that unit; the 10–13–25–41 mnemonic must retain cabin vs aircraft altitude and inclusive/exclusive thresholds. A quiz can target those thresholds independently without copying the governing rule into each exam collection.

## Validation and incremental implementation
1. Inventory canonical units and their referenced IDs. Review duplicates manually; distinguish identical scoped claims from bilingual translations, recall representations and context-specific procedures.
2. Add optional explicit recall/reference metadata and resolve IDs, including retired-ID redirects for old links. Reject dangling IDs, duplicate fact identities and invalid relation types; do not use automated similarity to choose ontology parents or merge content.
3. Pilot on oxygen, RAIM, V-speeds and W&B. Emit deterministic graph JSON or JSON-LD and a read-only audit report from existing source. Detect exact normalized duplicate candidates only; semantic similarity is advisory and requires human adjudication. Preserve source and applicability.
4. Add deduplicated exam recall view and tests: one canonical fact across levels, no lost qualifiers, stable links, bilingual rendering, offline availability, rebuild determinism. Do not store a second authoritative copy.
5. Optional spaced repetition keyed to recall ID; test migration when IDs retire and privacy/offline behaviour.

## IATRA content plan
First map official TP 13524 in syllabus.json. Preserve guide wording where regulatory numbers are historic; verify current provisions before authoring. Then fill shared gaps in existing concepts (CAR 602.32, runway declarations, CAT, RAIM, hydroplaning, fluid compatibility, cold soaking, W&B, ETP/SGR), and add only genuinely distinct concepts (transport performance, high-speed flight, turbine systems, multi-crew CRM) where justified. Add primary references and worked transport charts. The pilot-supplied list is a supplemental checklist, not official syllabus evidence. No change to current facts solely on the basis of that list.
