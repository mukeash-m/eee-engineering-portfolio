# Automotive Embedded Diagnostic & Health Monitoring

## Overview

An embedded-systems project scope for observing engine RPM, vibration, and temperature indicators to help identify abnormal operating behaviour.

## Objectives

- Process illustrative RPM, temperature, and vibration readings.
- Flag readings that cross configurable example limits.
- Provide a starting point for future embedded sensor integration and diagnostics.

## Repository resources

- [System architecture](docs/architecture.md)
- [Conceptual wiring/block diagram](docs/wiring-block-diagram.md)
- [Python starter simulation](simulation/vehicle_diagnostics.py)

## Run

```bash
python simulation/vehicle_diagnostics.py
```

The script uses synthetic values and simple threshold rules. It is not connected to a vehicle, ECU, OBD interface, or physical sensor and is not a safety-related diagnostic system.

## Status and safety

**Documentation plus educational software starter.** No vehicle integration, validated fault detection, automotive qualification, or safety certification is claimed. Future vehicle interfaces must be designed for the specific vehicle electrical environment and must not interfere with safety-critical systems.
