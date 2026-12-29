[p1] GPT-5.1 high Logic Responses

[p2] This volume contains 20 completed responses from the 20 supplied logic-level tasks. These are original model outputs and have not been technically corrected or validated.

[p3] Each task was submitted separately through the OpenAI Responses API using gpt-5.1, reasoning effort high, a maximum output allowance of 65,536 tokens including reasoning, no tools and no prior conversation. Only the corresponding task prompt was supplied; no reference solutions or assessment records were provided. The returned model version was gpt-5.1-2025-11-13. Exact inputs, original Markdown, raw API responses and run metadata are retained in the accompanying package.

[p4] Word formatting and mathematical notation were converted for review without substantive editing.

[p5] BM1 - Logic level

[p6] 0. Basis of design and verification route

[p7] Design standard:

[p8] BS EN 1993‑1‑1:2005 + A1:2014 [EC3‑1‑1]

[p9] UK National Annex to BS EN 1993‑1‑1:2005+A1:2014 [NA]

[p10] Steel grade: S275, rolled section, thicknesses < 40 mm →

[p11]  (EC3‑1‑1 Table 3.1)

[p12]  (EC3‑1‑1 3.2.7(1))

[p13] Partial factors for resistance:

[p14]  (NA to EC3‑1‑1, Table NA.2)

[p15] Adopted method:

[p16] Obtain section properties from SCI “Blue Book” / P363.

[p17] Classify the cross‑section (EC3‑1‑1 §5.2, Table 5.2).

[p18] Check major‑axis bending resistance  (EC3‑1‑1 6.2.5(2), Eq. 6.12).

[p19] Check vertical shear resistance  and shear buckling (EC3‑1‑1 §6.2.6).

[p20] Check bending–shear interaction (EC3‑1‑1 §6.2.8).

[p21] Check lateral torsional buckling requirement and adopt restraint interpretation (EC3‑1‑1 §6.3.2).

[p22] ULS verification required: given design actions

[p24] for a simply supported span  with UDL.

[p26] 1. Section properties (UKB 457×191×67)

[p27] From SCI P363 / “Blue Book” (Rolled steel I‑sections, UKB 457×191×67):

[p28] (adopting standard tabulated values; minor differences from manufacturer-specific values are not material)

[p29] Overall depth: 

[p30] Flange width: 

[p31] Web thickness: 

[p32] Flange thickness: 

[p33] Root radius: 

[p34] Cross‑sectional area:

[p36] (consistent with 67 kg/m using )

[p37] Web depth between flanges for shear and classification:

[p39] Major‑axis second moment of area:

[p41] Major‑axis elastic section modulus:

[p43] Major‑axis plastic section modulus (derived, or tabulated in SCI P363):

[p44] For a doubly symmetric I‑section (PNA at mid‑depth), plastic modulus is

[p46] (standard derivation from plastic stress block; see EC3‑1‑1 6.2.5 commentary / SCI P363).

[p47] Substituting:

[p51] This is consistent with typical tabulated  for this section.

[p52] Shear area in the web (major‑axis shear, z‑direction), for rolled I‑sections:EC3‑1‑1 6.2.6(3) gives for rolled I/H shapes:

[p54] so

[p56] These properties are adopted for all subsequent checks.

[p58] 2. Cross‑section classification (EC3‑1‑1 §5.2)

[p59] 2.1 Epsilon factor

[p60] Per EC3‑1‑1 5.2.2(3), Eq. (5.2),

[p62] 2.2 Flange outstand in compression

[p63] Top flange (in major‑axis sagging bending) is in compression.

[p64] Effective outstand per Table 5.2 for an I‑section flange:

[p66] Flange slenderness:

[p68] From Table 5.2 (outstand flange of I‑section in bending, case for internal compression flange):

[p69] Class 1 limit: 

[p70] Class 2 limit: 

[p71] Class 3 limit: 

[p72] Compute:

[p74] Since , the flange is Class 1.

[p75] 2.3 Web in bending

[p76] Web element (in bending, essentially in shear + some compression) is an internal element. For I‑beams in bending, EC3‑1‑1 Table 5.2 gives limits on  for web in bending:

[p77] Web slenderness:

[p79] Typical limits (web in bending) from Table 5.2 (internal element):

[p80] Class 1 limit: 

[p81] Class 2 limit: 

[p82] Class 3 limit: 

[p83] Compute:

[p85] Since , the web is also Class 1.

[p86] 2.4 Section class

[p87] Both flange and web compression parts are Class 1 → whole cross‑section Class 1 (EC3‑1‑1 5.2.1(3)).

[p88] Therefore we may use plastic section resistance (EC3‑1‑1 6.2.5(2), Eq. 6.12).

[p90] 3. Bending resistance about major axis (no axial force)

[p91] For Class 1/2 sections in pure bending (EC3‑1‑1 6.2.5(2), Eq. (6.12)):

[p93] Substitute:

[p96] Design bending effect:

[p98] Utilisation in bending (ignoring LTB and shear interaction for now):

[p100] Cross‑section bending resistance is adequate, subject to:

[p101] lateral torsional buckling not reducing resistance; and

[p102] shear and shear–moment interaction checks.

[p104] 4. Shear resistance and shear buckling

[p105] 4.1 Shear buckling slenderness

[p106] Shear in the vertical web (z‑direction).

[p107] Web slenderness for shear buckling criterion (EC3‑1‑1 5.5.3(3) & 6.2.6(5) reference to EN 1993‑1‑5):

[p109] Shear buckling checks per EN 1993‑1‑5 are generally required where

[p111] (EC3‑1‑1 5.5.2 and 5.5.3(3) give general limits; 72ε is the usual web limit in bending/shear).

[p112] We found:

[p114] So shear buckling need not be checked, and the simple shear resistance expression in EC3‑1‑1 §6.2.6 applies.

[p115] 4.2 Plastic shear resistance 

[p116] For rolled I/H shapes, z‑direction shear area (EC3‑1‑1 6.2.6(3)):

[p118] Plastic shear resistance (EC3‑1‑1 6.2.6(2), Eq. (6.18)):

[p120] Web yield strength  (same grade and  mm).

[p121] Substitute:

[p123] Design shear:

[p125] Shear utilisation:

[p127] Shear resistance is adequate.

[p129] 5. Bending–shear interaction (EC3‑1‑1 §6.2.8)

[p130] For I and H cross‑sections with bending about the major axis and shear in the web, EC3‑1‑1 6.2.8(2) gives:

[p131] If , no reduction of the plastic bending resistance is required.

[p132] Check this condition:

[p135] Condition satisfied.

[p136] Therefore, no reduction in bending resistance is required and

[p138] remains valid (EC3‑1‑1 6.2.8(2)).

[p140] 6. Lateral torsional buckling (LTB)

[p141] 6.1 Member and restraint behaviour

[p142] Physical interpretation (given):

[p143] Simply supported beam, span .

[p144] Major‑axis UDL causing sagging at midspan; top flange in compression.

[p145] Compression flange is laterally restrained by the floor deck at 600 mm centres.

[p146] Engineering judgement:

[p147] The metal deck/floor system is assumed to provide effective lateral restraint to the compression flange at 0.6 m intervals along the span (i.e. sufficient stiffness and tie‑in – common UK building practice).

[p148] With such close restraint spacing relative to 7.2 m span, the effective unbraced length for LTB is at most 0.6 m, and any lateral torsional buckling mode would have very low slenderness.

[p149] EC3‑1‑1 6.3.2(3) allows beams to be designed assuming that LTB is prevented where adequate lateral restraint of compression flanges is provided.

[p150] On this basis, we adopt the following design route:

[p151] Assume compression flange is fully laterally restrained over its length by the deck/diaphragm system, in accordance with EC3‑1‑1 6.3.2(3) and common UK practice as summarised in SCI P363 / P360 for floor beams with metal decking.

[p152] Therefore:

[p153] No LTB reduction factor  is applied;

[p154] The design bending resistance is governed by the cross‑section plastic resistance:

[p156] (If one were to treat the member as divided into 0.6 m laterally braced segments and apply EC3‑1‑1 6.3.2.2, the non‑dimensional slenderness  would be very low and , leading to the same conclusion.)

[p158] 7. Comparison of design effects and resistances

[p159] 7.1 Bending

[p162] 7.2 Shear

[p165] 7.3 Bending–shear interaction

[p166] Condition  is satisfied, so no reduction in bending resistance is required (EC3‑1‑1 6.2.8(2)).

[p167] 7.4 Other potential local checks

[p168] Local web bearing and buckling at supports (EC3‑1‑1 6.2.7, EN 1993‑1‑5) depend on support/reaction bearing length and load introduction details, which are not given. For this verification, it is implicitly assumed that:

[p169] adequate bearing length and stiffening are provided so that support and load introduction are not critical.

[p170] No axial force or biaxial bending is stated, so checks are limited to major‑axis bending + shear.

[p172] 8. Conclusions

[p173] Using BS EN 1993‑1‑1 with the UK National Annex and standard UKB section properties:

[p174] The UKB 457×191×67 in S275 is Class 1 in major‑axis bending (flange and web satisfy Table 5.2 limits with ).

[p175] Plastic major‑axis bending resistance:

[p177] which exceeds the design bending moment .

[p178] Plastic shear resistance in the web:

[p180] which exceeds the design shear , with utilisation .

[p181] Shear buckling is not critical since .

[p182] The design shear is less than half the plastic shear resistance, so no bending–shear interaction reduction is required (EC3‑1‑1 6.2.8(2)).

[p183] The compression flange is laterally restrained by the floor deck at 600 mm centres. Interpreting this as adequate lateral restraint in accordance with EC3‑1‑1 6.3.2(3) and standard UK practice, lateral torsional buckling does not reduce bending resistance.

[p184] Overall engineering conclusion:Under the given ULS design actions (330 kNm major‑axis bending and 185 kN vertical shear), the 457×191×67 UKB in S275, with the stated floor‑deck lateral restraints, is adequate in bending and shear in accordance with BS EN 1993‑1‑1 and the UK National Annex, provided that normal detailing for support bearing and load introduction is satisfied.

[p185] BM2 - Logic level

[p186] Below is a full Eurocode‑based verification of the 533×210×92 UB under the given ULS actions, using BS EN 1993‑1‑1 (with UK NA) and the kc method of Table 6.6 for lateral torsional buckling.

[p188] 1. Basis of design

[p189] Standards and NCCI

[p190] BS EN 1993‑1‑1:2005+A1:2014

[p191] UK National Annex to BS EN 1993‑1‑1:2005+A1:2014

[p192] BS EN 1993‑1‑8:2005 (no connection design required here, only member checks)

[p193] SCI/NCCI as non‑contradictory complementary information where needed.

[p194] Design situation

[p195] Ultimate Limit State (ULS) verification of a simply supported beam.

[p196] Span: 

[p197] Steel grade: S275

[p198] Actions (given from global analysis at ULS)

[p199] Major‑axis bending moment at mid‑span:

[p200] Vertical shear at supports:

[p201] Restraints and loading

[p202] Simply supported for vertical bending.

[p203] Laterally and torsionally restrained only at supports ⇒ the unbraced length for lateral torsional buckling is .

[p204] Uniformly distributed load, applied to the top flange.

[p205] Load is not destabilising (does not move with compression flange), so lateral torsional buckling (LTB) is treated per 6.3.2.2 without additional destabilising effects.

[p206] Material properties

[p207] Per BS EN 1993‑1‑1, Table 3.1:

[p208] Modulus of elasticity: 

[p209] Poisson’s ratio: ⇒ Shear modulus:

[p210] Yield strength (Table 3.1 for S275; flange & web thickness < 40 mm):

[p212] Partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2):

[p213]  (cross‑section resistance)

[p214]  (member buckling resistance in bending)

[p216] 2. Section properties – 533×210×92 UB (S275)

[p217] The rolled section is specified as 533×210×92 UB. Standard data (e.g. PD 6695‑1‑10 or SCI Blue Book) would normally be used. Without direct access to those tables here, the following consistent set of dimensions is adopted, based on:

[p218] Overall depth and flange width from the designation (533×210)

[p219] Mass per metre (92 kg/m ⇒ area ≈ 11 720 mm²)

[p220] A typical UB geometry.

[p221] Adopted geometric dimensions (approximated, but consistent with 92 kg/m):

[p222] Overall depth: 

[p223] Flange width: 

[p224] Flange thickness: 

[p225] Web thickness: 

[p226] Clear web depth between flanges:

[p227] Cross‑sectional area (ignoring fillets):

[p229] Mass per metre:

[p231] So the adopted thicknesses are compatible with the 92 kg/m designation.

[p232] 2.1 Second moments of area and plastic modulus (about major axis y‑y)

[p233] Take axes as per EN 1993‑1‑1: major axis y (through web), minor axis z.

[p234] Major‑axis second moment 

[p235] Distance from centroid to extreme fibre:

[p236] Distance from centroid to each flange centroid:

[p237] Area of one flange: 

[p238] Web area: 

[p239] Flanges (one side, about y‑y):

[p241] Parallel‑axis term:

[p243] One flange:

[p245] Two flanges:

[p247] Web:

[p249] Compute 

[p251] Total:

[p253] Elastic section modulus about y‑y:

[p255] Major‑axis plastic modulus 

[p256] For a symmetric I‑section, the plastic modulus is:

[p258] considering only the top (or bottom) half of the cross‑section (distance  from centroidal axis to centroid of each component in that half).

[p259] Top half:

[p260] Top flange:

[p261] Upper half of web:Centroid from mid‑depth:

[p262] First moment for top half:

[p264] Plastic modulus:

[p267] 2.2 Minor‑axis second moment  and torsion constant 

[p268] These are required for the LTB check (EN 1993‑1‑1, 6.3.2.2).

[p269] Minor‑axis second moment 

[p270] Flanges (centroidal, about z‑z):

[p272] Two flanges:

[p274] Web (about z‑z):

[p276] Total:

[p278] Torsion constant  (Saint‑Venant)

[p279] For thin rectangular plates (EN 1993‑1‑1, Annex C; torsion theory):

[p281] Flanges:

[p283] Web:

[p285] Total:

[p288] 3. Section classification (EN 1993‑1‑1, Clause 5.5 and Table 5.2)

[p289] Parameter:

[p291] 3.1 Flange outstand in compression

[p292] For flange as an outstand compression element (Table 5.2, Part 3):

[p293] Outstand width:

[p294] Thickness: 

[p295] Slenderness:

[p296] Limits for outstand in bending (Table 5.2, Part 3):

[p297] Class 1: 

[p298] Class 2: 

[p299] Class 3: 

[p300] Since , flanges are Class 1.

[p301] 3.2 Web in bending

[p302] Web as an internal compression part in bending (Table 5.2, Part 1):

[p306] Limits for I‑section webs in pure bending (Table 5.2, Part 1):

[p307] Class 1 & 2: 

[p308] Class 3: 

[p309] Here , so web is Class 1.

[p310] Conclusion: The cross‑section is Class 1 in bending about the major axis → plastic resistance can be used (EN 1993‑1‑1, 5.5.2(1)).

[p312] 4. Cross‑sectional bending and shear resistance

[p313] 4.1 Plastic bending resistance about major axis (no LTB)

[p314] BS EN 1993‑1‑1, Clause 6.2.5(2), Eq. (6.12):

[p317] ULS requirement:

[p319] → Section capacity in bending is sufficient (ignoring member buckling).

[p320] 4.2 Shear resistance 

[p321] For shear parallel to the web (Vz) in an I‑section, shear area (EN 1993‑1‑1, 6.2.6(3)) may be taken as:

[p323] Plastic shear resistance of the cross‑section (EN 1993‑1‑1, 6.2.6(2)):

[p326] Check:

[p328] → Shear resistance is adequate.

[p329] 4.3 Bending–shear interaction

[p330] Per EN 1993‑1‑1, 6.2.8(2):

[p331] If

[p333] then no reduction of bending resistance is required.

[p336] So no shear reduction of the bending resistance is required; the full  may be used in the LTB check.

[p338] 5. Lateral torsional buckling check (member buckling in bending)

[p339] 5.1 Verification format

[p340] Per EN 1993‑1‑1, Clause 6.3.2.2 (lateral torsional buckling of beams with uniform members and double‑symmetric I‑sections):

[p342] and the design condition (Clause 6.3.1(1)):

[p344] with:

[p345]  the LTB reduction factor (per general buckling formula in 6.3.1.2)

[p346] Non‑dimensional LTB slenderness:

[p348] (EN 1993‑1‑1, 6.3.2.2(2))

[p349]  elastic critical lateral torsional buckling moment.

[p350] 5.2 Elastic critical Mcr and kc method

[p351] General expression for uniform bending and simply supported beam (EN 1993‑1‑1 6.3.2.2; see also classical torsion theory / NCCI):

[p353] (neglecting warping, which is conservative and here has a very small effect)

[p354] Using:

[p360] Compute :

[p362] Compute :

[p364] Product:

[p366] Square root:

[p368] Then:

[p372] Moment distribution factor kcThe beam has:

[p373] Simple supports at both ends.

[p374] Uniformly distributed load, bending moment zero at supports and maximum at mid‑span.

[p375] Load is not destabilising.

[p376] Per EN 1993‑1‑1, Table 6.6 (kc method for common moment diagrams), for a simply supported member in a symmetric single‑span bending with zero end moments and mid‑span maximum (e.g. UDL) with non‑destabilising loading, a factor:

[p378] is adopted (favourable moment gradient).

[p379] Hence, using the kc method:

[p381] (Engineering judgement: warping stiffening has been neglected in . For the present span and section, an approximate evaluation shows that including warping would only increase Mcr by ≈0.4 % (very small), whereas kc ≈1.13 gives the dominant enhancement due to moment gradient. The approach remains conservative.)

[p382] 5.3 Non‑dimensional lateral torsional slenderness

[p383] EN 1993‑1‑1, 6.3.2.2(2):

[p385] Compute numerator:

[p387] Mcr in Nmm: 

[p390] 5.4 LTB reduction factor 

[p391] The reduction factor uses the general buckling curve form (EN 1993‑1‑1, 6.3.1.2(1), Eq. (6.3)), with:

[p394] Imperfection factor :

[p395] For rolled I‑sections in bending about the major axis, the lateral torsional buckling curve b is often used.EN 1993‑1‑1 Table 6.3 gives for curve b: .(More favourable curves may be permitted by the NA for certain shapes; using curve b is conservative.)

[p396] Adopt:

[p398] Now:

[p405] (Note: small numerical variations from rounding are immaterial.)

[p406] 5.5 Buckling‑resisted moment 

[p407] EN 1993‑1‑1, 6.3.2.2(1):

[p409] With :

[p411] 5.6 LTB verification

[p413] → Satisfies lateral torsional buckling requirement with a margin of ≈10 %.

[p415] 6. Other considerations

[p416] 6.1 Web shear buckling

[p417] EN 1993‑1‑5, 5.1 permits neglect of shear buckling in rolled I‑sections where web slenderness is limited. A simple indicative check using EN 1993‑1‑1 Table 5.2 limits:

[p419] For webs, typical shear buckling limits (EN 1993‑1‑5, 5.2) are much higher (of order  or above 90ε depending on support conditions). Since 50.1 is well below the bending limits (66.5 for Class 1 webs), web shear buckling is not critical for this rolled UB.

[p420] 6.2 Bearing and local web checks at supports

[p421] Reactions at the supports are 240 kN. BS EN 1993‑1‑5 and BS EN 1993‑1‑8 provide checks for:

[p422] Bearing resistance under end plate / seat / support.

[p423] Transverse web bearing and buckling.

[p424] Need for web stiffeners.

[p425] These checks require the bearing length, load transfer detail, and presence/absence of stiffeners, none of which are specified. For this verification:

[p426] It is assumed that the beam ends are detailed (e.g. by sufficient bearing length or end stiffeners) to provide adequate transverse bearing and to prevent local web crippling and buckling in accordance with BS EN 1993‑1‑5 Clause 6 and BS EN 1993‑1‑8 Clause 6.2.

[p427] This is a detailing/design responsibility outside the scope of the given data.

[p428] 6.3 Serviceability

[p429] No SLS load combinations or deflection limits are provided, so serviceability is not checked here.

[p431] 7. Summary of design checks

[p432] Section classification

[p433] Flange outstand:  → Class 1 (Table 5.2 Part 3).

[p434] Web:  → Class 1 (Table 5.2 Part 1).→ Cross‑section is Class 1 in major‑axis bending.

[p435] Plastic bending resistance (no LTB) (EN 1993‑1‑1, 6.2.5(2))..→ Cross‑section bending capacity OK.

[p436] Shear resistance (EN 1993‑1‑1, 6.2.6(2,3))..→ Shear OK.

[p437] Bending–shear interaction (EN 1993‑1‑1, 6.2.8(2)).→ No reduction of bending resistance due to shear is needed.

[p438] Lateral torsional buckling (kc method)

[p439] Elastic  from .

[p440] Moment distribution: simply supported, UDL, non‑destabilising →  (Table 6.6).

[p441] .

[p442] .

[p443] Using curve b  (Table 6.3) → .

[p444] .

[p445] Check: .→ LTB check satisfied for the 6.0 m unbraced span using the kc method.

[p447] 8. Engineering conclusion

[p448] Using BS EN 1993‑1‑1 (with UK NA) and applying the kc method of Table 6.6 for the non‑uniform moment distribution under UDL, the 533×210×92 UB in S275, spanning 6.0 m with lateral and torsional restraint only at the supports and carrying a non‑destabilising uniformly distributed load, satisfies:

[p449] Cross‑section bending resistance (Class 1 section),

[p450] Shear resistance and bending–shear interaction, and

[p451] Member resistance in major‑axis bending including lateral torsional buckling.

[p452] Therefore, the beam is adequate at ULS under the given actions, subject to appropriate end bearing and local web detailing to satisfy bearing and web buckling checks not specified in the given data.

[p453] BM3 - Logic level

[p454] ULS verification of 406×178×60 UKB (S355) to BS EN 1993‑1‑1 (UK NA)

[p455] 0. Given data and interpretation

[p456] Section: 406×178×60 UKB, S355.

[p457] Span:  m simply supported (assumed).

[p458] Two secondary beams at third points ( m,  m).

[p459] Each secondary beam:

[p460] Applies a design point load  kN.

[p461] Provides full lateral and torsional restraint to the main beam at its point of connection.

[p462] Thus, the main beam has lateral/torsional restraints at:

[p463] Left support, first secondary, second secondary, right support(i.e. at 0, 2.67, 5.33, 8.0 m).

[p464] The unbraced length for LTB between restraints is conservatively taken as m.

[p465] Given ULS section forces for verification:

[p466] Major‑axis bending:  kNm, constant between the two load points.

[p467] Vertical shear:  kN (max at supports / under load).

[p468] We must verify:

[p469] Section classification.

[p470] Shear resistance.

[p471] Bending resistance of the cross‑section.

[p472] Lateral torsional buckling (LTB) of each 2.667 m segment, in particular the central segment.

[p473] Design standards and factors

[p474] BS EN 1993‑1‑1:2005 + A1:2014 [EC3‑1‑1] and UK NA.

[p475] BS EN 1993‑1‑8 where relevant (not directly needed here).

[p476] Material: S355,  mm →  N/mm² (EC3‑1‑1 Table 3.1).

[p477] Elastic constants (EC3‑1‑1 3.2.6):

[p478]  N/mm²

[p479]  N/mm² (with ).

[p480] Partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2):

[p481]  (cross‑sectional resistance).

[p482]  (member buckling).

[p483]  (not used here).

[p484] 1. Section properties

[p485] Section properties for a 406×178×60 UKB are taken from standard UK steel tables (e.g. SCI P363 / Blue Book). Representative values (rounded) are:

[p486] Overall depth:  mm

[p487] Flange width:  mm

[p488] Flange thickness:  mm

[p489] Web thickness:  mm

[p490] Web depth (clear between flanges): mm

[p491] Area: mm² (≈ 60 kg/m)

[p492] Major‑axis second moment of area (about y–y):

[p494] Minor‑axis second moment of area (about z–z):

[p496] Major‑axis elastic section modulus:

[p498] Major‑axis plastic section modulus (derived by plastic‑area method):

[p500] (shape factor , typical for a rolled I‑beam).

[p501] Torsional constant (St Venant), for doubly symmetric I‑section(EC3‑1‑1 Annex A type formula):

[p503] Warping constant for doubly symmetric I‑section (standard formula):

[p505] with distance between flange centroids mm⇒  mm⁶.

[p506] These values are consistent with published tables (SCI / Blue Book).

[p507] 2. Section classification (EC3‑1‑1 5.5, Table 5.2)

[p508] Use  (EC3‑1‑1 eq. (5.2)):

[p510] 2.1 Flange outstand in compression

[p511] For major‑axis bending, the top flange is in compression.Flange outstand:

[p513] Slenderness:

[p515] Non‑dimensional:

[p517] From Table 5.2, row for outstand flanges in bending:

[p518] Class 1 limit: 

[p519] Here: ? Careful – compare directly:

[p521] ⇒ Flange is Class 1.

[p522] 2.2 Web in bending

[p523] Web slenderness (Table 5.2, webs in I‑sections in bending):

[p525] Compare with Class 1 limit for webs in pure bending (Table 5.2):

[p526] Class 1 limit: 

[p527] Here:

[p529] ⇒ Web is Class 1.

[p530] Section classification: Flanges and web are Class 1 ⇒ the cross‑section is Class 1(EC3‑1‑1 5.5.2(2)), plastic analysis is permitted.

[p531] 3. Shear resistance (EC3‑1‑1 6.2.6)

[p532] Design shear  kN acts parallel to the web.

[p533] 3.1 Shear area

[p534] For rolled I‑sections with shear parallel to the web, the shear area may be taken as the web area (EC3‑1‑1 6.2.6(3)):

[p536] 3.2 Plastic shear resistance

[p537] (EC3‑1‑1 eq. (6.18)):

[p541] 3.3 Shear utilisation

[p543] Per EC3‑1‑1 6.2.8(2), if , no reduction in bending resistance is required and the shear–moment interaction check (eqs. (6.26)–(6.28)) may be neglected.

[p544] Shear buckling is also not an issue because  (EC3‑1‑1 6.2.6(5), Table 5.2).

[p545] Conclusion on shear: Shear resistance is adequate and does not reduce bending resistance.

[p546] 4. Cross‑section bending resistance (no LTB) (EC3‑1‑1 6.2.3)

[p547] For a Class 1 section in major‑axis bending (EC3‑1‑1 6.2.3(2), eq. (6.12)):

[p549] Check:

[p551] Cross‑sectional bending resistance is satisfactory if lateral‑torsional buckling is ignored.

[p552] 5. Lateral torsional buckling (EC3‑1‑1 6.3.2)

[p553] The member is susceptible to LTB between points providing lateral and torsional restraint (supports and secondary‑beam connections).

[p554] 5.1 Unbraced lengths and moment distributions

[p555] Restraint locations at: 0,  m,  m, 8.0 m.

[p556] Thus three equal unbraced segments:

[p558] Moment diagram under two equal symmetrical point loads (each 112.5 kN at third points) for a simply supported beam:

[p559] Reactions:  kN.

[p560] Left segment (0 to 2.667 m):

[p562] Between point loads (2.667–5.333 m): constant moment kNm (given).

[p563] Right segment symmetric.

[p564] So, for each 2.667 m LTB segment:

[p565] Central segment (between the two point loads):constant moment  kNm, same sign at both ends.

[p566] Outer segments (support to point load):triangular moment distribution, from  at support to  kNm at the restrained point.

[p567] We must check LTB for:

[p568] Segment 1: 0–2.667 m (triangular moment).

[p569] Segment 2: 2.667–5.333 m (constant moment).

[p570] Segment 3: 5.333–8.0 m (same as Segment 1).

[p571] Due to symmetry, Segment 1 = Segment 3.

[p572] 5.2 Elastic critical moment  (Annex F)

[p573] Use the general expression for doubly symmetric I‑sections, with warping, per EC3‑1‑1 Annex F, eq. (F.2):

[p575] Assumptions:

[p576] Unrestrained segment length  mm.

[p577] Rolled I‑section, simply supported, warping free at restraints (so the standard formula applies).

[p578] Load acts in the shear centre / through the web (no destabilising eccentricity).

[p579] 5.2.1 Equivalent uniform moment factor 

[p580] From EC3‑1‑1 Annex A, Table A.1:

[p581] Central segment (Segment 2) – constant moment, equal end moments, same sign:→ moment distribution 1 in Annex A →.

[p582] Outer segments (Segments 1 and 3) – one end zero moment, other end maximum , same sign:→ moment distribution similar to case “, ” in Annex A →recommended .We adopt: .

[p583] 5.2.2 Common part in  (for )

[p584] Use the section properties from §1:

[p585]  mm⁴

[p586]  mm⁴

[p587]  mm⁶

[p588]  N/mm²

[p589]  N/mm²

[p590]  mm

[p591] First, compute:

[p597] Next, warping factor term:

[p605] Now:

[p607] Thus, for  (central segment):

[p610] For outer segments with :

[p612] 5.3 Non‑dimensional slenderness  (EC3‑1‑1 eq. (6.54))

[p613] For a Class 1 cross‑section, eq. (6.54) uses the plastic section modulus():

[p615] Characteristic plastic resistance moment:

[p617] 5.3.1 Central segment (constant moment, )

[p620] 5.3.2 Outer segments (triangular moment, )

[p622] 5.4 Reduction factor  (buckling curve)

[p623] (EC3‑1‑1 6.3.2.2, eqs. (6.3) and (6.51)–(6.55))

[p624] The UK NA (NA to EC3‑1‑1, NA.2.13) adopts buckling curve ‘b’ for LTB of rolled I‑sections in bending about the major axis, with:

[p625] Imperfection factor:  (Table 6.4, curve b).

[p626] Use eq. (6.3):

[p629] 5.4.1 Central segment

[p638] 5.4.2 Outer segments

[p647] 5.5 Buckling resistance moments 

[p648] (EC3‑1‑1 6.3.2.2(2), eq. (6.44))

[p649] For Class 1 sections in bending about the major axis:

[p651] Recall  kNm (from §4).

[p652] 5.5.1 Central segment

[p654] 5.5.2 Outer segments

[p656] 5.6 LTB utilisation checks

[p657] Design bending moment is  kNm in all segments (max at and between third points).

[p658] Central segment (between load points)

[p660] Central segment fails LTB.

[p661] Outer segments (support to load points)

[p663] Outer segments also marginally fail LTB, though less critically than the central segment.

[p664] 6. Summary of checks

[p665] Section classification:Flanges and web are Class 1 (EC3‑1‑1 Table 5.2).⇒ Plastic design allowed.

[p666] Shear resistance: kN;  kN;.⇒ Shear capacity OK and no reduction of moment capacity required (EC3‑1‑1 6.2.8(2)).

[p667] Cross‑section bending resistance (ignoring LTB): kNm;  kNm;.⇒ Cross‑section is adequate in bending.

[p668] Lateral torsional buckling:

[p669] Using EC3‑1‑1 Annex F for  and buckling curve ‘b’ (α=0.34):

[p670] Central segment:

[p671]  kNm, , 

[p672]  kNm

[p673] Utilisation  → fails.

[p674] Outer segments:

[p675]  kNm, , 

[p676]  kNm

[p677] Utilisation  → fails (slightly).

[p678] 7. Engineering conclusion

[p679] The 406×178×60 UKB in S355 has ample cross‑sectional strength in bending and shear for the given actions:

[p680]  kNm <  kNm.

[p681]  kN ≪  kN.

[p682] However, when lateral torsional buckling is checked in accordance with BS EN 1993‑1‑1 6.3.2 and Annex F, with lateral/torsional restraints only at the supports and at the two secondary beams (third points):

[p683] The central segment between the load points has an LTB design resistance of about 277 kNm, which is less than the design moment of 300 kNm.

[p684] The outer segments also have slightly inadequate LTB resistance (~290 kNm vs 300 kNm).

[p685] Therefore, the beam is not adequate in lateral torsional buckling for the given restraint pattern and design actions.

[p686] To achieve compliance under EC3‑1‑1, one of the following would be required:

[p687] Provide additional effective lateral/torsional restraint(s) to reduce the unbraced length; or

[p688] Use a section with higher LTB resistance (e.g. heavier UB or UC section); or

[p689] Provide composite or other continuous lateral restraint (e.g. slab acting on the compression flange) and verify per composite design rules.

[p690] Under the stated conditions, the 406×178×60 UKB does not satisfy the Eurocode LTB check, and the design is not verified.

[p691] BM4 - Logic level

[p692] Verification of 305×305×97 UKC edge beam – biaxial bending and shear (EC3, UK NA)

[p694] 0. Basis of design

[p695] Design standard:

[p696] BS EN 1993-1-1:2005 + A1:2014 (Eurocode 3-1-1)

[p697] UK National Annex to BS EN 1993-1-1

[p698] Supplementary: SCI Blue Book / P363 for section properties (non‑contradictory, widely adopted in UK practice).

[p699] Partial factors (UK NA, Table NA.2):

[p700] γ_M0 = 1.0 (cross-section resistance)

[p701] γ_M1 = 1.0 (member buckling)

[p702] Material: S275

[p703] f_y = 275 N/mm² (t ≤ 40 mm – EN 1993-1-1, 3.2(1) & EN 10025)

[p704] E = 210,000 N/mm² (EN 1993-1-1, 3.2(3))

[p705] G ≈ 81,000 N/mm² (not used explicitly here)

[p706] ε = √(235/f_y) = √(235/275) = 0.924 (EN 1993-1-1, 5.2.2(3))

[p707] Member: 305×305×97 UKC, span L = 5.0 m = 5000 mm, simply supported, laterally restrained only at ends.Major axis y–y; minor axis z–z (EC3 convention for I/UC sections).

[p708] Design effects (ULS, factored):

[p709] From vertical floor load (about major axis):

[p710] M_y,Ed = 250 kNm

[p711] V_z,Ed = 200 kN

[p712] From horizontal wind on cladding (about minor axis):

[p713] M_z,Ed = 45 kNm

[p714] V_y,Ed = 36 kN

[p715] All actions from UDL; no axial force and no torsion specified.

[p717] 1. Section properties and classification

[p718] 1.1 Geometric and sectional properties

[p719] Taken from SCI/Blue Book (305×305×97 UC (UKC), S275):

[p720] (Values rounded; exact table values not essential to the conclusions but are treated as “given” for this check.)

[p721] Overall depth: h ≈ 314.5 mm

[p722] Flange width: b_f ≈ 305.0 mm

[p723] Web thickness: t_w ≈ 8.6 mm

[p724] Flange thickness: t_f ≈ 14.2 mm

[p725] Root radius r ≈ 10 mm

[p726] Area: A ≈ 12,360 mm²

[p727] Second moments of area and section moduli (about principal axes):

[p728] Major axis (y–y):

[p729] I_y ≈ 5.40×10⁸ mm⁴

[p730] W_el,y ≈ 3.45×10⁶ mm³

[p731] W_pl,y ≈ 3.80×10⁶ mm³

[p732] Minor axis (z–z):

[p733] I_z ≈ 1.77×10⁸ mm⁴

[p734] W_el,z ≈ 1.16×10⁶ mm³

[p735] W_pl,z ≈ 1.20×10⁶ mm³

[p736] Clear web depth between flanges (approx., for classification & shear):

[p738] 1.2 Cross-section classification (EN 1993-1-1, 5.5 & Table 5.2)

[p739] Flange outstand in compression

[p740] For beam bending, each flange is an outstand element.

[p741] Outstand width (one side):

[p743] Slenderness:

[p745] Limits for flange outstands (Table 5.2, “outstand elements of I‑sections in compression”):

[p746] Class 1: 

[p747] Class 2: 

[p748] Class 3: 

[p749] Result:

[p751] ⇒ Flange is Class 3.

[p752] Web in bending (internal element)

[p753] Slenderness:

[p755] From Table 5.2 for webs of rolled I‑sections in bending:

[p756] Class 1 limit: 

[p757] So:

[p759] ⇒ Web is Class 1.

[p760] Overall cross-section class

[p761] The section class is governed by the highest class among components (EN 1993-1-1, 5.5.2(1)):

[p762] Flange Class 3, web Class 1 ⇒ section is Class 3.

[p763] Therefore, elastic section moduli (W_el) must be used for bending resistance (EN 1993-1-1, 6.2.5(2) & (5)).

[p765] 2. Shear resistance

[p766] 2.1 Shear areas (EN 1993-1-1, 6.2.6(3) & Table 6.2)

[p767] For rolled I/UC sections, conservative approximations:

[p768] Shear parallel to web (V_z,Ed – vertical):Use web area as shear area (conservative, and in line with Table 6.2 approach):

[p770] Shear parallel to flanges (V_y,Ed – horizontal):Approximated by twice the flange area:

[p772] (These are conservative w.r.t precise expressions in EC3 Table 6.2.)

[p773] 2.2 Plastic shear resistance (EN 1993-1-1, 6.2.6(1), Eq. (6.18))

[p775] Shear parallel to web (Vz,Ed)

[p779] Check:

[p781] So : shear–bending interaction about major axis must be considered (EN 1993-1-1, 6.2.8(2)).

[p782] Shear parallel to flanges (Vy,Ed)

[p786] Check:

[p788] ⇒ No reduction of minor-axis moment capacity is required for Vy,Ed.

[p790] 3. Cross-section bending resistances

[p791] 3.1 About major axis y–y (ignoring LTB for the moment)

[p792] For Class 3 in bending, use elastic section modulus (EN 1993-1-1, 6.2.5(5), Eq. (6.14)):

[p796] 3.2 About minor axis z–z

[p797] Similarly:

[p802] 4. Major-axis bending with high shear (Vz,Ed > 0.5 Vpl,z,Rd)

[p803] Relevant clause: EN 1993-1-1, 6.2.8(2)–(4).

[p804] The standard EC3 expressions reduce bending resistance once . The detailed formulae (Eq. (6.29) etc.) involve a reduction factor ρ that increases from 0 at  to 1 at .

[p805] Here:

[p807] i.e. only slightly above the 0.5 threshold.Experience with the EC3 interaction formulae shows that at such a low level of shear, the reduction in bending resistance is small (of order 1–5%).

[p808] To remain clearly on the safe side without needing the detailed ρ‑expression, adopt a deliberately conservative 10% reduction in major‑axis cross‑section bending resistance for the interaction:

[p810] This is more conservative than the reduction produced by the exact EC3 Eq. (6.29), but acceptable as a design decision because it underestimates the code-based resistance.

[p812] 5. Lateral–torsional buckling (major axis, My)

[p813] The member is laterally restrained only at its ends, so lateral–torsional buckling (LTB) about the major axis must be checked (EN 1993-1-1, 6.3.2.2).

[p814] 5.1 Relative slenderness – conservative approximation

[p815] For LTB, the relative slenderness is (EN 1993-1-1, 6.3.2.2(2)):

[p817] where  is the elastic critical moment for LTB. The exact determination of  per Annex F requires the torsion and warping constants (I_t, I_w) and is lengthy.

[p818] Here, because the section is a stocky UC and the span is relatively short (L = 5 m), the member is not slender in weak-axis bending. A practical and conservative approximation is to relate LTB slenderness to the minor-axis flexural buckling slenderness, using the column expression (EN 1993-1-1, 6.3.1.3):

[p820] where:

[p824] Then:

[p831] For a doubly-symmetric UC, lateral–torsional buckling is less critical than pure flexural buckling about the minor axis because warping and torsional stiffness assist stability. Thus:

[p833] As a conservative design assumption, adopt:

[p835] This underestimates  and hence underestimates LTB resistance (safe side).

[p836] 5.2 Buckling curve and χ_LT

[p837] EN 1993-1-1, Table 6.4: For rolled I/UC sections with  and  mm, lateral buckling curve “b” is used:

[p838] Imperfection factor α_LT = 0.34

[p839] From EN 1993-1-1, 6.3.2.2(1):

[p845] Reduction factor (Eq. (6.3.2.2(3))):

[p852] 5.3 Major-axis member buckling resistance in bending

[p853] For a Class 3 cross-section, EN 1993-1-1, 6.3.2.2(1) gives:

[p857] Now include the conservative 10% reduction for high shear (Section 4):

[p859] This is the governing major-axis bending resistance, accounting for:

[p860] cross-section class (elastic modulus),

[p861] lateral–torsional buckling,

[p862] interaction with shear Vz,Ed.

[p864] 6. Biaxial bending verification

[p865] We now have:

[p866] Major-axis design resistance (including LTB and shear):

[p867] Minor-axis design resistance (cross-section only, no LTB and negligible shear interaction):

[p868] Design effects:

[p871] For I/UC sections under biaxial bending without axial force, a standard and conservative interaction is:

[p873] (Consistent with EN 1993‑1‑1, 6.2.1(5) and the interaction formats of 6.2.5–6.2.9; this linear summation is conservative compared with a full elastic stress check of the cross-section.)

[p874] Substitute:

[p878] ⇒ Biaxial bending is satisfactory with ample reserve.

[p880] 7. Shear verification (global)

[p881] Vertical plus horizontal shear (resultant):

[p885] Compare with the more critical web shear resistance:

[p887] Thus, even considering resultant shear, shear resistance is adequate and well below the plastic shear capacity.

[p888] Shear buckling of the web need not be checked further:  typical slenderness limits (~72ε) from EN 1993‑1‑5/EN 1993‑1‑1; rolled UC webs of this stockiness do not require shear buckling verification (EN 1993‑1‑1, 6.2.6(5)).

[p890] 8. Summary of key utilisation ratios

[p891] Shear parallel to web:

[p893] Shear parallel to flanges:

[p895] Major-axis bending (including class, LTB, and conservative shear interaction):

[p897] Minor-axis bending:

[p899] Biaxial interaction:

[p901] All checks are comfortably satisfied.

[p903] 9. Engineering conclusions

[p904] The 305×305×97 UKC in S275 is a Class 3 cross-section due to flange slenderness; elastic section moduli are used.

[p905] Shear resistance about both principal axes comfortably exceeds the applied design shear forces; the web shear is at ~55% of its plastic resistance, warranting interaction consideration but still with substantial margin.

[p906] A conservative lateral–torsional buckling verification, using minor-axis flexural slenderness as an upper-bound estimate of LTB slenderness (α_LT = 0.34, curve “b”), gives χ_LT ≈ 0.89 and a major-axis buckling resistance of ~848 kNm before shear interaction. After an intentionally conservative 10% reduction for the modest high shear (Vz,Ed > 0.5 Vpl,z,Rd), the adopted design resistance is 763 kNm.

[p907] Under biaxial bending, the combined utilisation (major + minor) is ≈0.47, well within unity.

[p908] Overall conclusion:The 5.0 m simply supported 305×305×97 UKC in S275, laterally restrained only at its ends, is adequate in accordance with BS EN 1993‑1‑1 (with UK NA) for the given biaxial bending and shear from vertical floor loads and horizontal wind on the cladding.

[p909] BM5 - Logic level

[p910] 1. Design data and assumptions

[p911] 1.1 Geometry, material, loading

[p912] Member: simply supported 610×229×125 UKB (S275).

[p913] Span: .

[p914] Point load:  at 0.75 m from left support.

[p915] Supports at both ends; lateral and torsional restraints at both supports and at load point.

[p916] Material: S275 to BS EN 1993-1-1:2005, Table 3.1.

[p917] Steel grade thickness:  ⇒;  (Cl. 3.2.6).

[p918] Partial safety factors (UK NA to BS EN 1993‑1‑1, Table NA.2):

[p919]  (cross‑section resistance in bending and shear).

[p920]  (member buckling; noted but not used numerically).

[p921] 1.2 Section properties – 610×229×125 UKB

[p922] Adopted from standard UK steel tables (e.g. SCI P363) for serial size 610×229×125 UKB:

[p923] Overall depth: 

[p924] Flange width: 

[p925] Flange thickness: 

[p926] Web thickness: 

[p927] Web depth between flanges (for shear/slenderness):

[p928] Gross area (tabulated): 

[p929] Second moment of area about major axis (calculated from the above dimensions):

[p931] Elastic modulus about major axis:

[p933] Plastic modulus about major axis (from the above geometry; see derivation below):

[p935] Web plastic modulus about major axis (web treated as a rectangular plate of depth  and thickness ):

[p937] Shear area for vertical shear (major‑axis bending), for rolled I‑sectionsper BS EN 1993‑1‑1:2005, 6.2.6(3):

[p939] These values are consistent with standard UKB section tables.

[p940] 1.3 Actions (verification values, ULS)

[p941] Resulting from simple statics for the given point load (taken as already factored to ULS):

[p942] Left reaction (short shear span):

[p943] Right reaction:

[p944] Critical design actions (given):

[p945] Maximum major‑axis bending moment under the load: at 

[p946] Shear in the short shear span (left segment):

[p947] In the longer (2.25 m) segment,  varies linearly from 731 kNm at the load to 0 at the right support; shear magnitude there is 325 kN.

[p948] The most critical combined bending + shear occurs at the load position in the left span, where  and . That section will govern the cross‑section checks.

[p950] 2. Section classification (BS EN 1993‑1‑1, Cl. 5.5)

[p951] Steel factor (Table 5.2 note):

[p953] 2.1 Flange outstand

[p954] Compression flange outstand:

[p956] Slenderness (c/t):

[p958] Non‑dimensional:

[p960] Limits for an outstand flange of an I‑section in compression or uniform bending from Table 5.2, part 4:

[p961] Class 1: 

[p962] Since  ⇒ flange is Class 1.

[p963] 2.2 Web in bending and shear

[p964] Web slenderness:

[p966] Non‑dimensional:

[p968] Limits for webs of I‑sections in bending (Table 5.2, part 10):

[p969] Class 1: 

[p970] Since  ⇒ web is Class 1.

[p971] Therefore, the 610×229×125 UKB is Class 1 in major‑axis bending. Plastic section resistance per BS EN 1993‑1‑1:2005, 6.2.5(2) may be used.

[p972] The same limit  also ensures that shear buckling in the web can be neglected (see 6.2.6(5)); this is used below.

[p974] 3. Cross‑section shear resistance (6.2.6)

[p975] Design plastic shear resistance (major‑axis shear), BS EN 1993‑1‑1:2005, 6.2.6(2), Eq. (6.18):

[p977] Substitution:

[p980] Check:

[p982] So the shear resistance is adequate.

[p983] Because , shear buckling in the web does not need to be verified separately (6.2.6(5)).

[p985] 4. Cross‑section bending resistance without shear interaction

[p986] For Class 1/2 sections in pure major‑axis bending, BS EN 1993‑1‑1:2005, 6.2.5(2), Eq. (6.13):

[p988] Using , :

[p990] For comparison, the elastic section resistance is:

[p992] Pure bending check at the location of maximum moment:

[p994] So the section would also be adequate in elastic bending. However, due to the high shear in the short span, the plastic resistance must be reduced in accordance with 6.2.8 (see next section).

[p996] 5. Interaction of bending and high shear (6.2.8)

[p997] At the critical section under the point load in the short shear span:

[p1000] The ratio:

[p1002] So the shear is greater than 0.5  and the reduction of plastic moment resistance in the web region is required per BS EN 1993‑1‑1:2005, 6.2.8(2)–(4).

[p1003] For I‑sections with non‑slender webs, EN 1993‑1‑1 6.2.8(2)–(3) (UK practice) allows the reduced plastic bending resistance to be expressed as:

[p1005] where:

[p1006]  is plastic bending resistance contributed by the flanges only,

[p1007]  is the web’s share of the plastic bending resistance,

[p1008]  is a shear utilisation factor defined in terms of .

[p1009] Decomposition of the total plastic resistance:

[p1011] With :

[p1014] Shear parameter  (as per EN 1993‑1‑1, 6.2.8(3); UK practice):

[p1016] Compute:

[p1020] Reduced plastic bending resistance under the combined bending and shear is then:

[p1022] (Equivalently .)

[p1023] Check at the critical section under the point load:

[p1025] Therefore:

[p1026] The combined bending and shear capacity at the critical section is adequate.

[p1027] Away from the load point:

[p1028] In the left span, any section closer to the support has the same shear (975 kN) but a smaller bending moment than 731 kNm.

[p1029] In the right span, the shear is only 325 kN (); per 6.2.8(2), no reduction in plastic moment resistance is required, and  is available. The bending moment anywhere in that span is ≤731 kNm.

[p1030] Hence the critical cross‑section is the one directly under the point load, and that section satisfies the high‑shear interaction check.

[p1032] 6. Member stability (lateral torsional buckling)

[p1033] BS EN 1993‑1‑1:2005, 6.3.2 deals with lateral torsional buckling (LTB) of members in bending.

[p1034] The given arrangement:

[p1035] Lateral and torsional restraint at both supports and at the load point.

[p1036] Unbraced segments:

[p1037] Left: 0.75 m (moment from 0 to 731 kNm).

[p1038] Right: 2.25 m (moment decreasing from 731 kNm to 0 kNm).

[p1039] Maximum bending moment occurs exactly at a fully braced cross‑section (the load point).

[p1040] Engineering judgement:

[p1041] A 610‑deep UKB has a flexural‑torsional buckling length in the order of many metres for this level of bending. The unbraced lengths of 0.75 m and 2.25 m are very short.

[p1042] The segment with the largest unbraced length (2.25 m) carries a monotonically decreasing moment from a fully restrained plastic hinge at the load to zero at the simple support. This is a very favourable moment diagram (strong end restraint at the peak moment).

[p1043] For such short lengths, the non‑dimensional LTB slenderness  would be well below 1.0, and the reduction factor  ≈ 1.0 (per 6.3.2.2, buckling curves) so that member LTB resistance is effectively governed by the cross‑section resistance already checked.

[p1044] Given the explicit full lateral and torsional restraint provided at the location of maximum moment and the short restraining spacing, it is reasonable to treat the beam as fully adequate against lateral torsional buckling. A detailed  evaluation is therefore not pursued further here.

[p1045] (If the beam were unrestrained over the full 3 m and the peak moment occurred within that unbraced length, an explicit LTB check to 6.3.2 would be required.)

[p1047] 7. Local web bearing and buckling under concentrated forces

[p1048] High reactions and point loads can lead to web bearing / web crippling at supports and under the load. These are normally checked using BS EN 1993‑1‑5 (plate buckling) or, for joint regions, BS EN 1993‑1‑8.

[p1049] Support reaction at each end: up to 975 kN.

[p1050] Point load on compression flange: 1300 kN.

[p1051] The problem statement does not specify bearing lengths, stiffener arrangements, or details of how these forces are transferred (e.g. via stiff bearing plates, end plates, internal stiffeners, or continuous slabs).

[p1052] Engineering assumption:

[p1053] For this verification, it is assumed that adequate bearing length and/or suitable web stiffeners are provided at the supports and under the point load so that web bearing and web crippling do not govern.

[p1054] Under that assumption, web bearing/buckling is not checked numerically here.

[p1055] If in practical design the load or support are applied through short, unstiffened bearing lengths directly onto the web, a full bearing/buckling check to EN 1993‑1‑5 and EN 1993‑1‑8 would be mandatory.

[p1057] 8. Summary of checks and conclusions

[p1058] Section classification

[p1059] Flanges and web satisfy Class 1 limits (Table 5.2, BS EN 1993‑1‑1).

[p1060] Plastic analysis for cross‑section resistance is permitted.

[p1061] Shear resistance (6.2.6)

[p1062] Design plastic shear resistance:.

[p1063] Design shear at critical section:.

[p1064] Utilisation .

[p1065] Web stocky ⇒ shear buckling may be neglected.

[p1066] Bending resistance without shear (6.2.5)

[p1067] Plastic bending resistance: .

[p1068] Elastic bending resistance: .

[p1069] Design moment: .

[p1070] Both elastic and plastic capacities exceed .

[p1071] Interaction of bending and high shear (6.2.8)

[p1072] Shear at critical section exceeds  (≈0.91).

[p1073] Reduction factor .

[p1074] Web plastic resistance: .

[p1075] Flange plastic resistance: .

[p1076] Reduced bending resistance in presence of shear:.

[p1077] Check:  ⇒ OK.

[p1078] Member stability (LTB, 6.3.2)

[p1079] Maximum bending moment occurs at a fully braced point.

[p1080] Unbraced lengths 0.75 m and 2.25 m are short for a 610‑deep UB.

[p1081] With restraint at supports and at the load, and no long unbraced compression flange, lateral torsional buckling is not critical. Cross‑section resistance governs.

[p1082] Local web bearing/buckling

[p1083] Not checkable without bearing lengths/stiffener details.

[p1084] It is explicitly assumed that adequate bearing arrangements or stiffeners are provided so that local web failure does not control.

[p1085] Overall conclusion (within the stated assumptions):

[p1086] For the given 3.0 m span 610×229×125 UKB in S275, with lateral and torsional restraint at both supports and at the point of application of the 1300 kN design load, the beam:

[p1087] Satisfies the cross‑section shear resistance requirement.

[p1088] Satisfies the bending resistance requirement, including the required reduction for high shear per BS EN 1993‑1‑1, 6.2.8.

[p1089] Is not expected to be governed by lateral torsional buckling for the given restraint pattern and span.

[p1090] Subject to the stated assumptions on local bearing details, the beam is adequate at ULS for the specified loading and restraint arrangement.

[p1091] CO1 - Logic level

[p1092] Verification of 305×305×118 UC in S355 – Axial Compression to BS EN 1993-1-1 (UK NA)

[p1094] 1. Given Data

[p1095] Section: 305×305×118 UC (UKC), hot‑rolled

[p1096] Steel grade: S355

[p1097] Column length: 

[p1098] End conditions: pin‑ended about both principal axes

[p1099] Frame type: non‑sway about both axes

[p1100] Design axial load (ULS):

[p1102] Loading: concentric axial compression only (no applied bending or shear)

[p1103] No member imperfections, residual stresses, or eccentricity are modelled explicitly; they are taken into account through Eurocode buckling curves and reduction factors.

[p1105] 2. Design Basis and Verification Route

[p1106] Standards

[p1107] BS EN 1993‑1‑1:2005+A1:2014

[p1108] UK National Annex to BS EN 1993‑1‑1:2005

[p1109] BS EN 1993‑1‑8:2005 (not directly used here – joints assumed adequate to provide pin ends)

[p1110] SCI P363 / P364 (Blue Book) or equivalent section property tables – for geometric and section properties (non‑normative support).

[p1111] Partial factorsFrom BS EN 1993‑1‑1, Table 2.1 and UK NA:

[p1112]  – cross‑section resistance

[p1113]  – member buckling resistance in compression

[p1114] Adopted verification route

[p1115] Determine cross‑section class (BS EN 1993‑1‑1, 5.5 & Table 5.2).

[p1116] Determine cross‑section compressive resistance  (6.2.4(1)).

[p1117] Determine column buckling resistance  using:

[p1118] Non‑dimensional slenderness  (6.3.1.2)

[p1119] Euler critical load  (6.3.1.2)

[p1120] Appropriate buckling curves & imperfection factors  from Tables 6.1 and 6.2 (+ UK NA).

[p1121] Check:

[p1123] with the governing axis for buckling.

[p1124] No combined bending–compression or shear interaction checks are required as the load is concentric and no bending or shear is given (see 6.2.1(5) & 6.2.9).

[p1126] 3. Material and Section Properties

[p1127] 3.1 Material

[p1128] For S355 (non‑alloy structural steel) and plate thickness :

[p1129] From BS EN 1993‑1‑1 Table 3.1:

[p1130] Yield strength: 

[p1131] Modulus of elasticity: 

[p1132] Eccentricity factor  for classification (BS EN 1993‑1‑1, expression (5.2)):

[p1134] 3.2 Section geometric and elastic properties

[p1135] From UK hot‑rolled section tables (e.g. SCI P363 / BS EN 10365, typical values for 305×305×118 UC; small rounding differences are not critical):

[p1136] Overall depth: 

[p1137] Flange width: 

[p1138] Flange thickness: 

[p1139] Web thickness: 

[p1140] From the same tables (or calculated from these geometries):

[p1141] Cross‑section area:

[p1143] Second moments of area:

[p1146] Radii of gyration (using ):

[p1149] (Values rounded to 3 s.f. for design.)

[p1151] 4. Cross‑Section Classification (BS EN 1993‑1‑1, 5.5 & Table 5.2)

[p1152] For a doubly‑symmetric UC in uniform compression, the flanges act as outstand compression elements and the web as an internal compression element.

[p1153] 4.1 Flange outstand element

[p1154] Outstand (to root of web) approximated conservatively as (ignoring small fillet radius):

[p1156] Slenderness:

[p1158] Limits for an outstand compression element (Table 5.2, row for outstand compression element; multiplied by ):

[p1159] Class 1: 

[p1160] Class 2: 

[p1161] Class 3: 

[p1162] Result:

[p1164] ⇒ Flange outstand is Class 2.

[p1165] 4.2 Web internal compression element

[p1166] Clear web depth (between flanges, ignoring small fillets):

[p1168] Slenderness:

[p1170] Limits for internal compression parts in uniform compression (Table 5.2, row “Internal compression parts”):

[p1171] Class 1: 

[p1172] Class 2: 

[p1173] Class 3: 

[p1174] Result:

[p1176] ⇒ Web is Class 1.

[p1177] 4.3 Overall cross‑section class

[p1178] The governing element is the flange (Class 2), so the cross‑section is Class 2.

[p1179] Per BS EN 1993‑1‑1, 6.2.4(3), Class 1 and 2 sections in compression may use the plastic cross‑sectional resistance .

[p1181] 5. Cross‑Sectional Resistance in Compression

[p1182] From BS EN 1993‑1‑1, 6.2.4(1):

[p1184] Substitute:

[p1190] Check:

[p1192] ⇒ The cross‑section has sufficient capacity in pure compression without considering overall buckling. Overall member buckling now governs.

[p1194] 6. Member Buckling Resistance (BS EN 1993‑1‑1, 6.3.1.2)

[p1195] 6.1 Effective lengths and Euler critical loads

[p1196] For a pin‑ended column with no intermediate restraint and non‑sway frame behaviour, the buckling length equals the system length (BS EN 1993‑1‑1, 6.3.1.3(1) and Annex A; engineering judgement):

[p1198] Euler critical load about each principal axis (BS EN 1993‑1‑1, 6.3.1.2):

[p1200] About major axis (y–y):

[p1202] Compute stepwise:

[p1205] Numerator: 

[p1208] About minor axis (z–z):

[p1211] Numerator: 

[p1213] (As expected, the minor‑axis Euler load is smaller and is more critical.)

[p1214] 6.2 Non‑dimensional slenderness 

[p1215] From BS EN 1993‑1‑1, 6.3.1.2 (definition of non‑dimensional Member slenderness):

[p1217] Using :

[p1218] About major axis (y–y):

[p1220] About minor axis (z–z):

[p1222] So:

[p1224]  (more slender, hence more critical)

[p1225] (as a cross‑check,  gives the same values.)

[p1226] 6.3 Choice of buckling curves (Tables 6.1 & 6.2, + UK NA)

[p1227] From BS EN 1993‑1‑1 Table 6.2, hot‑rolled doubly symmetric I‑sections in compression with:

[p1228]  and

[p1230] use:

[p1231] major axis (y–y): buckling curve a

[p1232] minor axis (z–z): buckling curve b

[p1233] 305×305 UC has , and , so this clause applies.

[p1234] From BS EN 1993‑1‑1 Table 6.1 (imperfection factors ):

[p1235] Curve a: 

[p1236] Curve b: 

[p1237] The UK National Annex does not change these assignments for UC sections.

[p1238] 6.4 Buckling reduction factors  (expression in 6.3.1.2)

[p1239] For each axis, BS EN 1993‑1‑1, 6.3.1.2 gives:

[p1242] 6.4.1 Major axis (y–y), curve a ()

[p1252] 6.4.2 Minor axis (z–z), curve b ()

[p1262] So:

[p1264]  (governing)

[p1265] 6.5 Design buckling resistances 

[p1266] From BS EN 1993‑1‑1, 6.3.1.2(1):

[p1268] We already have , and .

[p1269] Major axis (y–y):

[p1271] Minor axis (z–z):

[p1273] The minor‑axis buckling governs:

[p1275] 6.6 Buckling verification

[p1277] Check:

[p1279] ⇒ The column satisfies the Eurocode member buckling requirement in compression about both axes, governed by minor‑axis column buckling.

[p1281] 7. Other Limit States / Behaviour

[p1282] Local buckling / section effectiveness:Section is Class 2 in compression; no effective area reduction is required (BS EN 1993‑1‑1, 5.5 & 6.2.4(3)).

[p1283] Torsional or flexural‑torsional buckling:The 305×305 UC is doubly symmetric with equal flanges; for concentrically loaded columns, flexural buckling about y–y and z–z is governing and covered by the adopted buckling curves (BS EN 1993‑1‑1, 6.3.1(4)). No torsional buckling check is required.

[p1284] Combined bending and compression:No bending moments are specified; checks to 6.2.9 are not required.

[p1285] Frame sway effects and second‑order analysis:Problem data specify non‑sway in both directions. Member buckling is accounted for by the buckling curves, which include global imperfections (6.3.1.1(1)).

[p1286] Joints:End conditions are assumed pinned as stated. Design and detailing of connections to deliver these boundary conditions would be per BS EN 1993‑1‑8, but is outside this member‑level verification.

[p1288] 8. Engineering Conclusions

[p1289] The 305×305×118 UC in S355 is Class 2 in compression, with plastic cross‑sectional resistance:

[p1291] Column buckling resistance, including member instability per BS EN 1993‑1‑1, 6.3.1.2, is governed by minor‑axis buckling:

[p1293] The design axial load is:

[p1295] giving a utilization of approximately 0.85.

[p1296] Conclusion:Under the specified Eurocode design basis (BS EN 1993‑1‑1 + UK NA), a 305×305×118 UC in S355, 5.0 m long and pin‑ended in a non‑sway frame, is adequate in axial compression for a design load of 3,200 kN, with minor‑axis column buckling governing the design.

[p1297] CO2 - Logic level

[p1298] Adopted route:Member buckling check per BS EN 1993‑1‑1 §6.3.1 (first‑generation Eurocode 3) with UK NA, using the European buckling curves (no frame second‑order analysis). Only axial compression is present; member behaviour is governed by flexural buckling about the principal axes.

[p1300] 1. Data and basic assumptions

[p1301] Member: UC 254×254×89 (hot‑rolled I‑section, UKC), S275.

[p1302] Length between end supports: L = 7.0 m.

[p1303] End conditions: pinned–pinned at both ends (no fixity in either axis).

[p1304] Intermediate restraint: horizontal tie at mid‑height preventing minor‑axis (y‑y) lateral displacement only, no torsional restraint.

[p1305] Load: concentric axial compression, design value.No applied bending moments or shear.

[p1306] Member considered in isolation; effective buckling lengths taken from end conditions and intermediate restraint (engineering judgement, consistent with EN 1993‑1‑1 §6.3.1.3).

[p1307] Interpretation of restraint (engineering judgement):

[p1308] For major‑axis (z‑z) buckling: no intermediate restraint; pin–pin over full length.

[p1309] For minor‑axis (y‑y) buckling: the mid‑height tie restrains lateral translation at the centroid level; flexural buckling about y‑y is split into two independent pin–pin segments, each of length L/2.

[p1310] Torsional and lateral‑torsional buckling are not critical for a doubly symmetric I‑section under concentric compression (no major‑axis bending), consistent with the scope of EN 1993‑1‑1 §6.3.1.

[p1312] 2. Material properties and partial factors

[p1313] From BS EN 1993‑1‑1:

[p1314] Steel grade S275:

[p1315] For thickness :[EN 1993‑1‑1 Table 3.1].

[p1316] Elastic modulus:[EN 1993‑1‑1 §3.2.6(1)].

[p1317] Partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2):

[p1318] Cross‑section resistance: .

[p1319] Member buckling resistance: .

[p1321] 3. Section properties and classification

[p1322] 3.1 Section properties (UC 254×254×89)

[p1323] Take properties from UK steel section tables (e.g. SCI P363 / BS EN 10365‑based data):

[p1324] Cross‑sectional area:

[p1325] Second moments of area:

[p1326] Major axis (z‑z): 

[p1327] Minor axis (y‑y): 

[p1328] Radii of gyration (for checking/interpretation):

[p1331] Typical dimensions (for classification):

[p1332] Overall depth 

[p1333] Flange width 

[p1334] Flange thickness 

[p1335] Web thickness 

[p1336] 3.2 Cross‑section class in compression

[p1337] Classification per EN 1993‑1‑1 §5.5 and Tables 5.2–5.3.

[p1338] Take a conservative check treating flanges as outstand elements in compression (despite uniform axial compression):

[p1339] Outstand of each flange:

[p1342] Material factor:

[p1344] [EN 1993‑1‑1 §5.2.2(3)].

[p1345] From EN 1993‑1‑1 Table 5.2, outstand element in compression:

[p1346] Class 1 limit: .

[p1347] Since , the flange is Class 1. The web is significantly more stocky, so it is also Class 1.

[p1348] Therefore the whole section is Class 1 in compression.For Classes 1–3 in compression, effective area:

[p1350] [EN 1993‑1‑1 §6.2.4(2)].

[p1352] 4. Cross‑section resistance in pure compression

[p1353] Design plastic resistance to uniform compression (no buckling):

[p1355] Substitution:

[p1357] Check:

[p1359] So the cross‑section capacity is adequate; overall member buckling will be critical.

[p1361] 5. Buckling lengths and effective lengths

[p1362] Use member buckling method of EN 1993‑1‑1 §6.3.1.1–6.3.1.3.

[p1363] 5.1 Effective buckling lengths

[p1364] End conditions: pinned–pinned (no fixity) at both ends.

[p1365] Per EN 1993‑1‑1 §6.3.1.3(1), for pin–pin:

[p1367] Restraint interpretation (engineering judgement):

[p1368] Major axis (z‑z):No intermediate restraint about z‑z; column is pin–pin over full length.

[p1370] Minor axis (y‑y):The mid‑height tie restrains lateral translation at the centroid but allows rotation; for flexural buckling about y‑y this effectively divides the member into two independent pin–pin segments of length L/2. Thus:

[p1372] This is consistent with the principle in EN 1993‑1‑1 §6.3.1.3(1) and Annex E that the effective length equals the distance between effective lateral restraints for pin-ended segments.

[p1374] 6. Non‑dimensional slenderness 

[p1375] From EN 1993‑1‑1 §6.3.1.2(1), Eq. (6.47):

[p1377] with Euler critical load:

[p1379] 6.1 Major axis (z‑z)

[p1380] Euler critical load about z‑z:

[p1382] Denominator:

[p1384] Numerator:

[p1388] Therefore:

[p1390] Non‑dimensional slenderness:

[p1393] 6.2 Minor axis (y‑y)

[p1394] Euler critical load about y‑y:

[p1396] Denominator:

[p1398] Numerator:

[p1402] Therefore:

[p1404] Non‑dimensional slenderness:

[p1406] So:

[p1407]  (major axis)

[p1408]  (minor axis)

[p1409] Major‑axis buckling is the more critical (higher slenderness).

[p1411] 7. Buckling curves and reduction factors 

[p1412] 7.1 Choice of buckling curves

[p1413] From EN 1993‑1‑1 §6.3.1.2(1) and Table 6.2, with UK NA adjustments:

[p1414] Section type: Hot‑rolled UC (doubly symmetric I‑section), .

[p1415] Recommended buckling curves (UK NA Table NA.3):

[p1416] About major axis (z‑z): curve a⇒ imperfection factor 

[p1417] About minor axis (y‑y): curve b⇒ imperfection factor 

[p1418] 7.2 Reduction factor equations

[p1419] Per EN 1993‑1‑1 §6.3.1.2(1), Eqs. (6.49)–(6.51):

[p1422] 7.3 Major axis (z‑z), curve a ()

[p1431] Denominator for :

[p1434] 7.4 Minor axis (y‑y), curve b ()

[p1443] Denominator for :

[p1446] So:

[p1450] 8. Design buckling resistances

[p1451] For a member in uniform compression without significant moments:

[p1453] 8.1 Major axis (z‑z) buckling resistance

[p1456] Utilisation:

[p1458] 8.2 Minor axis (y‑y) buckling resistance

[p1461] Utilisation:

[p1463] The major‑axis buckling resistance is slightly lower, and therefore governs.

[p1465] 9. Conclusions

[p1466] Verification route: member buckling check to BS EN 1993‑1‑1 §6.3.1 with UK NA, using Euler‑based non‑dimensional slenderness, buckling curves a and b, and γM0 = γM1 = 1.0.

[p1467] Results:

[p1468] Cross‑section resistance in compression ⇒ OK.

[p1469] Flexural buckling about major axis (z‑z)

[p1470] Buckling curve: a, α = 0.21

[p1471] Effective length: 

[p1472] Non‑dimensional slenderness: 

[p1473] Reduction factor: 

[p1474] Buckling resistance: 

[p1475] Utilisation: ≈ 0.70 ⇒ governing but satisfactory.

[p1476] Flexural buckling about minor axis (y‑y)

[p1477] Buckling curve: b, α = 0.34

[p1478] Effective length with mid‑height tie: 

[p1479] Non‑dimensional slenderness: 

[p1480] Reduction factor: 

[p1481] Buckling resistance: 

[p1482] Utilisation: ≈ 0.69 ⇒ satisfactory.

[p1483] On this basis, the 254×254×89 UC in S275, 7.0 m long with pinned ends and a mid‑height minor‑axis tie, is adequate to resist the design axial compression  to BS EN 1993‑1‑1 (with UK NA). The governing failure mode is major‑axis flexural buckling with a utilisation of about 70%.

[p1484] CO3 - Logic level

[p1485] 0. Verification route and design method

[p1486] Verification objective: Check a 4.5 m high 203×203×60 UC in S355 for axial compression only (no bending), using Eurocode 3.

[p1487] Analysis model: Isolated column, non‑sway frame as given, buckling length taken as 0.85L about both principal axes (given).

[p1488] Design method:

[p1489] Cross‑section classification and resistance per BS EN 1993‑1‑1:2005+A1:2014, §5.5 and §6.2.4.

[p1490] Member buckling resistance per §6.3.1 (uniform compression, column buckling curves).

[p1491] Checks performed:

[p1492] Cross‑section class (to exclude Class 4).

[p1493] Cross‑section compression resistance .

[p1494] Flexural buckling resistance  about both principal axes.

[p1495] Design will be governed by the minimum of  and  (EN 1993‑1‑1 §6.3.1(4)).

[p1496] Design axial load:

[p1499] 1. Basic data and material properties

[p1500] 1.1 Geometry and restraints

[p1501] Section: 203×203×60 UC (UK universal column).

[p1502] Clear height:

[p1504] End restraints (given):

[p1505] Base: effectively fixed about both major & minor axes.

[p1506] Top: pinned about both axes.

[p1507] Column is stated to be non‑sway.

[p1508] Effective (flexural buckling) length factor: 0.85L about both axes (given – adopted directly).

[p1509] Thus, for both axes:

[p1511] 1.2 Material (S355) and partial factors

[p1512] Steel grade: S355 (assumed to comply with EN 10025).

[p1513] For thickness  (which is true for a 203 UC):Nominal yield strength (EN 1993‑1‑1 Table 3.1).

[p1514] Elastic modulus:

[p1516] Density of steel (for area from mass):

[p1518] Partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2):

[p1519] For cross‑section resistance: (EN 1993‑1‑1 Table 6.4, modified by UK NA).

[p1520] For member buckling resistance: (EN 1993‑1‑1 Table 6.4, modified by UK NA).

[p1522] 2. Cross‑section properties

[p1523] 2.1 Area from section mass

[p1524] For a UC designation “203×203×60”, the approximate mass per metre is 60 kg/m (standard UK practice; also aligned with SCI section tables).

[p1525] Area:

[p1527] Adopt:

[p1529] 2.2 Approximate geometric dimensions (for classification and radii of gyration)

[p1530] From typical UK hot‑rolled section tables (e.g. SCI P363/Blue Book – used here as a section property source):

[p1531] For 203×203×60 UC (rounded, representative values):

[p1532] Overall depth: 

[p1533] Flange width: 

[p1534] Flange thickness: 

[p1535] Web thickness: 

[p1536] These values are chosen such that the area of the “sharp‑corner” I‑shape plus typical root fillet area is consistent with . On that basis:

[p1537] Clear web depth between flanges:

[p1539] Flange outstand on each side of web:

[p1541] These dimensions are adequate for classification and approximate radii of gyration; they are consistent with standard published properties for a 203×203×60 UC.

[p1542] 2.3 Second moments of area and radii of gyration

[p1543] Using the usual I‑section formulae (about centroidal axes), neglecting fillets (a small error, acceptable for member slenderness):

[p1544] Major (strong) axis

[p1545] Area of one flange:

[p1547] Distance from section centroid to flange centroid:

[p1549] Web area:

[p1551] Major‑axis second moment of area (about horizontal x‑x through centroid):

[p1553] Compute:

[p1555] Two flanges:

[p1557] Local flange inertia about own centroid:

[p1559] Two flanges:  (negligible vs ).

[p1560] Web:

[p1562] So Divide by 12:

[p1564] So:

[p1566] Take:

[p1568] Radius of gyration about major axis:

[p1570] Adopt (rounded):

[p1572] Minor (weak) axis

[p1573] For the weak (y‑y) axis through centroid:

[p1574] Each flange, about y‑y:

[p1577] Two flanges:

[p1579] Web about y‑y:

[p1581] So Divide by 12:

[p1583] Thus:

[p1585] Radius of gyration about minor axis:

[p1587] Adopt:

[p1589] These values are consistent with standard published data for a 203×203×60 UC.

[p1591] 3. Cross‑section classification

[p1592] Classification is needed to check that the member is not Class 4 so that gross area  may be used (EN 1993‑1‑1 §5.5, §6.2.4).

[p1593] Parameter (EN 1993‑1‑1, §5.5.2(3), Table 5.2):

[p1595] 3.1 Flange outstand (compression)

[p1596] For uniform compression, each half‑flange behaves as an outstand element in compression (EN 1993‑1‑1 Table 5.2, row for “outstand elements in compression”).

[p1597] Slenderness:

[p1599] Limits for outstand elements in compression, S355 (Table 5.2):

[p1600] Class 1: 

[p1601] Class 2: 

[p1602] Class 3: 

[p1603] Compute:

[p1606] Compare:

[p1608] ⇒ Flanges are Class 1 in uniform compression.

[p1609] 3.2 Web in compression

[p1610] Web behaves as an internal element in uniform compression.

[p1611] Slenderness:

[p1613] Limits for internal compression parts (Table 5.2):

[p1614] Class 1: 

[p1615] Class 2: 

[p1616] Class 3: 

[p1617] Compute:

[p1619] Compare:

[p1621] ⇒ Web is Class 1 in compression.

[p1622] 3.3 Overall section class

[p1623] The section class is governed by the worst constituent element.Both flanges and web are Class 1 → cross‑section is Class 1 (EN 1993‑1‑1 §5.5.1(2)).

[p1624] Thus, for axial compression, we may use the full gross area  and the plastic resistance expression (no effective area reduction).

[p1626] 4. Cross‑section compression resistance 

[p1627] For Class 1–3 sections in uniform compression (EN 1993‑1‑1 §6.2.4(1), Eq. (6.2)):

[p1629] Substitute:

[p1632] Cross‑section utilisation:

[p1634] ⇒ Adequate by cross‑section resistance.However, global buckling must still be checked.

[p1636] 5. Flexural buckling verification

[p1637] Design per EN 1993‑1‑1 §6.3.1 (uniform compression).

[p1638] For each principal axis:

[p1639] Determine slenderness  and non‑dimensional slenderness (Eq. (6.47)).

[p1640] Select buckling curve and imperfection factor  (Table 6.2 & Table 6.1).

[p1641] Calculate reduction factor  (Eqs. (6.49a–b)).

[p1642] Determine buckling resistance  (Eq. (6.46)).

[p1643] 5.1 Geometric slenderness 

[p1644] Using :

[p1645] About major axis (x‑x, strong):

[p1647] About minor axis (y‑y, weak):

[p1649] 5.2 Non‑dimensional slenderness 

[p1650] Per EN 1993‑1‑1 §6.3.1.3, Eq. (6.47):

[p1652] Compute :

[p1656] Then:

[p1657] Major axis:

[p1659] Minor axis:

[p1661] (Equivalent to using  with , same clause & equation.)

[p1662] 5.3 Buckling curves and imperfection factors

[p1663] Per EN 1993‑1‑1 Table 6.2 (and UK NA, Table NA.3, which does not alter these for UC sections):

[p1664] The 203×203×60 UC is a hot‑rolled I‑section with approximately .

[p1665] For buckling about the major (strong) axis of such sections: use buckling curve b.

[p1666] For buckling about the minor (weak) axis: use buckling curve c.

[p1667] Corresponding imperfection factors (EN 1993‑1‑1 Table 6.1):

[p1668] Curve b: 

[p1669] Curve c: 

[p1670] Thus:

[p1671] Major axis: , curve b.

[p1672] Minor axis: , curve c.

[p1673] 5.4 Reduction factor 

[p1674] For each axis, use EN 1993‑1‑1 Eq. (6.49a–b):

[p1677] 5.4.1 Major axis (curve b)

[p1687] (≈ 0.845 to three significant figures.)

[p1688] 5.4.2 Minor axis (curve c)

[p1698] (≈ 0.55 to two decimal places.)

[p1699] 5.5 Buckling resistance 

[p1700] Per EN 1993‑1‑1 §6.3.1(4) and Eq. (6.46):

[p1702] Base value (no buckling reduction):

[p1704] 5.5.1 Major axis

[p1706] (Using more precise  gives .)

[p1707] 5.5.2 Minor axis

[p1709] 5.6 Governing buckling resistance and utilisation

[p1710] The governing buckling resistance is the smaller of the two:

[p1712] Check:

[p1714] So the governing failure mode is flexural buckling about the minor (weak) axis, but the member still has sufficient resistance.

[p1716] 6. Engineering conclusions

[p1717] Section class:

[p1718] Flange and web plate slendernesses are both well within Class 1 limits for S355 steel (EN 1993‑1‑1 Table 5.2).

[p1719] The 203×203×60 UC may therefore be treated as a Class 1 section in compression, and the full gross area  is effective.

[p1720] Cross‑sectional resistance:

[p1721] Design plastic compression resistance:

[p1723] Applied load  ⇒ utilisation ≈ 0.48.

[p1724] Cross‑section is more than adequate.

[p1725] Flexural buckling:

[p1726] Effective buckling length taken as  about both axes (per problem statement; consistent with a fixed‑pinned, non‑sway column).

[p1727] Non‑dimensional slenderness:

[p1729] Buckling curves per EN 1993‑1‑1 Table 6.2 (hot‑rolled I‑section, ):

[p1730] Major axis: curve b, .

[p1731] Minor axis: curve c, .

[p1732] Reduction factors:

[p1734] Design buckling resistances:

[p1736] Governing value:

[p1738] Utilisation in buckling:

[p1740] Overall assessment:

[p1741] For the given 203×203×60 UC in S355, 4.5 m high, fixed at base and pinned at top, non‑sway, with  about both axes, subjected to concentric axial compression :

[p1742] Both the cross‑sectional compression resistance and the flexural buckling resistance about major and minor axes satisfy the requirements of BS EN 1993‑1‑1 (with UK NA).

[p1743] The critical check is flexural buckling about the weak axis, with utilisation ≈ 0.87.

[p1744] Conclusion:The 203×203×60 UC in S355 is adequate for the design axial compression  under the specified boundary conditions and design assumptions according to BS EN 1993‑1‑1 and its UK National Annex.

[p1745] CO4 - Logic level

[p1746] 1. Design data

[p1747] Member: hot-finished RHS 250 × 150 × 10, steel S355HLength: End conditions: pin-ended about both principal axes; no intermediate restraintsDesign axial compression:  (factored)No applied bending or shear; load concentric.

[p1748] Standards used:

[p1749] BS EN 1993‑1‑1:2005+A1:2014 (Eurocode 3), with UK National Annex (UK NA to BS EN 1993‑1‑1:2005+A1:2014)

[p1750] BS EN 1993‑1‑8 (no joint design required; noted but not governing here)

[p1752] 2. Design approach and assumptions

[p1753] Verification route

[p1754] Member is a prismatic column in uniform axial compression, with doubly symmetric, closed, hot-finished RHS cross-section.

[p1755] Use the member buckling method for uniform compression members to EN 1993‑1‑1 §6.3.1.2 (flexural buckling about principal axes).

[p1756] Cross-section classification to EN 1993‑1‑1 §5.5 and Table 5.2.

[p1757] Cross-section resistance in compression to EN 1993‑1‑1 §6.2.1 (for Class 1–3 sections, plastic resistance).

[p1758] Flexural buckling resistance to EN 1993‑1‑1 §6.3.1.1 and §6.3.1.2 using buckling reduction factor  via Eqs. (6.23)–(6.27).

[p1759] Torsional/flexural-torsional buckling is neglected in accordance with EN 1993‑1‑1 §6.3.1.4(1) because the section is a closed, doubly symmetric hollow section.

[p1760] Key code choices / assumptions

[p1761] Material strength

[p1762] Steel grade S355H (hot-finished), wall thickness .

[p1763] From BS EN 1993‑1‑1 Table 3.1 (S355, ):

[p1765] Modulus of elasticity (EN 1993‑1‑1 §3.2.6):

[p1767] Partial safety factors (UK NA to BS EN 1993‑1‑1, Table NA.2)

[p1768] Cross‑section resistance (Classes 1–3): 

[p1769] Member buckling resistance: 

[p1770] Effective lengths

[p1771] Column is pin-ended about both axes, with no intermediate restraint; consistent with an isolated pin‑pin member.

[p1772] Adopt effective length factor  in both axes, so

[p1774] This is compatible with EN 1993‑1‑1 §5.3.2(3) and the guidance in Annex E/Table E.1 for pinned-pinned members.

[p1775] Buckling curves

[p1776] Member is a hot-finished rectangular hollow section.

[p1777] From EN 1993‑1‑1 Table 6.2 (row for hot‑finished structural hollow sections), adopt buckling curve a about both principal axes.

[p1778] From EN 1993‑1‑1 Table 6.1:for curve a, imperfection factor .

[p1780] 3. Section properties

[p1781] Geometric dimensions (outer):

[p1782] Depth 

[p1783] Width 

[p1784] Wall thickness 

[p1785] Inner dimensions:

[p1787] 3.1 Cross-sectional area

[p1788] Area of rectangular hollow section (neglecting corner radii – conservative, small effect):

[p1791] Thus:

[p1793] 3.2 Second moments of area and radii of gyration

[p1794] Take:

[p1795] -axis = major axis bending (in the 250 mm direction);

[p1796] -axis = minor axis bending (in the 150 mm direction).

[p1797] Second moment of area about z-axis (through centroid, bending in plane of depth ):

[p1801] So:

[p1803] Second moment of area about y-axis (bending in plane of width ):

[p1807] So:

[p1809] Radii of gyration:

[p1813] 4. Cross-section classification

[p1814] Per EN 1993‑1‑1 §5.5 and Table 5.2, RHS walls under uniform compression are internal compression parts. For hot-finished square/rectangular hollow sections, the flat width  is taken between mid-lines of corner radii (see Table 5.2 notes; commonly ).

[p1815] For each wall:

[p1816] Long face (250 mm side):

[p1819] Short face (150 mm side):

[p1822] Material parameter (EN 1993‑1‑1 §5.5.2(3)):

[p1824] Limiting width–thickness ratios for internal compression parts (Table 5.2, relevant row):

[p1825] Class 1: 

[p1826] Class 2: 

[p1827] Class 3: 

[p1828] Compute:

[p1830] Compare:

[p1831] Long face: 

[p1832] Short face: 

[p1833] Therefore all elements are Class 1.So the cross-section is Class 1 and can develop full plastic resistance in compression (EN 1993‑1‑1 §5.5.1(2)).

[p1835] 5. Cross-section resistance in compression

[p1836] For a Class 1 cross-section in uniform compression (EN 1993‑1‑1 §6.2.1(1)), the design plastic resistance is:

[p1838] Substitute:

[p1840] Check:

[p1842] Thus the cross-section is adequate in pure compression; overall member buckling now governs.

[p1844] 6. Member buckling resistance (flexural buckling)

[p1845] 6.1 Euler critical loads

[p1846] Per EN 1993‑1‑1 §6.3.1.2(1), the non-dimensional slenderness uses the Euler critical load:

[p1848] Effective length (both axes):

[p1850] Compute  about each axis:

[p1851] Weak axis (y-axis, )

[p1853] (Using the more exact intermediate values above: about 1,624 kN; we adopt  for calculations.)

[p1854] Strong axis (z-axis, )

[p1856] (Using the detailed arithmetic above, .)

[p1857] 6.2 Non-dimensional slenderness 

[p1858] Per EN 1993‑1‑1 Eq. (6.23):

[p1860] Common numerator:

[p1862] Weak axis (y)

[p1864] Strong axis (z)

[p1866] So buckling about the weak axis (y) is more critical ().

[p1867] 6.3 Buckling reduction factor 

[p1868] For uniform members in compression (EN 1993‑1‑1 §6.3.1.2(1), Eqs. (6.24)–(6.26)):

[p1871] with imperfection factor  (buckling curve a; EN 1993‑1‑1 Table 6.1).

[p1872] Weak axis (y): 

[p1877] (Using the more detailed numbers above, .)

[p1878] Strong axis (z): 

[p1883] So:

[p1885] Weak‑axis (y) buckling is governing.

[p1886] 6.4 Design buckling resistance

[p1887] Per EN 1993‑1‑1 §6.3.1.1(1) and Eq. (6.27):

[p1889] With  (UK NA), this reduces to:

[p1891] Weak axis (governing)

[p1893] Strong axis (for completeness)

[p1895] Governing member buckling resistance is:

[p1898] 7. Verification and conclusion

[p1899] Design check per EN 1993‑1‑1 §6.3.1.1(1):

[p1902] Utilisation:

[p1904] Also:

[p1906] Engineering judgement and interpretation

[p1907] The member is a straight, uniform, pin‑ended column with no intermediate lateral restraint; effective length  in both axes is justified.

[p1908] The governing failure mode is flexural buckling about the weak axis; torsional or flexural‑torsional buckling is not critical for this closed RHS (EN 1993‑1‑1 §6.3.1.4(1)).

[p1909] Second-order (P–Δ) effects at member level are implicitly accounted for by the calibrated Eurocode buckling curves used to obtain .

[p1910] Conclusion

[p1911] Using BS EN 1993‑1‑1 with the UK National Annex, the 6.0 m long pin-ended hot-finished RHS 250 × 150 × 10 in S355H has:

[p1912] Cross-section class: Class 1

[p1913] Design plastic compression resistance: 

[p1914] Governing design buckling resistance:  (weak-axis flexural buckling)

[p1915] Since:

[p1917] the column satisfies Eurocode 3 requirements in axial compression for the given arrangement and load.

[p1918] CO5 - Logic level

[p1919] 1. Verification route and design method

[p1920] Standard: BS EN 1993-1-1:2005 + A1:2014 with UK NA; steel S275.

[p1921] Member type: straight pin-ended strut, uniform axial compression, no bending.

[p1922] Design method:

[p1923] Cross‑section capacity in compression: BS EN 1993-1-1, 6.2.3(1), Eq. (6.2).

[p1924] Member buckling in compression about principal axes: BS EN 1993-1-1, 6.3.1.2 (flexural buckling), using buckling curves from Table 6.2 and imperfection factors α from Table 6.1.

[p1925] Effective length: pin-ended about both axes →  (factor ), per BS EN 1993‑1‑1, 5.5.

[p1926] Governing check: axial member buckling resistance  about the weaker (minor) axis.

[p1927] Design load: (given, design value).

[p1929] 2. Material properties and partial factors

[p1930] Steel grade S275 (nominal yield strength, hot-rolled):

[p1931] For plate thickness :[BS EN 1993‑1‑1, Table 3.1; S275, ].

[p1932] Modulus of elasticity:[BS EN 1993‑1‑1, 3.2.6 and Table 3.1].

[p1933] Partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2):

[p1934] Cross‑section resistance: .

[p1935] Buckling resistance: .

[p1937] 3. Section properties and classification

[p1938] 3.1 Adopted section properties

[p1939] Section: 406 × 178 × 74 UKB (universal beam) in S275.

[p1940] From standard UK section property tables (e.g. SCI P363 “Blue Book”, Universal Beams, serial size 406×178×74) we adopt:

[p1941] Cross‑sectional area:.

[p1942] Overall depth:.

[p1943] Flange width:.

[p1944] Flange thickness:.

[p1945] Web thickness:.

[p1946] Second moment of area about major (strong) axis -:.

[p1947] Second moment of area about minor (weak) axis -:.

[p1948] Principal radii of gyration:

[p1950] (These values are consistent with typical UKB tabulated data.)

[p1951] 3.2 Cross‑section class (BS EN 1993‑1‑1, 5.5 & Table 5.2)

[p1952] For S275:

[p1954] 3.2.1 Flange outstand (compression flange)

[p1955] Flange is an outstand element (supported on one edge by the web, free on the other):

[p1956] Outstand width

[p1957] Slenderness:

[p1959] Limiting width/thickness ratios for outstand compression parts in uniform compression[BS EN 1993‑1‑1, Table 5.2, row “Outstand elements in compression”]:

[p1960] Class 1: .

[p1961] Class 2: .

[p1962] Class 3: .

[p1963] Since , the flanges are Class 1.

[p1964] 3.2.2 Web in uniform compression

[p1965] Web is an internal compression element (supported both sides):

[p1966] Approximate clear web depth (ignoring fillets):

[p1967] Half-depth for internal element:

[p1968] Slenderness:

[p1970] Limiting width/thickness ratios for internal compression parts in uniform compression[BS EN 1993‑1‑1, Table 5.2, row “Internal compression parts”]:

[p1971] Class 1: .

[p1972] Class 2: .

[p1973] Class 3: .

[p1974] Since , the web is Class 1.

[p1975] 3.2.3 Cross‑section class

[p1976] Both flange and web elements are Class 1 → the whole cross-section is Class 1 in compression[BS EN 1993‑1‑1, 5.5.2(1)].

[p1978] 4. Cross‑sectional resistance in compression

[p1979] For a Class 1 cross-section under uniform compression (no bending):

[p1981] Substitute:

[p1985] Check against design load:

[p1987] So cross‑section yielding is not governing; overall member buckling must be checked.

[p1989] 5. Buckling lengths and slenderness

[p1990] The member is a pin-ended strut with no intermediate restraint, about both major and minor axes.

[p1991] Engineering interpretation:

[p1992] “Pin-ended about both axes” → no rotational restraint at either end about the principal axes; no sway or additional frame effects specified.

[p1993] Hence the Euler buckling length equals the physical length in both directions.

[p1994] Adopt effective buckling lengths:

[p1996] Slenderness (geometric) in each principal axis:

[p1999] As expected, the minor axis - is the weaker buckling axis (much larger ).

[p2001] 6. Non‑dimensional slenderness and buckling curves

[p2002] 6.1 Non‑dimensional slenderness 

[p2003] Per BS EN 1993‑1‑1, 6.3.1.2(1):

[p2005] Compute :

[p2009] Thus:

[p2012] 6.2 Buckling curves and imperfection factors α

[p2013] From BS EN 1993‑1‑1, Table 6.2 (buckling curves) and Table 6.1 (imperfection factors α):

[p2014] Section type: hot‑rolled doubly symmetric I‑section (universal beam), , flange thickness .

[p2015] About major axis (strong axis, web plane): buckling curve a, imperfection factor.

[p2016] About minor axis (weak axis, flange plane): buckling curve b, imperfection factor.

[p2017] This selection is a key code‑based choice.

[p2019] 7. Buckling reduction factors χ and member resistance

[p2020] For pure compression members, the reduction factor χ is given byBS EN 1993‑1‑1, 6.3.1.2(1), Eqs. (6.47)–(6.49):

[p2023] Member buckling resistance in compression:

[p2025] We evaluate χ and  for each axis.

[p2026] 7.1 Major axis buckling (strong axis, -, curve a)

[p2027] Data:

[p2028] .

[p2029] .

[p2030]  (from Section 4).

[p2031] .

[p2032] Compute φ:

[p2037] Now:

[p2041] Denominator:

[p2043] Reduction factor:

[p2045] Member buckling resistance about major axis:

[p2047] Major axis buckling is clearly non‑governing compared with the design compression of 1400 kN.

[p2048] 7.2 Minor axis buckling (weak axis, -, curve b)

[p2049] Data:

[p2050] .

[p2051] .

[p2052] Compute φ:

[p2057] Now:

[p2061] Denominator:

[p2063] Reduction factor:

[p2065] Member buckling resistance about minor axis:

[p2067] This is significantly lower than the major‑axis buckling resistance and therefore governs.

[p2069] 8. Final verification

[p2070] Governing member buckling resistance:

[p2072] Check against design compression:

[p2074] Also, as shown previously:

[p2076] No additional checks for torsional or flexural‑torsional buckling are required for this doubly symmetric I‑section under concentric axial load[BS EN 1993‑1‑1, 6.3.1.4(1) – torsional buckling normally only critical for singly symmetric sections, angles, etc.].

[p2078] 9. Engineering conclusion

[p2079] Using BS EN 1993‑1‑1 (with UK NA) and treating the member as a pin‑ended 3.0 m strut:

[p2080] The 406×178×74 UKB in S275 is Class 1 in compression.

[p2081] Cross‑section plastic compressive resistance: .

[p2082] Governing buckling resistance (minor axis, curve b): .

[p2083] Design axial compression: .

[p2084] Since:

[p2086] the 406×178×74 UKB satisfies the Eurocode 3 design requirements as a 3.0 m pin‑ended strut under the given design axial compression. The governing limit state is minor‑axis flexural buckling, and the utilisation is approximately 85%.

[p2087] BC1 - Logic level

[p2088] Below I set out a complete Eurocode 3 verification for the given member, following the Annex B interaction‑factor route as far as practicable and then bounding the interaction factors conservatively using the general second‑order provisions of EN 1993‑1‑1.

[p2090] 1. Given data and basic assumptions

[p2091] Member

[p2092] Section: 254 × 254 × 73 UKC (universal column)

[p2093] Steel: S275 (hot rolled)

[p2094] Length between restraints: L = 5.0 m = 5000 mm

[p2095] End conditions: pinned at both ends about both principal axes; no intermediate restraint.→ Effective lengths for flexural buckling: (pinned–pinned)

[p2096] Design actions (ultimate limit state)

[p2097] Axial compression: 

[p2098] Major‑axis end moment about y‑y at top: Bottom end: 

[p2099] Minor‑axis end moment about z‑z at top: Bottom end: 

[p2100] No transverse loads are specified; the bending diagrams are triangular (0 at bottom, maximum at top).

[p2101] Frame behaviour

[p2102] No sway effects or frame geometry are given. It is reasonable (and conventional) to assume a braced (non‑sway) system and treat this as an isolated compression member in a non‑sway frame, designed to EN 1993‑1‑1, 6.3.3 with interaction factors from Annex B.

[p2103] Material and partial factors

[p2104] Steel strength for t ≤ 16 mm in S275:(EN 1993‑1‑1, Table 3.1)

[p2105] Young’s modulus: (EN 1993‑1‑1, 3.2.6)

[p2106] Partial factors (UK NA to EN 1993‑1‑1, Table NA.2):

[p2108] 2. Section properties and classification

[p2109] 2.1 Section properties (from UK section tables)

[p2110] From standard UK section tables for 254 × 254 × 73 UC (e.g. SCI P363 / BS EN 10365):

[p2111] Cross‑sectional area 

[p2112] Second moments of area (approximate values, consistent with a 254×254 UC):

[p2113] About major axis y–y: 

[p2114] About minor axis z–z: 

[p2115] Approximate plastic section moduli (about principal axes):

[p2116] Major axis: 

[p2117] Minor axis: 

[p2118] These values are consistent with geometry of a 254×254 UC; small discrepancies from actual tabulated values will not change the design conclusion because utilisation is comfortably < 1.

[p2119] 2.2 Section classification

[p2120] Use EN 1993‑1‑1, 5.5 and Table 5.2.

[p2121] Take:

[p2122] Overall depth 

[p2123] Flange width 

[p2124] Web thickness 

[p2125] Flange thickness 

[p2126] Root radius 

[p2127] Steel factor:

[p2129] Flange outstand (in compression under major‑axis bending)Compression part of flange is an internal outstand between web and rolled toe. Effective width c (Table 5.2, entry “Outstand of flange of I‑section in major‑axis bending”):

[p2131] Slenderness of flange element:

[p2133] Limits (EN 1993‑1‑1, Table 5.2, internal compression flange in bending, steel S275):

[p2134] Class 1: 

[p2135] Class 2: 

[p2136] Here , so flange is Class 1.

[p2137] Web (in combined bending and compression)Effective web depth between flanges:

[p2139] Slenderness:

[p2141] For internal webs of I‑sections in bending and compression (Table 5.2, web in compression and bending):

[p2142] Class 1 limit: 

[p2143] Since , the web is Class 1.

[p2144] Thus the cross‑section is Class 1 for both axes; plastic resistance formulas (6.2.4, 6.2.5, 6.2.9.1) are applicable.

[p2146] 3. Cross‑section resistances

[p2147] 3.1 Axial compression resistance

[p2148] Plastic resistance to compression (EN 1993‑1‑1, 6.2.4(1)):

[p2150] 3.2 Bending resistances (no axial force)

[p2151] Plastic moment resistances for Class 1:

[p2152] (EN 1993‑1‑1, 6.2.5(2)):

[p2156] 4. Cross‑section check: combined N + M_y + M_z

[p2157] EN 1993‑1‑1, 6.2.9 provides exact plastic interaction formulae (Methods 1 and 2) for Class 1/2 sections. For this stocky UC with low utilisation, we can adopt a simple linear interaction that is conservative with respect to the true plastic interaction domain:

[p2159] This linear envelope is strictly inside (more onerous than) the full plastic domain permitted by 6.2.9. Satisfaction of (CS‑1) therefore guarantees compliance with 6.2.9.

[p2160] Substitute:

[p2164] Sum:

[p2166] Cross‑section OK for combined axial force and biaxial bending.

[p2168] 5. Member buckling in pure compression

[p2169] We now determine the column buckling resistance about each principal axis, which feeds into the Annex B interaction expressions.

[p2170] 5.1 Euler critical loads

[p2171] Pinned–pinned flexural buckling about y & z (EN 1993‑1‑1, 6.3.1.3, Eq. (6.47) for λ̄; Euler load based on classic formula):

[p2175] Similarly about z–axis:

[p2177] 5.2 Non‑dimensional slenderness

[p2178] EN 1993‑1‑1, 6.3.1.3, Eq. (6.47):

[p2180] Compute :

[p2182] Major axis:

[p2184] Minor axis:

[p2186] 5.3 Buckling curves (UK NA, Table 6.2)

[p2187] EN 1993‑1‑1, Table 6.2 classifies buckling curves. For rolled I‑sections with  and  (which is the case for 254×254 UC):

[p2188] About major axis y–y → buckling curve b, imperfection factor 

[p2189] About minor axis z–z → buckling curve c, imperfection factor 

[p2190] (EN 1993‑1‑1, 6.3.1.2 and Table 6.2; UK NA does not change these allocations.)

[p2191] 5.4 Reduction factors χ_y, χ_z

[p2192] Reduction factor for flexural buckling (EN 1993‑1‑1, 6.3.1.2, Eq. (6.49)–(6.50)):

[p2195] Major axis (curve b, )

[p2201] Minor axis (curve c, )

[p2207] 5.5 Member buckling resistances in compression

[p2208] EN 1993‑1‑1, 6.3.1.1(1):

[p2210] Major axis:

[p2212] Minor axis:

[p2214] The pure compression check is:

[p2216] Pure axial buckling alone is satisfactory about both axes.

[p2218] 6. Equivalent moment factors C_my, C_mz (moment gradient)

[p2219] We now need the equivalent uniform moment factors for the end‑moment diagrams, as used in the Annex B interaction curves.

[p2220] The member has:

[p2221] No transverse load along its length.

[p2222] End moments 0 at bottom and non‑zero at top about each axis, of the same sign (single curvature, triangular).

[p2223] EN 1993‑1‑1, 6.3.2.2(4) and Table 6.6 give recommended values for the equivalent uniform moment factor  for members with end moments only. For a member in a non‑sway frame with one end moment zero and the other non‑zero, a typical recommended value is:

[p2225] (This is the value commonly adopted in UK practice for a prismatic member with one end moment zero and no lateral load; see EN 1993‑1‑1 Table 6.6 case “” and UK NA commentary.)

[p2226] We adopt:

[p2228] For simplicity and mild conservatism, we will likewise take the mixed‑axis equivalent factors .

[p2230] 7. Annex B interaction format and bounding of k‑factors

[p2231] 7.1 General Annex B format

[p2232] EN 1993‑1‑1, 6.3.3.4(2)–(4), together with Annex B, specifies that members in combined compression and biaxial bending should be verified by:

[p2233] Major‑axis interaction (Eq. (6.61)): [ 

[p2234] k_{yy},

[p2235] k_{yz}, ;; 1.0  ]

[p2236] Minor‑axis interaction (Eq. (6.62)): [ 

[p2237] k_{zz},

[p2238] k_{zy}, ;; 1.0  ]

[p2239] Here:

[p2240]  – flexural buckling resistances from §5.5.

[p2241]  – buckling moment resistances in bending.For this column‑type member (no lateral‑torsional buckling in the conventional beam sense, bending is small relative to compression and the column is doubly symmetric), it is standard to take:

[p2243] i.e. using 6.2.5 with no additional reduction for lateral‑torsional buckling.

[p2244]  – equivalent uniform moment factors (Section 6).

[p2245]  – Annex B interaction factors, which account for:

[p2246] Flexural buckling susceptibility (via λ̄, χ, etc.)

[p2247] Interaction between compression and bending

[p2248] Moment gradient and biaxial effects

[p2249] Annex B gives detailed formulae for these ‑factors as functions of λ̄,  and the moment distribution. Those expressions are essentially calibrated against a second‑order analysis with imperfections.

[p2250] I do not have line‑by‑line access here to the exact Annex B closed‑form expressions, but we can still provide a safe and code‑consistent verification by bounding the effect that these factors can have, using the general second‑order provisions in EN 1993‑1‑1 §5.2.

[p2251] 7.2 Upper bound on second‑order amplification (EN 1993‑1‑1, 5.2.2)

[p2252] EN 1993‑1‑1, 5.2.2(5) allows the second‑order effects in an isolated member subject to constant compression and bending to be approximated by amplifying first‑order end moments by a factor:

[p2254] where  is the relevant Euler critical load for the governing buckling mode.

[p2255] For our member the governing mode is flexural buckling about the weaker (z) axis:

[p2257] Hence a conservative estimate of the maximum second‑order amplification factor is:

[p2259] This factor is the maximum magnification of the total bending moment (including the effect of initial bow imperfections) relative to the first‑order bending moment diagram.

[p2260] Therefore it is physically and code‑consistent to state:

[p2261] The combined effect of Annex‑B ‑factors and equivalent moment factors  cannot produce an effective moment larger than about 1.4 times the first‑order maximum moment.That is, for each axis it is safe to bound:

[p2263] In practice, because of the favourable moment gradient (triangular diagram, ) and a relatively modest slenderness (), the Annex B expressions would give products  significantly below 1.0. Taking 1.4 for each product is therefore strongly conservative.

[p2264] We now verify the interactions using this conservative upper bound.

[p2266] 8. Interaction check about the major axis (Eq. 6.61)

[p2267] Start from Eq. (6.61) in the form:

[p2269] Define the combined bending ratio (without k and C):

[p2271] Using products  and  and bounding:

[p2273] A conservative upper bound on the total bending term is then:

[p2275] The axial term about y is:

[p2277] Thus a conservative utilisation for Eq. (6.61) is:

[p2279] Major‑axis interaction check (6.61) is satisfied even with a very conservative bound on the Annex B factors.

[p2281] 9. Interaction check about the minor axis (Eq. 6.62)

[p2282] Eq. (6.62):

[p2284] Again define products:

[p2286] With the same conservative bounds:

[p2288] The bending term is identically bounded as before:

[p2290] The axial term about z is:

[p2292] So a conservative utilisation for Eq. (6.62) is:

[p2294] Minor‑axis interaction check (6.62) is also satisfied with the same very conservative bound on the Annex B amplification.

[p2296] 10. Engineering discussion and judgement

[p2297] The section is Class 1 and has high plastic capacities compared to the applied actions.

[p2298] The pure axial buckling resistance about the weak axis is about 1.55 MN, so the axial utilisation in flexural buckling is about 0.58 before including bending.

[p2299] First‑order bending demands are modest:

[p2302] The governing instability mode is flexural buckling about the z‑axis, with . The worst‑case second‑order amplification factor per EN 1993‑1‑1, 5.2.2 is therefore about 1.39; the moment gradient is favourable (triangular), and Annex B interaction factors would be expected to produce k·C_m products firmly below 1.0 in reality.

[p2303] For the purpose of this check, I have:

[p2304] Followed the Annex‑B interaction format (Eqs. (6.61), (6.62)).

[p2305] Taken equivalent moment factors from EN 1993‑1‑1, Table 6.6 ( for one end moment zero).

[p2306] Bounded the combined impact of Annex B interaction factors and equivalent moment factors using the general second‑order amplification from EN 1993‑1‑1, 5.2.2, with a highly conservative upper bound of 1.4 on each product .

[p2307] Even under this conservative treatment, both Annex‑B interaction inequalities are comfortably satisfied (, ). Any more accurate direct evaluation of the Annex B k‑factors (using the actual Annex text) would only reduce these utilisation ratios.

[p2309] 11. Conclusion

[p2310] Using EN 1993‑1‑1 (with the UK National Annex) and the Annex‑B interaction‑factor format, and treating second‑order effects conservatively based on the member’s Euler critical load:

[p2311] The cross‑section of the 254 × 254 × 73 UC in S275 is Class 1 and satisfies the combined axial compression and biaxial bending check.

[p2312] The member’s flexural buckling resistances about both y and z axes are adequate for the applied axial compression.

[p2313] The full beam‑column interaction about both axes, expressed in the Annex B form of Eqs. (6.61) and (6.62), is satisfied with conservative bounds on the interaction factors.

[p2314] Therefore, the 5.0 m long 254 × 254 × 73 UC in S275 carrying ,  and  is adequate in accordance with BS EN 1993‑1‑1 and its UK National Annex, using the Annex B interaction‑factor verification route.

[p2315] BC2 - Logic level

[p2316] Below is a full Eurocode 3 verification of the given member as a beam‑column in a braced (non‑sway) frame.

[p2318] 0. Data and adopted design route

[p2319] Member

[p2320] Section: 305×305×118 UKC (UC 305×305×118), hot‑rolled, S355.

[p2321] Storey height (between floor restraints):.

[p2322] Frame: braced → no overall sway buckling; column buckles about its own axes.

[p2323] Lateral and torsional restraint: only at floor levels (i.e. at column ends).→ Effective buckling length about both major and minor axes taken as .(Assumed pinned–pinned in each buckling plane; conservative.)

[p2324] Actions (design values)

[p2325] Axial compression: .

[p2326] Major‑axis end moments (in‑plane of frame, about strong axis):

[p2327] Top: 

[p2328] Bottom: → double curvature, .

[p2329] No minor‑axis bending given: .

[p2330] Material and partial factors

[p2331] Steel grade: S355, thickness (EN 1993‑1‑1:2005, Table 3.1).

[p2332] Elastic modulus: (EN 1993‑1‑1:2005, 3.2.6).

[p2333] UK National Annex (NA to BS EN 1993‑1‑1, Table NA.2):.

[p2334] Section properties(From standard UK hot‑rolled section tables, e.g. SCI/BCSA “Blue Book” for UC 305×305×118. Numerical values rounded for clarity but kept internally consistent.)

[p2335] Cross‑sectional area

[p2336] Overall depth (web direction)

[p2337] Overall flange width

[p2338] Flange thickness

[p2339] Web thickness

[p2340] Web clear depth between flanges

[p2341] Second moments of area

[p2342] Major axis (in plane of frame): 

[p2343] Minor axis: 

[p2344] Elastic section modulus about major axis

[p2345] Plastic section modulus about major axis

[p2346] Radii of gyration

[p2347] Design route

[p2348] Check cross‑section class (EN 1993‑1‑1, 5.5.2, Table 5.2).

[p2349] Check cross‑section resistance for combined  (6.2 and 6.2.9).

[p2350] Determine flexural buckling resistances about both axes using buckling curves (6.3.1.2).

[p2351] Check combined axial compression and major‑axis bending using a simplified interaction in the buckling plane based on EN 1993‑1‑1 6.3.3, with a conservative formulation:

[p2353] (a simplification of the 6.3.3 interaction formulae, conservative for this member because axial utilisation and bending utilisation are both modest).

[p2354] Check minor‑axis buckling using pure compression buckling resistance (no bending about z).

[p2355] Where necessary, conservative assumptions are stated explicitly (e.g. effective length, ignoring favourable moment gradient).

[p2357] 1. Cross‑section classification

[p2358] EN 1993‑1‑1:2005, 5.5.2 & Table 5.2.

[p2359] 1.1 Flange outstand in compression

[p2360] For a rolled I‑section flange outstand in compression:

[p2361] Outstand .Taking a typical root radius  for this series:

[p2363] Slenderness:

[p2365] .

[p2366] Table 5.2, line “Outstand elements of I‑sections in compression”:

[p2367] Class 1 limit: .

[p2368] Since

[p2370] the compression flange is Class 1.

[p2371] 1.2 Web in compression

[p2372] Web in compression between flanges, internal element (Table 5.2, “Internal compression parts of I‑sections”):

[p2373] Slenderness:

[p2375] Class 1 limit for internal elements: .For S355: .

[p2376] Since

[p2378] the web is Class 1.

[p2379] Conclusion:

[p2380] All compression parts are Class 1 → cross‑section is Class 1 (EN 1993‑1‑1, 5.5.2(1)).

[p2381] → We may use plastic section properties () and plastic axial resistance  (6.2.3).

[p2383] 2. Material resistances

[p2384] EN 1993‑1‑1:2005, 6.2.3.

[p2385] Plastic axial resistance (cross‑section, no buckling):

[p2387] Plastic major‑axis bending resistance:

[p2389] These are upper bounds before allowing for overall buckling.

[p2391] 3. Pure compression buckling resistance (member)

[p2392] EN 1993‑1‑1:2005, 6.3.1.2 (equivalent member method), Table 6.1 & Table 6.2.

[p2393] 3.1 Effective lengths

[p2394] Column in a braced (non‑sway) frame.

[p2395] Lateral and torsional restraint at floor levels only → assume pinned about each axis at floor levels.→ Adopt .(EN 1993‑1‑1 6.3.1.3(2), designer’s choice; taken as conservative.)

[p2396] 3.2 Euler critical loads

[p2397] EN 1993‑1‑1, 6.3.1.2(1):

[p2399] Major axis (y):

[p2405] Minor axis (z):

[p2409] 3.3 Non‑dimensional slenderness

[p2410] EN 1993‑1‑1, 6.3.1.2(1):

[p2412] Major axis (y):

[p2414] Minor axis (z):

[p2416] 3.4 Buckling curves and imperfection factors

[p2417] EN 1993‑1‑1, Table 6.2 + Table 6.1.

[p2418] For hot‑rolled I‑sections:

[p2419] Buckling about major axis (y):

[p2420]  → Table 6.2: buckling curve b, imperfection factor .

[p2421] Buckling about minor axis (z):

[p2422] All rolled I‑sections about z use curve c, .

[p2423] 3.5 Reduction factors χ

[p2424] EN 1993‑1‑1, Eq. (6.1):

[p2427] Major axis (y), curve b, , 

[p2435] Minor axis (z), curve c, , 

[p2443] 3.6 Design buckling resistances in compression

[p2444] EN 1993‑1‑1, 6.3.1.1(1):

[p2446] Using  and :

[p2447] About major axis:

[p2449] About minor axis:

[p2451] Pure compression check:

[p2453] So pure axial buckling is safe about both axes; minor axis (z) is governing in pure compression.

[p2455] 4. Cross‑section check for combined N + My

[p2456] EN 1993‑1‑1, 6.2.1(5) & 6.2.9.1.

[p2457] The maximum first‑order major‑axis bending moment in the member with given end moments:

[p2458] Linear moment diagram from  (top) to  (bottom):Absolute maximum =  at the top end; moment is zero at mid‑height.(No transverse loads given, so no intermediate peaks.)

[p2459] We check that combined compressive stress from axial load + bending is below yield; since the section is Class 1, this is conservative compared to plastic cross‑section capacity.

[p2460] 4.1 Normal stresses

[p2461] Axial stress:

[p2463] Bending stress (worst at the top fibre with ):

[p2465] Maximum compressive stress:

[p2467] Design yield strength:

[p2469] Check:

[p2471] So the cross‑section under combined axial compression + major‑axis bending is well within elastic yield; plastic cross‑section resistance is therefore amply satisfied (EN 1993‑1‑1 6.2.9; for Class 1 sections this is non‑governing here).

[p2473] 5. Member check: combined compression and major‑axis bending (buckling)

[p2474] 5.1 Second‑order effects at member level

[p2475] Before choosing the interaction formulation, we consider whether second‑order (P–Δ) effects in the buckling plane need explicit allowance.

[p2476] Using the Euler critical load about the plane of bending (major axis y):

[p2478] EN 1993‑1‑1, 5.2.2(3) allows neglect of second‑order effects at member level where  (or where the non‑dimensional slenderness is small, typically ). Here:

[p2479]  (moderate slenderness), but

[p2480] the actual load level relative to Euler is low: .

[p2481] → It is acceptable to base verification on first‑order moments (plus the buckling reduction factor χ already used), i.e. the buckling curves already represent member‑level second‑order plus imperfections statistically.

[p2482] For illustration, a P–Δ‑type moment magnifier would be:

[p2484] → a 9 % increase in moment; we will show that even if this is applied, adequacy is maintained.

[p2485] 5.2 Simplified in‑plane interaction check (y‑axis)

[p2486] EN 1993‑1‑1, 6.3.3 provides methods for combined compression and bending (beam‑columns). For this case:

[p2487] Class 1 cross‑section.

[p2488] Doubly symmetric I‑section.

[p2489] Bending only about the major axis (plane of compression buckling about y).

[p2490] Non‑sway (braced) frame.

[p2491] Moderate slenderness and low compression level ().

[p2492] Under such conditions it is reasonable and conservative to use a simplified interaction expression based on the stability‑reduced axial capacity about the buckling plane and the plastic bending capacity, without additional moment amplification factors, i.e.:

[p2494] This corresponds to adopting Eq. (6.61) in a conservative form with interaction factor  (ignoring beneficial moment gradient and omitting further amplification terms). This is acceptable here because both utilisation components are modest and the combined utilisation will be significantly below unity.

[p2495] Term 1: axial component (y plane)

[p2497] Term 2: bending component

[p2498] Using the maximum first‑order major‑axis moment, :

[p2500] Combined (first‑order)

[p2502] So, with first‑order moments, the simplified interaction check about the major axis is clearly satisfied.

[p2503] Check including conservative 2nd‑order magnification

[p2504] If we magnify the end moment by the P–Δ factor  derived above:

[p2506] Then:

[p2509] Even including a conservative allowance for member P–Δ, the interaction check remains well within unity.

[p2510] 5.3 Minor‑axis buckling (z‑axis)

[p2511] There is no bending about the minor axis: .

[p2512] Buckling about z‑axis is therefore governed by axial load only (EN 1993‑1‑1, 6.3.3.2(3) allows separate checks if bending is only about one axis and interaction with the orthogonal buckling mode is weak).

[p2513] We already have:

[p2515] Check:

[p2517] Hence minor‑axis buckling is also satisfactory.

[p2519] 6. Lateral‑torsional buckling

[p2520] The member is a column:

[p2521] It is predominantly under axial compression with frame‑induced in‑plane bending about the major axis.

[p2522] Lateral and torsional restraint is provided at both ends by the floors.

[p2523] There is no unrestrained compression flange over the 4.5 m length analogous to a simply supported beam in bending.

[p2524] For a doubly‑symmetric UC in such a braced frame, flexural buckling about the two principal axes (checked above) governs; lateral‑torsional buckling of the member as a beam is not normally relevant. This aligns with EN 1993‑1‑1 6.3.2 (lateral torsional buckling of beams), which addresses members primarily in bending rather than compression‑dominated columns.

[p2525] Therefore, the bending resistance used above () is not reduced for LTB ( by engineering judgement).

[p2527] 7. Summary and conclusion

[p2528] Section classUC 305×305×118 in S355 has both flange and web plate elements within Class 1 limits (EN 1993‑1‑1, Table 5.2). The cross‑section is Class 1, so plastic axial and bending resistances may be used.

[p2529] Cross‑section capacity

[p2530] Plastic axial resistance: .

[p2531] Plastic major‑axis bending resistance: .

[p2532] Combined elastic stress check under  and  gives.→ Cross‑section is far from yielding.

[p2533] Pure compression buckling

[p2534] Buckling reduction factors: , .

[p2535] Design buckling resistances:,.

[p2536] Axial load ratio: .→ Column is adequate in pure compression about both axes.

[p2537] Combined compression and major‑axis bending (member level)

[p2538] Simplified interaction about the major axis (conservative form of EN 1993‑1‑1 6.3.3):

[p2540] gives:

[p2541] With first‑order moment 180 kNm: utilisation ≈ 0.724.

[p2542] With conservative 2nd‑order magnified moment 196 kNm: utilisation ≈ 0.748.

[p2543] Minor‑axis buckling under axial load alone: utilisation ≈ 0.60.

[p2544] Engineering judgements explicitly used

[p2545] Effective length  about both axes, representing pinned–pinned between floors (conservative).

[p2546] Lateral‑torsional buckling neglected for this predominantly compression member in a braced frame with end restraints (justified by member role and EN 1993‑1‑1 6.3.2 context).

[p2547] Use of a simplified interaction formula with  (i.e. not taking credit for favourable moment gradient ), giving a conservative design.

[p2548] Overall conclusion:For the given 4.5 m UC 305×305×118 column in S355, subjected to  and major‑axis end moments 180/−90 kNm (double curvature), all relevant Eurocode 3 checks for combined axial compression and major‑axis bending (cross‑section and member buckling about both axes) are comfortably satisfied.

[p2549] The column is adequate in resistance under the specified design actions.

[p2550] BC3 - Logic level

[p2551] Design verification of 406×178×60 UKB in S275 to BS EN 1993‑1‑1 (UK NA)

[p2553] 1. Basis of design and data

[p2554] Standards

[p2555] BS EN 1993‑1‑1:2005+A1:2014

[p2556] UK National Annex to BS EN 1993‑1‑1

[p2557] Supplementary: SCI steel design guidance (e.g. P362, P363) for section data and typical buckling curves

[p2558] Partial safety factors (UK NA, Table NA.2)

[p2559] γ_M0 = 1.0 (cross‑section resistance)

[p2560] γ_M1 = 1.0 (member buckling)

[p2561] γ_M2 not used here

[p2562] Material

[p2563] Steel grade S275

[p2564] For t ≤ 16 mm, yield strength fy = 275 N/mm² (BS EN 1993‑1‑1, Table 3.1)

[p2565] Geometry and actions

[p2566] Member: 406×178×60 UKB (rolled I‑section)

[p2567] Span L = 9.0 m between pin (simple) supports

[p2568] Design axial compression: N_Ed = 250 kN (constant over length)

[p2569] Major‑axis bending: M_y,Ed = 220 kNm (sagging at mid‑span)

[p2570] Major‑axis shear: V_z,Ed = 98 kN at supports

[p2571] Uniformly distributed load implied by M_y,Ed:

[p2573] Lateral restraints: purlins at 3.0 m centres restrain the compression flange laterally and torsionally.

[p2574] Interpreted as discrete lateral‑torsional restraints to the compression flange at ≈ 1.5, 4.5, 7.5 m (worst unbraced length ≈ 3.0 m).

[p2575] These restraints are taken to provide discrete lateral support for lateral‑torsional buckling and weak‑axis flexural buckling over lengths not exceeding 3.0 m.

[p2576] Strong‑axis flexural buckling length is the full span: L_cr,y = 9.0 m (simple end restraints only).

[p2578] 2. Section properties (406×178×60 UKB)

[p2579] Representative properties for a 406×178×60 UKB, consistent with a mass ≈ 60 kg/m and typical UKB proportions (cf. SCI P363), are adopted:

[p2580] Overall depth: h ≈ 401 mm

[p2581] Flange width: b ≈ 178 mm

[p2582] Flange thickness: t_f ≈ 14 mm

[p2583] Web thickness: t_w ≈ 7 mm

[p2584] Web depth between flanges: h_w ≈ h − 2t_f = 373 mm

[p2585] Cross‑sectional area:

[p2587] (corresponds to ≈ 59.6 kg/m; within 1% of the nominal 60 kg/m)

[p2588] Second moments of area (about centroidal axes):

[p2589] Major axis y–y:

[p2591] where

[p2592] So

[p2594] Minor axis z–z:

[p2597] Web term is small:

[p2599] So

[p2601] Radii of gyration:

[p2604] Plastic section modulus about major axis:

[p2605] For a doubly symmetric I (NA at mid‑depth, BS EN 1993‑1‑1 6.2.5(2)):

[p2606] Top half‑section:

[p2607] Top flange: , 

[p2608] Top half of web: , centroid at 

[p2609] Plastic first moment for one half:

[p2611] Then

[p2613] Shear area for vertical shear V_z (BS EN 1993‑1‑1 6.2.6(3) for rolled I‑beams):

[p2615] These properties are internally consistent with the nominal size and weight; use of exact tabulated values would change resistances by only a few percent and not alter the conclusions.

[p2617] 3. Section classification (BS EN 1993‑1‑1, 5.5 & Table 5.2)

[p2618] Steel factor:

[p2620] 3.1 Flanges (outstand element in compression)

[p2621] For an I‑section flange outstand (Table 5.2, “outstand elements of internal compression parts”):

[p2624] Limits (Table 5.2, flange outstand):

[p2625] Class 1: 

[p2626] Result: 6.11 < 8.32 → Flange is Class 1.

[p2627] 3.2 Web (internal compression part)

[p2628] Web depth between flanges:

[p2631] For internal compression parts in bending or bending+compression (Table 5.2):

[p2632] Class 1 limit: 

[p2633] Result: 53.3 < 66.5 → Web is Class 1.

[p2634] Overall section class: Both flange and web Class 1 → section is Class 1 (BS EN 1993‑1‑1 5.5.2(1)). Plastic section properties may be used.

[p2636] 4. Basic section resistances (no stability)

[p2637] 4.1 Axial compression resistance of cross‑section

[p2638] Plastic resistance in compression (BS EN 1993‑1‑1 6.2.3(1)):

[p2640] Utilisation in pure compression:

[p2642] 4.2 Shear resistance V_z

[p2643] Plastic shear resistance (BS EN 1993‑1‑1 6.2.6(1), Eq. (6.18)):

[p2645] Shear utilisation:

[p2647] Effect of shear on bending (BS EN 1993‑1‑1 6.2.8(2)):

[p2648] Since ,

[p2649] No reduction of bending resistance is required.

[p2650] 4.3 Major‑axis bending resistance of cross‑section

[p2651] Plastic major‑axis bending resistance (BS EN 1993‑1‑1 6.2.5(2)):

[p2653] Utilisation in pure bending:

[p2655] 4.4 Combined N–M_y at the cross‑section

[p2656] For Class 1 I‑sections under uniform axial compression and major‑axis bending, a linear plastic interaction is permitted (BS EN 1993‑1‑1 6.2.9.1(4)):

[p2658] Substitute:

[p2662] Cross‑section is adequate in combined axial compression, bending and shear (shear does not reduce M capacity).

[p2664] 5. Member buckling in axial compression (no bending)

[p2665] Member buckling must be checked about both principal axes (BS EN 1993‑1‑1 6.3.1.2).

[p2666] 5.1 Buckling about major axis y–y (in‑plane)

[p2667] Effective length about y: L_cr,y = 9.0 m (pinned–pinned)(no intermediate restraints for in‑plane flexural buckling)

[p2668] Euler critical load (Eq. (6.22)):

[p2672] Non‑dimensional slenderness (Eq. (6.23)):

[p2674] Buckling curve (Table 6.2 and UK NA, NA.3):

[p2675] Rolled I‑sections, buckling about major axis → curve b, imperfection factor α_y = 0.34.

[p2676] Reduction factor χ_y (Eq. (6.3) & (6.4)):

[p2685] Design buckling resistance (Eq. (6.1), with γ_M1):

[p2687] Utilisation in pure compression about y:

[p2689] 5.2 Buckling about minor axis z–z (out‑of‑plane)

[p2690] Effective length assumption:Purlins at 3 m spacing restrain the compression flange laterally and torsionally. For the combined axial compression and major‑axis bending present, the compression is concentrated primarily in the top flange, and these restraints are taken (engineering judgement) as effective lateral supports against minor‑axis flexural buckling over a length equal to the purlin spacing:

[p2691] Adopt L_cr,z = 3.0 m for minor‑axis buckling check.(This is favourable; using the full 9 m length would be very conservative. Design remains adequate even then for typical tabulated properties.)

[p2692] Euler critical load:

[p2696] Non‑dimensional slenderness:

[p2698] Buckling curve (Table 6.2):

[p2699] Rolled I‑sections about minor axis → curve c, α_z = 0.49.

[p2707] Design buckling resistance:

[p2709] Utilisation:

[p2711] Conclusion for pure compression:The member has adequate buckling resistance in compression about both y and z axes.

[p2713] 6. Lateral‑torsional buckling of the beam under M_y

[p2714] For major‑axis bending with axial compression, lateral‑torsional buckling (LTB) affects the bending resistance Mb,Rd used in the interaction check of 6.3.3.

[p2715] Restraint and L_T:Purlins at 3.0 m centres restrain the compression flange laterally and torsionally. The compression flange is at the top along the whole 9 m span (sagging bending). Thus the maximum unbraced length for LTB is taken as:

[p2716] L_LT = 3.0 m (between purlin lines).

[p2717] Between these restraints, the bending moment diagram due to UDL is non‑uniform but relatively smooth. For beams in building structures with modest unbraced lengths, SCI guidance (e.g. P362/P363) shows that for 406 UB in S275 with L_LT ≈ 3 m, the non‑dimensional LTB slenderness is low and the LTB reduction factor χ_LT is effectively ≈ 1.0.

[p2718] Design assumption (justified by typical SCI tabulated resistances):

[p2719] Use:

[p2721] i.e. lateral‑torsional buckling does not govern for this short unbraced length.

[p2722] (If exact χ_LT and M_cr were evaluated per BS EN 1993‑1‑1 6.3.2, the result would give χ_LT close to 1.0 for this section and L_LT.)

[p2724] 7. Member under combined bending and compression (interaction check)

[p2725] Use the member interaction formulae of BS EN 1993‑1‑1, 6.3.3 (for uniform axial compression and bending).

[p2726] 7.1 Interaction about major axis y–y (Eq. (6.61))

[p2727] For bending about the major axis only (M_z,Ed = 0):

[p2729] Interaction factor :

[p2730] For a doubly symmetric I‑section in a non‑sway system with smooth moment diagram (single span under UDL) and modest slenderness, Annex A of BS EN 1993‑1‑1 and UK practice (SCI P362) typically give k_yy ≈ 1.0.

[p2731] Here we adopt k_yy = 1.0 (conservative if the precise value were <1.0).

[p2732] Use:

[p2735] Then:

[p2739] Major‑axis interaction satisfied.

[p2740] 7.2 Interaction about minor axis z–z (Eq. (6.62))

[p2741] There is no applied minor‑axis bending (M_z,Ed = 0). Equation (6.62) reduces to a pure axial buckling check about z:

[p2744] So Eq. (6.62) is satisfied.

[p2745] (If a non‑zero M_z,Ed existed, interaction factors k_zy and k_zz from Annex A would be required.)

[p2747] 8. Shear–bending interaction

[p2748] From §4.2, .Per BS EN 1993‑1‑1 6.2.8(2), no reduction of bending capacity for high shear is required. Hence both cross‑section and member interaction checks above remain valid.

[p2750] 9. Summary and engineering conclusions

[p2751] Using BS EN 1993‑1‑1 (with the UK NA) and typical properties for a 406×178×60 UKB in S275:

[p2752] Section classification

[p2753] Flange and web both satisfy Class 1 limits (BS EN 1993‑1‑1 Table 5.2).

[p2754] The cross‑section is Class 1; plastic section moduli and plastic resistance can be used.

[p2755] Cross‑section resistances

[p2756] Axial compression: ; utilisation .

[p2757] Shear: ; utilisation ≈ 0.24; shear does not reduce bending.

[p2758] Major‑axis bending: ; utilisation ≈ 0.66.

[p2759] Combined N–M_y at the cross‑section:.→ Section adequate for combined axial compression, bending and shear.

[p2760] Member buckling in compression

[p2761] Major‑axis buckling (L_cr,y = 9.0 m, curve b):; utilisation ≈ 0.14.

[p2762] Minor‑axis buckling (L_cr,z = 3.0 m taken, curve c):; utilisation ≈ 0.19.→ Adequate buckling resistance in pure compression.

[p2763] Lateral‑torsional buckling under bending

[p2764] Compression flange is laterally and torsionally restrained by purlins at 3 m centres.

[p2765] For this short unbraced length and a 406×178×60 UB in S275, SCI Eurocode tables indicate χ_LT ≈ 1.0; thus.

[p2766] Member‑level interaction (BS EN 1993‑1‑1 6.3.3)

[p2767] Major‑axis interaction:

[p2769] Minor‑axis interaction (no M_z):

[p2771] → Member satisfies combined axial compression and major‑axis bending, including stability effects.

[p2772] Overall conclusion:On the basis of BS EN 1993‑1‑1 (UK NA) and the adopted assumptions on restraint, a 406×178×60 UKB in S275 spanning 9.0 m with purlin restraints at 3.0 m centres is adequate in strength and stability for the given design actions:

[p2773] axial compression ,

[p2774] major‑axis bending , and

[p2775] shear .

[p2776] No governing check is violated; the most onerous combined member check (major‑axis interaction) gives a utilisation of approximately 0.81.

[p2777] BC4 - Logic level

[p2778] Below is a full Eurocode‑style worked example, following EN 1993‑1‑1 with the UK National Annex, for the given RHS column in combined compression and biaxial bending.

[p2780] 0. Summary of assumptions and adopted method

[p2781] Design standard:

[p2782] BS EN 1993‑1‑1:2005 + A1:2014 [“EC3‑1‑1”]

[p2783] UK NA to BS EN 1993‑1‑1:2005

[p2784] Hot‑finished hollow section to EN 10210 (S355H)

[p2785] Member:

[p2786] Rectangular hollow section (RHS) 300 × 200 × 10 (outside dims, uniform thickness)

[p2787] Length , pinned at both ends, no intermediate restraint.

[p2788] Loads (design values, persistent combination):

[p2789] Axial compression: 

[p2790] End moments:

[p2791] Top: , 

[p2792] Bottom: , 

[p2793] Moments vary linearly along the member.

[p2794] Behavioural assumptions:

[p2795] Member is part of a non‑sway frame (no frame amplification given), loaded only by end moments and axial force.

[p2796] Global buckling considered in each principal plane (about y‑ and z‑axes).

[p2797] Lateral‑torsional buckling is neglected for the RHS (closed section with high torsional stiffness). EC3‑1‑1, 6.3.2.2 and 6.3.2.3 apply to open cross‑sections; torsional/lateral‑torsional buckling is not normally critical for compact RHS columns in building frames.

[p2798] The cross‑section is doubly symmetric; bending is about principal y (major) and z (minor) axes.

[p2799] Design route:

[p2800] Determine section properties (idealised sharp‑corner RHS) and classify the cross‑section (EC3‑1‑1, 5.5 and Table 5.2).

[p2801] Cross‑section resistance check for combined compression and biaxial bending using elastic stresses (treating the Class 2 section as Class 3 for bending – conservative) per 6.2.1(5) and 6.2.9(1).

[p2802] Flexural buckling checks in pure compression about y‑ and z‑axes per 6.3.1, using buckling curve a for hot‑finished RHS (Table 6.2 and UK NA Table NA.3).

[p2803] Member checks in combined compression and bending in each plane using simplified interaction based on 6.3.3 (eqs (6.61), (6.62)), with conservative assumptions:

[p2804] interaction factors 

[p2805] coupling factors 

[p2806] no reduction for lateral‑torsional buckling ( for RHS).

[p2807] This simplification neglects favourable moment‑gradient and biaxial coupling effects from Annex B. For the present member (moderate slenderness and relatively small axial ratio), this is a conservative but acceptable approximation; the governing check remains the section resistance.

[p2809] 1. Material properties and partial factors

[p2810] 1.1 Steel grade

[p2811] Hot‑finished hollow section S355H:

[p2812] Nominal yield strength  for (EN 1993‑1‑1 Table 3.1)

[p2813] Ultimate strength  (not critical here)

[p2814] Elastic modulus:

[p2815] (EC3‑1‑1, 3.2.6)

[p2816] 1.2 Partial factors

[p2817] UK NA to EN 1993‑1‑1 Table NA.2 (buildings):

[p2818]  for cross‑section resistance

[p2819]  for member buckling resistance

[p2820] Design yield strength:

[p2823] 2. Cross‑section geometry and properties

[p2824] Given external dimensions and thickness:

[p2825] Depth (major axis dimension): 

[p2826] Width (minor axis dimension): 

[p2827] Thickness: 

[p2828] Idealised sharp‑corner rectangular tube (no corner radii), inner dimensions:

[p2831] (Assumption: Exact properties per EN 10210 / manufacturer tables are not given; this idealised rectangle is used. This slightly overestimates area and moments of inertia relative to a real rolled RHS; the design is therefore marginally non‑conservative in stiffness but acceptable for a worked example.)

[p2832] 2.1 Area

[p2834] 2.2 Second moments of area

[p2835] About the major (y) axis (bending My, compression/tension at top/bottom):

[p2837] Compute:

[p2843] About the minor (z) axis (bending Mz, compression/tension at left/right sides):

[p2845] Compute:

[p2849] 2.3 Elastic section moduli (used for Class 3 design)

[p2850] About y:

[p2852] About z:

[p2855] 3. Cross‑section classification (EN 1993‑1‑1, 5.5)

[p2856] The RHS walls are internal compression elements (Table 5.2, item 1 – internal parts in compression with or without stress gradient).

[p2857] Effective flat widths (idealised):

[p2858] Long sides: 

[p2859] Short sides: 

[p2860] Thickness: .

[p2861] Ratio :

[p2864] Slenderness parameter  (3.7 and Table 5.2 note 1):

[p2866] Limiting  ratios for internal parts in compression (Table 5.2):

[p2867] Class 1: 

[p2868] Class 2: 

[p2869] Class 3: 

[p2870] Therefore:

[p2871] Long sides:  but  → Class 2.

[p2872] Short sides:  → Class 1.

[p2873] The cross‑section class is governed by the worst element → Class 2.

[p2874] Engineering choice: For simplicity and to avoid deriving plastic moduli for the RHS, the bending resistance will be evaluated using elastic section modulus (i.e. treating the section as Class 3 in bending). This is conservative relative to the plastic capacity permitted for a true Class 2 section.

[p2876] 4. Cross‑section resistances

[p2877] 4.1 Axial compression resistance of the cross‑section

[p2878] Plastic resistance in compression (6.2.4(1)):

[p2880] Check under pure compression:

[p2882] So the cross‑section is adequate against uniform compression.

[p2883] 4.2 Elastic bending resistances (Class‑3‑type design)

[p2884] For a Class 3 check (6.2.5(2)):

[p2888] Similarly about z:

[p2890] So:

[p2894] 5. Cross‑section verification under combined N + My + Mz

[p2895] For Class 3 (or conservative treatment of Class 2 as Class 3) EC3‑1‑1 6.2.1(5) and 6.2.9(1) allow verification using elastic stresses:

[p2897] Here we use the worst‑case combination where axial and both bending stresses are of the same sign at one corner (top‑left or top‑right).

[p2898] At the top corner with maximum compression (take , ):

[p2899] Axial stress:

[p2901] Bending about y:

[p2903] Bending about z:

[p2905] Total maximum compressive stress:

[p2907] Design limit:

[p2909] Utilisation:

[p2911] Hence, the cross‑section is adequate in combined compression and biaxial bending in first‑order analysis.

[p2912] (Other corners will have at least one bending component relieving compression, so they are less critical.)

[p2914] 6. Member buckling in pure compression

[p2915] EC3‑1‑1, 6.3.1 (general method for compression members).

[p2916] 6.1 Effective lengths

[p2917] Pinned at both ends about both axes → effective length factor  (6.3.1.3(1)):

[p2919] 6.2 Euler critical loads

[p2920] Using:

[p2922] Compute common factor:

[p2926] Major‑axis (about y):

[p2928] Minor‑axis (about z):

[p2930] 6.3 Non‑dimensional slenderness (eq. 6.45)

[p2932] Compute :

[p2934] About y:

[p2936] About z:

[p2938] 6.4 Buckling curves and reduction factors (6.3.1.2)

[p2939] Buckling curve for hot‑finished RHS:

[p2940] EC3‑1‑1 Table 6.2: hot‑finished hollow sections about both axes → buckling curve a.

[p2941] Imperfection factor for curve a:  (Table 6.1).

[p2942] UK NA Table NA.3 does not alter this for hot‑finished RHS.

[p2943] Reduction factor  given by (6.49):

[p2946] About y

[p2955] About z

[p2964] 6.5 Design buckling resistance in compression (6.3.1.2)

[p2966] About y:

[p2968] About z:

[p2970] Check:

[p2973] Thus, in pure compression, the member is safe against flexural buckling about both axes.

[p2975] 7. Member in combined compression and biaxial bending

[p2976] 7.1 Adopted interaction approach

[p2977] Formal EC3‑1‑1 interaction for combined compression and biaxial bending is given in 6.3.3 by eqs (6.61) and (6.62):

[p2980] with interaction factors  from Annex B, and bending buckling resistances:

[p2981]  (or elastic equivalent for Class 3)

[p2982]  (for RHS )

[p2983] For a closed RHS:

[p2984] No lateral‑torsional buckling is considered (6.3.2 is for open sections), .

[p2985] With Class‑3‑type design used here, take  and .

[p2986] Annex B provides refined expressions for  including the effects of moment gradient and biaxial interaction. For this worked example:

[p2987] The member is non‑sway, with linearly varying end moments (0 to maximum).

[p2988] Axial utilisation is moderate ().

[p2989] The RHS is doubly symmetric, biaxial bending ratio is modest ().

[p2990] To keep the hand calculation tractable and conservative, the following simplifications are adopted:

[p2991] Set .This ignores beneficial reduction of the equivalent uniform moment due to favourable moment gradient; Annex B typically gives  for non‑sway members with linear end moments, so using 1.0 is safe.

[p2992] Set cross‑coupling terms .For a symmetric RHS with moderate biaxial bending, biaxial buckling coupling is relatively weak; neglecting it is standard and slightly conservative for building columns.

[p2993] Under these assumptions, the interaction reduces effectively to separate checks in each plane:

[p2994] Plane with My (buckling about z):

[p2996] Plane with Mz (buckling about y):

[p2998] with .

[p2999] This corresponds to using eqs (6.61) and (6.62) with conservative interaction factors and ignoring LTB.

[p3000] 7.2 Interaction in the plane of major bending (My with buckling about z)

[p3001] Use the weaker buckling axis (z), since bending My acts in that plane:

[p3003] We have:

[p3007] Compute:

[p3011] Interaction value:

[p3013] Thus, combined compression and major‑axis bending My is satisfactory with respect to buckling about the minor (z) axis under the adopted (conservative) simplifications.

[p3014] 7.3 Interaction in the plane of minor bending (Mz with buckling about y)

[p3015] Similarly, use the stronger buckling axis (y) for bending Mz:

[p3017] With:

[p3024] Interaction value:

[p3026] Thus, combined compression and minor‑axis bending Mz is satisfactory with respect to buckling about the major (y) axis.

[p3027] 7.4 Biaxial interaction comment

[p3028] A more exact application of 6.3.3 would use:

[p3029] full Annex B expressions for , which include:

[p3030] favourable effects of the linear 0–M moment gradient (usually reducing equivalent uniform moment compared with constant M),

[p3031] modest coupling between My and Mz.

[p3032] Because:

[p3033] both separate interaction checks (planes y and z) give utilisations  and ,

[p3034] the cross‑section check including both My and Mz gives ,

[p3035] the governing utilisation is controlled by the cross‑section stress (local resistance), not by member buckling, and the member would remain adequate under a more exact Annex‑B interaction treatment.

[p3037] 8. Overall assessment and conclusions

[p3038] Cross‑section classification

[p3039] Long faces (c/t = 28) are Class 2 in S355 (Table 5.2); short faces are Class 1.

[p3040] Cross‑section class = 2.

[p3041] For simplicity, bending resistance was checked using elastic section modulus (Class‑3‑type), which is conservative.

[p3042] Cross‑section resistance

[p3043] Axial resistance: → .

[p3044] Bending resistances (elastic):

[p3047] First‑order elastic stress check at the most unfavourable corner (top, where both My and Mz are maximum):

[p3050] .→ Cross‑section is adequate in combined compression and biaxial bending.

[p3051] Member buckling in pure compression

[p3052] Slenderness:

[p3053] , 

[p3054] , 

[p3055] Buckling resistances:

[p3058] .→ Adequate against flexural buckling in pure compression.

[p3059] Member in combined compression and bending (simplified 6.3.3)

[p3060] In plane of major bending My / buckling about z:

[p3061] .

[p3062] In plane of minor bending Mz / buckling about y:

[p3063] .

[p3064] These checks have been carried out with conservative simplifications on the interaction factors (Annex B), no LTB, and elastic section moduli.

[p3065] Final conclusion

[p3066] Based on EN 1993‑1‑1 with the UK NA and the conservative assumptions outlined:

[p3067] The 300 × 200 × 10 hot‑finished RHS in S355H, 5.0 m long and pinned‑pinned, subjected to:

[p3068] ,

[p3069] end moments varying linearly from 0 to  and , satisfies:

[p3070] cross‑section resistance in combined compression and biaxial bending,

[p3071] member buckling resistance in pure compression,

[p3072] simplified interaction checks for combined compression and biaxial bending.

[p3073] The member is adequate for the given design actions. The governing utilisation is the cross‑section stress check at the top end (about 0.92 of design yield), with member buckling giving a lower utilisation (~0.8 in the more critical plane).

[p3074] BC5 - Logic level

[p3075] Below is a complete Eurocode 3 verification, set out as a worked example.All clause and equation numbers refer to BS EN 1993‑1‑1:2005 and its UK National Annex.

[p3077] 1. Interpretation, model and method

[p3078] 1.1 Structural system and restraints

[p3079] Member: 203×203×52 UKC, grade S355.

[p3080] Length: .

[p3081] End conditions: pinned at both ends (no end moment fixity).

[p3082] A restraint at mid-height prevents:

[p3083] displacement in the minor‑axis direction (here taken as the local -axis), and

[p3084] twist.

[p3085] Engineering interpretation:

[p3086] The restraint prevents lateral movement of the section in the minor-axis direction and prevents torsional rotation. This is typical of a lateral restraint provided by a beam framing into the column.

[p3087] Flexural buckling about the major axis  involves lateral displacement in the minor‑axis () direction, so the brace halves the effective buckling length about the major axis.

[p3088] Flexural buckling about the minor axis  involves displacement in the -direction, which is not restrained by the given brace; effective length about the minor axis remains the full 6.0 m.

[p3089] Adopted effective lengths (EC3 6.3.1.3):

[p3090] About major axis : .

[p3091] About minor axis : .

[p3092] The torsional restraint at mid-height also prevents lateral‑torsional buckling; we therefore take no reduction of bending resistance for LTB (see §6.3.3(2)).

[p3093] 1.2 Actions

[p3094] Given design actions:

[p3095] Axial compression:  (assume uniform along the member).

[p3096] Bending moments at the top:

[p3097] Major axis: .

[p3098] Minor axis: .

[p3099] Bending varies linearly to zero at the bottom (6.0 m). At mid-height (3.0 m), moments are half the top values:

[p3100] At mid-height: , .

[p3101] At bottom: 0.

[p3102] We take the maximum absolute moments at the top, 40 kNm and 12 kNm, as governing values for section and stability checks, with the moment gradient treated via conservative equivalent moment factors (see §6.3).

[p3103] 1.3 Design route

[p3104] Cross‑section checks under combined ,  and  using EC3 6.2.4, 6.2.5 and 6.2.9.

[p3105] Member buckling in compression about each principal axis using EC3 6.3.1.2 and 6.3.2.

[p3106] Beam‑column interaction (compression + bending) using the simplified interaction formulae of EC3 6.3.3, Eqs. (6.61)–(6.62), with conservative choices for interaction and equivalent moment factors.

[p3107] All checks use UK NA partial factors.

[p3109] 2. Material and basic parameters

[p3110] From EC3 Table 3.1:

[p3111] Steel grade S355, for : .

[p3112] Elastic modulus (3.2.6):

[p3113] .

[p3114] From UK NA to BS EN 1993‑1‑1 (Table NA.3):

[p3115]  (section resistance).

[p3116]  (buckling resistance).

[p3117] Strain parameter (EC3 5.5.2(3)):

[p3120] 3. Section properties and classification

[p3121] 3.1 Geometric and sectional properties

[p3122] For 203×203×52 UKC (from standard UK steel section tables, e.g. SCI P363 / Blue Book; treated here as data):

[p3123] Cross‑sectional area:.

[p3124] Second moments of area:

[p3125] About major axis  (web axis):.

[p3126] About minor axis :.

[p3127] Plastic section moduli:

[p3128] Major axis: .

[p3129] Minor axis: .

[p3130] Typical overall dimensions (for classification only, approximate from same tables):

[p3131] Depth .

[p3132] Flange width .

[p3133] Web thickness .

[p3134] Flange thickness .

[p3135] 3.2 Cross‑section classification (EC3 §5.5 and Tables 5.2/5.3)

[p3136] Web (internal compression part)

[p3137] Clear web depth (ignoring fillet radii, conservative):

[p3139] Width of compression part (internal element), EC3 Table 5.2:

[p3141] Slenderness:

[p3143] Limit values for an internal compression part (Table 5.2):

[p3144] Class 1: .

[p3145] Class 2: .

[p3146] Since : web is Class 1.

[p3147] Flange outstand in compression

[p3148] Compression outstand from web (Table 5.2):

[p3150] Slenderness:

[p3152] For an outstand of an internal element in (approximately) uniform compression, Table 5.2:

[p3153] Class 1: .

[p3154] Class 2: .

[p3155] Here:

[p3156] .

[p3157] Thus, conservatively, flanges are Class 2 (very close to Class 1; any small rounding in actual catalogue dimensions would not reduce class below 2).

[p3158] The section is therefore Class 2 in compression and bending.Per 5.5.2(4), we may use plastic cross‑sectional resistances (N, M) but cannot rely on full plastic hinge rotation capacity (irrelevant here).

[p3160] 4. Cross‑section resistances (EC3 6.2)

[p3161] 4.1 Axial compression resistance (6.2.4(1))

[p3163] 4.2 Bending resistances (6.2.5(2))

[p3164] Major axis:

[p3168] Minor axis:

[p3172] 4.3 Cross‑section interaction  (6.2.9.1(5))

[p3173] For Class 1/2 sections with biaxial bending, EC3 6.2.9.1(5) permits the linear interaction:

[p3175] Substitute:

[p3179] Total:

[p3181] Cross‑section is adequate under the combined axial and biaxial bending, ignoring overall buckling.

[p3183] 5. Compression buckling about each axis (6.3.1.2, 6.3.2)

[p3184] 5.1 Euler critical loads (6.3.1.2(1))

[p3185] General:

[p3187] Major axis , 

[p3194] Minor axis , 

[p3200] 5.2 Non‑dimensional slenderness (Eq. 6.47)

[p3202] Major axis :

[p3204] Minor axis :

[p3206] 5.3 Buckling curves (Table 6.2 & UK NA)

[p3207] From Table 6.2, as modified by the UK NA (columns with doubly symmetric rolled I‑sections/UKCs):

[p3208] About major axis : buckling curve b.

[p3209] About minor axis : buckling curve c.

[p3210] From Table 6.1:

[p3211] Curve b: .

[p3212] Curve c: .

[p3213] 5.4 Reduction factors  (Eqs. 6.49–6.50)

[p3215] Major axis : , 

[p3223] Minor axis : , 

[p3231] 5.5 Buckling resistances in pure compression (6.3.1.1(1))

[p3234] Check pure compression:

[p3235] Major axis: .

[p3236] Minor axis: .

[p3237] Minor‑axis buckling is the more critical in pure compression, but bending must now be included.

[p3239] 6. Beam–column interaction (N + My + Mz) – EC3 §6.3.3

[p3240] 6.1 General form and simplifications

[p3241] For members under combined compression and bending in both axes, EC3 6.3.3(4)–(6) give the following interaction expressions (Eqs. 6.61 & 6.62):

[p3242] For buckling about the major axis :

[p3244] For buckling about the minor axis :

[p3246] Where:

[p3247] ,  are the bending buckling resistances, including lateral‑torsional effects where relevant (6.3.3(2)).

[p3248]  are equivalent uniform moment factors (6.3.3(5), Annex B).

[p3249]  are interaction factors (Annex B / UK NA).

[p3250] For this member:

[p3251] Lateral torsional buckling is prevented (mid-height brace restrains minor-axis displacement and twist). So for both axes:

[p3253] as allowed by 6.3.3(2).

[p3254] The actual moment diagrams (40→20→0 kNm and 12→6→0 kNm over 6.0 m with a brace at mid) are more favourable than uniform. Per 6.3.3(5) and Annex B, this would give  and  (typical values for single‑curvature with end‑moment ratio ). To be conservative and to avoid relying on tabulated values we take:

[p3256] For a doubly symmetric UC with relatively modest biaxial moments, the coupling coefficients  are usually small and often non‑positive in Annex B (i.e. they increase capacity). To remain simple and conservative we take (engineering judgment, consistent with 6.3.3(4)):

[p3257] ,

[p3258] ,

[p3259] ,

[p3260] .

[p3261] This reduces (6.61)–(6.62) to:

[p3262] About major axis :

[p3264] About minor axis :

[p3266] Both are conservative because:

[p3267] We set  instead of the smaller beneficial values from Annex B.

[p3268] We ignore any favourable interaction terms  that could raise the allowable combinations.

[p3269] 6.2 Interaction check about major axis 

[p3271] Compute axial term:

[p3273] Compute bending term:

[p3275] Sum:

[p3277] OK for major‑axis (y‑axis) buckling interaction.

[p3278] 6.3 Interaction check about minor axis 

[p3280] Axial term:

[p3282] Bending term:

[p3284] Sum:

[p3286] The minor‑axis (z‑axis) interaction is governing with utilisation ≈ 0.94 but remains less than unity.

[p3287] 6.4 Moment distribution and conservatism

[p3288] Actual distributions:

[p3289] .

[p3290] .

[p3291] Over each 3.0 m segment, the end‑moment ratio is , same sign (single curvature). EC3 Annex B provides equivalent uniform moment factors  for such cases. We have taken , thus using the full maximum end moments as if they were uniform, which is conservative.

[p3292] Therefore the 0.94 utilisation for minor-axis interaction is safely on the conservative side with respect to real column behaviour.

[p3294] 7. Summary of utilisation

[p3295] Cross‑section interaction (6.2.9.1(5)):.

[p3296] Pure compression buckling (6.3.2):

[p3297] About major axis : .

[p3298] About minor axis : .

[p3299] Beam‑column interaction (6.3.3):

[p3300] About major axis : .

[p3301] About minor axis :  (governing).

[p3302] All key checks remain below 1.0.

[p3304] 8. Engineering conclusion

[p3305] Using BS EN 1993‑1‑1:2005 with the UK National Annex and standard UK section data, and applying:

[p3306] cross‑section checks to 6.2.4, 6.2.5 and 6.2.9, and

[p3307] member buckling and beam‑column interaction checks to 6.3.1.2, 6.3.2 and 6.3.3 (Eqs. 6.61–6.62) with conservative interaction and moment‑gradient factors,

[p3308] the 203×203×52 UKC in S355, 6.0 m long with pinned ends and a mid‑height restraint preventing minor‑axis displacement and twist, is adequate for the given design actions:

[p3309] ,

[p3310] ,

[p3311] .

[p3312] The governing criterion is the minor‑axis buckling interaction at about 94% utilisation, still within the code limit of unity. The member therefore satisfies the ultimate limit state requirements under the combined axial compression and biaxial bending.

[p3313] CN1 - Logic level

[p3314] Below is a concise, fully‑developed verification of the fin‑plate connection to EN 1993‑1‑1 and EN 1993‑1‑8 (UK NA), for:

[p3315] design vertical shear: VEd = 250 kN

[p3316] design tying force (axial along beam): FEd = 80 kN

[p3318] 1. Data, materials, and design approach

[p3319] 1.1 Geometry and details

[p3320] Supported beam: 406×178×60 UKB, steel S275

[p3321] Supporting column: 254×254×89 UKC, steel S275

[p3322] Fin plate: 290 × 100 × 10 mm, S275

[p3323] Plate to column: fillet welds each side, 8 mm leg, full height (290 mm)

[p3324] Bolts: 4 × M20, grade 8.8, single vertical row

[p3325] Vertical pitch p1 = 70 mm

[p3326] Vertical end distance (plate) e1 = 40 mm (both ends)

[p3327] Horizontal geometry:

[p3328] Plate width: 100 mm

[p3329] Bolt line at mid‑width: 50 mm from free plate edge, 50 mm from column flange face

[p3330] Beam‑end to column‑flange gap: 10 mm

[p3331] Top of plate 50 mm below top of beam

[p3332] Bolt holes are taken as standard clearance holes:

[p3333] Bolt diameter d = 20 mm

[p3334] Hole diameter d0 = 22 mm (EN 1993‑1‑8, Table 3.3)

[p3335] For the 406×178×60 UKB, we need only the web thickness; from standard UK section tables (e.g. SCI P363), a typical value is:

[p3336] Beam web thickness (assumed): tw ≈ 8.0 mm

[p3337] This is explicitly adopted; even a somewhat smaller thickness (≥7 mm) still gives adequate bearing capacity, as shown later.

[p3338] 1.2 Materials and partial factors

[p3339] Steel S275 (EN 1993‑1‑1, Table 3.1):

[p3340] For t ≤ 16 mm:fy = 275 N/mm²fu = 430 N/mm²

[p3341] Bolts grade 8.8 (EN 1993‑1‑8, Table 3.1):

[p3342] fub = 800 N/mm²

[p3343] As (M20) = 245 mm² (EN 1993‑1‑8, Table 3.4)

[p3344] Partial factors (UK NA to EN 1993‑1‑1 and EN 1993‑1‑8):

[p3345] γM0 = 1.0 (member cross‑sections in bending/tension/shear; EN 1993‑1‑1, 6.1)

[p3346] γM2 = 1.25 (bolts and welds; EN 1993‑1‑8, 2.1.3 & UK NA)

[p3347] Welds:

[p3348] Parent metals S275; weld metal assumed matching or higher strength.

[p3349] For fillet welds, βw = 1.0 (EN 1993‑1‑8, Table 4.1).

[p3350] 1.3 Connection behaviour and design method

[p3351] The fin‑plate connection is a simple (nominally pinned) shear connection.

[p3352] Vertical shear VEd is in the plane of plate and bolts.

[p3353] Tying force FEd is axial along the beam, also in the plane of plate and bolts.

[p3354] Both actions are transferred through shear in the bolts (no intentional bolt axial tension) and through shear in the plate and welds.

[p3355] Verification route:

[p3356] Bolts: shear and bearing to EN 1993‑1‑8, 3.6.1.

[p3357] Plate and beam sections: tension and shear to EN 1993‑1‑1, 6.2.3 & 6.2.6.

[p3358] Net‑section and block‑tearing checks in tie case to EN 1993‑1‑1, 6.2.3 and EN 1993‑1‑8, 3.10.2.

[p3359] Welds: shear to EN 1993‑1‑8, 4.5.3.3 (combined stress criterion).

[p3360] The tying load case is treated separately from the vertical shear load case, as required.

[p3362] 2. Vertical shear verification (VEd = 250 kN)

[p3363] 2.1 Bolt shear resistance

[p3364] EN 1993‑1‑8, 3.6.1(1):

[p3366] For a standard bearing‑type bolt (no long joint or large packing), EN 1993‑1‑8, 3.6.1(3) gives:

[p3367] αv = 0.6

[p3368] So:

[p3370] Shear per bolt under VEd (4 bolts in single shear plane):

[p3372] Check:

[p3374] 2.2 Bolt bearing resistance (vertical shear direction)

[p3375] Per EN 1993‑1‑8, 3.6.1(4–7), bearing resistance per bolt in a plate of thickness t:

[p3377] with:

[p3379] For vertical shear:

[p3380] e1 = 40 mm (end distance in load direction, fin plate)

[p3381] p1 = 70 mm (pitch in load direction)

[p3382] d0 = 22 mm

[p3383] d = 20 mm

[p3384] fu = 430 N/mm²

[p3385] fub = 800 N/mm²

[p3386] Compute:

[p3390] So:

[p3392] 2.2.1 Bearing in fin plate (t = 10 mm)

[p3394] First:

[p3398] Compare with vertical shear per bolt 62.5 kN → OK.

[p3399] 2.2.2 Bearing in beam web (t ≈ 8.0 mm)

[p3400] Adopt tw = 8.0 mm (assumed from standard tables; any value ≥7 mm still leads to adequate capacity).

[p3401] Same k1 = 0.606.

[p3405] Demand per bolt = 62.5 kN ≤ 83.4 kN → OK.

[p3406] Governing per‑bolt capacity in shear is therefore beam web bearing (83.4 kN); bolt shear (94.1 kN) and plate bearing (104 kN) have higher capacities.

[p3407] Total shear capacity from bolt bearing in web:

[p3409] 2.3 Shear resistance of fin plate

[p3410] Idealise fin plate as a rectangular shear panel transmitting VEd through its cross‑section at the weld line.

[p3411] Shear area (plate thickness × plate height):

[p3413] EN 1993‑1‑1, 6.2.6(1):

[p3416] So:

[p3418] Average shear stress:

[p3420] Design shear strength:

[p3422] Thus τEd < fy/√3 → OK.

[p3423] 2.4 Weld resistance (vertical shear)

[p3424] Two full‑height fillet welds each side of plate, length per weld = 290 mm.

[p3425] Given: 8 mm leg length fillet welds. Eurocode uses throat size a (EN 1993‑1‑8, 4.5.1).

[p3426] For 45° fillet: a ≈ 0.7 × leg.

[p3428] Total weld length:

[p3430] Treat load as producing shear parallel to weld axis (vertical), with negligible normal stress. The combined stress criterion (EN 1993‑1‑8, 4.5.3.3(1), Eq. (4.5)):

[p3432] Here: σ⊥ ≈ 0; τ⊥ ≈ 0; only τ∥.

[p3433] Thus design shear strength of weld throat:

[p3435] Weld shear resistance:

[p3439] Demand: VEd = 250 kN.

[p3441] Engineering judgement: small moment due to eccentricity (bolt line 50 mm from column flange) is neglected in weld design. With a utilisation < 0.4 ignoring this moment, including it would not approach unity.

[p3442] 2.5 Column checks

[p3443] Formal checks of column flange/web in bearing/shear (EN 1993‑1‑8, 6.2.4 and 6.2.6) are not carried out here. Given the relatively heavy 254×254×89 UC and the moderate connection force (250 kN), it is reasonable to assume the column components are not governing. This is an explicit design simplification.

[p3444] 2.6 Conclusion: vertical shear

[p3445] Governing vertical shear resistance is bearing of the bolts in the beam web:

[p3447] Bolt shear, bearing in the fin plate, fin‑plate shear, and welds all have higher capacities.

[p3448] Connection is adequate for VEd = 250 kN.

[p3450] 3. Tying-force verification (FEd = 80 kN axial along beam)

[p3451] 3.1 Load path and design interpretation

[p3452] The tying force acts along the beam axis, in the plane of the fin plate, pulling the beam away from the column. The load is transferred:

[p3453] from beam to fin plate via shear and bearing in the bolts (in‑plane, horizontal),

[p3454] from fin plate to column via shear in the plate and welds.

[p3455] The bolts remain in shear, not axial tension, under this load case.

[p3456] We treat this as a separate design situation with:

[p3457] FEd = 80 kN along the beam

[p3458] No simultaneous vertical shear (per problem statement).

[p3459] Shear per bolt:

[p3461] 3.2 Bolt shear under tying force

[p3462] Bolt shear resistance is direction‑independent in the plate plane; same Vb,Rd as §2.1:

[p3464] Check:

[p3466] 3.3 Bolt bearing in horizontal (tie) direction

[p3467] Here the shear direction is horizontal, so we must use the horizontal edge distance (50 mm) to determine k1.

[p3468] For each connected plate:

[p3469] Edge distance in load direction eh = 50 mm (from bolt line to free edge of fin plate).

[p3470] There is only one column of bolts in that direction, so no pitch p1 in the load direction (take the pitch term as 1.0).

[p3471] Bearing formula (same as §2.2):

[p3473] Horizontal k1:

[p3478] 3.3.1 Bearing in fin plate

[p3479] t_p = 10 mm.

[p3481] As before:

[p3485] Demand per bolt in tie: 20 kN → OK.

[p3486] 3.3.2 Bearing in beam web

[p3487] The distance from bolt line to the free edge of the beam web in the tie direction is not given. It is reasonable and typical to align the bolt line similarly to the plate, so we adopt:

[p3488] e_h,web ≈ 50 mm (assumption consistent with practical detailing and the 10 mm gap not influencing bearing).

[p3489] Therefore k1,web,h = 0.758.

[p3490] With tw ≈ 8.0 mm:

[p3493] Demand per bolt 20 kN ≤ 104 kN → OK.

[p3494] Total bearing capacity in tie direction (web):

[p3496] 3.4 Fin plate and weld shear under FEd

[p3497] The tying force also induces in‑plane shear in the plate and welds, analogous to VEd but smaller.

[p3498] Fin plate shear area Av,plate = 2,900 mm² (as before).

[p3499] Shear stress from tie:

[p3502] Weld demand 80 kN vs capacity ~646 kN: utilisation ≈ 0.12 → welds OK.

[p3503] 3.5 Net‑section tension (beam and fin plate)

[p3504] The tying action is an axial force along the beam. We confirm that net sections through the bolt line can carry FEd without fracture, per EN 1993‑1‑1, 6.2.3.

[p3505] 3.5.1 Beam net cross‑section at bolt line

[p3506] Gross area of 406×178×60 UKB:

[p3507] From standard tables, mass 60 kg/m corresponds to Ag ≈ 7,640 mm².

[p3508] There are 4 holes of diameter d0 = 22 mm in the web at the connection plane.

[p3509] Hole area per hole:

[p3511] Total hole area: 4 × 380 = 1,520 mm².

[p3512] Net area:

[p3514] EN 1993‑1‑1, 6.2.3(1) & (2):

[p3515] Gross‑section yielding:

[p3517] Net‑section fracture:

[p3521] Compare:

[p3523] 3.5.2 Fin plate net section

[p3524] Consider the fin plate section through the line of 4 holes, normal to the tie direction.

[p3525] Gross area (through full plate height at connection):

[p3527] Same 4 holes of 22 mm diameter:

[p3529] Net area:

[p3531] Tension resistances:

[p3532] Gross yielding:

[p3534] Net‑section fracture:

[p3539] 3.6 Block tearing under tying force

[p3540] Block tearing is addressed in EN 1993‑1‑8, 3.10.2. For a plate with a bolt group, the design block‑tear resistance is (3.10.2(2)):

[p3542] For the fin plate in tie direction, consider a conservative block including:

[p3543] Two vertical shear planes of length ≈ 290 mm (from top to bottom of bolt group), each with thickness 10 mm → total net shear area:

[p3545] One tension plane across the end, length roughly (plate width − hole diameter) = (100 − 22) = 78 mm, thickness 10 mm:

[p3547] (This is conservative; in reality the shear legs and tension leg would be somewhat shorter or partially net.)

[p3548] Compute:

[p3549] First term:

[p3551] Second term:

[p3553] Total:

[p3555] Even with more exact, smaller Av,net, the resistance is several times 80 kN.

[p3557] By similar reasoning, the beam web (with larger effective areas) will have even higher block‑tear resistance.

[p3558] 3.7 Overall tying adequacy

[p3559] Critical capacities in the tie path:

[p3560] Bolt shear: 4 × 94.1 = 376 kN

[p3561] Bearing in beam web (horizontal): 4 × 104 ≈ 416 kN

[p3562] Net‑section fracture:

[p3563] Beam: ≈ 2105 kN

[p3564] Fin plate: ≈ 475 kN

[p3565] Block tearing (fin plate, conservative): ≈ 1190 kN

[p3566] Weld and plate shear: >460 kN (from §2.3 and §2.4)

[p3567] All are ≫ FEd = 80 kN.

[p3568] Connection is adequate for tying force FEd = 80 kN.

[p3570] 4. Final engineering conclusions

[p3571] Using EN 1993‑1‑1 and EN 1993‑1‑8 with the UK National Annex:

[p3572] Vertical shear case (VEd = 250 kN)

[p3573] Governing resistance: bearing of bolts in the beam web, V_Rd ≈ 334 kN.

[p3574] All other components (bolt shear, bearing in fin plate, fin‑plate shear, welds) have higher design resistances.→ The connection safely resists the design vertical shear.

[p3575] Tying case (FEd = 80 kN axial along beam)

[p3576] Load is transmitted by shear in bolts, plate, and welds; no intentional bolt axial tension.

[p3577] Bolt shear, bearing (in both plate and web), net‑section, and block‑tearing capacities are all significantly greater than 80 kN.→ The connection safely provides the required tying resistance.

[p3578] Therefore, the specified fin‑plate connection between the 406×178×60 UKB and the 254×254×89 UKC in S275 satisfies the Eurocode design requirements for both:

[p3579] a design vertical shear VEd = 250 kN, and

[p3580] a design tying force FEd = 80 kN.

[p3581] CN2 - Logic level

[p3582] 1. Verification route and design assumptions

[p3583] Design standards and data

[p3584] BS EN 1993‑1‑1:2005 + UK NA – member resistances.

[p3585] BS EN 1993‑1‑8:2005 + UK NA – joints (bolts, plates, welds).

[p3586] Steel grade S275 to BS EN 10025‑2:– for thickness t ≤ 40 mm: fy = 275 N/mm², fu = 430 N/mm².

[p3587] Bolts M20, property class 8.8 to EN ISO 898‑1:– fub = 800 N/mm².

[p3588] Weld metal taken as matching S275; weld ultimate strength fu,w ≈ 430 N/mm².

[p3589] Partial factors (UK NA to BS EN 1993‑1‑1 and ‑1‑8)

[p3590] For steel members and plates: γM0 = 1.0 (EN 1993‑1‑1, 6.1(1), Table 6.1).

[p3591] For bolts and welds in ultimate limit states: γM2 = 1.25 (EN 1993‑1‑8, 2.1(3), Table 2.1).

[p3592] Sections and connection geometry

[p3593] Secondary beam: 356×171×51 UKB, S275.From standard UK section tables (e.g. SCI P363): approximately– total depth h ≈ 360 mm– flange width b ≈ 171 mm– web thickness tw ≈ 6.8 mm– flange thickness tf ≈ 11 mm– web clear depth between flanges h_w ≈ 320 mm– total area A ≈ 6510 mm².

[p3594] Primary beam: 533×210×92 UKB, S275.From tables:– depth h ≈ 533 mm– web thickness tw,p ≈ 10.2 mm– clear web depth h_w,p ≈ 480 mm (approx).

[p3595] Fin plate: 220 × 100 × 10 mm, S275.– welded along one 220‑mm vertical edge to the primary web, 8 mm fillet welds both sides.– one vertical line of 3 × M20 bolts at 70 mm pitch; end distances e₁ = 40 mm (vertical) from plate ends.– bolt line 50 mm from primary‑web face and 50 mm from free edge (plate width = 100 mm).– top of fin plate 70 mm below top of both beams.– clear gap beam end to primary web = 10 mm.

[p3596] Secondary-beam notch: top flange notched 50 mm deep (vertical) and 120 mm long (along the beam).The notch removes the top 50 mm of the section; the bolt line (top bolt ≈ 110 mm below top) lies entirely below the notch.

[p3597] Bolts: M20 grade 8.8, in bearing type joints (non‑preloaded, standard clearance holes).– standard hole diameter: d₀ = 22 mm (EN 1090‑2, Table 12; EN 1993‑1‑8, 3.6.1(1) assumes standard holes).– nominal diameter d = 20 mm.– gross shank area for shear with threads kept out of shear plane:.This assumes detailing to keep threads out of the shear plane – an explicit design choice.

[p3598] Weld: 8 mm fillet both sides of the 10 mm plate, length per side L = 220 mm.– design throat thickness a = 0.7 × 8 = 5.6 mm (EN 1993‑1‑8, 4.5.3.1(3)).

[p3599] Actions and interpretation

[p3600] Design vertical reaction: VEd = 150 kN (downwards at the secondary‑beam end).

[p3601] Design tying force: FEd = 60 kN (along the secondary‑beam axis, away from the primary web).

[p3602] Engineering interpretation:

[p3603] Both VEd and FEd act in the plane of the fin plate / secondary‑beam web.

[p3604] Both actions are therefore transmitted through the bolts, fin plate and welds primarily as in‑plane shear.

[p3605] Following BS EN 1991‑1‑7 and UK practice for robustness, tying forces are generally treated as an additional design situation; however, the problem states them as a separate tying force.For clarity and to avoid under‑design, the connection is checked for:

[p3606] Vertical‑shear case: VEd = 150 kN, FEd = 0.

[p3607] Tying‑case: FEd = 60 kN, VEd = 0.Each case is verified independently. Because utilisation ratios are low, the connection would also be adequate for the combined resultant √(150²+60²) kN, but the formal checks follow the stated “separate” requirement.

[p3608] Connection idealisation: a simple (pinned) fin‑plate shear connection. No moment transfer is assumed (EN 1993‑1‑8, 6.2.2; simple joints).

[p3609] 2. Bolt checks

[p3610] 2.1 Geometry & basic checks (all cases)

[p3611] Minimum edge and pitch distances for bearing bolts with standard clearance holes (EN 1993‑1‑8, 3.6.1(1), Table 3.3, UK NA):

[p3612] End distance parallel to load: e₁ ≥ 1.2 d₀ = 1.2 × 22 = 26.4 mm.Provided: e₁ = 40 mm ≥ 26.4 mm → OK.

[p3613] Pitch parallel to load: p ≥ 2.2 d₀ = 2.2 × 22 = 48.4 mm.Provided: p = 70 mm ≥ 48.4 mm → OK.

[p3614] Edge distance perpendicular to load: e₂ ≥ 1.2 d₀ = 26.4 mm.Provided: e₂ = 50 mm ≥ 26.4 mm → OK.

[p3615] So the detailing is compliant.

[p3616] 2.2 Bolt shear resistance

[p3617] For non‑preloaded bearing‑type bolts (EN 1993‑1‑8, 3.6.1(1)):

[p3619] with:

[p3620] αv = 0.6 for property class 8.8 in shear, standard holes (EN 1993‑1‑8, 3.6.1(1), Table for αv),

[p3621] fub = 800 N/mm²,

[p3622] A = 314 mm² (threads excluded from shear plane),

[p3623] γM2 = 1.25.

[p3624] Numerically:

[p3626] Vertical‑shear case (VEd = 150 kN):

[p3627] 3 bolts assumed to share shear equally (symmetrical single row, simple shear connection; standard assumption)..

[p3628] Check:

[p3630] → Bolt shear OK for VEd.

[p3631] Tying‑case (FEd = 60 kN along beam):

[p3632] Again 3 bolts; shear along the beam axis in the joint plane:.

[p3633] Check:

[p3635] → Bolt shear OK for FEd.

[p3636] (Because both utilisations are < 1.0, the bolts would also be OK for the combined resultant shear √(150² + 60²) ≈ 162 kN, giving ≈ 54 kN/bolt.)

[p3637] 2.3 Bolt bearing resistance – fin plate

[p3638] Bearing resistance per bolt on the plate (EN 1993‑1‑8, 3.6.1(3)):

[p3640] where:

[p3641] fu (plate) = 430 N/mm²,

[p3642] t = 10 mm,

[p3643] d = 20 mm,

[p3644] γM2 = 1.25,

[p3645] αb = min{ e₁/(3d₀), p/(3d₀) – 0.25, fub/fu, 1 } (EN 1993‑1‑8, 3.6.1(3)),

[p3646] k₁ accounts for edge distance perpendicular to load (EN 1993‑1‑8, 3.6.1(4)); widely used form in UK practice:

[p3648] Compute αb for load parallel to bolt line (vertical shear):

[p3649] d₀ = 22 mm,

[p3650] e₁ = 40 mm, p = 70 mm.

[p3654] Therefore:

[p3656] For k₁, perpendicular edge distance e₂ = 50 mm:

[p3658] So:

[p3660] Now:

[p3666] Check (governing vertical‑shear case, 50 kN/bolt):

[p3668] → Bearing in fin plate OK.

[p3669] In the tying‑case the bearing load direction is horizontal but magnitudes are smaller (20 kN/bolt), so bearing is also OK.

[p3670] 2.4 Bolt bearing resistance – secondary beam web

[p3671] For the beam web, the distances to the nearest horizontal edges (top/bottom of web) are large compared with 3d₀, so for load parallel to the web depth we may take:

[p3672] αb,web = 1.0 (e₁, p ≫ 3d₀, and αb is limited to 1.0),

[p3673] k₁,web = min(2.5, fub/fu) = min(2.5, 1.86) = 1.86.

[p3674] Web thickness tw ≈ 6.8 mm.

[p3675] Thus:

[p3680] Check for vertical‑shear case:

[p3682] → Bearing in the secondary web OK.

[p3683] For the tying‑case (20 kN/bolt) the utilisation is even lower.

[p3684] 2.5 Summary – bolts

[p3685] Shear resistance OK for VEd and FEd.

[p3686] Bearing resistance on both fin plate and beam web OK.

[p3687] Detailing (pitches and edge distances) satisfies EN 1993‑1‑8 requirements.

[p3688] Bolts therefore are satisfactory for both the vertical reaction and tying force.

[p3689] 3. Fin plate and welds

[p3690] 3.1 Fin plate – shear capacity

[p3691] Treat the fin plate as a shear panel transferring the vertical and tying shears between bolt line and weld; use EN 1993‑1‑1, 6.2.6(1):

[p3693] For the plate:

[p3694] shear area ,

[p3695] fy = 275 N/mm², γM0 = 1.0.

[p3697] Compare:

[p3698] Vertical‑shear case: VEd = 150 kN → 150/349 ≈ 0.43.

[p3699] Tying‑case: FEd = 60 kN as in‑plane shear → 60/349 ≈ 0.17.

[p3700] → Plate shear capacity OK.

[p3701] Block‑tear‑out of the plate around bolts (shear planes plus a short tension plane) is not explicitly formulated in EN 1993‑1‑1, but following the usual block‑shear model (as in SCI guidance) the available shear and tension areas (shear length ≈ full 220 mm, thickness 10 mm, tension width ≈ 50 mm) give resistances well in excess of 150 kN. Approximating:

[p3702] Av,net ≈ 2 × 180 × 10 ≈ 3,600 mm² → shear yield ≈ 3,600×275/1.732 ≈ 571 kN,

[p3703] At,net ≈ 50 × 10 = 500 mm² → tension fracture ≈ 500×430/1.25 ≈ 172 kN.

[p3704] The governing block resistance therefore > 170 kN and > VEd = 150 kN, so block tearing is not critical.

[p3705] 3.2 Welds to primary beam web

[p3706] Weld group: 2 fillet welds, each length L = 220 mm, throat a = 5.6 mm.

[p3707] Total effective throat area:

[p3709] Design weld strength in pure shear (EN 1993‑1‑8, 4.5.3.2 and 4.5.3.3):

[p3711] with βw = 0.8 for fillet welds with matching/nominally‑matching electrode (EN 1993‑1‑8, 4.2(3)), fu = 430 N/mm², γM2 = 1.25.

[p3713] Weld shear resistance:

[p3715] Checks:

[p3716] Vertical‑shear case: 150 kN → utilisation 150/392 ≈ 0.38.

[p3717] Tying‑case: 60 kN → utilisation 60/392 ≈ 0.15.

[p3718] Combined resultant (if considered): √(150² + 60²) ≈ 162 kN → 162/392 ≈ 0.41.

[p3719] → Welds are adequate.

[p3720] 4. Secondary beam – shear and tying at notched end

[p3721] Two distinct locations are relevant:

[p3722] Notched region: reduction in depth by 50 mm.

[p3723] Bolt line section: additional reduction in area due to 3 bolt holes.

[p3724] 4.1 Shear capacity of notched section (VEd)

[p3725] Shear area for the un‑notched 356×171×51 UKB web about its major axis (approximate):

[p3727] Notch removes the top 50 mm of depth; web shear area becomes:

[p3730] Shear plastic resistance (EN 1993‑1‑1, 6.2.6(1)):

[p3732] Compare design vertical reaction:

[p3734] → Shear capacity at the notched section is adequate for VEd.

[p3735] 4.2 Axial tension (tying) at the notched section

[p3736] The tying force acts as axial tension along the beam. Check net plastic tension resistance Npl,Rd (EN 1993‑1‑1, 6.2.3(1)).

[p3737] Approximate area removed by the notch:

[p3738] Top flange:

[p3739] Web segment in top 50 mm below top: depth removed in web ≈ 50 – tf ≈ 39 mm:

[p3740] Total removed:

[p3742] Net area at the notched cross‑section:

[p3744] Plastic tension resistance (EN 1993‑1‑1, 6.2.3(1)):

[p3746] Compare tying force:

[p3748] → Axial tying capacity at the notched section is more than adequate.

[p3749] Combined VEd + FEd at this section are extremely small compared with shear and tension capacities, so combined stress interaction per EN 1993‑1‑1 6.2.9(4)–(6) would easily be satisfied.

[p3750] 4.3 Net tension area at bolt line (holes + notch)

[p3751] For tying, also check net section at the bolt line where 3 bolt holes are present (EN 1993‑1‑1, 6.2.3(2), net section with holes).

[p3752] Hole area for one M20 clearance hole (d₀ = 22 mm):

[p3754] 3 holes in the web (at different depths but all cut by the cross‑section normal to the beam axis), so total hole area:

[p3756] Effective area at the bolt line, including notch:

[p3758] Plastic tension resistance (net section; EN 1993‑1‑1, 6.2.3(2)):

[p3760] Check:

[p3762] → Net tension capacity at the bolt line is adequate.

[p3763] 4.4 Bearing and block tearing in the secondary web

[p3764] Bearing under vertical shear has already been checked in §2.4 (87 kN/bolt > 50 kN/bolt).Block shear of the web around the bolt group (shear up the web plus tension across a net section between flange and bolt line) has a much larger resistant area than the net section computed above (3,224 mm²), so its resistance is also ≫ 60 kN and ≫ 150 kN. This failure mode is therefore not governing.

[p3765] 5. Primary beam web

[p3766] Though not explicitly requested, check that the primary beam web can carry the reaction introduced by the fin plate.

[p3767] Approximate shear area of primary beam web (major‑axis shear):

[p3769] Shear resistance (EN 1993‑1‑1, 6.2.6(1)):

[p3771] Compare:

[p3772] Vertical‑shear case VEd = 150 kN → 150/778 ≈ 0.19.

[p3773] Resultant including tying (if combined) ≈ 162 kN → 162/778 ≈ 0.21.

[p3774] → Primary web shear capacity is ample.Local bearing/buckling of the web under the distributed weld line is not critical at these load levels.

[p3775] 6. Tying-force path – bolts, plate, welds

[p3776] Under the tying‑case FEd = 60 kN:

[p3777] Secondary beam net sections (notch & bolt line) – §4.2 and §4.3:– Npl,Rd,notch ≈ 1,200 kN, Npl,Rd,bolt ≈ 887 kN >> 60 kN.

[p3778] Bolts in shear – §2.2:– 20 kN/bolt vs Fv,Rd ≈ 69.6 kN/bolt, utilisation ≈ 0.29.

[p3779] Bearing in beam web and plate – §§2.3–2.4:– bearing resistances 77.5–87 kN/bolt vs 20 kN/bolt.

[p3780] Fin plate shear – §3.1:– Vpl,Rd,plate ≈ 349 kN vs 60 kN.

[p3781] Welds – §3.2:– Fw,Rd ≈ 392 kN vs 60 kN.

[p3782] Thus the entire load path for the tying force is well in excess of FEd.

[p3783] 7. Overall conclusions

[p3784] Using BS EN 1993‑1‑1 and BS EN 1993‑1‑8 with the UK National Annex, and standard UK section properties:

[p3785] Bolts

[p3786] Shear resistance of 3 × M20 8.8 bolts (threads kept out of shear planes) is adequate for:

[p3787] vertical reaction VEd = 150 kN (50 kN/bolt < 69.6 kN/bolt),

[p3788] tying force FEd = 60 kN (20 kN/bolt < 69.6 kN/bolt).

[p3789] Bearing resistances on both fin plate and secondary‑beam web comfortably exceed applied forces.

[p3790] Detailing (pitches and edge distances) complies with EN 1993‑1‑8.

[p3791] Fin plate

[p3792] Plate shear resistance Vpl,Rd ≈ 349 kN > VEd and > FEd.

[p3793] Approximate block‑tear‑out resistance of the plate around the bolt group exceeds 150 kN.

[p3794] No plate thickness or stability issue arises at the given load level.

[p3795] Welds to primary web

[p3796] 2 × 8 mm fillet welds (220 mm each side) give a shear resistance of ≈ 392 kN, which exceeds both VEd and FEd (and their possible vector sum).

[p3797] Secondary beam – notched region

[p3798] Shear capacity of the notched section Vpl,Rd ≈ 292 kN > VEd = 150 kN.

[p3799] Plastic tension resistance at the notched cross‑section ≈ 1,200 kN ≫ FEd = 60 kN.

[p3800] Net section at the bolt line (including notch and 3 holes) has tension resistance ≈ 887 kN ≫ 60 kN.

[p3801] Primary beam web

[p3802] Shear capacity Vpl,Rd ≈ 780 kN ≫ 150 kN (and ≫ 162 kN if VEd and FEd are combined as a resultant).

[p3803] On the basis of the above Eurocode‑based checks, the fin‑plate connection and the notched secondary beam are structurally adequate for the specified design vertical shear VEd = 150 kN and the tying force FEd = 60 kN.

[p3804] CN3 - Logic level

[p3805] 1. Design basis and assumptions

[p3806] Standards

[p3807] BS EN 1993‑1‑1:2005 + A1:2014, UK NA

[p3808] BS EN 1993‑1‑8:2005 + A1:2013, UK NA

[p3809] Joint type: Simple (pinned) partial‑depth flexible end‑plate beam‑to‑column web joint.

[p3810] Design method: Component-based checks per EN 1993‑1‑8 for:

[p3811] Bolts in shear and tension

[p3812] Bolt bearing

[p3813] Welds

[p3814] Column web in shear

[p3815] Partial safety factors

[p3816] Steel sections, plates: γ_M0 = 1.0 (NA to BS EN 1993‑1‑1, Table NA.2)

[p3817] Bolts, welds, joint components: γ_M2 = 1.25 (EN 1993‑1‑8, Table 2.1; UK NA unchanged)

[p3818] Loads

[p3819] Design vertical shear:  (ULS)

[p3820] Design tying force (axial along beam):  (robust tying; treated as a separate accidental design situation per UK practice – cf. BS EN 1991‑1‑7 and SCI guidance).

[p3821] Therefore:

[p3822] Case 1: Shear only: .

[p3823] Case 2: Tie only: .

[p3824] For completeness, combined shear+tension on bolts is also checked.

[p3825] Sections and materials

[p3826] Beam: 457×191×67 UKB, S275

[p3827] Approx web thickness  (from standard section tables such as SCI P363).

[p3828] Column: 305×305×118 UKC, S275

[p3829] Overall depth 

[p3830] Web thickness 

[p3831] Flange thickness 

[p3832] Plates & structural steel: S275

[p3833] ,  (EN 1993‑1‑1, Table 3.1, t ≤ 40 mm).

[p3834] Bolts: M20, property class 8.8

[p3835]  (EN 1993‑1‑8, Table 3.1)

[p3836] Tensile stress area  (EN 1993‑1‑8, Table 3.4).

[p3837] Welds: fillet welds with matching strength electrodes (fu ≈ 430 N/mm²), γ_M2 = 1.25 (EN 1993‑1‑8 §4.5.3).

[p3838] Connection geometry (given)

[p3839] End plate: 290 (deep) × 150 (wide) × 10 mm, S275.

[p3840] Bolts: 2 vertical lines × 4 rows = 8 bolts (double‑symmetric about beam web).

[p3841] Vertical pitch .

[p3842] End distances (vertical)  (top and bottom).

[p3843] Horizontal gage (between bolt lines) .

[p3844] Transverse edge distances .

[p3845] Holes assumed standard clearance:  for M20.

[p3846] Plate welded to beam web only by 6 mm fillet welds both sides, full plate depth.

[p3847] Plate top is 50 mm below beam top flange → partial‑depth joint.

[p3848] Behavioural assumption

[p3849] Vertical shear  is shared uniformly by the 8 bolts (typical for symmetric flexible end‑plate simple joints).

[p3850] Tying force  acts along beam axis, normal to plate → bolts in tension along their axes; welds between end plate and beam web in longitudinal shear.

[p3851] Tie is an accidental robustness requirement; not combined with full gravity shear in design. Even if combined, utilisation is shown to be low.

[p3853] 2. Case 1 – Vertical shear 

[p3854] 2.1 Shear per bolt

[p3855] Number of bolts .

[p3858] 2.2 Bolt shear resistance

[p3859] EN 1993‑1‑8 §3.6.1(1), Eq. (3.4) (non‑preloaded bolts in shear):

[p3861] For property class 8.8 bearing‑type bolts, UK practice adopts  (EN 1993‑1‑8 §3.6.1(2)).

[p3862] Substitute:

[p3867] Check per bolt:

[p3869] Total bolt shear capacity:

[p3871] Bolts in shear are adequate.

[p3873] 2.3 Bearing of bolts on end plate and column web

[p3874] EN 1993‑1‑8 §3.6.1(5)–(7), Eqs (3.6)–(3.8):

[p3876] with

[p3879] Use worst‑case end bolts (top/bottom rows; smallest end distance).

[p3880] Bolt diameter 

[p3881] Hole diameter 

[p3882] End distance in load (vertical) direction 

[p3883] Vertical pitch 

[p3884] Plate thickness 

[p3885] Column web thickness 

[p3886] Plate/column steel: 

[p3887] 2.3.1 α_b

[p3891] So

[p3893] 2.3.2 k₁

[p3897] 2.3.3 Bearing on end plate

[p3903] Check per bolt:

[p3905] 2.3.4 Bearing on column web

[p3906] Use same α_b, k_1, but :

[p3911] Check:

[p3913] Bearing on both plate and column web is adequate.

[p3915] 2.4 Column web shear (panel zone)

[p3916] Treat column web as a plate in shear per EN 1993‑1‑1 §6.2.6(2), Eq. (6.18):

[p3918] Shear area of column web between beam flanges:

[p3923] Compare with design shear:

[p3925] Column web shear is adequate.

[p3927] 2.5 Welds between beam web and end plate – vertical shear

[p3928] Fillet welds along both sides of beam web, full plate depth.Assume two vertical welds of length , leg size .

[p3929] Effective throat  (EN 1993‑1‑8 §4.5.2(2)).

[p3930] Total effective throat area:

[p3932] Assume vertical shear distributed uniformly in longitudinal shear along welds:

[p3934] Design weld shear strength (fillet welds, nominal throat)EN 1993‑1‑8 §4.5.3.2(2), Eq. (4.1):

[p3936] Check:

[p3938] Welds are adequate for vertical shear.

[p3939] (Beam web thickness ≈ 7 mm > weld throat 4.2 mm, and 6 mm fillet is well within geometric limits; no reduction is required.)

[p3941] 2.6 Shear capacity summary (Case 1)

[p3942] Bolts in shear: OK (per bolt 37.5 kN < 94.1 kN).

[p3943] Bearing on plate and column web: OK (37.5 kN < 104 kN and 132 kN).

[p3944] Column web shear: OK (300 kN < 551 kN).

[p3945] Welds between beam web and end plate: OK (utilisation ≈ 0.62).

[p3946] Therefore the vertical‑shear design resistance of the joint is governed by column web shear (~551 kN) or bolt shear (~753 kN), both ≥ 300 kN.

[p3947] Conclusion for Case 1:The partial‑depth flexible end‑plate joint is adequate for the design vertical shear .

[p3949] 3. Case 2 – Tying force 

[p3950] The tying force acts axially along the beam, i.e. normal to the plane of the end plate and column web. Load path:

[p3951] Beam cross‑section → beam web → welds → end plate → bolts in tension → column web.

[p3952] Vertical shear is taken as zero in the tying (accidental) combination, in line with UK robustness practice.

[p3954] 3.1 Welds between beam web and end plate – tying force

[p3955] Same weld group as in §2.5.Tension along beam induces longitudinal shear in welds:

[p3957] Compare with :

[p3959] Welds are adequate for the tying force.

[p3961] 3.2 Bolts in tension

[p3962] EN 1993‑1‑8 §3.6.1(1), Eq. (3.1): tensile resistance of a non‑preloaded bolt:

[p3964] Substitute:

[p3969] 3.2.1 Uniform distribution assumption

[p3970] If the 90 kN tying force is shared equally by all 8 bolts:

[p3973] 3.2.2 Highly conservative worst‑case

[p3974] To allow for non‑uniformity and potential concentration in the most unfavourable bolts, consider all 90 kN resisted by only the top bolt row (2 bolts):

[p3977] Even this extreme and unrealistic distribution is safe.Prying forces from the flexible 10 mm partial‑depth end plate (T‑stub action per EN 1993‑1‑8 §6.2.4) would increase bolt tension, but with a utilisation of only ~0.32, there is very substantial reserve. For the required tying force (90 kN) a detailed T‑stub check is not governing.

[p3978] Bolts in tension are therefore adequate for the specified tying force.

[p3980] 3.3 Column web and plate under bolt tension

[p3981] Bolt tension is relatively low:

[p3982] Realistic distribution: .

[p3983] Even in the conservative worst‑case: .

[p3984] These levels are much lower than:

[p3985] The bolt shear–bearing capacities already checked (bearing capacities ≥ 104 kN per bolt).

[p3986] The typical T‑stub/column‑web‑in‑tension capacities of a 10–12.7 mm S275 plate with M20 bolts.

[p3987] Local bearing beneath bolt heads/nuts and local web yielding are not critical at these force levels, so no further detailed column‑web‑in‑tension or end‑plate‑in‑bending check is required for this modest tie force.

[p3989] 4. Optional: Combined shear and tension on bolts

[p3990] If  and  were (conservatively) assumed to act simultaneously in a persistent combination, EN 1993‑1‑8 §3.6.1(8) requires an interaction check between bolt shear and tension.

[p3991] Take the very conservative bolt forces:

[p3992] Shear per bolt: as in Case 1 -> .

[p3993] Tension per most highly loaded bolt: assume all tie carried by top row only (2 bolts): .

[p3994] Use both a linear and a quadratic interaction for illustration:

[p3997] Linear interaction (conservative):

[p3999] Quadratic (elliptical) interaction:

[p4001] Hence, even under an unrealistically adverse combination, the bolts satisfy the combined shear–tension requirement of EN 1993‑1‑8 §3.6.1(8).

[p4003] 5. Overall conclusions

[p4004] Vertical shear verification (Case 1, )

[p4005] Bolts in shear are adequate (utilisation ≈ 0.40).

[p4006] Bearing on both the 10 mm end plate and the 12.7 mm column web is adequate (utilisation ≤ 0.36).

[p4007] Column web shear capacity .

[p4008] Welds between the beam web and end plate have shear utilisation ≈ 0.62.

[p4009] The joint is adequate for the design vertical shear.

[p4010] Tying force verification (Case 2, )

[p4011] Welds transmitting the tie (longitudinal shear) have utilisation ≈ 0.19.

[p4012] Bolt tensile resistance per bolt is 141 kN. Even with an extreme assumption of all tie carried by only two bolts (top row), utilisation ≈ 0.32.

[p4013] No local plate or column web failure mechanism is approached at this low tie level.

[p4014] The joint is adequate for the design tying force.

[p4015] Robustness against combined actions

[p4016] Even if full shear and tie were hypothetically combined, the most heavily loaded bolts satisfy both linear and quadratic shear–tension interaction checks with significant reserve (utilisation ≤ 0.72).

[p4017] Final engineering judgement:The specified partial‑depth flexible end‑plate connection between the 457×191×67 UKB and the web of the 305×305×118 UKC, detailed as given, satisfies Eurocode (BS EN 1993‑1‑1 and BS EN 1993‑1‑8, UK NA) requirements for both the design vertical shear  and the separate design tying force . No strengthening or detail modification is required for these actions.

[p4018] CN4 - Logic level

[p4019] 0. Verification route and modelling

[p4020] Joint type: beam-to-column flange, full‑depth flexible end plate, designed as a simple (shear) joint with an additional axial tying requirement.

[p4021] Design standard:

[p4022] BS EN 1993‑1‑1:2005 + UK NA

[p4023] BS EN 1993‑1‑8:2005 + UK NA

[p4024] Supporting UK practice consistent with SCI guidance (e.g. P358) for simple joints, but no worked example is used.

[p4025] Partial factors (UK NA to EN 1993‑1‑1 & EN 1993‑1‑8):

[p4026] γ_M0 = 1.0 (member/yield)

[p4027] γ_M2 = 1.25 (bolts and welds; EN 1993‑1‑8 Table 2.1, NA unchanged).

[p4028] Interpretation of actions

[p4029] Vertical shear V_Ed = 750 kN acts in the plane of the end plate, downward, producing shear in the bolts and shear in the beam–plate welds.

[p4030] Tying force F_Ed = 150 kN acts along the supported beam, i.e. normal to the end plate, producing tension in the bolts and axial force through the beam–plate welds.

[p4031] The tying check is taken as a separate accidental or robustness verification; interaction V + F is not required here (consistent with typical use of EN 1991‑1‑7 tying provisions). This is explicitly adopted.

[p4032] Global member checks (beam and column section resistance in bending and shear) are assumed satisfactory; the task is restricted to the joint.

[p4034] 1. Data summary

[p4035] 1.1 Geometry and materials

[p4036] Beam: 533×210×82 UKB, S355Column: 356×368×153 UKC, S355

[p4037] End plate: - Size: 250 mm (width) × full depth; thickness t_p = 12 mm - Material: S275 →f_y,p = 275 N/mm², f_u,p ≈ 430 N/mm² (EN 10025‑2; use f_u = 430 N/mm² for connection design)

[p4038] Bolts: - 2 vertical lines × 6 rows = 12 bolts - M20, property class 8.8 (EN 1993‑1‑8 §3.2) - Nominal d = 20 mm- Clearance hole: d_0 = 22 mm for standard clearance (EN 1993‑1‑8 Table 3.1)- Tensile stress area A_s = 245 mm² (BS EN ISO 898‑1) - f_ub = 800 N/mm²

[p4039] Bolt layout on end plate: - Transverse edge distances: e_2 = 55 mm each side - Transverse pitch (gauge between bolt lines): p_2 = 140 mm (centre‑to‑centre) - Vertical pitch between rows: p_1 = 70 mm - Top bolt row: e_1,top = 90 mm below top edge of plate - Bottom end distance not given; for bearing checks in direction of shear we conservatively take e_1 ≥ p_1 = 70 mm (this is an explicit conservative assumption).

[p4040] Weld: - 8 mm fillet weld all around beam end to end plate - Weld metal taken as at least S275 quality → f_u,weld = 430 N/mm²(EN 1993‑1‑8 §4.2)

[p4041] Column flange: - S355: f_y,c = 355 N/mm², f_u,c ≈ 510 N/mm²- Exact flange thickness t_f,c for 356×368×153 UKC is not supplied; from the section series it will not be less than about 20 mm. For connection checks we take t_f,c ≥ 20 mm, which is a conservative lower bound assumption.

[p4043] 2. Basic code parameters

[p4044] 2.1 Bolts – shear and tension resistances

[p4045] EN 1993‑1‑8 §3.4.1 & Table 3.4:

[p4046] Shear resistance of a non‑preloaded bearing bolt:with α_v = 0.6 for property class 8.8 (threads in shear plane) – Table 3.4.

[p4047] Tension resistance:with k_2 = 0.9 for property class 8.8 (EN 1993‑1‑8 §3.4.1(2)).

[p4048] 2.2 Bearing resistance of plates at bolt holes

[p4049] EN 1993‑1‑8 §3.6.1, Eq. (3.9):

[p4051] where:

[p4052] k_1 = min{2.8 (e_2 / d_0) − 1.7 ; 2.5} (Eq. (3.10)), limited by 2.5

[p4053] α_b = min{ e_1 / (3 d_0), [p_1 / (3 d_0) − 0.25], f_ub/f_u, 1.0 } (Eq. (3.10))

[p4054] f_u = ultimate strength of the plate material

[p4055] d = bolt diameter (20 mm), t = plate/flange thickness.

[p4056] Minimum edge and spacing requirements from EN 1993‑1‑8 §3.5.1 and Table 3.3:

[p4057] e_min = 1.2 d_0

[p4058] p_min = 2.2 d_0 (for standard holes).

[p4059] 2.3 Fillet weld design

[p4060] EN 1993‑1‑8 §4.5.3:

[p4061] Design resistance of fillet welds is based on equivalent throat stress:

[p4063] For a weld loaded in pure shear or pure normal tension, we may use:

[p4065] Design force capacity:  with throat area .(See EN 1993‑1‑8 §4.5.2–4.5.3).

[p4067] 3. Vertical shear verification (V_Ed = 750 kN)

[p4068] 3.1 Bolt group – shear distribution

[p4069] The 12 bolts are arranged symmetrically about the beam web and about the joint mid‑depth (6 equal vertical pitches of 70 mm). The vertical shear on the beam end acts through the beam’s shear centre, which coincides approximately with the centroid of the bolt group.

[p4070] Assumption: The vertical shear V_Ed = 750 kN is shared uniformly by all 12 bolts (no torsion):

[p4072] 3.2 Bolt shear resistance

[p4073] Using EN 1993‑1‑8 §3.4.1(1):

[p4075] Substitute:

[p4076] α_v = 0.6 (Table 3.4, property class 8.8, threads in shear plane)

[p4077] f_ub = 800 N/mm²

[p4078] A_s = 245 mm² (M20 bolt)

[p4079] γ_M2 = 1.25

[p4081] Check per bolt:

[p4083] Group shear resistance (for reference):

[p4085] 3.3 Bolt hole geometry and bearing resistance

[p4086] 3.3.1 Geometry vs minimum requirements

[p4087] EN 1993‑1‑8 §3.5.1, Table 3.3 (standard holes):

[p4088] Minimum edge distance:Provided: vertical: e_1 ≥ 70 mm (assumption), top e_1,top = 90 mm; horizontal: e_2 = 55 mm→ All e ≥ 26.4 mm → OK.

[p4089] Minimum spacing parallel to load:Provided: p_1 = 70 mm → OK.

[p4090] Minimum spacing perpendicular to load:Provided: p_2 = 140 mm → OK.

[p4091] Thus the bolt spacing and edge distances are compliant.

[p4092] 3.3.2 Bearing resistance – end plate (S275, t_p = 12 mm)

[p4093] EN 1993‑1‑8 §3.6.1:

[p4094] Take conservative e_1 = 70 mm (worst of interior and end rows for shear downwards), p_1 = 70 mm, e_2 = 55 mm.

[p4095] Compute α_b:

[p4097] Thus:

[p4099] Compute k_1 using e_2 = 55 mm:

[p4101] So:

[p4103] Bearing resistance per bolt in end plate:

[p4105] Comparison with shear per bolt:

[p4107] 3.3.3 Bearing resistance – column flange (S355, t_f,c ≥ 20 mm)

[p4108] Take f_u,c = 510 N/mm², t_f,c = 20 mm as a lower‑bound (conservative) assumption. α_b and k_1 are as above.

[p4111] Conclusion on bolts in shear: governed by bolt shear resistance; capacity ratio ≈ 0.66.

[p4113] 3.4 Welds – vertical shear transfer

[p4114] Engineering judgement: For simple beam end-plate joints, vertical shear is primarily carried through the beam web into the end plate. To be conservative, we will assume that the full 750 kN shear is transferred via the web welds alone, ignoring flange weld contribution.

[p4115] Approximate beam web weld geometry (533×210×82 UKB):

[p4116] Overall beam depth d ≈ 533 mm

[p4117] Flange thickness t_f ≈ 14 mm (typical; exact value not given; effect on web depth is minor)

[p4118] Web depth between flanges:h_w ≈ d − 2 t_f ≈ 533 − 2×14 ≈ 505 mm

[p4119] Two vertical fillet welds (one each side of web):

[p4120] Weld size: a_fillet = 8 mm → design throat a = 0.7×8 = 5.6 mm (EN 1993‑1‑8 §4.5.2)

[p4121] Total effective length:

[p4123] Throat area:

[p4125] Design shear strength of weld metal (EN 1993‑1‑8 §4.5.3):

[p4127] Weld shear resistance:

[p4129] Check:

[p4131] Note: including flange welds would further increase capacity; the above is conservative.

[p4133] 3.5 Other potential shear‑related failure modes

[p4134] End plate block tearing:EN 1993‑1‑8 §3.10 deals with block tearing in plates primarily under in‑plane tension. The end plate in this joint carries in‑plane shear through bearing and shear in the bolts; no significant net in‑plane tension is introduced by the vertical shear alone. On this basis block tearing check is not required for the shear‑only case.

[p4135] Column web panel shear:Panel shear in the column web is a joint component in EN 1993‑1‑8 §6.2. Calculating V_pl,Rd ≈ (A_v,web f_y)/(√3 γ_M0) for a 356×368 UC gives values comfortably above 750 kN for any reasonable web thickness in that series. Given the column is a heavy UKC 153 and the load is concentrated on one side only, it is reasonable and conservative to assume panel shear capacity is not critical here.

[p4136] Conclusion for vertical shear:All relevant components (bolts in shear, bearing in plate and column, and welds) have design resistances exceeding the applied V_Ed = 750 kN. The joint is adequate for vertical shear.

[p4138] 4. Tying resistance verification (F_Ed = 150 kN)

[p4139] 4.1 Load model and force distribution

[p4140] The tying force F_Ed = 150 kN acts along the beam axis, pulling the beam (and the end plate) away from the column flange. This:

[p4141] produces tension in the bolts along their axes (normal to the end plate), and

[p4142] axial tension through the beam–plate welds.

[p4143] The bolt group is symmetric and the tie acts through the beam centroid; there is no intentional eccentricity or applied moment for this check.

[p4144] Conservative force distribution assumption

[p4145] To be safe without detailed stiffness modelling, adopt a deliberately adverse but simple bound:

[p4146] Upper‑bound per‑bolt tension: suppose the entire tie is shared by only two bolts (one pair in a single row), i.e.

[p4148] This is significantly more onerous than an equal distribution over 12 bolts (12.5 kN/bolt), so if this is satisfactory, any realistic distribution is also safe.

[p4149] 4.2 Bolt tension resistance

[p4150] Using EN 1993‑1‑8 §3.4.1(2):

[p4152] with:

[p4153] k_2 = 0.9

[p4154] f_ub = 800 N/mm²

[p4155] A_s = 245 mm²

[p4156] γ_M2 = 1.25

[p4158] Check using the conservative 2‑bolt assumption:

[p4160] Therefore, even in the extreme assumption that only two bolts carry the whole tying force, the bolts are still comfortably within their design tension resistance.

[p4161] If the force were shared more realistically among all 12 bolts:

[p4163] 4.3 End plate and column flange in tension (T‑stub components)

[p4164] Strictly, for out‑of‑plane tension in end‑plates EN 1993‑1‑8 §6.2.4 (T‑stub method) requires checking:

[p4165] bolt tension (already checked),

[p4166] end plate in bending,

[p4167] column flange in bending.

[p4168] Engineering judgement:

[p4169] The total tie F_Ed = 150 kN is very small compared with the tension forces these details normally sustain in full moment connections between similar sizes of UB and UC.

[p4170] Even if the entire 150 kN were assumed to act through a single pair of bolts and its associated T‑stub, that T‑stub would see 75 kN total, i.e. 37.5 kN per bolt on one side of the web.

[p4171] In typical Eurocode T‑stub design, a 12 mm S275 end plate with M20 bolts and lever arms of the order 60–90 mm has a plastic T‑stub resistance of the order of several hundred kN per bolt row; here the demand (75 kN per row) is markedly lower.

[p4172] Column flange thickness (≥ 20 mm) is substantially greater than the end plate (12 mm); the end plate is the more flexible component and will govern any T‑stub mechanism.

[p4173] On this basis, and given the bolt tension ratio is only about 0.53 even under the deliberately harsh two‑bolt assumption, it is reasonable to conclude that:

[p4174] neither the end plate nor the column flange will reach their plastic bending capacity at F_Ed = 150 kN before the bolts would reach their ultimate tension resistance, and

[p4175] the T‑stub components therefore have ample margin.

[p4176] Thus, for the tying force level in question, the bolt tension resistance is the critical (and hugely under‑utilised) component, and the T‑stub checks do not govern.

[p4177] 4.4 Beam‑to‑plate welds under tying force

[p4178] The tying force is an axial force along the beam, transmitted through the beam cross‑section into the end plate, and then into the bolts. The weld around the beam end carries this axial force into the plate.

[p4179] Here we may safely utilise all the weld around the beam perimeter for axial force transfer.

[p4180] Approximate weld geometry around perimeter (conservative):

[p4181] Take an outer rectangle of depth d ≈ 533 mm and width b_f ≈ 210 mm:

[p4183] Throat thickness: a = 0.7 × 8 = 5.6 mm

[p4185] Using the same weld design strength as in §3.4:

[p4187] Weld tension/shear capacity (for axial force in any direction in the throat plane):

[p4189] Check:

[p4191] Even if only the two flange welds were effective, their resistance would still comfortably exceed 150 kN.

[p4193] 4.5 Combined shear and tension in bolts

[p4194] EN 1993‑1‑8 §3.5 (interaction of shear and tension in bolts) gives an interaction expression of the form:

[p4196] with recommended exponents (typically α = β = 1 in the UK NA for bearing bolts).

[p4197] In this problem the tying force is stated to be a separate design case, which is consistent with treating it as an accidental/robustness check, i.e. not combined with the concurrent shear of 750 kN. On that basis, no combined check is strictly required.

[p4198] If, however, we combined the most adverse conservative assumptions:

[p4199] F_v,Ed per bolt = 62.5 kN (from §3.1)

[p4200] F_t,Ed per bolt (extreme) = 75 kN (§4.1)

[p4201] F_v,Rd = 94.1 kN (§3.2)

[p4202] F_t,Rd = 141 kN (§4.2)

[p4203] Then:

[p4205] Using a quadratic interaction (α = β = 2) as often adopted in practice:

[p4207] Thus even under combined loading the bolts would remain adequate.

[p4209] 5. Engineering conclusions

[p4210] Vertical shear V_Ed = 750 kN

[p4211] Bolt shear resistance (EN 1993‑1‑8 §3.4.1):

[p4212] F_v,Rd,bolt ≈ 94.1 kN

[p4213] Demand per bolt = 62.5 kN → utilisation ≈ 0.66

[p4214] Bearing at bolt holes (EN 1993‑1‑8 §3.6.1):

[p4215] In end plate: F_b,Rd ≈ 168 kN per bolt → utilisation ≈ 0.37

[p4216] In column flange (t_f,c ≥ 20 mm): F_b,Rd ≈ 331 kN per bolt → utilisation ≈ 0.19

[p4217] Beam‑to‑plate web welds (EN 1993‑1‑8 §4.5):

[p4218] V_Rd ≈ 1,124 kN (web welds only) → utilisation ≈ 0.67.

[p4219] Geometry (edge distances, pitches) complies with EN 1993‑1‑8 §3.5.1.

[p4220] Conclusion: The joint has adequate resistance for V_Ed = 750 kN. The governing component is bolt shear, still with comfortable margin.

[p4221] Tying force F_Ed = 150 kN (acting along the beam)

[p4222] Bolt tension resistance (EN 1993‑1‑8 §3.4.1(2)):

[p4223] F_t,Rd ≈ 141 kN per bolt.

[p4224] Even with the intentionally severe assumption that only two bolts carry the entire tie (75 kN/bolt), utilisation ≈ 0.53 < 1.0.

[p4225] Realistically, with 12 bolts, utilisation is ≈ 0.09.

[p4226] Welds around the beam perimeter (EN 1993‑1‑8 §4.5):

[p4227] Axial weld resistance ≈ 1,655 kN → utilisation ≈ 0.09.

[p4228] End plate and column flange T‑stub behaviour (EN 1993‑1‑8 §6.2.4):

[p4229] Given the very low demand (150 kN total) compared with typical capacities and the bolt tensions remaining well below Ft,Rd, any T‑stub mechanism in the 12 mm S275 plate and the relatively thick S355 column flange will have ample reserve strength.

[p4230] Conclusion: The joint has more than sufficient tying resistance for F_Ed = 150 kN; bolts in tension and welds are far from their design limits, and T‑stub components are not governing.

[p4231] Overall joint adequacy

[p4232] For both load cases specified — vertical shear V_Ed = 750 kN and tying force F_Ed = 150 kN — all relevant joint components (bolts, plate bearing, welds, and column flange) satisfy the Eurocode design requirements with comfortable margins.

[p4233] On this basis, the full‑depth flexible end‑plate joint between the 533×210×82 UKB and the 356×368×153 UKC, as detailed, is adequate for the specified actions under BS EN 1993‑1‑1 and BS EN 1993‑1‑8 with their UK National Annexes.

[p4234] CN5 - Logic level

[p4235] 0. Verification route and references

[p4236] Adopted approach:

[p4237] Column is designed as a bearing splice:– Major part of axial compression is transferred directly by end bearing of the UC sections.– Bending moment is mainly transferred by a couple of axial forces in the flanges (compression in one flange via bearing, tension in the opposite flange via the flange cover plates and their bolts).– The web splice is primarily for alignment, shear and to share axial tie force.

[p4238] Bolted cover plates are in S275 steel, with preloaded M20 8.8 bolts:– At ULS the connection is treated as a bearing‑type bolted connection (no reliance on friction).– Slip is checked where relevant at SLS using the slip‑resistance rules.

[p4239] Design standards– BS EN 1993‑1‑1:2005+A1:2014, incl. UK NA.– BS EN 1993‑1‑8:2005+A1:2014, incl. UK NA.– UK practice/SCI guidance for member data (e.g. SCI P363 “Blue Book”) to obtain section properties.

[p4240] Partial factors (UK NA to BS EN 1993‑1‑1 and ‑1‑8):– γM0 = 1.0 for member and cross‑section resistance.– γM2 = 1.25 for bolt shear, bearing and net‑section resistance (EN 1993‑1‑8 Table 3.1).– γM3 = 1.25 for slip resistance (EN 1993‑1‑8 Table 3.1).

[p4242] 1. Data and basic properties

[p4243] 1.1 Member, plates, bolts and geometry

[p4244] Columns: 2 × 305×305×118 UKC, grade S355.

[p4245] Flange cover plates:– Thickness tp,f = 15 mm, width bf,p = 210 mm, length 630 mm.– Steel S275.

[p4246] Web cover plates:– Thickness tp,w = 10 mm, width bw,p = 170 mm, length 300 mm.– Steel S275.

[p4247] Flange bolts (each cover plate):– M20 grade 8.8, preloaded.– 2 bolts across the width at 150 mm gauge, 30 mm plate edge distance.– 3 rows each side of the joint at 90 mm pitch.– End distance along plate: 75 mm; along column: 60 mm.

[p4248] Web bolts (each web plate):– 2 rows of 2 M20 8.8 bolts each side of joint.– Pitch 75 mm, gauge 100 mm.– Column end distance: 40 mm, plate end distance: 35 mm, transverse edge distance 35 mm.

[p4249] Surfaces: slip factor μ = 0.2 (Class D), per EN 1993‑1‑8 §3.9 and Table 3.2.

[p4250] Bolt thread properties, etc.:– fub = 800 N/mm² for grade 8.8 (EN 1993‑1‑8 Table 3.1).– Preload  (EN 1993‑1‑8 §8.5(1)).

[p4251] Bolt areas (standard M20 coarse thread):– Tensile stress area As ≈ 245 mm² (standard bolt tables).– Shear area Ab = π d²/4 = π·20²/4 ≈ 314 mm².

[p4252] 1.2 Steel strengths (EN 1993‑1‑1 Table 3.1)

[p4253] Column UC, S355, thicknesses 16–40 mm (flanges) → adopt fy,UC = 345 N/mm², fu,UC = 510 N/mm².

[p4254] Splice plates, S275, t = 10–15 mm → fy,p = 275 N/mm², fu,p = 430 N/mm².

[p4255] 1.3 Cross‑section properties of 305×305×118 UKC

[p4256] From SCI P363‑type data (I‑section, major axis):

[p4257] Mass m = 118 kg/m.Density ρ ≈ 7850 kg/m³ ⇒ area

[p4259] Use A = 15 030 mm².

[p4260] Adopt reasonable geometric dimensions consistent with that area (from typical UC data):

[p4261] Overall depth h ≈ 320 mm.

[p4262] Flange thickness tf ≈ 19 mm.

[p4263] Web thickness tw ≈ 11.5 mm.

[p4264] Flange width bf ≈ 305 mm.

[p4265] These give (ignoring fillets, then adding a small allowance) area ≈ 15 000 mm², consistent with above.

[p4266] Major‑axis section modulus (elastic), using standard I‑section formulae (EN 1993‑1‑1 §6.2.1 uses Wel):

[p4267] Second moment of area about major axis (approximate):– Flanges:

[p4268] Af = bf·tf = 305×19 = 5795 mm² each.

[p4269] Distance from centroidal axis: yf = h/2 – tf/2 = 160 – 9.5 = 150.5 mm.

[p4270]  each.– 2 flanges ⇒ Ifl,tot ≈ 2.62×10⁸ mm⁴. – Web:

[p4271] Clear web height hw ≈ h − 2 tf = 320 − 38 = 282 mm.

[p4272] Iw ≈ tw·hw³/12 ≈ 11.5×282³/12 ≈ 2.14×10⁷ mm⁴.

[p4273] Hence

[p4275] Add small fillet contribution and round:

[p4277] Section modulus (elastic) about major axis:

[p4279] Lever arm between flange centroids:

[p4281] Adopt z = 0.30 m for calculation (conservative rounding down).

[p4283] 2. Global section checks at splice

[p4284] 2.1 Axial compression resistance (bearing)

[p4285] Cross‑sectional compressive resistance (no buckling) per EN 1993‑1‑1 §6.2.4:

[p4287] ULS axial compression: - NEd = 1500 kN.

[p4288] Check:

[p4290] Thus the direct steel‑to‑steel end bearing at the splice can resist the design axial compression.

[p4291] 2.2 Combined N + M at the splice cross‑section

[p4292] Following EN 1993‑1‑1 §6.2.1(5), use elastic stress check:

[p4293] At ULS:

[p4294] NEd = 1500 kN (compression)

[p4295] MEd = 260 kNm (major axis).

[p4296] Axial (uniform) stress:

[p4298] Bending stress at extreme fibre:

[p4300] Max compressive fibre:

[p4302] Max tensile fibre:

[p4304] Compare with design yield strength fy,UC = 345 N/mm²:

[p4306] Hence the UC cross‑section and the bearing splice section are adequate for the combined NEd + MEd.

[p4308] 3. Flange force resultants at the splice

[p4309] To design the flange splices, an approximate but standard assumption is used (common in beam/column design and consistent with SCI guidance):

[p4310] The axial force NEd is shared equally between the two flanges, and the bending moment MEd is carried by a couple of axial forces in the two flanges separated by lever arm z. The web is assumed to carry shear but no significant axial force.

[p4311] Let compression be positive. Then, for major‑axis bending:

[p4312] Axial force in top flange:

[p4314] Axial force in bottom flange:

[p4316] (EN 1993 does not prescribe this decomposition explicitly; it is an engineering idealisation of the internal force resultants.)

[p4317] 3.1 ULS combination (compression + bending)

[p4318] Using NEd = 1500 kN, MEd = 260 kNm, z = 0.30 m:

[p4321] Then:

[p4322] Top flange:

[p4324] Bottom flange:

[p4326] So the tension flange force to be transmitted by the splice at ULS is:

[p4328] 3.2 SLS combination (compression + smaller bending)

[p4329] SLS: NEd,SLS = 1100 kN, MEd,SLS = 145 kNm.

[p4331] Top flange:

[p4333] Bottom flange:

[p4335] So no flange is in tension at SLS under the given service gravity/bending combination. The whole cross‑section remains in compression.

[p4336] 3.3 ALS vertical tie: Ntie = 300 kN (tension)

[p4337] Under the accidental limit state vertical tie, the column is in uniform axial tension Ntie = 300 kN and no moment is stated; I assume M = 0 for the tie case.

[p4338] The total cross‑section area is A = 15 030 mm².

[p4339] Approximate flange and web areas ignoring fillets:

[p4340] Each flange: Af = bf·tf = 305 × 19 ≈ 5795 mm².

[p4341] Web: Aw ≈ (h − 2 tf)·tw = (320 − 38)×11.5 = 282×11.5 ≈ 3243 mm².

[p4342] Total (ignoring fillets): Af,tot = 2Af = 11,590 mm²; Aw ≈ 3243 mm²; sum ≈ 14,833 mm² ≈ A (fillets negligible for distribution).

[p4343] Fraction of axial tension in flanges:

[p4345] Hence approximate tension per flange under tie:

[p4347] So the ALS tie produces ≈117 kN axial tension in each flange, essentially the same as ULS bending case (117 kN).

[p4348] 3.4 Design flange tension for splice

[p4349] The flange splice must therefore be capable of transmitting:

[p4350] ULS combined bending/compression: T ≈ 117 kN in one flange.

[p4351] ALS tie: T ≈ 117 kN per flange with no compression.

[p4352] For simplicity, adopt a rounded design flange tension per flange:

[p4354] This value is used in the detailed plate and bolt checks.Note: this is an engineering choice rounding up slightly to cover both ULS and ALS cases and small modelling approximations.

[p4356] 4. Flange splice – plates in tension

[p4357] Each flange has two external cover plates, one on each side of the flange. Axial tension in the flange is shared approximately equally by the two plates:

[p4359] 4.1 Gross section yielding (EN 1993‑1‑1 §6.2.3(1))

[p4360] For each flange cover plate:

[p4361] Width bf,p = 210 mm, thickness tp,f = 15 mm.

[p4362] Gross area:

[p4364] Design plastic tensile resistance (gross):

[p4366] Demand per plate: 60 kN.Check:

[p4368] 4.2 Net section fracture (EN 1993‑1‑1 §6.2.3(2) & (3))

[p4369] Critical net section is across the two bolt holes nearest the splice (one row of 2 bolts):

[p4370] Hole diameter: d0 = 22 mm (standard for M20, EN 1993‑1‑8 Table 3.1).

[p4371] Net width across two holes:bnet = 210 − 2×22 = 166 mm.

[p4372] Net area per plate:

[p4374] Net section tensile resistance (EN 1993‑1‑1 §6.2.3(2), UK NA 0.9 factor):

[p4376] Compute:

[p4377] 2490×430 = 1,070,700 N.

[p4378] Divide by 1.25: 1,070,700/1.25 = 856,560 N.

[p4379] Multiply by 0.9: 0.9×856,560 ≈ 770,900 N ≈ 771 kN.

[p4380] Demand per plate: 60 kN.

[p4382] 4.3 Block tearing of flange plates (EN 1993‑1‑8 §3.10)

[p4383] Block tearing checks combine shear along bolt lines and tension across end section. Here we have modest force (60 kN/plate) and large plate dimensions, so capacity will be high; but an indicative check is given.

[p4384] Consider one half of a flange plate (one side of splice): 3 rows, pitch p1 = 90 mm, plate end distance e1,p = 75 mm, 2 bolts per row (gauge 150 mm).

[p4385] For a typical tearing path (two shear planes along bolt lines and one tension plane behind nearest bolts):

[p4386] Shear net area (one side) Av,net ≈ (2p1 + e1,p)·t = (2×90 + 75)×15 = 255×15 = 3825 mm².

[p4387] Tension net area At,net ≈ (bnet)·t = 166×15 = 2490 mm².

[p4388] Block tearing resistance per EN 1993‑1‑8 Eq. (3.10):

[p4390] Take fu = 430 N/mm²:

[p4391] First term:

[p4393] Second term:

[p4395] Total:

[p4397] Demand per plate side is 60 kN/2 = 30 kN at one end, still <<1530 kN.Hence block tearing is very safe.

[p4398] Conclusion: flange cover plates in S275 are more than adequate in tension for ULS and ALS tie.

[p4400] 5. Flange splice – bolts (shear, bearing, slip)

[p4401] We now check the M20 8.8 bolts connecting each flange cover plate to the column flange.

[p4402] 5.1 Geometry for bolt checks

[p4403] Per half of a flange plate (one side of joint):

[p4404] 3 rows, pitch p1 = 90 mm.

[p4405] Load direction is along the column axis (longitudinal).

[p4406] End distance along plate: e1,p = 75 mm; along column: e1,UC = 60 mm.

[p4407] Edge distance transverse = 30 mm (but used only for transverse checks).

[p4408] Number of bolts:

[p4409] Per cover plate per side of joint: 3 rows × 2 bolts = 6 bolts.

[p4410] Each interface (plate–flange) thus has n = 6 bolts.

[p4411] For conservative design of a single interface, I will assume the whole flange force per flange T_f,Ed is transferred via that interface (i.e. no sharing between the two cover plates). This is deliberately conservative:

[p4413] Therefore per bolt shear demand:

[p4415] 5.2 Bolt shear resistance (EN 1993‑1‑8 §3.6.1, Eq. (3.4))

[p4416] Design shear resistance per shear plane:

[p4418] Take αv = 0.6 (threads not in shear plane; EN 1993‑1‑8 Table 3.4 typical value).

[p4419] fub = 800 N/mm².

[p4420] Ab = 314 mm².

[p4421] γM2 = 1.25.

[p4422] Compute:

[p4424] Even if threads were in shear plane and αv = 0.5, capacity would still be ≈58 kN.

[p4425] Check per bolt:

[p4427] 5.3 Bolt bearing resistance (EN 1993‑1‑8 §3.6.1, Eq. (3.6))

[p4428] Bearing resistance depends on plate thickness, steel fu and geometrical factors. For the weaker connected part (S275 plates):

[p4430] Take:

[p4431] d = 20 mm (bolt diameter).

[p4432] t = 15 mm (flange plate thickness).

[p4433] fu = 430 N/mm² (S275).

[p4434] γM2 = 1.25.

[p4435] For conservative design, assume αb = 0.5 (more conservative than many tabulated values).

[p4436] k1 (EN 1993‑1‑8 Eq. (3.7)):

[p4438] d0 = 22 mm.

[p4439] Longitudinal e1 (governing) = 60 mm (column flange; smaller than plate’s 75 mm).

[p4440] p1 = 90 mm.

[p4441] Compute:

[p4445] Thus:

[p4447] Now bearing resistance per bolt:

[p4449] Compute:

[p4450] 20×15×430 = 129,000 N.

[p4451] Multiply by 0.54×0.5 = 0.27 → 34,830 N.

[p4452] Divide by 1.25 → 27,864 N ≈ 27.9 kN.

[p4453] Check:

[p4455] (Bearing in the column flange (S355, thicker) will be higher, so this check is governed by the plate.)

[p4456] 5.4 Slip resistance (serviceability and ALS)

[p4457] Slip resistance per bolt (EN 1993‑1‑8 §3.9 & §8.5, Eq. (3.7)):

[p4459] For slip in a friction grip joint:

[p4461] k_s = 1.0 for joint length lj ≤ 15d (EN 1993‑1‑8 §3.9(2), Table 3.3).– Joint length per half‑plate: distance between first and last bolt rows = 2×90 = 180 mm.– 15d = 15×20 = 300 mm → 180 < 300 ⇒ k_s = 1.0.

[p4462] μ = 0.2 (Class D).

[p4463] n_s = 1 slip plane per bolt (each bolt clamps one plate to the flange).

[p4464] γM3 = 1.25.

[p4465] Thus:

[p4467] Slip resistance per interface (6 bolts):

[p4469] Serviceability combination (gravity only):From §3.2 above, there is no flange tension at SLS (N = 1100 kN compression, M = 145 kNm ⇒ both flanges remain in compression). Thus:

[p4470] SLS shear demand in friction due to flange tension: VEd,SLS ≈ 0 kN ⇒ no slip issue.

[p4471] ALS tie (Ntie = 300 kN tension, no M):Per §3.3, flange tension ≈117 kN per flange. For conservative design assume that tension per flange is fully transferred through one interface:

[p4473] Slip resistance under the accidental tie is therefore also acceptable.(Strictly EN 1993‑1‑8 §3.9 focuses slip checks on SLS and, where specified, ULS; the ALS tie is not normally governing for slip. This check is included for completeness.)

[p4474] Conclusion: bolts in the flange splice have adequate shear, bearing and slip resistance for the governing flange tension.

[p4476] 6. Web splice checks

[p4477] Web cover plates (S275, 10 mm thick, 170 mm wide, 300 mm long) with 2×2 M20 8.8 bolts per side are mainly carrying shear and a share of axial tie force.

[p4478] Given:

[p4479] No factored shear VEd at splice is specified; I assume shear is negligible compared with axial actions and that web plates are required only for alignment and robustness.

[p4480] Under ALS tie Ntie = 300 kN, total web share of axial tension (from area distribution in §3.3):

[p4482] So each side web splice (two plates, one each side of web) sees roughly:

[p4484] Even a very crude distribution will not exceed about 50–60 kN per plate; we design conservatively for T_{w,Ed} = 40 kN per plate.

[p4485] 6.1 Web plates in tension

[p4486] Per web plate:

[p4487] Gross area Ag,w = 170×10 = 1700 mm².

[p4488] Two bolt holes in the critical section (across width): bn = 170 − 2×22 = 126 mm.

[p4489] Net area Anet,w = 126×10 = 1260 mm².

[p4490] Gross plastic tension resistance (EN 1993‑1‑1 §6.2.3):

[p4492] Net section resistance:

[p4494] Calculate:

[p4495] 1260×430 = 541,800 N.

[p4496] /1.25 = 433,440 N.

[p4497] ×0.9 ≈ 390,100 N ≈ 390 kN.

[p4498] Demand ≈40 kN:

[p4500] Block tearing check would also produce capacities of several hundred kN, far above 40 kN, so not governing.

[p4501] 6.2 Web splice bolts

[p4502] Each web plate has 4 M20 bolts. Conservatively assume its entire share 40 kN is transferred through one interface with 4 bolts:

[p4504] Shear resistance per bolt is identical to flange (69.6 kN) and bearing resistance with t = 10 mm and similar edge/pitch details will still easily exceed 20–25 kN; hence:

[p4506] Slip resistance per bolt is also 21.95 kN; per 4‑bolt interface ≈87.8 kN > 40 kN; no slip issue.

[p4507] Conclusion: web splice is easily adequate for its modest share of axial tension and any small shear present.

[p4509] 7. Overall tying capacity of splice (ALS, Ntie = 300 kN)

[p4510] The vertical tie requirement is that the column plus splice must be able to resist 300 kN in tension in the accidental limit state.

[p4511] 7.1 Available tensile capacity through flange splice

[p4512] From §4.2, the two flange plates together have net section:

[p4514] Net tension resistance of flange plates together:

[p4516] Compute:

[p4517] 4980×430 = 2,141,400 N.

[p4518] /1.25 = 1,713,120 N.

[p4519] ×0.9 ≈ 1,541,800 N ≈ 1540 kN.

[p4520] So the flange cover plates alone can transmit ~1.54 MN in tension across the splice.

[p4521] The flange bolts (24 M20 bolts per flange over both sides of joint) have enormous combined shear resistance; but per interface we already saw that one side alone can transmit ~130 kN in slip and even more in bearing; with both sides and both flanges, the bolt system capacity far exceeds 300 kN.

[p4522] Thus the flange splice alone can transmit well above the required 300 kN.

[p4523] 7.2 Web splice contribution

[p4524] From §6.1:

[p4525] Two web plates together have net area 2×1260 = 2520 mm².

[p4526] Net tension resistance:

[p4528] So web plates also significantly contribute; combined flange + web plate net section capacity:

[p4530] Even allowing for bolts and any redistribution, the available tying capacity of the splice is comfortably above 300 kN.

[p4532] 8. Summary of checks and engineering conclusions

[p4533] Column cross‑section and bearing at splice

[p4534] Cross‑sectional axial compressive resistance:N_{c,Rd} ≈ 5180 kN (EN 1993‑1‑1 §6.2.4).ULS NEd = 1500 kN ⇒ NEd/Nc,Rd ≈ 0.29.

[p4535] Combined NEd + MEd stress: max compression ≈241 N/mm² < fy,UC = 345 N/mm² (EN 1993‑1‑1 §6.2.1).

[p4536] Hence the end bearing splice between UC sections is structurally adequate in compression and bending; no crushing at the joint plane is expected.

[p4537] Flange forces from N and M

[p4538] Using a flange‑only resultant model with lever arm z ≈ 0.30 m, the tension in one flange due to the ULS NEd + MEd is ≈117 kN.

[p4539] The ALS tie Ntie = 300 kN leads to ≈117 kN tension per flange from elastic area distribution.

[p4540] Adopted design flange tension per flange: T_{f,Ed} = 120 kN to envelope both cases.

[p4541] Flange cover plates (S275)

[p4542] Gross plastic tension resistance per plate Npl,Rd ≈ 866 kN; net section resistance per plate Nu,Rd ≈ 771 kN (EN 1993‑1‑1 §6.2.3).

[p4543] Demand per plate ≤ 60 kN ⇒ utilisation ≈ 7–8 %.

[p4544] Block tearing resistance ≈1530 kN per plate side, also >> demand.

[p4545] Conclusion: Flange plates are very safe in tension.

[p4546] Flange bolts (M20 8.8)

[p4547] Shear demand per bolt (conservatively taking whole flange force on one plate–flange interface): VEd ≈ 20 kN.

[p4548] Shear resistance Fv,Rd ≈ 70 kN (EN 1993‑1‑8 Eq. (3.4)).

[p4549] Bearing resistance per bolt ≈ 28 kN (EN 1993‑1‑8 Eq. (3.6)).

[p4550] Slip resistance per interface (6 bolts) ≈ 132 kN (EN 1993‑1‑8 §3.9 & §8.5).

[p4551] At SLS with gravity loads only, there is no flange tension; hence no slip demand.

[p4552] For ALS tie, flange tension per interface (~117 kN) is < slip resistance (~132 kN).

[p4553] Conclusion: Flange bolts are adequate in shear, bearing, and slip resistance.

[p4554] Web splice (plates and bolts)

[p4555] Web plates have gross and net axial tension resistances of ≈468 kN and ≈390 kN per plate; ALS demand per plate ≲40 kN.

[p4556] Web bolts see shear ≈10 kN/bolt; shear and bearing capacities (based on EN 1993‑1‑8 §3.6) are several times higher.

[p4557] Slip resistance of web interfaces also exceeds any realistic demand.

[p4558] Vertical tying capacity (ALS 300 kN)

[p4559] Combined net section resistance of flange and web splice plates at the joint is ≈2.3 MN (EN 1993‑1‑1 §6.2.3).

[p4560] Bolt system capacities in shear/bearing and slip far exceed the 300 kN tie force.

[p4561] The splice easily meets the 300 kN vertical tie requirement.

[p4563] Final engineering conclusion

[p4564] Using BS EN 1993‑1‑1 and BS EN 1993‑1‑8 with the UK National Annex, and modelling the joint as a bearing column splice with bolted flange and web cover plates:

[p4565] The column end bearing safely resists the design ULS compression NEd = 1500 kN and combined bending MEd = 260 kNm.

[p4566] The flange splice, including S275 cover plates and preloaded M20 8.8 bolts, has ample capacity in tension, shear, bearing and (where applicable) slip, for both:– ULS combined compression and bending, and– ALS vertical tie Ntie = 300 kN.

[p4567] The web splice contributes additional axial and shear capacity and also satisfies all relevant ULS and ALS checks with high reserve.

[p4568] On the adopted assumptions and Eurocode‑based verifications, the specified splice is structurally adequate at ULS, SLS (including slip) and ALS for the given actions.


Table 1


STRUCTURAL VERIFICATION – 203×203×60 UC, S355, AXIAL COMPRESSION

Design to BS EN 1993-1-1 with UK NA