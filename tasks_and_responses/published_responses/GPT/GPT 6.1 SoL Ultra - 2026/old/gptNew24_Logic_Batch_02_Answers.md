[p1] Structural Engineering Worked Solutions

[p2] New Logic Prompts Batch 2 Questions 11 to 20

[p3] Source tasks: ACC_New24_Logic_Level_Task_Prompts.docx

[p4] These independent solutions retain the supplied case order, dimensions, loads and analysis presets. The main results are stated at the end of each assessment. In particular, C106 distinguishes a successful bearing check from a conservative plate model that does not demonstrate the required tying resistance; C066 distinguishes girder resistance from the unspecified support-stiffener detail.

[p5] Unless otherwise stated, dimensions are in mm, forces in kN, moments in kNm and stresses in N/mm². Values shown are rounded after calculation. Carbon-steel calculations use first-generation Eurocodes. British National Annex values apply where requested. EN recommended values apply to C066 and C080. The stainless steel assessments use the 2006 third edition of the Design Manual for Structural Stainless Steel, Part I, abbreviated below as the stainless manual.

[p6] For British carbon-steel member checks, use  and  for member net-section fracture [BS EN 1993-1-1, 6.1; UK NA.2.15]. For bolts, bearing and welds, use  [BS EN 1993-1-8, Table 2.1; UK NA]. The distinction matters: the end-plate guidance explicitly uses 1.1 for net shear and block tearing. Where stated, the more conservative joint value 1.25 is used for a tee block-tearing check. Material strengths for British sections follow the product-thickness basis in SCI P362, Table 4.1, as permitted by the UK NA to BS EN 1993-1-1, NA.2.4. Stainless manual Table 2.1 gives  and .

[p7] C106 Bearing column splice

[p8] Bearing and action model

[p9] Use a prepared bearing splice: contacting plates transfer compression; bolts maintain alignment and transfer shear. Check tying separately. BS EN 1993-1-8, 6.2.7.1(14)–(15) requires splice material for 25% of maximum compression and transverse-force transfer. The non-bearing minima in paragraph (13) do not apply.

[p10] SCI P363, universal-column tables, gives the following actual dimensions and properties:

[p11] Both plates have , , with thickness 16. For M20 class 8.8 bolts,  mm² and  [BS EN ISO 898-1; metric coarse-thread stress-area table].

[p12]  kN, and  kN.

[p13] At the smaller section, the maximum and minimum elastic end stresses are:

[p15] Both stresses are compressive and below 275. The permanent-load-only flange-force test also remains compressive [SCI P358, Section 6.5, Check 2]:

[p16]  kNm.

[p17]  kN.

[p18] The conservative half-column model therefore requires no ordinary ULS plate separation. Full bearing preparation and contact are assumed.

[p19] Compression distribution and alignment shear

[p20] Adopt 45 degree compression spread through both contacting plates. Required offsets are:

[p23] This assumes compression dispersion, not composite bending. Plate compression resistance on the upper footprint is  kN. Contact stress  also satisfies the lower-column material limit.

[p24] For bolt shear and bearing [BS EN 1993-1-8, Table 3.4]:

[p26] For shear parallel to the 140 mm pitch,  and . Thus:

[p29] The other direction, , , also gives , . Plate gross shear resistance is  kN. Pitches exceed  and edge/end distances exceed  [Table 3.3]. Retain minimum end distance 87 despite the 1 mm nominal-depth rounding discrepancy.

[p30] Separate vertical tying check

[p31] The required tie force is the largest design single-storey reaction, 460 kN [BS EN 1991-1-7, A.6(2); SCI P358, 6.4]. Use accidental tying factor , separately from compressive ULS:

[p34] Direct bolt tension passes before prying. Adopt a conservative one-way plate strip, simply supported at flange reaction lines, ignoring beneficial web support and flange rotational restraint. Use stipulated length 314.5, width 308 and thickness 16. Each bolt row carries half the tie force at distance:

[p35]  mm.

[p36] Beam equilibrium and BS EN 1993-1-1, 6.2.5 give:

[p41] The plates bend separately. This one-way model does not demonstrate the required tie resistance; it does not predict the actual two-way collapse load. Acceptance through additional web/flange support requires a verified two-way model including weld restraint and prying.

[p42] Weld dimensions are not supplied. As a necessary strength requirement for the 460 kN tie, an S275 fillet-weld group would need total effective throat area at least:

[p44] Use the simplified weld method [BS EN 1993-1-8, 4.5.3.3; Table 4.1]. Actual weld dimensions remain unspecified.

[p45] Conclusion. Bearing, 8 kN alignment shear and direct bolt tying resistance pass. The complete 460 kN tie check is not demonstrated by the conservative plate model, and weld sizes are unspecified. The supplied detail cannot receive an unconditional pass on this route.

[p46] C016 Opposing beam end plate connections

[p47] Verification route and geometry

[p48] Use SCI P358, Section 4.5, Checks 1, 2 and 4–10, for partial-depth flexible end plates. Retain the specified 200 mm width and 140 mm gauge on both sides. A wider plate is not rejected merely because 150 mm is the usual smaller-beam recommendation; its actual shear and block-tearing resistance is checked. Lateral-torsional buckling of both supported beams is explicitly restrained.

[p49] The smaller plate height is ; the larger is . Their side edge distance is . Use ,  for both end plates and supported beam webs. The main beam has 22.1 mm flanges; conservatively take its entire cross-section yield strength as 265, with  [SCI P362, Table 4.1]. P363 properties used are:

[p50] Both plates exceed the recommended minimum length :  and . Interpret the smaller lower-flange chamfer as a localized bolt-clearance cut that does not extend to the notch-root section or interrupt the web welds. The 50 mm notch clears both supported and supporting flange-plus-root dimensions: the largest is  [P358 Check 1]. Bolt end/edge distances 40 and 30 exceed 26.4; pitch 70 exceeds 48.4 and gauge 140 exceeds 52.8 [BS EN 1993-1-8, Table 3.3].

[p51] Welds and supported beam web shear

[p52] The 6 mm fillet leg gives . P358 Check 2 requires  for S275:  and . Thus the prescribed continuous web welds meet this full-strength-web criterion.

[p53] P358 Check 4 takes :

[p56] Resistance at each top notch

[p57] For an independent conservative section calculation, omit root fillets and retain a flange rectangle  and a web rectangle , where . Measure the centroid  from the bottom face:

[p62] For the smaller beam,  and . For the larger,  and . Subsequent values are:

[p63] The shear and moment expressions are P358 Check 5:

[p65] For example, the smaller area is . Both shears exceed half their respective notch shear resistance, so:

[p68] Hence  and . The end-plate thickness is included in the lever arm. The problem permits full elastic resistance of these short tee sections without another classification check.

[p69] Local notch stability also passes [P358 Check 6]. For S275,  and 52.782 are both below 54.3, so the limits are  and . Numerically, , ,  and . Overall notch LTB Check 7 is unnecessary because the beams are restrained.

[p70] Bolts and plate shear

[p71] For each M20 bolt,  kN. Use the P358 Check 8 reduction of 0.8 for accompanying bolt tension. Bearing coefficients, conservatively common to all end-plate bolts, are:

[p75] This gives 84.214 and 101.057 kN per bolt. Therefore the smaller group resistance is , and the larger is  kN. Common through-bolts have two shear planes; checking each supported plate against its own shear plane is conservative for the stated opposing arrangement.

[p76] P358 Check 9 gives:

[p80] All expressions above give N before conversion to kN. The 1.27 factor accounts for accompanying in-plane bending. Since  on both sides, the short-plate half-tension block formula and additional short-plate bending check are not invoked.

[p81] Supporting web and conclusion

[p82] Use the supplied four-row boundary region as a conservative local envelope containing the entire two-sided force, rather than inventing an unprovided six-row boundary. P358 Check 10 for two supported beams gives:

[p87] For supporting-web bearing, , :

[p90] Even assigning all 890 kN to the common eight bolts gives  kN. Main-beam global bending and shear require the upstream beam actions, which are not supplied; this check concerns local connection effects.

[p91] Conclusion. The specified 200 by 10 and 200 by 12 plates, M20 class 8.8 bolts, 6 mm welds and both notches satisfy the stated local ULS joint checks. The highest supported-web utilization is . No beam redesign or serviceability calculation is required by this task.

[p92] C046 SHS tension member and tee connection

[p93] Material and member resistance

[p94] Use the fixed S355 hot-finished 100 by 100 by 6.3 SHS and 127 by 152 by 21 UKT. P363 gives SHS  mm². The actual tee dimensions are , , ,  and root radius 8.9. Use ,  on the British product-strength basis [SCI P362, Table 4.1]. The SHS has no bolt holes.

[p96] Apply the required 2.5 to 1 spread through both sides of the tee flange and ignore its root radius. The effective loaded width of each of the two affected SHS walls is:

[p98] As a conservative effective-area interpretation of this connection spread [BS EN 1993-1-8, 4.10, non-uniform stress distribution]:

[p101] At the 120 mm wide tee web, check gross yielding and net fracture [BS EN 1993-1-1, 6.2.3]:

[p105] Bolt bearing and block tearing

[p106] For two threaded-plane M20 bolts,  kN. Distances satisfy ,  and  [BS EN 1993-1-8, Table 3.3]. For bearing [Table 3.4]:

[p110] The transverse two-bolt group is concentric. Check its central U-shaped block using BS EN 1993-1-8, 3.10.2(2), with the conservative joint factor 1.25:

[p113] For a possible single-edge block,  and . Use the eccentric block branch, equation (3.10):

[p115] The conservative single-edge block check governs at ; bolt bearing utilization is .

[p116] All round weld

[p117] Use the simplified fillet-weld method [BS EN 1993-1-8, 4.5.3.3],  for S355 [Table 4.1], and conservative :

[p119] Conservatively count only four straight SHS face lengths , omitting the curved corners, and deduct  per run [4.5.1]:

[p122] The effective run length 72.615 exceeds both 30 and . The reduced SHS effective-area check above addresses load introduction into the walls. This model transfers load from the walls into the tee web by compression/shear spread through the flange; it does not assume an unsupported tee-flange tension cantilever.

[p123] SHS subgrade selection

[p124] Adopt the UK internal-building temperature basis °C and the PD 6695-1-10 tabulated route [2.2, Table 2; reproduced in SCI ED007, Appendix A]. The prescribed brittle-fracture force is 95 kN, so:

[p126] Take the localized all-round weld as welded moderate under UK NA.2.1.1.2 to BS EN 1993-1-10. To allow explicitly for non-uniform gross wall loading, conservatively take . This gives a −10°C gross-concentration shift [UK NA.2.1.1.3], represented by one column to the right in the PD/ED007 tables. No additional radiation, strain-rate or cold-forming shift is required: radiation loss is zero, the rate is at most the reference rate, and the section is hot finished.

[p127] For welded moderate at stress ratio 0.15, the internal table gives S355JR and J2 limits 37.5 and 100 mm; after the one-column shift they become 30 and 82.5 mm. Both exceed 6.3. JR is a table comparison, not the selected EN 10210 hollow-section designation. Specify S355J2H, with 27 J at −20°C [BS EN 10210-1, designation and impact requirements]. Its thickness limit comfortably exceeds 6.3; selecting the tee subgrade is outside the task.

[p128] Conclusion. The fixed SHS, tee, two M20 bolts and 6 mm all-round weld satisfy the stated tension checks. The conservative tee-web edge-block check governs at utilization 0.920. Specify the SHS as S355J2H.

[p129] C066 Hybrid welded plate girder

[p130] Resistance model and actions

[p131] Use EN recommended values  [EN 1993-1-1, 6.1]. Adopt the nominal-strength option in 3.2.1 and Table 3.1:  for S460 flanges of thickness 20 and  for the 12 mm S355 web. This is an explicit EN recommended basis, rather than the British product-thickness option. Take ,  and  [3.2.6].

[p134] Flange classification [Table 5.2] gives  and , between  and : Class 3. For the web,  and : Class 4 in pure bending.

[p135] Adopt a conservative lower-bound bending model: take no web contribution to bending resistance, retain only the two Class 3 flanges, and check the web separately for shear buckling. This avoids assigning flange strength to the weaker web and avoids claiming an unreduced Class 4 web contribution. It is more conservative than an effective-web hybrid calculation under EN 1993-1-5, 4.3–4.4. Gross elastic properties are retained for the elastic critical moment as required by EN 1993-1-1, 6.3.2.2(2).

[p136] Shear lag and flange bending resistance

[p137] For each flange outstand,  and . Because , include elastic shear lag [EN 1993-1-5, 3.1–3.3, Table 3.1, sagging branch; no longitudinal stiffeners so ]:

[p140] Using this conservative elastic effective width at ULS, the flange-only second moment and modulus are:

[p144] Using the overall extreme-fibre distance 750 is conservative even though only the flanges contribute to this resistance.

[p145] Lateral torsional buckling

[p146] Assume ordinary fork supports with free warping and no intermediate lateral restraint, , consistent with a simply supported member; take non-destabilizing loading through the shear centre. For a doubly symmetric welded I-section, the derived thin-plate properties are:

[p150] Use the standard fork-supported elastic critical-moment expression [Access Steel NCCI SN003b, equation (1), UDL coefficient ]:

[p152] Apply the general LTB method, EN 1993-1-1, 6.3.2.2, not the UK rolled-section modification. A welded I-section with  uses curve d,  [Tables 6.3–6.4]. With the conservative flange-only reference resistance:

[p157] The governing utilization is . The small margin makes the assumed fork restraints and non-destabilizing load position material to the result.

[p158] Web shear and flange induced buckling

[p159] Use EN 1993-1-5, 5.1–5.3, Annex A.3. For the single unstiffened panel, :

[p163] Take recommended  for steel up to S460. For the specified non-rigid end posts, the slender branch of Table 5.1 is , not the rigid-end-post tension-field branch:

[p166] No flange contribution to shear is needed. The upper shear cap  kN is not governing. Under EN 1993-1-5, 7.1, no further moment reduction is needed when the applied moment is below the flange-only resistance; . This also avoids relying on web bending while the web carries shear.

[p167] For flange-induced web buckling, use the elastic resistance coefficient  [EN 1993-1-5, 8(1), equation (8.1)]:

[p169] Support detail and conclusion

[p170] The web-to-flange weld must transfer the bending shear flow. Since , EN 1993-1-5, 9.3.5 permits  N/mm. As an explicit weld design choice, provide a continuous 6 mm leg fillet on each web face. On the EN Table 3.1 nominal S355 web basis, ; the weaker connected steel governs. With  and  [EN 1993-1-8, 4.5.3.3 and Table 4.1]:

[p172] This is a selected weld provision, not a weld size stated in the question. The support stiffeners and non-rigid end posts must satisfy EN 1993-1-5, 9.3.2, 9.4 and 9.3.5, including reaction transfer, effective web participation, stiffener buckling and welds. Their dimensions are not supplied. As a necessary yield-area requirement, an S355 support stiffener system would need  mm², with a larger area if buckling reduces its resistance. This is a requirement, not an assumed supplied stiffener size.

[p173] Conclusion. The girder cross-section, shear-buckling resistance and LTB resistance pass on the explicitly adopted EN model. LTB governs at utilization 0.986. Acceptance of the actual support assembly remains conditional on the unspecified end stiffeners and welds developing the 1304 kN reactions and the assumed fork restraints.

[p174] C107 Stainless steel staircase support channel

[p175] Model and design actions

[p176] Use the stainless manual, third edition, Table 3.1 and Sections 4.3–4.4, 5.4 and Appendix C. Adopt conservative annealed grade 1.4401 proof strength , ,  and ; take no cold-forming strength enhancement. Use the recommended . No bend radii are supplied, so interpret the nominal 200 by 75 by 5 channel as a sharp-corner section consisting of two full 75 by 5 flanges and a 190 by 5 web. The results apply to this stated geometric idealization.

[p177] The only specified supporting channel is assigned the full 2.2 m stair width. Thus the characteristic stair line loads on the first 1.5 m are  and  kN/m. Adopt EN 1990 recommended fundamental factors 1.35 and 1.5, and the characteristic SLS combination . There is one variable action.

[p180] For a partial UDL  over  m and a full-span UDL  over  m:

[p183] Within A to C, . The maximum is at  m:

[p186] The moment decreases from C to B because the shear is negative throughout that segment. The restrained A to C length therefore needs the section check at 12.596 kNm; the unrestrained C to B length needs the LTB check at 12.050 kNm.

[p187] Effective section and shear resistance

[p188] The stainless material factor [Table 4.2] is:

[p190] The cold-formed outstand has , so it is Class 4. The web slenderness is , below the manual’s pure-bending Class 1 limit . Reduce only the compressed flange. For uniform outstand compression,  [Table 4.4; equations (4.1b) and (4.2)]:

[p194] Keep the whole tension flange and web. The effective section area, neutral axis and inertia follow by three-rectangle summation:

[p198] The shifted neutral axis leaves web compression fraction . Its Class 1 limit becomes , so the web remains fully effective [manual Table 4.2].

[p199] The three local inertias in this sum are ,  and ; the corresponding areas and centroids are those in the preceding equation. Hence:

[p202] Using only the web for shear [manual 4.7.5]:

[p204] Maximum  kN, so there is no high-shear bending reduction. The web also satisfies , so shear buckling is unnecessary [manual 5.4.3, recommended ].

[p205] Stability of segment C to B

[p206] Retain the supplied  over 2700 mm even though the physical end at B approaches fixity. Take a uniform moment equal to the largest segment moment, so  conservatively ignores the favourable moment gradient. No stairs load acts on C to B. Assume the load transfer/brackets restrain static channel torsion and make the remaining gravity load non-destabilizing. The eccentric load path relative to a channel shear centre is not specified; this assumption is a condition of the following bending verification.

[p207] Derived gross properties of the adopted plate section are ,  mm⁴ and horizontal centroid  from the back of the web. Thus:

[p209] Use centreline web depth  and flange length . Thin-wall torsion and sectorial-coordinate integration give:

[p213] The last expression follows from  in the web and  in the upper flange, imposing . It is a derived section property, not an assumed catalogue value. The equal-flanged channel has  [manual Appendix B, definitions following equation (B.1)]. With the adopted non-destabilizing load, the load-height term is zero:

[p215] For cold-formed sections,  and the plateau parameter is 0.4 [manual 5.4.2, equations (5.8)–(5.11)]:

[p220] Serviceability with secant modulus

[p221] Use  and the specified more precise  kN/m. The same equilibrium equations give , ,  kNm and  kNm. Retain the ULS effective inertia for a conservative stiffness estimate; local-buckling effectiveness would improve at the lower service stress.

[p222] Assume equal maximum tensile and compressive flange stress as instructed. With the smaller effective modulus:

[p224] Use longitudinal  for 1.4401 [manual Appendix C, Table C.1] and equation (C.1):

[p226] The equal-stress assumption makes the tensile and compressive secant moduli identical. Evaluate the full-span deflection with . In N and mm, Macaulay integration gives:

[p229] Here ; . Solving  gives maximum downward deflection 6.831 mm at 1863.37 mm from A. The limit is  mm, so utilization is .

[p230] Conclusion. The fixed channel satisfies cross-section resistance, C to B LTB and the stated deflection limit on the declared geometric and torsional-load-transfer model. LTB governs at 12.050/13.418 = 0.898. The physical stair attachments must provide the stated flange restraint and the assumed static-torsion load path.

[p231] C097 Stainless steel RHS column and fire resistance

[p232] Geometry and ambient actions

[p233] Use the stainless manual, third edition, with conservative annealed 1.4401 strengths , , , and . No section corner radii are given: use the explicitly adopted sharp-corner RHS model with outside depth 100, width 50 and uniform thickness 6. The narrow face is 50 mm wide; the force acts 90 mm outside that face, so the centroidal eccentricity is:

[p235] With EN 1990 recommended fundamental factors:

[p238] The base is pinned and the top is restrained against lateral translation. Use  about both axes; first-order moment varies linearly from zero at the base to  at the top. This preserves the problem’s boundary model; it is not a uniformly bent cantilever.

[p239] Derived properties are:

[p244] The material factor is . The largest internal compression slenderness is : Class 1 even under uniform compression [manual Table 4.2]. There is therefore no effective-centroid shift.

[p245] Ambient compression and bending

[p246] Manual 5.3.3, equations (5.2)–(5.5), uses hollow-section  and  [Table 5.1]:

[p252] The cross-section linear interaction is  [manual 4.7.6]. Use the prescribed  in equation (5.40):

[p254] The closed RHS does not require a separate open-section LTB reduction. The lateral force associated with the linear moment diagram is  kN. Even using only the two 88 by 6 webs gives  kN; there is no shear-related moment reduction.

[p255] Fire action and temperature integration

[p256] Use the supplied accidental combination  [EN 1990, 6.4.3.3; manual 2.3 and 7.1]:

[p258] Use the externally exposed perimeter only; the closed cavity is not separately exposed. The section factor is:

[p260] Use  for a convex hollow section [EN 1993-1-2, 4.2.5.1], steel density 7850 as prescribed, , resultant emissivity 0.2 and configuration factor 1. The gas curve and steel heat capacity are [EN 1991-1-2, 3.2.1; stainless manual 7.3.2, equation (7.4)]:

[p263] For reproducibility use explicit forward heating, gas and steel temperature at the start of each 2 s interval [EN 1993-1-2, equation (4.25)]:

[p266] At the first step both temperatures are 20 and the increment is zero. Repeating the same recurrence for 900 intervals gives:

[p267] Fire resistance at 30 minutes

[p268] Use stainless manual Table 7.1 for 1.4401, not carbon-steel strength factors. The values governing interpolation are:

[p269] For example . Linear interpolation of the other columns gives the values shown. For Class 1 bending, manual 7.2 and 7.4.4 use the 2% total-strain strength factor:

[p272] For compression, retain the room-temperature buckling parameters 0.49 and 0.4 [manual 7.4.3, equations (7.8)–(7.12)]:

[p274] This gives  and . Applying the same  and  equations gives:

[p275] For example  kN. Use .

[p277] For the linear zero-to-maximum end-moment diagram,  and  [manual Table 7.3]. Equations (7.28)–(7.29) give:

[p281] This is manual equation (7.24). For the closed RHS, no LTB reduction is required; the alternative equation (7.25), if conservatively checked with  and , gives , also satisfactory. A direct section check gives .

[p282] Conclusion. The RHS passes the ambient check at 0.466 and the prescribed unprotected R30 check at 0.488. The adopted centroidal eccentricity is 140 mm, correctly including the stated 90 mm outside-face distance.

[p283] C055 Hollow section roof truss

[p284] Geometry loading and selected members

[p285] Use a two-dimensional pin-jointed truss with A pinned and H a vertical roller. All imposed gravity loads act at the stated joints. Interpret the supplied area loads as horizontal plan-area loads. Preserve the exact panel and bottom-chord dimensions; the labelled 30 degree internal angle is rounded. From the 15 degree pitch:

[p287] The adopted node coordinates are:

[p288] Thus  degrees. For example ,  and .

[p289] Select S355 hot-finished SHS members as follows [SCI P363, hot-finished square-hollow-section property tables; BS EN 10210]. Use  and British .

[p290] Add the selected truss self-weight to the specified construction and services loads. Its mass and equivalent plan-area action are:

[p291] The group lengths in metres are:

[p296] Distribute this small self-weight through the same prescribed joint-load pattern. Then:

[p298] The roof is category H, accessible only for normal maintenance and repair [BS EN 1991-1-1, 6.3.4 and UK NA, category H roof-load provisions]. Retain the specified  kN/m²; the smaller snow action is not the governing alternative gravity variable load. Do not add maintenance and snow loads together [6.3.4.2]. No wind or uplift action is supplied for this design situation.

[p299] Use BS EN 1990 equation (6.10), , as a conservative fundamental route permitted by the UK NA:

[p302] For the characteristic SLS combination:

[p304] B, D and G each carry ; A and H each carry . Total downward load is , so support reactions are  kN at ULS. The 7 joints and 11 members satisfy  and form a stable, statically determinate planar triangulation.

[p305] Independent axial analysis

[p306] Use joint equilibrium with tension positive. At A, the net vertical force transmitted to the truss is :

[p309] Apply  and  at each successive joint, using the coordinate-derived direction cosines. The complete solution is:

[p310] As checks, joint C has  horizontally, to rounding. At D, the upward components from BD and DG total ; the downward diagonal components total , leaving exactly the applied .

[p311] Member strength and buckling

[p312] For S355, . The P363 flat-wall slenderness values are 12.9, 17.0 and 12.0, all below : the sections are Class 1 in compression [BS EN 1993-1-1, Table 5.2]. Use  because all wall thicknesses are below 16.

[p313] For the four rafter members and the two compressed short internal members, retain the prescribed joint-to-joint effective length about both axes. Equal SHS properties make the two flexural checks identical. Hot-finished S355 hollow sections use buckling curve a,  [6.3.1.2, Tables 6.1–6.2]:

[p316] For example  and  kN. The web calculation substitutes ,  and  into the same equations.

[p317] Tension members have welded joints and no specified holes, so net area equals gross area. Check both yielding and fracture [6.2.3]:

[p319] This gives 663.850 kN for AC, CE and EH, and 312.045 kN for CD and DE. The largest chord tension utilization is ; the diagonal tension utilization is . No compression buckling check is applied to a member that remains in tension under this specified gravity combination.

[p320] Deflection calculation

[p321] Use elastic axial stiffness  for each bar. For a bar with direction cosines , assemble the following matrix into the corresponding joint degrees of freedom:

[p323] Set  and solve  with downward nodal values  at A, B, C, D, E, G, H. The table below gives the independently assembled solution for F = 1 kN, followed by the SLS vertical displacement using  kN. Positive horizontal values are to the right; positive vertical results in the last two columns are downward.

[p325] The maximum occurs at C and E rather than at the ridge. The pin-jointed model has straight bars between nodes, so the maximum interpolated vertical displacement is also at one of these nodes.

[p326] Conclusion. Adopt the listed 100 by 100 by 6.3 rafters, 100 by 100 by 5 tension chord and 60 by 60 by 4 internal SHS members in S355. They pass the stated gravity ULS and SLS member design; rafter buckling governs at utilization 0.648 and maximum deflection is 21.75 mm. This is an axial-member design on the supplied pin-jointed and joint-restraint model. A fabrication joint schedule requires weld and node geometry that the problem does not provide; local hollow-section joint resistance under BS EN 1993-1-8, Section 7, is not established by an axial member check.

[p327] C008 UKC beam with supplied critical moments

[p328] Section resistance and supplied analysis

[p329] Assess the fixed 305 by 305 by 97 UKC in S355 over the entire 9000 mm span. B and C mark the bottom-flange point loads; do not infer intermediate lateral restraints from the 3000 mm panels. Use the supplied upstream moments and shears: maximum absolute moment  kNm, other specified values −280, +320 and +250 kNm, and maximum  kN. Both end sections restrain lateral movement and twist, with minor-axis rotation and warping free, as encoded in the supplied critical moments.

[p330] SCI P363 gives , , , , , ,  and . Use  for , and British .

[p331] For classification [BS EN 1993-1-1, 5.5 and Table 5.2]:

[p334] The flange exceeds the Class 2 limit , but is below : Class 3. The web has  and does not govern. Therefore use elastic, not plastic, modulus:

[p336] For shear [6.2.6(3), rolled I and H sections]:

[p339] Since , no bending reduction is needed [6.2.8(2)]. The clear web slenderness 24.919 is below , so shear buckling is unnecessary [6.2.6(6), EN 1993-1-5 recommended ].

[p340] UK modified lateral torsional buckling route

[p341] Retain the supplied values  and  kNm. They already represent the actual loading, bottom-flange application and prescribed restraints; do not apply a second load-height correction.

[p342] Use BS EN 1993-1-1, 6.3.2.3, with UK NA.2.17. For a rolled section with , use curve b, ,  and  [UK replacement Table 6.5; Table 6.3].

[p346] For the moment-distribution modification, use UK NA.2.18:

[p351] Apply all bounds in 6.3.2.3:

[p355] Conclusion. The fixed UKC beam passes the requested ULS member strength and stability checks. Class 3 elastic resistance must be used; LTB governs at utilization 0.803. The supplied upstream analysis and critical moments are retained. Frame redesign and vertical deflection are outside the task; concentrated-load connection or bearing details are not specified by this member assessment.

[p356] C006 UKB beam with supplied critical moments

[p357] Actions and classification

[p358] Assess the fixed 457 by 191 by 67 UKB in S275 over 9000 mm. Use the given factored loading and upstream action diagrams: UDL 3.7 kN/m, point loads 140 and 70 kN, end hogging moments −260 and −223 kNm, interior moments +134 and +78 kNm, and shears 137 and 106 kN. The governing supplied absolute moment is 260 kNm. No lateral restraint is inferred merely from the three 3000 mm panels.

[p359] The characteristic loads explain the rounded factored values. For the UK alternative fundamental combination, EN 1990 equation (6.10b), use  [UK NA, Table NA.A1.2(B)]:

[p364] The two variable point loads belong to the same dependent action and act together. Neither one is reduced as an independent accompanying action. For comparison, the usual non-storage building  [UK NA, Table NA.A1.1] makes equation (6.10a) loads 4.05 kN/m, 117 kN and 58.5 kN. Those loads do not justify rescaling a mixed frame moment diagram. The task expressly supplies the governing upstream ULS analysis, which is retained without a new frame analysis or replacement by unrounded loads.

[p365] SCI P363 gives , , , , , ,  and . Use  and .

[p369] Both elements are Class 1 [BS EN 1993-1-1, Table 5.2], so:

[p371] Shear and lateral torsional buckling

[p372] Use 6.2.6(3):

[p375] The maximum shear 137 is below half this resistance, 324.971, so 6.2.8(2) requires no bending reduction. The web slenderness 47.953 is also below , so no shear-buckling resistance calculation is required.

[p376] Retain  and  kNm, including the stated bottom-flange loading and end fork conditions. Apply BS EN 1993-1-1, 6.3.2.3, and UK NA.2.17–NA.2.18. As , the UK rolled-section curve is c, , with  and .

[p386] Conclusion. The specified UKB passes the requested ULS member checks on the supplied analysis. LTB governs at utilization 0.895. Plastic section resistance is appropriate because the section is Class 1. No additional load-height factor is applied to the supplied critical moment; frame redesign and vertical deflection are outside the stated task.

[p387] C080 HEB column protection for R90

[p388] Fire load section and restraint selections

[p389] Retain the explicit material basis  and  even though a product-thickness strength reduction might otherwise be considered. Use EN recommended  [EN 1993-1-2, 2.3]. The prescribed fire load reduction gives:

[p391] ArcelorMittal Orange Book, HE sections, HE 340 B property row, gives , , , , ,  cm²,  cm⁴ and  cm⁴. Use these rounded catalogue properties consistently, so  mm². They give  mm.

[p392] For fire classification [EN 1993-1-2, 4.2.2]:

[p396] The section is Class 1. Adopt fixed-fixed fire buckling length  in both planes. This follows the explicitly supplied fixed supports and braced fire model; it is consistent with the continuity treatment in EN 1993-1-2, 4.2.3.2. Do not use 0.7L, which describes a different end condition.

[p401] Minor-axis flexural buckling governs. The fire compression model represents member imperfections; no separate arbitrary imperfection moment is added.

[p402] Independent critical temperature

[p403] Use EN 1993-1-2, 4.2.3.2, equations (4.5)–(4.7), for compression-member fire resistance. The compression imperfection parameter is:

[p405] At a uniform steel temperature :

[p410] This fire curve has no ambient 0.2 slenderness offset. Temperature factors come from Table 3.1. Between 600 and 700°C, interpolate  from 0.47 to 0.23 and  from 0.31 to 0.13. Solve :

[p412] At this root, , , ,  and :

[p414] This independently calculated critical temperature is distinct from the supplied 598.5°C original comparison temperature. A generic utilization-only critical-temperature equation for a non-buckling member would not replace this compression-member calculation.

[p415] At the supplied unprotected 90 minute temperature 999.7°C, interpolate between 900 and 1000°C:

[p418] The same compression equations give , ,  and:

[p420] The bare column therefore fails R90 by a large margin.

[p421] Section factors and nomogram protection thickness

[p422] For four-sided exposure, include the rolled root curves in the steel perimeter. From geometric arc replacement:

[p426] For a hollow rectangular board encasement, use its inner perimeter rather than the exposed steel contour [EN 1993-1-2, Table 4.3]:

[p428] The corresponding bare-section shadow factor is [4.2.5.1, equation (4.26a)]:

[p430] Use the ECCS No 89 fire-resistance nomogram, Sections 4 and 6, only for its general protected-heating relation. The compression temperature limit has already been derived independently. At approximately 600°C and 90 minutes, select a conservatively rounded modified thermal section factor H = 900 W/(m³ K) from the insulated-steel curves. The graphical reading is not treated as an exact temperature integration.

[p431] ECCS Section 4 includes the protection heat-storage correction:

[p433] Use the prescribed nomogram values , , ,  and  in SI units:

[p436] The positive quadratic root gives  m. Select 15 mm total gypsum-board thickness. At this thickness:

[p439] An independent zero-heat-storage integration with constant steel heat capacity 600 gives a 90 minute temperature of 581.86°C for , below 603.69°C. Its exact limiting value for that simpler model is  W/(m³ K), confirming that the chosen rounded graphical factor is conservative. The final thickness is also checked below with the EN protected-steel equation and variable heat capacity; the two different heat-storage formulas are not mixed.

[p440] Supplementary thermal consistency calculations

[p441] Use the ISO 834/EN 1991-1-2 standard curve , with  in minutes. The required 0.5 s explicit forward scheme samples the driving gas and steel temperatures at the start of each interval, initially 20°C. Use EN 1993-1-2, 3.4.1.2, carbon-steel heat capacity:

[p443] The units are J/(kg K). For bare steel use equation (4.25), prescribed convection 25, steel emissivity 0.7, fire emissivity 1.0 and configuration factor 1.0:

[p446] For the 15 mm protected column use EN 1993-1-2, 4.2.5.2, equation (4.27):

[p449] Use  for the rising standard-fire curve, as required by the protected-temperature expression. Gas increments use the known start and end times; the heat-transfer driving temperature remains the start-of-step value. Thus no end-of-step gas temperature is substituted into the explicit heat-flow term. The first bare interval has zero heat input, and the first protected interval is clipped to zero cooling.

[p450] The two 10800-step calculations give:

[p451] The bare calculation gives 20.338 minutes to 598.5°C, reproducing the supplied 20.3 minute comparison after rounding. It reaches the independently derived 603.69°C critical temperature at 20.585 minutes. These are different crossing temperatures, not contradictory fire-resistance results.

[p452] At the protected 90 minute temperature 574.749°C, Table 3.1 gives  and . Therefore ,  and :

[p455] Conclusion. The unprotected HEB 340 fails R90. For the prescribed thermal properties and four-sided hollow encasement model, 15 mm total gypsum-board thickness gives 574.75°C at 90 minutes and fire buckling utilization 0.834, satisfying R90. This thickness is a calculation for the specified material properties and continuous hollow encasement; board joints, fixing and continuity must provide that protection configuration. It is not a product-specific certification.

[p456] References

[p457] BS EN 1990:2002+A1:2005 and UK National Annex. Fundamental, accidental and characteristic serviceability combinations; equations (6.10), (6.10a), (6.10b), 6.4.3.3 and 6.5.3; UK Tables NA.A1.1 and NA.A1.2(B).

[p458] BS EN 1991-1-1:2002 and UK National Annex, 6.3.4, category H roofs. BS EN 1991-1-3, alternative snow loading. BS EN 1991-1-7:2006, Annex A.6, vertical tying.

[p459] BS EN 1993-1-1:2005 and UK National Annex. Material properties, classification, cross-section resistance and buckling; Tables 3.1, 5.2, 6.1–6.5; UK NA.2.4, NA.2.15, NA.2.17 and NA.2.18.

[p460] EN 1993-1-5:2006. Sections 3–5 and 7–9, Table 5.1 and Annex A.3: shear lag, plate buckling, shear resistance, flange-induced buckling and stiffeners.

[p461] BS EN 1993-1-8:2005 and UK National Annex. Tables 2.1, 3.3, 3.4 and 4.1; 3.10.2, 4.5, 4.10 and 6.2.7.1. BS EN ISO 898-1 and metric coarse-thread stress-area tables, M20 class 8.8 bolts, As 245 mm².

[p462] SCI P363, Steel Building Design Design Data, 2009, rolled UKB, UKC and UKT and hot-finished SHS property tables. SCI P362, Steel Building Design Concise Eurocodes, Table 4.1, British material-strength basis.

[p463] SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014. General design procedures only: Section 4.5, printed pp. 13–25, and Sections 6.4–6.5, column bearing splices and structural integrity. Case-specific worked solutions were not used.

[p464] BS EN 1993-1-10:2005 and UK National Annex; PD 6695-1-10:2009, 2.2, Table 2. SCI ED007, Selection of steel sub-grade in accordance with the Eurocodes, 2012, general toughness guidance and Appendix A internal-environment thickness table. BS EN 10210-1:2006, S355J2H designation and impact requirements.

[p465] Design Manual for Structural Stainless Steel, third edition, 2006, Part I Recommendations. Tables 2.1, 3.1, 4.2, 4.4, 5.1, 7.1, 7.3 and C.1; Sections 4.4, 4.7, 5.3–5.5 and 7; Appendices B and C. The fourth edition and Part II worked examples were not used.

[p466] Access Steel NCCI SN003b, Elastic critical moment for lateral torsional buckling, general fork-supported critical-moment expression and UDL coefficient. BCSA Handbook of Structural Steelwork Eurocode Edition, Section 3.2, reproduces the UK modified LTB procedure and kc relation.

[p467] EN 1991-1-2:2002, 3.2.1, standard fire and heat transfer. EN 1993-1-2:2005, Table 3.1, 3.4.1.2, 4.2.2, 4.2.3.2 and 4.2.5: fire resistance and unprotected/protected temperature equations. Public standard copy: https://phd.eng.br/wp-content/uploads/2015/12/en.1993.1.2.2005.pdf.

[p468] ECCS Technical Committee 3, No 89, Fire Resistance of Steel Structures, general Sections 4–6, heat-storage correction and nomogram. https://people.fsv.cvut.cz/~wald/edu/134OK33-pozar/ECCS_No_89_Fire_resitance_of_St_Struct.pdf.

[p469] ArcelorMittal Orange Book, HE section dimensions and properties, HE 340 B row. https://orangebook.arcelormittal.com/node/16.


Table 1


No | Case | Assessment

11 | C106 | Bearing column splice and vertical tying

12 | C016 | Opposing beam connections with flexible end plates

13 | C046 | SHS tension member with a bolted tee connection

14 | C066 | Hybrid welded plate girder

15 | C107 | Stainless steel channel supporting a stair flight

16 | C097 | Stainless steel RHS column at ambient temperature and in fire

17 | C055 | Welded hollow section roof truss

18 | C008 | Restrained UKC beam using supplied critical moments

19 | C006 | Restrained UKB beam using supplied critical moments

20 | C080 | HEB column protection for 90 minutes of standard fire


Table 2


Property | Upper 254 by 254 by 73 UKC | Lower 305 by 305 by 118 UKC

Depth and width | 254.1 and 254.6 | 314.5 and 307.4

Web and flange thickness | 8.6 and 14.2 | 12.0 and 18.7

Gross area | 9310 mm² | 15000 mm²

Elastic major-axis modulus | 898000 mm³ | 1760000 mm³

Yield strength | 275 | 265


Table 3


Property | 406 by 178 by 74 UKB | 533 by 210 by 92 UKB | 610 by 229 by 140 UKB

Overall depth | 412.8 | 533.1 | 617.2

Flange width | 179.5 | 209.3 | 230.2

Web thickness | 9.5 | 10.1 | 13.1

Flange thickness | 16.0 | 15.6 | 22.1

Root radius | 10.2 | 12.7 | 12.7


Table 4


Quantity | Smaller beam | Larger beam

Centroid from bottom | 104.916 | 150.602

Second moment IT | 83572690 mm⁴ | 198688976 mm⁴

Elastic modulus Wel T | 324071 mm³ | 597565 mm³

Notch shear area Av N | 3533.80 mm² | 4998.65 mm²

Notch shear resistance Vpl N | 561.07 kN | 793.64 kN

High-shear reduction rho | 0.044935 | 0.149007

Reduced notch moment resistance | 85.11 kNm | 139.84 kNm

Applied notch moment | 44.20 kNm | 67.10 kNm


Table 5


Plate quantity | Smaller 10 mm plate | Larger 12 mm plate

Net shear area per side | 2020 mm² | 3576 mm²

Ant and Anv | 190 and 1730 mm² | 228 and 3228 mm²

Gross shear resistance | 725.10 kN | 1290.17 kN

Net shear resistance | 869.38 kN | 1539.07 kN

Block tearing resistance | 690.99 kN | 1194.99 kN

Governing plate resistance | 690.99 kN | 1194.99 kN

Applied shear | 340 kN | 550 kN


Table 6


Axis | Euler load | Slenderness | Phi | Chi | Buckling resistance

y | 543.890 kN | 0.818438 | 0.937438 | 0.717079 | 237.496 kN

z | 173.096 kN | 1.450767 | 1.809800 | 0.345809 | 114.532 kN


Table 7


Time | Steel temperature

0 min | 20.00°C

5 min | 191.25°C

10 min | 393.79°C

15 min | 558.71°C

20 min | 675.62°C

25 min | 752.35°C

30 min | 802.67°C


Table 8


Temperature | Proof strength factor | Elastic modulus factor | Ultimate strength factor | Parameter g2

800°C | 0.40 | 0.63 | 0.34 | 0.35

900°C | 0.19 | 0.45 | 0.18 | 0.38

At 802.673°C | 0.394386 | 0.625188 | 0.335723 | 0.350802


Table 9


Axis | Phi in fire | Chi in fire | Fire buckling resistance

y | 0.772537 | 0.840349 | 120.744 kN

z | 1.348164 | 0.488271 | 70.156 kN


Table 10


Node | Horizontal coordinate | Vertical coordinate

A | 0 | 0

B | 3500 | 937.822

C | 3751 | 0

D | 7000 | 1875.644

E | 10249 | 0

G | 10500 | 937.822

H | 14000 | 0


Table 11


Member group | Selected SHS | Area | Second moment each axis | Mass

AB BD DG GH | 100 by 100 by 6.3 | 2320 mm² | 3360000 mm⁴ | 18.2 kg/m

AC CE EH | 100 by 100 by 5 | 1870 mm² | 2790000 mm⁴ | 14.7 kg/m

BC CD DE EG | 60 by 60 by 4 | 879 mm² | 454000 mm⁴ | 6.90 kg/m


Table 12


Member | Length | Force divided by F | ULS axial force | State

AB | 3623.467 | −5.795555 | −267.671 kN | Compression

BD | 3623.467 | −5.537013 | −255.730 kN | Compression

DG | 3623.467 | −5.537013 | −255.730 kN | Compression

GH | 3623.467 | −5.795555 | −267.671 kN | Compression

AC | 3751.000 | 5.598076 | 258.550 kN | Tension

CE | 6498.000 | 3.732051 | 172.367 kN | Tension

EH | 3751.000 | 5.598076 | 258.550 kN | Tension

BC | 970.830 | −0.965926 | −44.612 kN | Compression

CD | 3751.539 | 1.866293 | 86.196 kN | Tension

DE | 3751.539 | 1.866293 | 86.196 kN | Tension

EG | 970.830 | −0.965926 | −44.612 kN | Compression


Table 13


Compression group | AB BD DG GH | BC EG

Euler load | 530.408 kN | 998.363 kN

Slenderness | 1.246101 | 0.559068

Phi | 1.386225 | 0.693981

Chi | 0.501616 | 0.904863

Buckling resistance | 413.131 kN | 282.358 kN

Largest compression | 267.671 kN | 44.612 kN

Utilization | 0.6479 | 0.1580


Table 14


Node | Horizontal displacement per F | Downward displacement per F | SLS downward displacement

A | 0 | 0 | 0

B | 0.128973 mm/kN | 0.647874 mm/kN | 21.258 mm

C | 0.053472 mm/kN | 0.662822 mm/kN | 21.748 mm

D | 0.084349 mm/kN | 0.640443 mm/kN | 21.014 mm

E | 0.115226 mm/kN | 0.662822 mm/kN | 21.748 mm

G | 0.039725 mm/kN | 0.647874 mm/kN | 21.258 mm

H | 0.168698 mm/kN | 0 | 0


Table 15


Time | Bare steel | Steel with 15 mm encasement

0 min | 20.00°C | 20.00°C

10 min | 300.51°C | 74.95°C

20 min | 591.23°C | 155.45°C

30 min | 732.09°C | 232.90°C

40 min | 821.67°C | 304.73°C

50 min | 896.77°C | 370.42°C

60 min | 933.33°C | 429.94°C

70 min | 959.31°C | 483.54°C

80 min | 980.94°C | 531.63°C

90 min | 999.72°C | 574.75°C