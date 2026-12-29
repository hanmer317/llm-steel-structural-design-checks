[p1] Eurocode design-check answers — Batch 4 (C052–C065)

[p2] Batch 4: common basis and summary

[p3] This batch contains ten verifications: C052, C054, C057, C058, C059, C061, C062, C063, C064 and C065. Each case follows the check sequence of its brief (Sections 2.1, 2.2, …). The basis below applies to all ten cases unless a case states otherwise.

[p4] Common design basis

[p5] Codes and guidance. First-generation Eurocodes with the UK National Annexes:

[p6] BS EN 1990 (combinations of actions, partial factors on actions);

[p7] BS EN 1993-1-1 (members, cross-sections, frame stability);

[p8] BS EN 1993-1-5 (shear buckling limit);

[p9] BS EN 1993-1-8 (connections, C063);

[p10] BS EN 1993-1-12 (S690, C064);

[p11] BS EN 1993-6 Annex A (combined lateral–torsional buckling, minor-axis bending and torsion, C058/C059/C061).

[p12] Supporting UK guidance:

[p13] SCI P363 for section properties;

[p14] SCI P385 for torsion design;

[p15] NCCI SN048b for columns in simple construction;

[p16] NCCI SN003 for Mcr.

[p17] Partial factors (UK NA):

[p18] γM0 = γM1 = 1.0;

[p19] γM2 = 1.1 for net-section fracture of members and plates (UK NA to BS EN 1993-1-1);

[p20] γM2 = 1.25 for bolts, welds and plates in bearing (UK NA to BS EN 1993-1-8).

[p21] Factors on actions follow Table NA.A1.2(B) of BS EN 1990: γG = 1.35 for (6.10a), and ξγG = 0.925 × 1.35 ≈ 1.25 for (6.10b), as stated in each case.

[p22] Materials. fy and fu are taken from the product standards (UK NA to BS EN 1993-1-1, NA.2.4), using the thickness of the governing element. E = 210 000 N/mm² and G = 81 000 N/mm².

[p23] Conventions.

[p24] Units are kN, kNm, mm and N/mm².

[p25] Utilisation = design effect/design resistance. ✓ means the check is satisfied.

[p26] Values supplied in the briefs are preserved. Every selection or interpretation that is not a supplied fact is stated where it is made.

[p28] Summary of results

[p29] Principal interpretations

[p30] C052. The floor moments are distributed by stiffness to the column lengths above and below. The share for the length A–B is 0.462.

[p31] C057. αcr is evaluated storey by storey for one braced bay, under the wind-leading combination and including the equivalent horizontal forces.

[p32] C058. The simplified flange-force method indicates overstress. The elastic St Venant + warping solution (ends free to warp, as stated) shows adequacy.

[p33] C063. The tube resistance relies on closed slots with returned welds. An open slot would leave a net section of about 954 kN, which is less than NEd.

[p34] C064. S690 is designed per BS EN 1993-1-12, using the S460 buckling curve (a0) for hot-finished hollow sections. fy and fu are the S690Q values of Table 3.1 of that part (an assumption, because the product standard is not stated).

[p35] C065. The checked segment is the 4 m length between the two beam levels, so NEd = 7775 + 4 × 225 = 8675 kN. The lower-level reactions are carried by the column below.

[p37] C052 — Column in simple construction between levels A and B: hot-finished 150 × 150 × 5 SHS in S355 (ACC_26)

[p38] Adopted route.

[p39] Nominal moments in simple construction, UK practice (SCI P362 / NCCI SN048b-EN-GB): each beam reaction acts 100 mm from the face of the column. The net moment at a floor level is divided between the column lengths above and below in proportion to their stiffness I/L. This is the stiffness-based distribution required by the brief.

[p40] Member check by the simplified interaction criterion of NCCI SN048b, after confirming its conditions, including the axial-ratio condition. The criterion is derived from BS EN 1993-1-1 6.3.3 with Annex B.

[p41] Resistances per BS EN 1993-1-1 + UK NA: 6.3.1 flexural buckling, curve a for hot-finished hollow sections. Closed sections are not susceptible to lateral–torsional buckling, so Mb,Rd = Mc,Rd.

[p42] Tabulated route: SCI P363 (Blue Book), hot-finished SHS, S355.

[p43] 2.1 Forces and moments

[p44] Axial force in the lower storey A–B (just below B):

[p46] The column self weight below B is not part of the brief and is neglected. For the 3.5 m length it is about 1.0 kN at ULS (< 0.3 % of NEd).

[p47] Eccentric moments at B. The eccentricity is e = b/2 + 100 = 75 + 100 = 175 mm on every face of the square column.

[p48] Beam 2 lies on the z–z line, so its reaction is eccentric along z and bends the column about y–y: My,B = F2,Ed × e = 130 × 0.175 = 22.75 kNm.

[p49] Beams 1 and 3 lie on the y–y line on opposite faces. Only their out-of-balance reaction bends the column about z–z: Mz,B = (F1,Ed − F3,Ed) × e = (95 − 80) × 0.175 = 2.625 kNm.

[p50] Stiffness-based distribution. The section is the same above and below B:

[p53] The stiffness ratio is 1.17 ≤ 1.5, so an equal (50/50) division would also be permitted. Its effect is checked in 2.4.

[p54] The moments act at B and fall to zero at the nominally pinned base A, so both diagrams are linear with ψy = ψz = 0.

[p55] 2.2 Properties, classification and resistance factors

[p56] Section: 150 × 150 × 5 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 28.7 cm², i = 5.90 cm, Wel = 134 cm³, Wpl = 156 cm³.

[p57] Material: S355 (BS EN 10210-1), t = 5 mm ≤ 16 mm, so fy = 355 N/mm².

[p58] Resistance factors (UK NA to BS EN 1993-1-1): γM0 = γM1 = 1.0.

[p59] ε = 0.8136; λ1 = 93.9ε = 76.41.

[p60] Classification (Table 5.2, internal parts, c = b − 3t = 135 mm). Under compression, c/t = 27.0. This lies between 33ε = 26.85 and 38ε = 30.92, so the section is Class 2. Plastic moduli may be used and the gross area is effective.

[p61] 2.3 Applicability of the simplified criterion (NCCI SN048b)

[p63] The axial ratio limit comes from Annex B. For ψ = 0, Cmy = 0.6 (Table B.3). For a closed section (Table B.1, Class 1/2), kyy ≤ 0.6(1 + 0.8NEd/Nb,y,Rd). This is ≤ 1.0 when NEd/Nb,y,Rd ≤ 0.833. Here kyy = 0.6[1 + (λ̄ − 0.2) × 0.570] = 0.797.

[p64] For a hollow section, kzz has the same form, so kzz ≤ 0.6 × 1.8 = 1.08. This is well below the factor 1.5 used in the criterion, and the cross factors are 0.6kyy and 0.6kzz. The criterion therefore bounds both Eq. (6.61) and Eq. (6.62).

[p65] The criterion is applicable.

[p66] 2.4 Member resistances and interaction

[p67] Flexural buckling (Lcr = 3.5 m about both axes; curve a, α = 0.21):

[p70] Bending resistances. There is no LTB for the SHS, so χLT = 1.0:

[p72] Simplified interaction:

[p74] With an equal division of the moments (My,Ed = 11.375 kNm, Mz,Ed = 1.3125 kNm), the criterion gives 0.811 ≤ 1.0, so the conclusion does not depend on the distribution rule.

[p75] The cross-section at B is not critical: NEd/Npl,Rd + My,Ed/Mc,Rd + Mz,Ed/Mc,Rd = 0.673 (6.2.1(7)).

[p76] 2.5 Tabulated resistance route (SCI P363, hot-finished SHS, S355, 150 × 150 × 5)

[p77] Nb,Rd at a buckling length of 3.5 m = 824 kN. This is a tabulated length, so no interpolation is needed.

[p78] Mc,Rd = 55.4 kNm (Class 2). This is also Mb,Rd and Mz,cb,Rd, because SHS are not susceptible to LTB.

[p79] Axial ratio: 470/824 = 0.570 ≤ 0.83 ✓.

[p81] Conclusions

[p82] Lower-storey actions: NEd = 470 kN, My,Ed = 10.50 kNm, Mz,Ed = 1.212 kNm. The moments use the stiffness share 0.462 of the moments at B.

[p83] The SN048b criterion is applicable (Class 2, ψ = 0, NEd/Nb,y,Rd = 0.57 ≤ 0.83).

[p84] Interaction: 0.79 by calculation and 0.79 from the tabulated resistances.

[p85] The 150 × 150 × 5 hot-finished SHS in S355 is adequate between A and B.

[p87] C054 — Edge beam in torsion: 250 × 150 × 8 hot-finished RHS in S355 (ACC_26)

[p88] Adopted route.

[p89] ULS actions per BS EN 1990 + UK NA, using Expression (6.10b) as prescribed: permanent actions only, ξγG = 0.925 × 1.35 = 1.249, taken as 1.25 (UK NA Table NA.A1.2(B)).

[p90] Cross-section resistances per BS EN 1993-1-1 + UK NA:

[p91] bending: 6.2.5;

[p92] shear: 6.2.6, with Av = Ah/(b + h) for an RHS loaded parallel to its depth;

[p93] torsion: 6.2.7. For a closed section the St Venant torsion governs and warping is negligible (6.2.7(7)), so τt,Ed = TEd/Wt;

[p94] shear with torsion: 6.2.7(9), Eq. (6.28) for structural hollow sections;

[p95] bending with shear and torsion: 6.2.8.

[p96] Shear-buckling applicability per 6.2.6(6) / BS EN 1993-1-5 5.1 (η = 1.0, UK NA).

[p97] LTB per 6.3.2.2(4), with Mcr for a closed section (warping neglected).

[p98] SLS twist by elastic St Venant theory.

[p99] 2.1 Actions and effects

[p100] The beam is simply supported over L = 6.0 m. The end connections prevent twist.

[p101] Permanent loads (characteristic):

[p102] brickwork g1 = 4.8 kN/m, applied 172 mm from the RHS centreline (on the projecting support at the bottom of the RHS);

[p103] blockwork g2 = 3.0 kN/m, centred on the RHS;

[p104] self weight g3 = 0.47 kN/m, centred.

[p105] Total gk = 8.27 kN/m. For an RHS the shear centre coincides with the centroid, so only the brickwork produces torsion.

[p106] ULS, Expression (6.10b):

[p110] Torsion. The brickwork gives a distributed torque:

[p112] With twist prevented at both ends, the torque is shared equally. It is a maximum at the supports and zero at mid-span:

[p114] 2.2 Properties, classification and material strengths

[p115] Section: 250 × 150 × 8 hot-finished RHS (BS EN 10210-2 / SCI P363), 250 mm deep: A = 60.8 cm², Iy = 5110 cm⁴, Iz = 2300 cm⁴, Wel,y = 409 cm³, Wpl,y = 501 cm³, IT = 5020 cm⁴, torsional modulus Wt = 506 cm³.

[p116] Material: S355 to BS EN 10210-1. With t = 8 mm ≤ 16 mm, fy = 355 N/mm² and fu = 470 N/mm² (UK NA: values from the product standard).

[p117] Partial factors: γM0 = γM1 = 1.0 (UK NA).

[p118] ε = √(235/355) = 0.8136.

[p119] Classification for major-axis bending (Table 5.2, internal parts, c = b − 3t or h − 3t):

[p120] Compression flange: c/t = 126/8 = 15.75 ≤ 33ε = 26.85 → Class 1.

[p121] Web in bending: c/t = 226/8 = 28.25 ≤ 72ε = 58.58 → Class 1.

[p122] The section is Class 1.

[p123] 2.3 Shear and torsion

[p124] Shear-buckling applicability: hw/t = (250 − 2 × 8)/8 = 29.25 ≤ 72ε/η = 58.58. No shear-buckling check is needed.

[p125] Shear resistance (6.2.6(3)):

[p128] Torsion (6.2.7). For the closed section the St Venant shear stress is uniform around the walls:

[p131] Shear with torsion (Eq. 6.28, structural hollow sections):

[p133] Elastic check at the support (6.2.6(4)): mean web shear stress VEd/Av = 8.16 plus τt,Ed = 6.12 gives 14.28 N/mm² ≤ fy/√3 = 205.0 N/mm² (0.070) ✓.

[p134] 2.4 Effect of shear and torsion on bending; bending resistance

[p136] Interaction with shear and torsion (6.2.8(2) and (4)).

[p137] At mid-span (maximum moment) both VEd and TEd are zero, because the loading and the torque are symmetric.

[p138] At the supports the moment is zero.

[p139] At any intermediate section VEd/Vpl,T,Rd ≤ 0.041 < 0.5.

[p140] So no reduction of the bending resistance for shear or torsion is needed, and Mc,Rd applies along the span.

[p141] 2.5 Lateral–torsional buckling

[p142] The beam is unrestrained along its length, with fork supports at the ends (k = kw = 1.0). Warping is negligible for the closed section, and C1 is conservatively taken as 1.0:

[p146] Both conditions of 6.3.2.2(4) are met (λ̄LT,0 = 0.4 per the UK NA to 6.3.2.3), so LTB effects may be neglected. SCI P363 confirms this: the limiting length for this section is Lc = 12.5 m (C1 = 1.0), which exceeds the 6.0 m span.

[p147] 2.6 Serviceability twist and required torsional end restraint

[p148] The unfactored permanent torque is tk = 4.8 × 0.172 = 0.8256 kNm/m. With St Venant torsion and twist prevented at both ends, the twist is greatest at mid-span:

[p150] This corresponds to a vertical movement of only about 0.16 mm at the brickwork bearing line (φ × 172 mm), which is negligible. The RHS is very stiff in torsion, so twist does not govern.

[p151] Required torsional end restraint. The calculation relies on twist being prevented at both ends. Each end connection must therefore:

[p152] transmit the torsional reaction without rotation: TEd = 3.10 kNm at ULS and 2.48 kNm unfactored;

[p153] use slip-resistant (preloaded, “friction grip”) bolts or an equivalent detail in the end plate, so that the bolt group cannot slip and allow the beam to rotate;

[p154] deliver the reaction into a supporting member that can resist it.

[p155] Warping restraint is not needed for the closed section.

[p156] Combination note. For permanent actions alone, Expression (6.10a) (γG = 1.35) would give effects 1.080 times larger (MEd = 50.2 kNm, TEd = 3.34 kNm). Bending utilisation would then be 0.28. This does not change any conclusion, but the brief prescribes (6.10b).

[p157] Conclusions

[p158] The 250 × 150 × 8 RHS in S355 is adequate for the 6 m edge beam.

[p159] There is no shear-buckling check, no shear/torsion reduction of the bending resistance, and LTB may be neglected.

[p160] The design depends on end connections that positively prevent twist (slip-resistant bolting), each sized for a torsional reaction of 3.10 kNm (ULS).

[p162] C057 — Sensitivity of a braced multi-storey frame to second-order (sway) effects (ACC_24)

[p163] Adopted route.

[p164] ULS actions per BS EN 1990 + UK NA: the wind-leading combination, Expression (6.10b).

[p165] Equivalent horizontal forces (EHF) for frame imperfections per BS EN 1993-1-1 5.3.2(3) and 5.3.2(7): φ = φ0αhαm with φ0 = 1/200 and αh = αm = 1.0, as given.

[p166] Sway sensitivity per BS EN 1993-1-1 5.2.1(4)B, Eq. (5.2), applied storey by storey to one braced bay:

[p168] Criterion 5.2.1(3): for elastic analysis, second-order effects may be neglected (first-order analysis is sufficient) if αcr ≥ 10.

[p169] 2.1 ULS actions

[p170] The wind-leading member of the UK NA pair (6.10a)/(6.10b) is Expression (6.10b), where the leading variable action takes γQ and the accompanying actions take γQψ0:

[p172] 2.2 Horizontal actions on one braced bay

[p173] Wind. Each braced bay attracts half of the total wind force on the windward face:

[p175] The wind pressure is taken as uniform over the 18.5 m height of the windward face. This is an assumption: no pressure profile is supplied. Each level therefore receives the force on its tributary height. The design wind per braced bay per metre of height is 0.5 × 1.5 × 925/18.5 = 37.50 kN/m.

[p176] Wind acting on the frame above ground = 600.0 kN.

[p177] Equivalent horizontal forces. These are φ = 1/200 of the total factored vertical load at each level (2.3), with half to each braced bay:

[p178] roof: 0.5 × 1058.4/200 = 2.646 kN;

[p179] each floor: 0.5 × 5436.5/200 = 13.591 kN.

[p180] Total design horizontal force per level (one braced bay):

[p181] roof: 87.02 kN;

[p182] 3rd and 2nd floors: 182.34 kN each;

[p183] 1st floor: 191.72 kN.

[p184] 2.3 Vertical actions (accompanying, same combination)

[p185] The plan area is 48 × 14 = 672 m².

[p188] Each braced bay stabilises half of the building, so the vertical load per braced bay is 529.2 kN at roof level and 2718.2 kN at each floor. The self weight of columns and cladding is not given and is not included.

[p189] 2.4 Storey sway quantities

[p190] The storey drifts δH,Ed are the differences between the computed level deflections. They are taken as the bracing deflections under the design horizontal forces HEd of 2.2. HEd and VEd are the totals at the bottom of each storey, i.e. the sum of the forces at all levels above.

[p191] 2.5 Frame stability (Eq. 5.2)

[p192] For example, for storey 2:

[p194] Conclusion. For the wind-leading combination, αcr ≥ 10 in every storey; the minimum is 31.8 (storey 2). The braced frame is not sensitive to second-order effects.

[p195] A first-order elastic analysis is sufficient (5.2.1(3)), and no amplification of the horizontal actions is needed.

[p196] The equivalent horizontal forces must still be included in the design of the bracing and the floor/roof diaphragms (5.3.2).

[p197] αcr is inversely proportional to the vertical load. The vertical load would have to be about 3.2 times larger before αcr fell to 10, so gravity-leading combinations do not change this conclusion.

[p199] C058 — Beam with an eccentric load hung from the bottom flange: 254 × 254 × 73 UKC in S275, bending and torsion (ACC_26)

[p200] Adopted route.

[p201] Actions per BS EN 1990 + UK NA. With permanent actions only, the less favourable of Expressions (6.10a) and (6.10b) is (6.10a), so γG = 1.35.

[p202] Torsion is analysed in two ways:

[p203] the simplified flange-force estimate (St Venant stiffness ignored, all torque carried by flange bending);

[p204] the elastic interaction of St Venant and warping torsion (SCI P385 / P057 approach, closed-form solution of the Vlasov equation).

[p205] Boundary conditions: twist prevented at both ends, warping free (end-plate warping restraint is ignored as unreliable, as stated).

[p206] Cross-section by the elastic criterion of BS EN 1993-1-1 6.2.1(5). The normal stress combines major-axis bending, the minor-axis moment Mz = φMy that the twist introduces, and the warping stress σw = B/Ww. The tension-flange hole is treated per 6.2.5(4).

[p207] Shear with torsion per 6.2.7(9), Eq. (6.26).

[p208] Member check by the interaction of BS EN 1993-6 Annex A (bending + minor-axis bending + bimoment, endorsed by the UK NA), with χLT from 6.3.2.3 + UK NA and Mcr from NCCI SN003.

[p209] γM0 = γM1 = 1.0.

[p210] 2.1 Actions and properties

[p211] Section 254 × 254 × 73 UKC (SCI P363): h = 254.1, b = 254.6, tw = 8.6, tf = 14.2, r = 12.7, d = 200.3 mm; A = 93.1 cm²; Iy = 11 400 cm⁴, Iz = 3910 cm⁴; Wel,y = 898 cm³, Wel,z = 307 cm³; Wpl,y = 992 cm³, Wpl,z = 465 cm³; Iw = 0.562 dm⁶, IT = 57.6 cm⁴. Distance between flange centroids hs = h − tf = 239.9 mm.

[p212] Material. S275 with tf = 14.2 mm ≤ 16 mm, so fy = 275 N/mm² and fu = 410 N/mm² (BS EN 10025-2, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². ε = 0.924.

[p213] Classification (Table 5.2): flange cf/tf = 110.3/14.2 = 7.77 ≤ 9ε = 8.32; web d/tw = 23.3 ≤ 72ε = 66.6. The section is Class 1.

[p214] ULS actions (γG = 1.35; the 6.10b value would be 1.25): P = 1.35 × 74 = 99.9 kN at mid-span; self weight w = 1.35 × 0.716 = 0.9666 kN/m, acting through the web (no torque).

[p217] Torque. The load line is 75 mm from the web centreline, and the shear centre of the doubly symmetric section is on the web centreline:

[p219] 2.2 Torsional effects

[p220] (a) Simplified flange-force estimate. Ignore St Venant stiffness and resolve the torque into equal and opposite lateral forces on the two flanges:

[p223] Each flange spans 4 m laterally and is free to warp at the ends. The corresponding flange stress is Mf/(tf b²/6) = 204 N/mm². Added to σMy = 113 N/mm² this exceeds fy, so the simplified estimate is too conservative here. The elastic analysis below is used.

[p224] (b) Elastic interaction of St Venant and warping torsion. Twist is prevented at both ends and warping is free (φ = φ’’ = 0 at z = 0 and L). For a concentrated torque at mid-span:

[p227] Bimoment at mid-span:

[p229] That is 0.68 of the simplified value.

[p230] Twist at mid-span (ULS):

[p232] Torque components:

[p233] At the supports: St Venant Tt = (TEd/2)(1 − 1/cosh(L/2a)) = 1.775 kNm; warping Tw = 1.971 kNm.

[p234] Just either side of mid-span: Tw = TEd/2 = 3.746 kNm and Tt = 0.

[p235] Interpretation. The load hangs below the shear centre. As the beam twists, its line of action moves towards the shear centre, so the eccentricity falls by about 9 % at the ULS twist. The first-order torque used here is therefore slightly conservative.

[p236] 2.3 Cross-section bending (with the suspension-rod hole)

[p237] Effect of the hole on major-axis bending (BS EN 1993-1-1 6.2.5(4)). The 27 mm hole is in the bottom (tension) flange at mid-span:

[p239] The hole may therefore be ignored for major-axis bending.

[p240] Stress components at mid-span:

[p241] σMy = My,Ed/Wel,y = 101.83 × 10⁶/(898 × 10³) = 113.4 N/mm².

[p242] Minor-axis moment from the twist, Mz,Ed = φMy,Ed = 0.0520 × 101.83 = 5.29 kNm, so σMz = 5.29 × 10⁶/(307 × 10³) = 17.2 N/mm².

[p243] Warping stress: sectorial coordinate at the flange tips ωmax = hs b/4 = 15270 mm², so Ww = Iw/ωmax = 3.6805 × 10⁷ mm⁴ and σw = BEd/Ww = 137.7 N/mm².

[p244] Critical point. This is the tip of the top (compression) flange on the side away from the load. There the compression from My, the twist-induced Mz and the warping of the top flange all add. That flange has no hole.

[p246] At mid-span the St Venant shear stress is zero, and the warping shear at the tips is zero, so σx alone governs the 6.2.1(5) criterion.

[p247] Bottom flange with the hole. Conservatively, the hole (at 75 mm from the web) is deducted from the flange about the web line:

[p250] At the bottom-flange tip opposite the hole, the major-axis and warping stresses are both tensile, while the twist-induced Mz relieves them:

[p252] The relief is genuine, not a convenience. The twist-induced minor-axis moment bends both flanges towards the load side, which is opposite to the warping displacement of the bottom flange. It therefore subtracts at this tip, whereas in the top flange it adds (which is why the top flange governs). At the hole side of the bottom flange, the warping stress is compressive and largely cancels the tension from My: 113.4 − 155.0 + 18.3 = −23.3 N/mm².

[p253] For information: plastic linear interaction (Class 1). With My,Rk = 272.8 kNm, Mz,Rk = 127.9 kNm and plastic bimoment resistance Bpl,Rk = fy(tf b²/4)hs = 15.18 kNm²:

[p254] My/My,Rk + Mz/Mz,Rk + B/Bpl,Rk = 0.748.

[p255] The elastic check above is the governing verification.

[p256] 2.4 Shear (including torsional shear)

[p257] Shear area: Av = A − 2btf + (tw + 2r)tf = 2562 mm² (≥ η hw tw), so Vpl,Rd = Av fy/√3 = 406.8 kN.

[p258] Shear buckling: hw/tw = 26.2 ≤ 72ε/η = 66.6, so it need not be checked.

[p259] St Venant shear stress at the supports (Tt = 1.775 kNm): flange τt = Tt tf/IT = 43.8 N/mm²; web τt = Tt tw/IT = 26.5 N/mm².

[p260] Warping shear: flange shear force Tw/hs = 8.22 kN at the supports, giving τw ≈ 1.5Vf/(btf) = 3.41 N/mm². At mid-span: 15.62 kN, giving 6.48 N/mm².

[p261] Eq. (6.26) for I-sections, conservatively using the larger (flange) value of τt:

[p263] Flange shear at the support: τt + τw = 47.2 N/mm² ≤ fy/√3 = 158.8 N/mm² (0.30) ✓.

[p264] VEd < 0.5Vpl,T,Rd, so shear does not reduce the bending resistance.

[p265] 2.5 Member buckling: LTB with minor-axis bending and torsion

[p266] Elastic critical moment (NCCI SN003; k = kw = 1; central point load, C1 = 1.348, C2 = 0.630):

[p267] Load at the shear centre (zg = 0, conservative): Mcr = 1049 kNm.

[p268] Actual load level, bottom flange (zg = −h/2, stabilising): Mcr = 1729 kNm, giving λ̄LT = 0.397 ≤ 0.4. LTB could then be neglected (6.3.2.2(4)).

[p269] Using the conservative value:

[p271] Curve b (h/b ≤ 2, UK NA), λ̄LT,0 = 0.4, β = 0.75:

[p272] ΦLT = 0.6163; χLT = 0.9560.

[p273] kc = 1/√C1 = 0.861; f = 0.9423.

[p274] χLT,mod = min(1.015; 1.0) = 1.00, so Mb,Rd = 272.8 kNm.

[p275] Interaction (BS EN 1993-6 Annex A):

[p277] where:

[p278] kw = 0.7 − 0.2 BEd/(BRk/γM1);

[p279] kzw = 1 − Mz,Ed/(Mz,Rk/γM1);

[p280] kα = 1/(1 − My,Ed/Mcr).

[p281] Inputs:

[p282] Mz,Ed = φMy,Ed = 5.29 kNm, with Cmz = 1.0 (conservative). Including this second-order term as well as kα is conservative.

[p283] BRk is taken conservatively as the elastic value fy Ww = 10.12 kNm² (the plastic value would be 15.18 kNm²).

[p284] BEd/BRk = 5.067/10.12 = 0.5006, so kw = 0.5999.

[p285] kzw = 1 − 5.29/127.9 = 0.9586.

[p286] kα = 1/(1 − 101.83/1049) = 1.1076.

[p288] With the plastic bimoment resistance the result would be 0.639.

[p289] 2.6 Serviceability: permanent rotation and the suspension rod

[p290] The unfactored permanent torque is Tk = 74 × 0.075 = 5.55 kNm. With the same elastic model:

[p292] Implications for the suspension rod. No universal rotation limit applies; acceptability depends on the suspended item and its connection.

[p293] Rod tilt. The bottom flange at the rod rotates by 2.2°, while the rod hangs vertically. The nut/washer bearing surface under the flange is therefore inclined by 2.2° to the rod axis. Uneven bearing and bending in the rod should be avoided by a spherical or tapered washer (or a pinned hanger).

[p294] Hole clearance. Through the 14.2 mm flange the tilt uses about 0.55 mm of the hole clearance, which the 27 mm hole can accommodate for the rod size it implies.

[p295] Movement of the load point. The hole moves about 4.9 mm laterally towards the web line, so the eccentricity reduces to ≈ 70 mm (self-relieving). It also drops an extra 2.9 mm in addition to the vertical bending deflection.

[p296] Remedies if needed. Because the rotation is permanent it can be allowed for at installation (set-out, shims). If the suspended item cannot tolerate 2.2° and these movements, the twist could be reduced by mid-span torsional restraint or by a torsionally stiffer (closed) section.

[p297] Conclusions

[p298] The 254 × 254 × 73 UKC in S275 is adequate at ULS for the 74 kN eccentric hung load.

[p299] The simplified flange-force method would wrongly indicate overstress. Warping and St Venant torsion together are needed to demonstrate adequacy.

[p300] The 2.2° permanent rotation must be accommodated at the suspension-rod connection (tapered or spherical seating), or reduced by torsional restraint if the suspended item is sensitive to it.

[p302] C059 — Crane runway beam: 533 × 210 × 101 UKB in S275 under two wheel loads (ACC_24)

[p303] Adopted route.

[p304] Resistances per BS EN 1993-1-1 + UK NA, with BS EN 1993-6 + UK NA for crane supporting structures.

[p305] The horizontal wheel force at rail level is resolved into:

[p306] a horizontal force through the shear centre, giving minor-axis bending; and

[p307] a torque H × e about the shear centre, giving combined St Venant and warping torsion.

[p308] Torsion: elastic Vlasov solution with twist prevented and warping free at both ends, as stated.

[p309] Cross-section by the elastic criterion (6.2.1(5)).

[p310] Shear with torsion per 6.2.7(9), Eq. (6.26).

[p311] LTB per 6.3.2.3 (UK NA) using the supplied Mcr = 320 kNm (LTBeam).

[p312] Combined bending and torsion stability by BS EN 1993-6 Annex A (endorsed by the UK NA).

[p313] SLS limits per BS EN 1993-6 7.3 (Tables 7.1 and 7.2).

[p314] The loads given are ULS design values: wheel loads 50 kN vertical and 3 kN horizontal, and 2 kN/m for the self weight of the beam and rail. γM0 = γM1 = 1.0.

[p315] 2.1 Section properties

[p316] Section 533 × 210 × 101 UKB (SCI P363): h = 536.7, b = 210.0, tw = 10.8, tf = 17.4, r = 12.7, d = 476.5 mm; A = 129 cm²; Iy = 61 500 cm⁴, Iz = 2690 cm⁴; Wel,y = 2290 cm³, Wel,z = 256 cm³; Wpl,y = 2610 cm³, Wpl,z = 399 cm³; Iw = 1.81 dm⁶, IT = 101 cm⁴. hs = h − tf = 519.3 mm.

[p317] Material. S275 with tf = 17.4 mm > 16 mm, so fy = 265 N/mm² and fu = 410 N/mm² (BS EN 10025-2, UK NA). ε = 0.9417.

[p318] Class (Table 5.2): flange cf/tf = 86.9/17.4 = 4.99 ≤ 9ε = 8.48; web d/tw = 44.1 ≤ 72ε = 67.8. The section is Class 1.

[p319] Warping properties. The sectorial coordinate at the flange tips is ωmax = hs b/4 = 27263 mm², so the warping modulus is Ww = Iw/ωmax = 6.6390 × 10⁷ mm⁴.

[p320] Torsion parameter:

[p322] 2.2 Design bending and shear effects (wheels at 3.0 m and 6.0 m)

[p323] This position gives the maximum vertical moment: the left wheel and the resultant of the pair are placed symmetrically about mid-span (x = L/2 − s/4 = 3.0 m).

[p324] Vertical:

[p327] This is the maximum, because the shear changes sign under the left wheel (41.5 kN to the left, −8.5 kN to the right).

[p328] The moment under the right wheel is My(6.0) = 99.0 kNm. The maximum vertical shear for this position is VEd = RB = 67.5 kN at the right support.

[p329] Horizontal (two 3 kN forces in the same direction, applied through the shear centre):

[p330] reactions: RA,h = 2.4 kN, RB,h = 3.6 kN;

[p331] Mz,Ed(3.0) = 2.4 × 3.0 = 7.2 kNm (maximum); Mz(6.0) = 5.4 kNm;

[p332] maximum horizontal shear 3.6 kN.

[p333] 2.3 Torsional effects

[p334] Source of torque. The vertical wheel loads act at top-flange level on the web line, so they produce no torque, but their height above the shear centre is destabilising. That effect is contained in the supplied Mcr. The horizontal force acts at rail level, e = h/2 + 65 = 333.35 mm above the shear centre:

[p336] Elastic analysis (Vlasov; φ = φ’’ = 0 at both ends; point torques at 3.0 m and 6.0 m):

[p337] The analysis gives a St Venant torque at the right support of 0.59 kNm, which agrees with the supplied maximum of 0.6 kNm. The supplied value is used for the shear check below.

[p338] 2.4 Cross-section resistance

[p339] Normal stresses under the left wheel (z = 3.0 m). The critical point is the tip of the top (compression) flange. There, compression from My, minor-axis bending from H, and warping of the top flange add, because the torque from the rail-level force pushes the top flange in the direction of H:

[p340] σMy = 133.5 × 10⁶/(2290 × 10³) = 58.3 N/mm²;

[p341] σMz = 7.2 × 10⁶/(256 × 10³) = 28.1 N/mm²;

[p342] σw = B/Ww = 1.186 × 10⁹/(6.6390 × 10⁷) = 17.9 N/mm².

[p344] Shear with torsion at the right support:

[p345] Shear area: Av = 6222 mm², so Vpl,Rd = 951.9 kN.

[p346] Shear buckling: hw/tw = 46.5 ≤ 72ε/η = 67.8, so it need not be checked.

[p347] St Venant stress from Tt = 0.6 kNm: flange τt = 0.6 × 10⁶ × 17.4/(101 × 10⁴) = 10.34 N/mm² (web 6.42 N/mm²).

[p349] Horizontal shear in the top flange at the right support: RB,h/2 + Tw/hs = 3.6/2 + 1.18 = 2.98 kN ≤ btf fy/√3 = 559 kN ✓.

[p350] Both shears are below half the resistance, so there is no reduction of the bending resistance.

[p351] 2.5 Member stability: LTB with minor-axis bending and torsion

[p352] LTB. With the supplied Mcr = 320 kNm:

[p354] h/b = 2.56 > 2, so curve c applies (UK NA, αLT = 0.49), with λ̄LT,0 = 0.4 and β = 0.75:

[p355] ΦLT = 1.5727;

[p356] χLT = 0.4006 (≤ 1/λ̄² = 0.4627).

[p357] f is conservatively taken as 1.0, because the LTBeam Mcr already contains the moment distribution and load height.

[p359] BS EN 1993-6 Annex A interaction:

[p361] Factors:

[p362] Mz,Rk = Wpl,z fy = 105.7 kNm.

[p363] Cmz = 0.90 (BS EN 1993-1-1 Table B.3: concentrated loads, zero end moments, αh = 0).

[p364] BRk is taken conservatively as the elastic value fy Ww = 17.59 kNm² (the plastic value would be 26.40 kNm²).

[p365] kw = 0.7 − 0.2 × 1.186/17.59 = 0.6865.

[p366] kzw = 1 − 7.2/105.7 = 0.9319.

[p367] kα = 1/(1 − My,Ed/Mcr) = 1/(1 − 133.5/320) = 1.7158. This large amplification reflects the slender, destabilised beam.

[p369] With the plastic bimoment resistance the result would be 0.593.

[p370] 2.6 Serviceability

[p371] SLS load level. Only ULS design values are supplied. The SLS (characteristic) crane loads are taken as the design values divided by γQ = 1.35, the BS EN 1991-3 Table A.1 value for crane actions. The design-value results are also shown as an upper bound. Self weight is excluded from the crane deflections.

[p372] Rotation. As instructed, the central rotation is taken as 1.05 × the rotation under the left wheel:

[p373] ULS: φc = 1.05 × 0.01484 = 0.01559 rad (= 0.893°);

[p374] SLS: φc = 0.01155 rad (= 0.662°).

[p375] For comparison, the elastic solution gives φ(mid)/φ(left wheel) = 1.055, which is consistent with the 1.05 factor.

[p376] Horizontal displacement at rail level (BS EN 1993-6 Table 7.1, δy ≤ L/600 = 12.5 mm). This is the lateral deflection of the shear centre plus the rotation × e:

[p379] Here δy,SC = ΣH a(3L² − 4a²)/(48EIz) at mid-span.

[p380] With characteristic loads, 9.1 mm ≤ 12.5 mm ✓. Even the design-value bound (12.3 mm) is within the limit, so the check is satisfied on either basis. About 42 % of the displacement comes from twist, so the torsional stiffness matters for this check.

[p381] Vertical deflection (BS EN 1993-6 Table 7.2, δz ≤ L/600 = 12.5 mm and ≤ 25 mm), wheel loads only: δz = 3.81 mm (characteristic) or 5.14 mm (design values) ✓.

[p382] Conclusions

[p383] The 533 × 210 × 101 UKB in S275 is adequate for the two-wheel crane loading at ULS.

[p384] The governing ULS interaction is the BS EN 1993-6 Annex A check (0.62). The large second-order factor kα = 1.72 reflects the low Mcr (destabilising top-flange load).

[p385] The SLS rail-level horizontal displacement is acceptable with characteristic crane loads, and twist contributes significantly to it.

[p387] C061 — Cavity-wall lintel: 300 × 100 × 46 UKPFC in S275 with a 240 × 10 underside plate, bending and torsion (ACC_24)

[p388] Adopted route.

[p389] Actions per BS EN 1990 + UK NA (permanent actions only). The brickwork and blockwork leaves are separate sources, so a leaf whose torque opposes the outer leaf is treated as favourable (γG,inf = 1.0) when torsion is maximised: BS EN 1990 6.4.3.1(4) and Table A1.2(B).

[p390] The channel’s shear centre S lies outside the web (e0 from the web centreline), so every load line is eccentric to S.

[p391] Torsion: elastic St Venant + warping analysis with twist prevented and warping free at both ends (as stated); 5.0 m span, uniformly distributed torque.

[p392] Cross-section: elastic criterion of BS EN 1993-1-1 6.2.1(5), combining major-axis bending, the twist-induced minor-axis moment Mz = φMy and the warping stress B/Ww.

[p393] Shear with torsion: 6.2.7(9), Eq. (6.27) for channels.

[p394] LTB: 6.3.2.3 + UK NA, curve d for “other hot-rolled sections”; Mcr per NCCI SN003.

[p395] Combined LTB, minor-axis bending and torsion: BS EN 1993-6 Annex A, applied as recommended in SCI P385.

[p396] The 240 × 10 plate is non-composite: it carries the outer leaf to the channel but is ignored in the resistances.

[p397] γM0 = γM1 = 1.0.

[p398] 2.1 Section properties

[p399] Section 300 × 100 × 46 UKPFC (SCI P363): h = 300, b = 100, tw = 9.0, tf = 16.5, r = 15 mm; A = 58.0 cm²; Iy = 8230 cm⁴, Iz = 568 cm⁴; Wel,y = 549 cm³, Wel,z = 81.7 cm³ (to the toes); Wpl,y = 641 cm³, Wpl,z = 148 cm³; Iw = 0.0813 dm⁶, IT = 36.8 cm⁴; shear-centre distance from the web centreline e0 = 3.67 cm.

[p400] Material. S275 with tf = 16.5 mm > 16 mm, so fy = 265 N/mm² and fu = 410 N/mm² (BS EN 10025-2, UK NA). ε = 0.9417.

[p401] Class (Table 5.2): flange c/tf = 76/16.5 = 4.61 ≤ 9ε = 8.48; web d/tw = 26.3 ≤ 72ε = 67.8. The section is Class 1, but because torsion is present it is verified elastically.

[p402] Geometry for the load lines. x is measured from the outer face of the web, positive towards the toes and the inner leaf.

[p403] Centroid: cy = 30.5 mm from the geometry (check: Iz/(b − cy) = 81751 mm³, matching Wel,z).

[p404] Shear centre: xS = tw/2 − e0 = 4.5 − 36.7 = −32.2 mm.

[p405] Outer leaf centreline: x = −(80 + 102/2) = −131 mm. Inner leaf centreline: x = 20 + 90/2 = 65 mm.

[p406] Lever arms about S: outer leaf −98.8 mm; inner leaf +97.2 mm; channel self weight (at C) +62.7 mm.

[p407] Warping properties. hs = h − tf = 283.5 mm and b’ = b − tw/2 = 95.5 mm.

[p408] Sectorial coordinate: at the toes ωmax = (hs/2)(b’ − e0) = 8335 mm²; at the web–flange junctions (hs/2)e0 = 5202 mm², opposite sign.

[p409] Warping modulus: Ww = Iw/ωmax = 9.7542 × 10⁶ mm⁴.

[p410] Maximum sectorial first moment in the flange: Sω = tf(hs/2)(b’ − e0)²/2 = 4.0433 × 10⁶ mm⁴.

[p411] Torsion parameter: a = √(EIw/GIT) = 757 mm, so L/(2a) = 3.303.

[p412] 2.2 Actions and combinations

[p413] Characteristic line loads, as supplied: outer leaf 4.50 kN/m (2.25 kN/m² × 2.0 m), inner leaf 3.00 kN/m (1.50 kN/m² × 2.0 m), channel self weight 0.45 kN/m. The plate’s own weight (≈0.18 kN/m) is not among the supplied loads; it would add about 2 % to the bending and nothing significant to the torque (its lever arm about S is only ≈ 8 mm).

[p414] Characteristic torque about S (anticlockwise positive):

[p416] The outer leaf dominates, so the section tends to rotate towards the outer leaf.

[p417] ULS combinations (permanent only; (6.10a) γG,sup = 1.35 governs over (6.10b) 1.25):

[p418] 2.3 Bending and shear effects

[p419] The lintel is simply supported over the 5.0 m effective span: My,Ed = wEdL²/8 and VEd = wEdL/2.

[p420] Combination A: My,Ed = 10.732 × 5²/8 = 33.54 kNm and VEd = 26.83 kN.

[p421] Combination B: 29.77 kNm and 23.81 kN.

[p422] 2.4 Torsional effects

[p423] The uniformly distributed torque tEd acts with twist prevented and warping free at both ends:

[p427] L/(2a) = 3.30 is large, so St Venant torsion carries most of the torque and the bimoment is modest.

[p428] 2.5 Cross-section resistance

[p429] Normal stress at mid-span (critical flange toe). The components are summed as absolute values, which is conservative:

[p431] Shear with torsion at the supports.

[p432] Shear area: Av = A − 2btf + (tw + r)tf = 2896 mm², so Vpl,Rd = 443.1 kN.

[p433] Shear buckling: hw/tw = 29.7 ≤ 72ε/η, so it is not relevant.

[p434] Torsional shear stresses (flange, St Venant τt = Tt tf/IT; warping τw = Tw Sω/(Iw tf)): comb. A 13.2 / 0.38 N/mm²; comb. B 21.9 / 0.64 N/mm².

[p435] Eq. (6.27):

[p437] Comb. A: Vpl,T,Rd = (0.9649 − 0.0025) × 443.1 = 426.4 kN ≥ 26.83 kN (0.063) ✓.

[p438] Comb. B: 415.0 kN ≥ 23.81 kN ✓.

[p439] The shear forces are far below 0.5Vpl,T,Rd, so the bending resistance is not reduced.

[p440] 2.6 Member stability: LTB with minor-axis bending and torsion

[p441] Elastic critical moment (NCCI SN003; uniform load, C1 = 1.127; k = kw = 1). zg = 0 is used: the resultant load acts below S because the outer leaf bears on the plate at the bottom of the channel, so this is conservative.

[p443] My,Rk = Wpl,y fy = 169.9 kNm, so λ̄LT = √(169.9/147.8) = 1.072.

[p444] Curve d (αLT = 0.76; UK NA, other hot-rolled sections), λ̄LT,0 = 0.4, β = 0.75: ΦLT = 1.1861, χLT = 0.5196.

[p445] kc = 1/√C1 = 0.942, f = 0.9753, χLT,mod = 0.5328.

[p446] Mb,Rd = 90.5 kNm.

[p447] BS EN 1993-6 Annex A interaction:

[p449] Inputs: Mz,Ed = φMy (Cmz = 1.0, conservative); Mz,Rk = Wpl,z fy = 39.2 kNm; BRk = fy Ww = 2.585 kNm² (elastic, conservative); kα = 1/(1 − My,Ed/Mcr).

[p450] 2.7 Serviceability

[p451] Vertical deflection under the characteristic load wk = 7.95 kN/m:

[p453] For reference, the UK NA to BS EN 1993-1-1 (NA.2.23) suggests L/360 = 13.9 mm for members supporting brittle finishes, so the deflection is small ✓.

[p454] Twist (characteristic, St Venant + warping):

[p455] Both leaves: φ = 0.0109 rad (0.62°). The outer edge of the plate (bearing of the outer leaf, 128 mm from S) drops a further φ × 128 = 1.4 mm.

[p456] Outer leaf built first (construction stage): φ = 0.0362 rad (2.08°), with a drop of 4.6 mm at the plate edge.

[p457] Assessment.

[p458] With both leaves in place the twist and the extra drop at the outer-leaf bearing are small and should not distress the masonry.

[p459] The rotation is about 3.3 times larger if the outer leaf is built first. Building both leaves together (or the inner leaf first), or propping the lintel until the masonry has cured, keeps the movement at the outer leaf small.

[p460] Conclusions

[p461] ULS (all three combinations): cross-section stresses ≤ 0.30 fy, shear with torsion ≤ 0.06, and the BS EN 1993-6 Annex A interaction ≤ 0.41 (combination A governs; the torsion-dominated combinations are lower).

[p462] The 300 × 100 × 46 UKPFC in S275 is adequate as the lintel.

[p463] Torsion is modest because the channel’s shear centre lies outside the web, towards the outer leaf, which partly balances the eccentric loads.

[p464] SLS: deflection L/1336; twist 0.6° with both leaves. The construction sequence (outer leaf first) should be controlled.

[p465] The plate’s own bending and its welds are outside the stated scope.

[p467] C062 — Cavity-wall lintel: 300 × 100 × 8 hot-finished RHS in S355 with a 240 × 10 underside plate (ACC_24)

[p468] Adopted route.

[p469] Same member configuration as the preceding lintel (C061): 5.0 m effective span, simply supported for vertical bending, laterally unrestrained, twist prevented and warping free at the ends. The 240 × 10 plate is non-composite.

[p470] Actions per BS EN 1990 + UK NA, permanent only: (6.10a) γG,sup = 1.35 governs, with γG,inf = 1.0 for the favourable leaf when maximising torsion (BS EN 1990 6.4.3.1(4)).

[p471] Resistances per BS EN 1993-1-1 + UK NA. For a closed section the torsion is St Venant torsion and warping may be neglected (6.2.7(7)), so τt = T/Wt.

[p472] Shear with torsion: 6.2.7(9), Eq. (6.28) for structural hollow sections.

[p473] Interaction with bending: 6.2.8.

[p474] LTB: 6.3.2.2(4), with Mcr for a closed section.

[p475] 2.1 Section properties

[p476] Section: 300 × 100 × 8 hot-finished RHS (BS EN 10210-2 / SCI P363), 300 mm deep: A = 60.8 cm², Iy = 6300 cm⁴, Iz = 1080 cm⁴, Wel,y = 420 cm³, Wpl,y = 546 cm³, IT = 3070 cm⁴, Wt = 387 cm³. Mass 47.7 kg/m (= 0.47 kN/m, consistent with the labelled 0.47 kN/m).

[p477] Material: S355 to BS EN 10210-1, t = 8 mm, so fy = 355 N/mm² and fu = 470 N/mm². ε = 0.8136. γM0 = γM1 = 1.0.

[p478] Classification for major-axis bending (c = b − 3t, h − 3t):

[p479] compression flange: c/t = 76/8 = 9.50 ≤ 33ε = 26.8;

[p480] web: 34.50 ≤ 72ε = 58.6.

[p481] The section is Class 1.

[p482] Shear centre = centroid, at mid-width: x = 50 mm from the outer (left) face.

[p483] Load lines (x from the left face of the RHS, + towards the inner leaf):

[p484] outer leaf centreline x = −(80 + 51) = −131 mm, lever about S = −181 mm;

[p485] inner leaf centreline x = 20 + 45 = 65 mm, lever = +15 mm;

[p486] RHS self weight through S.

[p487] 2.2 Actions and combinations

[p488] Characteristic line loads (as labelled): outer leaf 5.18 kN/m, inner leaf 3.0 kN/m, RHS 0.47 kN/m. The plate’s own weight is not among the supplied loads.

[p489] Characteristic torque:

[p491] The RHS shear centre is at mid-width, so the outer leaf acts with a large lever arm.

[p492] 2.3 Bending effects

[p494] The support shear is VEd = wEdL/2 = 29.19 kN (A).

[p495] 2.4 Torsional moments and rotation

[p496] With twist prevented at both ends and a uniform torque, T(z) varies linearly from tL/2 at the supports to zero at mid-span. The St Venant twist is greatest at mid-span:

[p498] Characteristic (both leaves): φ = 0.00112 rad = 0.064°.

[p499] 2.5 Cross-section resistance: bending, torsion, shear and their combination

[p500] Bending: Mc,Rd = Wpl,y fy/γM0 = 546 × 355 × 10⁻³ = 193.8 kNm ≥ 36.49 kNm (0.188) ✓.

[p501] Torsion: TRd = Wt fy/(√3γM0) = 387 × 10³ × 205.0 × 10⁻⁶ = 79.3 kNm ≥ 3.16 kNm (largest, comb. C; 0.040) ✓.

[p502] Shear: Av = Ah/(b + h) = 4560 mm², so Vpl,Rd = 934.6 kN. Shear buckling is not relevant: hw/t = 35.5 ≤ 72ε/η = 58.6.

[p503] Shear with torsion (Eq. 6.28):

[p505] For comb. C: 897.3 kN ≥ 18.66 kN ✓.

[p506] Combined stresses. At mid-span T = V = 0 and σ = My/Wel,y = 86.9 N/mm². At the supports M = 0 and τ = VEd/Av + τt = 14.2 N/mm² ≪ fy/√3. VEd/Vpl,T,Rd < 0.5 throughout, so the bending resistance needs no reduction (6.2.8(2), (4)).

[p507] The twist-induced minor-axis moment φMy ≈ 0.055 kNm is negligible.

[p508] 2.6 Member stability

[p509] The RHS is laterally unrestrained over 5.0 m with fork supports. Warping is negligible for the closed section, and C1 is conservatively taken as 1.0:

[p512] LTB effects may be neglected (6.3.2.2(4), λ̄LT,0 = 0.4 per UK NA). Checks:

[p513] With the inner-leaf load applied on top of the section (destabilising: C1 = 1.127, C2 = 0.454, zg = +150 mm), Mcr = 1614 kNm, so the conclusion is unchanged.

[p514] SCI P363 gives Lc = 6.14 m (C1 = 1.0) for this section, which exceeds 5.0 m.

[p515] The second-order amplification of torsion, 1/(1 − MEd/Mcr) = 1.025, is negligible.

[p516] 2.7 Serviceability

[p517] Vertical deflection (characteristic, wk = 8.65 kN/m):

[p519] Twist:

[p520] Both leaves: 0.064°. The outer edge of the plate (210 mm from S) moves only 0.24 mm.

[p521] Outer leaf only (construction stage): 0.068°, i.e. 0.25 mm.

[p522] The torsional stiffness of the closed section makes the rotation negligible, in contrast to the open-channel lintel of C061 (≈ 0.6°, ≈ 1.4 mm). The construction sequence is therefore not critical.

[p523] Conclusions

[p524] All ULS utilisations are low: bending 0.19, shear with torsion 0.03, torsion 0.04. LTB is negligible (λ̄LT = 0.36).

[p525] SLS: deflection L/940 and twist below 0.1°.

[p526] The 300 × 100 × 8 RHS in S355 is adequate as the lintel. Its closed section resists the eccentric outer-leaf load almost entirely by St Venant torsion with negligible rotation.

[p527] The underside plate’s own bending and its welds are outside the stated scope.

[p529] C063 — Tension member and bolted/welded end connection: cold-formed 120 × 120 × 6.3 SHS in S460, NEd = 1220 kN (ACC_24)

[p530] Adopted route.

[p531] Member: BS EN 1993-1-1 6.2.3 (tension) + UK NA.

[p532] Connection: BS EN 1993-1-8 + UK NA:

[p533] spacing per Table 3.3;

[p534] Category A bearing-type bolts per 3.4.1 and Table 3.4, group per 3.7, long joints per 3.8;

[p535] block tearing per 3.10.2;

[p536] fillet welds by the simplified method, 4.5.3.3, using the lower-grade properties for parts of different grades;

[p537] welding near cold-formed zones per 4.14.

[p538] Partial factors per the UK NAs.

[p539] Interpretation of the joint. The 160 mm plate is wider than the 120 mm tube. It is therefore taken to pass through slots cut in two opposite walls of the SHS, projecting 20 mm beyond each face. Each slot is welded on both faces of the plate, which gives the four longitudinal weld lines (4 × 275 mm). The 270 mm bolted end of the plate (60 + 75 + 75 + 60) is lapped onto the connected element in single shear.

[p540] 2.1 Section and material properties

[p541] SHS 120 × 120 × 6.3, cold formed (BS EN 10219-2). This thickness is not in the SCI P363 cold-formed range, so the properties come from the BS EN 10219-2 Annex B formulae, with corner radii ro = 2.5t = 15.75 mm and ri = 1.5t = 9.45 mm for 6 < t ≤ 10 mm. The same formulae reproduce the tabulated areas of the 6.0 and 8.0 mm sections.

[p543] Materials:

[p544] The UK NA requires fy and fu from the product standards.

[p545] 2.2 Connection details

[p546] Geometry. Two bolt lines 80 mm apart, each 40 mm from the plate edges (40–80–40 = 160 mm). Three bolts per line at p1 = 75 mm. End distance e1 = 60 mm to the free end of the plate. The welded zone is 275 mm and the plate is 545 mm long.

[p547] Spacing check (BS EN 1993-1-8 Table 3.3, d0 = 33 mm):

[p548] All minimum spacings are met, though with little margin (e2 and p2 are within 1 mm of their limits).

[p549] Slot detail (engineering condition). The slots must stop at the end of the inserted plate, with the fillet welds returned around the plate end so that each slot is closed.

[p550] If the slot were left open beyond the plate, the tube would carry the full force on its net section there. With a slot width of 42 mm:

[p553] The closed-slot detail is therefore a condition of the verification below.

[p554] Welding near the cold-formed corners (BS EN 1993-1-8 4.14, Table 4.2):

[p555] The slot edges are 39 mm from the outer faces, so the weld toes are at about 31 mm.

[p556] This lies within 5t of the cold-formed corner zone (which ends 15.8 mm from the face; the 5t band extends to 47.2 mm).

[p557] Welding there is permitted for ri/t = 1.5 with t ≤ 10 mm in fully killed steel. S460NH/MH is fully killed ✓.

[p558] 2.3 Partial factors

[p559] 2.4 SHS resistance

[p560] Tension (6.2.3, gross yielding; the tube has no holes outside the closed slot):

[p562] Local shear of the tube walls at the welded connection. The force passes from the four weld lines into the slotted walls in shear along the welds:

[p564] 2.5 Steel plate resistance (160 × 40, S355)

[p565] Gross yielding: Npl,Rd = 160 × 40 × 345 × 10⁻³ = 2208 kN.

[p566] Net section through two holes: Anet = 40 × (160 − 2 × 33) = 3760 mm², so Nu,Rd = 0.9 × 3760 × 470/1.1 = 1446 kN.

[p567] Nt,Rd = min = 1446 kN ≥ 1220 kN (0.844) ✓.

[p568] Block tearing (3.10.2(2), concentric). The bolts bear towards the free end of the plate. The block containing the bolt group is bounded by:

[p569] two shear planes along the bolt lines, from the free end through all three rows: Anv = 2 × 40 × (60 + 2 × 75 − 2.5 × 33) = 10200 mm²;

[p570] a tension plane between the lines at the innermost row: Ant = 40 × (80 − 33) = 1880 mm².

[p571] The alternative pattern (outer strips) gives the same areas.

[p573] 2.6 Bolt group (Category A, single shear)

[p574] Shear resistance per bolt. The other ply is not specified, so the shear plane is conservatively taken through the threads:

[p576] Through the shank it would be 271.4 kN.

[p577] Bearing on the 40 mm plate (Table 3.4). Both bolt lines are edge lines:

[p578] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(1.694; 1.694; 2.5) = 1.694.

[p579] End bolts: αb = min(e1/3d0; fub/fu; 1) = 0.606, so Fb,Rd = k1 αb fu d t/γM2 = 463.2 kN.

[p580] Inner bolts: αb = p1/3d0 − 1/4 = 0.508, so Fb,Rd = 387.9 kN.

[p581] Group (3.7). For every bolt Fv,Rd ≤ Fb,Rd, so the group resistance is the sum of the individual resistances. The joint is short (Lj = 150 mm < 15d = 450 mm, βLf = 1.0):

[p583] With the shank in the shear plane the resistance would be 1629 kN. The ply that the plate is bolted to must provide at least the same bearing resistance.

[p584] 2.7 Fillet welds and conclusion

[p585] The plate (S355) is welded to the SHS (S460), so the weld design uses the lower grade: fu = 470 N/mm², βw = 0.9 (Table 4.1). Throat a = 8/√2 = 5.66 mm.

[p587] The effective length of each line is conservatively taken as 275 − 2a = 263.7 mm (4.5.1). The weld is not long: Lw < 150a = 849 mm, so no 4.11 reduction applies.

[p589] With the full 275 mm length it would be 1501 kN.

[p590] Conclusion.

[p591] The cold-formed 120 × 120 × 6.3 SHS in S460 and its connection are adequate for NEd = 1220 kN.

[p592] The member governs (gross yielding, 0.97), followed by the bolt group (0.94).

[p593] Condition: the slots in the SHS must be closed, i.e. stopped at the plate end with returned welds. An open slot would reduce the tube to a net-section resistance of about 954 kN, which is less than NEd.

[p595] C064 — Lattice-girder top chord in S690: hot-finished 200 × 120 × 8 RHS (ACC_26)

[p596] Adopted route. BS EN 1993-1-1:2005 + UK NA, extended to S690 by BS EN 1993-1-12 (high-strength steels up to S700) and its UK NA:

[p597] BS EN 1993-1-12 makes the BS EN 1993-1-1 rules apply, with the S460 buckling curves used for S500–S700. For hot-finished hollow sections that is curve a0 (Table 6.2).

[p598] Plastic global analysis is restricted for these grades. The chord forces here come from an elastic truss analysis, and plastic resistance is used only at cross-section level.

[p599] Checks:

[p600] Classification per Table 5.2, conservatively under pure compression (as instructed).

[p601] Cross-section per 6.2.6 (shear) and 6.2.9.1(5) (N + M, RHS).

[p602] Member per 6.3.1 and 6.3.3, with interaction factors by Method 2 (Annex B, Table B.1, closed section not susceptible to torsional deformation).

[p603] γM0 = γM1 = 1.0. Only the prescribed S690 chord is verified; welded joints and alternative sections are outside the task.

[p604] 2.1 Actions and properties

[p605] Local design effects. The diagonals meet the top chord at A and C, and there is no web member at B. Between A and C the chord therefore spans 3.6 m, carries FB,d = 80 kN at mid-span, and has the supplied hogging moments of 36 kNm at A and C. FA,d and FC,d go directly into the nodes.

[p607] So My,Ed = 36 kNm, hogging at A and C and sagging at B. The shear either side of B is VEd = F/2 = 40 kN (equal end moments add no shear). NEd = 1880 kN compression between A and C, from the truss analysis. The chord self weight (0.37 kN/m) is not supplied and is negligible.

[p608] Section. 200 × 120 × 8 hot-finished RHS (BS EN 10210-2 geometry; SCI P363), 200 mm deep (vertical), so bending in the truss plane is about y–y: A = 48.0 cm², Iy = 2530 cm⁴, Iz = 1130 cm⁴, iy = 7.26 cm, iz = 4.85 cm, Wel,y = 253 cm³, Wpl,y = 313 cm³, IT = 2500 cm⁴.

[p609] Material. S690 hot-finished, quenched and tempered: fy = 690 N/mm² and fu = 770 N/mm² (t ≤ 50 mm). These are the BS EN 1993-1-12 Table 3.1 values for S690Q, assumed because the hollow-section product standard is not stated. ε = √(235/690) = 0.5836; λ1 = 93.9ε = 54.81.

[p610] 2.2 Classification (conservatively, all walls in compression)

[p611] 200 mm walls: c/t = (h − 3t)/t = 176/8 = 22.00. This lies between 33ε = 19.26 and 38ε = 22.18, so they are Class 2.

[p612] 120 mm walls: c/t = 96/8 = 12.00 ≤ 33ε, so they are Class 1.

[p613] The cross-section is Class 2 even under pure compression, so it is Class 2 or better for the actual N + M. Plastic cross-section resistance may be used; the gross area is effective.

[p614] 2.3 Cross-section interaction

[p615] Shear and shear buckling.

[p616] hw/t = (200 − 16)/8 = 23.0 ≤ 72ε/η = 42.0 (η = 1.0 for grades above S460), so shear buckling does not occur.

[p617] Av = Ah/(b + h) = 4800 × 200/320 = 3000 mm², so Vpl,Rd = 3000 × 690/√3 = 1195 kN.

[p618] VEd/Vpl,Rd = 0.033 < 0.5, so shear does not reduce the bending resistance (6.2.8(2)).

[p619] Bending with axial compression (6.2.9.1(5)):

[p623] 2.4 Flexural buckling reduction factors

[p624] Curve a0 (α = 0.13), as the S460 curve for hot-finished hollow sections per BS EN 1993-1-12:

[p625] 2.5 Member interaction

[p626] LTB susceptibility. The closed RHS (h/b = 1.67) is torsionally stiff. With lateral restraints 1.8 m apart, Mcr = (π/L)√(EIzGIT) = 3826 kNm, so λ̄LT = √(Mpl,y,Rd/Mcr) = 0.238 ≤ 0.4. LTB can be ignored (6.3.2.2(4)): χLT = 1.0, and Table B.1 (not susceptible to torsional deformation) applies.

[p627] Equivalent uniform moment factor (Table B.3). This is taken between the points braced against in-plane deflection, A and C: Mh = −36 kNm at both ends (ψ = 1) and Ms = +36 kNm at B (concentrated load), so αs = Ms/Mh = −1.0. For −1 ≤ αs < 0 with 0 ≤ ψ ≤ 1 and a concentrated load: Cmy = −0.8αs = 0.80 (≥ 0.4). Because |Ms| = |Mh|, the alternative αh = Mh/Ms = −1 row gives the same value, 0.90 + 0.10αh = 0.80. Mz,Ed = 0.

[p628] Interaction factors (Table B.1, Class 1/2, RHS):

[p631] kzy = 0.6kyy = 0.7222.

[p632] Eq. (6.61):

[p634] Eq. (6.62):

[p636] Sensitivity checks (not required, but they confirm the margin):

[p637] Elastic (Class 3) resistances throughout:

[p638] cross-section σ = N/A + M/Wel,y = 391.7 + 142.3 = 534.0 N/mm² (0.77 fy);

[p639] Eq. (6.61) with kyy = 1.1109 gives 0.945.

[p640] Curve a (α = 0.21) instead of a0: χy = 0.7308, and Eq. (6.61) = 0.983.

[p641] Both are ≤ 1.0.

[p642] Conclusions

[p643] Local effects: My,Ed = 36 kNm (hogging at A and C, sagging at B), VEd = 40 kN, NEd = 1880 kN.

[p644] Class 2 (conservatively, in compression). The cross-section N + M utilisation is 0.29, and shear is negligible.

[p645] Buckling: χy = 0.793 (Lcr,y = 3.6 m) and χz = 0.904 (Lcr,z = 1.8 m). LTB is not relevant.

[p646] Member interaction: Eq. (6.61) = 0.92 (governs, in-plane buckling with bending) and Eq. (6.62) = 0.75.

[p647] The hot-finished 200 × 120 × 8 RHS in S690 is adequate for the top chord.

[p649] C065 — Internal column with axial load only: 356 × 368 × 177 UC in S460M (ACC_26)

[p650] Adopted route.

[p651] BS EN 1993-1-1:2005 with the UK National Annex: classification (Table 5.2), cross-section compression (6.2.4), flexural buckling (6.3.1).

[p652] Buckling curves from Table 6.2 for S460.

[p653] Material strengths from BS EN 10025-4, as the UK NA requires (product-standard values, based on the thickest element).

[p654] Nominal beam-reaction eccentricities of 100 mm from the column faces per NCCI SN048b.

[p655] γM0 = γM1 = 1.0.

[p656] 2.1 Axial force in the checked segment and properties

[p657] Checked segment. This is the 4 m length between the upper and lower beam levels (buckling length 4 m). It carries the load from above plus the four reactions at the upper level. The four reactions at the lower level enter the column at the bottom of this segment and are carried by the length below.

[p659] Moments. Each reaction acts 100 mm from the face it bears on (SN048b):

[p660] flange-face reactions: 225 × (100 + h/2) = 63.9 kNm each;

[p661] web-face reactions: 225 × (100 + tw/2) = 24.1 kNm each.

[p662] The spans and loads about each axis are identical, so the opposing reactions balance at both levels. The net moment is zero, and the segment carries axial load only, as stated.

[p663] The self weight of the segment is not included because it is not supplied; at ULS it would be about 9.4 kN (see 2.4).

[p664] Section. 356 × 368 × 177 UC (SCI P363): h = 368.2, b = 372.6, tw = 14.4, tf = 23.8, r = 15.2, d = 290.2 mm; A = 226 cm²; iy = 15.9 cm, iz = 9.54 cm; 177.0 kg/m.

[p665] Material. S460M to BS EN 10025-4. The thickest element is tf = 23.8 mm (16 < t ≤ 40 mm), so fy = 440 N/mm² and fu = 540 N/mm². ε = √(235/440) = 0.7308.

[p666] 2.2 Classification (compression)

[p667] Flange outstand: cf = (b − tw − 2r)/2 = 163.9 mm, so cf/tf = 6.887. This lies between 9ε = 6.577 and 10ε = 7.308, so the flange is Class 2.

[p668] Web: cw/tw = 290.2/14.4 = 20.15 ≤ 33ε = 24.12, so the web is Class 1.

[p669] Overall: Class 2. The gross area is effective.

[p670] 2.3 Compression resistance (6.2.4, Eq. 6.10)

[p672] 2.4 Minor-axis buckling

[p673] Lcr,z = 4.0 m and λ1 = 93.9ε = 68.63:

[p675] Table 6.2: rolled H-section with h/b = 0.99 ≤ 1.2 and tf ≤ 100 mm, in S460, so curve a (α = 0.21) applies about z–z.

[p678] Notes on this result:

[p679] Major-axis buckling is not critical: λ̄y = 0.367 and Nb,y,Rd = 9560 kN.

[p680] Adding the segment’s ULS self weight (≈ 9 kN) gives 0.986. The column remains adequate.

[p681] With the BS EN 1993-1-1 Table 3.1 strength (fy = 460 N/mm² for t ≤ 40 mm) instead of the product-standard value required by the UK NA, Nb,z,Rd would be 9153 kN (0.948).

[p682] 2.5 Weight comparison

[p683] The comparison section is 356 × 406 × 235 UC in S355, used only for mass (not redesigned or verified, as instructed).

[p685] That is about 232 kg saved over the 4 m column length.

[p686] Conclusions

[p687] Checked segment (between the beam levels): NEd = 8675 kN, axial only (balanced reactions).

[p688] The section is Class 2 in compression (flange-governed).

[p689] Nc,Rd = 9944 kN (0.87). Nb,z,Rd = 8809 kN (0.985) governs.

[p690] The 356 × 368 × 177 UC in S460M is adequate, and it is 24.7 % (≈ 58 kg/m) lighter than the 356 × 406 × 235 UC in S355.


Table 1


Case | Member / topic | Governing check | Utilisation | Outcome

C052 | 150 × 150 × 5 SHS S355 column, simple construction | SN048b interaction | 0.79 | Adequate

C054 | 250 × 150 × 8 RHS S355 edge beam in torsion | Bending (torsion 0.03) | 0.26 | Adequate; ends must prevent twist (3.10 kNm each)

C057 | Braced multi-storey frame, sway sensitivity | αcr (storey 2) | αcr,min = 31.8 ≥ 10 | Not sensitive; first-order analysis is sufficient

C058 | 254 × 254 × 73 UKC S275, eccentric hung load | Elastic σx, top-flange tip | 0.976 | Adequate; 2.2° SLS twist to be accommodated

C059 | 533 × 210 × 101 UKB S275 crane beam | BS EN 1993-6 Annex A | 0.62 | Adequate; SLS horizontal 9.1 ≤ 12.5 mm

C061 | 300 × 100 × 46 PFC S275 lintel | BS EN 1993-6 Annex A | 0.41 | Adequate; control the leaf construction sequence

C062 | 300 × 100 × 8 RHS S355 lintel | Bending | 0.19 | Adequate

C063 | Cold-formed 120 × 120 × 6.3 SHS S460 tie + connection | SHS gross yielding | 0.97 | Adequate, provided the slots are closed

C064 | 200 × 120 × 8 RHS S690 top chord | Eq. (6.61) | 0.92 | Adequate

C065 | 356 × 368 × 177 UC S460M column | Minor-axis buckling | 0.985 | Adequate; 24.7 % lighter than the S355 option


Table 2


Condition | This column

Column in simple construction; moments are nominal (eccentric reactions only) | ✓ (beams on flexible end plates, pinned base)

Section Class 1, 2 or 3 | Class 2 ✓

Linear moment diagrams with the moment at one end and zero at the pinned base (ψ = 0) | ✓

Restrained laterally in both directions at the floors, no intermediate restraint | ✓ (Lcr = 3.5 m about both axes)

Axial ratio NEd/Nb,y,Rd ≤ 0.83, so that kyy ≤ 1.0 for ψ = 0 | 470/824 = 0.570 ≤ 0.83 ✓


Table 3


Check | Effect | Resistance | Ratio

Bending (Class 1) | 46.5 kNm | 177.9 kNm | 0.26

Shear with torsion | 31.0 kN | 756 kN | 0.041

Torsion | 3.10 kNm | 103.7 kNm | 0.030

LTB | λ̄LT = 0.28 ≤ 0.4 | – | neglected

SLS twist | 0.052° | – | negligible


Table 4


Action | Factor | Source

Permanent (unfavourable) | ξγG = 0.925 × 1.35 = 1.249, taken as 1.25 | UK NA Table NA.A1.2(B)

Wind (leading) | γQ = 1.5 | UK NA Table NA.A1.2(B)

Snow on roof, H ≤ 1000 m (accompanying) | γQψ0 = 1.5 × 0.5 = 0.75 | UK NA Table NA.A1.1

Office imposed load, category B (accompanying) | γQψ0 = 1.5 × 0.7 = 1.05 | UK NA Table NA.A1.1


Table 5


Level | Tributary height (m) | Wind per braced bay (kN)

Roof | 4.5/2 = 2.25 | 84.38

3rd floor | 4.5 | 168.75

2nd floor | 4.5 | 168.75

1st floor | (5.0 + 4.5)/2 = 4.75 | 178.12

(ground) | 5.0/2 = 2.50 | 93.75, straight into the foundations


Table 6


Storey | h (mm) | δH,Ed (mm) | HEd (kN) | VEd (kN)

4 (3rd floor – roof) | 4500 | 40.0 − 31.1 = 8.9 | 87.02 | 529.2

3 (2nd – 3rd floor) | 4500 | 31.1 − 20.9 = 10.2 | 269.36 | 3247.4

2 (1st – 2nd floor) | 4500 | 20.9 − 10.2 = 10.7 | 451.70 | 5965.7

1 (ground – 1st floor) | 5000 | 10.2 − 0 = 10.2 | 643.42 | 8683.9


Table 7


Storey | HEd/VEd | h/δH,Ed | αcr | αcr ≥ 10?

4 | 0.1644 | 505.6 | 83.1 | ✓

3 | 0.0829 | 441.2 | 36.6 | ✓

2 | 0.0757 | 420.6 | 31.8 | ✓

1 | 0.0741 | 490.2 | 36.3 | ✓


Table 8


Check | Result | Ratio

Hole in tension flange (6.2.5(4)) | 1084 ≥ 994 kN, so the hole is ignored for My | ✓

Cross-section, elastic σx (top flange tip) | 268.3 ≤ 275 N/mm² | 0.976

Cross-section, bottom flange with hole | 250.1 N/mm² | 0.91

Shear with torsion | 51.9 ≤ 359 kN | 0.14

LTB + minor axis + torsion (EN 1993-6 Annex A) | 0.734 | 0.73

Permanent twist (SLS) | 2.21° at mid-span | –


Table 9


Quantity | Value

Bimoment under the left wheel, B(3.0) | 1.186 kNm²

Bimoment under the right wheel, B(6.0) | 0.997 kNm²

Maximum bimoment | 1.186 kNm² at z = 3.00 m

Total torque reactions, left / right | 0.800 / 1.200 kNm

St Venant torque at the supports, left / right | 0.508 / 0.586 kNm

Warping torque at the right support | 0.614 kNm

Twist under the left wheel (ULS) | 0.01484 rad (0.851°)


Table 10


Check | Result | Ratio

Cross-section (elastic, z = 3.0 m) | 104.3 ≤ 265 N/mm² | 0.39

Shear with torsion (right support) | 67.5 ≤ 926 kN | 0.07

LTB alone | 133.5 ≤ 277.1 kNm | 0.48

LTB + Mz + torsion (EN 1993-6 Annex A) | 0.617 | 0.62

SLS horizontal at rail (characteristic) | 9.1 ≤ 12.5 mm | 0.73

SLS vertical (characteristic) | 3.8 ≤ 12.5 mm | ✓


Table 11


Combination | Factors (outer / inner / self wt) | wEd (kN/m) | tEd (kNmm/m) | My,Ed (kNm) | VEd (kN)

A – maximum bending | 1.35 / 1.35 / 1.35 | 10.732 | −168.4 | 33.54 | 26.83

B – maximum torsion, both leaves | 1.35 / 1.00 / 1.00 | 9.525 | −280.4 | 29.77 | 23.81

C – construction stage, outer leaf built first (judgement) | 1.35 / – / 1.00 | 6.525 | −572.0 | 20.39 | 16.31


Table 12


 | Comb. A | Comb. B | Comb. C

Bimoment at mid-span (kNm²) | 0.0894 | 0.1488 | 0.3036

Twist at mid-span, ULS (rad) | 0.0147 | 0.0244 | 0.0498

Support torque T (kNm) | 0.421 | 0.701 | 1.430

of which St Venant / warping (kNm) | 0.294 / 0.127 | 0.489 / 0.212 | 0.998 / 0.432


Table 13


 | Comb. A | Comb. B | Comb. C

σMy (N/mm²) | 61.1 | 54.2 | 37.1

σw = B/Ww (N/mm²) | 9.2 | 15.3 | 31.1

σMz, with Mz = φMy (N/mm²) | 6.0 | 8.9 | 12.4

σx,Ed (≤ fy = 265) | 76.3 (0.29) ✓ | 78.4 (0.30) ✓ | 80.7 (0.30) ✓


Table 14


 | Comb. A | Comb. B | Comb. C

My,Ed/Mb,Rd | 0.3706 | 0.3289 | 0.2253

Mz,Ed/Mz,Rk | 0.0125 | 0.0185 | 0.0259

kα | 1.293 | 1.252 | 1.160

kw kzw kα B/BRk | 0.0306 | 0.0487 | 0.0898

Total | 0.414 ✓ | 0.396 ✓ | 0.341 ✓


Table 15


Combination | Factors (outer / inner / self wt) | wEd (kN/m) | tEd (kNmm/m)

A – maximum bending | 1.35 / 1.35 / 1.35 | 11.678 | −1205.0

B – maximum torsion, both leaves | 1.35 / 1.00 / 1.00 | 10.463 | −1220.7

C – construction stage, outer leaf first (judgement) | 1.35 / – / 1.00 | 7.463 | −1265.7


Table 16


 | A | B | C

TEd at supports (kNm) | 3.012 | 3.052 | 3.164

τt,Ed = TEd/Wt (N/mm²) | 7.78 | 7.89 | 8.18

φmax, ULS (rad) | 0.00151 | 0.00153 | 0.00159


Table 17


Part | Grade and standard | fy (N/mm²) | fu (N/mm²)

SHS (t = 6.3 mm) | S460, BS EN 10219-1 | 460 (t ≤ 16) | 530: lower of the NH (540) and MH minima; the delivery condition is not stated

Plate (t = 40 mm) | S355, BS EN 10025-2 | 345 (16 < t ≤ 40) | 470

Bolts | M30 class 8.8 (d0 = 33 mm, As = 561 mm²) | – | fub = 800


Table 18


Item | Provided | Minimum | Maximum (steel not exposed to weather) | 

e1 | 60 mm | 1.2d0 = 39.6 mm | no upper limit applies (the 4t + 40 mm limit is only for exposed steel) | ✓

e2 | 40 mm | 1.2d0 = 39.6 mm | as above | ✓

p1 | 75 mm | 2.2d0 = 72.6 mm | min(14t; 200) = 200 mm | ✓

p2 | 80 mm | 2.4d0 = 79.2 mm | 200 mm | ✓


Table 19


Factor | Value | Reference

γM0 (yielding of member/plate) | 1.0 | UK NA to BS EN 1993-1-1

γM2 (net-section fracture of member/plate) | 1.1 | UK NA to BS EN 1993-1-1

γM2 (bolts, welds, plates in bearing) | 1.25 | UK NA to BS EN 1993-1-8

γM2 for the fu term of block tearing | 1.25 (conservative) | BS EN 1993-1-8 3.10.2


Table 20


Component | Resistance (kN) | Utilisation

SHS gross yielding | 1255 | 0.97

SHS wall shear at welds | 1840 | 0.66

Plate net section | 1446 | 0.84

Plate block tearing | 2739 | 0.45

Bolt group (6 × M30 8.8, threads in shear plane) | 1293 | 0.94

Fillet welds (4 × 275 mm, 8 mm) | 1439 | 0.85


Table 21


Axis | Lcr (mm) | λ̄ = Lcr/(iλ1) | Φ | χ | Nb,Rd = χNpl,Rd (kN)

y–y (in plane, A to C) | 3600 | 0.9048 | 0.9551 | 0.7930 | 2626

z–z (out of plane, restraints at A, B, C) | 1800 | 0.6772 | 0.7603 | 0.9042 | 2995