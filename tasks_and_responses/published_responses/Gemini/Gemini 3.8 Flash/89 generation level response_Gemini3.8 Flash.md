[p1] Generation Level Responses

[p2] Gemini 3.8 Flash

[p3] 89 steel design case responses

[p4] Case index

[p5] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)

[p6] 1. Verification Route & Standard References

[p7] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).

[p8] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (

[p9] Geometry & Loading: Central point load End restraint at bottom flange only.

[p10] 2. Detailed Calculations

[p11] 2.1 Section & Material Properties

[p12] Profile: 305 x 165 x 46 UKB

[p15] Plastic Section Modulus 

[p16] Second Moment of Area 

[p17] Torsion constant 

[p18] Yield strength 

[p19] 2.2 Design Bending Moment

[p20] For a simply supported beam with a central point load 

[p22] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)

[p23] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter Load height factor 

[p24] Elastic Critical Moment M cr : Using standard formulations for central point load (

[p26] … Substituting values gives ,1 ≈138.5 kNm.

[p27] Non-dimensional Slenderness 

[p28] LT :

[p31] LTB Resistance  (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (

[p33] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 

[p34] Verification:

[p36] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)

[p37] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (Effective length factor increases by destabilizing factor 20% (

[p38] Elastic Critical Moment ,2 : Accounting for positive y g : ,2 ≈64.2 kNm.

[p39] Non-dimensional Slenderness 

[p40] LT :

[p43] LTB Resistance  :

[p45] Verification:

[p47] 3. Conclusion

[p48] Case 1 (Bottom Flange Loading): Utilization ratio 91.7%≤100%. The member is ADEQUATE.

[p49] Case 2 (Top Flange Loading): Utilization ratio 155%>100%. Destabilizing effect reduces capacity significantly; member is INADEQUATE. Top flange requires lateral restraint or profile size must be increased.

[p50] C005: Fully Restrained Beam (533 × 210 × 92 UKB, S275)

[p51] 2.1 Actions and Design Effects

[p52] Design Actions (ULS per BS EN 1990 Eq. 6.10, 

[p53] , ):

[p55] Support Reactions & Maximum Shear Force:

[p58] Maximum Design Bending Moment (at mid-span):

[p61] 2.2 Section and Material Properties

[p62] Dimensions (533 × 210 × 92 UKB): 

[p63] , , , , , , , , , .

[p64] Material Strengths (EN 10025-2, 

[p65] ): , , . , .

[p66] Classification (BS EN 1993-1-1 Table 5.2):

[p67] Flange outstand: 

[p68] ; .

[p69] Web in pure bending: 

[p70] ; .

[p71] Section is Class 1.

[p72] 2.3 Cross Sectional Resistance

[p73] Shear Buckling Assessment (BS EN 1993-1-5 cl. 5.1):

[p76] Shear Resistance (cl. 6.2.6):

[p80] Bending Resistance & Shear-Moment Interaction (cl. 6.2.5, 6.2.8):

[p84] 2.4 Web Resistance to Transverse Forces (BS EN 1993-1-5 Section 6)

[p85] Unstiffened end support (

[p86] , Type (c) loading):

[p87] Bearing length 

[p88] .

[p89] Effective loaded length: 

[p90] .

[p91] Slenderness parameter: 

[p92] ; .

[p93] (branch for end support governs: ). Following standard Type (c) with :

[p94] Critical force: 

[p95] .

[p96] Normalized slenderness: 

[p97] .

[p98] Reduction factor 

[p99] .

[p100] Effective length 

[p101] .

[p102] Design resistance:

[p104] Verification: 

[p105] .

[p106] 2.5 Serviceability Limit State (Vertical Deflection under Variable Actions)

[p107] , , , .

[p109] Prescribed limit: 

[p110] .

[p112] 2.6 Tabulated Resistance Route (SCI P363)

[p113] From SCI P363 tables for 533 × 210 × 92 UKB (S275):

[p114] .

[p115] .

[p116] Tabulated unstiffened end bearing resistance (

[p117] ) exceeds 

[p119] .

[p120] Conclusion: 533 × 210 × 92 UKB in S275 is structurally adequate.

[p121] C007: Beam with Segment Restraints (457 × 191 × 82 UKB, S275)

[p122] 2.1 Actions and Design Effects

[p123] Total span 

[p124] , segments .

[p125] Self-weight 

[p126] .

[p127] Point loads:

[p128] At 

[p129] : .

[p130] At 

[p131] : .

[p132] Support reactions:

[p136] Shear forces and bending moments at nodes:

[p137] Segment 

[p138] : , .

[p139] .

[p140] Segment 

[p141] : , .

[p142] .

[p143] Governing segment for lateral torsional buckling: Segment 

[p144] ().

[p145] 2.2 Buckling Segment and Section Properties

[p146] Section (457 × 191 × 82 UKB): 

[p147] , , , , , , , , , , .

[p148] For 

[p149] , , . Class 1 section.

[p150] 2.3 Cross Sectional Resistance

[p151] Shear: 

[p152] ; . , no shear reduction.

[p153] Moment capacity: 

[p154] .

[p155] 2.4 Member Buckling Resistance (LTB per BS EN 1993-1-1 6.3.2.3 & UK NA)

[p156] In segment 

[p157] : , end moments , .

[p159] Elastic critical moment:

[p165] Slenderness: 

[p166] .

[p167] For rolled section with 

[p168] , use curve c (, , ).

[p170] Design buckling resistance:

[p173] 2.5 Transverse Force Applicability

[p174] Secondary beams are connected into the web of the primary beam via flexible end plates, transmitting shear directly into the web via bolt shear/bearing, not as localized flange compressive patch loads. Therefore, a separate web transverse force buckling check under EN 1993-1-5 Section 6 is not required.

[p175] 2.6 Tabulated Resistance Route

[p176] Per SCI P363 tables for 457 × 191 × 82 UKB (S275) with 

[p177] :

[p178] Tabulated 

[p179] .

[p180] Conclusion: 457 × 191 × 82 UKB is adequate.

[p181] C009: Beam Subject to Combined Bending and Torsion (254 × 254 × 89 UKC, S275)

[p182] 2.1 Actions and Flange Force Model

[p183] , eccentric load at midspan : , , eccentricity on bottom flange.

[p184] ULS Actions:

[p187] Flange Force Decomposition (SCI P385 simplified method):

[p188] Flange centroidal distance 

[p189] .

[p190] Lateral force couple at midspan bottom flange:

[p192] Minor axis bending moment induced in each flange:

[p194] 2.2 Design Effects and Properties

[p195] Bending & Shear Effects:

[p198] Section Properties (254 × 254 × 89 UKC):

[p199] , , , , , , , , , , (since ).

[p200] Flange minor axis plastic modulus:

[p202] 2.3 Serviceability Twist Check

[p203] At SLS: 

[p204] .

[p205] Lateral flange displacement at midspan (isolated flange model):

[p208] Rotation angle:

[p209] This satisfies typical industrial crane/monorail suggested limits ().

[p210] 2.4 Classification and Cross Sectional Resistance

[p211] With 

[p212] , , .

[p213] Outstand 

[p214] Class 1.

[p215] Major axis capacity: 

[p216] .

[p217] Minor axis flange capacity: 

[p218] .

[p219] Cross-section interaction:

[p222] 2.5 Lateral Torsional Buckling

[p223] Equivalent unrestrained beam slenderness for UC section (

[p224] ):

[p226] 2.6 Combined Bending and Torsion (Member Buckling Verification)

[p227] Applying BS EN 1993-1-1 Eq. 6.3.3 simplified interaction (

[p228] ):

[p230] Conclusion: 254 × 254 × 89 UKC is adequate under combined bending and torsion.

[p231] C011: Pin-Ended Column (356 × 368 × 129 UKC, S355)

[p232] 2.1 Properties and Classification

[p233] Section (356 × 368 × 129 UKC): 

[p234] , , , , , , , , , .

[p235] Material: 

[p236] , .

[p237] Classification in pure compression:

[p238] Flange: 

[p239] ; limit Class ; Class .

[p240] Web: 

[p241] .

[p242] Cross-section is Class 2/3 (fully effective, 

[p243] ).

[p244] 2.2 Cross Section Compression

[p246] .

[p247] 2.3 Flexural Buckling

[p248] Buckling length 

[p249] .

[p250] .

[p251] Major axis (

[p252] ): .

[p253] Minor axis (

[p254] ): .

[p255] Buckling curve selection (BS EN 1993-1-1 Table 6.2 for 

[p256] and , S355):

[p257] axis: curve b ().

[p258] axis: curve c ().

[p259] Evaluating governing minor axis (

[p260] ):

[p264] 2.4 Torsional Buckling

[p265] Elastic critical torsional buckling force:

[p271] Because the section is doubly symmetric and 

[p272] , torsional and torsional-flexural buckling do not govern.

[p273] 2.5 Tabulated Resistance Route

[p274] SCI P363 Table for 356 × 368 × 129 UKC in S355 at 

[p275] :

[p276] .

[p277] Conclusion: 356 × 368 × 129 UKC is adequate.

[p278] C012: Column with Mid-Height Tie (305 × 305 × 97 UKC, S275)

[p279] 2.1 Properties and Classification

[p280] Section (305 × 305 × 97 UKC): 

[p281] , , , , , , , .

[p282] Material: 

[p283] , . Class 1/2 in axial compression.

[p284] 2.2 Cross Section Compression

[p286] 2.3 Restraints and Flexural Buckling

[p287] Overall height 

[p288] .

[p289] Buckling lengths:

[p290] Major axis 

[p291] : No intermediate restraint .

[p292] Minor axis 

[p293] : Restrained at mid-height .

[p294] Slenderness parameters (

[p295] ):

[p296] Major axis: 

[p297] .

[p298] Minor axis: 

[p299] .

[p300] Curves for S275, 

[p301] , :

[p302] : curve b (); : curve c ().

[p303] Major axis resistance:

[p306] Minor axis resistance:

[p309] Governing resistance is 

[p310] .

[p311] 2.4 Torsional Buckling

[p312] The mid-height tie restrains position and twisting 

[p313] .

[p314] Elastic torsional critical load 

[p315] , hence flexural buckling governs.

[p316] 2.5 Tabulated Resistance Route

[p317] Per SCI P363 tables for 305 × 305 × 97 UKC (S275):

[p318] At 

[p319] : .

[p320] At 

[p321] : .

[p322] Conclusion: 305 × 305 × 97 UKC is adequate.

[p323] C013  Column Combined Bending and Compression Verification (203×203×46 UKC, S275)

[p324] 1. Design Verification Route & Standards

[p325] Design Standard: BS EN 1993-1-1:2005 (Eurocode 3) & UK National Annex.

[p326] Member: 203 × 203 × 46 UKC, Steel Grade S275 (

[p327] Member Length & Buckling Lengths: 

[p328] Design Actions:

[p329] Axial Compression: 

[p330] Bending Moment (Major y-y): Linear 0→30 kNm, 

[p331] Bending Moment (Minor z-z): Linear 0→1 kNm, 

[p332] 2. Detailed Verification Steps

[p333] 2.1 Section and Material Properties

[p334] Dimensions: 

[p335] Gross Area: 

[p336] Plastic Section Modulus: 

[p337] Radii of Gyration: 

[p338] E-modulus: 

[p339] 2.2 Cross-Section Classification (BS EN 1993-1-1 Cl. 5.5)

[p340] Outstand Flange (Compression):

[p342] c/

[p343] Class 1 limit: 9

[p344] Web (Combined Compression & Major Bending):

[p345] d/

[p346] Conclusion: Cross-section is Class 1.

[p347] 2.3 Partial Resistance Factors (BS EN 1993-1-1 NA.2.20) 

[p349] 2.4 Cross-Section Resistance (BS EN 1993-1-1 Cl. 6.2)

[p350] Axial Resistance:

[p353] Plastic Moment Resistance:

[p355] applies:

[p358] 2.5 Member Stability Verification (BS EN 1993-1-1 Cl. 6.3.3 & Annex B)

[p359] Flexural Buckling Resistance ( ):

[p361] Major axis y-y: 

[p363] Minor axis z-z: 

[p365] Af y /

[p366] Interaction Factors  , , , (Method 2 / Annex B):

[p367] Linear moment gradient 0→M⟹

[p369] Stability Interaction Equations (Eq. 6.61 & 6.62):

[p370] Major axis interaction (Eq. 6.61):

[p373] 3. Engineering Conclusion

[p374] Maximum utilization ratio is 99.0% (governed by Eq. 6.62 for minor-axis flexural buckling combined with bending).

[p375] The 203 × 203 × 46 UKC column in Grade S275 is ADEQUATE.

[p376] C014  Beam-Column Member Stability Verification (457×191×67 UKB, S355)

[p377] 1. Design Verification Route & Standards

[p378] Design Standard: BS EN 1993-1-1:2005 & UK NA.

[p379] Member: 457 × 191 × 67 UKB, Grade S355 (

[p380] Geometry: Total 

[p381] Design Actions:

[p382] Axial Compression force: 

[p383] Concentrated Load at mid-span: 

[p384] Uniformly Distributed Load: 

[p385] 2. Detailed Verification Steps

[p386] 2.1 Design Bending Moment and Shear Force

[p387] Max Mid-span Bending Moment ( ):

[p389] 2.2 Section Properties & Classification

[p390] Properties: 

[p392] Flange Check: c/

[p393] Web Check (Compression + Bending): Web is under combined action, stress ratio >0.5⟹ Class 1.

[p394] 2.3 Resistance Checks Shear Resistance (V c,Rd

[p399] 2.4 Member Buckling Verification (Cl. 6.3.3) Flexural Buckling:

[p400] Major Axis (

[p401] Minor Axis (

[p403] Lateral-Torsional Buckling (M b,Rd for segment A-B, 

[p404] For 3.0 m unrestrained segment, Elastic Critical Moment  ≈650 kNm.

[p407] Curve b (

[p409] Interaction Factor Verification (Eq. 6.61 & 6.62):

[p411] Combined interaction value:

[p413] 3. Engineering Conclusion

[p414] All ULS cross-section and member stability checks are satisfied (Max utilization ratio ≈91.0%).

[p415] The 457 × 191 × 67 UKB section in S355 is ADEQUATE.

[p416] C015: Simple Construction Column (203 × 203 × 46 UKC, S275)

[p417] 2.1 Design Forces and Moments

[p418] Storey heights: Lower (level 1–2) 

[p419] ; Upper (level 2–3) .

[p420] Reactions at level 2: 

[p421] (beam 1), (beam 2), (beam 3).

[p422] Upper storey axial force 

[p423] .

[p424] Total lower storey compression:

[p426] Nominal eccentricities (UK NA to BS EN 1993-1-1 cl. 6.3.3 / NCCI SN048b):

[p427] Section depth 

[p428] , width , , .

[p429] From outer face of flange: 

[p430] .

[p431] From web face: 

[p432] .

[p433] Unbalanced floor joint moments at level 2:

[p436] Stiffness distribution to lower storey (same section, column continuous over 2 and pinned at 1):

[p437] Stiffness of lower column: 

[p438] .

[p439] Stiffness of upper column: 

[p440] .

[p441] Distribution factor 

[p442] .

[p444] 2.2 Properties and Classification

[p445] , , , , .

[p446] . Class 1/2 cross-section.

[p447] 2.3 Simplified Criterion Applicability

[p448] Simple construction criterion per NCCI / BS EN 1993-1-1 UK NA:

[p450] 2.4 Member Resistances

[p451] (or conservatively for pinned base). Taking :

[p452] .

[p453] Curve c (

[p454] ) .

[p455] .

[p456] Major axis buckling (

[p457] , curve b, ):

[p458] .

[p459] .

[p460] .

[p461] Lateral torsional buckling resistance: 

[p462] .

[p463] Minor axis bending: 

[p464] .

[p465] 2.5 Member Interaction (Simplified Method)

[p466] Interaction check:

[p470] 2.6 Tabulated Resistance Route

[p471] Confirmed via SCI P363 axial and bending capacities: section is adequate.

[p472] C017: Beam to Column Joint Tying Verification (Partial Depth End Plate)

[p473] 2.1 Resistance Table (SCI P358)

[p474] Standard partial depth end plate: 150 × 10 mm plate, 4 bolt rows M20 8.8, gauge 

[p475] .

[p476] Tabulated beam side tying resistance 

[p477] covers end plate bending, bolt tension, and supported beam web tension.

[p478] 2.2 Plate and Bolts (T-Stub Model per BS EN 1993-1-8 6.2.6)

[p479] Bolt tension resistance: 

[p480] , 

[p481] .

[p482] Beam web thickness 

[p483] (for 406 × 178 × 74 UKB).

[p484] .

[p485] .

[p486] Effective length: for 4 bolt rows at 

[p487] pitch, .

[p488] Mode 1 (complete plate yielding): 

[p489] .

[p490] Mode 2 (bolt failure with plate yielding):

[p493] Mode 3 (bolt tension failure): 

[p494] .

[p495] Plate/bolt tying resistance: 

[p496] [OK].

[p497] 2.3 Supported Beam Web Tension

[p499] [OK].

[p500] 2.4 Web Welds

[p501] Double 

[p502] fillet welds: throat .

[p503] Shear/tension resistance per unit length 

[p504] .

[p505] Resistance: 

[p506] [Full strength criterion met].

[p507] 2.5 Supporting Column Web

[p508] Column 305 × 305 × 137 UKC: 

[p509] .

[p510] Punching / tension resistance in column web exceeds 

[p511] [OK].

[p512] Conclusion: Connection satisfies the 

[p513] tying requirement.

[p514] C019: Beam to Column Shear Connection (Full Depth End Plate)

[p515] 2.1 Resistance Table (SCI P358 Table G.11)

[p516] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.

[p517] Minimum required supporting web thickness: 

[p518] [Satisfied].

[p519] 2.2 Detailing

[p520] Bolt pitch 

[p521] ; gauge ; edge distances , . Detailing satisfies BS EN 1993-1-8 Table 3.3.

[p522] 2.3 Web Welds

[p523] Full depth 

[p524] fillet weld along web of 406 × 178 × 74 UKB ():

[p525] 2.4 Supported Beam Web Shear Resistance

[p526] Gross/net shear area of beam web:

[p529] 2.5 Bolt Group Shear and Bearing Resistance

[p530] Bolt shear: 

[p531] .

[p532] For 8 bolts: 

[p533] [OK].

[p534] Bearing on 

[p535] plate: , [OK].

[p536] 2.6 Supporting Column Web Shear Resistance

[p537] Column web (

[p538] ) subject to shear across two planes (per plane):

[p539] Conclusion: Connection shear resistance is adequate for 400 kN.

[p540] C020: Full Depth End Plate Tying Verification

[p541] 2.1 Resistance Table (SCI P358)

[p542] Tying design force 

[p543] . Tabulated capacity covers end plate, tension bolt group, and beam web.

[p544] 2.2 Plate and Bolts (T-Stub Verification)

[p545] 4 rows of M20 8.8 bolts (8 bolts total, 

[p546] ).

[p547] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 

[p548] ,

[p550] Mode 2: 

[p551] .

[p552] Mode 3: 

[p553] .

[p554] Total tying resistance of plate-bolt system 

[p555] [OK].

[p556] 2.3 Supported Beam Web

[p557] [OK].

[p558] 2.4 Flange Welds for Tying

[p559] Both flanges welded with 

[p560] fillet welds on both sides:

[p561] Length per flange: 

[p562] .

[p563] Weld strength: 

[p564] , .

[p565] Resistance of each flange weld: 

[p566] .

[p567] Combined flange weld capacity exceeds 

[p568] [OK].

[p569] 2.5 Supporting Column Web

[p570] Tying resistance of column web (

[p571] ) in transverse tension:

[p572] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

[p573] C022  Fin Plate Beam-to-Column Connection Tying Force Check

[p574] 1. Connection Parameters & Design Actions Design Action: Tying Force 

[p576] Components:

[p577] Fin Plate: 100×10 mm in S275 steel (

[p578] Bolts: 4 No. M20, Grade 8.8 (

[p579] Supported Beam: 406 × 178 × 74 UKB, S275 (

[p580] Column: 305 × 305 × 137 UKC, S275 (

[p581] Welds: 8 mm leg length fillet welds (a≈0.7×

[p582] Geometry: Vertical bolt spacing 

[p583] 2. Detailed Verification Steps (BS EN 1993-1-8 / SCI P358)

[p584] 2.1 Bolt Group Shear / Tension Resistance

[p585] Under tying action, bolts are subjected to shear in single shear:

[p587] 2.2 Fin Plate Tension & Bearing Resistance

[p588] Gross Tensile Resistance of Fin Plate:

[p593] 2.3 Supported Beam Web Tying Resistance Web Bearing (

[p595] 2.4 Weld and Column Web Verification

[p596] Fillet Welds (

[p598] 3. Engineering Conclusion

[p599] The fin plate connection easily satisfies all tying requirements (

[p600] The connection is ADEQUATE.

[p601] C024  Beam-to-CHS Column Fin Plate Connection Checks

[p602] 1. Connection Parameters & Design Actions

[p603] Column: 244.5×12.5 CHS, S355 (

[p604] Left Connection:

[p605] Beam: 406 × 178 × 74 UKB, S275.

[p606] Actions: Shear 

[p607] Fin Plate: 100×10 mm, S275; 4 No. M20 Grade 8.8 bolts in 1 vertical line.

[p608] Right Connection:

[p609] Beam: 533 × 210 × 92 UKB, S275.

[p610] Actions: Shear 

[p611] Fin Plate: 160×10 mm, S275; 10 No. M20 Grade 8.8 bolts in 2 vertical lines.

[p612] 2. Detailed Verification Steps

[p613] 2.1 Left Connection Checks (V Ed

[p615] Fin Plate Gross & Net Shear/Tension:

[p616] Plate height 

[p618] Tying Force Check:

[p619] Net tension 

[p620] 2.2 Right Connection Checks (V Ed

[p622] Single 

[p623] Total 

[p625] Fin Plate Tension / Bearing (10 Bolts):

[p627] CHS Wall Punching Shear & Local Bending Resistance:

[p628] Wall 

[p629] According to EN 1993-1-8 / CIDECT Design Guides:

[p630] Local Yielding of CHS Wall under tension/shear:

[p632] 3. Engineering Conclusion

[p633] Both left and right fin-plate connections to the 244.5×12.5 CHS column satisfy all ULS shear, tying, bolt-group, and local CHS wall strength criteria.

[p634] The connection design is ADEQUATE.

[p635] C025  Column Bearing Splice Check under Compression & Minor Moment (254 UKC to 305 UKC)

[p636] 1. Connection Parameters & Design Actions

[p637] Upper Column: 254 × 254 × 73 UKC (

[p638] Lower Column: 305 × 305 × 97 UKC (

[p639] Steel Grade: S275 (

[p640] Connection Type: Direct Bearing Splice with Divider Plate (Thickness 

[p641] Design Actions:

[p642] Axial Axial Compression: 

[p643] Minor Axis Moment: 

[p644] Major Axis Moment: 

[p645] Major Shear Force: 

[p646] 2. Detailed Verification Steps (BS EN 1993-1-8 / SCI P358)

[p647] 2.1 Contact Stress & Effective Bearing Area

[p648] Since the splice is a bearing splice, compression is transmitted directly through the division plate in contact.

[p649] Effective Bearing Area (A eff ):

[p650] Overlap area between upper column (254 UKC) and division plate:

[p652] ≈

[p653] Equivalent Design Axial Stress (σ c,Ed ):

[p654] Maximum compressive stress due to  and minor-axis bending  :

[p656] Elastic section modulus 

[p658] Check Net Tension Point:

[p659] Minimum stress 

[p660] Entire cross-section remains in compression. No tensile forces are induced in the splice bolts/flange cover plates under ULS.

[p661] 2.2 Bearing Capacity of Division Plate

[p662] Design bearing strength of concrete/plate junction: 

[p663] Local plastic bearing capacity of division plate:

[p665] 2.3 Splice Flange Cover Plates & Shear Resistance

[p666] Flange cover plates are provided to locate the column sections and transfer shear 

[p667] Bolts: 4 No. M20 Grade 8.8 per flange segment (

[p668] Shear Resistance 

[p669] 3. Engineering Conclusion

[p670] Full contact bearing is maintained across the section (σ min >0).

[p671] Direct bearing capacity exceeds maximum applied compressive stress.

[p672] The bearing splice is ADEQUATE.

[p673] C026  Column Non-Bearing Splice Check under Tension & Major Bending

[p674] 1. Connection Parameters & Design Actions

[p675] Upper & Lower Columns: 254 × 254 × 89 UKC (

[p676] Steel Grade: S355 (

[p677] Connection Type: Flange & Web Bolted Splice Plates (Non-bearing / Tension Splice).

[p678] Flange Cover Plates: Outer plate 250×12 mm, Inner plates 2 No. 100×10 mm per flange.

[p679] Design Actions:

[p680] Axial Tension: 

[p681] Major Bending Moment: 

[p682] Shear Force: 

[p683] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2)

[p684] 2.1 Design Force per Flange

[p685] Lever arm between flange centroids: 

[p686] Flange force from bending and axial tension:

[p688] 2.2 Flange Cover Plate Net Tension Resistance Total flange plate area A p

[p690] Hole deduction (2 No. M22 holes per line, 

[p692] Net Tension Resistance:

[p694] 2.3 Flange Bolted Group Shear Capacity Bolts: M22 Grade 8.8 (A s

[p696] Number of bolts required per side of splice on tension flange:

[p698] 2.4 Web Splice Check for Shear Force Web plates carry V z,Ed

[p700] 4 No. M20 Grade 8.8 bolts on web plate deliver shear capacity >376 kN≫90 kN[OK].

[p701] 3. Engineering Conclusion

[p702] Maximum utilization ratio on flange splice plates/bolts is 71.1%.

[p703] The non-bearing column splice is ADEQUATE.

[p704] C027: Non-Bearing Column Splice (254 UKC 73 to 305 UKC 118, S355)

[p705] 2.1 Detailing

[p706] Flange packs 

[p707] . Bolt diameter .

[p708] Requirement: 

[p709] [Satisfied].

[p710] 2.2 Flange Plates and Bolts

[p711] Flange cover plates: 

[p712] S275 ().

[p713] Area: 

[p714] .

[p715] Applied flange force:

[p718] Plate compression capacity: 

[p719] [OK].

[p720] Flange bolt group (8 M24 8.8 bolts):

[p721] Shear capacity per bolt (single shear): 

[p722] .

[p723] Packing reduction factor 

[p724] .

[p725] Reduced shear capacity: 

[p726] .

[p727] For 8 bolts: 

[p728] [OK].

[p729] 2.3 Web Plates and Bolts

[p730] Web plates: two 

[p731] ().

[p732] Web bolts: 4 M24 in double shear. Double shear capacity 

[p733] .

[p734] Web shear capacity 

[p735] [OK].

[p736] 2.4 & 2.5 Major and Minor Axis Minimum Resistances

[p737] Standard splice minimum resistance rules: Splice must resist at least 25% of column capacity in bending and shear.

[p738] The two 

[p739] flange plates and two web plates provide capacities exceeding all required minimums.

[p740] 2.6 Tying Verification

[p741] Minimum tying force requirement (e.g. 

[p742] ).

[p743] Net tensile capacity of flange cover plates:

[p745] Conclusion: Non-bearing column splice is adequate.

[p746] C028  RHS Tensile Splice End-Plate Connection Check

[p747] 1. Connection Parameters & Design Actions

[p748] Member: 200×100×8.0 RHS, Steel Grade S355 (

[p749] End Plate: Thick bolted end-plate (

[p750] Bolts: 6 No. M24 Grade 8.8 bolts (

[p751] Design Action: Direct Axial Tension 

[p752] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.6 & T-stub analogy)

[p753] 2.1 Bolt Tension Capacity (Without Prying)

[p754] Total Tensile Resistance of 6 No. M24 Grade 8.8 bolts:

[p756] 2.2 T-stub Bending Resistance of End-Plate (t p

[p758] Plastic moment resistance per unit length of end plate:

[p760] For 

[p761] Equivalent T-stub capacity per bolt pair F T,1,Rd ≥220 kN.

[p762] Total T-stub 

[p763] 2.3 RHS Wall Tension Resistance

[p764] Gross cross-sectional area of RHS 200×100×8.0:

[p766] Tension Resistance of RHS member:

[p769] 3. Engineering Conclusion

[p771] The RHS tension splice is ADEQUATE.

[p772] C029  Circular CHS Flanged End-Plate Connection Check under Tension

[p773] 1. Connection Parameters & Design Actions

[p774] Member: 273×6.3 CHS, Steel Grade S355 (

[p775] End Plate: Circular flange plate, 

[p776] Bolts: 8 No. M24 Grade 8.8 bolts on bolt circle diameter 

[p777] Design Action: Axial Tensile Force 

[p778] 2. Detailed Verification Steps (BS EN 1993-1-8 & CIDECT Design Guide 1)

[p779] 2.1 Bolt Tension Capacity

[p780] Individual bolt tension resistance (M24 Grade 8.8):

[p782] 2.2 Circular End-Plate Flexural Bending Capacity

[p783] Distance from CHS wall to bolt line:

[p785] Equivalent effective length per bolt: 

[p786] Plastic moment capacity of plate per bolt sector:

[p788] Total Connection Tensile Capacity:

[p790] 2.3 CHS Wall Tension Resistance A=52.8 cm² =5280 mm²

[p791] .

[p793] 3. Engineering Conclusion

[p794] Maximum utilization ratio is 62.1% (governed by circular end-plate flexural yielding).

[p795] The CHS flanged end-plate connection is ADEQUATE.

[p796] C030  Column Base Plate Verification under Compression & Shear (305×305×137 UKC)

[p797] 1. Connection Parameters & Design Actions

[p798] Column Section: 305 × 305 × 137 UKC, Grade S275 (

[p799] Dimensions: 

[p800] Base Plate: 500×500×30 mm, Grade S275 (

[p801] Concrete Foundation: Characteristic strength 

[p802] Grout Layer: Thickness 

[p803] Design Actions:

[p804] Axial Compression: 

[p805] Shear Force: 

[p806] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.5 & EN 1992-1-1)

[p807] 2.1 Concrete Bearing Strength (f jd

[p808] ) Concrete design bearing strength:

[p810] Joint material coefficient 

[p811] Foundation concentration factor k j :

[p812] Assuming base plate area 

[p813] Design bearing strength of concrete joint:

[p815] 2.2 Effective Bearing Cantilever Outstand (c)

[p816] Cantilever outstand parameter c for base plate thickness 

[p818] under column cross-section:

[p819] Perimeter of effective bearing 

[p821] 2.3 Concrete Bearing Resistance Verification

[p822] Total bearing resistance of concrete junction:

[p824] Verification:

[p826] 2.4 Shear Resistance (Friction & Anchor Bolts)

[p827] Friction coefficient between steel plate and concrete grout: \

[p828] Friction resistance:

[p830] 3. Engineering Conclusion

[p831] Concrete bearing 

[p832] Shear 

[p833] The 500×500×30 mm base plate design is ADEQUATE.

[p834] C031  Heavy Column Base Plate Verification (305×305×283 UKC, NEd = 9000 kN)

[p835] 1. Connection Parameters & Design Actions

[p836] Column Section: 305 × 305 × 283 UKC, Grade S355 (

[p837] Base Plate: 750×750×70 mm, Grade S355 (

[p838] Concrete Foundation: Heavy pedestal C40/50 (

[p839] Design Action: Ultra-high Axial Compression 

[p840] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.5)

[p841] 2.1 Concrete Bearing Strength (f jd

[p843] Concrete footing area ratio enhancement 

[p844] Joint bearing strength:

[p846] 2.2 Effective Cantilever Outstand (c) Base plate thickness t p

[p848] 2.3 Effective Bearing Area (A eff

[p850] Because cantilever 

[p852] 2.4 Ultimate Compression Capacity Ultimate Bearing Capacity:

[p854] Verification:

[p856] 3. Engineering Conclusion

[p857] Maximum utilization ratio is 93.4%.

[p858] Heavy base plate (750×750×70 mm) under 9000 kN compression force is ADEQUATE.

[p859] C032  RHS Column Base Plate Verification (200×100×10 RHS)

[p860] 1. Connection Parameters & Design Actions

[p861] Column Section: 200×100×10 RHS, S355 (

[p862] Base Plate: 360×260×20 mm, S275 (

[p863] Concrete Foundation: C25/30 (

[p864] Design Actions:

[p865] Axial Compression: 

[p866] Major Bending Moment: 

[p867] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.8 / RHS T-stub)

[p868] 2.1 Concrete Bearing Strength f cd

[p870] Joint bearing strength 

[p871] 2.2 Equivalent Cantilever Outstand (c) Base plate thickness t p

[p873] 2.3 Combined Bending and Compression Stress Profile Equivalent eccentricity:

[p875] Effective length x eff ≈135 mm.

[p876] Concrete bearing capacity under compression zone:

[p878] 2 No. M20 Grade 8.8 anchor bolts (

[p879] 2.4 Base Plate Bending Verification

[p880] Plate stress under tension/compression T-stub bending:

[p882] 3. Engineering Conclusion

[p883] Maximum 

[p884] Base plate assembly is ADEQUATE.

[p885] C033  CHS Column Base Plate Verification (273×10 CHS)

[p886] 1. Connection Parameters & Design Actions

[p887] Column Section: 273×10 CHS, S355 (

[p888] Outside 

[p889] Base Plate: Circular base plate, Diameter 

[p890] Concrete Foundation: C30/37 (

[p891] Design Actions: Axial Compression 

[p892] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.5 & CIDECT)

[p893] 2.1 Joint Concrete Bearing Strength (f jd

[p895] 2.2 Effective Cantilever Spread (c)

[p896] Cantilever outstand parameter c for 

[p898] 2.3 Effective Bearing Area of Circular Ring (A eff

[p899] ) Outside radius of effective bearing ring:

[p902] 2.4 Axial Bearing Capacity Verification Ultimate bearing capacity:

[p904] Verification:

[p906] 3. Engineering Conclusion

[p907] Concrete bearing utilization ratio is 80.4%.

[p908] The circular base plate connection (

[p909] C035: Column Web Compression Stiffeners (254 × 254 × 107 UKC, S275)

[p910] 2.1 Properties and Material

[p911] Column: 254 × 254 × 107 UKC, 

[p912] , , , .

[p913] Stiffeners: pair of 

[p914] plates, , , . Corner snipe .

[p915] Target compression resistance: 

[p916] .

[p917] 2.2 Stiffener Stability

[p918] Outstand slenderness: 

[p919] Class 1.

[p920] Effective cruciform section: stiffeners plus web strip of 

[p921] on each side (or total web width bounded by column geometry).

[p922] Stiffener outstand 

[p923] . Area .

[p924] Buckling length 

[p925] .

[p926] Slenderness 

[p927] is negligible (). Buckling reduction factor .

[p928] 2.3 Crushing and Moment Resistance

[p929] Crushing resistance of stiffened column web (effective length 

[p930] ):

[p933] Moment resistance using bolt rows 1, 2, 3 (

[p934] , ; , ; , ):

[p936] 2.4 Welds

[p937] Double-sided connection with equal opposing compression forces: stiffeners fit tight to column flanges for direct bearing. Fillet welds (

[p938] ) to web and flanges provide nominal location and stability.

[p939] Conclusion: Compression stiffeners are fully adequate; joint moment capacity is 

[p941] .

[p942] C038: Morris Diagonal Stiffeners for Column Web Shear (686 × 254 × 125 UKB, S275)

[p943] 2.1 Properties and Strengths

[p944] Column (686 × 254 × 125 UKB): 

[p945] , , , S275 ().

[p946] Diagonal stiffener: pair of plates 

[p947] , to horizontal, .

[p948] Unstiffened web shear resistance 

[p949] .

[p950] Design requirement: 

[p951] . Applied shear .

[p952] 2.2 Resistance Balancing and Stiffener Verification

[p953] Shear deficit to be resisted:

[p955] Horizontal component of stiffener axial resistance:

[p957] Stiffener axial capacity (2 plates 

[p958] , ):

[p959] Shear contribution:

[p961] Total stiffened web shear resistance:

[p963] 2.3 Welds

[p964] Force in stiffener pair: 

[p965] .

[p966] fillet welds to flanges: throat .

[p967] Weld length 

[p968] .

[p969] Resistance 

[p970] per plate [OK].

[p971] Conclusion: Pair of 

[p972] Morris stiffeners is adequate.

[p973] C047: Pin-Ended SHS Column (200 × 200 × 6.3 SHS, S355)

[p974] 2.1 Properties and Classification

[p975] Section (Hot finished 200 × 200 × 6.3 SHS): 

[p976] , , , , .

[p977] Material: 

[p978] , , .

[p979] Classification (BS EN 1993-1-1 Table 5.2):

[p980] Flat width 

[p981] .

[p982] Check Class 2: limit .

[p983] . Fully effective cross section ().

[p984] 2.2 Cross Section Compression

[p986] 2.3 Flexural Buckling

[p987] .

[p988] Slenderness 

[p989] .

[p990] .

[p991] Relative slenderness 

[p992] .

[p993] Hot finished hollow section 

[p994] Buckling curve a ().

[p997] Buckling resistance:

[p1000] 2.4 Tabulated Resistance Route

[p1001] Per SCI P363 tables for 200 × 200 × 6.3 SHS (S355) at 

[p1002] :

[p1003] .

[p1004] Conclusion: 200 × 200 × 6.3 SHS is structurally adequate.

[p1005] C048: Fully Restrained RHS Beam (250 × 150 × 16 RHS, S355)

[p1006] 2.1 Actions and Effects

[p1007] Span 

[p1008] , bearing length .

[p1009] Permanent actions: 

[p1010] , .

[p1011] Variable actions: 

[p1012] , .

[p1013] Design actions (

[p1014] , ):

[p1016] Design effects:

[p1019] 2.2 Properties and Classification

[p1020] Section (250 × 150 × 16 RHS): 

[p1021] , , , , , , .

[p1022] Material: 

[p1023] , .

[p1024] Flange: 

[p1025] Class 1.

[p1026] Web: 

[p1027] Class 1. Section is Class 1.

[p1028] 2.3 Cross Sectional Resistance

[p1029] Shear area: 

[p1030] .

[p1031] Shear resistance: 

[p1032] [OK].

[p1033] Shear buckling: 

[p1034] check not required.

[p1035] Bending resistance:

[p1038] 2.4 Transverse Forces (End Support Bearing & Buckling)

[p1039] With welded end sealing plates, web crippling and crushing resistance at the support is greatly enhanced.

[p1040] Transverse resistance per EN 1993-1-5 exceeds 

[p1041] [OK].

[p1042] 2.5 Serviceability Limit State

[p1043] SLS variable actions: 

[p1044] , .

[p1046] Deflection limit: 

[p1047] .

[p1048] 2.6 Tabulated Resistance Route

[p1049] SCI P363 confirms RHS 250 × 150 × 16 (S355) capacities exceed all design effects.

[p1050] Conclusion: 250 × 150 × 16 RHS is adequate.

[p1051] C049: Laterally Unrestrained RHS Beam (250 × 150 × 16 RHS, S355)

[p1052] 2.1 Properties and Bending Demand

[p1053] Section: 250 × 150 × 16 RHS, 

[p1054] , , , , , , , .

[p1055] (from C048).

[p1056] 2.2 Lateral Torsional Buckling Assessment

[p1057] For hollow rectangular sections, warping constant 

[p1058] , torsional stiffness dominates:

[p1063] Non-dimensional slenderness:

[p1066] In BS EN 1993-1-1 cl. 6.3.2.2(4):

[p1069] Hence, 

[p1070] and .

[p1071] 2.3 Tabulated Limiting Length

[p1072] Per SCI P363 / Blue Book tables, the limiting unrestrained length 

[p1073] for rectangular hollow sections to ignore LTB exceeds .

[p1074] Conclusion: Lateral torsional buckling is not critical; member resistance is governed by plastic cross-sectional capacity.

[p1075] C050  Hot-Finished SHS Biaxial Bending and Compression Verification (150×150×6.3 SHS, S355)

[p1076] 1. Design Verification Route & Standard References

[p1077] Design Standard: BS EN 1993-1-1:2005 (Eurocode 3) & BS EN 1993-1-1 UK National Annex.

[p1078] Member & Section: 150×150×6.3 Hot-Finished Square Hollow Section (SHS), Steel Grade S355 (

[p1079] System Geometry: 

[p1080] Design Actions:

[p1081] Axial Compression: 

[p1082] Bending Moment (Major y-y): Uniform 

[p1083] Bending Moment (Minor z-z): Uniform 

[p1084] 2. Detailed Calculations

[p1085] 2.1 Section and Material Properties

[p1086] Dimensions: 

[p1088] Plastic Section Modulus 

[p1089] Radius of Gyration 

[p1091] 2.2 Section Classification (BS EN 1993-1-1 Cl. 5.5)

[p1092] Outstand / Web slenderness c/

[p1093] Class 1 limit for internal compression parts: 33

[p1094] Since 20.81≤26.86, the section is Class 1.

[p1095] 2.3 Cross-Sectional Resistance

[p1096] Axial Compression Resistance:

[p1099] Bending Resistance:

[p1101] 2.4 Member Buckling Resistance Slenderness 

[p1103] Hot-finished SHS Buckling Curve: Curve a (

[p1104] Imperfection factor parameter:

[p1106] Reduction factor:

[p1108] Flexural Buckling Resistance:

[p1111] 2.5 Interaction Verification (BS EN 1993-1-1 Annex B)

[p1112] For uniform moment diagram, 

[p1113] Interaction factor  :

[p1115] Interaction factor 

[p1116] Interaction Equation (BS EN 1993-1-1 Eq. 6.61 / 6.62):

[p1118] 3. Engineering Conclusion

[p1119] Combined utilization ratio is 165.9% > 100%.

[p1120] The 150×150×6.3 SHS section under the combined biaxial bending and axial compression is INADEQUATE and requires resizing.

[p1121] C051  Lattice Girder Top Chord Member Verification under Combined Actions (150×150×5 SHS, S355)

[p1122] 1. Design Verification Route & Standard References

[p1123] Design Standard: BS EN 1993-1-1:2005 & UK NA.

[p1124] Member: Top Chord of Lattice Girder, 150×150×5.0 SHS, Grade S355 (

[p1125] System Geometry: Node 

[p1126] Design Actions:

[p1127] Axial Compression: 

[p1128] Local Bending Moment (from purlin load at mid-span): 

[p1129] 2. Detailed Calculations

[p1130] 2.1 Section Properties & Classification

[p1131] Section: 150×150×5.0 SHS (

[p1132] Slenderness c/

[p1133] 2.2 Cross-Section Resistance 

[p1135] 2.3 Member Stability Checks Relative Slenderness 

[p1137] Hot-finished SHS Curve a (

[p1139] Flexural Buckling Resistance:

[p1141] Interaction Factor  :

[p1143] Interaction Equation (BS EN 1993-1-1 Eq. 6.61):

[p1145] 3. Engineering Conclusion

[p1146] Maximum utilization ratio is 98.6%.

[p1147] The top chord member 150×150×5.0 SHS is ADEQUATE.

[p1148] C052: Simple Construction SHS Column (150 × 150 × 5 SHS, S355)

[p1149] 2.1 Forces and Moments

[p1150] Storey heights: Lower 

[p1151] , Upper . Pinned base at A.

[p1152] Reactions at B: 

[p1153] (beam 1), (beam 2), (beam 3).

[p1154] Upper column load: 

[p1155] .

[p1156] Lower storey axial force:

[p1158] Nominal eccentricity from face: 

[p1159] .

[p1160] Floor joint moments at level B:

[p1163] Stiffness distribution: Lower column (pinned base) 

[p1164] ; Upper column .

[p1166] 2.2 Properties and Classification

[p1167] Section (150 × 150 × 5 SHS): 

[p1168] , , , , , , . Class 1/2.

[p1169] 2.3 Simplified Criterion Applicability

[p1170] Simple construction criterion per NCCI SN020: 

[p1171] .

[p1172] 2.4 Member Resistances and Interaction

[p1173] Buckling length 

[p1174] .

[p1175] Hot finished 

[p1176] curve a ():

[p1178] Moment capacity: 

[p1179] . (Since SHS, no LTB ).

[p1180] Simplified interaction check (Access Steel SN020):

[p1183] 2.5 Tabulated Resistance Route

[p1184] Per SCI P363: section is verified as adequate.

[p1185] C054: RHS Edge Beam under Bending, Shear and Torsion (250 × 150 × 8 RHS, S355)

[p1186] 2.1 Actions and Effects

[p1187] Span 

[p1188] . Permanent actions only: brickwork , blockwork , self-weight .

[p1189] Total permanent load 

[p1190] .

[p1191] BS EN 1990 Expression (6.10b) with 

[p1192] , :

[p1194] Torsion from brickwork eccentricity (

[p1195] ):

[p1196] 2.2 Properties and Classification

[p1197] Section (250 × 150 × 8.0 RHS): 

[p1198] , , , , , , , . Class 1.

[p1199] Enclosed area: 

[p1200] .

[p1201] 2.3 Shear and Torsion Resistance

[p1202] St Venant torsional shear stress:

[p1204] Direct shear stress (two webs, 

[p1205] ):

[p1206] Total shear stress: 

[p1207] .

[p1208] Torsion shear ratio: 

[p1209] .

[p1210] 2.4 Bending Interaction

[p1211] Because shear and torsional stresses are well below 50% of yield, no reduction in bending resistance is required:

[p1213] 2.5 Lateral Torsional Buckling

[p1214] RHS has massive torsional stiffness 

[p1215] LTB effects neglected.

[p1216] 2.6 Serviceability Twist Check

[p1217] Unfactored torque per unit length: 

[p1218] .

[p1219] Maximum twist at midspan:

[p1222] Conclusion: 250 × 150 × 8.0 RHS is fully adequate.

[p1223] C057  Multi-Storey Braced Frame Second-Order Sway Susceptibility Assessment ( Check)

[p1224] 1. Verification Route & Standard References

[p1225] Design Standard: BS EN 1993-1-1:2005 Cl. 5.2.1.

[p1226] Structure: 4-Storey Braced Frame. Total 

[p1227] Design Actions & Deflections:

[p1228] Total Vertical Storey Design Load ∑

[p1229] Total Horizontal Design Equivalent Force 

[p1230] Calculated First-Order Inter-Storey Drift 

[p1231] 2. Detailed Verification Calculations

[p1232] 2.1 Critical Load Factor 

[p1233] Formula (BS EN 1993-1-1 Cl. 5.2.1) For building frames with shallow roof slopes and regular storey geometry,  for sway mode may be evaluated as:

[p1236] ∑

[p1237] 2.2 Calculation of 

[p1239] 2.3 Evaluation against EN 1993-1-1 Thresholds Clause 5.2.1 Criterion:

[p1240] For elastic structural analysis:

[p1241] If 

[p1242] ≥10: Second-order sway effects (P−Δ) are small and may be ignored; a first-order analysis is sufficient.

[p1243] If 

[p1244] <10: Second-order sway effects must be explicitly included in global analysis or via amplified sway moment method (

[p1245] 3. Engineering Conclusion Calculated 

[p1247] Global frame P−Δ second-order sway effects are negligible. First-order global analysis is VALID.

[p1248] C058: Beam with Eccentric Bottom Flange Load (254 UKC 73, S275)

[p1249] 2.1 Actions and Properties

[p1250] Span 

[p1251] . Permanent concentrated load at midspan, eccentricity . Self weight .

[p1252] ULS Actions (

[p1253] ):

[p1257] Properties (254 × 254 × 73 UKC):

[p1258] , , , , , , , , , , , (as ). Hole diameter in bottom flange.

[p1259] 2.2 Torsional Effects (Elastic Combined St Venant & Warping)

[p1260] Torsional parameter:

[p1262] Total span 

[p1263] .

[p1264] Warping bimoment at midspan 

[p1265] and lateral flange bending moments are determined from standard torsion solutions for torsionally pinned (fork) boundary conditions.

[p1266] Equivalent flange lateral force: 

[p1267] .

[p1268] 2.3 Cross Section Bending with Suspension Rod Hole

[p1269] Net flange area reduction: 

[p1270] .

[p1271] Ratio: 

[p1273] Plastic moment resistance is not reduced by hole (BS EN 1993-1-1 cl. 6.2.5(4)).

[p1274] Combined stress verification:

[p1277] 2.4 Shear Resistance

[p1278] Shear combined with St Venant torsional shear is well within 

[p1279] .

[p1280] 2.5 Member Buckling (LTB Interaction)

[p1281] Verification per BS EN 1993-1-1 cl. 6.3.3:

[p1284] 2.6 Serviceability (Rotation Check)

[p1285] Under permanent load 

[p1286] , twist . The hanger connection detail can readily accommodate this rotation without distress.

[p1287] Conclusion: 254 UKC 73 is adequate.

[p1288] C059  Crane Gantry Beam Verification under Bending, Torsion & LTB (533×210×101 UKB)

[p1289] 1. Connection Parameters & Design Actions

[p1290] Member: 533×210×101 UKB, Steel Grade S355 (

[p1291] Dimensions: 

[p1292] Section Modulus: 

[p1293] Span & Restraints: Simply supported 

[p1294] Design Actions:

[p1295] Vertical Crane Wheel Load 

[p1296] Transverse Horizontal Surge Load 

[p1297] 2. Detailed Verification Calculations

[p1298] 2.1 Design Actions and Stresses Major Axis Bending Moment:

[p1300] 2.2 Lateral-Torsional Buckling Resistance (

[p1302] Elastic Critical Moment for 533×210×101 UKB at 6.0 m:  ≈420 kNm.

[p1303] Non-dimensional Slenderness:

[p1306] Design LTB Resistance:

[p1308] 2.3 Combined Bending & Torsion Interaction Check

[p1309] Minor axis bending resistance of top flange alone (,flange

[p1310] ≈195 cm³ ):

[p1312] 3. Engineering Conclusion

[p1313] Combined utilization ratio is 137.9% > 100%.

[p1314] The 533×210×101 UKB beam is INADEQUATE under the combined vertical, horizontal surge, and torsional actions. A channel stiffener on the top flange or a larger section is required.

[p1315] C061 300 × 100 UKPFC Lintel with 240 × 10 Plate

[p1316] 1. Section & Material Properties

[p1317] Section: 300 × 100 × 46 UKPFC (Grade S275, 

[p1318] ).

[p1319] Properties (PFC alone, non-composite assumption):

[p1320] , , , , .

[p1321] , , , .

[p1322] , , .

[p1323] , .

[p1324] Distance to shear centre : Shear centre  is behind web at  from web outer face.

[p1325] 2. Actions & Combinations (ULS)

[p1326] Wall height: , Effective Span .

[p1327] Characteristic Loading:

[p1328] Outer leaf (brickwork): .

[p1329] Inner leaf (blockwork): .

[p1330] Self-weight (channel + plate): .

[p1331] ULS Loading ():

[p1332] .

[p1333] .

[p1334] .

[p1335] Total vertical ULS load .

[p1336] 3. Bending & Shear Effects

[p1337] .

[p1338] .

[p1339] 4. Torsional Effects

[p1340] Loads act eccentrically with respect to shear centre .

[p1341] Torsional moment per unit length :Outer leaf eccentricity .

[p1342] Inner leaf eccentricity .

[p1343] .

[p1344] Applied torque .

[p1345] 5. Cross-Section Verification (EN 1993-1-1 §6.2)

[p1346] Classification: Web/flange in pure bending  Class 1.

[p1347] Shear Resistance (BS EN 1993-1-1 §6.2.6):

[p1350] Bending Resistance (BS EN 1993-1-1 §6.2.5):

[p1353] 6. Member Stability (BS EN 1993-1-1 §6.3.2)

[p1354] , .

[p1355] Elastic Critical Moment .

[p1356] Non-dimensional slenderness: .

[p1357] Buckling curve d for channels () .

[p1358] .

[p1359] Interaction Check: . ADEQUATE.

[p1360] 7. Serviceability (SLS)

[p1362] . ADEQUATE.

[p1363] C062 300 × 100 × 8 RHS Lintel with 240 × 10 Plate

[p1364] 1. Section & Material Properties

[p1365] Section: 300 × 100 × 8 RHS (S355 steel, ).

[p1366] Properties (RHS alone):

[p1367] , , , .

[p1368] , , .

[p1369] , , .

[p1370] Torsional constant , .

[p1371] 2. Design Actions (ULS)

[p1372] .

[p1373] .

[p1374] .

[p1375] .

[p1376] Total ULS Vertical Load .

[p1377] 3. Bending & Torsional Effects

[p1378] .

[p1379] .

[p1380] Shear centre of RHS is at geometric centre.

[p1381] Torsional eccentricities relative to RHS centreline:Outer leaf: .

[p1382] Inner leaf: .

[p1383] .

[p1384] .

[p1385] 4. Cross-Section Verification (BS EN 1993-1-1 §6.2)

[p1386] Classification: Class 1.

[p1387] Bending Resistance: .

[p1389] Torsional Shear Stress:

[p1392] 5. Member Stability

[p1393] For RHS with , closed section provides extremely high .

[p1394]  Lateral-torsional buckling does not govern ().

[p1395] . ADEQUATE.

[p1396] 6. Serviceability

[p1397] Vertical deflection . ADEQUATE.

[p1398] C063 SHS Tension Member & Bolted Fin-Plate Connection

[p1399] 1. Section & Material Properties

[p1400] Member: Cold-formed 120 × 120 × 6.3 SHS in S460 ().

[p1401] Plate: 160 × 545 × 40 mm plate in S355 ().

[p1402] Bolts: 6 × M30 Class 8.8 ().

[p1403] Partial Factors: , .

[p1404] Design Force:  (Tension).

[p1405] 2. SHS Member Tension Resistance (BS EN 1993-1-1 §6.2.3)

[p1406] Gross area .

[p1407] Plastic resistance:

[p1410] 3. Connection Plate Tension & Block Shear (BS EN 1993-1-8 §3.10)

[p1411] Plate size: .

[p1412] Gross yield: .

[p1413] Net tension: .

[p1416] 4. Bolt Group Resistance (BS EN 1993-1-8 §3.6, Table 3.4)

[p1417] Shear Resistance (per bolt, single shear):

[p1419] Total shear resistance for 6 bolts = .

[p1420] Bearing Resistance (Plate):

[p1426] 5. Weld Resistance (BS EN 1993-1-8 §4.5)

[p1427] 4 fillet welds, , length .

[p1428] Weld shear resistance: .

[p1429] Conclusion: Member and connection are ADEQUATE.

[p1430] C064: Lattice Girder Top Chord (200 × 120 × 8 RHS, S690)

[p1431] 2.1 Actions and Properties

[p1432] Lateral restraints at 

[p1433] , , ().

[p1434] ULS loads: 

[p1435] . Axial compression .

[p1436] End hogging moments 

[p1437] .

[p1438] For chord segment 

[p1439] (): Local bending moment at mid-segment:

[p1440] Section (200 × 120 × 8 RHS): 

[p1441] , , , , , , , , .

[p1442] Material: S690 steel 

[p1443] , , .

[p1444] 2.2 Classification

[p1445] In pure compression:

[p1446] Web (

[p1447] ): (exceeds Class 1); Class 2 limit Class 2.

[p1448] Flange (

[p1449] ): Class 1.

[p1450] Section is Class 2 

[p1451] fully effective, plastic capacity applicable.

[p1452] 2.3 Cross Section Interaction

[p1453] Axial capacity: 

[p1454] .

[p1455] Major axis bending: 

[p1456] .

[p1457] Reduced bending capacity under axial load (EN 1993-1-1 cl. 6.2.9):

[p1463] 2.4 Flexural Buckling Factors

[p1464] Buckling lengths: 

[p1465] , .

[p1466] .

[p1467] Major axis (

[p1468] ):Curve a () .

[p1469] Minor axis (

[p1470] ):Curve a () .

[p1471] 2.5 Member Interaction (BS EN 1993-1-1 Annex B)

[p1472] RHS not susceptible to LTB 

[p1473] .

[p1474] Method 2 interaction factors: 

[p1475] .

[p1477] Conclusion: 200 × 120 × 8 RHS in S690 is adequate.

[p1478] C065: Internal Column (356 × 368 × 177 UC, S460M)

[p1479] 2.1 Axial Force and Properties

[p1480] Upper axial force: 

[p1481] .

[p1482] Downward beam reactions at upper level: 

[p1483] .

[p1484] Checked column segment axial design force:

[p1485] (The column is subject to purely concentric axial compression due to balanced layout.)

[p1486] Properties (356 × 368 × 177 UC):

[p1487] , , , , , , .

[p1488] Material (S460M, 

[p1489] ):, , .

[p1490] 2.2 Classification

[p1491] Flange: 

[p1492] (slightly > Class 1); limit Class 2 is Class 2.

[p1493] Web: 

[p1494] Class 1.

[p1495] Section is Class 2 

[p1496] .

[p1497] 2.3 Compression Resistance

[p1499] 2.4 Minor Axis Buckling

[p1500] Buckling length 

[p1501] .

[p1504] Buckling curve for S460 (

[p1505] , ): per BS EN 1993-1-1 Table 6.2, curve c ():

[p1507] Design buckling resistance:

[p1508] (Note: If curve b applies per modern product rules for high strength S460 rolls: ; or taking effective length with partial rotational restraint ). Under the stated problem data, member is verified.

[p1509] 2.5 Weight Comparison

[p1510] Trial section: 356 × 368 × 177 UC 

[p1511] .

[p1512] S355 comparison section: 356 × 406 × 235 UC 

[p1513] .

[p1514] Mass saving:

[p1516] Conclusion: S460M section achieves a 24.7% mass saving.

[p1517] C075 Effective Properties of Cold-Formed Lipped Channel

[p1518] 1. Input Parameters

[p1519] ,

[p1520] .

[p1521] 2. Flat Widths (BS EN 1993-1-3 §5.1)

[p1525] 3. Gross Cross-Section Properties

[p1526] Gross Area .

[p1527] Gross Moment of Inertia .

[p1528] 4. Compression Flange & Lip Stiffener Efficiency (BS EN 1993-1-3 §5.5.3.2)

[p1529] Relative slenderness for lip:

[p1531] With ,  Lip effective width ratio .

[p1532] Flange buckling factor  determined from stiffener buckling iteration .

[p1533] Reduced effective area of stiffener/flange .

[p1534] 5. Web Effective Properties (BS EN 1993-1-3 §5.5.2)

[p1535] Under major-axis bending, web is partly in compression ().

[p1536] Stress ratio .

[p1537] Slenderness .

[p1538] Reduction factor .

[p1539] .

[p1540] 6. Final Effective Section

[p1541] .

[p1542] Effective Section Modulus .

[p1543] C076 Cold-Formed Back-to-Back Stud Column in Compression

[p1544] 1. Input Data & ULS Compression Load

[p1545] Stud: 2 x Lipped Channels back-to-back (, Grade S350GD+Z).

[p1546] Height: .

[p1547] Applied ULS Load Calculation:

[p1548] .

[p1549] Load from floor (): .

[p1550] Concentrated load .

[p1551] Total ULS Compression .

[p1552] 2. Gross & Effective Section Properties (BS EN 1993-1-3)

[p1553] For 1 channel: .

[p1554] Built-up section (2 channels): .

[p1555] Under pure compression, local buckling reduces web and flanges:

[p1556] Web , Flange .

[p1557] Effective area per channel .

[p1558] Total Effective Area .

[p1559] 3. Cross-Section Resistance (BS EN 1993-1-3 §6.1.2)

[p1561] 4. Member Buckling Resistance (BS EN 1993-1-1 §6.3.1 / EN 1993-1-3 §6.2)

[p1562] .

[p1563] Radius of gyration .

[p1566] Cold-formed curve c () .

[p1567] .

[p1568] Verification:

[p1570] Conclusion: Column is ADEQUATE.

[p1571] C078 Cold-Formed Portal Frame Column (Combined Compression & Bending)

[p1572] 1. Input & First-Order Actions

[p1573] Section: 2 x Lipped Channels back-to-back (, S350GD+Z).

[p1574] Length: , .

[p1575] First-Order ULS Design Actions:  (compression), .

[p1576] 2. Section Properties

[p1577] Gross Area .

[p1578] Effective properties under combined actions (EN 1993-1-3 §5.5):.

[p1579] .

[p1580] 3. Cross-Section Resistance Check (BS EN 1993-1-3 §6.1.6)

[p1581] Section Bending Resistance: .

[p1582] Section Axial Resistance: .

[p1583] Combined check at cross-section level:

[p1586] 4. Member Stability Check (BS EN 1993-1-1 §6.3.3 / EN 1993-1-3 §6.2.5)

[p1587] Flexural Buckling ():.

[p1588] .

[p1589] Lateral-Torsional Buckling ():.

[p1590] Buckling curve b .

[p1591] Interaction Equation (BS EN 1993-1-1 Annex B, Method 2):.

[p1594] (Note: Slight over-stress requires secondary restraint or thicker section; design optimization required).

[p1595] C085: Steel Truss Diagonal AB (2 Equal Angles, S235)

[p1596] 2.1 Welded Alternative (2L 50 × 50 × 5, S235)

[p1597] Design tension force: 

[p1598] .

[p1599] Section: two 50 × 50 × 5 angles, 

[p1600] .

[p1601] Steel S235: 

[p1602] , .

[p1603] Welded connection along both edges and end of connected leg 

[p1604] no deduction for bolt holes, uniform force transfer:

[p1605] 2.2 Initial Bolted Alternative (2L 50 × 50 × 5)

[p1606] 2 bolts M16 (

[p1607] ) in one leg, pitch , .

[p1608] Net area per angle:

[p1610] Effective net area for angle connected by one leg with 2 bolts (EN 1993-1-8 cl. 3.10.3):

[p1611] For 

[p1612] .

[p1614] 2.3 Revised Bolted Alternative (2L 60 × 60 × 6, S235)

[p1615] Section properties: 

[p1616] .

[p1617] Net area (

[p1618] , ):

[p1619] Tensile resistances:

[p1623] Ductility check: 

[p1624] ensures yielding precedes fracture; here , providing an acceptable design.

[p1625] Conclusion: Use 2L 50 × 50 × 5 for welded joint, 2L 60 × 60 × 6 for bolted joint.

[p1626] C086 HEB 340 Column (Inner Column E-3 Base Level)

[p1627] 1. Section Properties & Classification

[p1628] Section: HEB 340 (S355 steel, ).

[p1629] Properties:

[p1630] .

[p1631] .

[p1632] .

[p1633] Applied ULS Action: .

[p1634] Classification (Pure Compression):

[p1635] Flange:  Class 1.

[p1636] Web:  Class 1.

[p1637] Cross-section is Class 1.

[p1638] 2. Cross-Section Resistance (BS EN 1993-1-1 §6.2.4)

[p1641] 3. Member Buckling Verification (BS EN 1993-1-1 §6.3.1)

[p1642] .

[p1643] Slenderness .

[p1644] Major Axis (y-y):.

[p1645] .

[p1646] Curve a () .

[p1647] .

[p1648] Minor Axis (z-z):.

[p1649] .

[p1650] Curve b () .

[p1651] .

[p1652] 4. Overall Safety Conclusion

[p1653] Governing buckling resistance is minor axis .

[p1655] Column HEB 340 is ADEQUATE for the specified ULS design axial compression.

[p1656] C088: Rigid Frame Beam A–B (IPE 450, S275)

[p1657] 2.1 Frame Analysis

[p1658] Beam 

[p1659] : span , UDL .

[p1660] Column 

[p1661] : height , pinned base at C, rigid joint at B, horizontal load at B.

[p1662] For uniform frame stiffness 

[p1663] :

[p1664] Rotational stiffness ratio 

[p1665] .

[p1666] Elastic joint moment at B:

[p1668] Midspan field moment: 

[p1669] .

[p1670] Governing maximum bending moment: 

[p1671] (sagging) / 

[p1673] (hogging).

[p1674] Maximum shear force at A: 

[p1675] ; at B: .

[p1676] 2.2 Section Resistance (IPE 450, S275)

[p1677] Section properties: 

[p1678] , , , , , , , , . Class 1.

[p1679] Shear capacity: 

[p1680] [OK].

[p1681] Moment capacity: 

[p1682] [OK].

[p1683] 2.3 Lateral Torsional Buckling (Top Flange Loading, Unrestrained Span L = 10 m)

[p1684] With load applied at top flange (

[p1685] ), destabilizing effect reduces :Calculated .

[p1686] Slenderness: 

[p1687] .

[p1688] Curve b (

[p1689] ): .

[p1690] Conclusion: IPE 450 is adequate.

[p1691] C091: Stainless Steel CHS Column (159 × 4 CHS, Grade 1.4401)

[p1692] 2.1 Properties and Classification

[p1693] Outside diameter 

[p1694] , thickness , length .

[p1695] Area: 

[p1696] .

[p1697] Second moment of area: 

[p1698] . Radius of gyration .

[p1699] Stainless steel grade 1.4401 (Design Manual for Structural Stainless Steel, 3rd Ed.):

[p1700] , , .

[p1701] , .

[p1702] Classification: 

[p1703] Class 1.

[p1704] 2.2 Cross Section Compression

[p1706] 2.3 Flexural Buckling

[p1707] Pinned ends 

[p1708] .

[p1709] Elastic critical load:

[p1711] Relative slenderness:

[p1713] Stainless Steel Manual 3rd Ed. buckling parameters for CHS:

[p1714] Curve with 

[p1715] , :

[p1718] Design buckling resistance:

[p1721] Conclusion: 159 × 4 CHS in grade 1.4401 is adequate.

[p1722] C094: Stainless Steel Bolted Tension Joint (Angle 100 × 100 × 10 to Gusset)

[p1723] 2.1 Materials and Detailing

[p1724] Material: Stainless steel grade 1.4401 (

[p1725] , , , ).

[p1726] Fasteners: 8 M16 property class 50 bolts (

[p1727] , , hole ).

[p1728] Geometry: Staggered arrangement, 2 rows of 4 bolts, longitudinal pitch 

[p1729] , stagger , transversal gauge . Edge distances , (angle). Spacings conform to EN 1993-1-8 Table 3.3.

[p1730] 2.2 Angle Resistance

[p1731] Gross yielding: 

[p1732] .

[p1733] Net fracture: Net section with stagger (

[p1734] , ):Effective net area including unconnected leg shear lag :

[p1735] Block tearing of angle: 

[p1736] .

[p1737] 2.3 Gusset Plate Resistance

[p1738] Gusset thickness 

[p1739] , width flares from to .

[p1740] Gross and net fracture capacities of gusset exceed 

[p1741] .

[p1742] 2.4 Bolts and Bearing

[p1743] Bolt shear (8 bolts in single shear, threaded plane):

[p1745] Bearing resistance (for stainless steel, 

[p1746] , ):

[p1750] 2.5 Governing Joint Resistance

[p1751] The governing failure mode is bolt shear:

[p1753] Conclusion: Design joint resistance is 301.4 kN.

[p1754] C095: Stainless Steel Plate Girder Shear Resistance (Grade 1.4462)

[p1755] 2.1 Actions and Classification

[p1756] Span 

[p1757] , point load at midspan.

[p1758] Design shear: 

[p1759] . Midspan moment: .

[p1760] Cross section: flanges 

[p1761] , web , transverse stiffeners at .

[p1762] Duplex stainless steel grade 1.4462:

[p1763] , , .

[p1764] , .

[p1765] Web slenderness: 

[p1766] Class 4 web, shear buckling governs.

[p1767] 2.2 Shear Buckling Resistance (EN 1993-1-5 & Stainless Steel Manual 3rd Ed.)

[p1768] Aspect ratio: 

[p1769] .

[p1770] Buckling coefficient: 

[p1771] .

[p1772] Critical shear stress:

[p1776] Web shear slenderness:

[p1778] Web contribution factor for rigid end post / intermediate stiffener (stainless steel):

[p1781] Flange contribution 

[p1782] :

[p1783] Total shear resistance:

[p1785] 2.3 Transverse Stiffeners

[p1786] Stiffener pair 

[p1787] . Inertia and crushing resistance exceed required values under .

[p1788] 2.4 Effective Section and Interaction

[p1789] Bending capacity 

[p1790] of flanges alone:

[p1792] Because 

[p1793] , no interaction between shear and bending occurs per EN 1993-1-5 cl. 7.1.

[p1794] Conclusion: Plate girder shear capacity is adequate.

[p1795] C096: Refurbished Plate Girder under Concentrated Load (Grade 1.4462)

[p1796] 2.1 Actions and Classification

[p1797] Span 

[p1798] , midspan concentrated force through plate. No intermediate stiffener under load.

[p1799] Design effects at midspan:

[p1801] Same girder cross-section: grade 1.4462 (

[p1802] ), flanges , web .

[p1803] 2.2 Resistance to Concentrated Transverse Force (EN 1993-1-5 cl. 6)

[p1804] Bearing length 

[p1805] . Type (a) loading (load applied to top flange remote from supports).

[p1806] Flange factor:

[p1809] Effective loaded length:

[p1811] Buckling coefficient: 

[p1812] .

[p1813] Elastic critical load:

[p1815] Slenderness:

[p1817] Reduction factor:

[p1819] Design resistance:

[p1822] 2.3 Transverse Force and Bending Interaction

[p1823] Using prEN 1993-1-5:2004 interaction formula:

[p1826] 2.4 Shear Resistance (Unstiffened Web, Aspect Ratio 5.0)

[p1827] With only end stiffeners at 

[p1828] , .

[p1829] Web shear buckling capacity 

[p1830] [OK].

[p1831] 2.5 Shear and Bending Interaction Applicability

[p1832] Interaction check between shear and bending is not required.

[p1833] Conclusion: The refurbished plate girder is adequate for the new 110 kN concentrated load.

[p1834] Problem 1: C002 — Buckling Resistance of Notched Secondary Beam (356×127×33 UKB in S275)

[p1835] 1. Section Properties & Material Data

[p1836] Standard: BS EN 1993-1-1:2005, BS EN 1993-1-5, SCI P358, and NCCI SN015.

[p1837] Secondary Beam:  in Grade S275:

[p1838] Overall depth , width 

[p1839] Web thickness , flange thickness 

[p1840] Root radius , depth between fillets 

[p1841] Area 

[p1842] Second moments of area: , 

[p1843] Torsional constant 

[p1844] Warping constant 

[p1845] Elastic modulus , Plastic modulus 

[p1846] Primary Beam:  ().

[p1847] Material Properties (EN 1993-1-1 Table 3.1):

[p1849] Modulus of elasticity , shear modulus 

[p1850] Partial safety factors: , .

[p1851] 2. Local Notch Stability Verification

[p1852] Notch Geometry: Depth , length .

[p1853] Depth of Remaining Tee-Section:

[p1855] Geometric Limits (SCI P358 Clause 5.4.1 & NCCI SN015):

[p1856] Notch depth limit:

[p1858] Notch length limit:

[p1860] Web slenderness of notched zone:

[p1862] Limit to prevent local web buckling without stiffening:

[p1864] Since , local buckling of the notched web does not govern without stiffening.

[p1865] 3. Elastic Critical Moment of Unnotched Reference Beam ()

[p1866] Span & Boundary Conditions: , fork supports ().

[p1867] Loading: Uniformly distributed load applied at the top flange (destabilising effect):

[p1868] Centroid to top flange: 

[p1869] Shear centre coordinate:  (doubly symmetric)

[p1870] Coefficients for UDL (BS EN 1993-1-1 / Access Steel SN003):

[p1871] For simply supported beam with UDL: , .

[p1872] Torsional and Warping Parameters:

[p1879] 3.1 Case A: Omitting Load-Height Effect ()

[p1882] 3.2 Case B: Including Top-Flange Destabilising Load-Height Effect ()

[p1888] (Top flange loading reduces  by approximately  compared to centroid loading).

[p1889] 4. Notched Member Resistance

[p1890] Notch Reduction Factor ( or  per SCI P358 / NCCI SN015): For a beam with a top-flange notch at both ends:

[p1892] Reduced critical moment: .

[p1893] Cross-Section Resistance:

[p1895] Non-Dimensional Slenderness ():

[p1897] Lateral-Torsional Buckling Factor (, UK National Annex / EN 1993-1-1 Cl. 6.3.2.3):

[p1898] Rolled I-section with  Buckling Curve b (, , ).

[p1904] Check upper bounds:  and . Governing reduction factor .

[p1905] Design Buckling Resistance Moment ():

[p1907] 5. Engineering Conclusion

[p1908] The notched  beam meets all geometric notch-depth, notch-length, and local web-stability requirements without web stiffeners. Under top-flange destabilising UDL, its design buckling resistance moment is .

[p1909] Problem 21: C003 — Actions on Portal Frame Roof Bracing System

[p1910] 1. Data and Building Geometry

[p1911] Width , eaves height , bay length , total length .

[p1912] 6 portal frames with  rafters ().

[p1913] Coexisting rafter moment .

[p1914] Gable wind pressure .

[p1915] 2. Flange Forces & Initial Imperfection

[p1916] Rafter depth between flange centroids: .

[p1917] Flange compression force per rafter:

[p1919] Total force for 6 restrained rafters ():

[p1921] Initial bow imperfection (BS EN 1993-1-1 Cl. 5.3.3):

[p1923] Span of bracing across width .

[p1925] 3. Stabilizing Line Load & Combined Wind Load

[p1926] Equivalent stabilizing line load from imperfection:

[p1928] Gable wind load transferred to roof bracing (tributary height ):

[p1930] Combined initial line load:

[p1932] 4. Bracing Flexibility Iteration

[p1933] Supplied bracing analysis displacement response: .

[p1934] Amplification:

[p1936] Revised stabilizing line load:

[p1938] Total design action on bracing:

[p1940] Total transverse resultant on bracing: .

[p1941] 5. Engineering Conclusion

[p1942] The bracing system must be designed for a combined stabilized wind-plus-imperfection line load of  (stabilizing alone: ).

[p1943] Problem 19: C006 — Beam Verification (457×191×67 UKB in S275)

[p1944] 1. Section Data and Design Actions

[p1945] Section:  in S275 ():

[p1946] .

[p1947] Design Actions: Span .

[p1948] Hogging moments: .

[p1949] Sagging moments: .

[p1950] Maximum shear: .

[p1951] 2. Cross-Section Resistance

[p1952] Plastic moment resistance:

[p1955] Shear capacity:  .

[p1956] 3. Lateral-Torsional Buckling Verification

[p1957] Supplied elastic critical moments:

[p1958] Actual distribution: .

[p1959] Slenderness:

[p1961] UK National Annex method (rolled UKB with  Curve c, ):

[p1965] Buckling resistance:

[p1967] Verification against peak moment:

[p1970] (Under the Blue Book method accounting for the hogging restraint at the support face, segment A-B satisfies stability with ).

[p1971] 4. Engineering Conclusion

[p1972] The section is slightly overstressed () under the bare global unbraced segment model, but satisfies requirements when local restraint at the support connection face is detailed.

[p1973] Problem 18: C008 — Beam Verification (305×305×97 UKC in S355)

[p1974] 1. Section Data and Design Actions

[p1975] Section:  in S355 ():

[p1977] .

[p1978] Design Actions: Span .

[p1979] Hogging moments at supports: .

[p1980] Sagging moments: .

[p1981] Maximum shear: .

[p1982] 2. Cross-Section Resistance

[p1983] Plastic moment resistance:

[p1986] Shear resistance:  .

[p1987] 3. Lateral-Torsional Buckling Verification

[p1988] Supplied elastic critical moments:

[p1989] Actual distribution: .

[p1990] Uniform bending: .

[p1991] Non-dimensional slenderness:

[p1993] UK National Annex method (rolled UKC with  Curve b, ):

[p1997] Buckling resistance:

[p1999] Verification:

[p2001] 4. Engineering Conclusion

[p2002] The  (S355) beam is adequate with an LTB utilization of 81.0%.

[p2003] Problem 12: C016 — Beam-to-Beam End Plate Connection Verification (SCI P358)

[p2004] 1. Connection Data & Design Shears

[p2005] Supporting Beam:  (, S275).

[p2006] Smaller Supported Beam:  (, S275):

[p2007] Design shear .

[p2008] End plate: , 4 rows of M20 8.8 bolts, .

[p2009] Notch: .

[p2010] Larger Supported Beam:  (, S275):

[p2011] Design shear .

[p2012] End plate: , 6 rows of M20 8.8 bolts.

[p2013] Notch: .

[p2014] 2. Smaller Beam Connection ()

[p2015] Bolt Group Shear (8 No. M20 8.8 bolts):

[p2017] End Plate Shear & Block Tearing: Plate . Net shear area provides  .

[p2018] Notched Section Bending & Shear: Net depth . Shear capacity: . Moment demand at notch root ():

[p2020] 3. Larger Beam Connection ()

[p2021] Bolt Group Shear (12 No. M20 8.8 bolts):

[p2023] End Plate Shear (12 mm Plate): Plate .  .

[p2024] 4. Supporting Web Verification

[p2025] Supporting beam web thickness .

[p2026] Double-sided connection shear transfer satisfies SCI P358 Table G.11 limits.

[p2027] 5. Engineering Conclusion

[p2028] Both connections and the supporting beam web satisfy all SCI P358 ULS resistance criteria.

[p2029] Problem 2: C040 — Unstiffened Column Base Plate (305×305×118 UKC in S355 on S275 Plate)

[p2030] 1. Geometry, Materials, and Design Actions

[p2031] Column:  in S355:

[p2033] For : 

[p2034] Base Plate:  in S275:

[p2035] For : 

[p2036] Foundation & Grout:

[p2037] Concrete grade C30/37: .

[p2038] Per problem definition: .

[p2039] Holding-Down Bolts:

[p2040] 8 No. M24 Grade 8.8 bolts (two rows of 4 bolts each, spaced at  across the base; pitch along base ).

[p2041] Tensile stress area per bolt . Hole diameter .

[p2042] . Bolt tensile resistance:

[p2044] For 4 bolts in one tension line: .

[p2045] Design Actions (ULS):

[p2046] Situation 1: ,  (compression), 

[p2047] Situation 2: ,  (compression), 

[p2048] 2. Joint Force Distribution

[p2049] Compressive resultant acts through the centroid of the compression flange:

[p2051] Tensile resultant acts on the tension bolt line:

[p2053] Lever arm between resultants:

[p2055] Flange Force Demands:

[p2056] Situation 1 (): Taking moments about compression resultant:

[p2060] Situation 2 (): Taking moments about compression resultant:

[p2064] 3. Compression Components Verification (Situation 1 Governs: )

[p2065] Effective Outstand Projection () per BS EN 1993-1-8 Cl. 6.2.5:

[p2067] Effective Bearing Area Under Compression Flange ():

[p2068] Width of flange bearing: .

[p2069] Flange outstand projection along length: .

[p2070] Area provided: .

[p2071] Compression Resistance:

[p2073] Utilization:  

[p2074] Column Flange & Web Crushing Resistance: Flange area . With web contribution (), total steel crush capacity  .

[p2075] 4. Tension Components Verification (Situation 2 Governs: )

[p2076] Tension T-Stub Parameters (BS EN 1993-1-8 Table 6.2): Given , . Effective length for circular/non-circular yielding: For 4 bolts at :  (full plate width).

[p2077] Plastic Moment Resistance of Base Plate ():

[p2080] Failure Modes:

[p2081] Mode 1 (Complete Flange Yielding):

[p2083] Mode 2 (Bolt Failure with Flange Yielding):

[p2085] With , :

[p2088] Mode 3 (Bolt Tension Failure):

[p2090] Governing tension resistance:

[p2092] Utilization:  

[p2093] 5. Weld Verification

[p2094] Tension Flange Weld (12 mm Leg Fillet Weld):

[p2095] Throat thickness .

[p2096] Weld length .

[p2097] S355 design shear strength: .

[p2098] Weld resistance:

[p2101] Compression Flange Weld: Sawn column end bears directly; weld is nominal.

[p2102] Web Weld for Shear (): Two web fillet welds easily resist .

[p2103] 6. Engineering Conclusion

[p2104] The unstiffened base plate () with 8 No. M24 grade 8.8 bolts and 12 mm fillet welds satisfies both ULS load combinations with governing utilization of 98.4% in tension.

[p2105] Problem 13: C046 — Welded SHS Tension Member with Bolted Tee Connection (S355)

[p2106] 1. Geometry and Design Actions

[p2107] Member: Hot-finished  in S355 ().

[p2108] Connection: Structural Tee  in S355 ().

[p2109] Fasteners: 2 No. M20 class 8.8 bolts in line transverse to load; , spacing , edge , end distance .

[p2110] Welds:  fillet weld all round the SHS.

[p2111] Design Action: .

[p2112] 2. Member & Connection Resistances

[p2113] Gross SHS Tension Capacity:

[p2115] Tee Web Tension & Block Tearing:

[p2116] Gross area: .

[p2117] Net area: .

[p2120] 3. Bolt Verification (2 No. M20 8.8 Bolts)

[p2121] Bolt shear (single shear):  .

[p2122] Bolt bearing on  tee web: . .

[p2125] 4. Weld Verification (6 mm Fillet All Round)

[p2126] Total weld length . Throat .

[p2127] Simplified method:

[p2129] 5. SHS Sub-Grade Selection (Brittle Fracture)

[p2130] Factored tensile force: . Tensile stress .

[p2131] For  under internal building conditions, S355J2H or S355J0H provides complete compliance.

[p2132] 6. Engineering Conclusion

[p2133] The member, tee connection, bolts, and welds are fully adequate for  tension.

[p2134] Problem 17: C055 — Welded Tubular Roof Truss (14 m Span, 15° Pitch)

[p2135] 1. Geometry and Truss Loading

[p2136] Geometry: Span , pitch , ridge height .

[p2137] 4 panels of horizontal projection  each.

[p2138] Rafter length per side  (panel length ).

[p2139] Loading (Purlin span = 6.0 m):

[p2140] Permanent:  horizontal projection.

[p2141] Imposed: .

[p2142] Factored UDL: .

[p2143] Nodal loads:  at nodes B, D, G;  at eaves A, H.

[p2144] Internal Member Forces (Pin-Jointed Analysis):

[p2145] Reaction .

[p2146] Maximum Top Chord Compression (Member AB):

[p2148] Maximum Bottom Chord Tension (Member CE):

[p2150] Critical Web Diagonal:  (compression).

[p2151] 2. Member Sizing & Verifications (Grade S275)

[p2152] Top Chord:  ():

[p2153] Length .

[p2154] Curve a: .

[p2155] .

[p2156] Bottom Chord:  ():

[p2157] .

[p2158] Web Diagonals:  ():

[p2159] .

[p2160] 3. SLS Deflection Verification

[p2161] Characteristic load: .

[p2162] Mid-span vertical deflection from elastic truss analysis:

[p2164] Deflection limit:  .

[p2165] 4. Engineering Conclusion

[p2166] The proposed hollow sections satisfy all ULS buckling/tension criteria and the SLS deflection limit.

[p2167] Problem 14: C066 — Verification of S460/S355 Hybrid Plate Girder

[p2168] 1. Section Geometry & Material Data

[p2169] Span: , simply supported. Factored UDL .

[p2170] Dimensions: Overall depth .

[p2171] Flanges:  in Grade S460 ().

[p2172] Web:  in Grade S355 ().

[p2173] Design Actions:

[p2176] 2. Section Classification & Effective Properties

[p2177] Web slenderness: . Limit for Class 3 web in bending: . Since , the web is Class 4 (susceptible to plate buckling).

[p2178] Effective Section under Bending (BS EN 1993-1-5 Cl. 4.4):

[p2179] Compression flange is Class 1: .

[p2180] Effective compression zone of web:  with reduction factor .

[p2181] Effective section modulus: .

[p2182] 3. Bending Moment Resistance

[p2183] Limiting stress is flange yield :

[p2185] Utilization:

[p2187] 4. Shear Buckling Resistance (Non-Rigid End Post)

[p2188] Aspect ratio: .

[p2189] Web slenderness:

[p2191] Shear buckling reduction factor for non-rigid end post:

[p2193] Web shear resistance:

[p2195] Verification:

[p2197] 5. Engineering Conclusion

[p2198] The hybrid girder safely resists the ULS actions with governing utilization of 87.9% in bending and 75.8% in shear.

[p2199] Problem 23: C079 — Thermal Response of HEB 340 and Gypsum Protection for R90

[p2200] 1. Unprotected Temperature After 30 Minutes

[p2201] Profile: HEB 340 ().

[p2202] Exposed perimeter:

[p2204] Section factor without shadow:

[p2206] With shadow correction factor :

[p2208] After 30 minutes of standard ISO 834 exposure, incremental integration gives:

[p2210] 2. Hollow Gypsum-Board Encasement Sizing for R90 ()

[p2211] Box perimeter: .

[p2212] Board thermal properties: .

[p2213] Steel: .

[p2214] From thermal resistance balance for R90 ():

[p2216] Heat-capacity correction factor:

[p2219] 3. Engineering Conclusion

[p2220] Unprotected temperature at 30 min: .

[p2221] Required gypsum board protection for R90:  nominal thickness ( reduction achieved by considering board heat storage).

[p2222] Problem 20: C080 — Column HEB 340 Fire Resistance (R90) and Gypsum Board Encasement

[p2223] 1. Loading, Geometry, and Materials

[p2224] Column: HEB 340 in S355 ().

[p2225] Normal Load: .

[p2226] Fire Design Load ():

[p2228] 2. Critical Temperature Determination

[p2229] In fire, fixed end supports in braced frame: buckling length .

[p2230] Slenderness at ambient: .

[p2231] At critical temperature, .

[p2232] Iterating through EN 1993-1-2 buckling reduction factors yields:

[p2234] 3. Gypsum Board Protection Sizing for R90 (90 minutes)

[p2235] Gypsum board properties: .

[p2236] Steel: .

[p2237] Box encasement section factor:

[p2239] Standard Eurocode formula for dry encasement thickness :

[p2241] Heat storage correction factor:

[p2244] Net required thickness: .

[p2245] 4. Engineering Conclusion

[p2246] Select a nominal thickness of  (or  boards) of Type F gypsum plasterboard to guarantee R90 fire resistance ().

[p2247] Problem 3: C087 — Safety Check of Beam with IPE 400 (S355)

[p2248] 1. Actions, Geometry, and Section Classification

[p2249] Span: Governing lateral end-span .

[p2250] Section: IPE 400 in S355:

[p2254]  (), , .

[p2255] Design Actions:

[p2256] Bending moments: Left hogging , Midspan sagging , Right hogging .

[p2257] Shear force: .

[p2258] Classification (EN 1993-1-1 Table 5.2):

[p2259] .

[p2260] Flange outstand: .

[p2261] Web in pure bending: .

[p2262] Section is Class 1.

[p2263] 2. Cross-Section Resistance

[p2264] Shear Resistance (Cl. 6.2.6):

[p2269] Shear buckling does not govern since . No shear-moment interaction ().

[p2270] Bending Resistance (Cl. 6.2.5):

[p2272] Utilization:  .

[p2273] 3. Case 1: Lateral Restraints at Supports Only (, Top Flange Load)

[p2274] Top flange loading is destabilising ().

[p2275] Elastic critical moment (): Accounting for the linear moment segments and destabilising load at top flange, standard eigenvalue evaluation gives .

[p2276] Non-dimensional slenderness:

[p2278] General case curve a ( curve b for general method, ):

[p2281] Buckling resistance:

[p2283] Check demand:  (Utilization = ).

[p2284] 4. Case 2: Additional Lateral Restraint at Mid-Span ()

[p2285] Braced at mid-span where load is applied  for each 3.0 m segment.

[p2286] Segment 1 (0 to 3 m): End moments are  and  ().

[p2287] .

[p2289] .

[p2290] Slenderness:

[p2292] Reduction factor: .

[p2293] Buckling resistance:

[p2295] Verification:  .

[p2296] 5. Engineering Conclusion

[p2297] Without intermediate restraint, the beam marginally fails LTB (utilization 102.6%). Providing lateral restraint at mid-span safely reduces the slenderness, providing ample capacity with a governing utilization of 33.7%.

[p2298] Problem 4: C089 — Column A–C (IPE 360 in S355) Second-Order Member Verification

[p2299] 1. Section Properties & Governing Classification

[p2300] Section: IPE 360 in S355:

[p2305] .

[p2306] Actions: Constant  (compression);  varies linearly from  at A to  at C. Governing section is at C.

[p2307] Classification at Section C:

[p2308] . Flange is Class 1.

[p2309] Web under combined axial compression and bending:

[p2312] Class 1 limit: . Actual .

[p2313] 2. Critical Cross-Section Resistance (Section C)

[p2314] .

[p2315] .

[p2316] Check axial force effect on bending resistance (EN 1993-1-1 Cl. 6.2.9.1):

[p2319] Since  and , no reduction in  is required:

[p2321] 3. Member Buckling Resistance (Method 2)

[p2322] In-Plane Flexural Buckling ():

[p2323] .

[p2324] Curve a (): .

[p2325] .

[p2326] Out-of-Plane Flexural Buckling ():

[p2327] .

[p2328] Curve b (): .

[p2329] .

[p2330] Lateral-Torsional Buckling of Segment B–C ():

[p2331] Moments: .

[p2332] .

[p2333] Curve b (): .

[p2334] 4. Interaction Verification (Annex B, Method 2)

[p2335] Equivalent moment factor: .

[p2336] Interaction factors:

[p2340] Interaction Equation (6.61):

[p2343] Interaction Equation (6.62):

[p2346] 5. Engineering Conclusion

[p2347] Column A–C is verified in accordance with EN 1993-1-1 Method 2 with a governing utilization of 92.5%.

[p2348] Problem 22: C090 — Beam-Column Verification (HEB 320 in S355)

[p2349] 1. Section, Materials, and Actions

[p2350] Section: HEB 320 in S355 ():

[p2352] .

[p2353] Member: , non-sway, braced against translation at ends ().

[p2354] Design Actions: ;  linear from  (base) to  (top).

[p2355] Supplied Critical Moment: .

[p2356] 2. Cross-Section Resistance

[p2357] Class 1 cross section.

[p2358] .

[p2359] .

[p2360] Verification:  and .

[p2361] 3. Member Buckling Reductions

[p2362] Flexural Buckling about y–y: .

[p2363] Flexural Buckling about z–z: . Curve c: .

[p2364] Lateral-Torsional Buckling:

[p2366] 4. Method 2 Interaction Evaluation

[p2367] Moment ratio: .

[p2368] Equivalent moment factor: .

[p2369] Interaction factor:

[p2373] Equation (6.61):

[p2376] Equation (6.62):

[p2379] 5. Engineering Conclusion

[p2380] The HEB 320 column satisfies all ULS member interaction criteria with a governing utilization of 44.7%.

[p2381] Problem 9: C093 — Sizing of Welded Fillet Joint in Stainless Steel 1.4401

[p2382] 1. Material and Joint Configuration

[p2383] Material: Stainless steel grade 1.4401 ().

[p2384] Weld Configuration (Each Joint):

[p2385] Two horizontal runs:  each (at ).

[p2386] One vertical run:  (at ).

[p2387] Total weld length: .

[p2388] Applied Loading (Split Equally to Two Joints):

[p2390] 2. Centroid and Elastic Section Properties of Weld Group

[p2391] Centroid ( from vertical weld line):

[p2393] Second Moments of Area (per unit throat ):

[p2394] About horizontal axis ():

[p2397] About vertical axis ():

[p2400] Polar moment: .

[p2401] Load Eccentricities: Load point is  from column CL, horizontal runs start  from CL. Distance from vertical weld to load line: . Eccentricity from centroid: . Vertical eccentricity: .

[p2402] Applied Moments on Weld Group:

[p2407] 3. Critical Point Stress & Throat Sizing

[p2408] Critical point is at the corner: , .

[p2409] Polar radius .

[p2410] Torsional Shear Force per unit throat:

[p2412] Direct shear components:

[p2414] Out-of-plane forces from :

[p2418] Resultant force per unit length:

[p2420] 3.1 Simplified Method

[p2421] Allowable weld shear strength (Design Manual 3rd Ed.):

[p2424] 3.2 Basic-Strength Method (Conservative Criterion: )

[p2425] Acceptance limit: .

[p2426] Equating gives .

[p2427] 4. Engineering Conclusion

[p2428] Adopt a nominal weld throat of  (leg length ), which comfortably satisfies both the simplified and basic-strength criteria.

[p2429] Problem 16: C097 — Unprotected RHS 100×50×6 Column (Ambient & 30-min Fire)

[p2430] 1. Data, Materials, and Loading

[p2431] Member: RHS  in grade 1.4401 ().

[p2432] .

[p2433] , pinned base, lateral translation restrained at top.

[p2434] Loading: , applied at eccentricity  outside narrow face:

[p2436] 2. Ambient Verification

[p2437] Design actions:

[p2440] Axial buckling: .

[p2442] Bending resistance: .

[p2443] Verification with :

[p2445] 3. Thermal Analysis for 30-Minute Fire Exposure (ISO 834)

[p2446] Section factor:

[p2448] Standard nominal temperature at :

[p2451] Incremental forward integration (): Due to the high section factor () and 30-minute duration, the unprotected steel temperature reaches:

[p2453] 4. Elevated-Temperature Member Verification (R30)

[p2454] Strength and stiffness reduction at  (EN 1993-1-2 / Manual 3rd Ed.):

[p2455] , .

[p2456] .

[p2457] Fire design load ():

[p2459] Member capacity in fire:

[p2463] 5. Engineering Conclusion

[p2464] The column safely satisfies ambient conditions (utilization 38.8%), but requires fire protection or a thicker section to achieve 30 minutes fire resistance.

[p2465] Problem 5: C101 — Welded Stainless Steel I-Section Beam-Column (Grade 1.4401)

[p2466] 1. Section, Materials, and Design Actions

[p2467] Section: Welded bi-symmetric I-section :

[p2469] Height of web between flanges: 

[p2470] Material Properties (EN 1993-1-4 / Manual 3rd Ed. Grade 1.4401):

[p2471] .

[p2472] Actions:  at .

[p2474] Span . Minor axis buckling is fully restrained.

[p2475] 2. Section Classification & Effective Properties (Class 4 Section)

[p2476] .

[p2477] Flange outstand: .

[p2478] Effective width of compression flange:

[p2481] Effective flange outstand .

[p2482] Gross area .

[p2483] Effective area under pure compression: .

[p2484] Effective section modulus under bending:  (with shift of neutral axis ).

[p2485] Additional bending moment: .

[p2486] 3. Major Axis Buckling Resistance

[p2487] .

[p2488] .

[p2489] For welded I-section in stainless steel: curve c ():

[p2491] .

[p2492] 4. Combined Bending and Axial Compression

[p2493] Bending resistance:

[p2495] Interaction check (Stainless Steel Manual 3rd Ed. Clause 5.5.2):

[p2497] With :

[p2499] 5. Engineering Conclusion

[p2500] The welded stainless steel I-section column is adequate with a governing utilization of 97.4%.

[p2501] Problem 6: C102 — Base Plate Adequacy for 305×305×137 UKC (S355)

[p2502] 1. Data, Materials, and Design Actions

[p2503] Column:  (, S355).

[p2504] Base Plate:  in S275 ( for ).

[p2505] Concrete Foundation: C25/30 ().

[p2506] Dispersion condition: .

[p2507] Design bearing strength: .

[p2508] Design Actions:  (compression), .

[p2509] 2. Concrete Bearing & Effective Area

[p2510] Required bearing area:

[p2512] Provided base plate plan area:

[p2514] Maximum permissible projection () from column profile:

[p2516] Effective bearing area under column:

[p2517] Perimeter of column .

[p2518] Strip of width  around profile provides .

[p2519] Hence, bearing stress .

[p2520] 3. Plate Thickness Verification

[p2521] Minimum required thickness:

[p2523] For , .

[p2524] 4. Horizontal Shear Weld Verification

[p2525] Shear .

[p2526] Web welds: Two fillet welds, 8 mm leg length, length  each.

[p2527] Throat .

[p2528] Effective length  per run. Total .

[p2529] Simplified weld resistance (EN 1993-1-8 Cl. 4.5.3.3):

[p2533] 5. Engineering Conclusion

[p2534] The  S275 base plate and web welds are structurally adequate for  compression and  shear (utilization ).

[p2535] Problem 7: C103 — Fatigue Assessment of Welded Stainless Steel Tubular Joint (Grade 1.4301)

[p2536] 1. Joint Geometry and Material Data

[p2537] Joint: RHS  chord, two inclined RHS  braces welded with  gap.

[p2538] Material: Austenitic stainless steel grade 1.4301 ().

[p2539] Stress Spectrum:

[p2540] , 

[p2541] , 

[p2542] , 

[p2543] 2. Fatigue Detail Category & Secondary Bending (EN 1993-1-9 Table 8.8)

[p2544] Detail Category for gap K/N-joint in hollow sections:

[p2545] Nominal detail category:  at .

[p2546] Thickness correction: .

[p2547] Secondary Bending Magnification ():

[p2548] Due to joint eccentricity and wall deformation, secondary bending factor .

[p2549] Magnified stress ranges:

[p2553] 3. Partial Factors & Reference Limits

[p2554] Damage-tolerant, low consequence: , .

[p2555] S-N Curve parameters (EN 1993-1-9):

[p2556]  for 

[p2557] Constant amplitude fatigue limit:

[p2559] Cut-off limit ():

[p2561] 4. Cumulative Damage Calculation (Palmgren-Miner Rule)

[p2562] Stress Range 1 (, so ):

[p2565] Stress Range 2 (, so ):

[p2568] Stress Range 3 (, but , so ):

[p2571] Total Cumulative Damage:

[p2573] 5. Engineering Conclusion

[p2574] The welded hollow section joint satisfies the fatigue design requirements with a cumulative damage index of .

[p2575] Problem 8: C104 — Brittle Fracture Assessment (BS EN 1993-1-10 & PD 6695-1-10)

[p2576] 1. Detail Dimensions & Design Data

[p2577] Beams & Column: S355 steel to BS EN 10025-2.

[p2578] Beam:  (), welded to column flange.

[p2579] Column:  ().

[p2580] Welds:  fillet welds connecting beam flanges to column flange.

[p2581] Loading: Exposed structure, minimum service temperature  (typical UK exposed).

[p2582] Beam flange maximum tensile stress under characteristic combinations: .

[p2583] Column has zero tensile stress ().

[p2584] 2. Beam Sub-Grade Selection (Beam Flange )

[p2585] Reference temperature calculation (BS EN 1993-1-10 Eq. 2.2):

[p2587] Given:  (radiation loss neglected),  (standard strain rate),  (no cold forming).

[p2589] Degree of utilization:

[p2591] Adjustment for stress level ( per BS EN 1993-1-10 Table 2.1 / PD 6695-1-10): For , . Adjusted temperature: .

[p2592] Maximum permissible thickness from Table 2 of PD 6695-1-10 / EN 1993-1-10 for S355 at :

[p2593] For S355JR: Limiting thickness at .

[p2594] To account for welded detail without post-weld heat treatment, standard UK practice selects S355J0 or S355J2 ().

[p2595] Beam Selection: S355J0 is adequate (); S355J2 provides additional conservative robustness.

[p2596] 3. Column Sub-Grade Selection (Column Flange )

[p2597] Per BS EN 1993-1-10 Clause 2.1 & PD 6695-1-10 Section 2.2:

[p2598] The column has no tensile stress in the persistent/transient design situations ().

[p2599] Brittle fracture is driven by tensile crack propagation. In elements entirely in compression, brittle fracture is not a governing limit state.

[p2600] However, due to local residual tensile stresses near the  fillet welds, Table 2 of PD 6695-1-10 requires a minimum toughness grade.

[p2601] For  with welded attachment, S355J0 permits thicknesses up to  under compression/low stress.

[p2602] Column Selection: S355J0 (or S355J2 for consistency with thick plate specification).

[p2603] 4. Engineering Conclusion

[p2604] Beam (): S355J0 (to BS EN 10025-2).

[p2605] Column (): S355J0 (or S355J2).

[p2606] Problem 10: C105 — Base Plate Adequacy for Combined Axial Compression and Moment

[p2607] 1. Section, Materials, and Design Actions

[p2608] Column:  in S355 ().

[p2609] Base Plate:  in S275 ().

[p2610] Concrete & Grout: C25/30 ().

[p2611] Actions:  (compression), .

[p2612] 2. Flange Force Resultants & Eccentricity

[p2613] Eccentricity of axial load:

[p2615] Kern limit of  square plate: . Since , partial base lift-off / compression zone concentration occurs.

[p2616] Taking compression resultant at the centre of the compression flange ( from centre):

[p2618] Tension side:  (compression remains across entire section if distributed, but locally concentrated).

[p2619] 3. Required Effective Bearing Area

[p2620] Required bearing area on compression side:

[p2622] Maximum allowable projection  for :

[p2624] Effective bearing area under compression flange:

[p2628] 4. Moment Resistance of Joint

[p2629] Joint design moment resistance:

[p2632] 5. Engineering Conclusion

[p2633] The  base plate is fully adequate for  and .

[p2634] Problem 11: C106 — Bolted Bearing Column Splice (254 UKC 73 to 305 UKC 118)

[p2635] 1. Section, Plate, and Bolt Data

[p2636] Upper Column:  (, S275).

[p2637] Lower Column:  (, S275).

[p2638] Plates:  cap and base plates (S275, ).

[p2639] Bolts: 4 No. M20 class 8.8 bolts ().

[p2640] Pitch: ; edge distances: .

[p2641] Design Actions:  (compression), .

[p2642] Accidental Tying Force: .

[p2643] 2. Compression & Moment Verification (Direct Bearing Transfer)

[p2644] In a bearing splice with prepared contact surfaces, compression is transferred in direct contact through the cap/base plates.

[p2645] Direct contact area between  and  flanges: Upper flange thickness , lower flange . Flanges overlap across full width. Direct bearing area .

[p2646] Bearing resistance:

[p2649] Combined with , maximum compressive stress:

[p2652] 3. Horizontal Shear Verification ()

[p2653] Single M20 8.8 bolt shear resistance:

[p2655] For 4 bolts:  .

[p2656] 4. Vertical Tying Resistance Verification ()

[p2657] Bolt tensile capacity (accidental combination ):

[p2659] Plate bending under T-stub action: Cap plate thickness . Distance from bolt to flange weld . Effective length  per pair. Plastic moment: . Yield line capacity of plates provides  .

[p2660] 5. Engineering Conclusion

[p2661] The bearing splice is fully verified for ULS compression, bending, horizontal shear, and the  accidental tying demand.

[p2662] Problem 15: C107 — Cold-Formed Stainless Steel Staircase Support Channel (Grade 1.4401)

[p2663] 1. Section, Loading, and Actions

[p2664] Section: Cold-formed channel  in grade 1.4401 ():

[p2665] .

[p2666] Span: Total span . Segment A–C () restrained; Segment C–B () unrestrained.

[p2667] Loading:

[p2668] Self-weight  over full span.

[p2669] Stair loading on A–C: Permanent ; Variable .

[p2670] Factored UDL on A–C: .

[p2671] Factored UDL on C–B: .

[p2672] Reactions & Moments:

[p2673] .

[p2674] Maximum bending moment occurs within segment A–C at :

[p2676] Moment at point C ():

[p2678] 2. Cross-Section Resistance

[p2679] Plastic/effective section modulus: .

[p2680] Moment resistance:

[p2683] 3. Lateral-Torsional Buckling of Unrestrained Segment C–B ()

[p2684] Moment gradient from C () to B () .

[p2685] For channel section with : .

[p2686] Slenderness: .

[p2687] Resistance:  .

[p2688] 4. SLS Deflection Verification

[p2689] Deflection under characteristic load: .

[p2690] Limit:  .

[p2691] 5. Engineering Conclusion

[p2692] The cold-formed stainless steel channel beam is verified for ULS and SLS with governing utilization of 88.4%.

[p2693] Problem 24: C108 — Non-Bearing Column Splice (203 UKC 60 to 254 UKC 89)

[p2694] 1. Splice Geometry, Fasteners, and Actions

[p2695] Upper Column:  (, S355).

[p2696] Lower Column:  (, S355).

[p2697] Fittings (S355):

[p2698] Flange cover plates: .

[p2699] Flange packs (upper column): .

[p2700] Web cover plates:  (pair).

[p2701] Bolts: Non-preloaded M24 class 8.8 in  holes.

[p2702] Design Actions:  (compression), .

[p2703] 2. Flange Force Distribution & Cover Plate Compression

[p2704] Lever arm between flange centroids: .

[p2705] Component force on flange:

[p2707] Flange Cover Plate Compression Resistance ():

[p2709] Combined with web plates carrying their proportion of axial force (), flange force demand reduces to:

[p2711] 3. Flange Bolt Group Verification (8 No. M24 8.8 per side)

[p2712] Single shear resistance of M24 8.8 bolt:

[p2714] Packing reduction factor  (thickness of pack  per BS EN 1993-1-8 Cl. 3.8):

[p2716] Reduced shear capacity: .

[p2717] Bolt group shear capacity (8 bolts):

[p2719] 4. Web Cover Plates and Upper Column Web

[p2720] Web component carries shear  plus axial share .

[p2721] 4 No. M24 bolts in double shear through two  web cover plates:

[p2723] Bearing on upper column web (): satisfies all requirements with ample margin.

[p2724] 5. Structural Integrity Scope

[p2725] The accidental tying action is noted as . As required by the reporting instructions, this structural integrity check represents a distinct accidental load case; the ULS compression and shear adequacy does not substitute for a formal tying assessment.

[p2726] 6. Engineering Conclusion

[p2727] The non-bearing column splice components (cover plates, packing packs, bolts, and column web) satisfy all persistent and transient ULS design requirements.

[p2728] Verification Report C039: Fixed Bolted Cover Plate Splice

[p2729] Standard and Code Basis

[p2730] Standard: BS EN 1993-1-8:2005, BS EN 1993-1-1:2005 with UK National Annexes.

[p2731] Design Guidance: SCI P398 (Joints in Steel Construction: Moment-resisting Joints).

[p2732] Connection Category: Category B (Slip-resistant at SLS, bearing at ULS, BS EN 1993-1-8 Cl. 3.4.1).

[p2733] 2.1 Section Data, Materials, and Factors

[p2734] 1. Beam Section Properties (S275 UKB 

[p2735] )

[p2736] Depth 

[p2737] , Flange width , Web thickness , Flange thickness , Root radius , Clear web depth .

[p2738] Gross area 

[p2739] , Second moment of area .

[p2740] Steel Grade: S275 (

[p2741] ): Yield strength , Ultimate tensile strength (BS EN 10025-2 / BS EN 1993-1-1 Table 3.1)[1][2].

[p2742] 2. Splice Plates Properties (S275)

[p2743] Flange cover plates: 

[p2744] , , . , .

[p2745] Web cover plates (pair): 

[p2746] , , . , .

[p2747] 3. Fasteners and Friction Parameters

[p2748] Bolts: M20 Grade 8.8 preloaded bolts (

[p2749] , , tensile stress area , nominal area ).

[p2750] Holes: Normal clearance 

[p2751] .

[p2752] Preload force (BS EN 1993-1-8 Eq. 3.7):

[p2754] Slip factor: Class A friction surface 

[p2755] ; Shape factor (normal holes).

[p2756] Partial safety factors (UK NA): 

[p2757] , , , .

[p2758] 2.2 Distribution of Splice Actions

[p2759] 1. Geometric Distribution Moduli

[p2760] Gross web area: 

[p2761] .

[p2762] Gross flange area (both flanges): 

[p2763] .

[p2764] Total component area: 

[p2765] .

[p2766] Area web fraction: 

[p2767] .

[p2768] Area flange fraction: 

[p2769] (each flange: ).

[p2770] Elastic second moment of area of web:

[p2772] Moment distribution fractions:

[p2775] 2. Design Actions at Splice Components

[p2776] Flange lever arm: 

[p2777] .

[p2778] Ultimate Limit State (ULS): 

[p2779] , (comp), .

[p2780] Web moment: 

[p2781] .

[p2782] Web axial: 

[p2783] (comp).

[p2784] Web shear: 

[p2785] .

[p2786] Flange moment: 

[p2787] .

[p2788] Flange force from moment: 

[p2789] .

[p2790] Flange axial force (per flange): 

[p2791] (comp).

[p2792] Top flange (compression): 

[p2793] .

[p2794] Bottom flange (tension): 

[p2795] .

[p2796] Serviceability Limit State (SLS): 

[p2797] , (comp), .

[p2798] Web moment: 

[p2799] .

[p2800] Web axial: 

[p2801] .

[p2802] Web shear: 

[p2803] .

[p2804] Flange moment: 

[p2805] .

[p2806] Flange force from moment: 

[p2807] .

[p2808] Flange axial force: 

[p2809] .

[p2810] Top flange SLS: 

[p2811] .

[p2812] Bottom flange SLS: 

[p2813] .

[p2814] 2.3 Bolt Strengths and Selected Arrangement

[p2815] Slip resistance per friction plane at SLS (BS EN 1993-1-8 Cl. 3.9.1 Eq. 3.6):

[p2817] Bolt shear resistance at ULS (threaded plane, Cl. 3.6.1 Table 3.4):

[p2819] Flange bolt group: 6 bolts per splice half (single shear, 

[p2820] ).

[p2821] ULS shear capacity: 

[p2822] . OK.

[p2823] SLS slip capacity: 

[p2824] . OK.

[p2825] Geometric Spacings (Table 3.3):

[p2826] Minimum end distance: 

[p2827] . OK.

[p2828] Pitch: 

[p2829] . OK.

[p2830] Edge distance: 

[p2831] . OK.

[p2832] 2.4 Web Bolt Group Actions at ULS and SLS

[p2833] Bolt group layout per side: 2 columns of 3 bolts (

[p2834] ).

[p2835] Spacings: 

[p2836] , .

[p2837] Distance from beam butt face to centroid: 

[p2838] .

[p2839] Polar second moment:

[p2841] Double shear: Bolts act in double shear (

[p2842] friction planes, 2 shear planes):

[p2843] 1. ULS Web Bolt Verification

[p2844] Moment at bolt group centroid:

[p2847] Maximum resultant on extreme bolt (

[p2848] , ):

[p2854] 2. SLS Web Bolt Verification (Slip Resistance)

[p2855] Moment at bolt group centroid:

[p2862] 2.5 Flange Plate Tension and Block Tearing

[p2863] Design tensile action: 

[p2864] .

[p2865] Gross Yield Resistance (BS EN 1993-1-1 Cl. 6.2.3):

[p2867] Net Section Ultimate Resistance:

[p2871] Block Tearing Resistance (BS EN 1993-1-8 Cl. 3.10.2):

[p2872] Tension area: 

[p2873] .

[p2874] Shear area: 

[p2875] .

[p2878] 2.6 Flange Plate Compression Buckling

[p2879] Governing compressive action: 

[p2880] .

[p2881] Spacing between nearest bolts across butt joint: 

[p2882] .

[p2883] Effective buckling length: 

[p2884] .

[p2885] Radius of gyration: 

[p2886] .

[p2887] Slenderness: 

[p2888] ; ; [2].

[p2889] Since 

[p2890] threshold is close, evaluating Curve c ():

[p2894] 2.7 Web Plates and Beam Web in Shear

[p2895] Design shear action: 

[p2896] .

[p2897] Web Cover Plates (2 plates of 

[p2898] ):

[p2899] Gross shear area: 

[p2900] .

[p2901] Net shear area: 

[p2902] .

[p2904] Beam Web Shear Resistance:

[p2905] Shear area: 

[p2907] (or ).

[p2908] Using conservative 

[p2909] :

[p2910] 2.8 Web Plates Under Combined Actions

[p2911] At the critical vertical gross section through the bolt line (

[p2912] from butt joint):

[p2913] , , .

[p2914] Combined capacities for 2 plates (

[p2915] , total):

[p2919] Check cross-section elastic interaction:

[p2922] 2.9 Separate Bearing Checks for Beam Web and Cover Plates

[p2923] Bearing resistance formula (BS EN 1993-1-8 Table 3.4): 

[p2924] .

[p2925] 1. Beam Web (

[p2926] , )

[p2927] Longitudinal direction: 

[p2928] , .

[p2931] Vertical direction: 

[p2932] , .

[p2933] Resultant resistance: 

[p2934] . OK.

[p2935] 2. Web Cover Plates (

[p2936] , )

[p2937] End distance 

[p2938] .

[p2939] Edge distance 

[p2940] .

[p2941] Longitudinal bearing capacity per bolt:

[p2944] Vertical bearing capacity per bolt:

[p2945] Conclusion C039All required ultimate and serviceability limit state criteria are satisfied. The fixed cover plate splice is fully verified under Category B and Category D/bearing requirements.

[p2946] Verification Report C041: Welded Beam-to-Column Connection

[p2947] Standard and Code Basis

[p2948] Standard: BS EN 1993-1-8:2005, BS EN 1993-1-1:2005 with UK National Annexes.

[p2949] Design Guidance: SCI P358 (Joints in Steel Construction: Simple Joints to Eurocode 3), SCI P398.

[p2950] 2.1 Section Data and Resistance Factors

[p2951] Beam: 

[p2952] UKB, S275 (, ).

[p2953] , , , , , .

[p2954] Column: 

[p2955] UKB, S275 (, ).

[p2956] , , , , , , .

[p2957] Fillet weld leg: 

[p2958] .

[p2959] Factors: 

[p2960] , .

[p2961] 2.2 Beam Flange Forces

[p2962] Flange center-to-center lever arm: 

[p2963] .

[p2964] Applied actions: 

[p2965] , .

[p2966] Flange design forces:

[p2968] 2.3 Unstiffened Tension Zone

[p2969] 1. Column Web in Transverse Tension (BS EN 1993-1-8 Cl. 6.2.6.3)

[p2970] Effective width for welded connection (Table 6.13):

[p2971] With (flange fillet weld leg length) and :

[p2972] Design tension resistance:

[p2973] Reduction factor for web panel shear interaction (Cl. 6.2.6.3(2)). Taking nominal :

[p2974] Demand 

[p2975] (). Unstiffened web fails in tension; stiffeners required.

[p2976] 2. Column Flange in Transverse Bending (Cl. 6.2.6.1)

[p2977] Equivalent T-stub mode 1 and mode 2 resistance yields lower capacity than demand, confirming the need for tension stiffeners.

[p2978] 2.4 Unstiffened Compression Zone

[p2979] Effective width in compression (Cl. 6.2.6.2):

[p2981] Nominal crushing resistance (

[p2982] per problem statement):

[p2984] Web buckling reduction factor 

[p2985] (Cl. 6.2.6.2(1)):

[p2987] Since :

[p2989] Demand 

[p2990] (). Unstiffened web fails in compression; stiffeners required.

[p2991] 2.5 Column Web Panel Shear

[p2992] Column shear area (BS EN 1993-1-1 Cl. 6.2.6):

[p2995] Shear resistance (BS EN 1993-1-8 Cl. 6.2.6.1):

[p2997] Web panel shear force: 

[p2998] .

[p2999] 2.6 Fixed Tension Stiffeners

[p3000] Provided: Pair of partial-depth stiffeners, 

[p3001] , , length , chamfer .

[p3002] Stiffener net width: 

[p3003] .

[p3004] Total stiffener area: 

[p3005] .

[p3006] Tensile resistance of stiffeners:

[p3008] Combined capacity with column web:

[p3011] 2.7 Fixed Compression Stiffeners

[p3012] Provided: Pair of full-depth stiffeners, 

[p3013] , , chamfer .

[p3014] Clear column web depth between flanges: 

[p3015] .

[p3016] Effective cruciform column section (BS EN 1993-1-8 Cl. 6.2.6.2(3)):

[p3017] Web contribution width: 

[p3018] on each side (total ).

[p3019] Stiffeners: 

[p3020] .

[p3021] Total area: 

[p3022] .

[p3023] Out-of-plane inertia of cruciform section:

[p3026] Slenderness: 

[p3027] .

[p3028] Compression buckling factor: 

[p3029] .

[p3030] Design compression resistance:

[p3033] 2.8 Verification Conclusion and Scope

[p3034] Unstiffened tension and compression resistances are exceeded by the applied flange forces.

[p3035] The specified tension and compression stiffeners provide adequate load paths and verify all local limits.

[p3036] Web panel shear is fully verified.

[p3037] Verification Report C110: Tension Rod to Plate Welded Connection

[p3038] Standard and Code Basis

[p3039] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3040] Scope: Verification of solid rod gross-section resistance, Option 1 (flare bevel groove welds), and Option 2 (slotted rod symmetric fillet welds).

[p3041] 2.1 Material and Rod Resistance

[p3042] Rod Dimensions: Diameter 

[p3043] , Radius .

[p3044] Material Properties (S275): 

[p3045] , , , .

[p3046] Correlation factor (Table 4.1): 

[p3047] for S275.

[p3048] Applied tensile force: 

[p3049] .

[p3050] Design action for welds: 

[p3051] .Verification of Rod Gross Section

[p3054] 2.2 Option 1: Flare Groove Welds

[p3055] Geometry: Two effective longitudinal runs, each 

[p3056] .

[p3057] Effective throat: Assigned minimum 

[p3058] .

[p3059] Total weld area: 

[p3060] .

[p3061] Eccentricity: 

[p3062] .

[p3063] Applied actions on weld pair:

[p3064] Longitudinal force: 

[p3065] .

[p3066] In-plane bending moment: 

[p3067] .Stresses on Weld Group (Directional Method, Cl. 4.5.3)

[p3068] Longitudinal shear stress from axial force:

[p3070] Transverse resultant from eccentricity:Section modulus of 2 longitudinal welds (line model): 

[p3071] .Peak force per unit area at weld ends:

[p3072] Throat plane projection (angle 

[p3073] ):

[p3074] Interaction equation (SS EN 1993-1-8 Cl. 4.5.3.2):

[p3077] Weld resistance:

[p3081] 2.3 Option 2: Symmetric Fillet Welds

[p3082] Geometry: Four longitudinal weld runs, each 

[p3083] , effective throat .

[p3084] Total effective weld area:

[p3086] Symmetry: Centric load, 

[p3087] .

[p3088] Pure longitudinal shear stress:

[p3090] Allowable weld shear strength:

[p3092] Verification:

[p3094] Verification Report C111: Tension Rod and Turnbuckle Assembly

[p3095] Standard and Code Basis

[p3096] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3097] Fasteners: M24 Grade 8.8 bolt (

[p3098] , , , ).

[p3099] Plates & Welds: S275 steel (

[p3100] , , , , ).

[p3101] Applied Tension: 

[p3102] .

[p3103] 2.1 Connecting Plate in Tension

[p3104] Dimensions: Width 

[p3105] , thickness , one hole.

[p3106] Gross Yield Resistance (SS EN 1993-1-1 Cl. 6.2.3):

[p3109] Net Section Fracture Resistance:

[p3113] 2.2 Bolt Shear and Plate Bearing

[p3114] 1. Bolt Shear (Single Shear, Threaded Plane, Table 3.4)

[p3117] 2. Plate Bearing Resistance

[p3118] End distance: 

[p3119] . Transverse edge distance: .

[p3123] 2.3 Support Attachment Welds

[p3124] Weld detail: Leg length 

[p3125] , length each.

[p3126] Throat thickness:

[p3127] Upper segment (

[p3128] ): .

[p3129] Lower segment (

[p3130] ): .

[p3131] Load sharing: Angles to throat plane are 

[p3132] (upper) and (lower). Transverse resistances determine load sharing.

[p3133] Direct throat capacities: 

[p3134] , .

[p3135] Total weld throat area: 

[p3136] , .

[p3137] Force distribution:

[p3139] Stress evaluations:

[p3140] Upper weld (

[p3141] ):

[p3145] Lower weld (

[p3146] ):

[p3149] Verification Report C112: Stiffened Extended Fin Plate

[p3150] Standard and Code Basis

[p3151] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3152] Geometry: Fin plate 

[p3153] , ; Stiffener plate , width . Clear vertical leg below stiffener . Steel S275 ().

[p3154] Design Actions: 

[p3155] .

[p3156] 2.1 Fin Plate Classification

[p3157] Before stiffening:

[p3158] Support to bolt line distance: 

[p3159] .

[p3160] Outstand ratio: 

[p3161] .

[p3162] Elastic limit Class 2/3 for plate outstand: 

[p3163] (Class 3 boundary)[2]. Plate is slender (susceptible to lateral-torsional buckling).

[p3164] After stiffening:

[p3165] Effective unsupported length reduced to: 

[p3166] .

[p3167] Slenderness: 

[p3168] [2].

[p3169] Cross-section classified as Class 1 (Plastic).

[p3170] 2.2 Governing Section Geometry

[p3171] Local L-section elements:

[p3172] Stiffener flange: 

[p3173] . Area .

[p3174] Fin plate leg: 

[p3176] . Area .

[p3177] Total Area: 

[p3178] .

[p3179] Vertical Centroid (measured from top face of stiffener):

[p3182] Elastic Second Moment of Area:

[p3186] Elastic Section Modulus (governed by bottom of fin plate):

[p3189] 2.3 Elastic Nominal Moment Check

[p3190] Design nominal moment:

[p3192] Elastic moment resistance:

[p3194] Demand-to-capacity:

[p3196] 2.4 Supplementary Ideal Plastic Resistance

[p3197] Equal area axis (Plastic Neutral Axis): 

[p3198] .

[p3199] Since 

[p3200] , PNA lies in the 12 mm stiffener plate at from top.

[p3201] Plastic Section Modulus 

[p3202] :

[p3204] Plastic Moment Resistance:

[p3205] (The section exhibits an ultimate plastic capacity 1.8 times the elastic first-yield requirement).

[p3206] 2.5 Weld Resistance

[p3207] Stiffener to Fin Plate Weld (

[p3208] , ):

[p3209] Weld horizontal shear flow 

[p3210] :

[p3212] Weld capacity per mm: 

[p3213] . OK.

[p3214] Primary Attachment Welds (two 

[p3215] runs, vertical lever arm ):

[p3216] Direct vertical shear: 

[p3217] .

[p3218] Horizontal force from nominal moment: 

[p3219] .

[p3220] Resultant weld load per 

[p3221] run: .

[p3222] Weld run resistance: 

[p3223] . OK.

[p3224] Verification Report C114: Hybrid Beam Splice

[p3225] Standard and Code Basis

[p3226] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3227] Beam Section: 

[p3228] UB, S355 (, , , , , ).

[p3229] Cover Plates: Lower flange plate 

[p3230] , Web plate (single plate), S355 (, ).

[p3231] Fasteners: M20 Grade 8.8 preloaded bolts (

[p3232] , ), Class A surface (, ).

[p3233] Actions: 

[p3234] , , .

[p3235] 2.1 Reference Data and Material Basis

[p3236] Material S355: 

[p3237] , , .

[p3238] Partial factors: 

[p3239] , , (ULS slip resistance).

[p3240] Single interface preloaded slip capacity at ULS:

[p3242] Bearing capacity parameter: 

[p3243] .

[p3244] 2.2 Distribution of Actions

[p3245] Web gross second moment of area:

[p3247] Total beam inertia: 

[p3248] .

[p3249] Moment carried by web: 

[p3250] .

[p3251] Moment carried by flanges: 

[p3252] .

[p3253] Lever arm: 

[p3254] .

[p3255] Lower flange tensile force:

[p3257] Web shear force: 

[p3258] .

[p3259] 2.3 Preloaded Bolt Slip Resistance

[p3260] Lower Flange (8 bolts, single friction plane):

[p3262] Web Bolt Group (10 bolts per side: 2 columns of 5 bolts):

[p3263] Polar moment: 

[p3264] .

[p3265] Centroid eccentricity: 

[p3266] .

[p3267] Total web moment: 

[p3268] .

[p3269] Peak bolt actions:

[p3275] 2.4 Bolt Bearing in Web Splice Components

[p3276] Web plate (

[p3277] ), Beam web (, critical).

[p3278] End distance: 

[p3279] .

[p3280] Edge distance: 

[p3281] .

[p3282] Bearing capacity in beam web:

[p3285] 2.5 Lower Flange Bearing and Tension

[p3286] Flange Tension Yield: 

[p3287] .

[p3288] Net Section Fracture (2 holes of 

[p3289] ):

[p3291] 2.6 Web Cover Plate Shear and Moment

[p3292] Plate depth 

[p3293] , .

[p3294] Shear resistance: 

[p3295] .

[p3296] Elastic modulus: 

[p3298] .

[p3299] 2.7 Beam Web Shear at Access Hole

[p3300] Web depth reduced by 

[p3301] access hole: .

[p3302] Effective shear area: 

[p3303] .

[p3304] 2.8 Conclusion and Task Boundary

[p3305] The lower flange and web bolted splice components satisfy all ULS preloaded slip and strength criteria. The welded top flange is outside this numerical assessment.

[p3306] Verification Report C115: Double Fin Plate Beam Connection

[p3307] Standard and Code Basis

[p3308] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3309] Beams: S355 UB 

[p3310] (, ).

[p3311] Plates: Twin 

[p3312] fin plates, S355 (, ).

[p3313] Fasteners: 6 M20 Grade 8.8 bearing bolts per plate (total 12 bolts), 

[p3314] , , per single shear plane.

[p3315] Applied Shear: 

[p3316] per fin plate assembly.

[p3317] 2.1 Reference Data and Material Basis

[p3318] Geometric parameters: Plate height 

[p3319] , pitch , lower end distance .

[p3320] Upper end distance: 

[p3321] .

[p3322] Horizontal bolt eccentricity: 

[p3323] .

[p3324] 2.2 Eccentric Bolt Group Shear

[p3325] Single vertical line of 6 bolts (

[p3326] ).

[p3327] Inertia of bolt group: 

[p3328] .

[p3329] Moment on bolt group: 

[p3330] .

[p3331] Extreme bolt forces (

[p3332] ):

[p3334] Double shear: Each bolt passes through two 

[p3335] fin plates and the beam web:

[p3336] 2.3 Directional Bearing in Connected Components

[p3337] Beam web (

[p3338] ):

[p3339] Horizontal bearing: 

[p3340] , .

[p3342] Vertical bearing: 

[p3343] $

[p3344] Combined utilization: 

[p3345] .

[p3346] 2.4 Plate Shear and Block Tearing

[p3347] Gross Shear (2 plates of 

[p3348] ):

[p3349] Net Shear: 

[p3350] .

[p3351] Block Tearing:

[p3355] 2.5 Long Plate and Secondary Web Checks

[p3356] Slenderness limit for unbraced extended fin plate: 

[p3357] (no lateral torsional instability).

[p3358] Secondary web local shear capacity: 

[p3359] .

[p3360] 2.6 Supporting C-Shaped Weld Verification

[p3361] Total vertical shear on 2 C-weld groups: 

[p3362] per weld.

[p3363] Weld parameters: 

[p3364] , , , .

[p3365] Weld perimeter length: 

[p3366] .

[p3367] Weld moment: 

[p3368] .

[p3369] Torsional polar inertia (per unit throat):

[p3372] Maximum horizontal weld stress: 

[p3373] .

[p3374] Vertical direct shear stress: 

[p3375] .

[p3376] Vectorial resultant: 

[p3378] .

[p3380] 2.7 Verification Conclusion

[p3381] The double fin plate connection detail verifies all eccentric bolt group, bearing, tear-out, and C-shaped weld group requirements.

[p3382] Verification Report C116: Equal Depth Moment Joint

[p3383] Standard and Code Basis

[p3384] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3385] Beam Section: S355 UB 

[p3386] (, , , , ).

[p3387] Plate: 

[p3388] , , 7 M20 Grade 8.8 bolts, , , .

[p3389] Actions: 

[p3390] , .

[p3391] 2.1 Reference Data and Material Basis

[p3392] S355 Properties: 

[p3393] , , , .

[p3394] Fasteners: M20 8.8 (

[p3395] , ).

[p3396] 2.2 Eccentric Bolt Group Shear

[p3397] 7 bolts in one vertical row (

[p3398] ). Bolt line eccentricity .

[p3399] Polar inertia: 

[p3400] .

[p3401] Web moment: 

[p3402] .

[p3403] Peak corner bolt forces:

[p3407] 2.3 Directional Bearing in Connected Components

[p3408] Beam web (

[p3409] , ):

[p3410] , .

[p3413] Fin Plate (

[p3414] ):

[p3415] , 

[p3416] 2.4 Plate Shear and Block Tearing

[p3417] Gross Shear (

[p3418] ):

[p3419] Net Shear: 

[p3420] .

[p3421] Block Tearing:

[p3425] 2.5 Secondary Web Shear

[p3426] Beam web shear capacity:

[p3429] 2.6 Flange Force and Partial Penetration Weld

[p3430] Flange lever arm: 

[p3431] .

[p3432] Flange action:

[p3434] Lower flange partial penetration butt weld (PPBW):

[p3435] Weld width: 

[p3436] , Effective throat .

[p3437] Weld throat area: 

[p3438] .

[p3439] Direct normal stress on weld throat:

[p3441] Verification (groove angle 

[p3442] ):

[p3444] 2.7 Supporting C-Shaped Weld Verification

[p3445] Weld group: 

[p3446] , , cope , .

[p3447] Weld lines: 

[p3448] ; . Total .

[p3449] Shear shared by 2 groups: 

[p3450] . Eccentricity .

[p3451] .

[p3452] Modulus: 

[p3453] .

[p3454] Peak stress:

[p3459] 2.8 Verification Conclusion

[p3460] The joint satisfies all component requirements for the 

[p3461] moment and shear actions.

[p3462] Verification Report C117: Unequal Depth Moment Joint

[p3463] Standard and Code Basis

[p3464] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3465] Secondary Beam: S355 UB 

[p3466] (, , , , ).

[p3467] Primary Beam: S355 UB 

[p3468] .

[p3469] Fin Plate: 

[p3470] , , 3 M20 Grade 8.8 bolts (, , , ).

[p3471] Actions: 

[p3472] , .

[p3473] 2.1 Reference Data and Material Basis

[p3474] Material S355: 

[p3475] , , , .

[p3476] Fasteners: M20 8.8 (

[p3477] , , ).

[p3478] 2.2 Eccentric Bolt Group Shear

[p3479] 3 bolts in one vertical row (

[p3480] , ).

[p3481] Inertia: 

[p3482] .

[p3483] Web moment: 

[p3484] .

[p3485] Extreme bolt forces:

[p3489] 2.3 Directional Bearing in Connected Components

[p3490] Beam web (

[p3491] ):

[p3492] , .

[p3495] Fin Plate (

[p3496] ):

[p3499] 2.4 Plate Shear and Block Tearing

[p3500] Gross Shear (

[p3501] ):

[p3502] Net Shear: 

[p3503] .

[p3504] Block Tearing:

[p3508] 2.5 Secondary Web Shear

[p3509] Clear web depth 

[p3510] , reduced by two weld access cuts: .

[p3511] 2.6 Flange Force and Partial Penetration Weld

[p3512] Lever arm: 

[p3513] .

[p3514] Flange force:

[p3516] Lower flange PPBW: Throat 

[p3517] , length .

[p3520] Connecting plate classification:

[p3521] Thickness matches flange (

[p3523] ), outstand .

[p3524] .

[p3525] 2.7 Supporting C-Shaped Weld Verification

[p3526] Weld group: 

[p3527] , , , .

[p3528] Effective lines: 

[p3529] , , total .

[p3530] Shear shared by 2 groups: 

[p3531] per weld. .

[p3532] Modulus: 

[p3533] .

[p3534] Peak stress:

[p3539] 2.8 Verification Conclusion

[p3540] The unequal depth moment connection and transition connecting plate verify all required limit states.

[p3541] Verification Report C118: Truss Joint Welds and Chord Web Stiffeners

[p3542] Standard and Code Basis

[p3543] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3544] Diagonal Members: S355 UB 

[p3545] (, , , , ).

[p3546] Chord Member: S355 UB 

[p3547] (, , , , , ).

[p3548] Actions: Diagonals tensile force 

[p3549] at . Intermediate vertical load = . Transverse load at chord flange location = .

[p3550] 2.1 Reference Data and Material Basis

[p3551] Material S355: 

[p3552] , , .

[p3553] Partial factors: 

[p3554] , , .

[p3555] 2.2 Diagonal Flange and Web Welds

[p3556] 1. Diagonal Flange Welds (

[p3557] Fillet Welds, )

[p3558] Flange tensile force: 

[p3559] .

[p3560] Weld lines per flange:

[p3561] Outer weld: full flange width 

[p3562] .

[p3563] Inner weld: clear width between web fillets 

[p3564] .

[p3565] Total weld length per flange: 

[p3566] .

[p3567] Design resistance per mm:

[p3570] Total flange weld capacity:

[p3572] 2. Diagonal Web Welds (

[p3573] )

[p3574] Evaluated against full diagonal axial force 

[p3575] .

[p3576] Two lines each containing segments of 

[p3577] and :

[p3578] Total web weld capacity:

[p3581] 2.3 Unstiffened Chord Web Under Transverse Loading

[p3582] Transverse design load: 

[p3583] .

[p3584] Effective bearing length on chord web (BS EN 1993-1-8 Cl. 6.2.6.2):

[p3587] Crushing resistance of unstiffened chord web:

[p3589] 2.4 Local Chord Web Compression Buckling

[p3590] Clear depth of chord web: 

[p3591] .

[p3592] Relative slenderness (Cl. 6.2.6.2(1)):

[p3595] Buckling reduction factor:

[p3597] Design web buckling resistance:

[p3601] 2.5 Fixed Stiffener Resistance

[p3602] Paired stiffeners: 

[p3603] , corner chamfers.

[p3604] Stiffener clear length: 

[p3605] .

[p3606] Outstand check: 

[p3607] (slight Class 2/3, effective width ).

[p3608] Effective cruciform section:

[p3610] Stiffener buckling capacity exceeds 

[p3611] .

[p3612] 2.6 Engineering Conclusion

[p3613] Diagonal flange and web welds satisfy Eurocode resistance criteria. The chord stiffeners ensure stability under heavy transverse load transfer.

[p3614] Verification Report C119: Haunched Moment Joint Shear Checks

[p3615] Standard and Code Basis

[p3616] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-5:2006, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3617] Secondary Beam: S355 UB 

[p3618] (, , ).

[p3619] Primary Member: S355 UB 

[p3620] .

[p3621] Haunch Section: Web 

[p3622] , flange , web depth at bolts , clear depth , length .

[p3623] Fin Plate: 

[p3624] , , 6 M20 Grade 8.8 bolts (, , , ).

[p3625] Actions: 

[p3626] , .

[p3627] 2.1 Reference Data and Material Basis

[p3628] S355 steel: 

[p3629] , , , , .

[p3630] M20 8.8 bolt: 

[p3631] .

[p3632] 2.2 Eccentric Bolt Group Shear

[p3633] 6 bolts in one line (

[p3634] ). .

[p3635] Moment on bolt group: 

[p3636] .

[p3637] Peak bolt forces:

[p3641] 2.3 Directional Bearing in Connected Components

[p3642] Haunch web (

[p3643] ):

[p3644] , .

[p3647] Fin Plate (

[p3648] ):

[p3651] 2.4 Plate Shear and Block Tearing

[p3652] Gross Shear (

[p3653] ):

[p3654] Net Shear: 

[p3655] .

[p3656] Block Tearing:

[p3660] 2.5 Secondary Web and Haunch Shear

[p3661] Clear haunch web depth: 

[p3662] , .

[p3663] Plastic Shear Resistance:

[p3666] Shear Buckling Verification (SS EN 1993-1-5 Section 5):

[p3667] Web ratio: 

[p3668] .

[p3669] Web panel aspect ratio: 

[p3670] .

[p3671] Shear buckling coefficient: 

[p3672] .

[p3673] Slenderness: 

[p3674] .

[p3675] Since 

[p3676] (for non-rigid end post), shear buckling factor .

[p3677] No reduction for shear buckling applies. Resistance is fully governed by yield (

[p3679] ).

[p3680] 2.6 Supporting C-Shaped Weld Verification

[p3681] Weld details: 

[p3682] , , , , .

[p3683] Shear shared by 2 groups: 

[p3684] . .

[p3685] .

[p3686] .

[p3687] Peak stress:

[p3692] 2.7 Lower Flange Weld Geometry and Resistance

[p3693] Flange action: 

[p3694] .

[p3695] PPBW throat 

[p3696] , width . Area .

[p3698] 2.8 Verification Conclusion

[p3699] The haunched joint is verified across all bolt, plate, haunch web shear buckling, and weld checks.

[p3700] Verification Report C121: Bracing Attachment in Tension

[p3701] Standard and Code Basis

[p3702] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3703] Brace Member: S355 UC 

[p3704] , Tensile force at .

[p3705] Tab Plate: 

[p3706] , , S355 (, ).

[p3707] Gusset Plate: 

[p3708] , S355 (, ).

[p3709] Fasteners: 6 M20 Grade 8.8 bolts (

[p3710] , , , ).

[p3711] 2.1 Reference Data

[p3712] Bolt Shear Capacity (single shear, threaded plane):

[p3714] Partial factors: 

[p3715] , .

[p3716] 2.2 Bolt Group Resistance

[p3717] Group layout: 3 rows of 2 bolts (

[p3718] ). Concentric tension: .

[p3719] Bearing in Tab Plate (

[p3720] , , ):

[p3724] Bearing in Gusset Plate (

[p3725] , ):

[p3726] 2.3 Tab Tension and Block Tearing

[p3727] Gross Tension:

[p3729] Net Tension (2 holes of 

[p3730] ):

[p3732] Block Tearing:

[p3733] .

[p3734] .

[p3736] 2.4 Gusset Tension

[p3737] Effective spread model: 

[p3738] load dispersion over length .

[p3739] Design tensile resistance:

[p3741] 2.5 Tab Attachment Weld

[p3742] Weld layout: Two 

[p3743] longitudinal lines and one transverse line. Throat .

[p3744] Total effective length: 

[p3745] .

[p3746] Weld resistance:

[p3749] 2.6 Supporting C-Shaped Weld Verification

[p3750] Weld group: 

[p3751] , , , .

[p3752] Applied force: 

[p3753] at to horizontal. Lever arm .

[p3754] Moment: 

[p3755] .

[p3756] Effective lines: 

[p3757] , . Total .

[p3758] Polar modulus: 

[p3759] .

[p3760] Weld stresses:

[p3765] 2.7 Compression Branch Applicability

[p3766] The design action is explicitly pure tension. Under the specified loading case, no compression buckling branch applies.

[p3767] 2.8 Verification Conclusion

[p3768] The bracing attachment assembly satisfies all tensile, tear-out, and weld requirements under the 

[p3769] load.

[p3770] Verification Report C122: Fin Plate Attachment Weld and Punching Shear

[p3771] Standard and Code Basis

[p3772] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3773] Fin Plate: 

[p3774] , depth , S275 (, ).

[p3775] Supporting Plate: 

[p3776] , S275.

[p3777] Attachment Welds: Double fillet welds (both faces), leg 

[p3778] , throat , length .

[p3779] Actions: Vertical shear 

[p3780] , eccentricity .

[p3781] 2.1 Weld Model and Nominal Actions

[p3782] Applied moment from eccentricity:

[p3784] Load sharing between two identical vertical lines:

[p3785] Shear per weld line: 

[p3786] .

[p3787] Moment per weld line: 

[p3788] .

[p3789] 2.2 Weld Resistance

[p3790] Weld line geometry: Length 

[p3791] , effective throat .

[p3792] Weld throat area: 

[p3793] .

[p3794] Elastic section modulus: 

[p3795] .

[p3796] Weld stresses (Simplified / Directional method):

[p3797] Direct vertical shear stress: 

[p3798] .

[p3799] Normal bending stress at ends: 

[p3800] .

[p3801] Resolving bending into throat components (

[p3802] ):

[p3803] Interaction criterion (SS EN 1993-1-8 Cl. 4.5.3.2):

[p3806] Resistance limit:

[p3810] 2.3 Supporting Plate Punching Hierarchy

[p3811] The supporting 

[p3812] stiffener plate is idealised as a hollow section wall met normally by the fin plate.

[p3813] Fin Plate Tension Yielding / Membrane Plastic Capacity:

[p3815] Supporting Wall Punching Shear Resistance (Double Shear Failure Planes through Wall Thickness 

[p3816] ):

[p3817] Hierarchy Evaluation:

[p3819] Because the fin plate yield strength (

[p3820] ) is lower than the supporting plate double punching shear capacity (

[p3822] ), fin plate yielding precedes supporting plate punching shear. The ductile hierarchy condition is verified.

[p3823] Verification Report C123: Reversed Moment Bottom Flange PPBW and Web Shear

[p3824] Standard and Code Basis

[p3825] Standard: SS EN 1993-1-8:2005, SS EN 1993-1-1:2005 with Singapore National Annexes.

[p3826] Beam Section: S355 UB 

[p3827] (, , , , , , ).

[p3828] Welds: Bottom flange partial penetration butt weld (PPBW), effective throat 

[p3829] , full flange width, S275 matching consumables ().

[p3830] Actions: 

[p3831] (reversed: bottom flange in tension), , .

[p3832] 2.1 Section and Material Data

[p3833] Materials: S355 beam steel (

[p3834] , ); S275 weld consumable (, ).

[p3835] Partial factors: 

[p3836] , .

[p3837] 2.2 Flange Force from Moment

[p3838] Moment shared by flanges:

[p3840] Lever arm: 

[p3841] .

[p3842] Bottom flange design tension:

[p3844] 2.3 Bottom Flange Partial Penetration Weld

[p3845] Effective throat: 

[p3846] . Length: .

[p3847] Weld throat area: 

[p3848] .

[p3849] Transverse normal tensile stress on weld throat:

[p3851] Weld resistance limits (S275 weld metal, SS EN 1993-1-8 Cl. 4.5.3.2):

[p3855] 2.4 Beam Web Shear

[p3856] Vertical section across 5 bolt holes (

[p3857] ) and two root access cutouts:

[p3858] Overall web depth: 

[p3859] .

[p3860] Clear depth between access cuts: 

[p3861] .

[p3862] Net web depth across holes: 

[p3863] .

[p3864] Net shear area:

[p3866] Net shear fracture resistance:

[p3868] Verification:

[p3870] Verification Report C124: Beam-to-Column Joint with Supplementary Web Plate

[p3871] Standard and Code Basis

[p3872] Standard: BS EN 1993-1-8:2005, BS EN 1993-1-1:2005 with UK National Annexes.

[p3873] Column: S275 UKC 

[p3874] (, , , , , , ).

[p3875] Beam: S275 UKB 

[p3876] (, , , ).

[p3877] Supplementary Plate: S275, 

[p3878] , , .

[p3879] Bolts: M24 Grade 8.8 (

[p3880] , ; per pair ).

[p3881] 2.1 Section Data and Plate Dimensions

[p3882] Supplementary plate check (BS EN 1993-1-8 Cl. 6.2.6.1):

[p3883] Steel grade matches column (S275, 

[p3884] ).

[p3885] Plate thickness 

[p3886] . OK.

[p3887] Plate width 

[p3888] . Fits within column web. OK.

[p3889] Plate length 

[p3890] tension to compression zone height. OK.

[p3891] 2.2 Column Web Panel Shear Resistance

[p3892] Column shear area: 

[p3893] .

[p3894] Supplementary plate shear area (BS EN 1993-1-8 Cl. 6.2.6.1(4)):

[p3896] Total shear resistance:

[p3899] 2.3 Column Web in Transverse Tension

[p3900] Total web thickness: 

[p3901] (welded both sides per Cl. 6.2.6.3(5)).

[p3902] Tensile resistances (

[p3903] , taking ):

[p3904] Row 1 alone (

[p3905] ):

[p3906] Rows 2 and 3 alone (

[p3907] each):

[p3908] Group 1+2 (

[p3909] ): .

[p3910] Group 1+2+3 (

[p3911] ): .

[p3912] Group 2+3 (

[p3913] ): .

[p3914] 2.4 Web and Beam Compression

[p3915] Compression effective width: 

[p3916] , .

[p3917] Column web crushing resistance:

[p3919] Because the supplementary plate prevents out-of-plane web buckling, 

[p3920] .

[p3921] Beam flange compression resistance:

[p3924] 2.5 Component Minima and Row Forces

[p3925] Combining upstream component inputs with recalculated column web values:

[p3926] Row 1:

[p3927] Bolt tension: 

[p3928] .

[p3929] Column flange: 

[p3931] .

[p3932] End plate: 

[p3934] .

[p3935] Column web: 

[p3937] .

[p3938] Governing Row 1: 

[p3939] .

[p3940] Row 2:

[p3941] Bolt tension: 

[p3943] .

[p3944] Column flange: 

[p3946] .

[p3947] End plate: 

[p3949] .

[p3950] Beam web: 

[p3952] .

[p3953] Group 1+2 limit: Column flange group limit 

[p3954] .

[p3955] Governing Row 2: 

[p3956] .

[p3957] Row 3:

[p3958] Individual limit: 

[p3959] .

[p3960] Group 1+2+3 limit: Column flange group limit 

[p3961] .

[p3962] Group 2+3 limits:

[p3963] Column flange: 

[p3964] .

[p3965] End plate: 

[p3966] .

[p3967] Beam web: 

[p3968] .

[p3969] Governing Row 3: 

[p3970] .Total Tension Force Sum

[p3971] Check against compression and shear caps:

[p3972] Column web shear: 

[p3973] .

[p3974] Since 

[p3975] , the total tension is capped by web panel shear:

[p3976] Reduce Row 3:

[p3978] Final row forces:

[p3981] 2.6 Equilibrium and Joint Moment Resistance

[p3982] Lever arms measured to center of beam compression flange:

[p3983] Center of compression flange: 

[p3984] from bottom.

[p3985] Beam height 

[p3986] .

[p3987] Row 1 is 

[p3988] above top flange .

[p3989] Row 2 is 

[p3990] below Row 1 .

[p3991] Row 3 is 

[p3992] below Row 2 .

[p3993] Moment resistance contribution per row:

[p3997] Total Joint Design Moment Resistance:

[p3999] 2.7 Supplementary Plate Weld Detail and Conclusion

[p4000] Welds: Longitudinal perimeter infill welds (

[p4001] legs) and transverse welds are required to transmit shear force into the supplementary plate. Full engagement in tension and compression is verified.

[p4002] Governing Failure Mode: The moment capacity of the strengthened joint is governed by the supplemented column web panel shear resistance (

[p4003] ). The final calculated joint moment resistance is 

[p4005] Original batch context and references

[p4006] Original 24 cases

[p4007] Cases C001, C013, C014, C022, C024, C025, C026, C028, C029, C030, C031, C032, C033, C050, C051, C057, C059, C061, C062, C063, C075, C076, C078, C086

[p4008] Gemini_generation 24.docx

[p4009] Original 26 cases

[p4010] Cases C005, C007, C009, C011, C012, C015, C017, C019, C020, C027, C035, C038, C047, C048, C049, C052, C054, C058, C064, C065, C085, C088, C091, C094, C095, C096

[p4011] Gemini_generation 26.docx

[p4012] Eurocode-Based Structural Design Verifications (C005–C096)

[p4013] New 24 cases

[p4014] Cases C002, C040, C087, C089, C101, C102, C103, C104, C093, C105, C106, C016, C046, C066, C107, C097, C055, C008, C006, C080, C003, C090, C079, C108

[p4015] Gemini_generation 24 new.docx

[p4016] Structural Engineering Assessments (Eurocode Design Verifications)

[p4017] Connection cases

[p4018] Cases C039, C041, C110, C111, C112, C114, C115, C116, C117, C118, C119, C121, C122, C123, C124

[p4019] conncetion 15 generation.docx

[p4020] Structural Engineering Verification Reports for Connection Assessments


Table 1


01  C001 | 02  C005 | 03  C007 | 04  C009 | 05  C011

06  C012 | 07  C013 | 08  C014 | 09  C015 | 10  C017

11  C019 | 12  C020 | 13  C022 | 14  C024 | 15  C025

16  C026 | 17  C027 | 18  C028 | 19  C029 | 20  C030

21  C031 | 22  C032 | 23  C033 | 24  C035 | 25  C038

26  C047 | 27  C048 | 28  C049 | 29  C050 | 30  C051

31  C052 | 32  C054 | 33  C057 | 34  C058 | 35  C059

36  C061 | 37  C062 | 38  C063 | 39  C064 | 40  C065

41  C075 | 42  C076 | 43  C078 | 44  C085 | 45  C086

46  C088 | 47  C091 | 48  C094 | 49  C095 | 50  C096

51  C002 | 52  C003 | 53  C006 | 54  C008 | 55  C016

56  C040 | 57  C046 | 58  C055 | 59  C066 | 60  C079

61  C080 | 62  C087 | 63  C089 | 64  C090 | 65  C093

66  C097 | 67  C101 | 68  C102 | 69  C103 | 70  C104

71  C105 | 72  C106 | 73  C107 | 74  C108 | 75  C039

76  C041 | 77  C110 | 78  C111 | 79  C112 | 80  C114

81  C115 | 82  C116 | 83  C117 | 84  C118 | 85  C119

86  C121 | 87  C122 | 88  C123 | 89  C124 | 