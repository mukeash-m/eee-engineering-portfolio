# Smart Microgrid Monitoring & Energy Management

## Overview

A microgrid-monitoring project scope for tracking solar generation, battery condition, and load demand to support energy visibility and energy-management studies.

## Objectives

- Monitor illustrative solar generation and load demand.
- Represent battery state of charge (SOC) in a simplified energy-balance model.
- Identify when generation and available battery discharge cannot meet the load.

## Repository resources

- [System architecture](docs/architecture.md)
- [Conceptual wiring/block diagram](docs/wiring-block-diagram.md)
- [Python starter simulation](simulation/microgrid_sim.py)

## Run

```bash
python simulation/microgrid_sim.py
```

The script is a simplified time-step energy-balance example using synthetic values. It is not a validated microgrid controller, battery model, or grid-interconnection study.

## Status and safety

**Documentation plus educational software starter.** No physical microgrid, inverter control, protection coordination, battery management system, or grid connection is claimed. Real systems require detailed electrical design, protection, equipment specifications, and applicable standards review.
