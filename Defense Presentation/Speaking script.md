# Speaking script

Total talk time: about 30 minutes. Times are per slide; [pause] marks a short breath for the room.

---

**Slide 1 — Title (0:40)**
Good afternoon, and thank you for being here. [pause]
Look at the tube on the right. It is a solar receiver, simulated at a low flow rate. One side sits near 550 kelvin. The other side is close to 940. [pause]
That difference, nearly 400 degrees across one steel tube, is the problem this thesis works on. My name is Nuradin Abdukadir Ahmed, and today I will show how a hollow twisted square promoter and a hybrid nanofluid change that picture.

**Slide 2 — Outline (0:20)**
The talk has five parts: the background, the gap and objectives, the method, the results, and what they lead to.

*Divider — Background*

**Slide 3 — Parabolic Trough Solar Collectors (0:50)**
Parabolic troughs are the workhorse of concentrating solar heat. A curved mirror follows the sun on one axis and focuses the beam onto a line. Along that line runs the receiver tube, and inside it flows the heat transfer fluid. [pause]
Everything the mirror collects has to pass through the wall of that tube. If the fluid cannot carry it away, the collector loses it.

**Slide 4 — Non-Uniform Heat Flux on the Absorber Tube (1:00)**
Here is the catch. The mirror does not light the tube evenly. On the left, the local concentration ratio: low on top, very high on the lower half, facing the mirror. [pause]
On the right, what that does to the wall. Blue on top, red underneath. These hot spots raise the radiative loss and bend the tube through thermal stress.
The fix is clear in principle: move heat from the wall into the fluid faster. The question is how.

**Slide 5 — Passive Heat-Transfer Enhancement (0:50)**
One route is to put something inside the tube. Twisted tapes, perforated plates, ribs, wavy promoters. They create swirl and mix the hot fluid near the wall. [pause]
But every one of them makes the fluid work harder to get through. Some inserts multiply the friction factor by more than ten.
Here is the question I will keep returning to today: is the extra pumping worth it? The tool for that answer is the performance evaluation criterion, PEC. Above one, the heat-transfer gain wins.

**Slide 6 — Nanofluids and Combined Enhancement (0:50)**
The second route is to change the fluid. Nanoparticles raise conductivity, but they also raise viscosity. Mwesigye and co-workers saw thirty-two percent more heat transfer, and more than double the pressure drop. [pause]
Mohammed and co-workers in 2022 combined both routes: a wavy promoter with a hybrid nanofluid. Large gains, a PEC up to 2.46. That work is the foundation I build on.

*Divider — Research Gap and Objectives*

**Slide 7 — Research Gap (0:50)**
What was missing? Three things. A hollow twisted square promoter, with two flow paths, had not been studied. Hybrid nanofluids had not been screened against each other on one geometry. And the interaction between geometry and fluid was not mapped. [pause]
This study varies the promoter one factor at a time, screens three hybrids, sweeps the concentration of the best one, and judges every step on thermal, hydraulic and second-law grounds.

**Slide 8 — Research Objectives (0:40)**
These are the three objectives exactly as they stand in the thesis: build the model, vary the geometry and the fluid, and carry out the energy and exergy analysis.

*Divider — Methodology*

**Slide 9 — Physical Model (0:50)**
This is the device. A square tube, hollow, twisted along the axis, sitting in the centre of the absorber. [pause]
Fluid flows around it, in the annulus, and through it, in the hollow core. Three things change: how tightly it twists, how large it is, and how thick its wall is.

**Slide 10 — Governing Equations and Models (0:40)**
The flow is solved with the steady Reynolds-averaged equations for mass, momentum and energy, closed with the realizable k-epsilon model and enhanced wall treatment. Radiation uses the discrete ordinates model. The nanofluid is treated as one homogeneous phase.

**Slide 11 — Boundary Conditions and Solar Heat-Flux Profile (0:50)**
The fluid enters at 500 kelvin, across Reynolds numbers from 5,000 to 30,000. [pause]
The mirror is not in the model. Instead, its effect is written onto the wall: a ray-tracing-based profile from Mwesigye and co-workers on the lower half, a uniform flux on top, applied through a user-defined function.

**Slide 12 — Mesh and Grid Independence (0:40)**
Four meshes were tested. Going from the third to the fourth changes the Nusselt number by about half a percent. The 4.4-million-element mesh was adopted, and the wall y-plus on the promoter stays well below one.

**Slide 13 — Hybrid Nanofluid Property Models (0:40)**
Properties come from mixture rules for density and specific heat, and from the shape-based model of Timofeeva for conductivity and viscosity. [pause]
Keep one point in mind for later: that model depends on particle shape, not chemistry. All three hybrids are brick-shaped, so they share the same conductivity and viscosity at the same loading.

**Slide 14 — Performance Evaluation Parameters (0:40)**
These are the yardsticks. PEC balances heat transfer against friction. On the right, the second law: total entropy generation, the Bejan number that splits it between heat transfer and friction, and the ratio to the smooth tube.

**Slide 15 — Thermal and Exergetic Efficiency (0:40)**
Thermal efficiency subtracts the pumping power and an ambient heat loss. That loss matters: the model has no glass envelope, so the loss from the hot outer wall is computed from the simulated wall temperature and taken out.

**Slide 16 — Model Validation: Correlations and Experiment (0:50)**
Before trusting the promoter results, the smooth tube was checked. Against Gnielinski and Petukhov, Nusselt number within nine percent, friction within about five. [pause]
Against the Sandia LS-2 experiments of Dudley, the temperature gain and the thermal efficiency follow the measured trend.

**Slide 17 — Model Validation: Heat Loss and Wavy Receiver (0:40)**
Two more checks: the heat-loss trend against Mwesigye and co-workers, and the response of a wavy receiver against Sheikholeslami and co-workers. The deviations there are larger, because the geometry and fluid differ, but the trends agree.

**Slide 18 — Study Plan (0:30)**
Here is the path through the results. Three geometric steps, then the fluid type, then its concentration, then the second law, the efficiency and the correlations. Each step keeps the level with the highest mean PEC.

*Divider — Results and Discussion*

**Slide 19 — Effect of Twist Pitch on Thermal–Hydraulic Performance (1:00)**
First, the twist. The tightest pitch, 200 millimetres, raises friction the most and heat transfer the most, at every Reynolds number. [pause]
On PEC the three pitches sit very close, within a quarter of a percent. Still, 200 millimetres has the highest mean, and it is carried forward.

**Slide 20 — Flow Structure for Different Twist Pitches (1:00)**
Why does the tight twist do better? The bottom row answers it. These are the in-plane velocity vectors, the swirl alone. [pause]
At 200 millimetres the vortex pair is strongest and most organized. At 300 and 400 it weakens and spreads. In the top row, only the tight twist pushes extra turbulence out toward the tube wall.

**Slide 21 — Effect of Promoter Size Ratio (1:00)**
Size has the strongest effect of the three. A larger promoter narrows the annulus and speeds up the fluid next to the hot wall. Friction rises, heat transfer rises more. [pause]
The largest size, 0.25, gives the highest mean PEC, 1.169.

**Slide 22 — Flow Structure for Different Size Ratios (0:50)**
Look at the turbulence at 0.25. It splits into four lobes, one at each corner of the promoter. The peak value hardly changes between sizes. What changes is where the turbulence goes: spread evenly around the promoter.

**Slide 23 — Effect of Wall-Thickness Ratio (0:50)**
Wall thickness is the weakest factor. It only resizes the hollow core, a secondary path. That is why these curves stay together and cross. The middle value, 0.10, has the best mean PEC and completes the improved geometry.

**Slide 24 — Wall Shear Stress and Core Flow (0:40)**
The core carries the fastest fluid in the whole section. As the wall thickens, the core shrinks and its share of the flow drops from about six and a half percent to about four. Peak shear on the inner wall is lowest at 0.10.

**Slide 25 — Hybrid Nanofluid Screening at φ = 2 % (1:00)**
Now the fluid. Three hybrids, all at two percent, on the improved geometry. Ag-MgO gives the highest mean PEC, 1.262. [pause]
Remember the point from the property slide: the model gives all three the same conductivity and viscosity. The difference comes from density and specific heat, shown in the table.

**Slide 26 — Effect of Ag–MgO Volume Fraction (1:00)**
More particles is not always better. At low Reynolds number, two percent leads. At high Reynolds number the ranking turns over: the heavier loading adds viscosity faster than it adds heat transfer. [pause]
One percent gives the best balance across the whole range, a mean PEC of 1.33.

**Slide 27 — Flow Structure with Hybrid Nanofluids (0:30)**
The flow pattern itself barely changes between the hybrids: the same four corner lobes. Their differences show up in magnitude, in the heat-transfer coefficient, not in the structure.

**Slide 28 — Second-Law Analysis (1:10)**
Now back to the question from the start: is the extra pumping worth it? The second law gives a direct answer. [pause]
The improved geometry alone lowers entropy generation by 4.4 percent on average. Add Ag-MgO and the reduction grows to 15.4 percent, and to almost 35 percent at the highest flow rate. [pause]
And the Bejan number stays above 0.9999. Nearly all of the entropy comes from heat transfer, not friction. The friction we added is small next to the heat-transfer loss we removed.

**Slide 29 — Thermal Efficiency (1:00)**
Thermal efficiency rises with flow rate in every case, because the wall cools and loses less heat. The improved geometry with Ag-MgO is highest at every point, reaching 69.7 percent. [pause]
These values sit within the range reported by Song and co-workers and by Mohammed and co-workers once ambient losses are counted.

**Slide 30 — Exergetic Efficiency (0:40)**
Exergetic efficiency tells a different story. It falls with flow rate, because the fluid heats up less and the heat it carries is of lower grade. The three cases stay within a fraction of a percent of each other: the exergy balance does not see the reduced ambient loss.

**Slide 31 — Proposed Correlations (0:40)**
To save the next designer a full simulation, three correlations were fitted for the improved geometry: heat-transfer ratio, friction ratio, and thermal efficiency. They hold for the tested range at an inlet temperature of 500 kelvin. The efficiency fit is very tight; the two ratio fits are more modest, limited by three concentration levels.

*Divider — Conclusions and Recommendations*

**Slide 32 — Conclusions (1:10)**
Three findings, one for each objective. [pause]
Promoter size matters most, wall thickness least, and the improved geometry is 200 millimetres, 0.25 and 0.10.
Among the hybrids, Ag-MgO leads, and one percent is the best loading.
Together, the geometry and the nanofluid cut entropy generation and lift thermal efficiency above the smooth tube at every flow rate.

**Slide 33 — Recommendations for Future Work (0:40)**
The natural next step is an experiment with this promoter and this fluid. Beyond that: a wider design space, other hybrids and stability effects, transient operation, and a cost study.

**Slide 34 — Acknowledgments (0:40)**
I thank my advisor, Dr. Hussein Mohammed, my committee, KFUPM, and my family. [pause]
Think back to that tube from the first slide, red on one side and blue on the other. With the right promoter and the right fluid, heat leaves that wall faster, and less of it is lost. Thank you. I welcome your questions.
