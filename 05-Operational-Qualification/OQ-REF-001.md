# Operational Qualification (OQ)

## 1. Document Information

| Parameter | Details |
|---|---|
| Document ID | OQ-REF-001 |
| Version | 1.0 |
| Equipment ID | REF-001 |
| Equipment Name | Pharmaceutical Refrigerator |
| Chamber Capacity | 300 Liters |
| Operating Range | 2°C to 8°C |
| Temperature Setpoint | 5°C |
| Reference Data Logger | Ellab TrackSense Pro |
| Reference Documents | URS-REF-001, FMEA-REF-001, DQ-REF-001, IQ-REF-001 |
| Department | Quality Assurance / Validation |
| Document Status | Draft |
| Project Type | Simulated Qualification Study |

## 2. Purpose

The purpose of Operational Qualification is to verify and document that pharmaceutical refrigerator REF-001 operates according to its intended functional requirements under defined operating and challenge conditions.

## 3. Scope

This protocol covers:

- Equipment startup and shutdown.
- Control panel and temperature setpoint verification.
- Temperature sensor verification.
- Local and remote alarm verification.
- Empty chamber temperature mapping.
- Hot and cold spot identification.
- Door-opening challenge study.
- Power failure and restoration study.
- Temperature recovery assessment.
- Electronic data recording and access control verification.

## 4. Reference Documents

- User Requirements Specification (URS-REF-001)
- Risk Assessment (FMEA-REF-001)
- Design Qualification (DQ-REF-001)
- Installation Qualification (IQ-REF-001)
- Manufacturer Operation and Maintenance Manual
- Applicable Calibration Certificates
- EU GMP Annex 15
- FDA 21 CFR Part 211
- ICH Q9(R1)
- Applicable Standard Operating Procedures

## 5. Qualification Prerequisites

| Requirement | Acceptance Criteria | Status |
|---|---|---|
| Installation Qualification | Completed and reviewed | Pending |
| Critical IQ Deviations | Resolved or formally assessed | Pending |
| Temperature Sensors | Valid calibration evidence | Pending |
| Mapping Data Loggers | Valid traceable calibration | Pending |
| Equipment SOPs | Available and suitable for execution | Pending |
| Personnel Training | Documented before execution | Pending |
| OQ Protocol | Reviewed and approved before execution | Pending |
| Equipment Condition | Clean, empty and ready for testing | Pending |

## 6. Test Instruments

| Instrument | Application | Proposed Requirement |
|---|---|---|
| Ellab TrackSense Pro Data Loggers | Temperature mapping | Accuracy of ±0.5°C or better |
| Calibrated Reference Thermometer | Sensor verification | Suitable accuracy and calibration range |
| Timer | Challenge duration and recovery time | Verified timing accuracy |
| Data Analysis Software | Temperature data review | Accurate calculations and record handling |

All measuring instruments shall have valid calibration or verification evidence appropriate to their intended use.

## 7. Proposed Study Parameters

| Parameter | Proposed Value |
|---|---|
| Temperature Setpoint | 5°C |
| Normal Operating Range | 2°C to 8°C |
| Number of Mapping Data Loggers | 9 |
| Empty Chamber Mapping Duration | 24 hours |
| Stabilization Period | Minimum 2 hours and until stable |
| Mapping Recording Interval | 1 minute |
| Door-Opening Duration | 1 minute |
| Door-Opening Recovery Limit | 15 minutes |
| Power Failure Challenge Duration | 30 minutes |
| Power Restoration Recovery Limit | 30 minutes |
| High Temperature Alarm Setpoint | 8°C |
| Low Temperature Alarm Setpoint | 2°C |
| Door-Open Alarm Delay | 60 seconds |
| Remote Alarm Notification Limit | Within 60 seconds of local alarm activation |

These parameters are proposed for this simulated study. Actual values shall be justified based on equipment specifications, product requirements, risk assessment and approved site procedures.

## 8. Functional Verification Tests

### OQ-01: Power ON/OFF Verification

Purpose:

Verify that the refrigerator starts and shuts down correctly.

Procedure:

Switch ON the refrigerator and observe the controller, display, refrigeration system and circulation fan. Perform a controlled shutdown and restart according to the operating procedure.

Acceptance Criteria:

- Equipment starts and shuts down correctly.
- No unexpected fault messages are observed.
- Equipment resumes normal operation following restart.

Actual Result: Pending

Status: Not Executed

### OQ-02: Control Panel Verification

Purpose:

Verify the functionality of the equipment control panel.

Procedure:

Check the temperature display, control buttons, status indicators, alarm indicators and available operating functions.

Acceptance Criteria:

- All applicable controls and indicators function correctly.
- Displayed information is readable and consistent with equipment status.

Actual Result: Pending

Status: Not Executed

### OQ-03: Temperature Setpoint Verification

Purpose:

Verify that the temperature controller accepts and maintains the required operating setpoint.

Procedure:

Set the refrigerator temperature to 5°C. Allow the equipment to stabilize and verify the displayed setpoint and chamber temperature.

Acceptance Criteria:

- The controller accepts and retains the 5°C setpoint.
- Chamber temperature remains within 2°C to 8°C following stabilization.

Actual Result: Pending

Status: Not Executed

### OQ-04: Temperature Sensor Verification

Purpose:

Verify the accuracy of the installed temperature measurement system.

Procedure:

Compare the installed sensor reading against a calibrated reference thermometer positioned at a representative location near the installed sensor. Record readings after stabilization.

Acceptance Criteria:

- Difference between the installed sensor and reference instrument does not exceed the proposed tolerance of ±0.5°C.
- Calibration evidence is available and valid.
- Measurement uncertainty is considered during evaluation.

Actual Result: Pending

Status: Not Executed

## 9. Alarm Verification Tests

### OQ-05: High Temperature Alarm Verification

Purpose:

Verify that the refrigerator generates an alarm when temperature exceeds the upper alarm threshold.

Procedure:

Using an approved sensor simulation or controlled temperature challenge, increase the measured temperature above the configured high-temperature alarm threshold of 8°C. Record alarm activation and reset behavior.

Acceptance Criteria:

- High-temperature alarm activates at the configured threshold within the specified alarm delay and measurement tolerance.
- Audible and visual indications function correctly.
- Alarm reset or acknowledgment functions as designed.

Actual Result: Pending

Status: Not Executed

### OQ-06: Low Temperature Alarm Verification

Purpose:

Verify that the refrigerator generates an alarm when temperature falls below the lower alarm threshold.

Procedure:

Using an approved sensor simulation or controlled temperature challenge, decrease the measured temperature below the configured low-temperature alarm threshold of 2°C. Record alarm activation and reset behavior.

Acceptance Criteria:

- Low-temperature alarm activates at the configured threshold within the specified alarm delay and measurement tolerance.
- Audible and visual indications function correctly.
- Alarm reset or acknowledgment functions as designed.

Actual Result: Pending

Status: Not Executed

### OQ-07: Door-Open Alarm Verification

Purpose:

Verify that prolonged door opening generates an alarm.

Procedure:

Open the refrigerator door and maintain the open condition until the configured alarm delay is reached. Record the alarm activation time and close the door.

Acceptance Criteria:

- Door-open alarm activates at the proposed 60-second delay, within the approved timing tolerance.
- Alarm clears or can be acknowledged according to system design.

Actual Result: Pending

Status: Not Executed

### OQ-08: Remote Alarm Verification

Purpose:

Verify that alarm notifications are transmitted to the designated remote monitoring system.

Procedure:

Individually initiate applicable high-temperature, low-temperature, door-open and power failure alarms. Verify notification receipt at the designated monitoring system.

Acceptance Criteria:

- Applicable remote notifications are received.
- Notification is received within 60 seconds of local alarm activation or the applicable power failure event.
- Equipment identification, alarm type and event timestamp are correct.

Actual Result: Pending

Status: Not Executed

## 10. Empty Chamber Temperature Mapping

### OQ-09: Temperature Distribution Study

Purpose:

Evaluate temperature distribution and uniformity throughout the usable storage area under empty chamber conditions.

Procedure:

1. Verify calibration status of all nine data loggers.
2. Configure each logger with a recording interval of one minute.
3. Synchronize logger timestamps.
4. Position the loggers at predefined representative chamber locations.
5. Set the refrigerator temperature to 5°C.
6. Allow the chamber to stabilize for at least two hours and until stable operating conditions are demonstrated.
7. Record temperature data continuously for 24 hours after stabilization.
8. Download and preserve the raw temperature data.
9. Analyze minimum, maximum, average and standard deviation for each logger.
10. Evaluate temperature excursions and distribution.

Proposed Logger Placement:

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

Logger positions shall be within the usable storage area without direct contact with chamber walls or cooling surfaces.

Additional locations may be required near the door, air outlet, return air path or control sensor based on the equipment design and risk assessment.

Study Duration: 24 hours after stabilization

Recording Interval: 1 minute

Acceptance Criteria:

- All valid logger readings remain within 2°C to 8°C during the defined steady-state mapping period.
- No unexplained missing data or temperature excursions occur.
- Temperature distribution and critical locations are documented.
- Measurement uncertainty is considered according to the defined decision rule.

Actual Result: Pending

Status: Not Executed

### OQ-10: Hot and Cold Spot Identification

Purpose:

Identify the warmest and coldest representative locations within the refrigerator.

Procedure:

Review the minimum, maximum and average temperatures recorded by each logger during the empty chamber mapping study. Identify locations with the highest and lowest recorded temperatures and evaluate persistent temperature trends.

Acceptance Criteria:

- Hot and cold locations are identified and documented.
- All applicable locations remain within the specified operating range during steady-state mapping.
- Critical locations are considered during loaded mapping and routine monitoring assessment.

Actual Result: Pending

Status: Not Executed

## 11. Challenge Studies

### OQ-11: Door-Opening Challenge Study

Purpose:

Evaluate temperature changes and recovery following a representative door-opening event.

Procedure:

1. Stabilize the empty refrigerator at the 5°C setpoint.
2. Record baseline temperature data.
3. Open the refrigerator door for one minute.
4. Close the door and continue recording temperatures.
5. Determine the maximum temperature reached and recovery time.
6. Continue monitoring until all applicable loggers return to the specified range and remain stable.

Door-Opening Duration: 1 minute

Recording Interval: 1 minute

Proposed Recovery Limit: 15 minutes

Acceptance Criteria:

- All applicable logger readings return to 2°C to 8°C within 15 minutes after door closure.
- Temperature excursions and their durations are documented.
- No unexplained equipment malfunction occurs.

Actual Result: Pending

Status: Not Executed

### OQ-12: Power Failure Challenge Study

Purpose:

Evaluate temperature retention and equipment behavior during loss of electrical power.

Procedure:

1. Stabilize the refrigerator at the 5°C setpoint.
2. Verify independent data loggers are recording.
3. Interrupt the equipment power supply using an approved safe method.
4. Maintain the power interruption for 30 minutes with the door closed.
5. Record temperature changes and power failure notification.
6. Restore power and continue monitoring until stable operating conditions are achieved.

Power Failure Duration: 30 minutes

Recording Interval: 1 minute

Acceptance Criteria:

- Power failure notification functions as specified.
- Temperature data remain available from independent data loggers.
- Time to first temperature excursion, if any, is documented.
- Temperature retention is evaluated against justified product protection and contingency requirements.
- Equipment recovery meets the criteria defined in OQ-13.

Actual Result: Pending

Status: Not Executed

### OQ-13: Power Restoration and Recovery Verification

Purpose:

Verify equipment restart and temperature recovery following power restoration.

Procedure:

Following the power failure challenge, restore the electrical supply and observe controller startup, refrigeration system operation, setpoint retention and temperature recovery.

Recording Interval: 1 minute

Proposed Recovery Limit: 30 minutes

Acceptance Criteria:

- Equipment restarts automatically as required by the proposed design.
- The configured temperature setpoint is retained.
- All applicable logger readings return to 2°C to 8°C within 30 minutes after power restoration.
- No unexplained fault or data loss occurs.

Actual Result: Pending

Status: Not Executed

## 12. Data Recording and Integrity Verification

### OQ-14: Temperature Data Recording Verification

Purpose:

Verify that temperature records are accurately generated, stored and retrievable.

Procedure:

Review recorded temperature values, logger identification, timestamps, recording intervals and exported files. Compare selected records against the original data source.

Acceptance Criteria:

- Temperature records are complete and retrievable.
- Logger identification and timestamps are correct.
- Recording intervals match the configured settings.
- No unexplained missing or duplicate records are identified.
- Original records are preserved.

Actual Result: Pending

Status: Not Executed

### OQ-15: Access Control and Data Protection Verification

Purpose:

Verify protection of critical equipment settings and electronic records against unauthorized modification.

Procedure:

Evaluate available user access levels, restricted controller settings, record protection, backup and audit trail functionality where applicable.

Acceptance Criteria:

- Unauthorized users cannot modify critical settings.
- Temperature records are protected against unauthorized changes.
- Backup and retrieval functions operate as specified.
- Audit trail functionality is evaluated where applicable.

Actual Result: Pending

Status: Not Executed

## 13. Temperature Data Analysis

The following calculations will be performed using the simulated raw temperature data.

### Average Temperature

Average Temperature = Sum of recorded temperatures / Number of readings

### Temperature Spread

Temperature Spread = Maximum simultaneous logger temperature - Minimum simultaneous logger temperature

### Sensor Measurement Error

Measurement Error = Installed sensor reading - Reference instrument reading

### Recovery Time

Recovery Time = Time at which all applicable loggers return to the specified range - Challenge end time

### Temperature Excursion

An excursion is a valid recorded temperature outside the specified 2°C to 8°C range.

Challenge-related excursions shall be evaluated separately from steady-state mapping excursions.

## 14. Requirements Traceability

| OQ Test ID | Related URS | Related Risk |
|---|---|---|
| OQ-01 | URS-016, URS-020 | RA-003, RA-012 |
| OQ-02 | URS-005, URS-006 | RA-008 |
| OQ-03 | URS-001, URS-002 | RA-008 |
| OQ-04 | URS-015 | RA-002, RA-009 |
| OQ-05 | URS-009 | RA-001, RA-006 |
| OQ-06 | URS-010 | RA-007 |
| OQ-07 | URS-011 | RA-004 |
| OQ-08 | URS-009, URS-010, URS-011, URS-012 | RA-003, RA-004, RA-006, RA-007 |
| OQ-09 | URS-001, URS-004, URS-021 | RA-005, RA-011 |
| OQ-10 | URS-023 | RA-005 |
| OQ-11 | URS-024 | RA-004 |
| OQ-12 | URS-012, URS-025 | RA-003 |
| OQ-13 | URS-025 | RA-003 |
| OQ-14 | URS-013, URS-014, URS-033 | RA-010 |
| OQ-15 | URS-006, URS-014, URS-033 | RA-008, RA-015 |

Traceability assignments are preliminary and shall be reconciled during the final requirements traceability review.

## 15. Deviation Management

Any failure to meet predefined acceptance criteria shall be documented as a deviation.

| Deviation ID | Related Test | Description | Impact Assessment | CAPA | Status |
|---|---|---|---|---|---|
| To be assigned | Pending | Pending | Pending | Pending | Not Executed |

Deviations shall be investigated and appropriately resolved or formally assessed before qualification acceptance.

## 16. Qualification Summary

| Parameter | Result |
|---|---|
| Total Planned OQ Tests | 15 |
| Executed Tests | Not Executed |
| Passed Tests | Pending |
| Failed Tests | Pending |
| Deviations | Pending |
| Overall OQ Status | Draft Protocol |
| Recommendation for PQ | Pending OQ Completion and Review |

## 17. Overall Acceptance Criteria

Operational Qualification shall be considered satisfactory when:

- All applicable OQ tests meet predefined acceptance criteria.
- Equipment control and alarm functions operate as intended.
- Empty chamber temperature distribution is acceptable.
- Door-opening and power failure studies are evaluated.
- Temperature recovery requirements are satisfied.
- Temperature records are complete and retrievable.
- Deviations are documented and appropriately resolved.
- Supporting evidence and qualification results are reviewed.

## 18. Conclusion

This Operational Qualification protocol establishes a structured approach to evaluating the functional performance of pharmaceutical refrigerator REF-001.

Successful execution and review of the qualification results would provide the basis for proceeding to Performance Qualification under representative loaded conditions.

## 19. Approval

| Responsibility | Name | Signature | Date |
|---|---|---|---|
| Prepared By - Validation | Pending | Pending | Pending |
| Reviewed By - Engineering | Pending | Pending | Pending |
| Reviewed By - Quality Assurance | Pending | Pending | Pending |
| Approved By - Quality Assurance | Pending | Pending | Pending |

## 20. Revision History

| Version | Description |
|---|---|
| 1.0 | Initial draft of Operational Qualification protocol |

## Disclaimer

This document is part of an independent educational pharmaceutical validation portfolio project.

Equipment specifications, test durations, alarm thresholds, recovery limits and acceptance criteria are proposed for simulation purposes.

No actual equipment testing, GMP qualification execution, Quality Assurance approval or regulatory certification has been performed.
