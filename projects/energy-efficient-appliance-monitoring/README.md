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

## Reference-informed technical design

The project presentation now follows a more complete embedded-IoT project structure: sensing → firmware → communication → dashboard → analytics. This adapts the kind of end-to-end system breakdown shown in Rahul G's portfolio, while keeping the application focused on appliance energy use.

**Proposed technical stack (not yet implemented):**
- **Sensing:** isolated energy-meter module exposing documented voltage, current, active-power and energy readings.
- **Controller:** ESP32-class board; Embedded C/C++ acquisition and sample validation.
- **Communication:** Wi-Fi with MQTT telemetry; HTTPS can be used for API requests.
- **Application:** Python service, time-series storage and a dashboard for live power, cumulative kWh and daily usage.
- **Analytics:** start with rolling averages and baseline deviations; only evaluate an ML model after collecting and labelling representative appliance data.

**Engineering details to develop:** device identity, timestamp synchronisation, missing/stale sample handling, calibration checks, per-appliance energy aggregation and configurable alert thresholds. ML is a later extension, not a current capability.

## Reference-based design enhancements

The relevant ideas from Rahul G's **Air Purification Monitor** and **Smart Water Testing Kit** are the sensor-to-controller-to-dashboard pattern and continuous measurement with clear status indicators. Adapted here to electrical energy measurement; unrelated water/air sensors are not included.

### Functional modules
1. **Meter interface:** read voltage, current, active power, power factor and cumulative energy from a certified isolated metering module.
2. **Sampling and quality checks:** timestamp each sample; reject invalid ranges; flag missing, stale or implausible readings.
3. **Energy calculations:** calculate interval energy from measured power and elapsed time; aggregate appliance-wise Wh/kWh by hour and day.
4. **Connectivity:** publish device ID, timestamp and measurement fields over MQTT; retain a local buffer if the network is unavailable.
5. **Dashboard:** show live power, daily energy, historical trends, device online status and configurable high-consumption alerts.
6. **Analytics extension:** compare usage against a rolling baseline; evaluate ML only after collecting a labelled dataset.

### Example dashboard indicators
- Live voltage (V), current (A), active power (W) and power factor.
- Daily and weekly energy (kWh).
- Peak demand and appliance online/offline status.
- Data-quality and high-consumption alerts.

### Development and verification sequence
Meter-data simulator → calculation tests → MQTT message-format test → dashboard with synthetic data → isolated meter integration → calibration against a reference instrument. Only the first software-starter stage is represented in this repository today.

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
