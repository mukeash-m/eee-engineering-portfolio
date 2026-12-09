# System architecture — appliance energy monitoring

Conceptual architecture only; hardware has not been selected or validated.

```mermaid
flowchart LR
 A[Appliance circuit] --> B[Certified isolated energy meter]
 B -->|Documented low-voltage output| C[ESP32 / Arduino-class MCU]
 C --> D[Embedded C/C++ acquisition firmware]
 D --> E[Validation, timestamps, power and energy calculation]
 E --> F[Wi-Fi: MQTT / HTTPS proposed]
 F --> G[Python API and data store proposed]
 G --> H[Dashboard: live values and trends]
 G --> I[Usage analysis]
 I --> J[Future ML only after labelled data exists]
```

## Functional layers
- **Measurement:** rated meter with documented isolated interface.
- **Firmware:** acquire, validate, timestamp and package readings.
- **Communication:** transfer records to the application layer.
- **Application:** store readings and display appliance-level summaries.
- **Analytics:** establish statistical baselines before any ML experiment.

## Example telemetry schema
```json
{"device_id":"appliance_01","timestamp":"2026-01-01T10:00:00Z","voltage_v":230.0,"current_a":0.42,"power_factor":0.92,"active_power_w":88.9,"energy_wh":12.4}
```
Illustrative schema only, not measured data.

Open decisions: meter accuracy/interface, isolation, MCU, sampling interval, protocol, backend, authentication, dashboard and calibration. Never connect mains directly to an MCU or breadboard.
