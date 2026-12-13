# M2 — Fatigue rest facilities and applicability

Review 2026-12-13 · #18 · baseline [6e49a02](https://github.com/jraph/aero-cave/commit/6e49a02d8cf6fbc3a30554c586b645e732ff7637). Follow-up to the [batch 2 fatigue review](m2-batch2-review.md).

## Verified scope and sources

Compared Justice Canada [English XML](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/eng/regulations/SOR-96-433.xml) and [French XML](https://github.com/justicecanada/laws-lois-xml/blob/37bd482b1bbcff2da542853f6b14c7cf5b6f836f/fra/reglements/DORS-96-433.xml), consolidated 2026-11-29 with root last-amendment date 2026-11-19. Reviewed CAR 700.01, 700.19, 700.60, 700.70, 700.100, 700.134 and the 702.91 monitoring provision. Compared Transport Canada AC/CI 700-047, issue 05 (effective 2024-06-28), §§4.1, 4.60, 4.63–4.64, 4.84–4.87 and 5.1. The circular is guidance. [AC in English](https://tc.canada.ca/en/aviation/reference-centre/advisory-circulars/advisory-circular-ac-no-700-047) · [CI in French](https://tc.canada.ca/fr/aviation/centre-reference/circulaires-information/circulaire-information-ci-no-700-047)

| CAR 700.01 rest facility | Criteria for the source review |
| --- | --- |
| Class 1 · poste de repos de classe 1 | Bunk or horizontal surface, separate from both the flight deck and passenger cabin, with temperature and light controls and minimal noise and disturbance. |
| Class 2 · poste de repos de classe 2 | Seat permitting horizontal sleep. Passenger separation reduces light and sound, portable oxygen is available, and passenger and crew disturbances are minimized. |
| Class 3 · poste de repos de classe 3 | Seat reclines at least 40° measured from vertical, with support for both legs and feet. |

- **Scope.** 700.19(1) excludes Subpart 702 operations and medical evacuation flights from Division III. 700.100 applies Division IV to medevac, includes aircraft positioning before or after the medevac flight, and separately excludes 702. 702.91 is part of the distinct aerial-work regime. AC 700-047 addresses 703/704/705 certificate holders and §4.1 identifies the applicable subpart per flight for operators with multiple subparts.
- **Use of the classes.** The augmentation table in 700.60(1) pairs crew count and facility class. Both apply to the assignment, alongside the restrictions in 700.60(2)–(7). The increased reserve duty limits in 700.70(8) use class 1 or 2, depending on the row. 700.01 measures reserve duty from availability to report until the end of the flight duty period. 700.70(10) separately limits the flight duty period.
- **Review targets.** Existing units `law-700-ped-scope-records-home-base-meals`, `law-700-augmented-crew`, `law-700-reserve` and `law-700-medevac-scope-flight-time-fdp` are in the [fatigue concept](../kb/law/fatigue-700.md). TP 13524 L700/7 and /8 retain Partial coverage.

## Verified source wording discrepancies

- **700.60(5) and AC/CI §4.64.** Both regulatory texts tie the presence requirement to the case where additional crew join after the first flight under subsection (4), with the first flight excluded. Both versions of the circular describe a broad presence requirement and say the subsection is inapplicable in that joining case. The existing augmentation note reflects the regulation. Seek independent source review before incorporating the circular's characterization.
- **700.70(10)(c) and AC/CI §4.87(2).** Both regulatory texts describe a duty-free interval from notice until the flight duty period begins. The circular discusses intent for notices provided more than 24 hours ahead and refers to the final 24 hours. The existing reserve note follows the regulatory interval. Keep the difference visible for source review. [CAR 700.60](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.60.html) · [CAR 700.70](https://laws-lois.justice.gc.ca/eng/regulations/SOR-96-433/section-700.70.html)

## Inferred and unverified

- **Inferred follow-up.** Add the three definitions once beside the augmented-crew table, link reserve to that unit, and carry any scope clarification into the existing Pebble. Use the regulatory wording as the editorial baseline and retain the discrepancies for review.
- **Unverified.** Historical TP 13524 equivalence, individual 703/704/705 certificate conditions, exemptions, Division V fatigue risk management approvals, facility installations and referenced design standards. §4.60 identifies SAE guidance for design and installation. This review did not inspect that guidance or establish that any installation qualifies.
