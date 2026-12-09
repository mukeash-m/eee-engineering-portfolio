# Automotive Embedded Diagnostic & Health Monitoring

**Domain:** Automotive electronics · Embedded firmware · Sensor data  
**Status:** Concept definition + threshold-based Python starter simulation

## Problem and objective
Changes in RPM, temperature and vibration can provide indicators of abnormal subsystem behaviour. This concept outlines non-safety-critical monitoring that validates inputs and presents diagnostic flags for human review.

## System operation
1. Sensors or documented read-only vehicle data interfaces provide RPM, temperature and vibration information.
2. Automotive-suitable signal conditioning protects and scales inputs.
3. An STM32-class MCU (candidate) samples signals.
4. Embedded C/C++ firmware performs range/plausibility checks and filtering.
5. Simple diagnostic rules produce timestamped flags for a display or logger.
6. A technician reviews events with manufacturer service procedures.

## Hardware and software split
| Layer | Candidate design | Status |
|---|---|---|
| Controller | STM32-class MCU | Candidate |
| Inputs | RPM pickup, temperature and vibration sensors | Not selected |
| Vehicle data | Read-only documented OBD-II/CAN gateway | Future option only |
| Firmware | Embedded C/C++ acquisition and plausibility checks | Proposed |
| Prototype output | Serial monitor / small display | Proposed |
| Analysis | Python log review and plotting | Future extension |

**Data path:** sensors/read-only source → protected conditioning → MCU → validation/diagnostic rules → display/logger → technician review.

## Planned functions
- RPM range and rate-of-change checks.
- Temperature warnings based on the monitored subsystem.
- Vibration flags for further inspection.
- Timestamped event logging.
- Strict separation from safety-critical vehicle control.

## Repository resources
- [Architecture](docs/architecture.md) · [Conceptual interface diagram](docs/wiring-block-diagram.md) · [Python starter simulation](simulation/vehicle_diagnostics.py)

## Run
```bash
python simulation/vehicle_diagnostics.py
```
The script uses synthetic values and threshold rules. It is not connected to a vehicle, ECU, OBD-II/CAN network or physical sensor.

## Validation and safety
Test input scaling and plausibility with generated vectors; verify sensor limits and protection from manufacturer documentation; compare logs with independent instruments in a controlled bench setup; assess false alerts and missed events on labelled data. Keep experiments read-only and isolated.

**Not claimed:** vehicle integration, ECU firmware, OBD/CAN implementation, road testing, validated fault detection or automotive safety qualification. Do not connect experimental circuits to safety-critical systems or command actuators.
