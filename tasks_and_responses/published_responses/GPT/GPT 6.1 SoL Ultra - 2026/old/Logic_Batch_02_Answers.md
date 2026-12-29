[p1] Structural Design Verification Logic Batch 2

[p2] Ten worked solutions in English

[p3] This batch covers ten connection and column-base verifications. The numerical resistance checks generally satisfy the supplied actions. C025 and C026 have a 25 mm division plate that falls below the adopted 45 degree load-spread requirement of 25.7 mm; those bearing-splice details require correction or a separate justified plate analysis. The local qualifications for C027 and C030 are stated with their conclusions.

[p4] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case numbers follow the combined ascending order used in Batch 1.

[p5] Common calculation basis

[p6] Use the first-generation Eurocodes and UK National Annexes. SCI P358, 2014 reprint, supplies the connection-specific models [3]. All stated design actions are used directly. Shear and accidental tying are separate design situations, as required by P358 Appendix A; their utilizations are not added together.

[p7] Dimensions are in mm, stresses in N/mm², forces in kN and moments in kNm unless stated otherwise. Formula substitutions using N and mm are converted explicitly to kN or kNm. The resistance factors are:

[p9] The first two factors and the net-section factor follow BS EN 1993-1-1 and UK NA.2.15 [2]; the bolt/weld factor follows BS EN 1993-1-8 Table 2.1 and its UK NA [1]. For accidental tying, use  from P358 Appendix A [3]. The symbols for the two different UK factors are distinguished here to avoid applying the bolt factor to a net-section check.

[p10] For ordinary grade 8.8 bolts, take  MPa, , , and conservatively place the threads in every shear plane. P358 Section 2.2, its individual design checks and BS EN 1993-1-8 Table 3.4 [1, 3] give:

[p12] Thus, for example, M24 shear is  N. Under tying, replace 1.25 by 1.10: M20 shear is 106.909 kN and M20 tension is 160.364 kN. Hole diameters and stress areas are also tabulated in P363 Note 11.1 and its bolt tables [4].

[p13] Steel strengths follow BS EN 1993-1-1 Section 3.2.1 and UK NA.2.4, using the product-standard values [2, 4, 5]. S275 plate uses  MPa up to 16 mm, 265 MPa above 16 to 40 mm, and 255 MPa above 40 to 63 mm. S355 uses 355 MPa up to 16 mm and 345 MPa above 16 to 40 mm. Use  MPa for S275 and 470 MPa for S355, consistent with P358.

[p14] Bearing and weld equations

[p15] For the force direction under consideration, BS EN 1993-1-8 Table 3.4 [1] gives:

[p19] Here  are parallel to the force;  are perpendicular. Omit a pitch term if there is no adjacent bolt in that direction. Where one minimum coefficient is applied to all bolts, the group result is conservative. For tying, use .

[p20] Use the P358 nominal throat . BS EN 1993-1-8 Sections 4.5.1 to 4.5.3 and Table 4.1 [1] give:

[p22] Take  for the S275 connection fittings, except where a larger conservative value is explicitly selected. The P358 full-strength weld rules are used where specified, with the applied-action calculation added where useful.

[p23] Section properties

[p24] P363 Tables B-4/B-5 and B-8/B-9 [4] give the following values. The task label 254 × 253 × 73 UKC in C025/C026 is interpreted as the 73 kg/m UKC listed as 254 × 254 × 73 in that property table; no bespoke 253 mm wide fabricated section is assumed.

[p25] The clear straight depth of each 305 UKC web is 246.7 mm. For the 73 kg/m UKC, ,  and  mm³.

[p26] C019 Full depth end plate under vertical shear

[p27] Route and geometry

[p28] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, pp. 84–89 [3]. The design shear is 400 kN upward. Use a concentric bolt-group shear model with the P358 0.8 reduction for incidental bolt tension. No external moment is specified. The plate is welded to the web and flanges and has full depth 412.8 mm.

[p29] There are eight M20 bolts in four rows, , , , , and side distance  mm. The bolt levels below the beam top are 90, 160, 230 and 300 mm. The bottom distance is  mm. The column is not near its top, as specified.

[p30] P358 Check 1 allows a 10 mm S275 end plate and a 90 mm gauge. For BS EN 1993-1-8 Table 3.3 [1], the minimum end/edge distance is  mm; the minimum longitudinal and transverse pitches are  and  mm. All supplied dimensions exceed these minima.

[p31] Weld and supported beam web

[p32] P358 Check 2 requires  for an S275 beam [3]:

[p34] The web weld meets the prescribed shear rule. The assumed flange welds provide the full-depth detail; a separate tying load is not part of C019.

[p35] P358 Check 4 and BS EN 1993-1-1 Section 6.2.6 [2, 3] give:

[p39] The screening ratio  is below ; shear buckling does not require a separate reduction under BS EN 1993-1-5 Section 5.1 and its UK NA.

[p40] Bolt shear and bearing

[p41] P358 Check 8 [3] gives  kN per bolt and  kN. For bearing, the pitch controls in the load direction:

[p43] The upper plate edge is 90 mm away, giving ; the lower edge is still farther away. For the end plate:

[p46] For the column web, Check 8 permits :

[p48] Both bearing resistances exceed 75.264 kN. Therefore:

[p50] Local column web shear

[p51] P358 Check 10 [3] checks each side of the bolt group for  kN. With no nearby top edge,  mm and  mm:

[p56] The local resistance on each side is 777.82 kN, exceeding 200 kN. Global column actions are not specified and are not introduced into this local connection check.

[p57] Conclusion. The connection satisfies the 400 kN shear verification. The governing calculated connection resistance is 602.11 kN from bolt shear, giving .

[p58] C020 Full depth end plate under tying force

[p59] Route and interpretations

[p60] Use P358 Section 4.7, Checks 1 and 11–14, pp. 84 and 90–94, with Appendix A [3]. The tying force is 350 kN. The eight bolts, 150 × 10 mm plate, beam and column are the same as in C019. Use , no washers, and 6 mm fillet welds on both sides of each flange. The beam web weld verification is excluded by the task; the supported web itself remains a required component check.

[p61] Plate and bolts

[p62] For the T-stub dimensions, use the weld-leg setting-out in P358 Figure 7. With  mm:

[p65] The upper and lower flange distances to the adjacent bolt rows are  mm and  mm. The plastic-distribution limit in Check 1 is:

[p67] Check 11 defines each flange-end contribution as a maximum containing . Adopt this lower-bound contribution at both ends, taking no enhancement from the chart parameter . This deliberately gives a conservative plate resistance and avoids an imprecise chart interpolation; both flange distances are therefore covered by the same lower bound [3, Check 11].

[p71] There are two sides of the web, so  mm. For ordinary M20 heads/nuts without washers, use a conservative width across points of 32.95 mm from BS EN ISO 4014 dimensional data [6]:

[p75] The three P358/BS EN 1993-1-8 Table 6.2 modes are:

[p79] Thus the conservatively verified plate/bolt resistance is 809.74 kN. For punching under the head/nut, take  mm [1, Table 3.4; 6]:

[p81] Beam web and flange welds

[p82] P358 Check 12 gives:

[p84] Under Check 13, each flange weld group resists half the tying force, 175 kN. The effective width is the smaller of the beam flange and plate widths,  mm. With  mm:

[p87] The welds connect the plate to both faces of each flange as required to support the adopted yield-line model. No web weld capacity is added to these flange-group resistances.

[p88] Supporting column web

[p89] P358 Check 14 uses ,  mm. The factor 1.5 is part of its allowance for axial compression in the column:

[p95] Conclusion. The 350 kN tying force passes. Supporting column-web bending governs, with .

[p96] C022 Fin plate to a column web under tying force

[p97] Route and geometry

[p98] Use P358 Section 5.5, Checks 1 and 11–14, pp. 114 and 130–133 [3]. The tying force is 175 kN. The four M20 bolts form one vertical line;  mm, , , and horizontal plate end distance is 50 mm. The separate 50 mm dimension above the plate locates the plate; it is not added to its height.

[p99] The beam-web distance to the beam end is the supplied 40 mm. For tearing, use a conservative 290 mm effective web strip with 40 mm vertical end distances, following the permitted  approximation in Check 12. No benefit is taken from the intact flanges or the extra web above the plate. Both BS EN 1993-1-8 minima and the P358 40 mm standard end-distance detail are satisfied. Also  mm.

[p100] Plate and beam web tearing

[p101] Check both P358 block paths and net-section tension. With , ,  [3, Checks 11 and 12]:

[p105] For each path, ; net resistance is . All areas below are mm² and resistances are kN.

[p106] For example, the plate’s first path is:

[p108] The table supplies both areas and common numerical stress multipliers, so each independent path can be reproduced directly.

[p109] Bolt shear and bearing

[p110] P358 Check 11 gives:

[p112] For horizontal bearing, . There is no horizontal pitch term because there is one bolt line.

[p116] Weld and column web

[p117] The P358 Check 8 full-strength rule, retained by Check 13 for tying, requires . Here  mm. The tying-specific rule in Appendix C.3 is weaker,  mm; the adopted weld satisfies both [3].

[p118] For the supporting web, P358 Check 14 gives:

[p122] Conclusion. All tying components satisfy 175 kN. The supporting column web governs at 411.68 kN, giving .

[p123] C024 Two fin plates to a CHS column

[p124] Route and model

[p125] Use P358 Section 5.5, Checks 1–4, 8, 10–13 and 16 [3]. Checks for notched beams do not apply: neither beam is shown notched. Check each connection for its own shear and for an independent tying force equal to that shear. Use the short-fin-plate branch based on the distance to the first bolt line, rather than the bolt-group centroid.

[p126] The S355 CHS is 244.5 × 12.5 mm. The left beam is the 406 UKB and the right beam is the 533 UKB in the common properties table. Fin plates are S275, 10 mm thick; bolts are M20 8.8,  mm. The beam-end gap is 10 mm.

[p127] The right eccentricity is  mm. The heights satisfy  and  mm. End distances are 40 mm, and the 70/60 mm pitches exceed the Table 3.3 minima 48.4/52.8 mm [1]. For conservative beam-web bearing, use an effective vertical end distance of 40 mm; no favourable flange contribution is needed.

[p128] Eccentric bolt group under shear

[p129] P358 Check 2, using its elastic group model, gives:

[p131] For the single line,  and . Thus:

[p134] For two lines:

[p140] Directional bearing under shear

[p141] Use P358 Check 2 and the common bearing equations. The following table gives every adopted coefficient and per-bolt resistance; vertical and horizontal directions are labelled v and h. The resistance calculation is  kN.

[p142] For traceability, , , , and . The remaining  values reach the 2.5 cap. The vertical pitch term is , so the 40 mm end distance controls the vertical alpha.

[p143] The directional group resistance is:

[p145] Each result exceeds its respective 200 or 300 kN action.

[p146] Fin plate shear and bending

[p147] P358 Check 3 uses the following three shear resistances [3]:

[p150] Here  and . The tension areas are  mm² on the left and  mm² on the right.

[p151] The factor 1.27 is the P358 allowance for nominal moment. For bending,  and  mm, so the Check 3 bending screen is satisfied. Both plates have  mm and use the short-plate stability branch. Its numerical resistance is still verified:

[p156] The final force conversions in these two equations are to kN. No long-plate reduction curve is invoked because the first-line projection, not , selects that branch.

[p157] Supported beam webs and CHS wall under shear

[p158] P358 Check 4 uses the complete unnotched web shear areas:

[p160] Block shear at a notch and notch stability checks do not apply. The short-plate branch also removes the additional long-plate beam-web interaction check, P358 Check 4, p. 123. The web shear-buckling screens are  and , both below 66.56 [2; BS EN 1993-1-5 Section 5.1 and UK NA].

[p161] Check 8 requires ; the two-sided 8 mm welds give  mm. For Check 10, use the combined load density over the smaller plate height as a conservative local-wall check:

[p164] The conservative punching condition in Check 10 is:

[p166] The 10 mm plate satisfies this condition. These are local CHS connection checks; no unspecified global column force is assigned.

[p167] Independent tying checks

[p168] Use . P358 Checks 11/12 require both block paths and the net tension section. The equations are the same as in C022, with  or 5. For the right-hand two-line group replace  by  in its shear-leg areas. The beam-web effective height is conservatively the plate height.

[p169] All areas are mm². Substitution into  and  gives:

[p170] For bolt shear and horizontal bearing, use the same horizontal coefficients already tabulated, omit the eccentric shear multiplier in this separate tying model, and replace 1.25 by 1.10:

[p171] For the right web tying bearing, the transverse row coefficient is 2.5 as in Check 12 and the horizontal alpha is ; hence  kN. The full-strength weld rule also covers tying, P358 Check 13.

[p172] P358 Check 16 gives the CHS wall resistance, including its 0.67 axial-force allowance:

[p176] Conclusion. Both connections pass the independent shear and tying checks. Left shear is governed by bolt shear, 285.72 kN, ; right shear is governed by gross fin-plate shear, 450.06 kN, . CHS wall resistance governs both tying checks:  and . The right tying check has little reserve under the adopted model.

[p177] C025 Bearing column splice under compression

[p178] Route and transfer of force

[p179] Use P358 Section 6.5, Checks 1–6, pp. 176–183 [3], and BS EN 1993-1-8 Section 6.2.7.1(14) [1]. The column ends bear on the division plate. Compression is transferred through those bearing surfaces, with the flange covers and bolts providing the required minimum splice resistance and alignment. The task assigns the 8 kN shear to friction and excludes a separate shear-resistance check.

[p180] Use the actual section dimensions from the common property table: upper , ,  mm; lower ,  mm. The specified fittings remain two 250 × 12 × 525 mm flange covers, 30 mm flange packs, four 90 × 90 × 8 × 150 mm cleats, 2 mm web packs and a 265 × 25 × 310 mm division plate. The web cleats are not credited in the following flange-only resistance calculation.

[p181] Detailing and division plate

[p182] P358 Check 1 recommends a cover height of at least  mm, satisfied by 525 mm. Its thickness requirement is  mm, satisfied by 12 mm. The 150 mm cleat length exceeds  mm. Each flange has four bolts on each side of the splice, arranged in two rows at 160 mm pitch and two lines at 150 mm gauge. Distances 40/50 mm exceed the 26.4 mm minimum; the pitches exceed 48.4/52.8 mm [1, Table 3.3].

[p183] The 250 mm cover width is 4.6 mm below the P358 full-flange-width recommendation  mm. Its specified geometry is retained in the calculations. The actual column-side transverse edge distance is  mm, so the 50 mm plate edge controls bearing.

[p184] For direct bearing between different serial sizes, adopt the 45 degree spread rule in P358 Check 1:

[p187] The specified 25 mm division plate is 0.70 mm too thin for this rule. Also, the nominal flange pack required by the depth difference is  mm, compared with the specified 30 mm; final fit-up must resolve this 0.2 mm difference. These dimensions are not silently rounded to compliance.

[p188] Net tension screen

[p189] P358 Check 2 uses permanent-action compression only for the net tension screen:

[p191] Since  kNm, no net flange tension occurs in this model. The direct-bearing route is appropriate, subject to the division-plate shortfall already identified.

[p192] Flange cover and bolt resistances

[p193] Calculate the tension properties as well, so the available structural-integrity resistance is established. P358 Checks 3/4 [3] give, for one flange cover:

[p195] For the conservative outer-edge block path, the 150 mm gauge exceeds  mm, so the outer-strip branch controls:

[p201] Thus  kN per cover. For the 30 mm pack, P358 Check 4 and BS EN 1993-1-8 Section 3.6.1(12) [1, 3] require a reduction because  mm:

[p204] The joint length is 160 mm, below  mm, so no long-joint reduction applies [1, Section 3.8]. Bearing coefficients are:

[p208] For the upper S355 flange, using the same conservative coefficients:

[p210] The thicker lower flange has still more bearing resistance. Therefore, on either side of one flange:

[p212] Minimum resistance and tying

[p213] P358 Check 5 and BS EN 1993-1-8 Section 6.2.7.1(14) require 25% of the total compression [1, 3]:

[p217] The minimum-resistance utilization is . The conservative ULS-based vertical tying resistance is also 541.90 kN. With the accidental bolt factor, the available bolt-controlled value is:

[p219] The cover gross resistance remains greater than this group resistance. C025 supplies no vertical tying demand from the storey reactions; comparison with that demand is therefore not available [3, Check 6; 8, Annex A.6].

[p220] Conclusion. The flange-cover and bolt minimum-resistance checks pass the supplied loads. The detail does not satisfy the adopted P358 division-plate sizing rule: 25 mm is less than 25.7 mm. Correct that thickness, or substantiate the original plate by a separate plate/load-transfer analysis, and resolve the noted fit-up and width departures before accepting the bearing splice.

[p221] C026 Bearing column splice with net flange tension

[p222] Route and geometry

[p223] Use P358 Section 6.5, Checks 1–6 [3]. The supplied geometry and material are the same as C025, including the 25 mm division plate and 30 mm packs. Use  kN,  kN and  kNm. The specified 60 kN shear is assigned to friction and is outside the separate shear-resistance check requested here.

[p224] The actual section interpretation and material strengths are stated in the common basis. C025’s dimensional calculations also apply: the cover height is sufficient, the 250 mm cover width is below the 254.6 mm recommendation, the nominal pack fit is short by 0.2 mm, and the division plate requires 25.7 mm under the adopted spread rule. No fitting dimension is changed for this verification.

[p225] Net tension and bolt category

[p226] P358 Check 2 gives:

[p229] This is a force in one flange cover, not 110 kNm acting directly on the bolts. Under P358 Check 3, the significance of net tension is assessed against the upper flange strength:

[p231] Ordinary non-preloaded bolts are therefore acceptable under this criterion; no slip-resistance category is selected. The use of permanent compression for this screen prevents variable compression from concealing the tensile condition.

[p232] Plate and fastener checks

[p233] The numerical development for the specified one-flange cover is:

[p239] The plate resistance is 825.00 kN, exceeding 52.9004 kN. P358 Check 4 gives:

[p242] With  and , the plate bearing resistance is 119.27 kN per bolt and the upper-column flange resistance is 161.79 kN per bolt, as independently developed in C025. Four bolts provide:

[p244] The tension utilization is . The 160 mm group length remains below  mm, so  [1, Section 3.8].

[p245] Minimum resistance and division plate

[p246] P358 Check 5 gives:

[p249] The minimum-resistance utilization is . The conservative available vertical tying resistances are 541.90 kN using ULS values and 615.80 kN with the accidental bolt factor; no vertical tying demand is supplied.

[p250] The division-plate requirement is independently repeated because this is a separate case:

[p252] Conclusion. The 52.90 kN net flange tension and the 25% minimum splice-resistance checks pass. The specified bearing detail still fails the adopted division-plate sizing rule and requires the same geometric resolution as C025. The passing flange checks do not establish adequacy of that unresolved bearing transfer.

[p253] C027 Non bearing column splice

[p254] Route and force distribution

[p255] Use P358 Section 6.6, Checks 1–8, pp. 185–196 [3], with BS EN 1993-1-8 Section 6.2.7.1(13) [1]. All normal force and moment cross the 10 mm gap through the cover plates. Use ordinary M24 bolts, Category A in shear, as slip is acceptable. Threads are conservatively included in each shear plane.

[p256] There are eight bolts connecting each column flange to each 250 × 12 × 690 mm cover. The 30 mm packs are retained; the actual depth offset is 30.2 mm as calculated in C025, so final fit-up must accommodate the 0.2 mm difference. The two 150 × 8 × 350 mm web covers share four double-shear bolts per column; the web packs are 2 mm thick. The supplied 400 kN floor load below the splice is used for the vertical tying check. It is not added to the 942 kN normal compression passing through the splice above that floor.

[p257] For the upper 73 kg/m column:

[p260] P358 Check 2 conservatively assigns the major-axis moment to a flange couple with lever arm  mm:

[p263] There is no net tension under the specified normal actions. The maximum web compression is:

[p265] Detailing and flange cover compression

[p266] P358 Check 1: the 690 mm cover height exceeds  mm; its 12 mm thickness exceeds both 10 mm and  mm. The 150 mm web-cover width exceeds  mm, and  mm. M24 exceeds  mm, satisfying the packing-related recommendation. End distances 50/40/35 mm exceed  mm; pitches 80/150 mm exceed the minimum 57.2/62.4 mm. The 250 mm flange-cover width remains 4.6 mm below the full-flange-width recommendation; it has adequate bolt edge distances and is assessed at its actual width.

[p267] The pitch across the gap is  mm. Since , do not set  by the stocky-plate exemption. Follow P358 Check 2:  mm, half-width 125 mm, weak-axis radius  mm, and buckling curve c with  [2, Section 6.3.1; 3, Check 2].

[p272] Flange tension resistance and bolt group

[p273] The tying and minimum-moment checks also need the tension resistance. Use the conservative two-shear-leg outer block path from BS EN 1993-1-8 Section 3.10.2 [1] and P358 Section 6.5 Check 3:

[p279] Thus  kN. For P358 Check 3:

[p282] The longitudinal group length is  mm, so no long-joint reduction applies. With  and :

[p284] The S355 upper flange gives  kN, and the lower flange is stronger in bearing. Thus:

[p286] Web covers and actual shear

[p287] P358 Checks 4/5 give a compression resistance per web cover of:

[p289] For the web bolts, packing is below  mm per shear plane, so . The two shear planes give:

[p291] For vertical bearing, use , ,  and  mm, taking the smaller outer edge distance for every bolt:

[p294] The upper column web is thinner and uses a conservative 150 mm wide effective strip:

[p296] For horizontal bearing in that strip,  and :

[p298] The column end is 50 mm from the nearest row; the group centre is 90 mm from the end. The four bolts have coordinates  mm, so  mm². Under the actual 8 kN shear,  kNmm. Combining axial web force and eccentric shear at the most highly loaded bolt gives:

[p302] Even a conservative linear bearing interaction gives . The lower 12 mm web has greater bearing resistance. The two web plates have mean direct compression  MPa and mean shear  MPa, giving  MPa.

[p303] Minimum major axis resistance

[p304] P358 Check 6 applies the minimum actions from BS EN 1993-1-8 Section 6.2.7.1(13). For the smaller column, . Its flange ratio is 7.77, between  and ; its web ratio is 23.3, below . Adopt Class 2 and plastic bending resistances [2, Table 5.2].

[p308] The minimum moments are 88.040 and 41.26875 kNm, and minimum shear is  kN. P358 treats these stiffness-related checks independently of the actual axial-force combination.

[p309] Using the conservative 254.1 mm flange lever arm in place of the larger cover-centre spacing:

[p313] The two web covers have major-axis shear resistance:

[p315] For the web bolt group,  kNmm. The maximum components are:

[p319] The conservative linear bearing check is . Thus the major-axis minimum shear check passes as well.

[p320] Minimum minor axis resistance

[p321] P358 Check 7 gives the elastic in-plane resistance of the two external flange covers:

[p323] Each flange bolt group resists half the minimum moment,  kNm. For eight bolts at  mm and  mm:

[p328] The conservative plate bearing resistance in either direction is at least 151.385 kN: the relevant minimum end distances are 50 mm, the vertical pitch is 80 mm and the gauge is 150 mm. Even the sum of directional bearing utilizations is .

[p329] The two flange covers have minor-axis shear resistance:

[p331] Each flange group takes 41.3131 kN shear at a lever arm  mm. Thus  kNmm and:

[p335] The sum of directional plate-bearing utilizations is . No packing reduction has been omitted from the bolt shear resistance.

[p336] Vertical tying and conclusion

[p337] P358 Check 8 assigns the 400 kN vertical tying force to the two flange covers, 200 kN per flange. Conservatively retain the ULS-based resistances:

[p339] The available conservative total tying resistance is  kN, giving .

[p340] Conclusion. The calculated normal-action, minimum-moment, minimum-shear and vertical-tying checks pass. Flange-cover compression utilization is ; the most demanding additional check shown is the conservative major-axis minimum-shear bearing interaction, 0.786. The 250 mm flange-cover width departs from the P358 recommendation to cover the full 254.6 mm flange width; retain that as an explicit detailing departure for resolution rather than claiming full standard-detail compliance.

[p341] C028 RHS end plate splice in tension

[p342] Route and detail eligibility

[p343] Use the semi-empirical cap-and-base procedure in P358 Section 6.7, Checks 1, 3, 4 and 5, pp. 198–201 [3]. This method includes prying for bolts along two parallel faces. Each side transfers the same 800 kN tensile action; the two outward arrows are an equilibrium pair and are not added to make 1600 kN.

[p344] The RHS is 200 × 100 × 8 in S355. There are two S275 end plates, each 280 mm high, 310 mm wide and 25 mm thick. Use  MPa because  mm. Six M24 bolts lie in two lines at 90 mm vertical pitch. The stated side distances are  mm and  mm; vertical plate end distances are  mm.

[p345] P358 Check 1 has a validated plate range  mm, satisfied by 25 mm. The detailing checks are:

[p348] The horizontal dimensions also close exactly:  mm; the vertical chain is  mm.

[p349] Plate and bolt interaction

[p350] P358 Check 3 gives:

[p354] Numerically:

[p360] The check passes, with .

[p361] Bolt group and weld

[p362] P358 Check 4 separately requires:

[p364] As an additional BS EN 1993-1-8 Table 3.4 punching check, use the deliberately low bound  mm; an ordinary bolt head/nut has a larger mean bearing diameter:

[p366] Under P358 Check 5, a continuous full-strength perimeter weld is adequate when . The 12 mm fillet gives:

[p368] Provide the specified weld continuously around the RHS perimeter. The minimum leg implied by this rule is  mm, below the supplied 12 mm. This full-strength branch does not require the alternative effective-length resistance calculation.

[p369] Conclusion. The splice satisfies the 800 kN tensile action under the adopted P358 method. Plate/bolt interaction governs at 867.23 kN.

[p370] C029 CHS end plate splice in tension

[p371] Route and geometry

[p372] Use P358 Section 6.8, Checks 1–5, pp. 203–207 [3]. This CHS model considers plate bending and prying, with evenly spaced bolts around the tube. The tensile force is 750 kN through the splice, not twice that value.

[p373] Use the supplied S355 CHS 273 × 6.3 mm, S275 20 mm plates, eight M24 8.8 bolts and a continuous 10 mm fillet weld. The S275 plate yield strength is  MPa. The bolt-circle and outer radii are:

[p375] Thus the plate outside diameter is  mm, as specified. The bolt pitch measured as the shorter chord is:

[p377] It satisfies  mm, P358 Check 1. Eight evenly spaced bolts exceed the minimum four. The radial plate edge distance is  mm [1, Table 3.3].

[p378] Plate resistance

[p379] P358 Check 2 defines:

[p386] Plate and bolt resistance

[p387] For P358 Check 3:

[p391] Use the unrounded logarithm in this substitution. P358 Check 4 independently gives the bolt-only resistance:

[p393] For punching, the conservative  mm bound gives [1, Table 3.4]:

[p395] Weld and conclusion

[p396] P358 Check 5 permits the continuous full-strength weld branch when :

[p398] The required leg from this rule is  mm, below the supplied 10 mm. The specified weld must run continuously around the CHS perimeter.

[p399] Conclusion. The splice satisfies 750 kN. Plate bending governs at 1031.14 kN, giving ; the plate/bolt and bolt-only checks also pass.

[p400] C030 Column base under compression and shear

[p401] Route and load path

[p402] Use P358 Section 7.5, Checks 1–4, pp. 241–244 [3], BS EN 1993-1-8 Sections 6.2.2 and 6.2.5 [1], and BS EN 1992-1-1 Sections 3.1.6 and 6.7 with its UK NA [7]. The 4300 kN compression acts concentrically through direct column-to-plate bearing. The 100 kN shear acts at plate level and creates no specified overturning moment.

[p403] The plate is 600 × 600 × 50 mm S275, so use  MPa for the 50 mm thickness. The S355 305 × 305 × 137 column has , ,  and  mm; use  MPa. No normal compression is assigned to the fillet welds.

[p404] Required bearing area

[p405] Use the supplied  and . Under the UK NA,  and  [7]:

[p410] The column gross compression check is  kN, exceeding 4300 kN. This is a cross-section check at the base; column buckling requires member data outside this local task.

[p411] Effective bearing area and plate thickness

[p412] For a conservative explicit geometric model, omit the root fillets and form the union of effective strips around the rectangular flanges and web. This excludes any benefit from the fillets. Before overlap, it gives the P358 Check 2 form :

[p415] P358 Section 7.2 recommends 6 mm clearance for holding-down bolts, so adopt 30 mm holes for the four M24 bolts. Their exact coordinates are not supplied. Deduct all four holes from the effective area even if a corner hole falls outside it; this is conservative and avoids relying on an unspecified corner position:

[p417] Set the net effective area equal to the required area:

[p420] Check the branch and plate boundaries:

[p423] There is no overlap of the opposing flange strips and no truncation by the plate edges. P358 Check 3 gives:

[p426] As an independent capacity check, the supplied plate thickness permits:

[p430] The corresponding utilization is .

[p431] Column to plate weld in shear

[p432] The plan specifies an 8 mm fillet and a nominal 100 mm length in the web region. Conservatively credit only 100 mm total weld length aligned with the shear; the additional flange welds and any mirrored web segment add no credited resistance here. Take , conservatively using the S355 value with the weaker S275 ultimate strength of 410 MPa [1, Table 4.1; 3, Check 4].

[p437] The credited weld utilization is 0.956. The direct-bearing compression does not have to be carried through this weld.

[p438] Shear transfer to the foundation

[p439] The foundation-side shear path needs an explicit bedding assumption. Adopt sand-cement mortar under the plate. BS EN 1993-1-8 Section 6.2.2(6) permits  for that material [1]:

[p441] The required friction coefficient is only . Under the adopted bedding, the four holding-down bolts have no design shear or uplift demand from these specified actions. Anchor embedment, concrete breakout and erection loads cannot be checked from the supplied bolt designation alone and are not credited for the load path used here.

[p442] The prescribed bearing factors also depend on suitable grouting and foundation geometry. P358 Check 1 associates  with foundation depth at least  mm and edge distances at least  mm. For , a grout layer below 50 mm must have compressive strength at least  MPa and thickness below  mm; thicker grout requires at least  MPa [1, Section 6.2.5(7); 3, Check 1]. The adopted factors are supplied by the task, while those installation dimensions and grout properties remain conditions of their physical use.

[p443] Conclusion. The base plate, direct-bearing compression and credited weld resistances satisfy the stated actions. Foundation-side shear transfer also passes with the explicitly adopted sand-cement bedding. The result depends on that bedding and on the conditions behind the prescribed bearing factors; anchor/foundation details beyond this load path are not defined by the task.

[p444] References

[p445] [1] BS EN 1993-1-8:2005, incorporating corrigenda, and UK National Annex. Design of joints. Table 2.1; Sections 3.4–3.8 and 3.10.2; Tables 3.3 and 3.4; Sections 4.5.1–4.5.3 and Table 4.1; Sections 6.2.2, 6.2.4, 6.2.5 and 6.2.7.1. Standard text.

[p446] [2] BS EN 1993-1-1:2005 and the relevant first-generation amendments and UK National Annex. General rules and rules for buildings. Section 3.2.1; Table 5.2; Sections 6.2.3, 6.2.4, 6.2.6 and 6.3.1; UK NA.2.4 and NA.2.15. Shear-buckling screening also uses BS EN 1993-1-5:2006 Section 5.1 and UK NA.2.4, with eta equal to 1.0.

[p447] [3] SCI P358, 2014 reprint. Joints in Steel Construction, Simple Joints to Eurocode 3. General design procedures only: Section 4.7, pp. 83–95; Section 5.5, pp. 113–135; Sections 6.5/6.6, pp. 175–196; Sections 6.7/6.8, pp. 197–207; Sections 7.2–7.5, pp. 237–244; Appendices A–C, pp. 277–280. The numbered checks cited in each case identify the adopted equations and branches. Publication.

[p448] [4] SCI P363, reprinted March 2015. Steel Building Design, Design Data, in accordance with Eurocodes and the UK National Annexes. Tables B-4/B-5 and B-8/B-9 for UB/UC dimensions and properties; explanatory Notes 5.1, 5.2 and 11.1 for factors, material strengths and bolts. Publication.

[p449] [5] BS EN 10025-2:2004, Table 7. Minimum mechanical properties of S275 and S355 rolled products, including thickness-dependent yield strengths. Values are used through BS EN 1993-1-1 Section 3.2.1 and its UK NA. SCI Blue Book material-strength explanation.

[p450] [6] BS EN ISO 4014 dimensional data for ordinary M20 hexagon bolts, with corresponding nut dimensions. Nominal width across flats 30 mm and minimum width across points 32.95 mm are used for the conservative no-washer prying and punching dimensions. Manufacturer dimensional data.

[p451] [7] BS EN 1992-1-1:2004 and UK National Annex. Sections 3.1.6 and 6.7; UK values alpha cc equal to 0.85 and gamma c equal to 1.5. The column-base application is reproduced in P358 Section 7.5, Check 1.

[p452] [8] BS EN 1991-1-7:2006 and UK National Annex. Annex A.6, vertical tying of columns. The splice application and accidental resistance factor are given in SCI P358 Section 6.4, Section 6.5 Check 6, Section 6.6 Check 8 and Appendix A.


Table 1


No | Case | Subject

11 | C019 | Full depth end plate under vertical shear

12 | C020 | Full depth end plate under tying force

13 | C022 | Fin plate to a column web under tying force

14 | C024 | Two fin plates to a CHS column

15 | C025 | Bearing column splice under compression

16 | C026 | Bearing column splice with net flange tension

17 | C027 | Non bearing column splice

18 | C028 | RHS end plate splice in tension

19 | C029 | CHS end plate splice in tension

20 | C030 | Column base under compression and shear


Table 2


Bolt | Standard hole | Tensile stress area | Single shear at ULS | Tension at ULS

M20 | 22 mm | 245 mm² | 94.080 kN | 141.120 kN

M24 | 26 mm | 353 mm² | 135.552 kN | 203.328 kN


Table 3


Section | Depth h | Width b | Web thickness | Flange thickness | Root radius | Area in mm²

406 × 178 × 74 UKB | 412.8 | 179.5 | 9.5 | 16.0 | 10.2 | 9450

533 × 210 × 92 UKB | 533.1 | 209.3 | 10.1 | 15.6 | 12.7 | 11700

305 × 305 × 137 UKC | 320.5 | 309.2 | 13.8 | 21.7 | 15.2 | 17400

305 × 305 × 118 UKC | 314.5 | 307.4 | 12.0 | 18.7 | 15.2 | 15000

254 × 254 × 73 UKC | 254.1 | 254.6 | 8.6 | 14.2 | 12.7 | 9310


Table 4


Component | Verified tying resistance

Plate and bolts using the lower-bound effective length | 809.74 kN

Supported beam web | 1348.38 kN

Both flange weld groups together | 586.95 kN

Supporting column web | 405.39 kN


Table 5


Component | t | e | Ant 1 | Anv 1 | Ant 2 | Anv 2 | Anet

Fin plate | 10.0 | 50 | 1440 | 780.0 | 1730.0 | 390.0 | 2020

Beam web | 9.5 | 40 | 1368 | 551.0 | 1643.5 | 275.5 | 1919


Table 6


Component | Block path 1 | Block path 2 | Net section | Minimum

Fin plate | 660.57 | 706.74 | 677.62 | 660.57

Beam web | 597.37 | 656.32 | 643.74 | 597.37


Table 7


Quantity | Left | Right

Design shear and separate tying force | 200 kN | 300 kN

Plate width | 100 mm | 160 mm

Plate height | 290 mm | 360 mm

Bolt rows n1 | 4 | 5

Bolt lines n2 | 1 | 2

Total bolts n | 4 | 10

Vertical pitch p1 | 70 mm | 70 mm

Horizontal pitch p2 | Not applicable | 60 mm

First bolt line from CHS face zp | 50 mm | 50 mm

Group eccentricity z | 50 mm | 80 mm

First bolt line from beam end | 40 mm | 40 mm

Outer plate edge distance | 50 mm | 50 mm


Table 8


Side and component | t | k1 v | Alpha v | F v | k1 h | Alpha h | F h

Left plate | 10.0 | 2.5000 | 0.606061 | 99.394 | 2.5 | 0.757576 | 124.242

Left beam web | 9.5 | 2.5000 | 0.606061 | 94.424 | 2.5 | 0.606061 | 94.424

Right plate | 10.0 | 2.118182 | 0.606061 | 84.214 | 2.5 | 0.659091 | 108.091

Right beam web | 10.1 | 2.118182 | 0.606061 | 85.056 | 2.5 | 0.606061 | 100.388


Table 9


Component | Numerical substitution | Group resistance

Left plate | 4 divided by sqrt of (1/99.394)² plus (0.857143/124.242)² | 327.89 kN

Left web | 4 divided by sqrt of (1/94.424)² plus (0.857143/94.424)² | 286.77 kN

Right plate | 10 divided by sqrt of (1.224299/84.214)² plus (1.046729/108.091)² | 572.48 kN

Right web | 10 divided by sqrt of (1.224299/85.056)² plus (1.046729/100.388)² | 562.63 kN


Table 10


Quantity | Left | Right

Gross area hp tp in mm² | 2900 | 3600

Av net in mm² | 2020 | 2500

Anv in mm² | 1730 | 2210

Ant in mm² | 390 | 770

Gross shear resistance in kN | 362.55 | 450.06

Net shear resistance in kN | 434.69 | 537.99

Block shear resistance in kN | 347.36 | 494.38

Governing plate shear resistance in kN | 347.36 | 450.06


Table 11


Check | Left | Right

Net area Av minus n1 d0 tw in mm² | 3348.4 | 4612.64

Gross shear resistance Av 275 divided by sqrt 3 in kN | 664.36 | 908.75

Net shear resistance Anet 410 divided by 1.1 sqrt 3 in kN | 720.56 | 992.61


Table 12


Component | Ant 1 | Anv 1 | Ant 2 | Anv 2 | Anet

Left plate | 1440 | 780.0 | 1730.0 | 390.0 | 2020

Left web | 1368 | 551.0 | 1643.5 | 275.5 | 1919

Right plate | 1920 | 1540.0 | 2210.0 | 770.0 | 2500

Right web | 1939.2 | 1353.4 | 2232.1 | 676.7 | 2525


Table 13


Component | Block path 1 | Block path 2 | Net tension | Minimum

Left plate | 660.57 | 706.74 | 677.62 | 660.57

Left web | 597.37 | 656.32 | 643.74 | 597.37

Right plate | 960.14 | 945.98 | 838.64 | 838.64

Right web | 937.67 | 939.41 | 847.02 | 847.02


Table 14


Tying check | Left | Right

Bolt group n 0.6 fub As divided by 1.1 | 427.64 kN | 1069.09 kN

Plate bearing n Fh 1.25 divided by 1.1 | 564.74 kN | 1228.31 kN

Beam bearing n Fh 1.25 divided by 1.1 | 429.20 kN | 1140.77 kN