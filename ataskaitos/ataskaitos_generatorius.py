# Lab 4 ataskaitos (.docx) generatorius.
# Paleidimas (is projekto aplanko, su .venv, nes paleidziami dalisN.py):
#   .venv\Scripts\python ataskaitos\ataskaitos_generatorius.py
# Sablonas: ataskaitos\pavyzdine.docx (titulinis, stiliai, poraste, logotipas).
# Ataskaitos turinys aprasytas zemiau, nuo "# ===== 1 =====".
import io, os, re, sys, shutil, struct, subprocess, tempfile, tokenize, keyword, zipfile
from xml.sax.saxutils import escape

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # projekto aplankas
TEMPLATE_DOCX = os.path.join(PROJ, "ataskaitos", "pavyzdine.docx")
OUTFILE = os.path.join(PROJ, "ataskaitos", "Laboratorinis_darbas_4_ataskaita.docx")
WORK = tempfile.mkdtemp(prefix="ataskaita_")
TPL = os.path.join(WORK, "pav")
OUTDIR = os.path.join(WORK, "build")
zipfile.ZipFile(TEMPLATE_DOCX).extractall(TPL)


def split_body(xml):
    # Suskaido <w:body> i virsutinio lygio elementus (p, tbl, sdt, sectPr)
    b = xml[xml.index("<w:body>") + 8:xml.index("</w:body>")]
    i, res = 0, []
    while i < len(b):
        tag = re.match(r"<(w:\w+)", b[i:]).group(1)
        pat = re.compile(r"<(/?)" + tag + r"(?=[ >/])([^>]*?)(/?)>")
        depth, j = 0, None
        for m in pat.finditer(b, i):
            if m.group(3) == "/":
                if depth == 0:
                    j = m.end(); break
                continue
            depth += 1 if m.group(1) == "" else -1
            if depth == 0:
                j = m.end(); break
        res.append(b[i:j]); i = j
    return res


# Sablono elementai: 0-10 titulinis, 11 "Turinys" antraste, paskutinis - sectPr
items = split_body(open(os.path.join(TPL, "word", "document.xml"), encoding="utf8").read())

def esc(t):
    return escape(t)

# ---------------- basic paragraph builders ----------------
def para(text, bold_prefix=None):
    runs = ""
    if bold_prefix:
        runs += f'<w:r><w:rPr><w:b/><w:bCs/></w:rPr><w:t xml:space="preserve">{esc(bold_prefix)}</w:t></w:r>'
    runs += f'<w:r><w:t xml:space="preserve">{esc(text)}</w:t></w:r>'
    return ('<w:p><w:pPr><w:spacing w:after="120" w:line="300" w:lineRule="auto"/>'
            f'<w:jc w:val="both"/></w:pPr>{runs}</w:p>')

def formula(text):
    return ('<w:p><w:pPr><w:keepNext/><w:spacing w:after="20"/><w:ind w:left="720"/></w:pPr>'
            f'<w:r><w:rPr><w:i/><w:iCs/></w:rPr><w:t xml:space="preserve">{esc(text)}</w:t></w:r></w:p>')

def gap():
    return '<w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>'

def caption_tbl(n, text):
    return ('<w:p><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="60"/></w:pPr>'
            f'<w:r><w:rPr><w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">{n} lentelė. </w:t></w:r>'
            f'<w:r><w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>{esc(text)}</w:t></w:r></w:p>')

def caption_fig(n, text):
    return ('<w:p><w:pPr><w:spacing w:after="240"/><w:jc w:val="center"/></w:pPr>'
            f'<w:r><w:rPr><w:b/><w:bCs/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t xml:space="preserve">{n} pav. </w:t></w:r>'
            f'<w:r><w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr><w:t>{esc(text)}</w:t></w:r></w:p>')

# ---------------- headings + TOC ----------------
toc = []          # (level, text, bookmark)
bm_id = [0]

def heading(level, text):
    bm_id[0] += 1
    name = f"_Toc3000{bm_id[0]:03d}"
    toc.append((level, text, name))
    style = "Antrat1" if level == 1 else "Antrat2"
    pb = "<w:pageBreakBefore/>" if level == 1 else ""
    return (f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{pb}</w:pPr>'
            f'<w:bookmarkStart w:id="{bm_id[0]}" w:name="{name}"/>'
            f'<w:r><w:t>{esc(text)}</w:t></w:r><w:bookmarkEnd w:id="{bm_id[0]}"/></w:p>')

def toc_xml():
    rpr = ('<w:rPr><w:rFonts w:asciiTheme="minorHAnsi" w:eastAsiaTheme="minorEastAsia" '
           'w:hAnsiTheme="minorHAnsi" w:cstheme="minorBidi"/><w:noProof/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>')
    out = ('<w:sdt><w:sdtPr><w:alias w:val="Turinys"/><w:id w:val="377279815"/><w:docPartObj>'
           '<w:docPartGallery w:val="Table of Contents"/><w:docPartUnique/></w:docPartObj></w:sdtPr>'
           '<w:sdtEndPr/><w:sdtContent>')
    for k, (lvl, text, name) in enumerate(toc):
        style = "Turinys1" if lvl == 1 else "Turinys2"
        start = ""
        if k == 0:
            start = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve">TOC \\h \\o "1-2"</w:instrText></w:r>'
                     '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
        out += (f'<w:p><w:pPr><w:pStyle w:val="{style}"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9016"/></w:tabs>{rpr}</w:pPr>'
                f'{start}<w:hyperlink w:anchor="{name}" w:history="1">'
                f'<w:r><w:rPr><w:rStyle w:val="Hipersaitas"/><w:noProof/></w:rPr><w:t>{esc(text)}</w:t></w:r>'
                '<w:r><w:rPr><w:noProof/></w:rPr><w:tab/></w:r>'
                '<w:r><w:rPr><w:noProof/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
                f'<w:r><w:rPr><w:noProof/></w:rPr><w:instrText xml:space="preserve"> PAGEREF {name} \\h </w:instrText></w:r>'
                '<w:r><w:rPr><w:noProof/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
                '<w:r><w:rPr><w:noProof/></w:rPr><w:t>1</w:t></w:r>'
                '<w:r><w:rPr><w:noProof/></w:rPr><w:fldChar w:fldCharType="end"/></w:r></w:hyperlink></w:p>')
    out += '<w:p><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:sdtContent></w:sdt>'
    return out

# ---------------- code / output blocks ----------------
CELL_PR = ('<w:tcPr><w:tcW w:w="9026" w:type="dxa"/><w:tcBorders>'
           '<w:top w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/><w:left w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
           '<w:bottom w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/><w:right w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
           '</w:tcBorders><w:shd w:val="clear" w:color="auto" w:fill="{fill}"/><w:tcMar><w:top w:w="100" w:type="dxa"/>'
           '<w:left w:w="120" w:type="dxa"/><w:bottom w:w="100" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tcMar></w:tcPr>')
TBL_PR = ('<w:tblPr><w:tblW w:w="9026" w:type="dxa"/><w:tblBorders><w:top w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
          '<w:left w:val="single" w:sz="4" w:space="0" w:color="auto"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
          '<w:right w:val="single" w:sz="4" w:space="0" w:color="auto"/><w:insideH w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
          '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="auto"/></w:tblBorders>'
          '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>')

def mono_run(text, color):
    return ('<w:r><w:rPr><w:rFonts w:ascii="Consolas" w:eastAsia="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>'
            f'<w:color w:val="{color}"/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr>'
            f'<w:t xml:space="preserve">{esc(text)}</w:t></w:r>')

def block(lines_runs, fill):
    ps = ""
    for runs in lines_runs:
        ps += '<w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>' + "".join(runs) + '</w:p>'
    return (f'<w:tbl>{TBL_PR}<w:tblGrid><w:gridCol w:w="9026"/></w:tblGrid><w:tr><w:tc>'
            + CELL_PR.replace("{fill}", fill) + ps + '</w:tc></w:tr></w:tbl>' + gap())

DEF = "D4D4D4"
CTRL = {"if", "elif", "else", "for", "while", "return", "import", "from", "as", "in", "break", "continue", "try", "except", "with", "pass"}
MODULES = {"np", "plt", "shapefile"}

def code_block(src):
    src = src.rstrip("\n") + "\n"
    lines = src.split("\n")[:-1]
    colors = [[DEF] * len(l) for l in lines]
    try:
        toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
        for i, tk in enumerate(toks):
            col = None
            if tk.type == tokenize.COMMENT: col = "6A9955"
            elif tk.type == tokenize.STRING or tk.type in (getattr(tokenize, "FSTRING_START", -1), getattr(tokenize, "FSTRING_MIDDLE", -1), getattr(tokenize, "FSTRING_END", -1)): col = "CE9178"
            elif tk.type == tokenize.NUMBER: col = "B5CEA8"
            elif tk.type == tokenize.NAME:
                nxt = toks[i + 1].string if i + 1 < len(toks) else ""
                if tk.string in CTRL: col = "C586C0"
                elif keyword.iskeyword(tk.string): col = "569CD6"
                elif tk.string in MODULES: col = "4EC9B0"
                elif nxt == "(": col = "DCDCAA"
                else: col = "9CDCFE"
            if col and tk.start[0] == tk.end[0]:
                r = tk.start[0] - 1
                for c in range(tk.start[1], tk.end[1]):
                    colors[r][c] = col
            elif col:
                for r in range(tk.start[0] - 1, tk.end[0]):
                    c0 = tk.start[1] if r == tk.start[0] - 1 else 0
                    c1 = tk.end[1] if r == tk.end[0] - 1 else len(lines[r])
                    for c in range(c0, c1): colors[r][c] = col
    except Exception as e:
        print("tokenize fail:", e)
    out = []
    for l, cl in zip(lines, colors):
        runs, cur, buf = [], None, ""
        for ch, c in zip(l, cl):
            if c != cur and buf:
                runs.append(mono_run(buf, cur)); buf = ""
            cur = c; buf += ch
        if buf: runs.append(mono_run(buf, cur))
        if not runs: runs = [mono_run("", DEF)]
        out.append(runs)
    return block(out, "1E1E1E")

def output_block(text):
    return block([[mono_run(l, "1F1F1F")] for l in text.rstrip("\n").split("\n")], "F2F2F2")

def code_lines(fname, a, b):
    lines = open(os.path.join(PROJ, fname), encoding="utf8").read().split("\n")
    return "\n".join(lines[a - 1:b])

# ---------------- data tables ----------------
def data_table(headers, rows, widths):
    tot = sum(widths)
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    def cell(t, w, head):
        fill = '<w:shd w:val="clear" w:color="auto" w:fill="D9E2F3"/>' if head else ""
        b = "<w:b/><w:bCs/>" if head else ""
        return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/><w:tcBorders>'
                '<w:top w:val="single" w:sz="4" w:space="0" w:color="808080"/><w:left w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
                '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="808080"/><w:right w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
                f'</w:tcBorders>{fill}<w:tcMar><w:top w:w="60" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
                '<w:bottom w:w="60" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tcMar><w:vAlign w:val="center"/></w:tcPr>'
                '<w:p><w:pPr><w:spacing w:after="0"/><w:jc w:val="center"/></w:pPr>'
                f'<w:r><w:rPr>{b}<w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr><w:t xml:space="preserve">{esc(str(t))}</w:t></w:r></w:p></w:tc>')
    x = (f'<w:tbl><w:tblPr><w:tblW w:w="{tot}" w:type="dxa"/><w:jc w:val="center"/>'
         '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>'
         f'<w:tblGrid>{grid}</w:tblGrid>')
    x += '<w:tr><w:trPr><w:tblHeader/></w:trPr>' + "".join(cell(h, w, True) for h, w in zip(headers, widths)) + '</w:tr>'
    for r in rows:
        x += '<w:tr><w:trPr><w:cantSplit/></w:trPr>' + "".join(cell(c, w, False) for c, w in zip(r, widths)) + '</w:tr>'
    return x + '</w:tbl>' + gap()

# ---------------- images ----------------
images = []   # (rid, target)
def image(path, width_in):
    with open(path, "rb") as f:
        head = f.read(24)
    w, h = struct.unpack(">II", head[16:24])
    cx = int(width_in * 914400); cy = int(cx * h / w)
    rid = f"rIdImg{len(images) + 1}"
    target = f"media/ataskaita{len(images) + 1}.png"
    images.append((rid, target, path))
    did = 100 + len(images)
    return ('<w:p><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="60"/><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:noProof/></w:rPr>'
            f'<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:effectExtent l="0" t="0" r="0" b="0"/><wp:docPr id="{did}" name="Paveikslelis {did}"/>'
            '<wp:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr>'
            '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr>'
            f'<pic:cNvPr id="0" name="ataskaita{len(images)}.png"/><pic:cNvPicPr><a:picLocks noChangeAspect="1" noChangeArrowheads="1"/></pic:cNvPicPr></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr bwMode="auto"><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')

# ---------------- content ----------------
def out(n):
    # paleidzia dalisN.py ir grazina jo konsoles isvesti (grafikai persaugomi)
    env = dict(os.environ, MPLBACKEND="Agg")
    r = subprocess.run([sys.executable, f"dalis{n}.py"], cwd=PROJ, env=env,
                       capture_output=True, text=True, encoding="utf8")
    return r.stdout

OUTS = {n: out(n) for n in (1, 2, 3, 4)}
B = []
add = B.append

# ===== 1 =====
add(heading(1, "1. Uždavinys ir lygčių sistemos sudarymas"))
add(heading(2, "1.1. Užduotis"))
add(para("Variantas Nr. 22 (uždavinys variantams 21–30). m masės sviedinys iššaunamas vertikaliai į viršų pradiniu greičiu v₀ iš aukščio h₀. Žinoma, kad oro pasipriešinimas proporcingas sviedinio greičio kvadratui, o proporcingumo koeficientas lygus k₁, kai sviedinys kyla, ir k₂, kai sviedinys leidžiasi. Kokį maksimalų aukštį ir kada pasieks sviedinys? Kada sviedinys nusileis ant žemės?"))
add(caption_tbl(1, "Uždavinio duomenys (22 variantas)"))
add(data_table(["m, kg", "v₀, m/s", "h₀, m", "k₁, kg/m", "k₂, kg/m"],
               [["10", "100", "30", "0,05", "0,01"]],
               [1805, 1805, 1805, 1805, 1806]))
add(para("Bendroji sąlyga: 1) sudaryti diferencialinių lygčių sistemą ir paaiškinti jos sudarymą; 2) išspręsti ją Eulerio ir IV eilės Rungės ir Kutos (RK4) metodais; 3) keičiant žingsnį įsitikinti, kad gautas tikslus sprendinys, atsakyti į uždavinio klausimus, tuo pačiu metodu su skirtingais žingsniais gautus sprendinius pavaizduoti viename grafike ir palyginti metodus tikslumo prasme; 4) nustatyti didžiausią žingsnį, su kuriuo metodas išlieka stabilus, sprendinius pavaizduoti viename grafike ir palyginti metodus stabilumo prasme; 5) patikrinti sprendinį su scipy.integrate.solve_ivp, visus sprendinius pateikiant tame pačiame grafike. Naudojamas laisvojo kritimo pagreitis g = 9,8 m/s²."))
add(heading(2, "1.2. Lygčių sistemos sudarymas"))
add(para("Koordinačių ašis nukreipiama vertikaliai į viršų, jos pradžia – žemės paviršiuje. Teigiamas greitis reiškia kilimą, neigiamas – leidimąsi. Taikomas antrasis Niutono dėsnis m·d²h/dt² = ΣF. Sviedinį veikia dvi jėgos:"))
add(para("sunkio jėga −m·g, visada nukreipta žemyn;", bold_prefix="• "))
add(para("oro pasipriešinimo jėga, kurios dydis k·v², o kryptis visada priešinga judėjimo krypčiai. Abu atvejus apjungia užrašas −k·v·|v|: kai v > 0 (kyla), jėga neigiama ir k = k₁; kai v ≤ 0 (leidžiasi), jėga teigiama ir k = k₂.", bold_prefix="• "))
add(para("Gaunama antros eilės lygtis aukščiui. Įvedus greitį v = dh/dt kaip atskirą kintamąjį, ji pakeičiama dviejų pirmos eilės lygčių sistema:"))
add(formula("dh/dt = v"))
add(formula("dv/dt = −g − k·v·|v| / m,    k = k₁, kai v > 0;   k = k₂, kai v ≤ 0"))
add(formula("h(0) = h₀ = 30 m,   v(0) = v₀ = 100 m/s"))
add(gap())
add(para("Sistema užrašoma vektoriumi X = [h, v]ᵀ: dX/dt = F(X). Kai v = 0, abi pasipriešinimo išraiškos lygios nuliui, todėl dešinioji pusė keičiant koeficientą nešokinėja. Skaičiavimas stabdomas, kai sviedinys pasiekia žemę (h ≤ 0). Aukščiausias taškas pasiekiamas, kai greitis tampa lygus nuliui (keičia ženklą iš teigiamo į neigiamą), nusileidimas – kai aukštis tampa lygus nuliui."))
add(para("Krentant greitis artėja prie ribinio greičio, kai sunkio jėga lygi pasipriešinimo jėgai: m·g = k₂·v², v_rib = √(m·g/k₂) = 98,99 m/s. Kylant pradžioje pasipriešinimo sukeltas lėtėjimas k₁·v₀²/m = 50 m/s² yra 5 kartus didesnis už g."))
add(heading(2, "1.3. Uždavinio duomenys ir dešinioji pusė programoje"))
add(para("Bendra visoms dalims programos dalis yra faile modelis.py. Funkcija f grąžina išvestines [dh/dt, dv/dt]; pasipriešinimo koeficientas parenkamas pagal greičio ženklą."))
add(code_block(code_lines("modelis.py", 1, 28)))

# ===== 2 =====
add(heading(1, "2. Sprendimas Eulerio ir RK4 metodais"))
add(heading(2, "2.1. Eulerio metodas"))
add(para("Skaitiškai sprendžiant PDL, sprendinys apskaičiuojamas diskrečiais laiko momentais tₙ = n·Δt. Eulerio metodas – paprasčiausias: daroma prielaida, kad per visą žingsnį išvestinė lygi jos reikšmei žingsnio pradžioje (atkirsta Teiloro eilutė iki pirmosios išvestinės):"))
add(formula("Xₙ₊₁ = Xₙ + Δt·F(Xₙ),   n = 0, 1, 2, …"))
add(gap())
add(para("Čia Xₙ – žinomas sprendinys (aukštis ir greitis) momentu tₙ, Δt – žingsnis, F – dešinioji pusė. Metodas yra pirmos tikslumo eilės: lokalioji paklaida proporcinga Δt², o globalioji – Δt. Kai po žingsnio aukštis tampa neteigiamas, skaičiavimas nutraukiamas (parametras iki_zemes; stabilumo tyrime jis išjungiamas)."))
add(code_block(code_lines("modelis.py", 31, 42)))
add(heading(2, "2.2. IV eilės Rungės ir Kutos metodas"))
add(para("RK4 yra prognozės ir korekcijos metodas: kiekviename žingsnyje dešinioji pusė apskaičiuojama keturis kartus ir imamas svertinis išvestinių vidurkis. Žingsnis susideda iš keturių požingsnių:"))
add(formula("1) X* = Xₙ + Δt/2 · F(Xₙ)                           (Eulerio metodas, prognozė)"))
add(formula("2) X** = Xₙ + Δt/2 · F(X*)                          (atgalinis Eulerio, korekcija)"))
add(formula("3) X*** = Xₙ + Δt · F(X**)                           (vidurinio taško, prognozė)"))
add(formula("4) Xₙ₊₁ = Xₙ + Δt/6 · [F(Xₙ) + 2F(X*) + 2F(X**) + F(X***)]   (Simpsono, korekcija)"))
add(gap())
add(para("Metodo rezultatas sutampa su tikslaus sprendinio Teiloro eilute iki nario su Δt⁴, todėl RK4 yra ketvirtos tikslumo eilės. Programoje tarpiniai įverčiai X*, X**, X*** pažymėti Xz, Xzz, Xzzz."))
add(code_block(code_lines("modelis.py", 45, 58)))
add(heading(2, "2.3. Aukščiausio taško ir nusileidimo radimas"))
add(para("Ieškoma pirmo intervalo [tᵢ; tᵢ₊₁], kuriame dydis y pakeičia ženklą (yᵢ > 0, yᵢ₊₁ ≤ 0). Nulio momentas randamas tiesine interpoliacija:"))
add(formula("t* = tᵢ + yᵢ·(tᵢ₊₁ − tᵢ) / (yᵢ − yᵢ₊₁)"))
add(gap())
add(para("Viršūnės laikas randamas iš greičio (y = v), nusileidimo laikas – iš aukščio (y = h). Maksimalus aukštis apskaičiuojamas pridedant aukščio prieaugį nuo tᵢ iki t*: greitis šiame intervale tiesiškai mažėja nuo vᵢ iki 0, todėl prieaugis lygus trikampio plotui:"))
add(formula("h_max = hᵢ + vᵢ·(t* − tᵢ) / 2"))
add(gap())
add(para("Nusileidimo greitis gaunamas tiesiškai interpoliuojant v momentu t*."))
add(code_block(code_lines("modelis.py", 61, 81)))
add(heading(2, "2.4. Sprendimo programa"))
add(para("Programa dalis1.py išsprendžia uždavinį abiem metodais (Eulerio – žingsniu 0,0005 s, RK4 – 0,1 s; tokių žingsnių pakankamumas pagrįstas 3 skyriuje) ir atsako į uždavinio klausimus."))
add(code_block(code_lines("dalis1.py", 1, 24)))
add(heading(2, "2.5. Rezultatai"))
add(output_block(OUTS[1]))
add(image(os.path.join(PROJ, "dalis1.png"), 6.4))
add(caption_fig(1, "Sviedinio aukščio (kairėje) ir greičio (dešinėje) kitimas: Eulerio (linija) ir RK4 (taškai) sprendiniai"))
add(caption_tbl(2, "Atsakymai į uždavinio klausimus (RK4, Δt = 0,1 s)"))
add(data_table(["Dydis", "Reikšmė"],
               [["Maksimalus aukštis", "210,86 m"],
                ["Maksimalaus aukščio pasiekimo laikas", "5,213 s"],
                ["Nusileidimo laikas", "12,006 s"],
                ["Greitis nusileidus", "−58,07 m/s"]],
               [5000, 3000]))
add(para("Sviedinys kyla 5,213 s ir pakyla iki 210,86 m, t. y. 180,86 m virš paleidimo taško. Be oro pasipriešinimo jis pakiltų iki 30 + v₀²/(2g) ≈ 540 m, todėl pasipriešinimas kylant (k₁ = 0,05 kg/m) aukštį sumažina daugiau nei 2,5 karto. Leidimasis trunka ilgiau – 6,79 s – nes krentant sviedinys įsibėgėja tik iki 58,07 m/s, o kildamas startavo 100 m/s greičiu. Ribinio greičio (98,99 m/s) sviedinys nepasiekia, nes nusileidžia anksčiau. Ant žemės sviedinys nusileidžia po 12,006 s."))

# ===== 3 =====
add(heading(1, "3. Tikslumo tyrimas"))
add(heading(2, "3.1. Metodas"))
add(para("Tikslaus (analitinio) sprendinio nėra, todėl tikslumas tikrinamas lyginant sprendinius, gautus tuo pačiu metodu su žingsniu Δt ir dvigubai mažesniu žingsniu Δt/2. Jei didžiausias aukščio ir greičio skirtumas tuose pačiuose laiko momentuose neviršija leistinos paklaidos (pasirinkta 0,01 m ir 0,01 m/s), sprendinys laikomas tiksliu – tolesnis žingsnio mažinimas rezultato reikšmingai nebepakeistų."))
add(para("Metodo tikslumo eilė p rodo, kaip mažėja paklaida mažinant žingsnį: paklaida ~ Δtᵖ. Sumažinus žingsnį 2 kartus, Eulerio metodo (p = 1) paklaida turėtų sumažėti apie 2 kartus, o RK4 (p = 4) – apie 2⁴ = 16 kartų. Kad aukštis ir greitis tilptų viename grafike, greičiui naudojama antra (dešinioji) y ašis."))
add(code_block(code_lines("dalis2.py", 1, 47)))
add(heading(2, "3.2. Rezultatai"))
add(output_block(OUTS[2]))
add(image(os.path.join(PROJ, "dalis2.png"), 6.6))
add(caption_fig(2, "Eulerio (kairėje) ir RK4 (dešinėje) sprendiniai su skirtingais žingsniais: aukštis (ištisinės linijos, kairioji ašis) ir greitis (punktyrinės linijos, dešinioji ašis)"))
add(caption_tbl(3, "Metodų palyginimas tikslumo prasme"))
add(data_table(["Metodas", "Δt, s", "h_max, m", "t_virš, s", "t_žemė, s", "max|X(Δt) − X(Δt/2)|"],
               [["Eulerio", "0,5", "209,16", "4,708", "11,700", "10,40"],
                ["Eulerio", "0,1", "210,90", "5,121", "11,958", "1,423"],
                ["Eulerio", "0,01", "210,87", "5,204", "12,002", "0,132"],
                ["Eulerio", "0,001", "210,86", "5,212", "12,006", "0,0131"],
                ["Eulerio", "0,0005", "210,86", "5,213", "12,006", "0,0065"],
                ["RK4", "2", "199,01", "5,066", "11,601", "20,58"],
                ["RK4", "1", "210,39", "5,211", "11,995", "0,607"],
                ["RK4", "0,5", "210,84", "5,213", "12,006", "0,0238"],
                ["RK4", "0,25", "210,86", "5,213", "12,006", "0,00098"],
                ["RK4", "0,1", "210,86", "5,213", "12,006", "0,000026"]],
               [1300, 1100, 1400, 1400, 1400, 2426]))
add(para("Eulerio metodu, sumažinus žingsnį 2 kartus (0,001 → 0,0005), skirtumas sumažėja 2 kartus (0,0131 → 0,0065), o RK4 metodu – apie 25 kartus (1 → 0,5 → 0,25: 0,607 → 0,0238 → 0,00098), kaip ir numato tikslumo eilės. Eulerio metodui 0,01 tikslumas pasiekiamas tik su Δt = 0,0005 s (apie 24 000 žingsnių), o RK4 – jau su Δt = 0,25 s (49 žingsniai, apie 200 dešiniosios pusės skaičiavimų). Dideli Eulerio žingsniai ypač iškraipo viršūnės laiką (su Δt = 0,5 s – 4,708 s vietoj 5,213 s), nes visą žingsnį naudojamas pradžios pasipriešinimas, kuris kylant yra didžiausias."))

# ===== 4 =====
add(heading(1, "4. Stabilumo tyrimas"))
add(heading(2, "4.1. Metodas"))
add(para("Metodas stabilus, jei kiekviename žingsnyje padaryta paklaida neauga, atliekant vis naujus žingsnius. Stabilumas tiriamas su tiesine lygtimi dy/dt = λy (λ < 0). Vieno žingsnio metu skaitinis sprendinys padauginamas iš stiprinimo koeficiento E; kai |E| > 1, paklaidos auga ir sprendinys švytuoja didėjančia amplitude:"))
add(formula("Eulerio:  E = 1 + λΔt,   |E| ≤ 1  ⇒  |λ|·Δt ≤ 2"))
add(formula("RK4:  E = 1 + λΔt + (λΔt)²/2 + (λΔt)³/6 + (λΔt)⁴/24,   |E| ≤ 1  ⇒  |λ|·Δt ≤ 2,785"))
add(gap())
add(para("Sprendžiama lygtis netiesinė. Ją tiesinant (greičio lygties išvestinė pagal v), gaunama λ = −2k|v|/m. Kylant pradžioje (v = 100 m/s, k = k₁) |λ| = 1,0 s⁻¹, todėl Eulerio Δt < 2 s, RK4 Δt < 2,785 s. Leidžiantis ribiniu greičiu (k = k₂) |λ| = 0,198 s⁻¹, todėl Eulerio Δt < 10,1 s, RK4 Δt < 14,1 s."))
add(para("Visas skrydis trunka tik apie 12 s, todėl su kelių sekundžių žingsniais atliekami vos keli žingsniai ir paklaidų augimo nesimato. Todėl stabilumas tiriamas ilgesniame, 60 s intervale, neįvertinant žemės (sviedinys tarsi krenta toliau ir artėja prie ribinio greičio). Žingsnis didinamas po 0,1 s. Sprendinys laikomas nestabiliu, jei atsiranda perpildymas (begalinės reikšmės) arba greičio modulis viršija 10·v₀ – tikrasis greitis niekada neviršija v₀."))
add(code_block(code_lines("dalis3.py", 1, 66)))
add(heading(2, "4.2. Rezultatai"))
add(output_block(OUTS[3]))
add(image(os.path.join(PROJ, "dalis3.png"), 6.4))
add(caption_fig(3, "Eulerio (kairėje) ir RK4 (dešinėje) greičio sprendiniai, didinant žingsnį iki stabilumo ribos (60 s, žemė neįvertinama)"))
add(caption_tbl(4, "Metodų palyginimas stabilumo prasme"))
add(data_table(["Metodas", "Teorinis įvertis (kyla / leidžiasi), s", "Didžiausias stabilus Δt, s", "Nestabilus nuo Δt, s"],
               [["Eulerio", "2,0 / 10,1", "6,0", "6,1"], ["RK4", "2,8 / 14,1", "7,3", "7,4"]],
               [1500, 3300, 2400, 1826]))
add(para("Eulerio metodas stabilus iki Δt = 6,0 s; su Δt = 6,1 s greitis švytuoja aplink ribinį vis didėjančia amplitude ir sprendinys „sprogsta“. RK4 metodas stabilus iki Δt = 7,3 s, t. y. jo stabilumo sritis platesnė. Eksperimentinės ribos yra tarp kylančios ir besileidžiančios fazės teorinių įverčių: didelė |λ| būna tik trumpai skrydžio pradžioje, o greitis greitai sumažėja. Su Δt nuo 2 iki 6 s Eulerio sprendinys pirmuosiuose žingsniuose stipriai švytuoja (pvz., su Δt = 6 s greitis pasiekia −259 m/s), bet svyravimai slopsta – sprendinys stabilus, tačiau visiškai netikslus. Šiame uždavinyje stabilumas nėra ribojantis veiksnys: tikslumui reikalingi žingsniai (0,0005 s ir 0,25 s) yra daug mažesni už stabilumo ribas."))

# ===== 5 =====
add(heading(1, "5. Patikrinimas su solve_ivp"))
add(heading(2, "5.1. Metodas"))
add(para("Sprendinys tikrinamas Python bibliotekos scipy funkcija scipy.integrate.solve_ivp (MATLAB ode45 analogas), kuri naudoja Rungės ir Kutos metodą su automatiškai parenkamu žingsniu ir paklaidos kontrole (rtol = atol = 10⁻¹⁰). Nusileidimo momentą solve_ivp randa pati, naudodama įvykio funkciją zeme(t, X) = h: kai ji tampa lygi nuliui, skaičiavimas sustabdomas (terminal = True)."))
add(code_block(code_lines("dalis4.py", 1, 46)))
add(heading(2, "5.2. Rezultatai"))
add(output_block(OUTS[4]))
add(image(os.path.join(PROJ, "dalis4.png"), 6.4))
add(caption_fig(4, "Eulerio, RK4 ir solve_ivp sprendiniai tame pačiame grafike: aukštis (kairėje) ir greitis (dešinėje)"))
add(para("Visi trys sprendiniai grafike sutampa. RK4 su Δt = 0,1 s nuo solve_ivp skiriasi daugiausia 0,00003, maksimalus aukštis (210,8623 m) ir jo pasiekimo laikas (5,2133 s) sutampa visais pateiktais skaitmenimis, nusileidimo laikas skiriasi 0,0001 s. Eulerio metodas net su 200 kartų mažesniu žingsniu (0,0005 s) skiriasi 0,013."))

# ===== 6 =====
add(heading(1, "6. Išvados"))
concl = [
 "Remiantis antruoju Niutono dėsniu, sudaryta dviejų pirmos eilės PDL sistema sviedinio aukščiui ir greičiui. Oro pasipriešinimas užrašytas −k·v·|v|, kad jėga visada būtų priešinga judėjimo krypčiai, o koeficientas k parenkamas pagal greičio ženklą (k₁ – kylant, k₂ – leidžiantis).",
 "Sviedinys maksimalų 210,86 m aukštį pasiekia po 5,213 s ir nusileidžia ant žemės po 12,006 s, 58,07 m/s greičiu. Oro pasipriešinimas maksimalų aukštį sumažina daugiau nei 2,5 karto (be jo būtų apie 540 m).",
 "Tikslumo prasme RK4 metodas gerokai pranašesnis: 0,01 tikslumui RK4 pakanka Δt = 0,25 s, o Eulerio metodui reikia Δt = 0,0005 s, t. y. 500 kartų mažesnio žingsnio. Sumažinus žingsnį 2 kartus, Eulerio paklaida sumažėjo 2 kartus, RK4 – apie 25 kartus, kaip ir numato 1-a ir 4-a tikslumo eilės.",
 "Stabilumo prasme (60 s intervale) Eulerio metodas stabilus iki Δt = 6,0 s, RK4 – iki Δt = 7,3 s. Ribos yra tarp tiesinės lygties teorinių įverčių kylant (2 s ir 2,8 s) ir leidžiantis (10 s ir 14 s), nes lygtis netiesinė ir |λ| kinta kartu su greičiu. Stabilus sprendinys nebūtinai tikslus: su dideliais žingsniais sprendinys nesprogsta, bet stipriai iškraipomas.",
 "Šiame uždavinyje lemiamas yra tikslumas, o ne stabilumas: tikslumui reikalingi žingsniai daug mažesni už stabilumo ribas.",
 "Sprendinys patikrintas su scipy.integrate.solve_ivp: RK4 (Δt = 0,1 s) sprendinys nuo jo skiriasi mažiau nei 0,0001, maksimalus aukštis ir jo pasiekimo laikas sutampa 4 skaitmenų po kablelio tikslumu.",
]
for k, c in enumerate(concl, 1):
    add(para(c, bold_prefix=f"{k}. "))

# ===== Priedas =====
add(heading(1, "Priedas. Programų aprašymas"))
add(para("Programos parašytos Python 3 kalba, naudojamos bibliotekos numpy, matplotlib ir scipy. Bendra dalis (uždavinio duomenys, dešinioji pusė, Eulerio ir RK4 metodai, viršūnės ir nusileidimo paieška) yra faile modelis.py, kurį importuoja visos kitos programos. Programos paleidžiamos iš projekto aplanko, pvz.: .venv\\Scripts\\python dalis1.py (arba VS Code „Run Python File“). Kiekviena programa išveda rezultatus į konsolę, išsaugo grafikus PNG formatu ir atidaro juos ekrane."))
add(caption_tbl(5, "Programų failai"))
add(data_table(["Failas", "Paskirtis", "Įvestis", "Išvestis"],
               [["modelis.py", "duomenys, PDL dešinioji pusė, Eulerio ir RK4 metodai, viršūnės ir nusileidimo paieška", "–", "funkcijos kitoms programoms"],
                ["dalis1.py", "sprendimas abiem metodais, atsakymai į klausimus", "dt_eul, dt_rk", "h_max, laikai, nusileidimo greitis, dalis1.png"],
                ["dalis2.py", "tikslumo tyrimas", "žingsnių sąrašai, leistina", "lentelė, dalis2.png"],
                ["dalis3.py", "stabilumo tyrimas", "t_stab, žingsnių sąrašai", "teorinis įvertis, stabilumo ribos, dalis3.png"],
                ["dalis4.py", "palyginimas su solve_ivp", "dt_eul, dt_rk", "rezultatai, skirtumai, dalis4.png"]],
               [1400, 3100, 2000, 2526]))
add(para("Uždavinio duomenys (m, v₀, h₀, k₁, k₂, g) ir ilgiausias skaičiavimo laikas tmax keičiami modelis.py pradžioje. Kitų programų parametrai (žingsniai, leistina paklaida, stabilumo tyrimo laikas, tiriamų žingsnių sąrašai) – atitinkamų failų pradžioje."))

body = "".join(B)

# ---------------- assemble ----------------
title = "".join(items[0:11]).replace("Laboratorinis darbas 2", "Laboratorinis darbas 4")
title = title.replace("P170B115 Skaitiniai metodai ir algoritmai", "P170B115 Skaitiniai metodai ir algoritmai")
toc_head = items[11]
sect = items[-1]
assert sect.startswith("<w:sectPr"), sect[:40]

doc_src = open(os.path.join(TPL, "word", "document.xml"), encoding="utf8").read()
pre = doc_src[:doc_src.index("<w:body>") + len("<w:body>")]
post = doc_src[doc_src.index("</w:body>"):]
new_doc = pre + title + toc_head + toc_xml() + body + sect + post

if os.path.exists(OUTDIR): shutil.rmtree(OUTDIR)
shutil.copytree(TPL, OUTDIR)
open(os.path.join(OUTDIR, "word", "document.xml"), "w", encoding="utf8").write(new_doc)

# media + relationships
for f in os.listdir(os.path.join(OUTDIR, "word", "media")):
    if f != "image1.png": os.remove(os.path.join(OUTDIR, "word", "media", f))
rels_p = os.path.join(OUTDIR, "word", "_rels", "document.xml.rels")
rels = open(rels_p, encoding="utf8").read()
rels = re.sub(r'<Relationship Id="rId(8|9|10|11|12|13)" [^>]*/>', "", rels)
for rid, target, path in images:
    shutil.copy(path, os.path.join(OUTDIR, "word", target))
    rels = rels.replace("</Relationships>",
        f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{target}"/></Relationships>')
open(rels_p, "w", encoding="utf8").write(rels)

# ask Word to refresh TOC page numbers on open
st_p = os.path.join(OUTDIR, "word", "settings.xml")
st = open(st_p, encoding="utf8").read()
if False:
    st = re.sub(r"(<w:settings[^>]*>)", r'\1<w:updateFields w:val="true"/>', st, count=1)
open(st_p, "w", encoding="utf8").write(st)

# docProps title tweak
cp = os.path.join(OUTDIR, "docProps", "core.xml")
if os.path.exists(cp):
    c = open(cp, encoding="utf8").read()
    c = re.sub(r"<dc:title>.*?</dc:title>", "<dc:title>Laboratorinis darbas 4</dc:title>", c)
    open(cp, "w", encoding="utf8").write(c)

os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
if os.path.exists(OUTFILE): os.remove(OUTFILE)
with zipfile.ZipFile(OUTFILE, "w", zipfile.ZIP_DEFLATED) as z:
    # [Content_Types].xml first
    z.write(os.path.join(OUTDIR, "[Content_Types].xml"), "[Content_Types].xml")
    for root, dirs, files in os.walk(OUTDIR):
        for f in files:
            full = os.path.join(root, f)
            arc = os.path.relpath(full, OUTDIR).replace("\\", "/")
            if arc == "[Content_Types].xml": continue
            z.write(full, arc)
print("OK", OUTFILE, len(images), "images,", len(toc), "headings")

shutil.rmtree(WORK, ignore_errors=True)
