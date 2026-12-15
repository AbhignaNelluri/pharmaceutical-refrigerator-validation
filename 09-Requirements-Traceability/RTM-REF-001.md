# Requirements Traceability Matrix – REF-001

## 1. Document Information

| Parameter | Details |
|---|---|
| Document ID | RTM-REF-001 |
| Equipment ID | REF-001 |
| Equipment Name | Pharmaceutical Refrigerator |
| Reference URS | URS-REF-001 |
| Chamber Capacity | 300 Liters |
| Operating Range | 2°C to 8°C |
| Temperature Setpoint | 5°C |
| Total User Requirements | 33 |
| Version | 1.0 |
| Document Status | Draft |
| Project Type | Educational Simulation |

## 2. Objective

The objective of this Requirements Traceability Matrix
is to establish traceability between user requirements,
risk assessment, equipment design, qualification
activities and supporting verification evidence.

The matrix identifies the proposed verification
methods and current verification status for each
user requirement.

## 3. Scope

This matrix covers all 33 requirements defined
in URS-REF-001.

The qualification lifecycle includes:

- User Requirements Specification (URS).
- Risk Assessment (FMEA).
- Design Qualification (DQ).
- Installation Qualification (IQ).
- Operational Qualification (OQ).
- Performance Qualification (PQ).
- Temperature Mapping.
- Deviation and CAPA Documentation.
- Validation Summary Report.

## 4. Verification Status Definitions

| Status | Description |
|---|---|
| Planned | Verification method identified but not executed |
| Simulated Criterion Met | Available synthetic results meet the specified criterion |
| Partial Evidence | Some supporting evidence is available |
| Investigation Required | Identified results require further assessment |
| Pending Review | Final acceptance has not been established |

## 5. Functional Requirements Traceability

| URS ID | Requirement Summary | Priority | Verification Stage | Proposed Verification and Acceptance Criteria | Status |
|---|---|---|---|---|---|
| URS-001 | Storage temperature | Critical | OQ/PQ | Normal operating temperatures remain within 2°C to 8°C | Investigation Required |
| URS-002 | Nominal setpoint | Critical | DQ/OQ | Controller supports 5°C setpoint | Planned |
| URS-003 | Chamber volume | Major | DQ/IQ | Nominal capacity is 300 liters | Planned |
| URS-004 | Air circulation | Critical | DQ/OQ/PQ | Acceptable temperature distribution across storage locations | Investigation Required |
| URS-005 | Digital indication | Major | IQ/OQ | Temperature display is installed and functional | Planned |
| URS-006 | Controller access | Critical | OQ | Authorized adjustment and restricted critical settings | Planned |
| URS-007 | Storage shelving | Major | DQ/IQ | Shelves meet defined storage requirements | Planned |
| URS-008 | Cleanable surfaces | Major | DQ/IQ | Internal materials support cleaning and disinfection | Planned |

## 6. Alarm and Monitoring Requirements Traceability

| URS ID | Requirement Summary | Priority | Verification Stage | Proposed Verification and Acceptance Criteria | Status |
|---|---|---|---|---|---|
| URS-009 | High-temperature alarm | Critical | OQ | Alarm operates at defined high limit and delay | Planned |
| URS-010 | Low-temperature alarm | Critical | OQ | Alarm operates at defined low limit and delay | Planned |
| URS-011 | Door-open alarm | Major | OQ | Alarm activates after specified door-open duration | Planned |
| URS-012 | Power interruption notification | Critical | OQ | Notification operates during simulated power loss | Planned |
| URS-013 | Continuous monitoring | Critical | OQ/PQ | Temperature records are captured at defined intervals | Partial Evidence |
| URS-014 | Record retrieval | Critical | OQ | Stored temperature records can be retrieved | Partial Evidence |
| URS-015 | Sensor calibration | Critical | IQ/OQ | Documented calibration and measurement traceability | Planned |

## 7. Installation and Utility Requirements Traceability

| URS ID | Requirement Summary | Priority | Verification Stage | Proposed Verification and Acceptance Criteria | Status |
|---|---|---|---|---|---|
| URS-016 | Electrical compatibility | Major | DQ/IQ | Electrical supply matches equipment specifications | Planned |
| URS-017 | Equipment identification | Major | IQ | Unique equipment ID REF-001 is assigned and verified | Partial Evidence |
| URS-018 | Installation clearance | Major | IQ | Ventilation and maintenance access meet requirements | Planned |
| URS-019 | Electrical safety | Critical | IQ | Connections and grounding meet applicable requirements | Planned |
| URS-020 | Installation requirements | Major | IQ | Installation follows manufacturer instructions | Planned |

## 8. Performance Requirements Traceability

| URS ID | Requirement Summary | Priority | Verification Stage | Proposed Verification and Acceptance Criteria | Status |
|---|---|---|---|---|---|
| URS-021 | Empty chamber distribution | Critical | OQ | Empty mapping readings remain within 2°C to 8°C | Simulated Criterion Met |
| URS-022 | Loaded chamber performance | Critical | PQ | Loaded mapping meets applicable temperature criteria | Investigation Required |
| URS-023 | Hot and cold locations | Critical | OQ/PQ | Identify temperature distribution extremes | Simulated Criterion Met |
| URS-024 | Door-opening recovery | Critical | OQ | Recovery within proposed 15-minute limit and other applicable criteria | Partial Evidence |
| URS-025 | Power-failure performance | Critical | OQ | Recovery within proposed 30-minute limit and other applicable criteria | Partial Evidence |
| URS-026 | Consistent operation | Critical | PQ | Representative operating conditions meet protocol requirements | Investigation Required |

## 9. Documentation Requirements Traceability

| URS ID | Requirement Summary | Priority | Verification Stage | Proposed Verification and Acceptance Criteria | Status |
|---|---|---|---|---|---|
| URS-027 | Equipment manuals | Major | IQ | Operating and maintenance manuals available | Planned |
| URS-028 | Calibration certificates | Critical | IQ | Applicable calibration certificates available | Planned |
| URS-029 | Equipment SOPs | Major | IQ/OQ | Required operating, cleaning and maintenance SOPs established | Planned |
| URS-030 | Qualification documentation | Critical | IQ/OQ/PQ | Protocols and reports retained and traceable | Partial Evidence |
| URS-031 | Deviation management | Critical | Qualification Review | Deviations documented, investigated and resolved | Investigation Required |
| URS-032 | Maintenance and calibration schedules | Major | IQ/Documentation Review | Periodic maintenance and calibration schedules established | Planned |
| URS-033 | Electronic record integrity | Critical | Documentation Review | Applicable integrity and retention requirements demonstrated | Partial Evidence |

## 10. Temperature Mapping Evidence

| Study | Total Readings | Out-of-Range Readings | Compliance | Disposition |
|---|---:|---:|---:|---|
| OQ Empty Mapping | 12960 | 0 | 100% | Simulated temperature criterion met |
| PQ Minimum Load | 38880 | 54 | 99.86% | Investigation Required |
| PQ Maximum Load | 38880 | 62 | 99.84% | Investigation Required |
| Door Opening | 549 | 2 | 99.64% | Challenge Review |
| Power Failure | 1080 | 116 | 89.26% | Challenge Review |

Compliance percentages alone do not establish
qualification acceptance.

Intentional challenge excursions shall be evaluated
against their applicable study-specific criteria.

## 11. Challenge Recovery Evidence

| URS ID | Study | Proposed Recovery Limit | Simulated Recovery | Numerical Criterion |
|---|---|---|---|---|
| URS-024 | Door Opening | 15 min | 0 min | Met |
| URS-025 | Power Failure | 30 min | 4 min | Met |

Overall challenge acceptance remains subject to
review of all applicable protocol requirements.

## 12. Deviation Traceability

| Reference | Associated URS | Observation | Disposition |
|---|---|---|---|
| DEV-001 | URS-001, URS-004, URS-022, URS-026 | Minimum-load excursions | Open |
| DEV-002 | URS-001, URS-004, URS-022, URS-026 | Maximum-load excursions | Open |
| OBS-001 | URS-024 | Door-opening excursion | Challenge Review |
| OBS-002 | URS-025 | Power-failure excursion | Challenge Review |
| CAPA-REF-001 | URS-031 | Proposed corrective and preventive actions | Implementation Pending |

The associated requirement IDs identify potential
relationships requiring investigation.

They do not establish confirmed equipment failures.

## 13. Traceability Coverage Summary

| Requirement Category | Total Requirements |
|---|---:|
| Functional Requirements | 8 |
| Alarm and Monitoring Requirements | 7 |
| Installation and Utility Requirements | 5 |
| Performance Requirements | 6 |
| Documentation Requirements | 7 |
| Total | 33 |

## 14. Traceability Coverage Calculation

Traceability Coverage (%) =

(Number of Requirements Mapped /
Total Number of URS Requirements) x 100

Traceability Coverage = (33 / 33) x 100

Traceability Coverage = 100%

All 33 user requirements have been assigned
proposed verification methods.

This represents documentation mapping coverage,
not successful qualification execution.

## 15. Verification Status Summary

| Verification Status | Number of Requirements |
|---|---:|
| Planned | 18 |
| Simulated Criterion Met | 2 |
| Partial Evidence | 8 |
| Investigation Required | 5 |
| Total | 33 |

Physical verification and formal qualification
approval have not been performed.

## 16. Supporting Documents

### Requirements and Qualification

- [User Requirements Specification](../01-User-Requirements/URS-REF-001.md)
- [Risk Assessment](../02-Risk-Assessment/)
- [Design Qualification](../03-Design-Qualification/)
- [Installation Qualification](../04-Installation-Qualification/)
- [Operational Qualification](../05-Operational-Qualification/)
- [Performance Qualification](../06-Performance-Qualification/)

### Temperature Mapping and Analysis

- [Temperature Mapping Plan](../07-Temperature-Mapping/Temperature-Mapping-Plan.md)
- [Temperature Mapping Report](../07-Temperature-Mapping/Temperature-Mapping-Report.md)
- [Advanced Temperature Analysis Report](../07-Temperature-Mapping/Advanced-Temperature-Analysis-Report.md)
- [Advanced Temperature Analysis Results](../07-Temperature-Mapping/Advanced-Temperature-Analysis.csv)

### Deviation and CAPA

- [Deviation Report](../08-Deviation-and-CAPA/Deviation-Report-REF-001.md)
- [Root Cause Analysis](../08-Deviation-and-CAPA/Root-Cause-Analysis-REF-001.md)
- [Impact Assessment](../08-Deviation-and-CAPA/Impact-Assessment-REF-001.md)
- [CAPA Report](../08-Deviation-and-CAPA/CAPA-Report-REF-001.md)
- [CAPA Effectiveness Verification Plan](../08-Deviation-and-CAPA/CAPA-Effectiveness-Verification-REF-001.md)

## 17. Conclusion

All 33 requirements defined in URS-REF-001
have been mapped to proposed qualification
or documentation verification activities.

The matrix demonstrates 100% requirement
mapping coverage.

Available synthetic temperature mapping results
provide supporting evidence for selected
performance requirements.

Identified PQ excursions remain under investigation.

Detailed protocol test identifiers, physical
verification evidence and formal acceptance
remain pending.

Overall equipment qualification acceptance
has not been established.

## 18. Disclaimer

This document is part of an independent educational
pharmaceutical validation portfolio project.

Equipment specifications, temperature datasets
and qualification activities are simulated.

No actual GMP equipment qualification,
physical verification, regulatory approval
or Quality Assurance approval is claimed.
