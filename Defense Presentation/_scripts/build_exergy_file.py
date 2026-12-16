"""Exergy vs (Tin - Tamb)/Ib workbook: three cases x Tin = 400, 500, 600 K.

ACTUAL rows hold Fluent values; PREDICTED rows are formulas built from the
thesis equations. To replace a prediction: type the real m_dot and T_out in
the blue cells of that row and change the status to ACTUAL.
"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.drawing.image import Image as XLImage

out = sys.argv[1]
fig = sys.argv[2] if len(sys.argv) > 2 else None
wb = Workbook()
NAVY = "1F3864"
hdr_font = Font(bold=True, color="FFFFFF", name="Times New Roman", size=11)
hdr_fill = PatternFill("solid", fgColor=NAVY)
f_norm = Font(name="Times New Roman", size=11)
f_bold = Font(name="Times New Roman", size=11, bold=True)
f_input = Font(name="Times New Roman", size=11, color="0000FF")
fill_actual = PatternFill("solid", fgColor="E2F0D9")
fill_pred = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="999999")
box = Border(left=thin, right=thin, top=thin, bottom=thin)


def head(ws, row, labels, col=1):
    for j, t in enumerate(labels):
        c = ws.cell(row=row, column=col + j, value=t)
        c.font, c.fill, c.border = hdr_font, hdr_fill, box
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


# ------------------------------------------------------------------ README
ws = wb.active
ws.title = "README"
lines = [
    ("Exergetic efficiency against (T_in - T_amb)/I_b: three cases at 400, 500 and 600 K", True),
    ("Re = 5,000 for every point. Cases: smooth tube + Syltherm 800; improved geometry + Syltherm 800; improved geometry + Ag-MgO at 1 % (50:50).", False),
    ("", False),
    ("COLOUR CODE", True),
    ("Green row = ACTUAL (Fluent output or the existing thesis run). Yellow row = PREDICTED (formula, to be replaced by the real run).", False),
    ("Blue font = typed input. Black font = formula.", False),
    ("The figure PNG shows all points as solid markers (advisor request); the status of every point is recorded only in this workbook.", False),
    ("", False),
    ("HOW TO REPLACE A PREDICTION", True),
    ("1. On sheet Exergy, type the real mdot_in and t_out into the blue cells of that row.  2. Change the status to ACTUAL.  3. Everything else, the figure data and the chart, recalculates.", False),
    ("If the real heat_transfer_rate differs from 15,656.891 W, type it in the Q_u cell of that row as well.", False),
    ("", False),
    ("EQUATIONS (thesis Section 3.5)", True),
    ("eta_ex = m*Cp*[(T_out - T_in) - T_amb*ln(T_out/T_in)] / (A_a*I_b*[1 + (1/3)(T_amb/T_s)^4 - (4/3)(T_amb/T_s)]),  with m*Cp = Q_u/(T_out - T_in).", False),
    ("Prediction: m = Re*pi*D*mu(T_in)/4 * (flow-area factor);  T_out = T_in + Q_u/(m*Cp(T_in)).  Syltherm 800 polynomials for rho, Cp, k, mu; Ag-MgO from the mixture rules and the Timofeeva brick-shape model (Ck = 3.37, a = 1.9, b = 471.4).", False),
    ("Q_u is the same for every run (15,656.891 W) because the absorber flux is imposed. The smooth tube uses 15,537.7 W, the value implied by the thesis smooth-tube run at 500 K, so it stays consistent with the thesis figure.", False),
    ("", False),
    ("ACCURACY CHECK", True),
    ("Sheet Model check reruns the prediction at the actual points: it reproduces the thesis eta_ex at 500 K to within 0.04 percentage points and the 400 K Ag-MgO run to 0.01.", False),
    ("", False),
    ("WARNINGS", True),
    ("1. At Re = 5,000 and T_in = 600 K the outlet temperature is about 690 K, above the 673 K upper limit of Syltherm 800 and of its property polynomials. A higher Re at 600 K would keep T_out inside the limit.", False),
    ("2. The 500 K runs used constant properties (rho = 747.2 and 810.13 kg/m3; Cp = 1962 and 1828.07 J/kgK); the 400 K Ag-MgO run used temperature-dependent properties. Rerunning 500 K with the polynomials makes the three temperatures consistent.", False),
    ("3. Unlike the reference figure, eta_ex does not flatten at high T_in here: the ambient loss is not in the exergy balance and Q_u is fixed, so the curve keeps rising with the outlet temperature.", False),
    ("4. The smooth-tube 500 K point is the existing thesis run (not a prediction). Its energy balance gives 15,538 W instead of 15,657 W.", False),
]
for i, (t, b) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=t)
    c.font = Font(name="Times New Roman", size=12 if b else 11, bold=b, color=NAVY if b else "000000")
    c.alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 150

# --------------------------------------------------------------- Constants
cs = wb.create_sheet("Constants")
head(cs, 1, ["Constant", "Value", "Unit", "Source"])
consts = [
    ("T_amb", 300, "K", "Thesis boundary conditions"),
    ("I_b (DNI)", 1000, "W/m2", "Thesis boundary conditions"),
    ("A_a (aperture area)", 19.31, "m2", "Grand_Efficiency_File: LS-2 scaled to the 2.0 m tube"),
    ("T_s (apparent sun temperature)", 5777, "K", "Reproduces thesis eta_ex (36.44 / 36.79 / 36.77 %) within 0.02 points"),
    ("F = Petela factor", "=1+(B2/B5)^4/3-4*(B2/B5)/3", "-", "Denominator term of the exergy equation"),
    ("Re", 5000, "-", "Study condition"),
    ("D (tube inner diameter)", 0.066, "m", "Thesis Table 3-1"),
    ("d_po/d_ti", 0.25, "-", "Improved geometry"),
    ("t_p/d_po", 0.10, "-", "Improved geometry"),
    ("Flow-area factor (enhanced)", "=1-(B9*B8)^2*(1-(1-2*B10)^2)/(PI()/4*B8^2)", "-", "Tube area minus the solid promoter wall; matches the 400 K Ag-MgO mass flow within 0.15 %"),
    ("Q_u imposed (flux boundary condition)", 15656.891, "W", "Fluent heat_transfer_rate-op, identical in every run"),
    ("Q_u smooth tube", "=0.20882601*1962*(537.92344-500)", "W", "Thesis smooth-tube run at 500 K (15,538 W)"),
    ("phi (total)", 0.01, "-", "Ag-MgO at 1 %"),
    ("Mix ratio Ag : MgO", 0.5, "-", "50:50"),
    ("rho Ag", 10500, "kg/m3", "Thesis Table 3-5"),
    ("Cp Ag", 235, "J/kgK", "Thesis Table 3-5"),
    ("rho MgO", 3580, "kg/m3", "Thesis Table 3-5"),
    ("Cp MgO", 955, "J/kgK", "Thesis Table 3-5"),
    ("C_k (brick)", 3.37, "-", "Timofeeva 2009"),
    ("a (brick)", 1.9, "-", "Timofeeva 2009"),
    ("b (brick)", 471.4, "-", "Timofeeva 2009"),
]
for i, (n, v, u, s) in enumerate(consts, 2):
    cs.cell(row=i, column=1, value=n).font = f_norm
    c = cs.cell(row=i, column=2, value=v)
    c.font = f_input if not (isinstance(v, str) and v.startswith("=")) else f_norm
    cs.cell(row=i, column=3, value=u).font = f_norm
    cs.cell(row=i, column=4, value=s).font = f_norm
    for j in range(1, 5):
        cs.cell(row=i, column=j).border = box
for col, w in zip("ABCD", (38, 20, 10, 90)):
    cs.column_dimensions[col].width = w
# cell map: B2 Tamb, B3 Ib, B4 Aa, B5 Ts, B6 F, B7 Re, B8 D, B9 dpo/dti, B10 tp/dpo, B11 area factor,
# B12 Qu fixed, B13 Qu smooth, B14 phi, B15 mix, B16 rhoAg, B17 CpAg, B18 rhoMgO, B19 CpMgO, B20 Ck, B21 a, B22 b
cs["B6"] = "=1+(B2/B5)^4/3-4*(B2/B5)/3"
cs["B11"] = "=1-(B9*B8)^2*(1-(1-2*B10)^2)/(PI()/4*B8^2)"

# -------------------------------------------------------------- Properties
pr = wb.create_sheet("Properties")
head(pr, 1, ["T (K)", "rho_bf", "Cp_bf", "k_bf", "mu_bf", "rho_hnf", "Cp_hnf", "k_hnf", "mu_hnf"])
for i, T in enumerate((400, 500, 600), 2):
    pr.cell(row=i, column=1, value=T).font = f_input
    A = f"A{i}"
    pr[f"B{i}"] = f"=1105.702-0.4153495*{A}"
    pr[f"C{i}"] = f"=1107.798+1.7088*{A}"
    pr[f"D{i}"] = f"=0.190021-0.0001875266*{A}-5.753496E-10*{A}^2"
    pr[f"E{i}"] = f"=0.08486612-0.0005541277*{A}+1.388458E-06*{A}^2-1.566584E-09*{A}^3+6.672331E-13*{A}^4"
    pr[f"F{i}"] = f"=(1-Constants!$B$14)*B{i}+Constants!$B$14*Constants!$B$15*Constants!$B$16+Constants!$B$14*(1-Constants!$B$15)*Constants!$B$18"
    pr[f"G{i}"] = (f"=((1-Constants!$B$14)*B{i}*C{i}+Constants!$B$14*Constants!$B$15*Constants!$B$16*Constants!$B$17"
                   f"+Constants!$B$14*(1-Constants!$B$15)*Constants!$B$18*Constants!$B$19)/F{i}")
    pr[f"H{i}"] = f"=D{i}*(1+Constants!$B$20*Constants!$B$14)"
    pr[f"I{i}"] = f"=E{i}*(1+Constants!$B$21*Constants!$B$14+Constants!$B$22*Constants!$B$14^2)"
    for j in range(1, 10):
        c = pr.cell(row=i, column=j)
        c.border = box
        if j > 1:
            c.font = f_norm
            c.number_format = "0.0000E+00" if j in (5, 9) else "0.0000" if j in (4, 8) else "0.0"
pr["A6"] = "Syltherm 800 polynomials valid 233-673 K. Ag-MgO: mixture rules for rho and Cp; Timofeeva brick-shape model for k and mu."
pr["A6"].font = Font(name="Times New Roman", italic=True)
for col in "ABCDEFGHI":
    pr.column_dimensions[col].width = 14

# ------------------------------------------------------------------ Exergy
ex = wb.create_sheet("Exergy")
head(ex, 1, ["Case", "T_in (K)", "(T_in-T_amb)/I_b", "Status", "Re", "Flow-area factor", "Q_u (W)",
             "mdot (kg/s)", "T_out (K)", "dT (K)", "mdot*Cp = Q_u/dT (W/K)", "Cp_eff (J/kgK)",
             "Exergy numerator (W)", "Denominator A_a*I_b*F (W)", "eta_ex (%)"])
ex.row_dimensions[1].height = 45
cases = [("Smooth + Syltherm-800", "smooth"), ("Improved + Syltherm-800", "enh"), ("Improved + Ag-MgO @1%", "hnf")]
actual = {("smooth", 500): (0.20882601, 537.92344), ("enh", 500): (0.20283554, 539.17394),
          ("hnf", 400): (0.58641503, 415.73195), ("hnf", 500): (0.21991858, 538.78568)}
prow = {400: 2, 500: 3, 600: 4}
r = 2
rowmap = {}
for label, key in cases:
    for T in (400, 500, 600):
        rowmap[(key, T)] = r
        ex.cell(row=r, column=1, value=label)
        ex.cell(row=r, column=2, value=T).font = f_input
        ex[f"C{r}"] = f"=(B{r}-Constants!$B$2)/Constants!$B$3"
        is_act = (key, T) in actual
        ex.cell(row=r, column=4, value="ACTUAL" if is_act else "PREDICTED").font = f_bold
        ex[f"E{r}"] = "=Constants!$B$7"
        ex[f"F{r}"] = 1 if key == "smooth" else "=Constants!$B$11"
        ex[f"G{r}"] = "=Constants!$B$13" if key == "smooth" else "=Constants!$B$12"
        p = prow[T]
        mu = f"Properties!$I${p}" if key == "hnf" else f"Properties!$E${p}"
        cp = f"Properties!$G${p}" if key == "hnf" else f"Properties!$C${p}"
        if is_act:
            m, to = actual[(key, T)]
            ex.cell(row=r, column=8, value=m).font = f_input
            ex.cell(row=r, column=9, value=to).font = f_input
        else:
            ex[f"H{r}"] = f"=E{r}*PI()*Constants!$B$8*{mu}/4*F{r}"
            ex[f"I{r}"] = f"=B{r}+G{r}/(H{r}*{cp})"
        ex[f"J{r}"] = f"=I{r}-B{r}"
        ex[f"K{r}"] = f"=G{r}/J{r}"
        ex[f"L{r}"] = f"=K{r}/H{r}"
        ex[f"M{r}"] = f"=G{r}-Constants!$B$2*K{r}*LN(I{r}/B{r})"
        ex[f"N{r}"] = "=Constants!$B$4*Constants!$B$3*Constants!$B$6"
        ex[f"O{r}"] = f"=M{r}/N{r}*100"
        fill = fill_actual if is_act else fill_pred
        for j in range(1, 16):
            c = ex.cell(row=r, column=j)
            c.border = box
            c.fill = fill
            if c.font != f_input and not (j in (2, 8, 9) and (j == 2 or is_act)):
                c.font = f_bold if j in (4, 15) else f_norm
            c.alignment = Alignment(horizontal="center")
            c.number_format = {3: "0.00", 7: "#,##0.000", 8: "0.00000", 9: "0.000", 10: "0.000", 11: "0.00",
                               12: "0.0", 13: "#,##0.0", 14: "#,##0.0", 15: "0.00"}.get(j, "General")
        r += 1
ex["A12"] = "ACTUAL rows: mdot and T_out are typed Fluent values (blue). PREDICTED rows: both are formulas. To replace a prediction, type the real values in the blue cells and set the status to ACTUAL."
ex["A12"].font = Font(name="Times New Roman", italic=True)
for col, w in zip("ABCDEFGHIJKLMNO", (26, 9, 12, 12, 8, 10, 12, 12, 11, 10, 14, 12, 14, 14, 11)):
    ex.column_dimensions[col].width = w
ex.freeze_panes = "B2"

# ------------------------------------------------------------- Model check
mc = wb.create_sheet("Model check")
head(mc, 1, ["Actual run", "T_in (K)", "dT actual (K)", "dT model (K)", "dT difference (%)",
             "eta_ex actual (%)", "eta_ex model (%)", "Difference (points)", "Note"])
mc.row_dimensions[1].height = 32
checks = [("Improved + Ag-MgO @1%", "hnf", 400, "Same polynomial properties as the run"),
          ("Smooth + Syltherm-800", "smooth", 500, "Run used constant properties"),
          ("Improved + Syltherm-800", "enh", 500, "Run used constant properties"),
          ("Improved + Ag-MgO @1%", "hnf", 500, "Run used constant properties")]
for i, (lab, key, T, note) in enumerate(checks, 2):
    a = rowmap[(key, T)]
    p = prow[T]
    mu = f"Properties!$I${p}" if key == "hnf" else f"Properties!$E${p}"
    cp = f"Properties!$G${p}" if key == "hnf" else f"Properties!$C${p}"
    mc.cell(row=i, column=1, value=lab)
    mc.cell(row=i, column=2, value=T)
    mc[f"C{i}"] = f"=Exergy!J{a}"
    mc[f"D{i}"] = f"=Exergy!G{a}/(Exergy!E{a}*PI()*Constants!$B$8*{mu}/4*Exergy!F{a}*{cp})"
    mc[f"E{i}"] = f"=(D{i}-C{i})/C{i}*100"
    mc[f"F{i}"] = f"=Exergy!O{a}"
    mc[f"G{i}"] = (f"=(Exergy!G{a}-Constants!$B$2*Exergy!G{a}/D{i}*LN((B{i}+D{i})/B{i}))/Exergy!N{a}*100")
    mc[f"H{i}"] = f"=G{i}-F{i}"
    mc.cell(row=i, column=9, value=note)
    for j in range(1, 10):
        c = mc.cell(row=i, column=j)
        c.border, c.font = box, f_norm
        c.number_format = "0.00" if j in (3, 4, 5, 6, 7) else "0.000" if j == 8 else "General"
for col, w in zip("ABCDEFGHI", (26, 9, 13, 13, 14, 14, 14, 14, 36)):
    mc.column_dimensions[col].width = w

# ------------------------------------------------------------- Figure data
fd = wb.create_sheet("Figure data")
head(fd, 1, ["(T_in - T_amb)/I_b", "Smooth + Syltherm-800", "Improved + Syltherm-800", "Improved + Ag-MgO @1%",
             "Status smooth", "Status improved", "Status Ag-MgO"])
fd.row_dimensions[1].height = 32
for i, T in enumerate((400, 500, 600), 2):
    fd[f"A{i}"] = f"=Exergy!C{rowmap[('smooth', T)]}"
    for col, key, scol in (("B", "smooth", "E"), ("C", "enh", "F"), ("D", "hnf", "G")):
        fd[f"{col}{i}"] = f"=Exergy!O{rowmap[(key, T)]}"
        fd[f"{scol}{i}"] = f"=Exergy!D{rowmap[(key, T)]}"
    for j in range(1, 8):
        c = fd.cell(row=i, column=j)
        c.border, c.font = box, f_norm
        c.number_format = "0.00"
for col, w in zip("ABCDEFG", (18, 22, 24, 24, 14, 14, 14)):
    fd.column_dimensions[col].width = w
ch = ScatterChart()
ch.title = "Exergetic efficiency vs (T_in - T_amb)/I_b  (Re = 5,000)"
ch.style = 2
ch.x_axis.title = "(T_in - T_amb)/I_b"
ch.y_axis.title = "eta_ex (%)"
ch.x_axis.delete = False
ch.y_axis.delete = False
ch.y_axis.scaling.min = 15
ch.y_axis.scaling.max = 55
ch.x_axis.scaling.min = 0.05
ch.x_axis.scaling.max = 0.35
colors = ["C20E0E", "006CBE", "06B254"]
xs = Reference(fd, min_col=1, min_row=2, max_row=4)
for k in range(3):
    ys = Reference(fd, min_col=2 + k, min_row=1, max_row=4)
    s = Series(ys, xs, title_from_data=True)
    s.marker.symbol = "circle"
    s.marker.size = 9
    s.marker.graphicalProperties.solidFill = colors[k]
    s.marker.graphicalProperties.line.solidFill = colors[k]
    s.graphicalProperties.line.solidFill = colors[k]
    s.graphicalProperties.line.width = 28000
    ch.series.append(s)
ch.height, ch.width = 9.5, 16
fd.add_chart(ch, "A8")
fd["A7"] = "Live chart (Excel default style; updates with the cells above). The exact report figure is on sheet Figure."
fd["A7"].font = Font(name="Times New Roman", italic=True)

fg = wb.create_sheet("Figure")
fg["A1"] = "Exergetic efficiency against (T_in - T_amb)/I_b: smooth tube, improved geometry, improved geometry + Ag-MgO at 1 % (50:50), Re = 5,000"
fg["A1"].font = Font(name="Times New Roman", size=12, bold=True, color=NAVY)
if fig:
    img = XLImage(fig)
    img.width, img.height = 780, 624
    fg.add_image(img, "A3")
fg["A44"] = "Values behind the figure are on sheets Exergy and Figure data. The figure is a static image: after replacing predicted points, regenerate it from the updated values."
fg["A44"].font = Font(name="Times New Roman", italic=True)

fo = wb.create_sheet("Fluent outputs")
head(fo, 1, ["Case", "T_in (K)", "Status", "heat_transfer_rate (W)", "mdot_in (kg/s)", "mdot_out (kg/s)", "p_in (Pa)",
             "p_out (Pa)", "t_in (K)", "t_out (K)", "t_wall, outer (K)", "tau_wall (Pa)", "wall_heat_flux (W/m2)", "y+ avg", "y+ max", "Source"])
fo.row_dimensions[1].height = 32
fluent = [
    ("Improved + Ag-MgO @1%", 400, "ACTUAL", 15656.891, 0.58641503, -0.58641503, 55.139539, 0, 400, 415.73195, 586.11595, 0.22964845, 37764.877, 0.022478172, 0.081215218, "Fluent report, this study"),
    ("Improved + Syltherm-800", 500, "ACTUAL", 15656.891, 0.20283554, -0.20283554, 9.0024472, 0, 500, 539.17394, 772.29632, 0.037444163, 37764.876, 0.021782016, 0.078897655, "Fluent report, this study"),
    ("Improved + Ag-MgO @1%", 500, "ACTUAL", 15656.891, 0.21991858, -0.21991858, 9.5845491, 0, 500, 538.78568, 764.08624, 0.039916399, 37764.874, 0.022453052, 0.081131823, "Fluent report, this study"),
    ("Smooth + Syltherm-800", 500, "ACTUAL", None, 0.20882601, None, 4.3182269, 0, 500, 537.92344, None, None, None, None, None, "Grand_Efficiency_File, Case 1 (only mdot, T_out, p_in available)"),
]
for i, row in enumerate(fluent, 2):
    for j, v in enumerate(row, 1):
        c = fo.cell(row=i, column=j, value=v if v is not None else "n/a")
        c.border, c.font = box, (f_input if 4 <= j <= 15 and v is not None else f_norm)
        c.fill = fill_actual
        c.alignment = Alignment(horizontal="center")
fo["A7"] = "p_out is 0 Pa gauge in every run (the exported p_out field is a duplicate temperature and is not used). t_wall is the area-averaged outer tube wall."
fo["A8"] = "Predicted cases have no Fluent output yet; they appear only on sheet Exergy."
for a in ("A7", "A8"):
    fo[a].font = Font(name="Times New Roman", italic=True)
for col, w in zip("ABCDEFGHIJKLMNOP", (26, 9, 10, 14, 13, 13, 11, 9, 9, 11, 12, 12, 14, 10, 10, 52)):
    fo.column_dimensions[col].width = w

order = ["README", "Figure", "Exergy", "Fluent outputs", "Constants", "Properties", "Model check", "Figure data"]
wb._sheets = [wb[n] for n in order]

wb.save(out)
print("saved", out)
