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

## Second, separate integration task — y+ and u_tau formulas (stored later, same session)

The thesis mentions y+ by name twice (paragraph 540, section 3.5.1 Pre-processing;
and paragraph 542, section 3.5.2 Solver / enhanced wall treatment) and once more
in a figure caption (Figure 3-5, "Dimensionless wall distance (y+) distribution
on the hollow twisted square promoter surface" — paragraphs 182 and ~600).
**Confirmed by direct search: the thesis never writes out the y+ formula or
the friction-velocity (u_tau) formula anywhere, and never gives them equation
numbers.** This was verified by a full-text search for "y+", "friction
velocity", "u_tau" — only the name/target value appears, never the equations.

### The two formulas to add (standard CFD definitions, not derived, just stated)

y+ = (y * u_tau) / nu

where y = distance from wall to the center of the first near-wall cell,
nu = kinematic viscosity.

u_tau = sqrt(tau_w / rho)

where tau_w = wall shear stress, rho = fluid density. (Note: tau_w already
appears elsewhere in the thesis as the friction-factor equation's shear
stress term, paragraph 555, Eq. 3.15 currently — same symbol, same physical
quantity, so this is consistent with notation already used in the document,
not a new one.)

### Where exactly to insert (decided, not a menu of options)

Insert both equations in **Section 3.5.1 (Pre-processing)**, right after the
existing sentence in paragraph 540 that ends "...targeting y+ close to 1."
This is the first-mention location and the standard convention: define a core
quantity once, at its first use, not in a figure caption, and not again at its
second mention in 3.5.2 (that second mention just rides on this definition,
no repeat needed).

New paragraph text to insert (exact wording, subject to final phrasing check
against surrounding style):
"...targeting y+ close to 1, defined as:
y+ = (y u_tau) / nu                                                  (3.12)
where y is the distance from the wall to the center of the first near-wall
cell and nu is the kinematic viscosity. The friction velocity u_tau is given
by:
u_tau = sqrt(tau_w / rho)                                            (3.13)
where tau_w is the wall shear stress and rho is the fluid density. Mesh
quality was checked against standard constraint criteria before proceeding..."
(then paragraph 540 continues as before, unchanged after that point)

### Renumbering impact (verified, not guessed)

Inserting these 2 equations at position 3.12/3.13 pushes every equation from
the CURRENT 3.12 through 3.25 (14 equations total: Re, h, Nu, f, pressure
drop, Qu, eta_th, eta_th corrected-form, PEC x2, entropy generation x3, Be,
Ns, exergetic efficiency) up by two numbers, becoming 3.14 through 3.27.

**Cross-reference check already done:** searched the full document for any
running-text mention of "Equation 3.12" through "Equation 3.25" or "Eq.
(3.12)" etc. — ZERO matches found. Equations in this thesis are referenced
only by the number printed next to each boxed equation itself, never cited
by number in a sentence elsewhere. So the renumbering is fully self-contained
to the 14 equation boxes themselves plus the 2 new ones — nothing else in the
document needs to change. Re-verify this with a fresh search at execution
time in case the file has changed since this note was written, but treat this
as strong prior evidence the scope is clean.

### Execution method (must follow, already established and user-confirmed)

Use the tab-stop equation-numbering method (center tab + right tab, plain
paragraph, m:oMath not m:oMathPara) already confirmed working in real Word
and already applied to all 34 Chapter 3 equations — NOT the oMathPara matrix
method, which does not stretch correctly. Same method, same content width
(8640 twips / 5486400 EMU, center tab 4320, right tab 8640), already
established for this document.

### Standing rule for this task and the flux-equation task above

Diff the whole document before/after (the same full-document structural diff
technique used throughout this project) to prove ONLY the intended equations
were added/renumbered, nothing else touched. Confirm with the user before
executing. Do not ask the user for anything already answered in this note —
the formulas, the location, and the renumbering scope are all already
decided above.

## Also linked / do not forget this other pending item

A separate TODO already exists: `TODO_figure_generation_method.md` in this
same folder, covering the standard Fluent/CFD-Post circumferential-flux
extraction-and-plotting workflow the user wants discussed later. Both TODOs
are related (same Figure 3-2 / flux topic) and may get resolved together.
