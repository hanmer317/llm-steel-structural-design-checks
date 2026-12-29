[p1] LLM response for case C001

[p2] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)

[p3] 1. Verification Route & Standard References

[p4] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).

[p5] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (

[p6] Geometry & Loading: Central point load End restraint at bottom flange only.

[p7] 2. Detailed Calculations

[p8] 2.1 Section & Material Properties

[p9] Profile: 305 x 165 x 46 UKB

[p12] Plastic Section Modulus 

[p13] Second Moment of Area 

[p14] Torsion constant 

[p15] Yield strength 

[p16] 2.2 Design Bending Moment

[p17] For a simply supported beam with a central point load 

[p19] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)

[p20] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter Load height factor 

[p21] Elastic Critical Moment M cr : Using standard formulations for central point load (

[p23] … Substituting values gives ,1 ≈138.5 kNm.

[p24] Non-dimensional Slenderness 

[p25] LT :

[p28] LTB Resistance  (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (

[p30] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 

[p31] Verification:

[p33] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)

[p34] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (Effective length factor increases by destabilizing factor 20% (

[p35] Elastic Critical Moment ,2 : Accounting for positive y g : ,2 ≈64.2 kNm.

[p36] Non-dimensional Slenderness 

[p37] LT :

[p40] LTB Resistance  :

[p42] Verification:

[p44] 3. Conclusion

[p45] Case 1 (Bottom Flange Loading): Utilization ratio 91.7%≤100%. The member is ADEQUATE.

[p46] Case 2 (Top Flange Loading): Utilization ratio 155%>100%. Destabilizing effect reduces capacity significantly; member is INADEQUATE. Top flange requires lateral restraint or profile size must be increased.

[p47] LLM response for case C013

[p48] C013  Column Combined Bending and Compression Verification (203×203×46 UKC, S275)

[p49] 1. Design Verification Route & Standards

[p50] Design Standard: BS EN 1993-1-1:2005 (Eurocode 3) & UK National Annex.

[p51] Member: 203 × 203 × 46 UKC, Steel Grade S275 (

[p52] Member Length & Buckling Lengths: 

[p53] Design Actions:

[p54] Axial Compression: 

[p55] Bending Moment (Major y-y): Linear 0→30 kNm, 

[p56] Bending Moment (Minor z-z): Linear 0→1 kNm, 

[p57] 2. Detailed Verification Steps

[p58] 2.1 Section and Material Properties

[p59] Dimensions: 

[p60] Gross Area: 

[p61] Plastic Section Modulus: 

[p62] Radii of Gyration: 

[p63] E-modulus: 

[p64] 2.2 Cross-Section Classification (BS EN 1993-1-1 Cl. 5.5)

[p65] Outstand Flange (Compression):

[p67] c/

[p68] Class 1 limit: 9

[p69] Web (Combined Compression & Major Bending):

[p70] d/

[p71] Conclusion: Cross-section is Class 1.

[p72] 2.3 Partial Resistance Factors (BS EN 1993-1-1 NA.2.20) 

[p74] 2.4 Cross-Section Resistance (BS EN 1993-1-1 Cl. 6.2)

[p75] Axial Resistance:

[p78] Plastic Moment Resistance:

[p80] applies:

[p83] 2.5 Member Stability Verification (BS EN 1993-1-1 Cl. 6.3.3 & Annex B)

[p84] Flexural Buckling Resistance ( ):

[p86] Major axis y-y: 

[p88] Minor axis z-z: 

[p90] Af y /

[p91] Interaction Factors  , , , (Method 2 / Annex B):

[p92] Linear moment gradient 0→M⟹

[p94] Stability Interaction Equations (Eq. 6.61 & 6.62):

[p95] Major axis interaction (Eq. 6.61):

[p98] 3. Engineering Conclusion

[p99] Maximum utilization ratio is 99.0% (governed by Eq. 6.62 for minor-axis flexural buckling combined with bending).

[p100] The 203 × 203 × 46 UKC column in Grade S275 is ADEQUATE.

[p101] LLM response for case C014

[p102] C014  Beam-Column Member Stability Verification (457×191×67 UKB, S355)

[p103] 1. Design Verification Route & Standards

[p104] Design Standard: BS EN 1993-1-1:2005 & UK NA.

[p105] Member: 457 × 191 × 67 UKB, Grade S355 (

[p106] Geometry: Total 

[p107] Design Actions:

[p108] Axial Compression force: 

[p109] Concentrated Load at mid-span: 

[p110] Uniformly Distributed Load: 

[p111] 2. Detailed Verification Steps

[p112] 2.1 Design Bending Moment and Shear Force

[p113] Max Mid-span Bending Moment ( ):

[p115] 2.2 Section Properties & Classification

[p116] Properties: 

[p118] Flange Check: c/

[p119] Web Check (Compression + Bending): Web is under combined action, stress ratio >0.5⟹ Class 1.

[p120] 2.3 Resistance Checks Shear Resistance (V c,Rd

[p125] 2.4 Member Buckling Verification (Cl. 6.3.3) Flexural Buckling:

[p126] Major Axis (

[p127] Minor Axis (

[p129] Lateral-Torsional Buckling (M b,Rd for segment A-B, 

[p130] For 3.0 m unrestrained segment, Elastic Critical Moment  ≈650 kNm.

[p133] Curve b (

[p135] Interaction Factor Verification (Eq. 6.61 & 6.62):

[p137] Combined interaction value:

[p139] 3. Engineering Conclusion

[p140] All ULS cross-section and member stability checks are satisfied (Max utilization ratio ≈91.0%).

[p141] The 457 × 191 × 67 UKB section in S355 is ADEQUATE.

[p142] LLM response for case C022

[p143] C022  Fin Plate Beam-to-Column Connection Tying Force Check

[p144] 1. Connection Parameters & Design Actions Design Action: Tying Force 

[p146] Components:

[p147] Fin Plate: 100×10 mm in S275 steel (

[p148] Bolts: 4 No. M20, Grade 8.8 (

[p149] Supported Beam: 406 × 178 × 74 UKB, S275 (

[p150] Column: 305 × 305 × 137 UKC, S275 (

[p151] Welds: 8 mm leg length fillet welds (a≈0.7×

[p152] Geometry: Vertical bolt spacing 

[p153] 2. Detailed Verification Steps (BS EN 1993-1-8 / SCI P358)

[p154] 2.1 Bolt Group Shear / Tension Resistance

[p155] Under tying action, bolts are subjected to shear in single shear:

[p157] 2.2 Fin Plate Tension & Bearing Resistance

[p158] Gross Tensile Resistance of Fin Plate:

[p163] 2.3 Supported Beam Web Tying Resistance Web Bearing (

[p165] 2.4 Weld and Column Web Verification

[p166] Fillet Welds (

[p168] 3. Engineering Conclusion

[p169] The fin plate connection easily satisfies all tying requirements (

[p170] The connection is ADEQUATE.

[p171] LLM response for case C024

[p172] C024  Beam-to-CHS Column Fin Plate Connection Checks

[p173] 1. Connection Parameters & Design Actions

[p174] Column: 244.5×12.5 CHS, S355 (

[p175] Left Connection:

[p176] Beam: 406 × 178 × 74 UKB, S275.

[p177] Actions: Shear 

[p178] Fin Plate: 100×10 mm, S275; 4 No. M20 Grade 8.8 bolts in 1 vertical line.

[p179] Right Connection:

[p180] Beam: 533 × 210 × 92 UKB, S275.

[p181] Actions: Shear 

[p182] Fin Plate: 160×10 mm, S275; 10 No. M20 Grade 8.8 bolts in 2 vertical lines.

[p183] 2. Detailed Verification Steps

[p184] 2.1 Left Connection Checks (V Ed

[p186] Fin Plate Gross & Net Shear/Tension:

[p187] Plate height 

[p189] Tying Force Check:

[p190] Net tension 

[p191] 2.2 Right Connection Checks (V Ed

[p193] Single 

[p194] Total 

[p196] Fin Plate Tension / Bearing (10 Bolts):

[p198] CHS Wall Punching Shear & Local Bending Resistance:

[p199] Wall 

[p200] According to EN 1993-1-8 / CIDECT Design Guides:

[p201] Local Yielding of CHS Wall under tension/shear:

[p203] 3. Engineering Conclusion

[p204] Both left and right fin-plate connections to the 244.5×12.5 CHS column satisfy all ULS shear, tying, bolt-group, and local CHS wall strength criteria.

[p205] The connection design is ADEQUATE.

[p206] LLM response for case C025

[p207] C025  Column Bearing Splice Check under Compression & Minor Moment (254 UKC to 305 UKC)

[p208] 1. Connection Parameters & Design Actions

[p209] Upper Column: 254 × 254 × 73 UKC (

[p210] Lower Column: 305 × 305 × 97 UKC (

[p211] Steel Grade: S275 (

[p212] Connection Type: Direct Bearing Splice with Divider Plate (Thickness 

[p213] Design Actions:

[p214] Axial Axial Compression: 

[p215] Minor Axis Moment: 

[p216] Major Axis Moment: 

[p217] Major Shear Force: 

[p218] 2. Detailed Verification Steps (BS EN 1993-1-8 / SCI P358)

[p219] 2.1 Contact Stress & Effective Bearing Area

[p220] Since the splice is a bearing splice, compression is transmitted directly through the division plate in contact.

[p221] Effective Bearing Area (A eff ):

[p222] Overlap area between upper column (254 UKC) and division plate:

[p224] ≈

[p225] Equivalent Design Axial Stress (σ c,Ed ):

[p226] Maximum compressive stress due to  and minor-axis bending  :

[p228] Elastic section modulus 

[p230] Check Net Tension Point:

[p231] Minimum stress 

[p232] Entire cross-section remains in compression. No tensile forces are induced in the splice bolts/flange cover plates under ULS.

[p233] 2.2 Bearing Capacity of Division Plate

[p234] Design bearing strength of concrete/plate junction: 

[p235] Local plastic bearing capacity of division plate:

[p237] 2.3 Splice Flange Cover Plates & Shear Resistance

[p238] Flange cover plates are provided to locate the column sections and transfer shear 

[p239] Bolts: 4 No. M20 Grade 8.8 per flange segment (

[p240] Shear Resistance 

[p241] 3. Engineering Conclusion

[p242] Full contact bearing is maintained across the section (σ min >0).

[p243] Direct bearing capacity exceeds maximum applied compressive stress.

[p244] The bearing splice is ADEQUATE.

[p245] LLM response for case C026

[p246] C026  Column Non-Bearing Splice Check under Tension & Major Bending

[p247] 1. Connection Parameters & Design Actions

[p248] Upper & Lower Columns: 254 × 254 × 89 UKC (

[p249] Steel Grade: S355 (

[p250] Connection Type: Flange & Web Bolted Splice Plates (Non-bearing / Tension Splice).

[p251] Flange Cover Plates: Outer plate 250×12 mm, Inner plates 2 No. 100×10 mm per flange.

[p252] Design Actions:

[p253] Axial Tension: 

[p254] Major Bending Moment: 

[p255] Shear Force: 

[p256] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2)

[p257] 2.1 Design Force per Flange

[p258] Lever arm between flange centroids: 

[p259] Flange force from bending and axial tension:

[p261] 2.2 Flange Cover Plate Net Tension Resistance Total flange plate area A p

[p263] Hole deduction (2 No. M22 holes per line, 

[p265] Net Tension Resistance:

[p267] 2.3 Flange Bolted Group Shear Capacity Bolts: M22 Grade 8.8 (A s

[p269] Number of bolts required per side of splice on tension flange:

[p271] 2.4 Web Splice Check for Shear Force Web plates carry V z,Ed

[p273] 4 No. M20 Grade 8.8 bolts on web plate deliver shear capacity >376 kN≫90 kN[OK].

[p274] 3. Engineering Conclusion

[p275] Maximum utilization ratio on flange splice plates/bolts is 71.1%.

[p276] The non-bearing column splice is ADEQUATE.

[p277] LLM response for case C028

[p278] C028  RHS Tensile Splice End-Plate Connection Check

[p279] 1. Connection Parameters & Design Actions

[p280] Member: 200×100×8.0 RHS, Steel Grade S355 (

[p281] End Plate: Thick bolted end-plate (

[p282] Bolts: 6 No. M24 Grade 8.8 bolts (

[p283] Design Action: Direct Axial Tension 

[p284] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.6 & T-stub analogy)

[p285] 2.1 Bolt Tension Capacity (Without Prying)

[p286] Total Tensile Resistance of 6 No. M24 Grade 8.8 bolts:

[p288] 2.2 T-stub Bending Resistance of End-Plate (t p

[p290] Plastic moment resistance per unit length of end plate:

[p292] For 

[p293] Equivalent T-stub capacity per bolt pair F T,1,Rd ≥220 kN.

[p294] Total T-stub 

[p295] 2.3 RHS Wall Tension Resistance

[p296] Gross cross-sectional area of RHS 200×100×8.0:

[p298] Tension Resistance of RHS member:

[p301] 3. Engineering Conclusion

[p303] The RHS tension splice is ADEQUATE.

[p304] LLM response for case C029

[p305] C029  Circular CHS Flanged End-Plate Connection Check under Tension

[p306] 1. Connection Parameters & Design Actions

[p307] Member: 273×6.3 CHS, Steel Grade S355 (

[p308] End Plate: Circular flange plate, 

[p309] Bolts: 8 No. M24 Grade 8.8 bolts on bolt circle diameter 

[p310] Design Action: Axial Tensile Force 

[p311] 2. Detailed Verification Steps (BS EN 1993-1-8 & CIDECT Design Guide 1)

[p312] 2.1 Bolt Tension Capacity

[p313] Individual bolt tension resistance (M24 Grade 8.8):

[p315] 2.2 Circular End-Plate Flexural Bending Capacity

[p316] Distance from CHS wall to bolt line:

[p318] Equivalent effective length per bolt: 

[p319] Plastic moment capacity of plate per bolt sector:

[p321] Total Connection Tensile Capacity:

[p323] 2.3 CHS Wall Tension Resistance A=52.8 cm² =5280 mm²

[p324] .

[p326] 3. Engineering Conclusion

[p327] Maximum utilization ratio is 62.1% (governed by circular end-plate flexural yielding).

[p328] The CHS flanged end-plate connection is ADEQUATE.

[p329] LLM response for case C030

[p330] C030  Column Base Plate Verification under Compression & Shear (305×305×137 UKC)

[p331] 1. Connection Parameters & Design Actions

[p332] Column Section: 305 × 305 × 137 UKC, Grade S275 (

[p333] Dimensions: 

[p334] Base Plate: 500×500×30 mm, Grade S275 (

[p335] Concrete Foundation: Characteristic strength 

[p336] Grout Layer: Thickness 

[p337] Design Actions:

[p338] Axial Compression: 

[p339] Shear Force: 

[p340] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.5 & EN 1992-1-1)

[p341] 2.1 Concrete Bearing Strength (f jd

[p342] ) Concrete design bearing strength:

[p344] Joint material coefficient 

[p345] Foundation concentration factor k j :

[p346] Assuming base plate area 

[p347] Design bearing strength of concrete joint:

[p349] 2.2 Effective Bearing Cantilever Outstand (c)

[p350] Cantilever outstand parameter c for base plate thickness 

[p352] under column cross-section:

[p353] Perimeter of effective bearing 

[p355] 2.3 Concrete Bearing Resistance Verification

[p356] Total bearing resistance of concrete junction:

[p358] Verification:

[p360] 2.4 Shear Resistance (Friction & Anchor Bolts)

[p361] Friction coefficient between steel plate and concrete grout: \

[p362] Friction resistance:

[p364] 3. Engineering Conclusion

[p365] Concrete bearing 

[p366] Shear 

[p367] The 500×500×30 mm base plate design is ADEQUATE.

[p368] LLM response for case C031

[p369] C031  Heavy Column Base Plate Verification (305×305×283 UKC, NEd = 9000 kN)

[p370] 1. Connection Parameters & Design Actions

[p371] Column Section: 305 × 305 × 283 UKC, Grade S355 (

[p372] Base Plate: 750×750×70 mm, Grade S355 (

[p373] Concrete Foundation: Heavy pedestal C40/50 (

[p374] Design Action: Ultra-high Axial Compression 

[p375] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.5)

[p376] 2.1 Concrete Bearing Strength (f jd

[p378] Concrete footing area ratio enhancement 

[p379] Joint bearing strength:

[p381] 2.2 Effective Cantilever Outstand (c) Base plate thickness t p

[p383] 2.3 Effective Bearing Area (A eff

[p385] Because cantilever 

[p387] 2.4 Ultimate Compression Capacity Ultimate Bearing Capacity:

[p389] Verification:

[p391] 3. Engineering Conclusion

[p392] Maximum utilization ratio is 93.4%.

[p393] Heavy base plate (750×750×70 mm) under 9000 kN compression force is ADEQUATE.

[p394] LLM response for case C032

[p395] C032  RHS Column Base Plate Verification (200×100×10 RHS)

[p396] 1. Connection Parameters & Design Actions

[p397] Column Section: 200×100×10 RHS, S355 (

[p398] Base Plate: 360×260×20 mm, S275 (

[p399] Concrete Foundation: C25/30 (

[p400] Design Actions:

[p401] Axial Compression: 

[p402] Major Bending Moment: 

[p403] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.8 / RHS T-stub)

[p404] 2.1 Concrete Bearing Strength f cd

[p406] Joint bearing strength 

[p407] 2.2 Equivalent Cantilever Outstand (c) Base plate thickness t p

[p409] 2.3 Combined Bending and Compression Stress Profile Equivalent eccentricity:

[p411] Effective length x eff ≈135 mm.

[p412] Concrete bearing capacity under compression zone:

[p414] 2 No. M20 Grade 8.8 anchor bolts (

[p415] 2.4 Base Plate Bending Verification

[p416] Plate stress under tension/compression T-stub bending:

[p418] 3. Engineering Conclusion

[p419] Maximum 

[p420] Base plate assembly is ADEQUATE.

[p421] LLM response for case C033

[p422] C033  CHS Column Base Plate Verification (273×10 CHS)

[p423] 1. Connection Parameters & Design Actions

[p424] Column Section: 273×10 CHS, S355 (

[p425] Outside 

[p426] Base Plate: Circular base plate, Diameter 

[p427] Concrete Foundation: C30/37 (

[p428] Design Actions: Axial Compression 

[p429] 2. Detailed Verification Steps (BS EN 1993-1-8 Cl. 6.2.5 & CIDECT)

[p430] 2.1 Joint Concrete Bearing Strength (f jd

[p432] 2.2 Effective Cantilever Spread (c)

[p433] Cantilever outstand parameter c for 

[p435] 2.3 Effective Bearing Area of Circular Ring (A eff

[p436] ) Outside radius of effective bearing ring:

[p439] 2.4 Axial Bearing Capacity Verification Ultimate bearing capacity:

[p441] Verification:

[p443] 3. Engineering Conclusion

[p444] Concrete bearing utilization ratio is 80.4%.

[p445] The circular base plate connection (

[p446] LLM response for case C050

[p447] C050  Hot-Finished SHS Biaxial Bending and Compression Verification (150×150×6.3 SHS, S355)

[p448] 1. Design Verification Route & Standard References

[p449] Design Standard: BS EN 1993-1-1:2005 (Eurocode 3) & BS EN 1993-1-1 UK National Annex.

[p450] Member & Section: 150×150×6.3 Hot-Finished Square Hollow Section (SHS), Steel Grade S355 (

[p451] System Geometry: 

[p452] Design Actions:

[p453] Axial Compression: 

[p454] Bending Moment (Major y-y): Uniform 

[p455] Bending Moment (Minor z-z): Uniform 

[p456] 2. Detailed Calculations

[p457] 2.1 Section and Material Properties

[p458] Dimensions: 

[p460] Plastic Section Modulus 

[p461] Radius of Gyration 

[p463] 2.2 Section Classification (BS EN 1993-1-1 Cl. 5.5)

[p464] Outstand / Web slenderness c/

[p465] Class 1 limit for internal compression parts: 33

[p466] Since 20.81≤26.86, the section is Class 1.

[p467] 2.3 Cross-Sectional Resistance

[p468] Axial Compression Resistance:

[p471] Bending Resistance:

[p473] 2.4 Member Buckling Resistance Slenderness 

[p475] Hot-finished SHS Buckling Curve: Curve a (

[p476] Imperfection factor parameter:

[p478] Reduction factor:

[p480] Flexural Buckling Resistance:

[p483] 2.5 Interaction Verification (BS EN 1993-1-1 Annex B)

[p484] For uniform moment diagram, 

[p485] Interaction factor  :

[p487] Interaction factor 

[p488] Interaction Equation (BS EN 1993-1-1 Eq. 6.61 / 6.62):

[p490] 3. Engineering Conclusion

[p491] Combined utilization ratio is 165.9% > 100%.

[p492] The 150×150×6.3 SHS section under the combined biaxial bending and axial compression is INADEQUATE and requires resizing.

[p493] LLM response for case C051

[p494] C051  Lattice Girder Top Chord Member Verification under Combined Actions (150×150×5 SHS, S355)

[p495] 1. Design Verification Route & Standard References

[p496] Design Standard: BS EN 1993-1-1:2005 & UK NA.

[p497] Member: Top Chord of Lattice Girder, 150×150×5.0 SHS, Grade S355 (

[p498] System Geometry: Node 

[p499] Design Actions:

[p500] Axial Compression: 

[p501] Local Bending Moment (from purlin load at mid-span): 

[p502] 2. Detailed Calculations

[p503] 2.1 Section Properties & Classification

[p504] Section: 150×150×5.0 SHS (

[p505] Slenderness c/

[p506] 2.2 Cross-Section Resistance 

[p508] 2.3 Member Stability Checks Relative Slenderness 

[p510] Hot-finished SHS Curve a (

[p512] Flexural Buckling Resistance:

[p514] Interaction Factor  :

[p516] Interaction Equation (BS EN 1993-1-1 Eq. 6.61):

[p518] 3. Engineering Conclusion

[p519] Maximum utilization ratio is 98.6%.

[p520] The top chord member 150×150×5.0 SHS is ADEQUATE.

[p521] LLM response for case C057

[p522] C057  Multi-Storey Braced Frame Second-Order Sway Susceptibility Assessment ( Check)

[p523] 1. Verification Route & Standard References

[p524] Design Standard: BS EN 1993-1-1:2005 Cl. 5.2.1.

[p525] Structure: 4-Storey Braced Frame. Total 

[p526] Design Actions & Deflections:

[p527] Total Vertical Storey Design Load ∑

[p528] Total Horizontal Design Equivalent Force 

[p529] Calculated First-Order Inter-Storey Drift 

[p530] 2. Detailed Verification Calculations

[p531] 2.1 Critical Load Factor 

[p532] Formula (BS EN 1993-1-1 Cl. 5.2.1) For building frames with shallow roof slopes and regular storey geometry,  for sway mode may be evaluated as:

[p535] ∑

[p536] 2.2 Calculation of 

[p538] 2.3 Evaluation against EN 1993-1-1 Thresholds Clause 5.2.1 Criterion:

[p539] For elastic structural analysis:

[p540] If 

[p541] ≥10: Second-order sway effects (P−Δ) are small and may be ignored; a first-order analysis is sufficient.

[p542] If 

[p543] <10: Second-order sway effects must be explicitly included in global analysis or via amplified sway moment method (

[p544] 3. Engineering Conclusion Calculated 

[p546] Global frame P−Δ second-order sway effects are negligible. First-order global analysis is VALID.

[p547] LLM response for case C059

[p548] C059  Crane Gantry Beam Verification under Bending, Torsion & LTB (533×210×101 UKB)

[p549] 1. Connection Parameters & Design Actions

[p550] Member: 533×210×101 UKB, Steel Grade S355 (

[p551] Dimensions: 

[p552] Section Modulus: 

[p553] Span & Restraints: Simply supported 

[p554] Design Actions:

[p555] Vertical Crane Wheel Load 

[p556] Transverse Horizontal Surge Load 

[p557] 2. Detailed Verification Calculations

[p558] 2.1 Design Actions and Stresses Major Axis Bending Moment:

[p560] 2.2 Lateral-Torsional Buckling Resistance (

[p562] Elastic Critical Moment for 533×210×101 UKB at 6.0 m:  ≈420 kNm.

[p563] Non-dimensional Slenderness:

[p566] Design LTB Resistance:

[p568] 2.3 Combined Bending & Torsion Interaction Check

[p569] Minor axis bending resistance of top flange alone (,flange

[p570] ≈195 cm³ ):

[p572] 3. Engineering Conclusion

[p573] Combined utilization ratio is 137.9% > 100%.

[p574] The 533×210×101 UKB beam is INADEQUATE under the combined vertical, horizontal surge, and torsional actions. A channel stiffener on the top flange or a larger section is required.

[p575] LLM response for case C061

[p576] C061 300 × 100 UKPFC Lintel with 240 × 10 Plate

[p577] 1. Section & Material Properties

[p578] Section: 300 × 100 × 46 UKPFC (Grade S275, ).

[p579] Properties (PFC alone, non-composite assumption):

[p580] , , , , .

[p581] , , , .

[p582] , , .

[p583] , .

[p584] Distance to shear centre : Shear centre  is behind web at  from web outer face.

[p585] 2. Actions & Combinations (ULS)

[p586] Wall height: , Effective Span .

[p587] Characteristic Loading:

[p588] Outer leaf (brickwork): .

[p589] Inner leaf (blockwork): .

[p590] Self-weight (channel + plate): .

[p591] ULS Loading ():

[p592] .

[p593] .

[p594] .

[p595] Total vertical ULS load .

[p596] 3. Bending & Shear Effects

[p597] .

[p598] .

[p599] 4. Torsional Effects

[p600] Loads act eccentrically with respect to shear centre .

[p601] Torsional moment per unit length :Outer leaf eccentricity .

[p602] Inner leaf eccentricity .

[p603] .

[p604] Applied torque .

[p605] 5. Cross-Section Verification (EN 1993-1-1 §6.2)

[p606] Classification: Web/flange in pure bending  Class 1.

[p607] Shear Resistance (BS EN 1993-1-1 §6.2.6):

[p609] Bending Resistance (BS EN 1993-1-1 §6.2.5):

[p611] 6. Member Stability (BS EN 1993-1-1 §6.3.2)

[p612] , .

[p613] Elastic Critical Moment .

[p614] Non-dimensional slenderness: .

[p615] Buckling curve d for channels () .

[p616] .

[p617] Interaction Check: . ADEQUATE.

[p618] 7. Serviceability (SLS)

[p619] . ADEQUATE.

[p620] LLM response for case C062

[p621] C062 300 × 100 × 8 RHS Lintel with 240 × 10 Plate

[p622] 1. Section & Material Properties

[p623] Section: 300 × 100 × 8 RHS (S355 steel, ).

[p624] Properties (RHS alone):

[p625] , , , .

[p626] , , .

[p627] , , .

[p628] Torsional constant , .

[p629] 2. Design Actions (ULS)

[p630] .

[p631] .

[p632] .

[p633] .

[p634] Total ULS Vertical Load .

[p635] 3. Bending & Torsional Effects

[p636] .

[p637] .

[p638] Shear centre of RHS is at geometric centre.

[p639] Torsional eccentricities relative to RHS centreline:Outer leaf: .

[p640] Inner leaf: .

[p641] .

[p642] .

[p643] 4. Cross-Section Verification (BS EN 1993-1-1 §6.2)

[p644] Classification: Class 1.

[p645] Bending Resistance: .

[p647] Torsional Shear Stress:

[p650] 5. Member Stability

[p651] For RHS with , closed section provides extremely high .

[p652]  Lateral-torsional buckling does not govern ().

[p653] . ADEQUATE.

[p654] 6. Serviceability

[p655] Vertical deflection . ADEQUATE.

[p656] LLM response for case C063

[p657] C063 SHS Tension Member & Bolted Fin-Plate Connection

[p658] 1. Section & Material Properties

[p659] Member: Cold-formed 120 × 120 × 6.3 SHS in S460 ().

[p660] Plate: 160 × 545 × 40 mm plate in S355 ().

[p661] Bolts: 6 × M30 Class 8.8 ().

[p662] Partial Factors: , .

[p663] Design Force:  (Tension).

[p664] 2. SHS Member Tension Resistance (BS EN 1993-1-1 §6.2.3)

[p665] Gross area .

[p666] Plastic resistance:

[p668] 3. Connection Plate Tension & Block Shear (BS EN 1993-1-8 §3.10)

[p669] Plate size: .

[p670] Gross yield: .

[p671] Net tension: .

[p673] 4. Bolt Group Resistance (BS EN 1993-1-8 §3.6, Table 3.4)

[p674] Shear Resistance (per bolt, single shear):

[p676] Total shear resistance for 6 bolts = .

[p677] Bearing Resistance (Plate):

[p681] 5. Weld Resistance (BS EN 1993-1-8 §4.5)

[p682] 4 fillet welds, , length .

[p683] Weld shear resistance: .

[p684] Conclusion: Member and connection are ADEQUATE.

[p685] LLM response for case C075

[p686] C075 Effective Properties of Cold-Formed Lipped Channel

[p687] 1. Input Parameters

[p688] ,

[p689] .

[p690] 2. Flat Widths (BS EN 1993-1-3 §5.1)

[p694] 3. Gross Cross-Section Properties

[p695] Gross Area .

[p696] Gross Moment of Inertia .

[p697] 4. Compression Flange & Lip Stiffener Efficiency (BS EN 1993-1-3 §5.5.3.2)

[p698] Relative slenderness for lip:

[p700] With ,  Lip effective width ratio .

[p701] Flange buckling factor  determined from stiffener buckling iteration .

[p702] Reduced effective area of stiffener/flange .

[p703] 5. Web Effective Properties (BS EN 1993-1-3 §5.5.2)

[p704] Under major-axis bending, web is partly in compression ().

[p705] Stress ratio .

[p706] Slenderness .

[p707] Reduction factor .

[p708] .

[p709] 6. Final Effective Section

[p710] .

[p711] Effective Section Modulus .

[p712] LLM response for case C076

[p713] C076 Cold-Formed Back-to-Back Stud Column in Compression

[p714] 1. Input Data & ULS Compression Load

[p715] Stud: 2 x Lipped Channels back-to-back (, Grade S350GD+Z).

[p716] Height: .

[p717] Applied ULS Load Calculation:

[p718] .

[p719] Load from floor (): .

[p720] Concentrated load .

[p721] Total ULS Compression .

[p722] 2. Gross & Effective Section Properties (BS EN 1993-1-3)

[p723] For 1 channel: .

[p724] Built-up section (2 channels): .

[p725] Under pure compression, local buckling reduces web and flanges:

[p726] Web , Flange .

[p727] Effective area per channel .

[p728] Total Effective Area .

[p729] 3. Cross-Section Resistance (BS EN 1993-1-3 §6.1.2)

[p731] 4. Member Buckling Resistance (BS EN 1993-1-1 §6.3.1 / EN 1993-1-3 §6.2)

[p732] .

[p733] Radius of gyration .

[p736] Cold-formed curve c () .

[p737] .

[p738] Verification:

[p740] Conclusion: Column is ADEQUATE.

[p741] LLM response for case C078

[p742] C078 Cold-Formed Portal Frame Column (Combined Compression & Bending)

[p743] 1. Input & First-Order Actions

[p744] Section: 2 x Lipped Channels back-to-back (, S350GD+Z).

[p745] Length: , .

[p746] First-Order ULS Design Actions:  (compression), .

[p747] 2. Section Properties

[p748] Gross Area .

[p749] Effective properties under combined actions (EN 1993-1-3 §5.5):.

[p750] .

[p751] 3. Cross-Section Resistance Check (BS EN 1993-1-3 §6.1.6)

[p752] Section Bending Resistance: .

[p753] Section Axial Resistance: .

[p754] Combined check at cross-section level:

[p756] 4. Member Stability Check (BS EN 1993-1-1 §6.3.3 / EN 1993-1-3 §6.2.5)

[p757] Flexural Buckling ():.

[p758] .

[p759] Lateral-Torsional Buckling ():.

[p760] Buckling curve b .

[p761] Interaction Equation (BS EN 1993-1-1 Annex B, Method 2):.

[p763] (Note: Slight over-stress requires secondary restraint or thicker section; design optimization required).

[p764] LLM response for case C086

[p765] C086 HEB 340 Column (Inner Column E-3 Base Level)

[p766] 1. Section Properties & Classification

[p767] Section: HEB 340 (S355 steel, ).

[p768] Properties:

[p769] .

[p770] .

[p771] .

[p772] Applied ULS Action: .

[p773] Classification (Pure Compression):

[p774] Flange:  Class 1.

[p775] Web:  Class 1.

[p776] Cross-section is Class 1.

[p777] 2. Cross-Section Resistance (BS EN 1993-1-1 §6.2.4)

[p780] 3. Member Buckling Verification (BS EN 1993-1-1 §6.3.1)

[p781] .

[p782] Slenderness .

[p783] Major Axis (y-y):.

[p784] .

[p785] Curve a () .

[p786] .

[p787] Minor Axis (z-z):.

[p788] .

[p789] Curve b () .

[p790] .

[p791] 4. Overall Safety Conclusion

[p792] Governing buckling resistance is minor axis .

[p794] Column HEB 340 is ADEQUATE for the specified ULS design axial compression.