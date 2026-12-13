# M2 batch 2 / M3 assurance

Base: PR #37 merge `35f0a33`. Related #17, #18, #19, #29, #31.

## Source review

Justice Canada bilingual XML consolidation 2026-11-29 (root lastAmendedDate 2026-11-19), EN SOR-96-433.xml and FR DORS-96-433.xml. Reviewed sections 700.19, 700.60, 700.62 and 700.70 in both languages; compared .60 and .70 with official section HTML (older consolidation dates). Sources: [700.19](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.19.html), [700.60](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.60.html), [700.62](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.62.html), [700.70](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.70.html).

- New canonical units `law-700-augmented-crew` (.60) and `law-700-reserve` (.70), with recall in existing `law-fatigue-pebble`. Division III excludes 702 and medevac; no claim of universal applicability, exemptions or complete operator compliance.
- TP13524 L700/7 and /8: retain P, link current subject matter, not historical numbering equivalence.
- Reserve duty period is not FDP. Distinguish availability, duty, augmentation, and the separate FDP assignment restriction in .70(10). Augmented FDP is conditional on crew, rest facilities, number of flights and actual rest. Neither table alone is an authorization.
- French source compared; note follows existing English body format, not a new French translation. Definitions of rest facility classes and complete fatigue exemption/Standards review remain open.

## Mechanical contracts

Exact C/P/M enumeration, required labels and gap text, unique group/item/reference keys, broader DAG, canonical concept ownership and one final Pebble. Existing explicit exceptions: kb/met/go-no-go-weather-decisions.md and kb/met/recall.md lack a final Pebble; kb/ifr/recall.md shares the IFR concept with rules-privileges.md. Preserve IDs pending dedicated migration. Recall tests use invariants rather than a fixed pilot size; existing targeted oxygen edge remains.

## Numerical evidence

Independent derived reference examples (not operational software): signed wind-from components relative to course and WCA (nav-crosswind-headwind, nav-wind-correction-nav-triangle), signed east variation/deviation and modulo heading (nav-true-magnetic-compass), GS-based climb gradient (agk-climb-descent-gradient), rate-one bank (agk-rate-one-turn-turn-geometry). Expected values derived from trigonometry, unit conversion and the canonical formulas; source comparison here is mathematical, not new external flight guidance. CAR table rows and selected qualifier strings are checked against reviewed canonical text; these are regression guards, not a semantic parser or exhaustive legal decision model. Missing W&B, holding/DME, ETP/PNR and other cases remain #31.

## Residual risks

Full cross-guide semantic review, IFR source discrepancies, V-04/V-07 aircraft-specific evidence, additional fatigue/703–705/Standards reconciliation and full release constraints remain open. No coverage status upgrades in this batch. Expected 618 units and 2,110 syllabus items (1,015 C / 672 P / 423 M). CI, exact generated index and offline cache gate must be verified separately.
