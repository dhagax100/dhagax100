import sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif"], "mathtext.fontset": "stix"})
A = Image.open(f"{src}/769.png").convert("RGB").crop((380, 60, 1600, 860))
B = Image.open(f"{src}/768.png").convert("RGB").crop((60, 125, 1565, 785))
C = Image.open(f"{src}/770.png").convert("RGB").crop((250, 110, 1540, 800))
fig = plt.figure(figsize=(16, 10), dpi=200)
ax_a = fig.add_axes([0.01, 0.40, 0.49, 0.56]); ax_c = fig.add_axes([0.51, 0.40, 0.48, 0.56])
ax_b = fig.add_axes([0.10, 0.07, 0.80, 0.30])
kw = dict(fontsize=15, fontweight="bold", color="#1A1A1A",
          arrowprops=dict(arrowstyle="-|>", color="#1F3864", lw=1.8))
def lab(ax, text, xy, xyt, off):
    ax.annotate(text, xy=(xy[0]-off[0], xy[1]-off[1]), xytext=(xyt[0]-off[0], xyt[1]-off[1]), **kw)
for ax, im in ((ax_a, A), (ax_b, B), (ax_c, C)):
    ax.imshow(im); ax.axis("off")
oA = (380, 60)
lab(ax_a, "Absorber tube", (1250, 140), (1080, 30), oA)
lab(ax_a, "Hollow twisted square\npromoter (HTSP)", (840, 520), (1150, 640), oA)
lab(ax_a, "Hollow core", (690, 470), (400, 230), oA)
lab(ax_a, "Annular gap", (640, 720), (420, 820), oA)
ax_a.set_title("(a) Isometric view", fontsize=17, y=-0.06)
oC = (250, 110)
lab(ax_c, "$d_{po}$ (outer side)", (348, 520), (260, 300), oC)
lab(ax_c, "$d_{pi}$ (inner side)", (440, 540), (560, 760), oC)
lab(ax_c, "$t_p$ (wall thickness)", (300, 570), (270, 740), oC)
lab(ax_c, "Absorber tube, $d_{ti}$", (1375, 380), (1150, 170), oC)
ax_c.set_title("(c) Promoter geometry", fontsize=17, y=-0.06)
oB = (60, 125)
lab(ax_b, "Absorber tube", (1300, 350), (1250, 215), oB)
lab(ax_b, "Twisted promoter", (920, 470), (700, 230), oB)
lab(ax_b, "Tube axis", (300, 475), (150, 380), oB)
ax_b.text((1565-60)/2, 700-125, "Twist pitch, $P_t$ = 200, 300, 400 mm", ha="center",
          fontsize=16, fontweight="bold", color="#1F3864")
ax_b.set_title("(b) Side view", fontsize=17, y=-0.17)
fig.savefig(out, dpi=200, facecolor="white")
