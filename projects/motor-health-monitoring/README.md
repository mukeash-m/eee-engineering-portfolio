# Intelligent Motor Health Monitoring & Predictive Maintenance

**Domain:** Electrical machines · Embedded systems · Condition monitoring  
**Stage:** Concept definition + rule-based Python starter simulation

## Problem and objective
Electrical loading, temperature rise and mechanical vibration can provide useful motor-condition indicators. This concept combines these measurements to flag unusual operating conditions for technician review. It is not a certified motor-protection relay.

## Working principle
1. Rated voltage/current transducers and suitable temperature/vibration sensors provide isolated signals.
2. An STM32-class MCU (candidate) samples the conditioned inputs.
3. Embedded C/C++ firmware performs range checks, filtering and feature extraction.
4. RMS electrical values, temperature trends and vibration features are compared with motor-specific baselines and documented limits.
5. A display or logger records condition flags and operating context for engineering review.

## Hardware / software breakdown
| Layer | Candidate | Role |
|---|---|---|
| Electrical sensing | Rated voltage/current transducers | Electrical operating parameters |
| Thermal sensing | Contact temperature sensor | Temperature trend |
| Vibration | MEMS accelerometer / industrial transmitter | Vibration indicators |
| Controller | STM32; ESP32 connectivity option | Acquisition |
| Firmware | Embedded C/C++ | Sampling, filtering, feature extraction |
| Analysis | RMS/trend features and threshold rules | Condition flags |
| Output | Display/logger; dashboard later | Review and records |

**Data flow:** Motor → sensors → isolated conditioning → MCU → filtering/features → condition flags → logger/display.

## Monitoring indicators
- **Voltage/current:** supply and loading deviations; phase imbalance needs suitable multi-phase measurement.
- **Temperature:** thermal trend at a defined measurement point.
- **Vibration:** RMS/peak features; frequency analysis is a possible extension.

These indicators do not independently prove a fault. Limits depend on motor rating, operating conditions, manufacturer guidance and measured baselines.

## Reference-informed technical design

The project now uses a motor-protection-controller style workflow: acquire electrical and mechanical indicators, calculate condition features, apply transparent decision rules and report an alarm for human review. The design is adapted to a monitoring/predictive-maintenance learning project; it is not presented as a completed protection controller.

**Proposed technical stack (not yet implemented):**
- **Sensing:** suitably rated isolated voltage/current transducers, a motor-surface temperature sensor and a vibration sensor.
- **Controller:** STM32-class MCU with conditioned analogue/digital inputs.
- **Firmware:** Embedded C/C++ sampling, plausibility checks, filtering and feature extraction.
- **Condition features:** RMS current/voltage, temperature trend/rate of rise and vibration RMS/peak indicators.
- **Decision/output:** motor-specific baseline and threshold rules, status display/serial logger and timestamped event records; a dashboard is a later extension.

**Engineering details to develop:** sensor calibration, sampling-rate selection, phase-aware measurement where applicable, threshold hysteresis, alarm persistence, fault-event logging and false-alarm evaluation. A relay trip or certified protection function is deliberately outside the current scope.

## Reference-based design enhancements

This project adapts the motor-monitoring and protection workflow represented by Rahul G's **Motor Protection Controller**: monitor electrical loading and motor condition, detect abnormal patterns, and raise a clear warning. It also borrows the multi-sensor health-indicator approach from the **Bike Health Monitor**, adapted for an industrial motor. It is a monitoring demonstrator, not a protection relay.

### Functional modules
1. **Electrical acquisition:** measure isolated phase voltage/current using suitably rated transducers; calculate RMS values and estimate loading.
2. **Thermal acquisition:** sample motor/frame temperature and track both absolute temperature and rate of rise.
3. **Vibration acquisition:** sample accelerometer data and calculate RMS and peak indicators; frequency-domain analysis is a future extension.
4. **Signal conditioning:** apply range checks, filtering, sensor-fault detection and timestamping before feature calculation.
5. **Condition assessment:** compare indicators with motor-specific baseline and configurable warning limits; use hysteresis and persistence to reduce alarm chatter.
6. **Event reporting:** show Normal / Warning / Sensor Fault states and log timestamp, measured features and triggered rule.

### Example condition flags
- Overcurrent / abnormal loading.
- Undervoltage or voltage deviation (phase imbalance only with appropriate multi-phase sensing).
- High temperature / rapid temperature rise.
- Elevated vibration RMS or peak.
- Sensor disconnected, stale or out-of-range.

### Development and verification sequence
Synthetic signal generation → RMS/filtering unit tests → threshold and hysteresis tests → event-log validation → sensor calibration → supervised bench evaluation against reference instruments. No motor protection trip or real motor test is implemented here.

## Repository resources
- [Architecture](docs/architecture.md) · [Conceptual interface diagram](docs/wiring-block-diagram.md) · [Python starter simulation](simulation/motor_monitor.py)

## Run
```bash
python simulation/motor_monitor.py
```
The script evaluates synthetic inputs against illustrative thresholds. It is not a trained predictive-maintenance model.

## Validation and safety
Verify sensors against references; establish baselines across operating conditions; test alerts with generated data before supervised bench tests; compare trends with independent instruments; assess false alarms and missed detections on labelled data.

**Status / limitations:** Documentation and software-only threshold simulation. No motor test bench, installed sensors, live motor data, predictive model, diagnostic accuracy or protection certification is claimed. Never connect motor power circuits directly to an MCU. This monitor must not replace certified overload, short-circuit or earth-fault protection.
