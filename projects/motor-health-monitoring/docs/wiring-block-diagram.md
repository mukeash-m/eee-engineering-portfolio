# Conceptual interface diagram

System-level diagram only; not a motor starter or power wiring schematic.

```mermaid
flowchart TB
 A[Motor power circuit] --> B[Motor]
 B --> C[Rated voltage/current transducers]
 B --> D[Temperature sensor]
 B --> E[Isolated vibration sensor]
 C --> F[Signal conditioning and isolation]
 D --> F
 E --> F
 F --> G[Controller inputs]
 G --> H[Display / logger]
 I[Approved isolated DC supply] --> G
```

Never connect motor phase voltage/current directly to a controller. Use rated transducers, isolation, fusing, and enclosures. Confirm signal type, range, and bandwidth. Live motor work requires qualified supervision. Pin numbers are omitted until hardware is selected.