[p6] Task 81 — C115: Double Fin Plate Connection

[p7] 

[p8] Verification Route

[p9] Verify double fin plate connection. 610x229x113 UKB S355 (both beams). V=300 kN shared by 2 plates. 12mm plates, 430mm deep, 6 M20 bolts per plate. C-shaped attachment weld. SS EN 1993-1-8.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Secondary beam

[p15] 610 x 229 x 113 UKB, S355

[p16] Primary beam

[p17] 610 x 229 x 113 UKB, S355

[p18] V_Ed

[p19] 300 kN (150 per plate)

[p20] Plates

[p21] 430 x 12 mm S355 (×2)

[p22] Bolts

[p23] 6 x M20 cl 8.8, 22mm holes, 60mm pitch

[p24] End distances

[p25] 50mm lower, derived upper

[p26] Horiz edge

[p27] 50mm, projection to bolt = 120mm

[p28] C-weld

[p29] b=64.1, d=543mm, a=3.5mm, e=175mm

[p30] 

[p31] Step 1: Geometry

[p32] Plate depth = 430 mm, 6 bolts at 60 mm pitch:

[p33] Bolt span = 5 x 60 = 300 mm

[p34] Lower end dist = 50 mm

[p35] Upper end dist = 430 - 300 - 50 = 80 mm

[p36] 

[p37] Load per plate assembly: 150 kN

[p38] Eccentricity to bolt line = 120 mm (assumed)

[p39] 

[p40] Step 2: Eccentric Bolt Group Shear

[p41] 6 bolts in one vertical line, 60mm pitch.

[p42] Bolt y positions from centroid: -150,-90,-30,+30,+90,+150 mm

[p43] 

[p44] Direct shear per bolt: V/6 = 150/6 = 25.0 kN

[p45] 

[p46] Eccentric moment: M = 150 x 120 = 18000 kNmm = 18.0 kNm

[p47] Sum(y^2) = 2(150^2+90^2+30^2) = 2(22500+8100+900) = 63000 mm2

[p48] 

[p49] Max moment shear (horizontal, at extreme bolt):

[p50] F_M = M × y_max/Sum(y^2) = 18000×150/63000 = 42.9 kN

[p51] 

[p52] Resultant at extreme bolt:

[p53] F_r = sqrt(25.0^2 + 42.9^2) = sqrt(625+1840) = 49.6 kN

[p54] 

[p55] M20 cl 8.8 thread shear: F_v,Rd = 0.6×800×245/(1.25×10^3)

[p56] = 94.1 kN

[p57] Unity = 49.6/94.1 = 0.527  OK

[p58] 

[p59] Step 3: Bearing — Plate

[p60] 12 mm plate, f_u = 510 N/mm2, d_0 = 22 mm

[p61] 

[p62] Vertical (end bolt, e_1=50mm):

[p63] alpha_d = min(50/(3×22), 1.0) = min(0.758, 1.0) = 0.758

[p64] Horizontal (e_2=50mm):

[p65] k_1 = min(2.8×50/22-1.7, 2.5) = min(4.66, 2.5) = 2.5

[p66] 

[p67] F_b,Rd = 2.5×0.758×510×20×12/(1.25×10^3) = 186.4 kN

[p68] 

[p69] Max bolt force = 49.6 kN

[p70] Unity = 49.6/186.4 = 0.266  OK

[p71] 

[p72] Step 4: Plate Checks

[p73] Gross shear: A_v = 430 × 12 = 5160 mm2

[p74] V_Rd = 5160 × 355/(sqrt(3)×1.0×10^3) = 1057 kN

[p75] Unity = 150/1057 = 0.142  OK

[p76] 

[p77] Net shear: A_v,net = (430-6×22) × 12 = 298×12 = 3576 mm2

[p78] V_Rd,net = 0.9×3576×510/(sqrt(3)×1.25×10^3)

[p79] = 1641/2.165 = 758 kN

[p80] Unity = 150/758 = 0.198  OK

[p81] 

[p82] Block tearing (EN 1993-1-8 Cl 3.10.2):

[p83] A_nt = (50-22/2) × 12 = 39×12 = 468 mm2 (horiz)

[p84] A_nv = (430-50-(5.5×22)) × 12 = (430-50-121)×12 = 259×12 = 3108 mm2

[p85] V_eff,1 = f_u A_nt/gamma_M2 + f_y A_nv/(sqrt(3)gamma_M0)

[p86] = 510×468/(1.25×10^3) + 355×3108/(1.732×10^3)

[p87] = 190.9 + 637.0 = 827.9 kN

[p88] Unity = 150/827.9 = 0.181  OK

[p89] 

[p90] Step 5: C-Shaped Attachment Weld

[p91] Each C-weld carries V/2 = 150 kN at e = 175 mm.

[p92] b = 64.1 mm, d = 543 mm, a = 3.5 mm

[p93] 

[p94] Weld line lengths: vertical = 543 mm, returns = 2×64.1 mm

[p95] Total L = 543 + 2×64.1 = 671.2 mm

[p96] 

[p97] Centroid of C-weld from vertical segment:

[p98] x_bar = 2×64.1×(64.1/2)/(671.2) = 2×64.1×32.05/671.2

[p99] = 4110/671.2 = 6.12 mm

[p100] 

[p101] Properties of C weld group:

[p102] I_x = d^3/12 + 2×b×(d/2)^2 = 543^3/12 + 2×64.1×(271.5)^2

[p103] = 13.34×10^6 + 9.45×10^6 = 22.79×10^6 mm3 (per mm throat)

[p104] 

[p105] Polar J = I_x + I_y

[p106] I_y = 2×64.1^3/12 + 2×64.1×(32.05-6.12)^2 + 543×6.12^2

[p107] = 43940 + 86100 + 20360 = 150400 mm3

[p108] J = 22.79×10^6 + 150400 = 22.94×10^6 mm3

[p109] 

[p110] Moment about centroid: M = 150 × 175 = 26250 kNmm

[p111] For eccentric weld: M = F × e = 150 × (175-6.12+..)

[p112] Simplified: use supplied e = 175 mm

[p113] M = 150 × 175 = 26.25 kNm

[p114] 

[p115] Direct shear: tau_v = 150×10^3/(3.5×671.2) = 63.9 N/mm2

[p116] 

[p117] Max moment stress at extreme point:

[p118] r_max = sqrt((64.1-6.12)^2+(543/2)^2) = sqrt(3362+73710)

[p119] = sqrt(77072) = 277.6 mm

[p120] tau_M = M×r_max/(a×J) = 26.25×10^6×277.6/(3.5×22.94×10^6)

[p121] = 7.286×10^9/80.29×10^6 = 90.7 N/mm2

[p122] 

[p123] Resultant (max): tau_r ≈ sqrt(63.9^2+90.7^2) = 110.9 N/mm2

[p124] 

[p125] Weld strength: f_vw,d = f_u/(sqrt(3)×beta_w×gamma_M2)

[p126] S355: beta_w = 0.9, f_u = 510

[p127] = 510/(1.732×0.9×1.25) = 510/1.948 = 261.8 N/mm2

[p128] Unity = 110.9/261.8 = 0.424  OK

[p129] 

[p130] Summary

[p131] Check

[p132] Unity

[p133] Status

[p134] Bolt group shear

[p135] 0.527

[p136] OK

[p137] Bearing (plate)

[p138] 0.266

[p139] OK

[p140] Plate gross shear

[p141] 0.142

[p142] OK

[p143] Plate net shear

[p144] 0.198

[p145] OK

[p146] Block tearing

[p147] 0.181

[p148] OK

[p149] C-weld

[p150] 0.424

[p151] OK

[p152] 

[p153] Conclusion

[p154] Double fin plate connection is ADEQUATE.

[p155] The governing check is the eccentric bolt group shear at unity 0.527. All plate checks (gross/net shear, block tearing) and bearing pass comfortably. The C-shaped attachment weld passes at 0.424 unity. The 300 kN reaction is effectively shared between two symmetric plate assemblies.

[p156] 