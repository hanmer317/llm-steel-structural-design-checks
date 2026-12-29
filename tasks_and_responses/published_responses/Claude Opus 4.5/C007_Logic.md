[p6] Task 26 — C007: Simply Supported Beam with LTB Check

[p7] 

[p8] Verification Route

[p9] Design verification of a simply supported beam with lateral restraints at ends and at load points only. 457 × 191 × 82 UKB in S275, span 9000 mm, with point loads at third-points (B at 3000 mm, C at 6000 mm). Checks: classification, ULS bending, shear, and lateral-torsional buckling (LTB) with Lcr = 3000 mm between restraints.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Section

[p15] 457 × 191 × 82 UKB, S275

[p16] Span

[p17] 9000 mm (simply supported)

[p18] Self-weight g

[p19] 3 kN/m (UDL, permanent)

[p20] G_1 at B (3000mm)

[p21] 40 kN (permanent)

[p22] G_2 at C (6000mm)

[p23] 20 kN (permanent)

[p24] Q_1 at B

[p25] 60 kN (variable)

[p26] Q_2 at C

[p27] 30 kN (variable)

[p28] LTB Lcr

[p29] 3000 mm (k = 1.0)

[p30] 

[p31] Section Properties — 457 × 191 × 82 UKB

[p32] Property

[p33] Value

[p34] h

[p35] 460.0 mm

[p36] b

[p37] 191.3 mm

[p38] t_w

[p39] 9.9 mm

[p40] t_f

[p41] 16.0 mm

[p42] r

[p43] 10.2 mm

[p44] A

[p45] 104 cm²

[p46] I_y

[p47] 37,100 cm⁴

[p48] I_z

[p49] 1,870 cm⁴

[p50] i_z

[p51] 4.23 cm = 42.3 mm

[p52] W_pl,y

[p53] 1830 cm³

[p54] W_el,y

[p55] 1610 cm³

[p56] I_T

[p57] 69.2 cm⁴

[p58] I_w

[p59] 0.922 dm⁶

[p60] S275 (t_f = 16.0 mm = 16 mm): f_y = 275 N/mm².

[p61] 

[p62] Check 1: Cross-Section Classification

[p63] ε = √(235/275) = 0.924

[p64] 

[p65] Flange: c_f/t_f = (191.3/2-9.9/2-10.2)/16.0

[p66] = (95.65-4.95-10.2)/16.0 = 80.5/16.0 = 5.03

[p67] Class 1: 9ε = 8.32;  5.03 < 8.32  → Class 1

[p68] 

[p69] Web: c_w/t_w = (460-2×16-2×10.2)/9.9 = 407.6/9.9 = 41.2

[p70] Class 1: 72ε = 66.5;  41.2 < 66.5  → Class 1

[p71] 

[p72] Classification: Class 1  ✓

[p73] 

[p74] Check 2: ULS Actions (Eq 6.10b, UK NA)

[p75] UDL: w_Ed = 1.25 × 3 + 0 = 3.75 kN/m (self-wt only)

[p76] 

[p77] At B: F_B = 1.25 × 40 + 1.5 × 60 = 50 + 90 = 140 kN

[p78] At C: F_C = 1.25 × 20 + 1.5 × 30 = 25 + 45 = 70 kN

[p79] 

[p80] Support reactions (taking moments about D):

[p81] R_A = [3.75×9×4.5 + 140×6 + 70×3] / 9

[p82]    = [151.9 + 840 + 210]/9 = 1201.9/9 = 133.5 kN

[p83] R_D = 3.75×9 + 140 + 70 - 133.5 = 33.75+210-133.5 = 110.3 kN

[p84] 

[p85] Bending moments:

[p86] M_B = R_A × 3 - 3.75 × 3²/2 = 133.5×3 - 16.9 = 383.6 kNm

[p87] M_C = R_D × 3 - 3.75 × 3²/2 = 110.3×3 - 16.9 = 314.0 kNm

[p88] 

[p89] Governing: M_Ed = M_B = 383.6 kNm (at B)

[p90] 

[p91] Check 3: Bending Resistance (Clause 6.2.5)

[p92] M_pl,Rd = W_pl,y × f_y / γ_M0

[p93]        = 1830 × 10³ × 275/10⁶ = 503.3 kNm

[p94] Unity = 383.6/503.3 = 0.762  ✓

[p95] 

[p96] Check 4: Shear (Clause 6.2.6)

[p97] V_Ed,max = max(R_A, R_D) = 133.5 kN

[p98] 

[p99] A_v = A - 2bt_f + (t_w+2r)t_f

[p100]    = 10400 - 2(191.3)(16) + (9.9+20.4)(16)

[p101]    = 10400 - 6122 + 485 = 4763 mm²

[p102] 

[p103] V_pl,Rd = 4763 × 275/(√3 × 1000) = 756.8 kN

[p104] Unity = 133.5/756.8 = 0.176  ✓

[p105] 

[p106] Check 5: Lateral-Torsional Buckling (Clause 6.3.2)

[p107] LTB between restraints: Lcr = 3000 mm, k = kw = 1.0.

[p108] 

[p109] Elastic critical moment M_cr:

[p110] M_cr = (π²EI_z/L²) × √[(I_w/I_z) + (L²GI_T)/(π²EI_z)]

[p111] 

[p112] EI_z = 210000 × 1870 × 10⁴ = 3.927 × 10¹² Nmm²

[p113] π²EI_z/L² = π² × 3.927×10¹² / 3000² = 4.306 × 10⁶ N

[p114] 

[p115] I_w/I_z = 0.922×10¹² / (1870×10⁴) = 49,300 mm²

[p116] 

[p117] GI_T = 81000 × 69.2 × 10⁴ = 5.605 × 10¹⁰ Nmm²

[p118] L²GI_T/(π²EI_z) = 9×10⁶ × 5.605×10¹⁰ / (π²×3.927×10¹²)

[p119] = 5.045×10¹⁷ / 3.875×10¹³ = 13,020

[p120] 

[p121] M_cr = 4.306×10⁶ × √(49300 + 13020)

[p122]     = 4.306×10⁶ × √62320 = 4.306×10⁶ × 249.6

[p123]     = 1075 × 10⁶ Nmm = 1075 kNm

[p124] 

[p125] Note: C1 factor for non-uniform bending moment between restraints. The most critical segment is A-B or B-C. For the segment with the higher end moment ratio, C1 may be taken conservatively as 1.0 (uniform moment, worst case).

[p126] 

[p127] Non-dimensional slenderness:

[p128] λ̄_LT = √(W_pl,y × f_y / M_cr)

[p129]      = √(1830×10³ × 275 / (1075×10⁶))

[p130]      = √(503.25×10⁶ / 1075×10⁶) = √0.468 = 0.684

[p131] 

[p132] LTB reduction factor (UK NA, Clause 6.3.2.3):

[p133] 457 × 191 × 82 UKB: h/b = 460/191.3 = 2.40 > 2 → Buckling curve c (α_LT = 0.49, Table 6.5).

[p134] UK NA adopts Clause 6.3.2.3 with β = 0.75 and λ_LT,0 = 0.4.

[p135] Φ_LT = 0.5[1 + α_LT(λ̄_LT - λ_LT,0) + β × λ̄_LT²]

[p136]      = 0.5[1 + 0.49(0.684-0.4) + 0.75×0.684²]

[p137]      = 0.5[1 + 0.139 + 0.351] = 0.745

[p138] 

[p139] χ_LT = 1/(Φ_LT + √(Φ_LT² - β×λ̄_LT²))

[p140]     = 1/(0.745 + √(0.555 - 0.351))

[p141]     = 1/(0.745 + 0.452) = 0.835

[p142] 

[p143] Check: χ_LT ≤ 1.0 and χ_LT ≤ 1/λ̄_LT² = 1/0.468 = 2.14  ✓

[p144] 

[p145] f modification factor (Clause 6.3.2.3(2)):

[p146] For non-uniform moment, the correction factor f may further increase the resistance. Conservatively, f = 1.0 is adopted.

[p147] M_b,Rd = χ_LT × W_pl,y × f_y / γ_M1

[p148]       = 0.835 × 1830×10³ × 275/10⁶ = 420.3 kNm

[p149] 

[p150] Unity = M_Ed/M_b,Rd = 383.6/420.3 = 0.913  ✓

[p151] 

[p152] Summary

[p153] Check

[p154] Resistance

[p155] Applied

[p156] Unity

[p157] Classification

[p158] Class 1

[p159] -

[p160] -

[p161] Bending

[p162] 503.3 kNm

[p163] 383.6 kNm

[p164] 0.762

[p165] Shear

[p166] 756.8 kN

[p167] 133.5 kN

[p168] 0.176

[p169] LTB (χ_LT=0.835)

[p170] 420.3 kNm

[p171] 383.6 kNm

[p172] 0.913

[p173] 

[p174] Conclusion

[p175] The 457 × 191 × 82 UKB beam is ADEQUATE.

[p176] Governing check: LTB at 0.913 utilisation. The 3000 mm unrestrained length produces a moderate slenderness λ̄_LT = 0.684, reducing the capacity by about 17%. With the UK NA method (Clause 6.3.2.3, curve c), the buckling resistance M_b,Rd = 420.3 kNm provides sufficient margin. A refined C1 factor for the actual moment gradient would improve the check further.

[p177] 