[p1] Eurocode design-check answers — Batch 2 (C019–C030)

[p2] Batch 2 of 5 — cases C019, C020, C022, C024, C025, C026, C027, C028, C029, C030. These are mainly simple joints, column splices, tubular end-plate splices and a column base. Cases are in case-number order, and each heading names its source file (ACC_24 or ACC_26).

[p3] Common basis (unless a case states otherwise):

[p4] Codes: BS EN 1993-1-8 (joints) and BS EN 1993-1-1 with UK National Annexes; BS EN 1992-1-1 for concrete bearing; BS EN 1991-1-7 for structural integrity.

[p5] Design procedures: SCI P358 (simple joints, splices, bases), as required by the prompts.

[p6] Partial factors (UK NA): γM0 = 1.0, γM2 = 1.25 (bolts, welds, bearing), γM2 = 1.1 (net-section fracture of plates/members), γMu = 1.1 (tying, on fu).

[p7] Bolts: M20/M24 grade 8.8, fub = 800 N/mm². The shear plane is taken through the threads (αv = 0.6).

[p8] Where a P358 yellow-page table is referred to, the printed figure is not reproduced, because it can only be read from the publication. Instead, the same resistance is evaluated from the P358 component checks, and the table’s scope is stated.

[p9] ✓ means satisfied; × means not satisfied.

[p11] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)

[p12] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.

[p13] Data:

[p14] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.

[p15] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.

[p16] End plate: 150 × 10 mm S275, full depth (hp = beam depth = 412.8 mm assumed).

[p17] Bolts: 8 × M20 8.8 (4 rows × 2), p3 = 90 mm, p1 = 70 mm, top row 90 mm below the beam top.

[p18] Welds: 6 mm web fillets; 6 mm flange fillets (assumed).

[p19] 2.1 Resistance table and minimum supporting web thickness

[p20] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:

[p21] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and

[p22] the minimum thickness of the supporting web for which that resistance can be used.

[p23] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:

[p24] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);

[p25] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).

[p26] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.

[p27] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)

[p28] 2.3 Web welds – full-strength criterion

[p29] Two quantities matter: the fillet-weld throat (a = 6/√2 = 4.24 mm) and the weld design strength (S275, βw = 0.85, γM2 = 1.25). The comparison is per unit length of web.

[p30] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.

[p31] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.

[p32] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).

[p33] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.

[p34] 2.4 Supported beam web in shear

[p35] P358 shear area over the end-plate depth:

[p38] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).

[p39] 2.5 Bolt shear, bearing and bolt-group resistance

[p40] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):

[p42] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.

[p43] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.

[p44] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.

[p45] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.

[p46] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):

[p47] αb = 0.811, giving Fb,Rd = 183.5 kN.

[p48] Lowest row: αb = 1.0, giving 226.3 kN.

[p49] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.

[p50] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:

[p52] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.

[p53] 2.6 Supporting column web – local shear (gross and net)

[p54] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.

[p58] Conclusions

[p59] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.

[p60] Detailing complies.

[p61] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

[p63] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)

[p64] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:

[p65] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.

[p66] Beam web in tension.

[p67] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).

[p68] Column web by the P358 yield-line expression.

[p69] The beam-web weld check belongs to another example and is not repeated, as instructed.

[p70] Data:

[p71] Beam: 406 × 178 × 74 UKB S275 (tw = 9.5, tf = 16.0, b = 179.5, r = 10.2 mm; A = 94.5 cm²; fu = 410 N/mm²).

[p72] Column: 305 × 305 × 137 UKC S275 (tw = 13.8, d = 246.7 mm).

[p73] End plate: 150 × 10 mm S275, full depth.

[p74] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).

[p75] Welds: 6 mm fillets on the web and on both sides of each flange.

[p76] No washers (conservative).

[p77] 2.1 Resistance table and its scope

[p78] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:

[p79] end-plate bending with bolt tension (T-stub Modes 1–3), and

[p80] the beam web in tension.

[p81] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.

[p82] 2.2 Plate and bolts – T-stub modes

[p87] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.

[p88] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.

[p89] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.

[p90] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.

[p91] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.

[p92] This gives Σleff,1 = 389.3 mm and Σleff,2 = 389.3 mm.

[p99] 2.3 Supported beam web in tension

[p100] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:

[p102] 2.4 Flange welds for the tying force

[p103] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.

[p104] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):

[p106] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.

[p107] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.

[p108] 2.5 Supporting column web

[p109] The P358 yield-line resistance of the column web loaded through the bolt group is

[p111] where

[p117] Conclusions

[p118] The full-depth end-plate connection resists the 350 kN tying force.

[p119] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.

[p120] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

[p122] C022 — Fin plate (beam to column web): tying resistance, FEd = 175 kN (ACC_24)

[p123] Adopted route. SCI P358 structural-integrity (tying) checks for fin plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8), with yield-based terms on γM0 = 1.0. Component resistances:

[p124] Bolts and bearing: BS EN 1993-1-8 Table 3.4 (bearing horizontal, in the tying direction).

[p125] Net section: BS EN 1993-1-1 6.2.3.

[p126] Block tearing: BS EN 1993-1-8 3.10.2, with γMu in place of γM2.

[p127] Column web: the P358 yield-line expression.

[p128] 2.1 Connection details

[p129] Members: supported beam 406 × 178 × 74 UKB S275 (tw = 9.5 mm, h = 412.8 mm, fy = 275, fu = 410 N/mm²); supporting column 305 × 305 × 137 UKC S275 (tw = 13.8 mm, d = 246.7 mm, fu = 410 N/mm²).

[p130] Fin plate: 100 × 10 mm S275 (fy = 275, fu = 410 N/mm²), depth hp = 40 + 3 × 70 + 40 = 290 mm, top 50 mm below the top of the beam. It is welded to the column web with 8 mm fillets on both sides.

[p131] Bolts: 4 × M20 8.8 (d0 = 22 mm, As = 245 mm²) in a single vertical line. p1 = 70 mm; e1 = 40 mm (vertical, plate); e2,p = 50 mm (bolt line to the free edge of the plate); e2,b = 40 mm (bolt line to the beam end). The bolt line is 50 mm from the column face, which leaves a 10 mm gap.

[p132] Detailing (P358 recommendations / BS EN 1993-1-8 Table 3.3):

[p133] hp = 290 mm ≥ 0.6hb = 248 mm (nominal torsional restraint) ✓

[p134] tp = 10 mm ≤ 0.5d = 10 mm (ductility) ✓

[p135] e2,p = 50 mm and e2,b = 40 mm, both ≥ 2d = 40 mm (P358 horizontal end distances for tying ductility) ✓

[p136] e1 = 40 mm ≥ 1.2d0 = 26.4 mm ✓

[p137] p1 = 70 mm ≥ 2.2d0 = 48.4 mm ✓

[p138] fin-plate welds: leg 8 mm ≥ 0.8tp = 8 mm (full-strength weld for S275) ✓

[p139] 2.2 Fin plate and bolt group – tying resistance

[p140] Bolt shear (tying):

[p142] Bearing on the fin plate (horizontal). All bolts are end bolts in the load direction, at e2,p = 50 mm from the free edge, so αb = min(50/66; 800/410; 1.0) = 0.758. Perpendicular to the load: k1 = min(2.8e1/d0 − 1.7; 1.4p1/d0 − 1.7; 2.5) = min(3.39; 2.75; 2.5) = 2.50.

[p145] Net section of the plate:

[p148] Block tearing. The block lies between the bolt line and the free edge. The tension plane runs along the bolt line and the two shear planes run to the free edge.

[p152] 2.3 Supported beam web – tying

[p153] Bearing (horizontal). Here e2,b = 40 mm to the beam end, so αb = min(40/66; 800/410; 1.0) = 0.606. The web is continuous vertically, so k1 = min(1.4p1/d0 − 1.7; 2.5) = 2.50.

[p155] Net section of the web over the fin-plate depth:

[p157] Block tearing:

[p160] 2.4 Supporting column web and conclusion

[p161] The welded fin plate applies a line load to the column web. P358 yield-line resistance (no holes, so γ1 = 0):

[p164] Take β1 = tp/d = 10/246.7 = 0.041. This conservatively ignores the weld legs; using tp + 2s would give 412 kN. With η1 = hp/d = 290/246.7 = 1.176:

[p166] Conclusion. The tying resistances are:

[p167] fin plate and bolts: 428 kN (bolt shear governs);

[p168] beam web: 429 kN (bearing governs);

[p169] column web: 391 kN.

[p170] All exceed FEd = 175 kN, so the fin-plate connection is adequate for tying. The column web governs, at a utilisation of 0.45.

[p172] C024 — Fin plates to a CHS column: shear and tying (structural integrity), two beams (ACC_24)

[p173] Adopted route.

[p174] Fin-plate design procedure of SCI P358, checked separately for shear and for tying (tying force = end reaction, as stated).

[p175] Shear checks: bolt group under the eccentricity z (P358 group formulae, which follow BS EN 1993-1-8 Table 3.4 for bolts in shear and bearing), plus fin-plate shear. γM2 = 1.25 for bolts/bearing; γM2 = 1.1 for net plate shear (BS EN 1993-1-1 UK NA).

[p176] Tying checks: γMu = 1.1 with fu (UK NA to BS EN 1993-1-8).

[p177] CHS wall in shear: punching-shear (local shear) criterion.

[p178] CHS wall in tying: BS EN 1993-1-8 Table 7.2 resistance of a CHS to a longitudinal plate in tension (γM5 = 1.0, UK NA).

[p179] Data. Bolts M20 8.8 (d0 = 22 mm). Fin plates 10 mm S275 (fy = 275, fu = 410 N/mm²) with 8 mm fillet welds. Beams S275. CHS 244.5 × 12.5 in S355 (fy0 = 355, fu0 = 470 N/mm², BS EN 10210-1).

[p180] 2.1 Shear and bearing resistance of each supported-beam connection

[p181] Fv,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN per bolt. The P358 group formulae (eccentric shear) are:

[p184] Left connection (single line: α = 0, β = 6z/[n(n + 1)p1] = 6 × 50/(4 × 5 × 70) = 0.2143, βn = 0.857):

[p185] Bolt shear: VRd = 4 × 94.08/√(1 + 0.857²) = 286 kN.

[p186] Fin-plate bearing:

[p187] Vertical: αb = min(40/66; 70/66 − 0.25; …) = 0.606, k1 = 2.50, so Fb,ver = 99.4 kN.

[p188] Horizontal: αb = 50/66 = 0.758, k1 = 2.50, so Fb,hor = 124.2 kN.

[p189] Group: VRd,b = 328 kN.

[p190] Beam-web bearing:

[p191] Vertical: the web is continuous, αb = 0.811, k1 = 2.50, so Fb,ver = 126.3 kN.

[p192] Horizontal: αb = 40/66 = 0.606, so Fb,hor = 94.4 kN.

[p193] Group: VRd,b = 332 kN.

[p194] Fin-plate shear: gross hp tp fy/(1.27√3) = 363 kN; net = 435 kN.

[p195] Result: min = 286 kN (bolt shear under eccentricity governs) ≥ 200 kN (0.70) ✓.

[p196] Right connection (n = 10, I = n1p2²/2 + n1(n1² − 1)p1²/6 = 107000 mm²):

[p197] α = zp2/(2I) = 0.0224 and β = zp1(n1 − 1)/(2I) = 0.1047, so 1 + αn = 1.224 and βn = 1.047.

[p198] Bolt shear: VRd = 10 × 94.08/√(1.224² + 1.047²) = 584 kN.

[p199] Fin-plate bearing:

[p200] Vertical: k1 = min(2.8 × 50/22 − 1.7; 1.4 × 60/22 − 1.7; 2.5) = 2.118, so Fb,ver = 84.2 kN.

[p201] Horizontal: αb = min(50/66; 60/66 − 0.25) = 0.659, so Fb,hor = 108.1 kN.

[p202] Group: VRd,b = 572 kN.

[p203] Beam-web bearing: Fb,ver = 113.8 kN (k1 = 2.118); Fb,hor = 100.4 kN (αb = 0.606). Group: VRd,b = 667 kN.

[p204] Fin-plate shear: gross 450 kN; net 538 kN.

[p205] Result: min = 450 kN (fin-plate gross shear governs) ≥ 300 kN (0.67) ✓.

[p206] Note: z = 80 mm > tp/0.15 = 67 mm, so the right-hand plate is a long fin plate in P358 terms. Its lateral–torsional buckling check should also be made; that check is outside the shear/bearing scope listed here.

[p207] 2.2 Fin plates and bolt groups – structural integrity (tying)

[p208] Fv,Rd,u = 0.6 × 800 × 245/1.1 = 106.9 kN. For horizontal bearing, k1 = 2.5. The outer line has αb = e2/(3d0); the inner line has αb = p2/(3d0) − 0.25. Net section: 0.9Anet fu/γMu. Block: fu Ant/γMu + fy Anv/(√3γM0).

[p209] The left connection is governed by bolt shear and the right by the net section of the fin plate.

[p210] 2.3 Supported beam webs – structural integrity

[p211] 2.4 Supporting CHS wall

[p212] Shear (local/punching shear of the wall). The fin plate must not be able to tear the CHS wall out in shear before the plate yields:

[p214] The wall shear capacity along the two weld lines is 2hp t0 fy0/√3 = 1486 kN (left) and 1845 kN (right), far above 200 and 300 kN ✓.

[p215] Tying (radial pull of the longitudinal plate on the CHS wall) – BS EN 1993-1-8 Table 7.2:

[p217] Validity: d0/t0 = 19.6 ≤ 50 and η ≤ 4.

[p218] Here 5fy0t0² = 277.3 kN, and kp = 1 − 0.3np(1 + np) ≤ 1 for a compressed chord (np = σ0,Ed/fy0).

[p219] Interpretation. The column axial stress in the accidental (tying) situation is not given. The tying checks of the CHS wall are satisfied provided np ≤ 0.47 (governed by the right connection). This should be confirmed with the column force; with kp = 1 the utilisations are 0.56 (left) and 0.79 (right).

[p220] Conclusions

[p221] Shear: both connections are adequate. Left: 286 kN against 200 kN, governed by the bolt group under eccentricity. Right: 450 kN against 300 kN, governed by fin-plate gross shear.

[p222] Tying: the fin plates and bolts (left 428 kN, right 839 kN) and the beam webs (left 429 kN, right 847 kN) exceed the tying forces of 200 and 300 kN.

[p223] CHS wall: adequate in local shear (tp = 10 ≤ 19.7 mm). For tying, the CHS wall gives 360 / 379 kN (kp = 1). This is adequate provided the column compressive stress ratio in the accidental combination does not exceed about 0.47.

[p224] The connections are acceptable on that basis. The CHS-wall tying check is the most sensitive item.

[p226] C025 — Bearing-type column splice, 254 UKC 73 on 305 UKC 118 (S355), with division plate (ACC_24)

[p227] Adopted route.

[p228] SCI P358 procedure for bearing column splices: recommended detailing, then flange cover plates for any net tension, then minimum (robustness) requirements.

[p229] Resistances per BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture).

[p230] Minimum requirement for a bearing splice: BS EN 1993-1-8 6.2.7.1(14) — splice material must transmit 25 % of the maximum compressive force.

[p231] The horizontal shear (8 kN) is resisted by friction across the bearing surfaces, as stated; no shear check is made.

[p232] 2.1 Recommended detailing

[p233] Members. Upper column 254 × 254 × 73 UKC S355 (h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm; fy = 355, fu = 470 N/mm²). Lower column 305 × 305 × 118 UKC S355 (h = 314.5, b = 307.4, tw = 12.0, tf = 18.7 mm). Fittings S275 (12 mm: fy = 275; 25–30 mm: fy = 265; fu = 410 N/mm²). Bolts M20 8.8 (d0 = 22 mm).

[p234] The detailing is satisfactory.

[p235] 2.2 Flange cover plates – demand and resistance

[p236] Net tension in a flange. Only the favourable permanent compression NEd,G = 825 kN is used to offset the moment.

[p237] Lever arm between flange centroids of the upper column: z = h − tf = 239.9 mm.

[p239] The P358 form M/h − NEd,G/2 gives -353.5 kN.

[p240] No net tension develops. The cover plates carry no calculated tension and are designed for the minimum requirement in 2.3.

[p241] Relevant resistances (needed for 2.3):

[p242] Flange cover plate (250 × 12, S275) in tension:

[p245] Block tearing (BS EN 1993-1-8 3.10.2, two outer blocks): Ant = 936 mm², Anv = 4008 mm², giving fu Ant/γM2 + fy Anv/(√3γM0) = 943 kN. The central block gives 1140 kN.

[p246] Nt,Rd = min = 825 kN.

[p247] Flange bolt group (per flange, each side). Fv,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN.

[p248] Upper side, through the 30 mm pack: Fv,Rd,red = βp Fv,Rd = 0.720 × 94.08 = 67.7 kN.

[p249] Bearing on the cover plate: k1 = 2.50. End bolt: αb = 40/66 = 0.606, Fb = 119.3 kN. Inner bolt: αb = 1.00, Fb = 196.8 kN.

[p250] Bearing on the upper column flange (14.2 mm, fu = 470): end distance to the column end 50 mm, αb = 0.758, Fb = 202.2 kN.

[p251] Shear governs every bolt, so (BS EN 1993-1-8 3.7) the group resistance is:

[p252] upper side: 4 × 67.7 = 271.0 kN (governs);

[p253] lower side, no packs: 4 × 94.08 = 376.3 kN.

[p254] The joint is short (Lj = 160 mm < 15d), so βLf = 1.0.

[p255] 2.3 Minimum resistance and conclusion

[p256] BS EN 1993-1-8 6.2.7.1(14): the splice material must transmit at least 25 % of the maximum compressive force:

[p258] Conservatively, this force is carried by the two flange cover plates alone, ignoring the web cleats; on an area basis the flanges would carry 78%. That gives 220.9 kN per flange.

[p259] Bolts, upper side (governing): 220.9 ≤ 271.0 kN (0.82) ✓.

[p260] Cover plate in tension: 220.9 ≤ 825 kN (0.27) ✓.

[p261] Cover plate in compression across the splice: the free length between the bolt rows either side is 50 + 25 + 50 = 125 mm, with p/t = 10.4 > 9ε = 8.32, so a check is needed. With Lcr = 0.6 × 125 = 75 mm (BS EN 1993-1-8 Table 3.3 note), λ̄ = 0.249, curve c, χ = 0.975, so Nb,Rd = 804 kN ≥ 220.9 kN (0.27) ✓.

[p262] Conclusion.

[p263] The splice is a bearing splice with no net tension (FEd ≤ 0), so the axial load is carried by direct bearing through the division plate.

[p264] The flange cover plates and bolts satisfy the 25 % minimum-force requirement. The bolt group on the packed upper side governs, at a utilisation of 0.82.

[p265] The detailing complies, including the packs, the division plate and the web cleats. The splice is adequate.

[p267] C026 — Bearing-type column splice with net tension in the flange cover plates (ACC_24)

[p268] Adopted route.

[p269] SCI P358 procedure for bearing splices; splice details as in C025 (Example 1).

[p270] Net tension per flange from the moment, offset by the favourable permanent axial force only.

[p271] Cover-plate resistance per BS EN 1993-1-1 6.2.3 (γM0 = 1.0, γM2 = 1.1) and BS EN 1993-1-8 3.10.2. Bolt group per BS EN 1993-1-8 Table 3.4 and 3.6.1(12) packing (γM2 = 1.25).

[p272] 25 % minimum force per BS EN 1993-1-8 6.2.7.1(14).

[p273] Structural-integrity tying per BS EN 1991-1-7 Annex A (A.6, vertical ties; UK NA), with resistances on fu/γMu (γMu = 1.1).

[p274] Shear (60 kN) is resisted by friction across the bearing surfaces, as stated.

[p275] 2.1 Recommended detailing

[p276] The geometry, fittings and bolting are the same as in C025:

[p277] Members. Upper column 254 × 254 × 73 UKC S355 (h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm; fy = 355, fu = 470 N/mm²). Lower column 305 × 305 × 118 UKC S355 (h = 314.5, b = 307.4, tw = 12.0, tf = 18.7 mm). Fittings S275 (12 mm: fy = 275; 25–30 mm: fy = 265; fu = 410 N/mm²). Bolts M20 8.8 (d0 = 22 mm).

[p278] The detailing is satisfactory.

[p279] 2.2 Flange cover plates – tensile demand

[p281] Here z = h − tf = 239.9 mm is the lever arm between flange centroids. The P358 simplified form M/h − NEd,G/2 gives 52.9 kN. The larger value, 78.5 kN, is used. Net tension does develop, as the problem states.

[p282] 2.3 Flange cover-plate resistance

[p283] Flange cover plate (250 × 12, S275) in tension:

[p286] Block tearing (BS EN 1993-1-8 3.10.2, two outer blocks): Ant = 936 mm², Anv = 4008 mm², giving fu Ant/γM2 + fy Anv/(√3γM0) = 943 kN. The central block gives 1140 kN.

[p287] Nt,Rd = min = 825 kN.

[p289] 2.4 Bolt group (flange cover plates)

[p290] Flange bolt group (per flange, each side). Fv,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN.

[p291] Upper side, through the 30 mm pack: Fv,Rd,red = βp Fv,Rd = 0.720 × 94.08 = 67.7 kN.

[p292] Bearing on the cover plate: k1 = 2.50. End bolt: αb = 40/66 = 0.606, Fb = 119.3 kN. Inner bolt: αb = 1.00, Fb = 196.8 kN.

[p293] Bearing on the upper column flange (14.2 mm, fu = 470): end distance to the column end 50 mm, αb = 0.758, Fb = 202.2 kN.

[p294] Shear governs every bolt, so (BS EN 1993-1-8 3.7) the group resistance is:

[p295] upper side: 4 × 67.7 = 271.0 kN (governs);

[p296] lower side, no packs: 4 × 94.08 = 376.3 kN.

[p297] The joint is short (Lj = 160 mm < 15d), so βLf = 1.0.

[p298] In tension the end distances act in the direction of load, which is why the 40 mm plate end and the 50 mm column-end distances were used above.

[p300] 2.5 Minimum resistance

[p301] 25 % of the maximum compression: 0.25 × 1630 = 407.5 kN, taken by the two flange cover plates (conservative), i.e. 203.8 kN per flange.

[p302] Bolt group: 203.8 ≤ 271.0 kN (0.75) ✓.

[p303] Cover plate in compression across the splice (Lcr = 0.6 × 125 mm, χ = 0.975): Nb,Rd = 804 kN (0.25) ✓.

[p304] Cover plate in tension: 825 kN ✓.

[p305] 2.6 Tying resistance (structural integrity)

[p306] For a building in Consequence Class 2b (BS EN 1991-1-7 Annex A, A.6, with the UK NA and Building Regulations guidance), each column splice must resist an accidental tensile force. That force equals the largest design vertical (permanent + variable) reaction applied to the column at any one floor level between this splice and the next splice down. It is not combined with the other actions.

[p307] Splice tying resistance (fu basis, γMu = 1.1; flange cover plates only, web cleats ignored):

[p308] Bolts per flange, upper (packed) side: 4 × βp × 0.6 × 800 × 245/1.1 = 4 × 0.720 × 106.9 = 308 kN.

[p309] This is less than the cover-plate resistance (825 kN).

[p310] The splice tying resistance is therefore ≈ 2 × 308 = 616 kN.

[p311] Additional information needed to complete the check:

[p312] The consequence class of the building, i.e. whether vertical tying is required.

[p313] The largest design vertical reaction (permanent + variable, accidental-design combination) applied to this column at a single floor level below the splice and above the next splice.

[p314] The tying requirement is satisfied if that reaction does not exceed about 616 kN.

[p315] Conclusions

[p316] Net flange tension FEd = 78.5 kN (conservative lever arm).

[p317] Cover plate resistance 825 kN (0.10).

[p318] Bolt group on the packed upper side 271.0 kN (0.29).

[p319] 25 % minimum-force requirement: satisfied (0.75).

[p320] The bearing splice is adequate for the stated forces.

[p321] Vertical tying can be confirmed once the storey reaction is known: the splice provides ≈ 616 kN.

[p323] C027 — Non-bearing column splice with flange and web cover plates, M24 bolts (ACC_26)

[p324] Adopted route. SCI P358 procedure for non-bearing column splices. Every force passes through the splice material across the 10 mm gap.

[p325] Axial force is shared between flanges and web in proportion to their areas in the upper (smaller) column.

[p326] The moment is carried by the flange cover plates.

[p327] Shear is carried by the web cover plates.

[p328] Resistances per BS EN 1993-1-8 + UK NA: Table 3.4 bolts (γM2 = 1.25), 3.6.1(12) packing, 3.8 long joints, and Table 3.3 note on plate buckling between fasteners. Plates per BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1).

[p329] Minimum design forces per BS EN 1993-1-8 6.2.7.1(13) (members not prepared for bearing):

[p330] a moment equal to 25 % of the moment capacity of the weaker section about both axes;

[p331] a shear equal to 2.5 % of its normal-force capacity, in both directions.

[p332] Tying uses fu with γMu = 1.1. Ordinary bolts in Category A (slip acceptable), as stated.

[p333] Data.

[p334] Weaker (upper) column: 254 × 254 × 73 UKC S355 (h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm, A = 93.1 cm², Wpl,y = 992 cm³, Wpl,z = 465 cm³, fy = 355, fu = 470 N/mm²).

[p335] Fittings S275 (fy = 275, fu = 410 N/mm²).

[p336] Bolts M24 8.8 (d0 = 26 mm, As = 353 mm²).

[p337] Design actions: NEd,G = 825 kN, NEd = 942 kN, My,Ed = 15 kNm, VEd = 8 kN; floor load below the splice NEd,u = 400 kN.

[p338] 2.1 Detailing – bolt diameter relative to packing

[p339] The flange packs on the upper column are 30 mm thick, with one 30 mm pack in each flange grip. BS EN 1993-1-8 3.6.1(12) requires a shear-resistance reduction when the packing exceeds d/3 = 8.0 mm:

[p341] The 30 mm packs exceed d/3 for M24 bolts, so the reduced bolt shear resistance applies on the upper-column side. The larger M24 bolt diameter limits this penalty (for M20 it would be 0.72). The 2 mm web packs are below d/3, so the web bolts are unaffected.

[p342] Spacings comply with BS EN 1993-1-8 Table 3.3:

[p343] Flanges: e1 = 50, p1 = 80, e2 = 50, p2 = 150 mm.

[p344] Webs: e1 = 40 mm, p1 = 80 mm, e2 = 35 mm, p2 = 80 mm.

[p345] Limits: ≥ 1.2d0 = 31.2 mm, ≥ 2.2d0 = 57.2 mm and ≥ 2.4d0 = 62.4 mm (all met).

[p346] 2.2 Flange cover plates and bolts

[p347] Force per flange. Af = 254.6 × 14.2 = 3615 mm², so Af/A = 0.3883. The lever arm is z = h − tf = 239.9 mm.

[p349] Net force sign. With the permanent load only: 320.4 − 62.5 = 257.8 kN > 0. Both flanges remain in compression; there is no net tension.

[p350] Cover plate (250 × 12) in compression. Nc,Rd = 250 × 12 × 275 = 825 kN. The free length across the gap between the nearest bolt rows is 50 + 10 + 50 = 110 mm, and p/t = 9.17 > 9ε = 8.32. Local buckling must therefore be checked, with Lcr = 0.6 × 110 = 66 mm (Table 3.3 note):

[p354] Flange bolts (single shear):

[p355] Shear: Fv,Rd = 0.6 × 800 × 353/1.25 = 135.6 kN. On the packed upper side, βpFv,Rd = 103.8 kN.

[p356] Long joint: Lj = 3 × 80 = 240 mm < 15d = 360 mm, so βLf = 1.0.

[p357] Bearing on the cover plate (k1 = 2.50): Fb = 183.2 kN (inner, αb = 0.776); 151.4 kN at a 50 mm end (αb = 0.641).

[p358] Bearing on the 14.2 mm flange: Fb = 248.5 kN (inner) and 205.4 kN (50 mm end).

[p359] Shear governs, so the group resistances are:

[p360] upper side: 8 × 103.8 = 831 kN ≥ 428.3 kN (0.52) ✓;

[p361] lower side: 8 × 135.6 = 1084 kN.

[p362] 2.3 Web cover plates and double-shear web bolts

[p363] Web force: Fw,Ed = NEd(A − 2Af)/A = 942 × 0.2233 = 210.4 kN (compression), plus VEd = 8 kN.

[p364] Web cover plates (2 × 150 × 8): Nc,Rd = 660 kN. Buckling across the 110 mm gap (Lcr = 66 mm): λ̄ = 0.329, χ = 0.934, so Nb,Rd = 617 kN ≥ 210.4 kN (0.34) ✓.

[p365] Web bolts (4 per column, double shear): Fv,Rd = 2 × 135.6 = 271.1 kN per bolt.

[p366] Bearing on the upper column web (8.6 mm, fu = 470, k1 = 2.50): 150.5 kN (inner); 124.4 kN (50 mm end).

[p367] Bearing on the two cover plates (16 mm, k1 = 2.07): 202.2 / 133.7 kN.

[p368] Bearing governs. Group (sum of the governing bolt resistances, BS EN 1993-1-8 3.7) = 550 kN, against the resultant √(210.4² + 8²) = 210.5 kN (0.38) ✓.

[p369] 2.4 Major-axis minimum resistances (BS EN 1993-1-8 6.2.7.1(13))

[p370] Weaker section (S355, fy = 355 N/mm²):

[p371] Mc,y,Rd = 992 × 355 = 352.2 kNm, so the minimum moment is 25 % = 88.0 kNm.

[p372] Npl,Rd = 93.1 × 35.5 = 3305 kN, so the minimum shear is 2.5 % = 82.6 kN.

[p373] Bending (flange cover plates and bolts). The design moment is My = max(15; 88.0) = 88.0 kNm, giving 367.0 kN per flange.

[p374] Compression flange: 365.8 + 367.0 = 732.8 kN.

[p375] Cover plate: ≤ Nb,Rd = 817 kN (0.90) ✓.

[p376] Bolts: ≤ 831 kN (0.88) ✓.

[p377] Tension flange (with the permanent load only): 367.0 − 320.4 = 46.6 kN.

[p378] Cover-plate tension resistance = min(Npl = 825; 0.9Anet fu/γM2 = 797) = 797 kN ✓.

[p379] Bolts: in tension the 50 mm ends give Fb = 151.4 kN > βpFv, so the group stays at 831 kN ✓.

[p380] Shear 82.6 kN (in the web plane).

[p381] Web cover plates: 2 × 8 × 150 × 275/√3 = 381 kN (0.22) ✓.

[p382] Web bolts: the shear acts at the gap, 90 mm from the centroid of the bolt group, so M = 7.44 kNm with Σr² = 12800 mm². The corner bolt then carries:

[p383] vertical: 210.4/4 + 32.9·cos45° = 75.8 kN;

[p384] horizontal: 82.6/4 + 32.9·sin45° = 43.9 kN;

[p385] resultant 87.6 kN ≤ min Fb = 124.4 kN (0.70) ✓.

[p386] 2.5 Minor-axis minimum resistances

[p387] Minimum moment: 25 % × Mc,z,Rd = 0.25 × 465 × 355/10³ = 41.3 kNm. Minimum shear: 82.6 kN, perpendicular to the web.

[p388] Bending. Each flange cover plate carries Mz/2 = 20.63 kNm in its own plane, together with its axial force 428.3 kN.

[p389] Plate (Class 1 in in-plane bending, rectangular plastic interaction): Mpl = 12 × 250²/4 × 275 = 51.6 kNm; n = 0.519; MN = Mpl(1 − n²) = 37.7 kNm ≥ 20.63 kNm (0.55) ✓.

[p390] Bolt group (8 bolts per side, Σr² = 45000 + 64000 = 109000 mm²): the corner bolt carries 53.5 (axial) + 14.2 kN vertical and 22.7 kN horizontal, a resultant of 71.4 kN ≤ βpFv,Rd = 103.8 kN (0.69) ✓.

[p391] Shear 82.6 kN, shared by the two flange cover plates (41.3 kN each).

[p392] Plate shear: 476 kN (0.09) ✓.

[p393] Bolts, including the eccentricity of 170 mm (M = 7.02 kNm) and the axial share: resultant 59.8 kN ≤ 103.8 kN (0.58) ✓.

[p394] 2.6 Tying

[p395] The tying force is taken as the floor load below the splice, NEd,u = 400 kN (structural-integrity, accidental combination). It is resisted by the flange cover plates in tension.

[p396] Bolts per flange (packed side, γMu = 1.1): 8 × βp × 0.6 × 800 × 353/1.1 = 8 × 0.766 × 154.0 = 944 kN.

[p397] Cover plate: min(Npl; 0.9Anet fu/γMu) = 797 kN.

[p398] Per flange the resistance is 797 kN, so the two flanges give 1594 kN ≥ 400 kN (0.25) ✓.

[p399] Conclusions

[p400] With βp = 0.766, the M24 bolts are adequate despite the 30 mm packs.

[p401] Flange cover plates and bolts: utilisation 0.52 under the design forces (no net tension).

[p402] Web cover plates and bolts: utilisation 0.38.

[p403] Minimum resistances (6.2.7.1(13)) are satisfied about both axes. The governing case is the major-axis minimum moment, with the compression cover plate at 0.90 and the bolts at 0.88.

[p404] Tying resistance is 1594 kN against 400 kN.

[p405] The non-bearing splice is adequate.

[p407] C028 — Bolted end-plate splice of 200 × 100 × 8 RHS members in tension, NEd = 800 kN (ACC_24)

[p408] Adopted route. BS EN 1993-1-8 + UK NA.

[p409] Each pair of bolt lines along a long face of the RHS acts on an equivalent T-stub flange (the end plate), with the RHS wall as the T-stub web: 6.2.4, Table 6.2 Modes 1–3, effective lengths from Table 6.6 patterns.

[p410] Bolts: Table 3.4 (tension and punching; γM2 = 1.25).

[p411] Welds: directional method 4.5.3.2.

[p412] Detailing: Table 3.3.

[p413] The two end plates are identical and back to back, so the resistance of one plate with its bolts governs. γM0 = 1.0.

[p414] Data.

[p415] RHS 200 × 100 × 8 hot-finished S355: A = 44.8 cm², fy = 355 N/mm².

[p416] End plates 280 × 310 × 25 mm S275: t = 25 mm, so fy = 265 N/mm², fu = 410 N/mm².

[p417] Bolts 6 × M24 8.8 (d0 = 26 mm, As = 353 mm²), in two lines of three, one line outside each 200 mm face of the RHS.

[p418] Geometry: e1 = 55 mm (RHS face to bolt line), e2 = 50 mm (bolt line to plate edge), e3 = 50 mm (row to top/bottom edge), p = 90 mm.

[p419] Welds: 12 mm fillet all round.

[p420] 2.1 Recommended detailing

[p421] 2.2 Applicable end-plate failure modes

[p422] T-stub geometry, with the weld leg s = 12 mm:

[p424] Effective length per T-stub (3 rows; end rows at e3 = 50 mm from the free edges):

[p425] Group, non-circular: 2 × min(2m + 0.625e + 0.5p; e3 + 0.5p) + p = 2 × min(167.1; 95) + 90 = 280 mm.

[p426] Group, circular: 2 × min(πm + p; 2e3 + p) + 2p = 2 × min(232.6; 190) + 180 = 560 mm.

[p427] Rows acting individually: 588 mm, which is larger.

[p428] So Σleff,1 = 280 mm and Σleff,2 = 280 mm (both equal the plate height).

[p429] Prying.

[p430] Lb = grip 50 mm + 2 washers 8 mm + (head 15 + nut 21.5)/2 = 76 mm.

[p431] Lb* = 8.8m³As nb/(Σleff,1 tp³) = 199 mm.

[p432] Lb ≤ Lb*, so prying forces develop. All three T-stub modes apply:

[p433] Mode 1: complete yielding of the plate.

[p434] Mode 2: bolt failure with plate yielding.

[p435] Mode 3: bolt failure.

[p436] Mode 1 is evaluated by Method 1 (ew = 0), which is conservative.

[p437] 2.3 Plate and bolt resistance (per T-stub, i.e. per RHS face)

[p440] Punching: Bp,Rd = 0.6π dm tp fu/γM2 = 0.6π × 37.8 × 25 × 410/1.25 = 584 kN > Ft,Rd, so bolt tension governs.

[p445] 2.4 Bolt group

[p446] Without prying, the six bolts give ΣFt,Rd = 6 × 203.3 = 1220 kN, against 800 kN (0.66). The average bolt force is 133.3 kN.

[p447] Including prying (T-stub Mode 2), the bolt group plus end plate resistance is 1126 kN ≥ 800 kN ✓. Each bolt therefore carries its share of the prying-amplified force within Ft,Rd.

[p448] 2.5 Welds and conclusion

[p449] The 12 mm fillet weld runs around the RHS. Corner radius ro = 1.5t = 12 mm, so the weld length is 2(200 + 100) − 8ro + 2πro = 579 mm. The throat is a = 12/√2 = 8.49 mm. The load is transverse to the weld; using the directional method with the S275 properties (fu = 410 N/mm², βw = 0.85, γM2 = 1.25):

[p451] The RHS itself has Npl,Rd = A fy/γM0 = 1589 kN ≥ 800 kN. The weld is adequate for the design force but is not full strength relative to the RHS.

[p452] Conclusion.

[p453] The governing component is the end plate with bolts in Mode 2 (bolt failure with plate yielding): 1126 kN, utilisation 0.71.

[p454] Welds: utilisation 0.60.

[p455] Detailing complies.

[p456] The RHS end-plate splice is adequate for the 800 kN tension.

[p458] C029 — Circular bolted flange-plate splice of 273 × 6.3 CHS in tension, NEd = 750 kN (ACC_24)

[p459] Adopted route. BS EN 1993-1-8 + UK NA provides the bolt and weld resistances, but it gives no specific model for circular flange plates. For those I use the established design model for bolted circular flange-plate joints in tension (Igarashi et al.), as adopted in CIDECT Design Guide 1 (hollow-section guidance used alongside EN 1993-1-8). It gives:

[p460] the flange-plate resistance, from a yield-line model with prying; and

[p461] the bolt force including the prying amplification.

[p462] The resistances use fy of the plate with γM0 = 1.0, and Ft,Rd = 0.9fub As/γM2 (Table 3.4, γM2 = 1.25). Welds use the directional method (4.5.3.2).

[p463] Data.

[p464] CHS 273 × 6.3 S355: A = 52.8 cm².

[p465] End plates: 20 mm S275, so fy = 265 and fu = 410 N/mm²; outside diameter 480 mm.

[p466] Bolts: 8 × M24 8.8 (d0 = 26 mm, As = 353 mm²), equally spaced.

[p467] e1 = 53.5 mm (CHS face to bolt centreline); e2 = 50 mm (bolt centreline to plate edge).

[p468] Welds: 10 mm fillet.

[p469] 2.1 Recommended detailing

[p470] Bolt-circle radius r2 = d/2 + e1 = 136.5 + 53.5 = 190.0 mm. Plate radius 240 mm = r2 + e2 ✓ (difference 50 mm).

[p471] Bolt spacing on the circle 2πr2/8 = 149.2 mm ≥ 2.2d0 = 57.2 mm and ≤ min(14tp; 200) = 200 mm ✓.

[p472] Edge distance e2 = 50 mm ≥ 1.2d0 = 31.2 mm ✓.

[p473] e1 = 53.5 mm leaves 22 mm between the 44 mm washer and the toe of the 10 mm weld, enough for tightening ✓. e1 ≈ e2, which suits the flange model.

[p474] Bolts are evenly spaced (8 no.), so the load is shared uniformly.

[p475] Materials: S275 plates with S355 tubes. The weld is designed on the S275 properties; the 8.8 bolts are preloadable but not required to be.

[p476] 2.2 Plate resistance

[p477] Model radii:

[p478] r3 = (d − t)/2 = 133.35 mm (mid-wall of the tube);

[p479] r2 = 190.0 mm (bolt circle);

[p480] r1 = d/2 + 2e1 = 243.5 mm.

[p483] The equivalent plate resistance is:

[p485] 2.3 Plate-and-bolt resistance (prying)

[p486] The bolt force including prying follows from the flange model. With ln(r1/r2) = 0.2481:

[p488] Here Ft,Rd = 0.9 × 800 × 353/1.25 = 203.3 kN, and the prying amplification factor is 1.489.

[p489] Punching of the 20 mm plate: Bp,Rd = 0.6π × 37.8 × 20 × 410/1.25 = 467 kN > Ft,Rd, so bolt tension governs.

[p490] Some editions of the flange-plate guidance add a factor of 0.67 on Ft,Rd. With it, the 8 bolts would give 0.67 × 1092 = 732 kN, about 2 % below 750 kN. The partial factor γM2 is already in Ft,Rd here, so that factor is not applied. It is flagged as the governing sensitivity of this joint.

[p491] 2.4 Bolt group

[p493] Without prying, ΣFt,Rd = 1627 kN (0.46).

[p494] 2.5 Welds and conclusion

[p495] The 10 mm fillet weld runs around the CHS: Lw = π × 273 = 858 mm, a = 10/√2 = 7.07 mm. The load is transverse; using the directional method on S275 properties:

[p497] The CHS itself has Npl,Rd = 1874 kN.

[p498] Conclusion.

[p499] Flange plates: 1031 kN, utilisation 0.73 (governs).

[p500] Bolt group including prying: 1092 kN, utilisation 0.69.

[p501] Welds: 1655 kN.

[p502] The circular end-plate splice is adequate for 750 kN in tension. The flange plate is the critical component, with the bolt group close behind.

[p504] C030 — Column base: 305 × 305 × 137 UKC on a 600 × 600 × 50 S275 base plate, NEd = 4300 kN (ACC_24)

[p505] Adopted route. SCI P358 column-base procedure, which implements BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, effective bearing area and additional bearing width c) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p506] Concentric compression only. The column end and the base plate are in direct bearing, so the welds carry only the horizontal shear (and position the column).

[p507] α = 1.5 and βj = 2/3, as specified.

[p508] The plate is S275 with tp = 50 mm (40 < t ≤ 63 mm), so fy = 255 N/mm² (BS EN 10025-2).

[p509] 2.1 Concrete bearing strength and required bearing area

[p512] These are BS EN 1993-1-8 6.2.5(7) and BS EN 1992-1-1 (6.63), with α = √(Ac1/Ac0) = 1.5 ≤ 3.

[p514] 2.2 Effective bearing area

[p515] Additional bearing width (BS EN 1993-1-8 Eq. 6.5):

[p517] The column is 305 × 305 × 137 UKC (h = 320.5, b = 309.2, tw = 13.8, tf = 21.7 mm). Since 2c = 2×111.8 < h − 2tf = 277.1 mm, the two flange T-stubs do not overlap. The plan extent b + 2c = 532.8 mm and h + 2c = 544.1 mm both lie within the 600 mm plate.

[p520] 2.3 Base-plate thickness

[p521] The bearing width actually needed is the value of c at which Aeff(c) = Areq, still without flange overlap:

[p524] 2.4 Welds and conclusion

[p525] The column is in direct bearing on the plate, so the axial force does not pass through the welds. The welds resist the horizontal shear VEd = 100 kN, taken as parallel to the web.

[p526] The 8 mm fillets along the central web region are 100 mm long on each side of the web, so Lw = 2 × 100 = 200 mm, with a = 8/√2 = 5.66 mm. The design shear strength uses the weaker parent (S275 base plate: fu = 410 N/mm², βw = 0.85; BS EN 1993-1-8 4.5.3.3):

[p529] The nominal flange welds (8 mm) hold the column in position. Shear transfer from the plate to the concrete by friction (BS EN 1993-1-8 6.2.2(6)) is Ff,Rd = 0.2 × 4300 = 860 kN ≫ 100 kN. The M24 holding-down bolts are therefore not needed for shear and act only for location and erection.

[p530] Conclusion.

[p531] fjd = 17.0 N/mm² and Areq = 252941 mm².

[p532] Aeff = 274102 mm², with c = 111.8 mm and no T-stub overlap.

[p533] Required plate thickness 46.5 mm ≤ 50 mm.

[p534] Shear welds: utilisation 0.40.

[p535] The base is adequate for NEd = 4300 kN and VEd = 100 kN.


Table 1


Item | Provided | Requirement | 

End plate thickness (M20 8.8) | 10 mm | P358 standard 10 mm; ductility tp ≤ 0.36d√(fub/fy) = 12.3 mm (EN 1993-1-8 6.4.2(2)) | ✓

Gauge p3 / plate width | 90 / 150 mm | P358 standard 90 mm gauge with 150 mm plate | ✓

Edge distance e2 = (150 − 90)/2 | 30 mm | ≥ 1.2d0 = 26.4 mm | ✓

Pitch p1 | 70 mm | ≥ 2.2d0 = 48.4 mm; ≤ min(14t; 200) = 140 mm | ✓

Spacing p2 = p3 | 90 mm | ≥ 2.4d0 = 52.8 mm | ✓

End distances, top/bottom row to plate edge | 90 / 112.8 mm | ≥ 1.2d0 | ✓

Plate within beam depth; full-depth plate welded to web and flanges | yes | P358 full-depth detail | ✓

Location on column | not near column top | no reduced end distance in column web | ✓


Table 2


Check | Resistance | Effect | Ratio

Beam web shear (tw hp) | 623 kN | 400 kN | 0.64

Bolt group (0.8 n Fv,Rd) | 602 kN | 400 kN | 0.66

Web welds (shear) | 681 kN | 400 kN | 0.59

Column web local shear, per plane | 904 kN | 200 kN | 0.22


Table 3


Component (tying) | Resistance | Effect | Ratio

End plate + bolts (Mode 1) | 511 kN | 350 kN | 0.69

Beam web in tension | 1348 kN | 350 kN | 0.26

Flange welds (per flange, area share) | 381 kN | 106 kN | 0.28

Column web (yield lines) | 445 kN | 350 kN | 0.79


Table 4


 | Left | Right

Beam (tw) | 406 × 178 × 74 UKB (9.5 mm) | 533 × 210 × 92 UKB (10.1 mm)

VEd = tying force | 200 kN | 300 kN

Bolts | 4 × 1 line, p1 = 70 | 5 × 2 lines, p1 = 70, p2 = 60

Fin plate | 100 × 10 × 290 deep | 160 × 10 × 360 deep

e1 (vertical) / e2,p (to free edge) / e2,b (to beam end) | 40 / 50 / 40 mm | 40 / 50 / 40 mm

Lever arm z (weld line to bolt-group centroid) | 50 mm | 50 + 60/2 = 80 mm


Table 5


Fin plate | n·Fv,Rd,u | ΣFb,hor,Rd,u | Net section | Block tearing | Resistance | Tying force | Ratio

Left | 428 | 565 | 678 (Anet = 2020 mm²) | 661 | 428 kN | 200 kN | 0.47 ✓

Right | 1069 | 1320 | 839 (Anet = 2500 mm²) | 960 | 839 kN | 300 kN | 0.36 ✓


Table 6


Beam web | ΣFb,hor,Rd,u | Net section | Block tearing | Resistance | Ratio

Left (tw = 9.5 mm, e2,b = 40 mm) | 429 | 644 | 597 | 429 kN | 0.47 ✓

Right (tw = 10.1 mm) | 1191 | 847 | 938 | 847 kN | 0.35 ✓


Table 7


 | h1 (mm) | η | N1,Rd with kp = 1 | Tying force | Required kp | Limit on column stress ratio np

Left | 290 | 1.186 | 360 kN | 200 kN | ≥ 0.556 | np ≤ 0.82

Right | 360 | 1.472 | 379 kN | 300 kN | ≥ 0.791 | np ≤ 0.47


Table 8


Item | Provided | Requirement / basis | 

Column ends | prepared for full-contact bearing | essential for a bearing splice (P358) | ✓ (assumed)

Flange packs | 30 mm | make up (hl − hu)/2 = 30.2 mm so the cover plates bear flat on both columns | ✓

Web packs | 2 mm | make up (twl − twu)/2 = 1.7 mm so the web cleats align | ✓

Division plate | 25 mm, 310 mm across the column depth × 265 mm across the flanges | required because the upper flanges (outer face 127.0 mm from the axis) do not sit over the lower flanges (138.55–157.25 mm). Upper flange + fitted 30 mm pack reaches 157.1 mm. A 45° spread through 25 mm reaches 152.1 mm, so the load path onto the lower flange is established (≈ 13.5 mm of the lower flange from the flange alone, the remainder via the fitted packs). 265 mm ≥ b,upper = 254.6 mm | ✓

Flange cover-plate thickness | 12 mm | ≥ max(tf,u/2; 10 mm) = 10.0 mm (P358) | ✓

Flange cover-plate width / length | 250 / 525 mm | ≈ upper flange width (does not overhang it); length accommodates 2 rows each side with 40 mm ends and 50 mm to the splice | ✓

Flange bolts | 2 rows × 2 per column per flange | ≥ 4 bolts per flange each side (P358) | ✓

Edge distances e1 / e2 | 40 / 50 mm | ≥ 1.2d0 = 26.4 mm (BS EN 1993-1-8 Table 3.3) | ✓

Pitch p1 | 160 mm | ≥ 2.2d0 = 48.4 mm; ≤ min(14t; 200) = 168 mm (compression) | ✓

Gauge p2 | 150 mm | ≥ 2.4d0 = 52.8 mm, ≤ 168 mm. Edge on the upper flange (254.6 − 150)/2 = 52.3 mm, lower 78.7 mm; clear of the root zone (tw/2 + r = 17.0 mm) | ✓

Packing in the bolt grip | 30 mm > d/3 = 6.7 mm | BS EN 1993-1-8 3.6.1(12): βp = 9d/(8d + 3tp) = 0.720 applied to bolt shear | noted

Web cleats | 4 × 90 × 90 × 8 × 150, bolts at 35–80–35, 50 mm from the division plate | e2 = 35 ≥ 26.4, p2 = 80 ≥ 52.8 mm; hold the division plate and give positional/shear continuity | ✓


Table 9


Item | Provided | Requirement / basis | 

Column ends | prepared for full-contact bearing | essential for a bearing splice (P358) | ✓ (assumed)

Flange packs | 30 mm | make up (hl − hu)/2 = 30.2 mm so the cover plates bear flat on both columns | ✓

Web packs | 2 mm | make up (twl − twu)/2 = 1.7 mm so the web cleats align | ✓

Division plate | 25 mm, 310 mm across the column depth × 265 mm across the flanges | required because the upper flanges (outer face 127.0 mm from the axis) do not sit over the lower flanges (138.55–157.25 mm). Upper flange + fitted 30 mm pack reaches 157.1 mm. A 45° spread through 25 mm reaches 152.1 mm, so the load path onto the lower flange is established (≈ 13.5 mm of the lower flange from the flange alone, the remainder via the fitted packs). 265 mm ≥ b,upper = 254.6 mm | ✓

Flange cover-plate thickness | 12 mm | ≥ max(tf,u/2; 10 mm) = 10.0 mm (P358) | ✓

Flange cover-plate width / length | 250 / 525 mm | ≈ upper flange width (does not overhang it); length accommodates 2 rows each side with 40 mm ends and 50 mm to the splice | ✓

Flange bolts | 2 rows × 2 per column per flange | ≥ 4 bolts per flange each side (P358) | ✓

Edge distances e1 / e2 | 40 / 50 mm | ≥ 1.2d0 = 26.4 mm (BS EN 1993-1-8 Table 3.3) | ✓

Pitch p1 | 160 mm | ≥ 2.2d0 = 48.4 mm; ≤ min(14t; 200) = 168 mm (compression) | ✓

Gauge p2 | 150 mm | ≥ 2.4d0 = 52.8 mm, ≤ 168 mm. Edge on the upper flange (254.6 − 150)/2 = 52.3 mm, lower 78.7 mm; clear of the root zone (tw/2 + r = 17.0 mm) | ✓

Packing in the bolt grip | 30 mm > d/3 = 6.7 mm | BS EN 1993-1-8 3.6.1(12): βp = 9d/(8d + 3tp) = 0.720 applied to bolt shear | noted

Web cleats | 4 × 90 × 90 × 8 × 150, bolts at 35–80–35, 50 mm from the division plate | e2 = 35 ≥ 26.4, p2 = 80 ≥ 52.8 mm; hold the division plate and give positional/shear continuity | ✓


Table 10


Item | Provided | Requirement | 

Plate width 100 + 2(e1 + e2) | 310 mm | consistent (difference 0 mm) | ✓

Plate height 2e3 + 2p | 280 mm | consistent (difference 0 mm); all rows within the 200 mm RHS depth | ✓

e2, e3 | 50 mm | ≥ 1.2d0 = 31.2 mm (Table 3.3) | ✓

Pitch p | 90 mm | ≥ 2.2d0 = 57.2 mm | ✓

Bolt to RHS face e1 | 55 mm | clearance to the weld toe for tightening: 55 − 12 − 44/2 = 21 mm | ✓

Material | S275 plate, S355 RHS, 8.8 bolts | weld strength based on the lower grade (S275) | ✓

Plate thickness | 25 mm | thick plate limits prying; checked below | ✓