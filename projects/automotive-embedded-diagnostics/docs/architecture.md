# System architecture — automotive embedded diagnostics

Conceptual architecture for non-safety-critical monitoring only. No vehicle or ECU integration is implemented.

```mermaid
flowchart TB
 A[Monitored engine / subsystem] --> B[RPM sensor or read-only data]
 A --> C[Temperature sensor / read-only data]
 A --> D[Vibration sensor]
 B --> E[Automotive-suitable protected interfaces]
 C --> E
 D --> E
 E --> F[STM32-class MCU candidate]
 F --> G[Embedded C/C++ acquisition]
 G --> H[Range and plausibility checks]
 H --> I[Filtering and diagnostic indicators]
 I --> J[Threshold-based status flags]
 J --> K[Display / serial logger]
 K --> L[Technician review]
 K -. future .-> M[Python log analysis]
 N[Read-only OBD-II/CAN gateway - future] -. documented data .-> E
```

## Diagnostic data path
- Acquire RPM, temperature and vibration from suitable sensors or documented read-only sources.
- Protect and condition inputs for the automotive electrical environment.
- Check units, valid ranges, stale values and plausibility.
- Apply transparent rules and record input context with each warning.
- Present flags for technician review; do not command actuators or modify ECU behaviour.

Open decisions: sensor range, input protection, supply transients, grounding, EMC, controller, sampling and manufacturer-derived thresholds. Do not connect experimental circuits to safety-critical systems or command vehicle actuators.
