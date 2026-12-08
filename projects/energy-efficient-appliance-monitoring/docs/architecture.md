# System architecture

Conceptual architecture only; hardware has not been selected or validated.

```mermaid
flowchart LR
 A[Appliance] --> B[Certified isolated energy meter]
 B --> C[Controller / acquisition]
 C --> D[Wi-Fi or other link]
 D --> E[Data store]
 E --> F[Usage analysis]
 F --> G[Dashboard]
 F --> H[Future ML experiments]
```

The controller reads documented isolated low-voltage outputs. Timestamped readings are stored and summarised. ML work requires a representative, labelled dataset; no trained model is included.

Open decisions: meter and controller models, protocol, sampling interval, calibration, backend, and dashboard.