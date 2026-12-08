"""Educational simulation using synthetic values; no physical sensor or meter."""
from dataclasses import dataclass

@dataclass
class Reading:
    voltage_v: float
    current_a: float
    power_factor: float
    duration_hours: float

def active_power_w(r: Reading) -> float:
    if r.voltage_v < 0 or r.current_a < 0:
        raise ValueError("Voltage and current must be non-negative")
    if not 0 <= r.power_factor <= 1:
        raise ValueError("Power factor must be between 0 and 1")
    if r.duration_hours < 0:
        raise ValueError("Duration must be non-negative")
    return r.voltage_v * r.current_a * r.power_factor

def energy_kwh(readings: list[Reading]) -> float:
    return sum(active_power_w(r) * r.duration_hours for r in readings) / 1000

if __name__ == "__main__":
    # Illustrative samples only; not measured data.
    samples = [Reading(230, 0.45, 0.92, 1.0),
               Reading(230, 0.30, 0.88, 0.5),
               Reading(230, 0.60, 0.95, 0.25)]
    for i, sample in enumerate(samples, 1):
        print(f"Sample {i}: {active_power_w(sample):.2f} W")
    print(f"Illustrative energy: {energy_kwh(samples):.4f} kWh")
