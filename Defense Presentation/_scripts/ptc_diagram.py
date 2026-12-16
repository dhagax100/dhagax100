"""Original explanatory diagram of a parabolic trough collector and its receiver.
Static PNG plus animated GIF (flow, heat flux and heat spread move in slideshow mode).
Usage: python3 ptc_diagram.py OUT_PNG OUT_GIF
Size 7.6 x 4.55 in so that labels print at 12 pt on the slide."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, FancyArrow, FancyBboxPatch, Rectangle
from PIL import Image

NAVY, GOLD, ORANGE = "#1F3864", "#E8A800", "#F08A1C"
plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman"]})
FLUID = LinearSegmentedColormap.from_list("f", ["#2F6DB5", "#8DB9E3", "#F3DDB5", "#EE8B5B", "#C0392B"])
WALLB = LinearSegmentedColormap.from_list("wb", ["#D9742B", "#8E1B10"])
WALLT = LinearSegmentedColormap.from_list("wt", ["#A0A5AB", "#C98B6B"])
FOC = (17.0, 16.0)


def mirror_y(x):
    return 6 + (x - 17) ** 2 / 40.0


def draw(t=0.0):
    fig = plt.figure(figsize=(7.6, 4.55), dpi=150)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 76)
    ax.set_ylim(0, 45.5)
    ax.axis("off")
    ax.set_aspect("equal")

    def lab(text, xy, tip=None, color="#1A1A1A", ha="center", size=12, bold=True):
        kw = dict(fontsize=size, fontweight="bold" if bold else "normal", color=color, ha=ha, va="center",
                  bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9), zorder=12)
        if tip is None:
            ax.text(xy[0], xy[1], text, **kw)
        else:
            ax.annotate(text, xy=tip, xytext=xy, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.4, shrinkA=0, shrinkB=1), **kw)

    # ---------- left: trough cross-section ----------
    ax.add_patch(Circle((17, 41), 2.4, color=GOLD, zorder=4))
    for a in np.linspace(0, 2 * np.pi, 13)[:-1]:
        ax.plot([17 + 3.1 * np.cos(a), 17 + 4.4 * np.cos(a)], [41 + 3.1 * np.sin(a), 41 + 4.4 * np.sin(a)], color=GOLD, lw=2, zorder=3)
    lab("Sun", (22.5, 41.6), ha="left")
    xs = [4, 7, 10, 12.5, 21.5, 24, 27, 30]
    dash_off = (t * 6) % 6
    for x in xs:
        ym = mirror_y(x)
        ax.plot([x, x], [36, ym], color=GOLD, lw=1.6, ls=(dash_off, (3, 3)), zorder=3)
        ax.plot([x, FOC[0]], [ym, FOC[1]], color=ORANGE, lw=1.6, ls=(dash_off, (3, 3)), zorder=3)
    X = np.linspace(3, 31, 120)
    ax.plot(X, mirror_y(X), color=NAVY, lw=5, solid_capstyle="round", zorder=5)
    ax.plot(X, mirror_y(X) - 0.7, color="#7C8DB0", lw=2, zorder=4)
    ax.add_patch(Circle(FOC, 3.2, fc="#EAF4FB", ec="#7FB3D5", lw=2, zorder=6))
    ax.add_patch(Circle(FOC, 2.0, fc="#6B7280", ec="#4B5563", lw=1, zorder=7))
    ax.add_patch(Circle(FOC, 1.35, fc="#4F86C6", ec="none", zorder=8))
    ax.add_patch(Circle(FOC, 4.4, fc="none", ec="#94A3B8", lw=1.3, ls="--", zorder=6))
    lab("Parabolic mirror", (17, 2.6))
    lab("Receiver", (8.5, 21.5), tip=(13.7, 17.2))

    # ---------- right panel ----------
    ax.add_patch(FancyBboxPatch((32.5, 0.6), 43, 43.6, boxstyle="round,pad=0.2,rounding_size=1.2", fc="white", ec="#CBD5E1", lw=1.2, zorder=1))
    ax.plot([FOC[0] + 3.1, 32.5], [FOC[1] + 3.1, 32.3], color="#94A3B8", lw=1, ls="--", zorder=1)
    ax.plot([FOC[0] + 3.1, 32.5], [FOC[1] - 3.1, 12.0], color="#94A3B8", lw=1, ls="--", zorder=1)
    # glass envelope
    ax.add_patch(FancyBboxPatch((39.2, 12.2), 30.6, 19.4, boxstyle="round,pad=0,rounding_size=1.5", fc="#EAF4FB", ec="#7FB3D5", lw=2.2, zorder=2))
    # fluid with gradient and boundary layer
    grad = np.linspace(0, 1, 300).reshape(1, -1)
    ax.imshow(grad, extent=(40, 69, 15.6, 28.4), cmap=FLUID, aspect="auto", zorder=3, origin="lower")
    n = 40
    bl = np.zeros((n, 2, 4)); bl[..., 0], bl[..., 1], bl[..., 2] = 0.9, 0.3, 0.15
    bl[:, :, 3] = np.linspace(0.65, 0, n)[:, None]
    ax.imshow(bl, extent=(40, 69, 15.6, 19.6), aspect="auto", zorder=4, origin="lower")
    bt = bl.copy(); bt[:, :, 3] = np.linspace(0.0, 0.28, n)[:, None]
    ax.imshow(bt, extent=(40, 69, 24.4, 28.4), aspect="auto", zorder=4, origin="lower")
    # walls
    ax.imshow(grad, extent=(40, 69, 14.5, 15.6), cmap=WALLB, aspect="auto", zorder=5, origin="lower")
    ax.imshow(grad, extent=(40, 69, 28.4, 29.5), cmap=WALLT, aspect="auto", zorder=5, origin="lower")
    # flux arrows from the mirror
    off = (t * 3) % 3
    for x in np.arange(43, 68, 4.0):
        y0 = 4.6 + off
        ax.add_patch(FancyArrow(x, y0 - 1.2, 0, 9.3 - off, width=0.9, head_width=2.3, head_length=1.7, length_includes_head=True, fc=ORANGE, ec="none", zorder=6))
    lab("Concentrated sunlight from the mirror", (54.5, 2.4))
    # heat spreading slowly into the fluid
    for k, x in enumerate(np.arange(45, 68, 4.5)):
        a = 0.35 + 0.4 * (0.5 + 0.5 * np.sin(2 * np.pi * (t - 0.12 * k)))
        ax.add_patch(FancyArrow(x, 15.9, 0, 3.0, width=0.5, head_width=1.4, head_length=1.1, length_includes_head=True, fc="#7B1E12", ec="none", alpha=a, zorder=6))
    lab("Heat spreads slowly into the fluid", (55, 21.7))
    lab("Fluid (Syltherm 800)", (55, 25.9))
    # moving fluid particles
    rng = np.random.default_rng(4)
    px0 = rng.uniform(0, 29, 24); py = rng.uniform(17.2, 27.4, 24)
    px = 40 + (px0 + t * 29) % 29
    ax.scatter(px, py, s=14, c=FLUID((px - 40) / 29), edgecolors="white", linewidths=0.5, zorder=7)
    # flow arrows
    ax.add_patch(FancyArrow(32.8, 22, 6.2, 0, width=1.6, head_width=3.6, head_length=2.2, length_includes_head=True, fc="#2F6DB5", ec="none", zorder=6))
    ax.add_patch(FancyArrow(69.8, 22, 5.6, 0, width=1.6, head_width=3.6, head_length=2.2, length_includes_head=True, fc="#C0392B", ec="none", zorder=6))
    lab("Inlet\ncolder", (35.8, 27.6), color="#2F6DB5")
    lab("Outlet\nhotter", (72.6, 27.6), color="#C0392B")
    lab("Hot wall", (36.3, 10.4), tip=(41.2, 14.9), color="#8E1B10")
    lab("Glass envelope (not modelled)", (47.8, 40.6), tip=(47.8, 31.4))
    lab("Absorber tube wall", (66.2, 38.0), tip=(64, 29.6))
    return fig


if __name__ == "__main__":
    out_png, out_gif = sys.argv[1], sys.argv[2]
    fig = draw(0.0)
    fig.savefig(out_png, dpi=300, facecolor="white")
    plt.close(fig)
    frames = []
    N = 30
    for k in range(N):
        fig = draw(k / N)
        fig.canvas.draw()
        arr = np.asarray(fig.canvas.buffer_rgba())[..., :3]
        frames.append(Image.fromarray(arr).quantize(colors=200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
        plt.close(fig)
    frames[0].save(out_gif, save_all=True, append_images=frames[1:], duration=70, loop=0, optimize=True, disposal=2)
    print("saved", out_png, out_gif)
