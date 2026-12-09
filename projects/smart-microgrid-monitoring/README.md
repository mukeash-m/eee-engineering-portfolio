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
