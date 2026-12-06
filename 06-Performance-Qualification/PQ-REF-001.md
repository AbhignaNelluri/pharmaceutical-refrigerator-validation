# Performance Qualification (PQ)

## 1. Document Information

| Parameter | Details |
|---|---|
| Document ID | PQ-REF-001 |
| Version | 1.0 |
| Equipment ID | REF-001 |
| Equipment Name | Pharmaceutical Refrigerator |
| Chamber Capacity | 300 Liters |
| Operating Range | 2°C to 8°C |
| Temperature Setpoint | 5°C |
| Reference Data Logger | Ellab TrackSense Pro |
| Department | Quality Assurance / Validation |
| Document Status | Draft |
| Project Type | Simulated Qualification Study |

## 2. Purpose

The purpose of Performance Qualification is to verify and document that pharmaceutical refrigerator REF-001 consistently maintains the specified temperature range under representative loaded conditions and routine operating practices.

## 3. Scope

This protocol covers:

- Representative load configuration verification.
- Loaded chamber temperature mapping.
- Temperature distribution and uniformity assessment.
- Hot and cold spot verification.
- Routine door-opening studies.
- Temperature recovery assessment.
- Continuous temperature monitoring.
- Temperature data completeness and integrity.
- Overall equipment performance evaluation.

## 4. Reference Documents

- User Requirements Specification (URS-REF-001)
- Risk Assessment (FMEA-REF-001)
- Design Qualification (DQ-REF-001)
- Installation Qualification (IQ-REF-001)
- Operational Qualification (OQ-REF-001)
- Manufacturer Operation and Maintenance Manual
- Applicable Calibration Certificates
- EU GMP Annex 15
- FDA 21 CFR Part 211
- ICH Q9(R1)
- Applicable Standard Operating Procedures

## 5. Qualification Prerequisites

| Requirement | Acceptance Criteria | Status |
|---|---|---|
| Installation Qualification | Completed and approved | Pending |
| Operational Qualification | Completed and approved | Pending |
| Critical Deviations | Resolved or formally assessed | Pending |
| Data Logger Calibration | Valid traceable calibration | Pending |
| Equipment Calibration | Valid calibration evidence | Pending |
| Operating SOPs | Approved and available | Pending |
| Personnel Training | Completed and documented | Pending |
| Load Configuration | Defined and justified | Pending |
| PQ Protocol | Reviewed and approved before execution | Pending |

## 6. Test Instruments

| Instrument | Application | Proposed Requirement |
|---|---|---|
| Ellab TrackSense Pro Data Loggers | Temperature mapping | Accuracy of ±0.5°C or better |
| Reference Thermometer | Temperature verification | Valid traceable calibration |
| Timer | Door-opening and recovery studies | Verified timing accuracy |
| Simulated Product Load | Representative storage conditions | Defined thermal characteristics |
| Data Analysis Software | Temperature data analysis | Suitable for intended calculations |

All measuring instruments shall have valid calibration or verification evidence before execution.

## 7. Proposed Study Parameters

| Parameter | Proposed Value |
|---|---|
| Temperature Setpoint | 5°C |
| Operating Range | 2°C to 8°C |
| Number of Data Loggers | 9 |
| Loaded Mapping Duration | 72 hours per selected load configuration |
| Recording Interval | 1 minute |
| Stabilization Period | Minimum 2 hours and until stable |
| Minimum Load Configuration | 30% of usable storage capacity |
| Maximum Load Configuration | 80% of usable storage capacity |
| Routine Door-Opening Duration | 1 minute per event |
| Door-Opening Frequency | 3 events per day |
| Proposed Recovery Limit | 15 minutes, subject to OQ findings |

These parameters are proposed for educational simulation purposes.

Final study duration, load configurations, door-opening frequency and acceptance criteria shall be justified using approved requirements, risk assessment and OQ results.

## 8. Load Configuration

Representative simulated product loads shall be arranged within the usable storage area to reproduce expected operating conditions.

Water-filled containers or other justified surrogate materials may be used to represent product thermal characteristics.

| Configuration | Proposed Loading | Purpose |
|---|---|---|
| Minimum Load | 30% | Evaluate performance under reduced thermal mass |
| Maximum Load | 80% | Evaluate performance under increased loading and potential airflow restriction |

Load percentages refer to the usable storage capacity rather than the total chamber volume.

Both configurations shall be assessed unless a documented risk assessment justifies an alternative approach.

## 9. Data Logger Placement

| Logger ID | Location |
|---|---|
| DL-01 | Upper front left |
| DL-02 | Upper front right |
| DL-03 | Upper rear left |
| DL-04 | Upper rear right |
| DL-05 | Center of usable storage area |
| DL-06 | Lower front left |
| DL-07 | Lower front right |
| DL-08 | Lower rear left |
| DL-09 | Lower rear right |

Logger placement shall consider the hot and cold locations identified during OQ.

Additional loggers may be required depending on chamber geometry, load arrangement, airflow patterns and risk assessment.

Loggers shall not directly contact chamber walls or cooling surfaces unless specifically required by the study design.

## 10. Performance Qualification Tests

### PQ-01: Load Configuration Verification

Purpose:

Verify that the refrigerator is loaded according to representative operating conditions.

Procedure:

Arrange the simulated product load according to the defined minimum or maximum load configuration. Document the quantity, arrangement, container characteristics and available airflow clearances.

Acceptance Criteria:

- Load configuration matches the defined study requirements.
- Required airflow clearances are maintained.
- Air supply and return paths are not obstructed.
- Load arrangement is documented.

Actual Result: Pending

Status: Not Executed

### PQ-02: Loaded Chamber Temperature Mapping

Purpose:

Verify that the refrigerator maintains the specified temperature range throughout the usable storage area under representative loaded conditions.

Procedure:

1. Verify calibration status of all data loggers.
2. Configure the recording interval to one minute.
3. Synchronize logger timestamps.
4. Position loggers at predefined locations.
5. Arrange the simulated product load.
6. Set the refrigerator temperature to 5°C.
7. Allow the loaded chamber to stabilize.
8. Record temperatures continuously for 72 hours.
9. Download and preserve the raw temperature data.
10. Repeat for the other selected load configuration.
11. Analyze temperature distribution and excursions.

Study Duration: 72 hours per load configuration

Recording Interval: 1 minute

Acceptance Criteria:

- All valid logger readings remain within 2°C to 8°C during defined steady-state periods.
- Routine door-opening events and associated recovery periods are evaluated separately.
- No unexplained temperature excursions occur.
- No unexplained missing data are identified.
- Measurement uncertainty is considered according to the approved decision rule.

Actual Result: Pending

Status: Not Executed

### PQ-03: Temperature Distribution and Uniformity Assessment

Purpose:

Evaluate temperature distribution throughout the loaded storage chamber.

Procedure:

Calculate minimum, maximum, average and standard deviation for each logger. Compare temperature readings across all locations and evaluate simultaneous temperature spread.

Acceptance Criteria:

- All representative storage locations meet the specified temperature requirements during steady-state operation.
- Temperature distribution is characterized and documented.
- Any significant temperature differences are investigated.

Actual Result: Pending

Status: Not Executed

### PQ-04: Hot and Cold Spot Verification

Purpose:

Identify critical temperature locations under loaded operating conditions and compare them with OQ findings.

Procedure:

Review maximum, minimum and average temperatures recorded by each logger. Compare critical locations identified during loaded mapping with those identified during empty chamber mapping.

Acceptance Criteria:

- Hot and cold locations are identified and documented.
- Differences between OQ and PQ results are evaluated.
- Critical locations are considered when recommending routine monitoring sensor placement.

Actual Result: Pending

Status: Not Executed

### PQ-05: Routine Door-Opening Study

Purpose:

Evaluate refrigerator performance during representative routine access activities.

Procedure:

During loaded mapping, open the refrigerator door for one minute at three predefined times per day. Record each event and monitor temperature changes and subsequent recovery.

Door-Opening Duration: 1 minute per event

Frequency: 3 events per day

Recording Interval: 1 minute

Acceptance Criteria:

- Door-opening events are documented.
- Temperature excursions and their durations are evaluated against justified product protection requirements.
- Temperature recovery meets the criteria defined in PQ-06.
- No unexplained equipment malfunction occurs.

Actual Result: Pending

Status: Not Executed

### PQ-06: Temperature Recovery Verification

Purpose:

Verify that the refrigerator recovers to acceptable operating conditions following routine door-opening events.

Procedure:

Review temperature data following each door closure. Determine the time required for all applicable loggers to return to the specified temperature range and demonstrate stable operation.

Proposed Recovery Limit: 15 minutes

Acceptance Criteria:

- All applicable logger readings return to 2°C to 8°C within the approved recovery limit.
- Recovery performance is consistent with justified OQ findings.
- No unacceptable product exposure is identified based on the defined assessment criteria.

Actual Result: Pending

Status: Not Executed

### PQ-07: Continuous Monitoring Verification

Purpose:

Verify that the installed temperature monitoring system operates consistently throughout the qualification study.

Procedure:

Review routine monitoring records throughout the loaded mapping period. Compare selected readings against a suitably positioned calibrated reference logger.

Acceptance Criteria:

- Temperature monitoring records are available and retrievable.
- Equipment identification and timestamps are correct.
- Differences between comparable sensor readings meet the approved tolerance.
- No unexplained interruption in monitoring occurs.

Actual Result: Pending

Status: Not Executed

### PQ-08: Data Completeness and Integrity Verification

Purpose:

Verify that temperature data generated during PQ are complete, accurate and traceable.

Procedure:

Review raw data files, logger identification, timestamps, recording intervals and exported records. Check for missing values, duplicate timestamps and unauthorized changes.

Acceptance Criteria:

- All expected records are accounted for.
- No unexplained missing or duplicate records are identified.
- Original raw data are preserved.
- Calculations and reported results are traceable to the source data.

Actual Result: Pending

Status: Not Executed

### PQ-09: Overall Performance Consistency

Purpose:

Evaluate whether the refrigerator consistently performs as intended across representative operating conditions.

Procedure:

Compare minimum-load and maximum-load mapping results, temperature distribution, routine door-opening recovery and monitoring records.

Acceptance Criteria:

- All selected load configurations meet approved acceptance criteria.
- Routine operating conditions do not result in unacceptable temperature exposure.
- Critical storage locations and operating limitations are documented.
- Equipment performance is consistent with approved user requirements.

Actual Result: Pending

Status: Not Executed

## 11. Temperature Data Analysis

### Average Temperature

Average Temperature = Sum of recorded temperatures / Number of readings

### Minimum Temperature

Minimum Temperature = Lowest valid recorded temperature

### Maximum Temperature

Maximum Temperature = Highest valid recorded temperature

### Temperature Spread

Temperature Spread = Maximum simultaneous logger temperature - Minimum simultaneous logger temperature

### Recovery Time

Recovery Time = Time at which all applicable loggers return to the specified range - Door closure time

### Percentage of Readings Within Range

Percentage Within Range = (Number of valid readings within range / Total valid readings) × 100

### Data Completeness

Data Completeness = (Number of unique valid records received / Number of expected records) × 100

### Expected Temperature Records

Expected Records = Number of Loggers × Study Duration in Minutes / Recording Interval in Minutes

For one 72-hour mapping study:

Expected Records = 9 × 72 × 60 / 1

Expected Records = 38,880

For two 72-hour mapping studies:

Total Expected Records = 77,760

The calculation assumes one reading per minute per logger and excludes an additional endpoint reading.

## 12. Temperature Mapping Results Template

| Logger ID | Minimum (°C) | Maximum (°C) | Average (°C) | Excursions | Status |
|---|---|---|---|---|---|
| DL-01 | Pending | Pending | Pending | Pending | Not Executed |
| DL-02 | Pending | Pending | Pending | Pending | Not Executed |
| DL-03 | Pending | Pending | Pending | Pending | Not Executed |
| DL-04 | Pending | Pending | Pending | Pending | Not Executed |
| DL-05 | Pending | Pending | Pending | Pending | Not Executed |
| DL-06 | Pending | Pending | Pending | Pending | Not Executed |
| DL-07 | Pending | Pending | Pending | Pending | Not Executed |
| DL-08 | Pending | Pending | Pending | Pending | Not Executed |
| DL-09 | Pending | Pending | Pending | Pending | Not Executed |

A separate results table shall be completed for each load configuration.

## 13. OQ and PQ Comparison

| Parameter | OQ | PQ |
|---|---|---|
| Chamber Condition | Empty | Representative loaded conditions |
| Mapping Duration | 24 hours | 72 hours per configuration |
| Recording Interval | 1 minute | 1 minute |
| Temperature Setpoint | 5°C | 5°C |
| Temperature Range | 2°C to 8°C | 2°C to 8°C |
| Door Opening | Controlled challenge | Representative routine operation |
| Power Failure | Controlled challenge | Repeated only if justified by risk assessment |
| Alarm Verification | Functional challenge | Routine monitoring and verification as applicable |
| Hot and Cold Spots | Initial identification | Verification under loaded conditions |
| Primary Objective | Functional operation | Consistent performance |

## 14. Deviation Management

Any failure to meet predefined acceptance criteria shall be documented as a deviation.

| Deviation ID | Related Test | Description | Impact Assessment | CAPA | Status |
|---|---|---|---|---|---|
| To be assigned | Pending | Pending | Pending | Pending | Not Executed |

Deviations shall be investigated, evaluated and appropriately resolved or formally assessed before qualification acceptance.

## 15. Overall Acceptance Criteria

Performance Qualification shall be considered satisfactory when:

- All applicable PQ tests meet predefined acceptance criteria.
- Loaded chamber temperature distribution is acceptable.
- All selected load configurations are successfully evaluated.
- Routine door-opening and recovery requirements are satisfied.
- Critical hot and cold locations are documented.
- Temperature monitoring records are complete and retrievable.
- Deviations are appropriately resolved or formally assessed.
- Supporting evidence and qualification results are reviewed and approved.

## 16. Qualification Summary

| Parameter | Result |
|---|---|
| Total Planned PQ Tests | 9 |
| Executed Tests | Not Executed |
| Passed Tests | Pending |
| Failed Tests | Pending |
| Minimum Load Mapping | Pending |
| Maximum Load Mapping | Pending |
| Deviations | Pending |
| Overall PQ Status | Draft Protocol |
| Equipment Release Recommendation | Pending Qualification Completion |

## 17. Conclusion

This Performance Qualification protocol establishes a structured approach to evaluating the consistent performance of pharmaceutical refrigerator REF-001 under representative loaded conditions.

Successful execution, data analysis, deviation assessment and appropriate approval would provide documented evidence supporting equipment suitability for its intended use.

## 18. Approval

| Responsibility | Name | Signature | Date |
|---|---|---|---|
| Prepared By - Validation | Pending | Pending | Pending |
| Reviewed By - Engineering | Pending | Pending | Pending |
| Reviewed By - Quality Assurance | Pending | Pending | Pending |
| Approved By - Quality Assurance | Pending | Pending | Pending |

## 19. Revision History

| Version | Description |
|---|---|
| 1.0 | Initial draft of Performance Qualification protocol |

## Disclaimer

This document is part of an independent educational pharmaceutical validation portfolio project.

Equipment specifications, load configurations, study durations and acceptance criteria are proposed for simulation purposes.

No actual equipment testing, GMP qualification execution, Quality Assurance approval or regulatory certification has been performed.
