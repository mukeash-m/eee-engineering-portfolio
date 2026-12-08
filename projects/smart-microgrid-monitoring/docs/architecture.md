# System architecture

Conceptual monitoring architecture; not a grid interconnection design.

```mermaid
flowchart LR
 A[PV array] --> B[PV converter / inverter]
 C[Battery] <--> D[BMS and bidirectional converter]
 B --> E[Protected microgrid bus]
 D <--> E
 F[Loads] <--> E
 E --> G[Voltage/current/power meters]
 G --> H[Energy management controller]
 D --> H
 H --> I[Dashboard and logging]
 H --> J[Supervisory setpoints]
```

The starter simulation is a simplified energy balance. It omits converter dynamics, AC power flow, protection coordination, battery electrochemistry, and grid-code requirements.