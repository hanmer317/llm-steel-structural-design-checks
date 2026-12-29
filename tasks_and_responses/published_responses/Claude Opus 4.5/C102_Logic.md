[p6] Task 56 — C102: Compression-Only Base Plate

[p7] 

[p8] Verification Route

[p9] Verify 600 × 600 × 35 mm base plate (S275) under 305 × 305 × 137 UKC (S355). N_Ed = 2635 kN compression, V_Ed = 100 kN. C25/30 concrete, A_c1 = 2.25 A_c0. BS EN 1993-1-8. Checks: bearing resistance, effective area, plate bending, weld verification, shear transfer.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Column

[p15] 305 × 305 × 137 UKC, S355

[p16] Base plate

[p17] 600 × 600 × 35 mm, S275

[p18] Concrete

[p19] C25/30, f_ck = 25 N/mm²

[p20] N_Ed

[p21] 2635 kN (compression)

[p22] V_Ed

[p23] 100 kN

[p24] Weld

[p25] 8 mm leg fillet, web welds 100 mm each side

[p26] 

[p27] Column Properties — 305 × 305 × 137 UKC

[p28] h = 320.5 mm, b = 309.2 mm

[p29] t_w = 13.8 mm, t_f = 21.7 mm

[p30] 

[p31] Step 1: Bearing Strength (f_jd)

[p32] f_cd = α_cc × f_ck/γ_c = 0.85 × 25/1.5 = 14.17 N/mm²

[p33] 

[p34] Enhancement factor k_j = √(A_c1/A_c0)

[p35] Given A_c1 = 2.25 A_c0:

[p36] k_j = √2.25 = 1.5

[p37] 

[p38] β_j = 2/3 (grout conditions satisfied: f_grout ≥ 0.2f_ck,

[p39]        t_grout ≤ 0.2 × min(b_plate, l_plate) = 0.2×600 = 120 mm)

[p40] 

[p41] f_jd = β_j × k_j × f_cd = (2/3) × 1.5 × 14.17 = 14.17 N/mm²

[p42] 

[p43] Step 2: Effective Bearing Width (c)

[p44] c = t_p × √(f_y/(3×f_jd×γ_M0))

[p45]   = 35 × √(275/(3×14.17×1.0))

[p46]   = 35 × √(275/42.5)

[p47]   = 35 × √6.471 = 35 × 2.544 = 89.0 mm

[p48] 

[p49] Step 3: Effective Area

[p50] Compression only — effective area under column footprint + c projection:

[p51] Effective area under flanges:

[p52] b_eff,flange = b + 2c = 309.2 + 2×89.0 = 487.2 mm

[p53] But ≤ plate width = 600 mm → 487.2 mm  ✓

[p54] l_eff,flange = t_f + 2c = 21.7 + 178 = 199.7 mm

[p55] 

[p56] Check overlap: space between flange inner edges:

[p57] = h - 2t_f = 320.5 - 43.4 = 277.1 mm

[p58] 2c = 178.0 mm < 277.1 mm → no overlap, flanges separate

[p59] 

[p60] Effective area under web:

[p61] b_eff,web = t_w + 2c = 13.8 + 178 = 191.8 mm

[p62] l_eff,web = h - 2t_f - 2c = 277.1 - 178 = 99.1 mm

[p63] But this is the web-only strip between flange zones.

[p64] 

[p65] Total A_eff = 2 × (487.2 × 199.7) + 191.8 × 99.1

[p66] = 2 × 97,293 + 19,007 = 213,594 mm²

[p67] 

[p68] Step 4: Bearing Check

[p69] N_Rd = A_eff × f_jd = 213,594 × 14.17/10³ = 3024.6 kN

[p70] 

[p71] N_Ed/N_Rd = 2635/3024.6 = 0.871  ✓

[p72] 

[p73] Step 5: Plate Bending

[p74] The plate cantilevers c = 89.0 mm from the column edge.

[p75] Bearing pressure under load:

[p76] σ = N_Ed/A_eff = 2635×10³/213,594 = 12.34 N/mm² < f_jd = 14.17 ✓

[p77] 

[p78] Plate bending moment per unit width at column edge:

[p79] m = σ × c²/2 = 12.34 × 89² / 2 = 12.34 × 3960.5 = 48,873 Nmm/mm

[p80] 

[p81] Plate resistance: m_Rd = (t_p²/4) × f_y/γ_M0

[p82] = (35²/4) × 275/1.0 = 306.25 × 275 = 84,219 Nmm/mm

[p83] 

[p84] m/m_Rd = 48,873/84,219 = 0.580  ✓

[p85] 

[p86] Step 6: Weld Verification

[p87] Flange welds: 8 mm leg → a = 0.7 × 8 = 5.6 mm

[p88] Flange weld length: 2 × (b - t_w) = 2 × (309.2-13.8) = 590.8 mm

[p89] Both flanges: 4 × (309.2-13.8)/2 = 4 × 147.7 = 590.8 mm each side

[p90] 

[p91] Total flange weld = 2 flanges × 2 sides × 147.7 mm = 1181.6 mm

[p92] 

[p93] Web welds: 100 mm each side × 2 = 400 mm total

[p94] (a = 5.6 mm as above)

[p95] 

[p96] Total weld length = 1181.6 + 400 = 1581.6 mm

[p97] Total weld area = 1581.6 × 5.6 = 8857 mm²

[p98] 

[p99] Axial force per unit weld area:

[p100] σ_w = 2635×10³/8857 = 297.5 N/mm²

[p101] 

[p102] Weld capacity (S355 parent): f_u = 510 N/mm², β_w = 0.9

[p103] f_vw,d = f_u/(√3 × β_w × γ_M2) = 510/(1.732×0.9×1.25)

[p104] = 510/1.949 = 261.7 N/mm²

[p105] 

[p106] σ_w/f_vw,d = 297.5/261.7 = 1.14 > 1.0 — FAILS

[p107] 

[p108] However: flange welds run full length of flanges (both sides):

[p109] Actual flange weld = 4 × 309.2 = 1236.8 mm

[p110] Total = 1236.8 + 400 = 1636.8 mm, area = 9166 mm²

[p111] σ_w = 2635×10³/9166 = 287.5 N/mm²

[p112] Still > 261.7. Web welds need to be longer.

[p113] 

[p114] Required total weld area = 2635×10³/261.7 = 10,069 mm²

[p115] Required total length = 10069/5.6 = 1798 mm

[p116] With full flange welds = 1237 mm, web = 1798-1237 = 561 mm

[p117] = 281 mm per side → 100 mm given is INSUFFICIENT.

[p118] 

[p119] The 8 mm welds with 100 mm web length are marginally inadequate.

[p120] Minimum web weld = 281 mm per side (or increase leg to 12 mm).

[p121] 

[p122] Step 7: Shear Transfer

[p123] V_Ed = 100 kN

[p124] Friction: μ = 0.2 (steel on grout, SCI guidance)

[p125] F_friction = μ × N_Ed = 0.2 × 2635 = 527 kN

[p126] V_Ed = 100 ≤ 527  ✓  (shear by friction alone)

[p127] 

[p128] Summary

[p129] Check

[p130] Applied

[p131] Resistance

[p132] Unity

[p133] Bearing

[p134] 2635 kN

[p135] 3024.6 kN

[p136] 0.871

[p137] Plate bending

[p138] 48,873

[p139] 84,219 Nmm/mm

[p140] 0.580

[p141] Weld (8mm, 100mm web)

[p142] 297.5

[p143] 261.7 N/mm²

[p144] 1.14*

[p145] Shear (friction)

[p146] 100 kN

[p147] 527 kN

[p148] 0.190

[p149] 

[p150] Conclusion

[p151] Base plate bearing and bending are ADEQUATE. Weld is marginally INADEQUATE.

[p152] The 600 × 600 × 35 mm plate provides bearing capacity of 3025 kN (unity 0.871) and adequate plate bending resistance (unity 0.580). However, the 8 mm fillet welds with only 100 mm web runs each side are overstressed (unity 1.14). Either increase web weld length to 281 mm per side, or increase leg length to 12 mm. Shear is transferred by friction (527 kN >> 100 kN).

[p153] 