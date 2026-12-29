[p1] Eurocode design-check answers — Batch 5 (C075–C096)

[p2] Batch 5: common basis and summary

[p3] This batch contains the last ten verifications: C075, C076, C078, C085, C086, C088, C091, C094, C095 and C096. Each case follows the check sequence of its brief (Sections 2.1, 2.2, …). The design basis follows each brief’s reporting constraints.

[p4] Design bases used

[p5] ACC_24 cases (C075, C076, C078, C086): first-generation Eurocodes with the UK National Annexes.

[p6] BS EN 1993-1-3 + UK NA (cold-formed members). The UK NA adopts the recommended γM0 = γM1 = 1.0. It uses BS EN 1993-1-5 4.4 for plate effective widths and BS EN 1993-1-1 6.3 for member buckling.

[p7] BS EN 1993-1-1 + UK NA for the hot-rolled column C086. γM0 = γM1 = 1.0, and fy is taken from the product standard (NA.2.4).

[p8] Cold-formed sections are modelled on their midline with notional flat widths (BS EN 1993-1-3 5.1). The rounded-corner reduction δ of Eq. (5.1) is applied wherever 5.1(3) requires it.

[p9] Buckling curves for cold-formed members follow BS EN 1993-1-3 Table 6.3, 6.2.3(4) and 6.2.4(1).

[p10] C085 and C088: first-generation Eurocodes with the CEN recommended values (European design basis, as the briefs require).

[p11] EN 1993-1-1 and EN 1993-1-8.

[p12] γM0 = γM1 = 1.0 and γM2 = 1.25.

[p13] C091, C094, C095, C096: Design Manual for Structural Stainless Steel, Third Edition (Euro Inox/SCI, 2006; “DM3”).

[p14] DM3 implements EN 1993-1-4:2006. For plated elements it refers to EN 1993-1-5; for transverse forces in C096 it refers to prEN 1993-1-5:2004, as instructed. For joints it refers to EN 1993-1-8.

[p15] Each DM3 rule is cited by its DM3 section or table number together with the EN 1993-1-4/1-5/1-8 clause it reproduces.

[p16] γM0 = γM1 = 1.10 and γM2 = 1.25 (DM3 Table 2.1).

[p17] E = 200 000 N/mm² (DM3 3.2.4).

[p18] ε = [(235/fy)(E/210 000)]^0.5.

[p19] Conventions.

[p20] Units are kN, kNm, mm and N/mm².

[p21] Utilisation = design effect/design resistance. ✓ means the check is satisfied.

[p22] Every selection or interpretation that is not a supplied fact is stated where it is made.

[p24] Summary of results

[p25] Principal interpretations

[p26] C075. The wider flange (47 mm) is in compression. The rounded corners are allowed for by δ = 0.0194 because r/bp > 0.1 for the lips. χd is refined by the optional iteration of 5.5.3.2(10).

[p27] C076. The internal wall is taken to carry 6 m joists from both sides, simply supported on the wall, so NEd = 30.5 kN. With one side only, NEd = 18.7 kN (0.54). Joists continuous over the wall would raise NEd to 36.4 kN (1.05).

[p28] C078. Cmy = 0.9 (sway mode of the portal) is adopted. The simplified alternative Eq. (6.36) of BS EN 1993-1-3 gives 1.04; the member is verified by the BS EN 1993-1-1 6.3.3 route.

[p29] C088. Mcr is from an elastic flexural–torsional buckling analysis of the actual moment diagram with the load on the top flange: Mcr = 134 kNm. The analysis was validated against the C1/C2 closed-form cases.

[p30] C091. fy = 220 N/mm² (hot rolled strip) is adopted because the product form is not stated. With cold rolled strip, fy = 240 N/mm² and the utilisation is 0.73.

[p31] C094. The angle and gusset are taken as hot rolled plate (fy = 220, fu = 520 N/mm²). The row of the first bolt is not given, so both layouts are checked. Bearing (245 kN), bolt shear (251 kN) and angle block tearing (252 kN) are within 3 %.

[p32] C095. The flange contribution is evaluated with the largest panel moment (275 kNm), which is conservative. The bending–shear interaction is not formally required; its conservative value is 0.67.

[p33] C096. The stiff bearing length is the 12 mm plate thickness. With no stiffener under the load, the panel length is a = 2500 mm.

[p35] C075 — Effective section properties of a cold-formed lipped channel in major-axis bending (ACC_24)

[p36] Adopted route.

[p37] BS EN 1993-1-3:2006 + UK NA (recommended γM0 = 1.0), with plate effective widths from BS EN 1993-1-5:2006 4.4 (Tables 4.1 and 4.2).

[p38] The effective section is built in four steps:

[p39] effective widths of the compression flange and lip (5.5.2), assuming the stiffener gives full support;

[p40] distortional buckling of the edge stiffener, using the spring model of 5.5.3.1 and 5.5.3.2;

[p41] the optional iteration of 5.5.3.2(10), refining χd;

[p42] the web effective width, using a stress ratio from the effective compression flange and the gross web (EN 1993-1-5 4.4(3)).

[p43] The compression flange is the wider flange, b1 = 47 mm (the top flange in the figure). The section is idealised by its midline with sharp corners (notional flat widths bp, 5.1(1) and Figure 5.1).

[p44] 2.1 Geometrical proportions and applicability

[p45] Notional flat widths. The steel core lies symmetrically within the nominal thickness, so its midline is tnom/2 = 0.5 mm inside the outer faces:

[p46] hp = h − tnom = 150 − 1 = 149.0 mm;

[p47] bp1 = 47 − 1 = 46.0 mm;

[p48] bp2 = 41 − 1 = 40.0 mm;

[p49] cp = c − tnom/2 = 16 − 0.5 = 15.5 mm.

[p50] The proportions are within the scope of the design rules. The lips are 90° edge folds, within the required 45°–135°.

[p51] Rounded corners. r/bp > 0.10 for the lips, so the influence of the rounded corners may not be neglected for resistance (5.1(3)). The sharp-corner properties are therefore reduced using 5.1(4), Eq. (5.1). As permitted by 5.1(5), the same reduction is applied to the effective properties, because the notional widths are measured to the midline intersections:

[p53] 2.2 Gross cross-section properties

[p54] Midline elements (thickness t = 0.96 mm). z is measured downwards from the compression-flange midline.

[p57] The centroid lies slightly above mid-depth (zG < hp/2 = 74.5 mm) because the compression flange is wider. Iy,g,sh = 8.5534 × 10⁵ mm⁴ (web, flanges and lips about the axis at zG, including the own-axis terms).

[p58] With the corner reduction (Eq. 5.1a and 5.1b):

[p60] Gross elastic moduli (sharp corners): Wel,y,com = 11746 mm³ and Wel,y,ten = 11228 mm³.

[p61] 2.3 Compression flange and lip (edge stiffener)

[p62] Step 1 — initial effective widths under σcom,Ed = fyb/γM0 (stiffener assumed to give full restraint, 5.5.3.2(3)). ε = √(235/350) = 0.8194.

[p63] Flange (internal element, ψ = 1, kσ = 4; EN 1993-1-5 Table 4.1):

[p66] so beff = 35.13 mm and be1 = be2 = 17.57 mm.

[p67] Lip (outstand): bp,c/bp = 15.5/46 = 0.337 ≤ 0.35, so kσ = 0.5 (Eq. 5.13b). Then:

[p70] Step 2 — distortional buckling of the edge stiffener (5.5.3.2(5) to (8)).

[p71] Effective stiffener area: As = t(be2 + ceff) = 0.96 × (17.57 + 12.77) = 29.12 mm² (Eq. 5.14a).

[p72] Centroid of the stiffener: zs = 2.688 mm below the flange midline, and ys = 5.086 mm from the lip line.

[p73] Second moment of area about the stiffener’s own axis parallel to the flange: Is = 457.3 mm⁴.

[p74] Spring stiffness (Eq. 5.10b). The tension flange gives kf = 0, b1 = bp1 − ys = 40.91 mm and hw = hp = 149 mm:

[p76] Critical stress of the stiffener (Eq. 5.15):

[p78] Reduction factor: λ̄d = √(fyb/σcr,s) = 1.1393. This lies in 0.65 < λ̄d < 1.38, so χd = 1.47 − 0.723λ̄d = 0.6463 (Eq. 5.12b).

[p79] Step 3 — iteration (5.5.3.2(10), Eq. 5.16). Because χd < 1, ρ for the flange and lip is recalculated with σcom,Ed = χd fyb/γM0, i.e. λ̄p,red = λ̄p√χd, and Steps 1–2 are repeated. The iteration stops when χd,n ≈ χd,n−1:

[p80] Effective widths in each cycle:

[p81] Stiffener properties and distortional buckling in each cycle:

[p82] The iteration converges after 6 refinements, with χd = 0.6833. The final values are be1 = be2 = 20.04 mm, ceff = 14.68 mm and As = 33.33 mm².

[p83] Following Eq. (5.17) and 5.5.3.2(12), the stiffener is represented by a reduced thickness (the be2 + ceff part):

[p85] 2.4 Web effective properties

[p86] Neutral axis. It is found from:

[p87] the effective compression flange (be1 at t; be2 and ceff at tred);

[p88] the gross web;

[p89] the gross tension flange and lip.

[p90] This gives Aeff,1 = 238.33 mm² and zc = 77.83 mm below the compression-flange midline.

[p91] Stress ratio and plate buckling.

[p95] Effective zones. The compressed depth is bc = zc = 77.83 mm, so beff = ρbc = 50.05 mm. Following Table 4.1 (ψ < 0):

[p96] be1 = 0.4beff = 20.02 mm, next to the compression flange;

[p97] be2 = 0.6beff = 30.03 mm, next to the neutral axis.

[p98] The ineffective zone is 27.79 mm long, between z = 20.02 mm and z = 47.81 mm.

[p99] 2.5 Final effective cross-section

[p100] The effective section consists of:

[p101] the compression flange: be1 at t, plus be2 and ceff at tred;

[p102] the web: two effective zones at t, with the ineffective zone removed;

[p103] the tension flange and lip at full t.

[p104] Compared with the gross section, Iy,eff/Iy,g = 0.825 and Weff,y/Wel,y,com = 0.720 (sharp-corner values). The compression side governs.

[p105] For information, the corresponding bending resistance (BS EN 1993-1-3 6.1.4.1(1)):

[p107] Conclusions

[p108] The section satisfies the geometrical limits of BS EN 1993-1-3 Table 5.1 and 5.2(2). Because r/bp > 0.1 for the lips, the rounded corners are allowed for by δ = 0.0194 (Eq. 5.1).

[p109] Gross: Ag = 250.4 mm², zG = 72.82 mm and Iy,g = 8.2216 × 10⁵ mm⁴.

[p110] Compression flange and lip:

[p111] be1 = be2 = 20.04 mm and ceff = 14.68 mm;

[p112] distortional buckling gives χd = 0.683 (σcr,s = 296 N/mm² after iteration), so the stiffener is taken with tred = 0.656 mm.

[p113] Web: ψ = −0.914 and ρ = 0.643. The ineffective zone is 27.8 mm long, starting 20.0 mm below the compression flange.

[p114] Effective properties: Iy,eff = 6.7803 × 10⁵ mm⁴ and Weff,y = 8133 mm³ (compression side). These include the rounded-corner reduction; the sharp-corner values are 7.0539 × 10⁵ mm⁴ and 8461 mm³.

[p116] C076 — Internal wall stud in compression: two back-to-back lipped channels C150 × 40 × 15 × 1.2, S350GD+Z (ACC_24)

[p117] Adopted route.

[p118] BS EN 1993-1-3:2006 + UK NA, with BS EN 1993-1-5 effective widths and BS EN 1993-1-1 6.3.1 for member buckling (via BS EN 1993-1-3 6.2.2–6.2.3).

[p119] Partial factors are as given: γM0 = γM1 = 1.0, γG = 1.35, γQ = 1.5 (BS EN 1990 6.10, as instructed).

[p120] Built-up member: the channels are rigidly connected (as stated), so the pair acts as one doubly symmetric I-shaped section. No separate check of the individual channels between connectors (BS EN 1993-1-1 6.4) is needed.

[p121] Effective section: each channel’s flange/lip stiffeners by 5.5.3.2 (both flanges compressed, kf = 1), and each web treated separately as an internal element (conservative; the webs are not assumed to act as one 2t plate).

[p122] Rounded corners: the reduction δ of 5.1(4)–(5) applies (r/bp > 0.1 for the lips, as in 2.1).

[p123] Buckling curves, BS EN 1993-1-3 Table 6.3:

[p124] curve b about any axis for built-up (back-to-back) open sections, used with fyb. This is at least as conservative as the single-channel entry (y–y: a);

[p125] curve b for torsional buckling (the z–z curve, 6.2.3(4)).

[p126] 2.1 ULS compression load

[p127] Each stud lines up with a floor joist (S = 0.6 m). Design line load per joist (BS EN 1990 Eq. 6.10):

[p129] The reaction of one simply supported 6.00 m joist is R = qEd L/2 = 3.915 × 6.0/2 = 11.745 kN.

[p130] Interpretation. A load-bearing internal wall is taken to support joists spanning 6.0 m on both sides, each joist simply supported on the wall. The stud also carries the concentrated load from the upper level and roof:

[p132] This is the conservative reading of the brief. If the floor bore on one side only, NEd = 18.75 kN, which is also checked below. The self weight of the stud (≈ 0.18 kN at ULS) is negligible and is ignored.

[p133] 2.2 Gross cross-section properties (built-up section)

[p134] Geometry and applicability (BS EN 1993-1-3 5.1–5.2). The midline widths are:

[p135] hp = 150 − 1.2 = 148.8 mm;

[p136] bp = 40 − 1.2 = 38.8 mm;

[p137] cp = 15 − 0.6 = 14.4 mm.

[p138] The applicability checks:

[p139] b/t = 34.5 ≤ 60, c/t = 12.9 ≤ 50 and h/t = 129.3 ≤ 500 (Table 5.1);

[p140] c/b = 0.375, within 0.2–0.6 (5.2(2));

[p141] r/t = 2.59 ≤ 5.

[p142] r/bp = 0.077 for the flanges but 0.208 > 0.10 for the lips, so the corner reduction is applied:

[p144] Built-up section (two channels, webs back to back, web midlines 0.6 mm either side of the contact plane):

[p145] Radii of gyration: iy = 56.60 mm and iz = 18.12 mm. The section is doubly symmetric, so the shear centre coincides with the centroid and i0² = iy² + iz² = 3531 mm².

[p146] Iw is from the sectorial coordinates of the I-shaped midline with the pole at the centroid. At a flange tip ω = (hp/2)(bp + 0.6) = 2931 mm², rising to 3499 mm² at the lip end; the inward-turned lips increase Iw.

[p147] IT conservatively ignores composite action of the joined webs. With the webs acting as one 2t plate, IT = 731 mm⁴; this changes nothing below, because torsional buckling does not govern.

[p148] 2.3 Effective cross-section properties for compression

[p149] All values are for one channel, with σcom,Ed = fyb/γM0 = 350 N/mm² and ε = √(235/350) = 0.8194.

[p150] Flange + lip, Step 1 (assuming full support from the stiffener):

[p151] Flange (kσ = 4): λ̄p,b = (38.8/1.16)/(28.4 × 0.8194 × 2) = 0.7187, so ρ = 0.9655 and be2 = 18.73 mm.

[p152] Lip: bp,c/bp = 14.4/38.8 = 0.371 > 0.35, so by Eq. (5.13c):

[p154] This gives λ̄p,c = 0.7107 ≤ 0.748, so ρ = 1.0 and ceff = 14.4 mm (lip fully effective).

[p155] Step 2 — distortional buckling (5.5.3.2).

[p156] Stiffener: As = 38.43 mm² and Is = 780.6 mm⁴. b1 = 33.51 mm from the web–flange junction to the stiffener centroid.

[p157] Both flanges are in compression with equal stiffeners, so kf = As2/As1 = 1 and b2 = b1. With hw = hp = 148.8 mm, Eq. (5.10b) gives:

[p162] Step 3 — iteration (5.5.3.2(10)). With σcom = χd fyb, the flange becomes fully effective (λ̄p,red = 0.6293 ≤ 0.673, so be2 = bp/2 = 19.4 mm) and the lip remains fully effective. Repeating Step 2 gives:

[p163] As = 39.21 mm², Is = 788.2 mm⁴, b1 = 33.23 mm, K1 = 0.3180 N/mm²;

[p164] σcr,s = 370.1 N/mm², λ̄d = 0.9725 and χd = 0.7669 (converged after 2 refinements).

[p165] The stiffener thickness is reduced to tred = χd t = 0.8896 mm (Eq. 5.17, 5.5.3.2(12)).

[p166] Web (internal element, ψ = 1, kσ = 4):

[p170] Effective area.

[p173] The built-up effective section is doubly symmetric, so its centroid does not shift: eN = 0, and there is no additional moment (BS EN 1993-1-3 6.1.3(3)).

[p174] 2.4 Cross-section resistance (BS EN 1993-1-3 6.1.3)

[p175] Aeff < Ag, so:

[p177] 2.5 Member buckling resistance

[p178] The stud is pinned at both ends with no intermediate restraint: Lcr,y = Lcr,z = 3.0 m. For torsional buckling, the ends are prevented from twisting and free to warp, so lT = 3.0 m. Elastic critical forces use the gross properties (BS EN 1993-1-1 6.3.1.2; BS EN 1993-1-3 6.2.3(5)):

[p181] The section is doubly symmetric, so there is no flexural–torsional coupling. Reduction factors use λ̄ = √(Aeff fyb/Ncr) and curve b (α = 0.34):

[p182] Minor-axis flexural buckling governs:

[p184] Sensitivity to the floor arrangement.

[p185] Floor bearing on one side only: NEd = 18.75 kN, utilisation 0.54.

[p186] Joists continuous over the wall (two equal spans, central reaction 1.25 qEd L): NEd = 36.4 kN, utilisation 1.05. The stud would then be inadequate, so continuous joists over this wall are excluded by the adopted interpretation.

[p187] Conclusions

[p188] ULS axial force: NEd = 30.49 kN (joists from both sides plus Q = 7 kN).

[p189] Built-up section: Ag = 580.1 mm² and Aeff = 319.0 mm². Distortional buckling of the edge stiffeners gives χd = 0.767. The webs are slender (ρ = 0.334).

[p190] Cross-section: Nc,Rd = 111.6 kN (0.27).

[p191] Member: minor-axis flexural buckling governs with χz = 0.309 and Nb,Rd = 34.5 kN. The utilisation is 0.88, or 0.54 if the floor bears on one side only.

[p192] The back-to-back stud C150 × 40 × 15 × 1.2 in S350GD+Z is adequate, provided the floor joists are simply supported on the wall.

[p194] C078 — Portal-frame column in compression and bending: two back-to-back lipped channels C350 × 96 × 32 × 3, S350GD+Z (ACC_24)

[p195] Adopted route.

[p196] BS EN 1993-1-3:2006 + UK NA:

[p197] effective sections by 5.5.2 and 5.5.3.2;

[p198] cross-section under N + M by 6.1.9 (Eq. 6.25);

[p199] member stability by 6.2.2–6.2.5, using BS EN 1993-1-1 6.3.1, 6.3.2.2 and 6.3.3 with the Annex B (Method 2) interaction factors.

[p200] The alternative interaction of BS EN 1993-1-3 Eq. (6.36) is also evaluated.

[p201] Partial factors are as given: γM0 = γM1 = 1.0; γG = 1.35, γQ = 1.5.

[p202] The channels are rigidly connected, so the pair acts as one doubly symmetric I-shaped section.

[p203] Buckling curves (BS EN 1993-1-3 Table 6.3; 6.2.3(4); 6.2.4(1)): curve b for flexural buckling about any axis (built-up section), for torsional buckling, and for lateral–torsional buckling.

[p204] 2.1 ULS frame loading

[p205] Snow-leading combination of the stated load case (BS EN 1990 Eq. 6.10). The loads are those on the 4.0 m bay:

[p207] The self weight of the frame members is added by the analysis program, factored by γG. For this column it is 0.542 kN/m, or 0.731 kN/m at ULS.

[p208] The analysis gives the design actions at the governing column section (top of the column, at the eaves): NEd = 44.82 kN (compression) and My,Ed = 68.95 kNm. The column base is pinned, so the moment varies linearly from 0 at the base to 68.95 kNm at the eaves.

[p209] 2.2 Gross cross-section properties

[p210] Midline dimensions (per channel):

[p211] hp = 350 − 3 = 347.0 mm;

[p212] bp = 96 − 3 = 93.0 mm;

[p213] cp = 32 − 1.5 = 30.5 mm.

[p214] Applicability (BS EN 1993-1-3 5.1–5.2):

[p215] b/t = 32.4 ≤ 60, c/t = 10.8 ≤ 50 and h/t = 118.2 ≤ 500 (Table 5.1);

[p216] c/b = 0.333, within 0.2–0.6 (5.2(2));

[p217] r/t = 1.01 ≤ 5;

[p218] r/bp = 0.0086 (web), 0.0323 (flanges) and 0.0984 (lips), all ≤ 0.10.

[p219] So the rounded corners may be neglected for resistance (5.1(3)). For stiffness they must be included (5.1(4)), so Ncr and Mcr use the gross properties reduced by:

[p221] iy = 133.1 mm, iz = 43.0 mm and i0² = iy² + iz² = 19561 mm² (shear centre = centroid).

[p222] 2.3 Effective cross-section properties

[p223] All values are for one channel; the built-up values are twice these. ε = 0.8194.

[p224] (a) Axial compression (both flanges compressed).

[p225] Flange: λ̄p = (93/2.96)/(28.4 × 0.8194 × 2) = 0.6751, so ρ = 0.9986 (practically fully effective).

[p226] Lip: bp,c/bp = 0.328 ≤ 0.35, so kσ = 0.5, λ̄p = 0.6262 and ρ = 1.

[p227] Edge stiffener: As = 227.7 mm², Is = 19771 mm⁴ and b1 = 78.99 mm. Spring stiffness by Eq. (5.10b) with kf = 1: K1 = 0.4000 N/mm².

[p229] The iteration (5.5.3.2(10)) makes the flange fully effective and converges to χd = 0.7549, so tred = 2.2346 mm.

[p230] Web (ψ = 1, kσ = 4): λ̄p = (347/2.96)/(28.4 × 0.8194 × 2) = 2.5188 and ρ = (λ̄p − 0.22)/λ̄p² = 0.3623, so beff = 125.7 mm (2 × 62.9 mm).

[p232] Aeff/Ag = 0.564. The section is doubly symmetric, so eN,y = eN,z = 0 and ΔMEd = 0 (6.1.3(3), 6.1.9(2)).

[p233] (b) Major-axis bending (one flange in compression).

[p234] Edge stiffener of the compression flange: kf = 0 (the other flange is in tension), so K1 = 0.5630 N/mm², σcr,s = 424.6 N/mm² and λ̄d = 0.9079. The first estimate is χd = 0.8136; the iteration converges to χd = 0.8135, so tred = 2.4079 mm.

[p235] Neutral axis with the effective compression flange and gross web: zc = 177.65 mm from the compression-flange midline.

[p240] Effective web zones: beff = ρzc = 150.1 mm, with be1 = 0.4beff = 60.0 mm (next to the flange) and be2 = 0.6beff = 90.1 mm (next to the neutral axis). The ineffective zone, between z = 60.0 and 87.6 mm, is 27.5 mm long.

[p241] Final effective section (one channel): neutral axis at zc = 182.83 mm, Iy,eff = 2.9262 × 10⁷ mm⁴.

[p243] 2.4 Cross-section resistance (BS EN 1993-1-3 6.1.9, Eq. 6.25)

[p244] Nc,Rd = Aeff fyb/γM0 = 1983 × 350 × 10⁻³ = 694.1 kN (6.1.3).

[p245] Mcy,Rd,com = Weff,y fyb/γM0 = 320108 × 350 × 10⁻⁶ = 112.04 kNm (6.1.4.1).

[p247] 2.5 Member buckling resistance

[p248] Flexural and torsional buckling. Lcr,y = Lcr,z = lT = 4.00 m, as prescribed. NRk = Aeff fyb = 694.1 kN.

[p252] Lateral–torsional buckling (6.2.4; BS EN 1993-1-1 6.3.2.2, curve b, αLT = 0.34). As prescribed, the 4.0 m member is idealised as simply supported (k = kw = 1) under a uniformly distributed load applied at the shear centre (zg = 0), so C1 = 1.127 (NCCI SN003):

[p258] Interaction (BS EN 1993-1-1 Eq. 6.61 and 6.62; Annex B, Table B.2: member susceptible to torsional deformation; Class 4, so the Class 3 expressions are used with effective properties).

[p259] ΔMy,Ed = 0.

[p260] ny = NEd/(χy NRk/γM1) = 0.0668; nz = NEd/(χmin NRk/γM1) = 0.0988, where χmin = min(χz, χT).

[p261] Equivalent uniform moment factors (Table B.3):

[p262] Between the pinned base and the laterally restrained eaves, the moment diagram is linear with ψ = 0, so CmLT = 0.6 + 0.4ψ = 0.6.

[p263] For in-plane buckling, the unbraced portal frame has a sway mode, for which the Table B.3 note requires Cmy = 0.9. This value is adopted; Cmy = 0.6 (non-sway) is given for comparison.

[p264] The factors are kyy = Cmy(1 + 0.6λ̄y ny) ≤ Cmy(1 + 0.6ny) and kzy = 1 − 0.05λ̄z nz/(CmLT − 0.25) ≥ 1 − 0.05nz/(CmLT − 0.25). For Cmy = 0.9:

[p267] Alternative simplified check (BS EN 1993-1-3 6.2.5(2), Eq. 6.36), with Nb,Rd = min(χ)NRk/γM1 = 453.8 kN:

[p269] Eq. (6.36) is permitted as an alternative to the 6.2.5(1) route, not as an additional requirement. Its fixed exponents ignore the favourable moment gradient and the low axial ratio, so here it is more conservative than the Method 2 interaction, and it is not satisfied. The verification therefore rests on the BS EN 1993-1-1 6.3.3 route above, which is satisfied with a margin of about 6 %.

[p270] Conclusions

[p271] ULS frame load: qEd = 7.08 kN/m, plus the factored self weight. At the governing section NEd = 44.82 kN and My,Ed = 68.95 kNm.

[p272] Effective properties of the built-up section: Aeff = 1983 mm² (χd = 0.755; web ρ = 0.362) and Weff,y = 320108 mm³ (χd = 0.813).

[p273] Cross-section (Eq. 6.25): 0.68.

[p274] Member:

[p275] lateral–torsional buckling governs the bending term (Mcr = 171.6 kNm, χLT = 0.720, Mb,Rd = 80.61 kNm);

[p276] the interaction gives 0.85 (Eq. 6.61, sway Cmy = 0.9) and 0.94 (Eq. 6.62, governing).

[p277] The built-up column 2 × C350 × 96 × 32 × 3 in S350GD+Z is adequate, verified by the BS EN 1993-1-1 6.3.3 interaction.

[p278] The margin is small (out-of-plane interaction 0.94). The simplified alternative Eq. (6.36) of BS EN 1993-1-3 would not verify the member (1.04). Any increase in the eaves moment, or a less favourable Mcr than the prescribed UDL idealisation, should be reviewed.

[p280] C085 — Truss diagonal AB in tension: pair of equal-leg angles in S235, welded or bolted end joints (ACC_26)

[p281] Adopted route.

[p282] First-generation Eurocodes with the CEN recommended values (European design basis, as instructed): EN 1993-1-1 6.2.3 (tension) and EN 1993-1-8 (joints).

[p283] EN 1993-1-8 4.13: angles welded through one leg.

[p284] EN 1993-1-8 3.10.3: angles bolted through one leg, reduction factors β (Table 3.8).

[p285] Partial factors (EN 1993-1-1 6.1 and EN 1993-1-8 Table 2.1, recommended): γM0 = 1.00 and γM2 = 1.25.

[p286] S235 (EN 1993-1-1 Table 3.1, t ≤ 40 mm): fy = 235 N/mm² and fu = 360 N/mm².

[p287] Each angle is connected through one leg, and the pair shares the axial force equally (NEd/2 = 110 kN per angle).

[p288] Section areas from EN 10056-1: L50 × 50 × 5, A = 4.80 cm²; L60 × 60 × 6, A = 6.91 cm².

[p289] 2.1 Welded alternative — 2 L50 × 50 × 5

[p290] The connected leg is welded along both longitudinal edges and across the end. For an equal-leg angle welded through one leg, the effective area for the eccentric connection may be taken as the gross area (EN 1993-1-8 4.13(2)). There are no holes, so Nt,Rd = Npl,Rd (EN 1993-1-1 6.2.3(2)(a)):

[p292] The welded alternative with 2 L50 × 50 × 5 is adequate. The weld group itself is outside the stated scope.

[p293] 2.2 Initial bolted alternative — 2 L50 × 50 × 5

[p294] Two bolts in one line on the connected leg: d0 = 18 mm, p1 = 100 mm and e1 = 50 mm. Spacing is within EN 1993-1-8 Table 3.3: e1 = 50 ≥ 1.2d0 = 21.6 mm and p1 = 100 ≥ 2.2d0 = 39.6 mm.

[p295] Gross section (EN 1993-1-1 Eq. 6.6): Npl,Rd = 225.6 kN, as in 2.1.

[p296] Effective net section (EN 1993-1-8 3.10.3(2), Eq. 3.12, two bolts).

[p297] Pitch limits: 2.5d0 = 45 mm and 5.0d0 = 90 mm. p1 = 100 mm ≥ 5.0d0, so β2 = 0.7 (Table 3.8).

[p298] Anet = A − d0t = 480 − 18 × 5 = 390 mm² per angle.

[p300] Nt,Rd = min(Npl,Rd; Nu,Rd) = 157.2 kN < 220 kN, so the initial bolted alternative is not adequate. The eccentric one-leg bolted connection, through β2, controls.

[p301] 2.3 Revised bolted alternative — 2 L60 × 60 × 6

[p302] The bolt arrangement is unchanged, so β2 = 0.7 still applies (p1 ≥ 5d0).

[p303] Gross section:

[p305] Effective net section, with Anet = 691 − 18 × 6 = 583 mm² per angle:

[p308] Governing resistance and ductility.

[p309] Net-section fracture governs: Nu,Rd/Npl,Rd = 0.724 < 1.0.

[p310] So under increasing load the member would fracture at the bolt holes before the gross section yields along the member length. The member resistance is therefore not ductile.

[p311] This is acceptable for the static design of this truss. It would not satisfy EN 1993-1-1 6.2.3(3), which requires Nu,Rd ≥ Npl,Rd where ductile behaviour is required (for example a dissipative member in capacity design). Meeting that requirement would need a larger net area or a lower β penalty (more bolts or a different connection), or the welded detail, which has no holes.

[p312] Conclusions

[p314] C086 — Inner column E-3 at base level: HEB 340 in S355 under axial compression (ACC_24)

[p315] Adopted route.

[p316] BS EN 1993-1-1:2005 with the UK National Annex:

[p317] classification, Table 5.2;

[p318] cross-section compression, 6.2.4;

[p319] flexural buckling, 6.3.1.1–6.3.1.3, with the buckling curves of Table 6.2.

[p320] γM0 = γM1 = 1.0 (UK NA).

[p321] The UK NA (NA.2.4) requires fy and fu from the product standard: BS EN 10025-2 for S355.

[p322] As stated in the brief, bending moments and the associated shear are neglected (braced building, inner column). Torsional and flexural–torsional buckling are not relevant for a doubly symmetric H-section.

[p323] 2.1 Section properties and classification

[p324] Section HEB 340 (Euronorm 53 dimensions):

[p325] h = 340 mm, b = 300 mm, tw = 12 mm, tf = 21.5 mm, r = 27 mm;

[p326] A = 2btf + (h − 2tf)tw + (4 − π)r² = 17090 mm² (170.9 cm²);

[p327] iy = 14.65 cm and iz = 7.53 cm (section tables).

[p328] Material. The thickest element is tf = 21.5 mm, which lies in 16 < t ≤ 40 mm. So fy = 345 N/mm² and fu = 470 N/mm² (BS EN 10025-2, via UK NA NA.2.4).

[p330] Classification (Table 5.2, compression):

[p331] Flange outstand: c = (b − tw − 2r)/2 = 117.0 mm, so c/tf = 5.44 ≤ 9ε = 7.43. Class 1.

[p332] Web (internal part in compression): c = h − 2tf − 2r = 243 mm, so c/tw = 20.25 ≤ 33ε = 27.24. Class 1.

[p333] The section is Class 1 in compression and fully effective.

[p334] 2.2 Cross-section compression resistance (6.2.4, Eq. 6.10)

[p336] 2.3 Member buckling resistance

[p337] Buckling lengths. As prescribed, LE,y = LE,z = 4.335 m.

[p338] Buckling curves (Table 6.2): rolled I/H-section with h/b = 1.133 ≤ 1.2 and tf = 21.5 mm ≤ 100 mm, in S355:

[p339] y–y: curve b (α = 0.34);

[p340] z–z: curve c (α = 0.49).

[p342] Both slendernesses exceed 0.2, so buckling must be checked (6.3.1.2(4)). Φ = 0.5[1 + α(λ̄ − 0.2) + λ̄²] and χ = 1/[Φ + √(Φ² − λ̄²)] (Eq. 6.49):

[p343] Minor-axis buckling governs:

[p345] 2.4 Overall safety verification

[p346] The HEB 340 in S355 is adequate for NEd = 3326 kN. Minor-axis flexural buckling governs, with a utilisation of 0.81.

[p347] For comparison, using fy = 355 N/mm² from BS EN 1993-1-1 Table 3.1 instead of the product-standard value required by the UK NA gives Nb,z,Rd = 4195 kN (0.793).

[p349] C088 — Beam A–B of a beam–column frame: IPE 450 in S275, bending, shear and lateral–torsional buckling (ACC_26)

[p350] Adopted route.

[p351] First-generation Eurocodes with the CEN recommended values (European design basis, as instructed): EN 1993-1-1:2005.

[p352] γM0 = γM1 = 1.00. S275 (Table 3.1, t ≤ 40 mm): fy = 275 N/mm².

[p353] Elastic frame analysis. The cross-section is verified by 6.2.5, 6.2.6 and 6.2.8, with shear buckling applicability by EN 1993-1-5 5.1 (η = 1.2).

[p354] Lateral–torsional buckling by 6.3.2.3 (rolled sections, λ̄LT,0 = 0.4, β = 0.75, curve per Table 6.5). The general case 6.3.2.2 is given for comparison.

[p355] Mcr is from an elastic critical moment analysis of the beam:

[p356] fork supports at A and B (lateral bracing by the secondary beams; no lateral-bending or warping restraint, so kz = kw = 1.0, as instructed);

[p357] the actual moment diagram;

[p358] the distributed load applied at the top flange.

[p359] 2.1 Frame analysis

[p360] Statics.

[p361] Supports: A is a vertical restraint only (free to slide horizontally), and C is a pin. That gives three reaction components, so the frame is statically determinate. Its elastic internal forces follow from equilibrium alone and do not depend on member stiffness.

[p362] Horizontal equilibrium: HC = 20 kN, acting to the left.

[p363] Moments about C (the distributed load resultant is 120 kN at 5 m from A; the 20 kN load at B is 5 m above C):

[p365] Beam A–B (x from A). The beam has no axial force, because A cannot take a horizontal reaction and the 20 kN load goes into the column.

[p367] Maximum sagging moment where V = 0, at x = 50/12 = 4.167 m: My,Ed = 104.17 kNm (top flange in compression).

[p368] Hogging moment at B: MB = 50 × 10 − 6 × 10² = −100.0 kNm. This equals HC × 5 m, which the rigid joint transfers to the column.

[p369] Shear: VA = 50 kN and VEd,B = −70.0 kN (maximum).

[p370] 2.2 Section resistance

[p371] Preliminary bending requirement. For the cross-section alone:

[p373] The prescribed IPE 450 has Wpl,y = 1702 × 10³ mm³, about 4.5 times this. The extra size is needed for lateral–torsional buckling, because the beam is unrestrained over 10 m and loaded on its top flange (see 2.3).

[p374] IPE 450 properties: h = 450, b = 190, tw = 9.4, tf = 14.6, r = 21 mm; A = 98.82 cm²; Wpl,y = 1702 cm³; Iz = 1676 cm⁴; IT = 66.87 cm⁴; Iw = 791.0 × 10³ cm⁶. ε = √(235/275) = 0.9244.

[p375] Classification (Table 5.2):

[p376] Flange: c = (190 − 9.4 − 2 × 21)/2 = 69.3 mm, so c/tf = 4.75 ≤ 9ε = 8.32. Class 1.

[p377] Web in bending: c = 450 − 2 × 14.6 − 2 × 21 = 378.8 mm, so c/tw = 40.30 ≤ 72ε = 66.56. Class 1.

[p378] The section is Class 1, so plastic resistance applies:

[p380] Shear resistance (6.2.6):

[p382] This is not less than ηhwtw = 1.2 × 420.8 × 9.4 = 4747 mm².

[p384] Shear buckling applicability (6.2.6(6), EN 1993-1-5 5.1(2)): hw/tw = 420.8/9.4 = 44.77 ≤ 72ε/η = 55.46. No shear buckling check is required.

[p385] Effect of shear on bending (6.2.8(2)):

[p386] The largest shear (70 kN at B) is 0.087 Vpl,Rd < 0.5Vpl,Rd, so there is no reduction of the moment resistance, at B or anywhere else.

[p387] At the maximum-moment section, V = 0.

[p388] 2.3 Lateral–torsional buckling

[p389] Elastic critical moment. Segment A–B, L = 10 m, fork supports at A and B (kz = kw = 1.0).

[p390] Moment diagram: 0 at A, +104.17 kNm at x = 4.17 m, and −100.0 kNm at B.

[p391] Loading: pEd = 12 kN/m acting at the top flange, zg = +h/2 = 225 mm above the shear centre (destabilising).

[p392] The critical load factor αcr of the whole load system was found by an elastic flexural–torsional buckling analysis: a Vlasov beam finite-element model with 100 elements, the energy terms EIz u″², GIT φ′², EIw φ″², the M u″φ coupling and the load-height term. The model was checked against closed-form results: it reproduces the uniform-moment solution exactly, and C1 = 1.13 / C2 = 0.45 for a uniformly distributed load. The results are:

[p393] αcr = 1.2882, so Mcr = αcr My,Ed = 134.2 kNm at the maximum-moment section (the critical hogging moment at B is 128.8 kNm).

[p394] For traceability with the 3-factor formula: the same analysis with the load at the shear centre gives Mcr = 188.9 kNm. This corresponds to an equivalent C1 = 188.9/156.6 = 1.207, where π²EIz/L²·√(Iw/Iz + L²GIT/(π²EIz)) = 156.6 kNm. The top-flange result then corresponds to C2 = 0.699 with zg = 225 mm.

[p395] Reduction factor (6.3.2.3, rolled I-section, h/b = 2.37 > 2, so curve c, αLT = 0.49; λ̄LT,0 = 0.4, β = 0.75; f = 1.0 conservatively, since Table 6.6 has no kc for this moment diagram):

[p400] For comparison, the general case (6.3.2.2, curve b, α = 0.34) gives χLT = 0.2364, Mb,Rd = 110.6 kNm and a utilisation of 0.942. It is also satisfied.

[p401] Governing mechanism. Lateral–torsional buckling governs the design of beam A–B:

[p402] LTB: utilisation 0.80 (with 6.3.2.3);

[p403] cross-section bending: 0.22;

[p404] shear: 0.09.

[p405] The slenderness is high (λ̄LT = 1.87) because the beam is unrestrained over 10 m and loaded on its compression (top) flange. Applying the load at the shear centre would raise Mcr by 189/134 − 1 ≈ 41 %.

[p406] Conclusions

[p407] Frame (statically determinate): VA = 50 kN, VC = 70 kN, HC = 20 kN. Beam: My,Ed = 104.17 kNm (sagging, at x = 4.17 m), MB = −100 kNm and VEd = 70 kN at B.

[p408] IPE 450 S275 is Class 1. Mc,Rd = 468.1 kNm and Vpl,Rd = 807.3 kN. Shear buckling and shear–bending interaction are not relevant.

[p409] LTB: Mcr = 134.2 kNm (top-flange load, forks at A and B), λ̄LT = 1.868, χLT = 0.277 and Mb,Rd = 129.6 kNm (utilisation 0.80). LTB is the governing mechanism.

[p410] The IPE 450 in S275 is adequate for beam A–B.

[p412] C091 — Interior stainless steel CHS column 159 × 4, grade 1.4401, pinned ends (ACC_26)

[p413] Adopted route.

[p414] Design Manual for Structural Stainless Steel, Third Edition (Euro Inox/SCI, 2006; “DM3”), which implements EN 1993-1-4:2006:

[p415] partial factors, DM3 Table 2.1;

[p416] material, DM3 Table 3.1 and Section 3.2.4;

[p417] classification, DM3 Section 4.3, Table 4.2;

[p418] cross-section compression, DM3 Section 4.7;

[p419] flexural buckling, DM3 Section 5.3, with α and λ̄0 from the member-buckling table (EN 1993-1-4 Table 5.3).

[p420] γM0 = γM1 = 1.10 (DM3 Table 2.1).

[p421] The column is simply supported (pinned at the base, laterally restrained but free to move vertically at the top), so the buckling length is Lcr = l = 3.50 m about every axis.

[p422] A CHS cannot buckle torsionally or by local–overall interaction at this d/t; the brief states the action is pure axial compression.

[p423] 2.1 Properties and classification

[p424] Material (DM3 Table 3.1, grade 1.4401). The welded tube is formed from strip of t = 4 mm. The product form (cold or hot rolled strip) is not stated, so the lower minimum proof strength is adopted: fy = 220 N/mm², the value for hot rolled strip (H) and plate (P); fu = 530 N/mm². The cold rolled strip value (fy = 240 N/mm²) is shown as a sensitivity in 2.3. E = 200 000 N/mm² (DM3 Section 3.2.4).

[p427] Geometry (d = 159 mm, t = 4 mm):

[p430] So i = √(I/A) = 54.82 mm.

[p431] Classification (DM3 Table 4.2, tubular sections in compression):

[p433] For reference, the Class 2 limit is 70ε² = 71.2 and the Class 3 limit 90ε² = 91.6. The gross area is fully effective.

[p434] 2.2 Cross-section compression resistance (DM3 Section 4.7, Class 1–3)

[p436] 2.3 Flexural buckling (DM3 Section 5.3)

[p437] Elastic critical load (pinned–pinned, Lcr = 3500 mm):

[p439] Non-dimensional slenderness (Class 1–3):

[p441] Buckling curve. For hollow sections (welded and seamless), α = 0.49 and λ̄0 = 0.40 (DM3 member-buckling table; EN 1993-1-4 Table 5.3). λ̄ > λ̄0, so buckling must be considered.

[p445] Sensitivity. With the cold rolled strip strength fy = 240 N/mm², Nb,Rd = 340.7 kN (0.734).

[p446] Conclusions

[p447] Grade 1.4401: fy = 220 N/mm², E = 200 000 N/mm², ε = 1.009. The 159 × 4 CHS (d/t = 39.75) is Class 1 in compression.

[p448] Nc,Rd = 389.6 kN (0.64). Ncr = 943 kN and λ̄ = 0.674; with α = 0.49 and λ̄0 = 0.40, χ = 0.823 and Nb,Rd = 320.7 kN (0.78). Flexural buckling governs.

[p449] The 159 × 4 CHS in 1.4401 is adequate for NEd = 250 kN.

[p451] C094 — Stainless steel angle bolted to a gusset: 100 × 100 × 10 angle, 8 M16 class 50 bolts, grade 1.4401 (ACC_26)

[p452] Adopted route.

[p453] Design Manual for Structural Stainless Steel, Third Edition (DM3, 2006), which implements EN 1993-1-4:2006. DM3 refers to EN 1993-1-8 for joint rules not modified for stainless steel. The sources are:

[p454] partial factors, DM3 Table 2.1;

[p455] material, DM3 Table 3.1;

[p456] bolted connections, DM3 Section 6.2 (EN 1993-1-4 6.2, with EN 1993-1-8 3.4.1, 3.5, 3.6.1, 3.7, 3.10.2, 3.10.3).

[p457] Stainless-specific rules:

[p458] net-section factor kr in place of 0.9;

[p459] reduced ultimate strength fu,red for bearing;

[p460] α = 0.5 for bolt shear through the threads;

[p461] austenitic bolts of property class 50 treated like grade 4.6 bolts.

[p462] Category A bearing-type joint (EN 1993-1-8 3.4.1): FEd ≤ Fv,Rd and FEd ≤ Fb,Rd per bolt.

[p463] The eight bolts share the load equally.

[p464] Geometry adopted (x measured from the near edge of the gusset, in the direction away from the angle’s free length):

[p465] Bolts at x = 30, 60, …, 240 mm, alternating between the two rows. The rows are 35 mm apart: the toe-side row is 25 mm from the free edge (toe) of the connected leg, and the heel-side row is 40 mm from the heel. This puts the bolt nearest the outstanding leg at a clearance suitable for the bolt head.

[p466] The angle ends 30 mm beyond the last bolt.

[p467] The gusset widens linearly from 100 mm at x = 0 to 240 mm at x = 240 mm.

[p468] The brief does not state which row holds the first bolt, so both possibilities are checked wherever it matters.

[p469] 2.1 Materials and detailing

[p470] Strengths (DM3 Table 3.1; angle and gusset are t = 10 mm, taken as hot rolled plate P, the lowest fu of the 1.4401 product forms):

[p471] fy = 220 N/mm² and fu = 520 N/mm².

[p472] Bolts, EN ISO 3506-1, property class 50: fub = 500 N/mm² and fyb = 210 N/mm²; M16 with As = 157 mm² and d0 = 18 mm.

[p473] Reduced ultimate strength for bearing (EN 1993-1-4 6.2, Eq. 6.1):

[p475] Resistance factors (DM3 Table 2.1): γM0 = 1.10 (yielding) and γM2 = 1.25 (net-section fracture, bolts, bearing).

[p476] Spacing and edge distances (EN 1993-1-8 Table 3.3, as adopted by DM3 Section 6.2):

[p477] 2.2 Angle resistance

[p478] Gross yielding. A = 19.2 cm² (100 × 100 × 10 angle):

[p480] Net-section fracture. This is checked at the first bolts, where the angle carries the full load.

[p481] Straight section through one hole: Anet = 1920 − 18 × 10 = 1740 mm².

[p482] Staggered section through two holes (s = 30 mm, p = 35 mm; EN 1993-1-1 6.2.2.2(4)):

[p484] Stainless net-section factor (EN 1993-1-4 / DM3 6.2), with r = 2/8 bolts in the section and u = min(2e2; p2) = 35 mm:

[p486] The angle is connected through one leg by three or more bolts, so EN 1993-1-8 3.10.3(2) Eq. (3.13) applies. With the stagger, consecutive bolts are 30 mm apart along the member, which is ≤ 2.5d0 = 45 mm, so β3 = 0.5 (Table 3.8). This is conservative compared with using the 60 mm row pitch.

[p488] Block tearing (EN 1993-1-8 3.10.2(3)). The leg is connected eccentrically, so:

[p490] The block lies between the heel-side row (shear plane, to the end of the angle) and the toe (tension plane).

[p491] First bolt in the heel-side row:

[p492] Ant = 10(60 − 9) = 510 mm²;

[p493] Anv = 10(240 − 3.5 × 18) = 1770 mm²;

[p494] so Veff,2,Rd = 310.5 kN.

[p495] First bolt in the toe-side row:

[p496] straight tension plane through the first hole: Ant = 10(60 − 18) = 420 mm² and Anv = 10(240 − 4 × 18) = 1680 mm², giving 281.3 kN;

[p497] stepped plane toe → hole 1 → hole 2, including the stagger term s²/4p: Ant = 10(16 + 17 + 6.43) = 394 mm² and Anv = 10(210 − 3.5 × 18) = 1470 mm², giving 251.8 kN.

[p498] The least angle block-tearing resistance is 251.8 kN.

[p499] 2.3 Gusset resistance

[p500] Gross yielding. The full load is carried beyond the last bolt, where w = 240 mm:

[p502] Net-section fracture. At a section through bolt k (x = 30k), the gusset carries the share k/8 of the load, conservatively including bolt k. The width is w(x) = 100 + 140x/240. kr = 1.0, as for the angle (u = p2 = 35 mm).

[p503] Two sections are checked at each bolt:

[p504] straight: Anet = t(w − d0);

[p505] staggered, with bolt k − 1: Anet = t(w̄ − 2d0 + s²/4p).

[p506] The joint load at which each section fractures is Nj = (kr Anet fu/γM2) × 8/k. In the table, subscript s denotes the straight section and z the staggered one; areas are in mm², forces in kN and x, w in mm.

[p507] Critical section (k = 8, full load, widest part): Anet = 2017 mm² on the staggered path, so Nu,Rd = 839.0 kN. The straight path gives 923.5 kN.

[p508] The intermediate sections are narrower but carry less load. None is more critical, so the least joint load for gusset net fracture is 839.0 kN.

[p509] Block tearing (concentric, Veff,1,Rd). The bolt group tears out towards the near edge:

[p510] shear along both rows: Anv = 10[(240 − 3.5 × 18) + (210 − 3.5 × 18)] = 3240 mm²;

[p511] tension between the rows at the far end, staggered: Ant = 10(35 − 18 + 6.43) = 234 mm².

[p513] 2.4 Bolts and bearing

[p514] Bolt shear (single shear, shear plane through the threads; EN 1993-1-4 6.2, α = 0.5):

[p516] Bearing (EN 1993-1-8 Table 3.4 with fu,red; the angle and gusset are both 10 mm, so the two plies differ only in end distances).

[p517] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.189; 1.022; 2.5) = 1.022. The 35 mm spacing between the staggered rows governs.

[p518] αb = min(αd; fub/fu = 0.962; 1.0), with αd as follows:

[p519] end bolt (last bolt in the angle, towards its end; first bolt in the gusset, towards its edge), e1 = 30 mm: αd = 30/54 = 0.556;

[p520] the other bolt next to an end, whose nearest hole in its own row is on the other side, so e1 = 60 mm: αd = 60/54 = 1.111, and αb = 0.962;

[p521] inner bolts, p1 = 60 mm: αd = 60/54 − 0.25 = 0.861.

[p523] This gives 30.68 kN (end bolts, e1 = 30 mm), 47.55 kN (inner bolts) and 53.09 kN (the bolt next to an end with e1 = 60 mm).

[p524] Group (EN 1993-1-8 3.7(1)). Fv,Rd = 31.40 kN is less than Fb,Rd for most bolts, so the group resistance is n × the smallest individual resistance:

[p526] This governs both plies, since the end bolts of the angle and of the gusset are identical.

[p527] 2.5 Joint resistance

[p528] The design resistance of the joint is the least component resistance:

[p530] It is governed by bearing at the end bolts (e1 = 30 mm, k1 limited by the 35 mm row spacing). Next come bolt shear (251.2 kN) and, if the first bolt is in the toe-side row, block tearing of the angle (251.8 kN). The three modes are within 3 % of each other.

[p531] Conclusions

[p532] Materials: 1.4401 with fy = 220 and fu = 520 N/mm² (fu,red = 422 N/mm²); class 50 bolts with fub = 500 N/mm²; γM0 = 1.10 and γM2 = 1.25. All spacings comply with EN 1993-1-8 Table 3.3, including the staggered-row rule.

[p533] Angle: Npl,Rd = 384 kN, Nu,Rd = 338 kN (β3 = 0.5, kr = 1.0), block tearing ≥ 252 kN.

[p534] Gusset: Npl,Rd = 480 kN, critical net section 839 kN (intermediate sections not critical), block tearing 472 kN.

[p535] Bolts: shear 8 × 31.4 = 251 kN; bearing group 245 kN.

[p536] Design resistance of the joint ≈ 245 kN, governed by bolt bearing.

[p538] C095 — Stainless steel plate girder in shear, grade 1.4462: web 500 × 4, flanges 200 × 12, stiffeners at 1250 mm (ACC_26)

[p539] Adopted route.

[p540] Design Manual for Structural Stainless Steel, Third Edition (DM3, 2006), which implements EN 1993-1-4:2006 and refers to EN 1993-1-5 for plated elements:

[p541] partial factors, DM3 Table 2.1: γM0 = γM1 = 1.10;

[p542] material, DM3 Table 3.1 and Section 3.2.4;

[p543] classification and effective widths, DM3 Sections 4.3–4.4 (Table 4.2, Eq. 4.1a, 4.1c, 4.2);

[p544] shear and stiffeners, DM3 Section 5.4: shear buckling per EN 1993-1-4 5.6 with χw, η = 1.20 and the stainless flange-contribution length c; transverse stiffeners per EN 1993-1-4 5.7 / EN 1993-1-5 9;

[p545] shear–bending interaction, EN 1993-1-5 7.1.

[p546] The girder is simply supported, spans 2.5 m and carries 440 kN at mid-span on the top flange. The top flange is laterally restrained, so lateral–torsional buckling is excluded.

[p547] Double-sided 12 × 98 stiffeners are fitted at both supports and under the load. Each web panel is therefore a = 1250 mm long and hw = 500 mm deep.

[p548] 2.1 Actions and classification

[p549] Design effects. RA = RB = VEd = 440/2 = 220 kN throughout each panel, and MEd = 440 × 2.5/4 = 275 kNm at mid-span. Self weight (≈ 0.53 kN/m) is not part of the stated loading and is negligible.

[p550] Material (DM3 Table 3.1, 1.4462, hot rolled plate P, t ≤ 75 mm): fy = 460 N/mm², fu = 640 N/mm²; E = 200 000 N/mm².

[p552] Classification (DM3 Table 4.2, welded section). Outstand widths are measured from the weld toe; the weld leg is √2 × 4 = 5.66 mm.

[p553] Flange outstand:

[p554] c = (200 − 4)/2 − 5.66 = 92.34 mm, so c/t = 7.695;

[p555] the limits are 9.0ε = 6.28, 9.4ε = 6.56 and 11.0ε = 7.673;

[p556] c/t exceeds the Class 3 limit by only 0.3 %, so the flange is Class 4. Its effective width (kσ = 0.43, Eq. 4.1c): λ̄p = 0.5924, ρ = 0.9985. The reduction is negligible: 3.4 mm² is lost from the compression flange.

[p557] Web in bending: c = 500 − 2 × 5.66 = 488.7 mm, so c/t = 122.2 > 74.8ε = 52.2. The web is Class 4.

[p558] The cross-section is therefore Class 4.

[p559] 2.2 Shear buckling resistance (DM3 5.4; EN 1993-1-4 5.6; EN 1993-1-5 5)

[p560] Need for a check. With the stiffeners, a/hw = 2.5 ≥ 1, so:

[p562] hw/tw = 125 > (31/η)ε√kτ = 44.1, so the shear buckling resistance must be determined. The supports carry the required transverse stiffeners.

[p563] Web contribution.

[p567] Flange contribution (EN 1993-1-5 5.4 with the stainless c of EN 1993-1-4).

[p568] bf = 200 mm ≤ 2 × 15εtf + tw = 255 mm, so the full flange width counts.

[p569] The contribution length is:

[p571] Flanges-only resistance: Mf,Rd = bf tf fyf (hw + tf)/γM0 = 200 × 12 × 460 × 512/1.10 = 513.9 kNm.

[p572] The moment varies from 0 at the support to 275 kNm at the stiffener under the load. Conservatively, the largest moment in the panel, MEd = 275 kNm, is used throughout:

[p574] Total resistance and upper limit.

[p577] The web alone (Vbw,Rd = 204.5 kN) is just short of VEd, so the flange contribution is needed. At the supports, where M = 0, Vb,Rd = 240.1 kN (0.916).

[p578] 2.3 Transverse stiffeners (EN 1993-1-4 5.7; EN 1993-1-5 9.1–9.4)

[p579] Stiffness of the intermediate stiffener (EN 1993-1-5 9.3.3(3)). a/hw = 2.5 ≥ √2, so:

[p581] The pair of plates provides, about the web mid-plane:

[p583] Torsional buckling of the flat stiffener (EN 1993-1-5 9.2.1(8)): IT/Ip = (ts/hs)² ≥ 5.3fy/E requires hs/ts ≤ 9.06. Here 98/12 = 8.17 ✓. The outstand reduction ρ is negligible, as for the flange.

[p584] Crushing (cross-section resistance at the loaded end; EN 1993-1-4 5.7(3)). The corners are taken as snipped by 6 mm to clear the 4 mm web–flange fillet welds, giving a contact area of 2 × (98 − 6) × 12 = 2208 mm²:

[p586] This is ≥ 440 kN under the load (0.48) and ≥ 220 kN at the supports (0.24) ✓.

[p587] Flexural buckling out of the web plane (EN 1993-1-4 5.7(2)–(3): α = 0.49, λ̄0 = 0.2, buckling length ≥ 0.75hw for laterally fixed ends).

[p588] The effective section includes a web strip of 11εtw = 30.7 mm on each side of the stiffener (one side only at the girder ends, conservatively).

[p589] The fixed ends are the restrained top flange at the top and the flange/bearing at the bottom.

[p590] Here λ̄ = (Lcr/i)(1/π)√(fy/E) ≤ λ̄0, so χ = 1. Even with Lcr = hw, λ̄ = 0.139 and χ = 1. The stiffeners are adequate.

[p591] 2.4 Effective section and bending–shear interaction

[p592] Effective web (DM3 4.4; EN 1993-1-5 Table 4.1). The stress ratio comes from the effective compression flange and the gross web, giving a neutral axis 262.13 mm below the top fibre:

[p597] Compressed flat width: bc = 244.5 mm, so beff = ρbc = 130.3 mm.

[p598] be1 = 0.4beff = 52.1 mm, measured from the weld toe; be2 = 0.6beff = 78.2 mm, measured from the neutral axis.

[p599] The ineffective zone is 114.2 mm long, 69.8–184.0 mm below the top fibre.

[p600] Effective properties.

[p601] Neutral axis at 271.87 mm below the top fibre (gross: 262 mm).

[p602] Ieff = 3.4662 × 10⁸ mm⁴ (gross 3.5630 × 10⁸ mm⁴).

[p603] Weff,min = 1.2749 × 10⁶ mm³ (gross Wel = 1.3599 × 10⁶ mm³).

[p605] Interaction (EN 1993-1-5 7.1, adopted by DM3).

[p606] η̄3 = VEd/Vbw,Rd = 220/204.5 = 1.076 > 0.5, so the interaction is relevant.

[p607] Moment resistances: Mpl,Rd = [bf tf(hw + tf) + tw hw²/4]fy/γM0 = 618.4 kNm (flanges plus fully effective web) and Mf,Rd = 513.9 kNm.

[p608] Applicability. η̄1 = MEd/Mpl,Rd = 0.445 < Mf,Rd/Mpl,Rd = 0.831. The flanges alone resist the full moment, so Eq. (7.1), which applies for η̄1 ≥ Mf,Rd/Mpl,Rd, does not formally govern. The web is fully available for shear, as assumed in 2.2.

[p609] Conservative evaluation. Eq. (7.1) is evaluated at mid-span, where the maximum moment and maximum shear coincide:

[p611] Conclusions

[p612] VEd = 220 kN and MEd = 275 kNm. With 1.4462 (fy = 460 N/mm², ε = 0.698), the section is Class 4: the web is slender and the flange only marginally so (ρ = 0.998).

[p613] Shear (panel a = 1250 mm): kτ = 5.98, λ̄w = 1.959 and χw = 0.424, so Vbw,Rd = 204.5 kN. With Vbf,Rd = 25.4 kN, Vb,Rd = 229.9 kN (0.96), below the upper limit of 579 kN.

[p614] Stiffeners: stiffness ✓, crushing 0.48 ✓, flexural buckling 0.40 ✓.

[p615] Bending: Weff = 1.2749 × 10⁶ mm³, so Mc,Rd = 533 kNm (0.52). Bending–shear interaction is not formally required (η̄1 < Mf,Rd/Mpl,Rd); the conservative evaluation gives 0.67.

[p616] The trial girder with stiffeners at 1250 mm is adequate in shear. The margin is small (0.96), and the flange contribution is essential.

[p618] C096 — Refurbished stainless steel plate girder under a new concentrated load, grade 1.4462, no load stiffener (ACC_26)

[p619] Adopted route.

[p620] Design Manual for Structural Stainless Steel, Third Edition (DM3, 2006) and EN 1993-1-4:2006: γM0 = γM1 = 1.10 (DM3 Table 2.1); material from DM3 Table 3.1; classification and effective widths from DM3 4.3–4.4.

[p621] Resistance to the transverse force and its interaction with bending, as instructed: the prEN 1993-1-5:2004 provisions adopted by DM3 — Section 6 (FRd = fyw Leff tw/γM1, with χF = 0.5/λ̄F) and 7.2 (η2 + 0.8η1 ≤ 1.4).

[p622] Shear buckling of the unstiffened web: EN 1993-1-4 5.6 with η = 1.20. The web has transverse stiffeners at the supports only.

[p623] The support stiffeners are outside this task.

[p624] The new load is applied through a 12 mm thick plate bearing on the top flange. The plate’s thickness lies along the span, so the stiff bearing length is ss = 12 mm. No further dispersion is taken.

[p625] 2.1 Actions and classification

[p626] Design effects. VEd = 110/2 = 55 kN, constant in each half span, and MEd = 110 × 2.5/4 = 68.75 kNm at mid-span. The concentrated force is FEd = 110 kN, acting at the same section as MEd.

[p627] Material (1.4462 hot rolled plate): fy = 460 N/mm², fu = 640 N/mm², E = 200 000 N/mm², ε = 0.6975.

[p628] Classification (welded; weld leg √2 × 4 = 5.66 mm):

[p629] Flange outstand: c/t = 92.34/12 = 7.695 > 11.0ε = 7.673. Class 4, but only just: ρ = 0.9985, so the reduction is negligible.

[p630] Web in bending: c/t = 488.7/4 = 122.2 > 74.8ε = 52.2. Class 4.

[p631] The section is Class 4.

[p632] 2.2 Resistance to the concentrated force (prEN 1993-1-5:2004, Section 6)

[p633] The load is applied through the flange and resisted by shear in the web (type (a)). With no stiffener under the load, the panel length is the distance between the support stiffeners, a = 2500 mm.

[p644] The web can carry the new load without a stiffener, but with little reserve (0.94).

[p645] 2.3 Effective section and transverse force–bending interaction

[p646] Effective section (DM3 4.4; EN 1993-1-5 Table 4.1; the same section as before refurbishment):

[p647] web: ψ = −0.9990, kσ = 23.85, λ̄p = 1.2628, so ρ = 0.772/λ̄p − 0.125/λ̄p² = 0.5330 (Eq. 4.1a);

[p648] effective zones: beff = 130.3 mm, with be1 = 52.1 mm and be2 = 78.2 mm; the ineffective zone is 114.2 mm, 69.8–184.0 mm below the top fibre;

[p649] properties: neutral axis 271.87 mm below the top fibre, Ieff = 3.4662 × 10⁸ mm⁴, Weff,min = 1.2749 × 10⁶ mm³.

[p651] Interaction (prEN 1993-1-5:2004 7.2, adopted by DM3):

[p653] Each ratio on its own is also ≤ 1.0 ✓.

[p654] 2.4 Shear resistance (unstiffened web; EN 1993-1-4 5.6, EN 1993-1-5 5)

[p655] hw/tw = 125 > 72ε/η = 41.9, so shear buckling must be checked. The required support stiffeners are present.

[p656] For a web with transverse stiffeners at the supports only:

[p660] Flange contribution. It is conservatively ignored (Vbf,Rd = 0). For information, the panel length a = 2500 mm gives c = 677 mm and Vbf,Rd = 17.5 kN.

[p663] 2.5 Is a shear–bending interaction check needed?

[p664] η̄3 = VEd/Vbw,Rd = 55/196.5 = 0.280 ≤ 0.5. By EN 1993-1-5 7.1(1), as adopted by DM3, the bending resistance need not be reduced for shear, so no separate shear–bending interaction verification is required. Bending alone is satisfied with η1 = 0.129.

[p665] Conclusions

[p666] VEd = 55 kN and MEd = 68.75 kNm, with FEd = 110 kN through ss = 12 mm. The section is Class 4 (slender web).

[p667] Concentrated force (prEN 1993-1-5:2004): Fcr = 140.1 kN, ly = 256.9 mm, λ̄F = 1.837, χF = 0.272 and Leff = 69.9 mm, so FRd = 117.0 kN (η2 = 0.94).

[p668] Interaction: η2 + 0.8η1 = 1.04 ≤ 1.4, with Weff = 1.2749 × 10⁶ mm³ and Mc,Rd = 533 kNm.

[p669] Shear: Vbw,Rd = 196.5 kN without flange contribution (0.28). Since η̄3 ≤ 0.5, no shear–bending interaction check is needed.

[p670] The existing girder can resist the new 110 kN load without a load-bearing stiffener. Patch loading of the web governs at 0.94.


Table 1


Case | Member / topic | Governing check | Utilisation / result | Outcome

C075 | Cold-formed lipped channel 150 × 47/41 × 16 × 1, bending | Effective section | Weff,y = 8133 mm³ (χd = 0.683) | Effective properties determined

C076 | Back-to-back C150 × 40 × 15 × 1.2 stud, compression | Minor-axis flexural buckling | 0.88 | Adequate (joists simply supported on the wall)

C078 | Back-to-back C350 × 96 × 32 × 3 portal column, N + M | Eq. (6.62), LTB + compression | 0.94 | Adequate

C085 | Truss diagonal, 2 angles S235, tension | Net section, β2 | 0.98 welded / 1.40 / 0.94 | 2L50 welded ✓; 2L50 bolted ✗; 2L60 bolted ✓ (not ductile)

C086 | HEB 340 S355 column | Minor-axis buckling | 0.81 | Adequate

C088 | IPE 450 S275 beam, 10 m | Lateral–torsional buckling | 0.80 | Adequate; LTB governs

C091 | CHS 159 × 4, 1.4401 column | Flexural buckling | 0.78 | Adequate

C094 | 1.4401 angle–gusset joint, 8 M16 bolts | Bolt bearing (end bolts) | NRd = 245 kN | Joint resistance 245 kN

C095 | 1.4462 plate girder, stiffened web | Shear buckling (with flanges) | 0.96 | Adequate

C096 | 1.4462 girder, new 110 kN load | Patch loading | 0.94 (interaction 1.04 ≤ 1.4) | Adequate without a stiffener


Table 2


Check (BS EN 1993-1-3) | Value | Limit | Result

Table 5.1: b/t, flange with edge fold | 47/0.96 = 49.0 | 60 | ✓

Table 5.1: c/t, edge fold | 16/0.96 = 16.7 | 50 | ✓

Table 5.1: h/t, web | 150/0.96 = 156.2 | 500 | ✓

5.2(2): c/b, compression flange | 16/47 = 0.340 | 0.2 to 0.6 | ✓

5.2(2): c/b, tension flange | 16/41 = 0.390 | 0.2 to 0.6 | ✓

5.1(3): r/t | 3/0.96 = 3.12 | ≤ 5 | ✓

5.1(3): r/bp, web / flanges | 0.020 / 0.065 / 0.075 | ≤ 0.10 | ✓

5.1(3): r/bp, lips | 3/15.5 = 0.194 | ≤ 0.10 | ✗

5.1(6): r ≤ 0.04tE/fyb | 3 mm | 23.0 mm | ✓ (no testing needed)


Table 3


Cycle | σcom/fyb | λ̄p,b | ρb | be2 (mm) | λ̄p,c | ρc | ceff (mm)

0 | 1.0000 | 1.0295 | 0.7638 | 17.57 | 0.9812 | 0.8239 | 12.77

1 | 0.6463 | 0.8277 | 0.8871 | 20.40 | 0.7888 | 0.9656 | 14.97

2 | 0.6884 | 0.8542 | 0.8692 | 19.99 | 0.8141 | 0.9447 | 14.64

3 | 0.6826 | 0.8506 | 0.8716 | 20.05 | 0.8107 | 0.9475 | 14.69

4 | 0.6834 | 0.8511 | 0.8713 | 20.04 | 0.8111 | 0.9471 | 14.68

5 | 0.6833 | 0.8510 | 0.8713 | 20.04 | 0.8111 | 0.9472 | 14.68

6 | 0.6833 | 0.8510 | 0.8713 | 20.04 | 0.8111 | 0.9472 | 14.68


Table 4


Cycle | As (mm²) | Is (mm⁴) | b1 (mm) | K1 (N/mm²) | σcr,s (N/mm²) | λ̄d | χd

0 | 29.12 | 457.3 | 40.91 | 0.1606 | 269.7 | 1.1393 | 0.6463

1 | 33.95 | 733.8 | 40.12 | 0.1677 | 299.5 | 1.0811 | 0.6884

2 | 33.25 | 687.6 | 40.23 | 0.1667 | 295.1 | 1.0891 | 0.6826

3 | 33.34 | 693.6 | 40.21 | 0.1668 | 295.7 | 1.0880 | 0.6834

4 | 33.33 | 692.8 | 40.22 | 0.1668 | 295.6 | 1.0882 | 0.6833

5 | 33.33 | 692.9 | 40.22 | 0.1668 | 295.6 | 1.0881 | 0.6833

6 | 33.33 | 692.9 | 40.22 | 0.1668 | 295.6 | 1.0881 | 0.6833


Table 5


Property | Sharp corners | With corner reduction (5.1(5))

Aeff (mm²) | 211.66 | –

Neutral axis zc (from compression-flange midline, mm) | 83.37 | 83.37

Iy,eff (mm⁴) | 7.0539 × 10⁵ | 6.7803 × 10⁵ (×(1 − 2δ))

Weff,y,com = Iy,eff/zc (mm³) | 8461 | 8133

Weff,y,ten = Iy,eff/(hp − zc) (mm³) | 10748 | 10331

Weff,y = min (mm³) | 8461 | 8133


Table 6


Property | Sharp corners | Design value (Eq. 5.1a–c)

A (mm²) | 592.1 | Ag = 580.1 (×(1 − δ))

Iy (mm⁴) | 1.9364 × 10⁶ | 1.8581 × 10⁶ (×(1 − 2δ))

Iz (mm⁴) | 1.9849 × 10⁵ | 1.9046 × 10⁵ (×(1 − 2δ))

Iw (mm⁶) | 1.2161 × 10⁹ | 1.1177 × 10⁹ (×(1 − 4δ))

IT (mm⁴), Σ bp t³/3 of the two channels | 265.6 | 265.6


Table 7


Mode | Ncr (kN) | λ̄ | Φ | χ | Nb,Rd = χAeff fyb/γM1 (kN)

Flexural, y–y | 427.9 | 0.5108 | 0.6833 | 0.8794 | 98.2

Flexural, z–z | 43.9 | 1.5954 | 2.0098 | 0.3094 | 34.5

Torsional | 79.0 | 1.1889 | 1.3749 | 0.4842 | 54.1


Table 8


Built-up section | Sharp corners | Stiffness value (Eq. 5.1)

A (mm²) | 3516.5 | 3485.9

Iy (mm⁴) | 6.2831 × 10⁷ | 6.1739 × 10⁷

Iz (mm⁴) | 6.5619 × 10⁶ | 6.4479 × 10⁶

Iw (mm⁶) | 2.1540 × 10¹¹ | 2.0792 × 10¹¹

IT = Σ bp t³/3 (mm⁴), both channels | 10270 | 10270

Wel,y = Iy/(hp/2) (mm³) | 362138 | –


Table 9


Mode | λ̄ = √(NRk/Ncr) | Φ | χ (curve b) | χNRk/γM1 (kN)

y–y | 0.2946 | 0.5595 | 0.9661 | 670.6

z–z | 0.9116 | 1.0365 | 0.6537 | 453.8

torsional | 0.6993 | 0.8294 | 0.7841 | 544.3


Table 10


 | kyy | kzy | Eq. (6.61) | Eq. (6.62)

Cmy = 0.9 (adopted), CmLT = 0.6 | 0.9106 | 0.9871 | 0.846 | 0.943

Cmy = 0.6, CmLT = 0.6 | 0.6071 | 0.9871 | 0.586 | 0.943


Table 11


Alternative | Npl,Rd (kN) | Nu,Rd (kN) | Nt,Rd (kN) | NEd/Nt,Rd | Result

(a) Welded, 2 L50 × 50 × 5 | 225.6 | – (no holes) | 225.6 | 0.975 | Adequate

(b) Bolted, 2 L50 × 50 × 5 | 225.6 | 157.2 | 157.2 | 1.40 | Not adequate

(b) Bolted, 2 L60 × 60 × 6 | 324.8 | 235.1 | 235.1 | 0.936 | Adequate; net-section fracture governs (not ductile)


Table 12


Axis | λ̄ | α | Φ | χ | Nb,Rd = χAfy/γM1 (kN) | NEd/Nb,Rd

y–y | 0.3818 | 0.34 | 0.6038 | 0.9332 | 5502 | 0.604

z–z | 0.7428 | 0.49 | 0.9088 | 0.6981 | 4116 | 0.808


Table 13


Check | Resistance (kN) | Utilisation

Cross-section compression (6.2.4) | 5896 | 0.564

Flexural buckling y–y (6.3.1) | 5502 | 0.604

Flexural buckling z–z (6.3.1), governing | 4116 | 0.808


Table 14


Item | Provided (mm) | Limit (mm) | Result

e1, last bolt to angle end / first bolt to gusset edge | 30 / 30 | ≥ 1.2d0 = 21.6 | ✓

e2, toe-side row to toe of leg | 25 | ≥ 1.2d0 = 21.6 | ✓

e2, heel-side row to heel | 40 | ≥ 21.6 | ✓

e2, rows to gusset edges | ≥ 33.8 | ≥ 21.6 | ✓

p1, same row | 60 | ≥ 2.2d0 = 39.6; ≤ min(14t; 200) = 140 | ✓

p2, between staggered rows | 35 | ≥ 1.2d0 = 21.6 (staggered), with L = √(30² + 35²) = 46.1 ≥ 2.4d0 = 43.2 | ✓


Table 15


k | x | w | share | Anet,s | Nu,Rd,s | Nj,s | Anet,z | Nj,z

1 | 30 | 117.5 | 1/8 | 995 | 413.9 | 3311 | – | –

2 | 60 | 135.0 | 2/8 | 1170 | 486.7 | 1947 | 967 | 1609

3 | 90 | 152.5 | 3/8 | 1345 | 559.5 | 1492 | 1142 | 1267

4 | 120 | 170.0 | 4/8 | 1520 | 632.3 | 1265 | 1317 | 1096

5 | 150 | 187.5 | 5/8 | 1695 | 705.1 | 1128 | 1492 | 993

6 | 180 | 205.0 | 6/8 | 1870 | 777.9 | 1037 | 1667 | 925

7 | 210 | 222.5 | 7/8 | 2045 | 850.7 | 972 | 1842 | 876

8 | 240 | 240.0 | 8/8 | 2220 | 923.5 | 924 | 2017 | 839


Table 16


Component mode | Resistance (kN)

Angle: gross yielding | 384.0

Angle: net-section fracture (β3, zig-zag section) | 337.9

Angle: block tearing, first bolt in heel-side row | 310.5

Angle: block tearing, first bolt in toe-side row | 251.8

Gusset: gross yielding (x = 240 mm) | 480.0

Gusset: net-section fracture (least of critical and intermediate sections) | 839.0

Gusset: block tearing | 471.6

Bolt group: shear (8 × Fv,Rd) | 251.2

Bearing, end bolts governing (8 × Fb,Rd,min) | 245.4


Table 17


Stiffener | A (mm²) | I (10⁶ mm⁴) | i (mm) | λ̄ (Lcr = 375 mm) | χ | Nb,Rd (kN) | NEd (kN)

Under the load | 2646 | 8.000 | 55.0 | 0.104 | 1.00 | 1106 | 440 (0.40)

At the supports | 2523 | 8.000 | 56.3 | 0.102 | 1.00 | 1055 | 220 (0.21)