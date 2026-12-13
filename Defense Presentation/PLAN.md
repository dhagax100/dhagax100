# Defense deck plan

Source of numbers: final thesis PDF `Nuradins_thesis_draft.pdf` (156 pages). Page numbers below are **PDF page numbers** (printed page + 21 in the main body).
Figures: original panels from `thesis_draft_v6.docx` (word/media), checked against the PDF figures.
Talk: 30 min talk + 30 min questions, Thursday 17 December 2026, 1:00 PM.
Main slides: 33 numbered (section dividers unnumbered, not counted). Backup: B1-B10, numbered 34-43.

| # | Title | One message | Figure(s) | Numbers (PDF page) |
|---|---|---|---|---|
| 1 | Title | Thesis, author, advisor, committee, date | Smooth-tube wall-temperature render (image6) | - |
| 2 | Outline | Five parts of the talk | - | - |
| - | *Divider: Background* | | | |
| 3 | Parabolic Trough Solar Collectors | PTSC = mature line-focus collector; the receiver converts flux to heat | Fig. 1-3 schematic (Kim 2025) | CO2 390 to 410.19 ppm (p22) |
| 4 | Non-Uniform Heat Flux on the Receiver Tube | Flux is concentrated on the lower half; wall hot spots follow | LCR profile (image5), wall temperature (image6) | LCR ~41 upper, 54-58 peaks (p89); 546-939 K (fig. p90) |
| 5 | Passive Heat-Transfer Enhancement | Inserts raise Nu but also f; PEC judges both | PEC equation | f/fs > 10 for some inserts (p37 text, Nazir 2021) |
| 6 | Nanofluids and Combined Enhancement | Nanofluids raise h but also ΔP; combined approach of Mohammed 2022 is the benchmark | - | Mwesigye 2016b: h +32 %, ηth +12.5 %, ΔP > 100 % (p38); Mohammed 2022: Nu +150.4 %, ηth +18.51 %, ηex +16.21 %, Sgen -48.27 %, f +22.2-39.1 %, PEC 1.24-2.46 (p39) |
| - | *Divider: Research Gap and Objectives* | | | |
| 7 | Research Gap | done -> missing -> this work | gap table | (p79-81) |
| 8 | Research Objectives | three objectives as in thesis | - | (p42) |
| - | *Divider: Methodology* | | | |
| 9 | Physical Model | HTSP inside the absorber, dual passage | Fig. 3-1 (image4) | 66/70 mm, 25 mm, 2 mm, 21 mm, Pt 200/300/400 (p84-85) |
| 10 | Governing Equations and Models | steady RANS, realizable k-ε, DO radiation | typeset equations | (p87-88) |
| 11 | Boundary Conditions and Solar Heat-Flux Profile | UDF piecewise flux, BCs | q(θ) equation + BC table | DNI 1000 W/m2 (p88); Tin 500 K, Tamb 300 K, Re 5,000-30,000 (p91); k = 25 W/m K (p90) |
| 12 | Mesh and Grid Independence | Mesh 4 adopted | image7, image8, grid table | 402,733..4,392,771; Nu/ΔP values; 0.56 % (p95); y+ 0.014-0.074 (p96) |
| 13 | Hybrid Nanofluid Property Models | mixing rules + Timofeeva shape model | equations + property table | Ck = 3.37, a = 1.9, b = 471.4 (p98); properties (p98-99) |
| 14 | Performance Parameters | PEC, Sgen, Be, Ns, ηth (with Qloss), ηex | equations | ηel = 0.3, ε = 0.095, Vw = 2 m/s (p93-94) |
| 15 | Model Validation: Correlations and Experiment | deviations within acceptable range | image9-12 | 9.04/7.00, 5.18/1.96 (p100); 9.16/7.20, 5.18/1.82 (p101) |
| 16 | Model Validation: Heat Loss and Wavy Receiver | trend validation | image13-15 | 23.6 %, 30.4 % (p102) |
| 17 | Study Plan | geometry -> fluid -> concentration -> 2nd law -> efficiency -> correlations | flow diagram | levels (p105, p122) |
| - | *Divider: Results and Discussion* | | | |
| 18 | Effect of Twist Pitch on Thermal-Hydraulic Performance | Pt = 200 mm best mean PEC, small spread | image19-21 | Nu/Nu0 1.28 -> 1.10; PEC 1.27 -> 1.12; spread 0.02-0.25 % (p106) |
| 19 | Flow Structure for Different Twist Pitches | 200 mm strongest secondary flow | TKE row (22-26), vectors (37-39, 31) | Re 5,000, x 1.5 m (p109) |
| 20 | Effect of Promoter Size Ratio | 0.25 best mean PEC 1.169 | image43-45, 40-42 | 1.169/1.154/1.138; f/f0 1.01-1.06 (p112) |
| 21 | Flow Structure for Different Size Ratios | four corner lobes at 0.25 | TKE + velocity rows (46-51) | peak TKE 1.54/1.50/1.51e-4 (p114) |
| 22 | Effect of Wall-Thickness Ratio | weakest factor; 0.10 best mean PEC 1.161 | image58-60 | 1.161/1.154/1.143 (p117) |
| 23 | Wall Shear Stress and Core Flow | core fraction falls with thickness | image67-72 | 0.47/0.35/0.36 Pa (p120); 6.55/5.25/4.07 % (p121) |
| 24 | Hybrid Nanofluid Screening | Ag-MgO highest mean PEC(h) 1.262 | image73-76 | 1.262/1.201/1.193; 873 kg/m3, 1713 J/kg K vs 793-802, 1851-1871 (p123) |
| 25 | Effect of Ag-MgO Volume Fraction | 1 % best average; ranking reverses with Re | image85-88 | 1.33/1.29/1.26; 1.39 at 5,000; 1.85/1.74/1.25 at 30,000 (p127) |
| 26 | Flow Structure with Hybrid Nanofluids | same structure, differences in magnitude | TKE + velocity rows (77-84) | (p125) |
| 27 | Second-Law Analysis | Sgen lower with geometry, much lower with Ag-MgO; Be ~ 1 | image93-95 | 17.02 -> 4.47; 14.66; 2.92 vs 4.34 (p130); 0.835, 0.653, 34.7 %, 15.4 %, 4.4 % (p131); Be > 0.9999 (p130) |
| 28 | Thermal Efficiency | combined case highest at every Re; within literature range | image96 + benchmark table | 52.7-68.0, 57.2-68.4, 57.7-69.7 (p133, p137); Song 2014 65.7-73.0 %, Mohammed 2022 61-63 % (p133) |
| 29 | Exergetic Efficiency | falls with Re; three cases nearly equal | image97 | 36.44 -> 35.12; 36.79/36.77 -> 35.17 (p134) |
| 30 | Proposed Correlations | h/h0, f/f0, ηth at Tin = 500 K | equations + R2 table | R2 0.81/0.66/0.981; 11.1/5.0, 9.0/4.1, 1.3 (p135-136) |
| - | *Divider: Conclusions* | | | |
| 31 | Conclusions | one per objective | - | p138 |
| 32 | Recommendations for Future Work | Chapter 5 list | - | p139 |
| 33 | Acknowledgments | thanks + Thank you | - | - |
| B1-B10 | Backup | contours, tables, equations, symbols | various | see Number trace |

## [TO CONFIRM]
- Tube length: text says 4000 mm / "4 m" (p83, p103), Table 3-1 says 2000 mm (p85). Length is left off the slides until confirmed.
- Static-temperature contour panels of the three hybrids (Fig. 4-14c) and the three Ag-MgO loadings (Fig. 4-16c) are one and the same image file, identical to the tp/dpo = 0.10 Syltherm panel of Fig. 4-10c. Not used on slides.
- Chapter 5 gives exergetic efficiency 86.86 / 86.79 / 86.75 % (p138); Section 4.3.4 and Fig. 4-19 give about 35-37 % (p134). Slides use p134.
- Grid study: text says ΔP difference 0.00 % (p95), table says 0.53 %. Slides show the table value.
- KFUPM logo file and a real PTSC plant photo are not in the provided files.
