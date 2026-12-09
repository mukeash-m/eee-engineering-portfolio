# Energy Efficient Electrical Appliances Monitoring Using ML and IoT

**Domain:** Electrical measurement · Embedded IoT · Energy analytics  
**Status:** Concept definition + Python starter simulation

## Problem and objective
Appliance-level electricity use is not always visible. This concept turns electrical measurements into appliance-level energy summaries and usage trends, creating a foundation for energy-awareness and later analytics.

## System operation
1. A certified isolated energy meter measures voltage, current, power and energy.
2. An ESP32-class or Arduino-compatible controller reads the meter's documented low-voltage interface.
3. Embedded C/C++ firmware validates readings, timestamps samples and calculates power/energy summaries.
4. Wi-Fi transfers records through a proposed MQTT or HTTPS interface to a Python API/data store.
5. A web dashboard presents live values, daily/weekly trends and configurable high-consumption notifications.
6. Statistical usage analysis comes first; ML can be evaluated only after a representative labelled dataset exists.

## Hardware and software split
| Layer | Candidate design | Status |
|---|---|---|
| Measurement | Certified isolated energy meter | Not selected |
| Controller | ESP32 / Arduino-class MCU | Candidate |
| Firmware | Embedded C/C++ | Proposed |
| Connectivity | Wi-Fi, MQTT / HTTPS | Proposed |
| Backend | Python API and data storage | Proposed |
| Dashboard | Power, energy and trend views | Proposed |
| Analytics | Statistical baselines, later ML | Future work |

**Data path:** meter → MCU firmware → network → API/storage → dashboard/analytics.

## Planned features
- Appliance-wise power and energy visibility.
- Daily and weekly usage summaries.
- High-consumption alerts.
- Missing, stale and implausible sample checks.
- Future comparison of statistical baselines with ML classification.

## Repository resources
- [Architecture](docs/architecture.md) · [Conceptual interface diagram](docs/wiring-block-diagram.md) · [Python starter simulation](simulation/energy_monitor.py)

## Run
```bash
python simulation/energy_monitor.py
```
The script uses synthetic values to demonstrate active-power and accumulated-energy calculations. It has no meter, network, backend, dashboard or trained ML connection.

## Validation and future work
Check calculations against hand-worked cases and a reference meter; verify timestamp and missing-data handling; compare energy totals with an independent instrument; collect consented representative data before evaluating analytics. Report uncertainty and dataset limitations.

**Not claimed:** assembled hardware, real-time IoT, cloud deployment, measured savings, collected dataset or trained ML model. This is not a mains wiring guide. Never connect mains directly to an MCU, breadboard, USB port or GPIO; use certified isolated equipment and qualified installation.
