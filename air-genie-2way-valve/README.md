# Air Genie 2-Way Valve (AG-2WV-REV9)

**Author:** Joseph Daniel Alley (J Alley / hyperscience81)
**Parent system:** HCP-TTE-18T-66HE14AR10H2-35MM-REV9-20261202 — Hydrogen Cold Plasma Thruster
**Renamed:** December 2, 2026, 10:14 PM EST — Tesla valve redesign renamed Air Genie 2-Way Valve
**Spec timestamp:** December 3, 2026, 08:20 AM EST

## What it is

Air Genie is a redesigned Tesla valve — a solid-state fluidic diode with 0 moving parts — used as the 2-way intake and plasma-jet transition valve for the Hydrogen Cold Plasma Thruster.

- Topology: Symmetrical Dual-Loop Valvular Conduit
- Target diodicity: 42.5:1 (reverse/forward impedance) — see note below
- Primary function: 2-way intake regulation and blowback isolation

## Key specs (AG-2WV-REV9)

- Nozzle throat ID: 35.00 mm
- Throat area: 962.11 mm²
- Confinement field: 18.0 Tesla
- Transition stage: RF ionization → magnetic nozzle exhaust
- Propellant / working gas: 66% Helium-4, 14% Argon, 10% Hydrogen, 10% Buffer/Air

## Files

- `Air_Genie_2Way_Valve_Spec.txt` — component specification, generated Dec 3, 2026 08:20 AM
- `air_genie_2way_valve_spec.py` — Python generator for the spec (runs clean in Pydroid 3 / Python 3)

## Note on figures

Diodicity is stated differently in different parts of the source thread (35.0:1 in the spec, 40.0:1 / 42.9:1 in bench cycles, 42.5:1 in the master blueprint summary). The 42.5:1 figure above is the master-blueprint target. These figures are as generated in Joseph's own design threads and have not been independently verified as engineering results.

## License

CC BY-SA 4.0 (documentation) / CERN-OHL-S-2.0 (hardware) / Apache-2.0 (code), unless stated otherwise in a file.

© Joseph Daniel Alley — All Rights Reserved where the license does not grant use. Please do not copy or reuse without following the license terms.

*This is a work in progress. More files from the AG-2WV-REV9 package (CNC G-code, pinout, controller, thermal collector, microgrid bridge) will be added as they are finished.*
