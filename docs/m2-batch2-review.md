# M2 batch 2 / M3 assurance

Base: PR #37 merge `35f0a33`. Related #17, #18, #19, #29, #31.

## Source review

Justice Canada bilingual XML consolidation 2026-11-29 (root lastAmendedDate 2026-11-19), [EN XML](https://github.com/justicecanada/laws-lois-xml/blob/master/eng/regulations/SOR-96-433.xml) and [FR XML](https://github.com/justicecanada/laws-lois-xml/blob/master/fra/reglements/DORS-96-433.xml). Reviewed sections 700.19, 700.60, 700.62 and 700.70 in both languages; compared .60 and .70 with official section HTML (older consolidation dates). Sources: [700.19](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.19.html), [700.60](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.60.html), [700.62](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.62.html), [700.70](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.70.html).

- New canonical units `law-700-augmented-crew` (.60) and `law-700-reserve` (.70), with explicit recall edges from the existing `law-fatigue-pebble`. Division III excludes 702 and medevac; no claim of universal applicability, exemptions or complete operator compliance.
- TP13524 L700/7 and /8: retain P, link current subject matter, not historical numbering equivalence.
- Reserve duty period is not FDP. Distinguish availability, duty, augmentation, and the separate FDP assignment restriction in .70(10). Augmented FDP is conditional on crew, rest facilities, number of flights and actual rest. Neither table alone is an authorization.
- Recheck restored the one-flight rest-facility qualifier, clarified the reserve notice window and timing reference, and added both missing recall edges. The English note bodies follow the existing fatigue card format. The explorer’s EN/FR labels and controls were verified. Definitions of rest facility classes and complete fatigue exemption/Standards review remain open.

## Mechanical contracts

Exact C/P/M enumeration, required labels and gap text, unique group/item/reference keys, broader DAG, canonical concept ownership and one final Pebble. Existing explicit exceptions: kb/met/go-no-go-weather-decisions.md and kb/met/recall.md lack a final Pebble; kb/ifr/recall.md shares the IFR concept with rules-privileges.md. Preserve IDs pending dedicated migration. Recall tests use invariants rather than a fixed pilot size; existing targeted oxygen edge remains.

## Numerical evidence

Independent derived reference examples (not operational software): signed wind-from components relative to course and WCA (nav-crosswind-headwind, nav-wind-correction-nav-triangle), signed east variation/deviation and modulo heading (nav-true-magnetic-compass), GS-based climb gradient (agk-climb-descent-gradient), rate-one bank (agk-rate-one-turn-turn-geometry). Expected values come from trigonometry and unit conversion. The rate-one check compares the 1091 approximation with coordinated-turn physics in SI units. The difference is below 0.02° at 90, 100 and 120 kt, and the rounded results remain 14°, 15° and 18°. The note and Pebble now label the formula as approximate. CAR table rows and selected qualifier strings are checked against reviewed canonical text; these are regression guards, not a semantic parser or exhaustive legal decision model. Missing W&B, holding/DME, ETP/PNR and other cases remain #31.

## Finalization checks

- Both original hosted failures came from a stale `index.html`: [Knowledge assurance pilot](https://github.com/jraph/aero-cave/actions/runs/49144227121) rejected `--check`; [Explorer validation](https://github.com/jraph/aero-cave/actions/runs/49144227679) found a tracked diff after its rebuild. Regenerated with `python3 explorer/build_explorer.py` and verified with `--check`.
- Structural audit, coverage audit (text and JSON), and provenance inventory completed. All 26 Python tests and 12 Node.js tests passed. The provenance inventory retains five `needs_review` entries. Coverage audit found 15 explicit recall edges from five Pebbles, including both new fatigue edges.
- Compared with `main`: 616 existing IDs, headings and anchors, 13 retired-ID redirects, bilingual labels, rendered assurance flags, and every syllabus item’s status match. Two fatigue IDs added. Totals: 618 units and 2,110 syllabus items (1,015 C / 672 P / 423 M).
- Headless Edge on loopback verified both fatigue deep links, EN/FR switching and persistence, worker readiness for `2026-12-13-05`, and a cached Explorer reload and glossary visit after the server stopped. The worker was registered explicitly on loopback. The Node tests also exercised install failure, old-cache cleanup and cache repair.
- Hosted review gate: [PR #38 checks](https://github.com/jraph/aero-cave/pull/38/checks) must pass on the final head before marking ready.

## Residual risks

Full cross-guide semantic review, IFR source discrepancies, V-04/V-07 aircraft-specific evidence, additional fatigue/703–705/Standards reconciliation and full release constraints remain open. Both historical IATRA items remain P. The local browser check exercised the cache and UI on loopback. Production Pages registration and device-specific PWA behavior remain #32/#34.
