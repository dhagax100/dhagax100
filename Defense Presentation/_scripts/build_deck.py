"""Build the MSc defense deck (python-pptx). Re-run after every change."""
import os, re, sys, shutil, tempfile
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WORK = os.path.join(ROOT, "_work")
MEDIA = os.path.join(WORK, "docx", "word", "media")
EQ = os.path.join(WORK, "eq")
GRID = os.path.join(WORK, "grids")
EXTRA = os.path.join(WORK, "extra")
os.makedirs(GRID, exist_ok=True)
OUTNAME = "MSc Defense - Nuradin Abdukadir Ahmed"

FONT = "Times New Roman"
NAVY = RGBColor(0x1F, 0x38, 0x64)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TINT = RGBColor(0xDC, 0xE6, 0xF2)
TINT2 = RGBColor(0xFD, 0xEB, 0xD8)
ORANGE = RGBColor(0xC0, 0x50, 0x00)
ROWALT = RGBColor(0xF2, 0xF5, 0xFA)
HILITE = RGBColor(0xFF, 0xF2, 0xCC)

SW, SH = 13.333, 7.5
TOP = 1.12          # content top (in)
BOT = 7.0           # content bottom (in)
LM, RM = 0.45, 12.88

FOOT_TITLE = "PTSC Receiver with Hollow Twisted Square Promoter and Hybrid Nanofluids"
AUTHOR = "Nuradin Abdukadir Ahmed"

prs = Presentation()
prs.slide_width = Inches(SW)
prs.slide_height = Inches(SH)
BLANK = prs.slide_layouts[6]

SLIDES = []   # (slide, kind) kind in main/divider/backup


def m(name):
    return os.path.join(MEDIA, name)


# ---------------------------------------------------------------- text
TOKEN = re.compile(r"(_\{[^}]*\}|\^\{[^}]*\}|\$[^$]*\$|\*\*)")


def add_runs(p, text, size, bold=False, color=DARK, italic=False):
    bstate = bold
    for part in TOKEN.split(text):
        if not part:
            continue
        if part == "**":
            bstate = not bstate
            continue
        base = None
        it, bd = italic, bstate
        if part.startswith("_{"):
            part, base = part[2:-1], "-25000"
        elif part.startswith("^{"):
            part, base = part[2:-1], "30000"
        elif part.startswith("$"):
            part, it = part[1:-1], True
        # italic single letters inside sub/sup marked with '~'
        r = p.add_run()
        r.text = part
        f = r.font
        f.name = FONT
        f.size = Pt(size)
        f.bold = bd
        f.italic = it
        f.color.rgb = color
        rPr = r._r.get_or_add_rPr()
        for tag in ("a:latin", "a:cs", "a:ea"):
            el = rPr.find(qn(tag))
            if el is None:
                el = etree.SubElement(rPr, qn(tag))
            el.set("typeface", FONT)
        if base:
            rPr.set("baseline", base)


def text(slide, x, y, w, h, paras, size=18, color=DARK, bold=False, align=PP_ALIGN.LEFT,
         bullet=False, anchor=MSO_ANCHOR.TOP, spacing=6, italic=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = anchor
    if isinstance(paras, str):
        paras = [paras]
    for i, t in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(spacing)
        b = bullet
        if isinstance(t, tuple):
            t, b = t
        if b:
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(Emu(Inches(0.28))))
            pPr.set("indent", str(-Emu(Inches(0.24))))
            bu = etree.SubElement(pPr, qn("a:buFont"))
            bu.set("typeface", "Arial")
            bc = etree.SubElement(pPr, qn("a:buChar"))
            bc.set("char", "▪")
        add_runs(p, t, size, bold=bold, color=color, italic=italic)
    return tb


def box(slide, x, y, w, h, paras, size=18, fill=TINT, edge=NAVY, bold=False, align=PP_ALIGN.LEFT, bullet=False):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    shp.shadow.inherit = False
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.07), Inches(h))
    bar.fill.solid()
    bar.fill.fore_color.rgb = edge
    bar.line.fill.background()
    bar.shadow.inherit = False
    text(slide, x + 0.14, y + 0.04, w - 0.2, h - 0.08, paras, size=size, bold=bold, align=align,
         bullet=bullet, anchor=MSO_ANCHOR.MIDDLE)
    return shp


def caption(slide, x, y, w, t, size=13, h=0.3):
    return text(slide, x, y, w, h, t, size=size, align=PP_ALIGN.CENTER, spacing=0)


# ---------------------------------------------------------------- images
def place(slide, path, x, y, w, h, align="center"):
    """Fit image inside box keeping aspect; returns (x, y, w, h) actually used."""
    im = Image.open(path)
    ar = im.width / im.height
    if w / h > ar:
        hh, ww = h, h * ar
    else:
        ww, hh = w, w / ar
    xx = x + (w - ww) / 2 if align == "center" else x
    yy = y + (h - hh) / 2 if align != "top" else y
    if align == "top":
        xx = x + (w - ww) / 2
    slide.shapes.add_picture(path, Inches(xx), Inches(yy), Inches(ww), Inches(hh))
    return xx, yy, ww, hh


def eq(slide, name, x, y, scale=1.0, center_w=None, max_w=None):
    path = os.path.join(EQ, name + ".png")
    im = Image.open(path)
    if max_w:
        scale = min(scale, max_w / (im.width / 600))
    w, h = im.width / 600 * scale, im.height / 600 * scale
    if center_w:
        x = x + (center_w - w) / 2
    slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    return w, h


def row_image(names, out, height=520, legend=None, gap=24):
    """Compose contour panels side by side at equal height (no recolouring)."""
    ims = [Image.open(m(n)).convert("RGBA") for n in names]
    ims = [i.resize((int(i.width * height / i.height), height), Image.LANCZOS) for i in ims]
    if legend:
        lg = Image.open(m(legend)).convert("RGBA")
        lh = int(height * 1.05)
        lg = lg.resize((int(lg.width * lh / lg.height), lh), Image.LANCZOS)
        ims.append(lg)
    W = sum(i.width for i in ims) + gap * (len(ims) - 1)
    H = max(i.height for i in ims)
    o = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    xx = 0
    for i in ims:
        o.alpha_composite(i, (xx, (H - i.height) // 2))
        xx += i.width + gap
    p = os.path.join(GRID, out if out.endswith(".png") else out + ".png")
    o.convert("RGB").save(p)
    return p


def contour_rows(slide, rows, labels, x, y, w, h, caps):
    """rows: list of (panel names, legend). labels over the panel columns."""
    n = len(rows)
    lab_h = 0.32
    cap_h = 0.3
    each = (h - lab_h - n * cap_h) / n
    paths = [row_image(r[0], f"{r[2]}.png", legend=r[1]) for r in rows]
    yy = y + lab_h
    first = None
    for i, pth in enumerate(paths):
        bx = place(slide, pth, x, yy, w, each)
        if first is None:
            first = bx
        caption(slide, bx[0], bx[1] + bx[3], bx[2], caps[i])
        yy += each + cap_h
    # column labels over the panels of the first row
    im = Image.open(paths[0])
    npan = len(rows[0][0])
    scale = first[2] / im.width
    ims = [Image.open(m(nm)) for nm in rows[0][0]]
    ws = [int(i.width * 520 / i.height) for i in ims]
    cx = first[0]
    for k, lab in enumerate(labels):
        pw = ws[k] * scale
        text(slide, cx - 0.3, y, pw + 0.6, lab_h, lab, size=15, bold=True, align=PP_ALIGN.CENTER, spacing=0)
        cx += (ws[k] + 24) * scale


def table(slide, x, y, w, rows, colw=None, size=15, header=True, hl_row=None, rowh=0.36, align_first_left=True):
    nr, nc = len(rows), len(rows[0])
    shp = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(rowh * nr))
    tbl = shp.table
    tblPr = tbl._tbl.tblPr
    tblPr.set("bandRow", "0")
    tblPr.set("firstRow", "0")
    style = tblPr.find(qn("a:tableStyleId"))
    if style is not None:
        style.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # no style, table grid
    if colw:
        for i, cw in enumerate(colw):
            tbl.columns[i].width = Inches(cw)
    for r in range(nr):
        tbl.rows[r].height = Inches(rowh)
        for c in range(nc):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.06)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if (c == 0 and align_first_left) else PP_ALIGN.CENTER
            is_h = header and r == 0
            add_runs(p, str(rows[r][c]), size, bold=is_h or (hl_row == r), color=WHITE if is_h else DARK)
            cell.fill.solid()
            if is_h:
                cell.fill.fore_color.rgb = NAVY
            elif hl_row == r:
                cell.fill.fore_color.rgb = HILITE
            else:
                cell.fill.fore_color.rgb = ROWALT if r % 2 == 0 else WHITE
    return shp


# ---------------------------------------------------------------- slide frames
def new_slide(title, kind="main"):
    s = prs.slides.add_slide(BLANK)
    SLIDES.append((s, kind))
    if kind in ("main", "backup") and title:
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.92))
        bar.fill.solid()
        bar.fill.fore_color.rgb = NAVY
        bar.line.fill.background()
        bar.shadow.inherit = False
        text(s, 0.4, 0.08, 11.3, 0.78, title, size=30, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE, spacing=0)
    return s


def divider(title):
    s = new_slide(None, kind="divider")
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3.67), Inches(4.25), Inches(6.0), Inches(0.05))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; bar.line.fill.background(); bar.shadow.inherit = False
    text(s, 0.5, 2.7, 12.33, 1.4, title, size=44, bold=True, color=NAVY, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.BOTTOM, spacing=0)
    return s


def add_footers():
    main_total = sum(1 for _, k in SLIDES if k == "main")
    n = 0
    for s, k in SLIDES:
        if k == "divider":
            continue
        n += 1
        if n == 1:
            continue  # title slide
        line = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.08), prs.slide_width, Inches(0.025))
        line.fill.solid(); line.fill.fore_color.rgb = NAVY; line.line.fill.background(); line.shadow.inherit = False
        text(s, 0.4, 7.11, 10.5, 0.34, f"{FOOT_TITLE}  |  {AUTHOR}", size=12, color=NAVY, spacing=0)
        num = f"{n} / {main_total}" if k == "main" else f"{n}"
        text(s, 11.3, 7.11, 1.63, 0.34, num, size=12, color=NAVY, align=PP_ALIGN.RIGHT, spacing=0)
    return main_total


# ================================================================== SLIDES
# 1 Title ------------------------------------------------------------
s = new_slide(None, kind="main")
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.5))
band.fill.solid(); band.fill.fore_color.rgb = NAVY; band.line.fill.background(); band.shadow.inherit = False
text(s, 0.55, 0.75, 7.6, 0.4, "MSc Thesis Defense  |  Mechanical Engineering", size=18, bold=True, color=NAVY)
text(s, 0.55, 1.25, 7.5, 2.4,
     "Numerical Investigation on the Thermal Performance of Parabolic Trough Solar Collector with Central "
     "Hollow Twisted Square Promoter and Hybrid Nanofluids", size=28, bold=True, color=NAVY, spacing=0)
text(s, 0.55, 3.85, 7.4, 0.45, "Nuradin Abdukadir Ahmed", size=24, bold=True)
text(s, 0.55, 4.45, 7.4, 1.6, [
    "**Advisor:** Dr. Hussein Mohammed",
    "**Committee:** Dr. Ali Mohammad Alshehri,  Dr. Awad Bin Saud Alquaity",
], size=18, spacing=4)
text(s, 0.55, 5.75, 7.4, 0.9, ["King Fahd University of Petroleum & Minerals", "17 December 2026, 1:00 PM"], size=18, spacing=2)
bx = place(s, m("image6.png"), 8.2, 1.15, 4.9, 4.2)
caption(s, bx[0], bx[1] + bx[3] + 0.02, bx[2], "Absorber wall temperature, smooth receiver, Re = 5,000")
bot = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(7.2), prs.slide_width, Inches(0.3))
bot.fill.solid(); bot.fill.fore_color.rgb = NAVY; bot.line.fill.background(); bot.shadow.inherit = False

# 2 Outline ----------------------------------------------------------
s = new_slide("Outline")
items = ["Background", "Research Gap and Objectives", "Methodology", "Results and Discussion",
         "Conclusions and Recommendations"]
for i, it in enumerate(items):
    y = 1.55 + i * 1.0
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(2.6), Inches(y), Inches(0.62), Inches(0.62))
    c.fill.solid(); c.fill.fore_color.rgb = NAVY; c.line.fill.background(); c.shadow.inherit = False
    text(s, 2.6, y + 0.07, 0.62, 0.5, str(i + 1), size=22, bold=True, color=WHITE, align=PP_ALIGN.CENTER, spacing=0)
    text(s, 3.45, y + 0.04, 7.5, 0.55, it, size=24, anchor=MSO_ANCHOR.MIDDLE, spacing=0)

# ------------------------------------------------------------ Background
divider("Background")

s = new_slide("Parabolic Trough Solar Collectors")
bx = place(s, os.path.join(EXTRA, "ptsc_schematic.png"), LM, 1.3, 7.6, 4.9)
caption(s, bx[0], bx[1] + bx[3] + 0.05, bx[2], "Layout and main components of a parabolic trough solar collector (Kim 2025)")
text(s, 8.35, 1.45, 4.5, 4.4, [
    "Line-focus concentrator with single-axis tracking",
    "Largest share of installed concentrating solar thermal capacity (IRENA 2015)",
    "Supplies medium- to high-temperature heat for industrial processes and power generation",
    "The receiver tube converts the concentrated flux into useful heat in the heat transfer fluid",
], size=20, bullet=True, spacing=12)

s = new_slide("Non-Uniform Heat Flux on the Absorber Tube")
bx = place(s, m("image5.png"), LM, 1.15, 6.1, 4.25)
caption(s, bx[0], bx[1] + bx[3] + 0.02, bx[2], "Local concentration ratio around the absorber circumference")
bx = place(s, m("image6.png"), 6.85, 1.25, 6.0, 4.05)
caption(s, bx[0], bx[1] + bx[3] + 0.02, bx[2], "Absorber wall temperature, smooth receiver, Re = 5,000")
box(s, LM, 5.95, RM - LM, 0.95,
    "The reflector concentrates the flux on the lower half of the tube. Weak internal convection leaves hot spots, "
    "large circumferential temperature gradients, thermal stress and higher radiative loss.", size=18)

s = new_slide("Passive Heat-Transfer Enhancement")
text(s, LM, 1.35, 6.4, 3.9, [
    "Twisted tapes, perforated plates, ribs, corrugations, wavy promoters and metal foams",
    "Swirl and secondary flow thin the thermal boundary layer and mix the near-wall fluid",
    "The same disturbance raises the friction factor; some inserts exceed $f$/$f$_{s} = 10 (Nazir 2021)",
], size=20, bullet=True, spacing=14)
box(s, 7.15, 1.4, 5.7, 3.4, [""], fill=TINT)
text(s, 7.35, 1.5, 5.3, 0.4, "Performance evaluation criterion", size=20, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
eq(s, "pec_bg", 7.35, 2.05, scale=1.05, center_w=5.3)
text(s, 7.35, 3.35, 5.3, 1.3, [
    "$Nu$, $f$: enhanced receiver;  $Nu$_{s}, $f$_{s}: smooth receiver",
    "PEC > 1: the heat-transfer gain outweighs the added pumping power",
], size=16, spacing=6)

s = new_slide("Nanofluids and Combined Enhancement")
box(s, LM, 1.35, 6.05, 3.0, [
    "**Cu–Therminol VP-1, $φ$ = 6 % (Mwesigye 2016b)**",
    "Heat-transfer coefficient: up to +32 %",
    "Thermal efficiency: +12.5 %",
    "Pressure drop: more than +100 %",
], size=19, fill=TINT)
box(s, 6.8, 1.35, 6.05, 3.0, [
    "**Wavy promoter + Fe_{2}O_{3}–GO/Syltherm 800, $φ$ = 2 % (Mohammed 2022)**",
    "Nusselt number +150.4 %;  thermal efficiency +18.51 %",
    "Exergetic efficiency +16.21 %;  entropy generation −48.27 %",
    "Friction factor +22.2 to 39.1 %;  PEC 1.24 to 2.46",
], size=19, fill=TINT2, edge=ORANGE)
box(s, LM, 4.75, RM - LM, 1.0,
    "Both routes trade heat-transfer gain against hydraulic penalty, so the passive geometry and the working fluid "
    "are evaluated together.", size=18)

# ------------------------------------------------------------ Gap
divider("Research Gap and Objectives")

s = new_slide("Research Gap")
table(s, LM, 1.3, RM - LM, [
    ["Area", "Reported so far", "Missing", "The present study"],
    ["Passive geometry", "Tapes, ribs, plates, wavy promoters",
     "Hollow twisted square promoter", "Twist pitch, size ratio and wall-thickness ratio varied one at a time"],
    ["Working fluid", "Mono nanofluids",
     "Systematic hybrid nanofluid screening", "Fe_{2}O_{3}–GO, Al_{2}O_{3}–MWCNT, Ag–MgO at $φ$ = 2 %; Ag–MgO at 0.5, 1, 2 %"],
    ["Combined approach", "One promoter with one hybrid at one loading (Mohammed 2022)",
     "Geometry–fluid interaction", "Thermal, hydraulic and second-law evaluation"],
], colw=[2.1, 3.3, 3.2, 3.83], size=16, rowh=1.0)

s = new_slide("Research Objectives")
objs = [
    "To develop the 3D CFD model to assess how the hollow twisted square promoter (HTSP) affects heat transfer and fluid "
    "dynamics in the PTSC absorber tube.",
    "To investigate the variation in twist pitch, promoter size ratio, and wall thickness ratio, together with hybrid "
    "nanofluid parameters (Fe_{2}O_{3}–GO, Al_{2}O_{3}–MWCNT, Ag–MgO at $φ$ = 0.5 %, 1.0 %, 2.0 %), across Re = 5,000–30,000 "
    "at a fixed inlet temperature of 500 K, on thermal and flow behavior.",
    "To carry out energetic and exergetic analyses, through thermal and exergetic efficiencies, entropy generation, Bejan "
    "number, and entropy generation ratio, to establish the effect of the geometric and nanofluid parameters on overall "
    "thermal-hydraulic and thermodynamic performance.",
]
for i, o in enumerate(objs):
    y = 1.3 + i * 1.88
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(LM), Inches(y + 0.15), Inches(0.6), Inches(0.6))
    c.fill.solid(); c.fill.fore_color.rgb = NAVY; c.line.fill.background(); c.shadow.inherit = False
    text(s, LM, y + 0.22, 0.6, 0.5, str(i + 1), size=22, bold=True, color=WHITE, align=PP_ALIGN.CENTER, spacing=0)
    box(s, LM + 0.85, y, RM - LM - 0.85, 1.7, o, size=19)

# ------------------------------------------------------------ Methodology
divider("Methodology")

s = new_slide("Physical Model")
bx = place(s, m("image4.jpg"), LM, 1.15, 7.3, 4.6)
caption(s, bx[0], bx[1] + bx[3] + 0.02, bx[2], "Absorber tube with the central hollow twisted square promoter: isometric, cross-section and side views")
table(s, 8.0, 1.3, 4.88, [
    ["Parameter", "Values"],
    ["Absorber $d$_{ti} / $d$_{to}", "66 / 70 mm"],
    ["Twist pitch $P$_{t}", "200, 300, 400 mm"],
    ["Size ratio $d$_{po}/$d$_{ti}", "0.15, 0.20, 0.25"],
    ["Wall ratio $t$_{p}/$d$_{po}", "0.05, 0.10, 0.15"],
    ["Promoter material", "Stainless steel"],
], colw=[2.6, 2.28], size=16, rowh=0.44)
eq(s, "twist", 8.4, 4.15, scale=0.95)
text(s, 10.3, 4.2, 2.6, 0.6, "$θ$: rotation angle (rad); $z$: axial position (m)", size=14)
box(s, 8.0, 5.05, 4.88, 1.05, "Two connected passages: the annulus around the promoter and its hollow core.", size=17)

s = new_slide("Governing Equations and Models")
y = 1.2
for nm, sc in (("mass", 0.9), ("mom", 0.9), ("energy", 0.9)):
    w, h = eq(s, nm, LM + 0.1, y, scale=sc)
    y += h + 0.12
text(s, LM, y + 0.05, 7.9, 1.6,
     "$ρ$: density (kg/m³);  $u$: mean velocity (m/s);  $P$: pressure (Pa);  $μ$, $μ$_{t}: molecular and turbulent viscosity (Pa·s);  "
     "$C$_{p}: specific heat (J/kg·K);  $k$_{f}: fluid conductivity (W/m·K);  $σ$_{h,t}: turbulent Prandtl number;  "
     "$Φ$: viscous dissipation (W/m³)", size=14, spacing=0)
box(s, 8.75, 1.3, 4.13, 4.55, [
    "Steady, incompressible RANS; finite-volume method",
    "Realizable $k$–$ε$ turbulence model, enhanced wall treatment",
    "Discrete ordinates radiation model",
    "Single-phase homogeneous nanofluid, no particle slip",
], size=18, bullet=True)
w, h = eq(s, "mut", 9.25, 6.0, scale=0.85)
text(s, 9.25 + w + 0.1, 6.05, 3.6 - w, 0.9, "$k$: TKE (m²/s²); $ε$: dissipation rate (m²/s³)", size=13)

s = new_slide("Boundary Conditions and Solar Heat-Flux Profile")
table(s, LM, 1.3, 6.3, [
    ["Boundary", "Condition"],
    ["Inlet", "Velocity from Re;  T_{in} = 500 K"],
    ["Outlet", "Pressure outlet"],
    ["Lower half", "Non-uniform solar flux"],
    ["Upper half", "Uniform flux"],
    ["Walls", "No-slip; stainless steel, $k$ = 25 W/m·K"],
    ["DNI / ambient", "1000 W/m²;  300 K"],
    ["Reynolds number", "5,000 – 30,000"],
], colw=[2.55, 3.75], size=16, rowh=0.47)
text(s, 7.1, 1.3, 5.8, 0.4, "Circumferential flux profile (Mwesigye 2014)", size=19, bold=True, color=NAVY)
eq(s, "lcr", 7.2, 1.85, scale=0.95)
text(s, 9.1, 1.95, 3.8, 0.8, "DNI: direct normal irradiance", size=15)
box(s, 7.1, 3.05, 5.78, 1.45, "Ray-tracing profile on the lower half, uniform flux above, applied through a user-defined function.", size=16)
w, h = eq(s, "flux", LM, 5.45, scale=1.0, max_w=RM - LM)
text(s, LM, 5.5 + h, RM - LM, 0.45, "$θ$: angle from the tube top (180° facing the mirror);  $a$_{0}…$b$_{2} (W/m²), $ω$: coefficients for three $θ$ ranges", size=15)

s = new_slide("Mesh and Grid Independence")
bx = place(s, m("image7.png"), LM, 1.12, 6.4, 4.75)
caption(s, bx[0], bx[1] + bx[3] + 0.0, bx[2], "Adopted mesh: 4,392,771 elements, inflation layers at all walls")
table(s, 7.1, 1.3, 5.78, [
    ["Elements", "$Nu$", "Δ$P$ (Pa)", "Δ$Nu$", "Δ(Δ$P$)"],
    ["402,733", "178.57", "113.53", "–", "–"],
    ["1,766,225", "196.36", "117.21", "9.05 %", "3.15 %"],
    ["2,464,558", "192.19", "118.72", "2.75 %", "1.27 %"],
    ["4,392,771", "197.48", "118.10", "0.56 %", "0.53 %"],
], colw=[1.5, 1.0, 1.18, 1.05, 1.05], size=16, rowh=0.45, hl_row=4)
bx = place(s, m("image8.png"), 7.1, 3.75, 3.0, 2.95)
caption(s, 7.1, 6.68, 3.0, "Wall $y$^{+} on the promoter surface", size=13)
box(s, 10.3, 4.3, 2.58, 1.6, "Changes below 1 %: Mesh 4 adopted", size=17)

s = new_slide("Hybrid Nanofluid Property Models")
y = 1.25
for nm, sc in (("rho_nf", 0.75), ("cp_nf", 0.75), ("k_nf", 0.75), ("mu_nf", 0.75)):
    w, h = eq(s, nm, LM + 0.1, y, scale=sc)
    y += h + 0.1
text(s, LM, y + 0.05, 6.9, 1.2,
     "$φ$: total volume fraction; bf: Syltherm 800; $p$1, $p$2: the two particle types.  Brick-shaped particles: "
     "$C$_{k} = 3.37, $a$ = 1.9, $b$ = 471.4 (Timofeeva 2009)", size=15, spacing=0)
table(s, 7.55, 1.3, 5.33, [
    ["Material", "$ρ$ (kg/m³)", "$k$ (W/m·K)", "$C$_{p} (J/kg·K)"],
    ["Syltherm 800", "747.2", "0.0961", "1962"],
    ["Fe_{2}O_{3}", "5180", "6.9", "670"],
    ["Graphene oxide", "1800", "5000", "717"],
    ["Al_{2}O_{3}", "3970", "40", "765"],
    ["MWCNT", "2100", "3000", "796"],
    ["Ag", "10500", "429", "235"],
    ["MgO", "3580", "45", "955"],
], colw=[1.75, 1.15, 1.18, 1.25], size=15, rowh=0.42)
box(s, 7.55, 4.85, 5.33, 1.25, "$k$_{hnf} and $μ$_{hnf} depend on particle shape and $φ$ only: equal for the three hybrids at the same $φ$.", size=16)

s = new_slide("Performance Evaluation Parameters")
text(s, LM, 1.2, 6.0, 0.4, "Thermal–hydraulic balance", size=19, bold=True, color=NAVY)
w, h = eq(s, "pec", LM + 0.1, 1.7, scale=0.8)
text(s, LM + 0.15 + w, 1.85, 5.6 - w, 0.9, "promoter vs smooth tube ($w$, $o$)", size=15)
w, h = eq(s, "pech", LM + 0.1, 2.95, scale=0.8)
text(s, LM + 0.15 + w, 3.1, 5.6 - w, 0.9, "$h$_{0}, $f$_{0}: baseline case", size=15)
text(s, 6.85, 1.2, 6.0, 0.4, "Second law", size=19, bold=True, color=NAVY)
y = 1.7
for nm in ("sgen", "be", "ns"):
    w, h = eq(s, nm, 6.95, y, scale=0.8)
    y += h + 0.12
text(s, 6.85, y + 0.05, 6.0, 1.2, [
    "$S$_{gen}^{F}, $S$_{gen}^{H}: entropy generation by friction and by heat transfer (W/K)",
    "$N$_{s} < 1: less entropy than the smooth tube",
], size=15, spacing=4)
text(s, LM, 4.3, 6.1, 1.6, [
    "$Nu$: Nusselt number;  $f$: friction factor;  $h$: heat-transfer coefficient (W/m²·K)",
    "PEC > 1: thermal gain outweighs the friction penalty",
], size=15, spacing=4)

s = new_slide("Thermal and Exergetic Efficiency")
w, h = eq(s, "etath", LM + 0.1, 1.25, scale=0.85)
w, h = eq(s, "qloss", LM + 0.1, 2.45, scale=0.7)
text(s, LM, 3.05, 6.3, 2.2, [
    "$Q$_{u}: useful heat gain (W);  $P$_{p}: pumping power (W);  $η$_{el} = 0.3",
    "$A$_{a}: aperture area (m²);  $I$_{b}: beam irradiance (W/m²)",
    "$Q$_{loss}: ambient loss of the bare absorber;  $ε$ = 0.095,  wind speed 2 m/s",
], size=15, spacing=5)
w, h = eq(s, "etaex", 6.95, 1.25, scale=0.68)
text(s, 6.9, 1.35 + h, 6.0, 1.2, [
    "$T$_{s}: apparent sun temperature (K);  $T$_{amb} = 300 K",
], size=15)
box(s, LM, 5.35, RM - LM, 0.85, "The receiver-only domain has no glass envelope, so the ambient heat loss is computed from the CFD wall temperature and subtracted.", size=17)

s = new_slide("Model Validation: Correlations and Experiment")
cells = [("image9.jpg", "Nusselt number vs Gnielinski: max 9.04 %, mean 7.00 %"),
         ("image10.jpg", "Friction factor vs Petukhov: max 5.18 %, mean 1.96 %"),
         ("image12.jpg", "Temperature gain vs Dudley 1994: max 9.16 %, mean 7.20 %"),
         ("image11.jpg", "Thermal efficiency vs Dudley 1994: max 5.18 %, mean 1.82 %")]
for k, (im, cp) in enumerate(cells):
    cx = LM + (k % 2) * 6.25
    cy = 1.1 + (k // 2) * 2.95
    bx = place(s, m(im), cx, cy, 6.0, 2.55)
    caption(s, cx, cy + 2.55, 6.0, cp, size=14)

s = new_slide("Model Validation: Heat Loss and Wavy Receiver")
bx = place(s, m("image13.png"), LM, 1.2, 4.6, 3.6)
caption(s, bx[0] - 0.2, bx[1] + bx[3] + 0.02, bx[2] + 0.4, "Heat loss vs receiver-to-ambient temperature difference (Mwesigye 2013)", size=14, h=0.6)
bx = place(s, m("image14.png"), 5.2, 1.2, 3.75, 3.6)
caption(s, bx[0], bx[1] + bx[3] + 0.02, bx[2], "Heat-transfer coefficient", size=14)
bx = place(s, m("image15.png"), 9.1, 1.2, 3.8, 3.6)
caption(s, bx[0], bx[1] + bx[3] + 0.02, bx[2], "Friction factor", size=14)
box(s, LM, 5.6, RM - LM, 0.95, "Wavy absorber with CuO/oil nanofluid (Sheikholeslami 2022): trends with Re reproduced; deviations of 23.6 % ($f$) and 30.4 % ($h$) reflect a different geometry, fluid and tube length.", size=16)

s = new_slide("Study Plan")
steps = [("Twist pitch", "200 / 300 / 400 mm"), ("Size ratio", "0.15 / 0.20 / 0.25"), ("Wall-thickness ratio", "0.05 / 0.10 / 0.15"),
         ("Hybrid type, $φ$ = 2 %", "Fe_{2}O_{3}–GO, Al_{2}O_{3}–MWCNT, Ag–MgO"), ("Ag–MgO volume fraction", "0.5 / 1 / 2 %"),
         ("Second-law analysis", "$S$_{gen}, $Be$, $N$_{s}"), ("Efficiency", "$η$_{th}, $η$_{ex}"), ("Correlations", "$h$/$h$_{0}, $f$/$f$_{0}, $η$_{th}")]
for i, (a, b) in enumerate(steps):
    col, r = i % 4, i // 4
    x = LM + col * 3.15
    y = 1.6 + r * 2.3
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(2.7), Inches(1.55))
    shp.fill.solid(); shp.fill.fore_color.rgb = NAVY if r == 0 else TINT
    shp.line.fill.background(); shp.shadow.inherit = False
    col_t = WHITE if r == 0 else DARK
    text(s, x + 0.08, y + 0.12, 2.54, 0.5, a, size=18, bold=True, color=col_t, align=PP_ALIGN.CENTER, spacing=0)
    text(s, x + 0.08, y + 0.7, 2.54, 0.8, b, size=16, color=col_t, align=PP_ALIGN.CENTER, spacing=0)
    if col < 3:
        ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.75), Inches(y + 0.6), Inches(0.35), Inches(0.35))
        ar.fill.solid(); ar.fill.fore_color.rgb = ORANGE; ar.line.fill.background(); ar.shadow.inherit = False
ar = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(LM + 3 * 3.15 + 1.17), Inches(3.25), Inches(0.36), Inches(0.55))
ar.fill.solid(); ar.fill.fore_color.rgb = ORANGE; ar.line.fill.background(); ar.shadow.inherit = False
text(s, LM, 5.7, RM - LM, 1.0, "One factor at a time; each stage keeps the level with the highest mean PEC. "
     "Re = 5,000–30,000 and T_{in} = 500 K in every case.", size=18, align=PP_ALIGN.CENTER)

# ------------------------------------------------------------ Results
divider("Results and Discussion")

def three_charts(s, names, caps, y=1.15, h=3.55):
    w = (RM - LM - 0.3) / 3
    for k, (nm, cp) in enumerate(zip(names, caps)):
        x = LM + k * (w + 0.15)
        bx = place(s, m(nm), x, y, w, h)
        caption(s, x, bx[1] + bx[3] + 0.01, w, cp, size=14)


s = new_slide("Effect of Twist Pitch on Thermal–Hydraulic Performance")
three_charts(s, ["image19.png", "image20.png", "image21.png"],
             ["(a) Friction factor ratio", "(b) Nusselt number ratio", "(c) PEC"], h=3.9)
box(s, LM, 5.6, RM - LM, 1.2, "The tightest twist, $P$_{t} = 200 mm, gives the highest $f$/$f$_{0} and $Nu$/$Nu$_{0} at every Re and the highest "
    "mean PEC. The three pitches differ in PEC by only 0.02 to 0.25 %.", size=18)

s = new_slide("Flow Structure for Different Twist Pitches")
contour_rows(s, [(["image22.png", "image23.png", "image24.png", "image25.png"], "image26.png", "pitch_tke")],
             ["Smooth tube", "$P$_{t} = 200 mm", "$P$_{t} = 300 mm", "$P$_{t} = 400 mm"], LM, 1.1, 7.6, 2.75,
             ["Turbulent kinetic energy, Re = 5,000, x = 1.5 m (shared scale)"])
p = row_image(["image37.png", "image38.png", "image39.png"], "pitch_vec", legend="image31.png")
bx = place(s, p, LM, 4.05, 7.6, 2.45)
caption(s, bx[0], bx[1] + bx[3], bx[2], "Secondary-flow (in-plane) velocity vectors: $P$_{t} = 200, 300, 400 mm")
box(s, 8.35, 1.5, 4.53, 4.6, [
    "At $P$_{t} = 200 mm the secondary flow forms the strongest, most organized vortex pair",
    "Extra turbulent patches appear near the tube wall only at 200 mm",
    "300 and 400 mm give similar, weaker swirl",
], size=18, bullet=True)

s = new_slide("Effect of Promoter Size Ratio")
three_charts(s, ["image43.png", "image44.png", "image45.png"],
             ["(a) Friction factor ratio", "(b) Nusselt number ratio", "(c) PEC"], h=3.6)
table(s, LM, 5.25, 4.6, [["$d$_{po}/$d$_{ti}", "0.15", "0.20", "0.25"], ["Mean PEC", "1.138", "1.154", "1.169"]],
      colw=[1.6, 1.0, 1.0, 1.0], size=16, rowh=0.42, hl_row=None)
box(s, 5.35, 5.2, 7.53, 1.55, "A larger promoter narrows the annulus and accelerates the near-wall flow; the heat-transfer gain "
    "outweighs the higher friction, and $d$_{po}/$d$_{ti} = 0.25 is retained.", size=17)

s = new_slide("Flow Structure for Different Size Ratios")
contour_rows(s, [(["image22.png", "image46.png", "image47.png", "image48.png"], "image26.png", "size_tke"),
                 (["image27.png", "image49.png", "image50.png", "image51.png"], "image31.png", "size_vel")],
             ["Smooth tube", "0.15", "0.20", "0.25"], LM, 1.05, 7.8, 5.95,
             ["Turbulent kinetic energy (shared scale)", "Velocity magnitude (shared scale)"])
box(s, 8.5, 1.5, 4.38, 4.6, [
    "At $d$_{po}/$d$_{ti} = 0.25 the turbulent kinetic energy forms four symmetric lobes at the promoter corners",
    "Peak TKE stays near 1.5 × 10^{−4} m²/s² for all sizes: the gain lies in its distribution",
    "The hollow core carries the fastest fluid",
], size=17, bullet=True)
caption(s, 8.5, 6.2, 4.38, "Re = 5,000, x = 1.5 m, $P$_{t} = 200 mm", size=14)

s = new_slide("Effect of Wall-Thickness Ratio")
three_charts(s, ["image58.png", "image59.png", "image60.png"],
             ["(a) Friction factor ratio", "(b) Nusselt number ratio", "(c) PEC"], h=3.6)
table(s, LM, 5.25, 4.6, [["$t$_{p}/$d$_{po}", "0.05", "0.10", "0.15"], ["Mean PEC", "1.154", "1.161", "1.143"]],
      colw=[1.6, 1.0, 1.0, 1.0], size=16, rowh=0.42)
box(s, 5.35, 5.2, 7.53, 1.55, "Wall thickness resizes only the hollow core, a secondary flow path, so the curves stay close and cross: "
    "the weakest of the three geometric factors.", size=17)

s = new_slide("Wall Shear Stress and Core Flow")
ys = [1.1, 2.95, 4.8]
for k, (wn, vn, lab) in enumerate([("image67.png", "image70.png", "0.05"), ("image68.png", "image71.png", "0.10"),
                                   ("image69.png", "image72.png", "0.15")]):
    text(s, LM, ys[k] + 0.6, 1.1, 0.5, f"$t$_{{p}}/$d$_{{po}} = {lab}", size=15, bold=True)
    place(s, m(wn), 1.5, ys[k], 4.2, 1.75)
    place(s, m(vn), 5.75, ys[k], 3.6, 1.75)
caption(s, 1.5, 6.6, 4.2, "Promoter inner-wall shear stress (individual scales)", size=13, h=0.45)
caption(s, 5.75, 6.6, 3.6, "Velocity vectors, Re = 5,000", size=13, h=0.45)
table(s, 9.6, 1.3, 3.28, [["$t$_{p}/$d$_{po}", "Core mass flow"], ["0.05", "6.55 %"], ["0.10", "5.25 %"], ["0.15", "4.07 %"]],
      colw=[1.4, 1.88], size=16, rowh=0.45)
box(s, 9.6, 3.55, 3.28, 2.75, [
    "The hollow core carries the fastest fluid",
    "A thicker wall shrinks the core area and its share of the flow",
    "Peak shear is lowest at 0.10",
], size=16, bullet=True)

s = new_slide("Hybrid Nanofluid Screening at φ = 2 %")
for k, (nm, cp) in enumerate([("image73.png", "(a) $f$/$f$_{0}"), ("image74.png", "(b) $h$"),
                              ("image75.png", "(c) $h$/$h$_{0}"), ("image76.png", "(d) PEC($h$)")]):
    cx = LM + (k % 2) * 3.85
    cy = 1.08 + (k // 2) * 2.95
    bx = place(s, m(nm), cx, cy, 3.7, 2.62)
    caption(s, cx, bx[1] + bx[3] - 0.02, 3.7, cp, size=14)
table(s, 8.35, 1.25, 4.53, [["Hybrid", "Mean PEC($h$)", "$ρ$ (kg/m³)", "$C$_{p} (J/kg·K)"],
                            ["Ag–MgO", "1.262", "873", "1713"],
                            ["Al_{2}O_{3}–MWCNT", "1.201", "793–802", "1851–1871"],
                            ["Fe_{2}O_{3}–GO", "1.193", "793–802", "1851–1871"]],
      colw=[1.45, 0.98, 1.0, 1.1], size=14, rowh=0.55, hl_row=1)
box(s, 8.35, 3.75, 4.53, 2.45, "The shape-based model gives the three hybrids the same $k$_{hnf} and $μ$_{hnf}; Ag–MgO leads through its "
    "different density and specific heat.", size=17)

s = new_slide("Effect of Ag–MgO Volume Fraction")
for k, (nm, cp) in enumerate([("image85.png", "(a) $f$/$f$_{0}"), ("image86.png", "(b) $h$"),
                              ("image87.png", "(c) $h$/$h$_{0}"), ("image88.png", "(d) PEC($h$)")]):
    cx = LM + (k % 2) * 3.85
    cy = 1.08 + (k // 2) * 2.95
    bx = place(s, m(nm), cx, cy, 3.7, 2.62)
    caption(s, cx, bx[1] + bx[3] - 0.02, 3.7, cp, size=14)
table(s, 8.35, 1.25, 4.53, [["$φ$", "0.5 %", "1 %", "2 %"], ["Mean PEC($h$)", "1.29", "1.33", "1.26"]],
      colw=[1.75, 0.92, 0.93, 0.93], size=16, rowh=0.45, hl_row=None)
box(s, 8.35, 2.5, 4.53, 3.7, [
    "$φ$ = 2 % leads at low Re",
    "At high Re the ranking reverses: the higher viscosity of the heavier loading blunts the heat-transfer gain",
    "$φ$ = 1 % gives the best average balance",
], size=17, bullet=True)

s = new_slide("Flow Structure with Hybrid Nanofluids")
contour_rows(s, [(["image22.png", "image77.png", "image78.png", "image79.png"], "image80.png", "nf_tke"),
                 (["image27.png", "image81.png", "image82.png", "image83.png"], "image84.png", "nf_vel")],
             ["Smooth tube", "Fe_{2}O_{3}–GO", "Al_{2}O_{3}–MWCNT", "Ag–MgO"], LM, 1.05, 7.8, 5.95,
             ["Turbulent kinetic energy (shared scale)", "Velocity magnitude (shared scale)"])
box(s, 8.5, 1.8, 4.38, 3.6, [
    "Improved geometry, $φ$ = 2 %, Re = 5,000",
    "The three hybrids share the four-lobe corner structure",
    "Their differences lie in magnitude, captured by $h$ and PEC($h$)",
], size=17, bullet=True)

s = new_slide("Second-Law Analysis")
three_charts(s, ["image93.png", "image94.png", "image95.png"],
             ["(a) Total entropy generation", "(b) Bejan number", "(c) Entropy generation ratio"], h=3.6)
table(s, LM, 5.2, 6.6, [["Mean $S$_{gen} reduction vs smooth tube", "Value"],
                        ["Improved geometry, Syltherm 800", "4.4 %"],
                        ["Improved geometry, Ag–MgO 1 %", "15.4 %"],
                        ["Ag–MgO 1 %, Re = 30,000 ($N$_{s} = 0.653)", "34.7 %"]],
      colw=[5.2, 1.4], size=15, rowh=0.4)
box(s, 7.3, 5.2, 5.58, 1.6, "$Be$ > 0.9999 in every case: heat-transfer irreversibility dominates. The promoter restructures the flow; "
    "the nanofluid lowers the wall-to-fluid temperature difference.", size=16)

s = new_slide("Thermal Efficiency")
bx = place(s, m("image96.png"), LM, 1.12, 6.4, 4.85)
caption(s, bx[0], bx[1] + bx[3], bx[2], "Thermal efficiency with ambient heat loss, T_{in} = 500 K")
table(s, 7.1, 1.3, 5.78, [["Study", "Configuration", "$η$_{th}"],
                         ["Present: smooth", "Syltherm 800", "52.7–68.0 %"],
                         ["Present: improved", "Syltherm 800", "57.2–68.4 %"],
                         ["Present: improved", "Ag–MgO, $φ$ = 1 %", "57.7–69.7 %"],
                         ["Song 2014", "Screw-tape insert, full-envelope CFD", "65.7–73.0 %"],
                         ["Mohammed 2022", "Wavy promoter, Fe_{2}O_{3}–GO", "61–63 %"]],
      colw=[1.75, 2.53, 1.5], size=14, rowh=0.55, hl_row=3)
box(s, 7.1, 4.75, 5.78, 1.35, "A lower wall temperature reduces the ambient heat loss, so the improved geometry with Ag–MgO is "
    "highest at every Re.", size=16)

s = new_slide("Exergetic Efficiency")
bx = place(s, m("image97.png"), LM, 1.12, 6.8, 5.2)
caption(s, bx[0], bx[1] + bx[3], bx[2], "Exergetic efficiency vs Reynolds number")
box(s, 7.6, 1.5, 5.28, 4.6, [
    "$η$_{ex} falls with Re: the fluid temperature rise shrinks from 37.9 to 6.4 K while $Q$_{u} stays nearly constant",
    "Smooth tube: 36.44 % → 35.12 %",
    "Improved geometry, with or without Ag–MgO: 36.79 % → 35.17 %",
    "The exergy balance excludes the ambient heat-loss term that raises $η$_{th}",
], size=17, bullet=True)

s = new_slide("Proposed Correlations")
y = 1.3
for nm, sc in (("corr_h", 1.0), ("corr_f", 1.0), ("corr_eta", 1.0)):
    w, h = eq(s, nm, LM + 0.2, y, scale=sc, max_w=RM - LM - 0.4)
    y += h + 0.22
w, h = eq(s, "restar", LM + 0.2, y + 0.05, scale=0.9)
text(s, LM + 0.35 + w, y + 0.05, 5.0, 0.5, "$φ$ in %; $η$_{th} in %", size=15)
table(s, LM, 5.0, 6.2, [["Correlation", "R²", "Max dev.", "Mean dev."],
                        ["$h$/$h$_{0}", "0.81", "11.1 %", "5.0 %"],
                        ["$f$/$f$_{0}", "0.66", "9.0 %", "4.1 %"],
                        ["$η$_{th} (Ag–MgO, 1 %)", "0.981", "1.3 %", "–"]],
      colw=[2.6, 1.0, 1.3, 1.3], size=15, rowh=0.4)
box(s, 7.0, 5.0, 5.88, 1.6, "Improved geometry; valid for 5,000 ≤ Re ≤ 30,000, 0.5 ≤ $φ$ ≤ 2 % and T_{in} = 500 K.", size=17)

# ------------------------------------------------------------ Conclusions
divider("Conclusions and Recommendations")

s = new_slide("Conclusions")
concl = [
    "The promoter size ratio has the strongest geometric effect ($d$_{po}/$d$_{ti} = 0.25, mean PEC 1.169) and the "
    "wall-thickness ratio the weakest; the improved geometry is $P$_{t} = 200 mm, $d$_{po}/$d$_{ti} = 0.25, $t$_{p}/$d$_{po} = 0.10.",
    "Ag–MgO gave the highest mean PEC($h$) at $φ$ = 2 %, 1.262; $φ$ = 1 % gave the best average, 1.33.",
    "With Ag–MgO at 1 %, entropy generation fell by 15.4 % on average (34.7 % at Re = 30,000) and $η$_{th} reached "
    "69.7 % (smooth tube: 68.0 %); $Be$ > 0.9999.",
]
for i, o in enumerate(concl):
    y = 1.25 + i * 1.88
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(LM), Inches(y + 0.45), Inches(0.6), Inches(0.6))
    c.fill.solid(); c.fill.fore_color.rgb = NAVY; c.line.fill.background(); c.shadow.inherit = False
    text(s, LM, y + 0.52, 0.6, 0.5, str(i + 1), size=22, bold=True, color=WHITE, align=PP_ALIGN.CENTER, spacing=0)
    box(s, LM + 0.85, y, RM - LM - 0.85, 1.65, o, size=18)

s = new_slide("Recommendations for Future Work")
text(s, LM, 1.35, RM - LM, 5.4, [
    "Experimental validation with the proposed promoter and hybrid nanofluid",
    "Wider promoter design space: twist pitches, cross-sectional shapes, supports, multi-objective optimization",
    "Other hybrids, volume fractions and base fluids; nanofluid stability, agglomeration, sedimentation",
    "Transient analysis: daily flux variation, start-up, shut-down, changing ambient conditions",
    "Technical and economic feasibility: pumping power, nanofluid cost, manufacturability, maintenance",
], size=20, bullet=True, spacing=16)

s = new_slide("Acknowledgments")
text(s, 1.2, 1.6, 10.9, 2.4, [
    "I thank my advisor, Dr. Hussein Mohammed, for his guidance throughout this work, and my committee members, "
    "Dr. Ali Mohammad Alshehri and Dr. Awad Bin Saud Alquaity, for their time and comments.",
    "I also thank King Fahd University of Petroleum & Minerals and my family for their support.",
], size=20, align=PP_ALIGN.CENTER, spacing=14)
text(s, 1.2, 4.3, 10.9, 1.0, "Thank you", size=44, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
text(s, 1.2, 5.3, 10.9, 0.6, "Questions are welcome", size=22, align=PP_ALIGN.CENTER)

# ------------------------------------------------------------ Backup
s = new_slide("Backup: Turbulence and Radiation Equations", kind="backup")
y = 1.3
for nm, sc in (("keq", 0.8), ("epseq", 0.8), ("do", 0.75)):
    w, h = eq(s, nm, LM + 0.2, y, scale=sc)
    y += h + 0.3
text(s, LM, y, RM - LM, 1.6, [
    "$G$_{k}: production of $k$;  $S$: mean strain rate (1/s);  $C$_{1}, $C$_{2}, $σ$_{k}, $σ$_{ε}: model constants",
    "$I$: radiation intensity (W/m²·sr);  $a$, $σ$_{s}: absorption and scattering coefficients (1/m);  $n$: refractive index;  $Φ$: phase function",
], size=15, spacing=4)

s = new_slide("Backup: Definitions and Validation Correlations", kind="backup")
y = 1.3
for nm, sc in (("nu", 0.85), ("f", 0.85), ("gniel", 0.8), ("petuk", 0.85)):
    w, h = eq(s, nm, LM + 0.2, y, scale=sc)
    y += h + 0.25
text(s, 7.0, 1.4, 5.88, 3.0, [
    "$d$_{ri}: absorber inner diameter (m);  $q''$: wall heat flux (W/m²)",
    "$T$_{ri}: mean inner-wall temperature;  $T$_{b}: bulk temperature (K)",
    "$τ$_{w}: wall shear stress (Pa);  $u$_{m}: mean velocity (m/s)",
    "Gnielinski and Petukhov correlations: smooth tube, Syltherm 800, Re = 5,000–30,000",
], size=16, spacing=8)

s = new_slide("Backup: Solar Heat-Flux Coefficients", kind="backup")
eq(s, "flux", LM, 1.3, scale=0.75)
table(s, LM, 2.2, RM - LM, [["$θ$ range", "$ω$", "$a$_{0}", "$a$_{1}", "$b$_{1}", "$a$_{2}", "$b$_{2}"],
                            ["0° ≤ $θ$ ≤ 41.6°", "0", "680", "0", "0", "0", "0"],
                            ["41.6° ≤ $θ$ ≤ 88.6°", "5.88 × 10^{−2}", "3.512 × 10^{4}", "2.547 × 10^{4}", "−2.425 × 10^{4}", "−1.464 × 10^{3}", "−6.71 × 10^{3}"],
                            ["88.6° ≤ $θ$ ≤ 180°", "3.12 × 10^{−2}", "5.616 × 10^{4}", "−1.129 × 10^{4}", "1.051 × 10^{4}", "−4.039 × 10^{3}", "−1.582 × 10^{3}"]],
      colw=[2.33, 1.6, 1.75, 1.7, 1.75, 1.65, 1.65], size=16, rowh=0.55)
text(s, LM, 4.6, RM - LM, 0.9, "Coefficients in W/m² (Mwesigye 2014); profile mirrored about the vertical plane; DNI = 1000 W/m².", size=16)

s = new_slide("Backup: Promoter Geometry Levels", kind="backup")
p = row_image(["image16.png", "image17.png", "image18.png"], "pitch_schem", height=220, gap=30)
bx = place(s, p, LM, 1.45, RM - LM, 1.6)
for k, lab in enumerate(["$P$_{t} = 200 mm", "$P$_{t} = 300 mm", "$P$_{t} = 400 mm"]):
    caption(s, bx[0] + k * bx[2] / 3, bx[1] - 0.38, bx[2] / 3, lab, size=15)
p = row_image(["image40.png", "image41.png", "image42.png"], "size_schem", height=500, gap=30)
bx = place(s, p, LM, 3.55, 6.1, 2.6)
caption(s, bx[0], bx[1] + bx[3], bx[2], "$d$_{po}/$d$_{ti} = 0.15, 0.20, 0.25", size=15)
p = row_image(["image55.png", "image56.png", "image57.png"], "thick_schem", height=500, gap=30)
bx = place(s, p, 6.75, 3.55, 6.1, 2.6)
caption(s, bx[0], bx[1] + bx[3], bx[2], "$t$_{p}/$d$_{po} = 0.05, 0.10, 0.15 ($d$_{po}/$d$_{ti} = 0.25)", size=15)

s = new_slide("Backup: Twist-Pitch Velocity and Temperature Contours", kind="backup")
contour_rows(s, [(["image27.png", "image28.png", "image29.png", "image30.png"], "image31.png", "pitch_vel"),
                 (["image32.png", "image33.png", "image34.png", "image35.png"], "image36.png", "pitch_temp")],
             ["Smooth tube", "$P$_{t} = 200 mm", "$P$_{t} = 300 mm", "$P$_{t} = 400 mm"], 1.5, 1.05, 10.3, 5.95,
             ["Velocity magnitude (shared scale)", "Static temperature (shared scale)"])

s = new_slide("Backup: Size-Ratio and Wall-Thickness Contours", kind="backup")
contour_rows(s, [(["image32.png", "image52.png", "image53.png", "image54.png"], "image36.png", "size_temp")],
             ["Smooth tube", "0.15", "0.20", "0.25"], LM, 1.05, 6.1, 2.9,
             ["Static temperature, size ratio (shared scale)"])
contour_rows(s, [(["image22.png", "image48.png", "image61.png", "image62.png"], "image26.png", "thick_tke"),
                 (["image27.png", "image51.png", "image63.png", "image64.png"], "image31.png", "thick_vel")],
             ["Smooth tube", "0.05", "0.10", "0.15"], 6.75, 1.05, 6.1, 5.95,
             ["TKE, wall-thickness ratio (shared scale)", "Velocity, wall-thickness ratio (shared scale)"])

s = new_slide("Backup: Ag–MgO Volume-Fraction Contours", kind="backup")
contour_rows(s, [(["image22.png", "image89.png", "image90.png", "image79.png"], "image80.png", "conc_tke"),
                 (["image27.png", "image91.png", "image92.png", "image83.png"], "image84.png", "conc_vel")],
             ["Smooth tube", "$φ$ = 0.5 %", "$φ$ = 1 %", "$φ$ = 2 %"], 1.5, 1.05, 10.3, 5.95,
             ["Turbulent kinetic energy (shared scale)", "Velocity magnitude (shared scale)"])

s = new_slide("Backup: Solver Settings", kind="backup")
table(s, 2.2, 1.4, 8.9, [["Item", "Setting"],
                         ["Solver", "Pressure-based, steady state"],
                         ["Discretization", "Finite volume method"],
                         ["Pressure–velocity coupling", "SIMPLE"],
                         ["Pressure discretization", "PRESTO"],
                         ["Momentum, energy, turbulence", "Second-order upwind"],
                         ["Radiation model", "Discrete ordinates"],
                         ["Wall treatment", "Enhanced wall treatment, $y$^{+} close to 1"],
                         ["Residual targets", "10^{−6} continuity, 10^{−8} other variables"]],
      colw=[4.0, 4.9], size=17, rowh=0.52)

s = new_slide("Backup: Validation Summary", kind="backup")
table(s, LM, 1.35, RM - LM, [["Stage", "Reference", "Compared", "Condition", "Deviation"],
                             ["Smooth tube", "Gnielinski; Petukhov", "$Nu$; $f$", "Re = 5,000–30,000, Syltherm 800, 500 K", "max 9.04 %; max 5.18 %"],
                             ["Experiment", "Dudley 1994 (LS-2)", "Δ$T$; $η$_{th}", "LS-2 test cases", "max 9.16 %; max 5.18 %"],
                             ["Receiver heat loss", "Mwesigye 2013", "Heat-loss trend", "Receiver-scale comparison", "Trend and magnitude"],
                             ["Enhanced geometry", "Sheikholeslami 2022", "$h$; $f$", "Re = 5,000 and 20,000", "30.4 %; 23.6 %"]],
      colw=[2.2, 2.6, 1.8, 3.6, 2.23], size=15, rowh=0.75)

s = new_slide("Backup: Symbols", kind="backup")
syms_l = ["$Be$: Bejan number", "$C$_{p}: specific heat (J/kg·K)", "$d$_{ti}: absorber inner diameter (m)",
          "$d$_{po}: promoter outer side (m)", "$f$: friction factor", "$h$: heat-transfer coefficient (W/m²·K)",
          "$k$: thermal conductivity (W/m·K)", "$N$_{s}: entropy generation ratio"]
syms_r = ["$Nu$: Nusselt number", "$P$_{t}: twist pitch (m)", "$S$_{gen}: entropy generation rate (W/K)",
          "$t$_{p}: promoter wall thickness (m)", "$η$_{th}, $η$_{ex}: thermal, exergetic efficiency",
          "$μ$: dynamic viscosity (Pa·s)", "$ρ$: density (kg/m³)", "$φ$: nanoparticle volume fraction"]
text(s, LM + 0.3, 1.4, 6.0, 5.3, syms_l, size=19, spacing=10)
text(s, 6.9, 1.4, 6.0, 5.3, syms_r, size=19, spacing=10)

# ================================================================== save
MAIN_TOTAL = add_footers()
cp = prs.core_properties
cp.author = AUTHOR
cp.last_modified_by = AUTHOR
cp.title = "Numerical Investigation on the Thermal Performance of Parabolic Trough Solar Collector with Central Hollow Twisted Square Promoter and Hybrid Nanofluids"
cp.subject = "MSc Thesis Defense"
cp.keywords = ""
cp.comments = ""
cp.category = ""
cp.revision = 1
import datetime as _dt
cp.created = cp.modified = _dt.datetime(2026, 12, 13, 12, 0, 0)

tmp = os.path.join(tempfile.gettempdir(), OUTNAME + ".pptx")
prs.save(tmp)
shutil.copyfile(tmp, os.path.join(ROOT, OUTNAME + ".pptx"))
print("slides:", len(SLIDES), "main:", MAIN_TOTAL,
      "dividers:", sum(1 for _, k in SLIDES if k == "divider"),
      "backup:", sum(1 for _, k in SLIDES if k == "backup"))
