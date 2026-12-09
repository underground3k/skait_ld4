# 2 dalis: tikslumo tyrimas. Keiciame zingsni ir ziurime, kada sprendinys nebesikeicia.
# Sprendinys laikomas tiksliu, kai sprendiniai su zingsniu dt ir dt/2 skiriasi maziau nei leistina paklaida.

import numpy as np
import matplotlib.pyplot as plt
from modelis import euleris, rk4, rezultatai

leistina = 0.01    # leistinas skirtumas (m - aukstis, m/s - greitis)

zingsniai = {
    'Euleris': [0.5, 0.1, 0.05, 0.01, 0.001, 0.0005],
    'RK4': [2, 1, 0.5, 0.25, 0.1],
}
metodai = {'Euleris': euleris, 'RK4': rk4}

fig, ax = plt.subplots(1, 2, figsize=(14, 5.5))
for k, vardas in enumerate(metodai):
    metodas = metodai[vardas]
    ax_v = ax[k].twinx()     # antra y asis greiciui
    print(f"{vardas} metodas")
    print("  dt       t_virs, s   h_max, m   t_zeme, s   v_zeme, m/s   max|X(dt) - X(dt/2)|")
    
    tikslus_dt = None
    for dt in zingsniai[vardas]:
        t, X = metodas(dt)
        t2, X2 = metodas(dt / 2)             # tas pats metodas su 2 kartus mazesniu zingsniu
        n = min(len(X), len(X2[::2]))        # lyginame tuose paciuose laiko momentuose (iki nusileidimo)
        skirtumas = np.max(np.abs(X[:n] - X2[::2][:n]))
        r = rezultatai(t, X)
        print(f"  {dt:<7g} {r[0]:9.4f}  {r[1]:9.4f}  {r[2]:9.4f}   {r[3]:9.4f}     {skirtumas:12.6f}")
        if tikslus_dt is None and skirtumas < leistina:
            tikslus_dt = dt
        ax[k].plot(t, X[:, 0], '-', label=f'h, dt = {dt}')
        ax_v.plot(t, X[:, 1], '--', color=ax[k].lines[-1].get_color(), label=f'v, dt = {dt}')
    print(f"  Didziausias zingsnis, kai skirtumas < {leistina}: dt = {tikslus_dt}")
    print()
    ax[k].axhline(0, color='black', linewidth=0.8)
    ax[k].set_title(f'{vardas} metodas, skirtingi zingsniai')
    ax[k].set_xlabel('t, s')
    ax[k].set_ylabel('h, m (istisines linijos)')
    ax_v.set_ylabel('v, m/s (punktyrines linijos)')
    ax[k].set_ylim(-20, 240)
    ax_v.set_ylim(-70, 110)
    ax[k].grid()
    ax[k].legend(fontsize=7, loc='upper left')
    ax_v.legend(fontsize=7, loc='upper right')

plt.tight_layout()
plt.savefig('dalis2.png', dpi=150)
plt.show()
