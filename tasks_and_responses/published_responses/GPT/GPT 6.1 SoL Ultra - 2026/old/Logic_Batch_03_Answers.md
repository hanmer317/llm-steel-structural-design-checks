[p1] Logic structural engineering answers

[p2] Batch 3 Questions 21 to 30

[p3] This batch gives ten English worked solutions for column bases, connection stiffeners and hollow section members. Each solution identifies the design method, develops the numerical checks and states the conditions attached to its conclusion. All dimensions and actions retain the values in the questions. Calculations use the first generation Eurocodes and the relevant UK National Annexes.

[p4] The strength checks developed below pass under the stated interpretations. The three base plate checks depend on the bedding and anchor hole arrangements described in their solutions. C038 establishes the required panel shear resistance; the horizontal part of the Morris stiffener also needs the bolt row force allocation and the flange termination detail identified there.

[p5] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case numbers follow the supplied sequence and are not consecutive integers.

[p6] Common design basis

[p7] Standards and material values

[p8] References [1] to [9] are listed at the end. Apply BS EN 1993-1-1, Section 6, with its UK NA [1], using . For welds use BS EN 1993-1-8, Sections 2.2 and 4.5 [2], with . Elastic properties are  and  N/mm² [1, Section 3.2.6]. Units are mm, N and N/mm² unless a conversion to kN or kNm is shown. Reported rounding does not replace the unrounded values used in subsequent calculations.

[p9] Use thickness dependent yield strengths from the product standards, as required by the UK NA to [1, Section 3.2.1] and explained in SCI P363 [3, Note 5.1]. In particular, S275 plate has  N/mm² at 20 mm and  N/mm² at 90 mm. The 44.1 mm S355 flange in C031 has  N/mm². The 20.5 mm S275 column flange in C035 and the 16.2 mm S275 flange in C038 have  N/mm². S355 hollow sections up to 16 mm use  N/mm². The adopted S275 ultimate strength for weld checks is  N/mm² [3, Note 5.1; 7, Table 7].

[p10] Hollow section properties

[p11] The following are property table inputs, rather than precomputed case resistances [3, Tables B-20 and B-26]. The 200 by 100 by 10 RHS used in C032 has  mm² from Table B-24. The manufacturing route in that question is unspecified; adopt the hot finished geometry for that local base check. Radii of gyration used below are recalculated from the tabulated rounded  and , so every buckling calculation is internally reproducible.

[p12] For SHS, the properties about both principal axes are equal. For the RHS beam,  mm³,  mm³ and  mm³ [3, Table B-26]. Hollow section flat widths for classification are  and  [3, property table notes].

[p13] Base plate model

[p14] C031 to C033 use SCI P358 Section 7.5, Checks 1 to 4 [4], supported by [2, Sections 6.2.2 and 6.2.5]. Compression passes directly through the fitted column end into the plate; the welds transfer the specified horizontal shear. No overturning moment is supplied or introduced.

[p15] For C30 concrete, the UK values are  and  [6, Sections 2.4.2.4 and 3.1.6 and UK NA]. With the supplied  and :

[p18] The effective width projection permitted by a plate of thickness  is [4, Check 3]:

[p20] Required and available areas are checked separately; the entire plan area is not automatically effective. For holding down bolts, adopt the P358 Section 7.2 recommendation of 6 mm hole clearance. Anchor coordinates selected below are explicit detailing assumptions where the question supplies none.

[p21] Adopt sand cement mortar beneath the plate. The friction coefficient is  [2, Section 6.2.2(6)]. On this load path, friction resists the specified horizontal action and the anchors have no design shear or uplift demand from those actions. Their grade and diameter alone do not establish embedment or concrete breakout resistance. Erection forces, foundation reinforcement and overall foundation capacity remain separate design matters.

[p22] The supplied bearing factors require suitable foundation geometry and grout. P358 Check 1 associates  with foundation depth at least half the larger plate dimension and concrete edge distances at least one quarter of that dimension. For , grout below 50 mm thickness must also be thinner than 0.2 times both plate dimensions and have compressive strength at least  N/mm²; thicker grout requires at least  N/mm² [2, Section 6.2.5(7); 4, Check 1]. These are conditions of using the supplied factors.

[p23] Flexural buckling calculation

[p24] For the hollow section member checks, use [1, Sections 6.3.1.2 and 6.3.1.3, Equations 6.49 to 6.51]:

[p28] Hot finished S355 hollow sections use curve a, , about either axis [1, Tables 6.1 and 6.2]. Compression stiffeners use curve c, , where a reduction is required [5, Section 2.5 Step 6B]. The explicit substitutions appear in each solution.

[p29] C031 Heavy UC column base

[p30] Input and verification route

[p31] Check the S355 305 by 305 by 283 UKC on an 800 by 800 by 90 S275 plate for  kN and  kN. The four anchors are M36 grade 8.8; the specified weld leg is 8 mm. P363 Tables B-8 and B-9 give , , ,  mm and  mm² [3].

[p32] The local column section is compact in compression: the tabulated flange and web ratios are 3.00 and 9.21, below  and  [1, Table 5.2]. Thus:

[p34] This checks the section at the base; member buckling requires the column length and restraints.

[p35] Bearing area and overlapping projections

[p36] P358 Checks 1 and 2 give:

[p39] Use 42 mm holes for the M36 anchors. Conservatively deduct all four holes from the effective area, regardless of their exact coordinates:

[p41] For overlapping flange projections, P358 Check 2 gives . Solve for the projection required after the hole deduction:

[p45] The overlap branch is required, since:

[p47] P358 Check 3 then requires:

[p49] Independently check the resistance at the supplied 90 mm thickness:

[p52] The plate edges do not truncate the assumed effective region. Its net area and resistance are:

[p57] Weld and foundation shear transfer

[p58] Interpret the dimension of 150 mm along the web as providing at least 150 mm total nominal weld length aligned with the shear. Credit only that length; the flange welds provide additional uncredited resistance. Use the simplified weld method [2, Section 4.5.3.3] and conservatively use  with the weaker plate strength of 410 N/mm² [2, Table 4.1]:

[p63] For the adopted bedding:

[p65] The required friction coefficient is . The bearing factor assumptions require foundation depth at least  mm and concrete edge distances at least  mm, together with the grout conditions in the common basis.

[p66] Conclusion. The 90 mm plate, direct bearing compression and credited weld pass. Plate bearing governs at utilization 0.982. This result uses the specified direct bearing contact, the stated bedding and bearing factor conditions; no unspecified anchor embedment resistance is credited.

[p67] C032 RHS column base

[p68] Input and explicit detailing assumptions

[p69] Check the S355 200 by 100 by 10 RHS on a 400 by 300 by 20 S275 plate for  kN and  kN. The anchors are four M20 grade 8.8 and the weld leg is 6 mm. Adopt hot finished RHS geometry, with outer corner radius  mm for the local column and weld checks [3, Note 3.3 and Table B-24].

[p70] Orient the 200 mm side along the 400 mm plate dimension. Select anchor centres at  mm from the plate centre, using 26 mm holes. This provides 40 mm plate edge distances, exceeding  mm [2, Table 3.3]. These coordinates are an adopted layout, not a dimension supplied by the question.

[p71] The wall ratios are  and , both below . The section is Class 1 under compression [1, Table 5.2].

[p73] Effective area and plate thickness

[p74] Use the P358 hollow section effective area model [4, Section 7.5]:

[p77] The internal opening closes when  mm. On the overlap branch:

[p82] Independently use the supplied thickness:

[p88] The selected holes lie outside this region. Its half dimensions are 145.590 and 95.590 mm, while the nearest hole edges are  and  mm. Therefore no anchor hole area is deducted on this adopted layout. A different anchor arrangement needs its own intersection check.

[p89] Weld and foundation shear transfer

[p90] Use the simplified weld method [2, Section 4.5.3.3], with  mm. Conservatively credit only the straight portions of the perimeter weld and exclude the curved corners. The nominal credited length is:

[p92] Deduct  for each of the four straight runs [2, Section 4.5.1]:

[p94] The short runs remain  mm. Conservatively retain  and  N/mm², giving  N/mm². For concentric shear the symmetric weld group has no eccentric moment:

[p97] The required coefficient is . For the supplied bearing factors, foundation depth is at least 200 mm and concrete edge distances at least 100 mm; grout thinner than 50 mm also has to be below  mm and meet the common strength condition.

[p98] Conclusion. The local column section, 20 mm plate, 6 mm perimeter weld and adopted foundation shear path pass. Plate bearing governs at utilization 0.951. The result depends on the explicit hole layout and bedding assumptions.

[p99] C033 CHS column base

[p100] Input and missing material selection

[p101] Check the 273 by 10 CHS on a 400 by 400 by 20 S275 plate for  kN and  kN. The four anchors are M20 grade 8.8, and a 6 mm fillet weld surrounds the CHS.

[p102] The CHS steel grade is not stated. Adopt S275, with  and  N/mm² for the 10 mm wall [7, Table 7]. This is an explicit material selection. Confirmation of a lower grade would require the affected column and weld checks to be revised. The base plate calculation itself uses its specified S275 grade.

[p103] Select 26 mm holes at anchor centres  mm from the plate centre. The plate edge distance is 50 mm, exceeding  mm [2, Table 3.3].

[p104] The CHS is Class 1 because  [1, Table 5.2]. Its section area and local compression resistance are:

[p107] Annular effective bearing area

[p108] P358 Checks 1 and 2 give:

[p111] For a CHS before the internal opening closes:

[p114] This is below  mm, so the annular branch is valid. P358 Check 3 requires:

[p116] At the actual thickness:

[p121] The outer effective radius is 182.090 mm. The nearest edge of each selected hole is at radius  mm, outside the effective annulus. No hole deduction is therefore needed on the adopted layout. The effective area margin is only  mm², so holes intruding into the annulus could matter and must not be ignored on an alternative layout.

[p122] Weld and foundation shear transfer

[p123] For the continuous closed circular weld, assume full throat size through its closure. Its effective length is at least the conservative CHS outside circumference; no start or stop deduction is needed for that continuous full size loop [2, Section 4.5.1].

[p125] With S275 on both sides of the joint, use  [2, Table 4.1]:

[p129] The required friction coefficient is 0.07143. Foundation depth at least 200 mm, concrete edge distances at least 100 mm and the common grout conditions support the specified bearing factors.

[p130] Conclusion. The 20 mm plate and credited local connection resistances pass under the adopted S275 CHS grade, hole positions and bedding. Plate bearing governs at utilization 0.985; its small margin makes those conditions material to the conclusion.

[p131] C035 Full depth compression stiffeners

[p132] Design force and section data

[p133] Use SCI P398 Section 2.5 Step 6B [5], which checks both crushing at the loaded end and buckling of the effective cruciform section. The symmetric full depth stiffeners are fitted for bearing against both column flanges. Opposing equal forces in the double sided joint give no net panel shear from this compression pair.

[p134] The column is S275 254 by 254 by 107 UKC. P363 gives , , ,  and root radius 12.7 mm [3, Table B-8]. Each stiffener has ,  and  mm. Use the specified conservative  N/mm² for both the column and stiffener checks. The effective web length for crushing is the supplied 248 mm.

[p136] Outstand and end crushing resistance

[p137] Step 6B limits the effective stiffener outstand to , with :

[p140] No outstand width reduction is required. At the flange, use the net contact width of 95 mm on each side, rather than the unsniped 110 mm:

[p143] The web and stiffeners contribute  kN and  kN respectively. Their combined crushing resistance exceeds 988 kN.

[p144] Effective cruciform and buckling

[p145] For buckling, P398 Step 6B includes  of web on either side of the stiffener, plus the web crossing the stiffener thickness:

[p151] Adopt the specified full depth buckling length between flange inner faces:

[p155] Step 6B therefore permits flexural buckling reduction to be omitted. Equivalently,  after applying the upper bound, giving an unreduced effective cruciform resistance of  kN. The separate end crushing check remains the lower resistance of 1596.47 kN.

[p156] Welds and usable moment resistance

[p157] P398 Step 6B permits nominal 6 mm leg flange welds when the stiffeners have a bearing fit. That condition is supplied, so the specified 6 mm welds are appropriate; they are not assigned the direct bearing compression force. Retain continuous nominal welds to the web to attach and restrain the plates. A gap at a loaded flange would invalidate the bearing fit assumption and require a force carrying weld design.

[p158] Since the compression zone can balance the entire 988 kN tension sum, no bolt row reduction is needed on account of this compression component. Using the supplied row forces and lever arms [2, Section 6.2.7.2; 5, Section 2.5 Step 4]:

[p161] Conclusion. The specified stiffeners provide adequate compression resistance: . They permit the stated bolt row force set to develop 470.93 kNm with respect to this component. Other connection components remain governed by their separate resistances; this stiffener check does not reverify the unspecified remainder of the connection.

[p162] C038 Morris stiffeners for panel shear

[p163] Method and interpretation of the detail

[p164] Use P398 Section 2.5 Step 6D [5]. Design for the specified target resistance of 1500 kN, which exceeds the actual panel shear of 1344 kN. The given unstiffened web resistance is 1280 kN. Two stiffeners, one each side of the web, are each 100 by 10 mm and inclined at  degrees to the horizontal. Treat the diagonal portions as tension ties for the indicated shear sense; reversal into compression is a different loading condition requiring a buckling check.

[p165] For the S275 686 by 254 by 125 UKB column, P363 gives , , ,  mm [3, Table B-4]. The stiffener itself has  N/mm², but Step 6D uses the lesser column and stiffener strengths. Adopt  N/mm² because the column flange is thicker than 16 mm [7, Table 7].

[p166] The two Section A to A dimensions share an outer edge datum. The corner cut is therefore  mm; it is not a deduction of 75 mm from the 100 mm width. Adopt the resulting net width:

[p168] Gross and net resistance

[p169] Step 6D requires the added horizontal component of diagonal resistance to make up the web resistance shortfall:

[p173] The supplied gross area is  mm². It gives:

[p175] Check the force transfer at the sniped end independently, following the Step 6D requirement that the net area can transfer the diagonal force:

[p179] For a conservative overall panel resistance, limit even the added shear contribution by this smaller net area:

[p182] The stiffener outstand also satisfies the compression outstand limit as a detailing screen:

[p184] This does not establish buckling resistance for a reversed shear case.

[p185] Weld strength and termination requirements

[p186] The specified 8 mm leg gives  mm. Interpret each stiffener attachment as having a weld on both plate faces. P398 Step 6D requires the diagonal to flange termination to use fill in welds with a sealing run and combined throat at least the plate thickness. The throat requirement is:

[p189] The stated weld size can provide the required combined throat, but a simple 8 mm fillet label does not itself establish the fill in and sealing detail. That termination must be shown in the fabrication detail. Step 6D permits nominal 6 or 8 mm leg welds to the column web, so the specified 8 mm web welds satisfy that recommendation.

[p190] The horizontal part of a Morris stiffener acts as a tension stiffener. P398 Step 6A requires its flange weld and net section to be checked for the allocated adjacent bolt row forces. Only the total 1500 kN bolt row resistance is supplied here; the individual row forces, their positions and the horizontal length are not supplied. Consequently that local tension stiffener check cannot be inferred from the 220 kN panel shear shortfall or from the total 1500 kN alone.

[p191] Conclusion. The pair of 100 by 10 mm stiffeners provides at least 1538.40 kN panel shear resistance on the adopted tension tie model, exceeding both 1500 and 1344 kN. Complete connection acceptance also requires the specified diagonal weld termination and a separate check of the horizontal tension stiffener portion using the actual bolt row force allocation.

[p192] C047 Pin ended SHS column

[p193] Section and classification

[p194] Check a hot finished S355 SHS 200 by 200 by 6.3 for  kN over a pin ended length of 6000 mm. Take  mm. There is one 920 kN compression action through the member; the opposing end arrows do not sum to 1840 kN.

[p195] P363 properties are  mm² and  mm⁴ [3, Table B-20]. With [1, Table 5.2]:

[p199] The section is Class 2 in uniform compression, so use the gross area:

[p201] Flexural buckling about either axis

[p202] Use curve a,  [1, Table 6.2]. Both axes give the same result:

[p210] Other instability modes

[p211] For the doubly symmetric closed SHS, the shear centre and centroid coincide, so there is no flexural torsional coupling. A conservative torsional critical load excluding the beneficial warping term is [1, Section 6.3.1.4; 3, Note 6.1]:

[p215] Torsional buckling does not reduce the section resistance. There is no applied bending or shear to combine with the compression.

[p216] Conclusion. The column passes. Equal flexural buckling resistance about either axis governs at 1148.76 kN, with utilization 0.801.

[p217] C048 Laterally restrained RHS beam

[p218] Loading and design effects

[p219] Check the simply supported hot finished S355 250 by 150 by 16 RHS, depth 250 mm vertical, over  mm. It is continuously restrained laterally and has welded sealing plates at the ends. Permanent loads are  kN/m and  kN at midspan; variable loads are  kN/m and  kN at midspan. Treat the stated permanent loads as including the intended permanent load allowance; no separate unsupplied self weight increment is added.

[p220] Use the permitted BS EN 1990 Equation 6.10 persistent ULS combination with the UK NA values  and  [8, Section 6.4.3.2 and UK NA Table NA.A1.2(B)]. The two variable loads belong to the same action, so neither is reduced as an accompanying independent variable action.

[p223] For simply supported bending:

[p227] The support bearing force is 85.875 kN and the applied midspan bearing force is 129 kN. Interpret each 75 mm bearing as a stiff contact extending across the RHS width so that both webs participate, without transverse eccentricity or applied torsion.

[p228] Classification and section resistance

[p229] Use the common P363 beam properties. The compression flange ratio is:

[p231] The web in pure bending has:

[p233] The section is Class 1 [1, Table 5.2]. The web also satisfies the conservative shear buckling screen with :

[p235] No shear buckling reduction is required [1, Section 6.2.6(6); BS EN 1993-1-5, Section 5.1]. The plastic shear area for an RHS is [1, Section 6.2.6(3)]:

[p239] Thus shear does not reduce the plastic moment resistance [1, Section 6.2.8(2)].

[p242] The stated continuous lateral restraint suppresses lateral torsional buckling [1, Section 6.3.2.1(2)].

[p243] Local web bearing

[p244] Use the established hollow section method in P363 Note 9.2 [3]. BS EN 1993-1-5 transverse force rules do not directly cover closed hollow sections. The bearing length  mm is supplied; no extra spread through an unspecified bearing plate thickness is credited.

[p245] The bearing resistance is , with  at an end and  for a continuous web over an internal bearing:

[p248] Local web buckling with bearing eccentricity

[p249] A welded sealing plate is not a welded flange bearing plate. Conservatively use the P363 non welded bearing plate branch at both locations, including its equivalent load eccentricity. The sealing plate at the end allows the two direction dispersion factor of four specified in Note 9.2(b).

[p250] Adopt a conservative pin ended transverse web strip with buckling length equal to the full 250 mm depth and radius . Use curve c, , as a conservative flat web strip selection within this established practice model [1, Section 6.3.1.2; 3, Note 9.2]. This uses no beneficial fixity of the web strip ends.

[p255] P363 Note 9.2(b) gives the eccentricity and frame redistribution coefficient:

[p260] The limiting force in one dispersed web strip, including local bending interaction, is:

[p263] The beam and stiff bearing factors are:

[p266] Take the lesser bearing and buckling resistance at each location:

[p267] Both local transverse force checks pass.

[p268] Variable load deflection

[p269] Use the characteristic variable action, unreduced, for the specified SLS limit [8, Section 6.5.3]. The permanent load deflection precedes the brittle finishes and is excluded as instructed. Elastic simply supported beam formulas give:

[p274] Conclusion. The laterally restrained beam passes section bending and shear, local bearing and web buckling, and the specified variable action deflection check. Deflection has utilization 0.597 and bending 0.584. The sealing plates and the stated lateral restraint form part of this conclusion.

[p275] C049 Lateral torsional buckling of the RHS beam

[p276] Scope and elastic critical moment model

[p277] Only lateral torsional buckling is assessed here. Use the hot finished S355 250 by 150 by 16 RHS and the same specified loads, giving  kNm as independently obtained from . The unrestrained length is 5000 mm with . Interpret the end supports as fork restraints against lateral translation and twist, while allowing the stated end rotations and warping. Sealing plates alone are not a substitute for those support restraints.

[p278] Use the general LTB curve method [1, Section 6.3.2.2], with curve d for other cross sections,  [1, Tables 6.3 and 6.4]. Retain the general curve reduction rather than taking advantage of the optional rolled section modification.

[p279] For , use the doubly symmetric expression in NCCI SN003b, Section 2, Equation 1 [9]. Neglect the beneficial warping term. Place the gravity loads conservatively on the upper RHS face,  mm above its shear centre. For the simultaneous UDL and point load, select a conservative coefficient envelope:  and . This gives no beneficial moment gradient factor and uses the larger destabilizing coefficient of the two simply supported transverse loading cases in SN003b Table 3.2, namely 0.454 for UDL and 0.630 for a midspan point load. It is an explicit conservative envelope, not a tabulated coefficient pair for the combined loading.

[p280] With  and  mm⁴ [3, Table B-26]:

[p286] Slenderness and general curve resistance

[p287] Use  mm³ because the RHS is Class 1 in bending; its ratios 6.375 and 12.625 are below the respective Class 1 limits of 26.849 and 58.580 [1, Table 5.2]. This selects the modulus needed for the LTB calculation and does not repeat the other section resistance checks.

[p294] Independent simplified RHS screening calculation

[p295] P363 Note 8.2.2 gives the simplified RHS formula with conservative , ignoring beneficial warping and load height effects in that particular screening expression:

[p298] Using the P363 UK limiting slenderness of 0.4 gives:

[p300] This confirms that the section is well below the simplified limiting length. The adopted design resistance remains the lower 305.286 kNm from the explicit upper face load and general curve calculation above.

[p301] Conclusion. Lateral torsional buckling resistance is adequate for the specified 5 m beam, at utilization 0.616 on the stated conservative model. This is an LTB conclusion only; it is not a new whole beam adequacy claim.

[p302] C050 SHS under compression and biaxial bending

[p303] Section classification and shear

[p304] Check the hot finished S355 150 by 150 by 6.3 SHS for  kN,  kNm and  kNm. Both moments vary linearly from zero to their stated maxima. Both buckling lengths are 3500 mm. Use a member model consistent with those prescribed lengths and first order moment diagrams; no additional sway action is specified.

[p305] With  mm²,  mm⁴ and  mm³ [3, Table B-20]:

[p307] The section is Class 1 even for uniform compression [1, Table 5.2]. The moment gradients imply small shear forces  kN and  kN. For either direction,  mm² [1, Section 6.2.6(3)]:

[p309] Both shears are far below ; no bending or axial resistance reduction for shear is required [1, Sections 6.2.8 and 6.2.10]. Also , so shear buckling is inapplicable using conservative .

[p310] Cross section interaction

[p311] Use the explicit RHS interaction route in [1, Section 6.2.9.1(5) and (6), Equations 6.39 to 6.41]:

[p317] For the RHS biaxial exponents:

[p320] Flexural buckling resistance

[p321] Curve a applies about either axis [1, Table 6.2]. The calculations are identical:

[p328] The closed doubly symmetric SHS is not susceptible to LTB [1, Section 6.3.2.1(2)], so . As a torsional buckling screen,  kN, giving . Torsion does not govern.

[p329] Method 2 member interaction

[p330] Adopt [1, Section 6.3.3(4), Equations 6.61 and 6.62, Annex B Table B.1], using the Class 1 or 2 RHS branch for members not susceptible to torsional deformation. Table B.3 gives the equivalent uniform moment factor for a linear diagram with end ratio :

[p332] For the diagonal interaction coefficients:

[p335] The upper bound is , so the calculated value governs. By symmetry . The cross coefficients are:

[p337] Check both equations, with  and :

[p342] Conclusion. The SHS passes the section and both member interaction checks. Equation 6.61 governs at utilization 0.859.

[p343] C051 SHS lattice girder top chord

[p344] Actions and classification

[p345] Check the hot finished S355 150 by 150 by 5 SHS using the supplied analysis results:  kN,  kNm and  kN. The end and midspan moments over A to C are  kNm. Adopt the given buckling lengths  and  mm; the lateral restraint at B does not justify shortening the specified in plane buckling length.

[p346] The nodal forces of 22.4 kN are already represented in the supplied member actions and are not added again. Welded joint design is excluded by the question.

[p347] Use  mm²,  mm⁴,  mm³ and  mm⁴ [3, Table B-20]. Under the conservative uniform compression classification:

[p350] The section is Class 2 [1, Table 5.2]. The conservative shear buckling screen is:

[p352] Thus no shear buckling check is required [BS EN 1993-1-5, Section 5.1; 1, Section 6.2.6(6)].

[p353] Section shear and combined compression and bending

[p357] No plastic resistance reduction for shear is required [1, Sections 6.2.8 and 6.2.10]. For compression and bending [1, Section 6.2.9.1, Equation 6.39]:

[p364] Buckling resistance about both axes

[p365] Use hot finished hollow section curve a,  [1, Table 6.2]. For the y axis:

[p371] For the z axis:

[p378] The SHS does not require LTB reduction [1, Section 6.3.2.1(2)]. A conservative torsional screen gives  kN and . Doubly symmetric geometry eliminates flexural torsional coupling.

[p379] Moment factor for the supplied diagram

[p380] Use Method 2, Annex B Table B.1 [1]. Determine  from the complete A to C moment diagram associated with the given 3600 mm buckling length. In Table B.3 the end moment ratio is , the internal moment is opposite in sign, and . Use the concentrated load diagram branch:

[p382] Using the linear end moment factor over only A to B would not represent the prescribed y axis member length. There is no ; take  conservatively for the unused minor axis moment terms.

[p383] Member interaction

[p384] For the Class 2 RHS branch:

[p386] Its upper bound is , so 1.109491 governs. Similarly:

[p388] The upper bound is , so 1.107644 governs. Retain the conservative cross coefficients:

[p390] Although Table B.1 permits  for uniaxial major axis bending, that optional reduction is not used. With , the two checks are:

[p393] Conclusion. The top chord passes the specified section, shear and member interaction checks. The y axis member interaction governs at utilization 0.849. This conclusion uses the supplied analysis actions and buckling lengths; welded joints remain outside the stated scope.

[p394] References

[p395] [1] BS EN 1993-1-1 2005 including applicable first generation amendments and corrigenda and UK National Annex. Sections 3.2.1, 3.2.6, 5.5, 6.2.4 to 6.2.10 and 6.3.1 to 6.3.3; Tables 5.2 and 6.1 to 6.4; Annex B Tables B.1 and B.3. UK NA partial factors and material strength provisions apply. Standard text.

[p396] [2] BS EN 1993-1-8 2005 incorporating corrigenda and UK National Annex. Section 2.2; Table 3.3; Sections 4.5.1 and 4.5.3.3; Table 4.1; Sections 6.2.2, 6.2.5 and 6.2.7.2. Standard text.

[p397] [3] SCI P363 Steel Building Design Design Data reprinted March 2015. Property Tables B-4, B-8, B-9, B-20, B-24 and B-26; explanatory Notes 3.3, 5.1, 6.1, 8.2.2, 9.2 and 10. General rules and property tables are used for the independent calculations. Publication.

[p398] [4] SCI P358 Joints in Steel Construction Simple Joints to Eurocode 3 2014 reprint. Sections 7.2 and 7.5; general base plate design procedures, Checks 1 to 4, printed pages 241 to 244. Publication.

[p399] [5] SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3 2013. Section 2.5 Steps 4, 6A, 6B and 6D; general design procedures for connection moment, full depth compression stiffeners and diagonal stiffeners, particularly printed pages 29 to 36. Publication.

[p400] [6] BS EN 1992-1-1 2004 and UK National Annex. Sections 2.4.2.4, 3.1.6 and 6.7, for concrete factors and concentrated bearing. The base plate application and UK values are also set out in P358 Section 7.5 Check 1.

[p401] [7] BS EN 10025-2 2004 Table 7 and BS EN 10210-1 2006. Product material strengths, applied through BS EN 1993-1-1 Section 3.2.1 and its UK NA; SCI P363 Note 5.1 records the adopted thickness dependent strength basis.

[p402] [8] BS EN 1990 2002 including first generation amendments and UK National Annex. Sections 6.4.3.2 and 6.5.3, Equation 6.10 and UK NA Table NA.A1.2(B), for persistent ULS and characteristic SLS combinations. The L over 360 limit in C048 is supplied by the question.

[p403] [9] SCI NCCI SN003b EN EU Elastic critical moment for lateral torsional buckling. Section 2 Equation 1 and Section 3 Table 3.2, for doubly symmetric members and the simply supported transverse load coefficients. Guidance.

[p404] Shear buckling applicability also uses BS EN 1993-1-5 2006 Section 5.1, with the conservative  explicitly stated in the relevant calculations. Standard text.


Table 1


No | Case | Subject

21 | C031 | Heavy UC base under compression and shear

22 | C032 | RHS base under compression and shear

23 | C033 | CHS base under compression and shear

24 | C035 | Full depth compression stiffeners

25 | C038 | Morris stiffeners for column panel shear

26 | C047 | Pin ended SHS column

27 | C048 | Laterally restrained RHS beam

28 | C049 | Lateral torsional buckling of the RHS beam

29 | C050 | SHS under compression and biaxial bending

30 | C051 | SHS top chord under compression and bending


Table 2


Hot finished section | A mm² | Iy mm⁴ | Iz mm⁴ | Wpl y mm³ | IT mm⁴

SHS 200 by 200 by 6.3 | 4840 | 30100000 | 30100000 | 350000 | 46500000

RHS 250 by 150 by 16 | 11500 | 88800000 | 38700000 | 906000 | 88700000

SHS 150 by 150 by 6.3 | 3580 | 12200000 | 12200000 | 192000 | 19100000

SHS 150 by 150 by 5 | 2870 | 10000000 | 10000000 | 156000 | 15500000


Table 3


Location | Design force kN | Bearing kN | Buckling kN | Governing kN | Utilization

End support | 85.875 | 1215.52 | 1426.26 | 1215.52 | 0.0706

Midspan load | 129.000 | 1760.80 | 1426.26 | 1426.26 | 0.0904