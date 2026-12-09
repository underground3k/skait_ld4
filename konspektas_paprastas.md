# Paprastas konspektas: SMA 4 laboratorinis darbas (22 variantas)

> Tema: **paprastųjų diferencialinių lygčių (PDL) sprendimas** Eulerio ir IV eilės Rungės–Kutos (RK4) metodais.
> Teorija paimta iš paskaitos `SMA_10_Paprastosios_diferencialines_lygtys.pdf`.
> Kitos paskaitos (11–13: Niutono–Koteso, Gauso formulės, skaitinis diferencijavimas) yra apie
> **integralų** skaičiavimą ir šiai užduočiai **nereikalingos**.
>
> Kiekviena tema: pirma idėja žodžiais → mažas pavyzdys su skaičiais → formulė su paaiškintomis raidėmis.

---

## 0. Ką apskritai reikia padaryti?

### 0.1 Tavo uždavinys (variantai 21–30, tavo Nr. 22)

> m masės sviedinys iššaunamas vertikaliai į viršų pradiniu greičiu v₀ iš aukščio h₀. Žinoma, kad oro
> pasipriešinimas proporcingas sviedinio greičio kvadratui, o proporcingumo koeficientas lygus k₁, kai
> sviedinys kyla, ir k₂, kai sviedinys leidžiasi. **Kokį maksimalų aukštį ir kada pasieks sviedinys?
> Kada sviedinys nusileis ant žemės?**

Paprastai: iš 30 m aukščio (pvz., nuo bokšto) šaunama tiesiai į viršų. Sviedinys kyla, lėtėja,
viršuje sustoja, tada krenta žemyn. Kylant oras jį stabdo stipriau (k₁), krentant – silpniau (k₂).
Reikia rasti, kaip aukštai jis pakils, kada tai įvyks ir kada jis atsitrenks į žemę.

| Dydis | Reikšmė | Ką reiškia |
|---|---|---|
| m | 10 kg | sviedinio masė |
| v₀ | 100 m/s | pradinis greitis (į viršų) |
| h₀ | 30 m | pradinis aukštis |
| k₁ | 0,05 kg/m | oro pasipriešinimo koeficientas, kai **kyla** |
| k₂ | 0,01 kg/m | oro pasipriešinimo koeficientas, kai **leidžiasi** |
| g | 9,8 m/s² | laisvojo kritimo pagreitis (užduotis liepia imti 9,8) |

Laiko intervalas nenurodytas – skaičiuojame, **kol sviedinys pasiekia žemę** (h = 0).

### 0.2 Bendroji sąlyga – 5 punktai (juos visus reikia padaryti)

| Nr. | Ką daryti | Ką parodyti | Failas |
|---|---|---|---|
| 1 | **Sudaryti** diferencialinių lygčių sistemą pagal Niutono dėsnius ir **paaiškinti** ataskaitoje | Lygtys ir jėgų paaiškinimas | `modelis.py` |
| 2 | Išspręsti **Eulerio** ir **RK4** metodais | Abiejų metodų sprendiniai, atsakymai | `dalis1.py` |
| 3 | Mažinant žingsnį įsitikinti, kad gautas **tikslus** sprendinys; atsakyti į klausimus | Tuo pačiu metodu su skirtingais žingsniais – **viename grafike**. Palyginti metodus **tikslumo** prasme | `dalis2.py` |
| 4 | Didinant žingsnį rasti **didžiausią žingsnį, kai metodas dar stabilus** | Tuo pačiu metodu su skirtingais žingsniais – **viename grafike**. Palyginti metodus **stabilumo** prasme | `dalis3.py` |
| 5 | Patikrinti su Python `scipy.integrate.solve_ivp` | Savo ir `solve_ivp` sprendiniai **tame pačiame grafike** | `dalis4.py` |

---

## 1. Pagrindinės sąvokos

### 1.1 Išvestinė = kitimo greitis
**Išvestinė** `dv/dt` parodo, **kaip greitai keičiasi v**, kai bėga laikas t.
* Jei greitis kas sekundę sumažėja 10 m/s, tai `dv/dt = −10`.
* Greičio išvestinė yra **pagreitis**: `a = dv/dt`.
* Aukščio išvestinė yra **greitis**: `v = dh/dt`.

### 1.2 Diferencialinė lygtis (PDL)
Įprastoje lygtyje ieškome **skaičiaus** (pvz., x = 3).
**Diferencialinėje** lygtyje ieškome **funkcijos** (pvz., v(t) – greitis kiekvienu laiko momentu),
o lygtis pasako **ne pačią funkciją, o kaip greitai ji keičiasi**:
```
dv/dt = f(t, v)
```
* **v** – ko ieškome (greitis);
* **t** – laikas;
* **f** – „dešinioji pusė“: formulė, pagal kurią iš dabartinių reikšmių apskaičiuojame, kaip greitai keičiasi v.

„Paprastoji“ reiškia, kad yra tik vienas kintamasis, pagal kurį diferencijuojame (laikas t).

### 1.3 Pradinė sąlyga (Koši uždavinys)
Žinodami tik „kaip keičiasi“, dar nežinome, **nuo ko pradėti**. Todėl duodamos **pradinės reikšmės**:
```
h(0) = h₀ = 30 m,    v(0) = v₀ = 100 m/s
```
Lygtis + pradinės reikšmės vadinama **pradinių reikšmių (Koši) uždaviniu**.

Palyginimas: jei žinai, kad važiuoji 50 km/h, dar nežinai, kur esi. Bet jei žinai, kad startavai Kaune,
po valandos gali pasakyti, kur būsi.

### 1.4 Antros eilės lygtis → dvi pirmos eilės (PDL sistema)
Niutono dėsnis duoda **antros eilės** lygtį aukščiui: `d²h/dt² = a`.
Metodai moka spręsti tik pirmos eilės lygtis, todėl įvedame greitį kaip atskirą kintamąjį:
```
dh/dt = v
dv/dt = a(v)
```
(paskaitos 9 skaidrė). Gauname **dviejų lygčių sistemą**. Ją rašome vektoriumi:
```
X = [h, v]          dX/dt = F(X) = [v, a(v)]
```
Visi metodai (Eulerio, RK4) sistemai veikia **lygiai taip pat**, tik vietoj vieno skaičiaus skaičiuoja
su vektoriumi (numpy masyvu). Kode: `X + dt*f(X)` sudeda abu komponentus iš karto.

### 1.5 „Skaitiškai išspręsti“ reiškia
Formulės h(t) neieškome. Vietoj to apskaičiuojame h ir v **atskiruose taškuose**:
t = 0; 0,1; 0,2; … kas **žingsnį Δt** (kode `dt`). Paskui taškus sujungiame linija grafike.
Tai vadinama **skaitiniu integravimu** (nepainioti su plotu po kreive!).

---

## 2. Lygčių sudarymas (1 punktas)

### 2.1 Niutono II dėsnis
```
m · a = F       →      m · dv/dt = (visų jėgų suma)
```
* **m** – masė (kg), **a** – pagreitis (m/s²), **F** – jėga (N).

### 2.2 Kokios jėgos veikia?
Koordinačių ašį nukreipiame **į viršų** (aukštyn – teigiama, žemyn – neigiama), nulis – žemės paviršius.

1. **Sunkio jėga** `−m·g` – visada žemyn, todėl su minusu.
2. **Oro pasipriešinimas** – dydis `k·v²`, kryptis **visada priešinga judėjimui**:
   * kyla (v > 0) → jėga žemyn → `−k₁·v²`;
   * krenta (v < 0) → jėga aukštyn → `+k₂·v²`.

   Abu atvejus apjungia vienas užrašas: **`−k·v·|v|`**, kur k = k₁, kai v > 0, ir k = k₂, kai v ≤ 0.

   Patikrinimas skaičiais (k = 0,01):
   * v = 10 → −0,01·10·10 = **−1** (stabdo kylantį, žemyn) ✓
   * v = −10 → −0,01·(−10)·10 = **+1** (stabdo krentantį, aukštyn) ✓

   Jei parašytum tik `−k·v²`, krentantį kūną oras **stumtų žemyn** – klaida!

### 2.3 Galutinė sistema
```
dh/dt = v
dv/dt = −g − k·v·|v| / m,        k = k₁ (v > 0),  k = k₂ (v ≤ 0)

h(0) = 30,  v(0) = 100
```
* Kylant: `dv/dt = −9,8 − 0,005·v²` (0,05/10 = 0,005).
* Leidžiantis: `dv/dt = −9,8 + 0,001·v²` (0,01/10 = 0,001).

Skaičiavimą stabdome, kai **h ≤ 0** (sviedinys pasiekė žemę).

### 2.4 Kaip tai atrodo kode (`modelis.py`)
```python
def f(X):                    # X = [h, v]
    h = X[0]
    v = X[1]
    if v > 0:                # kyla
        k = k1
    else:                    # leidziasi
        k = k2
    dh = v
    dv = -g - k * v * abs(v) / m
    return np.array([dh, dv])
```
Kai v = 0, abu atvejai duoda tą patį (−g), todėl koeficiento pasikeitimas viršūnėje yra „švelnus“:
f nešokinėja ir metodų tikslumui netrukdo.

### 2.5 Ko tikėtis (fizikinė nuojauta)
* Pradžioje oro pasipriešinimas didelis: `0,005·100² = 50 m/s²` – 5 kartus daugiau nei g!
  Todėl kylant greitis greitai mažėja.
* Kylant greitis mažėja iki 0 → **viršūnė**. Toliau v < 0 – sviedinys krenta.
* Krentant greitis artėtų prie **ribinio greičio**, kai sunkis = pasipriešinimas:
  `m·g = k₂·v²  →  v = √(m·g/k₂) = √(10·9,8/0,01) ≈ 99 m/s`.
  Sviedinys nukris anksčiau, nei jį pasieks (nusileidimo greitis ~58 m/s).
* Jei oro nebūtų: h_max = 30 + 100²/(2·9,8) ≈ 540 m. Su oru gausime tik ~211 m – oras labai stabdo.

---

## 3. Eulerio metodas

### 3.1 Idėja
Žinome reikšmę dabar ir **kaip greitai ji keičiasi** (f). Darome prielaidą, kad visą mažą žingsnį Δt
ji keisis **tokiu pačiu tempu**:
```
nauja reikšmė = sena reikšmė + (kitimo greitis) × (laiko žingsnis)
```
Kaip: „Turiu 100 €, išleidžiu 5 €/d., po 3 d. turėsiu 100 + (−5)·3 = 85 €.“

### 3.2 Formulė
```
X_{n+1} = X_n + Δt · F(X_n)
t_{n+1} = t_n + Δt
```
* **n** – žingsnio numeris (0, 1, 2, …);
* **X_n** – [h, v] n-tajame taške (jau žinomas);
* **X_{n+1}** – [h, v] kitame taške (skaičiuojame);
* **Δt** – žingsnis (kode `dt`);
* **F(X_n)** – dešinioji pusė, t. y. išvestinės dabartiniame taške.

### 3.3 Pavyzdys su tavo skaičiais (Δt = 0,1, tik greitis)
`f(v) = −9,8 − 0,005·v²` (kyla)
```
f(100) = −9,8 − 0,005·100² = −9,8 − 50 = −59,8
v₁ = 100 + 0,1·(−59,8) = 100 − 5,98 = 94,02
```
Aukštis tuo pačiu žingsniu: `h₁ = 30 + 0,1·100 = 40`.

Tikslus greitis po 0,1 s (apskaičiuotas labai mažu žingsniu) yra **94,304**. Eulerio paklaida ≈ 0,28 m/s.
Kodėl? Eulerio metodas visą žingsnį naudojo **pradinį** (didžiausią) stabdymą −59,8, nors greitis
mažėjo ir stabdymas silpnėjo.

### 3.4 Kodas
```python
for i in range(N):
    X[i+1] = X[i] + dt * f(X[i])
```

---

## 4. IV eilės Rungės–Kutos (RK4) metodas

### 4.1 Idėja
Eulerio bėda – jis žiūri į nuolydį **tik žingsnio pradžioje**. RK4 per vieną žingsnį
**4 kartus** „pažvalgo“ (apskaičiuoja f), įskaitant žingsnio vidurį ir pabaigą,
ir paima **vidurkį su svoriais** 1, 2, 2, 1.

Tai vadinama **prognozės ir korekcijos** metodu: pirma spėjame (prognozė), paskui pataisome (korekcija).

### 4.2 Keturi požingsniai (paskaitos 30–31 skaidrės)
```
1) X*   = X_n + Δt/2 · F(X_n)          Eulerio pusė žingsnio (prognozė)
2) X**  = X_n + Δt/2 · F(X*)           atgalinis Euleris pusė žingsnio (korekcija)
3) X*** = X_n + Δt   · F(X**)          vidurinio taško formulė visas žingsnis (prognozė)
4) X_{n+1} = X_n + Δt/6 · [ F(X_n) + 2·F(X*) + 2·F(X**) + F(X***) ]
                                       Simpsono formulė (korekcija)
```
* **X*, X**, X***** – tarpiniai spėjimai (kode `Xz`, `Xzz`, `Xzzz`, kaip ND4 pavyzdyje `fz`, `fzz`, `fzzz`);
* **Δt/6 · [1 + 2 + 2 + 1]** – svorių suma 6, todėl dalinam iš 6 (tai vidutinis nuolydis).

### 4.3 Pavyzdys su tavo skaičiais (Δt = 0,1, v₀ = 100, tik greitis)
| Požingsnis | Skaičiavimas | Rezultatas |
|---|---|---|
| f(100) | −9,8 − 0,005·100² | **−59,80** |
| v* | 100 + 0,05·(−59,80) | 97,01 |
| f(v*) | −9,8 − 0,005·97,01² | **−56,85** |
| v** | 100 + 0,05·(−56,85) | 97,16 |
| f(v**) | −9,8 − 0,005·97,16² | **−57,00** |
| v*** | 100 + 0,1·(−57,00) | 94,30 |
| f(v***) | −9,8 − 0,005·94,30² | **−54,26** |
| v₁ | 100 + 0,1/6·(−59,80 − 2·56,85 − 2·57,00 − 54,26) | **94,304** |

Tikslus: **94,304**. RK4 per vieną žingsnį pataikė iki 3 skaitmenų po kablelio, Euleris suklydo 0,28 m/s.

### 4.4 Kodas (kaip ND4 pavyzdyje)
```python
for i in range(N):
    Xz   = X[i] + dt/2 * f(X[i])
    Xzz  = X[i] + dt/2 * f(Xz)
    Xzzz = X[i] + dt   * f(Xzz)
    X[i+1] = X[i] + dt/6 * (f(X[i]) + 2*f(Xz) + 2*f(Xzz) + f(Xzzz))
```
Kaina: RK4 per žingsnį skaičiuoja f **4 kartus** (Euleris – 1 kartą), bet gali naudoti daug didesnį žingsnį.

---

## 5. Tikslumas (3 punktas)

### 5.1 Tikslumo eilė
Metodo **tikslumo eilė p** pasako, kaip greitai mažėja paklaida, kai mažini žingsnį:
**paklaida ~ Δtᵖ**.

| Metodas | Eilė p | Žingsnį sumažinus 2 kartus, paklaida sumažėja |
|---|---|---|
| Eulerio | 1 | ~2 kartus |
| RK4 | 4 | ~2⁴ = 16 kartų |

Iš kur „eilė“? Paskaitoje palyginama su **Teiloro eilute** tiksliam sprendiniui:
`y(Δt) = y₀ + Δt·y' + Δt²/2·y'' + Δt³/6·y''' + Δt⁴/24·y'''' + …`
Euleris sutampa tik iki nario su Δt¹ → 1 eilė. RK4 sutampa iki Δt⁴ → 4 eilė.

### 5.2 Kaip praktiškai įsitikinti, kad sprendinys tikslus
Tikslaus sprendinio formulės **neturime**. Todėl (paskaitos 18–19 skaidrės):
1. išsprendi su žingsniu Δt;
2. išsprendi su Δt/2;
3. jei skirtumas mažesnis už priimtiną paklaidą (pasirinkome 0,01), sprendinys laikomas tiksliu.

Grafike: **tas pats metodas, keli žingsniai, vienas grafikas** – matosi, kaip kreivės „susiglaudžia“.
Kad aukštis ir greitis tilptų **viename** grafike, naudojamos dvi y ašys (`ax.twinx()`):
kairėje h (ištisinės linijos), dešinėje v (punktyrinės).

### 5.3 Atsakymai į uždavinio klausimus
* **Aukščiausias taškas** = kai greitis **pakeičia ženklą** iš + į − (v = 0).
  Laikas randamas tiesine interpoliacija tarp dviejų taškų (v_i > 0, v_{i+1} ≤ 0):
  ```
  t* = t_i + v_i · Δt / (v_i − v_{i+1})
  ```
  Pvz.: t_i = 5,2; v_i = 0,13; v_{i+1} = −0,85; Δt = 0,1 → t* = 5,2 + 0,13·0,1/0,98 = **5,213 s**.
* **Maksimalus aukštis**: nuo t_i iki t* greitis tolygiai mažėja nuo v_i iki 0, todėl aukštis
  padidėja **trikampio plotu**: `h_max = h_i + v_i·(t* − t_i)/2`.
* **Nusileidimas** = kai aukštis pakeičia ženklą (h = 0) – ta pati interpoliacija, tik su h.

Gauti atsakymai: **h_max ≈ 210,86 m po 5,213 s**, **nusileidžia po 12,006 s**, greitis ~58,07 m/s.

---

## 6. Stabilumas (4 punktas)

### 6.1 Idėja
**Stabilus** metodas – kai kiekviename žingsnyje padaryta maža klaida **neauga**.
**Nestabilus** – kai klaidos auga kiekvieną žingsnį ir sprendinys pradeda **švytuoti** (šokinėti aukštyn–žemyn)
vis didesne amplitude arba „išskrenda“ į begalybę.

Stabilumas ≠ tikslumas: stabilus sprendinys gali būti netikslus, bet bent jau nesprogsta.

### 6.2 Kaip tai išvedama (paskaitos 20 skaidrė)
Tiriama paprasta lygtis `dy/dt = λ·y` (λ < 0, sprendinys turi gesti).
Euleris: `y_{n+1} = y_n + Δt·λ·y_n = (1 + λΔt)·y_n`.
Skaičius **E = 1 + λΔt** – „stiprinimo koeficientas“: kiekvieną žingsnį y padauginamas iš E.
* |E| < 1 → mažėja → **stabilu**;
* |E| > 1 → auga → **nestabilu**.

| Metodas | Stabilumo sąlyga |
|---|---|
| Eulerio | **|λ|·Δt < 2** |
| RK4 | **|λ|·Δt < 2,785** |

Mažas pavyzdys: λ = −1, Δt = 3 → E = 1 − 3 = −2. y: 1 → −2 → 4 → −8 → … (švytuoja ir auga) ✗.
Δt = 0,5 → E = 0,5. y: 1 → 0,5 → 0,25 → … ✓.

### 6.3 Ką tai reiškia tavo uždaviniui
Lygtis netiesinė, todėl „λ“ kinta: **λ ≈ −2·k·|v|/m** (pasipriešinimo nario išvestinė pagal v).
* Kylant pradžioje: λ = −2·0,05·100/10 = **−1** → Eulerio Δt < 2, RK4 Δt < 2,8.
* Leidžiantis ribiniu greičiu: λ = −2·0,01·99/10 ≈ **−0,2** → Eulerio Δt < 10, RK4 Δt < 14.

**Problema:** skrydis trunka tik ~12 s, todėl su žingsniu 3–7 s būtų vos 1–4 žingsniai ir paklaidų augimo
nepamatytum. Todėl stabilumą tiriame **ilgesnį laiką (60 s), neįvertindami žemės** – tarsi sviedinys
kristų toliau ir artėtų prie ribinio greičio −99 m/s.

Eksperimentas (žingsnis didinamas po 0,1):
* **Euleris** stabilus iki **Δt = 6,0**, nuo 6,1 sprendinys švytuoja vis didesne amplitude ir sprogsta.
* **RK4** stabilus iki **Δt = 7,3**, nuo 7,4 sprogsta.

Ribos yra tarp kylančios (2 ir 2,8) ir besileidžiančios (10 ir 14) fazės įverčių: didelė |λ| būna tik
trumpai skrydžio pradžioje, o greitis tuoj sumažėja.

Praktinė išvada: šiame uždavinyje **stabilumas nėra ribojantis veiksnys** – tikslumui reikia daug
mažesnių žingsnių (Eulerio 0,0005 s, RK4 0,25 s).

---

## 7. Patikrinimas su `solve_ivp` (5 punktas)

`scipy.integrate.solve_ivp` – paruošta Python funkcija (analogas MATLAB `ode45`). Ji naudoja Rungės–Kutos
metodą su **automatiškai parenkamu žingsniu** ir tikslumo kontrole.
```python
from scipy.integrate import solve_ivp

def zeme(t, X):          # "ivykis": lygus 0, kai h = 0
    return X[0]
zeme.terminal = True     # sustabdyti, kai ivyksta

s = solve_ivp(lambda t, X: f(X), [0, tmax], [h0, v0], t_eval=t_eval,
              events=zeme, rtol=1e-10, atol=1e-10)
# s.t – laiko momentai, s.y – reiksmes, s.t_events – kada ivyko ivykis (nusileidimas)
```
* `solve_ivp` reikalauja funkcijos `f(t, X)`, todėl ją „apgaubiame“ `lambda t, X: f(X)`;
* `events=zeme` – solve_ivp pati tiksliai suranda momentą, kai h = 0, ir sustoja;
* `rtol`, `atol` – leistina santykinė ir absoliuti paklaida (kuo mažesnė, tuo tiksliau);
* `t_eval` – kuriuose laiko momentuose grąžinti rezultatus (kas 0,01 s).

Grafike: Eulerio, RK4 ir `solve_ivp` kreivės **viename** grafike. Jos sutampa.

---

## 8. Žodynėlis

| Terminas | Paprastai |
|---|---|
| PDL | lygtis, kuri pasako, kaip greitai keičiasi ieškoma funkcija |
| Pradinė sąlyga | nuo kokių reikšmių pradedame (h(0) = 30, v(0) = 100) |
| Koši uždavinys | PDL + pradinė sąlyga |
| Dešinioji pusė F(X) | formulė išvestinėms apskaičiuoti (kode – funkcija `f`) |
| Žingsnis Δt (`dt`) | kas kiek laiko skaičiuojame reikšmę |
| Skaitinis integravimas | sprendinio skaičiavimas žingsnis po žingsnio |
| Eulerio metodas | nauja = sena + Δt·nuolydis; 1 tikslumo eilė |
| RK4 | 4 nuolydžiai per žingsnį, svoriai 1-2-2-1; 4 tikslumo eilė |
| Tikslumo eilė | kaip greitai mažėja paklaida mažinant žingsnį (~Δtᵖ) |
| Stabilumas | ar klaidos neauga einant per žingsnius |
| Stiprinimo koeficientas E | iš kiek padauginama reikšmė per žingsnį; |E| < 1 – stabilu |
| Ribinis greitis | krentančio kūno pastovus greitis, kai sunkis = pasipriešinimas |
| `solve_ivp` | paruošta Python PDL sprendimo funkcija (kaip `ode45`) |
| Įvykis (event) | solve_ivp funkcija, kurios nulis reiškia sustojimą (čia – žemė) |

---

## 9. Tikėtini gynimo klausimai (iš paskaitos savikontrolės klausimų)

1. **Kas yra PDL ir pradinių reikšmių uždavinys?** – Lygtis su funkcija ir jos išvestine; pradinė sąlyga nustato, nuo kur pradedame.
2. **Kaip aukštesnės eilės PDL pakeisti pirmos eilės sistema?** – Įvedame naują kintamąjį: `dh/dt = v`, `dv/dt = a`.
3. **Kuo skiriasi PDL skaitinis integravimas nuo integralo skaičiavimo?** – PDL ieškome funkcijos kitimo laike, integralo – vieno skaičiaus (ploto).
4. **Paaiškinkite Eulerio metodą, jo tikslumo eilę ir stabilumo sąlygą.** – `X + Δt·F`; 1 eilė; |λ|Δt < 2.
5. **Kokie veiksmai atliekami RK4 žingsnyje?** – 4 požingsniai: Euleris Δt/2, atgalinis Euleris Δt/2, vidurinio taško Δt, Simpsono korekcija.
6. **Kaip nustatoma RK4 tikslumo eilė ir stabilumas?** – Palyginant su Teiloro eilute (sutampa iki Δt⁴); |E| < 1 duoda |λ|Δt < 2,785.
7. **Kodėl `−k·v·|v|`, o ne `−k·v²`?** – Kad pasipriešinimas visada būtų priešingas judėjimo krypčiai.
8. **Kaip radote viršūnę ir nusileidimą?** – Kur v (viršūnė) arba h (žemė) pakeičia ženklą; tiesinė interpoliacija.
9. **Kodėl stabilumą tyrėte 60 s, nors skrydis 12 s?** – Su dideliais žingsniais per 12 s būtų tik 1–2 žingsniai; paklaidų augimas matomas tik po daugelio žingsnių.
10. **Kaip žinote, kad sprendinys tikslus?** – Sumažinus žingsnį 2 kartus, rezultatas pasikeičia mažiau nei 0,01, ir sutampa su `solve_ivp`.
