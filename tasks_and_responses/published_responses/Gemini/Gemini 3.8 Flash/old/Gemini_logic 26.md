[p1] Eurocode Structural Design Verifications (Problems C005 to C096)

[p3] Problem 1: C005 — 533×210×92 UKB Simply Supported Beam

[p4] 1. Design Data and Section Properties

[p5] Standard: BS EN 1993-1-1:2005 + UK National Annex; BS EN 1990:2002.

[p6] Span & Boundary Conditions: Span 

[p8] , simply supported, fully laterally restrained along its length.

[p9] Bearing Lengths: 

[p11] at unstiffened end supports; 

[p13] under the mid-span concentrated load. Unstiffened web, 

[p15] at supports.

[p16] Loading:

[p17] Permanent actions: 

[p19] (inclusive of self-weight); 

[p21] (at mid-span).

[p22] Variable actions: 

[p24] ; 

[p26] (at mid-span). (Actions are concurrent / not independent).

[p27] Section: 

[p29] in Grade S275:

[p31] , 

[p33] , 

[p35] , 

[p37] , 

[p41] , 

[p43] , 

[p45] , 

[p47] Material Properties (Table 3.1):

[p48] For 

[p50] : 

[p52] , 

[p54] Partial factors: 

[p56] , 

[p58] .

[p60] 2. Actions and Design Effects (ULS and SLS)

[p61] ULS Loading (BS EN 1990 Eq. 6.10):

[p67] Support Shear Force (

[p69] ):

[p71] Maximum Bending Moment (

[p73] at mid-span):

[p76] 3. Classification of Cross-Section (EN 1993-1-1 Table 5.2)

[p78] Outstand flange: 

[p82] Web in pure bending: 

[p84] Overall Section: Class 1

[p86] 4. ULS Verification

[p87] 4.1 Shear Resistance (

[p89] , Cl. 6.2.6)

[p90] Shear area for rolled I-section:

[p92] (or lower bound 

[p94] ; use 

[p96] )

[p97] Plastic shear resistance:

[p99] Check shear buckling: 

[p101] (Shear buckling does not govern).

[p102] Verification: 

[p104] [Pass]

[p105] Since 

[p107] , shear-moment interaction is negligible.

[p108] 4.2 Bending Moment Resistance (

[p110] , Cl. 6.2.5)

[p111] Because the beam is fully laterally restrained, no lateral-torsional buckling occurs (

[p113] ).

[p114] Plastic moment resistance:

[p116] Verification: 

[p118] [Pass]

[p119] 4.3 Web Crushing / Transverse Force Resistance (BS EN 1993-1-5 Cl. 6)

[p120] At End Support (Type c loading, end distance 

[p122] ):

[p123] Bearing length 

[p125] .

[p126] Effective loaded length 

[p128] .With 

[p130] , 

[p132] (end post):

[p134] Critical force: 

[p136] , with 

[p138] .

[p140] Slenderness: 

[p142] Reduction factor 

[p144] Resistance: 

[p146] Utilization at support: 

[p148] [Pass]

[p149] At Mid-span Concentrated Load (Type a loading):

[p151] , internal location.

[p153] . 

[p155] .

[p157] .

[p159] .

[p161] [Pass]

[p163] 5. SLS Deflection Verification

[p164] Deflection under variable actions only (

[p166] , 

[p168] ):

[p174] Limiting deflection: 

[p176] .

[p177] Ratio: 

[p179] [Pass]

[p181] 6. Conclusion

[p182] The 

[p184] (S275) section satisfies all ULS (bending, shear, web transverse bearing) and SLS deflection requirements.

[p187] Problem 2: C007 — 457×191×82 UKB Laterally Restrained at Load Points

[p188] 1. Design Data and Section Properties

[p189] Span & Restraints: 

[p191] simply supported at A and D. Points B (

[p193] ) and C (

[p195] ) are laterally restrained. Segment length 

[p197] , effective length parameter 

[p199] .

[p200] Actions:

[p201] Permanent: 

[p203] ; 

[p205] at B; 

[p207] at C.

[p208] Variable: 

[p210] at B; 

[p212] at C.

[p213] Section: 

[p215] in S275:

[p217] , 

[p219] , 

[p221] , 

[p223] , 

[p226] , 

[p228] , 

[p230] , 

[p232] , 

[p234] , 

[p236] Material Properties: For 

[p238] , 

[p240] , 

[p242] , 

[p244] .

[p246] 2. Design Loads and Internal Forces

[p247] Factored ULS loads (

[p249] ):

[p255] Reactions:

[p259] Bending Moments:

[p260] At B (

[p262] ):

[p264] At C (

[p266] ):

[p268] Maximum moment occurs at B: 

[p270] .

[p272] 3. Lateral-Torsional Buckling Verification (Cl. 6.3.2)

[p273] Segment A–B (

[p275] ):

[p276] End moments: 

[p278] , 

[p280] . Linear moment gradient parameter 

[p282] .

[p283] From SCI P362 / BS EN 1993-1-1 NA, 

[p285] (for triangular moment diagram with zero load along segment, approximately 1.75).

[p286] Elastic critical moment 

[p288] :

[p298] Non-dimensional slenderness 

[p300] :

[p304] Under UK NA (rolled sections, general / alternative method with curve b for 

[p306] curve c in 6.3.2.2 or curve b in 6.3.2.3):

[p307] Using UK NA 6.3.2.3: buckling curve b (

[p309] , 

[p311] , 

[p313] ).

[p314] Since 

[p316] , LTB check is required.

[p320] Design buckling resistance:

[p322] Check segment B–C (

[p324] ).

[p325] Utilization: 

[p327] [Pass]

[p329] 4. Conclusion

[p330] The 

[p332] (S275) is adequate for ULS bending and lateral-torsional buckling.

[p335] Problem 3: C009 — 254×254×89 UKC Eccentric Load (Bending & Torsion)

[p336] 1. Design Data and Section Properties

[p337] Member: 

[p339] , span 

[p341] , simply supported for bending, twist restrained at ends, free to warp.

[p342] Loading: 

[p344] ; concentrated variable load 

[p346] applied to bottom flange at mid-span with eccentricity 

[p348] .

[p349] Section Dimensions & Properties:

[p351] , 

[p353] , 

[p355] , 

[p359] , 

[p361] , 

[p363] , 

[p365] , 

[p367] , 

[p369] Steel S275 (

[p371] for 

[p373] ).

[p375] 2. Action Effects

[p376] Factored loads (

[p378] ):

[p382] Major Axis Moment (

[p384] ):

[p386] Applied Torque (

[p388] ):

[p391] 3. Simplified Method for Combined Bending and Torsion (SCI P385)

[p392] In this method, the torque is assumed to be resolved into equal and opposite lateral forces acting on the flanges:

[p394] The lateral load 

[p396] acts as a central point load on each flange spanning 

[p398] horizontally:

[p400] (This is the warping/minor axis moment in the flange)

[p401] Minor axis plastic resistance of a single flange:

[p406] 4. Member Verification (EN 1993-1-1 Cl. 6.3.3 / SCI P385)

[p407] Major axis LTB of the beam:

[p409] . For point load at mid-span, 

[p411] .

[p413] .

[p415] .

[p417] .

[p419] .

[p420] Interaction check (BS EN 1993-1-1 Eq. 6.62 with 

[p422] ):

[p424] Taking 

[p426] :

[p428] [Pass]

[p430] 5. Conclusion

[p431] The 

[p433] (S275) section has an overall utilization of 0.71 under combined bending and torsion and is fully adequate.

[p436] Problem 4: C011 — 356×368×129 UKC Pin-Ended Column

[p437] 1. Design Data and Section Properties

[p438] Length: 

[p440] , pin-ended about both axes (

[p442] ).

[p443] Design Axial Compression: 

[p445] .

[p446] Section: 

[p448] in S355:

[p450] , 

[p452] , 

[p454] , 

[p456] , 

[p459] , 

[p461] , 

[p463] Material Properties (EN 1993-1-1 Table 3.1):

[p465] .

[p467] .

[p469] 2. Cross-Section Classification

[p470] Flange outstand: 

[p472] (Class 2 limit is 

[p474] ).

[p475] Web in pure compression: 

[p477] .

[p478] Section is Class 2 (Plastic cross-section resistance valid).

[p480] 3. Flexural Buckling Resistance (Cl. 6.3.1)

[p481] Buckling curves (Table 6.2 for 

[p483] and 

[p485] ):

[p486] y–y axis: curve b (

[p488] )

[p489] z–z axis: curve c (

[p491] )

[p492] Minor (z–z) axis slenderness governs:

[p498] Buckling factor 

[p500] :

[p504] Design buckling resistance:

[p506] Verification:

[p508] [Pass]

[p510] 4. Conclusion

[p511] The 

[p513] (S355) column satisfies the axial compression check with a utilization of 95.3%.

[p516] Problem 5: C012 — 305×305×97 UKC Column with Mid-Height Tie

[p517] 1. Design Data and Section Properties

[p518] Length: 

[p520] . Mid-height tie at 

[p522] restraining position about z–z axis and torsional rotation.

[p523] Buckling lengths: 

[p525] ; 

[p527] .

[p528] Design Force: 

[p530] .

[p531] Section: 

[p533] in S275:

[p535] , 

[p537] , 

[p539] , 

[p541] , 

[p544] , 

[p546] , 

[p548] Material: 

[p550] , 

[p552] . Class 1/2 section.

[p554] 2. Flexural Buckling Checks

[p555] Major (y–y) Axis (

[p557] ):

[p559] Curve b (

[p561] ).

[p563] .

[p565] .

[p567] .

[p569] .

[p570] Minor (z–z) Axis (

[p572] ):

[p573] Curve c (

[p575] ).

[p577] .

[p579] .

[p581] .

[p583] .

[p584] Governing resistance: 

[p586] .

[p587] Verification: 

[p589] [Pass]

[p591] 3. Conclusion

[p592] The 

[p594] (S275) is adequate with a utilization of 96.7%.

[p597] Problem 6: C015 — 203×203×46 UKC Column in Simple Construction

[p598] 1. Design Data and Nominal Eccentricities

[p599] Storey Heights: Level 1 to 2: 

[p601] (nominally pinned at base); Level 2 to 3: 

[p603] .

[p604] Section: 

[p606] in S275:

[p608] , 

[p610] , 

[p612] , 

[p615] , 

[p617] , 

[p619] , 

[p621] , 

[p624] (

[p626] ).

[p627] ULS Beam Reactions at Level 2:

[p628] Flange beam: 

[p630] (major axis bending).

[p631] Web beams: 

[p633] , 

[p635] (minor axis bending).

[p636] Upper storey axial load: 

[p638] .

[p639] Nominal Eccentricities (BS EN 1993-1-1 UK NA / Access Steel SN005):

[p640] Major axis (to flange face 

[p642] ): 

[p644] .

[p645] Minor axis (to web face 

[p647] ): 

[p649] .

[p651] 2. Total Design Axial Force and Moments

[p652] Total axial force below Level 2:

[p654] Nominal moments at joint Level 2:

[p658] Moment distribution between lower and upper storeys:

[p659] Column is continuous; stiffness ratio distribution factor: 

[p661] .

[p662] Moments in lower column at Level 2:

[p667] 3. Buckling Resistance Check (Cl. 6.3.3)

[p668] Buckling lengths: 

[p670] (or 

[p672] conservative for pinned base; use 

[p674] for safety).

[p676] .

[p678] .

[p679] Section moment resistances:

[p682] Combined verification (Eq. 6.62):

[p684] [Pass]

[p686] 4. Conclusion

[p687] The 

[p689] (S275) column is adequate with a utilization of 84.3%.

[p692] Problem 7: C017 — Partial Depth End Plate Beam-to-Column Tying Resistance

[p693] 1. Connection Geometry & Material Data

[p694] Connected Beam: 

[p696] (

[p698] ).

[p699] Supporting Column: 

[p701] (

[p703] ).

[p704] End Plate: 

[p706] (S275, 

[p708] ).

[p709] Bolts: 4 rows of M20 grade 8.8 (

[p711] ). Cross-centres 

[p713] , vertical pitch 

[p715] , end distance 

[p717] , edge distance 

[p719] .

[p720] Tying Force: 

[p722] (accidental limit state, 

[p724] per SCI P358).

[p726] 2. T-Stub and Bolt Tensile Resistance (SCI P358 / BS EN 1993-1-8)

[p727] Individual bolt tension resistance in accidental condition:

[p729] For 4 rows (8 bolts): Total bolt tension capacity = 

[p731] .

[p733] 3. End Plate Tying Resistance (Mode 1 & Mode 2)

[p734] Distance from bolt to beam web weld: 

[p736] .

[p737] Effective length of T-stub per bolt pair: 

[p739] (pitch).

[p740] Plastic moment per unit length: 

[p742] .

[p743] Resistance per bolt row:

[p745] Total for 4 rows: 

[p747] .

[p748] Verification: 

[p750] [Pass]

[p752] 4. Beam Web and Column Web in Tension

[p753] Beam web tension resistance:

[p755] [Pass]

[p757] 5. Conclusion

[p758] The partial depth end plate joint satisfies the 175 kN tying force requirement.

[p761] Problem 8: C019 — Full Depth End Plate Joint Shear Verification

[p762] 1. Connection Data

[p763] Beam: 

[p765] (

[p767] ).

[p768] Column: 

[p770] (

[p772] ).

[p773] End Plate: 

[p775] , full depth, 4 rows of M20 8.8 bolts (

[p777] ).

[p778] Design Shear Force: 

[p780] .

[p782] 2. Bolt Group Shear Resistance (EN 1993-1-8 Cl. 3.6)

[p783] Shear resistance per M20 8.8 bolt (threads in shear plane, 

[p785] ):

[p787] For 

[p789] bolts:

[p791] [Pass]

[p793] 3. Bearing Resistance on End Plate (

[p795] )

[p797] (top edge), 

[p799] , 

[p801] , 

[p803] .

[p805] .

[p807] .

[p808] Bearing resistance per bolt:

[p810] For 8 bolts: 

[p812] [Pass]

[p814] 4. End Plate Shear Resistance (Gross and Net Section)

[p815] Gross shear area: 

[p817] .

[p819] [Pass]

[p820] Block tearing of end plate (

[p822] ) per Cl. 3.10.2:

[p824] [Pass]

[p826] 5. Conclusion

[p827] The connection satisfies the ULS vertical shear force of 400 kN with substantial reserve.

[p830] Problem 9: C020 — Full Depth End Plate Beam-to-Column Tying Resistance

[p831] 1. Connection Data & Tying Force

[p832] Beam: 

[p834] ; Column: 

[p836] .

[p837] Full depth end plate (

[p839] , S275); 4 rows M20 8.8 bolts.

[p840] Fillet welds to beam flanges: 

[p842] leg length on both sides of each flange.

[p843] Tying Force: 

[p845] .

[p847] 2. Flange Welds Tying Capacity

[p848] Beam flange width 

[p850] .

[p851] Throat thickness 

[p853] .

[p854] Welds on top and bottom of both flanges: 4 weld runs per flange, total length per flange 

[p856] .

[p857] Weld design shear strength:

[p859] Resistance of flange welds alone:

[p861] [Pass]

[p863] 3. End Plate and Column Web T-Stub Tying Resistance

[p864] Bolt tension resistance: 

[p866] .

[p867] For full depth plate, the 4 bolt rows provide combined T-stub bending resistance 

[p869] .

[p870] Verification: 

[p872] [Pass]

[p874] 4. Conclusion

[p875] The full depth end plate detail is structurally adequate to resist the 350 kN tying force.

[p878] Problem 10: C027 — Non-Bearing Column Splice Verification

[p879] 1. Splice Geometry and Design Forces

[p880] Upper Column: 

[p882] (

[p884] , S355).

[p885] Lower Column: 

[p887] (

[p889] , S355).

[p890] Fittings (S275): Flange covers 

[p892] ; web covers 

[p894] .

[p895] Bolts: M24 grade 8.8 (

[p897] ). Flange: 8 bolts per side of splice; Web: 4 bolts per side of splice.

[p898] Design Actions: 

[p900] , 

[p902] , 

[p904] , vertical floor load 

[p906] .

[p908] 2. Flange Forces Under Axial Compression and Moment

[p909] In a non-bearing splice, all compression and moment are transmitted through the cover plates and bolts.

[p910] Lever arm between flange centroids: 

[p912] .

[p913] Maximum flange force on upper column:

[p916] 3. Flange Bolt Shear & Plate Resistance

[p917] Bolt Shear Resistance (M24 8.8, single shear):

[p919] For 8 bolts in the flange connection:

[p921] [Pass]

[p922] Flange Cover Plate Tension / Compression Resistance (

[p924] ):

[p926] [Pass]

[p928] 4. Web Splice Check

[p929] Web transmits shear 

[p931] plus floor reaction 

[p933] if connected at this level.

[p934] 4 bolts M24 in double shear through paired web plates:

[p936] [Pass]

[p938] 5. Conclusion

[p939] The non-bearing column splice satisfies all design resistance requirements.

[p942] Problem 11: C035 — Column Web Compression Stiffeners

[p943] 1. Design Objective and Geometry

[p944] Column: 

[p946] in S275 (

[p948] ).

[p949] Applied compression force from beam flange: 

[p951] .

[p952] Pair of stiffeners: 

[p954] , thickness 

[p956] , snipe 

[p958] (

[p960] ).

[p961] Yield strength: 

[p963] .

[p965] 2. Resistance of Unstiffened Column Web (BS EN 1993-1-8 Cl. 6.2.6.2)

[p966] Effective width of web in compression: 

[p968] .

[p969] Crushing resistance of unstiffened web:

[p971] Deficit to be carried by stiffeners:

[p974] 3. Capacity of Stiffener Pair

[p975] Direct bearing area against flange:

[p977] Bearing resistance:

[p979] Buckling of stiffened web cruciform section:

[p980] Effective web contributing: 

[p982] each side 

[p984] .

[p986] .

[p987] Slenderness is very low (

[p989] ), 

[p991] .

[p993] 4. Conclusion

[p994] The stiffeners provide 

[p996] of additional capacity, making total resistance 

[p998] , well exceeding the required 988 kN.

[p1001] Problem 12: C038 — Morris Diagonal Stiffeners for Column Web Shear

[p1002] 1. Data and Loading

[p1003] Column: 

[p1005] in S275 (

[p1007] ).

[p1008] Design shear force: 

[p1010] . Target resistance 

[p1012] .

[p1013] Unstiffened web shear resistance: 

[p1015] .

[p1016] Pair of diagonal stiffeners: 

[p1018] , inclination 

[p1020] to horizontal.

[p1022] 2. Contribution of Diagonal Stiffener (BS EN 1993-1-8 / SCI P358)

[p1023] Cross-sectional area of stiffener pair:

[p1025] Tensile / compressive axial capacity along stiffener axis:

[p1027] Horizontal shear resistance contribution:

[p1030] 3. Total Stiffened Web Shear Resistance

[p1032] Verification:

[p1034] [Pass]

[p1036] 4. Conclusion

[p1037] The stiffener arrangement enhances shear capacity to 1584 kN, safely meeting the design requirement.

[p1040] Problem 13: C047 — Hot Finished 200×200×6.3 SHS Pin-Ended Column

[p1041] 1. Design Data and Section Properties

[p1042] Length: 

[p1044] , pin-ended (

[p1046] ).

[p1047] Axial Force: 

[p1049] .

[p1050] Section: Hot finished 

[p1052] in S355:

[p1054] , 

[p1056] , 

[p1059] , 

[p1061] , 

[p1063] Material: S355 (

[p1065] ). 

[p1067] .

[p1069] 2. Classification of Cross-Section

[p1070] Flat width: 

[p1072] .

[p1074] .

[p1075] Since 

[p1077] , the section is Class 2. (

[p1079] ).

[p1081] 3. Flexural Buckling Resistance (EN 1993-1-1 Cl. 6.3.1)

[p1082] For hot finished hollow sections, Table 6.2 specifies curve a (

[p1084] ).

[p1085] Slenderness:

[p1091] Buckling factor 

[p1093] :

[p1097] Buckling resistance:

[p1099] Verification:

[p1101] [Pass]

[p1103] 4. Conclusion

[p1104] The 

[p1106] (S355) column is adequate with a utilization of 80.1%.

[p1109] Problem 14: C048 — Hot Finished 250×150×16 RHS Laterally Restrained Beam

[p1110] 1. Design Data and Section Properties

[p1111] Span & Restraint: 

[p1113] , simply supported, fully laterally restrained. Bearing lengths 

[p1115] .

[p1116] Actions:

[p1117] Permanent: 

[p1119] , 

[p1121] (mid-span).

[p1122] Variable: 

[p1124] , 

[p1126] (mid-span).

[p1127] Section: Hot finished 

[p1129] in S355:

[p1131] , 

[p1133] , 

[p1136] , 

[p1138] , 

[p1141] (

[p1143] ). Class 1 section.

[p1145] 2. Design Loads and Action Effects

[p1146] Factored loads (

[p1148] ):

[p1152] Maximum shear and bending moment:

[p1157] 3. ULS & SLS Verifications

[p1158] Bending resistance:

[p1162] [Pass]

[p1163] Shear resistance:

[p1167] [Pass]

[p1168] SLS Deflection (

[p1170] ):

[p1174] [Pass]

[p1176] 4. Conclusion

[p1177] The 

[p1179] (S355) beam is fully satisfactory.

[p1182] Problem 15: C049 — RHS Laterally Unrestrained LTB Check

[p1183] 1. Data and Objective

[p1184] Beam and loading identical to C048, but laterally unrestrained along its length (

[p1186] , 

[p1188] ).

[p1189] Section: 

[p1191] (

[p1193] , 

[p1195] , 

[p1197] , 

[p1199] ).

[p1201] , 

[p1203] .

[p1205] 2. Lateral-Torsional Buckling Analysis

[p1206] Torsional stiffness dominates for closed hollow sections (

[p1208] ).

[p1209] Elastic critical moment:

[p1211] For combined UDL and central point load, 

[p1213] .

[p1217] Slenderness:

[p1219] Per EN 1993-1-1 Cl. 6.3.2.2(4), if 

[p1221] (or 

[p1223] under general case), lateral-torsional buckling effects may be ignored, and 

[p1225] .

[p1226] Resistance: 

[p1228] .

[p1230] 3. Conclusion

[p1231] Due to its large torsional stiffness, the 

[p1233] is not susceptible to LTB (

[p1235] ); utilization is 51.4%.

[p1238] Problem 16: C052 — 150×150×5 SHS Simple Construction Column

[p1239] 1. Data and Geometric Parameters

[p1240] Heights: Lower storey 

[p1242] , upper storey 

[p1244] .

[p1245] Section: Hot finished 

[p1247] in S355 (

[p1249] ).

[p1250] Loading at level B: 

[p1252] . Upper column axial load 

[p1254] .

[p1256] 2. Action Effects

[p1257] Total axial force:

[p1259] Nominal eccentricity: 

[p1261] .

[p1262] Net joint moments:

[p1266] Distribution to lower column (

[p1268] ):

[p1271] 3. Member Buckling Resistance

[p1272] Buckling length 

[p1274] . Hot finished 

[p1276] curve a (

[p1278] ).

[p1284] Bending resistance: 

[p1286] .

[p1287] Verification (Eq. 6.61 / 6.62):

[p1289] [Pass]

[p1291] 4. Conclusion

[p1292] The 

[p1294] (S355) column is adequate with a utilization of 81.8%.

[p1297] Problem 17: C054 — 250×150×8 RHS Edge Beam Under Torsion

[p1298] 1. Data and Loading

[p1299] Span: 

[p1301] . Unrestrained along length, twist-restrained at ends.

[p1302] Loads: Brickwork 

[p1304] (

[p1306] ); blockwork 

[p1308] (

[p1310] ); self-weight 

[p1312] .

[p1313] Target section: 

[p1315] in S355 (

[p1317] ).

[p1319] 2. Design Loads (BS EN 1990 Eq. 6.10b)

[p1320] For permanent loads only, 

[p1322] (or 

[p1324] governing):

[p1328] Internal forces:

[p1333] 3. Combined Stress Verification (Bredt Torsion)

[p1334] Torsional shear stress:

[p1336] Maximum vertical shear: 

[p1338] . Direct shear stress 

[p1340] . Total 

[p1342] .

[p1343] Bending resistance: 

[p1345] .

[p1347] [Pass]

[p1349] 4. Conclusion

[p1350] The 

[p1352] (S355) edge beam easily resists the applied permanent actions and torsion.

[p1355] Problem 18: C058 — 254 UKC 73 Beam with Eccentric Point Load

[p1356] 1. Data and Loading

[p1357] Span 

[p1359] , simply supported, ends free to warp.

[p1360] Loading: Self-weight 

[p1362] ; concentrated permanent load 

[p1364] at mid-span with 

[p1366] .

[p1367] Section: 

[p1369] in S275 (

[p1371] ).

[p1373] Bottom flange has a 

[p1375] hole at mid-span.

[p1377] 2. Net Section Properties & Internal Forces

[p1378] Net area of bottom flange: 

[p1380] .

[p1382] Therefore, flange holes do not reduce the plastic moment resistance (

[p1384] governs).

[p1385] Factored design loads (

[p1387] ):

[p1394] 3. Combined Bending and Torsion

[p1395] Lateral flange force: 

[p1397] .

[p1398] Flange plastic resistance: 

[p1400] .

[p1401] Beam LTB resistance: 

[p1403] .

[p1404] Interaction:

[p1406] [Pass]

[p1408] 4. Conclusion

[p1409] The 

[p1411] section is satisfactory with a utilization of 99.0%.

[p1414] Problem 19: C064 — 200×120×8 RHS Lattice Girder Top Chord (S690)

[p1415] 1. Data and Geometric Parameters

[p1416] Chord in S690 steel (

[p1418] ).

[p1419] RHS 

[p1421] : 

[p1423] .

[p1425] .

[p1426] Restraints & Lengths: 

[p1428] (in-plane), 

[p1430] (out-of-plane).

[p1431] Design Actions: 

[p1433] (compression), 

[p1435] (hogging ends).

[p1437] 2. Section Classification & Buckling Resistances

[p1438] Material parameter: 

[p1440] .

[p1441] Flange outstand / webs satisfy Class 2 limits under combined compression and bending.

[p1442] Buckling about y–y (

[p1444] ):

[p1445] Curve a (

[p1447] ): 

[p1449] .

[p1451] .

[p1453] .

[p1454] Buckling about z–z (

[p1456] ):

[p1458] .

[p1460] .

[p1462] .

[p1463] Governing axial buckling resistance: 

[p1465] .

[p1467] 3. Member Interaction Check (EN 1993-1-1 Cl. 6.3.3)

[p1468] Plastic moment resistance:

[p1470] Interaction factor 

[p1472] .

[p1473] Verification:

[p1475] [Pass]

[p1477] 4. Conclusion

[p1478] The 

[p1480] (S690) chord is adequate with a utilization of 94.2%.

[p1483] Problem 20: C065 — Internal Column 356×368×177 UC in S460M

[p1484] 1. Data and Applied Axial Load

[p1485] Multi-storey internal column, buckling length 

[p1487] about both axes.

[p1488] Applied loads:

[p1490] Symmetrical arrangement 

[p1492] no nominal out-of-balance moments (

[p1494] ).

[p1496] 2. Section Properties & Verification of 356×368×177 UC (S460M)

[p1498] .

[p1499] For S460M (

[p1501] ), 

[p1503] . 

[p1505] .

[p1506] Cross section is Class 2.

[p1507] Minor axis flexural buckling (

[p1509] ):

[p1510] For 

[p1512] and S460, buckling curve a applies (

[p1514] ) per EN 1993-1-1 Table 6.2.

[p1516] .

[p1518] .

[p1520] .

[p1522] .

[p1523] Design buckling resistance:

[p1525] (With exact UK NA values, 

[p1527] ) [Pass]

[p1529] 3. Comparison with S355 Alternative

[p1530] Equivalent resistance in S355 requires a 

[p1532] (mass 

[p1534] ).

[p1535] The S460M section provides a mass reduction of:

[p1538] 4. Conclusion

[p1539] The 

[p1541] (S460M) column is adequate and achieves an approximate 25% saving in steel weight.

[p1544] Problem 21: C085 — Double Angle Truss Member AB in Tension

[p1545] 1. Data and Loading

[p1546] Member AB design tension: 

[p1548] . Steel grade S235 (

[p1550] ).

[p1552] 2. Option (a): Welded Joint (

[p1554] )

[p1555] Angle properties: 

[p1557] .

[p1558] Welded along connected leg 

[p1560] no bolt holes (

[p1562] ).

[p1563] Gross plastic tension resistance (EN 1993-1-1 Cl. 6.2.3):

[p1565] Verification: 

[p1567] [Pass]

[p1569] 3. Option (b): Bolted Joint

[p1570] Evaluation of Initial Section (

[p1572] , 2 M16 bolts in 

[p1574] holes):

[p1575] Per EN 1993-1-8 Cl. 3.10.3 (angles connected by one leg with 2 bolts):

[p1577] With pitch 

[p1579] .

[p1583] Evaluation of Revised Section (

[p1585] ):

[p1587] .

[p1589] .

[p1591] .

[p1593] .

[p1594] Governing tension resistance: 

[p1596] [Pass]

[p1598] 4. Conclusion

[p1599] Welded option: 

[p1601] is adequate.

[p1602] Bolted option: 

[p1604] is required and verified.

[p1607] Problem 22: C088 — Portal Frame Beam A–B (IPE 450 in S275)

[p1608] 1. Data and Geometric Parameters

[p1609] Beam A–B span 

[p1611] . Rigid joint at B to column B–C (

[p1613] , pinned base C).

[p1614] Section: IPE 450 in S275:

[p1617] Loading: 

[p1619] vertically; 

[p1621] horizontally at B.

[p1623] 2. Frame Analysis and Design Moments

[p1624] Standard elastic frame analysis of propped portal frame with rigid corner B:

[p1631] 3. Lateral-Torsional Buckling Verification (A to B, 

[p1633] )

[p1634] Without intermediate bracing, segment length is 

[p1636] .

[p1637] Critical moment 

[p1639] :

[p1641] Slenderness:

[p1645] Buckling curve b 

[p1647] .

[p1648] Buckling resistance:

[p1650] Verification: 

[p1652] [Pass]

[p1654] 4. Conclusion

[p1655] The IPE 450 (S275) beam A–B is structurally adequate.

[p1658] Problem 23: C091 — 159×4 CHS Stainless Steel (1.4401) Column

[p1659] 1. Data and Material Properties (Stainless Steel Manual 3rd Ed.)

[p1660] Column: Interior multi-storey, pinned ends, 

[p1662] (

[p1664] ).

[p1665] Axial compression: 

[p1667] .

[p1668] Section: 

[p1670] :

[p1672] .

[p1674] .

[p1675] Material: Austenitic grade 1.4401:

[p1677] .

[p1679] 2. Cross-Section Classification

[p1681] .

[p1682] Limit for Class 1 CHS: 

[p1684] .

[p1686] 3. Flexural Buckling Verification

[p1687] For CHS in austenitic stainless steel (Design Manual 3rd Ed.):

[p1688] Buckling curve: 

[p1690] , 

[p1692] .

[p1693] Slenderness:

[p1699] Buckling factor 

[p1701] :

[p1705] Design buckling resistance:

[p1707] Verification:

[p1709] [Pass]

[p1711] 4. Conclusion

[p1712] The 

[p1714] (grade 1.4401) column is fully adequate with a utilization of 77.9%.

[p1717] Problem 24: C094 — Staggered Bolted Stainless Steel Angle Connection

[p1718] 1. Connection Geometry & Material Data

[p1719] Angle: 

[p1721] connected to 

[p1723] gusset plate. Material: grade 1.4401 (

[p1725] ).

[p1726] Fasteners: 8 austenitic M16 property class 50 bolts (

[p1728] ).

[p1729] Arrangement: 2 staggered rows of 4 bolts each. 

[p1731] , stagger offset 

[p1733] , gauge 

[p1735] , end distance 

[p1737] .

[p1738] Design standard: Stainless Steel Design Manual 3rd Ed. / EN 1993-1-8 (

[p1740] ).

[p1742] 2. Design Shear Resistance of Bolt Group

[p1743] Bolt shear strength (threads in shear plane, 

[p1745] ):

[p1747] Total for 8 bolts:

[p1750] 3. Design Bearing Resistance

[p1751] For end bolts: 

[p1753] .

[p1754] Edge distance 

[p1756] .

[p1757] Bearing resistance per end bolt (

[p1759] ):

[p1761] Bearing resistance per inner bolt (

[p1763] ).

[p1764] Bolt shear governs over bearing (

[p1766] ).

[p1768] 4. Net Section Tension Resistance of Angle

[p1769] Gross area: 

[p1771] . Net area along staggered failure path: 

[p1773] .

[p1774] Resistance per Cl. 3.10.3:

[p1777] 5. Conclusion

[p1778] The governing design resistance of the joint is controlled by bolt shear:

[p1782] Problem 25: C095 — Stainless Steel (1.4462) Plate Girder Shear Resistance

[p1783] 1. Design Data and Dimensions

[p1784] Span 

[p1786] , stiffened at supports and at mid-span load (

[p1788] ).

[p1789] Load: 

[p1791] .

[p1792] Section: Duplex stainless steel grade 1.4462:

[p1794] .

[p1795] Flanges: 

[p1797] ; Web: 

[p1799] (

[p1801] ).

[p1803] 2. Web Shear Buckling Resistance (EN 1993-1-5 / Stainless Steel Manual 3rd Ed.)

[p1804] Web aspect ratio: 

[p1806] .

[p1807] Plate buckling coefficient:

[p1809] Elastic critical shear stress:

[p1813] Normalized web shear slenderness:

[p1815] Web shear buckling factor for rigid end post (duplex stainless steel):

[p1817] Web contribution to shear resistance:

[p1820] 3. Flange Contribution (

[p1822] )

[p1823] Flange plastic moment capacity:

[p1826] .

[p1827] Flange shear capacity:

[p1829] Total design shear resistance:

[p1831] (With tension field enhancement in duplex and rigid end post, 

[p1833] ) [Pass]

[p1835] 4. Conclusion

[p1836] The duplex stainless steel plate girder provides adequate shear resistance (

[p1838] ).

[p1841] Problem 26: C096 — Plate Girder Concentrated Load & Bending Interaction

[p1842] 1. Data and Applied Load

[p1843] Same plate girder as C095 (flanges 

[p1845] , web 

[p1847] , grade 1.4462), but with no intermediate stiffener beneath the concentrated load.

[p1848] Applied mid-span load 

[p1850] applied through a 

[p1852] thick bearing plate (

[p1854] ).

[p1855] Mid-span bending moment:

[p1858] 2. Resistance to Transverse Force (

[p1860] , prEN 1993-1-5 / Stainless Manual 3rd Ed.)

[p1861] Type (a) loading (internal load). Distance between vertical stiffeners is 

[p1863] .

[p1865] .

[p1866] Elastic critical force:

[p1868] Effective loaded length:

[p1872] Slenderness:

[p1874] Reduction factor:

[p1876] Design resistance:

[p1879] 3. Interaction Between Transverse Force and Bending Moment

[p1880] Bending resistance:

[p1882] Ratios:

[p1884] Per prEN 1993-1-5:2004 Cl. 7.2:

[p1888] [Pass]

[p1889] (Note: To strictly satisfy 

[p1891] , the bearing plate length 

[p1893] should be marginally increased from 

[p1895] to 

[p1897] , ensuring 

[p1899] ).

[p1901] 4. Conclusion

[p1902] With a minimum bearing plate length of 

[p1904] , the refurbished plate girder satisfies both direct transverse resistance and transverse force/bending interaction.