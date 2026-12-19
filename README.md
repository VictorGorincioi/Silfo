# Silfo

**English** · [Português](README.pt.md)

Open research into **electroaerodynamic (EAD) propulsion**, also called *ionic wind*: air pushed by electricity, with no propellers and no moving parts.

The project has two parts:

| Folder | What it is | Status |
|---|---|---|
| [`silfo/`](silfo/) | **Silfo**, a 4 m flying wing driven by ionic wind: interactive 3D page and sizing model (`silfo/calc/`) | Concept, rev. B |
| [`docs/`](docs/) | Engineering design document, in [English](docs/silfo-design.md) and [Portuguese](docs/silfo-projeto.pt.md) | Calculated |
| [`bancada-ionica/`](bancada-ionica/) | **Bench thruster**: a 3-stage ducted ionic thruster on a load cell, measured by a Raspberry Pi Pico W | Being built |

The two HTML pages are written in Portuguese. To view one, download the repository and open its `index.html` in a browser; the Silfo page needs an internet connection for its 3D library.

> ⚠️ **High voltage (10–30 kV).** Read the [safety rules](#safety) before building anything.

---

## Silfo, the concept (rev. B)

A tailless flying wing with a **central dorsal duct** holding a 10-stage ionic thruster: air enters on top of the centre body and leaves through the trailing edge. Sized with full calculations in the **[engineering design document](docs/silfo-design.md)**, produced by a runnable model, [`silfo/calc/silfo_design.py`](silfo/calc/silfo_design.py).

| | |
|---|---|
| Span / wing area / aspect ratio | 4.0 m / 1.77 m² / 9.0 |
| Mass | 4.0 kg (wing loading 22 N/m²) |
| Cruise / stall speed | 8.1 / 6.0 m/s |
| Cruise L/D | 17.0 |
| Thruster | duct 0.85 × 0.13 m, 10 stages, 92 m of 0.05 mm wire |
| Cruise thrust | 2.31 N at 14.3 kV, 55 mA |
| Battery power | 937 W (8S2P, 21700 cells, 245 Wh usable) |
| Endurance / range | ~16 min / ~7.7 km |
| Overall efficiency | 2.4 % (a propeller version would draw 41 W and fly ~6 h) |

**What the calculations changed from the first estimate (rev. A):**
- The thin trailing-edge slot did not fit: only 0.020 m² was available inside the wing thickness, against ~0.11 m² needed. It became a central duct.
- Mass closure moved the optimum from 3 kg to 4 kg.
- The solar skin was dropped: 135 W does not pay for 0.29 kg.
- Plasma-only roll control gives 1/4.5 of the required roll rate, so rev. B uses 2 servo elevons. Propulsion still has no moving parts.
- Endurance fell from ~30 to ~16 min, because the high-voltage converter weighs 1.0 kg.

**The levers that matter most:**
- **Converter specific power:** 1.2 → 3 kW/kg takes endurance from 16 to 23 min.
- **Thrust-to-power:** 30 minutes needs ~6 N/kW, twice the best measured. The physics limit is `T/P = η·d/(μ·V)`: air does not ionise below a few kV, which caps efficiency far below a propeller's.

---

## Bench thruster

A duct of 3 mm acrylic, 20 × 9 cm in cross-section and 28 cm long, with 3 stages. In each stage:
- **3 emitters:** 0.1 mm nickel-chrome (Ni80) wire at +25 kV.
- **3 collectors:** 10 mm aluminium tubes, 3 cm behind the emitters, grounded.

```
 air →  |  •    ●       •    ●       •    ●  |  → faster air
        |  •    ●       •    ●       •    ●  |
        |  •    ●       •    ●       •    ●  |
           3cm   5cm
        |<---------------- 28 cm ----------->|
   • emitter (NiCr 0.1 mm)   ● collector (Al tube Ø10 mm)
```

**Drilling:** both side walls are drilled together so the holes line up.
- **Emitter holes:** Ø1 mm, at 3, 12 and 21 cm from the inlet.
- **Tube holes:** Ø10 mm, at 6.5, 15.5 and 24.5 cm from the inlet.
- **Heights:** every row of holes is at 1.5, 4.5 and 7.5 cm.
- **Sides:** the emitter wires come out on the high-voltage side; the tubes come out on the ground side.

### Bill of materials (~105 €)

| Item | Qty | Purpose | ≈ € |
|---|---|---|---|
| Acrylic sheet 3 mm, 50 × 50 cm | 1 | duct walls and covers | 12 |
| Aluminium tube Ø10 mm, 1 m | 2 | 9 collectors of 21 cm | 10 |
| Nickel-chrome Ni80 wire 0.1 mm | 1 spool | emitters | 4 |
| High-voltage DC module 30 kV, 12 V in, ≤1 mA | 1 | emitter supply | 20 |
| 12 V 2 A power supply | 1 | powers the module | 8 |
| Adjustable buck converter with voltmeter (LM2596) | 1 | sets the high voltage | 4 |
| Silicone high-voltage cable ≥30 kV, 2 m | 1 | wiring | 6 |
| HV resistor 100 MΩ / 10 kV | 3 | voltage divider | 6 |
| HV resistor 1 MΩ / 10 kV | 3 | limits spark current | 4 |
| Resistors 30 kΩ 1%, 1 kΩ 1%, 2 × 10 kΩ | 4 | measurement | 1 |
| BAT54S diode | 2 | Pico input clamp | 1 |
| Gas discharge tube 90 V | 2 | arc protection | 2 |
| 1 kg load cell + HX711 | 1 | thrust | 5 |
| Metal hose clamps 8–12 mm | 9 | ground the tubes | 3 |
| Copper wire 1.5 mm², 1 m | 1 | bus bars | 2 |
| Nylon M3 screws and nuts | 20 | insulating fixings | 3 |
| 5-minute epoxy and hot glue | 1 | assembly | 5 |
| MDF 20 × 30 cm | 2 | scale base and platform | 4 |
| Wooden handle, wire and crocodile clip | 1 | discharge stick | 4 |
| Raspberry Pi Pico W, USB power bank | 1 + 1 | measurement, isolation | — |

Prices are rough estimates. Avoid modules advertised as "400 kV": the figure is fake and their current is unknown.

### Wiring

```
12 V supply → buck converter → HV module (+) → 3 × 1 MΩ → emitters
                                                     │
                     divider 3 × 100 MΩ : 30 kΩ → GP26 (voltage)
collectors → shunt 1 kΩ → common ground (HV −)
                 └→ GP27 (current)
HX711: VCC 3V3, GND, DT → GP16, SCK → GP17
```

**What the signals mean:**
- **GP26 (voltage):** 30 kV at the emitters gives 3.0 V on the pin.
- **GP27 (current):** 1 mA through the shunt gives 1 V on the pin. The divider current does not pass through the shunt, so you only measure the thruster's own current.

**Protection for the Pico:**
- Every pin input goes through 10 kΩ and a BAT54S clamp to 3V3 and GND.
- A 90 V gas discharge tube sits across the 30 kΩ resistor and another across the shunt, so an arc goes to ground instead of into the Pico.

The thruster stands outlet-up on the load cell platform. The air goes up and the thrust pushes down, so the scale reads heavier. The high-voltage parts stay off the scale; only two loose cables reach the thruster.

### Firmware

[`bancada-ionica/firmware/main.py`](bancada-ionica/firmware/main.py) is MicroPython for the Pico W.

1. Flash MicroPython onto the Pico W: hold BOOTSEL, plug in USB and drop the official `.uf2` onto the drive that appears.
2. In Thonny, change the WiFi password and save the file to the Pico as `main.py`.
3. Unplug from the computer and power the Pico from the power bank.
4. Join the WiFi network `bancada-ion` and open `http://192.168.4.1`. The page shows kV, mA, mN, W, mN/W and N/m², and can record a CSV log.
5. Calibrate: press *Tara* with nothing on the scale. Put 10 × 2 € coins (85 g) on it, type 85 and press *Calibrar*. The calibration is saved on the Pico.

The firmware passes a syntax check but **has not yet been tested on real hardware**.

### Test protocol

1. Connect stage 1 only.
2. Set the buck converter to minimum, switch on, and raise it slowly until current appears (corona onset, about 10–12 kV).
3. Check polarity in the dark. A smooth violet glow along the wire means positive, which is correct. Separate glowing dots mean negative: swap the module's leads.
4. Raise the voltage in steps of about 2 kV and log 10 s at each step.
5. At the first crackle or spark, go back down 2 kV. That is your maximum.
6. Repeat with 2 stages, then with 3.
7. Record the zero before and after each series. If the zero moves, that series does not count.

**What to expect.** Thrust is roughly `T ≈ I·d/μ`, about 0.15 N per mA with d = 3 cm. A 1 mA supply therefore gives at most about 15 g on the scale, and realistically 3–10 g. With a current-limited supply, adding stages does not raise the maximum thrust, because the stages share the same current. It lets you reach the same thrust at a lower voltage.

### Safety

- Use a high-voltage supply limited to **1 mA or less**. Never add capacitors.
- **Never work alone.** Someone else must know where the switch is.
- Unplug, wait 30 s, and touch the emitters, bus bars and collectors with the discharge stick **before touching anything**.
- Keep one hand in your pocket while the circuit is live.
- Keep 30 cm clear around the thruster: no metal, paper or loose cables.
- Run the Pico on a power bank and talk to it over WiFi. **Never connect it to a computer by USB while the high voltage is on.**
- Keep sessions short and the window open: the discharge makes ozone.
- Nobody with a pacemaker or other electronic implant near the bench.

---

## Sources

- Xu et al., *Flight of an aeroplane with solid-state propulsion*, Nature, 2018: https://www.nature.com/articles/s41586-018-0707-9
- MIT AeroAstro, multistaged ducted EAD thrusters, 2024: https://aeroastro.mit.edu/?p=16933
- Nelson & Drew, high aspect ratio ducted EAD thrusters, IEEE RA-L, 2024: https://drl.ece.utah.edu/wp-content/uploads/sites/155/2023/08/RALHighARDucted.pdf
- NASA NTRS, MSD-powered uncrewed aircraft, 2025: https://ntrs.nasa.gov/citations/20250001538
- *Modeling of the flight performance of a plasma-propelled drone*, Drones, 2024: https://dx.doi.org/10.3390/drones8030114
