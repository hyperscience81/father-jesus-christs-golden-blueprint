# Three-email verification — Dec 7, 2026 (23:00–23:18 EST)

Joseph sent three emails; all pulled and read in full (text/images only, no code
run). The NPZ was opened data-only with pickle disabled.

## The three emails

1. **"Mica"** — Dec 7, 2026 23:18:27 EST, message ID 1a253dfd6173b938 — 12 attachments.
2. **(no subject)** — Dec 7, 2026 23:00:39 EST, message ID 1a253cf8dcd39719 — 5 Aug
   screenshots + Unified V21 PDF.
3. **"py yml"** — Dec 7, 2026 22:57:03 EST, message ID 1a253cc400e98e0d — DUPLICATE
   send of python-tests.yml (487 bytes, same content ID as the 22:56:30 send).
   No new content; not re-filed.

## 1. UPB Tesla-valve braking ledger — NEW, in hand

`UPB_TV_CV_2026_1202_REV3_VERIFIED_20261202_061319.txt` (3,948 bytes).
Document UPB-TV-CV-2026-1202-REV3, timestamp 2026-12-02 06:13:19 EST, J Alley,
Pike County, OH. **License: PROPRIETARY & CONFIDENTIAL — ALL RIGHTS RESERVED.
Do not publish.** Target: forward pressure drop < 3.0 PSI, full mechanical lockout.
Constants: 1"-14 UNS thread (1.8143 mm/turn), spring 18.5 N/mm, ball seat 0.500 in,
calibration 38.43 PSI/full turn.

Matrix PB-01..PB-05 (Passenger / Medium Truck / Class 8 / Multi-Axle Trailer /
Custom): Op PSI 100/110/125/120/135; crack/drop ≤1.80/2.20/2.80/2.50/2.90;
turns 0.0468/0.0572/0.0729/0.0651/0.0755; comp 0.0850/0.1039/0.1322/0.1180/0.1369 mm;
angle 16.9/20.6/26.2/23.4/27.2°; diodicity 2.75/3.15/3.60/3.40/4.00.
**All check out exactly:** turns = crack/38.43; compression = turns × 1.8143;
angle = turns × 360.

**Flag:** the earlier vehicle-manifold code shared Dec 2 had forward drop
8.81–25.69 PSI — that conflicts with this ledger's < 3.0 PSI target. Different
revisions; do not conflate. Diodicity here is per-class (2.75–4.00), not the
earlier single 3.2x figure.

Drive ID 1y5e0rC7DjCbWdwa-wGEDOSHr5ws5XsqG.

## 2. interactive_viewer.html — DUPLICATE

207 bytes, byte-identical to the Riemann release viewer already in hand
(Drive ID 1HJpcyv1p26fQEVoiPcaV0FmYDK0GN7zS). Not re-filed.

## 3. v30_test_log.csv — NEW, in hand

565 bytes. Four coupon rows, all timestamped 2026-12-01T19:12:56Z:
Coupon_01 3150 psi (SF 3.93, margin 1.26), Coupon_02 4420 (5.52, 1.77),
Subscale_03 3380 (4.22, 1.35), Interface_04 Collar 2810 (3.51, 1.12).
**Safety factors and margins check out exactly** against 801 psi ambient
(1800 ft) and the 2500 psi spec. The 4th row (Interface_04, 2810 psi) is new
vs the Dec 1 screenshot's three rows. Values are stated test results, not
independently verified as physical tests.

Drive ID 1KatdzK5_P6AF_rkHWRvpdxs7bnB9DO7F.

## 4. valve_sweep_matrix.csv — NEW, in hand

3,251 bytes. 48-row parametric sweep: scale 0.5/0.75/0.85/1.0/1.25/1.5 ×
offset 0/0.35/0.40/0.45 × temp 20 K/300 K. Liquid diodicity = gas diodicity in
every row, set by offset alone: 1.0 / 14.475 / 18.6 / 23.275.
**Flag: the sweep's maximum liquid/gas diodicity is 23.275 — below the
AG-2WV-REV9 target of 42.5:1.** 2DEG diodicity reaches 52.7 (20 K, scale 0.5,
offset 0.45) but that is a different column. Joule heat cut depends only on
scale factor. This is a generated sweep, not measured data.

Drive ID 1tlIeX3b905I2Qo15tsRZPW8tIZls0UC6.

## 5. v30_0_8_full_stack.json — NEW, in hand

4,694 bytes. Release v30.0.8-HEX-HC-MASTER-ALL-IN-ONE, 2026-12-01T19:31:06Z.
Licenses: hardware CERN-OHL-P-2.0, software Apache-2.0, docs CC-BY-4.0.
Sphere volumes check out exactly (1.5 in → 1.7671 in³; 3.0 in → 14.1372 in³);
syntactic fill is 91% in both zones. Ambient 1110 psi @ 2500 ft and 801 psi @
1800 ft check out (0.445 psi/ft). Payloads 662.12 tons (24 ft) and 4250.66 tons
(44 ft) check out; BOM syntactic 393.53 ft³ and 1322.72 ft³ check out exactly
against the sphere counts. Verification log is identical to v30_test_log.csv.
L5 optical link: 1550 nm, 1000 km, −2.26 dBm, 10 Gbps, 33.74 dB margin.

Drive ID 1n8URShw9bG77iF0fUH-FKq2fwZsu1XHH.

## 6. stirling_lattice_storage.csv + .npz — NEW, in hand

CSV 7,459 bytes; NPZ 9,110 bytes. Same 121-row simulation, t = 0–600 s.
Net power = total generation − 900 kW exactly; total = Stirling + 0.175 ×
thermal input exactly; peak total generation 1448.9025 kW at t = 300 s.
**The CSV is NOT byte-identical to golden_engine_unified[1].csv** (same size,
same structure): last-digit rounding differs on many rows — it is a re-run of
the same generator, not a copy. The NPZ holds the same seven series at full
precision plus two scalars: total_bank_kwh 14400.0, total_modules 192.
**Flag: the NPZ's 14,400 kWh bank is a different scale from the repo spine's
29.49 kWh pack (96S×12P) — do not conflate.**

Drive IDs: NPZ 1qSr2mM3kDka9qP7cAVQlbqTgvIoYEdD9; CSV 12hH_lID9tMDsf-Vxyb9gyghJI8uG4c9C.

## 7. SHA256SUMS.txt — references a file NOT sent

101 bytes, one line: a SHA-256 value (withheld, never quote) for
`HCP_TTE_Complete_Rev9_20261202.txt`. That file was not among the attachments.

Drive ID 1Res3-Pz4JeQjHmwnZAo9sMu_RuhEYqTp.

## 8. RF_MAG_18T_SPEC.txt — NEW, in hand (Air Genie package)

1,051 bytes. Downstream spec RF-MAG-18T-35MM-REV9, parent
HCP-TTE-18T-66HE14AR10H2-35MM-REV9-20261202, mating valve AG-2WV-REV9,
timestamp 2026-12-03 08:45 AM. RF 13.56 MHz ISM inductive helical, Au/Cu/Ag
tri-metal winding, seed 14% Ar / 10% H2, buffer 66% He-4 / 10% buffer.
18.0 T axial mirror, throat 35.00 mm (962.11 mm² — checks out). Part of the
Air Genie package; **do not publish — Joseph has not finished the design.**

Drive ID 12b0VdXgaVCcYKJtFRxGbgClsAVqyZHHW.

## 9. nonlinearmapping.py — NEW, in hand (the Lorenz candidate)

9,555 bytes (9.33 KB — matches the nonlinearmap.py sighted Dec 7, 21:24).
Four sections, read in full:
1. Brinkman/Darcy 20×20 liquid-neon flow (rho 1207, mu 1.2e-4, porosity 0.45,
   permeability 1e-10, dp/dx −50 Pa/m, 10 steps × 1e-4 s). Pressure is
   PRESCRIBED as a linear field, not solved; u is stepped explicitly; **v is
   never updated (stays zero)**; no pressure solve, no continuity enforcement.
   A Brinkman-style velocity update, not a Navier-Stokes solution.
2. Triplet-gap Pauli matrix (delta_0 1.6 meV).
3. 12-node radial thermal solver (4.2 K → 293.15 K), one implicit step.
4. Discrete nonlinear Schrödinger / Gross-Pitaevskii 16-site optical lattice
   (J 1.0, g −2.5, 200 steps, seed 42), coherence + IPR before/after.
   It also writes a condensed copy of itself as compiled_multiphysics_simulation.py.
**No Lorenz system anywhere** (no sigma/rho/beta, no attractor), no zeta,
no Riemann, no Navier-Stokes solution. The "nonlinear" in the name is the
optical lattice, not Lorenz chaos. Joseph's testimony that the Lorenz mapping
is in the work remains testimony; no Lorenz file is in hand.

Drive ID 1AflVXNMCZahObitLgZ5N6KgRx7v-OwsV.

## 10. master_optical_ledger.csv — NEW, in hand (2 rows only)

260 bytes. Two rows, both timestamped 2026-11-06 18:46 EST (nanosecond Unix):
MICROSCOPE 532 nm at (24.044, 44.022, 12.0), veracity 1.0000; TELESCOPE
637 nm at (108.24, 204.44, 88.022), veracity 0.9998. A ledger stub, not a
full ledger.

Drive ID 1lH9ygaPTCukIP4P8LYi_k81YO0RPo7Km.

## 11. HCP_TTE_Final_Manifest_Rev15 — NEW, in hand (manifest only)

2,031 bytes. Sealed 2026-12-03 03:22:53 UTC, Joseph Daniel Alley, Scioto
Township, Pike County, OH. License: Proprietary Technical Disclosure /
Defensive Prior Art Record — **do not publish.** Lists 4 STLs (Air Genie core
14,016 tris; hex cassette 11,952; JxB nozzle 23,280; injector ring 9,600) and
1 CNC file (599 lines) — **those files are NOT in hand, only this manifest.**
Single engine 977.57 N (219.77 lbf) @ 1118.5 m/s, 2096.6 W DC; 5-engine cluster
4887.85 N (1098.83 lbf), 10.48 kW DC — the ×5 arithmetic checks out.
Bench 349.43 W DC target (+252.29 W surplus).
**Flags:** the nozzle STL is named "24T" against the 18 T field; the manifest's
propellant line "66:14:10" omits the 10% buffer-air; an integrity hash is
printed in the file — value withheld, never quote.

Drive ID 13IW6Bd5xb8bF3A-1Jrtw2uJDWuewAzy5.

## 12. Five August screenshots — viewed in full

- **Aug 15, 08:44** (Drive ID 1fIjdhNQAg3Mth0Y7mZmhU66NJ2Hp2X8c): SU(2) engine
  report, r/R 0.04604854. The output itself shows calc vs empirical MISMATCH:
  1/alpha 136.447 vs 137.036; mass ratio 8509.46 vs 1836.15; cos θ_W 0.953951
  vs 0.881530; Z0 377.790516 vs 376.730313. A different run from the Dec 7
  file-23 audit (r/R 0.0854, mass ratio ~1183, cos 0.9146, Z0 379.74) — both
  runs fail to derive the benchmarks. Metric tensor diag(−1, 1.066183,
  0.002120, 1). Poynting integral ≈ −2.55e-15 (≈ 0).
- **Aug 28, 16:38** (Drive ID 1Qju8eJwr9OC-NSOaDEHMOGxWK99YZm96): He-3
  aneutronic multi-physics simulator source header, first ~20 lines (imports
  sys/numpy/matplotlib, class header cut off).
- **Aug 30, 16:30 / 16:32 / 16:36** (Drive IDs 1RwRje3E746f1W6QoXOOBWABukYMT3sHz,
  1B9tw3IhT_skpT95pRDBe7j37eBsOpkGn, 1ZZE6vBFwXBcdeB8a0UKJivMSC1BaaZoO): three
  frames of the same 4-layer home telemetry sim (kinetic floor / thermoelectric
  / earth-resonance / H2 thermal loop), sim times 5–8 s and 36–37 s, including
  a load-shedding event + recovery and a kinetic-voltage-drop warning.
  Small-scale values (mV in, ~48 V boosted, ~100 uA, ~2.4–3.5 Wh saved).
- None of the five contains Riemann, Navier-Stokes, zeta, or Lorenz.

## 13. Unified V21 PDF — truncated, body NOT recoverable

`Unified Python 3 Thread & Compilation Rollup — Golden Blueprint Series
(Unified V21).pdf`, 65,536 bytes — a truncated Google Docs export (cut off
mid-stream, no xref/trailer; pdftotext and the document converter both fail).
Title page confirmed by decoding the surviving streams: Unified V21.
Five pages of content streams survive, but the body font and its character map
were lost in the truncation — the body text cannot be decoded from this file.
The full V21 text needs the .docx or .md export from the Google Doc.

Drive ID 1nDWB7N7OrO2HELdVibM4QX_Ki60xqQXP.

## Standing verdicts — unchanged

- Riemann: not established. No zeta computed anywhere in this batch.
- Navier-Stokes: not established. nonlinearmapping.py prescribes pressure and
  never updates v; it is not a PDE solution.
- Lorenz: no Lorenz system in hand. nonlinearmapping.py is the file Joseph
  pointed to; it holds a nonlinear optical lattice, not Lorenz.
- The 309+ screenshots folder is still outstanding (the 22:44 email arrived
  empty; Gmail will not carry that many attachments — Drive upload is the route).
