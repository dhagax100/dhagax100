"""Isometric parabolic trough (3D scene) + cut-open receiver, static PNG and animated GIF.
Usage: python3 ptc_diagram3d.py OUT_PNG OUT_GIF
The 3D scene (mirror, supports, receiver tube) is rendered once; rays, labels, the zoomed
cutaway and all moving parts are drawn on top in 2D so they can animate."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, LinearSegmentedColormap
from matplotlib.patches import Circle, FancyArrow, FancyBboxPatch
from PIL import Image

NAVY, GOLD, ORANGE = "#1F3864", "#E8A800", "#F08A1C"
plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman"]})
FLUID = LinearSegmentedColormap.from_list("f", ["#2F6DB5", "#8DB9E3", "#F3DDB5", "#EE8B5B", "#C0392B"])
WALLB = LinearSegmentedColormap.from_list("wb", ["#D9742B", "#8E1B10"])
WALLT = LinearSegmentedColormap.from_list("wt", ["#A0A5AB", "#C98B6B"])
DPI = 150
W3, H3 = 3.2, 4.55          # size of the 3D image in inches
F, LEN = 1.0, 5.0           # focal length, trough length (model units)
ELEV, AZIM = 24, -58


def build_scene():
    fig = plt.figure(figsize=(W3, H3), dpi=DPI)
    fig.patch.set_alpha(0)
    ax = fig.add_axes([0, 0, 1, 1], projection="3d", computed_zorder=False)
    ax.set_facecolor((0, 0, 0, 0))
    ax.set_axis_off()
    ax.view_init(elev=ELEV, azim=AZIM)
    ax.set_xlim(-2.6, 2.6); ax.set_ylim(-0.4, LEN + 0.4); ax.set_zlim(-1.6, 3.4)
    ax.set_box_aspect((5.2, LEN + 0.8, 5.0), zoom=1.2)
    # mirror: parabolic cylinder shaded with a light source
    x = np.linspace(-2, 2, 60)
    y = np.linspace(0, LEN, 30)
    X, Y = np.meshgrid(x, y)
    Z = X ** 2 / (4 * F)
    ls = LightSource(azdeg=300, altdeg=50)
    base = np.ones(X.shape + (3,)) * np.array([0.62, 0.74, 0.88])
    shade = ls.shade_normals(np.dstack((-X / (2 * F), np.zeros_like(X), np.ones_like(X))) / np.sqrt(1 + (X / (2 * F)) ** 2)[..., None], fraction=0.9)
    rgb = base * (0.78 + 0.32 * shade[..., None])
    rgb = np.clip(rgb, 0, 1)
    ax.plot_surface(X, Y, Z, facecolors=rgb, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=False, zorder=1)
    # panel lines on the mirror
    for yy in np.linspace(0, LEN, 6):
        ax.plot(x, np.full_like(x, yy), x ** 2 / (4 * F), color="#5A6E8C", lw=0.6, zorder=2)
    ax.plot(np.zeros(2), [0, LEN], [0, 0], color="#5A6E8C", lw=0.6, zorder=2)
    # supports
    for yy in (0.6, LEN - 0.6):
        ax.plot([0, 0], [yy, yy], [-1.5, 0], color="#4B5563", lw=3, zorder=1)
        ax.plot([-0.9, 0.9], [yy, yy], [-1.5, -1.5], color="#4B5563", lw=3, zorder=1)
    for yy in (0.0, LEN / 2, LEN):
        ax.plot([0, 0], [yy, yy], [0, F - 0.17], color="#374151", lw=1.6, zorder=3)
    # receiver tube and glass envelope (cylinders along y)
    th = np.linspace(0, 2 * np.pi, 36)
    yy = np.linspace(-0.25, LEN + 0.25, 12)
    TH, YY = np.meshgrid(th, yy)
    for r, col, alpha, zo in ((0.10, "#4B5563", 1.0, 4), (0.17, "#BFE0F5", 0.35, 5)):
        ax.plot_surface(r * np.cos(TH), YY, F + r * np.sin(TH), color=col, alpha=alpha, linewidth=0, antialiased=True, shade=True, zorder=zo)
    fig.canvas.draw()

    def proj(px, py, pz):
        from mpl_toolkits.mplot3d import proj3d
        x2, y2, _ = proj3d.proj_transform(px, py, pz, ax.get_proj())
        d = ax.transData.transform((x2, y2))
        return d[0] / DPI * 10, d[1] / DPI * 10      # overlay units (0.1 in), origin bottom-left

    img = np.asarray(fig.canvas.buffer_rgba()).copy()
    plt.close(fig)
    return img, proj


IMG3D, PROJ = build_scene()
# projected rays: (start, mirror hit, focal-line point)
RAYS = []
for yy in (1.4, 3.7):
    for xx in (-1.6, -0.9, 0.9, 1.6):
        zm = xx ** 2 / (4 * F)
        RAYS.append((PROJ(xx, yy, 3.3), PROJ(xx, yy, zm), PROJ(0, yy, F)))
END = PROJ(0, LEN + 0.25, F)
FAR = PROJ(0, LEN, F)


def draw(t=0.0):
    fig = plt.figure(figsize=(7.6, 4.55), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 76); ax.set_ylim(0, 45.5); ax.axis("off"); ax.set_aspect("equal")

    def lab(text, xy, tip=None, color="#1A1A1A", ha="center", size=12):
        kw = dict(fontsize=size, fontweight="bold", color=color, ha=ha, va="center",
                  bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9), zorder=12)
        if tip is None:
            ax.text(xy[0], xy[1], text, **kw)
        else:
            ax.annotate(text, xy=tip, xytext=xy, arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.4, shrinkA=0, shrinkB=1), **kw)

    # ----- left: 3D scene with animated rays
    ax.imshow(IMG3D, extent=(0, W3 * 10, 0, H3 * 10), zorder=2, aspect="auto")
    off = (t * 6) % 6
    for s, m, f in RAYS:
        ax.plot([s[0], m[0]], [s[1], m[1]], color=GOLD, lw=1.4, ls=(off, (3, 3)), zorder=6)
        ax.plot([m[0], f[0]], [m[1], f[1]], color=ORANGE, lw=1.4, ls=(off, (3, 3)), zorder=6)
    sx, sy = 16.0, 42.2
    ax.add_patch(Circle((sx, sy), 2.3, color=GOLD, zorder=7))
    for a in np.linspace(0, 2 * np.pi, 13)[:-1]:
        ax.plot([sx + 3.0 * np.cos(a), sx + 4.2 * np.cos(a)], [sy + 3.0 * np.sin(a), sy + 4.2 * np.sin(a)], color=GOLD, lw=2, zorder=7)
    lab("Sun", (23.5, 42.6), ha="left")
    lab("Parabolic mirror", (13.5, 3.2), tip=PROJ(0.3, 0.6, 0.03))
    lab("Receiver tube\non the focal line", (9.0, 31.5), tip=PROJ(0, 4.6, F))
    # dimension arrow for the length
    p0, p1 = PROJ(2.45, 0.0, -0.1), PROJ(2.45, LEN, -0.1)
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="<->", color="#374151", lw=1.4), zorder=9)
    ang = np.degrees(np.arctan2(p1[1] - p0[1], p1[0] - p0[0]))
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    ax.text(mx + 1.2, my - 2.4, "Length", fontsize=12, fontweight="bold", color="#374151", rotation=ang, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85), zorder=12)
    # zoom circle at the far end of the tube
    ax.add_patch(Circle(END, 3.0, fc="none", ec="#64748B", lw=1.4, ls="--", zorder=8))

    # ----- right: cutaway
    ax.add_patch(FancyBboxPatch((32.5, 0.6), 43, 43.6, boxstyle="round,pad=0.2,rounding_size=1.2", fc="white", ec="#CBD5E1", lw=1.2, zorder=1))
    ax.plot([END[0] + 2.2, 32.5], [END[1] + 2.2, 32.3], color="#94A3B8", lw=1, ls="--", zorder=1)
    ax.plot([END[0] + 2.2, 32.5], [END[1] - 2.2, 12.0], color="#94A3B8", lw=1, ls="--", zorder=1)
    ax.add_patch(FancyBboxPatch((39.2, 12.2), 30.6, 19.4, boxstyle="round,pad=0,rounding_size=1.5", fc="#EAF4FB", ec="#7FB3D5", lw=2.2, zorder=2))
    grad = np.linspace(0, 1, 300).reshape(1, -1)
    ax.imshow(grad, extent=(40, 69, 15.6, 28.4), cmap=FLUID, aspect="auto", zorder=3, origin="lower")
    n = 40
    bl = np.zeros((n, 2, 4)); bl[..., 0], bl[..., 1], bl[..., 2] = 0.9, 0.3, 0.15
    bl[:, :, 3] = np.linspace(0.65, 0, n)[:, None]
    ax.imshow(bl, extent=(40, 69, 15.6, 19.6), aspect="auto", zorder=4, origin="lower")
    bt = bl.copy(); bt[:, :, 3] = np.linspace(0.0, 0.28, n)[:, None]
    ax.imshow(bt, extent=(40, 69, 24.4, 28.4), aspect="auto", zorder=4, origin="lower")
    ax.imshow(grad, extent=(40, 69, 14.5, 15.6), cmap=WALLB, aspect="auto", zorder=5, origin="lower")
    ax.imshow(grad, extent=(40, 69, 28.4, 29.5), cmap=WALLT, aspect="auto", zorder=5, origin="lower")
    o2 = (t * 3) % 3
    for x in np.arange(43, 68, 4.0):
        ax.add_patch(FancyArrow(x, 3.4 + o2, 0, 9.3 - o2, width=0.9, head_width=2.3, head_length=1.7, length_includes_head=True, fc=ORANGE, ec="none", zorder=6))
    lab("Concentrated sunlight from the mirror", (54.5, 2.4))
    for k, x in enumerate(np.arange(45, 68, 4.5)):
        a = 0.35 + 0.4 * (0.5 + 0.5 * np.sin(2 * np.pi * (t - 0.12 * k)))
        ax.add_patch(FancyArrow(x, 15.9, 0, 3.0, width=0.5, head_width=1.4, head_length=1.1, length_includes_head=True, fc="#7B1E12", ec="none", alpha=a, zorder=6))
    lab("Heat spreads slowly into the fluid", (55, 21.7))
    lab("Fluid (Syltherm 800)", (55, 25.9))
    rng = np.random.default_rng(4)
    px0 = rng.uniform(0, 29, 24); py = rng.uniform(17.2, 27.4, 24)
    px = 40 + (px0 + t * 29) % 29
    ax.scatter(px, py, s=14, c=FLUID((px - 40) / 29), edgecolors="white", linewidths=0.5, zorder=7)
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
