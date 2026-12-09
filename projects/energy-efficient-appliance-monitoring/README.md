# Energy Efficient Electrical Appliances Monitoring Using ML and IoT

**Domain:** Electrical measurement · Embedded IoT · Energy analytics  
**Stage:** Concept definition + Python starter simulation

## Problem and objective
Appliance-level electricity use can be difficult to track continuously. This concept turns electrical measurements into appliance-level energy summaries and usage trends, providing a basis for energy awareness and later usage-pattern analysis.

## Working principle
1. A certified isolated energy meter measures voltage, current, power and energy.
2. An ESP32-class or Arduino-compatible controller reads the meter's documented low-voltage interface.
3. Embedded C/C++ firmware validates samples, timestamps readings and calculates power/energy summaries.
4. Wi-Fi transfers records through a proposed MQTT/HTTPS link to a Python API and data store.
5. A dashboard presents live values, daily/weekly trends and configurable consumption alerts.
6. Statistical baselines are evaluated first. ML is a future extension after a representative labelled dataset is collected.

## Hardware / software breakdown
| Layer | Candidate | Role |
|---|---|---|
| Measurement | Certified isolated energy meter | Voltage/current/power/energy data |
| Controller | ESP32 / Arduino-class MCU | Data acquisition and connectivity |
| Firmware | Embedded C/C++ | Validation, timestamps, calculations |
| Communication | Wi-Fi, MQTT / HTTPS | Transfer telemetry |
| Backend | Python API and data store | Store and serve readings |
| Interface | Web dashboard | Consumption trends and alerts |
| Analytics | Statistics; ML later | Usage-pattern exploration |

**Data flow:** Meter → MCU → network → API/storage → dashboard and analytics.

## Planned features
- Appliance-wise power and energy visibility.
- Daily and weekly consumption summaries.
- Configurable high-consumption alerts.
- Missing, stale and implausible sample checks.
- Future comparison of statistical baselines with ML classification.

## Repository resources
- [Architecture](docs/architecture.md) · [Conceptual interface diagram](docs/wiring-block-diagram.md) · [Python starter simulation](simulation/energy_monitor.py)

## Run
```bash
python simulation/energy_monitor.py
```
The simulation uses synthetic values to demonstrate active-power and accumulated-energy calculations. It is not connected to a meter, network, backend, dashboard or trained ML model.

## Validation plan
Check calculations against hand-worked cases and a reference meter; verify timestamps and missing-data handling; compare accumulated energy with an independent instrument; collect consented representative data before evaluating analytics.

**Status / limitations:** Documentation and software-only starter simulation. No assembled hardware, live IoT, cloud deployment, measured savings, dataset or trained ML model is claimed. Never connect mains directly to an MCU, breadboard, USB port or GPIO; use certified isolated equipment and qualified installation.
