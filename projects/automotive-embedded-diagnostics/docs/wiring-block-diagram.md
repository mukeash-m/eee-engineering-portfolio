# Conceptual interface diagram

No vehicle connector pins, ECU wiring, or OBD-II pinout is specified.

```mermaid
flowchart TB
 A[RPM / temperature / vibration sensors] --> B[Automotive-rated signal interface]
 B --> C[Embedded controller]
 D[Protected vehicle power input] --> E[Automotive-rated regulator]
 E --> C
 C --> F[Protected display / data logger]
```

Do not connect directly to ECU, CAN, airbag, braking, or other safety-critical wiring. Do not assume generic signal levels or connector pinouts. Use automotive-rated transient and reverse-polarity protection as applicable. Begin with a bench supply and simulated signals; obtain qualified review before vehicle testing. Never use this project to control actuators.