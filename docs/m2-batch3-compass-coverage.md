# M2 batch 3 — Magnetic compass coverage

Base [27ad0d8](https://github.com/jraph/aero-cave/commit/27ad0d881b12444c70dbe4bbdcae6527e8418838). Refs #16, #17 and #35.

## Guide and source scope

Reviewed the Flight Instruments → Magnetic Compass groups in the English [TP 12880, sixth edition, May 2025](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-private-pilot-licence-aeroplane-tp-12880) and [TP 12881, seventh edition, August 2026](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881) on 2026-12-13. Checked all six PPAER and eleven CPAER items against Transport Canada wording and the existing [canonical compass units and Pebble](../kb/nav/headings-true-magnetic-compass.md). The PPAER HTML marks items 2 and 3 essential. The CPAER HTML compass group carries neither the essential icon nor commercial-depth shading. Guide markers and numbering are preserved. French guide comparison remains #22.

This is a mapping review. C means the current notes cover the guide topic. Instrument serviceability, aircraft-specific checks and the underlying technical references remain outside this batch.

## Item decisions

| PPAER ICMP | CPAER ICMP | Coverage decision |
| --- | --- | --- |
| 1 | 1 | M → C. The instrument note already explains magnetic alignment, the float and damping. |
| 2 · essential | 2 | P. The note describes how dip varies with location. The connection between dip and indication errors needs a fuller explanation. |
| 3 · essential | 8 | C. The instrument note covers turning, acceleration and deceleration errors with heading and hemisphere qualifiers. |
| 4 | 6 | C. Add the instrument note for the causes of deviation alongside the heading conversion. |
| 5 | 7 | P. Link the treatment of deviation and the reference to the correction card. Add a worked example of reading and applying card entries in a future content batch. |
| 6 | 9 | M. A systematic serviceability check is missing. |
| | 3 | C. The heading note covers magnetic variation and the true-to-magnetic conversion. |
| | 4 | M → P. Existing notes cover common disturbances. A practical interference check is missing. |
| | 5 | P → C. Link directly to the instrument note, which gives stable reading conditions and settling time. |
| | 10 | M. The instrument note mentions a compass swing. The basic method and frequency still need source verification. |
| | 11 | M. The notes cover reading technique. A ground and in-flight heading check procedure is missing. |

Ten compass mappings or gap descriptions changed. The follow-up below brings the batch total to 619 live units and 2,110 syllabus items (1,021 C / 669 P / 420 M). Remaining essential items, commercial-depth items and flight-test mappings are tracked in #17.

## Original #16 audit reconciliation

The [batch 1 review](m2-review-2026-12-13.md#16--uncited-knowledge-and-duplicate-candidates) records 17 uncited knowledge units at the baseline. An eighteenth unit in the older audit, `law-ifr-general`, already had a syllabus citation at that baseline. Eleven of the 17 gained guide links. The audit still returns the same six intentionally standalone or provisional units: `law-flight-authorities-car-507`, `me-drag-hierarchy`, `q17-licence-type-licence-type`, `ref-source-authority-c04`, `ref-source-rating-frame-c13`, and `wx-met`.

The two exact-match candidates are the same ones adjudicated in batch 1. Keep the repeated source-review warning and keep separate CAR 702 and 703 units for their distinct applicability. Regulatory verification of details in those units remains separate from duplicate adjudication.


## Follow-up — CAR 602.32 airspeed limitations

**Verified source scope, 2026-12-13.** Compared CAR 602.32(1)–(3) in the government section HTML and Justice Canada's [English XML](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French XML](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml), consolidated 2026-11-29. Cross-checked the cited section in [TP 12880](https://tc.canada.ca/node/28784), [TP 12881](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881) and [TP 13524](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examination-type-rating-two-crew-aeroplane-cruise-relief-pilot-iatra-tp-13524), using the editions tracked in the syllabus. [CAR 602.32](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-602.32.html)

**Mapping decision.** TP 12880/LOPS/27, TP 12881/LOPS/30 (essential), and TP 13524/LOPS/10 previously linked only to C150M POH limitations. Each now links to `law-airspeed-limitations-car-602-32` and moves P → C. The [canonical note and Pebble](../kb/law/general-operating-rules.md#airspeed-limitations--car-60232) cover both indicated-airspeed thresholds, the controlled-aerodrome clearance qualifier, the special aviation event certificate, and minimum safe speed for the flight configuration. The C150M note remains the source for that aircraft's own limitations. The remaining LOPS items are outside this review.


## Follow-up — Instrument approach types badge

**Verified guide scope, 2026-12-13.** PPAER TP 12880 (May 2025) and CPAER TP 12881 (August 2026) both list CAR 101.01 under general interpretation. Both also refer to definitions as needed in their air-law examination scope. [TP 12880](https://tc.canada.ca/node/28784) · [TP 12881](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881)

**Mapping decision.** The broad CAR 101.01 mappings in TP 12880/LGEN/1, TP 12881/LGEN/1, TP 13524/LGEN/1 and TP 691/LIC/1 previously linked an entire instrument-approach table because it includes selected definitions. The Explorer derives level badges from those links. Keep these four items Partial and linked to the general definitions and night units. Keep the three direct TP 691/APP/10–12 references to `ifr-approach-types`, which now displays IR. The note and its source verification flags were unaffected.
