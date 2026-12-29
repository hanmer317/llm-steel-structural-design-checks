[p1] Eurocode design-check answers — Batch 3 (C031–C051)

[p2] Batch 3 of 5 — cases C031, C032, C033, C035, C038, C047, C048, C049, C050, C051. These cover column bases (I-section, RHS and CHS columns), column-web stiffening (compression stiffeners, Morris stiffener) and hot-finished hollow-section members (compression, bending, lateral–torsional buckling, combined actions). Cases are in case-number order, and each heading names its source file (ACC_24 or ACC_26).

[p3] Common basis (unless a case states otherwise):

[p4] Codes: BS EN 1993-1-1 and BS EN 1993-1-8 with UK National Annexes; BS EN 1993-1-5 for transverse forces; BS EN 1992-1-1 (UK NA: αcc = 0.85, γc = 1.5) for concrete bearing; BS EN 1990 + UK NA for combinations (6.10a/6.10b).

[p5] Supporting guidance: SCI P358 (column bases), SCI P398 (moment-joint stiffeners) and SCI P363 (tabulated “Blue Book” data for hot-finished hollow sections).

[p6] Partial factors (UK NA): γM0 = γM1 = 1.0; γM2 = 1.25 (welds, bolts).

[p7] Steel strengths: BS EN 10025-2 for plates and open sections; BS EN 10210-1 for hot-finished hollow sections. Thickness-dependent fy is applied.

[p8] Hollow-section properties are the SCI P363 / BS EN 10210-2 values. For hot-finished hollow sections the flat width for classification is c = b − 3t, and flexural buckling uses curve a (BS EN 1993-1-1 Table 6.2).

[p9] ✓ means satisfied; × means not satisfied.

[p11] C031 — Column base: 305 × 305 × 283 UKC on an 800 × 800 × 90 S275 base plate, NEd = 9000 kN (ACC_24)

[p12] Adopted route. SCI P358 column-base procedure, which applies BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, additional bearing width c and effective bearing area) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p13] Concentric compression only.

[p14] Column end and base plate in direct bearing, so the welds carry only the horizontal shear and locate the column.

[p15] α = 1.5 and βj = 2/3 are as specified, giving fjd = βj α fcd (BS EN 1993-1-8 6.2.5(7)).

[p16] The plate is S275 with tp = 90 mm (80 < t ≤ 100 mm), so fy = 235 N/mm² (BS EN 10025-2).

[p17] Column: 305 × 305 × 283 UKC, h = 365.3, b = 322.2, tw = 26.8, tf = 44.1 mm.

[p18] 2.1 Concrete bearing strength and required bearing area

[p21] 2.2 Effective bearing area

[p23] Here 2c = 386.4 mm > h − 2tf = 277.1 mm. The bearing zones of the two flanges therefore overlap between the flanges, and the effective area is the full rectangle (b + 2c)(h + 2c). Its dimensions are 708.6 × 751.7 mm, within the 800 × 800 mm plate.

[p26] 2.3 Base-plate thickness

[p27] Required c, from (322.2 + 2c)(365.3 + 2c) = Areq (overlapping case): c_req = 192.1 mm.

[p29] 2.4 Welds and conclusion

[p30] Direct bearing means the axial force is not carried by the welds. VEd = 115 kN (taken as parallel to the web) is resisted by the 8 mm fillet welds over the 150 mm length along each side of the web: Lw = 2 × 150 = 300 mm, a = 5.66 mm.

[p31] The design strength uses the S275 plate (BS EN 1993-1-8 4.5.3.3): fvw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm².

[p33] Friction under the plate also gives 0.2NEd = 1800 kN (BS EN 1993-1-8 6.2.2(6)). The four M36 holding-down bolts are needed only for location and erection.

[p34] Conclusion. The base is adequate:

[p35] concrete bearing utilisation 0.994;

[p36] required plate thickness 89.5 mm, against 90 mm provided (utilisation 0.994).

[p37] Both are close to the limit, so the 800 × 800 × 90 plate is efficiently sized for 9000 kN.

[p39] C032 — RHS column base: 200 × 100 × 10 RHS on a 400 × 300 × 20 S275 base plate, NEd = 900 kN (ACC_24)

[p40] Adopted route. SCI P358 column-base procedure, which applies BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, additional bearing width c and effective bearing area) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p41] Concentric compression only.

[p42] Column end and base plate in direct bearing, so the welds carry only the horizontal shear and locate the column.

[p43] α = 1.5 and βj = 2/3 are as specified, giving fjd = βj α fcd (BS EN 1993-1-8 6.2.5(7)).

[p44] The plate is S275 with tp = 20 mm, so fy = 265 N/mm².

[p45] Column: 200 × 100 × 10 hot-finished RHS S355. Its 200 mm side lies along the 400 mm plate dimension and its 100 mm side along the 300 mm dimension.

[p46] 2.1 Concrete bearing strength and required bearing area

[p50] 2.2 Effective bearing area

[p52] The bearing strip of width c around the RHS walls extends c inside the tube as well. Inside, the remaining void would be (200 − 2 × 10 − 2c) × (100 − 2 × 10 − 2c) = 88.8 × (-11.2) mm. The second dimension is negative, so there is no void: the effective area is the full rectangle, which lies within the 400 × 300 mm plate.

[p55] 2.3 Base-plate thickness

[p56] Required c from (200 + 2c)(100 + 2c) = Areq gives c_req = 42.7 mm. This is ≥ (b − 2t)/2 = 40 mm, so there is still no void.

[p58] 2.4 Welds and conclusion

[p59] The column is in direct bearing, so the 6 mm fillet welds all round (a = 4.24 mm) carry only VEd = 100 kN.

[p60] Conservatively, only the two welds parallel to the shear are counted. Each is the straight length of a 200 mm wall less its corner radii (ro = 1.5t = 15 mm), giving Lw = 2 × (200 − 2 × 15) = 340 mm.

[p62] The weld all round (574 mm) would give 543 kN. Friction under the plate also gives 0.2NEd = 180 kN. The M20 holding-down bolts serve for location only.

[p63] Conclusion. The RHS base is adequate:

[p64] bearing utilisation 0.95;

[p65] plate thickness 20 mm ≥ 18.7 mm required;

[p66] shear welds utilisation 0.31.

[p68] C033 — CHS column base: 273 × 10 CHS on a 400 × 400 × 20 S275 base plate, NEd = 1400 kN (ACC_24)

[p69] Adopted route. SCI P358 column-base procedure, which applies BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, additional bearing width c and effective bearing area) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p70] Concentric compression only.

[p71] Column end and base plate in direct bearing, so the welds carry only the horizontal shear and locate the column.

[p72] α = 1.5 and βj = 2/3 are as specified, giving fjd = βj α fcd (BS EN 1993-1-8 6.2.5(7)).

[p73] The plate is S275 with tp = 20 mm, so fy = 265 N/mm².

[p74] Column: 273 × 10 CHS, d = 273 mm, t = 10 mm.

[p75] 2.1 Concrete bearing strength and required bearing area

[p78] 2.2 Effective bearing area

[p80] The bearing zone is an annulus extending c either side of the tube wall:

[p81] outer radius d/2 + c = 182.1 mm; its diameter 364.2 mm fits within the 400 mm plate;

[p82] inner radius d/2 − t − c = 80.9 mm, which is > 0, so a central void remains.

[p85] 2.3 Base-plate thickness

[p86] Solve π[(136.5 + c)² − (126.5 − c)²] = Areq. This reduces to π(2630 + 526c) = Areq, so c_req = 44.84 mm.

[p88] 2.4 Welds and conclusion

[p89] The column is in direct bearing, so the 6 mm fillet weld all round (Lw = π × 273 = 858 mm, a = 4.24 mm) carries only VEd = 100 kN.

[p91] Counting only the half of the weld most nearly parallel to the shear still gives 405 kN (0.25). Friction under the plate gives 0.2NEd = 280 kN.

[p92] Conclusion. The CHS base is adequate:

[p93] bearing utilisation 0.985;

[p94] plate thickness 20 mm ≥ 19.67 mm required.

[p95] Both checks are close to their limits.

[p97] C035 — Column-web compression stiffeners for the end-plate joint of Example C.1 (ACC_26)

[p98] Adopted route. SCI P398 (moment-resisting joints) with BS EN 1993-1-8 6.2.6.2 and UK NA, and BS EN 1993-1-5 Section 9 for stiffeners.

[p99] The stiffened compression zone must balance the potential tension resistances of the upper three bolt rows, ΣFr = 988 kN.

[p100] Resistances: crushing of the effective web plus net stiffener area; flexural buckling of the effective cruciform section (stiffeners plus a 15εtw web strip each side, BS EN 1993-1-5 9.1(2), curve c per 9.4(2)); stiffener outstand / torsional stability (9.2.1(8)).

[p101] The connection is double-sided with equal, opposing compressions, so the web-panel shear is nil and the transformation parameter β = 0 (reduction factor ω = 1). The column axial stress is assumed not to reduce the web resistance (kwc = 1).

[p102] 2.1 Properties and material

[p103] Column: 254 × 254 × 107 UKC S275, h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7 mm.

[p104] Beam: 533 × 210 × 92 UKB.

[p105] Stiffeners (one pair): bsg = 110 mm, ts = 15 mm, corner snipe 15 mm, so the net width in contact with each flange is bsn = 95 mm.

[p106] Material. S275. The column is taken at fy = 265 N/mm² (tf = 20.5 mm > 16 mm), and the stiffeners conservatively also at fy,s = 265 N/mm², as instructed. γM0 = γM1 = 1.0 (UK NA). ε = √(235/265) = 0.9417.

[p107] Effective column-web length for crushing: beff,c,wc = 248 mm (given). Stiffener buckling length = clear depth between the column flanges, h − 2tf = 225.7 mm.

[p108] 2.2 Stiffener stability

[p109] Outstand slenderness: bsg/ts = 110/15 = 7.33 ≤ 9ε = 8.48 (Class 1 outstand, BS EN 1993-1-1 Table 5.2) ✓.

[p110] Torsional buckling of a flat stiffener (BS EN 1993-1-5 9.2.1(8)): It/Ip ≈ (ts/bsg)² = 0.0186 ≥ 5.3fy/E = 0.00669 ✓.

[p111] Flexural buckling of the effective cruciform. The section comprises the two stiffeners and a web strip of length 2 × 15εtw + ts = 376.6 mm.

[p113] For buckling out of the plane of the web:

[p116] Buckling can therefore be ignored (χ = 1.0):

[p118] 2.3 Crushing and moment resistance

[p119] Crushing resistance of the stiffened compression zone (effective web plus net stiffener area in bearing):

[p122] Beam flange and web in compression: Fc,fb,Rd = Mc,Rd/(h − tf) = 649/0.5175 = 1254 kN ≥ 988 kN ✓ (Mc,Rd from the Blue Book, S275).

[p123] Joint moment resistance. The compression zone can balance the full ΣFr = 988 kN, so no bolt-row resistance has to be reduced:

[p125] 2.4 Welds

[p126] Flange welds. The stiffeners are fitted for bearing against both column flanges. The compression passes from the beam flange through the column flange into the stiffener by direct contact (the net 95 mm width is already included in the crushing check). The 6 mm fillet welds to the flanges therefore only hold the stiffeners in position: nominal welds are sufficient ✓.

[p127] Web welds. The connection is double-sided with equal, opposing compressions. Each stiffener simply carries the force across the column, from one flange to the other, so no net force has to be shed into the web. The 6 mm web fillets are therefore nominal; they tie the stiffeners to the web for the cruciform buckling action ✓.

[p128] If the forces were unbalanced, the web welds (4 × 226 − snipes ≈ 783 mm of 6 mm fillet) could transfer about 740 kN, which would have to be checked against the out-of-balance force.

[p129] Conclusions

[p130] The 2 × 110 × 15 mm stiffeners are stable: Class 1 outstand, torsional criterion met, λ̄ = 0.06.

[p131] The stiffened compression zone resists 1596 kN in crushing and 2152 kN in buckling, both ≥ 988 kN.

[p132] All three bolt rows develop their potential resistances, giving Mj,Rd = 471 kNm.

[p133] The 6 mm fillet welds are adequate as nominal welds for fitted, balanced stiffeners.

[p135] C038 — Morris (diagonal) stiffeners to raise the column-web panel shear resistance, 686 × 254 × 125 UKB (ACC_26)

[p136] Adopted route. SCI P398 approach for diagonal (Morris) stiffeners, with BS EN 1993-1-8 6.2.6.1 for web panel shear and UK NA.

[p137] The diagonal stiffener pair adds the horizontal component of its axial resistance to the unstiffened web-panel shear resistance: ΔV = As fy,s cosθ/γM0.

[p138] The stiffened panel must reach at least the total effective bolt-row tension, 1500 kN.

[p139] Stiffener stability per BS EN 1993-1-5 9.2.1 and 9.4.

[p140] Welds per BS EN 1993-1-8 4.5.3 (directional method for the full-strength criterion).

[p141] γM0 = 1.0, γM2 = 1.25.

[p142] 2.1 Properties and strengths

[p143] Column: 686 × 254 × 125 UKB S275, h = 677.9, b = 253.0, tw = 11.7, tf = 16.2 mm.

[p144] Unstiffened web-panel shear resistance Vwp,Rd = 1280 kN (given).

[p145] Design panel shear VEd = 1344 kN; required stiffened resistance ≥ 1500 kN (to balance the bolt rows).

[p146] Morris stiffeners: a pair, one each side of the web, each 100 × 10 mm S275, so fy,s = 275 N/mm² (t ≤ 16 mm). ε = 0.924.

[p147] Inclination θ = 55° to the horizontal.

[p148] At each end the corner cut leaves a net width of 75 mm bearing on and welded to the flange (Section A–A).

[p149] Welds: 8 mm fillets to the flanges and the web.

[p150] 2.2 Resistance balancing

[p151] Additional shear resistance needed:

[p153] The horizontal component of the stiffener force supplies this:

[p155] The end section is critical, because it is the net 75 mm width that transfers the force to the flange:

[p157] The gross 100 mm width would need only 6.97 mm. The 10 mm plates provided are adequate.

[p158] Prescribed plates. As,net = 2 × 75 × 10 = 1500 mm², so ΔV = 1500 × 275 × 0.5736 = 236.6 kN.

[p160] Stability of the prescribed plates.

[p161] Outstand: 100/10 = 10 ≤ 14ε = 12.9 (Class 3 outstand). The plate can reach fy without local buckling ✓.

[p162] Torsional stability: It/Ip ≈ (10/100)² = 0.010 ≥ 5.3fy/E = 0.0069 ✓.

[p163] Strut buckling of the diagonal: the cruciform section (2 × 100 × 10 plus a 334 mm web strip) has A = 5913 mm² and i = 36.7 mm. The length between the flanges is 1125 mm, so λ̄ = 0.354. Curve c gives χ = 0.922, so Nb,Rd = 1499 kN ≫ gross stiffener resistance 550 kN ✓.

[p164] 2.3 Welds

[p165] Stiffener-to-flange welds (8 mm fillets on both faces, over the 75 mm net contact length). Each stiffener end must be able to deliver the force the plate can develop there: 75 × 10 × 275 = 206.2 kN. The force actually required is ΔV/(2cosθ) = 191.8 kN.

[p166] The weld force acts perpendicular to the weld axis. With the directional method (BS EN 1993-1-8 4.5.3.2):

[p168] The provided a = 8/√2 = 5.66 mm is greater, so the welds are full strength. This agrees with the SCI full-strength rule s ≥ 0.8tp = 8 mm for S275.

[p170] The direction-independent simplified method (4.5.3.3) would give only 189 kN, slightly below the required 192 kN. The directional method is therefore the basis of this check.

[p171] Stiffener-to-web welds. The Morris stiffener carries its force along its own axis between the corners of the web panel, where it is delivered through the flange welds. The 8 mm fillets along the web ensure the stiffeners and web act together, giving the cruciform buckling section and holding the stiffener in place, and they carry only small forces. Nominal 8 mm fillets on both sides are adequate ✓.

[p172] Conclusions

[p173] Required stiffener area: 1395 mm² for the pair, i.e. ts ≥ 9.3 mm on the 75 mm net end width. The 2 × 100 × 10 mm plates give a stiffened panel resistance of 1517 kN, at least 1500 kN.

[p174] The design shear of 1344 kN is satisfied (0.89).

[p175] The 8 mm flange welds are full strength for the 10 mm plates. The web welds are nominal.

[p176] The Morris stiffener detail is adequate.

[p178] C047 — Pin-ended column: 200 × 200 × 6.3 hot-finished SHS in S355, NEd = 920 kN (ACC_26)

[p179] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p180] Classification per Table 5.2, with c = b − 3t for hot-finished hollow sections (as in the Blue Book).

[p181] Cross-section compression per 6.2.4.

[p182] Flexural buckling per 6.3.1, using buckling curve a for hot-finished hollow sections in S355 (Table 6.2).

[p183] Torsional and torsional–flexural buckling do not govern closed hollow sections. The tabulated route uses SCI P363 (Blue Book), hot-finished SHS, S355.

[p184] 2.1 Properties and classification

[p185] Section: 200 × 200 × 6.3 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 48.4 cm², I = 3010 cm⁴, i = 7.89 cm.

[p186] Material: S355, t = 6.3 mm ≤ 16 mm, so fy = 355 N/mm² (BS EN 10210-1, UK NA). E = 210 000 N/mm². γM0 = γM1 = 1.0.

[p187] ε = √(235/355) = 0.8136.

[p188] Each wall is an internal compression part:

[p190] This lies between 33ε = 26.85 and 38ε = 30.92, so the section is Class 2 in compression. The gross area is effective.

[p191] 2.2 Cross-section compression (Eq. 6.10)

[p193] 2.3 Flexural buckling

[p194] Buckling model. Pin-ended about both axes, with no intermediate restraint and equal properties about both axes, so Lcr = 6.0 m. λ1 = 93.9ε = 76.41.

[p196] Curve a (α = 0.21; Table 6.2, hot-finished, S355):

[p199] 2.4 Tabulated resistance route (SCI P363, hot-finished SHS, S355, 200 × 200 × 6.3)

[p200] Nc,Rd = 1720 kN ≥ 920 kN (0.53) ✓.

[p201] Nb,Rd at a buckling length of 6.0 m = 1150 kN ≥ 920 kN (0.80) ✓.

[p202] Conclusion

[p203] The 200 × 200 × 6.3 hot-finished SHS in S355 is adequate for NEd = 920 kN. Flexural buckling over 6 m governs, with Nb,Rd = 1149 kN (utilisation 0.80). The tabulated values confirm the result.

[p205] C048 — Fully restrained beam: 250 × 150 × 16 hot-finished RHS in S355 (ACC_26)

[p206] Adopted route.

[p207] Actions per BS EN 1990 + UK NA (6.10a/6.10b).

[p208] Resistances per BS EN 1993-1-1 + UK NA: 6.2.5 bending, 6.2.6 shear with Av = Ah/(b + h) for RHS loaded parallel to the depth, 6.2.8 interaction.

[p209] Shear-buckling applicability per 6.2.6(6) / BS EN 1993-1-5 5.1 (η = 1.0, UK NA).

[p210] Transverse forces per BS EN 1993-1-5 Section 6, applied to each of the two webs.

[p211] SLS deflection limit L/360 (variable actions only).

[p212] Tabulated route: SCI P363 (Blue Book) hot-finished RHS data. These include the end-bearing coefficients, which assume a welded sealing plate.

[p213] Full lateral restraint, so LTB does not arise.

[p214] 2.1 Actions and effects

[p215] ψ0 = 0.7 (not storage). q1 and Q2 act together as one leading variable action.

[p216] 6.10b governs. With L = 5.0 m:

[p219] 2.2 Properties and classification (major-axis bending)

[p220] Section: 250 × 150 × 16 hot-finished RHS (SCI P363): A = 115 cm², Iy = 8880 cm⁴, Wel,y = 710 cm³, Wpl,y = 906 cm³.

[p221] Material: S355, t = 16 mm ≤ 16 mm, so fy = 355 N/mm². γM0 = γM1 = 1.0. ε = 0.8136.

[p222] Compression flange: c/t = (b − 3t)/t = 102/16 = 6.38 ≤ 33ε = 26.8 → Class 1.

[p223] Web in bending: c/t = (h − 3t)/t = 202/16 = 12.62 ≤ 72ε = 58.6 → Class 1.

[p224] The section is Class 1.

[p225] 2.3 Cross-sectional resistance

[p226] Shear buckling: hw/t = (h − 2t)/t = 218/16 = 13.6 ≤ 72ε/η = 58.6. No check needed.

[p227] Shear (6.2.6(3)(f)):

[p230] Bending:

[p232] Interaction. At mid-span V = 62.5 kN < 0.5Vpl,Rd = 737 kN, so there is no reduction (6.2.8(2)).

[p233] 2.4 Transverse forces – end bearing and web buckling

[p234] The end reaction 83.1 kN is applied through a 75 mm stiff bearing. Sealing plates are welded to the RHS ends, so the webs are held in line at the end and the end acts as a closed box. Each web is treated as loaded through one flange next to the end: type (c), c = 0 (BS EN 1993-1-5 Figure 6.1). Per web: hw = 218 mm, tw = tf = 16 mm, and bf = b/2 = 75 mm (the flange is shared by the two webs).

[p240] The web is stocky, so bearing (crushing) governs and there is no buckling reduction.

[p242] 2.5 Serviceability

[p243] Deflection under the variable actions only (q1 = 3 kN/m, Q2 = 50 kN); the permanent actions precede the brittle finishes:

[p245] 2.6 Tabulated resistance route (SCI P363, hot-finished RHS, S355, 250 × 150 × 16)

[p246] Conclusions

[p247] MEd = 182.0 kNm (utilisation 0.57).

[p248] VEd = 83.1 kN (utilisation 0.056): no shear buckling, no interaction.

[p249] End bearing/buckling: 1246 kN by calculation, 1219/1562 kN tabulated.

[p250] Deflection: 8.3 mm ≤ 13.9 mm.

[p251] The 250 × 150 × 16 RHS in S355 is adequate. Bending governs at about 57 %.

[p253] C049 — Lateral–torsional buckling check of the 250 × 150 × 16 RHS beam without intermediate restraint (ACC_26)

[p254] Adopted route. BS EN 1993-1-1 + UK NA:

[p255] LTB slenderness per 6.3.2.2(1), λ̄LT = √(Wy fy/Mcr).

[p256] Mcr for a closed section with the warping term neglected (Iw ≈ 0 for a hollow section). This is the SN003 expression with k = kw = 1: Mcr = C1 (π/L) √(E Iz G It).

[p257] Criterion 6.3.2.2(4): LTB may be ignored if λ̄LT ≤ λ̄LT,0 or MEd/Mcr ≤ λ̄LT,0². The UK NA sets λ̄LT,0 = 0.4 for rolled and hot-finished hollow sections (6.3.2.3).

[p258] Tabulated check: the SCI P363 limiting length Lc.

[p259] Only LTB is assessed; the cross-section and transverse-force checks are as in C048.

[p260] 2.1 Properties and bending demand

[p261] Section: 250 × 150 × 16 hot-finished RHS S355, 250 mm depth vertical (SCI P363): Iz = 3870 cm⁴, IT = 8870 cm⁴, Wpl,y = 906 cm³. Class 1, fy = 355 N/mm².

[p262] Bending resistance: Mc,Rd = Wpl,y fy = 321.6 kNm.

[p263] Loading as in C048 (6.10b governs): F1,d = 8.25 kN/m, F2,d = 125 kN at mid-span. This gives MEd = 8.25 × 5²/8 + 125 × 5/4 = 182.0 kNm.

[p264] Simply supported, unrestrained between the supports, k = kw = 1.0, L = 5.0 m. The supports are taken to prevent lateral displacement and twist (fork supports), consistent with k = kw = 1.0.

[p265] 2.2 Lateral–torsional buckling

[p266] C1 is conservatively taken as 1.0. The actual diagram is dominated by the central point load, giving C1 ≈ 1.3, which would only increase Mcr.

[p270] If the loads are applied on the top face, they are destabilising. With the general SN003 expression, still taking C1 = 1.0 but adding C2 = 0.63 (central point load) and zg = h/2 = 125 mm, Mcr only falls to about 4555 kNm, giving λ̄LT = 0.266. The conclusion is insensitive to load height.

[p271] Both conditions of 6.3.2.2(4) are met, so LTB effects may be neglected. The beam can be designed on its cross-section resistance alone: Mb,Rd = Mc,Rd = 322 kNm ≥ 182 kNm.

[p272] 2.3 Tabulated limiting length

[p273] SCI P363 (hot-finished RHS, S355) gives a limiting length Lc = 11.9 m for 250 × 150 × 16, based on C1 = 1.0. For other C1 values, Lc is multiplied by C1. Lengths up to Lc need no LTB check.

[p274] L = 5.0 m < Lc = 11.9 m, so LTB need not be considered, even with the conservative C1 = 1.0 ✓.

[p275] Conclusion

[p276] This RHS has a high torsional stiffness, so λ̄LT = 0.26 (≤ 0.4) and MEd/Mcr = 0.038.

[p277] LTB effects may be neglected for the unrestrained 5 m span.

[p278] This agrees with the tabulated limiting length (5.0 m < 11.9 m).

[p279] The beam’s resistance is the cross-section resistance verified in C048.

[p281] C050 — Hot-finished 150 × 150 × 6.3 SHS in S355 under axial compression and biaxial bending (ACC_24)

[p282] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p283] Classification per Table 5.2 (c = b − 3t for hot-finished hollow sections).

[p284] Cross-section resistance per 6.2.4, 6.2.5 and 6.2.9.1, with the RHS expressions (6.39)/(6.40) for MN,Rd and the biaxial criterion (6.41).

[p285] Member resistance per 6.3.1 (flexural buckling, curve a for hot-finished hollow sections, Table 6.2) and 6.3.3, Eqs. (6.61)/(6.62).

[p286] Interaction factors by Method 2 (Annex B), Table B.1, for a member not susceptible to torsional deformation (closed hollow section), with Cm from Table B.3. 6.3.3(5) allows Annex A or B and the UK NA does not restrict the choice.

[p287] A closed square section is not susceptible to lateral–torsional buckling, so χLT = 1.0.

[p288] 2.1 Design actions

[p289] NEd = 600 kN (compression), constant over the 3.5 m length.

[p290] My,Ed = 20 kNm and Mz,Ed = 5 kNm, each varying linearly from zero at one end to its maximum at the other (ψy = ψz = 0).

[p291] The figure does not tie the two maxima to particular ends, so they are conservatively taken to occur at the same end. The cross-section check is made there.

[p292] The associated shears are small: Vz,Ed = 20/3.5 = 5.71 kN and Vy,Ed = 5/3.5 = 1.43 kN.

[p293] 2.2 Section and material properties

[p294] Section: 150 × 150 × 6.3 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 35.8 cm², I = 1220 cm⁴, i = 5.85 cm, Wel = 163 cm³, Wpl = 192 cm³.

[p295] Material: S355 to BS EN 10210-1, t = 6.3 mm ≤ 16 mm, so fy = 355 N/mm². E = 210 000 N/mm².

[p296] ε = √(235/fy) = 0.8136; λ1 = 93.9ε = 76.41.

[p297] 2.3 Cross-section classification

[p298] Every wall is an internal part. The most onerous case is pure compression (all walls compressed):

[p300] The section is Class 1 under any combination of compression and bending, so plastic resistances apply.

[p301] 2.4 Partial factors

[p302] UK NA to BS EN 1993-1-1: γM0 = 1.00 (cross-section) and γM1 = 1.00 (member buckling).

[p303] 2.5 Cross-section resistance

[p304] Axial and bending resistances:

[p307] Shear. Av = Ah/(b + h) = 1790 mm², so Vpl,Rd = 1790 × 355/√3 = 367 kN. Both shears are far below 0.5Vpl,Rd, so there is no reduction for shear (6.2.10). hw/t = 21.8 ≤ 72ε = 58.6, so shear buckling does not arise.

[p308] Reduced plastic moments (6.2.9.1(5), RHS of uniform thickness):

[p311] Biaxial criterion (6.41). For RHS, α = β = 1.66/(1 − 1.13n²) ≤ 6:

[p314] (The conservative linear sum gives the same conclusion: n + My/Mpl + Mz/Mpl = 0.839 ≤ 1.0.)

[p315] 2.6 Member stability

[p316] Flexural buckling (Lcr,y = Lcr,z = 3500 mm; the section is the same about both axes):

[p318] Curve a (α = 0.21):

[p321] (SCI P363 tabulates 1020 kN for this section at 3.5 m.)

[p322] Lateral–torsional buckling. The closed square hollow section is not susceptible to LTB, so χLT = 1.0 and My,Rk/γM1 = 68.16 kNm.

[p323] Equivalent uniform moment factors (Table B.3, linear diagrams, ψ = 0): Cmy = Cmz = 0.6 + 0.4 × 0 = 0.6 (≥ 0.4).

[p324] Interaction factors (Table B.1, Class 1, RHS sections). NEd/(χNRk/γM1) = 600/1023.4 = 0.5863:

[p326] The upper limit is 0.6[1 + 0.8 × 0.5863] = 0.6 × 1.4690, which does not govern.

[p327] kzz = Cmz[1 + (λ̄z − 0.2)NEd/(χz NRk/γM1)] = 0.8051. For RHS sections the kzz expression has the same form as kyy.

[p328] kyz = 0.6kzz = 0.4830; kzy = 0.6kyy = 0.4830.

[p329] Eq. (6.61):

[p332] Eq. (6.62):

[p335] Conclusion

[p336] The 150 × 150 × 6.3 hot-finished SHS in S355 (Class 1) is adequate:

[p337] Cross-section, biaxial criterion: 0.16.

[p338] Member stability, Eqs. (6.61)/(6.62): 0.86 and 0.79.

[p339] Eq. (6.61) governs at a utilisation of about 0.86.

[p341] C051 — Lattice-girder top chord: hot-finished 150 × 150 × 5 SHS in S355 (ACC_24)

[p342] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p343] Classification per Table 5.2 (c = b − 3t).

[p344] Cross-section resistance per 6.2.4, 6.2.6 and 6.2.9.1(5) (RHS of uniform thickness).

[p345] Shear-buckling applicability per 6.2.6(6), with η = 1.0 as instructed.

[p346] Flexural buckling per 6.3.1 (curve a, hot-finished hollow section).

[p347] Member interaction per 6.3.3, Eqs. (6.61)/(6.62), with Method 2 (Annex B), Table B.1 (closed section, not susceptible to torsional deformation) and Cmy from Table B.3.

[p348] A square hollow section is not susceptible to LTB, so χLT = 1.0.

[p349] The welded joints are outside the scope.

[p350] 2.1 Design actions and internal forces

[p351] The source-supplied ULS analysis results are used:

[p352] NEd = 525 kN compression, constant between A and C.

[p353] Bending in the plane of the girder (about y-y): +10.1 kNm at A, −10.1 kNm at B and +10.1 kNm at C. The maximum is MEd = 10.1 kNm, which occurs both at the nodes and at mid-panel.

[p354] VEd = 11.2 kN either side of B.

[p355] These are consistent with a chord continuous between A and C carrying FB,d = 22.4 kN at B: FL/8 = 22.4 × 3.6/8 = 10.08 kNm and F/2 = 11.2 kN. The bending is about one axis only (Mz,Ed = 0).

[p356] 2.2 Section and material properties

[p357] Section: 150 × 150 × 5 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 28.7 cm², I = 1000 cm⁴, i = 5.90 cm, Wel = 134 cm³, Wpl = 156 cm³.

[p358] Material: S355, t = 5 mm ≤ 16 mm, so fy = 355 N/mm². E = 210 000 N/mm².

[p359] ε = 0.8136; λ1 = 93.9ε = 76.41.

[p360] 2.3 Cross-section classification

[p361] Under NEd + My,Ed the compression flange is uniformly compressed:

[p363] The webs are less onerously stressed (bending plus compression with the same c/t), so they are at worst Class 2. The cross-section is Class 2. Plastic resistances may be used; the plastic interaction factors (Table B.1, Class 1/2) apply.

[p364] 2.4 Partial factors

[p365] UK NA to BS EN 1993-1-1: γM0 = 1.00 and γM1 = 1.00.

[p366] 2.5 Cross-section resistance

[p367] Shear. hw/t = (h − 2t)/t = 140/5 = 28.0 ≤ 72ε/η = 58.6 (η = 1.0), so shear buckling need not be considered.

[p370] VEd = 11.2 kN < 0.5Vpl,Rd = 147 kN, so no reduction is needed for shear (6.2.10(2)).

[p371] Axial force and bending:

[p375] The critical sections are A, B and C, which carry the full NEd, MEd and VEd together. All three components are satisfied, so the cross-section is adequate.

[p376] 2.6 Member stability

[p377] Flexural buckling (curve a, α = 0.21):

[p378] Both resistances exceed NEd = 525 kN.

[p379] Lateral–torsional buckling. The SHS is not susceptible to LTB, so χLT = 1.0.

[p380] Equivalent uniform moment factor Cmy (Table B.3). It is taken from the moment diagram between the points braced against in-plane (z-direction) displacement, A and C:

[p381] end moments Mh = +10.1 kNm at both ends, so ψ = 1;

[p382] mid-span moment Ms = −10.1 kNm, from the concentrated load at B;

[p383] αs = Ms/Mh = −1.0.

[p384] For −1 ≤ αs < 0 and 0 ≤ ψ ≤ 1 with a concentrated load, Cmy = −0.8αs = 0.80 (≥ 0.4). The alternative row for |Ms| ≥ |Mh|, with αh = Mh/Ms = −1, gives 0.90 + 0.10αh = 0.80 as well. Cmy = 0.80.

[p385] Interaction factors (Table B.1, Class 2, RHS). NEd/(χyNRk/γM1) = 525/811.5 = 0.6469:

[p387] The upper limit 0.80[1 + 0.8 × 0.6469] = 0.80 × 1.5175 does not govern. Then kzy = 0.6kyy = 0.6659.

[p388] Eq. (6.61):

[p390] Eq. (6.62):

[p392] Conclusion

[p393] The 150 × 150 × 5 hot-finished SHS in S355 (Class 2) is adequate for the top chord:

[p394] Shear: 0.04.

[p395] Cross-section bending with axial force: 0.29.

[p396] In-plane buckling interaction, Eq. (6.61): 0.85. This governs.

[p397] Out-of-plane interaction, Eq. (6.62): 0.66.


Table 1


 | 6.10a: 1.35Gk + 1.05Qk | 6.10b: 1.25Gk + 1.5Qk

F1,d (kN/m) | 7.20 | 8.25

F2,d (kN) | 106.5 | 125.0


Table 2


Resistance | Tabulated | Effect | Ratio

Mc,y,Rd (Class 1) | 322 kNm | 182.0 kNm | 0.565 ✓

Vc,Rd | 1470 kN | 83.1 kN | 0.057 ✓

End bearing (sealing plate), C1 + b1C2 = 364 + 75 × 11.4 | 1219 kN | 83.1 kN | 0.068 ✓

Web buckling (no welded flange plate), 1200 + 75 × 4.82 | 1562 kN | 83.1 kN | 0.053 ✓


Table 3


 | In-plane, about y-y | Out-of-plane, about z-z

Lcr | 3600 mm (node A to node C) | 1800 mm (lateral restraints at A, B, C)

λ̄ = Lcr/(iλ1) | 0.7986 | 0.3993

Φ | 0.8817 | 0.6006

χ | 0.7965 | 0.9530

Nb,Rd = χNpl,Rd/γM1 | 811.5 kN | 970.9 kN