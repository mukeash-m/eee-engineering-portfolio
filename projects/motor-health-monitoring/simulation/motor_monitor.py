"""Rule-based educational simulation; inputs and limits are synthetic examples."""
from dataclasses import dataclass

@dataclass
class Sample:
    current_a: float
    temperature_c: float
    vibration_mm_s: float

def assess(s: Sample, max_current_a=8.0, max_temp_c=75.0,
           max_vibration_mm_s=4.5) -> list[str]:
    if min(s.current_a, s.vibration_mm_s) < 0:
        raise ValueError("Current and vibration must be non-negative")
    alerts = []
    if s.current_a > max_current_a:
        alerts.append("Current above illustrative limit")
    if s.temperature_c > max_temp_c:
        alerts.append("Temperature above illustrative limit")
    if s.vibration_mm_s > max_vibration_mm_s:
        alerts.append("Vibration above illustrative limit")
    return alerts or ["No illustrative threshold exceeded"]

if __name__ == "__main__":
    examples = [Sample(5.2, 48.0, 1.8), Sample(8.7, 79.0, 5.1)]
    for n, sample in enumerate(examples, 1):
        print(f"Sample {n}:")
        for message in assess(sample):
            print(f" - {message}")
