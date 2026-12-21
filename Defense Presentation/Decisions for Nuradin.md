# Decisions for Nuradin

## Choices made with the defaults
- 34 main slides (footer "i / 34"), 5 unnumbered section dividers, 10 backup slides numbered 35-44. Script timing about 27 min of speech, about 30 min with transitions.
- Beamer look: white background, navy title bar #1F3864, thin navy footer, Times New Roman everywhere on slides, 16:9.
- Equations typeset with LaTeX (Times-matched math, newtx) and inserted as high-resolution transparent PNG.
- Result plots and contours are your original thesis exports, unchanged. Contour rows are composed from the original panels with their original colour bars; rows that share one bar say "shared scale"; wall shear stress says "individual scales".
- Plots were **not redrawn**. The Excel workbooks contain flagged, extrapolated and "different model" columns (see below), so redrawing from them could put values on a slide that differ from the thesis. Consequence: plot labels keep their original fonts, not Times New Roman.
- Title image: your own smooth-tube wall-temperature render (no plant photo available).
- Background slide uses the thesis schematic of Kim 2025 instead of a plant photo.
- Objectives slide quotes the three objectives verbatim (100 words, above the 60-word guide), as you asked. The gap table and the study plan show what was actually simulated.
- Citations shortened as: Mwesigye 2013 [73], Mwesigye 2014 [34], Mwesigye 2016b [42] (Mwesigye 2016a would be [35], not cited on slides), Mohammed 2022 [40], Song 2014 [36], Sheikholeslami 2022 [74], Dudley 1994 [71], Timofeeva 2009 [70], Nazir 2021 [18], Kim 2025 [3], IRENA 2015 [9].
- Mohammed 2022 = Mohammed, H. A., Vuthaluru, H. B., & Liu, S., presented as the baseline this work builds on.
- The Ag-MgO mechanism is stated one way throughout: among the three hybrids, density and specific heat (shape-based model gives equal k and μ); against the base fluid, higher effective conductivity lowers the wall temperature.
- PDF exported with LibreOffice; producer and creator fields cleared, author set.

## [TO CONFIRM]
1. **KFUPM logo**: not in your files. Send the logo image and it will go top right on every slide.
2. **PTSC plant photo**: none in your files. If you want one on the background slide, send a photo with its source and licence.
3. **Fluent animations**: no video file exists in the thesis files. Send an MP4 if you want one on the twist-pitch mechanism slide.
4. **Tube length**: 4000 mm / "4 m" in the text (p83, p103) but 2000 mm in Table 3-1 (p85). Left off the slides.
5. **Promoter size in Table 3-1**: outer side 25 mm, wall 2 mm, hollow 21 mm (p85). With dti = 66 mm, 25 mm gives dpo/dti = 0.38, outside the 0.15-0.25 range studied. Only the ratios are on the slides.
6. **Exergetic efficiency in Chapter 5**: 86.86 / 86.79 / 86.75 % (p138) against about 35-37 % in Section 4.3.4 and Fig. 4-19 (p134). Slides use p134.
7. **Grid study text**: ΔP difference "0.00 %" in the text (p95) but 0.53 % in Table 3-4. Slides use the table.
8. **Duplicated temperature contours**: the static-temperature panels for the three hybrids (Fig. 4-14c) and the three Ag-MgO loadings (Fig. 4-16c) are all the same image file, identical to the tp/dpo = 0.10 Syltherm panel of Fig. 4-10c. Not used on slides; replace in the thesis with the real exports or remove.
9. **LCR description**: p89 says LCR is about 41 on the upper half with peaks of 54-58 on the lower half. Fig. 3-2 shows near-zero on the upper part, peaks near 75 around 90° and 270°, and about 41 at 180°. The slide shows the figure only.
10. **PEC(h) baseline**: Section 4.3 uses PEC(h) with h/h0 and f/f0 relative to "the baseline fluid"; Eq. 3.21 (p94) is written with Nusselt-number ratios. The slide labels h0, f0 as "baseline case". Confirm which case h0 and f0 come from.
11. **Abstract wording on Ag-MgO**: the abstract (p18) says "higher density and specific heat", but Ag-MgO's specific heat (1713 J/kg·K) is lower than the other two (1851-1871). Slides say "density and specific heat".
12. **Ag-MgO 1 % at Re = 25,000 and 30,000**: the thesis says the run was not completed and the wall temperature was reused (p132). Your efficiency workbook also marks mass flow and inlet pressure at these points as linearly extrapolated and the useful heat as an assumed constant. These points feed the 69.7 % efficiency, the 34.7 % entropy reduction and Ns = 0.653 on slides 28, 29 and 32. Decide whether to run them before the defense.
13. **Concentration workbook**: one version marks the 2 % column as "Maxwell/Brinkman, different model, pending re-run". Confirm that the 2 % results in Fig. 4-15 use the shape-based model.  [RESOLVED Dec 2026: user confirms the 2 % runs were re-run under the Timofeeva model; Maxwell/Brinkman notes removed from all workbooks.]
