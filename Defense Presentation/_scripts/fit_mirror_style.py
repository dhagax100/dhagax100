"""Nonlinear least-squares fits in the style of the reference correlations (Eqs. 4.1-4.3 of the reference).
Run from the 'Defense Presentation' folder after _work/corr/mkdata.py has produced full_rows.npy.
Outputs _work/corr/mirror_fit.json (rounded coefficients and statistics)."""
import json, warnings
import numpy as np
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
a = np.load("_work/corr/full_rows.npy")
T, phi, Re, Pr, h, f, eta, act = [a[:, i] for i in range(8)]
phi_ = phi / 100
Rei = np.tile(np.repeat(np.arange(6), 3), 3)
phj = np.tile(np.arange(3), 18)
flag = np.zeros(54, bool)
for k in range(54):
    i, j = Rei[k], phj[k]
    if (j == 0 and i in (2, 3, 5)) or (j == 1 and i in (4, 5)) or (j == 2 and i == 2):
        flag[k] = True
clean = ~flag
Tt = (T - 300) / 1000


def stats(y, p):
    r2 = 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    d = abs(p - y) / abs(y) * 100
    return float(r2), float(d.max()), float(d.mean())


def fit(model, y, rg, mask, tries, seed=1):
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(tries):
        try:
            r = least_squares(lambda p: ((model(p) - y) / y)[mask], rg(rng), method="lm", max_nfev=8000)
        except Exception:
            continue
        if np.isfinite(r.cost) and (best is None or r.cost < best.cost):
            best = r
    return best


def rnd(x, s=5):
    return float(f"{x:.{s}g}")


MH = lambda p: p[0] * Re ** p[1] * (Pr / (1 - phi_)) ** p[2] + p[3] / T ** p[4] + p[5] * Re * phi_
rgH = lambda r: [10 ** r.uniform(-3, 1), r.uniform(0.6, 1), r.uniform(-1, 0.5), 10 ** r.uniform(1, 5) * r.choice([-1, 1]), r.uniform(0.2, 3), r.uniform(-0.1, 0.1)]
MF = lambda p: p[0] / Re ** p[1] - p[2] / Re ** p[3]
rgF = lambda r: [10 ** r.uniform(-2, 1), r.uniform(0.2, 0.8), 10 ** r.uniform(2, 6), r.uniform(1, 2.5)]
ME = lambda p: p[0] + p[1] * np.log(Re) - p[2] * Tt ** p[3] / Re ** p[4] + p[5] * phi_
rgE = lambda r: [r.uniform(-50, 80), r.uniform(0, 10), 10 ** r.uniform(2, 5), r.uniform(0.5, 3), r.uniform(0, 1), r.uniform(-50, 50)]
res = {}
for name, model, y, rg, mask, tries in (("h", MH, h, rgH, clean, 400), ("f", MF, f, rgF, clean, 300), ("eta", ME, eta, rgE, np.ones(54, bool), 300)):
    b = fit(model, y, rg, mask, tries)
    p = np.array([rnd(x) for x in b.x])
    # rounded coefficients: refit stats with printed values
    pred = model(p)
    res[name] = {"params": p.tolist(), "fit_set": stats(y[mask], pred[mask]), "all": stats(y, pred), "n_fit": int(mask.sum())}
    print(name, res[name], flush=True)
json.dump(res, open("_work/corr/mirror_fit.json", "w"), indent=1)
