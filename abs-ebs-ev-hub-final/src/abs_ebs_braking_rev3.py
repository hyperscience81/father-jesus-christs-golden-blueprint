#!/usr/bin/env python3
import math

PITCH_MM = 25.4 / 14.0
K_N_MM = 18.5
SEAT_M2 = (math.pi * 0.25 ** 2) * (0.0254 ** 2)
PSI_PER_TURN = ((PITCH_MM * K_N_MM) / SEAT_M2) / 6894.757

CLASSES = [
    ("PB-01", "Passenger / Light Duty",  100.0, 1.80, 2.75),
    ("PB-02", "Medium Commercial Truck", 110.0, 2.20, 3.15),
    ("PB-03", "Heavy Tractor (Class 8)", 125.0, 2.80, 3.60),
    ("PB-04", "Multi-Axle Trailer",      120.0, 2.50, 3.40),
    ("PB-05", "Custom / High-Output",    135.0, 2.90, 4.00),
]

def verify_abs_ebs():
    assert round(PSI_PER_TURN, 2) == 38.43
    for cid, name, op, drop, di in CLASSES:
        assert drop < 3.0
        turns = drop / PSI_PER_TURN
        deg = turns * 360.0
        print(f"[PASS] {cid} ({name}): {op:.0f} PSI | Drop <= {drop:.2f} PSI | {turns:.4f} turns ({deg:.1f} deg) | Di {di:.2f}")

if __name__ == "__main__":
    verify_abs_ebs()
