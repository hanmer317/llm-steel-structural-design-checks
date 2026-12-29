[p1] ACC New24 Generation Level Answers

[p2] Batch 1 Questions 1 to 10

[p3] This document answers the first ten prompts in ACC_New24_Generation_Level_Task_Prompts.docx, in their supplied order. The calculations use the first-generation Eurocodes and the national basis requested by each prompt. Material presets and stated restraints are retained. Numerical results are independently calculated from the supplied data and general design rules.

[p4] Conclusions apply to the component and member models developed below. Where an input is not supplied, the adopted engineering interpretation is stated at the calculation that uses it. The remaining fourteen prompts are outside this batch.

[p5] Calculation basis

[p6] Units and material choices

[p7] Dimensions are in mm, stresses in N/mm², forces in kN and moments in kNm unless another unit is shown. Calculations retain unrounded values internally. No additional action factor is applied to an action already identified as a design value.

[p8] For British cases C002, C040, C102, C104 and C105, use the UK National Annex choices. Carbon steel yield strengths follow the thickness bands in BS EN 10025-2 Table 7, as required by BS EN 1993-1-1 NA.2.4 and reproduced in SCI P362 Table 4.1: S275 has 275, 265 and 255 MPa for thicknesses up to 16, 40 and 63 mm respectively; corresponding S355 strengths are 355, 345 and 335 MPa. Use minimum ultimate strengths 410 MPa for S275 and 470 MPa for S355. [R1, R6]

[p9] For C087 and C089, where no National Annex is specified, use EN recommended values, including the simplified EN 1993-1-1 Table 3.1 strength basis of 355 MPa for the relevant S355 elements. Use E = 210000 MPa, G = 81000 MPa and resistance factors γM0 = γM1 = 1.0 for these carbon steel member checks. [R1, 3.2.1, 3.2.6 and 6.1]

[p10] For British connection cases use γM0 = 1.0 and γM2 = 1.25 for bolts and welds, from BS EN 1993-1-8 Table 2.1 and its UK NA.2.2. For concrete use αcc = 0.85 and γC = 1.5, so fcd = 0.85fck/1.5, following BS EN 1992-1-1 3.1.6 and its UK NA. [R2, R7]

[p11] For stainless cases C101, C103 and C093, use the Design Manual for Structural Stainless Steel third edition, Part I. Its Table 2.1 gives γM0 = γM1 = 1.1 and γM2 = 1.25. Grade 1.4401 hot rolled material has fy = 220 MPa and fu = 530 MPa from Table 3.1, with E = 200000 MPa and Poisson ratio 0.30. The fatigue resistance factor is selected separately in C103. No cold working enhancement is taken. [R8]

[p12] Buckling reduction equation

[p13] Unless a modified curve is specifically identified, the carbon steel member reduction uses EN 1993-1-1 6.3.1.2 or 6.3.2.2:

[p15] Curve selections, effective lengths, section properties and resistance factors are identified in each solution. A statement that a check passes means that its calculated demand does not exceed the resistance for that model.

[p16] Elastic critical moment model

[p17] C087 and C089 have specified nonuniform moment diagrams. Their elastic critical moments are calculated directly, using the general buckling-analysis route allowed by NCCI SN003b Section 1 and EN 1993-1-1 6.3.2.2(2). The method includes weak-axis bending, Saint-Venant torsion, warping and any destabilizing transverse load height. [R1, R5]

[p18] Use fork restraints at each segment end: lateral displacement v and twist θ are zero; warping and minor-axis end rotation are free. Thus k = kw = 1.0. For C089 this treats each stated braced section as an effective torsional restraint, which is the adopted segment interpretation; the restraint connections must provide that function.

[p19] Expand each field in sine functions, with x measured along a segment of length L:

[p21] The elastic matrix is diagonal in each field:

[p23] For a reference moment diagram M0(x) and transverse point loads Pj at xj, the geometric terms used are:

[p26] The negative T term represents a downward load acting above the shear centre and moving laterally with the beam. Loads applied at a braced section have θ = 0 there and make no load-height contribution. End moments enter M0(x).

[p28] The lowest positive load multiplier is obtained by a symmetric eigenvalue solution after diagonal scaling of the elastic matrix. Integration uses 100 Gauss points in each linear part of the moment diagram. The final calculations use 48 sine terms per field. For uniform moment and zero load height the formulation recovers the closed-form fork-supported result:

[p30] The critical moments below are independently calculated elastic eigenvalues, rather than supplied software responses or benchmark answer values.

[p31] C002 Notched unrestrained secondary beam

[p32] 1 Section properties and local notch stability

[p33] Adopt the 356 × 127 × 33 UKB properties from SCI P363 universal beam dimension and property tables: h = 349.0, b = 125.4, tw = 6.0, tf = 8.5 and root radius r = 10.2 mm; A = 4210 mm², Iy = 82.50 × 10⁶ mm⁴, Iz = 2.800 × 10⁶ mm⁴, It = 87900 mm⁴, Iw = 0.081 × 10¹² mm⁶ and Wpl,y = 543000 mm³. Use the printed precision of these property tables consistently. [R3]

[p34] The flange thickness is below 16 mm, so fy = 275 MPa. In major-axis bending ε = √(235/275) = 0.92442. The flange outstand ratio is 5.82 below 9ε = 8.320; the clear web ratio is 311.6/6 = 51.933 below 72ε = 66.558. Thus the unnotched section is Class 1 in bending under EN 1993-1-1 Table 5.2. The plastic reference resistance is 543000 × 275/10⁶ = 149.325 kNm.

[p35] For a single flange notch, use SCI P358 Section 4.5 Check 6, printed page 19. The notch depth and the S275 slender-web branch give:

[p38] The local notch stability limits are satisfied. This does not remove the separate need to allow for the notch in overall lateral-torsional buckling.

[p39] 2 Critical moment including the load height

[p40] Use NCCI SN003b Equation (1), with C1 = 1.127 and C2 = 0.454 for a fork-supported beam under UDL, from its Table 3.2. Retain k = kw = 1 and g = 1 as specified. The load acts at the upper flange surface, so zg = h/2 = 174.5 mm, rather than at the shear centre. [R5]

[p42] For L = 5000 mm:

[p46] If load height were omitted, the same calculation would give 63.868 kNm. That is the shear-centre-loading reference and is not the critical moment for the stated upper-surface load.

[p47] 3 Notch reduction and buckling resistance

[p48] Use SCI P360 Section 3.4.2, Equations (3.1), (3.2) and the top-flange-loading branch (3.5). The local limits above also lie within the small-notch range: dn/h = 50/349 = 0.14327 and ln/L = 0.020. [R4]

[p53] For the rolled-section method of BS EN 1993-1-1 6.3.2.3 and UK NA.2.17, h/b = 2.783 lies between 2 and 3.1. Select curve c, αLT = 0.49, λLT,0 = 0.4 and β = 0.75. The optional beneficial moment-distribution modification is omitted.

[p56] Equation (6.57) also limits χLT to 1/λLT² = 0.212241. Therefore:

[p58] Conclusion. The notch satisfies the local stability criteria. The design buckling resistance moment for the specified notched beam and upper-surface UDL is 31.69 kNm. No demand-to-capacity verdict is possible without an applied load magnitude.

[p59] C040 Unstiffened base with a twelve millimetre flange weld

[p60] 1 Geometry materials and factors

[p61] For the 305 × 305 × 118 UKC, SCI P363 gives h = 314.5, b = 307.4, tf = 18.7, tw = 12.0, r = 15.2 and clear web depth d = 246.7 mm; A = 15000 mm² and Wpl,y = 1960000 mm³. [R3, UKC dimensions and properties tables]

[p62] Use column fy = 345 and fu = 470 MPa; for the 50 mm S275 plate use fy,p = 255 and fu,p = 410 MPa. For C30/37 concrete, fcd = 0.85 × 30/1.5 = 17.0 MPa. Retain the prescribed fjd = fcd = 17.0 MPa. Use γM0 = 1.0 and bolt/weld γM2 = 1.25. An M24 grade 8.8 bolt has fub = 800 MPa and tensile stress area As = 353 mm². [R2, Tables 2.1, 3.1 and 3.4; R3 bolt data; R6 Table 4.1]

[p63] For fillet welds, S275 is the weaker connected material, so fu = 410 MPa and βw = 0.85 from EN 1993-1-8 Table 4.1. The specified equal-leg 12 mm weld has a = 12/√2 = 8.4853 mm.

[p64] 2 Column flange forces and base resultants

[p65] Use compression magnitude Nc as positive in the following equations. The column flange centroids are separated by zf = h − tf = 295.8 mm, and are 147.9 mm from the column axis. Column flange resultants are:

[p67] The tension resultant in the base acts at the bolt line 225 mm from the axis, while the compression resultant acts at the compression flange centroid. Their lever arm is 225 + 147.9 = 372.9 mm. Thus:

[p69] Use N in N and M in Nmm when substituting the mm lever arms.

[p70] For example, Situation 2 gives T = [350 × 10⁶ − 350000(147.9)]/372.9 = 799772 N. These base T-stub forces differ from the column flange forces because their resultant positions differ. Compression components are governed by Situation 1; tension components and the tension flange weld are governed by Situation 2.

[p71] 3 Compression T stub and column compression component

[p72] Use EN 1993-1-8 6.2.5, Equations (6.4) and (6.5):

[p74] The flange T-stub effective dimensions are:

[p79] The required plate projections fit: c = 111.803 < (600 − 314.5)/2 = 142.75 mm in the bending direction and < (600 − 307.4)/2 = 146.30 mm transversely. The flange bearing strips do not overlap: 2c = 223.607 < h − 2tf = 277.1 mm. The compression check is 2145.347/2187.331 = 0.981, satisfactory.

[p80] The column flange ratio 7.09 and web ratio 20.6 are below the Class 1 uniform-compression limits 9√(235/345) = 7.428 and 33√(235/345) = 27.236. For the column flange plus adjacent web, use EN 1993-1-8 6.2.6.7, Equation (6.21), as referred to by the column-base component model in 6.2.8:

[p83] This component includes the compression flange and the adjacent web. Substituting only the flange area would omit that web contribution.

[p84] 4 Tension plate and anchor steel

[p85] Use the equivalent T-stub model in EN 1993-1-8 6.2.4 and 6.2.6.11, with the supplied m = 60 mm. Adopt e = 75 mm and n = min(e, 1.25m) = 75 mm. Determine the controlling effective length from the applicable base-plate yield-line patterns.

[p86] For the single line of four anchors use the base-plate yield-line patterns in SCI P398 Section 5.7 Step 3, Table 5.3, supporting EN 1993-1-8 6.2.6.11 and Table 6.6. Set nbolts = 4, p = 150, e = ex = 75, mx = 60 and plate width bp = 600 mm. The two circular effective-length candidates are nboltsπmx = 753.982 mm and (nbolts/2)(πmx + 2e) = 676.991 mm. The noncircular candidates are:

[p87] The outer anchors lie beyond the flange tips, so the corner/end patterns must be included rather than assuming an indefinitely wide flange. All listed patterns exceed the single-curvature length of 300 mm. Adopt Σleff,1 = Σleff,2 = 300 mm, the minimum. The explicit mx = 60 mm preset governs the local bolt-to-weld geometry. [R14, Table 5.3]

[p89] The individual bolt tension resistance from EN 1993-1-8 Table 3.4 is:

[p92] The Table 6.2 prying threshold, using the summed effective length and all four bolt areas consistently, is:

[p94] The anchor elongation-length expression in Table 6.2 includes 8d + tp before adding grout, washer and nut terms, so Lb ≥ 8(24) + 50 = 242 mm > Lb*. The no-prying branch is applicable. It gives:

[p97] For completeness, the corresponding three prying-branch values would be 4Mpl,1/Rd/m = 3187.500 kN, [2Mpl,2,Rd + nΣFt,Rd]/(m + n) = 1160.173 kN, and 813.312 kN. Bolt steel controls either branch.

[p99] Anchor embedment, concrete breakout and pull-out need the actual anchorage detail, which is not supplied. The resistance above is the plate and anchor-steel component resistance, not a calculated foundation anchorage resistance.

[p100] 5 Flange and web welds

[p101] Adopt a continuous weld on the outer flange edge and on both accessible inner straight edges, excluding the root radii. Deduct 2a from each of these three runs in accordance with EN 1993-1-8 4.5.1:

[p103] Use the directional method, EN 1993-1-8 4.5.3.2. For the flange force normal to the plate, σ⊥ = τ⊥ and τ∥ = 0:

[p107] The specified 12 mm leg tension flange weld passes. Its directional resistance for this force orientation is 1207.399 kN, above 1008.232 kN. The flange weld should not be rejected using only the more conservative simplified isotropic weld-strength method when this permitted directional check is satisfied.

[p108] Because the column end is sawn and bears directly on the plate, compression transfers by contact; the compression flange weld is not required to transmit the whole bearing force. Nominal attachment welds are still required for assembly and handling. [R2, 6.2.2(6)]

[p109] For the horizontal shear, the simplified weld strength is fvw,d = 410/[√3(0.85)(1.25)] = 222.789 MPa. Provide two web weld runs over the 246.7 mm clear straight web, with at least a = 3 mm, the minimum throat in 4.5.2. Their effective total length is 2(246.7 − 6) = 481.4 mm and resistance is 3(481.4)(222.789)/1000 = 321.752 kN > 75 kN. A 5 mm leg weld gives at least that throat. The prompt does not prescribe an existing web weld size, so this is the required provision.

[p110] Conclusion. The compression plate/concrete component, column compression component, tension plate and anchor steel pass the stated model. The fixed 12 mm leg tension flange weld passes by the directional method. Provide the web weld stated above and verify the foundation anchorage from its actual embedment detail. The governing calculated utilization among the plate and bolt checks is 0.983.

[p111] C087 IPE 400 end span with alternative restraints

[p112] 1 Actions properties and section resistance

[p113] The checked member is the 6 m IPE 400 end span, not the 9 m IPE 600 central span. Use maximum absolute bending 114.3 kNm and shear envelope 75.9 kN. The shear and moment extrema need not occur at the same section; checking their envelope together is conservative for the interaction screening.

[p114] ArcelorMittal IPE section tables give h = 400, b = 180, tw = 8.6, tf = 13.5, r = 21, A = 8450 mm², Iy = 231.30 × 10⁶ mm⁴, Iz = 13.18 × 10⁶ mm⁴, It = 511000 mm⁴, Iw = 490 × 10⁹ mm⁶, Wpl,y = 1307000 mm³, Wel,y = 1160000 mm³ and Av,z = 4270 mm². [R9, IPE dimensions and properties tables]

[p115] Use fy = 355 MPa and ε = 0.813617. In pure bending, EN 1993-1-1 Table 5.2 gives:

[p118] The cross-section is Class 1. Its resistance checks are:

[p121] For shear buckling, use the clear web between flanges hw = 400 − 2(13.5) = 373 mm. The EN 1993-1-1 6.2.6(6) screening criterion, with EN 1993-1-5 recommended η = 1.2, is hw/tw ≤ 72ε/η. Here 43.372 < 48.817, so no web shear-buckling calculation is needed. Since VEd/Vpl,Rd < 0.5, no bending resistance reduction is required under 6.2.8(2).

[p122] 2 Full span with end restraints only

[p123] Use sagging as positive. The supplied piecewise straight moment diagram is −93.7 kNm at x = 0, +114.3 kNm at x = 3000 and −111.4 kNm at x = 6000. For the elastic stability model, its equivalent central downward point action is obtained from the change in slope:

[p125] This is the action implied by the specified moment diagram; it does not replace the separately supplied 75.9 kN design shear envelope. In Nmm, use:

[p128] Apply the concentrated transverse load at upper flange centroid level, zg = (400 − 13.5)/2 = 193.25 mm. This is the adopted interpretation of “upper-flange level”; C002 expressly specified the upper surface and used a different height convention. Use the elastic model described earlier with L = 6000 mm and the destabilizing point-load height term.

[p129] The final two results differ by 0.0009%. Adopt Mcr = 179.2645 kNm. For the requested general method use EN 1993-1-1 6.3.2.2, Table 6.4: rolled I-section with h/b = 2.222 > 2, curve b and αLT = 0.34.

[p134] The full 6 m span passes, with lateral-torsional buckling controlling over section yielding.

[p135] 3 Additional restraint at mid span

[p136] The given secondary-beam restraint prevents lateral movement of the compression flange and twist at mid-span. Analyse the two 3 m segments as fork-supported. The central transverse load acts at their braced boundary, so its height produces no destabilizing term inside either segment. Retain the actual linear end-moment distributions and their signed ratios.

[p137] The uniform-moment reference for either 3 m segment is Mcr,0 = 684.204 kNm from the closed-form equation. The listed C1 values are derived ratios from the actual elastic analysis, not an interpolation for an incompatible moment pattern. The same general curve b is retained in both arrangements.

[p138] Conclusion. Both restraint arrangements satisfy the stated resistance checks. The governing buckling resistance increases from 141.56 kNm with end restraints only to 411.30 kNm with the additional effective mid-span restraint. The corresponding utilizations are 0.807 and 0.278.

[p139] C089 IPE 360 sway frame beam column

[p140] 1 Section classification along the member

[p141] Use h = 360, b = 170, tw = 8.0, tf = 12.7, r = 18, A = 7270 mm², Iy = 162.70 × 10⁶ mm⁴, Iz = 10.43 × 10⁶ mm⁴, It = 373000 mm⁴, Iw = 314 × 10⁹ mm⁶, Wpl,y = 1019000 mm³ and Wel,y = 904000 mm³. [R9, IPE tables]

[p142] Use the EN recommended fy = 355 MPa and ε = 0.813617. The flange is Class 1 because cf/tf = (170 − 8 − 36)/(2 × 12.7) = 4.961 < 7.323. The web flat width is d = 360 − 25.4 − 36 = 298.6 mm and d/tw = 37.325.

[p143] At top C, the maximum moment is 220 kNm with NEd = 280 kN. For plastic classification under compression and bending, EN 1993-1-1 Table 5.2 gives:

[p146] Thus C is Class 1 under its actual combined action and is the critical section for combined cross-section resistance. At A the specified moment is zero, so the web is uniformly compressed. Its ratio 37.325 exceeds the Class 3 limit 42ε = 34.172. Therefore a Class 1 classification at C cannot be assigned to the whole member.

[p147] For the member stability check, adopt a conservative Class 4 classification envelope: use the uniform-compression effective area for NRk, and elastic bending properties for My,Rk and the Method 2 factors. This carries the less favourable compression classification through the member calculation. It avoids relying on the favourable classification at C for the low-moment part of the column.

[p148] 2 Governing cross section resistance

[p149] At C, Npl,Rd = 7270(355)/1000 = 2580.850 kN and Mpl,y,Rd = 1019000(355)/10⁶ = 361.745 kNm. Under EN 1993-1-1 6.2.9.1(4), no major-axis plastic moment reduction is required when both conditions hold:

[p152] Thus MN,y,Rd = Mpl,y,Rd = 361.745 kNm and 220/361.745 = 0.6082 < 1. Shear is neglected as expressly permitted. No separate resistance calculation for another physical cross-section is introduced.

[p153] 3 Conservative characteristic resistances and flexural buckling

[p154] For the uniform-compression web, use EN 1993-1-5 4.4 and Table 4.1 with ψ = 1 and kσ = 4.0:

[p158] The compression effective section is doubly symmetric, so eNy = 0. Bending alone requires no local reduction; for the conservative member envelope use Weff,y = Wel,y = 904000 mm³. Therefore NRk = Aefffy = 2496.794 kN and My,Rk = Weff,yfy = 320.920 kNm. As a conservative check at C with these properties, N/NRk + M/My,Rk = 0.1121 + 0.6855 = 0.7977 < 1.

[p159] The in-plane forces already include second-order sway effects. Retain LE,y = 6000 mm and LE,z = 3000 mm from the stated model; do not apply a further sway amplification. Select flexural curves a about y and b about z for the rolled I-section with h/b > 1.2 and tf ≤ 40 mm. [R1, 5.2.2(7)b, 6.3.1 and Table 6.2]

[p162] 4 Modified lateral torsional buckling reduction

[p163] The two braced 3 m segments carry linear moments 0 to −110 kNm and −110 to −220 kNm. Use the earlier elastic critical moment model with no intermediate transverse action inside either segment. Both end moments of B–C have the same sign, so its signed ratio is ψ = (−110)/(−220) = +0.5. The critical moments are 917.440 kNm for A–B and 655.307 kNm for B–C; B–C governs.

[p164] Use the rolled-section method in EN 1993-1-1 6.3.2.3. Under the EN recommended Table 6.5, h/b = 2.118 > 2 gives curve c, αLT = 0.49, with β = 0.75 and λLT,0 = 0.4. This modified-method curve selection differs from the general-method curve used in C087.

[p168] For the linear end moments, Table 6.6 gives kc = 1/(1.33 − 0.33ψ) = 1/(1.33 − 0.165) = 0.858369. Apply Equation (6.58):

[p171] For A–B, λLT = 0.591439, χLT = 0.890933, kc = 0.751880 and f = 0.886733, giving χLT,mod = 1.0 after its upper bound. Its moment demand is also only 110 kNm.

[p172] 5 Method 2 factors and interactions

[p173] Use EN 1993-1-1 Annex B Tables B.1–B.3, elastic/Class 3 or 4 column, consistently with the conservative member envelope. For the sway mode Cmy = 0.9, as required by the note to Table B.3. For critical B–C, CmLT = 0.6 + 0.4(0.5) = 0.8. With no minor-axis moment, conservatively take Cmz = 1.0.

[p177] For the torsion-sensitive member, Table B.2 gives:

[p180] For completeness, kzz = min[1 + 0.6λzrz, 1 + 0.6rz] = min(1.117336, 1.115086) = 1.115086 and kyz = kzz for the elastic branch. Their moment terms vanish because Mz,Ed = 0.

[p181] Evaluate EN 1993-1-1 Equations (6.61) and (6.62):

[p184] Conclusion. The governing combined cross-section and both Method 2 member interactions pass. The maximum member utilization is 0.951 for the stated second-order sway-frame model and the adopted conservative classification envelope.

[p185] C101 Welded stainless steel beam column

[p186] 1 Actions material and gross properties

[p187] The supplied design load is NEd = 120 kN and eccentricity e = 200 mm. Thus the first-order applied major-axis moment is MEd = Ne = 120(0.200) = 24.0 kNm. Use the prescribed 3500 mm pinned length. The member interaction accounts for major-axis member instability; no independent second-order magnification is added to this moment.

[p188] For grade 1.4401 use fy = 220 MPa, fu = 530 MPa, E = 200000 MPa and γM0 = γM1 = 1.1. Adopt the manual third-edition welded-section route. The section is 200 mm deep and wide, with 6 mm flanges and web. The gross properties below omit weld metal, which is conservative for stiffness and resistance. [R8, Tables 2.1 and 3.1, Sections 3.2 and 4.6]

[p194] 2 Classification and effective section

[p195] Use ε = √[(235/220)(200000/210000)] = 1.008621. The supplied weld throat a = 3 mm corresponds to equal-leg size √2a = 4.24264 mm. For classification and effective widths, measure the flat plate to the weld toe, as in the manual Table 4.2 diagrams:

[p198] The welded flange Class 3 limit is 11ε = 11.09483, so the flange is Class 4. Under uniform compression the web lies between the Class 2 limit 26.7ε = 26.93018 and Class 3 limit 30.7ε = 30.96466, so the web is Class 3 and retains its full width. Under bending the web satisfies the Class 1 limit 56ε = 56.48277. [R8, Table 4.2]

[p199] For the uniformly compressed welded flange outstand, kσ = 0.43 from manual Table 4.4. Equations (4.1c) and (4.2) give:

[p203] The supported central strip and weld-toe zones remain effective. Area removed from one flange is ΔAf = 2(92.75736 − 79.56371)(6) = 158.32375 mm². Therefore:

[p205] This compression effective section is doubly symmetric: eNy = 0. For bending only the compression flange is reduced, while the tension flange and web remain effective. Using the compression side at positive z:

[p210] The shifted neutral axis is used in Weff. It is not added again as an eccentric axial moment: the additional axial-force moment depends on eNy from uniform compression, which is zero. [R8, 4.4.1 and 5.5.2]

[p211] 3 Major axis compression resistance

[p212] Use the gross stiffness in the Euler load and the effective compression area in slenderness, following manual 5.3.3, Equations (5.2b)–(5.5b):

[p215] For a welded open section about its major axis, manual Table 5.1 gives α = 0.49 and λ0 = 0.20:

[p219] The gross/effective section compression resistance is Nc,Rd = Aeff,Nfy/γM0 = 642.271 kN. The effective bending resistance is Mc,y,Rd = 232895.72(220)/(1.1 × 10⁶) = 46.5791 kNm. The section interaction N/Nc,Rd + M/Mc,Rd = 0.7021 is satisfactory. [R8, 4.7.3, 4.7.4 and 4.7.6]

[p220] 4 Combined major axis member check

[p221] For the scoped major-axis check, retain the supplied prevention of minor-axis buckling by lateral restraint. Apply manual 5.5.2 Equation (5.40), with the effective-section factor above. The interaction coefficient and bounds are:

[p224] Hence adopt ky = 1.2. Since eNy = 0:

[p226] Conclusion. The specified welded 200 × 200 × 6 mm stainless steel section passes the requested effective-section and major-axis member checks, with governing interaction 0.828, using the supplied effective prevention of minor-axis instability. The design of those lateral restraints is not supplied or verified here.

[p227] C102 Base plate under axial compression and shear

[p228] 1 Actions and component properties

[p229] The design actions are compression NEd = 2635 kN and shear VEd = 100 kN. For the 305 × 305 × 137 UKC use h = 320.5, b = 309.2, tf = 21.7, tw = 13.8 and r = 15.2 mm from SCI P363. The plate is 600 × 600 × 35 mm. Use column fy = 345 MPa; plate fy = 265 MPa and fu = 410 MPa. The weld is governed by the weaker S275 plate, so βw = 0.85. [R3, R6]

[p230] For C25/30 concrete, fcd = 0.85(25)/1.5 = 14.1667 MPa. The supplied foundation permits Ac1/Ac0 = 2.25. For the βj = 2/3 grout model, adopt a 25 mm grout layer, within the supplied upper limit 0.2(600) = 120 mm. This explicit selection also satisfies the additional ≤50 mm condition in EN 1993-1-8 6.2.5(7). If the actual layer exceeds 50 mm, that clause additionally requires grout strength at least equal to the foundation concrete strength; the supplied lower bound of 0.2fck alone would then be insufficient.

[p231] 2 Joint bearing strength and required effective area

[p232] EN 1992-1-1 6.7, Equation (6.63), gives the local concrete resistance:

[p234] which is below the 3Ac0fcd upper bound. With the specified grout strength condition, use βj = 2/3 and EN 1993-1-8 Equation (6.6):

[p237] Use the union of two flange bearing strips and the web strip in EN 1993-1-8 6.2.5 and 6.2.8.2. Ignoring root-fillet bearing area is conservative. For nonoverlapping flange strips:

[p240] Solve 4c² + 1850.2c + 17243.26 = 186000, giving creq = 78.04249 mm. This required projection will also be used to determine the required plate thickness.

[p241] 3 Supplied plate resistance and thickness

[p242] The 35 mm plate can support the projection given by EN 1993-1-8 Equation (6.5):

[p244] The flange bearing strips do not overlap because 2cav = 174.794 < h − 2tf = 277.1 mm. The effective envelope is b + 2cav = 483.994 mm by h + 2cav = 495.294 mm, both less than 600 mm. Thus no area is lost through clipping at the plate edges.

[p247] Invert the projection equation for the area actually required:

[p249] Both the plate plan and thickness satisfy the adopted bearing model.

[p250] 4 Web weld resistance and direct bearing

[p251] The 8 mm equal-leg fillet weld has throat a = 8/√2 = 5.65685 mm. Each of the two 100 mm runs has effective length 100 − 2a = 88.6863 mm; each exceeds both 30 mm and 6a = 33.941 mm. [R2, 4.5.1 and 4.5.2]

[p254] The 100 kN shear therefore passes the simplified weld method of EN 1993-1-8 4.5.3.3, at utilization 0.4473. The supplied direct-bearing column end transfers the axial compression through contact, so that compression is not also assigned to these short web welds. [R2, 6.2.2(6)]

[p255] Conclusion. The 600 × 600 × 35 mm plate and specified web welds are adequate for the supplied actions under the adopted 25 mm grout-layer model and the stated foundation dispersion. Required plate thickness is 31.25 mm.

[p256] C103 Fatigue of a stainless hollow section chord

[p257] 1 Detail and geometry checks

[p258] Use EN 1993-1-9:2005 for the nominal-stress fatigue assessment; its 1.1(4) includes stainless steels. The stainless manual third edition Section 8 also directs fatigue assessment to that standard. The stress spectrum is supplied for the chord, so only chord fatigue is assessed.

[p259] The geometry is a planar gap K joint, with chord b0 = h0 = 50 mm, t0 = 4 mm; braces bi = hi = 30 mm, ti = 2 mm; and clear gap g = 11 mm. The principal ratios are:

[p262] For Table 8.7 detail 2, the wall thicknesses are ≤8 mm and (b0/t0)(t0/ti) = 50/2 = 25, satisfying the limiting value. The gap limits are:

[p264] Brace inclination and node eccentricity are not numerically specified. For the tabulated nominal-stress route, adopt a symmetric 45° planar K detail with zero out-of-plane eccentricity. This falls within both Table 8.7’s 35°–50° angle range and Table 4.2’s 30°–60° magnification-factor range. For that interpretation, the centreline intersection eccentricity magnitude from the gap geometry is:

[p266] which lies within −0.5h0 to +0.25h0 under either possible sign convention. The planar out-of-plane eccentricity is zero, below 0.02b0 = 1 mm. The fatigue conclusion is conditional on the actual unprovided brace angle and eccentricities satisfying these ranges; they are not inferred from the word “inclined”.

[p267] 2 Category secondary bending and factors

[p268] Select detail category 71, Table 8.7 detail 2, because t0/ti = 2.0. This detail explicitly has an S–N curve slope m = 5. A generic m = 3 welded-detail curve would be inappropriate here.

[p269] For a pinned truss nominal-stress model, use the chord secondary-bending magnification k1 = 1.5 for a gap K joint in EN 1993-1-9 Table 4.2 and 6.4 Equation (6.3). Its SHS geometry ranges β = 0.40–0.60, γ = 6.25–12.5 and τ = 0.25–1.00 are satisfied, including the two boundary values above. No additional secondary-moment magnification is applied to the already magnified ranges.

[p270] Use γFf = 1.0 for the supplied lifetime spectrum, treating it as the characteristic fatigue action spectrum without an additional specified enhancement. Use the EN recommended γMf = 1.0 for a damage-tolerant structure with low consequence of failure, from Table 3.1. Maintaining that assessment basis requires the inspection and damage-tolerance provisions in 3(7).

[p271] 3 Curve branch allowable cycles and damage

[p272] For the special m = 5 nominal-stress curve, ΔσC = 71 MPa at NC = 2 × 10⁶ cycles. Its cutoff at 10⁸ cycles is:

[p274] The factored ranges γMfγFfk1Δσi are 150, 105 and 60 MPa, all above the cutoff. Use the same m = 5 branch for all three bins, with no artificial m = 3 branch at 5 × 10⁶ cycles. [R13, 7.1, Figure 7.1 and Table 8.7]

[p276] For example, NR,1 = 2 × 10⁶(71/150)⁵ = 47518.8 cycles. The remaining rows use 105 and 60 MPa in the same equation. The maximum range 150 MPa is also below 1.5fy = 1.5(220) = 330 MPa, the direct-stress range limit in EN 1993-1-9 8(1).

[p277] Use Palmgren–Miner summation under EN 1993-1-9 Annex A, Equation (A.1):

[p279] Conclusion. The chord satisfies the supplied lifetime fatigue spectrum with D = 0.780, for the adopted tabulated gap K-joint geometry and damage-tolerant assessment basis. Confirm the actual brace inclination and node eccentricities against the stated validity conditions before applying this result to the detail.

[p280] C104 Toughness subgrades for the welded beam and column

[p281] 1 Design situation material and detail dimensions

[p282] Use the British procedure in BS EN 1993-1-10 2.2, its UK National Annex and PD 6695-1-10:2009 2.2. The toughness design situation is the accidental combination:

[p284] The supplied beam stress 175 MPa is due to Gk + Qk,1. Use that full value conservatively, since an accidental-combination factor ψ1,1 ≤ 1 would not increase its variable-action component. No breakdown of the permanent and variable stresses is supplied, so no numerical reduction is invented. The column’s stated absence of applied tensile stress is retained. [R10, 1.4 and 3.2]

[p285] SCI P363 gives the 457 × 191 × 98 UKB flange thickness 19.6 mm and width 192.8 mm; the 305 × 305 × 198 UKC has flange thickness 31.4 mm, width 314.5 mm and web thickness 19.1 mm. Thus both controlling parts use fy(t) = 345 MPa under BS EN 10025-2 Table 7. The 12 mm leg weld has throat 12/√2 = 8.485 mm.

[p286] Attachment dimensions are measured between weld toes, with “length” along the tensile-stress direction and “width” transverse to it. [UK NA Table NA.1; R10 Appendix C] At the column flange the beam-flange attachment length along the column is 19.6 + 2(12) = 43.6 mm; its transverse width is 192.8 + 2(12) = 216.8 mm. For the beam, the column connection is a transverse terminating connection, with a transverse attachment envelope up to 314.5 + 2(12) = 338.5 mm. That transverse width is not a long attachment measured along the beam’s tensile-stress direction.

[p287] For exposed normal building steelwork in the UK, adopt minimum service temperature Tmd = −15°C, under PD 6695-1-10 2.2. Radiation loss is expressly absent, so ΔTr = 0. Use the external-steelwork table, PD Table 3, as reproduced accurately in SCI ED007 Appendix B Table B.1. Its strength-grade, stress and Charpy-temperature adjustments are already built into the table. [R10, 2.2–2.3 and Appendix B]

[p288] 2 Beam detail and subgrade

[p289] Use the default welded moderate detail, ΔTRD = 0°C. The joint is not a butt weld across the complete rolled section and does not have a longitudinal welded attachment longer than 150 mm that would trigger a more severe Table NA.1 class. No gross stress concentration is specified; the column stiffeners support the beam-flange force transfer. [UK NA.2.1.1.2 and Table NA.1; R10 Appendix C]

[p291] For welded moderate and stress ratio ≥0.5, PD Table 3 selects Combination 7, counting the ten data columns from the left. Verify the table assumptions and adjustments:

[p292] Accordingly there is no further column shift. In external-steelwork Combination 7, S355JR permits 12.5 mm and S355J0 permits 37.5 mm. [R10, Appendix B Table B.1; UK NA.2.1.1.3–NA.2.1.1.6]

[p294] Select S355J0 for the beam. The J0 toughness quality requires at least 27 J Charpy energy at 0°C under BS EN 10025-2 Table 9. [R10, 1.3]

[p295] 3 Column detail and subgrade

[p296] At the column flange, the attachment length in the relevant longitudinal direction is only 43.6 mm, below the >150 mm trigger in UK NA Table NA.1. The width exceeding 50 mm does not by itself trigger the severe category. Select welded moderate, ΔTRD = 0°C.

[p297] The applied tensile stress is stated to be absent, so use σEd/fy(t) ≤ 0. This selects Combination 4. Zero applied tensile stress does not eliminate the toughness check: welding residual tension can still matter, as explained in SCI ED007 2.2. With stiffeners, no gross stress-concentration penalty is introduced. Radiation, strain-rate and cold-forming adjustments remain zero; no further table shift is required.

[p298] From PD Table 3 / ED007 Table B.1, Combination 4 gives S355JR maximum thickness 22.5 mm and S355J0 maximum thickness 67.5 mm:

[p300] Select S355J0 for the column as well.

[p301] Conclusion. Specify S355J0 for both the 457 × 191 × 98 UKB beam and the 305 × 305 × 198 UKC column, using the external-building −15°C basis, supplied stresses, stiffened connection and stated absence of further temperature penalties. A colder service condition would require a new table selection.

[p302] C093 Constant throat size for two stainless weld groups

[p303] 1 Material resistance and geometry interpretation

[p304] Use parent grade 1.4401 with fy = 220 MPa and fu = 530 MPa; the weld metal is at least as strong. Take γM2 = 1.25 and stainless weld correlation factor βw = 1.0, following the manual third edition 6.4. The simplified design weld shear strength is:

[p306] For the basic-strength route retain the prompt’s conservative equivalent-stress limit, rather than replacing it by a less restrictive general limit:

[p308] Interpret each U group with its vertical connecting run at the column face y = 100 mm, extending from z = −125 to +125 mm. The horizontal runs extend outwards from y = 100 to 275 mm at these two z values. This states the adopted orientation of the verbal geometry. The two groups share every applied force equally, and the effective load point lies in each group’s plane, ex = 0, as prescribed.

[p309] Each group therefore carries Fx = −10, Fy = +15 and Fz = +150 kN. The total weld line length is Lw = 2(175) + 250 = 600 mm. Coordinates z are positive downwards, with the group centred at z = 0.

[p310] 2 Centroid eccentricities and weld line properties

[p313] With y′ = y − ȳ, the line-section properties, before multiplying by throat a, are:

[p317] The weld throat area is 600a mm² and its bending and polar second moments are a times these line properties. Use the cross product e × F, with ex = 0:

[p321] 3 Local force resultants and simplified throat

[p322] Use elastic weld-group equilibrium. The local force per unit weld length, in N/mm, is:

[p325] Use force in N and moments in Nmm. The direct components are (−16.6667, +25, +250) N/mm. At the critical point y = 275, z = −125 mm, y′ = 123.95833 mm:

[p329] The endpoint resultants for one group are:

[p330] The force components vary linearly on each straight run. Their vector norm is convex, so checking the run endpoints captures its maximum. The upper outer point controls:

[p333] Assess long-weld effects under EN 1993-1-8 4.11, as used with the manual’s weld provisions. The joint dimension in the main load-transfer direction is 250 mm, not the summed 600 mm weld length. At the required throat, 150a = 438.15 mm > 250 mm; no long-joint reduction is required. A 3 mm throat gives utilization 715.04794/[3(244.7965)] = 0.97366, so it passes the simplified method. A 2 mm throat would fail, at 1.4605.

[p334] 4 Basic strength stresses and rounded selection

[p335] For a horizontal weld run, the parallel component is q∥ = qy and the in-plane transverse component is qt = qz. Resolve the out-of-plane qx and transverse qt onto the 45° throat. Checking the adverse throat slope of the two symmetric joints gives:

[p337] with both slope signs examined. The largest equivalent-stress numerator at the critical upper outer horizontal point is:

[p339] The largest normal-stress numerator is (|qx| + |qt|)/√2 = 515.81110 N/mm. The corresponding basic equivalent-stress numerators at the lower outer horizontal point and the two ends of the vertical run are 1064.558, 562.758 and 527.590 N/mm respectively; none governs.

[p341] Rounding this result down to 3 mm is not adequate: σeq = 1149.62742/3 = 383.209 MPa > 381.600 MPa, utilization 1.00422. The small exceedance is retained rather than hidden by rounding.

[p342] Select a = 3.5 mm throat, implemented by a practical 5 mm equal-leg weld, whose geometric throat is 5/√2 = 3.5355 mm. Even using only the conservative 3.5 mm throat credit:

[p345] The equivalent-stress utilization is 0.86076. This selected throat also exceeds the general 3 mm minimum and has 150a = 525 mm > 250 mm, so no long-weld reduction is required.

[p346] Conclusion. The simplified route requires 2.921 mm and permits a 3 mm throat. The specified conservative basic-strength route requires 3.013 mm and does not permit rounding down to 3 mm. Adopt 3.5 mm design throat, practically a 5 mm equal-leg fillet weld, for both constant-throat groups.

[p347] C105 Base plate under simultaneous compression and moment

[p348] 1 Actions and bearing basis

[p349] Retain the simultaneous compression NEd = 1380 kN and clockwise moment MEd = 185 kNm; no independent envelope combination is introduced. The column is a 305 × 305 × 137 UKC in S355, with h = 320.5, b = 309.2, tf = 21.7 and tw = 13.8 mm. The supplied plate is 600 × 600 × 40 mm S275, for which fy,p = 265 MPa. Use γM0 = 1.0. [R3, R6]

[p350] Use the same C25/30 bearing basis as C102: fcd = 0.85(25)/1.5 = 14.1667 MPa, Ac1/Ac0 = 2.25 and βj = 2/3. Explicitly adopt a 25 mm grout layer, within the specified ≤120 mm bound and the ≤50 mm condition for using the supplied grout-strength lower bound. Thus fjd = (2/3)√2.25(14.1667) = 14.1667 MPa. [R2, 6.2.5(7); R7, 6.7]

[p351] 2 Equivalent flange forces

[p352] Adopt the standard equivalent-component model with the two compression resultants at the column flange centroids. Their separation is z = h − tf = 320.5 − 21.7 = 298.8 mm. Both flange T-stubs remain in compression:

[p355] Their sum is 1380 kN, and (Fc,1 − Fc,2)z/2 = 185 kNm. The positive second force confirms that this model needs no tension-anchor force for the stated action pair. [R2, 6.2.8 and Figure 6.19]

[p356] 3 Required effective bearing area and moment resistance

[p357] Design the governing compression-side flange T-stub using EN 1993-1-8 Equations (6.4)–(6.5). Its required effective area is:

[p359] For an unclipped flange bearing rectangle, Aeff,1 = (b + 2c)(tf + 2c). Thus:

[p362] giving creq = 85.40752 mm. The corresponding dimensions are leff = 309.2 + 2c = 480.01503 mm and beff = 21.7 + 2c = 192.51503 mm. Their product recovers the required area and Fc,pl,Rd = 14.1667Aeff,1/1000 = 1309.14324 kN.

[p363] For this selected area and fixed simultaneous axial force, the corresponding moment resistance is:

[p365] This resistance is constructed to meet the demand because the area was solved from that demand. It is not an optimized maximum capacity of the whole plate. A larger feasible bearing area would increase the compression-side component resistance. No optimization is claimed.

[p366] 4 Plate thickness dimensions and area limits

[p367] The supplied 40 mm plate can sustain:

[p369] or, equivalently:

[p371] The effective bearing rectangles lie inside the supplied plate:

[p373] The flange rectangles are separate because h − 2tf − 2c = 320.5 − 43.4 − 170.815 = 106.285 mm > 0. The edge projection limits are c ≤ (600 − 320.5)/2 = 139.75 mm and c ≤ (600 − 309.2)/2 = 145.40 mm; both exceed creq. The web strip between flange rectangles is not needed to establish the selected moment resistance.

[p374] Use the same selected area on the other side of this symmetric base. Its compression resistance is 1309.143 kN against only 70.857 kN, so it also passes. The stipulated foundation distribution ratio is retained; no additional bearing enhancement beyond √2.25 = 1.5 is used.

[p375] Conclusion. The 600 × 600 × 40 mm plate can provide the effective bearing areas required for the specified simultaneous 1380 kN compression and 185 kNm moment. The required bearing projection is 85.41 mm, below the plate-supported value 99.88 mm, and the required thickness is 34.20 mm. The 185 kNm resistance developed above is a demand-matched construction, not the plate’s optimized maximum resistance.

[p376] References

[p377] The references below support general rules, properties and national selections. Case-specific worked answers and benchmark solution examples are not used as calculation inputs.

[p378] R1 EN 1993-1-1:2005, including first-generation amendments/corrigenda where relevant, Eurocode 3 Part 1-1. Sections 3.2, 5.2, 5.5, 6.2, 6.3 and Annex B. For British cases, BS EN 1993-1-1 and its UK National Annex, particularly NA.2.4 and NA.2.17. Standard text: https://people.fsv.cvut.cz/machacek/PomuckyE/Eurocode-%281993-1-1%29.pdf

[p379] R2 BS EN 1993-1-8:2005 and its UK National Annex. Tables 2.1, 3.1, 3.4, 4.1, 6.2, 6.4 and 6.6; Sections 4.5, 4.11, 6.2.4–6.2.6 and 6.2.8. Standard text: https://www.phd.eng.br/wp-content/uploads/2015/12/en.1993.1.8.2005-1.pdf

[p380] R3 SCI P363, Steel Building Design Design Data, updated 2013. Universal beam and column dimension and property tables, and bolt tensile stress areas. Only properties and general explanatory data are used. https://www.steelconstruction.info/images/b/b7/SCI_P363.pdf

[p381] R4 SCI P360, Stability of Steel Beams and Columns, 2011. General guidance Sections 2.2 and 3.4.2, especially Equations (3.1), (3.2) and (3.5). Appendix worked examples are excluded. https://www.steelconstruction.info/images/0/0e/Sci_p360.pdf

[p382] R5 NCCI SN003b-EN-EU, Elastic Critical Moment for Lateral Torsional Buckling. Sections 1–3, Equation (1) and Table 3.2. https://www.steelconstruction.info/images/0/0f/SN003b.pdf

[p383] R6 SCI P362, Steel Building Design Concise Eurocodes, 2009, Section 4.1 and Table 4.1 for the UK material-strength basis. BS EN 10025-2:2004, Tables 7 and 9, for material strengths and impact qualities. https://www.steelconstruction.info/images/6/6a/SCI_P362.pdf

[p384] R7 BS EN 1992-1-1:2004 and UK National Annex, 3.1.6 for fcd and 6.7 Equation (6.63) for partially loaded bearing areas. The foundation area ratio is supplied by the prompts; the concrete design and dispersion assumptions are stated in the relevant solutions.

[p385] R8 Design Manual for Structural Stainless Steel, Third Edition, 2006, Part I Recommendations. Tables 2.1, 3.1, 4.2–4.4 and 5.1; Sections 4.4, 4.6, 4.7, 5.3, 5.5, 6.4 and 8. Worked examples in Part II are excluded. https://www.edelstahl-rostfrei.de/fileadmin/user_upload/ISER/downloads/Recommend_EN.pdf

[p386] R9 ArcelorMittal, Sections Product Range, IPE dimensions and section-property tables. https://sections.arcelormittal.com/repository2/Sections/5_1_2_ArcelorMittal_ES_EN_IT_web.pdf

[p387] R10 BS EN 1993-1-10:2005 and UK National Annex, especially 2.2, NA.2.1.1 and Table NA.1; PD 6695-1-10:2009, 2.2 and Table 3. General explanations and table values are verified through SCI ED007, Selection of Steel Sub-grade in Accordance with the Eurocodes, Sections 1.3–3 and Appendices B–C. Its worked examples are excluded. https://steelconstruction.info/images/1/11/ED007-D07.pdf

[p388] R11 SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014 reprint. General design procedure, Section 4.5 Check 6, printed page 19, for local stability at a beam notch. Worked examples are excluded. https://www.steelconstruction.info/images/a/a9/SCI_P358.pdf

[p389] R12 EN 1993-1-5:2006, Eurocode 3 Part 1-5 Plated Structural Elements. Section 4.4 and Table 4.1 for effective compression widths; Section 5 for the shear-buckling screening basis. https://people.fsv.cvut.cz/machacek/PomuckyE/Plated%20structural%20elements%20%281993-1-5%29.pdf

[p390] R13 EN 1993-1-9:2005, Eurocode 3 Part 1-9 Fatigue. Sections 1.1, 3, 4, 6.4, 7 and 8; Tables 3.1, 4.2 and 8.7; Annex A. https://phd.eng.br/wp-content/uploads/2015/12/en.1993.1.9.2005-1.pdf

[p391] R14 SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, 2013. General column-base procedure, Section 5.7 Step 3 and Table 5.3, for single-row base-plate T-stub yield lines. Appendix worked examples are excluded. https://steelconstruction.info/images/5/5d/SCI_P398.pdf


Table 1


Question | Case | Assessment | Principal result

1 | C002 | Notched unrestrained secondary beam | Buckling resistance 31.69 kNm

2 | C040 | Base plate with tension flange weld | Specified components satisfy the adopted model

3 | C087 | IPE 400 with two restraint arrangements | Both arrangements satisfy resistance checks

4 | C089 | IPE 360 beam column | Governing member interaction 0.951

5 | C101 | Welded stainless steel beam column | Governing member interaction 0.828

6 | C102 | Base plate under compression and shear | Required thickness 31.25 mm below 35 mm

7 | C103 | Fatigue of a stainless hollow section chord | Miner damage 0.780 under stated detail assumptions

8 | C104 | Steel toughness selection | S355J0 for beam and column

9 | C093 | Two stainless steel weld groups | Select 3.5 mm throat for the basic strength route

10 | C105 | Base plate under simultaneous compression and moment | Required bearing projection 85.41 mm


Table 2


Situation | Column compression force kN | Column tension force kN | Base compression C kN | Bolt line tension T kN

1 with Nc = 2000 kN | 2183.232 | 183.232 | 2145.347 | 145.347

2 with Nc = 350 kN | 1358.232 | 1008.232 | 1149.772 | 799.772


Table 3


Yield line pattern | Numerical effective length mm

Single curvature bp divided by 2 | 600/2 = 300.000

Individual end yielding | 2[4(60) + 1.25(75)] = 667.500

Corner yielding and individual inner yielding | 2(60) + 0.625(75) + 75 + 2[2(60) + 0.625(75)] = 575.625

Group end yielding | 2(60) + 0.625(75) + 3(150)/2 = 391.875


Table 4


Sine terms per field | Critical load multiplier | Mcr kNm

8 | 1.569581 | 179.4031

16 | 1.568518 | 179.2816

32 | 1.568382 | 179.2661

48 | 1.568369 | 179.2645


Table 5


Quantity | Left segment | Right segment

End moments kNm | −93.7 and +114.3 | +114.3 and −111.4

Signed ratio ψ | −0.819773 | −0.974628

Mcr from the elastic calculation kNm | 1964.486 | 1894.226

Equivalent C1 relative to uniform moment | 2.87120 | 2.76851

λLT | 0.485990 | 0.494921

ΦLT for general curve b | 0.666712 | 0.672610

χLT | 0.890369 | 0.886458

Mb,Rd kNm | 413.118 | 411.303

114.3 divided by Mb,Rd | 0.2767 | 0.2779


Table 6


Quantity | Major axis y | Minor axis z

α | 0.21 | 0.34

λ = √(NRk/Ncr) | 0.516285 | 1.019556

Φ | 0.666485 | 1.159071

χ | 0.919141 | 0.584662

χNRk/γM1 kN | 2294.905 | 1459.780


Table 7


Nominal range MPa | Factored range MPa | Applied cycles ni | Allowable cycles NR,i | ni divided by NR,i

100 | 150 | 10000 | 47518.8 | 0.210443

70 | 105 | 100000 | 282732.2 | 0.353692

40 | 60 | 1000000 | 4640507.6 | 0.215494


Table 8


Adjustment | Value adopted | Basis

Detail temperature ΔTRD | 0°C | Welded moderate

Gross stress concentration ΔTRg | 0°C | Explicit absence of gross concentration

Radiation loss ΔTr | 0°C | Supplied

Strain-rate adjustment | 0°C | Reference strain rate supplied

Cold-forming adjustment | 0°C | Hot rolled members supplied

Extra Charpy-temperature shift | None | Already included in PD Table 3


Table 9


y mm | z mm | qx N/mm | qy N/mm | qz N/mm | Resultant N/mm

100 | −125 | −4.682 | +372.980 | +107.908 | 388.304

275 | −125 | −134.387 | +372.980 | +595.080 | 715.048

100 | +125 | +47.010 | −322.980 | +107.908 | 343.759

275 | +125 | −82.695 | −322.980 | +595.080 | 682.110