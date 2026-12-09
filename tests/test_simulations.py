"""Automated checks for the educational, synthetic-data project simulations."""
import unittest
from contextlib import redirect_stdout
from io import StringIO

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_module(name, relative_path):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

energy = load_module("energy_monitor", "projects/energy-efficient-appliance-monitoring/simulation/energy_monitor.py")
motor = load_module("motor_monitor", "projects/motor-health-monitoring/simulation/motor_monitor.py")
vehicle = load_module("vehicle_diagnostics", "projects/automotive-embedded-diagnostics/simulation/vehicle_diagnostics.py")
microgrid = load_module("microgrid_sim", "projects/smart-microgrid-monitoring/simulation/microgrid_sim.py")

Reading, active_power_w, energy_kwh = energy.Reading, energy.active_power_w, energy.energy_kwh
MotorSample, assess = motor.Sample, motor.assess
VehicleSample, diagnose = vehicle.Sample, vehicle.diagnose
Step, simulate = microgrid.Step, microgrid.simulate


class EnergyMonitorTests(unittest.TestCase):
    def test_active_power_calculation(self):
        self.assertAlmostEqual(active_power_w(Reading(230, 2, 0.9, 1)), 414)

    def test_energy_uses_each_reading_duration(self):
        readings = [Reading(230, 2, 1, 1), Reading(230, 1, 1, 0.5)]
        self.assertAlmostEqual(energy_kwh(readings), 0.345)

    def test_invalid_power_factor_rejected(self):
        with self.assertRaises(ValueError):
            active_power_w(Reading(230, 1, 1.2, 1))


class MotorMonitorTests(unittest.TestCase):
    def test_normal_sample_has_no_alert(self):
        self.assertEqual(assess(MotorSample(4, 50, 1)), ["No illustrative threshold exceeded"])

    def test_multiple_abnormalities_are_reported(self):
        alerts = assess(MotorSample(9, 80, 5))
        self.assertEqual(len(alerts), 3)

    def test_negative_current_rejected(self):
        with self.assertRaises(ValueError):
            assess(MotorSample(-1, 40, 1))


class VehicleDiagnosticsTests(unittest.TestCase):
    def test_normal_sample(self):
        self.assertEqual(diagnose(VehicleSample(1800, 88, 0.8)),
                         ["No illustrative threshold exceeded"])

    def test_multiple_thresholds(self):
        self.assertEqual(len(diagnose(VehicleSample(5300, 111, 3.1))), 3)

    def test_invalid_sensor_value_rejected(self):
        with self.assertRaises(ValueError):
            diagnose(VehicleSample(-1, 80, 0.5))


class MicrogridTests(unittest.TestCase):
    def test_simulation_reports_each_time_step(self):
        output = StringIO()
        with redirect_stdout(output):
            simulate([Step(3, 2), Step(1, 2)])
        self.assertIn("Step 1:", output.getvalue())
        self.assertIn("Step 2:", output.getvalue())
        self.assertIn("SOC=", output.getvalue())

    def test_invalid_initial_soc_rejected(self):
        with self.assertRaises(ValueError):
            simulate([], initial_soc=1.5)

    def test_negative_generation_rejected(self):
        with self.assertRaises(ValueError):
            simulate([Step(-1, 1)])


if __name__ == "__main__":
    unittest.main()
