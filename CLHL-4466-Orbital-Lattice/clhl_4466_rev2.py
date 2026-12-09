#!/usr/bin/env python3
import math
import os
from datetime import datetime, timezone

def build_rev2_ledger():
    print("============================================================")
    print("  CLHL-4466 REVISION 2 — COMPOSITE LATTICE & GITHUB BUILDER")
    print("============================================================")
    
    try:
        cell_pitch_mm = float(input("Enter Bistable Cell Pitch L_cell in mm (default 100.0): ").strip() or "100.0")
        aperture_m = float(input("Enter Target Antenna Diameter in meters (default 12.0): ").strip() or "12.0")
    except ValueError:
        cell_pitch_mm, aperture_m = 100.0, 12.0

    # Core Asymmetric Angles & Buffers
    angle_primary = 44.0
    angle_secondary = 66.0
    torsional_diff = angle_secondary - angle_primary
    overlap_mm = cell_pitch_mm * 0.50

    # Hexagonal Ring Geometry
    hex_radius_mm = cell_pitch_mm
    aperture_mm = aperture_m * 1000.0
    est_concentric_rings = math.ceil((aperture_mm / 2.0) / (hex_radius_mm * math.sqrt(3)))

    # Timestamps & Revision ID
    now_local = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p EST")
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    doc_id = "CLHL-4466-2026-1202-REV2"

    # Calculate 6-Node Vertex Coordinates (X, Y in mm)
    vertex_lines = []
    for pos in range(1, 7):
        theta_deg = (pos - 1) * 60.0
        theta_rad = math.radians(theta_deg)
        vx = round(hex_radius_mm * math.cos(theta_rad), 3)
        vy = round(hex_radius_mm * math.sin(theta_rad), 3)
        role = "Radial Load (44.0 deg)" if pos % 2 != 0 else "Circumferential Lock (66.0 deg)"
        vertex_lines.append(f"  Node {pos} [{theta_deg:5.1f} deg]: X={vx:8.3f} mm, Y={vy:8.3f} mm | {role}")

    ledger_text = (
        "====================================================================\n"
        "MASTER ENGINEERING LEDGER & TIMESTAMPED LICENSE RECORD (REV 2)\n"
        "====================================================================\n"
        f"Document ID:      {doc_id}\n"
        f"Timestamp (UTC):  {now_utc}\n"
        f"Timestamp (EST):  {now_local}\n"
        "Inventor/Author:  Joseph Daniel Alley (GitHub: hyperscience81)\n"
        "Copyright:        (c) 2026 Joseph Daniel Alley. All Rights Reserved.\n"
        "====================================================================\n"
        "MATERIAL & COMPOSITE SPECIFICATIONS:\n"
        "  Primary Structure:         High-Modulus Carbon-Fiber Laminate\n"
        "  Bistable Flexure Bays:     Thin-Ply Woven Carbon-Fiber Composite\n"
        "  Fastener Requirement:      Zero (Self-locking bistable detents)\n"
        "--------------------------------------------------------------------\n"
        "DIMENSIONAL & TORSIONAL PARAMETERS:\n"
        f"  Bistable Cell Pitch (L):   {cell_pitch_mm:.2f} mm\n"
        f"  Cuban-Link Overlap (0.5L): {overlap_mm:.2f} mm\n"
        f"  Primary Boom Twist:        {angle_primary:.1f} deg (-1.0 deg shrinkage buffer)\n"
        f"  Secondary Boom Twist:      {angle_secondary:.1f} deg (+6.0 deg hex preload)\n"
        f"  Active Torsional Buffer:   {torsional_diff:.1f} deg differential\n"
        f"  Target Antenna Aperture:   {aperture_m:.2f} m ({est_concentric_rings} concentric hex rings)\n"
        "--------------------------------------------------------------------\n"
        "HEXAGONAL UNIT CELL VERTEX COORDINATES:\n"
        + "\n".join(vertex_lines) + "\n"
        "====================================================================\n"
        "LICENSE DECLARATION: Original architectural design, dimensional\n"
        "ratios, and sequencing by Joseph Daniel Alley. All Rights Reserved.\n"
        "====================================================================\n"
    )

    print("\n" + ledger_text)

    out_dir = "/storage/emulated/0"
    filename = f"{doc_id}.txt"
    filepath = os.path.join(out_dir, filename) if os.path.exists(out_dir) else filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(ledger_text)
    print(f"[SAVED] Revision 2 exported to: {filepath}")

if __name__ == "__main__":
    build_rev2_ledger()
