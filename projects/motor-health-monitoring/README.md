# Intelligent Motor Health Monitoring & Predictive Maintenance

**Domain:** Electrical machines · Embedded systems · Condition monitoring  
**Status:** Concept definition + rule-based Python starter simulation

## Problem and objective
Electrical loading, temperature rise and mechanical vibration can provide useful condition indicators. This concept combines these measurements to flag abnormal operating conditions for technician review. It is not a certified motor-protection relay.

## System operation
1. Rated voltage/current transducers and suitable temperature/vibration sensors provide isolated signals.
2. An STM32-class MCU (candidate) samples the conditioned inputs.
3. Embedded C/C++ firmware performs range checks, filtering and feature extraction.
4. RMS electrical values, temperature trends and vibration features are compared with motor-specific baselines and documented limits.
5. Local display or data logger records condition flags and operating context for engineering review.

## Hardware and software split
| Layer | Candidate design | Status |
|---|---|---|
| Electrical sensing | Rated voltage/current transducers | Not selected |
| Thermal sensing | Contact temperature sensor | Not selected |
| Vibration | MEMS accelerometer / industrial transmitter | Not selected |
| Controller | STM32; ESP32 connectivity option | Candidate |
| Firmware | Embedded C/C++ acquisition and filtering | Proposed |
| Analysis | RMS/trend features and transparent threshold rules | Simple illustrative Python rules only |
| Output | Display/logger; dashboard later | Proposed |

**Data path:** motor → sensors → isolated conditioning → MCU → filtering/features → condition flags → logger/display.

## Indicators
- Voltage/current: supply and loading deviations; phase imbalance requires suitable multi-phase measurement.
- Temperature: thermal trend at a defined measurement point.
- Vibration: RMS/peak and, later, frequency-domain features.
These indicators do not independently prove a fault. Limits depend on motor rating, operating conditions, manufacturer data and measured baselines.

## Repository resources
- [Architecture](docs/architecture.md) · [Conceptual interface diagram](docs/wiring-block-diagram.md) · [Python starter simulation](simulation/motor_monitor.py)

## Run
```bash
python simulation/motor_monitor.py
```
The script evaluates synthetic inputs against illustrative thresholds. It is not a trained predictive-maintenance model.

## Validation and safety
Verify sensors against references; establish baselines across operating conditions; test alerts with generated data before supervised bench tests; compare vibration/thermal trends with independent instruments; assess false alarms and missed detections on labelled data.

**Not claimed:** motor test bench, installed sensors, live motor data, predictive model, diagnostic accuracy or protection certification. Never connect motor power circuits directly to an MCU. This monitor must not replace certified overload, short-circuit or earth-fault protection.
