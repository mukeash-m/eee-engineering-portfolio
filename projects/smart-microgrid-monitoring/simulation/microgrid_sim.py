"""Simplified educational energy-balance model; synthetic values only."""
from dataclasses import dataclass

@dataclass
class Step:
    pv_kw: float
    load_kw: float

def simulate(steps: list[Step], initial_soc=0.60, capacity_kwh=10.0,
             max_charge_kw=2.0, max_discharge_kw=2.0,
             charge_eff=0.95, discharge_eff=0.95, dt_hours=1.0):
    if not 0 <= initial_soc <= 1 or capacity_kwh <= 0 or dt_hours <= 0:
        raise ValueError("Invalid initial SOC, capacity, or time step")
    if max_charge_kw < 0 or max_discharge_kw < 0:
        raise ValueError("Charge/discharge power limits must be non-negative")
    if not 0 < charge_eff <= 1 or not 0 < discharge_eff <= 1:
        raise ValueError("Efficiencies must be in (0, 1]")

    stored = initial_soc * capacity_kwh
    for i, step in enumerate(steps, 1):
        if step.pv_kw < 0 or step.load_kw < 0:
            raise ValueError("PV and load must be non-negative")
        net = step.pv_kw - step.load_kw
        unmet = 0.0
        curtailed = 0.0

        if net >= 0:
            headroom_charge_kw = (
                (capacity_kwh - stored) / (dt_hours * charge_eff)
            )
            charge = min(net, max_charge_kw, headroom_charge_kw)
            stored += charge * dt_hours * charge_eff
            curtailed = net - charge
        else:
            requested = min(-net, max_discharge_kw)
            available_output_kw = stored * discharge_eff / dt_hours
            delivered = min(requested, available_output_kw)
            stored -= delivered * dt_hours / discharge_eff
            unmet = -net - delivered

        stored = min(max(stored, 0.0), capacity_kwh)
        print(
            f"Step {i}: SOC={stored / capacity_kwh:.1%}, "
            f"unmet load={unmet:.2f} kW, "
            f"surplus not stored={curtailed:.2f} kW"
        )

if __name__ == "__main__":
    simulate([Step(3.0, 2.0), Step(4.0, 2.5),
              Step(0.8, 2.2), Step(0.2, 2.8)])
