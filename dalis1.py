# 1 dalis: PDL sistemos sprendimas Eulerio ir IV eiles Runges ir Kutos metodais.
# Koki maksimalu auksti ir kada pasieks sviedinys? Kada sviedinys nusileis ant zemes?

import numpy as np
import matplotlib.pyplot as plt
from modelis import euleris, rk4, rezultatai, m, g, k2

dt_eul = 0.0005    # Eulerio metodo zingsnis
dt_rk = 0.1        # RK4 metodo zingsnis

t_e, X_e = euleris(dt_eul)
t_r, X_r = rk4(dt_rk)

# rezultatai
re = rezultatai(t_e, X_e)
rr = rezultatai(t_r, X_r)
print(f"Eulerio metodas, dt = {dt_eul};  RK4 metodas, dt = {dt_rk}")
print("                                  Euleris        RK4")
print(f"Auksciausio tasko laikas, s     {re[0]:10.4f}  {rr[0]:10.4f}")
print(f"Maksimalus aukstis, m           {re[1]:10.4f}  {rr[1]:10.4f}")
print(f"Nusileidimo laikas, s           {re[2]:10.4f}  {rr[2]:10.4f}")
print(f"Greitis nusileidus, m/s         {re[3]:10.4f}  {rr[3]:10.4f}")
print()
print(f"Ribinis greitis leidziantis v = sqrt(m*g/k2) = {np.sqrt(m * g / k2):.4f} m/s")

# grafikai: kaireje aukstis, desineje greitis
fig, ax = plt.subplots(1, 2, figsize=(12, 5.5))
ax[0].plot(t_e, X_e[:, 0], 'b-', label=f'Euleris (dt = {dt_eul})')
ax[0].plot(t_r, X_r[:, 0], 'ro', markersize=4, fillstyle='none', label=f'RK4 (dt = {dt_rk})')
ax[0].plot(rr[0], rr[1], 'k*', markersize=15, label=f'max aukstis {rr[1]:.2f} m, t = {rr[0]:.3f} s')
ax[0].plot(rr[2], 0, 'gv', markersize=12, label=f'nusileidimas t = {rr[2]:.3f} s')
ax[0].set_title('Sviedinio aukstis')
ax[0].set_ylabel('h, m')

ax[1].plot(t_e, X_e[:, 1], 'b-', label=f'Euleris (dt = {dt_eul})')
ax[1].plot(t_r, X_r[:, 1], 'ro', markersize=4, fillstyle='none', label=f'RK4 (dt = {dt_rk})')
ax[1].plot(rr[0], 0, 'k*', markersize=15, label=f'v = 0, t = {rr[0]:.3f} s')
ax[1].plot(rr[2], rr[3], 'gv', markersize=12, label=f'nusileidimo greitis {rr[3]:.2f} m/s')
ax[1].set_title('Sviedinio greitis')
ax[1].set_ylabel('v, m/s')
for k in range(2):
    ax[k].axhline(0, color='black', linewidth=0.8)
    ax[k].set_xlabel('t, s')
    ax[k].grid()
    ax[k].legend(fontsize=8)
plt.tight_layout()
plt.savefig('dalis1.png', dpi=150)
plt.show()
