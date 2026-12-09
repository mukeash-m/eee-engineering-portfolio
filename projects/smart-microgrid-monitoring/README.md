# Smart Microgrid Monitoring & Energy Management

**Domain:** Power systems · Renewable energy · Embedded monitoring  
**Stage:** Concept definition + simplified Python energy-balance simulation

## Problem and objective
A solar-plus-storage microgrid combines generation, battery storage and loads. This concept monitors energy flows and battery state to improve visibility and support supervisory energy-management studies.

## Working principle
1. Rated meters collect PV output, load demand and relevant bus quantities.
2. Documented battery-management telemetry provides state of charge and permitted operating limits.
3. A controller/gateway timestamps, validates and aggregates readings.
4. An energy-balance layer estimates interval surplus/deficit and checks SOC bounds.
5. A dashboard presents PV generation, demand, SOC and historical energy flows.
6. A supervisory layer may recommend charging/discharging or load-priority actions. Real actuation requires a separately engineered controller and protection design.

## Hardware / software breakdown
| Layer | Candidate | Role |
|---|---|---|
| Measurement | Rated meters and documented inverter/BMS interfaces | PV, load and bus data |
| Controller | STM32-class MCU / industrial controller | Acquisition and gateway |
| Communication | Modbus where supported; Ethernet/Wi-Fi gateway | Telemetry |
| Model | Python energy-balance simulation | Simplified energy calculations |
| Visualisation | Raspberry Pi or server-hosted dashboard | Optional monitoring interface |
| Protection | Certified protection/inverter functions | Required in real systems; not implemented |

**Data flow:** PV/inverter + battery/BMS + load meters → controller/gateway → energy balance and SOC checks → dashboard/operator.

## Planned functions
- PV generation, load and battery SOC monitoring.
- Interval energy surplus/deficit calculation.
- SOC operating-window checks.
- Advisory load-priority/charging recommendations.
- Historical energy-flow and event summaries.

## Reference-informed technical design

The project now emphasises the analytics layer of a microgrid, following the end-to-end monitoring approach illustrated by microgrid analytics projects such as TEVRON: combine generation, storage and load telemetry, calculate energy flows, and present useful operating indicators.

**Proposed technical stack (not yet implemented):**
- **Data sources:** PV inverter/meter, load meter and documented battery-management-system telemetry.
- **Interfaces:** Modbus RTU/TCP where supported by the equipment; an optional LoRa link may be considered for remote low-rate sensor nodes after a range and reliability assessment.
- **Controller/gateway:** industrial controller or STM32-class acquisition node with timestamping and data validation.
- **Analytics:** Python interval energy balance, SOC operating-window checks, estimated surplus/deficit and historical comparisons.
- **Dashboard:** PV generation, load demand, battery SOC, import/export (if measured) and energy-flow trends.

**Engineering details to develop:** unit consistency, interval alignment, conversion-loss assumptions, SOC bounds, communication-loss handling and advisory charge/load-priority recommendations. Any real battery or inverter actuation requires a separate engineered control and protection design and is not part of this simulation.

## Reference-based design enhancements

This project adapts the energy-flow and dashboard orientation of Rahul G's **TEVRON Microgrid Analytics** project. The focus is on presenting PV generation, storage and load data together, calculating energy balance and surfacing useful operating indicators—not copying a separate product or claiming a grid-connected deployment.

### Functional modules
1. **PV monitoring:** acquire PV inverter output power and interval energy.
2. **Battery monitoring:** read state of charge and permitted operating limits from documented BMS telemetry.
3. **Load monitoring:** acquire load demand and, where metered, grid import/export.
4. **Data gateway:** timestamp, validate and align readings from different devices; Modbus RTU/TCP is a candidate interface where supported.
5. **Energy analytics:** calculate interval surplus/deficit, energy totals, battery SOC bounds and simple estimated autonomy indicators.
6. **Dashboard:** display PV generation, load demand, battery SOC, energy balance and historical daily profiles.
7. **Advisory layer:** show suggested charging or load-priority actions; no physical control command is issued.

### Example calculations and dashboard indicators
- Net interval balance = PV energy − load energy (before explicitly modelled losses).
- Battery SOC operating-window warning.
- PV-to-load contribution and surplus/deficit trend.
- Daily generation, consumption and battery trend summaries.
- Missing telemetry and communication status.

### Development and verification sequence
Synthetic time-series generation → hand-checked energy-balance tests → SOC boundary tests → dashboard visualisation → compare against a trusted simulation or measured dataset. Converter dynamics, AC power flow, protection coordination and live battery control are outside current scope.

## Repository resources
- [Architecture](docs/architecture.md) · [Conceptual interface diagram](docs/wiring-block-diagram.md) · [Python starter simulation](simulation/microgrid_sim.py)

## Run
```bash
python simulation/microgrid_sim.py
```
The script uses synthetic values and a simplified time-step energy balance. It is not a validated battery model, AC power-flow solver, inverter controller or grid study.

## Validation and safety
Check energy balance with hand calculations; test SOC bounds; compare with a trusted model or measured dataset; later include conversion losses and equipment power limits. Real AC/DC systems require qualified design, isolation, earthing, protection and applicable grid-code review.

**Status / limitations:** Documentation and software-only simulation. No physical microgrid, PV installation, battery/BMS integration, inverter control, protection coordination or grid connection is claimed.
