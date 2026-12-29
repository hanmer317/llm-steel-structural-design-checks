[p6] Task 11 — C031: Column Base (Heavy UKC)

[p7] 

[p8] Verification Route

[p9] Column base in axial compression with shear, checked to BS EN 1993-1-8 Clause 6.2.5 and SCI P398. Effective area method with design bearing strength f_jd. Same methodology as C030 but with a significantly heavier column section and larger base plate.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Column

[p15] 305 × 305 × 283 UKC, S355

[p16] Base plate

[p17] 800 × 800 × 90 mm, S275

[p18] N_Ed

[p19] 9000 kN

[p20] V_Ed

[p21] 115 kN

[p22] HD bolts

[p23] 4 × M36, Grade 8.8

[p24] Welds

[p25] 8 mm fillet, 150 mm web weld

[p26] f_ck

[p27] 30 N/mm²

[p28] α

[p29] 1.5

[p30] β_j

[p31] 2/3

[p32] 

[p33] Section Properties — 305 × 305 × 283 UKC

[p34] Property

[p35] Value

[p36] h

[p37] 365.3 mm

[p38] b

[p39] 322.2 mm

[p40] t_w

[p41] 26.8 mm

[p42] t_f

[p43] 44.1 mm

[p44] r

[p45] 15.2 mm

[p46] A

[p47] 360 cm²

[p48] S355 (40 < t_f ≤ 63 mm): f_y = 335 N/mm² (BS EN 10025-2, Table 7).

[p49] Base plate S275 (80 < t ≤ 100 mm): f_y = 235 N/mm².

[p50] M36 Gr 8.8: f_ub = 800 N/mm², A_s = 817 mm².

[p51] 

[p52] Check 1: Design Bearing Strength

[p53] BS EN 1993-1-8, Clause 6.2.5 / SCI P398:

[p54] f_cd = f_ck / γ_c = 30 / 1.5 = 20.0 N/mm²

[p55] 

[p56] f_jd = β_j × α × f_cd = (2/3) × 1.5 × 20.0 = 20.0 N/mm²

[p57] 

[p58] Check 2: Effective Area of Base Plate

[p59] c = t_p × √(f_y / (3 × f_jd × γ_M0))

[p60]   = 90 × √(235 / (3 × 20 × 1.0))

[p61]   = 90 × √3.917 = 90 × 1.979 = 178.1 mm

[p62] 

[p63] Check re-entrant dimensions:

[p64] (b - t_w)/2 = (322.2 - 26.8)/2 = 147.7 mm < c = 178.1

[p65] (h - 2t_f)/2 = (365.3 - 88.2)/2 = 138.6 mm < c = 178.1

[p66] Both re-entrant dimensions are less than c — the inner voids between the flanges are completely filled by the effective bearing area.

[p67] 

[p68] The effective area is the full rectangle (b + 2c)(h + 2c) with no deductions:

[p69] A_eff = (b + 2c)(h + 2c)

[p70]      = (322.2 + 356.2)(365.3 + 356.2)

[p71]      = 678.4 × 721.5

[p72]      = 489,446 mm²

[p73] 

[p74] Check: A_eff < plate area = 800 × 800 = 640,000 mm²  ✓

[p75] 

[p76] Check 3: Bearing Resistance

[p77] N_Rd = A_eff × f_jd = 489,446 × 20 / 10³

[p78]     = 9789 kN

[p79] 

[p80] Unity = N_Ed / N_Rd = 9000 / 9789 = 0.919  ✓

[p81] 

[p82] Check 4: Base Plate Bending

[p83] Verified implicitly by the effective area method. Since A_eff × f_jd = 9789 kN ≥ N_Ed = 9000 kN, the 90 mm plate is adequate.

[p84] Actual bearing pressure: σ = N_Ed/A_eff = 9000×10³/489,446

[p85]                        = 18.4 N/mm² < f_jd = 20 N/mm²  ✓

[p86] 

[p87] Check 5: Weld Resistance

[p88] Throat: a = 0.7 × 8 = 5.6 mm

[p89] Flange welds: 4 × b = 4 × 322.2 = 1288.8 mm

[p90] Web welds: 2 × 150 = 300 mm

[p91] Total L = 1288.8 + 300 = 1588.8 mm

[p92] 

[p93] f_vw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm²

[p94] F_w,Rd = 222.8 × 5.6 × 1588.8 / 10³ = 1982.7 kN

[p95] 

[p96] Shear: Unity = 115 / 1982.7 = 0.058  ✓

[p97] 

[p98] Check 6: Holding-Down Bolts

[p99] M36 Gr 8.8: F_v,Rd = 0.6 × 800 × 817 / 1.25

[p100]                    = 313.7 kN per bolt

[p101] Shear per bolt = 115/4 = 28.75 kN

[p102] Unity = 28.75 / 313.7 = 0.092  ✓

[p103] 

[p104] Friction: μ × N_Ed = 0.3 × 9000 = 2700 kN >> 115 kN  ✓

[p105] 

[p106] Summary

[p107] Check

[p108] Resistance

[p109] Applied

[p110] Unity

[p111] Bearing capacity

[p112] 9789 kN

[p113] 9000 kN

[p114] 0.919

[p115] Bearing pressure

[p116] 20.0 N/mm²

[p117] 18.4 N/mm²

[p118] 0.919

[p119] Weld (shear)

[p120] 1982.7 kN

[p121] 115 kN

[p122] 0.058

[p123] HD bolt shear

[p124] 313.7 kN

[p125] 28.75 kN

[p126] 0.092

[p127] 

[p128] Conclusion

[p129] The column base is ADEQUATE.

[p130] Governing check: effective area bearing at 0.919 utilisation. The re-entrants between flanges are fully filled (c = 178.1 mm exceeds both re-entrant dimensions), giving a solid effective area of 489,446 mm². The 90 mm base plate is sufficient.

[p131] 