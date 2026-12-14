# Deviation Report – REF-001

## 1. Document Information

| Parameter | Details |
|---|---|
| Document ID | DEV-REF-001 |
| Equipment ID | REF-001 |
| Equipment Name | Pharmaceutical Refrigerator |
| Operating Range | 2°C to 8°C |
| Temperature Setpoint | 5°C |
| Qualification Stage | OQ and PQ |
| Version | 1.0 |
| Document Status | Draft |
| Deviation Status | Open – Under Investigation |
| Project Type | Educational Simulation |

## 2. Purpose

The purpose of this report is to document and investigate
temperature excursions identified during simulated
temperature mapping studies of pharmaceutical
refrigerator REF-001.

The investigation evaluates potential causes, impact,
acceptance criteria and the need for corrective and
preventive actions.

## 3. Deviation Description

During the review of synthetic temperature mapping
datasets, temperatures above the specified upper
temperature limit of 8°C were identified during
minimum-load mapping, maximum-load mapping,
door-opening and power-failure studies.

No temperature excursions were identified during
the OQ empty chamber mapping study.

## 4. Deviation and Observation Register

| Reference ID | Study | Observation | Maximum Temperature | Status |
|---|---|---|---|---|
| DEV-001 | PQ Minimum Load | 54 out-of-range readings | 8.79°C | Under Investigation |
| DEV-002 | PQ Maximum Load | 62 out-of-range readings | 8.89°C | Under Investigation |
| OBS-001 | OQ Door Opening | 2 out-of-range readings | 8.18°C | Challenge Review |
| OBS-002 | OQ Power Failure | 116 out-of-range readings | 9.39°C | Challenge Review |

The challenge-study observations are not automatically
classified as qualification failures because temporary
excursions may occur during intentional challenges.

Final deviation classification depends on the applicable
study-specific acceptance criteria.

## 5. Expected and Observed Results

| Parameter | Expected Result | Observed Result |
|---|---|---|
| OQ Empty Mapping | Temperature within 2°C to 8°C | Within range |
| PQ Minimum Load | Steady-state temperature within range | Excursions detected |
| PQ Maximum Load | Steady-state temperature within range | Excursions detected |
| Door Opening Recovery | Recovery within 15 minutes | 0 minutes |
| Power Failure Recovery | Recovery within 30 minutes | 4 minutes |

The door-opening and power-failure studies meet the
proposed numerical recovery-time criteria.

A recovery time of zero minutes indicates that all
monitored locations were within range at the first
recorded recovery-phase timestamp.

PQ excursions require event-specific analysis to
determine whether they occurred during steady-state
operation or planned door-opening challenges.

## 6. Immediate Actions

The following actions are proposed for this simulation:

- Preserve all original temperature datasets.
- Document the identified temperature excursions.
- Review affected data logger locations.
- Review excursion timestamps and durations.
- Review the applicable qualification acceptance criteria.
- Initiate a root cause investigation.
- Keep final qualification disposition pending.
- Avoid modifying original data to obtain passing results.

## 7. Preliminary Impact Assessment

### Product Quality Impact

No actual pharmaceutical products were stored during
this educational simulation.

In a real pharmaceutical environment, temperature
excursions may affect product stability, potency,
quality and storage suitability.

Product impact would require assessment against
approved storage conditions and stability data.

### Equipment Qualification Impact

The observed excursions require further assessment
before overall qualification acceptance can be concluded.

The OQ empty mapping study meets the specified
temperature range criterion.

### Data Integrity Impact

Original synthetic datasets and Python analysis
scripts are retained in the project repository.

No intentional modification of original temperature
readings has been performed during the investigation.

## 8. Potential Root Causes

The following potential causes shall be evaluated:

- Frequent or prolonged door-opening events.
- Inadequate airflow distribution.
- Loading configuration and restricted air circulation.
- Refrigeration system recovery performance.
- Power supply interruption.
- Temperature alarm response.
- Temperature monitoring system performance.

These are investigation hypotheses and do not
represent confirmed physical equipment failures.

The synthetic data generation model includes
intentional door-opening and power-failure effects.

## 9. Preliminary Risk Assessment

| Risk | Potential Impact | Proposed Priority |
|---|---|---|
| Temperature above 8°C | Product stability | High |
| Repeated temperature excursions | Storage condition reliability | High |
| Restricted airflow | Non-uniform temperature distribution | Medium |
| Delayed temperature recovery | Extended product exposure | High |
| Inadequate alarm response | Delayed corrective action | High |

Risk priorities are illustrative and require confirmation
through an approved risk assessment in actual practice.

## 10. Investigation Plan

The following activities are proposed:

1. Review the original temperature mapping datasets.
2. Identify affected logger locations.
3. Compare excursion timestamps with planned challenges.
4. Evaluate excursion duration and recovery time.
5. Review the synthetic data generation logic.
6. Evaluate potential equipment-related causes.
7. Perform a structured 5 Whys analysis.
8. Determine applicable corrective and preventive actions.
9. Establish CAPA effectiveness verification criteria.
10. Document the final investigation conclusion.

## 11. Supporting Documents

- [Temperature Mapping Plan](../07-Temperature-Mapping/Temperature-Mapping-Plan.md)
- [Temperature Mapping Report](../07-Temperature-Mapping/Temperature-Mapping-Report.md)
- [Advanced Temperature Analysis Report](../07-Temperature-Mapping/Advanced-Temperature-Analysis-Report.md)
- [Temperature Analysis Summary](../07-Temperature-Mapping/Temperature-Analysis-Summary.csv)
- [Advanced Temperature Analysis Results](../07-Temperature-Mapping/Advanced-Temperature-Analysis.csv)

## 12. Deviation Disposition

| Activity | Status |
|---|---|
| Deviation Identification | Completed |
| Preliminary Impact Assessment | Draft Completed |
| Root Cause Analysis | Pending |
| CAPA Development | Pending |
| CAPA Implementation | Not Performed |
| Effectiveness Verification | Pending |
| Final Deviation Closure | Open |
| QA Approval | Not Applicable – Simulation |

## 13. Conclusion

Temperature excursions were identified during simulated
loaded mapping and operational challenge studies.

The door-opening and power-failure recovery times
meet the proposed numerical recovery criteria.

Further investigation is required to evaluate the PQ
excursions, identify their causes and determine
appropriate corrective and preventive actions.

Overall qualification acceptance remains pending.

## 14. Disclaimer

This document is part of an independent educational
pharmaceutical validation portfolio project.

All temperature data, deviation records and risk
assessments are simulated.

No physical equipment testing, actual product impact,
GMP deviation closure or Quality Assurance approval
has been performed.
