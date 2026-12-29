[p1] Structural Engineering Worked Solutions

[p2] New Logic Prompts Batch 3 Questions 21 to 24

[p3] Source tasks: ACC_New24_Logic_Level_Task_Prompts.docx

[p4] This final batch completes the 24 questions in the new logic file. Each solution states the model, code selections, numerical development and conclusion. C003 distinguishes the supplied software response points from a slightly higher independently reconciled load. C090 passes the non-sway member check; C079 requires 15 mm total board thickness on the specified thermal model. C108 passes the supplied ULS and separate minimum-resistance checks; numerical tying verification is excluded as requested.

[p5] Unless indicated otherwise, dimensions are in mm, forces in kN, moments in kNm and stresses in N/mm². Calculations retain unrounded values internally. The original case identifiers and order are preserved. British National Annex values apply to C003 and C108. EN recommended values apply to C090 and C079, where no National Annex is specified. These are independent calculations using the general standards, design procedures and section tables identified with each check.

[p6] C003 Roof and end bay bracing actions

[p7] Geometry and equivalent stabilizing load

[p8] Use BS EN 1993-1-1, 5.3.3, equations (5.12)–(5.14), for the elastic imperfection-force method. The bracing span is the 9 m building width. The 3 m end bay is the bracing-system depth in plan; the 1.5 m dimension is the spacing of restraint load-transfer positions. Neither replaces the 9 m span in the imperfection equation. All six roof beams contribute the prescribed coexisting maximum moment of 260 kNm. No beam or CHS resistance check is required.

[p9] For a 356 by 171 by 51 UKB, SCI P363 gives actual overall depth 355.0 mm. Equation (5.14) explicitly uses overall depth rather than the flange-centroid separation:

[p12] The equivalent constant compression-flange force is conservative for a beam whose moment varies along its span [5.3.3, Figure 5.6]. With six equally loaded restrained members:

[p15] The design wind pressure is already factored. The required half-height tributary model gives:

[p18] The entire gable wind is  kN; only 18 kN enters the roof bracing. Do not apply another wind action factor or assign the whole wall load to the roof.

[p19] For first-order bracing deflection , equation (5.13) requires:

[p22] Here lengths are in metres, so the deflection coefficient is:

[p24] Ignoring bracing movement initially gives  kN/m.

[p25] Supplied response points and load reconciliation

[p26] Retain the supplied analysis responses exactly: 0.406 mm under 7.92 kN/m, and 0.422 mm under 8.07 kN/m. Using these displacements with the independently assembled imperfection load gives:

[p29] Thus the supplied final line load 8.07 is not precisely consistent with the actual 355 mm beam depth and the stated six-beam imperfection model. The supplied analysis outputs are not changed or represented as responses to these recomputed loads.

[p30] To close the small remaining load–displacement iteration, adopt an explicit local linear continuation of the two supplied response points. This is an engineering response approximation, not an additional Eurocode coefficient. In mm, with q in kN/m:

[p32] Substitute this relation into the load equation:

[p35] Adopt the rounded envelope q = 8.16 kN/m. It gives  mm, and the corresponding required load is:

[p37] The feedback coefficient is 0.046295, well below unity. This continuation is only 0.09 kN/m above the supplied higher-load response point. The design actions below use the rounded reconciled envelope; values directly associated with the supplied 8.07 kN/m load are also identified for comparison.

[p38] Restraint loads and support reactions

[p39] At the adopted total line load:

[p42] For the seven transfer positions across six 1.5 m intervals, use half tributary widths at the edges:

[p44] Check  kN. These are aggregate loads collected from the gable wind and all six beams. The stabilizing load attributable to one equally loaded beam is  kN/m, giving 1.540 kN at an interior restraint position and 0.770 kN at an edge. Wind adds 3.00 and 1.50 kN respectively to the aggregate interior and edge loads.

[p45] Diagonal action envelope

[p46] For an explicit conservative force path, idealize the roof end bay as a pin-jointed rectangle 9 m wide by 3 m deep, with one tension diagonal active for a given wind direction. Ignore sharing with the compression diagonal. Reverse the active diagonal when wind reverses. The CHS 114 by 5.0 designation is retained; its ability to sustain compression is not inferred or checked.

[p48] The diagonal component parallel to the building length has ratio , so the maximum conservative roof-diagonal action is:

[p50] For a 3 m long by 5 m high end-wall bracing panel, conservatively carry the full corresponding roof-support design reaction into one active wall diagonal:

[p53] The associated vertical couple at the wall-bracing nodes is  kN. These are restraint-system design actions. The balancing forces applied to the restrained beams must remain in a compatible whole-building force model; imperfection forces are not additional external wind.

[p54] BS EN 1993-1-1, 5.3.3(4)–(5), has an additional local-force check at splices in restrained compression members. No such beam splice or rotated plastic hinge is specified here, so neither that local splice force nor the plastic-hinge restraint force in 6.3.5 is added to this elastic assessment.

[p55] Conclusion. On the declared imperfection and tension-only action model, use 8.16 kN/m total roof-bracing load, 36.72 kN at each support, and active diagonal envelopes of 116.12 kN in the roof and 71.37 kN in the end-wall panel. The small difference from the supplied 8.07 kN/m analysis load is explicitly reconciled above. Brace sizing and resistance verification are outside the task.

[p56] C090 HEB 320 first storey beam column

[p57] Section model and classification

[p58] Use the prescribed non-sway model, , and the full 4335 mm LTB segment. Retain  kN,  kNm at the base and −10.6 kNm at the top. Opposite signs refer to the internal member moment diagram. Shear is negligible by instruction. Do not use moment labels from other storeys or infer sway amplification from the surrounding building.

[p59] Use the explicit material basis ,  and . Adopt EN recommended  [EN 1993-1-1, 6.1]. The material preset is retained even though the flange thickness exceeds 16 mm.

[p60] The ArcelorMittal Orange Book HE 320 B row gives:

[p61] Use the catalogue’s rounded properties consistently. For the most conservative uniform-compression classification [Table 5.2]:

[p65] The section is Class 1, including under the stated compression plus bending. There is no effective-area reduction or effective-centroid eccentricity.

[p66] Cross section resistance and compression buckling

[p67] An elastic stress check provides a conservative section proof [EN 1993-1-1, 6.2.1(5) and 6.2.9]:

[p69] The gross axial and plastic moment resistances are:

[p72] For rolled H sections with  and , select curve b about y, , and curve c about z,  [6.3.1.2, Tables 6.1–6.2]. Use:

[p76] For example,  kN. Both flexural compression checks pass.

[p77] For completeness, consider open-section torsional buckling [6.3.1.4]. Use standard end restraint against twist with free warping, consistent with the restrained LTB segment; do not assume enhanced warping fixity. For the doubly symmetric section the shear centre and centroid coincide, so elastic torsional equilibrium gives:

[p80] Use the z-axis curve c for this mode [6.3.1.4(3)]. The resulting ,  and  give  kN, above the governing minor-axis resistance 3967.86 kN. Symmetry decouples the elastic torsional and flexural modes.

[p81] Lateral torsional buckling and member interaction

[p82] Retain the supplied Mcr = 5045.1 kNm from LTBeam for the actual unequal end moments and end restraints. Use the EN general LTB procedure [6.3.2.2], not the British modified rolled-section route. A rolled I section with  uses curve a,  [Tables 6.3–6.4]:

[p87] Select Method 2, Annex B, for the 6.3.3(4) beam-column interaction equations (6.61) and (6.62), with the torsionally susceptible I-section branch, Table B.2. The general LTB curve’s 0.2 plateau parameter is retained; a 0.4 parameter from another LTB method is not substituted.

[p88] For the straight-line end-moment diagram [Table B.3]:

[p91] Let  and . For Class 1 plastic properties, Table B.1 gives:

[p95] For Table B.2, , so its normal Class 1 branch and lower bound apply:

[p99] There is no minor-axis moment, so the  and  moment terms are zero. The two complete active interactions are:

[p102] The equivalent-moment factors belong to the axial–bending interaction model; they do not replace the actual-diagram Mcr or justify an additional Mcr multiplier. Member imperfections are represented by the selected buckling curves and interaction rules, so no extra arbitrary imperfection moment is added.

[p103] Conclusion. The HEB 320 beam-column passes the specified non-sway assessment. The governing interaction is the minor-axis equation at utilization 0.457. This result retains the prescribed 355 MPa strength, unit effective-length factors and supplied LTBeam critical moment.

[p104] C079 Steel temperature and gypsum board thickness

[p105] Thermal model and section factors

[p106] Use the uniform steel-temperature model in EN 1993-1-2, 4.2.5.1, for the unprotected section, and 4.2.5.2 for the protected section. Use the prescribed 598.5°C limiting steel temperature directly. R90 means that this temperature must not be exceeded at 90 minutes in the thermal calculation. A mechanical member-resistance assessment is outside this question.

[p107] Adopt initial steel and gas temperatures of 20°C. For the standard fire, select the recommended convection coefficient 25 W/(m²K), fire emissivity 1.0 and configuration factor 1.0 [EN 1991-1-2, 3.2.1 and 3.1]. Select carbon-steel surface emissivity 0.7 [EN 1993-1-2, 2.2(2)]. The gas temperature is [EN 1991-1-2, equation (3.4)]:

[p109] The manufacturer’s HE 340 B section table gives , , , , root radius  mm and  mm². The four-sided exposed steel contour includes the flange faces, flange tips, web faces and four curved root surfaces:

[p112] Per unit member length, . The unprotected and hollow-box factors are therefore:

[p115] For an I section under nominal fire exposure, include shadowing using equation (4.26a) [EN 1993-1-2, 4.2.5.1]:

[p118] For the board enclosure use its inner box perimeter, without a steel-contour shadow correction [4.2.5.2(4), Table 4.3]. No clearance is specified; adopt the tight hollow box. The same inner-perimeter factor is permitted by 4.2.5.2(4) where a clearance exists. No moisture delay is credited because no moisture or tested delay is supplied.

[p119] Unprotected steel after 30 minutes

[p120] Use steel density  kg/m³ [EN 1993-1-2, 3.2.2]. For the transient calculation use the temperature-dependent steel specific heat from 3.4.1.2, equations (3.2a)–(3.2d), in J/(kgK). With  in °C:

[p125] The supplied constant 600 J/(kgK) is retained for the protection heat-storage correction below; it does not replace the temperature-dependent property in the EN transient calculation.

[p126] Use explicit time increments  s, within the 5 s limit in 4.2.5.1(4). At the start of each step, calculate the net heat flux using EN 1991-1-2, 3.1, equations (3.1)–(3.3):

[p128] Here flux is in W/m² and 273 is the absolute-temperature offset used in the Eurocode radiation equation. Apply EN 1993-1-2, equation (4.25), repeatedly from °C:

[p130] This recurrence, the fire equation and the stated specific-heat branches fully define the calculation. Selected numerical results are:

[p131] The gas temperature at 30 minutes is °C. Repeating with 0.25 s increments gives 732.078°C, a change of 0.013°C. Adopt 732°C for the unprotected steel temperature after 30 minutes.

[p132] Protection heat storage and trial thickness

[p133] Use the supplied hollow gypsum-board properties:  W/(mK),  J/(kgK) and  kg/m³. The heat-storage correction in ECCS No 89, Section 4, is:

[p135] Here  is in metres. The corrected thermal factor is:

[p137] For preliminary sizing, adopt a trial corrected factor H = 900 W/(m³K). This is an explicitly selected trial, not a prescribed Eurocode coefficient. As a numerical check of its thermal significance, integrate : H = 900 gives 581.86°C at 90 minutes, below 598.5°C. The limiting factor for this constant-specific-heat auxiliary model is 944.80 W/(m³K), found by solving for a 90-minute temperature of 598.5°C. The final thickness is verified with the EN protected-steel equation next.

[p138] Setting H = 900 gives:

[p141] Select 15 mm total board thickness, rounded upward from 14.395 mm. At 15 mm:

[p144] Verification of the selected board thickness

[p145] Verify 15 mm directly with EN 1993-1-2, 4.2.5.2, equation (4.27), including the protection heat capacity. Use temperature-dependent  in this EN verification, retain all supplied board properties and use 0.5 s increments, below the 30 s limit [4.2.5.2(3)]. At each step:

[p149] Use  during the rising fire, as expressly required by equation (4.27), and update . The calculated 90-minute result is:

[p151] A 0.25 s increment gives 574.746°C. Directly solving this EN recurrence for the limiting thickness gives 13.924 mm, which is below the selected 15 mm. These checks support the rounded selection without requiring a detailed temperature-history plot.

[p152] Conclusion. The unprotected HEB 340 reaches approximately 732°C after 30 minutes. With the given constant board properties and continuous four-sided hollow encasement, 15 mm total gypsum-board thickness gives approximately 575°C at 90 minutes, satisfying the specified 598.5°C thermal limit. The enclosure, joints and fixing arrangement must retain that continuous protection for the stated duration [EN 1993-1-2, 3.4.3].

[p153] C108 Non bearing column splice

[p154] Assessment route and material basis

[p155] Use the non-preloaded Category A bearing-connection route [BS EN 1993-1-8, 3.4.1 and Table 3.2] and the general non-bearing column-splice procedure in SCI P358, Section 6.6, Checks 1–7, printed pages 184–195. All force crosses the 10 mm gap through plates and bolts. Assess the combined supplied ULS actions first, then the separate minimum moment and shear requirements [BS EN 1993-1-8, 6.2.7.1(13)]. The supplied 460 kN accidental tying tension is recorded; a separate numerical tying check is outside the requested scope.

[p156] Select  and  for member net-section fracture [UK NA to BS EN 1993-1-1, NA.2.15]. Use joint  for bolts and bearing [UK NA to BS EN 1993-1-8, NA.2.2, Table NA.1]; the block-tearing results below also conservatively use 1.25 for their fracture term. Use  N/mm² [BS EN 1993-1-1, 3.2.6].

[p157] Use the thickness-dependent S355 product-strength basis [BS EN 1993-1-1, 3.2.1 and UK NA.2.4; BS EN 10025-2, Tables 7–8; SCI P362, 4.1]. The 8 and 12 mm plates and upper column have  N/mm². The 25 mm packs and 17.3 mm lower flanges have  N/mm². Adopt  N/mm² throughout; the lower 10.3 mm web has  N/mm². SCI P363 gives:

[p158] Geometry and detailing checks

[p159] Preserve both 690 by 210 by 12 mm flange covers, both 350 by 150 by 8 mm web covers and the 340 by 210 by 25 mm upper flange packs. Bolts are M24 class 8.8 in 26 mm holes, threads in the shear planes;  mm² [BS EN ISO 898-1, M24 tensile-stress-area table],  N/mm² [BS EN 1993-1-8, Table 3.1].

[p160] The stated dimensions close exactly: flange length  mm; web length  mm. The upper-column longitudinal web end distance is:

[p162] Retain the explicitly labelled transverse upper-web edge distance  mm. Use 53 mm conservatively for the lower web as well. The nominal upper flange offset is  mm, versus the supplied 25 mm pack. Assume the 0.35 mm fit difference is accommodated in fabrication tolerances; all resistance calculations retain the specified 25 mm pack.

[p163] P358 Check 1 gives:  mm; cover width  mm; cover thickness  mm; web-cover width  mm. Four M24 web bolts per column side exceed the four-M20 recommendation. A solid pack is one ply, below the four-ply limit;  mm. The column changes by one serial size.

[p164] BS EN 1993-1-8, Table 3.3: minimum end/edge distance  mm; minimum longitudinal pitch  mm; minimum transverse pitch  mm. The smallest edge is 35 mm, longitudinal pitches are 80 and 110 mm and transverse pitches are 80 and 100 mm, all adequate. For compression, the governing thin web-cover maximum pitch is  mm, exceeding 110 mm. Its edge limit  mm exceeds 35 and 40 mm; the flange-cover limit is 88 mm, exceeding 50 and 55 mm. Assume ordinary internal exposure.

[p165] The loaded bolt-group length is  mm, so no long-joint reduction applies [3.8]. The upper flange grip is  mm. Packing reduction is necessary as calculated below.

[p166] Force distribution under the supplied actions

[p167] Combine the supplied factored permanent and variable compression:

[p169] Following P358 Checks 2 and 4, distribute axial force by upper-column component area, assign the major-axis moment to a flange couple and assign the shear to the web covers. Use the conservative upper-column overall depth  mm as the couple arm [Check 2]:

[p174] Equilibrium gives  kN. Both flange covers are in compression. Even using permanent compression alone in the P358 tension expression:

[p176] Thus ordinary ULS flange tension does not arise. For comparison, the column elastic extreme stresses are  N/mm² above and  N/mm² below.

[p177] Cover plate compression and web stress

[p178] For a flange cover, , so the P358 Check 2 shortcut  is unavailable. Use buckling length  mm, half-plate widths and curve c,  [P358 Check 2; BS EN 1993-1-1, 6.3.1.2]. Combining two equal half plates gives the following full-width calculation:

[p185] The governing flange-cover compression utilization is 0.8570. Its gross yielding resistance is  kN.

[p186] For each web cover,  kN. As an additional conservative local stability check, apply the same 66 mm buckling length and curve c to an 8 mm plate:  mm²,  mm⁴,  kN, , ,  and  kN. Gross yielding resistance per plate is  kN.

[p187] Include the shear eccentricity from the column end to the web-bolt group centre,  mm [P358 Checks 4–5]. Per plate:

[p191] This is an elastic combined-stress verification [BS EN 1993-1-1, 6.2.1(5)];  also remains below unity with the conservative plate-buckling reduction applied to the maximum normal stress.

[p192] Bolt shear and bearing resistances

[p193] For threads in the shear plane, Table 3.4 gives . The resistance per single shear plane is:

[p195] The upper flange bolts pass through 25 mm of packing, greater than  mm. Apply 3.6.1(12), equation (3.3):

[p198] Hence an eight-bolt upper flange group resists 877.280 kN, and an eight-bolt lower group 1084.416 kN. Each web bolt passes through both web covers and the column web, giving two shear planes and 271.104 kN per bolt. Web bolts have no packs.

[p199] For bearing, use the conservative end-bolt and edge-bolt coefficients for every bolt [Table 3.4]:

[p203] Define Y along the column and X transverse to the bolt lines; interchange the directional edge distances and pitches when evaluating X bearing. These values are per bolt and per connected ply:

[p204] For example, web-cover Y bearing uses  and , giving  kN. Flange-cover Y bearing uses  and , giving 173.538 kN.

[p205] For X bearing the flange-cover, upper-flange, lower-flange and pack alpha values are respectively 0.705128, 0.678205, 1.000000 and 0.705128, with . Web-cover X alpha is ; column-web X alpha is ; both use . These substitutions reproduce the transverse values needed for the minimum-resistance checks.

[p206] Under the ordinary ULS flange load, each bolt carries  kN. This is below the packed upper shear resistance 109.660 kN and the least bearing resistance 173.538 kN. Upper group utilization is 0.8520; the lower group also passes.

[p207] Web bolt group under combined ULS actions

[p208] For each four-bolt group, use coordinates ,  mm. The web force passes through the group centre, and shear causes an in-plane moment  kNm:

[p211] At the governing corner, the direct and moment-induced components add:

[p215] Check orthogonal bearing, as permitted by Table 3.4, note 3. Use the conservative linear sum of component utilizations, so satisfying it also satisfies each individual directional check:

[p218] The two web covers share the bolt force equally, whereas the central column web carries the full bolt force. The thicker lower web has larger bearing resistance and passes.

[p219] End tear paths and net sections

[p220] Check conservative block-tearing paths in the connected plates and upper column using BS EN 1993-1-8, 3.10.2, equations (3.9) and (3.10). For a symmetric two-line group with n rows, longitudinal pitch p and transverse gauge :

[p223] For a single edge strip, use  and half the two-path shear area. Conservatively use the eccentric-path expression:

[p225] For example, the flange-cover shear area is  mm². Its edge areas are  mm² and  mm². The other edge area pairs are 566.58 and 2825.8 mm² for the upper flange, 176 and 648 mm² for each web cover, and 376 and 855.4 mm² for the upper web.

[p226] For flange covers compare 747.456 kN with 1312.774 kN and each equal bolt-line load 373.728 kN with 584.195 kN. For the web assembly, conservatively compare the summed axial-plus-shear force  kN with 541.502 kN in the column web, and half of that force with 428.059 kN in each cover. The governing column-web edge-strip load including the shear moment is  kN. The corresponding per-cover edge load is  kN. These supplementary tear-path checks pass; lower-column components are thicker and have larger end-path resistance.

[p227] The flange-cover tension resistance is needed for the separate minimum moment check. Use BS EN 1993-1-1, 6.2.3, equations (6.6)–(6.7), with two holes at the critical section:

[p231] The block paths above have higher resistance, so  kN. The upper column flange net resistance is  kN, also higher. The lower column flange is stronger.

[p232] Separate minimum resistance requirements

[p233] The weaker upper section is Class 1: ; the flange ratio  and the web ratio  [BS EN 1993-1-1, Table 5.2]. Its section capacities are:

[p237] Therefore the minimum splice actions are [BS EN 1993-1-8, 6.2.7.1(13); P358 Checks 6–7]:

[p241] P358 Check 6 explicitly treats these as stiffness-related minimum checks and recommends that combinations of the minimum forces and moments need not be imposed. Apply each minimum separately, including its own bolt-group eccentricity; the actual combined ULS actions have already been checked above.

[p242] Major-axis minimum moment. Conservatively retain the 209.6 mm lever arm, below the actual external-cover centre spacing:

[p244] This is below flange-cover compression resistance 872.150 kN, tension resistance 729.098 kN and packed bolt-group resistance 877.280 kN. The corresponding moment resistance is  kNm.

[p245] Major-axis minimum shear. The two web covers resist [P358 Check 6(iii)]:

[p247] For the four-bolt web group,  kNm. The moment increment is  kN; the direct shear per bolt is 16.95125 kN. Thus ,  and  kN. Bearing sums are  for the upper web and  for each cover; both pass.

[p248] Minor-axis minimum moment. The elastic in-plane bending resistance of both external flange covers is [P358 Check 7(i)]:

[p250] Each eight-bolt flange group carries  kNm. Its coordinates are  mm and  mm, giving:

[p254] The bolt resultant is 20.94606 kN, below packed resistance 109.660 kN. Flange-cover bearing gives . Column flanges and packs have higher directional bearing resistances.

[p255] Minor-axis minimum shear. P358 Check 7(iii) gives:

[p257] Each flange group carries  kN. The end-to-group-centre lever arm is  mm; therefore  kNm [P358 Check 7(iv)]. Including direct shear and moment:

[p260] The resultant is 12.93452 kN, below 109.660 kN; the cover bearing sum is . All four separate minimum requirements pass.

[p261] Assessment result

[p262] Conclusion. The specified non-bearing splice passes the supplied combined ULS actions and the separate minimum-resistance requirements. Flange-cover compression buckling governs at utilization 0.857, closely followed by packed upper flange-bolt shear at 0.852. The stated 460 kN structural-integrity action is noted; this conclusion covers the requested ULS assessment and does not constitute a separate tying verification.

[p263] References

[p264] EN 1993-1-1:2005, Design of steel structures, General rules and rules for buildings, including the British National Annex where specified. Relevant provisions: 3.2, 5.3.3, Table 5.2, 6.2.1, 6.2.3, 6.3.1, 6.3.2.2, 6.3.3 and Annex B. British national choices are identified beside their use.

[p265] EN 1993-1-8:2005, Design of joints, including its British National Annex. Relevant provisions: 3.4–3.6, Tables 3.1–3.4, 3.8, 3.10.2 and 6.2.7.1(13).

[p266] EN 1991-1-2:2002, Actions on structures exposed to fire, 3.1 and 3.2.1; EN 1993-1-2:2005, Structural fire design, 2.2, 3.2.2, 3.4.1.2, 3.4.3 and 4.2.5. EN 1993-1-2 standard text.

[p267] SCI P363, Steel Building Design Design Data, rolled UKB and UKC section-property tables. SCI P362, Steel Building Design Concise Eurocodes, 4.1, material-property basis.

[p268] SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, Section 6.6, general non-bearing column-splice procedures, Checks 1–7, printed pages 184–195. Only general procedures are used.

[p269] ArcelorMittal Orange Book, HE B section-property table, rows HE 320 B and HE 340 B. Manufacturer section table.

[p270] ECCS Publication No 89, Fire Resistance of Steel Structures, 1995, general Sections 4–6: protection heat storage and section factors. Its corrected thermal factor is used for preliminary sizing; the final protection is checked by EN 1993-1-2 equation (4.27). ECCS general guidance.

[p271] BS EN 10025-2, hot-rolled non-alloy structural-steel product strength tables; BS EN ISO 898-1, metric coarse-thread M24 bolt tensile-stress area. The prescribed bolt class and shear-plane location are retained.


Table 1


No | Case | Assessment

21 | C003 | Roof and end bay bracing actions

22 | C090 | HEB 320 beam column under compression and major axis bending

23 | C079 | Unprotected steel temperature and gypsum board protection

24 | C108 | Non bearing column splice with flange and web cover plates


Table 2


Action | At supplied 8.07 kN/m | Adopted envelope 8.16 kN/m

Total roof-bracing line load | 8.070 kN/m | 8.160 kN/m

Total collected force | 72.630 kN | 73.440 kN

Reaction at each roof-bracing support | 36.315 kN | 36.720 kN

Interior transfer-position load | 12.105 kN | 12.240 kN

Edge transfer-position load | 6.0525 kN | 6.1200 kN

Maximum active roof-diagonal tension | 114.838 kN | 116.119 kN

Active wall-diagonal tension | 70.584 kN | 71.371 kN


Table 3


Property | Adopted value

Depth and width | 320 and 300 mm

Web and flange thickness | 11.5 and 20.5 mm

Root radius and clear web depth | 27 and 225 mm

Area | 16100 mm²

Major and minor second moments | 308000000 and 92400000 mm⁴

Major elastic and plastic moduli | 1930000 and 2150000 mm³

Minor plastic modulus | 939000 mm³

Warping and torsion constants | 2070000000000 mm⁶ and 2300000 mm⁴


Table 4


Quantity | Major axis y | Minor axis z

Euler load | 33969.688 kN | 10190.906 kN

Slenderness | 0.410186 | 0.748895

Phi | 0.619858 | 0.914901

Chi | 0.922011 | 0.694228

Buckling resistance | 5269.757 kN | 3967.862 kN

NEd divided by buckling resistance | 0.323355 | 0.429450


Table 5


Exposure | Steel temperature

10 min | 300.51°C

20 min | 591.23°C

30 min | 732.09°C


Table 6


Property | Upper 203 by 203 by 60 UKC | Lower 254 by 254 by 89 UKC

Overall depth | 209.6 mm | 260.3 mm

Flange width | 205.8 mm | 256.3 mm

Web thickness | 9.4 mm | 10.3 mm

Flange thickness | 14.2 mm | 17.3 mm

Root radius | 10.2 mm | 12.7 mm

Gross area | 7640 mm² | 11300 mm²

Elastic major axis modulus | 584000 mm³ | 1100000 mm³

Plastic major axis modulus | 656000 mm³ | 1220000 mm³

Plastic minor axis modulus | 305000 mm³ | 575000 mm³


Table 7


Connected ply | Y bearing coefficient alpha | Y coefficient k | Y resistance kN | X resistance kN

Flange cover 12 mm | 0.641026 | 2.500000 | 173.538 | 190.892

Upper flange 14.2 mm | 0.641026 | 2.500000 | 205.354 | 217.264

Lower flange 17.3 mm | 0.641026 | 2.500000 | 250.185 | 390.288

Flange pack 25 mm | 0.641026 | 2.500000 | 361.538 | 397.692

Each web cover 8 mm | 0.512821 | 2.069231 | 76.606 | 80.985

Upper column web 9.4 mm | 0.641026 | 2.500000 | 135.938 | 144.095

Lower column web 10.3 mm | 0.641026 | 2.500000 | 148.954 | 157.891


Table 8


Component and end path | Net tension area mm² | Net shear area mm² | Group resistance kN | One edge resistance kN

Flange cover | 888.0 | 4776.0 | 1312.774 | 584.195

Upper column flange | 1050.8 | 5651.6 | 1553.449 | 685.691

Each web cover | 432.0 | 1296.0 | 428.059 | 165.902

Upper column web | 507.6 | 1710.8 | 541.502 | 246.010


Table 9


Required verification | Governing demand and resistance | Result

Actual flange cover compression | 747.456 / 872.150 kN | Pass 0.857

Actual packed flange bolt group | 747.456 / 877.280 kN | Pass 0.852

Actual web bolt bearing | Upper web component interaction 0.810 | Pass

Major axis minimum moment | 58.220 / 152.819 kNm | Pass

Major axis minimum shear | 67.805 / 442.712 kN and bolt checks | Pass

Minor axis minimum moment | 27.069 / 62.622 kNm and bolt checks | Pass

Minor axis minimum shear | 67.805 / 929.696 kN and bolt checks | Pass