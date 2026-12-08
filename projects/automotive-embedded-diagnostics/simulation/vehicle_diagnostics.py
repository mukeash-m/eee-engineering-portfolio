"""Educational threshold demo; synthetic values, not vehicle/ECU data."""
from dataclasses import dataclass

@dataclass
class Sample:
    rpm: float
    coolant_temp_c: float
    vibration: float

def diagnose(s: Sample, max_rpm=5000.0, max_temp_c=105.0,
             max_vibration=2.5) -> list[str]:
    if s.rpm < 0 or s.coolant_temp_c < -50 or s.vibration < 0:
        raise ValueError("Invalid synthetic sensor value")
    flags = []
    if s.rpm > max_rpm:
        flags.append("RPM above illustrative limit")
    if s.coolant_temp_c > max_temp_c:
        flags.append("Temperature above illustrative limit")
    if s.vibration > max_vibration:
        flags.append("Vibration above illustrative limit")
    return flags or ["No illustrative threshold exceeded"]

if __name__ == "__main__":
    examples = [Sample(1800, 88, 0.8), Sample(5300, 111, 3.1)]
    for n, sample in enumerate(examples, 1):
        print(f"Sample {n}:")
        for result in diagnose(sample):
            print(f" - {result}")
