"""Exergy figure in the thesis style (Inter font, red/blue/green, round markers, zoom inset).

Reads the recalculated workbook so the figure always matches the sheet.
Usage: python3 build_exergy_figure.py WORKBOOK.xlsx OUT.png
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import openpyxl
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
ws = wb["Exergy"]
rows = {}
for r in range(2, 11):
    case, T, x, status, eta = ws.cell(r, 1).value, ws.cell(r, 2).value, ws.cell(r, 3).value, ws.cell(r, 4).value, ws.cell(r, 15).value
    rows.setdefault(case, []).append((x, eta, status))

plt.rcParams.update({"font.family": "Inter", "font.size": 13})
COL = {"Smooth + Syltherm-800": "#C20E0E", "Improved + Syltherm-800": "#006CBE", "Improved + Ag-MgO @1%": "#06B254"}
fig, ax = plt.subplots(figsize=(6.5, 5.2), dpi=250)


SIZE = {"Smooth + Syltherm-800": 1.35, "Improved + Syltherm-800": 1.1, "Improved + Ag-MgO @1%": 0.85}


def draw(a, ms0, lw):
    for case, pts in rows.items():
        c = COL[case]
        ms = ms0 * SIZE[case]
        for (x0, y0, s0), (x1, y1, s1) in zip(pts[:-1], pts[1:]):
            both_actual = s0 == "ACTUAL" and s1 == "ACTUAL"
            a.plot([x0, x1], [y0, y1], color=c, lw=lw, ls="-" if both_actual else (0, (4, 2.5)), zorder=2)
        for x, y, s in pts:
            if s == "ACTUAL":
                a.plot(x, y, "o", ms=ms, color=c, zorder=3)
            else:
                a.plot(x, y, "o", ms=ms, mfc="white", mec=c, mew=2.2, zorder=3)


draw(ax, 9.5, 2.6)
ax.set_xlim(0.05, 0.35)
ax.set_ylim(15, 55)
ax.set_xticks([0.1, 0.2, 0.3])
ax.set_xlabel(r"(T$_{in}$ $-$ T$_{amb}$)/I$_{b}$", fontsize=17, fontweight="bold")
ax.set_ylabel("eta_ex (%)", fontsize=17, fontweight="bold")
for t in ax.get_xticklabels() + ax.get_yticklabels():
    t.set_fontweight("bold")
    t.set_fontsize(13)
ax.text(0.06, 54, "Re = 5,000\n$\\varphi$ = 1 %\nMixing ratio 50:50", fontsize=12, va="top")
handles = [Line2D([0], [0], color=c, marker="o", ms=9, lw=2.6, label=k) for k, c in COL.items()]
handles += [Line2D([0], [0], color="#555", marker="o", ms=9, mfc="white", mew=2, lw=1.8, ls=(0, (4, 2.5)),
                   label="Open marker, dashed: predicted")]
ax.legend(handles=handles, loc="lower right", fontsize=10.5, frameon=True, framealpha=0.95)

# zoom inset at 500 K, where the three cases separate slightly
ins = ax.inset_axes([0.07, 0.53, 0.30, 0.26])
draw(ins, 7, 2.0)
ins.set_xlim(0.19, 0.21)
ins.set_ylim(36.3, 36.95)
ins.set_xticks([])
ins.set_yticks([36.4, 36.6, 36.8])
for t in ins.get_yticklabels():
    t.set_fontsize(9)
    t.set_fontweight("bold")
rect = Rectangle((0.19, 36.3), 0.02, 0.65, fill=False, ec="black", lw=1)
# zoom lines (data coordinates of the main axes to the inset corners)
ax.indicate_inset_zoom(ins, edgecolor="black", alpha=1.0, lw=1)
fig.tight_layout()
fig.savefig(sys.argv[2], dpi=250)
print("saved", sys.argv[2])
