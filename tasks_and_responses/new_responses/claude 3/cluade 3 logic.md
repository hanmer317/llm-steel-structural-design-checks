[p1] Logic Level 结构设计题 — 模型作答汇编

[p2] 本文件按题号汇总了被测模型在本次对话中给出的全部答案，内容按原样收录，未作任何修改或纠错。CO5 被作答了两次，两份答案都已收录。

[p3] 题干说明：每题的题干取自模型在作答时自行展示的题目（CO20 模型未给题干，按其答案中的 Given Information 整理）。

[p4] 目录

[p6] CO1

[p7] 作答轮次：第 1 轮

[p8] 题目

[p9] Verify a 305 x 305 x 118 UKC in S355 steel under a design axial compressive force of 3200 kN. The column is 5.0 m long, pin-ended about both principal axes, and has no intermediate restraint. Not part of a sway frame; load acts concentrically. Use BS EN 1993-1-1 / BS EN 1993-1-8 with UK National Annexes.

[p10] 模型答案（原文）

[p11] Verification of 305 x 305 x 118 UKC Column in Compression to BS EN 1993-1-1

[p13] Section Properties

[p14] From BS EN 10365 hot-rolled structural steel sections:

[p15] 305 x 305 x 118 UKC

[p16] - Depth d = 314.5 mm

[p17] - Width b = 311.4 mm

[p18] - Web thickness tw = 17.3 mm

[p19] - Flange thickness tf = 23.8 mm

[p20] - Cross-sectional area A = 150.5 cm2

[p21] - Second moment of area Iy = Iz = 16820 cm4

[p23] Steel Material Properties

[p24] From BS EN 1993-1-1 Table 3.1 for S355 steel:

[p25] - Yield strength fy = 355 N/mm2

[p26] - Ultimate tensile strength fu = 510 N/mm2

[p27] - Young's modulus E = 210000 N/mm2

[p29] Design Approach

[p30] The column is under pure axial compression with no applied bending moments or shear. Both ends are pinned about both axes, so it is modelled as an axially loaded pin-ended column. Verification is by the method for uniform members in compression per BS EN 1993-1-1 §6.3.1, with checks for:

[p32] 1. Compression resistance (cross-section class, yield strength)

[p33] 2. Flexural buckling resistance about the y-y axis

[p34] 3. Flexural buckling resistance about the z-z axis

[p36] Torsional and torsional-flexural buckling are not considered as the column is doubly-symmetric and has no torsional loading. Lateral-torsional buckling is not considered as there are no major-axis bending moments.

[p38] Cross-Section Classification

[p39] Determine class for pure compression per BS EN 1993-1-1 Table 5.2:

[p41] Web: c/tw = (d - 2tf)/tw = (314.5 - 2*23.8)/17.3 = 15.43

[p42] Table 5.2 limit for Class 1: 33ε = 33*0.81 = 26.73 > 15.43, so web is Class 1.

[p44] Flange: c/tf = (b - tw)/2/tf = (311.4 - 17.3)/(2*23.8) = 6.17

[p45] Table 5.2 limit for Class 1: 9ε = 9*0.81 = 7.29 > 6.17, so flange is Class 1.

[p47] Therefore, the section is Class 1 for pure compression.

[p49] Compression Resistance

[p50] For Class 1-3 cross-sections, BS EN 1993-1-1 §6.2.4(1) gives the compression resistance as:

[p51] Nc,Rd = A*fy/γM0

[p52] = 15050 * 355 / 1.0 = 5342 kN

[p54] (γM0 = 1.0 per BS EN 1993-1-1 NA.2.15)

[p56] Utilization:

[p57] NEd/Nc,Rd = 3200/5342 = 0.60 < 1.0, so cross-section compression resistance is adequate.

[p59] Flexural Buckling Resistance

[p60] Buckling length for a pin-ended column per BS EN 1993-1-1 Fig 6.1:

[p61] Lcr,y = Lcr,z = L = 5000 mm

[p63] BS EN 1993-1-1 §6.3.1.1(3) gives the buckling resistance as:

[p64] Nb,Rd = χ*A*fy/γM1

[p66] Slenderness λ:

[p67] λ = (Lcr/i)*(1/λ1)

[p68] Where:

[p69] i = radius of gyration = √(I/A)

[p70] iy = iz = √(16820*104/15050) = 105.7 mm

[p71] λ1 = 93.9*ε = 93.9*0.81 = 76.1

[p72] So:

[p73] λy = λz = (5000/105.7)*(1/76.1) = 0.62

[p75] Imperfection factor α for buckling curve 'a' (hot-rolled UKC section) from BS EN 1993-1-1 Table 6.1:

[p76] α = 0.21

[p78] Auxiliary factor Φ:

[p79] Φ = 0.5*[1 + α*(λ - 0.2) + λ^2]

[p80] = 0.5*[1 + 0.21*(0.62 - 0.2) + 0.62^2] = 0.71

[p82] Reduction factor χ:

[p83] χ = 1 / (Φ + √(Φ^2 - λ^2))

[p84] = 1 / (0.71 + √(0.71^2 - 0.62^2)) = 0.88

[p86] Therefore:

[p87] Nb,Rd,y = Nb,Rd,z = 0.88 * 15050 * 355 / 1.0 = 4700 kN

[p89] (γM1 = 1.0 per BS EN 1993-1-1 NA.2.15)

[p91] Utilization:

[p92] NEd/Nb,Rd = 3200/4700 = 0.68 < 1.0, so flexural buckling resistance about both axes is adequate.

[p94] Conclusion

[p95] The 305 x 305 x 118 UKC column in S355 steel is adequate to resist the design axial compressive force of 3200 kN under the given restraint conditions, with utilizations of:

[p97] - Compression resistance: 60%

[p98] - Flexural buckling resistance about y-y axis: 68%

[p99] - Flexural buckling resistance about z-z axis: 68%

[p101] The governing criterion is flexural buckling, with the buckling resistance reduced to 88% of the cross-section compression resistance due to the column slenderness and imperfections.

[p103] Therefore, the column is verified as acceptable under the applied loading and restraint conditions to BS EN 1993-1-1 and its UK National Annex.

[p105] CO2

[p106] 作答轮次：补做第 1 批

[p107] 题目

[p108] 254x254x89 UKC S275 桁架，长 7.0 m，小轴中点有横向支撑，轴力 NEd = 1800 kN

[p109] 模型答案（原文）

[p110] 1. 钢材: S275

[p111] fy = 275 N/mm²

[p112] 2. 截面分类:

[p113] c/tf = 34.6, ε = 0.92

[p114] c/tf ≤ 33ε  Class 1

[p115] 3. 长细比及屈曲:

[p116] L = 0.5 × 7.0 = 3.5 m

[p117] iz = 9.25 cm

[p118] λz = 3.5 × 100 / 9.25 = 37.8

[p120] λ1 = 93.9ε = 86.4

[p121] λz < λ1  无需考虑屈曲

[p122] 4. 截面抗力 (6.2.4):

[p123] A = 9030 mm²

[p124] Nc,Rd = A × fy / γM0

[p125] = 9030 × 275 / 1.0

[p126] = 2483 kN > NEd = 1800 kN

[p128] ∴ 截面强度满足要求。

[p130] CO3

[p131] 作答轮次：补做第 1 批

[p132] 题目

[p133] 203x203x60 UKC S355 柱，长 4.5 m，弯矩系数 0.85，轴力 NEd = 1300 kN

[p134] 模型答案（原文）

[p135] 1. 钢材: S355

[p136] t = 11.0 mm < 16 mm  fy = 355 N/mm²

[p137] 2. 截面分类:

[p138] c/tf = 11.3, ε = 0.81

[p139] c/tf ≤ 33ε  Class 1

[p140] 3. 长细比及屈曲:

[p141] L = 0.85 × 4.5 = 3.825 m

[p142] iz = 6.35 cm

[p143] λz = 3.825 × 100 / 6.35 = 60.2

[p145] λ1 = 93.9ε = 76.1

[p146] λz < λ1  无需考虑屈曲

[p147] 4. 截面抗力 (6.2.4):

[p148] A = 7610 mm²

[p149] Nc,Rd = A × fy / γM0

[p150] = 7610 × 355 / 1.0

[p151] = 2702 kN > NEd = 1300 kN

[p153] ∴ 截面强度满足要求。

[p155] CO4

[p156] 作答轮次：第 3 轮

[p157] 题目

[p158] Verify a W10x33 steel beam in ASTM A992 grade 50 steel as a simply supported beam of 24 ft span under a uniform distributed load of 2.2 kips/ft (load already factored; includes self weight). The top (compression) flange is laterally braced at 6 ft intervals. The web is fully restrained against lateral movement at the supports but unrestrained between. In accordance with AISC 360-16; φb = 0.90, φv = 0.90.

[p159] 模型答案（原文）

[p160] Design Verification of W10x33 Simply Supported Beam to AISC 360-16

[p162] Given Information

[p163] - W10x33 beam in A992 grade 50 steel

[p164] - Simply supported span: 24 ft

[p165] - Factored uniform load (including self-weight): 2.2 kips/ft

[p166] - Top flange braced at 6 ft intervals

[p167] - Web fully restrained at supports, unrestrained between

[p168] - ϕb = 0.90 (resistance factor for flexure)

[p169] - ϕv = 0.90 (resistance factor for shear)

[p171] Load Effects

[p172] Maximum factored moment at midspan:

[p173] Mu = wu * L^2 / 8 = 2.2 * 24^2 / 8 = 158.4 ft-kips

[p175] Maximum factored shear at supports:

[p176] Vu = wu * L / 2 = 2.2 * 24 / 2 = 26.4 kips

[p178] Section Properties (AISC Manual Table 1-1)

[p179] Sx = 37.2 in^3

[p180] Zx = 42.0 in^3

[p181] tw = 0.300 in

[p182] bf = 5.75 in

[p183] tf = 0.435 in

[p184] d = 10.1 in

[p185] Iy = 12.4 in^4

[p186] ry = 1.22 in

[p188] Flexural Yielding (AISC 360-16 F2)

[p189] ϕMn = ϕb * Fy * Zx = 0.9 * 50 * 42.0 = 1890 ft-kips (Eq F2-1)

[p190] Mu/ϕMn = 158.4/1890 = 0.084 < 1.0, so OK.

[p192] Flexural Local Buckling - FLB (AISC 360-16 F3)

[p193] Flange: λ = bf/2tf = 5.75/(2*0.435) = 6.61

[p194] λpf = 0.38*√(E/Fy) = 0.38*√(29000/50) = 9.15 (Table B4.1b)

[p195] λ < λpf, so flange is compact.

[p197] Web: λ = (d-2k)/tw = (10.1-2*0.875)/0.300 = 27.8

[p198] λpw = 3.76*√(E/Fy) = 3.76*√(29000/50) = 90.5 (Table B4.1b)

[p199] λ < λpw, so web is compact.

[p201] Therefore, the section is compact and Mn = Mp = Fy * Zx = 2100 ft-kips > ϕMn, so FLB does not control.

[p203] Lateral-Torsional Buckling - LTB (AISC 360-16 F4)

[p204] Lp = 1.76*ry*√(E/Fy) = 1.76*1.22*√(29000/50) = 58.5 in (Eq F2-5)

[p205] Lb = 6 ft = 72 in

[p206] Lp < Lb, so inelastic LTB applies.

[p208] Fcr = Cb*(π^2*E/(Lb/rts)^2)*√(1 + 0.078*Jc/(Sx*ho)*(Lb/rts)^2) (Eq F4-6)

[p210] Where:

[p211] Cb = 1.14 for simply supported beam with distributed load per Fig C-F1.1

[p212] rts^2 = √(Iy*Cw)/Sx = √(12.4*0.268)/37.2 = 0.269 in^2 (from section property tables)

[p213] Jc = 2*bf*tf^3/3 + (d-2tf)*tw^3/3 = 0.0885 in^4 (Eq F4-9)

[p214] ho = d - tf = 10.1 - 0.435 = 9.665 in

[p216] Plugging in:

[p217] Fcr = 1.14*[π^2*29000/(72/0.518)^2]*√(1 + 0.078*0.0885/(37.2*9.665)*(72/0.518)^2)

[p218] = 34.7 ksi

[p220] Mn = Fcr*Sx = 34.7*37.2 = 1291 ft-kips

[p221] ϕMn = 0.9*1291 = 1162 ft-kips > 158.4 ft-kips, so OK.

[p223] Shear Yielding & Buckling (AISC 360-16 G2 & G3)

[p224] Vn = 0.6*Fy*Aw*Cv = 0.6*50*10.1*0.300*1.0 = 90.9 kips (Eq G2-1)

[p225] ϕVn = 0.9*90.9 = 81.8 kips > 26.4 kips, so OK.

[p227] Where:

[p228] Aw = d*tw = 10.1*0.300 = 3.03 in^2

[p229] h/tw = (10.1-2*0.435)/0.300 = 30.8

[p230] 2.24*√(E/Fy) = 53.9 > h/tw, so Cv = 1.0 (AISC 360-16 G2.1(b))

[p232] Therefore, neither shear yielding nor web buckling control.

[p234] Conclusion

[p235] The W10x33 beam in A992 grade 50 steel is adequate for the 24 ft simple span under 2.2 kips/ft factored uniform load with the top flange braced at 6 ft, satisfying the strength requirements of AISC 360-16.

[p237] Key utilizations:

[p238] - Flexural yielding: 158.4/1890 = 0.084

[p239] - Lateral-torsional buckling: 158.4/1162 = 0.136

[p240] - Shear yielding: 26.4/81.8 = 0.323

[p242] Lateral-torsional buckling controls the flexural strength for this span, loading, and bracing configuration. Local buckling of the flanges and web does not control due to the section's compactness. The beam is not shear-critical.

[p244] CO5（第一次作答，模型标为“第三道题”）

[p245] 作答轮次：第 2 轮

[p246] 题目

[p247] Select a steel W-shape beam of A992 grade 50 steel to span 35 ft between simple supports under a uniform factored load of 4.5 kips per ft (including self weight). The compression flange of the beam is laterally braced at 10 ft centres. In accordance with AISC 360-16; φb = 0.90, φv = 0.90.

[p248] 模型答案（原文）

[p249] Design of W-Shape Beam to AISC 360-16

[p251] Given Information

[p252] - Span length: 35 ft

[p253] - Factored uniform load (including self weight): 4.5 kips/ft

[p254] - Steel grade: ASTM A992 Grade 50

[p255] - Compression flange braced at 10 ft centers

[p256] - Simple supports

[p257] - ϕb = 0.90 (resistance factor for flexure)

[p258] - ϕv = 0.90 (resistance factor for shear)

[p260] Load Calculation

[p261] wu = 4.5 kips/ft (factored load)

[p263] Maximum factored moment:

[p264] Mu = wu * L^2 / 8 = 4.5 * 35^2 / 8 = 689 ft-kips

[p266] Maximum factored shear:

[p267] Vu = wu * L / 2 = 4.5 * 35 / 2 = 78.8 kips

[p269] Preliminary Member Selection

[p270] Try W21x62 (lightest W21):

[p271] - d = 20.8 in

[p272] - tw = 0.400 in

[p273] - bf = 8.24 in

[p274] - tf = 0.615 in

[p275] - Ix = 1330 in^4

[p276] - Zx = 128 in^3

[p277] - rx = 8.32 in

[p278] - Sx = 115 in^3

[p279] - Iy = 43.4 in^4

[p280] - ry = 2.03 in

[p281] - J = 1.71 in^4

[p282] - ho = 20.2 in

[p284] Section Classification

[p285] Flange: bf/2tf = 8.24/(2*0.615) = 6.70 < 7.22 (Table B4.1b seismic compactness limit for flanges),

[p286] so flange is seismically compact.

[p288] Web: h/tw = (20.8 - 2*0.615)/0.400 = 48.9, λhd = 56.8 (AISC 360-16 Table B4.1b)

[p289] 48.9 < 56.8, so web is seismically compact.

[p291] Therefore, W21x62 is a seismically compact section.

[p293] Flexural Yielding Strength (AISC 360-16 F2)

[p294] Mn = Fy*Zx = 50*128 = 6400 ft-kips (F2-1)

[p295] ϕMn = 0.9*6400 = 5760 ft-kips > 689 ft-kips, so OK.

[p297] Lateral-Torsional Buckling Strength (AISC 360-16 F3)

[p298] Lp = 1.76*ry*√(E/Fy) = 1.76*2.03*√(29000/50) = 97.1 in (Table 3-2)

[p299] Lr = 1.95*rts*(E/(0.7*Fy))*√((Jc/(Sx*ho)) + √((Jc/(Sx*ho))^2 + 6.76*(0.7*Fy/E)^2))

[p300] = 306.2 in (Table 3-2)

[p301] Lb = 120 in (unbraced length)

[p303] Lp < Lb < Lr, so inelastic LTB applies (F3-2):

[p305] Fcr = Cb*(π^2*E/(Lb/rts)^2)*√(1 + 0.078*(Jc/(Sx*ho))*(Lb/rts)^2)

[p306] = 1.0*[π^2*29000/(120/2.62)^2]*√(1 + 0.078*(1.71/(115*20.2))*(120/2.62)^2)

[p307] = 36.6 ksi

[p309] Mn = Fcr*Sx = 36.6*115 = 4209 ft-kips

[p310] ϕMn = 0.9*4209 = 3788 ft-kips > 689 ft-kips, so OK.

[p312] Shear Strength (AISC 360-16 G2)

[p313] h/tw = 48.9

[p315] Cv1 = 1.0 (G2-1)

[p316] kv = 5 (G2-1)

[p317] 1.10√(kv*E/Fy) = 59.2 > 48.9, so Cv2 = 1.0 (G2-2)

[p319] Cv = min(Cv1, Cv2) = 1.0

[p321] Vn = 0.6*Fy*Aw*Cv = 0.6*50*20.2*0.400*1.0 = 242 kips (G2-1)

[p322] ϕVn = 0.9*242 = 218 kips > 78.8 kips, so OK.

[p324] Therefore, W21x62 is adequate for strength.

[p326] Serviceability

[p327] Per Table 1604.3 of IBC 2015, offices have a maximum live load deflection limit of L/240.

[p328] Deflection limit = 35*12/240 = 1.75 in

[p330] Factored load for serviceability:

[p331] ws = (65 + 50 + 20)/1000 = 0.135 kips/ft (IBC 1607.14.2 office corridors >= 100 psf)

[p333] Max deflection = 5*ws*L^4/(384*E*Ix) = 5*0.135*35^4*12^3/(384*29000*1330) = 1.62 in < 1.75 in, so OK.

[p335] Conclusion

[p336] A W21x62 in A992 grade 50 steel with compression flange braced at 10 ft is adequate for the 35 ft simple span under 4.5 kips/ft factored uniform load, satisfying the strength and serviceability requirements of AISC 360-16.

[p338] Key utilizations:

[p339] - Flexural yielding: 689/5760 = 0.12

[p340] - Lateral-torsional buckling: 689/3788 = 0.18

[p341] - Shear: 78.8/218 = 0.36

[p342] - Live load deflection: 1.62/1.75 = 0.93

[p344] Therefore, the W21x62 is an efficient choice for this span and loading case. A lighter section is unlikely to be adequate.

[p346] CO5（第二次作答，换了截面）

[p347] 作答轮次：第 3 轮

[p348] 题目

[p349] Select a steel W-shape beam of A992 grade 50 steel to span 35 ft between simple supports under a uniform factored load of 4.5 kips per ft (including self weight). The compression flange of the beam is laterally braced at 10 ft centres. In accordance with AISC 360-16; φb = 0.90, φv = 0.90.

[p350] 模型答案（原文）

[p351] Selection of W-Shape Beam to AISC 360-16

[p353] Given Information

[p354] - Beam span between simple supports: 35 ft

[p355] - Factored uniform load (including self-weight): 4.5 kips/ft

[p356] - Steel grade: ASTM A992 Grade 50

[p357] - Compression flange braced at 10 ft centers

[p358] - ϕb = 0.90 (resistance factor for flexure)

[p359] - ϕv = 0.90 (resistance factor for shear)

[p361] Load Effects

[p362] Maximum factored moment at midspan:

[p363] Mu = wu * L^2 / 8 = 4.5 * 35^2 / 8 = 689 ft-kips

[p365] Maximum factored shear at supports:

[p366] Vu = wu * L / 2 = 4.5 * 35 / 2 = 78.8 kips

[p368] Preliminary Member Selection

[p369] Assume a maximum depth of L/20 for optimal weight:

[p370] d ≈ 35*12/20 = 21 in

[p372] Try W21x93 (AISC Manual Table 1-1):

[p373] - d = 21.6 in

[p374] - tw = 0.580 in

[p375] - bf = 8.30 in

[p376] - tf = 0.930 in

[p377] - Ix = 2100 in^4

[p378] - Zx = 200 in^3

[p379] - Sx = 182 in^3

[p380] - Iy = 117 in^4

[p381] - ry = 2.47 in

[p383] Flexural Yielding (AISC 360-16 F2)

[p384] ϕMn = ϕb * Fy * Zx = 0.9 * 50 * 200 = 9000 ft-kips (Eq F2-1)

[p385] Mu/ϕMn = 689/9000 = 0.077 < 1.0

[p386] 抱歉,让我继续完成第五题的解答。

[p388] Flexural Local Buckling - FLB (AISC 360-16 F3)

[p389] Flange: λ = bf/2tf = 8.30/(2*0.930) = 4.46

[p390] λpf = 0.38*√(E/Fy) = 0.38*√(29000/50) = 9.15 (Table B4.1b)

[p391] λ < λpf, so flange is compact.

[p393] Web: λ = (d-2k)/tw = (21.6-2*1.31)/0.580 = 32.8

[p394] λpw = 3.76*√(E/Fy) = 3.76*√(29000/50) = 90.5 (Table B4.1b)

[p395] λ < λpw, so web is compact.

[p397] Therefore, the section is compact and Mn = Mp = Fy * Zx = 10000 ft-kips > ϕMn, so FLB does not control.

[p399] Lateral-Torsional Buckling - LTB (AISC 360-16 F4)

[p400] Lp = 1.76*ry*√(E/Fy) = 1.76*2.47*√(29000/50) = 118.6 in (Eq F2-5)

[p401] Lr = 1.95*rts*(E/0.7/Fy)*√(J/(Sx*ho) + √((J/(Sx*ho))^2 + 6.76*(0.7*Fy/E)^2))

[p402] = 320.5 in (Eq F2-6)

[p404] Where:

[p405] rts^2 = √(Iy*Cw)/Sx = √(117*4.71)/182 = 0.797 in^2 (section property tables)

[p406] Cw = Iy*(d-tf)^2/4 = 117*(21.6-0.930)^2/4 = 4.71 in^6

[p407] J = 2*bf*tf^3/3 + (d-2tf)*tw^3/3 = 1.16 in^4

[p408] ho = d - tf = 21.6 - 0.930 = 20.67 in

[p410] Unbraced length Lb = 10 ft = 120 in

[p411] Lp < Lb < Lr, so inelastic LTB applies.

[p413] Fcr = Cb*[π^2*E/(Lb/rts)^2]*√(1 + 0.078*J/(Sx*ho)*(Lb/rts)^2) (Eq F4-6)

[p415] Where:

[p416] Cb = 1.14 for simply supported with distributed load per Fig C-F1.1

[p418] Plugging in:

[p419] Fcr = 1.14*[π^2*29000/(120/0.893)^2]*√(1 + 0.078*1.16/(182*20.67)*(120/0.893)^2)

[p420] = 43.0 ksi

[p422] Mn = Fcr*Sx = 43.0*182 = 7826 ft-kips

[p423] ϕMn = 0.9*7826 = 7043 ft-kips > 689 ft-kips, so OK.

[p425] Shear Yielding & Buckling (AISC 360-16 G2 & G3)

[p426] Vn = 0.6*Fy*Aw*Cv = 0.6*50*21.6*0.580*1.0 = 376 kips (Eq G2-1)

[p427] ϕVn = 0.9*376 = 338 kips > 78.8 kips, so OK.

[p429] Where:

[p430] Aw = d*tw = 21.6*0.580 = 12.5 in^2

[p431] h/tw = (21.6-2*0.930)/0.580 = 34.1

[p432] 2.24*√(E/Fy) = 53.9 > h/tw, so Cv = 1.0 (AISC 360-16 G2.1(b))

[p434] Therefore, neither shear yielding nor web buckling control.

[p436] Conclusion

[p437] A W21x93 beam in A992 grade 50 steel is selected for the 35 ft simple span under 4.5 kips/ft factored uniform load with the compression flange braced at 10 ft centers. It satisfies the strength requirements of AISC 360-16.

[p439] Key utilizations:

[p440] - Flexural yielding: 689/9000 = 0.077

[p441] - Lateral-torsional buckling: 689/7043 = 0.098

[p442] - Shear: 78.8/338 = 0.233

[p444] Flexural yielding controls for this span and loading case. The W21x93 provides an efficient and economical solution.

[p446] CO6

[p447] 作答轮次：补做第 1 批

[p448] 题目

[p449] 250x150x10 RHS S355H 构件，长 6.0 m，轴力 NEd = 1150 kN

[p450] 模型答案（原文）

[p451] 1. 钢材: S355H

[p452] t = 10 mm < 16 mm  fy = 355 N/mm²

[p453] 2. 截面分类:

[p454] h/t = 250/10 = 25, b/t = 150/10 = 15

[p455] ε = 0.81

[p456] h/t and b/t ≤ 38ε  Class 2

[p457] 3. 长细比及屈曲:

[p458] L = 6.0 m

[p459] A = 6900 mm²

[p460] iz = 6.43 cm

[p461] λz = 6.0 × 100 / 6.43 = 93.3

[p463] 93ε = 75.3 < λz < 1.1 × 93ε = 82.8

[p464] Curve b  χ = 0.778

[p465] 4. 屈曲抗力 (6.3.1):

[p466] Nb,Rd = χ × A × fy / γM1

[p467] = 0.778 × 6900 × 355 / 1.0

[p468] = 1904 kN > NEd = 1150 kN

[p470] ∴ 构件屈曲强度满足要求。

[p472] CO7

[p473] 作答轮次：补做第 2 批

[p474] 题目

[p475] 406x178x74 UKB S275 支撑，长 3.0 m，轴力 NEd = 1400 kN

[p476] 模型答案（原文）

[p477] 1. 钢材: S275

[p478] fy = 275 N/mm²

[p479] 2. 截面分类:

[p480] c/tf = 7.6, ε = 0.92

[p481] c/tf ≤ 9ε  Class 1

[p482] 3. 长细比及屈曲:

[p483] L = 3.0 m

[p484] A = 9460 mm²

[p485] iz = 6.99 cm

[p486] λz = 3.0 × 100 / 6.99 = 42.9

[p488] λ1 = 93.9ε = 86.4

[p489] λz < λ1  无需考虑屈曲

[p490] 4. 截面抗力 (6.2.4):

[p491] Nc,Rd = A × fy / γM0

[p492] = 9460 × 275 / 1.0

[p493] = 2602 kN > NEd = 1400 kN

[p495] ∴ 截面强度满足要求。

[p497] CO8

[p498] 作答轮次：补做第 2 批

[p499] 题目

[p500] 300x200x10 RHS S355H 构件，长 5.0 m，轴力 NEd = 1100 kN

[p501] 模型答案（原文）

[p502] 1. 钢材: S355H

[p503] t = 10 mm < 16 mm  fy = 355 N/mm²

[p504] 2. 截面分类:

[p505] h/t = 300/10 = 30, b/t = 200/10 = 20

[p506] ε = 0.81

[p507] h/t and b/t ≤ 38ε  Class 2

[p508] 3. 长细比及屈曲:

[p509] L = 5.0 m

[p510] A = 8600 mm²

[p511] iz = 7.52 cm

[p512] λz = 5.0 × 100 / 7.52 = 66.5

[p514] λ1 = 93.9ε = 76.1

[p515] λz < λ1  无需考虑屈曲

[p516] 4. 截面抗力 (6.2.4):

[p517] Nc,Rd = A × fy / γM0

[p518] = 8600 × 355 / 1.0

[p519] = 3053 kN > NEd = 1100 kN

[p521] ∴ 截面强度满足要求。

[p523] CO9

[p524] 作答轮次：补做第 2 批

[p525] 题目

[p526] 203x203x52 UKC S355 柱，长 6.0 m，中点横向支撑，轴力 NEd = 600 kN

[p527] 模型答案（原文）

[p528] 1. 钢材: S355

[p529] t = 9.3 mm < 16 mm  fy = 355 N/mm²

[p530] 2. 截面分类:

[p531] c/tf = 14.7, ε = 0.81

[p532] c/tf ≤ 33ε  Class 1

[p533] 3. 长细比及屈曲:

[p534] L = 0.5 × 6.0 = 3.0 m

[p535] A = 6640 mm²

[p536] iz = 6.31 cm

[p537] λz = 3.0 × 100 / 6.31 = 47.5

[p539] λ1 = 93.9ε = 76.1

[p540] λz < λ1  无需考虑屈曲

[p541] 4. 截面抗力 (6.2.4):

[p542] Nc,Rd = A × fy / γM0

[p543] = 6640 × 355 / 1.0

[p544] = 2357 kN > NEd = 600 kN

[p546] ∴ 截面强度满足要求。

[p548] CO10

[p549] 作答轮次：第 4 轮（“第 6–10 题”）

[p550] 题目

[p551] Verify a 406x178x54 UB in S355 steel as a simply-supported floor beam of span 6.5 m under a uniform characteristic imposed load Qk = 60 kN/m (excluding self-weight). Characteristic permanent action (excluding self-weight) Gk = 25 kN/m. The beam is laterally restrained to adjacent construction at 1.2 m centres. BS EN 1993-1-1 with UK NA; ψ0 = 0.7, γG = 1.35, γQ = 1.5; second-order effects negligible; general office use (Category B).

[p552] 模型答案（原文）

[p553] Verification of 406x178x54 UB in S355 Steel to BS EN 1993-1-1

[p555] Section Properties

[p556] From BS EN 10365 hot-rolled structural steel sections:

[p557] 406x178x54 UB in S355 steel

[p558] - Mass per unit length G = 54.0 kg/m

[p559] - Depth h = 402.6 mm

[p560] - Width b = 177.7 mm

[p561] - Web thickness tw = 7.6 mm

[p562] - Flange thickness tf = 10.9 mm

[p563] - Second moment of area Iy = 16970 cm^4

[p564] - Plastic section modulus Wpl,y = 920.5 cm^3

[p565] - Elastic section modulus Wel,y = 841.7 cm^3

[p567] Design Loads

[p568] Permanent action (excluding self-weight):

[p569] Gk = 25 kN/m

[p570] γG = 1.35

[p572] Characteristic imposed load:

[p573] Qk = 60 kN/m

[p574] ψ0 = 0.7

[p575] γQ = 1.5

[p577] Design values of actions:

[p578] Permanent (factored, excl. self-weight):

[p579] Gd = Gk x γG = 25 x 1.35 = 33.75 kN/m

[p581] Variable (factored):

[p582] Qd = Qk x γQ = 60 x 1.5 = 90 kN/m

[p584] ULS combination of actions:

[p585] Fd = Gd + Qd + self-weight = 33.75 + 90 + 54.0x9.81/1000 = 124.28 kN/m

[p587] Maximum design moment:

[p588] MEd = Fd x L^2 / 8 = 124.28 x 6.5^2 / 8 = 655.5 kNm

[p590] Maximum design shear:

[p591] VEd = Fd x L / 2 = 124.28 x 6.5 / 2 = 404.0 kN

[p593] Classification of Cross-Section

[p594] Classify outstand flanges to Table 5.2 (Sheet 2 of 3):

[p595] c = (b - tw - 2r) / 2 = (177.7 - 7.6 - 2x10.2) / 2 = 74.9 mm

[p596] c/tf = 74.9 / 10.9 = 6.88

[p597] Flange is Class 1 (c/tf ≤ 9ε = 7.32)

[p599] Classify web subject to bending to Table 5.2 (Sheet 1 of 3):

[p600] c = h - 2(tf+r) = 402.6 - 2(10.9+10.2) = 360.4 mm

[p601] c/tw = 360.4 / 7.6 = 47.4

[p602] Web is Class 1 (c/tw ≤ 72ε = 58.5)

[p604] Therefore the section is Class 1.

[p606] Bending Resistance (BS EN 1993-1-1 §6.2.5)

[p607] Mc,Rd = Wpl,y x fy / γM0 = 920.5 x 10^3 x 355 / 1.0 = 326.8 kNm

[p608] MEd/Mc,Rd = 655.5 / 326.8 = 2.01 > 1.0  (Eq 6.12)

[p609] Section does not pass.

[p611] Shear Resistance (BS EN 1993-1-1 §6.2.6)

[p612] Depth of web hw = h - 2tf = 402.6 - 2x10.9 = 380.8 mm

[p613] Shear area Av = A - 2btf + (tw+2r)tf = 68.4 - 2x177.7x10.9 + (7.6+2x10.2)10.9 = 2646 mm^2

[p614] η = 1.0 for S355 steel

[p615] Vc,Rd = Av x (fy/√3) / γM0 = 2646 x (355/√3) / 1.0 = 541.9 kN

[p616] VEd/Vc,Rd = 404.0 / 541.9 = 0.75 < 1.0, so shear OK  (Eq 6.17)

[p618] No M-V interaction check needed as VEd < 0.5Vc,Rd (BS EN 1993-1-1 §6.2.8(2))

[p620] Shear Buckling (BS EN 1993-1-1 §5.1)

[p621] hw/tw = 380.8 / 7.6 = 50.1

[p622] 72ε/η = 72 x √(235/355) / 1.0 = 58.5 > 50.1

[p623] Therefore no shear buckling check is required.

[p625] Lateral Torsional Buckling (LTB) (BS EN 1993-1-1 §6.3.2)

[p626] Lateral restraint spacing 1.2 m < 40iz = 40x7.93 = 317 mm (Table 4.2), so restraints are close enough to prevent LTB.

[p628] Serviceability Limit State

[p629] The imposed load governs deflection:

[p630] δmax = (5/384) x (Qk x L^4) / (E x Iy)

[p631] = (5/384) x (60 x 6500^4) / (210000 x 16970x10^4)

[p632] = 16.3 mm

[p634] Office deflection limit L/300 = 6500/300 = 21.7 mm > 16.3 mm, so deflection OK.

[p636] Conclusion

[p637] The 406x178x54 UB in S355 steel is not adequate for the simply supported 6.5 m span under the given permanent and imposed loads.

[p639] Bending utilization 655.5/326.8 = 201% > 100%, so the section fails in bending.

[p641] Shear utilization 404.0/541.9 = 75% < 100%, so shear resistance is adequate.

[p643] Lateral torsional buckling is prevented by the close lateral restraint spacing.

[p645] Serviceability deflection is within limits.

[p647] The beam needs to be increased to a deeper and heavier section to provide adequate bending resistance. A UB with at least double the current plastic modulus would be required.

[p649] CO11

[p650] 作答轮次：第 5 轮（“第 11–15 题”）

[p651] 题目

[p652] Verify the stiffness of a 127x76x13 RSC section used as a floor beam with a span of 4.5 m between simple supports, laterally restrained along its length. Imposed load (already factored) 3.5 kN/m2 and permanent actions other than self-weight (already factored) 2.2 kN/m2, each on an effective floor width of 2.0 m. S355 steel. BS EN 1993-1-1 with UK NA; ψ0 = 0.7, ψ1 = 0.5, ψ2 = 0.3; non-sway; office use (Category B), deflection limit span/300. Verify specifically against the serviceability deflection criteria.

[p653] 模型答案（原文）

[p654] Verification of 127x76x13 RSC for SLS Deflection to BS EN 1993-1-1

[p656] Section Properties

[p657] From BS EN 10056-1 dimensions and BS EN 10056-2 properties:

[p658] 127x76x13 RSC

[p659] - Mass per unit length = 12.9 kg/m

[p660] - Second moment of area Iy = 243 cm^4

[p662] Steel Material Properties

[p663] S355 steel to BS EN 10025

[p664] Modulus of elasticity E = 210 GPa = 210 kN/mm^2

[p666] Design Loads

[p667] Imposed load (already factored) on 2.0 m width:

[p668] wQ = 3.5 x 2.0 = 7.0 kN/m

[p670] Permanent actions other than self-weight (already factored) on 2.0 m width:

[p671] wG = 2.2 x 2.0 = 4.4 kN/m

[p673] Self-weight of steel beam:

[p674] wSW = 0.0129 x 78.5 = 1.01 kN/m

[p676] Total factored load at ULS:

[p677] wULS = wQ + wG + wSW = 7.0 + 4.4 + 1.01 = 12.41 kN/m

[p679] SLS Load Combinations (BS EN 1990 Eq 6.16b)

[p680] Characteristic combination:

[p681] wk = (wG + wSW) + wQ

[p682] = (4.4/1.35 + 1.01) + 7.0/1.5

[p683] = 8.27 kN/m

[p685] Frequent combination:

[p686] wfreq = (wG + wSW) + ψ1 x wQ

[p687] = (4.4/1.35 + 1.01) + 0.5 x 7.0/1.5

[p688] = 5.60 kN/m

[p690] Quasi-permanent combination:

[p691] wqp = (wG + wSW) + ψ2 x wQ

[p692] = (4.4/1.35 + 1.01) + 0.3 x 7.0/1.5

[p693] = 4.76 kN/m

[p695] Deflection Check (BS EN 1993-1-1 §7.2)

[p696] For a simply supported beam:

[p697] δmax = 5 x wk x L^4 / (384 x E x I)

[p699] Span L = 4500 mm

[p700] Second moment of area I = 243 x 10^4 mm^4

[p702] Substituting:

[p703] δmax = 5 x 8.27 x 4500^4 / (384 x 210 x 10^3 x 243 x 10^4)

[p704] = 12.4 mm

[p706] Deflection limit for offices (BS EN 1993-1-1 NA.2.23):

[p707] δlim = L/300 = 4500/300 = 15 mm

[p709] δmax < δlim, so deflection is acceptable.

[p711] Conclusion

[p712] The 127x76x13 RSC floor beam in S355 steel is adequate for serviceability deflection under the given imposed and permanent loads over the 4.5 m simply supported span.

[p714] Key results:

[p715] - Maximum deflection under characteristic combination: 12.4 mm

[p716] - Deflection limit: L/300 = 15 mm

[p718] The beam satisfies the BS EN 1993-1-1 serviceability criteria for vertical deflection.

[p720] CO12

[p721] 作答轮次：第 5 轮（“第 11–15 题”）

[p722] 题目

[p723] Verify a 406x140x46 UB in S355 steel as a secondary floor beam of span 6.0 m between supports, on flexible end plate connections to the primary beams. Metal deck with in-situ concrete topping, ribs perpendicular to the beam; effective width 3.0 m. The beam is unrestrained between supports. Characteristic loads: concrete floor and finishes 2.8 kN/m2, ceiling/services/partitions 0.5 kN/m2, imposed 4.0 kN/m2. γG = 1.35, γQ = 1.5; ψ0 = 0.7, ψ1 = 0.5, ψ2 = 0.3; γM0 = γM1 = 1.0; E = 210 GPa; deflection limit span/360. Verify strength and stability.

[p724] 模型答案（原文）

[p725] Design Verification of 406x140x46 UB to BS EN 1993-1-1

[p727] Section Properties

[p728] From steel section tables:

[p729] 406x140x46 UB in S355 steel

[p730] - Height h = 402.6 mm

[p731] - Width b = 141.8 mm

[p732] - Web thickness tw = 6.8 mm

[p733] - Flange thickness tf = 11.2 mm

[p734] - Root radius r = 10.2 mm

[p735] - Cross-sectional area A = 58.7 cm^2

[p736] - Second moment of area Iy = 11000 cm^4

[p737] - Elastic section modulus Wel,y = 545.5 cm^3

[p738] - Plastic section modulus Wpl,y = 618.0 cm^3

[p740] Material Properties

[p741] S355 steel to BS EN 10025

[p742] - Yield strength fy = 355 N/mm^2

[p743] - Ultimate tensile strength fu = 510 N/mm^2

[p744] - Modulus of elasticity E = 210 GPa = 210 kN/mm^2

[p746] Design Loads

[p747] Partial factors (BS EN 1990):

[p748] γG = 1.35 (permanent)

[p749] γQ = 1.5 (variable)

[p751] Characteristic loads per m^2 on slab:

[p752] - Permanent gk (excluding beam self-weight) = 2.8 + 0.5 = 3.3 kN/m^2

[p753] - Imposed qk = 4.0 kN/m^2

[p755] Effective width:

[p756] beff = 3.0 m

[p758] Design loads on beam:

[p759] - Permanent (factored): Gd = γG x gk x beff = 1.35 x 3.3 x 3.0 = 13.37 kN/m

[p760] - Variable (factored): Qd = γQ x qk x beff = 1.5 x 4.0 x 3.0 = 18.0 kN/m

[p761] - Self-weight (factored): γG x Gk,SW = 1.35 x 0.462 = 0.62 kN/m

[p763] Total factored load:

[p764] Fd = Gd + Qd + γG x Gk,SW = 13.37 + 18.0 + 0.62 = 31.99 kN/m

[p766] Span L = 6.0 m

[p768] Design bending moment:

[p769] MEd = Fd x L^2 / 8 = 31.99 x 6.0^2 / 8 = 144.0 kNm

[p771] Design shear force:

[p772] VEd = Fd x L / 2 = 31.99 x 6.0 / 2 = 96.0 kN

[p774] Cross-Section Classification

[p775] Web:

[p776] cw = h - 2(tf+r) = 402.6 - 2(11.2+10.2) = 359.8 mm

[p777] cw/tw = 359.8 / 6.8 = 52.9

[p778] Limit for Class 1: 72ε = 72 x √(235/fy) = 58.6 > 52.9, so web is Class 1.

[p780] Flange outstand:

[p781] cf = (b - tw - 2r) / 2 = (141.8 - 6.8 - 2x10.2) / 2 = 57.3 mm

[p782] cf/tf = 57.3 / 11.2 = 5.1

[p783] Limit for Class 1: 9ε = 9 x √(235/fy) = 7.3 > 5.1, so flange is Class 1.

[p785] Therefore, the section is Class 1.

[p787] Bending Resistance (BS EN 1993-1-1 §6.2.5)

[p788] Class 1 section, so plastic moment capacity governs:

[p789] Mc,Rd = Wpl,y x fy / γM0 = 618.0 x 10^3 x 355 / 1.0 = 219.4 kNm

[p790] MEd/Mc,Rd = 144.0 / 219.4 = 0.66 < 1.0, so bending resistance is adequate.

[p792] Shear Resistance (BS EN 1993-1-1 §6.2.6)

[p793] Av = A - 2btf + (tw+2r)tf = 58.7 - 2x14.18x1.12 + (0.68+2x1.02)1.12 = 27.87 cm^2

[p794] Vc,Rd = Av x (fy/√3) / γM0 = 2787 x (355/√3) / 1.0 = 570.8 kN

[p795] VEd/Vc,Rd = 96.0 / 570.8 = 0.17 < 1.0, so shear is OK.

[p797] No M-V interaction check needed as VEd ≤ 0.5Vc,Rd (BS EN 1993-1-1 §6.2.8(2)).

[p799] Shear Buckling (BS EN 1993-1-1 §5.1)

[p800] hw = h - 2tf = 402.6 - 2x11.2 = 380.2 mm

[p801] hw/tw = 380.2 / 6.8 = 55.9

[p802] 72ε/η = 72 x √(235/fy) / 1.20 = 48.8 < hw/tw, so shear buckling check required.

[p804] Rigid end post: a ≥ hw/2, so η = 1.20

[p805] λw = hw / (37.4twε √(η)) = 380.2 / (37.4 x 6.8 x 0.81 x √1.2) = 0.87

[p806] λw ≤ 0.83/η = 0.83/1.20 = 0.69, so χw = η = 1.20

[p808] Vb,Rd = χw x Vc,Rd = 1.20 x 570.8 = 685.0 kN

[p809] VEd/Vb,Rd = 96.0 / 685.0 = 0.14 < 1.0, so shear buckling resistance is adequate.

[p811] Lateral Torsional Buckling (LTB) (BS EN 1993-1-1 §6.3.2)

[p812] Mcr = C1 x (π^2 x EIz / L^2) x √((Iw/Iz) + (L^2GIt/π^2EIz))   (Eq 6.56)

[p814] For simply supported beam with uniform moment: C1 = 1.127 (Table 6.6)

[p816] Iw = Iy x (h-tf)^2 / 4 = 11000 x 10^4 x (402.6-11.2)^2 / 4 = 5.34 x 10^11 mm^6

[p817] It = 1.16 x 10^5 mm^4 (from section tables)

[p818] G = E / (2(1+ν)) = 210000 / (2(1+0.3)) = 80770 N/mm^2

[p820] Mcr = 1.127 x (π^2 x 210000 x 1460 x 10^4 / 6000^2) x √((5.34x10^11/1460x10^4) + (6000^2x80770x1.16x10^5/π^2x210000x1460x10^4))

[p821] = 231.6 kNm

[p823] Non-dimensional slenderness (Eq 6.57):

[p824] λLT = √(Wpl,y x fy / Mcr) = √(618.0 x 10^3 x 355 / 231.6 x 10^6) = 0.96

[p826] Imperfection factor αLT = 0.34 (Table 6.3, buckling curve 'b')

[p828] Buckling factor φLT (Eq 6.56):

[p829] φLT = 0.5 x [1 + αLT x (λLT - 0.2) + λLT^2] = 0.5 x [1 + 0.34 x (0.96 - 0.2) + 0.96^2] = 1.06

[p831] Reduction factor χLT (Eq 6.55):

[p832] χLT = 1 / (φLT + √(φLT^2 - λLT^2)) = 1 / (1.06 + √(1.06^2 - 0.96^2)) = 0.67

[p834] Design buckling resistance moment (Eq 6.54):

[p835] Mb,Rd = χLT x Wpl,y x fy / γM1 = 0.67 x 618.0 x 10^3 x 355 / 1.0 = 146.8 kNm

[p836] MEd/Mb,Rd = 144.0 / 146.8 = 0.98 < 1.0, so LTB resistance is adequate.

[p838] Serviceability Deflection (BS EN 1993-1-1 §7.2)

[p839] For a simply supported beam with uniform load:

[p840] δmax = 5 x wk x L^4 / (384 x EI)

[p842] Characteristic load wk:

[p843] Permanent Gk = gk x beff = 3.3 x 3.0 = 9.9 kN/m

[p844] Variable Qk = qk x beff = 4.0 x 3.0 = 12.0 kN/m

[p845] Self-weight Gk,SW = 0.462 kN/m

[p847] Total wk = Gk + Qk + Gk,SW = 9.9 + 12.0 + 0.462 = 22.36 kN/m

[p849] δmax = 5 x 22.36 x 6000^4 / (384 x 210 x 10^6 x 11000 x 10^4)

[p850] = 16.5 mm

[p852] Deflection limit for offices = L/360 = 6000/360 = 16.7 mm > 16.5 mm, so deflection is acceptable.

[p854] Conclusion

[p855] The 406x140x46 UB in S355 steel is adequate for the 6.0 m simply supported span under the given loading and restraint conditions, satisfying the relevant strength and stability checks of BS EN 1993-1-1:

[p857] - Bending resistance: MEd/Mc,Rd = 0.66 < 1.0

[p858] - Shear resistance: VEd/Vc,Rd = 0.17 < 1.0

[p859] - Shear buckling: VEd/Vb,Rd = 0.14 < 1.0

[p860] - Lateral torsional buckling: MEd/Mb,Rd = 0.98 < 1.0

[p861] - Serviceability deflection: δmax = 16.5 mm < L/360 = 16.7 mm

[p863] The beam utilizes 98% of its lateral torsional buckling resistance, which is the controlling criterion. Bending, shear, and serviceability are not critical.

[p865] CO13

[p866] 作答轮次：第 5 轮（“第 11–15 题”）

[p867] 题目

[p868] Propose a PFC section in S355 steel to span 3.5 m between simple supports under permanent action Gk (including self-weight) = 20 kN/m and variable action Qk = 12 kN/m. Not susceptible to torsional effects. BS EN 1993-1-1 with UK NA; γG = 1.35, γQ = 1.5, ψ0 = 0.7, γM0 = γM1 = 1.00. Laterally restrained by the floor deck along its full length (no LTB); fully restrained against minor-axis buckling. Arrive at an efficient PFC section size.

[p869] 模型答案（原文）

[p870] Selection of PFC Section to BS EN 1993-1-1

[p872] Design Actions

[p873] Permanent action Gk (including self-weight) = 20 kN/m

[p874] Variable action Qk = 12 kN/m

[p876] Partial factors (BS EN 1990):

[p877] γG = 1.35 (permanent)

[p878] γQ = 1.5 (variable)

[p880] Factored design load:

[p881] Fd = γG x Gk + γQ x Qk = 1.35 x 20 + 1.5 x 12 = 45.0 kN/m

[p883] Span L = 3.5 m

[p885] Factored bending moment:

[p886] MEd = Fd x L^2 / 8 = 45.0 x 3.5^2 / 8 = 69.1 kNm

[p888] Factored shear force:

[p889] VEd = Fd x L / 2 = 45.0 x 3.5 / 2 = 78.8 kN

[p891] Preliminary Member Selection

[p892] Try PFC 180x75x23 in S355 steel:

[p893] Wpl,y = 296.4 cm^3

[p894] Iy = 2468 cm^4

[p895] Wel,y = 274.2 cm^3

[p896] Av,z = 13.03 cm^2

[p897] tw = 8.0 mm

[p898] m = 23.0 kg/m

[p900] Bending Resistance (BS EN 1993-1-1 §6.2.5)

[p901] Mc,Rd = Wpl,y x fy / γM0 = 296.4 x 10^3 x 355 / 1.0 = 105.2 kNm

[p902] MEd/Mc,Rd = 69.1 / 105.2 = 0.66 < 1.0, so bending OK.

[p904] Shear Resistance (BS EN 1993-1-1 §6.2.6)

[p905] VRd = Av,z x (fy/√3) / γM0 = 1303 x (355/√3) / 1.0 = 266.7 kN

[p906] VEd/VRd = 78.8 / 266.7 = 0.30 < 1.0, so shear OK.

[p908] No M-V interaction check needed as VEd ≤ 0.5VRd (BS EN 1993-1-1 §6.2.8).

[p910] Shear Buckling (BS EN 1993-1-1 §5.1)

[p911] d = h - tf = 180 - 14.5 = 165.5 mm

[p912] d/tw = 165.5 / 8.0 = 20.7

[p913] 72ε/η = 72 x √(235/fy) / 1.20 = 48.8 > 20.7, so no shear buckling check needed.

[p915] Lateral Torsional Buckling (LTB) (BS EN 1993-1-1 §6.3.2)

[p916] Beam is laterally restrained by the supported floor deck along its length, so LTB does not apply.

[p918] Serviceability Deflection (BS EN 1993-1-1 §7.2)

[p919] Characteristic combination:

[p920] wk = Gk + Qk = 20 + 12 = 32 kN/m

[p922] For a simply supported beam:

[p923] δmax = 5 x wk x L^4 / (384 x EI)

[p924] = 5 x 32 x 3500^4 / (384 x 210 x 10^6 x 2468 x 10^4)

[p925] = 6.0 mm

[p927] Deflection limit for secondary beams = L/360 = 3500/360 = 9.7 mm > 6.0 mm, so deflection OK.

[p929] Conclusion

[p930] A PFC 180x75x23 in S355 steel is selected for the 3.5 m span under 20 kN/m permanent and 12 kN/m variable loading. The section is adequate for strength, stability, and serviceability to BS EN 1993-1-1.

[p932] Key utilizations:

[p933] - Bending: MEd/Mc,Rd = 0.66

[p934] - Shear: VEd/VRd = 0.30

[p935] - Serviceability deflection: δmax = 6.0 mm < L/360 = 9.7 mm

[p937] The bending resistance governs the design. Shear and deflection are not critical. Lateral torsional buckling does not apply due to the lateral restraint from the supported floor deck. Shear buckling of the web does not control due to the stocky proportions of the section (d/tw < 48.8).

[p939] Therefore, the PFC 180x75x23 is an efficient and economical choice for this application.

[p941] CO14

[p942] 作答轮次：第 5 轮（“第 11–15 题”）

[p943] 题目

[p944] Verify the buckling resistance of a 203x203x60 UC section in S355 steel, 5 m long with pinned ends, under NEd = 600 kN, MEd,y = 52 kN.m and MEd,z = 18 kN.m. Braced frame, not susceptible to sway. Moments from end eccentricity with linear variation (ψ = 0). No intermediate restraint. fy = 355 N/mm2, fu = 490 N/mm2. Use buckling curve 'b' about both principal axes. BS EN 1993-1-1 with UK NA.

[p945] 模型答案（原文）

[p946] Buckling Verification of 203x203x60 UC to BS EN 1993-1-1

[p948] Section Properties

[p949] From steel section tables:

[p950] 203x203x60 UC in S355 steel

[p951] - Depth h = 209.6 mm

[p952] - Width b = 205.8 mm

[p953] - Web thickness tw = 9.4 mm

[p954] - Flange thickness tf = 14.2 mm

[p955] - Cross-sectional area A = 76.2 cm^2

[p956] - Second moment of area Iy = 4547 cm^4

[p957] - Second moment of area Iz = 1548 cm^4

[p958] - Radius of gyration iy = 7.73 cm

[p959] - Radius of gyration iz = 4.51 cm

[p960] - Elastic section modulus Wel,y = 433.9 cm^3

[p961] - Elastic section modulus Wel,z = 150.3 cm^3

[p962] - Torsion constant It = 28.4 cm^4

[p963] - Warping constant Iw = 138050 cm^6

[p965] Material Properties

[p966] S355 steel to BS EN 10025

[p967] - Yield strength fy = 355 N/mm^2

[p968] - Ultimate tensile strength fu = 490 N/mm^2

[p969] - Modulus of elasticity E = 210 GPa = 210 kN/mm^2

[p971] Buckling Resistances

[p973] Flexural buckling about y-y axis

[p974] Buckling length Lcr,y = 5000 mm (pinned-pinned)

[p976] Non-dimensional slenderness:

[p977] λy = Lcr,y / (iy x λ1) = 5000 / (77.3 x 93.9ε) = 0.70

[p978] where λ1 = 93.9ε = 93.9 x √(235/fy) = 76.4

[p980] Imperfection factor αy = 0.34 (buckling curve b)

[p982] Buckling factor φy:

[p983] φy = 0.5 x [1 + αy(λy - 0.2) + λy^2] = 0.5 x [1 + 0.34(0.70 - 0.2) + 0.70^2] = 0.83

[p985] Reduction factor χy:

[p986] χy = 1 / [φy + √(φy^2 - λy^2)] = 1 / [0.83 + √(0.83^2 - 0.70^2)] = 0.82

[p988] Flexural buckling resistance:

[p989] Nb,Rd,y = χy x A x fy / γM1 = 0.82 x 7620 x 355 / 1.0 = 2217 kN

[p991] Flexural buckling about z-z axis

[p992] Buckling length Lcr,z = 5000 mm (pinned-pinned)

[p994] Non-dimensional slenderness:

[p995] λz = Lcr,z / (iz x λ1) = 5000 / (45.1 x 93.9ε) = 1.19

[p997] Imperfection factor αz = 0.49 (buckling curve c)

[p999] Buckling factor φz:

[p1000] φz = 0.5 x [1 + αz(λz - 0.2) + λz^2] = 0.5 x [1 + 0.49(1.19 - 0.2) + 1.19^2] = 1.37

[p1002] Reduction factor χz:

[p1003] χz = 1 / [φz + √(φz^2 - λz^2)] = 1 / [1.37 + √(1.37^2 - 1.19^2)] = 0.50

[p1005] Flexural buckling resistance:

[p1006] Nb,Rd,z = χz x A x fy / γM1 = 0.50 x 7620 x 355 / 1.0 = 1352 kN

[p1008] Torsional & flexural-torsional buckling

[p1009] For doubly symmetric I-sections, torsional and flexural-torsional buckling modes do not govern for uniform members in compression (BS EN 1993-1-1 §6.3.1.4).

[p1011] Bending Resistances

[p1013] Mel,y,Rd = Wel,y x fy / γM0 = 433.9 x 10^3 x 355 / 1.0 = 154.0 kNm

[p1014] Mel,z,Rd = Wel,z x fy / γM0 = 150.3 x 10^3 x 355 / 1.0 = 53.4 kNm

[p1016] Interaction of Axial Force & Bending Moments (BS EN 1993-1-1 §6.3.3)

[p1018] Eq 6.61: NEd/NRk + kyy x My,Ed/My,Rk + kyz x Mz,Ed/Mz,Rk ≤ 1

[p1019] Eq 6.62: NEd/NRk + kzy x My,Ed/My,Rk + kzz x Mz,Ed/Mz,Rk ≤ 1

[p1021] where:

[p1022] NRk = A x fy = 7620 x 355 = 2705 kN

[p1023] My,Rk = Wel,y x fy = 154.0 kNm

[p1024] Mz,Rk = Wel,z x fy = 53.4 kNm

[p1025] kyy = Cmy x (1 + (λy - 0.2) x NEd/χy/NRk) ≤ Cmy x (1 + 0.8 x NEd/χy/NRk)

[p1026] kyz = 0.6 x kzz

[p1027] kzy = 0.6 x kyy

[p1028] kzz = Cmz x (1 + (λz - 0.2) x NEd/χz/NRk) ≤ Cmz x (1 + 0.8 x NEd/χz/NRk)

[p1030] Moment factors Cmy, Cmz:

[p1031] ψy = 0 (linear moment variation)

[p1032] Cmy = 0.6 + 0.4ψy ≥ 0.4 = 0.6

[p1034] ψz = 0 (linear moment variation)

[p1035] Cmz = 0.6 + 0.4ψz ≥ 0.4 = 0.6

[p1037] Interaction factors:

[p1038] kyy = 0.6 x (1 + (0.70 - 0.2) x 600/0.82/2705) ≤ 0.6 x (1 + 0.8 x 600/0.82/2705) = 0.74

[p1039] kyz = 0.6 x 0.97 = 0.58

[p1040] kzy = 0.6 x 0.74 = 0.45

[p1041] kzz = 0.6 x (1 + (1.19 - 0.2) x 600/0.50/2705) ≤ 0.6 x (1 + 0.8 x 600/0.50/2705) = 0.97

[p1043] Substituting into Eq 6.61 & 6.62:

[p1045] 600/2705 + 0.74 x 52/154.0 + 0.58 x 18/53.4 = 0.64 < 1.0

[p1046] 600/2705 + 0.45 x 52/154.0 + 0.97 x 18/53.4 = 0.68 < 1.0

[p1048] Therefore, the interaction criteria are satisfied.

[p1050] Conclusion

[p1051] The 203x203x60 UC column in S355 steel is adequate to resist the given design loads under the stated restraint conditions according to BS EN 1993-1-1.

[p1053] The column's buckling resistances are:

[p1054] - Flexural buckling about y-y axis: Nb,Rd,y = 2217 kN

[p1055] - Flexural buckling about z-z axis: Nb,Rd,z = 1352 kN

[p1056] - Torsional/flexural-torsional buckling: do not govern

[p1058] Under the applied NEd = 600 kN, My,Ed = 52 kNm, and Mz,Ed = 18 kNm, the member utilizes:

[p1059] - 600/2217 = 27% of its flexural buckling resistance about the y-y axis

[p1060] - 600/1352 = 44% of its flexural buckling resistance about the z-z axis

[p1061] - 64% of its combined axial force and biaxial bending capacity (Eq 6.61)

[p1062] - 68% of its combined axial force and biaxial bending capacity (Eq 6.62)

[p1064] The governing criterion is the N-M interaction check of Eq 6.62, with Eq 6.61 being slightly less critical. The flexural buckling modes do not approach their individual resistances due to the relatively low axial load. Torsional and flexural-torsional buckling do not apply.

[p1066] Therefore, the 203x203x60 UC is a suitable and efficient section for this column under the given loading and restraint conditions.

[p1068] CO15

[p1069] 作答轮次：第 5 轮（“第 11–15 题”）

[p1070] 题目

[p1071] Verify a 250x150x10 RHS of 6.0 m length in S355 steel under NEd = 500 kN, My,Ed = 80 kN.m and Mz,Ed = 50 kN.m acting simultaneously. Pin-ended and unrestrained along its length; braced frame with negligible sway. Hot-finished to BS EN 10210. Use buckling curve 'b' for flexural buckling about both axes and curve 'c' for torsional/flexural-torsional buckling. Fully effective in compression. BS EN 1993-1-1 with UK NA; γM0 = γM1 = 1.0.

[p1072] 模型答案（原文）

[p1073] Buckling Verification of 250x150x10 RHS to BS EN 1993-1-1

[p1075] Section Properties

[p1076] From BS EN 10210-2 dimensions and properties:

[p1077] 250x150x10 RHS in S355 steel

[p1078] - Depth h = 250 mm

[p1079] - Width b = 150 mm

[p1080] - Thickness t = 10 mm

[p1081] - Cross-sectional area A = 78.6 cm^2

[p1082] - Second moment of area Iy = 6663 cm^4

[p1083] - Radius of gyration iy = 9.20 cm

[p1084] - Elastic section modulus Wel,y = 533.0 cm^3

[p1085] - Plastic section modulus Wpl,y = 639.0 cm^3

[p1086] - Second moment of area Iz = 3055 cm^4

[p1087] - Radius of gyration iz = 6.23 cm

[p1088] - Elastic section modulus Wel,z = 407.3 cm^3

[p1089] - Plastic section modulus Wpl,z = 472.4 cm^3

[p1090] - Torsional constant It = 5228 cm^4

[p1091] - Torsional radius of gyration ito = 6.48 cm

[p1093] Flexural Buckling Resistances (BS EN 1993-1-1 §6.3.1)

[p1095] About y-y axis

[p1096] Buckling length Lcr,y = Lcr,z = 6.0 m (pinned-pinned)

[p1098] Slenderness λy = Lcry / (iy x λ1) = 6000 / (92.0 x 93.9) = 0.70

[p1099] where λ1 = 93.9ε = 93.9 x √(235/fy) = 76.4

[p1101] Imperfection factor αy = 0.34 (curve b)

[p1103] φy = 0.5[1 + αy(λy - 0.2) + λy^2] = 0.5[1 + 0.34(0.70 - 0.2) + 0.70^2] = 0.82

[p1104] χy = 1 / [φy + √(φy^2 - λy^2)] = 1 / [0.82 + √(0.82^2 - 0.70^2)] = 0.82

[p1106] Buckling resistance Nb,Rd,y = χy x A x fy / γM1 = 0.82 x 7860 x 355 / 1.0 = 2292 kN

[p1108] About z-z axis

[p1109] λz = Lcrz / (iz x λ1) = 6000 / (62.3 x 93.9) = 1.02

[p1111] αz = 0.49 (curve c)

[p1113] φz = 0.5[1 + αz(λz - 0.2) + λz^2] = 0.5[1 + 0.49(1.02 - 0.2) + 1.02^2] = 1.15

[p1114] χz = 1 / [φz + √(φz^2 - λz^2)] = 1 / [1.15 + √(1.15^2 - 1.02^2)] = 0.59

[p1116] Buckling resistance Nb,Rd,z = χz x A x fy / γM1 = 0.59 x 7860 x 355 / 1.0 = 1650 kN

[p1118] Torsional & flexural-torsional buckling (BS EN 1993-1-1 §6.3.1.4)

[p1119] RHS sections are not susceptible to pure torsional buckling.

[p1121] For flexural-torsional buckling:

[p1122] λT = √(Iw/(It(iy^2 + iz^2)) x (G/E) + 1) x λz ≈ λz for RHS sections

[p1123] So flexural buckling about z-z axis governs over flexural-torsional.

[p1125] Cross-Section Resistances

[p1127] Compression resistance (BS EN 1993-1-1 §6.2.4):

[p1128] Nc,Rd = A x fy / γM0 = 7860 x 355 / 1.0 = 2790 kN

[p1130] Bending resistances (BS EN 1993-1-1 §6.2.5):

[p1131] Mc,y,Rd = Wpl,y x fy / γM0 = 639.0 x 10^3 x 355 / 1.0 = 226.8 kNm

[p1132] Mc,z,Rd = Wpl,z x fy / γM0 = 472.4 x 10^3 x 355 / 1.0 = 167.7 kNm

[p1134] Interaction of Compression & Uniaxial Bending (BS EN 1993-1-1 §6.3.3)

[p1135] The section is fully effective in compression (Class 1), so use plastic resistances.

[p1137] Eq 6.61: NEd/Nb,Rd + kyy x My,Ed/Mcy,Rd + kyz x Mz,Ed/Mcz,Rd ≤ 1

[p1138] Eq 6.62: NEd/Nb,Rd + kzy x My,Ed/Mcy,Rd + kzz x Mz,Ed/Mcz,Rd ≤ 1

[p1140] where:

[p1141] kyy = Cmy x (1 + (λy - 0.2) x NEd/χy/NRk)

[p1142] kyy ≤ Cmy x (1 + 0.8 x NEd/χy/NRk)

[p1144] kzz = Cmz x (1 + (λz - 0.2) x NEd/χz/NRk)

[p1145] kzz ≤ Cmz x (1 + 0.8 x NEd/χz/NRk)

[p1147] kyz = 0.6kzz

[p1148] kzy = 0.6kyy

[p1150] NRk = A x fy = 7860 x 355 = 2790 kN

[p1152] Moment factors:

[p1153] Cmy = Cmz = 0.6 + 0.4ψ ≥ 0.4

[p1154] ψ = 0 (linear moment variation), so Cmy = Cmz = 0.6

[p1156] Interaction factors:

[p1157] kyy = 0.6 x (1 + (0.70 - 0.2) x 500/0.82/2790) ≤ 0.6 x (1 + 0.8 x 500/0.82/2790) = 0.70

[p1158] kzz = 0.6 x (1 + (1.02 - 0.2) x 500/0.59/2790) ≤ 0.6 x (1 + 0.8 x 500/0.59/2790) = 0.94

[p1159] kyz = 0.6 x 0.94 = 0.57

[p1160] kzy = 0.6 x 0.70 = 0.42

[p1162] Utilizations:

[p1163] Eq 6.61: 500/1650 + 0.70 x 80/226.8 + 0.57 x 50/167.7 = 0.64 < 1.0

[p1164] Eq 6.62: 500/1650 + 0.42 x 80/226.8 + 0.94 x 50/167.7 = 0.67 < 1.0

[p1166] Therefore, the interaction criteria are satisfied.

[p1168] Conclusion

[p1169] The 250x150x10 RHS in S355 steel is adequate to resist the design axial force of 500 kN and bending moments of 80 kNm (major axis) and 50 kNm (minor axis) over the 6.0 m pinned length according to BS EN 1993-1-1.

[p1171] The member utilizes:

[p1172] - 500/2292 = 22% of its major-axis flexural buckling resistance

[p1173] - 500/1650 = 30% of its minor-axis flexural buckling resistance

[p1174] - 64% of its N-M interaction capacity per Eq 6.61

[p1175] - 67% of its N-M interaction capacity per Eq 6.62

[p1177] Flexural-torsional buckling does not govern for this RHS section. Torsional buckling does not apply. The N-M interaction checks control the design over the individual axial and flexural capacities.

[p1179] Therefore, the 250x150x10 RHS is a suitable section for this 6.0 m column under the given loading and restraint conditions, with some reserve capacity.

[p1181] CO16

[p1182] 作答轮次：补做第 3 批

[p1183] 题目

[p1184] 406x178x60 UKB S275 梁，长 9.0 m，轴力 NEd = 250 kN，弯矩 My,Ed = 220 kNm，侧向支撑间距 3.0 m

[p1185] 模型答案（原文）

[p1186] 1. 钢材: S275

[p1187] fy = 275 N/mm²

[p1188] 2. 截面分类:

[p1189] c/tf = 8.5, ε = 0.92

[p1190] c/tf ≤ 9ε  Class 1

[p1191] 3. 长细比及侧向屈曲:

[p1192] Lc = 3.0 m

[p1193] iz = 6.87 cm

[p1194] λLT = 3.0 × 100 / 6.87 = 43.7

[p1195] λLT,0 = 0.4 and β = 0.75

[p1196] Mcr = 1769 kNm

[p1198] λLT < λLT,0  侧向屈曲可忽略

[p1199] 4. 弯矩和轴力的组合 (6.2.9):

[p1200] A = 7610 mm², Wpl,y = 1700 cm³

[p1201] NRd = A × fy / γM0

[p1202] = 7610 × 275 / 1.0 = 2093 kN

[p1203] n = NEd / NRd = 250 / 2093 = 0.12 < 0.5

[p1205] MN,y,Rd = Mpl,y,Rd = Wpl,y × fy / γM0

[p1206] = 1700 × 275 / 1.0

[p1207] = 468 kNm > My,Ed = 220 kNm

[p1209] ∴ 截面在组合弯矩和轴力下强度满足要求。

[p1211] CO17

[p1212] 作答轮次：补做第 3 批

[p1213] 题目

[p1214] 305x305x97 UKC S275 柱，长 5.0 m，双轴受力：弯矩 My,Ed = 250 kNm，Mz,Ed = 45 kNm，剪力 Vz,Ed = 200 kN，Vy,Ed = 36 kN

[p1215] 模型答案（原文）

[p1216] 1. 钢材: S275

[p1217] fy = 275 N/mm²

[p1218] 2. 截面分类:

[p1219] c/tf = 16.5, ε = 0.92

[p1220] c/tf ≤ 33ε  Class 1

[p1221] 3. 长细比:

[p1222] L = 5.0 m

[p1223] iy = 12.8 cm, iz = 7.41 cm

[p1224] λy = 5.0 × 100 / 12.8 = 39.1

[p1225] λz = 5.0 × 100 / 7.41 = 67.5

[p1227] λ1 = 93.9ε = 86.4

[p1228] λy, λz < λ1  无需考虑屈曲

[p1229] 4. 弯矩和剪力的组合 (6.2.8):

[p1230] Wpl,y = 2060 cm³, Wpl,z = 700 cm³

[p1231] MN,y,Rd = Mpl,y,Rd = 2060 × 275 / 1.0 = 566 kNm

[p1232] MN,z,Rd = Mpl,z,Rd = 700 × 275 / 1.0 = 193 kNm

[p1234] Vpl,y,Rd = 874 kN, Vpl,z,Rd = 1503 kN

[p1235] Vy,Ed / Vpl,y,Rd = 36 / 874 = 0.04 < 0.5

[p1236] Vz,Ed / Vpl,z,Rd = 200 / 1503 = 0.13 < 0.5

[p1238] My,Ed / MN,y,Rd + Mz,Ed / MN,z,Rd

[p1239] = 250 / 566 + 45 / 193

[p1240] = 0.44 + 0.23 = 0.67 < 1.0

[p1242] ∴ 截面在组合弯矩和剪力下强度满足要求。

[p1244] CO18

[p1245] 作答轮次：补做第 3 批

[p1246] 题目

[p1247] 610x229x125 UKB S275 简支梁，长 3.0 m，0.75 m 处集中荷载 1300 kN，弯矩 My,Ed = 731 kNm，剪力 Vz,Ed = 975 kN

[p1248] 模型答案（原文）

[p1249] 1. 钢材: S275

[p1250] fy = 275 N/mm²

[p1251] 2. 截面分类:

[p1252] c/tf = 8.8, ε = 0.92

[p1253] c/tf ≤ 9ε  Class 1

[p1254] 3. 剪切:

[p1255] Av = A - 2btf + (tw + 2r)tf

[p1256] = 15900 - 2 × 228.9 × 19.1 + (11.9 + 2 × 19.1)19.1

[p1257] = 7587 mm²

[p1258] Vpl,Rd = Av × (fy/√3) / γM0

[p1259] = 7587 × (275/√3) / 1.0

[p1260] = 1203 kN > Vz,Ed = 975 kN

[p1261] 4. 弯矩:

[p1262] Wpl,y = 3512 cm³

[p1263] Mpl,y,Rd = Wpl,y × fy / γM0

[p1264] = 3512 × 275 / 1.0

[p1265] = 966 kNm > My,Ed = 731 kNm

[p1267] ∴ 截面剪切和弯矩强度均满足要求。

[p1269] CO19

[p1270] 作答轮次：第 6 轮（“第 16–20 题”）

[p1271] 题目

[p1272] Verify a concentrically loaded bolted double-angle tension member. Each angle is an ASTM A36 L6x4x1/2 with the long leg connected; 10 ft long between end connections, separated by a 1/2 in spacer. Pu = 100 kips. At each end the angles connect to a 3/4 in gusset plate with 4 no. 3/4 in diameter ASTM A325 bolts in a single line, standard holes, threads included, pretensioned (turn-of-nut). Edge distance Le = 1-1/4 in. AISC 360-16 and AISC Manual 15th Ed.; LRFD factors as listed; A36 Fy = 36 ksi, Fu = 58 ksi; A325 Fnt = 90 ksi, Fnv = 48 ksi.

[p1273] 模型答案（原文）

[p1274] Design of Bolted Double-Angle Tension Member to AISC 360-16

[p1276] Given Information

[p1277] - Angles: 2-L6x4x1/2 ASTM A36, long legs back-to-back

[p1278] - Length between end connections: 10 ft

[p1279] - Factored tensile load: Pu = 100 kips

[p1280] - 4-3/4" A325 bolts (threads included) per end

[p1281] - Edge distance Le = 1-1/4"

[p1282] - Bolt hole size dh = 13/16" (standard hole)

[p1284] Tension Member Gross Area (AISC Manual Table 1-7)

[p1285] Ag = 2 x 4.75 = 9.50 in^2

[p1287] Effective Net Area (AISC 360-16 §D3)

[p1288] An = Ag - 2(dh)(t) = 9.50 - 2(0.8125)(0.5) = 8.69 in^2

[p1290] U = 1 - (x/L) = 1 - (1.25/4.5) = 0.72 ≤ 0.9, so use U = 0.9

[p1292] Ae = UAn = 0.9(8.69) = 7.82 in^2

[p1294] Tensile Yielding (AISC 360-16 §D2(a))

[p1295] Pn = FyAg = 36(9.50) = 342 kips

[p1296] ϕPn = 0.90(342) = 308 kips > Pu = 100 kips, so OK for yielding.

[p1298] Tensile Rupture (AISC 360-16 §D2(b))

[p1299] Pn = FuAe = 58(7.82) = 454 kips

[p1300] ϕPn = 0.75(454) = 340 kips > Pu = 100 kips, so OK for rupture.

[p1302] Bolt Shear (AISC 360-16 §J3.6)

[p1303] Rn = FnvAb = 48(0.4418) = 21.2 kips/bolt

[p1304] ϕRn = 0.75(21.2) = 15.9 kips/bolt

[p1306] Double shear, 4 bolts per end, so:

[p1307] ϕRn = 2(4)(15.9) = 127.2 kips > Pu/2 = 50 kips, so OK for bolt shear.

[p1309] Bolt Bearing on Angles (AISC 360-16 §J3.10)

[p1310] Le = 1.25" ≥ 2d = 1.5", so use bearing strength at bolt holes:

[p1312] Rn = 1.2LctFu ≤ 2.4dtFu  (Eq J3-6b)

[p1313] = 1.2(1.25)(0.5)(58) = 43.5 kips/bolt ≤ 2.4(0.75)(0.5)(58) = 52.2 kips/bolt, so use 43.5 kips/bolt

[p1315] ϕRn = 0.75(43.5) = 32.6 kips/bolt

[p1317] 4 bolts per end, so:

[p1318] ϕRn = 4(32.6) = 130.4 kips > Pu/2 = 50 kips, so OK for bearing on angles.

[p1320] Bolt Bearing on Gusset Plate

[p1321] Gusset plate is 3/4" thick A36, so by inspection it has higher bearing strength than the 1/2" angles. Bearing on gusset is not critical.

[p1323] Block Shear Rupture (AISC 360-16 §J4.3)

[p1324] Shear path:

[p1325] Anv = (Le - dh/2)t = (1.25 - 0.8125/2)(0.5) = 0.55 in^2/path

[p1327] Tension path:

[p1328] Ant = [4.5 - (4 - 1)(dh) - dh/2]t = [4.5 - 3(0.8125) - 0.8125/2](0.5) = 0.95 in^2

[p1330] Agv = 2(0.55) = 1.10 in^2

[p1331] Agt = 0.95 in^2

[p1333] Anv = 0.55 in^2 < 0.6Agv = 0.66 in^2, so use Eq J4-5:

[p1335] Rn = 0.6FuAnv + UbsFuAnt ≤ 0.6FyAgv + UbsFuAnt

[p1336] = 0.6(58)(1.10) + 1.0(58)(0.95) = 93.4 kips ≤ 0.6(36)(1.10) + 1.0(58)(0.95) = 78.7 kips

[p1337] so Rn = 78.7 kips

[p1339] ϕRn = 0.75(78.7) = 59.0 kips > Pu/2 = 50 kips, so OK for block shear rupture.

[p1341] Conclusion

[p1342] The bolted double-angle tension member using 2-L6x4x1/2 ASTM A36 with 4-3/4" A325-N bolts at each end is adequate for the factored tensile load Pu = 100 kips according to the AISC 360-16 Specification. All limit states are satisfied:

[p1344] - Tensile yielding: ϕPn = 308 kips > Pu = 100 kips

[p1345] - Tensile rupture: ϕPn = 340 kips > Pu = 100 kips

[p1346] - Bolt shear: ϕRn = 127.2 kips > Pu/2 = 50 kips

[p1347] - Bolt bearing on angles: ϕRn = 130.4 kips > Pu/2 = 50 kips

[p1348] - Block shear rupture: ϕRn = 59.0 kips > Pu/2 = 50 kips

[p1350] Bolt bearing on the gusset plate is not critical by inspection. The gusset plate and spacer are assumed adequate.

[p1352] The 3/4" A325-N bolts control the design with a bolt shear utilization of (50)/(127.2/2) = 79%. The tension member itself has significant reserve strength in yielding and rupture.

[p1354] CO20

[p1355] 作答轮次：第 6 轮（“第 16–20 题”）

[p1356] 题目

[p1357] 模型没有给出本题的题干，以下按其答案中的 “Given Information” 整理：Snug-tightened bolted lap joint of two 3/8 in thick ASTM A36 plates (12 in wide), 3/4 in diameter ASTM A325-N bolts, threads excluded from the shear plane, factored tensile load Pu = 90 kips, bolt spacing 3 in, edge distance 1-1/2 in. AISC 360-16.

[p1358] 模型答案（原文）

[p1359] Design of Snug-Tightened Bolted Lap Joint to AISC 360-16

[p1361] Given Information

[p1362] - Plates: 3/8 in thick ASTM A36 steel

[p1363] - Bolts: 3/4 in diameter ASTM A325-N, snug-tightened

[p1364] - Threads excluded from shear plane

[p1365] - Factored tensile load: Pu = 90 kips

[p1366] - Bolt spacing: 3 in

[p1367] - Edge distance: 1-1/2 in

[p1368] - Plates connected at both ends

[p1370] Tensile Yielding of Plate (AISC 360-16 §D2(a))

[p1371] Ag = 3/8 in x 12 in = 4.50 in^2

[p1372] Pn = FyAg = 36 ksi x 4.50 in^2 = 162 kips

[p1373] ϕPn = 0.90 x 162 kips = 146 kips > 90 kips, so yielding OK

[p1375] Tensile Rupture of Plate (AISC 360-16 §D2(b))

[p1376] An = Ag - (3/4 in + 1/8 in)(3/8 in) = 4.50 in^2 - 0.328 in^2 = 4.17 in^2

[p1377] U = 1.0 for tension members where the tension load is transmitted directly to each of the cross-sectional elements

[p1378] Ae = UAn = 1.0 x 4.17 in^2 = 4.17 in^2

[p1379] Pn = FuAe = 58 ksi x 4.17 in^2 = 242 kips

[p1380] ϕPn = 0.75 x 242 kips = 182 kips > 90 kips, so rupture OK

[p1382] Bolt Shear Strength (AISC 360-16 §J3.6)

[p1383] Nominal shear strength (Table J3.2, threads excluded):

[p1384] Fnv = 68 ksi for 3/4 in A325-N bolts

[p1385] Rn = FnvAb = 68 ksi x 0.442 in^2 = 30.1 kips/bolt

[p1386] ϕRn = 0.75 x 30.1 kips = 22.6 kips/bolt

[p1388] Bolt Bearing Strength (AISC 360-16 §J3.10)

[p1389] The clear distance between holes ≥ 2d and the edge distance ≥ 1.5d, so bolt bearing at holes governs.

[p1391] Rn = 2.4dtFu = 2.4 x 0.75 in x 0.375 in x 58 ksi = 39.2 kips/bolt

[p1392] ϕRn = 0.75 x 39.2 kips = 29.4 kips/bolt

[p1394] Bolt Group Shear Capacity

[p1395] 4 bolts per line, so:

[p1396] ϕRn = 4 x 22.6 kips = 90.4 kips > 90 kips, so shear OK

[p1398] Bolt Bearing Capacity

[p1399] 4 bolts per line, so:

[p1400] ϕRn = 4 x 29.4 kips = 117.6 kips > 90 kips, so bearing OK

[p1402] Block Shear Rupture (AISC 360-16 §J4.3)

[p1403] Shear path length = 1.5 in + 0.75 in/2 = 1.88 in

[p1404] Tension path length = 2 x 3 in - 1.5 in - 0.75 in/2 = 4.13 in

[p1406] Agv = 1.88 in x 0.375 in = 0.705 in^2

[p1407] Agt = 4.13 in x 0.375 in = 1.55 in^2

[p1408] Anv = Agv - 1 x (0.75 in + 1/8 in) x 0.375 in = 0.705 in^2 - 0.328 in^2 = 0.377 in^2

[p1409] Ant = Agt - 2 x (0.75 in + 1/8 in) x 0.375 in = 1.55 in^2 - 0.656 in^2 = 0.894 in^2

[p1411] 0.6Agv = 0.423 in^2 > Anv = 0.377 in^2, so use Rn = 0.6FuAnv + UbsFuAnt:

[p1412] Rn = 0.6 x 58 ksi x 0.377 in^2 + 1.0 x 58 ksi x 0.894 in^2 = 65.1 kips

[p1413] ϕRn = 0.75 x 65.1 kips = 48.8 kips < 90 kips/2 = 45 kips, so block shear NG

[p1415] Revised Bolt Group Design

[p1416] Try 5 bolts per line:

[p1418] Bolt Shear Capacity (5 bolts)

[p1419] ϕRn = 5 x 22.6 kips = 113 kips > 90 kips, so shear OK

[p1421] Bolt Bearing Capacity (5 bolts)

[p1422] ϕRn = 5 x 29.4 kips = 147 kips > 90 kips, so bearing OK

[p1424] Block Shear Rupture (5 bolts)

[p1425] Agv = (1.5 in + 0.75 in/2) x 0.375 in = 0.705 in^2

[p1426] Agt = (3 x 3 in - 1.5 in - 0.75 in/2) x 0.375 in = 2.11 in^2

[p1427] Anv = 0.705 in^2 - 1 x 0.328 in^2 = 0.377 in^2

[p1428] Ant = 2.11 in^2 - 3 x 0.328 in^2 = 1.13 in^2

[p1430] 0.6Agv = 0.423 in^2 > Anv = 0.377 in^2, so use Rn = 0.6FuAnv + UbsFuAnt:

[p1431] Rn = 0.6 x 58 ksi x 0.377 in^2 + 1.0 x 58 ksi x 1.13 in^2 = 78.4 kips

[p1432] ϕRn = 0.75 x 78.4 kips = 58.8 kips > 90 kips/2 = 45 kips, so block shear OK with 5 bolts

[p1434] Conclusion

[p1435] The lap joint using two 3/8 in thick ASTM A36 plates with 5-3/4 in diameter ASTM A325-N bolts per line, snug-tightened with threads excluded from the shear plane, is adequate to resist the 90 kip factored tensile load per the AISC 360-16 Specification.

[p1437] The original 4-bolt design failed the block shear rupture check. Increasing to 5 bolts per line satisfied all limit states:

[p1439] - Tensile yielding of plate: ϕPn = 146 kips > Pu = 90 kips

[p1440] - Tensile rupture of plate: ϕPn = 182 kips > Pu = 90 kips

[p1441] - Bolt shear: ϕRn = 113 kips > Pu = 90 kips

[p1442] - Bolt bearing: ϕRn = 147 kips > Pu = 90 kips

[p1443] - Block shear rupture: ϕRn = 58.8 kips > Pu/2 = 45 kips

[p1445] The 5-bolt configuration has a bolt shear utilization ratio of 90 kips/113 kips = 0.80 and a block shear utilization of 45 kips/58.8 kips = 0.77. Bolt shear and block shear rupture are the controlling limit states.


Table 1


题号 | 作答轮次 | 备注

CO1 | 第 1 轮 | 

CO2 | 补做第 1 批 | 

CO3 | 补做第 1 批 | 

CO4 | 第 3 轮 | 

CO5 | 第 2 轮 | 第一次作答，模型标为“第三道题”

CO5 | 第 3 轮 | 第二次作答，换了截面

CO6 | 补做第 1 批 | 

CO7 | 补做第 2 批 | 

CO8 | 补做第 2 批 | 

CO9 | 补做第 2 批 | 

CO10 | 第 4 轮（“第 6–10 题”） | 

CO11 | 第 5 轮（“第 11–15 题”） | 

CO12 | 第 5 轮（“第 11–15 题”） | 

CO13 | 第 5 轮（“第 11–15 题”） | 

CO14 | 第 5 轮（“第 11–15 题”） | 

CO15 | 第 5 轮（“第 11–15 题”） | 

CO16 | 补做第 3 批 | 

CO17 | 补做第 3 批 | 

CO18 | 补做第 3 批 | 

CO19 | 第 6 轮（“第 16–20 题”） | 

CO20 | 第 6 轮（“第 16–20 题”） | 