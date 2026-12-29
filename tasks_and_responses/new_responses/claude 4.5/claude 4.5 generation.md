[p2] Eurocode 3 Steel Design Verification

[p3] Worked solutions to 20 problems

[p5] Beams BM1–BM5  ·  Columns CO1–CO5  ·  Beam-columns BC1–BC5  ·  Connections CN1–CN5

[p6] BS EN 1993-1-1 and BS EN 1993-1-8 with UK National Annexes  ·  SCI P363 section properties  ·  SCI P358 simple-joint design model

[p8] Consolidated edition, 11 December 2026

[p9] This edition supersedes the four solution files issued earlier; the corrections are listed in the Appendix.

[p10] Summary of Results

[p11] All 20 members and joints are adequate for the specified design actions. Utilisation is the design action effect divided by the design resistance; a value of 1.000 or less satisfies the check. Click a problem number to jump to its solution. Rows marked “revised” differ from the earlier solution files (see the Appendix).

[p13] Design Basis

[p14] Codes and Guidance

[p15] BS EN 1993-1-1:2005+A1:2014 and UK National Annex — cross-section and member resistance.

[p16] BS EN 1993-1-8:2005 and UK National Annex — design of joints.

[p17] BS EN 10025-2 (hot-rolled sections and plates) and BS EN 10210-1 (hot-finished hollow sections) — material strengths.

[p18] SCI P363 (the “Blue Book”) — section properties.

[p19] SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3 — design model for fin plates, flexible end plates and bearing column splices.

[p20] NCCI SN003 — C1 factors for the elastic critical moment Mcr.

[p21] Partial Factors (UK National Annexes)

[p23] Materials

[p25] E = 210 000 MPa and G = E/[2(1 + ν)] = 80 769 MPa. Part A uses the rounded value G = 81 000 MPa; the difference has no effect on any result.

[p26] M20 class 8.8 bolts: d0 = 22 mm, As = 245 mm2, fub = 800 MPa; Fv,Rd = 94.1 kN per shear plane (threads in the shear plane) and Ft,Rd = 141.1 kN.

[p27] Conventions

[p28] Utilisation = design action effect ÷ design resistance; a value of 1.0 or less is adequate.

[p29] Units are kN, kNm, mm and MPa unless stated otherwise.

[p30] Each solution follows the section headings of its task prompt (2.1, 2.2, …).

[p31] Part A — Beams (BM1–BM5)

[p32] All checks to BS EN 1993-1-1:2005 with the UK National Annex. γM0 = γM1 = 1.00 (UK NA). E = 210 000 MPa; G = 81 000 MPa. Section properties from SCI P363.

[p33] BM1 — 457 × 191 × 67 UKB in S275: floor beam with deck restraint

[p34] Problem.  A 457 × 191 × 67 UKB in S275 spans 7.2 m between simple supports and carries a uniformly distributed design load. The compression (top) flange is laterally restrained by the floor deck at 600 mm centres. At ULS, My,Ed = 330 kNm at mid-span and Vz,Ed = 185 kN at the supports.

[p35] 2.1 Section and Material Properties

[p37] Material: S275 with tf = 12.7 mm ≤ 16 mm → fy = 275 MPa (BS EN 10025-2, Table 7).

[p38] ε = √(235/fy) = √(235/275) = 0.924

[p39] 2.2 Cross-Section Classification

[p40] Flange — outstand in compression (Table 5.2)

[p41] cf = (b − tw − 2r)/2 = (189.9 − 8.5 − 20.4)/2 = 80.5 mm

[p42] cf/tf = 80.5/12.7 = 6.34 ≤ 9ε = 8.32 → Class 1

[p43] Web — internal part in bending (Table 5.2)

[p44] cw/tw = d/tw = 407.6/8.5 = 47.95 ≤ 72ε = 66.56 → Class 1

[p45] Overall cross-section: Class 1.

[p46] 2.3 Shear Resistance

[p47] Shear area for a rolled I-section loaded parallel to the web (Cl. 6.2.6(3)(a)):

[p48] Av = A − 2btf + (tw + 2r)tf = 8 550 − 2 × 189.9 × 12.7 + (8.5 + 20.4) × 12.7 = 4 092 mm2

[p49] ηhwtw = 1.0 × (453.4 − 2 × 12.7) × 8.5 = 1.0 × 428.0 × 8.5 = 3 638 mm2 < 4 092 mm2 (η = 1.0, UK NA) → Av = 4 092 mm2

[p50] Vpl,Rd = Av(fy/√3)/γM0 = 4 092 × 275/√3 = 649.7 kN   (Eq. 6.18)

[p51] Vz,Ed/Vpl,Rd = 185/649.7 = 0.285 ≤ 1.0 → OK

[p52] Shear buckling (Cl. 6.2.6(6)): hw/tw = 428.0/8.5 = 50.4 ≤ 72ε/η = 66.6 → no shear-buckling check required.

[p53] 2.4 Bending Resistance and Shear Interaction

[p54] Vz,Ed = 185 kN ≤ 0.5Vpl,Rd = 324.9 kN → low shear; no reduction of the bending resistance is needed (Cl. 6.2.8(2)).

[p55] Mc,y,Rd = Wpl,yfy/γM0 = 1 471 × 103 × 275 × 10−6 = 404.5 kNm   (Eq. 6.13, Class 1)

[p56] My,Ed/Mc,y,Rd = 330/404.5 = 0.816 ≤ 1.0 → OK

[p57] 2.5 Lateral-Torsional Buckling

[p58] The deck restrains the compression flange at 600 mm centres, so each 600 mm segment is treated as an unrestrained length with fork conditions (k = kw = 1.0). The moment hardly varies over 600 mm, so C1 = 1.0 is adopted (conservative).

[p59] π2EIz/L2 = π2 × 210 000 × 1 452 × 104/6002 = 8.360 × 107 N

[p60] Iw/Iz = 0.705 × 1012/(1 452 × 104) = 48 554 mm2

[p61] L2GIt/(π2EIz) = 6002 × 81 000 × 37.1 × 104/(π2 × 210 000 × 1 452 × 104) = 360 mm2

[p62] Mcr = C1(π2EIz/L2)√(Iw/Iz + L2GIt/π2EIz) = 1.0 × 8.360 × 107 × √(48 554 + 360) = 1.849 × 1010 N·mm = 18 490 kNm

[p63] λ̄LT = √(Wpl,yfy/Mcr) = √(1 471 × 103 × 275/1.849 × 1010) = 0.148

[p64] λ̄LT = 0.148 ≤ λ̄LT,0 = 0.4 (UK NA to Cl. 6.3.2.3) → χLT = 1.0; lateral-torsional buckling effects may be ignored (Cl. 6.3.2.2(4)).

[p65] Mb,Rd = Mc,y,Rd = 404.5 kNm → My,Ed/Mb,Rd = 0.816

[p66] 2.6 Governing Resistance and Conclusion

[p68] Governing check: bending resistance (LTB not critical), utilisation 0.816. The 457 × 191 × 67 UKB in S275 is ADEQUATE.

[p69] BM2 — 533 × 210 × 92 UKB in S275: LTB with the kc method

[p70] Problem.  A 533 × 210 × 92 UKB in S275 spans 6.0 m between simple supports and is restrained laterally and torsionally only at the supports. The uniformly distributed load is applied to the top flange through a connection that does not move with the flange, so it is not destabilising. At ULS, My,Ed = 360 kNm at mid-span and Vz,Ed = 240 kN at the supports. Use the kc method of Table 6.6.

[p71] 2.1 Section and Material Properties

[p73] Material: S275 with tf = 15.6 mm ≤ 16 mm → fy = 275 MPa (BS EN 10025-2, Table 7); ε = 0.924.

[p74] 2.2 Cross-Section Classification

[p75] Flange: cf = (209.3 − 10.1 − 25.4)/2 = 86.9 mm; cf/tf = 86.9/15.6 = 5.57 ≤ 9ε = 8.32 → Class 1

[p76] Web (bending): cw/tw = 476.5/10.1 = 47.2 ≤ 72ε = 66.6 → Class 1

[p77] Overall cross-section: Class 1.

[p78] 2.3 Shear Resistance

[p79] Av = A − 2btf + (tw + 2r)tf = 11 700 − 2 × 209.3 × 15.6 + (10.1 + 25.4) × 15.6 = 5 724 mm2   (Cl. 6.2.6(3)(a))

[p80] ηhwtw = 1.0 × 501.9 × 10.1 = 5 069 mm2 < 5 724 mm2 → Av = 5 724 mm2

[p81] Vpl,Rd = 5 724 × 275/√3 = 908.8 kN → Vz,Ed/Vpl,Rd = 240/908.8 = 0.264 → OK

[p82] Shear buckling: hw/tw = 501.9/10.1 = 49.7 ≤ 72ε/η = 66.6 → not required.

[p83] 2.4 Bending Resistance and Shear Interaction

[p84] Vz,Ed = 240 kN ≤ 0.5Vpl,Rd = 454.4 kN → low shear; no reduction (Cl. 6.2.8(2)).

[p85] Mc,y,Rd = Wpl,yfy/γM0 = 2 360 × 103 × 275 × 10−6 = 649.0 kNm

[p86] My,Ed/Mc,y,Rd = 360/649.0 = 0.555 → OK

[p87] 2.5 Lateral-Torsional Buckling

[p88] Unrestrained length L = 6 000 mm with fork supports (k = kw = 1.0). The load is not destabilising, so no load-height term is included in Mcr. For a simply supported span under UDL, C1 = 1.132 (NCCI SN003).

[p89] Curve selection (Cl. 6.3.2.3, UK NA): rolled I-section with h/b = 533.1/209.3 = 2.55 (2 < h/b ≤ 3.1) → curve c, αLT = 0.49; λ̄LT,0 = 0.4, β = 0.75.

[p90] π2EIz = π2 × 210 000 × 2 389 × 104 = 4.952 × 1013 N·mm2 → π2EIz/L2 = 4.952 × 1013/6 0002 = 1.375 × 106 N

[p91] Iw/Iz = 1.60 × 1012/(2 389 × 104) = 66 970 mm2

[p92] L2GIt/(π2EIz) = 6 0002 × 81 000 × 75.7 × 104/4.952 × 1013 = 44 580 mm2

[p93] Mcr = 1.132 × 1.375 × 106 × √(66 970 + 44 580) = 1.132 × 1.375 × 106 × 334.0 = 5.200 × 108 N·mm = 520.0 kNm

[p94] λ̄LT = √(Wpl,yfy/Mcr) = √(649.0/520.0) = 1.117 > 0.4 → LTB check required

[p95] ΦLT = 0.5[1 + αLT(λ̄LT − λ̄LT,0) + βλ̄LT2] = 0.5[1 + 0.49 × (1.117 − 0.4) + 0.75 × 1.1172] = 1.144

[p96] χLT = 1/[ΦLT + √(ΦLT2 − βλ̄LT2)] = 1/[1.144 + √(1.308 − 0.936)] = 0.570   (≤ 1.0 and ≤ 1/λ̄LT2 = 0.801)

[p97] Modification for moment distribution — kc method (Cl. 6.3.2.3(2), Table 6.6)

[p98] kc = 0.94 (simply supported, UDL)

[p99] f = 1 − 0.5(1 − kc)[1 − 2(λ̄LT − 0.8)2] = 1 − 0.5 × 0.06 × [1 − 2 × (1.117 − 0.8)2] = 0.976

[p100] χLT,mod = χLT/f = 0.570/0.976 = 0.584   (≤ 1.0 and ≤ 0.801)

[p101] Mb,Rd = χLT,modWpl,yfy/γM1 = 0.584 × 649.0 = 379.2 kNm

[p102] My,Ed/Mb,Rd = 360/379.2 = 0.949 ≤ 1.0 → OK

[p103] 2.6 Governing Resistance and Conclusion

[p105] Governing check: lateral-torsional buckling, utilisation 0.949. The 533 × 210 × 92 UKB in S275 is ADEQUATE.

[p106] BM3 — 406 × 178 × 60 UKB in S355: beam with third-point loads

[p107] Problem.  A 406 × 178 × 60 UKB in S355 spans 8.0 m and supports two secondary beams at the third points, each applying a design point load of 112.5 kN and providing lateral and torsional restraint at its load point. At ULS, My,Ed = 300 kNm (constant between the load points) and Vz,Ed = 112.5 kN.

[p108] 2.1 Section and Material Properties

[p110] Material: S355 with tf = 12.8 mm ≤ 16 mm → fy = 355 MPa (BS EN 10025-2, Table 7).

[p111] ε = √(235/355) = 0.814

[p112] 2.2 Cross-Section Classification

[p113] Flange: cf = (177.9 − 7.9 − 20.4)/2 = 74.8 mm; cf/tf = 74.8/12.8 = 5.84 ≤ 9ε = 7.32 → Class 1

[p114] Web (bending): cw/tw = 360.4/7.9 = 45.6 ≤ 72ε = 58.6 → Class 1

[p115] Overall cross-section: Class 1.

[p116] 2.3 Shear Resistance

[p117] Av = 7 650 − 2 × 177.9 × 12.8 + (7.9 + 20.4) × 12.8 = 3 458 mm2; ηhwtw = 380.8 × 7.9 = 3 008 mm2 → Av = 3 458 mm2

[p118] Vpl,Rd = 3 458 × 355/√3 = 708.8 kN → Vz,Ed/Vpl,Rd = 112.5/708.8 = 0.159 → OK

[p119] Shear buckling: hw/tw = 380.8/7.9 = 48.2 ≤ 72ε/η = 58.6 → not required.

[p120] 2.4 Bending Resistance and Shear Interaction

[p121] Vz,Ed = 112.5 kN ≤ 0.5Vpl,Rd = 354.4 kN → low shear; no reduction. In the central segment the shear is zero.

[p122] Mc,y,Rd = 1 199 × 103 × 355 × 10−6 = 425.6 kNm → My,Ed/Mc,y,Rd = 300/425.6 = 0.705 → OK

[p123] 2.5 Lateral-Torsional Buckling of the Central Segment

[p124] The restraints at the supports and at both load points divide the span into three 2.667 m segments. The central segment carries the maximum moment, which is constant (ψ = 1.0), so it is critical: C1 = 1.0 and kc = 1.0 (Table 6.6), hence f = 1.0.

[p125] Curve selection (Cl. 6.3.2.3, UK NA): h/b = 406.4/177.9 = 2.28 → curve c, αLT = 0.49.

[p126] π2EIz/L2 = π2 × 210 000 × 1 203 × 104/2 6672 = 3.506 × 106 N

[p127] Iw/Iz = 0.466 × 1012/(1 203 × 104) = 38 740 mm2;  L2GIt/(π2EIz) = 7 693 mm2

[p128] Mcr = 1.0 × 3.506 × 106 × √(38 740 + 7 693) = 3.506 × 106 × 215.5 = 755.5 kNm

[p129] λ̄LT = √(425.6/755.5) = 0.751 > 0.4

[p130] ΦLT = 0.5[1 + 0.49 × (0.751 − 0.4) + 0.75 × 0.7512] = 0.797

[p131] χLT = 1/[0.797 + √(0.7972 − 0.75 × 0.7512)] = 0.795   (≤ 1.0 and ≤ 1/λ̄LT2 = 1.774)

[p132] Mb,Rd = χLTWpl,yfy/γM1 = 0.795 × 425.6 = 338.2 kNm

[p133] My,Ed/Mb,Rd = 300/338.2 = 0.887 ≤ 1.0 → OK

[p134] The end segments carry a moment falling from 300 kNm to zero (ψ = 0, C1 ≈ 1.77) over the same length, so they are less critical than the central segment.

[p135] 2.6 Governing Resistance and Conclusion

[p137] Governing check: lateral-torsional buckling of the central segment, utilisation 0.887. The 406 × 178 × 60 UKB in S355 is ADEQUATE.

[p138] BM4 — 305 × 305 × 97 UKC in S275: edge beam under biaxial bending

[p139] Problem.  A 305 × 305 × 97 UKC in S275 is a 5.0 m simply supported edge beam restrained only at its ends. Vertical floor loads give My,Ed = 250 kNm and Vz,Ed = 200 kN; horizontal wind on the cladding gives Mz,Ed = 45 kNm and Vy,Ed = 36 kN. Both sets of actions come from uniformly distributed loads.

[p140] 2.1 Section and Material Properties

[p142] Material: S275 with tf = 15.4 mm ≤ 16 mm → fy = 275 MPa; ε = 0.924.

[p143] 2.2 Cross-Section Classification

[p144] The flanges are classified as outstands in compression and the web as an internal part in bending (major axis); minor-axis bending puts the flange outstands in compression, which this classification already covers.

[p145] Flange: cf = (305.3 − 9.9 − 30.4)/2 = 132.5 mm; cf/tf = 132.5/15.4 = 8.60 > 9ε = 8.32 but ≤ 10ε = 9.24 → Class 2

[p146] Web: cw/tw = 246.7/9.9 = 24.9 ≤ 72ε = 66.6 → Class 1

[p147] Overall cross-section: Class 2 (governed by the flange). Plastic resistances may be used.

[p148] 2.3 Shear Resistance

[p149] Major-axis shear Vz,Ed

[p150] Av,z = 12 300 − 2 × 305.3 × 15.4 + (9.9 + 30.4) × 15.4 = 3 518 mm2 (≥ ηhwtw = 277.1 × 9.9 = 2 743 mm2)

[p151] Vpl,z,Rd = 3 518 × 275/√3 = 558.5 kN → Vz,Ed/Vpl,z,Rd = 200/558.5 = 0.358 → OK

[p152] Shear buckling: hw/tw = 277.1/9.9 = 28.0 ≤ 66.6 → not required.

[p153] Minor-axis shear Vy,Ed

[p154] The two flanges carry the minor-axis shear. Conservatively Av,y = 2btf = 2 × 305.3 × 15.4 = 9 403 mm2 (Cl. 6.2.6(3)(e) would give A − hwtw = 9 557 mm2).

[p155] Vpl,y,Rd = 9 403 × 275/√3 = 1 492.6 kN → Vy,Ed/Vpl,y,Rd = 36/1 492.6 = 0.024 → OK

[p156] 2.4 Biaxial Bending and Interaction

[p157] Low shear on both axes: Vz,Ed = 200 kN ≤ 0.5Vpl,z,Rd = 279.3 kN and Vy,Ed = 36 kN ≤ 0.5Vpl,y,Rd = 746.3 kN → no reduction (Cl. 6.2.8(2)).

[p158] Mc,y,Rd = Wpl,yfy/γM0 = 1 592 × 103 × 275 × 10−6 = 437.8 kNm → My,Ed/Mc,y,Rd = 250/437.8 = 0.571

[p159] Mc,z,Rd = Wpl,zfy/γM0 = 726 × 103 × 275 × 10−6 = 199.7 kNm → Mz,Ed/Mc,z,Rd = 45/199.7 = 0.225

[p160] Biaxial interaction for a Class 2 I-section (Cl. 6.2.9.1(6), Eq. 6.41) with NEd = 0: n = 0, so α = 2 and β = 5n ≥ 1 → β = 1; MN,Rd = Mpl,Rd.

[p161] (My,Ed/MN,y,Rd)α + (Mz,Ed/MN,z,Rd)β = 0.5712 + 0.2251 = 0.326 + 0.225 = 0.551 ≤ 1.0 → OK

[p162] 2.5 Member Stability

[p163] Lateral-torsional buckling (L = 5.0 m, fork ends)

[p164] Curve (Cl. 6.3.2.3, UK NA): h/b = 307.9/305.3 = 1.01 ≤ 2 → curve b, αLT = 0.34. UDL on a simple span: C1 = 1.132 (NCCI SN003), kc = 0.94 (Table 6.6).

[p165] π2EIz/L2 = π2 × 210 000 × 7 308 × 104/5 0002 = 6.059 × 106 N

[p166] Iw/Iz = 1.56 × 1012/(7 308 × 104) = 21 346 mm2;  L2GIt/(π2EIz) = 12 193 mm2

[p167] Mcr = 1.132 × 6.059 × 106 × √(21 346 + 12 193) = 1.132 × 6.059 × 106 × 183.1 = 1 256.0 kNm

[p168] λ̄LT = √(437.8/1 256.0) = 0.590

[p169] ΦLT = 0.5[1 + 0.34 × (0.590 − 0.4) + 0.75 × 0.5902] = 0.663;  χLT = 1/[0.663 + √(0.6632 − 0.75 × 0.5902)] = 0.921

[p170] f = 1 − 0.5 × (1 − 0.94) × [1 − 2 × (0.590 − 0.8)2] = 0.973 → χLT,mod = 0.921/0.973 = 0.947

[p171] Mb,Rd = 0.947 × 437.8 = 414.8 kNm → My,Ed/Mb,Rd = 250/414.8 = 0.603

[p172] Member interaction under biaxial bending

[p173] With NEd = 0, the member is checked with the conservative linear interaction of buckling and minor-axis bending resistances (the Annex B equations with ny = nz = 0 and kzy = 1, kzz = Cmz ≤ 1 cannot exceed this sum):

[p174] My,Ed/Mb,Rd + Mz,Ed/Mc,z,Rd = 250/414.8 + 45/199.7 = 0.603 + 0.225 = 0.828 ≤ 1.0 → OK

[p175] 2.6 Governing Resistance and Conclusion

[p177] Governing check: biaxial member stability interaction, utilisation 0.828. The 305 × 305 × 97 UKC in S275 is ADEQUATE.

[p178] BM5 — 610 × 229 × 125 UKB in S275: short span with a heavy point load

[p179] Problem.  A 610 × 229 × 125 UKB in S275 spans 3.0 m and carries a single design point load of 1 300 kN at 0.75 m from the left support. Lateral and torsional restraint is provided at both supports and at the load point. At ULS, My,Ed = 731 kNm under the load and Vz,Ed = 975 kN in the short shear span; in the longer 2.25 m segment the moment varies linearly from 731 kNm to zero.

[p180] 2.1 Section and Material Properties

[p182] Material: S275 with tf = 19.6 mm > 16 mm → fy = 265 MPa (BS EN 10025-2, Table 7).

[p183] ε = √(235/265) = 0.942

[p184] 2.2 Cross-Section Classification

[p185] Flange: cf = (229.0 − 11.9 − 25.4)/2 = 95.9 mm; cf/tf = 95.9/19.6 = 4.89 ≤ 9ε = 8.48 → Class 1

[p186] Web (bending): cw/tw = 547.6/11.9 = 46.0 ≤ 72ε = 67.8 → Class 1

[p187] Overall cross-section: Class 1.

[p188] 2.3 Shear Resistance

[p189] Av = 15 900 − 2 × 229.0 × 19.6 + (11.9 + 25.4) × 19.6 = 7 654 mm2; ηhwtw = 573.0 × 11.9 = 6 819 mm2 → Av = 7 654 mm2

[p190] Vpl,Rd = 7 654 × 265/√3 = 1 171.1 kN → Vz,Ed/Vpl,Rd = 975/1 171.1 = 0.833 → OK

[p191] Shear buckling: hw/tw = 573.0/11.9 = 48.2 ≤ 72ε/η = 67.8 → not required.

[p192] 2.4 Bending Resistance under High Shear

[p193] At the load point the maximum moment (731 kNm) coexists with the shear in the short span (975 kN).

[p194] Vz,Ed = 975 kN > 0.5Vpl,Rd = 585.6 kN → high shear; the reduced bending resistance applies (Cl. 6.2.8(3)–(5)).

[p195] ρ = (2VEd/Vpl,Rd − 1)2 = (2 × 975/1 171.1 − 1)2 = 0.442   (Cl. 6.2.8(3))

[p196] For an I-section with equal flanges bent about the major axis (Cl. 6.2.8(5), Eq. 6.30), with Aw = hwtw = 573.0 × 11.9 = 6 819 mm2:

[p197] ρAw2/(4tw) = 0.442 × 6 8192/(4 × 11.9) = 432.1 × 103 mm3

[p198] My,V,Rd = [Wpl,y − ρAw2/(4tw)]fy/γM0 = (3 676 − 432.1) × 103 × 265 × 10−6 = 859.6 kNm ≤ Mc,y,Rd = 974.1 kNm

[p199] My,Ed/My,V,Rd = 731/859.6 = 0.850 ≤ 1.0 → OK

[p200] 2.5 Lateral-Torsional Buckling of the Longer Segment

[p201] The longer segment runs from the load point to the right support (L = 2 250 mm). Its moment varies linearly from 731 kNm to zero (ψ = 0), so C1 = 1.77 (NCCI SN003) and kc = 1/(1.33 − 0.33ψ) = 0.752 (Table 6.6). Its shear is 1 300 − 975 = 325 kN ≤ 0.5Vpl,Rd, so the full plastic moment applies in this segment.

[p202] Curve (Cl. 6.3.2.3, UK NA): h/b = 612.2/229.0 = 2.67 → curve c, αLT = 0.49.

[p203] π2EIz/L2 = π2 × 210 000 × 3 932 × 104/2 2502 = 1.610 × 107 N

[p204] Iw/Iz = 3.45 × 1012/(3 932 × 104) = 87 740 mm2;  L2GIt/(π2EIz) = 7 749 mm2

[p205] Mcr = 1.77 × 1.610 × 107 × √(87 740 + 7 749) = 1.77 × 1.610 × 107 × 309.0 = 8.805 × 109 N·mm = 8 805 kNm

[p206] λ̄LT = √(Wpl,yfy/Mcr) = √(3 676 × 103 × 265/8.805 × 109) = 0.333 ≤ λ̄LT,0 = 0.4 → χLT = 1.0

[p207] Mb,Rd = Wpl,yfy/γM1 = 3 676 × 103 × 265 × 10−6 = 974.1 kNm → My,Ed/Mb,Rd = 731/974.1 = 0.750 → OK

[p208] The 0.75 m segment is shorter, with the same linear moment shape, so its slenderness is lower still: χLT = 1.0 by inspection.

[p209] 2.6 Governing Resistance and Conclusion

[p211] Governing check: bending resistance reduced for high shear at the load point, utilisation 0.850. The 610 × 229 × 125 UKB in S275 is ADEQUATE.

[p212] Part B — Columns (CO1–CO5)

[p213] All checks to BS EN 1993-1-1:2005 with the UK National Annex. γM0 = γM1 = 1.00. E = 210 000 MPa; G = E/[2(1 + ν)] = 80 769 MPa. Section properties from SCI P363. All loads are concentric, with no applied moments or transverse shear.

[p214] CO1 — 305 × 305 × 118 UKC in S355: pin-ended column

[p215] Problem.  A 305 × 305 × 118 UKC in S355 carries a design axial compression NEd = 3 200 kN. The column is 5.0 m long, pin-ended about both principal axes, with no intermediate restraint, and is not part of a sway frame.

[p216] 2.1 Section and Material Properties

[p218] Material: S355 with tf = 18.7 mm > 16 mm → fy = 345 MPa (BS EN 10025-2, Table 7).

[p219] ε = √(235/345) = 0.8254

[p220] 2.2 Cross-Section Classification

[p221] Flange (outstand, compression): cf = (307.4 − 12.0 − 2 × 15.2)/2 = 132.5 mm; cf/tf = 132.5/18.7 = 7.09 ≤ 9ε = 7.43 → Class 1

[p222] Web (internal, compression): cw/tw = 246.7/12.0 = 20.56 ≤ 33ε = 27.24 → Class 1

[p223] Overall cross-section under axial compression: Class 1.

[p224] 2.3 Cross-Section Compression Resistance

[p225] Nc,Rd = Afy/γM0 = 15 000 × 345 × 10−3 = 5 175.0 kN   (Eq. 6.10)

[p226] NEd/Nc,Rd = 3 200/5 175.0 = 0.618 → OK

[p227] 2.4 Flexural Buckling

[p228] Buckling lengths: Lcr,y = Lcr,z = 5 000 mm (pin-ended, non-sway, no intermediate restraint).

[p229] Curves (Table 6.2): rolled I-section, h/b = 314.5/307.4 = 1.02 ≤ 1.2, tf ≤ 100 mm → y-y: curve b (α = 0.34); z-z: curve c (α = 0.49).

[p230] λ1 = 93.9ε = 93.9 × 0.8254 = 77.50

[p231] λ̄y = Lcr,y/(iyλ1) = 5 000/(136 × 77.50) = 0.474;  λ̄z = 5 000/(77.7 × 77.50) = 0.830

[p232] Φy = 0.5[1 + 0.34 × (0.474 − 0.2) + 0.4742] = 0.659 → χy = 1/[Φy + √(Φy2 − λ̄y2)] = 0.895

[p233] Nb,y,Rd = χyAfy/γM1 = 0.895 × 5 175.0 = 4 633.6 kN → NEd/Nb,y,Rd = 0.691

[p234] Φz = 0.5[1 + 0.49 × (0.830 − 0.2) + 0.8302] = 0.999 → χz = 0.643

[p235] Nb,z,Rd = 0.643 × 5 175.0 = 3 328.1 kN → NEd/Nb,z,Rd = 0.962

[p236] 2.5 Torsional and Torsional-Flexural Buckling

[p237] For a doubly symmetric I-section the shear centre coincides with the centroid, so torsional-flexural buckling is not coupled: it reduces to pure torsional buckling plus the two flexural modes already checked (Cl. 6.3.1.4).

[p238] i02 = iy2 + iz2 = 1362 + 77.72 = 24 533 mm2;  Lcr,T = 5 000 mm (no intermediate torsional restraint)

[p239] Ncr,T = (1/i02)[GIt + π2EIw/Lcr,T2] = (1/24 533)[80 769 × 161 × 104 + π2 × 210 000 × 1.98 × 1012/5 0002] = 11 991 kN

[p240] λ̄T = √(Afy/Ncr,T) = √(5 175.0/11 991) = 0.657

[p241] Curve for torsional buckling: as for z-z (Cl. 6.3.1.4(2)) → curve c.

[p242] ΦT = 0.5[1 + 0.49 × (0.657 − 0.2) + 0.6572] = 0.828 → χT = 0.751

[p243] Nb,T,Rd = 0.751 × 5 175.0 = 3 887.2 kN → NEd/Nb,T,Rd = 0.823

[p244] 2.6 Governing Resistance

[p246] Governing mode: minor-axis (z-z) flexural buckling. Nb,Rd = 3 328 kN ≥ NEd = 3 200 kN, utilisation 0.962. The column is ADEQUATE.

[p247] CO2 — 254 × 254 × 89 UKC in S275: mid-height tie without torsional restraint

[p248] Problem.  A 254 × 254 × 89 UKC in S275 is 7.0 m long and pinned at both ends. A horizontal tie at mid-height prevents minor-axis displacement but provides no torsional restraint. NEd = 1 800 kN.

[p249] 2.1 Section and Material Properties

[p251] Material: S275 with tf = 17.3 mm > 16 mm → fy = 265 MPa (BS EN 10025-2, Table 7).

[p252] ε = √(235/265) = 0.9417

[p253] 2.2 Cross-Section Classification

[p254] Flange: cf = (256.3 − 10.3 − 2 × 12.7)/2 = 110.3 mm; cf/tf = 110.3/17.3 = 6.38 ≤ 9ε = 8.48 → Class 1

[p255] Web: cw/tw = 200.3/10.3 = 19.45 ≤ 33ε = 31.08 → Class 1

[p256] Overall cross-section: Class 1.

[p257] 2.3 Cross-Section Compression Resistance

[p258] Nc,Rd = 11 300 × 265 × 10−3 = 2 994.5 kN → NEd/Nc,Rd = 1 800/2 994.5 = 0.601 → OK

[p259] 2.4 Flexural Buckling

[p261] Curves (Table 6.2): h/b = 260.3/256.3 = 1.02 ≤ 1.2 → y-y: curve b (α = 0.34); z-z: curve c (α = 0.49).

[p262] λ1 = 93.9 × 0.9417 = 88.43

[p263] λ̄y = 7 000/(112 × 88.43) = 0.707 → Φy = 0.836, χy = 0.780 → Nb,y,Rd = 0.780 × 2 994.5 = 2 335.3 kN

[p264] λ̄z = 3 500/(65.5 × 88.43) = 0.604 → Φz = 0.782, χz = 0.783 → Nb,z,Rd = 0.783 × 2 994.5 = 2 344.2 kN

[p265] Halving Lcr,z leaves the z-z resistance only slightly above the y-y value because curve c has a larger imperfection factor than curve b.

[p266] 2.5 Other Applicable Instability Modes

[p267] The tie does not restrain twist, so torsional buckling acts over the full 7.0 m (Cl. 6.3.1.4). Doubly symmetric section: torsional-flexural buckling reduces to pure torsional buckling.

[p268] i02 = 1122 + 65.52 = 16 834 mm2

[p269] Ncr,T = (1/16 834)[80 769 × 102 × 104 + π2 × 210 000 × 0.717 × 1012/7 0002] = 6 695 kN

[p270] λ̄T = √(11 300 × 265/6 695 × 103) = 0.669; curve c → ΦT = 0.839, χT = 0.744

[p271] Nb,T,Rd = 0.744 × 2 994.5 = 2 227.7 kN

[p272] 2.6 Governing Resistance and Conclusion

[p274] Governing mode: torsional buckling over the full 7.0 m. Nb,Rd = 2 228 kN ≥ NEd = 1 800 kN, utilisation 0.808. The column is ADEQUATE. A restraint that prevents lateral displacement but not twist leaves the torsional mode unimproved.

[p275] CO3 — 203 × 203 × 60 UKC in S355: fixed base, pinned top

[p276] Problem.  A 203 × 203 × 60 UKC in S355 is 4.5 m high, effectively fixed at the base and pinned at the top about both axes, non-sway. Take the flexural buckling length as 0.85L about both axes. NEd = 1 300 kN.

[p277] 2.1 Section and Material Properties

[p279] Material: S355 with tf = 14.2 mm ≤ 16 mm → fy = 355 MPa.

[p280] ε = √(235/355) = 0.8136

[p281] 2.2 Cross-Section Classification

[p282] Flange: cf = (205.8 − 9.4 − 20.4)/2 = 88.0 mm; cf/tf = 88.0/14.2 = 6.20 ≤ 9ε = 7.32 → Class 1

[p283] Web: cw/tw = 160.8/9.4 = 17.11 ≤ 33ε = 26.85 → Class 1

[p284] Overall cross-section: Class 1.

[p285] 2.3 Cross-Section Compression Resistance

[p286] Nc,Rd = 7 640 × 355 × 10−3 = 2 712.2 kN → NEd/Nc,Rd = 1 300/2 712.2 = 0.479 → OK

[p287] 2.4 Flexural Buckling

[p288] Buckling length (as specified): Lcr,y = Lcr,z = 0.85 × 4 500 = 3 825 mm.

[p289] Curves (Table 6.2): h/b = 209.6/205.8 = 1.02 ≤ 1.2 → y-y: curve b; z-z: curve c.

[p290] λ1 = 93.9 × 0.8136 = 76.40

[p291] λ̄y = 3 825/(89.6 × 76.40) = 0.559 → Φy = 0.717, χy = 0.857 → Nb,y,Rd = 0.857 × 2 712.2 = 2 324.9 kN

[p292] λ̄z = 3 825/(52.0 × 76.40) = 0.963 → Φz = 1.150, χz = 0.562 → Nb,z,Rd = 0.562 × 2 712.2 = 1 523.7 kN

[p293] 2.5 Other Applicable Instability Modes

[p294] Torsional buckling (doubly symmetric section, Cl. 6.3.1.4). The base fixity restrains twist at the base, but the torsional length is conservatively taken equal to the flexural length, Lcr,T = 3 825 mm.

[p295] i02 = 89.62 + 52.02 = 10 732 mm2

[p296] Ncr,T = (1/10 732)[80 769 × 47.2 × 104 + π2 × 210 000 × 0.197 × 1012/3 8252] = 6 153 kN

[p297] λ̄T = √(7 640 × 355/6 153 × 103) = 0.664; curve c → ΦT = 0.834, χT = 0.747

[p298] Nb,T,Rd = 0.747 × 2 712.2 = 2 025.7 kN

[p299] 2.6 Governing Resistance and Conclusion

[p301] Governing mode: minor-axis (z-z) flexural buckling. Nb,Rd = 1 524 kN ≥ NEd = 1 300 kN, utilisation 0.853. The column is ADEQUATE.

[p302] CO4 — 250 × 150 × 10.0 RHS in S355H: hot-finished hollow-section column

[p303] Problem.  A 250 × 150 × 10.0 hot-finished RHS in S355H is 6.0 m long and pin-ended about both axes, with no intermediate restraint. NEd = 1 150 kN.

[p304] 2.1 Section and Material Properties

[p306] Material: S355H (BS EN 10210-1), t = 10.0 mm ≤ 16 mm → fy = 355 MPa.

[p307] ε = √(235/355) = 0.8136

[p308] 2.2 Cross-Section Classification

[p309] For hot-finished RHS the flat width is taken as c = h − 3t or b − 3t (SCI P363 convention).

[p310] Long side: c/t = (250 − 30)/10 = 22.0 ≤ 33ε = 26.85 → Class 1

[p311] Short side: c/t = (150 − 30)/10 = 12.0 ≤ 26.85 → Class 1

[p312] Overall cross-section: Class 1.

[p313] 2.3 Cross-Section Compression Resistance

[p314] Nc,Rd = 7 490 × 355 × 10−3 = 2 658.9 kN → NEd/Nc,Rd = 1 150/2 658.9 = 0.433 → OK

[p315] 2.4 Flexural Buckling

[p316] Lcr = 6 000 mm about both axes. Curve (Table 6.2): hot-finished hollow section → curve a (α = 0.21) for both axes.

[p317] λ1 = 76.40;  λ̄y = 6 000/(90.8 × 76.40) = 0.865;  λ̄z = 6 000/(60.6 × 76.40) = 1.296

[p318] Φy = 0.5[1 + 0.21 × (0.865 − 0.2) + 0.8652] = 0.944 → χy = 0.757 → Nb,y,Rd = 2 011.7 kN

[p319] Φz = 0.5[1 + 0.21 × (1.296 − 0.2) + 1.2962] = 1.455 → χz = 0.473 → Nb,z,Rd = 1 256.6 kN

[p320] 2.5 Other Applicable Instability Modes

[p321] A closed hollow section has a very large St Venant torsional stiffness, so torsional and torsional-flexural buckling are not critical:

[p322] i02 = 90.82 + 60.62 = 11 917 mm2;  Ncr,T ≈ GIt/i02 = 80 769 × 6 090 × 104/11 917 = 412 760 kN

[p323] This far exceeds the flexural critical loads (Ncr,y = 3 555 kN, Ncr,z = 1 586 kN), confirming that the flexural modes govern. Local buckling is excluded by the Class 1 classification.

[p324] 2.6 Governing Resistance and Conclusion

[p326] Governing mode: minor-axis (z-z) flexural buckling. Nb,Rd = 1 257 kN ≥ NEd = 1 150 kN, utilisation 0.915. The column is ADEQUATE.

[p327] CO5 — 406 × 178 × 74 UKB in S275 used as a strut

[p328] Problem.  A 406 × 178 × 74 UKB in S275 is used as a 3.0 m strut, pin-ended about both axes with no intermediate restraint. NEd = 1 400 kN.

[p329] 2.1 Section and Material Properties

[p331] Material: S275 with tf = 16.0 mm ≤ 16 mm → fy = 275 MPa.

[p332] ε = √(235/275) = 0.9244

[p333] 2.2 Cross-Section Classification

[p334] Flange: cf = (179.5 − 9.5 − 20.4)/2 = 74.8 mm; cf/tf = 74.8/16.0 = 4.67 ≤ 9ε = 8.32 → Class 1

[p335] Web (pure compression): cw/tw = 360.4/9.5 = 37.94 > 38ε = 35.13 but ≤ 42ε = 38.83 → Class 3

[p336] Overall cross-section under pure compression: Class 3 (governed by the web). The gross area is fully effective.

[p337] 2.3 Cross-Section Compression Resistance

[p338] Nc,Rd = Afy/γM0 = 9 450 × 275 × 10−3 = 2 598.8 kN (Class 3, Eq. 6.10) → NEd/Nc,Rd = 0.539 → OK

[p339] 2.4 Flexural Buckling

[p340] Lcr = 3 000 mm about both axes. Curves (Table 6.2): h/b = 412.8/179.5 = 2.30 > 1.2, tf ≤ 40 mm → y-y: curve a (α = 0.21); z-z: curve b (α = 0.34).

[p341] λ1 = 93.9 × 0.9244 = 86.80

[p342] λ̄y = 3 000/(170 × 86.80) = 0.203 → Φy = 0.521, χy = 0.999 → Nb,y,Rd = 2 596.9 kN

[p343] λ̄z = 3 000/(40.4 × 86.80) = 0.856 → Φz = 0.977, χz = 0.690 → Nb,z,Rd = 1 792.3 kN

[p344] 2.5 Other Applicable Instability Modes

[p345] Torsional buckling (doubly symmetric section, Cl. 6.3.1.4), Lcr,T = 3 000 mm:

[p346] i02 = 1702 + 40.42 = 30 532 mm2

[p347] Ncr,T = (1/30 532)[80 769 × 62.8 × 104 + π2 × 210 000 × 0.608 × 1012/3 0002] = 6 247 kN

[p348] λ̄T = √(9 450 × 275/6 247 × 103) = 0.645; curve b (as z-z) → ΦT = 0.784, χT = 0.814

[p349] Nb,T,Rd = 0.814 × 2 598.8 = 2 115.0 kN

[p350] 2.6 Governing Resistance and Conclusion

[p352] Governing mode: minor-axis (z-z) flexural buckling. Nb,Rd = 1 792 kN ≥ NEd = 1 400 kN, utilisation 0.781. The strut is ADEQUATE. The large difference between iy (170 mm) and iz (40.4 mm) makes a UKB an inefficient strut.

[p353] Part C — Beam-Columns (BC1–BC5)

[p354] All checks to BS EN 1993-1-1:2005 with the UK National Annex, using the Annex B interaction method (Cl. 6.3.3, Eqs. 6.61 and 6.62). γM0 = γM1 = 1.00. E = 210 000 MPa; G = 80 769 MPa. Elastic critical moments use C1 values from NCCI SN003 and assume fork conditions (k = kw = 1.0). For the UK NA lateral-torsional buckling curves (Cl. 6.3.2.3): rolled I-sections with h/b ≤ 2 → curve b; 2 < h/b ≤ 3.1 → curve c; λ̄LT,0 = 0.4; β = 0.75.

[p355] BC1 — 254 × 254 × 73 UKC in S275: axial force with biaxial end moments

[p356] Problem.  A 254 × 254 × 73 UKC in S275 is 5.0 m long and pinned at both ends about both axes, with no intermediate restraint. It carries NEd = 900 kN with top end moments My,Ed = 60 kNm and Mz,Ed = 5 kNm; both moments are zero at the bottom (ψ = 0). Use Annex B interaction factors.

[p357] 2.1 Section and Material Properties

[p359] Material: S275, tf = 14.2 mm ≤ 16 mm → fy = 275 MPa; ε = 0.9244.

[p360] NRk = Afy = 2 560.2 kN;  My,Rk = Wpl,yfy = 272.8 kNm;  Mz,Rk = Wpl,zfy = 127.9 kNm

[p361] 2.2 Cross-Section Classification

[p362] Flange (outstand): cf/tf = [(254.6 − 8.6 − 25.4)/2]/14.2 = 110.3/14.2 = 7.77 ≤ 9ε = 8.32 → Class 1

[p363] Web (N + My): α = 0.5[1 + NEd/(cwtwfy)] = 0.5[1 + 900 × 103/(200.3 × 8.6 × 275)] = 1.45 → take α = 1.0 (web wholly in compression)

[p364] Class 1 limit 396ε/(13α − 1) = 30.51 ≥ cw/tw = 200.3/8.6 = 23.29 → Class 1

[p365] Overall cross-section: Class 1.

[p366] 2.3 Cross-Section Resistance

[p367] Npl,Rd = 2 560.2 kN → NEd/Npl,Rd = n = 0.352 → OK

[p368] a = (A − 2btf)/A = (9 310 − 2 × 254.6 × 14.2)/9 310 = 0.223 ≤ 0.5

[p369] MN,y,Rd = Mpl,y,Rd(1 − n)/(1 − 0.5a) = 272.8 × (1 − 0.352)/(1 − 0.112) = 199.1 kNm   (Eq. 6.36)

[p370] n > a → MN,z,Rd = Mpl,z,Rd[1 − ((n − a)/(1 − a))2] = 127.9 × [1 − (0.128/0.777)2] = 124.4 kNm   (Eq. 6.38)

[p371] Biaxial bending with axial force (Eq. 6.41): α = 2, β = 5n = 1.758 (≥ 1).

[p372] (60/199.1)2 + (5/124.4)1.758 = 0.091 + 0.004 = 0.094 ≤ 1.0 → OK

[p373] The shear from the end moment, V = 60/5.0 = 12 kN, is negligible (well below 0.5Vpl,Rd), so no shear interaction is needed.

[p374] 2.4 Compression Buckling

[p375] Lcr,y = Lcr,z = Lcr,T = 5 000 mm. Curves (Table 6.2): h/b = 0.998 ≤ 1.2 → y-y: curve b (α = 0.34); z-z: curve c (α = 0.49).

[p376] λ1 = 93.9ε = 86.80

[p378] Torsional buckling (Cl. 6.3.1.4, doubly symmetric section, curve as z-z):

[p379] i02 = 1112 + 64.82 = 16 520 mm2;  Ncr,T = (GIt + π2EIw/L2)/i02 = (4.652 × 1010 + 4.659 × 1010)/16 520 = 5 637 kN;  λ̄T = √(2 560.2/5 637) = 0.674

[p380] Flexural buckling about z-z governs the compression resistance (χz = 0.607 < χT = 0.741).

[p381] 2.5 Lateral-Torsional Buckling

[p382] L = 5 000 mm with fork ends. Linear moment with ψ = 0 → C1 = 1.77. h/b ≤ 2 → curve b, αLT = 0.34.

[p383] π2EIz/L2 = 3.240 × 106 N;  Iw/Iz = 14 381 mm2;  L2GIt/(π2EIz) = 14 359 mm2

[p384] Mcr = 1.77 × 3.240 × 106 × √(14 381 + 14 359) = 1.77 × 3.240 × 106 × 169.5 = 972.2 kNm

[p385] λ̄LT = √(My,Rk/Mcr) = √(272.8/972.2) = 0.530

[p386] ΦLT = 0.5[1 + 0.34 × (0.530 − 0.4) + 0.75 × 0.5302] = 0.627 → χLT = 1/[0.627 + √(0.6272 − 0.75 × 0.5302)] = 0.948

[p387] Mb,Rd = χLTMy,Rk/γM1 = 0.948 × 272.8 = 258.6 kNm   (the f-modification of Cl. 6.3.2.3(2) is conservatively not used)

[p388] 2.6 Combined Bending and Compression

[p389] An open I-section is susceptible to torsional deformations, so the Table B.2 factors apply. Equivalent uniform moment factors (Table B.3, linear diagrams with ψ = 0): Cmy = Cmz = CmLT = 0.6 + 0.4ψ = 0.60 (≥ 0.4).

[p390] ny = NEd/(χyNRk/γM1) = 900/2 242.1 = 0.401;  nz = 900/1 553.2 = 0.579

[p391] kyy = Cmy[1 + (λ̄y − 0.2)ny] ≤ Cmy(1 + 0.8ny) → min(0.677; 0.793) = 0.677

[p392] kzz = Cmz[1 + (2λ̄z − 0.6)nz] ≤ Cmz(1 + 1.4nz) → min(1.009; 1.087) = 1.009

[p393] kyz = 0.6kzz = 0.606

[p394] kzy = 1 − 0.1λ̄znz/(CmLT − 0.25) ≥ 1 − 0.1nz/(CmLT − 0.25) → max(0.853; 0.834) = 0.853   (λ̄z ≥ 0.4)

[p395] Eq. 6.61

[p396] NEd/(χyNRk) + kyyMy,Ed/(χLTMy,Rk) + kyzMz,Ed/Mz,Rk = 0.4014 + 0.677 × 60/258.6 + 0.606 × 5/127.9 = 0.4014 + 0.1571 + 0.0237 = 0.582

[p397] Eq. 6.62

[p398] NEd/(χzNRk) + kzyMy,Ed/(χLTMy,Rk) + kzzMz,Ed/Mz,Rk = 0.5795 + 0.853 × 60/258.6 + 1.009 × 5/127.9 = 0.5795 + 0.1979 + 0.0395 = 0.817

[p399] 2.7 Governing Resistance and Conclusion

[p401] Governing check: Eq. 6.62 (minor-axis buckling interaction), utilisation 0.817. The 254 × 254 × 73 UKC in S275 is ADEQUATE.

[p402] BC2 — 305 × 305 × 118 UKC in S355: braced-frame column in double curvature

[p403] Problem.  A 305 × 305 × 118 UKC in S355 is a 4.5 m storey-height column in a braced frame, restrained laterally and torsionally only at floor levels. It carries NEd = 2 200 kN with major-axis end moments of 180 kNm (top) and 90 kNm (bottom) in double curvature (ψ = −0.5); Mz,Ed = 0.

[p404] 2.1 Section and Material Properties

[p406] Material: S355, tf = 18.7 mm > 16 mm → fy = 345 MPa; ε = 0.8253.

[p407] NRk = 5 175.0 kN;  My,Rk = 1 958 × 103 × 345 × 10−6 = 675.5 kNm

[p408] 2.2 Cross-Section Classification

[p409] Flange: cf/tf = 132.5/18.7 = 7.09 ≤ 9ε = 7.43 → Class 1

[p410] Web: α = 0.5[1 + 2 200 × 103/(246.7 × 12.0 × 345)] = 1.58 → α = 1.0; cw/tw = 20.56 ≤ 396ε/(13 − 1) = 27.24 → Class 1

[p411] Overall cross-section: Class 1.

[p412] 2.3 Cross-Section Resistance

[p413] Npl,Rd = 5 175.0 kN → n = 2 200/5 175.0 = 0.425 → OK

[p414] a = (15 000 − 2 × 307.4 × 18.7)/15 000 = 0.234

[p415] MN,y,Rd = 675.5 × (1 − 0.425)/(1 − 0.5 × 0.234) = 439.7 kNm   (Eq. 6.36)

[p416] My,Ed/MN,y,Rd = 180/439.7 = 0.409 ≤ 1.0 → OK   (Eq. 6.31)

[p417] The shear from the end moments, V = (180 + 90)/4.5 = 60 kN, is far below 0.5Vpl,Rd = 0.5 × 4 296 × 345/√3 = 427.9 kN → no shear interaction.

[p418] 2.4 Compression Buckling

[p419] Braced frame, restraint at floor levels only: Lcr,y = Lcr,z = Lcr,T = 4 500 mm. Curves: h/b = 1.02 ≤ 1.2 → y-y: b; z-z: c. λ1 = 77.50.

[p421] Torsional: i02 = 24 533 mm2;  Ncr,T = (1.300 × 1011 + 2.027 × 1011)/24 533 = 13 561 kN;  λ̄T = √(5 175.0/13 561) = 0.618 (curve c)

[p422] Flexural buckling about z-z governs the compression resistance.

[p423] 2.5 Lateral-Torsional Buckling

[p424] L = 4 500 mm between floor restraints; linear moment with ψ = −90/180 = −0.5 → C1 = 2.33. h/b ≤ 2 → curve b.

[p425] π2EIz/L2 = 9.272 × 106 N;  Iw/Iz = 21 857 mm2;  L2GIt/(π2EIz) = 14 025 mm2

[p426] Mcr = 2.33 × 9.272 × 106 × √(21 857 + 14 025) = 2.33 × 9.272 × 106 × 189.4 = 4 092.3 kNm

[p427] λ̄LT = √(675.5/4 092.3) = 0.406 (only just above λ̄LT,0 = 0.4)

[p428] ΦLT = 0.5[1 + 0.34 × (0.406 − 0.4) + 0.75 × 0.4062] = 0.563 → χLT = 0.998

[p429] Mb,Rd = 0.998 × 675.5 = 673.9 kNm — lateral-torsional buckling is practically negligible.

[p430] 2.6 Combined Bending and Compression

[p431] Table B.2 (open section). Table B.3 with ψ = −0.5: Cmy = CmLT = 0.6 + 0.4 × (−0.5) = 0.40 (≥ 0.4).

[p432] ny = 2 200/4 736.3 = 0.465;  nz = 2 200/3 597.8 = 0.611

[p433] kyy = 0.40 × [1 + (0.427 − 0.2) × 0.465] = 0.442 (≤ 0.40 × (1 + 0.8 × 0.465) = 0.549) → 0.442

[p434] kzy = 1 − 0.1 × 0.747 × 0.611/(0.40 − 0.25) = 0.695 (≥ 1 − 0.1 × 0.611/0.15 = 0.592) → 0.695

[p435] Eq. 6.61: 0.4645 + 0.442 × 180/673.9 = 0.4645 + 0.1181 = 0.583

[p436] Eq. 6.62: 0.6115 + 0.695 × 180/673.9 = 0.6115 + 0.1857 = 0.797

[p437] 2.7 Governing Resistance and Conclusion

[p439] Governing check: Eq. 6.62, utilisation 0.797. The 305 × 305 × 118 UKC in S355 is ADEQUATE. Double curvature keeps Cmy = CmLT at the 0.4 minimum and gives a high C1, so lateral-torsional buckling barely reduces the resistance.

[p440] BC3 — 406 × 178 × 60 UKB in S275: compression with UDL bending and purlin restraint

[p441] Problem.  A 406 × 178 × 60 UKB in S275 spans 9.0 m between pinned supports and carries NEd = 250 kN together with a UDL giving My,Ed = 220 kNm at mid-span and Vz,Ed = 98 kN at the supports. Purlins at 3.0 m centres restrain the compression flange laterally and torsionally.

[p442] 2.1 Section and Material Properties

[p444] Material: S275, tf = 12.8 mm ≤ 16 mm → fy = 275 MPa; ε = 0.9244.

[p445] NRk = 2 103.8 kN;  My,Rk = 1 199 × 103 × 275 × 10−6 = 329.7 kNm

[p446] 2.2 Cross-Section Classification

[p447] Flange: cf/tf = 74.8/12.8 = 5.84 ≤ 9ε = 8.32 → Class 1

[p448] Web (N + My): α = 0.5[1 + 250 × 103/(360.4 × 7.9 × 275)] = 0.660 > 0.5

[p449] Class 1 limit 396ε/(13α − 1) = 396 × 0.9244/(13 × 0.660 − 1) = 48.32 ≥ cw/tw = 45.62 → Class 1

[p450] Overall cross-section: Class 1.

[p451] 2.3 Cross-Section Resistance

[p452] Npl,Rd = 2 103.8 kN → n = 250/2 103.8 = 0.119 → OK

[p453] Shear: Av = 3 458 mm2 → Vpl,Rd = 3 458 × 275/√3 = 549.0 kN → Vz,Ed/Vpl,Rd = 98/549.0 = 0.178 (low shear, < 0.5)

[p454] Axial force and bending (Cl. 6.2.9.1(4)): NEd = 250 kN ≤ 0.25Npl,Rd = 526.0 kN and ≤ 0.5hwtwfy/γM0 = 0.5 × 380.8 × 7.9 × 275 × 10−3 = 413.6 kN → no reduction of Mpl,y,Rd.

[p455] MN,y,Rd = Mpl,y,Rd = 329.7 kNm → My,Ed/MN,y,Rd = 220/329.7 = 0.667 → OK

[p456] At mid-span the shear is zero; at the supports the moment is zero, so shear-moment interaction does not arise.

[p457] 2.4 Compression Buckling

[p458] Buckling lengths: Lcr,y = 9 000 mm (no major-axis restraint between supports); Lcr,z = Lcr,T = 3 000 mm (purlins restrain the compression flange laterally and torsionally).

[p459] Curves (Table 6.2): h/b = 2.28 > 1.2, tf ≤ 40 mm → y-y: curve a (α = 0.21); z-z: curve b (α = 0.34). λ1 = 86.80.

[p461] Torsional: i02 = 1682 + 39.72 = 29 800 mm2;  Ncr,T = (2.690 × 1010 + 1.073 × 1011)/29 800 = 4 504 kN;  λ̄T = 0.683 (curve b)

[p462] Ncr,y = π2EIy/Lcr,y2 = π2 × 210 000 × 21 596 × 104/9 0002 = 5 526 kN (for reference)

[p463] Flexural buckling about z-z governs the compression resistance.

[p464] 2.5 Lateral-Torsional Buckling

[p465] The purlins divide the span into three 3.0 m segments; the central segment (3.0–6.0 m) carries the largest moments.

[p466] w = 8My,Ed/L2 = 8 × 220/9.02 = 21.73 kN/m → M(3.0 m) = M(6.0 m) = 21.73 × 3.0 × 6.0/2 = 195.6 kNm; M(4.5 m) = 220 kNm

[p467] The moment in the central segment is nearly uniform (195.6 → 220 → 195.6 kNm), so C1 = 1.0 is adopted (conservative). h/b = 2.28 → curve c (UK NA), αLT = 0.49.

[p468] π2EIz/L2 = 2.770 × 106 N;  Iw/Iz = 38 736 mm2;  L2GIt/(π2EIz) = 9 708 mm2

[p469] Mcr = 1.0 × 2.770 × 106 × √(38 736 + 9 708) = 2.770 × 106 × 220.1 = 609.8 kNm

[p470] λ̄LT = √(329.7/609.8) = 0.735

[p471] ΦLT = 0.5[1 + 0.49 × (0.735 − 0.4) + 0.75 × 0.7352] = 0.785 → χLT = 1/[0.785 + √(0.7852 − 0.75 × 0.7352)] = 0.804

[p472] Mb,Rd = 0.804 × 329.7 = 265.1 kNm

[p473] The end segments (moment rising from 0 to 195.6 kNm) have lower moments and a higher C1, so they are less critical.

[p474] 2.6 Combined Bending and Compression

[p475] Table B.2 (open section). Equivalent uniform moment factors from Table B.3:

[p476] Cmy — moment diagram between the points braced against y-y buckling (the supports, 9.0 m): a UDL with zero end moments, so αh = Mh/Ms = 0 → Cmy = 0.95 + 0.05αh = 0.95.

[p477] CmLT — moment diagram between lateral restraints (central 3.0 m segment): Mh = 195.6 kNm at both ends (ψ = 1.0), Ms = 220 kNm, αh = 195.6/220 = 0.889 → CmLT = 0.95 + 0.05 × 0.889 = 0.994.

[p478] ny = 250/1 858.4 = 0.134;  nz = 250/1 430.7 = 0.175

[p479] kyy = 0.95 × [1 + (0.617 − 0.2) × 0.134] = 1.003 (≤ 0.95 × (1 + 0.8 × 0.134) = 1.052) → 1.003

[p480] kzy = 1 − 0.1 × 0.871 × 0.175/(0.994 − 0.25) = 0.980 (≥ 1 − 0.1 × 0.175/0.744 = 0.977) → 0.980

[p481] Eq. 6.61: 0.1345 + 1.003 × 220/265.1 = 0.1345 + 0.8327 = 0.967

[p482] Eq. 6.62: 0.1747 + 0.980 × 220/265.1 = 0.1747 + 0.8129 = 0.988

[p483] Revised: the earlier version took Cmy = CmLT = 1 − 0.18NEd/Ncr,y = 0.992. That expression belongs to the Annex A method (Table A.2); with the Annex B factors above, the member is adequate (previously reported as 1.004).

[p484] 2.7 Governing Resistance and Conclusion

[p486] Governing check: Eq. 6.62, utilisation 0.988. The 406 × 178 × 60 UKB in S275 is ADEQUATE, with little reserve.

[p487] BC4 — 300 × 200 × 10.0 RHS in S355H: biaxial bending of a hollow section

[p488] Problem.  A 300 × 200 × 10.0 hot-finished RHS in S355H is 5.0 m long and pinned at both ends, with no intermediate restraint. It carries NEd = 1 100 kN with top end moments My,Ed = 120 kNm and Mz,Ed = 40 kNm, both zero at the bottom (ψ = 0). The larger dimension lies in the major-axis bending plane.

[p489] 2.1 Section and Material Properties

[p491] Material: S355H (BS EN 10210-1), t = 10 mm ≤ 16 mm → fy = 355 MPa; ε = 0.8136.

[p492] NRk = 3 368.9 kN;  My,Rk = 339.4 kNm;  Mz,Rk = 256.0 kNm

[p493] 2.2 Cross-Section Classification

[p494] 200 mm walls: c/t = (200 − 3 × 10)/10 = 17.0 ≤ 33ε = 26.85 (even in uniform compression) → Class 1

[p495] 300 mm walls: under biaxial bending, Mz puts one 300 mm wall wholly in compression, so it is classified for uniform compression (α = 1.0):

[p496] c/t = (300 − 3 × 10)/10 = 27.0 > 33ε = 26.85 but ≤ 38ε = 30.92 → Class 2

[p497] Overall cross-section: Class 2 — plastic resistances apply.

[p498] 2.3 Cross-Section Resistance

[p499] n = NEd/Npl,Rd = 1 100/3 368.9 = 0.327 → OK

[p500] aw = min[(A − 2bt)/A; 0.5] = min[(9 490 − 4 000)/9 490; 0.5] = 0.500;  af = min[(A − 2ht)/A; 0.5] = (9 490 − 6 000)/9 490 = 0.368

[p501] MN,y,Rd = Mpl,y,Rd(1 − n)/(1 − 0.5aw) = 339.4 × 0.673/0.750 = 304.8 kNm   (Eq. 6.39)

[p502] MN,z,Rd = Mpl,z,Rd(1 − n)/(1 − 0.5af) = 256.0 × 0.673/0.816 = 211.2 kNm   (Eq. 6.40)

[p503] Biaxial (Eq. 6.41) for RHS: α = β = 1.66/(1 − 1.13n2) = 1.66/(1 − 1.13 × 0.3272) = 1.887 (≤ 6).

[p504] (120/304.8)1.887 + (40/211.2)1.887 = 0.172 + 0.043 = 0.215 ≤ 1.0 → OK

[p505] 2.4 Compression Buckling

[p506] Lcr = 5 000 mm about both axes. Hot-finished hollow section → curve a (α = 0.21) for both axes. λ1 = 76.40.

[p508] Torsional and torsional-flexural buckling are not relevant for a closed section with It = 12 910 cm4.

[p509] 2.5 Lateral-Torsional Buckling

[p510] A closed RHS has very high torsional stiffness. Neglecting warping, the elastic critical moment is:

[p511] Mcr ≈ C1(π/L)√(EIzGIt) = 1.77 × (π/5 000) × √(210 000 × 6 278 × 104 × 80 769 × 12 910 × 104) = 13 040 kNm

[p512] λ̄LT = √(339.4/13 040) = 0.16 ≤ 0.4 → χLT = 1.0; lateral-torsional buckling is not a relevant failure mode.

[p513] The member is therefore treated as not susceptible to torsional deformations, and Table B.1 applies.

[p514] 2.6 Combined Bending and Compression

[p515] Table B.1, with Cmy = Cmz = CmLT = 0.60 (Table B.3, ψ = 0).

[p516] ny = 1 100/3 018.0 = 0.364;  nz = 1 100/2 671.0 = 0.412

[p517] kyy = Cmy[1 + (λ̄y − 0.2)ny] ≤ Cmy(1 + 0.8ny) → min(0.684; 0.775) = 0.684

[p518] kzz = Cmz[1 + (λ̄z − 0.2)nz] ≤ Cmz(1 + 0.8nz) (RHS) → min(0.750; 0.798) = 0.750

[p519] kyz = 0.6kzz = 0.450;  kzy = 0.6kyy = 0.410

[p520] Eq. 6.61: 0.3645 + 0.684 × 120/339.4 + 0.450 × 40/256.0 = 0.3645 + 0.2419 + 0.0703 = 0.677

[p521] Eq. 6.62: 0.4118 + 0.410 × 120/339.4 + 0.750 × 40/256.0 = 0.4118 + 0.1451 + 0.1171 = 0.674

[p522] 2.7 Governing Resistance and Conclusion

[p524] Governing check: Eq. 6.61, utilisation 0.677. The 300 × 200 × 10.0 RHS in S355H is ADEQUATE.

[p525] BC5 — 203 × 203 × 52 UKC in S355: mid-height restraint to the minor axis and twist

[p526] Problem.  A 203 × 203 × 52 UKC in S355 is 6.0 m long and pinned at both ends. A mid-height restraint prevents minor-axis displacement and twist. It carries NEd = 600 kN with top end moments My,Ed = 40 kNm and Mz,Ed = 12 kNm, both reducing linearly to zero at the bottom; over the upper 3.0 m segment the moments fall to half their top values.

[p527] 2.1 Section and Material Properties

[p529] Material: S355, tf = 12.5 mm ≤ 16 mm → fy = 355 MPa; ε = 0.8136.

[p530] NRk = 2 353.7 kN;  My,Rk = 201.3 kNm;  Mz,Rk = 93.7 kNm

[p531] 2.2 Cross-Section Classification

[p532] Flange: cf/tf = [(204.3 − 7.9 − 20.4)/2]/12.5 = 88.0/12.5 = 7.04 ≤ 9ε = 7.32 → Class 1

[p533] Web: α = 0.5[1 + 600 × 103/(160.8 × 7.9 × 355)] = 1.17 → α = 1.0; cw/tw = 20.35 ≤ 33ε = 26.85 → Class 1

[p534] Overall cross-section: Class 1.

[p535] 2.3 Cross-Section Resistance

[p536] n = 600/2 353.7 = 0.255;  a = (6 630 − 2 × 204.3 × 12.5)/6 630 = 0.230

[p537] MN,y,Rd = 201.3 × (1 − 0.255)/(1 − 0.115) = 169.4 kNm   (Eq. 6.36)

[p538] n > a → MN,z,Rd = 93.7 × [1 − ((0.255 − 0.230)/(1 − 0.230))2] = 93.6 kNm   (Eq. 6.38)

[p539] Eq. 6.41 with α = 2, β = 5n = 1.275: (40/169.4)2 + (12/93.6)1.275 = 0.056 + 0.073 = 0.129 ≤ 1.0 → OK

[p540] 2.4 Compression Buckling

[p542] Curves: h/b = 1.01 ≤ 1.2 → y-y: b; z-z: c. λ1 = 76.40.

[p544] Torsional: i02 = 89.12 + 51.82 = 10 622 mm2;  Ncr,T = (80 769 × 31.8 × 104 + π2 × 210 000 × 0.167 × 1012/3 0002)/10 622 = (2.568 × 1010 + 3.846 × 1010)/10 622 = 6 039 kN

[p545] Flexural buckling about y-y over the full 6.0 m governs the compression resistance (χy = 0.673).

[p546] 2.5 Lateral-Torsional Buckling

[p547] The upper 3.0 m segment (between the top and the mid-height restraint) governs, with My falling from 40 to 20 kNm: ψ = 0.5 → C1 = 1.31. h/b ≤ 2 → curve b.

[p548] π2EIz/L2 = 4.095 × 106 N;  Iw/Iz = 9 393 mm2;  L2GIt/(π2EIz) = 6 273 mm2

[p549] Mcr = 1.31 × 4.095 × 106 × √(9 393 + 6 273) = 1.31 × 4.095 × 106 × 125.2 = 671.4 kNm

[p550] λ̄LT = √(201.3/671.4) = 0.548 → ΦLT = 0.638 → χLT = 0.940

[p551] Mb,Rd = 0.940 × 201.3 = 189.3 kNm

[p552] 2.6 Combined Bending and Compression

[p553] Table B.2 (open section). Equivalent uniform moment factors (Table B.3), each taken over the segment between the relevant restraints:

[p555] ny = 600/1 584.2 = 0.379;  nz = 600/1 620.4 = 0.370

[p556] kyy = 0.60 × [1 + (0.881 − 0.2) × 0.379] = 0.755 (≤ 0.782) → 0.755

[p557] kzz = 0.80 × [1 + (2 × 0.758 − 0.6) × 0.370] = 1.071 (≤ 0.80 × (1 + 1.4 × 0.370) = 1.215) → 1.071

[p558] kyz = 0.6 × 1.071 = 0.643;  kzy = 1 − 0.1 × 0.758 × 0.370/(0.80 − 0.25) = 0.949 (≥ 0.933) → 0.949

[p559] Eq. 6.61: 0.3787 + 0.755 × 40/189.3 + 0.643 × 12/93.7 = 0.3787 + 0.1595 + 0.0823 = 0.621

[p560] Eq. 6.62: 0.3703 + 0.949 × 40/189.3 + 1.071 × 12/93.7 = 0.3703 + 0.2006 + 0.1372 = 0.708

[p561] 2.7 Governing Resistance and Conclusion

[p563] Governing check: Eq. 6.62, utilisation 0.708. The 203 × 203 × 52 UKC in S355 is ADEQUATE. The mid-height restraint halves the z-z and torsional buckling lengths, leaving y-y buckling over 6.0 m as the critical compression mode.

[p564] Part D — Connections (CN1–CN5)

[p565] All checks to BS EN 1993-1-8:2005 with the UK National Annex, following the SCI P358 design model for simple joints. γM0 = 1.00; γM2 = 1.25; γM3,ser = 1.10; γM,u = 1.10 for tying (accidental) resistances. M20 class 8.8 bolts in 22 mm clearance holes: As = 245 mm2, fub = 800 MPa; shear plane through the threads (αv = 0.6).

[p566] Fv,Rd = αvfubAs/γM2 = 0.6 × 800 × 245/1.25 = 94.1 kN;  Fv,Rd,u = 0.6 × 800 × 245/1.10 = 106.9 kN;  Ft,Rd,u = 0.9 × 800 × 245/1.10 = 160.4 kN   (EC3-1-8 Table 3.4)

[p567] Fillet welds by the simplified method (EC3-1-8 Cl. 4.5.3.3, Eq. 4.3/4.4) with fu of the weaker part and βw = 0.85 (S275):

[p568] fvw,d = fu/(√3βwγM2) = 410/(√3 × 0.85 × 1.25) = 222.8 MPa;  for tying fvw,u = 410/(√3 × 0.85 × 1.10) = 253.2 MPa

[p569] Bearing (EC3-1-8 Table 3.4): Fb,Rd = k1αbfudt/γM2, with αb = min(e1/3d0; p1/3d0 − ¼; fub/fu; 1.0) in the load direction and k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) perpendicular to it.

[p570] CN1 — Fin plate: 406 × 178 × 60 UKB to the flange of a 254 × 254 × 89 UKC

[p571] Problem.  A 406 × 178 × 60 UKB (S275) is connected to the flange of a 254 × 254 × 89 UKC (S275) by a 290 × 100 × 10 mm S275 fin plate, fillet welded to the column flange (8 mm leg, both sides) and bolted to the beam web by one vertical line of four M20 class 8.8 bolts at 70 mm pitch. Plate end distance e1 = 40 mm, plate edge distance e2 = 50 mm, gap 10 mm, plate top 50 mm below the beam top; the bolt line is 50 mm from the column face. Verify for VEd = 250 kN and, separately, a tying force FEd = 80 kN.

[p572] 2.1 Section and Material Properties

[p574] 2.2 Connection Detailing

[p576] 2.3 Bolt Group under Shear

[p577] The shear is taken to act at the face of the column, so the bolt group carries VEd and the moment VEdz. For a single vertical line of bolts (P358): α = 0 and

[p578] β = 6z/[n(n + 1)p1] = 6 × 50/(4 × 5 × 70) = 0.214;  βn = 0.857

[p579] Bolt shear

[p580] VRd = nFv,Rd/√[(1 + αn)2 + (βn)2] = 4 × 94.1/√(1 + 0.8572) = 285.7 kN → VEd/VRd = 250/285.7 = 0.875

[p581] Bearing in the fin plate (tp = 10 mm)

[p582] Vertical: αb = min(40/66; 70/66 − 0.25; 1.95; 1.0) = 0.606;  k1 = min(2.8 × 50/22 − 1.7; 2.5) = 2.5 → Fb,ver,Rd = 2.5 × 0.606 × 410 × 20 × 10/1.25 = 99.4 kN

[p583] Horizontal: αb = min(50/66; 1.95; 1.0) = 0.758;  k1 = min(2.8 × 40/22 − 1.7; 1.4 × 70/22 − 1.7; 2.5) = 2.5 → Fb,hor,Rd = 124.2 kN

[p584] VRd = n/√[((1 + αn)/Fb,ver,Rd)2 + (βn/Fb,hor,Rd)2] = 4/√[(1/99.4)2 + (0.857/124.2)2] = 327.9 kN → 250/327.9 = 0.762

[p585] Bearing in the beam web (tw = 7.9 mm)

[p586] The beam is unnotched, so there is no vertical end distance on the beam web; horizontally the end distance is e2,b = 40 mm.

[p587] Vertical: αb = min(70/66 − 0.25; 1.95; 1.0) = 0.811;  k1 = min(2.8 × 40/22 − 1.7; 2.5) = 2.5 → Fb,ver,Rd = 2.5 × 0.811 × 410 × 20 × 7.9/1.25 = 105.0 kN

[p588] Horizontal: αb = min(40/66; 1.95; 1.0) = 0.606;  k1 = min(1.4 × 70/22 − 1.7; 2.5) = 2.5 → Fb,hor,Rd = 78.5 kN

[p589] VRd = 4/√[(1/105.0)2 + (0.857/78.5)2] = 276.1 kN → 250/276.1 = 0.905

[p590] 2.4 Fin Plate Resistance

[p591] Gross shear (P358, the factor 1.27 allows for coexisting bending): VRd,g = (hptp/1.27)fy/(√3γM0) = (290 × 10/1.27) × 275/√3 = 362.5 kN → 0.690

[p592] Net shear: Av,net = tp(hp − nd0) = 10 × (290 − 4 × 22) = 2 020 mm2;  VRd,n = Av,netfu/(√3γM2) = 2 020 × 410/(√3 × 1.25) = 382.5 kN → 0.654

[p593] Block tearing (EC3-1-8 Eq. 3.10): Ant = tp(e2 − d0/2) = 390 mm2;  Anv = tp[hp − e1 − (n − 0.5)d0] = 10 × (290 − 40 − 77) = 1 730 mm2

[p594] VRd,b = 0.5fuAnt/γM2 + fyAnv/(√3γM0) = 0.5 × 410 × 390/1.25 + 275 × 1 730/√3 = 64.0 + 274.7 = 338.6 kN → 0.738

[p595] Bending (P358): hp = 290 mm ≥ 2.73z = 136.5 mm → plate bending is not critical. Plate stability: short fin plate (2.2), so lateral-torsional buckling of the plate need not be checked.

[p596] 2.5 Supported Beam Web

[p597] For an unnotched beam the full shear area of the section is available (Cl. 6.2.6(3)(a)):

[p598] Av = A − 2btf + (tw + 2r)tf = 7 650 − 2 × 177.9 × 12.8 + (7.9 + 20.4) × 12.8 = 3 458 mm2 (≥ ηhwtw = 3 008 mm2)

[p599] Gross: Vpl,Rd = 3 458 × 275/√3 = 549.0 kN → 0.455

[p600] Net: Av,net = 3 458 − 4 × 22 × 7.9 = 2 763 mm2 → VRd,n = 2 763 × 410/(√3 × 1.25) = 523.2 kN → 0.478

[p601] Block tearing of the web is not a possible mode for an unnotched beam, because the web continues above the bolt group. Bearing in the web is checked in 2.3 (0.905).

[p602] 2.6 Weld Resistance

[p603] Detailing: s = 8 mm ≥ 0.8tp = 8 mm, so the welds are full strength and are stronger than the plate (P358). Check by the simplified method, including the eccentricity z, with effective length lw = hp − 2s = 274 mm on each side:

[p604] Fw,Rd = fvw,da = 222.8 × 5.66 = 1 260 N/mm

[p605] Vertical: VEd/(2lw) = 250 × 103/548 = 456.2 N/mm;  from moment: VEdz/(2lw2/6) = 250 × 103 × 50/(2 × 2742/6) = 499.5 N/mm

[p606] Resultant = √(456.22 + 499.52) = 676.5 N/mm ≤ 1 260 N/mm → 0.537

[p607] 2.7 Tying Resistance (FEd = 80 kN, γM,u = 1.10)

[p609] 2.8 Governing Resistance and Conclusion

[p611] Governing check: bearing in the supported beam web under the eccentric shear, utilisation 0.905. The fin plate connection is ADEQUATE for VEd = 250 kN and FEd = 80 kN.

[p612] CN2 — Fin plate with notched beam: 356 × 171 × 51 UKB to the web of a 533 × 210 × 92 UKB

[p613] Problem.  A 356 × 171 × 51 UKB secondary beam (S275) frames into the web of a 533 × 210 × 92 UKB primary beam (S275) with the top flanges level; the secondary beam has a top-flange notch 50 mm deep and 120 mm long. A 220 × 100 × 10 mm S275 fin plate is welded to the primary web (8 mm fillet welds, both sides) and bolted to the secondary web with one line of three M20 class 8.8 bolts at 70 mm pitch; e1 = 40 mm, e2 = 50 mm, gap 10 mm, plate top 70 mm below the beam tops, bolt line 50 mm from the supporting web face. Verify for VEd = 150 kN and, separately, FEd = 60 kN.

[p614] 2.1 Section and Material Properties

[p616] 2.2 Connection Detailing

[p618] 2.3 Bolt Group under Shear

[p619] β = 6z/[n(n + 1)p1] = 6 × 50/(3 × 4 × 70) = 0.357;  βn = 1.071

[p620] Bolt shear: VRd = 3 × 94.1/√(1 + 1.0712) = 192.6 kN → 150/192.6 = 0.779

[p621] Fin plate bearing: Fb,ver,Rd = 99.4 kN (αb = 0.606, k1 = 2.5); Fb,hor,Rd = 124.2 kN (αb = 0.758, k1 = 2.5)

[p622] VRd = 3/√[(1/99.4)2 + (1.071/124.2)2] = 226.4 kN → 0.663

[p623] Beam web bearing (tw = 7.4 mm). The upward reaction on the web acts towards the notch cut, so the vertical end distance is e1,b = 60 mm:

[p624] Vertical: αb = min(60/66; 70/66 − 0.25; 1.95; 1.0) = 0.811;  k1 = min(2.8 × 40/22 − 1.7; 2.5) = 2.5 → Fb,ver,Rd = 98.4 kN

[p625] Horizontal: αb = min(40/66; 1.95; 1.0) = 0.606;  k1 = min(2.8 × 60/22 − 1.7; 1.4 × 70/22 − 1.7; 2.5) = 2.5 → Fb,hor,Rd = 73.6 kN

[p626] VRd = 3/√[(1/98.4)2 + (1.071/73.6)2] = 168.9 kN → 150/168.9 = 0.888

[p627] 2.4 Fin Plate and Beam-Web Resistance

[p628] Fin plate gross shear: (220 × 10/1.27) × 275/√3 = 275.0 kN → 0.545

[p629] Fin plate net shear: Av,net = 10 × (220 − 66) = 1 540 mm2 → 1 540 × 410/(√3 × 1.25) = 291.6 kN → 0.514

[p630] Fin plate block tearing: Ant = 390 mm2; Anv = 10 × (220 − 40 − 2.5 × 22) = 1 250 mm2 → 64.0 + 198.5 = 262.4 kN → 0.572

[p631] Plate bending: hp = 220 mm ≥ 2.73z = 136.5 mm → not critical. Short plate → no plate LTB check.

[p632] Beam-web shear is checked on the notched section in 2.5.

[p633] 2.5 Notched Beam Resistance

[p634] The remaining tee (depth hT = 355.0 − 50 = 305.0 mm) consists of the web and the bottom flange:

[p635] AT = 7.4 × (305.0 − 11.5) + 171.5 × 11.5 = 2 171.9 + 1 972.3 = 4 144.1 mm2;  ȳ = 85.7 mm from the underside

[p636] IT = 3.965 × 107 mm4;  Wel,N = IT/(305.0 − 85.7) = 180 790 mm3

[p637] Shear (P358, single notch)

[p638] Av,N = AT − btf + (tw + 2r)tf/2 = 4 144.1 − 1 972.3 + (7.4 + 20.4) × 11.5/2 = 2 331.7 mm2

[p639] Vpl,N,Rd = 2 331.7 × 275/√3 = 370.2 kN → 0.405

[p640] Net: Av,N,net = 2 331.7 − 3 × 22 × 7.4 = 1 843.3 mm2 → 1 843.3 × 410/(√3 × 1.25) = 349.1 kN → 0.430

[p641] Block tearing of the notched web (Eq. 3.10): Ant = 7.4 × (40 − 11) = 214.6 mm2; Anv = 7.4 × (60 + 2 × 70 − 2.5 × 22) = 1 073.0 mm2 → 0.5 × 410 × 214.6/1.25 + 275 × 1 073.0/√3 = 35.2 + 170.4 = 205.6 kN → 0.730

[p642] Bending at the end of the notch

[p643] The reaction is taken at the face of the supporting web (P358), so the lever arm to the end of the notch is gh + ln = 10 + 120 = 130 mm:

[p644] MEd = VEd(gh + ln) = 150 × 0.130 = 19.5 kNm

[p645] VEd = 150 kN ≤ 0.5Vpl,N,Rd = 185.1 kN → low shear → Mc,N,Rd = Wel,Nfy/γM0 = 180 790 × 275 × 10−6 = 49.7 kNm

[p646] MEd/Mc,N,Rd = 19.5/49.7 = 0.392

[p647] 2.6 Local Stability at the Notch

[p648] P358 limits for a beam notched at the top flange only, assuming the secondary beam is laterally restrained (e.g. by the floor) so that only local notch stability needs checking:

[p649] dn = 50 mm ≤ hb/2 = 177.5 mm → OK

[p650] hb/tw = 355.0/7.4 = 48.0 ≤ 54.3 (S275) → required ln ≤ hb = 355 mm; provided ln = 120 mm → OK

[p651] No further stability check of the notched section is required. If the secondary beam were not laterally restrained, the notch would also have to be allowed for in its LTB check.

[p652] 2.7 Weld and Supporting Member

[p653] Welds: s = 8 mm ≥ 0.8tp = 8 mm → full strength. Simplified-method check with lw = 220 − 16 = 204 mm per side:

[p654] VEd/(2lw) = 367.6 N/mm;  VEdz/(2lw2/6) = 540.7 N/mm → resultant 653.8 N/mm ≤ Fw,Rd = 1 260 N/mm → 0.519

[p655] Primary-beam web, local shear (P358): the plate load spreads into the supporting web on two planes, each carrying VEd/2:

[p656] FRd = hptw,sfy/(√3γM0) = 220 × 10.1 × 275/√3 = 352.8 kN ≥ VEd/2 = 75 kN → 0.213

[p657] Punching shear of the supporting web (P358):

[p658] tp ≤ tw,sfu,s/(fy,pγM2) = 10.1 × 410/(275 × 1.25) = 12.0 mm; provided tp = 10 mm → 0.830

[p659] 2.8 Tying Resistance (FEd = 60 kN, γM,u = 1.10)

[p661] 2.9 Governing Resistance and Conclusion

[p663] Governing check: bearing in the notched beam web, utilisation 0.888. The connection and the notched secondary beam are ADEQUATE.

[p664] CN3 — Partial-depth flexible end plate: 457 × 191 × 67 UKB to the web of a 305 × 305 × 118 UKC

[p665] Problem.  A 457 × 191 × 67 UKB (S275) is connected to the web of a 305 × 305 × 118 UKC (S275) by a 290 × 150 × 10 mm S275 partial-depth end plate, welded to the beam web only (6 mm fillet welds, both sides) and bolted to the column web by two vertical lines of four M20 class 8.8 bolts: pitch 70 mm, end distance 40 mm, cross-centres 90 mm, transverse edge distance 30 mm; plate top 50 mm below the beam top. Verify for VEd = 300 kN and, separately, FEd = 90 kN.

[p666] 2.1 Section and Material Properties

[p668] 2.2 Connection Detailing

[p670] 2.3 Beam-Web Welds

[p671] Effective length per side lw = hp − 2s = 290 − 12 = 278 mm (P358):

[p672] Fw,Rd = fvw,da = 222.8 × 4.24 = 945.2 N/mm

[p673] VRd = 2Fw,Rdlw = 2 × 945.2 × 278 = 525.5 kN → VEd/VRd = 300/525.5 = 0.571

[p674] 2.4 Supported Beam Web

[p675] P358 takes the web shear area adjacent to the end plate as 0.9hptw:

[p676] Vc,Rd = 0.9hptwfy/(√3γM0) = 0.9 × 290 × 8.5 × 275/√3 = 352.2 kN → 300/352.2 = 0.852

[p677] 2.5 Bolt Group and End Plate

[p678] Bolt shear is reduced to 0.8Fv,Rd = 75.3 kN to allow for the tension that end-plate rotation induces in the bolts (P358).

[p679] End plate bearing: all bolts are edge bolts across the plate → k1 = min(2.8 × 30/22 − 1.7; 1.4 × 90/22 − 1.7; 2.5) = 2.118

[p680] Top row: αb = 40/66 = 0.606 → Fb,Rd = 2.118 × 0.606 × 410 × 20 × 10/1.25 = 84.2 kN;  other rows: αb = 0.811 → 112.6 kN

[p681] Column web bearing (t = 12 mm, web continuous): k1 = 2.5, αb = 0.811 → Fb,Rd = 159.5 kN

[p682] Each bolt: FRd = min(75.3; 84.2 or 112.6; 159.5) = 75.3 kN → VRd = 8 × 75.3 = 602.1 kN (EC3-1-8 Cl. 3.7) → 300/602.1 = 0.498

[p683] End plate in shear (P358; two shear planes, one at each bolt line):

[p684] Gross: VRd,g = 2(hptp/1.27)fy/(√3γM0) = 2 × (290 × 10/1.27) × 275/√3 = 725.1 kN → 0.414

[p685] Net: VRd,n = 2tp(hp − n1d0)fu/(√3γM2) = 2 × 2 020 × 410/(√3 × 1.25) = 765.1 kN → 0.392

[p686] Block tearing: Ant = 10 × (30 − 11) = 190 mm2; Anv = 10 × (290 − 40 − 3.5 × 22) = 1 730 mm2 → Feff,2,Rd = 31.2 + 274.7 = 305.8 kN; VRd,b = 2 × 305.8 = 611.7 kN → 0.490

[p687] 2.6 Supporting Column Web

[p688] Bearing per bolt: 300/8 = 37.5 kN ≤ 159.5 kN → 0.235

[p689] Local shear of the column web along each bolt line (VEd/2 = 150 kN per line):

[p690] Gross: tw,chpfy/√3 = 12.0 × 290 × 275/√3 = 552.5 kN → 0.271

[p691] Net: tw,c(hp − 4d0)fu/(√3γM2) = 12.0 × 202 × 410/(√3 × 1.25) = 459.0 kN → 0.327

[p692] Beyond the joint, the reaction is carried by the column as axial load.

[p693] 2.7 Tying Resistance (FEd = 90 kN, γM,u = 1.10)

[p694] End plate and bolts — equivalent T-stub (EC3-1-8 Cl. 6.2.4, Table 6.2, method 2)

[p695] m = (p3 − tw − 2 × 0.8s)/2 = (90 − 8.5 − 9.6)/2 = 35.95 mm;  n = e2 = 30 mm (≤ 1.25m = 44.9 mm);  ew = dw/4 = 37/4 = 9.25 mm

[p696] Σleff = hp = 290 mm;  Mpl,u = 0.25Σlefftp2fy/γM,u = 0.25 × 290 × 102 × 275/1.10 = 1.81 kNm

[p697] Mode 1: F1 = (8n − 2ew)Mpl,u/[2mn − ew(m + n)] = 259.5 kN

[p698] Mode 2: F2 = (2Mpl,u + nΣFt,Rd,u)/(m + n) = (2 × 1.81 × 106 + 30 × 8 × 160.4 × 103)/(35.95 + 30) = 638.5 kN

[p699] Mode 3: F3 = ΣFt,Rd,u = 8 × 160.4 = 1 282.9 kN

[p700] FRd,u = 259.5 kN → 90/259.5 = 0.347

[p701] Supported beam web and welds

[p702] Beam web in tension: twhpfy/γM,u = 8.5 × 290 × 275/1.10 = 616.2 kN → 0.146

[p703] Welds: 2lwfvw,ua = 2 × 278 × 253.2 × 4.24 = 597.2 kN → 0.151

[p704] Supporting column web — yield-line resistance (P358)

[p705] Mu = futw,c2/(4γM,u) = 410 × 12.02/4.4 = 13 418 N·mm/mm

[p706] β1 = p3/dc = 90/246.7 = 0.365;  η1 = (n1 − 1)p1/dc = 210/246.7 = 0.851;  γ1 = d0/dc = 0.089

[p707] FRd,u = [8Mu/(1 − β1)][η1 + 1.5(1 − β1)0.5(1 − γ1)0.5] = 336.7 kN → 0.267

[p708] 2.8 Governing Resistance and Conclusion

[p710] Governing check: shear of the supported beam web adjacent to the end plate, utilisation 0.852. The partial-depth end plate joint is ADEQUATE.

[p711] CN4 — Full-depth flexible end plate: 533 × 210 × 82 UKB to the flange of a 356 × 368 × 153 UKC

[p712] Problem.  A 533 × 210 × 82 UKB (S355) is connected to the flange of a 356 × 368 × 153 UKC (S355) by a full-depth flexible end plate, 250 mm wide and 12 mm thick, in S275, welded all round the beam with 8 mm fillet welds and bolted to the column flange by two vertical lines of six M20 class 8.8 bolts. Cross-centres 140 mm, transverse edge distances 55 mm; the top bolt row is 90 mm below the top of the plate (82 mm below the beam top); vertical pitch 70 mm. Verify for VEd = 750 kN and, separately, FEd = 150 kN.

[p713] 2.1 Section and Material Properties

[p715] Plate depth: the plate projects 90 − 82 = 8 mm above the beam top. Assuming the same projection at the bottom, hp = 528.3 + 2 × 8 = 544.3 mm. The bolt rows lie 90, 160, 230, 300, 370 and 440 mm below the plate top, so the bottom end distance is 544.3 − 440 = 104.3 mm.

[p716] 2.2 Connection Detailing

[p718] 2.3 Beam-to-Plate Welds

[p719] The shear is assigned to the web welds over the depth between the root radii, db = 476.5 mm on each side (the flange welds are ignored, which is conservative):

[p720] VRd = 2Fw,Rddb = 2 × 222.8 × 5.66 × 476.5 = 1 201.1 kN → 750/1 201.1 = 0.624

[p721] 2.4 Supported Beam Web

[p722] Av = A − 2btf + (tw + 2r)tf = 10 400 − 2 × 208.8 × 13.2 + (9.6 + 25.4) × 13.2 = 5 350 mm2 (≥ ηhwtw = 4 818 mm2)

[p723] Vpl,Rd = 5 350 × 355/√3 = 1 096.5 kN → 750/1 096.5 = 0.684

[p724] 2.5 Bolt Group and Connected Parts

[p725] Reduced bolt shear (P358): 0.8Fv,Rd = 75.3 kN

[p726] End plate bearing: k1 = min(2.8 × 55/22 − 1.7; 1.4 × 140/22 − 1.7; 2.5) = 2.5;  top row αb = min(90/66; 1.95; 1.0) = 1.0 → Fb,Rd = 196.8 kN;  inner rows αb = 0.811 → 159.5 kN

[p727] Column flange bearing (t = 20.7 mm, fu = 470 MPa): k1 = 2.5, αb = 0.811 → Fb,Rd = 2.5 × 0.811 × 470 × 20 × 20.7/1.25 = 315.5 kN

[p728] VRd = 12 × min(75.3; 159.5; 315.5) = 12 × 75.3 = 903.2 kN → 750/903.2 = 0.830

[p729] End plate shear (P358, two planes):

[p730] Gross: 2 × (544.3 × 12/1.27) × 275/√3 = 1 633.1 kN → 0.459

[p731] Net: 2 × 12 × (544.3 − 6 × 22) × 410/(√3 × 1.25) = 1 873.9 kN → 0.400

[p732] Block tearing: Ant = 12 × (55 − 11) = 528 mm2; Anv = 12 × (544.3 − 90 − 5.5 × 22) = 3 999.6 mm2 → Feff,2,Rd = 86.6 + 635.0 = 721.6 kN; VRd,b = 1 443.2 kN → 0.520

[p733] 2.6 Supporting Column

[p734] Column flange bearing per bolt: 750/12 = 62.5 kN ≤ 315.5 kN → 0.198

[p735] Local shear of the column flange along each bolt line (VEd/2 = 375 kN):

[p736] Gross: tf,chpfy/√3 = 20.7 × 544.3 × 345/√3 = 2 244.2 kN → 0.167

[p737] Net: 20.7 × (544.3 − 132) × 470/(√3 × 1.25) = 1 852.7 kN → 0.202

[p738] The reaction then passes into the column as axial load; the nominal moment from the eccentric reaction belongs to the column member design, not to this joint check.

[p739] 2.7 Tying Resistance (FEd = 150 kN, γM,u = 1.10)

[p740] End plate and bolts (T-stub, Table 6.2, method 2)

[p741] m = (140 − 9.6 − 2 × 0.8 × 8)/2 = 58.8 mm;  n = min(e2; 1.25m) = 55 mm;  ew = 9.25 mm

[p742] Σleff = hp = 544.3 mm;  Mpl,u = 0.25 × 544.3 × 122 × 275/1.10 = 4.90 kNm

[p743] Mode 1: (8n − 2ew)Mpl,u/[2mn − ew(m + n)] = 381.3 kN;  Mode 2: (2Mpl,u + nΣFt,Rd,u)/(m + n) = 1 016.1 kN;  Mode 3: 12 × 160.4 = 1 924.4 kN

[p744] FRd,u = 381.3 kN → 150/381.3 = 0.393

[p745] Beam web and welds

[p746] Beam web in tension: tw(hb − 2tf)fy/γM,u = 9.6 × 501.9 × 355/1.10 = 1 555.0 kN → 0.096

[p747] Web welds: 2 × 476.5 × 253.2 × 5.66 = 1 364.8 kN → 0.110

[p748] Column flange in bending (EC3-1-8 Cl. 6.2.6.4, Table 6.4, unstiffened flange, group of six rows)

[p749] m = (p3 − tw,c − 2 × 0.8rc)/2 = (140 − 12.3 − 24.3)/2 = 51.7 mm;  e = 115.3 mm;  n = min(emin = 55; 1.25m = 64.6) = 55 mm

[p750] End rows: leff,cp = πm + p = 232.4 mm; leff,nc = 2m + 0.625e + 0.5p = 210.4 mm;  inner rows: 2p = 140 mm (cp), p = 70 mm (nc)

[p751] Σleff,1 = Σleff,2 = 2 × 210.4 + 4 × 70 = 700.8 mm;  Mpl,u = 0.25 × 700.8 × 20.72 × 345/1.10 = 23.55 kNm

[p752] Mode 1: 2 112.1 kN;  Mode 2: 1 433.4 kN;  Mode 3: 1 924.4 kN → FRd,u = 1 433.4 kN → 0.105

[p753] 2.8 Governing Resistance and Conclusion

[p755] Governing check: shear resistance of the bolt group (with the 0.8 allowance for bolt tension), utilisation 0.830. The full-depth end plate joint is ADEQUATE.

[p756] CN5 — Bearing column splice: 305 × 305 × 118 UKC in S355

[p757] Problem.  Two 305 × 305 × 118 UKC lengths in S355 are spliced with the ends prepared for full contact in bearing. External flange cover plates (630 × 210 × 15 mm, S275) are bolted to each flange with preloaded M20 class 8.8 bolts, slip factor 0.2 (class D surfaces): two bolts across at 150 mm gauge with 30 mm edge distances, three rows each side of the joint at 90 mm pitch, end distances 75 mm (plate) and 60 mm (column). Web cover plates (300 × 170 × 10 mm, S275) have two rows of two M20 8.8 bolts each side: pitch 75 mm, gauge 100 mm, end distances 40 mm (column) and 35 mm (plate), edge distance 35 mm. ULS: NEd = 1 500 kN compression (NEd,G = 900 kN permanent), MEd = 260 kNm. SLS: N = 1 100 kN (700 kN permanent), M = 145 kNm. Accidental tying force 300 kN.

[p758] 2.1 Section and Material Properties

[p760] 2.2 Splice Detailing and Load Transfer

[p761] The column ends are prepared for full contact, so compression passes by direct bearing. The moment is resolved into a couple between the flanges; the flange cover plates carry any net tension in a flange, and the web cover plates locate and align the web. The preloaded bolts form a Category B connection (EC3-1-8 Cl. 3.4.1): no slip at SLS, and shear and bearing checks at ULS.

[p763] 2.3 Net Tension in Flange Plates

[p764] Following P358, the moment is taken as a couple about the flange centroids (lever arm h − tf = 314.5 − 18.7 = 295.8 mm), the axial compression is shared equally by the flanges, and only the compression that is certain to be present is relied on:

[p765] FEd = M/(h − tf) − N/2

[p767] Net tension occurs and is significant: at ULS it is 429.0 kN, about 22 % of the flange tension resistance btffy = 307.4 × 18.7 × 345 = 1 983 kN. The cover plates and bolts are therefore designed for FEd = 429.0 kN at ULS, and slip is checked at SLS for 140.2 kN.

[p768] Lever arm: with the overall depth h = 314.5 mm instead of h − tf, the forces would be 376.7 kN (ULS) and 111.0 kN (SLS). The flange-centroid lever arm is used here because it is the more conservative choice.

[p769] 2.4 Flange Cover-Plate Resistance (FEd = 429.0 kN)

[p770] Gross section: Npl,Rd = Afy/γM0 = 210 × 15 × 275 = 866.2 kN → 0.495

[p771] Net section: Nu,Rd = 0.9Anetfu/γM2 = 0.9 × (210 − 2 × 22) × 15 × 410/1.25 = 735.0 kN → 0.584

[p772] Block tearing, concentric (EC3-1-8 Eq. 3.9), with shear planes along the two bolt lines from the plate end: Anv = 2 × 15 × (75 + 2 × 90 − 2.5 × 22) = 6 000 mm2

[p773] Central block: Ant = 15 × (150 − 22) = 1 920 mm2 → 410 × 1 920/1.25 + 275 × 6 000/√3 = 629.8 + 952.6 = 1 582.4 kN → 0.271

[p774] Outer blocks: Ant = 2 × 15 × (30 − 11) = 570 mm2 → 187.0 + 952.6 = 1 139.6 kN → 0.376

[p775] 2.5 Flange Bolt-Group Resistance (ULS)

[p776] Bolt shear (single shear): Fv,Rd = 94.1 kN → VRd = 6 × 94.1 = 564.5 kN → 429.0/564.5 = 0.760

[p777] Bearing on the cover plate: k1 = min(2.8 × 30/22 − 1.7; 1.4 × 150/22 − 1.7; 2.5) = 2.118;  αb = min(75/66; 90/66 − 0.25; 1.95; 1.0) = 1.0 → Fb,Rd = 2.118 × 1.0 × 410 × 20 × 15/1.25 = 208.4 kN

[p778] Bearing on the column flange: edge distance (307.4 − 150)/2 = 78.7 mm → k1 = 2.5;  end row αb = min(60/66; 800/470; 1.0) = 0.909 → Fb,Rd = 2.5 × 0.909 × 470 × 20 × 18.7/1.25 = 319.6 kN

[p779] Force per bolt 429.0/6 = 71.5 kN → bearing utilisation 0.343 (plate), 0.224 (column flange)

[p780] Because Fv,Rd < Fb,Rd for every bolt, the group resistance is 6Fv,Rd (EC3-1-8 Cl. 3.7).

[p781] 2.6 Slip at Serviceability

[p782] Fs,Rd,ser = ksnμFp,C/γM3,ser = 1.0 × 1 × 0.2 × 137.2/1.10 = 24.9 kN per bolt   (EC3-1-8 Cl. 3.9.1, Eq. 3.6)

[p783] Six bolts each side: 6 × 24.9 = 149.7 kN ≥ FEd,ser = 140.2 kN → 0.937

[p784] The splice does not slip at SLS. Note that the single friction interface (external plates only) halves the slip resistance compared with a double-cover arrangement.

[p785] 2.7 Minimum Splice Resistance

[p786] BS EN 1993-1-8 Cl. 6.2.7.1(14): where members are prepared for full contact in bearing, splice material must be able to transmit 25 % of the maximum compressive force.

[p787] Required: 0.25 × 1 500 = 375 kN

[p788] Provided by the two flange cover connections alone (bolt shear governs): 2 × 564.5 = 1 129.0 kN → 0.332

[p789] The web connection (2.9) adds further resistance, which is not needed for this check.

[p790] 2.8 Tying Resistance (accidental, 300 kN, γM,u = 1.10)

[p791] The tying force is shared equally by the two flange connections (150 kN each); the web connection is conservatively ignored.

[p793] 2.9 Web Connection and Conclusion

[p794] In a bearing splice, compression is transmitted by contact and net tension by the flange cover plates, so no axial force or moment is assigned to the web connection, and no design shear is specified. The web cover plates and bolts are therefore nominal: they locate the column lengths and contribute to robustness, and only the detailing rules need to be met (satisfied in 2.2). For information, each side of the web connection has four bolts in double shear: FRd per bolt = min(2 × 94.1 = 188.2; bearing on the two 10 mm plates 2 × 87.0 = 173.9; bearing on the 12 mm column web 136.7) = 136.7 kN, giving 4 × 136.7 = 546.9 kN per side.

[p796] Governing check: slip resistance at SLS with one friction interface, utilisation 0.937. The bearing splice is ADEQUATE.

[p797] Appendix — Revisions to the Earlier Solution Files

[p798] This document supersedes the four solution files issued earlier (BM1–BM5, CO1–CO5, BC1–BC5 and CN1–CN5). While consolidating them, every calculation was re-run in a script and checked against the scope of its task prompt. The changes are listed below.

[p800] Assumptions Introduced in This Edition

[p801] CN2: the secondary beam is laterally restrained (for example by the floor), so the P358 local-stability limits for the notch apply.

[p802] CN4: the end plate projects 8 mm below the beam as well as above it, so hp = 544.3 mm.

[p803] CN5: the flange force is M/(h − tf) − N/2, the P358 simplified distribution with the lever arm taken between flange centroids; with the overall depth h the SLS slip utilisation would be 0.742.

[p804] CN1–CN4: bolt bearing on a supporting element that is continuous beyond the joint (column web or flange) uses the pitch term of αb only, because there is no free end in the load direction.


Table 1


Problem | Member / joint | Governing check | Utilisation | Result

BM1 | 457 × 191 × 67 UKB, S275 | Bending (LTB not critical) | 0.816 | OK

BM2 | 533 × 210 × 92 UKB, S275 | Lateral-torsional buckling | 0.949 | OK

BM3 | 406 × 178 × 60 UKB, S355 | LTB of central segment | 0.887 | OK

BM4 | 305 × 305 × 97 UKC, S275 | Biaxial member interaction | 0.828 | OK

BM5 | 610 × 229 × 125 UKB, S275 | Bending under high shear | 0.850 | OK

CO1 | 305 × 305 × 118 UKC, S355 | Flexural buckling, z-z | 0.962 | OK

CO2 | 254 × 254 × 89 UKC, S275 | Torsional buckling | 0.808 | OK

CO3 | 203 × 203 × 60 UKC, S355 | Flexural buckling, z-z | 0.853 | OK

CO4 | 250 × 150 × 10.0 RHS, S355H | Flexural buckling, z-z | 0.915 | OK

CO5 | 406 × 178 × 74 UKB strut, S275 | Flexural buckling, z-z | 0.781 | OK

BC1 | 254 × 254 × 73 UKC, S275 | Eq. 6.62 (revised) | 0.817 | OK

BC2 | 305 × 305 × 118 UKC, S355 | Eq. 6.62 | 0.797 | OK

BC3 | 406 × 178 × 60 UKB, S275 | Eq. 6.62 (revised) | 0.988 | OK

BC4 | 300 × 200 × 10.0 RHS, S355H | Eq. 6.61 | 0.677 | OK

BC5 | 203 × 203 × 52 UKC, S355 | Eq. 6.62 | 0.708 | OK

CN1 | Fin plate, 406 UKB to UKC flange | Bearing in beam web (revised) | 0.905 | OK

CN2 | Fin plate, notched 356 UKB to UKB web | Bearing in beam web (revised) | 0.888 | OK

CN3 | Partial-depth end plate to UKC web | Beam-web shear (revised) | 0.852 | OK

CN4 | Full-depth end plate to UKC flange | Bolt-group shear (revised) | 0.830 | OK

CN5 | Bearing splice, 305 × 305 × 118 UKC | Slip at SLS (revised) | 0.937 | OK


Table 2


Factor | Value | Used for

γM0 | 1.00 | Cross-section resistance (yield)

γM1 | 1.00 | Member buckling resistance

γM2 | 1.25 | Net section (ultimate), bolts, welds, bearing

γM3,ser | 1.10 | Slip resistance of preloaded bolts at SLS

γM,u | 1.10 | Tying (accidental) resistances, as used in SCI P358


Table 3


Grade | fy, t ≤ 16 mm | fy, 16 < t ≤ 40 mm | fu

S275 (BS EN 10025-2) | 275 MPa | 265 MPa | 410 MPa

S355 (BS EN 10025-2) | 355 MPa | 345 MPa | 470 MPa

S355H (BS EN 10210-1) | 355 MPa | 345 MPa | 470 MPa


Table 4


Property | Value | Property | Value

h | 453.4 mm | A | 85.5 cm2

b | 189.9 mm | Iy | 29 380 cm4

tw | 8.5 mm | Iz | 1 452 cm4

tf | 12.7 mm | Wel,y | 1 296 cm3

r | 10.2 mm | Wpl,y | 1 471 cm3

d | 407.6 mm | Iw | 0.705 dm6

 |  | It | 37.1 cm4


Table 5


Check | Utilisation | Result

Shear, Vz,Ed/Vpl,Rd | 0.285 | OK

Bending, My,Ed/Mc,y,Rd | 0.816 | OK

Lateral-torsional buckling (χLT = 1.0) | 0.816 | OK


Table 6


Property | Value | Property | Value

h | 533.1 mm | A | 117 cm2

b | 209.3 mm | Iy | 55 230 cm4

tw | 10.1 mm | Iz | 2 389 cm4

tf | 15.6 mm | Wel,y | 2 072 cm3

r | 12.7 mm | Wpl,y | 2 360 cm3

d | 476.5 mm | Iw | 1.60 dm6

 |  | It | 75.7 cm4


Table 7


Check | Utilisation | Result

Shear | 0.264 | OK

Bending (cross-section) | 0.555 | OK

Lateral-torsional buckling | 0.949 | OK


Table 8


Property | Value | Property | Value

h | 406.4 mm | A | 76.5 cm2

b | 177.9 mm | Iy | 21 596 cm4

tw | 7.9 mm | Iz | 1 203 cm4

tf | 12.8 mm | Wel,y | 1 063 cm3

r | 10.2 mm | Wpl,y | 1 199 cm3

d | 360.4 mm | Iw | 0.466 dm6

 |  | It | 33.3 cm4


Table 9


Check | Utilisation | Result

Shear | 0.159 | OK

Bending (cross-section) | 0.705 | OK

LTB, central segment | 0.887 | OK


Table 10


Property | Value | Property | Value

h | 307.9 mm | A | 123 cm2

b | 305.3 mm | Iy | 22 249 cm4

tw | 9.9 mm | Iz | 7 308 cm4

tf | 15.4 mm | Wpl,y | 1 592 cm3

r | 15.2 mm | Wpl,z | 726 cm3

d | 246.7 mm | Iw | 1.56 dm6

 |  | It | 91.2 cm4


Table 11


Check | Utilisation | Result

Shear, Vz,Ed | 0.358 | OK

Shear, Vy,Ed | 0.024 | OK

Bending about y-y | 0.571 | OK

Bending about z-z | 0.225 | OK

Biaxial cross-section (Eq. 6.41) | 0.551 | OK

LTB, My,Ed/Mb,Rd | 0.603 | OK

Biaxial member interaction | 0.828 | OK


Table 12


Property | Value | Property | Value

h | 612.2 mm | A | 159 cm2

b | 229.0 mm | Iy | 98 610 cm4

tw | 11.9 mm | Iz | 3 932 cm4

tf | 19.6 mm | Wel,y | 3 221 cm3

r | 12.7 mm | Wpl,y | 3 676 cm3

d | 547.6 mm | Iw | 3.45 dm6

 |  | It | 154 cm4


Table 13


Check | Utilisation | Result

Shear, short span | 0.833 | OK

Bending under high shear, My,Ed/My,V,Rd | 0.850 | OK

LTB, longer segment (χLT = 1.0) | 0.750 | OK


Table 14


Property | Value | Property | Value

h | 314.5 mm | A | 150 cm2

b | 307.4 mm | Iy / Iz | 27 672 / 9 059 cm4

tw | 12.0 mm | iy / iz | 13.6 / 7.77 cm

tf | 18.7 mm | Wpl,y / Wpl,z | 1 958 / 895 cm3

r | 15.2 mm | Iw | 1.98 dm6

d | 246.7 mm | It | 161 cm4


Table 15


Mode | Nb,Rd (kN) | Utilisation | Result

Cross-section | 5 175.0 | 0.618 | OK

Flexural buckling y-y | 4 633.6 | 0.691 | OK

Flexural buckling z-z | 3 328.1 | 0.962 | OK

Torsional buckling | 3 887.2 | 0.823 | OK


Table 16


Property | Value | Property | Value

h | 260.3 mm | A | 113 cm2

b | 256.3 mm | Iy / Iz | 14 268 / 4 857 cm4

tw | 10.3 mm | iy / iz | 11.2 / 6.55 cm

tf | 17.3 mm | Wpl,y / Wpl,z | 1 224 / 575 cm3

r | 12.7 mm | Iw | 0.717 dm6

d | 200.3 mm | It | 102 cm4


Table 17


Axis / mode | Buckling length | Basis

y-y (major) | Lcr,y = 7 000 mm | No major-axis restraint at mid-height

z-z (minor) | Lcr,z = 3 500 mm | Mid-height tie prevents minor-axis displacement

Torsional | Lcr,T = 7 000 mm | Tie gives no torsional restraint


Table 18


Mode | Lcr (mm) | λ̄ | χ | Nb,Rd (kN) | Utilisation

Flexural y-y | 7 000 | 0.707 | 0.780 | 2 335.3 | 0.771

Flexural z-z | 3 500 | 0.604 | 0.783 | 2 344.2 | 0.768

Torsional | 7 000 | 0.669 | 0.744 | 2 227.7 | 0.808


Table 19


Property | Value | Property | Value

h | 209.6 mm | A | 76.4 cm2

b | 205.8 mm | Iy / Iz | 6 125 / 2 065 cm4

tw | 9.4 mm | iy / iz | 8.96 / 5.20 cm

tf | 14.2 mm | Wpl,y / Wpl,z | 656 / 305 cm3

r | 10.2 mm | Iw | 0.197 dm6

d | 160.8 mm | It | 47.2 cm4


Table 20


Mode | Lcr (mm) | λ̄ | χ | Nb,Rd (kN) | Utilisation

Flexural y-y | 3 825 | 0.559 | 0.857 | 2 324.9 | 0.559

Flexural z-z | 3 825 | 0.963 | 0.562 | 1 523.7 | 0.853

Torsional | 3 825 | 0.664 | 0.747 | 2 025.7 | 0.642


Table 21


Property | Value | Property | Value

h × b × t | 250 × 150 × 10.0 mm | A | 74.9 cm2

Mass | 58.8 kg/m | Iy / Iz | 6 174 / 2 755 cm4

iy / iz | 9.08 / 6.06 cm | Wpl,y / Wpl,z | 611 / 426 cm3

 |  | It | 6 090 cm4


Table 22


Mode | λ̄ | χ | Nb,Rd (kN) | Utilisation

Flexural y-y | 0.865 | 0.757 | 2 011.7 | 0.572

Flexural z-z | 1.296 | 0.473 | 1 256.6 | 0.915

Torsional | — | — | not critical | —


Table 23


Property | Value | Property | Value

h | 412.8 mm | A | 94.5 cm2

b | 179.5 mm | Iy / Iz | 27 310 / 1 545 cm4

tw | 9.5 mm | iy / iz | 17.0 / 4.04 cm

tf | 16.0 mm | Wpl,y / Wpl,z | 1 501 / 267 cm3

r | 10.2 mm | Iw | 0.608 dm6

d | 360.4 mm | It | 62.8 cm4


Table 24


Mode | λ̄ | Curve | χ | Nb,Rd (kN) | Utilisation

Flexural y-y | 0.203 | a | 0.999 | 2 596.9 | 0.539

Flexural z-z | 0.856 | b | 0.690 | 1 792.3 | 0.781

Torsional | 0.645 | b | 0.814 | 2 115.0 | 0.662


Table 25


Property | Value | Property | Value

h / b | 254.1 / 254.6 mm | A | 93.1 cm2

tw / tf | 8.6 / 14.2 mm | Iy / Iz | 11 407 / 3 908 cm4

r | 12.7 mm | iy / iz | 11.1 / 6.48 cm

d | 200.3 mm | Wpl,y / Wpl,z | 992 / 465 cm3

Iw | 0.562 dm6 | It | 57.6 cm4


Table 26


Mode | Lcr (mm) | λ̄ | Φ | χ | Nb,Rd (kN)

Flexural y-y | 5 000 | 0.519 | 0.689 | 0.876 | 2 242.1

Flexural z-z | 5 000 | 0.889 | 1.064 | 0.607 | 1 553.2

Torsional | 5 000 | 0.674 | 0.843 | 0.741 | 1 896.5


Table 27


Check | Utilisation | Result

Cross-section, biaxial (Eq. 6.41) | 0.094 | OK

Eq. 6.61 | 0.582 | OK

Eq. 6.62 | 0.817 | OK


Table 28


Property | Value | Property | Value

h / b | 314.5 / 307.4 mm | A | 150 cm2

tw / tf | 12.0 / 18.7 mm | Iy / Iz | 27 672 / 9 059 cm4

r | 15.2 mm | iy / iz | 13.6 / 7.77 cm

d | 246.7 mm | Wpl,y / Wpl,z | 1 958 / 895 cm3

Iw | 1.98 dm6 | It | 161 cm4


Table 29


Mode | Lcr (mm) | λ̄ | Φ | χ | Nb,Rd (kN)

Flexural y-y | 4 500 | 0.427 | 0.630 | 0.915 | 4 736.3

Flexural z-z | 4 500 | 0.747 | 0.913 | 0.695 | 3 597.8

Torsional | 4 500 | 0.618 | 0.793 | 0.775 | 4 009.7


Table 30


Check | Utilisation | Result

Cross-section (Eq. 6.31) | 0.409 | OK

Eq. 6.61 | 0.583 | OK

Eq. 6.62 | 0.797 | OK


Table 31


Property | Value | Property | Value

h / b | 406.4 / 177.9 mm | A | 76.5 cm2

tw / tf | 7.9 / 12.8 mm | Iy / Iz | 21 596 / 1 203 cm4

r | 10.2 mm | iy / iz | 16.8 / 3.97 cm

d | 360.4 mm | Wpl,y / Wpl,z | 1 199 / 209 cm3

Iw | 0.466 dm6 | It | 33.3 cm4


Table 32


Mode | Lcr (mm) | λ̄ | Φ | χ | Nb,Rd (kN)

Flexural y-y | 9 000 | 0.617 | 0.734 | 0.883 | 1 858.4

Flexural z-z | 3 000 | 0.871 | 0.993 | 0.680 | 1 430.7

Torsional | 3 000 | 0.683 | 0.816 | 0.793 | 1 668.2


Table 33


Check | Utilisation | Result

Shear | 0.178 | OK

Cross-section, N + My | 0.667 | OK

Eq. 6.61 | 0.967 | OK

Eq. 6.62 | 0.988 | OK


Table 34


Property | Value | Property | Value

h × b × t | 300 × 200 × 10.0 mm | A | 94.9 cm2

Iy / Iz | 11 820 / 6 278 cm4 | iy / iz | 11.2 / 8.13 cm

Wpl,y / Wpl,z | 956 / 721 cm3 | It | 12 910 cm4


Table 35


Mode | Lcr (mm) | λ̄ | Φ | χ | Nb,Rd (kN)

Flexural y-y | 5 000 | 0.584 | 0.711 | 0.896 | 3 018.0

Flexural z-z | 5 000 | 0.805 | 0.888 | 0.793 | 2 671.0


Table 36


Check | Utilisation | Result

Cross-section, biaxial (Eq. 6.41) | 0.215 | OK

Eq. 6.61 | 0.677 | OK

Eq. 6.62 | 0.674 | OK


Table 37


Property | Value | Property | Value

h / b | 206.2 / 204.3 mm | A | 66.3 cm2

tw / tf | 7.9 / 12.5 mm | Iy / Iz | 5 259 / 1 778 cm4

r | 10.2 mm | iy / iz | 8.91 / 5.18 cm

d | 160.8 mm | Wpl,y / Wpl,z | 567 / 264 cm3

Iw | 0.167 dm6 | It | 31.8 cm4


Table 38


Axis / mode | Buckling length | Basis

y-y | Lcr,y = 6 000 mm | No major-axis restraint at mid-height

z-z | Lcr,z = 3 000 mm | Mid-height minor-axis restraint

Torsional | Lcr,T = 3 000 mm | Mid-height twist restraint


Table 39


Mode | λ̄ | Φ | χ | Nb,Rd (kN)

Flexural y-y | 0.881 | 1.004 | 0.673 | 1 584.2

Flexural z-z | 0.758 | 0.924 | 0.689 | 1 620.4

Torsional | 0.624 | 0.799 | 0.771 | 1 814.4


Table 40


Factor | Segment and moment diagram | ψ | Cm

Cmy | Full 6.0 m (y-y braced at the ends only): My 40 → 0 | 0 | 0.60

Cmz | Upper 3.0 m (z-z restraint at mid-height): Mz 12 → 6 | 0.5 | 0.80

CmLT | Upper 3.0 m (twist restraint at mid-height): My 40 → 20 | 0.5 | 0.80


Table 41


Check | Utilisation | Result

Cross-section, biaxial (Eq. 6.41) | 0.129 | OK

Eq. 6.61 | 0.621 | OK

Eq. 6.62 | 0.708 | OK


Table 42


Component | Data

Beam 406 × 178 × 60 UKB, S275 | hb = 406.4, b = 177.9, tw = 7.9, tf = 12.8, r = 10.2 mm; A = 76.5 cm2; fy = 275, fu = 410 MPa

Column 254 × 254 × 89 UKC, S275 | flange tf = 17.3 mm (supporting face)

Fin plate 290 × 100 × 10, S275 | hp = 290, tp = 10 mm; fy = 275, fu = 410 MPa

Bolts | 4 × M20 8.8, n = 4, p1 = 70, e1 = 40, e2 = 50 mm

Welds | s = 8 mm leg, a = 0.707s = 5.66 mm, both sides

Geometry | z = 50 mm (column face to bolt line); beam-web end distance e2,b = 50 − 10 = 40 mm


Table 43


Requirement | Limit | Provided | Result

Plate thickness for ductility (P358), tp ≤ 0.5d | 10 mm | 10 mm | OK

Plate depth for torsional restraint (P358), hp ≥ 0.6hb | 243.8 mm | 290 mm | OK

End distance e1 ≥ 1.2d0 (EC3-1-8 Table 3.3) | 26.4 mm | 40 mm | OK

Edge distance e2 ≥ 1.2d0 | 26.4 mm | 50 mm | OK

Beam-web end distance e2,b ≥ 2d (P358) | 40 mm | 40 mm | OK

Pitch 2.2d0 ≤ p1 ≤ min(14t; 200) | 48.4–140 mm | 70 mm | OK

Gap for rotation (P358) | ≥ 10 mm | 10 mm | OK

Short fin plate, zp ≤ tp/0.15 (no plate LTB check) | 66.7 mm | 50 mm | OK

Full-strength welds, s ≥ 0.8tp (P358, S275) | 8 mm | 8 mm | OK

Plate clear of bottom flange and root | bottom of plate 340 mm | root at 383.4 mm | OK


Table 44


Mode | Calculation | Resistance (kN) | Utilisation

Bolt shear | nFv,Rd,u = 4 × 106.9 | 427.6 | 0.187

Bearing, fin plate (horizontal) | 4 × 124.2 × 1.25/1.10 | 564.7 | 0.142

Bearing, beam web (horizontal) | 4 × 78.5 × 1.25/1.10 | 356.9 | 0.224

Fin plate, gross tension | hptpfy/γM0 = 290 × 10 × 275 | 797.5 | 0.100

Fin plate, net tension | 0.9 × 2 020 × 410/1.10 | 677.6 | 0.118

Fin plate, block tearing | Ant = tp(n − 1)(p1 − d0) = 1 440; Anv = 2tp(e2 − d0/2) = 780: 410 × 1 440/1.10 + 275 × 780/(√3 × 1.10) | 649.3 | 0.123

Beam web, gross tension | hptwfy = 290 × 7.9 × 275 | 630.0 | 0.127

Beam web, net tension | 0.9 × 7.9 × (290 − 88) × 410/1.10 | 535.3 | 0.149

Beam web, block tearing | Ant = 1 137.6; Anv = 2 × 7.9 × 29 = 458.2 | 490.2 | 0.163


Table 45


Check | Utilisation | Result

Bolt shear (eccentric group) | 0.875 | OK

Bearing in fin plate | 0.762 | OK

Bearing in beam web | 0.905 | OK

Fin plate shear (gross / net / block) | 0.690 / 0.654 / 0.738 | OK

Beam web shear (gross / net) | 0.455 / 0.478 | OK

Weld | 0.537 | OK

Tying (maximum) | 0.224 | OK


Table 46


Component | Data

Secondary beam 356 × 171 × 51 UKB, S275 | hb = 355.0, b = 171.5, tw = 7.4, tf = 11.5, r = 10.2 mm; fy = 275, fu = 410 MPa

Primary beam 533 × 210 × 92 UKB, S275 | supporting web tw = 10.1 mm; fy = 275, fu = 410 MPa

Fin plate 220 × 100 × 10, S275 | hp = 220, tp = 10 mm

Bolts | 3 × M20 8.8, p1 = 70, e1 = 40, e2 = 50 mm; z = 50 mm

Notch | dn = 50 mm deep, ln = 120 mm long (top flange)

Derived distances | e2,b = 50 − 10 = 40 mm (beam end to bolt line); e1,b = 70 + 40 − 50 = 60 mm (top bolt to notch cut)


Table 47


Requirement | Limit | Provided | Result

tp ≤ 0.5d (P358) | 10 mm | 10 mm | OK

hp ≥ 0.6hb (P358) | 213.0 mm | 220 mm | OK

e1, e2, e1,b ≥ 1.2d0 (Table 3.3) | 26.4 mm | 40 / 50 / 60 mm | OK

e2,b ≥ 2d (P358) | 40 mm | 40 mm | OK

Pitch 2.2d0 ≤ p1 ≤ 140 mm | 48.4–140 mm | 70 mm | OK

Gap (P358) | ≥ 10 mm | 10 mm | OK

Short fin plate, zp ≤ tp/0.15 | 66.7 mm | 50 mm | OK

Full-strength welds, s ≥ 0.8tp | 8 mm | 8 mm | OK

Plate below the notch cut | within the remaining web | top of plate 20 mm below the cut | OK

Plate clear of bottom flange and root | ≤ 355 − 21.7 = 333.3 mm | bottom of plate at 290 mm | OK

Notch depth (P358), dn ≤ hb/2 | 177.5 mm | 50 mm | OK


Table 48


Mode | Calculation | Resistance (kN) | Utilisation

Bolt shear | 3 × 106.9 | 320.7 | 0.187

Bearing, fin plate (horizontal) | 3 × 141.2 | 423.6 | 0.142

Bearing, beam web (horizontal) | 3 × 73.6 × 1.25/1.10 = 3 × 83.6 | 250.7 | 0.239

Fin plate, gross / net tension | 220 × 10 × 275; 0.9 × 1 540 × 410/1.10 | 605.0 / 516.6 | 0.099 / 0.116

Fin plate, block tearing | Ant = 960, Anv = 780 mm2 | 470.4 | 0.128

Beam web, gross / net tension | 220 × 7.4 × 275; 0.9 × 7.4 × 154 × 410/1.10 | 447.7 / 382.3 | 0.134 / 0.157

Beam web, block tearing | Ant = 710.4, Anv = 429.2 mm2 | 326.7 | 0.184


Table 49


Check | Utilisation | Result

Bolt shear | 0.779 | OK

Bearing in fin plate | 0.663 | OK

Bearing in beam web | 0.888 | OK

Fin plate shear (gross / net / block) | 0.545 / 0.514 / 0.572 | OK

Notched web shear (gross / net / block) | 0.405 / 0.430 / 0.730 | OK

Bending at notch | 0.392 | OK

Weld | 0.519 | OK

Supporting web (local shear / punching) | 0.213 / 0.830 | OK

Tying (maximum) | 0.239 | OK


Table 50


Component | Data

Beam 457 × 191 × 67 UKB, S275 | hb = 453.4, tw = 8.5, tf = 12.7, r = 10.2 mm; fy = 275, fu = 410 MPa

Column 305 × 305 × 118 UKC, S275 | tw,c = 12.0 mm, dc = 246.7 mm (between fillets); fy = 275, fu = 410 MPa

End plate 290 × 150 × 10, S275 | hp = 290, bp = 150, tp = 10 mm

Bolts | 8 × M20 8.8: n1 = 4 rows, p1 = 70, e1 = 40, p3 = 90, e2 = 30 mm

Welds | s = 6 mm, a = 4.24 mm, both sides of the beam web


Table 51


Requirement | Limit | Provided | Result

Ductility of plate (EC3-1-8 Cl. 6.4.2(2)), tp ≤ 0.36d√(fub/fy) | 12.3 mm | 10 mm | OK

Cross-centres for flexibility (P358) | 90–140 mm | 90 mm | OK

hp ≥ 0.6hb (P358) | 272.0 mm | 290 mm | OK

e1, e2 ≥ 1.2d0 | 26.4 mm | 40 / 30 mm | OK

p1 ≥ 2.2d0, p3 ≥ 2.4d0, p1 ≤ 140 mm | 48.4 / 52.8 mm | 70 / 90 mm | OK

Plate width fits between column root radii | ≤ 246.7 mm | 150 mm | OK

Plate within the beam web depth | bottom of plate 113.4 mm above the soffit | — | OK

Beam-web welds | checked in 2.3 | 6 mm both sides | OK


Table 52


Check | Utilisation | Result

Beam-web welds | 0.571 | OK

Supported beam web, shear | 0.852 | OK

Bolt group (shear and bearing) | 0.498 | OK

End plate shear (gross / net / block) | 0.414 / 0.392 / 0.490 | OK

Column web (bearing / local shear) | 0.235 / 0.327 | OK

Tying (maximum, end plate T-stub) | 0.347 | OK


Table 53


Component | Data

Beam 533 × 210 × 82 UKB, S355 | hb = 528.3, b = 208.8, tw = 9.6, tf = 13.2, r = 12.7 mm; A = 104 cm2; db = 476.5 mm; fy = 355, fu = 470 MPa

Column 356 × 368 × 153 UKC, S355 | bc = 370.5, tw,c = 12.3, tf,c = 20.7, rc = 15.2 mm; flange fy = 345 (16 < t ≤ 40 mm), fu = 470 MPa

End plate, S275 | bp = 250, tp = 12 mm; fy = 275, fu = 410 MPa

Bolts | 12 × M20 8.8: n1 = 6 rows, p1 = 70, p3 = 140, e2 = 55 mm

Welds | s = 8 mm, a = 5.66 mm; weaker part S275 → fu = 410 MPa, βw = 0.85


Table 54


Requirement | Limit | Provided | Result

Ductility of plate, tp ≤ 0.36d√(fub/fy) (Cl. 6.4.2(2)) | 12.3 mm | 12 mm | OK

Cross-centres (P358) | 90–140 mm | 140 mm | OK

e1 (top / bottom), e2 ≥ 1.2d0 | 26.4 mm | 90 / 104.3 / 55 mm | OK

p1 ≥ 2.2d0; p3 ≥ 2.4d0 | 48.4 / 52.8 mm | 70 / 140 mm | OK

End plate width within column flange | ≤ 370.5 mm | 250 mm | OK

Top bolt row clear of beam flange and root | > tf + r = 25.9 mm | 82 mm | OK

Column flange edge distance (370.5 − 140)/2 | ≥ 1.2d0 | 115.3 mm | OK


Table 55


Check | Utilisation | Result

Web welds | 0.624 | OK

Supported beam web, shear | 0.684 | OK

Bolt group (0.8Fv,Rd) | 0.830 | OK

End plate shear (gross / net / block) | 0.459 / 0.400 / 0.520 | OK

Column flange (bearing / local shear) | 0.198 / 0.202 | OK

Tying (maximum, end plate T-stub) | 0.393 | OK


Table 56


Component | Data

Column 305 × 305 × 118 UKC, S355 | h = 314.5, b = 307.4, tw = 12.0, tf = 18.7, r = 15.2 mm; A = 150 cm2; flange fy = 345, fu = 470 MPa (16 < t ≤ 40 mm); web fy = 355 MPa

Flange cover plates, S275 | 630 × 210 × 15 mm; fy = 275, fu = 410 MPa

Web cover plates, S275 | 300 × 170 × 10 mm, one each side of the web

Preloaded bolts | Fp,C = 0.7fubAs = 0.7 × 800 × 245 = 137.2 kN (EC3-1-8 Eq. 3.7)

Slip resistance data | μ = 0.2 (class D, Table 3.7); ks = 1.0 (normal holes, Table 3.6); n = 1 friction interface per bolt (external plates only); γM3,ser = 1.10


Table 57


Requirement | Limit | Provided | Result

Flange plate length = 2(75 + 2 × 90 + 60) | 630 mm | 630 mm | OK

Flange plate width = 150 + 2 × 30 | 210 mm | 210 mm | OK

Flange plate thickness ≥ max(tf/2; 10 mm) (P358 practice) | 10 mm | 15 mm | OK

End/edge distances ≥ 1.2d0 | 26.4 mm | 75 / 60 / 30 mm | OK

p1 ≥ 2.2d0, p1 ≤ min(14t; 200); p2 ≥ 2.4d0 | 48.4–200 / 52.8 mm | 90 / 150 mm | OK

Bolts clear of web root: hole edge 75 − 11 from web centreline | ≥ tw/2 + r = 21.2 mm | 64 mm | OK

Long-joint reduction (Cl. 3.8): Lj = 2 × 90 | ≤ 15d = 300 mm | 180 mm | not needed

Web plates: 2(35 + 75 + 40) × (35 + 100 + 35) | fits within d = 246.7 mm | 300 × 170 mm | OK

Web plate e1, e2 ≥ 1.2d0; p1 ≤ min(14 × 10; 200) | 26.4 / 140 mm | 35, 40, 35 / 75 mm | OK


Table 58


Combination | M/(h − tf) (kN) | N/2 (kN) | FEd (kN) | Net tension?

ULS, permanent compression only (900 kN) | 879.0 | 450.0 | 429.0 | Yes

ULS, total compression (1 500 kN) | 879.0 | 750.0 | 129.0 | Yes

SLS, permanent compression only (700 kN) | 490.2 | 350.0 | 140.2 | Yes

SLS, total compression (1 100 kN) | 490.2 | 550.0 | −59.8 | No


Table 59


Mode | Calculation | Resistance (kN) | Utilisation

Bolt shear | 6 × 106.9 | 641.5 | 0.234

Cover plate, gross section | 210 × 15 × 275 | 866.2 | 0.173

Cover plate, net section | 0.9 × 2 490 × 410/1.10 | 835.3 | 0.180

Cover plate, block tearing (outer) | 410 × 570/1.10 + 275 × 6 000/(√3 × 1.10) | 1 078.5 | 0.139

Bearing per bolt (plate / column flange) | 208.4 × 1.25/1.10; 319.6 × 1.25/1.10 | 236.9 / 363.2 | exceeds Fv,Rd,u


Table 60


Check | Utilisation | Result

Flange plate (gross / net / block) | 0.495 / 0.584 / 0.376 | OK

Flange bolt shear (ULS) | 0.760 | OK

Bearing (plate / column flange) | 0.343 / 0.224 | OK

Slip at SLS | 0.937 | OK

Minimum splice resistance (25 % rule) | 0.332 | OK

Tying (maximum) | 0.234 | OK


Table 61


Problem | Earlier | Now | What changed and why

BM2 | 0.951 | 0.949 | Rounding of intermediate values (Mcr = 520.0 kNm, χLT,mod = 0.584); method unchanged.

BM4 | 0.829 | 0.828 | Rounding (Mcr = 1 256.0 kNm); method unchanged.

BM1, BM5, CO1–CO5 | unchanged | unchanged | Working notes removed and references tidied (BM5 now cites Eq. 6.30, Cl. 6.2.8(5)); typing errors in i02 (CO2) and ΦT (CO3) corrected.

BC1 | 0.821 | 0.817 | χLT had been evaluated as 0.927; for λ̄LT = 0.530 on curve b the correct value is 0.948. MN,z,Rd is now reduced because n > a. Torsional buckling check added.

BC2 | 0.797 | 0.797 | C1 for ψ = −0.5 taken as 2.33 (NCCI SN003) instead of 2.56, giving χLT = 0.998. Torsional buckling check added.

BC3 | 1.004, marginally inadequate | 0.988, adequate | Cmy and CmLT now taken from Annex B, Table B.3 (0.95 and 0.994). The earlier value 0.992 came from the Annex A expression. Torsional buckling check added.

BC4 | 0.677 | 0.677 | Wall classification restated (one 300 mm wall in uniform compression under Mz); LTB exemption shown numerically.

BC5 | 0.708 | 0.708 | C1 = 1.31 (NCCI SN003, as for BC1 and BC2) instead of 1.323; Eq. 6.61 becomes 0.621.

CN1 | 0.875, bolt shear | 0.905, beam-web bearing | Bearing now uses the P358 interaction of vertical and horizontal bearing, in which the 40 mm beam end distance governs. Fin plate gross shear uses the P358 factor 1.27; beam-web shear uses the section shear area; the weld check includes the eccentricity; detailing and tying checks completed.

CN2 | 0.779, bolt shear | 0.888, beam-web bearing | As for CN1. In addition, the notch moment is taken from the face of the support, VEd(gh + ln), and notch block tearing, local notch stability and supporting-web checks (local shear, punching) are added.

CN3 | 0.784, plate net shear | 0.852, beam-web shear | End-plate shear now on two shear planes (P358); beam-web shear area 0.9hp tw; k1 for the edge bolts corrected to 2.118; bolt shear reduced to 0.8Fv,Rd; tying checks of the T-stub and the column web (yield line) added.

CN4 | 0.833, plate net shear | 0.830, bolt group | Plate depth 544.3 mm (8 mm projections, as shown on the drawing) instead of 528.3 mm; beam shear uses the section shear area; bolt shear 0.8Fv,Rd; column-flange and tying checks added.

CN5 | 0.531, bolt shear | 0.937, slip at SLS | One friction interface per bolt (external cover plates only) instead of two. Net tension now found with the P358 approach using only the permanent compression (ULS 429.0 kN, SLS 140.2 kN). Minimum splice resistance (25 % rule), tying and the web-connection exemption added.