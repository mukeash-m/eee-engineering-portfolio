# System architecture

Conceptual architecture; sensor models and signal interfaces remain to be selected.

```mermaid
flowchart LR
 A[Motor] --> B[Voltage/current transducers]
 A --> C[Temperature sensor]
 A --> D[Vibration sensor]
 B --> E[Isolated signal interfaces]
 C --> E
 D --> E
 E --> F[Controller / acquisition]
 F --> G[Filtering and feature extraction]
 G --> H[Rule-based condition flags]
 H --> I[Display / data logger]
 I --> J[Engineering review]
```

Define motor-specific baselines, sensor ranges, sampling, filtering, and alert limits before testing. This is not a predictive model.