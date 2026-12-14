# M2 batch 6 — CPL commercial fatigue rules (CAR 700 Divisions III and IV)

Base `e64d8ed`. Refs #17 and #47. Reviewed 2026-12-13.

## Verified authority and scope

Justice Canada XML consolidated 2026-11-29 (point-in-time 2026-11-19), [English](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml). Sections read: 101.01 and 700.01 definitions, 602.02–.03, 604.103, 700.02, 700.12–.12.2, 700.19–.72, 700.100–.135, 702.95, 700.200. Division boundaries from the XML headings: Division II.1 (portable electronic devices) is 700.12–.12.2; Division III (fatigue) is 700.19–.72; Division IV (medevac) is 700.100–.135.

Guide: [TP 12881 CPAER, 7th edition, August 2026](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881). Item wording and headings verified. **E** and **D** marks verified against the guide page source retrieved 2026-12-13: essential items carry the plane icon (`fa-plane`), shaded items carry `bg-info` on the line or an enclosing block. All 855 TP 12881 items match (181 E, 303 D), as do all 605 TP 12880 items (221 E). The other seven guide pages carry neither mark.

Scope: TP 12881 L700 (22 items) and LMED (13 items). Three read-only reviewers took separate slices (L700 1–11, L700 12–22, LMED 1–13); one lead integrated; a separate reviewer checked every edit and status against the XML.

## Corrections

The reviewers found no wrong numeric limit or applicability in the existing notes; every gap below was missing meaning, fixed in this batch. The independent recheck caught one error introduced while fixing: a medevac line called 14 h the only maximum besides split, extension and reserve, omitting the 700.131 augmented-crew values (15/17/20 h). Corrected before commit, with the 700.02(5)(d) payment exception and nine wording points.

- **700.02.** The AOC note said "listed aerial work generally". It now lists the four aerial-work categories and the three exceptions: farmer dispersal, flight training unit sightseeing, and private operator management agreement.
- **700.12.** Marked as Division II.1, not a fatigue rule; separate Pebble token.
- **700.19 and Division III scope.** The commercial-operations table said "applicable commercial operations". It now states air operators and their crew, except 702 aerial work and medevac flights.
- **700.26.** No Division III note had the fatigue declaration and reporting duties. Added, including hours of work, which the medevac twin 700.102 omits.
- **700.27(2).** Flight time from other operations and the full time of augmented-crew flights count toward the limits. "Consecutive" added to every window.
- **700.28(5), (7), (8).** Added the acclimatization criteria (72 h, 96 h, or 24 h per hour of difference), the Canadian time zones and the standby FDP start.
- **700.40(2), (4).** Added the longer rest after duty 1 h or more past the maximum FDP, and advance notice. French cells now use "poste de repos approprié" and "base d'affectation", with a trap separating suitable accommodation from class 1/2/3 rest facilities.
- **700.01 and 101.01 definitions.** Added early, late and night duty, local night's rest, window of circadian low, on reserve, on standby and reserve duty period. Item 12 (700.41) depends on them.
- **700.43, 700.63, 700.64, 700.71.** Member consent and "immediately followed" wording (.43); extensions apply beyond the 700.28 or 700.60(1) maximum, and any 700.63 change is notified at FDP end (.63); the operator makes the split change with PIC agreement before the ground break (.64). Removed an unsourced claim about waiting time in the .64 row.
- **Medevac (Division IV).** All FDP variants listed, including 700.131 (not a guide item). Aircraft positioning flights (700.100(3)) separated from crew positioning; medevac flight definition added; "on call" defined as notice of 1 h or less; "not helicopter" for the 40 h limit; sole-crew and anyone-aware reporting duties; local time for 700.134. The earlier 40 h / 60 h correction was re-verified.
- **Delayed reporting.** 604.103 differs from 702.95 and 700.121: the private-operator rule also requires notice within 12 h before the original reporting time and at least 1 h before leaving the rest facility.
- **602.02–.03.** Fitness note now carries the operator duty, "not likely to be fit" and the drug-impairment threshold.

## Mapping

| Item | Status | Change |
| --- | --- | --- |
| L700/1 700.02 · D | C | Content added to the cited unit. |
| L700/2–4 700.12 / .19 / .20 · D | C | Wording. |
| L700/5 700.26 · D | P → C | Added Division III unit beside the general fitness note. |
| L700/6, 7, 11 700.27 / .28 / .40 · E D | C | Missing subsections added. Item 11 drops the extensions unit, which holds no 700.40 content. |
| L700/8 700.29 · D | C | Cites the hours-of-work unit that states the rule; drops the extensions unit. |
| L700/12 700.41 · D | C | Definitions added; the cited unit points to them. |
| L700/13–18, 21, 22 · D (15 E) | C | Wording. |
| L700/19 700.64 · D | P → C | Note now covers both subsections. |
| L700/20 700.70 · D | P → C | Adds `law-700-reserve`, which covers all ten subsections. |
| LMED/1–13 700.100–.134 · D (4–6, 8, 9 E) | C | Wording and definitions. |

Other guide items citing the edited units were traced (39 rows across TP 11919, 12880, 12881, 13524). Their statuses are unchanged; the edits add qualifiers and do not remove content they rely on. Totals: 2,110 items, 1,022 C / 668 P / 420 M.

## Open

- Resolved from [AC 700-047](https://tc.canada.ca/en/aviation/reference-centre/advisory-circulars/advisory-circular-ac-no-700-047), issue 05, 2024-06-28 (guidance, not regulation): 700.70(9) means no contact during 02:00–05:59 (§4.86); 700.42 "4 hours" means exactly 4 h, <4 h uses 700.40 (§4.43); 700.40(2) covers non-flight duty after the FDP, not positioning (§4.38, Appendix A); time waiting for a 700.64 split decision is not part of the break (§4.75, restored with its source); a multi-subpart AOC applies each subpart's rules per flight (§4.1); cargo with medical supplies or scheduled service to routine appointments is not medevac (§5.1).
- Division V FRMS exemptions and Division IV sections outside the guide (.131, .132, .135) are not covered.
