# M2 batch 9 — licensing, medical, registration and maintenance (cross-guide)

Base `302495c`. Refs #17 and #47. Reviewed 2026-12-28.

## Authority and scope

Justice Canada XML consolidated 2026-11-29, [English](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml). E and D marks verified against guide page source.

Cross-guide scope, 83 items: licensing and medical — TP 11919 S8, TP 12880 LLIC, TP 12881 LLIC, TP 691 LIC, TP 13524 LGEN (44); registration and maintenance — TP 12880 and TP 12881 LREG and LMNT (39). Related physiology items in TP 12880, 12881 and 13524 were updated where they cite the new notes. Method: evidence packets; two agents each reviewing and integrating one slice; lead applying the syllabus; independent recheck of the whole diff against the CAR.

## Corrections

**Wrong rules fixed**
- **606.02 insurance.** The documents note said proof of liability insurance is "not a universal carry rule"; 606.02(9) requires it on board (balloon: immediately available). New unit `law-liability-insurance-606-02` with scope, passenger and public-liability minimums by maximum permissible take-off weight, and exclusions.
- **605.88 abnormal occurrence.** The note implied only an authorized person may inspect; the PIC may inspect when no disassembly is involved.
- **605.03 flight authority.** "Normally carried" → carried on board, with the specific-purpose permit and balloon exceptions.
- **401.48 IR validity.** Repealed (SOR/2019-119): no IR validity period; privileges depend on 401.05(3)–(3.2) recency plus licence, medical and general recency. TP 691 item relabelled.
- **Student pilot permit medical.** 60 months at any age, Category 1, 3 or 4 (404.04(6), 404.10(4)).

**Missing content added**
- Maintenance and records: 605.84 ADs and airworthiness limitations, 605.85 maintenance release and test flight, 605.86 schedule required for all aircraft (approval is not), 605.92 component records optional and fleet W&B exception, 605.93 entries and corrections (was marked covered with no content), 605.94 one-year journey log retention and series entries, 605.95 balloon, 606.01 weapons.
- Registration: 202.01 marks, 202.13, 202.15 owner qualifications, 202.17 registration kinds and criteria, 202.26 scope, 202.35(3) custody and control, 202.36 interim certificate, 202.57 cancellation; new unit `law-leasing-203` (203.02–.03). Two unsourced claims removed.
- Licensing and medical: 401.03–.04, 401.08 personal log, 401.05 12-month flight review window and "wholly or partly by night", 401.26 and 401.28 PPL privileges with employer, volunteer and farmer cases, 401.44 VFR OTT rating holders, 404.03/.04/.18 validity, renewal and 60-day extension, 404.06, 404.10 categories; 602.116 VFR OTT destination-forecast conditions.

## Recheck

No wrong number, amount, weight band or time limit. Three Medium points fixed before commit: IR privileges overstated as lapsing "only" through recency; the 606.02 balloon cases are fare-paying-passenger balloons only; medical declaration allowed only for listed permits. Five Low wording points applied.

## Mapping

42 items move to C. Items resting on the new physiology note (`agk-aeromedical-ears-hypervent-fatigue-meds`) stay P: its wording has not been compared with TC AIM AIR 3. Totals: 2,110 items, 1,077 C / 633 P / 400 M.

## Open

- TC AIM AIR 3: tc.canada.ca now returns a bot "Security Check" page to scripted requests, so the physiology note and medical waiting periods (blood donation, anaesthetics) remain unverified.
- Standard 421.46 (IR groups) and Standard 625 Appendix G not checked.
- 602.116(d) measures the 3,000 ft layer limit from the planned flight altitude in both languages; kept as written.
- 400.01 and 101.01 definition items remain P.
