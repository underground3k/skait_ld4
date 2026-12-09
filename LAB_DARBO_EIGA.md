# Instrukcija AI asistentui: kaip padaryti SMA laboratorinį darbą

> Šis failas aprašo, kaip buvo padarytas 3 laboratorinis darbas (aplankas `C:\Users\ignas\Desktop\skait_ld3`).
> 4 laboratorinį darbą reikia daryti **tuo pačiu būdu**. Perskaityk visą failą prieš pradėdamas.

## 1. Apie studentą ir bendravimo stilių

- Studentas: KTU Informatikos fakultetas, kursas **P170B115 Skaitiniai metodai ir algoritmai**. **Variantas Nr. 2** (jei užduotyje nenurodyta kitaip).
- **Bendrauti lietuviškai.**
- Studentas daug temų mato **pirmą kartą**, todėl:
  - aiškinti **paprastai**, su **mažais skaitiniais pavyzdžiais**;
  - formulėse paaiškinti **kiekvieną raidę**;
  - kai studentas paprašo trumpiau, atsakyti **trumpai** (kelių sakinių), be ilgų sąrašų.
- **Kodo komentarai rašomi be lietuviškų raidžių** (pvz., `# mazgu skaicius`, ne `# mazgų skaičius`). Komentarai turi būti paprasti.
- Gynime studentas turi mokėti paaiškinti **bet kurią kodo eilutę**. Todėl kodas turi būti paprastas, be gudrybių. Kintamuosius verta vadinti lietuviškais žodžiais be diakritikų (`mazgai`, `netiktis`, `klaidos`).

## 2. Darbo eiga (kaip buvo daroma 3 darbe)

1. **Peržiūrėti visus failus**: užduoties PDF (`gynimo_failai`), paskaitų medžiagą (`teorijos_paskaitos`), kodo pavyzdžius (`gynimo_failai/sprendimu_pvz`), pavyzdinę ataskaitą (`ataskaitos/pavyzdine.docx`). Išsirinkti savo **varianto** duomenis iš užduoties lentelių.
2. **Konspektas.** Iš paskaitų parašyti teorijos konspektą `.md` faile, orientuotą į varianto užduotis.
   - Pirma versija buvo per sudėtinga, todėl teko perrašyti **paprastą** versiją (`konspektas_paprastas.md`). Iš karto rašyk paprastai: kas yra užduotis, idėja žodžiais, pavyzdys su skaičiais, tada formulė su paaiškintomis raidėmis, žodynėlis.
3. **Kiekviena užduoties dalis atskirai**, faile `dalisN.py`, projekto šakniniame aplanke. Kai dalis padaryta:
   - paleisti programą ir **patikrinti grafiką** (perskaityti PNG);
   - studentui **trumpai priminti teoriją**;
   - **paaiškinti kodą pagal uždavinio eigą**: žingsnis po žingsnio, su cituojamomis kodo eilutėmis;
   - jei studentas paprašo, paaiškinti atskirą funkciją **su mažu skaitiniu pavyzdžiu**, apskaičiuotu ranka lentele.
4. **Patikrinti atitikimą užduoties formuluotei** (žodis į žodį). 3 darbe iš pradžių buvo du neatitikimai:
   - užduotyje buvo „tame pačiame grafike vaizduokite funkciją, interpoliuojančią funkciją **ir netiktį**“, o netiktis buvo braižoma atskirame grafike. Išspręsta pridedant antrą y ašį `ax.twinx()`;
   - užduotyje buvo „**bent 4** lygmenyse“, o grafike buvo rodomi tik 3 lygiai.
5. **Ataskaita** `.docx` formatu pagal pavyzdinę ataskaitą, pridedant **išvadas** (žr. 4 skyrių).
6. Studentas pats keičia komentarus kode. Prieš generuojant ataskaitą **perskaityk dabartinius failus** ir jų nekeisk be reikalo.

## 3. Aplinka (Windows) ir žinomos problemos

- `python` komanda **neveikia**: paleidžiamas Windows Store alias. Naudok `py` arba projekto `.venv`.
- Projekte yra **`.venv`** (Python 3.14), kurį naudoja VS Code. Bibliotekas diegti **į jį**:
  ```
  .venv\Scripts\python -m pip install numpy matplotlib
  ```
  Programas paleisti: `.venv\Scripts\python dalis1.py`.
- VS Code ▷ mygtukas naudoja „Code Runner“ plėtinį, kuris kviečia `python`, todėl gaunama klaida. Studentui reikia sakyti: rodyklė šalia ▷ → **„Run Python File“**, arba paleisti terminale.
- Kai programą paleidi pats, kad `plt.show()` neužblokuotų: `MPLBACKEND=Agg .venv/Scripts/python.exe dalis1.py`. Grafikus programos saugo su `plt.savefig('dalisN.png')`.
- **Nėra** pandoc, LibreOffice ir pdftoppm. **Yra** Microsoft Word (COM per PowerShell), Node.js ir globaliai įdiegtas `pymupdf` (`py -c "import pymupdf"`), kuriuo PDF puslapius galima paversti PNG.
- Meteo duomenims tiko API: `https://api.meteo.lt/v1/stations/<stotis>/observations/<YYYY-MM-DD>` (laikas UTC).

## 4. Ataskaitos kūrimas

### Pavyzdinės ataskaitos stilius (`ataskaitos/pavyzdine.docx`)
- Titulinis: KTU logotipas, „KAUNO TECHNOLOGIJOS UNIVERSITETAS / INFORMATIKOS FAKULTETAS / PROGRAMŲ INŽINERIJOS KATEDRA“, „P170B115 Skaitiniai metodai ir algoritmai“, „Laboratorinis darbas N“, studentas, dėstytojas, „Kaunas, 2026“. **Pakeisti tik darbo numerį.**
- Turinys (TOC laukas), antraštės `Antrat1` („1. …“, kiekviena naujame puslapyje) ir `Antrat2` („1.1. Užduotis“ ir pan.).
- Tekstas išlygintas iš abiejų pusių, formulės pasvirusios ir atitrauktos.
- **Kodas**: vieno langelio lentelė su tamsiu fonu `1E1E1E`, Consolas 8 pt, spalvos kaip VS Code (komentarai `6A9955`, eilutės `CE9178`, skaičiai `B5CEA8`, raktiniai žodžiai `C586C0`/`569CD6`, funkcijos `DCDCAA`, kintamieji `9CDCFE`).
- **Programos išvestis**: tokia pati lentelė su šviesiu fonu `F2F2F2`.
- Paveikslų antraštės po paveikslu: „**N pav.** Aprašas“. Lentelių antraštės virš lentelės: „**N lentelė.** Aprašas“. Lentelių antraštinės eilutės fonas `D9E2F3`.
- Skaičiai tekste rašomi su kableliu (0,46).

### Ataskaitos struktūra (3 darbe)
Kiekvienai daliai: **Užduotis** (varianto duomenys, tikslus užduoties tekstas) → **Metodas / teorija** (formulės) → **kodo fragmentai**, suskaidyti po skyrelius → **Rezultatai** (programos išvestis, grafikai, rezultatų lentelė, 1 pastraipa komentarų). Toliau eina skyrius **Išvados** (sunumeruoti punktai su konkrečiais skaičiais) ir **Priedas. Programų aprašymas** (failų lentelė: paskirtis, įvestis, išvestis; kaip paleisti; kur keisti parametrus). Priedo reikalauja užduotis.

### Generatorius
`ataskaitos/ataskaitos_generatorius.py` (3 darbo) – **pakartotinai naudojamas įrankis**:
- išpakuoja `pavyzdine.docx`, paima titulinį, „Turinys“ antraštę, stilius, poraštę ir logotipą;
- paleidžia `dalis1.py` … `dalis4.py` ir paima jų išvestį;
- sudeda turinį funkcijomis `heading`, `para`, `formula`, `code_block(code_lines(failas, nuo, iki))`, `output_block`, `image`, `caption_fig`, `caption_tbl`, `data_table`;
- įrašo `.docx`.

**4 darbui:** nukopijuok generatorių ir `pavyzdine.docx` į naują projektą, pakeisk `OUTFILE`, „Laboratorinis darbas 3“ → „4“ ir visą turinio dalį (nuo `# ===== 1 =====` iki `body = ...`). Kodo eilučių intervalus `code_lines(...)` derink prie tikrų failų (patikrink su `cat -n`).

Paleidus generatorių, turinio puslapių numeriai būna „1“, todėl reikia atnaujinti per Word (PowerShell):
```powershell
$src = "C:\...\ataskaitos\Laboratorinis_darbas_4_ataskaita.docx"
$w = New-Object -ComObject Word.Application; $w.Visible = $false; $w.DisplayAlerts = 0
$d = $w.Documents.Open($src); $d.TablesOfContents | ForEach-Object { $_.Update() }; $d.Save()
$d.ExportAsFixedFormat("C:\...\ataskaita.pdf", 17)   # PDF patikrinimui
$d.Close(0); $w.Quit()
```
Tada PDF puslapius paversti PNG (`pymupdf`, `page.get_pixmap(dpi=70).save(...)`) ir **peržiūrėti**: titulinį, turinį, kodą, lenteles, paveikslus.

## 5. Patikrinimo sąrašas prieš atiduodant

- [ ] Kiekviena dalis atitinka užduoties formuluotę **žodis į žodį** (kas viename grafike, kiek lygių, kiek taškų, kokios išraiškos turi būti pateiktos).
- [ ] Visos programos pasileidžia iš `.venv` be klaidų, grafikai išsaugoti.
- [ ] Ataskaitoje yra naujausias kodas (studentas galėjo keisti komentarus) ir naujausi grafikai.
- [ ] Turinio puslapių numeriai atnaujinti per Word.
- [ ] Išvados su konkrečiais skaičiais.
- [ ] Studentui paaiškinta kiekviena dalis ir pateikti tikėtini gynimo klausimai.

## 6. Pradžios žinutė naujam chatui (nukopijuok)

> Perskaityk `LAB_DARBO_EIGA.md`. Noriu padaryti 4 laboratorinį darbą taip pat, kaip buvo padarytas 3. Teorijos medžiaga yra aplanke `teorijos_paskaitos`, užduotis ir kodo pavyzdžiai – `gynimo_failai`, pavyzdinė ataskaita – `ataskaitos`. Mano variantas – 2. Pirmiausia viską peržiūrėk, tada paprastai sukonspektuok reikalingą teoriją.
