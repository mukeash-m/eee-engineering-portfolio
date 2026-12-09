# Automotive Embedded Diagnostic & Health Monitoring

**Domain:** Automotive electronics · Embedded firmware · Sensor data  
**Stage:** Concept definition + threshold-based Python starter simulation

## Problem and objective
Changes in RPM, temperature and vibration can provide indicators of abnormal subsystem behaviour. This concept outlines non-safety-critical monitoring that validates inputs and presents diagnostic flags for human review.

## Working principle
1. Sensors or documented read-only vehicle data interfaces provide RPM, temperature and vibration information.
2. Automotive-suitable signal conditioning protects and scales inputs.
3. An STM32-class MCU (candidate) samples signals.
4. Embedded C/C++ firmware performs range/plausibility checks and filtering.
5. Simple diagnostic rules produce timestamped flags for a display or logger.
6. A technician reviews events with manufacturer service procedures.

## Hardware / software breakdown
| Layer | Candidate | Role |
|---|---|---|
| Controller | STM32-class MCU | Embedded acquisition |
| Inputs | RPM pickup, temperature and vibration sensors | Operating indicators |
| Vehicle data | Read-only documented OBD-II/CAN gateway | Future option only |
| Firmware | Embedded C/C++ | Acquisition, validation and rules |
| Output | Serial monitor / small display | Diagnostic status |
| Analysis | Python log review and plotting | Future extension |

**Data flow:** Sensors/read-only source → protected conditioning → MCU → validation/diagnostic rules → display/logger → technician review.

## Planned functions
- RPM range and rate-of-change checks.
- Temperature warnings for the monitored subsystem.
- Vibration flags for further inspection.
- Timestamped event logging.
- Strict separation from safety-critical vehicle control.

## Reference-informed technical design

The project now follows a compact vehicle-health-monitoring workflow similar in structure to the bike health-monitoring example in Rahul G's portfolio: capture operating indicators, validate and filter signals, detect out-of-range behaviour, and log diagnostic events.

**Proposed technical stack (not yet implemented):**
- **Inputs:** RPM pickup, temperature sensor and vibration sensor, or documented read-only vehicle data where available.
- **Controller:** STM32-class MCU; protected signal-conditioning and input interfaces suitable for the automotive environment.
- **Firmware:** Embedded C/C++ acquisition, range/plausibility checks, filtering and threshold-based diagnostic flags.
- **Output:** serial monitor or small display with timestamped event log; Python plotting can be added for offline review.
- **Vehicle network:** read-only OBD-II/CAN data is a possible future input only after confirming the interface and supported parameters.

**Engineering details to develop:** RPM pulse measurement, sensor scaling, temperature warning thresholds from component documentation, vibration feature extraction, stale-signal detection and diagnostic event history. This remains non-safety-critical monitoring; no ECU control, actuator command or road-tested integration is claimed.

## Reference-based design enhancements

This project adapts the multi-sensor condition-monitoring pattern from Rahul G's **Bike Health Monitor** for a non-safety-critical automotive diagnostic demonstrator. It combines operating indicators and diagnostic event logging; it does not claim a production vehicle system or ECU integration.

### Functional modules
1. **RPM acquisition:** measure pulse frequency from a suitable pickup or consume documented read-only vehicle data; convert pulse rate to RPM using the configured pulses-per-revolution value.
2. **Temperature acquisition:** read a suitably ranged sensor or documented read-only parameter and check valid operating range.
3. **Vibration acquisition:** sample an accelerometer and calculate RMS/peak indicators for abnormal vibration screening.
4. **Embedded processing:** STM32-class firmware candidate with input protection, filtering, timestamping and plausibility checks.
5. **Diagnostic rules:** apply configurable warning thresholds, rate-of-change checks and persistence to reduce transient false alerts.
6. **Event log and display:** record event time, input values, diagnostic code and status for technician review.

### Example diagnostic indicators
- RPM below/above configured operating band.
- Unexpected RPM fluctuation or rate of change.
- High temperature or rapid temperature rise.
- Elevated vibration RMS/peak.
- Invalid, stale or disconnected sensor input.

### Development and verification sequence
Synthetic input generation → RPM conversion and threshold tests → filtering and event-log tests → sensor calibration → supervised bench validation. OBD-II/CAN remains a read-only future input option; no actuator control, ECU modification or road testing is claimed.

## Repository resources
- [Architecture](docs/architecture.md) · [Conceptual interface diagram](docs/wiring-block-diagram.md) · [Python starter simulation](simulation/vehicle_diagnostics.py)

## Run
```bash
python simulation/vehicle_diagnostics.py
```
The script uses synthetic values and threshold rules. It is not connected to a vehicle, ECU, OBD-II/CAN network or physical sensor.

## Validation and safety
Test input scaling and plausibility with generated vectors; verify sensor limits and protection from manufacturer documentation; compare logs with independent instruments in a controlled bench setup; assess false alerts and missed events on labelled data. Keep experiments read-only and isolated.

**Status / limitations:** Documentation and software-only simulation. No vehicle integration, ECU firmware, OBD/CAN implementation, road testing, validated fault detection or automotive safety qualification is claimed. Do not connect experimental circuits to safety-critical systems or command actuators.
