import json
import math
import time

class SovereignReentryTelemetrySim:
    """
    Real-Time Flight-Telemetry & Physics Simulation for the 10x Scaled
    5-Engine Cold Plasma Hydrogen Craft (40,000 kg Baseline).
    Models Stage 1 (Orbital Pre-Brake) through Stage 4 (Subsonic Touchdown)
    with Articulated Brake Wings, MHD Bow-Shock Deflection, and Air-Breathing Turbos.
    """

    def __init__(self):
        # Craft & Propulsion Constants (Locked 10x Baseline)
        self.dry_mass_kg = 25000.0
        self.initial_propellant_kg = 15000.0
        self.reentry_h2_reserve_kg = 1220.0
        self.current_h2_kg = self.reentry_h2_reserve_kg
        self.reference_area_m2 = 120.0

        # Propulsion Specs
        self.max_plasma_thrust_n = 964.10
        self.burst_multiplier = 4.2  # Capacitor-boosted high-mass-flow burst mode
        self.isp_vacuum_s = 5500.0
        self.isp_burst_s = 2200.0
        self.g0 = 9.80665

        # Initial Entry Interface State (140 km altitude)
        self.altitude_m = 140000.0
        self.velocity_ms = 7850.0
        self.flight_path_angle_deg = -1.8
        self.elapsed_time_s = 0.0
        self.dt_s = 2.0

        # Telemetry Log
        self.telemetry_frames = []

    def get_atmospheric_density(self, alt_m):
        """Exponential multi-layer atmospheric density model (kg/m^3)."""
        if alt_m > 120000.0:
            return 1.225 * math.exp(-alt_m / 7200.0) * 0.05
        elif alt_m > 65000.0:
            return 1.225 * math.exp(-alt_m / 6900.0)
        elif alt_m > 35000.0:
            return 1.225 * math.exp(-alt_m / 6700.0)
        else:
            return 1.225 * math.exp(-alt_m / 7100.0)

    def evaluate_stage(self, alt_km, vel_ms):
        """Determines active descent stage, brake-wing flare, MHD state, and thrust mode."""
        if alt_km > 105.0:
            return {
                "stage_id": 1,
                "stage_name": "Stage 1: Orbital Pre-Brake",
                "wing_flare_deg": 0.0,
                "aoa_deg": 30.0,
                "mhd_shield_pct": 25.0,
                "turbo_mode": "CLOSED_LOOP_BRAYTON",
                "thrust_mode": "CORE_15S_PULSE"
            }
        elif alt_km > 65.0:
            flare = 15.0 + ((105.0 - alt_km) / 40.0) * 5.0
            return {
                "stage_id": 2,
                "stage_name": "Stage 2: Hypersonic Shock-Assist",
                "wing_flare_deg": round(flare, 2),
                "aoa_deg": 38.0,
                "mhd_shield_pct": 80.0,
                "turbo_mode": "CLOSED_LOOP_BRAYTON",
                "thrust_mode": "PERIMETER_2HZ_CADENCE"
            }
        elif alt_km > 35.0:
            flare = 30.0 + ((65.0 - alt_km) / 30.0) * 15.0
            return {
                "stage_id": 3,
                "stage_name": "Stage 3: Stratospheric Aero-Brake",
                "wing_flare_deg": round(flare, 2),
                "aoa_deg": 34.0,
                "mhd_shield_pct": 65.0,
                "turbo_mode": "SCOOPED_AIR_PLASMA_BYPASS",
                "thrust_mode": "AIR_ASSISTED_PULSE"
            }
        else:
            if vel_ms > 120.0:
                flare = 45.0 + ((35.0 - alt_km) / 35.0) * 30.0
            else:
                flare = 15.0  # Final landing flare modulation
            return {
                "stage_id": 4,
                "stage_name": "Stage 4: Subsonic Turbo Approach",
                "wing_flare_deg": round(min(flare, 75.0), 2),
                "aoa_deg": 12.0,
                "mhd_shield_pct": 0.0,
                "turbo_mode": "AIR_BREATHING_FAN_DRIVE",
                "thrust_mode": "PLASMA_OFF_TURBO_GLIDE"
            }

    def step_simulation(self):
        """Advances trajectory physics and subsystem telemetry by one time step."""
        alt_km = self.altitude_m / 1000.0
        rho = self.get_atmospheric_density(self.altitude_m)
        stage = self.evaluate_stage(alt_km, self.velocity_ms)

        current_mass_kg = self.dry_mass_kg + self.current_h2_kg

        # Aerodynamic Drag & Lift Coefficients driven by AoA and Brake-Wing Flare
        flare_rad = math.radians(stage["wing_flare_deg"])
        aoa_rad = math.radians(stage["aoa_deg"])

        cd = 0.08 + 1.15 * (math.sin(aoa_rad) ** 2) + 0.85 * math.sin(flare_rad)
        cl = 1.45 * math.sin(aoa_rad) * math.cos(aoa_rad) + 0.15 * math.cos(flare_rad)

        dynamic_pressure_pa = 0.5 * rho * (self.velocity_ms ** 2)
        drag_force_n = dynamic_pressure_pa * self.reference_area_m2 * cd
        lift_force_n = dynamic_pressure_pa * self.reference_area_m2 * cl

        # Propulsion & Propellant Flow Logic
        retro_thrust_n = 0.0
        h2_flow_kgs = 0.0

        if stage["stage_id"] == 1 and self.current_h2_kg > 0:
            # 15s on / 5s off duty cycle (75% duty)
            cycle_pos = self.elapsed_time_s % 20.0
            if cycle_pos < 15.0:
                retro_thrust_n = self.max_plasma_thrust_n * self.burst_multiplier
                h2_flow_kgs = retro_thrust_n / (self.isp_burst_s * self.g0)
        elif stage["stage_id"] == 2 and self.current_h2_kg > 0:
            # Alternating 2Hz diagonal pairs (50% average active duty)
            retro_thrust_n = (self.max_plasma_thrust_n * self.burst_multiplier) * 0.55
            h2_flow_kgs = retro_thrust_n / (self.isp_burst_s * self.g0)
        elif stage["stage_id"] == 3 and self.current_h2_kg > 0:
            # Scooped air supplements 70% of reaction mass
            retro_thrust_n = self.max_plasma_thrust_n * 2.5
            h2_flow_kgs = (retro_thrust_n / (self.isp_burst_s * self.g0)) * 0.30
        elif stage["stage_id"] == 4:
            # Air-breathing turbo fan maintains minimum 85.1 m/s approach speed
            if self.velocity_ms < 85.1:
                retro_thrust_n = -18000.0  # Forward turbo thrust to hold glide speed
            else:
                retro_thrust_n = 0.0

        # Update Hydrogen Reserve
        h2_burned = min(self.current_h2_kg, h2_flow_kgs * self.dt_s)
        self.current_h2_kg -= h2_burned

        # Convective Stagnation Heat Flux Estimate (Sutton-Graves scaled with MHD shield)
        raw_heat_wm2 = 1.83e-4 * math.sqrt(rho / 1.2) * (self.velocity_ms ** 3)
        shield_factor = 1.0 - (stage["mhd_shield_pct"] / 100.0)
        net_heat_kwm2 = (raw_heat_wm2 * shield_factor) / 1000.0

        # Equations of Motion
        gamma_rad = math.radians(self.flight_path_angle_deg)
        total_decel_n = drag_force_n + retro_thrust_n
        accel_ms2 = -(total_decel_n / current_mass_kg) - (self.g0 * math.sin(gamma_rad))

        # Flight path angle modulation via lifting re-entry control
        if self.altitude_m > 35000.0:
            target_gamma = -1.6 if self.velocity_ms > 3500.0 else -3.5
        else:
            target_gamma = -4.5 if self.altitude_m > 1000.0 else -2.5

        self.flight_path_angle_deg += (target_gamma - self.flight_path_angle_deg) * 0.05
        gamma_rad = math.radians(self.flight_path_angle_deg)

        # Integrate Velocity & Altitude
        self.velocity_ms = max(85.10, self.velocity_ms + accel_ms2 * self.dt_s)
        vertical_speed_ms = self.velocity_ms * math.sin(gamma_rad)
        self.altitude_m = max(0.0, self.altitude_m + vertical_speed_ms * self.dt_s)

        g_load = abs(total_decel_n) / (current_mass_kg * self.g0)

        frame = {
            "time_s": round(self.elapsed_time_s, 1),
            "stage": stage["stage_name"],
            "altitude_km": round(self.altitude_m / 1000.0, 3),
            "velocity_ms": round(self.velocity_ms, 2),
            "mach": round(self.velocity_ms / 343.0, 2),
            "wing_flare_deg": stage["wing_flare_deg"],
            "aoa_deg": stage["aoa_deg"],
            "g_load": round(g_load, 3),
            "net_heat_kw_m2": round(net_heat_kwm2, 2),
            "mhd_shield_pct": stage["mhd_shield_pct"],
            "turbo_mode": stage["turbo_mode"],
            "h2_remaining_kg": round(self.current_h2_kg, 2)
        }
        self.telemetry_frames.append(frame)
        self.elapsed_time_s += self.dt_s

    def run_full_descent(self):
        """Runs simulation from 140 km interface down to 0 km runway touchdown."""
        while self.altitude_m > 0.0 and self.elapsed_time_s < 7200.0:
            self.step_simulation()
        return self.telemetry_frames


if __name__ == "__main__":
    sim = SovereignReentryTelemetrySim()
    frames = sim.run_full_descent()

    print(f"Simulation Complete: {len(frames)} telemetry frames generated.")
    print(f"Total Descent Duration: {frames[-1]['time_s']} seconds ({round(frames[-1]['time_s']/60.0, 2)} min)")
    print(f"Touchdown Speed: {frames[-1]['velocity_ms']} m/s | H2 Remaining: {frames[-1]['h2_remaining_kg']} kg\n")

    # Print milestone checkpoints across all 4 stages
    milestones = [0, int(len(frames)*0.25), int(len(frames)*0.50), int(len(frames)*0.75), len(frames)-1]
    for idx in milestones:
        f = frames[idx]
        print(f"T+{f['time_s']:6.1f}s | Alt: {f['altitude_km']:7.3f} km | Vel: {f['velocity_ms']:7.2f} m/s | "
              f"Wing: {f['wing_flare_deg']:5.1f} deg | G: {f['g_load']:5.2f} | H2: {f['h2_remaining_kg']:6.1f} kg | {f['stage']}")

    with open("reentry_telemetry_output.json", "w") as out_file:
        json.dump(frames, out_file, indent=2)
