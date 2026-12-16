"""Isometric schematics of the four concentrating collectors for slide 6.
Usage: python3 collector_tiles3d.py OUT_DIR    (writes tech3d_trough/fresnel/tower/dish.png)"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

OUT = Path(sys.argv[1])
GOLD, ORANGE, STEEL, EDGE = "#E8A800", "#F08A1C", "#6E93C7", "#2E4A73"
Z_MIRROR, Z_STRUCT, Z_RECV, Z_RAY, Z_GLOW = 1, 2, 4, 8, 6


def scene(elev, azim, lims, aspect, zoom):
    fig = plt.figure(figsize=(2.9, 2.3), dpi=300)
    fig.patch.set_alpha(0)
    ax = fig.add_axes([0, 0, 1, 1], projection="3d", computed_zorder=False)
    ax.set_facecolor((0, 0, 0, 0))
    ax.set_axis_off()
    ax.view_init(elev=elev, azim=azim)
    ax.set_xlim(*lims[0]); ax.set_ylim(*lims[1]); ax.set_zlim(*lims[2])
    ax.set_box_aspect(aspect, zoom=zoom)
    return fig, ax


def poly(ax, pts, color=STEEL, edge=EDGE, z=Z_MIRROR, alpha=1.0, lw=0.4):
    ax.add_collection3d(Poly3DCollection([pts], facecolors=color, edgecolors=edge, linewidths=lw, alpha=alpha, zorder=z))


def cyl_y(ax, x, z, y0, y1, r, color, alpha=1.0, zo=Z_RECV):
    th = np.linspace(0, 2 * np.pi, 28)
    yy = np.linspace(y0, y1, 6)
    TH, YY = np.meshgrid(th, yy)
    ax.plot_surface(x + r * np.cos(TH), YY, z + r * np.sin(TH), color=color, alpha=alpha, linewidth=0, antialiased=True, shade=True, zorder=zo)


def cyl_z(ax, x, y, z0, z1, r, color, alpha=1.0, zo=Z_STRUCT):
    th = np.linspace(0, 2 * np.pi, 28)
    zz = np.linspace(z0, z1, 6)
    TH, ZZ = np.meshgrid(th, zz)
    ax.plot_surface(x + r * np.cos(TH), y + r * np.sin(TH), ZZ, color=color, alpha=alpha, linewidth=0, antialiased=True, shade=True, zorder=zo)


def ray(ax, pts_hit, top, target):
    for h in pts_hit:
        ax.plot([h[0], h[0]], [h[1], h[1]], [top, h[2]], color=GOLD, lw=0.9, ls=(0, (3, 2)), zorder=Z_RAY)
        ax.plot([h[0], target(h)[0]], [h[1], target(h)[1]], [h[2], target(h)[2]], color=ORANGE, lw=0.9, ls=(0, (3, 2)), zorder=Z_RAY)


def glow_line(ax, p0, p1):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], [p0[2], p1[2]], color=GOLD, lw=5, alpha=0.45, solid_capstyle="round", zorder=Z_GLOW)


def glow_dot(ax, p):
    ax.scatter([p[0]], [p[1]], [p[2]], s=170, color=GOLD, alpha=0.5, zorder=Z_GLOW, depthshade=False)
    ax.scatter([p[0]], [p[1]], [p[2]], s=36, color="#FFD54A", alpha=0.95, zorder=Z_GLOW + 1, depthshade=False)


def normal_poly(center, n, w, h, ref=(0, 1, 0)):
    n = np.asarray(n, float); n /= np.linalg.norm(n)
    t1 = np.cross(n, ref)
    if np.linalg.norm(t1) < 1e-6:
        t1 = np.cross(n, (1, 0, 0))
    t1 /= np.linalg.norm(t1)
    t2 = np.cross(n, t1)
    c = np.asarray(center, float)
    return [c + a * t1 * w / 2 + b * t2 * h / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


# ---------------------------------------------------------------- trough
def trough():
    fig, ax = scene(24, -58, ((-2.6, 2.6), (-0.4, 5.4), (-1.6, 3.4)), (5.2, 5.8, 5.0), 1.18)
    Fc, L = 1.0, 5.0
    x = np.linspace(-2, 2, 50); y = np.linspace(0, L, 20)
    X, Y = np.meshgrid(x, y); Z = X ** 2 / (4 * Fc)
    ls = LightSource(azdeg=300, altdeg=50)
    nrm = np.dstack((-X / (2 * Fc), np.zeros_like(X), np.ones_like(X))) / np.sqrt(1 + (X / (2 * Fc)) ** 2)[..., None]
    sh = ls.shade_normals(nrm, fraction=0.9)
    rgb = np.clip(np.array([0.62, 0.74, 0.88]) * (0.78 + 0.32 * sh[..., None]), 0, 1)
    ax.plot_surface(X, Y, Z, facecolors=rgb, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=False, zorder=Z_MIRROR)
    for yy in np.linspace(0, L, 6):
        ax.plot(x, np.full_like(x, yy), x ** 2 / (4 * Fc), color="#5A6E8C", lw=0.4, zorder=2)
    for yy in (0.6, L - 0.6):
        ax.plot([0, 0], [yy, yy], [-1.5, 0], color="#4B5563", lw=1.6, zorder=Z_STRUCT)
        ax.plot([-0.9, 0.9], [yy, yy], [-1.5, -1.5], color="#4B5563", lw=1.6, zorder=Z_STRUCT)
    glow_line(ax, (0, -0.25, Fc), (0, L + 0.25, Fc))
    cyl_y(ax, 0, Fc, -0.25, L + 0.25, 0.1, "#4B5563")
    hits = [(xx, yy, xx ** 2 / 4) for yy in (1.4, 3.6) for xx in (-1.5, -0.8, 0.8, 1.5)]
    ray(ax, hits, 3.2, lambda h: (0, h[1], Fc))
    return fig


# --------------------------------------------------------------- Fresnel
def fresnel():
    fig, ax = scene(26, -58, ((-3.2, 3.2), (-0.4, 5.4), (-0.6, 3.6)), (6.4, 5.8, 4.2), 1.18)
    L, H = 5.0, 2.4
    poly(ax, [(-3.2, -0.3, -0.03), (3.2, -0.3, -0.03), (3.2, L + 0.3, -0.03), (-3.2, L + 0.3, -0.03)], "#EEF1F5", "#CBD5E1", 0, 1.0, 0.5)
    xs = [-2.6, -2.0, -1.4, -0.8, 0.8, 1.4, 2.0, 2.6]
    tgt = np.array([0, 0, H])
    for xc in xs:
        c = np.array([xc, L / 2, 0.08]); u = (tgt - np.array([xc, 0, 0.08])); u = np.array([u[0], 0, u[2]]); u /= np.linalg.norm(u)
        nvec = np.array([0, 0, 1.0]) + u
        nvec /= np.linalg.norm(nvec)
        t = np.cross(nvec, (0, 1, 0)); t /= np.linalg.norm(t)
        w = 0.42
        pts = [c + t * w / 2 + np.array([0, -L / 2, 0]), c - t * w / 2 + np.array([0, -L / 2, 0]), c - t * w / 2 + np.array([0, L / 2, 0]), c + t * w / 2 + np.array([0, L / 2, 0])]
        poly(ax, pts, STEEL, EDGE, Z_MIRROR, 1.0, 0.4)
    for yy in (0.0, L / 2, L):
        ax.plot([0, 0], [yy, yy], [0, H - 0.12], color="#4B5563", lw=1.6, zorder=Z_STRUCT)
    glow_line(ax, (0, -0.2, H), (0, L + 0.2, H))
    cyl_y(ax, 0, H, -0.2, L + 0.2, 0.1, "#4B5563")
    poly(ax, [(-0.45, -0.2, H + 0.38), (0.45, -0.2, H + 0.38), (0.45, L + 0.2, H + 0.38), (-0.45, L + 0.2, H + 0.38)], "#C9D3E3", "#7C8DB0", Z_RECV + 1, 0.55, 0.5)
    hits = [(xx, yy, 0.08) for yy in (1.4, 3.6) for xx in (-2.0, -1.4, 1.4, 2.0)]
    ray(ax, hits, 3.4, lambda h: (0, h[1], H))
    return fig


# ----------------------------------------------------------------- tower
def tower():
    fig, ax = scene(26, -52, ((-3.4, 3.4), (-3.6, 3.0), (-0.4, 4.2)), (6.8, 6.6, 4.6), 1.12)
    H = 3.0
    poly(ax, [(-3.4, -3.6, -0.03), (3.4, -3.6, -0.03), (3.4, 3.0, -0.03), (-3.4, 3.0, -0.03)], "#EEF1F5", "#CBD5E1", 0, 1.0, 0.5)
    tgt = np.array([0, 0, H + 0.1])
    pos = []
    for r, na in ((1.5, 7), (2.3, 9), (3.0, 11)):
        for a in np.linspace(np.radians(-170), np.radians(-10), na):
            pos.append((r * np.cos(a) * 1.05, r * np.sin(a)))
    for (xh, yh) in pos:
        c = np.array([xh, yh, 0.12])
        u = tgt - c; u /= np.linalg.norm(u)
        nv = np.array([0, 0, 1.0]) + u; nv /= np.linalg.norm(nv)
        poly(ax, normal_poly(c, nv, 0.42, 0.3, ref=(0, 1, 0)), STEEL, EDGE, Z_MIRROR, 1.0, 0.3)
        ax.plot([xh, xh], [yh, yh], [0, 0.12], color="#4B5563", lw=0.8, zorder=Z_STRUCT)
    cyl_z(ax, 0, 0, 0, H, 0.13, "#9AA3AF")
    cyl_z(ax, 0, 0, H - 0.1, H + 0.45, 0.3, "#B8452E", zo=Z_RECV)
    glow_dot(ax, (0, 0, H + 0.12))
    ray_hits = [(xh, yh, 0.12) for (xh, yh) in pos[3::7]]
    ray(ax, ray_hits, 4.0, lambda h: (0, 0, H + 0.12))
    return fig


# ------------------------------------------------------------------ dish
def dish():
    fig, ax = scene(30, -50, ((-2.3, 2.3), (-2.3, 2.3), (-1.8, 3.2)), (4.6, 4.6, 5.0), 1.12)
    fdish, R = 1.2, 2.0
    r = np.linspace(0, R, 24); th = np.linspace(0, 2 * np.pi, 56)
    RR, TT = np.meshgrid(r, th)
    X, Y = RR * np.cos(TT), RR * np.sin(TT); Z = RR ** 2 / (4 * fdish)
    ls = LightSource(azdeg=300, altdeg=50)
    nrm = np.dstack((-X / (2 * fdish), -Y / (2 * fdish), np.ones_like(X)))
    nrm /= np.linalg.norm(nrm, axis=2)[..., None]
    sh = ls.shade_normals(nrm, fraction=0.9)
    rgb = np.clip(np.array([0.62, 0.74, 0.88]) * (0.72 + 0.4 * sh[..., None]), 0, 1)
    ax.plot_surface(X, Y, Z, facecolors=rgb, rstride=1, cstride=1, linewidth=0, antialiased=False, shade=False, zorder=Z_MIRROR)
    for rr in (0.7, 1.4, 2.0):
        ax.plot(rr * np.cos(th), rr * np.sin(th), rr ** 2 / (4 * fdish), color="#5A6E8C", lw=0.4, zorder=2)
    cyl_z(ax, 0, 0, -1.5, 0, 0.1, "#4B5563")
    ax.plot([-0.8, 0.8], [0, 0], [-1.5, -1.5], color="#4B5563", lw=1.6, zorder=Z_STRUCT)
    for a in (np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3):
        ax.plot([R * np.cos(a), 0], [R * np.sin(a), 0], [R ** 2 / (4 * fdish), fdish], color="#374151", lw=0.9, zorder=Z_STRUCT + 1)
    cyl_z(ax, 0, 0, fdish - 0.12, fdish + 0.12, 0.13, "#B8452E", zo=Z_RECV)
    glow_dot(ax, (0, 0, fdish))
    hits = []
    for rr in (1.0, 1.7):
        for a in np.radians([20, 80, 140, 200, 260, 320]):
            hits.append((rr * np.cos(a), rr * np.sin(a), rr ** 2 / (4 * fdish)))
    ray(ax, hits[::2] + hits[1::4], 3.0, lambda h: (0, 0, fdish))
    return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in (("trough", trough), ("fresnel", fresnel), ("tower", tower), ("dish", dish)):
        fig = fn()
        fig.savefig(OUT / f"tech3d_{name}.png", dpi=300, transparent=True)
        plt.close(fig)
    print("saved tiles")
