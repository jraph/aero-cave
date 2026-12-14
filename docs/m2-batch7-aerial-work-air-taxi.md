# M2 batch 7 — CPL aerial work and air taxi (CAR 702, 703, 706)

Base `445ff14` (after batch 6). Refs #17 and #47. Reviewed 2026-12-13.

## Authority and scope

Justice Canada XML consolidated 2026-11-29, [English](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml). Guide: [TP 12881, 7th edition, August 2026](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881); E and D marks verified against the page source.

Scope: TP 12881 L702 (26 items) and L703 (33 items, including 706.02–.11). Method: scripted evidence packets (items, CAR text EN/FR, cited note text, backlinks); two read-only reviewers reporting deviations only; one lead integrating; separate recheck of the diff. Genuinely ambiguous points are recorded below, not researched.

## Corrections

- **703.88 crew qualifications (wrong rule in the crew matrix).** The multi-engine row applied the 15 h PIC minimum to helicopters (CAR: 5 h; 15 h is multi-engine aeroplane only). The single-engine row gave every PIC a competency check; single-engine helicopter PICs need a PPC. Added a full 703.88 unit: recency by type or category and class, check by seat, chief-pilot exemption, aeroplane grouping, night VFR IR trigger (any non-flight-crew person), 5/15 h with the 50 % reduction, and the AOC waiver limited to (1)(b)–(d).
- **Missing 703 rules added:** application (703.01), fuel (703.20, IFR descent and diversion; helicopter night VFR), VFR OTT authorization (703.33), passenger briefing (703.39), multi-engine IMC equipment with passengers (703.64(1)), maintenance control system (706.01–.02).
- **Over-water test (702.20, 703.23).** "Gliding reach" replaced by the CAR test: reach shore after an engine failure.
- **702 qualifiers:** night with non-crew (non-parachutists path), 702.65 crew qualifications with the chief-pilot limit, training for personnel assigned duties on board, manual copies in the aircraft replace crew copies only, SOPs part of the AOM, AOC alternative for time free not available to on-call crew.
- **703 wording:** operating instructions, icing (no one may authorize, take off or continue), manual recipient duties.

## Mapping

All 59 items are now C. Moved P → C: L702/15, L703/1, /7, /16, /19, /25, /30. L703/21 (703.64) stayed C but now cites the unit that states 703.64(1). Backlinks traced (56 other items); the shared crew matrix and recency rows changed only for 703, so no other status changes. Totals after batch 6: 2,110 items, 1,029 C / 661 P / 420 M.

## Recheck

The diff recheck found no wrong rule. Two Medium points were fixed before commit: the 703.20 note had added an "after engine failure" trigger the CAR does not state, and a French crew-matrix cell dropped "de conduite" and "de la classe". Six wording points also applied.

## Open

- 703.20: "single-engined service ceiling" is undefined in the CARs; the note keeps the CAR wording.
- 702.93(2): "minimum rest period required by this Subpart" has no figure in 702; not traced to the Standard.
- 702.17: "miles" without a unit is read as statute miles, consistent with 602.115.
- 703.33: the note says the Part VI VFR OTT rule (602.116) also applies; 703.33 itself does not say so.
- CASS 723 figures in the night VFR and single-pilot IFR notes were not checked in this batch.
