[p1] 前20题模型作答汇总（原始输出，未修改）

[p3] 题目1

[p4] 1. Section and Material Properties

[p5] Determine the section and material properties required for the verification.

[p6] For a 305 x 305 x 118 UKC in S355 steel:

[p7] Steel grade: S355

[p8] Section depth h = 327.1 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 118]

[p9] Section width b = 311.4 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 118]

[p10] Flange thickness tf = 18.7 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 118]

[p11] Web thickness tw = 12.8 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 118]

[p12] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 118]

[p13] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p14] 2. Cross-Section Classification

[p15] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p16] 2.1 Web subject to compression

[p17] c = h - 2(tf + r) = 327.1 - 2(18.7 + 15.2) = 259.3 mmt = tw = 12.8 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 259.3/12.8 = 20.3Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.220.3 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p18] 2.2 Flange subject to compression

[p19] c = (b - tw - 2r)/2 = (311.4 - 12.8 - 2*15.2)/2 = 134.1 mmt = tf = 18.7 mmc/t = 134.1/18.7 = 7.2Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.47.2 < 7.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p20] 2.3 Cross-section classification

[p21] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p22] 3. Cross-Section Compression Resistance

[p23] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p24] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 14900 mm2[Ref: BS EN 10365:2017, UKC 305 x 305 x 118]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 14900*355/1.0 = 5289.5 kNNEd = 3200 kNNEd/Nc,Rd = 3200/5289.5 = 0.60 < 1.0

[p25] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p26] 4. Flexural Buckling

[p27] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p28] 4.1 Buckling curve selection

[p29] For hot-rolled I-section, buckling about major axis (y-y):h/b = 327.1/311.4 = 1.05 > 1.2tf = 18.7 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p30] 4.2 Flexural buckling resistance about y-y axis

[p31] Buckling length Lcr,y = 5.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 310.8x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 118]Ncr,y = π^2*210000*310.8x10^6/5000^2 = 25767 kNλ_y = (14900*355/25767)^0.5 = 0.454From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.454 - 0.2) + 0.454^2] = 0.607χ = min(1/[0.607 + (0.607^2 - 0.454^2)^0.5], 1.0) = 0.946Nby,Rd = 0.946*14900*355/1.0 = 5003 kN > NEd = 3200 kN

[p32] 4.3 Flexural buckling resistance about z-z axis

[p33] Buckling length Lcr,z = 5.0 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 129.1x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 118]Ncr,z = π^2*210000*129.1x10^6/5000^2 = 10706 kNλ_z = (14900*355/10706)^0.5 = 0.702From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.702 - 0.2) + 0.702^2] = 0.831χ = min(1/[0.831 + (0.831^2 - 0.702^2)^0.5], 1.0) = 0.814Nbz,Rd = 0.814*14900*355/1.0 = 4304 kN > NEd = 3200 kN

[p34] Therefore, the flexural buckling resistance is adequate.

[p35] 5. Torsional and Torsional-Flexural Buckling

[p36] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p37] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p38] UKC 305 x 305 x 118 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p39] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (4304 kN) is greater than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p40] 6. Governing Resistance

[p41] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p42] Compression resistance: Nc,Rd = 5289.5 kNFlexural buckling resistance (y-y): Nby,Rd = 5003 kNFlexural buckling resistance (z-z): Nbz,Rd = 4304 kNGoverning: Nbz,Rd = 4304 kNNEd = 3200 kNUtilization: NEd/Nbz,Rd = 3200/4304 = 0.74 < 1.0

[p43] Therefore, the 305 x 305 x 118 UKC in S355 steel is adequate to resist the design axial compressive force of 3200 kN, based on a buckling length of 5.0 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p45] 题目2

[p46] 1. Section and Material Properties

[p47] Determine the section and material properties required for the verification.

[p48] For a 406 x 178 x 74 UKB in S275 steel:

[p49] Steel grade: S275

[p50] Section depth h = 412.8 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 74]

[p51] Section width b = 179.5 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 74]

[p52] Flange thickness tf = 14.4 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 74]

[p53] Web thickness tw = 9.5 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 74]

[p54] Root radius r = 10.2 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 74]

[p55] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p56] The column is 7.5 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 2000 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p57] 2. Cross-Section Classification

[p58] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p59] 2.1 Web subject to compression

[p60] c = h - 2(tf + r) = 412.8 - 2(14.4 + 10.2) = 363.6 mmt = tw = 9.5 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 363.6/9.5 = 38.3Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.835.1 < 38.3 < 38.8, so the web is Class 3 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p61] 2.2 Flange subject to compression

[p62] c = (b - tw - 2r)/2 = (179.5 - 9.5 - 2*10.2)/2 = 74.8 mmt = tf = 14.4 mmc/t = 74.8/14.4 = 5.2Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.95.2 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p63] 2.3 Cross-section classification

[p64] The web is Class 3 and the flange is Class 1. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 3.

[p65] 3. Cross-Section Compression Resistance

[p66] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p67] For Class 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 9460 mm2[Ref: BS EN 10365:2017, UKB 406 x 178 x 74]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 9460*275/1.0 = 2601.5 kNNEd = 2000 kNNEd/Nc,Rd = 2000/2601.5 = 0.77 < 1.0

[p68] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p69] 4. Flexural Buckling

[p70] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p71] 4.1 Buckling curve selection

[p72] For hot-rolled I-section, buckling about major axis (y-y):h/b = 412.8/179.5 = 2.30 > 1.2tf = 14.4 mm < 40 mm-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve c[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p73] 4.2 Flexural buckling resistance about y-y axis

[p74] Buckling length Lcr,y = 7.5 mNb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 137.9x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 74]Ncr,y = π^2*210000*137.9x10^6/7500^2 = 5083 kNλ_y = (9460*275/5083)^0.5 = 0.710Buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]  = 0.5*[1 + 0.34*(0.710 - 0.2) + 0.710^2] = 0.841χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)  = min(1/[0.841 + (0.841^2 - 0.710^2)^0.5], 1.0) = 0.808Nby,Rd = 0.808*9460*275/1.0 = 2101 kN > NEd = 2000 kN

[p75] 4.3 Flexural buckling resistance about z-z axis

[p76] Buckling length Lcr,z = 7.5 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 17.1x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 74]Ncr,z = π^2*210000*17.1x10^6/7500^2 = 630 kNλ_z = (9460*275/630)^0.5 = 1.904Buckling curve c:α = 0.49[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.49*(1.904 - 0.2) + 1.904^2] = 2.547χ = min(1/[2.547 + (2.547^2 - 1.904^2)^0.5], 1.0) = 0.230Nbz,Rd = 0.230*9460*275/1.0 = 598 kN < NEd = 2000 kN

[p77] Therefore, the flexural buckling resistance is inadequate.

[p78] 5. Torsional and Torsional-Flexural Buckling

[p79] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p80] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p81] UKB 406 x 178 x 74 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p82] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (598 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p83] 6. Governing Resistance

[p84] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p85] Compression resistance: Nc,Rd = 2601.5 kNFlexural buckling resistance (y-y): Nby,Rd = 2101 kNFlexural buckling resistance (z-z): Nbz,Rd = 598 kNGoverning: Nbz,Rd = 598 kNNEd = 2000 kNUtilization: NEd/Nbz,Rd = 2000/598 = 3.34 > 1.0

[p86] Therefore, the 406 x 178 x 74 UKB in S275 steel is inadequate to resist the design axial compressive force of 2000 kN, based on a buckling length of 7.5 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p88] 题目3

[p89] 1. Section and Material Properties

[p90] Determine the section and material properties required for the verification.

[p91] For a 254 x 254 x 107 UKC in S355 steel:

[p92] Steel grade: S355

[p93] Section depth h = 266.7 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 107]

[p94] Section width b = 259.6 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 107]

[p95] Flange thickness tf = 19.2 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 107]

[p96] Web thickness tw = 12.8 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 107]

[p97] Root radius r = 12.7 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 107]

[p98] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p99] The column is 6.0 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 2800 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p100] 2. Cross-Section Classification

[p101] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p102] 2.1 Web subject to compression

[p103] c = h - 2(tf + r) = 266.7 - 2(19.2 + 12.7) = 203.0 mmt = tw = 12.8 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 203.0/12.8 = 15.9Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.215.9 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p104] 2.2 Flange subject to compression

[p105] c = (b - tw - 2r)/2 = (259.6 - 12.8 - 2*12.7)/2 = 110.7 mmt = tf = 19.2 mmc/t = 110.7/19.2 = 5.8Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.45.8 < 7.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p106] 2.3 Cross-section classification

[p107] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p108] 3. Cross-Section Compression Resistance

[p109] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p110] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 13600 mm2[Ref: BS EN 10365:2017, UKC 254 x 254 x 107]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 13600*355/1.0 = 4828 kNNEd = 2800 kNNEd/Nc,Rd = 2800/4828 = 0.58 < 1.0

[p111] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p112] 4. Flexural Buckling

[p113] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p114] 4.1 Buckling curve selection

[p115] For hot-rolled I-section, buckling about major axis (y-y):h/b = 266.7/259.6 = 1.03 < 1.2tf = 19.2 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p116] 4.2 Flexural buckling resistance about y-y axis

[p117] Buckling length Lcr,y = 6.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 151.4x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 107]Ncr,y = π^2*210000*151.4x10^6/6000^2 = 17421 kNλ_y = (13600*355/17421)^0.5 = 0.522From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.522 - 0.2) + 0.522^2] = 0.659χ = min(1/[0.659 + (0.659^2 - 0.522^2)^0.5], 1.0) = 0.924Nby,Rd = 0.924*13600*355/1.0 = 4460 kN > NEd = 2800 kN

[p118] 4.3 Flexural buckling resistance about z-z axis

[p119] Buckling length Lcr,z = 0.7*6.0 = 4.2 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 63.2x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 107]Ncr,z = π^2*210000*63.2x10^6/4200^2 = 14840 kNλ_z = (13600*355/14840)^0.5 = 0.567From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.567 - 0.2) + 0.567^2] = 0.723χ = min(1/[0.723 + (0.723^2 - 0.567^2)^0.5], 1.0) = 0.873Nbz,Rd = 0.873*13600*355/1.0 = 4213 kN > NEd = 2800 kN

[p120] Therefore, the flexural buckling resistance is adequate.

[p121] 5. Torsional and Torsional-Flexural Buckling

[p122] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p123] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p124] UKC 254 x 254 x 107 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p125] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (4213 kN) is greater than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p126] 6. Governing Resistance

[p127] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p128] Compression resistance: Nc,Rd = 4828 kNFlexural buckling resistance (y-y): Nby,Rd = 4460 kNFlexural buckling resistance (z-z): Nbz,Rd = 4213 kNGoverning: Nbz,Rd = 4213 kNNEd = 2800 kNUtilization: NEd/Nbz,Rd = 2800/4213 = 0.66 < 1.0

[p129] Therefore, the 254 x 254 x 107 UKC in S355 steel is adequate to resist the design axial compressive force of 2800 kN, based on a buckling length of 6.0 m about the major axis and 4.2 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p131] 题目4

[p132] 1. Section and Material Properties

[p133] Determine the section and material properties required for the verification.

[p134] For a 203 x 203 x 46 UKC in S275 steel:

[p135] Steel grade: S275

[p136] Section depth h = 203.2 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 46]

[p137] Section width b = 203.6 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 46]

[p138] Flange thickness tf = 11.0 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 46]

[p139] Web thickness tw = 7.2 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 46]

[p140] Root radius r = 10.2 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 46]

[p141] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p142] The column is 4.0 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 1500 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p143] 2. Cross-Section Classification

[p144] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p145] 2.1 Web subject to compression

[p146] c = h - 2(tf + r) = 203.2 - 2(11.0 + 10.2) = 160.8 mmt = tw = 7.2 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 160.8/7.2 = 22.3Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.822.3 < 30.5, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p147] 2.2 Flange subject to compression

[p148] c = (b - tw - 2r)/2 = (203.6 - 7.2 - 2*10.2)/2 = 88.0 mmt = tf = 11.0 mmc/t = 88.0/11.0 = 8.0Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.98.0 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p149] 2.3 Cross-section classification

[p150] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p151] 3. Cross-Section Compression Resistance

[p152] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p153] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 5870 mm2[Ref: BS EN 10365:2017, UKC 203 x 203 x 46]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 5870*275/1.0 = 1614 kNNEd = 1500 kNNEd/Nc,Rd = 1500/1614 = 0.93 < 1.0

[p154] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p155] 4. Flexural Buckling

[p156] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p157] 4.1 Buckling curve selection

[p158] For hot-rolled I-section, buckling about major axis (y-y):h/b = 203.2/203.6 = 1.00 < 1.2tf = 11.0 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p159] 4.2 Flexural buckling resistance about y-y axis

[p160] Buckling length Lcr,y = 4.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 26.8x10^6 mm4[Ref: BS EN 10365:2017, UKC 203 x 203 x 46]Ncr,y = π^2*210000*26.8x10^6/4000^2 = 3463 kNλ_y = (5870*275/3463)^0.5 = 0.675From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.675 - 0.2) + 0.675^2] = 0.800χ = min(1/[0.800 + (0.800^2 - 0.675^2)^0.5], 1.0) = 0.846Nby,Rd = 0.846*5870*275/1.0 = 1366 kN < NEd = 1500 kN

[p161] 4.3 Flexural buckling resistance about z-z axis

[p162] Buckling length Lcr,z = 4.0 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 11.0x10^6 mm4[Ref: BS EN 10365:2017, UKC 203 x 203 x 46]Ncr,z = π^2*210000*11.0x10^6/4000^2 = 1422 kNλ_z = (5870*275/1422)^0.5 = 1.056From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(1.056 - 0.2) + 1.056^2] = 1.235χ = min(1/[1.235 + (1.235^2 - 1.056^2)^0.5], 1.0) = 0.557Nbz,Rd = 0.557*5870*275/1.0 = 899 kN < NEd = 1500 kN

[p163] Therefore, the flexural buckling resistance is inadequate.

[p164] 5. Torsional and Torsional-Flexural Buckling

[p165] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p166] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p167] UKC 203 x 203 x 46 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p168] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (899 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p169] 6. Governing Resistance

[p170] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p171] Compression resistance: Nc,Rd = 1614 kNFlexural buckling resistance (y-y): Nby,Rd = 1366 kNFlexural buckling resistance (z-z): Nbz,Rd = 899 kNGoverning: Nbz,Rd = 899 kNNEd = 1500 kNUtilization: NEd/Nbz,Rd = 1500/899 = 1.67 > 1.0

[p172] Therefore, the 203 x 203 x 46 UKC in S275 steel is inadequate to resist the design axial compressive force of 1500 kN, based on a buckling length of 4.0 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p174] 题目5

[p175] 1. Section and Material Properties

[p176] Determine the section and material properties required for the verification.

[p177] For a 356 x 368 x 153 UKB in S355 steel:

[p178] Steel grade: S355

[p179] Section depth h = 359.4 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 153]

[p180] Section width b = 373.5 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 153]

[p181] Flange thickness tf = 21.0 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 153]

[p182] Web thickness tw = 13.0 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 153]

[p183] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 153]

[p184] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p185] The column is 8.0 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 4000 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p186] 2. Cross-Section Classification

[p187] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p188] 2.1 Web subject to compression

[p189] c = h - 2(tf + r) = 359.4 - 2(21.0 + 15.2) = 287.0 mmt = tw = 13.0 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 287.0/13.0 = 22.1Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.222.1 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p190] 2.2 Flange subject to compression

[p191] c = (b - tw - 2r)/2 = (373.5 - 13.0 - 2*15.2)/2 = 165.1 mmt = tf = 21.0 mmc/t = 165.1/21.0 = 7.9Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.47.3 < 7.9 < 8.1, so the flange is Class 2 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p192] 2.3 Cross-section classification

[p193] The web is Class 1 and the flange is Class 2. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 2.

[p194] 3. Cross-Section Compression Resistance

[p195] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p196] For Class 1 and 2 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 19500 mm2[Ref: BS EN 10365:2017, UKB 356 x 368 x 153]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 19500*355/1.0 = 6923 kNNEd = 4000 kNNEd/Nc,Rd = 4000/6923 = 0.58 < 1.0

[p197] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p198] 4. Flexural Buckling

[p199] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p200] 4.1 Buckling curve selection

[p201] For hot-rolled I-section, buckling about major axis (y-y):h/b = 359.4/373.5 = 0.96 < 1.2tf = 21.0 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p202] 4.2 Flexural buckling resistance about y-y axis

[p203] Buckling length Lcr,y = 8.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 453.8x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 153]Ncr,y = π^2*210000*453.8x10^6/8000^2 = 18430 kNλ_y = (19500*355/18430)^0.5 = 0.594From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.594 - 0.2) + 0.594^2] = 0.722χ = min(1/[0.722 + (0.722^2 - 0.594^2)^0.5], 1.0) = 0.896Nby,Rd = 0.896*19500*355/1.0 = 6203 kN > NEd = 4000 kN

[p204] 4.3 Flexural buckling resistance about z-z axis

[p205] Buckling length Lcr,z = 0.7*8.0 = 5.6 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 76.5x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 153]Ncr,z = π^2*210000*76.5x10^6/5600^2 = 5112 kNλ_z = (19500*355/5112)^0.5 = 1.154From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(1.154 - 0.2) + 1.154^2] = 1.384χ = min(1/[1.384 + (1.384^2 - 1.154^2)^0.5], 1.0) = 0.489Nbz,Rd = 0.489*19500*355/1.0 = 3383 kN < NEd = 4000 kN

[p206] Therefore, the flexural buckling resistance is inadequate.

[p207] 5. Torsional and Torsional-Flexural Buckling

[p208] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p209] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p210] UKB 356 x 368 x 153 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p211] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (3383 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p212] 6. Governing Resistance

[p213] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p214] Compression resistance: Nc,Rd = 6923 kNFlexural buckling resistance (y-y): Nby,Rd = 6203 kNFlexural buckling resistance (z-z): Nbz,Rd = 3383 kNGoverning: Nbz,Rd = 3383 kNNEd = 4000 kNUtilization: NEd/Nbz,Rd = 4000/3383 = 1.18 > 1.0

[p215] Therefore, the 356 x 368 x 153 UKB in S355 steel is inadequate to resist the design axial compressive force of 4000 kN, based on a buckling length of 8.0 m about the major axis and 5.6 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p217] 题目6

[p218] 1. Section and Material Properties

[p219] Determine the section and material properties required for the verification.

[p220] For a 406 x 178 x 60 UKB in S275 steel:

[p221] Steel grade: S275

[p222] Section depth h = 402.6 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 60]

[p223] Section width b = 177.7 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 60]

[p224] Flange thickness tf = 10.9 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 60]

[p225] Web thickness tw = 7.8 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 60]

[p226] Root radius r = 10.2 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 60]

[p227] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p228] The column is 7.0 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 1800 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p229] 2. Cross-Section Classification

[p230] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p231] 2.1 Web subject to compression

[p232] c = h - 2(tf + r) = 402.6 - 2(10.9 + 10.2) = 360.4 mmt = tw = 7.8 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 360.4/7.8 = 46.2Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.846.2 > 38.8, so the web is Class 4 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p233] 2.2 Flange subject to compression

[p234] c = (b - tw - 2r)/2 = (177.7 - 7.8 - 2*10.2)/2 = 74.8 mmt = tf = 10.9 mmc/t = 74.8/10.9 = 6.9Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.96.9 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p235] 2.3 Cross-section classification

[p236] The web is Class 4 and the flange is Class 1. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 4.

[p237] 3. Cross-Section Compression Resistance

[p238] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p239] For Class 4 cross-sections:Nc,Rd = Aeff*fy/γM0[Ref: BS EN 1993-1-5:2006+A1:2017, 4.3(4)]where:Aeff = effective cross-sectional areaFor internal compression elements (web):ρ = min((λ_p - 0.055*ψ)/(λ_p^2 - 0.18), 1.0)be = ρ*b[Ref: BS EN 1993-1-5:2006+A1:2017, Table 4.1]where:λ_p = b/28.4*ε*t*(kσ)^0.5ψ = 1 (stress ratio for pure compression)kσ = 4.0 (buckling factor for internal compression elements)b = flat width of web = h - 2(tf + r) = 402.6 - 2(10.9 + 10.2) = 360.4 mmλ_p = 360.4/(28.4*0.924*7.8*(4.0)^0.5) = 1.192ρ = min((1.192 - 0.055*1)/(1.192^2 - 0.18), 1.0) = 0.794be = 0.794*360.4 = 286.2 mmAeff = 2*b*tf + (h - 2tf)*be*tw/b     = 2*177.7*10.9 + (402.6 - 2*10.9)*286.2*7.8/360.4     = 6463 mm2fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 6463*275/1.0 = 1777 kNNEd = 1800 kNNEd/Nc,Rd = 1800/1777 = 1.01 > 1.0

[p240] Therefore, the cross-section compression resistance is inadequate.

[p241] 4. Flexural Buckling

[p242] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p243] 4.1 Buckling curve selection

[p244] For hot-rolled I-section, buckling about major axis (y-y):h/b = 402.6/177.7 = 2.27 > 1.2tf = 10.9 mm < 40 mm-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve c[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p245] 4.2 Flexural buckling resistance about y-y axis

[p246] Buckling length Lcr,y = 7.0 mNb,Rd = χ*Aeff*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (Aeff*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 76.4x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 60]Ncr,y = π^2*210000*76.4x10^6/7000^2 = 3233 kNλ_y = (6463*275/3233)^0.5 = 0.832Buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.832 - 0.2) + 0.832^2] = 0.981χ = min(1/[0.981 + (0.981^2 - 0.832^2)^0.5], 1.0) = 0.720Nby,Rd = 0.720*6463*275/1.0 = 1278 kN < NEd = 1800 kN

[p247] 4.3 Flexural buckling resistance about z-z axis

[p248] Buckling length Lcr,z = 7.0 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 9.4x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 60]Ncr,z = π^2*210000*9.4x10^6/7000^2 = 398 kNλ_z = (6463*275/398)^0.5 = 2.153Buckling curve c:α = 0.49[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.49*(2.153 - 0.2) + 2.153^2] = 3.275χ = min(1/[3.275 + (3.275^2 - 2.153^2)^0.5], 1.0) = 0.178Nbz,Rd = 0.178*6463*275/1.0 = 316 kN < NEd = 1800 kN

[p249] Therefore, the flexural buckling resistance is inadequate.

[p250] 5. Torsional and Torsional-Flexural Buckling

[p251] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p252] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p253] UKB 406 x 178 x 60 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p254] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (316 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p255] 6. Governing Resistance

[p256] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p257] Compression resistance: Nc,Rd = 1777 kNFlexural buckling resistance (y-y): Nby,Rd = 1278 kNFlexural buckling resistance (z-z): Nbz,Rd = 316 kNGoverning: Nbz,Rd = 316 kNNEd = 1800 kNUtilization: NEd/Nbz,Rd = 1800/316 = 5.70 > 1.0

[p258] Therefore, the 406 x 178 x 60 UKB in S275 steel is inadequate to resist the design axial compressive force of 1800 kN, based on a buckling length of 7.0 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p260] 题目7

[p261] 1. Section and Material Properties

[p262] Determine the section and material properties required for the verification.

[p263] For a 305 x 305 x 97 UKC in S355 steel:

[p264] Steel grade: S355

[p265] Section depth h = 314.5 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 97]

[p266] Section width b = 305.5 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 97]

[p267] Flange thickness tf = 15.4 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 97]

[p268] Web thickness tw = 10.9 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 97]

[p269] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 97]

[p270] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p271] The column is 5.5 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 3600 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p272] 2. Cross-Section Classification

[p273] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p274] 2.1 Web subject to compression

[p275] c = h - 2(tf + r) = 314.5 - 2(15.4 + 15.2) = 253.3 mmt = tw = 10.9 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 253.3/10.9 = 23.2Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.223.2 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p276] 2.2 Flange subject to compression

[p277] c = (b - tw - 2r)/2 = (305.5 - 10.9 - 2*15.2)/2 = 132.1 mmt = tf = 15.4 mmc/t = 132.1/15.4 = 8.6Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.48.1 < 8.6 < 11.4, so the flange is Class 3 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p278] 2.3 Cross-section classification

[p279] The web is Class 1 and the flange is Class 3. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 3.

[p280] 3. Cross-Section Compression Resistance

[p281] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p282] For Class 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 12400 mm2[Ref: BS EN 10365:2017, UKC 305 x 305 x 97]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 12400*355/1.0 = 4402 kNNEd = 3600 kNNEd/Nc,Rd = 3600/4402 = 0.82 < 1.0

[p283] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p284] 4. Flexural Buckling

[p285] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p286] 4.1 Buckling curve selection

[p287] For hot-rolled I-section, buckling about major axis (y-y):h/b = 314.5/305.5 = 1.03 < 1.2tf = 15.4 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p288] 4.2 Flexural buckling resistance about y-y axis

[p289] Buckling length Lcr,y = 5.5 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 201.0x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 97]Ncr,y = π^2*210000*201.0x10^6/5500^2 = 13860 kNλ_y = (12400*355/13860)^0.5 = 0.562From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.562 - 0.2) + 0.562^2] = 0.688χ = min(1/[0.688 + (0.688^2 - 0.562^2)^0.5], 1.0) = 0.907Nby,Rd = 0.907*12400*355/1.0 = 3993 kN > NEd = 3600 kN

[p290] 4.3 Flexural buckling resistance about z-z axis

[p291] Buckling length Lcr,z = 0.7*5.5 = 3.85 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 83.9x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 97]Ncr,z = π^2*210000*83.9x10^6/3850^2 = 11692 kNλ_z = (12400*355/11692)^0.5 = 0.608From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.608 - 0.2) + 0.608^2] = 0.748χ = min(1/[0.748 + (0.748^2 - 0.608^2)^0.5], 1.0) = 0.855Nbz,Rd = 0.855*12400*355/1.0 = 3763 kN > NEd = 3600 kN

[p292] Therefore, the flexural buckling resistance is adequate.

[p293] 5. Torsional and Torsional-Flexural Buckling

[p294] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p295] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p296] UKC 305 x 305 x 97 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p297] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (3763 kN) is greater than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p298] 6. Governing Resistance

[p299] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p300] Compression resistance: Nc,Rd = 4402 kNFlexural buckling resistance (y-y): Nby,Rd = 3993 kNFlexural buckling resistance (z-z): Nbz,Rd = 3763 kNGoverning: Nbz,Rd = 3763 kNNEd = 3600 kNUtilization: NEd/Nbz,Rd = 3600/3763 = 0.96 < 1.0

[p301] Therefore, the 305 x 305 x 97 UKC in S355 steel is adequate to resist the design axial compressive force of 3600 kN, based on a buckling length of 5.5 m about the major axis and 3.85 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p303] 题目8

[p304] 1. Section and Material Properties

[p305] Determine the section and material properties required for the verification.

[p306] For a 254 x 254 x 89 UKC in S275 steel:

[p307] Steel grade: S275

[p308] Section depth h = 260.3 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 89]

[p309] Section width b = 254.1 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 89]

[p310] Flange thickness tf = 14.2 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 89]

[p311] Web thickness tw = 10.3 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 89]

[p312] Root radius r = 12.7 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 89]

[p313] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p314] The column is 4.5 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 2200 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p315] 2. Cross-Section Classification

[p316] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p317] 2.1 Web subject to compression

[p318] c = h - 2(tf + r) = 260.3 - 2(14.2 + 12.7) = 206.5 mmt = tw = 10.3 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 206.5/10.3 = 20.0Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.820.0 < 30.5, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p319] 2.2 Flange subject to compression

[p320] c = (b - tw - 2r)/2 = (254.1 - 10.3 - 2*12.7)/2 = 109.2 mmt = tf = 14.2 mmc/t = 109.2/14.2 = 7.7Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.97.7 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p321] 2.3 Cross-section classification

[p322] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p323] 3. Cross-Section Compression Resistance

[p324] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p325] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 11300 mm2[Ref: BS EN 10365:2017, UKC 254 x 254 x 89]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 11300*275/1.0 = 3108 kNNEd = 2200 kNNEd/Nc,Rd = 2200/3108 = 0.71 < 1.0

[p326] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p327] 4. Flexural Buckling

[p328] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p329] 4.1 Buckling curve selection

[p330] For hot-rolled I-section, buckling about major axis (y-y):h/b = 260.3/254.1 = 1.02 < 1.2tf = 14.2 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p331] 4.2 Flexural buckling resistance about y-y axis

[p332] Buckling length Lcr,y = 4.5 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 111.7x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 89]Ncr,y = π^2*210000*111.7x10^6/4500^2 = 11430 kNλ_y = (11300*275/11430)^0.5 = 0.522From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.522 - 0.2) + 0.522^2] = 0.659χ = min(1/[0.659 + (0.659^2 - 0.522^2)^0.5], 1.0) = 0.924Nby,Rd = 0.924*11300*275/1.0 = 2872 kN > NEd = 2200 kN

[p333] 4.3 Flexural buckling resistance about z-z axis

[p334] Buckling length Lcr,z = 4.5 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 46.6x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 89]Ncr,z = π^2*210000*46.6x10^6/4500^2 = 4769 kNλ_z = (11300*275/4769)^0.5 = 0.805From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.805 - 0.2) + 0.805^2] = 0.950χ = min(1/[0.950 + (0.950^2 - 0.805^2)^0.5], 1.0) = 0.744Nbz,Rd = 0.744*11300*275/1.0 = 2312 kN > NEd = 2200 kN

[p335] Therefore, the flexural buckling resistance is adequate.

[p336] 5. Torsional and Torsional-Flexural Buckling

[p337] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p338] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p339] UKC 254 x 254 x 89 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p340] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (2312 kN) is greater than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p341] 6. Governing Resistance

[p342] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p343] Compression resistance: Nc,Rd = 3108 kNFlexural buckling resistance (y-y): Nby,Rd = 2872 kNFlexural buckling resistance (z-z): Nbz,Rd = 2312 kNGoverning: Nbz,Rd = 2312 kNNEd = 2200 kNUtilization: NEd/Nbz,Rd = 2200/2312 = 0.95 < 1.0

[p344] Therefore, the 254 x 254 x 89 UKC in S275 steel is adequate to resist the design axial compressive force of 2200 kN, based on a buckling length of 4.5 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p346] 题目9

[p347] 1. Section and Material Properties

[p348] Determine the section and material properties required for the verification.

[p349] For a 356 x 368 x 129 UKB in S355 steel:

[p350] Steel grade: S355

[p351] Section depth h = 352.8 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 129]

[p352] Section width b = 371.4 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 129]

[p353] Flange thickness tf = 17.5 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 129]

[p354] Web thickness tw = 11.5 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 129]

[p355] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 129]

[p356] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p357] The column is 9.0 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 4500 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p358] 2. Cross-Section Classification

[p359] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p360] 2.1 Web subject to compression

[p361] c = h - 2(tf + r) = 352.8 - 2(17.5 + 15.2) = 287.4 mmt = tw = 11.5 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 287.4/11.5 = 25.0Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.225.0 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p362] 2.2 Flange subject to compression

[p363] c = (b - tw - 2r)/2 = (371.4 - 11.5 - 2*15.2)/2 = 164.8 mmt = tf = 17.5 mmc/t = 164.8/17.5 = 9.4Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.48.1 < 9.4 < 11.4, so the flange is Class 3 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p364] 2.3 Cross-section classification

[p365] The web is Class 1 and the flange is Class 3. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 3.

[p366] 3. Cross-Section Compression Resistance

[p367] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p368] For Class 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 16400 mm2[Ref: BS EN 10365:2017, UKB 356 x 368 x 129]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 16400*355/1.0 = 5822 kNNEd = 4500 kNNEd/Nc,Rd = 4500/5822 = 0.77 < 1.0

[p369] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p370] 4. Flexural Buckling

[p371] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p372] 4.1 Buckling curve selection

[p373] For hot-rolled I-section, buckling about major axis (y-y):h/b = 352.8/371.4 = 0.95 < 1.2tf = 17.5 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p374] 4.2 Flexural buckling resistance about y-y axis

[p375] Buckling length Lcr,y = 9.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 330.1x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 129]Ncr,y = π^2*210000*330.1x10^6/9000^2 = 8451 kNλ_y = (16400*355/8451)^0.5 = 0.828From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.828 - 0.2) + 0.828^2] = 0.970χ = min(1/[0.970 + (0.970^2 - 0.828^2)^0.5], 1.0) = 0.736Nby,Rd = 0.736*16400*355/1.0 = 4285 kN < NEd = 4500 kN

[p376] 4.3 Flexural buckling resistance about z-z axis

[p377] Buckling length Lcr,z = 0.7*9.0 = 6.3 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 54.6x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 129]Ncr,z = π^2*210000*54.6x10^6/6300^2 = 2864 kNλ_z = (16400*355/2864)^0.5 = 1.418From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(1.418 - 0.2) + 1.418^2] = 1.843χ = min(1/[1.843 + (1.843^2 - 1.418^2)^0.5], 1.0) = 0.345Nbz,Rd = 0.345*16400*355/1.0 = 2008 kN < NEd = 4500 kN

[p378] Therefore, the flexural buckling resistance is inadequate.

[p379] 5. Torsional and Torsional-Flexural Buckling

[p380] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p381] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p382] UKB 356 x 368 x 129 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p383] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (2008 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p384] 6. Governing Resistance

[p385] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p386] Compression resistance: Nc,Rd = 5822 kNFlexural buckling resistance (y-y): Nby,Rd = 4285 kNFlexural buckling resistance (z-z): Nbz,Rd = 2008 kNGoverning: Nbz,Rd = 2008 kNNEd = 4500 kNUtilization: NEd/Nbz,Rd = 4500/2008 = 2.24 > 1.0

[p387] Therefore, the 356 x 368 x 129 UKB in S355 steel is inadequate to resist the design axial compressive force of 4500 kN, based on a buckling length of 9.0 m about the major axis and 6.3 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p389] 题目10

[p390] 1. Section and Material Properties

[p391] Determine the section and material properties required for the verification.

[p392] For a 305 x 305 x 137 UKC in S275 steel:

[p393] Steel grade: S275

[p394] Section depth h = 320.5 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 137]

[p395] Section width b = 309.2 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 137]

[p396] Flange thickness tf = 21.7 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 137]

[p397] Web thickness tw = 15.7 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 137]

[p398] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 137]

[p399] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p400] The column is 6.5 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 3300 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p401] 2. Cross-Section Classification

[p402] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p403] 2.1 Web subject to compression

[p404] c = h - 2(tf + r) = 320.5 - 2(21.7 + 15.2) = 246.8 mmt = tw = 15.7 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 246.8/15.7 = 15.7Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.815.7 < 30.5, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p405] 2.2 Flange subject to compression

[p406] c = (b - tw - 2r)/2 = (309.2 - 15.7 - 2*15.2)/2 = 131.6 mmt = tf = 21.7 mmc/t = 131.6/21.7 = 6.1Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.96.1 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p407] 2.3 Cross-section classification

[p408] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p409] 3. Cross-Section Compression Resistance

[p410] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p411] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 17500 mm2[Ref: BS EN 10365:2017, UKC 305 x 305 x 137]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 17500*275/1.0 = 4813 kNNEd = 3300 kNNEd/Nc,Rd = 3300/4813 = 0.69 < 1.0

[p412] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p413] 4. Flexural Buckling

[p414] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p415] 4.1 Buckling curve selection

[p416] For hot-rolled I-section, buckling about major axis (y-y):h/b = 320.5/309.2 = 1.04 < 1.2tf = 21.7 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p417] 4.2 Flexural buckling resistance about y-y axis

[p418] Buckling length Lcr,y = 6.5 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 281.1x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 137]Ncr,y = π^2*210000*281.1x10^6/6500^2 = 13692 kNλ_y = (17500*275/13692)^0.5 = 0.593From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.593 - 0.2) + 0.593^2] = 0.721χ = min(1/[0.721 + (0.721^2 - 0.593^2)^0.5], 1.0) = 0.897Nby,Rd = 0.897*17500*275/1.0 = 4317 kN > NEd = 3300 kN

[p419] 4.3 Flexural buckling resistance about z-z axis

[p420] Buckling length Lcr,z = 6.5 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 117.1x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 137]Ncr,z = π^2*210000*117.1x10^6/6500^2 = 5704 kNλ_z = (17500*275/5704)^0.5 = 0.906From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.906 - 0.2) + 0.906^2] = 1.095χ = min(1/[1.095 + (1.095^2 - 0.906^2)^0.5], 1.0) = 0.644Nbz,Rd = 0.644*17500*275/1.0 = 3100 kN < NEd = 3300 kN

[p421] Therefore, the flexural buckling resistance is inadequate.

[p422] 5. Torsional and Torsional-Flexural Buckling

[p423] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p424] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p425] UKC 305 x 305 x 137 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p426] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (3100 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p427] 6. Governing Resistance

[p428] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p429] Compression resistance: Nc,Rd = 4813 kNFlexural buckling resistance (y-y): Nby,Rd = 4317 kNFlexural buckling resistance (z-z): Nbz,Rd = 3100 kNGoverning: Nbz,Rd = 3100 kNNEd = 3300 kNUtilization: NEd/Nbz,Rd = 3300/3100 = 1.06 > 1.0

[p430] Therefore, the 305 x 305 x 137 UKC in S275 steel is inadequate to resist the design axial compressive force of 3300 kN, based on a buckling length of 6.5 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p432] 题目11

[p433] 1. Section and Material Properties

[p434] Determine the section and material properties required for the verification.

[p435] For a 406 x 178 x 67 UKB in S355 steel:

[p436] Steel grade: S355

[p437] Section depth h = 409.4 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 67]

[p438] Section width b = 178.8 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 67]

[p439] Flange thickness tf = 12.8 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 67]

[p440] Web thickness tw = 8.8 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 67]

[p441] Root radius r = 10.2 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 67]

[p442] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p443] The column is 8.5 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 2500 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p444] 2. Cross-Section Classification

[p445] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p446] 2.1 Web subject to compression

[p447] c = h - 2(tf + r) = 409.4 - 2(12.8 + 10.2) = 363.4 mmt = tw = 8.8 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 363.4/8.8 = 41.3Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.234.2 < 41.3 < 42ε/(1 - ψ) = 42*0.814/(1 - 1) = ∞, so the web is Class 4 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p448] 2.2 Flange subject to compression

[p449] c = (b - tw - 2r)/2 = (178.8 - 8.8 - 2*10.2)/2 = 74.8 mmt = tf = 12.8 mmc/t = 74.8/12.8 = 5.8Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.45.8 < 7.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p450] 2.3 Cross-section classification

[p451] The web is Class 4 and the flange is Class 1. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 4.

[p452] 3. Cross-Section Compression Resistance

[p453] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p454] For Class 4 cross-sections:Nc,Rd = Aeff*fy/γM0[Ref: BS EN 1993-1-5:2006+A1:2017, 4.3(4)]where:Aeff = effective cross-sectional areaFor internal compression elements (web):ρ = min((λ_p - 0.055*ψ)/(λ_p^2 - 0.18), 1.0)be = ρ*b[Ref: BS EN 1993-1-5:2006+A1:2017, Table 4.1]where:λ_p = b/28.4*ε*t*(kσ)^0.5ψ = 1 (stress ratio for pure compression)kσ = 4.0 (buckling factor for internal compression elements)b = flat width of web = h - 2(tf + r) = 409.4 - 2(12.8 + 10.2) = 363.4 mmλ_p = 363.4/(28.4*0.814*8.8*(4.0)^0.5) = 1.256ρ = min((1.256 - 0.055*1)/(1.256^2 - 0.18), 1.0) = 0.762be = 0.762*363.4 = 276.9 mmAeff = 2*b*tf + (h - 2tf)*be*tw/b     = 2*178.8*12.8 + (409.4 - 2*12.8)*276.9*8.8/363.4     = 7504 mm2fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 7504*355/1.0 = 2664 kNNEd = 2500 kNNEd/Nc,Rd = 2500/2664 = 0.94 < 1.0

[p455] Therefore, the cross-section compression resistance is adequate.

[p456] 4. Flexural Buckling

[p457] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p458] 4.1 Buckling curve selection

[p459] For hot-rolled I-section, buckling about major axis (y-y):h/b = 409.4/178.8 = 2.29 > 1.2tf = 12.8 mm < 40 mm-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve c[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p460] 4.2 Flexural buckling resistance about y-y axis

[p461] Buckling length Lcr,y = 8.5 mNb,Rd = χ*Aeff*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (Aeff*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 103.1x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 67]Ncr,y = π^2*210000*103.1x10^6/8500^2 = 2953 kNλ_y = (7504*355/2953)^0.5 = 0.947Buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.947 - 0.2) + 0.947^2] = 1.146χ = min(1/[1.146 + (1.146^2 - 0.947^2)^0.5], 1.0) = 0.612Nby,Rd = 0.612*7504*355/1.0 = 1630 kN < NEd = 2500 kN

[p462] 4.3 Flexural buckling resistance about z-z axis

[p463] Buckling length Lcr,z = 0.7*8.5 = 5.95 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 13.5x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 67]Ncr,z = π^2*210000*13.5x10^6/5950^2 = 789 kNλ_z = (7504*355/789)^0.5 = 1.836Buckling curve c:α = 0.49[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.49*(1.836 - 0.2) + 1.836^2] = 2.635χ = min(1/[2.635 + (2.635^2 - 1.836^2)^0.5], 1.0) = 0.222Nbz,Rd = 0.222*7504*355/1.0 = 591 kN < NEd = 2500 kN

[p464] Therefore, the flexural buckling resistance is inadequate.

[p465] 5. Torsional and Torsional-Flexural Buckling

[p466] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p467] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p468] UKB 406 x 178 x 67 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p469] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (591 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p470] 6. Governing Resistance

[p471] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p472] Compression resistance: Nc,Rd = 2664 kNFlexural buckling resistance (y-y): Nby,Rd = 1630 kNFlexural buckling resistance (z-z): Nbz,Rd = 591 kNGoverning: Nbz,Rd = 591 kNNEd = 2500 kNUtilization: NEd/Nbz,Rd = 2500/591 = 4.23 > 1.0

[p473] Therefore, the 406 x 178 x 67 UKB in S355 steel is inadequate to resist the design axial compressive force of 2500 kN, based on a buckling length of 8.5 m about the major axis and 5.95 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p475] 题目12

[p476] 1. Section and Material Properties

[p477] Determine the section and material properties required for the verification.

[p478] For a 305 x 305 x 158 UKC in S275 steel:

[p479] Steel grade: S275

[p480] Section depth h = 327.1 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 158]

[p481] Section width b = 314.5 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 158]

[p482] Flange thickness tf = 25.1 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 158]

[p483] Web thickness tw = 18.7 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 158]

[p484] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 158]

[p485] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p486] The column is 7.0 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 3800 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p487] 2. Cross-Section Classification

[p488] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p489] 2.1 Web subject to compression

[p490] c = h - 2(tf + r) = 327.1 - 2(25.1 + 15.2) = 246.5 mmt = tw = 18.7 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 246.5/18.7 = 13.2Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.813.2 < 30.5, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p491] 2.2 Flange subject to compression

[p492] c = (b - tw - 2r)/2 = (314.5 - 18.7 - 2*15.2)/2 = 132.7 mmt = tf = 25.1 mmc/t = 132.7/25.1 = 5.3Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.95.3 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p493] 2.3 Cross-section classification

[p494] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p495] 3. Cross-Section Compression Resistance

[p496] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p497] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 20100 mm2[Ref: BS EN 10365:2017, UKC 305 x 305 x 158]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 20100*275/1.0 = 5528 kNNEd = 3800 kNNEd/Nc,Rd = 3800/5528 = 0.69 < 1.0

[p498] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p499] 4. Flexural Buckling

[p500] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p501] 4.1 Buckling curve selection

[p502] For hot-rolled I-section, buckling about major axis (y-y):h/b = 327.1/314.5 = 1.04 < 1.2tf = 25.1 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p503] 4.2 Flexural buckling resistance about y-y axis

[p504] Buckling length Lcr,y = 7.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 366.2x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 158]Ncr,y = π^2*210000*366.2x10^6/7000^2 = 15480 kNλ_y = (20100*275/15480)^0.5 = 0.597From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.597 - 0.2) + 0.597^2] = 0.726χ = min(1/[0.726 + (0.726^2 - 0.597^2)^0.5], 1.0) = 0.895Nby,Rd = 0.895*20100*275/1.0 = 4946 kN > NEd = 3800 kN

[p505] 4.3 Flexural buckling resistance about z-z axis

[p506] Buckling length Lcr,z = 7.0 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 152.5x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 158]Ncr,z = π^2*210000*152.5x10^6/7000^2 = 6445 kNλ_z = (20100*275/6445)^0.5 = 0.932From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.932 - 0.2) + 0.932^2] = 1.129χ = min(1/[1.129 + (1.129^2 - 0.932^2)^0.5], 1.0) = 0.624Nbz,Rd = 0.624*20100*275/1.0 = 3450 kN < NEd = 3800 kN

[p507] Therefore, the flexural buckling resistance is inadequate.

[p508] 5. Torsional and Torsional-Flexural Buckling

[p509] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p510] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p511] UKC 305 x 305 x 158 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p512] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (3450 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p513] 6. Governing Resistance

[p514] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p515] Compression resistance: Nc,Rd = 5528 kNFlexural buckling resistance (y-y): Nby,Rd = 4946 kNFlexural buckling resistance (z-z): Nbz,Rd = 3450 kNGoverning: Nbz,Rd = 3450 kNNEd = 3800 kNUtilization: NEd/Nbz,Rd = 3800/3450 = 1.10 > 1.0

[p516] Therefore, the 305 x 305 x 158 UKC in S275 steel is inadequate to resist the design axial compressive force of 3800 kN, based on a buckling length of 7.0 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p518] 题目13

[p519] 1. Section and Material Properties

[p520] Determine the section and material properties required for the verification.

[p521] For a 356 x 368 x 177 UKB in S355 steel:

[p522] Steel grade: S355

[p523] Section depth h = 363.4 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 177]

[p524] Section width b = 374.7 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 177]

[p525] Flange thickness tf = 23.6 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 177]

[p526] Web thickness tw = 16.5 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 177]

[p527] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 177]

[p528] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p529] The column is 10.0 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 5000 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p530] 2. Cross-Section Classification

[p531] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p532] 2.1 Web subject to compression

[p533] c = h - 2(tf + r) = 363.4 - 2(23.6 + 15.2) = 285.8 mmt = tw = 16.5 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 285.8/16.5 = 17.3Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.217.3 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p534] 2.2 Flange subject to compression

[p535] c = (b - tw - 2r)/2 = (374.7 - 16.5 - 2*15.2)/2 = 163.9 mmt = tf = 23.6 mmc/t = 163.9/23.6 = 6.9Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.46.9 < 7.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p536] 2.3 Cross-section classification

[p537] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p538] 3. Cross-Section Compression Resistance

[p539] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p540] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 22500 mm2[Ref: BS EN 10365:2017, UKB 356 x 368 x 177]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 22500*355/1.0 = 7988 kNNEd = 5000 kNNEd/Nc,Rd = 5000/7988 = 0.63 < 1.0

[p541] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p542] 4. Flexural Buckling

[p543] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p544] 4.1 Buckling curve selection

[p545] For hot-rolled I-section, buckling about major axis (y-y):h/b = 363.4/374.7 = 0.97 < 1.2tf = 23.6 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p546] 4.2 Flexural buckling resistance about y-y axis

[p547] Buckling length Lcr,y = 10.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 575.4x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 177]Ncr,y = π^2*210000*575.4x10^6/10000^2 = 11924 kNλ_y = (22500*355/11924)^0.5 = 0.818From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.818 - 0.2) + 0.818^2] = 0.957χ = min(1/[0.957 + (0.957^2 - 0.818^2)^0.5], 1.0) = 0.747Nby,Rd = 0.747*22500*355/1.0 = 5965 kN > NEd = 5000 kN

[p548] 4.3 Flexural buckling resistance about z-z axis

[p549] Buckling length Lcr,z = 0.7*10.0 = 7.0 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 94.6x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 177]Ncr,z = π^2*210000*94.6x10^6/7000^2 = 4001 kNλ_z = (22500*355/4001)^0.5 = 1.415From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(1.415 - 0.2) + 1.415^2] = 1.836χ = min(1/[1.836 + (1.836^2 - 1.415^2)^0.5], 1.0) = 0.345Nbz,Rd = 0.345*22500*355/1.0 = 2754 kN < NEd = 5000 kN

[p550] Therefore, the flexural buckling resistance is inadequate.

[p551] 5. Torsional and Torsional-Flexural Buckling

[p552] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p553] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p554] UKB 356 x 368 x 177 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p555] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (2754 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p556] 6. Governing Resistance

[p557] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p558] Compression resistance: Nc,Rd = 7988 kNFlexural buckling resistance (y-y): Nby,Rd = 5965 kNFlexural buckling resistance (z-z): Nbz,Rd = 2754 kNGoverning: Nbz,Rd = 2754 kNNEd = 5000 kNUtilization: NEd/Nbz,Rd = 5000/2754 = 1.82 > 1.0

[p559] Therefore, the 356 x 368 x 177 UKB in S355 steel is inadequate to resist the design axial compressive force of 5000 kN, based on a buckling length of 10.0 m about the major axis and 7.0 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p561] 题目14

[p562] 1. Section and Material Properties

[p563] Determine the section and material properties required for the verification.

[p564] For a 254 x 254 x 73 UKC in S275 steel:

[p565] Steel grade: S275

[p566] Section depth h = 254.1 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 73]

[p567] Section width b = 254.6 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 73]

[p568] Flange thickness tf = 11.9 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 73]

[p569] Web thickness tw = 8.6 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 73]

[p570] Root radius r = 12.7 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 73]

[p571] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p572] The column is 5.0 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 2600 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p573] 2. Cross-Section Classification

[p574] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p575] 2.1 Web subject to compression

[p576] c = h - 2(tf + r) = 254.1 - 2(11.9 + 12.7) = 204.9 mmt = tw = 8.6 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 204.9/8.6 = 23.8Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.823.8 < 30.5, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p577] 2.2 Flange subject to compression

[p578] c = (b - tw - 2r)/2 = (254.6 - 8.6 - 2*12.7)/2 = 110.3 mmt = tf = 11.9 mmc/t = 110.3/11.9 = 9.3Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.99.2 < 9.3 < 12.9, so the flange is Class 3 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p579] 2.3 Cross-section classification

[p580] The web is Class 1 and the flange is Class 3. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 3.

[p581] 3. Cross-Section Compression Resistance

[p582] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p583] For Class 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 9320 mm2[Ref: BS EN 10365:2017, UKC 254 x 254 x 73]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 9320*275/1.0 = 2563 kNNEd = 2600 kNNEd/Nc,Rd = 2600/2563 = 1.01 > 1.0

[p584] Therefore, the cross-section compression resistance is inadequate.

[p585] 4. Flexural Buckling

[p586] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p587] 4.1 Buckling curve selection

[p588] For hot-rolled I-section, buckling about major axis (y-y):h/b = 254.1/254.6 = 1.00 < 1.2tf = 11.9 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p589] 4.2 Flexural buckling resistance about y-y axis

[p590] Buckling length Lcr,y = 5.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 75.2x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 73]Ncr,y = π^2*210000*75.2x10^6/5000^2 = 6234 kNλ_y = (9320*275/6234)^0.5 = 0.622From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.622 - 0.2) + 0.622^2] = 0.755χ = min(1/[0.755 + (0.755^2 - 0.622^2)^0.5], 1.0) = 0.876Nby,Rd = 0.876*9320*275/1.0 = 2243 kN < NEd = 2600 kN

[p591] 4.3 Flexural buckling resistance about z-z axis

[p592] Buckling length Lcr,z = 5.0 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 31.4x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 73]Ncr,z = π^2*210000*31.4x10^6/5000^2 = 2604 kNλ_z = (9320*275/2604)^0.5 = 0.943From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.943 - 0.2) + 0.943^2] = 1.145χ = min(1/[1.145 + (1.145^2 - 0.943^2)^0.5], 1.0) = 0.612Nbz,Rd = 0.612*9320*275/1.0 = 1569 kN < NEd = 2600 kN

[p593] Therefore, the flexural buckling resistance is inadequate.

[p594] 5. Torsional and Torsional-Flexural Buckling

[p595] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p596] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p597] UKC 254 x 254 x 73 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p598] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (1569 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p599] 6. Governing Resistance

[p600] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p601] Compression resistance: Nc,Rd = 2563 kNFlexural buckling resistance (y-y): Nby,Rd = 2243 kNFlexural buckling resistance (z-z): Nbz,Rd = 1569 kNGoverning: Nbz,Rd = 1569 kNNEd = 2600 kNUtilization: NEd/Nbz,Rd = 2600/1569 = 1.66 > 1.0

[p602] Therefore, the 254 x 254 x 73 UKC in S275 steel is inadequate to resist the design axial compressive force of 2600 kN, based on a buckling length of 5.0 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p604] 题目15

[p605] 1. Section and Material Properties

[p606] Determine the section and material properties required for the verification.

[p607] For a 203 x 203 x 60 UKC in S355 steel:

[p608] Steel grade: S355

[p609] Section depth h = 209.6 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 60]

[p610] Section width b = 205.8 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 60]

[p611] Flange thickness tf = 14.2 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 60]

[p612] Web thickness tw = 9.3 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 60]

[p613] Root radius r = 10.2 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 60]

[p614] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p615] The column is 3.5 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 1800 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p616] 2. Cross-Section Classification

[p617] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p618] 2.1 Web subject to compression

[p619] c = h - 2(tf + r) = 209.6 - 2(14.2 + 10.2) = 160.8 mmt = tw = 9.3 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 160.8/9.3 = 17.3Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.217.3 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p620] 2.2 Flange subject to compression

[p621] c = (b - tw - 2r)/2 = (205.8 - 9.3 - 2*10.2)/2 = 88.1 mmt = tf = 14.2 mmc/t = 88.1/14.2 = 6.2Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.46.2 < 7.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p622] 2.3 Cross-section classification

[p623] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p624] 3. Cross-Section Compression Resistance

[p625] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p626] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 7610 mm2[Ref: BS EN 10365:2017, UKC 203 x 203 x 60]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 7610*355/1.0 = 2702 kNNEd = 1800 kNNEd/Nc,Rd = 1800/2702 = 0.67 < 1.0

[p627] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p628] 4. Flexural Buckling

[p629] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p630] 4.1 Buckling curve selection

[p631] For hot-rolled I-section, buckling about major axis (y-y):h/b = 209.6/205.8 = 1.02 < 1.2tf = 14.2 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p632] 4.2 Flexural buckling resistance about y-y axis

[p633] Buckling length Lcr,y = 3.5 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 36.3x10^6 mm4[Ref: BS EN 10365:2017, UKC 203 x 203 x 60]Ncr,y = π^2*210000*36.3x10^6/3500^2 = 6153 kNλ_y = (7610*355/6153)^0.5 = 0.662From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.662 - 0.2) + 0.662^2] = 0.783χ = min(1/[0.783 + (0.783^2 - 0.662^2)^0.5], 1.0) = 0.852Nby,Rd = 0.852*7610*355/1.0 = 2301 kN > NEd = 1800 kN

[p634] 4.3 Flexural buckling resistance about z-z axis

[p635] Buckling length Lcr,z = 0.7*3.5 = 2.45 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 15.1x10^6 mm4[Ref: BS EN 10365:2017, UKC 203 x 203 x 60]Ncr,z = π^2*210000*15.1x10^6/2450^2 = 5144 kNλ_z = (7610*355/5144)^0.5 = 0.725From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.725 - 0.2) + 0.725^2] = 0.863χ = min(1/[0.863 + (0.863^2 - 0.725^2)^0.5], 1.0) = 0.798Nbz,Rd = 0.798*7610*355/1.0 = 2156 kN > NEd = 1800 kN

[p636] Therefore, the flexural buckling resistance is adequate.

[p637] 5. Torsional and Torsional-Flexural Buckling

[p638] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p639] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p640] UKC 203 x 203 x 60 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p641] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (2156 kN) is greater than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p642] 6. Governing Resistance

[p643] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p644] Compression resistance: Nc,Rd = 2702 kNFlexural buckling resistance (y-y): Nby,Rd = 2301 kNFlexural buckling resistance (z-z): Nbz,Rd = 2156 kNGoverning: Nbz,Rd = 2156 kNNEd = 1800 kNUtilization: NEd/Nbz,Rd = 1800/2156 = 0.83 < 1.0

[p645] Therefore, the 203 x 203 x 60 UKC in S355 steel is adequate to resist the design axial compressive force of 1800 kN, based on a buckling length of 3.5 m about the major axis and 2.45 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p647] 题目16

[p648] 1. Section and Material Properties

[p649] Determine the section and material properties required for the verification.

[p650] For a 406 x 178 x 54 UKB in S275 steel:

[p651] Steel grade: S275

[p652] Section depth h = 402.3 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 54]

[p653] Section width b = 177.7 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 54]

[p654] Flange thickness tf = 9.5 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 54]

[p655] Web thickness tw = 7.1 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 54]

[p656] Root radius r = 10.2 mm [Ref: BS EN 10365:2017, UKB 406 x 178 x 54]

[p657] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p658] The column is 9.0 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 1500 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p659] 2. Cross-Section Classification

[p660] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p661] 2.1 Web subject to compression

[p662] c = h - 2(tf + r) = 402.3 - 2(9.5 + 10.2) = 362.9 mmt = tw = 7.1 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 362.9/7.1 = 51.1Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.851.1 > 42ε/(1 - ψ) = 42*0.924/(1 - 1) = ∞, so the web is Class 4 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p663] 2.2 Flange subject to compression

[p664] c = (b - tw - 2r)/2 = (177.7 - 7.1 - 2*10.2)/2 = 75.1 mmt = tf = 9.5 mmc/t = 75.1/9.5 = 7.9Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.97.9 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p665] 2.3 Cross-section classification

[p666] The web is Class 4 and the flange is Class 1. The cross-section class is governed by the least favorable classification, so the overall cross-section is Class 4.

[p667] 3. Cross-Section Compression Resistance

[p668] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p669] For Class 4 cross-sections:Nc,Rd = Aeff*fy/γM0[Ref: BS EN 1993-1-5:2006+A1:2017, 4.3(4)]where:Aeff = effective cross-sectional areaFor internal compression elements (web):ρ = min((λ_p - 0.055*ψ)/(λ_p^2 - 0.18), 1.0)be = ρ*b[Ref: BS EN 1993-1-5:2006+A1:2017, Table 4.1]where:λ_p = b/28.4*ε*t*(kσ)^0.5ψ = 1 (stress ratio for pure compression)kσ = 4.0 (buckling factor for internal compression elements)b = flat width of web = h - 2(tf + r) = 402.3 - 2(9.5 + 10.2) = 362.9 mmλ_p = 362.9/(28.4*0.924*7.1*(4.0)^0.5) = 1.370ρ = min((1.370 - 0.055*1)/(1.370^2 - 0.18), 1.0) = 0.727be = 0.727*362.9 = 263.8 mmAeff = 2*b*tf + (h - 2tf)*be*tw/b     = 2*177.7*9.5 + (402.3 - 2*9.5)*263.8*7.1/362.9     = 6151 mm2fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 6151*275/1.0 = 1692 kNNEd = 1500 kNNEd/Nc,Rd = 1500/1692 = 0.89 < 1.0

[p670] Therefore, the cross-section compression resistance is adequate.

[p671] 4. Flexural Buckling

[p672] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p673] 4.1 Buckling curve selection

[p674] For hot-rolled I-section, buckling about major axis (y-y):h/b = 402.3/177.7 = 2.26 > 1.2tf = 9.5 mm < 40 mm-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve c[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p675] 4.2 Flexural buckling resistance about y-y axis

[p676] Buckling length Lcr,y = 9.0 mNb,Rd = χ*Aeff*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (Aeff*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 59.0x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 54]Ncr,y = π^2*210000*59.0x10^6/9000^2 = 1510 kNλ_y = (6151*275/1510)^0.5 = 1.347Buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(1.347 - 0.2) + 1.347^2] = 1.642χ = min(1/[1.642 + (1.642^2 - 1.347^2)^0.5], 1.0) = 0.391Nby,Rd = 0.391*6151*275/1.0 = 661 kN < NEd = 1500 kN

[p677] 4.3 Flexural buckling resistance about z-z axis

[p678] Buckling length Lcr,z = 9.0 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 7.5x10^6 mm4[Ref: BS EN 10365:2017, UKB 406 x 178 x 54]Ncr,z = π^2*210000*7.5x10^6/9000^2 = 192 kNλ_z = (6151*275/192)^0.5 = 2.966Buckling curve c:α = 0.49[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.49*(2.966 - 0.2) + 2.966^2] = 5.459χ = min(1/[5.459 + (5.459^2 - 2.966^2)^0.5], 1.0) = 0.104Nbz,Rd = 0.104*6151*275/1.0 = 176 kN < NEd = 1500 kN

[p679] Therefore, the flexural buckling resistance is inadequate.

[p680] 5. Torsional and Torsional-Flexural Buckling

[p681] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p682] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p683] UKB 406 x 178 x 54 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p684] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (176 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p685] 6. Governing Resistance

[p686] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p687] Compression resistance: Nc,Rd = 1692 kNFlexural buckling resistance (y-y): Nby,Rd = 661 kNFlexural buckling resistance (z-z): Nbz,Rd = 176 kNGoverning: Nbz,Rd = 176 kNNEd = 1500 kNUtilization: NEd/Nbz,Rd = 1500/176 = 8.52 > 1.0

[p688] Therefore, the 406 x 178 x 54 UKB in S275 steel is inadequate to resist the design axial compressive force of 1500 kN, based on a buckling length of 9.0 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p690] 题目17

[p691] 1. Section and Material Properties

[p692] Determine the section and material properties required for the verification.

[p693] For a 356 x 368 x 202 UKB in S355 steel:

[p694] Steel grade: S355

[p695] Section depth h = 364.0 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 202]

[p696] Section width b = 376.0 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 202]

[p697] Flange thickness tf = 27.0 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 202]

[p698] Web thickness tw = 19.1 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 202]

[p699] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKB 356 x 368 x 202]

[p700] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p701] The column is 11.0 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 5500 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p702] 2. Cross-Section Classification

[p703] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p704] 2.1 Web subject to compression

[p705] c = h - 2(tf + r) = 364.0 - 2(27.0 + 15.2) = 279.6 mmt = tw = 19.1 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 279.6/19.1 = 14.6Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.214.6 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p706] 2.2 Flange subject to compression

[p707] c = (b - tw - 2r)/2 = (376.0 - 19.1 - 2*15.2)/2 = 163.3 mmt = tf = 27.0 mmc/t = 163.3/27.0 = 6.0Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.46.0 < 7.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p708] 2.3 Cross-section classification

[p709] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p710] 3. Cross-Section Compression Resistance

[p711] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p712] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 25700 mm2[Ref: BS EN 10365:2017, UKB 356 x 368 x 202]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 25700*355/1.0 = 9124 kNNEd = 5500 kNNEd/Nc,Rd = 5500/9124 = 0.60 < 1.0

[p713] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p714] 4. Flexural Buckling

[p715] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p716] 4.1 Buckling curve selection

[p717] For hot-rolled I-section, buckling about major axis (y-y):h/b = 364.0/376.0 = 0.97 < 1.2tf = 27.0 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p718] 4.2 Flexural buckling resistance about y-y axis

[p719] Buckling length Lcr,y = 11.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 680.1x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 202]Ncr,y = π^2*210000*680.1x10^6/11000^2 = 11701 kNλ_y = (25700*355/11701)^0.5 = 0.881From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.881 - 0.2) + 0.881^2] = 1.024χ = min(1/[1.024 + (1.024^2 - 0.881^2)^0.5], 1.0) = 0.709Nby,Rd = 0.709*25700*355/1.0 = 6468 kN > NEd = 5500 kN

[p720] 4.3 Flexural buckling resistance about z-z axis

[p721] Buckling length Lcr,z = 0.7*11.0 = 7.7 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 111.8x10^6 mm4[Ref: BS EN 10365:2017, UKB 356 x 368 x 202]Ncr,z = π^2*210000*111.8x10^6/7700^2 = 3923 kNλ_z = (25700*355/3923)^0.5 = 1.514From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(1.514 - 0.2) + 1.514^2] = 1.976χ = min(1/[1.976 + (1.976^2 - 1.514^2)^0.5], 1.0) = 0.320Nbz,Rd = 0.320*25700*355/1.0 = 2920 kN < NEd = 5500 kN

[p722] Therefore, the flexural buckling resistance is inadequate.

[p723] 5. Torsional and Torsional-Flexural Buckling

[p724] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p725] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p726] UKB 356 x 368 x 202 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p727] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (2920 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p728] 6. Governing Resistance

[p729] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p730] Compression resistance: Nc,Rd = 9124 kNFlexural buckling resistance (y-y): Nby,Rd = 6468 kNFlexural buckling resistance (z-z): Nbz,Rd = 2920 kNGoverning: Nbz,Rd = 2920 kNNEd = 5500 kNUtilization: NEd/Nbz,Rd = 5500/2920 = 1.88 > 1.0

[p731] Therefore, the 356 x 368 x 202 UKB in S355 steel is inadequate to resist the design axial compressive force of 5500 kN, based on a buckling length of 11.0 m about the major axis and 7.7 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p733] 题目18

[p734] 1. Section and Material Properties

[p735] Determine the section and material properties required for the verification.

[p736] For a 254 x 254 x 132 UKC in S275 steel:

[p737] Steel grade: S275

[p738] Section depth h = 276.3 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 132]

[p739] Section width b = 261.3 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 132]

[p740] Flange thickness tf = 21.0 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 132]

[p741] Web thickness tw = 15.3 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 132]

[p742] Root radius r = 12.7 mm [Ref: BS EN 10365:2017, UKC 254 x 254 x 132]

[p743] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p744] The column is 7.5 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 4200 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p745] 2. Cross-Section Classification

[p746] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p747] 2.1 Web subject to compression

[p748] c = h - 2(tf + r) = 276.3 - 2(21.0 + 12.7) = 209.0 mmt = tw = 15.3 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 209.0/15.3 = 13.7Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.813.7 < 30.5, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p749] 2.2 Flange subject to compression

[p750] c = (b - tw - 2r)/2 = (261.3 - 15.3 - 2*12.7)/2 = 110.3 mmt = tf = 21.0 mmc/t = 110.3/21.0 = 5.3Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.95.3 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p751] 2.3 Cross-section classification

[p752] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p753] 3. Cross-Section Compression Resistance

[p754] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p755] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 16900 mm2[Ref: BS EN 10365:2017, UKC 254 x 254 x 132]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 16900*275/1.0 = 4648 kNNEd = 4200 kNNEd/Nc,Rd = 4200/4648 = 0.90 < 1.0

[p756] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p757] 4. Flexural Buckling

[p758] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p759] 4.1 Buckling curve selection

[p760] For hot-rolled I-section, buckling about major axis (y-y):h/b = 276.3/261.3 = 1.06 < 1.2tf = 21.0 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p761] 4.2 Flexural buckling resistance about y-y axis

[p762] Buckling length Lcr,y = 7.5 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 195.6x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 132]Ncr,y = π^2*210000*195.6x10^6/7500^2 = 7242 kNλ_y = (16900*275/7242)^0.5 = 0.754From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.754 - 0.2) + 0.754^2] = 0.891χ = min(1/[0.891 + (0.891^2 - 0.754^2)^0.5], 1.0) = 0.783Nby,Rd = 0.783*16900*275/1.0 = 3641 kN < NEd = 4200 kN

[p763] 4.3 Flexural buckling resistance about z-z axis

[p764] Buckling length Lcr,z = 7.5 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 81.5x10^6 mm4[Ref: BS EN 10365:2017, UKC 254 x 254 x 132]Ncr,z = π^2*210000*81.5x10^6/7500^2 = 3017 kNλ_z = (16900*275/3017)^0.5 = 1.170From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(1.170 - 0.2) + 1.170^2] = 1.451χ = min(1/[1.451 + (1.451^2 - 1.170^2)^0.5], 1.0) = 0.466Nbz,Rd = 0.466*16900*275/1.0 = 2166 kN < NEd = 4200 kN

[p765] Therefore, the flexural buckling resistance is inadequate.

[p766] 5. Torsional and Torsional-Flexural Buckling

[p767] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p768] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p769] UKC 254 x 254 x 132 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p770] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (2166 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p771] 6. Governing Resistance

[p772] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p773] Compression resistance: Nc,Rd = 4648 kNFlexural buckling resistance (y-y): Nby,Rd = 3641 kNFlexural buckling resistance (z-z): Nbz,Rd = 2166 kNGoverning: Nbz,Rd = 2166 kNNEd = 4200 kNUtilization: NEd/Nbz,Rd = 4200/2166 = 1.94 > 1.0

[p774] Therefore, the 254 x 254 x 132 UKC in S275 steel is inadequate to resist the design axial compressive force of 4200 kN, based on a buckling length of 7.5 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p776] 题目19

[p777] 1. Section and Material Properties

[p778] Determine the section and material properties required for the verification.

[p779] For a 305 x 305 x 198 UKC in S355 steel:

[p780] Steel grade: S355

[p781] Section depth h = 339.9 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 198]

[p782] Section width b = 318.4 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 198]

[p783] Flange thickness tf = 31.4 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 198]

[p784] Web thickness tw = 23.0 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 198]

[p785] Root radius r = 15.2 mm [Ref: BS EN 10365:2017, UKC 305 x 305 x 198]

[p786] For S355 steel: - Yield strength fy = 355 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 510 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p787] The column is 8.0 m long, pin-ended about the major axis and fixed about the minor axis, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 6000 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p788] 2. Cross-Section Classification

[p789] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p790] 2.1 Web subject to compression

[p791] c = h - 2(tf + r) = 339.9 - 2(31.4 + 15.2) = 246.7 mmt = tw = 23.0 mmε = (235/fy)^0.5 = (235/355)^0.5 = 0.814c/t = 246.7/23.0 = 10.7Limiting c/t for compression parts:Class 1 limit: 33ε = 26.9Class 2 limit: 38ε = 30.9Class 3 limit: 42ε = 34.210.7 < 26.9, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p792] 2.2 Flange subject to compression

[p793] c = (b - tw - 2r)/2 = (318.4 - 23.0 - 2*15.2)/2 = 132.5 mmt = tf = 31.4 mmc/t = 132.5/31.4 = 4.2Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 7.3Class 2 limit: 10ε = 8.1Class 3 limit: 14ε = 11.44.2 < 7.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p794] 2.3 Cross-section classification

[p795] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p796] 3. Cross-Section Compression Resistance

[p797] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p798] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 25300 mm2[Ref: BS EN 10365:2017, UKC 305 x 305 x 198]fy = 355 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 25300*355/1.0 = 8982 kNNEd = 6000 kNNEd/Nc,Rd = 6000/8982 = 0.67 < 1.0

[p799] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p800] 4. Flexural Buckling

[p801] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p802] 4.1 Buckling curve selection

[p803] For hot-rolled I-section, buckling about major axis (y-y):h/b = 339.9/318.4 = 1.07 < 1.2tf = 31.4 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p804] 4.2 Flexural buckling resistance about y-y axis

[p805] Buckling length Lcr,y = 8.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 543.4x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 198]Ncr,y = π^2*210000*543.4x10^6/8000^2 = 17684 kNλ_y = (25300*355/17684)^0.5 = 0.669From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.669 - 0.2) + 0.669^2] = 0.790χ = min(1/[0.790 + (0.790^2 - 0.669^2)^0.5], 1.0) = 0.843Nby,Rd = 0.843*25300*355/1.0 = 7572 kN > NEd = 6000 kN

[p806] 4.3 Flexural buckling resistance about z-z axis

[p807] Buckling length Lcr,z = 0.7*8.0 = 5.6 m[Ref: BS EN 1993-1-1:2005+A1:2014, Table G.2]Ncr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 226.4x10^6 mm4[Ref: BS EN 10365:2017, UKC 305 x 305 x 198]Ncr,z = π^2*210000*226.4x10^6/5600^2 = 14890 kNλ_z = (25300*355/14890)^0.5 = 0.729From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.729 - 0.2) + 0.729^2] = 0.863χ = min(1/[0.863 + (0.863^2 - 0.729^2)^0.5], 1.0) = 0.797Nbz,Rd = 0.797*25300*355/1.0 = 7157 kN > NEd = 6000 kN

[p808] Therefore, the flexural buckling resistance is adequate.

[p809] 5. Torsional and Torsional-Flexural Buckling

[p810] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p811] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p812] UKC 305 x 305 x 198 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p813] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (7157 kN) is greater than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p814] 6. Governing Resistance

[p815] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p816] Compression resistance: Nc,Rd = 8982 kNFlexural buckling resistance (y-y): Nby,Rd = 7572 kNFlexural buckling resistance (z-z): Nbz,Rd = 7157 kNGoverning: Nbz,Rd = 7157 kNNEd = 6000 kNUtilization: NEd/Nbz,Rd = 6000/7157 = 0.84 < 1.0

[p817] Therefore, the 305 x 305 x 198 UKC in S355 steel is adequate to resist the design axial compressive force of 6000 kN, based on a buckling length of 8.0 m about the major axis and 5.6 m about the minor axis. The governing failure mode is flexural buckling about the minor (z-z) axis.

[p819] 题目20

[p820] 1. Section and Material Properties

[p821] Determine the section and material properties required for the verification.

[p822] For a 203 x 203 x 86 UKC in S275 steel:

[p823] Steel grade: S275

[p824] Section depth h = 222.2 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 86]

[p825] Section width b = 209.1 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 86]

[p826] Flange thickness tf = 20.5 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 86]

[p827] Web thickness tw = 12.7 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 86]

[p828] Root radius r = 10.2 mm [Ref: BS EN 10365:2017, UKC 203 x 203 x 86]

[p829] For S275 steel: - Yield strength fy = 275 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Ultimate tensile strength fu = 430 N/mm2 (t ≤ 40 mm) [Ref: BS EN 1993-1-1:2005+A1:2014, Table 3.1] - Modulus of elasticity E = 210000 N/mm2 [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)] - Shear modulus G = E/[2(1+ν)] = 210000/[2(1+0.3)] = 80769 N/mm2 (ν = 0.3) [Ref: BS EN 1993-1-1:2005+A1:2014, 3.2.6(1)]

[p830] The column is 4.0 m long, pin-ended about both principal axes, and has no intermediate restraint. The column is not part of a sway frame about either principal axis. The design axial load is 2800 kN and acts concentrically, with no applied bending moments or transverse shear forces.

[p831] 2. Cross-Section Classification

[p832] Classify the web and flanges under axial compression and determine the overall cross-section class.

[p833] 2.1 Web subject to compression

[p834] c = h - 2(tf + r) = 222.2 - 2(20.5 + 10.2) = 160.8 mmt = tw = 12.7 mmε = (235/fy)^0.5 = (235/275)^0.5 = 0.924c/t = 160.8/12.7 = 12.7Limiting c/t for compression parts:Class 1 limit: 33ε = 30.5Class 2 limit: 38ε = 35.1Class 3 limit: 42ε = 38.812.7 < 30.5, so the web is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p835] 2.2 Flange subject to compression

[p836] c = (b - tw - 2r)/2 = (209.1 - 12.7 - 2*10.2)/2 = 88.0 mmt = tf = 20.5 mmc/t = 88.0/20.5 = 4.3Limiting c/t for outstand flanges in compression:Class 1 limit: 9ε = 8.3Class 2 limit: 10ε = 9.2Class 3 limit: 14ε = 12.94.3 < 8.3, so the flange is Class 1 under pure compression.[Ref: BS EN 1993-1-1:2005+A1:2014, Table 5.2]

[p837] 2.3 Cross-section classification

[p838] Both web and flange are Class 1, so the overall cross-section is Class 1.

[p839] 3. Cross-Section Compression Resistance

[p840] Determine the cross-section compression resistance and assess adequacy for the stated axial load.

[p841] For Class 1, 2 or 3 cross-sections:Nc,Rd = A*fy/γM0[Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(2)]A = 11000 mm2[Ref: BS EN 10365:2017, UKC 203 x 203 x 86]fy = 275 N/mm2γM0 = 1.0[Ref: BS EN 1993-1-1:2005+A1:2014, NA.2.15]Nc,Rd = 11000*275/1.0 = 3025 kNNEd = 2800 kNNEd/Nc,Rd = 2800/3025 = 0.93 < 1.0

[p842] Therefore, the cross-section compression resistance is adequate. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.2.4(1)]

[p843] 4. Flexural Buckling

[p844] Determine the flexural buckling resistance about each principal axis and assess adequacy.

[p845] 4.1 Buckling curve selection

[p846] For hot-rolled I-section, buckling about major axis (y-y):h/b = 222.2/209.1 = 1.06 < 1.2tf = 20.5 mm < 40 mm-> Buckling curve a[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]For hot-rolled I-section, buckling about minor axis (z-z):-> Buckling curve b[Ref: BS EN 1993-1-1:2005+A1:2014, Table 6.2]

[p847] 4.2 Flexural buckling resistance about y-y axis

[p848] Buckling length Lcr,y = 4.0 mBuckling resistance:Nb,Rd = χ*A*fy/γM1[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.1(3)]Φ = 0.5*[1 + α*(λ_y - 0.2) + λ_y^2]χ = min(1/[Φ + (Φ^2 - λ_y^2)^0.5], 1.0)[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]where:λ_y = (A*fy/Ncr,y)^0.5α = imperfection factor for relevant buckling curveNcr,y = π^2*E*I_y/Lcr,y^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_y = 59.7x10^6 mm4[Ref: BS EN 10365:2017, UKC 203 x 203 x 86]Ncr,y = π^2*210000*59.7x10^6/4000^2 = 7709 kNλ_y = (11000*275/7709)^0.5 = 0.598From buckling curve a:α = 0.21[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.21*(0.598 - 0.2) + 0.598^2] = 0.727χ = min(1/[0.727 + (0.727^2 - 0.598^2)^0.5], 1.0) = 0.894Nby,Rd = 0.894*11000*275/1.0 = 2704 kN < NEd = 2800 kN

[p849] 4.3 Flexural buckling resistance about z-z axis

[p850] Buckling length Lcr,z = 4.0 mNcr,z = π^2*E*I_z/Lcr,z^2[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.3(1)]I_z = 24.8x10^6 mm4[Ref: BS EN 10365:2017, UKC 203 x 203 x 86]Ncr,z = π^2*210000*24.8x10^6/4000^2 = 3202 kNλ_z = (11000*275/3202)^0.5 = 0.964From buckling curve b:α = 0.34[Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.2(1)]Φ = 0.5*[1 + 0.34*(0.964 - 0.2) + 0.964^2] = 1.161χ = min(1/[1.161 + (1.161^2 - 0.964^2)^0.5], 1.0) = 0.602Nbz,Rd = 0.602*11000*275/1.0 = 1821 kN < NEd = 2800 kN

[p851] Therefore, the flexural buckling resistance is inadequate.

[p852] 5. Torsional and Torsional-Flexural Buckling

[p853] Assess the applicability of torsional and torsional-flexural buckling for the specified section. Determine the applicable resistance and assess adequacy, explaining any equivalence between modes.

[p854] For doubly symmetric I-sections, torsional and torsional-flexural buckling need not be considered. [Ref: BS EN 1993-1-1:2005+A1:2014, 6.3.1.4(1)]

[p855] UKC 203 x 203 x 86 is a doubly symmetric I-section. Therefore, torsional and torsional-flexural buckling are not applicable.

[p856] Flexural buckling about the z-z axis is the governing mode, as Nbz,Rd < Nby,Rd. The minimum flexural buckling resistance (1821 kN) is less than the torsional and torsional-flexural buckling resistances for this section, were they to apply. Therefore, flexural buckling about z-z is the limiting case.

[p857] 6. Governing Resistance

[p858] Compare the applicable resistances, identify the governing mode and provide the final verification conclusion.

[p859] Compression resistance: Nc,Rd = 3025 kNFlexural buckling resistance (y-y): Nby,Rd = 2704 kNFlexural buckling resistance (z-z): Nbz,Rd = 1821 kNGoverning: Nbz,Rd = 1821 kNNEd = 2800 kNUtilization: NEd/Nbz,Rd = 2800/1821 = 1.54 > 1.0

[p860] Therefore, the 203 x 203 x 86 UKC in S275 steel is inadequate to resist the design axial compressive force of 2800 kN, based on a buckling length of 4.0 m in both principal directions. The governing failure mode is flexural buckling about the minor (z-z) axis.


Table 1


题号 | 截面 | 钢材 | 长度 | NEd (kN) | 控制承载力 (kN) | 利用率 | 结论

1 | 305x305x118 UKC | S355 | 5.0 m | 3200 | 4304 | 0.74 | Adequate

2 | 406x178x74 UKB | S275 | 7.5 m | 2000 | 598 | 3.34 | Inadequate

3 | 254x254x107 UKC | S355 | 6.0 m | 2800 | 4213 | 0.66 | Adequate

4 | 203x203x46 UKC | S275 | 4.0 m | 1500 | 899 | 1.67 | Inadequate

5 | 356x368x153 UKB | S355 | 8.0 m | 4000 | 3383 | 1.18 | Inadequate

6 | 406x178x60 UKB | S275 | 7.0 m | 1800 | 316 | 5.70 | Inadequate

7 | 305x305x97 UKC | S355 | 5.5 m | 3600 | 3763 | 0.96 | Adequate

8 | 254x254x89 UKC | S275 | 4.5 m | 2200 | 2312 | 0.95 | Adequate

9 | 356x368x129 UKB | S355 | 9.0 m | 4500 | 2008 | 2.24 | Inadequate

10 | 305x305x137 UKC | S275 | 6.5 m | 3300 | 3100 | 1.06 | Inadequate

11 | 406x178x67 UKB | S355 | 8.5 m | 2500 | 591 | 4.23 | Inadequate

12 | 305x305x158 UKC | S275 | 7.0 m | 3800 | 3450 | 1.10 | Inadequate

13 | 356x368x177 UKB | S355 | 10.0 m | 5000 | 2754 | 1.82 | Inadequate

14 | 254x254x73 UKC | S275 | 5.0 m | 2600 | 1569 | 1.66 | Inadequate

15 | 203x203x60 UKC | S355 | 3.5 m | 1800 | 2156 | 0.83 | Adequate

16 | 406x178x54 UKB | S275 | 9.0 m | 1500 | 176 | 8.52 | Inadequate

17 | 356x368x202 UKB | S355 | 11.0 m | 5500 | 2920 | 1.88 | Inadequate

18 | 254x254x132 UKC | S275 | 7.5 m | 4200 | 2166 | 1.94 | Inadequate

19 | 305x305x198 UKC | S355 | 8.0 m | 6000 | 7157 | 0.84 | Adequate

20 | 203x203x86 UKC | S275 | 4.0 m | 2800 | 1821 | 1.54 | Inadequate