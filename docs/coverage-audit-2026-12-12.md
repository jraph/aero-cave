# Coverage audit — 2026-12-12

Scope: 615 live units from the generated Explorer at main `636b504`, and 2110 items in nine guides on PR #15. This is a complete structural inventory, with a first manual semantic correction pass; it is NOT a complete item-by-item source or regulatory validation. Official [TP 13524](https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examination-type-rating-two-crew-aeroplane-cruise-relief-pilot-iatra-tp-13524) checked for outline, including supplemental chart expectations and historical CAR references. Older guide coverage not re-transcribed from originals in this pass.

## Coverage after first remapping pass

| Guide | C | P | M | Items |
|---|---:|---:|---:|---:|
| tp11919 | 39 | 15 | 19 | 73 |
| tp12880 | 239 | 198 | 168 | 605 |
| tp13723 | 25 | 7 | 0 | 32 |
| tp12881 | 426 | 252 | 177 | 855 |
| tp13462 | 24 | 8 | 0 | 32 |
| tp219 | 16 | 6 | 2 | 24 |
| tp691 | 132 | 76 | 0 | 208 |
| tp9939 | 16 | 0 | 0 | 16 |
| tp13524 | 95 | 109 | 61 | 265 |

Totals: 1012 C / 671 P / 427 M (before: 989 / 668 / 453). 66 item mappings revised. All unit references resolved against the main snapshot; no duplicate item identifiers. Status is editorial, not correctness, current-law compliance or mastery. No new aviation rules added.

## Reviewed mapping changes

| Guide / group / item | Topic | Status | Added canonical IDs | Remaining gap |
|---|---|---|---|---|
| tp12880/LGEN/1 | 101.01 Interpretation (definitions) | P→P | `law-car-101-01-key-definitions` | Selected definitions, not the complete CAR 101.01 set. |
| tp12881/LGEN/1 | 101.01 Interpretation (definitions) | P→P | `law-car-101-01-key-definitions` | Selected definitions, not the complete CAR 101.01 set. |
| tp13524/LGEN/1 | 101.01 Definitions | P→P | `law-car-101-01-key-definitions` | Selected definitions, not the complete CAR 101.01 set. |
| tp12880/LASP/4 | 601.03 Transponder airspace | P→C | `law-transponder-airspace-car-601-03` | — |
| tp12881/LASP/4 | 601.03 Transponder airspace | P→C | `law-transponder-airspace-car-601-03` | — |
| tp12880/LASP/5 | 601.04 Class F restricted / advisory | P→C | `law-class-f-special-use-car-601-04` | — |
| tp12881/LASP/5 | 601.04 Class F special use airspace | P→C | `law-class-f-special-use-car-601-04` | — |
| tp12880/LASP/10 | 601.15 Forest fire restrictions | M→C | `law-forest-fire-601-15-17` | — |
| tp12881/LASP/11 | 601.15 Forest fire restrictions | M→C | `law-forest-fire-601-15-17` | — |
| tp12880/LOPS/8 | 602.08 Portable electronic devices | M→C | `law-ped-car-602-08` | — |
| tp12881/LOPS/10 | 602.08 Portable electronic devices | M→C | `law-ped-car-602-08` | — |
| tp12880/LEQP/3 | 602.60 Power-driven aircraft requirements | P→C | `law-602-60-operational-emergency-equipment` | — |
| tp12881/LEQP/3 | 602.60 Power-driven aircraft equipment | P→C | `law-602-60-operational-emergency-equipment` | — |
| tp12880/LFPL/5 | 602.74 Contents of a flight plan or itinerary | M→P | `law-ifr-flight-plan-contents-changes` | CFS contents reference and IFR route points; complete flight-plan and itinerary form fields needed. |
| tp12881/LFPL/5 | 602.74 Contents of a flight plan or itinerary | M→P | `law-ifr-flight-plan-contents-changes` | CFS contents reference and IFR route points; complete flight-plan and itinerary form fields needed. |
| tp12880/LFPL/7 | 602.76 Changes in the flight plan | C→P | `law-ifr-flight-plan-contents-changes` | IFR change thresholds and notification covered; VFR-specific change details need review. |
| tp12881/LFPL/7 | 602.76 Changes to the flight plan | C→P | `law-ifr-flight-plan-contents-changes` | IFR change thresholds and notification covered; VFR-specific change details need review. |
| tp13524/LFPL/6 | 602.76 Changes | C→P | `law-ifr-flight-plan-contents-changes` | IFR change thresholds and notification covered; VFR-specific change details need review. |
| tp691/GEN/7 | 602.31 Compliance with ATC instructions and clearances | P→C | `law-atc-clearances-instructions` | — |
| tp691/IFR/12 | 605.30 De-icing or anti-icing equipment | P→C | `law-605-06-equipment-serviceable-605-30-icing` | — |
| tp12881/L604/2 | 604.02 Application | P→C | — | — |
| tp13524/L604/2 | 604.02 Application | P→C | — | — |
| tp12880/HPSY/3 | Situational awareness | M→C | `agk-situational-awareness-cockpit-setup` | — |
| tp12881/HPSY/3 | Situational awareness | M→C | `agk-situational-awareness-cockpit-setup` | — |
| tp691/PSY/1 | Decision-making process | P→C | `agk-human-emergency`, `agk-situational-awareness-cockpit-setup`, `agk-workload-information-processing-tem-uas` | — |
| tp691/ATS/7 | Wake turbulence separation | P→C | `law-ats-surveillance-wake-rvsm` | — |
| tp12881/NOTH/1 | DME | P→C | `nav-ils-vortac-principles-com-4`, `nav-navigation-aids-adf-vor-dme-intercepts` | — |
| tp12880/NOTH/3 | ELT | M→C | `law-elt-car-605-38-40`, `sys-elt-emergency-equipment` | — |
| tp12881/NOTH/4 | ELT (radio aid) | M→C | `law-elt-car-605-38-40`, `sys-elt-emergency-equipment` | — |
| tp12880/OWB/1 | Datum, arm, moment | P→P | `fx-weight-balance-masse-centrage` | Moment, CG, shift and %MAC formulas present; define datum and MAC/LEMAC explicitly. |
| tp12881/OWB/1 | Datum, arm, moment, MAC | P→P | `fx-weight-balance-masse-centrage` | Moment, CG, shift and %MAC formulas present; define datum and MAC/LEMAC explicitly. |
| tp12881/AENG/12 | Turbine engines | P→P | — | Cycle, engine types, compressor stages/spools and N1/N2 covered; operating limitations, starts and turbine handling require expansion. |
| tp12881/HTEM/2 | TEM countermeasures | M→C | `agk-workload-information-processing-tem-uas` | — |
| tp12881/HTEM/1 | Threat and error sources | P→P | `agk-workload-information-processing-tem-uas` | Threat/error/UAS model and examples covered; systematic sources taxonomy needed. |
| tp12881/HTEM/4 | TEM, CRM and single-pilot resource management | M→P | `agk-workload-information-processing-tem-uas`, `ifr-human-factors-single-pilot-ifr` | TEM and single-pilot workload addressed; multi-crew CRM and explicit SRM framework need expansion. |
| tp691/RFP/8 | NOTAM: classifications and interpretation | P→P | `fx-notam-header-q-line-en-t-te-et-ligne-q`, `fx-common-notam-codes-codes-notam-courants` | Header, Q-line and selected codes covered; comprehensive NOTAM classification and worked decoding needed. |
| tp12880/SVC/3 | FSS and FIC | P→P | `fx-fir-fic` | Briefing, FIC locations and limited roles covered; FSS vs FIC service distinctions incomplete. |
| tp12881/LATS/2 | FSS and FIC | P→P | `fx-fir-fic` | Briefing, FIC locations and limited roles covered; FSS vs FIC service distinctions incomplete. |
| tp12881/SVC/4 | FSS and FIC | P→P | `fx-fir-fic` | Briefing, FIC locations and limited roles covered; FSS vs FIC service distinctions incomplete. |
| tp691/ATS/2 | FSS / FIC | P→P | `fx-fir-fic` | Briefing, FIC locations and limited roles covered; FSS vs FIC service distinctions incomplete. |
| tp11919/S3/7 | Contacting FSS / FIC | P→P | `fx-fir-fic` | Services and locations identified; contact methods and FSS/FIC distinction need review. |
| tp13524/SVC/1 | FIC | P→P | `fx-fir-fic` | Briefing and FIC locations covered; complete services and access methods needed. |
| tp13524/LHIGH/3 | Mach/TAS changes | M→C | `law-ifr-flight-plan-contents-changes` | — |
| tp13524/ELT/1 | Testing | M→C | `law-elt-car-605-38-40` | — |
| tp13524/ELT/2 | Downed-aircraft procedures | M→P | `sys-elt-emergency-equipment`, `law-over-water-survival-survol-de-l-eau-survie` | Post-forced-landing essentials covered; comprehensive downed-aircraft/SAR procedures needed. |
| tp13524/NAVSYS/10 | VASIS/PAPI | M→P | `plate-lighting-runway-visual-aids`, `abbr-lighting-navigation-balisage-et-navigation` | Systems named and approach context given; colour patterns, guidance and limitations missing. |
| tp13524/PEQ/3 | Visibility, eye reference position and seat | M→C | `agk-situational-awareness-cockpit-setup` | — |
| tp13524/PSY/2 | Situational awareness | P→P | `agk-situational-awareness-cockpit-setup` | Perceive-understand-project and cockpit setup covered; multi-crew SA examples needed. |
| tp13524/CALC/6 | Weight and balance / load adjustment | P→P | `fx-weight-balance-masse-centrage` | CG, shift and %MAC formulas present; transport loading chart and explicit MAC/LEMAC definitions needed. |
| tp13524/CHART/1 | Weight and balance / weight shift | P→P | `fx-weight-balance-masse-centrage` | Weight shift and %MAC equations present; worked transport loading charts needed. |
| tp13524/CALC/7 | Fuel requirements, fuel load, zero-fuel weight | P→P | `law-604-checklist-aom-flight-data-sheet`, `agk-weight-balance` | Fuel burn and load planning fields present; transport fuel requirements and MZFW calculation needed. |
| tp13524/L7OPS/1 | 703.65 / 704.64 / 705.70 Weather radar | P→P | `wx-thunderstorm-types-lightning-detection` | 703/704 equipment rule covered; 705 applicability needs source check. |
| tp13524/L7OPS/3 | 703.69 / 704.68 / 705.75 Shoulder harnesses | M→P | `law-703-equipment-single-pilot-imc-harness` | 703 covered; 704/705 requirements need source verification. |
| tp13524/L7OPS/4 | 703.26 / 704.22 / 705.30 Simulated emergencies | M→P | `law-703-flight-operations` | 703 rule covered; 704/705 requirements need source verification. |
| tp13524/NAVSYS/2 | ADF | P→P | `nav-radio-propagation-vor-ndb-principles`, `nav-navigation-aids-adf-vor-dme-intercepts`, `ifr-navigation-aid-checks` | Principles, errors and bearing calculations present; equipment-specific interpretation and tuning exercises needed. |
| tp13524/NAVSYS/3 | VOR | P→P | `nav-radio-propagation-vor-ndb-principles`, `nav-navigation-aids-adf-vor-dme-intercepts` | Principles, range and interpretation present; complete equipment limitations and operational examples needed. |
| tp13524/RPT/5 | PIREP/AIREP | P→P | `wxp-airmet-sigmet-pirep` | PIREP codes and urgency covered; AIREP specifics needed. |
| tp13524/RAD/1 | Airborne weather radar | P→P | `wx-thunderstorm-types-lightning-detection` | Precipitation returns, attenuation and storm avoidance covered; tilt, gain, shadowing and mode limitations needed. |
| tp13524/WING/1 | Wingtip vortices | P→C | `agk-wing-design-devices-control-balance`, `agk-aerodynamics-lift-drag-equilibrium` | — |
| tp13524/L700/1 | 700.15 Flight time | M→P | `law-flight-time-fdt-fdp-temps-de-vol-service` | Historical guide number; current flight-time limits addressed in existing notes. Verify operator applicability and current provision; not a claim of historical section equivalence. |
| tp13524/L700/2 | 700.16 Duty and rest | M→P | `law-flight-time-fdt-fdp-temps-de-vol-service`, `law-fdp-extensions-split-unforeseen-car-604-vs-700-d` | Historical guide number; current FDP and rest addressed in existing notes. Verify operator applicability and current provision; not a claim of historical section equivalence. |
| tp13524/L700/3 | 700.17 Unforeseen circumstances | M→P | `law-fdp-extensions-split-unforeseen-car-604-vs-700-d` | Historical guide number; current unforeseen extensions addressed in existing notes. Verify operator applicability and current provision; not a claim of historical section equivalence. |
| tp13524/L700/4 | 700.18 Delayed reporting | M→P | `law-700-delayed-reporting-standby-controlled-rest` | Historical guide number; current delayed reporting addressed in existing notes. Verify operator applicability and current provision; not a claim of historical section equivalence. |
| tp13524/L700/6 | 700.20 Positioning | M→P | `law-700-disruptive-schedules-time-zones-positioning-nights` | Historical guide number; current positioning rest addressed in existing notes. Verify operator applicability and current provision; not a claim of historical section equivalence. |
| tp13524/L700/7 | 700.21 Reserve | M→P | `law-700-delayed-reporting-standby-controlled-rest`, `law-fdp-extensions-split-unforeseen-car-604-vs-700-d` | Historical guide number; partial current standby/reserve distinctions addressed in existing notes. Verify operator applicability and current provision; not a claim of historical section equivalence. |
| tp13524/L700/9 | 700.23 Controlled rest | M→P | `law-700-delayed-reporting-standby-controlled-rest` | Historical guide number; current controlled rest addressed in existing notes. Verify operator applicability and current provision; not a claim of historical section equivalence. |

## Uncited knowledge units after pass

- `wx-met` — MET (kb/met/go-no-go-weather-decisions.md)
- `wx-trend` — Weather trend logic (kb/met/weather-products.md)
- `plate-faf-fap` — FAF / FAP (kb/ifr/approaches.md)
- `plate-timing` — Timing (kb/ifr/approaches.md)
- `plate-title-block` — Title block (kb/ifr/cap-plates-publications.md)
- `plate-required-equipment-approval` — Required equipment / approval (kb/ifr/cap-plates-publications.md)
- `plate-plan-view` — Plan view (kb/ifr/cap-plates-publications.md)
- `plate-msa-safe-altitude-terrain` — MSA / Safe altitude / terrain (kb/ifr/cap-plates-publications.md)
- `plate-notes-block` — Notes block (kb/ifr/cap-plates-publications.md)
- `plate-minima-box-scan` — Minima box scan (kb/ifr/minima-visual-reference.md)
- `plate-map-identification` — MAP identification (kb/ifr/missed-approach-circling.md)
- `ifr-simulated-ifr-flight-workflow` — Simulated IFR flight workflow (kb/ifr/planning-fuel.md)
- `ref-source-authority-c04` — Sources of authority (kb/law/air-law-procedures.md)
- `law-ifr-general` — IFR general (kb/law/airspace-vfr-minima-cruising-altitudes.md)
- `law-flight-authorities-car-507` — Flight authorities — CAR 507 (kb/law/airworthiness-documents-maintenance.md)
- `q17-licence-type-licence-type` — Licence → type requirements / Exigences licence → type (kb/law/licences-medicals-privileges.md)
- `ref-source-rating-frame-c13` — ME rating frame (kb/me/me-training-systems-flight-test.md)
- `me-drag-hierarchy` — Drag hierarchy (kb/me/vmc-asymmetric-thrust-critical-engine.md)

Uncited does not mean irrelevant or redundant. Plate-specific notes may support a broader mapped unit; source/memory/procedure/aircraft notes have independent roles. Review each rather than delete it. All 615 units and all guide items are in scope of the repeatable audit. See `python3 explorer/audit_coverage.py --json` for every item, candidate links, unit backlinks and duplicate candidates; candidates are not assertions of equivalence.

## Pending semantic review

- Review every remaining P/M item against the original guide and candidate notes, including all current and historical legal scopes; review C items for stale/incomplete coverage too. Do not copy status across licence levels solely because labels match.
- Prioritize mappings for %MAC (formula already exists, definitions and chart still missing), high-level airspace, ETP/SGR, transport performance, CRM and turbine systems. Verify IATRA outline and item grouping against both official languages. Preserve guide-specific numbering and mark provenance.
- Check old air-law/fatigue numbering against current CAR before adding rules. Link modern subject coverage as partial with explicit historic scope, not as proof of old section equivalence.
- Rebuild generated index and run tests before merge; audit reports are generated, not a second knowledge store.

## Second mapping pass — 13 December 2026

Reviewed the 27 P/M items returned by exact-label and explicit-section candidate scan; selected 19 item mapping revisions, including 3 upgrades to C. Rejected mere co-occurrences (including historical/current CAR number collisions), and retained applicable gaps. The candidate scan is not exhaustive semantic retrieval. English TP 13524 official HTML outline checked against the draft: all nine subject areas and chart expectations represented; exact French labels and current-law validation still pending. Source: Transport Canada, TP 13524, third edition, revised October 2014, https://tc.canada.ca/en/aviation/publications/study-reference-guide-written-examination-type-rating-two-crew-aeroplane-cruise-relief-pilot-iatra-tp-13524 .

| Item | Topic | Status | Added IDs | Gap |
|---|---|---|---|---|
| tp12880/LOPS/23 | 602.26 Parachute descents | M→C | `law-special-flight-operations-603` | — |
| tp12881/LOPS/25 | 602.26 Parachute descents | M→C | `law-special-flight-operations-603` | — |
| tp12881/TAER/5 | Wingtip vortices | P→C | `agk-wing-design-devices-control-balance`, `agk-aerodynamics-lift-drag-equilibrium` | — |
| tp12880/LLIC/2 | 401.03 Requirement to hold a permit, licence or rating | P→P | `ifr-air-law-ifr-privileges` | Licence/rating and validity stack covered; complete 401.03 applicability and foreign licence validation need review. |
| tp691/LIC/2 | 401.03 Requirement to hold a permit, licence or rating | P→P | `law-licence-validity-stack` | Licence/rating validity stack covered; full 401.03 applicability and foreign licence validation need review. |
| tp12881/L604/25 | 604.143 Crew qualifications and training | P→P | `law-acft-type-ratings-hp-two-crew-iatra-ppc-oct-2026` | Crew qualifications and checks covered in seat/type context; complete 604.143 training and exceptions need review. |
| tp13524/L604/26 | 604.143 Qualifications and training | P→P | `law-acft-type-ratings-hp-two-crew-iatra-ppc-oct-2026` | Crew qualifications and checks covered in seat/type context; complete 604.143 training and exceptions need review. |
| tp12881/L703/25 | 703.88 Crew qualifications | P→P | `q17-recency-clocks-horloges-de-r-cence` | Crew qualifications and 90-day recency covered; complete 703.88 conditions and alternatives need review. |
| tp219/ME9/1 | Steep turns | P→P | `agk-load-factor-accelerated-stall` | General steep-turn handling and load-factor theory present; multi-engine-specific flight-test criteria need coverage. |
| tp691/IFR/1 | 602.121 General requirements | P→P | `law-ifr-general` | General IFR prerequisites present; full CAR 602.121 scope and exceptions require review. |
| tp691/IFR/2 | 602.122 Alternate aerodrome requirements | P→P | `law-ifr-general` | Alternate-rule framework present; complete applicability and no-alternate conditions need review. |
| tp691/ADR/2 | 602.97 VFR and IFR operations at uncontrolled aerodromes in an MF area | P→P | `law-aerodrome-mf-operations` | MF/ATF distinction and governing section range present; mandatory reports need expansion. |
| tp691/ADR/3 | 602.104 IFR reporting when approaching / landing at an uncontrolled aerodrome | P→P | `law-aerodrome-mf-operations` | MF reporting framework present; required IFR report points and times need expansion. |
| tp13524/LADR/4 | 602.104 IFR reports at uncontrolled aerodromes | P→P | `law-aerodrome-mf-operations` | MF reporting framework present; required IFR report points and times need expansion. |
| tp691/WXF/4 | Temperature | P→P | `calc-temperature` | Temperature unit conversions present; use TP 12881 meteorology map for remaining temperature topics. |
| tp12880/LGEN/1 | 101.01 Interpretation (definitions) | P→P | `ifr-approach-types` | Selected CAR definitions including approach categories; not complete section. |
| tp12881/LGEN/1 | 101.01 Interpretation (definitions) | P→P | `ifr-approach-types` | Selected CAR definitions including approach categories; not complete section. |
| tp13524/LGEN/1 | 101.01 Definitions | P→P | `ifr-approach-types` | Selected CAR definitions including approach categories; not complete section. |
| tp691/LIC/1 | 101.01 Interpretation (definitions) | P→P | `ifr-approach-types`, `law-night-definition` | Selected CAR definitions including approach categories; not complete section. |

Revised totals: 1015 C / 670 P / 425 M. The first-pass table above is retained as historical evidence. CI workflow proposed for actual source build, tests and generated artifact; status must be checked, not presumed.

## Hosted build — 13 December 2026

GitHub Actions [push run 49070874208](https://github.com/jraph/aero-cave/actions/runs/49070874208) at `a0670fb`: build, structural audit, full JSON coverage audit, 3 Python tests and 12 Node tests succeeded. The committed-index gate correctly failed because the old generated file was stale. The exact runner-produced payload and build stamp were recovered from the diff, checked against the template and prior index, then committed together with the cache version bump. Final clean run is required.
