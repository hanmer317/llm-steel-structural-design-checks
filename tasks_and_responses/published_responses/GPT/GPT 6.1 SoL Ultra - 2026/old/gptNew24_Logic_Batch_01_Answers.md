[p1] Structural Engineering Worked Solutions

[p2] New Logic Prompts Batch 1 Questions 1 to 10

[p3] Source tasks: ACC_New24_Logic_Level_Task_Prompts.docx

[p4] Dimensions are in mm, forces in kN, moments in kNm and stresses in N/mm² unless indicated otherwise. Calculations retain unrounded values; displayed results are rounded. The original case identifiers and order are retained.

[p5] The carbon-steel assessments use first-generation Eurocodes. British National Annex values apply where the task requires them; EN recommended values apply to C087 and C089. Stainless steel calculations follow the 2006 third edition of the Design Manual for Structural Stainless Steel, Part I. Assumptions affecting a particular conclusion are stated with that calculation.

[p6] C002 Notched secondary beam

[p7] Model and section data

[p8] Assess the 356 × 127 × 33 UKB over 5,000 mm using SCI P358, Section 5 design procedures, Checks 6 and 7, printed pp. 125–126. The notch dimensions are 50 deep and 100 long. The supporting 457 × 191 × 82 UKBs establish the connection arrangement; their bending resistance is outside the requested secondary-beam assessment.

[p9] SCI P363, universal-beam section-property tables, gives:

[p10] Use , ,  and  [BS EN 1993-1-1, 3.2.1 and 3.2.6; UK NA, NA.2.4 and NA.2.15]. The flange thickness is below 16 mm. The bending classification is Class 1 [Table 5.2]:

[p14] Local notch stability and method limits

[p15] For a single top-flange notch in S275, P358 Check 6 permits the following dimensional stability limits. Although the beam is unrestrained, these local limits are checked in addition to the overall-stability procedure in Check 7.

[p19] The notch therefore meets the local dimensional criteria. The overall-stability method is also within its stated range:

[p21] Effective length for the notched member

[p22] Use the conservative P358 presets  and . For , the Check 7 table gives  and  for a UKB. This  is the notch-table coefficient, distinct from the supplied in-plane-curvature factor .

[p28] Elastic critical moment and design resistance

[p29] Use NCCI SN003b, Section 2, Eq. (1), with , and Table 3.2 for a UDL: , . The load acts at the upper flange surface, so  is destabilizing. Retain the prescribed ; no curvature benefit is included.

[p33] Adopt the rolled-section route of BS EN 1993-1-1, 6.3.2.3, Eq. (6.57). UK NA.2.17 selects curve c for , hence ,  and  [also SCI P362, 6.3.2.3, Tables 6.5–6.6]. Conservatively take the optional moment-distribution modifier as .

[p39] Conclusion. The notch meets the local stability criteria and the P358 effective-length method applies. The design buckling resistance of the specified notched beam is 40.4 kNm. A load-dependent notch shear, bearing or demand-to-capacity check cannot be made without a load magnitude and is not part of the requested resistance-only output.

[p40] C040 Column base with anchor tension

[p41] Design basis and force model

[p42] Use the component method in BS EN 1993-1-8, 6.2.5, 6.2.6.9–6.2.6.12 and 6.2.8.3. The specified tensile resultant acts on the anchor line, while compression acts through the compression-flange centroid. Keep both supplied load situations separate.

[p43] For the 305 × 305 × 118 UKC, P363 gives , , , , ,  mm²,  mm³ and  mm³. The plate is 600 × 600 × 50. Each anchor line contains four M24 grade 8.8 bolts.

[p44] Use the thickness-dependent product strengths: column  and base plate ,  [BS EN 10025-2:2004, strength data reproduced in SCI P362, Table 4.1; BS EN 1993-1-1 UK NA.2.4]. Adopt ,  [BS EN 1993-1-8 UK NA, 2.2(2)]. For C30/37 concrete, the prescribed bearing basis gives:

[p46] The concrete coefficients follow BS EN 1992-1-1, 3.1.6 and its UK NA. No additional foundation enhancement is applied.

[p47] With compression  positive in the following equilibrium equations:

[p51] Both cases require tension anchors; a compression-only force model would be inappropriate.

[p52] Compression component

[p53] The compression projection follows 6.2.5, Eq. (6.5):

[p55] The plate projections are  and , both greater than . Opposite flange patches do not overlap because . Omit the web patch in the moment-resisting model, as required by 6.2.8.3(1).

[p59] The flange and adjacent web compression component, from 6.2.6.7, Eq. (6.21), is:

[p61] The compression resistance is therefore 2187.33 kN. Utilizations are  and .

[p62] Plate and anchors in tension

[p63] Use 6.2.6.11 and the tension T-stub rules in 6.2.4. The prescribed  is retained. Divide the four-bolt line into two identical two-bolt T-stubs, each with tributary plate width , bolt gauge  and edge distances . Use the outside-tension-flange row of Table 6.6.

[p64] For each pair, the circular-pattern candidates are:

[p67] The non-circular candidates are:

[p70] Thus the conservative total effective length is  mm. For four bolts, Table 6.2 defines  rows of two bolts. Its anchor-elongation criterion gives:

[p72] For an anchor bolt,  mm before adding grout, washer and half-nut allowances. Therefore  and the no-prying branch applies without needing an assumed embedment length.

[p76] From Table 3.4, using  and tensile stress area  mm² [BS EN ISO 898-1; metric-thread stress-area table]:

[p79] The steel anchor utilizations are 0.179 and 0.983. Situation 2 governs the tension component.

[p80] Column and the specified 12 mm flange weld

[p81] The conservative extreme-fibre column checks use elastic section properties [BS EN 1993-1-1, 6.2.9.2]:

[p84] The column is compact in uniform compression:  and  [Table 5.2]. Plastic compression-component resistance is therefore available.

[p85] A sawn end transfers compression by contact. Conservatively assign moment and axial force to flange resultants for the tensile weld:

[p89] For a right-angle 12 mm leg weld, . Take one external flange run and two internal outstand runs. Deduct  from each run [6.2.3(4), 4.5.1(2) and 4.5.2].

[p91] Use the directional method in 4.5.3.2. The weaker plate has  and  [Table 4.1]. For flange tension normal to the plate, , .

[p94] The separate normal-stress check is . The specified 12 mm leg weld passes by the directional method. The simplified weld method would give only 985.84 kN; it is not the adopted acceptance route.

[p95] As a check on 6.2.3(4), the other components limit the joint moment to 365.66 kNm in Situation 1 and 355.05 kNm in Situation 2. The latter gives a tensile-flange force of  kN, still below 1207.40 kN. Thus the specified weld does not govern the joint resistance.

[p96] Shear transfer and conclusion

[p97] Conservatively ignore friction and distribute  kN to all eight anchors:  kN each. From 6.2.2(7), Eq. (6.2):

[p100] The governing shear/tension interaction [Table 3.4] is:

[p102] The plate-hole bearing resistance [Table 3.4] is:

[p105] Minimum edge and pitch requirements are also satisfied: ,  and  [Table 3.3]. To transfer all shear through a compression-flange weld, the Eurocode minimum throat  mm already gives more than 300 kN resistance over the available runs; its actual size is not supplied and must meet that minimum [4.5.2 and 4.5.3.3].

[p106] Conclusion. The specified plate, steel anchors and 12 mm tension-flange weld pass the adopted component and directional-weld checks in both situations. The governing utilization is 0.983, in anchor tension. Final base approval additionally requires the unspecified compression-flange weld to satisfy the stated minimum and the anchor embedment, concrete breakout/pull-out and foundation reinforcement to resist the calculated forces [6.2.6.12(3)–(6)]. Those resistances cannot be established from bolt grade and plate dimensions alone.

[p107] C087 Beam with two restraint arrangements

[p108] Cross section resistance

[p109] Use EN 1993-1-1 with recommended , ,  and  [3.2, 6.1]. ArcelorMittal Orange Book, IPE section properties, gives for IPE 400:

[p113] Classification [Table 5.2] gives  and : Class 1 in bending.

[p115] For a rolled I-section [6.2.6(3)]:

[p119] Shear buckling is unnecessary because , using the recommended  [EN 1993-1-5, 5.1(2), 5.1(5)].

[p120] The maxima are not co-located. Nevertheless,  everywhere, so there is no shear reduction of bending resistance [EN 1993-1-1, 6.2.8(2)]. The section utilizations are  and .

[p121] Six metre beam braced only at its ends

[p122] Adopt fork supports with free warping, . The supplied straight-sided moment diagram is used directly, with sagging positive:

[p124] The slopes are in N;  is in mm. The moment-gradient jump corresponds to an equivalent mid-span vertical load:

[p126] This load is used only to reproduce the prescribed moment field in the stability model. Retain the independently supplied 75.9 kN ordinate for the section shear check. Treat the upper-flange load as a vertical load whose application point follows the section during twist;  mm is destabilizing.

[p127] Because unequal end moments and top-flange loading occur together, determine  by an elastic buckling calculation rather than assigning a coefficient for a different moment diagram. This follows EN 1993-1-1, 6.3.2.2(2), and the general-analysis route in SN003b, Section 1. A reproducible sine-series calculation is set out below.

[p128] For , use  and . These satisfy zero lateral displacement and twist, with natural free-warping end conditions. The second-order elastic potential is:

[p130] Here  scales the supplied moment and equivalent load together. With , the assembled terms are:

[p134] Solve the coupled equations  and . Equivalently, find the smallest positive root of:

[p136] For numerical reproduction, integrate the two linear pieces of  separately. The first entries are  N/mm,  Nmm,  N,  N and  Nmm.

[p137] Adopt  kNm. The last refinement changes it by 0.0011%.

[p138] Use the general LTB route in 6.3.2.2, Eq. (6.56). For a rolled I-section with , EN Table 6.4 gives curve b,  [Table 6.3]. These are EN recommended selections, not the UK modified rolled-section selections used in C002.

[p144] Beam also braced at midspan

[p145] The stated braces restrain the compressed flange laterally and prevent twist. Use two 3000 mm fork-supported segments with no warping fixity. Loads applied at the restraint sections contribute no destabilizing load-height term to the segment buckling model.

[p146] Each segment has a linear moment diagram. Use SN003b, Section 2, Eq. (3), and interpolate  between , , and ,  in Table 3.1.

[p148] The common uniform-moment value at  is  kNm. The numerical results, using the same curve-b equations, are:

[p149] Conclusion. Both restraint arrangements pass the specified section and LTB checks. With end restraints only, 139.1 kNm governs the resistance; with the additional effective mid-span restraint, the governing resistance is 407.9 kNm. The central IPE 600 is not the governing member identified in the task.

[p150] C089 Full column under compression and bending

[p151] Assessment route and properties

[p152] Verify the full 6000 mm member using EN 1993-1-1, 5.2.2(7)(b), 6.2.9 and 6.3.3, with Annex B Method 2. The supplied  kN and maximum  kNm already include global second-order effects. Retain  and ; do not amplify the global sway effects again.

[p153] For stability, interpret the specified braces at A, B and C as effective full-section lateral and torsional restraints, without warping fixity. This explicit interpretation is needed to use 3000 mm LTB segments. A brace restraining only the centroid laterally would not, by itself, establish that condition.

[p154] ArcelorMittal Orange Book gives IPE 360 properties:

[p159] Retain the supplied , . Use  and EN recommended  [3.2.1, Table 3.1; 6.1].

[p160] Classification and governing section

[p161] The flange is Class 1: , where . The web clear depth is .

[p162] Under the actual compression/bending combination, the plastic compression fraction is:

[p164] The Table 5.2 Class 1 web limit is , exceeding . However, under uniform compression the web exceeds the Class 3 limit .

[p165] Adopt a conservative Class 4 compression envelope throughout the interaction assessment: use  for uniform compression and the elastic bending modulus. This avoids relying on plastic interaction resistance for a section that is Class 4 under pure compression.

[p166] For the uniformly compressed web, ,  [EN 1993-1-5, Table 4.1 and 4.4, Eqs. (4.2)–(4.3)]:

[p170] The compression reduction is symmetric, so . Under pure bending the section is Class 1 and no local reduction is needed. Conservatively use  mm³ rather than the plastic modulus.

[p171] At the governing top section [EN 1993-1-1, 6.2.9.3, Eq. (6.44)]:

[p175] Shear is neglected as explicitly permitted in the task. No separate numerical checks of additional cross-sections are required.

[p176] Flexural and torsional buckling

[p177] For both axes use  and . Table 6.2 selects curve a about y and curve b about z for this rolled I-section, , : , .

[p179] Also check torsion [6.3.1.4]. For a sinusoidal twist, equating the elastic torsion/warping energy and the destabilizing axial-force energy gives the critical force below. With no warping fixity and :

[p183] Since this exceeds  kN and the same minor-axis curve applies, torsion does not govern. Doubly symmetric geometry eliminates flexural–torsional coupling.

[p184] Lateral torsional buckling

[p185] On the upper segment B–C, the end moments are 110 and 220 kNm of the same sign, so ,  [SN003b, Table 3.1]. This segment governs: A–B has  and  with the same length and section. There are no transverse loads between restraints; .

[p188] Use the EN recommended rolled-section route in 6.3.2.3: Table 6.5 selects curve c, , , .

[p192] The EN moment-distribution modification is included [6.3.2.3(2), Eq. (6.58), Table 6.6]:

[p197] Full member interaction

[p198] Use the elastic/Class 4 columns of Annex B Tables B.1–B.2. Table B.3 requires  for the sway mode. Between out-of-plane braces on B–C, .

[p201] This is below its cap .

[p204] The minor-axis moment and centroid-shift terms are zero. The two 6.3.3 interaction checks, Eqs. (6.61)–(6.62), become:

[p207] Conclusion. The governing section and the full 6 m column pass, with governing utilization 0.953, provided the specified out-of-plane braces provide the lateral and torsional restraint used above. The full 6 m length remains in the major-axis flexural check. If the intermediate brace restrains only the centroid laterally, this numerical LTB conclusion does not apply until its torsional effectiveness is established.

[p208] C101 Welded stainless steel beam column

[p209] Material and cross section model

[p210] Verify the fixed welded I-section 200 × 200, with 6 mm flanges and web, grade 1.4401, length 3500. The design compression is 120 kN at eccentricity 200 mm, giving maximum first-order moment:

[p212] Use annealed plate properties ,  and , . Adopt ,  [Stainless Design Manual, third edition, Tables 2.1 and 3.1, Sections 3.2–3.3]. No cold-work enhancement is assumed. Minor-axis flexural buckling is prevented as specified. Conservatively assess torsion and LTB over the full length rather than assuming the lateral restraints eliminate those modes.

[p213] Neglect weld metal in section properties. The 3 mm weld throat gives leg  mm. Clear plate widths between weld toes are:

[p216] The gross properties from the rectangular components are:

[p220] Classification and effective properties

[p221] The manual, Table 4.2, gives:

[p223] For welded flange outstands, , hence Class 4. The uniformly compressed web has , hence Class 3. The section is Class 4 overall.

[p224] Use welded-outstand reduction Eq. (4.1c), not the cold-formed reduction. With uniform flange compression,  [Table 4.4]:

[p228] The uniform-compression reduction is symmetric, so . For pure bending only the compression flange is reduced. Its effective width is:

[p230] Taking the bottom surface of the tension flange as , the component centroid positions are 3, 100 and 197 mm:

[p234] Here the three local inertias are ,  and  mm⁴. Therefore:

[p236] The effective neutral axis gives . Table 4.3 gives . The Table 4.2 Class 3 limit is , so no web reduction is required for .

[p237] Cross section resistance

[p238] Use manual 4.7.6, Eq. (4.34):

[p242] Flexural and torsional buckling

[p243] For welded open sections about the major axis, manual Table 5.1 gives , . Use Eqs. (5.2b)–(5.5b):

[p249] For the doubly symmetric section, flexural–torsional coupling is absent, but pure torsion must still be checked [manual 5.3.1 and 5.3.4]. Use thin-wall torsion/warping properties [manual Appendix B; SN003b, Eq. (4)]:

[p254] For torsion, Table 5.1 gives , :

[p259] Thus  kN. No unsupported length for minor-axis flexural buckling is introduced.

[p260] LTB and member interaction

[p261] For a conservative full-length LTB check, take fork ends, free warping and  (no benefit from the eccentric-load moment gradient). There is no intermediate transverse load-height term. From manual Appendix B/SN003b, Eq. (3):

[p263] Manual 5.4.2, Eqs. (5.8)–(5.11), gives  for welded open sections and plateau 0.4:

[p268] For manual 5.5.2, use  and . The major-axis interaction factor before bounds is:

[p271] The required bounds are , so adopt . The two required equations are:

[p274] Conclusion. The fixed stainless steel section passes the cross-section and member checks. Governing utilization is 0.861, including full-length torsion and LTB. The 3 mm weld throat is used in the plate classification; a separate end-connection weld resistance is not implied because no end-connection weld arrangement or load-transfer detail is supplied.

[p275] C102 Base plate under concentric compression

[p276] Material and bearing strength

[p277] Use BS EN 1993-1-8, 6.2.5 and 6.2.8.2, with the SCI P358 Section 7.5 effective-area method. For the 305 × 305 × 137 UKC, P363 gives , , , ,  and  mm². The base plate is 600 × 600 × 35, S275.

[p278] Use ,  for the 35 mm plate and column  [BS EN 10025-2, strength data in SCI P362, Table 4.1; EC3 UK NA.2.4]. Take , . For C25/30 concrete [BS EN 1992-1-1, 3.1.6 and UK NA]:

[p280] The prescribed distribution ratio gives , below the EC2 6.7 local-bearing cap of 3. The grout conditions permit  [BS EN 1993-1-8, 6.2.5(7)]. Therefore:

[p283] Effective area and thickness

[p284] From 6.2.5, Eq. (6.5):

[p286] The available plate projections are 139.75 mm beyond the depth and 145.40 mm beyond the flange edges, so no clipping occurs. Also , so the flange regions do not overlap.

[p287] For the rolled I-section perimeter:

[p290] Conservatively round this down to  mm, consistent with P363 surface-area data. SCI P358 Section 7.5, Check 2, gives:

[p295] As a separate thickness check, solve :

[p298] The column bears directly on the plate, so compression transfer is by contact. Its direct stress is .

[p299] Shear welds and interface

[p300] Use the two 100 mm web-weld runs to carry all  kN. For the 8 mm leg, . Conservatively deduct  at each run [4.5.1(2)]:

[p302] Each effective run exceeds both 40 mm and  mm. The weaker S275 plate gives  [Table 4.1]. From the simplified method, 4.5.3.3:

[p306] For sand-cement grout, the permitted  gives  kN, exceeding 100 kN [6.2.2(6)]. Treating the specified grout as sand-cement mortar is an explicit interface assumption; a proprietary grout requires its tested friction coefficient. The minimum coefficient needed here is .

[p307] Conclusion. The 35 mm plate and specified 8 mm web welds are adequate for the supplied compression and shear. Plate bearing/bending governs at 0.899 utilization. Interface shear transfer is adequate for sand-cement grout, or another grout verified to provide .

[p308] C103 Fatigue of a hollow section chord

[p309] Detail selection and geometric validity

[p310] Use the nominal-stress method of EN 1993-1-9:2005, Sections 4–8 and Annex A, as permitted for stainless steel by the third-edition Stainless Design Manual, Section 8. Retain the supplied proof strength  for grade 1.4301. Do not substitute the carbon-steel fatigue curve for a different joint type.

[p311] The two braces on the same chord face are interpreted as an in-plane K gap joint, assessed for chord fatigue. Table 8.7, detail 2, selects category 71 N/mm² at  cycles for , with slope m = 5.

[p312] Brace inclinations and centreline eccentricities are not specified. To complete a numerical nominal-stress assessment, adopt symmetric 45° coplanar braces. This lies within Table 8.7’s 35°–50° interval and Table 4.2’s 30°–60° interval. For this interpretation:

[p315] This lies between  and  mm;  satisfies the out-of-plane eccentricity restriction. The conclusion below is conditional on the actual joint satisfying these angle/eccentricity restrictions. The brace itself requires a separate fatigue assessment if its stress spectrum is to be verified.

[p316] Design stress ranges and fatigue curve

[p317] The specified damage-tolerant, low-consequence category gives  [EN 1993-1-9, 3(4)–(7), Table 3.1]. Take the supplied life spectrum as the fatigue-action spectrum, with ; no additional action factor is inferred from an unspecified operational load source.

[p318] Conservatively interpret the nominal spectrum as arising from a pin-jointed truss analysis. Include secondary bending using the chord factor  for an RHS K gap joint [4(2), Table 4.2; 6.4, Eq. (6.3)]. The Table 4.2 geometric ranges are met by , ,  and the adopted 45° inclination.

[p320] Thus the design ranges are 150, 105 and 60 N/mm². Do not reduce welded-joint fatigue ranges for mean compressive stress [7.2.1]. The largest range is below the Section 8 stress-range limit: .

[p321] For category 71 with , use the Table 8.7 curve:

[p323] All three ranges are above the -cycle cut-off  N/mm² and contribute to damage.

[p324] Cumulative damage and conclusion

[p325] Use Palmgren–Miner summation [Annex A, A.5]:

[p328] Conclusion. The chord passes the fatigue-life check, including secondary-moment amplification, with D = 0.780. This result uses the stated geometric interpretation and requires the inspection and maintenance regime associated with damage-tolerant design. Actual brace angles and joint eccentricities must satisfy the identified validity ranges.

[p329] C104 Selection of steel subgrades

[p330] Adopted selection route

[p331] Use the building procedure in PD 6695-1-10:2009, 2.2, Tables 2–3, as permitted by the UK NA to BS EN 1993-1-10. The applicable table is Table 3 for external steelwork, with standard minimum ambient temperature C. This is the adopted UK external-building basis; a colder project-specific minimum would require reassessment.

[p332] The same original tables are reproduced in SCI P362, Table 4.4, printed p. 25. This route includes the UK treatment of detail type, stress ratio and steel grade directly in the limiting thicknesses. It is unnecessary to mix these tabulated limits with separate temperature shifts already embedded in them.

[p333] The supplied strengths are for S355 to BS EN 10025-2:2004. Both flange thicknesses fall within , so  N/mm² [SCI P362, Table 4.1]. Therefore:

[p335] The applied stresses are those due to , as specified; do not replace them with ULS factored stresses or infer an unprovided frequent-action reduction. Use the table’s at least 0.5 tensile-stress column for the beam. For the column, the supplied absence of tensile stress gives the at most zero column.

[p336] Detail and temperature selections

[p337] Use the default welded moderate category in UK NA.2.1.1.2. Check the attachment-length exception in Table NA.1 by measuring attachment extent along the longitudinal stress direction, including the 12 mm weld legs:

[p340] The long-attachment exception is therefore not invoked for these localized flange welds. The column stiffeners and the explicit absence of gross beam-flange stress concentrations support  and  [UK NA.2.1.1.3; SCI P362, Table 4.3]. Weld residual stresses remain represented by the welded-detail category, even for the column with zero applied tensile stress.

[p341] The corresponding Table 3 columns are combination 7 for the beam and combination 4 for the column. The Charpy test-temperature and steel-grade adjustments are already included in each sub-grade row.

[p342] Limiting thickness comparison

[p343] The beam satisfies , so select S355J0. The column satisfies , so also select S355J0. Zero applied tensile stress does not justify omitting the welded-column toughness selection.

[p344] As a conservative sensitivity check, SCI ED007, Table 4.1, classifies typical stiffened welded beam–column details more severely. Taking the beam as welded severe gives a J0 limit of 22.5 mm; taking the column as welded very severe gives a J0 limit of 37.5 mm. Both still exceed the actual 19.6 and 31.4 mm thicknesses.

[p345] Conclusion. Specify S355J0 for both the 457 × 191 × 98 UKB and the 305 × 305 × 198 UKC on the adopted −15°C UK external-building basis. J0 requires 27 J Charpy V-notch impact energy at 0°C [BS EN 10025-2:2004, sub-grade designation and impact-energy requirements]. The requirement concerns brittle fracture; it does not establish the strength of the welded connection.

[p346] C093 Two fillet weld groups under eccentric loading

[p347] Geometry and force sharing

[p348] Use an elastic line-weld model with constant throat, as prescribed. Both identical weld groups share every applied force equally. Each lies in a y–z plane; x is normal to that plane and z is positive downwards. Take the vertical weld at original  mm, since each 175 mm horizontal run terminates at  mm relative to the column centreline.

[p349] For one group, the effective full-size weld length is  mm. Measure  from the vertical run toward the free horizontal-run ends. Its centroid is:

[p351] Thus the centroid is  mm relative to the column centreline. The load eccentricities from this centroid are:

[p353] In local centroidal coordinates, the vertical run is at , the free ends at , and the horizontal runs at .

[p354] The per-group forces and moments are:

[p359] These moments follow directly from . In particular, the 300 mm load coordinate is not the eccentricity from the weld centroid.

[p360] Line section properties and elastic tractions

[p361] The line second moments, before multiplication by throat , are:

[p366] Superpose the direct forces, out-of-plane bending and in-plane torsion. The line forces  are in N/mm; the stresses on the joint plane are :

[p369] For example, at the upper free end , , with moments in Nmm:

[p373] The endpoint values are:

[p374] Each traction is linear along a straight run. The square of each relevant equivalent stress is a convex quadratic there, so a maximum occurs at an endpoint. At a junction, assess the throat orientation of each meeting run separately.

[p375] Material and directional weld method

[p376] Use annealed grade 1.4401 plate minimum  N/mm² [Stainless Design Manual, third edition, Table 3.1]. The matching or stronger weld metal is supplied. For stainless steel use  and  [Table 2.1; 6.4.2, Eqs. (6.12a)–(6.12b)].

[p377] For horizontal runs the along-weld traction is . The 45° throat resolves  and  into  and . Assess both mirrored throat orientations for the pair of groups. At the governing upper free end, the adverse resolution is:

[p381] At vertical runs interchange the in-plane normal and along-weld directions:  enters the 45° resolution and  is along the weld. The endpoint envelopes are:

[p382] The directional equivalent-stress limit is . Therefore:

[p384] The largest absolute normal-stress numerator for either mirrored orientation is 854.173 N/mm. The separate normal-stress condition gives:

[p386] Thus the directional method requires a throat of at least 4.89 mm; a 5 mm throat satisfies it.

[p387] Prescribed basic strength approach

[p388] Also apply the requested conservative joint-plane equivalent-stress limit  N/mm². With normal stress  and in-plane shears , :

[p390] At the upper free end:

[p392] The other endpoint numerators are 1296.199, 1212.606 and 2071.205 N/mm, so the upper free end governs.

[p394] Adopt  mm. The resulting basic equivalent stress is  and the directional equivalent stress is . The shortest run is 175 mm, exceeding both 40 mm and  mm [manual 6.4.2]. The supplied full-size length assumption means no end-length deduction is applied.

[p395] Conclusion. Required throat is 4.89 mm by the directional method and 5.69 mm by the prescribed basic-strength method. To satisfy both, specify at least a 6 mm throat, equivalent to equal legs of  mm; a nominal 9 mm equal-leg weld provides this throat.

[p396] C105 Base plate under compression and moment

[p397] Model and material basis

[p398] Use BS EN 1993-1-8, 6.2.5 and 6.2.8.3. Assess only the simultaneous supplied combination,  kN and  kNm. Adopt two compression T-stubs under the flanges, with the web contribution omitted as required by 6.2.8.3(1). First establish whether tension anchors are needed; do not assume uplift simply because moment is present.

[p399] For the 305 × 305 × 137 UKC, use the same P363 dimensions as C102: , , , ,  mm³. The plate is 600 × 600 × 40, S275. Use , column  and  [BS EN 10025-2:2004; SCI P362, Table 4.1; EC3 UK NA.2.4].

[p400] For C25/30 concrete, use UK , . The stated dispersion and grout conditions permit ,  [EC2 3.1.6 and 6.7; EC3-1-8, 6.2.5(7)]:

[p402] Force equilibrium and contact regime

[p403] The flange resultants have lever arms:

[p406] The applied eccentricity is:

[p408] Accordingly both flange resultants are compressive in the adopted two-patch model [6.2.8.3, Table 6.7]. Their values are:

[p411] Check equilibrium:  kN and  kNm. Both are positive; the specified action combination does not require tensile anchor resistance in this model.

[p412] Plate bending and concrete bearing

[p413] The available effective projection is:

[p415] The plate-edge projections, 139.75 and 145.40 mm, both exceed . The flange bearing regions do not overlap because .

[p416] For each flange T-stub:

[p420] The compression-flange and adjacent-web resistance [6.2.6.7, Eq. (6.21)] is:

[p422] Thus  kN per side. The two utilizations are:

[p425] The maximum pressure over the effective compression patch is  N/mm².

[p426] For the prescribed , the compression-only equilibrium limit is  kNm, above 185 kNm. This is the first-uplift limit of the adopted model, not the general ultimate moment resistance of a base with tension anchors.

[p427] Conclusion. The 600 × 600 × 40 mm S275 base plate is adequate for the stated simultaneous compression and moment. Plate bending/concrete bearing governs at 0.820 utilization. No tensile-anchor capacity is needed for this combination. No shear action is supplied, and weld/anchor detailing beyond the specified bearing assessment cannot be verified without its geometry.

[p428] Reference register

[p429] The clause and table references within each case identify the provisions used in that calculation. Supporting sources are listed here for document access.

[p430] BS EN 1993-1-1:2005, including first-generation corrigenda, and its UK National Annex. Sections 3.2, 5.2, 5.5, 6.1–6.3; Tables 5.2, 6.1–6.6; Annex B.

[p431] BS EN 1993-1-5:2006. Sections 4.4 and 5; Table 4.1, effective widths and shear buckling.

[p432] BS EN 1993-1-8:2005, including corrigenda, and its UK National Annex. Sections 3.6, 4.5 and 6.2; Tables 3.3–3.4, 4.1, 6.2, 6.6–6.7.

[p433] BS EN 1992-1-1:2004 and its UK National Annex. Sections 3.1.6 and 6.7, concrete strength and local bearing.

[p434] BS EN 10025-2:2004. Thickness-dependent strengths and Charpy impact requirements; strength data reproduced in SCI P362, Table 4.1. BS EN ISO 898-1, bolt strength classes; metric-thread tensile stress-area data for M24, As = 353 mm².

[p435] SCI P363, Steel Building Design Design Data. Universal-beam and universal-column dimension/property tables. SCI publication.

[p436] SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3. Section 5 design procedures, Checks 6–7, pp. 125–126; Section 7.5, Checks 1–4, pp. 241–244.

[p437] NCCI SN003b-EN-EU, Elastic critical moment for lateral torsional buckling. Sections 1–3, Eqs. (1)–(4), Tables 3.1–3.2. NCCI document.

[p438] ArcelorMittal Orange Book, parallel-flange IPE section-property table, IPE 360 and IPE 400 rows. Manufacturer table.

[p439] Euro Inox and SCI, Design Manual for Structural Stainless Steel, third edition, 2006, Part I Recommendations. Tables 2.1, 3.1, 4.2–4.4, 5.1; Sections 4.4, 4.7, 5.3–5.5, 6.4 and 8; Appendix B. Third-edition manual.

[p440] EN 1993-1-9:2005, Sections 3–8, Tables 3.1, 4.2 and 8.7, Annex A. Standard text.

[p441] BS EN 1993-1-10:2005 and UK National Annex; PD 6695-1-10:2009, 2.2, Tables 2–3. Original building thickness limits reproduced in SCI P362, Table 4.4, with UK rolled-section LTB choices in 6.3.2.3. SCI P362.

[p442] SCI ED007, Selection of steel sub-grade in accordance with the Eurocodes, 2012. General guidance and typical-detail classifications, Sections 2–4; Appendix B. SCI guidance.


Table 1


No | Case | Assessment

1 | C002 | Stability of a notched secondary beam

2 | C040 | Column base with moment and anchor tension

3 | C087 | IPE beam with two restraint arrangements

4 | C089 | Full sway-frame column under compression and bending

5 | C101 | Welded stainless steel beam-column

6 | C102 | Base plate under concentric compression and shear

7 | C103 | Fatigue of a stainless steel hollow-section chord

8 | C104 | Steel sub-grades for resistance to brittle fracture

9 | C093 | Three-dimensional loading of two fillet-weld groups

10 | C105 | Base plate under compression and moment


Table 2


Property | Value

Overall depth and flange width | 349.0 and 125.4 mm

Web and flange thickness | 6.0 and 8.5 mm

Root radius and clear web depth | 10.2 and 311.6 mm

Minor-axis radius of gyration | 25.8 mm

Minor-axis second moment, Iz | 2.80 × 10⁶ mm⁴

Warping constant, Iw | 8.10 × 10¹⁰ mm⁶

Torsion constant, It | 8.79 × 10⁴ mm⁴

Major-axis plastic modulus | 543 × 10³ mm³

Torsional index, X | 42.1


Table 3


Quantity | Situation 1 | Situation 2

Compression Nc | 2000.0 kN | 350.0 kN

Moment MEd | 350.0 kNm | 350.0 kNm

Anchor-line tension T | (350000 − 2000 × 147.9)/372.9 = 145.35 kN | (350000 − 350 × 147.9)/372.9 = 799.77 kN

Bearing compression C | 2145.35 kN | 1149.77 kN


Table 4


Terms for each field | Critical multiplier | Critical moment

8 | 1.535658 | 175.526 kNm

16 | 1.534621 | 175.407 kNm

32 | 1.534489 | 175.392 kNm

64 | 1.534472 | 175.390 kNm


Table 5


Parameter | Left segment | Right segment

End-moment ratio ψ | −93.7/114.3 = −0.81977 | −111.4/114.3 = −0.97463

Interpolated C1 | 2.56442 | 2.55203

Mcr = C1 × 684.81 | 1756.16 kNm | 1747.68 kNm

Slenderness √(465.05/Mcr) | 0.51460 | 0.51584

PhiLT | 0.68589 | 0.68674

ChiLT | 0.87769 | 0.87713

Mb,Rd = ChiLT × 465.05 | 408.17 kNm | 407.91 kNm

Utilization 114.3/Mb,Rd | 0.2800 | 0.2802


Table 6


Quantity | Major axis y | Minor axis z

Lcr | 6000 mm | 3000 mm

Ncr | π² × 210000 × 163 × 10⁶ / 6000² = 9384.35 kN | π² × 210000 × 10.4 × 10⁶ / 3000² = 2395.02 kN

Slenderness | √(2496.79/9384.35) = 0.51581 | √(2496.79/2395.02) = 1.02103

Phi | 0.66619 | 1.16082

Chi | 0.91929 | 0.58374

Nb,Rd = Chi × 2496.79 | 2295.28 kN | 1457.47 kN

NEd/Nb,Rd | 0.12199 | 0.19211


Table 7


Geometric condition | Numerical check

Thickness ratio | t0/ti = 4/2 = 2.0

Chord and brace thickness | 4 and 2 mm, both at most 8 mm

Width ratio | bi/b0 = 30/50 = 0.60, within 0.4 to 1.0

Chord width/thickness | b0/t0 = 12.5; multiplied by t0/ti gives 25, at the Table 8.7 limit

Chord dimensions | b0 = h0 = 50 mm, below the tabulated size limits

Gap bounds | 0.5(50 − 30) = 10 ≤ g = 11 ≤ 1.1(50 − 30) = 22 mm

Additional gap condition | g = 11 ≥ 2t0 = 8 mm


Table 8


Nominal range | Design range | Applied cycles | Endurance Ni | Damage ni/Ni

100 N/mm² | 150 N/mm² | 10,000 | 2 × 10⁶(71/150)⁵ = 47,518.8 | 0.21044

70 N/mm² | 105 N/mm² | 100,000 | 2 × 10⁶(71/105)⁵ = 282,732.2 | 0.35369

40 N/mm² | 60 N/mm² | 1,000,000 | 2 × 10⁶(71/60)⁵ = 4,640,507.6 | 0.21549


Table 9


Parameter | Adopted value and basis

Minimum ambient temperature | −15°C, PD Table 3 external-building basis

Radiant-loss adjustment | 0°C, explicitly no radiation loss

Detail adjustment | 0°C, welded moderate, UK NA.2.1.1.2

Gross stress concentration | 0°C, kf = 1

Strain-rate adjustment | 0°C, reference strain rate specified

Cold-forming adjustment | 0°C, no cold forming

Applied stress ratio | Beam 0.50725, column ≤ 0


Table 10


Component and table column | S355JR limit | S355J0 limit | Actual thickness

Beam flange, moderate, stress ≥ 0.5fy | 12.5 mm | 37.5 mm | 19.6 mm

Column flange, moderate, stress ≤ 0 | 22.5 mm | 67.5 mm | 31.4 mm


Table 11


Point | y, mm | z, mm | qx, N/mm | qy, N/mm | qz, N/mm

Upper vertical-run junction | −51.042 | −125 | 39.762 | 746.673 | −44.683

Upper free end | 123.958 | −125 | −242.324 | 746.673 | 965.659

Lower vertical-run junction | −51.042 | 125 | 91.455 | −696.673 | −44.683

Lower free end | 123.958 | 125 | −190.632 | −696.673 | 965.659


Table 12


Location and run | Equivalent-stress numerator, N/mm

Upper junction, horizontal run | 1297.409

Upper free end, horizontal run | 2030.517

Lower junction, horizontal run | 1218.586

Lower free end, horizontal run | 1939.563

Upper junction, vertical run | 1087.920

Lower junction, vertical run | 1058.703