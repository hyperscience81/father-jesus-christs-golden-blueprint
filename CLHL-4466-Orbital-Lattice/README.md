# Asymmetric 44°/66° Cuban-Link Hexagonal Lattice (`CLHL-4466`)

**Document ID:** `CLHL-4466-2026-1202-REV2`  
**Author / Inventor:** Joseph Daniel Alley (`hyperscience81`)  
**Timestamp (UTC):** `2026-12-02T14:05:05Z`  
**License:** Copyright © 2026 Joseph Daniel Alley. All Rights Reserved.

---

## Overview
The **Asymmetric 44°/66° Cuban-Link Hexagonal Lattice** is a structural geometry and deployment architecture for foldable, cellular, coilable composite booms used in large-aperture orbital antennas and space structures. By interlocking bistable diamond cells along an offset helical twist and grouping six segments into alternating hexagonal trusses, the lattice achieves self-locking mechanical rigidity without orbital welding or external fasteners.

---

## Core Engineering Specifications

### 1. Cuban-Link Interlocking Geometry
* **Longitudinal Pitch Offset:** Adjacent booms are staggered by `0.5 × L_cell` (`50.00 mm` at `100.00 mm` baseline pitch).
* **Helical Nesting:** Open diamond apertures of primary booms nest directly into the actuator-pinched bistable bays of adjacent booms.
* **Detent Locking:** Pinched bistable states serve as mechanical detents, locking adjacent links under deployment tension.

### 2. Asymmetric 44° / 66° Torsional Differential
* **44° Primary Load Path (Nodes 1, 3, 5):** Set `1.0°` below the `45°` neutral shear axis to provide rotational clearance against cryogenic thermal contraction ("negative changes") and actuator over-pinching.
* **66° Secondary Locking Path (Nodes 2, 4, 6):** Set `6.0°` above the `60°` standard hexagonal vector to maintain continuous spring-loaded pre-tension and eliminate deployment backlash during under-actuation.
* **22° Active Buffer (`66° - 44°`):** Prevents zero-stiffness dead zones across the truss during transition from coiled stowage to full parabolic deployment.

### 3. Composite Material & Dimensional Baseline (REV2)
* **Primary Structural Matrix:** High-modulus carbon-fiber composite laminates (selected over steel for mass-to-stiffness efficiency and minimal thermal expansion drift).
* **Bistable Flexure Zones:** Woven carbon-fiber thin-ply shells engineered for repeatable elastic snap-through without delamination.
* **Target Baseline Aperture:** `12.00 m` diameter (`35` concentric hexagonal rings at `100.00 mm` cell pitch).

---

## Hexagonal Unit Cell Coordinates & Sequencing Matrix

| Node Position | Structural Role | Helical Twist Angle | Vertex Coordinates (`X`, `Y`) | Primary Function |
| :--- | :--- | :--- | :--- | :--- |
| **Node 1 (`0.0°`)** | Radial Load Path | `44.0°` | `100.000 mm, 0.000 mm` | Thermal shrinkage & over-pinch buffer |
| **Node 2 (`60.0°`)** | Circumferential Lock | `66.0°` | `50.000 mm, 86.603 mm` | Pre-loaded tension & backlash elimination |
| **Node 3 (`120.0°`)** | Radial Load Path | `44.0°` | `-50.000 mm, 86.603 mm` | Thermal shrinkage & over-pinch buffer |
| **Node 4 (`180.0°`)** | Circumferential Lock | `66.0°` | `-100.000 mm, 0.000 mm` | Pre-loaded tension & backlash elimination |
| **Node 5 (`240.0°`)** | Radial Load Path | `44.0°` | `-50.000 mm, -86.603 mm` | Thermal shrinkage & over-pinch buffer |
| **Node 6 (`300.0°`)** | Circumferential Lock | `66.0°` | `50.000 mm, -86.603 mm` | Pre-loaded tension & backlash elimination |

---

## Intellectual Property Notice
Copyright © 2026 Joseph Daniel Alley. All Rights Reserved. No part of this architectural specification, angular ratio set (`44°/66°`), or sequential actuation method may be reproduced, distributed, or utilized commercially without explicit written authorization from the author.
