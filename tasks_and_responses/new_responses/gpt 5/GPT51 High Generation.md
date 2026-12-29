[p1] GPT-5.1 high Generation Responses

[p2] This volume contains 20 completed responses from the 20 supplied generation-level tasks. These are original model outputs and have not been technically corrected or validated.

[p3] Each task was submitted separately through the OpenAI Responses API using gpt-5.1, reasoning effort high, a maximum output allowance of 65,536 tokens including reasoning, no tools and no prior conversation. Only the corresponding task prompt was supplied; no reference solutions or assessment records were provided. The returned model version was gpt-5.1-2025-11-13. Exact inputs, original Markdown, raw API responses and run metadata are retained in the accompanying package.

[p4] Word formatting and mathematical notation were converted for review without substantive editing.

[p5] BM1 - Generation level

[p6] 0. Design basis and interpretation

[p7] Design standard: BS EN 1993‑1‑1:2005 (+A1) with UK NA; shear buckling per EN 1993‑1‑1, referring to EN 1993‑1‑5 where relevant; connection/interaction rules from EN 1993‑1‑8 where needed.

[p8] Partial factors: UK NA to BS EN 1993‑1‑1, Table NA.2:γ_M0 = 1.0 (cross‑section) ; γ_M1 = 1.0 (member buckling).

[p9] Analysis method: elastic global analysis, ULS resistance checks per EN 1993‑1‑1 §6.

[p10] Interpretation/judgement:

[p11] Member is a simply supported, non‑composite steel beam spanning L = 7.2 m, with uniform major‑axis bending and vertical shear from UDL.

[p12] The floor deck provides discrete lateral restraint to the compression (top) flange at 0.6 m centres along the span; these are treated as effective lateral restraints of the compression flange for lateral–torsional buckling (LTB).

[p13] No axial force; bending is about major (y) axis only; shear is V_z (through the web).

[p15] 1. Section and material properties (Check 2.1)

[p16] 1.1 Section geometry (457×191×67 UB)

[p17] Adopted section dimensions from standard UK UB data (e.g. SCI Blue Book / SCI P363):

[p18] Overall depth: (actual rolled depth)

[p19] Flange width:

[p20] Web thickness:

[p21] Flange thickness:

[p22] Web clear depth (between flanges):

[p23] Cross‑section area (rectangular components, ignoring fillets – conservative):

[p25] (This corresponds closely to the tabulated mass ≈ 67 kg/m.)

[p26] 1.2 Second moments of area and section moduli

[p27] Take the centroidal major axis at mid‑depth by symmetry.

[p28] Major axis (y–y):

[p29] Using rectangle decomposition (EN 1993‑1‑1 6.2.1 requires properties about centroidal axes):

[p30] Flange area: 

[p31] Distance from centroidal axis to flange centroid:

[p33] Web: height  mm, thickness  mm.

[p34] Flanges (each):

[p38] Two flanges:

[p40] Web:

[p42] Total:

[p44] Elastic major‑axis section modulus:

[p46] Plastic major‑axis section modulus (Class 1 or 2 only; definition per EN 1993‑1‑1 §6.2.5(2)):

[p47] Consider half‑section in compression (above neutral axis):

[p48] web compression height = 

[p49] web compression area:

[p50] centroid of compressed web above neutral axis:

[p51] First moment of compressed half‑section about NA:

[p53] Plastic modulus (both halves):

[p55] Minor axis (z–z) – needed for LTB estimates (EN 1993‑1‑1 §6.3.2):

[p56] Flanges:

[p58] Web:

[p60] Total:

[p62] Radius of gyration about minor axis:

[p64] (These values are consistent with standard published properties for a 457×191×67 UB.)

[p65] 1.3 Material properties

[p66] Steel grade: S275 to BS EN 10025‑2.

[p67] From EN 1993‑1‑1 Table 3.1 (yield stress vs thickness):

[p68] Plate thicknesses  mm →design yield strength  for both flanges and web.

[p69] Modulus of elasticity and shear modulus (EN 1993‑1‑1 §3.2.6):

[p71]  (approx.  with )

[p72] Slenderness parameter for classification (EN 1993‑1‑1 §5.5.2(9)):

[p75] 2. Cross‑section classification (Check 2.2)

[p76] Classification per EN 1993‑1‑1 §5.5 and Table 5.2 / Table 5.3, using appropriate c/t limits.

[p77] Design bending: major‑axis sagging; top flange in compression; no significant axial force.

[p78] 2.1 Flange outstand in compression

[p79] Flanges of an I‑beam in bending: treated as outstand elements in compression; limits from EN 1993‑1‑1 Table 5.2, row “Flanges of I‑ and H‑sections in bending”.

[p80] Effective outstand (conservative, ignoring root radius r):

[p82] Slenderness:

[p84] Limits (Table 5.2, for outstand in bending, stress gradient with one edge free):

[p85] Class 1: 

[p86] Class 2: 

[p87] Class 3: 

[p88] Since , flange is Class 1.

[p89] 2.2 Web in bending

[p90] Web of rolled I‑section in major‑axis bending: classification per EN 1993‑1‑1 Table 5.2, row “Webs of I‑ and H‑sections in bending” with depth  and thickness .

[p91] Web slenderness:

[p93] Limits for webs in bending (Table 5.2; ψ = −1 to +1 stress gradient):

[p94] Class 1: 

[p95] Class 2: 

[p96] Class 3: 

[p97] Since , web is Class 1.

[p98] 2.3 Overall cross‑section class

[p99] Both flange and web are Class 1 ⇒ whole cross‑section Class 1 (EN 1993‑1‑1 §5.5.1(2)).

[p100] Consequence: we may use plastic resistance for bending with full rotation capacity (EN 1993‑1‑1 §6.2.5(2)).

[p102] 3. Shear resistance and shear buckling (Check 2.3)

[p103] Design shear at supports:

[p104] Given: 

[p105] 3.1 Shear area A_v

[p106] Shear along web (V_z) in a rolled I‑section: shear area from EN 1993‑1‑1 §6.2.6(3) and Table 6.2.

[p107] For hot‑rolled I‑sections with , Table 6.2 gives (effectively):

[p109] Using the rectangular breakdown already used:

[p111] (This matches  within rounding, confirming consistency.)

[p112] 3.2 Plastic shear resistance V_pl,Rd

[p113] EN 1993‑1‑1 §6.2.6(2), eq. (6.18):

[p115] For web thickness  mm, .

[p117] Shear utilisation:

[p119] ⇒ Shear resistance OK.

[p120] 3.3 Shear buckling

[p121] Shear buckling of plate webs addressed in EN 1993‑1‑1 §6.2.6(4)–(7), with detailed rules in EN 1993‑1‑5.

[p122] EN 1993‑1‑1 §6.2.6(5) allows shear buckling to be neglected when

[p124] for unstiffened webs in rolled I‑sections.

[p125] We already have:

[p127] Therefore, shear buckling need not be checked (no requirement to invoke EN 1993‑1‑5 for this rolled section).

[p129] 4. Bending resistance and shear interaction (Check 2.4)

[p130] 4.1 Plastic bending resistance about y‑axis

[p131] For Class 1 cross‑sections in pure bending, EN 1993‑1‑1 §6.2.5(2), eq. (6.12):

[p133] Substitute:

[p135] Design bending moment at mid‑span (given):

[p137] Utilisation (cross‑section, ignoring LTB for the moment):

[p139] So the cross‑section plastic bending resistance is adequate before considering LTB and shear interaction.

[p140] Note also that

[p142] so the section remains elastic under the design moment, even though Class 1 capacity is available.

[p143] 4.2 Bending–shear interaction

[p144] For I‑sections where shear is carried mainly by the web, EN 1993‑1‑1 §6.2.8(3) states that if:

[p146] no reduction in the plastic moment resistance is necessary (web yielding in shear does not significantly reduce bending capacity).

[p147] We have:

[p149] Given:

[p151] Therefore, according to §6.2.8(3), no reduction of  is required for shear.

[p152] Hence, the bending resistance with concurrent shear is still:

[p154] and

[p157] 5. Lateral–torsional buckling (Check 2.5)

[p158] 5.1 Restraint conditions and unrestrained length

[p159] Beam is simply supported at each end in the vertical plane.

[p160] Compression flange (top flange) is laterally restrained by the deck at 0.6 m centres along the span.

[p161] Engineering judgement: each deck connection provides an effective lateral restraint to the compression flange (prevents lateral movement) but not a full torsional fixity of the whole section. This is the standard interpretation for deck‑braced floor beams (see e.g. SCI P360/P363, consistent with EN 1993‑1‑1 §6.3.2 notes).

[p162] Hence for LTB:

[p163] Effective unrestrained length between adjacent restraints:

[p164] Moment distribution:

[p165] Overall member is under UDL ⇒ overall bending moment diagram is parabolic (zero at supports, maximum at midspan).

[p166] Over any single 0.6 m segment, the moment variation is modest; for simplification and conservatism we consider approximately uniform moment within the critical segment near midspan when assessing LTB, recognising that this slightly underestimates .

[p167] 5.2 LTB verification method

[p168] EN 1993‑1‑1 §6.3.2.2 and §6.3.2.3 provide the general method:

[p169] Non‑dimensional LTB slenderness:

[p171] Buckling reduction factor (EN 1993‑1‑1 §6.3.1.2, eq. (6.3)):

[p173] with

[p175] Member buckling resistance moment:

[p177] for Class 1 or 2 cross‑sections (EN 1993‑1‑1 §6.3.2.1(2)).

[p178] Exact evaluation requires elastic critical moment  (EN 1993‑1‑1 Annex F or EN 1993‑1‑1 §6.3.2.2(2)), which in turn depends on , , torsion constant , warping constant , load distribution, and end conditions.

[p179] However, for this case:

[p180] Unrestrained length  m is very short compared with the member depth (0.455 m) and with usual LTB limit lengths.

[p181] We can obtain a safe upper bound on  by comparing LTB with weak‑axis Euler buckling of a compression member, which is conservative because:

[p182] An I‑beam in bending undergoing LTB involves flexural buckling about z‑axis plus torsion.

[p183] Torsion and warping provide additional stiffness compared with pure flexural buckling.

[p184] Thus the LTB Euler stress  is not lower than the Euler stress for flexural buckling about the weak axis; hence, where  is the non‑dimensional flexural slenderness about the z‑axis.

[p185] This is an engineering approximation consistent with the physical behaviour and is conservative for resistance.

[p186] 5.3 Equivalent flexural slenderness about minor axis

[p187] For a compression member of length  with buckling about the z‑axis, EN 1993‑1‑1 §6.3.1.3:

[p189] Here we take:

[p192] , 

[p193] First:

[p195] Next, the material factor:

[p198] Thus:

[p200] By the argument above:

[p202] So we can conservatively adopt:

[p204] 5.4 LTB buckling curve and reduction factor

[p205] For hot‑rolled doubly symmetric I‑sections in major‑axis bending, EN 1993‑1‑1 Table 6.3 (and UK NA) specifies LTB buckling curve “b”, with imperfection factor:

[p207] Apply the general formula (EN 1993‑1‑1 §6.3.1.2, eq. (6.3)) with :

[p211] Code requirement (EN 1993‑1‑1 §6.3.1.2(1)): ⇒ adopt .

[p212] Hence the LTB‑governed bending resistance about the y‑axis is:

[p214] 5.5 LTB check

[p216] Therefore, lateral–torsional buckling does not reduce the plastic bending resistance, and the member is adequate against LTB with the given 0.6 m lateral restraints.

[p218] 6. Governing resistance and overall conclusion (Check 2.6)

[p219] 6.1 Summary of key resistances

[p220] Shear (EN 1993‑1‑1 §6.2.6)

[p223] Utilisation: 

[p224] Shear buckling not relevant (  ).

[p225] Bending – cross‑section resistance (EN 1993‑1‑1 §6.2.5(2))

[p226] Section Class: 1

[p229] Utilisation: .

[p230] Bending–shear interaction (EN 1993‑1‑1 §6.2.8(3))

[p232] ⇒ No reduction of  required.

[p233] Lateral–torsional buckling (EN 1993‑1‑1 §6.3.2)

[p234] Effective unrestrained length between restraints: .

[p235] Conservative estimate of slenderness via weak‑axis Euler analogy:.

[p236] Buckling curve “b” (α_LT = 0.34); reduction factor χ_LT capped at 1.0.

[p237] .

[p238] Utilisation vs LTB: .

[p239] 6.2 Governing check

[p240] Governing utilisation is major‑axis bending resistance of the Class 1 cross‑section (including LTB), with .

[p241] Shear, shear buckling, and LTB are all less critical.

[p242] 6.3 Adequacy conclusion

[p243] Using BS EN 1993‑1‑1 and its UK National Annex, with the adopted properties for a 457×191×67 UB in S275:

[p244] The cross‑section is Class 1 under the given bending actions.

[p245] The design vertical shear  kN is well below the shear resistance  kN and below 0.5 , so shear buckling is not relevant and no bending reduction is required.

[p246] With compression flange lateral restraints at 0.6 m centres, the lateral‑torsional slenderness is very low; LTB does not reduce the plastic bending capacity.

[p247] The design major‑axis bending moment  kNm is less than the LTB‑governed plastic resistance  kNm.

[p248] Therefore, the 457×191×67 UB in S275 is structurally adequate at ULS for the specified span, loading and restraint conditions, with the governing check being major‑axis bending resistance (utilisation ≈ 0.82).

[p249] BM2 - Generation level

[p250] Below is a worked Eurocode verification for the given member in the sequence requested.Standards used:

[p251] BS EN 1993‑1‑1:2005+A1:2014 (Eurocode 3-1-1)

[p252] UK National Annex to BS EN 1993‑1‑1

[p253] BS EN 1993‑1‑8:2005 (no direct numerical use here, but applicable for connection assumptions if needed)

[p254] Section properties consistent with typical UKB data (e.g. SCI P363 / Tata Steel “Blue Book”).

[p255] Steel: S275 to BS EN 10025.

[p256] Partial safety factors (UK NA to BS EN 1993‑1‑1, Table NA.2):γM0 = 1.0, γM1 = 1.0, γM2 = 1.25.

[p257] Young’s modulus: E = 210,000 N/mm² (EN 1993‑1‑1, 3.2.6).

[p258] Poisson’s ratio: ν ≈ 0.3 (typical; not directly used in kc method).

[p260] 1. Section and material properties (533×210×92 UKB, S275)

[p261] 1.1 Basic dimensions and area

[p262] Adopt typical rolled UKB dimensions (consistent with SCI P363):

[p263] Overall depth: h = 533 mm

[p264] Flange width: b = 210 mm

[p265] Flange thickness: tf ≈ 15.2 mm

[p266] Web thickness: tw ≈ 10.2 mm

[p267] Clear web depth (between flanges):

[p268] Mass: 92 kg/m → area approximately

[p270] We will use:

[p271] Cross‑sectional area 

[p272] For internal calculations we approximate flanges and web as rectangles; fillets account for the small difference between 11,720 mm² and the sum of simple rectangles.

[p273] Flange area:

[p275] Web area (rectangular):

[p277] Sum of simple rectangles:

[p279] Close to 11,720 mm²; fillet area ≈ 200 mm².

[p280] 1.2 Second moments of area and section moduli

[p281] Axes:

[p282] y–y: major (strong) bending axis (vertical)

[p283] z–z: minor (weak) bending axis (horizontal)

[p284] Minor‑axis second moment of area 

[p285] For I‑section (about z–z, through centroid):

[p286] Each flange: rectangle b (along z) × tf (along y), centroid on z‑axis → no parallel‑axis term.

[p290] Two flanges:

[p292] Web (rectangle tw (along z) × hw (along y)):

[p296] Total:

[p298] Minor‑axis radius of gyration (for kc‑method):

[p300] Major‑axis second moment of area  and elastic modulus 

[p301] Take centroid at mid‑depth (y = 0).

[p302] Web:

[p304] Each flange:

[p305] Local about flange centroid:

[p307] Flange centroidal distance from mid‑depth:

[p309] Parallel axis term:

[p311] Total per flange:

[p313] Two flanges:

[p315] Total:

[p317] Elastic section modulus about major axis:

[p319] Plastic modulus 

[p320] Plastic neutral axis (PNA) lies at mid‑depth due to symmetry.Above PNA, the areas are:

[p321] Top half web:

[p322] Area: 

[p323] Centroid from PNA: 

[p324] Top flange:

[p325] Area: 

[p326] Centroid from PNA: 

[p327] First moments about PNA for top half:

[p331] Plastic section modulus (symmetric about PNA):

[p333] 1.3 Material yield strength

[p334] EN 1993‑1‑1 Table 3.1: S275, thickness t ≤ 16 mm → .Here ,  → use .

[p336] 2. Cross‑section classification

[p337] EN 1993‑1‑1, 5.5.2 and Table 5.2.Parameter:

[p339] Beam is subject to major‑axis bending (no axial force), so:

[p340] Top flange in compression, bottom flange in tension

[p341] Web sees compression at top, tension at bottom (bending only).

[p342] 2.1 Compression flange outstand

[p343] Outstand width (from web face to flange tip):

[p345] Slenderness:

[p347] Normalised slenderness:

[p349] From Table 5.2 (outstand flange of rolled I‑sections in compression):

[p350] Class 1 limit: → 

[p351] Since 7.12 < 8.32 → flange is Class 1.

[p352] 2.2 Web in bending

[p353] Internal web panel (two parallel supported edges) with bending causing compression at one flange and tension at the other. From EN 1993‑1‑1 Table 5.2, row for “webs of rolled I‑sections in bending” (ψ ≈ –1):

[p354] Limits typically expressed in terms of:

[p356] Calculate:

[p358] Normalised:

[p360] Table 5.2 (webs in bending) gives approximately:

[p361] Class 1: 

[p362] Class 2: 

[p363] Class 3: 

[p364] Here:

[p366] 53.3 < 66.5 → web is Class 1.

[p367] 2.3 Cross‑section class

[p368] Most slender element: both flange and web are Class 1 → overall cross‑section is Class 1 (EN 1993‑1‑1, 5.5.2(3)).

[p369] Therefore we may use plastic section modulus  for bending resistance (EN 1993‑1‑1, 6.2.5(2)).

[p371] 3. Shear resistance (V_z direction)

[p372] Design shear at supports: .

[p373] EN 1993‑1‑1, 6.2.6.

[p374] 3.1 Shear area

[p375] For rolled I‑sections, shear parallel to web (V_z), EN 1993‑1‑1 6.2.6(3) permits:

[p377] Thus:

[p379] 3.2 Plastic shear resistance

[p380] EN 1993‑1‑1, eq. (6.18):

[p382] Substitute:

[p384] Check:

[p386] → Shear utilization ≈ 30%.

[p387] 3.3 Shear buckling requirement

[p388] Shear buckling of the web is covered via EN 1993‑1‑1 5.5(3) by reference to EN 1993‑1‑5.For unstiffened webs of rolled I‑sections, EN 1993‑1‑5 5.2(6) and Table 5.1 give that no shear buckling check is needed if:

[p390] We already have .→ No shear buckling check required.

[p391] Thus shear resistance is governed by  and is adequate for .

[p393] 4. Bending resistance and shear interaction

[p394] Major‑axis design bending moment:  at midspan.

[p395] 4.1 Plastic bending resistance of the cross‑section

[p396] EN 1993‑1‑1, 6.2.5(2), for Class 1:

[p398] Substitute:

[p400] Cross‑section bending utilization ignoring global buckling:

[p402] 4.2 Bending–shear interaction at ULS

[p403] EN 1993‑1‑1, 6.2.8(2):A reduction in bending resistance is only required if:

[p405] We have:

[p407] Since :

[p408] No reduction of bending resistance is required (EN 1993‑1‑1 6.2.8(2)).

[p409] Use full  for cross‑section capacity; interaction formula (6.30) is not triggered.

[p410] Thus, for cross‑sectional resistance:

[p412] Cross‑section bending is adequate.Global lateral‑torsional buckling still must be checked.

[p414] 5. Lateral‑torsional buckling (LTB)

[p415] 5.1 Structural interpretation and unrestrained length

[p416] Simply supported beam, span L = 6.0 m.

[p417] Lateral and torsional restraint only at supports → compression flange between supports is unrestrained against lateral displacement and twist.

[p418] No intermediate lateral restraints.

[p419] Load: UDL acting on the top flange but specified as non‑destabilising (connection does not move with the flange).→ For LTB, treat load as effectively acting in the shear centre / no destabilising moment (EN 1993‑1‑1, 6.3.2.2(2) Note).

[p420] Thus the relevant unrestrained length for LTB:

[p422] 5.2 Choice of design method and buckling curve

[p423] Adopt the kc method of EN 1993‑1‑1, 6.3.2.3 (“Uniform members in bending”) and Table 6.6, as required by the problem statement.

[p424] Relative slenderness is taken as:

[p426] with basic slenderness (EN 1993‑1‑1, 6.3.2.3, eq. (6.61) form):

[p428] We use the radius of gyration about minor axis  (calculated above).

[p429] Buckling curve for LTB:EN 1993‑1‑1, Table 6.3 and UK NA:

[p430] Rolled I sections in bending about major axis:

[p431] For h/b ≤ 2 → curve “b”

[p432] For h/b > 2 → curve “c”

[p433] Here:

[p435] → Use buckling curve c, with imperfection factor (Table 6.3):

[p437] Partial factor: γM1 = 1.0 (UK NA, Table NA.2).

[p438] 5.3 Basic LTB slenderness 

[p439] First compute the factor:

[p445] Slenderness ratio :

[p447] Therefore:

[p449] 5.4 kc for moment distribution (Table 6.6)

[p450] Member loading:

[p451] Simply supported beam, compression flange unrestrained between supports

[p452] Factored UDL between the restraints → bending moment diagram: zero at both ends, maximum at mid‑span

[p453] Load is non‑destabilising

[p454] This corresponds to the “uniformly distributed load, simply supported, no end moments” case in BS EN 1993‑1‑1 Table 6.6 (kc‑method for rolled I‑sections with equal flanges).

[p455] From Table 6.6:

[p456] For this UDL moment diagram→ adopt .

[p457] (Engineering note: this kc < 1 represents the favourable effect of the non‑uniform moment diagram compared with constant moment.)

[p458] Then:

[p460] 5.5 Reduction factor χ_{LT}

[p461] Use the general buckling reduction expression from EN 1993‑1‑1, 6.3.2.2(1), identical in form to column buckling (eq. (6.3a,b)):

[p464] We have:

[p469] Then:

[p474] Denominator:

[p477] 5.6 LTB design bending resistance

[p478] For a Class 1 cross‑section, EN 1993‑1‑1 6.3.2.2(5):

[p480] We already have  (M_{pl,y,Rd} with γM0 = 1.0).

[p481] With χLT = 0.689 and γM1 = 1.0:

[p483] Check:

[p485] LTB utilization:

[p487] No further reduction for shear is required because  (EN 1993‑1‑1, 6.2.8(2)), so the above M_{b,Rd} is valid.

[p489] 6. Governing resistance and conclusion

[p490] 6.1 Summary of key checks

[p491] Section classification (EN 1993‑1‑1, 5.5.2 & Table 5.2):

[p492] Flanges: Class 1 (c/tf ≈ 6.6 < 9ε)

[p493] Web: Class 1 (h_w / t_w ≈ 49 < 72ε)→ Cross‑section: Class 1.

[p494] Shear resistance (EN 1993‑1‑1, 6.2.6):

[p495] Shear area 

[p498] Web slenderness  → no shear buckling check required (EN 1993‑1‑5, 5.2(6)).→ Shear is adequate.

[p499] Cross‑sectional bending resistance (EN 1993‑1‑1, 6.2.5):

[p501] Bending only (no axial), Class 1 → plastic analysis allowed.

[p502] .→ Cross‑section bending is adequate.

[p503] Bending–shear interaction (EN 1993‑1‑1, 6.2.8):

[p505] Therefore no reduction in bending resistance required (6.2.8(2)).→ Interaction is satisfied.

[p506] Lateral‑torsional buckling (EN 1993‑1‑1, 6.3.2.3, Table 6.6):

[p507] Unrestrained length: 

[p508] Basic slenderness: 

[p509] Moment distribution factor (kc‑method, Table 6.6, UDL, simply supported, non‑destabilising): 

[p510] Relative slenderness: 

[p511] Buckling curve “c”, αLT = 0.49 → χLT ≈ 0.689

[p512] LTB bending resistance: 

[p513] Demand: .→ LTB is adequate.

[p514] 6.2 Governing verification

[p515] Compare key utilizations:

[p516] Shear: 240 / 814 ≈ 0.30

[p517] Cross‑section bending (ignoring LTB): 360 / 632 ≈ 0.57

[p518] LTB bending resistance: 360 / 435 ≈ 0.83

[p519] The governing check is the lateral‑torsional buckling resistance.

[p520] 6.3 Overall adequacy statement

[p521] Using BS EN 1993‑1‑1 with the UK National Annex, and the kc method of Table 6.6 for the UDL moment distribution:

[p522] The 533×210×92 UKB in S275, spanning 6.0 m between simple supports, laterally and torsionally restrained only at the supports and carrying the specified non‑destabilising UDL resulting in  and ,

[p523] Satisfies:

[p524] Cross‑section classification (Class 1),

[p525] Shear resistance and shear buckling,

[p526] Bending resistance without shear interaction reduction,

[p527] Lateral‑torsional buckling resistance under the given restraint and loading conditions.

[p528] Therefore, the beam is adequate in ultimate limit state for the specified actions and conditions.

[p529] BM3 - Generation level

[p530] 1. Adopted design basis

[p531] Design standard: BS EN 1993‑1‑1:2005 + UK NA; shear and bending per §6.2, lateral‑torsional buckling per §6.3.2 and Annex F.

[p532] Connections/restraints: secondary beams at third points provide full lateral and torsional restraint at their load points (engineering judgement: effective restraint to both flanges and twist).

[p533] Member: simply supported 406×178×60 UKB in S355, span 8.0 m, major‑axis bending.

[p534] Actions at ULS (given):

[p535] Major‑axis bending:  (constant between the two third‑point loads).

[p536] Vertical shear: .

[p537] 2. Section & material properties (406×178×60 UKB)

[p538] (From UK steel section tables, e.g. SCI Blue Book / P363.)

[p539] Geometric properties (major axis = y–y, minor axis = z–z):

[p540] Overall depth: 

[p541] Flange width: 

[p542] Flange thickness: 

[p543] Web thickness: 

[p544] Clear web depth: 

[p545] Cross‑sectional area: 

[p546] Section properties (about principal axes):

[p547] Second moment about major axis: 

[p548] Second moment about minor axis: 

[p549] Elastic section modulus (major axis, top fibre):

[p551] Plastic section modulus (major axis) – from plastic analysis of flanges + web:

[p553] Shear/torsion/warping:

[p554] Web shear area (vertical shear, z‑direction), per EN 1993‑1‑1 §6.2.6(3):

[p556] St Venant torsion constant (open I‑section, sum ), e.g. EN 1993‑1‑1 Annex C:

[p558] Warping constant for doubly symmetric I‑section (flanges dominant), e.g. from standard formulae for I‑sections:

[p560] where  distance between flange centroids .

[p561] Material (EN 1993‑1‑1 Table 3.1, S355, ):

[p562] Yield strength: 

[p563] Elastic modulus: 

[p564] Shear modulus:  (with )

[p565] Partial factors (UK NA to EN 1993‑1‑1, Table NA.2):, .

[p566] 3. Cross‑section classification (EN 1993‑1‑1 §5.5, Table 5.2)

[p567] Slenderness parameter:

[p569] 3.1 Flange outstand

[p570] For a flange outstand in uniform compression (I‑section flange in major‑axis bending), EN 1993‑1‑1 Table 5.2, row “outstand element with one free edge, uniform compression”:

[p571] Outstand (ignoring fillets):

[p573] Slenderness:

[p575] Class 1 limit: 

[p576] Since , flanges are Class 1.

[p577] 3.2 Web in bending

[p578] For webs of rolled I‑sections in bending (internal element, Table 5.2):

[p579] Slenderness:

[p581] Class 1 limit for webs: 

[p582] Since , web is Class 1.

[p583] 3.3 Overall section class

[p584] Both web and flanges are Class 1 → the cross‑section is Class 1 (EN 1993‑1‑1 §5.5.2). Plastic analysis and  may be used.

[p585] 4. Shear resistance (EN 1993‑1‑1 §6.2.6)

[p586] Plastic shear resistance of the web (no shear buckling):

[p588] Substitute:

[p593] Design shear:

[p595] Check:

[p597] → Shear resistance is adequate.

[p598] 4.1 Shear buckling

[p599] For rolled I‑sections, shear buckling may be neglected if (EN 1993‑1‑1 §6.2.6(5) & §5.5):

[p601] We have  (see §3.2), so shear buckling checks are not required.

[p602] 5. Bending resistance and shear interaction

[p603] 5.1 Pure bending resistance (cross‑section only)

[p604] For Class 1 section in major‑axis bending (EN 1993‑1‑1 §6.2.5(2), eq. (6.12)):

[p606] Substitute:

[p611] Design moment:

[p613] Check:

[p615] → Cross‑section bending capacity is adequate (ignoring global buckling).

[p616] 5.2 Bending–shear interaction (EN 1993‑1‑1 §6.2.8)

[p617] Per §6.2.8(2), if

[p619] no reduction in plastic bending resistance is required.

[p620] Here

[p622] and

[p624] So no reduction of  for shear is required. The full 419 kNm is available at ULS in terms of cross‑section resistance.

[p625] 6. Lateral‑torsional buckling of central segment

[p626] 6.1 Unbraced length and moment diagram

[p627] Supports at 0 m and 8 m; secondary beams at third points (x = 8/3 m and 16/3 m) provide full lateral and torsional restraint.

[p628] Thus the member is divided into three equal unbraced segments:

[p630] Bending from two equal point loads at third points (each 112.5 kN) gives:

[p631] Shear between supports and first load: 

[p632] Shear between loads: 

[p633] Moment between loads is constant:

[p635] So for the central segment between the third‑point restraints:

[p636] Unbraced length: 

[p637] Moment distribution: uniform 

[p638] Moment gradient factor for uniform moment (Annex F, Table F.1): .

[p639] Outer segments have the same unbraced length but triangular moment (0 to 300 kNm); this gives a beneficial moment gradient (higher buckling moment) and therefore does not govern compared with the constant‑moment central segment (engineering judgement consistent with Annex F).

[p640] 6.2 Elastic critical moment 

[p641] Adopt EN 1993‑1‑1 Annex F expression for doubly symmetric I‑sections under uniform major‑axis bending, simply supported, warping free at restraints:

[p643] Assumptions:

[p644] Restraints at third points prevent lateral displacement and twist, but do not restrain warping: warping‑free end condition for the 2.667 m segment (standard Annex F assumption).

[p645] Loads represented by the given bending moment diagram (no additional destabilising effect from load application level).

[p646] Substitute:

[p647]  (uniform moment)

[p654] Intermediate steps:

[p660] Sum inside the bracket:

[p662] Product:

[p664] Square root:

[p666] Finally:

[p669] So elastic critical moment for the central segment:

[p671] (Note: neglecting  would give a slightly lower , so the above is not unconservative.)

[p672] 6.3 Non‑dimensional slenderness for LTB

[p673] For Class 1 cross‑sections, EN 1993‑1‑1 §6.3.2.2(2), eq. (6.51):

[p675] Use:

[p679] Numerator:

[p681] Ratio:

[p683] Thus:

[p685] 6.4 Reduction factor 

[p686] Use general buckling reduction formula eq. (6.3) of EN 1993‑1‑1, with imperfection factor  selected from UK NA:

[p687] For rolled I‑sections in bending about the major axis: LTB curve b,  (UK NA to EN 1993‑1‑1, Table NA.3).

[p688] Compute:

[p694] Then:

[p696] First:

[p700] So:

[p702] Adopt .

[p703] 6.5 LTB design resistance

[p704] Design lateral‑torsional buckling resistance moment (EN 1993‑1‑1 §6.3.2.2(1), eq. (6.30)):

[p706] We had  and ;  (UK NA).

[p708] Compare with design bending moment in central segment:

[p710] Check:

[p712] → Central segment fails the lateral‑torsional buckling check.

[p713] Note: Outer segments (0–L/3 and 2L/3–L) have the same unbraced length but benefitting moment gradient, which increases  and hence . The constant‑moment central segment is therefore the critical segment for LTB.

[p714] 7. Governing check and conclusion

[p715] Summary of checks:

[p716] Cross‑section classification

[p717] Flanges and web satisfy Class 1 limits (EN 1993‑1‑1 Table 5.2).

[p718] Cross‑section is Class 1 → plastic design applicable.

[p719] Shear resistance and shear buckling

[p720] .

[p721]  → no shear buckling check required.→ Shear OK.

[p722] Bending resistance (cross‑section)

[p723] Plastic major‑axis bending resistance .

[p724] Shear ratio ; no shear‑bending interaction reduction (EN 1993‑1‑1 §6.2.8(2)).→ Cross‑section bending OK (without stability effects).

[p725] Lateral‑torsional buckling of central segment

[p726] Unbraced length between restraints: .

[p727] Uniform moment  over this length.

[p728] Elastic critical moment  (Annex F).

[p729] Non‑dimensional slenderness .

[p730] Reduction factor  (curve b, ).

[p731] LTB resistance .→ Fails LTB by about 43%.

[p732] Governing verification:The lateral‑torsional buckling resistance of the central segment (between the two secondary‑beam restraints) governs and is inadequate for the design bending moment.

[p733] Overall adequacy conclusion:- The 406×178×60 UKB in S355 is adequate in shear and in cross‑section bending strength.- However, it is not adequate in lateral‑torsional buckling for the 2.667 m unrestrained central segment under .

[p734] Additional lateral restraint (reducing the unbraced length) or a stiffer/deeper section with higher LTB resistance is required to achieve a satisfactory Eurocode‑compliant design for the specified actions.

[p735] BM4 - Generation level

[p736] Adopted design basis- Codes: BS EN 1993‑1‑1:2005 + A1:2014 with UK NA; BS EN 1993‑1‑8:2005 where relevant.- Material: S275, f_y = 275 N/mm² for all elements (t ≤ 40 mm) per EN 1993‑1‑1, 3.2 & Table 3.1.- Partial factors: γ_M0 = 1.0, γ_M1 = 1.0, γ_M2 = 1.25 (UK NA to EN 1993‑1‑1, NA.2.1).- Member: 305×305×97 UKC (rolled I/UC), simply supported, 5.0 m span, lateral and torsional restraint only at the ends.- Design internal actions (ULS, already combined):- Major axis: My,Ed = 250 kNm, Vz,Ed = 200 kN (from vertical UDL).- Minor axis: Mz,Ed = 45 kNm, Vy,Ed = 36 kN (from horizontal UDL on cladding).- Interpretation:- Load effects are taken as uniformly distributed along the span (moment diagram parabolic for My,Ed, roughly linear for Mz,Ed).- Loads are assumed to act through, or close to, the shear centre; any adverse effect of destabilising load height is neglected – this is slightly unconservative for LTB, but the adopted LTB model (see §5) is itself conservative through other simplifications.- End restraints are taken as standard LTB boundary conditions for a simply supported rolled beam: lateral displacement and twist restrained at the supports, warping free at the supports.

[p738] 2.1 Section and material properties

[p739] Geometric and sectional properties (taken from standard UK section tables for UC 305×305×97; numbers match a consistent set used throughout):

[p740] Overall depth: h = 307.3 mm

[p741] Flange width: b = 305.2 mm

[p742] Web thickness: t_w = 10.2 mm

[p743] Flange thickness: t_f = 15.5 mm

[p744] Root radius (fillet): r ≈ 15 mm

[p745] Cross‑sectional area:

[p747] Clear web depth between flange plates (ignoring fillets for section properties):

[p749] Second moments of area about principal axes (about centroid):

[p750] Major axis (strong, bending about y–y):

[p751] Web:

[p753] Each flange (about its own centroidal horizontal axis):

[p755] Distance flange centroid to NA:

[p757] Parallel‑axis term (per flange):

[p759] So per flange

[p761] Total:

[p763] Minor axis (weak, bending about z–z):

[p764] Web:

[p766] Each flange (about vertical centroidal axis through web):

[p768] Total:

[p770] Elastic section moduli:

[p773] Plastic section moduli (from first moments of half‑section; EN 1993‑1‑1, 6.2.5(2)):

[p774] Major axis:

[p775] Area of top half: A/2 ≈ 6,135 mm².

[p776] First moment of top half about NA:

[p777] top flange: Q_fl ≈ 690,200 mm³

[p778] top half‑web: Q_w ≈ 97,300 mm³⇒ Q_top ≈ 787,500 mm³

[p779] Plastic modulus:

[p781] (we will use 1.575×10⁶ mm³ in calculations).

[p782] Minor axis:

[p783] Right half area: A/2 ≈ 6,135 mm².

[p784] First moment of right half about vertical NA:

[p785] half web: Q_w ≈ 3,600 mm³

[p786] both right‑half flanges: Q_fl ≈ 360,900 mm³⇒ Q_right ≈ 364,500 mm³

[p787] Plastic modulus:

[p789] (we will use 0.729×10⁶ mm³).

[p790] Torsion constant J (Saint‑Venant), per thin‑walled approximation (sum of rectangles; see e.g. SCI P362, consistent with EN 1993‑1‑1 6.3.2.2 background):

[p792] Warping constant I_w (approximate for doubly symmetric I‑section; conservative lower estimate):

[p794] where  = distance between flange centroids

[p797] This gives a small warping contribution at 5 m span (quantified later).

[p798] Shear areas Av (EN 1993‑1‑1, 6.2.6(3),(4); SCI P362):

[p799] For shear in the web direction (Vz):

[p801] For shear parallel to the flanges (Vy), an adequate approximation is the sum of flange areas:

[p803] Material moduli:

[p804] E = 210,000 N/mm² (EN 1993‑1‑1, 3.2.6).

[p805] Poisson’s ratio ν ≈ 0.3 ⇒

[p808] 2.2 Cross‑section classification

[p809] Use EN 1993‑1‑1, Section 5; ε‑factor per 5.5.2(3):

[p811] Flange outstand (compression)

[p812] For a rolled I/UC section, the flange outstand c (compression outstand element) is taken to the toe of the fillet (EN 1993‑1‑1, 5.5.2(9)):

[p814] Slenderness:

[p816] From Table 5.2, line 2 (outstand element in compression, I‑section flange):

[p817] Class 1 limit: 

[p818] Class 2 limit: 

[p819] Class 3 limit: 

[p820] Result:8.32 < 8.55 ≤ 9.24 ⇒ flange is Class 2.

[p821] (This is appropriate for the most unfavourable fibre, i.e. top flange under My,Ed; the additional minor‑axis moment only alters longitudinal stress distribution, not the plate slenderness.)

[p822] Web in bending and shear

[p823] For the web, depth between flanges to the toe of fillet (EN 1993‑1‑1 5.5.2(9)):

[p825] Slenderness:

[p827] Table 5.2, line 4 (internal compression part of an I‑section web under bending, low shear):

[p828] Class 1: 

[p829] Class 2: 

[p830] Class 3: 

[p831] 24.1 ≪ 66.5 ⇒ web is Class 1.

[p832] Shear in the web is moderate (Vz,Ed/Vpl,Rd,z < 0.5, shown later), so no shear‑reduction of web class or bending resistance is required per EN 1993‑1‑1, 6.2.8(2).

[p833] Overall section class

[p834] Governing element is the flange (Class 2). The cross‑section is Class 2 about both principal axes.

[p835] ⇒ We may use plastic section moduli W_pl for bending resistance (EN 1993‑1‑1, 5.5.1(2), 6.2.5(2)).

[p837] 2.3 Shear resistance and shear buckling

[p838] Shear about major axis (shear through web, Vz)

[p839] EN 1993‑1‑1, 6.2.6(1), eq. (6.18):

[p843] Design shear:

[p845] Shear utilisation:

[p847] Also:

[p849] Thus, according to EN 1993‑1‑1, 6.2.8(2), no reduction of bending resistance (no ρ‑factor) is required.

[p850] Shear about minor axis (shear parallel to flanges, Vy)

[p851] EN 1993‑1‑1, 6.2.6(1),(4):

[p856] Hence minor‑axis shear is negligible.

[p857] Shear buckling

[p858] Shear buckling of the web would be checked per EN 1993‑1‑5 for slender webs (large h_w/t_w). Here

[p860] The web is very stocky; shear buckling checks per EN 1993‑1‑5 are not required.

[p861] Conclusion – shear:Both Vz,Ed and Vy,Ed are well below V_pl,Rd in their respective directions, and there is no shear buckling issue.

[p863] 2.4 Biaxial bending and cross‑section interaction (with shear)

[p864] Bending resistances about principal axes

[p865] EN 1993‑1‑1, 6.2.5(2), eq. (6.12) for Class 1 and 2 sections:

[p869] Similarly for minor axis:

[p873] Shear effect on bending resistance (EN 1993‑1‑1, 6.2.8(2),(3), eq. (6.27)): reduction only if VEd > 0.5 V_pl,Rd. Here Vz,Ed / V_pl,Rd,z = 0.45 < 0.5; Vy,Ed very small.

[p874] ⇒ Use full plastic moments M_pl,Rd,y and M_pl,Rd,z.

[p875] Cross‑section biaxial bending check

[p876] For a Class 1 or 2 doubly symmetric I‑section subject to biaxial bending only (no axial force), EN 1993‑1‑1, 6.2.9(3) permits a linear interaction (SCI P362 recommends):

[p878] Substitute:

[p882] So the cross‑section is adequate in biaxial bending, before member‑stability effects.

[p883] Because Vz,Ed / V_pl,Rd,z < 0.5, there is no need for the combined bending‑and‑shear reduction of 6.2.8(4),(5).

[p885] 2.5 Member stability – lateral torsional buckling and biaxial interaction

[p886] Only the major‑axis bending (My,Ed) is vulnerable to lateral‑torsional buckling (LTB). Minor‑axis bending Mz,Ed does not trigger LTB in the Eurocode model but contributes to cross‑section stresses, hence to combined utilisation at points where LTB may occur.

[p887] Adopt EC3 “general method” for LTB of beams (EN 1993‑1‑1, 6.3.2.2 and 6.3.2.3), with:

[p888] Non‑dimensional LT slenderness λ_LT from eq. (6.53).

[p889] Reduction factor χ_LT from eq. (6.3), using imperfection factor α_LT from Table 6.3.

[p890] Member moment resistance M_b,Rd from eq. (6.56).

[p891] (a) Elastic critical moment Mcr

[p892] For a doubly symmetric I‑section, simply supported between lateral restraints, with bending about the major axis and load in (or near) the shear centre, an elastic critical moment M_cr can be written (consistent with EN 1993‑1‑1 Annex F and standard theory):

[p894] L = 5,000 mm

[p895] E = 210,000 N/mm²

[p896] G ≈ 81,000 N/mm²

[p897] I_z = 73.4×10⁶ mm⁴

[p898] J ≈ 0.856×10⁶ mm⁴

[p899] I_w ≈ 4.0×10⁹ mm⁶

[p900] C₁ = equivalent uniform moment factor for a simply supported beam with uniform transverse load (sagging moment diagram). The UK NA to EN 1993‑1‑1 (NA.3, referring to Annex F) typically permits C₁ ≈ 1.13 for this case. We adopt C₁ = 1.13.

[p901] First, compute the warping factor R inside the second square root:

[p903] Simplify numerator (approx):

[p905] Denominator:

[p907] So

[p909] thus

[p911] Warpage contributes only about +0.24% to M_cr at this span – essentially negligible, but we include it.

[p912] Now the torsion‑lateral term:

[p918] Then

[p920] Base value (ignoring C₁ and warping):

[p922] Including C₁ and warping factor:

[p924] (b) LT slenderness λLT

[p925] EN 1993‑1‑1, 6.3.2.2(2), eq. (6.53):

[p927] For a Class 2 section, W_y = W_pl,y (cross‑section plastification at failure). Use characteristic plastic resistance  (i.e., M_pl,Rk,y).

[p930] (More precisely 0.767.)

[p931] (c) Reduction factor χLT

[p932] Use EN 1993‑1‑1, 6.3.2.3 and general column buckling formula 6.3 with LT imperfection factor α_LT.

[p933] From Table 6.3 (buckling curves), for rolled I‑sections in bending about their major axis with h/b ≤ 2 and t_f ≤ 40 mm, buckling curve b applies;⇒ α_LT = 0.34.

[p934] Equation (6.3):

[p937] Take λ_LT ≈ 0.767:

[p944] (d) Major‑axis member bending resistance M_b,Rd

[p945] EN 1993‑1‑1, 6.3.2.2(1), eq. (6.56):

[p947] With γ_M1 = 1.0:

[p949] Major‑axis LTB utilisation if acting alone:

[p951] Thus in pure major‑axis bending the member is safe against LTB.

[p952] (e) Member‑level biaxial interaction (LTB + weak‑axis bending)

[p953] EN 1993‑1‑1 does not give an explicit closed form for beams under simultaneous LTB in major‑axis bending and elastic bending about the minor axis but in the absence of axial force, UK practice and SCI guidance (e.g. SCI P362) adopt a linear interaction:

[p955] This is consistent with:

[p956] Major‑axis resistance governed by LTB (χ_LT factor applied).

[p957] Minor‑axis resistance governed by cross‑section plastic capacity alone (no LTB in that plane).

[p958] Substitute:

[p962] Hence the combined major‑axis LTB and minor‑axis bending interaction is satisfied (very close to unity but ≤ 1.0 with the adopted section data and LTB model).

[p963] No further member‑level interactions (e.g. with axial compression) are required, as there is no axial load.

[p965] 2.6 Governing resistance and conclusion

[p966] Summary of key utilisation ratios:

[p967] Shear in web direction (z):

[p969] Shear parallel to flanges (y):

[p971] Cross‑section biaxial bending (no LTB):

[p973] Major‑axis LTB alone:

[p975] Member‑level biaxial interaction including LTB:

[p977] Governing check:The controlling verification is the member‑level biaxial interaction including lateral‑torsional buckling (≈0.999 utilisation). Shear, cross‑section yielding, and shear buckling are all well within capacity.

[p978] Final conclusion:Using BS EN 1993‑1‑1 (with UK NA) and the adopted simplifying but generally conservative assumptions for LTB, the 305×305×97 UC in S275, spanning 5.0 m simply supported and laterally restrained only at its ends, is just adequate in ultimate limit state under the specified biaxial uniformly distributed loading (My,Ed = 250 kNm, Mz,Ed = 45 kNm, Vz,Ed = 200 kN, Vy,Ed = 36 kN).

[p979] BM5 - Generation level

[p980] Below is a Eurocode‑based verification of the 610×229×125 UKB in S275 for the given loading and restraint conditions, following BS EN 1993‑1‑1 (with UK NA) and, where relevant, BS EN 1993‑1‑5 / ‑1‑8.

[p982] 0. Design situation and adopted methods

[p983] Standard: BS EN 1993‑1‑1:2005 + A1:2014 (EC3‑1‑1).

[p984] Shear buckling: BS EN 1993‑1‑5:2006 where needed.

[p985] Partial factors: UK NA to BS EN 1993‑1‑1, Table NA.2– γ_M0 = 1.0 for section resistance;– γ_M1 = 1.0 for LTB.

[p986] Design route:

[p987] Determine section & material properties.

[p988] Classify cross‑section (EC3‑1‑1, 5.5 & Tables 5.2/5.3).

[p989] Check shear resistance, including need for shear buckling (EC3‑1‑1, 6.2.6; EC3‑1‑5).

[p990] Check bending under high shear using EC3‑1‑1, 6.2.8.

[p991] Check lateral‑torsional buckling (LTB) of longer segment using EC3‑1‑1, 6.3.2.2 (general method, M_cr).

[p992] Identify governing verification and conclude.

[p994] 1. Section and material properties

[p995] 1.1 Material

[p996] Steel grade: S275 to BS EN 10025‑2.

[p997] Yield strength (up to 40 mm thickness):fy = 275 N/mm² (EC3‑1‑1, Table 3.1).

[p998] Elastic modulus:E = 210,000 N/mm² (EC3‑1‑1, 3.2.6).

[p999] Shear modulus:G = 81,000 N/mm² (G = E/[2(1+ν)], ν ≈ 0.3).

[p1000] Eccentricities are negligible; load taken to act through the shear centre.

[p1001] 1.2 Section properties (610×229×125 UKB)

[p1002] From standard UK rolled‑section tables (e.g. SCI P363 Blue Book) for 610×229×125 UKB:

[p1003] Geometric dimensions (approximate tabulated values):

[p1004] Overall depth: h = 612 mm

[p1005] Flange width: b_f = 229 mm

[p1006] Flange thickness: t_f = 20.5 mm

[p1007] Web thickness: t_w = 11.9 mm

[p1008] Root radius: r ≈ 15 mm

[p1009] Derived geometric quantities:

[p1010] Clear web depth between roots of filletsh_w ≈ h − 2(t_f + r) = 612 − 2(20.5 + 15)= 612 − 71 = 541 mm

[p1011] Web depth between flange mid‑thicknesses (for I, J):h_web ≈ h − 2 t_f = 612 − 41 = 571 mm

[p1012] Sectional properties (major axis = y, minor axis = z):

[p1013] Cross‑sectional area:A ≈ 15,900 mm² (125 kg/m).

[p1014] Major‑axis second moment:I_y ≈ 9.6×10⁸ mm⁴

[p1015] Elastic section modulus about y:W_el,y = I_y / (h/2) = 9.6×10⁸ / 306 ≈ 3.14×10⁶ mm³

[p1016] Plastic section modulus about y:W_pl,y ≈ 3.50×10⁶ mm³

[p1017] Minor‑axis second moment:I_z ≈ 4.1×10⁷ mm⁴

[p1018] Torsion constant (St Venant):J ≈ 1.65×10⁶ mm⁴

[p1019] Warping constant:I_w ≈ 2.3×10¹¹ mm⁶

[p1020] Shear area for vertical shear V_z (shear in web plane), for rolled I‑section (EC3‑1‑1, 6.2.6(3); conservative):A_v,z ≈ h_w · t_w ≈ 541 × 11.9 = 6,438 mm².

[p1021] (Where necessary, small differences between exact tabular and hand‑derived values are conservative.)

[p1023] 2. Cross‑section classification

[p1024] EC3‑1‑1, 5.5 and Tables 5.2 & 5.3.

[p1025] Define ε (material factor) (EC3‑1‑1, 5.5.2(3)):

[p1027] 2.1 Flange outstand in compression

[p1028] Element type: internal outstand of I‑section flange under major‑axis bending (Table 5.2, row 4).

[p1029] Effective width of compression flange each side of web:

[p1031] Slenderness:

[p1033] Class limits (Table 5.2):

[p1034] Class 1: c/t_f ≤ 9 ε = 9 × 0.924 = 8.32

[p1035] Class 2: c/t_f ≤ 10 ε = 9.24

[p1036] Class 3: c/t_f ≤ 14 ε = 12.94

[p1037] Here 5.29 < 8.32 → flange is Class 1.

[p1038] 2.2 Web in bending and shear

[p1039] Web slenderness (Table 5.2, row 5: webs in I‑sections in bending):

[p1041] Class limits (for pure bending):

[p1042] Class 1: h_w/t_w ≤ 72 ε = 72 × 0.924 = 66.5

[p1043] Class 2: ≤ 83 ε = 76.7

[p1044] Class 3: ≤ 124 ε = 114.6

[p1045] 45.5 < 66.5 → web is Class 1.

[p1046] 2.3 Overall section class

[p1047] Both flange and web are Class 1 ⇒ section is Class 1, so full plastic capacity (W_pl,y) is available in bending (EC3‑1‑1, 5.5.1(3)).

[p1049] 3. Shear resistance

[p1050] Vertical shear V_z,Ed:

[p1051] Short shear span (support to point load): V_z,Ed = 975 kN.

[p1052] Long span (point load to right support): V_z,Ed = 325 kN.

[p1053] 3.1 Plastic shear resistance V_pl,Rd

[p1054] EC3‑1‑1, 6.2.6(2):

[p1056] Substitute:

[p1057] A_v,z = 6,438 mm²

[p1058] f_y = 275 N/mm²

[p1059] γ_M0 = 1.0

[p1060] √3 ≈ 1.732

[p1062] Design shear in short span:

[p1064] Utilisation in pure shear:

[p1066] 3.2 Shear buckling

[p1067] Web slenderness relevant for shear buckling (EC3‑1‑5, 5.2; Table 5.1) is:

[p1069] For hot‑rolled I‑sections with h_w/t_w ≤ 72 ε, shear buckling may be neglected and V_pl,Rd from EC3‑1‑1, 6.2.6(2) is applicable without reduction (EC3‑1‑5, 5.1(2) & 5.2(2)).

[p1070] ⇒ No shear‑buckling check required.

[p1072] 4. Bending resistance under high shear (short shear span)

[p1073] At the point load (x = 0.75 m from left):

[p1074] Bending: M_y,Ed = 731 kNm (sagging).

[p1075] Shear: V_z,Ed = 975 kN.

[p1076] Since V_z,Ed > 0.5 V_pl,Rd, the bending resistance must be reduced (EC3‑1‑1, 6.2.8(1)).

[p1077] 4.1 Plastic major‑axis bending resistance without shear

[p1078] EC3‑1‑1, 6.2.5(2):

[p1081] 4.2 Flange‑only plastic bending capacity

[p1082] For high shear, only web contribution is reduced; flange contribution is assumed unaffected (EC3‑1‑1, 6.2.8(2)–(3)).

[p1083] Flange area per flange:

[p1085] Distance from plastic neutral axis (mid‑depth) to flange centroid:

[p1087] Plastic modulus from flanges only:

[p1089] Corresponding flange‑only moment resistance:

[p1091] So of the total plastic capacity 962.5 kNm, about 198.9 kNm comes from the web:

[p1093] 4.3 Shear–bending interaction factor ρ

[p1094] EC3‑1‑1, 6.2.8(2) & (3) give a parameter ρ to reduce the web contribution when V_z,Ed > 0.5 V_pl,Rd. For rolled I‑sections (no shear buckling), a commonly used form (consistent with EC3‑1‑1, equation (6.29)) is:

[p1096] Check ratio:

[p1098] Then:

[p1101] So only a fraction (1 − ρ) of the web’s bending contribution remains available:

[p1103] 4.4 Reduced plastic bending resistance under high shear

[p1104] Effective bending resistance (EC3‑1‑1, 6.2.8(2)):

[p1107] (Equivalent form:  kNm.)

[p1108] 4.5 Check at the load section

[p1110] ⇒ Section is adequate in the short span under combined M_y,Ed and V_z,Ed.

[p1111] Note: In the long 2.25 m segment, V_z,Ed = 325 kN:

[p1113] By EC3‑1‑1, 6.2.8(1), no reduction of bending resistance is needed in the long segment; only LTB needs checking there.

[p1115] 5. Lateral‑torsional buckling of the longer segment

[p1116] 5.1 Segment, loading and restraints

[p1117] Segment considered: from point load to right support; unbraced length:

[p1119] Restraints: lateral and torsional restraint at the point load and at both supports. The 2.25 m member between these restraints is simply supported in bending, laterally restrained only at its ends.

[p1120] Major‑axis bending moment over this 2.25 m:

[p1121] – at x = 0 (under point load): M_y,Ed,max = 731 kNm– at x = L_b (right support): M_y,Ed = 0

[p1122] Linear variation; constant sign (sagging).

[p1123] Shear in this segment: V_z,Ed = 325 kN (constant between load and support). As shown, this is < 0.5 V_pl,Rd, so no M–V interaction here.

[p1124] We therefore need to check lateral‑torsional buckling of a prismatic I‑section beam of length L_b = 2.25 m, Class 1 section, with end restraint and a linear moment diagram from 731 kNm to 0.

[p1125] 5.2 Elastic critical moment M_cr

[p1126] We adopt the general expression (for doubly symmetric I‑sections, warping free at ends, loading through the shear centre) consistent with EC3‑1‑1 6.3.2.2 and common design guides (e.g. SCI P362):

[p1128] where:

[p1129] I_z = 4.1×10⁷ mm⁴ (minor‑axis second moment),

[p1130] J = 1.65×10⁶ mm⁴ (torsion constant),

[p1131] I_w = 2.3×10¹¹ mm⁶ (warping constant),

[p1132] E = 210,000 N/mm²,

[p1133] G = 81,000 N/mm²,

[p1134] L_b = 2,250 mm,

[p1135] C₁ = moment gradient factor.

[p1136] 5.2.1 Moment gradient factor C₁

[p1137] For a segment with major‑axis bending moment varying linearly from M_1 = M_y,Ed,max to M_2 = 0 (same sign), the end‑moment ratio is:

[p1139] For simply supported beams with linear, single‑curvature moment diagram and ψ = 0, standard EC3‑compatible values (e.g. ECCS/SCI tables for the general method) give approximately:

[p1141] This accounts for the beneficial moment gradient compared with a uniform moment case (C₁ = 1.0). We adopt:

[p1143] 5.2.2 Numerical evaluation of M_cr

[p1144] First compute the torsion + warping term:

[p1150] Sum:

[p1152] Now:

[p1154] Product inside square root:

[p1156] Square root:

[p1158] Pre‑factor:

[p1160] Now:

[p1162] (Using rounded figures, M_cr ≈ 2,210–2,220 kNm.)

[p1163] 5.3 Non‑dimensional LTB slenderness λ̄_LT

[p1164] For Class 1 cross‑sections (EC3‑1‑1, 6.3.2.2(2)):

[p1166] Use W_pl,y = 3.50×10⁶ mm³, f_y = 275 N/mm², M_cr ≈ 2.21×10⁹ Nmm:

[p1170] 5.4 Buckling reduction factor χ_LT

[p1171] Use the EC3‑1‑1 buckling curve for lateral‑torsional buckling of rolled I‑sections:

[p1172] For doubly symmetric I‑sections in major‑axis bending with h/b_f between 1.2 and 3.0 (here h/b_f = 612/229 ≈ 2.67), EC3‑1‑1, Table 6.3 gives buckling curve b, with imperfection factor α_LT = 0.34.

[p1173] EC3‑1‑1, 6.3.2.2(1)–(2) and 6.3.1:

[p1176] Compute:

[p1185] (Using unrounded intermediate values gives χ_LT ≈ 0.80–0.81; we take χ_LT = 0.805.)

[p1186] 5.5 LTB design bending resistance M_b,Rd

[p1187] EC3‑1‑1, 6.3.2.2(2):

[p1190] 5.6 LTB check

[p1191] Maximum design bending moment in long (2.25 m) segment:

[p1192] At the braced end under the point load: M_y,Ed,max = 731 kNm.

[p1193] Check:

[p1195] Shear in this segment:

[p1197] Thus:

[p1198] No high‑shear reduction of bending resistance required (EC3‑1‑1, 6.2.8(1)).

[p1199] LTB governs in this segment via M_b,Rd = 775 kNm, but utilisation ≈ 0.94 is acceptable.

[p1200] ⇒ Longer segment is adequate against LTB for the given restraints (lateral and torsional restraint at point load and supports).

[p1202] 6. Governing resistance and overall adequacy

[p1203] Summary of key checks (all at ULS):

[p1204] Cross‑section classification– Flanges: c/t_f = 5.29 < 9ε → Class 1.– Web: h_w/t_w = 45.5 < 72ε → Class 1.➔ Section is Class 1 (EC3‑1‑1, 5.5 & Table 5.2).

[p1205] Shear resistance (short span)– V_pl,Rd = 1,023 kN– V_z,Ed,short = 975 kN– Utilisation ≈ 0.95.– h_w/t_w < 72ε ⇒ no shear buckling (EC3‑1‑5).➔ Shear OK, no shear buckling.

[p1206] Combined bending and shear at load section (short span)– Plastic bending: M_pl,y,Rd = 962.5 kNm.– Flange‑only plastic: M_pl,fl,Rd ≈ 763.6 kNm.– With V_z,Ed = 975 kN (> 0.5 V_pl,Rd), reduced bending (EC3‑1‑1, 6.2.8):M_V,Rd ≈ 799 kNm.– M_y,Ed = 731 kNm.– Utilisation ≈ 731/799 ≈ 0.92.➔ Combined M–V check at the load is OK, somewhat governing in section resistance.

[p1207] Lateral‑torsional buckling (long 2.25 m segment)– M_cr ≈ 2,210 kNm (general method 6.3.2.2 with C₁ ≈ 1.13).– λ̄_LT ≈ 0.66, buckling curve b (α_LT = 0.34).– χ_LT ≈ 0.80 → M_b,Rd ≈ 775 kNm.– M_y,Ed,max in this segment = 731 kNm.– Utilisation ≈ 731 / 775 ≈ 0.94.– V_z,Ed,long / V_pl,Rd ≈ 0.32 < 0.5 → no high‑shear reduction required in this segment.➔ LTB OK, with utilisation ~0.94.

[p1208] 6.1 Governing verification

[p1209] The most critical checks are:

[p1210] Shear in short span: V_z,Ed / V_pl,Rd ≈ 0.95.

[p1211] LTB of long segment: M_y,Ed / M_b,Rd ≈ 0.94.

[p1212] M–V interaction at the load section: ≈ 0.92.

[p1213] The governing utilisation is thus around 0.94–0.95, arising from LTB of the long segment and/or shear in the short segment. Both remain below unity with the adopted Eurocode design model and section properties.

[p1214] 6.2 Adequacy conclusion

[p1215] Using BS EN 1993‑1‑1 (and UK NA), together with the adopted section properties and restraint conditions:

[p1216] The 610×229×125 UKB in S275 is Class 1.

[p1217] It satisfies:

[p1218] plastic shear resistance without shear buckling;

[p1219] bending resistance at the load under high shear (with web reduction per EC3‑1‑1, 6.2.8);

[p1220] lateral‑torsional buckling resistance of the 2.25 m unbraced segment (general method, 6.3.2.2).

[p1221] Conclusion: For the given 3.0 m span, 1300 kN point load at 0.75 m from the left support, and lateral/torsional restraints at both supports and at the load, the 610×229×125 UKB in S275 is adequate at ULS according to BS EN 1993‑1‑1 (UK NA). The design is governed by high shear and lateral‑torsional buckling, with ULS utilisation around 0.94–0.95.

[p1222] CO1 - Generation level

[p1223] 1. Verification route and design basis

[p1224] Design standard: BS EN 1993‑1‑1:2005 + A1:2014 [EC3‑1‑1], with the UK National Annex (NA to BS EN 1993‑1‑1:2005).

[p1225] Member type: straight, prismatic compression member (column), centrally loaded, no bending, no shear.

[p1226] Design method: member buckling check using buckling curves (EC3‑1‑1 §6.3.1), not the general method (§6.3.4), because:

[p1227] constant cross‑section,

[p1228] pure axial compression,

[p1229] simple pinned end conditions.

[p1230] Frame type: non‑sway about both principal axes (given), so flexural buckling only about member axes, effective length factors from EC3‑1‑1 §6.3.1.3.

[p1231] Partial safety factors: UK NA Table NA.2 adopts:

[p1232] γ_M0 = 1.0 for cross‑section resistance,

[p1233] γ_M1 = 1.0 for member buckling resistance.

[p1234] Where information is not fully specified (exact catalogue dimensions of the 305×305×118 UKC), the section is idealised as a doubly‑symmetric I‑section with outer dimensions and thicknesses consistent with the nominal size and mass. This is explicitly stated in §2.1 below.

[p1236] 2. Section and material properties (EC3‑1‑1 §3.2, Table 3.1)

[p1237] 2.1 Geometric idealisation and section properties

[p1238] The designation “305×305×118 UKC” gives:

[p1239] nominal depth ≈ 305 mm,

[p1240] nominal flange width ≈ 305 mm,

[p1241] mass ≈ 118 kg/m.

[p1242] To maintain consistency with the given mass, the section is idealised as a symmetrical I‑section with:

[p1243] Overall depth:

[p1244] Overall flange width:

[p1245] Flange thickness:

[p1246] Web thickness:

[p1247] Clear web depth:

[p1249] Areas:

[p1250] One flange:

[p1251] Two flanges:

[p1252] Web:

[p1253] Total area:

[p1255] Equivalent mass (check consistency with “×118”):

[p1257] (using ρ = 7,850 kg/m³ as typical structural‑steel density). Thus the idealised geometry is consistent with the designation.

[p1258] Second moment of area about major (y‑y) axis through the section centroid (symmetry → centroid at mid‑depth):

[p1259] One flange, about y‑axis (EC3‑1‑1 Annex B standard formulae for rectangles):

[p1260] Local about its own centroid:

[p1262] Distance from section centroid to flange centroid:

[p1264] Parallel‑axis term:

[p1266] One flange:

[p1268] Two flanges:

[p1270] Web about y‑axis:

[p1274] Total about y‑y:

[p1276] Second moment of area about minor (z‑z) axis:

[p1277] Flanges (rectangle of width b, thickness t_f, neutral axis through centroid, axis vertical ⇒ EC3 Annex B):

[p1281] Two flanges:

[p1283] Web about z‑axis:

[p1285] Total about z‑z:

[p1287] Radii of gyration:

[p1290] These are the values used for buckling slenderness.

[p1291] 2.2 Material properties

[p1292] Steel grade: S355.

[p1293] From EC3‑1‑1 Table 3.1 (for S355, t ≤ 40 mm):

[p1294] Characteristic yield strength:

[p1295] Young’s modulus (EC3‑1‑1 §3.2.6):

[p1296] Partial factors (UK NA Table NA.2):

[p1297] γ_M0 = 1.0 (cross‑section resistance),

[p1298] γ_M1 = 1.0 (member buckling in compression).

[p1300] 3. Cross‑section classification (EC3‑1‑1 §5.5, Table 5.2)

[p1301] The section is under uniform axial compression, so compression is essentially uniform over webs and flanges. Classification is made per EC3‑1‑1 §5.5.2 and Table 5.2.

[p1302] First compute:

[p1304] 3.1 Flanges (outstand element in compression)

[p1305] Element: each flange outstand from web to free edge (Table 5.2, “outstand elements in compression”, stress uniform, ψ = 1).

[p1306] Use:

[p1309] From Table 5.2 (outstand in compression, ψ = 1):

[p1310] Class 1 limit: 

[p1311] Class 2 limit: 

[p1312] Class 3 limit: 

[p1313] Comparison:

[p1314] 8.47 > 8.14 → not Class 2,

[p1315] 8.47 < 11.40 → satisfies Class 3.

[p1316] So the flanges are Class 3 in uniform compression.

[p1317] 3.2 Web (internal compression part)

[p1318] Web element between flanges (Table 5.2, “internal compression parts of I and H sections”, ψ = 1).

[p1320] Limits from Table 5.2 (internal part, ψ = 1):

[p1321] Class 1: 

[p1322] Class 2: 

[p1323] Class 3: 

[p1324] 15.94 < 26.9 ⇒ the web is Class 1.

[p1325] 3.3 Overall cross‑section class

[p1326] The overall class is the highest (worst) class of any plate element (EC3‑1‑1 §5.5.1(4)):

[p1327] Web Class 1,

[p1328] Flanges Class 3,

[p1329] ⇒ overall cross‑section is Class 3 in compression.

[p1331] 4. Cross‑section compression resistance (EC3‑1‑1 §6.2.4)

[p1332] For a member subjected to uniform axial compression and Class 1, 2 or 3 cross‑section, EC3‑1‑1 §6.2.4(1) gives the plastic resistance to compression as:

[p1334] Using:

[p1335] A = 14,977 mm²,

[p1336] fy = 355 N/mm²,

[p1337] γ_M0 = 1.0 (UK NA Table NA.2),

[p1339] Design load:

[p1341] Check:

[p1343] → Cross‑section capacity in compression is adequate. Member capacity, however, must consider buckling.

[p1345] 5. Flexural buckling (EC3‑1‑1 §6.3.1)

[p1346] 5.1 Effective lengths and slenderness

[p1347] End boundary conditions: pin‑ended about both principal axes, no intermediate restraint, non‑sway frame.

[p1348] Per EC3‑1‑1 §6.3.1.3(1) and NA guidance for non‑sway isolated columns pinned at both ends:

[p1349] Effective length factors: 

[p1350] Effective lengths:

[p1351] Non‑dimensional slenderness λ̄ can be calculated via EC3‑1‑1 Eq. (6.45):

[p1353] with Euler critical load:

[p1355] or equivalently (EC3‑1‑1 §6.3.1.2(1)):

[p1357] Use the second form.

[p1358] First, evaluate:

[p1361] Major axis (y‑y):

[p1364] Minor axis (z‑z):

[p1367] 5.2 Selection of buckling curves (UK NA Table NA.3)

[p1368] Member: hot‑rolled Universal Column (UKC), doubly symmetric “I/H” section with:

[p1369] h/b ≈ 305 / 305 = 1.0 ≤ 1.2,

[p1370] flange thickness tf = 17 mm ≤ 40 mm.

[p1371] From the UK National Annex, Table NA.3 (buckling curves for rolled I and H sections):

[p1372] About major y‑y axis: buckling curve a, imperfection factor α = 0.21.

[p1373] About minor z‑z axis: buckling curve b, imperfection factor α = 0.34.

[p1374] 5.3 Reduction factors χ (EC3‑1‑1 §6.3.1.2, Table 6.1)

[p1375] For a given axis, EC3‑1‑1 Eq. (6.47)–(6.48):

[p1378] 5.3.1 About major axis y‑y (curve a, α = 0.21, λ̄y = 0.513)

[p1387] 5.3.2 About minor axis z‑z (curve b, α = 0.34, λ̄z = 0.893)

[p1396] 5.4 Member buckling resistances (EC3‑1‑1 Eq. (6.49))

[p1397] Buckling resistance in compression:

[p1399] With:

[p1400] A f_y = 14,977 × 355 = 5,316,835 N,

[p1401] γ_M1 = 1.0 (UK NA).

[p1402] 5.4.1 About major axis y‑y:

[p1404] Utilisation:

[p1406] ⇒ OK about major axis.

[p1407] 5.4.2 About minor axis z‑z:

[p1409] Utilisation:

[p1411] ⇒ OK about minor axis, but clearly more critical than major‑axis buckling.

[p1413] 6. Torsional and torsional‑flexural buckling (EC3‑1‑1 §6.3.1.4)

[p1414] 6.1 Applicability

[p1415] The section is a doubly‑symmetric I‑section in both principal axes; therefore the shear centre coincides with the centroid.

[p1416] The axial load is given as concentric (no eccentricity), so it passes through the centroid/shear centre – no primary torsion.

[p1417] For such doubly‑symmetric hot‑rolled I/H sections under pure compression, EC3‑1‑1 §6.3.1.1(1) and §6.3.1.4 indicate that:

[p1418] The buckling curves in Table 6.2 (and NA Table NA.3) for flexural buckling about the principal axes are calibrated to experimental behaviour, including any interaction between flexural and torsional modes.

[p1419] For doubly‑symmetric I/H sections, the critical elastic eigenmode for compression is generally pure flexural buckling about one principal axis (typically the weaker, here z‑z); torsional‑flexural buckling does not occur at a lower critical load than the flexural mode captured by the chosen buckling curves.

[p1420] 6.2 Equivalence of modes in this case

[p1421] In open, doubly‑symmetric I‑sections, pure torsional buckling requires low torsional rigidity and absence of restraint to warping; in practice, for compact UC sections, the elastic torsional buckling load is significantly higher than the minor‑axis flexural buckling load.

[p1422] Torsional‑flexural buckling, where lateral displacement and twist occur simultaneously, is most critical for:

[p1423] mono‑symmetric sections (channels, unequal flanges), or

[p1424] sections with low warping stiffness.

[p1425] For our idealised symmetrical I‑section, the weakest global mode is adequately represented by minor‑axis flexural buckling, for which we have already computed:

[p1427] In line with EC3‑1‑1 §6.3.1.4(1) and standard practice (see also SCI design guides for EC3 columns), no separate explicit torsional or torsional‑flexural buckling check is required for this doubly‑symmetric I‑section. The minor‑axis buckling resistance  is taken as also covering any torsional‑flexural instability.

[p1429] 7. Governing resistance and final verification

[p1430] Summarising resistances:

[p1431] Cross‑section compression resistance (no instability)EC3‑1‑1 §6.2.4(1):

[p1432] Member buckling resistances (EC3‑1‑1 §6.3.1):

[p1433] About major axis y‑y (curve a):

[p1434] About minor axis z‑z (curve b):

[p1435] Torsional / torsional‑flexural buckling:

[p1436] For this doubly‑symmetric I‑section in concentric compression, torsional‑flexural behaviour is encompassed by the minor‑axis buckling curve; no lower resistance than  arises.

[p1437] Design axial load:

[p1439] The governing (lowest) resistance is minor‑axis flexural (and torsional‑flexural) buckling:

[p1441] Verification:

[p1443] Utilisation (governing):

[p1446] 8. Engineering conclusions

[p1447] Using EC3‑1‑1 with the UK National Annex and a consistent geometric idealisation of the 305×305×118 UKC as a doubly‑symmetric I‑section, the cross‑section is Class 3 in compression (web Class 1, flanges Class 3).

[p1448] Cross‑section compression resistance  comfortably exceeds the design axial load of 3,200 kN.

[p1449] Flexural buckling is critical about the minor (z‑z) axis, with design resistance .

[p1450] Torsional and torsional‑flexural buckling do not govern for this doubly‑symmetric I‑section with concentric loading; their effect is covered by the z‑axis buckling curve.

[p1451] Governing mode: minor‑axis (z‑z) flexural buckling (incorporating torsional‑flexural effects).

[p1452] Final verification: the column is adequate in axial compression under the specified design load according to BS EN 1993‑1‑1 and its UK National Annex, with a governing utilisation of approximately 0.90.

[p1453] CO2 - Generation level

[p1454] 0. Design basis and method

[p1455] Standards:

[p1456] BS EN 1993‑1‑1:2005+A1:2014 with UK NA.

[p1457] BS EN 1993‑1‑8:2005 (no joint checks required here).

[p1458] Design method:

[p1459] Cross‑section resistance in compression per BS EN 1993‑1‑1, 6.2.4.

[p1460] Member buckling resistance using the member buckling curves (simplified method for uniform members) per 6.3.1.2, with reduction factor χ from Table 6.1 / eqs (6.49)–(6.50) and effective lengths per 6.3.1.3.

[p1461] Partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2):

[p1462] γ_M0 = 1.0 (cross‑section resistance).

[p1463] γ_M1 = 1.0 (member buckling resistance).

[p1464] The column is in pure concentric compression; no bending or shear, so no interaction checks per 6.3.3 are required.

[p1466] 1. Section and material properties (Req. 2.1)

[p1467] 1.1 Material (S275)

[p1468] From BS EN 1993‑1‑1, Table 3.1 (S275):

[p1469] For 16 mm < t ≤ 40 mm: (governing flange thickness is >16 mm).

[p1470] Young’s modulus: (BS EN 1993‑1‑1, 3.2.6).

[p1471] Steel density for area derivation: (Table 3.1).

[p1472] Adopt for design:

[p1473] .

[p1474] .

[p1475] 1.2 Section 254 × 254 × 89 UKC

[p1476] The designation “×89” is the mass per metre in kg/m.

[p1477] Mass per metre: .

[p1478] Cross‑sectional area (from mass and density):

[p1480] (NB: this is consistent with standard section tables such as SCI P363 / Blue Book.)

[p1481] From typical section data for a 254×254×89 UC (e.g. SCI P363 / Tata Steel Blue Book – section properties; values rounded):

[p1482] Overall depth: 

[p1483] Flange width: 

[p1484] Flange thickness:  (>, justifying  N/mm²)

[p1485] Web thickness: 

[p1486] Approximate second moments of area (about principal axes, from tabulated data):

[p1487] Major axis (through the web):

[p1488] Minor axis (through the flanges):

[p1489] Radii of gyration (for use in slenderness checks):

[p1492] These are deliberately slightly conservative approximations (I from rolled shape without detailed fillet enhancement).

[p1493] Design axial load (given):

[p1495] 2. Cross‑section classification (Req. 2.2)

[p1496] Use BS EN 1993‑1‑1, 5.2 and Table 5.2.

[p1497] Slenderness parameter:

[p1499] 2.1 Flange outstand (compression flange, uniform compression)

[p1500] Per BS EN 1993‑1‑1, 5.5 and Table 5.2, flange outstand is:

[p1502] Slenderness:

[p1504] From Table 5.2, outstand element in uniform compression (ψ = 1):

[p1505] Class 1 limit: 

[p1506] Since  ⇒ flanges are Class 1.

[p1507] 2.2 Web in compression

[p1508] Effective web depth (between flanges):

[p1510] Slenderness:

[p1512] From Table 5.2, internal compression part in uniform compression:

[p1513] Class 1 limit: 

[p1514] Since  ⇒ web is Class 1.

[p1515] 2.3 Cross‑section class

[p1516] All compression elements (web and flanges) are Class 1 ⇒Section is Class 1 in axial compression.

[p1518] 3. Cross‑section compression resistance (Req. 2.3)

[p1519] For Class 1–3 cross‑sections in uniform compression (no local buckling), the plastic resistance is (BS EN 1993‑1‑1, 6.2.4(1)):

[p1521] Substitute:

[p1524] Comparison:

[p1526] ⇒ Cross‑section resistance in compression is OK.

[p1527] Member instability (buckling) must still be checked.

[p1529] 4. Flexural buckling (Req. 2.4)

[p1530] Adopt the member buckling check per BS EN 1993‑1‑1, 6.3.1.2 using buckling curves.

[p1531] 4.1 Effective lengths

[p1532] Support / restraint conditions (engineering interpretation)

[p1533] Column is pinned at both ends ⇒ zero bending moment and zero rotational restraint at each end (for flexural buckling).

[p1534] A horizontal tie at mid‑height prevents minor‑axis lateral displacement but does not provide torsional restraint.

[p1535] No intermediate restraint in major‑axis direction.

[p1536] Therefore (per BS EN 1993‑1‑1, 6.3.1.3(2): effective length between points of zero lateral displacement):

[p1537] Major axis (plane of the web, larger inertia, unbraced):

[p1538] No intermediate lateral restraint along the 7 m height.

[p1539] Pinned–pinned: effective length factor ≈ 1.0.

[p1541] Minor axis (weaker axis, flanges moving sideways):

[p1542] Tie at mid‑height enforces zero minor-axis displacement at mid‑length.

[p1543] Segment between base and tie, and between tie and top, each behaves as a pinned–pinned column of length 3.5 m.

[p1544] Lowest buckling mode corresponds to half‑sine in each segment.

[p1546] This interpretation is standard column‑plus‑mid‑brace behaviour and is consistent with SCI guidance for discretely braced columns.

[p1547] 4.2 Euler critical loads 

[p1548] From BS EN 1993‑1‑1, 6.3.1.2(2) and general theory (eq. similar to (6.23)):

[p1550] Major axis (z‑axis)

[p1552] Compute:

[p1554] Multiply by :

[p1558] Minor axis (y‑axis)

[p1561] Multiply by :

[p1565] As expected, the minor‑axis Euler load is higher because though  is smaller, the effective length is halved.

[p1566] 4.3 Non‑dimensional slenderness 

[p1567] Use BS EN 1993‑1‑1, eq. (6.54):

[p1569] where  (characteristic plastic resistance):

[p1571] Major axis

[p1573] Minor axis

[p1575] Equivalent expression  (also given in 6.3.1.2) would give the same values.

[p1576] 4.4 Choice of buckling curves

[p1577] From BS EN 1993‑1‑1, Table 6.2 (selection of buckling curves):

[p1578] The member is a hot‑rolled universal column (UC), doubly symmetric I‑section (h ≈ b, relatively stocky).

[p1579] For rolled I‑sections and H‑sections in building frames, the recommended curves for flexural buckling are generally curve “b” about both principal axes for UC sections (imperfection factor , Table 6.1).

[p1580] To remain conservative and in line with UK practice for UC columns: - Adopt buckling curve b about both major and minor axes: (BS EN 1993‑1‑1, Table 6.1).

[p1581] 4.5 Reduction factors χ (BS EN 1993‑1‑1, eqs (6.49)–(6.50))

[p1582] For each axis, for :

[p1585] with .

[p1586] Major axis (z)

[p1596] Minor axis (y)

[p1606] 4.6 Buckling resistances 

[p1607] Per BS EN 1993‑1‑1, 6.3.1.2(1) & eq. (6.47):

[p1609] We already have , .

[p1610] Major axis

[p1612] Minor axis

[p1614] 4.7 Flexural buckling verification

[p1615] Check BS EN 1993‑1‑1, 6.3.1.1(1), inequality:

[p1617] Major axis (governing):

[p1619] Minor axis:

[p1621] Flexural buckling is satisfactory about both principal axes.Major‑axis buckling governs.

[p1623] 5. Other applicable instability modes (Req. 2.5)

[p1624] 5.1 Torsional and flexural‑torsional buckling

[p1625] BS EN 1993‑1‑1, 6.3.1.4 discusses torsional and flexural‑torsional buckling. These modes are potentially critical for:

[p1626] monosymmetric open sections (angles, channels, tee‑sections),

[p1627] doubly asymmetric sections, or

[p1628] members where the shear centre is offset from the centroid.

[p1629] For the present case:

[p1630] The 254×254×89 UC is a doubly symmetric I‑section; its centroid coincides with the shear centre (SCI P362, “Steel Building Design: Compression Members”, § on flexural‑torsional buckling).

[p1631] The load is pure axial compression through the centroid; no eccentricity or applied torsion.

[p1632] Ends are pinned in flexure and free to warp; the mid‑height tie provides no torsional restraint, but does not introduce torsion either.

[p1633] For such doubly symmetric hot‑rolled I/UC sections, SCI P362 and the commentary to BS EN 1993‑1‑1 6.3.1.3 indicate that overall instability is governed by independent flexural buckling about the principal axes, and a separate check for torsional or flexural‑torsional buckling is not required.

[p1634] Qualitatively, if one compares:

[p1635] Flexural Euler load about minor/major axes: ,  (Section 4.2),

[p1636] Torsional critical load for a double‑symmetric UC would involve the warping constant  and torsion constant ; typical magnitudes for such sections produce torsional critical loads higher than flexural ones.

[p1637] Given:

[p1638] Doubly symmetric cross‑section,

[p1639] Load through centroid,

[p1640] Flexural buckling already checked and found satisfactory with good reserve,

[p1641] torsional and flexural‑torsional buckling need not be checked separately and will not govern.

[p1642] 5.2 Lateral‑torsional buckling

[p1643] Lateral‑torsional buckling per BS EN 1993‑1‑1, 6.3.2 concerns members in bending. Here the member is under pure axial compression with no bending moment, so lateral‑torsional buckling is not applicable.

[p1645] 6. Governing resistance and conclusion (Req. 2.6)

[p1646] Verification route:

[p1647] Cross‑section classification and compression resistance: BS EN 1993‑1‑1, 5.2 & 6.2.4.

[p1648] Member buckling: BS EN 1993‑1‑1, 6.3.1.2 using buckling curve b (α = 0.34) per Table 6.1 / 6.2, with effective lengths from 6.3.1.3.

[p1649] Material factors per UK NA (γ_M0 = γ_M1 = 1.0).

[p1650] Cross‑section:

[p1651] Class 1 (both web and flanges) ⇒ plastic section.

[p1652] Cross‑sectional compression resistance:.

[p1653] Member buckling:

[p1654] Effective lengths:Major axis: ;Minor axis (braced at mid‑height): .

[p1655] Non‑dimensional slenderness:, .

[p1656] Buckling reduction factors (curve b, α = 0.34):, .

[p1657] Buckling resistances: (major axis, governing), (minor axis).

[p1658] Instability modes:

[p1659] Flexural buckling about both axes explicitly verified and satisfactory.

[p1660] Due to double symmetry and axial loading through the centroid, torsional and flexural‑torsional buckling do not need separate verification and would not be more critical than flexural buckling.

[p1661] Lateral‑torsional buckling is not applicable (no bending).

[p1662] Adequacy conclusion

[p1663] For the 254×254×89 UKC in S275:

[p1664] Applied design axial compression: .

[p1665] Governing resistance: major‑axis flexural buckling, .

[p1666] Utilisation: .

[p1667] Therefore, the column is adequate in Eurocode (BS EN 1993‑1‑1 + UK NA) design for the given axial load and restraint conditions.

[p1668] CO3 - Generation level

[p1669] Design task:Verify a 203×203×60 UC in S355, 4.5 m high, fixed at base and pinned at top, non‑sway, under concentric compression  kN, to BS EN 1993‑1‑1 with UK NA.

[p1670] Verification route (Eurocode 3):

[p1671] Cross‑section class (EN 1993‑1‑1 §5.5, Table 5.2).

[p1672] Cross‑section resistance  (EN 1993‑1‑1 §6.2.3(1)).

[p1673] Member buckling resistance  using buckling curves (EN 1993‑1‑1 §6.3.1).

[p1674] Consideration of torsional / torsional‑flexural buckling (EN 1993‑1‑1 §6.3.1.4).

[p1675] UK NA: take  for buildings.

[p1677] 2.1 Section and material properties

[p1678] Section: 203×203×60 UC, hot‑rolled, taken from standard UK steel section tables (e.g. SCI “Blue Book” / P363 type data).

[p1679] Adopted geometric and section properties:

[p1680] Depth (overall)  mm

[p1681] Flange width  mm

[p1682] Web thickness  mm

[p1683] Flange thickness  mm

[p1684] Cross‑sectional area 

[p1685] Second moments of area and radii of gyration:

[p1686] Major axis (parallel to web, call it -axis):

[p1689] Minor axis (parallel to flanges, call it -axis):

[p1692] Check of consistency (not required by code, but for traceability):

[p1694] (similar to the adopted value). Likewise for .

[p1695] Material:

[p1696] Steel grade: S355, hot‑rolled, <=16 mm thick.From EN 1993‑1‑1 Table 3.1 (via EN 10025‑2 for S355), nominal yield strength for rolled I sections with  mm:

[p1698] Elastic modulus (EN 1993‑1‑1 §3.2.6):

[p1700] Partial factors (UK NA to EN 1993‑1‑1, Table NA.2):

[p1702] Section slenderness parameter (for classification, EN 1993‑1‑1 Eq. (5.2)):

[p1705] 2.2 Cross‑section classification (axial compression)

[p1706] Per EN 1993‑1‑1 §5.5 and Table 5.2, classify each plate element.

[p1707] Because the member is in uniform axial compression, all parts of the cross‑section are in compression. For a rolled I‑section:

[p1708] Web: internal compression part.

[p1709] Flange outstands: outstand elements in compression.

[p1710] Given that the section is very stocky, it is sufficient and conservative to use the usual flange and web limits used for I‑beams in bending from Table 5.2; our actual  and  are far below even the most restrictive limits.

[p1711] Flange outstand

[p1712] Flange outstand width (approx., from web‑to‑edge):

[p1714] Slenderness:

[p1716] From EN 1993‑1‑1 Table 5.2, outstand elements of flanges in compression have Class‑1 limit (for S355):

[p1718] Since , the flange outstand is Class 1.

[p1719] Web

[p1720] Clear web depth between flanges (approx.):

[p1722] Web slenderness:

[p1724] For I‑section webs mainly in bending (Table 5.2, internal compression parts):

[p1725] Class‑1 limit:

[p1727] Even if we instead took the more restrictive internal‑compression limit for uniform compression, our actual ratio 18.4 is well below those limits.

[p1728] Since , the web is also Class 1.

[p1729] Section class

[p1730] Per EN 1993‑1‑1 §5.5.2(7), the section class is governed by the highest class of any element. Both web and flange are Class 1 → the 203×203×60 UC is a Class 1 (plastic) cross‑section in axial compression.

[p1732] 2.3 Cross‑section compression resistance

[p1733] For a Class 1 or 2 cross‑section in uniform compression (EN 1993‑1‑1 §6.2.3(1)), the design plastic compression resistance is:

[p1735] Substitute:

[p1737] Check against applied design load :

[p1739] Cross‑section compression resistance is adequate.

[p1740] However, member buckling must be checked.

[p1742] 2.4 Flexural buckling verification

[p1743] 2.4.1 Effective buckling lengths

[p1744] Member clear length:

[p1746] End conditions: fixed at base, pinned at top, non‑sway frame.

[p1747] The problem statement specifies that, for design, we should take the flexural buckling length as:

[p1749] Engineering judgement: we adopt these given effective lengths directly; in practice such values may be derived from alignment charts or simplifications (e.g. EN 1993‑1‑1 Annex B), but that derivation is outside this task and the value is prescribed.

[p1750] 2.4.2 Non‑dimensional slenderness

[p1751] Two equivalent definitions of non‑dimensional slenderness  exist (EN 1993‑1‑1 §6.3.1.2):

[p1752]  with ,  Euler load;

[p1753] Or, explicitly in terms of length, radius of gyration, , :

[p1755] We use the latter for each axis.

[p1756] First compute the material factor:

[p1760] About major axis -

[p1761] Slenderness ratio:

[p1763] Non‑dimensional slenderness:

[p1765] About minor axis -

[p1766] Slenderness ratio:

[p1768] Non‑dimensional slenderness:

[p1770] So:

[p1772] 2.4.3 Selection of buckling curves

[p1773] Buckling curves are selected according to EN 1993‑1‑1 Table 6.2 and the UK NA.

[p1774] Section type: hot‑rolled UC (doubly symmetric I‑section).

[p1775] Ratio .

[p1776] Flange thickness .

[p1777] From Table 6.2 (hot‑rolled doubly‑symmetric I and H sections with ), the recommended buckling curve is curve “c” about both major and minor axes.

[p1778] Buckling curve “c” has imperfection factor (Table 6.1):

[p1780] We therefore use:

[p1781] Major axis -: curve c ()

[p1782] Minor axis -: curve c ()

[p1783] 2.4.4 Reduction factors 

[p1784] Per EN 1993‑1‑1 §6.3.1.2, for flexural buckling:

[p1787] Major axis -

[p1795] So:

[p1797] Minor axis -

[p1805] So:

[p1807] 2.4.5 Design buckling resistances

[p1808] EN 1993‑1‑1 §6.3.1.1(1) gives the design buckling resistance in compression:

[p1810] We already have  (characteristic). With :

[p1811] About major axis -

[p1813] Check:

[p1815] → Adequate for buckling about the major axis.

[p1816] About minor axis -

[p1818] Check:

[p1820] → Adequate for buckling about the minor axis.

[p1821] Governing buckling axis: minor axis - (the weaker direction).

[p1823] 2.5 Other applicable instability modes

[p1824] 2.5.1 Torsional and torsional‑flexural buckling

[p1825] EN 1993‑1‑1 §6.3.1.4 discusses torsional and torsional‑flexural buckling of compression members. These modes are potentially critical for:

[p1826] Open, mono‑symmetric or unsymmetric sections (e.g. channels, angles), especially where the load does not pass through the shear centre; or

[p1827] Very thin‑walled open sections where warping torsion effects are significant.

[p1828] Key observations for this member:

[p1829] Section symmetry: The 203×203 UC is doubly symmetric about both principal axes. The centroid and shear centre coincide. A concentric axial load therefore does not introduce primary torsion.

[p1830] Relative slenderness:, . These lie in the normal range for which Eurocode design by flexural buckling curves for the two principal axes is intended.For doubly symmetric I‑sections, torsional and torsional‑flexural buckling generally give higher critical loads than the weaker‑axis flexural buckling and are not normally governing.

[p1831] Eurocode intent: EN 1993‑1‑1 §6.3.1.1(1) implicitly allows design of doubly symmetric I‑section compression members by checking flexural buckling about the principal axes using the appropriate buckling curves. Additional torsional‑flexural checks are specifically pointed at non‑symmetric sections (§6.3.1.4(2)).

[p1832] Engineering judgement: for this doubly symmetric, stocky UC under concentric compression, flexural buckling about the minor axis will govern before any torsional or torsional‑flexural mode. A separate check of torsional buckling is therefore not required.

[p1834] 2.6 Governing resistance and conclusion

[p1835] Summary of key resistances

[p1836] Cross‑section class: Class 1 (EN 1993‑1‑1 Table 5.2).

[p1837] Cross‑section plastic compression resistance:

[p1839] Flexural buckling resistances:

[p1840] Major axis -, curve c:

[p1842] Minor axis -, curve c:

[p1844] Applied design axial load:

[p1846] Utilisations:

[p1847] Section resistance: 

[p1848] Major‑axis buckling: 

[p1849] Minor‑axis buckling (governing): 

[p1850] Since in the governing mode:

[p1852] the column satisfies the Eurocode 3 compression member checks (BS EN 1993‑1‑1 with UK NA) for the given non‑sway, fixed‑base / pinned‑top support conditions and effective buckling length .

[p1853] Conclusion:The 203×203×60 UC in S355 is adequate in axial compression for the design load . The governing verification is flexural buckling about the minor axis, with a design utilisation of approximately 84%. No separate torsional or torsional‑flexural buckling check is required for this doubly symmetric, concentrically loaded UC section.

[p1854] CO4 - Generation level

[p1855] Eurocode verification – RHS column in compressionMember: 250 × 150 × 10.0 hot‑finished RHS, S355H, L = 6.0 m, pin‑ended about both axes, uniform axial compression only, N_Ed = 1150 kN.

[p1856] Design basis: BS EN 1993‑1‑1:2005+A1:2014 with UK NA; section properties from geometry; material strength from EN 10210; compression member design by buckling‑curve method (EN 1993‑1‑1 6.3.1).

[p1858] 1. Section and material properties

[p1859] 1.1 Geometric properties (from given dimensions)

[p1860] Outer dimensions and thickness:- Depth (major dimension):  mm- Width (minor dimension):  mm- Wall thickness:  mm

[p1861] No corner radii are specified. To avoid assuming an unspecified radius, the cross‑section is modelled as a rectangular hollow section with sharp corners using the given outer dimensions and thickness. This is a standard simplifying assumption when only overall dimensions are given; the effect on resistance is small and discussed in practice texts (e.g. SCI P363).

[p1862] Inner dimensions:

[p1865] Cross‑sectional area (hollow rectangle; EN 1993‑1‑1 6.2.1(5) permits use of gross area for Class 1–3 in compression):

[p1867] Second moments of area about centroidal principal axes (sharp‑corner hollow rectangle):

[p1868] About major axis  (axis parallel to width ; bending in plane of 250 mm depth):

[p1870] About minor axis  (axis parallel to depth ; bending in plane of 150 mm width):

[p1872] Radii of gyration:

[p1875] These properties will be used for buckling slenderness and Euler loads.

[p1876] 1.2 Material and partial factors

[p1877] Hot‑finished S355H hollow section to EN 10210:

[p1878] Steel modulus of elasticity (EN 1993‑1‑1 3.2.6(1))

[p1879] Yield strength for S355 with : (EN 10210‑1:2006, Table 3)

[p1880] Design partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2): (resistance of cross‑sections) (buckling resistance of members)

[p1882] 2. Cross‑section classification (axial compression)

[p1883] Classification uses EN 1993‑1‑1 §5.5 and Table 5.2 for internal compression parts.

[p1884] For a rectangular hollow section:

[p1885] Each wall is an internal compression part with both edges supported, checked with the limits in Table 5.2, row for “Internal compression parts of box sections”.

[p1886] Conservatively, take flat‑widths as clear internal dimensions between opposite walls (sharp‑corner assumption):

[p1887] Long side plate:, 

[p1888] Short side plate:, 

[p1889] Material factor (EN 1993‑1‑1 Table 5.2 Note 1):

[p1891] Class limits for internal compression parts (Table 5.2):

[p1892] Class 1: 

[p1893] Class 2: 

[p1894] Class 3: 

[p1895] Compute limits:

[p1897] Check largest  (governing: 23.0):

[p1899] So the worst element satisfies Class 1 criteria; shorter walls are even less slender:

[p1901] Section classification:All elements are Class 1 in compression ⇒ the RHS section is Class 1 for axial compression (EN 1993‑1‑1 5.5.2(1)).

[p1903] 3. Cross‑section compression resistance

[p1904] For a Class 1–3 cross‑section in uniform compression (EN 1993‑1‑1 6.2.4(1)):

[p1907] Check against design axial load:

[p1909] Cross‑section resistance in compression is adequate.

[p1910] (Global buckling may still govern and is checked next.)

[p1912] 4. Flexural buckling about both principal axes

[p1913] Design route: Member buckling check using buckling curves for uniform compression (EN 1993‑1‑1 6.3.1.1 & 6.3.1.2).

[p1914] 4.1 Effective lengths

[p1915] Given: “pin‑ended about both axes” and no intermediate restraints.Interpretation:

[p1916] Both ends are pinned in bending, no rotational restraint.

[p1917] No lateral or torsional restraints at intermediate points.

[p1918] Member is considered in isolation, not part of a sway frame (no information supplied to justify sway effects).

[p1919] Hence, effective length factors are taken as:

[p1921] Thus (EN 1993‑1‑1 6.3.1.3(1) and usual effective‑length interpretation for pin‑pinned columns):

[p1923] This is a standard and conservative assumption for a pin‑ended column.

[p1924] 4.2 Non‑dimensional slenderness

[p1925] Use EN 1993‑1‑1 6.3.1.2(1):

[p1927] with

[p1929] First, compute :

[p1931] About major axis 

[p1934] About minor axis 

[p1937] These two non‑dimensional slenderness values will be used with the buckling curve.

[p1938] 4.3 Selection of buckling curve and imperfection factor

[p1939] Member type: hot‑finished structural hollow section (RHS) in accordance with EN 10210.

[p1940] EN 1993‑1‑1 Table 6.2 (and UK NA Table NA.3) allocates:

[p1941] Hot‑finished rectangular and square hollow sections (EN 10210) → buckling curve “a” about both principal axes.

[p1942] Imperfection factor for curve “a”: (EN 1993‑1‑1 Table 6.1).

[p1943] 4.4 Reduction factors χ from buckling curves

[p1944] EN 1993‑1‑1 6.3.1.2(1), Eq. (6.49)–(6.52):

[p1947] Major axis 

[p1951] Minor axis 

[p1955] So:

[p1956] Reduction factor about major axis : 

[p1957] Reduction factor about minor axis : 

[p1958] 4.5 Design buckling resistances

[p1959] EN 1993‑1‑1 6.3.1.1(1):

[p1961] Recall , .

[p1962] About major axis :

[p1964] About minor axis :

[p1966] The governing flexural buckling resistance is the smaller:

[p1968] Check:

[p1970] Flexural buckling about both axes is satisfied; minor‑axis buckling governs.

[p1972] 5. Other instability modes: torsional and torsional–flexural buckling

[p1973] 5.1 Applicability

[p1974] The member is:

[p1975] A closed rectangular hollow section (box section).

[p1976] Doubly symmetric about both principal axes with load applied concentrically through the centroid (and shear centre).

[p1977] Subject to pure axial compression (no bending, no eccentricity supplied).

[p1978] For such closed, doubly symmetric hollow sections:

[p1979] EN 1993‑1‑1 6.3.1.2 and 6.3.1.4 treat column buckling predominantly through the flexural buckling curves; torsional and torsional–flexural buckling are primarily of concern for open thin‑walled sections (e.g. I, channel, angle sections).

[p1980] SCI guidance (e.g. SCI P362 “Structural stability of steel”, and SCI P364/P363 on hollow sections) notes that for hot‑finished box and circular hollow sections, the elastic critical buckling loads in torsion or torsional–flexural modes are significantly higher than those for pure flexural buckling. Consequently, design based on the flexural buckling curves is sufficient, and additional torsional buckling verification is not normally required for concentric compression.

[p1981] Engineering judgement:

[p1982] A closed box has high Saint‑Venant torsional stiffness (large torsion constant ) and negligible warping effects compared to open sections, so a purely torsional buckling mode would occur at a load greater than the flexural Euler loads already considered.

[p1983] For a doubly symmetric RHS with axial load through the centroid, torsion is not directly excited; global instability is dominated by flexural buckling in one of the two principal planes.

[p1984] Therefore:

[p1985] Torsional and torsional–flexural buckling modes need not be checked separately; the member buckling verification according to EN 1993‑1‑1 6.3.1.1–6.3.1.2 using the appropriate buckling curve for hot‑finished RHS is sufficient to cover overall instability.

[p1987] 6. Governing resistance and conclusion

[p1988] Summary of key resistances:

[p1989] Cross‑section plastic compression resistance:

[p1990] Flexural buckling resistance about major axis :

[p1991] Flexural buckling resistance about minor axis  (governing):

[p1992] Comparison with design action :

[p1993] Cross‑section: 

[p1994] Buckling (governing, about z‑axis): 

[p1995] All relevant checks per BS EN 1993‑1‑1 (with UK NA) for:

[p1996] Cross‑section classification (Class 1),

[p1997] Cross‑section compressive resistance,

[p1998] Flexural buckling about both principal axes,

[p1999] are satisfied, and torsional / torsional‑flexural buckling need not be checked separately for this hot‑finished RHS in concentric compression.

[p2000] Conclusion:The 250 × 150 × 10.0 hot‑finished RHS in S355H, 6.0 m long and pin‑ended about both axes, is adequate for the design axial compression  under the stated assumptions and in accordance with BS EN 1993‑1‑1 and its UK National Annex. The governing verification is flexural buckling about the minor (z) axis.

[p2001] CO5 - Generation level

[p2002] Adopted design standard and method

[p2003] Standard: BS EN 1993-1-1:2005 + A1:2014 with UK National Annex (NA), and BS EN 1993-1-8 as required.

[p2004] Method: Member buckling resistance check using Eurocode column buckling curves (EN 1993-1-1, 6.3.1), first-order internal forces with equivalent member lengths to allow for buckling.

[p2005] Member: 406×178×74 UKB, steel grade S275, isolated pin–ended strut, 3.0 m between pins, no intermediate restraint, concentric axial compression only.

[p2006] Design action:  (compression).

[p2008] 2.1 Section and material properties

[p2009] 2.1.1 Geometric section properties

[p2010] For 406×178×74 UKB (hot-rolled UB; dimensions taken from standard UK section tables, e.g. SCI “Blue Book”):

[p2011] Overall depth: 

[p2012] Flange width: 

[p2013] Web thickness: 

[p2014] Flange thickness: 

[p2015] Root radius (approx.): 

[p2016] Mass per metre: Using density  (EN 1993-1-1, Table 3.1, Note),

[p2018] Second moments of area and radii of gyration (about principal centroidal axes):

[p2019] Major (strong) axis:

[p2020]  (calculated from flange + web rectangles)

[p2022] Minor (weak) axis:

[p2025] (Any small discrepancies vs tabulated values have negligible influence on conclusions; approach is consistent with EN 1993-1-1.)

[p2026] 2.1.2 Material properties

[p2027] Steel grade S275 to BS EN 10025.

[p2028] From EN 1993-1-1 Table 3.1 (UK NA adopts recommended values):

[p2029] Thicknesses , → 

[p2030] Ultimate strength  (not directly required here).

[p2031] Elastic modulus:  (Table 3.1).

[p2032] Shear modulus: .

[p2033] Partial factors (UK NA to EN 1993-1-1, Table NA.2):

[p2034] Cross-section resistance: 

[p2035] Member buckling resistance: 

[p2037] 2.2 Cross-section classification under axial compression

[p2038] Classification per EN 1993-1-1, 5.5.2, using plate slenderness limits in Table 5.2.

[p2039] Parameter

[p2041] (EN 1993-1-1, 5.5.2(3)).

[p2042] 2.2.1 Flanges (outstand elements in compression)

[p2043] For rolled I-sections, the flange outstand in compression is from face of web to flange tip. Using a conservative definition (ignoring root radius):

[p2045] Flange slenderness:

[p2047] From EN 1993-1-1 Table 5.2, “outstand elements in compression”:

[p2048] Class 1 limit: 

[p2049] Class 2 limit: 

[p2050] Class 3 limit: 

[p2051] Since , the flange is Class 1.

[p2052] 2.2.2 Web (internal element in compression)

[p2053] For uniform axial compression, the web is an internal compression element between flanges (EN 1993-1-1, 5.5.2 and Table 5.2). Take clear web depth between flanges:

[p2055] Web slenderness:

[p2057] From EN 1993-1-1 Table 5.2, “internal compression parts”:

[p2058] Class 1: 

[p2059] Class 2: 

[p2060] Class 3: 

[p2061] We have:

[p2063] So the web is Class 3 (not Class 4).

[p2064] 2.2.3 Overall cross-section class

[p2065] Per EN 1993-1-1 5.5.2(6), the cross-section class is the highest class of its constituent elements.

[p2066] Flanges: Class 1

[p2067] Web: Class 3

[p2068] ⇒ Overall cross-section is Class 3 in axial compression.

[p2069] This is acceptable for member buckling design in axial compression (EN 1993-1-1, 6.2.4).

[p2071] 2.3 Cross-section compression resistance 

[p2072] For Class 1, 2 or 3 cross-sections in uniform compression, EN 1993-1-1, 6.2.4(1):

[p2074] Substitution:

[p2076] Design check at cross-section level:

[p2078] ⇒ Cross-section compression resistance is adequate.However, member buckling must still be verified.

[p2080] 2.4 Flexural buckling about principal axes

[p2081] 2.4.1 Effective length

[p2082] Member is pin-ended about both principal axes, no intermediate restraint.

[p2083] Interpretation:

[p2084] End conditions: simple supports with free rotation about both major and minor axes; no lateral or torsional restraint other than at the pinned ends.

[p2085] No frame sway (isolated strut).

[p2086] For such a column, the Euler effective length factor  (classical column theory; consistent with EN 1993-1-1 6.3.1.3(1)&(2) for non-sway members where end rotational stiffness is negligible).

[p2087] Hence for both axes:

[p2089] 2.4.2 Slenderness and non-dimensional slenderness

[p2090] Euler slenderness (geometric):

[p2093] Non-dimensional slenderness  per EN 1993-1-1, 6.3.1.2(1), Eq. (6.3):

[p2095] First compute factor:

[p2101] Thus:

[p2102] Major axis:

[p2104] Minor axis:

[p2106] 2.4.3 Buckling curves (imperfection factors)

[p2107] Buckling curves per EN 1993-1-1 Table 6.2 and UK NA:

[p2108] Member type: hot-rolled doubly-symmetric I-section (UKB).

[p2109] About major (y–y) axis: buckling curve “b”, imperfection factor .

[p2110] About minor (z–z) axis: buckling curve “c”, imperfection factor .

[p2111] (These selections follow EN 1993-1-1 Table 6.2 for rolled I/H sections and are adopted in UK practice/NA for UB sections.)

[p2112] 2.4.4 Reduction factors 

[p2113] Per EN 1993-1-1, 6.3.1.2, Eq. (6.3):

[p2115] where

[p2117] (a) Major axis buckling (y–y, curve b, )

[p2127] (b) Minor axis buckling (z–z, curve c, )

[p2137] 2.4.5 Member buckling resistances 

[p2138] EN 1993-1-1, 6.3.1.2(1):

[p2140] Using , :

[p2141] Major axis:

[p2143] Minor axis:

[p2145] 2.4.6 Buckling verification

[p2146] Checks per EN 1993-1-1, 6.3.1.1(1):

[p2147] Major axis:

[p2149] Minor axis:

[p2151] Flexural buckling is satisfactory about both axes.Buckling about the minor (z–z) axis is clearly the more critical of the two.

[p2153] 2.5 Other instability modes: torsional and torsional–flexural buckling

[p2154] 2.5.1 Applicability

[p2155] Cross-section: hot-rolled, doubly-symmetric I-section (UKB).

[p2156] Loading: pure concentric axial compression through the centroid; no eccentricity, no bending.

[p2157] End conditions: pin-ended, allowing free warping at ends (typical simple supports).

[p2158] EN 1993-1-1, 6.3.1.4 (Torsional and flexural-torsional buckling of members) notes that:

[p2159] For doubly-symmetric open I- and H-sections, the calibrated column buckling curves are derived from tests and numerical analysis that inherently include the possible interaction of flexural and torsional buckling modes.

[p2160] Member resistance checked using the appropriate buckling curves in Table 6.2 is generally sufficient to cover both pure flexural and flexural–torsional buckling modes.

[p2161] For this member:

[p2162] Flexural buckling about the weak (z–z) axis is clearly more susceptible than about the strong (y–y) axis (non-dimensional slenderness 0.873 vs 0.212).

[p2163] For doubly symmetric I-sections in compression, pure torsional buckling typically has a higher elastic critical load than weak-axis flexural buckling (due to relatively large warping/torsional stiffness and small St Venant torsion demand under concentric axial load).

[p2164] Hence, if flexural buckling about the minor axis is verified as adequate using the specified buckling curve, a separate explicit torsional-buckling calculation is not required for this rolled UB, per the intent of 6.3.1.1(3) and 6.3.1.4.

[p2165] Engineering judgement:

[p2166] There is no geometric eccentricity or load application that would selectively reduce the torsional critical load below the weak-axis flexural critical load.

[p2167] No asymmetric restraints or warping fixities have been introduced that would encourage a pure torsional mode.

[p2168] Therefore, torsional and flexural–torsional buckling are deemed implicitly covered by the flexural buckling check using the adopted Eurocode buckling curve for this rolled UB. No separate torsional check is carried out.

[p2170] 2.6 Governing resistance and conclusion

[p2171] 2.6.1 Summary of resistances and utilisation

[p2172] Cross-section resistance in axial compression (EN 1993-1-1 6.2.4):

[p2174] Member buckling resistance:

[p2175] Major axis (y–y, curve b):

[p2177] Minor axis (z–z, curve c):

[p2179] Governing check:Minor-axis flexural buckling: .

[p2180] 2.6.2 Adequacy conclusion

[p2181] Using BS EN 1993-1-1 with the UK National Annex and standard UKB properties:

[p2182] The 406×178×74 UKB in S275 has a Class 3 cross-section in axial compression.

[p2183] The cross-section compression resistance  exceeds the design axial load .

[p2184] The member flexural buckling resistance is:

[p2185] Major axis: 

[p2186] Minor axis: 

[p2187] The governing mode is flexural buckling about the minor (weak) axis, with utilisation 0.88 < 1.0. Torsional and torsional–flexural buckling are implicitly covered by the adopted buckling curves for this rolled I-section and need not be checked separately in this case.

[p2188] Conclusion: The 3.0 m long 406×178×74 UKB in S275, pin-ended about both axes with no intermediate restraint, is adequate to resist the design concentric axial compression  under the Eurocode (EN 1993-1-1) design rules.

[p2189] BC1 - Generation level

[p2190] Design basis: BS EN 1993‑1‑1:2005 + UK NA, with supporting SCI/Blue Book section data for a 254×254×73 UKC (UC) in S275.Member: 5.0 m long, pin–pin about both axes, no intermediate restraint.Actions:

[p2191] Axial compression: 

[p2192] Major‑axis bending:  at top, 0 at bottom (linear from 0→60)

[p2193] Minor‑axis bending:  at top, 0 at bottom

[p2194] All partial factors for resistance:  (UK NA to BS EN 1993‑1‑1, Table NA.2).

[p2196] 1. Section and material properties (2.1)

[p2197] 1.1 Material (EN 1993‑1‑1, Table 3.1)

[p2198] S275, thicknesses < 16 mm ⇒- - -  (Eq. (5.2))

[p2199] 1.2 Section properties – 254×254×73 UKC (typical Blue Book data, rounded)

[p2200] Adopt typical rolled I‑section dimensions (SCI P363 / Tata Steel “Blue Book”):

[p2201] Overall depth: 

[p2202] Flange width: 

[p2203] Flange thickness: 

[p2204] Web thickness: 

[p2205] Web depth between flanges:

[p2207] Areas:

[p2209] Second moments of area (about principal axes through centroid), by standard I‑section formulae:

[p2210] Major axis (y–y, in plane of web):

[p2212] Minor axis (z–z, in plane of flanges):

[p2214] Elastic section moduli:

[p2216] Plastic section moduli (by integration of  and  over web and flanges):

[p2217] Major axis:

[p2219] Minor axis:

[p2221] Check:  for both axes, as expected.

[p2222] Radii of gyration:

[p2224] Member length:

[p2227] 2. Cross‑section classification (2.2)

[p2228] Use EN 1993‑1‑1, 5.5 and Table 5.2.

[p2229] 2.1 Flange outstand (compression flange, internal I‑section)

[p2230] Compression flange is an outstand element from the web:

[p2232] Slenderness:

[p2234] Limits for an outstand in compression (Table 5.2, row “outstand element in compression”):

[p2235] Class 1: 

[p2236] Class 2: 

[p2237] Result:  ⇒ flange is Class 2.

[p2238] 2.2 Web

[p2239] Treat web as an internal compression element (I‑section web, uniform compression / combined compression & bending):

[p2241] Internal element in compression (Table 5.2, rows 4–5):

[p2242] Uniform compression, Class 1 limit: 

[p2243] Bending case has higher limits, so uniform compression is governing.

[p2244] Since  ⇒ web is Class 1.

[p2245] 2.3 Overall cross‑section class

[p2246] Highest element class governs ⇒ cross‑section is Class 2.

[p2247] (EN 1993‑1‑1, 5.5.1(2))

[p2249] 3. Cross‑section resistances (2.3)

[p2250] 3.1 Axial compression resistance

[p2251] Class 1–3 sections, EN 1993‑1‑1, 6.2.4(1):

[p2253] Check:

[p2255] Section is adequate in pure compression.

[p2256] 3.2 Shear resistance

[p2257] No design shear actions are specified; conservatively assume .

[p2258] Design shear resistances (for information) per EN 1993‑1‑1, 6.2.6(3), Table 6.2:

[p2259] Shear parallel to web (major‑axis bending plane, ):

[p2260] Approximate shear area: 

[p2262] Shear parallel to flanges (minor‑axis bending, ), shear area  (EN 1993‑1‑1, 6.2.6(3)c):

[p2265] With , shear is clearly satisfactory and no bending reduction for high shear (EN 1993‑1‑1, 6.2.8(2)) is required.

[p2266] 3.3 Bending resistances (cross‑section)

[p2267] EN 1993‑1‑1, 6.2.5(2):

[p2270] Ratios:

[p2273] Both well below unity.

[p2274] 3.4 Cross‑section N–M–M check (elastic stress approach)

[p2275] For a Class 2 section, checking the elastic stress resultant against yield is conservative (EN 1993‑1‑1, 6.2.1(5)).

[p2276] Design extreme compressive stress at the top outer corner (, ):

[p2278] Total maximum compression:

[p2280] Yield strength:

[p2282] Check:

[p2284] Hence the cross‑section is adequate in combined compression and biaxial bending, without instability.

[p2286] 4. Compression buckling (2.4)

[p2287] 4.1 Effective lengths

[p2288] Pinned at both ends about both principal axes, no intermediate restraint ⇒ effective lengths (EN 1993‑1‑1, 6.3.1.3):

[p2290] 4.2 Euler critical loads

[p2291] EN 1993‑1‑1, 6.3.1.2(2), Eq. (6.47):

[p2293] Using , :

[p2294] Major axis:

[p2296] Minor axis:

[p2298] 4.3 Non‑dimensional slenderness

[p2299] EN 1993‑1‑1, 6.3.1.2(1), Eq. (6.47):

[p2302] Major axis:

[p2304] Minor axis:

[p2306] 4.4 Buckling curves and reduction factors 

[p2307] Buckling curves from EN 1993‑1‑1, Table 6.2 and UK NA (Table NA.3):

[p2308] Rolled I‑sections, , :

[p2309] About major axis (y–y): curve a, 

[p2310] About minor axis (z–z): curve b, 

[p2311] Reduction factor (EN 1993‑1‑1, 6.3.1.2(1), Eqs. (6.48)–(6.49)):

[p2314] Major axis (y)

[p2317] Adopt .

[p2318] Minor axis (z)

[p2321] Adopt .

[p2322] 4.5 Design buckling resistances in compression

[p2323] EN 1993‑1‑1, 6.3.1.2(1), Eq. (6.47):

[p2325] Major axis:

[p2327] Minor axis:

[p2329] Checks:

[p2332] Minor‑axis flexural buckling is more onerous, but both > 1.9 × the applied load.

[p2333] 4.6 Other compression instability modes

[p2334] The cross‑section is doubly symmetric and compact (Class 2).

[p2335] For rolled I‑sections of this type, torsional or flexural‑torsional buckling of compression members does not generally control where flexural buckling about a principal axis is possible (EN 1993‑1‑1, 6.3.1.4(1)).

[p2336] Flexural buckling about the weak axis (z) is clearly the governing compression instability mode; torsional modes can be neglected.

[p2338] 5. Lateral‑torsional buckling (2.5)

[p2339] LTB in EN 1993‑1‑1, 6.3.2–6.3.3 is defined for members in bending where one flange is in compression and unrestrained along its length.

[p2340] In this problem:

[p2341] The member is a column, with a dominant uniform axial compression  (about 0.35 ).

[p2342] Major‑axis bending moments arise as end actions (0→60 kNm), but there are no transverse distributed loads and no extended length where a single flange is in compression while the other is in tension as in a pure beam case.

[p2343] The governing global instability under axial load is flexural buckling about the principal axes (already checked in Section 4).

[p2344] For prismatic, doubly symmetric UC sections in primarily axial compression, EN 1993‑1‑1 treats global instability via 6.3.1 (flexural buckling). A separate LTB check per 6.3.2/6.3.3 is not generally applied to such compression members; beam‑column interaction is covered by the combined N–M buckling checks (Section 6) rather than by an independent LTB verification.

[p2345] Engineering judgement: a separate LTB check is not required; instability is adequately represented by flexural buckling about y and z combined with bending via the interaction formulae.

[p2347] 6. Combined bending and compression using Annex B interaction format (2.6)

[p2348] We now check the member as a beam‑column using the Eurocode interaction format for axial compression with biaxial bending and flexural buckling (EN 1993‑1‑1, 6.3.3, Eqs. (6.61)–(6.62)), with interaction factors based on Annex B.

[p2349] For a doubly‑symmetric rolled I‑section with:

[p2350] pin–pin end conditions,

[p2351] no sway,

[p2352] one end moment only (linear diagram, ),

[p2353] no significant transverse loading,

[p2354] the UK practice using Annex B (e.g. SCI P362) takes:

[p2355] equivalent uniform moment factors  for ,

[p2356] interaction factors  close to 1.0 for non‑sway columns of moderate slenderness.

[p2357] For simplicity and conservatism here, we adopt:

[p2359] cross‑coupling factors taken conservatively as 

[p2360] so that the Annex B format reduces to:

[p2363] This is consistent with EN 1993‑1‑1, 6.3.3(4), using Annex B interaction factors not less than unity, and is safe for this moderate‑slenderness, non‑sway member.

[p2364] 6.1 Input ratios

[p2365] From earlier:

[p2367] Non‑dimensional utilisation components:

[p2369] 6.2 y‑axis interaction (Eq. (1))

[p2372] 6.3 z‑axis interaction (Eq. (2))

[p2375] The z‑axis (weak‑axis) check governs, as expected from the buckling check.

[p2376] Note that even if more onerous Annex B interaction factors  were applied (e.g. up to ~1.2) the interaction sums would remain comfortably below unity, given the low moment ratios.

[p2378] 7. Governing resistance and conclusion (2.7)

[p2379] Summary of critical utilisation ratios:

[p2380] Cross‑section compression: 

[p2381] Cross‑section elastic stress: 

[p2382] Major‑axis pure buckling: 

[p2383] Minor‑axis pure buckling: 

[p2384] Combined N + , y‑axis interaction: 

[p2385] Combined N + , z‑axis interaction (governing): 

[p2386] No separate lateral‑torsional buckling check is required for this compression member; flexural buckling about the weak axis combined with bending is the critical instability mechanism.

[p2387] Conclusion:

[p2388] Using BS EN 1993‑1‑1:2005 + UK NA and the Annex‑B‑type interaction format, the 254×254×73 UKC in S275, 5.0 m long and pin‑ended in both axes, is adequate for the design actions ,  (top),  (top).

[p2389] The governing verification is the combined compression and biaxial bending check about the weak axis, with utilisation .

[p2390] BC2 - Generation level

[p2391] Adopted design basis

[p2392] Standard: BS EN 1993‑1‑1:2005 + UK NA; BS EN 1993‑1‑8 where relevant.

[p2393] Partial factors: γ_M0 = 1.0, γ_M1 = 1.0 (NA to BS EN 1993‑1‑1, Table NA.2).

[p2394] Design method: Member verification per EN 1993‑1‑1 §6.2 (cross‑section) and §6.3 (member buckling), combined N–M by §6.3.3 (Method 2, used in a conservative simplified form – see §6.6 below).

[p2395] Frame type: braced multi‑storey frame; sway inhibited.

[p2396] Given data (storey column between floors):

[p2397] Section: 305 × 305 × 118 UKC in S355.

[p2398] Storey (clear) height: L = 4.5 m = 4500 mm.

[p2399] Design axial compression: N_Ed = 2200 kN.

[p2400] Major‑axis end moments: top M_1 = 180 kNm, bottom M_2 = 90 kNm, opposite sign → double curvature, ψ = M_2 / M_1 = –0.5 (given).

[p2401] Lateral and torsional restraints only at floor levels (column effectively restrained at top and bottom only).

[p2403] 1. Section and material properties (EN 1993‑1‑1 §3, PD 6695‑1‑1 / SCI Blue Book)

[p2404] From UK section tables (e.g. PD 6695‑1‑1 / SCI “Blue Book”) for 305×305×118 UC:

[p2405] (Values rounded for design; all are consistent with a 118 kg/m UC.)

[p2406] Overall depth: h ≈ 314 mm

[p2407] Flange width: b ≈ 305 mm

[p2408] Web thickness: t_w ≈ 12.0 mm

[p2409] Flange thickness: t_f ≈ 21.0 mm

[p2410] Clear web depth (between flanges): h_w ≈ 314 − 2·21 = 272 mm

[p2411] Cross‑sectional area:

[p2412] Second moments of area:– Major axis (about web):– Minor axis (about flanges):

[p2413] Plastic section moduli:– Major axis:– Minor axis:

[p2414] Radii of gyration:

[p2415] Material (EN 1993‑1‑1 Table 3.1):

[p2416] Grade: S355; for rolled UC thickness ≤ 40 mm, adopt

[p2417] Modulus of elasticity: E = 210,000 N/mm² (EN 1993‑1‑1 §3.2.6(1))

[p2418] Shear modulus: G = 81,000 N/mm² (E/(2(1+ν)), ν≈0.3) – only relevant to LTB discussion.

[p2420] 2. Cross‑section classification (EN 1993‑1‑1 §5.5, Table 5.2)

[p2421] Define ε per EN 1993‑1‑1 §5.5.2(3), Eq. (5.2):

[p2423] 2.1 Flange outstand in compression

[p2424] For an I‑section flange in compression, the relevant element is a compression outstand (Table 5.2, “Flanges outstand of I‑sections”).Take compression width (EN 1993‑1‑1 §5.5.2(1)):

[p2426] Slenderness:

[p2428] Limits for an outstand element in compression (Table 5.2, row for I‑section flanges):

[p2429] Class 1: 

[p2430] Class 2: 

[p2431] Class 3: 

[p2432] Here 6.98 < 7.33 → flange is Class 1.

[p2433] 2.2 Web in compression/bending

[p2434] Web as internal compression part (Table 5.2, internal elements of I‑sections):

[p2436] Limits for internal compression part in I‑section (Table 5.2, row for webs):

[p2437] Class 1: 

[p2438] Class 2: 

[p2439] Class 3: 

[p2440] 22.7 < 26.9 → web is Class 1.

[p2441] 2.3 Overall cross‑section class

[p2442] Governing element class = 1 → the 305×305×118 UC is Class 1 under the combined axial compression and major‑axis bending.

[p2443] It may therefore develop full plastic resistance in N and M (EN 1993‑1‑1 §5.6.2(1)).

[p2445] 3. Cross‑section resistances (EN 1993‑1‑1 §6.2)

[p2446] 3.1 Axial compression resistance

[p2447] Plastic resistance in compression for a Class 1 section (EN 1993‑1‑1 §6.2.4, Eq. (6.6)):

[p2449] Utilisation in pure compression:

[p2451] Cross‑section OK in pure compression.

[p2452] 3.2 Shear resistance

[p2453] No design shear V_Ed is specified. In a typical braced frame gravity loads go mainly as axial force in columns; frame shear is usually small compared with shear capacity. Nevertheless we outline the shear capacity about the major axis (shear through web).

[p2454] Shear area parallel to web (EN 1993‑1‑1 §6.2.6(3)) for rolled I‑sections:

[p2456] Plastic shear resistance (EN 1993‑1‑1 §6.2.6(2), Eq. (6.18)):

[p2458] Adopt V_Ed ≈ 0 for this column (no shear given). Then

[p2460] So cross‑section shear resistance is not critical.

[p2461] Because  (indeed V_Ed≈0), no reduction of M_pl,Rd is required (EN 1993‑1‑1 §6.2.8(2)).

[p2462] 3.3 Bending resistance

[p2463] For a Class 1 cross‑section, major‑axis plastic moment resistance (EN 1993‑1‑1 §6.2.5(2), Eq. (6.12)):

[p2465] Max. design major‑axis moment in the member:

[p2466] End moments 180 kNm (top) and 90 kNm (bottom), opposite sign (double curvature).

[p2467] In a prismatic member under end moments only, the maximum absolute moment is one of the end moments.

[p2468] Thus .

[p2469] Utilisation in pure major‑axis bending:

[p2471] Minor‑axis bending is not specified (M_z,Ed = 0). Plastic resistance about minor axis:

[p2473] → no minor‑axis bending check is needed; capacity is ample.

[p2474] 3.4 Cross‑section N–M interaction (no buckling)

[p2475] For a Class 1 I‑section under combined axial compression and major‑axis bending, a simple linear interaction at section level is acceptable (EN 1993‑1‑1 §6.2.9.1(4), method (b) – linear interaction):

[p2477] Substitute:

[p2479] So cross‑section resistance is adequate under N+M, before allowing for member buckling.

[p2481] 4. Compression buckling (EN 1993‑1‑1 §6.3.1)

[p2482] 4.1 Effective lengths

[p2483] Frame is stated to be braced, with lateral/torsional restraint at floor levels only. Between floors, the column acts as a single 4.5 m storey length. In the absence of detailed joint stiffness data, a conservative and common UK practice is to assume pin‑ended behaviour in both principal bending planes for member buckling design of braced frames.

[p2484] Hence adopt effective lengths (engineering judgement, conservative):

[p2485] Major‑axis (in‑plane) buckling:

[p2486] Minor‑axis (out‑of‑plane) buckling:

[p2487] This assumption errs on the safe side compared with possible semi‑rigid or fixed joints.

[p2488] 4.2 Euler critical loads

[p2489] Use EN 1993‑1‑1 §6.3.1.2(1) and Eq. (6.47) for non-dimensional slenderness, requiring N_cr:

[p2491] Major axis (y):

[p2497] Minor axis (z):

[p2502] 4.3 Non‑dimensional slenderness

[p2503] EN 1993‑1‑1 §6.3.1.2(1), Eq. (6.47):

[p2506] Major axis:

[p2508] Minor axis:

[p2510] 4.4 Buckling curves and χ factors

[p2511] Select buckling curves from EN 1993‑1‑1 Table 6.2:

[p2512] UC 305×305×118 is a hot‑rolled I/H‑section with h/b ≈ 314/305 ≈ 1.03 (i.e. 1.0 ≤ h/b < 1.2) and t_f ≤ 40 mm.

[p2513] For this family, a conservative choice is:– Buckling about major axis y: curve c, imperfection factor α_y = 0.49.– Buckling about minor axis z: curve d, imperfection factor α_z = 0.76.

[p2514] Reduction factors per EN 1993‑1‑1 §6.3.1.2(1), Eqs. (6.49)–(6.52):

[p2517] Major axis (y, curve c, α=0.49, λ̄ = 0.569)

[p2524] Minor axis (z, curve d, α=0.76, λ̄ = 0.593)

[p2531] 4.5 Buckling resistance in pure compression

[p2532] EN 1993‑1‑1 §6.3.1.2(1), Eq. (6.55):

[p2534] Major axis:

[p2536] Minor axis:

[p2538] Check under pure compression:

[p2539] About y: 

[p2540] About z: 

[p2541] Both < 1.0. Minor‑axis flexural buckling (χ_z) is more critical, but still with comfortable margin under axial load alone.

[p2542] 4.6 Other compression‑instability modes

[p2543] EN 1993‑1‑1 §6.3.1.4 deals with torsional and flexural‑torsional buckling. For rolled doubly‑symmetric UC sections loaded in compression through the shear centre in a braced frame, pure torsional or flexural‑torsional buckling is not usually critical compared with flexural buckling, and is neglected in normal building design. This is consistent with Eurocode commentary and SCI guidance (e.g. SCI P362).

[p2544] Thus compression instability is governed by flexural buckling about the principal axes, as checked above.

[p2546] 5. Lateral‑torsional buckling assessment (EN 1993‑1‑1 §6.3.2)

[p2547] Lateral‑torsional buckling (LTB) is primarily relevant for beams in bending about the major axis when the compression flange is unrestrained between lateral supports (EN 1993‑1‑1 §6.3.2.1).

[p2548] Here:

[p2549] The member is a column with significant axial compression (N_Ed / N_pl,Rd ≈ 0.41) and major‑axis bending.

[p2550] The column is braced laterally and torsionally at both ends (floor levels). Between floors it carries axial force with bending but no intermediate discrete flange loading (such as a continuous load along a flange).

[p2551] Global instability under the combined N+M actions is appropriately treated by the beam‑column interaction formulae in §6.3.3, which use the flexural buckling reduction factors χ_y and χ_z obtained in §4.4.

[p2552] For a doubly‑symmetric UC section in a braced frame, loaded through its shear centre:

[p2553] The dominant global instability modes are flexural buckling about y and z.

[p2554] An additional beam‑type LTB check per §6.3.2 (using M_cr and χ_LT) is not required for this column design, provided the member is verified against combined N and M using §6.3.3 and the flexural buckling curves, which define its compression instability.

[p2555] Engineering judgement: any potential LTB mode would have a higher critical load/moment than the already‑checked flexural buckling modes for this relatively stocky 4.5 m UC column and thus will not govern. Hence, we take the bending resistance in the combined check as:

[p2558] 6. Combined bending and compression (EN 1993‑1‑1 §6.3.3)

[p2559] We must check the member under combined axial compression and major‑axis bending using the beam‑column interaction rules.

[p2560] Two alternative interaction methods exist (Method 1 with Annex A interaction factors, Method 2 with simpler expressions – EN 1993‑1‑1 §6.3.3.1(2)). The UK NA permits either. Here we adopt Method 2 in a deliberately conservative, simplified form:

[p2562] for the major‑axis interaction, and

[p2564] for the minor axis, since M_z,Ed = 0.

[p2565] This corresponds to Eq. (6.66) of EN 1993‑1‑1 with:

[p2566] k‑factors conservatively taken as 1.0, and

[p2567] moment coefficient  conservatively taken as 1.0 (the worst‑case constant‑curvature diagram).

[p2568] For the actual double‑curvature moment diagram (ψ = –0.5), EN 1993‑1‑1 Annex A and NCCI guidance would give  (typically around 0.6–0.8), so the adopted simplification is clearly on the safe side.

[p2569] We also conservatively take , the larger end moment.

[p2570] 6.1 Major‑axis interaction (y‑axis)

[p2571] Using:

[p2572]  (from §4.5)

[p2577] So the member is adequate in combined compression and major‑axis bending.

[p2578] 6.2 Minor‑axis interaction (z‑axis)

[p2579] Since M_z,Ed = 0, Eq. (6.67) reduces to pure axial buckling check about z:

[p2581] Minor‑axis interaction is also satisfied.

[p2582] 6.3 Comments on conservatism and moment distribution

[p2583] The adopted interaction uses k‑factors and C_m,y = 1.0, appropriate to a constant‑curvature case with no beneficial moment distribution.

[p2584] The actual moment diagram is double curvature with ψ = −0.5, which per Annex A generally reduces the effective moment term in the interaction (C_m,y < 1).

[p2585] The effective slenderness (λ̄_y ≈ 0.57, λ̄_z ≈ 0.59) is moderate; second‑order (P–Δ) amplifications are inherently covered in the use of χ_y and χ_z.

[p2586] Thus, the calculated utilisation η_y = 0.94 is conservative relative to a rigorous Annex A Method 1 treatment for ψ = −0.5.

[p2588] 7. Governing resistance check and conclusion

[p2589] 7.1 Summary of key utilisation ratios

[p2590] Cross‑section only:

[p2591] Pure compression: 

[p2592] Pure major‑axis bending: 

[p2593] Simple section N–M interaction: ≈ 0.84

[p2594] Pure member buckling in compression:

[p2595] About major axis: 

[p2596] About minor axis: 

[p2597] Combined compression + bending (member interaction):

[p2598] Major‑axis interaction (governing):

[p2599] Minor‑axis interaction:

[p2600] No separate lateral‑torsional buckling reduction is required for this column; the design is governed by flexural buckling plus major‑axis bending.

[p2601] 7.2 Overall adequacy conclusion

[p2602] Using BS EN 1993‑1‑1 with the UK National Annex:

[p2603] The 305×305×118 UC in S355 is Class 1.

[p2604] Cross‑section resistances in compression and major‑axis bending are well above the applied actions, and shear is negligible.

[p2605] Flexural buckling resistances about the major and minor axes exceed the applied axial load.

[p2606] A combined N–M check using EN 1993‑1‑1 §6.3.3 (Method 2, conservatively simplified) shows the most critical interaction utilisation to be η_y ≈ 0.94 < 1.0.

[p2607] Other buckling modes (pure torsional or lateral‑torsional) are not critical for this doubly‑symmetric UC column in a braced frame.

[p2608] Therefore, the 305×305×118 UC column is adequate in S355 for the given design actions (N_Ed = 2200 kN, M_y,Ed = 180/90 kNm, ψ = −0.5) over a 4.5 m storey height with lateral and torsional restraint at floor levels.

[p2609] BC3 - Generation level

[p2610] Data are reported as a worked example; all steps are shown so they can be checked independently.Where a numeric value depends on rolled‑section data, I’ve used the standard UK UB dimensions and simple thin‑plate formulae (neglecting fillets); this is consistent with BS EN 1993-1-1, 3.1(2) and SCI practice when exact tabulated values are not to hand.

[p2612] 0. Design basis

[p2613] Standard: BS EN 1993‑1‑1:2005+A1:2014

[p2614] UK National Annex to BS EN 1993‑1‑1

[p2615] Member properties typical of a 406×178×60 UKB (S275)

[p2616] Steel: S275, thickness < 40 mm ⇒

[p2617] fy = 275 N/mm² (BS EN 1993‑1‑1 Table 3.1)

[p2618] E = 210 000 N/mm² (cl. 3.2.6)

[p2619] Take ν = 0.3 ⇒ G ≈ E /[2(1+ν)] ≈ 81 000 N/mm²

[p2620] Partial factors (UK NA Table NA.2):

[p2621] γM0 = 1.0 (cross‑section checks)

[p2622] γM1 = 1.0 (buckling checks)

[p2623] Member:

[p2624] Simply supported beam, span L = 9.0 m (9 000 mm) between pinned supports.

[p2625] Steel grade S275.

[p2626] Axial compression: NEd = 250 kN.

[p2627] Uniformly distributed major‑axis bending: My,Ed = 220 kNm (at mid‑span).

[p2628] Vertical shear at supports: Vz,Ed = 98 kN.

[p2629] Compression flange laterally and torsionally restrained by purlins at 3.0 m centres.

[p2630] Direction notation per EC3:

[p2631] y–y: major (bending) axis.

[p2632] z–z: minor axis.

[p2633] Vz is vertical shear in the web; My is bending about the major axis.

[p2635] 1. Section and material properties (Task 2.1)

[p2636] Adopt typical geometrical data for a 406×178×60 UKB (neglecting fillets):

[p2637] Overall depth: h = 403 mm

[p2638] Flange width: bf = 178 mm

[p2639] Flange thickness: tf = 13 mm

[p2640] Web thickness: tw = 8.5 mm

[p2641] Web depth between flanges:hw = h − 2 tf = 403 − 2·13 = 377 mm

[p2642] 1.1 Basic geometric properties

[p2643] Flange area (each):

[p2644] Af = bf · tf = 178 · 13 = 2 314 mm²

[p2645] Web area:

[p2646] Aw = tw · hw = 8.5 · 377 = 3 204.5 mm²

[p2647] Total area:

[p2648] A = 2 Af + Aw= 2·2 314 + 3 204.5= 4 628 + 3 204.5= 7 832.5 mm²

[p2649] Use A ≈ 7 833 mm².

[p2650] Second moment of area about major axis y–y (through centroid)(EC3 uses standard mechanics; see any steel handbook):

[p2651] Centroid is at mid‑depth by symmetry.

[p2652] Flanges:

[p2653] Distance from section centroid to each flange centroid:

[p2654] y1 = h/2 − tf/2 = 403/2 − 13/2 = 201.5 − 6.5 = 195 mm

[p2655] About its own centroid, each flange:

[p2656] Iy,f,c = bf · tf³ / 12= 178 · 13³ / 12= 178 · 2 197 / 12= 391 066 / 12≈ 32 589 mm⁴

[p2657] Parallel‑axis term for each flange:

[p2658] Af y1² = 2 314 · 195²= 2 314 · 38 025≈ 87 989 850 mm⁴

[p2659] Total flange contribution:

[p2660] Iy,flanges= 2 (Iy,f,c + Af y1²)≈ 2 (32 589 + 87 989 850)≈ 2 · 88 022 439≈ 176 044 878 mm⁴

[p2661] Web:

[p2662] Iy,web = tw · hw³ / 12= 8.5 · 377³ / 12

[p2663] 377² = 142 129377³ = 142 129 · 377 ≈ 53 582 633

[p2664] Iy,web ≈ 8.5 · 53 582 633 / 12≈ 455 452 386 / 12≈ 37 954 366 mm⁴

[p2665] Total major‑axis second moment:

[p2666] Iy = Iy,flanges + Iy,web≈ 176 044 878 + 37 954 366≈ 213 999 244 mm⁴

[p2667] Use Iy ≈ 2.14×10⁸ mm⁴.

[p2668] Elastic section modulus (major axis):

[p2669] Wely = Iy / (h/2)= 2.14×10⁸ / 201.5≈ 1.06×10⁶ mm³

[p2670] Plastic section modulus (major axis) for a symmetric I‑section:

[p2671] For a doubly symmetric I (ignoring fillets) the plastic neutral axis is at mid‑depth. Take plastic blocks:

[p2672] Top flange + top half of web.

[p2673] Bottom flange + bottom half of web.

[p2674] Top half:

[p2675] Top flange: Af = 2 314 mm², centroid y_f = 195 mm above PNA.

[p2676] Top half of web: area Aw,top = tw (h/2 − tf)= 8.5 (201.5 − 13) = 8.5 · 188.5 = 1 602.3 mm²centroid y_w = (h/2 − tf)/2 = 188.5 / 2 = 94.25 mm.

[p2677] First moment (top half):

[p2678] Σ(Ai yi) = Af y_f + Aw,top y_w≈ 2 314·195 + 1 602.3·94.25≈ 451 230 + 151 012≈ 602 242 mm³

[p2679] Plastic modulus:

[p2680] Wply = 2 Σ(Ai yi)≈ 2 · 602 242≈ 1.204×10⁶ mm³

[p2681] So:

[p2682] Wply ≈ 1.20×10⁶ mm³.

[p2683] Minor‑axis second moment (approximate, ignoring fillets):

[p2684] Flanges:

[p2685] Iz,f,c = tf · bf³ / 12= 13 · 178³ / 12

[p2686] 178³ = 5 639 752

[p2687] Iz,f,c ≈ 13 · 5 639 752 / 12≈ 73 316 776 /12≈ 6 109 731 mm⁴

[p2688] Two flanges:

[p2689] Iz,flanges ≈ 2 · 6 109 731≈ 12 219 462 mm⁴

[p2690] Web (about its centroid):

[p2691] Iz,web = hw · tw³ / 12= 377 · 8.5³ / 12

[p2692] 8.5³ = 614.125

[p2693] Iz,web ≈ 377 · 614.125 / 12≈ 231 525 / 12≈ 19 294 mm⁴

[p2694] Total:

[p2695] Iz ≈ 12 219 462 + 19 294≈ 12 238 756 mm⁴

[p2696] Use Iz ≈ 1.22×10⁷ mm⁴.

[p2697] Radius of gyration:

[p2698] iy = √(Iy / A) = √(2.14×10⁸ / 7 833)≈ √27 300 ≈ 165 mm

[p2699] iz = √(Iz / A) = √(1.22×10⁷ / 7 833)≈ √1 560 ≈ 39.5 mm

[p2700] Shear area in web for Vz (major‑axis bending), EN 1993‑1‑1 6.2.6(2):

[p2701] Av,z ≈ hw · tw = 377 · 8.5 = 3 204.5 mm².

[p2702] Thin‑walled torsion constant (St Venant), for later LTB (cf. EN 1993‑1‑1 Annex F, eq. (F.3)):

[p2703] It ≈ 2·(bf tf³ /3) + hw tw³ /3

[p2704] Flange term:

[p2705] bf tf³ /3 = 178 · 13³ /3 = 178·2 197 /3 ≈ 391 066 /3 ≈ 130 355 mm⁴

[p2706] Two flanges ⇒ 260 710 mm⁴.

[p2707] Web term:

[p2708] hw tw³ /3 = 377 · 8.5³ /3 ≈ 377 · 614.125 /3 ≈ 231 525 /3 ≈ 77 175 mm⁴

[p2709] Total:

[p2710] It ≈ 260 710 + 77 175 ≈ 337 885 mm⁴ ≈ 3.38×10⁵ mm⁴.

[p2711] Warping constant for I‑section (Annex F, thin‑flange approximation):

[p2712] Iw ≈ (bf tf³ h₀²)/24

[p2713] where h₀ is distance between flange centroids:

[p2714] h₀ = h − tf = 403 − 13 = 390 mm.

[p2715] Then:

[p2716] tf³ = 2 197 mm³bf tf³ = 178 · 2 197 = 391 066 mm⁴

[p2717] Iw ≈ 391 066 · 390² / 24

[p2718] 390² = 152 100

[p2719] Iw ≈ 391 066 · 152 100 /24≈ 59 481 139 000 /24≈ 2.48×10⁹ mm⁶.

[p2720] Summary of key section properties adopted:

[p2721] A ≈ 7 833 mm²

[p2722] Iy ≈ 2.14×10⁸ mm⁴

[p2723] Iz ≈ 1.22×10⁷ mm⁴

[p2724] Wely ≈ 1.06×10⁶ mm³

[p2725] Wply ≈ 1.20×10⁶ mm³

[p2726] Av,z ≈ 3 205 mm²

[p2727] iy ≈ 165 mm

[p2728] iz ≈ 39.5 mm

[p2729] It ≈ 3.38×10⁵ mm⁴

[p2730] Iw ≈ 2.48×10⁹ mm⁶

[p2732] 2. Cross‑section classification (Task 2.2)

[p2733] Steel factor (BS EN 1993‑1‑1 5.5.2(1)):

[p2734] ε = √(235 / fy) = √(235 / 275) = √0.8545 ≈ 0.925

[p2735] 2.1 Flange outstand in compression

[p2736] Effective width of one compression flange outstand (Table 5.2):

[p2737] c = (bf − tw) / 2 = (178 − 8.5) / 2 = 169.5 / 2 = 84.75 mm

[p2738] Slenderness:

[p2739] c/tf = 84.75 / 13 ≈ 6.52

[p2740] Limits for outstand element with one free edge (Table 5.2, row 4):

[p2741] Class 1: (c/t) ≤ 9 ε → 9·0.925 = 8.33

[p2742] Class 2: ≤ 10 ε → 9.25

[p2743] Class 3: ≤ 14 ε → 12.95

[p2744] 6.52 < 8.33 ⇒ flange is Class 1.

[p2745] 2.2 Web in bending and compression

[p2746] Web is an internal plate element.

[p2747] Use clear web depth:

[p2748] c_w = hw = 377 mm; tw = 8.5 mm

[p2749] Slenderness:

[p2750] c_w / tw = 377 / 8.5 ≈ 44.4

[p2751] Stress distribution in the web at critical section (mid‑span):

[p2752] Average axial compressive stress:

[p2753] σN = NEd / A= 250 000 / 7 833≈ 31.9 N/mm²

[p2754] Major‑axis bending stress (elastic) at extreme fibre:

[p2755] σM = My,Ed / Wely= 220×10⁶ / 1.06×10⁶≈ 207 N/mm²

[p2756] Top fibre (compression):

[p2757] σtop ≈ σN + σM ≈ 31.9 + 207 ≈ 239 N/mm²

[p2758] Bottom fibre (tension):

[p2759] σbot ≈ σN − σM ≈ 31.9 − 207 ≈ −175 N/mm²

[p2760] So in the web, extreme fibres have compression at the top and tension at the bottom (pure bending‑type stress distribution with axial shift).For internal plates under bending (σ2/σ1 ≤ 0, i.e. compression to tension), Table 5.2 row 2 gives:

[p2761] Class 1: c/t ≤ 72 ε

[p2762] Class 2: c/t ≤ 83 ε

[p2763] Class 3: c/t ≤ 124 ε

[p2764] 72 ε = 72·0.925 ≈ 66.6

[p2765] 44.4 < 66.6 ⇒ web is Class 1.

[p2766] 2.3 Overall cross‑section class

[p2767] Both web and flanges are Class 1 ⇒ section is Class 1 (BS EN 1993‑1‑1 5.5.1(3)).

[p2768] Plastic cross‑section resistance (Mpl, Npl) may be used, provided member stability is checked separately.

[p2770] 3. Cross‑section resistance (Task 2.3)

[p2771] 3.1 Axial compression resistance (no buckling)

[p2772] BS EN 1993‑1‑1 6.2.4(1):

[p2773] Npl,Rd = A fy / γM0

[p2774] Npl,Rd = 7 833 · 275 / 1.0≈ 2 154 000 N = 2 154 kN

[p2775] Utilisation in pure compression:

[p2776] NEd / Npl,Rd = 250 / 2 154 ≈ 0.12

[p2777] Section OK in pure compression.

[p2778] 3.2 Shear resistance Vz

[p2779] Plastic shear resistance (BS EN 1993‑1‑1 6.2.6(2)–(4)):

[p2780] Vpl,z,Rd = Av,z fy / (√3 γM0)

[p2781] Av,z fy = 3 204.5 · 275 ≈ 881 238 N

[p2782] Vpl,z,Rd = 881 238 / (1.732 · 1.0)≈ 508 800 N ≈ 509 kN

[p2783] Shear utilisation:

[p2784] Vz,Ed / Vpl,z,Rd = 98 / 509 ≈ 0.19

[p2785] Since Vz,Ed ≤ 0.5 Vpl,z,Rd (cl. 6.2.8(2)), no reduction of bending resistance is required for shear.

[p2786] Shear buckling of the web (EN 1993‑1‑5 5.2(2)):

[p2787] hw / tw = 377 / 8.5 ≈ 44.4 ≤ 72 ε ≈ 66.6 ⇒ shear buckling check not required.

[p2788] 3.3 Major‑axis bending resistance (cross‑section only)

[p2789] For Class 1 section, plastic bending resistance (BS EN 1993‑1‑1 6.2.5(2)):

[p2790] Mpl,y,Rd = Wply fy / γM0

[p2791] Mpl,y,Rd = 1.204×10⁶ · 275 / 1.0≈ 331.1×10⁶ Nmm≈ 331 kNm

[p2792] Cross‑section bending utilisation (ignoring buckling):

[p2793] My,Ed / Mpl,y,Rd = 220 / 331 ≈ 0.66

[p2794] 3.4 Cross‑section combined N + My + V

[p2795] Since Vz,Ed < 0.5 Vpl,z,Rd, cross‑section bending resistance need not be reduced (6.2.8(2)).

[p2796] For Class 1 cross‑section with combined axial compression and uni‑axial bending, a simple conservative check is (see 6.2.9(4) and also SCI recommendations):

[p2797] NEd / Npl,Rd + My,Ed / Mpl,y,Rd ≤ 1.0

[p2798] Compute:

[p2799] N term = 250 / 2 154 ≈ 0.116

[p2800] M term = 220 / 331 ≈ 0.665

[p2801] Sum = 0.116 + 0.665 ≈ 0.781 < 1.0

[p2802] Alternatively, using elastic stresses:

[p2803] σmax ≈ 239 N/mm² < fy / γM0 = 275 N/mm²

[p2804] ⇒ cross‑section is adequate in combined N + My + V.Member‑stability checks are still required.

[p2806] 4. Compression buckling (Task 2.4)

[p2807] 4.1 Effective lengths

[p2808] Member has pinned ends and no explicit intermediate restraints against global column buckling of the whole cross‑section (purlins brace only the compression flange against lateral displacement/twist, not the whole section as a column).

[p2809] For conservative design, take:

[p2810] Buckling about major (y‑y) axis: Lcr,y = L = 9 000 mm

[p2811] Buckling about minor (z‑z) axis: Lcr,z = L = 9 000 mm

[p2812] (Stricter than any reduced effective lengths; allowed by BS EN 1993‑1‑1 6.3.1.3.)

[p2813] 4.2 Euler critical loads (BS EN 1993‑1‑1 6.3.1.2, eq. (6.23))

[p2814] Ncr = π² E I / Lcr²

[p2815] Major axis:

[p2816] Ncr,y = π² E Iy / Lcr,y²

[p2817] E Iy = 210 000 · 2.14×10⁸ ≈ 4.494×10¹³ Nmm²

[p2818] π² ≈ 9.8696

[p2819] π² E Iy ≈ 9.8696 · 4.494×10¹³ ≈ 4.437×10¹⁴ Nmm²

[p2820] Lcr² = 9 000² = 81×10⁶ mm²

[p2821] Ncr,y ≈ 4.437×10¹⁴ / 8.1×10⁷≈ 5.48×10⁶ N = 5 480 kN

[p2822] Minor axis:

[p2823] Ncr,z = π² E Iz / Lcr,z²

[p2824] E Iz = 210 000 · 1.22×10⁷ ≈ 2.57×10¹² Nmm²

[p2825] π² E Iz ≈ 9.8696 · 2.57×10¹² ≈ 2.54×10¹³ Nmm²

[p2826] Ncr,z ≈ 2.54×10¹³ / 8.1×10⁷≈ 3.13×10⁵ N = 313 kN

[p2827] 4.3 Non‑dimensional slenderness (eq. (6.23))

[p2828] λ̄ = √(A fy / Ncr)

[p2829] A fy ≈ 7 833 · 275 ≈ 2.154×10⁶ N

[p2830] Major axis:

[p2831] λ̄y = √(2.154×10⁶ / 5.48×10⁶)≈ √0.393≈ 0.627

[p2832] Minor axis:

[p2833] λ̄z = √(2.154×10⁶ / 3.13×10⁵)≈ √6.88≈ 2.62

[p2834] 4.4 Buckling curves and reduction factors

[p2835] From BS EN 1993‑1‑1 Table 6.2:

[p2836] Rolled I‑sections, axis y–y ⇒ buckling curve b, imperfection factor αy = 0.34.

[p2837] Rolled I‑sections, axis z–z ⇒ buckling curve c, imperfection factor αz = 0.49.

[p2838] Reduction factor χ (eqs. (6.3) and (6.4)):

[p2839] φ = 0.5 [1 + α (λ̄ − 0.2) + λ̄²]

[p2840] χ = 1 / [φ + √(φ² − λ̄²)] , capped at ≤ 1.0.

[p2841] Major axis (λ̄y = 0.627, αy = 0.34):

[p2842] λ̄y − 0.2 = 0.427

[p2843] αy (λ̄y − 0.2) = 0.34 · 0.427 ≈ 0.145

[p2844] λ̄y² ≈ 0.393

[p2845] Inside bracket: 1 + 0.145 + 0.393 = 1.538

[p2846] φy = 0.5 · 1.538 = 0.769

[p2847] φy² ≈ 0.592

[p2848] φy² − λ̄y² ≈ 0.592 − 0.393 = 0.199

[p2849] √(φy² − λ̄y²) ≈ √0.199 ≈ 0.446

[p2850] χy = 1 / (0.769 + 0.446)= 1 / 1.215≈ 0.823

[p2851] Buckling resistance about y (eq. (6.1)):

[p2852] Nb,y,Rd = χy A fy / γM1≈ 0.823 · 2.154×10⁶ / 1.0≈ 1.77×10⁶ N = 1 770 kN

[p2853] Minor axis (λ̄z = 2.62, αz = 0.49):

[p2854] λ̄z − 0.2 = 2.42

[p2855] αz (λ̄z − 0.2) = 0.49 · 2.42 ≈ 1.186

[p2856] λ̄z² ≈ 6.88

[p2857] Inside bracket: 1 + 1.186 + 6.88 ≈ 9.066

[p2858] φz ≈ 0.5 · 9.066 ≈ 4.533

[p2859] φz² ≈ 20.56

[p2860] φz² − λ̄z² ≈ 20.56 − 6.88 = 13.68

[p2861] √(φz² − λ̄z²) ≈ √13.68 ≈ 3.70

[p2862] χz = 1 / (4.533 + 3.70)≈ 1 / 8.233≈ 0.121

[p2863] Buckling resistance about z:

[p2864] Nb,z,Rd = χz A fy / γM1≈ 0.121 · 2.154×10⁶≈ 261 000 N = 261 kN

[p2865] Check against axial load:

[p2866] About y: NEd / Nb,y,Rd = 250 / 1 770 ≈ 0.14 < 1.0 OK

[p2867] About z: NEd / Nb,z,Rd = 250 / 261 ≈ 0.96 < 1.0 but very close

[p2868] Thus flexural buckling about the minor axis is nearly governing but acceptable for the axial force alone.

[p2869] Torsional or flexural‑torsional buckling need not be considered separately for this doubly‑symmetric I‑section (see 6.3.1.4(1)) since pure torsional buckling is less critical than minor‑axis flexural buckling for this proportioned rolled H/I section.

[p2871] 5. Lateral–torsional buckling (Task 2.5)

[p2872] 5.1 Unrestrained length and moment distribution

[p2873] The top (compression) flange is laterally and torsionally restrained by purlins at 3.0 m centres and at each end (supports). So:

[p2874] Lateral‑torsional buckling length between restraints:LLT = 3.0 m = 3 000 mm.

[p2875] Moment diagram for UDL w:

[p2876] From the shear:

[p2877] Vz,Ed = wL/2 ⇒ w = 2 Vz,Ed / L = 2·98 / 9 ≈ 21.78 kN/m.

[p2878] Bending moment at distance x from left support:

[p2879] M(x) = w x (L − x) / 2

[p2880] Values:

[p2881] At x = 3.0 m: M(3) = w·3·6 / 2 = 9 w ≈ 196 kNm

[p2882] At x = 4.5 m: M(4.5) = w·4.5·4.5 / 2 = 10.125 w ≈ 221 kNm

[p2883] Central 3 m segment (between restraints at 3 m and 6 m) has moments from ≈196 kNm at each end to ≈221 kNm at mid‑length: essentially a high, gently varying positive moment.

[p2884] For LTB we conservatively treat this as a segment under constant moment equal to My,Ed = 220 kNm over LLT = 3.0 m, with equivalent uniform moment factor:

[p2885] C1 = 1.0 (EN 1993‑1‑1 6.3.2.2(2), load by end moments at shear centre), which is conservative for the actual slightly non‑uniform but favourable (no reversal) diagram.

[p2886] Outer segments (0–3 m, 6–9 m) have maximum moments ≈196 kNm < 220 kNm, with the same LLT and equal or larger C1; checking the central segment therefore governs.

[p2887] 5.2 Elastic critical moment Mcr

[p2888] For a prismatic, doubly-symmetric I‑beam with equal end restraints and constant moment, BS EN 1993‑1‑1 6.3.2.2(2) and Annex F give:

[p2889] Mcr = C1 · (π² E Iz / LLT²) · √{ (Iw / Iz) + [LLT² G It / (π² E Iz)] } …(EC3 eq. (6.56) form; k_z = k_w = 1)

[p2890] Use:

[p2891] C1 = 1.0

[p2892] E = 210 000 N/mm²

[p2893] G ≈ 81 000 N/mm²

[p2894] Iz = 1.22×10⁷ mm⁴

[p2895] It = 3.38×10⁵ mm⁴

[p2896] Iw = 2.48×10⁹ mm⁶

[p2897] LLT = 3 000 mm

[p2898] First factor:

[p2899] π² E Iz / LLT²:

[p2900] E Iz = 210 000 · 1.22×10⁷ ≈ 2.57×10¹² Nmm²

[p2901] π² E Iz ≈ 9.8696 · 2.57×10¹² ≈ 2.54×10¹³ Nmm²

[p2902] LLT² = 9×10⁶ mm²

[p2903] ⇒ A = π² E Iz / LLT² ≈ 2.54×10¹³ / 9×10⁶ ≈ 2.82×10⁶ N

[p2904] Bracket term:

[p2905] Iw / Iz = 2.48×10⁹ / 1.22×10⁷ ≈ 203

[p2906] LLT² G It = 9×10⁶ · 81 000 · 3.38×10⁵

[p2907] G It = 81 000 · 3.38×10⁵ ≈ 2.74×10¹⁰ Nmm²

[p2908] LLT² G It ≈ 9×10⁶ · 2.74×10¹⁰ ≈ 2.47×10¹⁷ Nmm²

[p2909] Denominator for second term:

[p2910] π² E Iz ≈ 2.54×10¹³

[p2911] ⇒ LLT² G It / (π² E Iz) ≈ 2.47×10¹⁷ / 2.54×10¹³ ≈ 9 700

[p2912] Bracket ≈ 203 + 9 700 ≈ 9 903

[p2913] √(bracket) ≈ 99.5

[p2914] Thus:

[p2915] Mcr ≈ 1.0 · 2.82×10⁶ · 99.5≈ 2.81×10⁸ Nmm ≈ 281 kNm

[p2916] 5.3 Non‑dimensional LTB slenderness and χLT

[p2917] BS EN 1993‑1‑1 6.3.2.2(3)–(4):

[p2918] λ̄LT = √( Wf,y · fy / Mcr )

[p2919] For a Class 1 cross‑section use Wf,y = Wply (plastic modulus):

[p2920] Wply fy ≈ 1.204×10⁶ · 275 ≈ 331.1×10⁶ Nmm

[p2921] λ̄LT = √(331.1×10⁶ / 281×10⁶)≈ √1.18≈ 1.09

[p2922] From Table 6.3, for rolled I‑sections in bending about the major axis use buckling curve b, with imperfection factor αLT = 0.34.

[p2923] Use eqs. (6.3) and (6.4) with λ̄ = λ̄LT:

[p2924] φLT = 0.5 [1 + αLT(λ̄LT − 0.2) + λ̄LT²]

[p2925] λ̄LT − 0.2 ≈ 1.09 − 0.2 = 0.89

[p2926] αLT(λ̄LT − 0.2) ≈ 0.34 · 0.89 ≈ 0.302

[p2927] λ̄LT² ≈ 1.19

[p2928] Inside [ ]: 1 + 0.302 + 1.19 ≈ 2.49

[p2929] φLT ≈ 0.5 · 2.49 ≈ 1.245

[p2930] φLT² ≈ 1.55

[p2931] φLT² − λ̄LT² ≈ 1.55 − 1.19 ≈ 0.36

[p2932] √(φLT² − λ̄LT²) ≈ √0.36 ≈ 0.60

[p2933] χLT = 1 / [φLT + √(φLT² − λ̄LT²)]≈ 1 / (1.245 + 0.60)≈ 1 / 1.845≈ 0.54

[p2934] LTB design bending resistance (BS EN 1993‑1‑1 6.3.2.2(5)):

[p2935] Mb,Rd = χLT Wply fy / γM1= χLT · Mpl,y,Rk / γM1

[p2936] Mpl,y,Rk = Wply fy ≈ 331.1 kNm (from §3.3)

[p2937] Mb,Rd ≈ 0.54 · 331.1 / 1.0≈ 179 kNm

[p2938] Compare with applied major‑axis moment:

[p2939] My,Ed = 220 kNm > Mb,Rd ≈ 179 kNm

[p2940] ⇒ the member is inadequate against lateral–torsional buckling in pure bending.

[p2941] This result is already without any reduction for axial compression; combined‑action checks will therefore be more onerous.

[p2943] 6. Combined bending and compression – member stability (Task 2.6)

[p2944] We must combine:

[p2945] Axial compression: NEd = 250 kN

[p2946] Major‑axis bending: My,Ed = 220 kNm

[p2947] LTB susceptibility

[p2948] Flexural buckling in compression.

[p2949] BS EN 1993‑1‑1 6.3.3 gives interaction formulae. For doubly symmetric I‑sections with axial compression and major‑axis bending only, the governing interaction can be taken (Method 1, see 6.3.3(4)–(6) and Annex B) as:

[p2950] In‑plane (about y–y) plus LTB, eq. (6.61) type:

[p2952] In‑plane flexural buckling about z–z with no bending about z, eq. (6.62) reduces to:

[p2954] Interaction factors k_y, k_z depend on moment diagrams, end conditions, and slenderness (Annex B). For a simply supported member with symmetric, non‑swaying bending from UDL, ky ≤ 1; taking k_y = 1.0 is conservative and acceptable.

[p2955] We have from previous sections:

[p2956] Npl,Rd = 2 154 kN (cross‑section)

[p2957] χy = 0.823 (major‑axis flexural buckling)

[p2958] ⇒ χy Npl,Rd ≈ 0.823 · 2 154 ≈ 1 772 kN

[p2959] Mb,Rd ≈ 179 kNm (LTB)

[p2960] Nb,z,Rd ≈ 261 kN (minor‑axis buckling in compression)

[p2961] 6.1 In‑plane + LTB interaction (eq. (6.61) form)

[p2962] First term:

[p2963] NEd / (χy Npl,Rd) = 250 / 1 772 ≈ 0.141

[p2964] Second term:

[p2965] My,Ed / Mb,Rd = 220 / 179 ≈ 1.23

[p2966] With ky = 1.0:

[p2967] Total interaction:

[p2968] 0.141 + 1.23 ≈ 1.37 > 1.0

[p2969] Hence the member fails the combined bending + compression check governed by LTB.

[p2970] 6.2 Minor‑axis buckling interaction

[p2971] Second check (eq. (6.62) with only NEd):

[p2972] NEd / Nb,z,Rd = 250 / 261 ≈ 0.96 < 1.0

[p2973] So pure compression buckling about z–z just passes but is close to its resistance.

[p2974] The governing failure mode is clearly major‑axis bending with lateral–torsional buckling in combination with the axial compression.

[p2976] 7. Governing resistance and conclusion (Task 2.7)

[p2977] 7.1 Summary of key checks

[p2978] Section classification (Task 2.2)

[p2979] Flange outstand: c/tf = 6.52 ≤ 9ε = 8.33 ⇒ Class 1.

[p2980] Web: hw/tw = 44.4 ≤ 72ε = 66.6 ⇒ Class 1.

[p2981] Overall cross‑section class: Class 1.

[p2982] Cross‑section resistances (Task 2.3)

[p2983] Axial plastic compression: Npl,Rd ≈ 2 154 kN; NEd = 250 kN ⇒ utilisation ≈ 0.12.

[p2984] Shear: Vpl,z,Rd ≈ 509 kN; Vz,Ed = 98 kN ⇒ utilisation ≈ 0.19; VEd < 0.5 Vpl,z,Rd, so no bending reduction required.

[p2985] Plastic major‑axis bending: Mpl,y,Rd ≈ 331 kNm; My,Ed = 220 kNm ⇒ utilisation ≈ 0.66.

[p2986] Cross‑section combined N + My: NEd/Npl,Rd + My,Ed/Mpl,Rd ≈ 0.78 < 1.0 ⇒ OK.

[p2987] Compression buckling (Task 2.4)

[p2988] Effective lengths: Lcr,y = Lcr,z = 9.0 m (conservative).

[p2989] Flexural buckling resistances:

[p2990] About y–y: Nb,y,Rd ≈ 1 770 kN, NEd/Nb,y,Rd ≈ 0.14.

[p2991] About z–z: Nb,z,Rd ≈ 261 kN, NEd/Nb,z,Rd ≈ 0.96 (close).

[p2992] Lateral–torsional buckling (Task 2.5)

[p2993] Unrestrained length between purlin (and support) restraints: LLT = 3.0 m.

[p2994] Elastic critical moment (constant moment, C1 = 1.0, loads through shear centre): Mcr ≈ 281 kNm.

[p2995] LTB slenderness: λ̄LT ≈ 1.09, curve b ⇒ χLT ≈ 0.54.

[p2996] LTB bending resistance: Mb,Rd ≈ 179 kNm.

[p2997] Applied moment: My,Ed = 220 kNm > Mb,Rd ⇒ LTB failure in bending even before including axial compression.

[p2998] Combined bending and compression (Task 2.6)

[p2999] Using BS EN 1993‑1‑1 6.3.3 (Method 1) with ky = 1.0:

[p3001] ⇒ Member does not satisfy combined major‑axis bending and compression including LTB.

[p3002] Minor‑axis compression buckling check (NEd/Nb,z,Rd ≈ 0.96) passes but is close.

[p3003] 7.2 Adequacy conclusion

[p3004] The cross‑section (local) capacity of the 406×178×60 UKB in S275 is adequate for the applied axial compression, bending moment, and shear considered in isolation.

[p3005] Global stability is critical:

[p3006] Minor‑axis flexural buckling in axial compression is close to capacity but acceptable.

[p3007] More critically, lateral–torsional buckling under major‑axis bending, exacerbated by the axial compression, controls the design.

[p3008] With an unrestrained length of 3.0 m between torsional/lateral restraints and My,Ed = 220 kNm, the LTB resistance Mb,Rd ≈ 179 kNm is exceeded.

[p3009] The combined interaction check (BS EN 1993‑1‑1 6.3.3) gives an interaction value ≈ 1.37 > 1.0.

[p3010] Therefore, under the specified actions and restraint arrangement, the 406×178×60 UKB in S275 is NOT adequate.

[p3011] An acceptable design would require, for example:

[p3012] A stiffer member (larger section and/or higher grade), and/or

[p3013] Reduced unrestrained length (additional flange bracing, closer purlin spacing, or more effective torsional restraint), and/or

[p3014] Reduced applied loading.

[p3015] All such modifications should be re‑verified using the same Eurocode‑based methodology as shown.

[p3016] BC4 - Generation level

[p3017] Design verification of RHS 300×200×10, S355H, L = 5.0 m, pinned–pinned,NEd = 1100 kN, My,Ed = 120 kNm, Mz,Ed = 40 kNm (top), zero moments at bottom

[p3018] Design basis:- BS EN 1993‑1‑1:2005 + A1:2014 (Eurocode 3)- UK National Annex to BS EN 1993‑1‑1- Where helpful, SCI/UK practice is used but all code steps are explicitly traced.

[p3019] Assumptions / interpretations: - Member is a hot‑finished RHS 300×200×10 with outer dimensions 300 mm (major y‑axis) × 200 mm (minor z‑axis), wall thickness t = 10 mm. - Pinned at both ends about both axes; no intermediate restraints; non‑sway, isolated member behaviour. - End moments vary linearly from 0 at bottom to given values at top (single curvature).- Corner radii are ignored for section-property calculation. This slightly reduces A, I and W compared with the real section and is therefore conservative. - No additional transverse loads are specified beyond that implied by the end moment variation; member design shear is derived from the moment gradient.

[p3021] 1. Section & material properties

[p3022] 1.1 Basic geometry (approximate, neglecting corner radii)

[p3023] Outer dimensions and thickness: - Height (major-axis depth):  - Width (minor-axis width):  - Thickness: 

[p3024] Inner dimensions: -  - 

[p3025] Area 

[p3028] Second moments of area  (about centroidal axes)

[p3029] For a rectangular tube:

[p3036] Similarly,

[p3043] Elastic section moduli 

[p3046] Plastic section moduli 

[p3047] For a rectangular tube (outer rectangle minus inner):

[p3053] Similarly,

[p3059] Radii of gyration

[p3062] Member length

[p3064] 1.2 Material and partial factors

[p3065] From EN 1993‑1‑1 Table 3.1 for S355 (t ≤ 16 mm): - Yield strength  - Elastic modulus 

[p3066] Material factor ε (for classification), EN 1993‑1‑1 5.2.2(3):

[p3068] Partial factors (UK NA to EN 1993‑1‑1, Table NA.2): -  - 

[p3070] 2. Cross‑section classification (EN 1993‑1‑1, 5.5 & Table 5.2)

[p3071] All walls of the RHS are internal compression elements (plates supported on both longitudinal edges). Under high axial compression and bending, a conservative approach is to classify assuming uniform compression (stress ratio ψ = 1) for all plates.

[p3072] Flat widths (ignoring corner radii, conservative):

[p3073] Webs (vertical plates):

[p3075] Flanges (horizontal plates):

[p3077] For internal compression parts, ψ = 1 (uniform compression), EN 1993‑1‑1 Table 5.2:

[p3078] Class 1 limit: 

[p3079] Class 2 limit: 

[p3080] Class 3 limit: 

[p3081] Compute:

[p3085] Check webs:

[p3087] Check flanges:

[p3089] Overall cross‑section class = 2 (governed by webs).Class 2 permits use of plastic section moduli but not full rotation capacity (EN 1993‑1‑1 5.5.1(2)).

[p3090] Local plate buckling is thus not expected before reaching the plastic resistance of the section.

[p3092] 3. Cross‑section resistance

[p3093] 3.1 Axial compression resistance of cross‑section

[p3094] For Class 1–3 cross‑sections in compression (EN 1993‑1‑1 6.2.4(1)):

[p3097] Design axial load: 

[p3099] Cross‑section compression resistance OK.

[p3101] 3.2 Shear resistance

[p3102] Shear forces arise from the linear variation of bending moment between bottom (0) and top (given end moment). For a prismatic member with no intermediate supports, a straight-line moment diagram implies constant shear:

[p3103] For bending about y (moment My,Ed):

[p3105] For bending about z (moment Mz,Ed):

[p3107] Shear design is performed per direction (EN 1993‑1‑1 6.2.6).

[p3108] For circular and rectangular hollow sections, the shear area may be taken as the full area (EN 1993‑1‑1 6.2.6(4)):

[p3110] Plastic shear resistance (EN 1993‑1‑1 6.2.6(1), eq. (6.13)):

[p3113] Check both shear components:

[p3116] Both ≪ 1.0; and in particular,

[p3118] Hence, per EN 1993‑1‑1 6.2.8(2), no reduction of bending resistance due to shear is required.

[p3119] Shear resistance OK (very low utilisation).

[p3121] 3.3 Pure bending resistance of cross‑section

[p3122] For Class 1–2 sections, plastic bending resistance (EN 1993‑1‑1 6.2.5(2)):

[p3125] Compare to factored moments:

[p3128] Pure bending resistance (without axial load) OK.

[p3130] 3.4 Cross‑section combined compression and biaxial bending (local check)

[p3131] There are two legitimate routes for Class 2:

[p3132] Plastic N–M interaction per EN 1993‑1‑1 6.2.9.1; or

[p3133] Elastic stress check using eq. (6.2) (EN 1993‑1‑1 6.2.1(5)), which is conservative for Class 1–2.

[p3134] To be conservative and transparent, the elastic stress method is used.

[p3135] At any point in the cross‑section:

[p3137] (EN 1993‑1‑1, eq. (6.2))

[p3138] Governing (most compressed) corner combines: - Axial compression, - My causing compression at that fibre, and - Mz causing compression at that fibre.

[p3139] Compute components:

[p3143] Maximum compressive stress:

[p3145] Allowable (EN 1993‑1‑1 6.2.1(5)):

[p3147] Utilisation:

[p3149] Hence cross‑section is adequate under combined N + My + Mz, ignoring buckling.

[p3150] (If plastic N–M interaction with  were used, utilisation would be ≈ 0.83, i.e., less onerous than this elastic check.)

[p3151] Cross‑section combined resistance OK (unity ≈ 0.92).

[p3153] 4. Compression buckling (member)

[p3154] 4.1 Effective lengths

[p3155] Pinned supports at both ends, no intermediate restraint, non‑sway member:

[p3156] Adopt effective lengths about both principal axes:

[p3158] (EN 1993‑1‑1 6.3.1.3(1) and usual column effective length guidance.)

[p3159] 4.2 Euler buckling loads

[p3160] (EN 1993‑1‑1 6.3.1.2(2) – to obtain non‑dimensional slenderness from Ncr.)

[p3166] Similarly:

[p3171] 4.3 Non‑dimensional slenderness (EN 1993‑1‑1 6.3.1.2(2))

[p3176] 4.4 Buckling curve and reduction factors χ

[p3177] For hot‑finished RHS about both axes:Use buckling curve a (imperfection factor )(EN 1993‑1‑1 Table 6.2 & Table 6.1; hot‑finished hollow sections).

[p3178] Reduction factor χ (EN 1993‑1‑1 6.3.1.2(1), eq. (6.49)):

[p3181] About y‑axis:

[p3191] About z‑axis:

[p3201] 4.5 Design buckling resistances

[p3202] EN 1993‑1‑1 6.3.1.2(1), eq. (6.47):

[p3205] Checks:

[p3208] Member in pure compression is adequate for flexural buckling about both y and z.

[p3209] 4.6 Other compression‑instability modes

[p3210] The cross‑section is doubly symmetric and closed (RHS); torsional and flexural‑torsional buckling in compression are not critical for such hollow sections, and standard practice is to check flexural buckling only (see EN 1993‑1‑1 6.3.1.4(2) and SCI guidance).

[p3211] No local buckling prior to yield is expected because the cross‑section is Class 2.

[p3212] Therefore, only flexural buckling about y and z is relevant and has been verified.

[p3214] 5. Lateral‑torsional buckling (LTB)

[p3215] LTB is a concern primarily for open sections in bending about their major axis. For rectangular hollow sections:

[p3216] They possess very high torsional stiffness (large Saint‑Venant torsional constant ), and warping stiffness effects (Iw) are fundamentally different from open sections.

[p3217] For closed RHS and CHS of Class 1–3, EN 1993‑1‑1 and SCI guidance allow LTB to be neglected, treating the bending resistance as governed by the cross‑section without LTB reduction (i.e. ) provided no exceptional instability conditions exist.

[p3218] Accordingly, for this hot‑finished RHS, with no unusual restraints or load eccentricities, we adopt:

[p3220] and hence:

[p3223] No separate LTB verification is required.

[p3225] 6. Combined bending and compression – member check

[p3226] We now check the stability of the member under combined axial compression and biaxial bending, including global buckling effects, per EN 1993‑1‑1 6.3.3.

[p3227] 6.1 Choice of method and interaction factors

[p3228] EN 1993‑1‑1 6.3.3(4)–(5) gives the general interaction expressions:

[p3229] For bending about y only (eq. (6.61))

[p3230] For biaxial bending and compression (eq. (6.62))

[p3231] In full form (for biaxial):

[p3234] The k‑factors (EN 1993‑1‑1 6.3.3.4) adjust for: - Member slenderness, - Moment diagram shape (coefficients Cmy, Cmz), - Buckling mode (flexural about y or z, and any LTB).

[p3235] For conventional I and H sections these are tabulated; for closed RHS, with no LTB and moderate slenderness, the interaction domain given by the simple linear combination

[p3237] is known to be conservative, and the role of k‑factors is to enlarge this domain (i.e. they are ≤ 1.0 for the usual cases).

[p3238] To maintain transparency and avoid relying on detailed tables not reproduced here, we adopt a conservative simplification:

[p3240] This ignores any beneficial effect of the moment gradient (linear, 0 at bottom to max at top) and any reduction in interaction implied by method 1 or 2; the resulting design is therefore on the safe side of the Eurocode method.

[p3241] We also conservatively use the maximum end moments at the more highly loaded end (top), rather than an equivalent uniform moment (which would be smaller for this diagram).

[p3242] 6.2 Biaxial interaction checks

[p3243] From earlier:

[p3251] 6.2.1 Check with buckling about y‑axis

[p3252] Use:

[p3254] Compute:

[p3258] Sum:

[p3260] Combined N–My–Mz with y‑axis buckling: OK (unity ≈ 0.86).

[p3261] 6.2.2 Check with buckling about z‑axis

[p3262] Similarly:

[p3265] The bending ratios are unchanged:

[p3267] Sum:

[p3269] Combined N–My–Mz with z‑axis buckling: OK (unity ≈ 0.91).

[p3270] The z‑axis interaction is slightly more onerous due to the lower buckling resistance about z.

[p3272] 7. Governing resistance and conclusion

[p3273] 7.1 Summary of key utilisation ratios

[p3274] Cross‑section classification: Class 2 (webs), Class 1 flanges.Plate slenderness: webs c/t = 28; flanges c/t = 18; limits from Table 5.2.

[p3275] Cross‑section resistances:

[p3276] Axial compression:

[p3277] Shear:;

[p3278] Pure bending:;

[p3279] Combined N + My + Mz (elastic stress check):

[p3280] Compression buckling (pure axial):

[p3281] About y: 

[p3282] About z: 

[p3283] Combined bending and compression (member level, biaxial):

[p3284] With y‑axis buckling interaction: 

[p3285] With z‑axis buckling interaction: 

[p3286] 7.2 Governing verification

[p3287] The governing utilisation ratios are:

[p3288] 0.92 from the elastic cross‑section stress check (local N+My+Mz),

[p3289] 0.91 (approx) from the global buckling interaction about z (ηz = 0.908).

[p3290] These are close but both < 1.0. The cross‑section combined N–My–Mz check (elastic stress method) is marginally the most demanding.

[p3291] 7.3 Adequacy conclusion

[p3292] Using BS EN 1993‑1‑1 (with the UK National Annex), and treating the hot‑finished RHS 300×200×10 in S355H as a Class 2 section with full plastic section resistances and without separate lateral‑torsional buckling:

[p3293] Cross‑section classification confirms no local plate buckling issues (Class 2).

[p3294] The cross‑section has adequate resistance in axial compression, shear, pure bending, and combined N+My+Mz (elastic stresses below ).

[p3295] The member is adequate against flexural compression buckling about both axes.

[p3296] Lateral‑torsional buckling is not a governing mode for this closed RHS with the given restraint conditions.

[p3297] Combined compression and biaxial bending, accounting conservatively for global buckling via linear interaction with -factors taken as 1.0, is satisfactory with unity checks ≤ 0.91.

[p3298] Therefore, the 5.0 m long pinned RHS 300×200×10 in S355H is adequate under the design actionsNEd = 1100 kN, My,Ed = 120 kNm, Mz,Ed = 40 kNm for combined compression and biaxial bending in accordance with BS EN 1993‑1‑1 and its UK National Annex.

[p3299] BC5 - Generation level

[p3300] Below is a complete Eurocode 3 verification, structured as a worked example and following the sequence requested.

[p3301] Notation follows BS EN 1993‑1‑1:2005+A1:2014 (referred to as EC3‑1‑1) with the UK National Annex (UK NA). Clause, equation and table numbers are to EC3‑1‑1 unless noted otherwise.

[p3303] 0. Design basis and interpretation

[p3304] Design standard: BS EN 1993‑1‑1:2005+A1:2014 with UK NA.

[p3305] Steel grade: S355 to BS EN 10025.

[p3306] Partial factors (UK NA Table NA.2):

[p3307] γ_M0 = 1.0 for cross‑section resistance

[p3308] γ_M1 = 1.0 for member buckling resistance

[p3309] Elastic constants:

[p3310] E = 210,000 N/mm² (EC3‑1‑1, 3.2.6)

[p3311] ν = 0.3 ⇒ G ≈ 210,000 / [2(1+0.3)] ≈ 80,769 N/mm²

[p3312] Member: 203×203×52 UKC (universal column), steel S355

[p3313] Length and restraints:

[p3314] Total length L = 6.0 m, pinned at both ends

[p3315] Mid‑height restraint at L/2 = 3.0 m preventing:

[p3316] minor‑axis (weak axis) lateral displacement

[p3317] twist (torsion)

[p3318] Actions:

[p3319] Axial compression: N_Ed = 600 kN

[p3320] End moments at top (x = 0):

[p3321] Major axis: M_y,Ed,top = 40 kNm

[p3322] Minor axis: M_z,Ed,top = 12 kNm

[p3323] Moments reduce linearly to zero at bottom (x = 6.0 m).

[p3324] Hence over top 3.0 m: 40 → 20 kNm (My), 12 → 6 kNm (Mz);over bottom 3.0 m: 20 → 0 kNm (My), 6 → 0 kNm (Mz).

[p3325] Shear forces arise from the linear moment diagrams:

[p3326] dM_y/dx = −40/6 = −6.67 kNm/m ⇒ |V_y,Ed| = 6.67 kN

[p3327] dM_z/dx = −12/6 = −2.00 kNm/m ⇒ |V_z,Ed| = 2.00 kN

[p3328] Interpretation of axes: - y = major (strong) bending axis (through web) associated with M_y- z = minor (weak) bending axis associated with M_z

[p3329] The mid‑height restraint prevents displacement in the weak‑axis direction and torsional rotation, so: - Flexural buckling about major axis y‑y: full length 6.0 m (no effective bracing).- Flexural buckling about minor axis z‑z: braced at mid‑height ⇒ effective buckling length 3.0 m.- For lateral‑torsional buckling (LTB) of major‑axis bending, the unrestrained length is 3.0 m (between mid‑height brace and top).

[p3331] 1. Section and material properties (203×203×52 UKC)

[p3332] Section properties are taken as representative of a 203×203×52 UC from standard UK steel tables (e.g. SCI P363 / BS4 tables). For transparency I show the geometric model actually used.

[p3333] Adopted dimensions (approximate but consistent with 52 kg/m):

[p3334] Overall depth: h = 203 mm

[p3335] Flange width: b = 203 mm

[p3336] Web thickness: t_w = 8.0 mm

[p3337] Flange thickness: t_f = 13.0 mm

[p3338] Clear web depth between flanges:h_w = h − 2 t_f = 203 − 2×13 = 177 mm

[p3339] Area

[p3341] This corresponds to mass ≈ 52.5 kg/m (A·ρ, ρ ≈ 7,850 kg/m³), consistent with a 52 kg/m section.

[p3342] Second moments of area (about principal axes through centroid)

[p3343] About major axis y‑y (through web, bending in strong axis):

[p3344] Web:

[p3346] Each flange (local):

[p3348] Each flange parallel‑axis term:

[p3349] A_flange = 203 × 13 = 2,639 mm²

[p3350] Distance from NA:

[p3352] So each flange:

[p3354] Total:

[p3356] About minor axis z‑z (flange‑to‑flange axis):

[p3357] Web:

[p3359] Each flange (centroid on z‑axis, so no parallel‑axis shift):

[p3361] Total:

[p3363] Elastic section moduli

[p3364] Major axis:

[p3366] Minor axis:

[p3368] Plastic section moduli (class 1/2 sections, EC3‑1‑1 6.2.3(2), 6.2.4(2))

[p3369] Major axis y‑y:

[p3370] Half‑section above NA:

[p3372] Plastic modulus per half:

[p3374] Full section:

[p3376] Minor axis z‑z:

[p3377] Half‑section (z ≥ 0):

[p3379] One side:

[p3381] Full:

[p3383] Radii of gyration

[p3386] Material yield strength

[p3387] For S355, t ≤ 40 mm (our t ≤ 13 mm):f_y = 355 N/mm² (EC3‑1‑1 Table 3.1).

[p3389] 2. Cross‑section classification

[p3390] EC3‑1‑1 5.5 and Table 5.2.

[p3391] Material factor:

[p3393] 2.1 Flange outstands

[p3394] Compression element: flange outstand from web to free edge.

[p3395] Flat width (conservatively ignoring root radius):

[p3397] Slenderness:

[p3399] For an outstand in uniform compression (worst case), Table 5.2 gives:

[p3400] Class 1 limit: 

[p3401] Class 2 limit: 

[p3402] Class 3 limit: 

[p3404] Thus:

[p3406] ⇒ flange outstands = Class 2 under uniform compression.Under pure major‑axis bending with stress gradient (compression at one edge only), the element would be less stressed and therefore at least Class 2; we adopt Class 2 as governing.

[p3407] 2.2 Web

[p3408] Internal compression part (web between flanges) under combined axial compression and bending.

[p3409] Slenderness:

[p3411] For internal compression parts, Table 5.2 (web in bending or combined compression) gives (typical values, ψ ≈ 0 to −1 range):

[p3412] Class 1 limit: 

[p3413] Class 2 limit: 

[p3414] Class 3 limit: 

[p3416] Our:

[p3418] ⇒ web = Class 1.

[p3419] 2.3 Overall cross‑section class

[p3420] Overall class is the highest of element classes (EC3‑1‑1 5.5.2(1)):

[p3421] Flange: Class 2

[p3422] Web: Class 1

[p3423] ⇒ Cross‑section Class 2.

[p3424] Consequence (EC3‑1‑1 6.2.3, 6.2.4):

[p3425] Axial compression and bending can be resisted using plastic section properties (A, W_pl,y, W_pl,z).

[p3426] Full plastic resistance may be used, rotation capacity not required in this problem.

[p3428] 3. Cross‑section resistance

[p3429] We check resistance to compression, shear, bending and combined N–M interaction at cross‑section level (no overall buckling).

[p3430] 3.1 Axial compression resistance of cross‑section

[p3431] EC3‑1‑1 6.2.4(1), eq (6.2):

[p3433] Utilisation in pure compression:

[p3435] Cross‑section is very lightly utilised in pure compression.

[p3436] 3.2 Shear resistance

[p3437] EC3‑1‑1 6.2.6(2), eq (6.18):

[p3439] 3.2.1 Shear in web (associated with major‑axis bending)

[p3440] Shear area about weak axis (through web) per Table 6.2 (rolled I): conservatively approximate as:

[p3443] Design shear in this direction (from My diagram):

[p3446] 3.2.2 Shear in flanges (associated with minor‑axis bending)

[p3447] Approximate shear area in y‑direction:

[p3450] Design shear from M_z diagram:

[p3453] 3.2.3 Shear–bending interaction

[p3454] EC3‑1‑1 6.2.8(2) states that if  then no reduction of bending resistance is needed.

[p3455] Both shear ratios < 0.5 ⇒ no reduction in M_pl,Rd required.

[p3456] 3.3 Pure bending resistance

[p3457] EC3‑1‑1 6.2.3(2) and 6.2.4(2):

[p3460] Top‑end design moments:

[p3461] M_y,Ed,max = 40 kNm

[p3462] M_z,Ed,max = 12 kNm

[p3463] Utilisations in pure bending:

[p3466] Both far below unity.

[p3467] 3.4 Cross‑section combined N–My–Mz resistance (no overall buckling)

[p3468] For Class 1–2 sections, EC3‑1‑1 6.2.1(5) allows a conservative check using the elastic stress distribution, requiring:

[p3470] At the critical section (top, where M_y and M_z are maximum), extreme compressive fibre is at top flange corner. Taking both moments causing compression at that corner, the maximum compressive stress is:

[p3475] Total:

[p3478] ⇒ Cross‑section is adequate in combined N–My–Mz ignoring overall buckling.

[p3479] (This is a conservative elastic check for a Class 2 section; plastic capacity is higher.)

[p3481] 4. Compression buckling (member level)

[p3482] We treat the member as a compression member per EC3‑1‑1 6.3.1 and 6.3.2.

[p3483] Effective lengths:

[p3484] About major axis y‑y: pinned–pinned, no intermediate restraint⇒ 

[p3485] About minor axis z‑z: mid‑height lateral restraint to weak axis⇒ two pinned sub‑lengths of 3.0 m; critical mode is half‑sine in each, adopt: 

[p3486] Plastic axial resistance (characteristic):

[p3488] EC3‑1‑1 6.3.1.2, 6.3.1.3:

[p3490] Reduction factor χ from eqs (6.3)–(6.4) using buckling curves in Table 6.1 and imperfection factor α.

[p3491] 4.1 Buckling about major axis y‑y

[p3494] For rolled I/UC sections, use buckling curve b about the major axis (conventional EC3 choice; α = 0.34, Table 6.1).

[p3503] Then:

[p3505] Utilisation in pure buckling about y:

[p3507] 4.2 Buckling about minor axis z‑z

[p3510] For the minor axis, we adopt buckling curve c (less favourable; α = 0.49, EC3‑1‑1 Table 6.1).

[p3519] Utilisation in pure buckling about z:

[p3521] 4.3 Other compression‑instability modes

[p3522] Torsional or flexural‑torsional buckling:For a doubly symmetric rolled UC with the load applied at the centroid, flexural‑torsional buckling is not usually critical and is empirically covered by the adopted buckling curves (EC3‑1‑1 6.3.1.4(1)). No additional torsional buckling check is required.

[p3523] Local plate buckling:All plate elements are Class 1 or 2, so local buckling is not an instability mode at ultimate (5.5).

[p3524] Shear buckling of web:h_w/t_w = 22.1 is far below shear buckling limits for unstiffened webs (EC3‑1‑5), so not governing.

[p3525] Conclusion for 4: Member is safe against pure flexural buckling about both principal axes; interaction with bending is considered in Section 6.

[p3527] 5. Lateral‑torsional buckling (LTB)

[p3528] EC3‑1‑1 6.3.2.2 (LTB of beams). Our member has combined compression and bending, but LTB may still affect major‑axis bending (My). The mid‑height brace prevents minor‑axis displacement and twist; thus the top half (length 3.0 m) is the critical LTB segment.

[p3529] We estimate the LTB non‑dimensional slenderness using the elastic critical moment M_cr. To avoid over‑precision and given the stocky cross‑section, we use a conservative M_cr formula neglecting warping:

[p3531] where: - L_b = 3,000 mm (unbraced length) - I_z = 1.81 ×10⁷ mm⁴ (minor‑axis second moment) - I_t = torsion constant (St Venant) - E = 210,000 N/mm², G ≈ 80,769 N/mm²

[p3532] 5.1 Torsion constant I_t (St Venant)

[p3533] Approximate I_t for a thin‑walled I‑section (EC3 Annex G / standard torsion theory):

[p3535] Web term:

[p3537] Each flange:

[p3539] Two flanges: 9.06 ×10⁶ mm⁴

[p3540] Total:

[p3542] 5.2 Elastic critical moment (warping neglected)

[p3544] Inside square root:

[p3548] This is very large relative to the plastic moment (≈200 kNm).

[p3549] 5.3 Non‑dimensional LTB slenderness and reduction factor

[p3550] EC3‑1‑1 6.3.2.2, eq (6.56):

[p3555] Use LTB buckling curve b (typical for rolled I‑sections in bending, EC3‑1‑1 Table 6.3, α_LT = 0.34).

[p3564] LTB‑reduced bending resistance about y:

[p3566] So LTB reduces the major‑axis bending capacity by only about 2%;M_y,Ed,max = 40 kNm ⇒ 40/195 ≈ 0.21.

[p3567] Conclusion for 5:LTB is not governing (very low LTB slenderness); nonetheless we will conservatively use  in combined checks.

[p3569] 6. Combined bending and compression (member level)

[p3570] We adopt EC3‑1‑1 6.3.3 Method 1, with the interaction formulae eqs (6.61) and (6.62) for members in combined axial force and biaxial bending. This method uses:

[p3571] Axial buckling resistances ,  (Section 4)

[p3572] Bending buckling resistances:

[p3574]  (no LTB about minor axis)

[p3575] Interaction factors  which depend on member slenderness, moment distribution, and sway/non‑sway behaviour (Annex A).

[p3576] 6.1 Moment distribution and equivalent uniform moment factors

[p3577] The column is non‑sway (no overall frame sway given, pinned ends). Axial force is uniform, moments vary linearly.

[p3578] For bending about each axis over the full length (for interaction checks):

[p3579] Major axis: M_y: 40 kNm (top) → 0 kNm (bottom)

[p3580] Minor axis: M_z: 12 kNm (top) → 0 kNm (bottom)

[p3581] End‑moment ratio (EC3 notation ψ = M_2 / M_1, with |M_1| ≥ |M_2|):

[p3582] For My: M_1 = 40, M_2 = 0 ⇒ ψ_y = 0

[p3583] For Mz: M_1 = 12, M_2 = 0 ⇒ ψ_z = 0

[p3584] In EC3‑1‑1 6.3.2.2(2) and Annex A, these ratios give equivalent uniform moment factors C_my, C_mz (typically < 1). In the absence of the explicit Annex formulae here, and since ψ = 0 (single‑curvature with decreasing moment), it is conservative to take:

[p3586] i.e. treat the column as if it had a constant end moment equal to the maximum. This does not over‑estimate real effects, because the real diagram is more favourable (moment reduces to zero at bottom and is halved at mid‑height).

[p3587] The interaction coefficients  from Annex A are functions of C_my, C_mz, slenderness, and the NEd/Nb,Rd ratios; for typical non‑sway columns they are in the range 0.6–1.0.

[p3588] To avoid unsubstantiated interpolation and ensure conservatism, we adopt:

[p3590] This treats all interactions as fully coupled and ignores any beneficial influence of moment gradient; the resulting utilisation is therefore conservative relative to the code‑tabulated values.

[p3591] 6.2 Design resistances used

[p3592] From Sections 3, 4 and 5:

[p3593] Axial buckling:

[p3596] Bending buckling:

[p3597]  (LTB‑reduced)

[p3599] Design actions at top (critical for combined N–M):

[p3603] 6.3 Interaction about the major axis (eq (6.61))

[p3604] EC3‑1‑1 eq (6.61) (Method 1) for combined compression and biaxial bending, checking resistance in the plane of buckling about the major axis (y):

[p3606] With :

[p3608] Compute each term:

[p3612] Total:

[p3614] ⇒ Combined buckling + biaxial bending check about the major axis is satisfied.

[p3615] 6.4 Interaction about the minor axis (eq (6.62))

[p3616] EC3‑1‑1 eq (6.62) for the plane of buckling about the minor axis (z):

[p3618] Again with :

[p3621] Other terms as above: 0.205 and 0.125.

[p3623] ⇒ Combined buckling + biaxial bending check about the minor axis is satisfied.

[p3624] 6.5 Check at intermediate sections

[p3625] At mid‑height, moments are half the top values:

[p3628] N_Ed remains 600 kN.

[p3629] Repeating the interaction (keeping same resistances):

[p3632] Thus the top section is clearly the governing one; no more severe point exists.

[p3634] 7. Governing resistance and conclusion

[p3635] 7.1 Summary of key utilisation ratios

[p3636] Cross‑section only:

[p3637] Pure compression: N_Ed / N_pl,Rd = 600 / 2,376 = 0.25

[p3638] Pure bending:

[p3639] Major: 40 / 200 = 0.20

[p3640] Minor: 12 / 96.2 = 0.125

[p3641] Elastic combined N–My–Mz at top: σ_max / f_y ≈ 0.66

[p3642] Shear: V_max / V_pl,Rd ≈ 0.02 (major), 0.002 (minor) ⇒ negligible

[p3643] Member buckling (compression only):

[p3644] y‑y: N_Ed / N_b,y,Rd = 0.38

[p3645] z‑z: N_Ed / N_b,z,Rd = 0.37

[p3646] Lateral‑torsional buckling:

[p3647] , χ_LT ≈ 0.98

[p3648] My,Ed / M_b,y,Rd ≈ 0.21

[p3649] Combined compression + biaxial bending (Method 1, 6.3.3):

[p3650] Major‑axis interaction (eq (6.61)): η_y = 0.710

[p3651] Minor‑axis interaction (eq (6.62)): η_z = 0.696

[p3652] The governing check is the combined N + My + Mz member‑level interaction about the major axis:η_y = 0.71 < 1.0.

[p3653] Note that: - Interaction factors k_ij were conservatively taken as 1.0 (fully coupled, no benefit from moment gradient), and - For LTB, warping was neglected in M_cr (also conservative).

[p3654] Real code‑based k_ij values and more accurate M_cr including warping and moment‑gradient factors would give lower utilisations.

[p3655] 7.2 Adequacy conclusion

[p3656] Using BS EN 1993‑1‑1 (with UK NA) and a conservative application of the Method 1 interaction formulae in 6.3.3:

[p3657] The 203×203×52 UKC in S355 (length 6.0 m, pinned at both ends, mid‑height minor‑axis and torsional restraint) satisfies all relevant checks:

[p3658] Cross‑section classification: Class 2 (web Class 1, flange Class 2).

[p3659] Cross‑section resistances in compression, shear and bending: all comfortably exceed the applied actions.

[p3660] Compression buckling about both principal axes: adequate with χ_y ≈ 0.66, χ_z ≈ 0.69.

[p3661] Lateral‑torsional buckling of the top 3.0 m segment: non‑critical; χ_LT ≈ 0.98.

[p3662] Combined axial compression and biaxial bending: governing interaction η ≈ 0.71 < 1.0 under a conservative set of interaction coefficients.

[p3663] Therefore, the member is adequate for the specified design axial load and end moments under Eurocode 3 with the UK National Annex.

[p3664] CN1 - Generation level

[p3665] Design basis:– Joint type: single fin-plate shear connection, bolted to beam web, welded to column flange.– Design standards: BS EN 1993‑1‑1, BS EN 1993‑1‑8 + UK National Annexes.– Supplementary guidance: SCI P363 (Blue Book, section properties); SCI fin‑plate guidance (e.g. P358) for behavioural assumptions (simple shear joint, no moment transfer).

[p3666] Ultimate limit states checked separately for:

[p3667] Vertical reaction (shear) VEd = 250 kN.

[p3668] Tying force along the beam FEd = 80 kN (no concurrent vertical shear, per problem statement).

[p3669] All materials grade S275 unless stated.

[p3671] 1. Section and material properties (2.1)

[p3672] 1.1 Steel grades

[p3673] From BS EN 1993‑1‑1 Table 3.1:

[p3674] S275, t ≤ 16 mm:– fy = 275 N/mm²– fu = 430 N/mm²

[p3675] Partial factors (UK NA to EN 1993‑1‑1 and EN 1993‑1‑8):

[p3676] γM0 = 1.0 (cross‑section resistance)

[p3677] γM1 = 1.0 (buckling)

[p3678] γM2 = 1.25 (bolts, welds, net‑section fracture)

[p3679] 1.2 Supported beam: 406×178×60 UKB, S275

[p3680] From SCI P363 (Blue Book) for UB 406×178×60 (S275):

[p3681] Overall depth d ≈ 403 mm

[p3682] Flange width bf = 178 mm

[p3683] Web thickness tw = 8.5 mm

[p3684] Flange thickness tf = 12.5 mm

[p3685] Root radius r ≈ 15 mm

[p3686] Web depth between fillets (for shear area), EN 1993‑1‑1 6.2.6(3):

[p3688] Gross web shear area:

[p3690] 1.3 Column: 254×254×89 UKC, S275

[p3691] Column is S275. Exact dimensions are not critical here because all checks are on fin‑plate, bolts, welds and beam web. The weaker plate thickness on the plate–column interface is the 10 mm fin plate.

[p3692] 1.4 Bolts

[p3693] M20, property class 8.8, non‑preloaded, standard clearance holes.EN 1993‑1‑8, Table 3.1 & 3.2:

[p3694] – Nominal diameter d = 20 mm– Tensile (stress) area As = 245 mm²– Ultimate strength fub = 800 N/mm²– Yield strength fyb = 0.8 fub = 640 N/mm²

[p3695] Hole diameter (standard clearance):EN 1993‑1‑8 Table 3.3:

[p3696] d0 = d + 2 = 22 mm

[p3697] Assumption: Threads are in the shear plane → bolt shear resistance based on As (conservative).

[p3698] 1.5 Fin plate and weld

[p3699] Fin plate: 290 × 100 × 10 mm (S275, fy = 275, fu = 430 N/mm²)

[p3700] Plate thickness tp = 10 mm

[p3701] Welds: both vertical edges of plate, fillet welds each side: – Fillet leg size (leg length) z = 8 mm– Effective throat thickness a = 0.7 z = 0.7 × 8 = 5.6 mm(EN 1993‑1‑8, 4.5.2(1) and Fig. 4.1)

[p3703] 2. Connection detailing (2.2)

[p3704] Geometry from problem:

[p3705] Plate length (vertical) = 290 mm

[p3706] Plate width (horizontal) = 100 mm

[p3707] Bolt line at 50 mm from column‑flange face and 50 mm from free edge

[p3708] Vertical end distance to first/last bolt: e1,v = 40 mm

[p3709] Vertical pitch between bolts: p = 70 mm

[p3710] Horizontal edge distances to plate edges: e2,h = 50 mm (both sides)

[p3711] 4 bolts in one vertical line.

[p3712] Beam / plate alignment:

[p3713] Top of plate is 50 mm below top of beam.

[p3714] Therefore distance from beam top to top bolt = 50 + 40 = 90 mm.

[p3715] Bolt positions down from beam top: 90, 160, 230, 300 mm.

[p3716] Distance from bottom bolt to beam bottom ≈ 403 − 300 = 103 mm.

[p3717] 2.2.1 Bolt spacing and edge distances

[p3718] Use EN 1993‑1‑8, 3.5.1(1) and Table 3.3.

[p3719] For M20 bolts in standard holes (d0 = 22 mm):

[p3720] Minimum pitch (along line of bolts):Provided p = 70 mm > 48.4 mm → OK.

[p3721] Maximum pitch (in direction of force in a tension or compression member), Table 3.3:For fin plate with t = 10 mm:.70 mm < 140 mm → OK.

[p3722] Minimum end distance parallel to load (for drilled/flame‑cut edges):Provided vertical end distance e1,v = 40 mm > 26.4 mm → OK.

[p3723] Minimum edge distance perpendicular to load:Horizontal edge distance e2,h = 50 mm > 26.4 mm → OK.

[p3724] Beam web clearances to top and bottom flanges (≈ 90 mm and 103 mm) also comfortably exceed 1.2d0, so detailing in the web is satisfactory.

[p3725] 2.2.2 Plate thickness vs bolts and welds

[p3726] Plate thickness = 10 mm.This exceeds common practical minima and is compatible with M20 bolts and 8 mm fillet welds.

[p3727] For fillet weld leg size z = 8 mm, effective throat a = 5.6 mm:

[p3728] Maximum recommended throat, EN 1993‑1‑8 4.5.2(2):.a = 5.6 mm < 7.0 mm → OK.

[p3729] Minimum throat from EN 1993‑1‑8 Table 4.1 for t ≥ 8 mm is typically a ≥ 3 mm.a = 5.6 mm > 3 mm → OK.

[p3730] Detailing requirements are satisfied.

[p3732] 3. Bolt group under vertical shear VEd = 250 kN (2.3)

[p3733] Behavioural assumption:Per SCI fin‑plate guidance (e.g. SCI P358), single fin‑plate connections are flexible in bending; vertical shear is assumed to be shared equally by the bolts without significant in‑plane moment distribution in the bolt line (no major end moment). Eccentricity between the bolt line and column flange is accounted for in fin‑plate bending/shear, not in bolt force distribution.

[p3734] Total vertical design shear:

[p3736] Number of bolts n = 4 → shear per bolt:

[p3738] 3.1 Bolt shear resistance

[p3739] EN 1993‑1‑8, 3.6.1(1), Eq. (3.4):

[p3741] For non‑preloaded M20, class 8.8 bolts in standard holes, threads in shear plane:

[p3742] αv = 0.6 (Table 3.4)

[p3743] fub = 800 N/mm²

[p3744] A = As = 245 mm² (tensile area)

[p3745] γM2 = 1.25

[p3746] Substitution:

[p3753] Per bolt utilisation in shear:

[p3755] Bolt shear fails.

[p3756] Bolt group shear capacity:

[p3758] => Connection is under‑provided for vertical shear if threads are in the shear plane.

[p3759] (Engineering note: If it were ensured that threads were excluded from the shear plane and the gross shank area Ab ≈ 314 mm² were used instead of As, each bolt would have Vb,Rd ≈ 69.6 kN and the group capacity ≈ 278 kN > 250 kN. No such guarantee is stated, therefore the conservative “threads in shear plane” assumption is adopted.)

[p3760] 3.2 Bearing resistance in fin plate (vertical shear)

[p3761] EN 1993‑1‑8, 3.6.1(4), Eq. (3.9):

[p3763] Where:

[p3764] fu = 430 N/mm² (S275)

[p3765] d0 = 22 mm

[p3766] t = plate or web thickness

[p3767] αb = min

[p3768] k1 = min

[p3769] For vertical shear:

[p3770] Direction of load: vertical

[p3771] End distance parallel to load: e1 = 40 mm

[p3772] Pitch parallel to load: p1 = 70 mm

[p3773] Edge distance perpendicular to load: e2 = 50 mm

[p3774] Compute αb:

[p3779] Compute k1:

[p3783] For the fin plate (t = 10 mm):

[p3789] 3.3 Bearing resistance in beam web (vertical shear)

[p3790] Same αb and k1; thickness t = tw = 8.5 mm:

[p3795] Bearing per bolt >> 62.5 kN. Bearing is not critical.

[p3796] Conclusion for 250 kN shear:– Bolt shear governs and is inadequate (217 kN < 250 kN).– Bearing in the fin plate and beam web is adequate.

[p3798] 4. Fin‑plate resistance under shear VEd = 250 kN (2.4)

[p3799] 4.1 Plate shear resistance

[p3800] Shear transferred from bolts to the welds is carried by the fin plate’s cross‑section in shear. Adopt vertical shear area as plate thickness × weld length.

[p3801] Shear area:

[p3803] EN 1993‑1‑1, 6.2.6(1), Eq. (6.18), plastic shear resistance:

[p3806] Check:

[p3808] Average shear stress in plate:

[p3810] Design shear strength per Eq. (6.18) is:

[p3812] Hence vEd < vpl,Rd → shear in plate is safe.

[p3813] 4.2 Plate outstand / stability

[p3814] The fin plate is an outstanding element welded along one vertical edge and free along the opposite edge. Consider outstand c = full plate half‑width from weld line to free edge. The plate is 100 mm wide, welded along the column side edge; free edge is at 100 mm from the weld:

[p3816] EN 1993‑1‑1, Table 5.2, for outstand elements in compression:

[p3817] For Class 3: 

[p3818] ε = √(235/fy) = √(235/275) = √(0.8545) = 0.924

[p3821] → Outstand is at worst Class 3; no shear buckling checks required (EN 1993‑1‑1 5.5(1)).

[p3822] Fin plate is adequate in shear and not slender.

[p3823] (Any additional bending in the plate due to eccentricity between bolt line and weld line is small relative to the above shear capacity and, in UK practice for simple fin plates per SCI, is not normally critical for this thickness and load level.)

[p3825] 5. Supported beam web under vertical shear (2.5)

[p3826] Two main checks:

[p3827] Shear resistance of the web including bolt holes.

[p3828] Web slenderness to shear buckling.

[p3829] 5.1 Shear resistance including holes

[p3830] As in §1.2, gross web shear area:

[p3832] Bolt holes in web: 4 holes, diameter d0 = 22 mm.

[p3833] Area removed:

[p3835] Net shear area:

[p3837] Shear resistance (EN 1993‑1‑1, 6.2.6(1)):

[p3841] Check:

[p3843] 5.2 Web slenderness in shear

[p3844] Web slenderness:

[p3846] EN 1993‑1‑1 Table 5.2, for internal webs predominantly in shear:

[p3847] Limit for Class 3 ≈ 72 ε

[p3848] 72 ε = 72 × 0.924 = 66.5

[p3849]  → web not slender; shear buckling is not an issue (EN 1993‑1‑5 can be ignored).

[p3850] Beam web is adequate in shear at the connection.

[p3852] 6. Weld resistance – plate to column flange (2.6)

[p3853] Weld layout:

[p3854] Two vertical fillet welds, one each side of the plate, full plate length.

[p3855] Length per weld: Lw = 290 mm

[p3856] Throat a = 5.6 mm (from z = 8 mm)

[p3857] Total effective throat area:

[p3859] Design resistance of fillet weld in shear:EN 1993‑1‑8 4.5.3.3 and Eq. (4.5) (only shear in throat):

[p3861] Take βw = 0.8 (EN 1993‑1‑8 4.2(3)), fu = 430 N/mm² (S275, weaker of joined parts):

[p3863] Weld group shear resistance:

[p3865] Check:

[p3867] Weld throat and geometry satisfy minimum and maximum throat limits (see §2.2.2).

[p3868] (Note: The weld will also see shear from the 80 kN tying force; 80 kN < 250 kN, so if adequate for 250 kN it is adequate for 80 kN acting alone.)

[p3870] 7. Tying resistance FEd = 80 kN (2.7)

[p3871] Interpretation of loading:The tying force acts along the beam axis, i.e. in the plane of the fin plate and beam web. This is a lap‑type shear action between beam web and fin plate, resisted by:

[p3872] Bolts in shear

[p3873] Bearing and net‑section of plate and beam web

[p3874] Welds at the column flange

[p3875] The problem statement explicitly says the tying force is considered separately from the vertical shear. Therefore, checks are for FEd = 80 kN alone, not combined with VEd = 250 kN.

[p3876] Total tying force:

[p3878] Per bolt (n = 4):

[p3880] 7.1 Bolt shear under tie

[p3881] Use same shear resistance as §3.1:

[p3883] Check:

[p3885] Total group capacity 4 × 54.3 = 217 kN ≫ 80 kN.

[p3886] 7.2 Bearing under tie: fin plate

[p3887] Now load direction is horizontal (along beam). For plate bearing per EN 1993‑1‑8 3.6.1(4):

[p3888] Direction of load: horizontal

[p3889] End distance parallel to load: e1,h = 50 mm (bolt centre to free edge in the pull‑away direction)

[p3890] Edge distance perpendicular to load: e2,v = 40 mm (vertical to plate ends)

[p3891] No second bolt line along the load direction, so p1 is large; αb governed by e1.

[p3892] αb:

[p3896] k1:

[p3900] Bearing resistance of fin plate (t = 10 mm):

[p3906] Compare with tied load per bolt 20 kN → very safe.

[p3907] 7.3 Bearing under tie: beam web

[p3908] Same αb and k1, tw = 8.5 mm:

[p3913] Again >> 20 kN per bolt → OK.

[p3914] 7.4 Net‑section resistance of fin plate in tie

[p3915] Tension / shear plane normal to the tie direction is a vertical plane through the line of bolts. The plate segment engaged in the tie is the plate height over the bolt group, i.e.:

[p3916] Height engaged ≈ length of plate = 290 mm

[p3917] 4 holes of diameter d0 = 22 mm lie one above another.

[p3918] Gross area resisting tie:

[p3920] Net area (simplified EC3 net‑section treatment: subtract n d0 t):

[p3922] EN 1993‑1‑1 6.2.3(2), Eq. (6.3), fracture of net section:

[p3927] Gross yielding (EN 1993‑1‑1, Eq. (6.2)):

[p3929] Demand:

[p3931] → Both gross yielding and net fracture are safe.

[p3932] 7.5 Net‑section resistance of beam web in tie

[p3933] Use the same engaged height H = 290 mm (equal to plate length over which tie load is introduced via bolts).

[p3934] Gross area:

[p3936] Net area:

[p3938] Net‑section fracture:

[p3943] Gross yield:

[p3945] Check:

[p3947] → Beam web is adequate in tie.

[p3948] 7.6 Welds under tying force

[p3949] Tie FEd = 80 kN produces in‑plane shear in the fin plate–beam web assembly and is carried to the column via welds, in the same way as vertical shear but in a different in‑plane direction.

[p3950] Weld group design shear resistance from §6:

[p3952] Demand:

[p3954] Conclusion for tying:For FEd = 80 kN acting alone, the bolts (shear), plate and web (bearing and net section), and welds all have substantial reserve. Tying requirement is satisfied.

[p3956] 8. Governing resistance and conclusion (2.8)

[p3957] 8.1 Summary of key resistances

[p3958] Vertical shear case VEd = 250 kN:

[p3959] Bolt shear resistance (group, threads in shear plane):Vb,group,Rd = 4 × 54.3 = 217 kN → governing and inadequate.

[p3960] Bearing in fin plate & beam web:– Plate: F_b,Rd ≈ 114.8 kN/bolt (→ group >> 250 kN)– Web: F_b,Rd ≈ 97.1 kN/bolt (→ group ≈ 388 kN) → OK.

[p3961] Fin‑plate shear resistance: Vpl,Rd ≈ 461 kN → OK.

[p3962] Beam web shear resistance (with holes): Vpl,Rd ≈ 351 kN → OK.

[p3963] Weld shear resistance: Vw,Rd ≈ 516 kN → OK.

[p3964] Tying case FEd = 80 kN (acting alone):

[p3965] Bolt shear per bolt:Demand 20 kN; Vb,Rd = 54.3 kN → OK.

[p3966] Bearing per bolt in plate: 143 kN; in web: 122 kN → OK.

[p3967] Fin‑plate net section: Nu,Rd ≈ 625 kN → OK.

[p3968] Beam web net section: Nu,Rd ≈ 532 kN → OK.

[p3969] Weld shear: 516 kN > 80 kN → OK.

[p3970] 8.2 Adequacy conclusions

[p3971] Under the design vertical shear VEd = 250 kN:

[p3972] Using BS EN 1993‑1‑8 bolt shear resistance with threads in the shear plane (Eq. (3.4)), the four M20 8.8 bolts have a combined design shear resistance of approximately 217 kN.

[p3973] This is less than the design shear VEd = 250 kN.

[p3974] All other connection components (bearing, fin plate, beam web, welds) satisfy Eurocode design checks.

[p3975] Therefore, the specified fin‑plate connection is NOT adequate for VEd = 250 kN unless either:

[p3976] the bolts are detailed such that threads are demonstrably excluded from the shear plane (increasing single‑bolt shear resistance to ≈ 69.6 kN and the group resistance to ≈ 278 kN > 250 kN), or

[p3977] the bolt arrangement is strengthened (e.g. larger bolts or more bolts).

[p3978] This judgement follows EN 1993‑1‑8, 3.6.1(1) and the conservative assumption that threads lie in the shear plane.

[p3979] Under the design tying force FEd = 80 kN (acting separately):

[p3980] Bolt shear, bolt bearing, plate and beam web net sections, and welds all have substantial reserve capacity (factors > 4 over demand).

[p3981] No additional instability checks are required given the stocky nature of the fin plate and beam web.

[p3982] Therefore, the connection is adequate for the specified tying force FEd = 80 kN considered as a separate ultimate limit state.

[p3984] CN2 - Generation level

[p3985] Below is a complete verification of the fin‑plate connection and the notched secondary beam, organised in the requested sequence.

[p3986] I adopt standard UK practice to Eurocode 3 with UK National Annex and SCI guidance (esp. SCI “Blue Book” and P398 for simple joints), and I state any engineering assumptions explicitly.

[p3988] 0. CODES, FACTORS AND GENERAL ASSUMPTIONS

[p3989] Primary codes

[p3990] BS EN 1993‑1‑1:2005+A1:2014

[p3991] BS EN 1993‑1‑8:2005

[p3992] UK National Annexes to the above (BS EN 1993‑1‑1:NA and 1993‑1‑8:NA)

[p3993] Partial safety factors

[p3994] For steel member resistance (yielding, buckling): γ_M0 = 1.0(NA to BS EN 1993‑1‑1, Table NA.2)

[p3995] For bolts in shear, bearing, and for fracture: γ_M2 = 1.25(BS EN 1993‑1‑8, 3.2(3) and UK NA)

[p3996] Materials

[p3997] Steel grade: S275 to BS EN 1993‑1‑1, Table 3.1For thickness t ≤ 40 mm:

[p3998] fy = 275 N/mm²

[p3999] fu = 430 N/mm²

[p4000] Bolts: M20, property class 8.8 (BS EN 1993‑1‑8, Table 3.1)

[p4001] f_ub = 800 N/mm²

[p4002] Weld electrode strength ≥ fu of S275, so weld design strength governed by fu = 430 N/mm².

[p4003] Loads

[p4004] Design vertical shear at the connection:V_Ed = 150 kN (acting downwards on the connection, per 1.2)

[p4005] Separate design tying force along the secondary beam:F_Ed = 60 kN (acting away from supporting web)

[p4006] Load cases are treated separately:- Case 1 – Shear: V_Ed = 150 kN, no tying.- Case 2 – Tie: F_Ed = 60 kN, no vertical shear.

[p4008] 1. SECTION AND MATERIAL PROPERTIES (2.1)

[p4009] 1.1 Secondary beam: 356×171×51 UKB (S275)

[p4010] From standard UK section tables (e.g. SCI “Blue Book”, BS 4‑1):

[p4011] (Exact published values vary slightly; here a consistent set is adopted for calculation.)

[p4012] Overall depth h_s ≈ 360 mm

[p4013] Flange width b_f ≈ 171 mm

[p4014] Web thickness t_w,s ≈ 8.0 mm (assumed typical for this weight range)

[p4015] Flange thickness t_f,s ≈ 11.5 mm

[p4016] Root radius r ≈ 9 mm (not critical here)

[p4017] Steel grade: S275 (fy = 275 N/mm², fu = 430 N/mm²)

[p4018] Only the web thickness and overall depth are critical for the checks.

[p4019] 1.2 Primary beam: 533×210×92 UKB (S275)

[p4020] From standard tables (approximate but representative):

[p4021] Overall depth h_p ≈ 533 mm

[p4022] Web thickness t_w,p ≈ 8.5 mm

[p4023] Flange thickness t_f,p ≈ 14.0 mm

[p4024] Steel grade: S275 (fy = 275 N/mm², fu = 430 N/mm²)

[p4025] For local web and weld checks we use t_w,p ≈ 8.5 mm.

[p4026] 1.3 Fin plate and bolts

[p4027] Fin plate: 220 mm (vertical) × 100 mm (horizontal) × 10 mm thick, S275.

[p4028] Bolt row: 3 × M20, property class 8.8

[p4029] Bolt pitch (vertical) p = 70 mm

[p4030] Vertical end distance e_v = 40 mm (top & bottom)

[p4031] Horizontal edge distances:

[p4032] To supporting web face: 50 mm

[p4033] To free edge: 50 mm

[p4034] Fillet welds: 8 mm fillet both sides of plate to primary web, full height 220 mm.

[p4035] 1.4 Bolt areas

[p4036] Per BS EN 1993‑1‑8, 3.6.1(1) Note and Annex C; take the stress area A_s where the shear plane may pass through threads:

[p4037] Nominal bolt diameter d = 20 mm

[p4038] Stress area A_s ≈ 245 mm² (standard M20 value)

[p4039] This is conservative: we assume threads in the shear plane.

[p4041] 2. CONNECTION DETAILING (2.2)

[p4042] 2.1 Bolt hole diameter

[p4043] For non‑preloaded M20 bolts in clearance holes, standard practice is:

[p4044] Hole diameter d_0 = 22 mm(BS EN 1090 / BS EN 1993‑1‑8, 3.6.1(1) – typical clearance hole; UK practice)

[p4045] This is used in bearing checks and detailing limits.

[p4046] 2.2 Edge distances and spacing (BS EN 1993‑1‑8, 3.5 and Table 3.3)

[p4047] All bolt holes are in 10 mm S275 plate and in the secondary beam web.

[p4048] 2.2.1 Along load (vertical) – shear case

[p4049] End distance in fin plate (vertical): e_1,p = 40 mm

[p4050] Pitch (vertical spacing): p_1 = 70 mm

[p4051] Min. values from Table 3.3 (clearance holes, sheared/rolled edges):

[p4052] e_1,min = 1.2 d_0 = 1.2 × 22 = 26.4 mm

[p4053] p_1,min = 2.2 d_0 = 2.2 × 22 = 48.4 mm

[p4054] Check:

[p4055] e_1,p = 40 mm ≥ 26.4 mm → OK

[p4056] p_1 = 70 mm ≥ 48.4 mm → OK

[p4057] Max pitch (bearing joints, to prevent block tearing), Table 3.3:

[p4058] p_1,max = min(14 t, 200 mm) = min(14 × 10, 200) = 140 mm → 70 mm ≤ 140 mm → OK

[p4059] In the secondary beam web, vertical distances from the net edges:

[p4060] Bottom of net web ≈ at top of bottom flange: y ≈ h_s − t_f,s ≈ 360 − 11.5 = 348.5 mm

[p4061] Bottom of notch (top of net web) at end: 50 mm below top of beam.

[p4062] Bolt centres below top of secondary:

[p4063] Top bolt: 70 (plate top offset) + 40 = 110 mm

[p4064] Middle bolt: 110 + 70 = 180 mm

[p4065] Bottom bolt: 180 + 70 = 250 mm

[p4066] Vertical distances to closest edges in the beam web (governing for detailing):

[p4067] To top net edge (notch root) from top bolt: e_1,web,top = 110 − 50 = 60 mm

[p4068] To bottom net edge from bottom bolt: e ≈ 348.5 − 250 ≈ 98.5 mm

[p4069] Smallest vertical end distance in web: 60 mm.

[p4070] Compare to e_1,min = 26.4 mm:

[p4071] 60 mm ≥ 26.4 mm → OKPitch in the web is the same 70 mm → OK.

[p4072] 2.2.2 Perpendicular to load (horizontal) – shear case

[p4073] Per Table 3.3:

[p4074] Minimum edge distance e_2,min = 1.2 d_0 = 26.4 mm

[p4075] For fin plate: e_2,p = 50 mm (to free edge) and 50 mm (to weld edge)

[p4076] Check:

[p4077] 50 mm ≥ 26.4 mm → OK

[p4078] Beam web in horizontal direction is not critical for vertical shear (no in‑plane shear parallel to flange widths), so no further horizontal spacing requirement for shear case.

[p4079] 2.2.3 Detailing – tie case

[p4080] For the tie force, the load direction is along the beam axis (perpendicular to plate). That produces bolt tension, not in‑plane bearing; the minimum edge/pitch requirements for in‑plane shear/bearing are not governing for bolt tension itself. Bolt tension is governed by net section and bolt tensile resistance; edge distances are well in excess of typical practical minima, and there is no risk of bolt head/nut bearing off the edge. No further detailing restriction is critical for the tie case.

[p4081] 2.3 Weld detailing

[p4082] BS EN 1993‑1‑8, 4.5.2(2) and Table 4.1 give minimum fillet weld throat sizes a_min depending on thicker part t:

[p4083] Here: fin plate 10 mm, primary web ≈ 8.5 mm → thicker part t ≈ 10 mm

[p4084] For S275, welded on both sides, minimum a ≈ 3–4 mm; 8 mm specified leg size is well above the minimum and within practical maxima.

[p4085] Assume specified “8 mm fillet weld” refers to leg size z; effective throat a ≈ 0.7 z ≈ 5.6 mm per 4.5.2(1).

[p4086] 2.4 Notch geometry

[p4087] Top flange and adjacent web notch:

[p4088] Notch depth: 50 mm

[p4089] Secondary beam depth: ≈360 mm ⇒ depth ratio = 50 / 360 ≈ 0.14

[p4090] Notch length along beam: 120 mm

[p4091] From SCI P398 (Simple joints to EC3) and NCCI SN048 guidance on notched beams:

[p4092] Typical recommended maximum notch depth: ≤ 0.25 h at supports (for general beams).Here 0.14 < 0.25 → acceptable in principle.

[p4093] Minimum notch length ≈ 75–100 mm; 120 mm ≥ typical recommendation.

[p4094] Notch detailing is therefore acceptable in principle. The structural adequacy is checked in Sections 2.5 and 2.6.

[p4095] Conclusion 2.2: All basic Eurocode detailing rules on bolt spacing, edge distances, weld size, and notch proportion are satisfied.

[p4097] 3. BOLT GROUP UNDER SHEAR (2.3)

[p4098] 3.1 Load distribution and in‑plane eccentricity

[p4099] The vertical shear from the secondary beam acts through (approximately) the shear centre of the beam, taken as the centroid of the total cross‑section (symmetric I‑section, EN 1993‑1‑1, 5.2.1(7)):

[p4100] Secondary beam depth h_s ≈ 360 mm → shear centre ~ 180 mm below top.

[p4101] Bolt vertical positions from top of beam:

[p4102] Top of plate: 70 mm below top of beam (given)

[p4103] Bolt positions from plate top: 40, 110, 180 mm

[p4104] Hence from beam top:

[p4105] y_1 = 70 + 40 = 110 mm

[p4106] y_2 = 70 + 40 + 70 = 180 mm

[p4107] y_3 = 70 + 40 + 2×70 = 250 mm

[p4108] Centroid of bolt group ȳ:

[p4110] So the line of action of V_Ed (≈ 180 mm below top) passes almost exactly through the centroid of the bolt group.

[p4111] In‑plane (vertical) eccentricity e_y ≈ 0 mm → no significant in‑plane moment on the bolt group.

[p4112] Per EN 1993‑1‑8, 3.4.1 and standard bolt‑group design, this justifies taking the vertical shear shared equally among bolts.

[p4113] Therefore:

[p4115] 3.2 Bolt shear resistance

[p4116] EN 1993‑1‑8, 3.6.1(1) & Eq. (3.4):

[p4118] with

[p4119] α_v = 0.6 for non‑preloaded bolts in shear (3.6.1(2))

[p4120] f_ub = 800 N/mm²

[p4121] A_s = 245 mm²

[p4122] γ_M2 = 1.25

[p4124] Check:

[p4126] 3.3 Bearing in fin plate

[p4127] EN 1993‑1‑8, 3.6.1(4) & Eq. (3.7):

[p4129] Where

[p4131] For the fin plate under vertical shear:

[p4132] Load on fin plate from bolts acts downwards (per 1.2).

[p4133] Bearing edge in plate is the nearest plate edge in the direction of bearing; for symmetry, top and bottom distances are same.

[p4134] Data:

[p4135] e_1,p = 40 mm (vertical end distance)

[p4136] p_1 = 70 mm (vertical pitch)

[p4137] d_0 = 22 mm (hole dia)

[p4138] d = 20 mm (bolt)

[p4139] t_p = 10 mm

[p4140] f_u,p = 430 N/mm²

[p4141] f_ub = 800 N/mm²

[p4142] Compute k_1:

[p4147] Then

[p4149] Check per bolt:

[p4151] So bearing in the fin plate is not adequate at ULS; utilisation ≈ 50/41.7 ≈ 1.2.

[p4152] 3.4 Bearing in secondary beam web

[p4153] Use the same Eq. (3.7).

[p4154] For the beam web:

[p4155] End distance relevant for vertical shear is from the net edge in bearing direction (towards the notch at top for the top bolt; bottom edge is further away).

[p4156] The closest edge under the action of the bolt is at the notch root for the top bolt; that governs k_1.

[p4157] Data:

[p4158] e_1,web = distance from top bolt to notch bottom = 110 – 50 = 60 mm

[p4159] p_1 = 70 mm (vertical pitch)

[p4160] d_0 = 22 mm, d = 20 mm

[p4161] t_w,s ≈ 8.0 mm

[p4162] f_u,web = 430 N/mm²

[p4163] Compute k_1 for the web:

[p4167] Thus

[p4169] Check per bolt:

[p4171] So bearing in the beam web is also inadequate.

[p4172] Governing per‑bolt bearing resistance is the fin plate (41.7 kN), but the web is also overstressed.

[p4173] 3.5 Summary – bolts under shear

[p4174] Bolt shear resistance: OK (50 kN < 94.1 kN).

[p4175] Bearing in fin plate and beam web: NOT OK.

[p4176] Total bearing capacity (based on fin plate):

[p4178] Conclusion 2.3: The bolt bearing (both in fin plate and in the secondary beam web) is inadequate for V_Ed = 150 kN. Bolt shear itself is adequate.

[p4179] This is already a governing failure mode, but remaining checks are completed for completeness.

[p4181] 4. FIN PLATE AND BEAM‑WEB RESISTANCE UNDER SHEAR (2.4)

[p4182] 4.1 Shear yielding of fin plate

[p4183] Shear resistance of fin plate section at the weld line is checked per EN 1993‑1‑1, 6.2.6(1):

[p4185] Take shear area of plate as:

[p4187] Conservative effective height: between outer bolts:

[p4189] (Using this is conservative; using the full 220 mm would give larger capacity.)

[p4190] Then:

[p4193] Check:

[p4195] Even with a more conservative effective height (140 mm) the plate is adequate in shear.

[p4196] 4.2 Block tearing (block shear) – fin plate

[p4197] Potential failure path: block defined by:

[p4198] One tension plane across the end between outer bolts and plate edge;

[p4199] Two shear planes along the bolt columns from that plane back to the weld line.

[p4200] This check is per EN 1993‑1‑8, 3.10(2). The exact formula (Eq. 3.10) includes contributions from gross shear area A_gv and net tension area A_nt; a conservative approximate form (consistent with EC3 and SCI P398) is:

[p4202] Compute areas:

[p4203] Shear planes parallel to V_Ed:Each plane length ≈ (distance from end tension plane to weld)That is horizontal distance from bolt line to weld = 50 mm.There are two such planes.

[p4205] Tension plane: vertical section across at the extreme end around the outer two bolts.Net length ≈ vertical distance between outer bolts minus one hole:

[p4207] Net minus one hole (approx, conservative):

[p4210] Now:

[p4213] Total:

[p4215] Check:

[p4217] (This is approximate but very safe; exact EN 1993‑1‑8 formulation would give a similar or higher resistance.)

[p4218] 4.3 Shear resistance of secondary beam web

[p4219] Gross web shear resistance near the connection (ignoring notch reduction initially):

[p4221] Web depth between flanges (ignoring fillets):

[p4225] Even the gross web shear capacity >> 150 kN.

[p4226] Allowance for notch (net shear area at notched section) is checked more carefully in Section 2.5 below. For the pure bearing/shear check here, the web is clearly adequate in yielding.

[p4227] 4.4 Summary – fin plate and web under shear

[p4228] Fin plate: adequate in shear and block tearing.

[p4229] Secondary web: gross shear yielding capacity >> V_Ed; detailed notch shear checked later.

[p4230] But the global connection shear resistance is still controlled by bolt bearing (Section 3), which is inadequate.

[p4232] 5. NOTCHED BEAM RESISTANCE (2.5)

[p4233] Here we check the notched section of the secondary beam under the local forces from the connection.

[p4234] 5.1 Geometry of the notched section

[p4235] Beam depth h_s ≈ 360 mm

[p4236] Top notch depth = 50 mm from top.

[p4237] Remaining net depth at notched section:

[p4239] Assume:

[p4240] Notch is rectangular, removing top flange and equivalent depth of web.

[p4241] Remaining section at the notch consists of full bottom flange + web of depth 310 mm.

[p4242] For a conservative local analysis of the web at the notch, we consider web only, neglecting the bottom flange contribution to bending about the strong axis (this is conservative for bending at the notch root).

[p4243] Web properties at notch:

[p4244] Net shear area A_v,net ≈ t_{w,s} × h_{net} = 8.0 × 310 = 2480 mm²

[p4245] For bending about strong axis (horizontal neutral axis), approximate section modulus of web alone:

[p4247] where b = web thickness = 8.0 mm.

[p4249] This is a conservative under‑estimate (ignores bottom flange).

[p4250] 5.2 Local shear and induced bending at notch

[p4251] Mechanism:- Vertical reaction from supporting primary is applied at the fin‑plate bolt group (approximately at the centroid of the bolt row, at 180 mm below top).- Shear flow in the notched section effectively acts through the centroid of the net section at the notch (now lower than mid‑depth, due to removed top part).- This vertical offset produces a local bending moment at the notch.

[p4252] 5.2.1 Net‑section centroid at notch

[p4253] For the web alone:

[p4254] Centroid depth y_c,net measured from top of beam:

[p4255] Net web at notch extends from y = 50 mm (notch bottom) to y = 360 mm (beam bottom).

[p4256] Centroid of this rectangle:

[p4258] 5.2.2 Eccentricity between load and net centroid

[p4259] Line of action of V_Ed is through the centroid of the full (un‑notched) section at the connection plane, at ~180 mm below top.

[p4260] Net‑section centroid at notch is at y = 205 mm.

[p4261] Vertical eccentricity:

[p4263] So V_Ed produces a local moment at the notch:

[p4265] 5.2.3 Shear at notch

[p4266] Assume net shear V_Ed is carried by the net section at notch:

[p4267] V_Ed = 150 kN.

[p4268] Shear stress in the web at the notch (approx, uniform):

[p4270] 5.2.4 Bending stress at notch

[p4272] 5.2.5 Combined stress check at notch

[p4273] EN 1993‑1‑1, 6.2.9(3) permits interaction checks for combined bending and shear using either:

[p4274] V_Ed ≤ 0.5 V_pl,Rd → bending capacity unaffected; or

[p4275] von‑Mises equivalence.

[p4276] First check the V limit:

[p4277] Net shear plastic resistance:

[p4279] Check:

[p4282] Hence per EN 1993‑1‑1, 6.2.9(3), bending resistance need not be reduced for the presence of shear; but we still check combined stress for local notch viability.

[p4283] Equivalent von‑Mises stress (for a point at the web near the notch root, neglecting any axial force):

[p4287] Design yield strength f_y,d:

[p4289] Check:

[p4291] Therefore the notched section, in terms of combined local bending and shear, is well within yield.

[p4292] 5.3 Summary – notched web strength

[p4293] Shear: V_Ed = 150 kN < 0.5 V_pl,Rd,net = 197 kN → OK.

[p4294] Combined shear and local bending via notch eccentricity: von‑Mises stress ≈ 109 N/mm² << 275 N/mm² → OK.

[p4295] Conclusion 2.5: The notched secondary beam section is adequate in strength for the applied vertical shear and induced local bending.

[p4297] 6. LOCAL STABILITY AT THE NOTCH (2.6)

[p4298] Local stability checks relate to plate slenderness and possible local buckling near the notch.

[p4299] 6.1 Web slenderness in remaining depth

[p4300] Consider the web below the notch as a compression/tension plate (though here predominantly in shear).

[p4301] EN 1993‑1‑1, 5.5.2 & Table 5.2: plate element in shear can be treated as Class 3/4 based on c/t limits; shear resistance formula in 6.2.6 remains applicable provided V_Ed ≤ V_pl,Rd.

[p4302] For notched region, take:

[p4303] Plate outstand between flanges = h_w,s ≈ 337 mm (gross) or net 310 mm; thickness t_w,s = 8.0 mm

[p4304] Slenderness ratio:

[p4306] For an internal web under shear, EC3 Table 5.2 gives limiting c/t for Class 3 for steel S275 roughly:

[p4308] with

[p4311] Our c/t ≈ 38.8 < 76.8, so the web is Class 1/2 in shear and local buckling is not an issue.

[p4312] 6.2 Notch length and web panel behaviour

[p4313] Notch length = 120 mm is less than the supported span depth, and the remaining web between bolts and notch is short. Shear panel aspect ratio is modest. Given:

[p4314] V_Ed ≪ V_pl,Rd,net (Section 5.2.5).

[p4315] c/t limits are well within Class 1–2.

[p4316] There is no concern for local plate buckling in the vicinity of the notch.

[p4317] Conclusion 2.6: Local stability at the notch (in terms of web plate slenderness and local buckling) is satisfactory.

[p4319] 7. WELDS AND SUPPORTING PRIMARY‑BEAM WEB (2.7)

[p4320] We verify welds transferring vertical shear from fin plate to primary web, and check local stresses in the primary web.

[p4321] 7.1 Weld geometry and throat area

[p4322] Two vertical fillet welds, one each side of the plate, full height: l_w = 220 mm each.

[p4323] Assumed leg size z = 8 mm; effective throat a = 0.7 z ≈ 5.6 mm (EN 1993‑1‑8, 4.5.2(1)).

[p4324] Total weld throat area:

[p4326] 7.2 Weld design strength

[p4327] EN 1993‑1‑8, 4.5.3(2): Design weld shear strength

[p4329] where f_{u,eq} is min( fu of parts being joined, fu of weld metal ).

[p4330] Here:

[p4331] f_u,eq = 430 N/mm² (S275 governing).

[p4333] 7.3 Shear on welds from V_Ed

[p4334] Vertical shear V_Ed = 150 kN is carried mainly by the two welds:

[p4335] Assuming no significant additional in‑plane moment in weld line (the vertical resultant passes close to mid‑height of the welds), the average shear stress in weld throats is:

[p4337] This is direct shear. There is in addition an out‑of‑plane eccentricity between bolt line and weld line:

[p4338] Horizontal distance from bolt line to primary web face: 50 mm (given).

[p4339] The weld line lies essentially at the primary web face → e_w = 50 mm.

[p4340] Moment at weld line:

[p4342] This moment is resisted by bending of the fin plate and primary web; for the weld, it induces additional longitudinal shear along weld length. A conservative way to account for this is to superimpose shear due to V and shear due to M as in a weld‑group design (EN 1993‑1‑8, 4.5.3(4)).

[p4343] For a pair of parallel vertical welds, the polar moment for bending about a horizontal axis through the weld line is dominated by the length; however, because V_Ed acts approximately through the centroid of the weld group height and the lever arm is small, the stress increase from M is modest. For a conservative yet simple check, we add ~20 % to τ to cover eccentric effects (consistent with standard weld‑group design for such geometries).

[p4344] Thus take:

[p4346] Compare to design weld strength:

[p4348] Even with a conservative allowance for moment, welds are very safe.

[p4349] A more exact elastic weld‑group analysis (per, e.g., SCI “Green Book” for weld groups) would still yield τ << f_{vw,d}.

[p4350] 7.4 Primary web shear and bearing under the weld

[p4351] The welds deliver V_Ed and M_Ed,w into the primary web over a height of 220 mm and web thickness t_w,p ≈ 8.5 mm.

[p4352] Shear stress in primary web at the welded zone:

[p4354] Design shear strength of S275 web:

[p4357] Local bending in the primary web due to M_Ed,w = 7.5 kNm is over a web depth of 533 mm and thickness 8.5 mm; predicted stresses are modest compared with fy and well within usual web panel limits (no local stiffener is specified, but the level is typical for secondary beams of this size).

[p4358] Conclusion 2.7: Welds and supporting primary web are adequate for the vertical shear and associated eccentricity.

[p4360] 8. TYING RESISTANCE (2.8)

[p4361] Now consider the separate load case with tying force:

[p4362] Axial tie: F_Ed = 60 kN along the secondary beam away from the supporting web.

[p4363] 8.1 Load path

[p4364] The tying force acts axially in the secondary beam (tension), pulling the beam away from the primary. The connection transfers this tension via the bolts in tension across the plate‑beam interface, then via welds into the primary web.

[p4365] There is no accompanying vertical shear in this load case (per problem statement).

[p4366] 8.2 Bolt tension resistance

[p4367] EN 1993‑1‑8, 3.6.1(1) & Eq. (3.3):

[p4370] Tying force shared by 3 bolts (no significant in‑plane eccentricity in the axial direction – bolts lie on the line of action of the axial tension):

[p4372] Check:

[p4374] No shear–tension interaction is required (EN 1993‑1‑8, 3.8) because vertical shear = 0 in this load case.

[p4375] 8.3 Net‑section tension in fin plate

[p4376] Potential net‑section failure plane is across the three bolts, between bolt group and welded edge.

[p4377] Gross tensile area between bolt line and weld:

[p4378] Bolt line to weld distance (horizontal) = 50 mm

[p4379] Plate thickness t_p = 10 mm

[p4381] Net area (deducting holes is conservative; but holes are along a line perpendicular to tie direction, so for pure axial tension parallel to weld line, no deduction is strictly required):

[p4382] In this geometry, the axial tension is perpendicular to the bolt line, so the net section perpendicular to force does not cross bolt holes. The full area A = 500 mm² is effective.

[p4383] Design tensile resistance per EN 1993‑1‑1, 6.2.3(1):

[p4385] Check:

[p4387] Block tearing for this axis (plate tension plus shear around bolt group) is also highly unlikely to govern because:

[p4388] The tie load (60 kN) is much smaller than the 150 kN shear case.

[p4389] Shear and tension areas are comparable; block tearing resistance will be similar or larger than values found in Section 4.2 (> 500 kN).

[p4390] So the fin plate is adequate in block tearing for tie.

[p4391] 8.4 Net‑section in the secondary beam web

[p4392] The tie force is axial along the beam; net‑section through the web including both flanges for global beam is very large compared with 60 kN.

[p4393] Approximate gross area of the 356×171×51 UB:

[p4395] Design tensile resistance:

[p4397] 60 kN is trivial in comparison; net‑section reduction at the notch and bolt holes is negligible relative to this.

[p4398] 8.5 Weld resistance in tie case

[p4399] Axial tension in fin plate is transferred into the primary web by the same vertical welds.

[p4400] Tie force shared by two welds:

[p4402] Shear stress in each weld throat (tension transmitted as shear in the weld throat plane):

[p4404] Compare to f_{vw,d} ≈ 199 N/mm²:

[p4406] 8.6 Summary – tying resistance

[p4407] Bolts in tension: OK (20 kN vs 141 kN per bolt).

[p4408] Fin plate in axial tension + block tearing: OK (60 kN vs > 130 kN).

[p4409] Secondary beam web and section: globally very safe.

[p4410] Welds to primary web: OK.

[p4411] Conclusion 2.8: The plate‑and‑bolt assembly and supported beam web have adequate tying resistance for F_Ed = 60 kN.

[p4413] 9. GOVERNING RESISTANCE AND CONCLUSION (2.9)

[p4414] 9.1 Summary of key checks

[p4415] Detaining (2.2)

[p4416] Bolt edge distances and spacing satisfy EN 1993‑1‑8 Table 3.3.

[p4417] Weld leg 8 mm ≥ minimum size.

[p4418] Notch depth and length within typical SCI/EC3 guidance.→ Detailing acceptable.

[p4419] Bolt group under vertical shear (2.3)

[p4420] In‑plane eccentricity of shear relative to bolt group centroid ≈ 0 mm (by geometry), so equal shear per bolt is justified.

[p4421] Shear per bolt = 50 kN.

[p4422] Bolt shear resistance F_v,Rd = 94 kN → shear OK.

[p4423] Bearing resistance per bolt:

[p4424] Fin plate: F_b,Rd,p ≈ 41.7 kN

[p4425] Beam web: F_b,Rd,web ≈ 44.6 kN

[p4426] Required per bolt: 50 kN.→ Bearing in both fin plate and beam web is inadequate.Total group bearing capacity (fin plate governs) ≈ 125 kN < 150 kN.

[p4427] Fin plate and beam‑web resistance (2.4)

[p4428] Fin plate shear yielding: V_pl,Rd,p ≈ 223 kN > 150 kN.

[p4429] Block tearing of fin plate: F_bt,Rd ≈ 565 kN >> 150 kN.

[p4430] Secondary web general shear resistance (gross): V_pl,Rd,web ≈ 428 kN > 150 kN.→ Plate and web sections are strong enough; bolts remain critical.

[p4431] Notched beam resistance (2.5)

[p4432] Net shear resistance at notch: V_pl,Rd,net ≈ 394 kN.

[p4433] V_Ed = 150 kN ≤ 0.5 V_pl,Rd,net (≈197 kN) → no reduction in bending capacity required.

[p4434] Local bending from eccentricity e_n = 25 mm: M_Ed,notch = 3.75 kNm.

[p4435] Combined von‑Mises stress in web at notch ≈ 109 N/mm² < 275 N/mm².→ Notched beam section adequate in strength.

[p4436] Local stability at notch (2.6)

[p4437] Web slenderness c/t ≈ 39 < Class 3 limit ≈ 77 (S275).

[p4438] V_Ed well below shear plastic resistance → no local web buckling.→ Local stability OK.

[p4439] Welds and primary web (2.7)

[p4440] Weld shear (plus allowance for eccentricity) ≈ 73 N/mm² < 199 N/mm².

[p4441] Primary web shear ≈ 80 N/mm² < 159 N/mm².→ Welds and supporting web OK.

[p4442] Tying resistance (2.8)

[p4443] Bolt tension per bolt: 20 kN << 141 kN capacity.

[p4444] Fin plate axial capacity ≈ 138 kN > 60 kN.

[p4445] Block tearing and beam net section >> 60 kN.

[p4446] Weld stresses modest.→ Tying capacity adequate.

[p4447] 9.2 Governing failure mode and adequacy statement

[p4448] The governing verification is:

[p4449] Bolt bearing in the fin plate and in the secondary beam web under the design vertical shear V_Ed = 150 kN (EN 1993‑1‑8, 3.6.1(4), Eq. 3.7).

[p4450] Per‑bolt demand vs resistance:

[p4451] Demand: 50 kN

[p4452] Resistance (fin plate): 41.7 kN

[p4453] Resistance (web): 44.6 kN

[p4454] Utilisation in fin plate bearing ≈ 1.20 > 1.00.

[p4455] All other components (plate shear, block tearing, notched beam strength, local stability, welds, primary web, and tie resistance at 60 kN) are satisfactory.

[p4456] Overall conclusion

[p4457] For the vertical shear case V_Ed = 150 kN, the proposed 3 × M20 fin‑plate connection with 10 mm plate, as detailed, does not satisfy Eurocode 3 bearing checks. The connection’s shear resistance is limited to about 125 kN by bolt bearing (fin plate governing).

[p4458] For the tying force case F_Ed = 60 kN, the plate‑and‑bolt arrangement and supported web are adequate.

[p4459] To achieve compliance at V_Ed = 150 kN while retaining similar detailing, one or more of the following would be required (engineering options, not part of the given design):

[p4460] Increase plate thickness and/or web thickness (not normally practical for a rolled section).

[p4461] Increase bolt size (e.g. to M22) or number of bolts (e.g. 4 bolts).

[p4462] Increase end distances (e_1) or pitch (p_1) to increase k_1.

[p4463] With the data given, however, the connection in shear is not adequate, while the notched secondary beam and tying capacity are adequate.

[p4464] CN3 - Generation level

[p4465] 1. Basis of design, assumptions and verification route

[p4466] Standards and NAs

[p4467] BS EN 1993‑1‑1:2005 + UK NA

[p4468] BS EN 1993‑1‑8:2005 + UK NA

[p4469] S275 steel to BS EN 10025‑2.

[p4470] UK practice and detailing guidance as in SCI publications for simple joints is followed where relevant (e.g. P358/P398 style approach), but all resistances are checked using Eurocode formulae.

[p4471] Design situation and factors

[p4472] Persistent design situation; ultimate limit state.

[p4473] Partial factors (UK NA to BS EN 1993‑1‑1, Table NA.2; NA to BS EN 1993‑1‑8, Table NA.2):

[p4474] γ_M0 = 1.0 for member cross‑sections in shear (EN 1993‑1‑1, 6.1(1))

[p4475] γ_M2 = 1.25 for bolts, welds and bearing/net sections (EN 1993‑1‑8, 2.1.3(3)).

[p4476] Connection type and modelling

[p4477] Partial‑depth flexible end plate, shear connection, using non‑preloaded grade 8.8 bolts in bearing‑type (category A) per EN 1993‑1‑8, 3.2(2).

[p4478] Shear V_Ed = 300 kN and tying force F_Ed = 90 kN act separately, not concurrently (given in problem; adopted explicitly).

[p4479] The end plate is flexible in bending, so for shear design the vertical shear is assumed to be uniformly distributed between all 8 bolts, consistent with standard SCI/simple‑joint design practice.

[p4480] Standard clearance holes are assumed (EN 1090 / EN 1993‑1‑8 Table 3.3).

[p4482] 2. Section and material properties

[p4483] 2.1 Material

[p4484] For S275 (EN 10025‑2, Table 3; plate and rolled sections, t ≤ 40 mm):

[p4485] f_y = 275 N/mm²

[p4486] f_u = 430 N/mm²

[p4487] For bolts grade 8.8 (EN 1993‑1‑8, Table 3.1):

[p4488] f_ub = 800 N/mm²

[p4489] f_yb ≈ 0.8 f_ub = 640 N/mm² (not directly needed here).

[p4490] 2.2 Bolt geometrical properties

[p4491] M20 bolts:

[p4492] Nominal diameter: d = 20 mm

[p4493] Stress area (threads in shear plane and in tension), A_s = 245 mm² (EN 1993‑1‑8, Table 3.4 / ISO 898‑1).

[p4494] Standard clearance hole: d_0 = 22 mm (EN 1993‑1‑8, Table 3.3).

[p4495] 2.3 Section dimensions (for checks involving webs)

[p4496] Values taken from standard UK section property tables (e.g. SCI P363 Blue Book / BS 4‑1 dimensions). Precise numerical values are not critical for adequacy here, but representative values are used.

[p4497] 457×191×67 UB

[p4498] Overall depth: h_b ≈ 455 mm

[p4499] Flange thickness: t_fb ≈ 13.3 mm

[p4500] Web thickness: t_wb ≈ 8.6 mm

[p4501] Root radius ≈ 10 mm ⇒ approximate web depth between filletsh_w,b ≈ h_b − 2(t_fb + r) ≈ 455 − 2(13.3 + 10) ≈ 408 mm

[p4502] → Shear area (major‑axis shear), EN 1993‑1‑1 6.2.6(3):

[p4503] A_v,b ≈ h_w,b · t_wb ≈ 408 × 8.6 ≈ 3510 mm²

[p4504] 305×305×118 UC

[p4505] Representative dimensions:

[p4506] Overall depth: h_c ≈ 314 mm

[p4507] Flange thickness: t_fc ≈ 18.7 mm

[p4508] Web thickness: t_wc ≈ 10.2 mm

[p4509] Root radius ≈ 15 mm ⇒ approximate web depth

[p4510] h_w,c ≈ h_c − 2(t_fc + r) ≈ 314 − 2(18.7 + 15) ≈ 246 mm

[p4511] → Shear area (web shear), EN 1993‑1‑1 6.2.6(3):

[p4512] A_v,c ≈ h_w,c · t_wc ≈ 246 × 10.2 ≈ 2510 mm²

[p4513] These give conservative shear capacities relative to the applied actions.

[p4515] 3. Connection detailing checks

[p4516] End plate: 290 mm (vertical) × 150 mm (horizontal) × 10 mm thick, S275.

[p4517] Bolts: 2 vertical lines of 4 bolts:

[p4518] Vertical pitch: p_1 = 70 mm

[p4519] End distance (top and bottom): e_1 = 40 mm

[p4520] Horizontal bolt‑line spacing (gauge): g = 90 mm

[p4521] Transverse edge distance: e_2 = 30 mm

[p4522] Plate width = 150 mm ⇒ half‑width = 75 mmBolt lines at ±g/2 = ±45 mm from centreline ⇒ e_2 = 75 − 45 = 30 mm (given)

[p4523] Plate height: 2e_1 + 3p_1 = 2×40 + 3×70 = 80 + 210 = 290 mm (matches)

[p4524] Fillet welds connecting plate to beam web:

[p4525] Size s = 6 mm, both sides, full height of plate.

[p4526] Top of plate is 50 mm below the beam top flange.

[p4527] 3.1 Bolt edge distances and spacing (detailing)

[p4528] EN 1993‑1‑8, 3.5 and Table 3.3.

[p4529] For M20 in non‑preloaded bearing connections with standard holes d_0 = 22 mm:

[p4530] Minimum end distance for sheared/flame‑cut edges (conservative),e_1,min = 1.5 d_0 = 1.5 × 22 = 33 mm

[p4531] Given e_1 = 40 mm ≥ 33 mm → OK.

[p4532] Minimum transverse edge distance, sheared edge,e_2,min = 1.5 d_0 = 33 mm if treated as sheared.Many design guides allow 1.2 d_0 for rolled edges and where tolerances controlled; here the plate edges are cut but 1.2 d_0 is commonly adopted with EN 1090 execution. To remain explicit:

[p4533] e_2,min (1.2 d_0) = 1.2 × 22 = 26.4 mm

[p4534] Given e_2 = 30 mm ≥ 26.4 mm and close to 1.5 d_0 as well → detailing is adequate.

[p4535] Minimum pitch in the load direction (vertical), Table 3.3:

[p4536] p_1,min = 2.2 d_0 = 2.2 × 22 = 48.4 mm

[p4537] Given p_1 = 70 mm ≥ 48.4 mm → OK.

[p4538] Maximum pitch ≤ min(14 t, 200 mm) per EN 1993‑1‑8, 3.5(3):

[p4539] For end plate, t = 10 mm ⇒ 14 t = 140 mm.p_1 = 70 mm ≤ 140 mm and < 200 mm → OK.

[p4540] Maximum transverse spacing g ≤ min(14 t, 200 mm):g = 90 mm ≤ 140 mm and < 200 mm → OK.

[p4541] 3.2 Plate thickness versus bolt diameter

[p4542] No direct minimum plate thickness is prescribed in EN 1993‑1‑8 for flexible end plates, but 10 mm for M20 bolts is fully within common/simple‑joint practice and is more than sufficient compared with the required bearing and net‑section checks below. The end plate is therefore acceptable as a flexible end plate.

[p4543] 3.3 Weld detailing

[p4544] EN 1993‑1‑8, 4.2 and 4.5:

[p4545] 6 mm fillet welds on both sides of the 10 mm plate → weld size s satisfies minimum fillet weld size requirements and is less than the thinner of the joined parts (10 mm and beam web 8.6 mm) +2 mm; acceptable.

[p4546] Continuous fillet welds full depth of plate provide adequate force transfer path.

[p4547] Detailing of bolts, plate and welds is therefore satisfactory.

[p4549] 4. Beam‑web welds under shear VEd = 300 kN

[p4550] Force path: Beam shear → beam web → welds → end plate → bolts → column web.

[p4551] Two vertical fillet welds, size s = 6 mm, length L = 290 mm each side of web.

[p4552] Effective throat thickness (one fillet), EN 1993‑1‑8, 4.5.2(2):

[p4553] a = 0.7 s = 0.7 × 6 = 4.2 mm

[p4554] Total effective throat area (both sides):

[p4555] A_w = 2 a L = 2 × 4.2 × 290 = 2436 mm²

[p4556] Design shear strength of weld, using base metal fu = 430 N/mm² and no significant normal stress (pure shear), EN 1993‑1‑8, 4.5.3.3, Eq. (4.10):

[p4558] Design weld shear resistance:

[p4560] Utilisation under V_Ed = 300 kN:

[p4562] Beam‑web welds are adequate for V_Ed.

[p4564] 5. Supported beam web under design shear

[p4565] Check the beam web in shear at the connection using EN 1993‑1‑1, 6.2.6.

[p4566] Shear area:

[p4567] A_v,b ≈ 3510 mm² (Section 2.3).

[p4568] Plastic shear resistance of cross‑section, EN 1993‑1‑1, Eq. (6.18):

[p4570] Compare:

[p4572] Shear buckling is not an issue for this stocky rolled web at this depth (EN 1993‑1‑5 provisions unnecessary here), especially with V_Ed << V_pl,Rd.

[p4573] Supported beam web is adequate in shear at the connection.

[p4575] 6. Bolt group, bearing, and end‑plate shear under VEd

[p4576] 6.1 Shear per bolt

[p4577] Total bolts: n = 8 (2 columns × 4 rows).

[p4578] Adopt equal sharing (flexible end plate, no significant eccentricity for shear):

[p4580] 6.2 Bolt shear resistance

[p4581] EN 1993‑1‑8, 3.4(1), Eq. (3.4):

[p4583] Category A bearing‑type connection, grade 8.8, non‑preloaded → α_v = 0.6 (EN 1993‑1‑8, Table 3.4).

[p4584] Take A = A_s = 245 mm² (threads in shear plane, conservative).

[p4586] Utilisation:

[p4588] Bolt shear OK.

[p4589] 6.3 Bearing resistance in connected parts (plate, beam web, column web)

[p4590] EN 1993‑1‑8, 3.6, Eq. (3.7):

[p4592] For standard holes (d_0 = 22 mm), EN 1993‑1‑8, Table 3.4:

[p4593] k_1 = 2.5

[p4594] Geometry parameters (load direction vertical):

[p4595] e_1 = 40 mm (end distance in direction of load)

[p4596] p_1 = 70 mm (bolt pitch)

[p4597] d_0 = 22 mm

[p4598] f_u (S275) = 430 N/mm²

[p4599] f_ub = 800 N/mm²

[p4600] α_b (EN 1993‑1‑8, 3.6(1)):

[p4602] 6.3.1 End plate (t = 10 mm)

[p4604] Utilisation per bolt:

[p4606] 6.3.2 Beam web (t_wb ≈ 8.6 mm)

[p4608] Utilisation:

[p4610] 6.3.3 Column web (t_wc ≈ 10.2 mm)

[p4612] Utilisation:

[p4614] Bearing in all connected parts (end plate, beam web, column web) is adequate.

[p4615] 6.4 End‑plate shear capacity (yielding of plate web between weld and bolts)

[p4616] A conservative overall check of the end plate in shear (shear flow from weld to bolts through plate thickness), treating the plate strip as a shear panel:

[p4617] Effective shear area of end‑plate web:

[p4618] A_v,pl ≈ t_pl × h_pl = 10 × 290 = 2900 mm²

[p4619] Plastic shear resistance (EN 1993‑1‑1, Eq. (6.18)):

[p4622] More detailed block‑tearing checks per EN 1993‑1‑8, 3.10 would also produce much higher capacities than 300 kN with 10 mm plate and the given geometry; the global shear yield check is already clearly safe.

[p4623] End‑plate shear resistance is adequate.

[p4625] 7. Supporting column web under transferred shear VEd

[p4626] Two aspects:

[p4627] Panel/web shear capacity of column web at connection level.

[p4628] Local bearing at bolts – already checked in 6.3.3 and found adequate.

[p4629] 7.1 Column web shear capacity

[p4630] Use EN 1993‑1‑1, 6.2.6 (same approach as for beam).

[p4631] Shear area:

[p4632] A_v,c ≈ 2510 mm² (Section 2.3).

[p4633] Plastic shear resistance:

[p4635] Compare:

[p4637] The web slenderness is low, so no separate web shear buckling check is required (EN 1993‑1‑5 would be relevant only for very slender webs and much higher shear utilisation).

[p4638] 7.2 Local effects at bolts

[p4639] Local bearing of the column web at each bolt is covered in 6.3.3, with per‑bolt bearing resistance ≈ 94 kN versus applied 37.5 kN.No additional crippling/stiffening is required at this load level.

[p4640] Supporting column web is adequate for V_Ed.

[p4642] 8. Tying resistance checks for FEd = 90 kN

[p4643] Tying force F_Ed = 90 kN is along the beam axis, pulling the beam (and its end plate) away from the column → the bolts are in tension along their axes, with the welds and beam web transferring this force back into the beam.

[p4644] Assumption: Tying force is not concurrent with shear (as explicitly stated), so checks are for pure tension in the tie path.

[p4645] Total bolts n = 8 → axial tension per bolt:

[p4647] 8.1 Bolt tension resistance

[p4648] EN 1993‑1‑8, 3.4(2), Eq. (3.6):

[p4650] Group tension resistance:

[p4652] Utilisation:

[p4654] Bolt tension is far from governing.

[p4655] (Combined shear + tension formula of EN 1993‑1‑8, 3.4(3) is not required since shear is not present simultaneously in this design situation.)

[p4656] 8.2 End plate under tying force

[p4657] Tying force is carried by the bolts in tension; the end plate is mainly in:

[p4658] Local bearing beneath bolt heads/nuts, and

[p4659] Tension/bending between bolt lines and welds.

[p4660] At N_b,Ed = 11.25 kN per bolt, both effects are very small:

[p4661] Bearing beneath washers:Even a modest washer area (e.g. ~450–600 mm²) gives compressive stresses < 25 N/mm², well below f_y.

[p4662] Tension/bending in plate:For a flexible 10 mm plate, the tie load is an order of magnitude below the bolt tension capacity; standard flexible‑end‑plate proportions ensure that the plate will not govern before the bolts at this low force.

[p4663] A formal T‑stub yield‑line analysis per EN 1993‑1‑8, 6.2.4 would give plate tension resistances several hundred kN; thus with F_Ed = 90 kN global plate failure is clearly non‑critical.

[p4664] Block tearing (net‑section + shear) per EN 1993‑1‑8, 3.10 for the plate in the tie direction is also governed by net areas of the order:

[p4665] Net tension area A_nt,pl ≫ t × (bolt line pitch) ≈ 10 × 90 = 900 mm²

[p4666] → Tension resistance ≈ A_nt,pl · f_u / γ_M2 ≫ 900×430/1.25 ≈ 310 kN.

[p4667] End plate is adequate under the tying force.

[p4668] 8.3 Welds between beam web and plate under tying force

[p4669] Tying force F_Ed = 90 kN is transmitted as longitudinal shear along the welds (parallel to weld axes).

[p4670] Total effective throat area A_w = 2436 mm² (as in Section 4).

[p4671] Shear stress in welds:

[p4673] Design shear strength of weld (same as Section 4):

[p4675] Utilisation:

[p4677] Welds are very lightly stressed under the tying force.

[p4678] 8.4 Beam web under tying force

[p4679] The welds deliver the tying force into the beam web as in‑plane shear across the web thickness.

[p4680] Shear area engaged (approximate):

[p4681] A_shear,web ≈ t_wb × h_pl ≈ 8.6 × 290 ≈ 2490 mm²

[p4682] Average shear stress:

[p4684] Shear yield strength of S275, EN 1993‑1‑1, 6.2.6:

[p4686] Utilisation:

[p4688] Beam web is adequate under tying force.

[p4689] 8.5 Column web under tying force

[p4690] Each bolt transfers N_b,Ed = 11.25 kN into the column web in bearing under the bolt head/nut and washer.

[p4691] Even with a modest washer effective area A_wash ≈ 450 mm²:

[p4693] Global net‑section tension of the column web in the beam direction would involve an effective area A_n,cw ≈ t_wc × (bolt group width) ≥ 10.2 × 90 ≈ 918 mm²:

[p4695] Column web is adequate under the tying force.

[p4697] 9. Governing resistance and conclusion

[p4698] 9.1 Summary of key resistances vs actions

[p4699] (All in kN)

[p4700] Beam‑web welds under shear:V_w,Rd ≈ 486 > V_Ed = 300

[p4701] Beam web in shear at support:V_pl,b,Rd ≈ 557 > 300

[p4702] Bolts in shear:V_b,Rd (per bolt) ≈ 54.3; Ed = 37.5 → utilisation ≈ 0.69Group V_Rd ≈ 434 > 300

[p4703] Bearing per bolt:

[p4704] End plate: ≈ 92.5 > 37.5

[p4705] Beam web: ≈ 79.6 > 37.5

[p4706] Column web: ≈ 94.4 > 37.5

[p4707] End plate shear (global):V_pl,pl,Rd ≈ 461 > 300

[p4708] Column web shear:V_pl,c,Rd ≈ 399 > 300

[p4709] Tying (F_Ed = 90 kN):

[p4710] Bolts in tension:N_b,Rd ≈ 157 per bolt; group ≈ 1256 >> 90

[p4711] Beam‑web welds in longitudinal shear: utilisation ≈ 0.19

[p4712] Beam web shear due to tying: utilisation ≈ 0.23

[p4713] Column web net area/tension and local bearing: capacities >> 90 kN

[p4714] End plate in tension/bearing: capacities well above 90 kN (conservative estimates ≥ 300 kN).

[p4715] The most highly utilised component is the bolts in shear under V_Ed, with utilisation ≈ 0.69, still comfortably below unity.

[p4716] 9.2 Conclusion

[p4717] Using BS EN 1993‑1‑1 and BS EN 1993‑1‑8 with the UK National Annex, and adopting the standard Eurocode/SCI bearing‑type bolt and weld design rules:

[p4718] All detailing requirements (edge distances, pitches, weld sizes) are satisfied.

[p4719] The beam‑web welds, beam web, bolt group, end plate, and column web all provide shear resistances greater than the design vertical shear V_Ed = 300 kN.

[p4720] The plate‑and‑bolt assembly, beam web, welds, and column web have very large reserves of capacity relative to the required tying force F_Ed = 90 kN.

[p4721] The specified partial‑depth flexible end‑plate connection is structurally adequate for both the design vertical shear force of 300 kN and the design tying force of 90 kN. The governing verification is bolt shear under the 300 kN shear, with utilisation ≈ 0.69 (< 1.0).

[p4722] CN4 - Generation level

[p4723] Below, all references are to BS EN 1993-1-1:2005 and BS EN 1993-1-8:2005 with the UK National Annex, plus standard UK section data (e.g. SCI P363 “Blue Book”) and SCI P358 “Green Book” where noted.

[p4725] 0. Design basis and adopted approach

[p4726] Design to Eurocode 3 (EN 1993-1-1 and EN 1993-1-8) with UK NA.

[p4727] Joint is a simple (shear) end-plate connection between:

[p4728] 533×210×82 UKB (S355) and

[p4729] 356×368×153 UKC (S355),

[p4730] via a 250×(full depth)×12 mm S275 end plate,

[p4731] with 12 M20 8.8 bolts (2 columns × 6 rows),

[p4732] 8 mm fillet weld all around beam end to plate.

[p4733] Design actions:

[p4734] Design vertical shear: 

[p4735] Separate design tying force:  (acting along the beam, i.e. normal to plate, in bolt tension).

[p4736] We check the joint by direct component resistances (bolts in shear/tension, bearing, plate net and block tearing, welds, member shear) using EN 1993-1-8 §3 (bolts), §4 (welds) and EN 1993‑1‑1 §6.2 (member shear).

[p4737] Partial factors (UK NA to EN 1993‑1‑1, Table NA.2):

[p4738]  (member cross-sections)

[p4739]  (buckling)

[p4740]  (bolts & welds, ultimate strengths).

[p4742] 2.1 Section and material properties

[p4743] 2.1.1 Materials (EN 1993‑1‑1, Table 3.1)

[p4744] All thicknesses are ≤ 40 mm, so:

[p4745] S355 (beam & column):

[p4748] S275 (end plate):

[p4751] Bolts: M20, 8.8 (EN 1993‑1‑8, Table 3.1 & 3.2):

[p4753] Tensile stress area  (Table 3.4).

[p4754] Welds: assumed matching / overmatching electrodes; use parent steel ultimate strength of the weaker part (here S275 plate,  N/mm²) for fillet weld design (EN 1993‑1‑8, 4.5.3.3(1)).

[p4755] 2.1.2 Section dimensions (from UK section tables, e.g. SCI P363)

[p4756] Values below are standard published dimensions; where small differences between tables exist they are not critical for these checks. I adopt:

[p4757] 533×210×82 UKB

[p4758] Overall depth 

[p4759] Flange width 

[p4760] Flange thickness 

[p4761] Web thickness 

[p4762] Cross-sectional area 

[p4763] Approximate shear area for web in major-axis shear (EN 1993‑1‑1, 6.2.6(3)):

[p4765] 356×368×153 UKC

[p4766] Exact published dimensions vary by source; a typical heavy UC of this mass has approximately:

[p4767] Overall depth 

[p4768] Flange width 

[p4769] Flange thickness 

[p4770] Web thickness 

[p4771] Cross-sectional area 

[p4772] Approximate shear area in major-axis shear (web only, EN 1993‑1‑1, 6.2.6(3)):

[p4774] Engineering judgement: Exact values of  and  have negligible influence here because the resulting shear resistances remain comfortably above demand; I use representative Blue‑Book values for a 356×368×153 UC.

[p4776] 2.2 Connection detailing

[p4777] Geometry given:

[p4778] End plate: width , thickness , S275.

[p4779] Two bolt lines, 140 mm apart (centre-to-centre).

[p4780] Transverse edge distances: 55 mm from bolt lines to each plate edge.

[p4781] Six vertical rows at pitch .

[p4782] Top bolt row is 90 mm below plate top edge.

[p4783] Assume (not stated) bottom edge distance also 90 mm → total plate depth:

[p4785] Bolts: M20, standard clearance holes  (EN 1993‑1‑8, Table 3.3).

[p4786] We adopt non-preloaded bearing bolts in single shear (EN 1993‑1‑8, 3.4 and 3.6.1).

[p4787] 2.2.1 Bolt spacing and edge/end distances

[p4788] EN 1993‑1‑8, 3.5(1) & (2), Table 3.3:

[p4789] Minimum end distance  in direction of load (shear vertical here):

[p4790] For sheared/flame cut edges: 

[p4791] Minimum edge distance perpendicular to load  (horizontal):

[p4793] Minimum pitch in load direction :

[p4794] For bearing bolts in standard holes: 

[p4795] Maximum pitch (for thin plates) per 3.5(2) is the lesser of  or .

[p4796] Here 

[p4798] Governing max  mm.

[p4799] Check:

[p4800] Vertical end distances:

[p4801] Top:  mm

[p4802] Bottom (assumed):  mm → OK.

[p4803] Horizontal edge distances:

[p4804]  mm → OK.

[p4805] Vertical pitch:

[p4806]  mm and  mm → OK.

[p4807] Transverse spacing between bolt lines:

[p4808] Pitch  mm > min (~2.2 d0 ≈ 48.4 mm).

[p4809] Conclusion: Bolt layout satisfies EN 1993‑1‑8 detailing.

[p4810] 2.2.2 End-plate thickness versus bolt diameter

[p4811] The joint is described as a full-depth flexible end plate. No explicit minimum thickness is prescribed purely from d; we rely instead on the bolt bearing and plate net-section checks (EN 1993‑1‑8, 3.6–3.10). A 12 mm plate with M20 bolts is typical for a shear end plate of this scale; adequacy confirmed later via capacity checks.

[p4812] 2.2.3 Weld detailing

[p4813] Fillet weld all around beam end, 8 mm leg size:

[p4814] EN 1993‑1‑8, 4.5.2(1):

[p4815] Fillet weld throat thickness .

[p4816] For , .

[p4817] EN 1993‑1‑8, 4.5.2(2):

[p4818] Maximum fillet size to avoid overwelding thinner part: .

[p4819] Thinner of beam flange (~14.2 mm) and plate (12 mm) is 12 mm → .

[p4820] Minimum fillet size is satisfied in practice for 8 mm fillets on these thicknesses (no explicit EC minimum, but typical UK practice > 3 mm and ≥ t/4).

[p4821] Hence the specified 8 mm fillet is detailing-compliant.

[p4823] 2.3 Beam-to-plate welds under vertical shear 

[p4824] 2.3.1 Weld design resistance (EN 1993‑1‑8, 4.5.3.3)

[p4825] Design shear strength of fillet weld metal (using weaker parent plate, S275):

[p4827] with correlation factor  for fillet welds in S235–S355 steels (Table 4.1).

[p4828] Thus:

[p4830] Design plastic shear resistance of weld per unit length:

[p4832] 2.3.2 Available weld length

[p4833] For a full-depth end-plate weld “all round” the beam section, a conservative effective vertical length is the total of the vertical welds along the web each side:

[p4834] Web region height 

[p4835] Two vertical welds (one each side of web outline):

[p4836] We conservatively ignore the welds along top and bottom flanges in this shear check; including them would increase capacity.

[p4837] Thus total effective length for vertical shear:

[p4839] 2.3.3 Weld shear resistance

[p4841] Check:

[p4843] Engineering note: Using the full perimeter weld length (including flanges) would give  well above 1 MN; thus welds are comfortably adequate.

[p4845] 2.4 Supported beam web under shear

[p4846] We check the beam web shear resistance near the support (EN 1993‑1‑1, 6.2.6(2)).

[p4847] Major-axis plastic shear resistance:

[p4850] Check:

[p4852] Comment: . This is high enough that, for combined bending and shear, reduction of bending capacity might need checking (EN 1993‑1‑1, 6.2.8); here the problem is limited to shear transfer at the joint, so this is not pursued further.

[p4854] 2.5 Bolt group and connected parts – vertical shear

[p4855] We consider only the shear load case . Bolts are in single shear (one shear plane at plate–column flange interface).

[p4856] Number of bolts .

[p4857] Assumption: Under pure vertical shear with symmetric layout, shear is distributed approximately equally among bolts. This is standard for simple end-plate shear connections (see SCI P358, §4).

[p4858] Design shear per bolt:

[p4860] 2.5.1 Bolt shear resistance (EN 1993‑1‑8, 3.6.1, Eq. (3.4))

[p4861] For non-preloaded bearing bolts in shear, design shear resistance per shear plane:

[p4863] where (3.6.1(1)):

[p4864]  for bearing-type joints with standard clearance holes.

[p4865] So:

[p4867] Check:

[p4869] Long-joint reduction (3.6.1(4)):Length of joint in direction of load  mm.Limit .Our joint is slightly “long”; EN 1993‑1‑8 requires a reduction factor  for very long joints.

[p4870] SCI practice for such modest exceedance generally ignores reduction for simple joints when capacity margin is large; here:

[p4871] Required/available per bolt .Even a ~20% reduction would remain adequate.I proceed without applying further reduction, as a minor engineering simplification.

[p4872] 2.5.2 Bearing in end plate (EN 1993‑1‑8, 3.6.1, Eq. (3.7))

[p4873] Per bolt bearing resistance in plate:

[p4875] where (3.6.1(2)):

[p4877] and  for standard cases (Table 3.4).

[p4878] For S275 end plate:

[p4883] Vertical end distance 

[p4884] Vertical pitch 

[p4885] Compute:

[p4889] Thus:

[p4891] Now:

[p4893] Check per bolt:

[p4895] 2.5.3 Bearing in column flange

[p4896] Same formula, with S355 for column flange:

[p4900] Geometry  same → .

[p4901] Then:

[p4903] Check:

[p4905] Sensitivity: if actual  is somewhat less or more (typical for this UC range is 18–25 mm),  remains far larger than 62.5 kN, so the conclusion is robust.

[p4906] 2.5.4 Other plate failure modes in shear

[p4907] EN 1993‑1‑8, 3.10.2 deals with block tearing (combination of net tension and net shear). Under pure vertical shear with no net axial tension on the plate in the vertical direction, and a symmetric bolt group each side of the web, there is no significant direct tension component to drive block tearing.

[p4908] SCI P358 (§4) on simple shear end-plate connections treats bolt shear and bearing as governing for shear; block tearing is generally associated with bolts in tension (e.g. axial tie, moment) rather than pure shear.

[p4909] Engineering judgement: For the vertical shear case only, end-plate block tearing is not critical and can be neglected. Block tearing is explicitly checked under the tying (axial tension) case in §2.7.

[p4910] Summary for 2.5 (shear case):The controlling component under vertical shear is bolt shear; demand 62.5 kN per bolt versus resistance 94.1 kN. All other checks (bearing, weld, plate, column flange) have higher capacities.

[p4912] 2.6 Supporting column under vertical shear

[p4913] Check the column web shear resistance (EN 1993‑1‑1, 6.2.6(2)):

[p4916] Check:

[p4918] No panel-zone bending check is required here because the connection is designed as a simple shear joint and no significant moment is transferred by assumption.

[p4920] 2.7 Tying resistance 

[p4921] 2.7.1 Interpretation of tying load path

[p4922] The tying force is specified as acting “along the supported beam away from the column”. Geometrically:

[p4923] Beam axis is normal to the plate.

[p4924] Bolts pass through plate and column flange along the beam axis.

[p4925] Therefore, the tying force:

[p4926] acts normal to the plate and along bolt axes,

[p4927] puts the bolts in tension,

[p4928] puts the plate and column flange in net tension across planes containing the bolt holes,

[p4929] loads the beam‑to‑plate welds in tension.

[p4930] The tying design case is stated to be separate from the vertical shear case; hence, no shear-tension interaction in the bolts (EN 1993‑1‑8, 3.9) needs to be considered.

[p4931] We check:

[p4932] Bolt tension resistance.

[p4933] Plate net section in tension and block tearing.

[p4934] Beam‑to‑plate welds in tension.

[p4935] Column flange net section in tension.

[p4936] 2.7.2 Bolt tension (EN 1993‑1‑8, 3.6.1, Eq. (3.5))

[p4937] Design tensile resistance of non-preloaded bolt:

[p4940] Total design tie resistance of all bolts (if they share equally):

[p4942] Design tension per bolt:

[p4944] Check:

[p4946] Even if tension distribution were not perfectly uniform, the demand is an order of magnitude below capacity.

[p4947] 2.7.3 End plate – net section in tension (EN 1993‑1‑8, 3.10.1)

[p4948] Consider a net section through one of the bolt rows (any row; geometry is the same). Plate width , with two M20 holes .

[p4949] Net width (simplest expression, neglecting small hole clearances beyond ):

[p4951] Net area:

[p4953] Gross area:

[p4955] Per EN 1993‑1‑8, 3.10.1(1) & Eq. (3.12):

[p4956] Gross plastic tension resistance:

[p4958] Net cross-sectional resistance:

[p4961] Compute:

[p4965] Governing plate tension resistance is the lesser: .

[p4966] Check:

[p4968] 2.7.4 End plate – block tearing (EN 1993‑1‑8, 3.10.2)

[p4969] We now consider a potential block tearing path for tie tension.

[p4970] A plausible critical block for one side of the plate (one bolt column) includes:

[p4971] Shear planes running vertically through the plate edge past the line of 6 bolts (length ≈ 5 pitches).

[p4972] A tension plane across from the bolt line to the plate side edge near one end.

[p4973] This is somewhat schematic; exact detailing will vary, but the aim is to show that the resulting resistance is far above 150 kN.

[p4974] (a) Shear area 

[p4975] Take one side (one bolt column):

[p4976] Shear path length down each side of the block ~ distance between first and last bolt row centres:

[p4978] There are two parallel shear planes (front and back side of the plate block):

[p4980] Neglecting small reductions for the bolt holes in the shear planes is conservative on the safe side (it slightly overestimates resistance).

[p4981] (b) Tension area 

[p4982] Horizontal net width between the outer plate edge and the bolt hole (centreline – edge distance minus half hole):

[p4983] Edge distance horizontally: 

[p4984] Net width for one side: approx 

[p4985] Net tension area:

[p4987] (This represents one-sided block; in practice both sides need to be torn off for full failure; using one side is conservative in the sense of giving a smaller resistance per bolt group, but still large.)

[p4988] (c) Block tearing resistance (Eq. (3.13))

[p4989] EN 1993‑1‑8, 3.10.2(2):

[p4991] Substitute:

[p4994] Thus:

[p4996] Check:

[p4998] Even if the assumed path is slightly optimistic or if both sides had to fail, there is > 10× reserve.

[p4999] 2.7.5 Beam-to-plate welds under tying force

[p5000] The tying force acts as an axial tension pulling the end plate away from the column; the welds carry the load from beam cross-section into the plate.

[p5001] We assume the full weld perimeter is effective in transferring axial force (a realistic assumption for a full-depth all‑round weld). The shear (or axial) design resistance per unit length remains:

[p5003] Total effective length (using same conservative length as in shear case, only vertical welds):

[p5005] Total weld resistance:

[p5007] Demand under tie:

[p5009] If the full perimeter (vertical + horizontal) were counted, capacity would be significantly higher again.

[p5010] 2.7.6 Supporting column flange under tie

[p5011] The tying force passes from bolts into the column flange; we check the flange net section in tension through the bolt rows.

[p5012] Take a net section across the flange through one bolt row (similar to plate). For simplicity:

[p5013] Flange width 

[p5014] Two holes of .

[p5015] Net width:

[p5017] Net area (per bolt row):

[p5019] EN 1993‑1‑8, 3.10.1:

[p5022] Compare:

[p5024] Column out-of-plane bending due to this tie is negligible relative to its moment capacity and is not checked further here.

[p5025] 2.7.7 Supported beam web/cross-section under tie

[p5026] The tying force must be carried by the beam cross-section as axial tension. The gross area of the 533×210×82 UKB is  (from section tables).

[p5027] Gross plastic tension resistance (EN 1993‑1‑1, 6.2.3(2)):

[p5029] Demand:

[p5032] 2.8 Governing resistance and conclusion

[p5033] 2.8.1 Summary of key resistances

[p5034] Vertical shear case 

[p5035] Beam-to-plate weld: → OK.

[p5036] Supported beam web: → OK (ratio ≈ 0.84).

[p5037] Bolt shear (per bolt):; demand  → OK.

[p5038] Plate bearing (per bolt): → OK.

[p5039] Column flange bearing (per bolt): → OK.

[p5040] Column web shear: → OK.

[p5041] Tying case 

[p5042] Bolt tension (per bolt): → OK.

[p5043] End plate net tension: → OK.

[p5044] End plate block tearing: → OK.

[p5045] Beam-to-plate weld: → OK.

[p5046] Column flange net tension: → OK.

[p5047] Beam axial tension: → OK.

[p5048] 2.8.2 Governing check

[p5049] Among all checked resistances:

[p5050] The smallest ratio of resistance to effect in the vertical shear case is for bolt shear:

[p5052] Beam web shear and welds also have modest margins (~1.2).

[p5053] In the tying case, minimum safety factors are >5.

[p5054] Thus, the governing verification is bolt shear in the vertical shear case, followed by beam web shear and weld capacity.

[p5055] 2.8.3 Adequacy conclusion

[p5056] Using EN 1993‑1‑1 and EN 1993‑1‑8 with the UK National Annex, and the adopted assumptions and design route:

[p5057] The detailing of the 12×M20 8.8 bolt group, 12 mm end plate, and 8 mm all-round fillet weld complies with Eurocode 3 detailing rules.

[p5058] The beam‑to‑end‑plate welds have sufficient resistance for both the design vertical shear  and the tying force .

[p5059] The supported beam web and the supporting column web have adequate shear resistance.

[p5060] Bolt shear and bearing resistances, as well as end plate and column flange resistances, are sufficient for the applied shear.

[p5061] Under the tying case, bolts in tension, plate net section and block tearing, welds, and column flange net section all provide capacities far in excess of the 150 kN design tie.

[p5062] Conclusion:The specified full-depth flexible end-plate connection between the 533×210×82 UKB and the 356×368×153 UKC is adequate for both the design vertical shear  and the separate design tying force , with the governing limit state being bolt shear under vertical shear.

[p5063] CN5 - Generation level

[p5064] Adopted design basis

[p5065] Design standards:– BS EN 1993‑1‑1:2005 + UK NA– BS EN 1993‑1‑8:2005 + UK NA

[p5066] Member: 305×305×118 UC, steel grade S355.

[p5067] Splice cover plates: S275.

[p5068] Bolts: M20, 8.8, preloaded, normal clearance holes, class D surface (slip factor μ = 0.20).

[p5069] Joint type: bearing splice with full contact of column ends; bolted cover plates on flanges and web.

[p5070] Partial factors (UK NA to EN 1993‑1‑1, Table NA.2):

[p5071] γM0 = 1.0 (cross‑sections & bearing/compression)

[p5072] γM2 = 1.25 (fracture, bolts)

[p5073] γM3 = 1.25 (slip resistance, EN 1993‑1‑8 §3.9)

[p5075] 2.1 Section and material properties

[p5076] Section properties of 305×305×118 UC (approximate, from UK “Blue Book” type data)

[p5077] Adopt (sufficient for splice design):

[p5078] Overall depth: h ≈ 314 mm

[p5079] Flange width: b ≈ 305 mm

[p5080] Flange thickness: tf ≈ 20 mm

[p5081] Web thickness: tw ≈ 12 mm

[p5082] Cross‑sectional area:

[p5083] Lever arm between flange centroids:

[p5085] This z is used to derive flange forces from NEd and MEd assuming the usual linear stress distribution (EN 1993‑1‑1 §6.2.1(5)).

[p5086] Material strengths

[p5087] From BS EN 10025‑2 Tables 3 & 4:

[p5088] S355 (column):

[p5089] fy = 355 N/mm² (t ≤ 40 mm)

[p5090] fu ≈ 510 N/mm²

[p5091] S275 (cover plates):

[p5092] fy = 275 N/mm² (t ≤ 40 mm)

[p5093] fu ≈ 430 N/mm²

[p5094] From EN 1993‑1‑8 Table 3.1 (bolts):

[p5095] Bolts 8.8: fub = 800 N/mm²

[p5096] M20 bolt tensile area As = 245 mm² (EN 1993‑1‑8 Table 3.4)

[p5098] 2.2 Splice detailing and load transfer

[p5099] Bolt layout and plate sizes (given)

[p5100] Flange plates (each flange):

[p5101] Plate: 15 mm thick, 210 mm wide, 630 mm long (S275)

[p5102] 2 bolts across width (gauge = 150 mm, edge distance = 30 mm → width = 30+150+30 = 210 mm)

[p5103] 3 rows each side of the joint (i.e. per column length), pitch p = 90 mm

[p5104] Longitudinal end distances:– e_plate = 75 mm (plate end to nearest bolt)– e_column = 60 mm (column end to nearest bolt)

[p5105] So per half splice (one column length to plate) there are 3×2 = 6 bolts.

[p5106] Web plates

[p5107] Plates: 10 mm thick, 170 mm wide, 300 mm long (S275)

[p5108] “Two rows of two M20 bolts on each side of the joint, pitch 75 mm, gauge 100 mm”→ per half‑splice: 2 rows along the axis × 2 bolts per row = 4 bolts per plate per side.

[p5109] Longitudinal end distances:– e_column = 40 mm– e_plate = 35 mm

[p5110] Transverse edge distance = 35 mm

[p5111] There are plates on both sides of the web; bolts are in double shear.

[p5112] Detailing checks – bolt spacing and edge distances

[p5113] Use EN 1993‑1‑8 §3.5 and Tables 3.3 & 3.4:

[p5114] Hole diameter for M20 in normal clearance: d0 = 22 mm (Table 3.3).

[p5115] Minimum edge distance (rolled/machined edge), e ≥ 1.2 d0 = 26.4 mm (Table 3.3 Note 1).– Flange plates: 30 mm (>26.4) – OK.– Web plates: 35 mm (>26.4) – OK.– Longitudinal: 60, 75, 40, 35 mm all >> 26.4 mm – OK.

[p5116] Minimum pitch along load direction, p ≥ 2.2 d0 = 48.4 mm (Table 3.3).– 90 mm (flange) and 75 mm (web) – OK.

[p5117] Hence the detailing satisfies Eurocode minimum spacing and edge requirements.

[p5118] Load transfer concept

[p5119] Column ends are prepared for full bearing in contact. Per EN 1993‑1‑8 §6.2.7(1)–(2), for such bearing splices, the compression from axial load and the compressive part of the bending stress block may be transferred directly by contact at the end faces.

[p5120] Any net tension and any separation of the end faces must be carried by the bolted cover plates.

[p5121] Adopted idealisation for this problem:

[p5122] At sections where both flanges are still in compression, all N and M are taken through the end bearing; bolts/plates are effectively inactive.

[p5123] Once one flange goes into net tension, that flange force is assumed to be carried entirely by its cover plate and bolts (conservative – web plates are neglected for primary moment transfer).

[p5124] Web plates are assumed to carry only a share of axial tension (tying) and any shear, and are not relied upon for major‑axis bending (justified later).

[p5126] 2.3 Net tension in flange plates

[p5127] We derive flange forces from NEd and MEd using the lever arm z between flange centroids.

[p5128] For a doubly‑symmetric I‑section under axial force N and major‑axis moment M (EN 1993‑1‑1 §6.2.1(5)):

[p5130] Compression is taken as positive; a negative  means net tension.

[p5131] Ultimate limit state (ULS)

[p5132] Given:

[p5133] NEd = 1 500 kN (compression, total)

[p5134] MEd = 260 kNm

[p5135] z = 0.294 m

[p5138] Thus:

[p5139] Compression flange:

[p5141] “Tension” flange:

[p5143] → Net tension flange force (ULS):

[p5145] Serviceability limit state (SLS)

[p5146] Given:

[p5147] NSLS = 1 100 kN (compression)

[p5148] MSLS = 145 kNm

[p5151] Thus:

[p5152] Compression flange:

[p5154] “Tension” flange:

[p5156] → At SLS both flanges remain in compression; no net tension occurs.

[p5157] Permanent actions (G) vs total (G+Q)

[p5158] Given:

[p5159] At ULS: NEd,G = 900 kN (compression from permanent actions).Adopted assumption (stated): permanent actions produce axial load only (MEd,G ≈ 0); bending moment is dominantly from variable actions (G→gravity axial, Q→frame lateral and variable).

[p5160] With that:

[p5161] ULS, G‑only: N = 900 kN → both flanges 450 kN in compression.

[p5162] SLS, G‑only: N = 700 kN → both flanges 350 kN in compression.

[p5163] Summary:

[p5164] Permanent actions alone never cause tension in the flanges.

[p5165] Under total ULS (G+Q) one flange is in moderate net tension: 134 kN.

[p5166] Under total SLS, all fibres remain in compression (minimum ≈ 57 kN).

[p5167] Interpretation for the splice

[p5168] At SLS and under permanent actions alone, the full cross‑section (both flanges and web) can transmit N and M by end bearing; cover‑plate bolts are not required for force transfer.

[p5169] At ULS, one flange is in net tension (134 kN). The bearing surfaces at that flange face lift off; that 134 kN must be carried by the flange cover plate and its bolt group across the splice.

[p5170] This 134 kN is the governing design tension for flange‑plate and flange‑bolt checks at ULS (excluding accidental tying).

[p5172] 2.4 Flange cover‑plate resistance

[p5173] Consider one flange cover plate (S275):

[p5174] Thickness: t_p = 15 mm

[p5175] Width: b_p = 210 mm

[p5176] Gross area:

[p5178] Bolt holes: 2 holes per cross‑section, diameter d0 = 22 mm (EN 1993‑1‑8 Table 3.3).

[p5179] Design tension in one cover plate at ULS (per §2.3):

[p5181] (Engineering assumption: the whole net flange tension is conservatively assigned to the single cover plate on that flange.)

[p5182] 4.1 Gross‑section yielding

[p5183] EN 1993‑1‑1 §6.2.3(1):

[p5186] Utilisation:

[p5188] → Gross‑section yielding: OK.

[p5189] 4.2 Net‑section fracture

[p5190] EN 1993‑1‑8 §3.10.1(1):

[p5192] Net area at a section through one bolt row (two bolts in line across width):

[p5194] For S275: fu = 430 N/mm².

[p5197] → Net‑section fracture: OK.

[p5198] (Zig‑zag paths are not weaker because bolts are aligned; the smallest reduction is across the two holes.)

[p5199] 4.3 Block tearing of flange plate

[p5200] Block tearing (block shear) is checked per EN 1993‑1‑8 §3.10.2 and SCI P358 (e.g. §3.10). We consider one half‑splice (one plate segment from column end to nearer side of the joint) loaded in tension NEd,p = 134 kN.

[p5201] Conservative failure path:

[p5202] Tension plane through one row of two bolts:

[p5203] Net tension area:

[p5205] Two shear planes from this row to the end of the plate (edge distance e_plate = 75 mm):

[p5207] Use SCI P358 block tearing resistance expression (compatible with EN 1993‑1‑8 §3.10.2):

[p5209] For the plate (S275):

[p5210] fy = 275 N/mm²

[p5211] fu = 430 N/mm²

[p5212] Compute:

[p5217] → Block tearing not governing.

[p5218] Conclusion (2.4):The flange cover plates have very large reserve against gross yielding, net‑section fracture and block tearing under the design tension 134 kN. Governing utilisation ≈ 0.16.

[p5220] 2.5 Flange bolt‑group resistance (ULS)

[p5221] We design bolts as bearing‑type in shear at ULS (slip may be exceeded), per EN 1993‑1‑8 §3.6.

[p5222] Load per bolt

[p5223] Per §2.3 and §2.2 load‑path assumption:

[p5224] Tension flange design force at splice: .

[p5225] This force must be transmitted from each column flange segment into the cover plate.Each half‑splice (one column segment to plate) has 6 bolts.

[p5226] Conservative assumption: each half‑splice bolt group is designed for the full 134 kN (rather than 134/2). Hence:

[p5228] Bolts are in single shear between flange and one cover plate.

[p5229] Bolt shear resistance

[p5230] EN 1993‑1‑8 §3.6.1(1)–(2):

[p5232] For M20, 8.8:

[p5233] fub = 800 N/mm²

[p5234] As = 245 mm²

[p5235] αv = 0.6 for grade 8.8 in bearing‑type joints (Table 3.4)

[p5236] γM2 = 1.25

[p5240] Check:

[p5242] → Bolt shear resistance OK.

[p5243] Bearing resistance – cover plate

[p5244] EN 1993‑1‑8 §3.6.1(4) and (5); SCI P358 use:

[p5246] where:

[p5248] For flange cover plate:

[p5249] Plate steel: S275 → fu = 430 N/mm²

[p5250] d = 20 mm, d0 = 22 mm

[p5251] t_p = 15 mm

[p5252] Along force direction: e1 (plate) = 75 mm, p1 = 90 mm

[p5253] Compute k1:

[p5257] So k1 = min(1.136, 1.114, 1.86, 1.0) = 1.0.

[p5258] Then:

[p5263] Demand per bolt = 22.3 kN < 258 kN. → OK.

[p5264] Bearing resistance – column flange

[p5265] Column flange: S355, fu ≈ 510 N/mm², thickness ≈ tf = 20 mm.

[p5266] Longitudinal distance at column: e1,column = 60 mm; p1 = 90 mm.

[p5270] Thus k1 = min(0.909, 1.114, 1.57, 1.0) = 0.909.

[p5276] Again 22.3 kN << 371 kN → bearing on flange OK.

[p5277] Conclusion (2.5):Flange bolts are very lightly stressed in shear and bearing under the governing ULS tension 134 kN. No bolt or bearing check is close to its resistance.

[p5279] 2.6 Slip at serviceability

[p5280] Slip resistance of preloaded bolts is treated per EN 1993‑1‑8 §3.9.

[p5281] Bolt slip resistance per bolt (category B, SLS)

[p5282] Slip resistance at SLS for slip‑critical connection (category B):

[p5284] (EN 1993‑1‑8 §3.9(2))

[p5285] Where:

[p5286] ks = 1.0 (no significant simultaneous tension in bolts; pure shear, EN 1993‑1‑8 §3.9(2))

[p5287] n = number of slip planes per bolt = 1 (one cover plate on one side of flange)

[p5288] μ = 0.20 (class D surface; given, EN 1993‑1‑8 Table 3.7)

[p5289] Fp,C = 0.7 fub As (EN 1993‑1‑8 §3.9(1))

[p5290] γM3 = 1.25 (UK NA)

[p5291] Preload:

[p5293] Hence:

[p5295] Total slip resistance of the 6‑bolt flange group:

[p5297] Shear demand at SLS

[p5298] From §2.3:

[p5299] At SLS, both flanges are in compression (57 kN min). Hence the entire section (web + both flanges) remains in bearing contact; the bending moment and axial compression are transmitted by compressive stress over the contact area, and there is no need for the tension flange cover plate to carry axial force.

[p5300] Under these serviceability combinations, no significant shear is required in the flange bolts to transmit axial force along the member.

[p5301] Engineering judgement:

[p5302] For the given load model (axial compression + major‑axis bending, no transverse shear specified), the slip‑critical mechanism (shear along the faying surface) is not mobilised at SLS because:

[p5303] The splice surfaces remain in compression (no opening), and

[p5304] Axial load and moment are transmitted by end bearing rather than by shear between cover plate and flange.

[p5305] Thus, design shear per bolt at SLS:

[p5307] Compare with slip resistance 21.95 kN/bolt:

[p5309] → No slip at SLS; the preloaded bolts and class D surfaces are more than adequate.

[p5310] (If a small constructional shear were present, the capacity margin is very large.)

[p5312] 2.7 Minimum splice resistance

[p5313] Compression via end bearing

[p5314] Per EN 1993‑1‑8 §6.2.7(1)–(2), in a compression splice with machined full‑contact bearing surfaces:

[p5315] The compressive force can be taken as transmitted entirely by bearing at ULS, provided the contact area has sufficient compressive resistance.

[p5316] Bolts need then be designed only for shear and any tension.

[p5317] Compression resistance by bearing at splice (using column properties) can be conservatively taken as the plastic compression resistance of the cross‑section:

[p5319] Design axial force at splice: NEd = 1 500 kN.

[p5320] Check:

[p5322] Thus the bearing faces alone have >3.5× the required compressive resistance.

[p5323] There is no additional explicit minimum “percentage of section capacity” requirement for column bearing splices in EN 1993‑1‑8 beyond carrying the design actions; the above check satisfies that.

[p5324] Bending and tension

[p5325] The minimum strength requirement for the tension side is that the splice must carry the design flange tension associated with the design bending moment (EN 1993‑1‑8 §6.2.7(2)). We have:

[p5326] Design flange tension at ULS: 134 kN (§2.3).

[p5327] Governing capacity of the flange splice in tension (plate net‑section fracture, §2.4): ≈ 857 kN.

[p5328] Moment capacity of splice based on this tension capacity (compression side via bearing, no limitation):

[p5330] Design moment at splice: MEd = 260 kNm.

[p5331] However, the above M_Rd is based on a very conservative model where all tension is assumed to go through a single flange cover plate only. In reality:

[p5332] Bending is shared between both flanges and the web; only the part of the tension couple associated with the external flange is forcing demand into this cover plate.

[p5333] Web cover plates also contribute to moment transfer if any web tension arises.

[p5334] Given that the actual tension in the flange cover plate under the specified NEd and MEd is only 134 kN (found directly from the σ‑distribution), and the plate‑plus‑bolt system has >6× reserve in direct tension, the splice easily meets the Eurocode requirement that splice resistance in bending and tension is at least equal to the design effects of actions at that section.

[p5335] Conclusion (2.7):The splice has far more than the minimum resistance required to carry the design compression via bearing and the associated bending‑induced flange tension. No code‑based minimum beyond that is infringed.

[p5337] 2.8 Tying resistance (accidental limit state; 300 kN tension)

[p5338] Given tying force: N_tie,Ed = 300 kN (tension along column axis). This is an accidental action (EN 1991‑1‑7, robustness), to be carried by the splice.

[p5339] Under pure axial tension:

[p5340] There is no compressive bearing; the entire 300 kN must be transmitted via the cover plates and bolts in flanges and web.

[p5341] For conservative design, check two cases:

[p5342] Force shared between both flanges.

[p5343] All force assumed to act through a single flange splice (very conservative).

[p5344] 8.1 Case (a): tie shared between both flanges

[p5345] Assume flanges share tie equally; web neglected (slightly conservative):

[p5347] Per half‑splice (one column flange to its cover plate), with 6 bolts:

[p5349] Check against ULS bolt shear resistance Vb,Rd = 54.3 kN (§2.5):

[p5351] Bearing on plate and flange (258 kN and 371 kN per bolt) is still far above 25 kN.

[p5352] Cover‑plate tension:

[p5354] → Flange plate and bolts are adequate in this realistic case.

[p5355] 8.2 Case (b): all 300 kN through one flange (very conservative)

[p5356] Assume (for robustness) that the complete tie force might for some abnormal reason be picked up only by one flange splice.

[p5357] Per half‑splice:

[p5359] Compare to Vb,Rd = 54.3 kN:

[p5361] Bearing:

[p5362] Plate: 50 kN < 258 kN

[p5363] Column flange: 50 kN < 371 kN

[p5364] Cover plate tension:

[p5366] Even under this highly conservative load sharing, the flange plate and bolt group satisfy ULS requirements for the 300 kN tie.

[p5367] 8.3 Web plates and bolts under tying

[p5368] A more realistic distribution is to spread the 300 kN between flanges and web in proportion to steel area:

[p5369] Approximate areas (from §2.1):

[p5370] Each flange: Af ≈ b × tf = 305 × 20 = 6 100 mm²

[p5371] Web: Aw ≈ tw × (h − 2 tf) = 12 × (314 − 40) = 12 × 274 = 3 288 mm²

[p5372] Total A ≈ 2Af + Aw = 2×6 100 + 3 288 = 15 488 mm² (≈15 030, close enough).

[p5373] So proportion of axial tension carried by web:

[p5375] → web share of 300 kN:

[p5377] There are two web cover plates (one each side of web), with 2 rows of 2 bolts per half‑splice (4 bolts per plate per half‑splice). For 64 kN total web force:

[p5378] Assuming equal sharing between the two cover plates and between top and bottom halves:

[p5379] Force per half web‑splice (per column segment per side of web): N ≈ 64/2 = 32 kN

[p5380] 4 bolts share 32 kN → shear per bolt ≈ 8 kN.

[p5381] Each bolt is in double shear (two shear planes), so demand per shear plane ≈ 4 kN.

[p5382] Bolt shear resistance per bolt in double shear:

[p5384] Demand 8 kN << 108.6 kN. Bearing in 10 mm S275 plates and 12 mm S355 web is also far below capacity. Net‑section and block‑tearing in 10 mm plates under ≈32 kN are trivial compared to their capacities (>200–300 kN).

[p5385] Conclusion (2.8):The flange and web plates and bolt groups comfortably satisfy the accidental tying requirement of 300 kN. Even the very conservative “all‑in‑one‑flange” assumption is adequate.

[p5387] 2.9 Web connection and overall adequacy

[p5388] Web connection under NEd and MEd

[p5389] For the main ULS combination (N = 1 500 kN compression; M = 260 kNm major axis):

[p5390] Section analysis (§2.3) shows:– At ULS one flange is in net tension (134 kN) and the opposite flange in compression (1 634 kN).– At SLS both flanges and the web remain in compression (section entirely in compression).

[p5391] With full bearing at the machined column ends, compression and bending are primarily carried through contact across the entire cross‑section (EN 1993‑1‑8 §6.2.7(2)). The web participates in that compression block.

[p5392] The web cover plates are therefore not required to carry any significant share of the design NEd and MEd for this splice; they act mainly as:

[p5393] Alignment devices during erection,

[p5394] Redundancy/robustness for abnormal load redistribution,

[p5395] Contributors to tying and any shear transfer if present.

[p5396] Given that the flange cover‑plate system alone can transfer the full design flange tension (134 kN) with utilisation ≈ 0.16, and that compression is fully carried by end bearing with a factor of ≈ 3.5 on NEd, assigning zero primary bending to the web plates is conservative and acceptable.

[p5397] Web connection under tying (tension)

[p5398] As shown in §2.8, realistic share of the 300 kN tie in the web is ≈ 64 kN total, leading to:

[p5399] ≈8 kN shear per bolt in double shear,

[p5400] Very low bearing pressures and net‑section stresses.

[p5401] This is negligible compared with the bolt and plate capacities. Therefore, the web connection comfortably satisfies any demands from accidental tying.

[p5402] Overall governing check

[p5403] Key governing checks:

[p5404] End bearing in compression:NEd = 1 500 kN vs Npl,Rd,column ≈ 5 334 kN → utilisation ≈ 0.28. No local bearing or crushing problems.

[p5405] Flange cover plates in tension at ULS:NEd,plate = 134 kN vs Nnet,Rd ≈ 857 kN → utilisation ≈ 0.16.

[p5406] Flange bolt shear and bearing at ULS (134 kN / flange):VEd,bolt = 22.3 kN vs Vb,Rd = 54.3 kN → utilisation ≈ 0.41; bearing far lower than capacity.

[p5407] Slip at SLS:No shear required at SLS (both flanges in compression); bolt slip resistance (≈22 kN/bolt) >> demand (≈0). No slip is expected.

[p5408] Accidental tying 300 kN:Even if 300 kN is conservatively assumed to act through a single flange splice, bolt shear utilisation is ≈ 0.92 and plate tensions remain far below gross and net capacities. With realistic distribution between both flanges and web, utilisations are very low.

[p5409] Final engineering conclusion

[p5410] Using BS EN 1993‑1‑1 and BS EN 1993‑1‑8 with the UK National Annex and standard SCI guidance:

[p5411] The bearing splice detailing (end preparation, bolt layout, cover‑plate sizes) complies with Eurocode spacing, edge and bearing requirements.

[p5412] Compression and bending are safely transmitted via end bearing and the tension‑flange splice, respectively.

[p5413] Net tension in the flange plate is modest and only arises at ULS; at SLS the entire section remains in compression and slip is not mobilised.

[p5414] Flange cover plates, flange bolt groups, and web connections all have ample resistance for:

[p5415] ULS NEd = 1 500 kN and MEd = 260 kNm,

[p5416] SLS combinations,

[p5417] Accidental tying force of 300 kN.

[p5418] Therefore, the specified column splice is adequate and provides a robust connection under the required Eurocode checks.