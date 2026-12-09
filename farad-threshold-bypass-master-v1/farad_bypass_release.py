from dataclasses import dataclass
from enum import Enum


class DeploymentMode(str, Enum):
    COMMERCIAL = "commercial"
    RESIDENTIAL = "residential"
    OFF_GRID = "off_grid"


@dataclass
class FaradSystemSpec:
    mode: DeploymentMode
    payload_kw: float
    capacitance_f: float
    v_high: float
    v_low: float
    hold_time_s: float
    depletion_threshold_v: float
    recovery_threshold_v: float
    max_surge_current_a: float
    max_precharge_current_a: float


def convert_to_kw(value: float, unit: str) -> float:
    norm = unit.strip().lower()
    if norm == "kw":
        return value
    if norm == "mw":
        return value * 1_000.0
    if norm == "gw":
        return value * 1_000_000.0
    raise ValueError(f"Unsupported power unit: {unit}")


def compute_required_capacitance_f(power_kw: float, hold_time_s: float, v_high: float, v_low: float) -> float:
    energy_j = power_kw * 1_000.0 * hold_time_s
    denom = v_high**2 - v_low**2
    if denom <= 0:
        raise ValueError("v_high must be greater than v_low")
    return (2.0 * energy_j) / denom


class FaradThresholdController:
    def __init__(self, spec: FaradSystemSpec):
        self.spec = spec
        self.bypass_active = False

    def usable_energy_kj(self) -> float:
        return 0.5 * self.spec.capacitance_f * (self.spec.v_high**2 - self.spec.v_low**2) / 1000.0

    def step(self, bus_voltage_v: float, requested_load_a: float) -> dict:
        if not self.bypass_active and bus_voltage_v <= self.spec.depletion_threshold_v:
            self.bypass_active = True
        elif self.bypass_active and bus_voltage_v >= self.spec.recovery_threshold_v:
            self.bypass_active = False

        if self.bypass_active:
            farad_a = min(requested_load_a, self.spec.max_surge_current_a)
            battery_a = max(0.0, requested_load_a - farad_a)
            state = f"{self.spec.mode.value.upper()}_FARAD_BYPASS_ACTIVE"
        else:
            farad_a = 0.0
            battery_a = requested_load_a
            state = f"{self.spec.mode.value.upper()}_BATTERY_PRIMARY"

        return {
            "mode": self.spec.mode.value,
            "state": state,
            "charging_station_bypassed": self.bypass_active,
            "farad_supply_a": farad_a,
            "battery_supply_a": battery_a,
            "usable_energy_kj": round(self.usable_energy_kj(), 3),
        }


if __name__ == "__main__":
    sample_spec = FaradSystemSpec(
        mode=DeploymentMode.OFF_GRID,
        payload_kw=convert_to_kw(1.0, "gw"),
        capacitance_f=250.0,
        v_high=700.8,
        v_low=560.0,
        hold_time_s=2.0,
        depletion_threshold_v=616.0,
        recovery_threshold_v=665.0,
        max_surge_current_a=500.0,
        max_precharge_current_a=25.0,
    )
    ctrl = FaradThresholdController(sample_spec)
    print("Usable energy (kJ):", ctrl.usable_energy_kj())
    print("Depleted bus step:", ctrl.step(bus_voltage_v=610.0, requested_load_a=600.0))
    print("Recovered bus step:", ctrl.step(bus_voltage_v=670.0, requested_load_a=200.0))
