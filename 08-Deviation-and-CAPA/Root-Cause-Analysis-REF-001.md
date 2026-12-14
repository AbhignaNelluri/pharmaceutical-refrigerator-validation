# Root Cause Analysis – REF-001

## 1. Document Information

| Parameter | Details |
|---|---|
| Document ID | RCA-REF-001 |
| Equipment ID | REF-001 |
| Equipment Name | Pharmaceutical Refrigerator |
| Related Deviation | DEV-REF-001 |
| Investigation Method | 5 Whys Analysis |
| Operating Range | 2°C to 8°C |
| Version | 1.0 |
| Document Status | Draft |
| Project Type | Educational Simulation |

## 2. Objective

The objective of this root cause analysis is to
investigate temperature excursions identified during
simulated refrigerator qualification studies and
identify potential contributing factors using a
structured investigation methodology.

## 3. Problem Statement

Temperature readings exceeding the specified upper
limit of 8°C were identified during simulated
minimum-load and maximum-load PQ studies.

Additional excursions were observed during intentional
door-opening and power-failure challenges.

## 4. Investigation Data

| Study | Out-of-Range Readings | Maximum Temperature | Longest Excursion |
|---|---:|---:|---:|
| OQ Empty Mapping | 0 | 6.08°C | 0 min |
| PQ Minimum Load | 54 | 8.79°C | 2 min |
| PQ Maximum Load | 62 | 8.89°C | 3 min |
| Door Opening | 2 | 8.18°C | 1 min |
| Power Failure | 116 | 9.39°C | 17 min |

Excursion durations are estimated using the
one-minute sampling interval.

## 5. Investigation Methodology

The investigation includes the following activities:

- Review of original temperature mapping datasets.
- Review of temperature distribution graphs.
- Identification of hot and cold locations.
- Evaluation of excursion duration.
- Review of temperature recovery performance.
- Comparison of excursion timestamps with challenge events.
- Review of synthetic data generation logic.
- Evaluation of potential contributing factors.
- Application of the 5 Whys methodology.

## 6. Five Whys Analysis – PQ Temperature Excursions

| Level | Question | Potential Explanation |
|---|---|---|
| Why 1 | Why did temperatures exceed 8°C? | Temporary temperature increases occurred during loaded mapping. |
| Why 2 | Why did temporary temperature increases occur? | Door-opening events or non-uniform temperature distribution may have contributed. |
| Why 3 | Why could door opening affect internal temperature? | Warm ambient air may enter the refrigerator chamber. |
| Why 4 | Why could certain locations experience greater temperature increases? | Loading configuration and airflow distribution may influence local temperature recovery. |
| Why 5 | Why could these conditions remain uncontrolled? | Loading restrictions and door-opening controls may require further evaluation. |

### Potential Root Cause

Insufficient control of door-opening conditions
and loading configuration is a potential
equipment-related investigation hypothesis.

This hypothesis requires verification against
the synthetic data generation logic and
event-specific temperature records.

## 7. Five Whys Analysis – Power Failure Challenge

| Level | Question | Explanation |
|---|---|---|
| Why 1 | Why did the temperature exceed 8°C? | Chamber temperature increased during the simulated challenge. |
| Why 2 | Why did chamber temperature increase? | Active cooling was simulated as interrupted. |
| Why 3 | Why was active cooling interrupted? | A planned power-failure condition was introduced. |
| Why 4 | Why was the power-failure condition introduced? | To evaluate refrigerator temperature retention and recovery performance. |
| Why 5 | Why is recovery performance evaluated? | To determine whether storage conditions can be restored within established acceptance criteria. |

### Investigation Finding

The power interruption represents an intentional
simulated operational challenge rather than an
unexpected equipment malfunction.

The recorded recovery time was four minutes.

Final acceptance must be evaluated against
all applicable challenge-study criteria.

## 8. Fishbone Analysis – Potential Contributing Factors

| Category | Potential Contributing Factors |
|---|---|
| Manpower | Door-opening practices and operator training |
| Machine | Refrigeration performance and airflow circulation |
| Method | Loading configuration and operating procedures |
| Material | Load quantity and arrangement |
| Measurement | Logger placement, accuracy and calibration |
| Environment | Ambient temperature and power interruption |

These factors represent investigation hypotheses
and are not confirmed physical equipment failures.

## 9. Hot and Cold Location Assessment

| Parameter | Location |
|---|---|
| Identified Hot Location | DL-01 – Upper Front Left |
| Identified Cold Location | DL-08 – Lower Rear Left |

The upper front location may be more sensitive
to warm air entering during door-opening events.

The lower rear location may experience different
air circulation and cooling conditions.

These interpretations require verification before
being accepted as confirmed root causes.

## 10. Root Cause Verification Plan

| Potential Cause | Proposed Verification |
|---|---|
| Door-opening events | Compare excursion timestamps with door-opening records and simulation logic. |
| Restricted airflow | Review loading arrangement and proposed airflow clearance. |
| Refrigeration performance | Evaluate temperature recovery trends. |
| Logger accuracy | Review proposed calibration and sensor verification requirements. |
| Power interruption | Compare temperature trends with simulated power-failure phases. |
| Simulation logic | Review Python data generation parameters and programmed temperature effects. |

## 11. Root Cause Classification

| Investigation Area | Classification |
|---|---|
| PQ Minimum Load Excursions | Root Cause Pending Verification |
| PQ Maximum Load Excursions | Root Cause Pending Verification |
| Door Opening Excursions | Intentional Challenge – Acceptance Review Required |
| Power Failure Excursions | Intentional Challenge – Acceptance Review Required |
| Physical Equipment Failure | Not Established |
| Actual Product Impact | Not Applicable – Simulation |

## 12. Recommended Corrective and Preventive Actions

The following actions are proposed for further
evaluation:

- Establish controlled door-opening procedures.
- Define acceptable loading configurations.
- Maintain adequate airflow clearance.
- Review temperature alarm settings.
- Establish power-failure response procedures.
- Review temperature monitoring locations.
- Establish periodic temperature trend reviews.
- Define operator training requirements.
- Perform targeted repeat qualification studies
  after verified corrective actions, if required.

## 13. Supporting Documents

- [Deviation Report](Deviation-Report-REF-001.md)
- [Temperature Mapping Report](../07-Temperature-Mapping/Temperature-Mapping-Report.md)
- [Advanced Temperature Analysis Report](../07-Temperature-Mapping/Advanced-Temperature-Analysis-Report.md)
- [Advanced Temperature Analysis Results](../07-Temperature-Mapping/Advanced-Temperature-Analysis.csv)
- [Synthetic Data Generation Script](../07-Temperature-Mapping/generate_temperature_data.py)

## 14. Investigation Status

| Activity | Status |
|---|---|
| Problem Identification | Completed |
| Preliminary Data Review | Completed |
| Five Whys Analysis | Draft Completed |
| Potential Cause Identification | Completed |
| Root Cause Verification | Pending |
| CAPA Development | Pending |
| CAPA Effectiveness Verification | Pending |
| Investigation Closure | Open |

## 15. Conclusion

The preliminary root cause analysis identifies
door-opening conditions, loading configuration
and airflow distribution as potential contributing
factors requiring further investigation.

The power-failure study represents an intentional
operational challenge.

No physical equipment root cause has been confirmed.

Final investigation closure and qualification
acceptance remain pending verification of the
identified hypotheses and applicable acceptance
criteria.

## 16. Disclaimer

This document is developed exclusively for an
independent educational pharmaceutical validation
portfolio project.

All temperature datasets are synthetic.

No actual equipment failure, physical root cause
verification, GMP investigation closure or
Quality Assurance approval has been performed.
