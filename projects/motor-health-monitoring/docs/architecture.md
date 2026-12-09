# System architecture — motor condition monitoring

Conceptual design; sensor models, motor rating, sampling rates and interfaces remain to be selected.

```mermaid
flowchart TB
 A[Three-phase motor] --> B[Rated voltage/current transducers]
 A --> C[Temperature sensor]
 A --> D[Vibration sensor]
 B --> E[Isolated signal conditioning]
 C --> E
 D --> E
 E --> F[STM32-class MCU candidate]
 F --> G[Embedded C/C++ acquisition]
 G --> H[Filtering and feature extraction]
 H --> I[Electrical, thermal and vibration indicators]
 I --> J[Rule-based condition flags]
 J --> K[Display / data logger]
 K --> L[Technician review]
 K -. future .-> M[Trend dashboard]
```

## Signal processing concept
- **Electrical:** RMS voltage/current; phase imbalance only with suitable multi-phase measurement.
- **Thermal:** temperature trend and rate of rise at a defined location.
- **Vibration:** sampled acceleration, RMS/peak features; frequency analysis is future work.
- **Decision:** compare with manufacturer limits and measured baseline; flag for inspection, not definitive fault diagnosis.

Example event schema: motor identifier, timestamp, current RMS, temperature, vibration feature and status. All example values are synthetic.

Open decisions: motor rating, sensor range/mounting, isolation, ADC/interface, sample rates, filtering, baseline and thresholds. This does not replace certified motor protection; never connect motor power circuits directly to an MCU.
