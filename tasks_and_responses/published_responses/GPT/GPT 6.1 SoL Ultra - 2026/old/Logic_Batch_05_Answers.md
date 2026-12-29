[p1] Structural Design Verification

[p2] Logic Batch 5 Questions 41 to 50

[p3] This final batch gives independent English worked solutions for the remaining ten Logic questions. Each answer identifies the design route, numerical calculations, code selections and engineering conclusion. Additional assumptions are distinguished from supplied data.

[p4] C078 does not pass the selected compression and bending interaction method. C094 has a calculated bolt-group resistance of 251.2 kN, with qualifications concerning the gusset edge distances and the two-row one-leg angle connection. These qualifications form part of the answers.

[p5] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case identifiers retain the supplied sequence. Calculations use general standards, design recommendations and property tables.

[p6] Common design basis

[p7] Editions and factors

[p8] References [1]–[10] are listed at the end. C075–C078 use EN 1993-1-3:2006 [2], including its corrigendum, and EN 1993-1-5 [3] for local plate buckling. Use the supplied core thickness, basic yield strength and resistance factors; no cold-forming strength enhancement is claimed.

[p9] C085–C088 use first-generation EN 1993-1-1 [1] and EN 1993-1-8 [4], with recommended factors ,  [1, 6.1; 4, 2.2]. C085 uses S235 with ,  N/mm². C086 selects the product-standard strength route of [1, 3.2.1(1)a]: S355 at 21.5 mm flange thickness uses  N/mm² [8, Table 7]. C088 uses S275 with  N/mm². Use ,  N/mm² for these carbon steel calculations.

[p10] C091–C096 retain the Design Manual for Structural Stainless Steel Third Edition, 2006, Part I [5], including its equation numbering. Select ,  [5, Table 2.1], , ,  N/mm² [5, 3.2.4]. Use annealed grade 1.4401 with , , and hot-rolled grade 1.4462 with ,  N/mm², conservatively taking the plate category in [5, Table 3.1]. No fabrication-induced strength increase is used.

[p11] Internal units are N, mm and N/mm². Stated design actions are already factored. Reported results use kN and kNm; calculations retain unrounded values.

[p12] Cold-formed effective-section procedure

[p13] Adopt the sharp-intersection approximation with explicit corner corrections permitted by [2, 5.1(4)–(5), Equations 5.1a–d]. Define , , . For four 90° corners:

[p16] The actual rounded midpoint widths [2, Figure 5.1] are also reported: , , , . The larger intersection widths are used consistently for plate slenderness and effective assembly. This conservatively forgoes the shorter rounded plate widths while retaining the prescribed corner-property correction.

[p17] Take  horizontally from the web toward the lips,  vertically from mid-depth. Web and flange midlines are  and ; lips are at . For retained strip area :

[p20] Also . Include strip self-inertias and then apply the corner factors above.

[p21] For , . Local buckling uses [3, 4.4, Tables 4.1–4.2]:

[p23] An internal plate has  below ; otherwise . For uniform flange compression select , , and .

[p24] For the single lip [2, Equations 5.13a–c], ; select  when , otherwise . Its outstand reduction is 1 below 0.748 and  above it.

[p25] The edge stiffener comprises  and . Calculate its area , horizontal centroidal inertia  and centroid distance  from the web, including its one-corner factors with . Then [2, Equations 5.10b and 5.15]:

[p27] Use  in bending, 1 for equal flanges in compression. From [2, Equations 5.12a–d],  and:

[p28] For , use . For , use . For , use .

[p29] Apply  to the lip and adjacent flange strip, retaining  beside the web. This is the first-pass method; no benefit is taken from the optional stiffener refinement in [2, 5.5.3.2(9)–(10)]. Web stress gradients are iterated separately.

[p30] Carbon steel member stability

[p31] For compression [1, 6.3.1.1–6.3.1.3], use effective area for Class 4 strength and gross stiffness for critical loads:

[p35] Double symmetry uncouples torsional and flexural buckling. Use [2, Equations 6.33–6.34]:

[p37] C075 Effective properties of a lipped channel

[p38] Geometry and bending interpretation

[p39] Given ,  in compression,  in tension, , , , core  mm; , , , . Unequal flanges make  nonzero. Report the complete inertia tensor and principal properties.

[p40] Assess the upper flange and lip conservatively at uniform yield compression; iterate the web about the nearly horizontal effective principal major axis. This defines the bending state. A different prescribed moment direction requires unsymmetric bending using the tensor reported below.

[p41] The ratios , , ,  meet [2, Table 5.1 and 5.2(2)]. Gross area is  mm² and  mm². Gross centroid is  mm.

[p42] Flange and distortional reduction

[p45] Since , lip  [2, Equation 5.13b]:

[p48] The L-shaped stiffener has ,  mm²,  mm⁴ and  mm. Its lip centroid is 6.38708 mm below the flange. With :

[p51] Thus ,  and  mm. The tension flange and lip remain fully effective.

[p52] Web iteration and properties

[p53] Use , with  diagonalizing the current tensor, and web . For , select  [3, Table 4.1]. Set , , and retain  at the compression edge and  beside the neutral axis, plus the full tension zone. Start with reduced flanges and gross web:

[p54] The final web has , , ,  mm. Retained web intervals are  and  mm. These coordinates and the flange strips above reproduce the section by the common summation equations.

[p55] The sharp effective area is 196.033 mm², giving  mm². Effective centroid is  mm.

[p56] Here . Using outer bounding-rectangle fibres conservatively gives ,  mm:

[p59] Horizontal-axis geometric moduli of this effective assembly are  and  mm³. For curling [2, Equation 5.3a],  with , ,  gives 0.361 mm, below  mm.

[p60] Conclusion. Adopt  mm²,  mm⁴ and governing  mm³. The associated section moment resistance is  kNm [2, 6.1.4].

[p61] C076 Back to back channel wall stud

[p62] Loading and effective compression section

[p63] The pinned 3 m stud uses two rigidly connected 150 × 40 × 15 channels, , , core  mm, S350GD+Z, , , supplied  N/mm² and both resistance factors 1.0. There is no intermediate restraint. Assume concentric loading and the stated rigid connection provides composite member action. Assess the two thin webs separately for local buckling, without doubled-thickness credit.

[p64] Conservatively interpret the internal wall as supporting a 6 m joist span on each side, at 0.6 m spacing. The floor line loads are the supplied ,  kN/m; the 7 kN upper-level load is already ULS:

[p67] For one supporting span only, the demand would be 18.745 kN. The larger two-sided reaction governs this answer.

[p68] Intersection widths are , ,  mm, ; midpoint widths are 146.743, 36.743, 13.3714 mm. Ratios , , ,  satisfy [2, Table 5.1 and 5.2(2)]. Both flanges are compressed, so .

[p69] The uniform compression web uses , :

[p71] Retain  mm at each web edge. One-channel ,  mm². The full member has ,  mm², ,  mm⁴. Symmetry gives no compression-induced centroid shift. Section resistance is  kN [2, 6.1.3].

[p72] Member buckling and conclusion

[p73] Take  mm. Select curve a about y and b about z for a back-to-back lipped-channel I-section [2, Table 6.3]; torsion uses the z curve [2, 6.2.3(4)]. Thus ,  [1, Table 6.1].

[p74] Use coincident web midlines, conservatively neglecting the small web separation. The open-section formulae detailed in C078 give  mm⁴,  mm⁶ and  mm². Hence:

[p76] For example  and  kN. Double symmetry eliminates torsional-flexural coupling.

[p77] Conclusion. Minor-axis flexural buckling governs. The stud passes the conservative two-sided floor loading, , subject to the specified rigid interconnection and concentric reaction transfer.

[p78] C078 Cold formed portal column

[p79] Actions and effective sections

[p80] The 4 m column consists of two 350 × 96 × 32 channels, , , core  mm, S350GD+Z. Use , , supplied  N/mm² and both resistance factors 1.0. The frame has 12 m span, 4 m bay, 10° roof slope, roof dead load 0.8 kN/m and snow 4.0 kN/m.

[p81] Use the supplied first-order ULS actions without refactoring:  kN compression and  kNm. Self-weight is already in the analysis. All three buckling lengths are the supplied 4000 mm. For the supplied simply supported UDL critical-moment idealization, assume loading through the shear centre.

[p82] Assume full composite channel action. Longitudinal connector spacing and capacity are not supplied. Failure under this favourable member assumption suffices to reject the trial under the selected route. Global frame imperfections and second-order effects must separately be included in the design actions where required [1, 5.2–5.3]; the supplied first-order forces alone do not establish their adequacy.

[p83] The intersection widths are , ,  mm, ; midpoint widths are 344.416, 90.4157, 29.2078 mm. Ratios , , ,  meet [2, Table 5.1 and 5.2(2)].

[p84] Uniform flange compression gives ,  and both edge strips 46.4437 mm. The lip ratio  selects , giving  and  mm. The stiffener has  mm²,  mm⁴ and  mm.

[p85] The compression web uses , , giving , ,  mm. Retaining half at each edge and assembling both channels gives  mm²,  kN. Symmetry leaves its centroid unchanged, hence .

[p86] For bending, retain the tension flange and lip in full and iterate the web with the horizontal neutral axis [3, Table 4.1]:

[p87] Final , ,  mm; retained web intervals are  and  mm. The two-channel bending section has  mm²,  mm⁴ and  mm. Thus [2, 6.1.4]:

[p90] Gross properties are  mm², ,  mm⁴. Double-channel symmetry preserves the principal axes. Curling from [2, Equation 5.3a], using , , , , is 0.272 mm, below  mm.

[p91] Member stability

[p92] For the coincident-web open-section model, integrate the sectorial coordinate along four flange/lip paths. Along a top flange ; along its lip . Other quadrants follow by symmetry. This gives:

[p95] No enhanced torsional stiffness from a doubled web is credited. Substitution gives  mm⁴,  mm⁶,  mm² and  kN. Select curves a about y, b about z, and b for torsion [2, Table 6.3 and 6.2.3(4)]:

[p96] Thus  kN. For the UDL critical-moment model, choose , fork ends, free warping, zero load height [6, Section 2, Table 3.2]. First  Nmm²; then:

[p98] Use LTB curve b, expressly selected by [2, 6.2.4], through [1, 6.3.2.2]. With , , , :

[p100] Interaction and conclusion

[p101] The conservative section interaction [2, 6.1.9] gives . For member stability select [2, 6.2.5(2), Equation 6.36], retaining the 0.8 powers:

[p103] Conclusion. The trial fails this member interaction route. At 44.82 kN it permits about 62.43 kNm, below 68.95 kNm. Revise the section or restraint.

[p104] C085 Double angle tension member

[p105] Member selection

[p106] For the 220 kN design tension, use S235, ,  N/mm², , . The prescribed equal angles have table areas 480 mm² for L50 × 50 × 5 and 691 mm² for L60 × 60 × 6 [7, B-47]. The L50 centroid is 14.0 mm from the heel.

[p107] For welded equal-leg angles connected through one leg, [4, 4.13(2)] permits the full gross area. Therefore [1, 6.2.3]:

[p109] The welded 2L50 alternative passes at utilization 0.97518, subject to the connection below. There are no holes. Member length is not supplied; pure tension does not require a compression buckling check.

[p110] The bolted detail has two holes in one line per angle, , ,  mm. Select [4, 3.10.3, Equation 3.12, Table 3.8]:  because  mm, and . Deduct one transverse hole per angle: ,  mm². The 0.7 factor accounts for one-leg connection eccentricity; do not substitute the ordinary flat-plate factor 0.9.

[p111] The initial bolted member fails; the revised 2L60 member passes, .

[p112] Designed bolted connection

[p113] Bolt class, gauge and gusset thickness are not supplied. As additional design choices, use two M16 grade 8.8 through-bolts, the angles on opposite faces of a 12 mm S235 gusset, with both shear planes through threads. Set each bolt line at mid-leg width. Use a 100 mm wide gusset with a centred bolt line and end distance at least 50 mm, retaining the supplied pitch, end distance and holes. Assume a sheltered tension connection, so corrosion-related maximum pitch limits do not govern [4, Table 3.3, Note 1]. Provide washers and no packing plates.

[p114] M16 coarse-thread  mm² [9]; grade 8.8  [4, Table 3.4]:

[p116] Two bolts in double shear provide 241.152 kN. Each bolt transfers 110 kN total, 55 kN to each angle. Joint length 100 mm is below  mm [4, 3.8]. Total clamping length  mm does not activate the bearing-thickness cap [4, 3.7.1(6)].

[p117] For a revised angle,  gives . Governing end-bolt . The inner-bolt pitch coefficient  is capped at 1. Conservatively use the end coefficient for both [4, Table 3.4]:

[p119] For L50, ,  and bearing resistance is 46.6963 kN per angle per bolt, below 55 kN. The initial detail also fails bearing.

[p120] The gusset bearing resistance is 128 kN per bolt, above 110 kN. Gross yielding is  kN; net rupture is  kN [1, 6.2.3]. Minimum end/edge 21.6 mm and pitch 39.6 mm are satisfied [4, Table 3.3].

[p121] For conservative eccentric block tearing [4, 3.10.2, Equation 3.10], one revised angle has ,  mm²:

[p123] For the gusset, ,  mm² gives 542.215 kN by the same expression, above 220 kN.

[p124] Designed welded connection and conclusion

[p125] For the welded 2L50 member, use a matching 12 mm gusset and 3 mm throat fillets. The simplified method gives  N/mm² [4, 4.5.3.3, Table 4.1]. Each angle transfers 110 kN. Taking the heel and toe weld lines as 50 mm apart, balance force through the 14 mm angle centroid:  kN,  kN.

[p126] Adopt nominal heel and toe lengths 150 and 70 mm. Deduct  mm at the ends [4, 4.5.1], giving effective lengths 144 and 64 mm:

[p129] Provide the end return weld shown, without crediting its resistance. Effective lengths exceed  mm; the longest weld is below  mm, so no long-weld reduction is required [4, 4.11]. The 3 mm throat corresponds to an approximately 4.25 mm equal-leg fillet, compatible with the 5 mm angle subject to the execution detail.

[p130] Conclusion. Use 2L50 × 50 × 5 with the designed welds, or 2L60 × 60 × 6 with the designed two-M16 double-shear connection. Both resist 220 kN. The initial bolted 2L50 alternative fails. The specified bolt, gusset and weld choices are additions to the supplied data.

[p131] C086 HEB 340 internal column

[p132] Classification and section strength

[p133] The braced internal column carries  kN. Both flexural buckling lengths are 4335 mm. Bending and shear may be neglected as specified. Use HEB 340 in S355, product-standard  N/mm² for its 21.5 mm flange [8, Table 7], ,  N/mm², .

[p134] The HE 340 B property row [10] gives , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶. The catalogue warping entry 2454 has units  mm⁶.

[p135] With , flange  mm gives . Web  mm gives  [1, Table 5.2]. The section is Class 1 in compression:

[p137] Member buckling and conclusion

[p138] For a rolled S355 H-section with ,  mm, select curve b about y and c about z, , 0.49 [1, Tables 6.1–6.2]. For completeness assume fork torsional restraint with  mm, and conservatively use the weak-axis curve c for torsion [1, 6.3.1.4; 2, Equation 6.33a].

[p141] Here  mm². Substituting ,  and 4335 mm into the common torsional expression gives  kN.

[p142] For example ,  kN. Double symmetry eliminates flexural-torsional coupling; there is no effective-area centroid shift.

[p143] Conclusion. Weak-axis buckling governs and the column passes: .

[p144] C088 IPE 450 frame beam

[p145] Model and design actions

[p146] Use the prescribed IPE 450 in S275 for both 10 m beam and 5 m column. A restrains vertical translation and permits horizontal translation; C is pinned; B is rigid. The ULS loads are 12 kN/m downward at the beam top flange and 20 kN horizontally at B. End secondary beams provide lateral bracing. Adopt the specified LTB factors , free warping and free lateral bending rotations, with end cross-sections restrained against lateral displacement and twist.

[p147] Horizontal equilibrium gives  kN and beam axial force zero. The column produces a 100 kNm hogging beam end moment at B. Beam equilibrium gives ,  kN. For  in metres from A:

[p149] The positive maximum is at  m,  kNm;  kNm and  kN. Zero moment occurs at 0 and 8.33333 m. The actual sign-changing diagram is used for LTB.

[p150] A global sway screen uses elastic frame displacement with both  mm⁴:

[p152] Using the conservative total vertical load 120 kN, [1, 5.2.1(4), Equation 5.2] gives . Beam compression is zero, satisfying the beam axial-force restriction on this approximate criterion. First-order elastic frame effects are acceptable under this screen. This global factor is distinct from the LTB load factor below.

[p153] Section checks

[p154] The IPE 450 row [10] gives , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  mm³. Use , :

[p157] The section is Class 1 [1, Table 5.2], so  kNm [1, 6.2.5]. The 90.3 mm flange outstand is below  mm, permitting shear lag to be neglected [3, 3.1]. The rolled shear area [1, 6.2.6(3)] is:

[p159] Thus  kN. The unstiffened-web shear-buckling limit is satisfied:  [3, 5.1(2)]. Since , no bending reduction for shear is required [1, 6.2.8].

[p160] Elastic critical moment from the actual diagram

[p161] The destabilizing load height is  mm above the shear centre. Determine  by an independent Vlasov elastic buckling analysis, permitted by [1, 6.3.2.2(2)] and [6, Section 1]. A pure-UDL coefficient is not assigned to the combined moment diagram.

[p162] Take  mm, basis , lateral displacement  and twist . The basis satisfies fork and free-warping end conditions. With  Nmm and  N/mm, form the matrix entries:

[p166] Solve for the smallest positive eigenvalue:

[p168] The positive  is the destabilizing height contribution. Reversing the sign of  changes relative displacement/twist signs, not eigenvalues. Elastic terms are diagonal:  and .

[p169] Using 160-point Gauss integration gives , , , , , in consistent N–mm generalized-coordinate units. All remaining entries follow the displayed integrals.

[p170] Here . For validation, constant-moment loading at zero height gives 156.591 kNm by both the eigenproblem and . A pure shear-centre UDL gives , within 0.32% of the approximate 1.127 in [6, Table 3.2]. Design retains the actual diagram and top-flange height.

[p171] LTB resistance and conclusion

[p172] Use the general method [1, 6.3.2.2], rolled I-section , curve b,  [1, Tables 6.3–6.4]. Do not mix this with the modified method in 6.3.2.3:

[p175] Thus  and  kNm.

[p176] Conclusion. Beam A–B passes section bending, shear and LTB. Governing utilization is . The result includes the top-flange destabilization and rigid-joint end moment, and relies on the specified end lateral restraints providing fork restraint. Column strength and joint B resistance are separate design items.

[p177] C091 Stainless steel CHS column

[p178] Section and Third Edition basis

[p179] For the pinned 3500 mm column, use CHS 159 × 4 in grade 1.4401,  kN, , ,  N/mm² and  [5]. Assume an ordinary welded or seamless section without post-fabrication annealing; the manual’s Table 5.1 curves exclude hollow sections annealed after fabrication.

[p182] The stainless parameter includes the modulus correction [5, Table 4.2]: . Since , the CHS is Class 1 in compression. Full area is effective and [5, Equation 4.25] gives  kN.

[p183] Buckling and conclusion

[p184] Both flexural axes have  mm and . Select the hollow-section curve ,  [5, 5.3.3, Table 5.1, Equations 5.2–5.5]:

[p190] For the circular closed section , , , so [5, Equation 5.7a] reduces to  kN, far above flexural critical load. Circular symmetry eliminates torsional-flexural coupling.

[p191] Conclusion. Flexure governs and the CHS passes: . No Class 4 reduction or compression-induced eccentricity is needed.

[p192] C094 Staggered stainless steel angle connection

[p193] Geometry and bolt resistance

[p194] The grade 1.4401 L100 × 100 × 10 connects through one leg to a 10 mm gusset using eight austenitic class 50 M16 bolts in 18 mm holes, threads in single shear. The two rows have 60 mm same-row pitch, 30 mm stagger, 35 mm gauge and angle edge distances 40 and 25 mm. Bolt positions are  mm in the 270 mm overlap. The angle pulls left, so angle bearing end distances are measured toward its right end, gusset distances toward its left end.

[p195] Use , ,  N/mm²,  mm²,  [5, Tables 3.1, 3.3; 9]. Ignore root fillets, conservatively giving  mm². Select Category A bearing-type behaviour and provide washers under head and nut [5, 6.2.3–6.2.4]. Assume straight symmetric gusset tapers, width  mm. Reversing which row contains the first bolt does not worsen the conservative checks below.

[p196] Minimum end/edge distance is  mm; the supplied 30 mm ends and 25 mm minimum angle edge pass. Same-row pitch 60 exceeds  mm. The stagger exception permits 35 mm gauge because it exceeds 21.6 mm and diagonal spacing  mm [5, Figure 6.2].

[p197] The austenitic bolt shear coefficient is 0.5 [5, Equation 6.9]:

[p199] Joint length 210 mm is below  mm, so no long-joint reduction applies [4, 3.8]. Bolt shear resistance is  kN.

[p200] For bearing use stainless reduced ultimate strength [5, Equations 6.1–6.2]:

[p202] An end bolt gives ; an inner bolt gives . The less favourable 25 mm angle edge gives . Using these minimum coefficients for every bolt in both components is conservative; upper-angle and tapered-gusset edges are farther away:

[p204] All bearing resistances exceed individual bolt shear resistance. The manual’s group rule [5, 6.2.3] therefore uses the smallest individual resistance times eight. The bolt-and-bearing group resistance is 251.200 kN.

[p205] Angle and gusset sections

[p206] For the angle, compare straight and staggered net paths [5, 4.6.4]:

[p208] Gross yielding is  kN. For the net factor [5, Equation 4.24],  mm implies , so . Ordinary net rupture is  kN [5, Equations 6.4–6.5].

[p209] The manual’s one-leg angle Equations 6.7–6.8 are stated for a single bolt row, not this staggered two-row geometry. As an explicit conservative engineering screen for shear lag, apply the lowest three-or-more-bolt factor  to the actual minimum net area, taking no benefit from the second row:

[p211] This is below the single-row interpolation  at 60 mm pitch [5, Table 6.1]. Extending the lower factor to two rows is engineering interpretation, not a literal manual formula. Strictly codified acceptance requires a justified eccentric-connection model or testing under [5, 6.2.3 and Section 9]. The bolt-group result is independent of this extension.

[p212] Force enters the tapered gusset progressively. After bolt , force is at most  kN and width is  mm. Gross yielding resistance is  kN, exceeding demand for every ; at the last bolt it is 480 kN versus 251.2 kN. The unloaded near edge does not carry the full group force.

[p213] A conservative lower bound to any two-hole gusset net path uses the smallest bolt-plane width throughout:  mm². With , rupture resistance is at least 365.783 kN, exceeding the whole force.

[p214] Block tearing and detailing

[p215] Use the conservative eccentric expression [4, 3.10.2, Equation 3.10], applicable through [5, 6.2.3]:

[p217] For a one-row four-bolt edge block, use ,  mm². Resistance is  kN, above that row’s 125.6 kN demand.

[p218] For the full two-row L-block, conservatively shorten the shear length to 210 mm: ,  mm², giving 275.821 kN > 251.2. A full U-block has ,  mm² and resistance 409.483 kN.

[p219] For partial two-row L-blocks containing  successive bolts, a conservative lower bound is  and  mm²:

[p220] The one-bolt block has ,  mm² and resistance 57.529 kN > 31.4. U-paths and single-row blocks have minimum resistance/demand ratios 1.630 and 1.616 respectively. The wider gusset cannot reduce these rectangular-leg bounds. Block tearing does not govern the assumed bolt-force distribution.

[p221] The manual recommends maximum edge distance  mm [5, 6.2.3]. At the last bolt the tapered-gusset distance is 95 mm if in the lower row, or 110 mm if in the upper row. Either exceeds 80 mm; no supplied dimension has been changed to conceal this.

[p222] Conclusion. The Category A bolt-and-bearing resistance is 251.2 kN, governed by threaded bolt shear. Gross, net and block-tear screens exceed it. Full acceptance remains conditional on resolving the gusset maximum-edge-distance recommendation and justifying the two-row one-leg angle force-transfer model. Bolt-group strength alone does not establish full compliance of the proposed joint.

[p223] C095 Stainless steel plate girder with load stiffener

[p224] Actions and effective flange reserve

[p225] The simply supported 2500 mm girder carries a 440 kN midspan ULS point load. Use two 12 × 200 mm flanges, a 4 × 500 mm web, paired 12 × 98 mm transverse stiffeners at both supports and midspan, and 4 mm weld throats. Panel spacing is 1250 mm. The top flange is laterally restrained. Use hot-rolled grade 1.4462, , ,  N/mm² and the Third Edition factors.

[p226] Adopt full-depth stiffeners welded to both flanges with their ends held laterally; this design detail supports the manual’s minimum stiffener buckling length . Select the manual’s shear-buckling route including flange contribution, then verify stiffeners and welds [5, 5.4.3–5.4.5, 6.4.2].

[p228] The stainless parameter is . Web  and flange outstand  are within [5, Table 4.1].

[p229] For a conservative flange-only bending reserve, omit web bending strength and beneficial weld-toe deductions. Uniform compression outstand  exceeds welded Class 3 limit  when divided by thickness [5, Table 4.2]. Use  [5, Table 4.4]:

[p232] Shear lag cannot simply be ignored because  mm [5, 4.4.2]. Select the conservative elastic option [3, 3.3(1)a, Table 3.1], with no longitudinal stiffeners, ,  and .

[p233] The equivalent compression flange width is  mm; tension flange width is  mm. With centroids at  mm, their areas are 2326.19 and 2376.63 mm². Summation gives  mm,  mm⁴ and:

[p236] Thus flanges alone carry 275 kNm at utilization 0.56485. The web is Class 4 in bending, , but its bending contribution is unnecessary for this lower-bound route [5, Equation 4.29]. A lower elastic flange resistance is conservative when used in Equation 5.17.

[p237] Flange-induced web buckling satisfies [3, Equation 8.1]: with elastic , the limiting . Curling [5, 4.4.3; 2, Equation 5.3a], at yield stress, is approximately 0.027 mm, well below 5% of the 524 mm overall depth.

[p238] Shear buckling and simultaneous bending

[p239] Each panel has . With no longitudinal stiffeners [5, Equations 5.15–5.16]:

[p241] The stiffened-web threshold is  for  [5, 5.4.3], below 125. Therefore:

[p243] Since , select Equation 5.13b:

[p246] Web strength alone is insufficient. Include flange contribution [5, Equation 5.17] using the smaller equivalent width  mm, conservatively including local buckling and shear lag. Each outstand is below  mm. Retain the Third Edition coefficient 0.17:

[p249] Thus , and:

[p251] Total  kN is below the Equation 5.12a cap  kN. Utilization is .

[p252] Because , effective flanges can carry all longitudinal bending. The member is below the domain requiring the web bending/shear interaction penalty [5, Equations 5.21–5.23]. Flange contribution already includes the simultaneous bending reduction; no web bending strength is relied upon.

[p253] Load and support stiffeners

[p254] The middle pair carries 440 kN; each support pair carries 220 kN. For the middle pair [5, 5.4.5, Figure 5.6], effective attached-web width is  mm. Apply the same conservative welded-outstand reduction 0.978344 to the 98 mm stiffener wings. Then ,  mm², gross ,  mm⁴.

[p255] At  mm, use ,  for stiffener flexure [5, 5.4.5]. Check the out-of-web direction and conservatively screen the weak direction despite continuous restraint from the web. Torsion uses ,  [5, 5.3.4]. Conservatively omit warping stiffness:

[p259] All exceed 440 kN. Plate crushing is  kN, or 962.264 kN after the conservative local reduction.

[p260] At supports omit all attached-web credit, avoiding an assumed one-sided effective-web centroid. Conservatively ignore the 4 mm gap between wings. The bare pair has ,  mm², ,  mm⁴. At 375 mm length, weak  kN, , , so  kN > 220. Out-of-web flexural resistance is 962.264 kN; torsional resistance is approximately 792.8 kN. Thus the conservative weak screen governs.

[p261] The intermediate-stiffener stiffness condition [5, Equation 5.37], for , is  mm⁴. The plate-pair inertia  mm⁴ exceeds it. Equation 5.35 for an unloaded intermediate stiffener is not substituted for the actual 440 kN concentrated load.

[p262] Welds and conclusion

[p263] For stainless fillet welds take  [5, 6.4.2, Equation 6.12] and  N/mm². Gross girder inertia is  mm⁴. Flange/web shear flow is  N/mm; two 4 mm throats give 47.421 N/mm². A conservative full-web shear-yield transfer bound is  N/mm², also below weld resistance, covering more than elastic shear flow after post-buckling redistribution.

[p264] Use four vertical weld lines per stiffener pair. Conservatively deduct  from 500 mm, giving 492 mm effective length per line. Capacity is  kN > 440. Specify fitting or welds to transfer the load into both flanges and provide the adopted end restraint. All weld lengths exceed 40 mm and  mm [5, 6.4.2].

[p265] Conclusion. The trial passes shear, simultaneous bending, stiffener and weld checks, with governing girder shear utilization 0.9636, subject to the stated full-depth stiffener and end-restraint detail. The web alone is insufficient; the permitted flange contribution supplies the remaining shear resistance.

[p266] C096 Existing girder under concentrated load

[p267] Actions and local web resistance

[p268] Retain the 2500 mm span, grade 1.4462, two 12 × 200 mm flanges, 4 × 500 mm web, 4 mm weld throats, top-flange restraint and 12 × 98 mm support stiffeners. The new 110 kN ULS load acts at midspan without an intermediate stiffener. Support stiffener verification is expressly outside this task.

[p269] Use the Third Edition manual and the specified prEN 1993-1-5:2004 interaction. Material and factors remain , ,  N/mm², , . Reactions are 55 kN and maximum moment is  kNm.

[p270] Conservatively take the direct stiff bearing length  mm along the girder from the load plate, without extra dispersion through an unspecified plate height. Flange dispersion is included separately below [5, 5.4.4, Figure 5.5]. Require centred contact over at least this length across the web position.

[p271] Select load type a, one-flange load resisted by web shear toward the supports [5, Figure 5.4], with  mm:

[p274] Assume , hence select the nonzero branch [5, Equations 5.25–5.27]:

[p277] From [5, Equations 5.33–5.34]:

[p280] The branch is consistent. Equations 5.31–5.32 give ,  mm. Therefore [5, Equation 5.24]:

[p282] Local load utilization is .

[p283] Bending and draft 2004 interaction

[p284] The identical cross-section has the conservative effective-flange modulus established in C095,  mm³, including local flange reduction 0.978344 and elastic shear-lag factor 0.990261. Flanges alone give  kNm. No web bending credit is needed; flange-induced web buckling remains within the limit checked there.

[p285] Retain the 2004 draft definitions and interaction [3d, Equations 4.14, 6.14 and 7.2]. With zero axial force:

[p288] Both are below 1, and the edition-specific combined condition is:

[p290] The lower-bound modulus makes this an upper bound on the full effective-section bending utilization; omitting web bending strength cannot create an unconservative pass.

[p291] Shear and welds

[p292] With stiffeners at supports only, select the Third Edition Equation 5.14, rather than the intermediate-stiffener Equation 5.15. Its shear-buckling threshold  is below  [5, 5.4.3]:

[p294] Since this exceeds , Equation 5.13b gives  and:

[p296] No flange shear contribution is required. Since , no further bending reduction for shear is needed [5, Equations 5.21–5.23].

[p297] For the two 4 mm web/flange welds,  mm⁴ and  mm³ give  N/mm and longitudinal throat shear 11.8553 N/mm², below  N/mm² [5, 6.4.2].

[p298] The transverse load transfers in compression from flange to web. Adopt fitted flange/web contact at the loaded zone, consistent with the Section 5.4.4 bearing model. A different fabricated load path needs its own connection assessment. Over the effective length, design web compression is  N/mm², below  N/mm².

[p299] Conclusion. With the stated centred load-introduction and flange/web bearing detail, the girder passes: patch resistance 116.97 kN, patch utilization 0.9404, and draft-2004 force-plus-bending interaction 1.0534 < 1.4. Web shear and longitudinal weld transfer also pass. Support stiffeners have not been reverified, as instructed.

[p300] References

[p301] [1] EN 1993-1-1:2005, first-generation general rules and rules for buildings. Sections 3.2, 5.2–5.5, 6.2–6.3; Tables 5.2 and 6.1–6.4. Recommended resistance factors are explicitly selected where no National Annex is supplied.

[p302] [2] EN 1993-1-3:2006, including AC:2009, cold-formed members and sheeting. Sections 5.1–5.5, 6.1–6.2; Table 6.3. Standard copy.

[p303] [3] EN 1993-1-5:2006, plated structural elements. Sections 3.1–3.3, 4.4, 5.1 and 8; Tables 3.1, 4.1–4.2. Used for local plate buckling and general shear-lag/flange-induced buckling rules referenced by the stainless manual.

[p304] [3d] prEN 1993-1-5:2004, designated draft edition for C096. Equations 4.14, 6.14 and Section 7.2, Equation 7.2: . The requested draft interaction is retained.

[p305] [4] EN 1993-1-8:2005, design of joints. Sections 2.2, 3.4–3.10, 4.5, 4.11, 4.13; Tables 3.3, 3.4, 3.8 and 4.1. Bolt, weld, net-section and block-tearing rules.

[p306] [5] Design Manual for Structural Stainless Steel Third Edition, Euro Inox and SCI, 2006, Part I Recommendations. Tables 2.1, 3.1, 3.3, 4.1–4.4, 5.1, 6.1; Sections 3.2.4, 4.4, 4.6–4.7, 5.3–5.4, 6.2–6.4. Manual equation numbers refer to this edition. Third Edition. The general recommendations, rather than Part II worked examples, form the design basis.

[p307] [6] Access Steel SN003b NCCI Elastic Critical Moment for Lateral Torsional Buckling, Sections 1–2 and Table 3.2. General elastic theory, load-height treatment and fork-supported UDL coefficients. Guidance.

[p308] [7] SCI P363 Steel Building Design Design Data, 2015 reprint, equal-angle geometric property table B-47. Property tables.

[p309] [8] EN 10025-2, Tables 7–8, thickness-dependent S235, S275 and S355 strengths, used through EN 1993-1-1, 3.2.1(1)a.

[p310] [9] ISO 898-1, M16 coarse-thread nominal tensile stress area 157 mm²; EN ISO 3506-1, austenitic stainless fastener property class 50. Stainless strengths and shear coefficient also follow the manual’s Table 3.3 and Equation 6.9.

[p311] [10] ArcelorMittal section properties, HE 340 B and IPE 450 rows. Dimensions, area, inertias, torsion, warping and plastic modulus. Catalogue; IPE property table.


Table 1


No | Case | Subject

41 | C075 | Effective properties of an unequal-flange lipped channel

42 | C076 | Back-to-back channel wall stud

43 | C078 | Cold-formed portal column under compression and bending

44 | C085 | Double-angle tension member and connections

45 | C086 | HEB 340 internal column

46 | C088 | IPE 450 frame beam under a top-flange load

47 | C091 | Stainless steel CHS column

48 | C094 | Staggered stainless steel angle connection

49 | C095 | Stainless steel plate girder with a load stiffener

50 | C096 | Stainless steel girder under a new concentrated load


Table 2


Dimension or factor | Intersection model | Rounded midpoint geometry

Web, mm | 149.040 | 147.001

Compression flange, mm | 46.040 | 44.001

Tension flange, mm | 40.040 | 38.001

Each lip, mm | 15.520 | 14.501

Corner factor or offset |  |  mm


Table 3


Iteration | ψ | kσ | ρw | bc, mm | z centroid, mm

1 | −0.858684 | 20.4223 | 0.623350 | 80.1857 | −11.7900

2 | −0.725268 | 17.5164 | 0.578109 | 86.3866 | −12.7964

3 | −0.706204 | 17.1295 | 0.571827 | 87.3518 | −12.9380

11 converged | −0.703138 | 17.0680 | 0.570822 | 87.5091 | −12.9607


Table 4


Property | Gross section | Effective bending section

Area, mm² | 250.560 | 192.233

Iy, mm⁴ | 823235 | 627420

Iz, mm⁴ | 67648.6 | 49719.3

Iyz, mm⁴ | 18538.1 | −1406.30

Principal major inertia, mm⁴ | 823689 | 627424

Principal minor inertia, mm⁴ | 67194.0 | 49715.9

Principal rotation | −1.40461° | +0.13947°


Table 5


One channel calculation | Numerical selection or substitution | Result

Flange slenderness |  | 0.719404

Flange reduction |  | 0.964953

Each flange edge strip |  | 18.7394 mm

Lip ratio | , Equation 5.13c | kσ = 0.563711

Lip slenderness | 0.711477 < 0.748 | ceff = 14.42 mm

Corrected stiffener area and inertia | L-shaped strip summation | 36.9685 mm²; 722.719 mm⁴

Stiffener centroid | Area weighted distance from web | 33.5449 mm

Spring stiffness | Equation 5.10b with kf = 1 | 0.311627 N/mm²

Critical stress |  | 372.058 N/mm²

Distortional slenderness |  | 0.969904

Distortional reduction |  | 0.768759

Reduced thickness |  | 0.891761 mm


Table 6


Mode | Ncr, kN | Slenderness | Phi | Chi | Nb,Rd, kN

Major flexure a | 428.489 | 0.506454 | 0.660425 | 0.922258 | 101.361

Minor flexure b | 42.3413 | 1.61112 | 2.03774 | 0.304376 | 33.4525

Torsion b | 76.6762 | 1.19723 | 1.38621 | 0.479630 | 52.7138


Table 7


Distortional calculation | Compression | Bending

Opposite flange factor kf | 1 | 0

K, N/mm², Equation 5.10b | 0.399569 | 0.562298

Critical stress, N/mm², Equation 5.15 | 357.858 | 424.519

Slenderness, square root of 350 / stress | 0.988960 | 0.907999

Chi d, Equation 5.12b | 0.754982 | 0.813517

Reduced thickness, mm | 2.23475 | 2.40801


Table 8


Iteration | Psi | k sigma | Rho w | beff,w, mm | z centroid, mm

1 | −0.952820 | 22.6822 | 0.844691 | 150.112 | −9.38516

2 | −0.897377 | 21.3302 | 0.819521 | 149.895 | −10.3065

12 converged | −0.885908 | 21.0580 | 0.814370 | 149.858 | −10.4975


Table 9


Mode | Ncr, kN | Slenderness | Phi | Chi | Nb,Rd, kN

Major flexure | 8002.27 | 0.293163 | 0.552754 | 0.979085 | 673.366

Minor flexure | 802.994 | 0.925463 | 1.05157 | 0.644793 | 443.456

Torsion | 1372.77 | 0.707809 | 0.836824 | 0.779281 | 535.951


Table 10


Pair | Ag, mm² | Anet, mm² | Npl,Rd, kN | Nu,Rd, kN

2L50 × 50 × 5 | 960 | 780 | 225.600 | 157.248

2L60 × 60 × 6 | 1382 | 1166 | 324.770 | 235.066


Table 11


Mode | Curve | Slenderness | Phi | Chi | Nb,Rd, kN

Major flexure | b | 0.381869 | 0.603829 | 0.933205 | 5502.23

Minor flexure | c | 0.742760 | 0.908822 | 0.698068 | 4115.84

Torsion | c | 0.577794 | 0.759482 | 0.798467 | 4707.80


Table 12


Modes per field | Critical load factor alpha | Mcr, kNm

4 | 1.288602 | 134.2294

8 | 1.287555 | 134.1204

12 | 1.287522 | 134.1169

20 | 1.287518 | 134.1164

30 | 1.287517 | 134.1164


Table 13


Bolts m | Demand, kN | L-block resistance, kN | Resistance / demand

2 | 62.800 | 130.329 | 2.0753

3 | 94.200 | 144.185 | 1.5306

4 | 125.600 | 178.826 | 1.4238

5 | 157.000 | 192.683 | 1.2273

6 | 188.400 | 227.324 | 1.2066

7 | 219.800 | 241.180 | 1.0973

8 | 251.200 | 275.821 | 1.0980


Table 14


Middle stiffener mode | Ncr, kN | Slenderness | Chi | Resistance, kN

Weak flexure screen | 1478.29 | 0.890181 | 0.605876 | 645.222

Out-of-web flexure | 105695 | 0.105277 | 1.000000 | 1064.94

Torsion | 2988.72 | 0.626061 | 0.823767 | 877.262