# M2 batch 5 — ATC compliance and readbacks

Base `c5a7412`. Refs #17 and #35. Reviewed 2026-12-13.

## Verified authority and scope

The local Aviation project mirror exposes the CAR PDF. The project XML is unavailable here. Compared Justice Canada XML consolidated 2026-11-29, [English](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml). The XML incorporates SOR/2025-226 s. 5. The Gazette published the instrument on 2025-11-19. Subsection 26(2) brings s. 5 into force on the first anniversary, 2026-11-19. An older section HTML snapshot showed the preceding text. [Gazette instrument and commencement](https://gazette.gc.ca/rp-pr/p2/2025/2025-11-19/html/sor-dors226-eng.html)

- **602.31(1)(a)–(b).** The previous note grouped instructions with accepted clearances. The revised note distinguishes receipt and acknowledgment of an instruction from receipt and acceptance of a clearance.
- **602.31(1)(b)–(d), (2), (2.1).** Covered IFR and VFR clearance readback, the two IFR exceptions, runway hold-short and other ATS readback requirements, the non-oral electronic acknowledgment exception, and the initial-contact ATIS identifier. The non-ATIS source condition qualifies the runway, altimeter and transponder information. The separate hold-short instruction requirement still applies.
- **602.31(3)–(4).** Added the collision-avoidance deviation scope, prompt notice after starting the manoeuvre, and immediate return to the last applicable clearance or instruction after completion.
- **Practical PSTAR distinction.** The note now distinguishes declining an unacceptable clearance and stating intentions from handling a clearance already accepted and then found unworkable. [TP 11919 §10](https://tc.canada.ca/en/aviation/publications/student-pilot-permit-private-pilot-licence-foreign-military-applicants-aviation-regulations-tp-11919)

## Mapping and graph trace

**E** is essential. **D** is commercial depth. **Law** is `law-atc-clearances-instructions` with concept `law-atc`. **IFR** is `ifr-clearance-readback` with primary concept `ifr-enr` and additional concept `law-atc`. The general note owns the regulatory rule. The IFR note retains clearance handling and points to the rule.

| Guide item | Status and mark | Syllabus concept | Disposition |
| --- | --- | --- | --- |
| TP 12880 LOPS/26 | C · E | law-oprules | Law. Corrected scope, readbacks and deviation rule. |
| TP 12881 LOPS/29 | C | law-oprules | Law. Same provision and scope. |
| TP 691 GEN/7 | C | law-oprules | Law + IFR. Rule and IFR handling. |
| TP 13524 LOPS/9 | C | law-oprules | Law. Same provision and scope. |
| TP 11919 S10/1 | C | law-atc | Law. Instructions and clearances distinguished. |
| TP 11919 S10/2 | P → C | law-atc | Law. Verified and added the unacceptable-clearance response. |
| TP 12880 LATS/4 | C · E | law-atc | Law. ATC instructions and clearances covered. |
| TP 12881 LATS/5 | C · D | law-atc | Law. Updated rule and readback coverage. |
| TP 691 ATS/3 | C | law-atc | Add Law beside IFR so the assessed regulation is directly linked. |
| TP 691 ATS/4 | P | law-atc | IFR. Broader communication procedure gap remains. |
| TP 691 ENR/2 | P | ifr-enr | IFR. Clearance-limit procedure gap remains. |
| TP 9939 I3/1 | C | ifr-enr | IFR plus existing clearance procedures. Flight-test performance outside this review. |
| TP 13524 LATS/4 | C | law-atc | Law. Existing mapping fits clearance topic. |

Source guides for the four direct rows: [PPAER TP 12880](https://tc.canada.ca/node/28784), [CPAER TP 12881](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examinations-commercial-pilot-licence-aeroplane-tp-12881), [INRAT TP 691](https://tc.canada.ca/en/aviation/publications/tp-691e-study-reference-guide-written-examinations-instrument-rating-aeroplane-helicopter), and [IATRA TP 13524](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examination-type-rating-two-crew-aeroplane-cruise-relief-pilot-iatra-tp-13524).

Rendered badge scope: Law gives PPL essential, CPL, IR and IATRA. IFR gives IR. The coverage audit and local Edge check traced all thirteen rows to their expected units. No guide marks or unit identities changed. Other #17 topics remain open.
