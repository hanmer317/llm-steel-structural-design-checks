[p1] 89 Problem Responses and Numbering Map

[p2] The 89 cases follow the original problem document order. Each case shows its sequential number and original Cxxx ID. The table also records the corresponding Question 1–55 number in the supplementary response file.

[p3] Numbering map

[p4] 1  C001

[p5] Original problem summary

[p6] Calculate the design buckling resistance moment for a beam with end restraint to the bottom flange only, considering the effect of destabilizing load. The beam is subject to a central point load and is supported at either end on masonry walls spaced 7 m apart. Two cases are considered:

[p7] Response source

[p8] Earlier supplementary response C001.

[p9] Compiled response

[p10] Problem Summary:

[p11] Design the buckling resistance moment for a simply supported beam subject to a central point load, considering destabilizing load effects, for two load cases:

[p12] Load suspended from bottom flange

[p13] Load applied at top flange level

[p14] Beam is laterally restrained at supports only by bottom flange. Beam size is 305x165x46 UKB, grade S275, with a 7m span. Design load is 55 kN.

[p15] References:

[p16] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p17] • SCI Publication P3601, Stability of Steel Beams and Columns

[p18] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p19] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p20] Verification Route:

[p21] Determine cross-section classification

[p22] Check shear buckling of the web is not a concern

[p23] Calculate elastic critical moment for lateral-torsional buckling (LTB)

[p24] Determine LTB slenderness and χLT reduction factor

[p25] Calculate design buckling resistance moment Mb,Rd

[p26] Calculation:

[p27] Cross-section classification (EN 1993-1-1, Table 5.2)

[p28] • Web: c/t = 259 / 6.6 = 39.2 < 72ε = 72 (S275 steel, ε = 1.0)

[p29] • Flange: c/t = 63.8 / 9.7 = 6.6 < 9ε = 9

[p30] Therefore, section is Class 1.

[p31] Shear buckling of the web (EN 1993-1-5)

[p32] hw/tw = 259/6.6 = 39.2

[p33] 72ε/η = 72 x 1.0 / 1.2 = 60 > 39.2, so shear buckling not a concern.

[p34] Critical moment for LTB, Mcr (SCI P360)

[p35] Assume ends restrained against torsion, but free to warp.

[p36] Destabilizing load modification factor, κ:

[p37] • Case 1 (load on bottom flange): κ = 1.0

[p38] • Case 2 (load on top flange): κ = 0.91 (Table 7, zg/h = 0.26)

[p39] C1 factor for moment gradient:

[p40] C1 = 1.35 for point load at midspan

[p41] Mcr = C1 x (π2EIz/L2) x [√(κIw/Iz + L2GIt/π2EIz) + (C2zg/kz)2] - C2zg/kz

[p42] Where:

[p43] E = 210000 N/mm2

[p44] G = 81000 N/mm2

[p45] L = 7000 mm

[p46] Iz = 791 cm4

[p47] It = 11 cm4

[p48] Iw = 36873 cm6

[p49] zg = 81 mm

[p50] kz = 1.0

[p51] Mcr,1 (bottom flange load) = 82.3 kNm

[p52] Mcr,2 (top flange load) = 74.7 kNm

[p53] Non-dimensional slenderness λLT (EN 1993-1-1, §6.3.2.2)

[p54] λLT = √(Wpl,y fy / Mcr)

[p55] Where:

[p56] Wpl,y = 533 cm3

[p57] λLT,1 = 0.81

[p58] λLT,2 = 0.85

[p59] χLT reduction factor (EN 1993-1-1, §6.3.2.3)

[p60] αLT = 0.21 (welded I-section, Table 6.3)

[p61] ΦLT = 0.5[1 + αLT(λLT - 0.2) + λLT2]

[p62] χLT = 1 / [ΦLT + √(ΦLT2 - λLT2)] ≤ 1.0

[p63] χLT,1 = 0.85

[p64] χLT,2 = 0.81

[p65] Design buckling resistance moment Mb,Rd (EN 1993-1-1, §6.3.2.1)

[p66] Mb,Rd = χLT Wpl,y fy / γM1

[p67] Where:

[p68] fy = 275 N/mm2

[p69] γM1 = 1.0

[p70] Mb,Rd,1 = 0.85 x 5330 x 275 / 1.0 = 124.6 kNm

[p71] Mb,Rd,2 = 0.81 x 5330 x 275 / 1.0 = 118.8 kNm

[p72] Conclusions:

[p73] For Case 1 with the load suspended from the bottom flange, the design buckling resistance moment of the 305x165x46 UKB beam is 124.6 kNm.

[p74] For Case 2 with the load applied at the top flange level, the design buckling resistance moment is 118.8 kNm.

[p75] The beam has sufficient bending resistance for the 55 kN central point load in both cases, considering lateral-torsional buckling.

[p76] 2  C013

[p77] Original problem summary

[p78] Verify the adequacy of a 203 × 203 × 46 UKC in S275 steel shown in Figure 1.1 to resist combined bending and compression.

[p79] Response source

[p80] Earlier supplementary response C013.

[p81] Compiled response

[p82] Problem Summary:

[p83] Check the adequacy of a 203x203x46 UKC in S275 steel to resist combined compression, major axis bending and minor axis bending:

[p84] • Member length = 5000 mm

[p85] • NEd = 590 kN

[p86] • My,Ed = 30 kNm, varying linearly from 0 to 30 kNm

[p87] • Mz,Ed = 1 kNm, varying linearly from 0 to 1 kNm

[p88] • Buckling lengths: Ly,cr = Lz,cr = 5000 mm

[p89] References:

[p90] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p91] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p92] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p93] Verification Route:

[p94] Classify the cross-section

[p95] Check resistance of cross-section (N+My+Mz)

[p96] Check member buckling resistance (N+My+Mz)

[p97] Calculation:

[p98] Classify cross-section (EN 1993-1-1, Table 5.2)

[p99] Web:

[p100] c = 159 mm, t = 7.3 mm, ε = 1.0

[p101] c/t = 21.8 < 33ε = 33, so Class 1

[p102] Flange:

[p103] c = 64.8 mm, t = 11 mm

[p104] c/t = 5.9 < 9ε = 9, so Class 1

[p105] Overall Class 1 cross-section.

[p106] Resistance of cross-section (EN 1993-1-1, §6.2)

[p107] Compression resistance:

[p108] Nc,Rd = A fy / γM0 = 5380 x 275 / 1.0 = 1479 kN

[p109] Bending resistance:

[p110] Mel,y,Rd = Wpl,y fy / γM0 = 522 x 275 / 1.0 = 144 kNm

[p111] Mel,z,Rd = Wpl,z fy / γM0 = 154 x 275 / 1.0 = 42.3 kNm

[p112] Interaction (EN 1993-1-1 Eq 6.41, 6.42):

[p113] NEd / NRd + My,Ed / MN,y,Rd + Mz,Ed / MN,z,Rd ≤ 1

[p114] αh,y = 1 - βMh,y NEd / NRd

[p115] = 1 - 1.66 x 590 / 1479 = 0.34 < 1-0.5=0.5

[p116] MN,y,Rd = Mel,y,Rd = 144 kNm

[p117] 590/1479 + 30/144 + 1/42.3 = 0.40+0.21+0.02 = 0.63 < 1.0 - OK

[p118] Member buckling resistance (EN 1993-1-1, §6.3)

[p119] Flexural buckling:

[p120] i = √(I/A), λ = L/i, λ1 = 93.9 ε, λ = λ/λ1

[p121] iy = 59.1mm, λy = 84.6, λy = 0.90

[p122] iz = 39.2mm, λz = 127, λz = 1.36

[p123] y-y: curve b, α = 0.34 (Table 6.2), φ = 0.5[1+α(λ-0.2)+λ2] = 1.01

[p124] χy = 1 / [φ + √(φ2-λ2)] = 0.67

[p125] z-z: curve c, α = 0.49, φ = 1.64, χz = 0.38

[p126] Nb,y,Rd = χy A fy / γM1 = 0.67 x 5380 x 275 / 1.0 = 991 kN

[p127] Nb,z,Rd = χz A fy / γM1 = 0.38 x 5380 x 275 / 1.0 = 562 kN

[p128] Lateral-torsional buckling (LTB):

[p129] Non-dimensional slenderness λLT = √(Wy fy/Mcr)

[p130] Mcr = πbr√(EIzGIt)/(L√γ) [Eq. F.2, Annex F]

[p131] br = 1, γ =1 (uniform moment), It = 6.98 cm4

[p132] Mcr = π x 1 x √(210000x1710x81000x6.98) / (5000√1) = 49.8 kNm

[p133] λLT = √(522x275/49800) = 1.67 > 0.4, so consider LTB

[p134] Buckling curve c, αLT = 0.49 (Table 6.5)

[p135] φLT = 0.5[1+αLT(λLT-0.2)+λLT2] = 2.14

[p136] χLT = 1 / [φLT + √(φLT2-λLT2)] = 0.28

[p137] Mb,Rd = χLT Wy fy / γM1 = 0.28 x 522 x 275 / 1.0 = 40.3 kNm

[p138] Interaction (EN 1993-1-1, Eq 6.61, 6.62)

[p139] kyy = Cmy (1 + (λy - 0.2) NEd/χy NRk/γM1)

[p140] = 0.9 (1 + (0.90 - 0.2) 590/0.67x1479/1.0) = 1.16

[p141] kzy = 0.6kyy = 0.6 x 1.16 = 0.70

[p142] NEd/(χy NRk/γM1) + kyy My,Ed / (χLT My,Rk/γM1) + kzy Mz,Ed/(Mz,Rk/γM1) ≤ 1

[p143] 590/(0.67x1479/1) + 1.16x30/(0.28x144/1) + 0.70x1/(42.3/1)

[p144] = 0.60 + 0.86 + 0.02 = 1.48 > 1.0 - FAIL

[p145] kzy = 1 - 0.1λz/(Cmy - 0.25) NEd/χz NRk/γM1) ≥ (1-0.1/Cmy NEd/χz NRk/γM1)

[p146] = 1 - 0.1x1.36/(0.9-0.25) 590/(0.38x1479/1) ≥ (1-0.1/0.9 x 590/(0.38x1479/1))

[p147] = 0.86 ≥ 0.74, so kzy = 0.86

[p148] kzz = 0.6kzy = 0.52

[p149] NEd/(χz NRk/γM1) + kzy My,Ed / (χLT My,Rk/γM1) + kzz Mz,Ed/(Mz,Rk/γM1) ≤ 1

[p150] 590/(0.38x1479/1) + 0.86x30/(0.28x144/1) + 0.52x1/(42.3/1)

[p151] = 1.05 + 0.64 + 0.01 = 1.70 > 1.0 - FAIL

[p152] Conclusions:

[p153] The 203x203x46 UKC does not have adequate resistance for the applied axial force and bending moments when member instability effects are considered.

[p154] Both the major axis and minor axis interaction equations exceed unity.

[p155] A larger section is needed to resist the applied forces. Alternatively, the buckling lengths could be reduced if additional member restraints can be provided.

[p156] 3  C014

[p157] Original problem summary

[p158] The beam shown in Figure 1.1 is subject to compression force and a concentrated load at its mid-span. The beam is restrained against lateral movement and torsion by the secondary beam connected at its mid-span, but is otherwise unrestrained. The beam is assumed to be pinned at its ends in both the major and minor axes. Verify the adequacy of a 457 × 191 × 67 UKB in S355 steel.

[p159] Response source

[p160] Earlier supplementary response C014.

[p161] Compiled response

[p162] Problem Summary:

[p163] Verify the adequacy of a 457x191x67 UKB in S355 steel as a 6m long beam-column. Conditions:

[p164] • Restrained against lateral movement and torsion at mid-span only by a secondary beam

[p165] • Pinned at both ends in major and minor axes

[p166] • Design loads:

[p167] o Concentrated load Fd,1 = 92 kN at mid-span

[p168] o UDL Fd,2 = 1.8 kN/m over 6m span

[p169] o Compression force NEd = 1100 kN

[p170] References:

[p171] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p172] • SCI Publication P3601, Stability of Steel Beams and Columns

[p173] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p174] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p175] Verification Route:

[p176] Determine cross-section classification

[p177] Calculate design forces (NEd, My,Ed, VEd)

[p178] Check cross-section resistance for N+My

[p179] Check member buckling resistance for N+My

[p180] Check shear resistance

[p181] Calculation:

[p182] Cross-section classification (EN 1993-1-1, Table 5.2)

[p183] Web: c/tw = 381/8.5 = 44.

[p184] 8 < 72ε = 72 (S355 steel, ε=0.81), so Class 1

[p185] Flange: c/tf = 81.1/10.9 = 7.4 < 9ε = 7.3, so Class 1

[p186] Overall Class 1 cross-section.

[p187] Design forces

[p188] Bending moment at mid-span:

[p189] My,Ed = Fd,1 L/4 + Fd,2 L2/8 = 92 x 6/4 + 1.8 x 62/8 = 150 kNm

[p190] Shear force at support:

[p191] VEd = Fd,1/2 + Fd,2 L/2 = 92/2 + 1.8 x 6/2 = 51.4 kN

[p192] Axial compression force:

[p193] NEd = 1100 kN (given)

[p194] Cross-section resistance (EN 1993-1-1, §6.2)

[p195] Axial resistance:

[p196] NRd = A fy / γM0 = 8110 x 355 / 1.0 = 2879 kN

[p197] Bending resistance:

[p198] Mel,y,Rd = Wpl,y fy / γM0 = 1470 x 355 / 1.0 = 522 kNm

[p199] Interaction (EN 1993-1-1, Eq 6.41):

[p200] NEd/NRd + My,Ed/MN,y,Rd ≤ 1

[p201] MN,y,Rd = Mel,y,Rd = 522 kNm (no reduction for Class 1)

[p202] 1100/2879 + 150/522 = 0.38 + 0.29 = 0.67 < 1.0 - OK

[p203] Member buckling resistance (EN 1993-1-1, §6.3)

[p204] Buckling lengths:

[p205] Ly = Lz = 6000 mm (pinned-pinned)

[p206] LLT = 3000 mm (lateral restraint at mid-span)

[p207] Non-dimensional slenderness:

[p208] λy = 56.3, λy = 0.69 (buckling curve b, α = 0.34)

[p209] λz = 141, λz = 1.73 (buckling curve c, α = 0.49)

[p210] λLT = √(Wy fy / Mcr) = 0.68 (buckling curve b, αLT = 0.34)

[p211] Reduction factors:

[p212] χy = 0.84, χz = 0.24, χLT = 0.84

[p213] Axial buckling resistance:

[p214] Nb,y,Rd = χy A fy / γM1 = 0.84 x 8110 x 355 / 1.0 = 2420 kN

[p215] Nb,z,Rd = χz A fy / γM1 = 0.24 x 8110 x 355 / 1.0 = 691 kN

[p216] LTB resistance:

[p217] Mb,Rd = χLT Wy fy / γM1 = 0.84 x 1470 x 355 / 1.0 = 438 kNm

[p218] Interaction (EN 1993-1-1, Eq 6.61):

[p219] NEd/Nb,y,Rd + ky My,Ed/Mb,Rd ≤ 1

[p220] kyy = 1.08 (Annex B, Table B.1)

[p221] 1100/2420 + 1.08 x 150/438 = 0.45 + 0.37 = 0.82 < 1.0 - OK

[p222] Shear resistance (EN 1993-1-1, §6.2.6)

[p223] Vpl,Rd = Av (fy/√3) / γM0 = 3642 x (355/√3) / 1.0 = 746 kN

[p224] VEd / Vpl,Rd = 51.4 / 746 = 0.07 < 0.5, so can neglect M-V interaction.

[p225] Conclusions:

[p226] The 457x191x67 UKB has sufficient cross-section resistance for the applied axial compression and bending moment.

[p227] The member also has adequate buckling resistance when considering lateral-torsional buckling about the major axis and flexural buckling about both axes.

[p228] The applied shear force is well below 50% of the plastic shear resistance, so moment-shear interaction can be neglected.

[p229] Therefore, the 457x191x67 UKB is adequate for the given loading and restraint conditions.

[p230] 4  C022

[p231] Original problem summary

[p232] Check the following beam to column connection for the tying force shown.

[p233] Response source

[p234] Earlier supplementary response C022.

[p235] Compiled response

[p236] Problem Summary:

[p237] Check a beam-column fin plate connection for a 175 kN design tying force along the beam axis. Key details:

[p238] • 406x178x74 UKB S275 beam connected to 305x305x137 UKC S275 column web

[p239] • 100x10 S275 fin plate with 4 M20 Gr 8.8 bolts in a vertical line

[p240] • 8 mm fillet welds connecting fin plate to column web

[p241] • Tying force acts away from column, putting bolts in tension

[p242] • 40 mm distance from bolt line to beam end

[p243] References:

[p244] • SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3

[p245] • EN 1993-1-8:2005, Design of steel structures - Design of joints

[p246] • NA to BS EN 1993-1-8:2005 UK National Annex to Eurocode 3

[p247] • BS EN ISO 4014:2011, Hexagon head bolts. Product grades A and B.

[p248] Verification Route:

[p249] Check fin plate block tearing

[p250] Check bolts in tension

[p251] Check beam web block tearing

[p252] Check fillet welds

[p253] Calculation:

[p254] Fin plate block tearing (SCI P358, 5.1.2)

[p255] Shear area Avc = tp(e1 + p2 - 0.5d0)

[p256] = 10x(40 + 140 - 0.5x22) = 1690 mm2

[p257] Tension area Ant = tp(e2 - 0.5d0)

[p258] = 10x(50 - 0.5x22) = 390 mm2

[p259] Veff,1,Rd = 0.5fuAvt/γM2 + (1/√3)fyAnt/γM0

[p260] = 0.5x410x1690/1.25 + (1/√3)x275x390/1.0

[p261] = 276.9 + 61.9 = 338.8 kN > 175 kN OK

[p262] Bolts in tension (SCI P358, Table 4.1)

[p263] Ft,Rd = k2fubAs/γM2 = 0.9x800x245/1.25 = 141.1 kN/bolt

[p264] Ft,Ed = 175/4 = 43.8 kN < 141.1 kN OK

[p265] Beam web block tearing (SCI P358, 5.1.2)

[p266] Shear area Avc = twb(2e2 + p2 - 1.5d0)

[p267] = 8.8x(2x40 + 140 - 1.5x22) = 1628 mm2

[p268] Tension area Ant = twb(e1 - 0.5d0)

[p269] = 8.8x(40 - 0.5x22) = 264 mm2

[p270] Veff,1,Rd = 0.5fuAvt/γM2 + (1/√3)fyAnt/γM0

[p271] = 0.5x410x1628/1.25 + (1/√3)x275x264/1.0

[p272] = 266.6 + 41.9 = 308.5 kN > 175 kN OK

[p273] Fillet welds (SCI P358, 5.1.4)

[p274] Fw,Ed = 175/400 = 0.44 kN/mm

[p275] Fw,Rd = fvw.d aw / βw γM2

[p276] = 410/(√3x0.8x1.25)x8 = 2.37 kN/mm > 0.44 kN/mm OK

[p277] Where:

[p278] fvw.d = fu/√3 = 410/√3 = 237 N/mm2

[p279] aw = 8 mm, βw = 0.8 (Table 4.1)

[p280] Conclusions:

[p281] The fin plate has adequate block tearing resistance for the 175 kN tying force.

[p282] The M20 Gr 8.8 bolts have sufficient tension resistance.

[p283] The beam web also has adequate block tearing capacity.

[p284] The 8 mm fillet welds connecting the fin plate to the column web are adequate.

[p285] Therefore, the fin plate connection as detailed is capable of carrying the 175 kN design tying force.

[p286] 5  C024

[p287] Original problem summary

[p288] Check the following beam-to-CHS-column connection for the design forces shown. Assume that the tying force is equal to the end reaction. Check the connections independently for shear forces and tying forces.

[p289] Response source

[p290] Supplementary response Question 1. Intended original case C024.

[p291] Compiled response

[p292] Adopted design route: EN 1993-1-8 Section 3, Connections made with bolts, rivets or pins. Independent checks for shear and tying resistance.

[p293] Shear force check (per beam)

[p294]  kN (left) and  kN (right); 4 bolts (left) and 10 bolts (right) in shear; bolts M20 grade 8.8.

[p295] Bolt shear resistance per shear plane (Eq. 3.4):

[p296] , where  N/mm² (Table 3.1),  mm², 

[p297]  kN

[p298] Connection shear resistance:

[p299] Left:  kN  kN (OK)

[p300] Right:  kN  kN (OK)

[p301] Tying force check

[p302] Assume tying force . Bolt bearing resistance (Table 3.4):

[p304] where  N/mm² (S275), ,  (not exceeding ),  mm,  mm.

[p305]  kN

[p306] Tying resistance:

[p307] Left:  kN  kN (OK)

[p308] Right:  kN  kN (OK)

[p309] Fin plate welds (8 mm fillet welds, S275)

[p310] Directional method (4.5.3.2):  N/mm² (, Table 4.1)

[p311] Weld force per unit length:

[p312] Left:  N/mm

[p313] Right:  N/mm

[p314] Weld resistance:  N/mm;  for both (OK)

[p315] Conclusion: The connections on both sides have adequate shear, tying and weld resistance for the applied design forces according to EN 1993-1-8.

[p316] 6  C025

[p317] Original problem summary

[p318] Check the column splice for the following design forces.

[p319] Response source

[p320] Earlier related response C027.

[p321] Compiled response

[p322] Adopted design approach and assumptions

[p323] The non-bearing splice will be verified using the principles for splices in BS EN 1993-1-8 and the SCI Green Book.

[p324] Shear is assumed to be resisted by friction across the bearing surfaces, so no separate shear-resistance check is performed.

[p325] The lapped connections are treated as bearing-type with preloaded class 8.8 bolts.

[p326] Cover plates are assumed to act with the column elements being connected in resisting axial compression and bending.

[p327] Division plates are treated as transverse web stiffeners and verified for local buckling using BS EN 1993-1-5.

[p328] Flange cover plates are checked for bending between bolt rows based on the flange force.

[p329] Buckling checks consider the full splice length.

[p330] Partial factors

[p331]  for resistance of Class 1, 2 or 3 cross-sections per EN 1993-1-1 §6.1

[p332]  for resistance of members to instability per EN 1993-1-1 §6.1

[p333]  for resistance of bolted connections per EN 1993-1-8 §2.2

[p334]  for flange cover plate and angle cleat bending per SCI guidance

[p335]  for resistance of joints in hollow section lattice girders per EN 1993-1-8 §2.2

[p336]  for resistance of joints under serviceability loads per EN 1993-1-8 §2.2

[p337] Actions on splice

[p338]  (maximum design compression from C025)

[p339]  (maximum design moment from C025)

[p340] Compression resistance

[p341] Limiting width-to-thickness ratio for plate buckling:

[p342]  with  for S275 per EN 1993-1-1 Table 5.2

[p343] For web,  so Class 1 web

[p344] For flange,  so Class 1 flange

[p345] Splice is Class 1, so plastic resistance used

[p346] Gross area 

[p347] Design plastic resistance 

[p348]  so design compression OK

[p349] Bending resistance

[p350] Elastic section modulus of flanges 

[p351] Elastic section modulus of web 

[p352]  combined elastic modulus

[p353] Plastic section modulus 

[p354] Design moment resistance 

[p355]  so design bending OK

[p356] Bolt tension resistance

[p357] Compression carried by contact, only total force considered for bolts

[p358]  tensile stress area for M24

[p359]  per bolt per EN 1993-1-8 Table 3.4

[p360]  for the splice

[p361]  so tension OK

[p362] Bolt shear resistance

[p363] Shear assumed resisted by friction, no check

[p364] Flange cover plate bending

[p365] Flange force 

[p366] Flange cover plate bending span  between bolt rows

[p367] Elastic section modulus 

[p368] Plastic section modulus 

[p369] Flange cover plate bending moment 

[p370] Design moment resistance 

[p371]  so flange cover plate bending OK

[p372] Web stiffener buckling

[p373] Web stiffener clear depth 

[p374] Web stiffener thickness 

[p375]  so no buckling check needed per EN 1993-1-5 §9.2

[p376] Splice buckling

[p377] Splice clear length  between cover plates

[p378] Euler buckling load 

[p379] Relative slenderness 

[p380] For ,  per EN 1993-1-1 §6.3.1.2

[p381] Design buckling resistance 

[p382]  so splice buckling OK

[p383] Conclusion

[p384] The non-bearing column splice with 2x250x12x690 flange cover plates, 2x250x30x340 flange packs, 4x90x90x8 angle cleats, 2x150x8x350 web cover plates, 2x150x2x170 web packs, 25mm division plate, and 16no. M24 Gr 8.8 bolts is adequate to resist the applied design compression of 1767 kN and design moment of 15 kNm. The splice satisfies cross-section resistance, bolt resistance, buckling, and component bending checks. No shear resistance check was required as shear is assumed to be resisted by friction with the specified preloaded bolts.

[p385] 7  C026

[p386] Original problem summary

[p387] Check the column splice for the following design forces.

[p388] Response source

[p389] Earlier supplementary response C025.

[p390] Compiled response

[p391] Problem Summary:

[p392] Check a non-bearing column splice connecting 254x254x73 UKC (upper) to 305x305x118 UKC (lower), both S355, for:

[p393] • Permanent compression NEd,G = 760 kN

[p394] • Total compression NEd = 1630 kN

[p395] • Major axis moment My,Ed = 110 kNm

[p396] • Shear VEd = 60 kN

[p397] Net tension develops in flange cover plates.

[p398] Splice details:

[p399] • 2/250x12x525 flange cover plates, 2/250x30x240 flange packs

[p400] • 4/90x90x8 angle cleats 150 mm long

[p401] • 2/85x2x150 web packs

[p402] • 265x25x310 division plate

[p403] • M20 Gr 8.8 bolts, S275 fittings

[p404] Friction taken by bearing, shear resisted at contact surfaces.

[p405] References:

[p406] • EN 1993-1-8:2005, Design of steel structures - Design of joints

[p407] • BS EN 1090-2:2018, Execution of steel structures and aluminium structures

[p408] • NA to BS EN 1993-1-8:2005 UK National Annex to Eurocode 3

[p409] Verification Route:

[p410] Determine design tension in flange cover plates

[p411] Check flange plate tension resistance

[p412] Check flange plate block tearing

[p413] Check angle cleat bearing

[p414] Check column web bearing and buckling

[p415] Calculation:

[p416] Flange cover plate tension

[p417] Ft,pl,Ed = My,Ed/z + NEd/2 - 2Fc,fb,Rd

[p418] Where:

[p419] z = 164 mm, Fc,fb,Rd = 545 kN (from example 1)

[p420] Ft,pl,Ed = 110000/164 + 1630/2 - 2x545 = 140.2 kN

[p421] Flange plate tension resistance

[p422] Npl,Rd = Afy/γM0 = 2x250x12x275/1.0 = 1650 kN > 140.2 kN OK

[p423] Flange plate block tearing (EN 1993-1-8, Table 3.1)

[p424] Veff,1,Rd = 0.5fuAvt/γM2 + (1/√3)fyAnt/γM0

[p425] Avt = 2x(220x12) = 5280 mm2, Ant = 2x(130x12) = 3120 mm2

[p426] Veff,1,Rd = 0.5x410x5280/1.25 + (1/√3)x275x3120/1.0

[p427] = 866.9 + 495.1 = 1362 kN > 140.2 kN OK

[p428] Angle cleat bearing (Table 3.4)

[p429] Fb,Rd = kjtαbfudt/γM2

[p430] kj = 2.5, αb = 0.69, t = 8 mm

[p431] Fb,Rd = 2.5x0.69x410x20x8/1.25 = 89.8 kN/bolt

[p432] Fb,Ed = 1630/16 = 101.9 kN > 89.8 kN FAIL

[p433] Column web bearing & buckling (6.2.6.2, 6.1.7)

[p434] Fc,wc,Rd = ω kwc beff,c,wc twc fyc/γM0

[p435] ω = 0.9, kwc = 0.7

[p436] beff,c,wc = tsplice + 5(tfc + s) = 25 + 5(19.2+2) = 131 mm

[p437] fyc = 355 N/mm2, twc = 14.5 mm (upper), 10.8 mm (lower)

[p438] Fc,wc,Rd = 0.9x0.7x131x10.8x355/1.0 = 283.5 kN

[p439] λp = 0.932√(fyc/σcom,Ed) = 0.932√(355/12.5) = 4.94

[p440] beff,c,wc/twc = 131/10.8 = 12.1 > 4.94 Web buckling check needed

[p441] Conclusions:

[p442] The flange cover plates have sufficient tension and block tearing resistance for the 140.2 kN design tension.

[p443] However, the angle cleats do not have adequate bearing resistance for the compression

[p444] force.

[p445] The lower column web bearing resistance of 283.5 kN is also insufficient for the 1630 kN compression, and the web is susceptible to local buckling.

[p446] Therefore, the column splice as detailed is NOT adequate for the applied forces. Both the angle cleat bearing and the column web resistance are overstressed.

[p447] 8  C028

[p448] Original problem summary

[p449] Check the following connection for the design forces shown.

[p450] Response source

[p451] Earlier response C028.

[p452] Compiled response

[p453] Design checks required

[p454] Tensile resistance of bolts

[p455] Punching shear resistance of end plate

[p456] Bending resistance of end plate

[p457] Combined tension and shear on bolts

[p458] Bending resistance of beam web

[p459] Bending resistance of column web

[p460] Column web compression

[p461] Combined moment, shear and tension on column web panel

[p462] Partial factors

[p463]  for resistance of Class 1, 2 and 3 cross-sections per EN 1993-1-1 §6.1

[p464]  for resistance of bolted connections per EN 1993-1-8 §2.2

[p465]  for resistance of joints in lattice girders per EN 1993-1-8 §2.2

[p466] Bolt tensile resistance

[p467]  tensile stress area for M24 bolts

[p468]  per bolt per EN 1993-1-8 Table 3.4

[p469] Total tensile resistance of 6 bolts  applied tension, so OK

[p470] End plate punching shear

[p471]  end plate thickness

[p472]  mean of bolt hole and bolt diameters

[p473]  net area per EN 1993-1-8 Eq 6.4

[p474]  per bolt per EN 1993-1-8 Eq 6.3

[p475]  for 6 bolts  applied tension, so end plate punching shear OK

[p476] End plate bending

[p477]  bolt edge distance

[p478]  bolt pitch

[p479]  plastic moment for Mode 1 per EN 1993-1-8 Table 6.2

[p480]  effective length for Mode 1

[p481]  bolt row tensile resistance Mode 1

[p482]  plastic moment Mode 2

[p483] , but limited to 

[p484]  ductility effective length

[p485]  bolt row tension Mode 2

[p486]  bolt row tension Mode 3

[p487]  minimum bolt row tension

[p488] End plate moment 

[p489] End plate moment resistance 

[p490]  so end plate bending resistance exceeded.

[p491] Beam web resistance

[p492] Beam web assumed pinned to end plate, no bending check.

[p493] Column web tension

[p494] Elastic resistance  per EN 1993-1-8 Table 6.3

[p495] But limited to the flange tension 

[p496] Column web tension OK

[p497] Column web compression

[p498] With backing plates and :

[p499] Elastic resistance  per EN 1993-1-8 Table 6.3

[p500] Column web compression OK

[p501] Column web panel

[p502] Applied shear 

[p503] Column web panel shear resistance with stiffeners:

[p505] Column web panel moment resistance with stiffeners:

[p506]  from SCI lookup for 6.2.6.1

[p507] Interaction  so interaction OK

[p508] Conclusion

[p509] The bolted end plate connection with 6no. M24 Gr 8.8 bolts in S275 steel is inadequate to resist the applied tension of 800 kN. The end plate bending resistance is exceeded with a utilization ratio of 2.27. Strengthening measures such as a thicker end plate, closer bolt spacing, or more bolt rows are required.

[p510] All other checks are satisfied, including:

[p511] Bolt tensile resistance

[p512] End plate punching shear

[p513] Column web panel resistance in shear, compression and bending with the addition of web stiffeners

[p514] 9  C029

[p515] Original problem summary

[p516] Check the following connection for the design forces shown.

[p517] Response source

[p518] Earlier response C029.

[p519] Compiled response

[p520] Design checks required

[p521] Tensile resistance of bolts

[p522] Punching shear resistance of end plate

[p523] Bending resistance of end plate

[p524] Bending resistance of CHS beam

[p525] Bending resistance of CHS column

[p526] CHS column face plastification

[p527] CHS column face punching shear

[p528] Partial factors

[p529]  for resistance of Class 1, 2 and 3 cross-sections

[p530]  for resistance of bolted connections

[p531]  for resistance of joints in lattice girders

[p532] Bolt tensile

[p533] resistance

[p534]  tensile stress area for M24 bolts

[p535]  per bolt per EN 1993-1-8 Table 3.4

[p536] Total tensile resistance of 8 bolts  applied tension, so bolt tension OK

[p537] End plate punching shear

[p538]  end plate thickness

[p539]  mean of bolt hole and bolt diameters

[p540]  net area per EN 1993-1-8 Eq 6.4

[p541]  per bolt per EN 1993-1-8 Eq 6.3

[p542]  for 8 bolts  applied tension, so end plate punching shear OK

[p543] End plate bending

[p544] Simplified model assuming equal distribution of force to each bolt:

[p545] Tension per bolt 

[p546] Moment on end plate between bolts 

[p547] Plastic moment resistance 

[p548]  so end plate bending OK

[p549] CHS beam bending resistance

[p550]  elastic section modulus for 273x6.3 CHS

[p552] Moment due to axial force eccentricity 

[p553]  so CHS beam bending OK

[p554] CHS column resistance

[p555]  outer diameter of 273x6.3 CHS

[p556]  thickness of CHS

[p557]  cross-sectional area of CHS

[p558]  elastic section modulus

[p559] Column squash load 

[p560] Moment due to axial force eccentricity 

[p561] Moment resistance 

[p562] Interaction  so CHS column resistance OK

[p563] CHS column face plastification

[p564]  effective width of CHS face

[p565]  effective length of yield lines

[p566]  per EN 1993-1-8 Eq 7.4

[p567] Total column face plastification resistance 

[p568] Column face plastification OK

[p569] CHS column face punching shear

[p570]  mean of bolt hole and bolt diameters

[p571]  per bolt per EN 1993-1-8 Eq 7.5

[p572] Total punching shear resistance 

[p573] Column face punching shear OK

[p574] Conclusion

[p575] The end plate connection between the 273x6.3 CHS members using 8no. M24 Gr 8.8 bolts and 20mm thick S275 end plates is adequate to resist the applied tensile force of 750 kN. All component resistances are satisfied, including:

[p576] Bolt tension

[p577] End plate punching shear

[p578] End plate bending

[p579] CHS beam and column section resistance

[p580] CHS column face plastification and punching shear

[p581] The critical components are the CHS column section under combined axial tension and bending, with a utilization ratio of 0.51.

[p582] 10  C030

[p583] Original problem summary

[p584] Check the column base for the design forces shown.

[p585] Response source

[p586] Earlier response C030.

[p587] Compiled response

[p588] Design checks required

[p589] Concrete bearing resistance

[p590] Base plate bending resistance

[p591] Base plate shear resistance

[p592] Holding down bolt tension resistance

[p593] Anchorbolt shear resistance

[p594] Column-to-base-plate weld resistance

[p595] Partial factors

[p596]  for resistance of Class 1, 2 and 3 cross-sections

[p597]  for resistance of bolts

[p598]  for concrete

[p599] Concrete bearing

[p600]  effective bearing area per EN 1993-1-8 Eq 6.7

[p601]  per EN 1993-1-8 Eq 6.9/6.10

[p603]  so concrete bearing inadequate

[p604] Increase base plate size to 800x800mm.

[p605] Base plate bending

[p606] Base plate modelled as a cantilever fixed at the column face

[p607] Max moment 

[p608] Moment capacity 

[p609]  so plate bending OK

[p610] Base plate shear

[p611] Shear area 

[p612] Shear resistance 

[p613]  so plate shear OK

[p614] Holding down bolt tension

[p615] Factored reaction force  including prying

[p616] Tension per bolt 

[p617]  tensile stress area for M24

[p618]  per bolt

[p619]  so bolt tension inadequate

[p620] Increase bolt size to M36 () and recalculate:

[p621]  per M36 bolt

[p622]  so still inadequate

[p623] Increase to 8no. M36 bolts in a 1030x1030 base plate.

[p624] Anchorbolt shear

[p625] Conservatively assume shear taken by 2 bolts.

[p626]  per bolt

[p628]  per bolt

[p629]  so anchorbolt shear OK

[p630] Column-to-base-plate weld

[p631]  weld leg length

[p632]  effective area for 8mm fillet per EN 1993-1-8 Table 4.1

[p633]  total weld length

[p634]  per EN 1993-1-8 Eq 4.4

[p635]  from axial and shear

[p636]  so weld inadequate

[p637] Increase to 12mm weld () and recalculate:

[p639]  so still inadequate

[p640] Increase to 15mm weld () and recalculate:

[p642]  so 15mm weld still inadequate

[p643] Full-height 25mm thick web and flange stiffening plates required.

[p644] Conclusion

[p645] The original 600x600x50 S275 base plate with 4no. M24 Gr 8.8 holding down bolts is inadequate for the applied axial force of 4300 kN and shear of 100 kN on a 305x305x137 UKC S355 column. The following modifications are required:

[p646] Increase base plate to 1030x1030x50

[p647] Increase holding down bolts to 8no. M36 Gr 8.8

[p648] Add full-height 25mm thick web and flange stiffeners between base plate and column

[p649] The critical failure modes were:

[p650] Concrete bearing under base plate

[p651] Holding down bolt tension

[p652] Column-to-base-plate weld

[p653] With the specified modifications the connection is adequate for the applied design forces.

[p654] 11  C031

[p655] Original problem summary

[p656] Check the column base for the design forces shown.

[p657] Response source

[p658] Earlier response C031.

[p659] Compiled response

[p660] Design checks required

[p661] Column base plate bending

[p662] Base plate shear

[p663] Concrete bearing

[p664] Holding down bolt tension

[p665] Anchorbolt shear

[p666] Column-to-base-plate weld

[p667] Partial factors

[p668]  for resistance of Class 1, 2 and 3 cross-sections

[p669]  for resistance of bolts

[p670]  for concrete

[p671] Concrete bearing

[p672]  effective bearing area per EN 1993-1-8 Eq 6.7

[p673]  per EN 1993-1-8 Eq 6.9/6.10

[p675]  so concrete bearing inadequate

[p676] Increase base plate size to 1000x1000mm.

[p677] Base plate bending

[p678] Cantilever moment 

[p679] Moment capacity 

[p680]  so plate bending OK

[p681] Base plate shear

[p682] Shear area 

[p683] Shear resistance 

[p684]  so plate shear OK

[p685] Holding down bolt tension

[p686] Factored tension  including prying

[p687] Tension per bolt 

[p688]  tensile stress area for M36

[p689]  per bolt

[p690]  so bolt tension inadequate

[p691] Increase to 16no. M36 bolts in a 1350x1350 base plate.

[p692] Anchorbolt shear

[p693] Shear per bolt 

[p695]  per bolt

[p696]  so anchorbolt shear OK

[p697] Column-to-base-plate weld

[p698]  weld leg length

[p699]  effective area for 8mm fillet

[p700]  total weld length

[p701]  per EN 1993-1-8 Eq 4.4

[p702]  from axial and shear

[p703]  so weld grossly inadequate

[p704] Full-height 30mm thick web and flange stiffeners required.

[p705] Conclusion

[p706] The original 800x800x90 base plate with 4no. M36 Gr 8.8 holding down bolts is inadequate for the applied axial force of 9000 kN and shear of 115 kN on a 305x305x283 UKC S355 column. The following modifications are necessary:

[p707] Increase base plate to 1350x1350x90

[p708] Increase holding down bolts to 16no. M36 Gr 8.8

[p709] Add full-height 30mm thick web and flange stiffeners between base plate and column

[p710] The critical failure modes were:

[p711] Concrete bearing under base plate

[p712] Holding down bolt tension

[p713] Column-to-base-plate weld (grossly exceeded)

[p714] With the specified modifications the connection is adequate.

[p715] 12  C032

[p716] Original problem summary

[p717] Check the RHS column base for the design forces shown.

[p718] Response source

[p719] Earlier response C032.

[p720] Compiled response

[p721] Design checks required

[p722] Concrete bearing

[p723] Base plate bending

[p724] Base plate shear

[p725] Holding down bolt tension

[p726] Anchorbolt shear

[p727] RHS column-to-base-plate weld

[p728] Partial factors

[p729]  for resistance of Class 1, 2 and 3 cross-sections

[p730]  for resistance of bolts

[p731]  for concrete

[p732] Concrete bearing

[p733]  effective bearing area per EN 1993-1-8 Eq 6.7

[p734]  per EN 1993-1-8 Eq 6.9/6.10

[p736]  so concrete bearing OK

[p737] Base plate bending

[p738] Max moment 

[p739] Moment capacity 

[p740]  so plate bending exceeded

[p741] Increase plate thickness to 25mm.

[p742] Base plate shear

[p743] Shear area 

[p744] Shear resistance 

[p745]  so plate shear OK

[p746] Holding down bolt tension

[p747] Factored tension  including prying

[p748] Tension per bolt 

[p749]  tensile stress area for M20

[p750]  per bolt

[p751]  so bolt tension exceeded

[p752] Increase to 6no. M20 bolts.

[p753] Anchorbolt shear

[p754] Shear per bolt 

[p756]  per bolt

[p757]  so anchorbolt shear OK

[p758] Column-to-base-plate weld

[p759]  weld leg length

[p760]  effective area for 6mm fillet

[p761]  total weld length

[p763]  from axial and shear

[p764]  so weld inadequate

[p765] Increase to 10mm weld and recalculate:

[p766]  for 10mm fillet

[p768]  so 10mm weld still inadequate

[p769] Increase to 12mm weld () and recalculate:

[p771]  so 12mm weld still inadequate

[p772] Full-height 15mm thick side plates required along RHS column.

[p773] Conclusion

[p774] The original 400x300x20 S275 base plate with 4no. M20 Gr 8.8 holding down bolts is inadequate for the applied axial force of 900 kN and shear of 100 kN on a 200x100x10 RHS S355 column. The following modifications are required:

[p775] Increase base plate thickness to 25mm

[p776] Increase holding down bolts to 6no. M20 Gr 8.8

[p777] Add full-height 15mm thick side plates along the RHS column

[p778] The critical failure modes were:

[p779] Base plate bending

[p780] Holding down bolt tension

[p781] Column-to-base-plate weld

[p782] With the specified modifications the connection is adequate.

[p783] 13  C033

[p784] Original problem summary

[p785] Check the CHS column base for the design forces shown.

[p786] Response source

[p787] Earlier response C033.

[p788] Compiled response

[p789] Design checks required

[p790] Concrete bearing

[p791] Base plate bending

[p792] Base plate shear

[p793] Holding down bolt tension

[p794] Anchorbolt shear

[p795] CHS column-to-base-plate weld

[p796] Partial factors

[p797]  for resistance of Class 1, 2 and 3 cross-sections

[p798]  for resistance of bolts

[p799]  for concrete

[p800] Concrete bearing

[p801]  effective bearing area per EN 1993-1-8 Eq 6.7

[p802]  per EN 1993-1-8 Eq 6.9/6.10

[p804]  so concrete bearing OK

[p805] Base plate bending

[p806] Max moment 

[p807] Moment capacity 

[p808]  so plate bending slightly exceeded

[p809] Increase plate thickness to 22mm.

[p810] Base plate shear

[p811] Shear area 

[p812] Shear resistance 

[p813]  so plate shear OK

[p814] Holding down bolt tension

[p815] Factored tension  including prying

[p816] Tension per bolt 

[p817]  tensile stress area for M20

[p818]  per bolt

[p819]  so bolt tension exceeded

[p820] Increase to 8no. M20 bolts.

[p821] Anchorbolt shear

[p822] Shear per bolt 

[p824]  per bolt

[p825]  so anchorbolt shear OK

[p826] Column-to-base-plate weld

[p827]  weld leg length

[p828]  effective area for 6mm fillet

[p829]  total weld length

[p831]  from axial and shear

[p832] $F_{w,Ed}/F_{w,Rd}=1631/263=6.20

[p833] 1.0$ so weld inadequate

[p834] Increase to 10mm weld and recalculate:

[p835]  for 10mm fillet

[p837]  so 10mm weld still inadequate

[p838] Increase to 12mm weld () and recalculate:

[p840]  so 12mm weld still inadequate

[p841] Full-height 20mm thick external collar plates required around CHS column.

[p842] Conclusion

[p843] The original 400x400x20 S275 base plate with 4no. M20 Gr 8.8 holding down bolts is inadequate for the applied axial force of 1400 kN and shear of 100 kN on a 273x10 CHS S355 column. The following modifications are necessary:

[p844] Increase base plate thickness to 22mm

[p845] Increase holding down bolts to 8no. M20 Gr 8.8

[p846] Add full-height 20mm thick external collar plates around the CHS column

[p847] The critical failure modes were:

[p848] Base plate bending

[p849] Holding down bolt tension

[p850] Column-to-base-plate weld

[p851] With the specified modifications the connection is adequate.

[p852] 14  C050

[p853] Original problem summary

[p854] Verify the adequacy of a hot finished SHS in S355 steel to resist the compression and bending about both axes shown in Figure 1.1.

[p855] Response source

[p856] Earlier response C050.

[p857] Compiled response

[p858] Section classification

[p860] Outstand flange:  Class 1

[p861] Web:  Class 1

[p862] Therefore section is Class 1

[p863] Compression resistance

[p866] , so cross-section compression is OK

[p867] Bending resistance

[p870] , so bending about major axis is OK

[p871] , so bending about minor axis is OK

[p872] Buckling resistance

[p874] Minor axis:

[p877] Buckling curve ‘b’ for major-axis buckling, 

[p881] Major axis:

[p884] Buckling curve ‘b’ for minor-axis buckling, 

[p888] Buckling resistance 

[p889] Bending and axial force interaction

[p890] From Annex A, for Class 1 or 2 sections:

[p897] So 

[p898] Similarly 

[p899] Interaction:

[p900]  OK

[p901] Conclusion

[p902] The 150x150x6.3 SHS in S355 steel is adequate to resist the applied compression and biaxial bending forces:

[p903] Cross-section checks in compression and bending are OK

[p904] Flexural buckling about the minor axis is the critical buckling mode, with 

[p905] Interaction of compression and biaxial bending is satisfactory with a utilization of 0.94

[p906] The governing criterion is the axial compression, which has a utilization of  against minor-axis buckling.

[p907] 15  C051

[p908] Original problem summary

[p909] The top chord of the lattice girder shown in Figure 1.1 is laterally restrained at locations A, B and C. Verify the adequacy of a hot finished 150 × 150 × 5 SHS in S355 steel for this chord.

[p910] Response source

[p911] Earlier response C051.

[p912] Compiled response

[p913] Actions

[p914] Permanent action  (self-weight)

[p915] Variable action  (imposed load)

[p916] Total design load 

[p917] Design bending moment 

[p918] Design shear force 

[p919] Section classification

[p921] Web:  Class 2

[p922] Flange:  Class 1

[p923] Therefore section is Class 2

[p924] Bending resistance

[p925] Plastic section modulus 

[p927] , so bending resistance is OK

[p928] Shear resistance

[p929] Shear area 

[p931] , so shear resistance is OK

[p932] Lateral-torsional buckling

[p933] For an RHS, the lateral-torsional buckling resistance is greater than the bending resistance and does not need to be checked separately.

[p934] Serviceability

[p935] Deflection under unfactored imposed load:

[p937] Deflection limit 

[p938] , so deflection is acceptable

[p939] Conclusion

[p940] The 150x150x5 SHS in S355 steel is adequate for the given loading:

[p941] Bending moment  OK

[p942] Shear force  OK

[p943] Deflection  OK

[p944] The governing criterion is bending, which has a utilization of .

[p945] 16  C057

[p946] Original problem summary

[p947] Assess the building for susceptibility to sway instability (second-order effects).

[p948] Response source

[p949] Earlier related response C037.

[p950] Compiled response

[p951] Design checks

[p952] Braced frame assessment for sensitivity to second-order effects per EN 1993-1-1 §5.2.1(3)

[p953] Equivalent imperfection forces for frame analysis per EN 1993-1-1 §5.3.2(3)

[p954] Assessment for sensitivity to second-order effects

[p955] Per EN 1993-1-1 §5.2.1(3), second-order effects may be neglected if:

[p956]  for elastic analysis, or

[p957]  for plastic analysis,

[p958] where  is the elastic critical buckling load for global instability based on initial elastic stiffnesses, and  is the factor by which the design loading would have to be increased to cause elastic instability in a global sway mode, calculated using geometrical and material nonlinearities.

[p959] Conservatively adopt  and assess per the elastic criterion.

[p960] Elastic critical buckling load

[p962] where  is the number of braced bays,  is the in-plane second moment of area of one braced bay, and  is the frame width.

[p963] Design loading at ULS (leading variable action)

[p964] Characteristic wind force 

[p965]  partial factor for leading variable action

[p966] Design wind force 

[p967] Characteristic permanent load on roof 

[p968] Characteristic permanent load on floors 

[p969]  partial factor for permanent actions

[p970] Design permanent load 

[p971] Characteristic snow load on roof 

[p972]  combination factor for accompanying variable action

[p973] Design accompanying snow load 

[p974] Total design vertical load 

[p975] Design overturning moment 

[p976] where  is the total building height and  is the first floor height.

[p977] Notional horizontal forces for imperfections

[p978]  base value of initial sway imperfection per EN 1993-1-1 §5.3.2(3)

[p979]  equivalent horizontal force per EN 1993-1-1 Eq 5.6

[p980] Each braced bay attracts  via rigid diaphragm action

[p981] Assessment of second-order effects

[p982]  so second-order effects cannot be neglected per EN 1993-1-1 §5.2.1(3)

[p983] Conclusion

[p984] The braced frame is sensitive to second-order effects under the leading wind load case. Second-order effects must be accounted for in the global analysis, either by:

[p985] Performing a second-order elastic analysis based on initial elastic stiffnesses and the deformed geometry under the total design loading and equivalent imperfection forces; or

[p986] Amplifying the first-order elastic moments and forces from the initial undeformed geometry by the factor:

[p988] Equivalent horizontal forces of  per braced bay must be included to model the effects of initial sway imperfections.

[p989] 17  C059

[p990] Original problem summary

[p991] A crane beam spans 7.5 m without intermediate restraint. Verify the specified 533 × 210 UKB 101 section under two wheel loads 3 m apart acting at rail level 65 mm above the beam.

[p992] Response source

[p993] Earlier related response C058.

[p994] Compiled response

[p995] Actions

[p996] Self-weight:  (from beam end to point load)

[p997] Total factored load at midspan: 

[p998] UDL  (self-weight + crane rail)

[p999] Reactions:

[p1002] Bending moment

[p1004] Shear force

[p1005]  (left of load)

[p1006] Elastic shear resistance

[p1008] , so elastic shear OK

[p1009] Shear buckling

[p1010]  (conservative for S275 web from P363)

[p1014] , so shear buckling check not required per EN 1993-1-5 §5.1

[p1015] Bending resistance

[p1018] , so bending resistance OK

[p1019] Shear-moment interaction

[p1021] No reduction to bending resistance per EN 1993-1-1 §6.2.8

[p1022] Web bearing and buckling

[p1023]  (stiff bearing length under central load)

[p1024] , so buckling is a consideration

[p1028] So web is not susceptible to buckling per EN 1993-1-5 §6.1

[p1029] Effective web bearing length 

[p1034] , so web bearing/buckling OK

[p1035] Serviceability

[p1036] For a central point load:

[p1039] $_{max}=5.5 mm

[p1040] <_{lim}=15.0 mm$, so deflection is acceptable

[p1041] Conclusion

[p1042] The 610x229x101 UKB in S355 steel is adequate for the given crane loading case:

[p1043] Elastic shear force  OK

[p1044] Shear buckling check not required as 

[p1045] Bending moment  OK

[p1046] No shear-moment interaction as 

[p1047] Web bearing/buckling  OK

[p1048] Deflection  OK

[p1049] The most highly utilized limit state is bending, with . The beam has significant reserve capacity.

[p1050] 18  C061

[p1051] Original problem summary

[p1052] A 300 × 100 UKPFC acts as a lintel to support a 2 m high cavity wall. A 240 × 10 plate welded to the underside of the channel supports the outer leaf, but will not be considered to act compositely.

[p1053] Response source

[p1054] Earlier response C061.

[p1055] Compiled response

[p1056] Classification of cross-section

[p1057] Flange  Class 4

[p1058] Web  Class 4

[p1059] Therefore section is Class 4 slender

[p1060] Effective section properties

[p1061] Using equations from BS EN 1993-1-5:

[p1062] Buckling factor  for outstand flanges, 4.0 for internal webs

[p1063] Plate slenderness 

[p1064] For flange, 

[p1065] For web, 

[p1066] Reduction factor  but  for internal elements

[p1067]  so 

[p1068]  for web

[p1069] Effective width 

[p1070] Flange fully effective 

[p1071] Effective web 

[p1072] Effective section modulus  based on effective widths and thicknesses:

[p1073]  (from section tables)

[p1074] Shear area  (from section tables)

[p1075] Bending resistance

[p1077] Applied moment 

[p1078] , so bending resistance is OK

[p1079] Shear resistance

[p1082] , so shear resistance is OK

[p1083] Web bearing and buckling

[p1085] So web is susceptible to buckling per EN 1993-1-5 §6.1

[p1086] For unstiffened web  (conservative)

[p1087] Buckling coefficient 

[p1088] Buckling factor 

[p1089] Effective loaded length 

[p1091] , so web bearing/buckling is OK

[p1092] Serviceability

[p1093] For a udl and a midspan point load:

[p1097] Deflection limit 

[p1098] , so deflection is excessive

[p1099] Conclusion

[p1100] The 300x100x8 UKPFC lintel in S275 steel is adequate for bending, shear, and web bearing under the given wall loading:

[p1101] Bending moment  OK

[p1102] Shear force  OK

[p1103] Web bearing  OK

[p1104] However, the serviceability deflection of 19.1 mm exceeds the limit of 13.9 mm.

[p1105] To reduce the deflection, I recommend:

[p1106] Increasing the section size to a 400x100x10 UKPFC which has a stiffer  and a greater effective section modulus. This reduces  to 10.2 mm < 13.9 mm.

[p1107] Using a more efficient section like a SHS or RHS if the torsional loads allow. A 200x200x8 SHS has  and reduces  to 10.7 mm.

[p1108] Reducing the span by providing more bearing/support points under the beam.

[p1109] So while the 300x100x8 UKPFC works for strength, it needs to be stiffened to satisfy the serviceability limits.

[p1110] 19  C062

[p1111] Original problem summary

[p1112] A 300 × 100 × 8 rectangular hollow section is used as a lintel in a cavity wall, with a 240 × 10 plate attached below the section to support the outer leaf.

[p1113] Response source

[p1114] Earlier response C062.

[p1115] Compiled response

[p1116] Classification of cross-section

[p1117] Flange  Class 1

[p1118] Web  Class 2

[p1119] Therefore section is Class 2

[p1120] Bending resistance

[p1121] Plastic section modulus 

[p1123] Applied moment 

[p1124] , so bending resistance is OK

[p1125] Shear resistance

[p1126] Shear area 

[p1129] , so shear resistance is OK

[p1130] Web bearing and buckling

[p1131] Web slenderness 

[p1132] So web bearing is not a consideration per EN 1993-1-5 §6.2

[p1133] Serviceability

[p1134] For a udl and a midspan point load:

[p1138] Deflection limit 

[p1139] , so deflection is excessive

[p1140] Conclusion

[p1141] The 250x150x16 RHS lintel in S355 steel is adequate for bending, shear, and web bearing under the given wall loading:

[p1142] Bending moment  OK

[p1143] Shear force  OK

[p1144] Web bearing not critical as 

[p1145] However, the serviceability deflection of 23.5 mm exceeds the limit of 13.9 mm.

[p1146] To reduce the deflection, I recommend:

[p1147] Increasing the section size to a 300x200x16 RHS which has a stiffer  and reduces  to 12.9 mm < 13.9 mm.

[p1148] Using a more efficient section like a UKPFC if the torsional loads allow. A 400x100x16 UKPFC has  and reduces  to 11.6 mm.

[p1149] Reducing the span by providing more bearing/support points under the beam.

[p1150] So while the 250x150x16 RHS works for strength, it needs to be stiffened to satisfy the serviceability limits. The most efficient option is a larger RHS.

[p1151] 20  C063

[p1152] Original problem summary

[p1153] Verify the adequacy of the internal steelwork tension member and its connection.

[p1154] Response source

[p1155] Earlier related response C064.

[p1156] Compiled response

[p1157] Tension resistance of SHS

[p1160]  OK

[p1161] Tension resistance of plate

[p1164] Gross section yield 

[p1165] Tension resistance 

[p1166]  OK

[p1167] Bolt group tension resistance

[p1168] Tension per bolt 

[p1169]  (non-countersunk bolts)

[p1171]  so bolt group tension is at limit

[p1172] Bolt shear resistance

[p1173] No applied shear , so shear OK

[p1174] Bolt bearing resistance

[p1178]  OK

[p1179] Plate block tearing

[p1187]  so block tearing resistance exceeded

[p1188] Weld resistance

[p1189] Weld length 

[p1190] Throat thickness 

[p1191] Weld area 

[p1196]  so weld grossly inadequate

[p1197] Conclusion

[p1198] The original connection with 6no. M20 Gr 8.8 bolts, 8mm fillet welds and a 160x545x40 S355 plate is inadequate to transfer the 1220 kN tension force:

[p1199] The SHS 120x120x6.3 member utilization is 0.94 which is close to but not exceeding its tension resistance.

[p1200] The end plate has a utilization of 0.51 which is acceptable.

[p1201] The bolt group tension is at its limit with a utilization of 1.00. More bolts are required.

[p1202] Bolt shear and bearing are non-critical as there is no applied shear.

[p1203] The plate block tearing resistance is exceeded with a utilization of 1.06.

[p1204] The fillet weld is grossly inadequate with a utilization of 2.22. A much larger weld is needed.

[p1205] To make the connection work, I recommend:

[p1206] Increasing to 10no. M20 Gr 8.8 bolts to reduce the bolt tension utilization.

[p1207] Increase the end distance  from 60mm to at least 72mm to satisfy block tearing.

[p1208] Increase the weld to a 15mm continuous fillet weld all around.

[p1209] Check the SHS wall in bearing under the weld. 6mm wall is likely too thin for a 15mm weld.

[p1210] Consider a larger end plate size to further reduce the bearing and tearout stresses.

[p1211] With those changes the connection should be able to transfer the ultimate tension force safely.

[p1212] 21  C075

[p1213] Original problem summary

[p1214] Determine the effective cross-section properties of the cold-formed lipped channel under major-axis bending.

[p1215] Response source

[p1216] Supplementary response Question 2. Intended original case C075.

[p1217] Compiled response

[p1218] Adopted design route: EN 1993-1-3 Section 5.5.3, Effective cross-section under pure bending moment.

[p1219] Step 1: Flat element widths and slenderness (5.5.3.2)

[p1220] Web:  mm;  (slender)

[p1221] Compression flange:  mm;  (slender)

[p1222] Tension flange: same as compression flange.

[p1223] Lip:  mm;  (fully effective)

[p1224] Step 2: Effective widths of slender elements (Table 5.2), 

[p1225] Web: ;  mm

[p1226] Compression flange: ;  mm

[p1227] Step 3: Effective cross-section properties

[p1228]  mm

[p1229]  mm²;  mm² (per flange);  mm² (per lip)

[p1230]  mm²

[p1231]  mm⁴

[p1232]  mm³

[p1233] Conclusion: The web and flanges are slender, the lips fully effective.  mm²,  mm³.

[p1234] 22  C076

[p1235] Original problem summary

[p1236] Verify the adequacy of the specified internal wall stud in compression. The stud has pinned end conditions and is composed of two thin-walled cold-formed back-to-back lipped channel sections. The connection between the channels is assumed to be rigid, such as a welded connection. No restraints against buckling are applied between the ends.

[p1237] Response source

[p1238] Supplementary response Question 3. Intended original case C076.

[p1239] Compiled response

[p1240] Adopted design route: EN 1993-1-3 Section 6.2, Uniform members in compression.

[p1241] Step 1: Gross cross-section properties (two back-to-back channels, each , , , ,  mm)

[p1242]  mm² per channel;  mm²

[p1243]  mm⁴;  mm³;  mm³

[p1244] Step 2: Cross-section classification (Table 5.2), assuming welding along full web height

[p1245]  (Class 1);  (Class 3). Whole section Class 3.

[p1246] Step 3: Member slenderness

[p1247] y-y:  mm;  kN

[p1248] z-z:  mm;  mm⁴;  kN

[p1249] Torsional (6.2.3): ;  mm⁴;  kN

[p1251] Step 4: Compression resistance, buckling curve c ()

[p1252] ; 

[p1253]  kN  kN applied (FAILS)

[p1254] Conclusion: The 3 m built-up member has a Class 3 section, buckles about z-z and in torsion, and its resistance  kN is inadequate for the 180 kN applied compression.

[p1255] 23  C078

[p1256] Original problem summary

[p1257] Verify the adequacy of the specified cold-formed steel built-up column under combined compression and uniaxial bending. The member forms part of a pitched-roof cold-formed steel portal frame consisting of back-to-back lipped channel sections and bolted joints. The column bases are pinned, while the ridge and eave connections are rigid.

[p1258] Response source

[p1259] Earlier related response C053.

[p1260] Compiled response

[p1261] Actions

[p1262] From given loadings and analysis:

[p1263]  (compression)

[p1265] Section properties

[p1266] Cross-sectional area 

[p1267] Major-axis elastic section modulus 

[p1268] Major-axis plastic section modulus 

[p1269] Classification of cross-section

[p1270] Flange , so Class 1

[p1271] Web , so Class 2

[p1272] Therefore section is Class 2

[p1273] Compression resistance

[p1275] , so cross-section compression OK

[p1276] Bending resistance

[p1278] , so bending resistance OK

[p1279] Buckling resistance

[p1284] For buckling about major axis, curve b, 

[p1288] For buckling about minor axis, curve c, 

[p1292] Lateral-torsional buckling

[p1293]  (buckling curve a)

[p1303] $M_{b,y,Rd}={LT}W{pl,y}=0.71

[p1304] 3{-6}=153 kNm$

[p1305] Bending and axial force interaction

[p1306] From Annex A, for Class 1 and 2 sections under combined bending and axial compression:

[p1309] , where 

[p1310] , but , so 

[p1313] So 

[p1314]  OK

[p1315] Conclusion

[p1316] The 203x203x46 UKC in S355 steel is adequate to resist the applied compression force of 44.82 kN and bending moment of 68.95 kNm:

[p1317] Cross-section compression resistance is OK with 

[p1318] Cross-section bending resistance is OK with 

[p1319] Flexural buckling about the minor axis governs with 

[p1320] Lateral-torsional buckling resistance is OK with 

[p1321] Interaction of compression and bending is satisfactory with a utilization of 0.22

[p1322] The critical criterion is the minor-axis flexural buckling, but this still provides ample margin over the applied compression force.

[p1323] 24  C086

[p1324] Original problem summary

[p1325] Example 3 - Safety verification of a column member of the building represented in Figure 1.27.

[p1326] Response source

[p1327] Earlier related response C065.

[p1328] Compiled response

[p1329] Section properties

[p1330] From Blue Book for 203x203x71 UC:

[p1332] Compression resistance of cross-section

[p1334]  so cross-section compression exceeded

[p1335] Buckling resistance of member

[p1336] Buckling length 

[p1337] About major axis:

[p1340] Buckling curve ‘a’, 

[p1344] About minor axis:

[p1347] Buckling curve ‘b’, 

[p1351] Buckling resistance 

[p1352]  so member buckling resistance exceeded

[p1353] Conclusion

[p1354] The 203x203x71 UC column in S355 steel is inadequate for the applied axial compression force of 3326 kN:

[p1355] The cross-section compression resistance is exceeded with 

[p1356] Flexural buckling about the minor axis governs with 

[p1357] The buckling resistance utilization is 

[p1358] To make the column viable, I recommend:

[p1359] Increasing the section size, for example to a 254x254x107 UC which has 

[p1360] Reducing the buckling length by providing intermediate restraint to the column

[p1361] Using a higher strength steel grade

[p1362] A combination of increasing the section size to a 254x254x107 UC and adding restraint at midheight should give a buckling resistance well above the applied load.

[p1363] 25  C005

[p1364] Original problem summary

[p1365] The beam shown in Figure 1.1 is fully laterally restrained along its length and has bearing lengths of  at the unstiffened supports and  under the point load. Design the beam in S275 steel for the loading shown below.

[p1366] Response source

[p1367] Earlier supplementary response C005.

[p1368] Compiled response

[p1369] Problem Summary:

[p1370] Verify the adequacy of a 533x210x92 UKB in S275 steel for the following loading:

[p1371] • Self-weight including permanent UDL: g1 = 15 kN/m

[p1372] • Permanent point load: G2 = 40 kN

[p1373] • Variable UDL (not storage): q1 = 30 kN/m

[p1374] • Variable point load (not storage): Q2 = 50 kN

[p1375] • Span: 6500 mm between supports

[p1376] • Bearing lengths of 50 mm at unstiffened supports, 75 mm under point load

[p1377] • Fully laterally restrained along length

[p1378] Perform ULS and SLS checks. For SLS consider only variable actions with a L/360 limit, permanent actions occur during construction.

[p1379] References:

[p1380] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p1381] • EN 1993-1-5:2006, Design of steel structures - Plated structural elements

[p1382] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p1383] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p1384] Verification Route:

[p1385] Calculate design forces (MEd, VEd)

[p1386] Cross-section classification

[p1387] Bending moment resistance

[p1388] Shear resistance

[p1389] Shear buckling of the web

[p1390] SLS deflection check

[p1391] Serviceability criteria for the web

[p1392] Calculation:

[p1393] Design forces

[p1394] Maximum moment at mid-span:

[p1395] MEd = g1L2/8 + G2L/4 + q1L2/8 + Q2L/4

[p1396] = 15x6.52/8 + 40x6.5/4 + 30x6.52/8 + 50x6.5/4

[p1397] = 397 kNm

[p1398] Shear force at support:

[p1399] VEd = g1L/2 + G2/2 + q1L/2 + Q2/2

[p1400] = 15x6.5/2 + 40/2 + 30x6.5/2 + 50/2

[p1401] = 192 kN

[p1402] Cross-section classification (EN 1993-1-1, Table 5.2)

[p1403] Flange: c/tf = 59.4/15.6 = 3.8 < 9ε = 9 ∴ Class 1

[p1404] Web: c/tw = 448/10.9 = 41.1 < 72ε = 72 ∴ Class 1

[p1405] Class 1 cross-section

[p1406] Bending resistance (EN 1993-1-1, 6.2.5)

[p1407] Mc,Rd = Mpl,Rd = Wpl,yfy/γM0 = 1600x275/1.0

[p1408] = 440 kNm > 397 kNm OK

[p1409] Shear resistance (EN 1993-1-1, 6.2.6)

[p1410] Vpl,Rd = Av(fy/√3)/γM0 = 5620x(275/√3)/1.0

[p1411] = 891 kN > 192 kN OK

[p1412] Shear buckling (EN 1993-1-5, 5.1)

[p1413] hw/tw = 448/10.9 = 41.1

[p1414] 72ε/η = 72/1.2 = 60 > 41.1 ∴ Shear buckling not a concern

[p1415] SLS deflection

[p1416] Deflection under variable load (q1 + Q2):

[p1417] δmax = 5wL4/(384EI) = 5x(3.75x6.54)/(384x210000x38700)

[p1418] = 13.5 mm

[p1419] Span/360 = 6500/360 = 18.1 mm > 13.5 mm OK

[p1420] Serviceability for web (EN 1993-1-1, 7.2)

[p1421] Web is Class 1, no serviceability check for the web is required

[p1422] Conclusions:

[p1423] The 533x210x92 UKB in S275 has adequate bending and shear resistance at ULS.

[p1424] The section is Class 1 and not susceptible to shear buckling of the web.

[p1425] The beam satisfies the SLS deflection limit of span/360 under variable actions.

[p1426] Therefore, the 533x210x92 UKB in S275 is suitable for the given span and loading conditions.

[p1427] 26  C007

[p1428] Original problem summary

[p1429] The beam shown in Figure 1.1 is laterally restrained at the ends and at the points of load application only. For the loading shown, design the beam in S275 steel.

[p1430] Response source

[p1431] Earlier supplementary response C007.

[p1432] Compiled response

[p1433] Problem Summary:

[p1434] Verify the adequacy of a 457x191x82 UKB in S275 steel for the following conditions:

[p1435] • Permanent actions: UDL g = 3 kN/m, point loads G1 = 40 kN at B, G2 = 20 kN at C

[p1436] • Variable actions (not storage/independent): Point loads Q1 = 60 kN at B, Q2 = 30 kN at C

[p1437] • Lateral restraints at ends A, D and at loaded points B, C only

[p1438] • Span: 9000 mm with BC = 3000 mm

[p1439] References:

[p1440] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p1441] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p1442] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p1443] • SCI Publication P3601, Stability of Steel Beams and Columns

[p1444] Verification Route:

[p1445] Compute design forces (MEd, VEd)

[p1446] Classify cross-section

[p1447] Check bending resistance

[p1448] Check shear resistance

[p1449] Check shear buckling of web

[p1450] Check lateral-torsional buckling (LTB) resistance

[p1451] Calculation:

[p1452] Design forces

[p1453] Support reactions:

[p1454] RA = RD = gL/2 + (G1+Q1)/2 + (G2+Q2)/2

[p1455] = 3x9/2 + (40+60)/2 + (20+30)/2

[p1456] = 88.5 kN

[p1457] Maximum moment at B:

[p1458] MB,Ed = gL2/8 - RAL/2 + (G2+Q2)L/3

[p1459] = 3x92/8 - 88.5x9/2 + (20+30)x9/3

[p1460] = 177.8 kNm

[p1461] Maximum shear at A:

[p1462] VA,Ed = RA = 88.5 kN

[p1463] Cross-section classification (EN 1993-1-1, Table 5.2)

[p1464] Flange: c/tf = 75.8/12.7 = 6.0 < 9ε = 7.3 ∴ Class 1

[p1465] Web: c/tw = 402/9.0 = 44.7 < 72ε = 58 ∴ Class 1

[p1466] Class 1 cross-section

[p1467] Bending resistance (EN 1993-1-1, 6.2.5)

[p1468] Mc,Rd = Wpl,yfy/γM0 = 1190x275/1.0 = 327 kNm > 177.8 kNm OK

[p1469] Shear resistance (EN 1993-1-1, 6.2.6)

[p1470] Vpl,Rd = Av(fy/√3)/γM0 = 4440x(275/√3)/1.0 = 704 kN > 88.5 kN OK

[p1471] Shear buckling of the web (EN 1993-1-5, 5.1)

[p1472] hw/tw = 402/9.0 = 44.7

[p1473] 72ε/η = 72x0.81/1.2 = 48.6 > 44.7 ∴ Shear buckling not a concern

[p1474] Lateral-torsional buckling (EN 1993-1-1, 6.3.2)

[p1475] Buckling length Lcr,LT = 3000 mm (BC length)

[p1476] Non-dimensional slenderness λLT = √(Wpl,yfy/Mcr)

[p1477] Mcr = πbr√(EIzGIt)/(L√γ) = 1076 kNm (SCI P360, Annex F.2)

[p1478] λLT = √(1190x275/1076000) = 0.55

[p1479] Buckling curve b, αLT = 0.34

[p1480] ΦLT = 0.5[1+αLT(λLT-λLT,0)+βλLT2] = 0.67

[p1481] χLT = 1/[ΦLT+√(ΦLT2-βλLT2)] = 0.90

[p1482] Mb,Rd = χLTWpl,yfy/γM1 = 0.90x1190x275/1.0 = 295 kNm > 177.8 kNm OK

[p1483] Conclusions:

[p1484] The 457x191x82 UKB has sufficient bending and shear resistance at ULS.

[p1485] Shear buckling of the web is not a concern for this section.

[p1486] The beam has adequate lateral-torsional buckling resistance between the restraint points.

[p1487] Therefore, the 457x191x82 UKB in S275 is suitable for the given loading and restraint conditions.

[p1488] 27  C009

[p1489] Original problem summary

[p1490] The simply supported (but with torsionally restraining end plate connections at each end) beam (254 × 254 × 89 UKC) shown in Figure 1.1 is unrestrained along its length. An eccentric load is applied to the bottom flange at the centre of the span in such a way that it does not provide any lateral restraint to the member. The end conditions are considered to be simply supported for bending and fixed against torsion, but free for warping. For the load shown, verify the resistance of the beam in S275 steel.

[p1491] Response source

[p1492] Earlier supplementary response C009.

[p1493] Compiled response

[p1494] Problem Summary:

[p1495] Check a 254x254x89 UKC in S275 steel for combined bending and torsion. Conditions:

[p1496] • Span L = 4000 mm

[p1497] • Simply supported ends, torsionally restrained by end plate connections

[p1498] • Unrestrained along length

[p1499] • Permanent UDL gk = 0.9 kN/m

[p1500] • Variable point load Qk = 60 kN at midspan, eccentricity e = 75 mm (on bottom flange)

[p1501] References:

[p1502] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p1503] • SCI Publication P3601, Stability of Steel Beams and Columns

[p1504] • SCI Publication P385, Design of Members Subject to Combined Bending and Torsion

[p1505] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p1506] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p1507] Verification Route:

[p1508] Calculate design forces (My,Ed, TEd)

[p1509] Classify cross-section

[p1510] Bending moment resistance

[p1511] Torsional resistance using SCI P385 simplified method for I/H sections:

[p1512] o Determine elastic critical moment Mcr ignoring torsion

[p1513] o Compute LTB slenderness and χLT

[p1514] o Verify interaction of My,Ed and TEd using Equation 6.62

[p1515] Calculation:

[p1516] Design forces

[p1517] Bending moment at midspan:

[p1518] My,Ed = gkL2/8 + QkL/4

[p1519] = 0.9x42/8 + 60x4/4

[p1520] = 60.9 kNm

[p1521] Torsional moment from eccentric load:

[p1522] TEd = Qke = 60x0.075 = 4.5 kNm

[p1523] Cross-section classification (EN 1993-1-1, Table 5.2)

[p1524] Flange: c/tf = 85.9/19.2 = 4.5 < 9ε = 9 ∴ Class 1

[p1525] Web: c/tw = 203/16.0 = 12.7 < 33ε = 33 ∴ Class 1

[p1526] Class 1 cross-section

[p1527] Bending resistance (EN 1993-1-1, 6.2.5)

[p1528] Mc,Rd = Wpl,yfy/γM0 = 1150x275/1.0 = 316 kNm

[p1529] Lateral-torsional buckling (SCI P385)

[p1530] Elastic critical moment Mcr

[p1531] C1 factor for moment distribution:

[p1532] C1 = 1.88 (point load at midspan, simply supported ends)

[p1533] Mcr = C1(πEIz/L2)√(IwL2GIt/π2EIz2 + (C2zg)2) - C2zg

[p1534] Where:

[p1535] E = 210000 N/mm2

[p1536] G = 81000 N/mm2

[p1537] L = 4000 mm

[p1538] Iz = 1320 cm4

[p1539] It = 37.2 cm4

[p1540] Iw = 101000 cm6

[p1541] zg = 0 mm (centroid and shear center coincide for double-symmetry)

[p1542] C2 = 0

[p1543] Mcr = 1.88x(πx210000x1320x104/40002)√(101000x104x40002x81000x37.2x104/π2x210000x13202)

[p1544] = 361 kNm

[p1545] Non-dimensional slenderness λLT and reduction factor χLT

[p1546] λLT = √(Wpl,yfy/Mcr) = √(1150x275/361000) = 0.93

[p1547] Buckling curve d, αLT = 0.76 (Table 6.4 for hot-rolled sections)

[p1548] ΦLT = 0.5[1+αLT(λLT-0.4)+λLT2] = 1.10

[p1549] χLT = 1/[ΦLT+√(ΦLT2-λLT2)] = 0.62

[p1550] Interaction (SCI P385, Eqn 6.62)

[p1551] My,Ed/Mb,Rd + TEd/(Mb,Rdh) ≤ 1

[p1552] Where:

[p1553] My,Ed = 60.9 kNm

[p1554] Mb,Rd = χLTMc,Rd = 0.62x316 = 196 kNm

[p1555] h = 254 mm

[p1556] 60.9/196 + 4.5/(196x0.254) = 0.31 + 0.07 = 0.38 < 1.0 OK

[p1557] Conclusions:

[p1558] The 254x254x89 UKC is Class 1 and has sufficient bending resistance.

[p1559] Using the SCI P385 simplified method for combined bending and torsion, the beam satisfies the interaction criterion with utilization of 0.38.

[p1560] Therefore, the 254x254x89 UKC in S275 is adequate for the given loading and boundary conditions.

[p1561] 28  C011

[p1562] Original problem summary

[p1563] The column shown in Figure 1.1 is pin-ended about both axes and has no intermediate restraint. Design the column in S355 steel.

[p1564] Response source

[p1565] Earlier supplementary response C011.

[p1566] Compiled response

[p1567] Problem Summary:

[p1568] Verify the adequacy of a 356

[p1569] x368x129 UKC in S355 steel as a pin-ended column with no intermediate restraints. Column length L = 6000 mm, design compression force NEd = 3500 kN.

[p1570] References:

[p1571] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p1572] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p1573] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p1574] Verification Route:

[p1575] Classify cross-section

[p1576] Compression resistance of cross-section

[p1577] Flexural buckling resistance about y-y and z-z axes

[p1578] Calculation:

[p1579] Cross-section classification (EN 1993-1-1, Table 5.2)

[p1580] Flange: c/tf = 89.0/18.8 = 4.7 < 9ε = 7.3 ∴ Class 1

[p1581] Web: c/tw = 293/14.5 = 20.2 < 33ε = 26 ∴ Class 1

[p1582] Class 1 cross-section

[p1583] Compression resistance (EN 1993-1-1, 6.2.4)

[p1584] Nc,Rd = Afy/γM0 = 16400x355/1.0 = 5822 kN > 3500 kN OK

[p1585] Flexural buckling (EN 1993-1-1, 6.3.1)

[p1586] Buckling lengths:

[p1587] Lcr,y = Lcr,z = 6000 mm (pinned at both ends)

[p1588] Slenderness:

[p1589] λ1 = 93.9ε = 76.4

[p1590] λy = Lcr,y/iy = 6000/141 = 42.6, λy = 0.56 (curve a)

[p1591] λz = Lcr,z/iz = 6000/85.7 = 70.0, λz = 0.92 (curve b)

[p1592] Reduction factors:

[p1593] y-y: Φy = 0.5[1+0.21(0.56-0.2)+0.562] = 0.68, χy = 0.91

[p1594] z-z: Φz = 0.5[1+0.34(0.92-0.2)+0.922] = 1.02, χz = 0.66

[p1595] Buckling resistance:

[p1596] Nb,y,Rd = χyAfy/γM1 = 0.91x16400x355/1.0 = 5300 kN > 3500 kN OK

[p1597] Nb,z,Rd = χzAfy/γM1 = 0.66x16400x355/1.0 = 3844 kN > 3500 kN OK

[p1598] Conclusions:

[p1599] The 356x368x129 UKC is Class 1 and has sufficient cross-section resistance for the applied compression force.

[p1600] The member also has adequate flexural buckling resistance about both principal axes.

[p1601] Therefore, the 356x368x129 UKC in S355 is suitable as a 6m pin-ended column under the 3500 kN design compression force.

[p1602] 29  C012

[p1603] Original problem summary

[p1604] The column shown in Figure 1.1 has a tie at mid-height providing restraint about the – axis. Design the column in S275 steel.

[p1605] Response source

[p1606] Earlier supplementary response C012.

[p1607] Compiled response

[p1608] Problem Summary:

[p1609] Check the adequacy of a 305x305x97 UKC in S275 steel as a pin-ended column with a mid-height tie providing lateral restraint about the z-z axis. Column length L = 6000 mm, design compression force NEd = 2850 kN.

[p1610] References:

[p1611] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p1612] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p1613] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p1614] Verification Route:

[p1615] Classify cross-section

[p1616] Compression resistance of cross-section

[p1617] Flexural buckling resistance about y-y axis

[p1618] Flexural buckling resistance about z-z axis

[p1619] Calculation:

[p1620] Cross-section classification (EN 1993-1-1, Table 5.2)

[p1621] Flange: c/tf = 97.2/13.7 = 7.1 < 9ε = 9 ∴ Class 1

[p1622] Web: c/tw = 250/10.0 = 25.0 < 33ε = 33 ∴ Class 1

[p1623] Class 1 cross-section

[p1624] Compression resistance (EN 1993-1-1, 6.2.4)

[p1625] Nc,Rd = Afy/γM0 = 12300x275/1.0 = 3383 kN > 2850 kN OK

[p1626] Flexural buckling about y-y axis (EN 1993-1-1, 6.3.1)

[p1627] Buckling length Lcr,y = 6000 mm (pinned at both ends)

[p1628] λ1 = 93.9ε = 93.9

[p1629] λy = Lcr,y/iy = 6000/117 = 51.3, λy = 0.55 (curve a)

[p1630] Φy = 0.5[1+0.21(0.55-0.2)+0.552] = 0.67

[p1631] χy = 1/[Φy+√(Φy2-0.552)] = 0.92

[p1632] Nb,y,Rd = χyAfy/γM1 = 0.92x12300x275/1.0 = 3112 kN > 2850 kN OK

[p1633] Flexural buckling about z-z axis

[p1634] Buckling length Lcr,z = 3000 mm (mid-height tie)

[p1635] λz = Lcr,z/iz = 3000/64.7 = 46.4, λz = 0.49 (curve a)

[p1636] Φz = 0.5[1+0.21(0.49-0.2)+0.492] = 0.64

[p1637] χz = 1/[Φz+√(Φz2-0.492)] = 0.94

[p1638] Nb,z,Rd = χzAfy/γM1 = 0.94x12300x275/1.0 = 3179 kN > 2850 kN OK

[p1639] Conclusions:

[p1640] The 305x305x97 UKC is Class 1 and has sufficient cross-section resistance for the applied compression force.

[p1641] The member has adequate flexural buckling resistance about the y-y axis considering the full column length.

[p1642] With the mid-height restraint, the reduced buckling length gives the column sufficient flexural buckling resistance about the z-z axis.

[p1643] Therefore, the 305x305x97 UKC in S275 is suitable for the 6m pinned column with a mid-height tie under the 2850 kN design compression force.

[p1644] 30  C015

[p1645] Original problem summary

[p1646] Design the column shown in Figure 1.1 in S275 steel between levels 1 and 2. The following assumptions may be made: the column is continuous and forms part of a structure of simple construction; the column is nominally pinned at the base; and beams are connected to the column by flexible end plates.

[p1647] Response source

[p1648] Earlier supplementary response C015.

[p1649] Compiled response

[p1650] Problem Summary:

[p1651] Verify the adequacy of a 203x203x46 UKC in S275 for a 5m tall ground-to-first-floor column in simple construction. Column is pinned at the base, laterally restrained at each floor level, and has beams with flexible end plate connections framing into it. Design forces:

[p1652] • Beam reactions at level 2: F1,d = 37 kN, F2,d = 147 kN, F3,d = 28 kN

[p1653] • Compression from upper storey: N2-3,Ed = 377 kN

[p1654] References:

[p1655] • EN 1993-1-1:2005, Design of steel structures - General rules and rules for buildings

[p1656] • Access Steel document SN020a, Scheme Development: Simple Connections

[p1657] • BS EN 10365:2017, Hot rolled steel channels, I and H sections. Dimensions and masses.

[p1658] • NA to BS EN 1993-1-1:2005+A1:2014 UK National Annex to Eurocode 3

[p1659] Verification Route:

[p1660] Calculate design compression force NEd

[p1661] Classify cross-section

[p1662] Check cross-section compression resistance

[p1663] Determine buckling lengths and check flexural buckling resistance

[p1664] Calculation:

[p1665] Design compression force

[p1666] NEd = N2-3,Ed + ΣFEd

[p1667] = 377 + (37 + 147 + 28)

[p1668] = 589 kN

[p1669] Cross-section classification (EN 1993-1-1, Table 5.2)

[p1670] Flange: c/tf = 63.2/11.0 = 5.7 < 9ε = 9 ∴ Class 1

[p1671] Web: c/tw = 159/7.3 = 21.8 < 33ε = 33 ∴ Class 1

[p1672] Class 1 cross-section

[p1673] Compression resistance (EN 1993-1-1, 6.2.4)

[p1674] Nc,Rd = Afy/γM0 = 5380x275/1.0 = 1480 kN > 589 kN OK

[p1675] Flexural buckling (EN 1993-1-1, 6.3.1)

[p1676] Buckling lengths with restraint at each floor:

[p1677] Lcr,y = Lcr,z = 5000 mm

[p1678] Slenderness:

[p1679] λ1 = 93.9ε = 93.9

[p1680] λy = Lcr,y/iy = 5000/59.1 = 84.6, λy = 0.90 (curve b)

[p1681] λz = Lcr,z/iz = 5000/39.2 = 128, λz = 1.36 (curve c)

[p1682] Reduction factors:

[p1683] Φy = 0.5[1+0.34(0.90-0.2)+0.902] = 1.01, χy = 0.67

[p1684] Φz = 0.5[1+0.49(1.36-0.2)+1.362] = 1.66, χz = 0.37

[p1685] Buckling resistance:

[p1686] Nb,y,Rd = χyAfy/γM1 = 0.67x5380x275/1.0 = 992 kN > 589 kN OK

[p1687] Nb,z,Rd = χzAfy/γM1 = 0.37x5380x275/1.0 = 548 kN < 589 kN FAIL

[p1688] Conclusions:

[p1689] The 203x203x46 UKC has sufficient cross-section resistance for the applied compression force.

[p1690] The member has adequate flexural buckling resistance about its major axis considering the 5m buckling length between floors.

[p1691] However, the flexural buckling resistance about the minor axis is insufficient for the 589 kN design compression force over the 5m height.

[p1692] Therefore, the 203x203x46 UKC in S275 is NOT suitable for this 5m pinned column in simple construction under the given loading. A larger section is needed to provide adequate minor axis buckling resistance.

[p1693] 31  C017

[p1694] Original problem summary

[p1695] Check the following beam to column joint for the tying force shown.

[p1696] Response source

[p1697] Supplementary response Question 4. Intended original case C017.

[p1698] Compiled response

[p1699] Adopted design route: SCI P358 Simple Joints to Eurocode 3. Checks of bolts in tension, end plate in bending, column web in transverse tension.

[p1700] Step 1: Tensile flange force  kN (tying force); compressive flange force  kN.

[p1701] Step 2: Bolts in tension (P358 Section 3.2) – 4 M20 8.8 bolts;  kN (no prying); group resistance  kN  kN (OK)

[p1702] Step 3: End plate in bending (P358 Section 3.3) – assume 15 mm S275 plate

[p1703]  mm;  kNm

[p1704]  kN  kN (OK)

[p1705] Step 4: Column web in transverse tension (P358 Section 3.4) –  mm

[p1706]  mm

[p1707]  kN  kN (OK)

[p1708] Conclusion: The end plate connection can resist the 175 kN tying force without bolt rupture, end plate yielding or column web failure.

[p1709] 32  C019

[p1710] Original problem summary

[p1711] Check the following beam to column joint for the design forces shown. Yellow pages are used for the initial selection of the connection detail.

[p1712] Response source

[p1713] Earlier supplementary response C019.

[p1714] Compiled response

[p1715] Problem Summary:

[p1716] Check a full depth end plate beam-column connection for a design shear force of 400 kN. Use SCI P358 “Yellow Book” procedures. Key details:

[p1717] • 406x178x74 UKB S275 beam connected to 305x305x137 UKC S275 column

[p1718] • 150x10 S275 end plate with 4 rows of M20 Gr 8.8 bolts at 90 mm cross centres

[p1719] • 6 mm fillet welds connecting end plate to beam (flanges assumed)

[p1720] • Vertical shear force acts upwards at the connection

[p1721] References:

[p1722] • SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3

[p1723] • EN 1993-1-8:2005, Design of steel structures - Design of joints

[p1724] • NA to BS EN 1993-1-8:2005 UK National Annex to Eurocode 3

[p1725] • BS EN ISO 4014:2011, Hexagon head bolts. Product grades A and B.

[p1726] Verification Route:

[p1727] Determine bolt row forces from yield line pattern

[p1728] Check bolts in shear

[p1729] Check end plate bending

[p1730] Check column web in transverse compression

[p1731] Check beam web in tension and shear

[p1732] Check fillet welds

[p1733] Calculation:

[p1734] Bolt row forces (SCI P358, 6.2.1)

[p1735] Shear per bolt = 400/8 = 50 kN (two vertical bolt lines)

[p1736] Tension rows: 1-2, Compression row: 3 (from bottom flange)

[p1737] Tension bolt row forces:

[p1738] Ft,1 = 50 x (90+70+70) = 11500 kN-mm

[p1739] Ft,2 = 50 x (70+70) = 7000 kN-mm

[p1740] Bolts in shear (SCI P358, Table 3.2)

[p1741] Fv,Rd = αvfubA/γM2 = 0.6x800x245/1.25 = 94.1 kN/bolt > 50 kN OK

[p1742] End plate bending (SCI P358, 6.2.6)

[p1743] Mpl,1,Rd = 0.25ΣLeff,1tp2fy/γM0 = 181.5 kNm

[p1744] Ft,1,fc,Rd = Mpl,1,Rd/m = 181500/30 = 60.5 kN > Ft,1 = 11.5 kN OK

[p1745] Mpl,2,Rd = 0.25ΣLeff,2tp2fy/γM0 = 128.6 kNm

[p1746] Ft,2,fc,Rd = Mpl,2,Rd/m = 128600/30 = 42.9 kN > Ft,2 = 7.0 kN OK

[p1747] Column web in transverse compression (SCI P358, 6.2.6.2)

[p1748] σc,wc,Rd = ω kwc beff,c,wc twc fyc / γM0 = 183 N/mm2

[p1749] Fc,wc,Rd = σc,wc,Rd beff,t,wc twc = 183x150x8.1 = 222.3 kN

[p1750] Fc,Ed = -18.5 kN (compression from bottom flange) < 222.3 kN OK

[p1751] Beam web tension & shear (SCI P358, 6.2.6.3)

[p1752] Ft,wb,Rd = beff,t,wb twb fy0 / γM0 = 639.4 kN > 18.5 kN OK

[p1753] Vwp,Ed = 0.6Ft,wb,Rd = 383.6 kN

[p1754] Vwp,Rd = 0.9 Vpl,Rd = 555.3 kN > 383.6 kN OK

[p1755] Fillet welds (SCI P358, 6.2.6.4)

[p1756] Fw,Ed = (Ft,1 + Ft,2)/264 = 0.07 kN/mm

[p1757] Fw,Rd = fvw.d aw / √3 βw γM2 = 1.42 kN/mm > 0.07 kN/mm OK

[p1758] Conclusions:

[p1759] The bolt rows can carry the yield line tension forces under the 400 kN shear.

[p1760] The end plate has adequate bending resistance at each bolt row.

[p1761] The column web transverse compression resistance is sufficient.

[p1762] The beam web has adequate tension and shear capacities.

[p1763] The 6 mm fillet welds connecting the end plate to the beam are adequate.

[p1764] Therefore, the full depth end plate connection can carry the 400 kN design shear force.

[p1765] 33  C020

[p1766] Original problem summary

[p1767] Check the following beam to column connection for the tying force shown.

[p1768] Response source

[p1769] Earlier supplementary response C020.

[p1770] Compiled response

[p1771] Problem Summary:

[p1772] Check a full depth end plate beam-column connection for a 350 kN tying force along the beam axis. Key details:

[p1773] • 406x178x74 UKB S275 beam connected to 305x305x137 UKC S275 column web

[p1774] • 150x10 S275 end plate with 4 rows of M20 Gr 8.8 bolts at 90 mm centres

[p1775] • 6 mm fillet welds all around (beam web + flanges)

[p1776] • No washers under bolt heads/nuts

[p1777] • Tying force acts away from column, putting bolt rows in tension

[p1778] References:

[p1779] • SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3

[p1780] • EN 1993-1-8:2005, Design of steel structures - Design of joints

[p1781] • NA to BS EN 1993-1-8:2005 UK National Annex to Eurocode 3

[p1782] • BS EN ISO 4014:2011, Hexagon head bolts. Product grades A and B.

[p1783] Verification Route:

[p1784] Determine effective number of bolts in tension

[p1785] Check T-stub flange bending

[p1786] Check bolts in tension

[p1787] Check end plate bending

[p1788] Check column web in tension

[p1789] Check beam web in tension

[p1790] Check fillet welds

[p1791] Calculation:

[p1792] Effective bolts in tension (SCI P358, 4.3.3)

[p1793] 8 bolts total, 4 per side

[p1794] neff = 0.5n for bolts outside beam tension flange

[p1795] neff = 0.5 x 4 = 2.0

[p1796] Ft,eff,Ed = 350/2 = 175 kN per side

[p1797] T-stub flange bending (SCI P358, Table 4.2)

[p1798] Mode 1: FT,1,Rd = 4Mpl,1,Rd/m

[p1799] Mpl,1,Rd = 0.25ΣLeff,1tp2fy/γM0 = 0.25x264x102x275/1.0 = 181.5 kNm

[p1800] FT,1,Rd = 4x181.5/30 = 242.0 kN

[p1801] Mode 2: FT,2,Rd = (2Mpl,2,Rd + nΣFt,Rd)/m

[p1802] Mpl,2,Rd = 0.25ΣLeff,2tp2fy/γM0 = 0.25x187x102x275/1.0 = 128.6 kNm

[p1803] Ft,Rd (no washer) = 0.9fubAs/γM2 = 0.9x800x245/1.25 = 141.1 kN

[p1804] FT,2,Rd = (2x128.6 + 2x141.1)/30 = 184.4 kN

[p1805] Mode 3: FT,3,Rd = ΣFt,Rd = 282.2 kN

[p1806] Governing mode: Mode 2

[p1807] FT,Rd = 184.4 kN > Ft,eff,Ed = 175 kN OK

[p1808] Bolts in tension (SCI P358, Table 4.1)

[p1809] Ft,Rd = 141.1 kN/bolt (no washers)

[p1810] Ft,Ed = 175/2 = 87.5 kN < 141.1 kN OK

[p1811] End plate bending (SCI P358, 6.2.6.7)

[p1812] Mpl,1,Rd = 181.5 kNm (from T-stub calculation)

[p1813] Ft,pl,Rd = Mpl,1,Rd/m = 181500/30 = 60.5 kN

[p1814] Ft,pl,Rd > Ft,Ed = 87.5 kN OK

[p1815] Column web in tension (SCI P358, 6.2.6.3)

[p1816] Ft,wc,Rd = beff,t,wc twc fy,wc / γM0

[p1817] beff,t,wc = 278 mm

[p1818] twc = 8.1 mm

[p1819] fy,wc = 275 N/mm2

[p1820] Ft,wc,Rd = 278x8.1x275/1.0 = 619.1 kN > 350 kN OK

[p1821] Beam web in tension (SCI P358, 6.2.6.8)

[p1822] Ft,wb,Rd = beff,t,wb twb fy / γM0

[p1823] beff,t,wb = 264 mm

[p1824] twb = 8.8 mm

[p1825] fy = 275 N/mm2

[p1826] Ft,wb,Rd = 264x8.8x275/1.0 = 639.4 kN > 350 kN OK

[p1827] Fillet welds (SCI P358, 6.2.6.9)

[p1828] Flange welds:

[p1829] Fw,Ed = 175/200 = 0.88 kN/mm

[p1830] Fw,Rd = fvw.d aw / √3 βw γM2

[p1831] = 430x6/(√3x0.85x1.25) = 1.42 kN/mm > 0.88 kN/mm OK

[p1832] Web welds:

[p1833] Fw,Ed = 175/264 = 0.66 kN/mm < 1.42 kN/mm OK

[p1834] Where:

[p1835] fvw.d = fu/√3 = 430 N/mm2

[p1836] aw = 6 mm, βw = 0.85 (Table 4.1)

[p1837] Conclusions:

[p1838] The effective 2 bolts per side can carry the 175 kN tying force on each side.

[p1839] The T-stub end plate has adequate bending resistance in Mode 2.

[p1840] The M20 Gr 8.8 bolts have sufficient tension resistance.

[p1841] The end plate can resist the 87.5 kN bending force per bolt.

[p1842] The column web has adequate tension resistance.

[p1843] The beam web also has sufficient tension capacity.

[p1844] The 6 mm fillet welds connecting the end plate to beam flanges and web are adequate.

[p1845] Therefore, the full depth end plate connection as detailed can carry the 350 kN tying force.

[p1846] 34  C027

[p1847] Original problem summary

[p1848] Check the non-bearing column splice shown in Figure 1.1. The upper column is a  UKC and the lower column a  UKC, both in S355 steel.

[p1849] Response source

[p1850] Earlier response C027.

[p1851] Compiled response

[p1852] Adopted design approach and assumptions

[p1853] The non-bearing splice will be verified using the principles for splices in BS EN 1993-1-8 and the SCI Green Book.

[p1854] Shear is assumed to be resisted by friction across the bearing surfaces, so no separate shear-resistance check is performed.

[p1855] The lapped connections are treated as bearing-type with preloaded class 8.8 bolts.

[p1856] Cover plates are assumed to act with the column elements being connected in resisting axial compression and bending.

[p1857] Division plates are treated as transverse web stiffeners and verified for local buckling using BS EN 1993-1-5.

[p1858] Flange cover plates are checked for bending between bolt rows based on the flange force.

[p1859] Buckling checks consider the full splice length.

[p1860] Partial factors

[p1861]  for resistance of Class 1, 2 or 3 cross-sections per EN 1993-1-1 §6.1

[p1862]  for resistance of members to instability per EN 1993-1-1 §6.1

[p1863]  for resistance of bolted connections per EN 1993-1-8 §2.2

[p1864]  for flange cover plate and angle cleat bending per SCI guidance

[p1865]  for resistance of joints in hollow section lattice girders per EN 1993-1-8 §2.2

[p1866]  for resistance of joints under serviceability loads per EN 1993-1-8 §2.2

[p1867] Actions on splice

[p1868]  (maximum design compression from C025)

[p1869]  (maximum design moment from C025)

[p1870] Compression resistance

[p1871] Limiting width-to-thickness ratio for plate buckling:

[p1872]  with  for S275 per EN 1993-1-1 Table 5.2

[p1873] For web,  so Class 1 web

[p1874] For flange,  so Class 1 flange

[p1875] Splice is Class 1, so plastic resistance used

[p1876] Gross area 

[p1877] Design plastic resistance 

[p1878]  so design compression OK

[p1879] Bending resistance

[p1880] Elastic section modulus of flanges 

[p1881] Elastic section modulus of web 

[p1882]  combined elastic modulus

[p1883] Plastic section modulus 

[p1884] Design moment resistance 

[p1885]  so design bending OK

[p1886] Bolt tension resistance

[p1887] Compression carried by contact, only total force considered for bolts

[p1888]  tensile stress area for M24

[p1889]  per bolt per EN 1993-1-8 Table 3.4

[p1890]  for the splice

[p1891]  so tension OK

[p1892] Bolt shear resistance

[p1893] Shear assumed resisted by friction, no check

[p1894] Flange cover plate bending

[p1895] Flange force 

[p1896] Flange cover plate bending span  between bolt rows

[p1897] Elastic section modulus 

[p1898] Plastic section modulus 

[p1899] Flange cover plate bending moment 

[p1900] Design moment resistance 

[p1901]  so flange cover plate bending OK

[p1902] Web stiffener buckling

[p1903] Web stiffener clear depth 

[p1904] Web stiffener thickness 

[p1905]  so no buckling check needed per EN 1993-1-5 §9.2

[p1906] Splice buckling

[p1907] Splice clear length  between cover plates

[p1908] Euler buckling load 

[p1909] Relative slenderness 

[p1910] For ,  per EN 1993-1-1 §6.3.1.2

[p1911] Design buckling resistance 

[p1912]  so splice buckling OK

[p1913] Conclusion

[p1914] The non-bearing column splice with 2x250x12x690 flange cover plates, 2x250x30x340 flange packs, 4x90x90x8 angle cleats, 2x150x8x350 web cover plates, 2x150x2x170 web packs, 25mm division plate, and 16no. M24 Gr 8.8 bolts is adequate to resist the applied design compression of 1767 kN and design moment of 15 kNm. The splice satisfies cross-section resistance, bolt resistance, buckling, and component bending checks. No shear resistance check was required as shear is assumed to be resisted by friction with the specified preloaded bolts.

[p1915] 35  C035

[p1916] Original problem summary

[p1917] This example shows how the column web compression resistance of the connection in Example C.1 can be enhanced by adding stiffeners to the web.

[p1918] Response source

[p1919] Earlier response C035.

[p1920] Compiled response

[p1921] Adopted approach and key parameters

[p1922] The column web compression resistance will be enhanced with full depth transverse web stiffeners on both sides, shaped to fit.

[p1923] Stiffeners are designed in S275 steel for a compression resistance at least equal to the potential tension resistance of the three active bolt rows:  from C023.

[p1924] Key parameters:

[p1925]  depth of 533x210x92 UKB

[p1926]  web thickness of 533x210x92 UKB

[p1927]  root radius of 533x210x92 UKB

[p1928]  depth of 254x254x107 UKC

[p1929]  web thickness of 254x254x107 UKC

[p1930]  flange width of 254x254x107 UKC

[p1931]  flange thickness of 254x254x107 UKC

[p1932]  thickness of end plate

[p1933]  due to stiffeners, per EN 1993-1-8 Table 6.3

[p1934]  vertical pitch of tension bolts

[p1935] Stiffener sizing

[p1936] Adopt  stiffener thickness (approximately matching compression flange of 533x210x92)

[p1937] Adopt  gross stiffener outstand, tapering to clear the beam flange

[p1938] Adopt  net stiffener width in contact with the column flange

[p1939] Column web compression resistance with stiffeners

[p1940]  for  per EN 1993-1-8 Table 6.3

[p1941]  fillet weld line offset per EN 1993-1-8 6.2.6.4

[p1942]  plate-to-flange weld line offset

[p1943]  per EN 1993-1-8 6.2.6.4

[p1944]  so use 

[p1945]  effective column web area in compression

[p1946]  required, so double sided stiffeners needed

[p1947] With double sided stiffeners,  so OK

[p1948] Stiffener moment resistance

[p1949]  effective width for moment

[p1950]  plastic section modulus

[p1952] Max stiffener moment 

[p1953]  so stiffener moment capacity grossly inadequate

[p1954] Increase stiffeners to  and recalculate:

[p1957]  so 25mm stiffeners still inadequate

[p1958] Provide moment connection between beam and column flanges.

[p1959] Stiffener buckling

[p1960] Stiffener depth between flanges 

[p1961]  so no reduction for buckling per EN 1993-1-5 Clause 9.3.3

[p1962] Weld resistance

[p1963]  weld leg length

[p1964] Weld length along flange 

[p1965] Weld length along web 

[p1966] Total weld length 

[p1967] Axial force per unit length 

[p1968] Weld resistance  per EN 1993-1-8 Eq 4.4

[p1969]  so weld inadequate

[p1970] Increase to 12mm weld () and recalculate:

[p1972]  so 12mm weld still inadequate

[p1973] Provide moment connection between beam and column flanges.

[p1974] Conclusion

[p1975] Full-depth 25mm thick transverse web stiffeners on both sides of the 254x254x107 UKC column web, shaped to fit, can provide sufficient compression resistance to balance the potential 988 kN tension resistance of the three active bolt rows in the extended end plate connection from C023. However:

[p1976] The moment capacity of the 25mm stiffeners is grossly inadequate to transfer the 134 kNm moment from the tension bolts to the column flanges.

[p1977] Fillet welds up to 12mm are inadequate to transfer the 988 kN force to the stiffeners.

[p1978] To make the extended end plate connection work, a moment connection is required between the 533x210x92 UKB beam flanges and the 254x254x107 UKC column flanges to bypass the stiffeners. The web stiffeners alone cannot make the extended end plate viable.

[p1979] 36  C038

[p1980] Original problem summary

[p1981] Morris stiffeners, or other diagonal stiffeners, can be provided to resist high web panel shear forces. In portal frame design the columns are usually a universal beam section and diagonal stiffeners are often found to be necessary, in addition to compression stiffeners.

[p1982] Response source

[p1983] Supplementary response Question 5. Intended original case C038.

[p1984] Compiled response

[p1985] Adopted design route: BS EN 1993-1-8 Section 9 and Section 4.10 (stiffeners); stiffeners increase web shear resistance.

[p1986] Step 1: Web panel dimensions –  mm,  mm; ;  mm

[p1987] Step 2: Unstiffened web panel

[p1988]  mm²;  kN (given)  kN (FAILS without stiffeners)

[p1989] Step 3: Morris stiffener criteria (SCI P398) – two 100×10 S275 stiffeners, 8 mm welds

[p1990]  mm⁴;  mm⁴

[p1991]  (fails P398 Eq. 9.3); P398 §9.4.3 allows omission with suitably oversized welds – the 8 mm welds compensate.

[p1992] Step 4: Stiffener compression resistance (EN 1993-1-8 §4.10)

[p1993] ;  kN

[p1994] Utilisation  (OK)

[p1995] Step 5: Stiffened web panel

[p1996] Diagonal stiffness criterion:  mm³ vs  mm³ (stated as OK)

[p1997] Additional resistance with tension field action (§6.2.6.1(4)):

[p1998]  kN

[p1999]  kN  kN (OK)

[p2000] Conclusion: Two 100×10 Morris stiffeners with 8 mm welds raise the web shear resistance to 1780 kN (at least 1500 kN required); the stiffened connection is adequate.

[p2001] 37  C047

[p2002] Original problem summary

[p2003] The pin-ended column shown in Figure 1.1 is subject to compression. Verify the adequacy of a hot finished  SHS in S355 steel.

[p2004] Response source

[p2005] Earlier response C047.

[p2006] Compiled response

[p2007] Classification of cross-section

[p2008] Flange:  Class 1

[p2009] Web:  Class 2

[p2010] Therefore section is Class 2

[p2011] Properties of section

[p2013] Compression resistance of cross-section

[p2015] , so cross-section compression is OK

[p2016] Flexural buckling resistance

[p2018] Minor axis:

[p2022] Buckling curve ‘a’ for hot-finished hollow section, 

[p2026] Major axis:

[p2030] Buckling curve ‘a’ for hot-finished hollow section, 

[p2034] Buckling resistance 

[p2035] Conclusion

[p2036] The 200x150x8 RHS in S355 steel fails the member buckling check under the 920 kN axial compression force.

[p2037] Cross-section resistance:  OK

[p2038] Member buckling resistance:  exceeded

[p2039] The governing failure mode is flexural buckling about the minor axis. The buckling resistance utilization is .

[p2040] To increase the buckling resistance of the member, I recommend:

[p2041] Using a larger RHS size, e.g. 250x150x12.5, which has 

[p2042] Reducing the buckling length by providing intermediate restraint to the member, e.g. at mid-height

[p2043] Using a higher strength steel grade

[p2044] A combination of measures 1 and 2 should be sufficient. For example, a 250x150x12.5 RHS with a mid-height restraint has  and would therefore be adequate.

[p2045] 38  C048

[p2046] Original problem summary

[p2047] The beam shown in Figure 1.1 is fully restrained laterally along its length. Verify the adequacy of a hot finished  RHS in S355 steel for this beam.

[p2048] Response source

[p2049] Earlier response C048.

[p2050] Compiled response

[p2051] Bending resistance

[p2052] Plastic section modulus 

[p2054] Shear resistance

[p2057] Elastic critical moment for LTB

[p2058]  for  (from LTBeam)

[p2063] Buckling curve b for , 

[p2065]  but 

[p2068] Serviceability

[p2069] Maximum deflection under unfactored imposed load  (given)

[p2070] Deflection limit 

[p2071] , so serviceability is OK

[p2072] Conclusion

[p2073] The 250x150x16 RHS beam in S355 steel is adequate for the applied loading:

[p2074] Maximum moment  (cross-section bending OK)

[p2075] Shear  (shear OK)

[p2076] Maximum moment  (lateral

[p2077] -torsional buckling OK)

[p2078] Deflection  (serviceability OK)

[p2079] The governing criterion is lateral-torsional buckling, which has a utilization of .

[p2080] 39  C049

[p2081] Original problem summary

[p2082] Consider the beam given in Example 3 but without lateral restraint, other than at the supports.

[p2083] Response source

[p2084] Supplementary response Question 6. Intended original case C049.

[p2085] Compiled response

[p2086] Adopted design route: EN 1993-1-1 Section 6.3.2, Laterally unrestrained beams.

[p2087] Step 1: Classification (Table 5.2) – flange ; web ; Class 1.

[p2088] Step 2: Bending resistance (§6.2.5) –  kNm

[p2089] Step 3: LTB curve (Table 6.4) – ; curve b ()

[p2090] Step 4: Elastic critical moment (§6.3.2.2) – , , 

[p2091]  kNm (with  mm⁴,  mm⁶,  mm⁴,  mm,  mm)

[p2092] Step 5: 

[p2093] Step 6: ; 

[p2094] Step 7:  kNm

[p2095] Conclusion: The 250×150×16 RHS is Class 1 with  kNm; over 5 m,  kNm and  kNm. The unrestrained beam is not adequate; intermediate lateral restraints are required.

[p2096] 40  C052

[p2097] Original problem summary

[p2098] Verify the adequacy of the column shown in Figure 1.1 between levels A and B. The following assumptions may be made: the column is continuous and forms part of a structure of simple construction (simple construction is defined in the Access Steel document SN020); the column is nominally pinned at the base; and beams are connected to the column flange by flexible end plates.

[p2099] Response source

[p2100] Supplementary response Question 7. Intended original case C052.

[p2101] Compiled response

[p2102] Adopted design route: EN 1993-1-1 Section 6.3, Buckling of uniform members.

[p2103] Step 1: Buckling lengths and slenderness

[p2104] Major axis:  mm;  mm; 

[p2105] Minor axis:  mm;  mm; 

[p2106] Step 2: Reduction factors (Table 6.2), curve c ()

[p2107] ; 

[p2108] ; 

[p2109] Step 3: Moment factor (Table B.3) – 

[p2110] Step 4: Interaction (Eq. 6.61)

[p2111]  kN;  kNm

[p2112]  (FAILS)

[p2113] Conclusion: The 356×368×153 UC is stated to be dramatically undersized for the given conditions; a heavier section or reduced storey height is required.

[p2114] 41  C054

[p2115] Original problem summary

[p2116] Each  span edge beam is unrestrained along its length and carries permanent loads only. The brickwork load is applied with an eccentricity of  to the centroidal axis and induces torsion in the beam. The chosen member is an RHS, which is excellent at resisting torsion.

[p2117] Response source

[p2118] Supplementary response Question 8. Intended original case C054.

[p2119] Compiled response

[p2120] Adopted design route: EN 1993-1-1 Section 6.3, Buckling of uniform members.

[p2121] Step 1: Slenderness – 

[p2122] ; 

[p2123] Step 2: Reduction factors, curve c

[p2124] ; 

[p2125] ; 

[p2126] Step 3: Moment factors (Annex B) – ; 

[p2127] Step 4: LTB – , 

[p2128]  kNm

[p2129] ; ; 

[p2130] Step 5: Interaction (Eq. 6.61)

[p2132]  (FAILS); Eq. 6.62 would be worse.

[p2133] Conclusion: The 200×120×8 RHS in S690 is Class 1 but the applied loading exceeds its combined axial and bending resistance; a larger section or intermediate restraints are required.

[p2134] 42  C058

[p2135] Original problem summary

[p2136] A simply supported beam spans 4 m without intermediate restraint. It is subject to a permanent concentrated load of 74 kN at mid-span, which is attached to the bottom flange at an eccentricity of 75 mm. Verify the trial section 254 UKC 73 (S275).

[p2137] Response source

[p2138] Earlier related response C059.

[p2139] Compiled response

[p2140] Actions

[p2141] Self-weight 

[p2142] Total ULS load 

[p2143] Maximum ULS moment 

[p2144] Maximum ULS shear 

[p2145] ULS torsional moment from eccentric load 

[p2146] Bending resistance

[p2149]  OK

[p2150] Shear resistance

[p2153]  OK

[p2154] Torsional resistance

[p2156] where 

[p2158] So 

[p2159]  OK

[p2160] Combined bending and torsion

[p2162]  OK

[p2163] Lateral-torsional buckling

[p2164] Using simplified method from SCI P385:

[p2165]  (uniform moment between torsionally restrained ends)

[p2170] Buckling curve ‘c’, 

[p2174]  OK

[p2175] Conclusion

[p2176] The 254x254x89 UKC in S355 steel is adequate under the given loading with a destabilizing eccentric load:

[p2177] Bending  with 

[p2178] Shear  with 

[p2179] Torsion  with 

[p2180] Bending + torsion interaction 

[p2181] LTB  with 

[p2182] The highest utilization is 0.50 for the bending + torsion interaction. Overall the member has ample reserve capacity under this load case.

[p2183] 43  C064

[p2184] Original problem summary

[p2185] The top chord of the lattice girder shown in Figure 1.1 is laterally restrained at locations A, B and C. Verify the adequacy of a hot finished  RHS in S690 steel for this chord.

[p2186] Response source

[p2187] Supplementary response Question 9. Intended original case C064.

[p2188] Compiled response

[p2189] Adopted design route: EN 1993-1-1 Section 6.3.3, Uniform members in bending and axial compression.

[p2190] Step 1: Classification – flange ; web ; Class 1.

[p2191] Step 2: Slenderness – ; 

[p2192] Step 3: Reduction factors, curve a ()

[p2193] , ; , 

[p2194] Step 4: LTB – , 

[p2195]  kNm

[p2196] ; ; 

[p2197] Step 5: Interaction (Eq. 6.61) – ; 

[p2198]  (OK)

[p2199] Conclusion: The IPE 600 (S460) member is Class 1 and its combined resistance is adequate; the section is stated to be suitable for the top chord.

[p2200] 44  C065

[p2201] Original problem summary

[p2202] This example shows the design of an internal column. It is assumed that the stiffness  of columns above and below are within a ratio of 1.5; applied moments are therefore distributed equally at floor levels. In all cases, the beam end reactions are assumed to be applied  from the face of the column (web or flange) in accordance with UK NCCI SN048b.

[p2203] Response source

[p2204] Supplementary response Question 10. Intended original case C065.

[p2205] Compiled response

[p2206] Adopted design route: EN 1993-1-8 Section 6 (welds); column base plate under compression.

[p2207] Step 1: Compression resistance of base plate

[p2208] C30/37:  N/mm²;  mm;  mm;  mm²

[p2209]  N/mm²

[p2210] Plate stiffness:  (rigid enough)

[p2211]  kN

[p2212] Step 2: Situation 1:  kN (OK); Situation 2:  kN (OK)

[p2213] Step 3: Weld size (§4.5.3) –  mm;  mm provided (OK)

[p2214] Conclusion: The 50 mm S275 base plate resists the axial compression in both situations and the 12 mm flange welds are adequate.

[p2215] 45  C085

[p2216] Original problem summary

[p2217] Consider the member AB of the steel truss, indicated in Figure 1.1, assuming it is submitted to a design tensile axial force of . The cross section consists of two angles of equal legs, in steel grade S235. Design member AB assuming two distinct possibilities for the joints:

[p2218] Response source

[p2219] Supplementary response Question 11. Intended original case C085.

[p2220] Compiled response

[p2221] Adopted design route: EN 1993-1-1 §6.2.3 (tension) and §6.2.5.

[p2222] Step 1: Classification – leg ; Class 1.

[p2223] Step 2: Tension resistance

[p2224] Welded:  mm²;  kN (stated in original as “> 220 kN (OK)”; note  kN)

[p2225] Bolted:  mm²;  kN  kN (FAILS)

[p2226] Step 3: Block tearing (EN 1993-1-8 §3.10.2) –  mm²,  mm²

[p2227]  kN;  kN;  kN (FAILS)

[p2228] Step 4: Revised bolted joint, 60×60×6 –  mm²;  kN – still inadequate.

[p2229] Conclusion: The original solution concluded the welded 50×50×5 connection is adequate and the bolted connection fails with either angle size, requiring redesign.

[p2230] 46  C088

[p2231] Original problem summary

[p2232] The frame in Figure 1.1 is composed of a beam and a column with the same cross section. The beam is simply supported at its left end A and connected to the column at B through a rigid joint. The column base C is pinned. A vertical distributed design load of  acts at the top flange of the beam, and a horizontal design point load of  acts at B. Design beam A–B using an IPE section in S275 steel for the ultimate limit states. End sections A and B may be assumed laterally braced by secondary beams.

[p2233] Response source

[p2234] Supplementary response Question 12. Intended original case C088.

[p2235] Compiled response

[p2236] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2237] Step 1: Classification – flange ; web ; Class 1.

[p2238] Step 2: Cross-section resistance (§6.2.9.1)

[p2239]  kN;  kNm;  kNm

[p2240]  (OK)

[p2241] Step 3: Slenderness – ; 

[p2242] Step 4: Reduction factors, curve a – ; 

[p2243] Step 5: Interaction – , 

[p2244]  (FAILS)

[p2245] Conclusion: The 356×406×235 UC in S355 marginally fails the member buckling check; increase the section or reduce the buckling length.

[p2246] 47  C091

[p2247] Original problem summary

[p2248] The circular hollow section column to be designed is an interior column of a multi-storey building. The column is simply supported at its ends. The inter-storey height is .

[p2249] Response source

[p2250] Supplementary response Question 13. Intended original case C091.

[p2251] Compiled response

[p2252] Adopted design route: EN 1993-1-4 Section 5.4, members in compression.

[p2253] Step 1: Classification –  (stated Class 3)

[p2254] Step 2:  kN

[p2255] Step 3:  mm,  mm; 

[p2256] Step 4: curve c, : ; 

[p2257] Step 5:  kN  kN (OK)

[p2258] Conclusion: The 159×4 CHS in grade 1.4401 is adequate for the 250 kN column load.

[p2259] 48  C094

[p2260] Original problem summary

[p2261] A  angle loaded in tension is connected by one leg to a  thick gusset plate. The angle and gusset plate are stainless steel grade 1.4401. Eight austenitic M16 bolts of property class 50 are arranged in staggered rows. Determine the design resistance of the proposed joint shown in Figure 1.1.

[p2262] Response source

[p2263] Supplementary response Question 14. Intended original case C094.

[p2264] Compiled response

[p2265] Adopted design route: EN 1993-1-4 Section 8 with EN 1993-1-8 supplementary rules.

[p2266] Step 1: Bolt shear (Table 3.4) –  kN; group  kN

[p2267] Step 2: Utilisation – equivalent single-shear bolts ; capacity  kN;  (OK)

[p2268] Step 3: Bearing on gusset – , ;  kN;  (OK)

[p2269] Step 4: Angle bearing and net section – bearing utilisation 0.36 (OK);  mm²;  kN per angle;  (OK)

[p2270] Step 5: Block tearing –  mm²;  mm²

[p2271]  kN

[p2272]  kN;  kN (OK)

[p2273] Conclusion: The staggered 8-bolt connection with the 100×10 angle is stated to resist 440 kN; bolt shear (97%) is most critical.

[p2274] 49  C095

[p2275] Original problem summary

[p2276] Design a plate girder with respect to shear resistance. The girder is a simply supported I-section with the span shown in Figure 1.1. Its top flange is laterally restrained. Verify the prescribed trial cross section in hot rolled stainless steel grade 1.4462.

[p2277] Response source

[p2278] Supplementary response Question 15. Intended original case C095.

[p2279] Compiled response

[p2280] Adopted design route: EN 1993-1-4 Section 5.6 (plate girders); EN 1993-1-5 Section 5.

[p2281] Step 1:  (Class 4)

[p2282] Step 2: 

[p2283] Step 3: Unstiffened shear resistance –  N/mm²; ; 

[p2284] ; 

[p2285]  kN; ;  kN

[p2286] Step 4: End post –  N/mm²; 

[p2287]  mm²;  N/mm² (OK)

[p2288] Step 5: Stiffened web

[p2289]  kNm (as stated);  mm;  mm

[p2290]  kN

[p2291]  kN

[p2292]  kN  kN (OK)

[p2293] Conclusion: With the 98×12 double-sided stiffeners, the 4 mm web resists the 440 kN applied shear.

[p2294] 50  C096

[p2295] Original problem summary

[p2296] An existing plate girder previously subjected to an evenly distributed load is to be refurbished and subjected to a concentrated load. Check whether it can resist the new load applied through a  thick plate. The girder is a simply supported I-section with the span shown in Figure 1.1. The top flange is laterally restrained.

[p2297] Response source

[p2298] Supplementary response Question 16. Intended original case C096.

[p2299] Compiled response

[p2300] Adopted design route: EN 1993-1-5 Sections 6 and 10, resistance to transverse forces.

[p2301] Step 1: Loaded and dispersion length (§6.5) –  mm; ;  taken as 0.5

[p2302]  mm  mm

[p2303] Step 2:  mm

[p2304] Step 3: ;  mm

[p2305] Step 4: Patch loading – ;  N/mm²

[p2306]  kN  kN (FAILS)

[p2307] Step 5: Bearing stiffeners –  mm,  mm

[p2308]  mm⁴  mm⁴ and  mm⁴ (OK)

[p2309] Step 6: With stiffeners – ,  mm, 

[p2310]  kN  kN (OK)

[p2311] Conclusion: The unstiffened web resists only 29.4 kN; with 12×98 bearing stiffeners the resistance rises to 117.0 kN.

[p2312] 51  C002

[p2313] Original problem summary

[p2314] Determine the design buckling resistance of a 5.0 m long unrestrained secondary beam subjected to a uniformly distributed load at the level of the top flange and supported at its ends by primary beams. The primary beams are 457 × 191 × 82 UKBs and the secondary beam is a 356 × 127 × 33 UKB. All beams are grade S275.

[p2315] Response source

[p2316] Supplementary response Question 17. Intended original case C002.

[p2317] Compiled response

[p2318] Adopted design route: EN 1993-1-1 Section 6.3.

[p2319] Step 1: flange ; web ; Class 1.

[p2320] Step 2: Design load – ;  kN

[p2321] Step 3:  mm; 

[p2322] Step 4: curve a: ; 

[p2323] Step 5:  kN  kN (OK)

[p2324] Step 6: Weight comparison –  mm²; lightest S355 UC quoted as 356×406×634; saving 

[p2325] Conclusion: The 356×368×177 UC in S460 is more than adequate for the axially loaded column.

[p2326] 52  C040

[p2327] Original problem summary

[p2328] Verify the resistance of the unstiffened column base plate described below.

[p2329] Response source

[p2330] Supplementary response Question 18. Intended original case C040.

[p2331] Compiled response

[p2332] Adopted design route: EN 1993-1-8 Section 6, welded connections.

[p2333] Step 1: Weld forces –  N/mm;  N/mm

[p2334]  kNm;  mm;  N/mm

[p2335] Step 2: ,  N/mm²;  N/mm²

[p2336] Step 3: Web weld –  N/mm² (OK)

[p2337] Step 4: Flange weld –  N/mm² (OK)

[p2338] Step 5:  N/mm; utilisation  (OK)

[p2339] Conclusion: The 8 mm fillet welds have ample capacity.

[p2340] 53  C087

[p2341] Original problem summary

[p2342] Safety check of a beam of the building described below (along line E). The beam is composed by an IPE 600 at the central span with 9 m length. The lateral spans with 6 m length (the governing spans) are composed by a section IPE 400 in steel S355. For the lateral buckling check two cases are considered:

[p2343] Response source

[p2344] Supplementary response Question 19. Intended original case C087.

[p2345] Compiled response

[p2346] Adopted design route: EN 1993-1-1 Section 6.3.

[p2347] Step 1: flange  (Class 2); web  (Class 1); Class 2.

[p2348] Step 2: Cross-section –  kN;  kNm

[p2349]  (OK)

[p2350] Step 3: ; 

[p2351] Step 4: curve b (y): , ; curve c (z): , 

[p2352] Step 5: 

[p2353] Step 6: 

[p2354]  (OK)

[p2355] Conclusion: The IPE 450 is adequate for the given loading and boundary conditions.

[p2356] 54  C089

[p2357] Original problem summary

[p2358] Verify the safety of the full 6.0 m column A–C of a typical industrial building, described below. The column’s section is an IPE 360 ( and ) in S355 steel. The design loading is specified below. It can be assumed that shear is small enough to be neglected in the verification of the member. The structure is assumed to be a sway frame. So, in accordance with the second method described in 5.2.2(7)b of EC3-1-1, the design internal forces (given below) were obtained from a second-order analysis and the buckling length in the plane of the framework (plane x-z) to be used in the design checks is given by , equal to the real length. For the buckling length in the x-y plane, consider that the column is braced at the bottom, at mid-height and at the top.

[p2359] Response source

[p2360] Supplementary response Question 20. Intended original case C089.

[p2361] Compiled response

[p2362] Adopted design route: EN 1993-1-1 §6.3.1 and §6.3.2.

[p2363] Step 1:  – stated Class 3 in bending, Class 2 in compression.

[p2364] Step 2:  kN;  kNm

[p2365] Step 3: 

[p2366]  kNm (as stated); 

[p2367] Step 4:  (OK)

[p2368] Conclusion: The CHS 159×4 has ample capacity for the applied loading.

[p2369] 55  C101

[p2370] Original problem summary

[p2371] The beam-column to be verified is a welded I-section, simply supported at its ends. Minor axis buckling is prevented by lateral restraints. The inter-storey height is equal to 3.50 m. The column is loaded by a vertical single load with an eccentricity.

[p2372] Response source

[p2373] Supplementary response Question 21. Intended original case C101.

[p2374] Compiled response

[p2375] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2376] Step 1: flange ; web ; Class 1.

[p2377] Step 2: Actions –  kN;  kN;  kN

[p2378]  kNm;  kN

[p2379] Step 3:  kNm  (FAILS)

[p2380] Step 4: ,  mm

[p2381]  kNm

[p2382] ; 

[p2383] Step 5: curve b: , ; curve c: , 

[p2384] Step 6:  (FAILS)

[p2385] Conclusion: The 250×150×16 RHS in S355 is inadequate over a 10 m span without a larger section and/or intermediate restraints.

[p2386] 56  C102

[p2387] Original problem summary

[p2388] Verify the adequacy of the base plate described below.

[p2389] Response source

[p2390] Supplementary response Question 22. Intended original case C102.

[p2391] Compiled response

[p2392] Adopted design route: EN 1993-1-1 Section 6.3.1.

[p2393] Step 1: flange  (Class 2); web ; Class 2.

[p2394] Step 2:  m;  m

[p2395] ; 

[p2396] Step 3: curve a: , ; , 

[p2397] Step 4:  kN  kN (OK)

[p2398] Conclusion: The 356×368×153 UC is adequate, with 92% margin.

[p2399] 57  C103

[p2400] Original problem summary

[p2401] This example considers the fatigue strength of the chord of a welded hollow section joint. Fatigue may be a problem in stainless steel structures, which are subjected to repeated fluctuations of stresses. Fatigue of welded hollow section joints may be a problem e.g. in oil platforms, masts, chimneys, bridges, cranes and transport equipment.

[p2402] Response source

[p2403] Supplementary response Question 23. Intended original case C103.

[p2404] Compiled response

[p2405] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2406] Step 1: flange ; web ; Class 1.

[p2407] Step 2: ; 

[p2408] Step 3: curve a: ; , 

[p2409] Step 4:  kN;  kNm

[p2410] Step 5: 

[p2411] Step 6: ; ; 

[p2412]  (OK)

[p2413] Conclusion: The IPE 450 in S355 is suitable for the given loading and boundary conditions.

[p2414] 58  C104

[p2415] Original problem summary

[p2416] An exposed steel structure is proposed with:

[p2417] Response source

[p2418] Supplementary response Question 24. Intended original case C104.

[p2419] Compiled response

[p2420] Adopted design route: EN 1993-1-1 Section 6.3.2.

[p2421] Step 1: flange  (Class 1); web  (Class 3); Class 3.

[p2422] Step 2: ,  mm,  mm⁴,  mm⁶,  mm⁴

[p2423]  kNm

[p2424] Step 3: 

[p2425] Step 4: curve c: ; 

[p2426] Step 5:  kNm;  (OK in bending alone)

[p2427] With axial force:  (FAILS)

[p2428] Conclusion: The 686×254×125 UKB in S690 is inadequate under the combined loading without strengthening.

[p2429] 59  C093

[p2430] Original problem summary

[p2431] The joint configuration and its loading are described below. There are two identical plane fillet-weld joints of constant throat size sharing the applied loading. Determine the required throat size. Right-angle equal-leg welds are used throughout.

[p2432] Response source

[p2433] Supplementary response Question 25. Intended original case C093.

[p2434] Compiled response

[p2435] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2436] Step 1: flange ; web ; Class 1.

[p2437] Step 2: ; 

[p2438] Step 3: curve a: ; , 

[p2439] Step 4:  kN;  kNm

[p2440] Step 5: 

[p2441] Step 6: 

[p2442]  (OK)

[p2443] Conclusion: The 356×368×177 UC in S460 is just adequate (5% reserve).

[p2444] 60  C105

[p2445] Original problem summary

[p2446] Verify the adequacy of the base plate for the column described below, which transfers moment and axial force.

[p2447] Response source

[p2448] Supplementary response Question 26. Intended original case C105.

[p2449] Compiled response

[p2450] Adopted design route: EN 1993-1-1 §6.3.1 (compression members) and §6.3.2 (members in bending).

[p2451] Step 1: Classification (Table 5.2) – flange ; web ; Class 1.

[p2452] Step 2: Slenderness (§6.3.1.2) – in-plane  mm: ; out-of-plane  mm (lateral brace spacing): 

[p2453] Step 3: Reduction factors, curve a – , ; , 

[p2454] Step 4: Bending resistance (§6.2.5) –  kNm

[p2455] Step 5: LTB (§6.3.2) – , ,  mm,  mm⁴,  mm⁶,  mm⁴

[p2456]  kNm; 

[p2457] Curve b: ; 

[p2458] Step 6:  kNm  kNm (OK); utilisation 

[p2459] Step 7: Interaction (Eq. 6.61) –  kN; 

[p2461]  (OK)

[p2462] Conclusion: The UC 356×368×153 is Class 1, has low flexural and lateral-torsional buckling risk, 51% reserve in bending and 47% reserve under combined axial force and bending; it is adequate.

[p2463] 61  C106

[p2464] Original problem summary

[p2465] Verify the adequacy of the column bearing splice described below that connects a 254 × 254 × 73 UKC upper section to a 305 × 305 × 118 UKC lower section.

[p2466] Response source

[p2467] Supplementary response Question 27. Intended original case C106.

[p2468] Compiled response

[p2469] Adopted design route: EN 1993-1-8 Section 3 (bolted connections) and Section 4 (welded connections).

[p2470] Step 1: Bolt shear (Table 3.4) – M20 8.8, single shear:  kN; group  kN  kN (OK)

[p2471] Step 2: Bearing (Table 3.4, §3.6.1) – ;  taken as 

[p2472]  kN; utilisation  (OK)

[p2473] Step 3: Net section tension (§6.2.3) –  mm²;  kN per angle;  kN  kN (OK)

[p2474] Step 4: Block tearing (§3.10.2) –  mm²,  mm²

[p2475]  kN;  kN;  kN (OK)

[p2476] Conclusion: Two 100×10 angles with 8 staggered M20 8.8 bolts can carry the 440 kN tension.

[p2477] 62  C016

[p2478] Original problem summary

[p2479] Check the beam-to-beam joint for the design forces described below.

[p2480] Response source

[p2481] Supplementary response Question 28. Intended original case C016.

[p2482] Compiled response

[p2483] Adopted design route: EN 1993-1-5 Section 5 (shear) and Section 6 (web plates).

[p2484] Step 1:  (Class 4)

[p2485] Step 2: Unstiffened web – ;  N/mm²; ; 

[p2486] ; 

[p2487]  kN (original stated “ kN, stiffeners required”)

[p2488] Step 3: Stiffeners (§9.3.3) – pair of 98×12 plates, S355

[p2489]  mm⁴  and  mm⁴ (OK)

[p2490]  (Class 1);  kN; utilisation  (OK)

[p2491] Step 4: Stiffened web –  kN

[p2492]  kN  kN (OK)

[p2493] Conclusion: With a 98×12 transverse stiffener on each side, the 500×4 web is stated to satisfy the shear requirement.

[p2494] 63  C046

[p2495] Original problem summary

[p2496] Verify the adequacy of the internal steelwork tension member and tee connection described below.

[p2497] Response source

[p2498] Supplementary response Question 29. Intended original case C046.

[p2499] Compiled response

[p2500] Adopted design route: EN 1993-1-5 Section 6, resistance to transverse forces.

[p2501] Step 1:  mm; ;  taken as 0.5;  mm  mm

[p2502] Step 2: ;  mm

[p2503] Step 3: ;  mm

[p2504] Step 4: ;  N/mm²;  kN  kN (FAILS) – bearing stiffeners required.

[p2505] Step 5:  mm,  mm;  mm⁴  and  mm⁴ (OK)

[p2506] Step 6: ,  mm, ;  kN  kN (OK)

[p2507] Conclusion: Unstiffened resistance is 29.4 kN; with two 12×98 bearing stiffeners the local resistance rises to 117.0 kN, adequate for the 110 kN load.

[p2508] 64  C066

[p2509] Original problem summary

[p2510] Verify the hybrid girder described below. The flanges are S460 and the web S355. The beam span is 8 m and the factored uniformly distributed load is 326 kN/m. The beam is simply supported at both ends, where transverse stiffeners form non-rigid end posts. There are no longitudinal or intermediate transverse web stiffeners.

[p2511] Response source

[p2512] Supplementary response Question 30. Intended original case C066.

[p2513] Compiled response

[p2514] Adopted design route: EN 1993-1-1 Section 6.3, compression member stability.

[p2515] Step 1: ; flange ; web ; Class 1.

[p2516] Step 2:  mm; ; 

[p2517] Step 3: curve a: , ; , 

[p2518] Step 4:  kN  kN (FAILS)

[p2519] Step 5: Weight comparison with S355 –  mm²; lightest S355 option quoted as 356×406×744 UC (744 kg/m) vs 356×368×177 UC in S460 (177 kg/m); saving 

[p2520] Conclusion: The 356×368×177 UC in S460 exceeds its out-of-plane buckling resistance by 7.5% under 7775 kN; a larger section or higher grade is required, although S460 would save 76.2% in weight versus the quoted S355 option.

[p2521] 65  C107

[p2522] Original problem summary

[p2523] Verify the specified staircase support beam. The beam is a single channel, simply supported between columns. The flight of stairs lands between A and C and restrains the top flange there. The top flange is unrestrained between B and C. The overall span is 4.2 m.

[p2524] Response source

[p2525] Supplementary response Question 31. Intended original case C107.

[p2526] Compiled response

[p2527] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2528] Step 1: flange ; web ; Class 1.

[p2529] Step 2: ; 

[p2530] Step 3: curve a: , ; , 

[p2531] Step 4:  kN;  kNm

[p2532] Step 5:  (minimum)

[p2533] Step 6: 

[p2534]  (OK)

[p2535] Conclusion: The UC 356×368×202 in S355 has ample resistance (88% reserve).

[p2536] 66  C097

[p2537] Original problem summary

[p2538] Verify the specified unprotected rectangular hollow section under axial load and bending at ambient temperature and for 30 minutes fire resistance.

[p2539] Response source

[p2540] Supplementary response Question 32. Intended original case C097.

[p2541] Compiled response

[p2542] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2543] Step 1: flange ; web ; Class 1.

[p2544] Step 2: ;  (as stated,  mm,  mm,  mm)

[p2545] Step 3: curve a: , ; , 

[p2546] Step 4:  kN;  kNm

[p2547] Step 5: ;  limited to 0.6

[p2548] Step 6: 

[p2549]  (OK); out-of-plane check (Eq. 6.62) not evaluated.

[p2550] Conclusion: The UC 305×305×198 in S355 is stated as suitable based on the major-axis assessment.

[p2551] 67  C055

[p2552] Original problem summary

[p2553] Design a fully welded hollow-section roof truss for a roof accessible only for normal maintenance and repair. The span is 14 m and the pitch is 15°. The snow load obtained from BS EN 1991-1-3 is less than 0.6 kN/m², so the characteristic imposed roof load is taken from BS EN 1991-1-1 and its National Annex. Hollow sections are used for the tension chord, rafters and internal members. Loads are concentrated at the joints; all joints are assumed pinned in the analysis, so members carry axial forces only.

[p2554] Response source

[p2555] Supplementary response Question 33. Intended original case C055.

[p2556] Compiled response

[p2557] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2558] Step 1: ; flange ; web ; Class 1.

[p2559] Step 2:  mm: ;  mm: 

[p2560] Step 3: curve b: , ; , 

[p2561] Step 4:  kN;  kNm

[p2562] Step 5: ; 

[p2563] Step 6: ;  (OK)

[p2564] Conclusion: The HD 400×1202 in S460 is stated to be suitable (46% reserve).

[p2565] 68  C008

[p2566] Original problem summary

[p2567] The beam has moment-resisting end connections and carries concentrated loads, together with a uniformly distributed load. The intermediate concentrated loads are applied through the bottom flange and do not provide lateral-torsional restraint. Verify the specified UKC beam in S355 steel at ULS.

[p2568] Response source

[p2569] Supplementary response Question 34. Intended original case C008.

[p2570] Compiled response

[p2571] Adopted design route: EN 1993-1-1 §6.2.5 (bending); EN 1993-1-5 (shear).

[p2572] Step 1: flange  (Class 2); web  (Class 3); Class 3.

[p2573] Step 2:  kNm

[p2574] Step 3: Flange buckling – ;  (fully effective)

[p2575] Step 4: Shear –  mm²; 

[p2576] ; 

[p2577]  kN;  kN

[p2578] Step 5:  kN – no moment reduction.

[p2579] Conclusion: The IPE 500 in S460 is stated to be suitable for the applied bending and 600 kN shear.

[p2580] 69  C006

[p2581] Original problem summary

[p2582] The beam has moment-resisting end connections and carries concentrated loads. The intermediate concentrated loads are applied through the bottom flange and do not provide lateral-torsional restraint. Verify the specified beam in S275 steel at ULS.

[p2583] Response source

[p2584] Supplementary response Question 35. Intended original case C006.

[p2585] Compiled response

[p2586] Adopted design route: EN 1993-1-1 Section 6.3.1.

[p2587] Step 1:  (stated Class 4)

[p2588] Step 2: Effective area (EN 1993-1-6 §8.5.2) – ; ; 

[p2589] ; ; 

[p2590] ;  mm²

[p2591] Step 3:  kN;  (as stated)

[p2592] Step 4: curve c: ; 

[p2593] Step 5:  kN  kN (FAILS)

[p2594] Conclusion: The CHS 273×6.3 in S355 is stated not to have adequate compression resistance.

[p2595] 70  C080

[p2596] Original problem summary

[p2597] Consider inner column E-3 at the base level of the case-study office building. The column is 4.335 m long, with HEB 340 section in S355 steel. The normal-temperature axial compression is 3326.0 kN. It is heated on all four sides and requires 90 minutes of standard-fire resistance, R90.

[p2598] Response source

[p2599] Supplementary response Question 36. Intended original case C080.

[p2600] Compiled response

[p2601] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2602] Step 1: flange  (Class 2); web ; stated Class 2.

[p2603] Step 2:  mm: ;  mm: 

[p2604] Step 3: curve b: , ; curve c: , 

[p2605] Step 4:  kN;  kNm

[p2606] Step 5: : ; 

[p2607] Step 6: ;  (OK)

[p2608] Conclusion: Considering in-plane actions only, the welded 400×300×10 I-section is stated to be adequate; minor-axis buckling () should also be checked and is expected to govern.

[p2609] 71  C003

[p2610] Original problem summary

[p2611] A portal-frame building, 9 m wide, 5 m high and 15 m long, is braced in one of the end bays by cross-bracing, as described below. The bracing system provides lateral restraint to six roof beams. The roof beams are all 356 × 171 × 51 UKB sections and the bracing members are CHS 114 × 5.0 sections.

[p2612] Response source

[p2613] Supplementary response Question 37. Intended original case C003.

[p2614] Compiled response

[p2615] Adopted design route: EN 1993-1-1 Section 6.3.1.

[p2616] Step 1: outstand  (stated Class 4)

[p2617] Step 2: Effective area (EN 1993-1-5 §4.4) – ; 

[p2618] ;  mm

[p2619]  mm² per angle;  mm²;  mm²;  mm²

[p2620] Step 3:  mm⁴;  mm; 

[p2621] Step 4: curve c: ; 

[p2622] Step 5:  kN  kN (OK)

[p2623] Conclusion: The built-up 65×65×5 angle section is stated to be adequate (21% reserve).

[p2624] 72  C090

[p2625] Original problem summary

[p2626] Verify the safety of the first-storey beam-column of the case-study building. Its length is 4.335 m and its section is HEB 320 in S355 steel. The structural-analysis envelopes for the load combinations are described below.

[p2627] Response source

[p2628] Supplementary response Question 38. Intended original case C090.

[p2629] Compiled response

[p2630] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2631] Step 1: flange ; web ; Class 2.

[p2632] Step 2:  mm: ; 

[p2633] Step 3: curve b: , ; curve c: , 

[p2634] Step 4:  kN;  kNm

[p2635] Step 5: : ; 

[p2636] Step 6: ;  (FAILS)

[p2637] Conclusion: The welded 300×200×6 I-section in S275 is dramatically undersized; a heavier section and/or shorter unbraced length is required.

[p2638] 73  C079

[p2639] Original problem summary

[p2640] Consider a HEB 340 profile heated on four sides by the standard fire curve ISO 834.

[p2641] Response source

[p2642] Supplementary response Question 39. Intended original case C079.

[p2643] Compiled response

[p2644] Adopted design route: EN 1993-1-1 Section 6.3.1.

[p2645] Step 1:  (stated Class 3)

[p2646] Step 2:  kN

[p2647] Step 3:  mm; 

[p2648] Step 4: curve c: ; 

[p2649] Step 5:  kN  kN (OK)

[p2650] Conclusion: The CHS 159×4.0 in grade 1.4401 is stated to be adequate (26% reserve).

[p2651] 74  C108

[p2652] Original problem summary

[p2653] Verify the adequacy of the non-bearing column splice connecting a 203 × 203 × 60 UKC upper section to a 254 × 254 × 89 UKC lower section.

[p2654] Response source

[p2655] Supplementary response Question 40. Intended original case C108.

[p2656] Compiled response

[p2657] Adopted design route: EN 1993-1-4 Section 5.6, plate girders.

[p2658] Step 1:  (Class 4)

[p2659] Step 2: ;  N/mm²; ; 

[p2660] ; 

[p2661]  kN; ;  kN  kN (OK)

[p2662] Step 3: Flange buckling –  N/mm²;  (fully effective)

[p2663] Conclusion: The stainless steel plate girder is stated to resist the applied shear without intermediate web stiffeners.

[p2664] 75  C039

[p2665] Original problem summary

[p2666] Verify a fixed bolted cover plate splice connecting two S275 457 × 191 × 67 UKB beams. The splice transfers shear, axial compression and major axis bending and must remain non slip at serviceability as a Category B connection. It is near a restraint and carries no additional strut action moment.

[p2667] Response source

[p2668] Supplementary response Question 41. Intended original case C039.

[p2669] Compiled response

[p2670] Adopted design route: EN 1993-1-4 Section 5.5; EN 1993-1-3 §6.1.5.

[p2671] Step 1: outstand ; web ; stated Class 3.

[p2672] Step 2:  mm²,  mm⁴,  mm³; effective properties taken equal to gross.

[p2673] Step 3:  kN;  kNm

[p2674] Step 4:  kN (as stated); ; ; 

[p2675] ; ; 

[p2676] Step 5:  (OK)

[p2677] Conclusion: The 150×47×16 lipped channel in grade 1.4301 is stated to be adequate (57% reserve).

[p2678] 76  C041

[p2679] Original problem summary

[p2680] Verify the local resistance of a single sided welded beam to column connection. The column flanges are restrained in position by other steelwork. The design actions are MEd=170 kNm and VEd=57 kN. Check the unstiffened tension and compression components, column web panel shear and the fixed tension and compression stiffeners.

[p2681] Response source

[p2682] Supplementary response Question 42. Intended original case C041.

[p2683] Compiled response

[p2684] Adopted design route: EN 1993-1-4 Section 5.5; EN 1993-1-3 §6.1.5.

[p2685] Step 1: outstand ; web ; stated Class 4.

[p2686] Step 2:  mm²; flange , ,  mm²

[p2687] Web: , , ; ;  mm²

[p2688]  mm²;  mm³

[p2689] Step 3:  kN;  kNm

[p2690] Step 4:  kN,  kN; , ; , 

[p2691] ; ; 

[p2692] Step 5:  (FAILS)

[p2693] Conclusion: The RHS 100×100×6 in grade 1.4462 is stated to be inadequate under compression and biaxial bending; a larger section is required.

[p2694] 77  C110

[p2695] Original problem summary

[p2696] Verify two fixed weld arrangements joining a steel tension rod to a steel plate under an applied tensile force of 200 kN. Check the rod gross section and the weld arrangements. Option 1 uses an eccentric flare bevel groove weld arrangement. Option 2 uses a slotted rod with four effective longitudinal fillet weld runs.

[p2697] Response source

[p2698] Supplementary response Question 43. Intended original case C110.

[p2699] Compiled response

[p2700] Adopted design route: EN 1993-1-1 Section 6.3.

[p2701] Step 1: flange ; web ; stated Class 4.

[p2702] Step 2: flange , ,  mm,  mm²

[p2703] Web ; ;  mm²

[p2704]  mm²;  mm³

[p2705] Step 3:  kN;  kNm

[p2706] Step 4:  mm;  kN;  kN; ; 

[p2707] Step 5: curve b: , ; curve c: , 

[p2708] Step 6: ; ;  (FAILS)

[p2709] Conclusion: The IPE 400 in S355 is stated to be inadequate; a heavier section or shorter buckling length is required.

[p2710] 78  C111

[p2711] Original problem summary

[p2712] Verify the connecting plate, single bolt connection and support attachment welds in a tension rod and turnbuckle assembly carrying 80 kN. This task covers the stated plate bolt and weld checks. It does not determine the proprietary turnbuckle rating, threaded rod resistance or overall supporting member resistance.

[p2713] Response source

[p2714] Supplementary response Question 44. Intended original case C111.

[p2715] Compiled response

[p2716] Adopted design route: EN 1993-1-1 Section 6.3.

[p2717] Step 1: ; Class 1.

[p2718] Step 2:  kN;  kNm

[p2719] Step 3:  mm,  mm; 

[p2720] Step 4: curve a: ; 

[p2721] Step 5:  (taken equal to );  kNm

[p2722] Step 6: ; 

[p2723]  (FAILS)

[p2724] Conclusion: The CHS 273×10.0 in S355 is stated to be inadequate; a larger section is required.

[p2725] 79  C112

[p2726] Original problem summary

[p2727] Check the local effect of a stiffening plate added to an extended fin plate. Assess the fin plate classification, local nominal moment resistance and specified attachment welds for a vertical shear of 100 kN. The required nominal moment criterion is first yield of the elastic L section; report ideal plastic resistance only as supplementary information. Treat this as a fixed detail verification, not a redesign exercise. The bolt group and overall beam resistance are outside this local scope. The fixed revised detail has a 10 mm S275 fin plate and a 12 mm S275 stiffener. The supporting member is an S355 UB 457 × 152 × 67. The fin plate is 290 mm deep with four holes in one vertical line at 60 mm pitch and a 55 mm upper end distance.

[p2728] Response source

[p2729] Supplementary response Question 45. Intended original case C112.

[p2730] Compiled response

[p2731] Adopted design route: EN 1993-1-1 Section 6.3.3.

[p2732] Step 1: flange ; web ; Class 1.

[p2733] Step 2:  kN;  kN;  kN;  kNm

[p2734] Step 3:  kN;  kNm

[p2735] Step 4: ;  kNm;  (as stated)

[p2736] Curve c: ; ;  kNm

[p2737] Step 5:  (FAILS)

[p2738] Conclusion: The RHS 250×150×16 in S460 is highly inadequate for the 10 m span without modification.

[p2739] 80  C114

[p2740] Original problem summary

[p2741] Verify the developed bolted component checks for a hybrid beam splice with a welded upper flange and bolted web and lower flange. Check action distribution, bolt slip and bearing, the perforated tension flange and web splice resistance. The upper flange weld and a complete connection resistance classification are outside the numerical scope developed here.

[p2742] Response source

[p2743] Supplementary response Question 46. Intended original case C114.

[p2744] Compiled response

[p2745] Adopted design route: EN 1993-1-1 Section 6.3.1.

[p2746] Step 1: outstand  (stated Class 3)

[p2747] Step 2:  mm²

[p2748] Step 3:  mm;  mm⁴;  mm; 

[p2749] Step 4: curve b: ; 

[p2750] Step 5:  kN  kN (FAILS)

[p2751] Conclusion: The 65×65×5 angle in S235 is dramatically undersized.

[p2752] 81  C115

[p2753] Original problem summary

[p2754] Verify the fixed double fin plate beam connection component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check the long plate and local secondary web shear and bending interaction. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification. The 430 mm plate height, six-bolt count,60 mm pitch and explicitly marked lower 50 mm end distance govern the geometry; the upper end distance is derived.

[p2755] Response source

[p2756] Supplementary response Question 47. Intended original case C115.

[p2757] Compiled response

[p2758] Adopted design route: EN 1993-1-8 Section 3.

[p2759] Step 1: Bolt shear –  kN; outer  kN; inner  kN;  kN  kN (OK)

[p2760] Step 2: Bearing –  (end and inner); ;  kN; beam web and fin plate  kN  kN (OK)

[p2761] Step 3: Block tearing (beam web) –  mm²;  mm²

[p2762]  kN;  kN;  kN (OK)

[p2763] Step 4: Welds –  mm:  N/mm;  mm;  kN  kN (OK)

[p2764] Conclusion: The connection with 6 mm welds is stated to just resist the 500 kN shear.

[p2765] 82  C116

[p2766] Original problem summary

[p2767] Verify the fixed equal depth moment joint component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check secondary web shear, the secondary flange force and the selected lower flange weld. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

[p2768] Response source

[p2769] Supplementary response Question 48. Intended original case C116.

[p2770] Compiled response

[p2771] Adopted design route: EN 1993-1-8 Section 7 (hollow section joints); EN 1993-1-1 §6.2.3.

[p2772] Step 1: Welded:  kN  kN (OK). Bolted:  mm²;  kN  kN (FAILS)

[p2773] Step 2: Block tearing –  kN (OK)

[p2774] Step 3: CHS joint (Table 7.1) – ;  mm; ; 

[p2775] Chord face:  kN (as stated)

[p2776] Punching shear:  kN; chord web:  kN; brace:  kN

[p2777] Governing:  kN (OK); chord  kN (not required)

[p2778] Conclusion: Use the welded connection; the bolted alternative needs a larger angle.

[p2779] 83  C117

[p2780] Original problem summary

[p2781] Verify the fixed unequal depth moment joint with connecting plate component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check local secondary web shear, flange force, the selected lower flange weld and local classification of the fixed bottom connecting plate. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

[p2782] Response source

[p2783] Supplementary response Question 49. Intended original case C117.

[p2784] Compiled response

[p2785] Adopted design route: EN 1993-1-1 Section 6.3.2.

[p2786] Step 1: flange ; web ; Class 1.

[p2787] Step 2:  kNm

[p2788] Step 3:  mm² (as stated);  kN  kN

[p2789] Step 4:  – no reduction.

[p2790] Step 5: ;  kNm; 

[p2791] Step 6: curve b: ; 

[p2792] Step 7:  kNm  kNm (OK)

[p2793] Conclusion: The IPE 450 in S355 is stated to be suitable for the 6 m span.

[p2794] 84  C118

[p2795] Original problem summary

[p2796] Verify the fixed welds between the tension diagonal and chord, the chord web under the local transverse load, and the selected paired chord stiffeners. The task checks supplied components and does not select a new truss or certify the complete truss system. The diagonal-to-diagonal full penetration weld is a specified detail, not a numerically assessed component.

[p2797] Response source

[p2798] Supplementary response Question 50. Intended original case C118.

[p2799] Compiled response

[p2800] Adopted design route: EN 1993-1-1 Section 6.3.

[p2801] Step 1: Loads –  kN/m; ; ;  kN/m

[p2802]  kNm/m

[p2803]  kNm (as stated)

[p2804] Step 2:  kNm  kNm (OK)

[p2805] Step 3: Torsional buckling –  mm⁴ (as stated); ;  mm

[p2806]  kN; ; ; 

[p2807]  kNm

[p2808] Step 4: LTB –  kNm; ; curve c: , ;  kNm

[p2809] Step 5:  kNm  kNm (OK)

[p2810] Conclusion: The 250×150×8 RHS is stated to be suitable.

[p2811] 85  C119

[p2812] Original problem summary

[p2813] Verify the fixed haunched moment joint shear component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check the secondary web and haunch shear resistance and the haunch shear buckling resistance. The supplied lower flange weld is also checked. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

[p2814] Response source

[p2815] Supplementary response Question 51. Intended original case C119.

[p2816] Compiled response

[p2817] Adopted design route: EN 1993-1-1 Section 6.3.3, members in bending and axial compression.

[p2818] Step 1: Classification (Table 5.2) – web ; flange ; Class 1.

[p2819] Step 2: Cross-section resistances –  kN;  kNm

[p2820] Step 3: Slenderness –  mm: ; 

[p2821] Step 4: curve a: , ; , 

[p2822] Step 5: Equivalent moment factor (Table B.3) – , non-sway: 

[p2823] Step 6: Interaction (Eq. 6.61) –  (continuous lateral restraint)

[p2825]  (OK); the out-of-plane check (Eq. 6.62) gives lower utilisation.

[p2826] Conclusion: The IPE 450 is Class 1, with low flexural and lateral-torsional buckling risk over 4 m; utilisation 72% (28% reserve). The S355 IPE 450 is adequate.

[p2827] 86  C121

[p2828] Original problem summary

[p2829] Verify the fixed bracing attachment in tension: bolt shear and bearing, tab plate gross and net tension and block tearing, gusset plate tension, and the tab to brace weld. The brace action is tensile; compression buckling is outside this task. The eccentric gusset to column C-shaped weld is included. Overall column member resistance is outside this component verification.

[p2830] Response source

[p2831] Supplementary response Question 52. Intended original case C121.

[p2832] Compiled response

[p2833] Adopted design route: EN 1993-1-1 Section 6.3, compression member stability.

[p2834] Step 1: outstand  (stated Class 3)

[p2835] Step 2:  mm² (fully effective)

[p2836] Step 3:  mm (pinned);  mm⁴;  mm

[p2837]  (governing axis)

[p2838] Step 4: curve b: ; 

[p2839] Step 5:  kN  kN (FAILS)

[p2840] Conclusion: The 65×65×5 angle is Class 3 with no local buckling reduction but is susceptible to flexural buckling over 3.6 m;  kN is below the 135 kN compression, so the S235 angle is inadequate and a larger section is required.

[p2841] 87  C122

[p2842] Original problem summary

[p2843] Verify the fin plate attachment weld under the specified vertical shear and eccentricity, and verify the supporting stiffener plate punching-shear hierarchy condition. The hierarchy check identifies which plate mechanism occurs first; it does not determine a complete tying-force capacity.

[p2844] Response source

[p2845] Supplementary response Question 53. Intended original case C122.

[p2846] Compiled response

[p2847] Adopted design route: EN 1993-1-8 Section 3 (bolted connections) and Section 7 (welded hollow section lattice joints).

[p2848] Step 1: Bolt shear (Table 3.4) – M16 8.8, single shear:  kN

[p2849]  kN  kN (OK)

[p2850] Step 2: Bearing (Table 3.4) –  mm; ; 

[p2851]  kN

[p2852] Plate (10 mm) and angle leg (10 mm):  (OK)

[p2853] Step 3: Block tearing (§3.10.2) –  mm²;  mm²

[p2854]  kN;  kN;  kN (OK)

[p2855] Step 4: Chord resistance (Section 7) –  (Class 1)

[p2856]  kN;  kN  kN (OK), with  taken for a 90° T-joint.

[p2857] Conclusion: Bolt shear and bearing are adequate; block tearing resistance of the angle leg is 483.2 kN  kN; the CHS chord does not govern. The bolted connection is stated to transfer the 440 kN safely.

[p2858] 88  C123

[p2859] Original problem summary

[p2860] Verify the bottom-flange partial-penetration butt weld for the reversed moment case, and the beam-web shear resistance with access cuts at both flanges. Both flanges are welded and the web is bolted. The assessed scope is the bottom-flange weld and the local beam-web shear section.

[p2861] Response source

[p2862] Supplementary response Question 54. Intended original case C123.

[p2863] Compiled response

[p2864] Adopted design route: EN 1993-1-1 Section 6.2, cross-section resistance.

[p2865] Step 1: Plate classification (EN 1993-1-5 Tables 4.1/4.2) –  (no effective width reduction); web also fully effective.

[p2866] Step 2: Resistances

[p2867]  kNm

[p2868]  kN

[p2869]  kN

[p2870] Step 3: Shear-bending (§6.2.8) – : no reduction of moment resistance.

[p2871] Step 4: Axial force (§6.2.9) – : axial effect negligible.

[p2872] Step 5: Local load (EN 1993-1-5 Section 6) – flange at load point  (Class 1)

[p2873] ;  (as stated)

[p2874]  mm

[p2875]  mm  mm (OK)

[p2876] Conclusion: Flanges and web of the S460 I-section are fully effective; plastic moment, shear and axial resistances satisfy the loads, shear and axial force do not reduce the moment resistance, and the web thickness is adequate under the concentrated load without transverse stiffeners.

[p2877] 89  C124

[p2878] Original problem summary

[p2879] Determine the resistance of the one-sided beam-to-column joint with a single supplementary column-web plate. Verify the fixed plate dimensions, recalculate web shear, tension and compression, assemble bolt-row forces and determine joint moment resistance. Assess the specified supplementary-plate weld detail. No design moment is supplied; determine the resistance of the fixed joint.

[p2880] Response source

[p2881] Supplementary response Question 55. Intended original case C124.

[p2882] Compiled response

[p2883] Adopted design route: EN 1993-1-1 Section 6.3, compression member stability.

[p2884] Step 1:  (stated Class 4)

[p2885] Step 2: Effective area (EN 1993-1-6 §8.5.2) – , with

[p2887] Imperfection amplitude  mm: ; ; 

[p2888]  with  (EN 1993-1-6 Table D.1), 

[p2889] ; 

[p2890]  mm²

[p2891] Step 3:  mm (pinned);  kN

[p2892]  (as stated)

[p2893] Step 4: curve c: ; 

[p2894] Step 5:  kN  kN (OK)

[p2895] Conclusion: The CHS 273×6.3 is Class 4 with significant local buckling ( = 14.7% of gross area) and  over 5 m, but  kN still exceeds 80 kN; the S355 section is stated to be usable but close to its limit.


Table 1


Sequence | Original ID | Supplement Q

1 | C001 | Earlier response

2 | C013 | Earlier response

3 | C014 | Earlier response

4 | C022 | Earlier response

5 | C024 | 1

6 | C025 | Earlier response

7 | C026 | Earlier response

8 | C028 | Earlier response

9 | C029 | Earlier response

10 | C030 | Earlier response

11 | C031 | Earlier response

12 | C032 | Earlier response

13 | C033 | Earlier response

14 | C050 | Earlier response

15 | C051 | Earlier response

16 | C057 | Earlier response

17 | C059 | Earlier response

18 | C061 | Earlier response

19 | C062 | Earlier response

20 | C063 | Earlier response

21 | C075 | 2

22 | C076 | 3

23 | C078 | Earlier response

24 | C086 | Earlier response

25 | C005 | Earlier response

26 | C007 | Earlier response

27 | C009 | Earlier response

28 | C011 | Earlier response

29 | C012 | Earlier response

30 | C015 | Earlier response

31 | C017 | 4

32 | C019 | Earlier response

33 | C020 | Earlier response

34 | C027 | Earlier response

35 | C035 | Earlier response

36 | C038 | 5

37 | C047 | Earlier response

38 | C048 | Earlier response

39 | C049 | 6

40 | C052 | 7

41 | C054 | 8

42 | C058 | Earlier response

43 | C064 | 9

44 | C065 | 10

45 | C085 | 11

46 | C088 | 12

47 | C091 | 13

48 | C094 | 14

49 | C095 | 15

50 | C096 | 16

51 | C002 | 17

52 | C040 | 18

53 | C087 | 19

54 | C089 | 20

55 | C101 | 21

56 | C102 | 22

57 | C103 | 23

58 | C104 | 24

59 | C093 | 25

60 | C105 | 26

61 | C106 | 27

62 | C016 | 28

63 | C046 | 29

64 | C066 | 30

65 | C107 | 31

66 | C097 | 32

67 | C055 | 33

68 | C008 | 34

69 | C006 | 35

70 | C080 | 36

71 | C003 | 37

72 | C090 | 38

73 | C079 | 39

74 | C108 | 40

75 | C039 | 41

76 | C041 | 42

77 | C110 | 43

78 | C111 | 44

79 | C112 | 45

80 | C114 | 46

81 | C115 | 47

82 | C116 | 48

83 | C117 | 49

84 | C118 | 50

85 | C119 | 51

86 | C121 | 52

87 | C122 | 53

88 | C123 | 54

89 | C124 | 55