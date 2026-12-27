"""First-order model of static control on the Moon. Standard library only.

[S] = published value (see README), [A] = author's assumption.
Usage: python lunar_static.py
"""
import math

EPS0 = 8.854e-12
G_MOON = 1.62

# --- charging of an isolated object (suit or small rover) ---
R_BODY = 1.0          # m, equivalent sphere radius [A]
AREA = 1.0            # m2, effective current-collecting area [A]
J_SUN = 4.5e-6        # A/m2, photoelectron current density [S]
J_SHADOW = 1e-10      # A/m2, starved plasma in deep shadow [A]
I_TRIBO = 1e-9        # A, net charging current from walking or driving [A]
EPS_R = 3.0           # regolith relative permittivity [S]
SIGMAS = (1e-13, 1e-15, 1e-17)  # S/m, representative regolith conductivity [S]


def capacitance(): return 4 * math.pi * EPS0 * R_BODY
def discharge_time(v, j, i_extra=0.0): return capacitance() * v / (j * AREA + i_extra)
def time_to_voltage(v, i_net): return capacitance() * v / i_net if i_net > 0 else math.inf
def spark_energy(v): return 0.5 * capacitance() * v * v
def relaxation_time(sigma): return EPS0 * EPS_R / sigma
def rod_resistance(sigma, length=1.0, radius=0.01):
    """Vertical rod in uniform soil, standard ln(4L/r)-1 form."""
    return (math.log(4 * length / radius) - 1) / (2 * math.pi * sigma * length)


# --- electrodynamic dust shield ---
RHO = 3000            # kg/m3 [A]
CHARGE = 5e-6         # C/m2 on the grain surface [A]
HAMAKER = 4e-20       # J [A]
GAP = 4e-10           # m, contact separation [A]
ROUGH = 0.01          # adhesion reduction by roughness [A]
PITCH = 1e-3          # m, electrode spacing [A]
VOLT = 1000           # V amplitude per electrode [A]
CAP_AREA = 10e-9      # F per m2 of shield [A]
FREQ = 10             # Hz [A]


def field(phases): return phases * VOLT / PITCH     # two-phase doubles the field [S]
def f_electric(r, e): return CHARGE * 4 * math.pi * r * r * e
def f_adhesion(r, rough=ROUGH): return HAMAKER * r / (6 * GAP ** 2) * rough
def f_weight(r): return 4 / 3 * math.pi * r ** 3 * RHO * G_MOON
def r_min(e, rough=ROUGH):
    """Smallest grain lifted, neglecting weight (tiny at this size)."""
    return HAMAKER * rough / (6 * GAP ** 2) / (4 * math.pi * CHARGE * e)
def shield_power(phases): return CAP_AREA * (phases * VOLT) ** 2 * FREQ


def check():
    for ph in (1, 2):
        e, r = field(ph), r_min(field(ph))
        assert abs(f_electric(r, e) / f_adhesion(r) - 1) < 1e-9
        assert f_weight(r) < 0.01 * f_adhesion(r)
    assert abs(r_min(field(1)) / r_min(field(2)) - 2) < 1e-9
    assert 1e-4 < discharge_time(100, J_SUN) < 1e-2   # published: about 1 ms
    assert 10 < discharge_time(100, J_SHADOW) < 1000  # published: up to 100s of s


if __name__ == "__main__":
    check()
    print(f"capacitance of isolated object: {capacitance()*1e12:.0f} pF")
    print("\n== time to shed 100 V")
    print(f"sunlit            {discharge_time(100, J_SUN)*1e3:.1f} ms")
    print(f"deep shadow       {discharge_time(100, J_SHADOW):.0f} s")
    print(f"shadow + 1 uA emitter {discharge_time(100, J_SHADOW, 1e-6)*1e3:.0f} ms")
    net = I_TRIBO - J_SHADOW * AREA
    print("\n== continuous activity in shadow, 1 nA charging, no control")
    for v in (100, 1000, 5000):
        print(f"{v:5d} V after {time_to_voltage(v, net)/60:5.1f} min, stored energy {spark_energy(v)*1e6:8.1f} uJ")
    print(f"emitter margin at 1 uA: {1e-6/I_TRIBO:.0f}x the assumed charging current")
    print("\n== grounding rod, 1 m long, 1 cm radius")
    for s in SIGMAS:
        r = rod_resistance(s)
        print(f"sigma {s:.0e} S/m: R {r:.1e} ohm, voltage at 1 nA {r*I_TRIBO:.1e} V, relaxation {relaxation_time(s)/3600:.2g} h")
    print("\n== dust shield")
    for ph in (1, 2):
        e = field(ph)
        print(f"{ph}-phase: field {e/1e6:.0f} MV/m, smallest grain diameter {2e6*r_min(e):.1f} um "
              f"(adhesion x3: {2e6*r_min(e,3*ROUGH):.0f} um), power {shield_power(ph):.1f} W/m2")
    print("\nall checks passed")
