# Failure Mode and Effects Analysis (FMEA)

## 1. Document Information

| Parameter | Details |
|---|---|
| Document ID | FMEA-REF-001 |
| Version | 1.0 |
| Equipment ID | REF-001 |
| Equipment Name | Pharmaceutical Refrigerator |
| Operating Range | 2°C to 8°C |
| Reference Document | URS-REF-001 |
| Department | Quality Assurance / Validation |
| Document Status | Draft |
| Project Type | Simulated Qualification Study |

## 2. Purpose

The purpose of this risk assessment is to identify potential failure modes associated with the pharmaceutical refrigerator, evaluate their impact on product quality and data integrity, and establish appropriate risk mitigation and qualification activities.

## 3. Scope

This assessment covers the following areas:

- Equipment design and installation
- Temperature control and distribution
- Temperature monitoring and alarms
- Electrical supply and power failure
- Equipment operation and maintenance
- Calibration and instrumentation
- Electronic records and data integrity
- Cleaning and product storage practices

## 4. Risk Assessment Methodology

Failure Mode and Effects Analysis (FMEA) is used to evaluate potential equipment failures based on three parameters:

- Severity (S)
- Occurrence (O)
- Detection (D)

Risk Priority Number (RPN) = S × O × D

Each parameter is scored on a scale of 1 to 5.

## 5. Risk Scoring Criteria

### 5.1 Severity

| Score | Classification | Description |
|---|---|---|
| 1 | Negligible | No meaningful impact on product quality |
| 2 | Minor | Limited operational impact |
| 3 | Moderate | Potential impact requiring investigation |
| 4 | Major | Significant potential impact on product quality |
| 5 | Critical | Potential product quality or patient safety impact |

### 5.2 Occurrence

| Score | Classification | Description |
|---|---|---|
| 1 | Rare | Failure is highly unlikely |
| 2 | Unlikely | Failure may occur infrequently |
| 3 | Possible | Failure may occur during equipment operation |
| 4 | Likely | Failure is expected to occur repeatedly |
| 5 | Frequent | Failure is expected to occur regularly |

### 5.3 Detection

| Score | Classification | Description |
|---|---|---|
| 1 | Very High Detectability | Failure is almost certain to be detected promptly |
| 2 | High Detectability | Failure is likely to be detected |
| 3 | Moderate Detectability | Failure may be detected through routine checks |
| 4 | Low Detectability | Failure is difficult to detect |
| 5 | Very Low Detectability | Failure is unlikely to be detected before impact |

## 6. Risk Classification

| RPN Range | Risk Level | Required Action |
|---|---|---|
| 1–19 | Low | Document and maintain appropriate controls |
| 20–49 | Medium | Evaluate and implement appropriate mitigation |
| 50–125 | High | Prioritize mitigation and verification before release |

All failures with a severity score of 5 require individual review regardless of their RPN.

These scoring criteria are proposed for this simulated project and are not universal regulatory thresholds.

## 7. Initial Risk Assessment

| Risk ID | Failure Mode | Potential Cause | Potential Effect | S | O | D | RPN | Risk Level |
|---|---|---|---|---|---|---|---|---|
| RA-001 | Compressor failure | Mechanical or electrical fault | Temperature increase | 5 | 3 | 4 | 60 | High |
| RA-002 | Temperature sensor failure | Sensor damage or drift | Incorrect temperature measurement | 5 | 3 | 4 | 60 | High |
| RA-003 | Power failure | Facility electrical interruption | Loss of refrigeration | 5 | 3 | 3 | 45 | Medium |
| RA-004 | Door left open | Operator error | Temperature excursion | 5 | 4 | 3 | 60 | High |
| RA-005 | Poor air circulation | Blocked vents or overloading | Hot and cold spots | 5 | 3 | 4 | 60 | High |
| RA-006 | High-temperature alarm failure | Incorrect configuration or hardware fault | Undetected high-temperature excursion | 5 | 2 | 5 | 50 | High |
| RA-007 | Low-temperature alarm failure | Incorrect configuration or hardware fault | Undetected freezing conditions | 5 | 2 | 5 | 50 | High |
| RA-008 | Incorrect temperature setpoint | Unauthorized or incorrect adjustment | Storage outside required range | 5 | 3 | 3 | 45 | Medium |
| RA-009 | Calibration failure | Overdue or inaccurate calibration | Unreliable temperature readings | 5 | 3 | 4 | 60 | High |
| RA-010 | Data recording failure | Software or communication fault | Missing temperature records | 4 | 3 | 4 | 48 | Medium |
| RA-011 | Door gasket damage | Wear or improper maintenance | Cold air leakage | 4 | 3 | 3 | 36 | Medium |
| RA-012 | Improper installation | Incorrect location or inadequate ventilation | Reduced cooling performance | 4 | 3 | 3 | 36 | Medium |
| RA-013 | Excessive product loading | Incorrect loading practices | Restricted airflow | 5 | 3 | 4 | 60 | High |
| RA-014 | Inadequate cleaning | Missing or ineffective cleaning procedure | Potential contamination | 4 | 3 | 3 | 36 | Medium |
| RA-015 | Unauthorized data modification | Inadequate access controls | Compromised data integrity | 5 | 2 | 5 | 50 | High |

## 8. Proposed Risk Mitigation and Qualification Strategy

| Risk ID | Proposed Risk Control | Verification Activity | Related URS |
|---|---|---|---|
| RA-001 | Preventive maintenance, independent monitoring and high-temperature alarm | IQ / OQ / Maintenance Review | URS-001, URS-009, URS-032 |
| RA-002 | Calibrated sensors and independent temperature monitoring | IQ / OQ | URS-013, URS-015 |
| RA-003 | Power failure notification and product transfer contingency procedure | OQ / SOP Review | URS-012, URS-025 |
| RA-004 | Door-open alarm and operator training | OQ / SOP Review | URS-011, URS-024 |
| RA-005 | Airflow assessment and temperature mapping | DQ / OQ / PQ | URS-004, URS-021, URS-023 |
| RA-006 | High-temperature alarm challenge test | OQ | URS-009 |
| RA-007 | Low-temperature alarm challenge test | OQ | URS-010 |
| RA-008 | Restricted access to temperature controller settings | DQ / OQ | URS-002, URS-006 |
| RA-009 | Calibration certificates and periodic calibration schedule | IQ / Calibration Review | URS-015, URS-028, URS-032 |
| RA-010 | Data recording, retrieval and communication failure verification | OQ | URS-013, URS-014, URS-033 |
| RA-011 | Door seal inspection and preventive maintenance | IQ / OQ | URS-001, URS-032 |
| RA-012 | Installation and ventilation verification | IQ | URS-016, URS-018, URS-020 |
| RA-013 | Defined loading configuration and loaded temperature mapping | PQ | URS-004, URS-022, URS-026 |
| RA-014 | Cleaning SOP and cleanable internal surface verification | DQ / IQ / SOP Review | URS-008, URS-029 |
| RA-015 | Access control, record protection and audit trail review where applicable | DQ / OQ | URS-014, URS-033 |

## 9. Projected Residual Risk Assessment

The following scores represent anticipated residual risks after successful implementation and verification of the proposed controls.

| Risk ID | Revised S | Revised O | Revised D | Residual RPN | Risk Level |
|---|---|---|---|---|---|
| RA-001 | 5 | 2 | 1 | 10 | Low |
| RA-002 | 5 | 2 | 1 | 10 | Low |
| RA-003 | 5 | 3 | 1 | 15 | Low |
| RA-004 | 5 | 2 | 1 | 10 | Low |
| RA-005 | 5 | 2 | 2 | 20 | Medium |
| RA-006 | 5 | 2 | 2 | 20 | Medium |
| RA-007 | 5 | 2 | 2 | 20 | Medium |
| RA-008 | 5 | 1 | 2 | 10 | Low |
| RA-009 | 5 | 1 | 2 | 10 | Low |
| RA-010 | 4 | 2 | 2 | 16 | Low |
| RA-011 | 4 | 2 | 2 | 16 | Low |
| RA-012 | 4 | 1 | 2 | 8 | Low |
| RA-013 | 5 | 2 | 2 | 20 | Medium |
| RA-014 | 4 | 2 | 2 | 16 | Low |
| RA-015 | 5 | 1 | 2 | 10 | Low |

Residual risk scores are preliminary estimates and shall be reassessed following qualification activities.

Severity scores remain unchanged because the potential consequences of the failures have not changed.

## 10. Risk Control Verification

The effectiveness of the proposed controls will be evaluated through:

- Design Qualification
- Installation Qualification
- Operational Qualification
- Performance Qualification
- Temperature mapping
- Calibration documentation review
- Alarm challenge testing
- SOP review
- Requirements Traceability Matrix

Remaining medium risks require further evaluation and documented acceptance.

High-severity risks require individual review before any simulated qualification conclusion is made.

## 11. Risk Review and Reassessment

The risk assessment should be reviewed following:

- Equipment modification
- Equipment relocation
- Major maintenance or repair
- Temperature excursions
- Calibration failures
- Changes to loading configurations
- Changes to monitoring systems
- Repeated equipment failures
- Periodic qualification review

## 12. Conclusion

The initial risk assessment identified potential failures associated with temperature control, equipment operation, monitoring, calibration, installation and data integrity.

Proposed risk controls have been linked to user requirements and qualification activities.

Final residual risk acceptance remains pending until the proposed controls have been evaluated through the simulated qualification study.

## 13. Regulatory and Guidance References

- ICH Q9(R1) Quality Risk Management
- EU GMP Annex 15
- FDA 21 CFR Part 211
- USP General Chapter 1079
- ALCOA+ Data Integrity Principles

## 14. Revision History

| Version | Description |
|---|---|
| 1.0 | Initial draft of FMEA risk assessment |

## 15. Disclaimer

This risk assessment is part of an independent educational pharmaceutical validation portfolio project. Risk scores, equipment specifications and proposed controls are hypothetical and have not been verified against actual equipment performance.

This document does not represent an approved GMP risk assessment.
