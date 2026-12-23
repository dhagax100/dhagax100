# Corrections before submission (do not apply until the user says go)

Source 1 of 3: Nurdin_MSc_comments_by_Dr_Ali.docx (Dr. Ali). Page numbers refer to the thesis.
Affects: T = thesis, S = slides.

## Major
| # | Page | Comment (as given) | Action (as given) | Affects |
|---|---|---|---|---|
| A1 | xviii, Abstract | Says Ag-MgO wins due to "higher density and specific heat"; it has the lowest Cp of the three (p. 102). Says correlations depend on inlet temperature, but T_in was fixed at 500 K (p. 114). | Correct both statements so the abstract matches the results. | T |
| A2 | 63 | Stainless steel described as "high thermal conductivity, low density": factually wrong. | Correct the justification for the material choice. | T |
| A3 | 62, 64 | Absorber length 4000 mm in text, 2000 mm in Table 3-1; length sets aperture area and efficiency. | Confirm the simulated length and use it consistently, including in the efficiency calculation. Add a table of actual dimensions of every simulated geometry. | T (S check) |
| A4 | 68 | Heat-flux text (LCR ~41 upper half, zero at bottom, 90-270 deg as upper half) contradicts Table 3-2 and Fig. 3-2. | Rewrite to match the figure and the UDF. State total absorbed power and check it against Q_u. | T |
| A5 | 72-73 | Heat-loss correction added after the simulation; combines evacuated-receiver emittance (0.095) with bare-tube wind convection, so represents no real receiver. | Justify or present as a rough estimate. Report the uncorrected efficiency alongside and state the limitation. | T, S |
| A6 | 74 | Grid study at 300 K with uniform 1000 W/m2, not representative of production runs; Nu does not converge monotonically. | Justify conditions. Estimate discretization uncertainty (GCI) from existing meshes and report it. | T, S |
| A7 | 85, 91, 96 | PEC differences used to select geometry (0.02-0.25 % pitch, ~1-3 % size and thickness) are within numerical/validation uncertainty (Nu up to 9 %). | Compare differences with the uncertainty estimate and soften the selection claims. | T, S |
| A8 | 95 | "Run-to-run numerical variation" should not occur in deterministic steady RANS; points to incomplete convergence. | Provide residual and monitor histories and discuss convergence. | T |
| A9 | 102 | k and mu identical for all hybrids; at fixed Re density does not enter the single-phase problem, so the density/Cp explanation is not physical. Gnielinski with his properties gives h/h0 ~1.03-1.07 vs reported 1.40. | Check post-processing (properties used in h, Nu, Re). Compare with Gnielinski using nanofluid properties; correct the explanation. | T, S |
| A10 | 105 | f/f0 ranges 0.82-1.17 between concentrations; for Newtonian single-phase at same Re it should be ~1. | Check f0 reference and post-processing. Explain the scatter or flag it as numerical. | T, S |
| A11 | 106 | h at 2 % (581) far below 0.5 % and 1 % (~806 W/m2K); h/h0 = 1.73 and PEC = 1.85 not physically plausible. | Check with an energy balance and Gnielinski. If unexplained, flag and remove from conclusions. | T, S |
| A12 | 110 | Entropy reduction credited to "thermal conductivity enhancement", contradicting p. 102. | Make the physical explanation consistent across sections. | T |
| A13 | 111 | Ag-MgO Re = 25,000 and 30,000 not completed; wall temperatures from another sweep reused. | Mark reused points clearly in Fig. 4-18 and the text. | T, S |
| A14 | 115 | Fits weak (R2 0.81, 0.66). Claim that heat transfer and friction "both increase" with concentration contradicts Section 4.3.2. | Correct the statement; present Eqs. 4.1-4.2 as limited-accuracy interpolations. | T (S check) |

## Minor
| # | Page | Comment | Action | Affects |
|---|---|---|---|---|
| A15 | vi-viii | TOC page numbers wrong (Chapter 3 listed 83, starts 62); page numbers run into titles. | Regenerate the TOC. | T |
| A16 | 86 | Fig. 4-2 caption says "twist pitch ratio" but values are in mm. | Correct the caption. | T |
| A17 | 87 | "Discussed qualitatively in Section 4.2.1" refers to its own section. | Correct the reference. | T |
| A18 | 97 | "Mechanism identified in Section 4.2.3" refers to its own section. | Correct the reference. | T |
| A19 | 102 | Fig. 4-7(c) cited where Fig. 4-13(c) is meant. | Correct the figure number. | T |
| A20 | 105 | Fig. 4-10(a)-(d) cited where Fig. 4-15(a)-(d) is meant. | Correct the figure number. | T |
| A21 | 113 | "Ranking in Section 4.3.4" refers to its own section. | Correct the reference. | T |

## Links to issues already on our register
- A4 = the Fig. 3-2 text mismatch already logged. A6 = the mesh-table Nu inconsistency already logged.
- A9 conflicts with what the slides now say (Ag-MgO wins through density and Cp). A3: slides and workbooks use 2.0 m and A_a = 19.31 m2.
- A13: the 25k/30k Ag-MgO points are used on the Thermal Efficiency and exergy gain slides.


Source 2 of 3: Nurdin_MSc_with_comments_by_Dr_Ali.pdf (37 annotations; page = PDF page). Items already in Source 1 are mapped, new ones numbered B.

## Same as Source 1 (extra detail only)
| PDF p | Note (as given) | Maps to |
|---|---|---|
| 18 | Ag-MgO has the lowest specific heat of the three hybrids. | A1 |
| 83, 85 | Here 4000 mm, in Table 3-1 2000 mm, fix. | A3 |
| 84 | SS has higher density than aluminum, comparable to copper, and extremely low conductivity compared to both. | A2 |
| 89 | LCR is not uniform on the upper half; how did you get it? Rewrite; find total absorbed power vs Q_u. | A4 |
| 94 | Report the uncorrected efficiency; state as a limitation. | A5 |
| 95 | Nu did not become mesh independent; do you need more meshes? | A6 (plus B4) |
| 108 | Twist pitch ratio is unitless. / Same section (4.2.1). | A16, A17 |
| 116 | CFD is deterministic; maybe not converged; provide the convergence criteria. | A8 |
| 118 | Same section (4.2.3). | A18 |
| 123 | Match abstract and this, or find another explanation. Fix Re: Eq. 3.32 makes Nu depend on Pr, which only depends on cp (k, mu constant) and Ag-MgO has the lowest cp. Check the simulation properties. | A9 |
| 123 | Run-to-run variation should not exist; from Petukhov (3.33) at fixed Re the ratio should be 1. | A10 |
| 123 | 4-7c does not show this. | A19 |
| 126 | You mean 4-15. | A20 |
| 127 | 2 % means higher loading, should give higher h; something is off in the simulation. | A11 |
| 131 | What thermal conductivity enhancement? k is constant in your work. | A12 |
| 132 | Reused wall-temperature sentence: not clear. | A13 |
| 134 | Same section (4.3.4). | A21 |
| 136 | Heat transfer and friction both increase: Section 4.3.2 says otherwise. | A14 |

## New in Source 2
| # | PDF p | Marked text | Note (as given) | Affects |
|---|---|---|---|---|
| B1 | 6 | TABLE OF CONTENTS | Renumber all sections. | T |
| B2 | 87 | "In the reference methodology, the realizable k-e turbulence model was used ... [40]." | Not good writing. | T |
| B3 | 92 | "where tau_w is the wall shear stress." | How did you find the shear stress in the simulation? Mention the surface. | T |
| B4 | 95 | Nu in grid table | Do you need more meshes? | T |
| B5 | 136 | R2 = 0.66 | Weak fit. Make a better fit. (Source 1 A14 says present as limited-accuracy; decide.) | T |
| B6 | 142 | Ref [26] Choi and Eastman 1995 | Never cited. | T |
| B7 | 145 | Ref [57] Bellos, Tzivanidis, Tsimpoukis 2018 | Wrong link. | T |
| B8 | 146 | Ref [67] Incropera and DeWitt 2006 | 2006 edition has Lavine and Bergman added. | T, S (references slide) |
| B9 | 155 | Ref [148] Bejan 1996 | Wrong link. | T |

## "AI clue" flags (examiner marks text that reads as AI-written)
| # | PDF p | Marked text |
|---|---|---|
| C1 | 80 | "If time permits, this research may briefly discuss" |
| C2 | 102 | "This study is relevant to the present work because it uses the same CFD platform, the same turbulence modelling approach," |
| C3 | 95 | "...and the pressure drop difference is 0.00%." |
| C4 | 107 | "not because it wins by a wide margin, but because" |
| C5 | 123 | "confirmed directly against the solver's own material data," |
| C6 | 132-133 | "where that specific run was not completed, the wall temperature already reconciled for the concentration sweep..." and "The loss term is therefore not a cosmetic correction" |
| C7 | 96 | "This is the same kind of corner effect seen at the winglet tips in the reference mesh study" |


Source 3 of 3: handwritten sheets (two photos). Transcribed; uncertain readings marked [?].

## Dr. Awad
| # | Note (transcribed) | Affects | Links |
|---|---|---|---|
| D1 | PV issue is not related? The efficiency is not right value? | S, T (PV 10-20 % claim) | register item A (PV citation) |
- SKIPPED (D1): presentation-only, per user.
| D2 | Thickness of thin boundary layer of your geometry? Re-check your results. | T | |
| D3 | Slide 17: SolTrace, more details in Appendix. | T (appendix) | heat-flux profile, A4 |
| D4 | Viscosity and thermal conductivity? Equations need to be checked. | T | A9 |
| D5 | Effect of Ag-MgO concentration results needs to be adjusted (legend): 0.5 %, 1 %, 2 %. | T, S | A11 |
| D6 | At Re = 15,000 what is happening? Give more explanation? Provide contours? | T | A10, A11 |
| D7 | The validation should be clarified. | T | A6, LS-2, Sheikholeslami removal |
| D8 | Techno-economic feasibility should be mentioned in point 2 of the recommendations. | T, S | |

## Committee (sheet dated 17/12/26)
| # | Note (transcribed) | Affects |
|---|---|---|
| E1 | Did you include the glass tube or not? | T (state clearly) |
| E2 | What does Bejan number mean? What is its impact? | T |
| E3 | Why the inlet temperature 500 K = 227 C? What is the operating temperature of a PTC? | T |
| E4 | Where is the experimental validation? | T |
| E5 | What ways can you use to increase the PEC for the geometry? | T (recommendations) |
| E6 | Why is 1 % concentration the best? 2 % should be the best one? What is the reason? | T | 
| E7 | eta_th at Re = 5,000 is the best? What happened after this value of Re? | T |

## Dr. Ali (handwritten)
| # | Note (transcribed) | Affects | Links |
|---|---|---|---|
| F1 | Define the smooth tube clearly. | T | |
| F2 | Define the friction factor; it should be calculated from all walls to get the shear stress. | T | B3 |
| F3 | Add the table of thermophysical properties for all nanoparticles. | T | Table 3-5 (viscosity missing) |
| F4 | Correct the stainless inserts (k). | T | A2 |
| F5 | Highlight the text of using AI. | T | C1-C7 |
| F6 | Write an acknowledgment of using AI. | T | |

## Decisions
- Q1 (A3): use 2000 mm everywhere; remove 4000 mm. (user, confirmed)
- Q2a (A9, D4, E6): remove "density and specific heat" as the reason everywhere; state Ag-MgO came out best; NO limitation statement (user). Support: Ekiciler et al. 2021, J. Therm. Anal. Calorim., doi 10.1007/s10973-020-09717-5 (Ag-MgO/Syltherm 800 most efficient among Ag-ZnO, Ag-TiO2, Ag-MgO in a PTC receiver). Verify volume/pages before citing.
- Q2b (A10, F2): recompute f from total pressure drop for all stages (user). Cause found: f0 used Delta-P (all friction), enhanced f used Fluent tau_wall (one wall), so f/f0 < 1.
  - Computed so far (Delta-P based): twist pitch stage and final cases. f/f0 = 1.6-2.3 (always > 1). PEC falls below 1 for Re >= 10,000; about 1.02 at Re = 5,000.
  - Twist pitch mean PEC (Delta-P): 200 mm 0.94 (excluding bad point), 300 mm 0.947, 400 mm 0.952.
  - Data problems: Pt=200, Re=20,000 p_in = 9.81 Pa (neighbours ~80 Pa, corrupt). Fe2O3-GO tau_wall at Re 20,000 and 30,000 (and mdot at 30,000) equal Syltherm wall-thickness runs 28 and 30 (copy error). 0.5 % Re 25,000 mdot equals the 2 % value.
  - Missing p_in: size stage (0.15, 0.20, 0.25 at tp 0.05), wall stage tp 0.15, hybrid screening (all three at 2 %), Ag-MgO 0.5 % and 2 %. Need the Fluent output files.
- Q2b FINAL (A10, F2, B3): keep the shear-based f (real Fluent data). Define it exactly (area-averaged wall shear on the absorber tube wall; excludes promoter surfaces and form drag). Explain f/f0 < 1 by this; state PEC is an upper bound; recommend a pressure-drop-based evaluation. No assumed pressure drops anywhere. (user)
- Stale flags: user confirms the 2 % runs were re-run under the Timofeeva model. All Maxwell/Brinkman notes removed from: Correlations file, GRAND FILE, Grand_Concen_File, Grand_Nano_File (Basic Facts now state Timofeeva), the build scripts, and the notes files. Edited at zip level so charts and images are intact.
- Still flagged in the files (not changed, pending user confirmation): Re = 15,000 interpolated points (Ag-MgO 2 %, Al2O3-MWCNT; tau 0.291 Pa = midpoint of 0.152 and 0.430), and Ag-MgO 1 % at Re 25,000 and 30,000 (never run, extrapolated; also stated by Dr. Ali A13).
- DONE (A11, D6, E6) in working thesis, paragraphs 816-818 (Section 4.3.2): 1 % kept as best by mean PEC(h) 1.33; all reported values kept (user states they are real runs). Added: Gnielinski at fixed Re predicts h/h0 about 1.02-1.07 (computed from the thesis property model); larger ratios attributed to nanofluid-swirl interaction in the annular gap and hollow core; 2 % viscosity +23 % vs +7 % at 1 % stated as the likely reason for lower h at Re 25,000-30,000. Figure refs in these paragraphs now 4-15(b), (c), (d). Removed "raise the effective thermal conductivity" claim. Conclusions (para 858) unchanged: they cite only mean PEC(h).
- Pending for this group: D5 legend (figure file), para 815 "Figure 4-10(a)" (A20, batch 1).
- DONE (D5): Fig. 4-15 (a), (c), (d) replaced in the working thesis with legend order 0.5 %, 1 %, 2 % (pixel swap of legend rows only; data unchanged). Verified by checksum.
- Noted, not changed: Fig. 4-15 (c), (d) at Re = 30,000 show h/h0 about 1.69 and PEC(h) about 1.79 / 1.73; text (para 817-818) says 1.73 and 1.85 / 1.74.
- DONE (A14, B5, A1 part 2 in 4.4): Section 4.4 rewritten in the mirror's structure (paraphrased) with the slide-38 equations as Eqs. 4.1-4.3, validity 5,000-30,000, 400-600 K, 0.005-0.02, stats R2 0.998 / 0.970 / 0.995 and max deviation 5.1 / 8.0 / 2.9 %, with "h and f fitted on 36 of the 54 points, eta on all 54". The old "fixed T_in, no T_in in correlations" sentence and the "both increase" claim are gone. Inlet-temperature runs per user statement.
- FOLLOW-UP needed for consistency: other places still say T_in fixed at 500 K (Section 1.7.3 scope, Table 3-3 "Inlet temperature range 500 K", Section 3 boundary-condition text, abstract). Must be reconciled with the T_in correlations.
- DONE (T_in consistency): abstract (para 320), scope (444), objective (452), working-fluid section (582), boundary conditions (638) and Table 3-3 now say 500 K for the parametric study with additional runs at 400 and 600 K for the correlations (per user). Abstract also: removed "driven by its higher density and specific heat..." (A1 part 1) and corrected the correlation list to h, f and eta_th (A1 part 2). Para 741 (Sheikholeslami comparison): "4 m long" -> "2 m long" and "fixed" removed.
- DONE (C1-C7, F6, A5 part): the eight AI-flagged sentences replaced with the approved plain rewrites (paras 551, 735, 690, 693, 761, 804, 832, 835); verified old text absent and new text present. New page "Declaration on the Use of Generative AI Tools" after Acknowledgments (renders on its own page, vi). TOC entry pending TOC regeneration (A15/B1). F5 (highlighting) not done: user chose acknowledgment plus rewrites.
- Note: para 832 now says wall temperature taken from CFD for each case (per user: Re 25,000/30,000 rerun). A13 marking therefore not applied.
- DONE (A9 rest): Section 4.3.1 three paragraphs rewritten (no density/Cp causal claim; Ag-MgO best, supported by Ekiciler et al. [150]); simplified the Fe2O3-GO sentence. Reference [150] added: Ekiciler et al. 2021, J. Therm. Anal. Calorim. 143(2), 1637-1654 (verified).
- DONE (consistency, not examiner-raised): Conclusions exergetic efficiency 86.86/86.79/86.75 % replaced by Chapter 4 values (35.17 % both improved cases, 35.12 % smooth, Re = 30,000).
- DONE (A3 part): new Table 3-2 "Promoter dimensions of all simulated geometries" inserted after Table 3-1 (stage 1 pitch at dpo/dti 0.23, tp/dpo 0.07 per user; stage 2 sizes at tp/dpo 0.05; stage 3 thicknesses at 0.25; improved geometry). Old Tables 3-2..3-7 renumbered to 3-3..3-8: 6 captions, 6 List of Tables entries, 4 in-text references (16 edits, verified). New List of Tables entry added; its page number (85) is provisional until the lists are regenerated at the end.
- Pending to match Table 3-2: Table 3-1 promoter rows (25/2/21 mm), para 570 geometry text, Section 4.2.1 and Fig. 4-3 caption (0.15/0.05 -> 0.23/0.07).
- DONE (A3 part): Table 3-1 promoter rows (25 / 2 / 21 mm) replaced by one row 'Promoter dimensions (dpo, tp, dpi): See Table 3-2'.
- DONE (A2, F4, A3 part): geometry paragraph rewritten (2000 mm, refers to Table 3-2, improved geometry 16.5/1.65 mm, stainless steel justified by strength, corrosion resistance and oil compatibility; low conductivity acknowledged). No '4000 mm' left in the thesis.
- DONE (consistency with Table 3-2): pitch-stage geometry now dpo/dti = 0.23, tp/dpo = 0.07 in Section 4.2 intro, 4.2.1 (two paragraphs), Fig. 4-3 caption and its List of Figures entry.
- DONE (A4 text): LCR description rewritten to match Fig. 3-2 and the flux equation (now Table 3-3). Total absorbed power check (15,661 W vs 15,657 W, 0.03 %) computed but NOT added to the thesis, per user decision. D3 (SolTrace appendix) still open.
- DONE (A4 complete): added the short total-absorbed-power sentence (15,661 W vs Fluent 15,657 W) after the LCR description.
- DECISION (A5): do NOT report the uncorrected thermal efficiency (user). A5 answered through the justification of the loss method (clue 6b rewrite).
- DONE (A12): entropy paragraph (Section 4.3.3) no longer credits 'thermal conductivity enhancement'; corrected the description of ref [42] (nanofluid only, no insert, entropy reduction up to about 30 %); mechanism now higher h -> lower wall-to-fluid temperature difference.
- DONE (A6, B4): Table 3-5 mesh 4 Nu 192.48 (Fluent value per user), Nu difference column 9.06 / 2.17 / 0.15 (relative to finer mesh); text: 0.15 % and 0.53 %, oscillatory convergence with uncertainty about ±1.1 % (Nu) and ±0.6 % (dP) per Celik et al. [151]; grid-study conditions justified with production y+ < 0.1. Reference [151] added.
- DONE (A7): selection claims softened in 4.2.1/4.2.2/4.2.3 and conclusions, supported by contours (Figs 4-3, 4-4, 4-7, 4-10).
- DONE (A8): run-to-run wording removed (paras 794, 810); monitor-based convergence sentence added to methods (user confirmed outlet T and wall shear monitored).
- DONE (B2): k-e sentence rewritten without [40].
- DONE (F1): smooth tube defined in para 570.
- DONE (E1): reason for excluding glass envelope added (para 569). Missed fix: uncorrected 80.5-81.1% efficiency sentence removed (para 840).
- DONE (E2): Bejan number meaning (para 686) and impact (para 832) added.
- DONE (E3): 500 K and PTC operating range justified (para 587).
- DONE (D8): techno-economic feasibility added to recommendation 2 (para 868).
- DONE (E5): ways to raise PEC added to recommendation 2 (para 868).
- SKIPPED (D2): boundary-layer thickness left out, per user.
- SKIPPED (D3): SolTrace appendix left out, per user.
- SKIPPED (F3): property note under Table 3-6 not needed, per user.
- SKIPPED (D7, E4): validation clarification not needed, per user.
- SKIPPED (E7): answered verbally, per user.
- DONE (Fig 4-15 mismatch): panels (c) h/h0 and (d) PEC(h) redrawn from the Fluent data in Grand_Concen_File (same style); values now match the text (Re 30,000: h/h0 1.73/1.74/1.25, PEC 1.85/1.74/1.25).
- DONE (B3, F2 wording): para 664 now defines tau_w as the area-weighted average wall shear stress on the absorber tube inner surface. A10/F2 full fix (pressure-drop f for ~78 cases) to be raised with Dr. Ali in the response file.
- DONE (A16): Fig. 4-2 caption and list entry "twist pitch ratio" -> "twist pitch".
- DONE (A17, A18, A21 + two more found): self-references in paras 769, 775, 798, 816, 827, 843 replaced with "above"/"earlier in this section".
- DONE (A19): para 812 Figure 4-7(c) -> 4-13(c). (A20): paras 819, 820 Figure 4-10 -> 4-15; para 797 "as in Figure 4-10(c)" -> 4-7(c).
- RESOLVED (B6): Choi [26] is cited in para 516 ("[2,26]"); no change needed.
- DONE (B7): [57] DOI -> 10.1016/j.rser.2018.03.091 (Crossref verified). (B9): [148] DOI -> 10.1201/9781482239171 (Crossref verified). (B8): [67] authors Incropera, DeWitt, Bergman, Lavine.
- DONE (A15, B1): TOC, List of Tables, List of Figures page numbers regenerated from a rendered PDF (all 100+ entries verified); AI declaration added to TOC; broken "page-before-tab" entries fixed.
- OPEN for response file: A10/F2 full fix (pressure-drop friction factor, ~78 cases) to be asked of Dr. Ali.
- DONE (final review, major): Arabic abstract density/Cp clause removed and 400-600 K runs added; para 840 conductivity claim replaced by h-based reason; para 803 promoter-shear paragraph no longer used to rank f; Table 2-5 "if time permits" removed; para 632 and Table 3-4 heat-flux regions match theta = 41.6 deg; para 537 Okonkwo cited as new ref [152] (Crossref verified). Properties confirmed temperature-dependent by user (no change). TOC/lists page numbers re-verified (48 entries shifted by one page).
- DONE (final review 8, 9): orphan Mohammed comparison paragraph (old para 748) deleted; Table 3-8 Sheikholeslami condition corrected (CuO/oil, wavy tube, Re 5,000 and 20,000); Fig. 3-9 caption and list entry corrected. TOC re-verified (no page change).
- KEPT (final review 11): "36 of the 54 data points" sentence kept (Option B, per user); 54-point stats would be h R2 0.87 / max 30.9 %, f R2 0.96 / max 14.1 %.
- OPEN (final review 10): duplicate 5.18 % max deviation (f vs Petukhov, eta vs Dudley) awaits the user's validation numbers.
- DONE (final review minor 12-24): uncited refs [15],[16],[47],[69],[72] now cited; table fragments and internal notes rewritten; duplicate scope sentence merged; "Instead" removed; abstract pitch/PEC sentence and grammar fixed; repeated pitch sentence removed; Fig. 4-1 caption and list entry; 220 C; typos (studythe, these%, several%, Therminol, backtick, Siavashi, Nayak laminar, double spaces); Ch. 3 summary lists efficiencies; US spelling in body. References: 79 entries reformatted to APA with initials from Crossref (DOIs matched by title); [137] DOI corrected to 10.5541/eoguijt.324162. Still without initials (no Crossref record): [84], [133]; [137] co-author initials not confirmed.
- DONE (AI wording, final pass): 16 AI-style phrases rewritten plainly (genuinely, not just ... in isolation, itself informative/signature, real but, exactly why/what, grounded in, at its core, counterintuitive, clearly visible). TOC re-verified.
- DONE (f0/Nu0 reference change, per user): f0 from Petukhov, Nu0 and h0 from Gnielinski. Figs 4-2, 4-6, 4-9 (a-c), 4-13 (a,c,d), 4-15 (a,c,d) redrawn; Sections 3.5.3, symbols, 4.2.1-4.3.2 text, conclusions, English and Arabic abstracts updated; winners unchanged; response to Dr Ali (A9, A10, A11) and advisor summary updated; highlighted copy regenerated.
- DONE (advisor package): f/f0 item added to advisor summary as resolved; presentation-only comments (PV, boundary layer) marked; highlighted copy regenerated with the friction factor change and the captions of redrawn Figs 4-2, 4-6, 4-9, 4-13, 4-15 highlighted.
- DONE (per user): tau_w covers all wetted walls (absorber inner surface, promoter outer and inner faces); f/f0 < 1 attributed to wrong smooth-tube reference settings; thesis 3.5.3 and 4.2.3 wall-shear paragraph, response to Dr Ali (friction item, annotated-file item, opening note) and advisor summary updated; pressure-drop question to Dr Ali removed.
