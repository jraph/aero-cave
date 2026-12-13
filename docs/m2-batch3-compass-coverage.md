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

Ten mappings or gap descriptions changed. Totals after rebuild are 618 live units and 2,110 syllabus items (1,018 C / 672 P / 420 M). Remaining essential items, commercial-depth items and flight-test mappings are tracked in #17.

## Original #16 audit reconciliation

The [batch 1 review](m2-review-2026-12-13.md#16--uncited-knowledge-and-duplicate-candidates) records 17 uncited knowledge units at the baseline. An eighteenth unit in the older audit, `law-ifr-general`, already had a syllabus citation at that baseline. Eleven of the 17 gained guide links. The audit still returns the same six intentionally standalone or provisional units: `law-flight-authorities-car-507`, `me-drag-hierarchy`, `q17-licence-type-licence-type`, `ref-source-authority-c04`, `ref-source-rating-frame-c13`, and `wx-met`.

The two exact-match candidates are the same ones adjudicated in batch 1. Keep the repeated source-review warning and keep separate CAR 702 and 703 units for their distinct applicability. Regulatory verification of details in those units remains separate from duplicate adjudication.
