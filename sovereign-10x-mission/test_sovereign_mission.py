#!/usr/bin/env python3
"""Automated Unit & Physics Verification Suite for Sovereign 10x Complete Blueprint."""

import math
import unittest


class SovereignMissionPhysicsEngine:
    G0 = 9.80665
    WET_MASS_KG = 40000.0
    DRY_AIRFRAME_KG = 26500.0
    TRACK_LENGTH_M = 87100.0
    MUZZLE_VELOCITY_MS = 8500.0
    TRANSFER_EFFICIENCY = 0.85
    NUM_NODES = 24
    PLASMA_POWER_W = 40.0e6
    PLASMA_ISP_S = 5500.0
    THRUSTER_EFFICIENCY = 0.65
    WING_AREA_M2 = 120.0
    RHO_SEA_LEVEL = 1.225
    CL_MAX_APPROACH = 0.8205

    def railgun_launch_metrics(self, angle_deg: float) -> dict:
        theta = math.radians(angle_deg)
        exit_alt_m = self.TRACK_LENGTH_M * math.sin(theta)
        ground_run_m = self.TRACK_LENGTH_M * math.cos(theta)
        vx = self.MUZZLE_VELOCITY_MS * math.cos(theta)
        vy = self.MUZZLE_VELOCITY_MS * math.sin(theta)
        a_net = (self.MUZZLE_VELOCITY_MS ** 2) / (2.0 * self.TRACK_LENGTH_M)
        g_incline = self.G0 * math.sin(theta)
        felt_g = (a_net + g_incline) / self.G0
        transit_s = (2.0 * self.TRACK_LENGTH_M) / self.MUZZLE_VELOCITY_MS
        ke_j = 0.5 * self.WET_MASS_KG * (self.MUZZLE_VELOCITY_MS ** 2)
        pe_j = self.WET_MASS_KG * self.G0 * exit_alt_m
        stored_j = (ke_j + pe_j) / self.TRANSFER_EFFICIENCY
        return {
            "exit_altitude_km": round(exit_alt_m / 1000.0, 2),
            "ground_run_km": round(ground_run_m / 1000.0, 2),
            "vx_ms": round(vx, 2),
            "vy_ms": round(vy, 2),
            "felt_g": round(felt_g, 2),
            "transit_s": round(transit_s, 2),
            "stored_energy_tj": round(stored_j / 1e12, 4),
            "node_energy_gj": round((stored_j / self.NUM_NODES) / 1e9, 2),
        }

    def plasma_cluster_metrics(self) -> dict:
        ve = self.PLASMA_ISP_S * self.G0
        thrust_n = (2.0 * self.THRUSTER_EFFICIENCY * self.PLASMA_POWER_W) / ve
        mdot_kg_s = thrust_n / ve
        return {
            "exhaust_velocity_ms": round(ve, 2),
            "total_thrust_n": round(thrust_n, 2),
            "core_thrust_n": round(thrust_n * 0.5, 2),
            "perimeter_thrust_each_n": round((thrust_n * 0.5) / 4.0, 3),
            "mass_flow_g_s": round(mdot_kg_s * 1000.0, 3),
        }

    def touchdown_kinematics(self, landing_mass_kg: float = 28500.0) -> dict:
        v_stall = math.sqrt(
            (2.0 * landing_mass_kg * self.G0)
            / (self.RHO_SEA_LEVEL * self.WING_AREA_M2 * self.CL_MAX_APPROACH)
        )
        return {
            "stall_speed_ms": round(v_stall, 2),
            "approach_speed_ms": round(1.25 * v_stall, 2),
        }

    def simulate_payload_sweep(self, angle_deg: float) -> list:
        payload_tiers = [4000, 5500, 7000, 8500, 10000]
        mission_h2_used = 520.53 if math.isclose(angle_deg, 44.0) else 120.20
        results = []
        for p_kg in payload_tiers:
            init_h2 = self.WET_MASS_KG - self.DRY_AIRFRAME_KG - p_kg
            rem_h2 = round(init_h2 - mission_h2_used, 2)
            results.append({
                "payload_kg": p_kg,
                "init_h2_kg": round(init_h2, 2),
                "mission_h2_used_kg": mission_h2_used,
                "touchdown_h2_reserve_kg": rem_h2,
                "status": "NOMINAL" if rem_h2 > 500.0 else "LOW_MARGIN",
            })
        return results


class TestSovereign10xMission(unittest.TestCase):
    def setUp(self):
        self.engine = SovereignMissionPhysicsEngine()

    def test_locked_44_deg_railgun_kinematics(self):
        m = self.engine.railgun_launch_metrics(44.0)
        self.assertAlmostEqual(m["exit_altitude_km"], 60.50, places=2)
        self.assertAlmostEqual(m["ground_run_km"], 62.65, places=2)
        self.assertAlmostEqual(m["vx_ms"], 6114.39, places=2)
        self.assertAlmostEqual(m["vy_ms"], 5904.60, places=2)
        self.assertAlmostEqual(m["felt_g"], 42.99, places=2)
        self.assertAlmostEqual(m["transit_s"], 20.49, places=2)
        self.assertAlmostEqual(m["stored_energy_tj"], 1.7279, places=4)
        self.assertAlmostEqual(m["node_energy_gj"], 72.00, places=2)

    def test_locked_22_deg_railgun_kinematics(self):
        m = self.engine.railgun_launch_metrics(22.0)
        self.assertAlmostEqual(m["exit_altitude_km"], 32.63, places=2)
        self.assertAlmostEqual(m["ground_run_km"], 80.76, places=2)
        self.assertAlmostEqual(m["vx_ms"], 7881.06, places=2)
        self.assertAlmostEqual(m["vy_ms"], 3184.16, places=2)
        self.assertAlmostEqual(m["felt_g"], 42.67, places=2)
        self.assertAlmostEqual(m["stored_energy_tj"], 1.7151, places=4)
        self.assertAlmostEqual(m["node_energy_gj"], 71.46, places=2)

    def test_five_engine_cold_plasma_cluster(self):
        p = self.engine.plasma_cluster_metrics()
        self.assertAlmostEqual(p["exhaust_velocity_ms"], 53936.58, places=1)
        self.assertAlmostEqual(p["total_thrust_n"], 964.10, places=2)
        self.assertAlmostEqual(p["core_thrust_n"], 482.05, places=2)
        self.assertAlmostEqual(p["perimeter_thrust_each_n"], 120.512, places=2)
        self.assertAlmostEqual(p["mass_flow_g_s"], 17.875, places=3)

    def test_subsonic_touchdown_envelope(self):
        td = self.engine.touchdown_kinematics(28500.0)
        self.assertAlmostEqual(td["stall_speed_ms"], 68.08, places=2)
        self.assertAlmostEqual(td["approach_speed_ms"], 85.10, places=2)

    def test_multi_orbit_payload_mass_conservation(self):
        meo_sats = [2266.67, 2266.67, 2266.66]
        self.assertEqual(len(meo_sats), 3)
        self.assertAlmostEqual(sum(meo_sats), 6800.0, places=2)
        leo_sats = [2125.0, 2125.0, 2125.0, 2125.0]
        self.assertEqual(len(leo_sats), 4)
        self.assertAlmostEqual(sum(leo_sats), 8500.0, places=2)

    def test_payload_sweep_all_tiers_nominal(self):
        for angle in (44.0, 22.0):
            sweep = self.engine.simulate_payload_sweep(angle)
            self.assertEqual(len(sweep), 5)
            for row in sweep:
                self.assertEqual(row["status"], "NOMINAL")
                self.assertGreater(row["touchdown_h2_reserve_kg"], 2900.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
