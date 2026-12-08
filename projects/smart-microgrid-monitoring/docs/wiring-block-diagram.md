# Conceptual electrical block diagram

Functional blocks only. This is not a wiring schematic, protection study, or grid-interconnection instruction.

```mermaid
flowchart TB
 A[PV modules] --> B[Rated PV converter]
 C[Battery pack] <--> D[BMS]
 D <--> E[Approved bidirectional converter]
 B --> F[Designed and protected bus]
 E <--> F
 G[Protected load distribution] <--> F
 F --> H[Rated measurement devices]
 H --> I[Supervisory controller / monitoring]
 D --> I
```

Use commercially rated equipment and engineered overcurrent, short-circuit, isolation, earthing, and disconnect protection. Never connect PV strings or batteries directly to a microcontroller or unprotected breadboard. Grid-connected operation requires qualified design and applicable approvals. Component ratings and terminal details are intentionally omitted.