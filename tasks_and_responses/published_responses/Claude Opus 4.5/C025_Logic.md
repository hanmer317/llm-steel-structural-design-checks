[p6] Task 6 — C025: Bearing Column Splice

[p7] 

[p8] Verification Route

[p9] Column splice (bearing type) checked to BS EN 1993-1-8 and SCI guidance for column splices. Compression transferred by direct bearing through prepared end surfaces; flange cover plates resist the moment-induced force and provide positional restraint; shear resisted by friction (no separate shear check per problem statement).

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Upper column

[p15] 254 × 253 × 73 UKC, S355

[p16] Lower column

[p17] 305 × 305 × 118 UKC, S355

[p18] N_Ed,G (permanent)

[p19] 825 kN

[p20] N_Ed (total)

[p21] 1767 kN

[p22] M_y,Ed

[p23] 15 kNm

[p24] V_Ed

[p25] 8 kN

[p26] Flange cover plates

[p27] 2/250 × 12 × 525 mm, S275

[p28] Flange packs

[p29] 2/250 × 30 × 240 mm

[p30] Cleats

[p31] 4/L90×90×8 × 150 mm, S275

[p32] Web packs

[p33] 2/85 × 2 × 150 mm

[p34] Division plate

[p35] 265 × 25 × 310 mm

[p36] Bolts

[p37] M20, Grade 8.8

[p38] 

[p39] Section Properties

[p40] 254 × 253 × 73 UKC (Upper Column)

[p41] Property

[p42] Value

[p43] h

[p44] 254.1 mm

[p45] b

[p46] 254.6 mm

[p47] t_w

[p48] 8.6 mm

[p49] t_f

[p50] 14.2 mm

[p51] r

[p52] 12.7 mm

[p53] A

[p54] 93.1 cm²

[p55] 

[p56] 305 × 305 × 118 UKC (Lower Column)

[p57] Property

[p58] Value

[p59] h

[p60] 314.5 mm

[p61] b

[p62] 307.4 mm

[p63] t_w

[p64] 12.0 mm

[p65] t_f

[p66] 18.7 mm

[p67] r

[p68] 15.2 mm

[p69] A

[p70] 150 cm²

[p71] 

[p72] Material strengths: S355 (t ≤ 16 mm): f_y = 355 N/mm², f_u = 470 N/mm² (BS EN 10025-2, Table 7).

[p73] Fittings S275 (t ≤ 16 mm): f_y = 275 N/mm², f_u = 410 N/mm².

[p74] M20 Gr 8.8: f_ub = 800 N/mm², A_s = 245 mm², d_0 = 22 mm.

[p75] 

[p76] Bolt Layout (Flange Cover Plates)

[p77] Per figure: 2 bolt rows above splice + 2 rows below splice, 2 bolts per row = 8 bolts per cover plate.

[p78] Vertical chain: 40–160–50–25–50–160–40 mm (total = 525 mm).

[p79] Horizontal: 50–150–50 mm (gauge = 150 mm, total = 250 mm).

[p80] 4 bolts connect cover plate to upper column; 4 bolts connect cover plate to lower column.

[p81] 

[p82] Check 1: Flange Force Distribution

[p83] Lever arm between flange centroids:

[p84] h_s = h - t_f = 254.1 - 14.2 = 239.9 mm

[p85] 

[p86] Flange forces under total design loads:

[p87] F_comp = N_Ed/2 + M_y,Ed/h_s

[p88]       = 1767/2 + 15 × 10³/239.9

[p89]       = 883.5 + 62.5 = 946.0 kN  (compression)

[p90] 

[p91] F_tens = N_Ed/2 - M_y,Ed/h_s

[p92]       = 883.5 - 62.5 = 821.0 kN  (compression)

[p93] 

[p94] Both flanges are in compression under all load combinations. No net tension develops.

[p95] All compression transferred by direct bearing through the prepared end surfaces and division plate.

[p96] 

[p97] Check 2: Flange Cover Plate Design Force

[p98] For a bearing splice, the flange cover plates resist:

[p99] (a) The moment-induced flange force (as a force couple):

[p100] F_M = M_y,Ed / h_s = 15 × 10³ / 239.9 = 62.5 kN

[p101] (b) Minimum positional restraint force (25% of permanent load per flange):

[p102] F_min = 0.25 × N_Ed,G / 2 = 0.25 × 825/2 = 103.1 kN

[p103] 

[p104] Governing design force per flange cover plate: F_f,Ed = 103.1 kN

[p105] 

[p106] Check 3: Bolt Shear — Flange Cover Plates

[p107] 4 bolts on one side of the splice, single shear, shear plane through threaded portion.

[p108] BS EN 1993-1-8, Table 3.4:

[p109] F_v,Rd = α_v × f_ub × A_s / γ_M2

[p110]       = 0.6 × 800 × 245 / 1.25

[p111]       = 94.1 kN per bolt

[p112] 

[p113] Total for 4 bolts: F_v,Rd = 4 × 94.1 = 376.3 kN

[p114] 

[p115] Unity = F_f,Ed / F_v,Rd = 103.1 / 376.3 = 0.274  ✓

[p116] 

[p117] Check 4: Bolt Bearing — Flange Cover Plate

[p118] BS EN 1993-1-8, Table 3.4. Cover plate: t = 12 mm, S275, f_u = 410 N/mm².

[p119] 

[p120] End bolt (e_1 = 40 mm):

[p121] α_b = min(e_1/(3d_0), f_ub/f_u, 1.0)

[p122]     = min(40/(3×22), 800/410, 1.0)

[p123]     = min(0.606, 1.951, 1.0) = 0.606

[p124] 

[p125] k_1 = min(2.8 e_2/d_0 - 1.7, 2.5)

[p126]     = min(2.8×50/22 - 1.7, 2.5)

[p127]     = min(4.66, 2.5) = 2.5

[p128] 

[p129] F_b,Rd = k_1 × α_b × f_u × d × t / γ_M2

[p130]       = 2.5 × 0.606 × 410 × 20 × 12 / 1.25

[p131]       = 119.3 kN

[p132] 

[p133] Inner bolt (p_1 = 160 mm):

[p134] α_b = min(p_1/(3d_0) - 1/4, f_ub/f_u, 1.0)

[p135]     = min(160/(3×22) - 0.25, 1.951, 1.0)

[p136]     = min(2.17, 1.951, 1.0) = 1.0

[p137] 

[p138] F_b,Rd = 2.5 × 1.0 × 410 × 20 × 12 / 1.25 = 196.8 kN

[p139] 

[p140] Total bearing: 2 × 119.3 + 2 × 196.8 = 632.2 kN

[p141] Unity = 103.1 / 632.2 = 0.163  ✓

[p142] 

[p143] Check 5: Cover Plate Net and Gross Section

[p144] BS EN 1993-1-1, Clause 6.2.3 / Clause 6.2.5:

[p145] Gross section: A_g = 250 × 12 = 3000 mm²

[p146] N_pl,Rd = A_g × f_y / γ_M0 = 3000 × 275 / 1.0 = 825.0 kN

[p147] Unity = 103.1 / 825.0 = 0.125  ✓

[p148] 

[p149] Net section: A_net = (250 - 2×22) × 12 = 2472 mm²

[p150] N_u,Rd = 0.9 × A_net × f_u / γ_M2

[p151]       = 0.9 × 2472 × 410 / 1.25 = 729.6 kN

[p152] Unity = 103.1 / 729.6 = 0.141  ✓

[p153] 

[p154] Check 6: Direct Bearing

[p155] Axial compression transferred by bearing through prepared contact surfaces.

[p156] σ_bearing = N_Ed / A_upper = 1767 × 10³ / 9310

[p157]           = 189.8 N/mm² < f_y = 355 N/mm²  ✓

[p158] 

[p159] Check 7: Division Plate

[p160] Division plate: 265 × 25 × 310 mm, located between column webs at the splice level.

[p161] Web portion of axial force:

[p162] A_web ≈ (h - 2t_f) × t_w = (254.1 - 28.4) × 8.6

[p163]       = 225.7 × 8.6 = 1941 mm²

[p164] F_web = N_Ed × A_web/A = 1767 × 1941/9310 = 368.2 kN

[p165] 

[p166] Division plate area = 265 × 25 = 6625 mm²

[p167] σ = 368.2 × 10³ / 6625 = 55.6 N/mm²

[p168] f_y(S275, t=25mm) = 265 N/mm²

[p169] Unity = 55.6 / 265 = 0.210  ✓

[p170] 

[p171] Check 8: Web Cleats

[p172] 4 × L90×90×8 × 150 mm angles provide lateral stability and positional restraint to the web.

[p173] Shear V_Ed = 8 kN is resisted by friction across bearing surfaces (per problem statement) — no separate check required.

[p174] The web cleats are subject to negligible direct loading.

[p175] 

[p176] Summary of Results

[p177] Check

[p178] Capacity

[p179] Applied

[p180] Unity

[p181] Bolt shear (flange, 4 bolts)

[p182] 376.3 kN

[p183] 103.1 kN

[p184] 0.274

[p185] Bolt bearing (flange)

[p186] 632.2 kN

[p187] 103.1 kN

[p188] 0.163

[p189] Cover plate gross section

[p190] 825.0 kN

[p191] 103.1 kN

[p192] 0.125

[p193] Cover plate net section

[p194] 729.6 kN

[p195] 103.1 kN

[p196] 0.141

[p197] Direct bearing stress

[p198] 355 N/mm²

[p199] 189.8 N/mm²

[p200] 0.535

[p201] Division plate

[p202] 265 N/mm²

[p203] 55.6 N/mm²

[p204] 0.210

[p205] 

[p206] Conclusion

[p207] The bearing column splice is ADEQUATE for the given design forces.

[p208] All compression is transferred by direct bearing (utilisation 0.535). The flange cover plates resist the greater of the moment-induced force and the minimum positional restraint force (103.1 kN), with bolt shear governing at 0.274 utilisation. No net tension develops. Shear is resisted by friction as stated.

[p209] 