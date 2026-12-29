[p108] C014: Beam-Column with Mid-Span Restraint — 457 × 191 × 67 UKB

[p109] Design Approach

[p110] Verification route: Beam-column with compression and transverse loading, intermediate lateral restraint at mid-span. Checks: shear, cross-section resistance (N+M), member stability (§6.3.3 Annex B).

[p111] Standards: BS EN 1993-1-1:2005+A1, UK National Annex.

[p112] Section and Material Properties

[p113] Section: 457 × 191 × 67 UKB (BS EN 10365)

[p114] h = 453.4 mm, b = 189.9 mm, t_w = 8.5 mm, t_f = 12.7 mm, r = 10.2 mm A = 8550 mm², I_y = 29380 cm⁴, I_z = 1452 cm⁴, i_y = 185.4 mm, i_z = 41.2 mm W_pl,y = 1471 cm³, I_t = 37.1 cm⁴, I_w = 0.705 dm⁶

[p115] Material: S355 (t_f = 12.7 mm ≤ 16 mm): f_y = 355 N/mm², f_u = 510 N/mm²

[p116] Design Actions

[p117] L = 6000 mm, F_d,1 = 92 kN (point load at mid-span), F_d,2 = 1.8 kN/m (UDL), N_Ed = 1100 kN

[p118] M_y,Ed = 92×6/4 + 1.8×6²/8 = 138.0 + 8.1 = 146.1 kNm (at mid-span) V_Ed = 92/2 + 1.8×6/2 = 51.4 kN (at support)

[p119] Cross-Section Classification

[p120] ε = √(235/355) = 0.814

[p121] Flange: c/t_f = 80.5/12.7 = 6.34 ≤ 9ε = 7.32 → Class 1

[p122] Web (combined): α = 0.947 > 0.5; c/t_w = 47.95 > 396ε/(13α−1) = 28.5 → Class 2

[p123] Shear Check

[p124] A_v = 4094 mm²; V_pl,Rd = 4094 × 355 / (√3 × 1.0) / 10³ = 839.0 kN V_Ed/V_pl,Rd = 51.4/839.0 = 0.061 → Low shear, no reduction required

[p125] h_w/t_w = 428.0/8.5 = 50.4 ≤ 72ε/η = 58.6 → No shear buckling check needed

[p126] Cross-Section Resistance

[p127] N_pl,Rd = 8550 × 355 / 10³ = 3035.2 kN; n = 1100/3035.2 = 0.362 M_pl,y,Rd = 1471×10³ × 355 / 10⁶ = 522.2 kNm M_N,y,Rd = 522.2 × (1−0.362)/(1−0.5×0.436) = 425.7 kNm

[p128] M_y,Ed/M_N,y,Rd = 146.1/425.7 = 0.343 → ADEQUATE ✓

[p129] Member Stability

[p130] Engineering interpretation: The mid-span restraint provides lateral and torsional restraint. Therefore: - L_cr,y = 6000 mm (no major-axis intermediate restraint) - L_cr,z = 3000 mm (minor-axis buckling length = half-span) - LTB segment length = 3000 mm

[p131] λ₁ = 93.9 × 0.814 = 76.4

[p132] λ̄_y = 6000/(185.4 × 76.4) = 0.424 → curve a (h/b > 1.2, t_f ≤ 40): χ_y = 0.947 λ̄_z = 3000/(41.2 × 76.4) = 0.953 → curve b: χ_z = 0.627

[p133] LTB (3000 mm segments): C₁ = 1.77, M_cr = 1419.7 kNm, λ̄_LT = 0.607 h/b = 2.39 > 2 → curve c, α_LT = 0.49; χ_LT = 0.882

[p134] Interaction (Annex B, Method 2): C_my,0 = 1 − 0.18 × 1100/16915 = 0.988; k_yy = 1.073; k_zy = 0.925

[p135] Eq 6.61: 1100/(0.947×3035.2) + 1.073×146.1/(0.882×522.2) = 0.383 + 0.340 = 0.723 ≤ 1.0 ✓

[p136] Eq 6.62: 1100/(0.627×3035.2) + 0.925×146.1/(0.882×522.2) = 0.578 + 0.294 = 0.872 ≤ 1.0 ✓

[p137] Conclusion

[p138] The 457 × 191 × 67 UKB is adequate as a beam-column with mid-span restraint. Eq 6.62 governs at 87.2% utilisation. The intermediate restraint significantly reduces the minor-axis buckling length and LTB segment length, making the member viable despite the 1100 kN compression.

[p139] 