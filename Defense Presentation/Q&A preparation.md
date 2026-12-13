# Q&A preparation

Thirty likely committee questions, each with a short answer from the thesis (PDF page) and the slide that supports it. Footer slide numbers; backup slides are 35-44.

---

**1. The abstract says the correlations depend on inlet temperature. Do they?**
No. Inlet temperature was fixed at 500 K in every run, so it does not appear in Eqs. 4.1-4.3; the correlations hold at Tin = 500 K only (p135). The abstract sentence on p18 should be corrected before submission. Slide 31.

**2. The scope says inlet-temperature effects and three concentrations for each hybrid were evaluated. Were they?**
No. All runs used Tin = 500 K. The three hybrids were screened at φ = 2 % (p122), and only Ag–MgO was swept over 0.5, 1 and 2 % (p126). The scope (p41) and gap table (p80) should be aligned with the results. Slides 7, 18.

**3. Several tables are titled "Representative". Are those the actual values?**
They are the values used in the simulations: boundary conditions (Table 3-3, p91), grid study (Table 3-4, p95) and properties (Table 3-5, p98). The word "Representative" can be removed from the titles. Slides 11, 12, 13.

**4. The f/f0 correlation has R² = 0.66. Is it usable?**
It reproduces the trend (friction rises with φ) with a mean deviation of 4.1 % and a maximum of 9.0 %, but the fit is limited by only three concentration levels (p136). It is a trend estimate, not a precise predictor. Slide 31.

**5. Exergetic efficiency with Ag–MgO is marginally below plain Syltherm 800. Why use the nanofluid?**
Matching the same Re with Ag–MgO needs about 8.4 % more mass flow, so for nearly the same captured heat the temperature rise is slightly smaller and the heat is of lower grade (p134). The nanofluid's advantage is a lower wall temperature, which cuts ambient heat loss and entropy generation; the Petela exergy balance does not include that loss term (p134). Slides 29, 30.

**6. Why does Ag–MgO perform best if the three hybrids have the same conductivity and viscosity?**
The Timofeeva model sets Ck, a and b by particle shape; all three are brick-shaped, so kₕₙf and μₕₙf are identical at φ = 2 % (p122). Ag–MgO differs in density (873 kg/m³) and specific heat (1713 J/kg·K), against 793-802 kg/m³ and 1851-1871 J/kg·K for the others (p123). Relative to the base fluid, the hybrid's higher effective conductivity lowers the wall temperature (p133). Slides 13, 25.

**7. How do you know the mesh is fine enough?**
Four meshes from 402,733 to 4,392,771 elements; between the last two the Nusselt number changed 0.56 % and the pressure drop 0.53 %, below the 1 % criterion (p95). Wall y+ on the promoter is 0.014-0.074 (p96). Slide 12. Note: the grid study ran at a bulk temperature of 300 K with a uniform 1000 W/m² flux (p95), not the production conditions; expect a follow-up on that.

**8. Why the realizable k–ε model?**
It is the model used in the validated reference methodology of Mohammed et al. [40] (p87), combined with enhanced wall treatment and y+ near 1 (p92). Slides 10, 42.

**9. Why steady state?**
The study compares geometries and fluids at fixed operating points; steady RANS isolates those effects. Transient operation is listed as future work (p139). Slides 10, 33.

**10. Why one factor at a time instead of a full factorial design?**
Each stage carries forward the level with the highest mean PEC (p105). This keeps the run count manageable but does not capture interactions between factors; multi-objective optimization is recommended as future work (p139). Slides 18, 33.

**11. Why 500 K?**
It is the fixed operating inlet temperature of the study (p42, p91), within the Syltherm 800 operating range used in PTSC receiver studies with hybrid nanofluids (p86). Slide 11.

**12. Are the nanofluid property models valid at 500 K?**
The base-fluid properties are temperature-dependent polynomials (p97). The Timofeeva correlations for kₕₙf and μₕₙf are applied as ratios to the base-fluid values and do not carry their own temperature dependence (p98); this is a modelling assumption worth stating openly. Slide 13.

**13. What about nanofluid stability, agglomeration and sedimentation?**
Neglected; the fluid is a stable single-phase homogeneous mixture (p86, p99). Stability is listed as future work (p139). Slide 33.

**14. Why single-phase and not two-phase modelling?**
The single-phase homogeneous model with no particle slip is the approach of the reference methodology (p86, p99). Two-phase effects are outside the scope. Slide 10.

**15. Is the promoter practical to manufacture, and at what cost?**
Not assessed. Manufacturability, material compatibility and cost are listed as future work (p139). Slide 33.

**16. What about pumping power?**
It enters thermal efficiency directly through Pp/ηel with ηel = 0.3 (p93), and through PEC. The Bejan number above 0.9999 shows frictional entropy is a very small share (p130). Slides 15, 28.

**17. How does this work differ from Mohammed 2022?**
Mohammed et al. used a wavy promoter with one hybrid, Fe₂O₃–GO, at 2 % (p40). This study uses a different geometry, a hollow twisted square promoter with two flow passages, varies three geometric parameters, screens three hybrids and sweeps the Ag–MgO concentration (p40-41). Slides 6, 7.

**18. Why was Fe₂O₃–GO, the best hybrid in Mohammed 2022, not best here?**
It remains competitive; within this three-hybrid set Ag–MgO has the higher density and different specific heat that the model rewards (p124). Slide 25.

**19. Why is the receiver modelled without the glass envelope?**
The study works at receiver-tube scale (p83). The ambient heat loss of the bare absorber is computed from the CFD wall temperature and subtracted (p93-94); without it, ηth would be a flat 80.5-81.1 % (p133). Slide 15.

**20. Why do your efficiencies sit within the literature range?**
With the loss term, ηth is about 53-70 %, inside the range of Song et al. (65.7-73.0 %) and close to Mohammed et al. (61-63 %) (p133). The correction is applied to all three cases, so the ranking is unchanged (p133). Slide 29.

**21. Were all Ag–MgO runs at 1 % completed?**
The thesis states that for the improved geometry with Ag–MgO at Re = 25,000 and 30,000 the run was not completed and the wall temperature from the concentration sweep was reused (p132). Be ready to explain exactly which quantities at those two points are simulated and which are reused. Slides 28, 29.

**22. The validation against Sheikholeslami shows 30 % deviation. Is that acceptable?**
That stage is a trend check: a 2 m wavy tube with CuO/oil at 25 °C, against a 4 m tube with Syltherm 800 at 500 K (p103). The model reproduces the correct direction of change with Re and geometry. Slides 17, 43.

**23. Why does the Nusselt-number ratio fall with Re?**
At higher Re the smooth-tube turbulence already mixes well, so the relative gain from the promoter's swirl shrinks; Nu/Nu0 drops from about 1.28 at Re = 5,000 to about 1.10 at 15,000 (p106). Slide 19.

**24. Why does the friction-factor ratio have a minimum near Re = 15,000?**
The thesis reports the trend for all three pitches (p106) without a separate mechanism; answer with the data and avoid speculating beyond it. Slide 19.

**25. Why does the wall-thickness ratio have so little effect?**
It changes only the hollow core, a secondary path carrying 4-7 % of the mass flow, not the main annulus (p117, p121). Slides 23, 24.

**26. Why is the Bejan number so close to one?**
Heat-transfer irreversibility from the large wall-to-fluid temperature difference dominates; frictional entropy is a tiny share at every Re (p130). Slide 28.

**27. What is PEC(h), and how does it relate to Eq. 3.21?**
Section 4.3 reports PEC(h) = (h/h0)/(f/f0)^(1/3), using the heat-transfer-coefficient ratio (p123, p127); Eq. 3.21 (p94) is written with Nusselt-number ratios. Be ready to state the baseline used for h0 and f0. Slide 14.

**28. How was the non-uniform flux applied?**
A piecewise Fourier-type expression from Mwesigye et al. [34] over three θ ranges, mirrored about the vertical plane, through a UDF; upper half uniform (p88-89). Slides 11, 37.

**29. Which geometric parameter matters most?**
The size ratio: mean PEC rises from 1.138 to 1.169 between 0.15 and 0.25 (p112), against a 0.02-0.25 % PEC spread for twist pitch (p106) and 1.143-1.161 for wall thickness (p117). Slides 21, 32.

**30. What is the main contribution?**
A validated thermal, hydraulic and second-law assessment of a central hollow twisted square promoter combined with hybrid nanofluids, with design correlations for the improved receiver at Tin = 500 K (p138, p135). Slide 32.
