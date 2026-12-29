[p1] I'll read through your document first, then work out the answer.

[p2] The 305 × 305 × 118 UKC in S355 is adequate. Buckling about the minor axis (z–z) governs. N_b,z,Rd = 3329 kN, which is more than N_Ed = 3200 kN, giving a utilisation of 0.96.

[p3] 1. Basis, route and interpretation

[p4] Codes: BS EN 1993-1-1:2005+A1:2014 with the UK National Annex. BS EN 1993-1-8 is used only to support the pinned-joint assumption. The check is at ULS using partial factors. N_Ed = 3200 kN is taken as the design value supplied.

[p5] Route: material → classification (5.5.2, Table 5.2) → cross-section resistance (6.2.4) → flexural buckling about y–y and z–z (6.3.1.1–6.3.1.3) → torsional / torsional-flexural buckling (6.3.1.4).

[p6] Checks not needed: bending, shear, N+M interaction (6.2.8–6.2.10, 6.3.3) and lateral-torsional buckling (6.3.2). The load is concentric with no moments or shear. I took "concentric" literally, so I added no nominal moments from beam reactions, which UK simple construction would otherwise include.

[p7] Restraint: the frame is braced (non-sway) and the column is pinned about both axes, so L_cr,y = L_cr,z = L = 5.0 m (factor 1.0, no credit for end fixity). There is no sway (P–Δ) effect. Bow imperfections and P–δ are covered by χ under the equivalent-member method (5.2.2(3)c).

[p8] Ends: assumed restrained against twist but free to warp, so L_cr,T = 5.0 m. I read "pinned" as nominally pinned joints (EN 1993-1-8, 5.2.2.2): they carry N_Ed without significant moment. The joints and base plate (EN 1993-1-8, 6.2.5 / 6.2.8) are not designed here because no details are given.

[p9] 2. Material and partial factors

[p10] The thickest element is t_f = 18.7 mm, so 16 < t ≤ 40 mm.

[p11] UK NA, NA.2.4 (on cl. 3.2.1(1)) takes f_y from the product standard, BS EN 10025-2 Table 7, rather than from Table 3.1. Under the UK NA's product-standard values, S355 drops from 355 to 345 N/mm² once thickness passes 16 mm (up to 40 mm), so f_y = R_eH = 345 N/mm².

[p12] E = 210 000 N/mm² and G = 81 000 N/mm² (3.2.6(1)).

[p13] UK NA, NA.2.15 (on cl. 6.1(1)B): UK practice sets γ_M0 and γ_M1 both to 1.0.

[p14] 3. Section properties

[p15] These are the SCI P363 "Blue Book" values for the BS 4-1:2005 profile, checked against stockist tables: h = 314.5 mm, b = 307.4 mm, t_w = 12.0 mm, t_f = 18.7 mm, r = 15.2 mm, d = 246.7 mm, A = 150 cm², I_y = 27 672 cm⁴, I_z = 9 059 cm⁴, i_y = 13.6 cm, i_z = 7.77 cm, I_w = 1.98 dm⁶, I_T = 161 cm⁴.

[p16] 4. Classification (5.5.2, Table 5.2)

[p17] ε = √(235/345) = 0.825

[p18] Flange outstand (Table 5.2, sheet 2): c_f = (307.4 − 12.0 − 2×15.2)/2 = 132.5 mm. c_f/t_f = 132.5/18.7 = 7.09 ≤ 9ε = 7.43 → Class 1

[p19] Web, internal part in compression (sheet 1): c_w = 314.5 − 2×18.7 − 2×15.2 = 246.7 mm. c_w/t_w = 246.7/12.0 = 20.6 ≤ 33ε = 27.2 → Class 1

[p20] The section is Class 1 (5.5.2(6)). The full gross area works, so Eqs 6.10 and 6.47 apply.

[p21] 5. Cross-section resistance (6.2.4)

[p22] N_c,Rd = A·f_y/γ_M0 = 15 000 × 345/1.0 = 5175 kN (Eq. 6.10)N_Ed/N_c,Rd = 3200/5175 = 0.62 ✓ (Eq. 6.9)

[p23] 6. Flexural buckling (6.3.1)

[p24] Buckling curves (Table 6.2): rolled I-section, h/b = 314.5/307.4 = 1.02 ≤ 1.2, t_f ≤ 100 mm, S355. This gives curve b (α = 0.34) for y–y and curve c (α = 0.49) for z–z. The α values come from Table 6.1.

[p25] λ₁ = π√(E/f_y) = π√(210 000/345) = 77.5 (= 93.9ε)

[p26] Equations used: λ̄ = (L_cr/i)/λ₁ (Eq. 6.50); Φ = 0.5[1 + α(λ̄ − 0.2) + λ̄²]; χ = 1/[Φ + √(Φ² − λ̄²)] ≤ 1.0 (Eq. 6.49); N_b,Rd = χ·A·f_y/γ_M1 (Eq. 6.47)

[p27] y–y axis

[p28] λ̄_y = (5000/136)/77.5 = 36.76/77.5 = 0.474

[p29] Φ_y = 0.5[1 + 0.34(0.474 − 0.2) + 0.474²] = 0.5[1 + 0.093 + 0.225] = 0.659

[p30] χ_y = 1/(0.659 + 0.458) = 0.8954

[p31] N_b,y,Rd = 0.8954 × 15 000 × 345 = 4634 kN → 3200/4634 = 0.69 ✓

[p32] z–z axis

[p33] λ̄_z = (5000/77.7)/77.5 = 64.35/77.5 = 0.830

[p34] Φ_z = 0.5[1 + 0.49(0.830 − 0.2) + 0.830²] = 0.5[1 + 0.309 + 0.689] = 0.999

[p35] χ_z = 1/(0.999 + 0.556) = 0.6432

[p36] N_b,z,Rd = 0.6432 × 15 000 × 345 = 3329 kN → 3200/3329 = 0.96 ✓ (governs)

[p37] Buckling can't be ignored (6.3.1.2(4)): λ̄ > 0.2 on both axes, and N_Ed/N_cr,z = 3200/7510 = 0.43 > 0.04. Here N_cr,z = π² × 210 000 × 9059×10⁴/5000² = 7510 kN, which also confirms λ̄_z = √(5175/7510) = 0.830.

[p38] 7. Torsional / torsional-flexural buckling (6.3.1.4)

[p39] The section is doubly symmetric, so the shear centre is at the centroid. The torsional-flexural mode therefore separates out, and only pure torsional buckling needs checking.

[p40] The elastic critical force is N_cr,T = (G·I_T + π²E·I_w/L_cr,T²)/i₀². This is the standard expression in NCCI SN001 and BS EN 1993-1-3 Eq. 6.33a.

[p41] i₀² = 136² + 77.7² = 24 533 mm²

[p42] G·I_T = 81 000 × 161×10⁴ = 1.304×10¹¹ N·mm²

[p43] π²E·I_w/L² = π² × 210 000 × 1.98×10¹²/5000² = 1.642×10¹¹ N·mm²

[p44] N_cr,T = 2.946×10¹¹/24 533 = 12 007 kN, well above N_cr,z

[p45] λ̄_T = √(5175/12 007) = 0.657 (Eq. 6.52). Using curve c (6.3.1.4(3)): Φ_T = 0.827, χ_T = 0.751, so N_b,T,Rd = 3889 kN → 0.82 ✓. This mode does not govern.

[p46] 8. Summary

[p47] 9. Conclusions

[p48] The column is adequate. Minor-axis flexural buckling governs, leaving about 4% reserve.

[p49] Yield strength: f_y = 345 N/mm² is the correct value. Using 355 N/mm² from Table 3.1 would overstate N_b,z,Rd by about 1.7% (3385 kN), which is unconservative.

[p50] Self-weight: if self-weight is extra to N_Ed, 1.35 × 5.8 kN = 7.8 kN at the base raises utilisation only to 0.964.

[p51] Section properties: British Steel's current data, produced to BS EN 10365:2017, give this size a 20.0 mm root radius, with I_y = 27 927 cm⁴, I_z = 9 061 cm⁴ and i_z = 7.73 cm. With those properties N_b,z,Rd is about 3315–3351 kN (utilisation 0.95–0.97), so the conclusion doesn't change.

[p52] Small reserve: extra effects, such as nominal moments from eccentric beam reactions, a higher load or a longer buckling length, would need a re-check under 6.3.3 and could need a heavier section.

[p53] I can format this as a doc that exports to Word or PDF if you need to submit it.


Table 1


Check | Reference | Resistance | Utilisation

Classification | 5.5.2, Table 5.2 | Class 1 | –

Cross-section | 6.2.4 | 5175 kN | 0.62

Flexural buckling y–y | 6.3.1 | 4634 kN | 0.69

Flexural buckling z–z | 6.3.1 | 3329 kN | 0.96 (governs)

Torsional buckling | 6.3.1.4 | 3889 kN | 0.82