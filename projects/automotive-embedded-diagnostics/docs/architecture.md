# System architecture

Conceptual architecture for non-safety-critical monitoring only.

```mermaid
flowchart LR
 A[Engine / monitored subsystem] --> B[RPM, temperature, vibration sensors]
 B --> C[Automotive-rated signal conditioning]
 C --> D[Embedded controller]
 D --> E[Filtering and plausibility checks]
 E --> F[Threshold-based diagnostic flags]
 F --> G[Display / logger]
 G --> H[Technician review]
```

Use documented sensor interfaces, validate signal ranges, and derive limits from manufacturer data or a measured baseline. Do not command actuators from this starter design.