# M2 batch 4 — Cruise and altimetry

Base `784e000`. Refs #17 and #35.

**Verified scope.** Compared official [PPAER TP 12880 (May 2025)](https://tc.canada.ca/node/28784) and [CPAER TP 12881 (August 2026)](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881) with Justice Canada XML consolidated 2026-11-29, [English](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml). Date reviewed 2026-12-13. The two read-only source reviews covered cruising and altimetry separately.

| CAR | PPAER | CPAER | Disposition |
| --- | --- | --- | --- |
| 602.34 | LOPS 28, essential | LOPS 31, essential | Each C → P. Corrected the VFR-only height threshold and added the low-altitude IFR schedule. The high-level table and detailed survey/mapping conditions remain in the source. |
| 602.35 | LOPS 29, essential | LOPS 32, essential | Each C → C after correcting setting timing and the station-spacing fallback. |
| 602.36 | LOPS 30, essential | LOPS 33, essential | Each C → C after adding the timing and the holding-specific rule. |
| 602.37 | LOPS 31 | LOPS 34, essential | Each C → C after correcting both boundary directions, station selection and ATC authorization scope. |

**Cross-guide links.** TP 691 GEN/8 and TP 13524 LOPS/11 use the same cruise unit. Preserve the INRAT Partial assessment and correct the IATRA item to Partial for the same documented omissions. Other related backlinks benefit from the canonical correction. No unit IDs or syllabus marks changed.

**Remaining.** The complete high-level cruise table and survey/mapping detail remain outside this note. Other LOPS topics remain open under #17.

## Pre-merge trace

The local Aviation project mirror exposes the CAR PDF. Its project XML was unavailable in this session. Used the pinned English and French Justice Canada XML linked above and checked §§602.34–.37. Scope checked: level-cruise conditions and table ranges, 150 NM station spacing, the holding rule for landing at an aerodrome in the standard-pressure region, and entry timing with the ATC authorization qualifier.

The table lists every syllabus backlink to the two changed units. **E** is the official essential mark. There are no commercial-depth marks on these rows. The item group determines the syllabus concept, while the linked unit determines which note opens and which graph concepts apply.

| Guide item | Coverage and tag | Syllabus concept | Linked note and disposition |
| --- | --- | --- | --- |
| TP 12880 LOPS/28 | P · E | law-oprules | Cruise, low-altitude schedules and tracks |
| TP 12880 LOPS/29 | C · E | law-oprules | Altimetry, 602.35 |
| TP 12880 LOPS/30 | C · E | law-oprules | Altimetry, 602.36 |
| TP 12880 LOPS/31 | C | law-oprules | Altimetry, 602.37 |
| TP 12881 LOPS/31 | P · E | law-oprules | Cruise, low-altitude schedules and tracks |
| TP 12881 LOPS/32 | C · E | law-oprules | Altimetry, 602.35 |
| TP 12881 LOPS/33 | C · E | law-oprules | Altimetry, 602.36 |
| TP 12881 LOPS/34 | C · E | law-oprules | Altimetry, 602.37 |
| TP 691 GEN/8 | P | law-oprules | Cruise, high-level table and survey detail remain |
| TP 691 GEN/9 | C | law-oprules | Altimetry, 602.35 |
| TP 691 GEN/10 | C | law-oprules | Altimetry, 602.36 |
| TP 691 GEN/11 | C | law-oprules | Altimetry, 602.37 |
| TP 13524 LOPS/11 | P | law-oprules | Cruise, high-level table and survey detail remain |
| TP 13524 LOPS/12 | C | law-oprules | Altimetry, 602.35 |
| TP 13524 LOPS/13 | C | law-oprules | Altimetry, 602.36 |
| TP 13524 LOPS/14 | C | law-oprules | Altimetry, 602.37 |
| TP 11919 S12/5 | C | law-airspace | Cruise, domestic track reference and VFR level selection |
| TP 691 RFP/4 | P | ifr-plan | Cruise plus IFR route-altitude terms. Updated the stale gap to reflect the new low-altitude IFR schedule. High-level selection and RVSM application remain. |
| TP 13524 LHIGH/1 | P | ifr-enr | Altimetry. High-level application remains open. |
| TP 13524 LHIGH/2 | P | ifr-enr | Cruise. High-level control-area and RVSM context remain open. |

**Ontology and badges.** Cruise is `law-cruising-altitudes`, under `law-airspace → law`, with seven backlinks. Altimetry is `ifr-altimeter-setting-standard-pressure-regions`, with primary `ifr-enr → ifr` and related `law-airspace → law` and `met-atmos → met`, with thirteen backlinks. `law-oprules` continues to group the 602.34–.37 syllabus items. Both notes render **PPL essential, CPL essential, IR, and IATRA**. These are aggregated note badges. For example, the individual PPAER 602.37 row has no essential mark. The pre-merge recheck retained all unit IDs, topic concepts, links and official marks.

**Rendered check.** In a local headless Edge session, opened all 20 guide rows and checked their coverage marker, essential/depth marks, linked note panels and aggregate note badges against the audit. Explorer freshness, structural and provenance audits, 28 Python tests and 12 Node.js tests passed. The trace describes the two affected units and their current backlinks. It leaves the broader PSTAR, INRAT and IATRA guide reviews open.
