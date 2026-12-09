# Energy Efficient Electrical Appliances Monitoring Using ML and IoT

<sub>DOMAIN: ENERGY MONITORING · IoT · DATA ANALYSIS</sub>  
**Project stage: Concept definition + Python starter simulation**

## 1. Problem statement

Appliance-level electricity use is not always easy to observe continuously. This project explores a monitoring workflow that records electrical measurements, converts them into understandable energy information, and makes usage patterns easier to review.

## 2. Proposed system

A certified, isolated energy-metering unit provides measurement data to a controller. The controller timestamps and transfers readings to a data store. A dashboard can show live or historical consumption summaries. Once a representative dataset is collected, usage-pattern analysis can be evaluated; machine learning is a future extension, not an implemented feature.

## 3. Functional workflow

1. **Measurement:** acquire voltage, current, and power-factor readings from a suitable isolated meter.
2. **Computation:** estimate active power using (P = V I PF), then accumulate energy over time.
3. **Communication:** send timestamped readings through a selected communication link.
4. **Storage and visualisation:** retain readings and present consumption trends.
5. **Analysis extension:** explore daily/weekly patterns and compare simple baselines before considering an ML model.

## 4. Proposed technical elements

| Layer | Candidate / design consideration |
|---|---|
| Measurement | Certified isolated energy meter with documented low-voltage interface |
| Controller | Arduino-class or other suitable microcontroller (to be selected) |
| Connectivity | Wi-Fi or another supported data link (to be selected) |
| Data handling | Timestamped readings, validation, missing-sample handling |
| Analysis | Power/energy calculations; later, usage-pattern analysis |
| Interface | Consumption summary, trend view, and alert/status indicators |

These are design candidates, not a record of components already assembled or tested.

## 5. Repository resources

- [System architecture](docs/architecture.md)
- [Conceptual interface diagram](docs/wiring-block-diagram.md)
- [Python starter simulation](simulation/energy_monitor.py)

## 6. Run the starter simulation

```bash
python simulation/energy_monitor.py
```

The script uses synthetic readings to demonstrate active-power and accumulated-energy calculations. It is not connected to a meter, sensor, cloud service, or trained ML model.

## 7. Validation plan

- Compare calculated power and energy with a suitable reference meter using a safely isolated test arrangement.
- Check timestamp continuity, missing readings, and invalid measurement handling.
- Verify energy accumulation against a hand-calculated test dataset.
- Collect consented, labelled usage data before evaluating any pattern classifier.
- Report measurement error and dataset limitations rather than assuming accuracy.

## 8. Current status and limitations

**Available now:** project scope, conceptual architecture, block diagram, and an educational Python simulation.  
**Not claimed:** physical prototype, real-time IoT connection, cloud dashboard, measured energy savings, collected appliance dataset, or trained ML model.

This repository is not a mains wiring guide. Never connect mains to a microcontroller, breadboard, USB port, or GPIO. Mains-side installation must use a properly rated certified meter and be performed by a qualified person.

## 9. Future development

Select the meter and controller; implement a documented isolated interface; add data logging and dashboard visualisation; then collect a representative dataset and evaluate whether ML adds value over transparent statistical baselines.
