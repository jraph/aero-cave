# M1 source-scoped pilot review — 2026-12-13

Refs #27 #28 #35; substantive follow-up #18 #19; wider CI and numerical assurance #29 #31. Five pilot units and directly related recall/trap units. Source comparison performed for selected claims; no claim of independent human approval or full operational applicability. Keep all pilot units provisional until acceptance/review disposition.

| Case | Evidence examined | Outcome / residual limitation |
|---|---|---|
| Oxygen | Justice Canada bilingual XML, CAR 605.31(1)–(2) tables, 605.32(1)–(3), consolidation 2026-11-30 | Restored masks + supplemental oxygen, source duration wording, distinction between supply/use, pilot-control thresholds. Pressurized table explicitly referred to rather than reproduced; verify specific context. |
| Takeoff visibility | Same XML 602.126(1)–(2) | Corrected ambiguous lowest/variable RVR recall; both reports absent for PIC fallback; Part VII AOC/604.05(2)/CAP distinction; no general authorization inferred. Current applicable CAP minimum and operator authorization outstanding. |
| VOR | TC AIM 2026-2 COM 4.5.1–4.5.2 p. 94; official FAA AIM 1-1-4 web passage, consulted 2026-12-13 | Canadian >4° investigation/correct if needed, >6° should not use for IFR navigation; FAA ground/VOT context explicit. Other navaid claims, French AIM and FAA document edition not verified. |
| Alternate | CAP GEN effective 2026-03-19–2026-05-14 pp. 31–32 | Satellite credit eligibility supported; explicit weather-minima row for baro LNAV/VNAV not found in reviewed edition. Removed definitive row assertion from canonical and Pebble, retained question. Current CAP needed. |
| PA-30 | Provided handbook FAA-approved Section 2 p. 2-2 rev. 1996-12-31, 3600 lb configuration | Table values checked against printed CAS/IAS, mph/kt; VNO caution restored; unsubstantiated linear VA interpolation removed. Aircraft AFM/serial/weight/STC applicability unknown. |

## Context and boundary evidence
The registry records illustrative claim-specific applicability judgments, including exact threshold cases and counterexamples. These are editorial evidence, not an automated pilot decision engine. Incomplete context remains unknown. “Not applicable” describes the specified trigger only, not all regulatory duties. Review digest binds the exact heading/body and candidate downstream digests. Source references used in the partial review are distinguished from candidate sources. Dated editorial evidence does not imply maintainer sign-off. XML provision hashes and PDF file hashes identify consulted artifacts; a changed fingerprint triggers review, not a determination of changed legal meaning.

## PROV-O semantics
Versioned source and knowledge entities specialize stable identities; the documented scoped comparison is an activity using source versions and reviewed content versions. Do not assert derivation or revision lineage unless evidenced. No RDF runtime, new database, copied source manuals or duplicate knowledge prose.

## M1 exit criteria
- Lightweight scope/verification/provenance contract and human review rubric: implemented.
- Five representative source comparisons and counterexamples: documented, corrected where supported, unresolved claims explicitly flagged.
- Read-only deterministic inventory and source-version potential impact: implemented for the pilot and editorial candidates, not exhaustive graph traversal.
- UI flags for provisional pilot material, stable IDs, offline generated index: implemented; hosted tests and exact regeneration gate required.
- Wider semantic audit, current CAP, actual aircraft supplements, publication change automation, broader typed applicability and reviewer approval: tracked in existing issues; no automatic inference or whole-KB certification.

The public Justice Canada index checked 2026-12-13 reports current to 2026-11-29, last amended 2026-11-19; XML consolidation date field is 2026-11-30. No post-snapshot regulatory currency guarantee. Both language files' SHA-256 and three section fingerprints reproduced from project copies. CAP and AFM remain version-scoped.

The report distinguishes candidate-source versions at review time from current candidates, detects source-reference changes and content changes, reports per-facet unknown/explicit states, and discovers exact unit-ID cross-references as additional potential downstream candidates. A partial review cannot be promoted to verified solely by editing the status. `--version` identifies the affected prior edition; unknown-version references remain review candidates. No computed legal conclusion follows from the contextual fixtures.
