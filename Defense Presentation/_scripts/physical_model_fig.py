"""Physical model figure built from the three CAD images (used exactly as supplied; only cropped and labelled).
Usage: python3 physical_model_fig.py IMAGE_DIR OUT.png   (IMAGE_DIR holds 768.png, 769.png, 770.png)
Sized for the slide: 8.4 x 5.25 in, so labels print at 12 pt or more when placed at 7.7 in wide."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif"], "mathtext.fontset": "stix"})
A = Image.open(f"{src}/769.png").convert("RGB").crop((380, 60, 1600, 860))
B = Image.open(f"{src}/768.png").convert("RGB").crop((60, 125, 1565, 785))
C = Image.open(f"{src}/770.png").convert("RGB").crop((250, 110, 1540, 800))
fig = plt.figure(figsize=(8.4, 5.25), dpi=400)
ax_a = fig.add_axes([0.01, 0.46, 0.50, 0.52])
ax_c = fig.add_axes([0.52, 0.46, 0.47, 0.52])
ax_b = fig.add_axes([0.17, 0.10, 0.66, 0.30])
for ax, im in ((ax_a, A), (ax_b, B), (ax_c, C)):
    ax.imshow(im)
    ax.axis("off")
ARROW = dict(arrowstyle="-|>", color="#1F3864", lw=1.8)
BOX = dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.88)


def lab(ax, text, tip, pos, ha="center"):
    ax.annotate(text, xy=tip, xytext=pos, fontsize=13, fontweight="bold", color="#1A1A1A", ha=ha, va="center",
                bbox=BOX, arrowprops=ARROW)


lab(ax_a, "Absorber tube", (870, 85), (640, 40))
lab(ax_a, "Hollow core", (310, 410), (200, 120))
lab(ax_a, "Promoter (HTSP)", (460, 470), (900, 640))
lab(ax_a, "Annular gap", (262, 665), (230, 760))
ax_a.text(0.5, -0.04, "(a) Isometric view", transform=ax_a.transAxes, ha="center", va="top", fontsize=13)
lab(ax_c, "$d_{po}$", (98, 410), (70, 190))
lab(ax_c, "$d_{pi}$", (190, 430), (330, 640))
lab(ax_c, "$t_p$", (50, 460), (60, 600))
lab(ax_c, "Absorber tube, $d_{ti}$", (1125, 270), (900, 60))
ax_c.text(0.5, -0.04, "(c) Promoter geometry", transform=ax_c.transAxes, ha="center", va="top", fontsize=13)
lab(ax_b, "Twisted promoter", (860, 345), (640, 110))
lab(ax_b, "Absorber tube", (1240, 225), (1250, 80))
ax_b.text(0.5, -0.03, "(b) Side view:  twist pitch $P_t$ = 200, 300, 400 mm", transform=ax_b.transAxes, ha="center", va="top", fontsize=13)
fig.savefig(out, dpi=400, facecolor="white")
