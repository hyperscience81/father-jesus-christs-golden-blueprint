#!/usr/bin/env python3
"""ALL CONNECT (TM) Parametric CNC & Tolerance Generator - REV-2026.12-TOL"""
import argparse, json, hashlib

def generate_all_connect(mode="2x16", thickness=0.750):
    trunks = [(15.0, 24.5)] if mode == "1x16" else [(9.0, 24.5), (21.0, 24.5)]
    branches = [(4.5 + c*3.0, y) for y in (7.4, 4.2) for c in range(8)]
    return {
        "brand": "ALL CONNECT",
        "revision": "REV-2026.12-TOL",
        "panel_in": [30.0, 30.0, thickness],
        "mode": mode,
        "tolerances_in": {
            "dock_and_bore_diametral": 0.0040,
            "dock_and_bore_radial": 0.0020,
            "seal_and_press_diametral": 0.0006,
            "seal_and_press_radial": 0.0003,
            "combined_stack": 0.0046,
            "net_span": 0.0034
        },
        "trunks": trunks,
        "branches": branches
    }

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["1x16", "2x16"], default="2x16")
    p.add_argument("--thickness", type=float, default=0.750)
    a = p.parse_args()
    out = json.dumps(generate_all_connect(a.mode, a.thickness), indent=2)
    print(out)
    print("SHA256:", hashlib.sha256(out.encode()).hexdigest())
