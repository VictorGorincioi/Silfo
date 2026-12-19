# Silfo — engineering design (rev. B)

**English** · [Português](silfo-projeto.pt.md)

This document sizes the Silfo ionic flying wing with step-by-step calculations. Every number comes from the model [`silfo/calc/silfo_design.py`](../silfo/calc/silfo_design.py) (plain Python 3, no packages); the full output is in [`silfo/calc/output.md`](../silfo/calc/output.md). Change an assumption in the `ASSUMPTIONS` block, run it again, and the whole design updates.

> **Status:** concept study. None of this has been built or flown. The most uncertain assumptions are marked ⚠️.

---

## 0. Summary: what the calculations changed

Rev. A (the original 3D page) was a quick estimate. Running the numbers properly exposed three problems, and rev. B fixes them.

| | Rev. A (estimate) | Rev. B (calculated) | Why |
|---|---|---|---|
| Thruster | thin slot along the trailing edge | **central dorsal duct 0.85 × 0.13 m** | the slot had only 0.020 m² usable inside the wing thickness; ~0.11 m² is needed |
| Mass | 3.0 kg | **4.0 kg** | mass closure shows extra battery pays off up to ~4–5 kg |
| Cruise | 7 m/s | **8.1 m/s** | keeps CL = 0.55 and a 1.35× stall margin with more weight |
| Cruise thrust | 1.9 N | **2.31 N** | duct drag and more weight |
| Battery power | ~550 W | **~940 W** | measured thrust-to-power (~2.9 N/kW), not an optimistic 4 N/kW |
| Endurance | ~30 min | **~16 min** | the high-voltage converter weighs 1.0 kg |
| Solar skin | yes | **no** | 135 W does not pay for 0.29 kg (see §5.4) |
| Control | plasma only, zero moving parts | **2 servo elevons** | plasma gives 1/4 of the roll authority needed (§10) |

**Honest conclusion:** Silfo rev. B closes, meaning it flies on paper, but for ~16 minutes and ~7.7 km. The same wing with a propeller would fly ~6 hours. Ionic wind offers silence and propulsion with no moving parts, not efficiency.

---

## 1. Constants and main assumptions

| Quantity | Value | Note |
|---|---|---|
| Air density ρ | 1.225 kg/m³ | ISA, sea level, 15 °C |
| Kinematic viscosity ν | 1.48 × 10⁻⁵ m²/s | |
| Positive ion mobility μ | 2.0 × 10⁻⁴ m²/(V·s) | value used by MIT |
| Total mass | 4.0 kg | result of the mass closure (§5.2) |
| Cruise CL | 0.55 | 1.35× stall speed margin |
| Max CL | 1.0 | ⚠️ reflexed airfoil, swept wing, Re ≈ 2.7 × 10⁵ |
| Oswald efficiency e | 0.75 | ⚠️ sweep + washout + flying-wing loading |
| HV converter efficiency | 85 % | |
| HV converter specific power | 1.2 kW/kg | ⚠️ the assumption that moves the result most (§5.3) |
| Cells | 21700 Li-ion, 250 Wh/kg, 70 g, 18 Wh | |

---

## 2. Geometry

The chord is `c(s) = 0.22 + 0.40·(1 − |s|/2) + 0.28·exp(−(|s|/0.18)²)` m, for s from −2 to 2 m. The last term is the blended centre body.

| Quantity | Value | Calculation |
|---|---|---|
| Span b | 4.00 m | |
| Area S | 1.769 m² | ∫c(s) ds = 1.680 (trapezoid) + 0.28·0.18·√π = 0.089 (centre body) |
| Aspect ratio AR | 9.04 | b²/S |
| Effective AR with winglets | 10.33 | AR·(1 + 1.9·h/b), h = 0.30 m |
| Mean aerodynamic chord (MAC) | 0.499 m | ∫c² ds / S |
| MAC position | y = 0.804 m | |
| Leading-edge sweep | 27.9° | atan(0.53) |
| Mean thickness ratio | 11.2 % | |
| Neutral point | 0.691 m aft of the nose | ¼ MAC |
| Centre of gravity | 0.651 m aft of the nose | 8 % MAC static margin |

---

## 3. Aerodynamics

### 3.1 Reynolds number
`Re = V·MAC/ν = 8.11 × 0.499 / 1.48×10⁻⁵ = 273,800`. This is the low-Reynolds regime, with laminar separation bubbles, so profile drag is higher than on large aircraft.

### 3.2 Parasite drag (CD0), component by component

| Component | Calculation | CD0 |
|---|---|---|
| Wing | Cf · FF · (Swet/S) · bubble = 0.0050 × 1.240 × 2.04 × 1.15 | 0.0145 |
| Winglets | 0.006 × 1.15 × 2 × 0.096 m² / S | 0.0007 |
| Reflexed airfoil penalty | | 0.0015 |
| Inlet lips, gaps | | 0.0010 |
| Duct fairing | 0.020 × 0.1105 m² | 0.0022 |
| **Total** | | **0.0200** |

The form factor comes from `FF = 1 + (0.6/0.3)·t/c + 100·(t/c)⁴` with t/c = 0.112.

### 3.3 Induced drag
`k = 1/(π·e·AR_eff) = 1/(π × 0.75 × 10.33) = 0.0411`, so `CD = 0.0200 + 0.0411·CL²`.

### 3.4 Drag polar at 4.0 kg

| V (m/s) | CL | CD | L/D | Drag (N) |
|---|---|---|---|---|
| 6.0 | 1.006 | 0.0616 | 16.3 | 2.40 |
| 7.0 | 0.739 | 0.0424 | 17.4 | 2.25 |
| **8.1 (cruise)** | **0.550** | **0.0324** | **17.0** | **2.31** |
| 9.0 | 0.447 | 0.0282 | 15.8 | 2.48 |
| 10.0 | 0.362 | 0.0254 | 14.3 | 2.75 |

### 3.5 Characteristic speeds

| | Value | Calculation |
|---|---|---|
| Stall | 6.02 m/s | √(2W / (ρ·S·CLmax)) |
| Max L/D | 17.4 at 7.2 m/s | 1/(2√(CD0·k)) |
| Minimum power | 5.5 m/s | CL = √(3·CD0/k) |
| Minimum gliding sink | 0.36 m/s | D·V/W at minimum-power speed |
| **Chosen cruise** | **8.1 m/s** | CL = 0.55, i.e. 1.35 × stall speed |

**Why not fly at max-L/D speed?** In an ionic thruster, thrust per watt barely depends on flight speed: the ions drift at ~240 m/s in the electric field (μ·E = 2×10⁻⁴ × 1.2 MV/m), far faster than the air. So power is proportional to **thrust**, not thrust × speed as with a propeller, and the optimum would be to fly at max L/D (7.2 m/s). The chosen 8.1 m/s costs only 2 % more thrust and gives margin against gusts and stall.

---

## 4. Ionic thruster

### 4.1 Physics
1. **Corona onset (Peek's law)**, for a wire of radius r = 25 µm (0.05 mm wire):
   `E_on = 3.1×10⁶·(1 + 0.0308/√r) = 22.2 MV/m` at the wire surface, and
   `V₀ = E_on·r·ln(2d/r) = 22.2×10⁶ × 25×10⁻⁶ × ln(960) = 3.81 kV`.
2. **Current (Townsend relation)** per metre of wire: `I/L = C·V·(V − V₀)`, with
   `C = k_shield · 8π·ε₀·μ / (2·d²·ln(d/r)) = 4.0 × 10⁻¹² A/(V²·m)`.
3. **Thrust** per metre of wire: `T/L = (I/L)·d/μ · η_T`, with η_T = 0.70 for collector drag and duct losses.
4. **Thrust-to-power:** `T/P = η_T·d/(μ·V)`. It does not depend on current, only on gap and voltage.

⚠️ **Calibration.** The pure theoretical model gives ~8 N/m² per stage. The best measured result is ~26 N/m² with 10 stages, i.e. ~2.6 N/m² per stage (MIT, 2024). The shielding factor k_shield = 0.16 was chosen so the model matches that measurement. Without calibration the design would be 3× optimistic.

### 4.2 Stage geometry

| | Value |
|---|---|
| Emitter–collector gap d | 12 mm |
| Stage pitch | 21 mm (1.75·d) |
| Stages | 10, 210 mm long in total |
| Wire spacing | 12 mm, ~11 wires per stage across 13 cm of height |
| Wire per stage | 9.2 m (92 m in total) |
| Sparkover voltage (estimate) | ~34 kV |

### 4.3 Thruster curve (0.1105 m² duct)

| kV | Thrust (N) | Power (W) | Current (mA) | N/kW | N/m² |
|---|---|---|---|---|---|
| 9 | 0.72 | 155 | 17 | 4.67 | 6.5 |
| 12 | 1.52 | 435 | 36 | 3.50 | 13.8 |
| **14.3 (cruise)** | **2.31** | **786** | **55** | **2.94** | **20.9** |
| 16.2 (climb) | 3.12 | 1,207 | 75 | 2.59 | 28.3 |
| 18 | 3.96 | 1,695 | 94 | 2.33 | 35.8 |

### 4.4 The jet, and where the energy goes
- Pressure rise across the duct: `Δp = T/A = 2.31/0.1105 = 20.9 Pa`. Flight dynamic pressure is 40.3 Pa.
- Jet velocity: `v_j = √(V² + 2Δp/ρ) = √(65.8 + 34.2) = 10.0 m/s`, only 1.9 m/s above flight speed.
- **Propulsive (Froude) efficiency:** `2/(1 + v_j/V) = 0.90`. That is excellent, better than a propeller.
- **Overall efficiency:** `T·V/P = 2.31 × 8.11 / 786 = 2.4 %`. It matches the ~2.6 % of MIT's 2018 aircraft.
- **Where do the other ~97 % go?** Into ion drift. Each ion is slowed by the air millions of times, and almost all the electrical energy becomes heat in the air rather than useful motion. This is a physical limit, not an engineering one.

### 4.5 Boundary-layer ingestion (BLI): small gain
The inlet sits ~0.32 m behind the root leading edge. There `Re_x = 172,700` and the boundary layer is ~10 mm thick (turbulent) or ~4 mm (laminar). The duct is 130 mm tall, so only ~8 % of the incoming air is slow boundary-layer air. **At this scale the gain is small**, and the duct is justified mainly because it protects the electrodes and fits in the wing.

---

## 5. Trade studies

### 5.1 Duct area (at 4.0 kg)
More area lowers the voltage, which raises thrust per watt and lightens the converter, but adds drag and weight.

| Area (m²) | CD0 | L/D | kV | N/kW | Battery power (W) | Converter (kg) | Battery (kg) | Endurance (min) |
|---|---|---|---|---|---|---|---|---|
| 0.045 | 0.0187 | 17.7 | 20.8 | 2.02 | 1,303 | 1.41 | 1.06 | 9.3 |
| 0.075 | 0.0193 | 17.3 | 16.7 | 2.52 | 1,070 | 1.16 | 1.25 | 13.3 |
| **0.110** | **0.0200** | **17.0** | **14.3** | **2.94** | **938** | **1.01** | **1.31** | **15.9** |
| 0.130 | 0.0204 | 16.8 | 13.4 | 3.13 | 891 | 0.95 | 1.31 | 16.8 |

The curve flattens beyond ~0.11 m². Above that, the duct no longer fits in the centre body without a large hump, so **0.85 × 0.13 m is chosen**.

### 5.2 Mass closure
More mass allows more battery, but it also needs more thrust, which needs a heavier converter.

| Mass (kg) | Cruise (m/s) | Drag (N) | Battery power (W) | Converter (kg) | Battery (kg) | Endurance (min) |
|---|---|---|---|---|---|---|
| 2.5 | 6.4 | 1.45 | 488 | 0.52 | 0.30 | 7.0 |
| 3.0 | 7.0 | 1.74 | 627 | 0.67 | 0.65 | 11.7 |
| 3.5 | 7.6 | 2.02 | 777 | 0.83 | 0.98 | 14.4 |
| **4.0** | **8.1** | **2.31** | **937** | **1.01** | **1.31** | **15.9** |
| 5.0 | 9.1 | 2.89 | 1,284 | 1.39 | 1.93 | 17.1 |
| 6.0 | 9.9 | 3.47 | 1,664 | 1.80 | 2.51 | 17.2 |

Going from 4 to 6 kg gains only 1.3 minutes, at the cost of more speed, more structural load and more impact energy. **4.0 kg is chosen.**

### 5.3 The high-voltage converter rules everything

| Specific power (kW/kg) | Converter (kg) | Battery (kg) | Endurance (min) |
|---|---|---|---|
| 0.8 | 1.51 | 0.81 | 9.8 |
| **1.2** | **1.01** | **1.31** | **15.9** |
| 2.0 | 0.60 | 1.71 | 20.8 |
| 3.0 | 0.40 | 1.91 | 23.2 |

Doubling the converter's specific power is worth more than any aerodynamic improvement. **If there is one area to invest in, it is this one.**

### 5.4 Solar skin
With 1.15 m² of 22 % cells, 800 W/m², 30 % losses from curvature and angle, and 95 % MPPT, the skin gives 135 W and weighs 0.29 kg.

| Configuration | Endurance |
|---|---|
| No solar skin | **15.9 min** |
| Solar skin, no sun | 12.4 min |
| Solar skin, full sun | 14.5 min |

135 W against ~940 W of consumption does not pay for 0.29 kg. **The solar skin is dropped.** It would only pay off on flights lasting hours, which this aircraft cannot do.

---

## 6. Design point (rev. B)

| | Value |
|---|---|
| Mass | 4.0 kg (W = 39.2 N), wing loading 22.2 N/m² |
| Cruise / stall speed | 8.1 / 6.0 m/s |
| Cruise L/D | 17.0 |
| Cruise thrust | 2.31 N at 14.3 kV, 55 mA |
| Discharge power | 786 W |
| Battery power | 937 W (786/0.85 + 12 W avionics) |
| Max thrust | 3.12 N at 16.2 kV (1.35 × drag), 1.21 kW |
| Max climb rate | 0.17 m/s |
| Endurance | 15.9 min (battery to 85 %) |
| Range | 7.7 km |
| Unpowered glide | 1:17, minimum sink 0.36 m/s (from 100 m: ~4.6 min aloft) |

---

## 7. Mass budget

| Component | kg | Calculation |
|---|---|---|
| Skin and foam core | 0.588 | 0.30 kg/m² × 1.769 m² + winglets |
| Carbon spar | 0.287 | Ø16 × 1 mm tube, 3.8 m, 1,600 kg/m³ |
| High-voltage converter | 1.006 | 1.207 kW / 1.2 kW/kg |
| Electrodes (10 stages) | 0.239 | 92 m × (0.1 g/m wire + 2.5 g/m collector) |
| Duct walls | 0.282 | 0.4 kg/m² |
| Avionics | 0.150 | flight controller, radio, telemetry |
| Elevon servos | 0.040 | 2 × 20 g |
| Wiring | 0.100 | |
| **Battery** | **1.308** | what is left up to 4.0 kg |
| **Total** | **4.000** | |

### 7.1 Battery
16 × 21700 cells in **8S2P**:
- 29.6 V nominal, 10 Ah, 288 Wh;
- 245 Wh usable (85 %), giving **15.7 min**;
- current 937 W / 29.6 V = 31.7 A, i.e. 15.8 A per cell, within the limit of high-drain cells.

---

## 8. Structure

| | Value | Calculation |
|---|---|---|
| Root bending moment (1 g) | 16.7 N·m | W·b/(3π), elliptic loading |
| Design moment | 74.9 N·m | × load factor 3 × safety 1.5 |
| Stress in Ø16 × 1 mm tube | 450 MPa | M/Z, Z = 1.66 × 10⁻⁷ m³ |
| Carbon allowable stress | 600 MPa | margin 1.33 |
| Tip deflection at 1 g | 123 mm | w·L⁴/(8EI), E = 120 GPa |

---

## 9. Stability and trim
- **Static margin 8 %** of MAC: the centre of gravity sits 0.651 m from the nose and the neutral point 0.691 m. The battery, the heaviest part, is the ballast moved to tune this position.
- **Thrust line:** the duct sits ~8 cm above the centre of gravity. That gives a nose-down moment of `2.31 × 0.08 = 0.185 N·m`, i.e. `ΔCm = 0.185/(q·S·MAC) = 0.0052`. It is trimmed with ~0.5° of elevon.
- The reflexed airfoil and 3° of tip washout provide longitudinal stability without a tail.

---

## 10. Control: why plasma alone is not enough
Plasma (DBD) actuators on the outer panels, from |s| = 0.8 to 1.9 m (0.385 m² per side, 1.29 m arm):
- realistic ΔCL in attached flow: ~0.05 ⚠️
- rolling moment: `2·q·ΔCL·S_ctrl·y = 2 × 40.3 × 0.05 × 0.385 × 1.29 = 2.0 N·m`
- coefficient: `ΔCl = 2.0/(q·S·b) = 0.0070`
- roll rate: `pb/2V = −ΔCl/Clp = 0.0156`, i.e. **3.6 °/s**

A controllable light aircraft needs `pb/2V ≥ 0.07`, which would take ΔCL ≈ 0.22, **4.5 times** what plasma delivers.

**Rev. B solution:** elevons at 20 % chord with effectiveness τ ≈ 0.45. At 10° of deflection they give `ΔCL ≈ 5.5 × 0.45 × 0.175 = 0.43` and `pb/2V ≈ 0.13`, more than enough. The plasma actuators stay as an experiment, not as the primary control. Propulsion still has no moving parts; control now has two.

---

## 11. Comparisons

| | Silfo rev. B (ionic) | Same wing with a propeller | MIT 2018 |
|---|---|---|---|
| Battery power in cruise | 937 W | 41 W (75 % propeller, 85 % motor) | — |
| Endurance on the same energy | 15.9 min | ~6 h | ~12 s of demonstrated flight |
| Overall efficiency | 2.4 % | ~64 % | ~2.6 % |
| Noise | almost none | propeller buzz | almost none |

---

## 12. Sensitivity

Endurance (min) on rev. B energy, as a function of thruster thrust-to-power and L/D:

| N/kW \ L/D | 14 | 16 | 18 | 20 |
|---|---|---|---|---|
| 2.0 | 9.0 | 10.2 | 11.5 | 12.8 |
| 2.7 | 12.1 | 13.8 | 15.5 | 17.2 |
| 4.0 | 17.8 | 20.3 | 22.8 | 25.3 |
| 6.0 | 26.5 | 30.2 | 33.9 | 37.5 |

Reaching 30 minutes takes **~6 N/kW**, twice the best measured, or a ~3 kW/kg converter with ~4 N/kW.

---

## 13. What to test first on the bench
The [bench](../bancada-ionica/) can directly measure the three assumptions that matter most:
1. **Thrust per area per stage** (2.6 N/m² assumed): measure with 1, 2 and 3 stages.
2. **Thrust-to-power at 12–16 kV** (~2.9 N/kW assumed).
3. **Factor η_T** (real vs. ideal `I·d/μ` thrust): compare measured thrust with measured current.

Each real measurement replaces a ⚠️ assumption in the model.

## Sources
- Xu et al., *Flight of an aeroplane with solid-state propulsion*, Nature, 2018.
- Gomez-Vega & Barrett, multistaged ducted EAD thrusters, AIAA Journal, 2024 (26 N/m²).
- Nelson & Drew, ducted EAD thrusters, IEEE RA-L, 2024 (~18 N/m², ~2 mN/W).
- Peek, *Dielectric Phenomena in High-Voltage Engineering*, 1929 (corona onset law).
- Raymer, *Aircraft Design: A Conceptual Approach* (drag build-up and sizing method).
