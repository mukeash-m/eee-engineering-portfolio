# Energy Efficient Electrical Appliances Monitoring Using ML and IoT

## Overview

An IoT-oriented project scope for monitoring appliance energy consumption and analysing usage patterns.

## Objectives

- Estimate active power and energy from voltage, current, and power-factor measurements.
- Organise readings for monitoring and later analysis.
- Provide a foundation for exploring usage-pattern analysis and machine learning.

## Repository resources

- [System architecture](docs/architecture.md)
- [Conceptual wiring/block diagram](docs/wiring-block-diagram.md)
- [Python starter simulation](simulation/energy_monitor.py)

## Run

```bash
python simulation/energy_monitor.py
```

The script calculates illustrative active power and accumulated energy from synthetic readings. It is not connected to a meter, sensor, cloud service, or trained ML model.

## Status and safety

**Documentation plus educational software starter.** No physical prototype or verified energy-saving result is claimed. This is not a mains wiring guide. Use a certified, isolated energy-metering module and qualified supervision for future mains measurement; never connect a microcontroller input directly to mains.

## Next steps

Select an isolated meter, define calibration and sampling, validate calculations against a reference meter, collect a labelled dataset, and add hardware-specific details only after testing.
