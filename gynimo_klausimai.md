# Gynimo klausimai ir atsakymai – SMA 4 laboratorinis darbas (22 variantas)

> Atsakymai trumpi, kad būtų galima pasakyti žodžiu. Skaičiai – iš tavo programų.

---

## A. Teorija

**1. Kas yra paprastoji diferencialinė lygtis (PDL)?**
Lygtis, kuri sieja ieškomą funkciją ir jos išvestines pagal vieną kintamąjį (čia – laiką t). Ji pasako ne pačią funkciją, o kaip greitai ji keičiasi.

**2. Kas yra pradinių reikšmių (Koši) uždavinys?**
PDL kartu su pradinėmis reikšmėmis. Čia: h(0) = 30 m, v(0) = 100 m/s. Be jų sprendinys nebūtų vienareikšmis.

**3. Kaip antros eilės PDL pakeičiama pirmos eilės sistema?**
Įvedamas naujas kintamasis – greitis: d²h/dt² = a virsta dviem lygtimis dh/dt = v, dv/dt = a. Metodai sprendžia tik pirmos eilės lygtis, todėl tai būtina.

**4. Kuo PDL skaitinis integravimas skiriasi nuo apibrėžtinio integralo skaičiavimo?**
Integralas duoda vieną skaičių (plotą). PDL skaitinis sprendimas duoda funkcijos reikšmes daugelyje taškų (h ir v kiekvienu laiko momentu).

**5. Ką reiškia „skaitiškai išspręsti PDL“?**
Apytiksliai apskaičiuoti sprendinį diskrečiais laiko momentais tₙ = n·Δt, kiekvieną naują reikšmę randant iš ankstesnės.

---

## B. Lygčių sudarymas

**6. Kaip sudarėte lygtis?**
Pagal II Niutono dėsnį m·a = ΣF. Veikia sunkio jėga −m·g ir oro pasipriešinimas −k·v·|v|. Padalinus iš m: dv/dt = −g − k·v·|v|/m; dar dh/dt = v.

**7. Kodėl −k·v·|v|, o ne −k·v²?**
Pasipriešinimas visada priešingas judėjimui. Kai v > 0, −k·v·|v| < 0 (stabdo žemyn); kai v < 0, > 0 (stabdo aukštyn). −k·v² visada neigiamas – krentantį sviedinį oras stumtų žemyn.

**8. Kur kode parenkamas k₁ ar k₂?**
`modelis.py` funkcijoje `f`: `if v > 0: k = k1 else: k = k2`.

**9. Ar koeficiento „perjungimas“ viršūnėje netrukdo metodams?**
Ne. Kai v = 0, pasipriešinimo narys lygus 0 su bet kuriuo k, todėl dešinioji pusė nešokinėja (yra tolydi).

**10. Kodėl ašis nukreipta į viršų?**
Pasirinkimas: teigiamas greitis – kyla, neigiamas – krenta, h = 0 – žemė. Taip lengva atpažinti viršūnę (v = 0) ir nusileidimą (h = 0).

**11. Kas yra ribinis greitis ir koks jis čia?**
Greitis, kai sunkio jėga lygi pasipriešinimui: m·g = k₂·v² → v = √(m·g/k₂) = √(10·9,8/0,01) ≈ 99 m/s. Sviedinys jo nepasiekia – nusileidžia 58 m/s greičiu.

---

## C. Eulerio metodas

**12. Paaiškinkite Eulerio metodą.**
Xₙ₊₁ = Xₙ + Δt·F(Xₙ). Daroma prielaida, kad visą žingsnį išvestinė lygi jos reikšmei žingsnio pradžioje. Tai Teiloro eilutė, nukirsta po pirmosios išvestinės.

**13. Apskaičiuokite vieną Eulerio žingsnį (Δt = 0,1).**
F([30, 100]) = [100; −9,8 − 0,005·100²] = [100; −59,8].
h₁ = 30 + 0,1·100 = 40; v₁ = 100 + 0,1·(−59,8) = 94,02. (Tikslus v = 94,30.)

**14. Kokia Eulerio metodo tikslumo eilė?**
Pirma: lokalioji paklaida ~Δt², globalioji ~Δt. Sumažinus žingsnį 2 kartus, paklaida sumažėja ~2 kartus (pas mane 0,0131 → 0,0065).

**15. Kodėl Euleris su dideliu žingsniu ankstina viršūnę?**
Jis visą žingsnį naudoja pradžios lėtėjimą, kuris kylant didžiausias. Greitis sumažinamas per daug, todėl v = 0 pasiekiamas per anksti (Δt = 0,5 → 4,71 s vietoj 5,21 s).

---

## D. RK4 metodas

**16. Kokie veiksmai atliekami RK4 žingsnyje?**
1) X* – Euleris pusę žingsnio (prognozė);
2) X** – atgalinis Euleris pusę žingsnio (korekcija);
3) X*** – vidurinio taško formulė visam žingsniui (prognozė);
4) Xₙ₊₁ = Xₙ + Δt/6·[F(Xₙ) + 2F(X*) + 2F(X**) + F(X***)] – Simpsono formulė (korekcija).

**17. Kodėl svoriai 1, 2, 2, 1 ir dalinama iš 6?**
Tai Simpsono formulė: vidurio taškas sveriamas 4 kartus (2 + 2), galai po 1. Svorių suma 6, todėl gaunamas vidutinis nuolydis.

**18. Kokia RK4 tikslumo eilė ir kaip ji nustatoma?**
Ketvirta. Išskleidus vieną RK4 žingsnį lygčiai dy/dx = a·y, gaunama y₀(1 + aΔt + (aΔt)²/2 + (aΔt)³/6 + (aΔt)⁴/24) – sutampa su Teiloro eilute iki Δt⁴ nario.

**19. Koks RK4 pranašumas prieš Teiloro eilutės metodus?**
Nereikia analitiškai skaičiuoti aukštesnių išvestinių – užtenka keturis kartus apskaičiuoti pačią dešiniąją pusę f.

**20. Kiek kartų per žingsnį skaičiuojama f?**
RK4 – 4 kartus, Euleris – 1 kartą. Bet RK4 gali naudoti daug didesnį žingsnį, todėl iš viso skaičiuoja mažiau (0,25 s × 4 ≈ 200 f skaičiavimų prieš 24 000 Eulerio).

**21. Ką reiškia Xz, Xzz, Xzzz kode?**
Tarpiniai įverčiai X*, X**, X*** (`modelis.py` 52–54 eil.).

---

## E. Tikslumas

**22. Kaip įsitikinote, kad sprendinys tikslus?**
Sprendžiau su žingsniu Δt ir Δt/2. Jei didžiausias skirtumas < 0,01 (m ir m/s), tolesnis mažinimas rezultato nekeičia – sprendinys laikomas tiksliu.

**23. Kokių žingsnių reikėjo?**
Euleriui Δt = 0,0005 s, RK4 – Δt = 0,25 s (500 kartų didesnis).

**24. Ar rezultatai patvirtina tikslumo eiles?**
Taip. Perpus sumažinus žingsnį, Eulerio skirtumas sumažėjo ~2 kartus, RK4 ~25 kartus (teoriškai 2⁴ = 16; netiesinėje lygtyje nedidelis nukrypimas normalus).

**25. Ką reiškia `X2[::2]`?**
Kas antra eilutė. Su perpus mažesniu žingsniu taškų dvigubai daugiau, kas antras iš jų sutampa su X laikais.

**26. Kam reikalingas `n = min(len(X), len(X2[::2]))`?**
Su skirtingais žingsniais žemė pasiekiama po skirtingo žingsnių skaičiaus, todėl masyvai skirtingo ilgio. Lyginame tik bendrą dalį.

**27. Kodėl grafike dvi y ašys?**
Užduotis reikalauja tuo pačiu metodu gautus sprendinius pateikti viename grafike. Aukštis (iki 210 m) ir greitis (−60…100 m/s) turi skirtingus vienetus, todėl greitis rodomas dešinėje ašyje (`twinx`).

---

## F. Stabilumas

**28. Kas yra metodo stabilumas?**
Savybė, kad kiekviename žingsnyje padaryta paklaida neauga, atliekant vis naujus žingsnius. Nestabilus sprendinys švytuoja didėjančia amplitude ir „sprogsta“.

**29. Kaip išvedama stabilumo sąlyga?**
Imama dy/dt = λy, λ < 0. Euleris: yₙ₊₁ = (1 + λΔt)·yₙ. E = 1 + λΔt – stiprinimo koeficientas. Stabilu, kai |E| ≤ 1 → |λ|Δt ≤ 2. RK4: E = 1 + λΔt + … + (λΔt)⁴/24 → |λ|Δt ≤ 2,785.

**30. Koks λ jūsų uždavinyje?**
Lygtis netiesinė, tiesinant λ = −2k|v|/m. Kylant pradžioje |λ| = 2·0,05·100/10 = 1 (Δt < 2 ir < 2,785). Krentant ribiniu greičiu |λ| ≈ 0,2 (Δt < 10 ir < 14).

**31. Kokie didžiausi stabilūs žingsniai?**
Euleris – 6,0 s (nuo 6,1 nestabilus), RK4 – 7,3 s (nuo 7,4). RK4 stabilumo sritis platesnė.

**32. Kodėl eksperimentinės ribos nesutampa su teorinėmis?**
Teorija skirta tiesinei lygčiai su pastoviu λ. Čia λ priklauso nuo greičio: didelis tik trumpai pradžioje, paskui mažėja, o krentant k₂ mažesnis. Todėl tikroji riba yra tarp kylančios ir krentančios fazės įverčių.

**33. Kodėl stabilumą tyrėte 60 s ir be žemės?**
Skrydis trunka 12 s – su 6 s žingsniu būtų tik 2 žingsniai, paklaidų augimo nepamatytum. Stabilumas – tai paklaidų elgsena po daugelio žingsnių.

**34. Kaip programa nusprendžia, kad sprendinys nestabilus?**
`ar_stabilus`: jei atsiranda inf/nan (perpildymas) arba |v| > 10·v₀. Tikrasis greitis niekada neviršija 100 m/s.

**35. Ar stabilus sprendinys yra tikslus?**
Ne. Su Δt = 6 s Euleris nesprogsta, bet pirmuose žingsniuose greitis šoka iki −259 m/s – visiškai neteisingas. Stabilumas tik reiškia, kad paklaidos neauga.

**36. Kas šiame uždavinyje svarbiau – tikslumas ar stabilumas?**
Tikslumas: jam reikia žingsnių 0,0005 s ir 0,25 s, o tai daug mažiau už stabilumo ribas.

**37. Kam `dt = round(dt + 0.1, 1)`?**
Kompiuteryje 0,1 + 0,1 + 0,1 = 0,30000000000000004. Apvalinimas neleidžia kauptis tokioms paklaidoms.

---

## G. solve_ivp

**38. Kaip patikrinote sprendinį?**
Su `scipy.integrate.solve_ivp` (MATLAB ode45 analogas). RK4 (Δt = 0,1) nuo jo skiriasi ne daugiau 0,00003; h_max = 210,8623 m sutampa.

**39. Kaip veikia solve_ivp?**
Rungės–Kutos metodas su automatiškai parenkamu žingsniu ir paklaidos kontrole (rtol, atol). Kur sprendinys kinta greitai – žingsnis mažesnis.

**40. Kam reikalinga `lambda t, X: f(X)`?**
solve_ivp kviečia funkciją su dviem argumentais (t, X), o mūsų f priima tik X. Lambda „praleidžia“ t.

**41. Kaip solve_ivp randa nusileidimą?**
Per įvykio funkciją `zeme(t, X) = X[0]` (aukštis). Kai ji tampa 0, `terminal = True` sustabdo skaičiavimą, `direction = −1` – tik kai h mažėja.

**42. Ką reiškia rtol ir atol?**
Leistina santykinė ir absoliuti paklaida. 10⁻¹⁰ – labai griežta, todėl solve_ivp sprendinys naudojamas kaip etalonas.

---

## H. Kodas

**43. Ką grąžina `f`?**
Masyvą [dh/dt, dv/dt] = [v, −g − k·v·|v|/m].

**44. Kaip sustabdomas skaičiavimas ties žeme?**
Po kiekvieno žingsnio: `if iki_zemes and X[i+1, 0] <= 0: return t[:i+2], X[:i+2]` – lentelė nukerpama iki pirmo taško po žeme.

**45. Kodėl `i + 2`, o ne `i + 1`?**
Reikia eilutės i + 1 (pirmas taškas žemiau žemės). Python pjūvio galas neįskaičiuojamas, todėl rašoma i + 2.

**46. Kaip randamas viršūnės laikas?**
`nulis(t, v)`: randamas intervalas, kur vᵢ > 0, vᵢ₊₁ ≤ 0, ir tiesine interpoliacija t* = tᵢ + vᵢ·Δt/(vᵢ − vᵢ₊₁). Pvz.: 5,2 + 0,1304·0,1/0,98 = 5,2133 s.

**47. Kaip apskaičiuotas maksimalus aukštis?**
h_max = hᵢ + vᵢ·(t* − tᵢ)/2 – greitis nuo vᵢ tiesiškai krenta iki 0, kelias = trikampio plotas. Paprasta h interpoliacija viršūnėje duotų per mažą reikšmę (210,857 vietoj 210,862).

**48. Kodėl `N = int(round(t_iki / dt))`, o ne `int(t_iki / dt)`?**
15/0,1 kompiuteryje gali būti 149,99999…; `int` nukirstų iki 149, `round` duoda 150.

**49. Kas yra `np.zeros((N + 1, 2))`?**
Tuščia lentelė: N + 1 eilučių (laiko momentai su pradžia), 2 stulpeliai (h ir v).

**50. Kodėl bendras failas modelis.py?**
Duomenys, f ir metodai naudojami visose 4 dalyse – kad nereiktų kopijuoti ir visur būtų tas pats kodas.

---

## I. Rezultatai ir „kas būtų, jei…“

**51. Pagrindiniai atsakymai?**
h_max = 210,86 m po 5,213 s; nusileidžia po 12,006 s, greitis 58,07 m/s.

**52. Kodėl leidžiasi ilgiau (6,79 s), nei kyla (5,21 s)?**
Kylant startuoja 100 m/s greičiu ir jį stabdo ir g, ir stiprus oras. Krentant greitėja nuo 0 ir įsibėgėja tik iki 58 m/s, be to, turi nukristi 210 m (kilo 181 m).

**53. Koks būtų aukštis be oro?**
30 + v₀²/(2g) = 30 + 10000/19,6 ≈ 540 m. Oras jį sumažina daugiau nei 2,5 karto.

**54. Kas būtų, jei k₁ = k₂?**
Ta pati lygtis su vienu koeficientu; kode užtektų `k = k1` be `if`. Kilimas ir kritimas skirtųsi tik dėl g krypties.

**55. Kas pasikeistų, padidinus masę?**
Pasipriešinimo narys k·v²/m sumažėtų – sviedinys pakiltų aukščiau ir kristų greičiau (ribinis greitis √(m·g/k₂) didėja).

**56. Kodėl RK4 grafike paskutinis taškas po žeme?**
Tai pirmas apskaičiuotas taškas, kai h ≤ 0. Tikslus nusileidimo momentas randamas interpoliacija tarp jo ir ankstesnio taško.
