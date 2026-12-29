[p1] Eurocode steel design verifications — Batch 2 (C019–C030)

[p2] Oct 17, 2026 · @hanmo

[p3] Batch 2 of 5 covers C019, C020, C022, C024, C025, C026, C027, C028, C029 and C030, in case-ID order across ACC_24 and ACC_26. These are joint checks: they follow SCI P358 procedures and BS EN 1993-1-8 with the UK National Annexes, with clause references and full numerical development.

[p4] Results at a glance

[p5] All ten joints are adequate. The highest utilisations are the column base (0.92), the 25% robustness rule on the packed splice bolts (0.82), and the CHS wall under the right-hand tie (0.79). C026 has one point of engineering judgement: the contact stress on its S275 division plate.

[p6] Common basis: BS EN 1993-1-8 with the UK NA (γM2 = 1.25 for bolts, welds and bearing). Threads are taken in the shear planes. Tying (structural-integrity) checks use fu with γMu = 1.1, following SCI P358. Section data are from SCI P363. Where BS EN 1993-1-8 is silent (circular flanges, CHS wall under a plate), recognised supporting guidance is used and named in each case.

[p7] C019 — Full-depth end plate, 406×178×74 UKB to 305×305×137 UKC web, VEd = 400 kN (ACC_26)

[p8] Result. The joint is adequate for VEd = 400 kN. The lowest resistances are the beam-web fillet welds (658.7 kN, 0.61) and the beam shear at the end (664.4 kN, 0.60). The bolt group gives 752.6 kN (0.53) and end-plate block tearing 770.4 kN (0.52).

[p9] Verification route (SCI P358 end-plate checks, shear)

[p10] Initial selection from the P358 resistance tables (Table G.11, as stated in the problem), then full verification below.

[p11] Recommended detailing.

[p12] Supported beam: web welds; shear resistance at the end of the beam (BS EN 1993-1-1 6.2.6).

[p13] Bolt group in shear and bearing: end plate and column web (BS EN 1993-1-8 Table 3.4, group rule 3.7).

[p14] End plate in shear: gross section, net section, block tearing (BS EN 1993-1-8 3.10.2).

[p15] Supporting column web: local shear.

[p16] Engineering interpretation

[p17] The end plate is assumed flush with the beam flanges: hp = hb = 412.8 mm. This is conservative, because any projection would only lengthen the shear and tear-out paths.

[p18] The reaction acts upward on the beam end, so the bolts bear upward on the end plate. The top edge distance is e1,top = 90 mm. Measured from the lowest bolt row, the block-tearing shear path runs up to the top edge: hp − e1,bot = 300 mm, where e1,bot = 412.8 − 300 = 112.8 mm.

[p19] The connection is not near the top of the column, so the column-web bearing has no end-distance limit and the pitch term governs.

[p20] Threads are assumed to lie in the shear plane. This is the usual P358 assumption.

[p21] The plate (150 mm) is narrower than the beam flange (179.5 mm), so it fits between the column root radii (d = 246.7 mm). The flange welds are nominal for shear.

[p22] Design data

[p23] 1. Detailing (SCI P358)

[p24] tp = 10 mm with M20 8.8 bolts is the P358 standard detail. It keeps the plate ductile: tp ≤ 0.36d√(fub/fy) = 12.3 mm ✓.

[p25] Cross centres 90 mm, plate width 150 mm, e2 = 30 mm, p1 = 70 mm ✓. The bolts clear the column root radii.

[p26] The plate covers the full beam depth, so hp ≥ 0.6hb is satisfied and the beam end is torsionally restrained ✓.

[p27] 2. Supported beam — web welds

[p28] The web welds run between the flange root radii: leff = d − 2a = 360.4 − 8.4 = 352.0 mm per side (4.5.1). Simplified method (4.5.3.3):

[p29] f_{vw,d} = \frac{f_u}{\sqrt{3}\beta_w\gamma_{M2}} = \frac{410}{\sqrt{3}(0.85)(1.25)} = 222.8\ \text{N/mm}^2, \qquad F_{w,Rd} = 2(352.0)(4.2)(222.8) = 658.7\ \text{kN} \geq 400\ \text{kN} \quad (0.61)

[p30] 3. Supported beam — shear resistance at the end (BS EN 1993-1-1 6.2.6)

[p31] With a full-depth plate the whole rolled section is connected:

[p32] A_v = A - 2bt_f + (t_w + 2r)t_f = 9450 - 2(179.5)(16.0) + (9.5 + 20.4)(16.0) = 4184\ \text{mm}^2, \qquad V_{c,Rd} = \frac{4184(275)}{\sqrt{3}(1.0)} = 664.4\ \text{kN} \quad (0.60)

[p33] 4. Bolt group (BS EN 1993-1-8 Table 3.4 and 3.7)

[p34] Shear per bolt (threads in shear plane, αv = 0.6):

[p35] F_{v,Rd} = \frac{\alpha_v f_{ub} A_s}{\gamma_{M2}} = \frac{0.6(800)(245)}{1.25} = 94.1\ \text{kN}

[p36] Bearing, Fb,Rd = k1·αb·fu·d·t/γM2:

[p37] Every Fb,Rd ≥ Fv,Rd, so (3.7(1)):

[p38] F_{Rd} = n_s F_{v,Rd} = 8(94.1) = 752.6\ \text{kN} \geq 400\ \text{kN} \quad (0.53)

[p39] Even a 20% reduction for coexisting tension from joint rotation would leave 602 kN ≥ 400 kN.

[p40] 5. End plate in shear (two shear planes, one per bolt line)

[p41] Gross section, with the P358 factor 1.27 allowing for coexisting bending:

[p42] V_{Rd,g} = 2\frac{h_p t_p f_{y,p}}{1.27\sqrt{3}\gamma_{M0}} = 2\frac{412.8(10)(275)}{1.27\sqrt{3}} = 1032\ \text{kN}

[p43] Net section, Av,net = tp(hp − n1d0) = 10(412.8 − 88) = 3248 mm²:

[p44] V_{Rd,n} = 2\frac{A_{v,net} f_{u,p}}{\sqrt{3}\gamma_{M2}} = 2\frac{3248(410)}{\sqrt{3}(1.25)} = 1230\ \text{kN}

[p45] Block tearing per bolt line (eccentric, Eq. (3.10)), with Ant = tp(e2 − 0.5d0) = 10(30 − 11) = 190 mm² and Anv = tp[(hp − e1,bot) − (n1 − 0.5)d0] = 10(300 − 77) = 2230 mm²:

[p46] V_{Rd,b} = 2\left[\frac{0.5f_{u,p}A_{nt}}{\gamma_{M2}} + \frac{f_{y,p}A_{nv}}{\sqrt{3}\gamma_{M0}}\right] = 2\left[\frac{0.5(410)(190)}{1.25} + \frac{275(2230)}{\sqrt{3}}\right] = 2(31.2 + 354.1) = 770.4\ \text{kN}

[p47] End plate shear resistance = min(1032; 1230; 770.4) = 770.4 kN ≥ 400 kN (0.52).

[p48] 6. Supporting column web — local shear

[p49] Two vertical shear planes in the column web over the plate depth (tw,c = 13.8 mm ≤ 16 mm, so fy = 275 N/mm²):

[p50] V_{Rd} = \min\left\{2\frac{t_{w,c}h_p f_y}{\sqrt{3}\gamma_{M0}};\ 2\frac{t_{w,c}(h_p - n_1d_0)f_u}{\sqrt{3}\gamma_{M2}}\right\} = \min\{1809;\ 1698\} = 1698\ \text{kN} \quad (0.24)

[p51] Bearing on the column web is already covered in the bolt-group check.

[p52] Conclusions

[p53] The full-depth end plate joint is adequate for a 400 kN reaction, with at least 39% reserve in every component. This confirms the P358 Table G.11 selection.

[p54] C020 — Full-depth end plate, 406×178×74 UKB to 305×305×137 UKC web: tying force 350 kN (ACC_26)

[p55] Result. The joint resists the 350 kN tying force. The column web in out-of-plane bending governs: 445.3 kN, utilisation 0.79. The end plate T-stub gives 510.7 kN (0.69); the conservative mode 1 expression gives 409.3 kN (0.86). The flange welds give 520.8 kN even if they carried the whole tie force (0.67).

[p56] Verification route (SCI P358 structural-integrity checks)

[p57] End plate and bolts in tension: equivalent T-stub, BS EN 1993-1-8 6.2.4, Table 6.2 (modes 1–3), effective lengths from Table 6.6 patterns.

[p58] Supported beam web in tension.

[p59] Supporting column web: P358 yield-line resistance of a web loaded through a bolt group.

[p60] Flange welds in tension. The web-weld verification belongs to another example and is outside this task.

[p61] Tying resistances use fu with γMu = 1.1 (SCI P358). This is consistent with γM2 = 1.1 for fracture in the UK NA to BS EN 1993-1-1.

[p62] Engineering interpretation

[p63] Tying is an accidental (structural-integrity) action, checked alone and not combined with shear.

[p64] Geometry is as C019: hp = 412.8 mm (flush plate), 4 rows of 2 M20 8.8 bolts at 90 mm cross centres, e1,top = 90 mm, e1,bot = 112.8 mm. The end plate is welded to the web and to both faces of each flange with 6 mm fillets.

[p65] No washers (as specified): dw = 32.95 mm (width across points of the M20 nut or head), so ew = dw/4 = 8.24 mm. This is the conservative choice for mode 1.

[p66] The beam flanges stiffen the plate near the end rows. This is ignored: the end rows are treated as if next to a free edge, which gives lower effective lengths and is conservative.

[p67] Design data

[p68] Beam tw,b = 9.5 mm, b = 179.5 mm, r = 10.2 mm, d = 360.4 mm; column tw,c = 13.8 mm, d = 246.7 mm (SCI P363). End plate 150 × 10 mm; fu = 410 N/mm² for all S275 parts (BS EN 10025-2). Bolts: fub = 800 N/mm², As = 245 mm², d0 = 22 mm. Welds: a = 4.2 mm, βw = 0.85. γMu = 1.1.

[p69] 1. End plate and bolts in tension (T-stub)

[p70] Geometry (BS EN 1993-1-8 Figure 6.2):

[p71] m = \frac{g - t_{w,b}}{2} - 0.8s = \frac{90 - 9.5}{2} - 0.8(6) = 35.45\ \text{mm}, \qquad e = 30\ \text{mm}, \qquad n = \min(e;\ 1.25m) = 30\ \text{mm}

[p72] Effective lengths, 4-row group with p = 70 mm (Table 6.6 patterns):

[p73] So Σleff,1 = Σleff,2 = 389.3 mm.

[p74] M_{pl,1,Rd} = M_{pl,2,Rd} = \frac{0.25\,\Sigma\ell_{eff}\,t_p^2 f_{u,p}}{\gamma_{Mu}} = \frac{0.25(389.3)(10^2)(410)}{1.1} = 3.628\ \text{kNm}

[p76] F_{t,Rd,u} = \frac{0.9f_{ub}A_s}{\gamma_{Mu}} = \frac{0.9(800)(245)}{1.1} = 160.4\ \text{kN}, \qquad \Sigma F_{t,Rd,u} = 8(160.4) = 1283\ \text{kN}

[p77] Mode 1 (method 2, ew = 8.24 mm):

[p78] F_{T,1,Rd} = \frac{(8n - 2e_w)M_{pl,1,Rd}}{2mn - e_w(m + n)} = \frac{(240 - 16.5)(3.628 \times 10^6)}{2(35.45)(30) - 8.24(65.45)} = \frac{8.109 \times 10^8}{1587.9} = 510.7\ \text{kN}

[p79] The conservative mode 1 expression (method 1, 4Mpl,1,Rd/m) gives 409.3 kN.

[p80] Modes 2 and 3:

[p81] F_{T,2,Rd} = \frac{2M_{pl,2,Rd} + n\Sigma F_{t,Rd,u}}{m + n} = \frac{2(3.628 \times 10^6) + 30(1283 \times 10^3)}{65.45} = 698.9\ \text{kN}, \qquad F_{T,3,Rd} = 1283\ \text{kN}

[p82] End plate and bolts: FRd = 510.7 kN ≥ 350 kN (0.69). With method 1 it is 409.3 kN (0.86), which is still adequate.

[p83] 2. Supported beam web in tension

[p84] The web over its clear depth between root radii:

[p85] F_{Rd} = \frac{t_{w,b}\,d\,f_{u,b}}{\gamma_{Mu}} = \frac{9.5(360.4)(410)}{1.1} = 1276\ \text{kN} \geq 350\ \text{kN} \quad (0.27)

[p86] 3. Supporting column web in tension (P358 yield-line expression)

[p87] M_{pl,Rd,u} = \frac{f_{u,c}t_{w,c}^2}{4\gamma_{Mu}} = \frac{410(13.8)^2}{4(1.1)} = 17\,746\ \text{Nmm/mm}

[p89] \beta_1 = \frac{g}{d_c} = \frac{90}{246.7} = 0.365, \quad \gamma_1 = \frac{d_0}{d_c} = \frac{22}{246.7} = 0.089, \quad \eta_1 = \frac{(n_1 - 1)p}{d_c} = \frac{3(70)}{246.7} = 0.851

[p91] F_{Rd,u} = \frac{8M_{pl,Rd,u}}{1 - \beta_1}\left[\eta_1 + 1.5(1 - \beta_1)^{0.5}(1 - \gamma_1)^{0.5}\right] = \frac{8(17\,746)}{0.635}[0.851 + 1.5(0.797)(0.954)] = 445.3\ \text{kN} \geq 350\ \text{kN} \quad (0.79)

[p92] 4. Flange welds in tension

[p93] The plate (150 mm) is narrower than the flange, so each flange has an outer weld along the plate width and two inner welds either side of the web.

[p94] Outer weld: leff = 150 − 2a = 141.6 mm.

[p95] Inner welds: leff = (150 − tw − 2r)/2 − 2a = (150 − 9.5 − 20.4)/2 − 8.4 = 51.65 mm each.

[p96] Total for both flanges: Σleff = 2(141.6 + 2 × 51.65) = 489.8 mm.

[p97] Simplified method (4.5.3.3) with γMu:

[p98] f_{vw,u} = \frac{f_u}{\sqrt{3}\beta_w\gamma_{Mu}} = \frac{410}{\sqrt{3}(0.85)(1.1)} = 253.2\ \text{N/mm}^2, \qquad F_{w,Rd,u} = 489.8(4.2)(253.2) = 520.8\ \text{kN} \geq 350\ \text{kN} \quad (0.67)

[p99] This assumes, as an upper bound, that the flange welds alone carry the full tie force. In reality the bolts sit close to the web, so most of the force goes to the web welds. The end rows deliver roughly 350/4 = 87.5 kN each to the adjacent flange, against 260.4 kN per flange (0.34). The directional method (4.5.3.2) would raise the resistance to 637.9 kN.

[p100] Conclusions

[p101] The full-depth end plate joint is adequate for the 350 kN tying force. The column web (0.79) governs on the adopted route. All components keep at least 14% reserve even with the conservative mode 1 expression.

[p102] C022 — Fin plate, 406×178×74 UKB to 305×305×137 UKC web: tying force 175 kN (ACC_24)

[p103] Result. The fin plate joint resists the 175 kN tying force. The column web in out-of-plane bending is the weakest component: 391.3 kN, utilisation 0.45. The bolt group in shear follows at 427.6 kN (0.41).

[p104] Verification route (SCI P358 fin plate structural-integrity checks)

[p105] Detailing (P358 recommended fin plate details).

[p106] Fin plate and bolt group in tension: bolt shear, bearing on the fin plate, fin plate net section and block tearing.

[p107] Beam web and bolt group in tension: bolt shear, bearing on the beam web, web net section and block tearing.

[p108] Fin plate to column web welds.

[p109] Column web in out-of-plane bending (yield-line expression, as in P358).

[p110] All tying resistances use fu with γMu = 1.1 (SCI P358). Yield-based shear terms in block tearing keep fy/γM0.

[p111] Engineering interpretation

[p112] Tying (accidental action) is checked alone.

[p113] The tie force pulls the beam away from the column. Each bolt therefore bears on the fin plate towards its free edge (50 mm) and on the beam web towards the beam end (40 mm). These are the end distances e1 for bearing in the direction of the force.

[p114] Fin plate: hp = 40 + 3 × 70 + 40 = 290 mm, 100 × 10 mm, single line of 4 M20 8.8 bolts at 50 mm from the weld. The plate top is 50 mm below the beam top, so the top bolt is 90 mm below the beam top.

[p115] The fin plate loads the column web as a line load of length hp. The web is restrained by the column flanges over its depth between root radii d = 246.7 mm.

[p116] Design data

[p117] 1. Detailing (SCI P358)

[p118] tp = 10 mm ≤ 0.5d = 10 mm: bolt shear will not precede plate yielding, so the joint is ductile ✓.

[p119] z = 50 mm ≤ tp/0.15 = 66.7 mm: a short fin plate, so no lateral–torsional buckling check is needed ✓.

[p120] hp = 290 mm ≥ 0.6hb = 247.7 mm, giving nominal torsional restraint ✓.

[p121] Edge and end distances are 40 mm vertical and 50 mm to the free edge on the plate, and 40 mm to the beam end. All are ≥ 2d = 40 mm ✓.

[p122] Welds: an 8 mm leg is ≥ 0.8tp = 8 mm (the P358 full-strength fin plate weld for S275) ✓.

[p123] 2. Fin plate and bolt group in tension

[p124] Bolt shear, threads in the shear plane (BS EN 1993-1-8 Table 3.4):

[p125] F_{v,Rd,u} = \frac{0.6f_{ub}A_s}{\gamma_{Mu}} = \frac{0.6(800)(245)}{1.1} = 106.9\ \text{kN}, \qquad 4F_{v,Rd,u} = 427.6\ \text{kN}

[p126] Bearing on the fin plate (horizontal load): e1 = 50 mm, so αb = min(50/66; 800/410; 1) = 0.758. Perpendicular to the load, e2 = 40 mm and p2 = 70 mm, so k1 = min(2.8(40)/22 − 1.7; 1.4(70)/22 − 1.7; 2.5) = 2.5.

[p127] F_{b,Rd,u} = \frac{k_1\alpha_b f_{u,p}dt_p}{\gamma_{Mu}} = \frac{2.5(0.758)(410)(20)(10)}{1.1} = 141.2\ \text{kN} > F_{v,Rd,u}

[p128] Net section, Anet = tp(hp − n1d0) = 10(290 − 88) = 2020 mm² (BS EN 1993-1-1 6.2.3):

[p129] N_{u,Rd} = \frac{0.9A_{net}f_{u,p}}{\gamma_{Mu}} = \frac{0.9(2020)(410)}{1.1} = 677.6\ \text{kN}

[p130] Block tearing (BS EN 1993-1-8 3.10.2, Eq. (3.9)): the block in front of the bolt line tears in tension along the bolt line and in shear along the top and bottom bolt rows to the free edge. Ant = tp(n1 − 1)(p1 − d0) = 10(3)(48) = 1440 mm²; Anv = 2tp(e − 0.5d0) = 2(10)(39) = 780 mm².

[p131] F_{eff,Rd,u} = \frac{f_{u,p}A_{nt}}{\gamma_{Mu}} + \frac{f_{y,p}A_{nv}}{\sqrt{3}\gamma_{M0}} = \frac{410(1440)}{1.1} + \frac{275(780)}{\sqrt{3}} = 536.7 + 123.8 = 660.6\ \text{kN}

[p132] Fin plate and bolts: FRd = min(427.6; 4 × 141.2 = 564.7; 677.6; 660.6) = 427.6 kN ≥ 175 kN (0.41).

[p133] 3. Beam web and bolt group in tension

[p134] Bearing on the beam web: e1 = 40 mm to the beam end, so αb = 40/66 = 0.606. The web continues above and below, so k1 = min(1.4(70)/22 − 1.7; 2.5) = 2.5.

[p135] F_{b,Rd,u} = \frac{2.5(0.606)(410)(20)(9.5)}{1.1} = 107.3\ \text{kN} > F_{v,Rd,u} = 106.9\ \text{kN} \Rightarrow 4F_{v,Rd,u} = 427.6\ \text{kN}

[p136] Net section of the web over the plate depth: 0.9 × 9.5 × (290 − 88) × 410/1.1 = 643.7 kN.

[p137] Block tearing towards the beam end: Ant = 9.5(3)(48) = 1368 mm² and Anv = 2(9.5)(40 − 11) = 551 mm². This gives 410(1368)/1.1 + 275(551)/√3 = 509.9 + 87.5 = 597.4 kN.

[p138] Beam web and bolts: FRd = 427.6 kN ≥ 175 kN (0.41).

[p139] 4. Welds, fin plate to column web

[p140] leff = hp − 2a = 290 − 11.2 = 278.8 mm per side; simplified method (4.5.3.3):

[p141] F_{w,Rd,u} = 2\ell_{eff}\,a\,\frac{f_u}{\sqrt{3}\beta_w\gamma_{Mu}} = 2(278.8)(5.6)\frac{410}{\sqrt{3}(0.85)(1.1)} = 790.5\ \text{kN} \geq 175\ \text{kN} \quad (0.22)

[p142] 5. Column web in out-of-plane bending (yield lines)

[p143] The fin plate is a line load (thickness tp, length hp) on the web panel, with no bolt holes (γ₁ = 0). β1 = tp/d = 10/246.7 = 0.041 and η1 = hp/d = 290/246.7 = 1.176. Using tp alone (not tp + 2s) for the loaded width is the conservative choice.

[p144] M_{pl,Rd,u} = \frac{f_{u,c}t_{w,c}^2}{4\gamma_{Mu}} = \frac{410(13.8)^2}{4(1.1)} = 17\,746\ \text{Nmm/mm}

[p146] F_{Rd,u} = \frac{8M_{pl,Rd,u}}{1 - \beta_1}\left[\eta_1 + 1.5(1 - \beta_1)^{0.5}\right] = \frac{8(17\,746)}{0.959}\left[1.176 + 1.5(0.980)\right] = 391.3\ \text{kN} \geq 175\ \text{kN} \quad (0.45)

[p147] Conclusions

[p148] The fin plate joint is adequate for the 175 kN tying force, with more than twice the required resistance. All P358 detailing rules for a short, ductile fin plate are met.

[p149] C024 — Fin plates to a 244.5×12.5 CHS column: shear and tying, two beams (ACC_24)

[p150] Result. Both connections are adequate in shear and in tying. In shear, the left joint is governed by its bolt group (285.7 kN vs 200 kN, 0.70) and the right joint by fin plate shear (450.1 kN vs 300 kN, 0.67). In tying, the CHS wall governs on both sides: 359.6 kN vs 200 kN (0.56) and 379.4 kN vs 300 kN (0.79).

[p151] Verification route

[p152] Each connection is checked independently, first for shear and then for tying (tying force = end reaction), as instructed.

[p153] Shear (SCI P358 fin plate checks): detailing; bolt group under eccentric shear; bearing on fin plate and beam web; fin plate shear (gross, net, block tearing); fin plate bending and, for the long right-hand plate, lateral–torsional buckling; beam web shear; welds; local resistance (punching) of the CHS wall.

[p154] Tying (P358 structural integrity, fu with γMu = 1.1): fin plate and bolts; beam web and bolts; welds; resistance of the CHS wall to a longitudinal plate in tension (BS EN 1993-1-8 Table 7.2).

[p155] Engineering interpretation

[p156] Eccentricity z for the bolt group is measured from the CHS face (weld line) to the bolt-group centroid. Left: z = 50 mm. Right: z = 50 + 60/2 = 80 mm.

[p157] Beam ends stop 10 mm from the CHS, so the first bolt line is 40 mm from the beam end on both sides. The right-hand outer line is 100 mm from the beam end.

[p158] Both beams are unnotched, so block tearing of the beam web is not a valid mechanism in shear (it would have to tear the flange). Web gross and net shear are checked instead.

[p159] Fin plate top position is not given for the right beam. Its top bolt is taken as remote from the beam top edge (the inner-bolt value of αb applies).

[p160] CHS wall: no column axial stress is given, so kp = 1.0. This must be revisited if the column is highly stressed. The two joints are checked independently, as instructed, rather than as an X-type pair.

[p161] Design data

[p162] Column: 244.5 × 12.5 CHS, S355 (t ≤ 16 mm, so fy = 355 and fu = 470 N/mm²). Plates and beams S275: fy = 275, fu = 410 N/mm². Bolts: fub = 800 N/mm², As = 245 mm², d0 = 22 mm. Welds: 8 mm fillets, a = 5.6 mm, βw = 0.85. γM0 = 1.0, γM2 = 1.25, γM5 = 1.0 (UK NA); γMu = 1.1 (SCI P358).

[p163] 1. Detailing (both joints)

[p164] tp = 10 mm ≤ 0.5d = 10 mm (ductility) ✓.

[p165] hp ≥ 0.6hb: 290 ≥ 248 mm and 360 ≥ 320 mm ✓.

[p166] End and edge distances ≥ 2d = 40 mm ✓.

[p167] Welds: 8 mm ≥ 0.8tp (P358 full-strength fin plate weld) ✓.

[p168] Left plate: z = 50 mm ≤ tp/0.15 = 66.7 mm, so it is short. Right plate: z = 80 mm > 66.7 mm, so it is long and its lateral–torsional buckling is checked.

[p169] 2. Shear checks

[p170] 2.1 Bolt group under eccentric shear (P358). Fv,Rd = 0.6(800)(245)/1.25 = 94.1 kN per bolt.

[p171] V_{Rd} = \frac{nF_{v,Rd}}{\sqrt{(1 + \alpha n)^2 + (\beta n)^2}}

[p172] Left, single line: α = 0 and β = 6z/[n1(n1 + 1)p1] = 6(50)/[4(5)(70)] = 0.214. So VRd = 4(94.1)/√(1 + 0.857²) = 376.3/1.317 = 285.7 kN.

[p173] Right, two lines: I = n1p2²/2 + n1(n1² − 1)p1²/6 = 5(60²)/2 + 5(24)(70²)/6 = 107 000 mm². α = zp2/(2I) = 80(60)/214 000 = 0.0224 and β = zp1(n1 − 1)/(2I) = 80(70)(4)/214 000 = 0.105. So VRd = 10(94.1)/√(1.224² + 1.047²) = 940.8/1.611 = 584.1 kN.

[p174] 2.2 Bearing (BS EN 1993-1-8 Table 3.4, combined as in P358):

[p175] V_{Rd} = \frac{n}{\sqrt{\left(\dfrac{1 + \alpha n}{F_{b,ver,Rd}}\right)^2 + \left(\dfrac{\beta n}{F_{b,hor,Rd}}\right)^2}}

[p176] 2.3 Fin plate shear (P358; BS EN 1993-1-8 3.10.2 Eq. (3.10)):

[p177] V_{Rd,g} = \frac{h_pt_pf_{y,p}}{1.27\sqrt{3}\gamma_{M0}}, \qquad V_{Rd,n} = \frac{t_p(h_p - n_1d_0)f_{u,p}}{\sqrt{3}\gamma_{M2}}, \qquad V_{Rd,b} = \frac{0.5f_{u,p}A_{nt}}{\gamma_{M2}} + \frac{f_{y,p}A_{nv}}{\sqrt{3}\gamma_{M0}}

[p178] 2.4 Fin plate bending and stability.

[p179] Bending: hp ≥ 2.73z on both sides (290 ≥ 136.5 mm; 360 ≥ 218.4 mm), so P358 requires no separate bending check.

[p180] Right plate (long), lateral–torsional buckling: Wel,p = tp hp²/6 = 216 000 mm³; λLT = 2.8√(zp hp/1.5tp²) = 2.8√(80 × 360/150) = 38.8 (P358); λ̄LT = λLT/λ1 = 38.8/86.8 = 0.447. Using BS EN 1993-1-1 6.3.2.2 with curve d (αLT = 0.76): ΦLT = 0.694 and χLT = 0.817.

[p181] V_{Rd,LT} = \frac{\chi_{LT}W_{el,p}f_{y,p}}{z_p\gamma_{M1}} = \frac{0.817(216\,000)(275)}{80} = 606.5\ \text{kN} \geq 300\ \text{kN} \quad (0.49)

[p182] 2.5 Beam web shear (unnotched, BS EN 1993-1-1 6.2.6).

[p183] Left: gross 4184(275)/√3 = 664.4 kN; net (4184 − 4 × 22 × 9.5)(410)/(√3 × 1.25) = 634.1 kN.

[p184] Right: gross 908.7 kN; net (5724 − 5 × 22 × 10.1)(410)/(√3 × 1.25) = 873.5 kN.

[p185] 2.6 CHS wall, local resistance (punching, P358). tp ≤ tc fu,c/(fy,p γM2) = 12.5(470)/(275 × 1.25) = 17.1 mm, and 10 mm ≤ 17.1 mm ✓. Welds are full strength (detailing above).

[p186] 3. Tying checks (FEd = end reaction; fu/γMu)

[p187] Bolt shear: Fv,Rd,u = 0.6(800)(245)/1.1 = 106.9 kN per bolt. Bearing is in the direction of the tie, with k1 = 2.5 and Fb,Rd,u = 2.5·αb·fu·d·t/1.1.

[p188] CHS wall resistance to a longitudinal plate (BS EN 1993-1-8 Table 7.2), with η = hp/d0 ≤ 4 and kp = 1.0:

[p189] N_{1,Rd} = \frac{5k_pf_{y0}t_0^2(1 + 0.25\eta)}{\gamma_{M5}}: \quad \text{left } \eta = \frac{290}{244.5} = 1.186 \Rightarrow 5(355)(12.5^2)(1.297) = 359.6\ \text{kN}; \quad \text{right } \eta = 1.472 \Rightarrow 379.4\ \text{kN}

[p190] Validity: d0/t0 = 19.6 ≤ 50 ✓.

[p191] Punching shear of the wall (Table 7.2): σt1 = (300 000/3600)(10) = 833 N/mm ≤ 2t0 fy0/(√3γM5) = 5124 N/mm ✓.

[p192] Using fu/γMu in place of fy/γM5 for this accidental check would raise N1,Rd to 432.8 and 456.7 kN. The fy-based values are retained, being conservative.

[p193] Conclusions

[p194] Both fin plate connections to the CHS column are adequate. The highest utilisation is the CHS wall under the right-hand tie (0.79). Its resistance assumes no significant column axial stress (kp = 1.0); with a heavily loaded column, kp would reduce it and should be checked.

[p195] C025 — Bearing column splice, 254×254×73 UKC on 305×305×118 UKC with division plate (ACC_24)

[p196] Result. The splice is adequate. There is no net tension: each flange remains in compression of at least 350 kN. The governing check is the 25% compression-transfer requirement on the packed upper bolt group: 220.9 kN vs 270.9 kN (0.82). Direct bearing through the division plate is satisfactory (contact stress 262 N/mm² ≤ 265 N/mm²).

[p197] Verification route (SCI P358 bearing splice)

[p198] Detailing: packs, division plate dispersion, cover plate and bolt layout.

[p199] Net tension check, using permanent compression NEd,G with the coexisting moment.

[p200] Compression transferred in direct bearing (column ends, division plate).

[p201] Minimum splice resistance for full-contact bearing: 25% of the maximum compressive force (BS EN 1993-1-8 6.2.7.1(14)). This is carried by the flange cover plates and their bolts, including the packing reduction (3.6.1(12)).

[p202] Shear: taken by friction across the bearing surfaces (as specified), so no bolt shear check.

[p203] Engineering interpretation

[p204] The column ends are prepared for full-contact bearing on the 25 mm division plate. The division plate is needed because the upper column is a smaller serial size.

[p205] The moment is converted to flange forces using the upper-column lever arm hs = h − tf = 254.1 − 14.2 = 239.9 mm. This is conservative: the cover-plate lever arm is larger.

[p206] Net tension is checked with the permanent compression only (825 kN), as the least favourable case for uplift. The 25% rule uses the maximum (total) compression, 1767 kN.

[p207] The 25% rule is applied to the column axial force and shared equally by the two flange cover plates. The web cleats are conservatively ignored.

[p208] The upper flange bolts pass through 30 mm packs, so their shear resistance is reduced. The lower flange bolts have no packs.

[p209] Design data

[p210] 1. Detailing

[p211] Flange packs: the required thickness is (314.5 − 254.1)/2 = 30.2 mm, and 30 mm packs are provided ✓. Web packs of 2 mm match (12.0 − 8.6)/2 = 1.7 mm ✓.

[p212] Division plate: 25 mm thick. The upper flange's outer face is at 127.05 mm from the column axis, and the lower flange's inner face at 138.55 mm, an offset of 11.5 mm. Spreading at 45° through 25 mm, the load reaches 127.05 + 25 = 152.1 mm, which lies within the lower flange (138.55 to 157.25 mm) ✓. In plan, the plate (310 mm in the depth direction) extends over the lower flanges to ±155 mm and fits inside the cover plates ✓.

[p213] Bolt layout: e1 = 40 mm, rows 160 mm apart, the inner rows 50 mm from the division plate, e2 = 50 mm, gauge 150 mm. All are within Table 3.3 limits ✓.

[p214] 2. Net tension check

[p215] F_{f,Ed} = \frac{M_{y,Ed}}{h_s} - \frac{N_{Ed,G}}{2} = \frac{15}{0.2399} - \frac{825}{2} = 62.5 - 412.5 = -350.0\ \text{kN}

[p216] Both flanges stay in compression, so there is no net tension and the cover plates have no tension to carry.

[p217] 3. Compression by direct bearing

[p218] Maximum flange compression, total actions:

[p219] F_{f,c} = \frac{N_{Ed}}{2} + \frac{M_{y,Ed}}{h_s} = \frac{1767}{2} + 62.5 = 946.0\ \text{kN}, \qquad \sigma_{contact} = \frac{946.0 \times 10^3}{254.6(14.2)} = 261.7\ \text{N/mm}^2

[p220] Contact stress: 261.7 N/mm² ≤ 355 N/mm² (upper column) and ≤ 265 N/mm² (S275 division plate) ✓.

[p221] Whole section: NEd/A + My/Wel,y = 189.8 + 16.7 = 206.5 N/mm² ≤ 265 N/mm² ✓.

[p222] The lower column (A = 150 cm², fy = 345 N/mm²) has an ample bearing area.

[p223] 4. Minimum resistance for a full-contact bearing splice (BS EN 1993-1-8 6.2.7.1(14))

[p224] 0.25N_{Ed} = 0.25(1767) = 441.8\ \text{kN}\ \Rightarrow\ 220.9\ \text{kN per flange cover plate}

[p225] Upper-side bolts (4 per flange) through tp = 30 mm packs, with tp > d/3 = 6.7 mm (3.6.1(12)):

[p226] \beta_p = \frac{9d}{8d + 3t_p} = \frac{9(20)}{8(20) + 3(30)} = 0.72, \qquad F_{v,Rd} = \beta_p\frac{0.6f_{ub}A_s}{\gamma_{M2}} = 0.72\frac{0.6(800)(245)}{1.25} = 67.7\ \text{kN}

[p227] Bearing (Table 3.4, k1 = 2.5) exceeds 67.7 kN everywhere, so bolt shear governs.

[p228] Cover plate: Fb,Rd = 119.3 kN for the end row (αb = 40/66) and 196.8 kN for the inner row.

[p229] Upper flange (e1 = 50 mm): Fb,Rd = 202.2 kN.

[p230] F_{Rd} = 4(67.7) = 270.9\ \text{kN} \geq 220.9\ \text{kN} \quad (0.82)

[p231] The lower-side bolts give 4 × 94.1 = 376.3 kN, and the lower flange bearing is 266.3 kN per bolt.

[p232] Cover plate as a compression path. Its gross resistance is 250 × 12 × 275 = 825 kN. Buckling over the 125 mm between the inner bolt rows (50 + 25 + 50), with curve c (solid section, Table 6.2):

[p233] \bar{\lambda} = \frac{125\sqrt{12}/12}{86.8} = 0.416, \quad \chi = 0.889, \quad N_{b,Rd} = 0.889(825) = 733\ \text{kN} \geq 220.9\ \text{kN} \quad (0.30)

[p234] 5. Shear

[p235] VEd = 8 kN is resisted by friction across the bearing surfaces, as specified. The permanent compression alone (825 kN) provides far more friction than needed, so no bolt shear check is required.

[p236] Conclusions

[p237] The bearing splice is adequate. The compression and the small moment pass by direct bearing, and the cover plates and packed bolts meet the 25% robustness requirement. Note that the contact stress on the S275 division plate is close to its yield strength. Any increase in load would make S355 the sensible grade for that plate.

[p238] C026 — Bearing column splice with net tension, My = 110 kNm (ACC_24)

[p239] Result. The splice is adequate. The net tension in the tension-side flange is 78.5 kN. It is carried by the packed upper bolt group (270.9 kN, 0.29) and the cover plate (825 kN, 0.10). The governing check is the 25% compression-transfer rule: 203.8 kN vs 270.9 kN (0.75). The compression flange bears with a contact stress of 352 N/mm²; this is acceptable for confined full-contact bearing but exceeds the nominal fy of the S275 division plate (see 4).

[p240] Verification route (SCI P358 bearing splice with net tension)

[p241] Net tension in the flange from the moment and the permanent compression.

[p242] Tension path: packed upper bolt group (shear with βp, bearing on cover plate and flange), cover plate gross and net section, lower bolt group.

[p243] 25% compression-transfer requirement (BS EN 1993-1-8 6.2.7.1(14)).

[p244] Compression flange in direct bearing through the division plate.

[p245] Shear: friction across the bearing surfaces (as specified).

[p246] Engineering interpretation

[p247] Splice details, materials and bolt layout are as C025: 254×254×73 over 305×305×118 UKC, S355; S275 fittings; M20 8.8 bolts; 30 mm flange packs; 25 mm division plate.

[p248] Flange forces use hs = h − tf = 239.9 mm of the upper column. This is where the tension must leave the upper flange through the packed bolts. Using the overall depth h = 254.1 mm instead would give 52.9 kN tension; 78.5 kN is the conservative value.

[p249] Uplift is checked with the permanent compression NEd,G = 760 kN (least favourable). Compression and the 25% rule use NEd = 1630 kN.

[p250] The compression flange transmits its force by bearing. The tension flange relies on the cover plate. The web cleats only locate the division plate.

[p251] 1. Net tension in the flange

[p252] F_{t,Ed} = \frac{M_{y,Ed}}{h_s} - \frac{N_{Ed,G}}{2} = \frac{110}{0.2399} - \frac{760}{2} = 458.5 - 380.0 = 78.5\ \text{kN (tension)}

[p253] 2. Tension path through the cover plate

[p254] Upper bolts (4 per flange), 30 mm packs (3.6.1(12)): βp = 9(20)/(8 × 20 + 3 × 30) = 0.72.

[p255] F_{v,Rd} = 0.72\frac{0.6(800)(245)}{1.25} = 67.7\ \text{kN per bolt}

[p256] Bearing (Table 3.4, tension direction, k1 = 2.5 since e2 = 50 mm and p2 = 150 mm):

[p257] Cover plate, top row, e1 = 40 mm: αb = 40/66 = 0.606, so Fb,Rd = 2.5(0.606)(410)(20)(12)/1.25 = 119.3 kN. Second row (p1 = 160 mm, αb = 1.0): 196.8 kN.

[p258] Upper flange: the tension pulls the flange upward, so the bolts bear towards the column end, e1 = 50 mm, αb = 0.758. Fb,Rd = 2.5(0.758)(470)(20)(14.2)/1.25 = 202.2 kN.

[p259] Every Fb,Rd exceeds 67.7 kN, so:

[p260] F_{Rd,upper} = 4(67.7) = 270.9\ \text{kN} \geq 78.5\ \text{kN} \quad (0.29)

[p261] Lower bolts (no packs): 4 × 94.1 = 376.3 kN. Lower flange bearing (e1 = 50 mm, tf = 18.7 mm) is 266.3 kN per bolt (0.21).

[p262] Cover plate in tension (BS EN 1993-1-1 6.2.3; γM2 = 1.1 from the UK NA):

[p263] N_{pl,Rd} = \frac{250(12)(275)}{1.0} = 825\ \text{kN}, \qquad N_{u,Rd} = \frac{0.9(250 - 2 \times 22)(12)(410)}{1.1} = 829.2\ \text{kN} \Rightarrow N_{t,Rd} = 825\ \text{kN} \geq 78.5\ \text{kN} \quad (0.10)

[p264] 3. 25% compression-transfer requirement (6.2.7.1(14))

[p265] 0.25N_{Ed} = 0.25(1630) = 407.5\ \text{kN} \Rightarrow 203.8\ \text{kN per flange} \leq 270.9\ \text{kN} \quad (0.75)

[p266] Cover plate buckling over 125 mm (as C025): Nb,Rd = 733 kN ≥ 203.8 kN.

[p267] 4. Compression flange in direct bearing

[p268] F_{f,c} = \frac{N_{Ed}}{2} + \frac{M_{y,Ed}}{h_s} = 815.0 + 458.5 = 1273.5\ \text{kN}, \qquad \sigma_{contact} = \frac{1273.5 \times 10^3}{254.6(14.2)} = 352\ \text{N/mm}^2 \leq f_{y,upper} = 355\ \text{N/mm}^2

[p269] The whole-section stress NEd/A + My/Wel,y = 175.1 + 122.5 = 297.6 N/mm² is also within the upper column's strength.

[p270] On the S275 division plate (fy = 265 N/mm²), 352 N/mm² is a confined contact stress. BS EN 1993-1-8 sets no fy limit for full-contact bearing, and the 45° dispersion reduces the stress to 1273.5 × 10³/[254.6 × (14.2 + 25)] = 128 N/mm² at mid-thickness. The dispersion reaches the lower flange (as C025). If the design office limits contact stresses to fy, specify the division plate in S355.

[p271] 5. Shear

[p272] VEd = 60 kN is taken by friction across the bearing surfaces (as specified). The coexisting compression is at least 760 kN, so no separate check is made.

[p273] Conclusions

[p274] The bearing splice is adequate for the net tension and meets the 25% rule. Compression bearing is at the strength of the upper column flange. The contact stress on the S275 division plate is the one point needing engineering judgement; an S355 division plate removes it.

[p275] C027 — Non-bearing column splice, 254×254×73 UKC to 305×305×118 UKC, M24 8.8 (ACC_26)

[p276] Result. The splice is adequate for the specified forces. The governing check is the packed upper flange bolt group: 428.3 kN vs 830.6 kN (0.52). The flange cover plate in compression across the gap gives 0.57, and the web splice 0.35. The 400 kN tying requirement uses at most 0.20 of the relevant resistances.

[p277] Verification route (SCI P358 non-bearing splice)

[p278] Force sharing: axial force divided between flanges and web in proportion to their areas; moment taken by the flanges.

[p279] Net tension check (permanent compression with the moment).

[p280] Flange splice: bolt group with packing reduction and long-joint check (BS EN 1993-1-8 3.6.1(12), 3.8, Table 3.4); cover plate in compression including buckling across the gap (BS EN 1993-1-1 6.3.1).

[p281] Web splice: double-shear bolt group and web cover plates (compression and shear).

[p282] Structural integrity: tension resistance for the floor load below the splice, NEd,u = 400 kN (fu, γMu = 1.1).

[p283] Engineering interpretation

[p284] The column ends are separated by a 10 mm gap, so no force passes by bearing and all forces go through the cover plates and bolts.

[p285] Ordinary (non-preloaded) bolts are acceptable because slip is acceptable (as specified). Category A bearing-type design applies.

[p286] Force sharing uses the upper column: Af = b·tf = 254.6 × 14.2 = 3615 mm² per flange; Aw = A − 2Af = 9310 − 7231 = 2079 mm²; hs = h − tf = 239.9 mm.

[p287] NEd,u = 400 kN is the largest design vertical load from one floor below the splice. The splice must resist it as a tie for structural integrity.

[p288] Bearing of the bolts is taken in the direction of the force. In compression, every bolt has another bolt or the continuous column behind it, so αb = p1/(3d0) − ¼. In tension (tying), the end bolts are 50 mm from the cover-plate end or column end.

[p289] BS EN 1993-1-8 6.2.7.1(13) also sets minimum forces for non-bearing splices (25% of the weaker section's Mpl about each axis, and 2.5% of Npl as shear). These are not among the specified design forces and are not applied here. For reference, the major-axis minimum (0.25 × 352.2 = 88.0 kNm) would raise the packed flange bolt group to 0.88 and the cover-plate buckling check to 0.97.

[p290] Design data

[p291] 1. Force sharing

[p292] F_{f,Ed} = N_{Ed}\frac{A_f}{A} + \frac{M_{y,Ed}}{h_s} = 942(0.388) + \frac{15}{0.2399} = 365.8 + 62.5 = 428.3\ \text{kN (compression, per flange)}

[p294] F_{w,Ed} = N_{Ed}\frac{A_w}{A} = 942(0.223) = 210.4\ \text{kN (compression)}, \qquad V_{Ed} = 8\ \text{kN}

[p295] Net tension check: NEd,G·Af/A − My/hs = 825(0.388) − 62.5 = 257.8 kN. This is still compression, so no flange carries tension.

[p296] 2. Flange splice

[p297] Bolt shear (Table 3.4, threads in the shear plane) with the packing factor for tp = 30 mm > d/3 = 8 mm (3.6.1(12)):

[p298] F_{v,Rd} = \frac{0.6(800)(353)}{1.25} = 135.6\ \text{kN}, \qquad \beta_p = \frac{9d}{8d + 3t_p} = \frac{9(24)}{8(24) + 3(30)} = 0.766 \Rightarrow 103.8\ \text{kN per upper bolt}

[p299] Long joint: Lj = 3 × 80 = 240 mm ≤ 15d = 360 mm, so βLf = 1.0 (3.8).

[p300] Bearing (compression, αb = 80/78 − ¼ = 0.776; k1 = 2.5 since e2 = 50 mm and p2 = 150 mm):

[p301] Cover plate (12 mm): Fb,Rd = 2.5(0.776)(410)(24)(12)/1.25 = 183.2 kN.

[p302] Upper flange (14.2 mm): 248.5 kN.

[p303] Lower flange (18.7 mm): 327.2 kN.

[p304] All exceed the shear values, so bolt shear governs:

[p305] F_{Rd,upper} = 8(103.8) = 830.6\ \text{kN} \geq 428.3\ \text{kN} \quad (0.52), \qquad F_{Rd,lower} = 8(135.6) = 1084\ \text{kN} \quad (0.39)

[p306] Cover plate in compression. Npl = 250 × 12 × 275 = 825 kN. Across the gap, the free length between the bolt rows either side of the splice is 50 + 10 + 50 = 110 mm, taken with k = 1.0 (curve c, solid section):

[p307] \bar{\lambda} = \frac{110\sqrt{12}/12}{86.8} = 0.366, \quad \Phi = 0.608, \quad \chi = 0.915, \quad N_{b,Rd} = 0.915(825) = 755.1\ \text{kN} \geq 428.3\ \text{kN} \quad (0.57)

[p308] 3. Web splice

[p309] The resultant on the upper web bolt group is √(210.4² + 8²) = 210.5 kN, or 52.6 kN per bolt. Each bolt has two shear planes: 2 × 135.6 = 271.1 kN. The 2 mm packs are ≤ d/3, so βp = 1.0.

[p310] Bearing on the upper web (tw = 8.6 mm, fu = 470 N/mm², k1 = min(1.4 × 80/26 − 1.7; 2.5) = 2.5, αb = 0.776):

[p311] F_{b,Rd} = \frac{2.5(0.776)(470)(24)(8.6)}{1.25} = 150.5\ \text{kN} \Rightarrow F_{Rd} = 4(150.5) = 602.0\ \text{kN} \geq 210.5\ \text{kN} \quad (0.35)

[p312] Bearing on the two 8 mm cover plates is 244.2 kN per bolt, and on the lower web 210.0 kN per bolt. Neither governs.

[p313] Web cover plates in compression: 2 × 150 × 8 × 275 = 660 kN. Over 110 mm, λ̄ = 0.549, so χ = 0.815 and Nb,Rd = 538 kN ≥ 210.4 kN (0.39).

[p314] 4. Structural integrity (tie force 400 kN, fu/γMu)

[p315] Share by area: 400(0.388) = 155.3 kN per flange and 400(0.223) = 89.3 kN in the web.

[p316] Flange, upper bolts (packed): 8 × 0.766 × 0.6(800)(353)/1.1 = 943.9 kN ≥ 155.3 kN (0.16).

[p317] Flange, bearing at the 50 mm end distances: cover plate 172.0 kN per bolt and flange 233.4 kN per bolt, both above the 118.0 kN shear value.

[p318] Flange, cover plate net section: 0.9(12)(250 − 52)(410)/1.1 = 797.0 kN (0.19).

[p319] Web: bolts 4 × 2 × 154.0 = 1232 kN; bearing on the web (e1 = 50 mm) 565.3 kN; cover plates net section 526.0 kN ≥ 89.3 kN (0.17).

[p320] Conclusions

[p321] The non-bearing splice is adequate for the specified forces and the 400 kN tie. The cover-plate compression across the 10 mm gap is the most utilised element (0.57). If the BS EN 1993-1-8 6.2.7.1(13) minimum splice moments were imposed, the splice would need a separate check: the major-axis minimum alone gives 0.97 on cover-plate buckling.

[p322] C028 — Bolted end-plate tension splice, 200×100×8.0 RHS, 6 × M24 8.8, NEd = 800 kN (ACC_24)

[p323] Result. The splice is adequate. Each bolt line acts as an equivalent T-stub. Mode 2 (bolt failure with plate yielding) governs at 562.8 kN per side, so the splice resists 1125.5 kN ≥ 800 kN (utilisation 0.71). The welds (0.60) and the RHS member (0.50) have more reserve.

[p324] Verification route

[p325] Member: tension resistance of the RHS (BS EN 1993-1-1 6.2.3).

[p326] End plate and bolts in tension: two equivalent T-stubs, one per bolt line along the 200 mm faces. Uses BS EN 1993-1-8 6.2.4 and Table 6.2 (modes 1–3), with effective lengths for a 3-bolt group from Table 6.6 patterns and m, n per Figure 6.2.

[p327] Bolts: tension resistance and punching shear of the end plate (Table 3.4).

[p328] RHS-to-end-plate fillet weld: directional method (4.5.3.2) under tension perpendicular to the weld.

[p329] BS EN 1993-1-8 has no specific rules for hollow-section end-plate splices. The T-stub idealisation used here is the standard route for RHS flange plates bolted on two sides, and is the same model used in hollow-section guidance.

[p330] Engineering interpretation

[p331] The 800 kN tension is axial, so the two bolt lines share it equally: 400 kN per T-stub.

[p332] The "web" of each T-stub is the 200 mm RHS face. Its "flange" is the end plate strip outboard of that face over the full plate height hp = 280 mm.

[p333] The RHS short faces also stiffen the plate near the end bolts. This is ignored, which is conservative.

[p334] No washer information is given, so mode 1 uses the conservative method 1 expression (4Mpl/m). Method 2 is shown for information.

[p335] The two end plates are identical. Checking one plate covers both.

[p336] Design data

[p337] 1. Member tension (BS EN 1993-1-1 6.2.3)

[p338] N_{pl,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{4480(355)}{1.0} = 1590\ \text{kN} \geq 800\ \text{kN} \quad (0.50)

[p339] The RHS has no holes, so net-section fracture does not apply.

[p340] 2. End plate and bolts: equivalent T-stub per bolt line

[p341] m = e_1 - 0.8s = 55 - 0.8(12) = 45.4\ \text{mm}, \qquad n = \min(e_2;\ 1.25m) = \min(50;\ 56.8) = 50\ \text{mm}

[p342] Effective lengths for 3 bolts at p = 90 mm, with end rows e3 = 50 mm from the plate edges:

[p343] So Σleff,1 = Σleff,2 = 280 mm (the plate height).

[p344] M_{pl,1,Rd} = M_{pl,2,Rd} = \frac{0.25\,\Sigma\ell_{eff}\,t_p^2 f_y}{\gamma_{M0}} = \frac{0.25(280)(25^2)(265)}{1.0} = 11.59\ \text{kNm}

[p346] F_{t,Rd} = \frac{k_2f_{ub}A_s}{\gamma_{M2}} = \frac{0.9(800)(353)}{1.25} = 203.3\ \text{kN}, \qquad \Sigma F_{t,Rd} = 3(203.3) = 610.0\ \text{kN per bolt line}

[p348] F_{T,1,Rd} = \frac{4M_{pl,1,Rd}}{m} = \frac{4(11.59 \times 10^6)}{45.4} = 1021.5\ \text{kN}

[p349] For information, method 2 with ew = 39.55/4 = 9.89 mm gives 1225.6 kN.

[p350] F_{T,2,Rd} = \frac{2M_{pl,2,Rd} + n\Sigma F_{t,Rd}}{m + n} = \frac{2(11.59 \times 10^6) + 50(610.0 \times 10^3)}{45.4 + 50} = 562.8\ \text{kN}, \qquad F_{T,3,Rd} = 610.0\ \text{kN}

[p351] Per T-stub, FT,Rd = min(1021.5; 562.8; 610.0) = 562.8 kN (mode 2).

[p352] N_{j,Rd} = 2F_{T,Rd} = 2(562.8) = 1125.5\ \text{kN} \geq N_{Ed} = 800\ \text{kN} \quad (0.71)

[p353] 3. Punching shear of the end plate by the bolts (Table 3.4)

[p354] With dm = (36 + 39.55)/2 = 37.8 mm, the mean of the M24 nut across flats and across points:

[p355] B_{p,Rd} = \frac{0.6\pi d_m t_p f_u}{\gamma_{M2}} = \frac{0.6\pi(37.8)(25)(410)}{1.25} = 583.9\ \text{kN} \geq F_{t,Rd} = 203.3\ \text{kN}

[p356] Punching cannot govern.

[p357] 4. RHS-to-end-plate weld

[p358] The perimeter along the weld uses the outer corner radius ro = 1.5t = 12 mm: Lw = 2(200 + 100) − (8 − 2π)(12) = 579.4 mm. The weld is loaded in tension normal to its axis, so on the throat σ⊥ = τ⊥ = F/(√2·a·Lw). fu = 410 N/mm² is that of the weaker part joined (4.5.3.2(6)).

[p359] F_{w,Rd} = \frac{aL_wf_u}{\sqrt{2}\beta_w\gamma_{M2}} = \frac{8.4(579.4)(410)}{\sqrt{2}(0.85)(1.25)} = 1328\ \text{kN} \geq 800\ \text{kN} \quad (0.60)

[p361] \sigma_\perp = \frac{800 \times 10^3}{\sqrt{2}(8.4)(579.4)} = 116.2\ \text{N/mm}^2 \leq \frac{0.9f_u}{\gamma_{M2}} = 295.2\ \text{N/mm}^2

[p362] The simplified method (4.5.3.3) gives 1084 kN, which is also adequate.

[p363] Conclusions

[p364] The RHS end-plate splice is adequate. Mode 2 governs: the bolts reach their tension resistance after prying forces develop in the 25 mm plate. The joint therefore has 29% reserve against bolt fracture.

[p365] C029 — Bolted circular flange splice, 273×6.3 CHS, 8 × M24 8.8, NEd = 750 kN (ACC_24)

[p366] Result. The splice is adequate. The governing check is the flange plate thickness: tf = 20 mm against 17.1 mm required, i.e. plate resistance 1031 kN (utilisation 0.73). The bolt group, including prying, gives 1092 kN (0.69). An independent T-stub sector check gives 1328 kN (0.57).

[p367] Verification route

[p368] Member: CHS tension resistance (BS EN 1993-1-1 6.2.3).

[p369] Circular flange plate and bolts. BS EN 1993-1-8 has no rule for circular flanges, so the axisymmetric yield-line/prying model for CHS bolted flange joints is used (CIDECT Design Guide 1, the recognised supporting guidance). It gives the minimum flange thickness and the required number of bolts.

[p370] Independent cross-check: each bolt sector treated as an equivalent T-stub (BS EN 1993-1-8 6.2.4, Table 6.2).

[p371] Punching shear of the flange (Table 3.4) and the CHS-to-flange fillet weld (4.5.3.2).

[p372] Engineering interpretation

[p373] The 750 kN axial tension is shared equally by the 8 bolts on a 380 mm bolt circle; the bolts are 149 mm apart around the circle.

[p374] e1 = 53.5 mm (CHS face to bolt centre) = 2.2d and e2 = 50 mm (bolt centre to flange edge) = 2.1d. Both lie in the range the circular-flange model assumes (about 1.5–2d), so it applies.

[p375] Prying develops at the flange edge. The bolt check includes it.

[p376] In the sector cross-check, the effective length per bolt is conservatively taken as the CHS face perimeter divided by the number of bolts: πd0/8.

[p377] Design data

[p378] 1. Member tension

[p379] N_{pl,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{5279(355)}{1.0} = 1874\ \text{kN} \geq 750\ \text{kN} \quad (0.40)

[p380] 2. Circular flange plate and bolts

[p381] Geometry:

[p382] r_1 = \frac{d_0}{2} + 2e_1 = 136.5 + 107 = 243.5\ \text{mm}, \quad r_2 = \frac{d_0}{2} + e_1 = 190.0\ \text{mm}, \quad r_3 = \frac{d_0 - t_0}{2} = 133.35\ \text{mm}

[p384] k_1 = \ln\frac{r_2}{r_3} = \ln\frac{190.0}{133.35} = 0.3540, \quad k_3 = k_1 + 2 = 2.3540, \quad f_3 = \frac{k_3 + \sqrt{k_3^2 - 4k_1}}{2k_1} = \frac{2.3540 + 2.0311}{0.7081} = 6.193

[p385] Flange plate (yield-line mechanism):

[p386] t_{f,min} = \sqrt{\frac{2N_{Ed}\gamma_{M0}}{f_{y,p}\pi f_3}} = \sqrt{\frac{2(750 \times 10^3)}{265\pi(6.193)}} = 17.1\ \text{mm} \leq 20\ \text{mm}

[p387] Equivalently, the plate resistance is N_Rd = tf²·fy,p·π·f3/2 = 20²(265)π(6.193)/2 = 1031 kN ≥ 750 kN (0.73).

[p388] Bolts, including prying:

[p389] n \geq \frac{N_{Ed}}{F_{t,Rd}}\left[1 - \frac{1}{f_3} + \frac{1}{f_3\ln(r_1/r_2)}\right] = \frac{750}{203.3}\left[1 - 0.161 + \frac{1}{6.193(0.2481)}\right] = 3.689(1.489) = 5.49 \leq 8

[p390] Equivalently, the bolt group resists 8(203.3)/1.489 = 1092 kN ≥ 750 kN (0.69). This expression is calibrated for the minimum plate thickness, so it is conservative for the thicker 20 mm plate, where prying is lower.

[p391] 3. Cross-check: equivalent T-stub per bolt sector

[p392] m = e1 − 0.8s = 53.5 − 8 = 45.5 mm; n = min(e2; 1.25m) = 50 mm.

[p393] leff = πd0/8 = 107.2 mm.

[p394] Mpl,Rd = 0.25(107.2)(20²)(265) = 2.841 kNm.

[p395] F_{T,1} = \frac{4M_{pl}}{m} = 249.8\ \text{kN}, \quad F_{T,2} = \frac{2M_{pl} + nF_{t,Rd}}{m + n} = \frac{2(2.841 \times 10^6) + 50(203.3 \times 10^3)}{95.5} = 165.9\ \text{kN}, \quad F_{T,3} = 203.3\ \text{kN}

[p396] The whole flange resists 8 × 165.9 = 1328 kN ≥ 750 kN (0.57, mode 2). This confirms the result above.

[p397] 4. Punching shear and weld

[p398] Punching (Table 3.4), with dm = 37.8 mm for M24: Bp,Rd = 0.6π(37.8)(20)(410)/1.25 = 467.1 kN ≥ Ft,Rd = 203.3 kN.

[p399] Weld around the CHS: Lw = πd0 = 857.7 mm. It is loaded in tension normal to its axis (directional method, 4.5.3.2):

[p400] F_{w,Rd} = \frac{aL_wf_u}{\sqrt{2}\beta_w\gamma_{M2}} = \frac{7.0(857.7)(410)}{\sqrt{2}(0.85)(1.25)} = 1638\ \text{kN} \geq 750\ \text{kN} \quad (0.46)

[p401] The throat stress σ⊥ = 88.3 N/mm² ≤ 0.9fu/γM2 = 295.2 N/mm². The simplified method gives 1338 kN.

[p402] Conclusions

[p403] The CHS flange splice is adequate. The 20 mm flange plate is the critical element, with 15% spare thickness; the eight M24 bolts have about 30% reserve even allowing for prying.

[p404] C030 — Column base, 305×305×137 UKC on 600×600×50 plate, NEd = 4300 kN, VEd = 100 kN (ACC_24)

[p405] Result. The base is adequate. By the effective-area method the compression resistance is 4660 kN ≥ 4300 kN (utilisation 0.92). Equivalently, the required plate thickness is 46.5 mm ≤ 50 mm. Shear is resisted by friction (860 kN) or by the web welds (221.6 kN).

[p406] Verification route (SCI P358 column base; BS EN 1993-1-8 6.2.5, 6.2.6.9, 6.2.2)

[p407] Design bearing strength of the joint fjd. It uses the given α = 1.5 and βj = 2/3, with fcd per BS EN 1992-1-1 and the UK NA.

[p408] Additional bearing width c from the plate thickness (Eq. (6.5)), then the effective area around the H-shaped footprint, checked for overlap and plate edges.

[p409] Compression resistance NRd = Aeff·fjd. Cross-check by solving for the required c and the required plate thickness.

[p410] Shear transfer: friction between base plate and grout (6.2.2(6)), and the column-to-plate web welds.

[p411] Welds and holding-down bolts: compression passes by direct bearing, so the welds carry only shear and location. The HD bolts are nominal (no tension).

[p412] Engineering interpretation

[p413] The axial force is concentric with no moment, so the whole effective area is in uniform bearing.

[p414] The column end and base plate are in direct bearing (as specified), so the welds do not carry the compression.

[p415] βj = 2/3 assumes the grout is at least 0.2fck and no thicker than 0.2 × the smaller plate width (6.2.5(7)).

[p416] α = 1.5 is taken as given for the concentration factor √(Ac1/Ac0), which implies an adequately sized foundation.

[p417] VEd = 100 kN coexists with NEd = 4300 kN in the same combination, so friction can be relied on.

[p418] Design data

[p419] 1. Design bearing strength

[p420] f_{cd} = \frac{\alpha_{cc}f_{ck}}{\gamma_c} = \frac{0.85(30)}{1.5} = 17.0\ \text{N/mm}^2, \qquad f_{jd} = \beta_j\,\alpha\,f_{cd} = \frac{2}{3}(1.5)(17.0) = 17.0\ \text{N/mm}^2

[p421] 2. Additional bearing width (BS EN 1993-1-8 Eq. (6.5))

[p422] c = t\sqrt{\frac{f_y}{3f_{jd}\gamma_{M0}}} = 50\sqrt{\frac{255}{3(17.0)(1.0)}} = 50\sqrt{5.0} = 111.8\ \text{mm}

[p423] Checks on the extended footprint:

[p424] Overlap between the flanges: 2c = 223.6 mm < h − 2tf = 277.1 mm, so the flange zones do not merge and a web zone joins them.

[p425] Plate edges: the zone extends to h/2 + c = 272.1 mm and b/2 + c = 266.4 mm from the centre, both within 300 mm. The plate is large enough.

[p426] 3. Effective area and compression resistance

[p427] N_{Rd} = A_{eff}f_{jd} = 274\,102(17.0) = 4660\ \text{kN} \geq N_{Ed} = 4300\ \text{kN} \quad (0.92)

[p428] Cross-check on the required thickness. The c needed for 4300 kN is found from Aeff(c) = 4300 × 10³/17.0 = 252 941 mm², which gives c = 104.0 mm. Then:

[p429] t_{req} = c\sqrt{\frac{3f_{jd}\gamma_{M0}}{f_y}} = 104.0\sqrt{\frac{3(17.0)}{255}} = 46.5\ \text{mm} \leq 50\ \text{mm}

[p430] The column itself (Npl = 17 400 × 345 = 6003 kN, fy = 345 N/mm² since tf > 16 mm) is not critical.

[p431] 4. Shear transfer (VEd = 100 kN)

[p432] Base plate to grout, by friction (6.2.2(6), Cf,d = 0.2 for sand–cement mortar):

[p433] F_{f,Rd} = C_{f,d}N_{c,Ed} = 0.2(4300) = 860\ \text{kN} \geq 100\ \text{kN} \quad (0.12)

[p434] The HD bolts are therefore not needed for shear.

[p435] Column to base plate, by the web welds (2 × 100 mm nominal, leff = 100 − 2a = 88.8 mm each; simplified method 4.5.3.3, fu of the weaker part = 410 N/mm²):

[p436] F_{w,Rd} = 2\ell_{eff}\,a\,\frac{f_u}{\sqrt{3}\beta_w\gamma_{M2}} = 2(88.8)(5.6)\frac{410}{\sqrt{3}(0.85)(1.25)} = 221.6\ \text{kN} \geq 100\ \text{kN} \quad (0.45)

[p437] The flange welds are nominal: they hold the column in position and add shear capacity in the other direction.

[p438] Conclusions

[p439] The 600 × 600 × 50 S275 base plate is adequate for 4300 kN. Note that fy = 255 N/mm² applies at 50 mm thickness, which sets c; a plate of 40 mm or less would gain fy = 265 N/mm² but lose too much thickness. The HD bolts carry no design force and serve for erection and location only.


Table 1


Case | File | Joint | Governing component | Utilisation | Verdict

C019 | ACC_26 | Full-depth end plate, 406×178×74 UKB to 305×305×137 UKC web, VEd = 400 kN | Beam web welds 658.7 kN (beam shear 664.4 kN) | 0.61 | OK

C020 | ACC_26 | Same joint, tying 350 kN | Column web yield lines 445.3 kN | 0.79 | OK

C022 | ACC_24 | Fin plate to column web, tying 175 kN | Column web yield lines 391.3 kN | 0.45 | OK

C024 | ACC_24 | Two fin plates to 244.5×12.5 CHS, shear 200/300 kN and tying | Right tie: CHS wall 379.4 kN (worst shear check 0.70) | 0.79 | OK

C025 | ACC_24 | Bearing splice, 254 UKC 73 on 305 UKC 118, no net tension | 25% rule on packed bolts: 220.9/270.9 kN | 0.82 | OK

C026 | ACC_24 | Same splice, My = 110 kNm, net tension 78.5 kN | 25% rule: 203.8/270.9 kN; net tension 0.29 | 0.75 | OK (see bearing note)

C027 | ACC_26 | Non-bearing splice, M24 8.8, 10 mm gap | Flange cover plate compression across gap: 428.3/755.1 kN | 0.57 | OK

C028 | ACC_24 | 200×100×8 RHS end-plate splice, 6 × M24, 800 kN | T-stub mode 2: 1125.5 kN | 0.71 | OK

C029 | ACC_24 | 273×6.3 CHS flange splice, 8 × M24, 750 kN | Flange plate: 1031 kN (tf,min = 17.1 mm) | 0.73 | OK

C030 | ACC_24 | 305×305×137 UKC base, 600×600×50 plate, 4300 kN | Effective-area bearing: 4660 kN | 0.92 | OK


Table 2


Item | Value | Source

Beam 406×178×74 UKB, S275 | h = 412.8, b = 179.5, tw = 9.5, tf = 16.0, r = 10.2, d = 360.4 mm; A = 94.5 cm² | SCI P363

Column 305×305×137 UKC, S275 | tw,c = 13.8 mm, d = 246.7 mm | SCI P363

End plate 150 × 10 × 412.8, S275 | fy,p = 275, fu,p = 410 N/mm² | BS EN 10025-2 Table 7

Bolts | 8 × M20 8.8: 4 rows at p1 = 70 mm, 2 lines at 90 mm, e2 = 30 mm; fub = 800 N/mm², As = 245 mm², d0 = 22 mm | BS EN 1993-1-8 Table 3.1

Welds | 6 mm leg fillets, a = 4.2 mm; βw = 0.85 | BS EN 1993-1-8 Table 4.1

Partial factors | γM0 = 1.0, γM2 = 1.25 | UK NA to BS EN 1993-1-1 and -1-8


Table 3


Plate | k1 | αb | Fb,Rd (kN)

End plate, top row (e1 = 90 mm) | 2.8(30)/22 − 1.7 = 2.12 | min(90/66; 800/410; 1) = 1.00 | 138.9

End plate, other rows (p1 = 70 mm) | 2.12 | 70/66 − 0.25 = 0.81 | 112.6

Column web, tw = 13.8 mm (p2 = 90 mm) | min(1.4(90)/22 − 1.7; 2.5) = 2.5 | 0.81 | 183.5


Table 4


Check | Resistance (kN) | VEd (kN) | Utilisation

Beam web welds | 658.7 | 400 | 0.61

Beam shear at the end | 664.4 | 400 | 0.60

Bolt group (bolt shear governs) | 752.6 | 400 | 0.53

End plate shear (block tearing governs) | 770.4 | 400 | 0.52

Column web local shear | 1698 | 400 | 0.24


Table 5


Pattern | Top row (e1 = 90) | Two inner rows | Bottom row (e1 = 112.8) | Total Σleff (mm)

Group, non-circular: end rows min(2m + 0.625e + 0.5p; e1 + 0.5p), inner rows p | min(124.65; 125.0) | 70 + 70 | min(124.65; 147.8) | 389.3

Group, circular: end rows min(πm + p; 2e1 + p), inner rows 2p | 181.4 | 140 + 140 | 181.4 | 642.7

Rows individually | 179.3 | 179.3 + 179.3 | 179.3 | 717.2


Table 6


Component (tying) | Resistance (kN) | FEd (kN) | Utilisation

Column web (yield lines) | 445.3 | 350 | 0.79

End plate T-stub, mode 1 (method 2) | 510.7 | 350 | 0.69

End plate T-stub, mode 1 (method 1, check) | 409.3 | 350 | 0.86

End plate + bolts, mode 2 | 698.9 | 350 | 0.50

Bolts, mode 3 | 1283 | 350 | 0.27

Beam web in tension | 1276 | 350 | 0.27

Flange welds (full tie force) | 520.8 | 350 | 0.67


Table 7


Item | Value | Source

Beam 406×178×74 UKB, S275 | tw,b = 9.5 mm, h = 412.8 mm; fu = 410 N/mm² | SCI P363; BS EN 10025-2

Column 305×305×137 UKC, S275 | tw,c = 13.8 mm, d = 246.7 mm; fu = 410 N/mm² | SCI P363

Fin plate S275 | 100 × 10 × 290 mm; fy = 275, fu = 410 N/mm² | BS EN 10025-2

Bolts M20 8.8 | fub = 800 N/mm², As = 245 mm², d0 = 22 mm | BS EN 1993-1-8 Table 3.1

Welds | 8 mm leg fillets both sides, a = 5.6 mm, βw = 0.85 | BS EN 1993-1-8 Table 4.1

Partial factors | γMu = 1.1 (tying), γM0 = 1.0 | SCI P358; UK NA


Table 8


Component (tying) | Resistance (kN) | FEd (kN) | Utilisation

Column web (yield lines) | 391.3 | 175 | 0.45

Fin plate + bolts (bolt shear governs) | 427.6 | 175 | 0.41

Beam web + bolts (bolt shear governs) | 427.6 | 175 | 0.41

Fin plate block tearing / net section | 660.6 / 677.6 | 175 | 0.26

Beam web block tearing / net section | 597.4 / 643.7 | 175 | 0.29

Welds | 790.5 | 175 | 0.22


Table 9


Item | Left connection | Right connection

Beam (S275) | 406×178×74 UKB, tw = 9.5 mm, Av = 4184 mm² | 533×210×92 UKB, tw = 10.1 mm, Av = 5724 mm²

VEd = tying force | 200 kN | 300 kN

Fin plate (S275) | 100 × 10, hp = 290 mm | 160 × 10, hp = 360 mm

Bolts M20 8.8 | 1 line × 4, p1 = 70, e1 = 40 mm | 2 lines × 5, p1 = 70, p2 = 60, e1 = 40 mm

Bolt line to CHS face / free edge | 50 / 50 mm | 50 and 110 / 50 mm


Table 10


Joint / plate | k1, αb (vertical) | Fb,ver,Rd (kN) | k1, αb (horizontal) | Fb,hor,Rd (kN) | VRd (kN)

Left fin plate | 2.5; e1/3d0 = 0.606 | 99.4 | 2.5; 50/66 = 0.758 | 124.2 | 327.9

Left beam web | 2.5; p1/3d0 − ¼ = 0.811 | 126.3 | 2.5; 40/66 = 0.606 | 94.4 | 332.1

Right fin plate | 1.4(60)/22 − 1.7 = 2.12; 0.606 | 84.2 | 2.5; min(0.758; 60/66 − ¼ = 0.659) | 108.1 | 572.5

Right beam web | 2.12; 0.811 | 113.8 | 2.5; 0.606 | 100.4 | 667.4


Table 11


Joint | Gross (kN) | Net (kN) | Block: Ant / Anv (mm²) | Block (kN) | Governing

Left | 290(10)(275)/(1.27√3) = 362.5 | 2020(410)/(√3 × 1.25) = 382.5 | 10(50 − 11) = 390 / 10(290 − 40 − 3.5 × 22) = 1730 | 63.96 + 274.7 = 338.6 | 338.6

Right | 360(10)(275)/(1.27√3) = 450.1 | 2500(410)/(√3 × 1.25) = 473.4 | 10(60 + 50 − 33) = 770 / 10(360 − 40 − 4.5 × 22) = 2210 | 126.3 + 350.9 = 477.2 | 450.1


Table 12


Component | Left (FEd = 200 kN) | Right (FEd = 300 kN)

Bearing per bolt, fin plate | αb = 50/66: 141.2 kN | outer 141.2, inner (αb = 0.659) 122.8 kN

Bearing per bolt, beam web | αb = 40/66: 107.3 kN | first line 114.1, second line 124.1 kN

Bolt group (bolt shear governs, all Fb > Fv) | 4 × 106.9 = 427.6 kN | 10 × 106.9 = 1069 kN

Fin plate net section, 0.9Anet fu/γMu | 677.6 kN | 0.9(2500)(410)/1.1 = 838.6 kN

Fin plate block tearing, fuAnt/γMu + fyAnv/√3 | Ant = 1440, Anv = 780 mm²: 660.6 kN | Ant = 1920, Anv = 2 × 10 × 77 = 1540 mm²: 960.1 kN

Beam web net section (over hp) | 643.7 kN | 0.9(10.1)(250)(410)/1.1 = 847.0 kN

Beam web block tearing | Ant = 1368, Anv = 551 mm²: 597.4 kN | Ant = 1939, Anv = 1353 mm²: 937.7 kN

Welds, 2(hp − 2a)a fu/(√3βwγMu) | 790.5 kN | 989.0 kN

CHS wall, Table 7.2 longitudinal plate | 359.6 kN | 379.4 kN


Table 13


Case | Governing component | Resistance (kN) | Action (kN) | Utilisation

Left, shear | Bolt group (eccentric) | 285.7 | 200 | 0.70

Right, shear | Fin plate gross shear | 450.1 | 300 | 0.67

Left, tying | CHS wall (Table 7.2) | 359.6 | 200 | 0.56

Right, tying | CHS wall (Table 7.2) | 379.4 | 300 | 0.79


Table 14


Item | Value | Source

Upper column 254×254×73 UKC, S355 | h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm; A = 93.1 cm², Wel,y = 898 cm³; fy = 355, fu = 470 N/mm² | SCI P363; BS EN 10025-2

Lower column 305×305×118 UKC, S355 | h = 314.5, b = 307.4, tw = 12.0, tf = 18.7 mm; A = 150 cm² | SCI P363

Flange cover plates (S275) | 2 × 250 × 12 × 525 mm; fy = 275, fu = 410 N/mm² | Problem; BS EN 10025-2

Flange packs / division plate (S275) | 2 × 250 × 30 × 240 / 265 × 25 × 310 mm (fy = 265 for 25 mm) | Problem

Web cleats / packs | 4 × 90×90×8 × 150 long / 2 × 85 × 2 × 150 | Problem

Bolts | M20 8.8, d0 = 22 mm, As = 245 mm²; per flange 4 above and 4 below (2 rows × 2) | Problem; Table 3.1

Partial factors | γM0 = γM1 = 1.0, γM2 = 1.25 (bolts, bearing), 1.1 (net section) | UK NAs


Table 15


Check | Demand | Resistance | Utilisation

Net tension in flange | −350 kN (compression) | — | none

25% rule, upper bolt group (packed) | 220.9 kN | 270.9 kN | 0.82

25% rule, cover plate buckling | 220.9 kN | 733 kN | 0.30

Contact stress on division plate | 261.7 N/mm² | 265 N/mm² | 0.99

Division plate dispersion (45°) | reach 138.6 mm | 152.1 mm | OK


Table 16


Check | Demand | Resistance | Utilisation

Net tension: upper bolt group (packed) | 78.5 kN | 270.9 kN | 0.29

Net tension: cover plate | 78.5 kN | 825 kN | 0.10

Net tension: lower bolt group | 78.5 kN | 376.3 kN | 0.21

25% rule: upper bolt group | 203.8 kN | 270.9 kN | 0.75

Bearing, compression flange (upper column) | 352 N/mm² | 355 N/mm² | 0.99


Table 17


Item | Value | Source

Upper column 254×254×73 UKC, S355 | h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm; A = 9310 mm²; fu = 470 N/mm² | SCI P363

Lower column 305×305×118 UKC, S355 | tw = 12.0, tf = 18.7 mm | SCI P363

Flange cover plates / packs (S275) | 2 × 250 × 12 × 690 / 2 × 250 × 30 × 340; fy = 275, fu = 410 N/mm² | Problem

Web cover plates / packs (S275) | 2 × 150 × 8 × 350 / 2 × 150 × 2 × 170 | Problem

Flange bolts | 8 per column per flange (4 rows at 80 mm, 2 lines at 150 mm, e = 50 mm), M24 8.8: As = 353 mm², d0 = 26 mm | Problem; Table 3.1

Web bolts | 4 per column (2 rows at 80 mm, 2 lines at 80 mm), double shear | Problem

Partial factors | γM0 = γM1 = 1.0, γM2 = 1.25 (bolts) and 1.1 (net section), γMu = 1.1 | UK NAs; SCI P358


Table 18


Check | Demand | Resistance | Utilisation

Flange bolts, upper (packed, βp = 0.766) | 428.3 kN | 830.6 kN | 0.52

Flange cover plate, compression across gap | 428.3 kN | 755.1 kN | 0.57

Flange bolts, lower | 428.3 kN | 1084 kN | 0.39

Web bolts (bearing on upper web) | 210.5 kN | 602.0 kN | 0.35

Web cover plates, compression | 210.4 kN | 538 kN | 0.39

Tying, flange (net section) | 155.3 kN | 797.0 kN | 0.19


Table 19


Item | Value | Source

RHS 200×100×8.0, hot finished, S355 | A = 44.8 cm²; fy = 355 N/mm² (t ≤ 16 mm) | SCI P363; BS EN 10210-1

End plates S275, 280 × 310 × 25 | fy = 265 N/mm² (16 < t ≤ 40 mm), fu = 410 N/mm² | BS EN 10025-2 Table 7

Bolts | 6 × M24 8.8: 2 lines × 3 rows; fub = 800 N/mm², As = 353 mm² | BS EN 1993-1-8 Table 3.1

Geometry | e1 = 55 mm (RHS face to bolt line), e2 = 50 mm (bolt line to plate edge), e3 = 50 mm, p = 90 mm | Problem

Weld | 12 mm leg fillet, a = 8.4 mm, βw = 0.85 | Table 4.1

Partial factors | γM0 = 1.0, γM2 = 1.25 | UK NA to BS EN 1993-1-8


Table 20


Pattern | End row (each) | Inner row | Σleff (mm)

Group, non-circular: min(2m + 0.625e + 0.5p; e3 + 0.5p), inner p | min(167.1; 95.0) = 95.0 | 90 | 280

Group, circular: min(πm + p; 2e3 + p), inner 2p | min(232.6; 190) = 190 | 180 | 560

Individual rows | 172.1 | 244.1 | 588.2


Table 21


Check | Resistance (kN) | NEd (kN) | Utilisation

End plate + bolts, mode 2 (2 T-stubs) | 1125.5 | 800 | 0.71

Bolts alone, mode 3 | 1220.0 | 800 | 0.66

End plate, mode 1 (method 1) | 2043.0 | 800 | 0.39

Fillet weld (directional) | 1328 | 800 | 0.60

RHS in tension | 1590 | 800 | 0.50


Table 22


Item | Value | Source

CHS 273 × 6.3, S355 | d0 = 273 mm, t0 = 6.3 mm, A = 52.8 cm²; fy = 355 N/mm² | SCI P363

Flange plates S275, Ø480 × 20 | fy,p = 265 N/mm² (16 < t ≤ 40 mm), fu = 410 N/mm² | BS EN 10025-2 Table 7

Bolts | 8 × M24 8.8; Ft,Rd = 0.9(800)(353)/1.25 = 203.3 kN | BS EN 1993-1-8 Table 3.4

Weld | 10 mm leg fillet, a = 7.0 mm, βw = 0.85 | Table 4.1

Partial factors | γM0 = 1.0, γM2 = 1.25 | UK NAs


Table 23


Check | Resistance (kN) | NEd (kN) | Utilisation

Flange plate (tf,min = 17.1 ≤ 20 mm) | 1031 | 750 | 0.73

Bolts incl. prying (n,req = 5.5 ≤ 8) | 1092 | 750 | 0.69

T-stub sector cross-check | 1328 | 750 | 0.57

Weld (directional) | 1638 | 750 | 0.46

CHS in tension | 1874 | 750 | 0.40


Table 24


Item | Value | Source

Column 305×305×137 UKC, S355 | h = 320.5, b = 309.2, tw = 13.8, tf = 21.7 mm; A = 174 cm² | SCI P363

Base plate S275, 600 × 600 × 50 | fy = 255 N/mm² (40 < t ≤ 63 mm) | BS EN 10025-2 Table 7

Concrete | fck = 30 N/mm², γc = 1.5, αcc = 0.85 | BS EN 1992-1-1 + UK NA

Welds | 8 mm fillets (a = 5.6 mm), 100 mm nominal each side of the web; fu = 410 N/mm², βw = 0.85 | Problem; Table 4.1

HD bolts | 4 × M24 8.8 | Problem

Partial factors | γM0 = 1.0, γM2 = 1.25 | UK NAs


Table 25


Zone | Dimensions (mm) | Area (mm²)

Each flange zone | (b + 2c) × (tf + 2c) = 532.8 × 245.3 | 130 699

Web zone between them | (tw + 2c) × (h − 2tf − 2c) = 237.4 × 53.5 | 12 700

Total Aeff | 2 × 130 699 + 12 700 | 274 102


Table 26


Check | Demand | Resistance | Utilisation

Bearing on grout / concrete (effective area) | 4300 kN | 4660 kN | 0.92

Base plate thickness | 46.5 mm required | 50 mm provided | 0.93

Shear by friction | 100 kN | 860 kN | 0.12

Shear through web welds | 100 kN | 221.6 kN | 0.45