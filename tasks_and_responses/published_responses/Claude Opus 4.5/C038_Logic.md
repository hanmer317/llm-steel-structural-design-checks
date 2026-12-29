[p6] Task 36 — C038: Morris (Diagonal) Stiffener Design

[p7] 

[p8] Verification Route

[p9] Design Morris (diagonal) stiffeners for a 686 × 254 × 125 UKB column web panel subject to high shear. The stiffened web must resist at least 1500 kN shear. The unstiffened web shear resistance is 1280 kN. Checks: stiffener force from panel shear, stiffener classification, axial resistance, and weld verification. BS EN 1993-1-8.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Column

[p15] 686 × 254 × 125 UKB, S275

[p16] Rafter

[p17] 533 × 210 × 92 UKB

[p18] V_wp,Ed (panel shear)

[p19] 1344 kN

[p20] Total bolt-row tension

[p21] 1500 kN

[p22] Unstiffened V_wp,Rd

[p23] 1280 kN

[p24] Required V_wp,Rd

[p25] >= 1500 kN

[p26] Morris stiffener

[p27] 100 × 10 mm (pair), S275

[p28] Angle to horizontal

[p29] 55 deg

[p30] Welds

[p31] 8 mm leg fillet

[p32] 

[p33] Column Properties — 686 × 254 × 125 UKB

[p34] h = 677.9 mm, b = 253.0 mm

[p35] t_w = 11.7 mm, t_f = 16.2 mm, r = 15.2 mm

[p36] d = h - 2t_f - 2r = 677.9 - 32.4 - 30.4 = 615.1 mm

[p37] f_y = 265 N/mm² (t_f > 16 mm → reduced, but 16.2 ≈ 16,

[p38]      conservatively adopt 265 N/mm²)

[p39] 

[p40] Step 1: Additional Shear Required from Stiffeners

[p41] V_wp,Ed = 1344 kN (actual panel shear)

[p42] Required resistance = 1500 kN (design target)

[p43] Unstiffened V_wp,Rd = 1280 kN

[p44] 

[p45] Additional shear from stiffeners:

[p46] V_s = Required - V_wp,Rd,unstiffened = 1500 - 1280 = 220 kN

[p47] 

[p48] Step 2: Stiffener Axial Force

[p49] The Morris stiffener acts as a diagonal strut/tie across the web panel. The axial force in the stiffener is related to the supplementary shear:

[p50] The stiffener at angle θ = 55° to horizontal

[p51] 

[p52] Horizontal component of stiffener force provides shear:

[p53] V_s = F_s × cos(θ)

[p54] F_s = V_s / cos(55°) = 220 / 0.5736 = 383.5 kN

[p55] 

[p56] This is the axial compression in the stiffener pair.

[p57] 

[p58] Step 3: Stiffener Classification

[p59] b_sg = 100 mm, t_s = 10 mm

[p60] From Section A-A: b_sn = 75 mm (net after corner cut)

[p61] 

[p62] ε = √(235/275) = 0.924

[p63] Outstand ratio: b_sn/t_s = 75/10 = 7.5

[p64] Class 3 limit (outstand): 14ε = 12.9; 7.5 < 12.9 → OK

[p65] Class 1 limit: 9ε = 8.3; 7.5 < 8.3 → Class 1  ✓

[p66] 

[p67] Step 4: Stiffener Compression Resistance

[p68] The pair of stiffeners acts as a strut. Effective section includes stiffener plates plus a strip of web:

[p69] Stiffener area = 2 × b_sn × t_s = 2 × 75 × 10 = 1500 mm²

[p70] 

[p71] Effective web strip included:

[p72] Length along web ≈ 15ε × t_w each side = 15×0.924×11.7 = 162 mm

[p73] 

[p74] A_eff = 1500 + 162 × 11.7 = 1500 + 1895 = 3395 mm²

[p75] 

[p76] Crushing resistance:

[p77] N_Rd = A_eff × f_y / γ_M0 = 3395 × 275/10³ = 933.6 kN

[p78] 

[p79] F_s = 383.5 kN

[p80] Unity = 383.5/933.6 = 0.411  ✓

[p81] 

[p82] Step 5: Stiffener Buckling

[p83] Buckling length along stiffener diagonal:

[p84] Panel depth d = 615.1 mm

[p85] Diagonal length = d/sin(55°) = 615.1/0.8192 = 750.8 mm

[p86] Buckling length = 0.7 × 750.8 = 525.6 mm (both ends welded)

[p87] 

[p88] Second moment of area (about weak axis):

[p89] I_s = t_s × (2×b_sn + t_w)³/12

[p90]    = 10 × (150 + 11.7)³/12 = 10 × 161.7³/12

[p91]    = 10 × 4,229,681/12 = 3,524,734 mm⁴

[p92] 

[p93] i = √(I_s/A_eff) = √(3.525×10⁶/3395) = √1038 = 32.2 mm

[p94] 

[p95] λ̄ = (L_cr/i)/λ₁ = (525.6/32.2)/(93.9×0.924)

[p96]    = 16.33/86.8 = 0.188

[p97] 

[p98] λ̄ < 0.2 → χ = 1.0 (no buckling reduction)

[p99] 

[p100] N_b,Rd = 1.0 × 3395 × 275/10³ = 933.6 kN

[p101] Unity = 383.5/933.6 = 0.411  ✓

[p102] 

[p103] Step 6: Stiffened Web Panel Shear Resistance

[p104] V_wp,Rd,stiffened = V_wp,Rd,unstiffened + F_s × cos(θ)

[p105] = 1280 + 933.6 × cos(55°) = 1280 + 933.6 × 0.5736

[p106] = 1280 + 535.5 = 1815.5 kN

[p107] 

[p108] Required: ≥ 1500 kN → 1815.5 kN ≥ 1500 kN  ✓

[p109] Unity (actual shear) = 1344/1815.5 = 0.740  ✓

[p110] 

[p111] Step 7: Weld Verification

[p112] 8 mm leg fillet welds to flanges and web

[p113] a = 0.7 × 8 = 5.6 mm

[p114] f_vw,d = 430/(√3 × 0.85 × 1.25) = 233.8 N/mm²

[p115] 

[p116] Stiffener force per pair = 383.5 kN (or max 933.6 kN capacity)

[p117] 

[p118] Weld to column flange (each stiffener end):

[p119] l_w = 2 × (b_sn - corner cut) ≈ 2 × 60 = 120 mm per stiffener

[p120] Total (pair) = 4 × 60 = 240 mm

[p121] F_w,fl = 5.6 × 240 × 233.8/10³ = 314.2 kN

[p122] 

[p123] Weld to web (each stiffener, both sides along diagonal):

[p124] l_w,web = 2 × diagonal length = 2 × 750.8 = 1501.6 mm per stiff.

[p125] Total (pair) = 2 × 1501.6 = 3003.2 mm

[p126] F_w,web = 5.6 × 3003.2 × 233.8/10³ = 3932 kN

[p127] 

[p128] Total weld capacity >> 383.5 kN  ✓

[p129] 

[p130] Summary

[p131] Check

[p132] Resistance

[p133] Demand

[p134] Unity

[p135] Stiffener axial (crushing)

[p136] 933.6 kN

[p137] 383.5 kN

[p138] 0.411

[p139] Stiffener buckling

[p140] 933.6 kN

[p141] 383.5 kN

[p142] 0.411

[p143] Stiffened web shear

[p144] 1815.5 kN

[p145] 1500 kN req'd

[p146] OK

[p147] Actual shear check

[p148] 1815.5 kN

[p149] 1344 kN

[p150] 0.740

[p151] Welds

[p152] >> demand

[p153] 383.5 kN

[p154] OK

[p155] 

[p156] Conclusion

[p157] The Morris stiffener design is ADEQUATE.

[p158] A pair of 100 × 10 mm Morris stiffeners at 55° provides a stiffened web panel shear resistance of 1815.5 kN, exceeding both the 1500 kN design target and the 1344 kN applied shear (0.740 utilisation). The stiffener axial force of 383.5 kN is well within the crushing/buckling resistance of 933.6 kN (0.411). The non-dimensional slenderness of 0.188 confirms negligible buckling susceptibility.

[p159] 