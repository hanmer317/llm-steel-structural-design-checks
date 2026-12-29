[p1] ACC New24 Generation Level — Batch 2

[p2] English worked solutions · Questions 11–20 · First-generation Eurocodes

[p3] This batch follows the supplied ACC_New24_Generation_Level_Task_Prompts file. Actions described as design actions are not factored again. Dimensions are in mm and stresses in N/mm² unless stated otherwise. Calculations retain unrounded values. References identify general rules and property tables; case-specific worked answers are not used.

[p4] C106 — Question 11: column bearing splice

[p5] 1 Actions, properties and continuity

[p6] Use BS EN 1993-1-8:2005, 6.2.7.1 for bearing splices, Table 3.4 for bolts, 6.2.4/Table 6.2 for T stubs and 4.5.3 for welds. SCI P358, 6.1–6.3 discusses alignment and stiffness. Its empirical hollow-section tension-splice rules are not automatically applicable to this open I-section.

[p7] SCI P363 UKC tables give:

[p8] The 16 mm S275 plates have ,  (EN 10025-2 thickness bands). Bolts have ,  mm². Use  and bolt/weld . Retain ordinary resistance factors for tying as a conservative choice; no accidental-action enhancement is credited.

[p10] For the upper shaft, ,  MPa, giving extreme stresses 173.09 and 206.50 MPa. The lower extremes are 109.28 and 126.32 MPa. Both remain compressed.  mm is below the upper kern limit  mm. No persistent/transient net tension occurs.

[p11] The 600 mm position is the usual near-floor location discussed in P358, 6.1; it does not independently prove rotational stiffness. The lower shaft has larger stiffness about both axes. Full-contact preparation and an unbroken compression path are required; the splice is not introduced as a pin in the column model. As the plate verification below fails, unconditional stiffness/continuity certification is not justified from the stated detail.

[p12] 2 Compression, moment and horizontal shear

[p13] The shaft/end-face elastic checks pass:  and  MPa. Compression and the small moment transfer by prepared bearing. These stress checks alone do not prove redistribution through plates between unequal I-section footprints. The conservative plate check below prevents overall acceptance.

[p14] Clause 6.2.7.1(14) also requires splice material to transmit at least  kN. The numerical tie demand, 460 kN, is larger. Friction is excluded from horizontal-shear resistance, in accordance with 6.2.7.1(11).

[p15] For threads in a single shear plane (Table 3.4):

[p17] All edges exceed  mm; pitches exceed  and  mm (Table 3.3). Both plate directions give , :

[p19] Group shear resistance is  kN > 8 kN; demand is 2 kN per bolt. Both cap and base plate bearing checks pass.

[p20] 3 Bolts, punching and plate tying resistance

[p21] Take the largest single-floor design force as the vertical-tie demand,  kN (EN 1991-1-7, A.6).

[p23] For ordinary heads, conservatively take a 30 mm bearing diameter and ignore washers:

[p25] Adopt a conservative web-supported T-stub model for each plate, ignoring the helpful column-flange restraint. The two bolt columns are either side of the web; all four bolts form the tension group. Use the upper depth 254.1 mm as its effective supported length, and the prescribed 314.5 mm effective length for the lower plate. No unsupported extension is credited.

[p26] For an initial 6 mm leg weld,  mm. The T-stub lever deduction is approximately  mm:

[p28] Apply all three EN 1993-1-8 Table 6.2 modes:

[p30] For example, lower Mode 2 is  N. Both plates fall below 460 kN in this model. A refined yield-line/component model that credits the flange restraints could give a larger resistance, but that increase is not assumed.

[p31] 4 Weld selection and final verification

[p32] Conservatively use only the two upper clear-web weld lengths adjacent to the bolt columns:  mm. With  (Table 4.1), a 6 mm leg weld gives horizontal-shear resistance:

[p34] Its transverse tie resistance is  kN, fractionally below 460. Select an 8 mm continuous leg weld,  mm. The same effective length then gives 499.80 kN shear resistance and 612.12 kN tie resistance. Use the same weld around the whole column perimeter; the lower clear-web length is larger and does not govern.

[p35] The 8 mm weld decreases the T-stub lever  by another 1.6 mm. The upper Mode 1 becomes  kN, still below 460. Increasing the weld therefore does not resolve the plate check.

[p36] Conclusion. Bolts, punching, shaft/end stresses and the selected 8 mm weld pass their developed checks. The 16 mm plates are not verified under the declared conservative T-stub model. A substantiated plate/stiffness model or revised plate detail is required before declaring the complete splice adequate.

[p37] C016 — Question 12: two-sided beam end plates

[p38] 1 Table route and compatibility

[p39] Use SCI P358, 4.5, partial-depth end-plate Checks 1–10, with BS EN 1993-1-8. Adopt , bolt/weld , and the UK cross-section fracture factor 1.1 where P358 Checks 9/10 specify it. Webs and plates use , .

[p40] P358 Table G.4 gives these standard single-notch entries:

[p41] The smaller actual plate, 200 × 10 at 140 mm gauge, differs from the standard entry and needs the detailed checks below. The larger detail matches. Both demands are below the table resistance; notch lengths 120 and 110 mm are below 182 and 174 mm. Table G.1 defines the notch-length convention, including the allowance for plate thickness.

[p42] The standard S275 minimum supporting thicknesses are 3.7 and 3.9 mm at full table resistance. A conservative two-sided screen gives  mm < 13.1 mm. Because the connections are unequal and the smaller gauge differs, confirm the supporting web directly.

[p43] P363 gives  for the smaller beam and  for the larger. The support has , , , .

[p44] 2 Detailing, welds and procedure applicability

[p45] Plate heights are  and  mm, exceeding  and 319.86 mm. Transverse edges are  mm. All edge/pitch dimensions satisfy EN 1993-1-8 Table 3.3. The 50 mm notch clears the largest  mm. The specified lower-flange chamfer clears the smaller beam’s bolts.

[p46] P358 Check 2 requires  for S275 webs. The 6 mm leg weld has  mm > 3.80 and 4.04 mm. Its double-line shear resistance is:

[p48] Checks 4–6 and 8–10 apply. Check 7 is excluded because both beams are restrained against LTB. Tying Checks 11–15 have no supplied demand and lie outside this ULS shear task. Checks 3 and 16 are not applicable in the procedure. No separate classification is imposed on the short notches, as instructed.

[p49] 3 Supported webs and notches

[p50] P358 Check 4 uses :

[p52] These reproduce the table’s rounded 394/621 kN. For notch bending, conservatively omit root fillets and form the remaining tee from the bottom flange and web. Remaining depths are  and 483.1 mm. From the bottom face:

[p54] Use the parallel-axis theorem and :

[p55] For the last row use P358 Check 5:  and . Both shears exceed half this resistance, so:

[p57] The reduction quantities are 0.04493 and 0.14901, giving  and 139.84 kNm. Each beam uses its own clear notch length:

[p59] Both pass. For local stability (Check 6), , and  and 52.78 are both below the S275 threshold 54.3. The permitted notch length is therefore : 120 < 412.8 and 110 < 533.1 mm.

[p60] 4 Bolts and end-plate failure paths

[p61] A threaded M20 8.8 bolt has  kN. P358 Check 8 includes a 0.8 allowance for accompanying tension. Group resistances are  and  kN.

[p62] Plate bearing coefficients are  and :

[p64] Demands are 42.50 and 45.83 kN per bolt. Thus the reduced bolt shear controls each group, and both groups pass.

[p65] P358 Check 9 requires gross shear, net rupture and the two symmetric outer block paths:

[p69] Both heights exceed  mm; the short-plate half-tension block branch and additional in-plane-bending branch are excluded by the procedure.

[p70] 5 Supporting web with both connections

[p71] Use P358 Check 10 for two supported beams. The given four-row boundary distances give ,  mm. The two additional rows reduce physical lower clearance by 140 mm, leaving it above 70 mm.

[p72] For the full six-row region:

[p74] Per vertical shear plane,  kN, against  kN. Even assigning all 445 kN to the shorter four-row region passes its 769.56 kN gross / 794.97 kN net resistances.

[p75] Supporting-web bearing has , :

[p77] At a shared bolt,  kN < 174.15 kN. Both connection forces are included. The support’s global span loading is not supplied; this is the requested local connection check.

[p78] Conclusion. The fixed plates, bolts and 6 mm welds pass the developed ULS checks, including unequal two-sided loading and separate notch lengths.

[p79] C046 — Question 13: SHS tension member and tee

[p80] 1 Properties, factors and detailing

[p81] Use EN 1993-1-1, 6.2.3; EN 1993-1-8, Table 3.4, 3.10.2 and 4.5.3; and SCI P363 property/bolt/weld tables. The 100 × 100 × 6.3 hot-finished SHS has  mm²,  mm⁴ and  mm³. The 127 × 152 × 21 UKT has , , , ,  mm; its bolt-region web is trimmed to the specified 120 mm.

[p82] Use S355 , , , UK net-fracture , and bolt/weld . For M20 8.8, , , . Edges 30 > 26.4 mm, end 40 > 26.4 mm and transverse pitch 60 > 52.8 mm satisfy Table 3.3.

[p83] 2 SHS and tee resistance

[p85] Apply the prescribed 2.5:1 spread through the tee flange, ignoring its root:

[p87] Credit two directly loaded SHS walls only:  mm² and  kN > 140.

[p88] At the tee bolt section:

[p90] For block tearing use the connection factor  from EN 1993-1-8, distinct from the UK member net-fracture factor. For the symmetric two-bolt block,  mm² and  mm². EN 1993-1-8, 3.10.2 gives:

[p92] The two outer paths have the same transverse ligament  mm. Check also a conservative eccentric single-bolt outer block:

[p94] 3 Bolts

[p95] The critical tee-web coefficients are , :

[p97] Threaded shear resistance is  kN. The group is controlled by  kN > 140. Demand is 70 kN per bolt. Bearing in the unspecified mating component requires an equally adequate detail; its dimensions are not invented.

[p98] 4 Fixed 6 mm weld: separate methods

[p99] The throat is  mm. Although continuous all round, conservatively credit only  mm. Each length exceeds  and 30 mm. Continuous returned welds have no unwelded-end deduction. Use S355 .

[p100] The simplified method, 4.5.3.3, gives:

[p102] Thus : the fixed weld fails the simplified method.

[p103] For the directional method, force is transverse to the effective weld lengths.  N/mm, so  MPa, . Clause 4.5.3.2 requires:

[p106] Equivalently  kN. Utilization is 0.824: directional method passes. This permitted alternative is adopted explicitly.

[p107] 5 Toughness and Blue Book comparison

[p108] Use the supplied 95 kN toughness action:

[p110] For internal steelwork use −5°C. Radiation and elevated strain-rate adjustments are zero; hot finishing introduces no cold-forming penalty. Adopt welded-moderate detail, , because no exceptional hard point or severe long attachment is specified.

[p111] SCI ED007, 2.3 and Appendix A Table A.1 / PD 6695-1-10 incorporate these adjustments. Conservatively round stress ratio up to 0.15, selecting column 5. S355 J0 has limiting thickness 67.5 mm > 6.3 mm. Select S355J0H as the minimum hot-finished SHS quality; S355J2H also satisfies it. A generic JR thickness row does not justify specifying an unavailable S355JRH grade. Tee subgrade is outside scope.

[p112] P363’s SHS tension table gives approximately 824 kN, matching 823.60. Its M20 8.8 shear table gives 94.1 kN. Its weld table / Note 11.2 gives approximately 1.01 kN/mm longitudinal and 1.24 kN/mm transverse for a 4.2 mm throat, reproducing 138.8 and 170.0 kN on 137 mm. Bearing uses the actual edges/end distance, not a maximum-bearing table value.

[p113] Conclusion. The member, spread connection, tee, block paths and bolts pass. The 6 mm weld is accepted by the directional method; the simplified method fails. The separate outcomes must remain visible.

[p114] C066 — Question 14: hybrid welded girder

[p115] 1 Actions, material strengths and class

[p116] Use EN 1993-1-1, 6.2 and 6.3.2.2, and EN 1993-1-5, Sections 3–5, 7 and 8. UK resistance factors are . Select S460N to EN 10025-3 for the unspecified S460 delivery condition: at 20 mm,  MPa. The 12 mm S355 web has  MPa. Apply this thickness basis consistently.

[p118] Clear web depth . Flange outstand , , . The flange exceeds Class 2 , but is below Class 3 . The web ratio is 121.67, above even the bending Class 3 limit . Use a Class 4 effective section.

[p119] The hybrid ratio  satisfies EN 1993-1-5, 4.3(6). Cap web stress at 355 MPa, and use flange-strength epsilon in its effective-width calculation.

[p120] 2 Flange shear lag and plate buckling

[p121] Since  mm, assess shear lag (3.1). There are no longitudinal stiffeners, so , . Table 3.1 gives:

[p123] Adopt the conservative elastic shear-lag option in 3.3(1)(a). With junction stress  MPa, Figure 3.3 gives  MPa at the free edge, and .

[p124] For flange buckling,  and . The outstand reduction , so . Combine this with the conservative elastic shear-lag area:

[p126] Apply the same shear-lag area reduction to the tension flange. The web effective compression width and neutral axis are solved together using 4.4/Table 4.1.

[p127] 3 Hybrid equilibrium stress-block iteration

[p128] Let  at gross mid-depth, with compression positive above neutral axis . Flange centroids are at ±740 mm. Set the upper flange to 440 MPa:

[p130] For plate buckling use the underlying elastic ratio , where , . For :

[p133] Retain the full tension web, the compression strip  next to the top flange and strip  next to the neutral axis. Iterate:

[p135] The converged values are , , , , , , ,  mm. Flange stresses are +440.00 and −398.53 MPa;  MPa/mm.

[p136] The retained web intervals are ,  and  mm. Their forces are −1619.317, +371.693 and +917.101 kN. The flange resultant is +330.523 kN, balancing the web’s −330.523 kN.

[p137] Integrate . The three web moment contributions are 804.648, 68.335 and 570.234 kNm; total 1443.217 kNm. Flanges contribute 4946.066 kNm:

[p139] This development includes local buckling, shear lag, the neutral-axis shift and web yielding. A single effective modulus multiplied by 440 MPa without the web stress cap would not represent this hybrid section.

[p140] 4 Lateral-torsional buckling

[p141] Adopt fork supports: lateral translation and twist restrained, minor-axis end rotation and warping free; . Use the stated non-destabilizing load line. Gross rectangular elastic properties are:

[p142] For example, , and . With ,  MPa and the SN003b simply supported UDL factor :

[p144] Use the general LTB method, EN 1993-1-1, 6.3.2.2. A welded section with  uses curve d,  (Table 6.4). Use the characteristic hybrid effective-section resistance  kNm:

[p147] LTB utilization is 0.908. Elastic buckling uses gross stiffness; strength and member slenderness use the hybrid effective-section resistance.

[p148] 5 Shear and flange-induced buckling

[p149] For transverse stiffeners at supports only, use EN 1993-1-5, 5.3(3), equation (5.5):

[p151] For non-rigid end posts, Table 5.1 gives . Ignore helpful flange shear contribution:

[p153] The shear ratio is 0.757. Maximum moment occurs at zero shear. Where  kN,  m and  kNm. In the higher-shear region, the section-bending ratio is below 0.231. Bounding the Section 7.1 interaction addition conservatively by  gives a total below 0.496, so interaction does not overturn the result.

[p154] For flange-induced buckling, 8(1), equation (8.1), use  for the effective elastic bending route:

[p156] Conclusion. The developed effective-section, LTB, shear and flange-induced buckling checks pass. LTB governs. End-stiffener connection design is not defined by the supplied dimensions and is not added to this member assessment.

[p157] C107 — Question 15: stainless stair channel

[p158] 1 Partial-span loading and analysis

[p159] Use the Design Manual for Structural Stainless Steel, third edition, Sections 4–5 and Appendices B–C, with first-generation Eurocodes. Adopt two supporting stringers, allocating half the 2.2 m stair width to this channel: tributary width 1.1 m. If the full stair width belongs to one channel, the stair-load actions require recalculation.

[p160] For , the A–C stair line load is  kN/m. The separate full-span self-weight is  kN/m. With ,  m:

[p162] On A–C,  and . Thus  kN,  m and  kNm. At C,  kNm.

[p163] On the 2.7 m unrestrained segment, with  measured from C:

[p165] Its maximum is , not the larger whole-span maximum.

[p166] 2 Material, geometry and effective properties

[p167] No corner radii are given. Adopt sharp-corner rectangles: 190 × 5 web and two 75 × 5 flanges. This is an explicit nominal model, not a certified manufacturer’s section. Use 1.4401 , , ,  MPa,  (Manual 3.2.4/Table 2.1).

[p168] Gross calculated properties are  mm², ,  mm⁴,  and  mm³. The centroid is 17.941 mm from the outside web face. The prescribed self-weights remain 0.13 and 0.128 kN/m; calculated area is not used to replace them.

[p169] With , the web bending ratio 38 is below Class 1 . The compression outstand ratio  exceeds the cold-formed Class 3 limit  (Manual Table 4.2). The section is Class 4.

[p170] For a cold-formed outstand, Manual 4.4.1 gives:

[p172] The effective compression flange width is  mm. Keep the full tension flange and web. The resulting area is 1674.051 mm², centroid 98.489 mm above the bottom face,  mm⁴ and  mm³.

[p173] Shear lag is negligible:  mm (Manual 4.4.2). For curling, EN 1993-1-3, 5.4, equation (5.3a), gives . Even using , ,  gives approximately 0.024 mm, below  mm.

[p174] 3 Cross-section and segment stability

[p176] Using conservative web shear area  mm²,  kN. The 10.33 kN demand is below half this; no shear reduction of moment resistance is required. The web slenderness is also below the Manual 5.4.3 unstiffened shear-buckling trigger.

[p177] For C–B adopt the supplied conservative . B’s approaching full fixity is not credited further. Fork lateral/twist restraints are assumed at both ends. For the equal-flange channel, the vertical shear-centre ordinate and Appendix B parameter  are zero; its horizontal shear-centre offset remains.

[p178] Using centreline dimensions ,  mm:

[p180] Integrating sectorial coordinates gives

[p182] The load line across the channel width is not specified. Assume the support arrangement transfers the vertical resultant through the shear centre or separately equilibrates its torsion. An unbalanced transverse offset requires an additional torsion check; symmetry does not remove it.

[p183] Calculate the actual-segment elastic critical moment using the energy equations underlying Manual Appendix B. Expand  and twist  in ; use elastic terms , , and coupling . Thirty sine terms with Gaussian integration give  kNm relative to the maximum segment moment.

[p184] The uniform-moment value is 25.018 kNm, so , close to the Appendix B triangular-end-moment value 1.77. The actual self-weight curvature is retained. Manual 5.4.2 uses  and  for cold-formed sections:

[p187] 4 Secant modulus and deflection

[p188] Use :  kN/m on A–C, with full-span  kN/m. The maximum SLS moment is 4.41012 kNm. At this low stress the stress-dependent outstand slenderness is below its reduction threshold, so the full flange and gross  may be used for SLS.

[p189] Apply the prescribed equal tension/compression flange stress:  MPa. Appendix C Table C.1 gives the conservative longitudinal 1.4401 exponent :

[p191] Both flange secant moduli are equal, so their average is 199976 MPa. For the partial UDL, with N/mm and mm units:

[p193] where  and  follows from . This gives 3.1752 mm stair-load maximum at  mm. Full-span self-weight gives  mm at midspan.

[p195] The separate maxima occur at different positions; their sum is an approximate upper bound, not an exactly coincident deflection.

[p196] Conclusion. The nominal geometry and declared load-line model pass section strength, LTB and deflection. Tributary width, corner geometry and torsion transfer are explicit conditions of this result.

[p197] C097 — Question 16: stainless RHS at ambient and R30

[p198] 1 Eccentricity, support model and actions

[p199] Use the Stainless Steel Design Manual, third edition, Sections 4, 5 and 7. The load lies 90 mm outside the narrow face along the 100 mm depth direction:

[p201] The base is pinned; the top is restrained against lateral translation. The upper end couple is , with a triangular first-order moment diagram: zero at the base and  at the top. Do not impose a constant moment.

[p203] For fire, use prescribed :  kN,  kNm.

[p204] 2 Geometry and ambient member resistance

[p205] No corner radii are supplied. Adopt conventional cold-formed RHS radii ,  mm, explicitly as an additional assumption. Subtract the exact rounded 88 × 38 inner rectangle from the rounded 100 × 50 outer rectangle. Strip integration gives:

[p208] Use , , , . Even conservative ratios ,  are below the uniform-compression Class 1 limit  (Manual Table 4.2). The section is Class 1 at ambient and in fire.

[p209] Conservatively take  mm. The cold-formed hollow-section curve has ,  (Manual Table 5.1):

[p211] Thus  kN,  kN, and  kNm. With the preset , Manual equation (5.40) gives:

[p213] The closed RHS has no earlier open-section torsional mode. A conservative uniform-moment elastic LTB estimate exceeds 100 kNm, so ; Manual 5.4.2 permits LTB to be discounted. Section axial-plus-moment utilization is below the member interaction.

[p214] 3 Independent heating integration

[p215] Use initial steel 20°C, , convection 25 W/(m²K), resultant emissivity 0.2, configuration 1, density 7850 kg/m³ and  seconds. Rounded outside perimeter is  mm, giving  m⁻¹. There is no convex-hollow-section shadow reduction.

[p216] Manual 7.3.2 / EN 1993-1-2 Annex C gives:

[p218] Use equation (7.34) with start-of-step gas and steel temperatures:

[p220] After 900 steps, °C. Retain this temperature for interpolation; report 801.6°C. Constant heat capacity and carbon-steel strength reductions are not substituted.

[p221] 4 Elevated-temperature material properties

[p222] Interpolate the 800/900°C 1.4401 entries in Manual Table 7.1 / EN 1993-1-2 Table C.1:  are  and . The interpolation fraction is 0.0159279:

[p224] Hence  MPa,  MPa,  MPa. Manual equation (7.1) gives:

[p226] For the stress-strain definition, Table C.2 gives  and ultimate strain 0.20 in this interval:  MPa. The proof-strain coordinate is approximately .

[p227] 5 Fire buckling and interaction

[p228] Use . Manual 7.4.3 retains ambient curve coefficients and multiplies slenderness by :

[p231] With Class 1 bending and LTB discounted, Manual 7.4.4 permits  for moment resistance:  kNm. Take no non-uniform-temperature enhancement.

[p232] The original triangular end-moment diagram has , so Table 7.3 gives . Equations (7.28)–(7.29):

[p235] Equation (7.24) then gives:

[p237] Even conservatively using proof strength for bending gives utilization below 0.65.

[p238] Conclusion. The declared rounded-corner RHS model passes ambient and R30 combined loading. The thermal result is independently integrated with the stated 2 second, start-sampled scheme. Actual corner dimensions or a different thermal discretization require consistent recalculation.

[p239] C055 — Question 17: welded hollow-section roof truss

[p240] 1 Coordinates and loading

[p241] Use the prescribed pin-jointed axial model.  mm and  mm. Preserve the 30° diagonals using  mm and  mm. Bottom panel lengths are 3751.289 / 6497.423 / 3751.289 mm, consistent with rounded labels.

[p242] Permanent roof/services load is 0.90 kN/m². The 0.60 kN/m² variable load is maintenance, not snow. Adopt the conservative fundamental equation (6.10), , permitted by EN 1990 and its UK NA:

[p244] Apply  downward at B, D, G and  kN at A/H. Total is 177.66 kN;  kN, . Treat the 0.90 kN/m² as the supplied permanent-load basis; no extra self-weight is added to the prescribed nodal loading.

[p245] 2 Analysis and section selection

[p246] For each member assemble , , into a 14 × 14 matrix. Restrain  and solve. With seven nodes and eleven members,  for the stable determinate truss. Positive axial force denotes tension.

[p247] Select S355J2H hot-finished SHS to EN 10210, using P363 properties:

[p248] Use , , . With , all ratios are below uniform-compression Class 1  (EN 1993-1-1 Table 5.2). Use the supplied  joint-to-joint length for every compressed member in each checked direction; external out-of-plane stability is provided as stated.

[p249] 3 Member forces and resistance

[p250] Hot-finished SHS use curve a,  (Table 6.2):

[p253] No holes occur in the welded tension members; yielding governs over the unreduced net-fracture expression.

[p254] For the top chord,  kN, , . For BC/EG, , ,  kN. CD/DE are tensile under this gravity load, so their longer lengths do not attract a compression reduction.

[p255] 4 Serviceability with independent virtual-work check

[p256] Use  kN/m²:  kN at B/D/G and 15.75 kN at A/H. Because the load pattern is unchanged, .

[p257] The selected-area stiffness model gives vertical displacements A=0, B=−27.318, C=−27.943, D=−28.179, E=−27.943, G=−27.318, H=0 mm. Reproduce the D displacement with a unit downward load at D:

[p259] Use N and mm units in the sum:  mm, agreeing with the stiffness solution.

[p261] Conclusion. Selected members pass axial strength/buckling and deflection. Top-chord compression governs ULS. Detailed node/weld design and whole-building stability are outside scope.

[p262] C008 — Question 18: S355 UKC beam

[p263] 1 Supplied actions, length and properties

[p264] The governing absolute moment is the A hogging value,  kNm, not the 320 kNm sagging value. Maximum shear is 225 kN. Intermediate bottom-flange loads give no LTB restraint, so  mm. End connections provide the supplied fork LTB conditions despite their in-plane moment resistance.

[p265] P363 UKC properties for 305 × 305 × 97 are , , , , ,  mm², ,  mm⁴, ,  mm³. S355 has  for  mm. Use UK .

[p266] 2 Classification, shear and bending

[p267] With , flange ratio  exceeds Class 2  but is below Class 3 . Web bending ratio 24.9 is below . Thus the section is Class 3 because of the flange, requiring the elastic modulus.

[p268] The unstiffened web ratio 24.9 is below the 6.2.6(6) shear-buckling trigger  with UK . No separate shear-buckling resistance calculation is needed.

[p269] EN 1993-1-1, 6.2.6(3)(a), gives:

[p272] Since 225 <  kN, no shear-induced bending reduction is required (6.2.8). The Class 3 moment resistance is:

[p274] 3 Direct LTB calculation

[p275] Use the supplied elastic results for this section and support model. The moment-distribution factor is .

[p276] Adopt 6.3.2.3 and the UK NA rolled-section method: curve b,  for , , . P363 Note 8.1 gives the UK distribution modification :

[p280] Apply both caps: .

[p282] 4 Blue Book verification and scope

[p283] P363 S355 tables give approximately  kN and  kNm. The small bending difference arises from displayed property rounding. The table also classifies this S355 section as Class 3.

[p284] On printed page D-95, at 9.0 m,  kNm for  and 416 kNm for 1.35. Choose the conservative available factor 1.13 because : . No resistance interpolation is needed. Both methods pass.

[p285] The B/C concentrated loads and support reactions activate applicability of EN 1993-1-5 Section 6 transverse-force/bearing provisions. Bearing lengths/details are not supplied and detailed resistance is explicitly outside this task. This observation does not shorten the 9000 mm LTB length. Vertical deflection and full-frame reconstruction are also excluded.

[p286] Conclusion. The fixed S355 UKC passes the supplied ULS envelope for shear, Class 3 bending and LTB.

[p287] C006 — Question 19: S275 UKB beam

[p288] 1 Characteristic actions and UK combinations

[p289] The two variable point loads belong to the same correlated variable action; neither is reduced as an independent accompanying action. Explicitly adopt the ordinary non-storage floor value  from EN 1990 UK NA Annex A1. The precise occupancy is unspecified, so this is a stated selection rather than a supplied fact.

[p290] For the UK alternatives (6.10a)/(6.10b), use . The numerical developments are:

[p293] The C loads are half the B loads:  and  kN.

[p294] The given 3.7 / 140 / 70 loads are rounded 6.10b values. The 6.10a UDL is larger, so larger 6.10b point loads alone do not prove that combination controls every frame response. As instructed, verify the member using the supplied upstream moment/shear envelope; full-frame combination reconstruction is outside scope.

[p295] That envelope gives  kNm absolute maximum at A, compared with 223 at D and sagging 134/78 at B/C. Maximum shear is 137 kN. Bottom-flange point loads do not restrain LTB:  mm.

[p296] 2 Section, classification and resistance

[p297] P363 properties of 457 × 191 × 67 UKB are , , , , ,  mm², ,  mm⁴, ,  mm³. Use , .

[p298] With , flange ratio 6.34 <  and web bending ratio 48.0 < . The section is Class 1 (Table 5.2).

[p299] For shear buckling, 48.0 < , so no separate unstiffened-web shear-buckling check is triggered. The shear area is:

[p302] Since 137 < 324.97 kN, no shear reduction of bending is required.  kNm > 260; utilization 0.643.

[p303] 3 Direct LTB calculation

[p304] The supplied elastic values give . End restraints prevent lateral displacement and twist while allowing minor-axis rotation and warping.

[p305] Use the UK rolled-section method, 6.3.2.3. Here , so curve c has , with , :

[p307] The UK modification is  and .

[p310] 4 Blue Book check and applicability

[p311] P363 gives approximately  kNm and  kN, consistent with rounded section properties. At 9.0 m its S275 UKB table gives  kNm for the largest tabulated factor . Use that conservative value because 2.50 < 2.65052. Thus ; direct and table routes agree.

[p312] Point loads and reactions require consideration of EN 1993-1-5 Section 6 transverse-force provisions when bearing lengths/details are available. Detailed local resistance, vertical deflection, full-frame analysis and eigenvalue reconstruction remain outside scope.

[p313] Conclusion. The fixed S275 UKB passes the developed ULS checks for the supplied envelope. The load table records both UK combinations and the occupancy assumption.

[p314] C080 — Question 20: HEB 340 column and R90 protection

[p315] 1 Fire action, length and classification

[p316] Use EN 1993-1-2:2005 recommended values where no National Annex is specified. Retain preset ,  MPa. Use  (2.3).

[p318] The supports are fixed in the braced fire model. Adopt  mm (4.2.3.2). ArcelorMittal HE 340 B tables give , , , , ,  mm², ,  mm⁴ and exposed contour 1810 mm.

[p319] For fire classification,  (4.2.2). Flange . Web . The section is Class 1 in fire.

[p320] On the supplied material basis:

[p322] 2 Consistent critical-temperature iteration

[p323] Use direct temperature-dependent member resistance, 4.2.3.2, equations (4.5)–(4.7). Do not substitute the simplified expression (4.22), which excludes instability. At each trial temperature interpolate both Table 3.1 factors linearly, then calculate:

[p327] Solving  gives 603.597°C. Major-axis slenderness is then 0.238789; the minor axis governs. The 600/700°C endpoints  and  are used consistently in slenderness and resistance.

[p328] 3 Unprotected assessment in three domains

[p329] The supplied external result is 999.7°C after 90 minutes. Temperature domain: 999.7 > 603.597°C, so fail. At 999.7°C, , , , :

[p331] Resistance utilization is : fail. The supplied 20.3 minute crossing corresponds to the original 598.5°C comparison temperature. It is not the exact external crossing time for the newly calculated 603.597°C. An independent time-domain calculation follows.

[p332] 4 Independent thermal consistency integration

[p333] Use initial 20°C, the supplied 0.5 second forward steps and start-of-step gas temperature, convection 25 W/(m²K), steel emissivity 0.7, fire emissivity/configuration 1, density 7850 kg/m³. Standard gas temperature is .

[p334] The contour section factor is  m⁻¹. The box factor is  m⁻¹. For an I-section under nominal fire, 4.2.5.1 gives:

[p336] Use the forward heat balance:

[p338] Use the full carbon-steel heat capacity from 3.4.1.2, J/(kgK):  below 600°C;  for 600–735°C;  for 735–900°C; and 650 above 900°C. Retain the heat-capacity peak.

[p339] After 10800 steps, °C, agreeing with 999.7°C to displayed precision. Interpolate within the first 0.5 second step crossing 603.597°C:  minutes. This is the independent model’s time, not an additional external-software output. Time-domain assessment fails: 20.57 < 90 minutes.

[p340] 5 Hollow gypsum protection and heat storage

[p341] For hollow encasement use  m⁻¹ (4.2.5.2(4), Table 4.3), with preset  W/(mK),  J/(kgK),  kg/m³. Use the section bounding rectangle; take no benefit for extra clearance.

[p342] First neglect protection heat storage, using preset steel ,  for the nomogram basis. Integrate  and solve for 603.597°C at 90 minutes. The initial thickness is  mm. This numerical thermal method uses the heat balance underlying the nomogram; no unprovided chart reading is invented.

[p343] Include the heat-storage correction from equation (4.27):

[p346] Take  during increasing gas temperature. At the initial thickness, , . Iterating thickness with the preset steel heat capacity gives  mm, , , . These quantify the protection heat-storage correction.

[p347] For the final verification, use full equation (4.27), temperature-dependent carbon-steel , the same 0.5 second start-sampled scheme, and . A separate root gives 13.706 mm at the critical temperature. Select the next 5 mm increment above both corrected requirements: 15 mm.

[p348] At 15 mm, °C < 603.597°C. The corresponding , , :

[p350] Utilization is 0.835. This is a calculated thickness for the specified constant protection properties and an intact four-sided encasement; it is not a tested classification for a particular gypsum product.

[p351] Conclusion. The unprotected HEB fails R90. The critical temperature is 603.6°C and independent unprotected crossing time is 20.57 minutes. The idealized 15 mm hollow gypsum encasement passes the declared thermal and member-resistance checks at 90 minutes.

[p352] References

[p353] BS EN 1990 and UK NA: fundamental combinations, 6.4.3.2, equations (6.10)/(6.10a)/(6.10b), and Annex A1 combination factors.

[p354] BS EN 1993-1-1:2005 and UK NA: Table 5.2; 6.2; 6.3.1; 6.3.2.2/6.3.2.3; Tables 6.2/6.4/6.5. General standard text.

[p355] BS EN 1993-1-8:2005 and UK NA: Tables 3.3/3.4; 3.10.2; 4.5.3; Table 4.1; 6.2.4/Table 6.2; 6.2.7.1. General standard text.

[p356] SCI P363, Steel Building Design: Design Data, 2015 reprint. General Notes 3/8/11; UKB/UKC/UKT and hot-finished SHS properties; corresponding resistance tables. Publication.

[p357] SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3. General Sections 4.1–4.5, 6.1–6.3 and Tables G.1–G.4. Publication.

[p358] EN 1993-1-5:2006: 3.1–3.3, 4.3(6), 4.4, 5.3, 7.1, 8(1), Tables 3.1/4.1/4.2/5.1. General standard text.

[p359] Euro Inox / SCI, Design Manual for Structural Stainless Steel, third edition, 2006. General Part I and Appendices B/C, including Tables 2.1/4.2/5.1/7.1/7.3/C.1. Manual.

[p360] EN 1993-1-2:2005: 2.3, Table 3.1, 3.4.1.2, 4.2.2, 4.2.3.2, 4.2.4, 4.2.5.1/4.2.5.2 and Annex C Tables C.1/C.2. General standard text.

[p361] EN 1991-1-2:2002, 3.1/3.2.1: net heat flux and standard gas-temperature curve. EN 1991-1-7/UK NA, A.6: vertical ties. Explicit supplied presets take precedence where identified.

[p362] SCI ED007, Steel Sub-grade Selection to the Eurocodes, general Section 2 and Appendix A Table A.1; PD 6695-1-10 / UK NA to EN 1993-1-10. Guidance.

[p363] EN 10025-2 / EN 10025-3 / EN 10210-1 / EN 10210-2: thickness-dependent strengths, qualities and hollow-section properties. ArcelorMittal S460N strength data.

[p364] NCCI SN003b, Elastic critical moment for lateral torsional buckling: general equation and load coefficients. NCCI.

[p365] ArcelorMittal Sections and Merchant Bars, HE 340 B dimensions/properties. Section tables.

[p366] EN 1993-1-3:2006, 5.4, equation (5.3a): flange curling. General standard text.


Table 1


Question | Case | Subject | Result within the stated model

11 | C106 | Column bearing splice | Plate tying resistance not verified by the conservative model

12 | C016 | Two-sided end plates | Developed ULS checks pass

13 | C046 | SHS and tee connection | Directional weld method passes; simplified method fails

14 | C066 | Hybrid girder | Developed member checks pass

15 | C107 | Stainless stair channel | Passes under the declared geometry and load-line assumptions

16 | C097 | Stainless RHS, R30 | Ambient and fire checks pass

17 | C055 | Roof truss design | Selected members and deflection pass

18 | C008 | S355 UKC beam | Supplied ULS envelope passes

19 | C006 | S275 UKB beam | Supplied ULS envelope passes

20 | C080 | HEB column, R90 | Unprotected fails; idealized 15 mm encasement passes


Table 2


Property | Upper 254 × 254 × 73 | Lower 305 × 305 × 118

 | 254.1, 254.6 | 314.5, 307.4

 | 8.6, 14.2, 12.7 | 12.0, 18.7, 15.2

Area  (mm²) | 9310 | 15000

 (mm⁴) |  ×  |  × 

 (mm³) | 898000 | 1760000

Adopted minimum  | 275 | 265


Table 3


Quantity | Upper plate | Lower plate

 (mm) | 50.90, 63.625 | 49.20, 61.50

 (mm) | 254.1 | 314.5

 (kNm) | 4.47216 | 5.53520

Mode 1 (kN) | 351.45 | 450.02

Mode 2 (kN) | 391.70 | 413.60

Mode 3 (kN) | 564.48 | 564.48

Governing (kN) | 351.45 | 413.60


Table 4


Beam | Rows / plate height | Standard plate / gauge |  / notch limit

406 × 178 × 74 | 4 / 290 mm | 150 × 10 / 90 mm | 394 kN / 182 mm

533 × 210 × 92 | 6 / 430 mm | 200 × 12 / 140 mm | 621 kN / 174 mm


Table 5


Quantity | Smaller | Larger

Tee area (mm²) | 6166.60 | 7986.83

 (mm) | 104.916 | 150.602

 (mm⁴) |  | 

 (mm³) | 324071 | 597565

Notch shear resistance (kN) | 561.07 | 793.64


Table 6


Quantity | 200 × 290 × 10 | 200 × 430 × 12

 (mm²) | 2020, 190, 1730 | 3576, 228, 3228

Gross shear (kN) | 725.10 | 1290.17

Net rupture (kN) | 869.38 | 1539.07

Block tearing (kN) | 690.99 | 1194.99

Demand (kN) | 340 | 550


Table 7


Trial  (mm) | Compression minus tension (kN) | Trial moment (kNm)

0.000 | −531.54 | 6727.92

−20.000 | −237.50 | 6541.06

−40.000 | +48.07 | 6358.46

−36.594 | 0.00 | 6389.28


Table 8


Property | Value

 (mm⁴) | 

 (mm⁴) | 

 (mm⁴) | 

 (mm⁶) | 


Table 9


Node |  (mm) |  (mm)

A | 0 | 0

B | 3500 | 937.822

C | 3751.289 | 0

D | 7000 | 1875.644

E | 10248.711 | 0

G | 10500 | 937.822

H | 14000 | 0


Table 10


Group | Selected SHS | Area (mm²) |  (mm⁴) | 

Top chord | 100 × 100 × 5 | 1870 |  | 17.0

Bottom chord | 80 × 80 × 4 | 1200 |  | 17.0

Internals | 60 × 60 × 4 | 879 |  | 12.0


Table 11


Member | Length (mm) | ULS force (kN) | Applicable resistance (kN) | Utilization

AB | 3623.467 | −257.410 | 340.396 compression | 0.756

BD | 3623.467 | −245.914 | 340.396 compression | 0.722

DG | 3623.467 | −245.914 | 340.396 compression | 0.722

GH | 3623.467 | −257.410 | 340.396 compression | 0.756

AC | 3751.289 | +248.639 | 426.000 tension | 0.584

CE | 6497.423 | +165.759 | 426.000 tension | 0.389

EH | 3751.289 | +248.639 | 426.000 tension | 0.584

BC | 970.905 | −42.902 | 282.353 compression | 0.152

CD | 3751.289 | +82.880 | 312.045 tension | 0.266

DE | 3751.289 | +82.880 | 312.045 tension | 0.266

EG | 970.905 | −42.902 | 282.353 compression | 0.152


Table 12


Member | SLS force (kN) | Unit-load force  | Contribution (mm)

AB / GH, each | −182.560 | −1.931852 | 3.254189

BD / DG, each | −174.407 | −1.931852 | 3.108862

AC / EH, each | +176.339 | +1.866025 | 4.898317

CE | +117.560 | +1.866025 | 5.656089

BC / CD / DE / EG | Pattern-dependent | 0 for this unit-load case | 0


Table 13


Combination | UDL (kN/m) | B point load (kN) | C point load (kN)

6.10a:  | 4.05 | 117.0 | 58.5

6.10b:  | 3.74625 | 139.95 | 69.975


Table 14


Temperature (°C) |  |  |  |  |  (kN)

580.000 | 0.532000 | 0.368000 | 0.45295 | 0.77818 | 2511.65

600.000 | 0.470000 | 0.310000 | 0.46386 | 0.77266 | 2203.21

603.597 | 0.461368 | 0.303526 | 0.46446 | 0.77236 | 2161.90

620.000 | 0.422000 | 0.274000 | 0.46752 | 0.77080 | 1973.45