"""Apply the committee-preparation comments directly to the user's base deck.

Usage: python3 apply_comments.py BASE.pptx OUT.pptx
Edits the user's own design in place (navigation bar, logo, footer are kept).
"""
import copy
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from lxml import etree
from PIL import Image, ImageChops
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
WORK = HERE.parent / "_work"
TMP = Path(sys.argv[2]).resolve().parent
NAVY = RGBColor(0x1F, 0x38, 0x64)
LIGHT = RGBColor(0xDC, 0xE6, 0xF2)
PALE = RGBColor(0xF3, 0xF6, 0xFA)
INK = RGBColor(0x1A, 0x1A, 0x1A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = RGBColor(0xA6, 0x1B, 0x1B)
ROSE = RGBColor(0xF6, 0xE3, 0xE3)
GOLD = RGBColor(0xFF, 0xE6, 0x99)
FONT = "Times New Roman"
EMU = 914400

SECTIONS = ["Background and Introduction", "Literature Review", "Methodology",
            "Results and Discussion", "Conclusions and Recommendations"]
TAB_W = 2438339
ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main"}

prs = Presentation(sys.argv[1])
S = list(prs.slides)          # S[n-1] == original slide n
BLANK = S[5].slide_layout


# ---------------------------------------------------------------- helpers
def inch(v):
    return Emu(int(round(v * EMU)))


def shp(slide, sid):
    for s in slide.shapes:
        if s.shape_id == sid:
            return s
    raise KeyError(sid)


def delete(shape):
    el = shape._element
    el.getparent().remove(el)


def place(shape, x=None, y=None, w=None, h=None):
    if x is not None: shape.left = inch(x)
    if y is not None: shape.top = inch(y)
    if w is not None: shape.width = inch(w)
    if h is not None: shape.height = inch(h)


def _runs(p, text, size, color, bold, italic=False):
    """Text with **bold** toggles; '^' prefix chars are not used."""
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        r = p.add_run()
        r.text = part
        f = r.font
        f.name = FONT
        f.size = Pt(size)
        f.bold = bold or (i % 2 == 1)
        f.italic = italic
        f.color.rgb = color


def text(slide, x, y, w, h, paras, size=17, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, bullet=False, space=8, italic=False):
    tb = slide.shapes.add_textbox(inch(x), inch(y), inch(w), inch(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right"):
        setattr(tf, m, Emu(45720))
    tf.margin_top = tf.margin_bottom = Emu(27432)
    if isinstance(paras, str):
        paras = [paras]
    for i, t in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space)
        if bullet:
            _runs(p, "▪  ", size, NAVY, False)
        _runs(p, t, size, color, bold, italic)
    return tb


def rect(slide, x, y, w, h, fill, kind=MSO_SHAPE.RECTANGLE, line=None):
    s = slide.shapes.add_shape(kind, inch(x), inch(y), inch(w), inch(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1)
    s.shadow.inherit = False
    s.text_frame.text = ""
    return s


def boxed(slide, x, y, w, h, paras, size=17, fill=LIGHT, **kw):
    rect(slide, x, y, w, h, fill)
    return text(slide, x + 0.12, y + 0.06, w - 0.24, h - 0.12, paras, size=size,
                anchor=MSO_ANCHOR.MIDDLE, **kw)


def header(slide, x, y, w, h, label, size=20, fill=NAVY):
    rect(slide, x, y, w, h, fill)
    text(slide, x, y, w, h, label, size=size, color=WHITE, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space=0)


def picture(slide, path, x, y, w=None, h=None, max_w=None, max_h=None):
    im = Image.open(path)
    ar = im.size[0] / im.size[1]
    if max_w and max_h:
        w = min(max_w, max_h * ar)
        h = w / ar
    elif w and not h:
        h = w / ar
    elif h and not w:
        w = h * ar
    return slide.shapes.add_picture(str(path), inch(x), inch(y), inch(w), inch(h))


def set_text(shape, new):
    """Replace the text of a one-paragraph shape, keeping the first run's format."""
    tf = shape.text_frame
    p0 = tf.paragraphs[0]
    runs = p0.runs
    keep = runs[0]
    keep.text = new
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    for p in tf.paragraphs[1:]:
        p._p.getparent().remove(p._p)


def title_shape(slide):
    for s in slide.shapes:
        if s.has_text_frame and abs(s.top - 329184) < 20000 and s.width > 9 * EMU:
            return s
    return None


def new_slide(title):
    """New slide carrying the user's chrome (bars, tabs, title, logo, footer)."""
    src = S[5]
    dst = prs.slides.add_slide(BLANK)
    for s in src.shapes:
        if s.shape_id > 18 and not (s.left > 12 * EMU and s.top > 7 * EMU):
            continue
        el = copy.deepcopy(s._element)
        for blip in el.iter("{%s}blip" % ns["a"]):
            rid = blip.get("{%s}embed" % ns["r"])
            part = src.part.related_part(rid)
            blip.set("{%s}embed" % ns["r"], dst.part.relate_to(part, RT.IMAGE))
        dst.shapes._spTree.append(el)
    set_text(title_shape(dst), title)
    return dst


def set_tabs(slide, active):
    tabs = sorted([s for s in slide.shapes if s.has_text_frame and s.top < 0.1 * EMU
                   and s.width > 2 * EMU and s.text_frame.text.strip()], key=lambda s: s.left)
    if len(tabs) != 5:
        return False
    for i, t in enumerate(tabs):
        set_text(t, SECTIONS[i])
        r = t.text_frame.paragraphs[0].runs[0]
        r.font.bold = (i == active)
        r.font.color.rgb = NAVY if i == active else RGBColor(0xA9, 0xBC, 0xD9)
    pills = sorted([s for s in slide.shapes if s.top < 0.1 * EMU and not s.has_text_frame
                    or (s.top < 0.1 * EMU and s.has_text_frame and not s.text_frame.text.strip()
                        and s.width < 3 * EMU)], key=lambda s: s.width, reverse=True)
    pills = [p for p in pills if p.width < 3 * EMU]
    if pills and active is not None:
        outer, inner = pills[0], pills[1]
        outer.left = Emu(active * TAB_W + 109728)
        inner.left = Emu(active * TAB_W + 128015)
        first = min(tabs, key=lambda t: list(t._element.getparent()).index(t._element))._element
        for pl in (outer, inner):
            first.addprevious(pl._element)
    return True


def table_cell(cell, value, bold=None, fill=None, color=None):
    p = cell.text_frame.paragraphs[0]
    runs = p.runs
    runs[0].text = value
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    if bold is not None:
        runs[0].font.bold = bold
    if color is not None:
        runs[0].font.color.rgb = color
    if fill is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill


# ------------------------------------------------- figure assets (no thesis edits)
def crop_white(src, dst, pad=10):
    im = Image.open(src).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    bb = (max(bb[0] - pad, 0), max(bb[1] - pad, 0), min(bb[2] + pad, im.size[0]),
          min(bb[3] + pad, im.size[1]))
    im.crop(bb).save(dst)
    return dst


FIG12 = crop_white(WORK / "docx/word/media/image2.png", TMP / "fig_collectors.png")


def efficiency_bars(dst):
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman"]})
    rows = [("Smooth tube", 52.7, 68.0, "#E8352E"),
            ("Improved geometry", 57.2, 68.4, "#1F6FE0"),
            ("Improved + Ag–MgO, φ = 1 %", 57.7, 69.7, "#22A845"),
            ("Song 2014", 65.7, 73.0, "#F0821E")]
    fig, ax = plt.subplots(figsize=(6.0, 3.3), dpi=300)
    for i, (lab, lo, hi, c) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.barh(y, hi - lo, left=lo, height=0.5, color=c)
        ax.text(hi + 0.6, y, f"{lo:.1f}–{hi:.1f} %", va="center", fontsize=12)
    ax.axhline(0.5, color="#555", lw=0.8, ls="--")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=12)
    ax.set_xlim(50, 82)
    ax.set_xlabel("Thermal efficiency (%)", fontsize=13)
    ax.tick_params(axis="x", labelsize=11)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.tight_layout()
    fig.savefig(dst, dpi=300)
    plt.close(fig)
    return dst


BARS = efficiency_bars(TMP / "eff_bars.png")

# ======================================================== NEW BACKGROUND SLIDES
# B1: fossil fuels and CO2 (thesis p. 22)
b1 = new_slide("Fossil Fuels and Rising CO₂")
flow = [("Coal, oil and natural gas", "Main energy supply for decades"),
        ("CO₂ and other pollutants", "Released at large scale"),
        ("Climate change", "Poorer air quality, health impacts")]
for i, (h, sub) in enumerate(flow):
    x = 0.6 + i * 4.25
    header(b1, x, 1.35, 3.6, 0.75, h, size=19)
    rect(b1, x, 2.1, 3.6, 0.75, LIGHT)
    text(b1, x, 2.1, 3.6, 0.75, sub, size=16, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space=0)
    if i < 2:
        a = b1.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, inch(x + 3.7), inch(1.85), inch(0.45), inch(0.5))
        a.fill.solid(); a.fill.fore_color.rgb = NAVY; a.line.fill.background(); a.shadow.inherit = False
rect(b1, 0.6, 3.25, 12.1, 2.35, PALE)
text(b1, 0.6, 3.35, 12.1, 0.45, "Average atmospheric CO₂ concentration (Olia 2019)", size=17,
     bold=True, color=NAVY, align=PP_ALIGN.CENTER, space=0)
for x, val, yr in ((2.0, "390 ppm", "2011"), (7.9, "410.19 ppm", "2018")):
    text(b1, x, 3.9, 3.5, 0.9, val, size=40, bold=True, color=NAVY, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, space=0)
    text(b1, x, 4.8, 3.5, 0.5, yr, size=18, align=PP_ALIGN.CENTER, space=0)
a = b1.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, inch(5.85), inch(4.1), inch(1.6), inch(0.55))
a.fill.solid(); a.fill.fore_color.rgb = RED; a.line.fill.background(); a.shadow.inherit = False
boxed(b1, 0.6, 5.85, 12.1, 0.8, "Reducing dependence on fossil fuels: an environmental necessity and a "
      "technological challenge", size=18, align=PP_ALIGN.CENTER)

# B2: solar availability -> solar as the solution (thesis p. 22)
b2 = new_slide("Solar Energy as the Solution")
text(b2, 0.6, 1.2, 12.1, 0.5, "Renewable options: hydropower, biomass, geothermal, wind, wave and tidal, and **solar**",
     size=18, align=PP_ALIGN.CENTER, space=0)
cards = [("1 hour", "of sunlight reaching the Earth exceeds humanity’s energy use in a whole year",
          "Lewis 2006"),
         ("0.016 %", "of the Earth’s daily solar flux could meet global energy demand",
          "Kim 2025")]
for i, (big, msg, ref) in enumerate(cards):
    x = 0.9 + i * 6.0
    rect(b2, x, 1.95, 5.5, 3.3, PALE, line=NAVY)
    text(b2, x, 2.1, 5.5, 1.1, big, size=48, bold=True, color=NAVY, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, space=0)
    text(b2, x + 0.3, 3.25, 4.9, 1.2, msg, size=19, align=PP_ALIGN.CENTER, space=0)
    text(b2, x, 4.6, 5.5, 0.45, ref, size=15, color=NAVY, align=PP_ALIGN.CENTER, italic=True, space=0)
boxed(b2, 0.6, 5.6, 12.1, 1.05, ["Abundant, widely distributed, and able to supply both heat and electricity",
      "The challenge is efficient, reliable and low-cost conversion, not availability"],
      size=18, align=PP_ALIGN.CENTER, space=4)

# B3: PV vs thermal, and the PV problem (thesis p. 22-23)
b3 = new_slide("Solar Conversion Routes: Photovoltaic and Thermal")
cols = [("Photovoltaic (PV)", "Sunlight → electricity",
         ["Rapid development and falling costs"],
         ["Conversion efficiency only 10–20 %", "Efficiency drops as cell temperature rises"]),
        ("Solar thermal", "Sunlight → heat in a working fluid",
         ["Water heating, cooling and desalination", "Industrial process heat",
          "Power generation through thermodynamic cycles"], None)]
for i, (head, conv, pros, cons) in enumerate(cols):
    x = 0.6 + i * 6.35
    header(b3, x, 1.2, 5.75, 0.6, head)
    text(b3, x, 1.9, 5.75, 0.5, conv, size=19, bold=True, color=NAVY, align=PP_ALIGN.CENTER, space=0)
    text(b3, x + 0.1, 2.5, 5.6, 1.6, pros, size=17, bullet=True)
    if cons:
        rect(b3, x, 3.75, 5.75, 1.6, ROSE)
        text(b3, x + 0.15, 3.8, 5.5, 0.45, "Limitation", size=17, bold=True, color=RED, space=0)
        text(b3, x + 0.15, 4.25, 5.5, 1.1, cons, size=17, bullet=True, space=4)
boxed(b3, 0.6, 5.7, 12.1, 0.95, "Concentrating solar thermal collectors focus direct radiation on a small "
      "receiver and reach higher operating temperatures (Olia 2019; Dupeyrat 2014)", size=17,
      align=PP_ALIGN.CENTER)

# B4: concentrating collectors (thesis p. 24-27, Fig. 1-2, Table 1-1)
b4 = new_slide("Concentrating Solar Collectors")
_p = picture(b4, FIG12, 0.4, 1.2, max_w=7.5, max_h=4.6)
text(b4, 0.4, 1.25 + _p.height / EMU, 7.5, 0.4, "Classification of solar collectors (Olia 2019)", size=14,
     align=PP_ALIGN.CENTER, space=0)
text(b4, 8.2, 1.3, 4.8, 4.4, [
    "**Line focus:** parabolic trough, linear Fresnel; concentration below 100",
    "**Point focus:** solar tower, parabolic dish; concentration above 1000, two-axis tracking",
    "**Parabolic trough:** single-axis tracking, medium-to-high temperatures, largest share of the "
    "concentrating solar thermal market (IRENA 2015)"], size=17, bullet=True, space=14)

# ===================================================== NEW LITERATURE SLIDE
lit2 = new_slide("Passive Inserts in PTSC Receivers")
tb = lit2.shapes.add_table(5, 4, inch(0.6), inch(1.3), inch(7.4), inch(3.2)).table
data = [["Insert", "Nu/Nu₀", "f/f₀", "PEC"],
        ["Inserted rods", "13.00", "–", "6.03"],
        ["Perforated plates", "7.12", "12.75", "3.05"],
        ["Conical strips", "6.50", "14.00", "2.70"],
        ["Wavy tape", "4.17", "–", "2.44"]]
widths = [3.2, 1.4, 1.4, 1.4]
for j, wv in enumerate(widths):
    tb.columns[j].width = inch(wv)
for i, row in enumerate(data):
    tb.rows[i].height = inch(0.64)
    for j, v in enumerate(row):
        c = tb.cell(i, j)
        c.text = v
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        r = c.text_frame.paragraphs[0].runs[0]
        c.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
        r.font.name = FONT; r.font.size = Pt(17); r.font.bold = (i == 0)
        r.font.color.rgb = WHITE if i == 0 else INK
        c.fill.solid(); c.fill.fore_color.rgb = NAVY if i == 0 else (PALE if i % 2 else WHITE)
text(lit2, 0.6, 4.6, 7.4, 0.4, "Average values compiled by Nazir 2021", size=14,
     align=PP_ALIGN.CENTER, space=0)
text(lit2, 8.4, 1.3, 4.5, 3.6, [
    "Large Nusselt-number gains come with friction factor ratios above 10",
    "Wall-detached tapes let part of the flow bypass the insert: thermal enhancement 4–68 % "
    "(Mwesigye 2016a)"], size=17, bullet=True, space=14)
boxed(lit2, 0.6, 5.35, 12.1, 1.2, "A central insert that keeps an open annular gap and a hollow core is a "
      "route to mixing near the heated wall with a limited pressure-drop penalty", size=18,
      align=PP_ALIGN.CENTER)

# ============================================================ EXISTING SLIDES
# --- old 4 PTSC: unchanged content.
# --- old 5 LCR: moved to Methodology; replace the box text with the thesis description.
s5 = S[4]
set_text(shp(s5, 24), "Upper half: uniform flux.  Lower half, facing the mirror: concentrated, non-uniform "
         "flux from ray tracing, applied as a user-defined function (Mwesigye 2014)")

# --- old 6: literature; combined box without the excluded study.
s6 = S[5]
set_text(shp(s6, 26), "Combined geometry + improved fluid: converging–diverging tube with Al₂O₃ "
         "oil, ηth +4.25 % (Bellos 2016); twisted tape with Al₂O₃/water, ηth 72.26 % vs "
         "71.09 % (Khan 2020)")

# --- old 8 research gap: closing statement without the excluded study.
s8 = S[7]
set_text(shp(s8, 21), "This study: hollow twisted square promoter with hybrid nanofluids, judged on thermal, "
         "hydraulic and second-law indicators together")

# --- old 9 objectives: operating strip moves to the study plan (Methodology).
s9 = S[8]
strip = shp(s9, 31)
strip_el = copy.deepcopy(strip._element)
delete(strip)

# --- old 11 physical model: no symbol list.
s11 = S[10]
set_text(shp(s11, 24), "One full turn of the square section per pitch length")

# --- old 12 governing equations: labels, no symbol list, readable model box.
s12 = S[11]
delete(shp(s12, 23))
delete(shp(s12, 25))
labels = ["Continuity", "Momentum", "Energy", "Turbulent viscosity"]
ys = [1.35, 2.55, 3.75, 4.95]
for sid, lab, yc in zip((19, 20, 21, 22), labels, ys):
    pic = shp(s12, sid)
    h = pic.height / EMU
    place(pic, x=3.0, y=yc + 0.35 - h / 2)
    rect(s12, 0.4, yc, 2.4, 0.7, NAVY)
    text(s12, 0.4, yc, 2.4, 0.7, lab, size=16, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, space=0)
box = shp(s12, 24)
place(box, x=9.0, y=1.15, w=3.95, h=5.75)
header(s12, 9.0, 1.15, 3.95, 0.6, "Models and Assumptions", size=19)
text(s12, 9.1, 1.9, 3.75, 4.9, [
    "ANSYS Fluent, finite volume, RANS",
    "Steady, incompressible, turbulent",
    "Realizable k–ε, enhanced wall treatment",
    "Discrete ordinates radiation",
    "Single-phase homogeneous nanofluid",
    "SIMPLE, PRESTO, second-order upwind",
    "Residuals 10⁻⁶ (continuity), 10⁻⁸ (others)"], size=16, bullet=True, space=9)

# --- old 14 mesh: large y+ contour with its description below.
s14 = S[13]
mesh = shp(s14, 19)
place(mesh, x=0.4, y=1.05, w=5.6, h=5.6 * mesh.height / mesh.width)
mh = mesh.height / EMU
cap = shp(s14, 20)
place(cap, x=0.4, y=1.05 + mh, w=5.6, h=0.35)
set_text(cap, "Adopted mesh: 4,392,771 elements, 1,699,142 nodes")
tbl = shp(s14, 21)
place(tbl, x=0.4, y=1.05 + mh + 0.4, w=5.6)
t = tbl.table
for row in t.rows:
    row.height = inch(0.3)
    for c in row.cells:
        c.margin_top = c.margin_bottom = Emu(18288)
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(13)
delete(shp(s14, 22))
yp = shp(s14, 23)
place(yp, y=1.1, h=4.65, w=4.65 * yp.width / yp.height)
place(yp, x=6.3 + (6.65 - yp.width / EMU) / 2)
d = shp(s14, 24)
delete(d)
text(s14, 6.3, 5.85, 6.65, 0.9, "y⁺ on the promoter wall: 0.014–0.074, highest at the four corners; "
     "well below the y⁺ ≈ 1 target of enhanced wall treatment", size=15,
     align=PP_ALIGN.CENTER, space=0)

# --- old 15 property models: useful model information instead of symbols.
s15 = S[14]
delete(shp(s15, 23))
rect(s15, 0.5, 4.1, 6.6, 2.75, LIGHT)
text(s15, 0.65, 4.15, 6.3, 0.45, "Shape-dependent k and μ models (Timofeeva 2009)", size=17,
     bold=True, color=NAVY, space=0)
text(s15, 0.65, 4.65, 6.3, 2.2, [
    "Brick-shaped particles, 50 nm",
    "Cₖ = 3.37 for k;  a = 1.9, b = 471.4 for μ",
    "Mixture rules for ρ and Cp",
    "Same k and μ for all three hybrids at the same φ"], size=16, bullet=True, space=6)
set_text(shp(s15, 25), "Syltherm 800: temperature-dependent polynomial properties")

# --- old 16 performance parameters: cards with one-line meanings.
s16 = S[15]
delete(shp(s16, 24))
rows16 = [(19, "Heat transfer and friction", "Nu: convective heat transfer;  f: flow resistance"),
          (20, "Performance evaluation criterion", "PEC > 1: heat-transfer gain outweighs the friction "
               "penalty; PECh uses h"),
          (21, "Entropy generation", "Be → 1: heat-transfer irreversibility dominates;  Ns < 1: "
               "less entropy than the smooth tube"),
          (22, "Thermal efficiency", "Useful heat after ambient loss and pumping power, per incident "
               "solar energy"),
          (23, "Exergetic efficiency", "Useful exergy gained by the fluid per exergy of the sunlight")]
for i, (sid, lab, mean) in enumerate(rows16):
    y = 1.12 + i * 1.17
    rect(s16, 0.4, y, 12.55, 1.05, PALE if i % 2 == 0 else WHITE)
    rect(s16, 0.4, y, 2.45, 1.05, NAVY)
    text(s16, 0.4, y, 2.45, 1.05, lab, size=15, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, space=0)
    pic = shp(s16, sid)
    ar = pic.width / pic.height
    w = min(6.1, 0.85 * ar)
    h = w / ar
    place(pic, x=3.0, y=y + (1.05 - h) / 2, w=w, h=h)
    pic._element.getparent().remove(pic._element)
    s16.shapes._spTree.append(pic._element)
    text(s16, 9.25, y, 3.65, 1.05, mean, size=14, anchor=MSO_ANCHOR.MIDDLE, space=0)

# --- old 20 study plan: stage labels above the chain; operating conditions strip.
s20 = S[19]
for sid in (37, 38):
    lab = shp(s20, sid)
    lab.top = inch(1.0)
for sid in (19, 22, 25, 28, 31, 34):
    shp(s20, sid).top = inch(1.65)
for sid in (20, 23, 26, 29, 32, 35):
    shp(s20, sid).top = inch(1.7)
for sid in (21, 24, 27, 30, 33, 36):
    shp(s20, sid).top = inch(3.05)
rect(s20, 0.45, 1.5, 6.25, 0.04, NAVY)
rect(s20, 6.85, 1.5, 4.2, 0.04, NAVY)
s20.shapes._spTree.append(strip_el)
st = s20.shapes[-1]
place(st, x=0.6, y=4.35, w=12.1, h=0.5)
r0 = st.text_frame.paragraphs[0].runs[0]
r0.text = "Operating conditions:  " + r0.text
shp(s20, 39).top = inch(5.15)
shp(s20, 40).top = inch(5.23)

# --- old 22 twist pitch: mean PEC per pitch, 200 mm highlighted.
s22 = S[21]
for k, (pid, cid) in enumerate(((25, 26), (27, 28), (29, 30))):
    pic = shp(s22, pid)
    cx = 2.375 + k * 4.25
    place(pic, h=2.95, w=2.95 * pic.width / pic.height)
    place(pic, x=cx - pic.width / EMU / 2, y=2.22)
    place(shp(s22, cid), y=5.17)
src_tbl = shp(S[23], 31)
el = copy.deepcopy(src_tbl._element)
s22.shapes._spTree.append(el)
nt = s22.shapes[-1]
place(nt, x=0.6, y=5.72)
T = nt.table
for j, v in enumerate(["Pt (mm)", "200", "300", "400"]):
    table_cell(T.cell(0, j), v)
for j, v in enumerate(["Mean PEC", "1.161", "1.160", "1.159"]):
    table_cell(T.cell(1, j), v)
table_cell(T.cell(1, 1), "1.161", bold=True, fill=GOLD)
table_cell(T.cell(0, 1), "200", bold=True)
place(shp(s22, 31), x=6.55, y=5.62, w=6.15, h=1.3)
place(shp(s22, 32), x=6.67, y=5.68, w=5.91, h=1.18)
set_text(shp(s22, 32), "PEC ≈ 1.27 at Re = 5,000 falls to ≈ 1.12 at Re = 30,000; the pitches differ "
         "by only 0.02–0.25 %, and Pt = 200 mm is carried forward")

# --- old 31 thermal efficiency: comparison without the excluded study.
s31 = S[30]
old = shp(s31, 21)
x, y, w = old.left / EMU, old.top / EMU, old.width / EMU
delete(old)
picture(s31, BARS, x, y + 0.1, w=w)
set_text(shp(s31, 22), "This work (Re = 5,000–30,000) vs Song 2014")

# ============================================================ ORDER AND SECTIONS
order = [(S[0], None), (S[1], None),
         (b1, 0), (b2, 0), (b3, 0), (b4, 0), (S[3], 0), (S[7], 0), (S[8], 0),
         (S[5], 1), (lit2, 1),
         (S[10], 2), (S[11], 2), (S[4], 2), (S[12], 2), (S[13], 2), (S[14], 2), (S[15], 2),
         (S[16], 2), (S[17], 2), (S[18], 2), (S[19], 2)]
order += [(S[i], 3) for i in range(21, 33)]
order += [(S[34], 4), (S[35], 4), (S[36], 4)]

keep = {id(s) for s, _ in order}
sldIdLst = prs.slides._sldIdLst
id_of = {}
for sldId in list(sldIdLst):
    rid = sldId.get("{%s}id" % ns["r"])
    id_of[id(prs.part.related_part(rid).slide)] = sldId
for sldId in list(sldIdLst):
    sldIdLst.remove(sldId)
for s in list(S) + [b1, b2, b3, b4, lit2]:
    if id(s) not in keep:
        prs.part.drop_rel(id_of[id(s)].get("{%s}id" % ns["r"]))
for s, _ in order:
    sldIdLst.append(id_of[id(s)])

N = len(order)
for n, (s, sec) in enumerate(order, 1):
    set_tabs(s, sec)
    for sh in s.shapes:
        if sh.has_text_frame and sh.left > 12 * EMU and sh.top > 7 * EMU and "/" in sh.text_frame.text:
            set_text(sh, f"{n} / {N}")

# Outline items
out = S[1]
for sid, name in zip((19, 22, 25, 28, 31), SECTIONS):
    set_text(shp(out, sid), name)

prs.save(sys.argv[2])
print("slides:", N)
