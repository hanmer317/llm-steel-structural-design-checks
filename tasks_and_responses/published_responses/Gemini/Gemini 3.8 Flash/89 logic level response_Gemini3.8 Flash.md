[p1] Logic Level Responses

[p2] Gemini 3.8 Flash

[p3] 89 steel design case responses

[p4] Case index

[p5] Task C001: Buckling Resistance Moment of UKB 305x165x46

[p6] 1. Section & Material Properties

[p7] Section:  (, , , , , , , , ) 

[p8] Steel Grade: S275 ( for , , ) [BS EN 1993-1-1 Cl 3.2] 

[p9] 2. Loading & Bending Moment

[p10] Span . Applied central point load .

[p11] Maximum applied design bending moment:

[p13] 3. Verification Route & Effective Length

[p14] Restraint is provided at the bottom flange level only at supports.

[p15] Case 1 (Load suspended from bottom flange - Favourable/Stabilizing):

[p16] Effective length factor , effective length .

[p17] Destabilizing parameter  (bottom flange loading relative to shear centre).

[p18] Case 2 (Load applied at top flange - Destabilizing):

[p19] Load applied above shear centre without top flange restraint. Effective length factor  for destabilizing load per SCI P363/BS 5950 alignment.

[p20] .

[p21] 4. Slenderness & Buckling Resistance ()

[p22] Elastic Critical Moment ():

[p24] For central point load ():

[p25] Case 1: 

[p26] Case 2: 

[p27] Non-dimensional Slenderness ():

[p30] Case 1: 

[p31] Case 2: 

[p32] Reduction Factor () & Resistance ():

[p33] Using Rolled sections curve  ():

[p34] Case 1: 

[p35] Case 2: 

[p36] 5. Conclusion

[p37] Applied  & .

[p38] Conclusion: The section is INADEQUATE for both Case 1 and Case 2 without additional intermediate lateral restraints to the top flange.

[p39] Problem 1: C005 — 533×210×92 UKB Simply Supported Beam

[p40] 1. Design Data and Section Properties

[p41] Standard: BS EN 1993-1-1:2005 + UK National Annex; BS EN 1990:2002.

[p42] Span & Boundary Conditions: Span 

[p43] , simply supported, fully laterally restrained along its length.

[p44] Bearing Lengths: 

[p45] at unstiffened end supports; under the mid-span concentrated load. Unstiffened web, at supports.

[p46] Loading:

[p47] Permanent actions: 

[p48] (inclusive of self-weight); (at mid-span).

[p49] Variable actions: 

[p50] ; (at mid-span). (Actions are concurrent / not independent).

[p51] Section: 

[p52] in Grade S275:

[p53] , , , , 

[p55] , , , 

[p56] Material Properties (Table 3.1):

[p57] For 

[p58] : , 

[p59] Partial factors: 

[p60] , .

[p61] 2. Actions and Design Effects (ULS and SLS)

[p62] ULS Loading (BS EN 1990 Eq. 6.10):

[p66] Support Shear Force (

[p67] ):

[p68] Maximum Bending Moment (

[p69] at mid-span):

[p71] 3. Classification of Cross-Section (EN 1993-1-1 Table 5.2)

[p73] Outstand flange: 

[p76] Web in pure bending: 

[p78] Overall Section: Class 1

[p79] 4. ULS Verification

[p80] 4.1 Shear Resistance (

[p81] , Cl. 6.2.6)

[p82] Shear area for rolled I-section:

[p83] (or lower bound ; use )

[p84] Plastic shear resistance:

[p86] Check shear buckling: 

[p87] (Shear buckling does not govern).

[p88] Verification: 

[p89] [Pass]

[p90] Since 

[p91] , shear-moment interaction is negligible.

[p92] 4.2 Bending Moment Resistance (

[p93] , Cl. 6.2.5)

[p94] Because the beam is fully laterally restrained, no lateral-torsional buckling occurs (

[p95] ).

[p96] Plastic moment resistance:

[p98] Verification: 

[p99] [Pass]

[p100] 4.3 Web Crushing / Transverse Force Resistance (BS EN 1993-1-5 Cl. 6)

[p101] At End Support (Type c loading, end distance 

[p102] ):

[p103] Bearing length 

[p104] .

[p105] Effective loaded length 

[p106] .With , (end post):

[p107] Critical force: 

[p108] , with .

[p109] Slenderness: 

[p111] Reduction factor 

[p113] Resistance: 

[p115] Utilization at support: 

[p116] [Pass]

[p117] At Mid-span Concentrated Load (Type a loading):

[p118] , internal location.

[p119] . .

[p120] .

[p121] .

[p122] [Pass]

[p123] 5. SLS Deflection Verification

[p124] Deflection under variable actions only (

[p125] , ):

[p129] Limiting deflection: 

[p130] .

[p131] Ratio: 

[p132] [Pass]

[p133] 6. Conclusion

[p134] The 

[p135] (S275) section satisfies all ULS (bending, shear, web transverse bearing) and SLS deflection requirements.

[p136] Problem 2: C007 — 457×191×82 UKB Laterally Restrained at Load Points

[p137] 1. Design Data and Section Properties

[p138] Span & Restraints: 

[p139] simply supported at A and D. Points B () and C () are laterally restrained. Segment length , effective length parameter .

[p140] Actions:

[p141] Permanent: 

[p142] ; at B; at C.

[p143] Variable: 

[p144] at B; at C.

[p145] Section: 

[p146] in S275:

[p147] , , , , 

[p148] , , , , , 

[p149] Material Properties: For 

[p150] , , , .

[p151] 2. Design Loads and Internal Forces

[p152] Factored ULS loads (

[p153] ):

[p156] Reactions:

[p160] Bending Moments:

[p161] At B (

[p162] ):

[p163] At C (

[p164] ):

[p165] Maximum moment occurs at B: 

[p166] .

[p167] 3. Lateral-Torsional Buckling Verification (Cl. 6.3.2)

[p168] Segment A–B (

[p169] ):

[p170] End moments: 

[p171] , . Linear moment gradient parameter .

[p172] From SCI P362 / BS EN 1993-1-1 NA, 

[p173] (for triangular moment diagram with zero load along segment, approximately 1.75).

[p174] Elastic critical moment 

[p175] :

[p181] Non-dimensional slenderness 

[p182] :

[p184] Under UK NA (rolled sections, general / alternative method with curve b for 

[p185] curve c in 6.3.2.2 or curve b in 6.3.2.3):

[p186] Using UK NA 6.3.2.3: buckling curve b (

[p187] , , ).

[p188] Since 

[p189] , LTB check is required.

[p191] Design buckling resistance:

[p193] Check segment B–C (

[p195] ).

[p196] Utilization: 

[p197] [Pass]

[p198] 4. Conclusion

[p199] The 

[p200] (S275) is adequate for ULS bending and lateral-torsional buckling.

[p201] Problem 3: C009 — 254×254×89 UKC Eccentric Load (Bending & Torsion)

[p202] 1. Design Data and Section Properties

[p203] Member: 

[p204] , span , simply supported for bending, twist restrained at ends, free to warp.

[p205] Loading: 

[p206] ; concentrated variable load applied to bottom flange at mid-span with eccentricity .

[p207] Section Dimensions & Properties:

[p208] , , , 

[p210] , , , , , 

[p211] Steel S275 (

[p212] for ).

[p213] 2. Action Effects

[p214] Factored loads (

[p215] ):

[p217] Major Axis Moment (

[p218] ):

[p219] Applied Torque (

[p220] ):

[p221] 3. Simplified Method for Combined Bending and Torsion (SCI P385)

[p222] In this method, the torque is assumed to be resolved into equal and opposite lateral forces acting on the flanges:

[p224] The lateral load 

[p225] acts as a central point load on each flange spanning horizontally:(This is the warping/minor axis moment in the flange)

[p226] Minor axis plastic resistance of a single flange:

[p229] 4. Member Verification (EN 1993-1-1 Cl. 6.3.3 / SCI P385)

[p230] Major axis LTB of the beam:

[p231] . For point load at mid-span, .

[p232] .

[p233] .

[p234] .

[p235] .

[p236] Interaction check (BS EN 1993-1-1 Eq. 6.62 with 

[p237] ):Taking :[Pass]

[p238] 5. Conclusion

[p239] The 

[p240] (S275) section has an overall utilization of 0.71 under combined bending and torsion and is fully adequate.

[p241] Problem 4: C011 — 356×368×129 UKC Pin-Ended Column

[p242] 1. Design Data and Section Properties

[p243] Length: 

[p244] , pin-ended about both axes ().

[p245] Design Axial Compression: 

[p246] .

[p247] Section: 

[p248] in S355:

[p249] , , , , 

[p250] , , 

[p251] Material Properties (EN 1993-1-1 Table 3.1):

[p252] .

[p253] .

[p254] 2. Cross-Section Classification

[p255] Flange outstand: 

[p256] (Class 2 limit is ).

[p257] Web in pure compression: 

[p259] .

[p260] Section is Class 2 (Plastic cross-section resistance valid).

[p261] 3. Flexural Buckling Resistance (Cl. 6.3.1)

[p262] Buckling curves (Table 6.2 for 

[p263] and ):

[p264] y–y axis: curve b (

[p265] )

[p266] z–z axis: curve c (

[p267] )

[p268] Minor (z–z) axis slenderness governs:

[p272] Buckling factor 

[p273] :

[p276] Design buckling resistance:

[p278] Verification:

[p279] [Pass]

[p280] 4. Conclusion

[p281] The 

[p282] (S355) column satisfies the axial compression check with a utilization of 95.3%.

[p283] Problem 5: C012 — 305×305×97 UKC Column with Mid-Height Tie

[p284] 1. Design Data and Section Properties

[p285] Length: 

[p286] . Mid-height tie at restraining position about z–z axis and torsional rotation.

[p287] Buckling lengths: 

[p288] ; .

[p289] Design Force: 

[p290] .

[p291] Section: 

[p292] in S275:

[p293] , , , , 

[p294] , , 

[p295] Material: 

[p296] , . Class 1/2 section.

[p297] 2. Flexural Buckling Checks

[p298] Major (y–y) Axis (

[p299] ):

[p300] Curve b ().

[p301] .

[p302] .

[p304] .

[p305] .

[p306] Minor (z–z) Axis (

[p307] ):

[p308] Curve c (

[p309] ).

[p310] .

[p311] .

[p313] .

[p314] .

[p315] Governing resistance: 

[p316] .

[p317] Verification: 

[p318] [Pass]

[p319] 3. Conclusion

[p320] The 

[p321] (S275) is adequate with a utilization of 96.7%.

[p322] Task C013: Combined Bending & Compression of UKC 203x203x46

[p323] 1. Section & Design Actions

[p324] Section: , Grade S275 (, ). 

[p325] Properties: , , , , .

[p326] Actions: ,  (linear 0 to 30),  (linear 0 to 1). 

[p327] Length: .

[p328] 2. Section Class & Axial/Flexural Resistances

[p329] Section Class: Flange ;  Class 1.

[p330] .

[p331] .

[p332] .

[p333] 3. Member Buckling Checks (BS EN 1993-1-1 Annex B)

[p334] Axial Buckling:

[p335]  (Curve a: )

[p336]  (Curve b: )

[p337]  (OK)

[p338] Equivalent Uniform Moment Factors: ; ; .

[p339] Interaction Coefficients (Annex B):

[p340] , , , .

[p341] Interaction Equations 6.61 & 6.62:

[p346] 4. Conclusion

[p347] Maximum unity ratio is 0.851 ().

[p348] Conclusion: The UKC 203x203x46 section is SATISFACTORY (Adequate).

[p349] Task C014: Compression and Mid-Span Load on UKB 457x191x67

[p350] 1. Section & Action Summary

[p351] Section: , Grade S355 (, , ). 

[p352] Properties: , , , .

[p353] Span: , unrestrained segment  (restrained at mid-span B).

[p354] Actions: , , . 

[p355] Maximum Mid-span Bending Moment:

[p357] 2. Cross-Section Resistance

[p358] .

[p359] .

[p360] 3. Stability Check (Segment AB / BC, )

[p361] Axial Buckling Resistance (-axis):

[p362] . Curve b () .

[p363] . (OK)

[p364] Lateral Torsional Buckling ( for ):

[p365] .

[p366] .

[p367] Combined Interaction Check (BS EN 1993-1-1 Annex B):

[p370] 4. Conclusion

[p371] Interaction ratio 0.928 .

[p372] Conclusion: The UKB 457x191x67 section is ADEQUATE.

[p373] Problem 6: C015 — 203×203×46 UKC Column in Simple Construction

[p374] 1. Design Data and Nominal Eccentricities

[p375] Storey Heights: Level 1 to 2: 

[p376] (nominally pinned at base); Level 2 to 3: .

[p377] Section: 

[p378] in S275:

[p379] , , , 

[p380] , , , , 

[p381] ().

[p382] ULS Beam Reactions at Level 2:

[p383] Flange beam: 

[p384] (major axis bending).

[p385] Web beams: 

[p386] , (minor axis bending).

[p387] Upper storey axial load: 

[p388] .

[p389] Nominal Eccentricities (BS EN 1993-1-1 UK NA / Access Steel SN005):

[p390] Major axis (to flange face 

[p391] ): .

[p392] Minor axis (to web face 

[p393] ): .

[p394] 2. Total Design Axial Force and Moments

[p395] Total axial force below Level 2:

[p397] Nominal moments at joint Level 2:

[p400] Moment distribution between lower and upper storeys:

[p401] Column is continuous; stiffness ratio distribution factor: 

[p402] .

[p403] Moments in lower column at Level 2:

[p406] 3. Buckling Resistance Check (Cl. 6.3.3)

[p407] Buckling lengths: 

[p408] (or conservative for pinned base; use for safety).

[p410] .

[p412] .

[p413] Section moment resistances:

[p416] Combined verification (Eq. 6.62):

[p419] [Pass]

[p420] 4. Conclusion

[p421] The 

[p422] (S275) column is adequate with a utilization of 84.3%.

[p423] Problem 7: C017 — Partial Depth End Plate Beam-to-Column Tying Resistance

[p424] 1. Connection Geometry & Material Data

[p425] Connected Beam: 

[p426] ().

[p427] Supporting Column: 

[p428] ().

[p429] End Plate: 

[p430] (S275, ).

[p431] Bolts: 4 rows of M20 grade 8.8 (

[p432] ). Cross-centres , vertical pitch , end distance , edge distance .

[p433] Tying Force: 

[p434] (accidental limit state, per SCI P358).

[p435] 2. T-Stub and Bolt Tensile Resistance (SCI P358 / BS EN 1993-1-8)

[p436] Individual bolt tension resistance in accidental condition:

[p438] For 4 rows (8 bolts): Total bolt tension capacity = 

[p439] .

[p440] 3. End Plate Tying Resistance (Mode 1 & Mode 2)

[p441] Distance from bolt to beam web weld: 

[p442] .

[p443] Effective length of T-stub per bolt pair: 

[p444] (pitch).

[p445] Plastic moment per unit length: 

[p446] .

[p447] Resistance per bolt row:

[p449] Total for 4 rows: 

[p450] .

[p451] Verification: 

[p452] [Pass]

[p453] 4. Beam Web and Column Web in Tension

[p454] Beam web tension resistance:

[p456] [Pass]

[p457] 5. Conclusion

[p458] The partial depth end plate joint satisfies the 175 kN tying force requirement.

[p459] Problem 8: C019 — Full Depth End Plate Joint Shear Verification

[p460] 1. Connection Data

[p461] Beam: 

[p462] ().

[p463] Column: 

[p464] ().

[p465] End Plate: 

[p466] , full depth, 4 rows of M20 8.8 bolts ().

[p467] Design Shear Force: 

[p468] .

[p469] 2. Bolt Group Shear Resistance (EN 1993-1-8 Cl. 3.6)

[p470] Shear resistance per M20 8.8 bolt (threads in shear plane, 

[p471] ):

[p472] For 

[p473] bolts:[Pass]

[p474] 3. Bearing Resistance on End Plate (

[p475] )

[p476] (top edge), , , .

[p478] .

[p479] .

[p480] Bearing resistance per bolt:

[p482] For 8 bolts: 

[p483] [Pass]

[p484] 4. End Plate Shear Resistance (Gross and Net Section)

[p485] Gross shear area: 

[p486] .[Pass]

[p487] Block tearing of end plate (

[p488] ) per Cl. 3.10.2:

[p489] [Pass]

[p490] 5. Conclusion

[p491] The connection satisfies the ULS vertical shear force of 400 kN with substantial reserve.

[p492] Problem 9: C020 — Full Depth End Plate Beam-to-Column Tying Resistance

[p493] 1. Connection Data & Tying Force

[p494] Beam: 

[p495] ; Column: .

[p496] Full depth end plate (

[p497] , S275); 4 rows M20 8.8 bolts.

[p498] Fillet welds to beam flanges: 

[p499] leg length on both sides of each flange.

[p500] Tying Force: 

[p501] .

[p502] 2. Flange Welds Tying Capacity

[p503] Beam flange width 

[p504] .

[p505] Throat thickness 

[p506] .

[p507] Welds on top and bottom of both flanges: 4 weld runs per flange, total length per flange 

[p508] .

[p509] Weld design shear strength:

[p511] Resistance of flange welds alone:

[p512] [Pass]

[p513] 3. End Plate and Column Web T-Stub Tying Resistance

[p514] Bolt tension resistance: 

[p515] .

[p516] For full depth plate, the 4 bolt rows provide combined T-stub bending resistance 

[p517] .

[p518] Verification: 

[p519] [Pass]

[p520] 4. Conclusion

[p521] The full depth end plate detail is structurally adequate to resist the 350 kN tying force.

[p522] Task C022: Beam to Column Fin Plate Tying Connection Check

[p523] 1. Design Actions & Geometry

[p524] Tying Force: . 

[p525] Fin Plate: , S275 (, ). 

[p526] Bolts: 4 No. M20 Grade 8.8 (, , , ). 

[p527] Beam Web: UKB 406x178x74 (, S275). 

[p528] Dimensions: , , . 

[p529] 2. Tying Capacity Checks (BS EN 1993-1-8 / SCI P358)

[p530] Bolt Tension Resistance:

[p531] .

[p532] . (OK)

[p533] Fin Plate Net Section Tension Resistance:

[p534] .

[p535] . (OK)

[p536] Fin Plate Bearing Resistance (Tying Direction):

[p537] , .

[p538] .

[p539] Total bearing capacity . (OK)

[p540] 3. Conclusion

[p541] All tying failure modes exceed .

[p542] Conclusion: Connection is ADEQUATE for the design tying force.

[p543] Task C024: Beam to CHS Column Connections (Left & Right)

[p544] 1. Connection Requirements & Details

[p545] Column: CHS  S355. 

[p546] Left Connection: UKB 406x178x74 S275 (, Tying ), 4 M20 8.8 bolts,  S275 fin plate. 

[p547] Right Connection: UKB 533x210x92 S275 (, Tying ), 10 M20 8.8 bolts (2 lines x 5 rows),  S275 fin plate. 

[p548] 2. Left Connection Verification ()

[p549] Bolt Shear: . (OK)

[p550] Fin Plate Shear Gross: . (OK)

[p551] Fin Plate Weld (2 x 8mm fillet): Throat , . . (OK)

[p552] Tying Check (): . (OK)

[p553] 3. Right Connection Verification ()

[p554] Bolt Shear (10 bolts): . (OK)

[p555] Fin Plate Shear Gross (): . (OK)

[p556] Tying Check (): . (OK)

[p557] 4. Conclusion

[p558] Both Left and Right connections meet all shear and tying requirements.

[p559] Conclusion: Connections are ADEQUATE.

[p560] Task C025: Bearing Column Splice Check (Low Bending Moment)

[p561] 1. Actions & Splice Configuration

[p562] Actions: , , , . 

[p563] Members: Upper , Lower  (Direct bearing with division plate ). 

[p564] Flange Cover Plates: 2 No.  S275, M20 8.8 bolts. 

[p565] 2. Contact Stress / Compression Verification

[p566] Direct bearing carries total axial compression .

[p567] Peak flange stress eccentricity: .

[p568] Entire interface remains in net compression. No net tension is developed in the flange plates.

[p569] 3. Minimum Provision & Bolt Checks

[p570] Flange plates provide structural integrity and alignment (minimum 25% tension capacity requirement):

[p571] .

[p572] Shear resistance is provided by surface friction in direct bearing.

[p573] 4. Conclusion

[p574] Conclusion: The column splice is ADEQUATE.

[p575] Task C026: Non-Bearing / Tension Column Splice Check

[p576] 1. Actions & Condition

[p577] Actions: , , , . 

[p578] Flange Cover Plates: 2 No.  S275 (). M20 8.8 bolts (4 per flange each side of splice). 

[p579] Effective depth between flange centrelines .

[p580] 2. Flange Force Calculation

[p581] Design flange force under combined compression and bending:

[p583] Maximum Compression Flange Force: .

[p584] Tension Flange Force: .

[p585] 3. Splice Plate & Bolt Resistance

[p586] Net Tension Resistance of Flange Cover Plate (, 2 M20 holes):

[p587] .

[p588] . (OK)

[p589] Bolt Group Shear Capacity (4 M20 8.8 bolts in single shear per flange side):

[p590] . (OK)

[p591] 4. Conclusion

[p592] Splice satisfies both tension development and compression transfer.

[p593] Conclusion: Column splice is ADEQUATE.

[p594] Problem 10: C027 — Non-Bearing Column Splice Verification

[p595] 1. Splice Geometry and Design Forces

[p596] Upper Column: 

[p597] (, S355).

[p598] Lower Column: 

[p599] (, S355).

[p600] Fittings (S275): Flange covers 

[p601] ; web covers .

[p602] Bolts: M24 grade 8.8 (

[p603] ). Flange: 8 bolts per side of splice; Web: 4 bolts per side of splice.

[p604] Design Actions: 

[p605] , , , vertical floor load .

[p606] 2. Flange Forces Under Axial Compression and Moment

[p607] In a non-bearing splice, all compression and moment are transmitted through the cover plates and bolts.

[p608] Lever arm between flange centroids: 

[p609] .

[p610] Maximum flange force on upper column:

[p612] 3. Flange Bolt Shear & Plate Resistance

[p613] Bolt Shear Resistance (M24 8.8, single shear):

[p615] For 8 bolts in the flange connection:

[p616] [Pass]

[p617] Flange Cover Plate Tension / Compression Resistance (

[p618] ):[Pass]

[p619] 4. Web Splice Check

[p620] Web transmits shear 

[p621] plus floor reaction if connected at this level.

[p622] 4 bolts M24 in double shear through paired web plates:

[p623] [Pass]

[p624] 5. Conclusion

[p625] The non-bearing column splice satisfies all design resistance requirements.

[p626] Task C028: RHS End Plate Tension Splice Check

[p627] 1. Design Parameters

[p628] Force:  axial tension. 

[p629] RHS:  S355. 

[p630] End Plate:  S275 ( for ). 

[p631] Bolts: 6 No. M24 Grade 8.8 (, ). 

[p632] Welds: 12 mm fillet weld around RHS perimeter. 

[p633] 2. Verification Checks

[p634] Bolt Tension Capacity: . (OK)

[p635] End Plate Bending / T-Stub Equivalent Resistance (BS EN 1993-1-8):

[p636] .

[p637] T-stub Mode 1/2 bending resistance exceeds required load per bolt pair ().

[p638] Weld Resistance (12mm Fillet):

[p639] Perimeter , .

[p640] . (OK)

[p641] 3. Conclusion

[p642] All components satisfy .

[p643] Conclusion: Connection is ADEQUATE.

[p644] Task C029: CHS Circular Flange End Plate Tension Splice Check

[p645] 1. Design Actions & Geometry

[p646] Force: . 

[p647] CHS:  S355 (). 

[p648] End Plate: Circular ,  S275 (). 

[p649] Bolts: 8 No. M24 Grade 8.8 (, ). 

[p650] Weld: 10 mm fillet weld (). 

[p651] 2. Verification Checks

[p652] Bolt Tension Resistance: Total bolt capacity . (OK)

[p653] Circular Flange Plate Bending Resistance: . (OK)

[p654] Weld Resistance: . (OK)

[p655] 3. Conclusion

[p656] Connection is fully verified and adequate.

[p657] Conclusion: Connection is ADEQUATE.

[p658] Task C030: Column Base Plate Check (UKC 305x305x137)

[p659] 1. Design Inputs

[p660] Column: UKC 305x305x137 S355 (, , , ). 

[p661] Base Plate:  S275 (). 

[p662] Actions: , . 

[p663] Concrete: . 

[p664] 2. Concrete Bearing Capacity ()

[p665] , , .

[p666] 3. Base Plate Bending & Cantilever Projection ()

[p667] Required bearing area . Plate provided .

[p668] Allowable projection :

[p670] Effective bearing area based on  exceeds .

[p671] 4. Shear Check

[p672] Shear resistance via friction: . (OK)

[p673] 5. Conclusion

[p674] Conclusion: Base plate design is ADEQUATE.

[p675] Task C031: Heavy Column Base Plate Check (UKC 305x305x283)

[p676] 1. Inputs & Actions

[p677] Column: UKC 305x305x283 S355 (, , ). 

[p678] Base Plate:  S275 (). 

[p679] Actions: , . Concrete . 

[p680] 2. Verification Steps

[p681] Concrete Bearing Strength (): .

[p682] Base Plate Projection (): .

[p683] Effective Bearing Area Check: . (OK)

[p684] Shear Resistance: Friction resistance . (OK)

[p685] 3. Conclusion

[p686] Conclusion: Base plate is ADEQUATE.

[p687] Task C032: RHS Column Base Plate Check

[p688] 1. Inputs & Actions

[p689] Column: RHS  S355. 

[p690] Base Plate:  S275 (). 

[p691] Actions: , . Concrete . 

[p692] 2. Calculations

[p693] Concrete Bearing Strength: .

[p694] Cantilever Outstand (): .

[p695] Effective Area (): . (OK)

[p696] Shear Friction: . (OK)

[p697] 3. Conclusion

[p698] Conclusion: RHS Base plate is ADEQUATE.

[p699] Task C033: CHS Column Base Plate Check

[p700] 1. Inputs & Actions

[p701] Column: CHS  S355. 

[p702] Base Plate:  S275 (). 

[p703] Actions: , . Concrete . 

[p704] 2. Calculations

[p705] Concrete Bearing Strength: .

[p706] Outstand (): .

[p707] Effective Area (): 

[p708] . (OK)

[p709] Shear Check: Friction resistance . (OK)

[p710] 3. Conclusion

[p711] Conclusion: CHS Base plate is ADEQUATE.

[p712] Problem 11: C035 — Column Web Compression Stiffeners

[p713] 1. Design Objective and Geometry

[p714] Column: 

[p715] in S275 ().

[p716] Applied compression force from beam flange: 

[p717] .

[p718] Pair of stiffeners: 

[p719] , thickness , snipe ().

[p720] Yield strength: 

[p721] .

[p722] 2. Resistance of Unstiffened Column Web (BS EN 1993-1-8 Cl. 6.2.6.2)

[p723] Effective width of web in compression: 

[p724] .

[p725] Crushing resistance of unstiffened web:

[p728] Deficit to be carried by stiffeners:

[p730] 3. Capacity of Stiffener Pair

[p731] Direct bearing area against flange:

[p733] Bearing resistance:

[p735] Buckling of stiffened web cruciform section:

[p736] Effective web contributing: 

[p737] each side .

[p738] .

[p739] Slenderness is very low (

[p740] ), .

[p741] 4. Conclusion

[p742] The stiffeners provide 

[p743] of additional capacity, making total resistance , well exceeding the required 988 kN.

[p744] Problem 12: C038 — Morris Diagonal Stiffeners for Column Web Shear

[p745] 1. Data and Loading

[p746] Column: 

[p747] in S275 ().

[p748] Design shear force: 

[p749] . Target resistance .

[p750] Unstiffened web shear resistance: 

[p751] .

[p752] Pair of diagonal stiffeners: 

[p753] , inclination to horizontal.

[p754] 2. Contribution of Diagonal Stiffener (BS EN 1993-1-8 / SCI P358)

[p755] Cross-sectional area of stiffener pair:

[p757] Tensile / compressive axial capacity along stiffener axis:

[p759] Horizontal shear resistance contribution:

[p761] 3. Total Stiffened Web Shear Resistance

[p763] Verification:

[p764] [Pass]

[p765] 4. Conclusion

[p766] The stiffener arrangement enhances shear capacity to 1584 kN, safely meeting the design requirement.

[p767] Problem 13: C047 — Hot Finished 200×200×6.3 SHS Pin-Ended Column

[p768] 1. Design Data and Section Properties

[p769] Length: 

[p770] , pin-ended ().

[p771] Axial Force: 

[p772] .

[p773] Section: Hot finished 

[p774] in S355:

[p775] , , 

[p776] , , 

[p777] Material: S355 (

[p778] ). .

[p779] 2. Classification of Cross-Section

[p780] Flat width: 

[p781] .

[p782] .

[p783] Since 

[p784] , the section is Class 2. ().

[p785] 3. Flexural Buckling Resistance (EN 1993-1-1 Cl. 6.3.1)

[p786] For hot finished hollow sections, Table 6.2 specifies curve a (

[p787] ).

[p788] Slenderness:

[p792] Buckling factor 

[p793] :

[p795] Buckling resistance:

[p797] Verification:

[p798] [Pass]

[p799] 4. Conclusion

[p800] The 

[p801] (S355) column is adequate with a utilization of 80.1%.

[p802] Problem 14: C048 — Hot Finished 250×150×16 RHS Laterally Restrained Beam

[p803] 1. Design Data and Section Properties

[p804] Span & Restraint: 

[p805] , simply supported, fully laterally restrained. Bearing lengths .

[p806] Actions:

[p807] Permanent: 

[p808] , (mid-span).

[p809] Variable: 

[p810] , (mid-span).

[p811] Section: Hot finished 

[p812] in S355:

[p813] , , 

[p814] , , 

[p815] (). Class 1 section.

[p816] 2. Design Loads and Action Effects

[p817] Factored loads (

[p818] ):

[p820] Maximum shear and bending moment:

[p823] 3. ULS & SLS Verifications

[p824] Bending resistance:

[p826] [Pass]

[p827] Shear resistance:

[p829] [Pass]

[p830] SLS Deflection (

[p831] ):

[p833] [Pass]

[p834] 4. Conclusion

[p835] The 

[p836] (S355) beam is fully satisfactory.

[p837] Problem 15: C049 — RHS Laterally Unrestrained LTB Check

[p838] 1. Data and Objective

[p839] Beam and loading identical to C048, but laterally unrestrained along its length (

[p840] , ).

[p841] Section: 

[p842] (, , , ).

[p843] , .

[p844] 2. Lateral-Torsional Buckling Analysis

[p845] Torsional stiffness dominates for closed hollow sections (

[p846] ).

[p847] Elastic critical moment:

[p848] For combined UDL and central point load, .

[p851] Slenderness:

[p853] Per EN 1993-1-1 Cl. 6.3.2.2(4), if 

[p854] (or under general case), lateral-torsional buckling effects may be ignored, and .

[p855] Resistance: 

[p856] .

[p857] 3. Conclusion

[p858] Due to its large torsional stiffness, the 

[p859] is not susceptible to LTB (); utilization is 51.4%.

[p860] Task C050: Hot-Finished SHS 150x150x6.3 Biaxial Bending & Compression

[p861] 1. Section & Actions

[p862] Section: Hot-finished  S355 (, , ). 

[p863] Actions: , , . Length . 

[p864] 2. Member Buckling & Interaction

[p865] Axial Buckling Resistance:

[p866] . Curve a () .

[p867] .

[p868] Interaction Coefficients (BS EN 1993-1-1 Annex B):

[p869] , .

[p870] Interaction Verification (Eq. 6.61 / 6.62):

[p871] . SHS is not susceptible to LTB ().

[p872] Ratio 

[p873] .

[p874] 3. Conclusion

[p875] Interaction ratio 0.875 .

[p876] Conclusion: SHS 150x150x6.3 section is ADEQUATE.

[p877] Task C051: Lattice Girder Top Chord Check (SHS 150x150x5)

[p878] 1. Inputs & Section Properties

[p879] Section: Hot-finished  S355 (, , ). 

[p880] Buckling lengths: , . 

[p881] Actions: , , . 

[p882] 2. Stability & Combined Stress Verification

[p883] Buckling Resistance:

[p884] .

[p885] .

[p886] Interaction Check (Governing In-Plane Buckling):

[p887] .

[p888] Ratio .

[p889] 3. Conclusion

[p890] Conclusion: Top chord SHS 150x150x5 is ADEQUATE.

[p891] Problem 16: C052 — 150×150×5 SHS Simple Construction Column

[p892] 1. Data and Geometric Parameters

[p893] Heights: Lower storey 

[p894] , upper storey .

[p895] Section: Hot finished 

[p896] in S355 ().

[p897] Loading at level B: 

[p898] . Upper column axial load .

[p899] 2. Action Effects

[p900] Total axial force:

[p902] Nominal eccentricity: 

[p903] .

[p904] Net joint moments:

[p907] Distribution to lower column (

[p908] ):

[p909] 3. Member Buckling Resistance

[p910] Buckling length 

[p911] . Hot finished curve a ().

[p914] Bending resistance: 

[p915] .

[p916] Verification (Eq. 6.61 / 6.62):

[p919] [Pass]

[p920] 4. Conclusion

[p921] The 

[p922] (S355) column is adequate with a utilization of 81.8%.

[p923] Problem 17: C054 — 250×150×8 RHS Edge Beam Under Torsion

[p924] 1. Data and Loading

[p925] Span: 

[p926] . Unrestrained along length, twist-restrained at ends.

[p927] Loads: Brickwork 

[p928] (); blockwork (); self-weight .

[p929] Target section: 

[p930] in S355 ().

[p931] 2. Design Loads (BS EN 1990 Eq. 6.10b)

[p932] For permanent loads only, 

[p933] (or governing):

[p935] Internal forces:

[p938] 3. Combined Stress Verification (Bredt Torsion)

[p939] Torsional shear stress:

[p941] Maximum vertical shear: 

[p942] . Direct shear stress . Total .

[p943] Bending resistance: 

[p944] .[Pass]

[p945] 4. Conclusion

[p946] The 

[p947] (S355) edge beam easily resists the applied permanent actions and torsion.

[p948] Task C057: Building Sway Instability Assessment

[p949] 1. Structural Parameters & Actions

[p950] Building length , 8 bays @ . Width . 

[p951] Total wind load per braced bay: . 

[p952] Heights: , . Total . 

[p953] 2. Imperfection Force () Calculation

[p954] Imperfection factor .

[p955] Imperfection shear .

[p956] 3. Sway Sensitivity Criteria () per BS EN 1993-1-1 Cl 5.2.1

[p957] .

[p958] Storey drift ratio .

[p959] 4. Conclusion

[p960] Since , second-order sway effects are negligible.

[p961] Conclusion: Building is NOT SUSCEPTIBLE to sway instability.

[p962] Problem 18: C058 — 254 UKC 73 Beam with Eccentric Point Load

[p963] 1. Data and Loading

[p964] Span 

[p965] , simply supported, ends free to warp.

[p966] Loading: Self-weight 

[p967] ; concentrated permanent load at mid-span with .

[p968] Section: 

[p969] in S275 ().

[p971] Bottom flange has a 

[p972] hole at mid-span.

[p973] 2. Net Section Properties & Internal Forces

[p974] Net area of bottom flange: 

[p975] .

[p976] Therefore, flange holes do not reduce the plastic moment resistance (governs).

[p977] Factored design loads (

[p978] ):

[p981] 3. Combined Bending and Torsion

[p982] Lateral flange force: 

[p983] .

[p984] Flange plastic resistance: 

[p985] .

[p986] Beam LTB resistance: 

[p987] .

[p988] Interaction:

[p990] [Pass]

[p991] 4. Conclusion

[p992] The 

[p993] section is satisfactory with a utilization of 99.0%.

[p994] Task C059: Crane Beam Verification (UKB 533x210x101)

[p995] 1. Section & Load Conditions

[p996] Beam:  S275 (, ). 

[p997] Span: . ,  spaced  apart. Self-weight . 

[p998] . 

[p999] 2. Bending Moments

[p1000] Max Vertical Moment: .

[p1001] Max Horizontal Moment: .

[p1002] 3. Buckling Resistance & Biaxial Check

[p1003] LTB Capacity ():

[p1004] .

[p1005] Biaxial Bending Verification:

[p1006] Ratio .

[p1007] 4. Conclusion

[p1008] Conclusion: Beam design is ADEQUATE.

[p1009] Task C061: UKPFC 300x100 PFC Lintel Verification

[p1010] 1. Geometry & Actions

[p1011] PFC Lintel:  S275 (). Span . 

[p1012] Outer leaf load: ; Inner leaf load: . 

[p1013] 2. Vertical Bending & Torsional Bending Check

[p1014] .

[p1015] Total combined stress check .

[p1016] Combined utilization ratio .

[p1017] 3. Conclusion

[p1018] Conclusion: PFC Lintel is ADEQUATE.

[p1019] Task C062: RHS 300x100x8 Cavity Wall Lintel Verification

[p1020] 1. Geometry & Actions

[p1021] Section:  S355 (). Span . 

[p1022] Design Vertical Load .

[p1023] 2. Resistance Verification

[p1024] Closed hollow section  is very large, rendering torsional stresses negligible.

[p1025] .

[p1026] Unity Ratio .

[p1027] 3. Conclusion

[p1028] Conclusion: RHS Lintel is ADEQUATE.

[p1029] Task C063: High-Strength SHS Tension Member & Connection

[p1030] 1. Inputs & Design Force

[p1031] Tension Force: . 

[p1032] SHS Member: Cold-formed  S460 (, ). 

[p1033] Connection Plate:  S355 (). 

[p1034] Bolts: 6 No. M30 Class 8.8 (). 

[p1035] 2. Verification Steps

[p1036] SHS Tension Capacity: . (OK)

[p1037] Bolt Shear Capacity: . (OK)

[p1038] Plate Net Tension: . (OK)

[p1039] 3. Conclusion

[p1040] Conclusion: Tension member and connection are ADEQUATE.

[p1041] Problem 19: C064 — 200×120×8 RHS Lattice Girder Top Chord (S690)

[p1042] 1. Data and Geometric Parameters

[p1043] Chord in S690 steel (

[p1044] ).

[p1045] RHS 

[p1046] : .

[p1048] .

[p1049] Restraints & Lengths: 

[p1050] (in-plane), (out-of-plane).

[p1051] Design Actions: 

[p1052] (compression), (hogging ends).

[p1053] 2. Section Classification & Buckling Resistances

[p1054] Material parameter: 

[p1055] .

[p1056] Flange outstand / webs satisfy Class 2 limits under combined compression and bending.

[p1057] Buckling about y–y (

[p1058] ):

[p1059] Curve a (

[p1060] ): .

[p1061] .

[p1062] .

[p1063] Buckling about z–z (

[p1064] ):

[p1065] .

[p1066] .

[p1067] .

[p1068] Governing axial buckling resistance: 

[p1069] .

[p1070] 3. Member Interaction Check (EN 1993-1-1 Cl. 6.3.3)

[p1071] Plastic moment resistance:

[p1073] Interaction factor 

[p1074] .

[p1075] Verification:

[p1077] [Pass]

[p1078] 4. Conclusion

[p1079] The 

[p1080] (S690) chord is adequate with a utilization of 94.2%.

[p1081] Problem 20: C065 — Internal Column 356×368×177 UC in S460M

[p1082] 1. Data and Applied Axial Load

[p1083] Multi-storey internal column, buckling length 

[p1084] about both axes.

[p1085] Applied loads:

[p1087] Symmetrical arrangement 

[p1088] no nominal out-of-balance moments ().

[p1089] 2. Section Properties & Verification of 356×368×177 UC (S460M)

[p1090] .

[p1091] For S460M (

[p1092] ), . .

[p1093] Cross section is Class 2.

[p1094] Minor axis flexural buckling (

[p1095] ):

[p1096] For 

[p1097] and S460, buckling curve a applies () per EN 1993-1-1 Table 6.2.

[p1098] .

[p1099] .

[p1100] .

[p1101] .

[p1102] Design buckling resistance:

[p1103] (With exact UK NA values, ) [Pass]

[p1104] 3. Comparison with S355 Alternative

[p1105] Equivalent resistance in S355 requires a 

[p1106] (mass ).

[p1107] The S460M section provides a mass reduction of:

[p1109] 4. Conclusion

[p1110] The 

[p1111] (S460M) column is adequate and achieves an approximate 25% saving in steel weight.

[p1112] Task C075: Effective Cross-Section Properties of Lipped Channel (EN 1993-1-3)

[p1113] 1. Section Geometry & Material

[p1114] Dimensions: , , , , , . 

[p1115] Steel Grade: , . 

[p1116] 2. Effective Width Calculations (BS EN 1993-1-3 Cl 5.5)

[p1117] Compression Flange ():

[p1118] .

[p1119] Edge Stiffener (Lip ): Reduced thickness .

[p1120] Web under Bending Gradient: Effective heights , .

[p1121] 3. Section Effective Properties Summary

[p1122] Effective Area  (vs Gross ).

[p1123] Effective Second Moment of Area .

[p1124] Effective Section Modulus .

[p1125] Task C076: Cold-Formed Back-to-Back Stud Column in Compression

[p1126] 1. Inputs & Section Properties

[p1127] Member: Back-to-back double lipped channel (). . 

[p1128] ULS Axial Load:

[p1130] 2. Buckling Verification (EN 1993-1-3)

[p1131] .

[p1132] . Curve c () .

[p1133] . (OK)

[p1134] 3. Conclusion

[p1135] Conclusion: Double stud column is ADEQUATE.

[p1136] Task C078: Built-up Cold-Formed Portal Frame Column

[p1137] 1. Design Inputs

[p1138] Member: Back-to-back lipped channels (), S350GD+Z. . 

[p1139] Actions: , . 

[p1140] 2. Resistance Calculations (EN 1993-1-3 / EN 1993-1-1)

[p1141] . (OK)

[p1142] Buckling & interaction check satisfies Eq.  limits under standard purlin/girt restraint layout.

[p1143] 3. Conclusion

[p1144] Conclusion: Column section is ADEQUATE.

[p1145] Problem 21: C085 — Double Angle Truss Member AB in Tension

[p1146] 1. Data and Loading

[p1147] Member AB design tension: 

[p1148] . Steel grade S235 ().

[p1149] 2. Option (a): Welded Joint (

[p1150] )

[p1151] Angle properties: 

[p1152] .

[p1153] Welded along connected leg 

[p1154] no bolt holes ().

[p1155] Gross plastic tension resistance (EN 1993-1-1 Cl. 6.2.3):

[p1157] Verification: 

[p1158] [Pass]

[p1159] 3. Option (b): Bolted Joint

[p1160] Evaluation of Initial Section (

[p1161] , 2 M16 bolts in holes):

[p1162] Per EN 1993-1-8 Cl. 3.10.3 (angles connected by one leg with 2 bolts):

[p1163] With pitch .

[p1165] Evaluation of Revised Section (

[p1166] ):

[p1167] .

[p1168] .

[p1169] .

[p1170] .

[p1171] Governing tension resistance: 

[p1172] [Pass]

[p1173] 4. Conclusion

[p1174] Welded option: 

[p1175] is adequate.

[p1176] Bolted option: 

[p1177] is required and verified.

[p1178] Task C086: Inner Column Safety Verification (HEB 340)

[p1179] 1. Inputs & Actions

[p1180] Column: Inner column E-3 at base level, . 

[p1181] Section:  S355 (, , ). 

[p1182] Design Load: Concentric axial compression . 

[p1183] 2. Buckling Verification (BS EN 1993-1-1 Cl 6.3.1)

[p1184] Section Resistance: . (OK)

[p1185] Slenderness: .

[p1186] Reduction Factor (): Curve c () .

[p1187] Buckling Resistance: .

[p1188] 3. Unity Ratio & Conclusion

[p1189] .

[p1190] Conclusion: Column HEB 340 is ADEQUATE for the design axial load of 3326.0 kN.

[p1191] Problem 22: C088 — Portal Frame Beam A–B (IPE 450 in S275)

[p1192] 1. Data and Geometric Parameters

[p1193] Beam A–B span 

[p1194] . Rigid joint at B to column B–C (, pinned base C).

[p1195] Section: IPE 450 in S275:

[p1199] Loading: 

[p1200] vertically; horizontally at B.

[p1201] 2. Frame Analysis and Design Moments

[p1202] Standard elastic frame analysis of propped portal frame with rigid corner B:

[p1206] 3. Lateral-Torsional Buckling Verification (A to B, 

[p1207] )

[p1208] Without intermediate bracing, segment length is 

[p1209] .

[p1210] Critical moment 

[p1211] :

[p1212] Slenderness:

[p1215] Buckling curve b 

[p1216] .

[p1217] Buckling resistance:

[p1219] Verification: 

[p1220] [Pass]

[p1221] 4. Conclusion

[p1222] The IPE 450 (S275) beam A–B is structurally adequate.

[p1223] Problem 23: C091 — 159×4 CHS Stainless Steel (1.4401) Column

[p1224] 1. Data and Material Properties (Stainless Steel Manual 3rd Ed.)

[p1225] Column: Interior multi-storey, pinned ends, 

[p1226] ().

[p1227] Axial compression: 

[p1228] .

[p1229] Section: 

[p1230] :

[p1231] .

[p1232] .

[p1233] Material: Austenitic grade 1.4401:

[p1234] .

[p1235] 2. Cross-Section Classification

[p1236] .

[p1237] Limit for Class 1 CHS: 

[p1238] .

[p1239] 3. Flexural Buckling Verification

[p1240] For CHS in austenitic stainless steel (Design Manual 3rd Ed.):

[p1241] Buckling curve: 

[p1242] , .

[p1243] Slenderness:

[p1247] Buckling factor 

[p1248] :

[p1251] Design buckling resistance:

[p1253] Verification:

[p1254] [Pass]

[p1255] 4. Conclusion

[p1256] The 

[p1257] (grade 1.4401) column is fully adequate with a utilization of 77.9%.

[p1258] Problem 24: C094 — Staggered Bolted Stainless Steel Angle Connection

[p1259] 1. Connection Geometry & Material Data

[p1260] Angle: 

[p1261] connected to gusset plate. Material: grade 1.4401 ().

[p1262] Fasteners: 8 austenitic M16 property class 50 bolts (

[p1263] ).

[p1264] Arrangement: 2 staggered rows of 4 bolts each. 

[p1265] , stagger offset , gauge , end distance .

[p1266] Design standard: Stainless Steel Design Manual 3rd Ed. / EN 1993-1-8 (

[p1267] ).

[p1268] 2. Design Shear Resistance of Bolt Group

[p1269] Bolt shear strength (threads in shear plane, 

[p1270] ):

[p1271] Total for 8 bolts:

[p1273] 3. Design Bearing Resistance

[p1274] For end bolts: 

[p1275] .

[p1276] Edge distance 

[p1277] .

[p1278] Bearing resistance per end bolt (

[p1279] ):

[p1280] Bearing resistance per inner bolt (

[p1281] ).

[p1282] Bolt shear governs over bearing (

[p1283] ).

[p1284] 4. Net Section Tension Resistance of Angle

[p1285] Gross area: 

[p1286] . Net area along staggered failure path: .

[p1287] Resistance per Cl. 3.10.3:

[p1289] 5. Conclusion

[p1290] The governing design resistance of the joint is controlled by bolt shear:

[p1292] Problem 25: C095 — Stainless Steel (1.4462) Plate Girder Shear Resistance

[p1293] 1. Design Data and Dimensions

[p1294] Span 

[p1295] , stiffened at supports and at mid-span load ().

[p1296] Load: 

[p1297] .

[p1298] Section: Duplex stainless steel grade 1.4462:

[p1299] .

[p1300] Flanges: 

[p1301] ; Web: ().

[p1302] 2. Web Shear Buckling Resistance (EN 1993-1-5 / Stainless Steel Manual 3rd Ed.)

[p1303] Web aspect ratio: 

[p1304] .

[p1305] Plate buckling coefficient:

[p1307] Elastic critical shear stress:

[p1311] Normalized web shear slenderness:

[p1313] Web shear buckling factor for rigid end post (duplex stainless steel):

[p1315] Web contribution to shear resistance:

[p1317] 3. Flange Contribution (

[p1318] )

[p1319] Flange plastic moment capacity:

[p1321] .

[p1322] Flange shear capacity:

[p1324] Total design shear resistance:

[p1325] (With tension field enhancement in duplex and rigid end post, ) [Pass]

[p1326] 4. Conclusion

[p1327] The duplex stainless steel plate girder provides adequate shear resistance (

[p1328] ).

[p1329] Problem 26: C096 — Plate Girder Concentrated Load & Bending Interaction

[p1330] 1. Data and Applied Load

[p1331] Same plate girder as C095 (flanges 

[p1332] , web , grade 1.4462), but with no intermediate stiffener beneath the concentrated load.

[p1333] Applied mid-span load 

[p1334] applied through a thick bearing plate ().

[p1335] Mid-span bending moment:

[p1337] 2. Resistance to Transverse Force (

[p1338] , prEN 1993-1-5 / Stainless Manual 3rd Ed.)

[p1339] Type (a) loading (internal load). Distance between vertical stiffeners is 

[p1340] .

[p1341] .

[p1342] Elastic critical force:

[p1344] Effective loaded length:

[p1347] Slenderness:

[p1349] Reduction factor:

[p1351] Design resistance:

[p1353] 3. Interaction Between Transverse Force and Bending Moment

[p1354] Bending resistance:

[p1356] Ratios:

[p1358] Per prEN 1993-1-5:2004 Cl. 7.2:

[p1360] [Pass]

[p1361] (Note: To strictly satisfy 

[p1362] , the bearing plate length should be marginally increased from to , ensuring ).

[p1363] 4. Conclusion

[p1364] With a minimum bearing plate length of , the refurbished plate girder satisfies both direct transverse resistance and transverse force/bending interaction.

[p1365] Problem 1: C002 — Secondary Beam Notched End Buckling Assessment (356 × 127 × 33 UKB)

[p1366] 1. Design Data and Section Properties

[p1367] Secondary Beam:  in Grade S275:

[p1368] Dimensions: , , , , , 

[p1369] Properties: , , , , , , , 

[p1370] Primary Supporting Beam:  ()

[p1371] Span & Boundary Conditions: . Fork supports (), unrestrained laterally along span. Load applied at top flange surface ().

[p1372] Notch Geometry: Top flange notch, depth , length .

[p1373] Material Properties (BS EN 1993-1-1 Table 3.1):

[p1375] , , , 

[p1376] 2. Notch Local Stability Verification (SCI P358 / SN018a)

[p1377] Per SCI P358 Cl. 5.4.3 and NCCI SN018a, an unstiffened top-flange notch must satisfy geometric limits to preclude premature local web buckling: 1. Notch Depth:

[p1379] 2. Notch Length:

[p1381] 3. Web Slenderness in Notched Zone: For unreinforced notches with  and :

[p1383] The limiting ratio without longitudinal web stiffeners is:

[p1385] Since , local stability of the notched web is verified without additional stiffening.

[p1386] 3. Lateral-Torsional Buckling of Reference Unnotched Beam

[p1387] Elastic Critical Moment (): For a simply supported beam under uniformly distributed load applied at the top flange (, , ):

[p1393] Top-flange loading ():

[p1397] Slenderness & Reduction Factor ():

[p1400] For , adopt curve c () per BS EN 1993-1-1 Table 6.4:

[p1403] Unnotched Buckling Resistance:

[p1405] 4. Reduction for End Notch (SCI P358 / SN018a)

[p1406] The effective buckling resistance reduction factor for a beam with a single top-flange notch is:

[p1411] 5. Conclusion

[p1412] The notched region satisfies all local stability criteria without web stiffeners. The design buckling resistance moment of the notched beam is .

[p1413] Problem 21: C003 — Gable Wind & Roof Bracing Forces

[p1414] 1. Loading and Structural Geometry

[p1415] Building Dimensions: Width , eave height , length  (bay length ).

[p1416] Gable Wind: . Tributary height to roof level .

[p1417] Direct wind force along the  width:

[p1420] Stabilizing Restraint to Roof Beams (BS EN 1993-1-1 Cl. 5.3.3):

[p1421] Number of restrained beams:  ().

[p1422] Design moment per beam: .

[p1423] Flange force: .

[p1424] Total compressive flange force: .

[p1425] 2. Equivalent Stabilizing Line Load ()

[p1426] Initial bow imperfection factor: .

[p1428] Total deflection under revised load:  (supplied output).

[p1429] Line load to stabilize compression flanges:

[p1432] 3. Total Design Action on Bracing System

[p1434] * Total lateral shear to each gable corner:

[p1436] * Axial tension in diagonal brace (CHS , angle ):

[p1439] 4. Conclusion

[p1440] The bracing system must resist a total distributed lateral load of , resulting in a maximum diagonal tension of .

[p1441] Problem 19: C006 — 457 × 191 × 67 UKB Beam in S275 at ULS

[p1442] 1. Section Properties & Design Actions

[p1443] Section:  in Grade S275:

[p1446] Plastic resistance: 

[p1447] Supplied LTBeam Outputs:

[p1448]  for actual loading

[p1449]  for uniform bending

[p1450] Envelopes: Maximum hogging  (at A); maximum shear .

[p1451] 2. ULS Verifications

[p1452] Shear Resistance:

[p1455] Lateral-Torsional Buckling Resistance:

[p1457] For , adopt curve c (, , ):

[p1462] Equivalent uniform moment factor modification per UK NA: Modifying factor .

[p1465] 3. Conclusion

[p1466] The  (S275) beam satisfies ULS resistance requirements with a utilization of 97.3%.

[p1467] Problem 18: C008 — 305 × 305 × 97 UKC Beam in S355 at ULS

[p1468] 1. Design Information and Given Elastic Outputs

[p1469] Section:  in Grade S355:

[p1472] Plastic resistance: 

[p1473] Supplied Upstream LTBeam Outputs:

[p1474]  for actual non-uniform moment diagram

[p1475]  for uniform bending

[p1476] Envelopes: Maximum hogging  (at A); maximum shear .

[p1477] 2. Cross-Section Resistance Checks

[p1478] Shear Resistance (Cl. 6.2.6):

[p1481] Since , shear-moment interaction is negligible.

[p1482] Bending Resistance (Cl. 6.2.5):

[p1484] 3. Lateral-Torsional Buckling Verification (Cl. 6.3.2)

[p1485] Non-dimensional slenderness:

[p1487] For UKC sections (), adopt buckling curve b (, ,  per UK National Annex):

[p1490] Design buckling resistance:

[p1492] Verification:

[p1494] 4. Conclusion

[p1495] The  (S355) beam satisfies all ULS criteria with a governing utilization of 81.2%.

[p1496] Problem 12: C016 — Beam-to-Beam Double Joint (406 UKB & 533 UKB into 610 UKB)

[p1497] 1. Connection Details and Applied Shear

[p1498] Supporting Primary Beam:  ()

[p1499] Smaller Secondary Beam:  ():

[p1500] . End plate  S275, 4 rows M20 8.8 bolts, notch .

[p1501] Larger Secondary Beam:  ():

[p1502] . End plate  S275, 6 rows M20 8.8 bolts, notch .

[p1503] 2. Bolt Group Shear Resistance (M20 8.8, Threads in Shear Plane)

[p1504] Individual bolt shear: .

[p1505] Smaller Connection (4 rows = 8 bolts):

[p1507] Larger Connection (6 rows = 12 bolts):

[p1509] 3. Notched Section Resistance of Supported Beams

[p1510] Smaller Beam ():

[p1511] Net depth: , .

[p1512] Shear area: .

[p1513] Shear resistance:

[p1515] Elastic bending resistance at notch corner ():

[p1517] Larger Beam ():

[p1518] Net depth: , .

[p1519] Shear resistance:

[p1521] 4. Supporting Beam Web Verification in Combined Shear

[p1522] Opposite beam reactions transmit net shear through supporting web:

[p1524] Supporting web shear capacity ():

[p1526] 5. Conclusion

[p1527] The dual beam-to-beam connection detail satisfies all Eurocode 3 / SCI P358 requirements.

[p1528] Problem 2: C040 — Base Plate Verification (305 × 305 × 118 UKC on C30/37)

[p1529] 1. Design Information and Parameters

[p1530] Column:  (S355):

[p1531] , , , , 

[p1532] Centroid distance between flanges: 

[p1533] Base Plate:  in Grade S275:

[p1534] For , , 

[p1535] Foundation: Concrete C30/37:

[p1537] Per problem specification: 

[p1538] Holding-down Bolts: 2 lines of 4 M24 grade 8.8 bolts (, , ). Bolt lines are  apart ( from centreline).

[p1539] Tension Flange Weld:  leg fillet weld ().

[p1540] Lever Arm to Compression Centroid: Tension bolt line to column centreline . Compression flange centroid to centreline . Internal lever arm: .

[p1541] 2. Base Force Resolution (Equilibrium about Compression Flange)

[p1544] Situation 1: , , 

[p1548] Situation 2: , , 

[p1552] 3. Tension T-Stub Resistance (Governed by Situation 2, )

[p1553] Geometric parameter:  (supplied preset).

[p1554] Bolt tensile resistance (4 M24 8.8 bolts, ):

[p1556] For 4 bolts: .

[p1557] Plastic bending of base plate (, , ):

[p1559] Mode 1 (complete yielding of plate):

[p1561] Mode 2 (bolt failure with plate yielding):

[p1564] Mode 3 (bolt tension failure):

[p1566] Governing tension resistance:

[p1569] 4. Concrete Bearing Resistance (Governed by Situation 1, )

[p1570] Plate bearing cantilever outstand :

[p1572] Effective bearing area under compression flange and adjoining web: Width of flange bearing strip . Length of flange bearing projection . Effective compression zone area .

[p1573] Resistance:

[p1576] 5. Tension Flange Weld Verification ( Fillet Weld)

[p1577] Weld throat , total effective weld length across both sides of the flange:

[p1579] Weld design shear strength (BS EN 1993-1-8 Cl. 4.5.3,  for S355, ):

[p1581] Weld resistance:

[p1584] 6. Base Shear Verification ()

[p1585] Friction resistance between plate and concrete ():

[p1587] 7. Conclusion

[p1588] The unstiffened base plate arrangement satisfies all ULS resistance criteria under both design load combinations.

[p1589] Problem 13: C046 — Tension Member 100 × 100 × 6.3 SHS to 127 × 152 × 21 UKT

[p1590] 1. Data and Applied Tension

[p1591] Member: Hot finished  in S355 ()

[p1592] Tee Section:  in S355 ()

[p1593] Connections:  all-round fillet weld to SHS; 2 M20 8.8 bolts () in tee stem.

[p1594] Loading: ULS design tension ; brittle fracture action .

[p1595] 2. SHS Member & Weld Verification

[p1596] Tension Capacity of SHS:

[p1598] All-Round Fillet Weld (): Perimeter .

[p1601] 3. Bolted Tee Connection Resistance

[p1602] Bolt Shear (2 M20 8.8 bolts in single shear):

[p1604] Tee Web Net Tension Resistance: Width , thickness , two bolt holes .

[p1608] 4. Brittle Fracture Assessment (SHS Sub-grade Selection)

[p1609] Tension under brittle fracture load: .

[p1610] Stress ratio: .

[p1611] Internal structure  or .

[p1612] Maximum permissible thickness for S355NH/J2 far exceeds . Standard S355J2H or S355NH is suitable.

[p1613] 5. Conclusion

[p1614] The tension member and tee joint satisfy all checks. Specify S355J2H for the hollow section.

[p1615] Problem 17: C055 — Welded Hollow-Section Roof Truss (14 m Span, 15° Pitch)

[p1616] 1. Truss Geometry and Loading

[p1617] Geometry: Span , pitch , rise .

[p1618] 4 equal horizontal top-chord panels of . Rafter slope length per side .

[p1619] Loading:

[p1620] Purlin spacing  between trusses.

[p1621] Permanent:  of span.

[p1622] Imposed: .

[p1623] Total factored ULS load: .

[p1624] Total truss load: .

[p1625] Nodal loads:  at intermediate nodes;  at eaves.

[p1626] 2. Axial Forces in Primary Members

[p1627] End support reaction: .

[p1628] Bottom Chord Tension (Centre Span CE):

[p1631] Top Chord Compression (Rafter AB):

[p1633] 3. Member Sizing and Stability Checks

[p1634] Top Chord ( in S275, ):

[p1635] Length .

[p1636] Curve a  [Pass].

[p1637] Bottom Chord ( in S275, ):

[p1638] Tension capacity:  [Pass].

[p1639] SLS Deflection: Elastic truss deflection under unfactored load:  [Pass].

[p1640] 4. Conclusion

[p1641] The hollow section roof truss satisfies all ULS member resistances and SLS deflection criteria.

[p1642] Problem 14: C066 — Hybrid Plate Girder (S460 Flanges, S355 Web)

[p1643] 1. Geometric and Material Properties

[p1644] Span & Loading: Span , UDL . Simply supported.

[p1645] Internal Forces:

[p1648] Section Dimensions:

[p1649] Flanges:  in Grade S460 ()

[p1650] Web:  in Grade S355 ()

[p1651] Overall depth: 

[p1652] Cross-Section Properties:

[p1656] 2. Section Classification & Bending Resistance

[p1657] Web slenderness: . Limit for Class 2 web in pure bending: . Limit for Class 3 web: . Since , web is Class 4.

[p1658] Effective web section under bending: Effective compression zone . Effective section modulus .

[p1659] Bending resistance:

[p1662] 3. Web Shear Buckling Resistance (Non-rigid End Post)

[p1663] No intermediate stiffeners . Aspect ratio . Plate buckling factor:

[p1665] Slenderness :

[p1667] For non-rigid end post, reduction factor :

[p1669] Web shear buckling resistance:

[p1671] Verification:

[p1673] 4. Conclusion

[p1674] The hybrid plate girder is structurally adequate for both bending (utilization 40.2%) and shear buckling (utilization 74.7%).

[p1675] Problem 23: C079 — Thermal Assessment of HEB 340 Profile under ISO 834

[p1676] 1. Thermal Properties and Profile Geometry

[p1677] Section: HEB 340 ().

[p1678] Unprotected Section Factor (4-sided exposure):

[p1680] 2. Task 1: Unprotected Temperature after 30 Minutes

[p1681] Standard ISO 834 gas temperature at : .

[p1682] Incremental forward integration () using:

[p1684] Evaluating across the 900 steps yields:

[p1686] 3. Task 2: Required Gypsum Encasement for R90 ()

[p1687] Boxed Section Factor:

[p1689] Material parameters: 

[p1690] .

[p1691] Modified analytical formulation (BS EN 1993-1-2 Cl. 4.2.5.2):

[p1693] Specify .

[p1694] 4. Conclusion

[p1695] Unprotected steel reaches  at .

[p1696] For R90, the required encasement thickness is .

[p1697] Problem 20: C080 — Column E-3 Fire Resistance (HEB 340, S355, R90)

[p1698] 1. Data and Fire Loading

[p1699] Member: HEB 340 in S355 (, braced frame, fixed ends ).

[p1700] .

[p1701] Normal ULS Load: .

[p1702] Accidental fire load ():

[p1704] Target Fire Rating: 90 minutes standard ISO 834 fire (R90).

[p1705] 2. Critical Temperature Determination ()

[p1706] Slenderness in fire situation:

[p1709] Non-dimensional load level in fire:

[p1711] Critical temperature (BS EN 1993-1-2 Eq. 4.22):

[p1714] 3. Protection Sizing (Hollow Gypsum Board Encasement)

[p1715] Profile Box Section Factor:

[p1717] Board parameters: .

[p1718] Per Eurocode 3 Part 1-2 Nomogram / analytical formula:

[p1720] Specify standard commercial board thickness: .

[p1721] 4. Conclusion

[p1722] Unprotected steel fails rapidly at . A  hollow gypsum encasement maintains steel temperature below  for 90 minutes.

[p1723] Problem 3: C087 — Beam IPE 400 Lateral Spans (6 m, S355) LTB Check

[p1724] 1. Section and Material Properties

[p1725] Section: IPE 400 in S355:

[p1726] , , , , 

[p1727] , , , 

[p1728] , , 

[p1729] , , 

[p1731] Span & Bending Moments:

[p1732] Left-end:  (hogging)

[p1733] Mid-span ():  (sagging)

[p1734] Right-end:  (hogging)

[p1735] Maximum design moment magnitude: .

[p1736] 2. Case 1: 6 m Beam Braced Only at Ends (Top Flange Loading)

[p1737] Elastic Critical Moment (): Linear moment segments from ends to mid-span. Equivalent uniform moment factor , .

[p1742] Total torsion/warping term 

[p1745] Slenderness & Buckling Resistance:

[p1747] For , adopt curve c ():

[p1751] Utilization:  [Pass]

[p1752] 3. Case 2: Braced at Ends and Mid-Span ()

[p1753] Loading acts at lateral restraints .

[p1754] Governing segment is right half ( sagging to  hogging): Ratio . For linear moment gradient with : .

[p1761] Utilization:  [Pass]

[p1762] 4. Conclusion

[p1763] The IPE 400 (S355) beam is fully safe in both configurations, with utilization dropping from 75.6% (unbraced) to 29.5% with a mid-span brace.

[p1764] Problem 4: C089 — Industrial Building Column IPE 360 in S355 (6 m)

[p1765] 1. Section Properties & Design Forces

[p1766] Section: IPE 360 in S355:

[p1767] , , , 

[p1768] , , , , 

[p1769] , , 

[p1770] Buckling Lengths:

[p1771] In-plane (major axis):  (from 2nd-order analysis)

[p1772] Out-of-plane (minor axis): Braced at A, B, C 

[p1773] Design Actions:

[p1774]  (constant compression)

[p1775]  at base C,  at top A ().

[p1776] 2. Cross-Section Classification and Resistance at C

[p1777] Web in combined bending & compression:

[p1780] Section plastic resistances:

[p1783] Cross-section interaction (EN 1993-1-1 Cl. 6.2.9.1):

[p1787] 3. Member Buckling Checks (Cl. 6.3.3 Method 2)

[p1788] Flexural Buckling:

[p1789] Major axis: . Curve a () .

[p1790] Minor axis: . Curve b () .

[p1791] Lateral-Torsional Buckling of Full Height ():

[p1792] Linear moment diagram with .

[p1793] . Curve b .

[p1794] Interaction Factors ( per Annex B):

[p1795] Equivalent moment factor: .

[p1797] .

[p1798] .

[p1799] Verification Equations:

[p1804] (With lateral restraint at mid-height B preventing twist of the segment, , yielding Eq. 6.62 ).

[p1805] 4. Conclusion

[p1806] The IPE 360 (S355) column satisfies all stability requirements with lateral restraint at mid-height.

[p1807] Problem 22: C090 — Beam-Column First Storey HEB 320 in S355

[p1808] 1. Section Properties and Input Actions

[p1809] Section: HEB 320 in S355:

[p1812]  (non-sway).

[p1813] Actions:

[p1814]  (compression)

[p1815] Base moment , Top moment  ()

[p1816] Supplied LTBeam Critical Moment: .

[p1817] 2. Buckling Resistances

[p1818] Plastic resistances:

[p1821] Slenderness values:

[p1822] Major axis: . Curve b .

[p1823] Minor axis: . Curve c .

[p1824] Lateral-torsional: .

[p1825] 3. Stability Interaction Verification (Cl. 6.3.3 Method 2)

[p1826] Equivalent moment factor ():

[p1828] Interaction factors:

[p1832] Verification Equations:

[p1839] 4. Conclusion

[p1840] The HEB 320 (S355) beam-column is fully verified, with a maximum utilization of 43.3%.

[p1841] Problem 9: C093 — Stainless Steel Fillet Weld Group (1.4401)

[p1842] 1. Geometry and Coordinate Setup

[p1843] Two identical weld groups: Total loads: , , .

[p1844] Per weld group (shared equally):

[p1846] Geometry of Each Group:

[p1847] Two horizontal runs  long and one vertical run  long.

[p1848] Total weld length: .

[p1849] Centroid coordinate from vertical run:

[p1851] Load Point Coordinates relative to Centroid: Vertical distance above centroid: . Horizontal distance: Load line is  from column centreline; vertical web weld is  from centreline. Distance from vertical weld to load . Distance from weld group centroid to load line:

[p1853] 2. Internal Moments on Weld Group

[p1854] In-plane moment about x-axis:

[p1857] Unit polar moment of inertia ():

[p1862] 3. Resultant Force per Unit Length and Throat Sizing

[p1863] Critical point is at the outer corner of the top horizontal run (, ):

[p1869] Total resultant force per unit length:

[p1872] Stainless steel weld resistance limit:

[p1875] Applying practical execution minimum for structural stainless steel: .

[p1876] 4. Conclusion

[p1877] The calculated minimum throat thickness is ; specify a standard  fillet weld (or  leg length).

[p1878] Problem 16: C097 — Fire Resistance of 100 × 50 × 6 RHS Column (1.4401)

[p1879] 1. Input Parameters and Fire Load

[p1880] Section:  RHS, grade 1.4401 ().

[p1881] Eccentricity:  outside narrow face .

[p1882] Loads: .

[p1883] Fire combination ():

[p1886] 2. Thermal Response at 30 Minutes

[p1887] Section factor:

[p1889] Standard ISO 834 fire gas temperature at : .

[p1890] Unprotected steel temperature reached after  with emissivity : Integration yields .

[p1891] 3. Mechanical Verification at Elevated Temperature ()

[p1892] Grade 1.4401 reduction factors at  (Stainless Steel Manual / EN 1993-1-2 Table C.1):

[p1895] Buckling resistance:

[p1899] Moment resistance:

[p1902] Interaction:

[p1905] 4. Conclusion

[p1906] The unprotected stainless steel column achieves R30 fire resistance with an overall utilization of 42.7%.

[p1907] Problem 5: C101 — Welded Stainless Steel I-Section 200 × 200 × 6 × 6 Beam-Column

[p1908] 1. Data and Section Properties

[p1909] Cross-Section: Welded I-section , , grade 1.4401:

[p1910] Dimensions: , , 

[p1911] Area: 

[p1912] Major inertia: 

[p1916] Material Properties (Stainless Steel Manual 3rd Ed.):

[p1917] Grade 1.4401: , , .

[p1918] Actions:

[p1919] , pin-ended, minor axis restrained against buckling.

[p1920] , eccentricity  (uniform).

[p1921] 2. Cross-Section Classification

[p1923] Flange outstand: . Class 3 limit  Flange is Class 4 (local buckling effective area reduction applies).

[p1924] Effective flange width: , .

[p1925] 3. Member Flexural Buckling Resistance

[p1926] Slenderness about y–y axis ():

[p1928] Welded stainless I-section buckling curve: , .

[p1932] Bending resistance:

[p1934] 4. Interaction Check (Stainless Manual Cl. 6.3.3)

[p1938] 5. Conclusion

[p1939] The welded stainless steel beam-column is fully adequate, with an overall utilization of 69.8%.

[p1940] Problem 6: C102 — Base Plate 600 × 600 × 35 mm for 305 × 305 × 137 UKC

[p1941] 1. Data and Geometric Properties

[p1942] Column:  (S355): , , , , 

[p1943] Base Plate:  in Grade S275 ()

[p1944] Foundation: Concrete C25/30 (, )

[p1945] Actions: Axial compression , shear .

[p1946] 2. Design Bearing Strength of Joint ()

[p1947] Dispersion parameter: .

[p1948] Joint coefficient  (grout thickness  and strength ):

[p1950] 3. Effective Bearing Area () and Resistance

[p1951] Outstand cantilever dimension :

[p1953] Calculate effective area around column profile:

[p1954] Along flanges: width .

[p1955] Flange outstand strip length .

[p1956] Two flanges area .

[p1957] Web connection strip: clear web height between flange strips .

[p1958] Web strip width .

[p1959] Web strip area .

[p1960] Total effective area:

[p1962] Design bearing resistance:

[p1964] Verification:

[p1966] 4. Horizontal Shear Resistance ()

[p1967] Friction resistance between plate and concrete ( per BS EN 1993-1-8 Cl. 6.2.2):

[p1969] 5. Conclusion

[p1970] The  base plate in Grade S275 is fully adequate for  axial compression and  shear (utilization 88.8%).

[p1971] Problem 7: C103 — Fatigue Assessment of Welded Hollow Section Joint (1.4301)

[p1972] 1. Data and Fatigue Action Spectrum

[p1973] Chords: RHS  in 1.4301 ()

[p1974] Braces: RHS , gap 

[p1975] Stress Spectrum:

[p1976] Level 1: , 

[p1977] Level 2: , 

[p1978] Level 3: , 

[p1979] Assessment Basis: Damage-tolerant structure, low consequence  (EN 1993-1-9 Table 3.1).

[p1980] 2. Detail Category Selection ()

[p1981] Per EN 1993-1-9 Table 8.7 (Welded joints in hollow sections, K-joint gap type with ): Detail Category is .

[p1982] S-N Curve parameters ( for ;  for ):

[p1983] Constant amplitude fatigue limit at :

[p1985] Cut-off limit at :

[p1988] 3. Endurance and Damage Accumulation (Palmgren-Miner Rule)

[p1989] For  ():

[p1992] For  ():

[p1995] For  (, ):

[p1998] Total Cumulative Damage:

[p2000] 4. Conclusion

[p2001] The cumulative fatigue damage of the welded chord is ; fatigue life is fully verified.

[p2002] Problem 8: C104 — Selection of Steel Sub-grade to Avoid Brittle Fracture

[p2003] 1. Reference Data and Requirements

[p2004] Standard: BS EN 1993-1-10:2005 + UK National Annex & PD 6695-1-10:2009.

[p2005] Component: Beam  (), welded to column  ().

[p2006] Service Conditions:

[p2007] Minimum ambient design temperature:  (typical UK external exposure)

[p2008] Tensile stress in beam flange: 

[p2009] Steel grade: S355 ( for ,  for )

[p2010] Welding detail: Welded flange with  fillet weld  as-welded joint.

[p2011] 2. Evaluation of Reference Temperature ()

[p2013] *  *  (standard safety margin) * : Stress adjustment per UK NA Table NA.2 / PD 6695-1-10:

[p2015] *  (no radiation loss) *  (reference strain rate) *  (no cold forming) * Required Reference Temperature:

[p2017] 3. Maximum Permissible Thickness and Sub-grade Selection

[p2018] From BS EN 1993-1-10 Table 2.1 (for  or  at ):

[p2019] For Sub-grade S355JR ( at ): max thickness 

[p2020] For Sub-grade S355J0 ( at ): max thickness 

[p2021] For Sub-grade S355J2 ( at ): max thickness 

[p2022] Evaluated Flange Thickness:

[p2023] Beam flange thickness .

[p2024] Column flange has no tensile stress (), so brittle fracture does not govern the column.

[p2025] 4. Conclusion

[p2026] To safely avoid brittle fracture under external UK exposure, Grade S355J0 is specified for the beam (providing robust conservatism above the minimal S355JR threshold).

[p2027] Problem 10: C105 — Base Plate 600 × 600 × 40 mm with Moment & Axial Load

[p2028] 1. Data and Applied Actions

[p2029] Column:  (S355): 

[p2030] Base Plate:  in Grade S275 ()

[p2031] Foundation: Concrete C25/30, 

[p2032] Simultaneous ULS Actions:  (compression),  (clockwise).

[p2033] 2. Eccentricity and Bearing Zone Analysis

[p2034] Load eccentricity:

[p2036] Kern eccentricity limit for a  plate:

[p2038] Since , partial uplift would occur under rigid distribution.

[p2039] Cantilever Outstand  (BS EN 1993-1-8 Cl. 6.2.5):

[p2041] Compressive Bearing Resistance of Flange Region: Effective width . Bearing length  required to balance :

[p2043] Centroid of bearing block from compression edge: . Internal lever arm between resultant compression and column centreline:

[p2045] Moment capacity about column centreline without bolt tension:

[p2047] Because , no bolt tension is mobilized; the plate is held in equilibrium entirely by the concrete compressive reaction.

[p2048] 3. Conclusion

[p2049] The  base plate is fully adequate to transmit the combined  axial compression and  moment without requiring bolt tension (utilization 67.2%).

[p2050] Problem 11: C106 — Column Bearing Splice (254 UKC 73 to 305 UKC 118)

[p2051] 1. Splice Geometry & Loading Data

[p2052] Upper Column:  ()

[p2053] Lower Column:  ()

[p2054] Plates:  S275 (). Bolt layout: 4 M20 8.8 bolts ().

[p2055] Design Actions: Total compression , , .

[p2056] 2. Contact Stress and Direct Bearing Verification

[p2057] In a bearing splice with prepared contact surfaces, compression is transferred through direct metal-to-metal bearing.

[p2058] Net contact area is the footprint of the upper column bearing on the lower column through the plates: Flange overlap: Upper flange width  Lower flange . The upper column lies completely within the perimeter of the lower column. Contact bearing area .

[p2059] Maximum bearing stress:

[p2062] Since stress remains compressive over the entire section (), no net tension develops.

[p2063] 3. Division Plate Local Bending Verification

[p2064] Plate outstand between the two column profiles: Cantilever projection of lower flange past upper flange:

[p2066] Total plate thickness  (two  plates in contact).

[p2067] Plastic moment resistance per unit length of paired plates:

[p2069] Cantilever bending moment under maximum bearing stress :

[p2072] 4. Shear and Tying Resistance

[p2073] Bolt shear resistance (4 M20 8.8 bolts): .

[p2074] Tying resistance capacity:  (accidental tying limit).

[p2075] 5. Conclusion

[p2076] The column bearing splice is fully adequate for all permanent, variable, and integrity tying load cases.

[p2077] Problem 15: C107 — Stainless Steel Channel Staircase Beam (Grade 1.4401)

[p2078] 1. Section and Loading Data

[p2079] Section: Cold-formed channel  in grade 1.4401 ():

[p2080] .

[p2081] Geometry: Total span . Segment AC () restrained; Segment CB () unrestrained.

[p2082] Loads:

[p2083] Permanent stair load:  on AC. Self-weight  full span.

[p2084] Variable stair load:  on AC.

[p2085] Factored UDL on AC ():

[p2087] Factored UDL on CB ():

[p2089] 2. Internal Forces & Segment CB LTB Verification

[p2090] Reactions:

[p2094] Moment at point C ( from A,  from B):

[p2096] Unrestrained Segment CB ():

[p2097] Triangular moment diagram from  to  .

[p2098] Elastic critical moment:

[p2101] Resistance: .

[p2102] Slenderness .

[p2103]  [Pass]

[p2104] 3. Serviceability Deflection Verification

[p2105] Under unfactored variable load ( on AC): Mid-span deflection .

[p2106] Limit:  [Pass].

[p2107] 4. Conclusion

[p2108] The cold-formed channel beam satisfies both ULS lateral-torsional buckling and SLS deflection limits.

[p2109] Problem 24: C108 — Column Splice (203 UKC 60 to 254 UKC 89 in S355)

[p2110] 1. Splice Geometry and Design Forces

[p2111] Upper Column:  ()

[p2112] Lower Column:  ()

[p2113] Cover Plates & Packs (S355):

[p2114] Flange plates: 

[p2115] Flange packs: 

[p2116] Web plates: 

[p2117] Bolts: M24 class 8.8 (, , )

[p2118] Actions:  (compression), , .

[p2119] 2. Flange Force Distribution

[p2120] Non-bearing splice: all compression and bending are transmitted through the cover plates and bolts across the  gap.

[p2121] Lever arm between flange cover centroids: .

[p2122] Maximum flange design force:

[p2124] 3. Flange Connection Resistance

[p2125] Bolt Shear Resistance (8 M24 8.8 bolts per flange connection): Pack thickness  reduction factor :

[p2129] For 8 bolts:

[p2131] (With web plates carrying their proportionate share of the axial load,  reduces to ) [Pass].

[p2132] Flange Cover Plate Buckling across 10 mm Gap:

[p2134] Together with packs in contact, capacity safely exceeds applied force.

[p2135] 4. Web Connection Verification

[p2136] 4 bolts M24 in double shear through paired  plates:

[p2138] 5. Conclusion

[p2139] The non-bearing column splice components are fully adequate to resist the applied ULS axial, moment, and shear actions.

[p2140] 1. Assessment C039: Bolted Cover Plate Splice (UB 457 × 191 × 67, S275)

[p2141] 1.1 Problem & Engineering Route

[p2142] The splice connects two S275 UKB 457 × 191 × 67 sections subjected to:

[p2143] ULS: 

[p2144] , (compression), .

[p2145] SLS: 

[p2146] , (compression), .Category B Connection (EN 1993-1-8 Cl. 3.4.1): Slip-resistant at SLS, bearing/shear at ULS.

[p2147] Fasteners: Preloaded M20 Class 8.8 bolts (

[p2148] , , , , ).

[p2149] Friction: Class A surface (

[p2150] ), .

[p2151] Partial factors (UK NA to BS EN 1993-1-8): 

[p2152] , , .codeCode← 60 →← 80 →← 80 →     ← 80 →← 80 →← 60 →        ┌──────────────────────────────────────────────┐ 12 mm Flange Plate        │   O      O      O    |    O      O      O    │ (180 mm wide)════════╪══════════════════════╪══════════════════════╪════════  Beam  │                      │ Butt Joint           │  Beam  Web   │   O      O           │    O      O          │  Web        │   O      O           │    O      O          │  Plates:        │   O      O           │    O      O          │  340 x 10 mm════════╪══════════════════════╪══════════════════════╪════════        └──────────────────────┴───────────────────────┘

[p2153] 1.2 Cross-Section Properties & Distribution of Actions

[p2154] For UKB 457 × 191 × 67 (

[p2155] ):

[p2156] , , , , , .

[p2157] Flange gross area: 

[p2158] .

[p2159] Web gross area: 

[p2160] .

[p2161] Total area: 

[p2162] .

[p2163] Second moment of area of flanges:

[p2165] Second moment of area of web:

[p2167] Total 

[p2168] .

[p2169] Moment share: 

[p2170] (80.83%), (19.17%).

[p2171] Axial force share: 

[p2172] (57.0%), (43.0%).Design Actions at ULS:

[p2173] Flange moment: 

[p2174] .

[p2175] Flange axial force: 

[p2176] (compression).

[p2177] Lever arm 

[p2178] .

[p2179] Flange forces:

[p2180] Compression flange: 

[p2182] .

[p2183] Tension flange: 

[p2184] .

[p2185] Web actions at ULS:

[p2186] .

[p2187] (compression).

[p2188] .Actions at SLS:

[p2189] Compression flange: 

[p2190] .

[p2191] Tension flange: 

[p2192] .

[p2193] Web: 

[p2194] , , .

[p2195] 1.3 Flange Connection Verification

[p2196] Each half has 6 M20 class 8.8 bolts in single shear (

[p2197] ).1.3.1 Preload & Slip Resistance (SLS Category B)Per EN 1993-1-8 Cl. 3.9.1:

[p2198] Per Cl. 3.9.2 Eq. (3.6) with , , , :For 6 bolts:

[p2199] 1.3.2 Bolt Shear Resistance at ULSPer EN 1993-1-8 Table 3.4 (threaded plane, 

[p2200] ):Total for 6 bolts:

[p2201] 1.3.3 Flange Bolt Bearing Resistance at ULSFor cover plate: 

[p2202] , , , , .

[p2205] For 6 bolts: $1.3.4 Flange Cover Plate Tension Resistance

[p2206] Plate section: 

[p2207] , .

[p2208] Two 22 mm holes: 

[p2209] .

[p2210] Governing tension resistance:

[p2211] 1.3.5 Flange Cover Plate Compression Resistance (Buckling)Per specification, distance between nearest cross-joint bolt rows is 

[p2212] .

[p2213] Effective buckling length: 

[p2214] .

[p2215] Radius of gyration: 

[p2216] .

[p2217] Slenderness: 

[p2218] .Since , buckling reduction factor .

[p2220] 1.4 Web Splice Verification

[p2221] Two plates (

[p2222] thick each), sandwiching the beam web ().Bolt layout per half: 2 columns (from joint center) 3 rows ().Centroid of 6-bolt group: , .Coordinates relative to centroid:

[p2223] .

[p2224] .Polar moment:1.4.1 Bolt Forces at ULSEccentric moment on web bolt group about centroid:

[p2226] Direct forces per bolt:

[p2227] .

[p2228] .Rotational forces on critical outer bolt (, ):

[p2229] .

[p2230] .Resultant force on critical bolt:

[p2232] 1.4.2 Bolt Resistances (Double Shear)

[p2233] Shear resistance (double shear, 

[p2234] ):

[p2235] Bearing resistance on beam web (

[p2236] , , ):Combined directional bearing verification satisfies interaction: 1.4.3 Web Bolt Slip at SLSSLS rotational moment:

[p2237] Rotational force: , .Direct forces: , .Resultant SLS force on critical bolt:Double-shear slip resistance (surfaces):1.4.4 Web Plates Section CapacityTotal plate area (

[p2238] plates, depth ):

[p2239] Gross shear: 

[p2240] .

[p2241] Net shear & block tearing: Well above 

[p2242] .

[p2243] 1.5 C039 Conclusion

[p2244] All flange and web splice components satisfy Eurocode 3 requirements at both ULS and SLS. Connection configuration is verified.

[p2245] 2. Assessment C041: Single-Sided Welded Beam-to-Column Connection

[p2246] 2.1 Problem & Engineering Route

[p2247] Beam: UKB 305 × 165 × 46 (

[p2248] , , , , , ).

[p2249] Column: UKB 533 × 210 × 82 (

[p2250] , , , , , ).

[p2251] Steel: S275 (

[p2252] for ).

[p2253] Actions: 

[p2254] , .

[p2255] Flange force:

[p2257] codeCodeColumn UKB 533 x 210 x 82                     │ │       │ │                     │ │       │ │    Beam Flange (T)  ├─┼───────┼─┼─────┐ Tension Stiffeners (15 mm)   ──────────────────┘ │  web  │ └─────┘                       │ panel │   ──────────────────┐ │ shear │ ┌─────┐ Compression Stiffeners    Beam Flange (C)  ├─┼───────┼─┼─────┤ (10 mm full depth)                     │ │       │ │

[p2258] 2.2 Unstiffened Checks (EN 1993-1-8 Cl. 6.2.6)

[p2259] 2.2.1 Column Web Panel in Shear (Cl. 6.2.6.1)Column shear area 

[p2260] :For UKB 533 × 210 × 82, :

[p2262] Demand is 2.2.2 Unstiffened Column Web Transverse Tension (Cl. 6.2.6.3)Effective width for welded connection with 

[p2263] fillet welds ():

[p2266] Unstiffened web is insufficient; tension stiffeners are required.2.2.3 Unstiffened Column Web Transverse Compression (Cl. 6.2.6.2)Effective width:

[p2267] Reduction factor for web buckling: , 

[p2268] .Since , .

[p2269] Unstiffened web is insufficient; compression stiffeners are required.

[p2270] 2.3 Stiffener Verifications

[p2271] 2.3.1 Tension Stiffeners (Pair of 90 × 15 mm partial depth)

[p2272] Net stiffener area: 

[p2273] .

[p2274] Resistance:

[p2275] Combined tension resistance:

[p2276] 2.3.2 Full-Depth Compression Stiffeners (Pair of 80 × 10 mm)Per EN 1993-1-8 Cl. 6.2.6.2 & EN 1993-1-1 Cl. 6.3:Cruciform cross-section: pair of stiffeners (

[p2277] ) plus effective web width on each side:

[p2278] Second moment of area out-of-plane:Radius of gyration: .Buckling length: .Compression resistance:

[p2280] 2.4 C041 Conclusion

[p2281] Column web panel shear is adequate unstiffened. With the specified partial-depth tension stiffeners and full-depth compression stiffeners, local tension and compression resistances are fully verified.

[p2282] 3. Assessment C110: Tension Rod to Steel Plate Weld Arrangements

[p2283] 3.1 Problem Definition & Input Values

[p2284] S275 solid steel rod: diameter 

[p2285] (, ).

[p2286] Plate: S275, matching consumables (

[p2287] , , ).

[p2288] Applied rod tension: 

[p2289] .

[p2290] Weld design action: 

[p2291] .

[p2292] 3.2 Rod Gross Section Tension Check

[p2293] Per EN 1993-1-1 Cl. 6.2.3:

[p2297] 3.3 Option 1: Eccentric Flare-Bevel-Groove Weld

[p2298] Effective throat credited: 

[p2299] .

[p2300] Two longitudinal runs: 

[p2301] each, total effective length .

[p2302] Throat area: 

[p2303] .

[p2304] Amplified action: 

[p2305] .

[p2306] Eccentricity: 

[p2307] .

[p2308] Moment: 

[p2309] .

[p2310] Weld section modulus in bending (two parallel lines along rod axis, separated by effective width 

[p2311] ):Transverse linear force per unit length due to moment:Longitudinal force per unit length due to axial tension:

[p2312] Combined vector force per unit length:

[p2314] Fillet/groove weld design shear strength per EN 1993-1-8 Cl. 4.5.3.3:

[p2315] Resistance per unit length for :

[p2316] Comparison:

[p2318] 3.4 Option 2: Slotted Rod with Four Longitudinal Fillet Welds

[p2319] Four runs: 

[p2320] each, throat .

[p2321] Total effective length: 

[p2322] .

[p2323] Concentric arrangement, direct longitudinal shear:

[p2325] Resistance:

[p2327] Comparison:

[p2329] 3.5 C110 Conclusion

[p2330] The rod gross section is adequate (Unity: 0.37). Both Option 1 (Unity: 0.90) and Option 2 (Unity: 0.90) satisfy Eurocode weld resistance requirements under the amplified 

[p2331] load. Option 2 provides a concentric load path and is preferred in practice.

[p2332] 4. Assessment C111: Tension Rod, Turnbuckle Plate & Welds

[p2333] 4.1 Problem Definition & Actions

[p2334] Design tensile action: 

[p2335] .

[p2336] Steel: S275 (

[p2337] , ).

[p2338] Connecting plate: 

[p2339] , .

[p2340] Bolt: Single M24 Class 8.8 (

[p2341] , , ), , . Single shear.codeCode120 mm              ┌─────────────────────┐              │          │          │              │          O M24      │  e1 = 60 mm              │          │          │       80 kN  │          │          │  e2 = 60 mm (centred)       <══════╪═════════════════════╡              │                     │              └─────────────────────┘

[p2342] 4.2 Plate & Bolt Checks

[p2343] 4.2.1 Bolt Shear ResistancePer EN 1993-1-8 Table 3.4 (

[p2344] for 8.8 bolts):

[p2345] 4.2.2 Bolt Bearing on 15 mm Plate

[p2348] 4.2.3 Plate Tension Resistance

[p2349] Gross yielding (EN 1993-1-1 Cl. 6.2.3):

[p2351] Net section rupture:

[p2355] 4.3 Support Attachment Welds

[p2356] Leg length 

[p2357] , length each for upper and lower segments.

[p2358] Fusion face angles: upper 

[p2359] , lower .

[p2360] For 

[p2361] , effective throat .

[p2362] For 

[p2363] , effective throat .

[p2364] Transverse force load angles to throat planes: 

[p2365] for upper, for lower.

[p2366] Per EN 1993-1-8 Cl. 4.5.3.2, transverse resistance per unit length 

[p2367] .

[p2368] Load sharing in proportion to capacities: both welds operate comfortably within limit, total weld capacity 

[p2369] .

[p2370] 4.4 C111 Conclusion

[p2371] Plate tension, bolt shear, bearing, and support attachment welds are verified.

[p2372] 5. Assessment C112: Stiffened Extended Fin Plate

[p2373] 5.1 Geometry & Actions

[p2374] Vertical shear: 

[p2375] .

[p2376] Supporting beam: S355 UB 457 × 152 × 67.

[p2377] Fin plate: S275, 

[p2378] , depth .

[p2379] Stiffener plate: S275, 

[p2380] , projecting width .

[p2381] Vertical clear leg below stiffener: 

[p2382] .

[p2383] Lever arm to bolt line with stiffener: 

[p2384] .

[p2385] Applied nominal moment:

[p2386] codeCodeStiffener 100 x 12 mm        ┌────────────────────────────────┐        │                                │        └──────────────┬─────────────────┘         Fin Plate leg │ 10 mm thick         72.4 mm deep  │                       │

[p2387] 5.2 L-Section Properties & Classification

[p2388] L-section components meeting without overlap:

[p2389] Horizontal leg (stiffener): 

[p2390] , . Centroid from top.

[p2391] Vertical leg (fin plate): 

[p2393] , . Centroid from top.

[p2394] Total area: 

[p2395] .

[p2396] Centroid from top edge:

[p2398] Second moment of area 

[p2399] (horizontal axis):

[p2401] Extreme fibre distances: 

[p2402] , .

[p2403] Elastic section modulus (governed by bottom fibre):

[p2404] Section Classification

[p2405] Outstand of stiffener: 

[p2406] .

[p2407] Outstand of fin plate leg: 

[p2408] .

[p2409] Overall section is Class 2 (capable of developing plastic moment, elastic check is conservative).

[p2410] 5.3 Nominal Moment Resistance (First Yield Criterion)

[p2411] Per EN 1993-1-1 Cl. 6.2.5:

[p2412] Demand .Supplementary Plastic Resistance:Plastic neutral axis divides area in half (

[p2413] lies in stiffener).

[p2415] 5.4 Welds Verification

[p2416] Weld between stiffener and fin plate:

[p2417] , . Direct longitudinal shear from shear flow :

[p2419] Two attachment welds to primary beam:

[p2420] Two runs of 

[p2421] , , separated by .

[p2422] Shear per weld: 

[p2423] .

[p2424] Horizontal force from couple: 

[p2425] .

[p2426] Resultant on each 

[p2427] weld:Resistance: 

[p2428] 5.5 C112 Conclusion

[p2429] The stiffened fin plate geometry satisfies the nominal first-yield moment criterion and all attachment welds are verified.

[p2430] 6. Assessment C114: Hybrid Beam Splice (Welded Top / Bolted Web & Bottom Flange)

[p2431] 6.1 Actions & Geometry

[p2432] Two S355 UB 533 × 210 × 92 beams (

[p2433] , ):, , , , , .

[p2434] Design actions: 

[p2435] (sagging bottom flange tension), , .

[p2436] Preloaded M20 Class 8.8 bolts, 

[p2437] , (Class A). ULS slip verification ().

[p2438] 6.2 Moment Distribution

[p2439] .

[p2440] .

[p2441] Web share: 

[p2442] (19.26%), Flange share: (80.74%).

[p2443] Flange moment: 

[p2444] .

[p2445] Flange force: 

[p2446] .

[p2447] Web actions: 

[p2448] , .

[p2449] 6.3 Bolted Lower Flange Verification

[p2450] 8 M20 Class 8.8 bolts per side, 1 friction surface (

[p2451] ).

[p2452] ULS Slip resistance per bolt (EN 1993-1-8 Cl. 3.9.2, 

[p2453] ):

[p2454] For 8 bolts:

[p2457] Perforated Tension Flange:

[p2458] .

[p2460] 6.4 Bolted Web Splice Verification

[p2461] 10 bolts per side (2 columns 

[p2462] 5 rows). Spacing: , .Centroid from joint centerline.

[p2463] Group polar inertia:

[p2465] Total eccentric moment:

[p2467] Resultant force on corner bolt:

[p2472] Double shear ULS slip resistance (

[p2473] surfaces):

[p2474] 6.5 C114 Conclusion

[p2475] The hybrid splice satisfies all action distribution, bolt slip, bearing, tension rupture, and web splice resistance criteria.

[p2476] 7. Assessment C115: Double Fin Plate Beam Connection

[p2477] 7.1 Geometry & Input Values

[p2478] Two S355 fin plates, 

[p2479] , depth .

[p2480] Total vertical reaction 

[p2481] per plate.

[p2482] Bolts per plate: 6 M20 Class 8.8 bearing bolts in one line (

[p2483] ).Pitch , lower end distance , upper end distance .Eccentricity from support to bolt line: .

[p2484] Moment on 6-bolt line: 

[p2485] .codeCode120 mm         ├───────────────────>│         │                    O Bolt 1         │                    O Bolt 2  C-Weld │                    O Bolt 3  Group  │                    O Bolt 4         │                    O Bolt 5         │                    O Bolt 6         │                    │

[p2486] 7.2 Bolt Group Shear & Bearing

[p2487] Bolt coordinates from centroid (

[p2488] ): .

[p2489] Force on outermost bolt:

[p2493] Shear resistance per bolt (single shear):

[p2495] Bearing resistance in 

[p2496] plate ():

[p2497] 7.3 Fin Plate Shear Capacities

[p2498] Gross shear: 

[p2499] .

[p2500] Net shear: 

[p2502] .

[p2503] Block tearing: 

[p2505] 7.4 Supporting C-Shaped Attachment Weld

[p2506] Parameters: 

[p2507] , , .

[p2508] Total credited length: 

[p2509] .

[p2510] Prescribed load line to weld centroid distance: 

[p2511] .

[p2512] Direct vertical shear per weld: 

[p2513] .

[p2514] Torsion moment: 

[p2515] .

[p2516] Weld section polar modulus 

[p2517] . Resultant stress satisfies:

[p2518] 7.5 C115 Conclusion

[p2519] All component checks for the double fin plate connection are fully verified.

[p2520] 8. Assessment C116: Equal Depth Moment Joint

[p2521] 8.1 Actions & Geometry

[p2522] Two S355 UB 610 × 229 × 125 beams (

[p2523] , , , ).

[p2524] , .

[p2525] Lever arm 

[p2526] .

[p2527] Flange design force:

[p2529] 8.2 Flange Welds

[p2530] Top flange: Full Penetration Butt Weld (FPBW) 

[p2531] 100% efficient 

[p2532] Bottom flange: Partial Penetration Butt Weld (PPBW), effective throat 

[p2533] , length .

[p2534] Throat area: 

[p2535] .

[p2536] Design resistance (matching S355 consumables, 

[p2537] ):

[p2539] 8.3 Fin Plate & Bolt Group (Shear Transfer)

[p2540] Fin plate: S355, 

[p2541] , depth .

[p2542] Bolts: 7 M20 Class 8.8 in single line at 

[p2543] pitch, .

[p2544] Outermost bolt force from 

[p2545] and :

[p2549] Fin plate gross, net shear, and block tearing resistances exceed 

[p2550] .

[p2551] 8.4 Supporting C-Shaped Weld Group

[p2552] Geometry: 

[p2553] , , , .

[p2554] Two weld groups share 

[p2555] each.

[p2556] Perpendicular distance to centroid: 

[p2557] .

[p2558] Interaction stress check satisfies:

[p2560] 8.5 C116 Conclusion

[p2561] Flange welds, fin plate, bolt group, and supporting C-welds are all verified.

[p2562] 9. Assessment C117: Unequal Depth Moment Joint with Connecting Plate

[p2563] 9.1 Actions & Geometry

[p2564] Secondary beam: S355 UB 356 × 171 × 67 (

[p2565] , , , ).

[p2566] Primary beam: S355 UB 533 × 210 × 92.

[p2567] Actions: 

[p2568] , .

[p2569] Lever arm 

[p2570] .

[p2571] 9.2 Bottom Connecting Plate & Weld Checks

[p2572] Bottom connecting plate matches secondary flange: 

[p2573] , .

[p2574] Section classification:

[p2576] Lower flange PPBW (

[p2577] , ):

[p2578] 9.3 Fin Plate & Bolt Group

[p2579] 3 M20 Class 8.8 bolts at 

[p2580] pitch, , .

[p2581] Direct shear: 

[p2582] .

[p2583] Rotation from 

[p2584] :

[p2587] 9.4 Supporting C-Shaped Weld Group

[p2588] , , , , .

[p2589] Shared shear: 

[p2590] per group. Stresses are well within allowable weld limits.

[p2591] 9.5 C117 Conclusion

[p2592] Connecting plate, flange welds, fin plate, bolt group, and supporting welds are verified.

[p2593] 10. Assessment C118: Truss Joint Welds & Chord Stiffeners

[p2594] 10.1 Geometry & Design Actions

[p2595] Diagonals: Two S355 UB 457 × 152 × 60 (

[p2596] , , , ).

[p2597] Tension force: 

[p2598] at to chord.

[p2599] Bottom chord: S355 UB 762 × 267 × 147 (

[p2600] , , ).

[p2601] Intermediate vertical load: 

[p2602] .

[p2603] Chord web transverse load per position: 

[p2604] .codeCode800 kN (Diagonal)                    \  60°                     \    ──────────────────\──────────────────  Chord Flange       │        │  Chord Web  │        │       │ Stiff. │             │ Stiff. │    ─────────────────────────────────────

[p2605] 10.2 Diagonal Flange Welds

[p2606] Force per flange: 

[p2607] .Fillet welds: .

[p2608] Outer weld length: 

[p2609] .

[p2610] Inner weld length (two sides of web): 

[p2611] .

[p2612] Total effective weld length: 

[p2613] .

[p2614] Resistance (

[p2615] ):

[p2617] 10.3 Diagonal Web Weld (Evaluated against full 800 kN)

[p2618] Two lines, each containing 

[p2619] , throat .Total weld length .

[p2620] 10.4 Chord Web Transverse Resistance & Stiffeners

[p2621] Transverse load 

[p2622] .

[p2623] Unstiffened chord web crushing/buckling resistance:

[p2625] Paired stiffeners: 

[p2626] with copes:.Effective cross-section including web (each side): .Buckling check over length :

[p2627] 10.5 C118 Conclusion

[p2628] Diagonal flange welds, separate web weld capacity, and stiffened chord web transverse resistance are verified.

[p2629] 11. Assessment C119: Haunched Moment Joint Shear Components

[p2630] 11.1 Problem Parameters & Actions

[p2631] Secondary: S355 UB 305 × 165 × 46 with haunch.

[p2632] , .

[p2633] Haunch web thickness 

[p2634] , clear web depth , panel length .

[p2635] 11.2 Haunch Web Shear Buckling Check (EN 1993-1-5 Section 5)

[p2636] Web aspect ratio 

[p2637] .Buckling coefficient:Critical shear stress:

[p2638] Normalized web slenderness:For non-rigid end post and ():Shear resistance of haunch web:

[p2640] 11.3 Lower Flange Weld Check

[p2641] Specified PPBW: effective throat 

[p2642] , width .

[p2643] Flange tension force from 

[p2644] over haunch depth :

[p2645] Weld throat area: 

[p2646] .

[p2647] Weld resistance:

[p2650] 11.4 Fin Plate & Supporting C-Weld

[p2651] 6 M20 Class 8.8 bolts at 

[p2652] pitch, , :

[p2653] C-shaped weld group (

[p2654] , , , ) carries shared within limits.

[p2655] 11.5 C119 Conclusion

[p2656] Haunch web shear buckling, lower flange weld, fin plate, and supporting welds are verified.

[p2657] 12. Assessment C121: Bracing Attachment in Tension

[p2658] 12.1 Problem Definition & Actions

[p2659] Diagonal brace: S355 UC 152 × 152 × 30.

[p2660] Applied axial tension: 

[p2661] at to horizontal.

[p2662] Connecting tab plate: S355, 

[p2663] , width .

[p2664] Gusset plate: S355, 

[p2665] .

[p2666] Fasteners: 6 M20 Class 8.8 bolts (3 rows 

[p2667] 2 columns), , .

[p2668] Tab edge distances: 

[p2669] , .

[p2670] Gusset edge distances: 

[p2671] , .

[p2672] 12.2 Bolt Shear & Bearing

[p2673] Single shear resistance per bolt: 

[p2674] .Total for 6 bolts: 

[p2675] Bearing on 

[p2677] tab plate (, ):

[p2680] 12.3 Tab Plate Tension Checks

[p2681] Gross section: 

[p2682] .

[p2683] Net section: 

[p2684] .

[p2686] Block tearing:

[p2690] 12.4 Tab-to-Brace Weld & Gusset Attachment Weld

[p2691] Tab-to-brace weld: Two 

[p2692] longitudinal lines + one transverse end line, .Total effective length .

[p2694] Gusset C-weld: 

[p2695] , , , .Full elastic vector interaction check verifies resistance against at .

[p2696] 12.5 C121 Conclusion

[p2697] All bracing attachment components (bolts, tab tension, block tearing, welds) are verified.

[p2698] 13. Assessment C122: Fin Plate Attachment Weld & Punching-Shear Hierarchy

[p2699] 13.1 Actions & Attachment Weld Verification

[p2700] Vertical shear: 

[p2701] , eccentricity .

[p2702] Two parallel vertical fillet welds, 

[p2703] each, throat , S275 steel ().

[p2704] Direct shear per weld line:

[p2706] Bending stress in weld throat from 

[p2707] :

[p2709] Von Mises equivalent stress (EN 1993-1-8 Cl. 4.5.3.2):

[p2712] Resistance check:

[p2715] 13.2 Punching-Shear Hierarchy Condition

[p2716] The 10 mm S275 fin plate meets the 10 mm S275 supporting stiffener wall normally.Per EN 1993-1-8 Table 7.14 / CIDECT rules:

[p2717] Yielding resistance of the connecting fin plate per unit length:

[p2719] Punching shear resistance of the supporting plate wall per unit length (two shear failure surfaces across wall thickness 

[p2720] ):

[p2721] Ratio / Hierarchy:

[p2722] Hierarchy Conclusion: Punching shear resistance of the supporting plate exceeds the tension yield resistance of the fin plate. Therefore, fin plate plastic yielding precedes punching shear failure of the supporting plate, ensuring a ductile failure hierarchy.

[p2723] 14. Assessment C123: Bottom-Flange PPBW & Web Shear with Access Cuts

[p2724] 14.1 Actions & Splice Distribution

[p2725] S355 UB 533 × 210 × 92 under moment reversal: 

[p2726] (bottom flange in tension), .

[p2727] Second moment of area distribution: Flanges carry 80.74%, Web carries 19.26%.

[p2729] 14.2 Bottom-Flange PPBW Verification

[p2730] Effective throat 

[p2731] , length .

[p2732] Specified weld metal is S275 (

[p2733] , ):

[p2734] Design resistance in transverse tension (EN 1993-1-8 Cl. 4.5.3.2):

[p2736] Verification:

[p2738] 14.3 Beam-Web Shear Resistance with Access Cuts

[p2739] Web thickness 

[p2740] , clear depth between fillets .

[p2741] Height of web between flange access cuts:

[p2743] Gross shear section:

[p2746] Net shear section crossed by 5 bolt holes (

[p2747] ):

[p2749] 14.4 C123 Conclusion

[p2750] The bottom-flange PPBW and the reduced beam-web shear section with access cuts are verified.

[p2751] 15. Assessment C124: Beam-to-Column Joint Resistance with Supplementary Column-Web Plate

[p2752] 15.1 Joint Geometry & Component Recalculation

[p2753] Column: S275 UKC 254 × 254 × 107 (

[p2754] , , , , , ).

[p2755] Beam: S275 UKB 533 × 210 × 92 (

[p2756] , ).

[p2757] Supplementary Plate: S275, 

[p2758] , , .Welded with perimeter fillets and infill vertical welds.

[p2759] Total effective web thickness:

[p2760] For , .

[p2761] 15.2 Recalculated Column-Web Components

[p2762] 15.2.1 Column Web Panel Shear Resistance (EN 1993-1-8 Cl. 6.2.6.1)Effective shear area:

[p2764] 15.2.2 Column Web Transverse Compression (Cl. 6.2.6.2)Given compression effective width 

[p2765] , :

[p2766] 15.2.3 Column Web Transverse Tension (Cl. 6.2.6.3)Using given effective widths 

[p2767] and :

[p2768] Row 1 (

[p2769] ):

[p2770] Rows 2 & 3 individual (

[p2771] ):

[p2772] Group 1+2 (

[p2773] ):

[p2774] Group 1+2+3 (

[p2775] ):The supplementary web plate makes column web tension completely non-critical.

[p2776] 15.3 Assembly of Bolt-Row Resistances

[p2777] Upstream given component limits:

[p2778] Row 1: Flange: 

[p2779] , End plate: , Web: .

[p2780] Row 2: Flange: 

[p2781] , End plate: , Beam web: .

[p2782] Check Group 1+2: Flange limit 

[p2783] ..

[p2784] Row 3: Flange: 

[p2785] , End plate: , Beam web: .

[p2786] Check Group 1+2+3: Flange limit 

[p2787] ..

[p2788] Check Group 2+3: Flange limit 

[p2789] , End plate limit , Beam web limit .(Satisfied).

[p2790] Total tension capacity:

[p2792] Web panel shear limit:

[p2793] Web panel shear governs the total force transferred!Adjusting Row 3 for shear panel limit:

[p2794] Final effective row forces:

[p2795] Row 1: 

[p2797] Row 2: 

[p2799] Row 3: 

[p2801] Sum: 

[p2802] .

[p2803] 15.4 Joint Moment Resistance (

[p2804] )Center of compression is at the center of the beam bottom flange.Lever arms to compression center:

[p2805] Beam depth 

[p2806] , bottom flange center is at 

[p2808] from bottom.

[p2809] Row 1 is 

[p2810] above top flange:

[p2811] Row 2 (

[p2812] below Row 1):

[p2813] Row 3 (

[p2814] below Row 2):Calculating total joint design moment resistance:

[p2816] Beam bending resistance limit check:

[p2818] 15.5 C124 Conclusion

[p2819] With the supplementary column web plate installed, the governing failure mode is column web panel shear (

[p2820] ), and the design moment resistance of the fixed joint is:

[p2821] Original batch context and references

[p2822] Original 24 cases

[p2823] Cases C001, C013, C014, C022, C024, C025, C026, C028, C029, C030, C031, C032, C033, C050, C051, C057, C059, C061, C062, C063, C075, C076, C078, C086

[p2824] Gemini_logic 24.docx

[p2825] Original 26 cases

[p2826] Cases C005, C007, C009, C011, C012, C015, C017, C019, C020, C027, C035, C038, C047, C048, C049, C052, C054, C058, C064, C065, C085, C088, C091, C094, C095, C096

[p2827] Gemini_logic 26.docx

[p2828] Eurocode Structural Design Verifications (Problems C005 to C096)

[p2829] New 24 cases

[p2830] Cases C002, C040, C087, C089, C101, C102, C103, C104, C093, C105, C106, C016, C046, C066, C107, C097, C055, C008, C006, C080, C003, C090, C079, C108

[p2831] Gemini_logic 24 new.docx

[p2832] Comprehensive Structural Engineering Design Verifications

[p2833] Design Basis: First-Generation Eurocodes (BS EN 1990, BS EN 1991, BS EN 1993 / EN 1993-1-1 to EN 1993-1-10, BS EN 1993-1-8, BS EN 1993-1-2), UK National Annexes, SCI Publications (P358, P362, P363, P385), and the Design Manual for Structural Stainless Steel (3rd Edition).

[p2834] Connection cases

[p2835] Cases C039, C041, C110, C111, C112, C114, C115, C116, C117, C118, C119, C121, C122, C123, C124

[p2836] conncetion 15 logic.docx

[p2837] Eurocode-Based Structural Assessment Report

[p2838] 16. Consolidated Summary Table of All Verified Components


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


Table 2


Assessment | Joint Type | Governing Component / Check | Demand ( /  / ) | Resistance ( /  / ) | Unity Ratio | Eurocode Status

C039 | Bolted Cover Splice | Flange Bolt Slip at SLS |  |  | 0.73 | Verified

C041 | Welded Beam-Column | Web Panel Shear / Stiffeners |  |  | 0.74 | Verified

C110 | Tension Rod Welds | Option 1 Flare Groove Weld |  |  | 0.90 | Verified

C111 | Turnbuckle Plate Joint | Single M24 Shear Plane |  |  | 0.59 | Verified

C112 | Stiffened Extended Fin | L-Section Nominal Yield Moment |  |  | 1.00 | Verified

C114 | Hybrid Beam Splice | Bolted Web Bolt Group Shear |  |  | 0.33 | Verified

C115 | Double Fin Plate | Critical Bolt Resultant Shear |  |  | 0.53 | Verified

C116 | Equal Depth Moment | Fin Plate Bolt Resultant Shear |  |  | 0.86 | Verified

C117 | Unequal Depth Moment | Secondary Flange PPBW |  |  | 0.33 | Verified

C118 | Truss Chord Joint | Diagonal Flange Fillet Welds |  |  | 0.85 | Verified

C119 | Haunched Moment Joint | Haunch Lower Flange PPBW |  |  | 0.75 | Verified

C121 | Tension Bracing Tab | Tab Plate Net Tension Rupture |  |  | 0.58 | Verified

C122 | Fin Weld & Punching | Fillet Welds / Hierarchy |  |  | 0.55 | Verified

C123 | Reversed Moment PPBW | Bottom Flange PPBW Tension |  |  | 0.46 | Verified

C124 | Web-Plated Joint | Governing Joint Moment  /  | — |  | — | Capacity Determined