[p6] Task 16 — C057: Sway Stability Assessment

[p7] 

[p8] Verification Route

[p9] Susceptibility to second-order effects assessed using the elastic critical load ratio α_cr per BS EN 1993-1-1, Clause 5.2.1(4)B. A braced multi-storey frame is checked storey-by-storey. If α_cr ≥ 10 for all storeys, first-order analysis is sufficient and second-order effects may be neglected.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Building length

[p15] 48 m (8 bays at 6 m)

[p16] Frame width

[p17] 14 m (8 m + 6 m braced bay)

[p18] Storeys

[p19] 5.0 m + 3 × 4.5 m = 18.5 m total

[p20] Bracing

[p21] At each end gable (2 braced bays)

[p22] F_w (char.)

[p23] 925 kN (windward face)

[p24] Roof

[p25] g_k = 0.90, q_k = 0.60 kN/m²

[p26] Floor

[p27] g_k = 3.70, q_k = 3.30 kN/m²

[p28] α_h = α_m

[p29] 1.0

[p30] 

[p31] Step 1: ULS Load Combination (Wind Leading)

[p32] BS EN 1990, Eq 6.10a (UK NA) — maximises vertical load for conservative α_cr:

[p33] 1.35 G_k + 1.5 ψ_0,w W_k + 1.5 ψ_0 Q_k

[p34] 

[p35] ψ_0 = 0.7 (offices, BS EN 1990 Table NA.A1.1)

[p36] ψ_0 = 0.5 (snow, H ≤ 1000 m a.s.l.)

[p37] 

[p38] ULS vertical loads (building plan area = 48 × 14 = 672 m²):

[p39] Floor: w_d = 1.35×3.70 + 1.05×3.30 = 4.995 + 3.465 = 8.46 kN/m²

[p40] V_floor = 8.46 × 672 = 5685 kN per floor level

[p41] 

[p42] Roof:  w_d = 1.35×0.90 + 0.75×0.60 = 1.215 + 0.45 = 1.665 kN/m²

[p43] V_roof = 1.665 × 672 = 1119 kN

[p44] 

[p45] Cumulative vertical load V_Ed above each storey:

[p46] Above storey 4 (roof):       V = 1119 kN

[p47] Above storey 3 (3rd floor):  V = 1119 + 5685 = 6804 kN

[p48] Above storey 2 (2nd floor):  V = 6804 + 5685 = 12,489 kN

[p49] Above storey 1 (1st floor):  V = 12,489 + 5685 = 18,174 kN

[p50] 

[p51] Step 2: Design Horizontal Forces

[p52] ULS wind (leading action):

[p53] H_wind = 1.5 × 925 = 1387.5 kN (total on building)

[p54] Distribution by tributary height (total 18.5 m):

[p55] Roof:  1387.5 × 2.25/18.5 = 168.8 kN

[p56] 3rd:   1387.5 × 4.50/18.5 = 337.5 kN

[p57] 2nd:   1387.5 × 4.50/18.5 = 337.5 kN

[p58] 1st:   1387.5 × 4.75/18.5 = 356.3 kN

[p59] 

[p60] Equivalent horizontal forces (imperfections):

[p61] BS EN 1993-1-1, Clause 5.3.2(3). φ = 1/200 × α_h × α_m = 0.005.

[p62] EHF_roof = 0.005 × 1119 = 5.6 kN

[p63] EHF_floor = 0.005 × 5685 = 28.4 kN per floor

[p64] 

[p65] Total horizontal force per level:

[p66] H_roof = 168.8 + 5.6 = 174.4 kN

[p67] H_3rd  = 337.5 + 28.4 = 365.9 kN

[p68] H_2nd  = 337.5 + 28.4 = 365.9 kN

[p69] H_1st  = 356.3 + 28.4 = 384.7 kN

[p70] 

[p71] Storey shear (sum of forces above storey):

[p72] Storey 4: H_Ed = 174.4 kN

[p73] Storey 3: H_Ed = 174.4 + 365.9 = 540.3 kN

[p74] Storey 2: H_Ed = 540.3 + 365.9 = 906.2 kN

[p75] Storey 1: H_Ed = 906.2 + 384.7 = 1290.9 kN

[p76] 

[p77] Step 3: Storey Sways (from Computer Analysis)

[p78] Storey

[p79] Height h (mm)

[p80] δ_H,Ed (mm)

[p81] 4 (3rd → roof)

[p82] 4500

[p83] 8.9

[p84] 3 (2nd → 3rd)

[p85] 4500

[p86] 10.2

[p87] 2 (1st → 2nd)

[p88] 4500

[p89] 10.7

[p90] 1 (ground → 1st)

[p91] 5000

[p92] 10.2

[p93] 

[p94] Step 4: Elastic Critical Load Ratio

[p95] BS EN 1993-1-1, Clause 5.2.1(4)B:

[p96] α_cr,i = (H_Ed,i × h_i) / (V_Ed,i × δ_H,Ed,i)

[p97] 

[p98] Storey 4: α_cr = (174.4 × 4500)/(1119 × 8.9)

[p99]         = 784,800 / 9,959 = 78.8

[p100] 

[p101] Storey 3: α_cr = (540.3 × 4500)/(6804 × 10.2)

[p102]         = 2,431,350 / 69,401 = 35.0

[p103] 

[p104] Storey 2: α_cr = (906.2 × 4500)/(12,489 × 10.7)

[p105]         = 4,077,900 / 133,633 = 30.5  ← GOVERNS

[p106] 

[p107] Storey 1: α_cr = (1290.9 × 5000)/(18,174 × 10.2)

[p108]         = 6,454,500 / 185,375 = 34.8

[p109] 

[p110] Summary

[p111] Storey

[p112] H_Ed (kN)

[p113] V_Ed (kN)

[p114] h (mm)

[p115] δ (mm)

[p116] α_cr

[p117] 4

[p118] 174.4

[p119] 1119

[p120] 4500

[p121] 8.9

[p122] 78.8

[p123] 3

[p124] 540.3

[p125] 6804

[p126] 4500

[p127] 10.2

[p128] 35.0

[p129] 2

[p130] 906.2

[p131] 12,489

[p132] 4500

[p133] 10.7

[p134] 30.5

[p135] 1

[p136] 1290.9

[p137] 18,174

[p138] 5000

[p139] 10.2

[p140] 34.8

[p141] 

[p142] Conclusion

[p143] The building is NOT susceptible to second-order effects.

[p144] Minimum α_cr = 30.5 (storey 2) >> 10 (BS EN 1993-1-1, Clause 5.2.1(3)). First-order elastic analysis is sufficient for this braced frame. The bracing system provides adequate lateral stiffness relative to the vertical loads.

[p145] 