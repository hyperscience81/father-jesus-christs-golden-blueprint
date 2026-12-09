#!/usr/bin/env python3
"""
Sovereign 10x Multi-Orbit Payload Deployment Simulation Module
Simulates orbital circularization, plane/altitude phasing, dorsal clamshell bay
actuation, 1.5 m/s electromagnetic rail-eject satellite deployment, and
3-to-4 orbit autonomous station-keeping across the locked 22 deg (LEO) and
44 deg (MEO) baselines.
"""

import json
import math
import sys

EARTH_RADIUS_KM = 6371.0
MU_EARTH = 3.986004418e14  # m^3 / s^2
G0 = 9.80665


class SovereignPayloadDeploymentSim:
    def __init__(self, launch_angle_deg=44.0):
        self.launch_angle_deg = float(launch_angle_deg)
        if self.launch_angle_deg not in (22.0, 44.0):
            raise ValueError("Locked launch angles are 22.0 or 44.0 degrees.")

        # Spacecraft baseline parameters
        self.initial_orbit_mass_kg = 38500.0
        self.dry_airframe_mass_kg = 25000.0
        self.plasma_thrust_n = 964.10
        self.plasma_isp_s = 5500.0
        self.plasma_power_mw = 40.0
        self.mass_flow_kg_s = self.plasma_thrust_n / (self.plasma_isp_s * G0)

        # Configure orbit & payload manifest based on locked launch baseline
        if self.launch_angle_deg == 22.0:
            self.orbit_regime = "LEO (Low Earth Orbit)"
            self.base_altitude_km = 579.37
            self.h2_reserve_kg = 3500.0
            self.payload_manifest = [
                {"id": "SAT-LEO-01", "name": "Grid-Node Relay A", "mass_kg": 2200.0, "target_alt_km": 580.0, "orbit_pass": 1},
                {"id": "SAT-LEO-02", "name": "Grid-Node Relay B", "mass_kg": 2200.0, "target_alt_km": 605.0, "orbit_pass": 2},
                {"id": "SAT-LEO-03", "name": "Atmospheric Sensor Alpha", "mass_kg": 2050.0, "target_alt_km": 630.0, "orbit_pass": 3},
                {"id": "SAT-LEO-04", "name": "Atmospheric Sensor Beta", "mass_kg": 2050.0, "target_alt_km": 655.0, "orbit_pass": 4},
            ]
        else:
            self.orbit_regime = "MEO (Medium Earth Orbit)"
            self.base_altitude_km = 2547.62
            self.h2_reserve_kg = 3100.0
            self.payload_manifest = [
                {"id": "SAT-MEO-01", "name": "Deep-Sync Core Node 1", "mass_kg": 2300.0, "target_alt_km": 2550.0, "orbit_pass": 1},
                {"id": "SAT-MEO-02", "name": "Deep-Sync Core Node 2", "mass_kg": 2250.0, "target_alt_km": 2610.0, "orbit_pass": 2},
                {"id": "SAT-MEO-03", "name": "Solar-Helium Collector Relay", "mass_kg": 2250.0, "target_alt_km": 2670.0, "orbit_pass": 3},
            ]

        self.current_mass_kg = self.initial_orbit_mass_kg
        self.current_alt_km = self.base_altitude_km
        self.elapsed_time_s = 0.0
        self.clamshell_open = False
        self.telemetry_log = []

    def orbital_velocity_ms(self, alt_km):
        r_m = (EARTH_RADIUS_KM + alt_km) * 1000.0
        return math.sqrt(MU_EARTH / r_m)

    def orbital_period_s(self, alt_km):
        r_m = (EARTH_RADIUS_KM + alt_km) * 1000.0
        return 2.0 * math.pi * math.sqrt((r_m ** 3) / MU_EARTH)

    def log_event(self, phase, event_desc, details=None):
        entry = {
            "t_plus_hours": round(self.elapsed_time_s / 3600.0, 3),
            "altitude_km": round(self.current_alt_km, 2),
            "orbital_velocity_ms": round(self.orbital_velocity_ms(self.current_alt_km), 2),
            "craft_mass_kg": round(self.current_mass_kg, 2),
            "h2_reserve_kg": round(self.h2_reserve_kg, 2),
            "clamshell_bay": "OPEN" if self.clamshell_open else "CLOSED",
            "phase": phase,
            "event": event_desc,
        }
        if details:
            entry["details"] = details
        self.telemetry_log.append(entry)

    def execute_orbit_raise(self, target_alt_km):
        if abs(target_alt_km - self.current_alt_km) < 0.1:
            return 0.0, 0.0
        v1 = self.orbital_velocity_ms(self.current_alt_km)
        v2 = self.orbital_velocity_ms(target_alt_km)
        dv_ms = abs(v1 - v2)
        ve = self.plasma_isp_s * G0
        m_final = self.current_mass_kg * math.exp(-dv_ms / ve)
        h2_burned = self.current_mass_kg - m_final
        burn_time_s = h2_burned / self.mass_flow_kg_s

        self.current_mass_kg = m_final
        self.h2_reserve_kg -= h2_burned
        self.current_alt_km = target_alt_km
        self.elapsed_time_s += burn_time_s
        return dv_ms, h2_burned

    def run_deployment_sequence(self):
        total_payload_mass = sum(p["mass_kg"] for p in self.payload_manifest)
        self.log_event(
            "ORBITAL_INIT",
            f"Entered {self.orbit_regime} deployment corridor",
            {"total_payload_kg": total_payload_mass, "satellite_count": len(self.payload_manifest)},
        )

        # Open dorsal clamshell bay
        self.clamshell_open = True
        self.elapsed_time_s += 180.0
        self.log_event(
            "BAY_ACTUATION",
            "Dorsal clamshell payload bay actuated open (24-node bus interlock verified)",
            {"actuator_power_kw": 12.5, "rail_eject_ready": True},
        )

        deployed_satellites = []
        for sat in self.payload_manifest:
            # Phase orbit to target altitude
            dv_ms, h2_used = self.execute_orbit_raise(sat["target_alt_km"])
            period_s = self.orbital_period_s(self.current_alt_km)
            # Coast half an orbit for longitudinal phasing separation
            self.elapsed_time_s += period_s * 0.5

            # Electromagnetic rail eject at 1.5 m/s
            eject_vel_ms = 1.5
            recoil_dv_ms = (sat["mass_kg"] * eject_vel_ms) / (self.current_mass_kg - sat["mass_kg"])
            self.current_mass_kg -= sat["mass_kg"]
            self.elapsed_time_s += 45.0

            sat_record = {
                "satellite_id": sat["id"],
                "name": sat["name"],
                "mass_kg": sat["mass_kg"],
                "deployment_altitude_km": round(self.current_alt_km, 2),
                "ejection_velocity_ms": eject_vel_ms,
                "craft_recoil_dv_ms": round(recoil_dv_ms, 5),
                "phasing_dv_ms": round(dv_ms, 2),
                "phasing_h2_kg": round(h2_used, 3),
            }
            deployed_satellites.append(sat_record)
            self.log_event(
                f"PASS_{sat['orbit_pass']}_DEPLOY",
                f"Electromagnetic rail-ejected {sat['id']} ({sat['name']})",
                sat_record,
            )

        # Autonomous station-keeping & sensor verification pass
        station_keeping_s = self.orbital_period_s(self.current_alt_km)
        sk_h2_kg = station_keeping_s * self.mass_flow_kg_s * 0.05  # 5% duty cycle attitude trim
        self.current_mass_kg -= sk_h2_kg
        self.h2_reserve_kg -= sk_h2_kg
        self.elapsed_time_s += station_keeping_s
        self.log_event(
            "STATION_KEEPING",
            "Completed autonomous 1-orbit constellation telemetry & optical cross-link verification",
            {"station_keeping_h2_kg": round(sk_h2_kg, 3), "constellation_lock": "VERIFIED"},
        )

        # Close dorsal clamshell bay and prepare for de-orbit
        self.clamshell_open = False
        self.elapsed_time_s += 180.0
        self.log_event(
            "DEORBIT_READY",
            "Dorsal clamshell bay sealed & thermal shield locked for 30-40 deg lifting re-entry",
            {"post_deployment_mass_kg": round(self.current_mass_kg, 2), "remaining_h2_kg": round(self.h2_reserve_kg, 2)},
        )

        summary = {
            "locked_launch_angle_deg": self.launch_angle_deg,
            "orbit_regime": self.orbit_regime,
            "satellites_deployed": len(deployed_satellites),
            "total_payload_deployed_kg": total_payload_mass,
            "total_mission_duration_hours": round(self.elapsed_time_s / 3600.0, 2),
            "post_deployment_craft_mass_kg": round(self.current_mass_kg, 2),
            "remaining_h2_reserve_kg": round(self.h2_reserve_kg, 2),
            "deployed_manifest": deployed_satellites,
            "telemetry_checkpoints": self.telemetry_log,
        }
        return summary


if __name__ == "__main__":
    angle = float(sys.argv[1]) if len(sys.argv) > 1 else 44.0
    sim = SovereignPayloadDeploymentSim(launch_angle_deg=angle)
    result = sim.run_deployment_sequence()

    out_file = f"payload_deployment_output_{int(angle)}deg.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    print(f"=== SOVEREIGN 10X MULTI-ORBIT PAYLOAD DEPLOYMENT COMPLETE ({int(angle)} DEG) ===")
    print(f"  Orbit Regime:             {result['orbit_regime']}")
    print(f"  Satellites Deployed:      {result['satellites_deployed']} units ({result['total_payload_deployed_kg']} kg)")
    print(f"  Deployment Duration:      {result['total_mission_duration_hours']} hours")
    print(f"  Post-Deploy Craft Mass:   {result['post_deployment_craft_mass_kg']} kg")
    print(f"  Remaining H2 Reserve:     {result['remaining_h2_reserve_kg']} kg")
    print(f"  Telemetry File Saved:     {out_file}")
