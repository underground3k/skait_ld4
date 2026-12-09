import numpy as np

# uzdavinio duomenys (22 variantas)
m = 10         # sviedinio mase, kg
v0 = 100       # pradinis greitis, m/s
h0 = 30        # pradinis aukstis, m
k1 = 0.05      # oro pasipriesinimo koef., kai kyla, kg/m
k2 = 0.01      # oro pasipriesinimo koef., kai leidziasi, kg/m
g = 9.8        # laisvojo kritimo pagreitis, m/s^2
tmax = 15      # ilgiausias skaiciavimo laikas, s (sviedinys nusileidzia anksciau)


# PDL desine puse. X = [h, v] - aukstis ir greitis (teigiamas - i virsu).
# Grazina isvestines [dh/dt, dv/dt].
def f(X):
    h = X[0]
    v = X[1]
    if v > 0:          # kyla
        k = k1
    else:              # leidziasi
        k = k2
    dh = v
    dv = -g - k * v * abs(v) / m
    return np.array([dh, dv])


# Eulerio metodas: X(i+1) = X(i) + dt * f(X(i))
# iki_zemes = True - skaiciavimas sustabdomas, kai sviedinys pasiekia zeme (h <= 0)
def euleris(dt, t_iki=tmax, iki_zemes=True):
    N = int(round(t_iki / dt))      # zingsniu skaicius
    t = np.arange(N + 1) * dt       # laiko momentai 0, dt, 2dt, ...
    X = np.zeros((N + 1, 2))        # eilute - laiko momentas, stulpeliai - h, v
    X[0] = [h0, v0]                 # pradines salygos
    for i in range(N):
        X[i + 1] = X[i] + dt * f(X[i])
        if iki_zemes and X[i + 1, 0] <= 0:      # pasiekta zeme
            return t[:i + 2], X[:i + 2]
    return t, X


# IV eiles Runges ir Kutos metodas (4 pozingsniai)
def rk4(dt, t_iki=tmax, iki_zemes=True):
    N = int(round(t_iki / dt))
    t = np.arange(N + 1) * dt
    X = np.zeros((N + 1, 2))
    X[0] = [h0, v0]
    for i in range(N):
        Xz = X[i] + dt / 2 * f(X[i])      # 1) Euleris puse zingsnio (prognoze)
        Xzz = X[i] + dt / 2 * f(Xz)       # 2) atgalinis Euleris puse zingsnio (korekcija)
        Xzzz = X[i] + dt * f(Xzz)         # 3) vidurinio tasko formule visas zingsnis (prognoze)
        X[i + 1] = X[i] + dt / 6 * (f(X[i]) + 2 * f(Xz) + 2 * f(Xzz) + f(Xzzz))   # 4) Simpsono (korekcija)
        if iki_zemes and X[i + 1, 0] <= 0:
            return t[:i + 2], X[:i + 2]
    return t, X


# Kur y pakeicia zenkla is + i - (tiesine interpoliacija tarp dvieju tasku).
# Grazina laika ir indeksa i (zenklas keiciasi tarp i ir i+1).
# Naudojama: auksciausias taskas - kai v = 0, nusileidimas - kai h = 0.
def nulis(t, y):
    for i in range(len(y) - 1):
        if y[i] > 0 and y[i + 1] <= 0:
            return t[i] + y[i] * (t[i + 1] - t[i]) / (y[i] - y[i + 1]), i
    return None, None


# Rezultatai: auksciausio tasko laikas ir aukstis, nusileidimo laikas ir greitis
def rezultatai(t, X):
    h = X[:, 0]
    v = X[:, 1]
    t_virs, i = nulis(t, v)                    # greitis lygus 0
    # nuo t[i] iki t_virs greitis tolygiai mazeja nuo v[i] iki 0,
    # todel aukstis padideja trikampio plotu v[i] * (t_virs - t[i]) / 2
    h_max = h[i] + v[i] * (t_virs - t[i]) / 2
    t_zeme, j = nulis(t, h)                    # aukstis lygus 0
    v_zeme = v[j] + (v[j + 1] - v[j]) * (t_zeme - t[j]) / (t[j + 1] - t[j])   # greitis tuo momentu
    return t_virs, h_max, t_zeme, v_zeme
