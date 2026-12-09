# 4 dalis: sprendinio patikrinimas su scipy.integrate.solve_ivp.
# Tame paciame grafike - Eulerio, RK4 ir solve_ivp sprendiniai.

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from modelis import f, euleris, rk4, rezultatai, h0, v0, tmax

dt_eul = 0.0005    # Eulerio zingsnis (is 2 dalies: tikslus sprendinys)
dt_rk = 0.1        # RK4 zingsnis


# ivykis "pasiekta zeme": funkcija lygi 0, kai h = 0; terminal = True sustabdo skaiciavima
def zeme(t, X):
    return X[0]
zeme.terminal = True
zeme.direction = -1     # tik kai h mazeja (krenta)


t_e, X_e = euleris(dt_eul)
t_r, X_r = rk4(dt_rk)

# solve_ivp reikalauja funkcijos f(t, X), todel f(X) "apgaubiame" lambda funkcija.
# Rezultatai grazinami kas 0.01 s (t_eval), tikslumas rtol = atol = 1e-10.
t_eval = np.arange(0, tmax, 0.01)
s = solve_ivp(lambda t, X: f(X), [0, tmax], [h0, v0], t_eval=t_eval,
              events=zeme, rtol=1e-10, atol=1e-10)
t_s = np.append(s.t, s.t_events[0])           # pridedame tikslu nusileidimo taska
X_s = np.vstack([s.y.T, s.y_events[0]])       # eilute - laiko momentas, stulpeliai - h, v

# palyginimas: rezultatai ir didziausias skirtumas nuo solve_ivp tuose paciuose laiko momentuose
kas_e = int(round(0.01 / dt_eul))     # solve_ivp taskai yra kas 0.01 s
kas_r = int(round(dt_rk / 0.01))
n_e = min(len(X_e[::kas_e]), len(s.t))
n_r = min(len(X_r), len(s.t[::kas_r]))
klaida_e = np.max(np.abs(X_e[::kas_e][:n_e] - s.y.T[:n_e]))
klaida_r = np.max(np.abs(X_r[:n_r] - s.y.T[::kas_r][:n_r]))

re = rezultatai(t_e, X_e)
rr = rezultatai(t_r, X_r)
rs = rezultatai(t_s, X_s)
print("                      t_virs, s   h_max, m   t_zeme, s   v_zeme, m/s   max|X - X_solve_ivp|")
print(f"Euleris dt={dt_eul}   {re[0]:9.4f}  {re[1]:9.4f}  {re[2]:9.4f}   {re[3]:9.4f}     {klaida_e:.6f}")
print(f"RK4 dt={dt_rk}            {rr[0]:9.4f}  {rr[1]:9.4f}  {rr[2]:9.4f}   {rr[3]:9.4f}     {klaida_r:.6f}")
print(f"solve_ivp             {rs[0]:9.4f}  {rs[1]:9.4f}  {rs[2]:9.4f}   {rs[3]:9.4f}")
print(f"solve_ivp ivykis (zeme): t = {s.t_events[0][0]:.4f} s, v = {s.y_events[0][0][1]:.4f} m/s")

# grafikas: kaireje aukstis, desineje greitis
fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))
for k, kint in enumerate(['h, m', 'v, m/s']):
    ax[k].plot(t_s, X_s[:, k], 'g-', linewidth=5, alpha=0.4, label='solve_ivp')
    ax[k].plot(t_e, X_e[:, k], 'b-', label=f'Euleris (dt = {dt_eul})')
    ax[k].plot(t_r, X_r[:, k], 'ro', markersize=4, fillstyle='none', label=f'RK4 (dt = {dt_rk})')
    ax[k].axhline(0, color='black', linewidth=0.8)
    ax[k].set_xlabel('t, s')
    ax[k].set_ylabel(kint)
    ax[k].grid()
    ax[k].legend()
ax[0].set_title('Aukstis: Euleris, RK4 ir solve_ivp')
ax[1].set_title('Greitis: Euleris, RK4 ir solve_ivp')
plt.tight_layout()
plt.savefig('dalis4.png', dpi=150)
plt.show()
