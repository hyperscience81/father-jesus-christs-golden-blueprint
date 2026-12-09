#!/usr/bin/env python3
import math
import os
from datetime import datetime, timezone

def write_ascii_stl(filename, triangles):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("solid CLHL_4466_Unit_Cell\n")
        for normal, v1, v2, v3 in triangles:
            f.write(f"  facet normal {normal[0]:.6f} {normal[1]:.6f} {normal[2]:.6f}\n")
            f.write("    outer loop\n")
            f.write(f"      vertex {v1[0]:.6f} {v1[1]:.6f} {v1[2]:.6f}\n")
            f.write(f"      vertex {v2[0]:.6f} {v2[1]:.6f} {v2[2]:.6f}\n")
            f.write(f"      vertex {v3[0]:.6f} {v3[1]:.6f} {v3[2]:.6f}\n")
            f.write("    endloop\n")
            f.write("  endfacet\n")
        f.write("endsolid CLHL_4466_Unit_Cell\n")

def generate_strut_triangles(p1, p2, width=4.0, height=2.0):
    dx, dy, dz = p2[0] - p1[0], p2[1] - p1[1], p2[2] - p1[2]
    length = math.hypot(dx, dy)
    if length == 0:
        return []
    nx, ny = -dy / length * (width / 2.0), dx / length * (width / 2.0)
    hz = height / 2.0

    b1 = (p1[0] + nx, p1[1] + ny, p1[2] - hz)
    b2 = (p1[0] - nx, p1[1] - ny, p1[2] - hz)
    b3 = (p2[0] - nx, p2[1] - ny, p2[2] - hz)
    b4 = (p2[0] + nx, p2[1] + ny, p2[2] - hz)

    t1 = (p1[0] + nx, p1[1] + ny, p1[2] + hz)
    t2 = (p1[0] - nx, p1[1] - ny, p1[2] + hz)
    t3 = (p2[0] - nx, p2[1] - ny, p2[2] + hz)
    t4 = (p2[0] + nx, p2[1] + ny, p2[2] + hz)

    return [
        ((0.0, 0.0, 1.0), t1, t2, t3), ((0.0, 0.0, 1.0), t1, t3, t4),
        ((0.0, 0.0, -1.0), b1, b3, b2), ((0.0, 0.0, -1.0), b1, b4, b3),
        ((0.0, 1.0, 0.0), b1, b4, t4), ((0.0, 1.0, 0.0), b1, t4, t1),
        ((0.0, -1.0, 0.0), b2, t3, b3), ((0.0, -1.0, 0.0), b2, t2, t3),
    ]

def build_rev3_bundle():
    print("============================================================")
    print("  CLHL-4466 REVISION 3 — PARABOLIC f/D & 3D STL GENERATOR")
    print("============================================================")
    try:
        cell_pitch_mm = float(input("Bistable Cell Pitch L_cell in mm (default 100.0): ").strip() or "100.0")
        aperture_m = float(input("Target Antenna Diameter D in meters (default 12.0): ").strip() or "12.0")
        fd_ratio = float(input("Target Focal-Length-to-Diameter Ratio f/D (default 0.45): ").strip() or "0.45")
    except ValueError:
        cell_pitch_mm, aperture_m, fd_ratio = 100.0, 12.0, 0.45

    angle_primary = 44.0
    angle_secondary = 66.0
    torsional_diff = angle_secondary - angle_primary
    overlap_mm = cell_pitch_mm * 0.50

    focal_length_m = aperture_m * fd_ratio
    dish_depth_m = (aperture_m ** 2) / (16.0 * focal_length_m)
    aperture_mm = aperture_m * 1000.0
    focal_mm = focal_length_m * 1000.0
    est_rings = math.ceil((aperture_mm / 2.0) / (cell_pitch_mm * math.sqrt(3)))

    outer_radius_mm = aperture_mm / 2.0
    outer_z_mm = (outer_radius_mm ** 2) / (4.0 * focal_mm)
    outer_arc_slope = math.degrees(math.atan(outer_radius_mm / (2.0 * focal_mm)))
    max_pinch_comp_pct = round((1.0 - math.cos(math.radians(outer_arc_slope))) * 100.0, 3)

    now_local = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p EST")
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    doc_id = "CLHL-4466-2026-1202-REV3"

    vertices = []
    vertex_lines = []
    for pos in range(1, 7):
        theta_deg = (pos - 1) * 60.0
        theta_rad = math.radians(theta_deg)
        vx = round(cell_pitch_mm * math.cos(theta_rad), 3)
        vy = round(cell_pitch_mm * math.sin(theta_rad), 3)
        vz = round(((vx ** 2 + vy ** 2) / (4.0 * focal_mm)), 4)
        vertices.append((vx, vy, vz))
        role = "Radial Load (44.0 deg)" if pos % 2 != 0 else "Circumferential Lock (66.0 deg)"
        vertex_lines.append(
            f"  Node {pos} [{theta_deg:5.1f} deg]: X={vx:8.3f}, Y={vy:8.3f}, Z={vz:7.4f} mm | {role}"
        )

    stl_triangles = []
    center_pt = (0.0, 0.0, 0.0)
    for idx in range(6):
        v_curr = vertices[idx]
        v_next = vertices[(idx + 1) % 6]
        stl_triangles.extend(generate_strut_triangles(center_pt, v_curr, width=4.5, height=2.2))
        stl_triangles.extend(generate_strut_triangles(v_curr, v_next, width=4.0, height=2.0))

    ledger_text = (
        "====================================================================\n"
        "MASTER ENGINEERING LEDGER & TIMESTAMPED LICENSE RECORD (REV 3)\n"
        "====================================================================\n"
        f"Document ID:      {doc_id}\n"
        f"Timestamp (UTC):  {now_utc}\n"
        f"Timestamp (EST):  {now_local}\n"
        "Inventor/Author:  Joseph Daniel Alley (GitHub: hyperscience81)\n"
        "Copyright:        (c) 2026 Joseph Daniel Alley. All Rights Reserved.\n"
        "====================================================================\n"
        "PARABOLIC REFLECTOR & f/D PINCH-RATIO PARAMETERS:\n"
        f"  Target Aperture (D):       {aperture_m:.2f} m ({est_rings} concentric hex rings)\n"
        f"  Focal-to-Diameter (f/D):   {fd_ratio:.3f}\n"
        f"  Parabolic Focal Length:    {focal_length_m:.3f} m ({focal_mm:,.1f} mm)\n"
        f"  Dish Center Depth (h):     {dish_depth_m:.4f} m ({outer_z_mm:,.2f} mm)\n"
        f"  Rim Parabolic Slope:       {outer_arc_slope:.2f} deg\n"
        f"  Outer Ring Pinch Delta:    {max_pinch_comp_pct:.3f}% radial contraction\n"
        "--------------------------------------------------------------------\n"
        "ASYMMETRIC TORSIONAL & COMPOSITE SPECIFICATIONS:\n"
        f"  Bistable Cell Pitch (L):   {cell_pitch_mm:.2f} mm (Overlap: {overlap_mm:.2f} mm)\n"
        f"  Primary Boom Twist:        {angle_primary:.1f} deg (-1.0 deg shrinkage buffer)\n"
        f"  Secondary Boom Twist:      {angle_secondary:.1f} deg (+6.0 deg hex preload)\n"
        f"  Active Torsional Buffer:   {torsional_diff:.1f} deg differential\n"
        "  Structural Matrix:         High-Modulus Carbon-Fiber Laminate\n"
        "--------------------------------------------------------------------\n"
        "3D PARABOLIC HEXAGONAL UNIT CELL VERTICES (Z = r^2 / 4f):\n"
        + "\n".join(vertex_lines) + "\n"
        "====================================================================\n"
        "LICENSE DECLARATION: Original architectural design, dimensional\n"
        "ratios, parabolic pinch equations, and 3D geometry by Joseph Daniel\n"
        "Alley. All Rights Reserved.\n"
        "====================================================================\n"
    )

    print("\n" + ledger_text)

    out_dir = "/storage/emulated/0"
    txt_path = os.path.join(out_dir, f"{doc_id}.txt") if os.path.exists(out_dir) else f"{doc_id}.txt"
    stl_path = os.path.join(out_dir, "CLHL-4466-unit-cell.stl") if os.path.exists(out_dir) else "CLHL-4466-unit-cell.stl"

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(ledger_text)
    write_ascii_stl(stl_path, stl_triangles)

    print(f"[SAVED] REV 3 Ledger: {txt_path}")
    print(f"[SAVED] 3D STL Mesh:  {stl_path} ({len(stl_triangles)} facets)")

if __name__ == "__main__":
    build_rev3_bundle()
