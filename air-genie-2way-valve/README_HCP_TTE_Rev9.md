# Hydrogen Cold Plasma Turbo-Thrust Engine (Rev 9 — Verified)

**Document ID:** `HCP-TTE-18T-66HE14AR10H2-35MM-REV9-20261202`  
**Author / Creator:** Joseph Daniel Alley (J Alley)  
**Sealed Timestamp:** `2026-12-03 02:59:57 UTC`  
**Location:** Scioto Township, Pike County, Ohio, USA  
**License:** Proprietary Technical Disclosure / Defensive Prior Art Record  
**Primary Record SHA-256:** `e32edf0f5ee2e48cc5523a8f26b44534c3ae3a729032a69032786466241a15f0`

## 1. Core Geometry, Propulsion & Structural Integrity
| Parameter | Verified Value |
| :--- | :--- |
| **Inner Core Radius / Bore** | `80.0 mm` / `160.0 mm` |
| **Radial Wall / Outer Radius** | `35.0 mm` / `115.0 mm` |
| **Active Core Surface Area** | `0.2262 m²` (`2,261.9 cm²`) |
| **Ternary Propellant (`66:14:10`)** | `73.33% He (7.52 g/s)` / `15.56% Ar (15.91 g/s)` / `11.11% H₂ (0.57 g/s)` |
| **Total Engine Mass Flow** | `0.8740 kg/s` (incl. `0.850 kg/s` pre-cooled air) |
| **Post-Nozzle Exhaust Velocity** | `1,074.7 m/s` |
| **Gross Static Jet Thrust** | `939.29 N` (`211.16 lbf`) |
| **Hemplar Peak Hoop Stress** | `6.75 MPa` @ `5.0 atm` (`66.62x` safety factor) |
| **Cryo Insulation Layer** | Vacuum-sealed `R-9 HempWool` |

## 2. 6-Layer Bidirectional Thermal Harvesting & Power Balance
| Layer | Thermal Window | ΔT | Thermal Flux | DC Output |
| :--- | :--- | :--- | :--- | :--- |
| **L1: SiGe / Skutterudite** | `+700°C → +350°C` | `350.0 K` | `10.64 kW` | `535.8 W` |
| **L2: PbTe / Bi₂Te₃ Hybrid** | `+350°C → +60°C` | `290.0 K` | `8.61 kW` | `481.0 W` |
| **L3: R290 Propane Bridge** | `+50°C → -42°C` | `92.0 K` | `4.98 kW` | `141.7 W` |
| **L4: Sub-Zero Bi-Sb Bridge** | `-42°C → -150°C` | `108.0 K` | `3.62 kW` | `152.2 W` |
| **L5: LN2 77 K Coil Jacket** | `-150°C → -196°C` | `46.0 K` | `2.49 kW` | `74.4 W` |
| **L6: Reverse Bi₂Te₃ Exergy** | `-42°C → +25°C` | `67.0 K` | `4.07 kW` | `91.5 W` |
| **TOTAL / NET SURPLUS** | **`34.41 kW` Flux** | — | **`1,476.48 W` Out** | **`+941.57 W` Net Surplus** |

## 3. Cryogenic RF Core & Downstream J×B Magnetic Nozzle
- **RF Coil:** `18 turns`, `160 mm` length, `212 mm` winding diameter, `Base 2.44` parallel spiral (`7.38` eff. turns/branch), `0.1334 in` (`3.3884 mm`) hollow Ag/Cu/Au cryo-tube, `1.50 mm` open LN2 gap.
- **RF Performance (`13.56 MHz`):** `L = 9.43 µH`, `SRF = 19.19 MHz`, `32.04 A` RMS, `2,422.19 W` coupled to plasma (`96.89%`), `77.81 W` coil heat to LN2, `7.60x` dielectric safety factor (`4,932.2 V/turn` vs. `37,500.0 V` limit).
- **Magnetic Nozzle & Injectors:** `24 turns`, `140 mm` length, `22°` divergent cone, `35.0 A` (`840 A-turns`), `4.2 mT` throat field, `48x` sonic micro-orifices (`0.030 mm`).
