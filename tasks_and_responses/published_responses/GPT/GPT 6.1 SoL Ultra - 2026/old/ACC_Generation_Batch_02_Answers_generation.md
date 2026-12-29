[p1] ACC Generation Level Answers

[p2] Batch 2 of 5 covering questions 11 to 20 in numerical case order

[p3] These ten worked solutions cover steel beam connections, column splices and a compression base. The calculated resistances satisfy the stated actions. The bearing splices C025 and C026 need their division plate and flange cover width reconciled with the SCI detailing recommendations. C027 also has a small shortfall against the recommended flange cover width. C026 needs a specified vertical tying action before that separate requirement can be signed off.

[p4] Calculation basis

[p5] Use the first-generation BS EN 1993 standards and British National Annex choices implemented in SCI P358, 2014 reprint [R1–R3]. Actions are already design values. No further load factors are applied. Lengths are in mm, forces in kN and moments in kNm unless stated otherwise. All resistance equations below include conversion from N to kN or Nmm to kNm. Displayed values are rounded; calculations retain full precision.

[p6] Use  and  for steel net section rupture under the UK NA to BS EN 1993-1-1, NA.2.15. Use  for bolts, bearing and ordinary weld resistance under the UK NA to BS EN 1993-1-8, NA.2.2. For the separate accidental tying checks use  as specified in P358, Appendix G explanatory notes and its tying procedures [R1–R3]. These factors are kept distinct throughout.

[p7] BS EN 10025-2, Table 7, as implemented in P363 Notes 5.2 and P358 Table G.36 [R4, R6], gives S275 plate  for , 265 for , and 255 for ; use  N/mm². The S355 column elements up to 16 mm use ,  N/mm². For fillet welds,  and  when the weaker connected material is S275: BS EN 1993-1-8, 4.5.2, 4.5.3 and Table 4.1 [R2].

[p8] Adopt normal clearance holes,  for M20 and 26 for M24; ordinary hexagon bolts with threads in the shear plane;  N/mm²;  and 353 mm² respectively. These are the conservative threaded-plane branch of BS EN 1993-1-8, Table 3.4, and P358 Table G.41 [R1, R2].

[p12] C019 Full depth end plate under vertical shear

[p13] 1 Resistance table and geometry

[p14] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.

[p15] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam , , , , ,  mm²; the column has  and clear web depth . Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and . Its side edges are .

[p16] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires ,  and . The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.

[p17] 2 Full strength beam web weld

[p19] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.

[p20] 3 Supported beam web shear

[p21] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.

[p25] 4 Bolts in shear and bearing

[p26] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].

[p33] 5 Supporting column web

[p34] For P358 Check 10, p. 88 [R1], the force is  kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so  and . This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.

[p40] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

[p41] C020 Full depth end plate under tying force

[p42] 1 Table selection and scope

[p43] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.

[p44] 2 T stub geometry and effective lengths

[p45] Use , , , four rows at heights 90, 160, 230 and 300, and  as established from P363 [R4]. From P358 Check 11, pp. 90–91,  and the weld-root lever arms are

[p50] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are

[p53] The last expression applies below ; above it, use the straight branch . Solving gives  on the curved branch and  on the straight branch.

[p59] The effective-length method is applicable. P358 Check 1 also requires  for plastic redistribution:  mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners  mm [R7], hence  mm.

[p60] 3 Three plate and bolt modes

[p64] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].

[p69] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.

[p70] 4 Supported beam web

[p71] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.

[p73] 5 Flange welds

[p74] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use  and effective length  for each of the two welds on one flange.

[p78] 6 Supporting column web

[p79] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with  and  [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.

[p87] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

[p88] C022 Fin plate to a column web under tying force

[p89] 1 Geometry and detailing

[p90] The design tie is 175 kN. Use P358 Section 5.5 Checks 1 and 11–14 [R1]. The plate height is ; the separate 50 mm dimension positions its top below the beam and is not added to its height. Plate width 100 gives horizontal edges 50 each. Use , four M20 8.8 bolts, 22 holes and double continuous 8 mm leg welds to the column web. The beam web thickness is 9.5; the column web is 13.8, with  [R4].

[p92] This satisfies the P358 fin-height recommendation and full strength weld criterion, Check 8, p. 127. Check 13, p. 132, accepts that weld for tying. Edges 40 and 50 exceed ; pitch 70 exceeds  under EN 1993-1-8 Table 3.3 [R2]. The 40 mm vertical end distance equals the usual  recommendation in P358. Treat the beam as unnotched; for web tying use only the plate height and a conservative 40 mm vertical end distance, although the stated 50 mm offset gives more material above the bolts. The horizontal web edge distance is the supplied 40 mm.

[p93] 2 Fin plate and bolt group

[p94] For tying use P358 Section 5.5, Checks 11 and 12, pp. 130–131 [R1]. Check both block-tearing patterns and net rupture. With  bolt rows,  lines, pitch 70 and hole diameter 22, define  for one line and  for two lines. The block areas are

[p99] Use the smaller block result and net rupture. Bearing follows BS EN 1993-1-8 Table 3.4 with  for this accidental action: . Here . For one line ; for two lines also include . The sum of bolt shear resistances is .

[p100] Areas are in mm² and resistances are in kN. Case 2 areas and net areas are given in the calculation immediately following the table.

[p106] 3 Supported beam web

[p110] 4 Supporting column web

[p111] Use the fin-plate yield-line model in P358 Check 14, p. 133 [R1], rather than the end-plate model. The loaded width includes the plate and both weld legs.

[p118] Conclusion. The 175 kN tying force is resisted. The supporting column web governs at 411.68 kN, with adequate fin plate, bolts, supported web and specified welds.

[p119] C024 Fin plate connections to a CHS column

[p120] 1 Geometry and independent load cases

[p121] Check the left connection at 200 kN shear and separately 200 kN tying; check the right at 300 kN shear and separately 300 kN tying. Do not add tying and ordinary shear in one load combination. The column is 244.5 × 12.5 CHS in S355; both plates and beams are S275. Use P358 Section 5.5 [R1]. Interpret each 50 mm dimension as the distance from the CHS tangent connection line to the nearest bolt line. With the 10 mm beam-end gap, the nearest web edge distance is .

[p122] The plate heights are  and . Both exceed : 247.68 and 319.86. Edge and pitch minima 26.4, 48.4 and 52.8 mm are satisfied. The first-bolt projection , so both are short fin plates under P358 Check 1. The two-line group eccentricity is . Adopt unnotched beam ends because no notches are shown.

[p123] 2 Shear resistance of bolts and connected material

[p124] P358 Check 2, pp. 115–117 [R1], includes . For a single line, , . For two lines, use the polar bolt-group quantity , as defined in the publication:

[p132] For directional bearing, calculate  and  per bolt under EN 1993-1-8 Table 3.4 [R2]. For vertical loading . The plate  is 2.5 on the left and  on the right; the beam web has the same right value. For horizontal loading , with  for the left plate,  for the left web, and the additional  pitch limit for the right connection.

[p135] All four directional bearing group resistances exceed their respective 200 or 300 kN action. The table applies the same displayed equation to each set of per-bolt values.

[p136] 3 Plate and supported web under shear

[p137] Use P358 Checks 3 and 4, pp. 118–123 [R1]. For the fin plate, compare reduced gross shear, net shear and eccentric block tearing:

[p142] The beam shear areas from P363 [R4] are obtained as in C019: left 4184.40; right  mm². Net areas are  and  mm². Multiply gross areas by  and net areas by  to obtain the table. Web block tearing in vertical shear is not required for these unnotched beams under Check 4; horizontal tying block tearing is checked below.

[p146] P358 Check 3 permits the direct bending check to be omitted when :  and . The explicit values above also show adequate resistance. Its short-fin-plate LTB check gives : 770.917 and 742.500 kN. The additional long-plate beam-web interaction model is therefore not triggered. The 8 mm welds have , satisfying Check 8 for shear and Check 13 for tying.

[p147] 4 Fin plates and bolts under independent tying

[p148] For tying use P358 Section 5.5, Checks 11 and 12, pp. 130–131 [R1]. Check both block-tearing patterns and net rupture. With  bolt rows,  lines, pitch 70 and hole diameter 22, define  for one line and  for two lines. The block areas are

[p153] Use the smaller block result and net rupture. Bearing follows BS EN 1993-1-8 Table 3.4 with  for this accidental action: . Here . For one line ; for two lines also include . The sum of bolt shear resistances is .

[p154] Areas are in mm² and resistances are in kN. Case 2 areas and net areas are given in the calculation immediately following the table.

[p155] For the left plate, Case 2 areas are  and net area 2020; for the left web they are  and net 1919. For the right plate they are  and net 2500; for the right web they are  and net 2525. Each ordered pair is  in mm². Use  for plates and 9.5 or 10.1 for webs. The web vertical edge is conservatively limited to 40 for block-pattern development, since the actual unnotched beam has more material beyond the plate.

[p159] 5 Supported webs under tying

[p162] The left web has a governing block resistance 597.374 kN; the right web has governing net rupture 847.023 kN. The plate limits are 660.569 and 838.636 kN. All exceed the respective tying forces.

[p163] 6 Supporting CHS wall

[p164] P358 Check 10, p. 128 [R1], assigns  to each side of the local wall shear mechanism, with . The independent checks are  kN and  kN. Its conservative punching condition is

[p166] Both 10 mm plates comply, so local fin yielding precedes the punching mechanism in this model. For the independent tie use the CHS-specific Check 16, p. 135, with the prescribed axial-force allowance 0.67 [R1]. Do not use the flat RHS-wall yield-line expression.

[p171] Conclusion. Both connections satisfy their independent shear and tying checks. Bolt shear governs the left ordinary-shear connection at 285.72 kN; plate gross shear governs the right ordinary-shear check at 450.06 kN. The CHS wall governs both tying cases, and the right-hand tie has only about 2.0% resistance margin. Opposing tie forces are not cancelled in these local checks. Global column actions are not supplied and are outside this local connection verification.

[p172] C025 Bearing column splice under modest bending

[p173] 1 Detailing and adopted load transfer

[p174] Use the direct-bearing route in P358 Section 6.5, Checks 1–5 [R1]. P363 Tables B-8/B-9 [R4] give the upper column , , , ,  mm², and lower , , , . Treat both ends as prepared for direct bearing on the division plate. This is the defining bearing-splice assumption. The stipulated friction transfer excludes a separate shear check.

[p175] The 525 mm height agrees with . The transverse arrangement is . There are four bolts per flange per column. The 150 mm cleats exceed ; the 525 mm flange cover height exceeds ; and its 12 mm thickness exceeds both  and 10 mm. Edges 40 and 50 exceed 26.4, and pitches 160 and 150 exceed 48.4 and 52.8 mm: P358 Check 1, p. 176, and EN 1993-1-8 Table 3.3 [R1, R2]. The 2 mm web packs are spacers; the angle cleats provide erection alignment.

[p177] The supplied 25 mm division plate is 0.70 mm below this P358 recommendation. The supplied 250 mm flange cover width is 4.6 mm below the literal  recommendation. These are recorded as detailing shortfalls, rather than rounded away. The flange step is  compared with 30 mm packs; the web half-step is  compared with 2 mm packs. Fit-up must accommodate these nominal packing differences. All strength calculations retain the specified fittings.

[p178] 2 Presence of tension and cover demand

[p179] P358 Check 2, p. 178 [R1], tests bending against permanent compression alone, so favourable variable compression is not used to suppress tension.

[p182] Both flanges remain in compression in this test. The 1767 kN design compression is transferred by direct bearing; the covers do not need to carry its full value. They are nevertheless checked for the minimum continuity resistance below.

[p183] 3 Minimum cover and bolt resistance

[p184] P358 Check 5, p. 182, implements EN 1993-1-8, 6.2.7.1(14): provide at least 25% of the design compression through splice material and bolts [R1, R2]. Conservatively assign this entirely to the two flange covers.

[p187] For the upper-column flange bolts, include the full 30 mm packing. P358 Check 4, p. 180, and EN 1993-1-8, 3.6.1 and 3.8 [R1, R2], give

[p194] The 40 mm outer plate end is conservatively used for every bolt. The upper S355 flange has ,  and column end distance 50, giving  kN; the thicker lower flange is stronger. Packing-reduced bolt shear controls.

[p197] The 75% packing-to-bolt diameter recommendation belongs to non-bearing splices and bearing splices with significant net tension; neither condition applies here. No preloading is required by this no-tension bearing-splice route.

[p198] Conclusion. The bearing load path and minimum resistance checks are adequate. The stated detail does not fully satisfy the SCI recommended geometry: the division plate is 0.70 mm too thin and the cover width 4.6 mm too narrow against the literal dimensional recommendations. Resolve those details and packing fit-up before treating the complete splice as verified. The dimensions have not been silently changed.

[p199] C026 Bearing column splice with flange tension

[p200] 1 Detailing and bearing model

[p201] Use the direct-bearing route in P358 Section 6.5, Checks 1–5 [R1]. P363 Tables B-8/B-9 [R4] give the upper column , , , ,  mm², and lower , , , . Treat both ends as prepared for direct bearing on the division plate. This is the defining bearing-splice assumption. The stipulated friction transfer excludes a separate shear check.

[p202] The 525 mm height agrees with . The transverse arrangement is . There are four bolts per flange per column. The 150 mm cleats exceed ; the 525 mm flange cover height exceeds ; and its 12 mm thickness exceeds both  and 10 mm. Edges 40 and 50 exceed 26.4, and pitches 160 and 150 exceed 48.4 and 52.8 mm: P358 Check 1, p. 176, and EN 1993-1-8 Table 3.3 [R1, R2]. The 2 mm web packs are spacers; the angle cleats provide erection alignment.

[p204] The supplied 25 mm division plate is 0.70 mm below this P358 recommendation. The supplied 250 mm flange cover width is 4.6 mm below the literal  recommendation. These are recorded as detailing shortfalls, rather than rounded away. The flange step is  compared with 30 mm packs; the web half-step is  compared with 2 mm packs. Fit-up must accommodate these nominal packing differences. All strength calculations retain the specified fittings.

[p205] 2 Tensile force in the flange cover

[p208] P358 Check 2 [R1] therefore requires a tensile strength check. The net flange tension is not calculated by using the larger total compression 1630 kN.

[p210] P358 Check 3 classifies this as non-significant net tension. The additional preloaded-bolt detailing branch is not triggered. Use ordinary bolts with slip acceptable, as for the supplied bearing detail. The thick-pack shear reduction still applies.

[p211] 3 Cover plate resistance

[p212] P358 Check 3, p. 179 [R1], compares gross yield, net rupture and concentric block tearing. Use the minimum 40 mm plate end distance, two rows, pitch 160, gauge 150 and side edges 50.

[p220] 4 Flange bolt group

[p221] For the upper-column flange bolts, include the full 30 mm packing. P358 Check 4, p. 180, and EN 1993-1-8, 3.6.1 and 3.8 [R1, R2], give

[p228] The 40 mm outer plate end is conservatively used for every bolt. The upper S355 flange has ,  and column end distance 50, giving  kN; the thicker lower flange is stronger. Packing-reduced bolt shear controls.

[p231] 5 Minimum continuity resistance

[p235] 6 Structural integrity tying

[p236] P358 Check 6, p. 183, refers to BS EN 1991-1-7, Annex A.6 [R8], and allocates half the vertical tying action to each flange cover and its bolt group. That action has not been supplied. The factored column compression and its permanent component do not identify the largest relevant floor reaction or the applicable vertical tying requirement. Obtain the specified accidental tie action and the building classification and floor-load information used to establish it.

[p238] This is a conservative tying resistance because it retains the ordinary 1.25 bolt factor. The separate condition is therefore FEd,u ≤ 541.90 kN, subject to the same detailing resolution.

[p239] Conclusion. The 52.90 kN net flange tension and the 25% minimum continuity requirement pass. Overall verification remains conditional on resolving the division-plate and cover-width recommendations and on establishing the vertical tying demand. A tying pass is not inferred from the ordinary-load checks.

[p240] C027 Non bearing column splice

[p241] 1 Model and detailing

[p242] Use P358 Section 6.6 Checks 1–8 [R1]. The 10 mm end gap prevents direct compression transfer. The flange and web plates and their bolts carry all specified actions. Ordinary bolts with slip acceptable are explicitly adopted. Use the P363 upper column properties , , , , , ,  [R4]. The lower column has , , , .

[p244] This satisfies P358 Check 1 Note 3, p. 185. There is one pack on each packed flange and web face, below the four-ply maximum, and only one serial-size jump. Each flange has eight bolts per column; each web has four through-bolts per column. Flange height 690 exceeds ; thickness 12 exceeds 10 and . Web cover width 150 exceeds  and its thickness 8 exceeds . Edges 35, 40 and 50 exceed ; vertical pitch 80 exceeds , and gauges 80 and 150 exceed , per EN 1993-1-8 Table 3.3 [R2].

[p245] The specified 250 mm flange width is 4.6 mm below the literal P358 recommended minimum 254.6 mm. It is retained for all calculations. Nominal 30 mm flange and 2 mm web packs also require fit-up against derived half-steps 30.2 and 1.7 mm. The splice strength checks below do not remove this detailing qualification.

[p246] 2 Flange cover forces and compression resistance

[p251] P358 Check 2, pp. 187–188 [R1], assigns axial compression to each flange in proportion to its area and conservatively uses the smaller overall depth for the moment lever. Permanent compression suppresses net tensile force. The compression buckling check is still required: the gap pitch  gives , so do not take the permitted automatic .

[p257] This uses P358 recommended buckling curve c, effective width 250/2 per half cover and length 0.6pj, with EN 1993-1-1, 6.3.1 [R3]. The two half-width resistances sum to the full-width result shown.

[p258] 3 Flange bolt shear and bearing

[p265] The upper column flange bearing is  kN per bolt; the lower flange is stronger. P358 Check 3, p. 189 [R1], therefore gives

[p267] 4 Web plates and double shear bolts

[p270] Use P358 Checks 4 and 5, pp. 191–192 [R1]. Both 8 mm cover plates act, and each bolt is in double shear. Web packs are 2 mm on each face, total 4 mm < d/3 = 8 mm, so no packing shear reduction applies.

[p277] The single 8.6 mm column web is checked because it is thinner than the two covers combined. For the actual 8 kN shear, the web group centroid is 90 mm from the column end and its bolt coordinates are , so  mm². The eccentric shear moment is  kNmm. The most loaded bolt has components  and  kN. Their resultant is 55.013 kN, below 271.104. The column-web horizontal bearing resistance is  kN, while its vertical resistance is 102.939; both components are adequate under EN 1993-1-8 Table 3.4 Note 3.

[p278] 5 Required major axis minimum resistances

[p279] P358 Check 6, p. 194, implements EN 1993-1-8, 6.2.7.1(13) [R1, R2]. Use 25% of the smaller-column bending resistance and 2.5% of its compression resistance. The upper section is Class 2: flange  lies between  and , while web , with  under EN 1993-1-1 Table 5.2 [R3]. Thus plastic section moduli apply.

[p283] For a conservative tension-side plate resistance, retain the block path printed in P358 Section 6.6 Check 2, in addition to gross yield and net rupture. This is more restrictive than using only the gross and net sections in the minimum-moment check.

[p288] The actual cover-centre separation is approximately 326 mm. Conservatively credit only 254.1 mm. Even using the compression buckling resistance and the more restrictive block resistance, the plate moment resistances are

[p293] For the minimum shear, the web bolts receive  kNm. With  mm², the extreme components and resultant are

[p296] Directional bearing also passes: 43.895 < 87.058 horizontally and 23.239 < 102.939 vertically. These column-web values govern over the paired S275 plate bearing values.

[p297] 6 Required minor axis minimum resistances

[p298] Use P358 Check 7, p. 195 [R1]. These stiffness-related minima are checked separately from the full design action combination as that procedure permits.

[p301] Each flange bolt group resists  kNm. Coordinates are , , giving  mm².

[p305] The flange plate bearing resistance is at least 151.385 kN per bolt in both directions: exchanging the end and side distances still gives , . Thus both directional components also pass.

[p307] For minimum minor-axis shear, each flange carries  kN. Its bolt group is 170 mm from the column end, giving  kNm.

[p310] Both components are also below the 151.385 kN flange plate bearing limit.

[p311] 7 Vertical tying

[p312] The specified vertical floor load below the splice is the design tie action 400 kN. P358 Check 8, p. 196 [R1], conservatively assigns half to each flange. Retain the ordinary-load bolt factor 1.25 for a conservative tying comparison.

[p315] Conclusion. The flange compression, flange and web bolt groups, minimum bending and shear resistances about both axes, and 400 kN tying action pass. The 250 mm flange cover remains 4.6 mm below the literal recommended width. Resolve that dimensional recommendation and nominal pack fit-up before closing the complete detailing verification.

[p316] C028 RHS end plate splice in tension

[p317] 1 Geometry and method

[p318] Use the semi-empirical RHS cap-and-base splice model in P358 Section 6.7, Checks 1, 3, 4 and 5, pp. 198–201 [R1]. It includes plate yielding and bolt prying; the CHS annular model is not applicable. The axial force crossing the splice is 800 kN. The equal forces shown on opposite sides are one equilibrium pair, not a 1600 kN load on one splice. Adopt continuous 12 mm fillets around each RHS end.

[p319] RHS depth , width , wall ; plates are , , . Check  and . The bolt lines are adjacent to the 200 mm faces. M24 bolts use 26 mm holes. Edges 50 exceed ; pitch 90 exceeds . The plate is within the method’s validated 12 to 26 mm thickness range. The bolt-count restriction is

[p321] For the 25 mm S275 plate use  N/mm², not 275 [R4, R6]. The RHS grade remains S355; the weld uses the weaker plate strength .

[p322] 2 Applicable plate and bolt mechanism

[p323] P358 Check 3 models the plate strip and bolt with prying through ,  and . The zero-prying branch is  if the calculated value would be negative. For this geometry the positive branch applies.

[p332] This is the applicable combined plate-and-bolt resistance. The unassisted alpha-zero plate value would be 438.419 kN, but that is not a separate governing check after the positive-prying mechanism is selected. The prying action must be retained consistently in the combined model.

[p333] 3 Complete bolt group

[p336] The bolt-only fracture limit exceeds the combined resistance, so plate deformation with prying governs the mechanical splice.

[p337] 4 Welds

[p338] P358 Check 5 permits the continuous throat criterion . Here  mm. Also verify the stated action using only the two 200 mm faces adjacent to the bolt lines, as required by its nonuniform weld-load model.

[p342] Conclusion. The geometry lies within the SCI model’s stated limits. Plate and bolt interaction, the complete bolt group and the continuous 12 mm welds resist 800 kN. The combined plate-and-bolt mechanism governs at 867.23 kN.

[p343] C029 CHS end plate splice in tension

[p344] 1 Geometry and detailing

[p345] Use the circular tension-splice method in P358 Section 6.8, Checks 1–5, pp. 203–207 [R1]. Eight bolts are equally spaced. One 750 kN axial tension crosses the splice. The CHS has , , S355; the S275 plates have outside diameter 480 and thickness 20. Use  and  [R4, R6]. The 10 mm weld is continuous around each CHS end.

[p348] P358 Check 1 requires at least four equally spaced bolts and : . Normal M24 holes are 26 mm; the radial outer edge 50 exceeds the EN 1993-1-8 Table 3.3 minimum  [R2]. The specified radial projection is retained.

[p349] 2 Annular plate yielding

[p355] These are P358 Check 2, p. 204, annular plate parameters; the natural logarithm and positive root are used.

[p356] 3 Plate and bolt interaction with prying

[p361] P358 Check 3, p. 205 [R1], includes the circular prying mechanism. It is checked separately from annular plate yielding.

[p362] 4 Complete bolt group

[p364] 5 Welds and conclusion

[p365] P358 Check 5, p. 207 [R1], gives  mm. For the stated tension, use the continuous circumference and weaker-part weld strength.

[p370] Conclusion. The circular end plates, prying model, eight-bolt group and continuous welds resist the 750 kN tension. Annular plate yielding governs at 1031.14 kN.

[p371] C030 Column base under concentric compression

[p372] 1 Bearing strength and required area

[p373] Use P358 Section 7.5, Checks 1–4, pp. 241–244 [R1], with BS EN 1993-1-8, 6.2.5 and 6.2.8 [R2]. The 4300 kN compression is concentric, and contact faces bear directly. Therefore axial compression transfers through steel bearing into the concrete; the welds carry the separate 100 kN horizontal action. Four M24 anchors are provided, but no anchor tension is induced in this concentric compression model.

[p374] The prescribed bearing parameters are , . Adopt UK concrete values ,  under BS EN 1992-1-1, 3.1.6 and its UK NA [R9]. The adopted  presumes the grout conditions associated with EN 1993-1-8, 6.2.5(7), are met; it is supplied for this calculation.

[p379] 2 Effective area and overlap branch

[p380] The 305 × 305 × 137 UKC has , , , , root radius 15.2 and area 17400 mm², from P363 Tables B-8/B-9 [R4]. Use the actual rolled perimeter, including the four root fillets. The expression below derives it by replacing each pair of straight root lengths by a quarter-circle arc.

[p383] P358 Check 2, p. 242 [R1], gives the non-overlap area as . Solve for the projection required to provide .

[p387] There is no overlap between the effective flange strips. The effective footprint fits inside the plate: half-projections available are  along the depth and  along the width, both greater than c. Thus the selected non-overlap branch and boundary fit are consistent.

[p388] 3 Plate thickness and available resistance

[p389] The 50 mm S275 plate has  N/mm² under BS EN 10025-2 Table 7 [R6]. Use this thickness-dependent value in P358 Check 3, p. 243, equivalent to EN 1993-1-8, 6.2.5 [R2].

[p392] The actual 50 mm thickness can develop the following effective projection and bearing resistance, still without overlap or plate-edge truncation:

[p396] 4 Welds

[p397] Use P358 Check 4, p. 244, and the simplified fillet-weld method in EN 1993-1-8, 4.5.3.3 [R1, R2]. Conservatively count only two 100 mm nominal web-region welds, one on each side of the web; the remaining specified welds provide additional capacity. Interpret the 100 mm callout as the length on each side. Deduct two weld legs from each run for effective length under 4.5.1(2).

[p399] Each 84 mm effective run exceeds the EN 1993-1-8 minimum  mm.

[p403] Conclusion. The required bearing area is 252941 mm²; the 50 mm plate develops 271341 mm² and a compression resistance of 4612.80 kN. The plate thickness and the conservatively counted web welds are adequate. Direct contact carries compression. The final transfer of horizontal force from the base plate into the foundation is not defined by the supplied grout, anchor embedment or shear-key information and is outside the requested weld-and-bearing checks.

[p404] References

[p405] Clause and printed-page locations are associated with each calculation above. The references below identify the rules and property tables. The calculations are independent developments from those general rules.

[p406] R1. SCI and BCSA. SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014 reprint. Section 4.7 pp. 83–95; Section 5.5 pp. 113–135; Sections 6.5–6.8 pp. 175–207; Section 7.5 pp. 240–244; Appendix C; Appendix G Table G.11 p. T-48 and material and fastener tables. Publication.

[p407] R2. BS EN 1993-1-8:2005 and its first-generation UK National Annex. Particularly 3.5 and Tables 3.3–3.4; 3.6.1 and 3.8 for packing and long joints; 4.5 for welds; 6.2.4 for T stubs; 6.2.5 and 6.2.8 for bases; 6.2.7.1(13)–(14) for splices. UK factor selections are implemented explicitly in P358. Standard text.

[p408] R3. BS EN 1993-1-1:2005 and its first-generation UK National Annex. Table 5.2, 6.2.3–6.2.6, 6.3.1 and UK NA.2.15 for section classification, member and plate resistance, and UK factors. Standard text.

[p409] R4. SCI and Tata Steel. SCI P363, Steel Building Design Design Data, 2015 reprint. Notes 5.2 and 6; rolled beam properties pp. B-4/B-5 and column properties pp. B-8/B-9. Publication.

[p410] R5. SCI and BCSA. SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, 2013. Appendix G, p. 163, mathematical approximation to the alpha chart. Publication.

[p411] R6. BS EN 10025-2, Table 7, minimum yield and tensile strengths for hot rolled S275 and S355 products. Thickness-dependent strengths are tabulated in P358 Table G.36 and explained in P363 Note 5.2. UK standards catalogue.

[p412] R7. ISO 4014:2011, Hexagon head bolts product grades A and B, M20 dimensional table. Minimum grade B width across corners 32.95 mm. Dimension extract; manufacturer data.

[p413] R8. BS EN 1991-1-7:2006+A1:2014 and UK National Annex. Annex A.6, vertical tying, as applied by P358 Section 6.5 Check 6 and Section 6.6 Check 8. Eurocode catalogue.

[p414] R9. BS EN 1992-1-1:2004 and UK National Annex. 2.4.2.4, 3.1.6 and 6.7 for concrete design strength, material factor and concentrated bearing. Implementation for steel bases: P358 Section 7.5 Check 1, p. 241. Eurocode catalogue.


Table 1


Question | Original case | Connection

11 | C019 | Full depth end plate under shear

12 | C020 | Full depth end plate under tying

13 | C022 | Fin plate to a column web under tying

14 | C024 | Two fin plates to a CHS column

15 | C025 | Bearing column splice under modest moment

16 | C026 | Bearing column splice with flange tension

17 | C027 | Non bearing column splice

18 | C028 | RHS end plate tension splice

19 | C029 | CHS end plate tension splice

20 | C030 | Column compression base


Table 2


Component |  |  |  |  | 

Fin plate | 1440.0 | 780.0 | 660.569 | 706.739 | 677.618

Beam web | 1368.0 | 551.0 | 597.374 | 656.319 | 643.737


Table 3


Property | Left | Right

Beam | 406 × 178 × 74 | 533 × 210 × 92

Plate width and thickness | 100 × 10 | 160 × 10

Plate height | 290 | 360

Bolt rows and lines | 4 and 1 | 5 and 2

Total bolts | 4 | 10

Vertical pitch | 70 | 70

Transverse pitch | Not applicable | 60

Plate outer edge distances | 40 vertical and 50 horizontal | 40 vertical and 50 horizontal

Beam web thickness | 9.5 | 10.1

Bolt group eccentricity  | 50 | 80


Table 4


Bearing component |  kN |  kN | Group shear resistance kN

Left plate | 99.394 | 124.242 | 327.892

Left web | 94.424 | 94.424 | 286.769

Right plate | 84.214 | 108.091 | 572.477

Right web | 85.056 | 100.388 | 562.626


Table 5


Shear check | Left kN | Right kN

Plate gross shear | 362.549 | 450.060

Plate net shear | 434.692 | 537.985

Plate block tearing | 347.356 | 494.385

Beam gross shear | 664.363 | 908.750

Beam net shear | 720.556 | 992.613


Table 6


Component |  |  |  |  | 

Left plate | 1440.0 | 780.0 | 660.569 | 706.739 | 677.618

Left web | 1368.0 | 551.0 | 597.374 | 656.319 | 643.737

Right plate | 1920.0 | 1540.0 | 960.144 | 945.981 | 838.636

Right web | 1939.2 | 1353.4 | 937.674 | 939.405 | 847.023