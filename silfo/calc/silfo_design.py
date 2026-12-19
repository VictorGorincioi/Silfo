"""
Silfo — modelo de projeto / design model (rev. B)

PT: Corre com Python 3 sem bibliotecas extra:  python silfo_design.py
EN: Runs on plain Python 3, no extra packages: python silfo_design.py

Todas as hipóteses estão no bloco ASSUMPTIONS. Muda-as e volta a correr.
All assumptions live in the ASSUMPTIONS block. Change them and run again.
"""
import math

# ---------------------------------------------------------------- constants
RHO = 1.225          # kg/m³, ISA sea level 15 °C
NU = 1.48e-5         # m²/s, kinematic viscosity
G = 9.81             # m/s²
EPS0 = 8.854e-12     # F/m
MU_ION = 2.0e-4      # m²/(V·s), positive ion mobility in air

# ---------------------------------------------------------------- assumptions
A = dict(
    span=4.0,                 # m
    mass=4.0,                 # kg, from the mass-closure sweep below
    cl_cruise=0.55,           # cruise CL: ~1.35 × stall speed margin
    cl_max=1.0,               # reflexed airfoil, swept wing, Re ~2e5
    oswald_e=0.75,            # sweep + washout + flying-wing loading
    winglet_h=0.30,           # m
    cf_mixed=0.0050,          # skin friction, ~40 % laminar at Re 2e5
    bubble_penalty=1.15,      # laminar separation bubble at low Re
    reflex_trim_cd=0.0015,    # extra profile drag of the reflexed airfoil
    slot_lips_cd=0.0010,      # inlet lips, gaps, leakage
    # thruster
    wire_r=25e-6,             # m, emitter radius (0.05 mm wire)
    peek_delta=1.0,           # relative air density
    gap_d=0.012,              # m, emitter–collector gap
    pitch_factor=1.75,        # stage pitch = factor × gap
    wire_spacing_factor=1.0,  # emitter spacing across the slot = factor × gap
    shield_k=0.16,            # calibrated: 10 stages give ~26 N/m² near 2.7 N/kW (MIT 2024)
    thrust_eff=0.70,          # collector drag + duct losses (net/ideal)
    n_stages=10,
    duct_h=0.13,              # m, central dorsal duct height
    duct_w=0.85,              # m, central dorsal duct width (area from trade)
    nacelle_cd_per_m2=0.020,  # ΔCD0 per m² of duct frontal area (fairing + lips)
    climb_thrust=1.35,        # max thrust / cruise drag
    # power chain
    conv_eff=0.85,            # HV converter efficiency
    conv_kw_per_kg=1.2,       # HV converter specific power
    avionics_w=12.0,          # flight controller, radio, DBD drivers
    cell_wh_per_kg=250.0,     # 21700 Li-ion cell level
    pack_overhead=1.12,       # wiring, BMS, case
    dod=0.85,                 # usable depth of discharge
    use_solar=False,          # rev. B drops the solar skin (see trade)
    solar_eff=0.22, solar_area_frac=0.65, solar_kg_m2=0.25,
    sun_w_m2=800.0, solar_geom_loss=0.70, mppt_eff=0.95,
    # structure
    skin_kg_m2=0.30,          # foam core + glass skin, both surfaces
    spar_od=0.016, spar_wall=0.001, carbon_rho=1600.0,
    carbon_E=120e9, carbon_sigma=600e6,
    load_factor=3.0, safety=1.5,
    # control
    dbd_dcl=0.05,             # section ΔCL from DBD actuators at 7 m/s
    clp=-0.45,                # roll damping derivative
)

# ---------------------------------------------------------------- geometry
def chord(s):
    a = abs(s)
    return 0.22 + 0.40 * (1 - a / 2) + 0.28 * math.exp(-(a / 0.18) ** 2)

def tc(s):  # thickness ratio
    a = abs(s)
    return 0.10 + 0.07 * math.exp(-(a / 0.22) ** 2)

def le_x(s):
    a = abs(s)
    return 0.53 * a - 0.15 * math.exp(-(a / 0.2) ** 2)

def naca_half(x, t):  # half thickness / chord, closed trailing edge
    return 5 * t * (0.2969 * math.sqrt(x) - 0.1260 * x - 0.3516 * x**2
                    + 0.2843 * x**3 - 0.1036 * x**4)

def integrate(f, a, b, n=4000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h

b = A['span']; hb = b / 2
S = integrate(chord, -hb, hb)
AR = b * b / S
MAC = integrate(lambda s: chord(s) ** 2, -hb, hb) / S
y_mac = integrate(lambda s: chord(s) * s, 0, hb) / integrate(chord, 0, hb)
x_ac = le_x(y_mac) + 0.25 * chord(y_mac)          # ≈ neutral point
sweep_le = math.degrees(math.atan(0.53))

# ---------------------------------------------------------------- aerodynamics
W = A['mass'] * G
A['v_cruise'] = math.sqrt(2 * W / (RHO * S * A['cl_cruise']))
Re = A['v_cruise'] * MAC / NU
t_mean = integrate(lambda s: tc(s) * chord(s), -hb, hb) / S
ff = 1 + 0.6 / 0.3 * t_mean + 100 * t_mean ** 4
swet_wing = 2.04 * S
cd0_wing = A['cf_mixed'] * ff * swet_wing / S * A['bubble_penalty']
wl_area = 2 * A['winglet_h'] * (0.21 + 0.11) / 2
cd0_wl = 0.006 * 1.15 * 2 * wl_area / S
A_duct = A['duct_h'] * A['duct_w']
cd0_nac = A['nacelle_cd_per_m2'] * A_duct / S * S  # scaled below per area
cd0_nac = A['nacelle_cd_per_m2'] * A_duct
CD0 = cd0_wing + cd0_wl + A['reflex_trim_cd'] + A['slot_lips_cd'] + cd0_nac
AR_eff = AR * (1 + 1.9 * A['winglet_h'] / b)
k = 1 / (math.pi * A['oswald_e'] * AR_eff)

def cl_at(v): return 2 * W / (RHO * v * v * S)
def cd_at(v): return CD0 + k * cl_at(v) ** 2
def drag(v): return 0.5 * RHO * v * v * S * cd_at(v)

cl_ld = math.sqrt(CD0 / k)
v_ld = math.sqrt(2 * W / (RHO * S * cl_ld))
ld_max = 1 / (2 * math.sqrt(CD0 * k))
v_stall = math.sqrt(2 * W / (RHO * S * A['cl_max']))
cl_mp = math.sqrt(3 * CD0 / k)
v_mp = math.sqrt(2 * W / (RHO * S * cl_mp))
sink_min = drag(v_mp) * v_mp / W
vc = A['v_cruise']; Dc = drag(vc); LDc = W / Dc

# ---------------------------------------------------------------- thruster
r = A['wire_r']; d = A['gap_d']; dl = A['peek_delta']
E_on = 3.1e6 * dl * (1 + 0.0308 / math.sqrt(dl * r))        # Peek, V/m
V0 = E_on * r * math.log(2 * d / r)                           # onset voltage
C = A['shield_k'] * (8 * math.pi * EPS0 * MU_ION) / (2 * d * d * math.log(d / r))
pitch = A['pitch_factor'] * d
sw = A['wire_spacing_factor'] * d
L_stack = A['n_stages'] * pitch
V_spark = 2.6e6 * d + 3e3      # rough positive wire–collector sparkover, V

def stage(V):
    """per stage, per m² of duct: current A/m², net thrust N/m², power W/m²"""
    if V <= V0: return 0.0, 0.0, 0.0
    i_l = C * V * (V - V0)                    # A per m of wire
    t_l = i_l * d / MU_ION * A['thrust_eff']  # N per m of wire, net
    return i_l / sw, t_l / sw, V * i_l / sw

def thruster(V, area):
    j, t, p = stage(V)
    n = A['n_stages']
    return t * n * area, p * n * area, j * n * area   # N, W, A

def v_for(T, area):
    lo, hi = V0, V_spark
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if thruster(m, area)[0] < T else (lo, m)
    return (lo + hi) / 2

# ---------------------------------------------------------------- power, mass, performance
def design(area, solar=A['use_solar'], mass=None):
    mass = mass or A['mass']; Wm = mass * G
    vc = math.sqrt(2 * Wm / (RHO * S * A['cl_cruise']))
    cd0 = CD0 - cd0_nac + A['nacelle_cd_per_m2'] * area
    cl = 2 * Wm / (RHO * vc * vc * S); D = 0.5 * RHO * vc * vc * S * (cd0 + k * cl * cl)
    Vc = v_for(D, area); T, P, I = thruster(Vc, area)
    Vm = v_for(A['climb_thrust'] * D, area); Tm, Pm, Im = thruster(Vm, area)
    pb = P / A['conv_eff'] + A['avionics_w']
    conv = Pm / 1000 / A['conv_kw_per_kg']
    stack = A['n_stages'] * (area / sw) * (0.0001 + 0.0025)   # wire + foil-on-foam collector, kg/m
    duct = 2 * (A['duct_w'] + area / A['duct_w']) * (L_stack + 0.15) * 0.4  # duct walls, 0.4 kg/m²
    sol_a = A['solar_area_frac'] * S if solar else 0.0
    sol_w = sol_a * A['sun_w_m2'] * A['solar_eff'] * A['solar_geom_loss'] * A['mppt_eff']
    m = dict(skin=A['skin_kg_m2'] * S + 2 * wl_area * 0.3, spar=spar_mass, converter=conv,
             stack=stack, duct=duct, solar=sol_a * A['solar_kg_m2'], avionics=0.15,
             elevon_servos=0.04, wiring=0.10)
    bat = mass - sum(m.values())
    e = max(bat, 0) / A['pack_overhead'] * A['cell_wh_per_kg'] * A['dod']
    return dict(mass_total=mass, area=area, cd0=cd0, D=D, LD=Wm / D, V=Vc, T=T, P=P, I=I, TP=T / P * 1000,
                dens=T / area, Vm=Vm, Tm=Tm, Pm=Pm, pb=pb, sol_w=sol_w, mass=m, bat=bat,
                E=e, end=e / pb * 60, end_sun=e / max(pb - sol_w, 1) * 60,
                climb=(Tm - D) * vc / Wm, v=vc, v_stall=math.sqrt(2 * Wm / (RHO * S * A['cl_max'])))

D_o = A['spar_od']; D_i = D_o - 2 * A['spar_wall']
I_sp = math.pi / 64 * (D_o**4 - D_i**4)
Z_sp = I_sp / (D_o / 2)
M_root = W * b / (3 * math.pi)                       # elliptic loading
M_des = M_root * A['load_factor'] * A['safety']
sigma = M_des / Z_sp
spar_mass = math.pi / 4 * (D_o**2 - D_i**2) * A['carbon_rho'] * (b - 0.2)
tip_defl = (W / b) * hb**4 / (8 * A['carbon_E'] * I_sp)

B = design(A_duct)
P_prop = Dc * vc / (0.75 * 0.85) + A['avionics_w']

# ---------------------------------------------------------------- control
q = 0.5 * RHO * vc * vc
s_in, s_out = 0.8, 1.9
S_ctrl = integrate(chord, s_in, s_out)
y_arm = integrate(lambda s: chord(s) * s, s_in, s_out) / S_ctrl
M_roll = 2 * q * A['dbd_dcl'] * S_ctrl * y_arm
dCl = M_roll / (q * S * b)
pb2v = -dCl / A['clp']
p_roll = pb2v * 2 * vc / b
dcl_needed = A['dbd_dcl'] * 0.07 / pb2v
x_cg = x_ac - 0.08 * MAC

# ---------------------------------------------------------------- report
def row(*c): print('| ' + ' | '.join(str(x) for x in c) + ' |')
f = lambda x, n=2: f'{x:.{n}f}'
print('## Geometry'); row('S m2', f(S, 3)); row('AR', f(AR)); row('AR_eff', f(AR_eff)); row('MAC m', f(MAC, 3))
row('y_MAC m', f(y_mac, 3)); row('x_NP from nose m', f(x_ac - le_x(0), 3)); row('x_CG from nose (SM 8%) m', f(x_cg - le_x(0), 3)); row('LE sweep deg', f(sweep_le, 1)); row('t/c mean', f(t_mean, 3))
print('## Aero (clean, no duct)'); row('W N', f(W)); row('W/S N/m2', f(W / S)); row('Re', f'{Re:,.0f}'); row('FF', f(ff, 3))
row('CD0 wing', f(cd0_wing, 4)); row('CD0 winglets', f(cd0_wl, 4)); row('CD0 trim', f(A['reflex_trim_cd'], 4)); row('CD0 lips', f(A['slot_lips_cd'], 4)); row('CD0 duct', f(cd0_nac, 4)); row('CD0 total', f(CD0, 4)); row('k', f(k, 4))
row('CL cruise', f(cl_at(vc), 3)); row('L/D cruise', f(LDc)); row('D cruise N', f(Dc, 3)); row('L/D max', f(ld_max)); row('V L/D max', f(v_ld)); row('V stall', f(v_stall)); row('V min power', f(v_mp)); row('min sink m/s', f(sink_min, 3))
print('### Polar V, CL, CD, L/D, D'); [row(f'{v:.1f}', f(cl_at(v), 3), f(cd_at(v), 4), f(W / drag(v), 1), f(drag(v), 3)) for v in [5.5, 6, 6.5, 7, 8, 9, 10]]
print('## Thruster'); row('E_on MV/m', f(E_on / 1e6)); row('V0 kV', f(V0 / 1e3)); row('V_spark kV', f(V_spark / 1e3)); row('C', f'{C:.3e}')
row('pitch mm', f(pitch * 1e3, 1)); row('stack mm', f(L_stack * 1e3, 0)); row('wires per stage', f(A['duct_h'] / sw, 1)); row('wire m per stage', f(A_duct / sw, 2))
print('### Thruster sweep at duct area: kV, N, W, mA, N/kW, N/m2')
for V in [6e3, 9e3, 12e3, 15e3, 18e3, 21e3, 24e3]:
    T_, P_, I_ = thruster(V, A_duct); row(f(V / 1e3, 0), f(T_, 3), f(P_, 0), f(I_ * 1e3, 1), f(T_ / P_ * 1e3, 2), f(T_ / A_duct, 1))
print('### Trade: duct area m2, CD0, L/D, kV, N/kW, P_bat W, converter kg, battery kg, endurance min')
for ar_ in [0.045, 0.060, 0.075, 0.090, 0.110, 0.130]:
    t = design(ar_); row(f(ar_, 3), f(t['cd0'], 4), f(t['LD'], 1), f(t['V'] / 1e3, 1), f(t['TP'], 2), f(t['pb'], 0), f(t['mass']['converter'], 3), f(t['bat'], 3), f(t['end'], 1))
print('### Mass closure: total kg, cruise m/s, D N, P_bat W, converter kg, battery kg, endurance min')
for mt in [2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0]:
    t = design(A_duct, mass=mt); row(f(mt, 1), f(t['v'], 2), f(t['D'], 2), f(t['pb'], 0), f(t['mass']['converter'], 3), f(t['bat'], 3), f(t['end'], 1))
print('### Converter specific power: kW/kg, converter kg, battery kg, endurance min')
for kw in [0.8, 1.2, 2.0, 3.0]:
    A['conv_kw_per_kg'], keep = kw, A['conv_kw_per_kg']; t = design(A_duct); row(f(kw, 1), f(t['mass']['converter'], 3), f(t['bat'], 3), f(t['end'], 1)); A['conv_kw_per_kg'] = keep
print('### Solar trade (rev. B duct): no solar / solar no sun / solar full sun')
ts = design(A_duct, True); row(f(B['end'], 1), f(ts['end'], 1), f(ts['end_sun'], 1), f(ts['sol_w'], 0))
print('## Design point (rev. B)'); [row(k_, f(v_, 4) if isinstance(v_, float) else v_) for k_, v_ in B.items() if k_ != 'mass']
print('### Mass'); [row(n, f(m_, 3)) for n, m_ in B['mass'].items()]; row('battery', f(B['bat'], 3)); row('cells 21700 (70 g)', f(B['bat'] / A['pack_overhead'] / 0.070, 1))
row('range km', f(vc * B['end'] * 60 / 1000, 2)); row('prop version P_bat W', f(P_prop, 1)); row('prop version endurance min', f(B['E'] / P_prop * 60, 0))
row('bus current 6S A', f(B['pb'] / 22.2, 1))
print('## Structure'); row('M root Nm', f(M_root)); row('M design Nm', f(M_des)); row('sigma MPa', f(sigma / 1e6, 0)); row('spar kg', f(spar_mass, 3)); row('tip defl 1g mm', f(tip_defl * 1e3, 0))
print('## Control'); row('q Pa', f(q, 1)); row('S_ctrl per side m2', f(S_ctrl, 3)); row('y_arm m', f(y_arm, 3)); row('M_roll Nm', f(M_roll, 3)); row('pb/2V', f(pb2v, 4)); row('p deg/s', f(math.degrees(p_roll), 1)); row('dCL needed', f(dcl_needed, 3))
print('## Sensitivity: endurance min, rows N/kW, cols L/D 14 16 18 20 (rev. B energy)')
for tp in [2, 2.7, 4, 6]:
    row(f'{tp} N/kW', *[f(B['E'] / ((W / ld) / (tp / 1000) / A['conv_eff'] + A['avionics_w']) * 60, 1) for ld in [14, 16, 18, 20]])
