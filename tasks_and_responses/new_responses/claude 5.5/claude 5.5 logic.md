[p1] Worked solutions: all 20 logic-level task prompts

[p2] Dec 10, 2026 · @hanmo

[p3] Summary

[p4] All 20 cases are verified to BS EN 1993-1-1, 1-5 and 1-8 with the UK National Annexes, using SCI P358 for the connections and NCCI SN001 and SN003 for the critical forces. Every member and joint is adequate as specified. Three cases carry a note: BC3 is at the limit (0.99); BM5 needs load-bearing stiffeners under its 1300 kN point load; and the CN5 cover plates are narrower than the standard P358 detail but satisfy the edge-distance rules. Utilisation is the design effect divided by the design resistance of the governing check.

[p5] Beams (BM1–BM5)

[p6] BM1 — 457 × 191 × 67 UKB in S275: deck-restrained floor beam

[p7] Result: adequate. Cross-section bending governs at 0.82 (M_c,Rd = 404.3 kNm against M_y,Ed = 330 kNm). Lateral–torsional buckling does not reduce the resistance because λ̄_LT = 0.15 ≤ 0.4.

[p8] Route and interpretation

[p9] Route: material → classification (5.5, Table 5.2) → shear (6.2.6) → bending (6.2.5) → bending–shear interaction (6.2.8) → lateral–torsional buckling (6.3.2). ULS, partial-factor method.

[p10] M_y,Ed = 330 kNm (mid-span) and V_z,Ed = 185 kN (supports) are used as supplied. They match a UDL of 8M/L² = 50.9 kN/m, which gives V = 183 kN.

[p11] Simply supported under UDL: peak moment and peak shear do not coincide (V ≈ 0 at mid-span, M = 0 at the supports).

[p12] The deck restrains the compression flange at 600 mm centres, so the LTB segment is 600 mm. The deck fixings are assumed adequate as restraints. The load enters through that deck, so it is not destabilising.

[p13] Not verifiable from the data: end connections and web bearing at the supports (BS EN 1993-1-8, BS EN 1993-1-5), and deflection (no SLS loads given).

[p14] Material and section

[p15] t_f = 12.7 mm ≤ 16 mm → f_y = 275 N/mm² (BS EN 10025-2 Table 7, required by UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm² (3.2.6). γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p16] Blue Book UKB properties: h = 453.4, b = 189.9, t_w = 8.5, t_f = 12.7, r = 10.2, d = 407.6 mm; A = 85.5 cm²; I_z = 1450 cm⁴; W_pl,y = 1470 cm³; I_w = 0.705 dm⁶; I_T = 37.1 cm⁴.

[p17] Classification (Table 5.2)

[p18] ε = √(235/275) = 0.924.

[p19] Flange outstand: c_f = (189.9 − 8.5 − 2 × 10.2)/2 = 80.5 mm; c_f/t_f = 80.5/12.7 = 6.34 ≤ 9ε = 8.32 → Class 1.

[p20] Web in bending: c_w/t_w = 407.6/8.5 = 48.0 ≤ 72ε = 66.6 → Class 1.

[p21] Section Class 1, so the plastic resistance applies.

[p22] Shear (6.2.6)

[p23] A_v = A − 2bt_f + (t_w + 2r)t_f = 8550 − 2 × 189.9 × 12.7 + (8.5 + 20.4) × 12.7 = 4094 mm². This exceeds ηh_wt_w = 1.0 × 428.0 × 8.5 = 3638 mm², with η = 1.0 from UK NA to BS EN 1993-1-5 NA.2.4 (6.2.6(3)a).

[p24] V_pl,Rd = A_v(f_y/√3)/γ_M0 = 4094 × 275/√3 = 649.9 kN (Eq. 6.18). V_Ed/V_pl,Rd = 185/649.9 = 0.28 ✓

[p25] Shear buckling: h_w/t_w = 428.0/8.5 = 50.4 ≤ 72ε/η = 66.6, so no check to BS EN 1993-1-5 is needed (Eq. 6.22).

[p26] Bending (6.2.5) and bending–shear interaction (6.2.8)

[p27] M_c,Rd = M_pl,Rd = W_pl,y f_y/γ_M0 = 1470 × 10³ × 275 = 404.3 kNm (Eq. 6.13). M_Ed/M_c,Rd = 330/404.3 = 0.82 ✓

[p28] V_Ed = 185 kN ≤ 0.5V_pl,Rd = 325.0 kN, so the moment resistance is not reduced (6.2.8(2)).

[p29] Lateral–torsional buckling (6.3.2)

[p30] M_cr for the 600 mm segment uses C1 = 1.0 (uniform moment, conservative), k = k_w = 1 and z_g = 0 (NCCI SN003): M_cr = C1(π²EI_z/L²)√(I_w/I_z + L²GI_T/(π²EI_z)).

[p31] π²EI_z/L² = π² × 210 000 × 1450 × 10⁴/600² = 83 480 kN; I_w/I_z = 48 621 mm²; L²GI_T/(π²EI_z) = 360 mm². So M_cr = 83 480 × √48 981 = 83 480 × 221.3 mm = 18 476 kNm.

[p32] λ̄_LT = √(W_pl,y f_y/M_cr) = √(404.25/18 476) = 0.148 ≤ λ̄_LT,0 = 0.4 (UK NA NA.2.17). LTB effects may be ignored (6.3.2.2(4)), so χ_LT = 1.0.

[p33] Check summary

[p34] Conclusion. The 457 × 191 × 67 UKB in S275 is adequate at ULS, with cross-section bending governing at 0.82. This depends on the deck acting as an effective restraint at 600 mm centres. Connections, web bearing and deflection still need the missing data.

[p35] BM2 — 533 × 210 × 92 UKB in S275: beam restrained at the supports only

[p36] Result: adequate, with a small margin. Lateral–torsional buckling over the full 6.0 m span governs at 0.95 (M_b,Rd = 379.2 kNm against M_y,Ed = 360 kNm).

[p37] Route and interpretation

[p38] Route: material → classification (Table 5.2) → shear (6.2.6) → bending (6.2.5) → bending–shear interaction (6.2.8) → lateral–torsional buckling by the rolled-section method (6.3.2.3) with UK NA parameters.

[p39] Lateral and torsional restraint at the supports only means fork supports: L_LT = 6.0 m, with k = k_w = 1.0 (no warping restraint).

[p40] The UDL is applied through a connection that does not move with the flange, so it is not destabilising: z_g = 0 in M_cr.

[p41] Moment distribution, as the task instructs: k_c = 0.94 from Table 6.6 (simply supported, UDL). M_cr uses C1 = 1/k_c² = 1.132, the inverse of the UK NA relation k_c = 1/√C1 (NA.2.18). C1 = 1.0 is not used, because 6.3.2.2(2) requires M_cr to reflect the real moment distribution.

[p42] M_y,Ed = 360 kNm and V_z,Ed = 240 kN match a UDL of 80 kN/m on 6.0 m. Peak moment and peak shear do not coincide.

[p43] Not verifiable from the data: end connections, web bearing at the supports and deflection.

[p44] Material and section

[p45] t_f = 15.6 mm ≤ 16 mm → f_y = 275 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p46] Blue Book UKB properties: h = 533.1, b = 209.3, t_w = 10.1, t_f = 15.6, r = 12.7, d = 476.5 mm; A = 117 cm²; I_z = 2390 cm⁴; W_pl,y = 2360 cm³; I_w = 1.60 dm⁶; I_T = 75.7 cm⁴.

[p47] Classification (Table 5.2)

[p48] ε = √(235/275) = 0.924.

[p49] Flange outstand: c_f = (209.3 − 10.1 − 2 × 12.7)/2 = 86.9 mm; c_f/t_f = 86.9/15.6 = 5.57 ≤ 9ε = 8.32 → Class 1.

[p50] Web in bending: c_w/t_w = 476.5/10.1 = 47.2 ≤ 72ε = 66.6 → Class 1. Section Class 1.

[p51] Shear (6.2.6)

[p52] A_v = 11 700 − 2 × 209.3 × 15.6 + (10.1 + 25.4) × 15.6 = 5724 mm² ≥ ηh_wt_w = 1.0 × 501.9 × 10.1 = 5069 mm² (6.2.6(3)a, η = 1.0).

[p53] V_pl,Rd = 5724 × 275/√3 = 908.8 kN (Eq. 6.18). V_Ed/V_pl,Rd = 240/908.8 = 0.26 ✓

[p54] h_w/t_w = 501.9/10.1 = 49.7 ≤ 72ε/η = 66.6, so no shear-buckling check (Eq. 6.22).

[p55] Bending (6.2.5) and bending–shear interaction (6.2.8)

[p56] M_c,Rd = W_pl,y f_y/γ_M0 = 2360 × 10³ × 275 = 649.0 kNm (Eq. 6.13). M_Ed/M_c,Rd = 360/649.0 = 0.55 ✓

[p57] V_Ed = 240 kN ≤ 0.5V_pl,Rd = 454.4 kN, so no reduction (6.2.8(2)).

[p58] Lateral–torsional buckling (6.3.2.2 and 6.3.2.3)

[p59] M_cr = C1(π²EI_z/L²)√(I_w/I_z + L²GI_T/(π²EI_z)), from NCCI SN003 with k = k_w = 1 and z_g = 0.

[p60] π²EI_z/L² = π² × 210 000 × 2390 × 10⁴/6000² = 1376.0 kN; I_w/I_z = 66 946 mm²; L²GI_T/(π²EI_z) = 44 562 mm²; √111 508 = 333.9 mm.

[p61] M_cr = 1.132 × 1376.0 × 0.3339 = 520.0 kNm.

[p62] λ̄_LT = √(W_pl,y f_y/M_cr) = √(649.0/520.0) = 1.117.

[p63] Buckling curve (UK NA NA.2.17): rolled I-section with h/b = 533.1/209.3 = 2.55, between 2.0 and 3.1 → curve c, α_LT = 0.49 (Table 6.3). λ̄_LT,0 = 0.4 and β = 0.75.

[p64] Φ_LT = 0.5[1 + α_LT(λ̄_LT − 0.4) + βλ̄_LT²] = 0.5[1 + 0.49 × 0.717 + 0.75 × 1.248] = 0.5[1 + 0.351 + 0.936] = 1.144.

[p65] χ_LT = 1/[Φ_LT + √(Φ_LT² − βλ̄_LT²)] = 1/[1.144 + √(1.308 − 0.936)] = 1/(1.144 + 0.610) = 0.570 (Eq. 6.57; also ≤ 1/λ̄_LT² = 0.801).

[p66] f = 1 − 0.5(1 − k_c)[1 − 2.0(λ̄_LT − 0.8)²] = 1 − 0.5 × 0.06 × [1 − 2 × 0.317²] = 0.976 (Eq. 6.58).

[p67] χ_LT,mod = χ_LT/f = 0.5702/0.9760 = 0.5842.

[p68] M_b,Rd = χ_LT,mod W_pl,y f_y/γ_M1 = 0.5842 × 649.0 = 379.2 kNm (Eq. 6.55). M_Ed/M_b,Rd = 360/379.2 = 0.95 ✓

[p69] Sensitivity of the LTB result

[p70] The full UK NA route (C1 = 1.127 from NCCI SN003, k_c = 1/√C1 = 0.942) gives M_cr = 517.8 kNm and M_b,Rd = 377.9 kNm, so the utilisation is still 0.95.

[p71] Using C1 = 1.0 in M_cr with k_c = 0.94 kept in f gives M_b,Rd = 352.0 kNm (utilisation 1.02). This ignores the real moment distribution, contrary to 6.3.2.2(2), but it shows how thin the margin is.

[p72] A destabilising load (z_g = +h/2, C2 = 0.454) would cut M_cr to 363.1 kNm and M_b,Rd to 300.5 kNm (utilisation 1.20). The stated non-destabilising load path is therefore essential.

[p73] Check summary

[p74] Conclusion. The 533 × 210 × 92 UKB in S275 is adequate, with LTB governing at 0.95 (about 5% reserve). The result relies on fork supports and on the load being non-destabilising. If either assumption changes, add intermediate lateral restraint or use a heavier section.

[p75] BM3 — 406 × 178 × 60 UKB in S355: beam restrained at the third points

[p76] Result: adequate. Lateral–torsional buckling of the central 2.67 m segment governs at 0.89 (M_b,Rd = 338.3 kNm against M_y,Ed = 300 kNm).

[p77] Route and interpretation

[p78] Route: material → classification (Table 5.2) → shear (6.2.6) → bending (6.2.5) → bending–shear interaction at the load points (6.2.8) → LTB of the central and end segments (6.3.2.3).

[p79] The secondary beams restrain the main beam laterally and torsionally at the third points. This gives three segments of L = 8000/3 = 2667 mm, with fork supports at the ends.

[p80] Central segment: uniform moment of 300 kNm, so C1 = 1.0 and k_c = 1.0 (Table 6.6). End segments: moment rises linearly from 0 to 300 kNm (ψ = 0), so C1 = 1.77 (NCCI SN003) and k_c = 1/(1.33 − 0.33ψ) = 0.752 (Table 6.6, equal to 1/√C1).

[p81] The point loads act at the restraints, so no load acts within a segment and load height does not affect M_cr.

[p82] M_y,Ed = 112.5 × 2.667 = 300 kNm, which matches the supplied values; no self-weight is added beyond them. Shear is 112.5 kN in the end segments and zero in the central segment.

[p83] Not verifiable from the data: the secondary-beam and support connections (BS EN 1993-1-8) and deflection.

[p84] Material and section

[p85] t_f = 12.8 mm ≤ 16 mm → f_y = 355 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p86] Blue Book UKB properties: h = 406.4, b = 177.9, t_w = 7.9, t_f = 12.8, r = 10.2, d = 360.4 mm; A = 76.5 cm²; I_z = 1200 cm⁴; W_pl,y = 1200 cm³; I_w = 0.466 dm⁶; I_T = 33.3 cm⁴.

[p87] Classification (Table 5.2)

[p88] ε = √(235/355) = 0.814.

[p89] Flange outstand: c_f = (177.9 − 7.9 − 2 × 10.2)/2 = 74.8 mm; c_f/t_f = 74.8/12.8 = 5.84 ≤ 9ε = 7.32 → Class 1.

[p90] Web in bending: c_w/t_w = 360.4/7.9 = 45.6 ≤ 72ε = 58.6 → Class 1. Section Class 1.

[p91] Shear (6.2.6)

[p92] A_v = 7650 − 2 × 177.9 × 12.8 + (7.9 + 20.4) × 12.8 = 3458 mm² ≥ ηh_wt_w = 1.0 × 380.8 × 7.9 = 3008 mm² (6.2.6(3)a).

[p93] V_pl,Rd = 3458 × 355/√3 = 708.7 kN (Eq. 6.18). V_Ed/V_pl,Rd = 112.5/708.7 = 0.16 ✓

[p94] h_w/t_w = 380.8/7.9 = 48.2 ≤ 72ε/η = 58.6, so no shear-buckling check (Eq. 6.22).

[p95] Bending (6.2.5) and bending–shear interaction (6.2.8)

[p96] M_c,Rd = W_pl,y f_y/γ_M0 = 1200 × 10³ × 355 = 426.0 kNm (Eq. 6.13). M_Ed/M_c,Rd = 300/426.0 = 0.70 ✓

[p97] At the load points V_Ed = 112.5 kN ≤ 0.5V_pl,Rd = 354.4 kN, so no reduction (6.2.8(2)).

[p98] LTB of the central segment (6.3.2.2 and 6.3.2.3)

[p99] M_cr = C1(π²EI_z/L²)√(I_w/I_z + L²GI_T/(π²EI_z)) (NCCI SN003, k = k_w = 1).

[p100] π²EI_z/L² = π² × 210 000 × 1200 × 10⁴/2667² = 3497.5 kN; I_w/I_z = 38 833 mm²; L²GI_T/(π²EI_z) = 7712 mm²; √46 545 = 215.7 mm.

[p101] M_cr = 1.0 × 3497.5 × 0.2157 = 754.6 kNm; λ̄_LT = √(426.0/754.6) = 0.751.

[p102] Buckling curve (UK NA NA.2.17): h/b = 406.4/177.9 = 2.28, between 2.0 and 3.1 → curve c, α_LT = 0.49 (Table 6.3); λ̄_LT,0 = 0.4, β = 0.75.

[p103] Φ_LT = 0.5[1 + 0.49 × (0.751 − 0.4) + 0.75 × 0.751²] = 0.5[1 + 0.172 + 0.423] = 0.798.

[p104] χ_LT = 1/[0.798 + √(0.798² − 0.75 × 0.751²)] = 1/(0.798 + 0.462) = 0.7941 (Eq. 6.57). With k_c = 1.0, f = 1.0, so χ_LT,mod = 0.7941 (Eq. 6.58).

[p105] M_b,Rd = 0.7941 × 426.0 = 338.3 kNm (Eq. 6.55). M_Ed/M_b,Rd = 300/338.3 = 0.89 ✓

[p106] LTB of the end segments

[p107] M_cr = 1.77 × 754.6 = 1335.6 kNm (same length, C1 = 1.77); λ̄_LT = √(426.0/1335.6) = 0.565.

[p108] Φ_LT = 0.5[1 + 0.49 × 0.165 + 0.75 × 0.319] = 0.660; χ_LT = 0.906.

[p109] f = 1 − 0.5 × (1 − 0.752) × [1 − 2.0 × (0.565 − 0.8)²] = 0.890; χ_LT/f = 1.019, capped at 1.0 (Eq. 6.58).

[p110] M_b,Rd = 1.0 × 426.0 = 426.0 kNm; 300/426.0 = 0.70 ✓ (the end segments do not govern).

[p111] Check summary

[p112] Conclusion. The 406 × 178 × 60 UKB in S355 is adequate. The central segment under uniform moment governs at 0.89, because it gets no benefit from moment gradient (C1 = k_c = 1.0). The result relies on the secondary beams acting as effective lateral and torsional restraints.

[p113] BM4 — 305 × 305 × 97 UKC in S275: edge beam in biaxial bending

[p114] Result: adequate. The member interaction check, Eq. 6.62, governs at 0.82. Lateral–torsional buckling reduces the major-axis resistance to M_b,Rd = 413.7 kNm.

[p115] Route and interpretation

[p116] Route: material → classification → shear about both axes (6.2.6) → bending about both axes (6.2.5) → biaxial cross-section check (6.2.9.1) → LTB (6.3.2.3) → member interaction for bending and LTB (6.3.3, Annex B).

[p117] Restraint at the ends only means fork supports and L_LT = 5.0 m, with no intermediate restraint for either load.

[p118] Both actions come from UDLs on a simple span. The peak moments M_y,Ed = 250 kNm and M_z,Ed = 45 kNm therefore act together at mid-span, and the peak shears act at the supports where M = 0.

[p119] Load height is not stated. The base case takes the vertical load as not destabilising (z_g = 0); a destabilising case is checked below as a sensitivity. Both loads are assumed to act through the shear centre, so no torsion is applied.

[p120] With no NA-specific instruction here, C1 = 1.127 for a UDL comes from NCCI SN003, and k_c = 1/√C1 = 0.942 follows UK NA NA.2.18.

[p121] N_Ed = 0. Not verifiable from the data: connections, cladding brackets and deflection.

[p122] Material and section

[p123] t_f = 15.4 mm ≤ 16 mm → f_y = 275 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p124] Blue Book UKC properties: h = 307.9, b = 305.3, t_w = 9.9, t_f = 15.4, r = 15.2, d = 246.7 mm; A = 123 cm²; I_z = 7310 cm⁴; i_z = 7.69 cm; W_pl,y = 1590 cm³; W_pl,z = 726 cm³; I_w = 1.56 dm⁶; I_T = 91.2 cm⁴.

[p125] Classification (Table 5.2)

[p126] ε = √(235/275) = 0.924.

[p127] Flange outstand: c_f = (305.3 − 9.9 − 2 × 15.2)/2 = 132.5 mm; c_f/t_f = 132.5/15.4 = 8.60. This exceeds 9ε = 8.32 but is within 10ε = 9.24 → Class 2. Under minor-axis bending the compression outstand is fully in compression in the plastic state, so the same limits apply.

[p128] Web in bending: c_w/t_w = 246.7/9.9 = 24.9 ≤ 72ε = 66.6 → Class 1.

[p129] Section Class 2: plastic moment resistances apply about both axes (Eq. 6.13).

[p130] Shear (6.2.6)

[p131] z direction: A_v,z = 12 300 − 2 × 305.3 × 15.4 + (9.9 + 30.4) × 15.4 = 3517 mm² ≥ ηh_wt_w = 1.0 × 277.1 × 9.9 = 2743 mm². V_pl,z,Rd = 3517 × 275/√3 = 558.5 kN; 200/558.5 = 0.36 ✓

[p132] y direction: 6.2.6(3) gives no rule for a rolled I-section loaded parallel to its flanges. A_v,y = 2bt_f = 2 × 305.3 × 15.4 = 9403 mm² is used (flanges only, conservative against A − h_wt_w = 9557 mm² from case (e)). V_pl,y,Rd = 9403 × 275/√3 = 1493.0 kN; 36/1493.0 = 0.02 ✓

[p133] h_w/t_w = 277.1/9.9 = 28.0 ≤ 72ε/η = 66.6, so no shear-buckling check. Both shears are below half their resistances, so the moment resistances are not reduced (6.2.8(2)).

[p134] Bending about each axis (6.2.5)

[p135] M_pl,y,Rd = 1590 × 10³ × 275 = 437.3 kNm; 250/437.3 = 0.57 ✓

[p136] M_pl,z,Rd = 726 × 10³ × 275 = 199.7 kNm; 45/199.7 = 0.23 ✓

[p137] Biaxial cross-section check (6.2.9.1(6), Eq. 6.41)

[p138] For I-sections α = 2 and β = 5n ≥ 1. With n = N_Ed/N_pl,Rd = 0, β = 1 and M_N,Rd = M_pl,Rd.

[p139] (250/437.3)² + (45/199.7)¹ = 0.327 + 0.225 = 0.55 ≤ 1.0 ✓ (the linear sum of Eq. 6.2 gives 0.80, also acceptable).

[p140] Lateral–torsional buckling (6.3.2.2 and 6.3.2.3)

[p141] M_cr = C1(π²EI_z/L²)√(I_w/I_z + L²GI_T/(π²EI_z)), with k = k_w = 1 and z_g = 0 (NCCI SN003).

[p142] π²EI_z/L² = π² × 210 000 × 7310 × 10⁴/5000² = 6060.3 kN; I_w/I_z = 21 341 mm²; L²GI_T/(π²EI_z) = 12 189 mm²; √33 530 = 183.1 mm.

[p143] M_cr = 1.127 × 6060.3 × 0.1831 = 1250.7 kNm; λ̄_LT = √(437.25/1250.7) = 0.591.

[p144] Buckling curve (UK NA NA.2.17): h/b = 307.9/305.3 = 1.01 ≤ 2.0 → curve b, α_LT = 0.34 (Table 6.3); λ̄_LT,0 = 0.4, β = 0.75.

[p145] Φ_LT = 0.5[1 + 0.34 × (0.591 − 0.4) + 0.75 × 0.591²] = 0.5[1 + 0.065 + 0.262] = 0.664.

[p146] χ_LT = 1/[0.664 + √(0.664² − 0.262)] = 1/(0.664 + 0.422) = 0.921 (Eq. 6.57).

[p147] f = 1 − 0.5 × (1 − 0.942) × [1 − 2.0 × (0.591 − 0.8)²] = 0.9735; χ_LT,mod = 0.9211/0.9735 = 0.9461 (Eq. 6.58).

[p148] M_b,Rd = 0.9461 × 437.25 = 413.7 kNm (Eq. 6.55). On its own, M_y,Ed/M_b,Rd = 250/413.7 = 0.60.

[p149] Member interaction (6.3.3, Annex B)

[p150] The UK NA allows Annex A or Annex B for doubly symmetric sections; Annex B (Method 2) is used.

[p151] Equivalent uniform moment factors (Table B.3): for a UDL on a simple span, α_h = M_h/M_s = 0, so C_my = C_mz = C_mLT = 0.95 + 0.05α_h = 0.95.

[p152] Interaction factors for a Class 2 member susceptible to torsional deformation, with n_y = n_z = 0 (Tables B.1 and B.2): k_yy = C_my = 0.95; k_zz = C_mz = 0.95; k_yz = 0.6k_zz = 0.57. With λ̄_z = (5000/76.9)/86.8 = 0.749 ≥ 0.4, k_zy = 1 − 0.1λ̄_z n_z/(C_mLT − 0.25) = 1.0. Here λ₁ = 93.9ε = 86.8.

[p153] Eq. 6.61: 0.95 × 250/413.7 + 0.57 × 45/199.7 = 0.574 + 0.128 = 0.70 ✓

[p154] Eq. 6.62: 1.0 × 250/413.7 + 0.95 × 45/199.7 = 0.604 + 0.214 = 0.82 ✓ (governs)

[p155] Sensitivity: destabilising vertical load

[p156] With the vertical load on the top flange free to move laterally (z_g = +h/2 = 154 mm, C2 = 0.454), M_cr = 861.3 kNm, λ̄_LT = 0.713 and M_b,Rd = 388.6 kNm.

[p157] Eq. 6.62 then gives 0.86, so the beam is still adequate.

[p158] Check summary

[p159] Conclusion. The 305 × 305 × 97 UKC in S275 is adequate under the stated biaxial loading, with Eq. 6.62 governing at 0.82 (0.86 if the vertical load is destabilising). Note that the flanges are Class 2, not Class 1, in S275. Plastic resistance is still available, but plastic global analysis would not be.

[p160] BM5 — 610 × 229 × 125 UKB in S275: short-span transfer beam under high shear

[p161] Result: adequate for the BS EN 1993-1-1 checks. Bending with high shear at the load point governs at 0.85 (M_y,V,Rd = 860.7 kNm against M_y,Ed = 731 kNm). An unstiffened web cannot carry the 1300 kN point load as a patch load, so stiffeners are needed unless the load enters through the web.

[p162] Route and interpretation

[p163] Route: material → classification → shear (6.2.6) → bending (6.2.5) → bending–shear interaction at the load point (6.2.8) → LTB of the two segments (6.3.2) → note on the transverse force (BS EN 1993-1-5, outside the stated scope).

[p164] Statics confirm the supplied values: R_left = 1300 × 2.25/3.0 = 975 kN, R_right = 325 kN, M = 975 × 0.75 = 731.25 kNm.

[p165] The short shear span carries V = 975 kN all the way to the load point. Maximum moment and high shear therefore coexist there, so the 6.2.8 interaction is a key check.

[p166] Restraints at both supports and at the load point give two LTB segments: 0.75 m and 2.25 m. Each has moment varying linearly from 731 kNm to zero (ψ = 0), so C1 = 1.77 (NCCI SN003) and k_c = 0.752 (Table 6.6, equal to 1/√C1). The load acts at a restraint, so load height does not matter.

[p167] Not verifiable from the data: how the 1300 kN load is introduced (bearing length or web connection), the connections, and deflection.

[p168] Material and section

[p169] t_f = 19.6 mm, between 16 and 40 mm → f_y = 265 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). The flange value is used for the whole section, which is conservative for the 11.9 mm web. E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p170] Blue Book UKB properties: h = 612.2, b = 229.0, t_w = 11.9, t_f = 19.6, r = 12.7, d = 547.6 mm; A = 159 cm²; I_z = 3930 cm⁴; W_pl,y = 3680 cm³; I_w = 3.45 dm⁶; I_T = 154 cm⁴.

[p171] Classification (Table 5.2)

[p172] ε = √(235/265) = 0.942.

[p173] Flange outstand: c_f = (229.0 − 11.9 − 2 × 12.7)/2 = 95.85 mm; c_f/t_f = 95.85/19.6 = 4.89 ≤ 9ε = 8.48 → Class 1.

[p174] Web in bending: c_w/t_w = 547.6/11.9 = 46.0 ≤ 72ε = 67.8 → Class 1. Section Class 1.

[p175] Shear (6.2.6)

[p176] A_v = 15 900 − 2 × 229.0 × 19.6 + (11.9 + 25.4) × 19.6 = 7654 mm² ≥ ηh_wt_w = 1.0 × 573.0 × 11.9 = 6819 mm² (6.2.6(3)a).

[p177] V_pl,Rd = 7654 × 265/√3 = 1171.1 kN (Eq. 6.18). V_Ed/V_pl,Rd = 975/1171.1 = 0.83 ✓

[p178] h_w/t_w = 573.0/11.9 = 48.2 ≤ 72ε/η = 67.8, so no shear-buckling check (Eq. 6.22).

[p179] Bending (6.2.5) and bending–shear interaction (6.2.8)

[p180] M_c,Rd = W_pl,y f_y/γ_M0 = 3680 × 10³ × 265 = 975.2 kNm (Eq. 6.13). Without shear, 731/975.2 = 0.75.

[p181] V_Ed = 975 kN > 0.5V_pl,Rd = 585.5 kN, so the moment resistance must be reduced (6.2.8(3)).

[p182] ρ = (2V_Ed/V_pl,Rd − 1)² = (2 × 975/1171.1 − 1)² = 0.665² = 0.442.

[p183] A_w = h_wt_w = 573.0 × 11.9 = 6819 mm²; ρA_w²/(4t_w) = 0.442 × 6819²/(4 × 11.9) = 432 109 mm³.

[p184] M_y,V,Rd = [W_pl,y − ρA_w²/(4t_w)]f_y/γ_M0 = (3 680 000 − 432 109) × 265 = 860.7 kNm ≤ M_c,Rd (Eq. 6.30). M_Ed/M_y,V,Rd = 731/860.7 = 0.85 ✓ (governs)

[p185] On the long-span side V_Ed = 325 kN ≤ 585.5 kN, so no reduction applies there.

[p186] Lateral–torsional buckling (6.3.2.2)

[p187] Long segment, L = 2250 mm: π²EI_z/L² = π² × 210 000 × 3930 × 10⁴/2250² = 16 089.6 kN; I_w/I_z = 87 786 mm²; L²GI_T/(π²EI_z) = 7753 mm²; √95 539 = 309.1 mm.

[p188] M_cr = 1.77 × 16 089.6 × 0.3091 = 8803 kNm; λ̄_LT = √(975.2/8803) = 0.333 ≤ λ̄_LT,0 = 0.4 (UK NA NA.2.17), and M_Ed/M_cr = 0.083 ≤ 0.4² = 0.16. LTB may be ignored (6.3.2.2(4)).

[p189] Short segment, L = 750 mm: M_cr = 76 313 kNm and λ̄_LT = 0.113, so it is not critical either.

[p190] Transverse force at the load point (indicative, BS EN 1993-1-5 Section 6)

[p191] Load through the flange with no stiffeners (type (a), k_F = 6): F_cr = 0.9k_F E t_w³/h_w = 0.9 × 6 × 210 000 × 11.9³/573.0 = 3335 kN.

[p192] m₁ = b_f/t_w = 19.24 and m₂ = 0.02(h_w/t_f)² = 17.09. With zero stiff bearing (s_s = 0): l_y = 2t_f(1 + √(m₁ + m₂)) = 275.5 mm, λ̄_F = 0.510, χ_F = 0.980, so F_Rd = 265 × 0.980 × 275.5 × 11.9 = 851 kN < 1300 kN.

[p193] The unstiffened web would need s_s ≥ about 367 mm to reach 1300 kN. Full-depth load-bearing stiffeners should be provided at the load point (BS EN 1993-1-5, 9.4) unless the load is delivered into the web by a connection. A similar check applies at the left support, where the reaction is 975 kN.

[p194] Check summary

[p195] Conclusion. Under BS EN 1993-1-1 the 610 × 229 × 125 UKB in S275 is adequate, governed by the bending–shear interaction at the load point at 0.85. The high shear also uses 83% of the plastic shear resistance. Load-bearing stiffeners at the load point (and the left support) should be specified unless the load path into the web is confirmed.

[p196] Columns (CO1–CO5)

[p197] CO1 — 305 × 305 × 118 UKC in S355: pin-ended column

[p198] Result: adequate. Minor-axis flexural buckling governs at 0.96 (N_b,z,Rd = 3329 kN against N_Ed = 3200 kN).

[p199] Route and interpretation

[p200] Route: material → classification in compression (Table 5.2) → cross-section resistance (6.2.4) → flexural buckling about y–y and z–z (6.3.1) → torsional buckling (6.3.1.4).

[p201] Pin-ended about both axes, not part of a sway frame and with no intermediate restraint: L_cr,y = L_cr,z = 5.0 m (factor 1.0, no credit for end fixity). Bow imperfections and P–δ are covered by χ (equivalent-member method, 5.2.2(3)c).

[p202] The ends are assumed to prevent twist and allow warping, so L_cr,T = 5.0 m. "Pinned" is read as nominally pinned joints (BS EN 1993-1-8, 5.2.2.2).

[p203] The load is concentric with no moments; N_Ed is taken as including self-weight (sensitivity below). Not verifiable from the data: the end connections and base plate (BS EN 1993-1-8, 6.2.5 and 6.2.8).

[p204] Material and section

[p205] t_f = 18.7 mm, between 16 and 40 mm → f_y = 345 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4), not 355 N/mm² from Table 3.1. E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p206] Blue Book UKC properties: h = 314.5, b = 307.4, t_w = 12.0, t_f = 18.7, r = 15.2, d = 246.7 mm; A = 150 cm²; i_y = 13.6 cm; i_z = 7.77 cm; I_z = 9060 cm⁴; I_w = 1.98 dm⁶; I_T = 161 cm⁴.

[p207] Classification (Table 5.2)

[p208] ε = √(235/345) = 0.825.

[p209] Flange outstand: c_f = (307.4 − 12.0 − 2 × 15.2)/2 = 132.5 mm; c_f/t_f = 132.5/18.7 = 7.09 ≤ 9ε = 7.43 → Class 1.

[p210] Web in compression: c_w/t_w = 246.7/12.0 = 20.6 ≤ 33ε = 27.2 → Class 1. Section Class 1, so the gross area is fully effective.

[p211] Cross-section resistance (6.2.4)

[p212] N_c,Rd = Af_y/γ_M0 = 15 000 × 345 = 5175 kN (Eq. 6.10). N_Ed/N_c,Rd = 3200/5175 = 0.62 ✓

[p213] Flexural buckling (6.3.1)

[p214] Buckling curves (Table 6.2): rolled I-section with h/b = 314.5/307.4 = 1.02 ≤ 1.2 and t_f ≤ 100 mm → y–y curve b (α = 0.34), z–z curve c (α = 0.49). λ₁ = π√(210 000/345) = 77.5, with Eqs 6.47, 6.49 and 6.50.

[p215] y–y: λ̄_y = (5000/136)/77.51 = 36.76/77.51 = 0.474; Φ_y = 0.5[1 + 0.34 × 0.274 + 0.225] = 0.659; χ_y = 1/(0.659 + 0.458) = 0.8954; N_b,y,Rd = 0.8954 × 5175 = 4634 kN; 3200/4634 = 0.69 ✓

[p216] z–z: λ̄_z = (5000/77.7)/77.51 = 64.35/77.51 = 0.830; Φ_z = 0.5[1 + 0.49 × 0.630 + 0.689] = 0.999; χ_z = 1/(0.999 + 0.556) = 0.6432; N_b,z,Rd = 0.6432 × 5175 = 3329 kN; 3200/3329 = 0.96 ✓ (governs)

[p217] Buckling cannot be ignored: λ̄ > 0.2 and N_Ed/N_cr,z = 3200/7511 = 0.43 > 0.04 (6.3.1.2(4)). N_cr,z = π² × 210 000 × 9060 × 10⁴/5000² = 7511 kN, which also confirms λ̄_z = √(5175/7511) = 0.830.

[p218] Torsional buckling (6.3.1.4)

[p219] i₀² = 136² + 77.7² = 24 533 mm²; GI_T = 81 000 × 161 × 10⁴ = 1.304 × 10¹¹ N mm²; π²EI_w/L² = π² × 210 000 × 1.98 × 10¹²/5000² = 1.642 × 10¹¹ N mm².

[p220] N_cr,T = 2.946 × 10¹¹/24 533 = 12 007 kN, above N_cr,z (NCCI SN001).

[p221] λ̄_T = √(5175/12 007) = 0.657 (Eq. 6.52). With curve c (6.3.1.4(3)): Φ_T = 0.827, χ_T = 0.751 and N_b,T,Rd = 3889 kN (0.82). Torsional buckling does not govern.

[p222] Sensitivities

[p223] Self-weight, if additional to N_Ed: 1.35 × 117.9 × 9.81 × 5.0/1000 = 7.8 kN at the base, giving 3208/3329 = 0.96.

[p224] Using f_y = 355 N/mm² from Table 3.1 would overstate N_b,z,Rd by about 1.7% (3385 kN), which is unconservative.

[p225] British Steel data to BS EN 10365:2017 give this size with r = 20.0 mm, A = 152.0 cm² and i_z = 7.73 cm. These give N_b,z,Rd = 3359 kN (0.95), so the conclusion is unchanged.

[p226] Check summary

[p227] Conclusion. The 305 × 305 × 118 UKC in S355 is adequate, with minor-axis flexural buckling governing at 0.96 (about 4% reserve). Any extra actions, such as nominal moments from eccentric beam reactions, a higher load or a longer buckling length, would need a re-check under 6.3.3.

[p228] CO2 — 254 × 254 × 89 UKC in S275: column with a mid-height minor-axis tie

[p229] Result: adequate. Torsional buckling over the full 7.0 m governs at 0.81 (N_b,T,Rd = 2229.0 kN against N_Ed = 1800 kN). The tie halves the minor-axis buckling length but gives nothing against twist.

[p230] Route and interpretation

[p231] Route: material → classification in compression (Table 5.2) → cross-section resistance (6.2.4) → flexural buckling about y–y and z–z (6.3.1.1–6.3.1.3) → torsional buckling (6.3.1.4).

[p232] Pinned at both ends in both planes, in a braced arrangement: L_cr,y = 7.0 m.

[p233] The tie prevents minor-axis displacement at mid-height, so L_cr,z = 3.5 m. It provides no torsional restraint, so the torsional buckling length is the full L_cr,T = 7.0 m. The ends are assumed to prevent twist and allow warping.

[p234] The section is doubly symmetric, so the torsional–flexural mode uncouples and N_cr,TF = N_cr,T.

[p235] The load is concentric, with no moments or shear. Not verifiable from the data: the tie's strength and stiffness as a restraint, and the end connections (BS EN 1993-1-8).

[p236] Material and section

[p237] t_f = 17.3 mm, between 16 and 40 mm → f_y = 265 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p238] Blue Book UKC properties: h = 260.3, b = 256.3, t_w = 10.3, t_f = 17.3, r = 12.7, d = 200.3 mm; A = 113 cm²; i_y = 11.2 cm; i_z = 6.55 cm; I_z = 4860 cm⁴; I_w = 0.717 dm⁶; I_T = 102 cm⁴.

[p239] Classification (Table 5.2)

[p240] ε = √(235/265) = 0.942.

[p241] Flange outstand: c_f = (256.3 − 10.3 − 2 × 12.7)/2 = 110.3 mm; c_f/t_f = 110.3/17.3 = 6.38 ≤ 9ε = 8.48 → Class 1.

[p242] Web in compression: c_w/t_w = 200.3/10.3 = 19.4 ≤ 33ε = 31.1 → Class 1. Section Class 1, so the gross area is fully effective.

[p243] Cross-section resistance (6.2.4)

[p244] N_c,Rd = A f_y/γ_M0 = 11 300 × 265 = 2994.5 kN (Eq. 6.10). N_Ed/N_c,Rd = 1800/2994.5 = 0.60 ✓

[p245] Flexural buckling (6.3.1)

[p246] Buckling curves (Table 6.2): rolled I-section with h/b = 260.3/256.3 = 1.02 ≤ 1.2 and t_f ≤ 100 mm → y–y curve b (α = 0.34), z–z curve c (α = 0.49), from Table 6.1.

[p247] λ₁ = π√(E/f_y) = π√(210 000/265) = 88.4. Then λ̄ = (L_cr/i)/λ₁ (Eq. 6.50), Φ = 0.5[1 + α(λ̄ − 0.2) + λ̄²], χ = 1/[Φ + √(Φ² − λ̄²)] (Eq. 6.49) and N_b,Rd = χAf_y/γ_M1 (Eq. 6.47).

[p248] y–y: λ̄_y = (7000/112)/88.4 = 62.50/88.44 = 0.707; Φ_y = 0.5[1 + 0.34 × 0.507 + 0.499] = 0.836; χ_y = 1/(0.836 + 0.446) = 0.7799; N_b,y,Rd = 0.7799 × 2994.5 = 2335.4 kN; 1800/2335.4 = 0.77 ✓

[p249] z–z: λ̄_z = (3500/65.5)/88.4 = 53.44/88.44 = 0.604; Φ_z = 0.5[1 + 0.49 × 0.404 + 0.365] = 0.782; χ_z = 1/(0.782 + 0.496) = 0.7829; N_b,z,Rd = 0.7829 × 2994.5 = 2344.3 kN; 1800/2344.3 = 0.77 ✓

[p250] Torsional buckling (6.3.1.4)

[p251] N_cr,T = (GI_T + π²EI_w/L_cr,T²)/i₀², the classical expression in NCCI SN001 (also BS EN 1993-1-3 Eq. 6.33a). Here i₀² = i_y² + i_z² = 112² + 65.5² = 16 834 mm².

[p252] GI_T = 81 000 × 102 × 10⁴ = 8.262 × 10¹⁰ N mm²; π²EI_w/L² = π² × 210 000 × 0.717 × 10¹²/7000² = 3.033 × 10¹⁰ N mm².

[p253] N_cr,T = 1.1295 × 10¹¹/16 834 = 6709 kN. This is below N_cr,z = π²EI_z/3500² = 8223 kN, so twisting is the weaker mode once the tie is in place.

[p254] λ̄_T = √(Af_y/N_cr,T) = √(2994.5/6709) = 0.668 (Eq. 6.52). Using the z-axis curve c (6.3.1.4(3)): Φ_T = 0.5[1 + 0.49 × 0.468 + 0.446] = 0.838; χ_T = 1/(0.838 + 0.506) = 0.7444.

[p255] N_b,T,Rd = 0.7444 × 2994.5 = 2229.0 kN; 1800/2229.0 = 0.81 ✓ (governs)

[p256] Check summary

[p257] Conclusion. The 254 × 254 × 89 UKC in S275 is adequate at 0.81, governed by torsional buckling over the untied 7.0 m. If the tie also prevented twist (L_cr,T = 3.5 m), N_cr,T would rise to 12 114 kN and major-axis flexure (0.77) would govern. The tie and its connections must be designed as an effective lateral restraint.

[p258] CO3 — 203 × 203 × 60 UKC in S355: fixed-base, pinned-top column

[p259] Result: adequate. Minor-axis flexural buckling governs at 0.85 (N_b,z,Rd = 1523.9 kN against N_Ed = 1300 kN).

[p260] Route and interpretation

[p261] Route: material → classification in compression (Table 5.2) → cross-section resistance (6.2.4) → flexural buckling about y–y and z–z (6.3.1) → torsional buckling (6.3.1.4).

[p262] Non-sway, fixed at the base and pinned at the top about both axes. As the task specifies, L_cr = 0.85L = 0.85 × 4.5 = 3.825 m about both axes. This is longer than the theoretical 0.7L for a fixed–pinned strut, which allows for a base that is not perfectly rigid.

[p263] Torsion: both ends are assumed to prevent twist, and warping restraint at the base is not relied on, so L_cr,T = L = 4.5 m (conservative).

[p264] The load is concentric. Not verifiable from the data: the base plate and holding-down detail that must deliver the assumed fixity (BS EN 1993-1-8, 6.2.8), and the top connection.

[p265] Material and section

[p266] t_f = 14.2 mm ≤ 16 mm → f_y = 355 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p267] Blue Book UKC properties: h = 209.6, b = 205.8, t_w = 9.4, t_f = 14.2, r = 10.2, d = 160.8 mm; A = 76.4 cm²; i_y = 8.96 cm; i_z = 5.20 cm; I_z = 2060 cm⁴; I_w = 0.197 dm⁶; I_T = 47.2 cm⁴.

[p268] Classification (Table 5.2)

[p269] ε = √(235/355) = 0.814.

[p270] Flange outstand: c_f = (205.8 − 9.4 − 2 × 10.2)/2 = 88.0 mm; c_f/t_f = 88.0/14.2 = 6.20 ≤ 9ε = 7.32 → Class 1.

[p271] Web in compression: c_w/t_w = 160.8/9.4 = 17.1 ≤ 33ε = 26.8 → Class 1. Section Class 1.

[p272] Cross-section resistance (6.2.4)

[p273] N_c,Rd = Af_y/γ_M0 = 7640 × 355 = 2712.2 kN (Eq. 6.10). N_Ed/N_c,Rd = 1300/2712.2 = 0.48 ✓

[p274] Flexural buckling (6.3.1)

[p275] Buckling curves (Table 6.2): rolled I-section with h/b = 209.6/205.8 = 1.02 ≤ 1.2 and t_f ≤ 100 mm → y–y curve b (α = 0.34), z–z curve c (α = 0.49).

[p276] λ₁ = π√(210 000/355) = 76.4. The equations are those of Eqs 6.47, 6.49 and 6.50.

[p277] y–y: λ̄_y = (3825/89.6)/76.41 = 42.69/76.41 = 0.559; Φ_y = 0.5[1 + 0.34 × 0.359 + 0.312] = 0.717; χ_y = 1/(0.717 + 0.450) = 0.8573; N_b,y,Rd = 0.8573 × 2712.2 = 2325.0 kN; 1300/2325.0 = 0.56 ✓

[p278] z–z: λ̄_z = (3825/52.0)/76.41 = 73.56/76.41 = 0.963; Φ_z = 0.5[1 + 0.49 × 0.763 + 0.927] = 1.150; χ_z = 1/(1.150 + 0.630) = 0.5619; N_b,z,Rd = 0.5619 × 2712.2 = 1523.9 kN; 1300/1523.9 = 0.85 ✓ (governs)

[p279] Buckling cannot be ignored: λ̄ > 0.2 and N_Ed/N_cr,z = 1300/2918 = 0.45 > 0.04 (6.3.1.2(4)).

[p280] Torsional buckling (6.3.1.4)

[p281] i₀² = 89.6² + 52.0² = 10 732 mm²; GI_T = 81 000 × 47.2 × 10⁴ = 3.823 × 10¹⁰ N mm²; π²EI_w/L_cr,T² = π² × 210 000 × 0.197 × 10¹²/4500² = 2.016 × 10¹⁰ N mm².

[p282] N_cr,T = 5.840 × 10¹⁰/10 732 = 5441 kN, well above N_cr,z = 2918 kN (NCCI SN001).

[p283] λ̄_T = √(2712.2/5441) = 0.706 (Eq. 6.52); with curve c, χ_T = 0.7210 and N_b,T,Rd = 1955.4 kN (0.66). Torsional buckling does not govern.

[p284] Sensitivity to base fixity

[p285] With a pinned base (L_cr,z = 4.5 m): λ̄_z = 1.133, χ_z = 0.4672 and N_b,z,Rd = 1267.2 kN, so the utilisation would be 1.03 and the column would fail.

[p286] With the theoretical 0.7L: N_b,z,Rd = 1808.2 kN (0.72). The verdict therefore rests on the base fixity that the 0.85L factor assumes.

[p287] Check summary

[p288] Conclusion. The 203 × 203 × 60 UKC in S355 is adequate at 0.85, governed by minor-axis flexural buckling over 0.85L. The base must genuinely provide rotational restraint: with a pinned base the same column would be overstressed (1.03).

[p289] CO4 — 250 × 150 × 10.0 hot-finished RHS in S355H: pin-ended strut

[p290] Result: adequate. Minor-axis flexural buckling governs at 0.91 (N_b,z,Rd = 1256.9 kN against N_Ed = 1150 kN).

[p291] Route and interpretation

[p292] Route: material → classification of the walls in compression (Table 5.2) → cross-section resistance (6.2.4) → flexural buckling about both axes (6.3.1).

[p293] Pin-ended about both axes with no intermediate restraint: L_cr,y = L_cr,z = 6.0 m.

[p294] A closed hollow section has high torsional stiffness, and 6.3.1.4 is written for open sections, so torsional and torsional–flexural buckling do not need checking.

[p295] The load is concentric. Not verifiable from the data: the end connections (BS EN 1993-1-8).

[p296] Material and section

[p297] Hot-finished to BS EN 10210-1, grade S355H, t = 10.0 mm ≤ 16 mm → f_y = 355 N/mm² (product standard, as UK NA NA.2.4 requires). E = 210 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p298] Blue Book hot-finished RHS properties: A = 74.9 cm²; I_y = 6170 cm⁴; I_z = 2760 cm⁴; i_y = 9.08 cm; i_z = 6.06 cm; c_w/t = 22.0; c_f/t = 12.0. The Blue Book takes c = h − 3t and b − 3t, a conservative allowance for the corner radius, which the product standard does not fix.

[p299] Classification (Table 5.2, internal parts in compression)

[p300] ε = √(235/355) = 0.814; Class 1 limit 33ε = 26.8.

[p301] Long walls: c/t = (250 − 3 × 10)/10 = 22.0 ≤ 26.8 → Class 1.

[p302] Short walls: c/t = (150 − 3 × 10)/10 = 12.0 ≤ 26.8 → Class 1. Section Class 1.

[p303] Cross-section resistance (6.2.4)

[p304] N_c,Rd = Af_y/γ_M0 = 7490 × 355 = 2658.9 kN (Eq. 6.10). N_Ed/N_c,Rd = 1150/2658.9 = 0.43 ✓

[p305] Flexural buckling (6.3.1)

[p306] Buckling curve (Table 6.2): hot-finished hollow section in S355 → curve a (α = 0.21) about both axes.

[p307] λ₁ = π√(210 000/355) = 76.4, with Eqs 6.47, 6.49 and 6.50 as before.

[p308] y–y: λ̄_y = (6000/90.8)/76.41 = 66.08/76.41 = 0.865; Φ_y = 0.5[1 + 0.21 × 0.665 + 0.748] = 0.944; χ_y = 1/(0.944 + 0.378) = 0.7567; N_b,y,Rd = 0.7567 × 2658.9 = 2011.9 kN; 1150/2011.9 = 0.57 ✓

[p309] z–z: λ̄_z = (6000/60.6)/76.41 = 99.01/76.41 = 1.296; Φ_z = 0.5[1 + 0.21 × 1.096 + 1.679] = 1.455; χ_z = 1/(1.455 + 0.661) = 0.4727; N_b,z,Rd = 0.4727 × 2658.9 = 1256.9 kN; 1150/1256.9 = 0.91 ✓ (governs)

[p310] Buckling cannot be ignored: λ̄ > 0.2 and N_Ed/N_cr,z = 1150/1589 = 0.72 > 0.04 (6.3.1.2(4)).

[p311] Sensitivity to the buckling curve

[p312] Curve a depends on the section being hot-finished. With curve c (α = 0.49), which applies to cold-formed hollow sections, the same properties give χ_z = 0.3906 and N_b,z,Rd = 1038.6 kN (utilisation 1.11).

[p313] The S355H hot-finished specification must therefore be secured; a cold-formed substitute of the same size would not pass.

[p314] Check summary

[p315] Conclusion. The 250 × 150 × 10.0 hot-finished RHS in S355H is adequate at 0.91, governed by buckling about its minor axis (i_z = 60.6 mm). The 9% reserve relies on curve a for hot-finished sections.

[p316] CO5 — 406 × 178 × 74 UKB in S275: beam section used as a 3.0 m strut

[p317] Result: adequate. Minor-axis flexural buckling governs at 0.78 (N_b,z,Rd = 1792.5 kN against N_Ed = 1400 kN). The web is Class 3 in pure compression, which still allows the gross area to be used.

[p318] Route and interpretation

[p319] Route: material → classification in compression, where the web needs attention (Table 5.2) → cross-section resistance (6.2.4) → flexural buckling about y–y and z–z (6.3.1) → torsional buckling (6.3.1.4).

[p320] Pin-ended about both axes with no intermediate restraint: L_cr,y = L_cr,z = 3.0 m. The ends are assumed to prevent twist and allow warping, so L_cr,T = 3.0 m.

[p321] The section is doubly symmetric, so N_cr,TF = N_cr,T.

[p322] The load is concentric. Not verifiable from the data: the end connections (BS EN 1993-1-8).

[p323] Material and section

[p324] t_f = 16.0 mm, at the top of the ≤ 16 mm band → f_y = 275 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p325] Blue Book UKB properties: h = 412.8, b = 179.5, t_w = 9.5, t_f = 16.0, r = 10.2, d = 360.4 mm; A = 94.5 cm²; i_y = 17.0 cm; i_z = 4.04 cm; I_z = 1550 cm⁴; I_w = 0.608 dm⁶; I_T = 62.8 cm⁴.

[p326] Classification (Table 5.2)

[p327] ε = √(235/275) = 0.924.

[p328] Flange outstand: c_f = (179.5 − 9.5 − 2 × 10.2)/2 = 74.8 mm; c_f/t_f = 74.8/16.0 = 4.68 ≤ 9ε = 8.32 → Class 1.

[p329] Web, internal part in compression: c_w/t_w = 360.4/9.5 = 37.9. This exceeds the Class 2 limit 38ε = 35.1 but is within 42ε = 38.8 → Class 3.

[p330] Section Class 3 (5.5.2(6)). In compression a Class 3 section uses the gross area (Eqs 6.10 and 6.47), so no effective area is needed. The margin to Class 4 is small: in S355 (42ε = 34.2) this web would be Class 4.

[p331] Cross-section resistance (6.2.4)

[p332] N_c,Rd = Af_y/γ_M0 = 9450 × 275 = 2598.8 kN (Eq. 6.10). N_Ed/N_c,Rd = 1400/2598.8 = 0.54 ✓

[p333] Flexural buckling (6.3.1)

[p334] Buckling curves (Table 6.2): rolled I-section with h/b = 412.8/179.5 = 2.30 > 1.2 and t_f = 16.0 ≤ 40 mm → y–y curve a (α = 0.21), z–z curve b (α = 0.34).

[p335] λ₁ = π√(210 000/275) = 86.8, with Eqs 6.47, 6.49 and 6.50.

[p336] y–y: λ̄_y = (3000/170)/86.81 = 17.65/86.81 = 0.203, just above 0.2; Φ_y = 0.521; χ_y = 0.9993; N_b,y,Rd = 2596.9 kN; 1400/2596.9 = 0.54 ✓

[p337] z–z: λ̄_z = (3000/40.4)/86.81 = 74.26/86.81 = 0.855; Φ_z = 0.5[1 + 0.34 × 0.655 + 0.732] = 0.977; χ_z = 1/(0.977 + 0.473) = 0.6897; N_b,z,Rd = 0.6897 × 2598.8 = 1792.5 kN; 1400/1792.5 = 0.78 ✓ (governs)

[p338] Torsional buckling (6.3.1.4)

[p339] i₀² = 170² + 40.4² = 30 532 mm²; GI_T = 81 000 × 62.8 × 10⁴ = 5.087 × 10¹⁰ N mm²; π²EI_w/L² = π² × 210 000 × 0.608 × 10¹²/3000² = 1.400 × 10¹¹ N mm².

[p340] N_cr,T = 1.909 × 10¹¹/30 532 = 6252 kN, above N_cr,z = π²EI_z/L² = 3570 kN (NCCI SN001).

[p341] λ̄_T = √(2598.8/6252) = 0.645 (Eq. 6.52). With the z-axis curve b: Φ_T = 0.783, χ_T = 0.8140 and N_b,T,Rd = 2115.3 kN (0.66). Torsional buckling does not govern.

[p342] Check summary

[p343] Conclusion. The 406 × 178 × 74 UKB in S275 is adequate as a strut at 0.78, governed by minor-axis buckling (i_z = 40.4 mm). The web classification is the key subtlety: Class 3 here, so the full area counts, but close to the Class 4 limit.

[p344] Beam-columns (BC1–BC5)

[p345] BC1 — 254 × 254 × 73 UKC in S275: beam-column with end moments (Annex B)

[p346] Result: adequate. The member interaction check Eq. 6.62 with Annex B factors governs at 0.81. The cross-section itself is lightly loaded (0.09 under 6.2.9).

[p347] Route and interpretation

[p348] Route: material → classification → cross-section resistances and shear (6.2.4–6.2.6) → N + M_y + M_z cross-section check (6.2.9.1) → flexural and torsional buckling under N (6.3.1) → LTB under M_y (6.3.2.3) → member interaction (6.3.3, Eqs 6.61–6.62, Annex B).

[p349] Pinned at both ends about both axes, braced, no intermediate restraint: L_cr,y = L_cr,z = L_LT = L_cr,T = 5.0 m, with fork supports (k = k_w = 1).

[p350] Both moments act at the top and are zero at the bottom, so each varies linearly with ψ = 0. The peak moments coincide with N at the top.

[p351] LTB: C1 = 1.77 for ψ = 0 (NCCI SN003) and k_c = 1/√C1 = 0.752 (UK NA NA.2.18, equal to Table 6.6). There is no transverse load, so load height does not arise.

[p352] Annex B is used, as the task instructs and the UK NA permits for doubly symmetric sections. An open I-section without intermediate restraint is susceptible to torsional deformation, so Table B.2 applies.

[p353] The end moments cause only small shears: V_z = 60/5.0 = 12 kN and V_y = 5/5.0 = 1 kN. Not verifiable from the data: the end connections (BS EN 1993-1-8).

[p354] Material and section

[p355] t_f = 14.2 mm ≤ 16 mm → f_y = 275 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p356] Blue Book UKC properties: h = 254.1, b = 254.6, t_w = 8.6, t_f = 14.2, r = 12.7, d = 200.3 mm; A = 93.1 cm²; i_y = 11.1 cm; i_z = 6.48 cm; I_z = 3910 cm⁴; W_pl,y = 992 cm³; W_pl,z = 465 cm³; I_w = 0.562 dm⁶; I_T = 57.6 cm⁴.

[p357] Classification (Table 5.2)

[p358] ε = √(235/275) = 0.924.

[p359] Flange outstand: c_f = (254.6 − 8.6 − 2 × 12.7)/2 = 110.3 mm; c_f/t_f = 110.3/14.2 = 7.77 ≤ 9ε = 8.32 → Class 1.

[p360] Web: c_w/t_w = 200.3/8.6 = 23.3 ≤ 33ε = 30.5. It is Class 1 even in pure compression, so it is Class 1 under any mix of N and M. Section Class 1.

[p361] Cross-section resistances (6.2.4–6.2.6)

[p362] N_pl,Rd = 9310 × 275 = 2560.3 kN; M_pl,y,Rd = 992 × 10³ × 275 = 272.8 kNm; M_pl,z,Rd = 465 × 10³ × 275 = 127.9 kNm.

[p363] A_v = 9310 − 2 × 254.6 × 14.2 + (8.6 + 25.4) × 14.2 = 2562 mm²; V_pl,z,Rd = 2562 × 275/√3 = 406.8 kN; 12/406.8 = 0.03. Shear is far below 0.5V_pl,Rd, so no reduction applies (6.2.8(2), 6.2.10(2)).

[p364] N + M_y + M_z at the top (6.2.9.1)

[p365] n = N_Ed/N_pl,Rd = 900/2560.3 = 0.352; a = (A − 2bt_f)/A = (9310 − 7231)/9310 = 0.223 ≤ 0.5.

[p366] N must be allowed for about y–y, because N_Ed exceeds both 0.25N_pl,Rd = 640.1 kN and 0.5h_wt_wf_y/γ_M0 = 266.9 kN (Eqs 6.33–6.34).

[p367] M_N,y,Rd = M_pl,y,Rd(1 − n)/(1 − 0.5a) = 272.8 × 0.648/0.888 = 199.1 kNm (Eq. 6.36).

[p368] n > a, so M_N,z,Rd = M_pl,z,Rd[1 − ((n − a)/(1 − a))²] = 127.9 × [1 − (0.128/0.777)²] = 124.4 kNm (Eq. 6.38).

[p369] Eq. 6.41 with α = 2 and β = 5n = 1.76: (60/199.1)² + (5/124.4)^1.76 = 0.091 + 0.004 = 0.09 ✓. The conservative linear sum (Eq. 6.2) gives 0.352 + 0.220 + 0.039 = 0.61.

[p370] Buckling under axial force (6.3.1)

[p371] Buckling curves (Table 6.2): h/b = 254.1/254.6 = 1.00 ≤ 1.2 and t_f ≤ 100 mm → y–y curve b (α = 0.34), z–z curve c (α = 0.49). λ₁ = 86.8.

[p372] y–y: λ̄_y = (5000/111)/86.81 = 45.05/86.81 = 0.519; Φ_y = 0.5[1 + 0.34 × 0.319 + 0.269] = 0.689; χ_y = 1/(0.689 + 0.453) = 0.8758; N_b,y,Rd = 0.8758 × 2560.3 = 2242.2 kN.

[p373] z–z: λ̄_z = (5000/64.8)/86.81 = 77.16/86.81 = 0.889; Φ_z = 0.5[1 + 0.49 × 0.689 + 0.790] = 1.064; χ_z = 1/(1.064 + 0.584) = 0.6067; N_b,z,Rd = 0.6067 × 2560.3 = 1553.4 kN.

[p374] Torsional: i₀² = 111² + 64.8² = 16 520 mm²; N_cr,T = (4.666 + 4.659) × 10¹⁰/16 520 = 5645 kN > N_cr,z = 3242 kN, so λ̄_T = 0.674 < λ̄_z and it does not govern.

[p375] Lateral–torsional buckling (6.3.2.2 and 6.3.2.3)

[p376] π²EI_z/L² = π² × 210 000 × 3910 × 10⁴/5000² = 3241.6 kN; I_w/I_z = 14 373 mm²; L²GI_T/(π²EI_z) = 14 393 mm²; √28 766 = 169.6 mm.

[p377] M_cr = 1.77 × 3241.6 × 0.1696 = 973.1 kNm; λ̄_LT = √(272.8/973.1) = 0.530.

[p378] Buckling curve (UK NA NA.2.17): h/b = 1.00 ≤ 2.0 → curve b, α_LT = 0.34; λ̄_LT,0 = 0.4, β = 0.75.

[p379] Φ_LT = 0.5[1 + 0.34 × 0.130 + 0.75 × 0.280] = 0.627; χ_LT = 1/(0.627 + 0.428) = 0.948 (Eq. 6.57).

[p380] f = 1 − 0.5 × (1 − 0.752) × [1 − 2.0 × (0.530 − 0.8)²] = 0.894; χ_LT/f = 1.060, so χ_LT,mod = 1.0 (Eq. 6.58).

[p381] M_b,Rd = 1.0 × 272.8 = 272.8 kNm; 60/272.8 = 0.22. LTB does not reduce the major-axis resistance.

[p382] Member interaction (6.3.3, Annex B)

[p383] Equivalent uniform moment factors (Table B.3), linear moment with ψ = 0: C_my = C_mz = C_mLT = 0.6 + 0.4ψ = 0.6 (≥ 0.4).

[p384] n_y = N_Ed/(χ_yN_Rk/γ_M1) = 900/2242.2 = 0.401; n_z = 900/1553.4 = 0.579.

[p385] Table B.1, Class 1 I-section: k_yy = C_my[1 + (λ̄_y − 0.2)n_y] = 0.6[1 + 0.319 × 0.401] = 0.677 (cap C_my(1 + 0.8n_y) = 0.793). k_zz = C_mz[1 + (2λ̄_z − 0.6)n_z] = 0.6[1 + 1.178 × 0.579] = 1.009 (cap C_mz(1 + 1.4n_z) = 1.087). k_yz = 0.6k_zz = 0.606.

[p386] Table B.2, λ̄_z ≥ 0.4: k_zy = 1 − 0.1λ̄_z n_z/(C_mLT − 0.25) = 1 − 0.1 × 0.889 × 0.579/0.35 = 0.853 (floor 1 − 0.1n_z/(C_mLT − 0.25) = 0.834).

[p387] Eq. 6.61: 0.401 + 0.677 × 60/272.8 + 0.606 × 5/127.9 = 0.401 + 0.149 + 0.024 = 0.57 ✓

[p388] Eq. 6.62: 0.579 + 0.853 × 60/272.8 + 1.009 × 5/127.9 = 0.579 + 0.188 + 0.039 = 0.81 ✓ (governs)

[p389] If χ_LT = 0.948 were used without the f modification, Eq. 6.62 would rise only to 0.82.

[p390] Check summary

[p391] Conclusion. The 254 × 254 × 73 UKC in S275 is adequate as a beam-column, with Eq. 6.62 governing at 0.81. Minor-axis buckling under the axial load (0.58) contributes most of that. LTB has no effect, because the moment gradient (ψ = 0) lifts χ_LT,mod to 1.0 for this stocky section.

[p392] BC2 — 305 × 305 × 118 UKC in S355: storey column in double curvature

[p393] Result: adequate. Member interaction Eq. 6.62 governs at 0.80, driven mainly by minor-axis buckling under the 2200 kN axial load. Lateral–torsional buckling can be ignored over the 4.5 m storey.

[p394] Route and interpretation

[p395] Route: material → classification → cross-section resistance with axial force and moment (6.2.9.1) and shear (6.2.6) → flexural and torsional buckling under N (6.3.1) → LTB (6.3.2) → member interaction (6.3.3, Eqs 6.61–6.62).

[p396] Braced frame, with lateral and torsional restraint at floor levels only: L_cr,y = L_cr,z = L_LT = 4.5 m, taking no credit for rotational restraint at the floors.

[p397] End moments of 180 kNm (top) and 90 kNm (bottom) in double curvature give ψ = −90/180 = −0.5. The peak moment and N coincide at the top. There is no minor-axis moment.

[p398] Annex B is used for the interaction factors (the UK NA allows Annex A or B for doubly symmetric sections). The column can twist between floors, so Table B.2 applies.

[p399] Not verifiable from the data: the beam-to-column connections and any splice (BS EN 1993-1-8).

[p400] Material and section

[p401] t_f = 18.7 mm, between 16 and 40 mm → f_y = 345 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p402] Blue Book UKC properties: h = 314.5, b = 307.4, t_w = 12.0, t_f = 18.7, r = 15.2 mm; A = 150 cm²; i_y = 13.6 cm; i_z = 7.77 cm; I_z = 9060 cm⁴; W_pl,y = 1960 cm³; I_w = 1.98 dm⁶; I_T = 161 cm⁴; c_f/t_f = 7.09; c_w/t_w = 20.6.

[p403] Classification (Table 5.2)

[p404] ε = √(235/345) = 0.825.

[p405] Flange outstand: c_f/t_f = 7.09 ≤ 9ε = 7.43 → Class 1.

[p406] Web: c_w/t_w = 20.6 ≤ 33ε = 27.2, Class 1 even in pure compression, so Class 1 under any N and M. Section Class 1.

[p407] Cross-section with axial force and moment (6.2.9.1)

[p408] N_pl,Rd = 15 000 × 345 = 5175.0 kN; M_pl,y,Rd = 1960 × 10³ × 345 = 676.2 kNm.

[p409] n = 2200/5175.0 = 0.425; a = (A − 2bt_f)/A = (15 000 − 11 497)/15 000 = 0.234.

[p410] N_Ed exceeds both 0.25N_pl,Rd = 1293.8 kN and 0.5h_wt_wf_y = 573.6 kN, so axial force must be allowed for (Eqs 6.33–6.34).

[p411] M_N,y,Rd = M_pl,y,Rd(1 − n)/(1 − 0.5a) = 676.2 × 0.5749/0.8833 = 440.1 kNm (Eq. 6.36). M_Ed/M_N,y,Rd = 180/440.1 = 0.41 ✓

[p412] Shear from the end moments is V = (180 + 90)/4.5 = 60 kN. With A_v = 4296 mm², V_pl,Rd = 4296 × 345/√3 = 855.7 kN, so 60/855.7 = 0.07 and no reduction applies.

[p413] Buckling under axial force (6.3.1)

[p414] Buckling curves (Table 6.2): h/b = 1.02 ≤ 1.2, t_f ≤ 100 mm → y–y curve b (α = 0.34), z–z curve c (α = 0.49). λ₁ = π√(210 000/345) = 77.5.

[p415] y–y: λ̄_y = (4500/136)/77.51 = 33.09/77.51 = 0.427; Φ_y = 0.5[1 + 0.34 × 0.227 + 0.182] = 0.630; χ_y = 1/(0.630 + 0.463) = 0.9153; N_b,y,Rd = 0.9153 × 5175.0 = 4736.5 kN.

[p416] z–z: λ̄_z = (4500/77.7)/77.51 = 57.92/77.51 = 0.747; Φ_z = 0.5[1 + 0.49 × 0.547 + 0.558] = 0.913; χ_z = 1/(0.913 + 0.525) = 0.6953; N_b,z,Rd = 0.6953 × 5175.0 = 3598.1 kN.

[p417] Torsional: N_cr,T = (1.304 + 2.027) × 10¹¹/24 533 = 13 576 kN, well above N_cr,z = 9273 kN, so it does not govern (NCCI SN001).

[p418] Lateral–torsional buckling (6.3.2.2)

[p419] Conservatively with C1 = 1.0: π²EI_z/L² = 9273.0 kN; I_w/I_z = 21 854 mm²; L²GI_T/(π²EI_z) = 14 063 mm²; √35 917 = 189.5 mm; M_cr = 9273.0 × 0.1895 = 1757.4 kNm.

[p420] M_Ed/M_cr = 180/1757.4 = 0.10 ≤ λ̄_LT,0² = 0.4² = 0.16 (UK NA NA.2.17), so LTB effects may be ignored (6.3.2.2(4)) and χ_LT = 1.0. The true C1 for ψ = −0.5 is larger, so this conclusion is safe.

[p421] Member interaction (6.3.3, Annex B)

[p422] Table B.3, linear moment: C_my = C_mLT = 0.6 + 0.4ψ = 0.6 − 0.2 = 0.4 (the minimum allowed).

[p423] n_y = 2200/4736.5 = 0.4645; n_z = 2200/3598.1 = 0.6114; M_y,Ed/(χ_LT M_y,Rk/γ_M1) = 180/676.2 = 0.266.

[p424] k_yy = C_my[1 + (λ̄_y − 0.2)n_y] = 0.4 × [1 + 0.227 × 0.4645] = 0.442 (cap 0.549, Table B.1).

[p425] k_zy = 1 − 0.1λ̄_z n_z/(C_mLT − 0.25) = 1 − 0.1 × 0.747 × 0.6114/0.15 = 0.695 (floor 0.592, Table B.2).

[p426] Eq. 6.61: 0.4645 + 0.442 × 0.266 = 0.4645 + 0.118 = 0.58 ✓

[p427] Eq. 6.62: 0.6114 + 0.695 × 0.266 = 0.6114 + 0.185 = 0.80 ✓ (governs). With M_z,Ed = 0, the k_yz and k_zz terms vanish.

[p428] Check summary

[p429] Conclusion. The 305 × 305 × 118 UKC in S355 is adequate, with Eq. 6.62 governing at 0.80. Double curvature keeps C_my at its 0.4 minimum, so the 180 kNm moment adds only about 0.19 to the minor-axis buckling term of 0.61.

[p430] BC3 — 406 × 178 × 60 UKB in S275: 9.0 m beam-column restrained by purlins

[p431] Result: adequate, at the limit. Member interaction Eq. 6.62 governs at 0.99, combining LTB of the central 3.0 m segment with minor-axis buckling. The cross-section checks are comfortable (0.67).

[p432] Route and interpretation

[p433] Route: material → classification of the web under N + M → cross-section with axial force and moment (6.2.9.1) and shear (6.2.6) → flexural and torsional buckling under N (6.3.1) → LTB between purlins (6.3.2.3) → member interaction (6.3.3, Annex B).

[p434] Pinned supports, 9.0 m span: L_cr,y = 9.0 m, because purlins do not restrain the major axis.

[p435] Purlins at 3.0 m restrain the compression (top) flange laterally and torsionally. Holding the compression flange and preventing twist holds the whole section, so L_cr,z = L_cr,T = L_LT = 3.0 m.

[p436] The UDL gives w = 8M/L² = 8 × 220/9.0² = 21.73 kN/m and V = 97.8 kN, matching the supplied 98 kN. The central segment (3.0–6.0 m) carries 195.6 kNm at its ends and 220 kNm at mid-span, so it governs LTB.

[p437] Annex B is used (UK NA allows Annex A or B for doubly symmetric sections). The beam can twist between purlins, so Table B.2 applies.

[p438] Not verifiable from the data: the purlin connections as restraints, the end connections and deflection.

[p439] Material and section

[p440] t_f = 12.8 mm ≤ 16 mm → f_y = 275 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p441] Blue Book UKB properties: h = 406.4, b = 177.9, t_w = 7.9, t_f = 12.8, r = 10.2, d = 360.4 mm; A = 76.5 cm²; i_y = 16.8 cm; i_z = 3.97 cm; I_z = 1200 cm⁴; W_pl,y = 1200 cm³; I_w = 0.466 dm⁶; I_T = 33.3 cm⁴.

[p442] Classification (Table 5.2)

[p443] ε = √(235/275) = 0.924. Flange outstand: c_f/t_f = 5.84 ≤ 9ε = 8.32 → Class 1.

[p444] Web under N + M: the axial force shifts the plastic neutral axis by N_Ed/(2t_wf_y) = 250 000/(2 × 7.9 × 275) = 57.5 mm, so α = (360.4/2 + 57.5)/360.4 = 0.660.

[p445] Class 1 limit for α > 0.5: 396ε/(13α − 1) = 396 × 0.924/(13 × 0.660 − 1) = 48.3 ≥ c_w/t_w = 360.4/7.9 = 45.6 → Class 1. Section Class 1.

[p446] Cross-section with axial force and moment (6.2.9.1) and shear (6.2.6)

[p447] N_pl,Rd = 7650 × 275 = 2103.8 kN; n = 250/2103.8 = 0.119; M_pl,y,Rd = 1200 × 10³ × 275 = 330.0 kNm.

[p448] N_Ed = 250 kN is below both 0.25N_pl,Rd = 525.9 kN and 0.5h_wt_wf_y = 413.6 kN, so no reduction of M_pl,y,Rd is needed (6.2.9.1(4)). M_Ed/M_pl,y,Rd = 220/330.0 = 0.67 ✓ (the linear sum of Eq. 6.2 gives 0.79).

[p449] A_v = 3458 mm²; V_pl,Rd = 3458 × 275/√3 = 549.0 kN; 98/549.0 = 0.18 ✓. Peak shear and peak moment do not coincide, and V_Ed < 0.5V_pl,Rd in any case.

[p450] Buckling under axial force (6.3.1)

[p451] Buckling curves (Table 6.2): h/b = 2.28 > 1.2, t_f ≤ 40 mm → y–y curve a (α = 0.21), z–z curve b (α = 0.34). λ₁ = 86.8.

[p452] y–y, 9.0 m: λ̄_y = (9000/168)/86.81 = 53.57/86.81 = 0.617; Φ_y = 0.5[1 + 0.21 × 0.417 + 0.381] = 0.734; χ_y = 1/(0.734 + 0.398) = 0.8834; N_b,y,Rd = 0.8834 × 2103.8 = 1858.5 kN.

[p453] z–z, 3.0 m: λ̄_z = (3000/39.7)/86.81 = 75.57/86.81 = 0.870; Φ_z = 0.5[1 + 0.34 × 0.670 + 0.758] = 0.993; χ_z = 1/(0.993 + 0.478) = 0.6801; N_b,z,Rd = 0.6801 × 2103.8 = 1430.8 kN.

[p454] Torsional, 3.0 m: N_cr,T = (2.697 × 10¹⁰ + 1.073 × 10¹¹)/29 800 = 4506 kN, above N_cr,z = 2763.5 kN, so it does not govern (NCCI SN001).

[p455] LTB of the central segment (6.3.2.2 and 6.3.2.3)

[p456] C1 = 1.0 and k_c = 1.0 are taken conservatively for the near-uniform moment (195.6 to 220 kNm), so f = 1.0.

[p457] π²EI_z/L² = π² × 210 000 × 1200 × 10⁴/3000² = 2763.5 kN; I_w/I_z = 38 833 mm²; L²GI_T/(π²EI_z) = 9761 mm²; √48 594 = 220.4 mm. M_cr = 2763.5 × 0.2204 = 609.2 kNm (NCCI SN003).

[p458] λ̄_LT = √(330.0/609.2) = 0.736. Curve c (UK NA NA.2.17, h/b = 2.28), α_LT = 0.49, λ̄_LT,0 = 0.4, β = 0.75.

[p459] Φ_LT = 0.5[1 + 0.49 × 0.336 + 0.75 × 0.542] = 0.786; χ_LT = 1/(0.786 + 0.459) = 0.8036 (Eq. 6.57).

[p460] M_b,Rd = 0.8036 × 330.0 = 265.2 kNm (Eq. 6.55); 220/265.2 = 0.83 ✓. The end segments carry at most 195.6 kNm with a strong moment gradient, so they do not govern.

[p461] Member interaction (6.3.3, Annex B)

[p462] Table B.3: over the 9.0 m span for y–y buckling, a UDL on a simple span gives α_h = 0 and C_my = 0.95. For the central LTB segment, α_h = M_h/M_s = 195.6/220 = 0.889 with ψ = 1, so C_mLT = 0.95 + 0.05 × 0.889 = 0.994.

[p463] n_y = 250/1858.5 = 0.1345; n_z = 250/1430.8 = 0.1747; M_y,Ed/(χ_LT M_y,Rk/γ_M1) = 220/265.2 = 0.830.

[p464] k_yy = 0.95 × [1 + (0.617 − 0.2) × 0.1345] = 1.003 (cap 1.052, Table B.1).

[p465] k_zy = 1 − 0.1 × 0.870 × 0.1747/(0.994 − 0.25) = 0.980 (floor 0.977, Table B.2).

[p466] Eq. 6.61: 0.1345 + 1.003 × 0.830 = 0.1345 + 0.832 = 0.97 ✓

[p467] Eq. 6.62: 0.1747 + 0.980 × 0.830 = 0.1747 + 0.813 = 0.99 ✓ (governs)

[p468] Check summary

[p469] Conclusion. The 406 × 178 × 60 UKB in S275 is adequate, but only just: Eq. 6.62 reaches 0.99. LTB between purlins is the dominant term, and C1 = 1.0 is slightly conservative for the central segment. Any increase in load or purlin spacing, or purlins that fail to restrain twist, would make it fail.

[p470] BC4 — 300 × 200 × 10.0 hot-finished RHS in S355H: compression with biaxial end moments

[p471] Result: adequate. Member interaction Eq. 6.61 governs at 0.68, with Eq. 6.62 close behind at 0.67. The cross-section check gives 0.22.

[p472] Route and interpretation

[p473] Route: material → classification of the walls → cross-section with N + M_y + M_z (6.2.9.1(5)–(6)) → flexural buckling (6.3.1) → LTB screening (6.3.2.2) → member interaction (6.3.3, Annex B).

[p474] Pinned at both ends with no intermediate restraint: L_cr,y = L_cr,z = 5.0 m. Both moments act at the top and are zero at the bottom, so ψ = 0 about each axis.

[p475] The 300 mm side lies in the major-axis bending plane (h = 300 mm, b = 200 mm).

[p476] A closed section is torsionally stiff: it is not susceptible to torsional deformation (Annex B Table B.1), and 6.3.1.4 does not apply.

[p477] Not verifiable from the data: the end connections (BS EN 1993-1-8).

[p478] Material and section

[p479] Hot-finished to BS EN 10210-1, S355H, t = 10.0 mm ≤ 16 mm → f_y = 355 N/mm² (product standard via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p480] Blue Book hot-finished RHS properties: A = 94.9 cm²; I_z = 6280 cm⁴; i_y = 11.2 cm; i_z = 8.13 cm; W_pl,y = 956 cm³; W_pl,z = 721 cm³; I_T = 12 900 cm⁴; c_w/t = 27.0; c_f/t = 17.0 (c = h − 3t, b − 3t).

[p481] Classification (Table 5.2)

[p482] ε = √(235/355) = 0.814; 33ε = 26.8 and 38ε = 30.9.

[p483] Short walls: c/t = 17.0 ≤ 26.8 → Class 1 under any stress distribution.

[p484] Long walls acting as webs for M_y: N shifts the plastic neutral axis by N_Ed/(4tf_y) = 1 100 000/(4 × 10 × 355) = 77.5 mm, so α = (135 + 77.5)/270 = 0.787 and the Class 1 limit is 396ε/(13α − 1) = 34.9 ≥ 27.0.

[p485] Under M_z one long wall is a uniformly compressed flange: c/t = 27.0 > 26.8 but ≤ 30.9 → Class 2. The section is taken as Class 2, so plastic resistances and the Class 1/2 interaction factors apply.

[p486] Cross-section with N + M_y + M_z (6.2.9.1)

[p487] N_pl,Rd = 9490 × 355 = 3369.0 kN; n = 1100/3369.0 = 0.327. M_pl,y,Rd = 956 × 10³ × 355 = 339.4 kNm; M_pl,z,Rd = 721 × 10³ × 355 = 256.0 kNm.

[p488] a_w = (A − 2bt)/A = (9490 − 4000)/9490 = 0.579, limited to 0.5; a_f = (A − 2ht)/A = (9490 − 6000)/9490 = 0.368.

[p489] M_N,y,Rd = M_pl,y,Rd(1 − n)/(1 − 0.5a_w) = 339.4 × 0.6735/0.75 = 339.4 × 0.898 = 304.8 kNm (Eq. 6.39).

[p490] M_N,z,Rd = M_pl,z,Rd(1 − n)/(1 − 0.5a_f) = 256.0 × 0.6735/0.8161 = 256.0 × 0.825 = 211.2 kNm (Eq. 6.40).

[p491] Eq. 6.41 with α = β = 1.66/(1 − 1.13n²) = 1.66/(1 − 1.13 × 0.107) = 1.887 (≤ 6): (120/304.8)^1.887 + (40/211.2)^1.887 = 0.172 + 0.043 = 0.22 ✓

[p492] Shear is small: V_z = 120/5.0 = 24 kN against V_pl,z,Rd = (Ah/(b + h))f_y/√3 = 5694 × 355/√3 = 1167.0 kN (0.02), and V_y = 40/5.0 = 8 kN.

[p493] Flexural buckling (6.3.1) and LTB screening (6.3.2.2)

[p494] Buckling curve a (Table 6.2, hot-finished hollow section), α = 0.21; λ₁ = 76.4.

[p495] y–y: λ̄_y = (5000/112)/76.41 = 44.64/76.41 = 0.584; Φ_y = 0.5[1 + 0.21 × 0.384 + 0.341] = 0.711; χ_y = 1/(0.711 + 0.405) = 0.8959; N_b,y,Rd = 0.8959 × 3369.0 = 3018.1 kN.

[p496] z–z: λ̄_z = (5000/81.3)/76.41 = 61.50/76.41 = 0.805; Φ_z = 0.5[1 + 0.21 × 0.605 + 0.648] = 0.887; χ_z = 1/(0.887 + 0.374) = 0.7929; N_b,z,Rd = 0.7929 × 3369.0 = 2671.2 kN.

[p497] LTB: with I_w ≈ 0, M_cr = C1(π/L)√(EI_zGI_T) = 1.77 × (π/5000) × √(210 000 × 6280 × 10⁴ × 81 000 × 12 900 × 10⁴) = 13 055 kNm. So λ̄_LT = √(339.4/13 055) = 0.16 ≤ 0.4 and χ_LT = 1.0 (6.3.2.2(4)).

[p498] Member interaction (6.3.3, Annex B Table B.1)

[p499] Table B.3, linear moments with ψ = 0: C_my = C_mz = 0.6.

[p500] n_y = 1100/3018.1 = 0.3645; n_z = 1100/2671.2 = 0.4118; M_y,Ed/M_pl,y,Rd = 120/339.4 = 0.354; M_z,Ed/M_pl,z,Rd = 40/256.0 = 0.156.

[p501] k_yy = 0.6[1 + (0.584 − 0.2) × 0.3645] = 0.684 (cap 0.775). For RHS, k_zz = 0.6[1 + (0.805 − 0.2) × 0.4118] = 0.749 (cap 0.798).

[p502] Class 1/2: k_yz = 0.6k_zz = 0.450 and k_zy = 0.6k_yy = 0.410.

[p503] Eq. 6.61: 0.3645 + 0.684 × 0.354 + 0.450 × 0.156 = 0.3645 + 0.242 + 0.070 = 0.68 ✓ (governs)

[p504] Eq. 6.62: 0.4118 + 0.410 × 0.354 + 0.749 × 0.156 = 0.4118 + 0.145 + 0.117 = 0.67 ✓

[p505] Check summary

[p506] Conclusion. The 300 × 200 × 10.0 hot-finished RHS in S355H is adequate under compression and biaxial bending, with Eq. 6.61 governing at 0.68. The long walls are Class 2 rather than Class 1, which does not affect the plastic resistances used here.

[p507] BC5 — 203 × 203 × 52 UKC in S355: beam-column with a mid-height restraint

[p508] Result: adequate. Member interaction Eq. 6.62 governs at 0.70 for the upper 3.0 m segment.

[p509] Route and interpretation

[p510] Route: material → classification → cross-section with N + M_y + M_z at the top (6.2.9.1) → flexural and torsional buckling (6.3.1) → LTB of the upper segment (6.3.2.3) → member interaction (6.3.3, Annex B) with segment-based C_m factors.

[p511] Pinned at both ends about both axes. The mid-height restraint prevents minor-axis displacement and twist, so L_cr,y = 6.0 m and L_cr,z = L_cr,T = L_LT = 3.0 m.

[p512] Moments fall linearly from M_y = 40 kNm and M_z = 12 kNm at the top to zero at the bottom. The upper segment therefore runs from 40 to 20 kNm and 12 to 6 kNm (ψ = 0.5); the lower segment runs from 20 and 6 kNm to zero (ψ = 0).

[p513] The C_m factors follow the buckling lengths: C_my is taken over the full 6.0 m (ψ = 0), while C_mz and C_mLT are taken over the upper 3.0 m segment (ψ = 0.5).

[p514] LTB of the upper segment: C1 = 1.31 for ψ = 0.5 (NCCI SN003) and k_c = 1/√C1 = 0.874 (UK NA NA.2.18). Table 6.6 would give a similar 0.858.

[p515] Annex B is used (UK NA allows Annex A or B). The section can twist between restraints, so Table B.2 applies. Not verifiable from the data: the restraint and end connections (BS EN 1993-1-8).

[p516] Material and section

[p517] t_f = 12.5 mm ≤ 16 mm → f_y = 355 N/mm² (BS EN 10025-2 Table 7 via UK NA NA.2.4). E = 210 000 N/mm², G = 81 000 N/mm²; γ_M0 = γ_M1 = 1.0 (UK NA NA.2.15).

[p518] Blue Book UKC properties: h = 206.2, b = 204.3, t_w = 7.9, t_f = 12.5, r = 10.2, d = 160.8 mm; A = 66.3 cm²; i_y = 8.91 cm; i_z = 5.18 cm; I_z = 1780 cm⁴; W_pl,y = 567 cm³; W_pl,z = 264 cm³; I_w = 0.167 dm⁶; I_T = 31.8 cm⁴.

[p519] Classification (Table 5.2)

[p520] ε = √(235/355) = 0.814.

[p521] Flange outstand: c_f = (204.3 − 7.9 − 2 × 10.2)/2 = 88.0 mm; c_f/t_f = 88.0/12.5 = 7.04 ≤ 9ε = 7.32 → Class 1.

[p522] Web: c_w/t_w = 160.8/7.9 = 20.4 ≤ 33ε = 26.8, Class 1 even in pure compression. Section Class 1.

[p523] Cross-section at the top (6.2.9.1)

[p524] N_pl,Rd = 6630 × 355 = 2353.7 kN; n = 600/2353.7 = 0.255; a = (6630 − 2 × 204.3 × 12.5)/6630 = 0.230.

[p525] M_pl,y,Rd = 567 × 10³ × 355 = 201.3 kNm; M_pl,z,Rd = 264 × 10³ × 355 = 93.7 kNm.

[p526] About y–y, N_Ed exceeds 0.25N_pl,Rd = 588.4 kN and 0.5h_wt_wf_y = 254.1 kN, so M_N,y,Rd = 201.3 × (1 − 0.255)/(1 − 0.115) = 169.4 kNm (Eq. 6.36).

[p527] About z–z, N_Ed exceeds h_wt_wf_y = 508.2 kN, and n > a, so M_N,z,Rd = 93.7 × [1 − ((0.255 − 0.230)/0.770)²] = 93.6 kNm (Eq. 6.38).

[p528] Eq. 6.41 with α = 2 and β = 5n = 1.27: (40/169.4)² + (12/93.6)^1.27 = 0.056 + 0.073 = 0.13 ✓. Shears of 6.7 kN and 2 kN are negligible.

[p529] Buckling under axial force (6.3.1)

[p530] Buckling curves (Table 6.2): h/b = 1.01 ≤ 1.2 → y–y curve b (α = 0.34), z–z curve c (α = 0.49). λ₁ = 76.4.

[p531] y–y, 6.0 m: λ̄_y = (6000/89.1)/76.41 = 67.34/76.41 = 0.881; Φ_y = 0.5[1 + 0.34 × 0.681 + 0.777] = 1.004; χ_y = 1/(1.004 + 0.481) = 0.6732; N_b,y,Rd = 1584.4 kN.

[p532] z–z, 3.0 m: λ̄_z = (3000/51.8)/76.41 = 57.92/76.41 = 0.758; Φ_z = 0.5[1 + 0.49 × 0.558 + 0.575] = 0.924; χ_z = 1/(0.924 + 0.528) = 0.6885; N_b,z,Rd = 1620.6 kN.

[p533] Torsional, 3.0 m: N_cr,T = (2.576 + 3.846) × 10¹⁰/10 622 = 6046 kN, above N_cr,z = 4099 kN, so it does not govern (NCCI SN001).

[p534] LTB of the upper segment (6.3.2.2 and 6.3.2.3)

[p535] π²EI_z/L² = π² × 210 000 × 1780 × 10⁴/3000² = 4099.2 kN; I_w/I_z = 9382 mm²; L²GI_T/(π²EI_z) = 6284 mm²; √15 666 = 125.2 mm. M_cr = 1.31 × 4099.2 × 0.1252 = 672.1 kNm.

[p536] λ̄_LT = √(201.3/672.1) = 0.547. Curve b (UK NA NA.2.17, h/b ≤ 2), α_LT = 0.34.

[p537] Φ_LT = 0.5[1 + 0.34 × 0.147 + 0.75 × 0.299] = 0.637; χ_LT = 1/(0.637 + 0.426) = 0.9403 (Eq. 6.57).

[p538] f = 1 − 0.5 × (1 − 0.874) × [1 − 2.0 × (0.547 − 0.8)²] = 0.945; χ_LT,mod = 0.9403/0.945 = 0.9951 (Eq. 6.58).

[p539] M_b,Rd = 0.9951 × 201.3 = 200.3 kNm; 40/200.3 = 0.20 ✓

[p540] Member interaction for the upper segment (6.3.3, Annex B)

[p541] Table B.3: C_my = 0.6 + 0.4 × 0 = 0.6 (full length); C_mz = C_mLT = 0.6 + 0.4 × 0.5 = 0.8 (upper segment).

[p542] n_y = 600/1584.4 = 0.3787; n_z = 600/1620.6 = 0.3702; M_y,Ed/(χ_LT M_y,Rk) = 40/200.3 = 0.200; M_z,Ed/M_z,Rk = 12/93.7 = 0.128.

[p543] k_yy = 0.6[1 + (0.881 − 0.2) × 0.3787] = 0.755 (cap 0.782). k_zz = 0.8[1 + (2 × 0.758 − 0.6) × 0.3702] = 1.071 (cap 1.215). k_yz = 0.6k_zz = 0.643.

[p544] k_zy = 1 − 0.1 × 0.758 × 0.3702/(0.8 − 0.25) = 0.949 (floor 0.933, Table B.2).

[p545] Eq. 6.61: 0.3787 + 0.755 × 0.200 + 0.643 × 0.128 = 0.3787 + 0.151 + 0.082 = 0.61 ✓

[p546] Eq. 6.62: 0.3702 + 0.949 × 0.200 + 1.071 × 0.128 = 0.3702 + 0.190 + 0.137 = 0.70 ✓ (governs)

[p547] The lower segment has the same axial terms but moments of at most 20 and 6 kNm, so it is less critical. Taking C1 = 1.0 instead of 1.31 would give M_b,Rd = 182.2 kNm and Eq. 6.62 = 0.72.

[p548] Check summary

[p549] Conclusion. The 203 × 203 × 52 UKC in S355 is adequate, with Eq. 6.62 governing at 0.70 in the upper segment. The mid-height restraint brings minor-axis buckling level with major-axis buckling (0.37 against 0.38). It also raises C_mz and C_mLT to 0.8 for the shorter segment.

[p550] Connections (CN1–CN5)

[p551] CN1 — Fin plate connection: 406 × 178 × 60 UKB to the flange of a 254 × 254 × 89 UKC

[p552] Result: adequate for both load cases. Under V_Ed = 250 kN, bearing of the bolts on the beam web governs at 0.91 (V_Rd = 276.1 kN), with bolt shear next at 0.88. Under the 80 kN tying force, bearing of the bolts on the beam web governs, at 0.22.

[p553] Route and interpretation

[p554] Route: the SCI P358 (Green Book) fin plate procedure, built on BS EN 1993-1-8 and its UK NA. Detailing for ductility and rotation → shear: bolt group, fin plate, beam web, welds, column flange → tying: bolts, bearing, plate and web tension and block tearing, welds.

[p555] The joint is nominally pinned (BS EN 1993-1-8, 5.2.2.2), with the hinge at the column face. The bolt group therefore carries V_Ed plus a moment V_Ed z, where z = 50 mm from the column-flange face to the bolt line.

[p556] Shear and tying are separate load cases, as the task states, and are not combined.

[p557] The beam is unnotched (the plate top is 50 mm below the beam top), so notch and beam-web block-shear checks do not arise. On the beam web, the top bolt is 90 mm below the beam top, and the bolt line is e2,b = 50 − 10 = 40 mm from the beam end.

[p558] Partial factors, as listed in SCI AD 388: γ_M2 = 1.25 for bolts, bearing and welds (UK NA to BS EN 1993-1-8); γ_M2 = 1.1 for net-section and block-tearing fracture (UK NA to BS EN 1993-1-1); γ_M,u = 1.1 for tying, the value used in P358 for structural integrity; γ_M0 = 1.0.

[p559] Materials and geometry

[p560] Fin plate S275, t_p = 10 mm → f_y,p = 275 N/mm², f_u,p = 410 N/mm² (BS EN 10025-2). Beam web S275: f_y = 275 N/mm² (t_f = 12.8 mm), f_u = 410 N/mm². Column flange S275, t_f = 17.3 mm → f_y = 265 N/mm², f_u = 410 N/mm².

[p561] Bolts M20 class 8.8: f_ub = 800 N/mm², A_s = 245 mm², normal clearance holes d₀ = 22 mm.

[p562] Plate 290 × 100 × 10: n = 4 bolts in one line, p₁ = 70 mm, e₁ = 40 mm at top and bottom, e₂ = 50 mm to the free edge, z = 50 mm.

[p563] Beam (Blue Book): h_b = 406.4 mm, t_w = 7.9 mm, A_v = 3458 mm² (6.2.6(3)a).

[p564] Detailing for ductility and rotation (P358; BS EN 1993-1-8 Table 3.3)

[p565] Ductility: t_p = 10 mm ≤ 0.5d = 10 mm and t_w = 7.9 mm ≤ 10 mm ✓. Bearing deformation then precedes bolt shear failure, so the joint can rotate.

[p566] Nominal torsional restraint: h_p = 290 mm ≥ 0.6h_b = 243.8 mm ✓, with the plate near the top flange. Beam-end gap 10 mm ✓.

[p567] Spacing: e₁ = 40, e₂ = 50 and e2,b = 40 mm ≥ 1.2d₀ = 26.4 mm; p₁ = 70 mm ≥ 2.2d₀ = 48.4 mm ✓.

[p568] Short plate: z = 50 mm ≤ t_p/0.15 = 66.7 mm, so lateral–torsional buckling of the plate does not govern.

[p569] Shear: bolt group with eccentricity

[p570] For one vertical line, α = 0 and β = 6z/[n(n + 1)p₁] = 6 × 50/(4 × 5 × 70) = 0.214, so βn = 0.857.

[p571] Bolt shear: F_v,Rd = α_v f_ub A_s/γ_M2 = 0.6 × 800 × 245/1.25 = 94.08 kN (BS EN 1993-1-8 Table 3.4). V_Rd = nF_v,Rd/√[(1 + αn)² + (βn)²] = 4 × 94.08/√(1 + 0.857²) = 285.7 kN; 250/285.7 = 0.88 ✓

[p572] Bearing on the plate, vertical: α_b = min(e₁/3d₀, p₁/3d₀ − 0.25, f_ub/f_u, 1.0) = min(0.606, 0.811, 1.95, 1.0) = 0.606 and k₁ = min(2.8e₂/d₀ − 1.7, 2.5) = 2.5, so F_b,ver,Rd = 2.5 × 0.606 × 410 × 20 × 10/1.25 = 99.4 kN.

[p573] Bearing on the plate, horizontal: α_b = e₂/3d₀ = 0.758 and k₁ = min(2.8e₁/d₀ − 1.7, 1.4p₁/d₀ − 1.7, 2.5) = 2.5, so F_b,hor,Rd = 124.2 kN. V_Rd = n/√[(1/F_b,ver,Rd)² + (βn/F_b,hor,Rd)²] = 4/√[(1/99.4)² + (0.857/124.2)²] = 327.9 kN; 0.76 ✓

[p574] Bearing on the beam web, vertical: α_b = min(90/66, 0.811, 1.0) = 0.811 and k₁ = min(2.8 × 40/22 − 1.7, 2.5) = 2.5, so F_b,ver,Rd = 2.5 × 0.811 × 410 × 20 × 7.9/1.25 = 105.0 kN.

[p575] Bearing on the beam web, horizontal: α_b = e2,b/3d₀ = 40/66 = 0.606 and k₁ = 2.5, so F_b,hor,Rd = 78.5 kN. V_Rd = 4/√[(1/105.0)² + (0.857/78.5)²] = 276.1 kN; 250/276.1 = 0.91 ✓ (governs)

[p576] Shear: fin plate

[p577] Gross shear: V_Rd,g = (h_p t_p/1.27) f_y,p/(√3γ_M0) = (290 × 10/1.27) × 275/√3 = 362.5 kN; 0.69 ✓. The 1.27 factor allows for the coexisting nominal moment.

[p578] Net shear: A_v,net = t_p(h_p − nd₀) = 10 × (290 − 88) = 2020 mm²; V_Rd,n = 2020 × 410/(√3 × 1.1) = 434.7 kN; 0.58 ✓

[p579] Block tearing (BS EN 1993-1-8 3.10.2(3), Eq. 3.10): A_nt = t_p(e₂ − d₀/2) = 390 mm² and A_nv = t_p[h_p − e₁ − (n − 0.5)d₀] = 1730 mm². V_eff,2,Rd = 0.5 × 410 × 390/1.1 + 275 × 1730/√3 = 72.7 + 274.7 = 347.4 kN; 0.72 ✓

[p580] Bending: h_p = 290 mm ≥ 2.73z = 136.5 mm, so plate bending need not be checked.

[p581] Short plate (z ≤ t_p/0.15): V_Rd = W_el,p f_y,p/(zγ_M0) = (10 × 290²/6) × 275/50 = 770.9 kN ✓

[p582] Shear: beam web

[p583] Gross: V_Rd,g = A_v f_y/(√3γ_M0) = 3458 × 275/√3 = 549.0 kN; 0.46 ✓

[p584] Net: A_v,net = 3458 − 4 × 22 × 7.9 = 2763 mm²; V_Rd,n = 2763 × 410/(√3 × 1.1) = 594.5 kN; 0.42 ✓

[p585] Welds and supporting column flange

[p586] P358 makes fin plate welds full strength: throat a ≥ 0.5t_p = 5 mm, and the 8 mm leg gives a = 0.7 × 8 = 5.6 mm ✓.

[p587] Direct check by the simplified method (BS EN 1993-1-8 4.5.3.3): a = 0.7 × 8 = 5.6 mm; l_eff = 290 − 2 × 5.6 = 278.8 mm; f_vw,d = f_u/(√3β_wγ_M2) = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm²; F_w,Rd = 222.8 × 5.6 = 1247.6 N/mm.

[p588] Per weld: vertical V/(2l_eff) = 448.4 N/mm; horizontal from M = 250 × 0.050 = 12.5 kNm is M/(2l_eff²/6) = 482.4 N/mm; resultant 658.6 N/mm; 0.53 ✓

[p589] Column flange, applying P358's supporting-web checks conservatively: local shear h_p t_f f_y/(√3γ_M0) = 290 × 17.3 × 265/√3 = 767.6 kN (0.33) ✓; punching t_p ≤ t_f f_u/f_y,p = 17.3 × 410/275 = 25.8 mm ✓

[p590] Tying, F_Ed = 80 kN (f_u and γ_M,u = 1.1)

[p591] In block tearing under tying, the tension plane runs along the bolt line, A_nt = t(n − 1)(p₁ − d₀), and the two shear planes run from the end bolts to the loaded edge, A_nv = 2t(e − d₀/2). P358 uses the concentric form, BS EN 1993-1-8 Eq. 3.9, with no 0.5 factor on the tension term, since each bolt carries an equal share of the tie force. A second block that runs out through the plate end (A_nt = t[(n − 1)p₁ − (n − 0.5)d₀ + e₁], A_nv = t(e₂ − d₀/2)) gives 706.7 kN for the plate and does not govern.

[p592] Check summary, shear case

[p593] Conclusion. The fin plate connection is adequate: 0.91 in shear, governed by bolt bearing on the 7.9 mm beam web, and 0.22 under tying. The plate thickness sits exactly at the 0.5d ductility limit, which is what allows the joint to rotate as the pinned design assumes.

[p594] CN2 — Fin plate connection: notched 356 × 171 × 51 UKB to the web of a 533 × 210 × 92 UKB

[p595] Result: adequate for both load cases. Under V_Ed = 150 kN, bearing of the bolts on the 7.4 mm beam web governs at 0.89 (V_Rd = 168.9 kN), followed by bolt shear at 0.78 and block tearing of the notched web at 0.71. Under the 60 kN tying force, bearing on the beam web again governs, at 0.24.

[p596] Route and interpretation

[p597] Route: the SCI P358 fin plate procedure with BS EN 1993-1-8 and its UK NA. Detailing → shear: bolt group, fin plate, notched beam web (shear, block tearing, bending at the notch, notch stability), welds, supporting primary-beam web → tying: bolts, bearing, plate and web tension and block tearing, welds.

[p598] The joint is nominally pinned, so the bolt group carries V_Ed plus V_Ed z, with z = 50 mm from the face of the primary web to the bolt line. Shear and tying are separate load cases.

[p599] Notch geometry: the top bolt is 70 + 40 = 110 mm below the beam top, so its distance to the notch edge, which is now the top edge of the web, is e1,b = 110 − 50 = 60 mm. The bolt line is e2,b = 50 − 10 = 40 mm from the beam end. The plate (70–290 mm below the beam top) lies wholly within the web below the notch.

[p600] P358 takes the reaction at the face of the supporting web, so the critical notched section, at the end of the notch, carries M = V_Ed(g_h + l_n).

[p601] P358's notch stability limits assume the secondary beam is laterally restrained, for example by the floor. That is assumed here.

[p602] Partial factors as for CN1 (SCI AD 388): γ_M2 = 1.25 for bolts, bearing and welds; 1.1 for net-section and block-tearing fracture; γ_M,u = 1.1 for tying; γ_M0 = 1.0.

[p603] Materials and geometry

[p604] All steel is S275 (BS EN 10025-2), with f_u = 410 N/mm² and f_y = 275 N/mm²: fin plate t_p = 10 mm; secondary beam t_f = 11.5 mm; primary beam t_f = 15.6 mm and t_w = 10.1 mm, all ≤ 16 mm.

[p605] Bolts M20 class 8.8: f_ub = 800 N/mm², A_s = 245 mm², d₀ = 22 mm.

[p606] Plate 220 × 100 × 10: n = 3 bolts in one line, p₁ = 70 mm, e₁ = 40 mm, e₂ = 50 mm, z = 50 mm.

[p607] 356 × 171 × 51 UKB (Blue Book): h_b = 355.0 mm, b = 171.5 mm, t_w = 7.4 mm, t_f = 11.5 mm, r = 10.2 mm. 533 × 210 × 92 UKB: b = 209.3 mm, t_w = 10.1 mm, t_f = 15.6 mm, r = 12.7 mm, d = 476.5 mm.

[p608] Detailing (P358; BS EN 1993-1-8 Table 3.3)

[p609] Ductility: t_p = 10 mm ≤ 0.5d = 10 mm, and t_w = 7.4 mm ≤ 10 mm ✓.

[p610] h_p = 220 mm ≥ 0.6h_b = 213.0 mm ✓.

[p611] Spacing: e₁ = 40, e₂ = 50, e2,b = 40 and e1,b = 60 mm ≥ 1.2d₀ = 26.4 mm; p₁ = 70 mm ≥ 2.2d₀ = 48.4 mm ✓.

[p612] Short plate: z = 50 mm ≤ t_p/0.15 = 66.7 mm, and h_p ≥ 2.73z = 136.5 mm, so neither plate bending nor plate buckling governs.

[p613] The notch clears the primary-beam flange: depth 50 mm > t_f + r = 28.3 mm; length 120 mm > (209.3 − 10.1)/2 − 10 = 89.6 mm.

[p614] Shear: bolt group with eccentricity

[p615] α = 0 and β = 6z/[n(n + 1)p₁] = 6 × 50/(3 × 4 × 70) = 0.357, so βn = 1.071.

[p616] Bolt shear: F_v,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN. V_Rd = 3 × 94.08/√(1 + 1.071²) = 282.2/1.466 = 192.6 kN; 150/192.6 = 0.78 ✓

[p617] Bearing on the plate, vertical: α_b = min(40/66, 70/66 − 0.25, 1.95, 1.0) = 0.606 and k₁ = min(2.8 × 50/22 − 1.7, 2.5) = 2.5, so F_b,ver,Rd = 2.5 × 0.606 × 410 × 20 × 10/1.25 = 99.4 kN.

[p618] Bearing on the plate, horizontal: α_b = 50/66 = 0.758 and k₁ = min(3.39, 2.75, 2.5) = 2.5, so F_b,hor,Rd = 124.2 kN. V_Rd = 3/√[(1/99.4)² + (1.071/124.2)²] = 226.4 kN; 0.66 ✓

[p619] Bearing on the beam web, vertical (towards the notch edge): α_b = min(60/66 = 0.909, 0.811, 1.0) = 0.811 and k₁ = min(2.8 × 40/22 − 1.7, 2.5) = 2.5, so F_b,ver,Rd = 2.5 × 0.811 × 410 × 20 × 7.4/1.25 = 98.4 kN.

[p620] Bearing on the beam web, horizontal: α_b = 40/66 = 0.606 and k₁ = min(2.8 × 60/22 − 1.7, 2.75, 2.5) = 2.5, so F_b,hor,Rd = 73.6 kN. V_Rd = 3/√[(1/98.4)² + (1.071/73.6)²] = 168.9 kN; 150/168.9 = 0.89 ✓ (governs)

[p621] Shear: fin plate

[p622] Gross shear: (220 × 10/1.27) × 275/√3 = 275.0 kN; 0.55 ✓

[p623] Net shear: A_v,net = 10 × (220 − 3 × 22) = 1540 mm²; 1540 × 410/(√3 × 1.1) = 331.4 kN; 0.45 ✓

[p624] Block tearing (BS EN 1993-1-8 Eq. 3.10): A_nt = 10 × (50 − 11) = 390 mm² and A_nv = 10 × (220 − 40 − 2.5 × 22) = 1250 mm². V_Rd = 0.5 × 410 × 390/1.1 + 275 × 1250/√3 = 72.7 + 198.5 = 271.1 kN; 0.55 ✓

[p625] Short plate: V_Rd = W_el,p f_y,p/(zγ_M0) = (10 × 220²/6) × 275/50 = 443.7 kN; 0.34 ✓

[p626] Shear and bending: notched beam web

[p627] The tee below the notch is 355.0 − 50 = 305.0 mm deep. A_Tee = 171.5 × 11.5 + 7.4 × 293.5 + 0.429 × 10.2² = 1972.3 + 2171.9 + 44.7 = 4188.8 mm². Its elastic neutral axis is 84.9 mm above the bottom face and I = 3988 cm⁴, so at the top of the stem W_el,N = 3988 × 10⁴/(305.0 − 84.9) = 181.2 cm³.

[p628] Shear area (P358): A_v,N = A_Tee − bt_f + (t_w + 2r)t_f/2 = 4188.8 − 1972.3 + (7.4 + 20.4) × 11.5/2 = 2376.4 mm². V_pl,N,Rd = 2376.4 × 275/√3 = 377.3 kN; 0.40 ✓

[p629] Net shear at the bolt line: 2376.4 − 3 × 22 × 7.4 = 1888.0 mm²; 1888.0 × 410/(√3 × 1.1) = 406.3 kN; 0.37 ✓

[p630] Block tearing (Eq. 3.10): A_nt = t_w(e2,b − d₀/2) = 7.4 × 29 = 214.6 mm² and A_nv = t_w[e1,b + (n − 1)p₁ − (n − 0.5)d₀] = 7.4 × (60 + 140 − 55) = 1073.0 mm². V_Rd = 0.5 × 410 × 214.6/1.1 + 275 × 1073.0/√3 = 40.0 + 170.4 = 210.4 kN; 0.71 ✓

[p631] Bending at the notch: V_Ed = 150 kN ≤ 0.5V_pl,N,Rd = 188.7 kN, so shear is low and M_c,N,Rd = f_y W_el,N/γ_M0 = 275 × 181.2 × 10³ = 49.8 kNm. M_Ed = 150 × (10 + 120)/1000 = 19.5 kNm; 0.39 ✓

[p632] Local stability (P358, S275, single top notch): h_b/t_w = 355.0/7.4 = 48.0 ≤ 54.3, so the limit is l_n ≤ h_b, and 120 ≤ 355 mm ✓; d_nt = 50 mm ≤ h_b/2 = 177.5 mm ✓. No further notch stability check is needed, on the stated restraint assumption.

[p633] Welds and supporting primary-beam web

[p634] Full-strength rule (P358): throat a ≥ 0.5t_p = 5 mm, and the 8 mm leg gives a = 5.6 mm ✓.

[p635] Direct check (BS EN 1993-1-8 4.5.3.3): l_eff = 220 − 2 × 5.6 = 208.8 mm and F_w,Rd = 1247.6 N/mm, as for CN1. Vertical V/(2l_eff) = 359.2 N/mm; horizontal from M = 150 × 0.050 = 7.5 kNm is M/(2l_eff²/6) = 516.1 N/mm; resultant 628.8 N/mm; 0.50 ✓

[p636] Local shear of the primary web (P358), conservatively with all of V_Ed on one plane: h_p t_w2 f_y/(√3γ_M0) = 220 × 10.1 × 275/√3 = 352.8 kN; 0.43 ✓

[p637] Punching: t_p ≤ t_w2 f_u/f_y,p = 10.1 × 410/275 = 15.1 mm ✓

[p638] Tying, F_Ed = 60 kN (f_u and γ_M,u = 1.1)

[p639] Block tearing uses the P358 concentric form (BS EN 1993-1-8 Eq. 3.9). Case 1 has the tension plane along the bolt line and two shear planes running to the loaded edge. Case 2 is a block that runs out through the plate end or, in the beam web, through the notch edge.

[p640] P358's fin plate procedure has no tying check for a supporting beam web. As an indicative check, the P358 column-web yield-line expression (Check 14 of the end plate procedure) is applied to the primary web, with the loaded patch taken as the weld footprint: β₁ = (t_p + 2s)/d = 26/476.5 = 0.055, γ₁ = 0 and, conservatively, η₁ = 0. With M_pl,u = f_u t_w²/(4γ_M,u) = 410 × 10.1²/4.4 = 9505.5 Nmm/mm, F_Rd,u = 8M_pl,u/(1 − β₁) × 1.5√(1 − β₁) = 117.3 kN ≥ 60 kN (0.51) ✓.

[p641] Check summary, shear case

[p642] Conclusion. The notched fin plate connection is adequate: 0.89 in shear, governed by bolt bearing on the 7.4 mm beam web, and 0.24 under tying. The notch lies within P358's stability limits, so no stiffening is needed, provided the secondary beam is laterally restrained.

[p643] CN3 — Partial-depth end plate: 457 × 191 × 67 UKB to the web of a 305 × 305 × 118 UKC

[p644] Result: adequate for both load cases. Under V_Ed = 300 kN, shear of the beam web over the plate depth governs at 0.85 (V_Rd = 352.2 kN), followed by the welds at 0.57. Under the 90 kN tying force, the column web governs at 0.33, or 0.47 on the most conservative yield-line assumption.

[p645] Route and interpretation

[p646] Route: the SCI P358 procedure for flexible partial-depth end plates, with BS EN 1993-1-8 and its UK NA. Detailing → shear: bolt group, end plate, beam web, welds, column web → tying: end plate as a T-stub, bolts, beam web, welds, column web yield lines.

[p647] The joint is nominally pinned. The two bolt lines are symmetric about the beam web, so the bolt group carries V_Ed without eccentricity. P358 limits each bolt to 0.8F_v,Rd to allow for incidental tension from plate deformation.

[p648] Shear and tying are separate load cases.

[p649] The plate runs from 50 to 340 mm below the beam top and is welded to the beam web only.

[p650] The column's axial load is not given, so the P358 column-web tying expression is used as printed.

[p651] The column's f_y = 265 N/mm² is taken from its 18.7 mm flange, which is conservative for the 12.0 mm web.

[p652] Partial factors as for CN1.

[p653] Materials and geometry

[p654] All steel is S275 (BS EN 10025-2) with f_u = 410 N/mm². End plate t_p = 10 mm and beam t_f = 12.7 mm give f_y = 275 N/mm²; column f_y = 265 N/mm².

[p655] Bolts M20 class 8.8: f_ub = 800 N/mm², A_s = 245 mm², d₀ = 22 mm.

[p656] Plate 290 × 150 × 10: two lines of four bolts (n = 8), p₁ = 70 mm, e₁ = 40 mm, p₃ = 90 mm, e₂ = 30 mm. Fillet welds 6 mm on both sides of the web: a = 4.2 mm.

[p657] 457 × 191 × 67 UKB (Blue Book): h_b = 453.4 mm, t_w = 8.5 mm, t_f = 12.7 mm, r = 10.2 mm. 305 × 305 × 118 UKC: t_w = 12.0 mm, d_c = 246.7 mm between fillets.

[p658] Detailing (P358; BS EN 1993-1-8 Table 3.3)

[p659] h_p = 290 mm ≥ 0.6h_b = 272.0 mm ✓, for nominal torsional restraint. The plate starts below the beam's root radius (t_f + r = 22.9 mm).

[p660] Ductility: t_p = 10 mm ≤ 0.36d√(f_ub/f_y,p) = 0.36 × 20 × √(800/275) = 12.3 mm ✓ (BS EN 1993-1-8 6.4.2(2), Eq. 6.32).

[p661] Spacing: e₁ = 40 and e₂ = 30 mm ≥ 1.2d₀ = 26.4 mm; p₁ = 70 mm ≥ 2.2d₀ = 48.4 mm; p₃ = 90 mm ≥ 2.4d₀ = 52.8 mm ✓. The 150 mm plate fits within the 246.7 mm flat of the column web ✓.

[p662] End plate bending: h_p = 290 mm ≥ 1.36p₃ = 122.4 mm, so plate bending need not be checked. This is the end-plate form of the 2.73z rule, with z = p₃/2.

[p663] Rotation (engineering judgement): the bottom flange is 453.4 − 50 − 290 = 113.4 mm below the plate, so the beam can rotate about 10/113.4 = 0.088 rad before its bottom flange touches the column web. That is well above the end rotation of a simply supported beam.

[p664] Welds (P358): a ≥ 0.40t_w = 3.4 mm for an S275 beam; a = 4.2 mm ✓.

[p665] Shear: bolt group

[p666] F_v,Rd = 94.08 kN, so 0.8F_v,Rd = 75.26 kN.

[p667] Bearing on the end plate: k₁ = min(2.8 × 30/22 − 1.7, 1.4 × 90/22 − 1.7, 2.5) = min(2.118, 4.03, 2.5) = 2.118. Top bolts: α_b = e₁/3d₀ = 0.606, so F_b,Rd = 2.118 × 0.606 × 410 × 20 × 10/1.25 = 84.2 kN. Inner bolts: α_b = p₁/3d₀ − 0.25 = 0.811, so F_b,Rd = 112.6 kN.

[p668] Bearing on the column web, which has no free edge near the bolts: k₁ = 2.5 and α_b = 0.811, so F_b,Rd = 2.5 × 0.811 × 410 × 20 × 12.0/1.25 = 159.5 kN.

[p669] Every bearing value exceeds 0.8F_v,Rd, so each bolt is limited to 75.26 kN: V_Rd = 8 × 75.26 = 602.1 kN; 300/602.1 = 0.50 ✓

[p670] Shear: end plate (two shear planes)

[p671] Gross shear: 2 × (290 × 10/1.27) × 275/√3 = 725.1 kN; 0.41 ✓

[p672] Net shear: A_v,net = 10 × (290 − 4 × 22) = 2020 mm² per plane; 2 × 2020 × 410/(√3 × 1.1) = 869.4 kN; 0.35 ✓

[p673] Block tearing, using the conservative Eq. 3.10 form: A_nt = 10 × (30 − 11) = 190 mm² and A_nv = 10 × (290 − 40 − 3.5 × 22) = 1730 mm². V_Rd = 2 × (0.5 × 410 × 190/1.1 + 275 × 1730/√3) = 2 × (35.4 + 274.7) = 620.2 kN; 0.48 ✓

[p674] Shear: beam web and welds

[p675] Beam web over the plate depth (P358): A_v = 0.9h_p t_w = 0.9 × 290 × 8.5 = 2218.5 mm². V_Rd = 2218.5 × 275/√3 = 352.2 kN; 300/352.2 = 0.85 ✓ (governs)

[p676] Welds (BS EN 1993-1-8 4.5.3.3): l_eff = 290 − 2 × 4.2 = 281.6 mm per side; F_w,Rd = 222.8 × 4.2 = 935.7 N/mm. V_w,Rd = 2 × 281.6 × 935.7 = 527.0 kN; 0.57 ✓

[p677] Column web

[p678] Local shear along each bolt line, which carries V_Ed/2 = 150 kN: gross h_p t_w f_y/(√3γ_M0) = 290 × 12.0 × 265/√3 = 532.4 kN; net t_w(h_p − n₁d₀)f_u/(√3γ_M2) = 12.0 × 202 × 410/(√3 × 1.1) = 521.6 kN; 0.29 ✓. Even if one line took all of V_Ed, the ratio would be 0.58.

[p679] Bearing on the column web is covered above (159.5 kN per bolt).

[p680] Tying, F_Ed = 90 kN (f_u and γ_M,u = 1.1)

[p681] The end plate acts as a T-stub (P358):

[p682] m = (p₃ − t_w − 2 × 0.8a√2)/2 = (90 − 8.5 − 9.5)/2 = 36.0 mm; n = min(e₂, 1.25m) = 30 mm; e_w = d_w/4 = 37/4 = 9.25 mm, from the washer diameter.

[p683] Σl_eff = 2e₁ + (n₁ − 1)p₁ = 80 + 210 = 290 mm. p₁ = 70 mm is within the P358 cap p₃ − t_w − 2√2a + d₀ = 91.6 mm.

[p684] M_pl,u = 0.25Σl_eff t_p² f_u/γ_M,u = 0.25 × 290 × 10² × 410/1.1 = 2.702 kNm, and F_t,Rd,u = 0.9 × 800 × 245/1.1 = 160.4 kN per bolt.

[p685] Column web (P358 Check 14): F_Rd,u = [8M_pl,Rd,u/(1 − β₁)] × [η₁ + 1.5(1 − β₁)^0.5(1 − γ₁)^0.5], with M_pl,Rd,u = f_u t_w²/(4γ_M,u) = 410 × 12.0²/4.4 = 13 418 Nmm/mm, β₁ = p₃/d_c = 90/246.7 = 0.365 and γ₁ = d₀/d_c = 22/246.7 = 0.089. η₁ is taken conservatively as the bolt-group length net of holes, [(n₁ − 1)p₁ − n₁d₀]/d_c = (210 − 88)/246.7 = 0.495. Then F_Rd,u = (8 × 13 418/0.635) × (0.495 + 1.141) = 276.4 kN; 0.33 ✓. With η₁ = 0, F_Rd,u = 192.8 kN, still 0.47 ✓.

[p686] Check summary, shear case

[p687] Conclusion. The partial-depth end plate is adequate: 0.85 in shear, governed by the beam web over the 290 mm plate depth, and 0.33 under tying, governed by the column web. The 10 mm plate on 90 mm cross-centres gives the flexibility that the pinned assumption needs.

[p688] CN4 — Full-depth end plate: 533 × 210 × 82 UKB to the flange of a 356 × 368 × 153 UKC

[p689] Result: adequate for both load cases. Under V_Ed = 750 kN, the bolt group governs at 0.83 (V_Rd = 903.2 kN), followed by beam shear at 0.67 (0.76 counting the web alone) and the web welds at 0.65. Under the 150 kN tying force, bending of the end plate governs at 0.41, on a conservative effective length.

[p690] Route and interpretation

[p691] Route: the SCI P358 procedure for flexible full-depth end plates, with BS EN 1993-1-8 and its UK NA. Detailing → shear: bolt group, end plate, beam, welds → tying: end plate as a T-stub, bolts, beam web, welds, column flange as a T-stub (BS EN 1993-1-8 6.2.6.4).

[p692] The joint is nominally pinned, and the bolt lines are symmetric about the web, so the shear on the bolt group is concentric. Each bolt is limited to 0.8F_v,Rd (P358).

[p693] Plate position: the top bolt row is 90 mm below the plate top and 82 mm below the beam top, so the plate projects 8 mm above the top flange. The prompt does not give the plate's bottom edge. The same 8 mm projection is assumed below the bottom flange, giving h_p = 528.3 + 2 × 8 = 544.3 mm and a bottom edge distance of 544.3 − 440 = 104.3 mm. This assumption affects only the plate shear checks, which are far from critical.

[p694] The plate is welded all round, but the shear is assigned to the web welds alone, which is conservative.

[p695] The welds join an S355 beam to an S275 plate, so f_u = 410 N/mm² and β_w = 0.85 of the weaker part are used (BS EN 1993-1-8 4.5.3.2 and Table 4.1).

[p696] Shear and tying are separate load cases. Partial factors as for CN1.

[p697] Materials and geometry

[p698] Beam S355, t_f = 13.2 mm → f_y = 355 N/mm², f_u = 470 N/mm². Column S355, t_f = 20.7 mm → f_y = 345 N/mm², f_u = 470 N/mm². End plate S275, t_p = 12 mm → f_y = 275 N/mm², f_u = 410 N/mm² (BS EN 10025-2).

[p699] 12 M20 class 8.8 bolts in two lines of six: p₁ = 70 mm, p₃ = 140 mm, e₂ = 55 mm, e₁ = 90 mm at the top. Fillet welds 8 mm: a = 5.6 mm.

[p700] 533 × 210 × 82 UKB (Blue Book): h_b = 528.3 mm, b = 208.8 mm, t_w = 9.6 mm, t_f = 13.2 mm, r = 12.7 mm, d = 476.5 mm, A = 105 cm². 356 × 368 × 153 UKC: b = 370.5 mm, t_w = 12.3 mm, t_f = 20.7 mm, r = 15.2 mm.

[p701] Detailing (P358; BS EN 1993-1-8 Table 3.3)

[p702] Ductility: t_p = 12 mm ≤ 0.36d√(f_ub/f_y,p) = 12.3 mm ✓ (BS EN 1993-1-8 Eq. 6.32). This is the thickest plate the criterion allows for S275 with M20 bolts.

[p703] Spacing: p₃ = 140 mm ≥ 2.4d₀ = 52.8 mm; e₂ = 55 and e₁ = 90 mm ≥ 1.2d₀ = 26.4 mm; p₁ = 70 mm ≥ 2.2d₀ = 48.4 mm ✓.

[p704] The 250 mm plate projects (250 − 208.8)/2 = 20.6 mm beyond each flange tip for the welds, and fits on the 370.5 mm column flange ✓. The top row is 82 − 13.2 = 68.8 mm below the inside face of the top flange, which leaves room to tighten the bolts.

[p705] End plate bending: h_p ≥ 1.36p₃ = 190.4 mm, so it need not be checked.

[p706] Welds (P358): a ≥ 0.48t_w = 4.6 mm for an S355 beam; a = 5.6 mm ✓.

[p707] Shear: bolt group

[p708] Bearing on the end plate: k₁ = min(2.8 × 55/22 − 1.7, 1.4 × 140/22 − 1.7, 2.5) = 2.5. Top row: α_b = min(90/66, 1.0) = 1.0, so F_b,Rd = 2.5 × 1.0 × 410 × 20 × 12/1.25 = 196.8 kN. Other rows: α_b = 0.811, so F_b,Rd = 159.5 kN.

[p709] Bearing on the column flange: α_b = 0.811 and k₁ = 2.5, so F_b,Rd = 2.5 × 0.811 × 470 × 20 × 20.7/1.25 = 315.5 kN.

[p710] All bearing values exceed 0.8F_v,Rd = 75.26 kN: V_Rd = 12 × 75.26 = 903.2 kN; 750/903.2 = 0.83 ✓ (governs)

[p711] Shear: end plate, beam and welds

[p712] End plate, two shear planes: gross 2 × (544.3 × 12/1.27) × 275/√3 = 1633 kN (0.46); net 2 × 12 × (544.3 − 6 × 22) × 410/(√3 × 1.1) = 2129 kN (0.35). Block tearing in the conservative Eq. 3.10 form, with A_nt = 12 × 44 = 528 mm² and A_nv = 12 × (544.3 − 104.3 − 5.5 × 22) = 3828 mm²: 2 × (98.4 + 607.8) = 1412 kN (0.53) ✓

[p713] Beam shear (BS EN 1993-1-1 6.2.6(3)a): A_v = A − 2bt_f + (t_w + 2r)t_f = 10 500 − 2 × 208.8 × 13.2 + (9.6 + 25.4) × 13.2 = 5449.7 mm², not less than ηh_w t_w = 4818.2 mm² (η = 1.0, UK NA to BS EN 1993-1-5). V_pl,Rd = 5449.7 × 355/√3 = 1117.0 kN; 0.67 ✓. The web alone gives 4818.2 × 355/√3 = 987.5 kN; 0.76 ✓

[p714] Web welds: l_eff = 476.5 − 2 × 5.6 = 465.3 mm per side and F_w,Rd = 1247.6 N/mm, so V_w,Rd = 2 × 465.3 × 1247.6 = 1161.0 kN; 0.65 ✓

[p715] Tying, F_Ed = 150 kN (f_u and γ_M,u = 1.1)

[p716] End plate T-stub: m = (140 − 9.6 − 2 × 0.8 × 7.9)/2 = 58.9 mm; n = min(55, 1.25m = 73.6) = 55 mm; e_w = 9.25 mm. Σl_eff is taken conservatively as (n₁ − 1)p₁ = 350 mm, ignoring the end rows. M_pl,u = 0.25 × 350 × 12² × 410/1.1 = 4.696 kNm.

[p717] Column flange T-stub (BS EN 1993-1-8 6.2.6.4, unstiffened): m = (p₃ − t_wc)/2 − 0.8r_c = (140 − 12.3)/2 − 0.8 × 15.2 = 51.7 mm; n = min(e_min = 55, 1.25m = 64.6) = 55 mm. Conservatively, Σl_eff = 350 mm with f_y and γ_M0: M_pl = 0.25 × 350 × 20.7² × 345 = 12.94 kNm.

[p718] Check summary, shear case

[p719] Conclusion. The full-depth end plate is adequate: 0.83 in shear, governed by the 12 bolts at the P358 limit of 0.8F_v,Rd each, and 0.41 under tying on a conservative effective length. The 12 mm S275 plate sits just inside the 12.3 mm ductility limit, so a thicker plate should not be substituted.

[p720] CN5 — Bearing splice of a 305 × 305 × 118 UKC in S355

[p721] Result: adequate. Slip of the preloaded flange bolts at SLS governs at 0.94. At ULS, bolt shear governs at 0.76. The 25% rule and the tie are at 0.33 and 0.23. The 210 mm flange cover plates are narrower than the 307.4 mm column flange, which departs from the standard P358 detail but is acceptable because the edge and end distances satisfy Table 3.3.

[p722] Route and interpretation

[p723] Route: the SCI P358 procedure for bearing splices with external flange covers, with BS EN 1993-1-8 and its UK NA. Detailing → net tension test → flange cover plates and bolts in tension (ULS) → slip at SLS → direct bearing → web splice → 25% rule → tying.

[p724] The ends are prepared for full contact, so compression passes by direct bearing. The splice material has to carry any net tension, 25% of the maximum compression and the tie.

[p725] P358 assumes the flanges carry the moment and each flange carries half of the permanent axial load. Only the permanent part (N_Ed,G = 900 kN, as given) relieves tension, because the variable part may be absent.

[p726] P358 writes the flange force as M_Ed/h − N_Ed,G/2. Here the lever arm is taken as the distance between flange centroids, h − t_f = 295.8 mm, which is conservative: the overall depth of 314.5 mm would give 376.7 kN instead of 429.0 kN.

[p727] The flange bolts are preloaded M20 class 8.8 with class D surfaces (μ = 0.2). They are treated as category B (BS EN 1993-1-8 3.4.1): slip-resistant at SLS and bearing-type at ULS. The web bolts are not stated to be preloaded, so they are treated as category A.

[p728] The web cover plates are taken as a pair, one on each face of the web, so the web bolts act in double shear.

[p729] No column shear is given, so the web splice is checked for a nominal horizontal force of 2.5% of the column's axial resistance, the minimum adopted from the P358 splice guidance.

[p730] Partial factors: γ_M2 = 1.25 for bolts and bearing and 1.1 for net sections; γ_M3,ser = 1.1 for slip at SLS (UK NA to BS EN 1993-1-8); γ_M,u = 1.1 for tying.

[p731] Materials and geometry

[p732] Column S355, t_f = 18.7 mm → f_y = 345 N/mm², f_u = 470 N/mm². Cover plates S275, t ≤ 16 mm → f_y = 275 N/mm², f_u = 410 N/mm² (BS EN 10025-2).

[p733] 305 × 305 × 118 UKC (Blue Book): h = 314.5 mm, b = 307.4 mm, t_w = 12.0 mm, t_f = 18.7 mm, A = 150 cm².

[p734] Flange covers 630 × 210 × 15: on each side of the joint, three rows of two bolts (n = 6), p₁ = 90 mm, p₂ = 150 mm, e₂ = 30 mm, e₁ = 75 mm on the plate and 60 mm on the column. 75 + 2 × 90 + 60 = 315 mm per side.

[p735] Web covers 2 × 300 × 170 × 10: on each side, two rows of two bolts, p₁ = 75 mm, p₂ = 100 mm, e₁ = 40 mm on the column and 35 mm on the plate, e₂ = 35 mm.

[p736] Detailing (P358; BS EN 1993-1-8 Table 3.3)

[p737] Thickness: t_fp = 15 mm ≥ max(t_f/2 = 9.4, p₁/14 = 6.4, 10) mm ✓. Length: 630 mm ≥ 2b = 614.8 mm ✓. Web plate length: 300 mm ≥ 0.5h = 157.3 mm ✓.

[p738] Width: the standard P358 detail uses cover plates at least as wide as the column flange, b_fp ≥ 307.4 mm, and 210 mm is narrower. SCI guidance accepts a narrower plate provided the edge and end distances are checked against Table 3.3. They pass: e₂ = 30 mm on the plate and (307.4 − 150)/2 = 78.7 mm on the column flange, both ≥ 1.2d₀ = 26.4 mm ✓.

[p739] Compression members: p₁ = 90 mm ≤ min(14t, 200) = 200 mm ✓; p₂ = 150 and 100 mm ≥ 2.4d₀ = 52.8 mm ✓.

[p740] Long joint: L_j = 2 × 90 = 180 mm ≤ 15d = 300 mm, so β_Lf = 1.0 (BS EN 1993-1-8 3.8).

[p741] Net tension and flange force (ULS)

[p742] N_Ed,G h/2 = 900 × 0.3145/2 = 141.5 kNm < M_Ed = 260 kNm, so the tension flange is in net tension.

[p743] F_t,Ed = M_Ed/(h − t_f) − N_Ed,G/2 = 260/0.2958 − 900/2 = 879.0 − 450 = 429.0 kN.

[p744] Flange cover plate in tension

[p745] Gross: 210 × 15 × 275 = 866.3 kN.

[p746] Net (BS EN 1993-1-1 6.2.3): 0.9 × (210 − 2 × 22) × 15 × 410/1.1 = 0.9 × 2490 × 410/1.1 = 835.3 kN; 429.0/835.3 = 0.51 ✓

[p747] Block tearing (BS EN 1993-1-8 Eq. 3.9): A_nv = 2 × 15 × (75 + 2 × 90 − 2.5 × 22) = 6000 mm². With the two outer strips, A_nt = 2 × 15 × (30 − 11) = 570 mm², and the resistance is 410 × 570/1.1 + 275 × 6000/√3 = 212.5 + 952.6 = 1165.1 kN. The central block, A_nt = 15 × (150 − 22) = 1920 mm², gives 1668.3 kN ✓

[p748] Flange bolts at ULS (category B)

[p749] F_v,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN, single shear with the threads in the shear plane.

[p750] Bearing on the cover plate: α_b = min(75/66, 90/66 − 0.25, 1.95, 1.0) = 1.0 and k₁ = min(2.8 × 30/22 − 1.7, 1.4 × 150/22 − 1.7, 2.5) = 2.118, so F_b,Rd = 2.118 × 1.0 × 410 × 20 × 15/1.25 = 208.4 kN.

[p751] Bearing on the column flange, end row: α_b = 60/66 = 0.909 and k₁ = 2.5, so F_b,Rd = 2.5 × 0.909 × 470 × 20 × 18.7/1.25 = 319.6 kN.

[p752] Bolt shear governs: 6 × 94.08 = 564.5 kN; 429.0/564.5 = 0.76 ✓

[p753] Column flange net section: 0.9 × (307.4 − 44) × 18.7 × 470/1.1 = 1894 kN ✓

[p754] Slip at SLS (BS EN 1993-1-8 3.9)

[p755] F_p,C = 0.7f_ub A_s = 0.7 × 800 × 245 = 137.2 kN. F_s,Rd,ser = k_s nμF_p,C/γ_M3,ser = 1.0 × 1 × 0.2 × 137.2/1.1 = 24.95 kN per bolt, so 149.7 kN for six bolts.

[p756] F_t,ser = 145/0.2958 − 700/2 = 490.2 − 350 = 140.2 kN; 140.2/149.7 = 0.94 ✓ (governs)

[p757] Direct bearing and web splice

[p758] Compression flange: N_Ed/2 + M_Ed/(h − t_f) = 750 + 879.0 = 1629.0 kN ≤ bt_f f_y = 307.4 × 18.7 × 345 = 1983.2 kN; 0.82 ✓. The column itself is assumed to be verified in the member design.

[p759] Web splice, nominal horizontal shear 0.025N_c,Rd = 0.025 × 15 000 × 345 = 129.4 kN. Per bolt: double shear 2 × 94.08 = 188.2 kN; bearing on the two plates, towards the 35 mm edge (α_b = 35/66 = 0.530, k₁ = 2.5), 2 × 87.0 = 173.9 kN; bearing on the column web (α_b = 1.0, k₁ = 2.5), 225.6 kN. Two bolts per side give 2 × 173.9 = 347.9 kN; 0.37 ✓

[p760] 25% rule and tying

[p761] BS EN 1993-1-8 6.2.7.1(14) requires splice material for 25% of the maximum compression: 0.25 × 1500 = 375 kN, or 187.5 kN per flange.

[p762] Cover plate buckling over the 2 × 60 = 120 mm between the first rows: λ̄ = (120/(15/√12))/(93.9 × 0.924) = 0.32. Curve c gives χ = 0.94, so N_b,Rd = 0.94 × 866.3 = 813.7 kN; 0.23 ✓. Bolts: 564.5 kN; 0.33 ✓

[p763] Tying: 300 kN, taken as 150 kN per flange cover (P358), with f_u and γ_M,u = 1.1. Bolts: 6 × 106.9 = 641.5 kN; 0.23 ✓. Bearing on the plate is 236.9 kN per bolt, above F_v,u. Plate net section: 835.3 kN; 0.18 ✓

[p764] Sensitivity. If the relieving permanent load is taken unfactored (γ_G,inf = 1.0, using the SLS value of 700 kN), F_t,Ed = 879.0 − 350 = 529.0 kN. The bolts are then at 0.94 and the plate net section at 0.63, so the splice is still adequate.

[p765] Check summary

[p766] Conclusion. The splice is adequate: 0.94 for slip at SLS and 0.76 at ULS. Slip is the check to watch. The narrower-than-standard cover plates are acceptable on edge distances, but plates matching the 307.4 mm flange would give the standard P358 detail.

[p767] Sources

[p768] Standards and guidance used (first-generation Eurocodes):

[p769] BS EN 1990:2002+A1:2005 and its UK National Annex (favourable permanent actions, CN5 sensitivity).

[p770] BS EN 1993-1-1:2005+A1:2014 and NA+A1:2014 to BS EN 1993-1-1 (UK National Annex), including Annex B.

[p771] BS EN 1993-1-5:2006 and its UK National Annex (η = 1.0; transverse forces in BM5).

[p772] BS EN 1993-1-8:2005 and its UK National Annex (bolts, bearing, slip resistance, block tearing, welds, T-stubs, joint classification, splices).

[p773] BS EN 10025-2:2004 Table 7 and BS EN 10210-1: yield and tensile strength by thickness. BS EN 10365:2017 section dimensions (CO1 sensitivity).

[p774] NCCI SN001 (critical axial force for torsional buckling) and NCCI SN003 (elastic critical moment, C1 and C2).

[p775] SCI P363, Steel Building Design: Design Data (Blue Book), and SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3 (Green Book). Only P358's general design procedures were used, not its worked examples.

[p776] Pages opened for property values, partial factors and procedures:

[p777] Blue Book, UKB dimensions and properties (Eurocode 3, UK NA) — BM1, BM2, BM3, BM5, CO5, BC3 and the CN1–CN4 beams.

[p778] Blue Book, UKC dimensions and properties (Eurocode 3, UK NA) — BM4, CO1–CO3, BC1, BC2, BC5 and the CN1, CN3–CN5 columns.

[p779] Blue Book, hot-finished RHS dimensions and properties (Eurocode 3, UK NA) — CO4 and BC4.

[p780] British Steel, universal columns datasheet — CO1 sensitivity to BS EN 10365 dimensions.

[p781] SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3 — fin plate, end plate and splice design procedures (CN1–CN5).

[p782] SCI AD 368, Shear resistance of I-sections in P363 — shear area, η = 1.0, shear-buckling limit.

[p783] SCI AD 388, partial factors for material properties for design in the UK — γ_M2 = 1.1 and 1.25, and γ_M,u = 1.1 for structural integrity checks.

[p784] SCI AD 393, minimum requirements for column splices — the 25% rule of BS EN 1993-1-8 6.2.7.1(14) (CN5).

[p785] Steel Buildings in Europe, Part 5: Joint Design — flange cover plates narrower than the column flange (CN5).

[p786] ArcelorMittal Orange Book, introduction to resistance tables — product-standard yield strengths and γ_M values under the UK NA.

[p787] Oasys GSA, EN 1993 National Annexes — UK NA γ_M values, λ̄_LT,0 = 0.4 and β = 0.75, NA.2.17 curves, NA.2.18 for f.

[p788] Bentley STAAD.Pro, UK NA clause 6.3.2.3(2) — UK NA k_c = 1/√C1 with C1 from NCCI SN003.


Table 1


Case | Member or joint | Governing check | Utilisation | Verdict

BM1 | 457 × 191 × 67 UKB, S275, deck-restrained | Cross-section bending, M_c,Rd = 404.3 kNm | 0.82 | Adequate

BM2 | 533 × 210 × 92 UKB, S275, restrained at supports only | LTB over 6.0 m, M_b,Rd = 379.2 kNm | 0.95 | Adequate

BM3 | 406 × 178 × 60 UKB, S355, restrained at third points | LTB of the central segment, M_b,Rd = 338.3 kNm | 0.89 | Adequate

BM4 | 305 × 305 × 97 UKC, S275, biaxial bending | Member interaction, Eq. 6.62 | 0.82 | Adequate

BM5 | 610 × 229 × 125 UKB, S275, transfer beam | Bending with high shear, M_y,V,Rd = 860.7 kNm | 0.85 | Adequate; web stiffeners needed under the point load (F_Rd = 851 kN < 1300 kN)

CO1 | 305 × 305 × 118 UKC, S355, pin-ended | Minor-axis buckling, N_b,z,Rd = 3329 kN | 0.96 | Adequate

CO2 | 254 × 254 × 89 UKC, S275, mid-height minor-axis tie | Torsional buckling, N_b,T,Rd = 2229.0 kN | 0.81 | Adequate

CO3 | 203 × 203 × 60 UKC, S355, fixed base | Minor-axis buckling, N_b,z,Rd = 1523.9 kN | 0.85 | Adequate

CO4 | 250 × 150 × 10.0 RHS, S355H | Minor-axis buckling, N_b,z,Rd = 1256.9 kN | 0.91 | Adequate

CO5 | 406 × 178 × 74 UKB, S275, 3.0 m strut | Minor-axis buckling, N_b,z,Rd = 1792.5 kN | 0.78 | Adequate

BC1 | 254 × 254 × 73 UKC, S275, end moments | Member interaction, Eq. 6.62 (Annex B) | 0.81 | Adequate

BC2 | 305 × 305 × 118 UKC, S355, double curvature | Member interaction, Eq. 6.62 | 0.80 | Adequate

BC3 | 406 × 178 × 60 UKB, S275, 9.0 m with purlins | Member interaction, Eq. 6.62 | 0.99 | Adequate, at the limit

BC4 | 300 × 200 × 10.0 RHS, S355H, biaxial moments | Member interaction, Eq. 6.61 | 0.68 | Adequate

BC5 | 203 × 203 × 52 UKC, S355, mid-height restraint | Member interaction, Eq. 6.62 | 0.70 | Adequate

CN1 | Fin plate, 406 × 178 × 60 UKB to UKC flange | Bolt bearing on beam web, 276.1 kN; tying 0.22 | 0.91 | Adequate

CN2 | Fin plate, notched 356 × 171 × 51 UKB to UKB web | Bolt bearing on beam web, 168.9 kN; tying 0.24 | 0.89 | Adequate

CN3 | Partial-depth end plate, 457 × 191 × 67 UKB to UKC web | Beam web shear, 352.2 kN; tying 0.33 | 0.85 | Adequate

CN4 | Full-depth end plate, 533 × 210 × 82 UKB to UKC flange | Bolt group, 903.2 kN; tying 0.41 | 0.83 | Adequate

CN5 | Bearing splice, 305 × 305 × 118 UKC | Slip at SLS, 149.7 kN; ULS bolt shear 0.76 | 0.94 | Adequate; cover plates narrower than the standard detail


Table 2


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Shear | 6.2.6, Eq. 6.18 | 649.9 kN | 0.28

Bending (governs) | 6.2.5, Eq. 6.13 | 404.3 kNm | 0.82

Bending–shear | 6.2.8(2) | no reduction | –

LTB, 600 mm segment | 6.3.2.2(4) | λ̄_LT = 0.15 | not critical


Table 3


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Shear | 6.2.6, Eq. 6.18 | 908.8 kN | 0.26

Bending | 6.2.5, Eq. 6.13 | 649.0 kNm | 0.55

Bending–shear | 6.2.8(2) | no reduction | –

LTB, 6.0 m (governs) | 6.3.2.3, Eqs 6.55–6.58 | 379.2 kNm | 0.95


Table 4


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Shear | 6.2.6, Eq. 6.18 | 708.7 kN | 0.16

Bending | 6.2.5, Eq. 6.13 | 426.0 kNm | 0.70

Bending–shear at load points | 6.2.8(2) | no reduction | –

LTB, central segment (governs) | 6.3.2.3 | 338.3 kNm | 0.89

LTB, end segments | 6.3.2.3 | 426.0 kNm | 0.70


Table 5


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 2 (flange) | –

Shear, z / y | 6.2.6 | 558.5 kN / 1493.0 kN | 0.36 / 0.02

Bending, y / z | 6.2.5 | 437.3 kNm / 199.7 kNm | 0.57 / 0.23

Biaxial cross-section | 6.2.9.1(6) | – | 0.55

LTB, 5.0 m | 6.3.2.3 | 413.7 kNm | 0.60

Member interaction (governs) | 6.3.3, Eqs 6.61–6.62 | – | 0.82


Table 6


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Shear, short span | 6.2.6, Eq. 6.18 | 1171.1 kN | 0.83

Bending, no shear | 6.2.5, Eq. 6.13 | 975.2 kNm | 0.75

Bending with high shear (governs) | 6.2.8, Eq. 6.30 | 860.7 kNm | 0.85

LTB, 2.25 m segment | 6.3.2.2(4) | λ̄_LT = 0.33 | not critical

Web under 1300 kN, unstiffened | BS EN 1993-1-5, 6 | 851 kN (s_s = 0) | 1.53, stiffen


Table 7


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Cross-section | 6.2.4, Eq. 6.10 | 5175 kN | 0.62

Flexural buckling y–y | 6.3.1 | 4634 kN | 0.69

Flexural buckling z–z (governs) | 6.3.1 | 3329 kN | 0.96

Torsional buckling | 6.3.1.4 | 3889 kN | 0.82


Table 8


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Cross-section | 6.2.4, Eq. 6.10 | 2994.5 kN | 0.60

Flexural buckling y–y, 7.0 m | 6.3.1 | 2335.4 kN | 0.77

Flexural buckling z–z, 3.5 m | 6.3.1 | 2344.3 kN | 0.77

Torsional buckling, 7.0 m (governs) | 6.3.1.4 | 2229.0 kN | 0.81


Table 9


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Cross-section | 6.2.4, Eq. 6.10 | 2712.2 kN | 0.48

Flexural buckling y–y, 3.825 m | 6.3.1 | 2325.0 kN | 0.56

Flexural buckling z–z, 3.825 m (governs) | 6.3.1 | 1523.9 kN | 0.85

Torsional buckling, 4.5 m | 6.3.1.4 | 1955.4 kN | 0.66


Table 10


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Cross-section | 6.2.4, Eq. 6.10 | 2658.9 kN | 0.43

Flexural buckling y–y, 6.0 m | 6.3.1 | 2011.9 kN | 0.57

Flexural buckling z–z, 6.0 m (governs) | 6.3.1 | 1256.9 kN | 0.91


Table 11


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 3 (web) | –

Cross-section | 6.2.4, Eq. 6.10 | 2598.8 kN | 0.54

Flexural buckling y–y, 3.0 m | 6.3.1 | 2596.9 kN | 0.54

Flexural buckling z–z, 3.0 m (governs) | 6.3.1 | 1792.5 kN | 0.78

Torsional buckling, 3.0 m | 6.3.1.4 | 2115.3 kN | 0.66


Table 12


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Shear | 6.2.6 | 406.8 kN | 0.03

Cross-section N + M_y + M_z | 6.2.9.1, Eq. 6.41 | M_N,y,Rd = 199.1 kNm; M_N,z,Rd = 124.4 kNm | 0.09

Flexural buckling y–y / z–z | 6.3.1 | 2242.2 kN / 1553.4 kN | 0.40 / 0.58

LTB, 5.0 m | 6.3.2.3 | 272.8 kNm | 0.22

Interaction, Eq. 6.61 | 6.3.3, Annex B | – | 0.57

Interaction, Eq. 6.62 (governs) | 6.3.3, Annex B | – | 0.81


Table 13


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Cross-section N + M_y | 6.2.9.1, Eq. 6.36 | M_N,y,Rd = 440.1 kNm | 0.41

Shear | 6.2.6 | 855.7 kN | 0.07

Flexural buckling y–y / z–z | 6.3.1 | 4736.5 kN / 3598.1 kN | 0.46 / 0.61

LTB, 4.5 m | 6.3.2.2(4) | M_Ed/M_cr = 0.10 | ignored

Interaction, Eq. 6.61 | 6.3.3, Annex B | – | 0.58

Interaction, Eq. 6.62 (governs) | 6.3.3, Annex B | – | 0.80


Table 14


Check | Reference | Resistance | Utilisation

Classification (web under N + M) | Table 5.2 | Class 1 | –

Cross-section N + M_y | 6.2.9.1(4), 6.2.5 | 330.0 kNm | 0.67

Shear | 6.2.6 | 549.0 kN | 0.18

Flexural buckling y–y / z–z | 6.3.1 | 1858.5 kN / 1430.8 kN | 0.13 / 0.17

LTB, central 3.0 m segment | 6.3.2.3 | 265.2 kNm | 0.83

Interaction, Eq. 6.61 | 6.3.3, Annex B | – | 0.97

Interaction, Eq. 6.62 (governs) | 6.3.3, Annex B | – | 0.99


Table 15


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 2 (long walls) | –

Cross-section N + M_y + M_z | 6.2.9.1, Eqs 6.39–6.41 | M_N,y,Rd = 304.8 kNm; M_N,z,Rd = 211.2 kNm | 0.22

Flexural buckling y–y / z–z | 6.3.1 | 3018.1 kN / 2671.2 kN | 0.36 / 0.41

LTB | 6.3.2.2(4) | λ̄_LT = 0.16 | ignored

Interaction, Eq. 6.61 (governs) | 6.3.3, Annex B | – | 0.68

Interaction, Eq. 6.62 | 6.3.3, Annex B | – | 0.67


Table 16


Check | Reference | Resistance | Utilisation

Classification | Table 5.2 | Class 1 | –

Cross-section N + M_y + M_z | 6.2.9.1, Eq. 6.41 | M_N,y,Rd = 169.4 kNm; M_N,z,Rd = 93.6 kNm | 0.13

Flexural buckling y–y (6.0 m) / z–z (3.0 m) | 6.3.1 | 1584.4 kN / 1620.6 kN | 0.38 / 0.37

LTB, upper 3.0 m segment | 6.3.2.3 | 200.3 kNm | 0.20

Interaction, Eq. 6.61 | 6.3.3, Annex B | – | 0.61

Interaction, Eq. 6.62 (governs) | 6.3.3, Annex B | – | 0.70


Table 17


Check | Calculation | Resistance (kN) | Utilisation

Bolt shear | 4 × 0.6 × 800 × 245/1.1 | 427.6 | 0.19

Bearing on fin plate | 4 × 2.5 × 0.758 × 410 × 20 × 10/1.1 | 564.7 | 0.14

Bearing on beam web (governs) | 4 × 2.5 × 0.606 × 410 × 20 × 7.9/1.1 | 356.9 | 0.22

Fin plate net tension | 0.9 × 2020 × 410/1.1 | 677.6 | 0.12

Fin plate block tearing | 410 × 1440/1.1 + 275 × 780/√3 | 660.6 | 0.12

Beam web net tension | 0.9 × 7.9 × (290 − 88) × 410/1.1 | 535.3 | 0.15

Beam web block tearing | 410 × 1137.6/1.1 + 275 × 458.2/√3 | 496.8 | 0.16

Welds | 80 kN/(2 × 278.8 mm) = 143.5 N/mm against 1247.6 N/mm | – | 0.12


Table 18


Check | Reference | Resistance | Utilisation

Bolt shear, eccentric group | P358; BS EN 1993-1-8 Table 3.4 | 285.7 kN | 0.88

Bearing on fin plate | P358; Table 3.4 | 327.9 kN | 0.76

Bearing on beam web (governs) | P358; Table 3.4 | 276.1 kN | 0.91

Fin plate gross / net shear | P358 | 362.5 kN / 434.7 kN | 0.69 / 0.58

Fin plate block tearing | BS EN 1993-1-8 3.10.2(3) | 347.4 kN | 0.72

Beam web gross / net shear | P358 | 549.0 kN / 594.5 kN | 0.46 / 0.42

Welds | BS EN 1993-1-8 4.5.3.3 | 1247.6 N/mm | 0.53


Table 19


Check | Calculation | Resistance (kN) | Utilisation

Bolt shear | 3 × 0.6 × 800 × 245/1.1 | 320.7 | 0.19

Bearing on fin plate | 3 × 2.5 × 0.758 × 410 × 20 × 10/1.1 | 423.6 | 0.14

Bearing on beam web (governs) | 3 × 2.5 × 0.606 × 410 × 20 × 7.4/1.1 | 250.7 | 0.24

Fin plate net tension | 0.9 × 1540 × 410/1.1 | 516.6 | 0.12

Fin plate block tearing, Case 1 | 410 × 960/1.1 + 275 × 780/√3 | 481.7 | 0.12

Fin plate block tearing, Case 2 | 410 × 1250/1.1 + 275 × 390/√3 | 527.8 | 0.11

Beam web net tension | 0.9 × 7.4 × (220 − 66) × 410/1.1 | 382.3 | 0.16

Beam web block tearing, Case 1 | 410 × 710.4/1.1 + 275 × 429.2/√3 | 332.9 | 0.18

Beam web block tearing, Case 2 | 410 × 1073.0/1.1 + 275 × 214.6/√3 | 434.0 | 0.14

Welds | 60 kN/(2 × 208.8 mm) = 143.7 N/mm against 1247.6 N/mm | – | 0.12


Table 20


Check | Reference | Resistance | Utilisation

Bolt shear, eccentric group | P358; BS EN 1993-1-8 Table 3.4 | 192.6 kN | 0.78

Bearing on fin plate | P358; Table 3.4 | 226.4 kN | 0.66

Bearing on beam web (governs) | P358; Table 3.4 | 168.9 kN | 0.89

Fin plate gross / net shear | P358 | 275.0 kN / 331.4 kN | 0.55 / 0.45

Fin plate block tearing | BS EN 1993-1-8 3.10.2(3) | 271.1 kN | 0.55

Notched web gross / net shear | P358; BS EN 1993-1-1 6.2.6 | 377.3 kN / 406.3 kN | 0.40 / 0.37

Notched web block tearing | BS EN 1993-1-8 3.10.2(3) | 210.4 kN | 0.71

Bending at the notch | P358; BS EN 1993-1-1 6.2.5 | 49.8 kNm | 0.39

Welds | BS EN 1993-1-8 4.5.3.3 | 1247.6 N/mm | 0.50

Primary web local shear | P358 | 352.8 kN | 0.43


Table 21


Check | Calculation | Resistance (kN) | Utilisation

End plate, Mode 1 | (8 × 30 − 2 × 9.25) × 2.702 × 10⁶/(2 × 36.0 × 30 − 9.25 × 66.0) | 386.3 | 0.23

End plate, Mode 2 | (2 × 2.702 × 10⁶ + 30 × 1282.9 × 10³)/66.0 | 665.0 | 0.14

Bolts, Mode 3 | 8 × 160.4 | 1282.9 | 0.07

Beam web tension | 8.5 × 290 × 410/1.1 | 918.8 | 0.10

Welds | 90 kN/(2 × 281.6 mm) = 159.8 N/mm against 935.7 N/mm | – | 0.17

Column web yield lines (governs) | P358 Check 14, below | 276.4 | 0.33


Table 22


Check | Reference | Resistance | Utilisation

Bolt group (0.8F_v,Rd per bolt) | P358; BS EN 1993-1-8 Table 3.4 | 602.1 kN | 0.50

End plate gross / net shear | P358 | 725.1 kN / 869.4 kN | 0.41 / 0.35

End plate block tearing | BS EN 1993-1-8 3.10.2 | 620.2 kN | 0.48

Beam web shear (governs) | P358; BS EN 1993-1-1 6.2.6 | 352.2 kN | 0.85

Welds | BS EN 1993-1-8 4.5.3.3 | 527.0 kN | 0.57

Column web local shear | P358 | 521.6 kN | 0.29


Table 23


Check | Calculation | Resistance (kN) | Utilisation

End plate, Mode 1 (governs) | (8 × 55 − 2 × 9.25) × 4.696 × 10⁶/(2 × 58.9 × 55 − 9.25 × 113.9) | 365.1 | 0.41

End plate, Mode 2 | (2 × 4.696 × 10⁶ + 55 × 1924.4 × 10³)/113.9 | 1012.0 | 0.15

Bolts, Mode 3 | 12 × 160.4 | 1924.4 | 0.08

Beam web tension | 9.6 × 476.5 × 470/1.1 | 1954.5 | 0.08

Welds | 150 kN/(2 × 465.3 mm) = 161.2 N/mm against 1247.6 N/mm | – | 0.13

Column flange, Mode 1 | 4 × 12.94 × 10⁶/51.7 | 1001.0 | 0.15


Table 24


Check | Reference | Resistance | Utilisation

Bolt group (governs) | P358; BS EN 1993-1-8 Table 3.4 | 903.2 kN | 0.83

End plate gross / net shear | P358 | 1633 kN / 2129 kN | 0.46 / 0.35

End plate block tearing | BS EN 1993-1-8 3.10.2 | 1412 kN | 0.53

Beam shear, full A_v / web only | BS EN 1993-1-1 6.2.6 | 1117.0 kN / 987.5 kN | 0.67 / 0.76

Web welds | BS EN 1993-1-8 4.5.3.3 | 1161.0 kN | 0.65


Table 25


Check | Reference | Resistance | Utilisation

Flange cover, net section | BS EN 1993-1-1 6.2.3 | 835.3 kN | 0.51

Flange cover, block tearing | BS EN 1993-1-8 3.10.2 | 1165.1 kN | 0.37

Flange bolts, ULS shear | BS EN 1993-1-8 Table 3.4 | 564.5 kN | 0.76

Flange bolts, SLS slip (governs) | BS EN 1993-1-8 3.9 | 149.7 kN | 0.94

Compression flange in bearing | P358 | 1983.2 kN | 0.82

Web splice shear | P358; Table 3.4 | 347.9 kN | 0.37

25% rule, flange bolts | BS EN 1993-1-8 6.2.7.1(14) | 564.5 kN | 0.33

Tying, flange bolts | P358 | 641.5 kN | 0.23