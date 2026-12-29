[p1] ACC New24 — Logic Level Task Responses

[p2] Responses to the 24 prompts in ACC_New24_Logic_Level_Task_Prompts.docx, in the same order. Each response first states the independently identified assessment route, then carries out the calculations in that sequence.

[p4] C002 Logic Level Response

[p5] Notched 356 × 127 × 33 UKB secondary beam (S275), 5.0 m span — local notch stability and lateral–torsional buckling resistance

[p6] Design basis. BS EN 1993-1-1:2005 + UK National Annex (UK NA); SCI P358 (simple joints, notched beams); SCI P363 (section properties); NCCI SN003 (elastic critical moment). Partial factors (UK NA, NA.2.15): .

[p7] Assessment route (identified checks and sequence)

[p8] The beam is a simply supported, laterally unrestrained secondary beam whose top (compression) flange is notched at both ends. Its resistance is governed by lateral–torsional buckling (LTB), and the notches reduce the torsional restraint at the supports. The following route was identified and is followed below:

[p9] Step 1 — Section and material properties, classification

[p10] 356 × 127 × 33 UKB [SCI P363]:  mm,  mm,  mm,  mm,  mm,  mm,  cm⁴,  cm⁴,  cm³,  cm⁴,  dm⁶  mm⁶.

[p11] Primary beam 457 × 191 × 82 UKB [SCI P363] (for notch detailing):  mm,  mm,  mm,  mm.

[p12] Material.  mm, so  N/mm² [BS EN 10025-2, Table 7, via UK NA NA.2.4].  N/mm²,  N/mm² [EN 1993-1-1, 3.2.6(1)].

[p13] Classification [EN 1993-1-1, Table 5.2]: .

[p14] Flange outstand:  mm;  → Class 1.

[p15] Web in bending:  → Class 1.

[p16] Section is Class 1;  [EN 1993-1-1, 6.3.2.1(3)].

[p18] Step 2 — Notch detailing and local stability of the notched end

[p19] Notch geometry (supplied): notch depth  mm, notch length  mm, top flange only.

[p20] Detailing compatibility (P358 practice). The notch must clear the primary-beam flange and root:  mm  mm ✓. The notch length must clear the primary flange outstand:  mm, plus clearance ≈ 10 mm → 100 mm ✓.

[p21] Local stability limits — one flange notched, S275 [SCI P358, Check “Local stability of notched beam”]:

[p22] Notch depth:  mm →  ✓

[p23] Notch length: , so the slender-web branch applies:

[p25]  mm ✓ (the stocky-web branch, , does not apply because ).

[p26] Conclusion. The notch satisfies the P358 depth and length limits, so local buckling of the notched web need not be considered further and no stiffening is required. These limits do not cover the loss of torsional restraint at the supports of an unrestrained beam; that effect is addressed in Step 4.

[p27] Step 3 — Elastic critical moment of the unnotched reference member

[p28] Model (supplied presets). Fork supports at both ends: lateral displacement and twist prevented, minor-axis rotation and warping free → . The in-plane curvature (pre-buckling deflection) benefit is neglected, . The UDL acts on the upper flange surface and moves laterally with the beam, so it is destabilizing:  mm above the shear centre.

[p29] Formula [NCCI SN003, three-factor formula for doubly symmetric sections]:

[p31] Moment-diagram factors for a simply supported span under UDL with : ,  [NCCI SN003, Table 3.2].

[p32] Terms:

[p36] (a) With load-height effect (load at top flange,  mm):

[p38] (b) Omitting the load-height effect (load at shear centre, ), for comparison only:

[p40] The destabilizing top-flange load reduces  by . Case (a) is the one consistent with the stated loading and is carried forward:  kNm.

[p41] Step 4 — Notch reduction; Step 5 — Buckling resistance moment

[p42] Notch reduction of 

[p43] Engineering interpretation. Under the sagging UDL moment the top flange is the compression flange. At each support the notch removes this flange (and 41.5 mm of web) over  mm, so twist of the full section at the end of the notch is restrained only through the remaining tee (bottom flange + web) and the partial-depth connection. EN 1993-1-1 gives no explicit rule for this. The reduction is therefore quantified with a stated mechanical model (adopted interpretation, not a supplied fact):

[p44] Each notched end acts as an elastic torsional restraint on the full section, of stiffness . The tee has negligible warping stiffness.

[p45] The end torque of the full section () must pass through this spring. With a sinusoidal twist mode, this is equivalent to extending the twisting length at each end by , with .

[p46] Conservatively,  is applied to both the lateral and the torsional terms, i.e. . The notch reduction factor is , with the same ,  and .

[p47] Notched tee (depth  mm), root fillet conservatively ignored:

[p50] Iterating, with  Nmm²:

[p56] Lateral–torsional slenderness and reduction factor

[p57] Rolled I-section,  () → buckling curve c,  [EN 1993-1-1, 6.3.2.3(1); UK NA NA.2.17; Table 6.3]; ,  [UK NA NA.2.17].

[p59] , so LTB must be considered [6.3.2.2(4)].

[p62] Upper bounds [Eq. (6.57)]:  and . Here , so the  bound is checked but does not govern.

[p63] Modification for moment distribution [6.3.2.3(2), Eq. (6.58); UK NA NA.2.18]: for a UDL on a simply supported span  [Table 6.6]:

[p66] Buckling resistance moment

[p68] For comparison, ignoring the notch ( kNm): , ,  kNm. The notch therefore costs about 12% of the buckling resistance.

[p69] Summary and conclusions

[p70] The 50 mm × 100 mm top-flange notch satisfies the SCI P358 local-stability limits for an S275 beam with . No notch stiffening is required.

[p71] The member is governed by LTB. The destabilizing top-flange load lowers  from 63.9 to 46.5 kNm. The reduced torsional restraint at the notched ends lowers it further, to 39.6 kNm.

[p72] The design buckling resistance moment of the notched, unrestrained 356 × 127 × 33 UKB is  kNm, about 26% of  kNm. No design load was supplied, so no utilisation verdict is given.

[p73] The notch reduction rests on the stated torsional-spring model, because EN 1993-1-1 gives no explicit rule for notched ends. A refined elastic buckling analysis of the notched member could replace  if a more precise value is required.

[p75] C040 Logic Level Response

[p76] Unstiffened column base: 305 × 305 × 118 UKC (S355) on a 600 × 600 × 50 mm S275 plate, M24 8.8 bolts. Verification for moment + compression (two ULS situations).

[p77] Design basis. BS EN 1993-1-8:2005 + UK NA (joints); BS EN 1993-1-1 + UK NA; BS EN 1992-1-1 + UK NA (concrete); SCI P363 (section properties); SCI P398 practice for base-plate weld design. UK NA partial factors: , ; .

[p78] Assessment route (identified checks and sequence)

[p79] A base subject to  +  is verified with the component method (EN 1993-1-8, 6.2.8). The sequence identified is:

[p80] Step 1 — Geometry, materials and factors

[p81] Column 305 × 305 × 118 UKC [SCI P363]: , , , , ,  mm;  cm²,  cm³. S355 with  mm →  N/mm²,  N/mm² [BS EN 10025-2, Table 7; UK NA NA.2.4].

[p82] Classification [EN 1993-1-1, Table 5.2], : flange  → Class 1; web  (even in pure compression) → Class 1.

[p83] Base plate 600 × 600 × 50 mm S275:  mm →  N/mm²,  N/mm² [BS EN 10025-2, Table 7].

[p84] Concrete C30/37 [BS EN 1992-1-1, 3.1.6(1); UK NA ; Table 2.1N ]:

[p86] Joint bearing strength — supplied preset for typical foundation proportions [EN 1993-1-8, 6.2.5(7) with  and ]:  N/mm².

[p87] Bolts M24 class 8.8:  mm²,  N/mm², 26 mm holes.

[p89] Welds. The weld joins S355 to S275, so it is designed on the weaker part joined (S275:  N/mm², ) [EN 1993-1-8, 4.5.3.2, Table 4.1]:

[p91] Geometry of the joint. The bolt lines lie 225 mm either side of the column centre, outside the flanges (column half-depth 157.25 mm), and 75 mm from the plate edges. Each line has 4 bolts at  mm with  mm. T-stub parameter (supplied):  mm;  mm.

[p92] Step 2 — Force distribution

[p93] Sign convention. Tension positive; clockwise moment positive. With  the left side is in tension and the right side in compression [EN 1993-1-8, Table 6.7 convention].

[p94] Lever arms (supplied resultant positions) [EN 1993-1-8, 6.2.8.3]:

[p95] Tension resultant on the bolt line:  mm.

[p96] Compression resultant at the compression-flange centroid:  mm.

[p97]  mm.

[p98] Equilibrium. With  compressive and ,  the tension and compression T-stub forces:  and . Hence:

[p100] Column flange forces (flange model, lever arm  mm, axial force shared equally between flanges — used for weld design):

[p102] In both situations , so the bolts are in tension; the base acts as “left side in tension, right side in compression” [Table 6.7]. Governing demands: compression  kN (Situation 1); tension  kN (Situation 2).

[p103] Step 3 — Compression zone

[p104] Additional bearing width [EN 1993-1-8, 6.2.5(4), Eq. (6.5)]:

[p106] Check of projections: outward, the plate extends  mm  beyond the flange face, so there is no truncation. Inward, the bearing zone ends  mm from the centreline, so it does not overlap the opposite flange zone.

[p107] Effective bearing area under the compression flange [6.2.5(4), Fig. 6.4]:

[p109] Concrete (with grout) and plate in bending under compression [6.2.5(3), Eq. (6.4); 6.2.6.9]:

[p111] Column flange and web in compression [6.2.6.7(1), Eq. (6.21)].  kN , with  mm² and  kN [EN 1993-1-1, 6.2.6], so  needs no reduction for shear:

[p113] Compression-zone resistance [6.2.8.3]:  kN.

[p114] Step 4 — Tension zone (T-stub and bolts)

[p115] Effective lengths for the bolt row outside the tension flange [EN 1993-1-8, 6.2.6.11 → 6.2.6.5, Table 6.6 “bolt-row outside tension flange”], with 4 bolts in the row: , , , ,  mm.

[p116] Since the bolt patterns overlap (), the full-width straight yield line governs:  mm and  mm.

[p118] Prying [Table 6.2, note on ]:

[p120] An anchor bolt’s elongation length is at least  mm plus grout, plate and nut, so . No prying develops, and Modes 1 and 2 are replaced by the no-prying mode [6.2.6.11, Table 6.2]:

[p122] For reference, with prying (method 1):  kN. For Mode 2,  mm, giving  kN.

[p123] Mode 3, bolt failure [Table 6.2; 6.2.6.12]:  kN. Punching shear:  kN , so it does not govern [Table 3.4]. Bond/anchorage of the anchor bolts in the concrete is assumed adequate (EN 1992-4, outside scope).

[p124] Tension-zone resistance:  kN (Mode 3 — bolts govern; the 50 mm plate is stiff).

[p125] Overall moment resistance [EN 1993-1-8, 6.2.8.3, Table 6.7 — left tension / right compression], with . Setting  or  in the equilibrium of Step 2 gives:

[p127] Situation 1 ( mm):  kNm  ✓ (0.98)

[p128] Situation 2 ( mm):  kNm  ✓ (0.98)

[p129] Step 5 — Welds

[p130] Tension-flange weld (specified 12 mm leg,  mm). Design force = the column tension-flange force,  kN (Situation 2). This exceeds the bolt-line resultant (799.8 kN), so it is conservative. Weld length on the outer face plus both inner faces (flange-tip returns ignored, conservatively):  mm.

[p131] Simplified method [EN 1993-1-8, 4.5.3.3]:

[p133] Directional method [4.5.3.2, Eq. (4.1)]: the weld carries transverse tension at 45° to the throat, so  and . This gives  N/mm, i.e. 1.225 × the simplified value. Also  allows 3507 N/mm, which does not govern.

[p135] Even if the axial-force relief of the tension flange is ignored ( kN), the directional method gives a utilisation of 0.90 ✓.

[p136] Compression-flange weld. The compression-flange force is compressive in both situations (2183.2 and 1358.2 kN), and the column has a sawn end. Compression is therefore transferred by direct bearing (full-contact bearing assumed, per the sawn-end preparation), and the compression-flange weld carries no calculable design force. A nominal weld is sufficient to locate the column and resist incidental actions. For the stated symmetric arrangement, providing the same 12 mm weld as on the tension flange is a detailing choice, not a strength requirement.

[p137] Web weld for horizontal shear ( kN). The shear is carried by the web welds, both sides, over  mm:

[p139] A 6 mm leg fillet weld ( mm, ≥ the 3 mm minimum of 4.5.2(2)) on both sides of the web gives  kN  kN ✓ (0.16).

[p140] Note (outside the stated scope): shear transfer from the plate to the foundation by friction [EN 1993-1-8, 6.2.2(6), ] gives  kN in Situation 1. In Situation 2 it gives only  kN  kN, so the anchor bolts in shear (or a shear nib) must take the shear in that case.

[p141] Summary and conclusions

[p142] The compression zone is governed by the concrete bearing T-stub ( kN), critical in Situation 1 (high compression).

[p143] The tension zone is governed by bolt tension, Mode 3 ( kN), critical in Situation 2 (low compression). The 50 mm plate is stiff enough that no prying develops and the plate bending modes do not govern.

[p144] The specified 12 mm leg tension-flange weld is adequate by both the simplified and the directional method. With the sawn bearing end, the compression-flange weld is nominal. A 6 mm fillet weld on each side of the web carries the horizontal shear.

[p145] The base arrangement with the 12 mm tension-flange weld is adequate for both ULS situations. The maximum utilisation is ≈ 0.98 (compression T-stub, bolt tension and ), so there is little reserve.

[p147] C087 Logic Level Response

[p148] IPE 400 (S355) end span, L = 6 m, along line E — cross-section checks and lateral–torsional buckling for (1) end restraints only and (2) an additional mid-span restraint

[p149] Design basis. EN 1993-1-1:2005 with EN recommended values (no National Annex specified):  [6.1(1) Note 2B]; EN 1993-1-5 for .  GPa,  GPa [3.2.6].

[p150] Assessment route (identified checks and sequence)

[p151] Step 1 — Actions, properties and classification

[p152] Design actions in the checked (left) 6 m span — from the supplied diagrams. The moment diagram is piecewise linear (sagging positive):

[p153]  kNm (left support, hogging),  kNm (mid-span, 3 m),  kNm (right support, hogging).

[p154] Slopes:  kN (left half) and  kN (right half). The linear diagram therefore corresponds to a concentrated load from the secondary beam at mid-span,  kN.

[p155] Design shear (supplied, right half):  kN. It is used for the shear checks (≥ 75.2 kN implied by the slope, conservative).  and  occur at different sections.

[p156] Governing actions:  kNm (sagging, mid-span);  kNm (hogging, right support);  kN.

[p157] IPE 400 [section tables]: , , , ,  mm;  cm²,  cm²,  cm⁴,  cm³,  cm⁴,  cm⁴,  cm⁶;  mm,  mm.

[p158] Material. S355,  mm →  N/mm² [EN 1993-1-1, Table 3.1]; .

[p159] Classification [Table 5.2]:

[p160] Flange:  mm;  → Class 1.

[p161] Web (bending):  → Class 1.

[p162] Section Class 1 → plastic resistance; .

[p163] Step 2 — Cross-section resistance

[p164] Bending [6.2.5(2), Eq. (6.13)]:

[p166] Shear [6.2.6(2)–(3)]:  mm²  mm² (, EN 1993-1-5 5.1(2) Note).

[p168] Shear buckling [6.2.6(6)]:  → no shear-buckling verification is required.

[p169] Bending–shear interaction [6.2.8(2)]: . No reduction of the moment resistance is needed at any section, including the right support where  kNm coexists with the maximum shear.

[p170] Cross-section resistance is satisfied (maximum utilisation 0.25).

[p171] Step 3 — LTB, case 1: lateral restraint at the end supports only

[p172] Model. “Standard case” supports: lateral displacement and twist prevented, lateral rotation and warping free → ,  m. The mid-span load acts at the upper flange and is destabilizing:  mm. The moment diagram is the actual one above (hogging ends, sagging mid-span).

[p173] Elastic critical moment. No single tabulated / pair covers end moments combined with a destabilizing point load.  was therefore obtained from an elastic LTB eigenvalue analysis of the thin-walled beam (Vlasov theory, the same model as the LTBeam software). The model has 120 cubic elements; degrees of freedom ; fork ends; the actual moment diagram; the point load at height . Its critical-moment formulation is the energy expression underlying the SN003 formula:

[p175] The solver was verified against the classical coefficients for a simply supported span: UDL ,  (tabulated 1.132/0.459); mid-span point load ,  (tabulated 1.365/0.553); uniform moment .

[p176] Reference value for uniform moment ():

[p178] The top-flange load reduces  by 55%. The effect is large because the load needed to produce  kNm against hogging end moments is high (144.6 kN, against  kN for a simple span).

[p179] Slenderness and reduction — general method [6.3.2.2]. Rolled I-section,  → curve b,  [Tables 6.4, 6.3]; .

[p183] Verification:  ✓. If the load-height effect were omitted, the result would be ,  and  kNm, overestimating the resistance by 81%.

[p184] Step 4 — LTB, case 2: additional restraint at mid-span

[p185] Model. The secondary beams at mid-span prevent lateral displacement of the compression flange and twist. Each 3 m segment is therefore bounded by restraints and taken with , which conservatively ignores the warping continuity between segments. The load is applied at the restrained section, so it has no load-height effect ( irrelevant). Each segment carries a linear moment diagram.

[p186] [ for linear moment, ECCS/ENV 1993-1-1 Annex F expression with the 2.70 cap; the eigenvalue analysis above gives  (A–B) and 2.77 (B–C), so 2.70 is conservative.]

[p191] Verification:  ✓ (both segments; same  and the same  kNm at B). A whole-beam eigenvalue analysis with the mid-span restraint gives  kNm, confirming that the segment approach is slightly conservative.

[p192] Comparison of the two arrangements

[p193] Conclusions

[p194] The IPE 400 (S355) is Class 1. Cross-section bending (0.25) and shear (0.087) are satisfied; shear buckling and M–V interaction need not be considered.

[p195] Case 1 — end restraints only: with the destabilizing upper-flange load,  kNm, ,  and  kNm  kNm. The beam is adequate, but LTB governs (utilisation 0.82). The load-height effect is decisive; neglecting it would overstate the resistance by 81%.

[p196] Case 2 — mid-span restraint: halving the unrestrained length and loading at the restrained point removes the load-height effect, giving  kNm (utilisation 0.28), about 3 times the case-1 resistance.

[p197] The governing end span is safe under both bracing arrangements. Mid-span bracing by the secondary beams roughly triples the LTB resistance.

[p199] C089 Logic Level Response

[p200] Column A–C, IPE 360 (S355), height 6.0 m, sway frame — N = 280 kN, M linear 0 → 220 kNm. Cross-section and member verification (Method 2, Annex B)

[p201] Design basis. EN 1993-1-1:2005, EN recommended values (no National Annex specified): .  GPa,  GPa (supplied). Internal forces are second-order values from the global analysis [5.2.2(7)b]. Member checks therefore use the non-sway buckling length  m (supplied).

[p202] Assessment route (identified checks and sequence)

[p203] Step 1 — Properties, critical section and classification

[p204] IPE 360 [section tables]: , , , ,  mm;  cm²,  cm⁴,  cm³,  cm,  cm⁴,  cm,  cm⁴,  cm⁶.

[p205] Material. S355,  mm →  N/mm² [Table 3.1]; .

[p206] Actions (second-order, supplied):  kN (compression, constant);  linear from 0 at A to 220.0 kNm at C ( kNm). Shear is neglected (supplied).

[p207] Critical section.  is constant and  is maximum at C, so section C governs both classification and cross-section resistance.

[p208] Classification at C [Table 5.2]:

[p209] Flange outstand:  mm;  → Class 1.

[p210] Web,  mm, , under compression + bending. Assuming a plastic stress distribution, the web depth needed to carry  is  mm, so

[p212]  → Class 1. Section C is Class 1 → plastic resistances; Annex B Table B.1/B.2 plastic formulae.

[p213] Step 2 — Cross-section resistance at C

[p215] Criterion for reducing  [6.2.9.1(4), Eqs. (6.33), (6.34)]:

[p216]  kN, and  ✓

[p217]  kN, and  ✓

[p218] No allowance for axial force is needed. For confirmation, Eq. (6.36) gives , so it is capped at  kNm.

[p220] Step 3 — Member buckling resistances (Method 2)

[p221] Characteristic resistances:  kN;  kNm [Table 6.7, Class 1].

[p222] Flexural buckling [6.3.1.2–6.3.1.3]: . Rolled I, ,  mm → – curve a (), – curve b () [Table 6.2, Table 6.1].

[p223] Lateral–torsional buckling of the 3 m segments, laterally restrained at A, B and C; each segment taken with fork conditions, . Segment B–C carries  from 110 to 220 kNm () and is critical. Segment A–B carries 0 to 110 kNm (, ,  kNm for  kNm) and is less onerous.

[p224]  (ECCS/ENV Annex F expression; an eigenvalue check gives 1.32).

[p226] Rolled-section method [6.3.2.3, EN recommended values]: , ; rolled I with  → curve c,  [Table 6.5].

[p229] Modified reduction factor [6.3.2.3(2), Eq. (6.58)]: linear moment with  →  [Table 6.6].

[p231] Step 4 — Interaction checks (Annex B, Method 2)

[p232] Equivalent moment factors [Table B.3]:

[p233] : in-plane moment diagram over A–C, linear 0 → 220 kNm,  → .

[p234] Interpretation: Table B.3 prescribes  for a sway buckling mode. Here, however, the sway effects are already included in the second-order moments and the member is checked with its non-sway length [5.2.2(7)b], so the moment-gradient value applies.

[p235] : moment diagram between lateral restraints (segment B–C),  → .

[p236] Axial ratios:

[p238] Interaction factors — Class 1, member susceptible to torsional deformation [Tables B.1, B.2]:

[p243] Bending term: 

[p244] Member checks [6.3.3(4)]:

[p247] Sensitivity: if  were adopted conservatively, then  and Eq. (6.61) = 0.781. Eq. (6.62) still governs (0.874).

[p248] Conclusions

[p249] The governing section is the top section C ( kN,  kNm). It is Class 1 and its cross-section resistance is adequate (0.61), with no reduction of  for axial force.

[p250] The member stability check (Method 2) is governed by Eq. (6.62): out-of-plane flexural buckling over 3 m interacting with LTB of the upper segment B–C. The utilisation is 0.874.

[p251] The IPE 360 column A–C in S355 is adequate. As specified, the numerical assessment is limited to the governing section C and the full member.

[p253] C101 Logic Level Response

[p254] Stainless steel beam-column: welded I-section 200 × 200 × 6 mm (flanges and web), grade 1.4401, L = 3.50 m, eccentric load N = 120 kN at e = 200 mm; minor-axis buckling prevented

[p255] Design basis. EN 1993-1-4:2006 (with EN 1993-1-1 and EN 1993-1-5 where referenced) and the Design Manual for Structural Stainless Steel, 3rd edition (DMSSS). EN recommended values are used for national choices (no National Annex specified). Partial factors:  [EN 1993-1-4, 5.1(2); DMSSS partial-factor table].

[p256] Assessment route (identified checks and sequence)

[p257] Step 1 — Actions and properties

[p258] Actions.  kN (supplied design value). The load acts at  mm from the column axis, at the top end, in the plane of the web (major-axis bending):

[p260] The structural model is a pinned base with lateral restraint at the top,  m.  varies linearly from 24.0 kNm at the loaded top to zero at the hinge. The interaction expression below uses the maximum value, 24.0 kNm.

[p261] Gross section (welds neglected in the area):  mm,  mm, weld throat  mm (leg  mm).

[p265] Material, grade 1.4401 [EN 1993-1-4, 2.1.2, Table 2.1 (EN 10088-2); DMSSS material tables]. For a welded section fabricated from hot-rolled plate/strip,  N/mm² and  N/mm². This is an adopted interpretation of the product form; the cold-rolled-strip value of 240 N/mm² would be unconservative if the plate is hot-rolled.  N/mm² [EN 1993-1-4, 2.1.3].

[p267] Step 2 — Classification and effective properties

[p268] Widths are measured from the weld toes:

[p269] Flange outstand:  mm; .

[p270] Web:  mm; .

[p271] Classification [EN 1993-1-4, Table 5.2]:

[p272] The cross-section is Class 4 (flanges), so effective properties are required.

[p273] Flange effective width [EN 1993-1-4, 5.2.3, Eq. (5.3) for welded outstands;  for uniform compression, EN 1993-1-5 Table 4.2]:

[p276]  mm. The ineffective strip at each outstand tip is  mm.

[p277] Effective area in uniform compression. All four outstands are reduced; the web is Class 3 and fully effective:

[p279] The effective section stays doubly symmetric, so the neutral-axis shift under pure compression is .

[p280] Effective section in major-axis bending. Only the compression flange is reduced:  mm² removed. The web is Class 1 in bending and fully effective. Taking moments of area about the tension-flange outer face:

[p282] The neutral axis therefore moves  mm towards the tension flange.

[p285] Step 3 — Major-axis flexural buckling

[p286] Minor-axis (and hence torsional–flexural and lateral–torsional) buckling is prevented by the supplied lateral restraints. Only major-axis flexural buckling is checked, with  m (pinned–pinned).

[p289] Welded open section, major axis: ,  [EN 1993-1-4, 5.4.2, Table 5.3; DMSSS flexural-buckling table].

[p293] Cross-section compression resistance, for reference:  kN.

[p294] Step 4 — Combined compression and major-axis bending

[p295] Interaction expression for axial compression + major-axis moment, preventing premature major-axis buckling [EN 1993-1-4, 5.5; DMSSS beam-column interaction]:

[p297]  kN. Minor-axis and torsional modes are excluded by the restraints, so no LTB or minor-axis term appears.

[p298]  (symmetric effective section in compression).

[p299] Effective-section bending factor (Class 4): , so  cm³.

[p300] Interaction factor:

[p302] Bounds: , so the lower bound governs: .

[p304] Cross-section check at the loaded end, for completeness [EN 1993-1-1, 6.2.9.3, Eq. (6.44)]:

[p306] Conclusions

[p307] The 200 × 200 × 6 welded 1.4401 section is Class 4 because of its slender outstand flanges. The compression flange’s effective width governs the effective area and the effective bending modulus.

[p308] With minor-axis buckling prevented, the governing member check is major-axis buckling combined with the 24 kNm eccentricity moment. The lower bound  applies, giving an interaction ratio of 0.83.

[p309] The beam-column is adequate. The result depends on the adopted  N/mm² (hot-rolled product form); using 240 N/mm² for cold-rolled strip would only increase the margin.

[p311] C102 Logic Level Response

[p312] Nominally pinned column base: 305 × 305 × 137 UKC (S355) bearing on a 600 × 600 × 35 mm S275 plate;  kN (compression),  kN; C25/30 foundation

[p313] Design basis. BS EN 1993-1-8:2005 + UK NA; BS EN 1992-1-1 + UK NA; SCI P358 effective-area procedure for column bases; SCI P363 section data. ,  [UK NA to BS EN 1993-1-1/1-8]; ,  [UK NA to BS EN 1992-1-1].

[p314] Assessment route (identified checks and sequence)

[p315] Step 1 — Actions, materials and factors

[p316] ULS actions (supplied):  kN (compression),  kN.

[p317] Column 305 × 305 × 137 UKC [SCI P363]: , , , ,  mm;  cm²; perimeter (surface area per metre)  m.

[p318] Base plate 600 × 600 × 35 mm S275:  mm →  N/mm²;  N/mm² [BS EN 10025-2, Table 7].

[p319] Concrete C25/30 [BS EN 1992-1-1, 3.1.6(1) + UK NA]:  N/mm².

[p320] Welds: 8 mm leg fillet welds, throat  mm. The weld is designed on the weaker part joined (S275:  N/mm², ) [EN 1993-1-8, 4.5.3.2, Table 4.1]:

[p322] Step 2 — Bearing strength; Step 3 — Effective area and plate plan

[p323] Joint bearing strength [EN 1993-1-8, 6.2.5(7), Eq. (6.6); EN 1992-1-1, 6.7(2), Eq. (6.63)]:

[p324] Dispersion:  (supplied), so  → .

[p325] Grout characteristic strength  and grout thickness  the smallest plate width (supplied) → .

[p327] Required effective area:

[p329] Bearing projection . For an I-section without overlap of the flange T-stubs, the effective area of the “I-shaped” bearing zone is [SCI P358 column base procedure; EN 1993-1-8, 6.2.5(4), Fig. 6.4]:

[p332] T-stub overlap check:  mm  mm. The flange zones do not overlap between the flanges, so the formula is valid.

[p333] Plate plan dimensions (required effective outline):  mm  mm ✓;  mm  mm ✓. The 600 × 600 mm plate is large enough.

[p334] Step 4 — Plate thickness

[p336] Equivalently, the 35 mm plate can mobilise  mm  mm. This gives  mm² and a bearing resistance  kN  kN ✓ (utilisation 0.89).

[p337] Step 5 — Welds

[p338] Load-transfer condition. The column bears directly on the plate (end prepared for full-contact bearing), so  is transferred in direct bearing. The welds need not carry the axial force; they carry the horizontal shear and hold the column in position.

[p339] Web welds for shear — simplified method [EN 1993-1-8, 4.5.3.3].  acts parallel to the web and is carried by the two web runs (one on each side of the web, 100 mm each).

[p340] Effective length per run [EN 1993-1-8, 4.5.1(1), conservatively deducting  for starts and stops]:  mm  mm ✓ [4.5.1(2)], so the welds may be designed to carry load.

[p341] Design resistance per unit length:  N/mm.

[p343] (Using the full 2 × 100 mm length gives 249.5 kN.) The flange welds (8 mm leg) are nominal, because compression is carried in bearing.

[p344] Shear transfer to the foundation (noted for completeness): friction capacity  kN  kN [EN 1993-1-8, 6.2.2(6)], so no shear key or anchor-bolt shear is needed.

[p345] Conclusions

[p346] The joint bearing strength is  N/mm² (, dispersion factor 1.5). A bearing projection of  mm is required; the T-stubs do not overlap, and the 600 × 600 mm plate is adequate in plan.

[p347] The 35 mm S275 plate exceeds the required 31.4 mm.

[p348] Axial load is transferred by direct bearing. The 8 mm web welds (2 × 100 mm) resist the 100 kN shear with a utilisation of 0.45.

[p349] The base plate is adequate.

[p351] C103 Logic Level Response

[p352] Fatigue of the chord of a welded stainless steel RHS K gap joint: chord RHS 50 × 50 × 4, braces RHS 30 × 30 × 2, gap 11 mm, grade 1.4301 ( N/mm²); variable-amplitude spectrum

[p353] Design basis. EN 1993-1-9:2005, applicable to stainless steel per the problem statement and DMSSS 3rd ed. (fatigue section). Clause references are to EN 1993-1-9 unless noted. EN recommended values are used for the partial factors (no National Annex specified).

[p354] Assessment route (identified checks and sequence)

[p355] Step 1 — Fatigue detail and S–N curve

[p356] Geometry (chord index 0, brace index ): , , , ,  mm.

[p357] Detail category [Table 8.7, gap joints, K/N, rectangular hollow sections, chord]:  N/mm² for  (36 for ; linear interpolation is not needed). Slope .

[p358] Fatigue strength curve [7.1, with  for the Table 8.7 node details]:

[p360] Constant-amplitude fatigue limit at :  N/mm².

[p361] Cut-off limit at :  N/mm².

[p362] Step 2 — Secondary bending

[p363] The nominal chord stresses come from an axial-force (pin-jointed) analysis. The joint stiffness and the local geometry of the welded node cause secondary bending moments, which are allowed for by magnifying the axial stress ranges by  [4(2), Table 4.2 — RHS lattice girders, gap joints, K type, chords: ].

[p364] Static stress-range limit:  N/mm² ✓ [8(1)].

[p365] Step 3 — Partial factors

[p366]  [3(7), recommended value].

[p367] Damage-tolerant assessment, low consequence of failure →  [3(7), Table 3.1, recommended values].

[p368] Step 4 — Variable-amplitude assessment

[p369] Factored stress ranges  and endurances  [7.1; Annex A]:

[p370] All three ranges exceed  N/mm², the third only marginally. No range lies below the cut-off  N/mm², so every block contributes damage.

[p371] Palmgren–Miner damage sum [Annex A, A.5]:

[p373] Conclusions

[p374] The joint satisfies the Table 8.7 validity limits for RHS K gap joints, with  exactly at its limit. With  the chord is detail category 71 with slope .

[p375] Secondary bending is allowed for with  (chord, K gap joint), giving design stress ranges of 150, 105 and 60 N/mm².

[p376] With  and  (damage-tolerant, low consequence), the cumulative damage is . The chord of the welded hollow-section joint is adequate in fatigue for the specified spectrum.

[p377] Without the  magnification, the damage would be underestimated as 0.10. Including secondary bending is therefore essential.

[p379] C104 Logic Level Response

[p380] Selection of steel sub-grades to avoid brittle fracture — exposed S355 frame: 457 × 191 × 98 UKB beam flanges (19.6 mm) welded to a 305 × 305 × 198 UKC column flange (31.4 mm)

[p381] Design basis. BS EN 1993-1-10:2005 + UK National Annex; NCCI PD 6695-1-10:2009, clause 2.2 (maximum thicknesses for steelwork in buildings); BS EN 10025-2:2004; BS EN 1990 (combination for the brittle-fracture situation).

[p382] Assessment route (identified checks and sequence)

[p383] Step 1 — Design basis and detail dimensions

[p384] Action combination. The brittle-fracture check is an accidental-type situation [EN 1993-1-10, 2.2(4)]:

[p386] The supplied design stresses are those due to  and , so  N/mm² is used directly in the beam flange. Taking  in full is conservative (). The column has  (no tension).

[p387] Member data [SCI P363]:

[p388] Attachment dimensions (from the detail and the 12 mm fillet welds):

[p389] Beam: the tension flange is welded across its end to the column flange. The transverse fillet welds run the full flange width, 192.8 mm, transverse to the flange stress.

[p390] Column: the beam flanges and stiffeners are welded transversely onto the column flange. In the column’s stress direction, the beam-flange attachment length is  mm.

[p391] Temperature and adjustment terms [EN 1993-1-10, 2.3.2, Eq. (2.2)]: :

[p392] : exposed (external) steelwork in a UK building → −15 °C [PD 6695-1-10, 2.2; −5 °C would apply to internal steelwork].

[p393]  (no radiation loss),  (reference strain rate),  (no cold forming) — all supplied.

[p394] : UK safety allowance [UK NA], . Here  (no gross stress concentration, supplied), and  depends on the detail type (Steps 2 and 3).

[p395] Step 2 — Beam sub-grade

[p396] Detail classification. The tension flange is welded across its end, the most onerous welded category (“welded across ends”) [UK NA detail-type adjustment; PD 6695-1-10, 2.2]:  °C.

[p397] Stress level: .

[p398] Initial selection — single reference stress level  (UK table basis, before the stress adjustment):

[p400] Limiting thicknesses at  [EN 1993-1-10, Table 2.1, S355, linear interpolation between −30 and −40 °C]:

[p401] The initial selection is S355J0.

[p402] Adjustment for the actual stress level. The actual stress is , not . Allowing for this is equivalent to using the  column of Table 2.1 at the same . It is also equivalent to a reference-temperature increase of about +20 °C at the  level, which gives the same limits (UK NA approach: the single-stress-level table with an adjustment ).

[p403] With the actual stress level, S355JR meets the requirement (27.5 mm ≥ 19.6 mm). At the reference stress level , S355J0 would be needed.

[p404] Beam selection: S355JR satisfies the code requirement at the stated maximum tensile stress of 175 N/mm². S355J0 is selected for the beams. This avoids reliance on the stress-level relaxation for an exposed, welded-across-ends tension flange, and it remains valid if the tensile stress rises to  ( mm).

[p405] Step 3 — Column sub-grade

[p406] Detail classification. The column flange carries welded transverse attachments (beam flanges, stiffeners). The element itself is not welded across its end, but it is conservatively taken in the same welded category as the beam:  °C →  °C.

[p407] Absence of tensile stress. The column carries no tensile stress (). EN 1993-1-10 governs tension elements and welded elements in which tensile stress can arise. In a compression-only element the applied-stress driver for brittle fracture is absent; only welding residual stresses remain. These are covered here by using the lowest tabulated stress level, , in place of the actual non-tensile stress [EN 1993-1-10, Table 2.1; UK NA stress-level adjustment; PD 6695-1-10, 2.2 guidance on stress level].

[p408] Initial selection at ,  °C (for reference): JR 15.0 mm ✗, J0 22.5 mm ✗, J2 37.5 mm ≥ 31.4 ✓. A column carrying tension at the reference stress would therefore need S355J2.

[p409] Adjusted for zero tensile stress ( column) [Table 2.1, S355]:

[p410] Column selection: S355JR (57.5 mm ≥ 31.4 mm). The sub-grade is not governed by brittle fracture because the column carries no tensile stress.

[p411] Conclusions

[p412] With  °C for exposed steelwork, a −20 °C allowance for welding across the end, and no radiation, strain-rate or cold-forming effects, the reference temperature is −35 °C.

[p413] Beam: S355J0 is selected. S355JR would be adequate only by relying on the actual stress level, 0.50 .

[p414] Column: with no tensile stress, S355JR is adequate (limiting thickness 57.5 mm, flange 31.4 mm).

[p415] The column flange is loaded through its thickness by the welded beam tension flange. Its resistance to lamellar tearing (Z-quality, EN 1993-1-10 Section 3) is a separate check outside this brittle-fracture selection.

[p417] C093 Logic Level Response

[p418] Required throat of two identical C-shaped fillet-weld groups (stainless steel 1.4401) under  kN,  kN,  kN — simplified and basic-strength approaches

[p419] Design basis. EN 1993-1-8:2005 §4.5 (fillet welds, elastic weld-group analysis) as applied to stainless steel by EN 1993-1-4:2006 §6 (design of joints) and the DMSSS 3rd ed. joint-design rules. EN recommended values are used (no National Annex specified):  [EN 1993-1-4, 5.1(2)]; correlation factor  for all stainless steel grades [EN 1993-1-4, 6.3; DMSSS welded connections].

[p420] Assessment route (identified checks and sequence)

[p421] Step 1 — Material and resistance basis

[p422] Parent metal, grade 1.4401 [EN 1993-1-4, 2.1.2, Table 2.1 (from EN 10088-2); DMSSS material tables]. Hot-rolled plate is adopted as the governing product form (lowest specified tensile strength):  N/mm²,  N/mm². The weld metal strengths exceed those of the parent metal (supplied), so the parent-metal  governs.

[p423] Factors: ,  (stainless steel).

[p424] Simplified criterion [EN 1993-1-8, 4.5.3.3, Eq. (4.4)]:

[p426] Basic-strength criterion [EN 1993-1-8, 4.5.3.2, Eq. (4.1) form]. The supplied conservative acceptance limit replaces  N/mm²:

[p428] Step 2 — Elastic weld-group analysis

[p429] Configuration (interpretation of the geometry). Each group is a “C” in the – plane: two horizontal runs, 175 mm long at  mm, joined by a 250 mm vertical run. The horizontal runs end at the column face,  mm from the column centreline. The vertical run therefore lies at  mm (lapped bracket plate). The load line is at  mm; the load point is 140 mm above the group centroid ( positive downwards, so  mm). The effective load point is in the weld plane ().

[p430] Load per group (equal sharing, supplied):  kN,  kN,  kN.

[p431] Line properties (welds treated as lines of unit throat):

[p437] The group is symmetric about , so .

[p438] Eccentricities and moments about the centroid:  mm,  mm.

[p441] Force per unit length at a point  relative to the centroid:

[p443] Critical point. Scanning all points of the group, the governing point for both methods is the free end of the upper horizontal run at the column face:  mm,  mm. There the direct and torsional components add.

[p448] Step 3 — Simplified method

[p450] Long-weld reduction [EN 1993-1-8, 4.11]: the longest run is 250 mm  (≈ 780–900 mm for  = 5.2–6 mm), so  and there is no reduction. The throat is full size over the whole indicated length (supplied), so no end deductions are made.

[p451] Rounding. Rounding to  mm is not adequate (). The throat must be rounded up:  mm gives  ✓.

[p452] Step 4 — Basic-strength (directional) method

[p453] At the critical point (horizontal run, axis along ):  N/mm along the weld. The in-plane transverse component is  N/mm, and the out-of-plane component is  N/mm.

[p454] For a right-angle equal-leg weld the throat plane is at 45°, so both transverse components project onto it. The orientation of the weld relative to the sign of  is not fixed by the data, so the more onerous combination is taken:

[p457] (The alternative orientation gives 1785.3 N/mm.)

[p459] Practical selection: constant throat  mm (≈ 8.5 mm leg) for all runs. Check:  ✓. A 5 mm throat would fail: 1.08 by this method and 1.04 by the simplified method.

[p460] Comparison of the two approaches. Normally the directional method gives the smaller throat, because transverse loading is up to 1.22 times stronger. Here it requires slightly more (5.42 mm against 5.18 mm) for two reasons. First, the supplied conservative limit  is 10% below . Second, the critical point carries a large longitudinal shear component , for which the directional method gains nothing. Both approaches lead to the same practical throat.

[p461] Conclusions

[p462] Each C-shaped group carries half the load. The governing point is the free end of the upper horizontal run, where the in-plane torsion (50.7 kNm) adds to the direct shear. The resultant there is 1244.5 N/mm.

[p463] No long-joint reduction applies.

[p464] A constant 6 mm throat fillet weld (8.5 mm leg) is required for both groups. A 5 mm throat is inadequate under either approach, so the required value must be rounded up, not down.

[p466] C105 Logic Level Response

[p467] Column base transferring moment and compression: 305 × 305 × 137 UKC (S355) on a 600 × 600 × 40 mm S275 plate;  kN (compression) with  kNm (clockwise); C25/30

[p468] Design basis. BS EN 1993-1-8:2005 + UK NA (6.2.5, 6.2.6.9, 6.2.8 and Table 6.7); BS EN 1992-1-1 + UK NA; SCI P363 data. ; ; .

[p469] Assessment route (identified checks and sequence)

[p470] Step 1 — Actions and joint properties

[p471] Simultaneous ULS actions (only combination):  kN (compression),  kNm (clockwise).

[p473] Column 305 × 305 × 137 UKC [P363]: , , ,  mm,  cm³; S355 with  mm →  N/mm² [BS EN 10025-2].

[p474] Plate 600 × 600 × 40 mm S275:  mm →  N/mm².

[p475] Concrete and bearing strength.  N/mm² [BS EN 1992-1-1, 3.1.6 + UK NA]. Dispersion  gives  [EN 1992-1-1, 6.7(2)]. The grout conditions are met, so  [EN 1993-1-8, 6.2.5(7)]:

[p477] Resistance factor:  [UK NA].

[p478] Step 2 — Flange resultants and equivalent T-stub forces

[p479] Lever arm between the flange centroids [EN 1993-1-8, 6.2.8.3: compression resultants at the flange centres]:  mm,  mm.

[p482] Both flanges remain in compression ( mm). This is the Table 6.7 case “left side in compression, right side in compression”, so the holding-down bolts carry no tension. The governing side is the right (compression) flange: T-stub demand 1309.1 kN.

[p483] Step 3 — Effective area and moment resistance

[p484] Effective area required under the right flange:

[p486] For the flange T-stub,  [6.2.5(4), Fig. 6.4]:

[p489] Plate capability [6.2.5(4), Eq. (6.5)]:  mm  ✓.

[p490] Moment resistance [6.2.8.3, Table 6.7 — both sides in compression, governed by the right side]. With  and  increasing in proportion (constant ):

[p492] (a) Resistance constructed to meet the demand — effective area sized exactly for the demand ( mm,  kN):

[p494] This equality holds by construction. It shows the required  and area, not a reserve.

[p495] (b) Optimised maximum capacity — the full projection the 40 mm plate can mobilise,  mm:

[p499] The compression demand on the left side (70.9 kN) is far below the same 1596.8 kN resistance. Note also that if  is held at 1380 kN, the base stays fully in compression only up to  kNm. Beyond that, the left side would need anchor-bolt tension.

[p500] Column flange and web in compression [6.2.6.7]:  kN  kN ✓ (0.49). Hence  kN.

[p501] Step 4 — Plate dimensions and effective-area limits

[p502] Conclusions

[p503] Under the simultaneous 1380 kN compression and 185 kNm moment, both flanges are in compression: 1309.1 kN on the right, 70.9 kN on the left. The anchor bolts are not in tension.

[p504] The governing (right) flange needs an effective bearing area of 92 410 mm² ( mm, 192.5 × 480.0 mm). This demand-matched area reproduces  kNm by construction.

[p505] Mobilising the 40 mm plate fully ( mm) gives  kN and an optimised  kNm at the same eccentricity, a utilisation of 0.82.

[p506] The 600 × 600 × 40 mm S275 plate satisfies all effective-area limits (no overlap, within plate edges, thickness ≥ 34.2 mm). The base is adequate for the stated actions.

[p508] C106 Logic Level Response

[p509] Bearing column splice with cap and base plates: 254 × 254 × 73 UKC (upper) on 305 × 305 × 118 UKC (lower), S275; plates 315 × 308 × 16 mm; 4 M20 8.8 bolts

[p510] Design basis. BS EN 1993-1-8:2005 + UK NA; BS EN 1993-1-1 + UK NA; SCI P358 (column splices, bearing type with cap/base plates; structural-integrity tying). Partial factors [UK NA]: , ; for structural-integrity (tying) checks  [UK NA to BS EN 1993-1-8, Table NA.1].

[p511] Assessment route (identified checks and sequence)

[p512] Step 1 — Actions, properties and stiffness continuity

[p513] Sections [SCI P363]:

[p514] Upper, 254 × 254 × 73 UKC: , , , ,  mm;  cm²,  cm³,  cm³. S275,  →  N/mm².

[p515] Lower, 305 × 305 × 118 UKC: , , ,  mm.

[p516] Plates 315 × 308 × 16 mm S275: ,  N/mm² [BS EN 10025-2]. Bolts M20 8.8:  mm²,  N/mm²,  mm. Spacing: ,  (along the depth); ,  (across the width). The bolts lie between the flanges, 60 mm either side of the web.

[p517] ULS actions (persistent/transient):

[p519] Net tension [P358 splice procedure]. The minimum coexisting compression is the permanent part alone, taken as favourable (, i.e.  kN):

[p521] No net tension occurs: the whole section stays in compression, so the bolts carry no tension under the ULS actions.

[p522] Continuity of stiffness. The splice is 600 mm above floor level in a braced frame. That is the standard P358 location close to the floor restraint, where moments from member buckling and imperfections are small. Bearing between the machined/flat plate faces, together with the four-bolt connection, preserves alignment and continuity across the splice about both axes. The upper section governs the column’s buckling resistance in its own storey. No additional stiffness requirement arises at this location. (A splice near mid-height would need to transmit the second-order moments [EN 1993-1-8, 6.2.7.1(13)], which is not the case here.)

[p523] Step 2 — Compression and moment

[p524] Bearing transfer. The column ends and plates are prepared for full-contact bearing, so  and the compressive flange forces pass directly in bearing [EN 1993-1-8, 6.2.7.1(14)]. The serial sizes differ: the outer face of the upper flange is at 127.05 mm from the centreline, while the inner face of the lower flange is at 138.55 mm, an 11.5 mm offset. The load disperses at 45° through the two plates ( mm ≥ 11.5 mm) [P358 dispersion rule for different serial sizes] ✓. The webs are aligned.

[p525] Splice (upper section) resistance to compression and moment [EN 1993-1-1, 6.2.1(7)]:

[p527] The equivalent maximum bearing stress is  N/mm²  N/mm² ✓.

[p528] Robustness provision for full-contact bearing [EN 1993-1-8, 6.2.7.1(14)]: splice material should transmit 25% of the maximum compression,  kN. The four bolts in tension provide  kN, where  kN [Table 3.4] ✓.

[p529] Step 3 — Horizontal shear

[p530] Single-bolt shear (threads in the shear plane, class 8.8) [EN 1993-1-8, Table 3.4]:

[p532] Bearing on the 16 mm plates [Table 3.4]. Shear along the depth: , , ,  mm.

[p533] ; .

[p534] .

[p536] Shear across the width gives the same value (, ).

[p537] Bolt group [EN 1993-1-8, 3.7(1)]: since , the group resistance is  kN  kN ✓ (0.02).

[p538] Step 4 — Column-to-plate welds

[p539] The compression passes in direct bearing, so the welds carry only horizontal shear, locate the members, and carry the tying force (Step 5). 6 mm leg fillet welds all round both columns are adopted ( mm, ≥ 3 mm [4.5.2(2)]). This is the usual nominal size for bearing splices and is confirmed below.

[p540] Design strength for S275 [EN 1993-1-8, 4.5.3.3]:  N/mm².

[p541] Horizontal shear via the web welds of the upper column,  mm:

[p543] Step 5 — Vertical tying resistance

[p544] Tying demand. The column splice must resist, in tension, the largest design vertical reaction applied to the column by any one storey [P358 structural-integrity rules; BS EN 1991-1-7 Annex A, vertical ties]:  kN. This is an accidental situation, so  for ultimate-strength components and  for plate yielding.

[p545] Bolt tension [Table 3.4]:  kN; for four bolts,  kN  kN ✓ (0.72).

[p546] Punching shear [Table 3.4]:  mm;  kN  kN per bolt ✓.

[p547] Plate bending — equivalent T-stub [EN 1993-1-8, 6.2.4, Table 6.2]. Each side of the web forms a T-stub with two bolts. The effective length is the supplied conservative value  mm (lower-column depth). The upper column’s base plate governs because its web is thinner:

[p550] Plate/bolt tying resistance  kN (Mode 2)  kN ✓ (0.84). The lower cap plate ( mm) gives 556.2 kN.

[p551] Weld tension (tying).  N/mm². The bolts flank the web, so conservatively only the web welds of the upper column are counted. Under transverse tension, the directional method [4.5.3.2] gives  kN  kN ✓ (0.88). With all-round welds (flanges + web, 1351 mm), the simplified method gives 1436.5 kN.

[p552] Conclusions

[p553] The splice is fully in compression ( kN), and load transfer is by full-contact bearing. The 32 mm of plate disperses the upper-flange load to the larger lower section.

[p554] The splice location (600 mm above floor, braced frame) is consistent with continuity of column stiffness without extra splice stiffness.

[p555] Horizontal shear (8 kN) is negligible against the bolt-group (376 kN) and weld resistances.

[p556] 6 mm fillet welds all round are adequate for bearing transfer, shear and tying.

[p557] Tying resistance is governed by plate bending with bolt failure (Mode 2): 549.5 kN ≥ 460 kN. The splice, with the selected 6 mm welds, is adequate.

[p559] C016 Logic Level Response

[p560] Double-sided beam-to-beam joint with partial-depth end plates: 406 × 178 × 74 UKB ( kN, 4 rows, 200 × 10 plate) and 533 × 210 × 92 UKB ( kN, 6 rows, 200 × 12 plate) on a 610 × 229 × 140 UKB; all S275; M20 8.8 bolts

[p561] Design basis. SCI P358 (Joints in Steel Construction: Simple Joints to Eurocode 3), partial-depth end plate procedure; BS EN 1993-1-8:2005 + UK NA; BS EN 1993-1-1 + UK NA; SCI P363 section data. Partial factors: ;  for bolts, welds and bearing [UK NA to BS EN 1993-1-8];  for net-section/block rupture of plates and webs [UK NA to BS EN 1993-1-1, NA.2.15, as adopted in P358]. ULS only; tying, serviceability and redesign are outside the task.

[p562] Assessment route (identified checks and sequence)

[p563] Common data.  N/mm² (all webs and plates ≤ 16 mm) and  N/mm² [BS EN 10025-2]. M20 8.8:  mm²,  N/mm²;  mm (supplied); shear plane through the thread. Bolt geometry: gauge  mm, pitch  mm, end distance  mm, edge distance  mm. Welds: 6 mm leg ( mm). Notch depth  mm on both beams.

[p564] Supporting beam 610 × 229 × 140 UKB:  mm,  mm. The bolts pass through both end plates and the supporting web, so the four upper rows are common to both connections.

[p565] Step 1 — Use of P358 resistance tables and compatibility

[p566] Table entry. P358 tabulates partial-depth end plate resistances for S275 supported beams with M20 8.8 bolts, by beam serial size, plate size/thickness and number of rows. The supported-beam-side resistance is the least of: web shear at the plate, welds, bolt group, and end plate shear/block tearing. The supporting-beam side is given as a minimum supporting-web thickness or resistance per row. The detail here (200 mm wide plates, 140 mm gauge) is the wider standard plate. For the smaller beam it was adopted for compatibility with the larger beam, instead of the recommended 150 × 10 plate (supplied note). The tabulated values are produced by the same check procedure, so the governing resistances are evaluated explicitly in Steps 2–5. The governing explicit values are the table-equivalent connection resistances: S: 393.7 kN (web shear at plate) ≥ 340 kN; L: 620.6 kN ≥ 550 kN.

[p567] Member compatibility:

[p568] Plate within the flat web below the notch: S,  mm  ✓; L,  mm  ✓.

[p569] The 200 mm plate is wider than the S beam flange (179.5 mm). The bolts at ±70 mm from the web lie within the flange width, which is why the S bottom flange is chamfered to clear the bolts (supplied).

[p570] Notches (50 mm deep) clear the supporting flange and root,  mm, and the notch lengths clear the supporting flange outstand,  mm, with the end plate in place ✓.

[p571] Applicability of tabulated supporting-web resistance. The tabulated supporting-web values are per connection. With through-bolts common to two connections, the supporting web carries both reactions at the shared rows. The tables therefore cannot be applied to each side independently, and the supporting web is checked explicitly for the combined action (Step 5).

[p572] Step 2 — Detailing and supported-beam welds

[p573] Supported-beam welds [P358 weld check; EN 1993-1-8, 4.5.3.3]. Two 6 mm fillet welds over the plate depth, effective length . Design strength  N/mm²:

[p575] Checks excluded, with reasons:

[p576] LTB of the notched beams: both supported beams are restrained against LTB (supplied).

[p577] Section class of the short notched lengths: full elastic resistance may be reached (supplied).

[p578] Structural-integrity tying and serviceability: outside the stated ULS scope.

[p579] Step 3 — Supported beams

[p580] Web in shear at the end plate [P358: ]:

[p582] Notched section — tee remaining below the 50 mm notch (bottom flange + web + root fillets). The design moment at the end of the notch uses each beam’s own clear notch length: .

[p583] Local stability of the notch [P358, one flange notched, S275]:  (206.4 / 266.6 mm) ✓. Both  ratios are ≤ 54.3 (S 43.5; L 52.8), so : 120 ≤ 412.8 and 110 ≤ 533.1 mm ✓. No further stability check is required.

[p584] Step 4 — Bolts and end plates

[p585] Bolt shear [EN 1993-1-8, Table 3.4]:  kN per shear plane.

[p586] Bearing on the end plate [Table 3.4]: . Then  for end rows and  for inner rows ().

[p587] End plate in shear — two plate sections, one per bolt line [P358 end-plate shear; EN 1993-1-8, 3.10.2]:

[p588] Gross (1.27 allowance for coexisting bending, P358): 

[p589] Net: 

[p590] Block tearing [Eq. (3.10)]: , with  and 

[p591] Step 5 — Supporting beam

[p592] Bolt bearing on the supporting web ( mm). At the four common rows each bolt carries both shares in the same direction:  kN. In the continuous web,  and  (pitch-governed):

[p594] The minimum web thickness for bearing is  mm.

[p595] Local shear of the supporting web, four-row region. Two vertical shear planes run along the bolt lines (140 mm apart). The region is bounded 90 mm above the top common row and 357 mm below it (supplied boundary distances), so  mm per plane. The demand is the S reaction plus the L share transferred at the common rows:  kN.

[p598] Utilisation  ✓. Even with the full combined reaction of 890 kN the utilisation is 0.48. If the 357 mm boundary is read from the bottom row instead, the region is longer and the margin larger. The check is therefore insensitive to the boundary interpretation.

[p599] Conclusions

[p600] Detailing complies with P358, including the 0.6 plate depth, 140 mm gauge and  mm for rotation capacity. The notch geometries satisfy the local-stability limits.

[p601] Each connection is governed by shear of the supported beam web at the end plate: S 393.7 kN ≥ 340 kN (0.86); L 620.6 kN ≥ 550 kN (0.89).

[p602] At the shared bolt rows, the supporting 610 × 229 × 140 UKB web carries the combined reactions in bearing (0.51) and local shear (0.38).

[p603] The specified fixed detail is adequate at ULS for both connections.

[p605] C046 Logic Level Response

[p606] Internal tension member: hot-finished SHS 100 × 100 × 6.3 (S355) welded all round (6 mm FW) to the flange of a 127 × 152 × 21 UKT (S355), whose web is bolted with 2 M20 8.8 bolts;  kN

[p607] Design basis. BS EN 1993-1-1:2005 + UK NA; BS EN 1993-1-8 + UK NA (bolts, welds, block tearing); BS EN 1993-1-10 + UK NA with PD 6695-1-10 (sub-grade); SCI P363 “Blue Book” for section data and tabulated resistances. Partial factors [UK NA]: ;  for net-section and block rupture [BS EN 1993-1-1 NA.2.15];  for bolts, welds and bearing [BS EN 1993-1-8 UK NA].

[p608] Assessment route (identified checks and sequence)

[p609] Step 1 — Actions, properties and detailing

[p610] Actions: ULS tension  kN; brittle-fracture combination  kN (supplied).

[p611] SHS 100 × 100 × 6.3, hot finished [P363; BS EN 10210]:  cm²,  mm; S355 →  N/mm²,  N/mm².

[p612] UKT 127 × 152 × 21 (cut from 305 × 127 × 42 UKB) [P363]: flange  mm, web  mm; S355 → ,  N/mm². The tee web is 120 mm wide at the bolts.

[p613] Bolts: M20 8.8,  mm²,  mm; two bolts side by side, , ,  mm.

[p614] Dimensional limits [EN 1993-1-8, Table 3.3]:  ✓;  ✓;  ✓. The connection is not exposed to weather, so the maximum-spacing limits for corrosion do not apply.

[p615] Step 2 — Member and tee resistance

[p616] SHS, gross section [EN 1993-1-1, 6.2.3(2)a]:  kN  ✓ (0.17).

[p617] SHS at the welded connection (supplied model: 2.5:1 spread through the tee flange, root radius ignored). Load from the two SHS walls perpendicular to the tee web reaches the web through the flange over an effective width:

[p620] Tee web in tension [EN 1993-1-1, 6.2.3]:

[p622]  kN  ✓ (0.60).

[p623] Block tearing of the tee web [EN 1993-1-8, 3.10.2(2), Eq. (3.9), concentric]:

[p624] Path A (central block): tension between the bolts,  mm²; shear from each bolt to the end,  mm².

[p625] Path B (two outer blocks): tension from each bolt to the edge,  mm²; same  mm².

[p627] Step 3 — Bolts

[p628] Shear (threads in the shear plane, single shear) [Table 3.4]:  kN.

[p629] Bearing on the 8 mm tee web [Table 3.4]:

[p633] Group [3.7(1)]:  for both bolts, so  kN  ✓ (0.91). Bearing on the gusset/supporting element is outside the supplied data.

[p634] Step 4 — Fillet weld, 6 mm leg ( mm)

[p635] Effective weld length. Consistent with the load-spread model of Step 2, the weld transfers the force within the effective widths of the two walls perpendicular to the tee web:  mm. The force per unit length is

[p637] applied perpendicular to the weld axis (transverse), along the SHS axis.

[p638] Simplified method [EN 1993-1-8, 4.5.3.3]:

[p641] Directional method [4.5.3.2]. For a transverse load on a fillet weld in a T-joint,  and :

[p643] Also  requires  N/mm, which does not govern.

[p645] Results by method: the simplified method gives a marginal shortfall (1.01). The directional method, which credits the transverse loading, gives 0.82, so the specified 6 mm weld is adequate.

[p646] Step 5 — SHS sub-grade (brittle fracture)

[p647] Reference temperature [EN 1993-1-10, 2.3.2; UK NA; PD 6695-1-10, 2.2]:

[p648] Internal steelwork →  °C.

[p649]  (no radiation loss) and  (reference strain rate), both supplied;  (hot finished).

[p650] The detail is an SHS welded all round across its end → “welded across ends”,  °C.

[p652] Stress level at the detail.  N/mm². At the welded connection the force is concentrated on , so  N/mm² . Conservatively, the  column is used. (The gross-section stress is only .)

[p653] Limiting thickness [EN 1993-1-10, Table 2.1, S355, interpolated at −25 °C]:

[p654] The toughness requirement is met at JR level even at the reference stress. Hot-finished S355 hollow sections to BS EN 10210-1 are produced from sub-grade J0H upwards (no JRH sub-grade exists for S355), so S355J0H is the appropriate minimum sub-grade. The commonly supplied S355J2H is also acceptable. A separate tee sub-grade selection is outside the task.

[p655] Step 6 — Comparison with Blue Book (P363) resistances

[p656] Conclusions

[p657] The SHS member and the tee web (including both block-tearing paths) are adequate. The bolt group is governed by bearing on the tee web with the reduced end/edge distances (0.91).

[p658] The 6 mm fillet weld passes by the directional method (0.82), which is the basis of the Blue Book transverse value. By the simplified method alone it is about 1% short. The weld is acceptable when verified by the directional method; if only the simplified method is to be used, an 8 mm leg would be required.

[p659] S355J0H, the minimum available hot-finished sub-grade, satisfies the brittle-fracture requirements for internal use.

[p660] The tension member and tee connection are adequate, provided the weld is accepted on the directional-method (Blue Book transverse) resistance.

[p662] C066 Logic Level Response

[p663] Hybrid welded plate girder (flanges 400 × 20 S460, web 1460 × 12 S355, h = 1500 mm), simply supported over 8 m, factored UDL 326 kN/m; non-rigid end posts, no intermediate or longitudinal stiffeners

[p664] Design basis. BS EN 1993-1-1:2005 and BS EN 1993-1-5:2006 with UK National Annexes; product standards BS EN 10025-3/-4 (S460) and -2 (S355).  [UK NA];  [UK NA to BS EN 1993-1-5].  GPa,  GPa.

[p665] Assessment route (identified checks and sequence)

[p666] Step 1 — Actions, strengths and classification

[p668] Strengths [BS EN 10025; UK NA NA.2.4]: flanges S460,  mm () →  N/mm²; web S355,  mm →  N/mm².

[p669] Hybrid limit [EN 1993-1-5, 2.4(1), Note: ]:  ✓. Web stresses are therefore limited to , and  is used to determine the web’s effective area.

[p670] Classification [EN 1993-1-1, Table 5.2]:

[p671] Flange outstand: ; ;  → Class 3.

[p672] Web in bending: ;  → Class 4.

[p673] The section is Class 4, so effective properties are required.

[p674] Step 2 — Effective section

[p675] Flange shear lag [EN 1993-1-5, 3.2.1, Table 3.1]. Half-width outstand  mm;  mm (simply supported). Since  mm, shear lag must be considered:

[p677] Flange stress distribution [Fig. 3.3]: . The flange stress is practically uniform across the width.

[p678] Flange local plate buckling [EN 1993-1-5, 4.4, Table 4.2; outstand, uniform compression, ]:

[p680] Combined effect [EN 1993-1-5, 3.3(1), elastic–plastic shear lag at ULS]:  mm². The compression flange is fully effective.

[p681] Web effective width [EN 1993-1-5, 4.4, Table 4.1]. The gross web with effective flanges gives  and . Following the hybrid rule, :

[p683]  mm, so  mm. This splits into  mm (next to the compression flange) and  mm (next to the gross neutral axis). The ineffective zone is 177.0 mm, located 221.2–398.2 mm below the top of the web.

[p684] Effective section properties:

[p685]  mm²

[p686] Elastic neutral axis 778.4 mm below the top fibre, i.e. shifted 28.4 mm towards the tension flange

[p687]  cm⁴

[p688]  cm³,  cm³

[p689] Step 3 — Hybrid stress distribution and moment resistance

[p690] Elastic distribution, first trial. With the top fibre at  N/mm², the web stress at the top of the web is  N/mm²  N/mm². This is not permitted for a hybrid section [EN 1993-1-5, 2.4(1)a], so the web stresses must be capped at , which raises the flange contribution.

[p691] Equilibrium stress-block iteration. The strain is linear with the top-fibre strain  (the compression-flange limit; the effective section is Class 4). Flange stresses are elastic (); web stresses are  in tension and compression. The ineffective web zone is excluded. The neutral-axis depth  is iterated until :

[p692] At convergence:

[p693] The compression web is yielded at 355 N/mm² from the top of the web down to 150.8 mm below the top fibre, and is elastic below that (the ineffective zone excluded).

[p694] The tension flange reaches 405.3 N/mm² , so the compression flange governs.

[p696] This is slightly below the purely elastic value  kNm, because the web stresses are capped.

[p698] Step 4 — Lateral–torsional buckling

[p699] Model. Fork supports at the end posts (),  m, no intermediate lateral restraint. Non-destabilizing load application, so the load-height term is zero (). UDL:  [NCCI SN003, Table 3.2].

[p702] Slenderness [6.3.2.2, Eq. (6.56), with  replaced by the hybrid effective-section resistance  kNm]:

[p704] Curve. Welded I-section with . The UK NA does not permit the 6.3.2.3 method for welded sections with , so the general case 6.3.2.2 is used with curve d: ,  [Tables 6.4, 6.3].

[p707] Step 5 — Shear buckling, interaction and flange-induced buckling

[p708] Need for a shear-buckling check [EN 1993-1-5, 5.1(2)]: , so the check is required.

[p709] Web contribution [EN 1993-1-5, 5.2, 5.3]. Unstiffened web (transverse stiffeners at the supports only):

[p711] For a non-rigid end post with  [Table 5.1]: .

[p713] Flange contribution [5.4]. At the support, . With the panel length  mm:

[p717] M–V interaction [EN 1993-1-5, 7.1(1)]: . However, the flanges alone resist  kNm, which exceeds  at every section ( kNm). With , the interaction criterion does not reduce the resistance.

[p718] Flange-induced buckling [EN 1993-1-5, 8(1), Eq. (8.1);  because only the elastic moment resistance is utilised (Class 4)]:

[p720] Conclusions

[p721] Shear lag in the 400 mm flanges is negligible at ULS (), and the flanges are fully effective (). The slender web loses 177 mm in the compression zone.

[p722] Capping the web stress at  N/mm² and iterating the neutral axis to  mm gives  kNm.

[p723] Unrestrained over 8 m, the girder is governed by LTB:  kNm, ,  kNm. The utilisation is 0.91.

[p724] Shear buckling with non-rigid end posts gives  kN ≥ 1304 kN, and the flange-induced buckling criterion is satisfied.

[p725] The hybrid girder is adequate for the given actions.

[p727] C107 Logic Level Response

[p728] Staircase support beam: cold-formed stainless channel 200 × 75 × 5 mm, grade 1.4401, simply supported over 4.2 m; stair load on A–C (1.5 m, top flange restrained), C–B (2.7 m) unrestrained

[p729] Design basis. EN 1993-1-4:2006 (with EN 1993-1-1, -1-3, -1-5 where referenced), DMSSS 3rd edition and EN 1990. EN recommended values are used for national choices (no National Annex specified): ,  [EN 1990, Eq. (6.10), Table A1.2(B)];  [EN 1993-1-4, 5.1(2)].

[p730] Assessment route (identified checks and sequence)

[p731] Step 1 — Actions and structural analysis

[p732] Characteristic line loads. The stair load acts on A–C with the supplied loading width of 2.2 m:  kN/m and  kN/m. Self-weight is 0.13 kN/m over the full span (action calculation).

[p733] ULS line loads [EN 1990, Eq. (6.10)]:

[p735] Reactions (A at , C at  m, B at  m):

[p737] Shear and bending.  kN. Zero shear occurs at  m, within A–C:

[p739] In C–B,  falls almost linearly from 12.05 kNm at C to 0 at B; the self-weight curvature is negligible.

[p740] Step 2 — Material, section properties and classification

[p741] Material 1.4401, cold-rolled strip ( mm) [EN 1993-1-4, Table 2.1]:  N/mm²,  N/mm²;  N/mm²,  N/mm² [2.1.3];  (Ramberg–Osgood exponent for the longitudinal direction) [Annex C].

[p742] Section (stated assumption: internal bend radius  mm). Since  and  mm, rounded corners may be neglected and properties are calculated on the centreline with sharp corners [EN 1993-1-3, 5.1(3); DMSSS]. Centreline dimensions:  mm,  mm.

[p743] (; the shear centre lies 25.0 mm outside the web centreline.)

[p744] Classification [EN 1993-1-4, Table 5.2]: .

[p745] Compression flange (outstand, cold formed):  mm,  → Class 4.

[p746] Web (bending):  mm,  → Class 1.

[p747] Effective compression flange [EN 1993-1-4, 5.2.3, Eq. (5.2); ]:

[p749]  mm, so a 3.8 mm × 5 mm strip at the flange tip is ineffective. Effective section: neutral axis shifts 1.1 mm towards the tension flange;  cm⁴,  cm³.

[p750] Shear lag [EN 1993-1-5, 3.1(1)]:  mm  mm → negligible.

[p751] Flange curling [EN 1993-1-3, 5.4, Eq. (5.3a)], with  N/mm²:

[p753] Negligible.

[p754] Step 3 — Cross-section resistance

[p755] Bending (Class 4) [EN 1993-1-4, 5.3; EN 1993-1-1, 6.2.5(2), Eq. (6.15)]:

[p757] Shear: , so no shear-buckling check is needed [EN 1993-1-4, 5.6; ].  mm²:

[p759] Since , there is no M–V interaction.

[p760] Step 4 — Lateral–torsional buckling of segment C–B

[p761] Model (supplied idealisation). C (end of the stair restraint) is simply supported laterally, and B approaches full fixity; conservatively ,  m. The moment is linear from  kNm to 0 at B (), so  [NCCI SN003, Table 3.1, ]. Only self-weight acts in C–B, so the load-height effect is negligible.

[p763] Reduction [EN 1993-1-4, 5.4.3; cold-formed sections: , ]:

[p767] Segment A–C is laterally restrained by the stair and is covered by the cross-section check.

[p768] Step 5 — Deflection (SLS)

[p769] SLS actions (characteristic combination [EN 1990, 6.14b]):  kN/m on A–C. The full-span self-weight uses the more precise 0.128 kN/m (supplied).

[p770] SLS moment:  kN,  kNm at  m.

[p771] Flange stresses (supplied conservative preset: equal tension and compression flange stress). At SLS, , so  and the gross section applies:

[p773] Secant moduli [EN 1993-1-4, Annex C; DMSSS]:

[p776] Deflection components ( Nmm²):

[p777] Partial UDL 11.0 kN/m on A–C, by double integration of : maximum 6.38 mm at  m.

[p778] Self-weight:  mm at mid-span ( m).

[p779] Combination (approximation stated). The component maxima occur at different positions (1.85 m and 2.1 m). The total is therefore approximated conservatively by adding the maxima:  mm. Superposing the two curves directly gives 6.63 mm at 1.86 m, which confirms the approximation is slightly conservative.

[p781] Conclusions

[p782] The partially loaded span gives  kNm in the restrained part A–C and  kNm at the start of the unrestrained segment.

[p783] The channel is Class 4 (flange ), with only a small effective-width loss (). Shear lag and flange curling are negligible.

[p784] LTB of the 2.7 m unrestrained segment governs (0.68). The cross-section (0.60), shear (0.14) and deflection (6.6 mm ≤ 16.8 mm) are satisfied.

[p785] The 200 × 75 × 5 cold-formed 1.4401 channel is adequate. This rests on the stated assumption of a 5 mm internal bend radius ().

[p787] C097 Logic Level Response

[p788] Unprotected stainless RHS 100 × 50 × 6 (grade 1.4401) column, L = 2.7 m, loaded at 90 mm outside the narrow face — ambient verification and 30-minute standard fire (R30)

[p789] Design basis. EN 1993-1-4:2006 (ambient), EN 1993-1-2:2005 incl. Annex C (stainless steel in fire), EN 1991-1-2 (thermal actions), EN 1990, DMSSS 3rd ed. EN recommended values are used (no National Annex specified):  [EN 1993-1-4, 5.1(2)];  [EN 1993-1-2, 2.3(1)]; , .

[p790] Assessment route (identified checks and sequence)

[p791] Step 1 — Actions and eccentricity

[p792] Centroidal eccentricity. The load point is 90 mm outside the narrow face, in the depth ( mm) direction:

[p794] Ambient ULS [EN 1990, Eq. (6.10)]:  kN;  kNm.

[p795] Fire situation [EN 1990, Eq. (6.11b), preset ]:  kN;  kNm.

[p796] Moment distribution. Base pinned, top restrained against translation (supplied model). The eccentric load gives a first-order end moment at the top that falls linearly to zero at the base, so .

[p797] Step 2 — Ambient verification

[p798] Material 1.4401, cold-rolled strip ( mm) [EN 1993-1-4, Table 2.1]:  N/mm²,  N/mm²;  N/mm².

[p799] Section (cold-formed RHS; corner radii taken as  mm and  mm, an adopted geometry), integrated exactly:

[p801]  cm⁴,  cm⁴,  cm³.

[p802] Classification [EN 1993-1-4, Table 5.2]: . Web  and flange , both  (internal, compression) → Class 1. Hence .

[p803] Flexural buckling,  m about both axes. Hollow section: ,  [EN 1993-1-4, 5.4.2, Table 5.3]:

[p804] Interaction [EN 1993-1-4, 5.5; DMSSS], with the preset  (no LTB for a closed RHS):

[p806] The cross-section check gives 0.31 ✓.

[p807] Step 3 — Steel temperature at 30 minutes

[p808] Section factor [EN 1993-1-2, 4.2.5.1, Table 4.2; hollow section heated all round]: outer perimeter  mm, so  m⁻¹. For a convex closed section, .

[p809] Heat transfer (declared inputs):

[p810] Uniform steel temperature, initial 20 °C; standard curve  [EN 1991-1-2, Eq. (3.4)].

[p811]  with  W/m²K, , ,  W/m²K⁴ [EN 1991-1-2, 3.1].

[p812]  kg/m³ (supplied). Stainless specific heat [EN 1993-1-2, Annex C, C.3]:  J/kgK.

[p814] Numerical scheme (traceability). Explicit forward integration,  s (900 steps). ,  and  are evaluated at the start of each step. Temperatures are carried unrounded and reported to 0.1 °C.

[p815] Steel temperature at R30:  °C. Different integration choices (e.g. end-of-step or mid-step gas temperature) shift this by about ±2 °C; the low emissivity of stainless steel keeps  about 40 °C below the gas temperature.

[p816] Step 4 — Elevated-temperature properties at 801.6 °C

[p817] Grade 1.4401/1.4404 [EN 1993-1-2, Annex C, Table C.1], linear interpolation between 800 °C and 900 °C:

[p818] Strengths and stiffness at 801.6 °C:

[p819]  N/mm²

[p820]  N/mm²

[p821]  N/mm²

[p822] Strength at 2% total strain [Annex C, Table C.2 form , with ]:  N/mm².

[p823] Adopted design strength. The member is a buckling member. The 0.2% proof strength  is adopted for both terms (conservative). The less conservative  basis is reported for comparison.

[p824] Step 5 — Fire resistance (R30)

[p825] Buckling in fire [EN 1993-1-2, 4.2.3.2]: , and :

[p827] Moment resistance:  kNm.

[p828] Interaction, Class 1 [EN 1993-1-2, 4.2.3.5, Eq. (4.21a); RHS not susceptible to LTB]. The moment distribution is consistent with the support model: linear, , so  [Figure 4.2].

[p832] With the  basis the result would be 0.57.

[p833] Conclusions

[p834] The 90 mm offset from the narrow face gives a 140 mm eccentricity to the centroid, and hence major-axis end moments of 2.60 kNm (ambient) and 1.82 kNm (fire). The moment is linear to zero at the pinned base.

[p835] At ambient temperature the Class 1 RHS is adequate (0.48), governed by minor-axis buckling combined with the eccentric moment.

[p836] The unprotected section ( m⁻¹) reaches 801.6 °C after 30 minutes of ISO 834 exposure (explicit 2 s integration, ,  W/m²K). At that temperature only 39.7% of the 0.2% proof strength and 62.7% of the stiffness remain.

[p837] The column achieves R30 unprotected (utilisation 0.65 on the conservative 0.2% proof-strength basis). The result depends on the adopted corner geometry and the interpolated Table C.1 factors noted above.

[p839] C055 Logic Level Response

[p840] Fully welded hollow-section roof truss, span 14 m, pitch 15°, trusses at 6 m centres — member design (S355 hot-finished SHS) and deflection

[p841] Design basis. BS EN 1993-1-1:2005 + UK NA; BS EN 1990 + UK NA; BS EN 1991-1-1 + UK NA (imposed roof load); SCI P363 / BS EN 10210-2 (hollow-section geometry).  [UK NA].  N/mm².

[p842] Assessment route (identified checks and sequence)

[p843] Step 1 — Actions and truss analysis

[p844] Geometry. Joint coordinates are derived from the supplied angles, which avoids accumulating the rounded labels. Origin at A; four 3500 mm top panels.

[p845] Top chord: ; B (3500, 937.8), D (7000, 1875.6), G (10 500, 937.8).

[p846] Diagonal CD at 30° to the bottom chord:  mm, so C (3751.3, 0) and E (10 248.7, 0).

[p847] This reproduces the labels AC = EH = 3751 mm and CE = 6497 mm (labelled 6498).

[p848] Characteristic loads per m² on plan. Roof construction  (acts on the slope) plus services 0.15 gives  kN/m². Imposed load for roof category H, slope < 30°:  kN/m² on plan [BS EN 1991-1-1, 6.3.4 + UK NA, Table NA.7]. Tributary area per internal node:  m². Truss self-weight is not specified and is neglected.

[p849] ULS combination [BS EN 1990, Eqs. (6.10a)/(6.10b) + UK NA Table NA.A1.2(B): , , , ]:

[p850] 6.10a:  kN/m²

[p851] 6.10b:  kN/m² → governs

[p853] Member forces — joint-equilibrium solution of the pin-jointed model (tension +). At joint A, for example: , so  and .

[p854] Step 2 — Material and top chords

[p855] Steel. Hot-finished SHS to BS EN 10210, S355 (S355J2H);  mm →  N/mm² [EN 1993-1-1, Table 3.1]; , . Hot-finished hollow section in S355 → buckling curve a,  [Table 6.2].

[p856] Top chord: SHS 100 × 100 × 5.0 (properties calculated with , ):  cm²,  cm.

[p857] Classification:  → Class 1 in compression [Table 5.2].

[p858] Buckling length (supplied model):  mm, in- and out-of-plane (restraint at the end joints).

[p861] Step 3 — Bottom chord

[p862] SHS 80 × 80 × 4.0:  cm².

[p864] The chord is continuous and fully welded, so there are no bolt holes and the net section equals the gross section.

[p865] Step 4 — Internal members

[p866] SHS 50 × 50 × 3.2 throughout:  cm²,  cm;  → Class 1.

[p867] BC, EG — compression,  mm:

[p869] CD, DE — tension:  kN  kN ✓ (0.39).

[p870] These members are much stronger than needed. The 50 mm size is kept as a practical minimum for the welded K/N joints with the 80 and 100 mm chords; joint design itself is outside the task.

[p871] Step 5 — Serviceability

[p872] SLS loads (characteristic combination [EN 1990, 6.14b]):  kN per internal node, and 16.03 kN at A and H.

[p873] Reproducible analysis. Linear-elastic pin-jointed stiffness analysis with the selected areas. Check at the apex by virtual work: , with  the member forces from a unit load at D. Under an apex load the internal members carry no force, because the chords are collinear at B, C, E and G.

[p874] Nodal vertical deflections from the stiffness analysis: B and G 29.0 mm, C and E 29.6 mm (maximum), D 28.65 mm.

[p876] Conclusions

[p877] With  kN (UK NA Eq. 6.10b governing), the end top-chord panels carry 250.3 kN compression and the end bottom-chord panels 241.8 kN tension.

[p878] The selected hot-finished S355 SHS members satisfy all ULS checks, with the top-chord buckling resistance governing (0.73). All sections are Class 1.

[p879] The maximum SLS deflection, 29.6 mm at C/E, is within span/300.

[p880] The truss member design is adequate. Detailed joint design and whole-building stability are outside the task; the joints must still be checked separately to EN 1993-1-8 Section 7.

[p882] C008 Logic Level Response

[p883] ULS verification of a 305 × 305 × 97 UKC beam (S355), 9.0 m between moment-resisting end connections, point loads at B and C applied through the bottom flange (no LTB restraint)

[p884] Design basis. BS EN 1993-1-1:2005 + UK NA; SCI P363 (Blue Book) for section data and the tabulated design approach; LTBeam outputs supplied.  [UK NA, NA.2.15].

[p885] Assessment route (identified checks and sequence)

[p886] Step 1 — Actions and unrestrained length

[p887] From the supplied ULS design-action diagram (UDL 5.6 kN/m,  kN,  kN):

[p888] Moments:  kNm and  kNm (hogging);  kNm and  kNm (sagging).

[p889] Shears:  kN,  kN.

[p890] Governing actions:  kNm (hogging at A);  kN (at A). At A,  and  coexist.

[p891] Unrestrained length. The loads at B and C are applied through the bottom flange and give no lateral or torsional restraint. Lateral displacement and twist are restrained only at the ends A and D, so  m (the LTBeam model: fork conditions, lateral bending and warping free).

[p892] Step 2 — Properties and classification

[p893] 305 × 305 × 97 UKC [SCI P363]: , , , , ,  mm;  cm²,  cm⁴,  cm³,  cm³,  cm⁴,  dm⁶.

[p894] Material. S355,  mm →  N/mm² [BS EN 10025-2, Table 7]; .

[p895] Classification [Table 5.2]:

[p896] Flange:  mm; , which exceeds  but not  → Class 3.

[p897] Web (bending):  → Class 1.

[p898] Section Class 3 → elastic resistance,  [6.2.5(2), 6.3.2.1(3)].

[p899] Resistance factors: .

[p900] Step 3 — Cross-section resistance

[p901] Shear buckling [6.2.6(6)]:  () → not applicable.

[p902] Shear [6.2.6(3)]:  mm²  mm².

[p904] Bending [6.2.5]:  kNm  kNm ✓ (0.64).

[p905] Influence of shear on bending [6.2.8(2)]: , so no reduction is needed.

[p906] Step 4 — Lateral–torsional buckling (direct calculation)

[p907] Moment-distribution factor from the supplied LTBeam elastic critical moments (actual distribution 607.7 kNm; uniform bending 460.5 kNm):

[p909] Slenderness [6.3.2.2(1)]: .

[p910] Reduction factor [6.3.2.3 with UK NA NA.2.17]. Rolled I/H section with  → curve b, ; , .

[p912] Modification factor [6.3.2.3(2); UK NA NA.2.18: ]:

[p916] Step 5 — Blue Book (P363) approach and comparison

[p917] Shear and bending. The P363 resistance basis gives  kN. For S355 the section is Class 3, so  kNm. These are identical to Step 3.

[p918] Buckling resistance. P363 tabulates  against the unrestrained length and , on the same basis: 6.3.2.3 + UK NA with  (), fork supports and load at the shear centre. Its  comes from the standard formula with . For  m:

[p920] This agrees with the LTBeam value of 460.5 kNm.

[p921] All entries exceed  kNm. Even the conservative  column gives 0.96. The tabulated route agrees with the direct calculation to within about 1% when  is interpolated.

[p922] Transverse-force provisions. The 240 kN and 120 kN loads are applied to the bottom flange. They put the web locally in transverse tension and bend the loaded flange locally. EN 1993-1-5 Section 6 (patch loading on a web in compression) is therefore not the governing mechanism. The local flange and web-in-tension checks at B and C would be needed for detailing, but they are not developed here, as instructed. Vertical deflection and full-frame eigenvalue analysis are likewise outside the scope.

[p923] Conclusions

[p924] In S355 the 305 × 305 × 97 UKC is Class 3 because of its flanges, so elastic resistances apply.

[p925] Shear (0.31) does not reduce the moment resistance. Cross-section bending is satisfied (0.64).

[p926] LTB over the 9 m unrestrained length governs:  kNm against  kNm (0.80), using  from the supplied LTBeam results.

[p927] The beam is adequate at ULS. The Blue Book approach confirms this, including the most conservative table column.

[p929] C006 Logic Level Response

[p930] ULS verification of a 457 × 191 × 67 UKB beam (S275), 9.0 m between moment-resisting end connections, point loads at B and C applied through the bottom flange (no LTB restraint)

[p931] Design basis. BS EN 1990 + UK NA (combinations); BS EN 1993-1-1:2005 + UK NA; SCI P363 (Blue Book); LTBeam outputs supplied.  [UK NA, NA.2.15].

[p932] Assessment route (identified checks and sequence)

[p933] Step 1 — ULS actions

[p934] Characteristic actions. Self-weight UDL  kN/m. Permanent point loads  kN (B) and  kN (C); variable point loads  kN (B) and  kN (C). The variable loads are not storage loads, so  [UK NA to BS EN 1990, Table NA.A1.1]. They are not independent of each other, so they act together as the single leading variable action.

[p935] Combinations [BS EN 1990, Eqs. (6.10a), (6.10b); UK NA Table NA.A1.2(B): , , ]:

[p936] Equation 6.10b governs: UDL ≈ 3.7 kN/m,  ≈ 140 kN,  ≈ 70 kN. This matches the supplied upstream design-action diagram, which is used for the verification:

[p937] Moments:  kNm,  kNm (hogging);  kNm,  kNm (sagging).

[p938] Shears:  kN,  kN.

[p939] Governing:  kNm and  kN, coexisting at A.

[p940] Step 2 — Unrestrained length, properties and classification

[p941] Unrestrained length  m. The bottom-flange loads give no restraint; the ends restrain lateral displacement and twist (fork supports in the LTBeam model).

[p942] 457 × 191 × 67 UKB [SCI P363]: , , , , ,  mm;  cm²,  cm⁴,  cm³,  cm⁴,  dm⁶.

[p943] Material. S275,  mm →  N/mm² [BS EN 10025-2]; .

[p944] Classification [Table 5.2]:

[p945] Flange:  → Class 1.

[p946] Web:  → Class 1.

[p947] Section Class 1, . Resistance factors: .

[p948] Step 3 — Cross-section resistance

[p949] Shear buckling [6.2.6(6)]:  → not applicable.

[p950] Shear:  mm²  mm².

[p952] Bending:  kNm  kNm ✓ (0.64).

[p953] M–V interaction [6.2.8(2)]: , so no reduction is needed.

[p954] Step 4 — Lateral–torsional buckling (direct calculation)

[p957] Rolled I,  () → curve c, ; ,  [6.3.2.3; UK NA NA.2.17]:

[p962] Step 5 — Blue Book (P363) approach and comparison

[p963] Resistances on the P363 basis:  kN and  kNm (Class 1), identical to Step 3.

[p964] For , the P363 basis uses fork supports, the standard  formula and 6.3.2.3 with :

[p966] This agrees with LTBeam (134.2 kNm). With  m and :

[p967] The conservative  column gives a utilisation of 260/276.0 = 0.94 ✓. The interpolated value agrees with the direct calculation to within 0.5%.

[p968] Transverse-force provisions. The 140 kN and 70 kN loads hang from the bottom flange, so the web is locally in transverse tension. The EN 1993-1-5 Section 6 patch-loading check (web in compression) is not the relevant mechanism. Local flange bending and the web in transverse tension would need to be checked for detailing, but they are not developed here, as instructed. Deflection and frame analysis are outside the scope.

[p969] Conclusions

[p970] The supplied design loads correspond to Eq. (6.10b) of the UK NA, with the coupled variable point loads treated as one leading action.

[p971] The Class 1 457 × 191 × 67 UKB satisfies shear (0.21) and bending (0.64) without M–V interaction.

[p972] LTB over the 9 m unrestrained length governs. The hogging end moments give a favourable moment distribution (), and  kNm  kNm (0.89).

[p973] The beam is adequate at ULS. The Blue Book procedure confirms this.

[p975] C080 Logic Level Response

[p976] Inner column E-3, base level: HEB 340 (S355), L = 4.335 m,  kN, heated on four sides — R90 verification (unprotected) and design of hollow gypsum-board protection

[p977] Design basis. EN 1993-1-2:2005 (structural fire design), EN 1991-1-2:2002 (ISO 834 curve and heat transfer), EN 1993-1-1:2005 and EN 1990. EN recommended values are used (no National Annex specified):  [EN 1993-1-2, 2.3]. Material basis (supplied):  N/mm²,  N/mm².

[p978] Assessment route (identified checks and sequence)

[p979] Step 1 — Fire action and member properties

[p980] Fire design load [EN 1993-1-2, 2.4.2(3), preset ]:  kN.

[p981] Buckling length in fire [EN 1993-1-2, 4.2.3.2(4)/Fig. 4.1]. Braced frame, fixed column supports, base storey continuous with the column above, and each storey a separate fire compartment. The column is therefore taken as fixed at both ends in fire:

[p983] HEB 340 [section tables]: , , , ,  mm;  cm²,  cm,  cm.

[p984] Classification in fire [EN 1993-1-2, 4.2.2]: .

[p985] Flange:  → Class 1.

[p986] Web (compression):  → Class 1.

[p987] Class 1 in fire.

[p988] Ambient slenderness: ; ;  (governs).

[p989] Step 2 — Critical temperature

[p990] The column is a buckling member, so the EN 1993-1-2 4.2.4 closed-form expression (-based) does not apply.  is found where  [EN 1993-1-2, 4.2.3.2, Eqs. (4.5), (4.6)]:

[p992] Reduction factors are interpolated linearly in Table 3.1 between the bracketing temperatures:  = 0.78 at 500 °C, 0.47 at 600 °C, 0.23 at 700 °C;  = 0.60, 0.31, 0.13. At each step the required  is converted back to a temperature with the same interpolation:

[p993]  °C (, ; check:  kN). The degree of utilisation at time zero is .

[p994] Step 3 — Unprotected column: three domains

[p995] Temperature domain. The supplied Elefir-EN analysis gives  °C, far above  °C → fails.

[p996] Resistance domain at 999.7 °C: , , so , , :

[p998] Time domain. The supplied Elefir result is 20.3 min to reach the original 598.5 °C comparison temperature. The present  °C is reached at 20.6 min (own integration, Step 4). Either way  min  90 min → fails.

[p999] The unprotected HEB 340 provides only about R20. Fire protection is required for R90.

[p1000] Step 4 — Own thermal integration (consistency check)

[p1001] These calculations are independent of the supplied Elefir responses and use the declared settings:

[p1002] Uniform steel temperature, initial 20 °C; ISO 834 gas temperature [EN 1991-1-2, Eq. (3.4)].

[p1003]  W/m²K, , ,  [EN 1991-1-2, 3.1].

[p1004]  from EN 1993-1-2, 3.4.1.2;  kg/m³.

[p1005] Explicit forward steps  s, with the gas temperature sampled at the start of each step.

[p1006] Section factor [EN 1993-1-2, 4.2.5.1, Eq. (4.26a)]: perimeter  mm, so  m⁻¹. The box value is  m⁻¹.

[p1008] Increment per step:  [Eq. (4.25)].

[p1009] The independent integration reproduces the supplied external responses, which confirms the section factor, shadow factor and thermal parameters.

[p1010] Step 5 — Hollow gypsum-board encasement

[p1011] Protected section factor (hollow encasement, four sides) [EN 1993-1-2, Table 4.3]:  m⁻¹. Board properties (supplied):  W/mK,  J/kgK,  kg/m³. Target:  °C.

[p1012] Initial thickness, thermal method (nomogram for light protection, ). The nomogram relates time, steel temperature and the modified section factor . Its equivalent was obtained by integrating Eq. (4.27) with . Reaching 603.6 °C at 90 min requires  W/m³K, so

[p1014] Heat-storage correction [Eq. (4.27): the heating term is divided by ]. Preset steel values for the correction:  J/kgK,  kg/m³. Iterate  with

[p1016] Accounting for protection heat storage reduces the required thickness by 9.2%, to 14.06 mm.

[p1017] Nominal selection: single-layer 15 mm gypsum board (≥ 14.06 mm). A 12.5 mm board is inadequate (see check below).

[p1018] Check of the selected protection — protected-member integration [Eq. (4.27)] with the declared settings (0.5 s steps, start-of-step gas temperature,  temperature-dependent,  kg/m³). The term  is included;  is not negative while .

[p1019] Conclusions

[p1020] Fire load:  kN. The buckling length in fire is  m, and the section is Class 1 in fire.

[p1021] By iteration, the critical temperature is 603.6 °C (compared with the original 598.5 °C reference). Both reduction factors are interpolated consistently from Table 3.1.

[p1022] Unprotected, the column fails R90 in all three domains: 999.7 °C ≫ 603.6 °C;  kN ≪ 2161.9 kN;  min ≪ 90 min. The own 0.5 s integration reproduces the supplied Elefir values exactly.

[p1023] Hollow gypsum encasement: the nomogram-equivalent thickness of 15.5 mm reduces to 14.06 mm with the heat-storage correction (). A 15 mm board is selected, giving 574.9 °C at 90 min ≤ 603.6 °C. The protected column achieves R90.

[p1025] C003 Logic Level Response

[p1026] Forces on the end-bay roof bracing of a 9 m × 5 m × 15 m portal-frame building: stabilisation of six 356 × 171 × 51 UKB roof beams plus gable wind

[p1027] Design basis. BS EN 1993-1-1:2005 + UK NA, 5.3.3 (imperfections for the analysis of bracing systems); SCI P363 section data. Gable wind design pressure 0.8 kN/m² (supplied design value).

[p1028] Assessment route (identified checks and sequence)

[p1029] Step 1 — Equivalent bow imperfection of the bracing

[p1030] The roof bracing spans the building width,  m, and restrains  equally loaded roof beams [EN 1993-1-1, 5.3.3(1)]:

[p1033] Step 2 — Compression-flange forces

[p1034] 356 × 171 × 51 UKB [P363]: overall depth  mm. All six beams carry the coexisting design moment  kNm (supplied assumption). The flange force to be restrained is [5.3.3(4), Eq. (5.14)]:

[p1037] Step 3 — Equivalent stabilising line load and gable wind

[p1038] Stabilising load [5.3.3(2), Eq. (5.13)]:

[p1040] First pass, with  (first-order deflection not yet known):

[p1042] Gable wind to the roof bracing (supplied tributary model: the roof bracing takes half the gable wind over the 5 m wall height):

[p1044] Initial combined line load:  kN/m. The supplied analysis used 7.92 kN/m. The 0.6% difference comes from rounding in the supplied value. The bracing is linear, so using the supplied displacements directly changes  by less than 0.02%.

[p1045] Step 4 — Flexibility iteration

[p1046]  is the in-plane deflection of the bracing under  plus the external (wind) load from first-order analysis [5.3.3(2)]. The supplied bracing-analysis responses are used:

[p1047] The second update changes  by only 0.11%, and the displacement increment (0.016 mm) is negligible compared with  mm. The iteration has converged. The bracing is stiff enough that its flexibility amplifies the imperfection load by only about 3%.

[p1048] Final results

[p1049] At the marked 1.5 m restraint spacing, the nodal forces on the bracing are  kN (stabilising) and  kN (wind).

[p1050] Conclusions

[p1051] For six restrained beams , so the bracing bow imperfection is  mm over the 9 m span.

[p1052] Each 356 × 171 × 51 UKB contributes a compression-flange force of  kN, a total of 4394.4 kN to be restrained.

[p1053] Including the bracing’s own deflection ( mm from the supplied analysis, converged), the final equivalent stabilising action is 6.15 kN/m (resultant 55.3 kN). Combined with the 2.00 kN/m gable wind, the bracing must be designed for 8.15 kN/m (resultant 73.3 kN).

[p1054] Sizing and resistance verification of the CHS 114.3 × 5.0 bracing members are outside the task.

[p1056] C090 Logic Level Response

[p1057] First-storey beam-column HEB 320 (S355), L = 4.335 m,  kN,  kNm (base) / 10.6 kNm opposite sense (top) — non-sway member check by Method 2

[p1058] Design basis. EN 1993-1-1:2005 with EN recommended values (no National Annex specified): . Supplied material basis:  N/mm²,  GPa,  GPa.  kNm from LTBeam (supplied).

[p1059] Assessment route (identified checks and sequence)

[p1060] Step 1 — Properties and classification

[p1061] HEB 320 [section tables]: , , , ,  mm;  cm²,  cm³,  cm,  cm,  cm⁴,  cm⁶.

[p1062] Material (stated basis):  N/mm², .

[p1063] Classification [Table 5.2]:

[p1064] Flange:  mm;  → Class 1.

[p1065] Web:  mm; , so Class 1 even in pure compression and hence also under .

[p1066] Section Class 1.

[p1067] Step 2 — Cross-section resistance

[p1069] Effect of compression on bending [6.2.9.1(4)]:  kN, so the allowance for axial force is required. With  and  [Eq. (6.36)]:

[p1072] Step 3 — Member buckling resistances (Method 2)

[p1073] Characteristic resistances [Table 6.7]:  kN,  kNm.

[p1074] Flexural buckling [6.3.1]. Effective-length factor 1.0 about both axes (supplied),  mm; . Rolled H with  and  mm → – curve b (), – curve c () [Table 6.2]:

[p1075] Lateral–torsional buckling over the full 4.335 m (supplied segment):

[p1077] Using 6.3.2.3 (rolled I/H with  → curve b, ; , ): . LTB effects may therefore be ignored [6.3.2.2(4)/6.3.2.3(1)]. Formally  and , capped at 1.0; with , the modified factor is  (limit 1.0).

[p1078] Step 4 — Interaction checks (Annex B)

[p1079] Signed end-moment ratio.  kNm and  kNm of opposite sense (double curvature, linear simplified diagram):

[p1081] Equivalent moment factors [Table B.3, linear moment, non-sway]:

[p1083] Axial ratios:

[p1085] Interaction factors — Class 1, open section treated as susceptible to torsional deformation [Table B.2]:

[p1090] Bending term: 

[p1091] Member interaction [6.3.3(4)]:

[p1094] Conclusions

[p1095] The HEB 320 is Class 1. The compression exceeds , so the moment resistance is reduced to  kNm; the cross-section is far from critical.

[p1096] The supplied  kNm gives , so LTB does not reduce the resistance ().

[p1097] The double-curvature moment () gives low equivalent moment factors (0.429). The member is governed by minor-axis flexural buckling under the large axial force, with Eq. (6.62) = 0.456.

[p1098] The first-storey beam-column is adequate for the stated non-sway member model.

[p1100] C079 Logic Level Response

[p1101] HEB 340 heated on four sides by ISO 834 — unprotected steel temperature at 30 min, and hollow gypsum-board encasement for R90 with  °C

[p1102] Design basis. EN 1993-1-2:2005 (4.2.5: steel temperature development), EN 1991-1-2:2002 (standard fire curve, net heat flux). EN recommended values are used (no National Annex specified). Protection data (supplied):  W/mK,  J/kgK,  kg/m³. Heat-storage correction presets:  J/kgK,  kg/m³.

[p1103] Assessment route (identified checks and sequence)

[p1104] Step 1 — Unprotected temperature after 30 minutes

[p1105] HEB 340: , , , ,  mm;  cm².

[p1106] Exposed-contour section factor (four-sided exposure) [EN 1993-1-2, Table 4.2]:

[p1109] Box section factor:  m⁻¹.

[p1110] Shadow effect (I-section, nominal fire) [Eq. (4.26a)]:

[p1112] Thermal method [EN 1993-1-2, 4.2.5.1, Eq. (4.25); EN 1991-1-2, 3.1]. Incremental calculation of a uniform steel temperature:

[p1114] with :

[p1115] ISO 834 gas temperature ;  °C.

[p1116]  from EN 1993-1-2, 3.4.1.2;  kg/m³; initial 20 °C.

[p1117]  s (the maximum permitted, 4.2.5.1(4)), with gas temperature at the start of each step.

[p1118] Result:  °C (732.4 °C; a 0.5 s step gives 732.1 °C). Without the shadow factor the result would be 775.6 °C, so ignoring the shadow effect is conservative by about 43 °C.

[p1119] Step 2 — Initial gypsum-board thickness

[p1120] Hollow-encasement section factor (board box, four sides) [EN 1993-1-2, Table 4.3]:  m⁻¹.

[p1121] Thermal method for protected members, light protection () — design nomogram for time / steel temperature / modified section factor . Its equivalent is obtained by integrating Eq. (4.27) with . For  °C at  min:

[p1123] Step 3 — Heat-storage correction and nominal thickness

[p1124] Protection-to-steel heat-capacity ratio [EN 1993-1-2, 4.2.5.2(1), Eq. (4.27)], with the preset steel values:

[p1126] In Eq. (4.27) the heat flow into the steel is divided by . Keeping the same steel temperature history as the nomogram case therefore allows  to rise by , i.e. . The term  further delays heating and is conservatively ignored in sizing. Iteration:

[p1127] Converged required thickness: 14.3 mm (). The heat-storage correction reduces the initial 15.8 mm by 1.5 mm (9.3%).

[p1128] Nominal selection: one layer of 15 mm gypsum board. Without the correction, 15.8 mm would have forced the next available build-up (e.g. 2 × 12.5 = 25 mm). The selected board is 0.8 mm (4.9%) thinner than the initial value, and 10 mm thinner than that two-layer alternative.

[p1129] Confirmation by full Eq. (4.27) integration ( s, , both  terms):

[p1130] Step 4 — Qualitative interpretation of the temperature development

[p1131] Unprotected member. The steel temperature lags the gas temperature (732 °C against 842 °C at 30 min). The heating rate is governed by  (67.4 m⁻¹) and by the net heat flux, which is dominated by radiation at high temperature and shrinks as the steel approaches the gas temperature. The shadow factor reflects that the flange tips shield the web zone, so the effective exposed perimeter is closer to the box perimeter.

[p1132] Steel heat capacity.  rises sharply to a peak at about 735 °C, where the latent heat of the ferrite–austenite transformation is absorbed [EN 1993-1-2, 3.4.1.2, Fig. 3.4]. The steel’s heat demand then rises markedly, giving a temporary plateau (a reduced heating rate) in the temperature–time curve of the unprotected section around 700–760 °C. Massive sections (low ) heat more slowly because more stored heat is required per unit of exposed surface.

[p1133] Protected member. The insulation () controls the heat flow, so the steel temperature rises slowly and almost steadily (575 °C at 90 min against 1006 °C gas). The heat capacity of the gypsum board () absorbs part of the heat and slows the steel temperature rise further; this is why the board can be thinner than the light-protection value. Moisture evaporation in real gypsum (a plateau near 100 °C) would add further delay; it is not included, which is conservative.

[p1134] Mechanical member resistance and point-by-point reproduction of plotted curves are outside this task, as stated.

[p1135] Conclusions

[p1136] Section factors:  m⁻¹ (contour),  m⁻¹ (box), . The unprotected HEB 340 reaches about 732 °C after 30 minutes of ISO 834 exposure.

[p1137] For R90 with  °C, the thermal method gives an initial hollow-encasement thickness of 15.8 mm ( m⁻¹).

[p1138] Allowing for the board’s heat capacity () reduces the requirement to 14.3 mm (−9.3%). A single 15 mm gypsum board is selected, which limits the steel to 575 °C at 90 min.

[p1140] C108 Logic Level Response

[p1141] Non-bearing column splice: 203 × 203 × 60 UKC (upper) to 254 × 254 × 89 UKC (lower), S355, external flange cover plates with 25 mm packs and double web cover plates, M24 8.8 bolts in 26 mm holes

[p1142] Design basis. BS EN 1993-1-8:2005 + UK NA; BS EN 1993-1-1 + UK NA; SCI P358 (non-bearing column splices); SCI P363 section data. ,  [UK NA].

[p1143] Assessment route (identified checks and sequence)

[p1144] Step 1 — Actions and component forces

[p1145] ULS actions (persistent/transient, supplied design components):

[p1147] Upper section 203 × 203 × 60 UKC [P363]: , , ,  mm,  cm². Lower section 254 × 254 × 89 UKC: , ,  mm. All parts are S355. The cover plates (12 and 8 mm) and the upper-column web and flanges (≤ 16 mm) have  N/mm² and  N/mm² [BS EN 10025-2]. The 25 mm packs act only as fillers.

[p1148] Force distribution (non-bearing splice with a 10 mm gap: all forces pass through the cover plates [P358]). Axial force is shared in proportion to the areas of the smaller (upper) section, and the moment is carried by the flanges:

[p1151] The other flange carries  kN, still in compression, so there is no net tension in the splice.

[p1152] Upper-column web demand:  kN (axial), plus  kN (transverse).

[p1153] Step 2 — Flange cover plates and flange bolt groups

[p1154] Cover plate in compression (210 × 12 mm,  mm²):  kN. Across the splice the bolt pitch is 110 mm, and . Local buckling between the fasteners must therefore be checked, with buckling length  mm [EN 1993-1-8, Table 3.3 note 2]:

[p1156] Flange bolts — eight per column section, single shear, M24 8.8.

[p1157] Shear (thread in the shear plane) [Table 3.4]:  kN.

[p1158] Packing (upper section,  mm ) [3.6.1(12)]: , so  kN.

[p1159] Long joint [3.8]:  mm  mm, so .

[p1160] Bearing [Table 3.4], cover plate (12 mm): .

[p1161] End rows, :  kN.

[p1162] Inner rows, :  kN.

[p1163] Column flanges: upper (14.2 mm) 248.5 kN; lower (17.3 mm) 302.7 kN. Neither governs.

[p1164] Group resistance [3.7(1)]. Shear governs every bolt, so :

[p1165] Step 3 — Web cover plates

[p1166] Two cover plates 150 × 8 mm ( mm²,  kN). With , buckling between the fasteners is checked over  mm: , curve c, :

[p1168] Web bolt group — four bolts per column section, in double shear. Per bolt, the axial share is  kN. The shear  acts at the splice centreline,  mm from the group centroid, giving  kNm. With bolts at  mm,  mm², so the torsional component per direction is  kN. Critical bolt:

[p1170] Resistances per bolt:

[p1171] Shear:  kN (double shear).

[p1172] Bearing on the two 8 mm cover plates (, , , ; ): end rows  kN; inner rows  kN.

[p1173] Long joint:  mm, so no reduction.

[p1174] The cover-plate group resistance is  kN  ✓ (0.54). The upper-column web governs; see Step 4.

[p1175] Step 4 — Upper-column web

[p1176] Longitudinal end distance from the gap and pitch. The 110 mm pitch across the splice straddles the 10 mm gap symmetrically:

[p1178] Bearing on the 9.4 mm web [Table 3.4].  mm is used conservatively for the end row, whatever the load direction. Transverse edge distance  mm (supplied),  mm.

[p1180] End row: , so  kN

[p1181] Inner row: , so  kN

[p1182] Shear:  kN (double shear)  for all bolts, so the group resistance is  [3.7(1)]:

[p1184] Resultant on the critical bolt:  kN  kN ✓ (0.78).

[p1185] Step 5 — Structural-integrity (tying) requirement

[p1186] Robustness requires the splice to act as a vertical tie. It must resist an accidental design tension equal to the largest design vertical reaction applied to the column from any one storey, 460 kN (supplied) [BS EN 1991-1-7, Annex A (A.6); SCI P358 tying provisions, with  per the UK NA to BS EN 1993-1-8].

[p1187] That verification (bolts in shear under tension, block tearing and bearing with the tension-direction end distances, cover-plate and net-section tension) is not performed here, as instructed. The compression and shear checks above do not demonstrate tying adequacy. In particular, under tension the end distance  mm and the gap-side end distances become directly loaded, so the tying check must be carried out separately.

[p1188] Conclusions

[p1189] The 1767 kN compression and 15 kNm moment give 752.7 kN in the compression-flange cover plate and 415.2 kN through the web cover plates. There is no net tension.

[p1190] The governing checks are the upper flange bolt group, reduced by the 25 mm packs (), and the flange cover-plate buckling between fasteners: both 0.86.

[p1191] With  mm derived from the gap and pitch, the upper-column web bearing, bolt shear and resultant checks are satisfied (≤ 0.78).

[p1192] The splice components are adequate for the supplied ULS actions. The 460 kN structural-integrity tie must still be verified separately; it is outside this task.


Table 1


Step | Check / calculation | Basis

1 | Section and material properties; cross-section class | P363; EN 10025-2; EN 1993-1-1 Table 5.2

2 | Notch detailing and local stability of the notched end (notch depth and length limits) | SCI P358 notched-beam rules

3 | Elastic critical moment  of the unnotched reference member (fork supports, , ), with and without load-height effect | NCCI SN003

4 | Notch reduction of  for the reduced torsional restraint at the notched ends | Adopted mechanical model (stated)

5 | ,  (rolled-section method incl.  and the  bound),  | EN 1993-1-1 6.3.2.2, 6.3.2.3 + UK NA

6 | Conclusions (capacity only — no applied load is given) | —


Table 2


Item | Value | Reference

Section class | Class 1 | Table 5.2

Notch depth / limit | 50 mm ≤ 174.5 mm ✓ | SCI P358

Notch length / limit () | 100 mm ≤ 283.7 mm ✓ | SCI P358

 unnotched, load at top flange | 46.5 kNm | SN003 (, )

 unnotched, load-height effect omitted (comparison) | 63.9 kNm | SN003

Notch reduction factor  | 0.853 | Adopted model

 notched | 39.6 kNm | —

 / curve | 1.942 / c () | 6.3.2.2, UK NA

 (bound ),  | 0.260 | 6.3.2.3

 | 38.8 kNm | Eq. (6.55)


Table 3


Step | Calculation / check | Basis

1 | Properties of column, plate, concrete, bolts and welds; partial factors | P363, EN 10025-2, EN 1992-1-1, EN 1993-1-8

2 | Force distribution: flange forces and the compression/tension T-stub demands for both situations (stated lever-arm model) | 6.2.8.3, Table 6.7

3 | Compression zone: , effective bearing area, ; column flange + web in compression | 6.2.5, 6.2.6.9, 6.2.6.7

4 | Tension zone: effective lengths, T-stub modes, prying check, bolt tension; then overall moment resistance  for each situation | 6.2.4, 6.2.6.11, 6.2.6.12, Tables 6.2, 6.6, 6.7

5 | Welds: tension flange (12 mm leg), compression flange (sawn end), web (horizontal shear) | 4.5.3, 4.5.3.3


Table 4


Situation |  (kNm) |  (kN) |  (mm) | Compression flange (kN) | Tension flange (kN) | T-stub  (kN) | T-stub  (kN)

1 | 350 | −2000 | 175 | 1183.2 + 1000 = 2183.2 | 1183.2 − 1000 = 183.2 | (350 000 − 2000×147.9)/372.9 = 145.3 | 2000 + 145.3 = 2145.3

2 | 350 | −350 | 1000 | 1183.2 + 175 = 1358.2 | 1183.2 − 175 = 1008.2 | (350 000 − 350×147.9)/372.9 = 799.8 | 350 + 799.8 = 1149.8


Table 5


Check | Demand | Resistance | Utilisation

Compression T-stub (Sit. 1) | 2145.3 kN | 2187 kN | 0.98 ✓

Column flange + web in compression, flange force (Sit. 1) | 2183.2 kN | 2286 kN | 0.96 ✓


Table 6


Pattern | Expression | Row total (mm)

Circular, individual |  | 1508

Circular, group |  | 827

Non-circular, individual |  | 1335

Non-circular, corner |  | 968

Non-circular, straight line across plate |  | 600


Table 7


Check | Demand | Resistance | Utilisation

Tension T-stub (Sit. 2) | 799.8 kN | 813.3 kN | 0.98 ✓

Per bolt (Sit. 2) | 799.8/4 = 200.0 kN | 203.3 kN | 0.98 ✓

Tension T-stub (Sit. 1) | 145.3 kN | 813.3 kN | 0.18 ✓


Table 8


Component | Governing situation | Utilisation

Concrete/plate compression T-stub | 1 | 2145.3/2187 = 0.98

Column flange + web in compression | 1 | 2183.2/2286 = 0.96

Tension T-stub (Mode 3, bolts) | 2 | 799.8/813.3 = 0.98

Joint moment resistance  | 1 / 2 | 350/356.8 = 0.98; 350/355.9 = 0.98

Tension-flange weld, 12 mm FW (simplified / directional) | 2 | 0.94 / 0.77

Web weld, 6 mm FW, horizontal shear | — | 0.16


Table 9


Step | Check | Basis

1 | Design actions in the governing 6 m span; section properties; classification | Given diagrams; Table 5.2

2 | Cross-section: bending, shear, shear-buckling need, M–V interaction | 6.2.5, 6.2.6, 6.2.8

3 | LTB, case 1 (end restraints only):  with top-flange load height and actual moment diagram; ;  by the general method;  | 6.3.2.2, Table 6.4

4 | LTB, case 2 (mid-span restraint): segment  ( for the linear moment in each 3 m segment), , ,  | 6.3.2.2

5 | Comparison of the two restraint arrangements; conclusions | —


Table 10


Load position |  (kNm) | Equivalent factor 

Point load at shear centre,  (load-height effect omitted) | 390.0 | 1.70

Point load at upper flange,  mm (adopted) | 175.2 | 0.76


Table 11


Segment | End moments (kNm) |  | 

A–B | −93.7 / +114.3 | −93.7/114.3 = −0.820 | 3.38 → 2.70

B–C | +114.3 / −111.4 | −111.4/114.3 = −0.975 | 3.74 → 2.70


Table 12


Arrangement |  (kNm) |  |  |  (kNm) | 

End restraints only (top-flange load) | 175.2 | 1.627 | 0.299 | 138.9 | 0.82

Plus mid-span restraint (segments) | 1847 | 0.501 | 0.884 | 410.0 | 0.28


Table 13


Step | Check | Basis

1 | Section/material data; identify the critical section (constant , maximum  at C); classify under  | Table 5.2

2 | Cross-section resistance at C:  incl. criterion for reducing  | 6.2.9.1

3 | Member: , ; flexural buckling  ( m),  ( m); LTB  for the 3 m restrained segments | 6.3.1, 6.3.2.3

4 | Interaction (Method 2): , , ,  with bounds; Eqs. (6.61), (6.62) | 6.3.3, Annex B

5 | Conclusions | —


Table 14


Axis |  |  |  | 

– (in-plane, supplied) | 6000 mm | 6000/(149.5×76.40) = 0.525 | 0.672 | 0.916

– (braced A, B, C) | 3000 mm | 3000/(37.9×76.40) = 1.036 | 1.179 | 0.574


Table 15


Check | Result

Classification at C (web ) | Class 1

Cross-section  at C (no  reduction;  and ) | 0.61 ✓

 /  /  | 0.916 / 0.574 / 0.858

 /  | 0.623 / 0.966

Eq. (6.61) / Eq. (6.62) | 0.560 / 0.874 ✓


Table 16


Step | Check | Basis

1 | Design moment from the eccentricity; gross section and material properties | EN 1993-1-4 2.1; EN 10088-2

2 | Classification of web and outstand flanges; effective widths; ; effective bending properties with neutral-axis shift;  | EN 1993-1-4 5.2.2, 5.2.3

3 | Flexural buckling about the major axis only (minor axis restrained): , , ,  | EN 1993-1-4 5.4.2, Table 5.3

4 | Combined compression + major-axis bending: ,  with bounds; interaction expression (no LTB or minor-axis term because of the restraints) | EN 1993-1-4 5.5; DMSSS beam-column rules

5 | Conclusions | —


Table 17


Element | Stress |  | Limits | Class

Outstand flange (welded) | compression | 15.46 | Class 3:  | 4

Web | pure compression | 29.92 | Class 3:  | 3

Web | bending | 29.92 | Class 1:  | 1


Table 18


Item | Value

 | 24.0 kNm

Flange / web class | 4 (outstand, ) / 3 (compression), 1 (bending)

,  | 0.858, 3211 mm²

 (neutral-axis shift 4.56 mm) | 232.9 cm³ ()

, ,  | 0.411, 0.891, 572.5 kN

 (lower bound) | 1.2

Interaction ratio | 0.83 ≤ 1.0 ✓


Table 19


Step | Check | Basis

1 | Actions; column, plate, concrete and weld data; partial factors | P363, EN 10025-2, EN 1992-1-1

2 | Joint bearing strength  (dispersion , grout conditions → ) | EN 1993-1-8 6.2.5(7); EN 1992-1-1 6.7

3 | Required effective area, bearing projection , overlap check, plate plan size | EN 1993-1-8 6.2.5; P358

4 | Required plate thickness vs 35 mm | EN 1993-1-8 6.2.5(4)

5 | Welds: direct bearing for ; web welds for  (simplified method, effective lengths) | EN 1993-1-8 4.5.1, 4.5.3.3

6 | Conclusions (shear transfer to the foundation noted) | 6.2.2(6)


Table 20


Check | Demand | Resistance | Utilisation

Bearing ( N/mm²,  mm, no overlap) | 2635 kN | 2957 kN (with  mm) | 0.89

Plate plan | 465.8 × 477.1 mm | 600 × 600 mm | ✓

Plate thickness |  mm | 35 mm | 0.90

Web welds, shear ( mm,  mm) | 100 kN | 221.6 kN | 0.45


Table 21


Step | Check | Basis

1 | Joint geometry ratios and validity limits; detail category for the chord of an RHS K gap joint; S–N curve (slope, , ) | Table 8.7; 7.1

2 | Secondary bending in the lattice joint: magnification factor  on nominal stress ranges | 4(2), Table 4.2

3 | Partial factors ,  for a damage-tolerant, low-consequence detail | 3(7), Table 3.1

4 | Factored stress ranges; curve branch and endurance  for each block; Palmgren–Miner damage sum | 8, Annex A

5 | Conclusion | —


Table 22


Requirement for RHS K gap joints [Table 8.7, detail 2 requirements] | Value | Status

 (selects category) | 4/2 = 2.0 | —

 mm | 4, 2 mm | ✓

 | 12.5 × 2.0 = 25.0 | ✓ (at limit)

 | 30/50 = 0.60 | ✓

 mm | 50 mm | ✓

Gap  and  | 10 ≤ 11 ≤ 22; 11 ≥ 8 | ✓

Brace angle ; eccentricity limits | not stated | assumed satisfied (stated assumption)


Table 23


Block |  (N/mm²) |  (N/mm²)

1 | 100 | 150

2 | 70 | 105

3 | 40 | 60


Table 24


Block |  |  (N/mm²) | Branch |  | 

1 |  | 150 | : ,  |  | 0.210

2 |  | 105 | : ,  |  | 0.354

3 |  | 60 | : ,  |  | 0.215


Table 25


Step | Check | Basis

1 | Action combination for brittle fracture; element thicknesses; ; attachment and weld dimensions; design temperature for external steelwork | EN 1993-1-10 2.2(4), 2.3.2; PD 6695-1-10 2.2

2 | Beam flange: detail type, stress level , reference temperature with UK adjustments, limiting thickness, sub-grade | EN 1993-1-10 Table 2.1; UK NA; PD 6695-1-10 2.2

3 | Column flange: detail type, treatment of zero tensile stress, adjusted limiting thickness, sub-grade | as above

4 | Conclusions (through-thickness properties noted as a separate check) | EN 1993-1-10 Section 3


Table 26


Element | Section | Governing thickness |  [EN 1993-1-10, 2.3.2(1)]

Beam flange | 457 × 191 × 98 UKB ( mm,  mm) | 19.6 mm | 355 − 0.25 × 19.6 = 350.1 N/mm²

Column flange | 305 × 305 × 198 UKC ( mm,  mm) | 31.4 mm | 355 − 0.25 × 31.4 = 347.2 N/mm²


Table 27


Sub-grade (Charpy) | −30 °C | −40 °C | at −35 °C | vs 19.6 mm

JR (27 J at +20 °C) | 15 | 15 | 15.0 | ✗

J0 (27 J at 0 °C) | 25 | 20 | 22.5 | ✓

J2 (27 J at −20 °C) | 40 | 35 | 37.5 | ✓


Table 28


Sub-grade | : −30 °C | −40 °C | at −35 °C | vs 19.6 mm

JR | 30 | 25 | 27.5 | ✓

J0 | 45 | 40 | 42.5 | ✓


Table 29


Sub-grade | −30 °C | −40 °C | at −35 °C | vs 31.4 mm

JR | 60 | 55 | 57.5 | ✓

J0 | 80 | 70 | 75.0 | ✓


Table 30


Element |  (mm) | Detail |  |  (°C) | Limiting  (mm) | Sub-grade

Beam flange | 19.6 | welded across end | 0.50 | −35 | J0: 22.5 at ; JR: 27.5 at  | S355J0 (JR minimum)

Column flange | 31.4 | welded attachments, no tension | ≤ 0 →  used | −35 | JR: 57.5 | S355JR


Table 31


Step | Check | Basis

1 | Parent-metal strengths of 1.4401; , ; simplified design strength ; basic-strength acceptance limit (supplied ) | EN 1993-1-4 Table 2.1; EN 1993-1-8 4.5.3

2 | Elastic analysis of one group under half the load: centroid, eccentricities, line properties, in-plane torsion and out-of-plane moments; force per unit length at the critical point | Elastic weld-group method

3 | Simplified method: required ; long-weld check; rounding | EN 1993-1-8 4.5.3.3, 4.11

4 | Basic-strength (directional) method: , ,  on the 45° throat; required ; practical selection checked | EN 1993-1-8 4.5.3.2


Table 32


Approach | Required  | Selected  | Utilisation

Simplified ( N/mm²) | 5.18 mm | 6 mm | 0.86

Basic strength (limit  N/mm²) | 5.42 mm | 6 mm | 0.90


Table 33


Step | Check | Basis

1 | Simultaneous actions and eccentricity; column/plate data;  (dispersion and grout conditions) | EN 1993-1-8 6.2.5(7)

2 | Flange resultants and equivalent T-stub forces; identify the load case in Table 6.7 (both sides in compression?) | 6.2.8.3, Table 6.7

3 | Effective bearing width/area needed under the governing flange; associated ; maximum capacity with the plate’s full ; column flange + web in compression | 6.2.5, 6.2.8.3, 6.2.6.7

4 | Plate dimensions and effective-area limits (projection, overlap, plate edge) | 6.2.5(4)


Table 34


Limit | Required / available | Status

Projection within plate thickness capability,  | 85.4 (99.9 for max) ≤ 99.9 mm | ✓

No overlap of the two flange T-stubs,  | 99.9 ≤ 138.6 mm | ✓

Outward projection within plate edge,  | 99.9 ≤ 139.75 mm | ✓

Effective length within plate width,  | 480.0 (509.0) ≤ 600 mm | ✓

Plate thickness for the required area,  |  ≤ 40 mm | ✓


Table 35


Step | Check | Basis

1 | Properties; ULS actions; net-tension check; splice location and continuity of stiffness | P358 column-splice rules; EN 1993-1-8 6.2.7.1

2 | Compression and moment: full-contact bearing, dispersion between different serial sizes, section stress; robustness (25% rule) | EN 1993-1-8 6.2.7.1; P358

3 | Horizontal shear: bolt shear, plate bearing, bolt group | EN 1993-1-8 Table 3.4, 3.7

4 | Column-to-plate welds: size for bearing transfer; shear check | EN 1993-1-8 4.5

5 | Vertical tying (460 kN): bolt tension, punching, plate bending (T-stub modes), weld tension | P358 tying checks; EN 1993-1-8 6.2.4, Table 6.2


Table 36


Mode | Expression (per side, 2 bolts) | Resistance per side | Two sides

1 — plate yielding |  | 434.6 kN | 869.1 kN

2 — yielding + bolt failure |  | 274.8 kN | 549.5 kN

3 — bolt failure |  | 320.7 kN | 641.5 kN


Table 37


Check | Demand | Resistance | Utilisation

Net tension | none (62.5 < 305.6 kN) | — | ✓

Compression + moment, upper section | 1767 kN / 15 kNm | 2560 kN / 272.8 kNm | 0.75

Bolt group shear | 8 kN | 376.3 kN | 0.02

Web weld shear (6 mm FW) | 8 kN | 374.8 kN | 0.02

Tying — bolts in tension | 460 kN | 641.5 kN | 0.72

Tying — T-stub (Mode 2 governs) | 460 kN | 549.5 kN | 0.84

Tying — web welds (6 mm FW, directional) | 460 kN | 521.8 kN | 0.88


Table 38


Step | Check (P358 partial-depth end plate procedure) | Basis

1 | Use of P358 resistance tables; member/connection compatibility; applicability of tabulated supporting-web values to a double-sided joint | P358 tables and their notes

2 | Detailing (plate depth/thickness, gauge, edge/end distances, rotation capacity, notch clearance); supported-beam welds; checks not applicable (LTB, tying) | P358 detailing; EN 1993-1-8 6.4.2

3 | Supported beams: web shear at the end plate; notched section shear and bending (with M–V interaction); local stability of the notch | P358; EN 1993-1-1 6.2

4 | Bolts: shear and bearing, group rule; end plate shear (gross, net, block tearing) | EN 1993-1-8 Table 3.4, 3.7, 3.10.2

5 | Supporting beam: local web shear (combined reactions) and bolt bearing on the web; conclusion | P358; EN 1993-1-8


Table 39


 | Smaller beam (S): 406 × 178 × 74 | Larger beam (L): 533 × 210 × 92

, , , ,  (mm) | 412.8, 179.5, 9.5, 16.0, 10.2 | 533.1, 209.3, 10.1, 15.6, 12.7

 | 340 kN | 550 kN

End plate, rows,  | 200 × 10, 4 rows, 290 mm | 200 × 12, 6 rows, 430 mm

Clear notch length  | 120 mm | 110 mm


Table 40


Detailing requirement [P358] | S | L | Status

 (nominal torsional restraint) | 290 ≥ 247.7 | 430 ≥ 319.9 | ✓

Gauge 90–140 mm; pitch 70 mm | 140 / 70 | 140 / 70 | ✓

;  | 40 / 30 | 40 / 30 | ✓

Rotation capacity,  mm [EN 1993-1-8, 6.4.2(2)] | 10 | 12 | ✓


Table 41


Property | S (tee depth 362.8 mm) | L (tee depth 483.1 mm)

 | 6211 mm² | 8056 mm²

Centroid above bottom fibre | 104.3 mm | 149.5 mm

 | 8391 cm⁴ | 19 989 cm⁴

 (notch edge) | 324.6 cm³ | 599.1 cm³

 | 3578 mm² | 5068 mm²

 | 568.2 kN | 804.6 kN

 | 0.598 ✓ | 0.684 ✓

 | 89.3 kNm | 164.8 kNm

Reduced for shear,  [EN 1993-1-1, 6.2.8] |  → 85.8 kNm |  → 142.6 kNm

 | 340 × 0.130 = 44.2 kNm | 550 × 0.122 = 67.1 kNm

Bending utilisation | 0.52 ✓ | 0.47 ✓


Table 42


 |  end rows |  inner rows | Group rule [3.7(1)] |  | Util.

S () | 84.2 kN | 112.6 kN |  →  | 673.7 kN | 0.50

L () | 101.1 kN | 135.2 kN |  governs all →  | 1129.0 kN | 0.49


Table 43


 | Gross | Net () | Block (; ) | Governing | Util.

S | 725.1 kN | 869.4 kN (2020 mm²) | 620.2 kN (190; 1730 mm²) | 620.2 kN | 0.55

L | 1290.2 kN | 1539.1 kN (3576 mm²) | 1110.0 kN (228; 3228 mm²) | 1110.0 kN | 0.50


Table 44


Check | S (340 kN) | L (550 kN)

Welds (6 mm FW) | 0.65 | 0.70

Web shear at end plate | 0.86 | 0.89

Notched section — shear / bending | 0.60 / 0.52 | 0.68 / 0.47

Bolt group | 0.50 | 0.49

End plate shear (block governs) | 0.55 | 0.50

Supporting web bearing / local shear | 0.51 / 0.38 (combined) | —


Table 45


Step | Check | Basis

1 | Actions; section/material data; bolt spacing and edge limits | P363; EN 10210; EN 1993-1-8 Table 3.3

2 | SHS gross tension; SHS at the welded connection (2.5:1 spread through the tee flange); tee web gross/net tension and block tearing | EN 1993-1-1 6.2.3; EN 1993-1-8 3.10.2

3 | Bolts: shear (thread), bearing with reduced end/edge distances; group rule | EN 1993-1-8 Table 3.4, 3.7

4 | Weld: simplified and directional methods, separately | EN 1993-1-8 4.5.3.2, 4.5.3.3

5 | Brittle fracture: SHS sub-grade (internal, welded detail, stress at the detail) | EN 1993-1-10; UK NA; PD 6695-1-10

6 | Comparison with Blue Book tabulated resistances; conclusions | P363


Table 46


Sub-grade |  |  (reference) | vs  mm

JR | (40 + 30)/2 = 35 mm | (20 + 15)/2 = 17.5 mm | ✓

J0 | (55 + 45)/2 = 50 mm | (35 + 25)/2 = 30 mm | ✓


Table 47


Item | Calculated here | Blue Book basis | Comment

SHS tension,  | 823.6 kN |  = 2320 × 355 = 824 kN | identical

SHS at connection (2.5:1 model) | 306.4 kN | not tabulated (connection-specific) | governs member side, 0.46

M20 8.8 bolt shear (thread) | 94.1 kN | 94.1 kN | identical

M20 bearing on 8 mm S355 | 77.2 kN (, ) | 150.4 kN tabulated for ,  (full end/edge distances) | table value not applicable to the reduced distances; calculated value governs (0.91)

6 mm FW, S355, longitudinal / transverse | 1.01 / 1.24 kN/mm | 1.01 / 1.24 kN/mm | identical; transverse value = directional method


Table 48


Check | Utilisation

SHS gross / at connection | 0.17 / 0.46

Tee web net tension / block tearing | 0.60 / 0.62

Bolt group (bearing governs) | 0.91

Weld — simplified / directional | 1.01 (fails marginally) / 0.82 ✓

SHS sub-grade | S355J0H (JR-level toughness sufficient)


Table 49


Step | Check | Basis

1 | ULS moment and shear; thickness-dependent , ; hybrid limit; classification | EN 1993-1-1 Table 5.2; EN 1993-1-5 2.4

2 | Effective section: flange shear lag (, stress distribution), flange plate buckling, combined ; web effective width with  | EN 1993-1-5 3.2, 3.3, 4.4

3 | Hybrid equilibrium: flanges elastic up to , web stress capped at ; iterate the neutral axis;  | EN 1993-1-5 2.4(1), 4.3

4 | LTB with fork supports, non-destabilizing UDL: , ,  | EN 1993-1-1 6.3.2; SN003

5 | Shear buckling (non-rigid end posts, unstiffened web), flange contribution, M–V interaction, flange-induced buckling | EN 1993-1-5 5, 7.1, 8


Table 50


Trial  (mm from top) |  (kN)

778.4 (elastic NA) | −38.7

779.6 | −19.3

780.8 | 0.0


Table 51


Check | Demand | Resistance | Utilisation

Cross-section bending (hybrid, Class 4 effective) | 2608 kNm | 6423 kNm | 0.41

Lateral–torsional buckling (8 m, curve d) | 2608 kNm | 2875 kNm | 0.91

Shear buckling (non-rigid end posts) | 1304 kN | 1755.6 kN | 0.74

Flange-induced buckling | 121.7 | 388.5 | ✓


Table 52


Step | Check | Basis

1 | ULS line loads (stair load on A–C only, self-weight on full span), reactions, shear and moment diagrams | EN 1990 6.10

2 | Material and section properties; classification; effective section; shear lag; flange curling | EN 1993-1-4 2.1, 5.2; EN 1993-1-3 5.4; EN 1993-1-5 3.1

3 | Cross-section moment and shear resistance (incl. shear-buckling need) | EN 1993-1-4 5.3, 5.6

4 | LTB of C–B (C simply supported, B approaching fixity, ): , ,  | EN 1993-1-4 5.4.3

5 | Deflection: SLS loads, flange stress, secant modulus, component deflections, combined value vs span/250 | EN 1993-1-4 Annex C; DMSSS deflection rules


Table 53


 |  |  |  |  |  | 

1700 mm² | 998.2 cm⁴ | 99.8 cm³ | 118.2 cm³ | 86.4 cm⁴ | 1.417 cm⁴ |  mm⁶


Table 54


Check | Demand | Resistance / limit | Utilisation

Cross-section bending (Class 4,  cm³) | 12.60 kNm | 21.14 kNm | 0.60

Shear | 20.29 kN | 143.6 kN | 0.14

LTB of C–B ( kNm, ) | 12.05 kNm | 17.66 kNm | 0.68

Deflection ( N/mm²) | 6.64 mm | 16.8 mm | 0.40


Table 55


Step | Check | Basis

1 | Eccentricity to the centroid; ambient and fire combinations; end-moment distribution (pinned base, translation-restrained top) | EN 1990 6.10, 6.11b

2 | Ambient: properties, classification, flexural buckling (both axes), N + M interaction with preset  | EN 1993-1-4 5.2, 5.4.2, 5.5

3 | Fire: section factor; step-by-step uniform temperature (ISO 834,  s) | EN 1993-1-2 4.2.5.1; EN 1991-1-2 3.1, 3.2.1

4 | Elevated-temperature properties at  (Table C.1) | EN 1993-1-2 Annex C

5 | Fire buckling resistance and N + M interaction with  from the moment distribution | EN 1993-1-2 4.2.3.2, 4.2.3.5


Table 56


Axis |  (kN) |  |  |  | 

 | 484.2 | 0.880 | 1.005 | 0.671 | 228.9 kN

 | 159.1 | 1.535 | 1.957 | 0.315 | 107.6 kN


Table 57


 (min) | 5 | 10 | 15 | 20 | 25 | 30

 (°C) | 576.4 | 678.4 | 738.6 | 781.4 | 814.6 | 841.8

 (°C) | 189.4 | 390.5 | 555.3 | 672.9 | 750.6 | 801.6


Table 58


Factor | 800 °C | 900 °C | at 801.6 °C

 | 0.40 | 0.19 | 0.397

 | 0.34 | 0.18 | 0.337

 | 0.63 | 0.45 | 0.627


Table 59


Axis |  |  |  | 

 | 0.880 | 0.700 | 0.970 | 0.609

 | 1.535 | 1.221 | 1.638 | 0.366


Table 60


Situation | Governing check | Utilisation

Ambient ( kN,  kNm) | Buckling () + bending,  | 0.48

Fire R30 ( °C;  kN,  kNm) | Buckling () + bending,  | 0.65


Table 61


Step | Calculation / check | Basis

1 | Joint coordinates from 15°/30° geometry; ULS nodal loads; pin-jointed analysis (pin A, roller H) | EN 1990 6.10a/b + UK NA

2 | Steel and top-chord section; classification; flexural buckling with  joint-to-joint length | EN 1993-1-1 5.5, 6.3.1

3 | Bottom chord tension | 6.2.3

4 | Internal members (compression or tension by sign) | 6.2.3, 6.3.1

5 | SLS nodal loads, deflection by stiffness/virtual-work analysis with the selected areas, span/300 | EN 1990 6.5.3


Table 62


Member | AB, GH | BD, DG | AC, EH | CE | BC, EG | CD, DE

Length (mm) | 3623.5 | 3623.5 | 3751.3 | 6497.4 | 970.9 | 3751.3


Table 63


Member | Force/ |  (kN)

AB, GH | −5.796 | −250.3

BD, DG | −5.537 | −239.2

AC, EH | +5.598 | +241.8

CE | +3.732 | +161.2

BC, EG | −0.966 | −41.7

CD, DE | +1.866 | +80.6


Table 64


Member |  |  | Utilisation

AB, GH | 250.3 kN | 341.4 kN | 0.73 ✓

BD, DG | 239.2 kN | 341.4 kN | 0.70 ✓


Table 65


Member |  |  | Utilisation

AC, EH | 241.8 kN | 425.8 kN | 0.57 ✓

CE | 161.2 kN | 425.8 kN | 0.38 ✓


Table 66


Member |  (kN) |  |  (mm) |  (mm²) |  (mm)

AB, GH (each) | −185.8 | −1.932 | 3623.5 | 1874 | 3.30

BD, DG (each) | −177.5 | −1.932 | 3623.5 | 1874 | 3.16

AC, EH (each) | +179.5 | +1.866 | 3751.3 | 1200 | 4.99

CE | +119.6 | +1.866 | 6497.4 | 1200 | 5.76

Internals | — | 0 | — | — | 0

Total  |  |  |  |  | 28.65


Table 67


Members | Section (S355J2H) | Governing | Utilisation

Top chord AB–BD–DG–GH | SHS 100 × 100 × 5.0 | Flexural buckling,  m | 0.73

Bottom chord AC–CE–EH | SHS 80 × 80 × 4.0 | Tension | 0.57

Verticals BC, EG | SHS 50 × 50 × 3.2 | Buckling | 0.23

Diagonals CD, DE | SHS 50 × 50 × 3.2 | Tension | 0.39

Deflection | — | 29.6 mm ≤ 46.7 mm | 0.63


Table 68


Step | Check | Basis

1 | Governing ,  from the supplied diagrams; unrestrained length | Upstream analysis

2 | Section data, material, classification, partial factors | P363; EN 10025-2; Table 5.2

3 | Shear-buckling need; shear; bending (Class 3); M–V interaction | 6.2.5, 6.2.6, 6.2.8

4 | LTB:  from the supplied  values; ;  with ;  | 6.3.2.2, 6.3.2.3; UK NA NA.2.17–18

5 | Blue Book procedure for , , ; comparison; transverse-force provisions noted | P363


Table 69


Blue Book entry ( m) |  | 

 column | 1.056 | 342.4 kNm

 column | 0.862 | 442.8 kNm

Linear interpolation at  | — | 406.6 kNm

Direct calculation (Step 4) | 0.920 | 410.8 kNm


Table 70


Check | Demand | Resistance | Utilisation

Shear at A | 225 kN | 720.9 kN | 0.31

Bending (Class 3, elastic) | 330 kNm | 514.8 kNm | 0.64

LTB, direct (, ) | 330 kNm | 410.8 kNm | 0.80

LTB, Blue Book (interpolated / ) | 330 kNm | 406.6 / 342.4 kNm | 0.81 / 0.96


Table 71


Step | Check | Basis

1 | ULS combinations (6.10a/6.10b) from the characteristic loads; confirm the supplied design diagram | EN 1990 + UK NA

2 | Unrestrained length; section data; classification; factors | P363; Table 5.2

3 | Shear-buckling need, shear, bending, M–V interaction | 6.2.5, 6.2.6, 6.2.8

4 | LTB with  from the supplied  values; ;  | 6.3.2.3 + UK NA

5 | Blue Book procedure and comparison; transverse-force provisions noted | P363


Table 72


Load | 6.10a:  | 6.10b: 

UDL |  kN/m |  kN/m

 |  kN |  kN

 |  kN |  kN


Table 73


Blue Book entry |  | 

 column | 1.100 | 276.0 kNm

 column | 1.004 | 319.1 kNm

Interpolated at  | — | 289.0 kNm

Direct calculation (Step 4) | 1.066 | 290.5 kNm


Table 74


Check | Demand | Resistance | Utilisation

Shear at A | 137 kN | 649.9 kN | 0.21

Bending (Class 1, plastic) | 260 kNm | 404.3 kNm | 0.64

LTB, direct (, ) | 260 kNm | 290.5 kNm | 0.89

LTB, Blue Book (interpolated / ) | 260 kNm | 289.0 / 276.0 kNm | 0.90 / 0.94


Table 75


Step | Check | Basis

1 | Fire design load (), buckling length in fire (braced, fixed ends), section data, classification in fire | EN 1993-1-2 2.4.2, 4.2.2, 4.2.3.2

2 | Critical temperature by iteration of ,  and utilisation (buckling member, so the  formula is not applicable) | 4.2.3.2, Table 3.1

3 | Unprotected column: temperature domain (supplied Elefir 999.7 °C), resistance domain ( at 999.7 °C), time domain | 4.2.3.2

4 | Own explicit integration (0.5 s):  at 90 min and time to , compared with Elefir | 4.2.5.1, EN 1991-1-2 3.1

5 | Gypsum hollow encasement: nomogram-equivalent thickness, heat-storage correction, nominal selection, check by protected-member integration | 4.2.5.2, Eq. (4.27)


Table 76


Iteration |  (°C) |  |  |  |  | required  | next  (°C)

0 | 500.0 | 0.780 | 0.600 | 0.430 | 0.790 | 0.4511 | 607.9

1 | 607.9 | 0.451 | 0.296 | 0.465 | 0.772 | 0.4616 | 603.5

2 | 603.5 | 0.462 | 0.304 | 0.465 | 0.772 | 0.4614 | 603.6


Table 77


Result | Own integration | Supplied Elefir-EN

 at 90 min | 999.7 °C | 999.7 °C

Time to 598.5 °C | 20.3 min | 20.3 min

Time to  °C | 20.6 min | —


Table 78


Iteration |  (mm) |  | new  (mm)

0 | 15.48 | 0.335 | 13.93

1 | 13.93 | 0.301 | 14.07

2 | 14.07 | 0.304 | 14.06


Table 79


 (mm) |  (at ) |  at 90 min | Status

12.5 | 0.270 | 632.1 °C (reaches  at 83.2 min) | ✗

14.06 (required) | 0.304 | 595.7 °C | ✓

15 (selected) | 0.324 | 574.9 °C | ✓, 28.7 °C margin


Table 80


Step | Calculation | Basis

1 | Equivalent bow imperfection  of the bracing for  restrained beams | EN 1993-1-1 5.3.3(1), Eq. (5.12)

2 | Compression-flange force per beam  and total  | 5.3.3(4), Eq. (5.14)

3 | Equivalent stabilising load  (first pass, ); gable wind to the roof bracing (tributary half-height) | 5.3.3(2), Eq. (5.13)

4 | Update  with the supplied bracing displacements ; convergence; final , its resultant, and the combined line load | 5.3.3(2)


Table 81


Pass |  used (mm) |  (kN/m) |  (kN/m) | Change in 

0 | 0 | 5.967 | 7.967 | —

1 | 0.406 (response to the initial 7.92 kN/m) |  | 8.143 | +2.95%

2 | 0.422 (response to the revised 8.07 kN/m) |  | 8.150 | +0.11%


Table 82


Quantity | Line load | Resultant over  m | Per end support of the bracing girder

Stabilising action  (final) | 6.15 kN/m | 55.3 kN | 27.7 kN

Gable wind to roof bracing  | 2.00 kN/m | 18.0 kN | 9.0 kN

Combined wind + stabilising | 8.15 kN/m | 73.3 kN | 36.7 kN


Table 83


Step | Check | Basis

1 | Section data; classification under  | Table 5.2

2 | Cross-section: , , reduction for axial force  | 6.2.9.1

3 | Member: , , ,  ();  from the supplied ;  | 6.3.1, 6.3.2.3

4 | Signed , , ; ,  (Table B.2) with bounds; Eqs. (6.61) and (6.62) | 6.3.3, Annex B


Table 84


Axis |  |  | 

 | 4335/(138.2 × 76.40) = 0.411 | 0.620 | 0.922

 | 4335/(75.7 × 76.40) = 0.750 | 0.916 | 0.694


Table 85


Check | Result

Classification | Class 1

Cross-section ( kNm) | 0.04 (bending), 0.30 (axial)

 /  /  | 0.922 / 0.694 / 1.0 ()

,  | −0.427, 0.429

 /  | 0.458 / 0.820

Eq. (6.61) / Eq. (6.62) | 0.338 / 0.456


Table 86


Step | Calculation | Basis

1 | Section factors (contour, box), shadow factor; unprotected temperature at 30 min | EN 1993-1-2 4.2.5.1, Table 4.2

2 | Hollow-encasement section factor; initial board thickness for 598.5 °C at 90 min (thermal method, ) | 4.2.5.2, Table 4.3

3 | Protection/steel heat-capacity ratio ; iterated heat-storage correction; nominal thickness; reduction | Eq. (4.27)

4 | Qualitative interpretation of the temperature development, incl. steel heat capacity | 3.4.1.2


Table 87


Iteration |  (mm) |  |  (mm)

0 | 15.78 | 0.341 | 14.17

1 | 14.17 | 0.306 | 14.31

2 | 14.31 | 0.310 | 14.30


Table 88


 |  at 90 min | Status

12.5 mm | 632.2 °C (598.5 °C reached at 82.0 min) | ✗

15 mm | 575.0 °C | ✓ ≤ 598.5 °C


Table 89


Step | Check | Basis

1 | ULS actions; section data; force distribution to flange and web cover plates (non-bearing: all force through the splice material); upper-web demand | P358 non-bearing splice procedure

2 | Flange cover plates: compression incl. buckling between bolts; flange bolt groups: shear, bearing, packing, long joint | EN 1993-1-8 Table 3.3 note, 3.6.1, 3.7, 3.8

3 | Web cover plates: compression/buckling; web bolt groups under axial + shear | as above

4 | End distance  from gap and pitch; upper-column web bearing, bolt shear and resultant | Table 3.4

5 | Structural-integrity (tying) requirement stated; numerical tying check excluded | BS EN 1991-1-7 Annex A; P358


Table 90


Side | Governing bolt resistance |  (8 bolts) | Demand | Utilisation

Upper (with 25 mm packs) | 109.7 kN (shear × ) | 877.3 kN | 752.7 kN | 0.86 ✓

Lower (no packs) | 135.6 kN (shear) | 1084.4 kN | 752.7 kN | 0.69 ✓


Table 91


Component | Demand | Resistance | Utilisation

Flange cover plate (buckling, 0.6p) | 752.7 kN | 872.1 kN | 0.86

Flange bolts, upper (packing ) | 752.7 kN | 877.3 kN | 0.86

Flange bolts, lower | 752.7 kN | 1084.4 kN | 0.69

Web cover plates (buckling) | 415.2 kN | 776.1 kN | 0.53

Upper-column web bolt group (bearing) | 415.2 kN | 600.8 kN | 0.69

Critical web bolt (resultant) | 106.3 kN | 135.9 kN | 0.78