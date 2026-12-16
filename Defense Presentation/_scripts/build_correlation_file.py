"""Correlations with inlet temperature: h/h0, f/f0 and eta_th.

ACTUAL = thesis dataset at T_in = 500 K plus the new 400 K Ag-MgO run.
PREDICTED = formulas, to be replaced by real runs.
Usage: python3 build_correlation_file.py OUT.xlsx
"""
import sys
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

out = sys.argv[1]
H500 = np.load("_work/corr/H500.npy")      # h/h0, rows Re, cols phi 0.5/1/2
F500 = np.load("_work/corr/F500.npy")      # f/f0
RE = [5000, 10000, 15000, 20000, 25000, 30000]
PHI = [0.5, 1.0, 2.0]
TIN = [400, 500, 600]

wb = Workbook()
NAVY = "1F3864"
FN = "Times New Roman"
f_norm, f_bold = Font(name=FN, size=11), Font(name=FN, size=11, bold=True)
f_in = Font(name=FN, size=11, color="0000FF")
f_h = Font(name=FN, size=11, bold=True, color="FFFFFF")
fill_h = PatternFill("solid", fgColor=NAVY)
fill_a = PatternFill("solid", fgColor="E2F0D9")      # actual
fill_s = PatternFill("solid", fgColor="FCE4D6")      # actual, thesis point that was extrapolated / other model
fill_p = PatternFill("solid", fgColor="FFE699")      # predicted
thin = Side(style="thin", color="999999")
box = Border(left=thin, right=thin, top=thin, bottom=thin)


def head(ws, row, labels, col=1, height=34):
    for j, t in enumerate(labels):
        c = ws.cell(row=row, column=col + j, value=t)
        c.font, c.fill, c.border = f_h, fill_h, box
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = height


def style(c, font=f_norm, fill=None, fmt=None, center=True):
    c.font, c.border = font, box
    if fill:
        c.fill = fill
    if fmt:
        c.number_format = fmt
    if center:
        c.alignment = Alignment(horizontal="center")


# ================================================================== Settings
st = wb.active
st.title = "Settings"
head(st, 1, ["Constant", "Value", "Unit", "Source"])
S = [
    ("T_amb", 300, "K", "Thesis"),
    ("I_b", 1000, "W/m2", "Thesis"),
    ("A_a", 19.31, "m2", "Grand_Efficiency_File"),
    ("Q_u imposed", 15656.891, "W", "Fluent heat_transfer_rate-op (fixed flux)"),
    ("q'' imposed", 37764.874, "W/m2", "Fluent wall_heat_flux-op"),
    ("D (inner diameter)", 0.066, "m", "Thesis"),
    ("L (heated length)", 2.0, "m", "Q_u / q'' / (pi D)"),
    ("D_o (outer diameter)", 0.07, "m", "Thesis"),
    ("emissivity", 0.095, "-", "Thesis Eq. 3.20"),
    ("sigma", 5.670374e-8, "W/m2K4", "Stefan-Boltzmann"),
    ("V_w (wind)", 2, "m/s", "Thesis"),
    ("eta_el", 0.3, "-", "Thesis"),
    ("A_o = pi D_o L", "=PI()*B9*B8", "m2", "Outer area"),
    ("T_sky", "=0.0552*B2^1.5", "K", "Swinbank"),
    ("h_v", "=4*B12^0.58*B9^-0.42", "W/m2K", "Thesis Eq. 3.20"),
    ("Flow-area factor (promoter)", 0.9713521, "-", "Tube area minus promoter wall"),
    ("Sweep: T* = (T_in - T_amb)/I_b", "", "", "Used as the inlet-temperature variable (same as the exergy figure)"),
]
for i, (n, v, u, s) in enumerate(S, 2):
    st.cell(row=i, column=1, value=n)
    st.cell(row=i, column=2, value=v)
    st.cell(row=i, column=3, value=u)
    st.cell(row=i, column=4, value=s)
    for j in range(1, 5):
        style(st.cell(row=i, column=j), f_in if (j == 2 and not str(v).startswith("=") and v != "") else f_norm, center=(j != 1 and j != 4))
for col, w in zip("ABCD", (34, 16, 10, 70)):
    st.column_dimensions[col].width = w
# addresses
TAMB, IB, AA, QU, QPP, D, L, DO, EPS, SIG, VW, ETAEL, AO, TSKY, HV, FA = (
    f"Settings!$B${r}" for r in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17))

# ==================================================================== Props
pr = wb.create_sheet("Props")
head(pr, 1, ["Fluid", "T (K)", "phi (%)", "rho", "Cp", "k", "mu", "Pr"])
fluids = [("Syltherm 800", 0.0), ("Ag-MgO 0.5 %", 0.5), ("Ag-MgO 1 %", 1.0), ("Ag-MgO 2 %", 2.0)]
PROW = {}
for b, (name, phi) in enumerate(fluids):
    for t, T in enumerate(TIN):
        r = 3 + b * 4 + t
        PROW[(b, T)] = r
        pr.cell(row=r, column=1, value=name)
        pr.cell(row=r, column=2, value=T).font = f_in
        pr.cell(row=r, column=3, value=phi).font = f_in
        Tt, p = f"B{r}", f"C{r}/100"
        rb = f"(1105.702-0.4153495*{Tt})"
        cb = f"(1107.798+1.7088*{Tt})"
        kb = f"(0.190021-0.0001875266*{Tt}-5.753496E-10*{Tt}^2)"
        mb = f"(0.08486612-0.0005541277*{Tt}+1.388458E-06*{Tt}^2-1.566584E-09*{Tt}^3+6.672331E-13*{Tt}^4)"
        pr[f"D{r}"] = f"=(1-{p})*{rb}+{p}/2*10500+{p}/2*3580"
        pr[f"E{r}"] = f"=((1-{p})*{rb}*{cb}+{p}/2*10500*235+{p}/2*3580*955)/D{r}"
        pr[f"F{r}"] = f"={kb}*(1+3.37*{p})"
        pr[f"G{r}"] = f"={mb}*(1+1.9*{p}+471.4*({p})^2)"
        pr[f"H{r}"] = f"=G{r}*E{r}/F{r}"
        for j in range(1, 9):
            style(pr.cell(row=r, column=j), f_in if j in (2, 3) else f_norm,
                  fmt={4: "0.0", 5: "0.0", 6: "0.0000", 7: "0.0000E+00", 8: "0.00"}.get(j))
pr["A21"] = "Syltherm 800 polynomials (valid 233-673 K); Ag-MgO 50:50 mixture rules for rho and Cp; Timofeeva brick-shape k and mu."
pr["A21"].font = Font(name=FN, italic=True)
for col in "ABCDEFGH":
    pr.column_dimensions[col].width = 15

# ================================================================== Data500
d5 = wb.create_sheet("Data500")
d5["A1"] = "Thesis dataset at T_in = 500 K (ACTUAL). h/h0 and f/f0 are the values of Grand_Concen_File; raw 1 % columns are Fluent outputs."
d5["A1"].font = f_bold
head(d5, 3, ["Re", "h/h0 0.5 %", "h/h0 1 %", "h/h0 2 %", "f/f0 0.5 %", "f/f0 1 %", "f/f0 2 %"])
for i, r in enumerate(RE):
    row = 4 + i
    d5.cell(row=row, column=1, value=r)
    for j in range(3):
        d5.cell(row=row, column=2 + j, value=float(H500[i, j]))
        d5.cell(row=row, column=5 + j, value=float(F500[i, j]))
    for j in range(1, 8):
        style(d5.cell(row=row, column=j), f_in, fmt="0.0000" if j > 1 else None)
head(d5, 12, ["Re", "T_out (K)", "T_wall outer (K)", "q'' (W/m2)", "mdot (kg/s)", "p_in (Pa)", "rho (kg/m3)", "T_bulk (K)", "h (W/m2K)"])
raw = [(538.78568, 764.08624, 37764.874, 0.21991858, 9.5845491), (519.4097, 661.82004, 37764.831, 0.43983715, 26.595307),
       (512.65722, 618.1771, 37759.263, 0.65975573, 76.42568), (509.35666, 594.84677, 37764.515, 0.8796743, 99.316052),
       (506.0561, 571.51644, 37769.767, 1.099593, 122.206424), (502.75554, 548.18611, 37775.019, 1.319511, 145.096796)]
for i, (to, tw, q, m, pi) in enumerate(raw):
    r = 13 + i
    vals = [RE[i], to, tw, q, m, pi, 810.13]
    for j, v in enumerate(vals, 1):
        d5.cell(row=r, column=j, value=v)
        style(d5.cell(row=r, column=j), f_in)
    d5[f"H{r}"] = f"=(500+B{r})/2"
    d5[f"I{r}"] = f"=D{r}/(C{r}-H{r})"
    style(d5[f"H{r}"], fmt="0.00")
    style(d5[f"I{r}"], fmt="0.00")
d5["A20"] = ("Known issues in the thesis dataset: 0.5 % at Re 15,000 and 20,000 had diverged runs (values repaired); 0.5 % at Re 30,000 and 1 % at Re 25,000 and 30,000 "
             "were never run (extrapolated); every 2 % point comes from a different property model (Maxwell/Brinkman).")
d5["A20"].font = Font(name=FN, italic=True)
for col in "ABCDEFGHI":
    d5.column_dimensions[col].width = 15

# ================================================================ Actual400
a4 = wb.create_sheet("Actual400")
a4["A1"] = "New run: improved geometry + Ag-MgO 1 %, T_in = 400 K, Re about 5,000 (ACTUAL), and the calibration it provides"
a4["A1"].font = f_bold
head(a4, 3, ["Fluent output / quantity", "Value", "Unit", "Note"])
rows4 = [
    ("heat_transfer_rate", 15656.891, "W", "Fluent"),
    ("mdot_in", 0.58641503, "kg/s", "Fluent"),
    ("p_in (= dP, p_out = 0)", 55.139539, "Pa", "Fluent"),
    ("t_in", 400, "K", "Fluent"),
    ("t_out", 415.73195, "K", "Fluent"),
    ("t_wall (outer)", 586.11595, "K", "Fluent"),
    ("tau_wall", 0.22964845, "Pa", "Fluent"),
    ("wall_heat_flux", 37764.877, "W/m2", "Fluent"),
    ("T_bulk = (t_in + t_out)/2", "=(B7+B8)/2", "K", "Same definition as the thesis"),
    ("h = q''/(T_wall - T_bulk)", "=B11/(B9-B12)", "W/m2K", "Thesis definition"),
    ("rho (Ag-MgO 1 %, 400 K)", f"=Props!D{PROW[(2,400)]}", "kg/m3", "Polynomial"),
    ("mu (Ag-MgO 1 %, 400 K)", f"=Props!G{PROW[(2,400)]}", "Pa s", "Polynomial"),
    ("Re effective = 4*mdot/(pi D mu)", f"=4*B5/(PI()*{D}*B15)", "-", "Slightly below 5,000"),
    ("Flow area = pi/4 D^2 x factor", f"=PI()/4*{D}^2*{FA}", "m2", ""),
    ("u_m = mdot/(rho A)", "=B5/(B14*B17)", "m/s", ""),
    ("f = 2 tau/(rho u_m^2)", "=2*B10/(B14*B18^2)", "-", "Fanning, thesis definition"),
    ("--- smooth tube, same Re, 500 K run ---", "", "", "f0 depends on Re only"),
    ("dP0 (smooth, Re 5,000)", 4.3182269, "Pa", "Grand_Efficiency_File"),
    ("mdot0 (smooth, Re 5,000)", 0.20882601, "kg/s", ""),
    ("rho0 (constant, run)", 747.2, "kg/m3", ""),
    ("tau0 = dP0 D/(4 L)", f"=B21*{D}/(4*{L})", "Pa", "Thesis definition"),
    ("u0 = mdot0/(rho0 pi/4 D^2)", f"=B22/(B23*PI()/4*{D}^2)", "m/s", ""),
    ("f0 = 2 tau0/(rho0 u0^2)", "=2*B24/(B23*B25^2)", "-", ""),
    ("f/f0 (ACTUAL, 400 K)", "=B19/B26", "-", "Compare with the 500 K value on sheet Data500"),
    ("f/f0 at 500 K (1 %, Re 5,000)", "=Data500!F4", "-", ""),
    ("--- calibration of the temperature scaling ---", "", "", ""),
    ("Re exponent a = ln(h20000/h5000)/ln 4 (500 K, 1 %)", "=LN(Data500!I16/Data500!I13)/LN(4)", "-", "h rises about as Re^0.72"),
    ("h at 400 K corrected to Re = 5,000", "=B13*(5000/B16)^B30", "W/m2K", ""),
    ("h at 500 K (1 %, Re 5,000)", "=Data500!I13", "W/m2K", ""),
    ("k ratio (400 K / 500 K)", f"=Props!F{PROW[(2,400)]}/Props!F{PROW[(2,500)]}", "-", ""),
    ("Pr ratio (400 K / 500 K)", f"=Props!H{PROW[(2,400)]}/Props!H{PROW[(2,500)]}", "-", ""),
    ("n in h ~ k Pr^n (calibrated)", "=LN(B31/B32/B33)/LN(B34)", "-", "Classical value is 0.4: sensitivity noted on README"),
    ("dP calibration c", (f"=B6/(Data500!F13*(Props!G{PROW[(2,400)]}^2/Props!D{PROW[(2,400)]})"
                          f"/(Props!G{PROW[(2,500)]}^2/Props!D{PROW[(2,500)]}))"), "-", "dP ~ mu^2/rho at fixed Re and f"),
]
# fix: first element order (row 4..)
for i, (n, v, u, note) in enumerate(rows4, 4):
    a4.cell(row=i, column=1, value=n)
    a4.cell(row=i, column=2, value=v)
    a4.cell(row=i, column=3, value=u)
    a4.cell(row=i, column=4, value=note)
    inp = not (isinstance(v, str) and v.startswith("=")) and v != ""
    for j in range(1, 5):
        style(a4.cell(row=i, column=j), f_in if (j == 2 and inp) else f_norm, fill=fill_a if j == 2 and inp else None,
              fmt=("0.0000" if j == 2 else None), center=(j in (2, 3)))
for col, w in zip("ABCD", (52, 16, 10, 60)):
    a4.column_dimensions[col].width = w
# row map: 4 heat,5 mdot,6 pin,7 tin,8 tout,9 twall,10 tau,11 flux,12 Tbulk,13 h,14 rho,15 mu,16 Re_eff,17 area,18 um,19 f,
# 20 header,21 dP0,22 mdot0,23 rho0,24 tau0,25 u0,26 f0,27 f/f0,28 f/f0 500,29 header,30 a,31 h400c,32 h500,33 kratio,34 Pr ratio,35 n,36 c
N_ = "Actual400!$B$35"
C_ = "Actual400!$B$36"

# ===================================================================== Data
dt = wb.create_sheet("Data")
dt["A1"] = "h/h0 and f/f0 against Re, phi and T_in. Green = ACTUAL, orange = ACTUAL point of the thesis set that was extrapolated or uses another model, yellow = PREDICTED."
dt["A1"].font = f_bold
head(dt, 4, ["Status", "T_in (K)", "phi (%)", "Re", "Note", "Re*", "Re*^2", "phi", "phi^2", "Re*phi", "T*", "h/h0", "f/f0",
             "h/h0 fitted", "f/f0 fitted", "dev h (%)", "dev f (%)"], height=36)
R0 = 5
flags500 = {(0, 2): "0.5 %, Re 15,000: diverged run, repaired", (0, 3): "0.5 %, Re 20,000: diverged run, repaired",
            (0, 5): "0.5 %, Re 30,000: never run, extrapolated", (1, 4): "1 %, Re 25,000: never run, extrapolated",
            (1, 5): "1 %, Re 30,000: never run, extrapolated"}
PRED = {}
for t, T in enumerate(TIN):
    for i, re_ in enumerate(RE):
        for j, ph in enumerate(PHI):
            r = R0 + t * 18 + i * 3 + j
            base500 = R0 + 18 + i * 3 + j
            if T == 500:
                status, fill = "ACTUAL", fill_a
                note = flags500.get((j, i), "2 %: Maxwell/Brinkman model" if j == 2 else "")
                if note:
                    status, fill = "ACTUAL*", fill_s
            elif T == 400 and i == 0 and j == 1:
                status, fill, note = "ACTUAL", fill_a, "f/f0 measured (f0 from the smooth run at the same Re); h/h0 uses a predicted h0"
            else:
                status, fill, note = "PREDICTED", fill_p, ""
            dt[f"A{r}"] = status
            dt[f"B{r}"] = T
            dt[f"C{r}"] = ph
            dt[f"D{r}"] = re_
            dt[f"E{r}"] = note
            dt[f"F{r}"] = f"=D{r}/10000"
            dt[f"G{r}"] = f"=F{r}^2"
            dt[f"H{r}"] = f"=C{r}"
            dt[f"I{r}"] = f"=C{r}^2"
            dt[f"J{r}"] = f"=F{r}*C{r}"
            dt[f"K{r}"] = f"=(B{r}-{TAMB})/{IB}"
            if T == 500:
                dt[f"L{r}"] = f"=Data500!{'BCD'[j]}{4+i}"
                dt[f"M{r}"] = f"=Data500!{'EFG'[j]}{4+i}"
            else:
                bP, b5 = j + 1, j + 1
                def pr_(col, blk, TT):
                    return f"Props!${col}${PROW[(blk, TT)]}"
                sf_h = (f"(({pr_('F',bP,T)}/{pr_('F',b5,500)})*({pr_('H',bP,T)}/{pr_('H',b5,500)})^{N_})"
                        f"/(({pr_('F',0,T)}/{pr_('F',0,500)})*({pr_('H',0,T)}/{pr_('H',0,500)})^{N_})")
                dt[f"L{r}"] = f"=L{base500}*{sf_h}"
                if T == 400 and i == 0 and j == 1:
                    dt[f"M{r}"] = "=Actual400!B27"
                else:
                    dt[f"M{r}"] = f"=M{base500}"
            for col in "ABCDEFGHIJKLMNOPQ":
                c = dt[f"{col}{r}"]
                style(c, f_bold if col == "A" else f_norm, fill=fill if col in "ABCDE" or col in "LM" else None,
                      fmt={"F": "0.0", "G": "0.00", "H": "0.0", "I": "0.00", "J": "0.00", "K": "0.0", "L": "0.0000", "M": "0.0000",
                           "N": "0.0000", "O": "0.0000", "P": "0.0", "Q": "0.0"}.get(col),
                      center=(col != "E"))
LAST = R0 + 53
dt.column_dimensions["E"].width = 58
for col in "ABCDFGHIJKLMNOPQ":
    dt.column_dimensions[col].width = 11
dt.freeze_panes = "A5"

# ================================================================== Eta data
ed = wb.create_sheet("Eta data")
ed["A1"] = "Thermal efficiency of the improved geometry + Ag-MgO 1 % against Re and T_in (Eq. 3.19 with the loss of Eq. 3.20)."
ed["A1"].font = f_bold
head(ed, 3, ["Status", "T_in (K)", "Re", "ln Re", "T*", "T* ln Re", "mdot (kg/s)", "rho (kg/m3)", "T_out (K)", "T_bulk (K)", "h (W/m2K)",
             "T_wall outer (K)", "Q_loss (W)", "dP (Pa)", "P_p (W)", "eta_th (%)", "eta_th fitted (%)", "dev (%)", "Note"], height=40)
E0 = 4
for t, T in enumerate(TIN):
    for i, re_ in enumerate(RE):
        r = E0 + t * 6 + i
        act500 = T == 500
        act400 = T == 400 and i == 0
        status = "ACTUAL" if (act500 or act400) else "PREDICTED"
        fill = fill_a if status == "ACTUAL" else fill_p
        note = ""
        if act500 and i >= 4:
            status, fill, note = "ACTUAL*", fill_s, "Re 25,000 and 30,000 were never run (extrapolated in the thesis)"
        if act400:
            note = "Fluent run, Re effective about 4,850"
        ed[f"A{r}"] = status
        ed[f"B{r}"] = T
        ed[f"C{r}"] = re_
        ed[f"D{r}"] = f"=LN(C{r})"
        ed[f"E{r}"] = f"=(B{r}-{TAMB})/{IB}"
        ed[f"F{r}"] = f"=E{r}*D{r}"
        p1 = lambda col, TT: f"Props!${col}${PROW[(2, TT)]}"
        if act500:
            ed[f"G{r}"] = f"=Data500!E{13+i}"
            ed[f"H{r}"] = f"=Data500!G{13+i}"
            ed[f"I{r}"] = f"=Data500!B{13+i}"
            ed[f"K{r}"] = f"=Data500!I{13+i}"
            ed[f"L{r}"] = f"=Data500!C{13+i}"
            ed[f"N{r}"] = f"=Data500!F{13+i}"
        elif act400:
            ed[f"G{r}"] = "=Actual400!B5"
            ed[f"H{r}"] = "=Actual400!B14"
            ed[f"I{r}"] = "=Actual400!B8"
            ed[f"K{r}"] = "=Actual400!B13"
            ed[f"L{r}"] = "=Actual400!B9"
            ed[f"N{r}"] = "=Actual400!B6"
        else:
            ed[f"G{r}"] = f"=C{r}*PI()*{D}*{p1('G',T)}/4*{FA}"
            ed[f"H{r}"] = f"={p1('D',T)}"
            ed[f"I{r}"] = f"=B{r}+{QU}/(G{r}*{p1('E',T)})"
            ed[f"K{r}"] = (f"=Data500!$I${13+i}*({p1('F',T)}/{p1('F',500)})*({p1('H',T)}/{p1('H',500)})^{N_}")
            ed[f"L{r}"] = f"=J{r}+{QPP}/K{r}"
            ed[f"N{r}"] = (f"=Data500!$F${13+i}*{C_}*({p1('G',T)}^2/{p1('D',T)})/({p1('G',500)}^2/{p1('D',500)})")
        ed[f"J{r}"] = f"=(B{r}+I{r})/2"
        hr = f"({EPS}*{SIG}*(L{r}+{TSKY})*(L{r}^2+{TSKY}^2))"
        ed[f"M{r}"] = f"={AO}*({hr}*(L{r}-{TSKY})+{HV}*(L{r}-{TAMB}))"
        ed[f"O{r}"] = f"=G{r}/H{r}*N{r}"
        ed[f"P{r}"] = f"=({QU}-M{r}-O{r}/{ETAEL})/({AA}*{IB})*100"
        ed[f"S{r}"] = note
        for j in range(1, 20):
            c = ed.cell(row=r, column=j)
            style(c, f_bold if j == 1 else f_norm, fill=fill if j in (1, 2, 3, 16) else None,
                  fmt={4: "0.000", 5: "0.0", 6: "0.000", 7: "0.0000", 8: "0.0", 9: "0.00", 10: "0.00", 11: "0.0", 12: "0.0", 13: "#,##0",
                       14: "0.00", 15: "0.000", 16: "0.00", 17: "0.00", 18: "0.0"}.get(j), center=(j != 19))
ELAST = E0 + 17
ed.column_dimensions["S"].width = 60
for col in "ABCDEFGHIJKLMNOPQR":
    ed.column_dimensions[col].width = 11
ed.freeze_panes = "A4"

# ==================================================================== Fits
ft = wb.create_sheet("Fits")
ft["A1"] = "Fitted coefficients (LINEST, live). T* = (T_in - T_amb)/I_b."
ft["A1"].font = f_bold
head(ft, 3, ["Equation", "Term", "Coefficient", "Thesis value (500 K only)", "Check"])
Y = {"h": f"Data!$L${R0}:$L${LAST}", "f": f"Data!$M${R0}:$M${LAST}"}
X6 = f"Data!$F${R0}:$K${LAST}"
Y500 = {"h": f"Data!$L${R0+18}:$L${R0+35}", "f": f"Data!$M${R0+18}:$M${R0+35}"}
X5_500 = f"Data!$F${R0+18}:$J${R0+35}"
YE = f"'Eta data'!$P${E0}:$P${ELAST}"
XE = f"'Eta data'!$D${E0}:$F${ELAST}"
YE500 = f"'Eta data'!$P${E0+6}:$P${E0+11}"
XE500 = f"'Eta data'!$D${E0+6}:$D${E0+11}"
terms6 = ["constant", "Re*", "Re*^2", "phi", "phi^2", "Re* phi", "T*"]
thesis_h = [1.234, -0.501, 0.204, 0.595, -0.157, -0.123]
thesis_f = [1.020, -0.030, -0.025, 0.227, -0.124, 0.049]
FR = {}
row = 4


def block(name, y, x, m, termlist, thesis=None, key=None):
    global row
    FR[key] = {}
    for k, term in enumerate(termlist):
        ft.cell(row=row, column=1, value=name if k == 0 else "")
        ft.cell(row=row, column=2, value=term)
        idx = m + 1 if k == 0 else m - k + 1
        ft.cell(row=row, column=3, value=f"=INDEX(LINEST({y},{x},TRUE,TRUE),1,{idx})")
        if thesis and k < len(thesis):
            ft.cell(row=row, column=4, value=thesis[k])
            ft.cell(row=row, column=5, value=f"=C{row}-D{row}")
        for j in range(1, 6):
            style(ft.cell(row=row, column=j), f_in if j == 4 else f_norm, fmt="0.0000" if j in (3, 4, 5) else None, center=(j != 1))
        FR[key][k] = f"Fits!$C${row}"
        row += 1
    ft.cell(row=row, column=2, value="R^2")
    ft.cell(row=row, column=3, value=f"=INDEX(LINEST({y},{x},TRUE,TRUE),3,1)")
    for j in range(1, 6):
        style(ft.cell(row=row, column=j), f_bold, fmt="0.000" if j == 3 else None, center=(j != 1))
    FR[key]["r2"] = f"Fits!$C${row}"
    row += 2


block("h/h0, thesis check (500 K, Eq. 4.1)", Y500["h"], X5_500, 5, terms6[:6], thesis_h, "h5")
block("f/f0, thesis check (500 K, Eq. 4.2)", Y500["f"], X5_500, 5, terms6[:6], thesis_f, "f5")
block("eta_th, thesis check (500 K, Eq. 4.3)", YE500, XE500, 1, ["constant", "ln Re"], [2.775, 6.528], "e5")
block("h/h0 with T_in (NEW)", Y["h"], X6, 6, terms6, None, "hN")
block("f/f0 with T_in (NEW)", Y["f"], X6, 6, terms6, None, "fN")
block("eta_th with T_in (NEW)", YE, XE, 3, ["constant", "ln Re", "T*", "T* ln Re"], None, "eN")
for col, w in zip("ABCDE", (40, 12, 14, 24, 10)):
    ft.column_dimensions[col].width = w

# fitted values and deviations
for t in range(3):
    for i in range(6):
        for j in range(3):
            r = R0 + t * 18 + i * 3 + j
            for key, col, fcol, dcol, ycol in (("hN", "N", "N", "P", "L"), ("fN", "O", "O", "Q", "M")):
                co = FR[key]
                expr = (f"={co[0]}+{co[1]}*F{r}+{co[2]}*G{r}+{co[3]}*H{r}+{co[4]}*I{r}+{co[5]}*J{r}+{co[6]}*K{r}")
                dt[f"{col}{r}"] = expr
                dt[f"{dcol}{r}"] = f"=ABS({col}{r}-{ycol}{r})/{ycol}{r}*100"
for r in range(E0, ELAST + 1):
    co = FR["eN"]
    ed[f"Q{r}"] = f"={co[0]}+{co[1]}*D{r}+{co[2]}*E{r}+{co[3]}*F{r}"
    ed[f"R{r}"] = f"=ABS(Q{r}-P{r})/P{r}*100"

# =================================================================== Results
rs = wb.create_sheet("Results")
rs["A1"] = "Correlations with inlet temperature (valid 5,000 <= Re <= 30,000, 0.5 <= phi <= 2 %, 400 <= T_in <= 600 K; T* = (T_in - T_amb)/I_b)"
rs["A1"].font = Font(name=FN, size=12, bold=True, color=NAVY)
head(rs, 3, ["Quantity", "Equation (live)", "R^2", "Max deviation (%)", "Average deviation (%)"])
cf = lambda k, n: FR[k][n]
rs["A4"] = "h/h0"
rs["B4"] = ('="h/h0 = "&TEXT(' + cf("hN", 0) + ',"0.000")&" "&TEXT(' + cf("hN", 1) + ',"+0.000;-0.000")&" Re* "&TEXT(' + cf("hN", 2) +
            ',"+0.000;-0.000")&" Re*^2 "&TEXT(' + cf("hN", 3) + ',"+0.000;-0.000")&" phi "&TEXT(' + cf("hN", 4) + ',"+0.000;-0.000")&" phi^2 "&TEXT(' +
            cf("hN", 5) + ',"+0.000;-0.000")&" Re* phi "&TEXT(' + cf("hN", 6) + ',"+0.000;-0.000")&" T*"')
rs["C4"] = f"={cf('hN','r2')}"
rs["D4"] = f"=MAX(Data!P{R0}:P{LAST})"
rs["E4"] = f"=AVERAGE(Data!P{R0}:P{LAST})"
rs["A5"] = "f/f0"
rs["B5"] = ('="f/f0 = "&TEXT(' + cf("fN", 0) + ',"0.000")&" "&TEXT(' + cf("fN", 1) + ',"+0.000;-0.000")&" Re* "&TEXT(' + cf("fN", 2) +
            ',"+0.000;-0.000")&" Re*^2 "&TEXT(' + cf("fN", 3) + ',"+0.000;-0.000")&" phi "&TEXT(' + cf("fN", 4) + ',"+0.000;-0.000")&" phi^2 "&TEXT(' +
            cf("fN", 5) + ',"+0.000;-0.000")&" Re* phi "&TEXT(' + cf("fN", 6) + ',"+0.000;-0.000")&" T*"')
rs["C5"] = f"={cf('fN','r2')}"
rs["D5"] = f"=MAX(Data!Q{R0}:Q{LAST})"
rs["E5"] = f"=AVERAGE(Data!Q{R0}:Q{LAST})"
rs["A6"] = "eta_th (%), Ag-MgO 1 %"
rs["B6"] = ('="eta_th = "&TEXT(' + cf("eN", 0) + ',"0.000")&" "&TEXT(' + cf("eN", 1) + ',"+0.000;-0.000")&" ln(Re) "&TEXT(' + cf("eN", 2) +
            ',"+0.000;-0.000")&" T* "&TEXT(' + cf("eN", 3) + ',"+0.000;-0.000")&" T* ln(Re)"')
rs["C6"] = f"={cf('eN','r2')}"
rs["D6"] = f"=MAX('Eta data'!R{E0}:R{ELAST})"
rs["E6"] = f"=AVERAGE('Eta data'!R{E0}:R{ELAST})"
for r in (4, 5, 6):
    for j in range(1, 6):
        style(rs.cell(row=r, column=j), f_bold if j == 1 else f_norm, fmt="0.000" if j == 3 else "0.0" if j in (4, 5) else None, center=(j != 1 and j != 2))
    rs.row_dimensions[r].height = 30
    rs.cell(row=r, column=2).alignment = Alignment(wrap_text=True, vertical="center")
rs["A8"] = "Reading the result"
rs["A8"].font = f_bold
notes = [
    "T_in does not enter h/h0 and f/f0 in the predicted data: the ratio compares each case with the smooth tube at the same T_in, so the temperature effect cancels. Its coefficient stays at about zero until real runs say otherwise.",
    "T_in enters eta_th strongly: a hotter wall loses more heat (Q_loss), so eta_th at Re = 5,000 falls from about 68 % (400 K) to 58 % (500 K) to 41 % (600 K).",
    "Thesis check (sheet Fits): the 500 K subset reproduces Eqs. 4.1 to 4.3 and their R^2.",
    "Yellow rows on sheets Data and Eta data are predictions. Replace them with the real values, set the status to ACTUAL, and every coefficient, R^2 and deviation updates.",
]
for k, t in enumerate(notes, 9):
    rs.cell(row=k, column=1, value=t).font = f_norm
    rs.merge_cells(start_row=k, start_column=1, end_row=k, end_column=5)
    rs.cell(row=k, column=1).alignment = Alignment(wrap_text=True, vertical="top")
    rs.row_dimensions[k].height = 34
for col, w in zip("ABCDE", (26, 100, 9, 17, 19)):
    rs.column_dimensions[col].width = w

# =================================================================== README
rd = wb.create_sheet("README")
lines = [
    ("Correlations with inlet temperature: h/h0, f/f0 and eta_th", True),
    ("Same approach as the thesis (Section 4.4): quadratic response surfaces for h/h0 and f/f0, a logarithmic form for eta_th; the new variable is T* = (T_in - T_amb)/I_b.", False),
    ("", False),
    ("COLOUR CODE", True),
    ("Green = ACTUAL (Fluent or thesis dataset). Orange = ACTUAL point of the thesis set that was extrapolated or uses another model (kept, as in the thesis). Yellow = PREDICTED (formula).", False),
    ("Blue font = typed input. Black font = formula.", False),
    ("", False),
    ("WHAT IS ACTUAL", True),
    ("All 500 K points of the thesis set (18 for h/h0 and f/f0, 6 for eta_th) and the new 400 K Ag-MgO 1 % run at Re about 4,850: f/f0 and eta_th are measured; its h/h0 uses a predicted smooth-tube h0, so it counts as predicted for that quantity.", False),
    ("", False),
    ("HOW THE PREDICTIONS WORK", True),
    ("h/h0 and f/f0: the ratio is taken at the same T_in as its smooth-tube reference, so only the small change of Pr_hnf/Pr_bf with T_in remains (below 0.2 %); f/f0 is held at its 500 K value. Check: the new 400 K run gives f/f0 = 1.033 against 1.047 at 500 K (1.3 % lower).", False),
    ("eta_th: h scales as k Pr^n from the 500 K value at the same Re; T_wall = T_bulk + q''/h; Q_loss and the pumping power follow the thesis equations. The exponent n is calibrated on the 400 K run (sheet Actual400).", False),
    ("", False),
    ("LIMITS TO KEEP IN MIND", True),
    ("1. n was calibrated on one point. With the classical n = 0.4, eta_th at 600 K would be about 2 to 3 points lower.", False),
    ("2. The 500 K runs used constant properties, the 400 K run used the polynomials; rerun 500 K with polynomials for consistency.", False),
    ("3. At Re = 5,000 and T_in = 600 K the outlet reaches about 690 K, above the 673 K limit of Syltherm 800.", False),
    ("4. The thesis 500 K set contains extrapolated and other-model points; they remain in the fits, exactly as in Eqs. 4.1 to 4.3.", False),
    ("", False),
    ("HOW TO REPLACE A PREDICTION", True),
    ("Type the real value over the formula in the yellow cell (h/h0 or f/f0 on sheet Data; mdot, T_out, h, T_wall, dP on sheet Eta data), set the status to ACTUAL. Fits, R^2 and deviations recalculate.", False),
]
for i, (t, b) in enumerate(lines, 1):
    c = rd.cell(row=i, column=1, value=t)
    c.font = Font(name=FN, size=12 if b else 11, bold=b, color=NAVY if b else "000000")
    c.alignment = Alignment(wrap_text=True, vertical="top")
rd.column_dimensions["A"].width = 150


# ============================================================ Mirror-style
import json
MF = json.load(open("_work/corr/mirror_fit.json"))
FR_ = np.load("_work/corr/full_rows.npy")
ms = wb.create_sheet("Mirror-style")
ms["A1"] = "Correlations in the style of the reference (nonlinear least squares). Coefficients are typed (fitted offline); fitted values, deviations and statistics are live."
ms["A1"].font = Font(name=FN, size=12, bold=True, color=NAVY)
ms["A2"] = ("h = a1 Re^b1 (Pr/(1-phi))^b2 + a3/T_in^b3 + a4 Re phi     |     f = a1/Re^b1 - a2/Re^b2     |     "
            "eta_th = a1 + a2 ln(Re) - a3 ((T_in-300)/1000)^b3 / Re^b4 + a5 phi     (phi as a fraction)")
ms["A2"].font = f_norm
head(ms, 4, ["Correlation", "a1", "b1 / a2", "b2 / a3", "a3 / b3", "b3 / b4", "a4 / a5", "Fit set", "R^2 (fit set)", "Max dev (%)", "Avg dev (%)", "R^2 (all)", "Max dev all (%)"], height=36)
CO = {}
for r, (key, label) in enumerate((("h", "h (W/m2K), Eq. 4.1"), ("f", "f (Fanning), Eq. 4.2"), ("eta", "eta_th (%), Eq. 4.3")), 5):
    ms.cell(row=r, column=1, value=label)
    for k, v in enumerate(MF[key]["params"]):
        c = ms.cell(row=r, column=2 + k, value=v)
    CO[key] = r
for r in (5, 6, 7):
    for j in range(1, 14):
        style(ms.cell(row=r, column=j), f_in if 2 <= j <= 7 else f_norm, center=(j != 1))
        if 2 <= j <= 7:
            ms.cell(row=r, column=j).number_format = "0.000000E+00" if abs(ms.cell(row=r, column=j).value or 0) > 1e4 else "0.00000"
ms["A9"] = "Parameter order: h: a1, b1, b2, a3, b3, a4.   f: a1, b1, a2, b2.   eta_th: a1, a2, a3, b3, b4, a5."
ms["A9"].font = Font(name=FN, italic=True)
head(ms, 11, ["Status", "In h and f fit (1 = yes)", "T_in (K)", "phi (%)", "Re", "Pr (hnf at T_in)", "h (W/m2K)", "f", "eta_th (%)",
              "h fitted", "f fitted", "eta fitted", "dev h (%)", "dev f (%)", "dev eta (%)"], height=40)
rowsN = len(FR_)
M0 = 12
Rei_ = np.tile(np.repeat(np.arange(6), 3), 3)
phj_ = np.tile(np.arange(3), 18)
for k in range(rowsN):
    Tk, pk, rk, prk, hk, fk, ek, ak = FR_[k]
    r = M0 + k
    i, j = Rei_[k], phj_[k]
    flagged = (j == 0 and i in (2, 3, 5)) or (j == 1 and i in (4, 5)) or (j == 2 and i == 2)
    status = "ACTUAL" if ak == 1 else "PREDICTED"
    if ak == 1 and Tk == 500 and flagged:
        status = "ACTUAL*"
    fillk = fill_a if status == "ACTUAL" else fill_s if status == "ACTUAL*" else fill_p
    vals = [status, 0 if flagged else 1, Tk, pk, rk]
    for c_, v in enumerate(vals, 1):
        ms.cell(row=r, column=c_, value=v)
    t_i = TIN.index(int(Tk))
    blk = PHI.index(pk) + 1
    ms.cell(row=r, column=6, value=f"=Props!H{PROW[(blk, int(Tk))]}")
    ms.cell(row=r, column=7, value=float(hk))
    ms.cell(row=r, column=8, value=float(fk))
    ms.cell(row=r, column=9, value=float(ek))
    P = lambda col, key=None: f"${col}${CO['h']}"
    ms[f"J{r}"] = (f"=$B$5*E{r}^$C$5*(F{r}/(1-D{r}/100))^$D$5+$E$5/C{r}^$F$5+$G$5*E{r}*D{r}/100")
    ms[f"K{r}"] = f"=$B$6/E{r}^$C$6-$D$6/E{r}^$E$6"
    ms[f"L{r}"] = f"=$B$7+$C$7*LN(E{r})-$D$7*((C{r}-300)/1000)^$E$7/E{r}^$F$7+$G$7*D{r}/100"
    ms[f"M{r}"] = f"=ABS(J{r}-G{r})/G{r}*100"
    ms[f"N{r}"] = f"=ABS(K{r}-H{r})/H{r}*100"
    ms[f"O{r}"] = f"=ABS(L{r}-I{r})/I{r}*100"
    for j_ in range(1, 16):
        c = ms.cell(row=r, column=j_)
        style(c, f_bold if j_ == 1 else (f_in if j_ in (7, 8, 9) else f_norm), fill=fillk if j_ <= 5 or j_ in (7, 8, 9) else None,
              fmt={6: "0.00", 7: "0.0", 8: "0.00000", 9: "0.00", 10: "0.0", 11: "0.00000", 12: "0.00", 13: "0.0", 14: "0.0", 15: "0.00"}.get(j_))
ML = M0 + rowsN - 1
Y_ = {"h": ("G", "J", "M"), "f": ("H", "K", "N"), "eta": ("I", "L", "O")}
for key, (yc, pc, dc) in Y_.items():
    r = CO[key]
    mask = f"$B${M0}:$B${ML}" if key in ("h", "f") else f"1+0*$B${M0}:$B${ML}"
    y = f"${yc}${M0}:${yc}${ML}"
    p = f"${pc}${M0}:${pc}${ML}"
    d = f"${dc}${M0}:${dc}${ML}"
    ms[f"H{r}"] = f"=SUMPRODUCT({mask})" if key in ("h", "f") else f"=ROWS({y})"
    ms[f"I{r}"] = f"=1-SUMPRODUCT(({mask})*({y}-{p})^2)/SUMPRODUCT(({mask})*({y}-SUMPRODUCT(({mask})*{y})/SUM({mask}))^2)"
    ms[f"J{r}"] = f"=SUMPRODUCT(MAX(({mask})*{d}))"
    ms[f"K{r}"] = f"=SUMPRODUCT(({mask})*{d})/SUM({mask})" if key in ("h", "f") else f"=AVERAGE({d})"
    ms[f"L{r}"] = f"=1-SUMPRODUCT(({y}-{p})^2)/SUMPRODUCT(({y}-AVERAGE({y}))^2)"
    ms[f"M{r}"] = f"=MAX({d})"
    for j_ in range(8, 14):
        style(ms.cell(row=r, column=j_), f_bold, fmt="0.0000" if j_ in (9, 12) else "0.0" if j_ in (10, 11, 13) else "0")
ms["A8"] = ("h and f are fitted on the 36 points that are not flagged (the 18 extrapolated, repaired or diverged points of the thesis set are excluded, with their 400 and 600 K "
            "counterparts); eta_th is fitted on all 54. Refit when real runs replace the yellow rows.")
ms["A8"].font = Font(name=FN, italic=True)
ms.column_dimensions["A"].width = 24
for col in "BCDEFGHIJKLMNO":
    ms.column_dimensions[col].width = 14
ms.freeze_panes = "A12"

wb._sheets = [wb[n] for n in ["README", "Results", "Mirror-style", "Data", "Eta data", "Fits", "Actual400", "Data500", "Props", "Settings"]]
wb.save(out)
print("saved", out)
