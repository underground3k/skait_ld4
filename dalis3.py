# 3 dalis: stabilumo tyrimas. Didiname zingsni ir ieskome didziausio zingsnio,
# su kuriuo metodas dar stabilus (paklaidos neauga, sprendinys nesprogsta).
# Skrydis trunka tik ~12 s, todel su dideliais zingsniais butu tik 1-2 zingsniai.
# Kad matytume, ar paklaidos auga, skaiciuojame ilgiau (t_stab) ir zemes neivertiname.

import numpy as np
import matplotlib.pyplot as plt
from modelis import euleris, rk4, v0, m, k1, k2, g

np.seterr(all='ignore')   # nestabiliu sprendiniu perpildymo ispejimu nerodome

t_stab = 60        # stabilumo tyrimo laikas, s
metodai = {'Euleris': euleris, 'RK4': rk4}


# Sprendinys laikomas nestabiliu, jei reiksmes tapo begalines (perpildymas)
# arba greitis pagal moduli isaugo daugiau nei 10 kartu virs pradinio (svyravimai auga).
def ar_stabilus(X):
    v = X[:, 1]
    if not np.all(np.isfinite(v)):
        return False
    return np.max(np.abs(v)) < 10 * v0


# 1. Teorinis ivertis. Tiesinei lygciai dv/dt = lambda*v stabilumo salyga |lambda|*dt < C,
# kur C = 2 (Euleris) ir C = 2.785 (RK4). Musu lygtis netiesine, todel lambda = -2*k*|v|/m
# (pasipriesinimo nario isvestine pagal v).
lam_kyla = 2 * k1 * v0 / m                   # pradzioje: kyla, v = v0
v_rib = np.sqrt(m * g / k2)                  # ribinis greitis leidziantis
lam_leid = 2 * k2 * v_rib / m                # leidziasi ribiniu greiciu
print("Teorinis ivertis:")
print(f"  kyla (v = {v0} m/s): |lambda| = {lam_kyla:.3f}  ->  Euleris dt < {2 / lam_kyla:.3f},"
      f"  RK4 dt < {2.785 / lam_kyla:.3f}")
print(f"  leidziasi (v = {v_rib:.2f} m/s): |lambda| = {lam_leid:.3f}  ->  Euleris dt < {2 / lam_leid:.3f},"
      f"  RK4 dt < {2.785 / lam_leid:.3f}")
print()

# 2. Eksperimentas: didiname zingsni po 0.1, kol sprendinys tampa nestabilus.
print(f"Eksperimentas (zingsnis didinamas po 0.1, skaiciuojama {t_stab} s):")
for vardas in metodai:
    dt = 0.1
    while True:
        t, X = metodai[vardas](dt, t_stab, False)
        if not ar_stabilus(X):
            break
        dt = round(dt + 0.1, 1)
    print(f"  {vardas}: didziausias stabilus zingsnis dt = {dt - 0.1:.1f}, nestabilus nuo dt = {dt:.1f}")
print()

# 3. Grafikai: tas pats metodas su skirtingais zingsniais (greitis)
zingsniai = {
    'Euleris': [0.5, 2, 4, 6, 6.1],
    'RK4': [0.5, 3, 5, 7.3, 7.4],
}
fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))
for k, vardas in enumerate(metodai):
    print(f"{vardas}:  dt    v({t_stab} s)    max|v|   stabilus?")
    for dt in zingsniai[vardas]:
        t, X = metodai[vardas](dt, t_stab, False)
        stab = ar_stabilus(X)
        print(f"        {dt:<5g} {X[-1, 1]:10.4g}  {np.max(np.abs(X[:, 1])):10.3g}   {'taip' if stab else 'NE'}")
        zyme = '' if stab else ' (nestabilus)'
        ax[k].plot(t, X[:, 1], 'o-', markersize=3, label=f'dt = {dt}{zyme}')
    print()
    ax[k].axhline(0, color='black', linewidth=0.8)
    ax[k].axhline(-v_rib, color='gray', linestyle=':', label='ribinis greitis')
    ax[k].set_ylim(-300, 300)
    ax[k].set_title(f'{vardas} metodas: stabilumas (greitis, zeme neivertinama)')
    ax[k].set_xlabel('t, s')
    ax[k].set_ylabel('v, m/s')
    ax[k].grid()
    ax[k].legend(fontsize=8)

plt.tight_layout()
plt.savefig('dalis3.png', dpi=150)
plt.show()
