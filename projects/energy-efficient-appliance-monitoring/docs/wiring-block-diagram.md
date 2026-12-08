# Conceptual interface diagram

Functional block diagram only. No mains terminal, pin number, conductor size, or build-ready wiring is provided.

```mermaid
flowchart TB
 A[AC supply] -->|Qualified installation only| B[Certified isolated meter]
 C[Appliance load] --- B
 B -->|Documented isolated low-voltage output| D[Controller input]
 D --> E[Communication]
 E --> F[Local data service / dashboard]
 G[Approved isolated DC supply] --> D
```

Use a certified meter rated for the installation. Follow its isolation, fusing, enclosure, and wiring instructions. Never connect mains to a microcontroller, breadboard, USB port, or GPIO. Mains-side work requires a qualified person. Pin-level wiring requires exact hardware datasheets.