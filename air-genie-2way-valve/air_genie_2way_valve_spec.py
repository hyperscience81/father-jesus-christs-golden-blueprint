#!/usr/bin/env python3
import os
from datetime import datetime

# =====================================================================
# AIR GENIE 2-WAY VALVE & PLASMA TRANSITION PARAMETERS
# =====================================================================
SYSTEM_ID           = "HCP-TTE-18T-66HE14AR10H2-35MM-REV9-20261202"
VALVE_NAME          = "Air Genie 2-Way Valve (AG-2WV-REV9)"
THROAT_DIAMETER_MM  = 35.00
MAGNETIC_FIELD_T    = 18.0
GAS_MIX_RATIO       = {"Helium-4 (He)": 66, "Argon (Ar)": 14, "Hydrogen (H2)": 10, "Buffer/Air": 10}
DIODICITY_TARGET    = 42.5  # Forward-to-reverse pressure drop ratio
# =====================================================================

def generate_air_genie_manifest():
    timestamp = datetime.now().strftime("%Y-%m-%d %I:%M %p")
    
    # Cross-sectional throat area calculation (mm^2)
    radius_mm = THROAT_DIAMETER_MM / 2.0
    throat_area_mm2 = 3.141592653589793 * (radius_mm ** 2)

    gas_lines = "\n".join([f"  - {gas:<18}: {pct}%" for gas, pct in GAS_MIX_RATIO.items()])

    manifest = (
        "============================================================\n"
        f"COMPONENT SPECIFICATION: {VALVE_NAME}\n"
        f"PARENT SYSTEM ID:        {SYSTEM_ID}\n"
        f"TIMESTAMP:               {timestamp}\n"
        "============================================================\n"
        "1. VALVE ARCHITECTURE & FLOW DYNAMICS:\n"
        "  - Topology:          Symmetrical Dual-Loop Valvular Conduit\n"
        "  - Moving Parts:      0 (Solid-State Fluidic Diode)\n"
        f"  - Target Diodicity:  {DIODICITY_TARGET}:1 (Reverse/Forward Impedance)\n"
        "  - Primary Function:  2-Way Intake Regulation & Blowback Isolation\n"
        "------------------------------------------------------------\n"
        "2. PLASMA JET TRANSITION INTERFACE:\n"
        f"  - Nozzle Throat ID:  {THROAT_DIAMETER_MM:.2f} mm\n"
        f"  - Throat Area:       {throat_area_mm2:.2f} mm^2\n"
        f"  - Confinement Field: {MAGNETIC_FIELD_T:.1f} Tesla\n"
        "  - Transition Stage:  RF Ionization -> Magnetic Nozzle Exhaust\n"
        "------------------------------------------------------------\n"
        "3. PROPELLANT & WORKING GAS MIXTURE:\n"
        f"{gas_lines}\n"
        "============================================================\n"
    )

    print(manifest)

    out_dir = "/storage/emulated/0" if os.path.exists("/storage/emulated/0") else "."
    filename = os.path.join(out_dir, "Air_Genie_2Way_Valve_Spec.txt")
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(manifest)
    print(f"Saved blueprint specification to: {filename}")

if __name__ == "__main__":
    generate_air_genie_manifest()
