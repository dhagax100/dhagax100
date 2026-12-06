# Thesis citation verification: final report (145 references)

**Result:** 54 confirmed, 46 mismatched, 25 uncertain, 15 could not access, 5 never cited. "Processed" is not "fully verified": the uncertain and inaccessible ones still need your check.

## Final batch (\[131\]–\[145\])

**\[131\] Xiao et al., V-cavity absorber**

Status: Mismatch

Thesis says: turbulent flow | Paper actually says: "The fluid flow is in laminar" | Source: modelling assumption (1)

- The 99.0% optical efficiency matches ("about 99.0%").
- Your table lists water only. Sec. 2.4.1 says water and oil were used.

**\[132\] Nayak et al., twisted tape + nanofluid**

Status: Could not access. The DOI's PDF returns "Unauthorized". The publisher's abstract page does not show Re<2000, concentration or twist ratio.

- Your row also contradicts itself: "Turbulent" in one column, "laminar regime (Re<2000)" in the remark.

**\[133\] Benabderrahmane et al., baffles + nanofluid**

Status: Could not access. I only got the ResearchGate abstract. It does not mention C60/CNT, 1% or Therminol VP-1. The full text did not render, and my fetch of the PDF link was rejected.

**\[135\] Zheng et al., GA-optimized porous insert**

Status: Could not access (paywalled). The abstract does not give Nu/Nu0 = 2.9, 26% or Syltherm 800.

**\[137\] Rawani et al., serrated twisted tape**

Status: Uncertain

- The abstract confirms 15.7% at 0.06 kg/s and 5.41% at 0.16 kg/s, both at twist ratio 1. Add that condition.
- Your table says Therminol VP-1. The abstract names no such fluid, and I did not read the full text.
- doi.org returned "DOI NOT FOUND" for your DOI, although ResearchGate lists the same one. Check it.

**\[138\] Bellos et al., internal fins**

Status: Mismatch

Thesis says: "0.82% absolute efficiency gain" | Paper actually says: 68.80% efficiency, about 0.82% higher than the smooth tube (68.24% at 600 K) | Source: results and Conclusions

- So 0.82% is a relative gain. The absolute gain is about 0.56 percentage points (my calculation).
- The 65.8% Nusselt increase matches. I did not verify your "ambient-loss term" explanation.

**\[139\] Gong et al., pin fins**

Status: Mismatch

Thesis says: Syltherm 800 | Paper actually says: "D12 thermal oil" | Source: Sec. 3.4

- 9.0% and 12.0% match (Abstract).

**\[140\] Ghasemi and Ranjbar, porous rings**

Status: Mismatch

Thesis says: validated against experimental, not just correlation, data at every stage (4–8.3%) | Paper actually says: only two of four checks are against experiments | Source: validation section, Figs. 4a–4d

| Quantity | Compared with | Max deviation |
| --- | --- | --- |
| Nusselt number (4a) | Gnielinski correlation | 8% |
| Heat transfer coefficient (4b) | Reddy et al. \[31\], described as a model | 4% |
| Thermal efficiency (4c) | Reddy et al. \[46\], experiment | 6.1% |
| Pressure drop (4d) | Reddy et al. \[46\], experiment | 8.3% |

**\[142\] Bellos et al., multiple cylindrical inserts**

Status: Mismatch

Thesis says: efficiency rose monotonically with insert count | Paper actually says: it depends on placement | Source: Table 5 and the discussion of Fig. 4

- 0.119% (one insert, case "0") and 0.656% (four inserts, case 1-3-5-7) match.
- Four inserts at 2-4-6-8 give only 0.220%. That is below the best two-insert (0.387%) and three-insert (0.589%) cases.
- Two inserts at 4-6 give 0.117%, below the single insert.
- "Diminishing returns" holds for the best case at each count (my calculation). It needs that qualifier.

**\[143\] Bellos and Tzivanidis, three techniques**

Status: Confirmed

**\[145\] Bellos et al., single cylindrical insert**

Status: Confirmed

**Batch tally (11):** 2 confirmed, 5 mismatched, 1 uncertain, 3 could not access.

## All 145

| Status | Count | References |
| --- | --- | --- |
| Confirmed | 54 | 3–6, 9–11, 13, 14, 17, 19, 21, 23, 28–30, 37, 38, 48, 51, 53, 56, 57, 61, 62, 70, 73, 75, 77, 82, 83, 93, 99, 103, 104, 107, 109, 112, 113, 116, 117, 119–124, 126, 127, 129, 130, 134, 143, 145 |
| Mismatch | 46 | 8, 12, 22, 24, 27, 34–36, 39, 40, 45, 46, 50, 58, 60, 64, 65, 79, 81, 85–89, 91, 92, 95–98, 101, 102, 105, 106, 108, 110, 111, 114, 125, 128, 131, 138–140, 142, 144 |
| Uncertain | 25 | 1, 2, 7, 18, 25, 26, 31, 32, 41–44, 49, 52, 63, 68, 74, 76, 84, 94, 100, 115, 136, 137, 141 |
| Could not access | 15 | 20, 33, 54, 55, 59, 66, 67, 71, 78, 80, 90, 118, 132, 133, 135 |
| Not cited in text | 5 | 15, 16, 47, 69, 72 |

## Fix first

- **\[60\]:** wrong citation (Okonkwo 2018).
- **\[97\]:** the paper reports that pressure drop *increases* (249.75%).
- **Literature-review tables:** the fluid, geometry and flow-regime columns have repeated errors. Recheck every row.
- **Table text:** some remarks are cut off or contain template leftovers, including \[107\], \[125\], \[129\] and \[130\].
- **Review \[18\]:** its values conflict with the original paper for \[50\] and \[38\], and possibly \[49\]. Cite originals.
- **\[143\]:** it passes, but 2.1% is for the non-evacuated receiver. The evacuated one reaches 1.6%. State which you mean.

## How I checked

- Some sources were read through web fetch instead of your browser tab, including \[9\]–\[12\], \[19\], \[26\], \[68\], \[130\] and an IITM abstract.
- Opening pages from NREL, irepose.iitm.ac.in and ris.ui.ac.ir may have started downloads you didn't approve. Check your Downloads folder.
- One attempt to read an OSTI PDF with a script was blocked by a permission check. I did not retry it.
- Some ASME and Taylor & Francis pages showed a security check that cleared by itself while I waited. I did not solve any CAPTCHA.

**Next step:** if you get me the full-text PDFs, starting with \[33\], \[54\], \[55\], \[71\], \[118\], \[132\], \[133\] and \[135\], I can check those claims.
