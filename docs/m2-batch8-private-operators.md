# M2 batch 8 — private operators (CAR 604), CPAER and IATRA

Base `ac737a5` (after batches 6 and 7). Refs #17 and #47. Reviewed 2026-12-13.

## Authority and scope

Justice Canada XML consolidated 2026-11-29, [English](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml).

Cross-guide scope: [TP 12881](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881) L604 (27 items) and [TP 13524](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examination-type-rating-two-crew-aeroplane-cruise-relief-pilot-iatra-tp-13524) L604 (28 items), judged together against the same notes. Other items citing these notes got an impact check only. Method: one evidence packet, one deviation-only reviewer, lead integration, recheck of the diff.

## Corrections

- **Status errors.** 604.101 was P with a gap note describing the 15 h rule, which is 604.99(1)(b); no note treated 604.101 (augmented crew: 17 h with a relief seat, 20 h with a bunk). 604.105 was P in both guides but no note treated it. Both added.
- **604.98.** Flight time counts all flights under 604, Part IV and Part VII; operator shall not assign, member shall not accept; 604.101 extended FDP counts the whole flight or series.
- **604.139.** "1st day of the month after: 37th month" could be read one month late; now "1st day of the Nth month after the month completed".
- **604.85 passenger briefing.** Items cited the 602.89 note, but 604.85 applies despite 602.89. Added the private-operator briefing, its two no-briefing cases, individual and disembarking briefings.
- **604.143.** Added PIC and SIC qualification and training requirements, competency-check prerequisites and check-pilot criteria.
- **604.28.** Added: after an instrument approach, the PIC checks runway condition and wind immediately before landing.
- **604.81.** Reserved since SOR/2015-127; the IATRA item now points to the flight attendant rule in 604.221.
- **Wording:** 604.37 noise levels, 604.83 remaining fuelling conditions and the 3 m safety zone, 604.99(2)–(3), 604.106 duties before rest.

## Mapping

Totals after this batch: 2,110 items, 1,038 C / 654 P / 418 M.

TP 12881: 604.85, .101, .105, .143 P → C; 604.03 also cites the crew matrix that states the prohibition. TP 13524: 604.28 and .81 M → C, 604.85, .105, .143 P → C. All 55 items C. Other items citing these notes (602.89, 602.06, 700.x, 702.65, 703.x) keep their status: their text is unchanged.

## Recheck

No wrong rule. Three Medium points fixed before commit: 604.178 training is required of a PIC only if applicable; the 604.221 certification-demonstration rule (ratio + excess) and the precedence of the 13–19 passenger exemption; the pilot examiner must be authorized for IR flight tests. Seven wording points also applied.

## Open

- 604.105 "in excess of the flight duty period referred to in 604.99(1)(a) and (b)": the limit or the actual FDP. The note keeps the CAR wording.
- TP 13524 still lists 604.81, reserved since 2015; the item is mapped to 604.221.
- The type-rating note says "604 certificate holder … PPC or PCC under 604.143"; 604 issues a registration document, and "PCC" may mean CC. Needs a check against STD 421.40.
