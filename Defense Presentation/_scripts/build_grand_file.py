"""Grand reference workbook: exergy figure + correlations + everything behind them.

Run from the 'Defense Presentation' folder:
    python3 _scripts/build_grand_file.py OUT.xlsx
Re-runs the two builders into one workbook and adds index, method, sources, run checklist,
equations, figures, warnings and the scripts themselves.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

OUT = sys.argv[1]
ROOT = Path(".")
GRAND = Workbook()
GRAND.remove(GRAND.active)


def run_builder(path, patches, argv):
    src = Path(path).read_text()
    for a, b in patches:
        assert a in src, f"patch target missing in {path}: {a[:50]}"
        src = src.replace(a, b)
    g = {"GRAND": GRAND, "__name__": "__builder__"}
    old = sys.argv
    sys.argv = argv
    try:
        exec(compile(src, path, "exec"), g)
    finally:
        sys.argv = old


# ---- exergy builder
run_builder("_scripts/build_exergy_file.py", [
    ("wb = Workbook()", "wb = GRAND"),
    ('ws = wb.active\nws.title = "README"', 'ws = wb.create_sheet("README")'),
    ('wb._sheets = [wb[n] for n in order]', "pass"),
    ("wb.save(out)", "pass"),
], ["x", "_unused.xlsx", "_work/exergy/fig_exergy.png"])
# ---- correlation builder
run_builder("_scripts/build_correlation_file.py", [
    ("wb = Workbook()", "wb = GRAND"),
    ('st = wb.active\nst.title = "Settings"', 'st = wb.create_sheet("Settings")'),
    ('rd = wb.create_sheet("README")', 'rd = wb.create_sheet("CORR README")'),
    ('wb._sheets = [wb[n] for n in ["README", "Results", "Mirror-style", "Data", "Eta data", "Fits", "Actual400", "Data500", "Props", "Settings"]]', "pass"),
    ("wb.save(out)", "pass"),
], ["x", "_unused.xlsx"])

NAVY = "1F3864"
FN = "Times New Roman"
f_norm, f_bold = Font(name=FN, size=11), Font(name=FN, size=11, bold=True)
f_h = Font(name=FN, size=11, bold=True, color="FFFFFF")
fill_h = PatternFill("solid", fgColor=NAVY)
thin = Side(style="thin", color="999999")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
fill_a = PatternFill("solid", fgColor="E2F0D9")
fill_p = PatternFill("solid", fgColor="FFE699")
fill_s = PatternFill("solid", fgColor="FCE4D6")


def head(ws, row, labels, height=30):
    for j, t in enumerate(labels, 1):
        c = ws.cell(row=row, column=j, value=t)
        c.font, c.fill, c.border = f_h, fill_h, box
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = height


def text_sheet(name, title, blocks, width=150):
    ws = GRAND.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = Font(name=FN, size=14, bold=True, color=NAVY)
    r = 3
    for kind, t in blocks:
        c = ws.cell(row=r, column=1, value=t)
        if kind == "h":
            c.font = Font(name=FN, size=12, bold=True, color=NAVY)
            r += 0
        else:
            c.font = f_norm
        c.alignment = Alignment(wrap_text=True, vertical="top")
        r += 1
    ws.column_dimensions["A"].width = width
    return ws


# =============================================================== parity figure
FR = np.load("_work/corr/full_rows.npy")
MF = json.load(open("_work/corr/mirror_fit.json"))
T_, phi_, Re_, Pr_, h_, f_, e_, act_ = [FR[:, i] for i in range(8)]
pf = phi_ / 100
Rei = np.tile(np.repeat(np.arange(6), 3), 3)
phj = np.tile(np.arange(3), 18)
flag = np.array([(phj[k] == 0 and Rei[k] in (2, 3, 5)) or (phj[k] == 1 and Rei[k] in (4, 5)) or (phj[k] == 2 and Rei[k] == 2) for k in range(54)])
ph = MF["h"]["params"]; pff = MF["f"]["params"]; pe = MF["eta"]["params"]
hp = ph[0] * Re_ ** ph[1] * (Pr_ / (1 - pf)) ** ph[2] + ph[3] / T_ ** ph[4] + ph[5] * Re_ * pf
fp = pff[0] / Re_ ** pff[1] - pff[2] / Re_ ** pff[3]
ep = pe[0] + pe[1] * np.log(Re_) - pe[2] * ((T_ - 300) / 1000) ** pe[3] / Re_ ** pe[4] + pe[5] * pf
plt.rcParams.update({"font.family": "Inter", "font.size": 11})
fig, axs = plt.subplots(1, 3, figsize=(15, 4.8), dpi=200)
for ax, (nm, y, p, key) in zip(axs, (("h (W/m2K)", h_, hp, "h"), ("f", f_, fp, "f"), ("eta_th (%)", e_, ep, "eta"))):
    for k in range(54):
        use = (not flag[k]) or key == "eta"
        if flag[k] and key != "eta":
            ax.plot(y[k], p[k], "x", color="#888", ms=7)
        elif act_[k] == 1:
            ax.plot(y[k], p[k], "o", color="#06B254", ms=7)
        else:
            ax.plot(y[k], p[k], "o", mfc="white", mec="#C20E0E", ms=7, mew=1.6)
    lo, hi = min(y.min(), p.min()), max(y.max(), p.max())
    ax.plot([lo, hi], [lo, hi], "k-", lw=1)
    st = MF[key]["fit_set"]
    ax.set_title(f"{nm}:  R$^2$ = {st[0]:.4f},  max {st[1]:.2f} %", fontsize=12, fontweight="bold")
    ax.set_xlabel("CFD / predicted data"); ax.set_ylabel("Correlation")
from matplotlib.lines import Line2D
axs[0].legend(handles=[Line2D([0], [0], marker="o", color="w", mfc="#06B254", ms=8, label="ACTUAL"),
                       Line2D([0], [0], marker="o", color="w", mfc="white", mec="#C20E0E", ms=8, label="PREDICTED"),
                       Line2D([0], [0], marker="x", color="#888", ls="", ms=8, label="Excluded from the h and f fits")], fontsize=9, loc="upper left")
fig.tight_layout()
fig.savefig("_work/corr/parity.png")
plt.close(fig)

# ==================================================================== INDEX
ix = GRAND.create_sheet("INDEX")
ix["A1"] = "GRAND REFERENCE FILE: exergetic efficiency against (T_in - T_amb)/I_b, and correlations with inlet temperature"
ix["A1"].font = Font(name=FN, size=15, bold=True, color=NAVY)
ix["A2"] = "Generated 16 December 2026. Draft: contains PREDICTED values (yellow) that must be replaced by the real runs. Start with RUN CHECKLIST, then METHOD."
ix["A2"].font = Font(name=FN, italic=True)
head(ix, 4, ["Sheet", "Group", "What it holds"])
sheets_info = [
    ("INDEX", "Guide", "This page."),
    ("METHOD", "Guide", "How every number was produced: equations, assumptions, calibration, fitting, uncertainty."),
    ("SOURCES", "Guide", "Where each input comes from (thesis, Grand files, Fluent outputs) and the f0 table."),
    ("RUN CHECKLIST", "Guide", "Every Fluent run still needed, with status. Use it to plan and tick off the replacements."),
    ("EQUATIONS", "Guide", "All equations in one place: thesis, linear T* correlations, mirror-style correlations."),
    ("WARNINGS", "Guide", "Known data issues, assumptions and limits, plus the decisions taken."),
    ("FIGURES", "Guide", "The exergy figure, the typeset correlations page and the parity plots."),
    ("EX README", "Exergy", "Colour code and how to replace a predicted exergy point."),
    ("Exergy", "Exergy", "Nine rows (3 cases x 400/500/600 K): mdot, T_out, Q_u, eta_ex with live formulas."),
    ("Fluent outputs", "Exergy", "Raw Fluent outputs of the actual runs (p_out set to 0 Pa)."),
    ("Constants", "Exergy", "T_amb, I_b, A_a, T_s, Petela factor, geometry, particle properties, Timofeeva coefficients."),
    ("Properties", "Exergy", "Syltherm 800 polynomials and Ag-MgO 1 % properties at 400, 500, 600 K."),
    ("Model check", "Exergy", "The prediction method rerun at the actual points (accuracy check)."),
    ("Figure data", "Exergy", "The three curves behind the figure and a live Excel chart."),
    ("Figure", "Exergy", "The exact exergy figure."),
    ("CORR README", "Correlations", "Colour code and the method summary for the correlation dataset."),
    ("Results", "Correlations", "Linear-in-T* correlations (same form as thesis Eqs. 4.1-4.3 plus a T* term)."),
    ("Mirror-style", "Correlations", "Nonlinear correlations (reference style): dataset, coefficients, live fit statistics."),
    ("Data", "Correlations", "54 rows of h/h0 and f/f0 against Re, phi, T_in with ACTUAL/PREDICTED status."),
    ("Eta data", "Correlations", "eta_th build-up: mdot, T_out, h, T_wall, Q_loss, dP, P_p, eta_th for 18 (T_in, Re) points."),
    ("Fits", "Correlations", "LINEST coefficients: thesis check (500 K) and the new linear fits."),
    ("Actual400", "Correlations", "The new 400 K run and the calibration it provides (a, n, c, f/f0)."),
    ("Data500", "Correlations", "The thesis 500 K dataset (h/h0, f/f0 and the 1 % raw Fluent columns)."),
    ("Props", "Correlations", "Properties of Syltherm 800 and Ag-MgO 0.5/1/2 % at 400, 500, 600 K, with Pr."),
    ("Settings", "Correlations", "Constants for the correlation calculations."),
    ("SCRIPTS", "Guide", "Full text of every script that builds or refits these results."),
]
for i, (n, g, w) in enumerate(sheets_info, 5):
    ix.cell(row=i, column=1, value=n).font = f_bold
    ix.cell(row=i, column=2, value=g).font = f_norm
    ix.cell(row=i, column=3, value=w).font = f_norm
    for j in range(1, 4):
        ix.cell(row=i, column=j).border = box
        ix.cell(row=i, column=j).alignment = Alignment(wrap_text=True, vertical="top")
r = 5 + len(sheets_info) + 1
ix.cell(row=r, column=1, value="COLOUR CODE").font = Font(name=FN, bold=True, color=NAVY)
for k, (lab, fl) in enumerate((("ACTUAL: Fluent output or thesis dataset", fill_a), ("ACTUAL*: thesis point that was extrapolated, repaired or from another model (kept, as in the thesis)", fill_s),
                               ("PREDICTED: formula, to be replaced by the real run", fill_p)), 1):
    c = ix.cell(row=r + k, column=1, value=lab)
    c.fill = fl
    c.font = f_norm
    ix.merge_cells(start_row=r + k, start_column=1, end_row=r + k, end_column=3)
r += 5
ix.cell(row=r, column=1, value="KEY RESULTS (live links)").font = Font(name=FN, bold=True, color=NAVY)
head(ix, r + 1, ["eta_ex (%), Re = 5,000", "T_in = 400 K  /  500 K  /  600 K", ""])
labels = ["Smooth + Syltherm-800", "Improved + Syltherm-800", "Improved + Ag-MgO 1 %"]
for k, lab in enumerate(labels):
    row = r + 2 + k
    ix.cell(row=row, column=1, value=lab).font = f_norm
    ix.cell(row=row, column=2, value=f'=TEXT(Exergy!O{2+3*k},"0.00")&"  /  "&TEXT(Exergy!O{3+3*k},"0.00")&"  /  "&TEXT(Exergy!O{4+3*k},"0.00")').font = f_bold
r2 = r + 6
head(ix, r2, ["Correlation (mirror style)", "R^2 / max error (%) / average error (%)", "Fit set"])
for k, (lab, rr) in enumerate((("h (W/m2K)", 5), ("f", 6), ("eta_th (%)", 7))):
    row = r2 + 1 + k
    ix.cell(row=row, column=1, value=lab).font = f_norm
    ix.cell(row=row, column=2, value=f"=TEXT('Mirror-style'!I{rr},\"0.0000\")&\"  /  \"&TEXT('Mirror-style'!J{rr},\"0.00\")&\"  /  \"&TEXT('Mirror-style'!K{rr},\"0.00\")").font = f_bold
    ix.cell(row=row, column=3, value=f"='Mirror-style'!H{rr}&\" points\"").font = f_norm
ix.column_dimensions["A"].width = 44
ix.column_dimensions["B"].width = 46
ix.column_dimensions["C"].width = 110

# =================================================================== METHOD
M = [
    ("h", "1. What was asked"),
    ("p", "Advisor task 1: an exergetic-efficiency figure against (T_in - T_amb)/I_b for the smooth tube, the improved geometry and the improved geometry with Ag-MgO 1 % (50:50), at 400, 500 and 600 K. Advisor task 2: correlations that include T_in, in the style of the reference (nonlinear, with Pr, phi and T_in). Missing runs were predicted and are to be replaced by the real ones."),
    ("h", "2. Equations used (thesis Section 3.5)"),
    ("p", "Q_u = mdot Cp (T_out - T_in); eta_th = (Q_u - Q_loss - P_p/eta_el)/(A_a I_b); Q_loss = A_o [h_r (T_wo - T_sky) + h_v (T_wo - T_amb)], h_r = eps sigma (T_wo + T_sky)(T_wo^2 + T_sky^2), T_sky = 0.0552 T_amb^1.5, h_v = 4 V_w^0.58 d_o^-0.42."),
    ("p", "eta_ex = mdot Cp [(T_out - T_in) - T_amb ln(T_out/T_in)] / (A_a I_b [1 + (1/3)(T_amb/T_s)^4 - (4/3)(T_amb/T_s)]), with mdot Cp = Q_u/(T_out - T_in). h = q''/(T_wall - T_bulk), T_bulk = (T_in + T_out)/2. f = 2 tau_w/(rho u_m^2), tau_w0 = dP0 D/(4 L) for the smooth tube."),
    ("h", "3. Why the exergy prediction is reliable"),
    ("p", "The absorber flux is imposed, so Q_u = 15,656.891 W in every run. Only mdot Cp changes with T_in: mdot = Re pi D mu(T_in)/4 x flow-area factor, T_out = T_in + Q_u/(mdot Cp(T_in)). eta_ex then follows from the formula. Rerun at the actual points, this reproduces the thesis eta_ex at 500 K to within 0.04 points and the new 400 K run to 0.01 (sheet Model check)."),
    ("p", "The smooth tube uses Q_u = 15,537.7 W, the value implied by the thesis smooth run at 500 K, so it stays consistent with the thesis figure. The improved geometry and the Ag-MgO case use the fixed flux value."),
    ("h", "4. How the correlation dataset was built"),
    ("p", "500 K: the thesis dataset (Grand_Concen_File, Grand_Efficiency_File): h/h0, f/f0, T_out, T_wall, q'', mdot, p_in for six Re and three phi."),
    ("p", "400 and 600 K h: h(T) = h(500 K, same Re and phi) x (k(T)/k(500)) x (Pr(T)/Pr(500))^n. The exponent n = 0.2148 was calibrated on the new 400 K run (sheet Actual400), after correcting that run from Re_eff = 4,849 to 5,000 with the Re exponent a = 0.720 measured on the 500 K sweep."),
    ("p", "400 and 600 K T_wall: T_bulk + q''/h, with T_out from the energy balance. eta_th from the thesis equations. Pressure drop: dP(T) = dP(500 K) x (mu^2/rho)(T)/(mu^2/rho)(500 K) x c, c = 0.794 calibrated on the 400 K run (pumping power is below 3 W, so it hardly affects eta_th)."),
    ("p", "f/f0 is held at its 500 K value: at fixed Re the ratio to the smooth tube does not depend on T_in in this model. Check: the new 400 K run gives 1.033, against 1.047 at 500 K. h/h0 changes by less than 0.2 % because k_hnf/k_bf is temperature independent and Pr_hnf/Pr_bf barely changes."),
    ("p", "Absolute f is f/f0 x f0(Re), with f0 the smooth-tube Fanning factor from the Fluent pressure drop (SOURCES)."),
    ("h", "5. Fitting"),
    ("p", "Linear-in-T* set (Results, Fits): LINEST on the thesis response-surface forms with a T* = (T_in - T_amb)/I_b term; the 500 K subset reproduces thesis Eqs. 4.1 to 4.3 and their R^2."),
    ("p", "Mirror-style set (Mirror-style): nonlinear least squares on relative errors (script fit_mirror_style.py), many random starts, coefficients rounded to 5 significant figures and the statistics recomputed from the rounded values. The literal reference form for h (a1 Re^b1 + a2 (Pr/(1-phi))^b2 + a3/T^b3 + a4 Re phi) gave R^2 = 0.90 on this data; the product form a1 Re^b1 (Pr/(1-phi))^b2 + a3/T^b3 + a4 Re phi reached 0.998. f is fitted with two Re terms because phi and T_in did not improve it. eta_th uses ln Re plus a T_in/Re interaction term."),
    ("p", "h and f are fitted on the 36 points that are not flagged (18 extrapolated, repaired or diverged points of the 500 K set and their 400/600 K counterparts are excluded); eta_th is fitted on all 54 because it is insensitive to those points. On all 54 points the h fit drops to R^2 = 0.87 (31 % maximum error); the f fit to 0.96 (14 %)."),
    ("h", "6. Uncertainty and sensitivity"),
    ("p", "The exponent n rests on one point. With the classical n = 0.4, eta_th at 600 K would be about 2 to 3 points lower; eta_ex is unaffected because it does not use the wall temperature."),
    ("p", "At Re = 5,000 and T_in = 600 K the outlet reaches about 690 K, above the 673 K limit of Syltherm 800 and of its polynomials. A higher Re keeps T_out inside the limit; Re is a single input on sheet Constants."),
    ("p", "The 500 K runs used constant properties; the 400 K run used polynomials. This mismatch limits how well the three temperatures agree. Rerunning 500 K with the polynomials removes it."),
    ("h", "7. Differences from the reference (the mirror)"),
    ("p", "The reference eta_ex flattens at high T_in because its Q_u falls with the loss; here the flux is imposed and the ambient loss is outside the exergy balance, so eta_ex keeps rising with the outlet temperature. The reference uses (T_in - 300)/850; here I_b = 1,000 W/m2 gives (T_in - 300)/1000."),
]
text_sheet("METHOD", "METHOD: how every number was produced", M)

# ================================================================== SOURCES
so = GRAND.create_sheet("SOURCES")
so["A1"] = "SOURCES: where each input comes from"
so["A1"].font = Font(name=FN, size=14, bold=True, color=NAVY)
head(so, 3, ["Input", "Value", "Source file", "Location", "Note"])
src_rows = [
    ("A_a (aperture area)", "19.31 m2", "Grand_Efficiency_File.xlsx", "Basic Facts", "LS-2 39.2 m2 scaled to the 2.0 m tube"),
    ("I_b, T_amb", "1000 W/m2, 300 K", "Thesis", "Section 3.4", "DNI of the flux boundary condition"),
    ("T_s (apparent sun temperature)", "5,777 K", "Fitted", "Exergy workbook README", "Reproduces thesis eta_ex 36.44 / 36.79 / 36.77 % within 0.02 points"),
    ("Q_u imposed", "15,656.891 W", "Fluent", "heat_transfer_rate-op", "Identical in every run (fixed flux)"),
    ("q'' imposed", "37,764.874 W/m2", "Fluent", "wall_heat_flux-op", "Heated length L = Q_u/(q'' pi D) = 2.0 m"),
    ("eta_el, epsilon, V_w", "0.3, 0.095, 2 m/s", "Thesis", "Section 3.5", "Eq. 3.19 and 3.20"),
    ("Syltherm 800 polynomials", "rho, Cp, k, mu vs T", "Standard Syltherm 800 correlations", "Not printed in the thesis", "Verify against the thesis's cited source [68]"),
    ("Ag-MgO particle data", "Ag 10500/235; MgO 3580/955 (kg/m3, J/kgK)", "Thesis", "Table 3-5", ""),
    ("Timofeeva coefficients", "C_k = 3.37, a = 1.9, b = 471.4", "Thesis", "Section 3.7", "Brick shape"),
    ("500 K h/h0, f/f0", "18 values", "Grand_Concen_File.xlsx", "h over ho; f over fo (conc)", "Reproduces thesis Eqs. 4.1 and 4.2 exactly"),
    ("500 K raw 1 % columns", "T_out, T_wall, q'', mdot, p_in", "Grand_Concen_File.xlsx, Grand_Efficiency_File.xlsx", "h; Case 3", "Re 25,000 and 30,000 are extrapolated"),
    ("Smooth-tube run at 500 K", "mdot 0.20882601, T_out 537.92344, p_in 4.3182269", "Grand_Efficiency_File.xlsx", "Case 1", ""),
    ("400 K run, Ag-MgO 1 %", "see sheet Fluent outputs", "Fluent report supplied in this study", "P1141-P1152", "p_out = 0 Pa (exported p_out is a duplicate temperature)"),
    ("500 K runs, improved geometry", "see sheet Fluent outputs", "Fluent reports supplied in this study", "P613-P624; P1021-P1032", "Constant properties"),
]
for i, row in enumerate(src_rows, 4):
    for j, v in enumerate(row, 1):
        c = so.cell(row=i, column=j, value=v)
        c.font, c.border = f_norm, box
        c.alignment = Alignment(wrap_text=True, vertical="top")
r = 4 + len(src_rows) + 2
so.cell(row=r, column=1, value="f0(Re): smooth-tube Fanning factor from the Fluent pressure drop (500 K, constant properties)").font = Font(name=FN, bold=True, color=NAVY)
head(so, r + 1, ["Re", "dP0 = p_in (Pa)", "mdot0 (kg/s)", "tau0 = dP0 D/(4 L) (Pa)", "f0 = 2 tau0/(rho0 u0^2)"])
dP0 = [4.3182269, 14.685744, 30.185381, 48.654604, 68.75626, 91.279168]
m0 = [0.20882601, 0.41765202, 0.62647803, 0.83530404, 1.04413, 1.2529561]
for k, (Rk, dp, mm) in enumerate(zip([5000, 10000, 15000, 20000, 25000, 30000], dP0, m0)):
    rw = r + 2 + k
    so.cell(row=rw, column=1, value=Rk)
    so.cell(row=rw, column=2, value=dp)
    so.cell(row=rw, column=3, value=mm)
    so.cell(row=rw, column=4, value=f"=B{rw}*0.066/(4*2)")
    so.cell(row=rw, column=5, value=f"=2*D{rw}/(747.2*(C{rw}/(747.2*PI()/4*0.066^2))^2)")
    for j in range(1, 6):
        so.cell(row=rw, column=j).border, so.cell(row=rw, column=j).font = box, f_norm
        so.cell(row=rw, column=j).number_format = "0.00000" if j == 5 else "0.0000"
for col, w in zip("ABCDE", (34, 44, 44, 34, 60)):
    so.column_dimensions[col].width = w

# ============================================================== RUN CHECKLIST
rc = GRAND.create_sheet("RUN CHECKLIST")
rc["A1"] = "RUN CHECKLIST: Fluent runs still needed to replace the predictions (all improved-geometry cases use Pt 200 mm, dpo/dti 0.25, tp/dpo 0.10)"
rc["A1"].font = Font(name=FN, size=13, bold=True, color=NAVY)
head(rc, 3, ["#", "Purpose", "Case", "T_in (K)", "phi (%)", "Re", "Status", "Note"])
runs = []
exe = [("Smooth + Syltherm-800", 400, "PENDING"), ("Smooth + Syltherm-800", 500, "DONE"), ("Smooth + Syltherm-800", 600, "PENDING"),
       ("Improved + Syltherm-800", 400, "PENDING"), ("Improved + Syltherm-800", 500, "DONE"), ("Improved + Syltherm-800", 600, "PENDING"),
       ("Improved + Ag-MgO 1 %", 400, "DONE"), ("Improved + Ag-MgO 1 %", 500, "DONE"), ("Improved + Ag-MgO 1 %", 600, "PENDING")]
for case, T, st_ in exe:
    runs.append(("Exergy figure", case, T, "-" if "Ag" not in case else 1, 5000, st_, "Re 5,000; the 400 K Ag-MgO run has Re_eff about 4,850"))
for T in (400, 600):
    for Rk in (5000, 10000, 15000, 20000, 25000, 30000):
        for p_ in (0.5, 1, 2):
            st_ = "DONE" if (T == 400 and Rk == 5000 and p_ == 1) else "PENDING"
            runs.append(("Correlations (h, f, eta_th)", "Improved + Ag-MgO", T, p_, Rk, st_, "Gives h, f, T_out, T_wall, dP, tau_wall"))
for T in (400, 600):
    for Rk in (5000, 10000, 15000, 20000, 25000, 30000):
        runs.append(("Correlations (h0 for h/h0)", "Smooth + Syltherm-800", T, "-", Rk, "PENDING", "Needed only for the ratio h/h0; f0 depends on Re alone"))
for p_, Rk, why in ((0.5, 15000, "diverged run, values repaired"), (0.5, 20000, "diverged run, values repaired"), (0.5, 30000, "never run, extrapolated"),
                    (1, 25000, "never run, extrapolated"), (1, 30000, "never run, extrapolated"), (2, 15000, "divergence in the original data")):
    runs.append(("Clean-up of the 500 K set", "Improved + Ag-MgO", 500, p_, Rk, "PENDING", why))
for i, row in enumerate(runs, 1):
    r_ = 3 + i
    vals = (i,) + row
    for j, v in enumerate(vals, 1):
        c = rc.cell(row=r_, column=j, value=v)
        c.border, c.font = box, f_norm
        c.alignment = Alignment(horizontal="center" if j != 8 else "left")
    rc.cell(row=r_, column=7).fill = fill_a if row[5] == "DONE" else fill_p
    rc.cell(row=r_, column=7).font = f_bold
last = 3 + len(runs)
rc.cell(row=last + 2, column=2, value="Total runs listed").font = f_bold
rc.cell(row=last + 2, column=3, value=f"=COUNTA(G4:G{last})")
rc.cell(row=last + 3, column=2, value="DONE").font = f_bold
rc.cell(row=last + 3, column=3, value=f'=COUNTIF(G4:G{last},"DONE")')
rc.cell(row=last + 4, column=2, value="PENDING").font = f_bold
rc.cell(row=last + 4, column=3, value=f'=COUNTIF(G4:G{last},"PENDING")')
rc.cell(row=last + 6, column=2, value="Optional: rerun the 500 K runs with the Syltherm polynomials so all three temperatures use the same property model.").font = Font(name=FN, italic=True)
for col, w in zip("ABCDEFGH", (5, 30, 26, 10, 9, 9, 11, 62)):
    rc.column_dimensions[col].width = w
rc.freeze_panes = "A4"

# ================================================================= EQUATIONS
EQ = [
    ("h", "Thesis correlations (T_in = 500 K only)"),
    ("p", "(4.1) h/h0 = 1.234 - 0.501 Re* + 0.204 Re*^2 + 0.595 phi - 0.157 phi^2 - 0.123 Re* phi      R^2 = 0.81, max 11.1 %, avg 5.0 %   (Re* = Re/10,000, phi in %)"),
    ("p", "(4.2) f/f0 = 1.020 - 0.030 Re* - 0.025 Re*^2 + 0.227 phi - 0.124 phi^2 + 0.049 Re* phi      R^2 = 0.66, max 9.0 %, avg 4.1 %"),
    ("p", "(4.3) eta_th = 2.775 + 6.528 ln(Re)      R^2 = 0.981, max 1.3 %   (Ag-MgO 1 %)"),
    ("h", "Linear-in-T* set (sheet Results; coefficients are live there)"),
    ("p", "Same forms as 4.1 to 4.3 with T* = (T_in - T_amb)/I_b: h/h0 and f/f0 gain a T* term (coefficient about zero); eta_th = 88.19 - 0.700 ln Re - 480.7 T* + 41.23 T* ln Re (R^2 = 0.982)."),
    ("h", "Mirror-style set (sheet Mirror-style; phi as a fraction, T_in in K, Pr of the hybrid at T_in and phi)"),
    ("p", "h = 0.022954 Re^0.83948 (Pr/(1-phi))^0.50208 + 1.3754e6 / T_in^1.711 - 0.013801 Re phi        R^2 = 0.9976, max 5.05 %, avg 1.98 % (36 fitted points)"),
    ("p", "f = 3.1983 / Re^0.58154 - 2.1851e7 / Re^2.5553        R^2 = 0.9700, max 8.03 %, avg 3.61 % (36 fitted points)"),
    ("p", "eta_th = 62.561 + 1.3092 ln(Re) - 16904 ((T_in - 300)/1000)^1.6964 / Re^0.49334 + 30.397 phi        R^2 = 0.9947, max 2.88 %, avg 0.80 % (54 points)"),
    ("p", "Validity: 5,000 <= Re <= 30,000; 400 <= T_in <= 600 K; 0.005 <= phi <= 0.02."),
    ("h", "Performance equations"),
    ("p", "PEC = (Nu/Nu0)/(f/f0)^(1/3);  PEC_h = (h/h0)/(f/f0)^(1/3);  S_gen,T = S_gen,F + S_gen,H;  Be = S_gen,H/S_gen,T;  Ns = S_gen,T(enhanced)/S_gen,T(smooth)."),
    ("p", "Heat chain: q'' = h (T_w - T_f); h ~ k/delta; Nu = hD/k = D/delta; T_w - T_f = q'' delta/k."),
    ("h", "Property models (thesis Section 3.7)"),
    ("p", "rho_hnf = (1-phi) rho_bf + phi_p1 rho_p1 + phi_p2 rho_p2; Cp_hnf = [(1-phi) rho_bf Cp_bf + phi_p1 rho_p1 Cp_p1 + phi_p2 rho_p2 Cp_p2]/rho_hnf; k_hnf = k_bf (1 + 3.37 phi); mu_hnf = mu_bf (1 + 1.9 phi + 471.4 phi^2)."),
    ("p", "Syltherm 800: rho = 1105.702 - 0.4153495 T; Cp = 1107.798 + 1.7088 T; k = 0.190021 - 1.875266e-4 T - 5.753496e-10 T^2; mu = 8.486612e-2 - 5.541277e-4 T + 1.388458e-6 T^2 - 1.566584e-9 T^3 + 6.672331e-13 T^4 (T in K, SI units)."),
]
text_sheet("EQUATIONS", "EQUATIONS: all equations used or produced", EQ)

# ================================================================== WARNINGS
W = [
    ("h", "Status of the numbers"),
    ("p", "Predicted (yellow): exergy at 400 K (smooth, improved), 600 K (all three); correlation dataset at 400 and 600 K except the one 400 K run; every eta_th, h and f at those temperatures. Replace them before any use outside a draft."),
    ("p", "The exergy figure shows all points as solid markers at the advisor's request; only this workbook records which are predicted."),
    ("h", "Known data issues"),
    ("p", "1. Heated length: 2.0 m (Q_u/(q'' pi D)); the thesis text mentions both 2,000 and 4,000 mm. The smooth-tube f0 uses L = 2 m as in the Grand files."),
    ("p", "2. Smooth tube at 500 K: its energy balance gives Q_u = 15,538 W, not the imposed 15,657 W. The thesis eta_ex (36.44 %) rests on 15,538 W; with 15,657 W it would be 36.74 %, which would shrink the smooth-to-improved gap at 500 K from 0.35 to 0.05 points."),
    ("p", "3. Constant against variable properties: the 500 K runs use rho 747.2 and 810.13 kg/m3; the 400 K run uses the polynomials."),
    ("p", "4. Effective Re of the runs: 4,849 (Ag-MgO, 400 K), 4,917 (improved, 500 K), 5,000 (Ag-MgO, 500 K), from the mass flows and the polynomial viscosities."),
    ("p", "5. The thesis 500 K set contains six extrapolated, repaired or diverged points, and the 2 % column comes from a Maxwell/Brinkman model rather than Timofeeva."),
    ("p", "6. The exported Fluent field p_out is a duplicate temperature; p_out = 0 Pa gauge is used."),
    ("p", "7. Thesis Chapter 5 quotes eta_ex = 86.86 %, which contradicts the 35 to 37 % of Chapter 4."),
    ("p", "8. The thesis states Mwesigye 2016a both as 'up to 170 %' and as '4 to 68 %'; the deck uses 4 to 68 %."),
    ("h", "Limits of the predictions"),
    ("p", "n = 0.2148 comes from one run; eta_th at 600 K could be 2 to 3 points lower with n = 0.4. The 600 K outlet at Re = 5,000 (about 690 K) exceeds the Syltherm 800 limit. h/h0 at 400 K could not be checked because there is no smooth run at 400 K."),
    ("h", "Decisions taken"),
    ("p", "T_in enters the linear correlations as T* = (T_in - T_amb)/I_b. f is independent of phi and T_in in the mirror-style fit. h and f fits exclude the 18 flagged points; eta_th uses all 54."),
]
text_sheet("WARNINGS", "WARNINGS: data issues, assumptions and limits", W)

# =================================================================== FIGURES
fg = GRAND.create_sheet("FIGURES")
fg["A1"] = "FIGURES"
fg["A1"].font = Font(name=FN, size=14, bold=True, color=NAVY)
fg["A2"] = "1. Exergetic efficiency against (T_in - T_amb)/I_b (exact figure as sent)"
fg["A2"].font = f_bold
img = XLImage("Exergy figure - Tin 400, 500, 600 K.png"); img.width, img.height = 650, 520
fg.add_image(img, "A3")
fg["N2"] = "2. Parity plots of the mirror-style correlations (open markers: predicted; crosses: excluded from the h and f fits)"
fg["N2"].font = f_bold
img2 = XLImage("_work/corr/parity.png"); img2.width, img2.height = 1050, 336
fg.add_image(img2, "N3")
fg["N22"] = "3. Typeset correlations page (reference layout)"
fg["N22"].font = f_bold
img3 = XLImage("Correlations page - mirror style.png"); img3.width, img3.height = 620, 877
fg.add_image(img3, "N23")

# =================================================================== SCRIPTS
sc = GRAND.create_sheet("SCRIPTS")
sc["A1"] = "SCRIPTS: full text of the code behind these results (also stored in the repository folder _scripts)"
sc["A1"].font = Font(name=FN, size=13, bold=True, color=NAVY)
r = 3
for path, desc in (("_scripts/build_exergy_file.py", "Builds the exergy workbook sheets"),
                   ("_scripts/build_exergy_figure.py", "Draws the exergy figure from the workbook values"),
                   ("_scripts/prepare_correlation_data.py", "Builds the 54-row h, f, eta_th dataset (run from _work/corr)"),
                   ("_scripts/build_correlation_file.py", "Builds the correlation sheets (linear fits, Mirror-style sheet)"),
                   ("_scripts/fit_mirror_style.py", "Nonlinear least-squares fits; rerun after real data arrive"),
                   ("_scripts/render_equations.py", "Typesets slide equations (newtx)"),
                   ("_scripts/build_grand_file.py", "Builds this workbook")):
    sc.cell(row=r, column=1, value=f"### {path}: {desc}").font = Font(name=FN, bold=True, color=NAVY)
    r += 1
    for line in Path(path).read_text().splitlines():
        c = sc.cell(row=r, column=1, value=line[:1000])
        c.font = Font(name="Courier New", size=9)
        r += 1
    r += 1
sc.column_dimensions["A"].width = 160

# ================================================================= ordering
order = ["INDEX", "METHOD", "SOURCES", "RUN CHECKLIST", "EQUATIONS", "WARNINGS", "FIGURES",
         "EX README", "Exergy", "Fluent outputs", "Constants", "Properties", "Model check", "Figure data", "Figure",
         "CORR README", "Results", "Mirror-style", "Data", "Eta data", "Fits", "Actual400", "Data500", "Props", "Settings", "SCRIPTS"]
names = {ws.title for ws in GRAND.worksheets}
rename = {"README": "EX README"}
if "README" in names:
    GRAND["README"].title = "EX README"
GRAND._sheets = [GRAND[n] for n in order]
colors = {"Guide": "1F3864", "Exergy": "2F75B5", "Correlations": "06B254"}
grp = {n: g for n, g, _ in sheets_info}
for ws in GRAND.worksheets:
    ws.sheet_properties.tabColor = colors.get(grp.get(ws.title, "Guide"), "808080")
GRAND.save(OUT)
print("saved", OUT, len(GRAND.worksheets), "sheets")
