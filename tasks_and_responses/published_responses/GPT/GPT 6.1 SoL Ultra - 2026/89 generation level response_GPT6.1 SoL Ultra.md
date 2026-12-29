[p1] Generation Level Responses

[p2] GPT 6.1 SoL Ultra

[p3] 89 steel design case responses

[p4] Case index

[p5] C001 Beam with bottom flange end restraints

[p6] 1 Design route and section properties

[p7] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.

[p8] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p9] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p11] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p14] Both elements are Class 1 in major-axis bending. Use  mm³. The cross-section bending resistance is  kNm.

[p15] 2 Design bending moment

[p17] 3 Load suspended from the bottom flange

[p18] P360, Section 3.3, gives  for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken.  is the central-point-load coefficient in P363, Note 8.1(b).

[p20] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives ,  and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].

[p21] Here , so use curve b, .  mm³. Adopt  and  mm.

[p22] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].

[p35] 4 Load applied to the top flange

[p36] For the same positive connection, P360 gives  for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.

[p38] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives ,  and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].

[p39] Here , so use curve b, .  mm³. Adopt  and  mm.

[p40] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].

[p54] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

[p55] C005 Fully restrained beam with unstiffened end bearings

[p56] 1 Actions and design effects

[p57] Adopt the single fundamental combination in BS EN 1990, 6.4.3.2, Eq. (6.10), with the UK NA Table NA.A1.2(B) factors:  [R3]. The two variable components act together, as specified, so neither is reduced as an independent accompanying action. This is the permitted single-equation route; the alternative pair (6.10a)/(6.10b) is not used.

[p62] 2 Properties and classification

[p63] The adopted section is 533 × 210 × 92 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p64] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p66] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p69] The section is Class 1 in bending. Full lateral restraint is a supplied condition, so no LTB reduction is required under 6.3.2.1(2).

[p70] 3 Cross section shear and bending

[p71] BS EN 1993-1-1, 6.2.6(6), Eq. (6.23), refers slender webs to BS EN 1993-1-5. Adopt  from the latter standard’s UK NA.2.4 [R1, R5].

[p73] A separate shear-buckling calculation is therefore unnecessary. For the rolled I section, use 6.2.6(3)(a); the shear area is also checked against its minimum [R1].

[p78] Shear resistance is adequate. No reduction of bending resistance for shear is needed under 6.2.8(2); for a beam-column, the same low-shear condition applies through 6.2.10(2) [R1].

[p81] 4 End web resistance to transverse force

[p82] Use BS EN 1993-1-5, Section 6, Figure 6.1 type (c), for an unstiffened end bearing with  mm and . There are no longitudinal stiffeners. The flange is laterally restrained. Apply Eqs. (6.1) to (6.5) and (6.10) to (6.13), with  [R5]. P363 Note 9.1, pp. A-28 to A-29, clarifies that the least of all three loaded-length expressions is used [R4].

[p87] The  choice is checked for consistency. With , the three candidate lengths are 223.229, 120.863 and 121.015 mm. Thus  mm and . The zero- branch is inconsistent and must be replaced.

[p94] Equation (6.11), represented by , governs. The two end-bearing candidates are very close, so neither may be omitted.

[p99] The local support moment is zero in the adopted simply supported model, so the support transverse-force and bending interaction in EN 1993-1-5, 7.2, is not governing. The specified check concerns the 50 mm end bearings; the 75 mm mid-span bearing must not be substituted into this calculation.

[p100] 5 Serviceability

[p101] Use the specified variable-actions-only deflection and  limit. The UDL and point load occur together with unit SLS factors. For a simply supported Euler–Bernoulli beam, superpose  and ; these follow from elastic beam curvature . The prescribed omission of construction-stage permanent deflection is retained.

[p105] 6 Independent resistance table checks

[p106] P363, S275 tables, pp. C-80 and C-137, gives  kNm,  kN and  kN at  mm,  [R4]. These are direct table readings, not values generated by the preceding calculation.

[p108] Conclusion. The adopted beam satisfies the requested shear, bending, unstiffened end-bearing and variable-load deflection checks. The governing requested resistance utilisation is approximately 0.854.

[p109] C007 Beam restrained at its supports and load positions

[p110] 1 Actions and internal forces

[p111] Use BS EN 1990 Eq. (6.10) and UK NA Table NA.A1.2(B), as in C005. Both variable point loads act together [R3]. The specified permanent UDL already includes the adopted self-weight loading.

[p120] The shear changes sign at B, so the maximum sagging moment is 396.450 kNm at B. The maximum absolute shear is 138.225 kN at A. The sums of reactions and applied forces both equal  kN.

[p121] 2 Governing segment and section properties

[p122] All three restraint spacings are 3.0 m. Segment B–C sustains the highest moment over its full length and is the critical segment for the actual moment distribution. As a transparent conservative choice, use  for every 3.0 m segment, with  as specified. This uniform-moment envelope also verifies A–B and C–D; no favourable moment-gradient coefficient is needed [R4, Note 8.1(b)].

[p123] The adopted section is 457 × 191 × 82 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p124] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p126] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p129] The section is Class 1 in bending. Here  mm remains in the 275 N/mm² strength band; it is not in the greater-than-16 mm band.

[p130] 3 Cross section resistance

[p131] BS EN 1993-1-1, 6.2.6(6), Eq. (6.23), refers slender webs to BS EN 1993-1-5. Adopt  from the latter standard’s UK NA.2.4 [R1, R5].

[p133] A separate shear-buckling calculation is therefore unnecessary. For the rolled I section, use 6.2.6(3)(a); the shear area is also checked against its minimum [R1].

[p138] Shear resistance is adequate. No reduction of bending resistance for shear is needed under 6.2.8(2); for a beam-column, the same low-shear condition applies through 6.2.10(2) [R1].

[p141] 4 Lateral torsional buckling

[p142] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives ,  and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].

[p143] Here , so use curve c, .  mm³. Adopt  and  mm.

[p144] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].

[p157] All values are below 1.0. A–B and B–C tie only under the deliberately common uniform-moment envelope; their actual moment diagrams are different.

[p158] 5 Transverse force applicability

[p159] The secondary beams transmit their loads through web connections, and the primary beam has flexible end plates at the columns. There is no supplied concentrated force entering through the flange as a stiff bearing. Accordingly, an EN 1993-1-5 Section 6 flange patch-loading check is not triggered by this connection model. The actual end-plate, bolt, weld and connected-web resistances remain connection checks; their details are not supplied. This interpretation does not assume that a flange bearing is present.

[p160] 6 Independent resistance table checks

[p161] P363 S275, p. C-83, gives  kNm and  kNm for  m and . Page C-138 gives  kN [R4].

[p163] Conclusion. The beam satisfies the required cross-section and LTB checks. The conservative segment buckling utilisation is approximately 0.943. A separate flange-bearing check is unnecessary for the stated web-load-transfer arrangement.

[p164] C009 Eccentrically loaded beam under bending and torsion

[p165] 1 Prescribed model and actions

[p166] Use the prescribed two-flange bending model, with torsion resisted by opposite lateral forces in the flanges. Neglect St Venant stiffness and the small rotated-axis bending component, as directed. This is a simplified assessment, not the separate rigorous torsional method in P385. Ends restrain twist, allow warping and are simply supported for bending; the mid-span load supplies no lateral restraint.

[p167] For ULS use BS EN 1990 Eq. (6.10), and for serviceability use the characteristic loads [R3].

[p170] The adopted section is 254 × 254 × 89 UKC in S275. Dimensions and gross properties are from SCI P363, pp. B-8 and B-9, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p171] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p173] The flange thickness is 17.3 mm, so use the lower section yield strength 265 N/mm². The flange-centroid spacing is  mm.

[p177] The two lateral forces are equal and opposite, separated by 243 mm. Their resultant transverse force is zero and their couple is exactly the applied torque. Self-weight acts through the member centreline and contributes no torque.

[p178] 2 Design effects and buckling length

[p183] The equivalent  is a resistance-bookkeeping quantity for the two opposite flange moments; it is not a net global minor-axis moment. Use  mm because there is no intermediate restraint.

[p184] 3 Serviceability twist

[p185] Treat each flange as a simply supported rectangular beam with weak-axis inertia . The flange displacements are opposite, so the relative displacement is twice the individual displacement. These expressions follow directly from elastic beam deflection and the small-rotation geometry of the prescribed flange model.

[p189] SCI P385, Section 3.4.1, p. 25, discusses a suggested 2° rotation limit [R7]. It is guidance, not a universal Eurocode limit. Using that suggested criterion:

[p191] The simplified serviceability twist check is not satisfied. No vertical deflection or separate rigorous torsional calculation is undertaken, in accordance with the task scope.

[p192] 4 Classification and cross section resistance

[p193] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p196] The section is Class 1 in major-axis bending. The compressed flange check is conservative for its nonuniform longitudinal stress under the additional flange bending.

[p197] BS EN 1993-1-1, 6.2.6(6), Eq. (6.23), refers slender webs to BS EN 1993-1-5. Adopt  from the latter standard’s UK NA.2.4 [R1, R5].

[p199] A separate shear-buckling calculation is therefore unnecessary. For the rolled I section, use 6.2.6(3)(a); the shear area is also checked against its minimum [R1].

[p204] Shear resistance is adequate. No reduction of bending resistance for shear is needed under 6.2.8(2); for a beam-column, the same low-shear condition applies through 6.2.10(2) [R1].

[p207] The lateral flange shear is also small. The individual flange area is  mm²; its plastic shear resistance is  kN. Thus . No high-shear reduction is necessary in the flange model.

[p208] 5 LTB by simplified slenderness

[p209] Use P360 Section 2.3, Eqs. (2.21) and (2.24), the simplified slenderness route based on NCCI SN002 [R6]. Adopt the conservative rolled-section parameter , ,  and . The latter avoids relying on an exact coefficient for the point-load-plus-UDL diagram. Bottom-flange loading is not destabilizing; no stabilizing benefit is used.

[p214] For , use rolled curve b, , with UK  and . The following evaluates the reduction directly from the simplified slenderness; an independent  calculation is not part of this route [R1, R2].

[p222] 6 Combined bending and torsion

[p223] Apply a conservative linear interaction of the major-axis moment and the equivalent flange-bending demand. BS EN 1993-1-1, 6.2.9.1(6), permits unity exponents; here the fictitious minor-axis term implements the prescribed flange model. The full minor-axis plastic resistance is  kNm, corresponding approximately to 76.188 kNm per flange [R1].

[p225] For the member checks use 6.3.3, Eqs. (6.61) and (6.62), with  and Annex B. Conservatively adopt . Therefore , ,  and  for the Class 1 open-section model [R1].

[p228] Conclusion. The prescribed simplified model satisfies the cross-section and member strength checks, but the serviceability rotation is 2.284°, above the cited suggested 2° limit. The beam therefore cannot be accepted against all the requested criteria without resolving the rotation requirement or changing the arrangement.

[p229] C011 Pin ended column in S355

[p230] 1 Properties and compression classification

[p231] Verify the specified 6.0 m column for  kN. Both flexural axes are pin-ended and unrestrained between the ends. Use the EC3 major/minor-axis convention rather than inferring axis strength from how the section is drawn on the page.

[p232] The adopted section is 356 × 368 × 129 UKC in S355. Dimensions and gross properties are from SCI P363, pp. B-8 and B-9, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p233] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p235] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p238] The flange is Class 3:  exceeds the Class 2 limit 8.253 but is below the Class 3 limit 11.555. The uniformly compressed web is Class 2. The section is therefore Class 3 in compression, for which the gross area remains effective. The strength is 345 N/mm² because  mm.

[p239] 2 Cross section compression

[p242] This is BS EN 1993-1-1, 6.2.4(2), Eq. (6.10), using  [R1, R2].

[p243] 3 Flexural buckling

[p244] Take  mm. Since  and  mm, Table 6.2 assigns curve b about y–y and curve c about z–z [R1].

[p245] Use BS EN 1993-1-1, 6.3.1.1 to 6.3.1.3, Eqs. (6.46) to (6.50) and Tables 6.1 and 6.2 [R1]. Euler forces use gross second moments of area. The reductions are

[p248] Buckling about y–y. Adopt  mm, curve b, .

[p254] Buckling about z–z. Adopt  mm, curve c, .

[p261] 4 Torsional buckling

[p262] No intermediate torsional restraint is given, so adopt  mm. The end-restraint model holds the section against twist while allowing warping; this is the standard torsional model behind the P363 compression tables.

[p263] For a doubly symmetric section, the centroid and shear centre coincide. Flexure and torsion are uncoupled; no separate coupled flexural-torsional mode is lower than the separate flexural and torsional modes. Use BS EN 1993-1-1, 6.3.1.4, the minor-axis buckling curve for torsion, and the elastic force in SCI P363, Note 6.1(ii), p. A-15 [R1, R4]. The model assumes end twist restraint and free warping; no rotational fixity is credited.

[p273] 5 Independent resistance table checks

[p274] P363 S355, p. D-198, gives  kN. Its compression table, p. D-11, at 6.0 m gives ,  and  kN [R4].

[p276] Conclusion. The specified column satisfies compression and the separate flexural and torsional buckling checks. Minor-axis flexural buckling governs, with utilisation approximately 0.954.

[p277] C012 Column with a mid height lateral and torsional tie

[p278] 1 Properties and compression classification

[p279] Verify  kN. The end restraints prevent translation but permit end rotation. The supplied intermediate tie restrains minor-axis buckling and twist, but gives no major-axis positional restraint.

[p280] The adopted section is 305 × 305 × 97 UKC in S275. Dimensions and gross properties are from SCI P363, pp. B-8 and B-9, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p281] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p283] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p286] The flange has  and , so it is Class 2. The web is Class 1 under uniform compression. The section is Class 2. Use the gross area for resistance and all three stability modes.

[p287] 2 Cross section compression

[p289] Use BS EN 1993-1-1, 6.2.4(2), and UK NA.2.15 [R1, R2].

[p290] 3 Axis specific flexural buckling

[p292] The tie does not shorten the major-axis buckling length. Rotational fixity is not credited at the tie. Since , use curve b about y–y and curve c about z–z under Table 6.2 [R1].

[p293] Use BS EN 1993-1-1, 6.3.1.1 to 6.3.1.3, Eqs. (6.46) to (6.50) and Tables 6.1 and 6.2 [R1]. Euler forces use gross second moments of area. The reductions are

[p296] Buckling about y–y. Adopt  mm, curve b, .

[p302] Buckling about z–z. Adopt  mm, curve c, .

[p309] 4 Torsional buckling

[p310] The supplied torsional restraint at mid-height divides the member into two 3.0 m torsional segments. Adopt  mm, with free warping at the restraint locations; no extra warping fixity is assumed.

[p311] For a doubly symmetric section, the centroid and shear centre coincide. Flexure and torsion are uncoupled; no separate coupled flexural-torsional mode is lower than the separate flexural and torsional modes. Use BS EN 1993-1-1, 6.3.1.4, the minor-axis buckling curve for torsion, and the elastic force in SCI P363, Note 6.1(ii), p. A-15 [R1, R4]. The model assumes end twist restraint and free warping; no rotational fixity is credited.

[p321] 5 Independent resistance table checks

[p322] P363 S275, p. C-200, gives  kN. On p. C-12, read the y–y value at 6.0 m and the z–z and torsional values at 3.0 m: 2970, 2950 and 2980 kN respectively [R4].

[p324] Conclusion. The section satisfies all required compression checks. Minor-axis flexural buckling governs at approximately 0.967 utilisation. This result relies on the explicitly supplied lateral and torsional effectiveness of the mid-height tie.

[p325] C013 Column under compression and biaxial bending

[p326] 1 Actions and adopted route

[p327] Use the supplied ULS actions without refactoring:  kN,  kNm and  kNm. Each moment varies linearly from zero at one end to its stated maximum at the other. Both flexural buckling lengths are 5000 mm. Adopt the Class 1 plastic cross-section route and the two member interaction equations with Annex B Method 2, permitted by UK NA.2.21 [R1, R2]. For LTB take a 5000 mm end-fork, free-warping model, consistent with the specified isolated-member buckling lengths.

[p328] 2 Properties and classification

[p329] The adopted section is 203 × 203 × 46 UKC in S275. Dimensions and gross properties are from SCI P363, pp. B-8 and B-9, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p330] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p332] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p335] Both flange and web are Class 1 even under uniform compression. This bounds their classification under the stated biaxial bending and compression. Use ; no net-section holes are specified.

[p336] 3 Cross section resistance

[p339] The axial force exceeds  kN, so the major-axis axial-force exemption in 6.2.9.1(4) is unavailable. It also exceeds  kN, so the minor-axis exemption is unavailable [R1].

[p343] These are Eqs. (6.36) and (6.38), with . For Eq. (6.41), use the I-section exponents  and  [R1].

[p345] 4 Flexural buckling resistances

[p346] The section has , giving flexural curves b and c about y–y and z–z respectively. Both effective lengths are 5000 mm [R1, Table 6.2].

[p347] Use BS EN 1993-1-1, 6.3.1.1 to 6.3.1.3, Eqs. (6.46) to (6.50) and Tables 6.1 and 6.2 [R1]. Euler forces use gross second moments of area. The reductions are

[p350] Buckling about y–y. Adopt  mm, curve b, .

[p356] Buckling about z–z. Adopt  mm, curve c, .

[p362] 5 Major axis LTB resistance

[p363] For the linear zero-to-maximum moment diagram,  and  from P363, Note 8.1(b), p. A-25 [R4].

[p364] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives ,  and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].

[p365] Here , so use curve b, .  mm³. Adopt  and  mm.

[p366] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].

[p378] 6 Annex B interaction factors and member checks

[p380] Use Table B.3 for these moment factors and Table B.2 for an open section susceptible to torsional deformation; Table B.2 refers ,  and  to Table B.1 [R1].

[p386] The special  branch does not apply. The lower bound on  and the upper bound on  are active. There is no effective-centroid shift for this Class 1 section.

[p389] Conclusion. The specified section satisfies both the plastic cross-section check and the two member interaction equations. The minor-axis interaction governs, with utilisation 0.963; the small minor-axis moment must be retained.

[p390] C014 Beam column with a restraint at mid span

[p391] 1 Actions and bending envelope

[p392] The supplied loads are already ULS design actions:  kN at mid-span,  kN/m and  kN. The 6.0 m beam is pin-ended in both flexural planes, with lateral and torsional restraint at B. The secondary beam is not treated as an additional vertical support.

[p395] Over the left 3.0 m segment, with  in metres, . The right segment is its mirror. For member stability, use the conservative straight-line envelope , giving a peak of 154.2 kNm. This deliberately increases the stability-check demand while permitting the traceable triangular-diagram coefficient . Cross-section checks retain the actual 146.1 kNm.

[p396] 2 Section properties and local classification

[p397] The adopted section is 457 × 191 × 67 UKB in S355. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p398] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p401] The flange is Class 1. At the maximum-moment section, first test the plastic web stress pattern using the compressed fraction  in Table 5.2 [R1].

[p405] The web is not Class 1 or 2 at the stated compression. At the actual elastic stress distribution:

[p410] The maximum-moment section is Class 3 under the actual combined stress state. However, near a zero-moment end the web is uniformly compressed and is Class 4, since . To cover the whole member without assuming that the mid-span classification applies everywhere, adopt the conservative Class 4 effective-area route for compression, with elastic bending properties. This is a selected conservative verification route, not a change to the supplied section.

[p411] 3 Effective compression area

[p412] Use BS EN 1993-1-5, 4.4(2), Eqs. (4.2) and (4.3), and Table 4.1, for an unstiffened internal web in uniform compression: ,  [R5]. The flanges remain fully effective. The removed central web strip is symmetric, so .

[p417] P363, the S355 effective-area row on printed p. B-63, independently gives 77.2 cm², consistent with the derived 77.164 cm² [R4]. Under pure major-axis bending the web satisfies the Class 1 limit , so no effective-width reduction of the elastic bending modulus is necessary. Conservatively use  mm³ and  kNm, rather than plastic bending resistance.

[p418] 4 Shear and combined cross section resistance

[p419] BS EN 1993-1-1, 6.2.6(6), Eq. (6.23), refers slender webs to BS EN 1993-1-5. Adopt  from the latter standard’s UK NA.2.4 [R1, R5].

[p421] A separate shear-buckling calculation is therefore unnecessary. For the rolled I section, use 6.2.6(3)(a); the shear area is also checked against its minimum [R1].

[p426] Shear resistance is adequate. No reduction of bending resistance for shear is needed under 6.2.8(2); for a beam-column, the same low-shear condition applies through 6.2.10(2) [R1].

[p427] Use the conservative separated effective-area and elastic-bending check of BS EN 1993-1-1, 6.2.9.3(2), Eq. (6.44), with zero centroid shift and no minor-axis moment [R1].

[p429] At the ends the bending term is zero. Therefore this envelope also verifies the zero-moment Class 4 sections. The low shear utilisation permits omission of a shear-related bending reduction.

[p430] 5 Flexural buckling with effective area

[p431] Use  mm and  mm. The mid-span lateral restraint does not halve the major-axis buckling length. As  and  mm, use flexural curve a about y–y and curve b about z–z. For the conservative Class 4 route, use  in slenderness and resistance; use gross  and  for Euler forces [R1, 6.3.1.3].

[p432] Use BS EN 1993-1-1, 6.3.1.1 to 6.3.1.3, Eqs. (6.46) to (6.50) and Tables 6.1 and 6.2 [R1]. Euler forces use gross second moments of area. The reductions are

[p435] Buckling about y–y. Adopt  mm, curve a, .

[p441] Buckling about z–z. Adopt  mm, curve b, .

[p447] 6 LTB of the member stability envelope

[p448] Each 3.0 m segment is idealised with end fork restraint and free warping. The end pins are interpreted as compatible with the isolated-member fork model in 6.3.3(2), Note 1. The conservative linear envelope defined above has zero end moment at A or C and 154.2 kNm at B. Hence  from P363, Note 8.1(b), and  from Table B.3 [R1, R4].

[p449] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives ,  and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].

[p450] Here , so use curve c, .  mm³. Adopt  and  mm.

[p451] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].

[p463] 7 Member interaction

[p464] Use Annex B Method 2, Tables B.1 and B.2, with elastic properties for Class 4. Adopt  conservatively over the full 6 m bending envelope, and  for each linear 3 m segment. There is no minor-axis moment, so the  and  terms vanish. The member is susceptible to torsional deformation between restraints; do not set  [R1, R2 NA.2.21].

[p470] Conclusion. The beam-column satisfies the specified checks under the stated effective restraints. The conservative effective-area and increased-moment envelope gives a governing member utilisation of 0.919. This route explicitly covers the slender web at the low-moment portions of the member.

[p471] C015 Lower storey column in simple construction

[p472] 1 Compression and eccentric connection moments

[p473] Use the supplied ULS reactions directly. The axial force from the specified reaction set is

[p475] For simple construction, take the reaction line 100 mm beyond the connected column face, following SCI P362, 6.3.4(4) [R8]. Beam 2 is connected to a flange face and causes major-axis bending; beams 1 and 3 are connected to opposite web faces and their unequal reactions cause minor-axis bending.

[p480] Distribute these nominal eccentricity moments in proportion to  for the adjacent storey lengths, using the simple-construction convention explained by SCI in its May 2012 technical note [R9]. The section is the same above and below level 2, so ; an equal split is not adopted. The pin at level 1 makes the lower-storey moment diagram linear to zero at the base.

[p483] 2 Properties and classification

[p484] The adopted section is 203 × 203 × 46 UKC in S275. Dimensions and gross properties are from SCI P363, pp. B-8 and B-9, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.

[p485] Use  N/mm² for the section, governed by its thickest element,  mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].

[p487] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.

[p490] Both elements are Class 1 under full compression, so the cross-section is also Class 1 for the stated combined actions. The required factors are  [R2, NA.2.15].

[p491] 3 Applicability of the simple construction criterion

[p492] Use NCCI SN048b-EN-GB, Section 1 and Section 2.2.5, as presented in P362, 6.3.4 [R8, R10]. The member is hot rolled, doubly symmetric, Class 1, laterally restrained at each floor in both directions and unrestrained between floors. Both moment diagrams are linear. Because the base is a true pin, ; the alternative axial criterion  must be checked. The double-curvature condition  is not claimed.

[p493] 4 Axial member resistances

[p494] Take the floor-to-floor buckling length as 5000 mm about both axes. No beneficial continuity reduction is claimed. Flexural curves b and c follow Table 6.2 [R1].

[p495] Use BS EN 1993-1-1, 6.3.1.1 to 6.3.1.3, Eqs. (6.46) to (6.50) and Tables 6.1 and 6.2 [R1]. Euler forces use gross second moments of area. The reductions are

[p498] Buckling about y–y. Adopt  mm, curve b, .

[p504] Buckling about z–z. Adopt  mm, curve c, .

[p511] The pinned-base applicability condition is satisfied. This is a ratio to major-axis buckling resistance, not to the squash resistance.

[p512] 5 Major and minor axis bending resistances

[p513] The lower-storey major-axis moment diagram is triangular, giving . Use the full 5000 mm restraint length and the rolled-section route [R4, Note 8.1(b)].

[p514] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives ,  and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].

[p515] Here , so use curve b, .  mm³. Adopt  and  mm.

[p516] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].

[p529] 6 Simplified member interaction

[p530] The SN048 simple-construction equation uses the lower axial buckling resistance and a 1.5 multiplier on the minor-axis bending term [R10].

[p533] For completeness, the conservative cross-section interaction of 6.2.1(7), Eq. (6.2), is .

[p534] 7 Independent tabulated verification

[p535] P363 S275, p. C-13, gives 1310 kN about y–y and 762 kN about z–z at 5.0 m. Page C-98 gives  kNm for 5.0 m and , and  kNm [R4].

[p538] The prescribed force set has been used without inventing further floor loads. If the lower-storey column self-weight is excluded from that set, the listed mass 46.1 kg/m gives an additional ULS compression of  kN. Including it raises the calculated interaction by , to 0.86449; the conclusion is unchanged.

[p539] Conclusion. The specified column satisfies the simple-construction applicability condition and the compression-plus-biaxial-bending interaction. The direct and tabulated routes give utilisations of approximately 0.861 and 0.862 respectively.

[p540] C017 Partial depth end plate connection under tying force

[p541] 1 Geometry materials and resistance table

[p542] Verify the 175 kN tying action independently of the normal vertical-shear connection design, as required by SCI P358, Section 4.4 [R11]. The beam is 406 × 178 × 74 UKB and the supporting column is 305 × 305 × 137 UKC, both S275. The end plate is 150 mm wide and 10 mm thick, with two lines of four M20 grade 8.8 bolts at 90 mm gauge and 70 mm pitch. Use 6 mm leg fillet welds to the beam web, on both sides.

[p544] Use standard 22 mm bolt holes from P358 Figure 4.5. P363 pp. B-4 and B-8 gives beam web  mm, column web  mm and column clear web depth  mm [R4]. For the P358 accidental tying model, use  N/mm² for S275,  N/mm² for grade 8.8 bolts,  mm² for M20, and ; see P358 Section 4.4, Check 11 and Appendix G material/bolt tables [R11]. The tying factor is not the normal persistent bolt-resistance factor.

[p545] P358 Table G.4, p. T-13, lists 381 kN for the supported-beam side with this beam, 150 × 10 × 290 mm plate, four bolt rows, 90 mm gauge and 6 mm welds. Table G.1, Note 6, states that it covers Checks 11–13: plate/bolts, supported beam web and welds. It does not include the supporting column web [R11].

[p547] 2 Plate and bolts using the three T stub modes

[p548] Use P358 Section 4.5, Check 11, p. 26. No washers are credited. For an explicit conservative head-contact dimension take  mm, the minimum across-corners dimension for an M20 ISO 4014 grade B hexagon head; the ISO 4014:2011 table is also reproduced in the manufacturer data identified in R12. Thus  mm. The independent calculation using this minimum head dimension gives a resistance slightly below the tabulated 381 kN.

[p557] The non-countersunk bolt coefficient is . Sum over all eight bolts, not four bolt rows.

[p565] Mode 1, plate yielding with prying, governs. All three modes satisfy 175 kN.

[p566] 3 Supported beam web

[p567] Use P358 Check 12, p. 27 [R11]. The plate height controls the web tie area.

[p570] 4 Full strength web weld criterion

[p571] P358 Check 2, p. 16, requires effective throat  for an S275 supported beam. Check 13, p. 28, confirms that a weld meeting this full-strength rule is adequate for tying [R11].

[p573] Since 4.20 mm exceeds 3.80 mm, the specified double-sided welds satisfy the full-strength criterion. The factor 0.7 is the P358 throat conversion; 6 mm is a leg size, not a throat size.

[p574] 5 Supporting column web

[p575] Use P358 Check 14, p. 29, for a single-sided connection to an I-section column web [R11]. The 1.5 coefficient in the yield-line expression includes the P358 allowance for column axial compression. It must not be omitted or confused with a load factor.

[p579] Here  is a plastic moment per unit yield-line length, with units Nmm/mm = N; it is not the plate T-stub moment in kNm.

[p584] Conclusion. The connection satisfies the specified 175 kN tying check. Plate T-stub Mode 1 governs at approximately 380 kN. The separate column-web resistance is adequate; the 381 kN supported-side table value alone would not have established that.

[p585] C019 Full depth end plate under vertical shear

[p586] 1 Resistance table and geometry

[p587] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.

[p588] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam , , , , ,  mm²; the column has  and clear web depth . Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and . Its side edges are .

[p589] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires ,  and . The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.

[p590] 2 Full strength beam web weld

[p592] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.

[p593] 3 Supported beam web shear

[p594] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.

[p598] 4 Bolts in shear and bearing

[p599] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].

[p606] 5 Supporting column web

[p607] For P358 Check 10, p. 88 [R1], the force is  kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so  and . This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.

[p613] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

[p614] C020 Full depth end plate under tying force

[p615] 1 Table selection and scope

[p616] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.

[p617] 2 T stub geometry and effective lengths

[p618] Use , , , four rows at heights 90, 160, 230 and 300, and  as established from P363 [R4]. From P358 Check 11, pp. 90–91,  and the weld-root lever arms are

[p623] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are

[p626] The last expression applies below ; above it, use the straight branch . Solving gives  on the curved branch and  on the straight branch.

[p632] The effective-length method is applicable. P358 Check 1 also requires  for plastic redistribution:  mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners  mm [R7], hence  mm.

[p633] 3 Three plate and bolt modes

[p637] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].

[p642] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.

[p643] 4 Supported beam web

[p644] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.

[p646] 5 Flange welds

[p647] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use  and effective length  for each of the two welds on one flange.

[p651] 6 Supporting column web

[p652] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with  and  [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.

[p660] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

[p661] C022 Fin plate to a column web under tying force

[p662] 1 Geometry and detailing

[p663] The design tie is 175 kN. Use P358 Section 5.5 Checks 1 and 11–14 [R1]. The plate height is ; the separate 50 mm dimension positions its top below the beam and is not added to its height. Plate width 100 gives horizontal edges 50 each. Use , four M20 8.8 bolts, 22 holes and double continuous 8 mm leg welds to the column web. The beam web thickness is 9.5; the column web is 13.8, with  [R4].

[p665] This satisfies the P358 fin-height recommendation and full strength weld criterion, Check 8, p. 127. Check 13, p. 132, accepts that weld for tying. Edges 40 and 50 exceed ; pitch 70 exceeds  under EN 1993-1-8 Table 3.3 [R2]. The 40 mm vertical end distance equals the usual  recommendation in P358. Treat the beam as unnotched; for web tying use only the plate height and a conservative 40 mm vertical end distance, although the stated 50 mm offset gives more material above the bolts. The horizontal web edge distance is the supplied 40 mm.

[p666] 2 Fin plate and bolt group

[p667] For tying use P358 Section 5.5, Checks 11 and 12, pp. 130–131 [R1]. Check both block-tearing patterns and net rupture. With  bolt rows,  lines, pitch 70 and hole diameter 22, define  for one line and  for two lines. The block areas are

[p672] Use the smaller block result and net rupture. Bearing follows BS EN 1993-1-8 Table 3.4 with  for this accidental action: . Here . For one line ; for two lines also include . The sum of bolt shear resistances is .

[p673] Areas are in mm² and resistances are in kN. Case 2 areas and net areas are given in the calculation immediately following the table.

[p679] 3 Supported beam web

[p683] 4 Supporting column web

[p684] Use the fin-plate yield-line model in P358 Check 14, p. 133 [R1], rather than the end-plate model. The loaded width includes the plate and both weld legs.

[p691] Conclusion. The 175 kN tying force is resisted. The supporting column web governs at 411.68 kN, with adequate fin plate, bolts, supported web and specified welds.

[p692] C024 Fin plate connections to a CHS column

[p693] 1 Geometry and independent load cases

[p694] Check the left connection at 200 kN shear and separately 200 kN tying; check the right at 300 kN shear and separately 300 kN tying. Do not add tying and ordinary shear in one load combination. The column is 244.5 × 12.5 CHS in S355; both plates and beams are S275. Use P358 Section 5.5 [R1]. Interpret each 50 mm dimension as the distance from the CHS tangent connection line to the nearest bolt line. With the 10 mm beam-end gap, the nearest web edge distance is .

[p695] The plate heights are  and . Both exceed : 247.68 and 319.86. Edge and pitch minima 26.4, 48.4 and 52.8 mm are satisfied. The first-bolt projection , so both are short fin plates under P358 Check 1. The two-line group eccentricity is . Adopt unnotched beam ends because no notches are shown.

[p696] 2 Shear resistance of bolts and connected material

[p697] P358 Check 2, pp. 115–117 [R1], includes . For a single line, , . For two lines, use the polar bolt-group quantity , as defined in the publication:

[p705] For directional bearing, calculate  and  per bolt under EN 1993-1-8 Table 3.4 [R2]. For vertical loading . The plate  is 2.5 on the left and  on the right; the beam web has the same right value. For horizontal loading , with  for the left plate,  for the left web, and the additional  pitch limit for the right connection.

[p708] All four directional bearing group resistances exceed their respective 200 or 300 kN action. The table applies the same displayed equation to each set of per-bolt values.

[p709] 3 Plate and supported web under shear

[p710] Use P358 Checks 3 and 4, pp. 118–123 [R1]. For the fin plate, compare reduced gross shear, net shear and eccentric block tearing:

[p715] The beam shear areas from P363 [R4] are obtained as in C019: left 4184.40; right  mm². Net areas are  and  mm². Multiply gross areas by  and net areas by  to obtain the table. Web block tearing in vertical shear is not required for these unnotched beams under Check 4; horizontal tying block tearing is checked below.

[p719] P358 Check 3 permits the direct bending check to be omitted when :  and . The explicit values above also show adequate resistance. Its short-fin-plate LTB check gives : 770.917 and 742.500 kN. The additional long-plate beam-web interaction model is therefore not triggered. The 8 mm welds have , satisfying Check 8 for shear and Check 13 for tying.

[p720] 4 Fin plates and bolts under independent tying

[p721] For tying use P358 Section 5.5, Checks 11 and 12, pp. 130–131 [R1]. Check both block-tearing patterns and net rupture. With  bolt rows,  lines, pitch 70 and hole diameter 22, define  for one line and  for two lines. The block areas are

[p726] Use the smaller block result and net rupture. Bearing follows BS EN 1993-1-8 Table 3.4 with  for this accidental action: . Here . For one line ; for two lines also include . The sum of bolt shear resistances is .

[p727] Areas are in mm² and resistances are in kN. Case 2 areas and net areas are given in the calculation immediately following the table.

[p728] For the left plate, Case 2 areas are  and net area 2020; for the left web they are  and net 1919. For the right plate they are  and net 2500; for the right web they are  and net 2525. Each ordered pair is  in mm². Use  for plates and 9.5 or 10.1 for webs. The web vertical edge is conservatively limited to 40 for block-pattern development, since the actual unnotched beam has more material beyond the plate.

[p732] 5 Supported webs under tying

[p735] The left web has a governing block resistance 597.374 kN; the right web has governing net rupture 847.023 kN. The plate limits are 660.569 and 838.636 kN. All exceed the respective tying forces.

[p736] 6 Supporting CHS wall

[p737] P358 Check 10, p. 128 [R1], assigns  to each side of the local wall shear mechanism, with . The independent checks are  kN and  kN. Its conservative punching condition is

[p739] Both 10 mm plates comply, so local fin yielding precedes the punching mechanism in this model. For the independent tie use the CHS-specific Check 16, p. 135, with the prescribed axial-force allowance 0.67 [R1]. Do not use the flat RHS-wall yield-line expression.

[p744] Conclusion. Both connections satisfy their independent shear and tying checks. Bolt shear governs the left ordinary-shear connection at 285.72 kN; plate gross shear governs the right ordinary-shear check at 450.06 kN. The CHS wall governs both tying cases, and the right-hand tie has only about 2.0% resistance margin. Opposing tie forces are not cancelled in these local checks. Global column actions are not supplied and are outside this local connection verification.

[p745] C025 Bearing column splice under modest bending

[p746] 1 Detailing and adopted load transfer

[p747] Use the direct-bearing route in P358 Section 6.5, Checks 1–5 [R1]. P363 Tables B-8/B-9 [R4] give the upper column , , , ,  mm², and lower , , , . Treat both ends as prepared for direct bearing on the division plate. This is the defining bearing-splice assumption. The stipulated friction transfer excludes a separate shear check.

[p748] The 525 mm height agrees with . The transverse arrangement is . There are four bolts per flange per column. The 150 mm cleats exceed ; the 525 mm flange cover height exceeds ; and its 12 mm thickness exceeds both  and 10 mm. Edges 40 and 50 exceed 26.4, and pitches 160 and 150 exceed 48.4 and 52.8 mm: P358 Check 1, p. 176, and EN 1993-1-8 Table 3.3 [R1, R2]. The 2 mm web packs are spacers; the angle cleats provide erection alignment.

[p750] The supplied 25 mm division plate is 0.70 mm below this P358 recommendation. The supplied 250 mm flange cover width is 4.6 mm below the literal  recommendation. These are recorded as detailing shortfalls, rather than rounded away. The flange step is  compared with 30 mm packs; the web half-step is  compared with 2 mm packs. Fit-up must accommodate these nominal packing differences. All strength calculations retain the specified fittings.

[p751] 2 Presence of tension and cover demand

[p752] P358 Check 2, p. 178 [R1], tests bending against permanent compression alone, so favourable variable compression is not used to suppress tension.

[p755] Both flanges remain in compression in this test. The 1767 kN design compression is transferred by direct bearing; the covers do not need to carry its full value. They are nevertheless checked for the minimum continuity resistance below.

[p756] 3 Minimum cover and bolt resistance

[p757] P358 Check 5, p. 182, implements EN 1993-1-8, 6.2.7.1(14): provide at least 25% of the design compression through splice material and bolts [R1, R2]. Conservatively assign this entirely to the two flange covers.

[p760] For the upper-column flange bolts, include the full 30 mm packing. P358 Check 4, p. 180, and EN 1993-1-8, 3.6.1 and 3.8 [R1, R2], give

[p767] The 40 mm outer plate end is conservatively used for every bolt. The upper S355 flange has ,  and column end distance 50, giving  kN; the thicker lower flange is stronger. Packing-reduced bolt shear controls.

[p770] The 75% packing-to-bolt diameter recommendation belongs to non-bearing splices and bearing splices with significant net tension; neither condition applies here. No preloading is required by this no-tension bearing-splice route.

[p771] Conclusion. The bearing load path and minimum resistance checks are adequate. The stated detail does not fully satisfy the SCI recommended geometry: the division plate is 0.70 mm too thin and the cover width 4.6 mm too narrow against the literal dimensional recommendations. Resolve those details and packing fit-up before treating the complete splice as verified. The dimensions have not been silently changed.

[p772] C026 Bearing column splice with flange tension

[p773] 1 Detailing and bearing model

[p774] Use the direct-bearing route in P358 Section 6.5, Checks 1–5 [R1]. P363 Tables B-8/B-9 [R4] give the upper column , , , ,  mm², and lower , , , . Treat both ends as prepared for direct bearing on the division plate. This is the defining bearing-splice assumption. The stipulated friction transfer excludes a separate shear check.

[p775] The 525 mm height agrees with . The transverse arrangement is . There are four bolts per flange per column. The 150 mm cleats exceed ; the 525 mm flange cover height exceeds ; and its 12 mm thickness exceeds both  and 10 mm. Edges 40 and 50 exceed 26.4, and pitches 160 and 150 exceed 48.4 and 52.8 mm: P358 Check 1, p. 176, and EN 1993-1-8 Table 3.3 [R1, R2]. The 2 mm web packs are spacers; the angle cleats provide erection alignment.

[p777] The supplied 25 mm division plate is 0.70 mm below this P358 recommendation. The supplied 250 mm flange cover width is 4.6 mm below the literal  recommendation. These are recorded as detailing shortfalls, rather than rounded away. The flange step is  compared with 30 mm packs; the web half-step is  compared with 2 mm packs. Fit-up must accommodate these nominal packing differences. All strength calculations retain the specified fittings.

[p778] 2 Tensile force in the flange cover

[p781] P358 Check 2 [R1] therefore requires a tensile strength check. The net flange tension is not calculated by using the larger total compression 1630 kN.

[p783] P358 Check 3 classifies this as non-significant net tension. The additional preloaded-bolt detailing branch is not triggered. Use ordinary bolts with slip acceptable, as for the supplied bearing detail. The thick-pack shear reduction still applies.

[p784] 3 Cover plate resistance

[p785] P358 Check 3, p. 179 [R1], compares gross yield, net rupture and concentric block tearing. Use the minimum 40 mm plate end distance, two rows, pitch 160, gauge 150 and side edges 50.

[p793] 4 Flange bolt group

[p794] For the upper-column flange bolts, include the full 30 mm packing. P358 Check 4, p. 180, and EN 1993-1-8, 3.6.1 and 3.8 [R1, R2], give

[p801] The 40 mm outer plate end is conservatively used for every bolt. The upper S355 flange has ,  and column end distance 50, giving  kN; the thicker lower flange is stronger. Packing-reduced bolt shear controls.

[p804] 5 Minimum continuity resistance

[p808] 6 Structural integrity tying

[p809] P358 Check 6, p. 183, refers to BS EN 1991-1-7, Annex A.6 [R8], and allocates half the vertical tying action to each flange cover and its bolt group. That action has not been supplied. The factored column compression and its permanent component do not identify the largest relevant floor reaction or the applicable vertical tying requirement. Obtain the specified accidental tie action and the building classification and floor-load information used to establish it.

[p811] This is a conservative tying resistance because it retains the ordinary 1.25 bolt factor. The separate condition is therefore FEd,u ≤ 541.90 kN, subject to the same detailing resolution.

[p812] Conclusion. The 52.90 kN net flange tension and the 25% minimum continuity requirement pass. Overall verification remains conditional on resolving the division-plate and cover-width recommendations and on establishing the vertical tying demand. A tying pass is not inferred from the ordinary-load checks.

[p813] C027 Non bearing column splice

[p814] 1 Model and detailing

[p815] Use P358 Section 6.6 Checks 1–8 [R1]. The 10 mm end gap prevents direct compression transfer. The flange and web plates and their bolts carry all specified actions. Ordinary bolts with slip acceptable are explicitly adopted. Use the P363 upper column properties , , , , , ,  [R4]. The lower column has , , , .

[p817] This satisfies P358 Check 1 Note 3, p. 185. There is one pack on each packed flange and web face, below the four-ply maximum, and only one serial-size jump. Each flange has eight bolts per column; each web has four through-bolts per column. Flange height 690 exceeds ; thickness 12 exceeds 10 and . Web cover width 150 exceeds  and its thickness 8 exceeds . Edges 35, 40 and 50 exceed ; vertical pitch 80 exceeds , and gauges 80 and 150 exceed , per EN 1993-1-8 Table 3.3 [R2].

[p818] The specified 250 mm flange width is 4.6 mm below the literal P358 recommended minimum 254.6 mm. It is retained for all calculations. Nominal 30 mm flange and 2 mm web packs also require fit-up against derived half-steps 30.2 and 1.7 mm. The splice strength checks below do not remove this detailing qualification.

[p819] 2 Flange cover forces and compression resistance

[p824] P358 Check 2, pp. 187–188 [R1], assigns axial compression to each flange in proportion to its area and conservatively uses the smaller overall depth for the moment lever. Permanent compression suppresses net tensile force. The compression buckling check is still required: the gap pitch  gives , so do not take the permitted automatic .

[p830] This uses P358 recommended buckling curve c, effective width 250/2 per half cover and length 0.6pj, with EN 1993-1-1, 6.3.1 [R3]. The two half-width resistances sum to the full-width result shown.

[p831] 3 Flange bolt shear and bearing

[p838] The upper column flange bearing is  kN per bolt; the lower flange is stronger. P358 Check 3, p. 189 [R1], therefore gives

[p840] 4 Web plates and double shear bolts

[p843] Use P358 Checks 4 and 5, pp. 191–192 [R1]. Both 8 mm cover plates act, and each bolt is in double shear. Web packs are 2 mm on each face, total 4 mm < d/3 = 8 mm, so no packing shear reduction applies.

[p850] The single 8.6 mm column web is checked because it is thinner than the two covers combined. For the actual 8 kN shear, the web group centroid is 90 mm from the column end and its bolt coordinates are , so  mm². The eccentric shear moment is  kNmm. The most loaded bolt has components  and  kN. Their resultant is 55.013 kN, below 271.104. The column-web horizontal bearing resistance is  kN, while its vertical resistance is 102.939; both components are adequate under EN 1993-1-8 Table 3.4 Note 3.

[p851] 5 Required major axis minimum resistances

[p852] P358 Check 6, p. 194, implements EN 1993-1-8, 6.2.7.1(13) [R1, R2]. Use 25% of the smaller-column bending resistance and 2.5% of its compression resistance. The upper section is Class 2: flange  lies between  and , while web , with  under EN 1993-1-1 Table 5.2 [R3]. Thus plastic section moduli apply.

[p856] For a conservative tension-side plate resistance, retain the block path printed in P358 Section 6.6 Check 2, in addition to gross yield and net rupture. This is more restrictive than using only the gross and net sections in the minimum-moment check.

[p861] The actual cover-centre separation is approximately 326 mm. Conservatively credit only 254.1 mm. Even using the compression buckling resistance and the more restrictive block resistance, the plate moment resistances are

[p866] For the minimum shear, the web bolts receive  kNm. With  mm², the extreme components and resultant are

[p869] Directional bearing also passes: 43.895 < 87.058 horizontally and 23.239 < 102.939 vertically. These column-web values govern over the paired S275 plate bearing values.

[p870] 6 Required minor axis minimum resistances

[p871] Use P358 Check 7, p. 195 [R1]. These stiffness-related minima are checked separately from the full design action combination as that procedure permits.

[p874] Each flange bolt group resists  kNm. Coordinates are , , giving  mm².

[p878] The flange plate bearing resistance is at least 151.385 kN per bolt in both directions: exchanging the end and side distances still gives , . Thus both directional components also pass.

[p880] For minimum minor-axis shear, each flange carries  kN. Its bolt group is 170 mm from the column end, giving  kNm.

[p883] Both components are also below the 151.385 kN flange plate bearing limit.

[p884] 7 Vertical tying

[p885] The specified vertical floor load below the splice is the design tie action 400 kN. P358 Check 8, p. 196 [R1], conservatively assigns half to each flange. Retain the ordinary-load bolt factor 1.25 for a conservative tying comparison.

[p888] Conclusion. The flange compression, flange and web bolt groups, minimum bending and shear resistances about both axes, and 400 kN tying action pass. The 250 mm flange cover remains 4.6 mm below the literal recommended width. Resolve that dimensional recommendation and nominal pack fit-up before closing the complete detailing verification.

[p889] C028 RHS end plate splice in tension

[p890] 1 Geometry and method

[p891] Use the semi-empirical RHS cap-and-base splice model in P358 Section 6.7, Checks 1, 3, 4 and 5, pp. 198–201 [R1]. It includes plate yielding and bolt prying; the CHS annular model is not applicable. The axial force crossing the splice is 800 kN. The equal forces shown on opposite sides are one equilibrium pair, not a 1600 kN load on one splice. Adopt continuous 12 mm fillets around each RHS end.

[p892] RHS depth , width , wall ; plates are , , . Check  and . The bolt lines are adjacent to the 200 mm faces. M24 bolts use 26 mm holes. Edges 50 exceed ; pitch 90 exceeds . The plate is within the method’s validated 12 to 26 mm thickness range. The bolt-count restriction is

[p894] For the 25 mm S275 plate use  N/mm², not 275 [R4, R6]. The RHS grade remains S355; the weld uses the weaker plate strength .

[p895] 2 Applicable plate and bolt mechanism

[p896] P358 Check 3 models the plate strip and bolt with prying through ,  and . The zero-prying branch is  if the calculated value would be negative. For this geometry the positive branch applies.

[p905] This is the applicable combined plate-and-bolt resistance. The unassisted alpha-zero plate value would be 438.419 kN, but that is not a separate governing check after the positive-prying mechanism is selected. The prying action must be retained consistently in the combined model.

[p906] 3 Complete bolt group

[p909] The bolt-only fracture limit exceeds the combined resistance, so plate deformation with prying governs the mechanical splice.

[p910] 4 Welds

[p911] P358 Check 5 permits the continuous throat criterion . Here  mm. Also verify the stated action using only the two 200 mm faces adjacent to the bolt lines, as required by its nonuniform weld-load model.

[p915] Conclusion. The geometry lies within the SCI model’s stated limits. Plate and bolt interaction, the complete bolt group and the continuous 12 mm welds resist 800 kN. The combined plate-and-bolt mechanism governs at 867.23 kN.

[p916] C029 CHS end plate splice in tension

[p917] 1 Geometry and detailing

[p918] Use the circular tension-splice method in P358 Section 6.8, Checks 1–5, pp. 203–207 [R1]. Eight bolts are equally spaced. One 750 kN axial tension crosses the splice. The CHS has , , S355; the S275 plates have outside diameter 480 and thickness 20. Use  and  [R4, R6]. The 10 mm weld is continuous around each CHS end.

[p921] P358 Check 1 requires at least four equally spaced bolts and : . Normal M24 holes are 26 mm; the radial outer edge 50 exceeds the EN 1993-1-8 Table 3.3 minimum  [R2]. The specified radial projection is retained.

[p922] 2 Annular plate yielding

[p928] These are P358 Check 2, p. 204, annular plate parameters; the natural logarithm and positive root are used.

[p929] 3 Plate and bolt interaction with prying

[p934] P358 Check 3, p. 205 [R1], includes the circular prying mechanism. It is checked separately from annular plate yielding.

[p935] 4 Complete bolt group

[p937] 5 Welds and conclusion

[p938] P358 Check 5, p. 207 [R1], gives  mm. For the stated tension, use the continuous circumference and weaker-part weld strength.

[p943] Conclusion. The circular end plates, prying model, eight-bolt group and continuous welds resist the 750 kN tension. Annular plate yielding governs at 1031.14 kN.

[p944] C030 Column base under concentric compression

[p945] 1 Bearing strength and required area

[p946] Use P358 Section 7.5, Checks 1–4, pp. 241–244 [R1], with BS EN 1993-1-8, 6.2.5 and 6.2.8 [R2]. The 4300 kN compression is concentric, and contact faces bear directly. Therefore axial compression transfers through steel bearing into the concrete; the welds carry the separate 100 kN horizontal action. Four M24 anchors are provided, but no anchor tension is induced in this concentric compression model.

[p947] The prescribed bearing parameters are , . Adopt UK concrete values ,  under BS EN 1992-1-1, 3.1.6 and its UK NA [R9]. The adopted  presumes the grout conditions associated with EN 1993-1-8, 6.2.5(7), are met; it is supplied for this calculation.

[p952] 2 Effective area and overlap branch

[p953] The 305 × 305 × 137 UKC has , , , , root radius 15.2 and area 17400 mm², from P363 Tables B-8/B-9 [R4]. Use the actual rolled perimeter, including the four root fillets. The expression below derives it by replacing each pair of straight root lengths by a quarter-circle arc.

[p956] P358 Check 2, p. 242 [R1], gives the non-overlap area as . Solve for the projection required to provide .

[p960] There is no overlap between the effective flange strips. The effective footprint fits inside the plate: half-projections available are  along the depth and  along the width, both greater than c. Thus the selected non-overlap branch and boundary fit are consistent.

[p961] 3 Plate thickness and available resistance

[p962] The 50 mm S275 plate has  N/mm² under BS EN 10025-2 Table 7 [R6]. Use this thickness-dependent value in P358 Check 3, p. 243, equivalent to EN 1993-1-8, 6.2.5 [R2].

[p965] The actual 50 mm thickness can develop the following effective projection and bearing resistance, still without overlap or plate-edge truncation:

[p969] 4 Welds

[p970] Use P358 Check 4, p. 244, and the simplified fillet-weld method in EN 1993-1-8, 4.5.3.3 [R1, R2]. Conservatively count only two 100 mm nominal web-region welds, one on each side of the web; the remaining specified welds provide additional capacity. Interpret the 100 mm callout as the length on each side. Deduct two weld legs from each run for effective length under 4.5.1(2).

[p972] Each 84 mm effective run exceeds the EN 1993-1-8 minimum  mm.

[p976] Conclusion. The required bearing area is 252941 mm²; the 50 mm plate develops 271341 mm² and a compression resistance of 4612.80 kN. The plate thickness and the conservatively counted web welds are adequate. Direct contact carries compression. The final transfer of horizontal force from the base plate into the foundation is not defined by the supplied grout, anchor embedment or shear-key information and is outside the requested weld-and-bearing checks.

[p977] C031 UKC column compression base

[p978] 1 Required bearing area

[p979] The design actions are N = 9000 kN and V = 115 kN. A centred 305 × 305 × 283 UKC in S355 bears directly on an 800 × 800 × 90 S275 plate. Four M36 grade 8.8 holding-down bolts and 8 mm fillet welds are specified. Use the common concrete strength calculation above and P358 Check 1 [R3].

[p982] 2 Effective bearing area and overlap

[p983] P363 Tables B-8/B-9 [R5] give , , , ,  and  mm². P358 Check 2 and Figures 7.3–7.4 [R3] require overlapping effective strips to be counted only once. First test the non-overlap solution. The rolled perimeter, including the four root fillets, is

[p989] The flange strips overlap, so the preceding area expression cannot be used for the final resistance. Use the fully overlapped rectangular footprint of P358 Figure 7.3(iii).

[p994] The required projection is below both plate-edge limits and above 138.55 mm. Thus the overlap branch is geometrically consistent and needs no edge truncation.

[p995] 3 Plate thickness and available resistance

[p996] The 90 mm S275 plate uses  N/mm², not the thin-plate value of 275: BS EN 10025-2 Table 7 [R6]. P358 Check 3, p. 243 [R3], gives

[p1003] The actual projection remains within both plate edges. The 90 mm plate passes, with only about 0.6% nominal bearing resistance above the applied compression.

[p1004] 4 Weld arrangement

[p1005] Use P358 Check 4, p. 244, and EN 1993-1-8, 4.5.1 and 4.5.3.3 [R2, R3]. Interpret the centred 150 mm web callout as a nominal run on each side of the web. Conservatively count those two runs only and deduct two weld legs from each run for end effects.

[p1010] Conclusion. The effective area, 90 mm plate and conservatively counted web welds resist the prescribed loads. Bearing and plate bending are close to their limits. Compression transfers by direct contact. This conclusion covers the requested checks; it does not establish the anchor embedment or foundation shear resistance.

[p1011] C032 RHS column compression base

[p1012] 1 Required bearing area

[p1013] The centred 200 × 100 × 10 S355 RHS bears directly on a 400 × 300 × 20 S275 plate, with four M20 grade 8.8 anchors and 6 mm fillet welds. The design actions are N = 900 kN and V = 100 kN. Orient the 200 mm RHS dimension along the 400 mm plate dimension. Use P358 Check 1 and the common concrete calculation [R3].

[p1015] 2 Effective area

[p1016] Use the rectangular-wall effective-strip idealisation in P358 Figure 7.4 and Check 2 [R3]. For the preliminary non-overlap test, the wall centreline perimeter is 2(h + b − 2t). It is an idealised perimeter for this branch, rather than the exact perimeter of the rounded RHS corners.

[p1021] Because c exceeds 40 mm, the internal strips overlap across the narrow opening. Use the fully overlapped rectangular footprint, counting the middle area once.

[p1025] The required footprint fits inside the plate in both directions.

[p1026] 3 Thickness and available bearing resistance

[p1027] Use fy,p = 265 N/mm² for the 20 mm S275 plate, from BS EN 10025-2 Table 7 [R6], and P358 Check 3 [R3].

[p1033] The actual footprint is 291.18 × 191.18 mm, below the 400 × 300 mm plate dimensions. The overlap model remains applicable.

[p1034] 4 Welds

[p1035] The all-round 6 mm weld is specified. Conservatively count only the two opposite 100 mm nominal short-side runs. EN 1993-1-8, 4.5.1(2) and 4.5.3.3 [R2], gives the effective lengths and simplified resistance below. The complete perimeter has additional capacity.

[p1040] Conclusion. The effective bearing area, 20 mm plate and specified weld arrangement are adequate for the requested compression-and-weld verification. The compression resistance is 946.35 kN. Foundation shear transfer and anchor embedment remain outside this calculation.

[p1041] C033 CHS column compression base

[p1042] 1 Required bearing area and material interpretation

[p1043] The 273 × 10 CHS bears directly on a centred 400 × 400 × 20 S275 plate, with four M20 grade 8.8 anchors and a continuous 6 mm circumferential fillet weld. N = 1400 kN and V = 100 kN. The CHS grade is not supplied. For the weld calculation explicitly adopt CHS steel of at least S275, with ultimate strength at least 410 N/mm², so the S275 plate governs the weaker-part weld strength. The plate bearing calculation does not need the CHS yield strength.

[p1045] The bearing strength and required-area rule are the common calculation and P358 Check 1 [R3].

[p1046] 2 Annular effective area

[p1047] Use the CHS strip model in P358 Figure 7.4 and Check 2 [R3]. The annular strip extends c outside and inside the wall; its mean diameter is D − t and its radial width is t + 2c. This gives the exact annular area while the inner radius remains positive.

[p1053] The required projection is below 126.5 mm and 63.5 mm. There is neither internal overlap nor clipping by a plate edge.

[p1054] 3 Plate thickness and available resistance

[p1055] Use fy,p = 265 N/mm² for the 20 mm S275 plate [R6] and P358 Check 3 [R3].

[p1061] 4 Circumferential weld

[p1062] Use the simplified resultant-force method in EN 1993-1-8, 4.5.3.3 [R2]. A continuous closed weld has no start/end loss in its effective closed circumference; assume it is full size throughout, including the closure. The direct-bearing compression is not assigned to the weld.

[p1066] Conclusion. The 20 mm plate provides 1421.18 kN bearing resistance and passes with a small margin. The continuous 6 mm weld carries the 100 kN shear under the explicit minimum CHS material-strength assumption. Anchor embedment and foundation shear transfer are not established by this plate-and-weld calculation.

[p1067] C035 Full depth compression stiffeners

[p1068] 1 Properties and prescribed force

[p1069] Provide two S275 stiffeners to the 254 × 254 × 107 UKC, one on each side of its web, in the connection to a 533 × 210 × 92 UKB. Each plate has gross outstand 110 mm, thickness 15 mm and a 15 mm corner snipe, leaving 95 mm contact width at the flange. The required compression resistance is 377 + 320 + 291 = 988 kN. Adopt fy,s = fy,c = 265 N/mm² as prescribed.

[p1070] P363 Tables B-8/B-9 [R5] give column , , , , , straight web depth 200.3 and  mm². The prescribed full-depth buckling length is the distance between the flange inner faces, not the shorter straight web dimension.

[p1073] 2 Outstand stability and cruciform buckling

[p1074] Use P398 Step 6B, pp. 32–33 [R4], with EN 1993-1-1, Table 5.2 and 6.3.1 [R1]. Limiting the outstand to 14 epsilon prevents torsional buckling of the stiffener outstand.

[p1076] For flexural buckling, take an effective web width of 15 epsilon tw on each side of the stiffener, plus the web under the plate thickness. Both gross stiffener outstands participate away from the local end snipes.

[p1082] The P398 low-slenderness branch permits flexural buckling reduction to be omitted. Use chi = 1.0. Its alpha = 0.49 branch would apply only if slenderness exceeded 0.2.

[p1084] 3 Contact crushing and joint moment

[p1085] P398 Step 6B cross-sectional resistance uses the stiffeners actually in contact with the flange and the effective web length dispersed from the beam flange [R4]. Use the supplied effective web length 248 mm and net plate outstand 95 mm. Do not use the larger cruciform buckling area for this local contact check.

[p1089] The compression zone can balance all three supplied potential row resistances. Use the moment summation of EN 1993-1-8, 6.2.7.2, and P398 Step 4 [R2, R4]. No new bolt-row resistance is inferred beyond the values supplied.

[p1093] 4 Flange and web welds

[p1094] P398 Step 6B, p. 33 [R4], permits nominal 6 mm leg fillet welds to the column flanges when the compression stiffeners are fitted for bearing. That condition is expressly supplied here. Their throat is a = 0.7(6) = 4.2 mm, exceeding the 3 mm minimum in EN 1993-1-8, 4.5.2(2) [R2]. Compression passes through the fitted ends.

[p1096] The equal opposing compression forces act along the same stiffener level in the supplied double-sided arrangement. There is no net force to transfer into the column web at that level. The specified 6 mm web fillets therefore serve as nominal attachment welds; assigning the full 988 kN to them would contradict the supplied load path.

[p1097] Conclusion. The paired 110 × 15 stiffeners pass outstand stability, cruciform buckling and flange-contact crushing. Crushing is the smaller resistance, 1596.47 kN. The compression zone supports the 470.93 kNm moment developed by the supplied rows. The 6 mm welds are appropriate for the prescribed fitted-bearing and balanced-force arrangement.

[p1098] C038 Morris diagonal stiffeners

[p1099] 1 Properties, strengths and target

[p1100] Use the prescribed pair of 100 × 10 S275 Morris stiffeners at 55 degrees to the horizontal, one on each side of the 686 × 254 × 125 UKB column web. The rafter is a 533 × 210 × 92 UKB. P363 Tables B-2/B-3 [R5] give column h = 677.9, b = 253.0, tw = 11.7, tf = 16.2, r = 15.2, straight web depth 615.1 and area 15900 mm².

[p1101] The 10 mm S275 stiffeners have fy = 275, while the 16.2 mm column flange has fy = 265 N/mm² [R6]. P398 Step 6D, p. 35 [R4], uses the lesser column/stiffener strength, so adopt 265 N/mm² throughout the balancing calculation. The design panel shear is 1344 kN, but the required resistance is the higher potential bolt-row tension, 1500 kN. The unstiffened web resistance is supplied as 1280 kN.

[p1102] 2 Required area and prescribed thickness

[p1103] Use the diagonal-stiffener balancing rule in P398 Step 6D [R4]. Only the horizontal component of diagonal stiffener resistance supplements the panel shear resistance.

[p1110] P398 also requires the net stiffener ends to transfer their diagonal force [R4]. The 90 and 75 mm dimensions share an outer datum: their difference is a 15 mm corner cut, not a 15 mm remaining contact width. Conservatively credit only the shown 75 mm flange-contact width on each plate in the following net-end check.

[p1116] This conservative net-end interpretation, rather than the 2000 mm² gross area, controls the credited strengthened-panel resistance.

[p1117] 3 Flange weld throat and web welds

[p1118] P398 Step 6D and Figure 2.22, pp. 35–36 [R4], specify a fill-in flange weld with a sealing run and combined throat at least equal to the stiffener thickness. Detail the specified 8 mm leg welds on both sides of each plate to achieve that full throat, including the corner/end region. P398 Step 7, p. 38, gives the corresponding full-strength S275 transverse-weld criterion.

[p1120] Thus the prescribed two-sided 8 mm flange welds satisfy the combined-throat requirement. This is a full-strength weld-detail check; it presumes the P398 fill-in and sealing-run configuration is achieved, with full-size terminations. The horizontal portion of each Morris stiffener must also retain that force-carrying flange attachment. A nominal isolated sealing run would not meet this requirement.

[p1121] P398 Step 6D expressly permits nominal 6 or 8 mm fillet welds from the stiffener to the column web. The specified 8 mm web fillets meet that recommendation. They attach the stiffener to the panel; the flange welds transfer the stiffener end forces.

[p1122] Conclusion. Two 100 × 10 plates provide the required strengthening. Gross-area balancing gives 1584.00 kN; the conservative net-end check gives 1508.00 kN, still above the 1500 kN target. The specified flange weld size meets the full-strength throat criterion when detailed as stated, and 8 mm web welds are an appropriate nominal attachment.

[p1123] C047 Pin-ended SHS compression member

[p1124] 1 Properties and classification

[p1125] Check a hot-finished 200 × 200 × 6.3 SHS in S355 for NEd = 920 kN. It is pin-ended over 6000 mm in both principal directions. P363 Table B-20 [R5] gives A = 4840 mm², Iy = Iz = 3010 cm⁴ = 30.10 × 10⁶ mm⁴, Wel = 301 cm³ and Wpl = 350 cm³. Use fy = 355 N/mm², E = 210000 N/mm² and gamma-M0 = gamma-M1 = 1.0 [R1, R7].

[p1126] Use EN 1993-1-1, Table 5.2, internal elements under uniform compression, with the hollow-section flat-width convention c = b − 3t as tabulated in P363 [R1, R5]. All four walls are equivalent.

[p1130] The section is Class 2 in uniform compression. The gross area may therefore be used for both section and flexural buckling resistance.

[p1131] 2 Cross-section compression

[p1132] EN 1993-1-1, 6.2.4 and Equation (6.10) [R1], gives

[p1135] 3 Flexural buckling

[p1136] Use EN 1993-1-1, 6.3.1.1–6.3.1.3 and Tables 6.1–6.2 [R1]. Hot-finished S355 hollow sections use buckling curve a, alpha = 0.21. Pin-ended buckling length is Lcr = 6000 mm. The same result applies about both axes. Compute the radius from the rounded tabulated A and I for internal consistency; P363 prints i = 78.9 mm.

[p1145] 4 Tabulated resistance route

[p1146] For the 200 × 200 × 6.3 hot-finished SHS in S355, P363 Table D-238 lists Npl,Rd = 1720 kN. Its compression table D-20 lists Nb,Rd = 1150 kN at 6.0 m buckling length [R5]. These rounded table resistances reproduce the independent calculation.

[p1148] Conclusion. The SHS is Class 2 and passes section compression and flexural buckling about both axes. Flexural buckling governs, with calculated resistance 1148.76 kN and utilisation 0.801.

[p1149] C048 Fully restrained RHS beam

[p1150] 1 ULS actions and internal effects

[p1151] Check the hot-finished 250 × 150 × 16 S355 RHS with its 250 mm depth vertical. The span is 5.0 m, simply supported, with full lateral restraint. Permanent actions are 3 kN/m and 40 kN at mid-span; variable actions are 3 kN/m and 50 kN at mid-span. Treat the given permanent loading as the complete specified permanent action. The two variable components are correlated parts of one action and are applied together.

[p1152] Adopt the single fundamental combination EN 1990 Equation (6.10), with 1.35 for unfavourable permanent action and 1.50 for the leading variable action, as permitted by its UK NA and Annex A1 Table A1.2(B) [R9]. No accompanying-action reduction is applied to the correlated variable components.

[p1159] 2 Section properties and classification

[p1160] P363 Table B-26, 250 × 150 × 16 hot-finished RHS row [R5], gives the following properties. Use the actual rounded-corner section values, rather than a sharp-corner area approximation.

[p1161] Use fy = 355 N/mm² and epsilon = sqrt(235/355) = 0.813617 [R1, R7]. EN 1993-1-1, Table 5.2 [R1], gives the Class 1 limits 33 epsilon for the uniformly compressed flange and 72 epsilon for the web in pure major-axis bending.

[p1164] The section is Class 1 in major-axis bending.

[p1165] 3 Shear buckling, shear and bending

[p1166] Use EN 1993-1-1, 6.2.6(6) [R1]. Conservatively take eta = 1.0 for the shear-buckling applicability threshold. Using the full clear depth between walls is conservative for this test.

[p1168] No shear-buckling resistance reduction is needed. For the RHS shear area use EN 1993-1-1, 6.2.6(3), and P363 Note 8.2.2 [R1, R5].

[p1172] EN 1993-1-1, 6.2.8(2) [R1], permits the effect of shear on bending resistance to be neglected at this low shear. Full lateral restraint removes the member LTB check for this case.

[p1175] 4 Local bearing under transverse forces

[p1176] Use P363 Note 9.2, pp. A-30–A-32 [R5]. It expressly supplies the hollow-section transverse-force model because EN 1993-1-5 does not cover these sections. The 75 mm lengths are taken as stiff bearing lengths b1 at both supports and mid-span. No load-spreading flange plate is supplied, so do not increase b1 for such a plate. A sealing plate closes the beam end; it is not a welded flange bearing plate.

[p1177] For the supplied end sealing plates, adopt a plate thickness of at least 16 mm, with a continuous weld around the RHS end. This is the explicit detailing selection needed to use the continuous-web/end-sealed buckling branch and the footnote to P363 Table D-155 [R5].

[p1178] P363 Note 9.2(a) gives FRd,bearing = (b1 + nk)2t fy/gamma-M0, with k = t, n = 2 at an end and n = 5 where the member is continuous over the bearing.

[p1183] 5 Independent web buckling calculation

[p1184] Use the eccentric-load branch of P363 Note 9.2(b) [R5], because no welded flange bearing plate is specified. For the wall buckling reduction, conservatively model a pinned wall strip over the full clear depth 218 mm and use curve c, alpha = 0.49, for a solid rectangular strip under EN 1993-1-1, Tables 6.1–6.2 [R1]. This explicit wall-restraint model is conservative; it is not intended to reproduce the table calibration exactly.

[p1190] P363 Note 9.2(b), p. A-31, gives the eccentricity e and the web mid-height moment-to-force ratio k. Write the section aspect ratio as a-r to distinguish it from a weld throat.

[p1196] For one dispersed wall strip, P363 p. A-32 derives the limiting force from combined compression and elastic bending, using strip area ht/2 and elastic modulus ht²/12:

[p1199] There are two webs and two load-dispersion directions. The factor four is available at an end only because of the adopted continuously welded sealing plate. P363 Note 9.2(b) gives C1 = 4F, C2 = C1/h, and FRd,buckling = C1 + b1C2.

[p1204] Both local buckling checks pass. This lower-bound strip calculation is deliberately more conservative than the standard tabulated restraint model used below.

[p1205] 6 Variable-action deflection

[p1206] The brittle finishes are installed after the permanent actions act. Use only q = 3 kN/m = 3 N/mm and Q = 50 kN, without ULS factors, as requested. EN 1990, 6.5.3 and Equation (6.14b), and EN 1993-1-1, 7.2.1 [R1, R9], provide the SLS framework; the limit L/360 is supplied. For a simply supported beam, the symmetric load components have their maximum deflection at mid-span.

[p1211] 7 Tabulated resistance route

[p1212] P363 Table D-116, row 250 × 150 × 16, gives Mc,y,Rd = 322 kNm and Vc,Rd = 1470 kN [R5]. Table D-155 gives the transverse-force factors below. Use the buckling columns without a welded flange plate, while retaining the separately required end sealing plate. The small bearing differences from the independent calculation are table rounding; the buckling difference also reflects the conservative pinned-strip choice above.

[p1216] Conclusion. The fully restrained beam passes classification, shear, bending, local transverse-force resistance and the specified variable-load deflection limit. Both independent and tabulated routes pass. This result requires the adopted at-least-16 mm end sealing plates with continuous perimeter welds. Bending is the largest ULS utilisation, 0.584; deflection utilisation is 0.597.

[p1217] C049 Lateral torsional buckling of RHS beam

[p1218] 1 Properties and design bending demand

[p1219] This case concerns only LTB of the same 250 × 150 × 16 hot-finished S355 RHS over 5000 mm. It is laterally restrained only at its supports, with k = kw = 1.0. The 250 mm dimension is vertical. Use P363 Table B-26 [R5]: Iz = 38.70 × 10⁶ mm⁴, It = 88.70 × 10⁶ mm⁴, Wpl,y = 906000 mm³. Use E = 210000, G = 81000 and fy = 355 N/mm² [R1, R7]. The section is Class 1 in major-axis bending as established by the wall ratios in C048.

[p1220] Use the same EN 1990 Equation (6.10) combination and correlated variable action interpretation [R9]. The factored actions and major-axis bending demand are

[p1224] 2 Elastic critical moment and slenderness

[p1225] Use the closed-RHS elastic critical moment in P363 Note 8.2.2(iii), p. A-26 [R5]. This model neglects the small warping contribution and takes C1 = 1.0, a conservative uniform-moment envelope. The vertical position of load application is not stated; adopt loading through the shear centre, consistent with this selected expression and the table route. The end conditions are the supplied k = kw = 1.0.

[p1229] EN 1993-1-1, 6.3.2.2 and 6.3.2.3, with UK NA.2.17–2.18 [R1], permits LTB effects to be neglected below lambda-LT,0 = 0.4, the threshold explicitly used by P363 Note 8.2.2.

[p1233] The threshold branch is satisfied, so no imperfection curve or post-threshold reduction calculation is needed under this adopted route.

[p1234] 3 Tabulated limiting length

[p1235] P363 Table D-116, 250 × 150 × 16 hot-finished RHS in S355, gives Lc = 11.9 m [R5]. This is the length at which lambda-LT = 0.4 with C1 = 1.0. Its independent derivation from the same expression is

[p1239] Conclusion. LTB effects may be neglected for this 5 m RHS under the stated shear-centre loading interpretation. Both the calculated slenderness and tabulated limiting length confirm this. The conclusion is confined to LTB; the cross-section and transverse-force checks are not repeated here.

[p1240] C050 SHS under compression and biaxial bending

[p1241] 1 Actions and section properties

[p1242] Use the supplied ULS actions NEd = 600 kN, My,Ed = 20 kNm and Mz,Ed = 5 kNm. Each bending moment varies linearly from zero at one end to its stated maximum at the other. Ly,cr = Lz,cr = 3500 mm. No additional load factors apply.

[p1243] For the hot-finished 150 × 150 × 6.3 S355 SHS, P363 Table B-20 [R5] gives A = 3580 mm², Iy = Iz = 1220 cm⁴ = 12.20 × 10⁶ mm⁴, Wel,y = Wel,z = 163000 mm³ and Wpl,y = Wpl,z = 192000 mm³. Use fy = 355 N/mm² and E = 210000 N/mm² [R1, R7].

[p1244] 2 Classification and resistance factors

[p1245] Conservatively classify every wall in uniform compression, although bending relieves part of the section. This is the most severe internal-element stress distribution in EN 1993-1-1, Table 5.2 [R1].

[p1248] The whole section is Class 1. Use gamma-M0 = gamma-M1 = 1.0 under the UK NA.2.15 [R1]; no effective-section reduction or centroid shift is needed.

[p1249] 3 Combined cross-section resistance

[p1250] Use EN 1993-1-1, 6.2.9.1, Equations (6.39)–(6.41) [R1], for a uniform-thickness rectangular hollow section without fastener holes. Square symmetry makes the two reduced moment resistances equal. Select the permitted conservative biaxial interaction exponents alpha = beta = 1.

[p1259] 4 Flexural buckling parameters

[p1260] Use EN 1993-1-1, 6.3.1 and Tables 6.1–6.2 [R1]. Hot-finished S355 SHS uses curve a, alpha = 0.21, about both axes. The identical properties and buckling lengths give the same reduction factor in each direction.

[p1268] 5 Member interaction by Annex B Method 2

[p1269] Use EN 1993-1-1, 6.3.3(4), Equations (6.61)–(6.62), and Annex B Method 2, as allowed by UK NA.2.21 [R1]. Select Table B.1 for a member not susceptible to torsional deformation, its RHS plastic Class 1/2 branch. A square hollow section is not susceptible to ordinary LTB under 6.3.2.1(2), so chi-LT = 1.0. Class 1 gives no effective-centroid additional moments.

[p1270] Table B.3 gives Cm = 0.6 + 0.4 psi, at least 0.4, for a linear end-moment diagram. Here psi = 0/maximum = 0 about each axis, so Cmy = Cmz = 0.6. Use the RHS kzz expression, which is identical in form to kyy; the I-section kzz branch is not applicable.

[p1275] The cap is not active, since lambda − 0.2 = 0.584665 < 0.8. Substitute into both member interaction equations, using characteristic moments divided by gamma-M1 = 1.0.

[p1280] Conclusion. The Class 1 SHS passes the reduced-plastic cross-section interaction and both member stability equations. The y-axis member interaction governs at utilisation 0.859.

[p1281] C051 SHS lattice-girder top chord

[p1282] 1 Actions, restraints and properties

[p1283] Use the source-supplied ULS analysis results without re-factoring: FA,d = FB,d = FC,d = 22.4 kN, chord compression NEd = 525 kN, maximum absolute major-axis moment My,Ed = 10.1 kNm and VEd = 11.2 kN at B. The moment diagram is +10.1 at A, −10.1 at B and +10.1 kNm at C; Mz,Ed = 0. A–B and B–C are each 1800 mm.

[p1284] Retain the prescribed buckling lengths Ly,cr = 3600 mm and Lz,cr = 1800 mm. The lateral restraint at B must not be used to halve the supplied in-plane buckling length. For the 150 × 150 × 5 hot-finished S355 SHS, P363 Table B-20 [R5] gives A = 2870 mm², Iy = Iz = 1000 cm⁴ = 10.00 × 10⁶ mm⁴, Wel = 134000 mm³ and Wpl = 156000 mm³. Use fy = 355 and E = 210000 N/mm² [R1, R7].

[p1285] 2 Classification and partial factors

[p1286] Use EN 1993-1-1, Table 5.2 [R1], and conservatively classify all four walls under uniform compression. This avoids relying on the varying combined-stress neutral axis.

[p1289] Adopt Class 2. It is close to, but does not meet, the Class 1 uniform-compression limit. The gross area and plastic modulus remain valid for resistance. Use gamma-M0 = gamma-M1 = 1.0 under UK NA.2.15 [R1].

[p1290] 3 Combined shear, compression and bending

[p1291] Use the supplied conservative eta = 1.0 with EN 1993-1-1, 6.2.6(6) [R1].

[p1293] Shear buckling does not govern. For a square hollow section, the RHS shear-area expression in 6.2.6(3) gives half the gross area.

[p1297] Under EN 1993-1-1, 6.2.8(2) and 6.2.10(2) [R1], this shear needs no reduction of the compression-and-bending resistance. Use the rectangular hollow-section plastic interaction in 6.2.9.1, Equations (6.39)–(6.40).

[p1304] 4 Flexural buckling about both axes

[p1305] Use curve a, alpha = 0.21, for hot-finished S355 SHS: EN 1993-1-1, 6.3.1, Tables 6.1–6.2 [R1]. The radius is the same about both axes, but the different prescribed buckling lengths produce different reductions.

[p1317] 5 Member interaction and moment diagram

[p1318] Use EN 1993-1-1, 6.3.3(4), Equations (6.61)–(6.62), Annex B Method 2, and its Table B.1 RHS plastic Class 1/2 branch, permitted by UK NA.2.21 [R1]. The square section is not susceptible to ordinary LTB under 6.3.2.1(2), so chi-LT = 1.0. There is no Class 4 centroid-shift moment.

[p1319] For the full 3600 mm y-axis buckling segment, the actual moment reverses at B and cannot be represented by the end-moment ratio of A–B alone. Explicitly adopt a conservative uniform absolute moment envelope of 10.1 kNm over A–C, giving Cmy = 1.0 from Table B.3 with psi = 1. This retains the stated maximum moment while taking no favourable allowance for its reversals. It is a deliberate envelope, not the exact equivalent-moment factor of the supplied diagram.

[p1324] Since Mz,Ed = 0, the kyz and kzz terms vanish. Retain the general kzy interaction rather than seeking any uniaxial special-case relaxation. The two required member equations reduce to

[p1329] Conclusion. The Class 2 chord passes the requested shear, combined cross-section resistance and member stability checks. The in-plane member equation governs at utilisation 0.900, even with the conservative uniform-moment envelope. The specified 3600/1800 mm buckling lengths are retained. Welded-joint verification is outside the stated scope.

[p1330] C052 SHS column in simple construction

[p1331] 1 Compression and eccentric moments

[p1332] The checked storey is A–B, height 3500 mm. Upper storey B–C is 3000 mm and carries N1,Ed = 165 kN. Add the three beam reactions at B to determine compression below that level. Adopt the UK simple-construction reaction eccentricity 100 mm from the column face, from P362, 6.3.4(4), p. 60 [R5]. For the 150 mm SHS, e = 75 + 100 = 175 mm.

[p1334] The same section above and below B gives a lower-storey distribution fraction proportional to I/L. Beams 1 and 3 are opposite each other along y, so their imbalance bends about z; beam 2 along z bends about y. The nominally pinned base has zero applied end moment.

[p1338] 2 Properties classification and applicability

[p1339] P363 Table B-20 [R3] gives A = 2870 mm², Iy = Iz = 10.00 × 10⁶ mm⁴ and Wpl,y = Wpl,z = 156000 mm³ for 150 × 150 × 5 hot-finished SHS. Use fy = 355 and the common resistance factors. EN 1993-1-1 Table 5.2 [R1] gives

[p1342] The section is Class 2. The member is a hollow section, laterally restrained in both directions at floors and unrestrained between them; both moment diagrams are linear. SN048b Section 1 and Section 2.2.1, and P362 6.3.4 [R5, R6], permit the simplified interaction for a pinned-base moment ratio psi = 0 only if NEd/Nb,y,Rd does not exceed 0.83. Check that condition below.

[p1343] 3 Member resistances and interaction

[p1344] Take both buckling lengths as 3500 mm without beneficial rotational restraint. Hot-finished S355 SHS uses curve a, alpha = 0.21, EN 1993-1-1 Table 6.2 [R1]. The two axes are identical.

[p1353] Ordinary LTB does not apply to a square hollow section, EN 1993-1-1, 6.3.2.1(2) [R1]. Apply the single SN048b Section 1 interaction, with coefficients 1.0 and 1.5 [R6].

[p1356] 4 Tabulated route

[p1357] P363 Table D-20 gives Nb,Rd = 880 kN at 3 m and 756 kN at 4 m for this SHS; linearly interpolate at 3.5 m. Table D-110 gives Mc,Rd = 55.4 kNm, and D-236 gives Npl,Rd = 1020 kN [R3]. Table rounding and linear interpolation explain the difference from the calculated buckling resistance.

[p1361] Conclusion. The Class 2 SHS meets the pinned-base applicability condition and the simplified biaxial interaction. Both calculation and interpolation routes pass; the larger utilisation is 0.797.

[p1362] C054 RHS edge beam under torsion

[p1363] 1 Factored actions

[p1364] Use the prescribed EN 1990 Expression (6.10b), with UK factors xi = 0.925 and gamma-G = 1.35: Annex A1 Table A1.2(B) and its UK NA [R7]. There is no variable action in this case. All permanent loads are unfavourable, so the multiplier is 0.925(1.35) = 1.24875. The brickwork alone is eccentric by 172 mm.

[p1371] 2 Properties and classification

[p1372] Adopt the hot-finished property route for the specified 250 × 150 × 8 RHS. P363 B-26 [R3] gives A = 6080, Iy = 51.10 × 10⁶, Iz = 23.00 × 10⁶, It = 50.20 × 10⁶ mm⁴, Wpl,y = 501000 and Wt = 506000 mm³. Use fy = 355, gamma-M0 = gamma-M1 = 1.0. EN 1993-1-1 Table 5.2 gives

[p1375] The section is Class 1 in major-axis bending. The support details restrain twist while permitting ordinary simple-support bending rotation.

[p1376] 3 Shear torsion and bending

[p1377] Use EN 1993-1-1, 6.2.6(6), with conservative eta = 1.0. The clear web ratio (250 − 16)/8 = 29.25 is below 72 epsilon = 58.5804, so shear buckling needs no reduction. Use the closed-section torsion and shear interaction in 6.2.7(7), (9), Equation (6.28), and P385 Sections 3.1.2 and 6.2 [R1, R4].

[p1385] The low transverse shear needs no further bending reduction under 6.2.8(2). Closed-section torsional shear coexists with flange bending stress, so P385 3.1.2 reduces the plastic bending resistance by 1 − eta-t even though transverse shear is small [R4].

[p1389] 4 LTB and service twist

[p1390] Use the conservative RHS expression in P363 Note 8.2.2, p. A-26, with C1 = 1.0 and no warping term [R3]. The loads are treated as acting at the shear-centre height for LTB; the stated transverse eccentricity is already included in the torsion calculation.

[p1393] The UK limiting slenderness 0.4, used by P363 Note 8.2.2 and EN 1993-1-1 UK NA.2.17–2.18, permits LTB effects to be neglected. The independently derived limiting length is 12.525 m, also matching the P363 D-116 rounded value 12.5 m [R1, R3].

[p1396] Conclusion. The RHS passes strength, shear/torsion interaction and LTB applicability. The service twist is 0.000914 rad. Each end connection must prevent twisting and resist 3.093 kNm design torque together with 30.981 kN vertical shear; a slip-resistant or equivalent positive rotational restraint is required. The unspecified weld size is not assigned an invented connection resistance.

[p1397] C057 Braced building sway stability

[p1398] 1 Combination and vertical actions

[p1399] Use the wind-leading fundamental ULS combination EN 1990 Equation (6.10), with gamma-G = 1.35, leading wind factor 1.50, and accompanying factors 1.50 psi-0 [R7]. UK Table NA.A1.1 gives psi-0 = 0.7 for office floor loading and 0.5 for snow below 1000 m altitude. Thus the office factor is 1.05 and snow factor is 0.75. The plan area is 48(14) = 672 m², with three loaded floors and one roof.

[p1404] 2 Wind and imperfection forces on one braced bay

[p1405] Each end bracing carries half the whole-building horizontal loading. The total height is 5 + 3(4.5) = 18.5 m. As a necessary distribution selection, take the supplied resultant wind as uniform over height and distribute it to the roof and floor levels by half-storey tributary heights. The base tributary strip goes directly into the foundation. Treat the supplied analysis drifts as the response for this ULS combination and its imperfection forces.

[p1408] EN 1993-1-1, 5.3.2(3) and (7) [R1], gives equivalent horizontal forces from phi = (1/200) alpha-h alpha-m = 0.005, using the supplied reduction factors 1.0. Apply this to the factored gravity load, then assign half to each braced bay.

[p1411] The wind entries sum to 693.750 kN. The gravity allocation includes half the loads in all gravity columns whose P–delta effects are stabilised by this bracing; using only the braced-frame tributary gravity would omit the unbraced bays.

[p1412] 3 Storey quantities and stability criterion

[p1413] Use the storey approximation in EN 1993-1-1, 5.2.1(4), Equation (5.2) [R1]. HEd is the sum of horizontal floor/roof actions at and above the storey, excluding the direct base strip. VEd is the corresponding accumulated half-building gravity load. Storey drift is the difference between consecutive supplied lateral displacements.

[p1423] Conclusion. The second storey governs at alpha-cr = 30.52. All four storeys exceed 10, so second-order sway effects may be neglected for elastic global analysis under EN 1993-1-1, 5.2.1(3). They also exceed the corresponding plastic-analysis threshold 15. This conclusion applies to the stated wind-leading combination and the explicit uniform-height wind distribution.

[p1424] C058 UKC beam with eccentric suspension rod

[p1425] 1 Properties actions and flange force estimate

[p1426] P363 B-8/B-9 [R3] gives the 254 × 254 × 73 UKC: h = 254.1, b = 254.6, tw = 8.6, tf = 14.2, r = 12.7, A = 9310 mm², Iy = 114.0 × 10⁶, Iz = 39.10 × 10⁶ mm⁴, Wpl,y = 992000 and Wpl,z = 465000 mm³. Use fy = 275 and fu = 410 N/mm². P385 Table A.2, p. 53 [R4], supplies the more detailed torsion values It = 580000 mm⁴, Iw = 0.563 × 10¹² mm⁶ and Sw1 = 13.80 × 10⁶ mm⁴. The flange-centre spacing is h0 = 254.1 − 14.2 = 239.9 mm.

[p1427] Use EN 1990 Equation (6.10), permanent-action factor 1.35 [R7]. The rod torque is applied at mid-span, and end connections prevent twist while leaving warping free.

[p1432] The permitted simplified estimate neglects St Venant resistance and replaces the torque with opposing flange forces: EN 1993-1-1, 6.2.7(7), and P385 2.2 [R1, R4].

[p1435] 2 Elastic torsion split

[p1436] Use the shared free-warping model with L = 4000, c = 2000 and Q = 7.4925 × 10⁶ Nmm. For a central torque the hyperbolic solution simplifies as follows [R4, Appendix C].

[p1445] The elastic interaction reduces the flange warping moment below the simplified 31.232 kNm estimate. The displayed torques sum to Q/2 = 3.74625 kNm on each half-span, with opposite signs on the two halves.

[p1446] 3 Classification hole and bending resistance

[p1447] EN 1993-1-1 Table 5.2 gives epsilon = sqrt(235/275) = 0.924416. The flange outstand ratio is (254.6 − 8.6 − 25.4)/(2 × 14.2) = 7.7676 < 9 epsilon = 8.3197. The web ratio 200.3/8.6 = 23.2907 < 72 epsilon = 66.5579. The section is Class 1 [R1].

[p1448] The 27 mm rod hole is in the tension flange. Check the net tension-flange force condition of EN 1993-1-1, 6.2.5(4), with the UK net-fracture factor 1.1 [R1].

[p1452] The gross major-axis plastic resistance may be retained. To be conservative for the eccentric hole under transverse flange bending, also reduce the bottom-flange plastic modulus explicitly. Model the hole as a 27 mm strip centred 75 mm from the web centreline. Equal net areas put the flange plastic neutral axis at y-p = −27/2 = −13.5 mm.

[p1458] Use the plastic interaction in P385 3.1.2, p. 22 [R4]. It requires the minor-axis effect of section rotation. As an explicit engineering allowance for possible additional rotation during plastification, use 1.25 times the elastic ULS rotation; this 25% allowance is a conservative selection, not a Eurocode coefficient.

[p1461] 4 Shear including torsion

[p1462] Use EN 1993-1-1, 6.2.6 and 6.2.7(9), Equation (6.26), for the I-section web [R1]. The clear web ratio (254.1 − 28.4)/8.6 = 26.244 < 72 epsilon, so shear buckling is not required with eta = 1.0.

[p1469] The maximum flange St Venant shear is 1.780462 × 10⁶(14.2)/580000 = 43.5906 N/mm². Even conservatively adding the flange warping shear gives less than 0.5 fy/sqrt(3) = 79.386 N/mm². No high-shear bending reduction is needed under 6.2.8 and P385 3.1.2 [R1, R4].

[p1470] 5 LTB interaction and service rotation

[p1471] For LTB, adopt a uniform-moment envelope C1 = 1.0 and ignore the favourable height of the load suspended below the shear centre. Use the fork-end, free-warping elastic Mcr in P362 6.3.2.2 [R5] and EN 1993-1-1 general-case curve a, alpha-LT = 0.21, Table 6.4, since h/b < 2 [R1].

[p1476] Use EN 1993-6 Annex A Equation (A.1), as restated in P385 3.2, p. 24 [R4, R9]. Select conservative Cmz = 1.0. Its remaining factors and complete interaction are

[p1482] Conclusion. The beam passes the adopted plastic cross-section, torsional shear and LTB interaction checks, including a conservative hole deduction and rotation allowance. The permanent rotation is about 2.20 degrees. The rod and its seating must accommodate that inclination through articulation and clearance, or their secondary bending must be assessed. No universal allowable rotation has been assumed.

[p1483] C059 Crane runway beam

[p1484] 1 Properties classification and actions

[p1485] P363 B-2/B-3 [R3] gives the 533 × 210 × 101 UKB: h = 536.7, b = 210.0, tw = 10.8, tf = 17.4, r = 12.7, A = 12900 mm², Iy = 615.0 × 10⁶, Iz = 26.90 × 10⁶ mm⁴, Wpl,y = 2610000 and Wpl,z = 399000 mm³. P385 A.1, p. 51 [R4], gives It = 1.010 × 10⁶ mm⁴, Iw = 1.810 × 10¹² mm⁶ and Sw1 = 24.90 × 10⁶ mm⁴. Adopt fy = 265 N/mm² throughout, conservatively matching the thicker flange.

[p1486] EN 1993-1-1 Table 5.2 [R1] gives epsilon = 0.941697. Flange outstand/tf = 4.9943 < 9 epsilon = 8.4753; web flat ratio = 476.5/10.8 = 44.1204 < 72 epsilon = 67.8022. The section is Class 1. The full clear-web ratio 501.9/10.8 = 46.4722 is also below 72 epsilon with eta = 1.0.

[p1487] The supplied wheel forces and 2 kN/m are already ULS values. Retain the stated wheel positions x = 3 and 6 m on L = 7.5 m. Each wheel applies 50 kN vertically and 3 kN horizontally, both horizontal loads in the same direction. Vertical shear changes sign at the left wheel, so the maximum vertical moment is there.

[p1493] 2 Torsion and rotation

[p1494] The vertical wheels act at the top flange on the web centreline, through the elastomeric pad. Their height affects LTB but does not create a first-order torque. The horizontal wheel load acts at rail height h/2 + 65 = 333.35 mm above the shear centre. Use the shared elastic point-torque solution with free end warping [R4].

[p1503] The maximum twist is the root of Tt = Ttotal − B-prime = 0 between the wheels. The detailed solution gives support St Venant torque 0.5864 kNm at the right end; use the prescribed conservative maximum 0.600 kNm for resistance. The total right support torque is 1.20006 kNm, so that value must not be confused with its St Venant part.

[p1504] 3 Cross section and shear

[p1505] Use the P385 3.1.2 plastic interaction [R4]. Include horizontal bending and the rotated-axis effect of vertical bending. As in C058, adopt a stated 25% allowance on elastic twist when evaluating this additional minor-axis moment.

[p1510] EN 1993-1-1, 6.2.6 and 6.2.7(9), Equation (6.26) [R1], gives

[p1516] Peak flange St Venant shear is 10.3366 N/mm². The largest warping torque, 0.62255 kNm just before the left wheel, gives tau-w = 0.62255 × 10⁶(24.90 × 10⁶)/(1.81 × 10¹² × 17.4) = 0.4922 N/mm². Horizontal shear contributes at most 3600/[2(210)(17.4)] = 0.4926 N/mm² on the flange-area estimate. Their combined envelope is well below 0.5 fy/sqrt(3) = 76.499 N/mm²; the low-shear branch applies.

[p1517] 4 LTB and combined member resistance

[p1518] Use the supplied LTBeam elastic critical moment Mcr = 320 kNm, which accounts for the specified load heights and restraint arrangement. Use the conservative general LTB method in EN 1993-1-1, 6.3.2.2: rolled I-section h/b = 2.5557 > 2, curve b, alpha-LT = 0.34, Table 6.4 [R1].

[p1523] Use EN 1993-6 Annex A Equation (A.1) and P385 3.2, with conservative Cmz = 1.0 [R4, R9].

[p1528] 5 Serviceability

[p1529] For the characteristic SLS assessment, reverse the UK crane and permanent action factor 1.35, from EN 1991-3 Annex A Table A.1 and UK NA.2.6 [R8]. This assumes the supplied design wheel values include that partial factor; no further dynamic reduction is introduced. Thus each characteristic vertical wheel is 37.0370 kN, each horizontal wheel is 2.22222 kN, and the permanent UDL is 1.48148 kN/m. Apply the prescribed central twist, 5% above the left-wheel value.

[p1531] For a point force P at c, simply supported elastic deflection on the left of that force is P(L − c)x[L² − (L − c)² − x²]/(6LEI), with its mirrored form on the right. Superpose the two wheels and the UDL w x(L³ − 2Lx² + x³)/(24EI). These elementary elastic expressions use the same simple supports as the force analysis.

[p1534] The rail displacement includes section twist. At the centre, the prescribed rotation gives 9.07657 mm total horizontal rail movement. For a conservative whole-span envelope, add the maximum horizontal bending displacement to rail height times the larger calculated maximum twist, 0.01565693/1.35.

[p1538] EN 1993-6, 7.3 and Tables 7.1(a) and 7.2(a) [R9], give these horizontal and vertical deformation limits, subject to agreement for the crane system. Both are satisfied.

[p1539] Conclusion. The specified crane beam passes the requested bending, shear/torsion and member interaction checks. The member interaction utilisation is 0.685. The characteristic rail and vertical deflections also satisfy the stated code reference limits under the explicit 1.35 load-factor interpretation.

[p1540] C061 Channel lintel with underside plate

[p1541] 1 Properties and permanent actions

[p1542] Use the exact 300 × 100 × 46 UKPFC in S275. P363 B-42/B-43 [R3] gives h = 300, b = 100, tw = 9, tf = 16.5, r = 15, A = 5800 mm², Iy = 82.30 × 10⁶, Iz = 5.680 × 10⁶ mm⁴, Wel,y = 549000 and Wel,z = 81700 mm³. Use fy = 265 N/mm², conservatively applying the flange strength throughout. P385 Table A.3, p. 54 [R4], gives It = 389000 mm⁴, Iw = 0.0813 × 10¹² mm⁶, Wn0 = 8330 mm² and Sw2 = 2.60 × 10⁶ mm⁴. Its refined It is used instead of the older P363 approximation.

[p1543] The same table puts the shear centre 36.7 mm left of the web centre, and 62.7 mm left of the section centroid. With x = 0 at the outer left web face, xS = 4.5 − 36.7 = −32.2 mm and xC = −32.2 + 62.7 = 30.5 mm. The underside plate contributes weight, but no composite stiffness or resistance. Adopt the conservative steel unit weight 78.5 kN/m³ from EN 1991-1-1:2002 Annex A Table A.4 [R7].

[p1545] Apply the explicit 2 m wall-height override in this case: brickwork = 2.25(2) = 4.50 kN/m and blockwork = 1.50(2) = 3.00 kN/m. This overrides the 5.18 kN/m label. Retain the supplied channel load 0.45 kN/m. Use EN 1990 Equation (6.10), permanent factor 1.35 [R7].

[p1549] 2 Torque from the load positions

[p1550] The geometry gives load positions relative to the outer web face: brickwork x = −80 − 102/2 = −131 mm; blockwork x = 20 + 90/2 = 65 mm; channel self weight x = 30.5 mm; plate centre x = −160 + 240/2 = −40 mm. Calculate torsion about the shear centre, not the centroid [R4, Section 4].

[p1555] Use the shared UDL torsion solution with twist-restrained, free-warping ends. The plate is excluded from It and Iw.

[p1560] 3 Classification and cross section

[p1561] EN 1993-1-1 Table 5.2 [R1] gives epsilon = 0.941697. The tabulated flange outstand ratio 4.61 is below 9 epsilon = 8.4753, and web ratio 237/9 = 26.333 is below 72 epsilon = 67.8022. The section is Class 1 in bending. Select conservative elastic stress verification, permitted by 6.2.1(5), rather than using its available plastic reserve.

[p1566] Use the flange-alone elastic modulus Welf = tf b²/6 = 27500 mm³ and define the equivalent flange warping moment by sigma-w Welf. This preserves the actual tabulated sectorial peak stress of the channel, including its web participation, rather than imposing a doubly symmetric I-section warping function [R4, 4.2].

[p1569] 4 Shear and elastic yield interaction

[p1570] The clear-web ratio (300 − 33)/9 = 29.667 < 72 epsilon, so shear buckling is not required for eta = 1.0, EN 1993-1-1, 6.2.6(6). For a rolled channel use the channel shear area and the combined St Venant/warping reduction in Equation (6.27) [R1].

[p1577] For an additional conservative elastic check, combine the maximum direct-stress envelope with the web shear envelope, even though they occur at different points. EN 1993-1-1 Equation (6.1) [R1] gives

[p1581] 5 LTB and service response

[p1582] For the LTB load-height interpretation, take blockwork at the top flange, brickwork at the underside and plate weight at z = −155 mm. The combined UDL height is [4.5(−150) + 3(150) + 0.1884(−155)]/8.1384 = −31.235 mm, below the shear centre. Ignore that favourable stabilising height and use C1 = 1.0 in the fork-end elastic critical-moment expression of P362 6.3.2.2 [R5]. The channel is symmetric about its horizontal major axis, so the vertical monosymmetry term is zero. Its horizontal shear-centre eccentricity has already been included in the first-order torque.

[p1585] Select general LTB curve d, alpha-LT = 0.76, for the channel under EN 1993-1-1 Table 6.4. Consistently retain elastic bending resistance in this conservative route [R1].

[p1588] Use P385 3.2 and EN 1993-6 Annex A, with Cmz = 1.0 [R4, R9].

[p1595] The outer brickwork is 98.8 mm from the shear centre. Its additional vertical movement from section twist is at most 98.8(0.01049583) = 1.03699 mm; a conservative combined vertical movement is 4.86911 mm. The underside plate is not credited with composite stiffness.

[p1596] Conclusion. The channel passes the elastic section, torsional shear and LTB interaction checks; member utilisation is 0.581. The permanent twist is about 0.60 degrees. No masonry movement or rotation limit is supplied, so the calculated 4.87 mm outer-leaf movement and twist must be compared with the project detail and finish requirements before claiming full serviceability compliance.

[p1597] C062 RHS lintel with underside plate

[p1598] 1 Properties and actions

[p1599] Use 300 × 100 × 8 hot-finished S355 RHS. P363 B-26 [R3] gives A = 6080 mm², Iy = 63.10 × 10⁶, Iz = 10.80 × 10⁶, It = 30.70 × 10⁶ mm⁴, Wpl,y = 546000, Wpl,z = 245000 and Wt = 387000 mm³. Use fy = 355 and gamma-M0 = gamma-M1 = 1.0. The plate is not composite; add its 0.1884 kN/m weight. Unlike C061, this case has no numerical wall-load override: retain the specified 5.18 kN/m outer leaf, 3.00 inner leaf and 0.47 RHS weight.

[p1603] 2 Torsion and section classification

[p1604] The RHS shear centre and centroid are both at x = 50 mm from its left face. Geometry gives brickwork at −131 mm, blockwork at 65 mm and the plate centre at −40 mm. Thus their eccentricities are −181, +15 and −90 mm. The RHS self weight has zero eccentricity. Use EN 1993-1-1 6.2.7(7) and P385 6.1 [R1, R4].

[p1608] EN 1993-1-1 Table 5.2 [R1] gives epsilon = 0.813617; cf/t = (100 − 24)/8 = 9.5 < 33 epsilon = 26.8493, and cw/t = (300 − 24)/8 = 34.5 < 72 epsilon = 58.5804. The section is Class 1 in bending. The clear-web shear ratio (300 − 16)/8 = 35.5 is also below 72 epsilon for eta = 1.0.

[p1609] 3 Combined resistance

[p1610] Use the closed-section torsion/shear model and plastic bending reduction in P385 3.1.2 and 6.2 [R4], together with EN 1993-1-1 6.2.6–6.2.9 [R1].

[p1618] Include the small rotated-axis moment using the ULS elastic twist 1.35 theta-k. With no axial force, the RHS biaxial exponents are alpha = beta = 1.66 in EN 1993-1-1 Equation (6.41), also used by P385 [R1, R4].

[p1621] 4 Stability and serviceability

[p1622] Use the P363 Note 8.2.2 RHS critical-moment expression with C1 = 1.0 [R3]. Taking all vertical load at shear-centre height ignores the net stabilising load height from the underside outer leaf; the opposite top/bottom wall loads have the same UDL pattern. No intermediate lateral restraint is credited.

[p1626] LTB reduction is not required under the UK 0.4 threshold [R1, R3]. The section remains checked for the applied torsion separately.

[p1630] Conclusion. The RHS passes the requested combined strength and stability checks. Its permanent twist is 0.0655 degrees and the outer-leaf vertical-movement envelope is 5.63 mm. The ends must resist 3.070 kNm ULS torque and prevent twist. A project limit for masonry movement is not supplied, so numerical service response is reported without inventing a universal acceptance limit.

[p1631] C063 S460 SHS tension member and connection

[p1632] 1 Geometry materials and factors

[p1633] The fixed member is cold-formed 120 × 120 × 6.3 SHS in S460; the connection plate is 160 × 545 × 40 S355, with six M30 class 8.8 bolts in two transverse rows and three longitudinal positions. The pitches are 75 + 75 longitudinally and 80 transversely; end distances are 60 and side edges 40 mm. The bolt region is 60 + 75 + 75 + 60 = 270 mm long, leaving the specified 275 mm welded region, total 545 mm. The axial design force is 1220 kN. Interpret Class A as Eurocode Category A, the ordinary bearing-type connection in EN 1993-1-8 Table 3.2.

[p1634] Use conservative S460MH strengths fy = 460 and fu = 530 N/mm², covering the lower tensile-strength option among the S460 hollow-section grades. These values are in the EN 10219-1 S460MH mechanical properties reported by Mannesmann [R11]. Use S355 plate fy = 345 and fu = 470 for its 40 mm thickness. Bolts have fub = 800, tensile stress area As = 561 mm² and normal holes d0 = 33 mm: EN 1993-1-8 Table 3.4 and EN 1090-2 normal-hole table [R2]. Take threads in the single shear plane, conservatively.

[p1635] The exact 6.3 mm cold-formed size is not tabulated in the selected P363 range. Derive its area using the P363 Note 3.4 nominal cold-formed corner convention: outer radius 2.5t and inner radius 1.5t for 6 < t ≤ 10 mm [R3]. No cold-forming strength enhancement is credited.

[p1638] Use the common UK factors: gamma-M0 = 1.0, member net-fracture factor 1.1, and connection bolt, block-tearing and weld factor 1.25 [R1, R2]. Adopt concentric force transfer through all four specified longitudinal weld lines. The intact SHS section lies outside the transfer region; any construction slots are taken to end within that completed region, with no unreinforced slot overrun. No unspecified bolt holes are deducted from the SHS.

[p1639] 2 Detailing and SHS resistance

[p1640] EN 1993-1-8, 3.5 and Table 3.3 [R2], gives the following minima for d0 = 33 mm. For this internal, unexposed connection, the relevant maximum spacings are comfortably above the specified values.

[p1644] The longitudinal bolt-group length is 150 mm < 15d = 450 mm, so the long-joint bolt reduction is 1.0 under EN 1993-1-8, 3.8.1 [R2]. Use EN 1993-1-1, 6.2.3, for gross tension [R1].

[p1646] For local wall shear alongside the four weld lines, conservatively use the same effective length as the weld, 275 − 2(8) = 259 mm, on each path. Check shear yielding and connection shear rupture; the latter uses the connection factor 1.25 [R1, 6.2.6; R2, 3.10.2].

[p1650] 3 Plate tension and block tearing

[p1651] Use gross yielding and net fracture under EN 1993-1-1, 6.2.3 [R1], with two normal holes through the critical transverse section.

[p1655] EN 1993-1-8, 3.10.2, gives the concentric block resistance fu Ant/gamma-M2 + fy Anv/(sqrt(3) gamma-M0) [R2]. Use the conservative inner block bounded by the two longitudinal bolt lines; the tension leg is the net 80 mm gauge.

[p1659] Also check a one-sided edge block against half the force. Apply the conservative eccentric block tension coefficient 0.5, rather than claiming concentric loading for that partial block.

[p1663] 4 Bolts and complete group

[p1664] Use EN 1993-1-8 Table 3.4 [R2]. The side-edge and transverse-pitch branches give the same bearing factor; distinguish longitudinal end bolts from internal bolts.

[p1671] Every bolt bearing resistance exceeds its shear resistance. The ordinary bearing-type group is therefore governed by six single-shear bolt resistances; no slip resistance or pretension is credited.

[p1673] 5 Four fillet welds and conclusion

[p1674] Use the simplified weld method in EN 1993-1-8, 4.5.3.3 [R2], with the weaker S355 plate, fu = 470 and beta-w = 0.90. Deduct two legs per run for effective length under 4.5.1(2). Each 259 mm run exceeds max(30, 6a) = 33.6 mm. Its length is also below 150a = 840 mm, so no long-weld reduction applies under 4.11.

[p1680] Conclusion. The SHS, plate, block-tearing paths, six-bolt group and four 8 mm weld lines pass. Gross SHS yielding governs at 1255.32 kN. This verification uses the stated concentric four-line transfer detail and the explicit absence of an unreinforced slot overrun.

[p1681] C064 S690 RHS lattice girder chord

[p1682] 1 Local effects and section properties

[p1683] Use the supplied complete-truss compression NEd = 1880 kN. It cannot be reconstructed from only the three local 80 kN point forces. For the 3.6 m chord segment, the 80 kN load at B produces 40 kN internal shear on each side; the loads at A and C act directly at the boundary joints. Equal hogging end moments are −36 kNm. The central simple-span moment from B alone is 80(3.6)/4 = 72 kNm, so the moment at B is +36 kNm. The maximum absolute major-axis moment is therefore 36 kNm and VEd = 40 kN.

[p1684] For 200 × 120 × 8 hot-finished RHS, P363 B-25 [R3] gives A = 4800 mm², Iy = 25.30 × 10⁶, Iz = 11.30 × 10⁶, It = 25.00 × 10⁶ mm⁴, Wpl,y = 313000 and Wpl,z = 218000 mm³. These geometric properties do not depend on steel grade. Use the specified S690 material, fy = 690 N/mm² for this 8 mm wall, under EN 1993-1-12, 2.1 and Table 1 [R10]. Use gamma-M0 = gamma-M1 = 1.0.

[p1685] 2 Classification and cross section interaction

[p1686] Conservatively classify under uniform compression, EN 1993-1-1 Table 5.2 [R1].

[p1690] The web is Class 2 and the flange Class 1; adopt overall Class 2. For shear buckling use eta = 1.0 and EN 1993-1-1, 6.2.6(6).

[p1694] No high-shear reduction is needed. Use the Class 2 RHS compression-and-bending rule in EN 1993-1-1, 6.2.9.1, Equations (6.39)–(6.40); EN 1993-1-12 introduces no change to that cross-section rule [R1, R10].

[p1699] 3 Flexural buckling factors

[p1700] EN 1993-1-12, 2.1, additional rule to EN 1993-1-1 Table 6.2, extends the S460 buckling selections to grades above S460 up to S700 [R10]. Thus the hot-finished S690 RHS uses curve a0, alpha = 0.13, about both axes. Retain the prescribed Ly,cr = 3600 and Lz,cr = 1800 mm.

[p1701] Major axis:

[p1707] Minor axis:

[p1713] 4 LTB and both member equations

[p1714] Check RHS LTB rather than relying solely on its hollow shape. P363 Note 8.2.2 gives the closed-section critical moment with C1 = 1.0; adopt a uniform absolute moment envelope and fork-end factors 1.0 [R3].

[p1717] The UK limiting-slenderness branch applies. Use EN 1993-1-1, 6.3.3(4), Equations (6.61)–(6.62), Annex B Method 2 and Table B.1 RHS plastic branch [R1, R10].

[p1718] Use a uniform absolute 36 kNm envelope over A–C, giving Cmy = 1.0 under Table B.3. This conservatively ignores the moment reversals. Mz,Ed = 0 eliminates the kzz and kyz terms.

[p1724] Conclusion. The specified S690 RHS passes the requested classification, combined section and member checks. The major-axis member interaction governs at utilisation 0.967, retaining the prescribed buckling lengths. Welded joints and alternative material sections are outside this case.

[p1725] C065 S460M internal column

[p1726] 1 Checked segment axial force and properties

[p1727] Interpret the 4 m checked column as the segment between the upper and lower beam levels. The 7775 kN arrives above the upper level. Its four separate 225 kN beam reactions enter the checked segment; the four lower-level reactions enter below that segment. Keep these two sets distinct.

[p1730] Opposing beam reactions are equal at both levels. Their moments about each axis cancel at equal eccentricities, including the prescribed 100 mm offsets from the flange or web faces. Thus no nominal bending moment is left to distribute; the I/L ratio assumption does not change this axial-only result [R5, 6.3.4; R6].

[p1731] P363 B-8/B-9 [R3] gives 356 × 368 × 177 UC: actual h = 368.2, b = 372.6, tw = 14.4, tf = 23.8, r = 15.2, clear web depth 290.2, A = 22600 mm², Iy = 571.0 × 10⁶ and Iz = 205.0 × 10⁶ mm⁴; mass = 177.0 kg/m. S460M to EN 10025-4 has fy = 440 N/mm² for 16 < t ≤ 40 mm, confirmed by the ArcelorMittal product-standard table [R11]. Conservatively use this flange-controlled strength for the whole section, including the thinner web. Use the common factors 1.0.

[p1732] 2 Classification and section compression

[p1733] Use EN 1993-1-1 Table 5.2 and 6.2.4 [R1].

[p1738] The flange is Class 2, the web Class 1, and the whole section Class 2. The gross area is effective.

[p1741] 3 Minor axis buckling

[p1742] Use the supplied Lcr,z = 4000 mm. In EN 1993-1-1 Table 6.2, a rolled S460 H-section with h/b = 368.2/372.6 = 0.9882 ≤ 1.2 and tf ≤ 100 uses curve a, alpha = 0.21, about the minor axis [R1]. This is the rolled H-section selection; do not substitute the hot-finished hollow-section curve a0.

[p1750] The specified 4 m segment between the two beam levels passes narrowly. For completeness, if the checked segment were instead below both sets of reactions while retaining a 4 m buckling length, its force would be 9575 kN and its utilisation would be 9575/8804.568 = 1.08750; that location would fail. The supplied geometry therefore matters to the conclusion.

[p1751] 4 Weight comparison

[p1752] Use the supplied 356 × 406 × 235 S355 comparison only for mass. P363 B-8 gives its tabulated mass 235.1 kg/m [R3]. No resistance verification or redesign of that alternative is performed.

[p1756] Conclusion. The Class 2 S460M column between the two beam levels passes section compression and minor-axis buckling, with buckling utilisation 0.985. Its tabulated mass is 24.7% lower than the specified S355 comparison. The larger 9575 kN force below both levels is not covered by that passing result.

[p1757] C075 Effective lipped channel in major axis bending

[p1758] 1 Geometrical applicability

[p1759] Use the prescribed steel core thickness 0.96 mm, not the 1.00 mm coated nominal thickness. The 47 mm flange is in compression. For the conventional horizontal major-axis property calculation, compression in that flange is treated uniformly; its local and distortional widths are based on the full yield stress. The small asymmetry and product of inertia are reported rather than discarded.

[p1762] Both lip ratios lie between 0.2 and 0.6 and the bends are 90 degrees: EN 1993-1-3, 5.2, Table 5.1, Equation (5.2), and 5.5.3.2(1). The large-radius test-only threshold in 5.1(6) is r > 0.04tE/fyb; here 0.04(0.96)(210000)/350 = 23.04 mm > r = 3 mm. The calculation route applies.

[p1763] 2 Gross section

[p1766] The five sharp-model strips are the web H at x = 0, upper flange B1 at z = H/2, upper lip C at x = B1, lower flange B2 at z = −H/2 and lower lip C at x = B2. Both lips point inward. Apply the shared strip sums.

[p1770] 3 Compression flange and lip

[p1771] For major-axis bending with kf = 0, apply the preceding local and distortional rules [R2, 5.5.3; R3, Table 4.1–4.2].

[p1781] 4 Effective web

[p1782] For the web use the compression-flange effective section and iterate the web stress ratio and effective centroid under EN 1993-1-3, 5.5.2(3). The iteration starts with the effective compression flange and gross web. Its converged values are shown; both the first and final iterations are retained below.

[p1788] The retained web strips are z = −74.52000 to 17.00653, and z = 54.53930 to +74.52000 mm, each at full thickness 0.96 mm. The first strip includes the whole tension zone. The compression flange retains be1 at full thickness next to the web; be2 next to the lip and ce of lip use t-red.

[p1789] 5 Resulting effective section

[p1793] Conclusion. Aeff = 192.24 mm², Iy,eff = 0.62732 × 10⁶ mm⁴ and Wtop = 7131.5 mm³. Retain Iyz = −1454.49 mm⁴ in a subsequent unsymmetrical bending calculation.

[p1794] C076 Back to back wall stud in compression

[p1795] 1 Applied compression

[p1796] The 7 kN upper-level force is already ULS and is not factored again. Adopt the conservative interpretation of an internal supporting wall: equal 6 m joist spans deliver end reactions from both sides, one joist per 0.6 m stud tributary width. A one-sided floor produces the smaller value shown. EN 1990, 6.4.3.2, Expression (6.10), is used with the supplied factors 1.35 and 1.50 [R8].

[p1800] 2 Gross built up section

[p1803] The rigid back-to-back connection is taken to develop full composite action. In the thin-wall idealisation the two web midlines coincide, with two thickness-t web contributions. No separation gap is credited. The built-up I-section is doubly symmetric and its shear centre coincides with its centroid. Individual-channel separation or connector slip is excluded by the prescribed rigid connection.

[p1806] For global torsion conservatively sum the St Venant constants of the two original sheets, without the more favourable solid-double-thickness web term. The shared corner corrections are retained. For the symmetric I-shaped thin-wall path, direct sectorial integration gives

[p1810] 3 Effective section in compression

[p1811] The geometry meets EN 1993-1-3 Table 5.1: h/t = 129.31 < 500, b/t = 34.48 < 60 and c/b = 0.375 within 0.2–0.6. Apply the edge calculation to both identical flanges, with kf = 1.

[p1812] For uniform compression, apply the preceding local and distortional rules [R2, 5.5.3; R3, Table 4.1–4.2].

[p1827] 4 Cross section and member resistance

[p1828] EN 1993-1-3, 6.1.3, Equation (6.2), gives the compression resistance. Symmetry leaves no centroid shift under uniform compression, so no additional eccentricity moment is generated.

[p1830] For pin-ended unrestrained length 3000 mm, use flexural curve a about y and b about z, EN 1993-1-3 Table 6.3. Torsional buckling uses the z-axis curve b under 6.2.3(4). Doubly symmetric geometry makes the flexural and torsional modes uncoupled. Ncr is based on gross properties; slenderness uses Aeff fy under EN 1993-1-1, 6.3.1.3.

[p1849] Conclusion. The rigidly built-up stud passes for the conservative two-sided floor reaction. Minor-axis flexural buckling governs at Nb,Rd = 33.44 kN against NEd = 30.49 kN. For a floor on one side only, utilisation is 18.745/33.444 = 0.5605.

[p1850] C078 Cold formed portal frame column

[p1851] 1 Frame loading and design actions

[p1852] Use the supplied line loads for the 4 m bay. The roof angle is 10 degrees; each half-rafter length is 6/cos(10 degrees) = 6.09256 m. The roof area actions give the following ULS line load under EN 1990 Expression (6.10), using the supplied action factors [R8].

[p1855] The prescribed first-order analysis already includes member self-weight. Using steel unit weight 78.5 kN/m³, EN 1991-1-1 Annex A Table A.4 [R8], the derived built-up area below gives the following member weight; it is not added a second time to the supplied analysis actions.

[p1859] The supplied compression and hogging moment are retained; their signs select the compression flange. Equal flanges make either bending sense equivalent. The specified 4 m flexural and torsional lengths and simply supported UDL idealisation are used for the member checks; these are not replaced by lengths inferred from the portal frame.

[p1860] 2 Gross built up section

[p1863] Use the same rigid back-to-back, doubly symmetric thin-wall model as C076. Geometric limits are h/t = 118.24 < 500, b/t = 32.43 < 60, c/b = 1/3 within 0.2–0.6 and r = 3 < 0.04tE/fyb = 71.04 mm [R2, 5.1–5.2].

[p1868] 3 Effective section for compression

[p1869] For uniform compression with kf = 1, apply the preceding local and distortional rules [R2, 5.5.3; R3, Table 4.1–4.2].

[p1882] 4 Effective section for bending

[p1883] The local flange and lip widths are unchanged because their limiting stress is still fyb. With the opposite flange in tension, kf falls from 1 to 0 in Equation (5.10b). Recalculate the distortional reduction rather than reusing the compression value.

[p1886] For the web use the compression-flange effective section and iterate the web stress ratio and effective centroid under EN 1993-1-3, 5.5.2(3). The iteration starts with the effective compression flange and gross web. Its converged values are shown; both the first and final iterations are retained below.

[p1892] The retained web strips are z = −173.52000 to 79.39180, and z = 113.57698 to +173.52000 mm, each at full thickness 2.96 mm. The first strip includes the whole tension zone. The compression flange retains be1 at full thickness next to the web; be2 next to the lip and ce of lip use t-red.

[p1893] Reflect the effective channel across x = 0 and sum the two channels. Their product inertias cancel, so the built-up bending axes remain principal.

[p1894] 5 Cross section interaction

[p1895] Use EN 1993-1-3, 6.1.3, 6.1.4.1 and 6.1.9 [R2], with Aeff,N and pure-bending Weff. Symmetry makes the compression-induced centroid-shift moment zero.

[p1899] 6 Flexural torsional and lateral torsional buckling

[p1900] Use Table 6.3 curves a for y and b for z and torsion, with all critical lengths 4000 mm. Double symmetry uncouples the modes [R2, 6.2.2–6.2.3].

[p1907] Use the prescribed simply supported UDL idealisation at the shear centre, with no additional eccentricity: kz = kw = 1 and C1 = 1.127, SN003b Section 3. EN 1993-1-3, 6.2.4, requires LTB curve b [R2, R7].

[p1912] Apply EN 1993-1-3, 6.2.5(2), Equation (6.36), with exponent 0.8 on both ratios. Nb,Rd is the minimum checked compression resistance; the centroid-shift moment is zero.

[p1915] Conclusion. Section resistance passes at U = 0.705. The member interaction fails at U = 1.070, so adequacy is not demonstrated for the specified unrestrained column and 4 m buckling lengths.

[p1916] C085 Double angle tension member alternatives

[p1917] 1 Material and welded member

[p1918] Use S235 strengths fy = 235 and fu = 360 N/mm² for these thicknesses, EN 1993-1-1 Table 3.1. EN 1993-1-1, 6.2.3, gives gross yielding and net fracture. Use gamma-M0 = 1.0 and gamma-M2 = 1.25 on this European design basis. SCI P363 Table B-47, equal angles, gives area 480 mm² for L50 × 50 × 5 and 691 mm² for L60 × 60 × 6 [R1, R6].

[p1919] The welded detail connects the equal-leg angle on both longitudinal edges and its end. EN 1993-1-8, 4.13(1)–(2), permits the effective area of an equal-leg angle connected by one leg to equal its gross area. There are no bolt-hole deductions in this alternative.

[p1923] 2 Weld provision to develop the member

[p1924] Because weld sizes and run lengths are not prescribed, the following is an explicit design selection, not a supplied dimension. Adopt matching consumables, 3 mm throat fillet welds, 140 mm physical heel run and 60 mm physical toe run on each angle, together with the shown end return. The end return is conservatively omitted from resistance. EN 1993-1-8, 4.5.2, 4.5.3.3 and Table 4.1 give minimum throat 3 mm, effective-length deduction 2a, and beta-w = 0.8 for S235 [R4].

[p1926] P363 gives the L50 × 50 × 5 centroid 14 mm from the heel. Balance the angle force 110 kN between longitudinal weld lines 50 mm apart: heel share = (50−14)/50 = 0.72 and toe share = 14/50 = 0.28.

[p1931] The selected longitudinal welds can develop gross member yielding. Their effective lengths 134 and 54 mm exceed max(30,6a) = 30 mm and are below the 150a = 450 mm long-joint threshold. The gusset itself is not dimensioned in this task.

[p1932] 3 Initial bolted alternative

[p1933] The two holes are in one longitudinal row on each connected leg. EN 1993-1-8, 3.10.3(2), Equation (3.12), and Table 3.8 apply directly. The spacing p1 = 100 ≥ 5d0 = 90 mm gives beta-2 = 0.7. Only one hole lies on each normal transverse net section; two holes in series are not subtracted from the same section.

[p1937] 4 Revised bolted alternative and ductility

[p1942] The end distance 50 mm exceeds the normal minimum 1.2d0 = 21.6 mm; the pitch exceeds 2.2d0 = 39.6 mm, EN 1993-1-8 Table 3.3. Transverse gauge, bolt grade and gusset thickness are not specified, so bolt shear, ply bearing and gusset design are not represented by the member net-section resistance.

[p1943] Conclusion. The welded L50 pair passes, and the selected welds develop its 225.6 kN member resistance. The initial bolted L50 pair fails. The revised bolted L60 pair passes at 235.07 kN, governed by effective net fracture. Because 235.07 < 324.77 kN, fracture precedes gross-section yielding; a requirement for gross-yield ductility would not be satisfied by this revised bolted alternative, EN 1993-1-1, 6.2.3(3).

[p1944] C086 HEB 340 column in compression

[p1945] 1 Properties and classification

[p1946] ArcelorMittal European Sections, HE tables, gives HE 340 B: h = 340, b = 300, tw = 12, tf = 21.5 and r = 27 mm; A = 17090 mm², Iy = 366.60 × 10⁶ and Iz = 96.90 × 10⁶ mm⁴ [R9, HE 340 B rows]. Use S355 flange-controlled fy = 345 N/mm² throughout, conservatively applying EN 10025-2 Table 7 for 16 < t ≤ 40 mm under the UK product-standard route, EN 1993-1-1 UK NA.2.4 [R1].

[p1950] Both elements are Class 1 under uniform compression, EN 1993-1-1 Table 5.2. No effective-area reduction is required. Bending and shear are neglected as expressly permitted by the task.

[p1951] 2 Cross section compression

[p1954] 3 Member buckling

[p1955] Retain LEy = LEz = 4335 mm. For h/b = 340/300 = 1.1333 ≤ 1.2, tf = 21.5 ≤ 100 and S355, EN 1993-1-1 Table 6.2 selects curve b about y (alpha = 0.34) and c about z (alpha = 0.49). Use gross properties for both elastic critical forces and slenderness [R1, 6.3.1].

[p1970] Conclusion. The HEB 340 S355 column passes cross-section compression and both flexural buckling checks. Minor-axis buckling governs at utilisation 0.808 for the specified 4.335 m effective lengths.

[p1971] C088 IPE 450 beam in a beam and column frame

[p1972] 1 Elastic frame actions

[p1973] The roller at A restrains vertical movement but allows horizontal movement, as specifically required. With the pin at C, the complete frame has three external reaction components and is statically determinate for this loading. The beam and column stiffnesses therefore do not enter the reactions. The rigid joint transmits bending at B; it does not make the beam simply supported in bending.

[p1976] Let x in metres run from A to B. There is no beam axial force because A has no horizontal reaction. The column transmits the 20 kN horizontal force to C and supplies the 100 kNm joint moment.

[p1980] 2 Preliminary bending and section resistance

[p1981] Use S275 fy = 275 N/mm² for both the 14.6 mm flange and 9.4 mm web. ArcelorMittal IPE tables give IPE 450: h = 450, b = 190, tw = 9.4, tf = 14.6, r = 21 mm; A = 9880 mm², Iy = 337.40 × 10⁶, Iz = 16.76 × 10⁶, It = 0.669 × 10⁶ mm⁴, Iw = 0.791 × 10¹² mm⁶, Wpl,y = 1702000 mm³ and Av,z = 5090 mm² [R9].

[p1986] The section is Class 1 in bending, EN 1993-1-1 Table 5.2. Verify shear under 6.2.6. The clear web depth for shear-buckling applicability is hw = 450−2(14.6) = 420.8 mm. Even using eta = 1.2, its ratio is below 72epsilon/eta, so no web shear-buckling check is required by 6.2.6(6).

[p1991] Low shear causes no bending reduction under EN 1993-1-1, 6.2.8(2). The flange remains unrestrained between A and B, so this large cross-section reserve does not replace the LTB check.

[p1992] 3 Elastic critical moment for the actual moment diagram

[p1993] Use v = theta = 0 at A and B, with lateral bending rotation and warping free, kz = kw = 1. The top-flange UDL has destabilising height zg = +225 mm. An elastic Vlasov eigenvalue calculation retains the sign-changing moment diagram and load-height effect, under EN 1993-1-1, 6.3.2.2(2), and SN003b Section 2 [R1, R7].

[p1994] Use x and L in mm, q0 = 12 N/mm and M0(x) = 50000x−6x² Nmm. Sine functions satisfy the end conditions. The eigenvalue alpha multiplies all load effects, including the end moment and load-height term.

[p1999] The first positive eigenvalue gives alpha-cr. The integrals contain only a quadratic polynomial and sine products; 160-point Gauss integration evaluates them. For checking units, K-v multiplies displacement in mm, K-theta multiplies twist, and P11 = −12(225)(10000)/2 = −13.50 × 10⁶ Nmm. The converged results are

[p2000] The 16-to-24-term change is 0.000083 percent. A generic simple-UDL check with zg = 0 matches the conservative SN003b C1 = 1.127 expression within 0.32 percent. The final result uses the actual frame moment diagram.

[p2001] 4 LTB resistance and conclusion

[p2002] Use the conservative general LTB method in EN 1993-1-1, 6.3.2.2, rather than its modified rolled-section alternative. For rolled IPE with h/b = 450/190 = 2.368 > 2, Table 6.4 selects curve b, alpha-LT = 0.34 [R1].

[p2008] Conclusion. The prescribed IPE 450 S275 beam passes the requested ULS checks. LTB governs at utilisation 0.941; cross-section bending and shear have substantially more reserve. This result includes the destabilising top-flange load and retains the prescribed absence of end warping fixity.

[p2009] C091 Stainless CHS column

[p2010] 1 Material geometry and classification

[p2011] Use grade 1.4401 nominal annealed base-material strengths fy = 220 and fu = 530 N/mm² from Third Edition Table 3.1, hot-rolled strip branch. This is a conservative choice where the CHS manufacturing route is not identified; no cold-work enhancement is used. E = 200000 N/mm² and gamma-M0 = gamma-M1 = 1.1 [R5, 3.2.4 and Table 2.1]. The fabrication is not assumed to include a final whole-section anneal, so the ordinary hollow-section buckling curve is retained.

[p2018] The CHS is Class 1 in compression under Third Edition Table 4.2, tubular sections. Both principal axes are identical.

[p2019] 2 Cross section compression

[p2022] 3 Flexural buckling

[p2023] The lower pin and upper lateral restraint allow end rotation; the upper restraint also allows axial shortening. Thus Lcr = 3500 mm, not 0.7L. Use Third Edition Table 5.1 hollow-section values alpha = 0.49 and lambda-zero = 0.40 in Equations (5.2a)–(5.5a). Do not substitute a carbon-steel curve or limiting slenderness 0.2.

[p2030] Conclusion. The 159 × 4 grade 1.4401 CHS passes. Flexural buckling governs at Nb,Rd = 320.75 kN and utilisation 0.779. The cross-section compression resistance is 389.56 kN.

[p2031] C094 Stainless angle with staggered bolts

[p2032] 1 Materials geometry and detailing

[p2033] Use grade 1.4401 hot-rolled material fy = 220 and fu = 530 N/mm², Third Edition Table 3.1. Austenitic property class 50 bolts have fub = 500 N/mm², Table 3.3. M16 tensile stress area As = 157 mm² comes from EN ISO 3506 and the normal metric tensile-stress area table. Use gamma-M0 = 1.10 and gamma-M2 = 1.25, Third Edition Table 2.1. No root-radius dimensions are supplied for the angle; use the conservative sharp-area value A = 2(100)(10)−10² = 1900 mm².

[p2034] Set x = 0 at the near gusset edge. As an explicit row interpretation, upper-row bolts at y = 40 mm occur at x = 30, 90, 150 and 210; lower-row bolts at y = 75 mm occur at x = 60, 120, 180 and 240. The angle end is x = 270 mm. The plate flares symmetrically from width 100 at x = 0 to width 240 at x = 240, so its edges are y-top = −7x/24 and y-bottom = 100+7x/24. The angle pulls to the left; the gusset receives its force progressively through the bolts.

[p2038] The 60 mm same-row pitch, 35 mm line spacing, 30 mm end distances and minimum angle edge distance 25 mm meet the staggered minimum rules in Third Edition 6.2.2 and Figure 6.2. The 30 mm offset is not incorrectly tested as the same-row pitch. The group length 210 mm is below 15d = 240 mm, so no long-joint reduction applies, EN 1993-1-8, 3.8.1 [R4].

[p2042] The gusset therefore exceeds the Third Edition 6.2.2 recommended maximum edge distance at its wide end. Swapping which staggered row starts first does not remove this excess. The strength calculations below establish nominal component capacity; they do not waive this detailing requirement.

[p2043] 2 Angle yielding net fracture and block tearing

[p2044] Use Third Edition Equations (4.22)–(4.24) and (6.4)–(6.5). For a staggered fracture path, EN 1993-1-1, 6.2.2.2(4), adds s²/(4p) for each stagger. Compare one-hole normal and two-hole zigzag paths.

[p2049] For the normal section r = 1/8 and for the zigzag r = 2/8. With u = min(2e2,p2) = min(50,35) = 35 mm, both kr values reach their upper cap 1.0. This uses the Third Edition kr rule, rather than the carbon-steel factor 0.9.

[p2053] The manual’s beta-2/beta-3 formulae in 6.2.3 apply to a single row and are not directly imposed on this two-row layout. As a conservative shear-lag screen for the one-leg load introduction, also omit the outstanding leg entirely from the net-fracture area. This additional engineering screen gives

[p2056] For block tearing use EN 1993-1-8, 3.10.2, Equations (3.9)–(3.10), as adopted in Third Edition 6.2.3. Conservatively use the eccentric coefficient 0.5 on the tension term and omit favourable stagger credit in the block tension leg. The two shear legs back to the angle end are 270−30 = 240 and 270−60 = 210 mm.

[p2060] For a one-sided edge block, compare each row resistance with half the total force because each row contains four equally loaded bolts. Bottom edge Ant = (25−9)10 = 160 and Anv = [210−3.5(18)]10 = 1470 mm². Top edge Ant = (40−9)10 = 310 and Anv = [240−3.5(18)]10 = 1770 mm².

[p2063] 3 Gusset gross and net sections

[p2064] Plate width is w(x) = 100+7x/12. The near edge x = 0 is free and carries zero longitudinal force; its 100 mm gross width cannot be checked against the entire joint force. With the specified direct-shear idealisation, a section just after bolt i carries iN/8. Check its gross yield capacity as a corresponding full-joint resistance, 8Npl,i/i. At a hole use Anet = [w(x)−18]10 and kr = 1. The results are

[p2065] Gross yielding governs this set at 480 kN after all eight bolt forces have transferred. The transverse net resistance there is 941.28 kN. For a conservative intermediate zigzag section, use the smaller plate width at the first of its two bolts, subtract two holes and add one stagger. Apply the entire joint force even though only part of it has transferred there; this is conservative.

[p2067] The smallest intermediate zigzag bound is 372.817 kN. For the central gusset block, shear legs from x = 0 are 210 and 240 mm; Ant = 170 and Anv = 3240 mm² give 410.163 kN. For the upper edge block use Ant = (101.25−9)10 = 922.5 and Anv = (210−63)10 = 1470 mm²; for the lower block use Ant = (95−9)10 = 860 and Anv = (240−63)10 = 1770 mm². The eccentric block expression gives

[p2070] 4 Bolt shear and ply bearing

[p2071] Single shear through the threads uses alpha = 0.5 in Third Edition Equation (6.9), not the carbon-steel class 8.8 value. Use the stainless hole-elongation reduction fu,red in Equation (6.1), then bearing under Equation (6.2). Each of the two rows is an outer edge row; its transverse factor uses its relevant free-edge distance, not an interior-row formula.

[p2078] On the angle, the end bolts are at x = 210 and 240, with end distances 60 and 30 mm. On the gusset they are at x = 30 and 60, with end distances 30 and 60 mm. Other bolts use the 60 mm pitch. The full individual calculation is

[p2079] Every bearing resistance exceeds 31.4 kN, so the group is governed by eight bolt shear resistances, Third Edition 6.2.3. At N = 251.2 kN each row carries 125.6 kN, below both one-sided block resistances. The connected-leg net-fracture screen also exceeds 251.2 kN.

[p2080] 5 Nominal resistance and detailing conclusion

[p2083] Conclusion. Bolt shear controls the nominal component resistance at 251.2 kN for the stated direct single-shear/bearing model. The proposed gusset layout is not fully verified to the Third Edition detailing recommendations because its wide-end edge distances exceed 80 mm. The one-leg connection also relies on the stated direct-force end idealisation; any separately imposed eccentric end moment or prying action requires its own connection model. The nominal component number is not an unconditional approval of the whole proposed detail.

[p2084] C095 Stiffened stainless plate girder

[p2085] 1 Actions and section classification

[p2086] The central design force is 440 kN on a 2500 mm simply supported span. There is a double-sided transverse stiffener at each support and beneath the load; each web panel is 1250 mm long. The top flange is laterally restrained as specified, so no unrestrained-member LTB reduction is introduced.

[p2089] Grade 1.4462 hot-rolled strip uses fy = 460 and fu = 700 N/mm² for the 4 and 12 mm components, Third Edition Table 3.1. Adopt E = 200000, G = 76923.08 N/mm², gamma-M0 = gamma-M1 = 1.1 and gamma-M2 = 1.25. To make the section calculation conservative, ignore the favourable support width at the 4 mm weld throats: use the full clear 500 mm web and full 98 mm flange outstands. The specified physical dimensions and weld throats are retained.

[p2093] Under this conservative full-width interpretation, both welded flange and web are Class 4, Third Edition Table 4.2. Use effective widths from Equations (4.1a) and (4.1c), Equation (4.2), and Tables 4.3–4.4. This deliberately avoids relying on a very small weld-toe deduction to classify the flange as fully effective.

[p2097] 2 Web and flange shear buckling resistance

[p2098] Use Third Edition 5.4.3, Equations (5.12)–(5.19), with eta = 1.2. The slenderness below exceeds 0.60/eta = 0.50, so Equation (5.13b) applies. Panel aspect ratio a/hw = 1250/500 = 2.5 ≥ 1 and there are no longitudinal stiffeners. The stiffness verification below confirms the rigid-transverse-stiffener assumption.

[p2103] The web alone is below 220 kN, so the flange contribution is required. Use the least effective flange width, bf,eff = Afc,eff/12, conservatively in both Equation (5.17) and its c expression. Its outstand width remains below the 15epsilon tf cap. Use the effective flange pair alone to determine Mf,Rd; the web is excluded from that moment resistance.

[p2112] 3 Transverse stiffener stiffness and crushing

[p2113] Use each prescribed pair of 12 × 98 mm plates. The plates extend from x = ±2 to ±100 mm across the web, so each plate centroid is 51 mm from the web centre. Third Edition Equation (5.37), for a/hw ≥ 2, gives the minimum transverse bending stiffness.

[p2116] The same conservative welded-outstand local reduction rho-f = 0.978344 is applied to the stiffener flats. At the central stiffener include 11epsilon tw of web on each side, Third Edition Figure 5.6. At an end, only one side is available; conservatively omit all web contribution there instead of crediting a fictitious second web strip.

[p2123] 4 Stiffener flexural and torsional buckling

[p2124] Both stiffener ends are welded to flanges and restrained laterally. Adopt the permitted minimum buckling length 0.75hw = 375 mm, Third Edition 5.4.5. The web restrains in-plane movement; check out-of-plane flexural buckling with alpha = 0.49 and lambda-zero = 0.2. Also check torsion of the cruciform section with alpha = 0.34 and lambda-zero = 0.2 under 5.3.4. Use gross stiffnesses and effective area for the slenderness.

[p2125] The inertia sums are Ist plus b-web tw³/12 out of plane, and 2(98)(12³)/12 + tw b-web³/12 for the orthogonal polar contribution. It = [2(98)(12³)+b-web(4³)]/3. The radial cruciform idealisation has Iw = 0; omitting any beneficial warping stiffness is conservative.

[p2140] The external actions are 440 kN at the central stiffener and 220 kN at each end, both below the crushing and buckling values. As an additional conservative force envelope, also add the web-field force from Equation (5.35). Calculate it with the central stiffener removed, giving the support-only slenderness 2.074130. Adding both adjacent field forces to the central load is conservative.

[p2144] For the given 4 mm throats, select matching E 25 7 2 N L consumables, Third Edition Tables 6.2–6.3. The simplified fillet-weld method uses beta-w = 1.0, 6.4.2, and EN 1993-1-8, 4.5.3.3. Two web-to-flange weld lines provide 2a fvw,d = 2586.5 N/mm, exceeding the conservative maximum shear flow eta fy tw/(sqrt(3) gamma-M1) = 1158.9 N/mm. Four 500 mm stiffener weld runs, even reducing each to 492 mm, provide 4(492)(4)(323.316)/1000 = 2545.1 kN, exceeding the central force envelope.

[p2145] 5 Effective bending section and interaction

[p2146] The tension flange remains 200 × 12 mm. With only the compression flange reduced, the initial centroid is found from the two flange areas and the gross 2000 mm² web. The flange centroids are z = ±256 mm. Third Edition 4.4.1 requires the web stress ratio from this effective-flange/gross-web section.

[p2153] The effective web strips are z = −250 to 76.546610 mm, and z = 197.680912 to +250 mm. Their thickness is 4 mm. Sum their rectangles with the 2400 mm² tension flange and 2349.06505 mm² compression flange, including the flanges’ own 12 mm thickness inertia.

[p2159] The effective-section bending check gives 275/521.037 = 0.52779 < 1. For the shear and bending applicability check, retain the Third Edition Equations (5.21)–(5.23): Mpl,Rd is based on the effective flanges and the fully effective web, irrespective of web class. Mf,Rd excludes the web. Use the smaller effective flange for both terms, conservatively.

[p2163] Although eta-3 > 0.5, eta-1 = 0.45267 is below Mf,Rd/Mpl,Rd = 0.82791; the bending moment is carried by the flanges alone and the web interaction branch is not activated. Nevertheless, a conservative evaluation is provided: replace the plastic bending ratio by the larger effective elastic-section ratio and evaluate the expression even outside its required branch.

[p2166] Conclusion. The prescribed girder passes. Shear resistance is 229.16 kN against 220 kN, utilisation 0.960, and requires the calculated flange contribution. The central and end stiffeners pass stiffness, crushing, out-of-plane buckling and conservative torsional checks. The effective bending section and the additional conservative interaction evaluation also pass.

[p2167] C096 Stainless girder under a new concentrated load

[p2168] 1 Actions material and classification

[p2169] The new central design load is 110 kN on the same 2500 mm span. Only support stiffeners are present. Keep the top flange laterally restrained. Support-stiffener design is expressly outside this task; the support-only web panel length is 2500 mm, not the 1250 mm half-span.

[p2171] Grade 1.4462 hot-rolled strip uses fy = 460 and fu = 700 N/mm² for the 4 and 12 mm components, Third Edition Table 3.1. Adopt E = 200000, G = 76923.08 N/mm², gamma-M0 = gamma-M1 = 1.1 and gamma-M2 = 1.25. To make the section calculation conservative, ignore the favourable support width at the 4 mm weld throats: use the full clear 500 mm web and full 98 mm flange outstands. The specified physical dimensions and weld throats are retained.

[p2175] Under this conservative full-width interpretation, both welded flange and web are Class 4, Third Edition Table 4.2. Use effective widths from Equations (4.1a) and (4.1c), Equation (4.2), and Tables 4.3–4.4. This deliberately avoids relying on a very small weld-toe deduction to classify the flange as fully effective.

[p2179] 2 Resistance to the concentrated force

[p2180] Use Third Edition 5.4.4, Figure 5.4 type a: force applied through one flange and resisted by web shear. For the prescribed 12 mm thick load-introduction plate, take its edge footprint along the beam as ss = 12 mm. This is a conservative explicit loading-detail selection. No additional 1:1 spreading through an unprovided plate height is credited; spreading within the beam flange is already in the effective loaded-length formula.

[p2187] The assumed branch for m2 is confirmed. Third Edition Equations (5.31)–(5.34) give the reduction and effective resistance length.

[p2191] 3 Effective section and transverse force interaction

[p2192] The tension flange remains 200 × 12 mm. With only the compression flange reduced, the initial centroid is found from the two flange areas and the gross 2000 mm² web. The flange centroids are z = ±256 mm. Third Edition 4.4.1 requires the web stress ratio from this effective-flange/gross-web section.

[p2199] The effective web strips are z = −250 to 76.546610 mm, and z = 197.680912 to +250 mm. Their thickness is 4 mm. Sum their rectangles with the 2400 mm² tension flange and 2349.06505 mm² compression flange, including the flanges’ own 12 mm thickness inertia.

[p2205] Retain the prEN 1993-1-5:2004 interaction definitions requested by the task: eta-1 from Equation (4.14), eta-2 from Equation (6.14), and the interaction in Equation (7.2). Here NEd = 0, so the effective-section term is MEd/(fy Weff/gamma-M0). These are the first-generation draft provisions used with the Third Edition, not a second-generation interaction rule [R10].

[p2209] 4 Support only web shear resistance

[p2210] Use Third Edition Equation (5.14) for a web with support stiffeners only, rather than introducing an imaginary middle stiffener. The clear web ratio 125 exceeds 52epsilon/eta = 30.2261, so shear buckling requires verification. Conservatively omit all flange contribution, as permitted in 5.4.3. The calculated slenderness exceeds 0.60/eta = 0.50, so use Equation (5.13b).

[p2216] Conclusion. The girder passes the concentrated-force resistance and the requested 2004 draft force–bending interaction. FRd = 116.97 kN exceeds 110 kN under the conservative 12 mm bearing-footprint selection. Support-only shear resistance is 196.50 kN against 55 kN. Because eta-3 = 0.27990 ≤ 0.5, no separate shear and bending interaction reduction is required, Third Edition 5.4.3. No support-stiffener verification is claimed within this case.

[p2217] C002 Notched unrestrained secondary beam

[p2218] 1 Section properties and local notch stability

[p2219] Adopt the 356 × 127 × 33 UKB properties from SCI P363 universal beam dimension and property tables: h = 349.0, b = 125.4, tw = 6.0, tf = 8.5 and root radius r = 10.2 mm; A = 4210 mm², Iy = 82.50 × 10⁶ mm⁴, Iz = 2.800 × 10⁶ mm⁴, It = 87900 mm⁴, Iw = 0.081 × 10¹² mm⁶ and Wpl,y = 543000 mm³. Use the printed precision of these property tables consistently. [R3]

[p2220] The flange thickness is below 16 mm, so fy = 275 MPa. In major-axis bending ε = √(235/275) = 0.92442. The flange outstand ratio is 5.82 below 9ε = 8.320; the clear web ratio is 311.6/6 = 51.933 below 72ε = 66.558. Thus the unnotched section is Class 1 in bending under EN 1993-1-1 Table 5.2. The plastic reference resistance is 543000 × 275/10⁶ = 149.325 kNm.

[p2221] For a single flange notch, use SCI P358 Section 4.5 Check 6, printed page 19. The notch depth and the S275 slender-web branch give:

[p2224] The local notch stability limits are satisfied. This does not remove the separate need to allow for the notch in overall lateral-torsional buckling.

[p2225] 2 Critical moment including the load height

[p2226] Use NCCI SN003b Equation (1), with C1 = 1.127 and C2 = 0.454 for a fork-supported beam under UDL, from its Table 3.2. Retain k = kw = 1 and g = 1 as specified. The load acts at the upper flange surface, so zg = h/2 = 174.5 mm, rather than at the shear centre. [R5]

[p2228] For L = 5000 mm:

[p2232] If load height were omitted, the same calculation would give 63.868 kNm. That is the shear-centre-loading reference and is not the critical moment for the stated upper-surface load.

[p2233] 3 Notch reduction and buckling resistance

[p2234] Use SCI P360 Section 3.4.2, Equations (3.1), (3.2) and the top-flange-loading branch (3.5). The local limits above also lie within the small-notch range: dn/h = 50/349 = 0.14327 and ln/L = 0.020. [R4]

[p2239] For the rolled-section method of BS EN 1993-1-1 6.3.2.3 and UK NA.2.17, h/b = 2.783 lies between 2 and 3.1. Select curve c, αLT = 0.49, λLT,0 = 0.4 and β = 0.75. The optional beneficial moment-distribution modification is omitted.

[p2242] Equation (6.57) also limits χLT to 1/λLT² = 0.212241. Therefore:

[p2244] Conclusion. The notch satisfies the local stability criteria. The design buckling resistance moment for the specified notched beam and upper-surface UDL is 31.69 kNm. No demand-to-capacity verdict is possible without an applied load magnitude.

[p2245] C003 — Question 21: actions on the roof bracing

[p2246] 1 Model and imperfection

[p2247] Use BS EN 1993-1-1:2005, 5.3.3, with its UK National Annex. The relevant span is the 9 m span of the bracing system, not the 3 m end-bay length or the 1.5 m restraint spacing. The six roof beams are equally loaded, as specified. Their coexisting design moment is 260 kNm each.

[p2248] Equation (5.12) gives the equivalent initial bow:

[p2250] For  and  mm:

[p2252] This is the collective system imperfection, not six independently added imperfections. The CHS 114 × 5 braces influence the supplied stiffness response; their member resistance is outside this task.

[p2253] 2 Compression-flange forces

[p2254] SCI P363, UKB dimensions table, gives an actual overall depth  mm for 356 × 171 × 51 UKB. Its other dimensions are , ,  mm. EN 1993-1-1 equation (5.14) expressly uses the overall depth, rather than the distance between flange centroids:

[p2257] No external axial compression is supplied for the beams, so no additional axial component is introduced.

[p2258] 3 Initial stabilizing and wind actions

[p2259] For a first-order bracing analysis, include bracing flexibility through equation (5.13):

[p2261] With force in kN,  m and the displacement in mm:

[p2263] The initial rigid-bracing value is  kN/m. Apply the stipulated gable tributary model: the roof takes half the wall-height wind action.

[p2265] Wind is already a design pressure. No further wind factor is applied. The roof-wind resultant is  kN, half the full gable wind  kN.

[p2266] 4 Flexibility update and interpretation of the supplied responses

[p2267] The given analysis pairs are retained exactly: 7.92 kN/m gives 0.406 mm, and 8.07 kN/m gives 0.422 mm. They are software responses at those specified loads; they are not relabelled as responses at the independently calculated loads above.

[p2268] The tabulated nominal section depth and unrounded imperfection give 7.96667 kN/m initially, differing from 7.92 by 0.04667 kN/m, or 0.59%. Consequently an exact fixed-point solution cannot be claimed merely by attaching either supplied displacement to a different load level.

[p2269] First use the given displacement values directly in the Eurocode update:

[p2270] The last stabilizing-load change is  kN/m, about 0.113%. This demonstrates that the flexibility correction is small and that the result is close to 6.15 kN/m.

[p2271] To make the final action consistent with the two specified response points, adopt a local affine load-displacement approximation, rather than inventing another software result:

[p2273] Here  is in mm and  in kN/m. This is a short extrapolation beyond the last supplied point, not a global nonlinear stiffness model. Substitute :

[p2275] The feedback multiplier is only , confirming convergence of this local iteration. It gives:

[p2277] The difference from the direct 0.422 mm update is only 0.00388 kN/m. Thus 6.15 kN/m is a stable reporting value under the stated interpretation.

[p2278] 5 Final action resultants

[p2279] Round upward for a convenient design action:

[p2281] Keep the combined wind action separate:

[p2283] Before upward rounding, the two resultants are 55.383 and 73.383 kN. The stabilizing action is an equivalent imperfection action for bracing design; it is not an additional physical wind pressure.

[p2284] If the 1.5 m marked spacing is used to discretize this UDL, equivalent interior station forces are 9.24 kN stabilizing and 12.24 kN combined. Half-width end tributaries give 4.62 and 6.12 kN. This converts the line action into nodal loading; it does not establish individual brace axial forces without a complete nodal model.

[p2285] Conclusion. Adopt the stabilizing line action 6.16 kN/m and its 55.44 kN resultant, separately from the combined 8.16 kN/m / 73.44 kN wind-plus-stabilizing action. The treatment of the supplied response mismatch and the local convergence assumption are explicit. Brace-member resistance is not assessed.

[p2286] C006 — Question 19: S275 UKB beam

[p2287] 1 Characteristic actions and UK combinations

[p2288] The two variable point loads belong to the same correlated variable action; neither is reduced as an independent accompanying action. Explicitly adopt the ordinary non-storage floor value  from EN 1990 UK NA Annex A1. The precise occupancy is unspecified, so this is a stated selection rather than a supplied fact.

[p2289] For the UK alternatives (6.10a)/(6.10b), use . The numerical developments are:

[p2292] The C loads are half the B loads:  and  kN.

[p2293] The given 3.7 / 140 / 70 loads are rounded 6.10b values. The 6.10a UDL is larger, so larger 6.10b point loads alone do not prove that combination controls every frame response. As instructed, verify the member using the supplied upstream moment/shear envelope; full-frame combination reconstruction is outside scope.

[p2294] That envelope gives  kNm absolute maximum at A, compared with 223 at D and sagging 134/78 at B/C. Maximum shear is 137 kN. Bottom-flange point loads do not restrain LTB:  mm.

[p2295] 2 Section, classification and resistance

[p2296] P363 properties of 457 × 191 × 67 UKB are , , , , ,  mm², ,  mm⁴, ,  mm³. Use , .

[p2297] With , flange ratio 6.34 <  and web bending ratio 48.0 < . The section is Class 1 (Table 5.2).

[p2298] For shear buckling, 48.0 < , so no separate unstiffened-web shear-buckling check is triggered. The shear area is:

[p2301] Since 137 < 324.97 kN, no shear reduction of bending is required.  kNm > 260; utilization 0.643.

[p2302] 3 Direct LTB calculation

[p2303] The supplied elastic values give . End restraints prevent lateral displacement and twist while allowing minor-axis rotation and warping.

[p2304] Use the UK rolled-section method, 6.3.2.3. Here , so curve c has , with , :

[p2306] The UK modification is  and .

[p2309] 4 Blue Book check and applicability

[p2310] P363 gives approximately  kNm and  kN, consistent with rounded section properties. At 9.0 m its S275 UKB table gives  kNm for the largest tabulated factor . Use that conservative value because 2.50 < 2.65052. Thus ; direct and table routes agree.

[p2311] Point loads and reactions require consideration of EN 1993-1-5 Section 6 transverse-force provisions when bearing lengths/details are available. Detailed local resistance, vertical deflection, full-frame analysis and eigenvalue reconstruction remain outside scope.

[p2312] Conclusion. The fixed S275 UKB passes the developed ULS checks for the supplied envelope. The load table records both UK combinations and the occupancy assumption.

[p2313] C008 — Question 18: S355 UKC beam

[p2314] 1 Supplied actions, length and properties

[p2315] The governing absolute moment is the A hogging value,  kNm, not the 320 kNm sagging value. Maximum shear is 225 kN. Intermediate bottom-flange loads give no LTB restraint, so  mm. End connections provide the supplied fork LTB conditions despite their in-plane moment resistance.

[p2316] P363 UKC properties for 305 × 305 × 97 are , , , , ,  mm², ,  mm⁴, ,  mm³. S355 has  for  mm. Use UK .

[p2317] 2 Classification, shear and bending

[p2318] With , flange ratio  exceeds Class 2  but is below Class 3 . Web bending ratio 24.9 is below . Thus the section is Class 3 because of the flange, requiring the elastic modulus.

[p2319] The unstiffened web ratio 24.9 is below the 6.2.6(6) shear-buckling trigger  with UK . No separate shear-buckling resistance calculation is needed.

[p2320] EN 1993-1-1, 6.2.6(3)(a), gives:

[p2323] Since 225 <  kN, no shear-induced bending reduction is required (6.2.8). The Class 3 moment resistance is:

[p2325] 3 Direct LTB calculation

[p2326] Use the supplied elastic results for this section and support model. The moment-distribution factor is .

[p2327] Adopt 6.3.2.3 and the UK NA rolled-section method: curve b,  for , , . P363 Note 8.1 gives the UK distribution modification :

[p2331] Apply both caps: .

[p2333] 4 Blue Book verification and scope

[p2334] P363 S355 tables give approximately  kN and  kNm. The small bending difference arises from displayed property rounding. The table also classifies this S355 section as Class 3.

[p2335] On printed page D-95, at 9.0 m,  kNm for  and 416 kNm for 1.35. Choose the conservative available factor 1.13 because : . No resistance interpolation is needed. Both methods pass.

[p2336] The B/C concentrated loads and support reactions activate applicability of EN 1993-1-5 Section 6 transverse-force/bearing provisions. Bearing lengths/details are not supplied and detailed resistance is explicitly outside this task. This observation does not shorten the 9000 mm LTB length. Vertical deflection and full-frame reconstruction are also excluded.

[p2337] Conclusion. The fixed S355 UKC passes the supplied ULS envelope for shear, Class 3 bending and LTB.

[p2338] C016 — Question 12: two-sided beam end plates

[p2339] 1 Table route and compatibility

[p2340] Use SCI P358, 4.5, partial-depth end-plate Checks 1–10, with BS EN 1993-1-8. Adopt , bolt/weld , and the UK cross-section fracture factor 1.1 where P358 Checks 9/10 specify it. Webs and plates use , .

[p2341] P358 Table G.4 gives these standard single-notch entries:

[p2342] The smaller actual plate, 200 × 10 at 140 mm gauge, differs from the standard entry and needs the detailed checks below. The larger detail matches. Both demands are below the table resistance; notch lengths 120 and 110 mm are below 182 and 174 mm. Table G.1 defines the notch-length convention, including the allowance for plate thickness.

[p2343] The standard S275 minimum supporting thicknesses are 3.7 and 3.9 mm at full table resistance. A conservative two-sided screen gives  mm < 13.1 mm. Because the connections are unequal and the smaller gauge differs, confirm the supporting web directly.

[p2344] P363 gives  for the smaller beam and  for the larger. The support has , , , .

[p2345] 2 Detailing, welds and procedure applicability

[p2346] Plate heights are  and  mm, exceeding  and 319.86 mm. Transverse edges are  mm. All edge/pitch dimensions satisfy EN 1993-1-8 Table 3.3. The 50 mm notch clears the largest  mm. The specified lower-flange chamfer clears the smaller beam’s bolts.

[p2347] P358 Check 2 requires  for S275 webs. The 6 mm leg weld has  mm > 3.80 and 4.04 mm. Its double-line shear resistance is:

[p2349] Checks 4–6 and 8–10 apply. Check 7 is excluded because both beams are restrained against LTB. Tying Checks 11–15 have no supplied demand and lie outside this ULS shear task. Checks 3 and 16 are not applicable in the procedure. No separate classification is imposed on the short notches, as instructed.

[p2350] 3 Supported webs and notches

[p2351] P358 Check 4 uses :

[p2353] These reproduce the table’s rounded 394/621 kN. For notch bending, conservatively omit root fillets and form the remaining tee from the bottom flange and web. Remaining depths are  and 483.1 mm. From the bottom face:

[p2355] Use the parallel-axis theorem and :

[p2356] For the last row use P358 Check 5:  and . Both shears exceed half this resistance, so:

[p2358] The reduction quantities are 0.04493 and 0.14901, giving  and 139.84 kNm. Each beam uses its own clear notch length:

[p2360] Both pass. For local stability (Check 6), , and  and 52.78 are both below the S275 threshold 54.3. The permitted notch length is therefore : 120 < 412.8 and 110 < 533.1 mm.

[p2361] 4 Bolts and end-plate failure paths

[p2362] A threaded M20 8.8 bolt has  kN. P358 Check 8 includes a 0.8 allowance for accompanying tension. Group resistances are  and  kN.

[p2363] Plate bearing coefficients are  and :

[p2365] Demands are 42.50 and 45.83 kN per bolt. Thus the reduced bolt shear controls each group, and both groups pass.

[p2366] P358 Check 9 requires gross shear, net rupture and the two symmetric outer block paths:

[p2370] Both heights exceed  mm; the short-plate half-tension block branch and additional in-plane-bending branch are excluded by the procedure.

[p2371] 5 Supporting web with both connections

[p2372] Use P358 Check 10 for two supported beams. The given four-row boundary distances give ,  mm. The two additional rows reduce physical lower clearance by 140 mm, leaving it above 70 mm.

[p2373] For the full six-row region:

[p2375] Per vertical shear plane,  kN, against  kN. Even assigning all 445 kN to the shorter four-row region passes its 769.56 kN gross / 794.97 kN net resistances.

[p2376] Supporting-web bearing has , :

[p2378] At a shared bolt,  kN < 174.15 kN. Both connection forces are included. The support’s global span loading is not supplied; this is the requested local connection check.

[p2379] Conclusion. The fixed plates, bolts and 6 mm welds pass the developed ULS checks, including unequal two-sided loading and separate notch lengths.

[p2380] C040 Unstiffened base with a twelve millimetre flange weld

[p2381] 1 Geometry materials and factors

[p2382] For the 305 × 305 × 118 UKC, SCI P363 gives h = 314.5, b = 307.4, tf = 18.7, tw = 12.0, r = 15.2 and clear web depth d = 246.7 mm; A = 15000 mm² and Wpl,y = 1960000 mm³. [R3, UKC dimensions and properties tables]

[p2383] Use column fy = 345 and fu = 470 MPa; for the 50 mm S275 plate use fy,p = 255 and fu,p = 410 MPa. For C30/37 concrete, fcd = 0.85 × 30/1.5 = 17.0 MPa. Retain the prescribed fjd = fcd = 17.0 MPa. Use γM0 = 1.0 and bolt/weld γM2 = 1.25. An M24 grade 8.8 bolt has fub = 800 MPa and tensile stress area As = 353 mm². [R2, Tables 2.1, 3.1 and 3.4; R3 bolt data; R6 Table 4.1]

[p2384] For fillet welds, S275 is the weaker connected material, so fu = 410 MPa and βw = 0.85 from EN 1993-1-8 Table 4.1. The specified equal-leg 12 mm weld has a = 12/√2 = 8.4853 mm.

[p2385] 2 Column flange forces and base resultants

[p2386] Use compression magnitude Nc as positive in the following equations. The column flange centroids are separated by zf = h − tf = 295.8 mm, and are 147.9 mm from the column axis. Column flange resultants are:

[p2388] The tension resultant in the base acts at the bolt line 225 mm from the axis, while the compression resultant acts at the compression flange centroid. Their lever arm is 225 + 147.9 = 372.9 mm. Thus:

[p2390] Use N in N and M in Nmm when substituting the mm lever arms.

[p2391] For example, Situation 2 gives T = [350 × 10⁶ − 350000(147.9)]/372.9 = 799772 N. These base T-stub forces differ from the column flange forces because their resultant positions differ. Compression components are governed by Situation 1; tension components and the tension flange weld are governed by Situation 2.

[p2392] 3 Compression T stub and column compression component

[p2393] Use EN 1993-1-8 6.2.5, Equations (6.4) and (6.5):

[p2395] The flange T-stub effective dimensions are:

[p2400] The required plate projections fit: c = 111.803 < (600 − 314.5)/2 = 142.75 mm in the bending direction and < (600 − 307.4)/2 = 146.30 mm transversely. The flange bearing strips do not overlap: 2c = 223.607 < h − 2tf = 277.1 mm. The compression check is 2145.347/2187.331 = 0.981, satisfactory.

[p2401] The column flange ratio 7.09 and web ratio 20.6 are below the Class 1 uniform-compression limits 9√(235/345) = 7.428 and 33√(235/345) = 27.236. For the column flange plus adjacent web, use EN 1993-1-8 6.2.6.7, Equation (6.21), as referred to by the column-base component model in 6.2.8:

[p2404] This component includes the compression flange and the adjacent web. Substituting only the flange area would omit that web contribution.

[p2405] 4 Tension plate and anchor steel

[p2406] Use the equivalent T-stub model in EN 1993-1-8 6.2.4 and 6.2.6.11, with the supplied m = 60 mm. Adopt e = 75 mm and n = min(e, 1.25m) = 75 mm. Determine the controlling effective length from the applicable base-plate yield-line patterns.

[p2407] For the single line of four anchors use the base-plate yield-line patterns in SCI P398 Section 5.7 Step 3, Table 5.3, supporting EN 1993-1-8 6.2.6.11 and Table 6.6. Set nbolts = 4, p = 150, e = ex = 75, mx = 60 and plate width bp = 600 mm. The two circular effective-length candidates are nboltsπmx = 753.982 mm and (nbolts/2)(πmx + 2e) = 676.991 mm. The noncircular candidates are:

[p2408] The outer anchors lie beyond the flange tips, so the corner/end patterns must be included rather than assuming an indefinitely wide flange. All listed patterns exceed the single-curvature length of 300 mm. Adopt Σleff,1 = Σleff,2 = 300 mm, the minimum. The explicit mx = 60 mm preset governs the local bolt-to-weld geometry. [R14, Table 5.3]

[p2410] The individual bolt tension resistance from EN 1993-1-8 Table 3.4 is:

[p2413] The Table 6.2 prying threshold, using the summed effective length and all four bolt areas consistently, is:

[p2415] The anchor elongation-length expression in Table 6.2 includes 8d + tp before adding grout, washer and nut terms, so Lb ≥ 8(24) + 50 = 242 mm > Lb*. The no-prying branch is applicable. It gives:

[p2418] For completeness, the corresponding three prying-branch values would be 4Mpl,1/Rd/m = 3187.500 kN, [2Mpl,2,Rd + nΣFt,Rd]/(m + n) = 1160.173 kN, and 813.312 kN. Bolt steel controls either branch.

[p2420] Anchor embedment, concrete breakout and pull-out need the actual anchorage detail, which is not supplied. The resistance above is the plate and anchor-steel component resistance, not a calculated foundation anchorage resistance.

[p2421] 5 Flange and web welds

[p2422] Adopt a continuous weld on the outer flange edge and on both accessible inner straight edges, excluding the root radii. Deduct 2a from each of these three runs in accordance with EN 1993-1-8 4.5.1:

[p2424] Use the directional method, EN 1993-1-8 4.5.3.2. For the flange force normal to the plate, σ⊥ = τ⊥ and τ∥ = 0:

[p2428] The specified 12 mm leg tension flange weld passes. Its directional resistance for this force orientation is 1207.399 kN, above 1008.232 kN. The flange weld should not be rejected using only the more conservative simplified isotropic weld-strength method when this permitted directional check is satisfied.

[p2429] Because the column end is sawn and bears directly on the plate, compression transfers by contact; the compression flange weld is not required to transmit the whole bearing force. Nominal attachment welds are still required for assembly and handling. [R2, 6.2.2(6)]

[p2430] For the horizontal shear, the simplified weld strength is fvw,d = 410/[√3(0.85)(1.25)] = 222.789 MPa. Provide two web weld runs over the 246.7 mm clear straight web, with at least a = 3 mm, the minimum throat in 4.5.2. Their effective total length is 2(246.7 − 6) = 481.4 mm and resistance is 3(481.4)(222.789)/1000 = 321.752 kN > 75 kN. A 5 mm leg weld gives at least that throat. The prompt does not prescribe an existing web weld size, so this is the required provision.

[p2431] Conclusion. The compression plate/concrete component, column compression component, tension plate and anchor steel pass the stated model. The fixed 12 mm leg tension flange weld passes by the directional method. Provide the web weld stated above and verify the foundation anchorage from its actual embedment detail. The governing calculated utilization among the plate and bolt checks is 0.983.

[p2432] C046 — Question 13: SHS tension member and tee

[p2433] 1 Properties, factors and detailing

[p2434] Use EN 1993-1-1, 6.2.3; EN 1993-1-8, Table 3.4, 3.10.2 and 4.5.3; and SCI P363 property/bolt/weld tables. The 100 × 100 × 6.3 hot-finished SHS has  mm²,  mm⁴ and  mm³. The 127 × 152 × 21 UKT has , , , ,  mm; its bolt-region web is trimmed to the specified 120 mm.

[p2435] Use S355 , , , UK net-fracture , and bolt/weld . For M20 8.8, , , . Edges 30 > 26.4 mm, end 40 > 26.4 mm and transverse pitch 60 > 52.8 mm satisfy Table 3.3.

[p2436] 2 SHS and tee resistance

[p2438] Apply the prescribed 2.5:1 spread through the tee flange, ignoring its root:

[p2440] Credit two directly loaded SHS walls only:  mm² and  kN > 140.

[p2441] At the tee bolt section:

[p2443] For block tearing use the connection factor  from EN 1993-1-8, distinct from the UK member net-fracture factor. For the symmetric two-bolt block,  mm² and  mm². EN 1993-1-8, 3.10.2 gives:

[p2445] The two outer paths have the same transverse ligament  mm. Check also a conservative eccentric single-bolt outer block:

[p2447] 3 Bolts

[p2448] The critical tee-web coefficients are , :

[p2450] Threaded shear resistance is  kN. The group is controlled by  kN > 140. Demand is 70 kN per bolt. Bearing in the unspecified mating component requires an equally adequate detail; its dimensions are not invented.

[p2451] 4 Fixed 6 mm weld: separate methods

[p2452] The throat is  mm. Although continuous all round, conservatively credit only  mm. Each length exceeds  and 30 mm. Continuous returned welds have no unwelded-end deduction. Use S355 .

[p2453] The simplified method, 4.5.3.3, gives:

[p2455] Thus : the fixed weld fails the simplified method.

[p2456] For the directional method, force is transverse to the effective weld lengths.  N/mm, so  MPa, . Clause 4.5.3.2 requires:

[p2459] Equivalently  kN. Utilization is 0.824: directional method passes. This permitted alternative is adopted explicitly.

[p2460] 5 Toughness and Blue Book comparison

[p2461] Use the supplied 95 kN toughness action:

[p2463] For internal steelwork use −5°C. Radiation and elevated strain-rate adjustments are zero; hot finishing introduces no cold-forming penalty. Adopt welded-moderate detail, , because no exceptional hard point or severe long attachment is specified.

[p2464] SCI ED007, 2.3 and Appendix A Table A.1 / PD 6695-1-10 incorporate these adjustments. Conservatively round stress ratio up to 0.15, selecting column 5. S355 J0 has limiting thickness 67.5 mm > 6.3 mm. Select S355J0H as the minimum hot-finished SHS quality; S355J2H also satisfies it. A generic JR thickness row does not justify specifying an unavailable S355JRH grade. Tee subgrade is outside scope.

[p2465] P363’s SHS tension table gives approximately 824 kN, matching 823.60. Its M20 8.8 shear table gives 94.1 kN. Its weld table / Note 11.2 gives approximately 1.01 kN/mm longitudinal and 1.24 kN/mm transverse for a 4.2 mm throat, reproducing 138.8 and 170.0 kN on 137 mm. Bearing uses the actual edges/end distance, not a maximum-bearing table value.

[p2466] Conclusion. The member, spread connection, tee, block paths and bolts pass. The 6 mm weld is accepted by the directional method; the simplified method fails. The separate outcomes must remain visible.

[p2467] C055 — Question 17: welded hollow-section roof truss

[p2468] 1 Coordinates and loading

[p2469] Use the prescribed pin-jointed axial model.  mm and  mm. Preserve the 30° diagonals using  mm and  mm. Bottom panel lengths are 3751.289 / 6497.423 / 3751.289 mm, consistent with rounded labels.

[p2470] Permanent roof/services load is 0.90 kN/m². The 0.60 kN/m² variable load is maintenance, not snow. Adopt the conservative fundamental equation (6.10), , permitted by EN 1990 and its UK NA:

[p2472] Apply  downward at B, D, G and  kN at A/H. Total is 177.66 kN;  kN, . Treat the 0.90 kN/m² as the supplied permanent-load basis; no extra self-weight is added to the prescribed nodal loading.

[p2473] 2 Analysis and section selection

[p2474] For each member assemble , , into a 14 × 14 matrix. Restrain  and solve. With seven nodes and eleven members,  for the stable determinate truss. Positive axial force denotes tension.

[p2475] Select S355J2H hot-finished SHS to EN 10210, using P363 properties:

[p2476] Use , , . With , all ratios are below uniform-compression Class 1  (EN 1993-1-1 Table 5.2). Use the supplied  joint-to-joint length for every compressed member in each checked direction; external out-of-plane stability is provided as stated.

[p2477] 3 Member forces and resistance

[p2478] Hot-finished SHS use curve a,  (Table 6.2):

[p2481] No holes occur in the welded tension members; yielding governs over the unreduced net-fracture expression.

[p2482] For the top chord,  kN, , . For BC/EG, , ,  kN. CD/DE are tensile under this gravity load, so their longer lengths do not attract a compression reduction.

[p2483] 4 Serviceability with independent virtual-work check

[p2484] Use  kN/m²:  kN at B/D/G and 15.75 kN at A/H. Because the load pattern is unchanged, .

[p2485] The selected-area stiffness model gives vertical displacements A=0, B=−27.318, C=−27.943, D=−28.179, E=−27.943, G=−27.318, H=0 mm. Reproduce the D displacement with a unit downward load at D:

[p2487] Use N and mm units in the sum:  mm, agreeing with the stiffness solution.

[p2489] Conclusion. Selected members pass axial strength/buckling and deflection. Top-chord compression governs ULS. Detailed node/weld design and whole-building stability are outside scope.

[p2490] C066 — Question 14: hybrid welded girder

[p2491] 1 Actions, material strengths and class

[p2492] Use EN 1993-1-1, 6.2 and 6.3.2.2, and EN 1993-1-5, Sections 3–5, 7 and 8. UK resistance factors are . Select S460N to EN 10025-3 for the unspecified S460 delivery condition: at 20 mm,  MPa. The 12 mm S355 web has  MPa. Apply this thickness basis consistently.

[p2494] Clear web depth . Flange outstand , , . The flange exceeds Class 2 , but is below Class 3 . The web ratio is 121.67, above even the bending Class 3 limit . Use a Class 4 effective section.

[p2495] The hybrid ratio  satisfies EN 1993-1-5, 4.3(6). Cap web stress at 355 MPa, and use flange-strength epsilon in its effective-width calculation.

[p2496] 2 Flange shear lag and plate buckling

[p2497] Since  mm, assess shear lag (3.1). There are no longitudinal stiffeners, so , . Table 3.1 gives:

[p2499] Adopt the conservative elastic shear-lag option in 3.3(1)(a). With junction stress  MPa, Figure 3.3 gives  MPa at the free edge, and .

[p2500] For flange buckling,  and . The outstand reduction , so . Combine this with the conservative elastic shear-lag area:

[p2502] Apply the same shear-lag area reduction to the tension flange. The web effective compression width and neutral axis are solved together using 4.4/Table 4.1.

[p2503] 3 Hybrid equilibrium stress-block iteration

[p2504] Let  at gross mid-depth, with compression positive above neutral axis . Flange centroids are at ±740 mm. Set the upper flange to 440 MPa:

[p2506] For plate buckling use the underlying elastic ratio , where , . For :

[p2509] Retain the full tension web, the compression strip  next to the top flange and strip  next to the neutral axis. Iterate:

[p2511] The converged values are , , , , , , ,  mm. Flange stresses are +440.00 and −398.53 MPa;  MPa/mm.

[p2512] The retained web intervals are ,  and  mm. Their forces are −1619.317, +371.693 and +917.101 kN. The flange resultant is +330.523 kN, balancing the web’s −330.523 kN.

[p2513] Integrate . The three web moment contributions are 804.648, 68.335 and 570.234 kNm; total 1443.217 kNm. Flanges contribute 4946.066 kNm:

[p2515] This development includes local buckling, shear lag, the neutral-axis shift and web yielding. A single effective modulus multiplied by 440 MPa without the web stress cap would not represent this hybrid section.

[p2516] 4 Lateral-torsional buckling

[p2517] Adopt fork supports: lateral translation and twist restrained, minor-axis end rotation and warping free; . Use the stated non-destabilizing load line. Gross rectangular elastic properties are:

[p2518] For example, , and . With ,  MPa and the SN003b simply supported UDL factor :

[p2520] Use the general LTB method, EN 1993-1-1, 6.3.2.2. A welded section with  uses curve d,  (Table 6.4). Use the characteristic hybrid effective-section resistance  kNm:

[p2523] LTB utilization is 0.908. Elastic buckling uses gross stiffness; strength and member slenderness use the hybrid effective-section resistance.

[p2524] 5 Shear and flange-induced buckling

[p2525] For transverse stiffeners at supports only, use EN 1993-1-5, 5.3(3), equation (5.5):

[p2527] For non-rigid end posts, Table 5.1 gives . Ignore helpful flange shear contribution:

[p2529] The shear ratio is 0.757. Maximum moment occurs at zero shear. Where  kN,  m and  kNm. In the higher-shear region, the section-bending ratio is below 0.231. Bounding the Section 7.1 interaction addition conservatively by  gives a total below 0.496, so interaction does not overturn the result.

[p2530] For flange-induced buckling, 8(1), equation (8.1), use  for the effective elastic bending route:

[p2532] Conclusion. The developed effective-section, LTB, shear and flange-induced buckling checks pass. LTB governs. End-stiffener connection design is not defined by the supplied dimensions and is not added to this member assessment.

[p2533] C079 — Question 23: unprotected heating and R90 encasement

[p2534] 1 Thermal model and section factors

[p2535] Use EN 1993-1-2:2005, 3.4.1.2 and 4.2.5.1–4.2.5.2, together with EN 1991-1-2, 3.1 and 3.2.1. This is a thermal task. The critical steel temperature is the prescribed 598.5°C; no mechanical resistance calculation or replacement critical temperature is introduced.

[p2536] ArcelorMittal’s HE 340 B tables give , , , ,  mm, area  mm² and full exposed contour  mm. Use the tabulated contour, including the roots, rather than an inconsistent sharp-corner perimeter.

[p2539] For an I-section under nominal fire exposure, EN 1993-1-2 equation (4.26a) gives:

[p2541] Thus the effective unprotected heating factor is  m⁻¹. The protected hollow-encasement factor is  m⁻¹; do not multiply it by the unprotected shadow factor.

[p2542] Where the prompt is silent, select the EN standard-fire assumptions: initial steel temperature 20°C, convection coefficient 25 W/(m²K), steel emissivity 0.7, fire emissivity/configuration factor 1.0, and steel density 7850 kg/m³. Use a 0.5 second explicit step with gas temperature sampled at each step start. These are declared analytical choices; the time step is below the 5 second unprotected limit in 4.2.5.1(4).

[p2543] 2 Unprotected temperature at 30 minutes

[p2544] The standard gas-temperature curve, with time in minutes, is:

[p2546] At 30 minutes, °C. Net heat flux is:

[p2548] Use the temperature-dependent carbon-steel heat capacity from 3.4.1.2, in J/(kgK):

[p2549] Apply equation (4.25):

[p2551] Starting at 20°C and taking 3600 steps to 1800 seconds gives:

[p2553] The steel temperature is below the gas temperature and is near the high-heat-capacity range. Constant  is not used for this unprotected calculation.

[p2554] 3 Initial hollow-encasement thickness

[p2555] Use the specified gypsum properties  W/(mK),  J/(kgK),  kg/m³. For hollow encasement use the bounding-rectangle inside perimeter,  m⁻¹ (4.2.5.2(4), Table 4.3). No extra clearance benefit is credited.

[p2556] Establish the initial thermal thickness without protection heat storage, on the prescribed correction/nomogram steel basis  J/(kgK),  kg/m³:

[p2558] For example, the coefficient is , with  in m and  in seconds. Integrate to 5400 seconds, then solve °C. The result is:

[p2560] This is a numerical evaluation of the heat-balance method underlying the nomogram. No unprovided chart reading or case-specific reference value is assumed.

[p2561] 4 Protection heat storage and iteration

[p2562] EN 1993-1-2 equation (4.27) defines the protection-to-steel heat-capacity ratio:

[p2564] At the initial thickness, . The corrected update is:

[p2566] Use  and set negative  to zero while gas temperature rises. Keep the prescribed constant steel heat capacity in this correction calculation.

[p2567] For an explicit correction iteration, compute  from the previous thickness, freeze it while solving the thermal equation for a new thickness, and repeat:

[p2568] The converged full root is  mm, ,  and . The storage correction therefore reduces the calculated thickness by:

[p2570] 5 Nominal thickness and thermal interpretation

[p2571] Select 15 mm nominal encasement, above the corrected requirement. Relative to the unrounded initial thickness, this is a 0.8547 mm / 5.39% reduction. If 5 mm increments are applied to both sizing stages, the initial 15.855 mm would round to 20 mm and the corrected selection to 15 mm; that is a 5 mm / 25% nominal reduction under that rounding convention.

[p2572] As a separate final thermal check, use the same equation (4.27) and 0.5 second scheme, now with the full temperature-dependent steel , rather than the correction preset. The minimum calculated thickness is 13.9305 mm; the selected 15 mm gives:

[p2574] The temperature margin is 23.605°C. This check does not change the prescribed 600 J/(kgK) used in the heat-storage correction; it is an additional evaluation using the physical temperature-dependent steel property.

[p2575] Qualitatively, bare steel heats rapidly at first, then lags strongly around the heat-capacity peak near 735°C. The specified steel law reaches about 5000 J/(kgK) there, reducing the rate of temperature rise while the gas continues heating. After that peak, heat capacity falls and heating accelerates relative to the peak region. The gypsum adds thermal resistance, and its stored heat further delays steel heating. The algebraic heat-storage correction is not a substitute for product-specific dehydration or integrity behaviour.

[p2576] Conclusion. The independent thermal calculation gives approximately 732.2°C for the unprotected profile at 30 minutes. Select 15 mm hollow gypsum encasement for the prescribed 598.5°C R90 temperature limit, under the supplied constant protection properties and the assumption that the encasement remains intact. Mechanical member resistance and point-by-point reconstruction of plotted curves are outside scope.

[p2577] C080 — Question 20: HEB 340 column and R90 protection

[p2578] 1 Fire action, length and classification

[p2579] Use EN 1993-1-2:2005 recommended values where no National Annex is specified. Retain preset ,  MPa. Use  (2.3).

[p2581] The supports are fixed in the braced fire model. Adopt  mm (4.2.3.2). ArcelorMittal HE 340 B tables give , , , , ,  mm², ,  mm⁴ and exposed contour 1810 mm.

[p2582] For fire classification,  (4.2.2). Flange . Web . The section is Class 1 in fire.

[p2583] On the supplied material basis:

[p2585] 2 Consistent critical-temperature iteration

[p2586] Use direct temperature-dependent member resistance, 4.2.3.2, equations (4.5)–(4.7). Do not substitute the simplified expression (4.22), which excludes instability. At each trial temperature interpolate both Table 3.1 factors linearly, then calculate:

[p2590] Solving  gives 603.597°C. Major-axis slenderness is then 0.238789; the minor axis governs. The 600/700°C endpoints  and  are used consistently in slenderness and resistance.

[p2591] 3 Unprotected assessment in three domains

[p2592] The supplied external result is 999.7°C after 90 minutes. Temperature domain: 999.7 > 603.597°C, so fail. At 999.7°C, , , , :

[p2594] Resistance utilization is : fail. The supplied 20.3 minute crossing corresponds to the original 598.5°C comparison temperature. It is not the exact external crossing time for the newly calculated 603.597°C. An independent time-domain calculation follows.

[p2595] 4 Independent thermal consistency integration

[p2596] Use initial 20°C, the supplied 0.5 second forward steps and start-of-step gas temperature, convection 25 W/(m²K), steel emissivity 0.7, fire emissivity/configuration 1, density 7850 kg/m³. Standard gas temperature is .

[p2597] The contour section factor is  m⁻¹. The box factor is  m⁻¹. For an I-section under nominal fire, 4.2.5.1 gives:

[p2599] Use the forward heat balance:

[p2601] Use the full carbon-steel heat capacity from 3.4.1.2, J/(kgK):  below 600°C;  for 600–735°C;  for 735–900°C; and 650 above 900°C. Retain the heat-capacity peak.

[p2602] After 10800 steps, °C, agreeing with 999.7°C to displayed precision. Interpolate within the first 0.5 second step crossing 603.597°C:  minutes. This is the independent model’s time, not an additional external-software output. Time-domain assessment fails: 20.57 < 90 minutes.

[p2603] 5 Hollow gypsum protection and heat storage

[p2604] For hollow encasement use  m⁻¹ (4.2.5.2(4), Table 4.3), with preset  W/(mK),  J/(kgK),  kg/m³. Use the section bounding rectangle; take no benefit for extra clearance.

[p2605] First neglect protection heat storage, using preset steel ,  for the nomogram basis. Integrate  and solve for 603.597°C at 90 minutes. The initial thickness is  mm. This numerical thermal method uses the heat balance underlying the nomogram; no unprovided chart reading is invented.

[p2606] Include the heat-storage correction from equation (4.27):

[p2609] Take  during increasing gas temperature. At the initial thickness, , . Iterating thickness with the preset steel heat capacity gives  mm, , , . These quantify the protection heat-storage correction.

[p2610] For the final verification, use full equation (4.27), temperature-dependent carbon-steel , the same 0.5 second start-sampled scheme, and . A separate root gives 13.706 mm at the critical temperature. Select the next 5 mm increment above both corrected requirements: 15 mm.

[p2611] At 15 mm, °C < 603.597°C. The corresponding , , :

[p2613] Utilization is 0.835. This is a calculated thickness for the specified constant protection properties and an intact four-sided encasement; it is not a tested classification for a particular gypsum product.

[p2614] Conclusion. The unprotected HEB fails R90. The critical temperature is 603.6°C and independent unprotected crossing time is 20.57 minutes. The idealized 15 mm hollow gypsum encasement passes the declared thermal and member-resistance checks at 90 minutes.

[p2615] C087 IPE 400 end span with alternative restraints

[p2616] 1 Actions properties and section resistance

[p2617] The checked member is the 6 m IPE 400 end span, not the 9 m IPE 600 central span. Use maximum absolute bending 114.3 kNm and shear envelope 75.9 kN. The shear and moment extrema need not occur at the same section; checking their envelope together is conservative for the interaction screening.

[p2618] ArcelorMittal IPE section tables give h = 400, b = 180, tw = 8.6, tf = 13.5, r = 21, A = 8450 mm², Iy = 231.30 × 10⁶ mm⁴, Iz = 13.18 × 10⁶ mm⁴, It = 511000 mm⁴, Iw = 490 × 10⁹ mm⁶, Wpl,y = 1307000 mm³, Wel,y = 1160000 mm³ and Av,z = 4270 mm². [R9, IPE dimensions and properties tables]

[p2619] Use fy = 355 MPa and ε = 0.813617. In pure bending, EN 1993-1-1 Table 5.2 gives:

[p2622] The cross-section is Class 1. Its resistance checks are:

[p2625] For shear buckling, use the clear web between flanges hw = 400 − 2(13.5) = 373 mm. The EN 1993-1-1 6.2.6(6) screening criterion, with EN 1993-1-5 recommended η = 1.2, is hw/tw ≤ 72ε/η. Here 43.372 < 48.817, so no web shear-buckling calculation is needed. Since VEd/Vpl,Rd < 0.5, no bending resistance reduction is required under 6.2.8(2).

[p2626] 2 Full span with end restraints only

[p2627] Use sagging as positive. The supplied piecewise straight moment diagram is −93.7 kNm at x = 0, +114.3 kNm at x = 3000 and −111.4 kNm at x = 6000. For the elastic stability model, its equivalent central downward point action is obtained from the change in slope:

[p2629] This is the action implied by the specified moment diagram; it does not replace the separately supplied 75.9 kN design shear envelope. In Nmm, use:

[p2632] Apply the concentrated transverse load at upper flange centroid level, zg = (400 − 13.5)/2 = 193.25 mm. This is the adopted interpretation of “upper-flange level”; C002 expressly specified the upper surface and used a different height convention. Use the elastic model described earlier with L = 6000 mm and the destabilizing point-load height term.

[p2633] The final two results differ by 0.0009%. Adopt Mcr = 179.2645 kNm. For the requested general method use EN 1993-1-1 6.3.2.2, Table 6.4: rolled I-section with h/b = 2.222 > 2, curve b and αLT = 0.34.

[p2638] The full 6 m span passes, with lateral-torsional buckling controlling over section yielding.

[p2639] 3 Additional restraint at mid span

[p2640] The given secondary-beam restraint prevents lateral movement of the compression flange and twist at mid-span. Analyse the two 3 m segments as fork-supported. The central transverse load acts at their braced boundary, so its height produces no destabilizing term inside either segment. Retain the actual linear end-moment distributions and their signed ratios.

[p2641] The uniform-moment reference for either 3 m segment is Mcr,0 = 684.204 kNm from the closed-form equation. The listed C1 values are derived ratios from the actual elastic analysis, not an interpolation for an incompatible moment pattern. The same general curve b is retained in both arrangements.

[p2642] Conclusion. Both restraint arrangements satisfy the stated resistance checks. The governing buckling resistance increases from 141.56 kNm with end restraints only to 411.30 kNm with the additional effective mid-span restraint. The corresponding utilizations are 0.807 and 0.278.

[p2643] C089 IPE 360 sway frame beam column

[p2644] 1 Section classification along the member

[p2645] Use h = 360, b = 170, tw = 8.0, tf = 12.7, r = 18, A = 7270 mm², Iy = 162.70 × 10⁶ mm⁴, Iz = 10.43 × 10⁶ mm⁴, It = 373000 mm⁴, Iw = 314 × 10⁹ mm⁶, Wpl,y = 1019000 mm³ and Wel,y = 904000 mm³. [R9, IPE tables]

[p2646] Use the EN recommended fy = 355 MPa and ε = 0.813617. The flange is Class 1 because cf/tf = (170 − 8 − 36)/(2 × 12.7) = 4.961 < 7.323. The web flat width is d = 360 − 25.4 − 36 = 298.6 mm and d/tw = 37.325.

[p2647] At top C, the maximum moment is 220 kNm with NEd = 280 kN. For plastic classification under compression and bending, EN 1993-1-1 Table 5.2 gives:

[p2650] Thus C is Class 1 under its actual combined action and is the critical section for combined cross-section resistance. At A the specified moment is zero, so the web is uniformly compressed. Its ratio 37.325 exceeds the Class 3 limit 42ε = 34.172. Therefore a Class 1 classification at C cannot be assigned to the whole member.

[p2651] For the member stability check, adopt a conservative Class 4 classification envelope: use the uniform-compression effective area for NRk, and elastic bending properties for My,Rk and the Method 2 factors. This carries the less favourable compression classification through the member calculation. It avoids relying on the favourable classification at C for the low-moment part of the column.

[p2652] 2 Governing cross section resistance

[p2653] At C, Npl,Rd = 7270(355)/1000 = 2580.850 kN and Mpl,y,Rd = 1019000(355)/10⁶ = 361.745 kNm. Under EN 1993-1-1 6.2.9.1(4), no major-axis plastic moment reduction is required when both conditions hold:

[p2656] Thus MN,y,Rd = Mpl,y,Rd = 361.745 kNm and 220/361.745 = 0.6082 < 1. Shear is neglected as expressly permitted. No separate resistance calculation for another physical cross-section is introduced.

[p2657] 3 Conservative characteristic resistances and flexural buckling

[p2658] For the uniform-compression web, use EN 1993-1-5 4.4 and Table 4.1 with ψ = 1 and kσ = 4.0:

[p2662] The compression effective section is doubly symmetric, so eNy = 0. Bending alone requires no local reduction; for the conservative member envelope use Weff,y = Wel,y = 904000 mm³. Therefore NRk = Aefffy = 2496.794 kN and My,Rk = Weff,yfy = 320.920 kNm. As a conservative check at C with these properties, N/NRk + M/My,Rk = 0.1121 + 0.6855 = 0.7977 < 1.

[p2663] The in-plane forces already include second-order sway effects. Retain LE,y = 6000 mm and LE,z = 3000 mm from the stated model; do not apply a further sway amplification. Select flexural curves a about y and b about z for the rolled I-section with h/b > 1.2 and tf ≤ 40 mm. [R1, 5.2.2(7)b, 6.3.1 and Table 6.2]

[p2666] 4 Modified lateral torsional buckling reduction

[p2667] The two braced 3 m segments carry linear moments 0 to −110 kNm and −110 to −220 kNm. Use the earlier elastic critical moment model with no intermediate transverse action inside either segment. Both end moments of B–C have the same sign, so its signed ratio is ψ = (−110)/(−220) = +0.5. The critical moments are 917.440 kNm for A–B and 655.307 kNm for B–C; B–C governs.

[p2668] Use the rolled-section method in EN 1993-1-1 6.3.2.3. Under the EN recommended Table 6.5, h/b = 2.118 > 2 gives curve c, αLT = 0.49, with β = 0.75 and λLT,0 = 0.4. This modified-method curve selection differs from the general-method curve used in C087.

[p2672] For the linear end moments, Table 6.6 gives kc = 1/(1.33 − 0.33ψ) = 1/(1.33 − 0.165) = 0.858369. Apply Equation (6.58):

[p2675] For A–B, λLT = 0.591439, χLT = 0.890933, kc = 0.751880 and f = 0.886733, giving χLT,mod = 1.0 after its upper bound. Its moment demand is also only 110 kNm.

[p2676] 5 Method 2 factors and interactions

[p2677] Use EN 1993-1-1 Annex B Tables B.1–B.3, elastic/Class 3 or 4 column, consistently with the conservative member envelope. For the sway mode Cmy = 0.9, as required by the note to Table B.3. For critical B–C, CmLT = 0.6 + 0.4(0.5) = 0.8. With no minor-axis moment, conservatively take Cmz = 1.0.

[p2681] For the torsion-sensitive member, Table B.2 gives:

[p2684] For completeness, kzz = min[1 + 0.6λzrz, 1 + 0.6rz] = min(1.117336, 1.115086) = 1.115086 and kyz = kzz for the elastic branch. Their moment terms vanish because Mz,Ed = 0.

[p2685] Evaluate EN 1993-1-1 Equations (6.61) and (6.62):

[p2688] Conclusion. The governing combined cross-section and both Method 2 member interactions pass. The maximum member utilization is 0.951 for the stated second-order sway-frame model and the adopted conservative classification envelope.

[p2689] C090 — Question 22: HEB 320 beam-column, Method 2

[p2690] 1 Properties, actions and classification

[p2691] Use EN 1993-1-1:2005, 6.2.9 and 6.3.3, with Annex B Method 2. This prompt requests EN recommended national choices: adopt . Retain the specified  MPa, ,  MPa. Do not reduce the preset yield strength to a different product-thickness value.

[p2692] ArcelorMittal’s HE 320 B section tables give:

[p2693] Use  kN,  kNm. The upper moment is the opposite-sense 10.6 kNm value. Shear is negligible by instruction. Both principal effective lengths and the LTB length are  mm, with non-sway end bracing.

[p2694] For classification, . The clear flange outstand is  mm, giving . The clear web ratio is . Therefore even uniform compression gives Class 1; the specified combined action is also Class 1 (Table 5.2).

[p2695] The elastic extreme stresses are  MPa, both compressive. No Class 4 effective-section shift is needed.

[p2696] 2 Cross-section resistance including compression

[p2697] Characteristic/design resistances, with unit partial factors, are:

[p2701] The conditions for ignoring compression in major-axis bending are not satisfied:  kN and also exceeds  kN, using  mm (6.2.9.1(4)).

[p2702] Use the rolled H-section approximation, equation (6.36):

[p2705] This is below the plastic moment cap, as required. . As a conservative independent check, . The cross-section passes.

[p2706] 3 Flexural and lateral-torsional buckling

[p2707] For rolled H-sections with ,  mm, Table 6.2 assigns curve b about y, , and curve c about z, . Use:

[p2710] For example,  kN. The weaker-axis axial ratio is .

[p2711] Retain the supplied elastic output  kNm for the stated member; it is not reconstructed from another boundary model. Adopt the EN recommended modified LTB method, 6.3.2.3: , , and curve b,  for the rolled section with  (Table 6.5).

[p2713] The reduction formula gives a value above unity; cap . For the linear opposite-sense end moments, . EN Table 6.6 gives:

[p2716] This uses the EN recommended moment-shape factor, as requested. Since , the result also agrees with the short-segment provision permitting LTB reduction to be omitted.

[p2717] 4 Equivalent moments and interaction-factor bounds

[p2718] Keep the sign of the end-moment ratio. Annex B Table B.3 gives:

[p2720] Take  for the unused minor-axis moment term, since . No sway factor 0.9 is substituted. Define:

[p2722] Use the Class 1/2 I-section expressions from Tables B.1/B.2, retaining the open-section torsional-deformation branch conservatively even though .

[p2724] Its upper bound is , so it is satisfied. For completeness:

[p2726] For Table B.2, , so the additional low-slenderness branch does not apply:

[p2728] The lower bound is , which is satisfied. The denominator  is positive.

[p2729] 5 Both Method 2 member interactions

[p2730] With no minor-axis bending or effective-centroid shifts, equations (6.61)/(6.62) reduce to:

[p2733] Numerically:

[p2736] Conclusion. The Class 1 cross-section and both member interactions pass for the prescribed non-sway,  model. Minor-axis member interaction governs at 0.456. No moment or force from another storey is assigned to this member.

[p2737] C093 Constant throat size for two stainless weld groups

[p2738] 1 Material resistance and geometry interpretation

[p2739] Use parent grade 1.4401 with fy = 220 MPa and fu = 530 MPa; the weld metal is at least as strong. Take γM2 = 1.25 and stainless weld correlation factor βw = 1.0, following the manual third edition 6.4. The simplified design weld shear strength is:

[p2741] For the basic-strength route retain the prompt’s conservative equivalent-stress limit, rather than replacing it by a less restrictive general limit:

[p2743] Interpret each U group with its vertical connecting run at the column face y = 100 mm, extending from z = −125 to +125 mm. The horizontal runs extend outwards from y = 100 to 275 mm at these two z values. This states the adopted orientation of the verbal geometry. The two groups share every applied force equally, and the effective load point lies in each group’s plane, ex = 0, as prescribed.

[p2744] Each group therefore carries Fx = −10, Fy = +15 and Fz = +150 kN. The total weld line length is Lw = 2(175) + 250 = 600 mm. Coordinates z are positive downwards, with the group centred at z = 0.

[p2745] 2 Centroid eccentricities and weld line properties

[p2748] With y′ = y − ȳ, the line-section properties, before multiplying by throat a, are:

[p2752] The weld throat area is 600a mm² and its bending and polar second moments are a times these line properties. Use the cross product e × F, with ex = 0:

[p2756] 3 Local force resultants and simplified throat

[p2757] Use elastic weld-group equilibrium. The local force per unit weld length, in N/mm, is:

[p2760] Use force in N and moments in Nmm. The direct components are (−16.6667, +25, +250) N/mm. At the critical point y = 275, z = −125 mm, y′ = 123.95833 mm:

[p2765] The endpoint resultants for one group are:

[p2766] The force components vary linearly on each straight run. Their vector norm is convex, so checking the run endpoints captures its maximum. The upper outer point controls:

[p2769] Assess long-weld effects under EN 1993-1-8 4.11, as used with the manual’s weld provisions. The joint dimension in the main load-transfer direction is 250 mm, not the summed 600 mm weld length. At the required throat, 150a = 438.15 mm > 250 mm; no long-joint reduction is required. A 3 mm throat gives utilization 715.04794/[3(244.7965)] = 0.97366, so it passes the simplified method. A 2 mm throat would fail, at 1.4605.

[p2770] 4 Basic strength stresses and rounded selection

[p2771] For a horizontal weld run, the parallel component is q∥ = qy and the in-plane transverse component is qt = qz. Resolve the out-of-plane qx and transverse qt onto the 45° throat. Checking the adverse throat slope of the two symmetric joints gives:

[p2773] with both slope signs examined. The largest equivalent-stress numerator at the critical upper outer horizontal point is:

[p2775] The largest normal-stress numerator is (|qx| + |qt|)/√2 = 515.81110 N/mm. The corresponding basic equivalent-stress numerators at the lower outer horizontal point and the two ends of the vertical run are 1064.558, 562.758 and 527.590 N/mm respectively; none governs.

[p2777] Rounding this result down to 3 mm is not adequate: σeq = 1149.62742/3 = 383.209 MPa > 381.600 MPa, utilization 1.00422. The small exceedance is retained rather than hidden by rounding.

[p2778] Select a = 3.5 mm throat, implemented by a practical 5 mm equal-leg weld, whose geometric throat is 5/√2 = 3.5355 mm. Even using only the conservative 3.5 mm throat credit:

[p2781] The equivalent-stress utilization is 0.86076. This selected throat also exceeds the general 3 mm minimum and has 150a = 525 mm > 250 mm, so no long-weld reduction is required.

[p2782] Conclusion. The simplified route requires 2.921 mm and permits a 3 mm throat. The specified conservative basic-strength route requires 3.013 mm and does not permit rounding down to 3 mm. Adopt 3.5 mm design throat, practically a 5 mm equal-leg fillet weld, for both constant-throat groups.

[p2783] C097 — Question 16: stainless RHS at ambient and R30

[p2784] 1 Eccentricity, support model and actions

[p2785] Use the Stainless Steel Design Manual, third edition, Sections 4, 5 and 7. The load lies 90 mm outside the narrow face along the 100 mm depth direction:

[p2787] The base is pinned; the top is restrained against lateral translation. The upper end couple is , with a triangular first-order moment diagram: zero at the base and  at the top. Do not impose a constant moment.

[p2789] For fire, use prescribed :  kN,  kNm.

[p2790] 2 Geometry and ambient member resistance

[p2791] No corner radii are supplied. Adopt conventional cold-formed RHS radii ,  mm, explicitly as an additional assumption. Subtract the exact rounded 88 × 38 inner rectangle from the rounded 100 × 50 outer rectangle. Strip integration gives:

[p2794] Use , , , . Even conservative ratios ,  are below the uniform-compression Class 1 limit  (Manual Table 4.2). The section is Class 1 at ambient and in fire.

[p2795] Conservatively take  mm. The cold-formed hollow-section curve has ,  (Manual Table 5.1):

[p2797] Thus  kN,  kN, and  kNm. With the preset , Manual equation (5.40) gives:

[p2799] The closed RHS has no earlier open-section torsional mode. A conservative uniform-moment elastic LTB estimate exceeds 100 kNm, so ; Manual 5.4.2 permits LTB to be discounted. Section axial-plus-moment utilization is below the member interaction.

[p2800] 3 Independent heating integration

[p2801] Use initial steel 20°C, , convection 25 W/(m²K), resultant emissivity 0.2, configuration 1, density 7850 kg/m³ and  seconds. Rounded outside perimeter is  mm, giving  m⁻¹. There is no convex-hollow-section shadow reduction.

[p2802] Manual 7.3.2 / EN 1993-1-2 Annex C gives:

[p2804] Use equation (7.34) with start-of-step gas and steel temperatures:

[p2806] After 900 steps, °C. Retain this temperature for interpolation; report 801.6°C. Constant heat capacity and carbon-steel strength reductions are not substituted.

[p2807] 4 Elevated-temperature material properties

[p2808] Interpolate the 800/900°C 1.4401 entries in Manual Table 7.1 / EN 1993-1-2 Table C.1:  are  and . The interpolation fraction is 0.0159279:

[p2810] Hence  MPa,  MPa,  MPa. Manual equation (7.1) gives:

[p2812] For the stress-strain definition, Table C.2 gives  and ultimate strain 0.20 in this interval:  MPa. The proof-strain coordinate is approximately .

[p2813] 5 Fire buckling and interaction

[p2814] Use . Manual 7.4.3 retains ambient curve coefficients and multiplies slenderness by :

[p2817] With Class 1 bending and LTB discounted, Manual 7.4.4 permits  for moment resistance:  kNm. Take no non-uniform-temperature enhancement.

[p2818] The original triangular end-moment diagram has , so Table 7.3 gives . Equations (7.28)–(7.29):

[p2821] Equation (7.24) then gives:

[p2823] Even conservatively using proof strength for bending gives utilization below 0.65.

[p2824] Conclusion. The declared rounded-corner RHS model passes ambient and R30 combined loading. The thermal result is independently integrated with the stated 2 second, start-sampled scheme. Actual corner dimensions or a different thermal discretization require consistent recalculation.

[p2825] C101 Welded stainless steel beam column

[p2826] 1 Actions material and gross properties

[p2827] The supplied design load is NEd = 120 kN and eccentricity e = 200 mm. Thus the first-order applied major-axis moment is MEd = Ne = 120(0.200) = 24.0 kNm. Use the prescribed 3500 mm pinned length. The member interaction accounts for major-axis member instability; no independent second-order magnification is added to this moment.

[p2828] For grade 1.4401 use fy = 220 MPa, fu = 530 MPa, E = 200000 MPa and γM0 = γM1 = 1.1. Adopt the manual third-edition welded-section route. The section is 200 mm deep and wide, with 6 mm flanges and web. The gross properties below omit weld metal, which is conservative for stiffness and resistance. [R8, Tables 2.1 and 3.1, Sections 3.2 and 4.6]

[p2834] 2 Classification and effective section

[p2835] Use ε = √[(235/220)(200000/210000)] = 1.008621. The supplied weld throat a = 3 mm corresponds to equal-leg size √2a = 4.24264 mm. For classification and effective widths, measure the flat plate to the weld toe, as in the manual Table 4.2 diagrams:

[p2838] The welded flange Class 3 limit is 11ε = 11.09483, so the flange is Class 4. Under uniform compression the web lies between the Class 2 limit 26.7ε = 26.93018 and Class 3 limit 30.7ε = 30.96466, so the web is Class 3 and retains its full width. Under bending the web satisfies the Class 1 limit 56ε = 56.48277. [R8, Table 4.2]

[p2839] For the uniformly compressed welded flange outstand, kσ = 0.43 from manual Table 4.4. Equations (4.1c) and (4.2) give:

[p2843] The supported central strip and weld-toe zones remain effective. Area removed from one flange is ΔAf = 2(92.75736 − 79.56371)(6) = 158.32375 mm². Therefore:

[p2845] This compression effective section is doubly symmetric: eNy = 0. For bending only the compression flange is reduced, while the tension flange and web remain effective. Using the compression side at positive z:

[p2850] The shifted neutral axis is used in Weff. It is not added again as an eccentric axial moment: the additional axial-force moment depends on eNy from uniform compression, which is zero. [R8, 4.4.1 and 5.5.2]

[p2851] 3 Major axis compression resistance

[p2852] Use the gross stiffness in the Euler load and the effective compression area in slenderness, following manual 5.3.3, Equations (5.2b)–(5.5b):

[p2855] For a welded open section about its major axis, manual Table 5.1 gives α = 0.49 and λ0 = 0.20:

[p2859] The gross/effective section compression resistance is Nc,Rd = Aeff,Nfy/γM0 = 642.271 kN. The effective bending resistance is Mc,y,Rd = 232895.72(220)/(1.1 × 10⁶) = 46.5791 kNm. The section interaction N/Nc,Rd + M/Mc,Rd = 0.7021 is satisfactory. [R8, 4.7.3, 4.7.4 and 4.7.6]

[p2860] 4 Combined major axis member check

[p2861] For the scoped major-axis check, retain the supplied prevention of minor-axis buckling by lateral restraint. Apply manual 5.5.2 Equation (5.40), with the effective-section factor above. The interaction coefficient and bounds are:

[p2864] Hence adopt ky = 1.2. Since eNy = 0:

[p2866] Conclusion. The specified welded 200 × 200 × 6 mm stainless steel section passes the requested effective-section and major-axis member checks, with governing interaction 0.828, using the supplied effective prevention of minor-axis instability. The design of those lateral restraints is not supplied or verified here.

[p2867] C102 Base plate under axial compression and shear

[p2868] 1 Actions and component properties

[p2869] The design actions are compression NEd = 2635 kN and shear VEd = 100 kN. For the 305 × 305 × 137 UKC use h = 320.5, b = 309.2, tf = 21.7, tw = 13.8 and r = 15.2 mm from SCI P363. The plate is 600 × 600 × 35 mm. Use column fy = 345 MPa; plate fy = 265 MPa and fu = 410 MPa. The weld is governed by the weaker S275 plate, so βw = 0.85. [R3, R6]

[p2870] For C25/30 concrete, fcd = 0.85(25)/1.5 = 14.1667 MPa. The supplied foundation permits Ac1/Ac0 = 2.25. For the βj = 2/3 grout model, adopt a 25 mm grout layer, within the supplied upper limit 0.2(600) = 120 mm. This explicit selection also satisfies the additional ≤50 mm condition in EN 1993-1-8 6.2.5(7). If the actual layer exceeds 50 mm, that clause additionally requires grout strength at least equal to the foundation concrete strength; the supplied lower bound of 0.2fck alone would then be insufficient.

[p2871] 2 Joint bearing strength and required effective area

[p2872] EN 1992-1-1 6.7, Equation (6.63), gives the local concrete resistance:

[p2874] which is below the 3Ac0fcd upper bound. With the specified grout strength condition, use βj = 2/3 and EN 1993-1-8 Equation (6.6):

[p2877] Use the union of two flange bearing strips and the web strip in EN 1993-1-8 6.2.5 and 6.2.8.2. Ignoring root-fillet bearing area is conservative. For nonoverlapping flange strips:

[p2880] Solve 4c² + 1850.2c + 17243.26 = 186000, giving creq = 78.04249 mm. This required projection will also be used to determine the required plate thickness.

[p2881] 3 Supplied plate resistance and thickness

[p2882] The 35 mm plate can support the projection given by EN 1993-1-8 Equation (6.5):

[p2884] The flange bearing strips do not overlap because 2cav = 174.794 < h − 2tf = 277.1 mm. The effective envelope is b + 2cav = 483.994 mm by h + 2cav = 495.294 mm, both less than 600 mm. Thus no area is lost through clipping at the plate edges.

[p2887] Invert the projection equation for the area actually required:

[p2889] Both the plate plan and thickness satisfy the adopted bearing model.

[p2890] 4 Web weld resistance and direct bearing

[p2891] The 8 mm equal-leg fillet weld has throat a = 8/√2 = 5.65685 mm. Each of the two 100 mm runs has effective length 100 − 2a = 88.6863 mm; each exceeds both 30 mm and 6a = 33.941 mm. [R2, 4.5.1 and 4.5.2]

[p2894] The 100 kN shear therefore passes the simplified weld method of EN 1993-1-8 4.5.3.3, at utilization 0.4473. The supplied direct-bearing column end transfers the axial compression through contact, so that compression is not also assigned to these short web welds. [R2, 6.2.2(6)]

[p2895] Conclusion. The 600 × 600 × 35 mm plate and specified web welds are adequate for the supplied actions under the adopted 25 mm grout-layer model and the stated foundation dispersion. Required plate thickness is 31.25 mm.

[p2896] C103 Fatigue of a stainless hollow section chord

[p2897] 1 Detail and geometry checks

[p2898] Use EN 1993-1-9:2005 for the nominal-stress fatigue assessment; its 1.1(4) includes stainless steels. The stainless manual third edition Section 8 also directs fatigue assessment to that standard. The stress spectrum is supplied for the chord, so only chord fatigue is assessed.

[p2899] The geometry is a planar gap K joint, with chord b0 = h0 = 50 mm, t0 = 4 mm; braces bi = hi = 30 mm, ti = 2 mm; and clear gap g = 11 mm. The principal ratios are:

[p2902] For Table 8.7 detail 2, the wall thicknesses are ≤8 mm and (b0/t0)(t0/ti) = 50/2 = 25, satisfying the limiting value. The gap limits are:

[p2904] Brace inclination and node eccentricity are not numerically specified. For the tabulated nominal-stress route, adopt a symmetric 45° planar K detail with zero out-of-plane eccentricity. This falls within both Table 8.7’s 35°–50° angle range and Table 4.2’s 30°–60° magnification-factor range. For that interpretation, the centreline intersection eccentricity magnitude from the gap geometry is:

[p2906] which lies within −0.5h0 to +0.25h0 under either possible sign convention. The planar out-of-plane eccentricity is zero, below 0.02b0 = 1 mm. The fatigue conclusion is conditional on the actual unprovided brace angle and eccentricities satisfying these ranges; they are not inferred from the word “inclined”.

[p2907] 2 Category secondary bending and factors

[p2908] Select detail category 71, Table 8.7 detail 2, because t0/ti = 2.0. This detail explicitly has an S–N curve slope m = 5. A generic m = 3 welded-detail curve would be inappropriate here.

[p2909] For a pinned truss nominal-stress model, use the chord secondary-bending magnification k1 = 1.5 for a gap K joint in EN 1993-1-9 Table 4.2 and 6.4 Equation (6.3). Its SHS geometry ranges β = 0.40–0.60, γ = 6.25–12.5 and τ = 0.25–1.00 are satisfied, including the two boundary values above. No additional secondary-moment magnification is applied to the already magnified ranges.

[p2910] Use γFf = 1.0 for the supplied lifetime spectrum, treating it as the characteristic fatigue action spectrum without an additional specified enhancement. Use the EN recommended γMf = 1.0 for a damage-tolerant structure with low consequence of failure, from Table 3.1. Maintaining that assessment basis requires the inspection and damage-tolerance provisions in 3(7).

[p2911] 3 Curve branch allowable cycles and damage

[p2912] For the special m = 5 nominal-stress curve, ΔσC = 71 MPa at NC = 2 × 10⁶ cycles. Its cutoff at 10⁸ cycles is:

[p2914] The factored ranges γMfγFfk1Δσi are 150, 105 and 60 MPa, all above the cutoff. Use the same m = 5 branch for all three bins, with no artificial m = 3 branch at 5 × 10⁶ cycles. [R13, 7.1, Figure 7.1 and Table 8.7]

[p2916] For example, NR,1 = 2 × 10⁶(71/150)⁵ = 47518.8 cycles. The remaining rows use 105 and 60 MPa in the same equation. The maximum range 150 MPa is also below 1.5fy = 1.5(220) = 330 MPa, the direct-stress range limit in EN 1993-1-9 8(1).

[p2917] Use Palmgren–Miner summation under EN 1993-1-9 Annex A, Equation (A.1):

[p2919] Conclusion. The chord satisfies the supplied lifetime fatigue spectrum with D = 0.780, for the adopted tabulated gap K-joint geometry and damage-tolerant assessment basis. Confirm the actual brace inclination and node eccentricities against the stated validity conditions before applying this result to the detail.

[p2920] C104 Toughness subgrades for the welded beam and column

[p2921] 1 Design situation material and detail dimensions

[p2922] Use the British procedure in BS EN 1993-1-10 2.2, its UK National Annex and PD 6695-1-10:2009 2.2. The toughness design situation is the accidental combination:

[p2924] The supplied beam stress 175 MPa is due to Gk + Qk,1. Use that full value conservatively, since an accidental-combination factor ψ1,1 ≤ 1 would not increase its variable-action component. No breakdown of the permanent and variable stresses is supplied, so no numerical reduction is invented. The column’s stated absence of applied tensile stress is retained. [R10, 1.4 and 3.2]

[p2925] SCI P363 gives the 457 × 191 × 98 UKB flange thickness 19.6 mm and width 192.8 mm; the 305 × 305 × 198 UKC has flange thickness 31.4 mm, width 314.5 mm and web thickness 19.1 mm. Thus both controlling parts use fy(t) = 345 MPa under BS EN 10025-2 Table 7. The 12 mm leg weld has throat 12/√2 = 8.485 mm.

[p2926] Attachment dimensions are measured between weld toes, with “length” along the tensile-stress direction and “width” transverse to it. [UK NA Table NA.1; R10 Appendix C] At the column flange the beam-flange attachment length along the column is 19.6 + 2(12) = 43.6 mm; its transverse width is 192.8 + 2(12) = 216.8 mm. For the beam, the column connection is a transverse terminating connection, with a transverse attachment envelope up to 314.5 + 2(12) = 338.5 mm. That transverse width is not a long attachment measured along the beam’s tensile-stress direction.

[p2927] For exposed normal building steelwork in the UK, adopt minimum service temperature Tmd = −15°C, under PD 6695-1-10 2.2. Radiation loss is expressly absent, so ΔTr = 0. Use the external-steelwork table, PD Table 3, as reproduced accurately in SCI ED007 Appendix B Table B.1. Its strength-grade, stress and Charpy-temperature adjustments are already built into the table. [R10, 2.2–2.3 and Appendix B]

[p2928] 2 Beam detail and subgrade

[p2929] Use the default welded moderate detail, ΔTRD = 0°C. The joint is not a butt weld across the complete rolled section and does not have a longitudinal welded attachment longer than 150 mm that would trigger a more severe Table NA.1 class. No gross stress concentration is specified; the column stiffeners support the beam-flange force transfer. [UK NA.2.1.1.2 and Table NA.1; R10 Appendix C]

[p2931] For welded moderate and stress ratio ≥0.5, PD Table 3 selects Combination 7, counting the ten data columns from the left. Verify the table assumptions and adjustments:

[p2932] Accordingly there is no further column shift. In external-steelwork Combination 7, S355JR permits 12.5 mm and S355J0 permits 37.5 mm. [R10, Appendix B Table B.1; UK NA.2.1.1.3–NA.2.1.1.6]

[p2934] Select S355J0 for the beam. The J0 toughness quality requires at least 27 J Charpy energy at 0°C under BS EN 10025-2 Table 9. [R10, 1.3]

[p2935] 3 Column detail and subgrade

[p2936] At the column flange, the attachment length in the relevant longitudinal direction is only 43.6 mm, below the >150 mm trigger in UK NA Table NA.1. The width exceeding 50 mm does not by itself trigger the severe category. Select welded moderate, ΔTRD = 0°C.

[p2937] The applied tensile stress is stated to be absent, so use σEd/fy(t) ≤ 0. This selects Combination 4. Zero applied tensile stress does not eliminate the toughness check: welding residual tension can still matter, as explained in SCI ED007 2.2. With stiffeners, no gross stress-concentration penalty is introduced. Radiation, strain-rate and cold-forming adjustments remain zero; no further table shift is required.

[p2938] From PD Table 3 / ED007 Table B.1, Combination 4 gives S355JR maximum thickness 22.5 mm and S355J0 maximum thickness 67.5 mm:

[p2940] Select S355J0 for the column as well.

[p2941] Conclusion. Specify S355J0 for both the 457 × 191 × 98 UKB beam and the 305 × 305 × 198 UKC column, using the external-building −15°C basis, supplied stresses, stiffened connection and stated absence of further temperature penalties. A colder service condition would require a new table selection.

[p2942] C105 Base plate under simultaneous compression and moment

[p2943] 1 Actions and bearing basis

[p2944] Retain the simultaneous compression NEd = 1380 kN and clockwise moment MEd = 185 kNm; no independent envelope combination is introduced. The column is a 305 × 305 × 137 UKC in S355, with h = 320.5, b = 309.2, tf = 21.7 and tw = 13.8 mm. The supplied plate is 600 × 600 × 40 mm S275, for which fy,p = 265 MPa. Use γM0 = 1.0. [R3, R6]

[p2945] Use the same C25/30 bearing basis as C102: fcd = 0.85(25)/1.5 = 14.1667 MPa, Ac1/Ac0 = 2.25 and βj = 2/3. Explicitly adopt a 25 mm grout layer, within the specified ≤120 mm bound and the ≤50 mm condition for using the supplied grout-strength lower bound. Thus fjd = (2/3)√2.25(14.1667) = 14.1667 MPa. [R2, 6.2.5(7); R7, 6.7]

[p2946] 2 Equivalent flange forces

[p2947] Adopt the standard equivalent-component model with the two compression resultants at the column flange centroids. Their separation is z = h − tf = 320.5 − 21.7 = 298.8 mm. Both flange T-stubs remain in compression:

[p2950] Their sum is 1380 kN, and (Fc,1 − Fc,2)z/2 = 185 kNm. The positive second force confirms that this model needs no tension-anchor force for the stated action pair. [R2, 6.2.8 and Figure 6.19]

[p2951] 3 Required effective bearing area and moment resistance

[p2952] Design the governing compression-side flange T-stub using EN 1993-1-8 Equations (6.4)–(6.5). Its required effective area is:

[p2954] For an unclipped flange bearing rectangle, Aeff,1 = (b + 2c)(tf + 2c). Thus:

[p2957] giving creq = 85.40752 mm. The corresponding dimensions are leff = 309.2 + 2c = 480.01503 mm and beff = 21.7 + 2c = 192.51503 mm. Their product recovers the required area and Fc,pl,Rd = 14.1667Aeff,1/1000 = 1309.14324 kN.

[p2958] For this selected area and fixed simultaneous axial force, the corresponding moment resistance is:

[p2960] This resistance is constructed to meet the demand because the area was solved from that demand. It is not an optimized maximum capacity of the whole plate. A larger feasible bearing area would increase the compression-side component resistance. No optimization is claimed.

[p2961] 4 Plate thickness dimensions and area limits

[p2962] The supplied 40 mm plate can sustain:

[p2964] or, equivalently:

[p2966] The effective bearing rectangles lie inside the supplied plate:

[p2968] The flange rectangles are separate because h − 2tf − 2c = 320.5 − 43.4 − 170.815 = 106.285 mm > 0. The edge projection limits are c ≤ (600 − 320.5)/2 = 139.75 mm and c ≤ (600 − 309.2)/2 = 145.40 mm; both exceed creq. The web strip between flange rectangles is not needed to establish the selected moment resistance.

[p2969] Use the same selected area on the other side of this symmetric base. Its compression resistance is 1309.143 kN against only 70.857 kN, so it also passes. The stipulated foundation distribution ratio is retained; no additional bearing enhancement beyond √2.25 = 1.5 is used.

[p2970] Conclusion. The 600 × 600 × 40 mm plate can provide the effective bearing areas required for the specified simultaneous 1380 kN compression and 185 kNm moment. The required bearing projection is 85.41 mm, below the plate-supported value 99.88 mm, and the required thickness is 34.20 mm. The 185 kNm resistance developed above is a demand-matched construction, not the plate’s optimized maximum resistance.

[p2971] C106 — Question 11: column bearing splice

[p2972] 1 Actions, properties and continuity

[p2973] Use BS EN 1993-1-8:2005, 6.2.7.1 for bearing splices, Table 3.4 for bolts, 6.2.4/Table 6.2 for T stubs and 4.5.3 for welds. SCI P358, 6.1–6.3 discusses alignment and stiffness. Its empirical hollow-section tension-splice rules are not automatically applicable to this open I-section.

[p2974] SCI P363 UKC tables give:

[p2975] The 16 mm S275 plates have ,  (EN 10025-2 thickness bands). Bolts have ,  mm². Use  and bolt/weld . Retain ordinary resistance factors for tying as a conservative choice; no accidental-action enhancement is credited.

[p2977] For the upper shaft, ,  MPa, giving extreme stresses 173.09 and 206.50 MPa. The lower extremes are 109.28 and 126.32 MPa. Both remain compressed.  mm is below the upper kern limit  mm. No persistent/transient net tension occurs.

[p2978] The 600 mm position is the usual near-floor location discussed in P358, 6.1; it does not independently prove rotational stiffness. The lower shaft has larger stiffness about both axes. Full-contact preparation and an unbroken compression path are required; the splice is not introduced as a pin in the column model. As the plate verification below fails, unconditional stiffness/continuity certification is not justified from the stated detail.

[p2979] 2 Compression, moment and horizontal shear

[p2980] The shaft/end-face elastic checks pass:  and  MPa. Compression and the small moment transfer by prepared bearing. These stress checks alone do not prove redistribution through plates between unequal I-section footprints. The conservative plate check below prevents overall acceptance.

[p2981] Clause 6.2.7.1(14) also requires splice material to transmit at least  kN. The numerical tie demand, 460 kN, is larger. Friction is excluded from horizontal-shear resistance, in accordance with 6.2.7.1(11).

[p2982] For threads in a single shear plane (Table 3.4):

[p2984] All edges exceed  mm; pitches exceed  and  mm (Table 3.3). Both plate directions give , :

[p2986] Group shear resistance is  kN > 8 kN; demand is 2 kN per bolt. Both cap and base plate bearing checks pass.

[p2987] 3 Bolts, punching and plate tying resistance

[p2988] Take the largest single-floor design force as the vertical-tie demand,  kN (EN 1991-1-7, A.6).

[p2990] For ordinary heads, conservatively take a 30 mm bearing diameter and ignore washers:

[p2992] Adopt a conservative web-supported T-stub model for each plate, ignoring the helpful column-flange restraint. The two bolt columns are either side of the web; all four bolts form the tension group. Use the upper depth 254.1 mm as its effective supported length, and the prescribed 314.5 mm effective length for the lower plate. No unsupported extension is credited.

[p2993] For an initial 6 mm leg weld,  mm. The T-stub lever deduction is approximately  mm:

[p2995] Apply all three EN 1993-1-8 Table 6.2 modes:

[p2997] For example, lower Mode 2 is  N. Both plates fall below 460 kN in this model. A refined yield-line/component model that credits the flange restraints could give a larger resistance, but that increase is not assumed.

[p2998] 4 Weld selection and final verification

[p2999] Conservatively use only the two upper clear-web weld lengths adjacent to the bolt columns:  mm. With  (Table 4.1), a 6 mm leg weld gives horizontal-shear resistance:

[p3001] Its transverse tie resistance is  kN, fractionally below 460. Select an 8 mm continuous leg weld,  mm. The same effective length then gives 499.80 kN shear resistance and 612.12 kN tie resistance. Use the same weld around the whole column perimeter; the lower clear-web length is larger and does not govern.

[p3002] The 8 mm weld decreases the T-stub lever  by another 1.6 mm. The upper Mode 1 becomes  kN, still below 460. Increasing the weld therefore does not resolve the plate check.

[p3003] Conclusion. Bolts, punching, shaft/end stresses and the selected 8 mm weld pass their developed checks. The 16 mm plates are not verified under the declared conservative T-stub model. A substantiated plate/stiffness model or revised plate detail is required before declaring the complete splice adequate.

[p3004] C107 — Question 15: stainless stair channel

[p3005] 1 Partial-span loading and analysis

[p3006] Use the Design Manual for Structural Stainless Steel, third edition, Sections 4–5 and Appendices B–C, with first-generation Eurocodes. Adopt two supporting stringers, allocating half the 2.2 m stair width to this channel: tributary width 1.1 m. If the full stair width belongs to one channel, the stair-load actions require recalculation.

[p3007] For , the A–C stair line load is  kN/m. The separate full-span self-weight is  kN/m. With ,  m:

[p3009] On A–C,  and . Thus  kN,  m and  kNm. At C,  kNm.

[p3010] On the 2.7 m unrestrained segment, with  measured from C:

[p3012] Its maximum is , not the larger whole-span maximum.

[p3013] 2 Material, geometry and effective properties

[p3014] No corner radii are given. Adopt sharp-corner rectangles: 190 × 5 web and two 75 × 5 flanges. This is an explicit nominal model, not a certified manufacturer’s section. Use 1.4401 , , ,  MPa,  (Manual 3.2.4/Table 2.1).

[p3015] Gross calculated properties are  mm², ,  mm⁴,  and  mm³. The centroid is 17.941 mm from the outside web face. The prescribed self-weights remain 0.13 and 0.128 kN/m; calculated area is not used to replace them.

[p3016] With , the web bending ratio 38 is below Class 1 . The compression outstand ratio  exceeds the cold-formed Class 3 limit  (Manual Table 4.2). The section is Class 4.

[p3017] For a cold-formed outstand, Manual 4.4.1 gives:

[p3019] The effective compression flange width is  mm. Keep the full tension flange and web. The resulting area is 1674.051 mm², centroid 98.489 mm above the bottom face,  mm⁴ and  mm³.

[p3020] Shear lag is negligible:  mm (Manual 4.4.2). For curling, EN 1993-1-3, 5.4, equation (5.3a), gives . Even using , ,  gives approximately 0.024 mm, below  mm.

[p3021] 3 Cross-section and segment stability

[p3023] Using conservative web shear area  mm²,  kN. The 10.33 kN demand is below half this; no shear reduction of moment resistance is required. The web slenderness is also below the Manual 5.4.3 unstiffened shear-buckling trigger.

[p3024] For C–B adopt the supplied conservative . B’s approaching full fixity is not credited further. Fork lateral/twist restraints are assumed at both ends. For the equal-flange channel, the vertical shear-centre ordinate and Appendix B parameter  are zero; its horizontal shear-centre offset remains.

[p3025] Using centreline dimensions ,  mm:

[p3027] Integrating sectorial coordinates gives

[p3029] The load line across the channel width is not specified. Assume the support arrangement transfers the vertical resultant through the shear centre or separately equilibrates its torsion. An unbalanced transverse offset requires an additional torsion check; symmetry does not remove it.

[p3030] Calculate the actual-segment elastic critical moment using the energy equations underlying Manual Appendix B. Expand  and twist  in ; use elastic terms , , and coupling . Thirty sine terms with Gaussian integration give  kNm relative to the maximum segment moment.

[p3031] The uniform-moment value is 25.018 kNm, so , close to the Appendix B triangular-end-moment value 1.77. The actual self-weight curvature is retained. Manual 5.4.2 uses  and  for cold-formed sections:

[p3034] 4 Secant modulus and deflection

[p3035] Use :  kN/m on A–C, with full-span  kN/m. The maximum SLS moment is 4.41012 kNm. At this low stress the stress-dependent outstand slenderness is below its reduction threshold, so the full flange and gross  may be used for SLS.

[p3036] Apply the prescribed equal tension/compression flange stress:  MPa. Appendix C Table C.1 gives the conservative longitudinal 1.4401 exponent :

[p3038] Both flange secant moduli are equal, so their average is 199976 MPa. For the partial UDL, with N/mm and mm units:

[p3040] where  and  follows from . This gives 3.1752 mm stair-load maximum at  mm. Full-span self-weight gives  mm at midspan.

[p3042] The separate maxima occur at different positions; their sum is an approximate upper bound, not an exactly coincident deflection.

[p3043] Conclusion. The nominal geometry and declared load-line model pass section strength, LTB and deflection. Tributary width, corner geometry and torsion transfer are explicit conditions of this result.

[p3044] C108 — Question 24: non-bearing column splice

[p3045] 1 Actions, properties and component-force model

[p3046] Use BS EN 1993-1-8:2005 and its UK NA, with SCI P358, 6.6, non-bearing splice procedures. The 10 mm gap prevents direct end bearing: all axial force, moment and shear must cross through the plates and bolts. Use , and bolt/bearing . For the separate minimum-resistance plate net-section check, P358 specifies the UK member-fracture factor 1.1.

[p3047] P363 UKC tables give:

[p3048] The 12 mm flange covers and 8 mm web covers have ; the 25 mm S355 packs have . Use  MPa for the plate/column bearing checks (EN 10025-2 thickness bands). M24 8.8 bolts have  mm²,  MPa and 26 mm holes.

[p3050] Follow P358 Checks 2/4: allocate axial force by the upper-section flange/web areas, assign the full major-axis moment to the flange pair, and transfer horizontal shear through the web covers. For one upper flange:

[p3052] Using the conservative overall upper depth  mm for external flange covers:

[p3055] The two covers on the web take  kN each. Check equilibrium:  kN; the flange force difference develops the 15 kNm moment. Under permanent compression alone, the nominal flange-tension expression is  kN, so the stated persistent/transient case does not create net flange tension.

[p3056] 2 Detailing and flange-cover compression

[p3057] The 690 × 210 × 12 flange plates exceed the P358 recommended upper-section limits , , and  mm. Web cover width 150 >  mm.

[p3058] Minimum edge distance is  mm, longitudinal pitch  mm and transverse pitch  mm (EN 1993-1-8 Table 3.3). All specified edges/pitches comply. The 8 mm web plates also satisfy the compression-plate maximum-pitch screen  mm at the 110 mm cross-splice pitch; 80 mm pitches are smaller.

[p3059] Packing thickness is retained as the specified 25 mm. The tabulated depth difference would require 25.35 mm per side for exactly flush external faces, so fit-up must accommodate the remaining 0.35 mm per side. No extra pack thickness or beneficial composite action is invented.

[p3060] For flange compression, P358 Check 2 recommends curve c with effective buckling length  mm and half-plate width. The radius of gyration for this out-of-plane mode is  mm:

[p3062] With , , hence :

[p3064] Utilization is 0.857. The shortcut  is not used: , so the buckling calculation is retained.

[p3065] 3 Flange bolts: shear, packing, bearing and joint length

[p3066] One M24 bolt in single threaded shear has:

[p3068] The upper packing is 25 mm >  mm. Apply EN 1993-1-8, 3.6.1(12), and P358 Check 3:

[p3071] The lower group has no packing reduction. The 24 mm bolt also exceeds P358’s recommended  mm.

[p3072] For bearing, Table 3.4 gives . On the flange plate:

[p3075] The upper column side edge is  mm and also gives . Lower side edges are larger. The pack is checked as material in the stack, without crediting it as an additional splice cover.

[p3076] For long-joint effects use EN 1993-1-8, 3.8/Figure 3.7: each half of a butt splice has its own force-transfer group. Its first-to-last bolt distance is  mm, below  mm; therefore . The full 590 mm first-upper-to-last-lower distance is not one lap-joint transfer length.

[p3077] There are eight bolts per flange per column side. The governing upper-side resistance is:

[p3079] The unpacked lower side has  kN. Both pass; packed-side utilization is 0.852.

[p3080] 4 Web plates and combined bolt-group forces

[p3081] P358 Check 4 gives one web-cover compression resistance  kN > 207.609. The short, closely bolted bridge is assessed under this procedure, with no end-bearing contribution.

[p3082] Conservatively include local shear-transfer eccentricity to the gap mid-plane. The upper longitudinal end distance is derived, not guessed:

[p3084] The two-row group centroid lies 90 mm from the column end. Take the slightly larger gap-mid-plane lever  mm for the actual shear check:

[p3086] Each web plate takes half of this, 0.380 kNm, and 4 kN shear. Its plastic in-plane moment resistance is  kNm. A conservative linear plate interaction is:

[p3088] A conservative rectangular shear area  gives  kN per plate, far above 4 kN.

[p3089] The web group has four bolts through the column web and both cover plates, giving two shear planes per bolt. Do not count eight independent bolts. With no web packing:

[p3091] The 80 × 80 bolt square has  mm². The local moment contributes  N to each force component at the critical corner:

[p3094] For cover-plate vertical bearing,  and . Horizontal bearing uses  and :

[p3096] Both covers act together. The conservative component-sum check gives:

[p3098] The pair’s conservative minimum bearing resistance is  kN, greater than the conservative all-bolts-at-maximum demand  kN. Each half-joint has  mm < 360 mm, so there is no long-joint reduction.

[p3099] 5 Upper-column web bearing and resultant resistance

[p3100] Retain the given transverse column-web edge distance  mm and derived longitudinal end distance 50 mm. The column web is thinner than the two 8 mm covers combined, so its bearing resistance must be checked separately (P358 Check 5).

[p3101] For vertical bearing:

[p3105] For horizontal bearing, interchange the relevant longitudinal/transverse edge roles:  and , giving  kN. Check the same critical corner forces:

[p3107] This conservative linear interaction checks both force directions; it does not substitute the larger horizontal bearing resistance for the critical axial direction. The conservative isotropic group resistance is:

[p3109] The lower 10.3 mm web, using the same conservative edge factors, gives 148.954 kN vertical and 157.891 kN horizontal bearing per bolt, both larger. Thus the upper column web controls the developed web bearing check.

[p3110] 6 EN minimum non-bearing-splice resistance

[p3111] The ordinary force checks above do not replace the separate minimum stiffness/resistance requirements in EN 1993-1-8, 6.2.7.1(13). Record and check these using P358 Checks 6/7. They are distinct from the 460 kN structural-integrity tie.

[p3112] For the weaker upper section,  kN,  kNm and  kNm:

[p3114] P358 recommends checking these separate minimum actions without combining them with each other. Major-axis plate couple capacities are 182.803 kNm in compression, 152.819 kNm in tension and 183.878 kNm for the packed bolt group, all above 58.220 kNm.

[p3115] For the tension value, the flange plate’s net area is  mm², giving  kN. Its gross yield resistance is 894.6 kN. Following the conservative P358 Check 2 block-tearing expression:

[p3118] Net fracture controls:  kNm. This is a minimum-moment component check, not verification of the specified accidental tie.

[p3119] The two external plates’ conservative elastic minor-axis bending resistance is  kNm > 27.0688. With eight flange bolts at ,  mm,  mm². Applying half the minimum moment to each flange gives a maximum bolt force:

[p3121] The critical components are 19.335 kN horizontally and 8.056 kN vertically. Flange-cover bearing is ,  kN, so . Both shear and bearing pass.

[p3122] Minimum major-axis shear is resisted by the two web plates with  kN. Using the P358 column-end-to-centroid lever 90 mm gives group moment  kNm and maximum web-bolt resultant 40.758 kN, below the developed bearing/shear resistances.

[p3123] Minimum minor-axis shear is resisted by the flange covers with  kN. Sharing it between flanges, using the 170 mm column-end-to-centroid lever and  mm², gives maximum flange-bolt resultant 12.935 kN, below the packed 109.660 kN resistance. The critical bearing components are 12.471 and 3.431 kN, giving .

[p3124] The required minimum actions therefore do not overturn the developed component result.

[p3125] 7 Structural integrity and conclusion

[p3126] The supplied accidental vertical tying demand is 460 kN. EN 1991-1-7, A.6, and P358 Check 8 require a separate tension/structural-integrity load path. Its numerical verification is expressly outside this task: no tying pass is inferred from compression, bolt shear or the minimum-moment checks.

[p3127] Conclusion. The supplied ULS forces and EN minimum non-bearing-splice requirements pass the developed plate, bolt and column-web checks. Overall acceptance still requires the separately excluded 460 kN tying verification and the stated packed fit-up.

[p3128] C039 Bolted beam cover plate splice

[p3129] 2.1 Section data materials and factors

[p3130] Adopt the first-generation BS EN 1993-1-1:2005 and BS EN 1993-1-8:2005 with their UK National Annexes, and the generic splice procedure in SCI P398 Section 4.3. Use the SCI P363 2015 section table, pages B4–B5, consistently: 457 × 191 × 67 UKB has h = 453.4, b = 189.9, tw = 8.5, tf = 12.7 and r = 10.2 mm; A = 8550 mm² and Iy = 294 × 10⁶ mm⁴. The nominal root radius differs from some later manufacturers’ tables; the present calculations use this one cited table throughout.

[p3131] For S275 components no thicker than 16 mm, fy = 275 and fu = 410 N/mm² (BS EN 10025-2:2004 Table 7, selected by UK NA to BS EN 1993-1-1, NA.2.4). E = 210000 N/mm² (BS EN 1993-1-1, 3.2.6). Use γM0 = γM1 = 1.0 and γM2,section = 1.10 for member net fracture; for bolts, bearing and block tearing γM2,joint = 1.25, and γM3,ser = 1.10 for SLS slip (respective UK NAs, 6.1 and Table 2.1; SCI P398 Steps 2–5). Distinguish these two γM2 values.

[p3132] For M20 class 8.8 bolts, As = 245 mm², fub = 800 N/mm² and fyb = 640 N/mm² (BS EN 1993-1-8, Table 3.1; SCI P363 bolt tables). Hole diameter d0 = 22 mm and surface slip factor μ = 0.5 are specified; the latter is Class A in BS EN 1993-1-8 Table 3.7.

[p3133] 2.2 Distribution of splice actions

[p3134] Use the rectangular web model in SCI P398 Section 4.3 Step 1: Aw = tw(h − 2tf) = 8.5(453.4 − 25.4) = 3638 mm²; Iw = 8.5(428)³/12 = 55.5353 × 10⁶ mm⁴. The complementary area and inertia, including root contributions, are assigned to the flange system. Thus Aw/A = 0.425497 and Iw/Iy = 0.188896. This maintains total force and moment equilibrium without discarding the web moment.

[p3135] Ff,M = (1 − Iw/Iy)M/(h − tf); Ff,N = (1 − Aw/A)N/2; Ft = Ff,M − Ff,N; Fc = Ff,M + Ff,N. N is positive in compression. Nw = NAw/A, Mw = MIw/Iy, and the web carries V (SCI P398 Step 1).

[p3136] At ULS, Ff,M = 0.811104(200000)/440.7 = 368.098 kN; Ff,N = 0.574503(150)/2 = 43.088 kN. Hence Ft = 325.011 kN, Fc = 411.186 kN, Nw = 63.825 kN compression, Mw = 37.779 kNm and Vw = 150 kN.

[p3137] At SLS, Ff,M = 244.785 kN and Ff,N = 28.725 kN. Hence Ft,ser = 216.060 kN, Fc,ser = 273.510 kN, Nw,ser = 42.550 kN compression, Mw,ser = 25.123 kNm and Vw,ser = 100 kN. Each web plate carries one half of the web actions.

[p3138] 2.3 Bolt strengths and selected arrangement

[p3139] Fv,Rd = αv fub As/γM2 = 0.6(800)(245)/1.25 = 94.08 kN per threaded shear plane (BS EN 1993-1-8 Table 3.4). This gives 94.08 kN for each flange bolt and 188.16 kN for each double-shear web bolt. There is no external bolt-axis tension in this in-plane splice model.

[p3140] Fp,C = 0.7fubAs = 137.20 kN; Fs,Rd,ser = ks n μ Fp,C/γM3,ser = 1.0 n(0.5)(137.20)/1.10 = 62.364n kN (BS EN 1993-1-8, 3.9.1, Eqs 3.6b and 3.7, Table 3.6). The flange has n = 1 friction plane and the web n = 2; their SLS slip resistances are 62.364 and 124.727 kN per bolt respectively.

[p3141] The most loaded flange bolt carries 411.186/6 = 68.531 kN at ULS and 273.510/6 = 45.585 kN at SLS. Utilizations are 68.531/94.08 = 0.728 and 45.585/62.364 = 0.731: both pass. The tension-flange bolt forces are smaller, 54.168 and 36.010 kN.

[p3142] The minimum flange-plate transverse edge distance is (180 − 120)/2 = 30 mm. All end/edge distances exceed 1.2d0 = 26.4 mm; longitudinal pitches exceed 2.2d0 = 48.4 mm and transverse spacings exceed 2.4d0 = 52.8 mm (BS EN 1993-1-8 Table 3.3). The compression-plate pitches 80 and 120 mm are below 14t = 168 mm. Each flange transfer length is 160 mm < 15d = 300 mm, so no long-joint reduction applies (3.8).

[p3143] For flange-plate bearing, αb = min[60/66, 80/66 − 0.25, 800/410, 1] = 0.9091 and k1 = min[2.8(30)/22 − 1.7, 1.4(120)/22 − 1.7, 2.5] = 2.1182. Fb,Rd = k1αbfudt/γM2 = 2.1182(0.9091)(410)(20)(12)/1.25 = 151.59 kN > 68.531 kN (Table 3.4). The beam flange has e2 = (189.9 − 120)/2 = 34.95 mm and t = 12.7 mm, giving k1 = 2.5 and Fb,Rd = 189.35 kN, also adequate.

[p3144] The selected preloaded normal-hole arrangement is suitable for Category B: slip is checked at SLS and shear/bearing at ULS (BS EN 1993-1-8, 3.4.1 and Table 3.2). A Category B assessment does not establish slip resistance at ULS.

[p3145] 2.4 Web bolt group actions at ULS and SLS

[p3146] On either half, the bolt-line centroid is e = (70 + 155)/2 = 112.5 mm from the butt. Relative bolt coordinates are x = ±42.5 mm and y = −120, 0, +120 mm; J = Σ(x² + y²) = 6(42.5²) + 4(120²) = 68437.5 mm². Include Mgroup = Mw + Ve, taking the additive envelope required on one half of the splice (SCI P398 Step 1; elastic bolt-group equilibrium).

[p3147] At ULS, Mgroup = 37.779 + 150(0.1125) = 54.654 kNm. The critical corner has |Fx| = Nw/6 + Mgroup(120)/J = 63.825/6 + 54654.104(120)/68437.5 = 106.469 kN; |Fy| = V/6 + Mgroup(42.5)/J = 25 + 54654.104(42.5)/68437.5 = 58.940 kN. Resultant Fv,Ed = √(106.469² + 58.940²) = 121.695 kN < 188.16 kN: utilization 0.647, pass. Each cover plate takes one half of these force components.

[p3148] At SLS, Mgroup,ser = 25.123 + 100(0.1125) = 36.373 kNm; Fx,ser = 70.869 kN and Fy,ser = 39.255 kN. Fv,Ed,ser = √(70.869² + 39.255²) = 81.015 kN < 124.727 kN: utilization 0.650, pass against slip. Separate connected-part bearing is checked in 2.9.

[p3149] 2.5 Flange plate tension and block tearing

[p3150] Ag = 180(12) = 2160 mm²; Anet = (180 − 2 × 22)(12) = 1632 mm². Npl,Rd = Agfy/γM0 = 594.00 kN and Nu,Rd = 0.9Anetfu/γM2,section = 0.9(1632)(410)/1.10 = 547.462 kN (BS EN 1993-1-1, 6.2.3, Eqs 6.6 and 6.7). Governing 547.462 kN > 325.011 kN; utilization 0.594, pass.

[p3151] For the full two-line end block, the bolt-group length from the plate free end is 60 + 2(80) = 220 mm. Ant = (120 − 22)(12) = 1176 mm² and Anv = 2[220 − 2.5(22)](12) = 3960 mm². Veff,1,Rd = fuAnt/γM2,joint + fyAnv/(√3γM0) = 410(1176)/1.25 + 275(3960)/√3 = 1014.462 kN > 325.011 kN (BS EN 1993-1-8, 3.10.2, Eq 3.9).

[p3152] Also check an eccentric outer strip containing one bolt line: Ant = (30 − 11)(12) = 228 mm² and Anv = [220 − 2.5(22)](12) = 1980 mm². Eq 3.10 gives Veff,2,Rd = 0.5(410)(228)/1.25 + 275(1980)/√3 = 351.759 kN > Ft/2 = 162.505 kN. Shorter one-row and two-row strips receive only their corresponding bolt forces and are less critical. These block paths pass. The beam-flange gross and net tension resistances are 663.23 and 621.574 kN respectively, also above Ft.

[p3153] 2.6 Flange plate compression buckling

[p3154] Nearest rows across the butt are at ±[280 − 60 − 2(80)] = ±60 mm; cross-joint spacing p1,j = 120 mm. p/t = 120/12 = 10 > 9ε = 9√(235/275) = 8.320, so local column buckling is checked (SCI P398 Step 4). Use the specified Lcr = 0.6(120) = 72 mm.

[p3155] i = t/√12 = 3.464 mm; λ1 = π√(E/fy) = 86.814; λbar = Lcr/(iλ1) = 0.23941. For a solid strip use curve c, α = 0.49 (BS EN 1993-1-1 Tables 6.1 and 6.2; SCI P398 Step 4). Φ = 0.5[1 + 0.49(0.23941 − 0.2) + 0.23941²] = 0.53832; χ = 1/[Φ + √(Φ² − λbar²)] = 0.97995 (6.3.1.2, Eq 6.49).

[p3156] Nb,Rd = χAgfy/γM1 = 0.97995(2160)(275) = 582.089 kN > Fc = 411.186 kN; utilization 0.706, pass. Filled bolt holes are not deducted for compression (BS EN 1993-1-1, 6.2.4).

[p3157] 2.7 Web plates and beam web in shear

[p3158] For each web plate, SCI P398 Step 5 uses Vg,Rd = fyht/(1.27√3γM0). Thus the two plates give 2(275)(340)(10)/(1.27√3) = 850.11 kN. Their net shear area is 2(340 − 3 × 22)(10) = 5480 mm²; Vnet,Rd = fuAv,net/(√3γM2,section) = 410(5480)/(√3 × 1.10) = 1179.27 kN. Governing shear resistance 850.11 kN > 150 kN: pass.

[p3159] A conservative top block containing the two top bolts in one plate has Ant = (85 − 22)(10) = 630 mm² and Anv = 2(50 − 11)(10) = 780 mm². Eq 3.9 gives resistance 410(630)/1.25 + 275(780)/√3 = 330.48 kN. Its conservative vertical demand is no more than 2(58.940/2) = 58.940 kN. Larger two-row/three-row blocks have greater net shear paths and also pass; an outer single-line eccentric path gives 437.10 kN against at most 75 kN per plate (BS EN 1993-1-8, 3.10.2).

[p3160] For the beam, Av = A − 2btf + (tw + 2r)tf = 8550 − 2(189.9)(12.7) + (8.5 + 20.4)(12.7) = 4093.57 mm² (BS EN 1993-1-1, 6.2.6(3)). Vpl,Rd = 4093.57(275)/√3 = 649.94 kN. Av,net = 4093.57 − 3(22)(8.5) = 3532.57 mm²; Vnet,Rd = 410(3532.57)/(√3 × 1.10) = 760.19 kN (SCI P398 Step 5). Governing 649.94 kN > 150 kN: pass.

[p3161] The beam web is unnotched; beam-end block tearing is not the notched-beam mechanism (SCI P398 Step 5). The clear web slenderness 407.6/8.5 = 47.95 and plate slenderness 340/10 = 34 are below 72ε/1.2 = 55.46; no shear-buckling reduction is required even using η = 1.2 (BS EN 1993-1-1, 6.2.6(6), EN 1993-1-5 Section 5).

[p3162] 2.8 Web plates under combined actions

[p3163] For the two plates, Nwp,Rd = 2htfy = 1870.0 kN and Wwp = 2th²/6 = 385333 mm³. Since VEd = 150 kN < 0.5(850.11) = 425.06 kN, no high-shear reduction is needed; Mc,wp,Rd = Wwpfy = 105.967 kNm (BS EN 1993-1-1, 6.2.8–6.2.10; SCI P398 Step 5).

[p3164] The combined criterion is Nwp,Ed/Nwp,Rd + Mwp,Ed/Mc,wp,Rd = 63.825/1870 + 54.654/105.967 = 0.550 < 1: pass. As a further conservative net-section screen, Inet = 210(340)³/12 − 10[3(22)³/12 + 22(2 × 120²)] = 52.7812 × 10⁶ mm⁴, Wnet = 310478 mm³. With τ = 1.5(150000)/5480 = 41.058 N/mm² and σmax = 63824.6/5480 + 54.6541 × 10⁶/310478 = 187.69 N/mm², √(σmax² + 3τ²) = 200.7 N/mm² < 275 N/mm² (elastic yield criterion, BS EN 1993-1-1, 6.2.1(5)).

[p3165] 2.9 Separate bearing checks for the beam web and cover plates

[p3166] Use the conservative resultant-bearing method expressly given in SCI P398 Section 4.3 Step 2, page 55: choose the smaller end/edge geometry for any direction and compare the resultant bolt force with that resistance. BS EN 1993-1-8 Table 3.4 gives Fb,Rd = k1αbfudt/γM2, αb = min[e1/(3d0), p1/(3d0) − 0.25, fub/fu, 1] and k1 = min[2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5] for an edge bolt.

[p3167] The beam web has butt-face distance 70 mm and actual top/bottom distance 453.4/2 − 120 = 106.7 mm; its horizontal/vertical pitches are 85/120 mm. Conservatively use e1 = e2 = 70 mm and p1 = p2 = 85 mm. Then αb = min[70/66, 85/66 − 0.25, 800/410, 1] = 1 and k1 = 2.5. Fb,Rd,beam = 2.5(1)(410)(20)(8.5)/1.25 = 139.40 kN > 121.695 kN; utilization 0.873, pass. The 50 mm plate edges have not been substituted for beam-web edges.

[p3168] Each web cover plate has free-end and top/bottom distances 50 mm. Taking both pitches conservatively as 85 mm gives αb = 50/66 = 0.757576 and k1 = 2.5. Fb,Rd,plate = 2.5(0.757576)(410)(20)(10)/1.25 = 124.242 kN > 121.695/2 = 60.848 kN; utilization 0.490, pass. Both covers together provide 248.485 kN.

[p3169] Conclusion: the specified splice passes the assessed component checks and the Category B serviceability slip check using the stated SCI resultant-bearing method. This does not certify ULS slip resistance, joint rotational stiffness, fatigue, fire or the overall supporting structure.

[p3170] C041 Welded beam to column local components

[p3171] 2.1 Section data and resistance factors

[p3172] Use first-generation BS EN 1993-1-8:2005 component rules with the UK National Annex, and SCI P398 Section 3.4 for welded joints and Section 2.5 Steps 6A–6B for stiffeners. SCI P363 2015, pages B4–B5, gives the beam 305 × 165 × 46 UKB: hb = 306.6, bb = 165.7, twb = 6.7, tfb = 11.8 and rb = 8.9 mm, A = 5870 mm² and Wpl,y = 720000 mm³. For the column 533 × 210 × 82 UKB: hc = 528.3, bc = 208.8, twc = 9.6, tfc = 13.2, rc = 12.7 and dc = 476.5 mm, A = 10500 mm².

[p3173] For these S275 elements and the 10/15 mm stiffeners, use fy = 275 and fu = 410 N/mm² (BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1, NA.2.4). E = 210000 N/mm² and ε = √(235/275) = 0.92442 (BS EN 1993-1-1, 3.2.6 and Table 5.2). γM0 = γM1 = 1.0; weld γM2 = 1.25 (UK NAs, 6.1 and BS EN 1993-1-8 Table 2.1). A 10 mm equal-leg beam-flange weld has throat ab = 10/√2 = 7.071 mm for the local width calculation only.

[p3174] 2.2 Beam flange forces

[p3175] Adopt the SCI P398 Section 3.4 Step 1 flange-couple model, with all end moment represented by equal flange forces. The lever arm is z = hb − tfb = 306.6 − 11.8 = 294.8 mm (BS EN 1993-1-8 Figure 6.15(a)). Ft,Ed = Fc,Ed = MEd/z = 170000/294.8 = 576.662 kN. The web carries vertical shear VEd = 57 kN. Do not add this vertical beam shear directly to the horizontal panel-shear force.

[p3176] This is the specified local component-method assessment; it is not an alternative elastic stress distribution in which web moment is separately retained.

[p3177] 2.3 Unstiffened tension zone

[p3178] For the beam-flange/unstiffened-column-flange load introduction, k = min[(tfc/tfb)(fy,c/fy,b), 1] = min[13.2/11.8, 1] = 1. The effective flange width is beff = min[twc + 2rc + 7ktfc, bb, bc] = min[9.6 + 25.4 + 92.4, 165.7, 208.8] = 127.4 mm (BS EN 1993-1-8, 4.10(2), Eq 4.6; 6.2.6.4.3, Eq 6.20). The ductility width criterion beff ≥ (fy,b/fu,b)bb requires 127.4 ≥ (275/410)(165.7) = 111.140 mm: satisfied.

[p3179] Ft,fb,Rd = befftfbfy,b/γM0 = 127.4(11.8)(275) = 413.413 kN < 576.662 kN. Utilization 1.395: unstiffened flange load introduction fails.

[p3180] For column web tension, beff,t,wc = tfb + 2√2ab + 5(tfc + rc) = 11.8 + 20 + 5(13.2 + 12.7) = 161.3 mm (BS EN 1993-1-8, 6.2.6.3, Eq 6.16).

[p3181] Avc = A − 2bctfc + (twc + 2rc)tfc = 10500 − 2(208.8)(13.2) + (9.6 + 25.4)(13.2) = 5449.68 mm² (BS EN 1993-1-1, 6.2.6(3)). For a single-sided joint β = 1 (BS EN 1993-1-8 Table 5.4); ω = [1 + 1.3(befftwc/Avc)²]^−0.5 = [1 + 1.3(161.3 × 9.6/5449.68)²]^−0.5 = 0.951321 (Table 6.3).

[p3182] Ft,wc,Rd = ωbefftwcfy,c/γM0 = 0.951321(161.3)(9.6)(275) = 405.103 kN < 576.662 kN (Eq 6.15). Utilization 1.423: unstiffened column-web tension fails.

[p3183] 2.4 Unstiffened compression zone

[p3184] The effective beam-flange compression resistance is the same 413.413 kN < 576.662 kN: fails (SCI P398 Section 3.4 Step 3; BS EN 1993-1-8, 4.10 and 6.2.6.4.3).

[p3185] For column-web compression, beff,c,wc = 161.3 mm and ω = 0.951321. The specified absence of separately applied column longitudinal compression gives kwc = 1.0 (BS EN 1993-1-8, 6.2.6.2(2), Eq 6.14). dc = hc − 2(tfc + rc) = 476.5 mm; λp = 0.932√[beff dc fy/(Etwc²)] = 0.932√[161.3(476.5)(275)/(210000 × 9.6²)] = 0.97398. Since λp > 0.72, ρ = (λp − 0.2)/λp² = 0.815886 (Eqs 6.13a–c).

[p3186] Fc,wc,Rd = min[ωkwcbefftwcfy/γM0, ωkwcρbefftwcfy/γM1] = min[405.103, 330.518] = 330.518 kN < 576.662 kN (Eq 6.9). Utilization 1.745: unstiffened web compression fails. The stated flange restraints address the column-sway mode in Figure 6.7; they do not remove the local buckling reduction ρ.

[p3187] 2.5 Column web panel shear

[p3188] Applicability: dc/twc = 476.5/9.6 = 49.635 < 69ε = 63.785 (BS EN 1993-1-8, 6.2.6.1(1)). Vwp,Rd = 0.9fy,cAvc/(√3γM0) = 0.9(275)(5449.68)/√3 = 778.728 kN (Eq 6.7).

[p3189] Using β = 1, the local panel demand associated with the flange couple is Vwp,Ed = MEd/z = 576.662 kN. Vwp,Ed/Vwp,Rd = 0.740 < 1: the unstiffened panel passes. This is the conventional isolated-joint model with no beneficial subtraction of column shear. A global-frame panel-force assessment would additionally require the adjacent column actions (BS EN 1993-1-8, 5.3(3)). No stiffener enhancement to panel shear is needed here.

[p3190] 2.6 Fixed tension stiffeners

[p3191] The paired 90 × 15 mm plates are symmetric. Their net width at the 15 mm chamfer is bsn = 90 − 15 = 75 mm. SCI P398 Section 2.5 Step 6A recommends bsg ≥ 0.75(bc − twc)/2 = 0.75(208.8 − 9.6)/2 = 74.7 mm; the fixed 90 mm width satisfies this.

[p3192] Conservatively put the complete flange force into the pair, rather than relying on a favourable split with the deficient unstiffened web. Each stiffener demand is Fs,Ed = 576.662/2 = 288.331 kN. The pair net yield resistance is 2bsntsfy/γM0 = 2(75)(15)(275) = 618.750 kN > 576.662 kN; utilization 0.932, pass (SCI P398 Step 6A and Section 3.4 Step 2).

[p3193] Each plate’s longitudinal shear resistance is Vs,Rd = 0.9Lsts fy/(√3γM0) = 0.9(225)(15)(275)/√3 = 482.268 kN > 288.331 kN. Equivalently Ls ≥ Fs,Ed√3γM0/(0.9tsfy) = 134.520 mm, and 225 mm also exceeds 1.9bsn = 142.5 mm (SCI P398 Step 6A).

[p3194] The two column-web transfer planes give Vweb,Rd = 2Lstwcfy/(√3γM0) = 2(225)(9.6)(275)/√3 = 685.892 kN > 576.662 kN. Required Ls ≥ 288331√3/(9.6 × 275) = 189.168 mm < 225 mm. The end-of-partial-stiffener web-tension check for opposite moments on both sides does not apply to this single-sided joint (SCI P398 Step 6A).

[p3195] However, stiffening makes at most the full beam flange effective: bb tfb fy = 165.7(11.8)(275) = 537.697 kN < 576.662 kN. The plates themselves pass, but the flange-couple component model still cannot verify 170 kNm. Stiffener-to-flange and stiffener-to-web weld sizes/effective runs are not supplied; their numerical resistance is not established by the plate checks.

[p3196] 2.7 Fixed compression stiffeners

[p3197] Use the paired full-depth 80 × 10 mm plates and a cruciform effective column-web strip. The gross outstand ratio bsg/ts = 80/10 = 8 < 14ε = 12.942, so no outstand reduction is required (SCI P398 Section 2.5 Step 6B; BS EN 1993-1-1 Table 5.2). For buckling, As,eff = (30εtwc + ts)twc + 2bsgts = [30(0.92442)(9.6) + 10](9.6) + 1600 = 4251.826 mm².

[p3198] Is = ts(2bsg + twc)³/12 = 10(169.6)³/12 = 4.06533 × 10⁶ mm⁴; i = √(Is/As,eff) = 30.921 mm. The assigned buckling length is the clear flange-face distance, Lcr = 528.3 − 2(13.2) = 501.9 mm. λbar = 501.9/[30.921π√(210000/275)] = 0.18697 < 0.2, hence χ = 1.0 and Nb,Rd = 4251.826(275) = 1169.252 kN > 576.662 kN (BS EN 1993-1-1, 6.3.1.2–6.3.1.3; SCI P398 Step 6B).

[p3199] At the flange contact section, allow for the chamfers: As,contact = 2(80 − 15)(10) + beff,c,wc twc = 1300 + 161.3(9.6) = 2848.48 mm². Nc,Rd = 2848.48(275) = 783.332 kN > 576.662 kN: cross-section passes (SCI P398 Step 6B). This assumes the full-depth plates have the stated load path into the flanges. A bearing fit or force-transferring weld detail must be established; no such weld geometry is given. As in tension, the full beam-flange resistance remains only 537.697 kN within the adopted flange-couple model.

[p3200] 2.8 Verification conclusion and scope

[p3201] The unstiffened tension and compression zones fail; the unstiffened column web panel passes. The fixed tension-stiffener plates pass net tension and load-transfer shear, and the compression-stiffener effective section passes contact yielding and buckling. Nevertheless, the full beam-flange local resistance 537.697 kN is below 576.662 kN. Its corresponding flange-couple moment is 537.697(0.2948) = 158.513 kNm < 170 kNm. Thus the connection is not verified for the given moment by the adopted SCI welded-joint component model.

[p3202] This verdict is confined to the requested local components. It does not equate the local flange-couple limit to the beam’s complete section moment resistance; it also does not verify unspecified stiffener welds, beam-web welds, fatigue, joint stiffness or overall column resistance.

[p3203] C110 Tension rod and two weld arrangements

[p3204] 2.1 Material and rod resistance

[p3205] Use first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010 with their Singapore National Annexes. Adopt product-standard strengths: S275 has f_u=410 N/mm² for the applicable 3–100 mm range (EN 10025-2:2004, Table 7; NA to SS EN 1993-1-1, NA.2.4). The rod's f_y=275 N/mm² is explicitly assigned; it is not inferred from its 50 mm diameter. Use γ_M0=1.00 (Singapore NA to SS EN 1993-1-1, NA.2.15) and γ_M2=1.25 for welds (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1).

[p3206] The rod sees the specified 200 kN; the factor of two applies only to weld design.

[p3207] A_g=π d²/4=π(50)²/4=1963.50 mm²

[p3208] N_pl,Rd=A_gf_y/γ_M0=1963.50(275)/1.00=539.96 kN.

[p3209] The resistance equation is SS EN 1993-1-1, 6.2.3(2)(a), Eq. (6.6). Thus 200/539.96=0.370<1.00: the rod gross section passes. This is not a check of the locally slotted/net rod section.

[p3210] 2.2 Option 1 flare groove welds

[p3211] The flare-groove form is covered by SS EN 1993-1-8, 4.3.6 and Figure 4.2. Credit the assigned a=3R/8=3(25)/8=9.375 mm, rather than treating the sketch's 3R/4 dimension as an effective throat. GMAW penetration qualification is outside this assessment, as instructed. Two runs have specified effective length L=150 mm; no further end deduction is made (4.5.1(1)).

[p3212] Use an elastic line-weld group, permitted by 4.9(1)–(2), with the action and eccentricity prescribed:

[p3213] F_w,Ed=2(200)=400 kN

[p3214] e=R=25 mm

[p3215] M_Ed=Fe=400000(25)=10.00 kN m.

[p3216] Direct action is parallel to the longitudinal weld axes. The moment gives a linearly varying transverse action, greatest at each run end. Root-concentrated throat areas are used (4.5.3.2(2)–(4)):

[p3217] A_w=2aL=2812.50 mm²

[p3218] I_w=2aL³/12=5.27344×10⁶ mm⁴

[p3219] τ_∥=F/A_w=400000/2812.50=142.22 N/mm²

[p3220] t_T=M(L/2)/I_w=10⁷(75)/(5.27344×10⁶)=142.22 N/mm².

[p3221] At the prescribed 45° angle to the throat plane, σ_⊥=t_Tsin45°=100.57 N/mm² and τ_⊥=t_Tcos45°=100.57 N/mm² (directional components, 4.5.3.2). For S275, β_w=0.85 (Table 4.1). Both directional criteria are satisfied (SS EN 1993-1-8, 4.5.3.2(6), Eq. (4.1)):

[p3222] √(σ_⊥²+3(τ_⊥²+τ_∥²)) =√(100.57²+3(100.57²+142.22²))=318.02 <(410)/(0.85(1.25))=385.88 N/mm²

[p3223] |σ_⊥|=100.57<0.9(410)/1.25=295.20 N/mm².

[p3224] Also L=150>max(30,6a)=56.25 mm (4.5.1(2)); L<150a=1406.25 mm, so the long-lap reduction is not triggered (4.11(3)). Option 1 passes the assigned throat and eccentric-action verification, with governing stress utilisation 318.02/385.88=0.824.

[p3225] 2.3 Option 2 symmetric fillet welds

[p3226] The four runs are symmetric, so no eccentric moment is introduced in the prescribed model. Their effective area is

[p3227] A_w=4aL=4(5)(100)=2000 mm²

[p3228] τ_∥=400000/2000=200.00 N/mm².

[p3229] For longitudinal shear, the directional criterion reduces to τ_∥≤ f_u/(√(3)β_wγ_M2) (SS EN 1993-1-8, 4.5.3.2, Eq. (4.1)):

[p3230] 200.00<(410)/(√(3)(0.85)(1.25))=222.79 N/mm²

[p3231] F_w,Rd=2000(222.79)/1000=445.58 kN>400 kN.

[p3232] The normal-stress criterion is inactive. The effective length 100>max(30,6a)=30 mm and the lap length 100<150a=750 mm meet 4.5.1(2) and 4.11(3). Option 2 passes, utilisation 400/445.58=0.898. The verdict covers the gross rod and specified welds only; slot-end effects and the slotted rod's net section are not established by these checks.

[p3233] C111 Turnbuckle assembly plate bolt and support welds

[p3234] 2.1 Connecting plate in tension

[p3235] Adopt first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010. For the 15 mm S275 plate, use f_y=275, f_u=410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Member section factors are γ_M0=1.00, γ_M2=1.10 (same NA, NA.2.15); the connection factor is separately γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1).

[p3236] The centred hole gives A_g=120(15)=1800 mm² and A_net=(120-26)(15)=1410 mm² (SS EN 1993-1-1, 6.2.2.2). Gross yielding and net fracture are checked under the 80 kN design tension (6.2.3(2), Eqs. (6.6)–(6.7)):

[p3237] N_pl,Rd=1800(275)/1.00=495.00 kN

[p3238] N_u,Rd=0.9(1410)(410)/1.10=472.99 kN.

[p3239] Thus N_t,Rd=min(495.00,472.99)=472.99>80 kN, utilisation 0.169: the connecting plate passes gross and net tension.

[p3240] 2.2 Bolt shear and plate bearing

[p3241] Use a bearing-type bolt model (SS EN 1993-1-8, 3.4.1(1)(a)), one effective threaded shear plane as specified. Class 8.8 gives f_ub=800 N/mm² (Table 3.1), with α_v=0.60 for threads in shear (Table 3.4). The standard M24 coarse-thread stress area is A_s=353 mm² (SCI P207, standard bolt-property table); only its geometric stress area is used, not its older-code capacities.

[p3242] F_v,Rd=(α_v f_ubA_s)/(γ_M2) =(0.60(800)(353))/(1.25)=135.55 kN>80 kN.

[p3243] This is SS EN 1993-1-8, Table 3.4. Bolt shear utilisation is 0.590: pass.

[p3244] For connecting-plate bearing, e₁=60 mm, e₂=120/2=60 mm, d₀=26 mm and d=24 mm. Table 3.4 gives

[p3245] α_b=min((e₁)/(3d₀),(f_ub)/(f_u),1) =min(60/78,800/410,1)=0.76923

[p3246] k₁=min(2.8e₂/d₀-1.7,2.5)=min(4.76154,2.5)=2.50

[p3247] F_b,Rd=(k₁α_b f_udt)/(γ_M2) =(2.5(0.76923)(410)(24)(15))/(1.25)=227.08 kN.

[p3248] One effective shear plane makes a single-lap model the appropriate conservative interpretation. Apply the additional one-bolt-row limit in 3.6.1(10), Eq. (3.2):

[p3249] F_b,Rd≤(1.5f_udt)/(γ_M2) =(1.5(410)(24)(15))/(1.25)=177.12 kN>80 kN.

[p3250] Connecting-plate bearing passes, utilisation 80/177.12=0.452. Required end/edge minima 1.2d₀=31.2 mm are below 60 mm (Table 3.3). The single-lap resistance presumes hardened washers under both head and nut for class 8.8, as required by 3.6.1(10)–(11); their specification must accompany this detail. The mating turnbuckle lug's bearing is outside the supplied plate check.

[p3251] 2.3 Support attachment welds

[p3252] Use the directional method, SS EN 1993-1-8, 4.5.3.2. The fusion-face angles 60° and 120° lie at the permitted boundaries (4.3.2.1(1)). For equal 10 mm legs, geometry of the largest inscribed triangle gives a=scos(θ/2) (4.5.2(1)):

[p3253] a_U=10cos30°=8.6603 mm

[p3254] a_L=10cos60°=5.0000 mm.

[p3255] Both throats exceed 3 mm and each specified effective length of 120 mm exceeds max(30,6a) (4.5.2(2), 4.5.1). Matching S275 uses β_w=0.85 (Table 4.1), giving f_u/(β_wγ_M2)=410/(0.85×1.25)=385.88 N/mm² and 0.9f_u/γ_M2=295.20 N/mm².

[p3256] For a transverse force making angle α with the throat plane, the throat resultant t has σ_⊥=tsinα, τ_⊥=tcosα, τ_∥=0. Therefore both Eq. (4.1) limits give

[p3257] t_Rd=min{(385.88)/(√(sin²α+3cos²α)),(295.20)/(sinα)}

[p3258] R_i=a_iL_it_Rd,i.

[p3259] With the prescribed angles:

[p3260] The prescribed resistance-proportional sharing is an admissible simplified distribution (4.9(2)):

[p3261] R_U+R_L=442.67 kN>80 kN

[p3262] F_U=80(253.63)/(442.67)=45.84 kN

[p3263] F_L=34.16 kN.

[p3264] Each segment consequently has utilisation 80/442.67=0.181. Both support weld segments pass the prescribed transverse-resistance model. The assessed plate, bolt and weld checks pass subject to the stated washer requirement; no proprietary turnbuckle, thread or overall supporting-member capacity is established.

[p3265] C112 Stiffened extended fin plate

[p3266] 2.1 Fin plate classification

[p3267] Use first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010. Both local plates are S275 and no thicker than 16 mm: f_y=275, f_u=410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Adopt γ_M0=1.00 (same NA, NA.2.15), and weld γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1).

[p3268] The relevant connection classification is short versus long: short when t_p/z_p≥0.15, otherwise long (SCI P358, §5.4, “Short and long fin plates”). It is distinct from cross-section Classes 1–4.

[p3269] Before: 10/137.4=0.07278<0.15⇒long

[p3270] after: 10/50=0.200>0.15⇒short.

[p3271] Stiffening therefore removes the original long projection in the prescribed local model. No bolt-group or overall beam check is implied.

[p3272] 2.2 Governing section geometry

[p3273] Take x horizontally from the outside fin face towards the stiffener tip, and y vertically upwards from the bottom of the local fin leg. The stiffener projects 100 mm from the adjacent fin face; hence the overall width is 10+100=110 mm and height is 72.4+12=84.4 mm. A non-overlapping decomposition is:

[p3274] Equivalently use a 110×12 top rectangle and a 10×72.4 clear lower leg; these give identical properties. From area and moment equilibrium,

[p3275] A=2044 mm²

[p3276] x̄=(844(5)+1200(60))/(2044)=37.2896 mm

[p3277] ȳ=(844(42.2)+1200(78.4))/(2044)=63.4524 mm.

[p3278] The following properties are derived by the parallel-axis theorem; they are geometric identities, not tabulated section values:

[p3279] I_x=Σ[b_ih_i³/12+A_i(y_i-ȳ)²]=1.164731×10⁶ mm⁴

[p3280] I_y=Σ[h_ib_i³/12+A_i(x_i-x̄)²]=2.505918×10⁶ mm⁴

[p3281] I_xy=Σ A_i(x_i-x̄)(y_i-ȳ)=0.986539×10⁶ mm⁴.

[p3282] Because I_xy≠0, the horizontal centroidal axis is not principal. Pure horizontal moment requires unsymmetrical bending unless a restraining moment is supplied.

[p3283] 2.3 Elastic nominal moment check

[p3284] The revised nominal moment is M_x=V_Edz_p=100000(50)=5.000×10⁶ N mm = 5.000 kN m. The required criterion is first elastic yield, max|σ|≤ f_y/γ_M0=275 N/mm² (SS EN 1993-1-1, 6.2.1(5), Eq. (6.1); 6.2.5 concerns principal-axis bending).

[p3285] For the prescribed pure M_x, take no unspecified secondary moment M_y. Solving elastic stress equilibrium gives

[p3286] σ(x,y)=(M_x{I_y(y-ȳ)-I_xy(x-x̄)})/(I_xI_y-I_xy²).

[p3287] This is the linear elastic section solution consistent with SS EN 1993-1-1, 6.2.1 and equilibrium in SS EN 1993-1-8, 2.5. At the critical bottom corner (x,y)=(10,0), substitution gives σ=-339.47 N/mm². Evaluation of all polygon vertices gives extremes -339.47 and +229.46 N/mm². Thus

[p3288] (339.47)/(275)=1.234>1.00

[p3289] M_el,Rd=5.000(275)/(339.47)=4.050 kN m<5.000 kN m.

[p3290] The local section fails the specified first-yield criterion for pure horizontal moment.

[p3291] For comparison only, imposing horizontal curvature without its natural coupled bending would give W_el,x=I_x/max(ȳ,84.4-ȳ)=18355.97 mm³ and W_el,xf_y/γ_M0=5.048 kN m. That narrow apparent pass requires a secondary restraint moment |M_y|=M_xI_xy/I_x=4.235 kN m. No such restraint is prescribed, so the scalar comparison is not the governing verification.

[p3292] 2.4 Supplementary ideal plastic resistance

[p3293] Report an ideal fully plastic stress distribution σ=± f_y, preserving N=0 and M_y=0 (plastic equilibrium principles, SS EN 1993-1-8, 2.5; plastic stress integration underlying SS EN 1993-1-1, 6.2.5(2), Eq. (6.13)). No plastic redistribution is credited in the governing elastic check.

[p3294] Area and first-moment balance for the polygon give the inclined plastic neutral line, with coordinates in mm:

[p3295] y=62.142830+0.20978849x.

[p3296] The areas on either side are A_+=A_-=1022.00 mm²; their first moments about the y-axis are both Q_x,+=Q_x,-=38110.00 mm³, ensuring zero resultant axial force and zero M_y. Their first moments about the x-axis are Q_y,+=79832.92095 and Q_y,-=49863.87905 mm³. Therefore

[p3297] Z_pl,x^((M_y=0))=Q_y,+-Q_y,-=29969.04190 mm³

[p3298] M_pl,ideal=(275(29969.04190))/(1.00)=8.241 kN m.

[p3299] Although 8.241>5.000 kN m, this supplementary ideal plastic result does not remedy the first-yield failure and is not a demonstrated connection plastic resistance or rotation-capacity check.

[p3300] 2.5 Weld resistance

[p3301] Count only the accessible specified runs. Use the simplified resultant-force method (SS EN 1993-1-8, 4.5.3.3, Eqs. (4.2)–(4.4)); matching S275 gives β_w=0.85 (Table 4.1):

[p3302] f_vw,d=(410)/(√(3)(0.85)(1.25))=222.79 N/mm²

[p3303] q_Rd=5.6(222.79)=1247.62 N/mm.

[p3304] For the 290 mm stiffener-to-fin run, retain the 100 kN direct shear and conservatively transfer the 5.000 kN m local nominal moment through that run. Elastic line-weld equilibrium (4.9(1)–(2)) gives

[p3305] q_V=100000/290=344.83 N/mm

[p3306] q_M=6(5.000×10⁶)/290²=356.72 N/mm

[p3307] q_max=√(344.83²+356.72²)=496.14<1247.62 N/mm

[p3308] (utilisation 0.398).

[p3309] For the two primary attachment runs, use the prescribed projection arm of 100 mm, rather than the revised bolt-line arm:

[p3310] M_prim=100000(100)=10.000 kN m

[p3311] H=M_prim/446=22.422 kN

[p3312] V_i=100/2=50.000 kN.

[p3313] The moment is resisted by opposite H forces in the runs; each also carries half the shear. Hence

[p3314] R_i=√(50.000²+22.422²)=54.797 kN

[p3315] R_w,Rd=5.6(100)(222.79)/1000=124.762 kN.

[p3316] Both primary runs pass, utilisation 54.797/124.762=0.439. Every effective length exceeds max(30,6a)=33.6 mm and a=5.6>3 mm (4.5.1–4.5.2). The specified welds pass the assessed actions, but the fixed detail does not pass the governing local elastic nominal-moment criterion. Bolt-group, overall beam and full connection stability/resistance remain outside this local assessment.

[p3317] C114 Hybrid beam splice component verification

[p3318] 2.1 Reference data and material basis

[p3319] Use first-generation SS EN 1993-1-1:2010 (EC1), SS EN 1993-1-8:2010 (EC8) and their Singapore National Annexes. The original EN 1993-1-1:2005 text and EN 1993-1-8:2005 + corrigenda text provide the rules below. Material product values follow Singapore NA1, NA.2.4, with the 2019 amendment, and EN 10025-2:2004, Table 7: S355 f_y = 355 MPa for every assessed component here (t ≤ 16 mm), f_u = 470 MPa. Use γ_M0 = γ_M1 = 1.00, γ_M2,net = 1.10 (Singapore NA1 NA.2.15), and γ_M2,bolt/bearing = γ_M3,ULS = 1.25 (Singapore NA8 NA.2.3/Table NA.1).

[p3320] The British Steel UB dimensions/property table gives UB 533 × 210 × 92: h = 533.1 mm, b = 209.3 mm, t_w = 10.1 mm, t_f = 15.6 mm, r = 12.7 mm, I_y = 55,227 cm⁴ = 552.270 × 10⁶ mm⁴. For M20 class 8.8, f_ub = 800 MPa, f_yb = 640 MPa (EC8 Table 3.1), A_s = 245 mm² (ISO 898-1 nominal stress-area table). The supplied d_0 = 22 mm, μ = 0.5 and one effective friction interface are retained. Bolt-hole distances exceed the EC8 Table 3.3 minimum end/edge distance 1.2d_0 = 26.4 mm and pitches exceed 2.2d_0 = 48.4 mm.

[p3321] Interpret the web as one 12 mm cover plate, with two horizontal columns × five vertical bolt positions on each side. For the lower flange, the eight bolts per side are interpreted as four longitudinal stations × two transverse lines, consistent with a full-width 209.3 mm plate and 50 mm side distances; gauge = 209.3 − 2(50) = 109.3 mm and longitudinal pitch = 80 mm. The supplied description does not explicitly enumerate these flange stations; the net-section result below is contingent on this interpretation. No additional cover plate or friction interface is credited. No bolt axial tension is introduced merely because the lower flange carries longitudinal tension.

[p3322] 2.2 Distribution of actions

[p3323] Apply the stipulated elastic second-moment distribution, assigning the rectangular web between flange faces to the web and the residual section inertia (including root fillets) to the flanges. This partition is explicit; the root-fillets are not counted twice (EC8 2.5, equilibrium).

[p3324] h_w = h − 2t_f = 533.1 − 2(15.6) = 501.9 mm.

[p3325] I_web = t_w h_w³/12 = 10.1(501.9)³/12 = 106.412 × 10⁶ mm⁴.

[p3326] M_web = M I_web/I_y = 100(106.412/552.270) = 19.268 kNm; M_flanges = 100 − 19.268 = 80.732 kNm.

[p3327] Flange centroid spacing z_f = h − t_f = 517.5 mm. Lower flange tension and upper flange compression are equal: F_f = M_flanges/z_f = 80.732(1000)/517.5 = 156.004 kN. The web carries V = 100 kN and M_web = 19.268 kNm; no applied axial force exists.

[p3328] For one web bolt group, the nearest and farthest columns are 110/2 = 55 mm and 55 + 80 = 135 mm from the splice plane, so group-centroid eccentricity e = 95 mm. Taking the adverse combination of direct web moment and shear eccentricity, M_g = 19.268 + 100(0.095) = 28.768 kNm. Relative bolt coordinates are x = ±40 mm and y = −160, −80, 0, 80, 160 mm. J_g = Σ(x² + y²) = 10(40²) + 2[160² + 80² + 0² + 80² + 160²] = 144,000 mm².

[p3329] Elastic bolt actions: F_x,i = −M_g y_i/J_g, F_y,i = V/10 + M_g x_i/J_g. Thus |F_x|max = 28.768(10⁶)(160)/(144,000 × 1000) = 31.965 kN; |F_y|max = 100/10 + 28.768(10⁶)(40)/(144,000 × 1000) = 17.991 kN; F_max = √(31.965² + 17.991²) = 36.680 kN. Each lower-flange bolt transfers 156.004/8 = 19.500 kN in shear.

[p3330] 2.3 Preloaded bolt slip resistance

[p3331] Treat both bolted splice components as Category C, slip resistant at ULS (EC8 3.4.1/Table 3.2). Normal holes give k_s = 1.0 (EC8 Table 3.6). With no externally induced bolt axial tension, EC8 3.9.1, Eqs.3.6–3.7 gives:

[p3332] F_p,C = 0.7f_ub A_s = 0.7(800)(245) = 137.200 kN;

[p3333] F_s,Rd = k_s n μ F_p,C/γ_M3 = 1.0(1)(0.5)(137.200)/1.25 = 54.880 kN per bolt.

[p3334] Web: 36.680 < 54.880 kN (utilization 0.668): PASS. Lower flange: 19.500 < 54.880 kN (utilization 0.355): PASS. The bolt count on the opposite side of the splice is not added to a single side's resistance.

[p3335] EC8 3.9.3 requires the welds to be completed before final tightening where preloaded bolts and welds share load; the specified sequence satisfies this condition. As a conservative supplementary bolt-shear check, F_v,Rd = 0.6f_ub A_s/γ_M2 = 94.080 kN per threaded plane (EC8 Table 3.4), also above both demands. The 320 mm vertical group span, if treated as a long shear-transfer length, gives β_Lf = 1 − (320 − 300)/(200 × 20) = 0.995 and 93.610 kN, still above 36.680 kN (EC8 3.8).

[p3336] 2.4 Bolt bearing in web splice components

[p3337] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Resolve bearing along the vertical and horizontal directions; use the smallest coefficient for each direction with the largest component force. All applicable transverse end/edge/pitch expressions permit k_1 = 2.5 here.

[p3338] For horizontal force, α_b = min[50/(3 × 22), 80/(3 × 22) − 0.25, 800/470, 1] = 0.75758, for both plate and beam web. For vertical force the cover plate governs with α_b = min[60/66, 80/66 − 0.25, 800/470, 1] = 0.90909. Beam-web first/last bolt distance to the overall-depth edge is 533.1/2 − 160 = 106.55 mm; taking the more conservative clear flat-web edge still leaves 78.25 mm, so pitch governs and α_b = 80/66 − 0.25 = 0.96212.

[p3339] Even the conservative linear component envelope gives 31.965/170.909 + 17.991/205.091 = 0.275 < 1 for the cover and 31.965/143.848 + 17.991/182.688 = 0.321 < 1 for the web. This stronger-than-elliptical comparison is a sufficient engineering envelope, not a replacement Eurocode interaction equation. Both components PASS.

[p3340] 2.5 Lower flange bearing and tension

[p3341] For longitudinal bearing, α_b = min[50/66, 80/66 − 0.25, 800/470, 1] = 0.75758. Side distance 50 mm and gauge 109.3 mm give k_1 = min[2.8(50)/22 − 1.7, 1.4(109.3)/22 − 1.7, 2.5] = 2.5 (EC8 Table 3.4).

[p3342] Beam flange: F_b,Rd = 2.5(0.75758)(470)(20)(15.6)/1250 = 222.182 kN/bolt. Cover plate: F_b,Rd = 2.5(0.75758)(470)(20)(16)/1250 = 227.879 kN/bolt. Both exceed 19.500 kN/bolt: PASS.

[p3343] For the interpreted two-hole transverse section, EC1 6.2.2.2 gives A_net = (b − 2d_0)t. For Category C, specifically check N_net,Rd = A_net f_y/γ_M0 (EC8 3.4.1(1)(c)); also show gross yield and conventional net fracture (EC1 6.2.3, Eqs.6.6–6.7):

[p3344] F_f,Ed = 156.004 kN < the smallest assessed resistance, 915.431 kN: PASS. Holes cannot simply be ignored at full flange yield because 991.620 < 1159.103 kN (EC1 6.2.5(4)); the explicit net-section checks above are therefore retained. These values depend on the stated two-line flange-layout interpretation.

[p3345] 2.6 Web cover plate shear and moment

[p3346] The cover is checked with h_p = 440 mm and t_p = 12 mm. EC1 6.2.6: A_v = 440(12) = 5280 mm²; V_pl,Rd = A_v f_y/(√3γ_M0) = 5280(355)/√3/1000 = 1082.185 kN > 100 kN. At one vertical bolt column, A_v,net = (440 − 5 × 22)(12) = 3960 mm²; V_net,Rd = 3960(470)/(√3 × 1.10)/1000 = 976.877 kN > 100 kN (generic SCI P358 §5.5 net-shear model).

[p3347] At the splice plane, M_Ed = 19.268 kNm and W_el = th_p²/6 = 12(440)²/6 = 387,200 mm³; M_el,Rd = W_el f_y/γ_M0 = 137.456 kNm (EC1 6.2.5). To cover the perforated column conservatively, use the larger group moment 28.768 kNm on the net section. Subtract five 22 mm high rectangular hole strips from the in-plane second moment:

[p3348] I_net = th_p³/12 − t Σ[d_0³/12 + d_0 y_i²] = 12(440)³/12 − 12Σ[22³/12 + 22y_i²] = 68.23476 × 10⁶ mm⁴, with y_i = −160, −80, 0, 80, 160 mm; W_net = I_net/(440/2) = 310,158 mm³.

[p3349] σ_max = 28.768(10⁶)/310,158 = 92.753 MPa. Conservative peak shear based on the net area is τ = 1.5V/A_v,net = 1.5(100,000)/3960 = 37.879 MPa. EC1 6.2.1(5), Eq.6.1 elastic criterion gives √(σ² + 3τ²) = √(92.753² + 3 × 37.879²) = 113.612 MPa < f_y/γ_M0 = 355 MPa. Shear and moment PASS. Using rectangular hole strips removes more material than the circular holes.

[p3350] 2.7 Beam web shear at the access hole

[p3351] Subtract the stated 15 mm access hole once at the upper web root; do not invent an additional lower cutout. Conservatively exclude root-fillets: h_eff = 533.1 − 2(15.6) − 15 = 486.9 mm; A_v,access = 486.9(10.1) = 4917.69 mm².

[p3352] EC1 6.2.6: V_pl,Rd = A_v,access f_y/(√3γ_M0) = 4917.69(355)/√3/1000 = 1007.927 kN > 100 kN: PASS. A further conservative envelope that also deducts all five bolt holes gives A_v,net = (486.9 − 5 × 22)(10.1) = 3806.69 mm² and V_net,Rd = 3806.69(470)/(√3 × 1.10)/1000 = 939.057 kN > 100 kN.

[p3353] For shear-buckling screening use η = 1.0 as specified in the Singapore NA to SS EN 1993-1-5, NA.2.4. The original intact web ratio h_w/t_w = 501.9/10.1 = 49.693 < 72√(235/355)/1.0 = 58.580. Thus an additional shear-buckling calculation is not triggered (EC1 6.2.6(6); SS EN 1993-1-5, 5.1). The local shear conclusion does not rely on using a cutout to make the web less slender.

[p3354] 2.8 Conclusion and task boundary

[p3355] The prescribed elastic action split gives lower-flange tension 156.004 kN, web moment 19.268 kNm and web shear 100 kN. Both specified bolted groups PASS ULS slip; assessed bearing, lower-flange gross/net tension and web-cover shear/moment checks PASS. Local beam-web shear yielding and net-section resistance at the access hole PASS. The displayed lower-flange net areas use two transverse bolt lines. Even the deliberately extreme envelope deducting all eight holes on one transverse section gives (209.3 − 8 × 22)(15.6)(355) = 184.415 kN net-yield resistance in the thinner beam flange, above 156.004 kN; the tension verdict is therefore robust to the unresolved station count. This envelope does not validate an arbitrary noncompliant bolt spacing. The intact-web shear-buckling applicability screen is satisfied using the Singapore η = 1.0. The upper-flange weld and complete connection resistance/stiffness classification remain outside the numerical scope.

[p3356] C115 Double fin plate beam connection

[p3357] 2.1 Reference data and material basis

[p3358] References used below: EC8 = first-generation SS EN 1993-1-8:2010, using the EN 1993-1-8:2005 + corrigenda text; EC1 = SS EN 1993-1-1:2010, using the EN 1993-1-1:2005 text; NA8 = Singapore NA to SS EN 1993-1-8:2010, NA.2.3/Table NA.1 (standard text reproduction); NA1 = Singapore NA to SS EN 1993-1-1, NA.2.4 and NA.2.15, with 2019 amendment; MAT = EN 10025-2:2004, Table 7; UB = British Steel, Universal beams, dimensions and properties; SCI = SCI P358, Section 5.5, generic design procedures only, pp. 115–124. No worked-example numerical solutions are used.

[p3359] Use elastic bolt/weld-group equilibrium, EC8 bearing and block tearing, EC1 section resistance, and SCI generic component procedures. S355 product strengths are f_y = 355 MPa for t ≤ 16 mm and 345 MPa for 16 < t ≤ 40 mm; f_u = 470 MPa (MAT Table 7; NA1 NA.2.4). Use γ_M0 = γ_M1 = 1.00 and γ_M2,net = 1.10 for member/net-section fracture (NA1 NA.2.15); use γ_M2,bolt/bearing/weld = 1.25 (NA8 Table NA.1). Bolt class 8.8 gives f_ub = 800 MPa and f_yb = 640 MPa (EC8 Table 3.1); M20 coarse-thread tensile area A_s = 245 mm² (ISO 898-1 nominal stress-area table). Normal hole d_0 = 22 mm is specified. For S355 welds β_w = 0.9 (EC8 Table 4.1). ULS actions are used throughout; N, mm and MPa are the calculation units.

[p3360] UB table: UB 610 × 229 × 113: h_b = 607.6, b_f = 228.2, t_w = 11.1, t_f = 17.3, r = 20.0 mm. The total 300 kN reaction is shared by two six-bolt assemblies: V = 300/2 = 150 kN per assembly. The upper plate end distance is 430 − 5(60) − 50 = 80 mm; use the smaller 50 mm end distance for bearing and block tearing. The lower 50 mm label is not altered. Minimum distances satisfy EC8 Table 3.3: end/edge ≥ 1.2d_0 = 26.4 mm and pitch 60 ≥ 2.2d_0 = 48.4 mm.

[p3361] 2.2 Eccentric bolt group shear

[p3362] Elastic equilibrium about the bolt centroid (EC8 2.5 and 3.12): M_g = Ve = 150(120)/1000 = 18.000 kNm; y = [-150.0, -90.0, -30.0, 30.0, 90.0, 150.0] mm and Σy² = 63000 mm². Each bolt has vertical force F_v = V/n = 150/6 = 25.000 kN and horizontal force F_h,i = M_g y_i/Σy². At the extreme bolt:

[p3363] F_h,max = 18.000(10⁶)(150)/63000/1000 = 42.857 kN; F_Ed,max = √(25.000² + 42.857²) = 49.616 kN.

[p3364] F_v,Rd = α_v f_ub A_s/γ_M2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (EC8 Table 3.4). L_j = 300 ≤ 15d = 300 mm, so no long-joint reduction (EC8 3.8). 49.616 < 94.080 kN: PASS.

[p3365] 2.3 Directional bearing in the connected components

[p3366] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Use independent vertical/horizontal resistances and the SCI Check 2 elliptical directional interaction √[(F_v/F_b,ver,Rd)² + (F_h/F_b,hor,Rd)²] ≤ 1. Conservatively combine the smallest directional coefficients anywhere in the group with both maximum bolt-force components.

[p3367] Vertical: k_1 = min[2.8(50)/22 − 1.7, 2.5] = 2.5; α_b = min[50/(3 × 22), 60/(3 × 22) − 0.25, 800/470, 1] = 0.65909.

[p3368] Horizontal: k_1 = min[2.8(50)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.11818; α_b = min[50/(3 × 22), 800/470, 1] = 0.75758. Terms involving a second bolt column do not apply. Thus:

[p3369] The table includes the conservative single-lap/single-row cap F_b,Rd ≤ 1.5f_u d t/γ_M2 (EC8 3.6.1(10)), giving 11.28t kN per bolt; each listed value is the smaller of its displayed directional expression and this cap. Both components PASS. Hardened washers under head and nut are required where EC8 3.6.1(10)–(11) applies.

[p3370] 2.4 Plate shear and block tearing

[p3371] SCI §5.5 Check 3 uses the 1.27 nominal-moment allowance for gross shear. Net shear and eccentric block tearing use EC8 3.10.2, Eq. 3.10 and the SCI Check 3 area definitions:

[p3372] A_v = ht = 430(12) = 5160 mm²; A_v,net = (h − nd_0)t = (430 − 6 × 22)(12) = 3576 mm².

[p3373] V_Rd,g = A_v f_y/(1.27√3 γ_M0) = 5160(355)/(1.27√3 × 1.0)/1000 = 832.748 kN.

[p3374] V_Rd,n = A_v,net f_u/(√3 γ_M2,net) = 3576(470)/(√3 × 1.10)/1000 = 882.149 kN.

[p3375] For the free-edge block: A_nt = (e_2 − d_0/2)t = (50 − 11)(12) = 468 mm²; A_nv = [e_end + (n − 1)p − (n − 0.5)d_0]t = [50 + 5(60) − 5.5(22)](12) = 2748 mm². The smaller end distance governs either shear direction.

[p3376] V_Rd,b = 0.5f_u A_nt/γ_M2,net + f_y A_nv/(√3 γ_M0) = [0.5(470)(468)/1.10 + 355(2748)/√3]/1000 = 663.210 kN.

[p3377] V_Ed = 150 < min(832.748, 882.149, 663.210) = 663.210 kN: PASS. As a supplementary in-plane check, W_el = th²/6 = 12(430)²/6 mm³; M_el,Rd = W_el f_y/γ_M0 = 131.279 kNm > Ve = 18.000 kNm. Low shear applies since V_Ed < 0.5htf_y/√3 (EC1 6.2.8); no bending-strength reduction is needed.

[p3378] 2.5 Long plate and secondary web checks

[p3379] The plate is long: t/z = 12/120 = 0.100 < 0.15 (SCI §5.2). Its in-plane resistance is satisfactory: h = 430 > 2.73z = 327.6 mm, and 18.000 < 131.279 kNm (SCI Check 3). For the SCI restrained-supported-beam LTB model, generalize its S275 slenderness denominator π√(E/f_y) to S355: λ̄_LT = [2.8/(π√(210000/355))]√[120(430)/(1.5 × 12²)] = 0.5664. With curve d, α_LT = 0.76 (SCI Table 5.2/EC1 Table 6.4), Φ = 0.5[1 + 0.76(λ̄_LT − 0.2) + λ̄_LT²] = 0.7996, χ_LT = 1/[Φ + √(Φ² − λ̄_LT²)] = 0.7331.

[p3380] V_Rd,LT = min[χ_LT W_el f_y/(0.6z γ_M1), W_el f_y/(z γ_M0)] = min[1336.675, 1093.992] = 1093.992 kN > 150 kN. This numerical PASS is CONDITIONAL: only the primary beam is explicitly laterally restrained. The supported secondary beam restraint required by SCI §5.2 and Check 3 has not been established; primary restraint alone does not demonstrate it.

[p3381] For the local secondary web, conservatively apply the entire 300 kN to one SCI Check 4(iii), p.123 web mechanism, rather than assume additional load sharing between web mechanisms. The bolt span l = 5(60) = 300 mm; z = 120 mm; web edge e_2,b = 50 mm. V_BC,Ed = V l/h_b = 300(300)/607.6 = 148.124 kN; V_pl,BC,Rd = t_w l f_y/√3 = 11.1(300)(355)/√3/1000 = 682.515 kN. Since 148.124 < 0.5(682.515), use M_c,BC,Rd = t_w l²f_y/(6γ_M0) = 59.108 kNm. V_pl,AB,Rd = t_w e_2,b f_y/(√3γ_M0) = 113.752 kN.

[p3382] V z = 300(0.120) = 36.000 kNm < M_c,BC,Rd + V_pl,AB,Rd l = 59.108 + 113.752(0.300) = 93.233 kNm: local web shear/bending interaction PASS. This is a local mechanism check; it does not verify overall secondary-member lateral stability.

[p3383] 2.6 Supporting C shaped weld verification

[p3384] Each of two equal groups carries V_w = 300/2 = 150.000 kN; M_w = V_w e_w = 150.000(175)/1000 = 26.250 kNm. The independently supplied e_w is retained. Use the credited line segments x = 0, 0 ≤ y ≤ 543, and 0 ≤ x ≤ 64.1 at y = 0,543; no removed corner length is restored. The supplied lengths are already effective.

[p3385] Elastic line-group properties (EC8 4.9 and 2.5, integration of the supplied geometry): L_w = d − 2n + 2(b − n) = 543 − 2(0) + 2(64.1 − 0) = 671.200 mm; x̄ = (b² − n²)/L_w = (64.1² − 0²)/671.200 = 6.1216 mm; ȳ = d/2 = 271.5 mm.

[p3386] I_x,line = (d − 2n)³/12 + 2(b − n)(d/2)² = 22791827.700 mm³. I_y,line = (d − 2n)x̄² + (2/3)[(b − x̄)³ − (n − x̄)³] = 150430.705 mm³. J_line = I_x,line + I_y,line = 22942258.405 mm³.

[p3387] At a point (x,y), q_x = −M_w(y − ȳ)/J_line and q_y = V_w/L_w + M_w(x − x̄)/J_line. The largest resultant lies at a return tip (x,y) = (64.1,0) or its symmetric counterpart for reversed moment. Substitution gives q_x = 310.644 N/mm, q_y = 289.818 N/mm and q_max = √(q_x² + q_y²) = 424.846 N/mm. The convex quadratic resultant attains its maximum at a segment endpoint; all endpoints were compared.

[p3388] Use the orientation-independent simplified method (EC8 4.5.3.3, Eqs.4.2–4.4): f_vw,d = f_u/(√3 β_w γ_M2) = 470/(√3 × 0.9 × 1.25) = 241.204 MPa. q_Rd = af_vw,d = 3.5(241.204) = 844.214 N/mm. 424.846 < 844.214 N/mm, or q_max/a = 121.385 < 241.204 MPa: PASS (utilization 0.503). Effective throat 3.5 ≥ 3 mm and each credited segment length exceeds max(30,6a) mm (EC8 4.5.1–4.5.2).

[p3389] 2.7 Verification conclusion

[p3390] Bolt shear, directional bearing, plate shear/block tearing, local secondary-web shear/bending, and the specified C-shaped weld groups PASS. The calculated long-plate resistance also exceeds demand, but its supported-secondary-beam restraint condition is unresolved; the given primary-beam restraint is insufficient evidence. Therefore unconditional verification of the long-plate detail cannot be issued from the supplied information. Overall member design and joint stiffness classification remain outside scope.

[p3391] C116 Equal depth moment joint components

[p3392] 2.1 Reference data and material basis

[p3393] References used below: EC8 = first-generation SS EN 1993-1-8:2010, using the EN 1993-1-8:2005 + corrigenda text; EC1 = SS EN 1993-1-1:2010, using the EN 1993-1-1:2005 text; NA8 = Singapore NA to SS EN 1993-1-8:2010, NA.2.3/Table NA.1 (standard text reproduction); NA1 = Singapore NA to SS EN 1993-1-1, NA.2.4 and NA.2.15, with 2019 amendment; MAT = EN 10025-2:2004, Table 7; UB = British Steel, Universal beams, dimensions and properties; SCI = SCI P358, Section 5.5, generic design procedures only, pp. 115–124. No worked-example numerical solutions are used.

[p3394] Use elastic bolt/weld-group equilibrium, EC8 bearing and block tearing, EC1 section resistance, and SCI generic component procedures. S355 product strengths are f_y = 355 MPa for t ≤ 16 mm and 345 MPa for 16 < t ≤ 40 mm; f_u = 470 MPa (MAT Table 7; NA1 NA.2.4). Use γ_M0 = γ_M1 = 1.00 and γ_M2,net = 1.10 for member/net-section fracture (NA1 NA.2.15); use γ_M2,bolt/bearing/weld = 1.25 (NA8 Table NA.1). Bolt class 8.8 gives f_ub = 800 MPa and f_yb = 640 MPa (EC8 Table 3.1); M20 coarse-thread tensile area A_s = 245 mm² (ISO 898-1 nominal stress-area table). Normal hole d_0 = 22 mm is specified. For S355 welds β_w = 0.9 (EC8 Table 4.1). ULS actions are used throughout; N, mm and MPa are the calculation units.

[p3395] UB table: UB 610 × 229 × 125: h_b = 612.2, b_f = 229.0, t_w = 11.9, t_f = 19.6, r = 20.0 mm. Assess one side carrying V = 400 kN. The fin plate and bolts carry this full shear; the flange couple carries the end moment. The two supporting weld groups together carry 400 kN. Minimum distances satisfy EC8 Table 3.3: end/edge ≥ 1.2d_0 = 26.4 mm and pitch 60 ≥ 2.2d_0 = 48.4 mm.

[p3396] 2.2 Eccentric bolt group shear

[p3397] Elastic equilibrium about the bolt centroid (EC8 2.5 and 3.12): M_g = Ve = 400(80)/1000 = 32.000 kNm; y = [-180.0, -120.0, -60.0, 0.0, 60.0, 120.0, 180.0] mm and Σy² = 100800 mm². Each bolt has vertical force F_v = V/n = 400/7 = 57.143 kN and horizontal force F_h,i = M_g y_i/Σy². At the extreme bolt:

[p3398] F_h,max = 32.000(10⁶)(180)/100800/1000 = 57.143 kN; F_Ed,max = √(57.143² + 57.143²) = 80.812 kN.

[p3399] F_v,Rd = α_v f_ub A_s/γ_M2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (EC8 Table 3.4). The vertical force-transfer length L_j = 360 > 15d = 300 mm gives β_Lf = 1 − (360 − 300)/(200 × 20) = 0.985 (EC8 3.8, Eq. 3.5). Conservatively apply this to the resultant: reduced resistance = 0.985(94.080) = 92.669 kN. 80.812 < 92.669 kN: PASS.

[p3400] 2.3 Directional bearing in the connected components

[p3401] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Use independent vertical/horizontal resistances and the SCI Check 2 elliptical directional interaction √[(F_v/F_b,ver,Rd)² + (F_h/F_b,hor,Rd)²] ≤ 1. Conservatively combine the smallest directional coefficients anywhere in the group with both maximum bolt-force components.

[p3402] Vertical: k_1 = min[2.8(60)/22 − 1.7, 2.5] = 2.5; α_b = min[70/(3 × 22), 60/(3 × 22) − 0.25, 800/470, 1] = 0.65909.

[p3403] Horizontal: k_1 = min[2.8(70)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.11818; α_b = min[60/(3 × 22), 800/470, 1] = 0.90909. Terms involving a second bolt column do not apply. Thus:

[p3404] The table includes the conservative single-lap/single-row cap F_b,Rd ≤ 1.5f_u d t/γ_M2 (EC8 3.6.1(10)), giving 11.28t kN per bolt; each listed value is the smaller of its displayed directional expression and this cap. Both components PASS. Hardened washers under head and nut are required where EC8 3.6.1(10)–(11) applies.

[p3405] 2.4 Plate shear and block tearing

[p3406] SCI §5.5 Check 3 uses the 1.27 nominal-moment allowance for gross shear. Net shear and eccentric block tearing use EC8 3.10.2, Eq. 3.10 and the SCI Check 3 area definitions:

[p3407] A_v = ht = 500(15) = 7500 mm²; A_v,net = (h − nd_0)t = (500 − 7 × 22)(15) = 5190 mm².

[p3408] V_Rd,g = A_v f_y/(1.27√3 γ_M0) = 7500(355)/(1.27√3 × 1.0)/1000 = 1210.390 kN.

[p3409] V_Rd,n = A_v,net f_u/(√3 γ_M2,net) = 5190(470)/(√3 × 1.10)/1000 = 1280.300 kN.

[p3410] For the free-edge block: A_nt = (e_2 − d_0/2)t = (60 − 11)(15) = 735 mm²; A_nv = [e_end + (n − 1)p − (n − 0.5)d_0]t = [70 + 6(60) − 6.5(22)](15) = 4305 mm². The smaller end distance governs either shear direction.

[p3411] V_Rd,b = 0.5f_u A_nt/γ_M2,net + f_y A_nv/(√3 γ_M0) = [0.5(470)(735)/1.10 + 355(4305)/√3]/1000 = 1039.373 kN.

[p3412] V_Ed = 400 < min(1210.390, 1280.300, 1039.373) = 1039.373 kN: PASS. As a supplementary in-plane check, W_el = th²/6 = 15(500)²/6 mm³; M_el,Rd = W_el f_y/γ_M0 = 221.875 kNm > Ve = 32.000 kNm. Low shear applies since V_Ed < 0.5htf_y/√3 (EC1 6.2.8); no bending-strength reduction is needed.

[p3413] 2.5 Secondary web shear

[p3414] Use a conservative rectangular web area excluding flanges and root-fillets (EC1 6.2.6; SCI Check 4). h_w = 612.2 − 2(19.6) = 573.0 mm. A_v = h_w t_w = 573.0(11.9) = 6818.7 mm²; A_v,net = (h_w − 7d_0)t_w = (573.0 − 7(22))(11.9) = 4986.1 mm².

[p3415] V_pl,Rd = A_v f_y/(√3γ_M0) = 6818.7(355)/√3/1000 = 1397.556 kN; V_net,Rd = A_v,net f_u/(√3γ_M2,net) = 4986.1(470)/(√3 × 1.10)/1000 = 1230.001 kN. V_Ed = 400 < min(1397.556, 1230.001) kN: PASS.

[p3416] ε = √(235/355) = 0.8136. h_w/t_w = 48.151 < 72ε/1.2 = 48.817; no shear-buckling reduction is needed even with η = 1.2 (EC1 6.2.6(6); EN 1993-1-5, 5.1(2), recommended η).

[p3417] 2.6 Flange force and partial penetration weld

[p3418] The prescribed flange-only moment model gives flange-centroid lever arm z_f = h_b − t_f = 612.2 − 19.6 = 592.6 mm and F_f,Ed = M/z_f = 400(10⁶)/592.6/1000 = 674.992 kN (equilibrium; EC8 2.5). Flange gross resistance = b_f t_f f_y/γ_M0 = 229(19.6)(345)/1000 = 1548.498 kN > 674.992 kN.

[p3419] EC8 4.7.2 and 4.5.2(3) assess the partial-penetration butt weld using the deep-penetration fillet model. The given effective throat is a = 12 mm, L = b_f = 229 mm, so A_w = 2748.0 mm² and q = F_f,Ed/A_w = 245.630 MPa. Adopt the conventional equivalent 45° fillet-throat representation of the transverse flange force: σ_⊥ = τ_⊥ = q/√2 = 173.687 MPa, τ_∥ = 0. This is an explicit equivalent-weld model, not a physical throat angle inferred from the ≥60° groove angle.

[p3420] EC8 4.5.3.2, Eq.4.1: √[σ_⊥² + 3(τ_⊥² + τ_∥²)] = √2q = 347.373 MPa < f_u/(β_w γ_M2) = 470/(0.9 × 1.25) = 417.778 MPa; σ_⊥ = 173.687 MPa < 0.9f_u/γ_M2 = 338.400 MPa. PASS within this specified effective-throat model. A conservative all-normal throat check also passes: q < 338.400 MPa. The effective penetration must be consistently achievable (EC8 4.5.2(3)); matching-consumable full-penetration upper weld is treated under EC8 4.7.1, outside this selected lower-weld calculation.

[p3421] 2.7 Supporting C shaped weld verification

[p3422] Each of two equal groups carries V_w = 400/2 = 200.000 kN; M_w = V_w e_w = 200.000(162.62)/1000 = 32.524 kNm. The independently supplied e_w is retained. Use the credited line segments x = 0, 15 ≤ y ≤ 558, and 15 ≤ x ≤ 88.55 at y = 0,573; no removed corner length is restored. The supplied lengths are already effective.

[p3423] Elastic line-group properties (EC8 4.9 and 2.5, integration of the supplied geometry): L_w = d − 2n + 2(b − n) = 573 − 2(15) + 2(88.55 − 15) = 690.100 mm; x̄ = (b² − n²)/L_w = (88.55² − 15²)/690.100 = 11.0362 mm; ȳ = d/2 = 286.5 mm.

[p3424] I_x,line = (d − 2n)³/12 + 2(b − n)(d/2)² = 25416216.225 mm³. I_y,line = (d − 2n)x̄² + (2/3)[(b − x̄)³ − (n − x̄)³] = 376583.357 mm³. J_line = I_x,line + I_y,line = 25792799.582 mm³.

[p3425] At a point (x,y), q_x = −M_w(y − ȳ)/J_line and q_y = V_w/L_w + M_w(x − x̄)/J_line. The largest resultant lies at a return tip (x,y) = (88.55,0) or its symmetric counterpart for reversed moment. Substitution gives q_x = 361.268 N/mm, q_y = 387.556 N/mm and q_max = √(q_x² + q_y²) = 529.825 N/mm. The convex quadratic resultant attains its maximum at a segment endpoint; all endpoints were compared.

[p3426] Use the orientation-independent simplified method (EC8 4.5.3.3, Eqs.4.2–4.4): f_vw,d = f_u/(√3 β_w γ_M2) = 470/(√3 × 0.9 × 1.25) = 241.204 MPa. q_Rd = af_vw,d = 4.2(241.204) = 1013.057 N/mm. 529.825 < 1013.057 N/mm, or q_max/a = 126.149 < 241.204 MPa: PASS (utilization 0.523). Effective throat 4.2 ≥ 3 mm and each credited segment length exceeds max(30,6a) mm (EC8 4.5.1–4.5.2).

[p3427] 2.8 Verification conclusion

[p3428] All numerically assessed bolt, bearing, fin-plate, local secondary-web, selected lower-flange weld and supporting C-shaped weld checks PASS under the stated models. The verdict covers these components only; it is not an overall joint resistance/stiffness classification or overall member verification.

[p3429] C117 Unequal depth moment joint with connecting plate

[p3430] 2.1 Reference data and material basis

[p3431] References used below: EC8 = first-generation SS EN 1993-1-8:2010, using the EN 1993-1-8:2005 + corrigenda text; EC1 = SS EN 1993-1-1:2010, using the EN 1993-1-1:2005 text; NA8 = Singapore NA to SS EN 1993-1-8:2010, NA.2.3/Table NA.1 (standard text reproduction); NA1 = Singapore NA to SS EN 1993-1-1, NA.2.4 and NA.2.15, with 2019 amendment; MAT = EN 10025-2:2004, Table 7; UB = British Steel, Universal beams, dimensions and properties; SCI = SCI P358, Section 5.5, generic design procedures only, pp. 115–124. No worked-example numerical solutions are used.

[p3432] Use elastic bolt/weld-group equilibrium, EC8 bearing and block tearing, EC1 section resistance, and SCI generic component procedures. S355 product strengths are f_y = 355 MPa for t ≤ 16 mm and 345 MPa for 16 < t ≤ 40 mm; f_u = 470 MPa (MAT Table 7; NA1 NA.2.4). Use γ_M0 = γ_M1 = 1.00 and γ_M2,net = 1.10 for member/net-section fracture (NA1 NA.2.15); use γ_M2,bolt/bearing/weld = 1.25 (NA8 Table NA.1). Bolt class 8.8 gives f_ub = 800 MPa and f_yb = 640 MPa (EC8 Table 3.1); M20 coarse-thread tensile area A_s = 245 mm² (ISO 898-1 nominal stress-area table). Normal hole d_0 = 22 mm is specified. For S355 welds β_w = 0.9 (EC8 Table 4.1). ULS actions are used throughout; N, mm and MPa are the calculation units.

[p3433] UB table: UB 356 × 171 × 67: h_b = 363.4, b_f = 173.2, t_w = 9.1, t_f = 15.7, r = 12.7 mm; primary UB 533 × 210 × 92: h_b = 533.1, b_f = 209.3, t_w = 10.1, t_f = 15.6, r = 12.7 mm. Assess one side carrying V = 100 kN. The fin plate and bolts carry this full shear; the flange couple carries the end moment. The two supporting weld groups together carry 100 kN. Minimum distances satisfy EC8 Table 3.3: end/edge ≥ 1.2d_0 = 26.4 mm and pitch 60 ≥ 2.2d_0 = 48.4 mm.

[p3434] 2.2 Eccentric bolt group shear

[p3435] Elastic equilibrium about the bolt centroid (EC8 2.5 and 3.12): M_g = Ve = 100(65)/1000 = 6.500 kNm; y = [-60.0, 0.0, 60.0] mm and Σy² = 7200 mm². Each bolt has vertical force F_v = V/n = 100/3 = 33.333 kN and horizontal force F_h,i = M_g y_i/Σy². At the extreme bolt:

[p3436] F_h,max = 6.500(10⁶)(60)/7200/1000 = 54.167 kN; F_Ed,max = √(33.333² + 54.167²) = 63.601 kN.

[p3437] F_v,Rd = α_v f_ub A_s/γ_M2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (EC8 Table 3.4). L_j = 120 ≤ 15d = 300 mm, so no long-joint reduction (EC8 3.8). 63.601 < 94.080 kN: PASS.

[p3438] 2.3 Directional bearing in the connected components

[p3439] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Use independent vertical/horizontal resistances and the SCI Check 2 elliptical directional interaction √[(F_v/F_b,ver,Rd)² + (F_h/F_b,hor,Rd)²] ≤ 1. Conservatively combine the smallest directional coefficients anywhere in the group with both maximum bolt-force components.

[p3440] Vertical: k_1 = min[2.8(50)/22 − 1.7, 2.5] = 2.5; α_b = min[50/(3 × 22), 60/(3 × 22) − 0.25, 800/470, 1] = 0.65909.

[p3441] Horizontal: k_1 = min[2.8(50)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.11818; α_b = min[50/(3 × 22), 800/470, 1] = 0.75758. Terms involving a second bolt column do not apply. Thus:

[p3442] The table includes the conservative single-lap/single-row cap F_b,Rd ≤ 1.5f_u d t/γ_M2 (EC8 3.6.1(10)), giving 11.28t kN per bolt; each listed value is the smaller of its displayed directional expression and this cap. Both components PASS. Hardened washers under head and nut are required where EC8 3.6.1(10)–(11) applies.

[p3443] 2.4 Plate shear and block tearing

[p3444] SCI §5.5 Check 3 uses the 1.27 nominal-moment allowance for gross shear. Net shear and eccentric block tearing use EC8 3.10.2, Eq. 3.10 and the SCI Check 3 area definitions:

[p3445] A_v = ht = 220(12) = 2640 mm²; A_v,net = (h − nd_0)t = (220 − 3 × 22)(12) = 1848 mm².

[p3446] V_Rd,g = A_v f_y/(1.27√3 γ_M0) = 2640(355)/(1.27√3 × 1.0)/1000 = 426.057 kN.

[p3447] V_Rd,n = A_v,net f_u/(√3 γ_M2,net) = 1848(470)/(√3 × 1.10)/1000 = 455.876 kN.

[p3448] For the free-edge block: A_nt = (e_2 − d_0/2)t = (50 − 11)(12) = 468 mm²; A_nv = [e_end + (n − 1)p − (n − 0.5)d_0]t = [50 + 2(60) − 2.5(22)](12) = 1380 mm². The smaller end distance governs either shear direction.

[p3449] V_Rd,b = 0.5f_u A_nt/γ_M2,net + f_y A_nv/(√3 γ_M0) = [0.5(470)(468)/1.10 + 355(1380)/√3]/1000 = 382.826 kN.

[p3450] V_Ed = 100 < min(426.057, 455.876, 382.826) = 382.826 kN: PASS. As a supplementary in-plane check, W_el = th²/6 = 12(220)²/6 mm³; M_el,Rd = W_el f_y/γ_M0 = 34.364 kNm > Ve = 6.500 kNm. Low shear applies since V_Ed < 0.5htf_y/√3 (EC1 6.2.8); no bending-strength reduction is needed.

[p3451] 2.5 Secondary web shear

[p3452] Use a conservative rectangular web area excluding flanges and root-fillets (EC1 6.2.6; SCI Check 4). h_w = 363.4 − 2(15.7) − 2(25) = 282.0 mm. Both 25 mm access cutouts are deducted; the bolt holes are additionally deducted below as a conservative envelope, whether or not they intersect the same section. A_v = h_w t_w = 282.0(9.1) = 2566.2 mm²; A_v,net = (h_w − 3d_0)t_w = (282.0 − 3(22))(9.1) = 1965.6 mm².

[p3453] V_pl,Rd = A_v f_y/(√3γ_M0) = 2566.2(355)/√3/1000 = 525.967 kN; V_net,Rd = A_v,net f_u/(√3γ_M2,net) = 1965.6(470)/(√3 × 1.10)/1000 = 484.886 kN. V_Ed = 100 < min(525.967, 484.886) kN: PASS.

[p3454] ε = √(235/355) = 0.8136. h_w/t_w = 30.989 < 72ε/1.2 = 48.817; no shear-buckling reduction is needed even with η = 1.2 (EC1 6.2.6(6); EN 1993-1-5, 5.1(2), recommended η).

[p3455] 2.6 Flange force and partial penetration weld

[p3456] The prescribed flange-only moment model gives flange-centroid lever arm z_f = h_b − t_f = 363.4 − 15.7 = 347.7 mm and F_f,Ed = M/z_f = 100(10⁶)/347.7/1000 = 287.604 kN (equilibrium; EC8 2.5). Flange gross resistance = b_f t_f f_y/γ_M0 = 173.2(15.7)(355)/1000 = 965.330 kN > 287.604 kN.

[p3457] EC8 4.7.2 and 4.5.2(3) assess the partial-penetration butt weld using the deep-penetration fillet model. The given effective throat is a = 12 mm, L = b_f = 173.2 mm, so A_w = 2078.4 mm² and q = F_f,Ed/A_w = 138.378 MPa. Adopt the conventional equivalent 45° fillet-throat representation of the transverse flange force: σ_⊥ = τ_⊥ = q/√2 = 97.848 MPa, τ_∥ = 0. This is an explicit equivalent-weld model, not a physical throat angle inferred from the ≥60° groove angle.

[p3458] EC8 4.5.3.2, Eq.4.1: √[σ_⊥² + 3(τ_⊥² + τ_∥²)] = √2q = 195.696 MPa < f_u/(β_w γ_M2) = 470/(0.9 × 1.25) = 417.778 MPa; σ_⊥ = 97.848 MPa < 0.9f_u/γ_M2 = 338.400 MPa. PASS within this specified effective-throat model. A conservative all-normal throat check also passes: q < 338.400 MPa. The effective penetration must be consistently achievable (EC8 4.5.2(3)); matching-consumable full-penetration upper weld is treated under EC8 4.7.1, outside this selected lower-weld calculation.

[p3459] Fixed bottom connecting plate local classification: because the plate includes the supported central web/fillet region, its compression outstand is c = (b_f − t_w − 2r)/2 = (173.2 − 9.1 − 2(12.7))/2 = 69.35 mm. c/t = 69.35/15.7 = 4.417 < 9ε = 7.323: Class 1 outstand (EC1 Table 5.2, outstand compression parts). Its gross local axial resistance, if the full flange width is effective, is 173.2(15.7)(355)/1000 = 965.330 kN > 287.604 kN. This establishes local classification only; the connecting plate unsupported length, global buckling and its other attachments are not supplied and are not verified.

[p3460] 2.7 Supporting C shaped weld verification

[p3461] Each of two equal groups carries V_w = 100/2 = 50.000 kN; M_w = V_w e_w = 50.000(142.76)/1000 = 7.138 kNm. The independently supplied e_w is retained. Use the credited line segments x = 0, 15 ≤ y ≤ 317, and 15 ≤ x ≤ 74.6 at y = 0,332; no removed corner length is restored. The supplied lengths are already effective.

[p3462] Elastic line-group properties (EC8 4.9 and 2.5, integration of the supplied geometry): L_w = d − 2n + 2(b − n) = 332 − 2(15) + 2(74.6 − 15) = 421.200 mm; x̄ = (b² − n²)/L_w = (74.6² − 15²)/421.200 = 12.6784 mm; ȳ = d/2 = 166.0 mm.

[p3463] I_x,line = (d − 2n)³/12 + 2(b − n)(d/2)² = 5579975.867 mm³. I_y,line = (d − 2n)x̄² + (2/3)[(b − x̄)³ − (n − x̄)³] = 206819.046 mm³. J_line = I_x,line + I_y,line = 5786794.912 mm³.

[p3464] At a point (x,y), q_x = −M_w(y − ȳ)/J_line and q_y = V_w/L_w + M_w(x − x̄)/J_line. The largest resultant lies at a return tip (x,y) = (74.6,0) or its symmetric counterpart for reversed moment. Substitution gives q_x = 204.761 N/mm, q_y = 195.089 N/mm and q_max = √(q_x² + q_y²) = 282.819 N/mm. The convex quadratic resultant attains its maximum at a segment endpoint; all endpoints were compared.

[p3465] Use the orientation-independent simplified method (EC8 4.5.3.3, Eqs.4.2–4.4): f_vw,d = f_u/(√3 β_w γ_M2) = 470/(√3 × 0.9 × 1.25) = 241.204 MPa. q_Rd = af_vw,d = 3.5(241.204) = 844.214 N/mm. 282.819 < 844.214 N/mm, or q_max/a = 80.805 < 241.204 MPa: PASS (utilization 0.335). Effective throat 3.5 ≥ 3 mm and each credited segment length exceeds max(30,6a) mm (EC8 4.5.1–4.5.2).

[p3466] 2.8 Verification conclusion

[p3467] All numerically assessed bolt, bearing, fin-plate, local secondary-web, selected lower-flange weld and supporting C-shaped weld checks PASS under the stated models. The bottom connecting plate has a Class 1 local compression outstand; this does not establish its global buckling or complete attachment resistance. The verdict covers these components only; it is not an overall joint resistance/stiffness classification or overall member verification.

[p3468] C118 Fixed truss joint welds and chord stiffeners

[p3469] 2.1 Reference data and material basis

[p3470] Use the first-generation SS EN 1993-1-1, SS EN 1993-1-5 and SS EN 1993-1-8 with the Singapore National Annexes. Treat the supplied forces as design actions. The adopted nominal section dimensions are from the British Steel Sections: Universal beams, dimensions and properties table, rows UB 457 × 152 × 60 and UB 762 × 267 × 147:

[p3471] All dimensions are mm. These are the dimensions of this cited section table; root radii from a different manufacturer's table are not mixed into the calculation. For the chord use (h_w=h-2t_f=754-35=719) mm, the clear distance between flange faces, rather than the smaller flat depth between root fillets (SS EN 1993-1-5 Fig. 5.1).

[p3472] S355 strengths are (f_y=355) for the 10 mm stiffeners, 12.8 mm chord web and 13.3 mm diagonal flanges, (f_yf=345) for the 17.5 mm chord flanges, and (f_u=470) N/mm² (EN 10025-2:2004 Table 7; Singapore NA to SS EN 1993-1-1 NA.2.4). Take (E=210000) N/mm² (SS EN 1993-1-1 §3.2.6), (γ_M0=γ_M1=1.0) (Singapore NA NA.2.15) and weld (γ_M2=1.25) (Singapore NA to SS EN 1993-1-8 NA.2.3/Table NA.1). For S355 matching welds, (β_w=0.9) (Table 4.1).

[p3473] The directional weld limits are (f_u/(β_wγ_M2)=470/(0.9×1.25)=417.78) N/mm² and (0.9f_u/γ_M2=338.40) N/mm² (§4.5.3.2 Eq. 4.1). The simplified shear strength is (f_vw,d=470/[√3(0.9)(1.25)]=241.20) N/mm² (§4.5.3.3 Eq. 4.4).

[p3474] 2.2 Diagonal flange and web welds

[p3475] Each diagonal flange is assigned (N_f,Ed=800/2=400) kN, as prescribed. The gross outer length is 152.9 mm and the inner clear width is (152.9-8.1-2(12.7)=119.4) mm.

[p3476] The 60° diagonal produces 60°/120° fusion-face arrangements at the diagonal-to-chord fillets. For a 10 mm equal-leg weld, triangle geometry gives (a=10cos(θ/2)), hence (a₆₀=8.660) mm and (a₁₂₀=5.000) mm; using 7.07 mm for both would assume a 90° joint. Both face angles are within §4.3.2.1. The throat definition is §4.5.2. Unless full throat to the very ends is demonstrated, deduct (2a) per weld line (§4.5.1).

[p3477] The prompt does not identify which flange face carries the full-width weld, so both assignments are checked. Adopt a simplified equilibrium distribution in which each line's force is proportional to its effective throat area (§4.9(1)–(2)), giving common resultant throat traction (s=N_f,Ed/A_w).

[p3478] The areas are derived as A_w=a_oL_eff,o+a_iL_eff,i: 8.660(135.579)+5(109.4)=1721.15 mm² and 5(142.9)+8.660(102.079)=1598.53 mm². There is no weld-axis-parallel force for these transverse flange welds. Resolution onto the two throat planes gives ((σ_perp,τ_perp)=(scos30°,ssin30°)) or ((scos60°,ssin60°)). The worse equivalent stress, conservatively applied with the smaller total area, is

[p3479] √(σ_⊥²+3τ_⊥²) ≤√(cos²60°+3sin²60°)(250.23) =395.65<417.78 N/mm².

[p3480] σ_⊥,max≤250.23cos30°=216.70<338.40 N/mm².

[p3481] Both directional inequalities satisfy SS EN 1993-1-8 §4.5.3.2 Eq. 4.1. All credited lines exceed (max(30,6a)) mm. The specified flange welds pass under the stated force-sharing model, governing utilization 0.947.

[p3482] The separate web-weld assessment uses the complete 800 kN diagonal force. Conservatively deducting (2a=14) mm at each end-pair of each stated segment gives

[p3483] L_eff=2[(230-14)+(440-14)]=1284 mm

[p3484] f_w,Ed=(800000)/(7(1284))=89.01<241.20 N/mm²

[p3485] F_w,Rd=7(1284)(241.20)=2167.94 kN>800

[p3486] (§4.5.1; §4.5.3.3 Eqs. 4.2–4.4). The separate web welds pass, utilization 0.369. Their resistance is not added to that of the flange welds. The 440 mm segment is below (150a=1050) mm (§4.11). The specified diagonal-to-diagonal full-penetration butt welds at 30° and 150° are retained; §4.7.1 requires matching-strength weld metal, but their numerical resistance is outside the supplied scope.

[p3487] 2.3 Unstiffened chord web under transverse loading

[p3488] The vertical member force is (1600sin60°=1385.64) kN. The specified local design action is half of this:

[p3489] F_Ed=(1)/(2)(1600sin60°)=692.82 kN.

[p3490] Use the interior-flange transverse-load model of SS EN 1993-1-5 §6, Fig. 6.1(a). For the stated long panel, take the conservative long-panel limit (k_F=6), neglecting its nonnegative (2(h_w/a)²) addition. Adopt (s_s=0) as a conservative lower bound without inventing a vertical-member flange footprint; §6.3 also requires zero stiff-bearing length for an inclined bearing surface. Ignore beneficial stiffener contribution in this unstiffened check.

[p3491] m₁=(f_yfb_f)/(f_ywt_w) =(345(265.2))/(355(12.8))=20.135

[p3492] m₂=0.02(719/17.5)²=33.761

[p3493] ℓ_y=s_s+2t_f[1+√(m₁+m₂)] =0+2(17.5)[1+√(20.135+33.761)]=291.95 mm

[p3494] (§6.5 Eqs. 6.8–6.10; the stated long-panel model avoids a shorter adjacent-stiffener cap).

[p3495] F_cr=0.9k_FE t_w³/h_w =0.9(6)(210000)(12.8)³/719=3307.61 kN

[p3496] λ̄_F=√(ℓ_y t_w f_yw/F_cr) =√(291.948(12.8)(355)/3307608)=0.6333>0.5

[p3497] χ_F=0.5/0.6333=0.7895.

[p3498] Thus the chosen nonzero (m_2) branch is consistent (Eqs. 6.3–6.5 and 6.9). The resistance is

[p3499] F_Rd=(χ_Fℓ_y t_w f_yw)/(γ_M1) =(0.7895(291.948)(12.8)(355))/(1.0)=1047.37 kN >692.82 kN

[p3500] (§6.2 Eqs. 6.1–6.2; §6.6 Eq. 6.14). The unstiffened patch-loading check passes, utilization 0.662.

[p3501] 2.4 Local chord web compression

[p3502] As a supplementary local component assessment use the supporting-web transverse-compression model in SS EN 1993-1-8 §6.2.6.2, Eq. 6.9. The prompt removes separately applied longitudinal compression, so (k_wc=1) under §6.2.6.2(2). The following figures use (omega=1), i.e. no additional independently imposed web-panel shear interaction; they do not verify a global chord shear panel.

[p3503] For a rolled supporting section, Eq. 6.10 contains the dispersion contribution (5(t_f+r)=5(17.5+20)=187.5) mm. Omitting the nonnegative loaded-flange and load-weld footprint terms gives a conservative effective-width bound (B_0=187.5) mm. The unbuckled compression resistance is

[p3504] F_y,Rd=B₀t_w f_y/γ_M0=187.5(12.8)(355)=852.00 kN.

[p3505] For the local web buckling cap in §6.2.6.2, Eqs. 6.13–6.14,

[p3506] λ̄_p=0.932√((B₀h_wf_y)/(Et_w²)) =0.932√((187.5(719)(355))/(210000(12.8)²))=1.0992

[p3507] ρ=(λ̄_p-0.2)/λ̄_p²=0.74422

[p3508] F_c,wc,Rd=min(852.00,0.74422(852.00))=634.08 kN.

[p3509] Each diagonal flange introduces transverse force ((800/2)sin60°=346.41) kN, below even this lower-bound resistance: the diagonal flange load positions pass this supplementary local-compression assessment.

[p3510] At the specified half-vertical force, (692.82>634.08) kN. A sufficient effective width would be (B≥217.00) mm (substitution into the same equations gives 692.82 kN). The vertical member's flange thickness and its attachment-weld/actual stiff-bearing footprint are not supplied, so its actual width in Eq. 6.10 cannot be established. Bare-web compression at that vertical-member position is not fully determined by the data; the failed lower-bound comparison is not proof that the actual unstiffened detail fails. The fixed stiffeners are therefore assessed directly below.

[p3511] 2.5 Fixed stiffener resistance

[p3512] Check each specified symmetric pair of 100 × 10 mm full-height plates against the conservative peak local compression (N_Ed=692.82) kN. Their prescribed pin-ended effective length is (L_cr=719) mm. SS EN 1993-1-5 §9.4(2) requires buckling curve c and an end-section check where a cutout is present. Use the effective cruciform stiffener section permitted by §9.1(2) and the generic method in SCI P398 §2.5 Step 6B, pp. 32–33.

[p3513] ε=√(235/355)=0.81362

[p3514] 15ε t_w=15(0.81362)(12.8)=156.21 mm

[p3515] of web on each longitudinal side is credited within the stated long panel. The outstand ratio (100/10=10<14ε=11.39) meets the Class 3/torsional-buckling limit (SCI P398 Step 6B; SS EN 1993-1-1 Table 5.2).

[p3516] A_eff=2(100)(10)+[10+30ε(12.8)](12.8)=6127.09 mm²

[p3517] I_s≥(10[2(100)+12.8]³)/(12)=8.0303×10⁶ mm⁴

[p3518] i_s=√(I_s/A_eff)=36.203 mm.

[p3519] The small additional second moment of the web outside this transverse strip is omitted. Using SS EN 1993-1-1 §6.3.1, Eqs. 6.46–6.50 and curve c, (alpha=0.49) (Table 6.1),

[p3520] N_cr=π²EI_s/L_cr²

[p3521] λ̄=√(A_efff_y/N_cr)=0.25992

[p3522] Φ=(1)/(2)[1+0.49(0.25992-0.2)+0.25992²]=0.54846

[p3523] χ=[Φ+√(Φ²-λ̄²)]⁻¹=0.96954

[p3524] N_b,Rd=χ A_efff_y/γ_M1 =0.96954(6127.09)(355)=2108.86 kN>692.82.

[p3525] At a loaded end each 20 mm cope leaves (100-20=80) mm of plate in contact with the flange. Under the direct end-bearing interpretation of the stated full-height detail, combine the actual stiffener contact area with only the conservative (B_0=187.5) mm web dispersion width, as SCI P398 Step 6B requires for the end cross section:

[p3526] A_end=2(80)(10)+187.5(12.8)=4000 mm²

[p3527] N_c,Rd=4000(355)/1.0=1420.00 kN>692.82.

[p3528] The fixed paired stiffener sections pass buckling and the cutout end-compression check, with governing utilization (692.82/1420=0.488). This uses a bearing fit at the flange, as in SCI P398 Step 6B. If the actual plates do not bear directly, the plate-to-flange welds must carry the load; their sizes are unspecified and their resistance has not been claimed. Stiffener-to-web attachment weld sizes are also not supplied.

[p3529] 2.6 Engineering conclusion

[p3530] The specified diagonal flange welds and separate diagonal web welds pass; their resistances have not been combined. The chord passes the SS EN 1993-1-5 unstiffened patch-loading check. The supplied paired stiffener sections pass for the peak 692.82 kN local load, including the 20 mm end copes, under the stated full-height direct-bearing model. The supplementary bare-web compression check at the vertical-member position remains dependent on its unspecified load footprint; the diagonal positions satisfy a conservative lower bound. Unspecified stiffener attachment welds, the diagonal-to-diagonal full-penetration weld resistance and the complete truss are not certified by this assessment.

[p3531] Sources used: British Steel section dimensions; EN 10025-2:2004; EN 1993-1-8:2005; EN 1993-1-5:2006; SCI P398, generic Step 6B only.

[p3532] C119 Haunched moment joint shear components

[p3533] 2.1 Reference data and material basis

[p3534] Use first-generation SS EN 1993-1-1:2010, SS EN 1993-1-8:2010 and SS EN 1993-1-5:2009 with the Singapore National Annexes. Use elastic bolt/weld-group equilibrium, the generic fin-plate bearing procedure in SCI P358 Section 5.5 Check 2, and the stated division of shear and moment between web and flanges. All calculations below are for one secondary side carrying VEd = 300 kN and MEd = 300 kNm.

[p3535] British Steel, Sections Universal Beams dimensions and properties, gives UB 305 × 165 × 46: h = 306.6, b = 165.7, tw = 6.7, tf = 11.8, r = 8.9 mm. The UB 533 × 210 × 101 primary has h = 536.7, b = 210.0, tw = 10.8, tf = 17.4 and r = 12.7 mm. The primary section designation is not used to invent extra shear capacity in the secondary. The haunch dimensions and plate thickness are supplied directly.

[p3536] Use S355 fy = 355 N/mm² for the 12 mm plate, 6.7 mm webs and 11.8 mm flanges, and fu = 470 N/mm² (EN 10025-2:2004 Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Use γM0 = γM1 = 1.0 and γM2,net = 1.10 for member net-section fracture (same NA, NA.2.15), but γM2,joint = 1.25 for bolts, bearing, block tearing and welds (Singapore NA to SS EN 1993-1-8, NA.2.3/Table NA.1). For class 8.8 M20, fub = 800 N/mm² and As = 245 mm² (SS EN 1993-1-8 Table 3.1; ISO 898-1 stress-area table). Matching S355 welds have βw = 0.9 (Table 4.1). The Singapore shear enhancement factor is η = 1.0, not the Eurocode recommended 1.2 (NA to SS EN 1993-1-5, NA.2.4).

[p3537] 2.2 Eccentric bolt group shear

[p3538] The fin plate carries all 300 kN; the 300 kNm end moment belongs to the flange system. The bolt eccentricity is 75 mm, so Mg = Ve = 300(0.075) = 22.500 kNm. Relative bolt coordinates are y = ±150, ±90 and ±30 mm. J = Σy² = 2(150² + 90² + 30²) = 63000 mm² (SS EN 1993-1-8, 2.5 and 3.12, elastic group equilibrium).

[p3539] Vertical force per bolt is Fy = 300/6 = 50.000 kN. The extreme horizontal component is Fx,max = Mg ymax/J = 22.5 × 10⁶(150)/63000 = 53.571 kN. Fmax = √(53.571² + 50²) = 73.280 kN. The inner pairs at |y| = 90 and 30 mm have resultants 59.440 and 51.135 kN.

[p3540] Fv,Rd = 0.6fubAs/γM2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (SS EN 1993-1-8 Table 3.4). The transfer length is 5(60) = 300 mm = 15d, so no long-joint reduction applies (3.8). Utilization 73.280/94.080 = 0.779 < 1: bolt shear passes. Category A bearing-type bolts are retained (3.4.1 and Table 3.2).

[p3541] 2.3 Directional bearing in the connected components

[p3542] Use Fb,Rd = k1αbfudt/γM2,joint (SS EN 1993-1-8 Table 3.4, including its corrigenda). For vertical force, end bolts have αb = 50/(3 × 22) = 0.757576; interior bolts have αb = 60/66 − 0.25 = 0.659091; k1 = min[2.8(50)/22 − 1.7, 2.5] = 2.5. For horizontal force, αb = 50/66 = 0.757576 and k1 = min[2.8(50)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.118182. This includes the gauge/pitch limit for an edge bolt.

[p3543] For the single-lap single-line detail also impose Fb,Rd ≤ 1.5fudt/γM2 = 11.28t kN (SS EN 1993-1-8, 3.6.1(10)); this reduces both directional bounds to 135.360 kN for the plate and 75.576 kN for the web. Hardened washers under head and nut are a detailing requirement where that clause applies.

[p3544] Use the directional elliptical interaction in the generic fin-plate procedure, SCI P358 Section 5.5 Check 2: ηb = √[(Fx/Fb,x,Rd)² + (Fy/Fb,y,Rd)²] ≤ 1. With the above conservative capped bounds, ηplate = 73.280/135.360 = 0.541 and ηweb = 73.280/75.576 = 0.970: both pass. This identifies the bearing model used; a more conservative linear interaction is not substituted for the stated fin-plate procedure. Minimum end/edge distances 50 > 1.2d0 = 26.4 mm and pitch 60 > 2.2d0 = 48.4 mm satisfy Table 3.3.

[p3545] 2.4 Plate shear and block tearing

[p3546] Ag = ht = 400(12) = 4800 mm² and Anet = (400 − 6 × 22)(12) = 3216 mm². The gross shear resistance with the SCI nominal-moment allowance is Vg,Rd = Agfy/(1.27√3γM0) = 4800(355)/(1.27√3) = 774.65 kN (SCI P358 Section 5.5 Check 3). The net resistance is Vnet,Rd = Anetfu/(√3γM2,net) = 3216(470)/(√3 × 1.10) = 793.34 kN. Both exceed 300 kN.

[p3547] The eccentric free-edge block has Ant = (50 − 11)(12) = 468 mm² and Anv = [50 + 5(60) − 5.5(22)](12) = 2748 mm². Veff,2,Rd = 0.5fuAnt/γM2,joint + fyAnv/(√3γM0) = 0.5(470)(468)/1.25 + 355(2748)/√3 = 651.212 kN > 300 kN (SS EN 1993-1-8, 3.10.2, Eq 3.10). Governing plate shear/block utilization is 300/651.212 = 0.461: pass.

[p3548] For an additional elastic bending check, Wel = th²/6 = 320000 mm³ and Mel,Rd = 320000(355) = 113.600 kNm > Ve = 22.500 kNm (SS EN 1993-1-1, 6.2.5). The plate is short because t/e = 12/75 = 0.16 ≥ 0.15 (SCI P358 Section 5.4); the long-fin-plate procedure is unnecessary.

[p3549] 2.5 Secondary web and haunch shear

[p3550] At the secondary access-cut section, interpret the two 25 mm cutout depths as measured from the flange faces into the clear web. Then haccess = h − 2tf − 2(25) = 306.6 − 23.6 − 50 = 233.0 mm; Aaccess = 233(6.7) = 1561.1 mm². Vpl,access,Rd = Aaccessfy/(√3γM0) = 1561.1(355)/√3 = 319.96 kN > 300 kN: utilization 0.938 (SS EN 1993-1-1, 6.2.6). The six bolts span 300 mm and are in the deeper haunch web, so those six holes are not also placed into this 233 mm access-cut section.

[p3551] The cutout datum matters: if each 25 mm is additional to the root-fillet clearance, the conservative flat-web ligament is 265.2 − 50 = 215.2 mm and its resistance is 215.2(6.7)(355)/√3 = 295.519 kN < 300 kN. Because the text supplies no cutout datum or drawing, the access-section verdict is conditional on the explicit flange-face interpretation; unconditional local cutout adequacy is not established by the data. No favourable flange contribution is used to conceal this distinction.

[p3552] At the bolts the supplied haunch web depth is 488.1 mm. Ag = 488.1(6.7) = 3270.27 mm² and Anet = (488.1 − 6 × 22)(6.7) = 2385.87 mm². Vpl,Rd = 3270.27(355)/√3 = 670.272 kN; Vnet,Rd = 2385.87(470)/(√3 × 1.10) = 588.561 kN. Both exceed 300 kN: the bolted haunch section passes yielding and net fracture.

[p3553] For haunch shear buckling use the supplied maximum clear depth hw = 513.1 mm, panel length a = 460.2 mm, tw = 6.7 mm and non-rigid end post. Conservatively assess a rectangular panel at the maximum depth. kτ = 4 + 5.34(hw/a)² = 4 + 5.34(513.1/460.2)² = 10.6382 for a/hw < 1 (SS EN 1993-1-5 Annex A.3). ε = √(235/355) = 0.813617 and λw = (hw/tw)/(37.4ε√kτ) = (513.1/6.7)/[37.4(0.813617)√10.6382] = 0.771616 (5.3, Eq 5.6).

[p3554] The Singapore NA sets η = 1.0. Since λw = 0.771616 ≤ 0.83/η = 0.83, Table 5.1 gives χw = η = 1.0 for the non-rigid end post. Vbw,Rd = χwfyhwtw/(√3γM1) = 1.0(355)(513.1)(6.7)/√3 = 704.603 kN > 300 kN (Eqs 5.1–5.2). No beneficial flange contribution is added. The haunch panel passes the stated shear-buckling model, utilization 0.426; support-stiffener resistance itself is outside the numerical data.

[p3555] 2.6 Supporting C shaped weld verification

[p3556] Each of the two equal groups carries 300/2 = 150 kN. Retain the supplied eccentricity e = 144.77 mm, giving M = 150000(144.77) = 21.7155 × 10⁶ Nmm. The credited segments give L = (d − 2n) + 2(b − n) = (501.9 − 30) + 2(74.6 − 15) = 591.1 mm. Direct line integration yields xbar = (b² − n²)/L = (74.6² − 15²)/591.1 = 9.0343 mm and ybar = d/2 = 250.95 mm (SS EN 1993-1-8, 4.9, elastic weld-group equilibrium).

[p3557] Jline = (d − 2n)³/12 + (d − 2n)xbar² + 2[(b − xbar)³ − (n − xbar)³]/3 + 2(b − n)(d/2)² = 16.49028 × 10⁶ mm³. For a = 3.5 mm, Aw = aL = 2068.85 mm² and Jw = aJline = 57.71597 × 10⁶ mm⁴.

[p3558] At a point, qx = −M(y − ybar)/Jline and qy = Fy/L + M(x − xbar)/Jline. Because the force-line side is not specified, check both moment signs with Fy = −150000 N. The adverse return tip (x,y) = (74.6,501.9) gives |qx| = 330.468 N/mm and |qy| = 340.106 N/mm; qmax = √(330.468² + 340.106²) = 474.216 N/mm. The opposite sign has maximum 411.922 N/mm. All segment endpoints are covered; the squared resultant is convex on each straight segment.

[p3559] The simplified weld resistance per length is qRd = afu/(√3βwγM2) = 3.5(470)/(√3 × 0.9 × 1.25) = 844.214 N/mm (SS EN 1993-1-8, 4.5.3.3, Eqs 4.2–4.4). Utilization 474.216/844.214 = 0.562 < 1: supporting welds pass, including cope interruptions. All credited line lengths exceed max(30,6a) = 30 mm (4.5.1).

[p3560] 2.7 Lower flange weld geometry and resistance

[p3561] Retain the assigned partial penetration a = 11 mm over effective length L = 165.7 mm. Its throat is 11/11.8 = 0.932 of either flange thickness; it is not a full-penetration weld. The groove angle greater than 60 degrees is not used to manufacture extra penetration. Use the prescribed pure normal throat force, with restraint against additional opening rotation (SS EN 1993-1-8, 4.7.2 and 4.5.3.2).

[p3562] Flange-centre lever arm z = haunch overall depth − flange thickness = 536.7 − 11.8 = 524.9 mm. Ff,Ed = MEd/z = 300 × 10⁶/524.9 = 571.537 kN. Aw = aL = 11(165.7) = 1822.7 mm² and σperp = Ff,Ed/Aw = 313.566 N/mm²; τperp = τparallel = 0.

[p3563] The Eq 4.1 limits are σperp ≤ fu/(βwγM2) = 417.778 N/mm² and σperp ≤ 0.9fu/γM2 = 338.400 N/mm². Both pass; the normal cap governs: Fw,Rd = 1822.7(338.4) = 616.802 kN > 571.537 kN, utilization 0.927. The parent flange gross resistance is 165.7(11.8)(355) = 694.117 kN > 571.537 kN. This verifies the prescribed effective-penetration and restraint model, not an alternative unrestrained opening mechanism.

[p3564] 2.8 Verification conclusion

[p3565] Bolt shear, fin-plate/web directional bearing, plate gross/net shear and block tearing, the bolted haunch web, the non-rigid-end-post shear-buckling model, the eccentric supporting C-shaped welds and the specified lower-flange weld pass their stated checks. Web bearing is closest at utilization 0.970; the lower-flange weld reaches 0.927.

[p3566] The shallow secondary web at the access cuts passes only if the stated 25 mm depths are measured from the flange faces; measuring them beyond the root clearance changes its resistance from 319.96 to 295.519 kN and changes the verdict. Thus a complete unconditional component verdict requires that cutout datum. Overall members, joint stiffness, support-stiffener sizing and other unlisted attachments are outside this assessment.

[p3567] C121 Fixed bracing attachment in tension

[p3568] 2.1 Reference data

[p3569] Use the first-generation SS EN 1993-1-1 and SS EN 1993-1-8, with their Singapore National Annexes. The supplied 200 kN action is treated as a design action. Dimensions are in mm and stresses in N/mm². The force is concentric at the bolts; its eccentricity at the column attachment is assessed separately.

[p3570] For the 12.5 mm tab and 16 mm gusset, adopt S355 (f_y=355, f_u=470) from EN 10025-2:2004 Table 7, as required by Singapore NA to SS EN 1993-1-1, NA.2.4. Use (γ_M0=γ_M1=1.0), and joint (γ_M2=1.25) (Singapore NA to SS EN 1993-1-8, NA.2.3/Table NA.1). For member net-section fracture use γ_M2,net=1.10 (Singapore NA to SS EN 1993-1-1, NA.2.15); joint bearing, block tearing and weld checks retain 1.25. Bolt class 8.8 gives (f_ub=800) (SS EN 1993-1-8 Table 3.1); M20 coarse-thread tensile stress area is (A_s=245) mm² (SCI P363 bolt resistance data/ISO metric thread properties). The 22 mm holes are supplied.

[p3571] For matching S355 welds, (β_w=0.9) (SS EN 1993-1-8 Table 4.1), hence the simplified weld strength is

[p3572] f_vw,d=(f_u)/(√(3)β_wγ_M2) =(470)/(√(3)(0.9)(1.25))=241.20 N/mm²

[p3573] (SS EN 1993-1-8 §4.5.3.3, Eq. 4.4). No UC member resistance is inferred from the attachment calculations.

[p3574] 2.2 Bolt group resistance

[p3575] Each of six bolts carries (F_v,Ed=200/6=33.333) kN. With one threaded shear plane,

[p3576] F_v,Rd=(0.6 f_ub A_s)/(γ_M2) =(0.6(800)(245))/(1.25)=94.08 kN/bolt>33.333.

[p3577] The coefficient and equation are from SS EN 1993-1-8 Table 3.4. Group shear resistance is (6(94.08)=564.48) kN; utilization is 0.354. The joint length is (2(55)=110<15d=300) mm, so no long-joint reduction applies (§3.8).

[p3578] For bearing use (F_b,Rd=k₁α_b f_u d t/γ_M2), with (α_b=min(e₁/(3d₀),p₁/(3d₀)-1/4,f_ub/f_u,1)). For the edge bolts the corrected Table 3.4 gives (k₁=min(2.8e₂/d₀-1.7,1.4p₂/d₀-1.7,2.5)); the transverse gauge term must be retained (SS EN 1993-1-8:2005/AC:2009).

[p3579] Both exceed 33.333 kN. The uniformly conservative group bearing bounds are 553.75 kN for the tab and 758.02 kN for the gusset. The minimum spacing checks are (e_1,2≥1.2d₀=26.4), (p₁≥2.2d₀=48.4), and (p₂≥2.4d₀=52.8) mm; all supplied distances comply (Table 3.3). Bolt shear and connected-part bearing pass.

[p3580] 2.3 Tab tension and block tearing

[p3581] The gross and net areas are (A=125(12.5)=1562.5) mm² and (A_net=(125-2(22))(12.5)=1012.5) mm². SS EN 1993-1-1 §6.2.3, Eqs. 6.6–6.7 give

[p3582] N_pl,Rd=(A f_y)/(γ_M0)=(1562.5(355))/(1.0)=554.69 kN

[p3583] N_u,Rd=(0.9A_net f_u)/(γ_M2,net) =(0.9(1012.5)(470))/(1.10)=389.35 kN>200.

[p3584] For the complete two-column block, the shear path reaches the last bolt row at (36+2(55)=146) mm. Deduct 2.5 holes on each shear plane and one hole from the 55 mm transverse tension plane:

[p3585] A_nv=2[146-2.5(22)](12.5)=2275 mm²

[p3586] A_nt=(55-22)(12.5)=412.5 mm².

[p3587] V_eff,1,Rd=(f_u A_nt)/(γ_M2)+ (f_y A_nv)/(√(3)γ_M0) =(470(412.5))/(1.25)+(355(2275))/(√(3)) =621.38 kN>200

[p3588] (SS EN 1993-1-8 §3.10.2, Eq. 3.9, concentric group). A side block through one bolt column has (A_nt=(35-11)(12.5)=300) mm², (A_nv=91(12.5)=1137.5) mm², and the eccentric-side resistance 0.5(470)(300)/1.25 + 355(1137.5)/√3 = 289.54 kN against that column's 100 kN (Eq. 3.10). Complete two-column blocks ending at the first or second row resist 283.20 and 452.29 kN against 66.67 and 133.33 kN respectively; these use the same equation and matching hole deductions. Gross tension, net tension and block tearing pass; tab net tension governs at utilization 0.514.

[p3589] 2.4 Gusset tension

[p3590] Apply the supplied 30° spread over the two 55 mm pitches, beginning at the outside bolt lines:

[p3591] b_eff=55+2[2(55)]tan30°=182.02 mm.

[p3592] The prompt confirms that this full width is present. The gross and conservative last-row net areas are (A=182.017(16)=2912.27) mm² and (A_net=(182.017-44)(16)=2208.27) mm². Using SS EN 1993-1-1 §6.2.3, Eqs. 6.6–6.7,

[p3593] N_pl,Rd=2912.27(355)/1.0=1033.86 kN

[p3594] N_u,Rd=0.9(2208.27)(470)/1.10=849.18 kN.

[p3595] Both exceed 200 kN; governing utilization is 0.236. Gusset tension passes for the prescribed spread-width model.

[p3596] 2.5 Tab attachment weld

[p3597] The supplied effective weld length is (L=2(190)+125=505) mm and (A_w=4.2(505)=2121) mm². Use a uniform resultant throat traction under the prescribed concentric axial action (§4.9); the simplified method covers all line orientations:

[p3598] f_w,Ed=(200000)/(2121)=94.30 N/mm² < f_vw,d=241.20 N/mm²

[p3599] F_w,Rd=4.2(505)(241.20)=511.59 kN>200.

[p3600] These are SS EN 1993-1-8 §4.5.3.3 Eqs. 4.2–4.4. Each supplied effective line exceeds (max(30,6a)=30) mm (§4.5.1). The 190 mm transfer length is below (150a=630) mm (§4.11). The tab attachment weld passes, utilization 0.391.

[p3601] 2.6 Supporting C shaped weld verification

[p3602] Use the supplied interrupted line model exactly; no weld is credited in either corner gap. An elastic weld-group analysis is consistent with SS EN 1993-1-8 §4.9. For constant throat (a), let (J_l=∫[(x-x̄)²+(y-ȳ)²]ds). Direct integration of the specified three segments gives

[p3603] L=(d-2n)+2(b-n)=428.3+2(161.1)=750.5 mm

[p3604] x̄=(b²-n²)/(L)=(169.1²-8²)/(750.5)=38.0157 mm

[p3605] ȳ=d/2=222.15 mm

[p3606] J_l=((d-2n)³)/(12)+(d-2n)x̄² +(2[(b-x̄)³-(n-x̄)³])/(3) +2(b-n)(d/2)²=24.5867×10⁶ mm³.

[p3607] Thus (A_w=aL=3152.1) mm² and (J_w=aJ_l=103.2642×10⁶) mm⁴. The prescribed upstream eccentricity is retained: (M=200000(159.63)=31.926×10⁶) Nmm. The direct components are (F_x=200000cos47°=136399.7) N and (F_y=200000sin47°=146270.7) N.

[p3608] The force per unit weld length at any credited point follows from equilibrium:

[p3609] q_x=F_x/L-M(y-ȳ)/J_l

[p3610] q_y=F_y/L+M(x-x̄)/J_l.

[p3611] The force-line side is unspecified, so evaluate both moment signs. For positive (M), the maximum is at the horizontal-return endpoint ((169.1,0)):

[p3612] q_x=136399.7/750.5+31.926×10⁶(222.15)/(24.5867×10⁶)=470.21 N/mm

[p3613] q_y=146270.7/750.5+31.926×10⁶(169.1-38.0157)/(24.5867×10⁶)=365.11 N/mm.

[p3614] Therefore (q_max=√(470.21²+365.11²)=595.32) N/mm. The opposite sign gives 525.16 N/mm. Checking all segment endpoints is sufficient because the squared resultant is a convex quadratic along each straight segment.

[p3615] f_w,max=595.32/4.2=141.74 N/mm²<241.20

[p3616] η=0.588.

[p3617] The comparison uses SS EN 1993-1-8 §4.5.3.3. The specified supporting C-shaped weld passes, including the stated eccentricity and cope interruptions.

[p3618] 2.7 Compression branch applicability

[p3619] The stated brace action is tension. A compression member buckling branch is therefore not applicable. These results do not establish brace or gusset compression resistance under a different action case.

[p3620] 2.8 Verification conclusion

[p3621] All requested attachment checks pass for the supplied 200 kN tensile action and prescribed models. The supporting C-shaped weld governs at utilization 0.588; tab net-section tension reaches 0.514. The conclusion covers bolt shear/bearing, tab tension/block tearing, gusset tension, the tab weld and the eccentric supporting weld. Overall brace and column member design, column local-component resistance beyond the supplied weld model, and compression buckling are outside the verification.

[p3622] Sources used: EN 1993-1-8:2005 with corrigenda; EN 10025-2:2004 Table 7; Singapore joint National Annex; Singapore material-property NA amendment.

[p3623] C122 Fin plate weld and supporting plate punching hierarchy

[p3624] 2.1 Weld model and nominal actions

[p3625] Use first-generation SS EN 1993-1-8:2010 with its Singapore NA. Both 10 mm plates are S275: f_y=275, f_u=410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Adopt weld γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1) and β_w=0.85 (SS EN 1993-1-8, Table 4.1).

[p3626] The prescribed weld group consists of two coincident projections, each L=220 mm, a=5.6 mm. The support is taken as stiff, so the weld carries shear and the eccentric nominal moment (elastic distribution permitted by 4.9(1)–(2); SCI P358, §5.4, line of action of shear force):

[p3627] V_Ed=200 kN

[p3628] e=50 mm

[p3629] M_Ed=V_Ede=200000(50)=10.00 kN m.

[p3630] The 201.2 mm assembly dimension is not an eccentricity. Each line takes V_i=100 kN and M_i=5.00 kN m. About the common mid-height:

[p3631] A_w=2aL=2(5.6)(220)=2464 mm²

[p3632] I_w=2aL³/12=9.93813×10⁶ mm⁴.

[p3633] These are derived throat-area properties, using root-concentrated weld areas (4.5.3.2(2)–(3)). The end of either line is critical:

[p3634] q_V=V/(2L)=200000/440=454.55 N/mm

[p3635] q_M=6M/(2L²)=6(10⁷)/[2(220)²]=619.83 N/mm.

[p3636] Direct shear acts along the weld; the moment-induced component acts transversely. They are perpendicular, giving q_Ed,max=√(454.55²+619.83²)=768.64 N/mm.

[p3637] 2.2 Weld resistance

[p3638] Use the orientation-independent simplified method, which checks the resultant force per unit length (SS EN 1993-1-8, 4.5.3.3, Eqs. (4.2)–(4.4)):

[p3639] f_vw,d=(f_u)/(√(3)β_wγ_M2) =(410)/(√(3)(0.85)(1.25))=222.79 N/mm²

[p3640] q_Rd=af_vw,d=5.6(222.79)=1247.62 N/mm

[p3641] (q_Ed,max)/(q_Rd)=(768.64)/(1247.62)=0.616<1.00.

[p3642] The specified effective throat 5.6>3 mm and length 220>max(30,6a)=33.6 mm satisfy 4.5.2(2) and 4.5.1(2). No further end-length deduction is appropriate because effective lengths were supplied. The two specified fillet weld lines pass the shear-plus-moment check.

[p3643] 2.3 Supporting plate punching hierarchy

[p3644] Apply the requested hollow-section-wall idealisation only to the supporting 10 mm stiffener. The conservative hierarchy criterion ensures fin-plate yielding precedes supporting-wall punching (SCI P358, §5.5, Check 10, printed p.128):

[p3645] t_p≤(t₂f_u,2)/(f_y,pγ_M2) =(10(410))/(275(1.25))=11.927 mm.

[p3646] Since t_p=10.00<11.927 mm, utilisation 0.838, the conservative punching hierarchy condition passes within the prescribed wall model. This establishes the order of the two idealised plate mechanisms. It does not give a complete tying-force capacity or verify the actual stiffener's support boundary, its attachment to the UC, or the UC member.

[p3647] C123 Bottom flange PPBW and beam web shear

[p3648] 2.1 Section and material data

[p3649] Use first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010 with the Singapore NAs. The UB 533 × 210 × 92 standard dimensions/properties are h=533.1, b=209.3, t_w=10.1, t_f=15.6, r=12.7, clear depth between root fillets d=476.5 mm, and I_y=55200 cm⁴ = 552.00×10⁶ mm⁴ (BCSA section-property tables, UB 533 × 210 × 92 row).

[p3650] For these S355 thicknesses, adopt f_y=355, f_u=470 N/mm²; the assigned S275-equivalent weld-metal minimum tensile strength is taken as 410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Use γ_M0=1.00, member-net-fracture γ_M2=1.10 (same NA, NA.2.15), and weld γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1). These two γ_M2 values apply to different limit states.

[p3651] 2.2 Flange force from moment

[p3652] Apply the specified elastic second-moment sharing model. Treat the web as a rectangle between the inner flange faces; assign the residual second moment, including root-fillet contributions, to the flange couple. This preserves the tabulated total stiffness and moment equilibrium (SS EN 1993-1-8, 2.5):

[p3653] h_w=h-2t_f=533.1-2(15.6)=501.9 mm

[p3654] I_w=t_wh_w³/12=10.1(501.9)³/12=106.41227×10⁶ mm⁴.

[p3655] M_w=(I_w/I_y)M_Ed=(106.41227/552.00)(100)=19.2776 kN m

[p3656] M_f=100-19.2776=80.7224 kN m.

[p3657] The flange-centroid spacing is z_f=h-t_f=517.5 mm. With zero axial force, the force in each flange is

[p3658] F_f,Ed=M_f/z_f=80.7224(1000)/517.5=155.985 kN.

[p3659] For the required reversal, this is bottom-flange tension and equal top-flange compression. The web carries all 100 kN vertical shear as prescribed.

[p3660] 2.3 Bottom flange partial penetration weld

[p3661] The assigned effective penetration is a=4.2 mm and effective length L=b=209.3 mm, so A_w=aL=879.06 mm². SS EN 1993-1-8, 4.7.2 refers PPBW resistance to the deep-penetration fillet-weld method; the supplied penetration is used without inventing a larger throat. Adopt the prescribed transverse-loaded equivalent fillet representation, with equal normal and transverse-shear components:

[p3662] t=F/A_w=155985/879.06=177.446 N/mm²

[p3663] σ_⊥=τ_⊥=t/√(2)=125.473 N/mm²

[p3664] τ_∥=0

[p3665] σ_eq=√(σ_⊥²+3τ_⊥²)=√(2) t=250.946 N/mm².

[p3666] Material applicability is material to the verdict. The ordinary first-generation rule requires matching or overmatching filler properties (SS EN 1993-1-8, 4.2(2)); S275-equivalent weld metal is undermatched to S355 parent steel. Table 4.1 correlation factors relate to parent steel: β_w=0.90 for S355 and 0.85 for S275. The normal standard calculation using parent f_u=470 presumes matching consumables and cannot establish compliance for the fixed undermatched detail. Generic guidance confirms that S460-and-lower weld metal must at least match its parent (SCI P432, welding guidance, printed p.79).

[p3667] Nevertheless, complete the requested lower-strength numerical assessment. Retain the more conservative parent correlation factor 0.90 and substitute the assigned weld-metal strength 410 N/mm² into the directional inequalities (SS EN 1993-1-8, 4.5.3.2, Eq. (4.1)); this substitution is a conditional engineering model, not a code exemption:

[p3668] 250.946<(410)/(0.90(1.25))=364.444 N/mm²

[p3669] 125.473<(0.9(410))/(1.25)=295.200 N/mm²

[p3670] F_w,Rd,model=(aLf_u,wm)/(√(2)β_wγ_M2) =(4.2(209.3)(410))/(√(2)(0.90)(1.25))=226.535 kN>155.985 kN.

[p3671] The model utilisation is 0.689. The S275-reference choice β_w=0.85 would give 239.860 kN and the same numerical outcome. Thus the specified PPBW passes the prescribed transverse-strength arithmetic, but routine first-generation code compliance is not demonstrated for the undermatched consumable. The missing evidence is an applicable qualification/design basis allowing that material combination; no matching weld is silently substituted.

[p3672] 2.4 Beam web shear

[p3673] At the stated local section, conservatively interpret each 15 mm access cut as extending 15 mm into the clear web beyond its root fillet. The effective clear depth and net areas are

[p3674] h_v=d-2(15)=476.5-30=446.5 mm

[p3675] A_v=h_vt_w=446.5(10.1)=4509.65 mm²

[p3676] A_v,net=(h_v-5d₀)t_w=[446.5-5(22)](10.1)=3398.65 mm².

[p3677] All five holes and both cuts are deducted. Counting only the remaining rectangular clear web is conservative relative to the ordinary rolled-section shear area in SS EN 1993-1-1, 6.2.6(3)(a). Gross shear yielding follows 6.2.6(2), Eq. (6.18), while net shear fracture follows the beam-splice procedure in SCI P398, §4.4, Step 5, printed p.59:

[p3678] V_pl,Rd=(A_vf_y)/(√(3)γ_M0) =(4509.65(355))/(√(3)(1.00))=924.295 kN

[p3679] V_net,Rd=(A_v,netf_u)/(√(3)γ_M2) =(3398.65(470))/(√(3)(1.10))=838.399 kN.

[p3680] Hence V_Ed=100<min(924.295,838.399)=838.399 kN: the local beam-web shear section passes, governing utilisation 0.119. The web slenderness is 446.5/10.1=44.21. Taking η=1.0, conservatively permitted by the note to SS EN 1993-1-1, 6.2.6(6), this is below 72√(235/355)/1.0=58.58, so Eq. (6.22) does not trigger an additional shear-buckling calculation.

[p3681] If the 15 mm cut datum instead starts at the inner flange face, the remaining depth is 471.9 mm; corresponding gross/net resistances are 976.875/901.684 kN, also satisfactory. The conservative adopted interpretation therefore does not conceal a verdict-changing cut-datum uncertainty. This assessment does not verify the web bolts, cover plate, web moment connection or complete splice.

[p3682] C124 Joint with one supplementary column web plate

[p3683] 2.1 Section data and plate dimensions

[p3684] Use the first-generation BS EN 1993-1-8:2005 component method with its UK National Annex; SCI P398 Section 2.5, Steps 1–4 and 6C supplies the generic supplementary-web-plate procedure. Upstream T-stub and beam-web resistances are the supplied inputs and are not re-created from an example.

[p3685] SCI P363 2015, pages B8–B9, gives the 254 × 254 × 107 UKC: hc = 266.7, bc = 258.8, twc = 12.8, tfc = 20.5 and rc = 12.7 mm; Ac = 13600 mm² and dc = hc − 2(tfc + rc) = 200.3 mm. The 533 × 210 × 92 UKB has hb = 533.1 mm, tfb = 15.6 mm, twb = 10.1 mm, bb = 209.3 mm and A = 11700 mm² (P363 B4–B5). Use this historical SCI section table consistently; some later manufacturers’ tables have a different root radius.

[p3686] For S275, fy,wc = fy,plate = 275 N/mm² for thickness ≤16 mm and fy,fc = fy,endplate = 265 N/mm² for 16 < t ≤ 40 mm; fu = 410 N/mm² (BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1, NA.2.4). The unchanged upstream components already incorporate their material basis. E = 210000 N/mm², γM0 = γM1 = 1.0, γM2,joint = 1.25; for class 8.8 M24, As = 353 mm² and fub = 800 N/mm² (BS EN 1993-1-8 Table 3.1 and UK NA Table 2.1; SCI P363).

[p3687] For the fixed supplementary plate, ts = 15 ≥ twc = 12.8 mm; the steel grade matches the column; bs = 200 < 40εts = 40√(235/275)(15) = 554.65 mm (BS EN 1993-1-8, 6.2.6.1(8), (11), (13)). The nominal breadth is 0.3 mm shorter than the cited clear toe-to-toe dimension 200.3 mm. Whether the infill detail bridges that nominal difference is not established by the stated breadth alone; no tolerance is invented.

[p3688] More decisively, the fixed length fails the generic extent requirement. The compression centre is at the lower beam-flange mid-thickness. Row 1 is h1 = hb − tfb/2 + 40 = 565.3 mm above it. The plate must extend L1 ≥ beff,t,1/2 = 233/2 = 116.5 mm above the extreme tension row and L3 ≥ beff,c/2 = 248/2 = 124 mm below the compression centre (SCI P398 Step 6C, Figure 2.20; BS EN 1993-1-8, 6.2.6.1(10)). Thus ls,min = 116.5 + 565.3 + 124 = 805.8 mm > 725 mm. The fixed plate is short by 80.8 mm, irrespective of its vertical translation.

[p3689] Consequently, the enhanced calculations below are conditional component-model values, not an accepted resistance of the stated supplemented detail. A conservative resistance obtained without crediting the supplementary plate is also calculated in 2.6. No dimensions are changed.

[p3690] 2.2 Column web panel shear resistance

[p3691] Avc = Ac − 2bctfc + (twc + 2rc)tfc = 13600 − 2(258.8)(20.5) + (12.8 + 25.4)(20.5) = 3772.30 mm² (BS EN 1993-1-1, 6.2.6(3)). dc/twc = 200.3/12.8 = 15.65 < 69√(235/275) = 63.785, satisfying BS EN 1993-1-8, 6.2.6.1(1).

[p3692] If the supplementary plate satisfied the extent/detail rules, only bs twc could be added: Avc,s = 3772.30 + 200(12.8) = 6332.30 mm²; do not substitute bs ts (BS EN 1993-1-8, 6.2.6.1(6)). Vwp,Rd,s = 0.9fy,wcAvc,s/(√3γM0) = 0.9(275)(6332.30)/√3 = 904.849 kN (Eq 6.7).

[p3693] Without supplementary-plate credit, Vwp,Rd,0 = 0.9(275)(3772.30)/√3 = 539.040 kN. The single-sided joint has β = 1, so these are also the respective limits on the total tension-row force (BS EN 1993-1-8 Table 5.4 and 6.2.7.2(7)).

[p3694] 2.3 Column web in transverse tension

[p3695] Under the prescribed infill-weld interpretation, a properly engaged single supplementary plate gives tw,eff = 1.5twc = 19.2 mm (SCI P398 Step 6C; BS EN 1993-1-8, 6.2.6.3(8), Eq 6.17). This is not permission to count the full physical thickness twc + ts = 27.8 mm. The geometrical failure in 2.1 still applies.

[p3696] For β = 1, ω = [1 + 1.3(btw,eff/Avc,s)²]^−0.5 and Ft,wc,Rd = ωbtw,eff fy,wc/γM0 (BS EN 1993-1-8 Table 6.3 and Eq 6.15). For row 1, ω = [1 + 1.3(233 × 19.2/6332.3)²]^−0.5 = 0.778774; Ft,wc,Rd = 0.778774(233)(19.2)(275) = 958.079 kN.

[p3697] The last column uses the same equation with twc = 12.8 mm and Avc = 3772.30 mm². These widths are supplied upstream component inputs, not inferred bolt-row group lengths.

[p3698] 2.4 Web and beam compression

[p3699] For the conditional supplemented web, b = 248 mm, tw,eff = 19.2 mm and kwc = 1.0 as specified. ω = [1 + 1.3(248 × 19.2/6332.3)²]^−0.5 = 0.759175. λp = 0.932√[248(200.3)(275)/(210000 × 19.2²)] = 0.391505 < 0.72, so ρ = 1.0 (BS EN 1993-1-8, 6.2.6.2, Eqs 6.9 and 6.13). Fc,wc,Rd,s = min[ωkwcbtw,efffy/γM0, ωkwcρbtw,efffy/γM1] = 994.094 kN.

[p3700] Without plate credit, ω0 = [1 + 1.3(248 × 12.8/3772.3)²]^−0.5 = 0.721582, λp,0 = 0.587258 < 0.72 and Fc,wc,Rd,0 = 629.912 kN. The specified absence of a further kwc reduction is retained in both cases.

[p3701] For the beam flange and web together, Fc,fb,Rd = Mc,Rd/(hb − tfb) = 649/(0.5331 − 0.0156) = 1254.106 kN (BS EN 1993-1-8, 6.2.6.7, Eq 6.21). The given 649 kNm is used directly, with no high-shear reduction. In the supplemented model the panel-shear limit 904.849 kN is smaller than both compression limits.

[p3702] 2.5 Component minima and row forces

[p3703] Use BS EN 1993-1-8, 6.2.7.2(6)–(9): individual-row minima, then all supplied group limits, then panel-shear/compression equilibrium. N/A denotes no additional supplied group constraint, not zero resistance.

[p3704] Start at the greatest lever arm. F1 = 377 kN; F2 = min[398, 697 − 377] = 320 kN; F3 = min[398, 988 − 377 − 320, 691 − 320] = 291 kN before the total-force limit. Thus F1 + F2 + F3 = 988 kN initially.

[p3705] The individual bolt tensile resistance is Ft,Rd = 0.9fubAs/γM2 = 0.9(800)(353)/1.25 = 203.328 kN (BS EN 1993-1-8 Table 3.4). The largest row force 377 kN is below 1.9Ft,Rd = 386.323 kN, so the additional triangular redistribution restriction in 6.2.7.2(9) is not triggered. This check does not add bolt capacity a second time to the supplied T-stub capacities.

[p3706] 2.6 Equilibrium and joint moment resistance

[p3707] Compression-centre lever arms are h1 = 565.3, h2 = 565.3 − 100 = 465.3 and h3 = 465.3 − 90 = 375.3 mm (BS EN 1993-1-8 Figure 6.15(e)). Row 4 is excluded as specified.

[p3708] For the conditional fully engaged supplementary-plate model, total tension is limited to min[904.849, 994.094, 1254.106] = 904.849 kN. Reduce the nearest active tension row: F3 = 904.849 − 377 − 320 = 207.849 kN. All group limits remain satisfied: F1 + F2 = 697 ≤ 697, ΣF = 904.849 ≤ 988 and F2 + F3 = 527.849 ≤ 691 kN.

[p3709] Mj,Rd,s = ΣFrhr = 377(0.5653) + 320(0.4653) + 207.849(0.3753) = 440.020 kNm (BS EN 1993-1-8, 6.2.7.2, Eq 6.25). It is below the supplied beam moment resistance 649 kNm. Panel shear governs this conditional model; 440.020 kNm cannot be assigned to the fixed 725 mm plate that fails 2.1.

[p3710] A defensible conservative resistance can instead be obtained by ignoring the supplementary plate entirely. The unchanged individual and 1+2 minima still permit F1 = 377 kN. The bare panel limits total tension to 539.040 kN, below bare compression 629.912 kN. Set F2 = 539.040 − 377 = 162.040 kN and F3 = 0. The 1+2 column-web limit 717.919 kN and all other supplied limits exceed these forces. Then Mj,Rd,0 = 377(0.5653) + 162.040(0.4653) = 288.515 kNm. Neglecting row 3 is permissible when all closer tension rows are also neglected (6.2.3(6)).

[p3711] The scoped resistance established without supplementary-plate credit is therefore 288.515 kNm. It is a conservative baseline, not a calculated upper bound on a partially effective short plate. No demand-to-capacity check is made because no design moment is supplied.

[p3712] 2.7 Supplementary plate weld detail and conclusion

[p3713] SCI P398 Step 6C requires perimeter fillet-weld legs equal to ts for shear transfer and infill longitudinal welds when tension/compression enhancement is credited. The stated horizontal legs 15 mm equal ts = 15 mm and the specified vertical infill type is the appropriate load-transfer form. A conventional 15 mm-leg fillet would have a = 15/√2 = 10.607 mm; it must not be described as a 15 mm full-penetration throat merely because its leg is 15 mm. Crediting Eq 6.17 requires effective infill/butt engagement as explained in SCI P398 and BS EN 1993-1-8, 6.2.6.3(8).

[p3714] For a conservative horizontal weld screen, the shear increment attributed to the plate is ΔVwp = 904.849 − 539.040 = 365.809 kN. Two 200 mm horizontal runs, with nominal throat a = 15/√2 = 10.607 mm, give Fw,Rd = 2(200)(10.607)[410/(√3 × 0.85 × 1.25)] = 945.215 kN. Conservatively using 200 − 2a = 178.787 mm per run gives 844.960 kN > 365.809 kN (BS EN 1993-1-8, 4.5.1, 4.5.3.3 and Table 4.1). This verifies the horizontal weld force screen for the conditional plate contribution; it cannot cure insufficient plate coverage or qualify the infill penetration.

[p3715] The fixed supplementary plate is not verified because 725 < 805.8 mm. Its nominal breadth/root detail also needs confirmation against the cited section geometry. Thus the enhanced 440.020 kNm is conditional and is not the governing verified resistance of the fixed supplemented detail. The conservative component resistance established while giving the plate no credit is 288.515 kNm, governed by the original column web panel. The actual partially supplemented resistance is not determined by the standard full-coverage model. No overall demand verdict is requested or given.

[p3716] Original batch context and references

[p3717] Original batch 1

[p3718] Cases C001, C005, C007, C009, C011, C012, C013, C014, C015, C017

[p3719] ACC_Generation_Batch_01_Answers_generation.docx

[p3720] Batch 1 of 5 covering the first ten cases in numerical order

[p3721] These worked solutions verify the ten specified steel members and connections using the first-generation Eurocodes and the British National Annexes. All actions, dimensions and restraint arrangements are retained. C001 does not satisfy LTB resistance under top-flange loading, and C009 exceeds the suggested serviceability rotation limit. Each case records its adopted calculation route and conclusion.

[p3722] Calculation conventions. Unless stated otherwise, lengths are in mm, forces in kN and moments in kNm.  N/mm² and  N/mm² are adopted from BS EN 1993-1-1, 3.2.6. The section-property convention is – for the major axis and – for the minor axis. Use  under UK NA.2.15. Connection tying uses the separate P358 factor stated in C017. Calculations retain unrounded internal values; displayed results are rounded. References R1 to R12 are identified at the end.

[p3723] References

[p3724] The following references identify the first-generation rules and supporting data used. Clause and printed-page locations are given beside the relevant calculations. General rules and property/resistance tables are used; worked-example answers are not calculation inputs.

[p3725] R1. British Standards Institution. BS EN 1993-1-1:2005, Eurocode 3, Design of steel structures, Part 1-1, General rules and rules for buildings. Particularly 3.2, 5.5, 6.2, 6.3 and Annex B. Accessible standard text.

[p3726] R2. British Standards Institution. UK National Annex to BS EN 1993-1-1:2005, including first-generation amendments. NA.2.4, NA.2.15, NA.2.17, Table NA.1, NA.2.18 and NA.2.21. UK selections are also documented in SCI P363 Notes 5, 6 and 8 and SCI P362 Sections 2 and 6. UK National Annex catalogue.

[p3727] R3. British Standards Institution. BS EN 1990:2002+A1:2005, Basis of structural design, 6.4.3.2, Eq. (6.10), 6.5.3 and Annex A1; UK NA Table NA.A1.2(B). See SCI P362, Section 3 and Appendix C, for the British combination-factor implementation. SCI P362.

[p3728] R4. Steel Construction Institute and Tata Steel. SCI P363, Steel Building Design Design Data, 2015 reprint. Notes 2–3, 5–6, 8–10; section property tables B-4/B-5 and B-8/B-9; resistance pages specified in the individual cases. Publication.

[p3729] R5. British Standards Institution. BS EN 1993-1-5:2006, Design of steel structures, Plated structural elements, and UK National Annex. Section 4.4 and Table 4.1 for effective widths; Sections 5–7 for shear buckling, transverse-force resistance and interaction; UK NA.2.4 for . See P363 Notes 4 and 9 for implementation. Standard catalogue.

[p3730] R6. Steel Construction Institute. SCI P360, Stability of Steel Beams and Columns, 2011. Section 2.3 for simplified beam slenderness; Section 3.3, pp. 33–34, for beams supported at the bottom flange. Publication.

[p3731] R7. Steel Construction Institute. SCI P385, Design of Steel Beams in Torsion, 2011. Section 3.4.1, p. 25, for the suggested rotation criterion. Publication.

[p3732] R8. Steel Construction Institute. SCI P362, Steel Building Design Concise Eurocodes, 2009. Section 6.3.4 for columns in simple construction; its clause numbering is guidance numbering and is distinct from the general method numbered 6.3.4 in EN 1993-1-1. Publication.

[p3733] R9. Koschmidder, D., SCI. Columns in simple design according to the Eurocodes. New Steel Construction, May 2012, pp. 24–26. Stiffness-based distribution of nominal joint moments. Technical note.

[p3734] R10. Access Steel and SCI. NCCI SN048b-EN-GB, Verification of columns in simple construction a simplified interaction criterion. Sections 1 and 2.2.5. NCCI.

[p3735] R11. Steel Construction Institute and British Constructional Steelwork Association. SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014 reprint. Sections 4.4–4.5, Figure 4.5, Checks 2 and 11–14, Appendix G Table G.1 Note 6 and Table G.4 p. T-13. This procedure adopts BS EN 1993-1-8 and the associated British provisions for the specified connection. Publication.

[p3736] R12. ISO 4014:2011, Hexagon head bolts, product grades A and B, dimension table for M20 grade B, minimum width across corners 32.95 mm. See also Böllhoff ISO 4014 product data, dimensions table, M20 row. ISO dimension extract; manufacturer data.

[p3737] Original batch 2

[p3738] Cases C019, C020, C022, C024, C025, C026, C027, C028, C029, C030

[p3739] ACC_Generation_Batch_02_Answers_generation.docx

[p3740] Batch 2 of 5 covering questions 11 to 20 in numerical case order

[p3741] These ten worked solutions cover steel beam connections, column splices and a compression base. The calculated resistances satisfy the stated actions. The bearing splices C025 and C026 need their division plate and flange cover width reconciled with the SCI detailing recommendations. C027 also has a small shortfall against the recommended flange cover width. C026 needs a specified vertical tying action before that separate requirement can be signed off.

[p3742] Calculation basis

[p3743] Use the first-generation BS EN 1993 standards and British National Annex choices implemented in SCI P358, 2014 reprint [R1–R3]. Actions are already design values. No further load factors are applied. Lengths are in mm, forces in kN and moments in kNm unless stated otherwise. All resistance equations below include conversion from N to kN or Nmm to kNm. Displayed values are rounded; calculations retain full precision.

[p3744] Use  and  for steel net section rupture under the UK NA to BS EN 1993-1-1, NA.2.15. Use  for bolts, bearing and ordinary weld resistance under the UK NA to BS EN 1993-1-8, NA.2.2. For the separate accidental tying checks use  as specified in P358, Appendix G explanatory notes and its tying procedures [R1–R3]. These factors are kept distinct throughout.

[p3745] BS EN 10025-2, Table 7, as implemented in P363 Notes 5.2 and P358 Table G.36 [R4, R6], gives S275 plate  for , 265 for , and 255 for ; use  N/mm². The S355 column elements up to 16 mm use ,  N/mm². For fillet welds,  and  when the weaker connected material is S275: BS EN 1993-1-8, 4.5.2, 4.5.3 and Table 4.1 [R2].

[p3746] Adopt normal clearance holes,  for M20 and 26 for M24; ordinary hexagon bolts with threads in the shear plane;  N/mm²;  and 353 mm² respectively. These are the conservative threaded-plane branch of BS EN 1993-1-8, Table 3.4, and P358 Table G.41 [R1, R2].

[p3750] References

[p3751] Clause and printed-page locations are associated with each calculation above. The references below identify the rules and property tables. The calculations are independent developments from those general rules.

[p3752] R1. SCI and BCSA. SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014 reprint. Section 4.7 pp. 83–95; Section 5.5 pp. 113–135; Sections 6.5–6.8 pp. 175–207; Section 7.5 pp. 240–244; Appendix C; Appendix G Table G.11 p. T-48 and material and fastener tables. Publication.

[p3753] R2. BS EN 1993-1-8:2005 and its first-generation UK National Annex. Particularly 3.5 and Tables 3.3–3.4; 3.6.1 and 3.8 for packing and long joints; 4.5 for welds; 6.2.4 for T stubs; 6.2.5 and 6.2.8 for bases; 6.2.7.1(13)–(14) for splices. UK factor selections are implemented explicitly in P358. Standard text.

[p3754] R3. BS EN 1993-1-1:2005 and its first-generation UK National Annex. Table 5.2, 6.2.3–6.2.6, 6.3.1 and UK NA.2.15 for section classification, member and plate resistance, and UK factors. Standard text.

[p3755] R4. SCI and Tata Steel. SCI P363, Steel Building Design Design Data, 2015 reprint. Notes 5.2 and 6; rolled beam properties pp. B-4/B-5 and column properties pp. B-8/B-9. Publication.

[p3756] R5. SCI and BCSA. SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, 2013. Appendix G, p. 163, mathematical approximation to the alpha chart. Publication.

[p3757] R6. BS EN 10025-2, Table 7, minimum yield and tensile strengths for hot rolled S275 and S355 products. Thickness-dependent strengths are tabulated in P358 Table G.36 and explained in P363 Note 5.2. UK standards catalogue.

[p3758] R7. ISO 4014:2011, Hexagon head bolts product grades A and B, M20 dimensional table. Minimum grade B width across corners 32.95 mm. Dimension extract; manufacturer data.

[p3759] R8. BS EN 1991-1-7:2006+A1:2014 and UK National Annex. Annex A.6, vertical tying, as applied by P358 Section 6.5 Check 6 and Section 6.6 Check 8. Eurocode catalogue.

[p3760] R9. BS EN 1992-1-1:2004 and UK National Annex. 2.4.2.4, 3.1.6 and 6.7 for concrete design strength, material factor and concentrated bearing. Implementation for steel bases: P358 Section 7.5 Check 1, p. 241. Eurocode catalogue.

[p3761] Original batch 3

[p3762] Cases C031, C032, C033, C035, C038, C047, C048, C049, C050, C051

[p3763] ACC_Generation_Batch_03_Answers_generation.docx

[p3764] Batch 3 of 5 covering questions 21 to 30 in numerical case order

[p3765] These solutions cover three column bases, two stiffener arrangements and five hollow-section member checks. The specified sizes satisfy the calculations within the stated scope and the explicit detailing assumptions below. C031 and C033 have small bearing margins. C033 requires the stated CHS material assumption; C048 requires continuously welded end sealing plates at least as thick as the RHS wall.

[p3766] Calculation basis

[p3767] Use the first-generation Eurocodes and their British National Annexes, with the general design procedures in SCI P358, P398 and P363 [R1–R5]. The solutions are independently calculated from those rules and section tables. Dimensions are in mm, forces in kN and moments in kNm unless stated otherwise. Equations show the conversions from N and Nmm. Displayed results are rounded; calculations retain full precision.

[p3768] Use  and  N/mm²: BS EN 1993-1-1, 3.2.6 [R1]. Use  under its UK NA.2.15. For welds use  under the UK NA to BS EN 1993-1-8, NA.2.2 [R2]. All specified actions are already ULS design actions except the explicitly unfactored actions in C048 and C049.

[p3769] For S275 plate and rolled products, BS EN 10025-2 Table 7, reproduced in P358 Table G.36 [R3, R6], gives  for , 265 for , 255 for , 245 for , and 235 N/mm² for . Use  N/mm². The hot-finished S355 hollow sections, all with , use  N/mm² under BS EN 10210-1 Table A.3 and P363 Note 5.2 [R5, R7].

[p3770] For the S275 weaker-part fillet welds, use  and , from EN 1993-1-8, 4.5.2, 4.5.3 and Table 4.1 [R2]. The simplified resistance per unit throat area is

[p3772] For C031–C033, follow P358 Section 7.5, Checks 1–4, pp. 241–244 [R3], implementing EN 1993-1-8, 6.2.5 and 6.2.8 [R2]. The supplied bearing parameters are alpha = 1.5 and beta-j = 2/3. The fraction is two thirds. UK concrete values are alpha-cc = 0.85 and gamma-c = 1.5: EN 1992-1-1, 2.4.2.4 and 3.1.6, with its UK NA [R8].

[p3775] The supplied beta-j is used with the grout conditions of EN 1993-1-8, 6.2.5(7). Direct contact transfers axial compression; the base welds are checked for horizontal shear. Anchor tension and the final shear transfer into the foundation are separate from the requested plate-and-weld checks.

[p3776] References

[p3777] Clause, table and printed-page references are attached to the relevant calculations. These sources provide general rules and section/design tables; the numerical solutions above are independent applications of those rules.

[p3778] R1. BS EN 1993-1-1:2005 and its first-generation UK National Annex. Sections 3.2.6, 5.5 and Table 5.2; 6.2.4, 6.2.6, 6.2.8–6.2.10; 6.3.1–6.3.3 and Tables 6.1–6.2; Annex B Tables B.1 and B.3; 7.2.1. UK NA.2.15, NA.2.17–2.18 and NA.2.21 for the factor and stability selections. Standard text.

[p3779] R2. BS EN 1993-1-8:2005 and its first-generation UK National Annex. 4.5.1–4.5.3 and Table 4.1 for fillet welds; 6.2.5 and 6.2.8 for bases; 6.2.7.2 for moment resistance; UK NA.2.2 for weld factor gamma-M2. Standard text.

[p3780] R3. SCI and BCSA. SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014 reprint. Section 7.5, Checks 1–4, pp. 241–244; Figures 7.3–7.4, pp. 239–240; Appendix G Table G.36 for material strengths. Publication.

[p3781] R4. SCI and BCSA. SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, 2013. General design Step 4 for moment summation; Step 6B, pp. 32–33 for compression stiffeners; Step 6D and Figure 2.22, pp. 35–36 for diagonal and Morris stiffeners; Step 7, p. 38 for weld throat criteria. Publication.

[p3782] R5. SCI and Tata Steel. SCI P363, Steel Building Design Design Data, 2015 reprint. Property Tables B-2/B-3, B-8/B-9, B-20 and B-26; material Note 5.2; compression Note 6; RHS bending/LTB Note 8.2.2, p. A-26; hollow-section transverse-force Note 9.2, pp. A-30–A-32. Resistance Tables D-20, D-116, D-155 and D-238. Publication.

[p3783] R6. BS EN 10025-2, Table 7. Minimum yield and tensile strengths for S275 rolled products and plate. The thickness bands used here are also in P358 Table G.36 and P363 Note 5.2. UK standards catalogue.

[p3784] R7. BS EN 10210-1:2006, Table A.3, material strengths for hot-finished S355 hollow sections; BS EN 10210-2:2006, section dimensions and tolerances. Implemented in P363 hot-finished hollow-section tables and Note 5.2. UK standards catalogue.

[p3785] R8. BS EN 1992-1-1:2004 and its first-generation UK National Annex. 2.4.2.4, 3.1.6 and 6.7 for concrete factor, design compressive strength and concentrated bearing. The steel-base application and UK concrete choices are set out in P358 Section 7.5. Eurocode catalogue.

[p3786] R9. BS EN 1990:2002+A1:2005 and its UK National Annex. 6.4.3.2, Equation (6.10), Annex A1 Table A1.2(B), and UK NA.2.2 for the fundamental ULS combination; 6.5.3 and Equation (6.14b) for the characteristic SLS combination. See also SCI P362, Steel Building Design Concise Eurocodes, action-combination guidance. SCI publication.

[p3787] Original batch 4

[p3788] Cases C052, C054, C057, C058, C059, C061, C062, C063, C064, C065

[p3789] ACC_Generation_Batch_04_Answers_generation.docx

[p3790] Batch 4 of 5 covering questions 31 to 40 in numerical case order

[p3791] These ten solutions cover columns, frame stability, beams under torsion, a tension connection and a high-strength chord. The strength and stability checks pass under the explicit load-path and detailing selections stated in each solution. C064 and C065 have small stability margins. C065 applies to the column between the two beam levels; the section would not carry the larger force below both levels at the same 4 m buckling length.

[p3792] Calculation basis

[p3793] Use first-generation Eurocodes with their UK National Annexes. Principal references are EN 1993-1-1 [R1], EN 1993-1-8 [R2], SCI P363 [R3], P385 general design guidance and formulae [R4], P362 [R5], and NCCI SN048b [R6]. Lengths are in mm, forces in kN and moments in kNm, except where a torsion equation expressly uses Nmm. Use ,  N/mm² from EN 1993-1-1, 3.2.6. Rounded table properties are retained consistently.

[p3794] Use  and  under the UK NA to EN 1993-1-1, NA.2.15 [R1]. For bolt shear, bearing, welds and block tearing under EN 1993-1-8 use , UK NA.2.2 [R2]. The distinction between member net-section fracture and connection component resistance is maintained.

[p3795] S275 rolled elements up to 16 mm use fy = 275, and elements over 16 up to 40 mm use fy = 265 N/mm². S355 plate over 16 up to 40 mm uses fy = 345 and fu = 470 N/mm². Hot-finished S355 hollow sections up to 16 mm use fy = 355 N/mm². Use the product-standard strengths under UK NA.2.4, EN 10025-2 and EN 10210-1, as explained in P363 Note 5.2 [R1, R3]. The different S460, S460M and S690 strengths are identified in their individual calculations.

[p3796] For flexural buckling use EN 1993-1-1, 6.3.1, Tables 6.1–6.2 and Equations (6.49)–(6.50) [R1]. The imperfection factor, slenderness, phi, reduction and resistance are shown for each case. For a conservative general-case LTB check on open sections, use 6.3.2.2 and Tables 6.3–6.4, rather than the more favourable modified rolled-section method. Its reduction formula has the same form, with lambda-LT and alpha-LT. Class 1/2 I-sections use plastic moduli; the channel is deliberately checked elastically.

[p3797] Elastic torsion model

[p3798] For open sections use the elastic interaction of St Venant and warping torsion in EN 1993-1-1, 6.2.7(2)–(6), and P385 Sections 2–4 and Appendix C [R1, R4]. End twist is restrained and end warping is free: theta = 0 and theta-double-prime = 0 at both ends. Warping fixity is not credited. The following closed-form solution is used for a point torque Q at x = c, and superposed for multiple torques.

[p3803] Here B is the bimoment in Nmm²; Q and both torsional moments are in Nmm. Differentiating the displayed B gives Tw. For a uniformly distributed torque m, write l = L/2 and u = l/a. The symmetric maximum values and support torque split are

[p3807] These expressions follow the governing equation EIw theta-fourth-derivative − GIt theta-double-prime = m and the stated boundary conditions. P385 Sections 2.1–2.2 give torsional shear tau-t = Tt t/It, warping normal stress sigma-w = B Wn/Iw and warping shear tau-w = Tw Sw/(Iw t) [R4]. Hollow sections use St Venant torsion only, as permitted by EN 1993-1-1, 6.2.7(7).

[p3808] References

[p3809] The calculations use general design rules, analytical formulae and property tables. Printed-page and clause references are given beside the relevant selections. Numerical results are independently developed for the supplied cases.

[p3810] R1. BS EN 1993-1-1:2005 and UK National Annex. 3.2.6; 5.2.1 and Equation (5.2); 5.3.2; Table 5.2; 6.2.1, 6.2.3–6.2.10; 6.3.1 and Tables 6.1–6.2; 6.3.2.2 and Tables 6.3–6.4; 6.3.3 and Annex B Tables B.1/B.3. UK NA.2.4, NA.2.15 and NA.2.17–2.21. Standard.

[p3811] R2. BS EN 1993-1-8:2005 and UK National Annex. 3.5 and Table 3.3 detailing; Table 3.4 bolt shear and bearing; 3.8.1 long joints; 3.10.2 block tearing; 4.5 and Table 4.1 welds; 4.11 long welds; UK NA.2.2 resistance factor. Normal M30 clearance holes and bolt stress areas are the standard EN 1090-2/ISO fastener dimensions used with those rules. Standard.

[p3812] R3. SCI P363, Steel Building Design Design Data, 2015 reprint. Notes 3.4 and 5.2; Note 8.2.2, p. A-26; section Tables B-2/B-3, B-8/B-9, B-20, B-25/B-26, B-42/B-43; resistance Tables D-20, D-110, D-116 and D-236. Publication.

[p3813] R4. SCI P385, Design of Steel Beams in Torsion, 2011. General Sections 2.1–2.3 elastic torsion; 3.1.1–3.1.2 cross-section interaction, pp. 20–23; 3.2 buckling interaction, pp. 23–24; 3.4 serviceability; 4.1–4.2 channels, pp. 27–28; 6.1–6.2 hollow sections; Appendix A Tables A.1–A.3, pp. 51–54; Appendix C general analytical formulae. Publication.

[p3814] R5. SCI P362, Steel Building Design Concise Eurocodes, 2009. Section 6.3.2 for elastic critical moments and bending member checks; 6.3.4, pp. 59–60 for columns in simple construction, 100 mm reaction eccentricity and the 0.83 pinned-base axial-ratio condition. Publication.

[p3815] R6. Access Steel NCCI SN048b-EN-GB, Verification of Columns in Simple Construction A Simplified Interaction Criterion. Section 1, p. 2, and 2.2.1, p. 3, with Tables 2.1–2.2. NCCI.

[p3816] R7. BS EN 1990:2002+A1:2005 and UK National Annex. 6.4.3.2, Expressions (6.10) and (6.10b), Annex A1 Table A1.2(B), UK Table NA.A1.1 for combination factors and xi = 0.925; 6.5.3 for characteristic SLS actions. Steel unit weight is from BS EN 1991-1-1:2002 Annex A Table A.4. See P362 action-combination guidance. SCI guidance.

[p3817] R8. BS EN 1991-3:2006 and UK National Annex. Annex A, A.2.2 and Table A.1; UK NA.2.6, unfavourable permanent and variable crane-action factors 1.35. Standard.

[p3818] R9. BS EN 1993-6:2007. Annex A Equation (A.1) combined bending and torsion stability; 7.3 and Tables 7.1(a) and 7.2(a) horizontal rail and vertical runway-beam deformations. Standard.

[p3819] R10. BS EN 1993-1-12:2007. 2.1, Table 1 for S690 strength and additional rule to EN 1993-1-1 Table 6.2 applying the S460 buckling selections to grades up to S700. Standard.

[p3820] R11. Product strengths: BS EN 10025-4 S460M, fy = 440 N/mm² for 16 < t ≤ 40 mm, ArcelorMittal mechanical-property table. BS EN 10219-1 S460MH, fy = 460 and fu = 530 N/mm², Mannesmann mechanical-property table.

[p3821] Original batch 5

[p3822] Cases C075, C076, C078, C085, C086, C088, C091, C094, C095, C096

[p3823] ACC_Generation_Batch_05_Answers_generation.docx

[p3824] Batch 5 of 5 covering questions 41 to 50 in numerical case order

[p3825] These solutions complete the final ten generation-level tasks. They develop effective sections, member stability and connection resistances using the specified first-generation design basis. C078 exceeds the adopted compression and bending interaction limit. C094 has a nominal component resistance of 251.2 kN, but its flared gusset does not satisfy the Third Edition manual’s recommended maximum edge distances. The other conclusions are stated with the relevant load and detailing selections.

[p3826] Calculation basis

[p3827] Carbon-steel and cold-formed checks use EN 1993-1-1:2005 [R1], EN 1993-1-3:2006 [R2], EN 1993-1-5:2006 [R3] and EN 1993-1-8:2005 [R4]. The British basis is retained where required by the prompt. The stainless solutions use the Design Manual for Structural Stainless Steel, Third Edition, 2006, Part I Recommendations [R5]. Its equation numbers and material factors are retained. C096 expressly uses the 2004 draft interaction provisions identified in its calculation, rather than substituting second-generation rules.

[p3828] Unless identified otherwise, lengths are in mm, stresses in N/mm², forces in kN and moments in kNm. Carbon steel uses E = 210000 and G = 81000 N/mm², EN 1993-1-1, 3.2.6; the cold-formed questions also prescribe these values. Stainless steel uses E = 200000 and Poisson ratio 0.3, hence G = 76923.08 N/mm², Third Edition 3.2.4. No enhancement from cold forming or strain hardening is credited.

[p3829] For C075, C076 and C078 use the supplied gamma-M0 = gamma-M1 = 1.0 and basic yield strength 350 N/mm². For C086 use the UK values gamma-M0 = gamma-M1 = 1.0, EN 1993-1-1 UK NA.2.15. C085 and C088 use the EN recommended values 1.0 for these factors; C085 net fracture and welds use gamma-M2 = 1.25. Stainless checks use gamma-M0 = gamma-M1 = 1.10 and gamma-M2 = 1.25, Third Edition Table 2.1. These factors are not interchanged between materials.

[p3830] For carbon-steel member buckling use EN 1993-1-1, 6.3.1 and Equations (6.49)–(6.50). The general LTB route is 6.3.2.2. In each case, the applicable curve, slenderness and reduction factor are calculated explicitly. Stainless buckling instead uses Third Edition Equations (5.2)–(5.5) and Table 5.1, including its different limiting slenderness lambda-zero.

[p3833] Engineering selections needed to close a load path or interpret a dimension are stated beside the affected check. Numerical rounding is applied only for presentation; calculations retain unrounded values. The case identifiers preserve the numbering in the supplied question files.

[p3834] Cold formed effective section method

[p3835] 1 Geometry and rounded corners

[p3836] For C075, C076 and C078 use the thin-wall, intersection-of-midline idealisation with the rounded-corner corrections permitted by EN 1993-1-3, 5.1(4)–(5), Equations (5.1a)–(5.1d) [R2]. The supplied h, b and c are outside dimensions. Let z = 0 at mid-depth and x = 0 on the web midline. The wider flange of C075 is the upper compression flange. The notional lengths used in this approximation are

[p3840] There are four 90 degree bends. The same corner approximation is retained for the final effective section, as allowed by 5.1(5). This route deliberately retains the larger intersection widths for plate slenderness. It does not treat rounded corners as extra fully effective material. Sheet-thickness cubed contributions to bending inertia are negligible in these thin-wall section sums.

[p3841] A strip from (x1,z1) to (x2,z2), length l and thickness t, contributes A = tl, x-bar = (x1+x2)/2 and z-bar = (z1+z2)/2. The following expressions give the complete summation rule used for all gross and effective properties. Thus the listed lengths, thicknesses and centroids permit independent reproduction.

[p3846] 2 Local and distortional buckling

[p3847] EN 1993-1-3, 5.5.2, refers local plate buckling to EN 1993-1-5, 4.4 and Tables 4.1–4.2 [R2, R3]. The uniform compression flange uses k-sigma = 4, with half of its effective width at each edge. The single lip uses the outstand reduction, with the special k-sigma from EN 1993-1-3, 5.5.3.2(5), Equation (5.13).

[p3854] The effective edge stiffener comprises be2 of flange plus the effective lip ce. Let s = be2+ce and apply the same corner approximation to its one bend: delta-s = 0.43r/s. With the flange at local z = 0, the centroid of this L-shaped part is z-s = −ce²/(2s). Its sharp inertia is t ce³/3 − ts z-s². Its horizontal centroid arm from the web is b-arm = [be2(B−be2/2)+ce B]/s.

[p3857] This is EN 1993-1-3 Equation (5.10b): kf = 1 for symmetric uniform compression and kf = 0 when the opposite flange is in tension. The two stages are calculated separately in C078. Use Equations (5.15), (5.12) and (5.17) for the stiffener stress, reduction and effective thickness. The optional refinement of the distortional reduction is omitted, as expressly permitted by 5.5.3.2(3); the first reduction is retained conservatively.

[p3861] References

[p3862] The calculations use general rules, material tables, section-property tables and independent section or stability calculations. References identify the edition and the local clause, table or equation used. The stainless reference below is Part I Recommendations.

[p3863] R1. BS EN 1993-1-1:2005 and UK National Annex. Sections 3.2.6, 5.5 and Table 5.2; 6.2.2–6.2.8; 6.3.1–6.3.2 and Tables 6.1–6.4. UK NA.2.4 and NA.2.15; EN 10025-2 Table 7 for the S355 product strength. Standard.

[p3864] R2. BS EN 1993-1-3:2006. Section 5.1 and Equations (5.1a)–(5.1d); 5.2 and Table 5.1; 5.5.2–5.5.3, Equations (5.10b), (5.12)–(5.17); 6.1.3, 6.1.4, 6.1.9; 6.2.2–6.2.5 and Table 6.3, Equation (6.36). Standard.

[p3865] R3. EN 1993-1-5:2006. Section 4.4, Equation (4.2), Equation (4.3), Tables 4.1–4.2 for local plate effective widths. Standard.

[p3866] R4. EN 1993-1-8:2005. Tables 3.3–3.4 and 3.8; 3.8.1, 3.10.2–3.10.3; 4.5.2–4.5.3, Table 4.1, 4.11 and 4.13. Standard.

[p3867] R5. Euro Inox and SCI, Design Manual for Structural Stainless Steel, Third Edition, 2006, Part I Recommendations. Tables 2.1, 3.1 and 3.3; 3.2.4; Tables 4.2–4.4, Equations (4.1)–(4.2), (4.22)–(4.29); 5.3 and Table 5.1, Equations (5.2)–(5.7); 5.4.3–5.4.5, Equations (5.12)–(5.37); 6.2 and 6.4, Tables 6.2–6.3. Part I in the published manual.

[p3868] R6. SCI P363, Steel Building Design Design Data, 2015 reprint. Equal-angle area and centroid properties, Table B-47. Property tables.

[p3869] R7. NCCI SN003b-EN-EU, Elastic critical moment for lateral torsional buckling. Section 2, elastic formulation and load-height sign; Section 3, UDL coefficients and end restraints. NCCI.

[p3870] R8. EN 1990:2002 and applicable UK NA, 6.4.3.2, Expression (6.10), Annex A1. EN 1991-1-1:2002, Annex A Table A.4 for steel unit weight. The questions specify action factors 1.35 and 1.50 for the cold-formed cases.

[p3871] R9. ArcelorMittal European Sections, Sections and Merchant Bars catalogue. IPE 450 dimensional and property rows, PDF pages 76–77; HE 340 B rows, PDF pages 84–85. The property-table scale factors are 10⁴ mm⁴ for Iy, Iz and It, 10³ mm³ for section moduli, and 10⁹ mm⁶ for Iw. Manufacturer tables.

[p3872] R10. prEN 1993-1-5:2004, Plated structural elements. Equations (4.14), (6.14) and (7.2), retained for the C096 design basis. Their effective-section, transverse-force and combined interaction definitions are written explicitly in the calculation.

[p3873] New24 batch 1

[p3874] Cases C002, C040, C087, C089, C101, C102, C103, C104, C093, C105

[p3875] ACC_New24_Generation_Batch_01_Answers.docx

[p3876] Batch 1 Questions 1 to 10

[p3877] This document answers the first ten prompts in ACC_New24_Generation_Level_Task_Prompts.docx, in their supplied order. The calculations use the first-generation Eurocodes and the national basis requested by each prompt. Material presets and stated restraints are retained. Numerical results are independently calculated from the supplied data and general design rules.

[p3878] Conclusions apply to the component and member models developed below. Where an input is not supplied, the adopted engineering interpretation is stated at the calculation that uses it. The remaining fourteen prompts are outside this batch.

[p3879] Calculation basis

[p3880] Units and material choices

[p3881] Dimensions are in mm, stresses in N/mm², forces in kN and moments in kNm unless another unit is shown. Calculations retain unrounded values internally. No additional action factor is applied to an action already identified as a design value.

[p3882] For British cases C002, C040, C102, C104 and C105, use the UK National Annex choices. Carbon steel yield strengths follow the thickness bands in BS EN 10025-2 Table 7, as required by BS EN 1993-1-1 NA.2.4 and reproduced in SCI P362 Table 4.1: S275 has 275, 265 and 255 MPa for thicknesses up to 16, 40 and 63 mm respectively; corresponding S355 strengths are 355, 345 and 335 MPa. Use minimum ultimate strengths 410 MPa for S275 and 470 MPa for S355. [R1, R6]

[p3883] For C087 and C089, where no National Annex is specified, use EN recommended values, including the simplified EN 1993-1-1 Table 3.1 strength basis of 355 MPa for the relevant S355 elements. Use E = 210000 MPa, G = 81000 MPa and resistance factors γM0 = γM1 = 1.0 for these carbon steel member checks. [R1, 3.2.1, 3.2.6 and 6.1]

[p3884] For British connection cases use γM0 = 1.0 and γM2 = 1.25 for bolts and welds, from BS EN 1993-1-8 Table 2.1 and its UK NA.2.2. For concrete use αcc = 0.85 and γC = 1.5, so fcd = 0.85fck/1.5, following BS EN 1992-1-1 3.1.6 and its UK NA. [R2, R7]

[p3885] For stainless cases C101, C103 and C093, use the Design Manual for Structural Stainless Steel third edition, Part I. Its Table 2.1 gives γM0 = γM1 = 1.1 and γM2 = 1.25. Grade 1.4401 hot rolled material has fy = 220 MPa and fu = 530 MPa from Table 3.1, with E = 200000 MPa and Poisson ratio 0.30. The fatigue resistance factor is selected separately in C103. No cold working enhancement is taken. [R8]

[p3886] Buckling reduction equation

[p3887] Unless a modified curve is specifically identified, the carbon steel member reduction uses EN 1993-1-1 6.3.1.2 or 6.3.2.2:

[p3889] Curve selections, effective lengths, section properties and resistance factors are identified in each solution. A statement that a check passes means that its calculated demand does not exceed the resistance for that model.

[p3890] Elastic critical moment model

[p3891] C087 and C089 have specified nonuniform moment diagrams. Their elastic critical moments are calculated directly, using the general buckling-analysis route allowed by NCCI SN003b Section 1 and EN 1993-1-1 6.3.2.2(2). The method includes weak-axis bending, Saint-Venant torsion, warping and any destabilizing transverse load height. [R1, R5]

[p3892] Use fork restraints at each segment end: lateral displacement v and twist θ are zero; warping and minor-axis end rotation are free. Thus k = kw = 1.0. For C089 this treats each stated braced section as an effective torsional restraint, which is the adopted segment interpretation; the restraint connections must provide that function.

[p3893] Expand each field in sine functions, with x measured along a segment of length L:

[p3895] The elastic matrix is diagonal in each field:

[p3897] For a reference moment diagram M0(x) and transverse point loads Pj at xj, the geometric terms used are:

[p3900] The negative T term represents a downward load acting above the shear centre and moving laterally with the beam. Loads applied at a braced section have θ = 0 there and make no load-height contribution. End moments enter M0(x).

[p3902] The lowest positive load multiplier is obtained by a symmetric eigenvalue solution after diagonal scaling of the elastic matrix. Integration uses 100 Gauss points in each linear part of the moment diagram. The final calculations use 48 sine terms per field. For uniform moment and zero load height the formulation recovers the closed-form fork-supported result:

[p3904] The critical moments below are independently calculated elastic eigenvalues, rather than supplied software responses or benchmark answer values.

[p3905] References

[p3906] The references below support general rules, properties and national selections. Case-specific worked answers and benchmark solution examples are not used as calculation inputs.

[p3907] R1 EN 1993-1-1:2005, including first-generation amendments/corrigenda where relevant, Eurocode 3 Part 1-1. Sections 3.2, 5.2, 5.5, 6.2, 6.3 and Annex B. For British cases, BS EN 1993-1-1 and its UK National Annex, particularly NA.2.4 and NA.2.17. Standard text: https://people.fsv.cvut.cz/machacek/PomuckyE/Eurocode-%281993-1-1%29.pdf

[p3908] R2 BS EN 1993-1-8:2005 and its UK National Annex. Tables 2.1, 3.1, 3.4, 4.1, 6.2, 6.4 and 6.6; Sections 4.5, 4.11, 6.2.4–6.2.6 and 6.2.8. Standard text: https://www.phd.eng.br/wp-content/uploads/2015/12/en.1993.1.8.2005-1.pdf

[p3909] R3 SCI P363, Steel Building Design Design Data, updated 2013. Universal beam and column dimension and property tables, and bolt tensile stress areas. Only properties and general explanatory data are used. https://www.steelconstruction.info/images/b/b7/SCI_P363.pdf

[p3910] R4 SCI P360, Stability of Steel Beams and Columns, 2011. General guidance Sections 2.2 and 3.4.2, especially Equations (3.1), (3.2) and (3.5). Appendix worked examples are excluded. https://www.steelconstruction.info/images/0/0e/Sci_p360.pdf

[p3911] R5 NCCI SN003b-EN-EU, Elastic Critical Moment for Lateral Torsional Buckling. Sections 1–3, Equation (1) and Table 3.2. https://www.steelconstruction.info/images/0/0f/SN003b.pdf

[p3912] R6 SCI P362, Steel Building Design Concise Eurocodes, 2009, Section 4.1 and Table 4.1 for the UK material-strength basis. BS EN 10025-2:2004, Tables 7 and 9, for material strengths and impact qualities. https://www.steelconstruction.info/images/6/6a/SCI_P362.pdf

[p3913] R7 BS EN 1992-1-1:2004 and UK National Annex, 3.1.6 for fcd and 6.7 Equation (6.63) for partially loaded bearing areas. The foundation area ratio is supplied by the prompts; the concrete design and dispersion assumptions are stated in the relevant solutions.

[p3914] R8 Design Manual for Structural Stainless Steel, Third Edition, 2006, Part I Recommendations. Tables 2.1, 3.1, 4.2–4.4 and 5.1; Sections 4.4, 4.6, 4.7, 5.3, 5.5, 6.4 and 8. Worked examples in Part II are excluded. https://www.edelstahl-rostfrei.de/fileadmin/user_upload/ISER/downloads/Recommend_EN.pdf

[p3915] R9 ArcelorMittal, Sections Product Range, IPE dimensions and section-property tables. https://sections.arcelormittal.com/repository2/Sections/5_1_2_ArcelorMittal_ES_EN_IT_web.pdf

[p3916] R10 BS EN 1993-1-10:2005 and UK National Annex, especially 2.2, NA.2.1.1 and Table NA.1; PD 6695-1-10:2009, 2.2 and Table 3. General explanations and table values are verified through SCI ED007, Selection of Steel Sub-grade in Accordance with the Eurocodes, Sections 1.3–3 and Appendices B–C. Its worked examples are excluded. https://steelconstruction.info/images/1/11/ED007-D07.pdf

[p3917] R11 SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014 reprint. General design procedure, Section 4.5 Check 6, printed page 19, for local stability at a beam notch. Worked examples are excluded. https://www.steelconstruction.info/images/a/a9/SCI_P358.pdf

[p3918] R12 EN 1993-1-5:2006, Eurocode 3 Part 1-5 Plated Structural Elements. Section 4.4 and Table 4.1 for effective compression widths; Section 5 for the shear-buckling screening basis. https://people.fsv.cvut.cz/machacek/PomuckyE/Plated%20structural%20elements%20%281993-1-5%29.pdf

[p3919] R13 EN 1993-1-9:2005, Eurocode 3 Part 1-9 Fatigue. Sections 1.1, 3, 4, 6.4, 7 and 8; Tables 3.1, 4.2 and 8.7; Annex A. https://phd.eng.br/wp-content/uploads/2015/12/en.1993.1.9.2005-1.pdf

[p3920] R14 SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, 2013. General column-base procedure, Section 5.7 Step 3 and Table 5.3, for single-row base-plate T-stub yield lines. Appendix worked examples are excluded. https://steelconstruction.info/images/5/5d/SCI_P398.pdf

[p3921] New24 batch 2

[p3922] Cases C106, C016, C046, C066, C107, C097, C055, C008, C006, C080

[p3923] ACC_New24_Generation_Batch_02_Answers.docx

[p3924] English worked solutions · Questions 11–20 · First-generation Eurocodes

[p3925] This batch follows the supplied ACC_New24_Generation_Level_Task_Prompts file. Actions described as design actions are not factored again. Dimensions are in mm and stresses in N/mm² unless stated otherwise. Calculations retain unrounded values. References identify general rules and property tables; case-specific worked answers are not used.

[p3926] References

[p3927] BS EN 1990 and UK NA: fundamental combinations, 6.4.3.2, equations (6.10)/(6.10a)/(6.10b), and Annex A1 combination factors.

[p3928] BS EN 1993-1-1:2005 and UK NA: Table 5.2; 6.2; 6.3.1; 6.3.2.2/6.3.2.3; Tables 6.2/6.4/6.5. General standard text.

[p3929] BS EN 1993-1-8:2005 and UK NA: Tables 3.3/3.4; 3.10.2; 4.5.3; Table 4.1; 6.2.4/Table 6.2; 6.2.7.1. General standard text.

[p3930] SCI P363, Steel Building Design: Design Data, 2015 reprint. General Notes 3/8/11; UKB/UKC/UKT and hot-finished SHS properties; corresponding resistance tables. Publication.

[p3931] SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3. General Sections 4.1–4.5, 6.1–6.3 and Tables G.1–G.4. Publication.

[p3932] EN 1993-1-5:2006: 3.1–3.3, 4.3(6), 4.4, 5.3, 7.1, 8(1), Tables 3.1/4.1/4.2/5.1. General standard text.

[p3933] Euro Inox / SCI, Design Manual for Structural Stainless Steel, third edition, 2006. General Part I and Appendices B/C, including Tables 2.1/4.2/5.1/7.1/7.3/C.1. Manual.

[p3934] EN 1993-1-2:2005: 2.3, Table 3.1, 3.4.1.2, 4.2.2, 4.2.3.2, 4.2.4, 4.2.5.1/4.2.5.2 and Annex C Tables C.1/C.2. General standard text.

[p3935] EN 1991-1-2:2002, 3.1/3.2.1: net heat flux and standard gas-temperature curve. EN 1991-1-7/UK NA, A.6: vertical ties. Explicit supplied presets take precedence where identified.

[p3936] SCI ED007, Steel Sub-grade Selection to the Eurocodes, general Section 2 and Appendix A Table A.1; PD 6695-1-10 / UK NA to EN 1993-1-10. Guidance.

[p3937] EN 10025-2 / EN 10025-3 / EN 10210-1 / EN 10210-2: thickness-dependent strengths, qualities and hollow-section properties. ArcelorMittal S460N strength data.

[p3938] NCCI SN003b, Elastic critical moment for lateral torsional buckling: general equation and load coefficients. NCCI.

[p3939] ArcelorMittal Sections and Merchant Bars, HE 340 B dimensions/properties. Section tables.

[p3940] EN 1993-1-3:2006, 5.4, equation (5.3a): flange curling. General standard text.

[p3941] New24 batch 3

[p3942] Cases C003, C090, C079, C108

[p3943] ACC_New24_Generation_Batch_03_Answers.docx

[p3944] English worked solutions · Questions 21–24 · Final four questions

[p3945] This document completes the 24-question Generation Level prompt file. It follows the source order and retains its specified actions, geometry, restraints and parameter presets. Calculations use first-generation Eurocodes, with the national basis identified separately for each case. Forces described as design actions are not factored again. Values displayed are rounded; calculations retain additional precision.

[p3946] The solutions use general standards, guidance and section-property tables, with independent calculations. References are associated with the relevant equations and selections. Assumptions needed to interpret incomplete analytical information are stated explicitly.

[p3947] References

[p3948] BS EN 1993-1-1:2005 and its UK National Annex where specified. Clause 5.3.3, equations (5.12)–(5.14); Table 5.2; 6.2.9.1; 6.3.1; 6.3.2.3/Tables 6.5–6.6; 6.3.3/Annex B Tables B.1–B.3. General standard text.

[p3949] BS EN 1993-1-8:2005 and UK NA. Table 3.3 detailing; Table 3.4 bearing/shear; 3.6.1(12) packing; 3.8/Figure 3.7 long joints; 6.2.7.1(13) non-bearing splice minima. General standard text.

[p3950] SCI P363, Steel Building Design: Design Data, 2015 reprint. UKB/UKC dimensions and properties, material-strength and ordinary bolt tables. Publication.

[p3951] SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3. General Section 6.6, Checks 1–8, printed pages 184–196. General procedures only; worked examples are not used. Publication.

[p3952] ArcelorMittal Sections and Merchant Bars. HE 320 B and HE 340 B dimension/property tables, including torsion/warping and exposed-contour data. Section tables.

[p3953] EN 1993-1-2:2005. Clauses 2.2, 3.4.1.2, 4.2.5.1–4.2.5.2; equations (4.25)–(4.27); Tables 4.2/4.3. General standard text.

[p3954] EN 1991-1-2:2002. Clauses 3.1 and 3.2.1: convection/radiation heat flux and the standard temperature-time curve. EN 1991-1-7 with UK NA, Annex A.6: vertical tying provisions.

[p3955] EN 10025-2 and relevant British material guidance: thickness-dependent S355 yield strengths and ultimate strengths. Explicit prompt material presets take precedence in C090.

[p3956] Connection cases

[p3957] Cases C039, C041, C110, C111, C112, C114, C115, C116, C117, C118, C119, C121, C122, C123, C124

[p3958] connection 15 generation response gpt.docx

[p3959] English calculation report

[p3960] This report assesses the fifteen fixed details against their stated actions and component scopes. The calculations retain the supplied dimensions and load models, identify the governing equations and reference clauses, and distinguish a numerical component pass from a conclusion that still depends on an unresolved detail.

[p3961] C041 is not verified by the adopted welded-joint component model, and C112 fails its governing elastic first-yield check. C124 does not qualify for full supplementary-plate credit; a conservative resistance without that credit is established. Other scope and applicability limits are stated in the corresponding answers.

[p3962] Units are N, mm and N/mm² in substitutions unless explicitly stated. Quoted section properties identify their particular standard table because nominal root radii can differ between product ranges. ULS means ultimate limit state and SLS means serviceability limit state. Each numbered answer follows its original Required Checks headings and sequence.

[p3963] Reference texts and property tables

[p3964] The cited clauses refer to first-generation standards. Technical expressions are applied to the supplied details through independent numerical calculations. SCI references are to generic design procedures, not worked-example solutions.

[p3965] 1. EN 1993 Part 1 1 General rules and rules for buildings 2005

[p3966] 2. EN 1993 Part 1 8 Design of joints 2005 with corrigenda

[p3967] 3. EN 1993 Part 1 5 Plated structural elements 2006

[p3968] 4. EN 10025 Part 2 Product material strengths 2004 Table 7

[p3969] 5. SCI P363 Steel Building Design Design Data 2015

[p3970] 6. British Steel Universal Beams and Columns Dimensions and Properties

[p3971] 7. SCI P358 Simple Joints Generic fin plate procedures Section 5

[p3972] 8. SCI P398 Moment Resisting Joints Generic procedures Sections 2 to 4

[p3973] 9. Singapore National Annex to SS EN 1993 Part 1 8 Official standard identity

[p3974] 10. Singapore National Annex to SS EN 1993 Part 1 8 Standard text reproduction

[p3975] 11. Singapore National Annex to SS EN 1993 Part 1 1 Official preview

[p3976] 12. Singapore National Annex to SS EN 1993 Part 1 1 Amendment 1 2019

[p3977] 13. Singapore National Annex to SS EN 1993 Part 1 5 NA 2 4 Official preview

[p3978] 14. SCI P432 Welding material matching guidance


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


Dimension | Value in mm | Gross property | Value

 | 306.6 |  | 5,870 mm²

 | 165.7 |  | 99,000,000 mm⁴

 | 6.7 |  | 8,960,000 mm⁴

 | 11.8 |  | 646,000 mm³

 | 8.9 |  | 720,000 mm³

 | 265.2 |  | 166,000 mm³

 | 70.60 |  | 222,000 mm⁴

 | 283.0 |  | 195,000,000,000 mm⁶


Table 3


Dimension | Value in mm | Gross property | Value

 | 533.1 |  | 11,700 mm²

 | 209.3 |  | 552,000,000 mm⁴

 | 10.1 |  | 23,900,000 mm⁴

 | 15.6 |  | 2,070,000 mm³

 | 12.7 |  | 2,360,000 mm³

 | 476.5 |  | 355,000 mm³

 | 86.90 |  | 757,000 mm⁴

 | 501.9 |  | 1,600,000,000,000 mm⁶


Table 4


Dimension | Value in mm | Gross property | Value

 | 460 |  | 10,400 mm²

 | 191.3 |  | 371,000,000 mm⁴

 | 9.9 |  | 18,700,000 mm⁴

 | 16 |  | 1,610,000 mm³

 | 10.2 |  | 1,830,000 mm³

 | 407.6 |  | 304,000 mm³

 | 80.50 |  | 692,000 mm⁴

 | 428.0 |  | 922,000,000,000 mm⁶


Table 5


Dimension | Value in mm | Gross property | Value

 | 260.3 |  | 11,300 mm²

 | 256.3 |  | 143,000,000 mm⁴

 | 10.3 |  | 48,600,000 mm⁴

 | 17.3 |  | 1,100,000 mm³

 | 12.7 |  | 1,220,000 mm³

 | 200.3 |  | 575,000 mm³

 | 110.30 |  | 1,020,000 mm⁴

 | 225.7 |  | 717,000,000,000 mm⁶


Table 6


Dimension | Value in mm | Gross property | Value

 | 355.6 |  | 16,400 mm²

 | 368.6 |  | 402,000,000 mm⁴

 | 10.4 |  | 146,000,000 mm⁴

 | 17.5 |  | 2,260,000 mm³

 | 15.2 |  | 2,480,000 mm³

 | 290.2 |  | 1,200,000 mm³

 | 163.90 |  | 1,530,000 mm⁴

 | 320.6 |  | 4,180,000,000,000 mm⁶


Table 7


Dimension | Value in mm | Gross property | Value

 | 307.9 |  | 12,300 mm²

 | 305.3 |  | 222,000,000 mm⁴

 | 9.9 |  | 73,100,000 mm⁴

 | 15.4 |  | 1,450,000 mm³

 | 15.2 |  | 1,590,000 mm³

 | 246.7 |  | 726,000 mm³

 | 132.50 |  | 912,000 mm⁴

 | 277.1 |  | 1,560,000,000,000 mm⁶


Table 8


Dimension | Value in mm | Gross property | Value

 | 203.2 |  | 5,870 mm²

 | 203.6 |  | 45,700,000 mm⁴

 | 7.2 |  | 15,500,000 mm⁴

 | 11 |  | 450,000 mm³

 | 10.2 |  | 497,000 mm³

 | 160.8 |  | 231,000 mm³

 | 88.00 |  | 222,000 mm⁴

 | 181.2 |  | 143,000,000,000 mm⁶


Table 9


Dimension | Value in mm | Gross property | Value

 | 453.4 |  | 8,550 mm²

 | 189.9 |  | 294,000,000 mm⁴

 | 8.5 |  | 14,500,000 mm⁴

 | 12.7 |  | 1,300,000 mm³

 | 10.2 |  | 1,470,000 mm³

 | 407.6 |  | 237,000 mm³

 | 80.50 |  | 371,000 mm⁴

 | 428.0 |  | 705,000,000,000 mm⁶


Table 10


Dimension | Value in mm | Gross property | Value

 | 203.2 |  | 5,870 mm²

 | 203.6 |  | 45,700,000 mm⁴

 | 7.2 |  | 15,500,000 mm⁴

 | 11 |  | 450,000 mm³

 | 10.2 |  | 497,000 mm³

 | 160.8 |  | 231,000 mm³

 | 88.00 |  | 222,000 mm⁴

 | 181.2 |  | 143,000,000,000 mm⁶


Table 11


Component |  |  |  |  | 

Fin plate | 1440.0 | 780.0 | 660.569 | 706.739 | 677.618

Beam web | 1368.0 | 551.0 | 597.374 | 656.319 | 643.737


Table 12


Property | Left | Right

Beam | 406 × 178 × 74 | 533 × 210 × 92

Plate width and thickness | 100 × 10 | 160 × 10

Plate height | 290 | 360

Bolt rows and lines | 4 and 1 | 5 and 2

Total bolts | 4 | 10

Vertical pitch | 70 | 70

Transverse pitch | Not applicable | 60

Plate outer edge distances | 40 vertical and 50 horizontal | 40 vertical and 50 horizontal

Beam web thickness | 9.5 | 10.1

Bolt group eccentricity  | 50 | 80


Table 13


Bearing component |  kN |  kN | Group shear resistance kN

Left plate | 99.394 | 124.242 | 327.892

Left web | 94.424 | 94.424 | 286.769

Right plate | 84.214 | 108.091 | 572.477

Right web | 85.056 | 100.388 | 562.626


Table 14


Shear check | Left kN | Right kN

Plate gross shear | 362.549 | 450.060

Plate net shear | 434.692 | 537.985

Plate block tearing | 347.356 | 494.385

Beam gross shear | 664.363 | 908.750

Beam net shear | 720.556 | 992.613


Table 15


Component |  |  |  |  | 

Left plate | 1440.0 | 780.0 | 660.569 | 706.739 | 677.618

Left web | 1368.0 | 551.0 | 597.374 | 656.319 | 643.737

Right plate | 1920.0 | 1540.0 | 960.144 | 945.981 | 838.636

Right web | 1939.2 | 1353.4 | 937.674 | 939.405 | 847.023


Table 16


Property | Value | Unit

A | 11500 | mm²

Iy | 88.80 × 10⁶ | mm⁴

Iz | 38.70 × 10⁶ | mm⁴

Wel,y | 710000 | mm³

Wpl,y | 906000 | mm³

Wel,z / Wpl,z | 516000 / 625000 | mm³

Torsion constant It | 88.70 × 10⁶ | mm⁴


Table 17


Check | C1 | C2 | Resistance with b1 = 75

End bearing | 364 kN | 11.4 kN/mm | 364 + 75(11.4) = 1219 kN

Continuous bearing at mid-span | 909 kN | 11.4 kN/mm | 909 + 75(11.4) = 1764 kN

Buckling without flange plate | 1210 kN | 4.82 kN/mm | 1210 + 75(4.82) = 1571.5 kN


Table 18


Level | Wind tributary height m | Wind kN | Imperfection kN | Gravity allocated to bay kN

First floor | 4.75 | 178.125 | 14.2128 | 2842.560

Second floor | 4.50 | 168.750 | 14.2128 | 2842.560

Third floor | 4.50 | 168.750 | 14.2128 | 2842.560

Roof | 2.25 | 84.375 | 2.7972 | 559.440

Base strip | 2.50 | 93.750 | 0 | 0


Table 19


Storey | h mm | Drift mm | HEd kN | VEd kN | alpha cr

1 | 5000 | 10.2 | 645.4356 | 9087.120 | 34.8174

2 | 4500 | 10.7 | 453.0978 | 6244.560 | 30.5154

3 | 4500 | 10.2 | 270.1350 | 3402.000 | 35.0315

4 | 4500 | 8.9 | 87.1722 | 559.440 | 78.7856


Table 20


Deflection at its maximum | Left wheel mm | Right wheel mm | UDL mm | Total mm

Vertical at x = 3772.5 mm | 2.377053 | 1.434122 | 0.472571 | 4.283746

Horizontal at x = 3774.75 mm | 3.260386 | 1.967586 | 0 | 5.227972


Table 21


Quantity | Sharp model | With corner correction

A mm² | 255.514 | 250.560

Iy mm⁴ | 856435.775 | 823228.617

Iz mm⁴ | 70364.073 | 67635.799

Iyz mm⁴ | 19285.867 | 18538.083


Table 22


Stiffener quantity | Numerical result

delta s | 0.0425115

As mm² | 27.89253

z s mm | -2.68876

Is mm⁴ | 417.62531

b arm mm | 40.95304

K N/mm² | 0.1601849


Table 23


Iteration | psi | rho web | Centroid z mm

1 | -0.8649228 | 0.6255166 | -11.749754

2 | -0.7276043 | 0.5788820 | -12.786294

13 | -0.7036158 | 0.5709782 | -12.964515


Table 24


Effective quantity | Value

A mm² | 192.23892

Centroid x mm | 11.64909

Centroid z mm | -12.96452

Iy mm⁴ | 627317.482

Iz mm⁴ | 49698.526

Iyz mm⁴ | -1454.489

W top mm³ | 7131.4834

W bottom mm³ | 10112.2363


Table 25


Quantity | Sharp model | With corner correction

A mm² | 592.435 | 580.464

Iy mm⁴ | 1938983.225 | 1860622.061

Iz mm⁴ | 191557.132 | 183815.631

Iyz mm⁴ | -0.000 | -0.000


Table 26


Stiffener quantity | Numerical result

delta s | 0.0389030

As mm² | 36.96849

z s mm | -3.13541

Is mm⁴ | 720.47145

b arm mm | 33.54490

K N/mm² | 0.3116274


Table 27


Effective quantity | Value

A mm² | 313.93260

Iy mm⁴ | 1471584.376

Iz mm⁴ | 141716.702

Centroid shift and Iyz | 0 by double symmetry


Table 28


Quantity | Sharp model | With corner correction

A mm² | 3517.427 | 3486.880

Iy mm⁴ | 62866309.915 | 61774381.279

Iz mm⁴ | 6306690.924 | 6197149.639

Iyz mm⁴ | -0.000 | -0.000


Table 29


Stiffener quantity | Numerical result

delta s | 0.0167611

As mm² | 223.99415

z s mm | -6.05136

Is mm⁴ | 19046.53725

b arm mm | 79.02679

K N/mm² | 0.3995695


Table 30


Compression property | Result

Aeff N mm² | 1964.17892

Iy eff N mm⁴ | 50271696.014

Iz eff N mm⁴ | 4765750.756

Centroid shift mm | 0 by double symmetry


Table 31


Iteration | psi | rho web | Centroid z mm

1 | -0.9526108 | 0.8445955 | -9.409198

2 | -0.8971274 | 0.8194083 | -10.331502

14 | -0.8856491 | 0.8142541 | -10.522723


Table 32


Effective quantity | Value

A mm² | 3200.76037

Centroid z mm | -10.52272

Iy mm⁴ | 57166445.702

W top mm³ | 308137.1643

W bottom mm³ | 347564.3971


Table 33


Mode | alpha | lambda | Phi | chi | Nb Rd kN

y | 0.21 | 0.293103 | 0.552731 | 0.979099 | 673.09388

z | 0.34 | 0.925399 | 1.051499 | 0.644834 | 443.29924

T | 0.34 | 0.707648 | 0.836683 | 0.779373 | 535.78992


Table 34


Sine terms per field | alpha cr | Mcr kNm

4 | 1.28954279 | 134.327373

8 | 1.28849461 | 134.218189

16 | 1.28845750 | 134.214323

24 | 1.28845643 | 134.214211


Table 35


x mm | Bolts transferred | Width mm | Npl kN | Nu kN | 8 Npl per bolt count kN

30 | 1 | 117.5 | 235.00 | 421.88 | 1880.00

60 | 2 | 135.0 | 270.00 | 496.08 | 1080.00

90 | 3 | 152.5 | 305.00 | 570.28 | 813.33

120 | 4 | 170.0 | 340.00 | 644.48 | 680.00

150 | 5 | 187.5 | 375.00 | 718.68 | 600.00

180 | 6 | 205.0 | 410.00 | 792.88 | 546.67

210 | 7 | 222.5 | 445.00 | 867.08 | 508.57

240 | 8 | 240.0 | 480.00 | 941.28 | 480.00


Table 36


First bolt x mm | Conservative net area mm² | Nu kN

30 | 879.286 | 372.817

60 | 1054.286 | 447.017

90 | 1229.286 | 521.217

120 | 1404.286 | 595.417

150 | 1579.286 | 669.617

180 | 1754.286 | 743.817

210 | 1929.286 | 818.017


Table 37


Row and x mm | k1 angle | alpha angle | Fb angle kN | k1 gusset | alpha gusset | Fb gusset kN

upper 30 | 2.5000 | 0.8611 | 117.938 | 2.5000 | 0.5556 | 76.089

upper 90 | 2.5000 | 0.8611 | 117.938 | 2.5000 | 0.8611 | 117.938

upper 150 | 2.5000 | 0.8611 | 117.938 | 2.5000 | 0.8611 | 117.938

upper 210 | 2.5000 | 1.0000 | 136.960 | 2.5000 | 0.8611 | 117.938

lower 60 | 2.1889 | 0.8611 | 103.261 | 2.5000 | 1.0000 | 136.960

lower 120 | 2.1889 | 0.8611 | 103.261 | 2.5000 | 0.8611 | 117.938

lower 180 | 2.1889 | 0.8611 | 103.261 | 2.5000 | 0.8611 | 117.938

lower 240 | 2.1889 | 0.5556 | 66.620 | 2.5000 | 0.8611 | 117.938


Table 38


Stiffener model | Gross A mm² | Out of plane I mm⁴ | Other I mm⁴ | It mm⁴

Central with available web | 2597.529 | 8000263.372 | 105315.742 | 114205.489

End with web omitted | 2352.000 | 7999936.000 | 28224.000 | 112896.000


Table 39


Displacement used (mm) | Stabilizing  (kN/m) | Wind plus stabilizing (kN/m)

0 | 5.96667 | 7.96667

0.406 | 6.14288 | 8.14288

0.422 | 6.14982 | 8.14982


Table 40


Combination | UDL (kN/m) | B point load (kN) | C point load (kN)

6.10a:  | 4.05 | 117.0 | 58.5

6.10b:  | 3.74625 | 139.95 | 69.975


Table 41


Beam | Rows / plate height | Standard plate / gauge |  / notch limit

406 × 178 × 74 | 4 / 290 mm | 150 × 10 / 90 mm | 394 kN / 182 mm

533 × 210 × 92 | 6 / 430 mm | 200 × 12 / 140 mm | 621 kN / 174 mm


Table 42


Quantity | Smaller | Larger

Tee area (mm²) | 6166.60 | 7986.83

 (mm) | 104.916 | 150.602

 (mm⁴) |  | 

 (mm³) | 324071 | 597565

Notch shear resistance (kN) | 561.07 | 793.64


Table 43


Quantity | 200 × 290 × 10 | 200 × 430 × 12

 (mm²) | 2020, 190, 1730 | 3576, 228, 3228

Gross shear (kN) | 725.10 | 1290.17

Net rupture (kN) | 869.38 | 1539.07

Block tearing (kN) | 690.99 | 1194.99

Demand (kN) | 340 | 550


Table 44


Situation | Column compression force kN | Column tension force kN | Base compression C kN | Bolt line tension T kN

1 with Nc = 2000 kN | 2183.232 | 183.232 | 2145.347 | 145.347

2 with Nc = 350 kN | 1358.232 | 1008.232 | 1149.772 | 799.772


Table 45


Yield line pattern | Numerical effective length mm

Single curvature bp divided by 2 | 600/2 = 300.000

Individual end yielding | 2[4(60) + 1.25(75)] = 667.500

Corner yielding and individual inner yielding | 2(60) + 0.625(75) + 75 + 2[2(60) + 0.625(75)] = 575.625

Group end yielding | 2(60) + 0.625(75) + 3(150)/2 = 391.875


Table 46


Node |  (mm) |  (mm)

A | 0 | 0

B | 3500 | 937.822

C | 3751.289 | 0

D | 7000 | 1875.644

E | 10248.711 | 0

G | 10500 | 937.822

H | 14000 | 0


Table 47


Group | Selected SHS | Area (mm²) |  (mm⁴) | 

Top chord | 100 × 100 × 5 | 1870 |  | 17.0

Bottom chord | 80 × 80 × 4 | 1200 |  | 17.0

Internals | 60 × 60 × 4 | 879 |  | 12.0


Table 48


Member | Length (mm) | ULS force (kN) | Applicable resistance (kN) | Utilization

AB | 3623.467 | −257.410 | 340.396 compression | 0.756

BD | 3623.467 | −245.914 | 340.396 compression | 0.722

DG | 3623.467 | −245.914 | 340.396 compression | 0.722

GH | 3623.467 | −257.410 | 340.396 compression | 0.756

AC | 3751.289 | +248.639 | 426.000 tension | 0.584

CE | 6497.423 | +165.759 | 426.000 tension | 0.389

EH | 3751.289 | +248.639 | 426.000 tension | 0.584

BC | 970.905 | −42.902 | 282.353 compression | 0.152

CD | 3751.289 | +82.880 | 312.045 tension | 0.266

DE | 3751.289 | +82.880 | 312.045 tension | 0.266

EG | 970.905 | −42.902 | 282.353 compression | 0.152


Table 49


Member | SLS force (kN) | Unit-load force  | Contribution (mm)

AB / GH, each | −182.560 | −1.931852 | 3.254189

BD / DG, each | −174.407 | −1.931852 | 3.108862

AC / EH, each | +176.339 | +1.866025 | 4.898317

CE | +117.560 | +1.866025 | 5.656089

BC / CD / DE / EG | Pattern-dependent | 0 for this unit-load case | 0


Table 50


Trial  (mm) | Compression minus tension (kN) | Trial moment (kNm)

0.000 | −531.54 | 6727.92

−20.000 | −237.50 | 6541.06

−40.000 | +48.07 | 6358.46

−36.594 | 0.00 | 6389.28


Table 51


Property | Value

 (mm⁴) | 

 (mm⁴) | 

 (mm⁴) | 

 (mm⁶) | 


Table 52


Steel temperature | 

20 to below 600°C | 

600 to below 735°C | 

735 to below 900°C | 

900–1200°C | 650


Table 53


Iteration | Thickness used for  (mm) |  | Updated thickness (mm)

1 | 15.854656 | 0.342880 | 13.781464

2 | 13.781464 | 0.298045 | 14.021841

3 | 14.021841 | 0.303243 | 13.993577

4 | 13.993577 | 0.302632 | 13.996894

5 | 13.996894 | 0.302704 | 13.996505

6 | 13.996505 | 0.302695 | 13.996550


Table 54


Temperature (°C) |  |  |  |  |  (kN)

580.000 | 0.532000 | 0.368000 | 0.45295 | 0.77818 | 2511.65

600.000 | 0.470000 | 0.310000 | 0.46386 | 0.77266 | 2203.21

603.597 | 0.461368 | 0.303526 | 0.46446 | 0.77236 | 2161.90

620.000 | 0.422000 | 0.274000 | 0.46752 | 0.77080 | 1973.45


Table 55


Sine terms per field | Critical load multiplier | Mcr kNm

8 | 1.569581 | 179.4031

16 | 1.568518 | 179.2816

32 | 1.568382 | 179.2661

48 | 1.568369 | 179.2645


Table 56


Quantity | Left segment | Right segment

End moments kNm | −93.7 and +114.3 | +114.3 and −111.4

Signed ratio ψ | −0.819773 | −0.974628

Mcr from the elastic calculation kNm | 1964.486 | 1894.226

Equivalent C1 relative to uniform moment | 2.87120 | 2.76851

λLT | 0.485990 | 0.494921

ΦLT for general curve b | 0.666712 | 0.672610

χLT | 0.890369 | 0.886458

Mb,Rd kNm | 413.118 | 411.303

114.3 divided by Mb,Rd | 0.2767 | 0.2779


Table 57


Quantity | Major axis y | Minor axis z

α | 0.21 | 0.34

λ = √(NRk/Ncr) | 0.516285 | 1.019556

Φ | 0.666485 | 1.159071

χ | 0.919141 | 0.584662

χNRk/γM1 kN | 2294.905 | 1459.780


Table 58


Property | Value

 (mm) | 320, 300, 11.5, 20.5, 27

Area  (mm²) | 16130

 (mm⁴) | 

 (mm³) | 

 (mm³) | 

 |  mm⁴,  mm⁶


Table 59


Quantity | Major y axis | Minor z axis

 (kN) | 33991.75 | 10189.80

 | 0.410435 | 0.749633

 | 0.620003 | 0.915634

 | 0.921912 | 0.693766

 (kN) | 5279.01 | 3972.61


Table 60


y mm | z mm | qx N/mm | qy N/mm | qz N/mm | Resultant N/mm

100 | −125 | −4.682 | +372.980 | +107.908 | 388.304

275 | −125 | −134.387 | +372.980 | +595.080 | 715.048

100 | +125 | +47.010 | −322.980 | +107.908 | 343.759

275 | +125 | −82.695 | −322.980 | +595.080 | 682.110


Table 61


Nominal range MPa | Factored range MPa | Applied cycles ni | Allowable cycles NR,i | ni divided by NR,i

100 | 150 | 10000 | 47518.8 | 0.210443

70 | 105 | 100000 | 282732.2 | 0.353692

40 | 60 | 1000000 | 4640507.6 | 0.215494


Table 62


Adjustment | Value adopted | Basis

Detail temperature ΔTRD | 0°C | Welded moderate

Gross stress concentration ΔTRg | 0°C | Explicit absence of gross concentration

Radiation loss ΔTr | 0°C | Supplied

Strain-rate adjustment | 0°C | Reference strain rate supplied

Cold-forming adjustment | 0°C | Hot rolled members supplied

Extra Charpy-temperature shift | None | Already included in PD Table 3


Table 63


Property | Upper 254 × 254 × 73 | Lower 305 × 305 × 118

 | 254.1, 254.6 | 314.5, 307.4

 | 8.6, 14.2, 12.7 | 12.0, 18.7, 15.2

Area  (mm²) | 9310 | 15000

 (mm⁴) |  ×  |  × 

 (mm³) | 898000 | 1760000

Adopted minimum  | 275 | 265


Table 64


Quantity | Upper plate | Lower plate

 (mm) | 50.90, 63.625 | 49.20, 61.50

 (mm) | 254.1 | 314.5

 (kNm) | 4.47216 | 5.53520

Mode 1 (kN) | 351.45 | 450.02

Mode 2 (kN) | 391.70 | 413.60

Mode 3 (kN) | 564.48 | 564.48

Governing (kN) | 351.45 | 413.60


Table 65


Property | Upper 203 × 203 × 60 | Lower 254 × 254 × 89

 (mm) | 209.6, 205.8 | 260.3, 256.3

 (mm) | 9.4, 14.2, 10.2 | 10.3, 17.3, 12.7

 (mm²) | 7640 | 11300

 (mm³) | 656000, 305000 | 1220000, 575000

Minimum section  (MPa) | 355 | 345


Table 66


Ply | Thickness (mm) | Bearing resistance per bolt (kN)

Flange cover plate | 12 | 173.538

Upper column flange | 14.2 | 205.354

Pack, using the same conservative edge factors | 25 | 361.538

Lower column flange | 17.3 | 250.185


Table 67


Segment | α | Equivalent-stress limit, N/mm² | Normal-stress limit, N/mm² | R_i, kN

Upper | 30° | 385.88/√(2.5)=244.05 | 295.20/0.5=590.40 | 8.6603(120)(244.05)/1000=253.63

Lower | 60° | 385.88/√(1.5)=315.07 | 295.20/0.86603=340.87 | 5(120)(315.07)/1000=189.04


Table 68


Rectangle | Size, mm | Area, mm² | Centroid (x_i,y_i), mm

Full fin leg | 10×84.4 | 844 | (5,42.2)

Projecting stiffener | 100×12 | 1200 | (60,78.4)


Table 69


Component/direction | Substitution | Resistance (kN/bolt) | Demand (kN/bolt)

12 mm cover, horizontal | 2.5(0.75758)(470)(20)(12)/1250 | 170.909 | 31.965

12 mm cover, vertical | 2.5(0.90909)(470)(20)(12)/1250 | 205.091 | 17.991

10.1 mm web, horizontal | 2.5(0.75758)(470)(20)(10.1)/1250 | 143.848 | 31.965

10.1 mm web, vertical | 2.5(0.96212)(470)(20)(10.1)/1250 | 182.688 | 17.991


Table 70


Component | A_g (mm²) | A_net (mm²) | A_g f_y/γ_M0 (kN) | A_net f_y/γ_M0 (kN) | 0.9A_net f_u/γ_M2,net (kN)

Beam flange, t = 15.6 | 209.3(15.6) = 3265.08 | (209.3 − 44)(15.6) = 2578.68 | 1159.103 | 915.431 | 991.620

Cover, t = 16 | 209.3(16) = 3348.80 | (209.3 − 44)(16) = 2644.80 | 1188.824 | 938.904 | 1017.046


Table 71


Component | Thickness (mm) | F_b,ver,Rd (kN/bolt) | F_b,hor,Rd (kN/bolt) | Directional utilization

Plate | 12 | min[2.5(0.65909)(470)(20)(12)/1250, 11.28t] = 135.360 | min[2.11818(0.75758)(470)(20)(12)/1250, 11.28t] = 135.360 | 0.367 < 1

Web | 11.1 | min[2.5(0.65909)(470)(20)(11.1)/1250, 11.28t] = 125.208 | min[2.11818(0.75758)(470)(20)(11.1)/1250, 11.28t] = 125.208 | 0.396 < 1


Table 72


Component | Thickness (mm) | F_b,ver,Rd (kN/bolt) | F_b,hor,Rd (kN/bolt) | Directional utilization

Plate | 15 | min[2.5(0.65909)(470)(20)(15)/1250, 11.28t] = 169.200 | min[2.11818(0.90909)(470)(20)(15)/1250, 11.28t] = 169.200 | 0.478 < 1

Web | 11.9 | min[2.5(0.65909)(470)(20)(11.9)/1250, 11.28t] = 134.232 | min[2.11818(0.90909)(470)(20)(11.9)/1250, 11.28t] = 134.232 | 0.602 < 1


Table 73


Component | Thickness (mm) | F_b,ver,Rd (kN/bolt) | F_b,hor,Rd (kN/bolt) | Directional utilization

Plate | 12 | min[2.5(0.65909)(470)(20)(12)/1250, 11.28t] = 135.360 | min[2.11818(0.75758)(470)(20)(12)/1250, 11.28t] = 135.360 | 0.470 < 1

Web | 9.1 | min[2.5(0.65909)(470)(20)(9.1)/1250, 11.28t] = 102.648 | min[2.11818(0.75758)(470)(20)(9.1)/1250, 11.28t] = 102.648 | 0.620 < 1


Table 74


Section | h | b | t_w | t_f | r

Diagonal UB 457 × 152 × 60 | 454.6 | 152.9 | 8.1 | 13.3 | 12.7

Chord UB 762 × 267 × 147 | 754.0 | 265.2 | 12.8 | 17.5 | 20.0


Table 75


Outer/inner face angle | Effective outer/inner length (mm) | Total A_w (mm²) | s (N/mm²)

60° / 120° | 152.9-2(8.660)=135.579 / 119.4-2(5)=109.4 | 1721.15 | 232.40

120° / 60° | 152.9-2(5)=142.9 / 119.4-2(8.660)=102.079 | 1598.53 | 250.23


Table 76


Part | Vertical end bolt kN | Vertical interior bolt kN | Horizontal bolt kN

12 mm fin plate | 2.5(0.757576)(470)(20)(12)/1250 = 170.909 | 148.691 | 2.118182(0.757576)(470)(20)(12)/1250 = 144.807

6.7 mm connected web | 95.424 | 83.019 | 80.850


Table 77


Connected part | Governing α_b | k₁ | Minimum bearing resistance per bolt

12.5 mm tab | min(36/66,55/66-0.25,800/470,1)=0.54545 | min(2.8(35)/22-1.7,1.4(55)/22-1.7,2.5)=1.8 | 1.8(0.54545)(470)(20)(12.5)/1.25=92.29 kN

16 mm gusset | min(40/66,55/66-0.25,800/470,1)=0.58333 | min(2.8(71)/22-1.7,1.8,2.5)=1.8 | 1.8(0.58333)(470)(20)(16)/1.25=126.34 kN


Table 78


Row set | Supplied width b mm | Conditional ω | Conditional web tension kN | Web tension without plate credit kN

1 | 233 | 0.778774 | 958.079 | 609.187

2 | 243 | 0.765677 | 982.394 | 623.203

3 | 243 | 0.765677 | 982.394 | 623.203

1+2 | 332 | 0.656908 | 1151.534 | 717.919

1+2+3 | 422 | 0.565380 | 1259.758 | 775.871

2+3 | 323 | 0.667128 | 1137.747 | 710.385


Table 79


Row set | Conditional column web kN | Column flange kN | End plate kN | Beam web kN | Minimum kN

1 | 958.079 | 398 | 377 | N/A | 377

2 | 982.394 | 398 | 406 | 675 | 398

3 | 982.394 | 398 | 406 | 675 | 398

1+2 | 1151.534 | 697 | N/A | N/A | 697

1+2+3 | 1259.758 | 988 | N/A | N/A | 988

2+3 | 1137.747 | 691 | 812 | 1052 | 691


Table 80


Batch position | Original case | Subject

1 | C001 | Beam supported through its bottom flange

2 | C005 | Fully restrained beam and end bearing

3 | C007 | Beam with discrete lateral restraints

4 | C009 | Eccentrically loaded beam and torsion

5 | C011 | Pin-ended compression column

6 | C012 | Column with an intermediate tie

7 | C013 | Compression and biaxial bending

8 | C014 | Restrained beam-column

9 | C015 | Column in simple construction

10 | C017 | End-plate connection under tying force


Table 81


Question | Original case | Connection

11 | C019 | Full depth end plate under shear

12 | C020 | Full depth end plate under tying

13 | C022 | Fin plate to a column web under tying

14 | C024 | Two fin plates to a CHS column

15 | C025 | Bearing column splice under modest moment

16 | C026 | Bearing column splice with flange tension

17 | C027 | Non bearing column splice

18 | C028 | RHS end plate tension splice

19 | C029 | CHS end plate tension splice

20 | C030 | Column compression base


Table 82


Question | Original case | Subject

21 | C031 | Heavily loaded UKC compression base

22 | C032 | RHS compression base

23 | C033 | CHS compression base

24 | C035 | Full depth column compression stiffeners

25 | C038 | Morris diagonal stiffeners

26 | C047 | SHS column under compression

27 | C048 | Fully restrained RHS beam

28 | C049 | Lateral torsional buckling of the RHS beam

29 | C050 | SHS under compression and biaxial bending

30 | C051 | SHS lattice-girder top chord


Table 83


Question | Original case | Subject

31 | C052 | SHS column in simple construction

32 | C054 | RHS edge beam under torsion

33 | C057 | Four storey braced building stability

34 | C058 | UKC beam with eccentric suspension rod

35 | C059 | Crane runway beam

36 | C061 | Channel lintel with underside plate

37 | C062 | RHS lintel with underside plate

38 | C063 | S460 SHS tension member and bolted plate

39 | C064 | S690 RHS lattice girder chord

40 | C065 | S460M internal column


Table 84


Question | Original case | Subject

41 | C075 | Effective properties of an unequal-flange lipped channel

42 | C076 | Back-to-back cold-formed wall stud

43 | C078 | Cold-formed portal-frame column

44 | C085 | Double-angle tension member alternatives

45 | C086 | HEB 340 column

46 | C088 | IPE 450 beam in a beam and column frame

47 | C091 | Stainless CHS column

48 | C094 | Staggered stainless angle connection

49 | C095 | Stiffened stainless plate girder

50 | C096 | Stainless plate girder under a new concentrated load


Table 85


Question | Case | Assessment | Principal result

1 | C002 | Notched unrestrained secondary beam | Buckling resistance 31.69 kNm

2 | C040 | Base plate with tension flange weld | Specified components satisfy the adopted model

3 | C087 | IPE 400 with two restraint arrangements | Both arrangements satisfy resistance checks

4 | C089 | IPE 360 beam column | Governing member interaction 0.951

5 | C101 | Welded stainless steel beam column | Governing member interaction 0.828

6 | C102 | Base plate under compression and shear | Required thickness 31.25 mm below 35 mm

7 | C103 | Fatigue of a stainless hollow section chord | Miner damage 0.780 under stated detail assumptions

8 | C104 | Steel toughness selection | S355J0 for beam and column

9 | C093 | Two stainless steel weld groups | Select 3.5 mm throat for the basic strength route

10 | C105 | Base plate under simultaneous compression and moment | Required bearing projection 85.41 mm


Table 86


Question | Case | Subject | Result within the stated model

11 | C106 | Column bearing splice | Plate tying resistance not verified by the conservative model

12 | C016 | Two-sided end plates | Developed ULS checks pass

13 | C046 | SHS and tee connection | Directional weld method passes; simplified method fails

14 | C066 | Hybrid girder | Developed member checks pass

15 | C107 | Stainless stair channel | Passes under the declared geometry and load-line assumptions

16 | C097 | Stainless RHS, R30 | Ambient and fire checks pass

17 | C055 | Roof truss design | Selected members and deflection pass

18 | C008 | S355 UKC beam | Supplied ULS envelope passes

19 | C006 | S275 UKB beam | Supplied ULS envelope passes

20 | C080 | HEB column, R90 | Unprotected fails; idealized 15 mm encasement passes


Table 87


Question | Case | Subject | Developed result

21 | C003 | Roof bracing stabilizing actions | Adopt 6.16 kN/m stabilizing action; 8.16 kN/m including wind

22 | C090 | HEB 320 beam-column, Method 2 | Pass; governing member interaction 0.456

23 | C079 | HEB 340 fire heating and protection | Approximately 732.2°C at 30 min; select idealized 15 mm encasement

24 | C108 | Non-bearing column splice | Developed ULS component checks pass; separate tying check excluded


Table 88


Task | Principal result within the assessed scope

C039 | Assessed splice components and Category B SLS slip pass.

C041 | Unstiffened zones fail. Stiffener plates pass; the local beam-flange couple limit remains below the demand.

C110 | Rod gross section and both fixed weld options pass their specified checks.

C111 | Plate, bolt and support welds pass; the single-lap washer requirement applies.

C112 | First yield 4.050 kNm is below 5.000 kNm for the unsymmetrical elastic section. Weld checks pass.

C114 | Assessed bolted splice components pass; the flange net-section layout interpretation is stated.

C115 | Numerical component checks pass; long-plate stability requires the supported-beam restraint condition.

C116 | Assessed bolts, plate, secondary web and specified welds pass.

C117 | Assessed components pass. Bottom-plate classification is local only.

C118 | Welds, patch loading and stiffener sections pass in their stated models. Vertical-member load footprint and unstated stiffener welds limit the verdict.

C119 | Assessed components pass conditionally; the shallow-web access-cut datum changes its shear verdict.

C121 | Assessed tension attachment components and eccentric supporting weld pass.

C122 | Weld check and prescribed punching hierarchy pass; no complete tying capacity is inferred.

C123 | Local web shear passes; the weld arithmetic passes, but the undermatched consumable lacks a routine code-compliance basis.

C124 | 725 mm plate length is below the required 805.8 mm. No-credit baseline 288.515 kNm; fully engaged model 440.020 kNm is conditional.