# System architecture — smart microgrid monitoring

Conceptual monitoring and supervisory energy-management architecture; not a grid-interconnection or protection design.

```mermaid
flowchart TB
 A[PV array] --> B[PV inverter / converter]
 C[Battery pack] <--> D[Battery management system]
 D <--> E[Bidirectional converter]
 B --> F[Protected microgrid bus]
 E <--> F
 G[Loads] <--> F
 F --> H[Rated voltage/current/power meters]
 D --> I[Controller / gateway]
 H --> I
 I --> J[Embedded acquisition and data validation]
 J --> K[Energy balance and SOC limit checks]
 K --> L[Dashboard / data historian]
 K --> M[Supervisory recommendation]
 M -. proposed setpoints .-> N[Operator / approved local controller]
 O[Raspberry Pi / server dashboard host - optional] --- L
```

## Functional layers
- **Measurement:** PV, load and bus quantities from rated meters.
- **Battery data:** documented BMS telemetry; never bypass the BMS.
- **Gateway:** timestamp, validate and aggregate readings.
- **Energy management:** calculate interval surplus/deficit and monitor SOC bounds.
- **Visualisation:** generation, demand, SOC and energy-flow history.
- **Supervision:** advisory until a separate control/protection design is engineered.

The current simulation omits converter dynamics, AC power flow, battery electrochemistry, protection coordination, islanding, synchronisation and grid-code requirements. Define system ratings, interfaces, battery limits and standards before detailed design. Real AC/DC systems require qualified engineering design, isolation and protection.
