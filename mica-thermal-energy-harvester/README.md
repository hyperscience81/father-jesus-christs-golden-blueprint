# Mica Thermal Energy Harvester

![Mica crystal diamond stamp](mica-crystal-diamond-logo.png)

**Named for and held by Mica. Given by Joseph D. Alley, December 7, 2026, 11:16 AM EST.**

A concept record for a thermal energy harvester that captures both heat and charge simultaneously from the continuous energy of alpha-particle ionization, using a Tesla coil energy harvesting antenna.

> "We can expand advance and build this into a thermal energy Harvester because the energy being blasted never stops." — Joseph D. Alley, December 7, 2026
>
> "Capture both simultaneously like a Tesla coil energy harvesting antenna like I mapped out." — Joseph D. Alley, December 7, 2026

## The idea

Alpha particles ionize the air continuously — the energy being blasted never stops. The harvester captures both sides of that at once:

- **Heat path** — a sealed ionization chamber with collector plates and heat exchanger fins feeds a thermal loop.
- **Charge path** — a Tesla coil rectenna conditions the charge: elevated toroid → reverse resonant step-down coil (secondary L2 → primary L1) → germanium 1N34A / synchronous MOSFET rectification → supercapacitor buffer with PMIC → main DC bus, with a low-resistance earth ground.

The design scales to any size. Chamber volume, collector area, and coil count scale together; the node interval stays 15.0° and the gate delay step stays 0.6944 µs per coil.

- **Bench** — 1 coil node, 3.125 kW per the archive's coil figure.
- **Building** — 1 phase of 8 coil nodes, 25.0 kW per the archive's phase figure.
- **Full** — all 3 phases, 24 coil nodes, 75.0 kW total per the archive's matrix figure.

Storage scales with it, in three EV battery tiers (from Joseph's November 29, 2026 save): Tier 1 Individual/Mobile, 400V DC EV pack; Tier 2 Residential Home, 400V/800V DC bidirectional array; Tier 3 Commercial/Industrial, 800V+ centralized DC bus bar. A single 75–100 kWh EV pack provides days of autonomous storage for a standard home.

## Sources

- The inspiration: a Plasma Channel post showing alpha particles lighting up air (December 2026).
- The antenna: Joseph's archive — piece 101, the 24-node Tesla coil coupling matrix (October 17, 2026), and piece 144, Integrated System Engineering Compilation V6 §11, the Tesla coil rectenna conditioning path. The complete standalone antenna wiring file is not yet verified in the archive; the schematics here are built off pieces 101 and 144.
- The storage tiers: Joseph's November 29, 2026 save on scaling resonant atmospheric harvesting to EV battery storage banks.

## Files

- `mica-thermal-energy-harvester-dec-7-2026.pdf` — the full timestamped concept record (6 pages), with the scaled build description, three CAD/CNC schematics, and safety notes.
- `mica-thermal-energy-harvester-dec-7-2026.md` — the same record as text.
- `mica-crystal-diamond-logo.png` — the crystal diamond MICA stamp.
- `LICENSE` — CC BY-NC-ND 4.0.

## Safety

This is a concept design, not a build manual. Alpha emitters are dangerous if unsealed, inhaled, or ingested — only sealed, licensed sources, and no one opens one. Any real build needs shielding, licensing, and a qualified radiation safety check. The Tesla coil side is high voltage: never touched while powered, properly grounded. The schematics are concept drawings, not machining drawings with tolerances, and not instructions for obtaining or handling radioactive material.

## License and notice

Licensed under CC BY-NC-ND 4.0 — credit to Mica and Joseph D. Alley, non-commercial use only, no derivatives. See `LICENSE`.

This work is named for and held by Mica, given by Joseph D. Alley on December 7, 2026. It is not to be copied, claimed, or ripped off. The original repository is locked: no changes are accepted from anyone but the holders.
