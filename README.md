# Mukesh M. D. — EEE Engineering Portfolio

**Electrical & Electronics Engineering · Embedded Systems · IoT · Energy Systems**

Final-year Electrical and Electronics Engineering undergraduate at SASTRA Deemed University, interested in applying electrical fundamentals to practical engineering problems through embedded development, measurement, control, IoT and energy management.

- **Email:** [mukeash.work@gmail.com](mailto:mukeash.work@gmail.com)
- **LinkedIn:** [linkedin.com/in/mukeash-m](https://linkedin.com/in/mukeash-m)
- **GitHub:** [github.com/mukeash-m](https://github.com/mukeash-m)

## Technical skills

| Area | Skills |
|---|---|
| Programming | C, C++, Python |
| Embedded systems | Arduino, STM32, sensor interfacing, I2C |
| Engineering tools | MATLAB, Simulink, AutoCAD |
| EEE fundamentals | Power systems, electrical machines, control systems, power electronics, digital electronics |

## Interactive project lab\n\n**[Launch the interactive EEE project dashboard](dashboard.html)** — browser-based inputs, calculations, abnormal-condition scenarios and JSON export for all four educational simulations. It uses manual/synthetic values only and does not connect to physical hardware.\n\n## Selected projects

### Energy & electrical systems

1. **[Energy Efficient Electrical Appliances Monitoring Using ML and IoT](projects/energy-efficient-appliance-monitoring/README.md)** — IoT-based appliance energy monitoring and usage-pattern analysis.
2. **[Smart Microgrid Monitoring & Energy Management](projects/smart-microgrid-monitoring/README.md)** — monitoring solar generation, battery condition and load demand for energy tracking.

### Embedded & condition monitoring

3. **[Intelligent Motor Health Monitoring & Predictive Maintenance](projects/motor-health-monitoring/README.md)** — monitoring concept using voltage, current, temperature and vibration indicators to flag abnormal motor behaviour.
4. **[Automotive Embedded Diagnostic & Health Monitoring](projects/automotive-embedded-diagnostics/README.md)** — embedded diagnostic concept tracking RPM, vibration and temperature indicators.

Each project folder now includes reference-adapted functional modules, candidate hardware/software stacks, signal/data-flow and processing details, example indicators, a development/validation sequence, conceptual block diagram and Python starter simulation. These are proposed designs, not claims of completed integration.

## Training

- **Bharat Heavy Electricals Limited (BHEL), Tiruchirappalli** — Industrial internship (2 weeks)
- **Mettur Thermal Power Station** — In-plant training (1 week)

## Repository structure

```text
projects/
├── energy-efficient-appliance-monitoring/
│   ├── README.md
│   ├── docs/architecture.md
│   ├── docs/wiring-block-diagram.md
│   └── simulation/energy_monitor.py
├── motor-health-monitoring/
│   ├── README.md
│   ├── docs/architecture.md
│   ├── docs/wiring-block-diagram.md
│   └── simulation/motor_monitor.py
├── smart-microgrid-monitoring/
│   ├── README.md
│   ├── docs/architecture.md
│   ├── docs/wiring-block-diagram.md
│   └── simulation/microgrid_sim.py
└── automotive-embedded-diagnostics/
    ├── README.md
    ├── docs/architecture.md
    ├── docs/wiring-block-diagram.md
    └── simulation/vehicle_diagnostics.py
```

## Run the starter simulations and tests

Requires Python 3.9 or newer. No third-party packages are needed.

```bash
python projects/energy-efficient-appliance-monitoring/simulation/energy_monitor.py
python projects/motor-health-monitoring/simulation/motor_monitor.py
python projects/smart-microgrid-monitoring/simulation/microgrid_sim.py
python projects/automotive-embedded-diagnostics/simulation/vehicle_diagnostics.py
```

Run the automated test suite from the repository root:\n\n```bash\npython -m unittest discover -s tests -v\n```\n\nGitHub Actions runs these tests on pushes and pull requests to `main`.\n\n## Project status and safety

The repository contains documentation and software-only starter simulations using synthetic example inputs. It does **not** claim completed hardware prototypes, real sensor integration, vehicle integration, mains wiring, field testing, measured performance, trained ML models or validated diagnostic accuracy. Example values and thresholds are illustrative.

The wiring/block diagrams are conceptual references, not build-ready schematics. Experimental circuits must not be connected directly to mains or automotive systems without suitable isolation, protection, qualified design and supervision.
