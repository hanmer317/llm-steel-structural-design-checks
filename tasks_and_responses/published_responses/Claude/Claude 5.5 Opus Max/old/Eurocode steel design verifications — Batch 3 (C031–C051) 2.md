[p1] Eurocode steel design verifications — Batch 3 (C031–C051)

[p2] Oct 17, 2026 · @hanmo

[p3] Batch 3 of 5 covers C031, C032, C033, C035, C038, C047, C048, C049, C050 and C051, in case-ID order across ACC_24 and ACC_26. These are column bases, column-web stiffeners and hollow-section members, verified to BS EN 1993 with the UK National Annexes and SCI guidance.

[p4] Results at a glance

[p5] All ten cases are adequate. Four are at their limit (utilisation ≥ 0.95): the three column bases and the Morris stiffeners. For the Morris stiffeners the verdict depends on the given unstiffened web resistance.

[p6] Common basis: first-generation Eurocodes with the UK National Annexes, and SCI P358/P398 for bases and stiffeners. Hollow-section properties follow BS EN 10210-2 (as in SCI P363). Base plate yield strength falls with thickness: 265 N/mm² at 20 mm and 235 N/mm² at 90 mm. This is what makes the 90 mm plate in C031 critical.

[p7] C031 — Column base, 305×305×283 UKC on 800×800×90 plate, NEd = 9000 kN, VEd = 115 kN (ACC_24)

[p8] Result. The base is adequate, with almost no margin. The effective bearing area gives NRd = 9055 kN ≥ 9000 kN (utilisation 0.99). Equivalently, the required plate thickness is 89.5 mm against 90 mm provided. Shear is carried by friction (1800 kN) or by the web welds (346 kN).

[p9] Verification route (SCI P358 column base; BS EN 1993-1-8 6.2.5, 6.2.6.9, 6.2.2)

[p10] Joint bearing strength fjd from the given α = 1.5 and βj = 2/3, with fcd per BS EN 1992-1-1 and the UK NA.

[p11] Additional bearing width c from Eq. (6.5), using fy for the 90 mm plate.

[p12] Effective area: check whether the zones between the flanges merge, and whether the extended area stays within the plate.

[p13] NRd = Aeff·fjd. Cross-check by the required thickness.

[p14] Shear: friction (6.2.2(6)) and the column web welds. HD bolts and welds are not needed for compression, which passes by direct bearing.

[p15] Engineering interpretation

[p16] The axial force is concentric (no moment), so bearing pressure is uniform over the effective area.

[p17] Direct bearing between the column end and the plate is specified, so the 8 mm fillets carry only shear and location.

[p18] βj = 2/3 presumes grout strength ≥ 0.2fck and grout thickness ≤ 0.2 × 800 mm (6.2.5(7)). α = 1.5 implies a foundation large enough for that concentration factor.

[p19] The 150 mm dimension on the web is read as the length of the web fillet weld on each side of the web.

[p20] Design data

[p21] 1. Bearing strength and additional width

[p22] f_{cd} = \frac{0.85(30)}{1.5} = 17.0\ \text{N/mm}^2, \qquad f_{jd} = \beta_j\,\alpha\,f_{cd} = \frac{2}{3}(1.5)(17.0) = 17.0\ \text{N/mm}^2

[p24] c = t\sqrt{\frac{f_y}{3f_{jd}\gamma_{M0}}} = 90\sqrt{\frac{235}{3(17.0)}} = 193.2\ \text{mm}

[p25] 2. Effective area

[p26] Between the flanges: 2c = 386.4 mm > h − 2tf = 277.1 mm. The zones from the two flanges and the web merge, so Aeff is the full rectangle around the section.

[p27] Plate edges: the area extends to h/2 + c = 375.8 mm and b/2 + c = 354.3 mm from the centre, both ≤ 400 mm. The whole rectangle lies on the plate.

[p28] A_{eff} = (b + 2c)(h + 2c) = (322.2 + 386.4)(365.3 + 386.4) = 708.6 \times 751.7 = 532\,634\ \text{mm}^2

[p29] 3. Compression resistance

[p30] N_{Rd} = A_{eff}f_{jd} = 532\,634(17.0) = 9055\ \text{kN} \geq N_{Ed} = 9000\ \text{kN} \quad (0.99)

[p31] Cross-check by the required thickness. For 9000 kN, Aeff,req = 9000 × 10³/17.0 = 529 412 mm². Solving (b + 2c)(h + 2c) = 529 412 gives c = 192.1 mm. Then:

[p32] t_{req} = c\sqrt{\frac{3f_{jd}\gamma_{M0}}{f_y}} = 192.1\sqrt{\frac{3(17.0)}{235}} = 89.5\ \text{mm} \leq 90\ \text{mm}

[p33] The column (Npl = 36 000 × 335 = 12 060 kN) is not critical.

[p34] 4. Shear (VEd = 115 kN)

[p35] Friction, base plate on grout (6.2.2(6), Cf,d = 0.2): Ff,Rd = 0.2 × 9000 = 1800 kN ≥ 115 kN (0.06). The HD bolts are not needed for shear.

[p36] Column-to-plate web welds: leff = 150 − 2a = 138.8 mm per side. With fvw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm², Fw,Rd = 2(138.8)(5.6)(222.8) = 346.3 kN ≥ 115 kN (0.33).

[p37] Conclusions

[p38] The base plate is adequate but fully utilised. Its strength is reduced to fy = 235 N/mm² at 90 mm thickness, which is what makes it critical. Any increase in load, or a lower grout or concrete strength than assumed (βj, α, fck), would need a larger or thicker plate.

[p39] C032 — RHS column base, 200×100×10 RHS on 400×300×20 plate, NEd = 900 kN, VEd = 100 kN (ACC_24)

[p40] Result. The base is adequate. With the effective-area method, NRd = 946 kN ≥ 900 kN (utilisation 0.95). The required plate thickness is 18.7 mm against 20 mm provided. Shear is carried by friction (180 kN) or the welds (537 kN).

[p41] Verification route (SCI P358 base for hollow sections; BS EN 1993-1-8 6.2.5, 6.2.2)

[p42] fjd from α = 1.5, βj = 2/3 and fcd (BS EN 1992-1-1, UK NA).

[p43] Additional bearing width c (Eq. (6.5)) applied inside and outside the RHS walls.

[p44] Effective area: whether the inner zone closes, and whether it stays within the plate. NRd = Aeff·fjd, cross-checked by the required thickness.

[p45] Shear: friction and the RHS-to-plate fillet welds. Compression passes by direct bearing.

[p46] Engineering interpretation

[p47] The 200 mm RHS dimension lies along the 400 mm plate side, and the 100 mm dimension along the 300 mm side (as shown in plan).

[p48] The load is concentric and the column end bears directly on the plate. The welds and HD bolts carry no compression.

[p49] The effective zone is taken as rectangular around the RHS footprint, as BS EN 1993-1-8 Figure 6.4 draws it. Rounding the zone corners to radius ro + c would cut Aeff by about 6% (see the sensitivity note in 3).

[p50] Grout and foundation are as implied by βj = 2/3 and α = 1.5.

[p51] Design data

[p52] 1. Bearing strength and additional width

[p53] f_{jd} = \beta_j\alpha f_{cd} = \frac{2}{3}(1.5)(17.0) = 17.0\ \text{N/mm}^2, \qquad c = t\sqrt{\frac{f_y}{3f_{jd}\gamma_{M0}}} = 20\sqrt{\frac{265}{51.0}} = 45.6\ \text{mm}

[p54] 2. Effective area

[p55] Inner zone: the clear inside dimensions are 180 × 80 mm. Reduced by 2c = 91.2 mm they become 88.8 × (−11.2), so the hole closes: the zones from the long walls meet inside the tube.

[p56] Outer extent: 200 + 2c = 291.2 mm ≤ 400 mm and 100 + 2c = 191.2 mm ≤ 300 mm. The area stays on the plate.

[p57] A_{eff} = (h + 2c)(b + 2c) = (200 + 91.2)(100 + 91.2) = 291.2 \times 191.2 = 55\,668\ \text{mm}^2

[p58] 3. Compression resistance

[p59] N_{Rd} = A_{eff}f_{jd} = 55\,668(17.0) = 946.3\ \text{kN} \geq N_{Ed} = 900\ \text{kN} \quad (0.95)

[p60] Cross-check: Aeff,req = 900 × 10³/17.0 = 52 941 mm². Solving (200 + 2c)(100 + 2c) = 52 941 gives c = 42.7 mm. Because c ≥ 40 mm, the inner hole is still closed, which confirms the closed-zone formula. Then:

[p61] t_{req} = c\sqrt{\frac{3f_{jd}}{f_y}} = 42.7\sqrt{\frac{51.0}{265}} = 18.7\ \text{mm} \leq 20\ \text{mm}

[p62] Sensitivity: if the corners of the effective zone are rounded to radius ro + c = 60.6 mm (strict "within distance c" of a rounded RHS), Aeff falls to 52 516 mm² and NRd to 893 kN (1.01). The adopted rectangular zone is the model of BS EN 1993-1-8 Figure 6.4. The result is within 1% either way, so the plate is fully utilised.

[p63] Column: Npl = 5493 × 355 = 1950 kN, not critical.

[p64] 4. Shear (VEd = 100 kN)

[p65] Friction (6.2.2(6)): 0.2 × 900 = 180 kN ≥ 100 kN (0.56).

[p66] Fillet weld all round. Lw = 2(200 + 100) − (8 − 2π)(15) = 574.2 mm, giving 574.2(4.2)(222.8) = 537.3 kN ≥ 100 kN (0.19). Counting only the two 200 mm sides parallel to the shear still gives 318.1 kN.

[p67] Conclusions

[p68] The RHS base is adequate. The 20 mm plate is close to its limit. A 25 mm plate would remove the dependence on the corner-modelling convention.

[p69] C033 — CHS column base, 273×10 CHS on 400×400×20 plate, NEd = 1400 kN, VEd = 100 kN (ACC_24)

[p70] Result. The base is adequate. The annular effective area gives NRd = 1421 kN ≥ 1400 kN (utilisation 0.99). The required plate thickness is 19.7 mm against 20 mm. Shear is carried by friction (280 kN) or the perimeter weld (803 kN).

[p71] Verification route (SCI P358 base for hollow sections; BS EN 1993-1-8 6.2.5, 6.2.2)

[p72] fjd from α = 1.5, βj = 2/3 and fcd.

[p73] Additional bearing width c (Eq. (6.5)) applied inside and outside the tube wall, giving an annulus.

[p74] NRd = Aeff·fjd, cross-checked by the required thickness.

[p75] Shear by friction and by the 6 mm perimeter fillet weld. Compression passes by direct bearing.

[p76] Engineering interpretation

[p77] No steel grade is given for the CHS. S355 is assumed, consistent with the other column members in this set. It affects only the column resistance and the weaker-part fu of the weld, where the S275 plate governs anyway.

[p78] The load is concentric with direct bearing (as specified). The HD bolts are nominal.

[p79] The effective area is the annulus of material within c of the tube wall, which is the natural form of BS EN 1993-1-8 6.2.5(3) for a circular footprint.

[p80] Grout and foundation are as implied by βj = 2/3 and α = 1.5.

[p81] Design data

[p82] 1. Bearing strength and additional width

[p83] f_{jd} = \frac{2}{3}(1.5)(17.0) = 17.0\ \text{N/mm}^2, \qquad c = 20\sqrt{\frac{265}{3(17.0)}} = 45.6\ \text{mm}

[p84] 2. Effective area (annulus)

[p85] r_{out} = \frac{d}{2} + c = 136.5 + 45.6 = 182.1\ \text{mm}, \qquad r_{in} = \frac{d}{2} - t - c = 136.5 - 10 - 45.6 = 80.9\ \text{mm}

[p87] A_{eff} = \pi(r_{out}^2 - r_{in}^2) = \pi(182.1^2 - 80.9^2) = 83\,599\ \text{mm}^2

[p88] The outer diameter, 364.2 mm, is within the 400 mm plate.

[p89] 3. Compression resistance

[p90] N_{Rd} = A_{eff}f_{jd} = 83\,599(17.0) = 1421\ \text{kN} \geq N_{Ed} = 1400\ \text{kN} \quad (0.99)

[p91] Cross-check: π(d − t)(t + 2c) = 1400 × 10³/17.0 = 82 353 mm², which gives c = 44.8 mm. Then:

[p92] t_{req} = c\sqrt{\frac{3f_{jd}}{f_y}} = 44.8\sqrt{\frac{51.0}{265}} = 19.7\ \text{mm} \leq 20\ \text{mm}

[p93] Column: Npl = 8262 × 355 = 2933 kN, not critical.

[p94] 4. Shear (VEd = 100 kN)

[p95] Friction (6.2.2(6)): 0.2 × 1400 = 280 kN ≥ 100 kN (0.36).

[p96] Perimeter weld. Lw = π × 273 = 857.7 mm, a = 4.2 mm, fvw,d = 222.8 N/mm² (fu of the S275 plate): Fw,Rd = 857.7(4.2)(222.8) = 802.5 kN ≥ 100 kN (0.12).

[p97] Conclusions

[p98] The CHS base is adequate but at the limit of the 20 mm plate. A thicker plate, or confirmation of the grout and foundation assumptions behind βj and α, would add margin.

[p99] C035 — Compression stiffeners to a 254×254×107 UKC web, required resistance 988 kN (ACC_26)

[p100] Result. The stiffened compression zone is adequate. Its resistance is 1596 kN ≥ 988 kN (utilisation 0.62), governed by crushing. Buckling of the stiffener strut is not critical (2152 kN). The unstiffened web (841 kN) would have limited the joint, so with the stiffeners all three upper bolt rows are effective and Mj,Rd = 470.9 kNm.

[p101] Verification route (SCI P398 compression stiffeners; BS EN 1993-1-8 6.2.6.2; BS EN 1993-1-5 Section 9)

[p102] Unstiffened column web in transverse compression (6.2.6.2) with the given beff,c,wc = 248 mm, to confirm stiffening is needed.

[p103] Stiffened web, crushing: web over beff plus the stiffener area in contact with the flanges (net of snipes).

[p104] Stiffened web, buckling: a cruciform strut made of the stiffener pair plus 15εtw of web each side (EN 1993-1-5 9.1(2)), buckling length equal to the clear depth between the flanges (as specified). Curve c (Table 6.2).

[p105] Stiffener proportions: outstand class (Table 5.2) and torsional buckling of a flat stiffener (EN 1993-1-5 9.2.1(8)).

[p106] Welds, and the joint moment resistance from the three bolt rows.

[p107] Engineering interpretation

[p108] The joint is double-sided with equal opposing compressions, so the web panel carries no shear: β = 0 and ω = 1 (BS EN 1993-1-8 Table 5.4).

[p109] No column axial stress is given, so kwc = 1.0 (6.2.6.2(2)).

[p110] The stiffeners are fitted for bearing against both flanges. They act as a strut carrying compression straight across from one beam's compression flange to the other's. The flange welds are therefore nominal, and the web welds only hold the stiffeners against buckling.

[p111] fy = 265 N/mm² is used for both the column web and the stiffeners, matching the column value (as instructed). This is conservative: the 12.8 mm web would justify 275 N/mm².

[p112] The compression zone must balance 377 + 320 + 291 = 988 kN from bolt rows 1–3.

[p113] Design data

[p114] 1. Unstiffened web (6.2.6.2)

[p115] F_{c,wc,Rd} = \omega k_{wc}b_{eff,c,wc}t_{wc}\frac{f_{y,wc}}{\gamma_{M0}} = 1.0(1.0)(248)(12.8)(265) = 841.2\ \text{kN}

[p117] \bar{\lambda}_p = 0.932\sqrt{\frac{b_{eff,c,wc}d_{wc}f_{y,wc}}{Et_{wc}^2}} = 0.932\sqrt{\frac{248(200.3)(265)}{210\,000(12.8^2)}} = 0.576 \leq 0.72 \Rightarrow \rho = 1.0

[p118] 841.2 kN < 988 kN, so the web alone would limit the joint and stiffening is required.

[p119] 2. Stiffened web: crushing

[p120] The net stiffener area in contact is As = 2bsn·ts = 2(95)(15) = 2850 mm².

[p121] F_{c,Rd} = \left(b_{eff,c,wc}t_{wc} + A_s\right)\frac{f_y}{\gamma_{M0}} = (248 \times 12.8 + 2850)(265) = 841.2 + 755.3 = 1596.5\ \text{kN} \geq 988\ \text{kN} \quad (0.62)

[p122] The stiffener's own share needed is 988 − 841.2 = 146.8 kN, against 755.3 kN available.

[p123] 3. Stiffened web: buckling as a strut

[p124] Effective web each side: 15εtw = 15(0.942)(12.8) = 180.8 mm, so the web strip is 2(180.8) + 15 = 376.6 mm wide.

[p125] A = 2b_{sg}t_s + 376.6\,t_w = 2(110)(15) + 376.6(12.8) = 3300 + 4821 = 8121\ \text{mm}^2

[p127] I = \frac{t_s(2b_{sg} + t_w)^3 - t_st_w^3}{12} + \frac{376.6\,t_w^3}{12} = 15.83 \times 10^6\ \text{mm}^4, \qquad i = \sqrt{I/A} = 44.2\ \text{mm}

[p129] L_{cr} = h - 2t_f = 225.7\ \text{mm}, \quad \bar{\lambda} = \frac{225.7}{44.2(88.4)} = 0.058 \leq 0.2 \Rightarrow \chi = 1.0, \quad N_{b,Rd} = 8121(265) = 2152\ \text{kN} \geq 988\ \text{kN}

[p130] 4. Stiffener proportions

[p131] Outstand: bsg/ts = 110/15 = 7.33 ≤ 9ε = 8.48, so Class 1 (Table 5.2). The stiffener lies within the flange outstand: 110 mm ≤ (258.8 − 12.8)/2 = 123 mm.

[p132] Torsional buckling (EN 1993-1-5 9.2.1(8), flat stiffener): It/Ip = (ts/bsg)² = 0.0186 ≥ 5.3fy/E = 0.0067 ✓.

[p133] 5. Welds and joint moment resistance

[p134] Flange welds: the stiffeners are fitted for bearing, so the 6 mm fillets are nominal. Bearing on the net contact area is included in 2.

[p135] Web welds (robustness): if the stiffeners were loaded from one side only, they would need to transfer their share to the web. That share is 2850/(2850 + 3174) × 988 = 467 kN. Weld length 4(225.7 − 2 × 15) = 782.8 mm gives 782.8(4.2)(222.8) = 732.5 kN ≥ 467 kN ✓. In the balanced double-sided case they carry only nominal forces.

[p136] Beam flange and web in compression (6.2.6.7): Fc,fb,Rd = Mc,Rd/(h − tfb) = 649.0/0.5175 = 1254 kN ≥ 988 kN ✓.

[p137] With the compression zone not limiting, all three rows reach their potential resistances:

[p138] M_{j,Rd} = \sum F_{tr,Rd}h_r = 377(0.565) + 320(0.465) + 291(0.375) = 213.0 + 148.8 + 109.1 = 470.9\ \text{kNm}

[p139] Conclusions

[p140] The pair of 110 × 15 mm fitted stiffeners raises the compression resistance from 841 kN to 1596 kN. This exceeds the 988 kN needed for full bolt-row tension, so the joint develops Mj,Rd = 470.9 kNm. The beam flange (0.79) is now the next limit in the compression zone.

[p141] C038 — Morris (diagonal) stiffeners, 686×254×125 UKB column web panel, required shear resistance 1500 kN (ACC_26)

[p142] Result. The pair of 100 × 10 mm Morris stiffeners is adequate, but only just. The stiffened panel resists 1516.6 kN ≥ 1500 kN (0.99) and ≥ VEd = 1344 kN (0.89). The net area at the flange (1500 mm²) exceeds the 1395 mm² required. This rests on the given unstiffened resistance of 1280 kN; see the interpretation notes.

[p143] Verification route (SCI P398 diagonal web stiffeners; BS EN 1993-1-8 6.2.6.1)

[p144] Shear to be carried by the stiffeners: ΔV = required panel resistance − unstiffened resistance.

[p145] Required stiffener area from the horizontal component of the diagonal force: As ≥ ΔV·γM0/(fy,s cosθ).

[p146] Resistance of the stiffened panel, Vwp,Rd + As fy,s cosθ/γM0, using the net area at the flange contact.

[p147] Stability of the diagonal: outstand class, torsional buckling, and flexural buckling of the stiffener–web cruciform out of the web plane.

[p148] Welds of the stiffener ends to the flanges (8 mm fillets).

[p149] Engineering interpretation

[p150] The rafter connection is single-sided, so the panel shear equals the bolt-row tension it must balance. The panel must reach 1500 kN to develop the full 1500 kN tension.

[p151] The diagonal runs from the lower connection level at one flange to the upper level at the other, at θ = 55° to the horizontal. Its axial force F gives a horizontal shear component F cosθ.

[p152] Section A–A: the 15 mm corner cut that clears the root radius leaves a 75 mm contact width at each flange. The critical (net) area for transferring force into the flanges is therefore 2 × 75 × 10 = 1500 mm², not the gross 2 × 100 × 10 = 2000 mm².

[p153] The unstiffened resistance of 1280 kN is adopted as given. It exceeds the basic 0.9fy·Avc/(√3γM0) = 0.9(275)(8385)/√3 = 1198 kN, presumably because it includes the flange frame action of 6.2.6.1(4) or a different shear area. With 1198 kN, the required area would be 1915 mm² and these stiffeners would not suffice.

[p154] Design data

[p155] 1. Shear to be carried by the stiffeners

[p156] \Delta V = V_{req} - V_{wp,Rd} = 1500 - 1280 = 220\ \text{kN}

[p157] 2. Required area

[p158] A_{s,req} = \frac{\Delta V\,\gamma_{M0}}{f_{y,s}\cos\theta} = \frac{220 \times 10^3(1.0)}{275\cos 55^\circ} = \frac{220 \times 10^3}{275(0.574)} = 1395\ \text{mm}^2 \leq A_{s,net} = 2(75)(10) = 1500\ \text{mm}^2

[p159] 3. Resistance of the stiffened panel

[p160] V_{wp,Rd,s} = V_{wp,Rd} + \frac{A_{s,net}f_{y,s}\cos\theta}{\gamma_{M0}} = 1280 + \frac{1500(275)(0.574)}{1.0} \times 10^{-3} = 1280 + 236.6 = 1516.6\ \text{kN}

[p161] 1516.6 kN ≥ 1500 kN (0.99) ✓.

[p162] 1516.6 kN ≥ VEd = 1344 kN (0.89) ✓.

[p163] Stiffener axial force: 220/cos55° = 383.6 kN to develop 1500 kN, or 64/cos55° = 111.6 kN under VEd = 1344 kN. The net axial capacity is 1500 × 275 = 412.5 kN.

[p164] 4. Stability of the diagonal

[p165] Outstand: bsg/ts = 100/10 = 10.0 ≤ 14ε = 12.9, so Class 3 (Table 5.2). This suffices, as only the yield resistance As·fy is used.

[p166] Torsional buckling of a flat stiffener (EN 1993-1-5 9.2.1(8)): (ts/bsg)² = 0.010 ≥ 5.3fy/E = 0.0069 ✓.

[p167] Flexural buckling out of the web plane. The strut is the stiffener pair plus 15εtw = 162.2 mm of web each side. A = 2000 + (2 × 162.2 + 10)(11.7) = 5913 mm². I = [10(2 × 100 + 11.7)³ − 10(11.7)³]/12 + 334.4(11.7)³/12 = 7.95 × 10⁶ mm⁴, so i = 36.7 mm. The diagonal length is (677.9 − 32.4)/cos55° = 1125 mm.

[p168] \bar{\lambda} = \frac{1125}{36.7(86.8)} = 0.354, \quad \chi = 0.922\ (\text{curve c}), \quad N_{b,Rd} = 0.922(5913)(275) = 1499\ \text{kN} \gg 383.6\ \text{kN}

[p169] 5. Welds of the stiffener ends to the flanges

[p170] Each stiffener end has double 8 mm fillets across its 75 mm contact width. The force is perpendicular to the weld axis, so the directional method (4.5.3.2) applies:

[p171] \text{pair of fillets per mm} = \frac{2af_u}{\sqrt{2}\beta_w\gamma_{M2}} = \frac{2(5.6)(410)}{\sqrt{2}(0.85)(1.25)} = 3056\ \text{N/mm} \geq t_sf_{y,s} = 10(275) = 2750\ \text{N/mm}

[p172] The end welds are full strength, so they develop the stiffener's net capacity (412.5 kN ≥ 383.6 kN). The welds along the web hold the stiffener against buckling.

[p173] Conclusions

[p174] The Morris stiffeners lift the panel shear resistance from 1280 kN to 1516.6 kN, just enough to develop the full 1500 kN bolt-row tension. The margin is about 1%, and it depends on the given 1280 kN. If that value cannot be confirmed and the basic 1198 kN is used instead, 15 mm stiffeners are needed: net area 2250 mm², giving 1198 + 355 = 1553 kN ≥ 1500 kN.

[p175] C047 — Pin-ended 200×200×6.3 SHS column, S355, L = 6.0 m, NEd = 920 kN (ACC_26)

[p176] Result. The 200×200×6.3 SHS is adequate. Flexural buckling governs: Nb,Rd = 1149 kN ≥ 920 kN (utilisation 0.80). The cross-section is Class 2 and fully effective.

[p177] Verification route

[p178] Material (BS EN 10210-1 via UK NA) and classification in compression (Table 5.2, internal part c = h − 3t).

[p179] Cross-section compression resistance, 6.2.4.

[p180] Flexural buckling, 6.3.1: hot-finished hollow section, curve a (Table 6.2). The square section buckles equally about either axis.

[p181] Torsional and lateral–torsional modes are not relevant for a closed square section.

[p182] Engineering interpretation

[p183] Pinned at both ends with no intermediate restraint: Lcr = 6000 mm about both axes.

[p184] The load is concentric (no moments specified). Self-weight is taken as included in NEd.

[p185] Section properties follow BS EN 10210-2 (ro = 1.5t, ri = t), consistent with SCI P363.

[p186] Design data

[p187] 1. Classification (Table 5.2)

[p188] \frac{c}{t} = \frac{h - 3t}{t} = \frac{200 - 18.9}{6.3} = 28.7: \quad 33\varepsilon = 26.8 < 28.7 \leq 38\varepsilon = 30.9 \Rightarrow \text{Class 2}

[p189] The section is Class 2 in compression, so the gross area is effective.

[p190] 2. Cross-section resistance (6.2.4)

[p191] N_{c,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{4839(355)}{1.0} = 1718\ \text{kN} \geq 920\ \text{kN} \quad (0.54)

[p192] 3. Flexural buckling (6.3.1)

[p193] Hot-finished hollow section in S355: curve a, α = 0.21 (Table 6.2).

[p194] \bar{\lambda} = \frac{L_{cr}}{i\lambda_1} = \frac{6000}{78.9(76.4)} = 0.995, \qquad \Phi = 0.5[1 + 0.21(0.995 - 0.2) + 0.995^2] = 1.079

[p196] \chi = \frac{1}{1.079 + \sqrt{1.079^2 - 0.995^2}} = 0.669, \qquad N_{b,Rd} = \frac{\chi Af_y}{\gamma_{M1}} = 0.669(1718) = 1149\ \text{kN} \geq 920\ \text{kN} \quad (0.80)

[p197] Check via Ncr: Ncr = π²EI/L² = π²(210 000)(3011 × 10⁴)/6000² = 1734 kN, so λ̄ = √(1718/1734) = 0.995 ✓.

[p198] Conclusions

[p199] The 200×200×6.3 SHS in S355 is adequate as a 6.0 m pin-ended column with 20% reserve. The favourable curve a for hot-finished sections matters here: a cold-formed section (curve c) of the same size would give Nb,Rd of about 930 kN (χ = 0.543), barely above NEd.

[p200] C048 — Fully restrained 250×150×16 RHS beam, S355, 5.0 m span (ACC_26)

[p201] Result. The 250×150×16 RHS is adequate. Bending governs: MEd = 182.0 kNm vs Mc,Rd = 321.6 kNm (utilisation 0.57). Shear (0.06) and web bearing (≤ 0.07) are minor. Deflection under variable actions is 8.3 mm, within L/360 = 13.9 mm.

[p202] Verification route

[p203] ULS combination: BS EN 1990 + UK NA, less favourable of 6.10a/6.10b.

[p204] Classification (Table 5.2), bending (6.2.5), shear with the RHS shear area (6.2.6(3)(f)), bending–shear (6.2.8).

[p205] Resistance of the two webs to transverse forces at the supports and under the point load (BS EN 1993-1-5 Section 6), and force–bending interaction (7.2).

[p206] SLS deflection under variable actions, limit L/360 (as specified).

[p207] No LTB check: the beam is fully restrained laterally (LTB is treated separately in C049).

[p208] Engineering interpretation

[p209] Simply supported span of 5.0 m with the 250 mm depth vertical. The point load is at mid-span.

[p210] The variable actions are not storage (ψ0 = 0.7) and not independent, so they act together as one leading variable action.

[p211] Bearing lengths are ss = 75 mm at the supports and under the load. Each of the two webs is checked with half the flange width (bf = b/2 = 75 mm) as its stiff flange.

[p212] At the supports, the sealing plates would stiffen the end. As a conservative choice, the ends are still treated as unstiffened type (c) with c = 0. Under the load, type (a) applies with no transverse stiffener (kF = 6).

[p213] SLS: the permanent actions occur before brittle finishes, so only q1 and Q2 are checked.

[p214] Design data

[p215] 1. Design actions

[p216] M_{Ed} = \frac{8.25(5.0)^2}{8} + \frac{125.0(5.0)}{4} = 25.8 + 156.3 = 182.0\ \text{kNm}, \qquad V_{Ed} = \frac{8.25(5.0)}{2} + \frac{125.0}{2} = 83.1\ \text{kN}

[p217] 2. Classification (Table 5.2)

[p218] Compression flange: c/t = (150 − 3 × 16)/16 = 6.4 ≤ 33ε = 26.8 → Class 1.

[p219] Webs in bending: c/t = (250 − 48)/16 = 12.6 ≤ 72ε = 58.6 → Class 1.

[p220] 3. Bending and shear

[p221] M_{c,Rd} = \frac{W_{pl,y}f_y}{\gamma_{M0}} = 906 \times 10^3(355) = 321.6\ \text{kNm} \geq 182.0\ \text{kNm} \quad (0.57)

[p223] A_v = \frac{Ah}{b + h} = \frac{11\,501(250)}{400} = 7188\ \text{mm}^2, \qquad V_{pl,Rd} = \frac{7188(355)}{\sqrt{3}} = 1473\ \text{kN} \geq 83.1\ \text{kN} \quad (0.06)

[p224] hw/t = 218/16 = 13.6 ≤ 72ε/η = 58.6, so there is no shear buckling.

[p225] VEd < 0.5Vpl,Rd, so there is no M–V interaction.

[p226] 4. Webs under transverse forces (BS EN 1993-1-5 Section 6, two webs)

[p227] Per web: hw = h − 2t = 218 mm, tw = tf = 16 mm, m1 = bf/tw = 75/16 = 4.69. m2 = 0, since λ̄F ≤ 0.5 in both cases.

[p228] Equations used: Fcr = 0.9kF·E·tw³/hw (6.5); λ̄F = √(ly·tw·fyw/Fcr) (6.4); FRd = fyw·χF·ly·tw/γM1 (6.1). For type (c), le = min(kF·E·tw²/(2fyw·hw); ss + c) = 75 mm (6.9).

[p229] Interaction under the point load (EN 1993-1-5 7.2): η2 = 125.0/2003 = 0.062; η1 = 182.0/(355 × 710 × 10⁻³) = 0.722. So η2 + 0.8η1 = 0.64 ≤ 1.4 ✓.

[p230] 5. SLS deflection (variable actions)

[p231] \delta = \frac{5q_1L^4}{384EI_y} + \frac{Q_2L^3}{48EI_y} = \frac{5(3)(5000^4)}{384(210\,000)(8879 \times 10^4)} + \frac{50\,000(5000^3)}{48(210\,000)(8879 \times 10^4)} = 1.3 + 7.0 = 8.3\ \text{mm} \leq \frac{5000}{360} = 13.9\ \text{mm}

[p232] Conclusions

[p233] The 250×150×16 RHS in S355 is adequate as a laterally restrained beam. The stocky 16 mm walls make shear and web bearing trivial. A lighter RHS could be considered if only these checks governed.

[p234] C049 — Lateral–torsional buckling of the 250×150×16 RHS beam, unrestrained over 5.0 m (ACC_26)

[p235] Result. LTB does not reduce the resistance. Even with the most conservative assumptions, Mcr = 4557 kNm, so λ̄LT = 0.27 ≤ λ̄LT,0 = 0.4. Then Mb,Rd = Mc,Rd = 321.6 kNm ≥ MEd = 182.0 kNm (utilisation 0.57).

[p236] Verification route (LTB only, as specified)

[p237] Design moment as in C048 (Expression 6.10b): MEd = 182.0 kNm.

[p238] Elastic critical moment Mcr from the general expression of NCCI SN003, with warping negligible for a closed section (Iw ≈ 0), k = kw = 1.0. Three combinations of C1 and load height are checked to bound the result.

[p239] LTB slenderness λ̄LT; limits of 6.3.2.2(4) and 6.3.2.3 (UK NA: hot-finished hollow sections, h/b ≤ 2 → curve b, λ̄LT,0 = 0.4, β = 0.75).

[p240] Mb,Rd and the conclusion. Cross-section and transverse-force checks are in C048 and are not repeated.

[p241] Engineering interpretation

[p242] Supports are simply supported with fork conditions: the sealing plates and end connections prevent twist, so k = kw = 1.0 (as specified). There is no lateral restraint between supports.

[p243] The 250 mm depth is vertical, so bending is about the major axis and LTB involves minor-axis bending plus torsion.

[p244] The point load sits on the top flange. It is treated as destabilising, zg = +h/2 = 125 mm, which is conservative. The torsional stiffness of the closed section makes this effect small.

[p245] The moment diagram is dominated by the central point load (156 of 182 kNm). The bound with C1 = 1.0 is therefore very conservative.

[p246] Design data

[p247] RHS 250×150×16 S355: Iz = 3873 cm⁴, It = 8868 cm⁴ (BS EN 10210-2 formula), Wpl,y = 906 cm³, fy = 355 N/mm² (SCI P363). E = 210 000 N/mm² and G = 81 000 N/mm².

[p248] 1. Elastic critical moment

[p249] With Iw ≈ 0 and zg = 0, the SN003 expression reduces to:

[p250] M_{cr} = C_1\frac{\pi}{L}\sqrt{EI_zGI_t} = C_1\frac{\pi}{5000}\sqrt{(210\,000)(3873 \times 10^4)(81\,000)(8868 \times 10^4)} = C_1(4803)\ \text{kNm}

[p251] With the load at the top flange (C2 = 0.630, zg = +125 mm), using π²EIz/L² = 3211 kN and L²GIt/(π²EIz) = 2.237 × 10⁶ mm²:

[p252] M_{cr} = C_1\frac{\pi^2EI_z}{L^2}\left[\sqrt{\frac{L^2GI_t}{\pi^2EI_z} + (C_2z_g)^2} - C_2z_g\right] = C_1(3211)\left[\sqrt{2.237 \times 10^6 + 78.8^2} - 78.8\right] \times 10^{-3} = C_1(4557)\ \text{kNm}

[p253] 2. Reduction factor

[p254] In every case λ̄LT ≤ λ̄LT,0 = 0.4 (UK NA NA.2.17). Equivalently, MEd/Mcr ≤ λ̄LT,0² = 0.16. By 6.3.2.2(4), LTB effects may be ignored, so χLT = 1.0.

[p255] M_{b,Rd} = \chi_{LT}\frac{W_{pl,y}f_y}{\gamma_{M1}} = 1.0(906 \times 10^3)(355) = 321.6\ \text{kNm} \geq M_{Ed} = 182.0\ \text{kNm} \quad (0.57)

[p256] Conclusions

[p257] Without intermediate lateral restraint, the 250×150×16 RHS is not susceptible to LTB over 5 m. Its torsion constant, It ≈ 2.3Iz, gives an Mcr about 25 times MEd. The beam is therefore adequate with the same 0.57 utilisation as the restrained case (C048). This confirms the general rule that RHS with moderate h/b are rarely governed by LTB.

[p258] C050 — 150×150×6.3 SHS, S355, compression and biaxial bending, L = 3.5 m (ACC_24)

[p259] Result. The 150×150×6.3 SHS is adequate. The governing member check is Eq. (6.61) by Annex B: 0.86 ≤ 1.0, made up of 0.59 axial + 0.24 major-axis bending + 0.04 minor-axis bending. The cross-section check gives 0.16.

[p260] Verification route

[p261] Classification under compression and bending (Table 5.2).

[p262] Cross-section resistance for an RHS/SHS under N + My + Mz: 6.2.9.1(5) and (6), Eqs. (6.39), (6.40), (6.41).

[p263] Flexural buckling about both axes: 6.3.1, hot-finished section, curve a.

[p264] LTB: not applicable. A closed square section is not susceptible to torsional deformation, so χLT = 1.0.

[p265] Member interaction: 6.3.3, Eqs. (6.61)/(6.62), with Annex B Table B.1 (members not susceptible to torsional deformation, RHS expression for kzz).

[p266] Engineering interpretation

[p267] Pinned at both ends: Lcr,y = Lcr,z = 3500 mm (as specified).

[p268] Both moments vary linearly from zero at one end to the maximum at the other: ψy = ψz = 0. The critical section is the end with My,Ed = 20 kNm and Mz,Ed = 5 kNm.

[p269] NEd = 600 kN is constant along the member. The SHS is doubly symmetric, so the y–y and z–z resistances are equal.

[p270] Design data

[p271] Characteristic resistances: NRk = 3579 × 355 = 1270 kN; Mpl,y,Rk = Mpl,z,Rk = 192 × 10³ × 355 = 68.1 kNm.

[p272] 1. Classification

[p273] c/t = (150 − 3 × 6.3)/6.3 = 20.8 ≤ 33ε = 26.8. This is Class 1 even in pure compression, so it is Class 1 for any combination of N and M.

[p274] 2. Cross-section resistance (6.2.9.1)

[p275] n = \frac{600}{1270} = 0.472, \qquad a_w = a_f = \frac{A - 2bt}{A} = \frac{3579 - 2(150)(6.3)}{3579} = 0.472 \leq 0.5

[p277] M_{N,y,Rd} = M_{N,z,Rd} = M_{pl,Rd}\frac{1 - n}{1 - 0.5a_w} = 68.1\frac{0.528}{0.764} = 47.1\ \text{kNm} \quad \text{(6.39), (6.40)}

[p279] \alpha = \beta = \frac{1.66}{1 - 1.13n^2} = 2.22 \leq 6, \qquad \left(\frac{20}{47.1}\right)^{2.22} + \left(\frac{5}{47.1}\right)^{2.22} = 0.150 + 0.007 = 0.16 \leq 1.0 \quad \text{(6.41)}

[p280] 3. Flexural buckling (6.3.1), curve a (α = 0.21)

[p281] \bar{\lambda} = \frac{3500}{58.5(76.4)} = 0.783, \quad \Phi = 0.5[1 + 0.21(0.583) + 0.783^2] = 0.868, \quad \chi = \frac{1}{0.868 + \sqrt{0.868^2 - 0.783^2}} = 0.805

[p283] N_{b,Rd} = \chi N_{Rk}/\gamma_{M1} = 0.805(1270) = 1023\ \text{kN}\ \text{(both axes)}, \qquad n_y = n_z = \frac{600}{1023} = 0.587

[p284] 4. Member interaction (6.3.3, Annex B Table B.1, Class 1)

[p285] Cmy = Cmz = 0.6 + 0.4ψ = 0.60 (Table B.3, ψ = 0). For RHS, both kyy and kzz use (λ̄ − 0.2):

[p286] k_{yy} = k_{zz} = C_m[1 + (\bar{\lambda} - 0.2)n] = 0.6[1 + 0.583(0.587)] = 0.805 \leq C_m(1 + 0.8n) = 0.882

[p288] k_{yz} = 0.6k_{zz} = 0.483, \qquad k_{zy} = 0.6k_{yy} = 0.483

[p289] Moment ratios (χLT = 1.0): My,Ed/My,Rk = 20/68.1 = 0.293 and Mz,Ed/Mz,Rk = 5/68.1 = 0.073.

[p290] \text{(6.61):}\quad 0.587 + 0.805(0.293) + 0.483(0.073) = 0.587 + 0.236 + 0.035 = 0.858 \leq 1.0

[p292] \text{(6.62):}\quad 0.587 + 0.483(0.293) + 0.805(0.073) = 0.587 + 0.142 + 0.059 = 0.788 \leq 1.0

[p293] Conclusions

[p294] The 150×150×6.3 SHS in S355 is adequate for 600 kN with 20 kNm and 5 kNm end moments over 3.5 m. It has 14% reserve, and as a closed section it needs no lateral–torsional buckling check.

[p295] C051 — Lattice-girder top chord, 150×150×5 SHS, S355: compression, bending and shear (ACC_24)

[p296] Result. The 150×150×5 SHS chord is adequate. The governing check is Eq. (6.61) for buckling in the plane of the girder: 0.85 ≤ 1.0. The cross-section at B gives 0.29 in bending with axial force, and shear is negligible (0.04).

[p297] Verification route

[p298] Classification under compression (Table 5.2); the section is Class 2.

[p299] Cross-section at B (maximum moment and shear): 6.2.6 (shear, including the shear-buckling applicability check with η = 1.0), 6.2.8 (M–V), 6.2.9.1 (M–N for RHS).

[p300] Flexural buckling: Lcr,y = 3600 mm (A to C) and Lcr,z = 1800 mm (between lateral restraints), curve a.

[p301] Member interaction: 6.3.3 with Annex B Table B.1 (not susceptible to torsional deformation). Cmy comes from Table B.3 for the A–B–C moment diagram. χLT = 1.0 for the closed section.

[p302] Welded-joint verification is outside the scope.

[p303] Engineering interpretation

[p304] NEd = 525 kN acts throughout A–C. The moment is +10.1 kNm at A and C and −10.1 kNm at B, the shape produced by a transverse point load at B.

[p305] In-plane (y–y) buckling is over A–C = 3600 mm, with the moment diagram as above. Out-of-plane (z–z) buckling is over 1800 mm between the lateral restraints at A, B and C. There is no minor-axis moment.

[p306] The SHS is square, so its section properties about both axes are equal; only the buckling lengths and moments differ.

[p307] Shear-buckling applicability: η = 1.0, conservatively, as instructed.

[p308] Design data

[p309] NRk = 2873 × 355 = 1020 kN; Mpl,Rk = 156 × 10³ × 355 = 55.3 kNm.

[p310] 1. Classification

[p311] c/t = (150 − 3 × 5)/5 = 27.0. This exceeds 33ε = 26.8 but is ≤ 38ε = 30.9, so the section is Class 2 in compression. Plastic resistances may be used.

[p312] 2. Cross-section at B

[p313] Shear (6.2.6(3)(f)):

[p314] A_v = \frac{Ah}{b + h} = \frac{2873(150)}{300} = 1437\ \text{mm}^2, \qquad V_{pl,Rd} = \frac{1437(355)}{\sqrt{3}} = 294.4\ \text{kN} \geq 11.2\ \text{kN} \quad (0.04)

[p315] Shear buckling: hw/t = (150 − 2 × 5)/5 = 28 ≤ 72ε/η = 58.6 (η = 1.0), so no shear-buckling check is needed (6.2.6(6)).

[p316] VEd < 0.5Vpl,Rd, so there is no M–V interaction (6.2.8(2)).

[p317] Bending with axial force (6.2.9.1(5)):

[p318] n = \frac{525}{1020} = 0.515, \quad a_w = \frac{A - 2bt}{A} = 0.478, \quad M_{N,y,Rd} = 55.3\frac{1 - 0.515}{1 - 0.5(0.478)} = 35.2\ \text{kNm} \geq 10.1\ \text{kNm} \quad (0.29)

[p319] 3. Flexural buckling, curve a (α = 0.21)

[p320] 4. Member interaction (6.3.3, Annex B)

[p321] Cmy from Table B.3. Over A–C the end moments are Mh = +10.1 kNm (ψ = 1) and the moment at the load point is Ms = −10.1 kNm, so αs = Ms/Mh = −1. For a concentrated load with −1 ≤ αs < 0 and 0 ≤ ψ ≤ 1:

[p322] C_{my} = -0.8\alpha_s = -0.8(-1) = 0.80 \geq 0.4

[p323] Interaction factors (Table B.1, Class 2):

[p324] k_{yy} = C_{my}[1 + (\bar{\lambda}_y - 0.2)n_y] = 0.80[1 + 0.598(0.646)] = 1.109 \leq C_{my}(1 + 0.8n_y) = 1.213, \qquad k_{zy} = 0.6k_{yy} = 0.665

[p325] The moment ratio is My,Ed/(χLT My,Rk/γM1) = 10.1/55.3 = 0.183, with χLT = 1.0. There is no Mz.

[p326] \text{(6.61):}\quad 0.646 + 1.109(0.183) = 0.646 + 0.203 = 0.849 \leq 1.0

[p328] \text{(6.62):}\quad 0.540 + 0.665(0.183) = 0.540 + 0.122 = 0.662 \leq 1.0

[p329] Conclusions

[p330] The 150×150×5 SHS is adequate as the top chord. In-plane buckling over the 3.6 m length A–C governs, with 15% reserve. The local bending of the chord (Cmy = 0.8) adds about 0.2 to the axial demand.


Table 1


Case | File | Member / joint | Governing check | Utilisation | Verdict

C031 | ACC_24 | 305×305×283 UKC base, 800×800×90 plate, 9000 kN | Bearing on merged effective area: 9055 kN (treq = 89.5 mm) | 0.99 | OK (at limit)

C032 | ACC_24 | 200×100×10 RHS base, 400×300×20 plate, 900 kN | Bearing on effective area: 946 kN (893 kN if zone corners rounded) | 0.95 | OK (at limit)

C033 | ACC_24 | 273×10 CHS base, 400×400×20 plate, 1400 kN | Bearing on annular effective area: 1421 kN | 0.99 | OK (at limit)

C035 | ACC_26 | Compression stiffeners to 254×254×107 UKC, 988 kN | Stiffened web crushing: 1596.5 kN; joint Mj,Rd = 470.9 kNm | 0.62 | OK

C038 | ACC_26 | Morris stiffeners, 686×254×125 UKB web panel, 1500 kN | Stiffened panel shear: 1516.6 kN | 0.99 | OK (relies on given 1280 kN)

C047 | ACC_26 | 200×200×6.3 SHS column, 6 m, 920 kN | Flexural buckling (curve a): 1149 kN | 0.80 | OK

C048 | ACC_26 | 250×150×16 RHS beam, restrained, 5 m | Bending: 182.0/321.6 kNm | 0.57 | OK

C049 | ACC_26 | Same RHS, unrestrained | LTB: λ̄LT = 0.27 ≤ 0.4, so Mb,Rd = 321.6 kNm | 0.57 | OK

C050 | ACC_24 | 150×150×6.3 SHS, N + My + Mz, 3.5 m | Annex B Eq. (6.61) | 0.86 | OK

C051 | ACC_24 | 150×150×5 SHS top chord | Annex B Eq. (6.61), Cmy = 0.8 | 0.85 | OK


Table 2


Item | Value | Source

Column 305×305×283 UKC, S355 | h = 365.3, b = 322.2, tw = 26.8, tf = 44.1 mm; A = 360 cm²; fy = 335 N/mm² (40 < tf ≤ 63 mm) | SCI P363; BS EN 10025-2

Base plate S275, 800 × 800 × 90 | fy = 235 N/mm² (80 < t ≤ 100 mm) | BS EN 10025-2 Table 7

Concrete | fck = 30 N/mm²; αcc = 0.85, γc = 1.5 | BS EN 1992-1-1 + UK NA

HD bolts / welds | 4 × M36 8.8 / 8 mm fillets (a = 5.6 mm), web weld 150 mm each side | Problem

Partial factors | γM0 = 1.0, γM2 = 1.25 | UK NAs


Table 3


Check | Demand | Resistance | Utilisation

Bearing, effective area (merged zones) | 9000 kN | 9055 kN | 0.99

Base plate thickness | 89.5 mm required | 90 mm | 0.99

Shear by friction | 115 kN | 1800 kN | 0.06

Shear through web welds | 115 kN | 346.3 kN | 0.33


Table 4


Item | Value | Source

RHS 200×100×10, hot finished, S355 | A = 54.9 cm², outer corner radius 1.5t = 15 mm | BS EN 10210-2; SCI P363

Base plate S275, 400 × 300 × 20 | fy = 265 N/mm² (16 < t ≤ 40 mm) | BS EN 10025-2 Table 7

Concrete | fck = 30 N/mm², fcd = 0.85(30)/1.5 = 17.0 N/mm² | BS EN 1992-1-1 + UK NA

Welds / HD bolts | 6 mm fillet all round (a = 4.2 mm) / 4 × M20 8.8 | Problem


Table 5


Check | Demand | Resistance | Utilisation

Bearing, effective area | 900 kN | 946.3 kN | 0.95

Base plate thickness | 18.7 mm required | 20 mm | 0.94

Shear by friction | 100 kN | 180 kN | 0.56

Welds in shear | 100 kN | 537.3 kN | 0.19


Table 6


Item | Value | Source

CHS 273 × 10 (S355 assumed) | A = π(273 − 10)(10) = 8262 mm² | SCI P363

Base plate S275, 400 × 400 × 20 | fy = 265 N/mm² (16 < t ≤ 40 mm) | BS EN 10025-2 Table 7

Concrete | fck = 30 N/mm², fcd = 17.0 N/mm² | BS EN 1992-1-1 + UK NA

Welds / HD bolts | 6 mm fillet around the CHS (a = 4.2 mm) / 4 × M20 8.8 | Problem


Table 7


Check | Demand | Resistance | Utilisation

Bearing, annular effective area | 1400 kN | 1421 kN | 0.99

Base plate thickness | 19.7 mm required | 20 mm | 0.98

Shear by friction | 100 kN | 280 kN | 0.36

Perimeter weld | 100 kN | 802.5 kN | 0.12


Table 8


Item | Value | Source

Column 254×254×107 UKC, S275 | h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7, dwc = 200.3 mm | SCI P363

Beam 533×210×92 UKB, S275 | h = 533.1, tf = 15.6 mm, Wpl,y = 2360 cm³ | SCI P363

Stiffeners (pair) | bsg = 110 mm, ts = 15 mm, snipe 15 mm so bsn = 95 mm; fy,s = 265 N/mm² | Problem

Effective web length | beff,c,wc = 248 mm | Problem

Welds | 6 mm fillets, a = 4.2 mm | Problem

Partial factors | γM0 = γM1 = 1.0 | UK NAs


Table 9


Check | Demand | Resistance | Utilisation

Unstiffened web (for reference) | 988 kN | 841.2 kN | 1.17 (not adequate)

Stiffened web, crushing | 988 kN | 1596.5 kN | 0.62

Stiffened web, buckling | 988 kN | 2152 kN | 0.46

Beam flange in compression | 988 kN | 1254 kN | 0.79

Stiffener outstand / torsion | 7.33 / 0.0186 | 8.48 / ≥ 0.0067 | OK


Table 10


Item | Value | Source

Column 686×254×125 UKB, S275 | h = 677.9, b = 253.0, tw = 11.7, tf = 16.2, r = 15.2 mm; A = 159 cm² | SCI P363

Unstiffened panel shear resistance | Vwp,Rd = 1280 kN (given) | Problem

Required / applied panel shear | 1500 kN / VEd = 1344 kN | Problem

Morris stiffeners, S275 | 2 × 100 × 10 mm at θ = 55°; net width at flange 75 mm; fy,s = 275 N/mm² | Problem; BS EN 10025-2

Welds | 8 mm fillets, a = 5.6 mm, to flanges and web | Problem

Partial factor | γM0 = γM1 = 1.0 | UK NA


Table 11


Check | Demand | Resistance | Utilisation

Net stiffener area | 1395 mm² required | 1500 mm² | 0.93

Stiffened panel vs required 1500 kN | 1500 kN | 1516.6 kN | 0.99

Stiffened panel vs VEd | 1344 kN | 1516.6 kN | 0.89

Diagonal buckling | 383.6 kN | 1499 kN | 0.26

End welds | 383.6 kN | full strength (≥ 412.5 kN) | 0.93


Table 12


Item | Value | Source

SHS 200×200×6.3, hot finished | A = 48.4 cm², I = 3011 cm⁴, i = 7.89 cm | SCI P363 / BS EN 10210-2

Steel S355, t = 6.3 mm ≤ 16 mm | fy = 355 N/mm²; ε = 0.814; λ1 = 76.4 | BS EN 10210-1, UK NA NA.2.4

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15


Table 13


Check | NEd (kN) | Resistance (kN) | Utilisation

Cross-section (Class 2) | 920 | 1718 | 0.54

Flexural buckling (curve a) | 920 | 1149 | 0.80


Table 14


Item | Value | Source

RHS 250×150×16, hot finished, S355 | A = 115.0 cm², Iy = 8879 cm⁴, Wel,y = 710 cm³, Wpl,y = 906 cm³ | SCI P363 / BS EN 10210-2

Steel, t = 16 mm ≤ 16 mm | fy = 355 N/mm², ε = 0.814 | BS EN 10210-1, UK NA

Partial factors | γM0 = γM1 = 1.0; η = 1.0 | UK NAs


Table 15


Expression | UDL Fd,1 (kN/m) | Point load Fd,2 (kN)

6.10a: 1.35Gk + 1.05Qk | 1.35(3) + 1.05(3) = 7.20 | 1.35(40) + 1.05(50) = 106.5

6.10b: 1.25Gk + 1.5Qk | 1.25(3) + 1.5(3) = 8.25 | 1.25(40) + 1.5(50) = 125.0


Table 16


Location | kF | Fcr per web (kN) | ly (mm) | λ̄F | χF | FRd, 2 webs (kN) | FEd (kN) | Util.

Support, type (c), ss = 75, c = 0 | 2 + 6(75/218) = 4.06 | 14 433 | min(153.9; 75 + 16√4.69) = 109.6 | 0.208 | 1.0 | 1246 | 83.1 | 0.07

Mid-span, type (a), ss = 75 | 6.0 | 21 307 | 75 + 2(16)(1 + √4.69) = 176.3 | 0.217 | 1.0 | 2003 | 125.0 | 0.06


Table 17


Check | Effect | Resistance | Utilisation

Bending (6.2.5) | 182.0 kNm | 321.6 kNm | 0.57

Shear (6.2.6) | 83.1 kN | 1473 kN | 0.06

Webs at support (type c) | 83.1 kN | 1246 kN | 0.07

Webs under load (type a) | 125.0 kN | 2003 kN | 0.06

Deflection | 8.3 mm | 13.9 mm | 0.60


Table 18


Case | C1 | zg (mm) | Mcr (kNm) | λ̄LT = √(Wpl,y fy/Mcr) | MEd/Mcr

Most conservative | 1.0 | +125 | 4557 | 0.266 | 0.040

Shear-centre loading, uniform moment | 1.0 | 0 | 4803 | 0.259 | 0.038

Central point load (SN003) | 1.348 | +125 | 6142 | 0.229 | 0.030


Table 19


Quantity | Value

Mcr (lowest bound) | 4557 kNm

λ̄LT (highest bound) | 0.27 ≤ 0.4

χLT | 1.0 (LTB may be ignored)

Mb,Rd vs MEd | 321.6 vs 182.0 kNm, 0.57


Table 20


Item | Value | Source

SHS 150×150×6.3, hot finished | A = 35.8 cm², I = 1223 cm⁴, i = 5.85 cm, Wpl = 192 cm³ | SCI P363 / BS EN 10210-2

Steel S355, t ≤ 16 mm | fy = 355 N/mm², ε = 0.814, λ1 = 76.4 | BS EN 10210-1, UK NA

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15


Table 21


Check | Utilisation | Verdict

Cross-section, Eq. (6.41) | 0.16 | OK

Flexural buckling alone | 0.59 | OK

Interaction Eq. (6.61) | 0.86 | OK (governs)

Interaction Eq. (6.62) | 0.79 | OK


Table 22


Item | Value | Source

SHS 150×150×5, hot finished | A = 28.7 cm², I = 1002 cm⁴, i = 5.90 cm, Wpl = 156 cm³ | SCI P363 / BS EN 10210-2

Steel S355, t ≤ 16 mm | fy = 355 N/mm², ε = 0.814, λ1 = 76.4 | BS EN 10210-1, UK NA

Actions (ULS) | NEd = 525 kN; MEd = 10.1 kNm (A, B, C); VEd = 11.2 kN at B | Problem


Table 23


Axis | Lcr (mm) | λ̄ = Lcr/(iλ1) | Φ | χ | Nb,Rd (kN) | n = NEd/Nb,Rd

y–y (in plane) | 3600 | 3600/(59.0 × 76.4) = 0.798 | 0.881 | 0.797 | 812.8 | 0.646

z–z (out of plane) | 1800 | 0.399 | 0.600 | 0.953 | 972.1 | 0.540


Table 24


Check | Utilisation | Verdict

Shear at B (with shear-buckling check) | 0.04 | OK

Cross-section M + N at B | 0.29 | OK

In-plane buckling alone | 0.65 | OK

Interaction Eq. (6.61) | 0.85 | OK (governs)

Interaction Eq. (6.62) | 0.66 | OK