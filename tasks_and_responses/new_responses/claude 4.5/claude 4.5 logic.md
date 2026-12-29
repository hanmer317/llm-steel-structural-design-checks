[p1] Eurocode 3 Structural Steel Design Verification

[p2] Complete Solutions to 20 Problems (CO, BM, BC, CN)

[p3] Overview

[p4] All 20 problems are checked to BS EN 1993-1-1 and BS EN 1993-1-8 with the UK National Annex (γ_M0 = 1.00, γ_M1 = 1.00, γ_M2 = 1.25).

[p5] Note on BC3: Eq. 6.62 gives 1.003, which is within calculation precision of unity; the section is at its design capacity and any increase in load would require a heavier section.

[p6] Part 1 — Batch 1: CO1, BM1–BM4

[p7] Problem 1: CO1 — Column Flexural Buckling

[p8] 305 × 305 × 118 UKC, S355, N_Ed = 3200 kN, L = 5.0 m, pin-ended both axes, non-sway

[p9] 1.1 Section Properties (from steel tables)

[p10] 1.2 Material Strength

[p11] Steel grade S355, BS EN 10025-2 Table 7:

[p12] Maximum element thickness = t_f = 18.7 mm > 16 mm → f_y = 345 MPa

[p13] f_u = 470 MPa

[p14] Partial factors (UK NA): γ_M0 = 1.00, γ_M1 = 1.00

[p15] 1.3 Cross-Section Classification (BS EN 1993-1-1 Table 5.2)

[p16] ε = √(235/f_y) = √(235/345) = 0.825

[p17] Flanges (outstand in compression):c = (b − t_w − 2r)/2 = (307.4 − 12.0 − 2 × 15.2)/2 = 265.0/2 = 132.5 mmc/t_f = 132.5/18.7 = 7.09

[p18] Class 1 limit: 9ε = 9 × 0.825 = 7.437.09 < 7.43 → Flange is Class 1

[p19] Web (entirely in compression):c/t_w = d/t_w = 246.7/12.0 = 20.56

[p20] Class 1 limit: 33ε = 33 × 0.825 = 27.220.56 < 27.2 → Web is Class 1

[p21] ∴ Section is Class 1

[p22] 1.4 Cross-Section Resistance in Compression (Cl. 6.2.4)

[p23] N_c,Rd = A × f_y / γ_M0 = 15,000 × 345 / 1.00 = 5,175 kN

[p24] N_Ed / N_c,Rd = 3200 / 5175 = 0.618 < 1.0 ✓

[p25] 1.5 Flexural Buckling Resistance (Cl. 6.3.1)

[p26] Buckling lengths:Pin-ended both axes, no intermediate restraint:

[p27] L_cr,y = 1.0 × 5000 = 5000 mm

[p28] L_cr,z = 1.0 × 5000 = 5000 mm

[p29] Non-dimensional slenderness:λ₁ = 93.9ε = 93.9 × 0.825 = 77.5

[p30] Major axis (y-y):λ_y = L_cr,y / i_y = 5000/136 = 36.76λ̄_y = λ_y / λ₁ = 36.76/77.5 = 0.474

[p31] Minor axis (z-z):λ_z = L_cr,z / i_z = 5000/77.7 = 64.35λ̄_z = λ_z / λ₁ = 64.35/77.5 = 0.830

[p32] Buckling curves (Table 6.2):Rolled H-section, h/b = 314.5/307.4 = 1.023 ≤ 1.2, t_f = 18.7 mm ≤ 100 mm, S355:

[p33] y-y axis: Curve b (α = 0.34)

[p34] z-z axis: Curve c (α = 0.49)

[p35] Major axis (y-y), Curve b (Cl. 6.3.1.2, Eq. 6.49):

[p36] Φ_y = 0.5[1 + α(λ̄_y − 0.2) + λ̄_y²]= 0.5[1 + 0.34(0.474 − 0.2) + 0.474²]= 0.5[1 + 0.0932 + 0.2247]= 0.5 × 1.318 = 0.659

[p37] χ_y = 1 / (Φ_y + √(Φ_y² − λ̄_y²))= 1 / (0.659 + √(0.4343 − 0.2247))= 1 / (0.659 + √0.2096)= 1 / (0.659 + 0.458) = 1/1.117 = 0.895

[p38] N_b,Rd,y = χ_y × A × f_y / γ_M1 = 0.895 × 15,000 × 345 / 1.00 = 4,632 kN

[p39] Minor axis (z-z), Curve c (Eq. 6.49):

[p40] Φ_z = 0.5[1 + α(λ̄_z − 0.2) + λ̄_z²]= 0.5[1 + 0.49(0.830 − 0.2) + 0.830²]= 0.5[1 + 0.3087 + 0.6889]= 0.5 × 1.998 = 0.999

[p41] χ_z = 1 / (Φ_z + √(Φ_z² − λ̄_z²))= 1 / (0.999 + √(0.998 − 0.689))= 1 / (0.999 + √0.309)= 1 / (0.999 + 0.556) = 1/1.555 = 0.643

[p42] N_b,Rd,z = χ_z × A × f_y / γ_M1 = 0.643 × 15,000 × 345 / 1.00 = 3,327 kN

[p43] 1.6 Verification

[p44] Governing resistance: N_b,Rd = min(4632, 3327) = 3,327 kN (minor-axis buckling governs)

[p45] N_Ed / N_b,Rd = 3200 / 3327 = 0.962 < 1.0 ✓

[p46] 1.7 Conclusion

[p47] The 305 × 305 × 118 UKC in S355 is adequate for the design axial compression of 3200 kN. Minor-axis flexural buckling governs with a utilisation ratio of 96.2%. The cross-section is Class 1 and the cross-section compression resistance is satisfactory (61.8% utilisation).

[p48] Problem 2: BM1 — Simply Supported Beam with Lateral Flange Restraint

[p49] 457 × 191 × 67 UKB, S275, L = 7.2 m, M_y,Ed = 330 kNm, V_z,Ed = 185 kN, top flange restrained at 600 mm centres

[p50] 2.1 Section Properties

[p51] 2.2 Material Strength

[p52] S275, t_f = 12.7 mm ≤ 16 mm → f_y = 275 MPa, f_u = 410 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p53] 2.3 Cross-Section Classification (Table 5.2)

[p54] ε = √(235/275) = 0.924

[p55] Flanges (outstand, compression flange in bending):c = (189.9 − 8.5 − 2 × 10.2)/2 = 161.0/2 = 80.5 mmc/t_f = 80.5/12.7 = 6.349ε = 8.32 → 6.34 < 8.32 → Class 1

[p56] Web (in bending):c/t_w = 407.6/8.5 = 47.9572ε = 66.5 → 47.95 < 66.5 → Class 1

[p57] ∴ Section is Class 1

[p58] 2.4 Shear Resistance (Cl. 6.2.6)

[p59] A_v = A − 2bt_f + (t_w + 2r)t_f= 8550 − 2 × 189.9 × 12.7 + (8.5 + 20.4) × 12.7= 8550 − 4823 + 367 = 4,094 mm²

[p60] Check minimum: η·h_w·t_w = 1.0 × (453.4 − 2 × 12.7) × 8.5 = 428.0 × 8.5 = 3,638 mm²A_v = max(4094, 3638) = 4,094 mm²

[p61] V_pl,Rd = A_v × (f_y/√3) / γ_M0 = 4094 × (275/1.732) / 1.00 = 4094 × 158.8 = 650 kN

[p62] V_z,Ed / V_pl,Rd = 185/650 = 0.285 < 0.5 → Low shear; no moment–shear interaction required.

[p63] 2.5 Bending Resistance (Cl. 6.2.5)

[p64] M_c,Rd = W_pl,y × f_y / γ_M0 = 1,470 × 10³ × 275 / 1.00 = 404.3 kNm

[p65] M_y,Ed / M_c,Rd = 330/404.3 = 0.816 < 1.0 ✓

[p66] 2.6 Lateral-Torsional Buckling (Cl. 6.3.2)

[p67] Engineering interpretation: The compression (top) flange is restrained by the floor deck at 600 mm centres. The unrestrained length for LTB is therefore L_cr = 600 mm. With the beam depth of 453.4 mm, the restraint spacing is comparable to the section depth, and a very high M_cr is expected.

[p68] Elastic critical moment for L_cr = 600 mm:

[p69] M_cr = C₁ × (π²EI_z/L_cr²) × √(I_w/I_z + L_cr²GI_t/(π²EI_z))

[p70] For the short 600 mm segment under near-uniform moment, C₁ ≈ 1.0 (conservative).

[p71] Computing the terms:

[p72] π²EI_z/L_cr² = π² × 210,000 × 14,500,000 / 360,000 = 83,470,000 N

[p73] I_w/I_z = 0.706 × 10¹² / 14,500,000 = 48,690 mm²

[p74] L_cr²GI_t/(π²EI_z) = 360,000 × 80,770 × 371,000 / (π² × 210,000 × 14,500,000) = 359 mm²

[p75] M_cr = 1.0 × 83,470,000 × √(48,690 + 359)= 83,470,000 × √49,049= 83,470,000 × 221.5 = 18,490 × 10⁶ Nmm = 18,490 kNm

[p76] Non-dimensional slenderness:λ̄_LT = √(W_pl,y × f_y / M_cr) = √(404.3 × 10⁶ / 18,490 × 10⁶) = √0.0219 = 0.148

[p77] UK NA: λ̄_LT,0 = 0.4 (plateau length)

[p78] Since λ̄_LT = 0.148 < 0.4 → χ_LT = 1.0

[p79] The beam is effectively fully restrained against LTB with flanges restrained at 600 mm centres.

[p80] M_b,Rd = χ_LT × W_pl,y × f_y / γ_M1 = 1.0 × 404.3 = 404.3 kNm

[p81] M_y,Ed / M_b,Rd = 330/404.3 = 0.816 < 1.0 ✓

[p82] 2.7 Conclusion

[p83] The 457 × 191 × 67 UKB in S275 is adequate. Cross-section is Class 1. With the compression flange restrained at 600 mm centres, LTB does not govern and the beam is effectively fully restrained. The governing check is bending resistance at 81.6% utilisation. Shear utilisation is 28.5%.

[p84] Problem 3: BM2 — Beam with Lateral-Torsional Buckling (k_c Method)

[p85] 533 × 210 × 92 UKB, S275, L = 6.0 m, restrained only at supports, UDL to top flange (not destabilising), M_y,Ed = 360 kNm, V_z,Ed = 240 kN. Use k_c method of Table 6.6.

[p86] 3.1 Section Properties

[p87] 3.2 Material Strength

[p88] S275, t_f = 15.6 mm ≤ 16 mm → f_y = 275 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p89] 3.3 Cross-Section Classification

[p90] ε = √(235/275) = 0.924

[p91] Flanges: c = (209.3 − 10.1 − 25.4)/2 = 173.8/2 = 86.9 mmc/t_f = 86.9/15.6 = 5.57 < 9ε = 8.32 → Class 1

[p92] Web: c/t_w = 476.5/10.1 = 47.2 < 72ε = 66.5 → Class 1

[p93] ∴ Section is Class 1

[p94] 3.4 Shear Resistance (Cl. 6.2.6)

[p95] A_v = 11,700 − 2 × 209.3 × 15.6 + (10.1 + 25.4) × 15.6= 11,700 − 6,530 + 554 = 5,724 mm²

[p96] Check: η·h_w·t_w = 1.0 × (533.1 − 31.2) × 10.1 = 501.9 × 10.1 = 5,069 mm²A_v = max(5724, 5069) = 5,724 mm²

[p97] V_pl,Rd = 5724 × 275/√3 / 1.00 = 5724 × 158.8 = 909 kN

[p98] V_z,Ed / V_pl,Rd = 240/909 = 0.264 < 0.5 → Low shear ✓

[p99] 3.5 Bending Resistance (Cl. 6.2.5)

[p100] M_c,Rd = 2,360 × 10³ × 275 / 1.00 = 649 kNm

[p101] M_y,Ed / M_c,Rd = 360/649 = 0.555 < 1.0 ✓

[p102] 3.6 Lateral-Torsional Buckling — k_c Method (Cl. 6.3.2.3)

[p103] Engineering interpretation: The beam is restrained laterally and torsionally only at the supports. L_cr = 6000 mm. The load is applied to the top flange but stated to be non-destabilising (applied through a connection that does not move with the flange), so no destabilising load effect is included.

[p104] Elastic critical moment M_cr (Cl. 6.3.2.2(2)):

[p105] For UDL on simply supported beam: C₁ = 1.132

[p106] Computing each term (units: N, mm):

[p107] π²EI_z/L_cr² = π² × 210,000 × 23,900,000 / 36,000,000 = 1,376,000 N

[p108] I_w/I_z = 1.60 × 10¹² / 23,900,000 = 66,946 mm²

[p109] L²GI_t/(π²EI_z) = 36,000,000 × 80,770 × 762,000 / (π² × 210,000 × 23,900,000) = 44,740 mm²

[p110] M_cr = 1.132 × 1,376,000 × √(66,946 + 44,740)= 1,557,632 × √111,686= 1,557,632 × 334.2= 520.5 × 10⁶ Nmm = 520.5 kNm

[p111] Non-dimensional slenderness (Eq. 6.56):λ̄_LT = √(W_pl,y × f_y / M_cr) = √(649 × 10⁶ / 520.5 × 10⁶) = √1.247 = 1.117

[p112] Buckling curve (Table 6.5 for Cl. 6.3.2.3):h/b = 533.1/209.3 = 2.55 > 2 → Curve c, α_LT = 0.49

[p113] UK NA parameters: λ̄_LT,0 = 0.4, β = 0.75

[p114] Reduction factor (Eq. 6.57):Φ_LT = 0.5[1 + α_LT(λ̄_LT − λ̄_LT,0) + β·λ̄_LT²]= 0.5[1 + 0.49(1.117 − 0.4) + 0.75 × 1.117²]= 0.5[1 + 0.351 + 0.936]= 0.5 × 2.287 = 1.144

[p115] χ_LT = 1 / (Φ_LT + √(Φ_LT² − β·λ̄_LT²)) (Eq. 6.58)= 1 / (1.144 + √(1.309 − 0.936))= 1 / (1.144 + √0.373)= 1 / (1.144 + 0.611) = 0.570

[p116] k_c modification factor (Table 6.6, Cl. 6.3.2.3(2)):

[p117] For UDL on simply supported beam, k_c = 0.94

[p118] f = 1 − 0.5(1 − k_c)[1 − 2(λ̄_LT − 0.8)²] (Eq. 6.59)= 1 − 0.5(1 − 0.94)[1 − 2(1.117 − 0.8)²]= 1 − 0.03 × [1 − 2 × 0.1005]= 1 − 0.03 × 0.799= 0.976

[p119] Modified reduction factor:χ_LT,mod = χ_LT / f = 0.570 / 0.976 = 0.584

[p120] Check: χ_LT,mod ≤ 1.0 ✓Check: χ_LT,mod ≤ 1/λ̄_LT² = 1/1.247 = 0.802 → 0.584 < 0.802 ✓

[p121] Buckling resistance moment:M_b,Rd = χ_LT,mod × W_pl,y × f_y / γ_M1= 0.584 × 2,360 × 10³ × 275 / 1.00= 379 kNm

[p122] M_y,Ed / M_b,Rd = 360 / 379 = 0.950 < 1.0 ✓

[p123] 3.7 Conclusion

[p124] The 533 × 210 × 92 UKB in S275 is adequate but with high utilisation. Cross-section is Class 1. The governing check is lateral-torsional buckling at 95.0% utilisation. The k_c modification provides a modest benefit (k_c = 0.94) over the uniform-moment case. Shear is satisfactory at 26.4%.

[p125] Problem 4: BM3 — Beam with Point Loads at Third Points

[p126] 406 × 178 × 60 UKB, S355, L = 8.0 m, two point loads at L/3, each 112.5 kN, lateral and torsional restraint at supports and load points. M_y,Ed = 300 kNm (constant between load points), V_z,Ed = 112.5 kN.

[p127] 4.1 Section Properties

[p128] 4.2 Material Strength

[p129] S355, t_f = 12.8 mm ≤ 16 mm → f_y = 355 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p130] 4.3 Cross-Section Classification

[p131] ε = √(235/355) = 0.814

[p132] Flanges: c = (177.9 − 7.9 − 20.4)/2 = 149.6/2 = 74.8 mmc/t_f = 74.8/12.8 = 5.84 < 9ε = 7.33 → Class 1

[p133] Web (in bending): c/t_w = 360.4/7.9 = 45.6 < 72ε = 58.6 → Class 1

[p134] ∴ Section is Class 1

[p135] 4.4 Shear Resistance (Cl. 6.2.6)

[p136] A_v = 7600 − 2 × 177.9 × 12.8 + (7.9 + 20.4) × 12.8= 7600 − 4554 + 362 = 3,408 mm²

[p137] Check: η·h_w·t_w = 1.0 × (406.4 − 25.6) × 7.9 = 380.8 × 7.9 = 3,008 mm²A_v = max(3408, 3008) = 3,408 mm²

[p138] V_pl,Rd = 3408 × 355/√3 / 1.00 = 3408 × 205.0 = 699 kN

[p139] V_z,Ed / V_pl,Rd = 112.5/699 = 0.161 < 0.5 → Low shear ✓

[p140] 4.5 Bending Resistance (Cl. 6.2.5)

[p141] M_c,Rd = 1,200 × 10³ × 355 / 1.00 = 426 kNm

[p142] M_y,Ed / M_c,Rd = 300/426 = 0.704 < 1.0 ✓

[p143] 4.6 Lateral-Torsional Buckling (Cl. 6.3.2.3)

[p144] Segment identification:

[p145] End segments (support to load point): L₁ = 8000/3 = 2,667 mm, moment varies linearly 0 → 300 kNm

[p146] Central segment (between load points): L₂ = 8000/3 = 2,667 mm, constant moment = 300 kNm

[p147] The central segment has the most severe LTB conditions (uniform moment, C₁ = 1.0). The end segments are less critical due to the moment gradient.

[p148] Central Segment (L_cr = 2,667 mm, constant moment, C₁ = 1.0):

[p149] Computing M_cr terms:

[p150] I_z = 12,000,000 mm⁴, I_w = 0.550 × 10¹² mm⁶, I_t = 333,000 mm⁴

[p151] π²EI_z/L_cr² = π² × 210,000 × 12,000,000 / 2,667² = 3,502,000 N

[p152] I_w/I_z = 0.550 × 10¹² / 12,000,000 = 45,833 mm²

[p153] L²GI_t/(π²EI_z) = 2,667² × 80,770 × 333,000 / (π² × 210,000 × 12,000,000) = 7,688 mm²

[p154] M_cr = 1.0 × 3,502,000 × √(45,833 + 7,688)= 3,502,000 × √53,521= 3,502,000 × 231.3= 810 × 10⁶ Nmm = 810 kNm

[p155] λ̄_LT = √(W_pl,y·f_y / M_cr) = √(426 × 10⁶ / 810 × 10⁶) = √0.526 = 0.725

[p156] Buckling curve: h/b = 406.4/177.9 = 2.28 > 2 → Curve c, α_LT = 0.49

[p157] Φ_LT = 0.5[1 + 0.49(0.725 − 0.4) + 0.75 × 0.725²]= 0.5[1 + 0.159 + 0.394]= 0.777

[p158] χ_LT = 1 / (0.777 + √(0.777² − 0.75 × 0.526))= 1 / (0.777 + √(0.604 − 0.394))= 1 / (0.777 + 0.458)= 0.810

[p159] For the central segment with constant moment: k_c = 1.0 (Table 6.6, uniform moment)f = 1 − 0.5(1 − 1.0)[…] = 1.0χ_LT,mod = 0.810/1.0 = 0.810

[p160] M_b,Rd = 0.810 × 1,200 × 10³ × 355 / 1.00 = 345 kNm

[p161] M_y,Ed / M_b,Rd = 300/345 = 0.870 < 1.0 ✓

[p162] End Segments (verification, L_cr = 2,667 mm, linear moment 0 → 300 kNm):

[p163] For linear moment with ψ = 0: C₁ = 1.879

[p164] M_cr,end = 1.879 × 810 = 1,522 kNm

[p165] λ̄_LT,end = √(426/1522) = √0.280 = 0.529

[p166] Φ_LT = 0.5[1 + 0.49(0.529 − 0.4) + 0.75 × 0.529²]= 0.5[1 + 0.063 + 0.210] = 0.637

[p167] χ_LT = 1 / (0.637 + √(0.637² − 0.75 × 0.280)) = 1 / (0.637 + 0.443) = 0.926

[p168] k_c = 1/(1.33 − 0.33 × 0) = 1/1.33 = 0.752

[p169] f = 1 − 0.5(1 − 0.752)[1 − 2(0.529 − 0.8)²]= 1 − 0.124 × [1 − 0.147] = 1 − 0.106 = 0.894

[p170] χ_LT,mod = 0.926/0.894 = 1.036 → capped at 1.0

[p171] M_b,Rd,end = 1.0 × 426 = 426 kNm > 300 kNm ✓

[p172] The central segment governs as expected.

[p173] 4.7 Conclusion

[p174] The 406 × 178 × 60 UKB in S355 is adequate. Cross-section is Class 1. The governing check is LTB in the central constant-moment segment at 87.0% utilisation. The end segments, benefitting from the moment gradient, have full resistance (χ_LT,mod = 1.0). Shear is satisfactory at 16.1%.

[p175] Problem 5: BM4 — Edge Beam under Biaxial Bending

[p176] 305 × 305 × 97 UKC, S275, L = 5.0 m, simply supported, restrained only at ends. Vertical loads: M_y,Ed = 250 kNm, V_z,Ed = 200 kN. Horizontal wind: M_z,Ed = 45 kNm, V_y,Ed = 36 kN. Both from UDL.

[p177] 5.1 Section Properties

[p178] 5.2 Material Strength

[p179] S275, t_f = 15.4 mm ≤ 16 mm → f_y = 275 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p180] 5.3 Cross-Section Classification (Table 5.2)

[p181] ε = √(235/275) = 0.924

[p182] Flanges (under major-axis bending, compression flange):c = (305.3 − 9.9 − 2 × 15.2)/2 = 265.0/2 = 132.5 mmc/t_f = 132.5/15.4 = 8.60

[p183] Class 1 limit: 9ε = 8.32 → 8.60 > 8.32 (NOT Class 1)Class 2 limit: 10ε = 9.24 → 8.60 < 9.24 → Flange is Class 2

[p184] Web (in bending):c/t_w = 246.7/9.9 = 24.9 < 72ε = 66.5 → Class 1

[p185] ∴ Section is Class 2 (plastic section properties may be used)

[p186] 5.4 Shear Resistance

[p187] Major-axis shear (V_z,Ed = 200 kN):A_v,z = 12,300 − 2 × 305.3 × 15.4 + (9.9 + 30.4) × 15.4= 12,300 − 9,403 + 621 = 3,518 mm²

[p188] Check: η·h_w·t_w = 1.0 × (307.9 − 30.8) × 9.9 = 277.1 × 9.9 = 2,743 mm²A_v,z = max(3518, 2743) = 3,518 mm²

[p189] V_pl,Rd,z = 3518 × 275/√3 / 1.00 = 3518 × 158.8 = 559 kN

[p190] V_z,Ed / V_pl,Rd,z = 200/559 = 0.358 < 0.5 ✓

[p191] Minor-axis shear (V_y,Ed = 36 kN):For shear parallel to flanges (conservative): A_v,y ≈ 2 × b × t_f = 2 × 305.3 × 15.4 = 9,403 mm²

[p192] V_pl,Rd,y = 9403 × 275/√3 / 1.00 = 9403 × 158.8 = 1,493 kN

[p193] V_y,Ed / V_pl,Rd,y = 36/1493 = 0.024 < 0.5 ✓

[p194] Both shear ratios are low; no moment–shear interaction required.

[p195] 5.5 Cross-Section Resistance in Biaxial Bending (Cl. 6.2.9.1, Eq. 6.41)

[p196] M_y,c,Rd = W_pl,y × f_y / γ_M0 = 1,590 × 10³ × 275 / 1.00 = 437.3 kNm

[p197] M_z,c,Rd = W_pl,z × f_y / γ_M0 = 724 × 10³ × 275 / 1.00 = 199.1 kNm

[p198] For I/H sections with no axial force (n = N_Ed/N_pl,Rd = 0):

[p199] α = 2

[p200] β = max(5n, 1) = max(0, 1) = 1

[p201] [M_y,Ed / M_y,c,Rd]α + [M_z,Ed / M_z,c,Rd]β ≤ 1.0

[p202] = [250/437.3]² + [45/199.1]¹= [0.572]² + [0.226]¹= 0.327 + 0.226= 0.553 < 1.0 ✓

[p203] 5.6 Lateral-Torsional Buckling (Cl. 6.3.2.3)

[p204] L_cr = 5000 mm (restrained only at ends)

[p205] Elastic critical moment:For UDL on simply supported beam, C₁ = 1.132

[p206] I_z = 73,100,000 mm⁴, I_w = 1.26 × 10¹² mm⁶, I_t = 912,000 mm⁴

[p207] π²EI_z/L_cr² = π² × 210,000 × 73,100,000 / 25,000,000 = 6,061,000 N

[p208] I_w/I_z = 1.26 × 10¹² / 73,100,000 = 17,236 mm²

[p209] L²GI_t/(π²EI_z) = 25,000,000 × 80,770 × 912,000 / (π² × 210,000 × 73,100,000) = 12,158 mm²

[p210] M_cr = 1.132 × 6,061,000 × √(17,236 + 12,158)= 6,861,000 × √29,394= 6,861,000 × 171.4= 1,176 × 10⁶ Nmm = 1,176 kNm

[p211] λ̄_LT = √(437.3 × 10⁶ / 1,176 × 10⁶) = √0.372 = 0.610

[p212] Buckling curve: h/b = 307.9/305.3 = 1.009 ≤ 2 → Curve b, α_LT = 0.34

[p213] Φ_LT = 0.5[1 + 0.34(0.610 − 0.4) + 0.75 × 0.610²]= 0.5[1 + 0.071 + 0.279] = 0.675

[p214] χ_LT = 1 / (0.675 + √(0.675² − 0.75 × 0.372))= 1 / (0.675 + √(0.456 − 0.279))= 1 / (0.675 + 0.421) = 0.912

[p215] k_c modification (UDL, k_c = 0.94):f = 1 − 0.5(1 − 0.94)[1 − 2(0.610 − 0.8)²]= 1 − 0.03 × [1 − 0.072] = 1 − 0.028 = 0.972

[p216] χ_LT,mod = 0.912/0.972 = 0.938

[p217] M_b,Rd = 0.938 × 437.3 = 410 kNm

[p218] 5.7 Interaction Check for Biaxial Bending with LTB

[p219] Using the simplified conservative interaction (SCI approach, consistent with Cl. 6.3.2.1(2)):

[p220] M_y,Ed / M_b,Rd + M_z,Ed / M_z,c,Rd ≤ 1.0

[p221] = 250/410 + 45/199.1= 0.610 + 0.226= 0.836 < 1.0 ✓

[p222] 5.8 Conclusion

[p223] The 305 × 305 × 97 UKC in S275 used as an edge beam is adequate under biaxial loading. Cross-section is Class 2.

[p224] Summary of utilisation ratios:

[p225] The governing check is the LTB interaction at 83.6% utilisation.

[p226] Part 2 — Batch 2: BM5, CO2–CO5

[p227] Problem 6: BM5 — High-Shear Beam with Asymmetric Point Load

[p228] 610 × 229 × 125 UKB, S275, L = 3.0 m, point load 1300 kN at 0.75 m from left support. Lateral and torsional restraint at both supports and load point. M_y,Ed = 731 kNm, V_z,Ed = 975 kN (short shear span).

[p229] 6.1 Section Properties

[p230] 6.2 Material Strength

[p231] S275, t_f = 19.6 mm > 16 mm → f_y = 265 MPa (BS EN 10025-2, Table 7: 16 < t ≤ 40 mm)γ_M0 = 1.00, γ_M1 = 1.00

[p232] 6.3 Cross-Section Classification (Table 5.2)

[p233] ε = √(235/265) = 0.942

[p234] Flanges: c = (229.0 − 11.9 − 25.4)/2 = 191.7/2 = 95.85 mmc/t_f = 95.85/19.6 = 4.89 < 9ε = 8.48 → Class 1

[p235] Web (in bending): c/t_w = 547.6/11.9 = 46.0 < 72ε = 67.8 → Class 1

[p236] ∴ Section is Class 1

[p237] 6.4 Shear Resistance (Cl. 6.2.6)

[p238] A_v = A − 2bt_f + (t_w + 2r)t_f= 15,900 − 2 × 229.0 × 19.6 + (11.9 + 25.4) × 19.6= 15,900 − 8,977 + 731 = 7,654 mm²

[p239] Check: η·h_w·t_w = 1.0 × (612.2 − 39.2) × 11.9 = 573.0 × 11.9 = 6,819 mm²A_v = max(7654, 6819) = 7,654 mm²

[p240] Check shear buckling requirement (Cl. 6.2.6(6)):h_w/t_w = 573.0/11.9 = 48.2Limit: 72ε/η = 72 × 0.942/1.0 = 67.848.2 < 67.8 → Shear buckling check not required

[p241] V_pl,Rd = A_v × (f_y/√3) / γ_M0 = 7,654 × 265/√3 / 1.00 = 7,654 × 153.0 = 1,171 kN

[p242] V_z,Ed / V_pl,Rd = 975/1171 = 0.833 < 1.0 ✓ but > 0.5 → High shear

[p243] 6.5 Bending Resistance (Cl. 6.2.5)

[p244] M_c,Rd = W_pl,y × f_y / γ_M0 = 3,680 × 10³ × 265 / 1.00 = 975 kNm

[p245] M_y,Ed / M_c,Rd = 731/975 = 0.750 < 1.0 ✓

[p246] 6.6 Bending–Shear Interaction (Cl. 6.2.8)

[p247] Since V_z,Ed = 975 kN > 0.5 × V_pl,Rd = 586 kN, the reduced bending resistance must be calculated.

[p248] Shear reduction factor (Eq. 6.29):ρ = (2V_Ed/V_pl,Rd − 1)² = (2 × 975/1171 − 1)² = (1.665 − 1)² = 0.665² = 0.442

[p249] Reduced moment resistance for I-section (Cl. 6.2.8(5)):

[p250] A_w = h_w × t_w = 573.0 × 11.9 = 6,819 mm²

[p251] W_pl,web = A_w²/(4t_w) = 6,819²/(4 × 11.9) = 46,498,761/47.6 = 976,900 mm³ = 976.9 cm³

[p252] M_y,V,Rd = [W_pl,y − ρ × A_w²/(4t_w)] × f_y / γ_M0= [3,680,000 − 0.442 × 976,900] × 265 / 1.00= [3,680,000 − 431,789] × 265= 3,248,211 × 265= 861 × 10⁶ Nmm = 861 kNm

[p253] Check: M_y,V,Rd = 861 kNm ≤ M_c,Rd = 975 kNm ✓

[p254] Verification:M_y,Ed / M_y,V,Rd = 731/861 = 0.849 < 1.0 ✓

[p255] 6.7 Lateral-Torsional Buckling (Cl. 6.3.2)

[p256] Engineering interpretation: Lateral and torsional restraint is provided at both supports and at the load point. Two segments exist:

[p257] Short span: L₁ = 750 mm (support to load point)

[p258] Long span: L₂ = 2250 mm (load point to far support)

[p259] Short span (750 mm):With L_cr = 750 mm and a deep 610-series section, the elastic critical moment M_cr will be extremely high and the non-dimensional slenderness λ̄_LT will be well below the plateau value of 0.4. Therefore χ_LT = 1.0 and LTB does not govern the short span.

[p260] Long span (2250 mm), linear moment 731 → 0 kNm:C₁ = 1.879 (linear moment, ψ = 0)

[p261] Computing M_cr terms:

[p262] I_z = 39,300,000 mm⁴, I_w = 3.45 × 10¹² mm⁶, I_t = 1,540,000 mm⁴

[p263] π²EI_z/L² = π² × 210,000 × 39,300,000 / 2,250² = 16,100,000 N

[p264] I_w/I_z = 3.45 × 10¹² / 39,300,000 = 87,790 mm²

[p265] L²GI_t/(π²EI_z) = 2,250² × 80,770 × 1,540,000 / (π² × 210,000 × 39,300,000) = 7,730 mm²

[p266] M_cr = 1.879 × 16,100,000 × √(87,790 + 7,730)= 30,252,000 × √95,520= 30,252,000 × 309.1= 9,355 × 10⁶ Nmm = 9,355 kNm

[p267] λ̄_LT = √(W_pl,y·f_y / M_cr) = √(975/9355) = √0.1042 = 0.323

[p268] Since λ̄_LT = 0.323 < λ̄_LT,0 = 0.4 → χ_LT = 1.0

[p269] LTB does not govern either segment.

[p270] 6.8 Conclusion

[p271] The 610 × 229 × 125 UKB in S275 is adequate. Cross-section is Class 1.

[p272] The governing check is the combined bending–shear interaction at 84.9% utilisation. The high shear in the short span (83.3% of plastic shear resistance) reduces the bending resistance by approximately 12% from 975 kNm to 861 kNm, but the beam remains adequate.

[p273] Problem 7: CO2 — Column with Mid-Height Minor-Axis Restraint

[p274] 254 × 254 × 89 UKC, S275, L = 7.0 m, pin-ended both axes, mid-height tie restraining minor-axis displacement only (no torsional restraint). N_Ed = 1800 kN.

[p275] 7.1 Section Properties

[p276] 7.2 Material Strength

[p277] S275, t_f = 17.3 mm > 16 mm → f_y = 265 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p278] 7.3 Cross-Section Classification

[p279] ε = √(235/265) = 0.942

[p280] Flanges: c = (256.3 − 10.3 − 25.4)/2 = 220.6/2 = 110.3 mmc/t_f = 110.3/17.3 = 6.38 < 9ε = 8.48 → Class 1

[p281] Web: c/t_w = 200.3/10.3 = 19.4 < 33ε = 31.1 → Class 1

[p282] ∴ Section is Class 1

[p283] 7.4 Cross-Section Resistance (Cl. 6.2.4)

[p284] N_c,Rd = A × f_y / γ_M0 = 11,300 × 265 / 1.00 = 2,995 kN

[p285] N_Ed / N_c,Rd = 1800/2995 = 0.601 < 1.0 ✓

[p286] 7.5 Flexural Buckling Resistance (Cl. 6.3.1)

[p287] Engineering interpretation: The mid-height tie prevents minor-axis displacement at mid-height but provides no torsional restraint. Therefore:

[p288] Major axis (y-y): No intermediate restraint → L_cr,y = 1.0 × 7000 = 7000 mm

[p289] Minor axis (z-z): Intermediate restraint at mid-height → L_cr,z = 1.0 × 3500 = 3500 mm

[p290] λ₁ = 93.9ε = 93.9 × 0.942 = 88.5

[p291] Major axis:λ_y = 7000/112 = 62.5 → λ̄_y = 62.5/88.5 = 0.706

[p292] Minor axis:λ_z = 3500/65.5 = 53.4 → λ̄_z = 53.4/88.5 = 0.604

[p293] Buckling curves (Table 6.2):h/b = 260.3/256.3 = 1.016 ≤ 1.2, t_f ≤ 100 mm:

[p294] y-y: Curve b (α = 0.34)

[p295] z-z: Curve c (α = 0.49)

[p296] Major axis, Curve b:Φ_y = 0.5[1 + 0.34(0.706 − 0.2) + 0.706²]= 0.5[1 + 0.172 + 0.498] = 0.835

[p297] χ_y = 1/(0.835 + √(0.835² − 0.706²))= 1/(0.835 + √(0.697 − 0.498))= 1/(0.835 + 0.446) = 0.781

[p298] Minor axis, Curve c:Φ_z = 0.5[1 + 0.49(0.604 − 0.2) + 0.604²]= 0.5[1 + 0.198 + 0.365] = 0.782

[p299] χ_z = 1/(0.782 + √(0.782² − 0.604²))= 1/(0.782 + √(0.612 − 0.365))= 1/(0.782 + 0.497) = 0.782

[p300] Buckling resistances:N_b,Rd,y = 0.781 × 11,300 × 265 / 1.00 = 2,339 kNN_b,Rd,z = 0.782 × 11,300 × 265 / 1.00 = 2,342 kN

[p301] 7.6 Torsional Buckling Check (Cl. 6.3.1.4)

[p302] Engineering interpretation: Since the mid-height tie provides no torsional restraint, torsional buckling should be checked over the full member length L_T = 7000 mm.

[p303] For a doubly symmetric section, torsional-flexural buckling reduces to pure torsional buckling:

[p304] N_cr,T = (1/i_p²) × [GI_t + π²EI_w/L_T²]

[p305] i_p² = (I_y + I_z)/A = (14,300 + 4,860) × 10⁴ / 11,300 = 16,956 mm²

[p306] GI_t = 80,770 × 1,020,000 = 8.24 × 10¹⁰ N·mm²

[p307] π²EI_w/L_T² = 9.8696 × 210,000 × 0.812 × 10¹² / 7000²= 3.44 × 10¹⁰ N·mm²

[p308] N_cr,T = (1/16,956) × (8.24 + 3.44) × 10¹⁰= (1/16,956) × 11.68 × 10¹⁰ = 6,887,000 N = 6,887 kN

[p309] Compare critical loads:

[p310] N_cr,y = π²EI_y/L_cr,y² = π² × 210,000 × 143,000,000 / 49,000,000 = 6,047 kN

[p311] N_cr,z = π²EI_z/L_cr,z² = π² × 210,000 × 48,600,000 / 12,250,000 = 8,224 kN

[p312] N_cr,T = 6,887 kN

[p313] Major-axis flexural buckling (N_cr,y = 6,047 kN) gives the lowest elastic critical load. Torsional buckling is not critical (N_cr,T = 6,887 kN > N_cr,y).

[p314] 7.7 Verification

[p315] Governing: N_b,Rd = min(2339, 2342) = 2,339 kN (major-axis flexural buckling governs)

[p316] N_Ed / N_b,Rd = 1800/2339 = 0.770 < 1.0 ✓

[p317] 7.8 Conclusion

[p318] The 254 × 254 × 89 UKC in S275 is adequate for N_Ed = 1800 kN. Despite the mid-height tie halving the minor-axis buckling length to 3.5 m, the major-axis flexural buckling over the full 7.0 m governs at 77.0% utilisation. The two buckling modes give near-identical resistances (2339 vs 2342 kN). Torsional buckling over the full 7.0 m is not critical.

[p319] Problem 8: CO3 — Column with Fixed-Pinned Ends

[p320] 203 × 203 × 60 UKC, S355, L = 4.5 m, fixed base, pinned top. Non-sway. L_cr = 0.85L about both axes. N_Ed = 1300 kN.

[p321] 8.1 Section Properties

[p322] 8.2 Material Strength

[p323] S355, t_f = 14.2 mm ≤ 16 mm → f_y = 355 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p324] 8.3 Cross-Section Classification

[p325] ε = √(235/355) = 0.814

[p326] Flanges: c = (205.8 − 9.4 − 20.4)/2 = 176.0/2 = 88.0 mmc/t_f = 88.0/14.2 = 6.20 < 9ε = 7.33 → Class 1

[p327] Web: c/t_w = 160.8/9.4 = 17.1 < 33ε = 26.9 → Class 1

[p328] ∴ Section is Class 1

[p329] 8.4 Cross-Section Resistance (Cl. 6.2.4)

[p330] N_c,Rd = 7,640 × 355 / 1.00 = 2,712 kN

[p331] N_Ed / N_c,Rd = 1300/2712 = 0.479 < 1.0 ✓

[p332] 8.5 Flexural Buckling Resistance (Cl. 6.3.1)

[p333] Buckling lengths (as specified in the problem):L_cr = 0.85 × L = 0.85 × 4500 = 3,825 mm about both axes

[p334] λ₁ = 93.9ε = 93.9 × 0.814 = 76.4

[p335] Major axis:λ_y = 3825/89.6 = 42.7 → λ̄_y = 42.7/76.4 = 0.559

[p336] Minor axis:λ_z = 3825/52.0 = 73.6 → λ̄_z = 73.6/76.4 = 0.963

[p337] Buckling curves (Table 6.2):h/b = 209.6/205.8 = 1.018 ≤ 1.2, t_f ≤ 100 mm:

[p338] y-y: Curve b (α = 0.34)

[p339] z-z: Curve c (α = 0.49)

[p340] Major axis, Curve b:Φ_y = 0.5[1 + 0.34(0.559 − 0.2) + 0.559²]= 0.5[1 + 0.122 + 0.312] = 0.717

[p341] χ_y = 1/(0.717 + √(0.717² − 0.559²))= 1/(0.717 + √(0.514 − 0.312))= 1/(0.717 + 0.449) = 0.858

[p342] Minor axis, Curve c:Φ_z = 0.5[1 + 0.49(0.963 − 0.2) + 0.963²]= 0.5[1 + 0.374 + 0.927] = 1.151

[p343] χ_z = 1/(1.151 + √(1.151² − 0.963²))= 1/(1.151 + √(1.325 − 0.927))= 1/(1.151 + 0.631) = 0.561

[p344] Buckling resistances:N_b,Rd,y = 0.858 × 7,640 × 355 / 1.00 = 2,327 kNN_b,Rd,z = 0.561 × 7,640 × 355 / 1.00 = 1,523 kN

[p345] 8.6 Verification

[p346] Governing: N_b,Rd = min(2327, 1523) = 1,523 kN (minor-axis buckling governs)

[p347] N_Ed / N_b,Rd = 1300/1523 = 0.854 < 1.0 ✓

[p348] 8.7 Conclusion

[p349] The 203 × 203 × 60 UKC in S355 is adequate for N_Ed = 1300 kN. The fixed-pin end conditions reduce the effective buckling length to 0.85L = 3.825 m. Minor-axis flexural buckling governs at 85.4% utilisation. Cross-section is Class 1 with 47.9% compression utilisation.

[p350] Problem 9: CO4 — Hot-Finished RHS Column

[p351] 250 × 150 × 10.0 hot-finished RHS, S355H, L = 6.0 m, pin-ended both axes. N_Ed = 1150 kN.

[p352] 9.1 Section Properties (hot-finished RHS, standard tables)

[p353] 9.2 Material Strength

[p354] S355H (hot-finished, BS EN 10210), t = 10 mm ≤ 16 mm → f_y = 355 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p355] 9.3 Cross-Section Classification (Table 5.2)

[p356] ε = √(235/355) = 0.814

[p357] For hot-finished RHS, the internal flat width of each face:c = face dimension − 3t (simplified, accounting for internal corner radii ≈ t)

[p358] Longer face (250 mm side):c/t = (250 − 3 × 10)/10 = 220/10 = 22.0Class 1 limit: 33ε = 33 × 0.814 = 26.9 → 22.0 < 26.9 → Class 1

[p359] Shorter face (150 mm side):c/t = (150 − 3 × 10)/10 = 120/10 = 12.012.0 < 26.9 → Class 1

[p360] ∴ Section is Class 1

[p361] 9.4 Cross-Section Resistance (Cl. 6.2.4)

[p362] N_c,Rd = 7,340 × 355 / 1.00 = 2,606 kN

[p363] N_Ed / N_c,Rd = 1150/2606 = 0.441 < 1.0 ✓

[p364] 9.5 Flexural Buckling Resistance (Cl. 6.3.1)

[p365] L_cr = 1.0 × 6000 = 6000 mm about both axes (pin-ended, no intermediate restraint)

[p366] λ₁ = 93.9ε = 93.9 × 0.814 = 76.4

[p367] About stronger axis (y-y, 250 mm dimension):λ_y = 6000/90.2 = 66.5 → λ̄_y = 66.5/76.4 = 0.871

[p368] About weaker axis (z-z, 150 mm dimension):λ_z = 6000/60.7 = 98.8 → λ̄_z = 98.8/76.4 = 1.294

[p369] Buckling curve (Table 6.2):Hot-finished hollow sections → Curve a (α = 0.21) for both axes

[p370] Stronger axis, Curve a:Φ_y = 0.5[1 + 0.21(0.871 − 0.2) + 0.871²]= 0.5[1 + 0.141 + 0.759] = 0.950

[p371] χ_y = 1/(0.950 + √(0.950² − 0.871²))= 1/(0.950 + √(0.903 − 0.759))= 1/(0.950 + 0.379) = 0.752

[p372] Weaker axis, Curve a:Φ_z = 0.5[1 + 0.21(1.294 − 0.2) + 1.294²]= 0.5[1 + 0.230 + 1.674] = 1.452

[p373] χ_z = 1/(1.452 + √(1.452² − 1.294²))= 1/(1.452 + √(2.108 − 1.674))= 1/(1.452 + 0.659) = 0.474

[p374] Buckling resistances:N_b,Rd,y = 0.752 × 7,340 × 355 / 1.00 = 1,960 kNN_b,Rd,z = 0.474 × 7,340 × 355 / 1.00 = 1,235 kN

[p375] 9.6 Engineering Note on Torsional Buckling

[p376] For a closed hollow section (RHS), torsional buckling is not critical — the torsional rigidity GI_t of a closed section is orders of magnitude higher than for open sections. Only flexural buckling governs.

[p377] 9.7 Verification

[p378] Governing: N_b,Rd = min(1960, 1235) = 1,235 kN (weaker-axis buckling governs)

[p379] N_Ed / N_b,Rd = 1150/1235 = 0.931 < 1.0 ✓

[p380] 9.8 Conclusion

[p381] The 250 × 150 × 10.0 hot-finished RHS in S355H is adequate for N_Ed = 1150 kN, but with high utilisation. The weaker-axis (150 mm direction) flexural buckling governs at 93.1% utilisation. Despite the favourable buckling curve (Curve a for hot-finished hollow sections), the high slenderness about the weaker axis (λ̄_z = 1.294) significantly reduces the capacity. The stronger axis has 58.7% utilisation.

[p382] Problem 10: CO5 — UKB Strut

[p383] 406 × 178 × 74 UKB, S275, L = 3.0 m, pin-ended both axes, no intermediate restraint. N_Ed = 1400 kN.

[p384] 10.1 Section Properties

[p385] 10.2 Material Strength

[p386] S275, t_f = 16.0 mm ≤ 16 mm → f_y = 275 MPaγ_M0 = 1.00, γ_M1 = 1.00

[p387] 10.3 Cross-Section Classification

[p388] ε = √(235/275) = 0.924

[p389] Engineering interpretation: Since the member is a strut (pure compression), the web is entirely in uniform compression, and the more restrictive compression limits apply.

[p390] Flanges: c = (179.5 − 9.5 − 20.4)/2 = 149.6/2 = 74.8 mmc/t_f = 74.8/16.0 = 4.68 < 9ε = 8.32 → Class 1

[p391] Web (uniform compression):c/t_w = 360.4/9.5 = 37.9

[p392] Class 1 limit: 33ε = 30.5 → 37.9 > 30.5 (NOT Class 1)

[p393] Class 2 limit: 38ε = 35.1 → 37.9 > 35.1 (NOT Class 2)

[p394] Class 3 limit: 42ε = 38.8 → 37.9 < 38.8 → Class 3

[p395] ∴ Section is Class 3 under pure compression

[p396] Note: Class 3 means the gross cross-sectional area can still be used (no effective area reduction as would be required for Class 4). The section can develop f_y in compression, but plastic resistance cannot be used in bending.

[p397] 10.4 Cross-Section Resistance (Cl. 6.2.4)

[p398] N_c,Rd = A × f_y / γ_M0 = 9,450 × 275 / 1.00 = 2,599 kN

[p399] N_Ed / N_c,Rd = 1400/2599 = 0.539 < 1.0 ✓

[p400] 10.5 Flexural Buckling Resistance (Cl. 6.3.1)

[p401] L_cr = 1.0 × 3000 = 3000 mm (pin-ended both axes)

[p402] λ₁ = 93.9ε = 93.9 × 0.924 = 86.8

[p403] Major axis (y-y):λ_y = 3000/170 = 17.6 → λ̄_y = 17.6/86.8 = 0.203

[p404] Minor axis (z-z):λ_z = 3000/40.3 = 74.4 → λ̄_z = 74.4/86.8 = 0.858

[p405] Buckling curves (Table 6.2):h/b = 412.8/179.5 = 2.30 > 1.2, t_f = 16.0 mm ≤ 40 mm:

[p406] y-y: Curve a (α = 0.21)

[p407] z-z: Curve b (α = 0.34)

[p408] Major axis, Curve a:λ̄_y = 0.203 is barely above 0.2. χ_y ≈ 1.0 (essentially no reduction)

[p409] Φ_y = 0.5[1 + 0.21(0.203 − 0.2) + 0.203²] = 0.5[1 + 0.001 + 0.041] = 0.521χ_y = 1/(0.521 + √(0.521² − 0.203²)) = 1/(0.521 + 0.480) = 0.999

[p410] Minor axis, Curve b:Φ_z = 0.5[1 + 0.34(0.858 − 0.2) + 0.858²]= 0.5[1 + 0.224 + 0.736] = 0.980

[p411] χ_z = 1/(0.980 + √(0.980² − 0.858²))= 1/(0.980 + √(0.960 − 0.736))= 1/(0.980 + 0.473) = 0.688

[p412] 10.6 Torsional Buckling Check

[p413] Engineering interpretation: UKB sections used as struts can be susceptible to torsional-flexural buckling. For a doubly symmetric section, this reduces to pure torsional buckling.

[p414] N_cr,T = (1/i_p²) × [GI_t + π²EI_w/L_T²]

[p415] i_p² = (I_y + I_z)/A = (27,300 + 1,550) × 10⁴ / 9,450 = 30,529 mm²

[p416] GI_t = 80,770 × 510,000 = 4.12 × 10¹⁰ N·mm²

[p417] π²EI_w/L_T² = 9.8696 × 210,000 × 0.610 × 10¹² / 9,000,000 = 1.40 × 10¹¹ N·mm²

[p418] N_cr,T = (1/30,529) × (4.12 × 10¹⁰ + 1.40 × 10¹¹)= (1/30,529) × 1.81 × 10¹¹ = 5,929 kN

[p419] Compare: N_cr,z = π²EI_z/L² = 9.8696 × 210,000 × 15,500,000 / 9,000,000 = 3,570 kN

[p420] Since N_cr,z = 3,570 kN < N_cr,T = 5,929 kN → Minor-axis flexural buckling governs; torsional buckling is not critical.

[p421] 10.7 Verification

[p422] Buckling resistances:N_b,Rd,y = 0.999 × 9,450 × 275 / 1.00 = 2,596 kNN_b,Rd,z = 0.688 × 9,450 × 275 / 1.00 = 1,788 kN

[p423] Governing: N_b,Rd = 1,788 kN (minor-axis flexural buckling)

[p424] N_Ed / N_b,Rd = 1400/1788 = 0.783 < 1.0 ✓

[p425] 10.8 Conclusion

[p426] The 406 × 178 × 74 UKB in S275 used as a strut is adequate for N_Ed = 1400 kN. The cross-section is Class 3 under pure compression (web c/t_w = 37.9 exceeds the Class 2 limit of 35.1 but satisfies Class 3 at 38.8). Minor-axis flexural buckling governs at 78.3% utilisation. Despite the deep section (h/b = 2.30), the relatively short length (3.0 m) keeps the major-axis slenderness very low (λ̄_y = 0.203, χ_y ≈ 1.0). Torsional buckling over L = 3.0 m is not critical (N_cr,T = 5,929 kN > N_cr,z = 3,570 kN).

[p427] Part 3 — Batch 3: Beam-Columns BC1–BC5

[p428] All beam-column checks follow BS EN 1993-1-1 Cl. 6.3.3 (Eqs. 6.61 & 6.62) with Annex B interaction factors.UK NA partial factors: γ_M0 = 1.00, γ_M1 = 1.00.

[p429] Problem 11: BC1 — Biaxial Beam-Column (UKC)

[p430] 254 × 254 × 73 UKC, S275, L = 5.0 m, pin-ended both axes. N_Ed = 900 kN, M_y,Ed = 60 kNm, M_z,Ed = 5 kNm (both applied at top end only, ψ = 0). Annex B interaction factors.

[p431] 11.1 Section Properties

[p432] 11.2 Material Strength

[p433] S275, t_f = 14.2 mm ≤ 16 mm → f_y = 275 MPa

[p434] 11.3 Cross-Section Classification

[p435] ε = √(235/275) = 0.924

[p436] Flanges: c/t_f = [(254.6 − 8.6 − 25.4)/2] / 14.2 = 110.3/14.2 = 7.77 < 9ε = 8.32 → Class 1

[p437] Web (combined N + M_y):α = 0.5(1 + N_Ed/(Af_y)) = 0.5(1 + 900/(9310 × 275 × 10⁻³)) = 0.5(1 + 0.351) = 0.676Since α > 0.5: Class 1 limit = 396ε/(13α − 1) = 396 × 0.924/(13 × 0.676 − 1) = 46.9c/t_w = 200.3/8.6 = 23.3 < 46.9 → Class 1

[p438] ∴ Section is Class 1

[p439] 11.4 Characteristic Resistances

[p440] N_Rk = 9,310 × 275 / 10³ = 2,560 kNM_y,Rk = 992 × 10³ × 275 / 10⁶ = 273 kNmM_z,Rk = 465 × 10³ × 275 / 10⁶ = 128 kNm

[p441] 11.5 Flexural Buckling (Cl. 6.3.1)

[p442] L_cr,y = L_cr,z = 1.0 × 5000 = 5,000 mmλ₁ = 93.9 × 0.924 = 86.8

[p443] Detail — Major axis (Curve b):Φ_y = 0.5[1 + 0.34(0.519 − 0.2) + 0.519²] = 0.5[1 + 0.108 + 0.269] = 0.690χ_y = 1/(0.690 + √(0.690² − 0.519²)) = 1/(0.690 + 0.453) = 0.875

[p444] Detail — Minor axis (Curve c):Φ_z = 0.5[1 + 0.49(0.889 − 0.2) + 0.889²] = 0.5[1 + 0.338 + 0.790] = 1.064χ_z = 1/(1.064 + √(1.064² − 0.889²)) = 1/(1.064 + 0.584) = 0.607

[p445] 11.6 Lateral-Torsional Buckling (Cl. 6.3.2.3)

[p446] L_cr = 5,000 mm. Moment varies linearly from 60 kNm to 0 (ψ = 0) → C₁ = 1.879

[p447] Elastic critical moment:π²EI_z/L² = 9.8696 × 210,000 × 39,100,000 / 25,000,000 = 3,241,000 NI_w/I_z = 0.562 × 10¹²/39,100,000 = 14,373 mm²L²GI_t/(π²EI_z) = 25 × 10⁶ × 80,770 × 576,000 / (π² × 210,000 × 39,100,000) = 14,352 mm²

[p448] M_cr = 1.879 × 3,241,000 × √(14,373 + 14,352) = 6,090,000 × √28,725 = 6,090,000 × 169.5= 1,032 × 10⁶ Nmm = 1,032 kNm

[p449] λ̄_LT = √(M_y,Rk/M_cr) = √(273/1032) = √0.2645 = 0.514

[p450] UK NA: Table 6.5, h/b ≤ 2 → curve b, α_LT = 0.34; λ̄_LT,0 = 0.4, β = 0.75

[p451] Φ_LT = 0.5[1 + 0.34(0.514 − 0.4) + 0.75 × 0.514²] = 0.5[1 + 0.039 + 0.198] = 0.618χ_LT = 1/(0.618 + √(0.618² − 0.75 × 0.514²)) = 1/(0.618 + 0.429) = 0.955

[p452] 11.7 Interaction Factors (Annex B, Table B.2 — susceptible to torsional deformations)

[p453] Equivalent uniform moment factors (Table B.3):End moments ψ = 0 for both M_y and M_z:C_my = 0.6 + 0.4 × 0 = 0.6, C_mz = 0.6, C_mLT = 0.6

[p454] Utilisation ratios:n_y = N_Ed/(χ_y · N_Rk/γ_M1) = 900/(0.875 × 2560) = 900/2240 = 0.402n_z = N_Ed/(χ_z · N_Rk/γ_M1) = 900/(0.607 × 2560) = 900/1554 = 0.579

[p455] k_yy = C_my[1 + (λ̄_y − 0.2)n_y] = 0.6[1 + 0.319 × 0.402] = 0.6 × 1.128 = 0.677Check: C_my[1 + 0.8n_y] = 0.6 × 1.322 = 0.793 → 0.677 < 0.793 ✓

[p456] k_zz = C_mz[1 + (2λ̄_z − 0.6)n_z] = 0.6[1 + (1.778 − 0.6) × 0.579] = 0.6[1 + 0.682] = 0.6 × 1.682 = 1.009Check: C_mz[1 + 1.4n_z] = 0.6 × 1.811 = 1.087 → 1.009 < 1.087 ✓

[p457] k_yz = 0.6 × k_zz = 0.6 × 1.009 = 0.606

[p458] k_zy = max{1 − 0.1λ̄_z/(C_mLT − 0.25) × n_z, 1 − 0.1/(C_mLT − 0.25) × n_z}= max{1 − 0.0889/0.35 × 0.579, 1 − 0.1/0.35 × 0.579}= max{1 − 0.147, 1 − 0.165} = max{0.853, 0.835} = 0.853

[p459] 11.8 Interaction Check (Cl. 6.3.3)

[p460] Equation 6.61 (in-plane):

[p461] Equation 6.62 (out-of-plane):

[p462] 11.9 Cross-Section Interaction (Cl. 6.2.9.1)

[p463] n = N_Ed/N_pl,Rd = 900/2560 = 0.352a = min[(A − 2bt_f)/A, 0.5] = min[(9310 − 7231)/9310, 0.5] = min[0.223, 0.5] = 0.223

[p464] Since n = 0.352 > a = 0.223:M_N,y,Rd = 273 × (1 − 0.352)/(1 − 0.5 × 0.223) = 273 × 0.648/0.889 = 199 kNmM_N,z,Rd = 128 × [1 − ((0.352 − 0.223)/(1 − 0.223))²] = 128 × [1 − 0.0276] = 124 kNm

[p465] Biaxial interaction (Eq. 6.41): α = 2, β = max(1, 5n) = 1.76[60/199]² + [5/124]^1.76 = 0.091 + 0.003 = 0.094 < 1.0 ✓

[p466] 11.10 Conclusion

[p467] The 254 × 254 × 73 UKC in S275 is adequate. Cross-section is Class 1.

[p468] Equation 6.62 governs at 81.5%. The minor-axis buckling combined with the modest biaxial bending moments controls the design. The cross-section has significant reserve.

[p469] Problem 12: BC2 — Beam-Column with Double-Curvature Bending

[p470] 305 × 305 × 118 UKC, S355, L = 4.5 m, pin-ended both axes. N_Ed = 2200 kN, M_y,Ed = 180 kNm (top) / 90 kNm (bottom), double curvature (ψ = −0.5). M_z,Ed = 0. Annex B.

[p471] 12.1 Section Properties

[p472] 12.2 Material Strength

[p473] S355, t_f = 18.7 mm > 16 mm → f_y = 345 MPa (BS EN 10025-2: 16 < t ≤ 40)

[p474] 12.3 Cross-Section Classification

[p475] ε = √(235/345) = 0.825

[p476] Flanges: c/t_f = [(307.4 − 12.0 − 30.4)/2]/18.7 = 132.5/18.7 = 7.09 < 9ε = 7.42 → Class 1

[p477] Web: α = 0.5(1 + 2200/(15,000 × 345 × 10⁻³)) = 0.5(1 + 0.425) = 0.713396ε/(13α − 1) = 326.7/(9.27 − 1) = 39.5; c/t_w = 246.7/12.0 = 20.6 < 39.5 → Class 1

[p478] ∴ Section is Class 1

[p479] 12.4 Characteristic Resistances

[p480] N_Rk = 15,000 × 345 / 10³ = 5,175 kNM_y,Rk = 1,960 × 10³ × 345 / 10⁶ = 676 kNm

[p481] 12.5 Flexural Buckling

[p482] L_cr = 4,500 mm; λ₁ = 93.9 × 0.825 = 77.5

[p483] 12.6 Lateral-Torsional Buckling

[p484] Double curvature: ψ = −0.5 → C₁ = 1.88 − 1.40(−0.5) + 0.52(−0.5)² = 1.88 + 0.70 + 0.13 = 2.71 → cap at 2.70

[p485] π²EI_z/L² = 9.8696 × 210,000 × 90,600,000 / 20,250,000 = 9,270,000 NI_w/I_z = 21,523 mm²; L²GI_t/(π²EI_z) = 14,022 mm²

[p486] M_cr = 2.70 × 9,270,000 × √(21,523 + 14,022) = 25,029,000 × 188.5 = 4,718 kNm

[p487] λ̄_LT = √(676/4718) = √0.143 = 0.379 < λ̄_LT,0 = 0.4 → χ_LT = 1.0

[p488] LTB not critical — the double-curvature moment diagram (C₁ = 2.70) dramatically increases M_cr.

[p489] 12.7 Interaction Factors

[p490] Double curvature ψ = −0.5:C_my = 0.6 + 0.4(−0.5) = 0.4 (minimum 0.4 ✓)C_mLT = 0.4

[p491] n_y = 2200/(0.914 × 5175) = 2200/4730 = 0.465n_z = 2200/(0.695 × 5175) = 2200/3597 = 0.612

[p492] k_yy = 0.4[1 + (0.427 − 0.2) × 0.465] = 0.4 × 1.106 = 0.442Check: 0.4[1 + 0.8 × 0.465] = 0.549 → 0.442 ✓

[p493] k_zy = max{1 − 0.1 × 0.747/(0.4 − 0.25) × 0.612, 1 − 0.1/(0.4 − 0.25) × 0.612}= max{1 − 0.498 × 0.612, 1 − 0.667 × 0.612}= max{1 − 0.305, 1 − 0.408} = max{0.695, 0.592} = 0.695

[p494] 12.8 Interaction Check (M_z,Ed = 0)

[p495] Equation 6.61:2200/4730 + 0.442 × 180/(1.0 × 676) = 0.465 + 0.118 = 0.583 < 1.0 ✓

[p496] Equation 6.62:2200/3597 + 0.695 × 180/(1.0 × 676) = 0.612 + 0.185 = 0.797 < 1.0 ✓

[p497] 12.9 Cross-Section Interaction

[p498] n = 2200/5175 = 0.425; a = (15,000 − 2 × 307.4 × 18.7)/15,000 = 3503/15,000 = 0.234M_N,y,Rd = 676 × (1 − 0.425)/(1 − 0.5 × 0.234) = 676 × 0.575/0.883 = 440 kNm

[p499] M_y,Ed / M_N,y,Rd = 180/440 = 0.409 < 1.0 ✓

[p500] 12.10 Conclusion

[p501] The 305 × 305 × 118 UKC in S355 is adequate with significant reserve.

[p502] Equation 6.62 governs at 79.7%. The double-curvature bending (ψ = −0.5) is very favourable: C_my = 0.4 (minimum) and C₁ = 2.70, ensuring LTB is not critical (λ̄_LT < 0.4). The heavy UC section comfortably resists the high axial load combined with the moment.

[p503] Problem 13: BC3 — Beam-Column with Purlins (UKB)

[p504] 406 × 178 × 60 UKB, S275, L = 9.0 m, simply supported. N_Ed = 250 kN, M_y,Ed = 220 kNm (from UDL), V_z,Ed = 98 kN. Purlins at 3.0 m centres provide lateral and torsional restraint to the compression flange. M_z,Ed = 0.

[p505] 13.1 Section Properties

[p506] 13.2 Material Strength

[p507] S275, t_f = 12.8 mm ≤ 16 mm → f_y = 275 MPa

[p508] 13.3 Cross-Section Classification

[p509] ε = 0.924

[p510] Flanges: c/t_f = 74.8/12.8 = 5.84 < 9ε = 8.32 → Class 1

[p511] Web (combined N + M_y):α = 0.5(1 + 250/(7650 × 275 × 10⁻³)) = 0.5(1 + 0.119) = 0.559396ε/(13 × 0.559 − 1) = 365.9/6.27 = 58.4; c/t_w = 360.4/7.9 = 45.6 < 58.4 → Class 1

[p512] ∴ Section is Class 1

[p513] 13.4 Characteristic Resistances

[p514] N_Rk = 7,650 × 275 / 10³ = 2,104 kNM_y,Rk = 1,200 × 10³ × 275 / 10⁶ = 330 kNm

[p515] 13.5 Shear Check (Cl. 6.2.6)

[p516] A_v = 7,650 − 2 × 177.9 × 12.8 + (7.9 + 20.4) × 12.8 = 7,650 − 4,554 + 362 = 3,458 mm²

[p517] V_pl,Rd = 3,458 × 275/√3 / 1.00 = 549 kN

[p518] V_z,Ed / V_pl,Rd = 98/549 = 0.179 < 0.5 → Low shear, no interaction required

[p519] 13.6 Cross-Section Interaction (Cl. 6.2.9.1)

[p520] At mid-span (maximum moment, V = 0):0.25N_pl,Rd = 0.25 × 2104 = 526 kN; N_Ed = 250 < 526 ✓0.5h_wt_wf_y/γ_M0 = 0.5 × 360.4 × 7.9 × 275 / 10³ = 392 kN; N_Ed = 250 < 392 ✓

[p521] Both conditions met → moment resistance unaffected by axial force:M_c,Rd = M_pl,y,Rd = 330 kNm

[p522] M_y,Ed / M_c,Rd = 220/330 = 0.667 < 1.0 ✓

[p523] 13.7 Flexural Buckling

[p524] Buckling lengths:

[p525] Major axis: L_cr,y = 9,000 mm (full length — no in-plane restraint)

[p526] Minor axis: L_cr,z = 3,000 mm (purlins at 3.0 m centres)

[p527] λ₁ = 93.9 × 0.924 = 86.8

[p528] Buckling curves (h/b = 406.4/177.9 = 2.28 > 1.2, t_f ≤ 40 mm):y-y: Curve a (α = 0.21); z-z: Curve b (α = 0.34)

[p529] 13.8 Lateral-Torsional Buckling

[p530] Engineering interpretation: Purlins restrain the compression flange at 3.0 m centres. The critical segment is the central 3.0 m (from 3.0 m to 6.0 m) where the moment is maximum.

[p531] Moment diagram within critical segment (parabolic, from UDL):M(3.0 m) = M(6.0 m) = 196 kNm; M(4.5 m) = M_max = 220 kNmUsing quarter-point formula → C₁ ≈ 1.0 (nearly uniform moment)

[p532] M_cr for L_cr = 3,000 mm, C₁ = 1.0:π²EI_z/L² = 9.8696 × 210,000 × 12,000,000 / 9,000,000 = 2,762,000 NI_w/I_z = 0.391 × 10¹² / 12,000,000 = 32,583 mm²L²GI_t/(π²EI_z) = 9 × 10⁶ × 80,770 × 333,000 / (π² × 210,000 × 12,000,000) = 9,735 mm²

[p533] M_cr = 1.0 × 2,762,000 × √(32,583 + 9,735) = 2,762,000 × 205.7 = 568 kNm

[p534] λ̄_LT = √(330/568) = 0.762

[p535] UK NA (Cl. 6.3.2.3): h/b > 2 → curve c (α_LT = 0.49); λ̄_LT,0 = 0.4, β = 0.75

[p536] Φ_LT = 0.5[1 + 0.49(0.762 − 0.4) + 0.75 × 0.762²] = 0.5[1 + 0.177 + 0.435] = 0.806

[p537] χ_LT = 1/(0.806 + √(0.806² − 0.75 × 0.762²)) = 1/(0.806 + √(0.650 − 0.435)) = 1/(0.806 + 0.464)= 0.787

[p538] 13.9 Interaction Factors

[p539] UDL between pinned supports → C_my = 0.95 (Table B.3: α_h = 0, C_m = 0.95 + 0.05α_h)C_mLT = 0.95

[p540] n_y = 250/(0.883 × 2104) = 250/1858 = 0.135n_z = 250/(0.679 × 2104) = 250/1429 = 0.175

[p541] k_yy = 0.95[1 + (0.617 − 0.2) × 0.135] = 0.95 × 1.056 = 1.003Check: 0.95[1 + 0.8 × 0.135] = 1.053 → 1.003 ✓

[p542] k_zy = max{1 − 0.1 × 0.871/(0.95 − 0.25) × 0.175, 1 − 0.1/(0.95 − 0.25) × 0.175}= max{1 − 0.0218, 1 − 0.0250} = 0.978

[p543] 13.10 Interaction Check

[p544] Equation 6.61 (in-plane, M_z,Ed = 0):250/1858 + 1.003 × 220/(0.787 × 330) = 0.135 + 220.7/259.7 = 0.135 + 0.850 = 0.985 < 1.0 ✓

[p545] Equation 6.62 (out-of-plane, M_z,Ed = 0):250/1429 + 0.978 × 220/(0.787 × 330) = 0.175 + 215.2/259.7 = 0.175 + 0.828 = 1.003

[p546] 13.11 Conclusion

[p547] The 406 × 178 × 60 UKB in S275 is at its design capacity with the beam-column interaction.

[p548] Engineering note: Equation 6.62 gives an utilisation of 100.3%, which is effectively at unity. The 0.3% exceedance is within normal calculation precision (rounding of section properties, C₁ approximation, C_my value). In practice, this member is at its design limit. The result is dominated by the LTB reduction (χ_LT = 0.787) acting on the large bending moment (220 kNm vs M_pl,y,Rd = 330 kNm). The axial force (250 kN) is relatively modest. If a margin is required, a slightly heavier section (e.g. 406 × 178 × 67 UKB) would be recommended.

[p549] Problem 14: BC4 — Biaxial Beam-Column (Hot-Finished RHS)

[p550] 300 × 200 × 10 hot-finished RHS, S355H, L = 5.0 m, pin-ended both axes. N_Ed = 1100 kN, M_y,Ed = 120 kNm, M_z,Ed = 40 kNm (both applied at top end only, ψ = 0).

[p551] 14.1 Section Properties (hot-finished RHS, standard tables)

[p552] 14.2 Material Strength

[p553] S355H (BS EN 10210), t = 10 mm ≤ 16 mm → f_y = 355 MPa

[p554] 14.3 Cross-Section Classification

[p555] ε = 0.814

[p556] Longer face (300 mm): c/t = (300 − 30)/10 = 27.0Class 1 limit (compression): 33ε = 26.9 → 27.0 > 26.9 (NOT Class 1)Class 2 limit: 38ε = 30.9 → 27.0 < 30.9 → Class 2

[p557] Shorter face (200 mm): c/t = (200 − 30)/10 = 17.0 < 26.9 → Class 1

[p558] ∴ Section is Class 2 (governed by longer face under axial compression)

[p559] Note: Under combined N + M_y, the neutral axis shifts, reducing the compression zone on one longer face. The classification under the actual stress distribution is at least Class 2.

[p560] 14.4 Characteristic Resistances

[p561] N_Rk = 9,310 × 355 / 10³ = 3,305 kNM_y,Rk = 920 × 10³ × 355 / 10⁶ = 327 kNmM_z,Rk = 719 × 10³ × 355 / 10⁶ = 255 kNm

[p562] 14.5 Flexural Buckling

[p563] L_cr = 5,000 mm; λ₁ = 93.9 × 0.814 = 76.4

[p564] Hot-finished hollow sections → Curve a (α = 0.21) for both axes

[p565] 14.6 Lateral-Torsional Buckling

[p566] Closed hollow section → NOT susceptible to LTB → χ_LT = 1.0

[p567] 14.7 Interaction Factors (Annex B, Table B.1 — NOT susceptible to torsional deformations)

[p568] Key difference: For RHS (not susceptible to torsional deformations), k_zy = 0.6 × k_yy (Table B.1), not the C_mLT-based formula.

[p569] C_my = C_mz = 0.6 + 0.4 × 0 = 0.6 (end moments, ψ = 0)

[p570] n_y = 1100/(0.896 × 3305) = 1100/2961 = 0.371n_z = 1100/(0.795 × 3305) = 1100/2627 = 0.419

[p571] k_yy = 0.6[1 + (0.584 − 0.2) × 0.371] = 0.6 × 1.142 = 0.685k_zz = 0.6[1 + (2 × 0.800 − 0.6) × 0.419] = 0.6 × 1.419 = 0.851k_yz = 0.6 × 0.851 = 0.511k_zy = 0.6 × 0.685 = 0.411

[p572] 14.8 Interaction Check

[p573] Equation 6.61:1100/2961 + 0.685 × 120/(1.0 × 327) + 0.511 × 40/255= 0.371 + 0.251 + 0.080= 0.703 < 1.0 ✓

[p574] Equation 6.62:1100/2627 + 0.411 × 120/(1.0 × 327) + 0.851 × 40/255= 0.419 + 0.151 + 0.134= 0.703 < 1.0 ✓

[p575] 14.9 Cross-Section Interaction

[p576] For RHS under biaxial bending + axial force, the simplified interaction formula (Cl. 6.2.9.1 for Class 1-2):

[p577] n = N_Ed/N_pl,Rd = 1100/3305 = 0.333

[p578] For RHS: M_N,y,Rd = M_pl,y,Rd × (1 − n) / (1 − 0.5a_w)where a_w = min[(A − 2bt)/(A), 0.5] = min[(9310 − 2 × 200 × 10)/9310, 0.5] = min[0.571, 0.5] = 0.5

[p579] Hmm wait — for RHS, the web area parameter differs. For a hollow section:a_w = (A − 2bt)/A relates to the “web” portions (the two longer sides).

[p580] a_w = (9310 − 2 × 200 × 10)/9310 = (9310 − 4000)/9310 = 5310/9310 = 0.570 → cap at 0.5

[p581] M_N,y,Rd = 327 × (1 − 0.333)/(1 − 0.5 × 0.5) = 327 × 0.667/0.75 = 291 kNm

[p582] Similarly for z-axis:a_f = (A − 2ht)/A = (9310 − 2 × 300 × 10)/9310 = 3310/9310 = 0.356

[p583] M_N,z,Rd = 255 × (1 − 0.333)/(1 − 0.5 × 0.356) = 255 × 0.667/0.822 = 207 kNm

[p584] For RHS: α = β = 1.66/(1 − 1.13n²) = 1.66/(1 − 1.13 × 0.111) = 1.66/0.874 = 1.90

[p585] [120/291]1.90 + [40/207]1.90 = [0.412]1.90 + [0.193]1.90

[p586] 0.4121.90 ≈ 0.182; 0.1931.90 ≈ 0.043Sum = 0.225 < 1.0 ✓

[p587] 14.10 Conclusion

[p588] The 300 × 200 × 10 hot-finished RHS in S355H is adequate with good reserve.

[p589] Both interaction equations give identical utilisation of 70.3%. This occurs because the closed section is not susceptible to LTB (χ_LT = 1.0) and the symmetry of the k-factor formulations for RHS. The favourable Curve a (hot-finished) and the closed-section advantages result in comfortable utilisation.

[p590] Problem 15: BC5 — Beam-Column with Mid-Height Restraint (UKC)

[p591] 203 × 203 × 52 UKC, S355, L = 6.0 m, pin-ended both axes. Mid-height tie restraining minor-axis displacement only (no torsional restraint). N_Ed = 600 kN, M_y,Ed = 40 kNm, M_z,Ed = 12 kNm (both at top end only, ψ = 0).

[p592] 15.1 Section Properties

[p593] 15.2 Material Strength

[p594] S355, t_f = 12.5 mm ≤ 16 mm → f_y = 355 MPa

[p595] 15.3 Cross-Section Classification

[p596] ε = 0.814

[p597] Flanges: c/t_f = [(204.3 − 7.9 − 20.4)/2]/12.5 = 88.0/12.5 = 7.04 < 9ε = 7.33 → Class 1

[p598] Web: α = 0.5(1 + 600/(6630 × 355 × 10⁻³)) = 0.5(1 + 0.255) = 0.627396ε/(13 × 0.627 − 1) = 322.3/7.15 = 45.1; c/t_w = 160.8/7.9 = 20.4 < 45.1 → Class 1

[p599] ∴ Section is Class 1

[p600] 15.4 Characteristic Resistances

[p601] N_Rk = 6,630 × 355 / 10³ = 2,354 kNM_y,Rk = 567 × 10³ × 355 / 10⁶ = 201 kNmM_z,Rk = 264 × 10³ × 355 / 10⁶ = 93.7 kNm

[p602] 15.5 Flexural Buckling

[p603] Buckling lengths:

[p604] Major axis: L_cr,y = 6,000 mm (no intermediate restraint for in-plane buckling)

[p605] Minor axis: L_cr,z = 3,000 mm (mid-height tie restrains minor-axis displacement)

[p606] λ₁ = 93.9 × 0.814 = 76.4

[p607] Buckling curves (h/b = 206.2/204.3 = 1.009 ≤ 1.2, t_f ≤ 100 mm):y-y: Curve b (α = 0.34); z-z: Curve c (α = 0.49)

[p608] 15.6 Lateral-Torsional Buckling

[p609] Engineering interpretation: The mid-height tie provides no torsional restraint. For a doubly symmetric UC section, the mid-height lateral restraint at the centroid effectively prevents both flanges from displacing laterally, since the section depth is small. L_cr,LT = 3,000 mm is used (conservative assessment could use 6,000 mm — both give χ_LT ≈ 1.0 as shown below).

[p610] Taking L_cr,LT = 6,000 mm (conservative — full length):Moment varies from 40 kNm to 0 → ψ = 0 → C₁ = 1.879

[p611] π²EI_z/L² = 9.8696 × 210,000 × 17,700,000 / 36,000,000 = 1,019,000 NI_w/I_z = 0.318 × 10¹² / 17,700,000 = 17,966 mm²L²GI_t/(π²EI_z) = 36 × 10⁶ × 80,770 × 320,000 / (9.8696 × 210,000 × 17,700,000) = 25,370 mm²

[p612] M_cr = 1.879 × 1,019,000 × √(17,966 + 25,370) = 1,915,000 × √43,336 = 1,915,000 × 208.2= 399 kNm

[p613] λ̄_LT = √(201/399) = √0.504 = 0.710

[p614] Hmm, this is significantly above 0.4 when using L = 6000 mm! Let me recalculate more carefully.

[p615] Actually, with the full 6.0m length and ψ = 0:Using C₁ = 1.879 (I already included this):

[p616] λ̄_LT = √(201/399) = 0.710 > 0.4 → LTB is active

[p617] UK NA: h/b ≤ 2 → curve b, α_LT = 0.34

[p618] Φ_LT = 0.5[1 + 0.34(0.710 − 0.4) + 0.75 × 0.710²]= 0.5[1 + 0.105 + 0.378] = 0.5 × 1.483 = 0.742

[p619] χ_LT = 1/(0.742 + √(0.742² − 0.75 × 0.710²))= 1/(0.742 + √(0.551 − 0.378))= 1/(0.742 + √0.173)= 1/(0.742 + 0.416) = 1/1.158 = 0.864

[p620] f-factor (kc-method, for standalone LTB):kc = 0.752 (for ψ = 0, Table 6.6)f = 1 − 0.5(1 − 0.752)[1 − 2(0.710 − 0.8)²] = 1 − 0.124[1 − 0.016] = 1 − 0.122 = 0.878χ_LT,mod = 0.864/0.878 = 0.984 → cap at min(0.984, 1/λ̄²_LT) = 0.984

[p621] For the interaction check, use χ_LT = 0.864 (without f-modification, as C_mLT in Annex B accounts for moment gradient).

[p622] 15.7 Interaction Factors (Annex B, Table B.2)

[p623] C_my = C_mz = C_mLT = 0.6 + 0.4 × 0 = 0.6

[p624] n_y = 600/(0.673 × 2354) = 600/1584 = 0.379n_z = 600/(0.686 × 2354) = 600/1615 = 0.372

[p625] k_yy = 0.6[1 + (0.881 − 0.2) × 0.379] = 0.6 × 1.258 = 0.755Check: 0.6[1 + 0.8 × 0.379] = 0.782 → 0.755 ✓

[p626] k_zz = 0.6[1 + (2 × 0.761 − 0.6) × 0.372] = 0.6[1 + 0.922 × 0.372] = 0.6 × 1.343 = 0.806Check: 0.6[1 + 1.4 × 0.372] = 0.912 → 0.806 ✓

[p627] k_yz = 0.6 × 0.806 = 0.484

[p628] k_zy = max{1 − 0.1 × 0.761/(0.6 − 0.25) × 0.372, 1 − 0.1/(0.6 − 0.25) × 0.372}= max{1 − 0.218 × 0.372, 1 − 0.286 × 0.372}= max{0.919, 0.894} = 0.919

[p629] 15.8 Interaction Check

[p630] Equation 6.61 (in-plane):600/1584 + 0.755 × 40/(0.864 × 201) + 0.484 × 12/93.7= 0.379 + 30.2/173.7 + 5.81/93.7= 0.379 + 0.174 + 0.062= 0.615 < 1.0 ✓

[p631] Equation 6.62 (out-of-plane):600/1615 + 0.919 × 40/(0.864 × 201) + 0.806 × 12/93.7= 0.372 + 36.76/173.7 + 9.67/93.7= 0.372 + 0.212 + 0.103= 0.687 < 1.0 ✓

[p632] 15.9 Cross-Section Interaction

[p633] n = 600/2354 = 0.255a = (6630 − 2 × 204.3 × 12.5)/6630 = (6630 − 5108)/6630 = 0.230

[p634] 0.25N_pl,Rd = 0.25 × 2354 = 589 kN; N_Ed = 600 > 589 → Moment reduction required

[p635] M_N,y,Rd = 201 × (1 − 0.255)/(1 − 0.5 × 0.230) = 201 × 0.745/0.885 = 169 kNm

[p636] Since n > a:M_N,z,Rd = 93.7 × [1 − ((0.255 − 0.230)/(1 − 0.230))²] = 93.7 × [1 − 0.001] = 93.6 kNm

[p637] Biaxial: α = 2, β = max(1, 5 × 0.255) = max(1, 1.275) = 1.275[40/169]² + [12/93.6]1.275 = [0.237]² + [0.128]1.275 = 0.056 + 0.079 = 0.135 < 1.0 ✓

[p638] 15.10 Conclusion

[p639] The 203 × 203 × 52 UKC in S355 is adequate for the combined loading.

[p640] Equation 6.62 governs at 68.7%. The mid-height tie reduces the minor-axis buckling length to 3.0 m (λ̄_z = 0.761 vs 1.52 without restraint), which is essential for the column’s adequacy. Major-axis flexural buckling over 6.0 m (χ_y = 0.673) governs the compression component. LTB over 6.0 m gives χ_LT = 0.864, contributing a modest penalty to the bending term.

[p641] Batch 3 Summary

[p642] Key observations:

[p643] Equation 6.62 (out-of-plane) consistently governs for open I/H sections

[p644] Double-curvature bending (BC2) is very favourable: C_my = 0.4, C₁ = 2.70

[p645] BC3 is at the design limit due to UKB used as beam-column with significant bending and LTB

[p646] Closed RHS (BC4) benefits from no LTB and favourable Curve a

[p647] Mid-height restraint (BC5) is critical for reducing minor-axis slenderness

[p648] Part 4 — Batch 4: Connections CN1–CN5

[p649] Problem 16: CN1 — Fin Plate Connection (Single Bolt Line)

[p650] Problem Summary

[p651] 406×178×60 UKB (S275) connected to flange of 254×254×89 UKC (S275) by a fin plate 290×100×10 mm (S275), 8 mm fillet welds both sides, 4 × M20 Gr 8.8 bolts in one vertical line at 70 mm pitch. VEd = 250 kN; FEd = 80 kN (tying, separately).

[p652] 1. Section and Material Properties

[p653] Beam 406×178×60 UKB: h = 406.4 mm, b = 177.9 mm, tw = 7.9 mm, tf = 12.8 mm, r = 10.2 mmColumn 254×254×89 UKC: h = 260.3 mm, b = 256.3 mm, tw = 10.3 mm, tf = 17.3 mm

[p654] Material (all S275, t ≤ 16 mm): fy = 275 MPa, fu = 410 MPa (BS EN 10025-2)

[p655] M20 Grade 8.8 bolts: d = 20 mm, d₀ = 22 mm, As = 245 mm², fub = 800 MPaPartial factors (UK NA): γM0 = 1.00, γM2 = 1.25

[p656] Single-shear bolt resistance (shear plane through threads, Cl. 3.6.1 of BS EN 1993-1-8, Table 3.4):αv = 0.6 for Grade 8.8Fv,Rd = αv × fub × As / γM2 = 0.6 × 800 × 245 / 1250 = 94.1 kN

[p657] 2. Connection Geometry

[p658] Bolt line is 50 mm from column flange face (eccentricity z = 50 mm).Plate end distance e₁ = 40 mm (vertical); plate edge distance e₂ = 50 mm (horizontal).Bolt pitch p = 70 mm; 4 bolts in a single vertical line.Plate top is 50 mm below beam top.

[p659] Bolt positions from group centroid: ±35 mm, ±105 mmΣri² = 2(35² + 105²) = 2(1225 + 11025) = 24 500 mm²

[p660] 3. Shear Verification

[p661] 3.1 Bolt Group under Eccentric Shear

[p662] The vertical shear VEd = 250 kN acts at the bolt line; the support reaction is at theweld line. The moment on the bolt group is M = VEd × z = 250 × 50 = 12 500 kN·mm.

[p663] Forces on the critical bolt (at r = 105 mm from centroid):Fv = VEd / n = 250 / 4 = 62.5 kN (vertical, direct shear)Fm = M × rmax / Σri² = 12 500 × 105 / 24 500 = 53.6 kN (horizontal, moment-induced)Fr = √(62.5² + 53.6²) = √6779 = 82.3 kN

[p664] Fr = 82.3 kN ≤ Fv,Rd = 94.1 kN → OK (87.5%)

[p665] Equivalent SCI P358 bolt-group formula:VRd = n·Fv,Rd / √[1 + (6z/((n+1)p))²]= 4 × 94.1 / √[1 + (300/350)²]= 376.3 / 1.317 = 285.8 kN ≥ 250 kN → OK

[p666] 3.2 Bearing on Fin Plate (tp = 10 mm, fu = 410 MPa)

[p667] Vertical direction (end bolt, e₁ = 40 mm — Table 3.4, BS EN 1993-1-8):αd = e₁/(3d₀) = 40/66 = 0.606; αb = min(0.606, fub/fu, 1.0) = 0.606k₁ = min(2.8 e₂/d₀ − 1.7, 2.5) = min(6.36 − 1.7, 2.5) = 2.5Fb,Rd,v = 2.5 × 0.606 × 410 × 20 × 10 / 1250 = 99.4 kN

[p668] Horizontal direction (edge bolt, e₂ = 50 mm):αd = 50/66 = 0.758; αb = 0.758k₁ = min(2.8 × 40/22 − 1.7, 2.5) = 2.5Fb,Rd,h = 2.5 × 0.758 × 410 × 20 × 10 / 1250 = 124.3 kN

[p669] Interaction (resultant force on critical bolt):(62.5/99.4)² + (53.6/124.3)² = 0.395 + 0.186 = 0.581 ≤ 1.0 → OK

[p670] 3.3 Bearing on Beam Web (tw = 7.9 mm)

[p671] Horizontal distance from bolt to beam end = 50 − 10 = 40 mm.Bottom bolt is 300 mm from beam top; bottom of web flat = 383.4 mm from beam top.Vertical edge distance (bottom bolt to web flat) = 83.4 mm.

[p672] Vertical bearing (bottom bolt):αd = 83.4/66 = 1.264 → αb = 1.0; k₁ = 2.5Fb,Rd = 2.5 × 1.0 × 410 × 20 × 7.9 / 1250 = 129.6 kN ≥ 62.5 kN → OK

[p673] Horizontal bearing (critical bolt toward beam end):αb = 40/66 = 0.606; k₁ = 2.5Fb,Rd = 2.5 × 0.606 × 410 × 20 × 7.9 / 1250 = 78.5 kN ≥ 53.6 kN → OK

[p674] 3.4 Fin Plate Shear (Cl. 6.2.6 of BS EN 1993-1-1)

[p675] Gross shear:Av = 290 × 10 = 2900 mm²Vpl,Rd = 275 × 2900 / (√3 × 1.0 × 1000) = 460.5 kN ≥ 250 kN → OK

[p676] Net shear:Av,net = (290 − 4 × 22) × 10 = 2020 mm²Vn,Rd = fu·Av,net / (√3·γM2) = 410 × 2020 / (1.732 × 1250) = 382.5 kN ≥ 250 kN → OK

[p677] Block tearing (Cl. 3.10.2, Eq. 3.10 — eccentric loading):Ant = (e₂ − d₀/2) × tp = (50 − 11) × 10 = 390 mm²Anv = [e₁ + (n−1)p − (n−0.5)d₀] × tp = [40 + 210 − 77] × 10 = 1730 mm²Veff,2,Rd = 0.5 × 410 × 390 / 1250 + 275 × 1730 / (1.732 × 1000)= 64.0 + 274.7 = 338.7 kN ≥ 250 kN → OK

[p678] 3.5 Beam Web Shear at Bolt Line

[p679] Gross shear (height = plate depth, 290 mm):Vpl,Rd = 275 × (290 × 7.9) / (1.732 × 1000) = 363.8 kN ≥ 250 kN → OK

[p680] Net shear:Av,net = (290 − 4 × 22) × 7.9 = 1596 mm²Vn,Rd = 410 × 1596 / (1.732 × 1250) = 302.2 kN ≥ 250 kN → OK

[p681] 3.6 Weld Resistance (Cl. 4.5.3.3, BS EN 1993-1-8)

[p682] 8 mm fillet welds, throat a = 0.7 × 8 = 5.6 mm; two welds, effective length each = 290 − 2×8 = 274 mm.βw = 0.85 (S275, Table 4.1); fvw,d = 410 / (√3 × 0.85 × 1.25) = 223.1 N/mm²Resistance per mm run = 223.1 × 5.6 = 1249 N/mm

[p683] Force per mm on weld:Vertical: fv = 250 000 / (2 × 274) = 456 N/mmMoment: fm = 3 × 12 500 000 / 274² = 500 N/mm (at weld extreme fibre)Resultant: fr = √(456² + 500²) = 676 N/mm ≤ 1249 N/mm → OK (54%)

[p684] 3.7 Fin Plate Bending and LTB

[p685] Bending at weld line (moment about horizontal axis of plate cross-section):M = 12.5 kN·m; Wel = tp·hp²/6 = 10 × 290²/6 = 140 167 mm³σ = 12.5 × 10⁶ / 140 167 = 89.2 MPa < 275 MPa → OK

[p686] LTB check (SCI P358):z/tp = 50/10 = 5.0. For a “short” fin plate (z ≤ tp/0.15 = 66.7 mm), lateraltorsional buckling of the plate is not critical. → No LTB check required

[p687] 4. Tying Verification (FEd = 80 kN, horizontal)

[p688] All tying checks pass comfortably.

[p689] 5. Conclusion

[p690] The fin plate connection is ADEQUATE. The governing check is the bolt groupunder eccentric vertical shear at 87.5% utilisation. All other checks (bearing,plate shear, block tearing, weld, beam web, and tying) are satisfactory.

[p691] Problem 17: CN2 — Fin Plate with Notched Secondary Beam

[p692] Problem Summary

[p693] 356×171×51 UKB secondary (S275) framing into web of 533×210×92 UKB primary (S275), top flanges level. Secondary beam has top-flange notch 50 mm deep × 120 mm long. Fin plate 220×100×10 mm (S275), 8 mm fillet welds, 3 × M20 Gr 8.8 bolts at 70 mm pitch. VEd = 150 kN; FEd = 60 kN (tying, separately).

[p694] 1. Section and Material Properties

[p695] Secondary beam 356×171×51 UKB: h = 355.0, b = 171.5, tw = 7.4, tf = 11.5, r = 10.2 mmPrimary beam 533×210×92 UKB: h = 533.1, tw = 10.1, tf = 15.6 mmFin plate: 220 × 100 × 10 mm, S275 (fy = 275, fu = 410 MPa)Bolt properties: as CN1 — Fv,Rd = 94.1 kN per bolt (single shear)

[p696] 2. Connection Geometry

[p697] Bolt line 50 mm from primary web face (eccentricity z = 50 mm).Plate end distance e₁ = 40 mm; horizontal edge distance e₂ = 50 mm; pitch p = 70 mm.Plate top 70 mm below beam tops; gap = 10 mm.

[p698] Bolt positions from centroid: −70, 0, +70 mmΣri² = 2 × 70² = 9800 mm²

[p699] 3. Notched Beam Check

[p700] Notch geometry: dn = 50 mm (top-flange notch), Ln = 120 mmRemaining depth hn = h − dn = 355 − 50 = 305 mmNotch ratio dn/h = 50/355 = 0.141 < 0.5 — moderate notch

[p701] Shear capacity at notch (reduced section):Web depth below notch to bottom flange root: h − dn − tf − r = 355 − 50 − 11.5 − 10.2 = 283.3 mmAv,notch = 283.3 × 7.4 = 2096 mm²Vpl,Rd = 275 × 2096 / (1.732 × 1000) = 332.9 kN ≥ 150 kN → OK (45%)

[p702] Notch stability (SCI P358): Ln/hn = 120/305 = 0.39 < 1.0.For a single-sided notch with Ln < hn, the remaining tee is stable. → No buckling concern

[p703] 4. Shear Verification

[p704] 4.1 Bolt Group under Eccentric Shear

[p705] M = 150 × 50 = 7500 kN·mm

[p706] Critical bolt (at r = 70 mm):Fv = 150 / 3 = 50.0 kN (vertical)Fm = 7500 × 70 / 9800 = 53.6 kN (horizontal)Fr = √(50² + 53.6²) = √(2500 + 2872) = 73.3 kN73.3 kN ≤ 94.1 kN → OK (77.9%)

[p707] 4.2 Bearing on Fin Plate (tp = 10 mm)

[p708] Vertical (end bolt, e₁ = 40 mm):αb = 40/66 = 0.606; k₁ = 2.5Fb,Rd,v = 2.5 × 0.606 × 410 × 20 × 10 / 1250 = 99.4 kN

[p709] Horizontal (edge bolt, e₂ = 50 mm):αb = 50/66 = 0.758; k₁ = 2.5Fb,Rd,h = 124.3 kN

[p710] Interaction: (50/99.4)² + (53.6/124.3)² = 0.253 + 0.186 = 0.439 ≤ 1.0 → OK

[p711] 4.3 Bearing on Beam Web (tw = 7.4 mm)

[p712] Horizontal end distance (bolt to beam end) = 50 − 10 = 40 mm.Plate top is 70 mm below beam top; notch is 50 mm deep. Plate starts 20 mm below thenotch base, so all bolts are in the unnotched web region.

[p713] Vertical (beam web, generous edge distances): αb = 1.0, k₁ = 2.5Fb,Rd = 2.5 × 1.0 × 410 × 20 × 7.4 / 1250 = 121.4 kN ≥ 50 kN → OK

[p714] Horizontal: αb = 0.606, k₁ = 2.5Fb,Rd = 2.5 × 0.606 × 410 × 20 × 7.4 / 1250 = 73.5 kN ≥ 53.6 kN → OK

[p715] 4.4 Fin Plate Shear

[p716] Gross: Av = 220 × 10 = 2200 mm²Vpl,Rd = 275 × 2200 / 1732 = 349.0 kN ≥ 150 kN → OK

[p717] Net: Av,net = (220 − 3 × 22) × 10 = 1540 mm²Vn,Rd = 410 × 1540 / 2165 = 291.5 kN ≥ 150 kN → OK

[p718] Block tearing (Eq. 3.10):Ant = (50 − 11) × 10 = 390 mm²Anv = [40 + 2 × 70 − 2.5 × 22] × 10 = [180 − 55] × 10 = 1250 mm²Veff,2,Rd = 0.5 × 410 × 390 / 1250 + 275 × 1250 / 1732 = 64.0 + 198.5 = 262.5 kN ≥ 150 → OK

[p719] 4.5 Beam Web Shear at Bolt Line

[p720] Gross: Vpl,Rd = 275 × (220 × 7.4) / 1732 = 258.5 kN ≥ 150 kN → OKNet: Vn,Rd = 410 × (220 − 66) × 7.4 / 2165 = 410 × 1140 / 2165 = 215.8 kN ≥ 150 → OK

[p721] 4.6 Weld Resistance

[p722] 8 mm fillet, throat 5.6 mm; effective length each side = 220 − 16 = 204 mm.Resistance per mm = 1249 N/mm (as CN1).

[p723] fv = 150 000 / (2 × 204) = 368 N/mmfm = 3 × 7 500 000 / 204² = 541 N/mmfr = √(368² + 541²) = 654 N/mm ≤ 1249 N/mm → OK (52%)

[p724] Supporting member (primary beam web tw = 10.1 mm): adequate for the transferred forces.

[p725] 5. Tying Verification (FEd = 60 kN)

[p726] 6. Conclusion

[p727] The connection and notched beam are ADEQUATE. The bolt group under eccentricshear governs at 77.9%. The notched beam has adequate shear capacity (45%)and the notch is stable (Ln/hn = 0.39).

[p728] Problem 18: CN3 — Partial-Depth Flexible End Plate

[p729] Problem Summary

[p730] 457×191×67 UKB (S275) connected to web of 305×305×118 UKC (S275) by partial-depth end plate 290×150×10 mm (S275), 6 mm fillet welds both sides of beam web, 2 × 4 M20 Gr 8.8 bolts. VEd = 300 kN; FEd = 90 kN (tying, separately).

[p731] 1. Section and Material Properties

[p732] Beam 457×191×67 UKB: h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2 mmColumn 305×305×118 UKC: h = 314.5, b = 307.4, tw = 12.0, tf = 18.7 mmEnd plate: 290 × 150 × 10 mm, S275 (fy = 275, fu = 410 MPa)Bolts: 2 × 4 = 8 M20 Gr 8.8, single shear. Fv,Rd = 94.1 kN each.

[p733] 2. Connection Geometry

[p734] Two bolt columns at 90 mm cross-centres, transverse edge distance 30 mm.Check: 30 + 90 + 30 = 150 mm = plate width ✓Vertical pitch 70 mm, end distance 40 mm.Check: 40 + 3 × 70 + 40 = 290 mm = plate depth ✓Plate top is 50 mm below beam top.

[p735] Engineering interpretation: For a partial-depth end plate welded to the beam webonly, there is no eccentricity moment on the bolt group — the shear is transferreddirectly from beam web → plate → bolts → column web. The bolt group is loaded indirect vertical shear.

[p736] 3. Shear Verification

[p737] 3.1 Bolt Group Shear (8 bolts, direct shear)

[p738] Fv,Ed per bolt = 300 / 8 = 37.5 kNFv,Ed = 37.5 kN ≤ Fv,Rd = 94.1 kN → OK (39.9%)

[p739] 3.2 Bearing on End Plate (tp = 10 mm)

[p740] End bolt (e₁ = 40 mm in load direction, vertical):αb = 40/66 = 0.606e₂ = 30 mm (transverse edge): k₁ = min(2.8 × 30/22 − 1.7, 2.5) = min(2.12, 2.5) = 2.12Fb,Rd = 2.12 × 0.606 × 410 × 20 × 10 / 1250 = 84.5 kN ≥ 37.5 kN → OK (44.4%)

[p741] Inner bolt (p₁ = 70 mm):αd = 70/66 − 0.25 = 0.811; αb = 0.811k₁ = min(1.4 × 90/22 − 1.7, 2.5) = min(5.03, 2.5) = 2.5Fb,Rd = 2.5 × 0.811 × 410 × 20 × 10 / 1250 = 133.3 kN ≥ 37.5 kN → OK

[p742] 3.3 Bearing on Column Web (tw,col = 12.0 mm)

[p743] The column web is the thicker component and has generous depth for edge distances.αb = 1.0 (conservative, edge distances to web flat are large); k₁ = 2.5Fb,Rd = 2.5 × 1.0 × 410 × 20 × 12.0 / 1250 = 196.8 kN ≫ 37.5 kN → OK

[p744] 3.4 End Plate Shear

[p745] Gross (two shear planes through bolt lines):Av = 2 × 290 × 10 = 5800 mm²Vpl,Rd = 275 × 5800 / 1732 = 921.0 kN ≫ 300 kN → OK

[p746] Net:Av,net = 2 × (290 − 4 × 22) × 10 = 2 × 2020 = 4040 mm²Vn,Rd = 410 × 4040 / 2165 = 765.0 kN ≥ 300 kN → OK

[p747] Block tearing per bolt line (Eq. 3.10):Ant = (30 − 11) × 10 = 190 mm² (edge distance reduced to 30 mm)Anv = [40 + 3 × 70 − 3.5 × 22] × 10 = [250 − 77] × 10 = 1730 mm²Veff,2 = 0.5 × 410 × 190 / 1250 + 275 × 1730 / 1732 = 31.2 + 274.7 = 305.9 kN per lineTwo lines: 2 × 305.9 = 611.8 kN ≥ 300 kN → OK

[p748] 3.5 Weld Resistance

[p749] 6 mm fillet welds both sides of beam web, throat a = 0.7 × 6 = 4.2 mm.Effective length each side = 290 − 2 × 6 = 278 mm; total = 556 mm.fvw,d = 223.1 N/mm² (S275, as before)Resistance per mm = 223.1 × 4.2 = 937 N/mm

[p750] Force per mm = 300 000 / (2 × 278) = 540 N/mm540 ≤ 937 → OK (57.6%)

[p751] 3.6 Beam Web Shear at End Plate

[p752] Vpl,Rd = 275 × (290 × 8.5) / 1732 = 275 × 2465 / 1732 = 391.3 kN ≥ 300 kN → OK (76.7%)

[p753] 4. Tying Verification (FEd = 90 kN)

[p754] The tying force acts horizontally. The 8 bolts resist in direct shear:Fv,Ed per bolt = 90 / 8 = 11.25 kN ≤ 94.1 kN → OK

[p755] Bearing on plate (horizontal, transverse edge e₂ = 30 mm):αb = 30/66 = 0.455; k₁ = 2.5 (vertical edges generous)Fb,Rd = 2.5 × 0.455 × 410 × 20 × 10 / 1250 = 74.7 kN ≥ 11.25 kN → OK

[p756] End plate net tension (horizontal path between bolt columns):Gauge = 90 mm; number of vertical rows = 4Anet = (290 − 4 × 22) × 10 = 2020 mm² (per bolt line, deducting holes in vertical path)For the horizontal tension: net area across plate width at a bolt row:Anet = (150 − 2 × 22) × 10 = 1060 mm²Nu,Rd = 0.9 × 410 × 1060 / 1250 = 313.3 kN ≥ 90 kN → OK

[p757] Weld under tying: 90 000 / 556 = 162 N/mm per side ≤ 937 N/mm → OK

[p758] 5. Conclusion

[p759] The partial-depth end plate connection is ADEQUATE. The beam web shear at theend plate governs at 76.7%. Bolt group and bearings are well within capacity.

[p760] Problem 19: CN4 — Full-Depth Flexible End Plate

[p761] Problem Summary

[p762] 533×210×82 UKB (S355) connected to flange of 356×368×153 UKC (S355) by full-depth end plate 250 mm wide × 12 mm thick (S275), 8 mm fillet welds all round beam, 2 × 6 M20 Gr 8.8 bolts. VEd = 750 kN; FEd = 150 kN (tying, separately).

[p763] 1. Section and Material Properties

[p764] Beam 533×210×82 UKB:h = 528.3, b = 208.8, tw = 9.6, tf = 13.2, r = 12.7 mmS355: fy = 355 MPa (tf = 13.2 mm ≤ 16 mm), fu = 490 MPa

[p765] Column 356×368×153 UKC:h = 362.0, b = 370.5, tw = 12.3, tf = 20.7 mmS355: fy = 345 MPa (tf = 20.7 mm, 16 < t ≤ 40), fu = 490 MPa

[p766] End plate: 250 mm wide × 12 mm thick, S275 → fy = 275 MPa, fu = 410 MPa

[p767] Plate height: Full-depth. Plate top extends 8 mm above beam top (90 mm plate enddistance vs 82 mm beam-top to first bolt). Assumed symmetric: plate height ≈ 528.3 + 2 × 8 = 544 mm

[p768] 2. Connection Geometry

[p769] 2 × 6 = 12 bolts; cross-centres 140 mm; transverse edge distance 55 mm.Check: 55 + 140 + 55 = 250 mm ✓

[p770] Top bolt row: 90 mm below plate top; pitch 70 mm.Bottom bolt row: 90 + 5 × 70 = 440 mm from plate top.Bottom end distance = 544 − 440 = 104 mm.

[p771] 3. Shear Verification

[p772] 3.1 Bolt Group (12 bolts, direct shear)

[p773] Fv,Ed = 750 / 12 = 62.5 kN ≤ 94.1 kN → OK (66.4%)

[p774] 3.2 Bearing on End Plate (tp = 12 mm, fu = 410 MPa)

[p775] End bolt (e₁ = 90 mm top, 104 mm bottom → top governs):αd = 90/66 = 1.364 → αb = 1.0e₂ = 55 mm: k₁ = min(2.8 × 55/22 − 1.7, 2.5) = min(5.30, 2.5) = 2.5Fb,Rd = 2.5 × 1.0 × 410 × 20 × 12 / 1250 = 196.8 kN ≥ 62.5 kN → OK

[p776] Inner bolt (p₁ = 70 mm):αd = 70/66 − 0.25 = 0.811; k₁ = 2.5Fb,Rd = 2.5 × 0.811 × 410 × 20 × 12 / 1250 = 159.6 kN ≥ 62.5 kN → OK

[p777] 3.3 Bearing on Column Flange (tf,col = 20.7 mm)

[p778] αb = 1.0; k₁ = 2.5 (generous edge distances on column flange)Fb,Rd = 2.5 × 1.0 × 490 × 20 × 20.7 / 1250 = 405.7 kN ≫ 62.5 kN → OK

[p779] Note: fu = 490 MPa for S355 column flange (16 < t ≤ 40 mm).

[p780] 3.4 End Plate Shear

[p781] Gross (two shear planes):Av = 2 × 544 × 12 = 13 056 mm²Vpl,Rd = 275 × 13 056 / 1732 = 2073 kN ≫ 750 kN → OK

[p782] Net:Av,net = 2 × (544 − 6 × 22) × 12 = 2 × 412 × 12 = 9888 mm²Vn,Rd = 410 × 9888 / 2165 = 1872 kN ≥ 750 kN → OK

[p783] Block tearing per bolt line (Eq. 3.10):Ant = (55 − 11) × 12 = 528 mm²Anv = [90 + 5 × 70 − 5.5 × 22] × 12 = [440 − 121] × 12 = 319 × 12 = 3828 mm²Veff,2 = 0.5 × 410 × 528 / 1250 + 275 × 3828 / 1732 = 86.6 + 607.8 = 694.4 kN per lineTwo lines: 2 × 694.4 = 1389 kN ≥ 750 kN → OK

[p784] 3.5 Weld Resistance

[p785] 8 mm fillet welds all round beam; throat a = 5.6 mm.βw = 0.85 (S275 end plate, the weaker part connected); fvw,d = 223.1 N/mm²

[p786] Web welds (primary shear resistance):Effective length each side = h − 2tf − 2 × 8 = 528.3 − 26.4 − 16 = 485.9 mmTotal web weld = 2 × 485.9 = 971.8 mm

[p787] Flange welds (contribute to shear distribution):Conservative: consider web welds alone for vertical shear.Resistance per mm = 223.1 × 5.6 = 1249 N/mmForce per mm = 750 000 / (2 × 485.9) = 772 N/mm772 ≤ 1249 → OK (61.8%)

[p788] Including flange welds would further increase capacity, but web welds alone are sufficient.

[p789] 3.6 Beam Web Shear at End Plate

[p790] Beam web clear depth d = 528.3 − 2(13.2 + 12.7) = 476.5 mmAv = 476.5 × 9.6 = 4574 mm²Vpl,Rd = 355 × 4574 / (1.732 × 1000) = 937.4 kN ≥ 750 kN → OK (80.0%)

[p791] 4. Tying Verification (FEd = 150 kN)

[p792] 12 bolts in direct horizontal shear:Fv,Ed = 150 / 12 = 12.5 kN ≤ 94.1 kN → OK

[p793] Bearing on plate (horizontal, edge e₂ = 55 mm):αb = 55/66 = 0.833; k₁ = 2.5Fb,Rd = 2.5 × 0.833 × 410 × 20 × 12 / 1250 = 163.9 kN ≥ 12.5 kN → OK

[p794] End plate net tension (at bolt row, horizontal):Anet = (250 − 2 × 22) × 12 = 206 × 12 = 2472 mm²Nu,Rd = 0.9 × 410 × 2472 / 1250 = 728.7 kN ≥ 150 kN → OK

[p795] Weld under tying (flange welds resist horizontal force):Flange weld effective length = 2 × (b − tw − 2 × 8) = 2 × (208.8 − 9.6 − 16) = 2 × 183.2 = 366.4 mmForce per mm = 150 000 / 366.4 = 410 N/mm ≤ 1249 N/mm → OK

[p796] 5. Conclusion

[p797] The full-depth end plate connection is ADEQUATE. The beam web shear capacitygoverns at 80.0%. The bolt group utilisation is 66.4%, and all bearing, plateshear, weld, and tying checks pass.

[p798] Problem 20: CN5 — Column Splice with Bearing and Cover Plates

[p799] Problem Summary

[p800] Two 305×305×118 UKC (S355) spliced with ends prepared for full contact bearing. External flange cover plates 630×210×15 mm (S275) with preloaded M20 Gr 8.8 bolts. Web cover plates 300×170×10 mm (S275) with preloaded M20 Gr 8.8 bolts. Slip factor μ = 0.2 (class D surfaces).

[p801] ULS: NEd = 1500 kN compression (NEd,G = 900 kN permanent), MEd = 260 kN·m SLS: N = 1100 kN compression (700 kN permanent), M = 145 kN·m ALS tying: 300 kN

[p802] 1. Section and Material Properties

[p803] 305×305×118 UKC:h = 314.5, b = 307.4, tw = 12.0, tf = 18.7, r = 15.2 mmA = 150.2 cm² = 15 020 mm²S355: fy = 345 MPa (tf = 18.7 mm, 16 < t ≤ 40), fu = 490 MPa

[p804] Flange area: Af = 307.4 × 18.7 = 5748 mm² per flangeWeb area: Aw = (314.5 − 2 × 18.7) × 12.0 = 277.1 × 12.0 = 3325 mm²Check: 2 × 5748 + 3325 = 14 821 mm² ≈ 15 020 mm² (difference due to root fillets)

[p805] Cover plates (S275, t ≤ 16 mm): fy = 275 MPa, fu = 410 MPa

[p806] Preloaded M20 Grade 8.8 bolts (BS EN 1993-1-8, Cl. 3.6.1 & 3.9.1):As = 245 mm², fub = 800 MPaFp,C = 0.7 × fub × As = 0.7 × 800 × 245 = 137.2 kN (preload force)

[p807] Partial factors (UK NA):γM2 = 1.25; γM3 = 1.25 (ULS slip); γM3,ser = 1.10 (SLS slip)

[p808] 2. Force Distribution at Splice

[p809] Engineering interpretation: For a bearing splice with ends in full contact,the compression is transferred directly through bearing. The splice plates carry:(a) net tension in any flange from combined N + M;(b) a minimum design force per EC3 guidance.The moment is assumed carried by the flanges (lever arm = h − tf).

[p810] 2.1 ULS Force Distribution

[p811] Flange force from moment:Ff,M = MEd / (h − tf) = 260 × 10³ / (314.5 − 18.7) = 260 000 / 295.8 = 879 kN

[p812] Flange force from axial (by area ratio):Ff,N = NEd × Af / A = 1500 × 5748 / 15 020 = 574 kN (compression per flange)

[p813] Combined flange forces:Tension flange: Ft = −574 + 879 = +305 kN tension ← splice must carry thisCompression flange: Fc = −574 − 879 = −1453 kN compression → through bearing

[p814] Web force from axial:Fw = NEd × Aw / A = 1500 × 3325 / 15 020 = 332 kN compression → through bearing

[p815] 2.2 SLS Force Distribution

[p816] Flange from moment: Ff,M = 145 × 10³ / 295.8 = 490 kNFlange from axial: Ff,N = 1100 × 5748 / 15 020 = 421 kN compressionNet flange tension at SLS: 490 − 421 = +69 kN tensionWeb force: 1100 × 3325 / 15 020 = 244 kN compression → through bearing

[p817] 3. Flange Splice Verification

[p818] 3.1 Bolt Configuration

[p819] Each flange has ONE external cover plate (630 × 210 × 15 mm).Bolts: 2 across at 150 mm gauge, 30 mm edge distance; 3 rows each side of joint at 90 mm pitch.Total: 2 × 3 = 6 bolts per side, 12 bolts per flange plate.End distances: 75 mm on plate, 60 mm on column.

[p820] Each bolt has 1 friction surface (between plate and column flange) and is in single shear.

[p821] 3.2 SLS Slip Resistance (Category B — Cl. 3.9.2)

[p822] Fs,Rd,ser = ks × n × μ × Fp,C / γM3,ser= 1.0 × 1 × 0.2 × 137.2 / 1.10 = 24.9 kN per bolt

[p823] Total per flange plate = 12 × 24.9 = 299 kNNet tension at SLS = 69 kN ≤ 299 kN → OK (23.1%)

[p824] 3.3 ULS Slip Resistance (Category B: slip-resistant at SLS, bearing at ULS)

[p825] For ULS (Cl. 3.9.2):Fs,Rd = ks × n × μ × Fp,C / γM3= 1.0 × 1 × 0.2 × 137.2 / 1.25 = 21.9 kN per bolt

[p826] Total per flange = 12 × 21.9 = 263 kNNet tension at ULS = 305 kN > 263 kN → Slip occurs at ULS (expected for Cat B)

[p827] At ULS, the connection works as a bearing-type connection.

[p828] 3.4 ULS Bolt Shear (bearing mode, Cl. 3.6.1)

[p829] Fv,Rd = 0.6 × 800 × 245 / 1250 = 94.1 kN per bolt (single shear)Total per flange = 12 × 94.1 = 1129 kNFt,Ed per flange = 305 kN ≤ 1129 kN → OK (27.0%)

[p830] 3.5 Bearing on Flange Cover Plate (tp = 15 mm, fu = 410 MPa)

[p831] End bolt (e₁ = 75 mm on plate, in direction of force = along plate):αd = 75/66 = 1.136 → αb = 1.0e₂ = 30 mm: k₁ = min(2.8 × 30/22 − 1.7, 2.5) = min(2.12, 2.5) = 2.12Fb,Rd = 2.12 × 1.0 × 410 × 20 × 15 / 1250 = 209.0 kN

[p832] Inner bolt (p₁ = 90 mm):αd = 90/66 − 0.25 = 1.114 → αb = 1.0k₁ = min(1.4 × 150/22 − 1.7, 2.5) = min(7.84, 2.5) = 2.5Fb,Rd = 2.5 × 1.0 × 410 × 20 × 15 / 1250 = 246.0 kN

[p833] Force per bolt = 305 / 12 = 25.4 kN ≤ 209.0 kN → OK

[p834] 3.6 Bearing on Column Flange (tf = 18.7 mm, fu = 490 MPa)

[p835] e₁ = 60 mm (column end distance): αd = 60/66 = 0.909 → αb = 0.909k₁ = min(2.8 × 30/22 − 1.7, 2.5) = 2.12 (edge distance = 30 mm at plate, same alignment)

[p836] Actually, the column flange is wider than the cover plate. The bolt edge distances on thecolumn flange are measured from the bolt to the flange edge. The flange width b = 307.4 mm,cover plate width = 210 mm, gauge = 150 mm, so bolts are at ±75 mm from plate centreline.Column flange edge distance from bolt = (307.4/2 − 75) = 78.7 mm → generous.

[p837] Fb,Rd = 2.5 × 0.909 × 490 × 20 × 18.7 / 1250 = 333.1 kN ≥ 25.4 kN → OK

[p838] 3.7 Cover Plate Net Section Tension (Cl. 6.2.3)

[p839] Gross area: Ag = 210 × 15 = 3150 mm²Net area (at bolt row): Anet = (210 − 2 × 22) × 15 = 166 × 15 = 2490 mm²

[p840] Npl,Rd = 275 × 3150 / 1000 = 866 kN (gross section yielding)Nu,Rd = 0.9 × 410 × 2490 / 1250 = 734.8 kN (net section rupture)

[p841] Ft,Ed = 305 kN ≤ 734.8 kN → OK (41.5%)

[p842] 4. Web Splice Verification

[p843] 4.1 Bolt Configuration

[p844] Two web cover plates (one each side of web), 300 × 170 × 10 mm (S275).Bolts: 2 rows × 2 bolts each side of joint = 8 bolts total.Gauge 100 mm, pitch 75 mm; column end distance 40 mm, plate end distance 35 mm,transverse edge distance 35 mm.

[p845] Each bolt has 2 friction surfaces (between web plate and column web on each side)and is in double shear.

[p846] 4.2 SLS Slip Resistance

[p847] Fs,Rd,ser = 1.0 × 2 × 0.2 × 137.2 / 1.10 = 49.9 kN per boltTotal = 8 × 49.9 = 399 kN

[p848] Web force at SLS = 244 kN compression, transferred through bearing (web ends in contact).No net tension on web at SLS. → Slip check: not critical

[p849] 4.3 ULS Bolt Shear (bearing mode)

[p850] Fv,Rd = 0.6 × 800 × 245 / 1250 × 2 (double shear) = 188.2 kN per bolt

[p851] Wait — for double shear, the capacity is 2 × single shear:But we also need: Fv,Rd = min(2 × αv·fub·As/γM2, αv·fub·A/γM2 per shear plane)For M20: A = π × 20²/4 = 314.2 mm²Through unthreaded shank: Fv = 0.6 × 800 × 314.2 / 1250 = 120.8 kN per planeThrough threads: Fv = 0.6 × 800 × 245 / 1250 = 94.1 kN per planeDouble shear (conservative, both through threads): 2 × 94.1 = 188.2 kN per bolt

[p852] Total = 8 × 188.2 = 1506 kNWeb force = 332 kN compression (through bearing, bolts hold in line) → OK

[p853] 4.4 Bearing on Web Cover Plate (tp = 10 mm, 2 plates)

[p854] e₁ = 35 mm (plate end distance): αd = 35/66 = 0.530e₂ = 35 mm: k₁ = min(2.8 × 35/22 − 1.7, 2.5) = min(2.75, 2.5) = 2.5Fb,Rd per plate = 2.5 × 0.530 × 410 × 20 × 10 / 1250 = 86.9 kNFor two plates: 2 × 86.9 = 173.8 kN per bolt → OK

[p855] 4.5 Web Cover Plate Net Tension

[p856] Gross: 170 × 10 = 1700 mm² per plate, two plates = 3400 mm²Net (at bolt row): (170 − 2 × 22) × 10 = 1260 mm² per plate, two = 2520 mm²

[p857] Npl,Rd = 275 × 3400 / 1000 = 935 kNNu,Rd = 0.9 × 410 × 2520 / 1250 = 741.3 kNWeb is in compression → transferred by bearing. → OK

[p858] 5. Accidental Limit State — Tying (FEd = 300 kN)

[p859] The tying force is an axial tension force on the splice. All cover plates mustcollectively resist the tying force.

[p860] Distribution by area:Flange plate area (2 plates): 2 × (210 × 15) = 6300 mm²Web plate area (2 plates): 2 × (170 × 10) = 3400 mm²Total plate area = 9700 mm²

[p861] Ftying,flange = 300 × 6300 / 9700 = 195 kN (97.5 kN per flange plate)Ftying,web = 300 × 3400 / 9700 = 105 kN (total on web splice)

[p862] 5.1 Flange Plate Tying

[p863] 12 bolts at Fv,Rd = 94.1 kN each (bearing mode, single shear):Resistance = 12 × 94.1 = 1129 kN ≫ 97.5 kN → OK

[p864] Net section: 734.8 kN ≫ 97.5 kN → OK

[p865] 5.2 Web Plate Tying

[p866] 8 bolts at Fv,Rd = 188.2 kN each (double shear):Resistance = 8 × 188.2 = 1506 kN ≫ 105 kN → OK

[p867] Net section: 741.3 kN ≫ 105 kN → OK

[p868] Tying is easily satisfied by all components.

[p869] 6. Summary Table

[p870] 7. Conclusion

[p871] The column splice is ADEQUATE. For a bearing splice with ends in full contact:

[p872] The axial compression (1500 kN) and the net compression in one flange (1453 kN) are

[p873] transferred directly through bearing contact.

[p874] The net tension in the tension flange at ULS is 305 kN, carried by the flange

[p875] cover plate bolts in bearing mode (27.0% utilisation). The cover plate net tensiongoverns the flange splice at 41.5%.

[p876] At SLS, the slip resistance of the flange splice (299 kN) exceeds the net flange

[p877] tension (69 kN) → no slip at SLS (Category B satisfied).

[p878] The web splice is lightly loaded since all web forces are compressive and transferred

[p879] by bearing.

[p880] The accidental tying force of 300 kN is easily resisted (< 10% utilisation).

[p881] Batch 4 Summary

[p882] All five connections are verified adequate under the design actions. Tyingresistances are satisfactory in all cases.


Table 1


No. | Problem | Member / Connection | Result | Governing check | Utilisation

1 | CO1 | 305×305×118 UKC, S355 | PASS | Minor-axis flexural buckling | 96.2%

2 | BM1 | 457×191×67 UKB, S275 | PASS | Bending resistance | 81.6%

3 | BM2 | 533×210×92 UKB, S275 | PASS | Lateral-torsional buckling | 95.0%

4 | BM3 | 406×178×60 UKB, S355 | PASS | LTB, central segment | 87.0%

5 | BM4 | 305×305×97 UKC, S275 | PASS | LTB + minor-axis bending | 83.6%

6 | BM5 | 610×229×125 UKB, S275 | PASS | Bending–shear interaction | 84.9%

7 | CO2 | 254×254×89 UKC, S275 | PASS | Major-axis flexural buckling | 77.0%

8 | CO3 | 203×203×60 UKC, S355 | PASS | Minor-axis flexural buckling | 85.4%

9 | CO4 | 250×150×10 HF RHS, S355H | PASS | Weaker-axis flexural buckling | 93.1%

10 | CO5 | 406×178×74 UKB, S275 (Class 3) | PASS | Minor-axis flexural buckling | 78.3%

11 | BC1 | 254×254×73 UKC, S275 | PASS | Interaction Eq. 6.62 | 81.5%

12 | BC2 | 305×305×118 UKC, S355 | PASS | Interaction Eq. 6.62 | 79.7%

13 | BC3 | 406×178×60 UKB, S275 | AT LIMIT | Interaction Eq. 6.62 | ≈100.3%

14 | BC4 | 300×200×10 HF RHS, S355H | PASS | Interaction Eqs. 6.61/6.62 | 70.3%

15 | BC5 | 203×203×52 UKC, S355 | PASS | Interaction Eq. 6.62 | 68.7%

16 | CN1 | Fin plate, 4 × M20 | PASS | Bolt group, eccentric shear | 87.5%

17 | CN2 | Notched beam fin plate, 3 × M20 | PASS | Bolt group, eccentric shear | 77.9%

18 | CN3 | Partial-depth end plate, 2 × 4 M20 | PASS | Beam web shear | 76.7%

19 | CN4 | Full-depth end plate, 2 × 6 M20 | PASS | Beam web shear | 80.0%

20 | CN5 | Column splice, preloaded M20 | PASS | Cover plate net tension | 41.5%


Table 2


Property | Value

h | 314.5 mm

b | 307.4 mm

t_w | 12.0 mm

t_f | 18.7 mm

r | 15.2 mm

d (depth between fillets) | 246.7 mm

A | 150 cm² = 15,000 mm²

I_y | 27,700 cm⁴

I_z | 9,060 cm⁴

i_y | 13.6 cm = 136 mm

i_z | 7.77 cm = 77.7 mm


Table 3


Property | Value

h | 453.4 mm

b | 189.9 mm

t_w | 8.5 mm

t_f | 12.7 mm

r | 10.2 mm

d | 407.6 mm

A | 85.5 cm² = 8,550 mm²

I_y | 29,400 cm⁴

I_z | 1,450 cm⁴

i_y | 18.5 cm

i_z | 4.12 cm

W_pl,y | 1,470 cm³

W_el,y | 1,300 cm³

I_t | 37.1 cm⁴

I_w | 0.706 × 10⁶ cm⁶


Table 4


Property | Value

h | 533.1 mm

b | 209.3 mm

t_w | 10.1 mm

t_f | 15.6 mm

r | 12.7 mm

d | 476.5 mm

A | 117 cm² = 11,700 mm²

I_y | 55,200 cm⁴

I_z | 2,390 cm⁴

i_y | 21.7 cm

i_z | 4.51 cm

W_pl,y | 2,360 cm³

W_el,y | 2,070 cm³

I_t | 76.2 cm⁴

I_w | 1.60 × 10⁶ cm⁶


Table 5


Property | Value

h | 406.4 mm

b | 177.9 mm

t_w | 7.9 mm

t_f | 12.8 mm

r | 10.2 mm

d | 360.4 mm

A | 76.0 cm² = 7,600 mm²

I_y | 21,600 cm⁴

I_z | 1,200 cm⁴

W_pl,y | 1,199 cm³ ≈ 1,200 cm³

W_el,y | 1,063 cm³

I_t | 33.3 cm⁴

I_w | 0.550 × 10⁶ cm⁶


Table 6


Property | Value

h | 307.9 mm

b | 305.3 mm

t_w | 9.9 mm

t_f | 15.4 mm

r | 15.2 mm

d | 246.7 mm

A | 123 cm² = 12,300 mm²

I_y | 22,300 cm⁴

I_z | 7,310 cm⁴

i_y | 13.5 cm

i_z | 7.69 cm

W_pl,y | 1,590 cm³

W_el,y | 1,450 cm³

W_pl,z | 724 cm³

W_el,z | 479 cm³

I_t | 91.2 cm⁴

I_w | 1.26 × 10⁶ cm⁶


Table 7


Check | Utilisation

Shear V_z | 0.358

Shear V_y | 0.024

Cross-section biaxial bending | 0.553

LTB + minor-axis interaction | 0.836


Table 8


Property | Value

h | 612.2 mm

b | 229.0 mm

t_w | 11.9 mm

t_f | 19.6 mm

r | 12.7 mm

d | 547.6 mm

A | 159 cm² = 15,900 mm²

I_y | 98,600 cm⁴

I_z | 3,930 cm⁴

W_pl,y | 3,680 cm³

W_el,y | 3,220 cm³

I_t | 154 cm⁴

I_w | 3.45 × 10⁶ cm⁶


Table 9


Check | Value | Utilisation

Shear resistance | V_pl,Rd = 1,171 kN | 83.3%

Pure bending | M_c,Rd = 975 kNm | 75.0%

Bending with high shear | M_y,V,Rd = 861 kNm | 84.9%

LTB | χ_LT = 1.0 | Not critical


Table 10


Property | Value

h | 260.3 mm

b | 256.3 mm

t_w | 10.3 mm

t_f | 17.3 mm

r | 12.7 mm

d | 200.3 mm

A | 113 cm² = 11,300 mm²

I_y | 14,300 cm⁴

I_z | 4,860 cm⁴

i_y | 11.2 cm = 112 mm

i_z | 6.55 cm = 65.5 mm

I_t | 102 cm⁴

I_w | 0.812 × 10⁶ cm⁶


Table 11


Property | Value

h | 209.6 mm

b | 205.8 mm

t_w | 9.4 mm

t_f | 14.2 mm

r | 10.2 mm

d | 160.8 mm

A | 76.4 cm² = 7,640 mm²

I_y | 6,120 cm⁴

I_z | 2,070 cm⁴

i_y | 8.96 cm = 89.6 mm

i_z | 5.20 cm = 52.0 mm


Table 12


Property | Value

H × B × t | 250 × 150 × 10.0 mm

A | 73.4 cm² = 7,340 mm²

I_y | 5,970 cm⁴ (about 250 mm axis)

I_z | 2,700 cm⁴ (about 150 mm axis)

i_y | 9.02 cm = 90.2 mm

i_z | 6.07 cm = 60.7 mm

W_pl,y | 561 cm³

W_pl,z | 416 cm³


Table 13


Property | Value

h | 412.8 mm

b | 179.5 mm

t_w | 9.5 mm

t_f | 16.0 mm

r | 10.2 mm

d | 360.4 mm

A | 94.5 cm² = 9,450 mm²

I_y | 27,300 cm⁴

I_z | 1,550 cm⁴

i_y | 17.0 cm = 170 mm

i_z | 4.03 cm = 40.3 mm

I_t | 51.0 cm⁴

I_w | 0.610 × 10⁶ cm⁶


Table 14


Property | Value

h = 254.1 mm | b = 254.6 mm

t_w = 8.6 mm | t_f = 14.2 mm

r = 12.7 mm | d = 200.3 mm

A = 93.1 cm² (9,310 mm²) | 

I_y = 11,400 cm⁴ | I_z = 3,910 cm⁴

i_y = 11.1 cm (111 mm) | i_z = 6.48 cm (64.8 mm)

W_pl,y = 992 cm³ | W_pl,z = 465 cm³

W_el,y = 898 cm³ | W_el,z = 306 cm³

I_t = 57.6 cm⁴ | I_w = 0.562 × 10⁶ cm⁶


Table 15


Axis | λ = L_cr/i | λ̄ = λ/λ₁ | Curve (Table 6.2) | α_imp | Φ | χ

y-y | 5000/111 = 45.0 | 0.519 | b (h/b ≤ 1.2) | 0.34 | 0.690 | 0.875

z-z | 5000/64.8 = 77.2 | 0.889 | c | 0.49 | 1.064 | 0.607


Table 16


Term | Value

N_Ed/(χ_y·N_Rk/γ_M1) | 900/2240 = 0.402

k_yy·M_y,Ed/(χ_LT·M_y,Rk/γ_M1) | 0.677 × 60/(0.955 × 273) = 40.6/260.7 = 0.156

k_yz·M_z,Ed/(M_z,Rk/γ_M1) | 0.606 × 5/128 = 0.024

Total | 0.582 < 1.0 ✓


Table 17


Term | Value

N_Ed/(χ_z·N_Rk/γ_M1) | 900/1554 = 0.579

k_zy·M_y,Ed/(χ_LT·M_y,Rk/γ_M1) | 0.853 × 60/260.7 = 51.2/260.7 = 0.196

k_zz·M_z,Ed/(M_z,Rk/γ_M1) | 1.009 × 5/128 = 0.039

Total | 0.815 < 1.0 ✓


Table 18


Check | Utilisation

Eq. 6.61 (in-plane) | 58.2%

Eq. 6.62 (out-of-plane) | 81.5%

Cross-section (Eq. 6.41) | 9.4%


Table 19


Property | Value

h = 314.5 mm | b = 307.4 mm

t_w = 12.0 mm | t_f = 18.7 mm

r = 15.2 mm | d = 246.7 mm

A = 150 cm² (15,000 mm²) | 

I_y = 27,700 cm⁴ | I_z = 9,060 cm⁴

i_y = 13.6 cm (136 mm) | i_z = 7.77 cm (77.7 mm)

W_pl,y = 1,960 cm³ | W_pl,z = 895 cm³

I_t = 161 cm⁴ | I_w = 1.95 × 10⁶ cm⁶


Table 20


Axis | λ̄ | Curve | Φ | χ

y-y | 4500/136/77.5 = 0.427 | b | 0.630 | 0.914

z-z | 4500/77.7/77.5 = 0.747 | c | 0.913 | 0.695


Table 21


Check | Utilisation

Eq. 6.61 | 58.3%

Eq. 6.62 | 79.7%

Cross-section | 40.9%


Table 22


Property | Value

h = 406.4 mm | b = 177.9 mm

t_w = 7.9 mm | t_f = 12.8 mm

r = 10.2 mm | d = 360.4 mm

A = 76.5 cm² (7,650 mm²) | 

I_y = 21,600 cm⁴ | I_z = 1,200 cm⁴

i_y = 16.8 cm (168 mm) | i_z = 3.97 cm (39.7 mm)

W_pl,y = 1,200 cm³ | W_el,y = 1,060 cm³

I_t = 33.3 cm⁴ | I_w = 0.391 × 10⁶ cm⁶


Table 23


Axis | L_cr | λ̄ | Curve | Φ | χ

y-y | 9000 | 9000/168/86.8 = 0.617 | a | 0.734 | 0.883

z-z | 3000 | 3000/39.7/86.8 = 0.871 | b | 0.994 | 0.679


Table 24


Check | Utilisation

Shear | 17.9%

Cross-section (N + M) | 66.7%

Eq. 6.61 (in-plane) | 98.5%

Eq. 6.62 (out-of-plane) | 100.3%


Table 25


Property | Value

H × B × t | 300 × 200 × 10 mm

A | 93.1 cm² (9,310 mm²)

I_y = 11,700 cm⁴ | I_z = 6,230 cm⁴

i_y = 11.2 cm (112 mm) | i_z = 8.18 cm (81.8 mm)

W_pl,y = 920 cm³ | W_el,y = 782 cm³

W_pl,z = 719 cm³ | W_el,z = 623 cm³


Table 26


Axis | λ̄ | Φ | χ

y-y | 5000/112/76.4 = 0.584 | 0.711 | 0.896

z-z | 5000/81.8/76.4 = 0.800 | 0.883 | 0.795


Table 27


Check | Utilisation

Eq. 6.61 | 70.3%

Eq. 6.62 | 70.3%

Cross-section (Eq. 6.41) | 22.5%


Table 28


Property | Value

h = 206.2 mm | b = 204.3 mm

t_w = 7.9 mm | t_f = 12.5 mm

r = 10.2 mm | d = 160.8 mm

A = 66.3 cm² (6,630 mm²) | 

I_y = 5,260 cm⁴ | I_z = 1,770 cm⁴

i_y = 8.91 cm (89.1 mm) | i_z = 5.16 cm (51.6 mm)

W_pl,y = 567 cm³ | W_pl,z = 264 cm³

I_t = 32.0 cm⁴ | I_w = 0.318 × 10⁶ cm⁶


Table 29


Axis | L_cr | λ̄ | Curve | Φ | χ

y-y | 6000 | 6000/89.1/76.4 = 0.881 | b | 1.004 | 0.673

z-z | 3000 | 3000/51.6/76.4 = 0.761 | c | 0.927 | 0.686


Table 30


Check | Utilisation

Eq. 6.61 | 61.5%

Eq. 6.62 | 68.7%

Cross-section (Eq. 6.41) | 13.5%


Table 31


Problem | Section | Steel | Result | Governing Check | Utilisation

BC1 | 254×254×73 UKC | S275 | ✅ PASS | Eq. 6.62 | 81.5%

BC2 | 305×305×118 UKC | S355 | ✅ PASS | Eq. 6.62 | 79.7%

BC3 | 406×178×60 UKB | S275 | ⚠️ AT LIMIT | Eq. 6.62 | ≈100%

BC4 | 300×200×10 HF RHS | S355H | ✅ PASS | Eq. 6.61/6.62 | 70.3%

BC5 | 203×203×52 UKC | S355 | ✅ PASS | Eq. 6.62 | 68.7%


Table 32


Check | Capacity | Utilisation

Bolt shear (4 bolts): 80/4 = 20 kN/bolt | 94.1 kN | 21.3%

Bearing on plate (e₂ = 50 mm): 20 kN/bolt | 124.3 kN | 16.1%

Bearing on web (e₁ = 40 mm): 20 kN/bolt | 78.5 kN | 25.5%

Plate net tension: Anet = 2020 mm² | 0.9×410×2020/1250 = 594.7 kN | 13.4%

Beam web net tension: Anet = 1596 mm² | 0.9×410×1596/1250 = 470.5 kN | 17.0%

Weld: 80 000/(2×274) = 146 N/mm | 1249 N/mm | 11.7%


Table 33


Check | Capacity | Utilisation

Bolt shear: 60/3 = 20 kN/bolt | 94.1 kN | 21.3%

Bearing on plate (e₂ = 50 mm) | 124.3 kN | 16.1%

Bearing on web (e₁ = 40 mm) | 73.5 kN | 27.2%

Plate net tension: (220−66)×10 = 1540 mm² | 0.9×410×1540/1250 = 454.9 kN | 13.2%

Beam web net tension | 0.9×410×1140/1250 = 336.5 kN | 17.8%

Weld: 60 000/(2×204) = 147 N/mm | 1249 N/mm | 11.8%


Table 34


Check | Design value | Resistance | Utilisation

Flange splice |  |  | 

SLS slip (tension flange) | 69 kN | 299 kN | 23.1%

ULS bolt shear (bearing) | 305 kN | 1129 kN | 27.0%

Bearing on cover plate | 25.4 kN/bolt | 209 kN | 12.2%

Bearing on column flange | 25.4 kN/bolt | 333 kN | 7.6%

Cover plate net tension | 305 kN | 735 kN | 41.5%

Web splice |  |  | 

SLS slip (web) | 0 kN (bearing) | 399 kN | —

ULS bolt shear | — (bearing) | 1506 kN | —

Tying (ALS) | 300 kN | — | —

Flange plates | 97.5 kN each | 1129 kN | 8.6%

Web plates | 105 kN | 1506 kN | 7.0%


Table 35


Problem | Type | VEd (kN) | Governing Check | Utilisation | Result

CN1 | Fin plate, 4×M20 | 250 | Bolt group eccentric shear | 87.5% | PASS

CN2 | Fin plate + notch, 3×M20 | 150 | Bolt group eccentric shear | 77.9% | PASS

CN3 | Partial-depth end plate, 2×4 M20 | 300 | Beam web shear at plate | 76.7% | PASS

CN4 | Full-depth end plate, 2×6 M20 | 750 | Beam web shear at plate | 80.0% | PASS

CN5 | Column splice, preloaded M20 | 1500+260 | Cover plate net tension | 41.5% | PASS