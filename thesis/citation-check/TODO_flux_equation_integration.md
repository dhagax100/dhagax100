# TODO — discuss/integrate later, do not forget

User flagged this as a task to do later: integrate the advisor's heat-flux
equation into the thesis (Chapter 3, near paragraph ~527, Eq. 3.11 / Figure 3-2
area). Do NOT ask the user again for the advisor's paper — it is already
uploaded and the relevant content is extracted below. Use this file as the
source when the integration work actually happens.

## Source paper (the "mirror" / advisor's paper)
Mohammed, H. A., Vuthaluru, H. B., & Liu, S. (2022). Thermohydraulic and
thermodynamics performance of hybrid nanofluids based parabolic trough solar
collector equipped with wavy promoters. Renewable Energy, 182, 401-426.
https://doi.org/10.1016/j.renene.2021.09.096
(This is reference [40] in the thesis already.)
Uploaded file (session-local, may not persist across sessions — re-extract
from a fresh upload if this path is gone):
/root/.claude/uploads/1721b0cc-67bb-5910-9b81-140c886e3b96/66964cc6-Thermohydraulic_and_thermodynamics_performance_of_hybrid.pdf

## What the paper says (Section 2.3, Boundary conditions, Table 3, p.408)

Upper half of absorber inner surface: uniform heat flux.
Lower half: nonuniform heat flux, from an MCRT (Monte Carlo Ray Tracing)
expression originally taken from the paper's own reference [14] (the paper
did not derive this itself — it reused [14]'s fitted expression).

Mathematical expression ("Table 3. Mathematical expression of the heat flux
profile [14]"):

    q = a0 + a1*cos(omega*theta) + b1*sin(omega*theta)
          + a2*cos(2*omega*theta) + b2*sin(2*omega*theta)

Piecewise in theta (degrees), three ranges, each with its own coefficients:

| theta range        | omega   | a0      | a1       | b1        | a2        | b2        |
|---------------------|---------|---------|----------|-----------|-----------|-----------|
| 0 <= theta <= 41.6   | 0       | 680     | 0        | 0         | 0         | 0         |
| 41.6 <= theta <= 88.6| 5.88e-2 | 3.512e4 | 2.547e4  | -2.425e4  | -1.464e3  | -6.71e3   |
| 88.6 <= theta <= 180 | 3.12e-2 | 5.616e4 | -1.129e4 | 1.051e4   | -4.039e3  | -1.582e3  |

DNI (direct normal irradiance) assumed 1000 W/m^2 in both the paper and this
thesis (thesis Eq. 3.11 already matches this).

## What the thesis currently has (confirmed, do not misstate)

Thesis paragraph 527 (Chapter 3, Section 3.4, optical/thermal BC) already says
in words: upper half = uniform heat flux, lower half = non-uniform heat flux
"obtained from a Monte Carlo ray-tracing based expression," explicitly
following Mohammed et al. [40]. Eq. 3.11 (DNI = 1000 W/m^2) is present.
Figure 3-2 shows "Applied local concentration ratio (LCR) with circumferential
angle."

**What is missing / the actual gap the advisor is pointing at:** the thesis
never shows the closed-form q(theta) equation itself or the coefficient table
above — it only describes the method in prose. That is the integration task.

## Planned integration (not yet done — confirm with user before executing)

1. Insert the Table 3 piecewise equation and its coefficient table into Chapter
   3 right after paragraph 527 (or wherever the equation numbering flows
   naturally, renumbering subsequent equations as needed — must follow the
   equation-numbering box-format fix method already established for this
   thesis, i.e. tab-stop method, NOT oMathPara).
2. Cite it explicitly as sourced via Mohammed et al. [40] (and ultimately
   their reference [14]) — do not present it as derived independently. Thesis
   already says "following the validated approach used in Mohammed et al.
   [40]," so showing his actual equation is consistent and legitimate, not a
   fabrication.
3. Connect it explicitly to Figure 3-2: state that the LCR curve in Figure 3-2
   is this equation plotted (normalized/converted to LCR form as needed —
   check how LCR relates to q in the thesis's own definition, since LCR ratio
   vs raw q in W/m^2 may need a conversion step; verify before writing).
4. Apply the "never touch anything else in the file" standard: diff the whole
   document before/after, only this one addition goes in.
5. Push to git after user confirms the fix is correct, per established
   workflow.

## Also linked / do not forget this other pending item

A separate TODO already exists: `TODO_figure_generation_method.md` in this
same folder, covering the standard Fluent/CFD-Post circumferential-flux
extraction-and-plotting workflow the user wants discussed later. Both TODOs
are related (same Figure 3-2 / flux topic) and may get resolved together.
