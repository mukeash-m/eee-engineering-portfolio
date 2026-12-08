# Mukesh M. D. — EEE Engineering Portfolio

Electrical and Electronics Engineering undergraduate at SASTRA Deemed University, interested in electrical systems, embedded systems, IoT, automation, and energy management.

- **Email:** [mukeash.work@gmail.com](mailto:mukeash.work@gmail.com)
- **LinkedIn:** [linkedin.com/in/mukeash-m](https://linkedin.com/in/mukeash-m)
- **GitHub:** [github.com/mukeash-m](https://github.com/mukeash-m)

## Technical skills and interests

- **Programming:** C, C++, Python
- **Embedded systems:** Arduino, STM32, sensor interfacing, I2C
- **Tools:** MATLAB, Simulink, AutoCAD
- **Core EEE:** Power systems, electrical machines, control systems, power electronics, digital electronics

## Project portfolio

Each project folder contains a scope summary, system architecture, conceptual wiring/block diagram, and a Python starter simulation. The scripts use **synthetic example inputs** and are educational software demonstrations, not hardware firmware or proof of a completed physical prototype.

1. [Energy Efficient Electrical Appliances Monitoring Using ML and IoT](projects/energy-efficient-appliance-monitoring/README.md)
2. [Intelligent Motor Health Monitoring & Predictive Maintenance](projects/motor-health-monitoring/README.md)
3. [Smart Microgrid Monitoring & Energy Management](projects/smart-microgrid-monitoring/README.md)
4. [Automotive Embedded Diagnostic & Health Monitoring](projects/automotive-embedded-diagnostics/README.md)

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

## Run the starter simulations

Requires Python 3.9 or newer. No third-party packages are needed.

```bash
python projects/energy-efficient-appliance-monitoring/simulation/energy_monitor.py
python projects/motor-health-monitoring/simulation/motor_monitor.py
python projects/smart-microgrid-monitoring/simulation/microgrid_sim.py
python projects/automotive-embedded-diagnostics/simulation/vehicle_diagnostics.py
```

## Project status and safety

The repository contains documentation and software-only starter simulations. It does **not** claim completed hardware, real sensor integration, vehicle integration, mains wiring, field testing, measured performance, trained ML models, or validated diagnostic accuracy. Example values and thresholds are illustrative; replace them only with values justified by equipment specifications and testing.

Never connect experimental circuits directly to mains or automotive systems without suitable isolation, protection, qualified design, and supervision.
