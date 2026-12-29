[p1] Logic Level Responses

[p2] GPT 6.1 SoL Ultra

[p3] 89 steel design case responses

[p4] Case index

[p5] C001 Beam restrained at the bottom flange only

[p6] Verification route and interpretation

[p7] Check classification, cross-section resistance and lateral torsional buckling. Use SCI P360 Section 3.3 [6] for positively connected bottom flanges. Treat the suspended-load case as normal loading, conservatively ignoring its stabilizing benefit. The top-flange load is covered by the increased effective length; no additional load-height reduction is applied.

[p8] The section is a 305 × 165 × 46 UKB in S275. The supplied design load of 55 kN already includes the self-weight allowance. The support spacing is 7 m.

[p9] Section properties

[p14] Classification

[p15] Under BS EN 1993-1-1 Table 5.2 [2]:

[p19] The section is Class 1 in major-axis bending.

[p20] Actions and cross section resistance

[p22] Under Sections 6.2.5 and 6.2.6 [2]:

[p26] Since , no bending reduction for shear is required under Section 6.2.8. The shear-buckling screening ratio is .

[p27] Lateral torsional buckling

[p28] Use  for a central point load, from SCI P362 Table 6.4 [7]. Since , use LTB curve b with .

[p29] SCI P360 Section 3.3 gives the following effective lengths for the positive bottom-flange connection [6]:

[p32] Substitution into the common critical-moment and resistance equations gives:

[p33] For example, the first slenderness is , and its resistance is . The second resistance is .

[p34] Conclusion. The beam passes the suspended-load case. The top-flange-load case does not satisfy the adopted buckling verification.

[p35] C005 Fully restrained beam with concentrated and distributed loads

[p36] Verification route

[p37] Use BS EN 1990 Equation (6.10) [1], then check classification, bending, shear, transverse web resistance and variable-action deflection. Equation (6.10) is an accepted conservative alternative to the paired Equations (6.10a) and (6.10b). Treat the dependent variable loads as one simultaneous leading action.

[p38] The section is a 533 × 210 × 92 UKB in S275, fully restrained laterally, spanning 6500 mm.

[p39] Section properties and design actions

[p47] Classification and cross section checks

[p48] Under Table 5.2 [2]:

[p50] The section is Class 1 in bending.

[p55] No bending reduction for shear is required. LTB is prevented by the specified continuous lateral restraint.

[p56] For shear buckling, use  under UK NA.2.4 to BS EN 1993-1-5 [3, 12]:

[p58] Transverse web resistance

[p59] Use BS EN 1993-1-5 Sections 6.2 to 6.6 [3], with the competing loaded-length checks described in SCI P363 explanatory note 9.1 [5]. There are no longitudinal stiffeners.

[p64] Both calculated slendernesses below exceed 0.5, confirming the nonzero  branch.

[p65] End supports

[p66] The specified stiff bearing length is  and end distance is .

[p70] The competing effective loaded lengths are:

[p74] Thus :

[p77] Central point load

[p78] The specified stiff bearing length is . Adopt the conservative long-panel value .

[p83] For transverse force acting with compression-flange bending, Section 7.2 gives:

[p85] The flange-induced web-buckling check in Section 8 also passes:

[p87] Serviceability

[p88] Use only the specified variable actions, consistent with the construction-stage information and the stated limit. BS EN 1993-1-1 UK NA.2.23 and SCI P362 Section 7.2 give the relevant variable-action deflection basis [2, 7].

[p92] Conclusion. The beam passes bending, shear, transverse web resistance and the specified deflection limit.

[p93] C007 Beam restrained at the supports and load points

[p94] Verification route and interpretation

[p95] Use Equation (6.10) [1], verify cross-section resistance, then check each 3 m restraint interval for LTB. Adopt effective fork restraint at the specified restraint locations, free warping and . Treat the secondary-beam web connections as non-destabilizing load introduction.

[p96] The section is a 457 × 191 × 82 UKB in S275. The beam spans 9 m, with B and C at 3 m and 6 m respectively.

[p97] Section properties

[p102] Actions and analysis

[p110] The shear changes from positive to negative at B, so the maximum design moment is 396.45 kNm.

[p111] Classification and cross section checks

[p112] Under Table 5.2 [2]:

[p114] The section is Class 1 in bending.

[p119] No shear reduction of bending resistance is required. Also, , so shear buckling does not govern [3, 12].

[p120] Lateral torsional buckling

[p121] Adopt  conservatively for every segment, as permitted by SCI P360 Section 2.4 [6]. Since , use curve c with .

[p122] For , the common critical-moment equation gives:

[p127] Serviceability

[p128] Superpose the simply supported beam deflections from 60 kN at  and 30 kN at .

[p129] For a point load  at distance  from the left support, with :

[p131] For , use the symmetric expression:

[p133] Between B and C, differentiating the combined deflection gives:

[p135] At this position:

[p137] This is below both  and , the usual UK suggested limits for brittle-finish and other beams respectively [2, UK NA.2.23; 7, Table 7.1]. The finish category is not identified in the prompt.

[p138] Conclusion. The beam passes the member strength checks and both quoted deflection criteria. Local connection resistance requires the connection dimensions, which are not supplied.

[p139] C009 Combined bending and eccentric torsion

[p140] Verification route and interpretation

[p141] Use the prescribed simplified flange-couple model. Distribute the applied torque through opposing lateral forces in the flanges, ignoring St Venant resistance in that distribution. Then apply BS EN 1993-1-1 Section 6.3.3 with  [2]. Retain the supplied torsional end restraints and free warping. A separate rigorous torsional analysis and vertical deflection calculation are outside the stated task.

[p142] The section is a 254 × 254 × 89 UKC in S275, spanning 4 m. The variable point load acts at mid-span, 75 mm from the web centreline, at bottom-flange level.

[p143] Section properties

[p149] Since , use  [2, UK NA.2.4; 7, Table 4.1]. The flange ratio is ; the web is also Class 1 in bending. Adopt Class 1.

[p150] Design actions

[p155] Simplified torsional action

[p156] The flange-centroid spacing is:

[p158] The opposing lateral point force in each flange is:

[p160] The maximum lateral bending moment in each flange is:

[p162] One flange has approximately half the whole-section minor-axis modulus. Therefore the equivalent whole-section flange-bending demand is:

[p164] Cross section and shear checks

[p167] A conservative elastic normal-stress check gives:

[p169] The flange shear associated with the lateral couple is:

[p172] For vertical shear:

[p175] The shear-buckling screening ratio is  [3, 12].

[p176] Member stability

[p177] Use the standard elastic critical-moment calculation for major-axis stability, taking  conservatively and ignoring the stabilizing bottom-flange load height. Since , use curve b.

[p180] For Annex B Method 2, conservatively take all equivalent uniform moment factors as 1.0. With zero axial force:

[p182] Equations (6.61) and (6.62) become:

[p185] Conclusion. The beam passes the prescribed simplified combined bending-and-torsion assessment.

[p186] C011 Pin ended column without intermediate restraint

[p187] Verification route and section properties

[p188] Check classification, cross-section compression, flexural buckling about both axes and torsional buckling [2]. The section is a 356 × 368 × 129 UKC in S355, with a design compression force of 3500 kN and a length of 6000 mm.

[p192] Use  because  [2, UK NA.2.4; 7, Table 4.1].

[p193] Classification and cross section resistance

[p196] The flange is Class 3.

[p198] The web is Class 2. The complete section is therefore Class 3.

[p200] Buckling

[p201] Adopt , with free warping at the pins. Since  and , Table 6.2 gives curve b about y and curve c about z. Use curve c for the torsional check under Section 6.3.1.4.

[p206] Applying the common compression-buckling equations:

[p208] Conclusion. The column is adequate. Minor-axis flexural buckling governs.

[p209] C012 Column with a mid height restraint

[p210] Verification route and restraint interpretation

[p211] Use the specified restraint directions:

[p213] The tie does not reduce the major-axis buckling length. Check classification, cross-section compression and all three independent buckling modes [2].

[p214] The section is a 305 × 305 × 97 UKC in S275, carrying a ULS compression force of 2850 kN.

[p215] Section properties and classification

[p221] The section is Class 2 under Table 5.2 [2].

[p222] Cross section resistance and buckling

[p224] Use curves b and c for major- and minor-axis buckling respectively, and curve c for torsional buckling.

[p230] Conclusion. The column is adequate with the specified tie. Minor-axis flexural buckling governs.

[p231] C013 Column under compression and biaxial bending

[p232] Verification route

[p233] Check the cross-section, both flexural buckling modes, torsional buckling, LTB and both Section 6.3.3 interaction equations. Select Annex B Method 2, permitted by UK NA.2.21 [2].

[p234] The section is a 203 × 203 × 46 UKC in S275. Use the supplied design force of 590 kN, major-axis moment of 30 kNm and minor-axis moment of 1 kNm. Both moments vary linearly from zero to their peak values.

[p235] Section properties

[p241] Classification and cross section check

[p243] The section is Class 1, including under uniform compression.

[p244] A conservative elastic check at the end carrying both peak moments gives:

[p249] The corresponding end-moment shears are only  and ; they do not require a bending-resistance reduction.

[p250] Compression buckling

[p251] Use  for both axes and torsion, with fork restraint and free warping. Adopt curves b, c and c respectively [2, Table 6.2 and Section 6.3.1.4].

[p252] For example:

[p256] Lateral torsional buckling

[p257] For the linear zero-to-maximum moment diagram, SCI P362 Table 6.4 gives  [7]. Use curve b:

[p260] Interaction factors

[p261] Table B.3 gives:

[p264] Use the torsionally susceptible I/H-section branches in Annex B, Tables B.1 and B.2 [2]:

[p269] Member interaction checks

[p272] Conclusion. The column passes. Equation (6.62) governs, with limited reserve under the adopted properties and restraints.

[p273] C014 Beam column with a midpoint restraint

[p274] Verification route and interpretation

[p275] Use elastic section resistance and Annex B Method 2 [2]. Interpret the end pins as fork restraints with free warping. The midpoint restraint divides the minor-axis and LTB lengths into 3 m segments, while the major-axis buckling length remains 6 m.

[p276] The section is a 457 × 191 × 67 UKB in S355. The supplied ULS actions are a 92 kN mid-span point load, 1.8 kN/m over 6 m, and 1100 kN compression.

[p277] Section properties and actions

[p284] Combined action classification

[p287] The flange ratio is , so the flange is Class 1. For the web:

[p289] The plastic compression fraction is:

[p291] The Class 2 limit from Table 5.2 is:

[p293] Therefore plastic section resistance is not adopted. The elastic web-edge stresses are:

[p297] The Class 3 limit is:

[p299] Use Class 3 properties for the combined member verification. Gross area with elastic section moduli is used for the combined Class 3 member check [2, Table 6.7; 13].

[p300] Cross section and shear

[p305] No shear-buckling calculation or bending reduction for shear is required [2, Sections 6.2.6 and 6.2.8; 3, UK NA.2.4].

[p306] Compression buckling

[p308] Since  and , adopt curve a about y, curve b about z, and curve b for torsion [2, Table 6.2 and Section 6.3.1.4].

[p310] Lateral torsional buckling of either half

[p311] Conservatively use ,  and curve c [2, UK NA.2.17; 6, Section 2.4].

[p315] Interaction factors and checks

[p316] Use , a conservative bound for the central-point-load/UDL moment diagram, and  [2, Table B.3].

[p318] For Class 3, Annex B gives:

[p321] The minor-axis moment is zero, so the  and  terms vanish.

[p324] Conclusion. The beam-column passes the stated member verification. Equation (6.62) governs.

[p325] C015 Lower storey column in simple construction

[p326] Verification route

[p327] Determine nominal moments from eccentric beam reactions, distribute them between adjacent storeys, then use the simplified column interaction in NCCI SN048b Section 1 [9] and SCI P362 Section 6.3.4 [7]. Nominal eccentricities and stiffness-based moment distribution follow NCCI SN005a Section 2 [10].

[p328] The section is the same 203 × 203 × 46 UKC in S275 used in C013. It is Class 1, with:

[p331] The column is nominally pinned at level 1 and is continuous through level 2. The lower and upper storey heights are 5 m and 3 m, respectively. The same section is used above and below the joint.

[p332] Axial load

[p333] The supplied ULS forces give:

[p335] Include the current 5 m column’s self-weight, taking steel unit weight as  [7, Table 3.1]:

[p338] This assumes the supplied upper-storey force does not include the lower-storey column’s own weight.

[p339] Nominal moments at level 2

[p340] Take reactions 100 mm from the appropriate column face [7, Section 6.3.4; 10, Section 2]:

[p342] Beam 2 creates major-axis bending:

[p344] The opposing web-face reactions create the net minor-axis moment:

[p346] For the same section above and below the joint:

[p348] Use the actual stiffness proportions rather than an equal split [10, Section 2]:

[p352] The lower-storey diagrams are linear from zero at the pinned base to these values at level 2.

[p353] Cross section check

[p356] Stability resistances

[p357] Use . The independent compression results, with the properties and curves stated in C013, are:

[p358] The triangular major-axis moment diagram gives  [7, Table 6.4]:

[p361] Applicability and simplified interaction

[p362] For the pinned-base case, . The additional applicability condition is [7, Section 6.3.4(2); 9, Section 2.2.5]:

[p364] The rolled section, classification, linear moment diagrams and floor restraints also satisfy the method’s conditions. Hence:

[p367] Conclusion. The specified 203 × 203 × 46 UKC is adequate between levels 1 and 2.

[p368] C017 Partial depth end plate under tying force

[p369] Verification route

[p370] Use SCI P358 Section 4.5, Checks 11 to 14 [8], including all three plate/bolt failure modes, beam-web tension, welds and supporting column-web resistance. This is a tying verification. Following P358 Appendix A, use ultimate strengths and . Check tying separately from normal vertical shear.

[p371] Geometry and material

[p374] There are four rows with two bolts per row, giving eight M20 grade 8.8 bolts. The transverse gauge is 90 mm and the vertical pitch is 70 mm.

[p376] For S275, use . From the section tables:

[p378] For equal-leg 6 mm fillet welds:

[p380] The plate depth satisfies the P358 detailing recommendation:

[p382] The edge distances of 40 and 30 mm and pitches of 70 and 90 mm exceed the relevant minimum values for 22 mm holes under BS EN 1993-1-8 Table 3.3 [4].

[p383] Check 11 End plate and bolts

[p384] With no washers, adopt the minimum M20 head/nut width across points  from ISO bolt dimensional data [11]:

[p386] The T-stub dimensions are [8, Check 11]:

[p389] The effective-length limits are:

[p393] The T-stub bending resistance is:

[p396] Per-bolt tension resistance is:

[p399] The three failure modes are:

[p404] The plate/bolt component resistance is therefore 380.40 kN.

[p405] As an additional punching check, BS EN 1993-1-8 Table 3.4 [4] gives, using :

[p407] Punching does not reduce the adopted bolt resistance.

[p408] Check 12 Supported beam web

[p411] Check 13 Welds

[p412] The P358 full-strength weld-size requirement is satisfied:

[p414] An additional conservative numerical weld check uses ordinary ULS weld factors. BS EN 1993-1-8 Section 4.5.3.3 and Table 4.1 [4] give:

[p416] With two vertical weld runs:

[p419] Check 14 Supporting column web

[p420] Use the P358 yield-line expression [8, Check 14]:

[p422] The column-web bending resistance per unit width is:

[p426] Hence:

[p429] The factor 1.5 is the prescribed P358 allowance within this supporting-web model.

[p430] Governing resistance

[p432] Conclusion. The connection passes the tying-force verification. End-plate yielding, Mode 1, governs.

[p433] C019 Full depth end plate under vertical shear

[p434] Route and geometry

[p435] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, pp. 84–89 [3]. The design shear is 400 kN upward. Use a concentric bolt-group shear model with the P358 0.8 reduction for incidental bolt tension. No external moment is specified. The plate is welded to the web and flanges and has full depth 412.8 mm.

[p436] There are eight M20 bolts in four rows, , , , , and side distance  mm. The bolt levels below the beam top are 90, 160, 230 and 300 mm. The bottom distance is  mm. The column is not near its top, as specified.

[p437] P358 Check 1 allows a 10 mm S275 end plate and a 90 mm gauge. For BS EN 1993-1-8 Table 3.3 [1], the minimum end/edge distance is  mm; the minimum longitudinal and transverse pitches are  and  mm. All supplied dimensions exceed these minima.

[p438] Weld and supported beam web

[p439] P358 Check 2 requires  for an S275 beam [3]:

[p441] The web weld meets the prescribed shear rule. The assumed flange welds provide the full-depth detail; a separate tying load is not part of C019.

[p442] P358 Check 4 and BS EN 1993-1-1 Section 6.2.6 [2, 3] give:

[p446] The screening ratio  is below ; shear buckling does not require a separate reduction under BS EN 1993-1-5 Section 5.1 and its UK NA.

[p447] Bolt shear and bearing

[p448] P358 Check 8 [3] gives  kN per bolt and  kN. For bearing, the pitch controls in the load direction:

[p450] The upper plate edge is 90 mm away, giving ; the lower edge is still farther away. For the end plate:

[p453] For the column web, Check 8 permits :

[p455] Both bearing resistances exceed 75.264 kN. Therefore:

[p457] Local column web shear

[p458] P358 Check 10 [3] checks each side of the bolt group for  kN. With no nearby top edge,  mm and  mm:

[p463] The local resistance on each side is 777.82 kN, exceeding 200 kN. Global column actions are not specified and are not introduced into this local connection check.

[p464] Conclusion. The connection satisfies the 400 kN shear verification. The governing calculated connection resistance is 602.11 kN from bolt shear, giving .

[p465] C020 Full depth end plate under tying force

[p466] Route and interpretations

[p467] Use P358 Section 4.7, Checks 1 and 11–14, pp. 84 and 90–94, with Appendix A [3]. The tying force is 350 kN. The eight bolts, 150 × 10 mm plate, beam and column are the same as in C019. Use , no washers, and 6 mm fillet welds on both sides of each flange. The beam web weld verification is excluded by the task; the supported web itself remains a required component check.

[p468] Plate and bolts

[p469] For the T-stub dimensions, use the weld-leg setting-out in P358 Figure 7. With  mm:

[p472] The upper and lower flange distances to the adjacent bolt rows are  mm and  mm. The plastic-distribution limit in Check 1 is:

[p474] Check 11 defines each flange-end contribution as a maximum containing . Adopt this lower-bound contribution at both ends, taking no enhancement from the chart parameter . This deliberately gives a conservative plate resistance and avoids an imprecise chart interpolation; both flange distances are therefore covered by the same lower bound [3, Check 11].

[p478] There are two sides of the web, so  mm. For ordinary M20 heads/nuts without washers, use a conservative width across points of 32.95 mm from BS EN ISO 4014 dimensional data [6]:

[p482] The three P358/BS EN 1993-1-8 Table 6.2 modes are:

[p486] Thus the conservatively verified plate/bolt resistance is 809.74 kN. For punching under the head/nut, take  mm [1, Table 3.4; 6]:

[p488] Beam web and flange welds

[p489] P358 Check 12 gives:

[p491] Under Check 13, each flange weld group resists half the tying force, 175 kN. The effective width is the smaller of the beam flange and plate widths,  mm. With  mm:

[p494] The welds connect the plate to both faces of each flange as required to support the adopted yield-line model. No web weld capacity is added to these flange-group resistances.

[p495] Supporting column web

[p496] P358 Check 14 uses ,  mm. The factor 1.5 is part of its allowance for axial compression in the column:

[p502] Conclusion. The 350 kN tying force passes. Supporting column-web bending governs, with .

[p503] C022 Fin plate to a column web under tying force

[p504] Route and geometry

[p505] Use P358 Section 5.5, Checks 1 and 11–14, pp. 114 and 130–133 [3]. The tying force is 175 kN. The four M20 bolts form one vertical line;  mm, , , and horizontal plate end distance is 50 mm. The separate 50 mm dimension above the plate locates the plate; it is not added to its height.

[p506] The beam-web distance to the beam end is the supplied 40 mm. For tearing, use a conservative 290 mm effective web strip with 40 mm vertical end distances, following the permitted  approximation in Check 12. No benefit is taken from the intact flanges or the extra web above the plate. Both BS EN 1993-1-8 minima and the P358 40 mm standard end-distance detail are satisfied. Also  mm.

[p507] Plate and beam web tearing

[p508] Check both P358 block paths and net-section tension. With , ,  [3, Checks 11 and 12]:

[p512] For each path, ; net resistance is . All areas below are mm² and resistances are kN.

[p513] For example, the plate’s first path is:

[p515] The table supplies both areas and common numerical stress multipliers, so each independent path can be reproduced directly.

[p516] Bolt shear and bearing

[p517] P358 Check 11 gives:

[p519] For horizontal bearing, . There is no horizontal pitch term because there is one bolt line.

[p523] Weld and column web

[p524] The P358 Check 8 full-strength rule, retained by Check 13 for tying, requires . Here  mm. The tying-specific rule in Appendix C.3 is weaker,  mm; the adopted weld satisfies both [3].

[p525] For the supporting web, P358 Check 14 gives:

[p529] Conclusion. All tying components satisfy 175 kN. The supporting column web governs at 411.68 kN, giving .

[p530] C024 Two fin plates to a CHS column

[p531] Route and model

[p532] Use P358 Section 5.5, Checks 1–4, 8, 10–13 and 16 [3]. Checks for notched beams do not apply: neither beam is shown notched. Check each connection for its own shear and for an independent tying force equal to that shear. Use the short-fin-plate branch based on the distance to the first bolt line, rather than the bolt-group centroid.

[p533] The S355 CHS is 244.5 × 12.5 mm. The left beam is the 406 UKB and the right beam is the 533 UKB in the common properties table. Fin plates are S275, 10 mm thick; bolts are M20 8.8,  mm. The beam-end gap is 10 mm.

[p534] The right eccentricity is  mm. The heights satisfy  and  mm. End distances are 40 mm, and the 70/60 mm pitches exceed the Table 3.3 minima 48.4/52.8 mm [1]. For conservative beam-web bearing, use an effective vertical end distance of 40 mm; no favourable flange contribution is needed.

[p535] Eccentric bolt group under shear

[p536] P358 Check 2, using its elastic group model, gives:

[p538] For the single line,  and . Thus:

[p541] For two lines:

[p547] Directional bearing under shear

[p548] Use P358 Check 2 and the common bearing equations. The following table gives every adopted coefficient and per-bolt resistance; vertical and horizontal directions are labelled v and h. The resistance calculation is  kN.

[p549] For traceability, , , , and . The remaining  values reach the 2.5 cap. The vertical pitch term is , so the 40 mm end distance controls the vertical alpha.

[p550] The directional group resistance is:

[p552] Each result exceeds its respective 200 or 300 kN action.

[p553] Fin plate shear and bending

[p554] P358 Check 3 uses the following three shear resistances [3]:

[p557] Here  and . The tension areas are  mm² on the left and  mm² on the right.

[p558] The factor 1.27 is the P358 allowance for nominal moment. For bending,  and  mm, so the Check 3 bending screen is satisfied. Both plates have  mm and use the short-plate stability branch. Its numerical resistance is still verified:

[p563] The final force conversions in these two equations are to kN. No long-plate reduction curve is invoked because the first-line projection, not , selects that branch.

[p564] Supported beam webs and CHS wall under shear

[p565] P358 Check 4 uses the complete unnotched web shear areas:

[p567] Block shear at a notch and notch stability checks do not apply. The short-plate branch also removes the additional long-plate beam-web interaction check, P358 Check 4, p. 123. The web shear-buckling screens are  and , both below 66.56 [2; BS EN 1993-1-5 Section 5.1 and UK NA].

[p568] Check 8 requires ; the two-sided 8 mm welds give  mm. For Check 10, use the combined load density over the smaller plate height as a conservative local-wall check:

[p571] The conservative punching condition in Check 10 is:

[p573] The 10 mm plate satisfies this condition. These are local CHS connection checks; no unspecified global column force is assigned.

[p574] Independent tying checks

[p575] Use . P358 Checks 11/12 require both block paths and the net tension section. The equations are the same as in C022, with  or 5. For the right-hand two-line group replace  by  in its shear-leg areas. The beam-web effective height is conservatively the plate height.

[p576] All areas are mm². Substitution into  and  gives:

[p577] For bolt shear and horizontal bearing, use the same horizontal coefficients already tabulated, omit the eccentric shear multiplier in this separate tying model, and replace 1.25 by 1.10:

[p578] For the right web tying bearing, the transverse row coefficient is 2.5 as in Check 12 and the horizontal alpha is ; hence  kN. The full-strength weld rule also covers tying, P358 Check 13.

[p579] P358 Check 16 gives the CHS wall resistance, including its 0.67 axial-force allowance:

[p583] Conclusion. Both connections pass the independent shear and tying checks. Left shear is governed by bolt shear, 285.72 kN, ; right shear is governed by gross fin-plate shear, 450.06 kN, . CHS wall resistance governs both tying checks:  and . The right tying check has little reserve under the adopted model.

[p584] C025 Bearing column splice under compression

[p585] Route and transfer of force

[p586] Use P358 Section 6.5, Checks 1–6, pp. 176–183 [3], and BS EN 1993-1-8 Section 6.2.7.1(14) [1]. The column ends bear on the division plate. Compression is transferred through those bearing surfaces, with the flange covers and bolts providing the required minimum splice resistance and alignment. The task assigns the 8 kN shear to friction and excludes a separate shear-resistance check.

[p587] Use the actual section dimensions from the common property table: upper , ,  mm; lower ,  mm. The specified fittings remain two 250 × 12 × 525 mm flange covers, 30 mm flange packs, four 90 × 90 × 8 × 150 mm cleats, 2 mm web packs and a 265 × 25 × 310 mm division plate. The web cleats are not credited in the following flange-only resistance calculation.

[p588] Detailing and division plate

[p589] P358 Check 1 recommends a cover height of at least  mm, satisfied by 525 mm. Its thickness requirement is  mm, satisfied by 12 mm. The 150 mm cleat length exceeds  mm. Each flange has four bolts on each side of the splice, arranged in two rows at 160 mm pitch and two lines at 150 mm gauge. Distances 40/50 mm exceed the 26.4 mm minimum; the pitches exceed 48.4/52.8 mm [1, Table 3.3].

[p590] The 250 mm cover width is 4.6 mm below the P358 full-flange-width recommendation  mm. Its specified geometry is retained in the calculations. The actual column-side transverse edge distance is  mm, so the 50 mm plate edge controls bearing.

[p591] For direct bearing between different serial sizes, adopt the 45 degree spread rule in P358 Check 1:

[p594] The specified 25 mm division plate is 0.70 mm too thin for this rule. Also, the nominal flange pack required by the depth difference is  mm, compared with the specified 30 mm; final fit-up must resolve this 0.2 mm difference. These dimensions are not silently rounded to compliance.

[p595] Net tension screen

[p596] P358 Check 2 uses permanent-action compression only for the net tension screen:

[p598] Since  kNm, no net flange tension occurs in this model. The direct-bearing route is appropriate, subject to the division-plate shortfall already identified.

[p599] Flange cover and bolt resistances

[p600] Calculate the tension properties as well, so the available structural-integrity resistance is established. P358 Checks 3/4 [3] give, for one flange cover:

[p602] For the conservative outer-edge block path, the 150 mm gauge exceeds  mm, so the outer-strip branch controls:

[p608] Thus  kN per cover. For the 30 mm pack, P358 Check 4 and BS EN 1993-1-8 Section 3.6.1(12) [1, 3] require a reduction because  mm:

[p611] The joint length is 160 mm, below  mm, so no long-joint reduction applies [1, Section 3.8]. Bearing coefficients are:

[p615] For the upper S355 flange, using the same conservative coefficients:

[p617] The thicker lower flange has still more bearing resistance. Therefore, on either side of one flange:

[p619] Minimum resistance and tying

[p620] P358 Check 5 and BS EN 1993-1-8 Section 6.2.7.1(14) require 25% of the total compression [1, 3]:

[p624] The minimum-resistance utilization is . The conservative ULS-based vertical tying resistance is also 541.90 kN. With the accidental bolt factor, the available bolt-controlled value is:

[p626] The cover gross resistance remains greater than this group resistance. C025 supplies no vertical tying demand from the storey reactions; comparison with that demand is therefore not available [3, Check 6; 8, Annex A.6].

[p627] Conclusion. The flange-cover and bolt minimum-resistance checks pass the supplied loads. The detail does not satisfy the adopted P358 division-plate sizing rule: 25 mm is less than 25.7 mm. Correct that thickness, or substantiate the original plate by a separate plate/load-transfer analysis, and resolve the noted fit-up and width departures before accepting the bearing splice.

[p628] C026 Bearing column splice with net flange tension

[p629] Route and geometry

[p630] Use P358 Section 6.5, Checks 1–6 [3]. The supplied geometry and material are the same as C025, including the 25 mm division plate and 30 mm packs. Use  kN,  kN and  kNm. The specified 60 kN shear is assigned to friction and is outside the separate shear-resistance check requested here.

[p631] The actual section interpretation and material strengths are stated in the common basis. C025’s dimensional calculations also apply: the cover height is sufficient, the 250 mm cover width is below the 254.6 mm recommendation, the nominal pack fit is short by 0.2 mm, and the division plate requires 25.7 mm under the adopted spread rule. No fitting dimension is changed for this verification.

[p632] Net tension and bolt category

[p633] P358 Check 2 gives:

[p636] This is a force in one flange cover, not 110 kNm acting directly on the bolts. Under P358 Check 3, the significance of net tension is assessed against the upper flange strength:

[p638] Ordinary non-preloaded bolts are therefore acceptable under this criterion; no slip-resistance category is selected. The use of permanent compression for this screen prevents variable compression from concealing the tensile condition.

[p639] Plate and fastener checks

[p640] The numerical development for the specified one-flange cover is:

[p646] The plate resistance is 825.00 kN, exceeding 52.9004 kN. P358 Check 4 gives:

[p649] With  and , the plate bearing resistance is 119.27 kN per bolt and the upper-column flange resistance is 161.79 kN per bolt, as independently developed in C025. Four bolts provide:

[p651] The tension utilization is . The 160 mm group length remains below  mm, so  [1, Section 3.8].

[p652] Minimum resistance and division plate

[p653] P358 Check 5 gives:

[p656] The minimum-resistance utilization is . The conservative available vertical tying resistances are 541.90 kN using ULS values and 615.80 kN with the accidental bolt factor; no vertical tying demand is supplied.

[p657] The division-plate requirement is independently repeated because this is a separate case:

[p659] Conclusion. The 52.90 kN net flange tension and the 25% minimum splice-resistance checks pass. The specified bearing detail still fails the adopted division-plate sizing rule and requires the same geometric resolution as C025. The passing flange checks do not establish adequacy of that unresolved bearing transfer.

[p660] C027 Non bearing column splice

[p661] Route and force distribution

[p662] Use P358 Section 6.6, Checks 1–8, pp. 185–196 [3], with BS EN 1993-1-8 Section 6.2.7.1(13) [1]. All normal force and moment cross the 10 mm gap through the cover plates. Use ordinary M24 bolts, Category A in shear, as slip is acceptable. Threads are conservatively included in each shear plane.

[p663] There are eight bolts connecting each column flange to each 250 × 12 × 690 mm cover. The 30 mm packs are retained; the actual depth offset is 30.2 mm as calculated in C025, so final fit-up must accommodate the 0.2 mm difference. The two 150 × 8 × 350 mm web covers share four double-shear bolts per column; the web packs are 2 mm thick. The supplied 400 kN floor load below the splice is used for the vertical tying check. It is not added to the 942 kN normal compression passing through the splice above that floor.

[p664] For the upper 73 kg/m column:

[p667] P358 Check 2 conservatively assigns the major-axis moment to a flange couple with lever arm  mm:

[p670] There is no net tension under the specified normal actions. The maximum web compression is:

[p672] Detailing and flange cover compression

[p673] P358 Check 1: the 690 mm cover height exceeds  mm; its 12 mm thickness exceeds both 10 mm and  mm. The 150 mm web-cover width exceeds  mm, and  mm. M24 exceeds  mm, satisfying the packing-related recommendation. End distances 50/40/35 mm exceed  mm; pitches 80/150 mm exceed the minimum 57.2/62.4 mm. The 250 mm flange-cover width remains 4.6 mm below the full-flange-width recommendation; it has adequate bolt edge distances and is assessed at its actual width.

[p674] The pitch across the gap is  mm. Since , do not set  by the stocky-plate exemption. Follow P358 Check 2:  mm, half-width 125 mm, weak-axis radius  mm, and buckling curve c with  [2, Section 6.3.1; 3, Check 2].

[p679] Flange tension resistance and bolt group

[p680] The tying and minimum-moment checks also need the tension resistance. Use the conservative two-shear-leg outer block path from BS EN 1993-1-8 Section 3.10.2 [1] and P358 Section 6.5 Check 3:

[p686] Thus  kN. For P358 Check 3:

[p689] The longitudinal group length is  mm, so no long-joint reduction applies. With  and :

[p691] The S355 upper flange gives  kN, and the lower flange is stronger in bearing. Thus:

[p693] Web covers and actual shear

[p694] P358 Checks 4/5 give a compression resistance per web cover of:

[p696] For the web bolts, packing is below  mm per shear plane, so . The two shear planes give:

[p698] For vertical bearing, use , ,  and  mm, taking the smaller outer edge distance for every bolt:

[p701] The upper column web is thinner and uses a conservative 150 mm wide effective strip:

[p703] For horizontal bearing in that strip,  and :

[p705] The column end is 50 mm from the nearest row; the group centre is 90 mm from the end. The four bolts have coordinates  mm, so  mm². Under the actual 8 kN shear,  kNmm. Combining axial web force and eccentric shear at the most highly loaded bolt gives:

[p709] Even a conservative linear bearing interaction gives . The lower 12 mm web has greater bearing resistance. The two web plates have mean direct compression  MPa and mean shear  MPa, giving  MPa.

[p710] Minimum major axis resistance

[p711] P358 Check 6 applies the minimum actions from BS EN 1993-1-8 Section 6.2.7.1(13). For the smaller column, . Its flange ratio is 7.77, between  and ; its web ratio is 23.3, below . Adopt Class 2 and plastic bending resistances [2, Table 5.2].

[p715] The minimum moments are 88.040 and 41.26875 kNm, and minimum shear is  kN. P358 treats these stiffness-related checks independently of the actual axial-force combination.

[p716] Using the conservative 254.1 mm flange lever arm in place of the larger cover-centre spacing:

[p720] The two web covers have major-axis shear resistance:

[p722] For the web bolt group,  kNmm. The maximum components are:

[p726] The conservative linear bearing check is . Thus the major-axis minimum shear check passes as well.

[p727] Minimum minor axis resistance

[p728] P358 Check 7 gives the elastic in-plane resistance of the two external flange covers:

[p730] Each flange bolt group resists half the minimum moment,  kNm. For eight bolts at  mm and  mm:

[p735] The conservative plate bearing resistance in either direction is at least 151.385 kN: the relevant minimum end distances are 50 mm, the vertical pitch is 80 mm and the gauge is 150 mm. Even the sum of directional bearing utilizations is .

[p736] The two flange covers have minor-axis shear resistance:

[p738] Each flange group takes 41.3131 kN shear at a lever arm  mm. Thus  kNmm and:

[p742] The sum of directional plate-bearing utilizations is . No packing reduction has been omitted from the bolt shear resistance.

[p743] Vertical tying and conclusion

[p744] P358 Check 8 assigns the 400 kN vertical tying force to the two flange covers, 200 kN per flange. Conservatively retain the ULS-based resistances:

[p746] The available conservative total tying resistance is  kN, giving .

[p747] Conclusion. The calculated normal-action, minimum-moment, minimum-shear and vertical-tying checks pass. Flange-cover compression utilization is ; the most demanding additional check shown is the conservative major-axis minimum-shear bearing interaction, 0.786. The 250 mm flange-cover width departs from the P358 recommendation to cover the full 254.6 mm flange width; retain that as an explicit detailing departure for resolution rather than claiming full standard-detail compliance.

[p748] C028 RHS end plate splice in tension

[p749] Route and detail eligibility

[p750] Use the semi-empirical cap-and-base procedure in P358 Section 6.7, Checks 1, 3, 4 and 5, pp. 198–201 [3]. This method includes prying for bolts along two parallel faces. Each side transfers the same 800 kN tensile action; the two outward arrows are an equilibrium pair and are not added to make 1600 kN.

[p751] The RHS is 200 × 100 × 8 in S355. There are two S275 end plates, each 280 mm high, 310 mm wide and 25 mm thick. Use  MPa because  mm. Six M24 bolts lie in two lines at 90 mm vertical pitch. The stated side distances are  mm and  mm; vertical plate end distances are  mm.

[p752] P358 Check 1 has a validated plate range  mm, satisfied by 25 mm. The detailing checks are:

[p755] The horizontal dimensions also close exactly:  mm; the vertical chain is  mm.

[p756] Plate and bolt interaction

[p757] P358 Check 3 gives:

[p761] Numerically:

[p767] The check passes, with .

[p768] Bolt group and weld

[p769] P358 Check 4 separately requires:

[p771] As an additional BS EN 1993-1-8 Table 3.4 punching check, use the deliberately low bound  mm; an ordinary bolt head/nut has a larger mean bearing diameter:

[p773] Under P358 Check 5, a continuous full-strength perimeter weld is adequate when . The 12 mm fillet gives:

[p775] Provide the specified weld continuously around the RHS perimeter. The minimum leg implied by this rule is  mm, below the supplied 12 mm. This full-strength branch does not require the alternative effective-length resistance calculation.

[p776] Conclusion. The splice satisfies the 800 kN tensile action under the adopted P358 method. Plate/bolt interaction governs at 867.23 kN.

[p777] C029 CHS end plate splice in tension

[p778] Route and geometry

[p779] Use P358 Section 6.8, Checks 1–5, pp. 203–207 [3]. This CHS model considers plate bending and prying, with evenly spaced bolts around the tube. The tensile force is 750 kN through the splice, not twice that value.

[p780] Use the supplied S355 CHS 273 × 6.3 mm, S275 20 mm plates, eight M24 8.8 bolts and a continuous 10 mm fillet weld. The S275 plate yield strength is  MPa. The bolt-circle and outer radii are:

[p782] Thus the plate outside diameter is  mm, as specified. The bolt pitch measured as the shorter chord is:

[p784] It satisfies  mm, P358 Check 1. Eight evenly spaced bolts exceed the minimum four. The radial plate edge distance is  mm [1, Table 3.3].

[p785] Plate resistance

[p786] P358 Check 2 defines:

[p793] Plate and bolt resistance

[p794] For P358 Check 3:

[p798] Use the unrounded logarithm in this substitution. P358 Check 4 independently gives the bolt-only resistance:

[p800] For punching, the conservative  mm bound gives [1, Table 3.4]:

[p802] Weld and conclusion

[p803] P358 Check 5 permits the continuous full-strength weld branch when :

[p805] The required leg from this rule is  mm, below the supplied 10 mm. The specified weld must run continuously around the CHS perimeter.

[p806] Conclusion. The splice satisfies 750 kN. Plate bending governs at 1031.14 kN, giving ; the plate/bolt and bolt-only checks also pass.

[p807] C030 Column base under compression and shear

[p808] Route and load path

[p809] Use P358 Section 7.5, Checks 1–4, pp. 241–244 [3], BS EN 1993-1-8 Sections 6.2.2 and 6.2.5 [1], and BS EN 1992-1-1 Sections 3.1.6 and 6.7 with its UK NA [7]. The 4300 kN compression acts concentrically through direct column-to-plate bearing. The 100 kN shear acts at plate level and creates no specified overturning moment.

[p810] The plate is 600 × 600 × 50 mm S275, so use  MPa for the 50 mm thickness. The S355 305 × 305 × 137 column has , ,  and  mm; use  MPa. No normal compression is assigned to the fillet welds.

[p811] Required bearing area

[p812] Use the supplied  and . Under the UK NA,  and  [7]:

[p817] The column gross compression check is  kN, exceeding 4300 kN. This is a cross-section check at the base; column buckling requires member data outside this local task.

[p818] Effective bearing area and plate thickness

[p819] For a conservative explicit geometric model, omit the root fillets and form the union of effective strips around the rectangular flanges and web. This excludes any benefit from the fillets. Before overlap, it gives the P358 Check 2 form :

[p822] P358 Section 7.2 recommends 6 mm clearance for holding-down bolts, so adopt 30 mm holes for the four M24 bolts. Their exact coordinates are not supplied. Deduct all four holes from the effective area even if a corner hole falls outside it; this is conservative and avoids relying on an unspecified corner position:

[p824] Set the net effective area equal to the required area:

[p827] Check the branch and plate boundaries:

[p830] There is no overlap of the opposing flange strips and no truncation by the plate edges. P358 Check 3 gives:

[p833] As an independent capacity check, the supplied plate thickness permits:

[p837] The corresponding utilization is .

[p838] Column to plate weld in shear

[p839] The plan specifies an 8 mm fillet and a nominal 100 mm length in the web region. Conservatively credit only 100 mm total weld length aligned with the shear; the additional flange welds and any mirrored web segment add no credited resistance here. Take , conservatively using the S355 value with the weaker S275 ultimate strength of 410 MPa [1, Table 4.1; 3, Check 4].

[p844] The credited weld utilization is 0.956. The direct-bearing compression does not have to be carried through this weld.

[p845] Shear transfer to the foundation

[p846] The foundation-side shear path needs an explicit bedding assumption. Adopt sand-cement mortar under the plate. BS EN 1993-1-8 Section 6.2.2(6) permits  for that material [1]:

[p848] The required friction coefficient is only . Under the adopted bedding, the four holding-down bolts have no design shear or uplift demand from these specified actions. Anchor embedment, concrete breakout and erection loads cannot be checked from the supplied bolt designation alone and are not credited for the load path used here.

[p849] The prescribed bearing factors also depend on suitable grouting and foundation geometry. P358 Check 1 associates  with foundation depth at least  mm and edge distances at least  mm. For , a grout layer below 50 mm must have compressive strength at least  MPa and thickness below  mm; thicker grout requires at least  MPa [1, Section 6.2.5(7); 3, Check 1]. The adopted factors are supplied by the task, while those installation dimensions and grout properties remain conditions of their physical use.

[p850] Conclusion. The base plate, direct-bearing compression and credited weld resistances satisfy the stated actions. Foundation-side shear transfer also passes with the explicitly adopted sand-cement bedding. The result depends on that bedding and on the conditions behind the prescribed bearing factors; anchor/foundation details beyond this load path are not defined by the task.

[p851] C031 Heavy UC column base

[p852] Input and verification route

[p853] Check the S355 305 by 305 by 283 UKC on an 800 by 800 by 90 S275 plate for  kN and  kN. The four anchors are M36 grade 8.8; the specified weld leg is 8 mm. P363 Tables B-8 and B-9 give , , ,  mm and  mm² [3].

[p854] The local column section is compact in compression: the tabulated flange and web ratios are 3.00 and 9.21, below  and  [1, Table 5.2]. Thus:

[p856] This checks the section at the base; member buckling requires the column length and restraints.

[p857] Bearing area and overlapping projections

[p858] P358 Checks 1 and 2 give:

[p861] Use 42 mm holes for the M36 anchors. Conservatively deduct all four holes from the effective area, regardless of their exact coordinates:

[p863] For overlapping flange projections, P358 Check 2 gives . Solve for the projection required after the hole deduction:

[p867] The overlap branch is required, since:

[p869] P358 Check 3 then requires:

[p871] Independently check the resistance at the supplied 90 mm thickness:

[p874] The plate edges do not truncate the assumed effective region. Its net area and resistance are:

[p879] Weld and foundation shear transfer

[p880] Interpret the dimension of 150 mm along the web as providing at least 150 mm total nominal weld length aligned with the shear. Credit only that length; the flange welds provide additional uncredited resistance. Use the simplified weld method [2, Section 4.5.3.3] and conservatively use  with the weaker plate strength of 410 N/mm² [2, Table 4.1]:

[p885] For the adopted bedding:

[p887] The required friction coefficient is . The bearing factor assumptions require foundation depth at least  mm and concrete edge distances at least  mm, together with the grout conditions in the common basis.

[p888] Conclusion. The 90 mm plate, direct bearing compression and credited weld pass. Plate bearing governs at utilization 0.982. This result uses the specified direct bearing contact, the stated bedding and bearing factor conditions; no unspecified anchor embedment resistance is credited.

[p889] C032 RHS column base

[p890] Input and explicit detailing assumptions

[p891] Check the S355 200 by 100 by 10 RHS on a 400 by 300 by 20 S275 plate for  kN and  kN. The anchors are four M20 grade 8.8 and the weld leg is 6 mm. Adopt hot finished RHS geometry, with outer corner radius  mm for the local column and weld checks [3, Note 3.3 and Table B-24].

[p892] Orient the 200 mm side along the 400 mm plate dimension. Select anchor centres at  mm from the plate centre, using 26 mm holes. This provides 40 mm plate edge distances, exceeding  mm [2, Table 3.3]. These coordinates are an adopted layout, not a dimension supplied by the question.

[p893] The wall ratios are  and , both below . The section is Class 1 under compression [1, Table 5.2].

[p895] Effective area and plate thickness

[p896] Use the P358 hollow section effective area model [4, Section 7.5]:

[p899] The internal opening closes when  mm. On the overlap branch:

[p904] Independently use the supplied thickness:

[p910] The selected holes lie outside this region. Its half dimensions are 145.590 and 95.590 mm, while the nearest hole edges are  and  mm. Therefore no anchor hole area is deducted on this adopted layout. A different anchor arrangement needs its own intersection check.

[p911] Weld and foundation shear transfer

[p912] Use the simplified weld method [2, Section 4.5.3.3], with  mm. Conservatively credit only the straight portions of the perimeter weld and exclude the curved corners. The nominal credited length is:

[p914] Deduct  for each of the four straight runs [2, Section 4.5.1]:

[p916] The short runs remain  mm. Conservatively retain  and  N/mm², giving  N/mm². For concentric shear the symmetric weld group has no eccentric moment:

[p919] The required coefficient is . For the supplied bearing factors, foundation depth is at least 200 mm and concrete edge distances at least 100 mm; grout thinner than 50 mm also has to be below  mm and meet the common strength condition.

[p920] Conclusion. The local column section, 20 mm plate, 6 mm perimeter weld and adopted foundation shear path pass. Plate bearing governs at utilization 0.951. The result depends on the explicit hole layout and bedding assumptions.

[p921] C033 CHS column base

[p922] Input and missing material selection

[p923] Check the 273 by 10 CHS on a 400 by 400 by 20 S275 plate for  kN and  kN. The four anchors are M20 grade 8.8, and a 6 mm fillet weld surrounds the CHS.

[p924] The CHS steel grade is not stated. Adopt S275, with  and  N/mm² for the 10 mm wall [7, Table 7]. This is an explicit material selection. Confirmation of a lower grade would require the affected column and weld checks to be revised. The base plate calculation itself uses its specified S275 grade.

[p925] Select 26 mm holes at anchor centres  mm from the plate centre. The plate edge distance is 50 mm, exceeding  mm [2, Table 3.3].

[p926] The CHS is Class 1 because  [1, Table 5.2]. Its section area and local compression resistance are:

[p929] Annular effective bearing area

[p930] P358 Checks 1 and 2 give:

[p933] For a CHS before the internal opening closes:

[p936] This is below  mm, so the annular branch is valid. P358 Check 3 requires:

[p938] At the actual thickness:

[p943] The outer effective radius is 182.090 mm. The nearest edge of each selected hole is at radius  mm, outside the effective annulus. No hole deduction is therefore needed on the adopted layout. The effective area margin is only  mm², so holes intruding into the annulus could matter and must not be ignored on an alternative layout.

[p944] Weld and foundation shear transfer

[p945] For the continuous closed circular weld, assume full throat size through its closure. Its effective length is at least the conservative CHS outside circumference; no start or stop deduction is needed for that continuous full size loop [2, Section 4.5.1].

[p947] With S275 on both sides of the joint, use  [2, Table 4.1]:

[p951] The required friction coefficient is 0.07143. Foundation depth at least 200 mm, concrete edge distances at least 100 mm and the common grout conditions support the specified bearing factors.

[p952] Conclusion. The 20 mm plate and credited local connection resistances pass under the adopted S275 CHS grade, hole positions and bedding. Plate bearing governs at utilization 0.985; its small margin makes those conditions material to the conclusion.

[p953] C035 Full depth compression stiffeners

[p954] Design force and section data

[p955] Use SCI P398 Section 2.5 Step 6B [5], which checks both crushing at the loaded end and buckling of the effective cruciform section. The symmetric full depth stiffeners are fitted for bearing against both column flanges. Opposing equal forces in the double sided joint give no net panel shear from this compression pair.

[p956] The column is S275 254 by 254 by 107 UKC. P363 gives , , ,  and root radius 12.7 mm [3, Table B-8]. Each stiffener has ,  and  mm. Use the specified conservative  N/mm² for both the column and stiffener checks. The effective web length for crushing is the supplied 248 mm.

[p958] Outstand and end crushing resistance

[p959] Step 6B limits the effective stiffener outstand to , with :

[p962] No outstand width reduction is required. At the flange, use the net contact width of 95 mm on each side, rather than the unsniped 110 mm:

[p965] The web and stiffeners contribute  kN and  kN respectively. Their combined crushing resistance exceeds 988 kN.

[p966] Effective cruciform and buckling

[p967] For buckling, P398 Step 6B includes  of web on either side of the stiffener, plus the web crossing the stiffener thickness:

[p973] Adopt the specified full depth buckling length between flange inner faces:

[p977] Step 6B therefore permits flexural buckling reduction to be omitted. Equivalently,  after applying the upper bound, giving an unreduced effective cruciform resistance of  kN. The separate end crushing check remains the lower resistance of 1596.47 kN.

[p978] Welds and usable moment resistance

[p979] P398 Step 6B permits nominal 6 mm leg flange welds when the stiffeners have a bearing fit. That condition is supplied, so the specified 6 mm welds are appropriate; they are not assigned the direct bearing compression force. Retain continuous nominal welds to the web to attach and restrain the plates. A gap at a loaded flange would invalidate the bearing fit assumption and require a force carrying weld design.

[p980] Since the compression zone can balance the entire 988 kN tension sum, no bolt row reduction is needed on account of this compression component. Using the supplied row forces and lever arms [2, Section 6.2.7.2; 5, Section 2.5 Step 4]:

[p983] Conclusion. The specified stiffeners provide adequate compression resistance: . They permit the stated bolt row force set to develop 470.93 kNm with respect to this component. Other connection components remain governed by their separate resistances; this stiffener check does not reverify the unspecified remainder of the connection.

[p984] C038 Morris stiffeners for panel shear

[p985] Method and interpretation of the detail

[p986] Use P398 Section 2.5 Step 6D [5]. Design for the specified target resistance of 1500 kN, which exceeds the actual panel shear of 1344 kN. The given unstiffened web resistance is 1280 kN. Two stiffeners, one each side of the web, are each 100 by 10 mm and inclined at  degrees to the horizontal. Treat the diagonal portions as tension ties for the indicated shear sense; reversal into compression is a different loading condition requiring a buckling check.

[p987] For the S275 686 by 254 by 125 UKB column, P363 gives , , ,  mm [3, Table B-4]. The stiffener itself has  N/mm², but Step 6D uses the lesser column and stiffener strengths. Adopt  N/mm² because the column flange is thicker than 16 mm [7, Table 7].

[p988] The two Section A to A dimensions share an outer edge datum. The corner cut is therefore  mm; it is not a deduction of 75 mm from the 100 mm width. Adopt the resulting net width:

[p990] Gross and net resistance

[p991] Step 6D requires the added horizontal component of diagonal resistance to make up the web resistance shortfall:

[p995] The supplied gross area is  mm². It gives:

[p997] Check the force transfer at the sniped end independently, following the Step 6D requirement that the net area can transfer the diagonal force:

[p1001] For a conservative overall panel resistance, limit even the added shear contribution by this smaller net area:

[p1004] The stiffener outstand also satisfies the compression outstand limit as a detailing screen:

[p1006] This does not establish buckling resistance for a reversed shear case.

[p1007] Weld strength and termination requirements

[p1008] The specified 8 mm leg gives  mm. Interpret each stiffener attachment as having a weld on both plate faces. P398 Step 6D requires the diagonal to flange termination to use fill in welds with a sealing run and combined throat at least the plate thickness. The throat requirement is:

[p1011] The stated weld size can provide the required combined throat, but a simple 8 mm fillet label does not itself establish the fill in and sealing detail. That termination must be shown in the fabrication detail. Step 6D permits nominal 6 or 8 mm leg welds to the column web, so the specified 8 mm web welds satisfy that recommendation.

[p1012] The horizontal part of a Morris stiffener acts as a tension stiffener. P398 Step 6A requires its flange weld and net section to be checked for the allocated adjacent bolt row forces. Only the total 1500 kN bolt row resistance is supplied here; the individual row forces, their positions and the horizontal length are not supplied. Consequently that local tension stiffener check cannot be inferred from the 220 kN panel shear shortfall or from the total 1500 kN alone.

[p1013] Conclusion. The pair of 100 by 10 mm stiffeners provides at least 1538.40 kN panel shear resistance on the adopted tension tie model, exceeding both 1500 and 1344 kN. Complete connection acceptance also requires the specified diagonal weld termination and a separate check of the horizontal tension stiffener portion using the actual bolt row force allocation.

[p1014] C047 Pin ended SHS column

[p1015] Section and classification

[p1016] Check a hot finished S355 SHS 200 by 200 by 6.3 for  kN over a pin ended length of 6000 mm. Take  mm. There is one 920 kN compression action through the member; the opposing end arrows do not sum to 1840 kN.

[p1017] P363 properties are  mm² and  mm⁴ [3, Table B-20]. With [1, Table 5.2]:

[p1021] The section is Class 2 in uniform compression, so use the gross area:

[p1023] Flexural buckling about either axis

[p1024] Use curve a,  [1, Table 6.2]. Both axes give the same result:

[p1032] Other instability modes

[p1033] For the doubly symmetric closed SHS, the shear centre and centroid coincide, so there is no flexural torsional coupling. A conservative torsional critical load excluding the beneficial warping term is [1, Section 6.3.1.4; 3, Note 6.1]:

[p1037] Torsional buckling does not reduce the section resistance. There is no applied bending or shear to combine with the compression.

[p1038] Conclusion. The column passes. Equal flexural buckling resistance about either axis governs at 1148.76 kN, with utilization 0.801.

[p1039] C048 Laterally restrained RHS beam

[p1040] Loading and design effects

[p1041] Check the simply supported hot finished S355 250 by 150 by 16 RHS, depth 250 mm vertical, over  mm. It is continuously restrained laterally and has welded sealing plates at the ends. Permanent loads are  kN/m and  kN at midspan; variable loads are  kN/m and  kN at midspan. Treat the stated permanent loads as including the intended permanent load allowance; no separate unsupplied self weight increment is added.

[p1042] Use the permitted BS EN 1990 Equation 6.10 persistent ULS combination with the UK NA values  and  [8, Section 6.4.3.2 and UK NA Table NA.A1.2(B)]. The two variable loads belong to the same action, so neither is reduced as an accompanying independent variable action.

[p1045] For simply supported bending:

[p1049] The support bearing force is 85.875 kN and the applied midspan bearing force is 129 kN. Interpret each 75 mm bearing as a stiff contact extending across the RHS width so that both webs participate, without transverse eccentricity or applied torsion.

[p1050] Classification and section resistance

[p1051] Use the common P363 beam properties. The compression flange ratio is:

[p1053] The web in pure bending has:

[p1055] The section is Class 1 [1, Table 5.2]. The web also satisfies the conservative shear buckling screen with :

[p1057] No shear buckling reduction is required [1, Section 6.2.6(6); BS EN 1993-1-5, Section 5.1]. The plastic shear area for an RHS is [1, Section 6.2.6(3)]:

[p1061] Thus shear does not reduce the plastic moment resistance [1, Section 6.2.8(2)].

[p1064] The stated continuous lateral restraint suppresses lateral torsional buckling [1, Section 6.3.2.1(2)].

[p1065] Local web bearing

[p1066] Use the established hollow section method in P363 Note 9.2 [3]. BS EN 1993-1-5 transverse force rules do not directly cover closed hollow sections. The bearing length  mm is supplied; no extra spread through an unspecified bearing plate thickness is credited.

[p1067] The bearing resistance is , with  at an end and  for a continuous web over an internal bearing:

[p1070] Local web buckling with bearing eccentricity

[p1071] A welded sealing plate is not a welded flange bearing plate. Conservatively use the P363 non welded bearing plate branch at both locations, including its equivalent load eccentricity. The sealing plate at the end allows the two direction dispersion factor of four specified in Note 9.2(b).

[p1072] Adopt a conservative pin ended transverse web strip with buckling length equal to the full 250 mm depth and radius . Use curve c, , as a conservative flat web strip selection within this established practice model [1, Section 6.3.1.2; 3, Note 9.2]. This uses no beneficial fixity of the web strip ends.

[p1077] P363 Note 9.2(b) gives the eccentricity and frame redistribution coefficient:

[p1082] The limiting force in one dispersed web strip, including local bending interaction, is:

[p1085] The beam and stiff bearing factors are:

[p1088] Take the lesser bearing and buckling resistance at each location:

[p1089] Both local transverse force checks pass.

[p1090] Variable load deflection

[p1091] Use the characteristic variable action, unreduced, for the specified SLS limit [8, Section 6.5.3]. The permanent load deflection precedes the brittle finishes and is excluded as instructed. Elastic simply supported beam formulas give:

[p1096] Conclusion. The laterally restrained beam passes section bending and shear, local bearing and web buckling, and the specified variable action deflection check. Deflection has utilization 0.597 and bending 0.584. The sealing plates and the stated lateral restraint form part of this conclusion.

[p1097] C049 Lateral torsional buckling of the RHS beam

[p1098] Scope and elastic critical moment model

[p1099] Only lateral torsional buckling is assessed here. Use the hot finished S355 250 by 150 by 16 RHS and the same specified loads, giving  kNm as independently obtained from . The unrestrained length is 5000 mm with . Interpret the end supports as fork restraints against lateral translation and twist, while allowing the stated end rotations and warping. Sealing plates alone are not a substitute for those support restraints.

[p1100] Use the general LTB curve method [1, Section 6.3.2.2], with curve d for other cross sections,  [1, Tables 6.3 and 6.4]. Retain the general curve reduction rather than taking advantage of the optional rolled section modification.

[p1101] For , use the doubly symmetric expression in NCCI SN003b, Section 2, Equation 1 [9]. Neglect the beneficial warping term. Place the gravity loads conservatively on the upper RHS face,  mm above its shear centre. For the simultaneous UDL and point load, select a conservative coefficient envelope:  and . This gives no beneficial moment gradient factor and uses the larger destabilizing coefficient of the two simply supported transverse loading cases in SN003b Table 3.2, namely 0.454 for UDL and 0.630 for a midspan point load. It is an explicit conservative envelope, not a tabulated coefficient pair for the combined loading.

[p1102] With  and  mm⁴ [3, Table B-26]:

[p1108] Slenderness and general curve resistance

[p1109] Use  mm³ because the RHS is Class 1 in bending; its ratios 6.375 and 12.625 are below the respective Class 1 limits of 26.849 and 58.580 [1, Table 5.2]. This selects the modulus needed for the LTB calculation and does not repeat the other section resistance checks.

[p1116] Independent simplified RHS screening calculation

[p1117] P363 Note 8.2.2 gives the simplified RHS formula with conservative , ignoring beneficial warping and load height effects in that particular screening expression:

[p1120] Using the P363 UK limiting slenderness of 0.4 gives:

[p1122] This confirms that the section is well below the simplified limiting length. The adopted design resistance remains the lower 305.286 kNm from the explicit upper face load and general curve calculation above.

[p1123] Conclusion. Lateral torsional buckling resistance is adequate for the specified 5 m beam, at utilization 0.616 on the stated conservative model. This is an LTB conclusion only; it is not a new whole beam adequacy claim.

[p1124] C050 SHS under compression and biaxial bending

[p1125] Section classification and shear

[p1126] Check the hot finished S355 150 by 150 by 6.3 SHS for  kN,  kNm and  kNm. Both moments vary linearly from zero to their stated maxima. Both buckling lengths are 3500 mm. Use a member model consistent with those prescribed lengths and first order moment diagrams; no additional sway action is specified.

[p1127] With  mm²,  mm⁴ and  mm³ [3, Table B-20]:

[p1129] The section is Class 1 even for uniform compression [1, Table 5.2]. The moment gradients imply small shear forces  kN and  kN. For either direction,  mm² [1, Section 6.2.6(3)]:

[p1131] Both shears are far below ; no bending or axial resistance reduction for shear is required [1, Sections 6.2.8 and 6.2.10]. Also , so shear buckling is inapplicable using conservative .

[p1132] Cross section interaction

[p1133] Use the explicit RHS interaction route in [1, Section 6.2.9.1(5) and (6), Equations 6.39 to 6.41]:

[p1139] For the RHS biaxial exponents:

[p1142] Flexural buckling resistance

[p1143] Curve a applies about either axis [1, Table 6.2]. The calculations are identical:

[p1150] The closed doubly symmetric SHS is not susceptible to LTB [1, Section 6.3.2.1(2)], so . As a torsional buckling screen,  kN, giving . Torsion does not govern.

[p1151] Method 2 member interaction

[p1152] Adopt [1, Section 6.3.3(4), Equations 6.61 and 6.62, Annex B Table B.1], using the Class 1 or 2 RHS branch for members not susceptible to torsional deformation. Table B.3 gives the equivalent uniform moment factor for a linear diagram with end ratio :

[p1154] For the diagonal interaction coefficients:

[p1157] The upper bound is , so the calculated value governs. By symmetry . The cross coefficients are:

[p1159] Check both equations, with  and :

[p1164] Conclusion. The SHS passes the section and both member interaction checks. Equation 6.61 governs at utilization 0.859.

[p1165] C051 SHS lattice girder top chord

[p1166] Actions and classification

[p1167] Check the hot finished S355 150 by 150 by 5 SHS using the supplied analysis results:  kN,  kNm and  kN. The end and midspan moments over A to C are  kNm. Adopt the given buckling lengths  and  mm; the lateral restraint at B does not justify shortening the specified in plane buckling length.

[p1168] The nodal forces of 22.4 kN are already represented in the supplied member actions and are not added again. Welded joint design is excluded by the question.

[p1169] Use  mm²,  mm⁴,  mm³ and  mm⁴ [3, Table B-20]. Under the conservative uniform compression classification:

[p1172] The section is Class 2 [1, Table 5.2]. The conservative shear buckling screen is:

[p1174] Thus no shear buckling check is required [BS EN 1993-1-5, Section 5.1; 1, Section 6.2.6(6)].

[p1175] Section shear and combined compression and bending

[p1179] No plastic resistance reduction for shear is required [1, Sections 6.2.8 and 6.2.10]. For compression and bending [1, Section 6.2.9.1, Equation 6.39]:

[p1186] Buckling resistance about both axes

[p1187] Use hot finished hollow section curve a,  [1, Table 6.2]. For the y axis:

[p1193] For the z axis:

[p1200] The SHS does not require LTB reduction [1, Section 6.3.2.1(2)]. A conservative torsional screen gives  kN and . Doubly symmetric geometry eliminates flexural torsional coupling.

[p1201] Moment factor for the supplied diagram

[p1202] Use Method 2, Annex B Table B.1 [1]. Determine  from the complete A to C moment diagram associated with the given 3600 mm buckling length. In Table B.3 the end moment ratio is , the internal moment is opposite in sign, and . Use the concentrated load diagram branch:

[p1204] Using the linear end moment factor over only A to B would not represent the prescribed y axis member length. There is no ; take  conservatively for the unused minor axis moment terms.

[p1205] Member interaction

[p1206] For the Class 2 RHS branch:

[p1208] Its upper bound is , so 1.109491 governs. Similarly:

[p1210] The upper bound is , so 1.107644 governs. Retain the conservative cross coefficients:

[p1212] Although Table B.1 permits  for uniaxial major axis bending, that optional reduction is not used. With , the two checks are:

[p1215] Conclusion. The top chord passes the specified section, shear and member interaction checks. The y axis member interaction governs at utilization 0.849. This conclusion uses the supplied analysis actions and buckling lengths; welded joints remain outside the stated scope.

[p1216] C052 SHS column in simple construction

[p1217] Load interpretation and nominal moments

[p1218] Verify AB only, using the supplied simple construction model, a pinned base and lateral restraint at B in both directions. Adopt  mm, without credit for rotational restraint from the column above. The upper storey is 3000 mm long and has the same 150 by 150 by 5 hot finished S355 SHS. The vertical actions are already design values.

[p1219] Under the UK simple column convention, locate flexible end plate reactions 100 mm outside the column face [6, Section 1 and background; 13, general simple column guidance]. Therefore:

[p1222] Beams 1 and 3 act on opposite faces along the y direction, producing opposing moments about z. Beam 2 produces moment about y:

[p1225] The stiffness ratio is . Adopt equal moment distribution above and below B, as permitted by the UK simple construction convention [13]:

[p1228] Both moments decrease linearly to zero at the pinned base, giving . No frame sway moment is introduced into the specified braced simple construction model.

[p1229] Classification and section resistance

[p1230] P363 Table B-20 [3] gives  mm²,  mm⁴ and  mm³. With :

[p1232] The uniform compression Class 1 and Class 2 limits are  and  [1, Table 5.2]. The section is Class 2.

[p1235] A conservative linear cross section check, avoiding any benefit from a nonlinear biaxial interaction [1, 6.2.1(7)], gives:

[p1237] Flexural buckling and simple column interaction

[p1238] Hot finished S355 SHS uses curve a, , about both axes [1, Tables 6.1 and 6.2]:

[p1244] The SHS does not require an LTB reduction [3, Note 8.2.1], so  kNm. SN048b Section 2.2.5 permits its simplified interaction for a pin ended moment diagram when :

[p1246] All other SN048b conditions are met: a Class 2 RHS, linear moment diagrams and lateral restraint in both directions at the floor. Its Section 1 expression gives:

[p1248] Conclusion. The prescribed SHS is adequate between A and B under the stated simple construction assumptions. Member interaction governs at 0.811. The floor restraints and flexible connections must provide the assumed load paths.

[p1249] C054 RHS edge beam under eccentric permanent load

[p1250] Prescribed combination and section properties

[p1251] Use BS EN 1990 Expression 6.10b only, as required. The UK value is  [4, UK NA, Table NA.A1.2(B)]:

[p1257] Adopt hot finished geometry for the specified 250 by 150 by 8 RHS; this is consistent with the stated self weight. P363 Table B-26 [3] gives  mm², ,  and  mm⁴, ,  and  mm³. The wall thickness gives  N/mm².

[p1258] The flange ratio is  and the bending web ratio is  [1, Table 5.2]. The section is Class 1; use elastic resistance throughout this solution.

[p1259] Torque and twist

[p1260] The centred blockwork and self weight cause no initial torsion. The brickwork gives:

[p1263] For a closed RHS with both ends prevented from twisting [5, 2.1 and Appendix C]:

[p1267] For a conservative upper bound on load height effects, place all vertical loads 125 mm above the shear centre, including loads actually applied lower down. A uniform added torque based on maximum twist bounds the actual varying added torque. If , solve  [engineering bound implementing 5, 3.3]:

[p1274] Combined section resistance and stability

[p1275] Under [1, 6.2.6(3)], the RHS major axis shear area is:

[p1277] For the elastic combined stress check, bound the first moment by  mm³. The two webs share vertical shear, so [1, 6.2.6(5)]:

[p1280] Using maxima together is conservative because the maximum bending moment and torque occur at different sections:

[p1283] For the unrestrained 6 m length, use the common  expression with , ,  mm and :

[p1289] General curve d gives ,  and  kNm. A conservative linear biaxial member check gives:

[p1291] Serviceability and end connection requirements

[p1295] Each end connection must transfer  kN and a torsional reaction of at least 3.097 kNm while preventing twist. The four corner bolt holes and an all around weld symbol do not establish slip resistance, bolt capacity, plate bending or weld resistance: bolt grade and coordinates, plate thickness, weld size and the mating support are missing. Those checks cannot be assigned numerical resistances from the supplied detail.

[p1296] Conclusion. The RHS member passes the developed ULS checks and the adopted serviceability screens. Complete assembly adequacy remains conditional on a verified torsion resisting end connection and agreed masonry movement criteria.

[p1297] C057 Sway sensitivity of the braced building

[p1298] Combination and imperfection forces

[p1299] Assess the single wind leading ULS combination requested, using [4, Expression 6.10 and UK NA]. Take , , office  and low altitude snow  [4, Table A1.1 and UK NA]. There are three occupied floors and one roof, each of area:

[p1304] Under [1, 5.3.2(3) and (7)], the specified reduction factors give:

[p1308] Each end bracing system receives half of every imperfection force and half of the wind. Its total wind action is  kN. Gravity contributing to sway is also half of the whole building gravity; using only the 6 m braced bay gravity would omit the destabilizing effect of the other columns.

[p1309] Explicit wind distribution assumption

[p1310] The question supplies the total wind resultant and the displacements, but not the wind force at each level. Adopt uniform pressure over height, lumping each storey strip at its upper floor. Thus distribute the 693.75 kN per bracing system in proportion to the storey heights 5.0, 4.5, 4.5 and 4.5 m. Treat the supplied computer displacements as corresponding to this adopted load distribution and combination. The resulting assessment is conditional on that consistency; the total wind resultant alone cannot determine all storey shears.

[p1313] Storey stability parameter

[p1314] Use the approximate storey criterion in [1, 5.2.1(4), Equation 5.2]:

[p1316] Here  is the sum of horizontal level forces at and above the storey,  is the corresponding gravity carried through that storey and  is relative storey drift, not the absolute floor displacement. For example, at the second storey:

[p1321] For elastic global analysis, first order analysis is adequate when  [1, 5.2.1(3)]. All four storeys satisfy this condition. The governing storey is the second, not the storey with the largest absolute displacement. The indicative maximum sway amplification is:

[p1323] Conclusion. The building is not sway sensitive for this wind leading combination under the stated load distribution interpretation. Second order sway amplification need not be included in the elastic analysis. Confirm that the supplied drifts arise from the same combination and force distribution; this result does not verify other load combinations or bracing member strength.

[p1324] C058 UC beam under an eccentric suspended load

[p1325] Model and design actions

[p1326] Use a simply supported 4000 mm beam with twist prevented and warping free at both ends. No reliable end warping restraint is credited. The 74 kN permanent load acts 75 mm transversely from the web at midspan, through a 27 mm bottom flange hole. The bottom load is stabilizing; conservatively ignore that benefit [5, 3.3].

[p1327] P363 Tables B-8 and B-9 [3] give the 254 by 254 by 73 UKC: , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  and  mm³. P385 Table A.2 [5] gives maximum normalized warping ordinate  mm² and  mm⁴. Use the P363 stiffness values consistently despite minor rounding differences between the publications.

[p1328] With , . The flange ratio is ; the web ratio is  [1, Table 5.2]. The gross section is Class 1, but elastic section resistance is adopted.

[p1333] Independent torsion and warping solution

[p1334] For a central point torque, let  mm. The fork support solution derived from the common differential equations is [5, 2.3 and Appendix C]:

[p1342] Immediately beside the point torque,  kNm and . Thus St Venant torque cannot be equated to the total torque at every section.

[p1348] Elastic combined stress and member stability

[p1349] The largest direct stress envelope occurs at midspan:

[p1351] For vertical shear, use the elastic expression  [1, 6.2.6(5)], with the conservative rectangular component first moment:

[p1353] Conservatively place the remaining root fillet area,  mm², at the largest available web ordinate:

[p1355] Immediately beside midspan,  kN and  N/mm². Conservatively place this web maximum together with the maximum flange direct stress and warping shear:

[p1357] The maxima at the supports must not be combined with the midspan moment as though they occurred together. Evaluate the envelope along each half span using:

[p1360] Use  and . Substitution in the common stress envelope gives:

[p1361] Evaluation of the continuous functions on the half span gives the maximum at 2000 mm. The gross section passes narrowly on this deliberately conservative elastic envelope.

[p1362] For LTB, take , conservatively ignoring beneficial moment gradient, and , ignoring the stabilizing bottom load. Substitution in the common expression gives:

[p1367] The rolled section ratio is , so select curve b,  [1, 6.3.2.3 and Table 6.5]. The common rolled section equations give:

[p1372] Bottom flange hole

[p1373] The tension flange hole cannot be ignored under [1, 6.2.5(4)]:

[p1376] Check the net flange explicitly. Conservatively assign all major axis bending to the flange couple. Take the hole centre at  mm, with gross flange edges at  mm. The net area and centroid are:

[p1379] The net flange plastic neutral axis is  mm. Integrating the two remaining intervals gives:

[p1381] Use the net rupture design stress  N/mm² [1, 6.2.3 and 6.2.5]. A conservative linear axial and bending interaction of the remaining flange provides a lower bound to its plastic stress block capacity:

[p1384] Take the adverse sign of the centroid shift:

[p1389] This is an explicitly conservative engineering net flange interaction, not an additional Eurocode equation. The gross yielding and member checks above remain necessary. Rod, nut or washer bearing and local flange bending at the load introduction require their actual dimensions, which are not supplied.

[p1390] Serviceability and conclusion

[p1393] Vertical deflection is small, but the twist exceeds the adopted 2° advisory screen in [5, 3.4.1]. It also produces approximately  mm of additional vertical movement at the eccentric rod position.

[p1394] Conclusion. Gross section strength, the explicit net flange check and member stability pass under the adopted model. The beam does not satisfy the adopted twist screen. A project limit allowing 2.207° would be needed to accept its rotation, or the torsion response would need to be reduced. The rod load introduction detail remains to be verified.

[p1395] C059 Crane runway beam with torsion and warping

[p1396] Beam model and wheel position

[p1397] Use the specified S275 533 by 210 by 101 UKB, simply supported over 7500 mm, with fork supports and free end warping. Retain the supplied wheel positions  and 6000 mm, both 3 kN horizontal forces acting in the same direction. The given 50 kN vertical wheel forces and 2 kN/m UDL are already ULS values.

[p1398] P363 Tables B-4 and B-5 [3] give , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  and  mm³. P385 Table A.1 [5] gives  mm² and  mm⁴. Use  N/mm² throughout, conservatively taking the flange thickness strength.

[p1399] The flange ratio 4.99 is below , and the web bending ratio 44.1 is below . The section is Class 1 [1, Table 5.2]; use elastic resistance.

[p1403] The horizontal reaction is  kN, giving:

[p1405] For two moving equal wheels and no UDL, the maximum moment position is exactly the supplied 3 m and 6 m. Including the specified UDL shifts the continuous optimum slightly. If the first wheel is at  m,  and . Hence:

[p1408] The full checks below retain the prescribed arrangement, for which  and the torsion datum were supplied. The 0.03924 kNm increase in the moving load envelope changes the governing member interaction by less than 0.001 and does not change the conclusion.

[p1409] Torsion including destabilizing wheel height

[p1410] The elastomeric pad requires the vertical reaction to act at top flange level [7, 6.3.2.2(2)]. The horizontal force acts at rail level:

[p1414] An independent Green function solution allows direct superposition [5, Section 2 and Appendix C]. For a point torque  at , let  and :

[p1417] Applying a unit torque at each wheel gives the wheel rotation flexibility matrix, in rad/Nmm:

[p1419] Without vertical load feedback, the wheel rotations are 0.0148449 and 0.00982167 rad, and the maximum bimoment is  Nmm² at the left wheel. The additional torque from vertical wheel load is  [5, 3.3]. Solve it directly in the small rotation elastic model:

[p1425] Superposing these torques gives  Nmm² at the left wheel. For the ULS secondary bending component, use the maximum rotation from the continuous solution, 0.0189572 rad; this is slightly greater than  rad.

[p1429] Cross section resistance and LTB interaction

[p1430] Use the source supplied maximum St Venant torque of 0.6 kNm at the right support for the prescribed first order torsion. The added top load feedback contributes a further 0.116463 kNm at that support; retain the supplied value and add this increment conservatively:

[p1433] The shear area and conservative shear stress are [1, 6.2.6(3)]:

[p1435] Use elastic web shear in the combined stress check. The rectangular component first moment is  mm³. Conservatively add the remaining 171.48 mm² root area at  mm:

[p1438] The right support warping torque from the superposition is 0.720469 kNm, giving:

[p1440] Use the maxima together as a conservative section envelope:

[p1443] Use the prescribed  kNm. Since , select rolled section curve c,  [1, 6.3.2.3 and Table 6.5]:

[p1450] The common Annex A interaction [7, Annex A; 5, 3.2] gives:

[p1452] Local wheel force resistance

[p1453] Check web patch loading under [7, 6.5; 10, Section 6]. Use a deliberately conservative stiff bearing length , taking no load spreading benefit from the rail or pad. The clear web depth is  mm; adopt an unstiffened panel length  mm and load case a of [10, Figure 6.1]:

[p1456] With the conservative common yield strength 265 N/mm², [10, 6.5, Equations 6.8 to 6.10] gives:

[p1458] Select the  branch and verify it below:

[p1461] The selected  branch is therefore consistent. Under [10, 6.4], :

[p1463] The wheel load spacing of 3000 mm greatly exceeds the effective length, so individual wheel patches do not overlap. The moment interaction is [10, 7.2, Equation 7.2]:

[p1465] Here  kNm is used only for this prescribed local interaction; the global torsion analysis remains elastic. Also, , so excessive web breathing can be neglected under [7, 7.4(3)]. Support bearing, rail fastening, local rail contact stresses and fatigue require the actual rail, pad, end support and crane duty details.

[p1466] Serviceability

[p1467] Adopt characteristic forces by dividing the supplied ULS forces by 1.35:  kN,  kN and  kN/m [9, Annex A, Table A.1]. This assumes the supplied design values use that adverse crane factor. Any dynamic enhancement already included is retained, conservatively, rather than removed without data. SLS factors are 1.0 [9, A.3.2].

[p1468] Recompute the torsion feedback with  Nmm and  kNm. The same matrix equation gives:

[p1470] Use the specified SLS central rotation relationship:

[p1472] For a point force  at , the simply supported deflection at  is:

[p1474] For , reflect the coordinates. Add the two point load functions and . Substitution of the given wheel positions and section stiffness gives maximum vertical ULS elastic deflection 5.78306 mm at  mm, and horizontal ULS elastic deflection 7.05776 mm at  mm. Thus:

[p1477] Include rail movement due to twist, using the sum of maxima as an upper bound:

[p1479] Under [7, Tables 7.1(a) and 7.2(a)], the horizontal rail limit is  mm and the vertical limit is  mm. Both checks pass.

[p1480] Conclusion. The prescribed beam passes the developed global ULS, wheel patch and SLS checks under the stated reconstruction of characteristic loads. This does not establish fatigue adequacy or the resistance of unspecified rail and support details. The supplied wheel arrangement and  have been retained; the small UDL induced shift of the moving load moment maximum does not affect the result.

[p1481] C061 Channel lintel with a support plate

[p1482] Geometry and loading interpretation

[p1483] Check the 300 by 100 by 46 UKPFC over 5000 mm. Both ends prevent twist and permit warping; there is no intermediate lateral restraint. The 240 by 10 plate carries the outer leaf but contributes no composite member stiffness or bending resistance. Use the expressly prescribed outer leaf load  kN/m, overriding the 5.18 label in this case only. The inner leaf is  kN/m and channel self weight is 0.45 kN/m.

[p1484] Take coordinate  at the outer left web face, positive towards the channel opening. The outer leaf centroid is  mm; the inner leaf centroid is  mm. The plate extends from  to  mm, so its centroid is  mm.

[p1485] P363 Tables B-42 and B-43 [3] give , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  and  mm³. The shear centre is 36.8 mm outside the web centreline:

[p1487] P385 Table A.3 [5] gives centroid to shear centre distance 62.7 mm, so  mm. Its normalized maximum warping ordinate and statical moment are  mm² and  mm⁴. Use P363 stiffnesses consistently; recalculate  rather than using P385’s value based on its slightly different .

[p1488] Include the previously unspecified plate self weight, derived using steel unit weight 78.5 kN/m³ [BS EN 1991-1-1, Annex A]:

[p1494] Torque about the shear centre

[p1495] Calculate torque about S, rather than the centroid, and retain the signs of opposing load eccentricities [5, 2.5]:

[p1498] The following resistance calculations use absolute torque. For uniform torsional loading and free warping ends [5, Section 2 and Appendix C], let :

[p1502] Without load height feedback, the characteristic maximum twist is:

[p1505] As a conservative bound where application heights are not fully dimensioned, place all vertical load 150 mm above S and ignore stabilizing load height effects. Bound the added torque by using the maximum rotation uniformly over the beam. This gives:

[p1510] Substitution of  Nmm/mm into the elastic torsion expressions gives:

[p1515] Classification and combined section resistance

[p1516] Use  N/mm² throughout, conservatively based on the 16.5 mm flange. The flange ratio 4.61 is below  and the web bending ratio 26.3 is below  [1, Table 5.2]. The section is Class 1; use elastic resistance.

[p1520] For a conservative channel shear bound, use the maximum warping statical moment with the minimum wall thickness, 9 mm:

[p1522] The channel shear area is [1, 6.2.6(3)]:

[p1524] For elastic web shear, the rectangular first moment is  mm³. Bound the residual root fillet area by placing  mm² at  mm:

[p1529] The shear maxima have been added at their worst values, even though their locations and stress components do not all coincide.

[p1530] Lateral torsional buckling

[p1531] Use the full unrestrained length, , ,  mm and the tabulated channel ,  and . The common elastic critical moment expression gives:

[p1537] General curve d gives:

[p1540] Use the actual channel warping stress in a conservative elastic stability envelope based on [5, 3.1 and 3.2]. Take coefficient 1.0 on the warping term, exceeding the 0.7 upper bound used for an I section flange; also use maximum moments and stresses together:

[p1543] This stated elastic channel envelope is an engineering application of the SCI combined torsion method; the independently checked elastic stress and LTB resistances are both retained.

[p1544] Plate bending and serviceability

[p1545] Assume the support plate is S275 and that its attachment provides an effective support line at the outer web face. These are necessary detail assumptions. The characteristic outer leaf load line is 131 mm outside that line. For a 1 m longitudinal strip:

[p1548] This checks transverse plate bending, without adding the plate to the channel section properties. The attachment must transmit 6.075 kN/m outer leaf load, plate self weight and the stated cantilever moment. Its unspecified weld size prevents a weld resistance check. The 102 mm leaf overhangs the plate edge by 22 mm; its resultant remains on the plate, but actual masonry bearing and edge detail require confirmation.

[p1552] However, rotation of a 2 m wall would correspond to approximately  mm movement at its top if the wall followed the lintel rigidly. That is a movement estimate, not an assumed wall deformation mechanism or an accepted masonry limit.

[p1553] Conclusion. The developed member strength and plate bending checks pass. The selected vertical displacement and 2° twist screens pass, but actual masonry compatibility remains conditional on the wall restraints and permitted movement. Verify the support plate welds and the torsion resisting end connections; each end must carry approximately 27.467 kN vertical force and 0.494 kNm torque under the conservative model.

[p1554] C062 RHS lintel with a support plate

[p1555] Section and actions

[p1556] Use the specified 300 by 100 by 8 S355 RHS over 5000 mm, with twist prevented and warping free at both ends. The 240 by 10 underside plate is noncomposite. In this case retain the figure’s outer leaf load of 5.18 kN/m, together with 3.00 kN/m inner leaf and 0.47 kN/m RHS self weight. Do not carry the C061 load override into this question.

[p1557] Adopt hot finished geometry, consistent with the stated self weight. P363 Table B-26 [3] gives  mm²; , ,  mm⁴; ,  and  mm³. Take  N/mm². The flange ratio is  and the web bending ratio is ; the section is Class 1 [1, Table 5.2].

[p1558] The transverse coordinates relative to the left RHS face are the same as C061: outer leaf −131 mm, inner leaf +65 mm and plate centroid −40 mm. For the RHS, both shear centre and centroid are at +50 mm. Plate self weight is again  kN/m.

[p1563] Torque and combined resistance

[p1564] The initial torque per unit length is:

[p1567] The closed RHS twist without load height amplification is:

[p1569] Use the same conservative all loads at upper face bound as C061, now with  mm. With  rad/(kNm/m):

[p1577] For elastic shear, use the conservative first moment bound  mm³. The two webs share vertical shear:

[p1582] Lateral torsional buckling

[p1583] Use the conservative common UDL expression with , ,  mm and . Its numerical substitution is:

[p1589] General curve d gives:

[p1593] Plate and serviceability checks

[p1594] For the same explicitly assumed S275 plate and support line at the left RHS face:

[p1597] The weld attachment must transmit the outer leaf design load  kN/m, plate self weight and the calculated cantilever moment. Weld dimensions are not supplied. As in C061, the 22 mm masonry edge overhang requires an actual bearing detail.

[p1601] The corresponding rigid wall top movement estimate is  mm. This is much smaller than the channel result, but still requires an agreed masonry tolerance.

[p1602] Conclusion. The RHS member, the assumed S275 plate in transverse bending, and the selected serviceability screens pass. Final assembly acceptance requires the plate weld, end connections and masonry bearing detail. Each end must transfer approximately 29.830 kN vertical reaction and 3.077 kNm torque.

[p1603] C063 S460 tension member and connection

[p1604] Geometry and material selections

[p1605] Verify the prescribed cold formed 120 by 120 by 6.3 SHS, 160 by 545 by 40 S355 plate, six M30 grade 8.8 bolts and four 275 mm longitudinal fillet welds with 8 mm legs under  kN. Treat the bearing connection as Category A under [2, Table 3.2], with one shear plane per bolt and threads in the shear plane. The mating connected part must provide at least the same bearing and net section resistance as the plate checked here; its dimensions are not supplied.

[p1606] The bolt layout has two transverse lines, each of three bolts: end distance 60 mm, longitudinal pitches 75 mm, transverse gauge 80 mm and side distances 40 mm. The bolt region length is  mm, followed by the 275 mm weld region, giving  mm.

[p1607] For the SHS geometry, explicitly adopt nominal cold formed radii  mm and  mm [BS EN 10219-2, Annex A, rounded corner section formula]. Because an exact section area is not supplied, the radii are a declared geometric selection; confirm the manufacturer’s area for final procurement.

[p1609] Adopt  N/mm² and the conservative  N/mm² lower grade value for S460 hollow section material [1, Table 3.1 continued]. For the 40 mm S355 plate take  and  N/mm² [11]. The weaker S355 ultimate strength governs the weld resistance.

[p1610] Member and plate tension resistance

[p1611] For an intact gross SHS section [1, 6.2.3(2)(a)]:

[p1614] Use normal M30 clearance holes  mm [BS EN 1090-2, normal round hole clearance table]. Through the two holes across the plate:

[p1619] The straight section through a transverse bolt pair governs the plate net area. No stagger benefit is taken.

[p1620] Bolt shear and bearing

[p1621] For M30 coarse thread bolts,  mm². Grade 8.8 has  N/mm² and  [2, Table 3.4]. Therefore:

[p1624] For plate bearing, [2, Table 3.4] gives . The transverse coefficient is:

[p1626] End and inner bolt coefficients are:

[p1631] Both exceed 203.333 kN. Since bearing resistance exceeds bolt shear resistance for every bolt, the group shear resistance may be obtained by summing the bolt shear resistances [2, 3.7]. Its utilization is .

[p1632] The minimum end and side distances are  mm, minimum longitudinal pitch  mm and minimum transverse pitch  mm [2, Table 3.3]. The supplied 60, 40, 75 and 80 mm values satisfy them. The maximum distances intended to prevent corrosion or compression plate buckling do not govern this internal, noncorrosive tension joint [2, Table 3.3, Note 1]. The joint length in the force direction is  mm, so no long joint reduction is required [2, 3.8]. No packing or long grip reduction is introduced without such a detail.

[p1633] Block tearing and welds

[p1634] Consider the block enclosing both bolt lines, from the loaded plate end to the final bolt pair. With longitudinal length  mm, [2, 3.10.2] gives:

[p1637] The concentric block resistance is:

[p1639] Even using the eccentric block coefficient 0.5 instead of 1.0 on the net tension term gives:

[p1641] For the four equal weld lines, use the simplified method in [2, 4.5.3.3], with  for the weaker S355 material [2, Table 4.1]. Conservatively take throat  mm and deduct two throats from each nominal line length [2, 4.5.1]:

[p1646] Each line has  mm. The 275 mm overlap is below  mm, so the long lap weld reduction in [2, 4.11] is not required. This calculation assumes equal load sharing by four symmetric longitudinal lines.

[p1647] Tube end load introduction

[p1648] Four weld lines alone do not define the tube end geometry. In particular, the prompt does not state whether the 40 mm plate passes through two slots in the SHS walls, whether slot overcuts remain at a full force section, or whether reinforcement restores the tube area. It is therefore unsafe to equate the intact gross section check with complete connection adequacy.

[p1649] As an explicit conditional assessment, if two unreinforced 40 mm wide slots cross a section carrying the full tension, the net tube area is at most:

[p1651] Using the net rupture expression [1, 6.2.3(2)(b)] as a conservative section assessment:

[p1654] Thus that unreinforced full force slot interpretation fails, despite the nominal bolt, plate and weld checks passing. A detail in which load is transferred before the reduced section, or in which reinforcement restores the section, requires its actual geometry and load path to be checked. The slot calculation is conditional; the question has not supplied such a detail as a fact.

[p1655] Conclusion. The intact member, specified plate, six bolts and four weld lines pass the numerical checks developed above. Complete connection adequacy is not established without the tube end detail and mating plate information. An unreinforced two slot detail carrying the full force would be inadequate.

[p1656] C064 S690 RHS top chord

[p1657] Actions and section classification

[p1658] Verify only the specified hot finished 200 by 120 by 8 S690 RHS. Use the supplied full truss axial force  kN, rather than trying to infer it from the two drawn diagonals. The in plane buckling length is 3600 mm; the out of plane length is 1800 mm, with lateral restraint at A, B and C. Welded joint design and alternative sections are outside the prescribed scope.

[p1659] The local chord model has equal hogging end moments of −36 kNm, and an 80 kN intermediate load at B over the 3.6 m distance A to C. Loads at A and C enter at the end nodes and do not add another midspan bending term. The local end reactions to the B load are  kN. Therefore:

[p1662] Thus the maximum absolute moment is 36 kNm and the maximum shear is 40 kN. The moment diagram changes sign in each half of the chord.

[p1663] Use BS EN 1993-1-12 to extend the member rules to S690 [1, Section 6; 14, Sections 3 to 6]. For the 8 mm wall take  N/mm², assuming certified S690 material with that characteristic yield strength. P363 Table B-24 [3] gives the geometric properties:  mm²; ,  and  mm⁴;  and  mm³.

[p1665] For the conservative uniform compression classification [1, Table 5.2]:

[p1669] The section is Class 2. Use plastic cross section resistances, with elastic global analysis. No plastic global redistribution or plastic hinge mechanism is used; this distinction is required for high strength steel under [14, 5.4.3].

[p1670] Cross section compression and bending

[p1673] For the RHS compression and uniaxial bending approximation [1, 6.2.9.1(5), Equation 6.39]:

[p1678] The major axis shear area is  mm² [1, 6.2.6(3)]:

[p1681] Hence no shear reduction to bending resistance is required [1, 6.2.8(2)]. The two gross section checks are not substitutes for member buckling.

[p1682] Flexural and torsional buckling

[p1683] Select hot finished hollow section curve a0, , for S460 to S700 [14, application of 6.3; 15, Table 5.2]. Using the common equations:

[p1686] For example,  and ; the remaining values follow directly from the common reduction equation.

[p1687] The closed, doubly symmetric section has no coupled flexural torsional mode. Even neglecting all warping stiffness, its torsional elastic force is [1, 6.3.1.4; 3, Note 6]:

[p1691] Torsional buckling therefore does not reduce the gross compression resistance [1, 6.3.1.2(4)].

[p1692] For LTB, use the P363 RHS limiting length route [3, Note 8.2.2], conservatively taking  and neglecting the favourable moment gradient:

[p1696] Thus  under the selected UK RHS limiting length route. This is a different expressly selected route from the conservative general curve d beam checks earlier in the batch.

[p1697] Member interaction by Method 2

[p1698] Use [1, 6.3.3(4), Equations 6.61 and 6.62; Annex B, Table B.1] for an RHS not susceptible to torsional deformation. There is no minor axis moment. For the moment diagram with equal end hogging and equal maximum sagging,  and . The concentrated load branch in [1, Table B.3] gives:

[p1701] For Class 2 plastic properties, select:

[p1704] Conservatively retain , without using the optional zero value for uniaxial bending. The two checks are:

[p1707] Conclusion. The prescribed S690 chord is adequate for the supplied actions and buckling lengths. Major axis compression and bending interaction governs at 0.916. The result depends on the stated lateral restraints, Class 2 geometry and certified S690 properties; it does not include the excluded welded joint checks.

[p1708] C065 S460M internal column and weight comparison

[p1709] Separate storey forces

[p1710] The balanced opposing beam reactions cancel their nominal moments, not their axial forces. For the S460M UC, the reaction lever arms are  mm from a flange face pair and  mm from a web face pair. Each opposing pair gives equal and opposite  moments, so  at each floor under the stated symmetrical loading.

[p1711] The column carries 7775 kN above the upper level. Each beam level adds  kN compression. Therefore:

[p1714] The column between the two shown levels must be checked at 8675 kN. The lower reactions do not act in that upper segment. If the same section continues below the lower level, its separate demand is 9575 kN. No additional permanent action is invented on top of the supplied design forces.

[p1715] Section properties and thickness strength

[p1716] P363 Tables B-8 and B-9 [3] give:

[p1717] The S460M flange is thicker than 16 mm. Its product standard strength is  N/mm², not 460 [12, Table 4; 1, 3.2.1 and UK NA]. Conservatively use 440 throughout the target section.

[p1719] The tabulated flange ratio 6.89 lies between  and ; the web ratio 20.2 is below  [1, Table 5.2]. Thus the target section is Class 2 in compression, and:

[p1721] Both 8675 and 9575 kN are below the squash resistance, so member buckling is decisive.

[p1722] Flexural buckling of the target column

[p1723] Use the supplied 4000 mm buckling length about both axes. Since  and  mm, the first generation S460 rolled section choice is curve a about both axes,  [1, Tables 6.1 and 6.2; 15, Table 5.2]. The thickness reduction in yield strength does not change the nominal steel grade for curve selection.

[p1726] For example,  and . The common reduction equation gives  and  kN.

[p1727] Torsional buckling

[p1728] Explicitly assume the floor framing restrains twist, with torsional buckling length  mm. The beam and floor connections must deliver that restraint. For the doubly symmetric UC, flexural torsional coupling vanishes, but pure torsional buckling still needs consideration [1, 6.3.1.4; 3, Note 6.1]:

[p1732] Use curve a, consistent with the weak axis curve [1, 6.3.1.4(3)]:

[p1735] Weak axis flexural buckling governs over strong axis and torsional buckling.

[p1736] Storey conclusions and weight saving

[p1739] The prescribed section therefore passes between the shown beam levels, with approximately 1.5% resistance margin, but fails if it is also used for the 4 m segment below the lower level with the same restraint model.

[p1740] Using the actual tabulated masses, rather than rounded section names:

[p1743] Conclusion. The S460M UC passes at 8675 kN between floors but fails at 9575 kN below the lower floor. Its mass saving is 24.713%, or 232.4 kg per 4 m.

[p1744] C075 Effective properties of a lipped channel

[p1745] Geometry and bending interpretation

[p1746] Given ,  in compression,  in tension, , , , core  mm; , , , . Unequal flanges make  nonzero. Report the complete inertia tensor and principal properties.

[p1747] Assess the upper flange and lip conservatively at uniform yield compression; iterate the web about the nearly horizontal effective principal major axis. This defines the bending state. A different prescribed moment direction requires unsymmetric bending using the tensor reported below.

[p1748] The ratios , , ,  meet [2, Table 5.1 and 5.2(2)]. Gross area is  mm² and  mm². Gross centroid is  mm.

[p1749] Flange and distortional reduction

[p1752] Since , lip  [2, Equation 5.13b]:

[p1755] The L-shaped stiffener has ,  mm²,  mm⁴ and  mm. Its lip centroid is 6.38708 mm below the flange. With :

[p1758] Thus ,  and  mm. The tension flange and lip remain fully effective.

[p1759] Web iteration and properties

[p1760] Use , with  diagonalizing the current tensor, and web . For , select  [3, Table 4.1]. Set , , and retain  at the compression edge and  beside the neutral axis, plus the full tension zone. Start with reduced flanges and gross web:

[p1761] The final web has , , ,  mm. Retained web intervals are  and  mm. These coordinates and the flange strips above reproduce the section by the common summation equations.

[p1762] The sharp effective area is 196.033 mm², giving  mm². Effective centroid is  mm.

[p1763] Here . Using outer bounding-rectangle fibres conservatively gives ,  mm:

[p1766] Horizontal-axis geometric moduli of this effective assembly are  and  mm³. For curling [2, Equation 5.3a],  with , ,  gives 0.361 mm, below  mm.

[p1767] Conclusion. Adopt  mm²,  mm⁴ and governing  mm³. The associated section moment resistance is  kNm [2, 6.1.4].

[p1768] C076 Back to back channel wall stud

[p1769] Loading and effective compression section

[p1770] The pinned 3 m stud uses two rigidly connected 150 × 40 × 15 channels, , , core  mm, S350GD+Z, , , supplied  N/mm² and both resistance factors 1.0. There is no intermediate restraint. Assume concentric loading and the stated rigid connection provides composite member action. Assess the two thin webs separately for local buckling, without doubled-thickness credit.

[p1771] Conservatively interpret the internal wall as supporting a 6 m joist span on each side, at 0.6 m spacing. The floor line loads are the supplied ,  kN/m; the 7 kN upper-level load is already ULS:

[p1774] For one supporting span only, the demand would be 18.745 kN. The larger two-sided reaction governs this answer.

[p1775] Intersection widths are , ,  mm, ; midpoint widths are 146.743, 36.743, 13.3714 mm. Ratios , , ,  satisfy [2, Table 5.1 and 5.2(2)]. Both flanges are compressed, so .

[p1776] The uniform compression web uses , :

[p1778] Retain  mm at each web edge. One-channel ,  mm². The full member has ,  mm², ,  mm⁴. Symmetry gives no compression-induced centroid shift. Section resistance is  kN [2, 6.1.3].

[p1779] Member buckling and conclusion

[p1780] Take  mm. Select curve a about y and b about z for a back-to-back lipped-channel I-section [2, Table 6.3]; torsion uses the z curve [2, 6.2.3(4)]. Thus ,  [1, Table 6.1].

[p1781] Use coincident web midlines, conservatively neglecting the small web separation. The open-section formulae detailed in C078 give  mm⁴,  mm⁶ and  mm². Hence:

[p1783] For example  and  kN. Double symmetry eliminates torsional-flexural coupling.

[p1784] Conclusion. Minor-axis flexural buckling governs. The stud passes the conservative two-sided floor loading, , subject to the specified rigid interconnection and concentric reaction transfer.

[p1785] C078 Cold formed portal column

[p1786] Actions and effective sections

[p1787] The 4 m column consists of two 350 × 96 × 32 channels, , , core  mm, S350GD+Z. Use , , supplied  N/mm² and both resistance factors 1.0. The frame has 12 m span, 4 m bay, 10° roof slope, roof dead load 0.8 kN/m and snow 4.0 kN/m.

[p1788] Use the supplied first-order ULS actions without refactoring:  kN compression and  kNm. Self-weight is already in the analysis. All three buckling lengths are the supplied 4000 mm. For the supplied simply supported UDL critical-moment idealization, assume loading through the shear centre.

[p1789] Assume full composite channel action. Longitudinal connector spacing and capacity are not supplied. Failure under this favourable member assumption suffices to reject the trial under the selected route. Global frame imperfections and second-order effects must separately be included in the design actions where required [1, 5.2–5.3]; the supplied first-order forces alone do not establish their adequacy.

[p1790] The intersection widths are , ,  mm, ; midpoint widths are 344.416, 90.4157, 29.2078 mm. Ratios , , ,  meet [2, Table 5.1 and 5.2(2)].

[p1791] Uniform flange compression gives ,  and both edge strips 46.4437 mm. The lip ratio  selects , giving  and  mm. The stiffener has  mm²,  mm⁴ and  mm.

[p1792] The compression web uses , , giving , ,  mm. Retaining half at each edge and assembling both channels gives  mm²,  kN. Symmetry leaves its centroid unchanged, hence .

[p1793] For bending, retain the tension flange and lip in full and iterate the web with the horizontal neutral axis [3, Table 4.1]:

[p1794] Final , ,  mm; retained web intervals are  and  mm. The two-channel bending section has  mm²,  mm⁴ and  mm. Thus [2, 6.1.4]:

[p1797] Gross properties are  mm², ,  mm⁴. Double-channel symmetry preserves the principal axes. Curling from [2, Equation 5.3a], using , , , , is 0.272 mm, below  mm.

[p1798] Member stability

[p1799] For the coincident-web open-section model, integrate the sectorial coordinate along four flange/lip paths. Along a top flange ; along its lip . Other quadrants follow by symmetry. This gives:

[p1802] No enhanced torsional stiffness from a doubled web is credited. Substitution gives  mm⁴,  mm⁶,  mm² and  kN. Select curves a about y, b about z, and b for torsion [2, Table 6.3 and 6.2.3(4)]:

[p1803] Thus  kN. For the UDL critical-moment model, choose , fork ends, free warping, zero load height [6, Section 2, Table 3.2]. First  Nmm²; then:

[p1805] Use LTB curve b, expressly selected by [2, 6.2.4], through [1, 6.3.2.2]. With , , , :

[p1807] Interaction and conclusion

[p1808] The conservative section interaction [2, 6.1.9] gives . For member stability select [2, 6.2.5(2), Equation 6.36], retaining the 0.8 powers:

[p1810] Conclusion. The trial fails this member interaction route. At 44.82 kN it permits about 62.43 kNm, below 68.95 kNm. Revise the section or restraint.

[p1811] C085 Double angle tension member

[p1812] Member selection

[p1813] For the 220 kN design tension, use S235, ,  N/mm², , . The prescribed equal angles have table areas 480 mm² for L50 × 50 × 5 and 691 mm² for L60 × 60 × 6 [7, B-47]. The L50 centroid is 14.0 mm from the heel.

[p1814] For welded equal-leg angles connected through one leg, [4, 4.13(2)] permits the full gross area. Therefore [1, 6.2.3]:

[p1816] The welded 2L50 alternative passes at utilization 0.97518, subject to the connection below. There are no holes. Member length is not supplied; pure tension does not require a compression buckling check.

[p1817] The bolted detail has two holes in one line per angle, , ,  mm. Select [4, 3.10.3, Equation 3.12, Table 3.8]:  because  mm, and . Deduct one transverse hole per angle: ,  mm². The 0.7 factor accounts for one-leg connection eccentricity; do not substitute the ordinary flat-plate factor 0.9.

[p1818] The initial bolted member fails; the revised 2L60 member passes, .

[p1819] Designed bolted connection

[p1820] Bolt class, gauge and gusset thickness are not supplied. As additional design choices, use two M16 grade 8.8 through-bolts, the angles on opposite faces of a 12 mm S235 gusset, with both shear planes through threads. Set each bolt line at mid-leg width. Use a 100 mm wide gusset with a centred bolt line and end distance at least 50 mm, retaining the supplied pitch, end distance and holes. Assume a sheltered tension connection, so corrosion-related maximum pitch limits do not govern [4, Table 3.3, Note 1]. Provide washers and no packing plates.

[p1821] M16 coarse-thread  mm² [9]; grade 8.8  [4, Table 3.4]:

[p1823] Two bolts in double shear provide 241.152 kN. Each bolt transfers 110 kN total, 55 kN to each angle. Joint length 100 mm is below  mm [4, 3.8]. Total clamping length  mm does not activate the bearing-thickness cap [4, 3.7.1(6)].

[p1824] For a revised angle,  gives . Governing end-bolt . The inner-bolt pitch coefficient  is capped at 1. Conservatively use the end coefficient for both [4, Table 3.4]:

[p1826] For L50, ,  and bearing resistance is 46.6963 kN per angle per bolt, below 55 kN. The initial detail also fails bearing.

[p1827] The gusset bearing resistance is 128 kN per bolt, above 110 kN. Gross yielding is  kN; net rupture is  kN [1, 6.2.3]. Minimum end/edge 21.6 mm and pitch 39.6 mm are satisfied [4, Table 3.3].

[p1828] For conservative eccentric block tearing [4, 3.10.2, Equation 3.10], one revised angle has ,  mm²:

[p1830] For the gusset, ,  mm² gives 542.215 kN by the same expression, above 220 kN.

[p1831] Designed welded connection and conclusion

[p1832] For the welded 2L50 member, use a matching 12 mm gusset and 3 mm throat fillets. The simplified method gives  N/mm² [4, 4.5.3.3, Table 4.1]. Each angle transfers 110 kN. Taking the heel and toe weld lines as 50 mm apart, balance force through the 14 mm angle centroid:  kN,  kN.

[p1833] Adopt nominal heel and toe lengths 150 and 70 mm. Deduct  mm at the ends [4, 4.5.1], giving effective lengths 144 and 64 mm:

[p1836] Provide the end return weld shown, without crediting its resistance. Effective lengths exceed  mm; the longest weld is below  mm, so no long-weld reduction is required [4, 4.11]. The 3 mm throat corresponds to an approximately 4.25 mm equal-leg fillet, compatible with the 5 mm angle subject to the execution detail.

[p1837] Conclusion. Use 2L50 × 50 × 5 with the designed welds, or 2L60 × 60 × 6 with the designed two-M16 double-shear connection. Both resist 220 kN. The initial bolted 2L50 alternative fails. The specified bolt, gusset and weld choices are additions to the supplied data.

[p1838] C086 HEB 340 internal column

[p1839] Classification and section strength

[p1840] The braced internal column carries  kN. Both flexural buckling lengths are 4335 mm. Bending and shear may be neglected as specified. Use HEB 340 in S355, product-standard  N/mm² for its 21.5 mm flange [8, Table 7], ,  N/mm², .

[p1841] The HE 340 B property row [10] gives , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶. The catalogue warping entry 2454 has units  mm⁶.

[p1842] With , flange  mm gives . Web  mm gives  [1, Table 5.2]. The section is Class 1 in compression:

[p1844] Member buckling and conclusion

[p1845] For a rolled S355 H-section with ,  mm, select curve b about y and c about z, , 0.49 [1, Tables 6.1–6.2]. For completeness assume fork torsional restraint with  mm, and conservatively use the weak-axis curve c for torsion [1, 6.3.1.4; 2, Equation 6.33a].

[p1848] Here  mm². Substituting ,  and 4335 mm into the common torsional expression gives  kN.

[p1849] For example ,  kN. Double symmetry eliminates flexural-torsional coupling; there is no effective-area centroid shift.

[p1850] Conclusion. Weak-axis buckling governs and the column passes: .

[p1851] C088 IPE 450 frame beam

[p1852] Model and design actions

[p1853] Use the prescribed IPE 450 in S275 for both 10 m beam and 5 m column. A restrains vertical translation and permits horizontal translation; C is pinned; B is rigid. The ULS loads are 12 kN/m downward at the beam top flange and 20 kN horizontally at B. End secondary beams provide lateral bracing. Adopt the specified LTB factors , free warping and free lateral bending rotations, with end cross-sections restrained against lateral displacement and twist.

[p1854] Horizontal equilibrium gives  kN and beam axial force zero. The column produces a 100 kNm hogging beam end moment at B. Beam equilibrium gives ,  kN. For  in metres from A:

[p1856] The positive maximum is at  m,  kNm;  kNm and  kN. Zero moment occurs at 0 and 8.33333 m. The actual sign-changing diagram is used for LTB.

[p1857] A global sway screen uses elastic frame displacement with both  mm⁴:

[p1859] Using the conservative total vertical load 120 kN, [1, 5.2.1(4), Equation 5.2] gives . Beam compression is zero, satisfying the beam axial-force restriction on this approximate criterion. First-order elastic frame effects are acceptable under this screen. This global factor is distinct from the LTB load factor below.

[p1860] Section checks

[p1861] The IPE 450 row [10] gives , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  mm³. Use , :

[p1864] The section is Class 1 [1, Table 5.2], so  kNm [1, 6.2.5]. The 90.3 mm flange outstand is below  mm, permitting shear lag to be neglected [3, 3.1]. The rolled shear area [1, 6.2.6(3)] is:

[p1866] Thus  kN. The unstiffened-web shear-buckling limit is satisfied:  [3, 5.1(2)]. Since , no bending reduction for shear is required [1, 6.2.8].

[p1867] Elastic critical moment from the actual diagram

[p1868] The destabilizing load height is  mm above the shear centre. Determine  by an independent Vlasov elastic buckling analysis, permitted by [1, 6.3.2.2(2)] and [6, Section 1]. A pure-UDL coefficient is not assigned to the combined moment diagram.

[p1869] Take  mm, basis , lateral displacement  and twist . The basis satisfies fork and free-warping end conditions. With  Nmm and  N/mm, form the matrix entries:

[p1873] Solve for the smallest positive eigenvalue:

[p1875] The positive  is the destabilizing height contribution. Reversing the sign of  changes relative displacement/twist signs, not eigenvalues. Elastic terms are diagonal:  and .

[p1876] Using 160-point Gauss integration gives , , , , , in consistent N–mm generalized-coordinate units. All remaining entries follow the displayed integrals.

[p1877] Here . For validation, constant-moment loading at zero height gives 156.591 kNm by both the eigenproblem and . A pure shear-centre UDL gives , within 0.32% of the approximate 1.127 in [6, Table 3.2]. Design retains the actual diagram and top-flange height.

[p1878] LTB resistance and conclusion

[p1879] Use the general method [1, 6.3.2.2], rolled I-section , curve b,  [1, Tables 6.3–6.4]. Do not mix this with the modified method in 6.3.2.3:

[p1882] Thus  and  kNm.

[p1883] Conclusion. Beam A–B passes section bending, shear and LTB. Governing utilization is . The result includes the top-flange destabilization and rigid-joint end moment, and relies on the specified end lateral restraints providing fork restraint. Column strength and joint B resistance are separate design items.

[p1884] C091 Stainless steel CHS column

[p1885] Section and Third Edition basis

[p1886] For the pinned 3500 mm column, use CHS 159 × 4 in grade 1.4401,  kN, , ,  N/mm² and  [5]. Assume an ordinary welded or seamless section without post-fabrication annealing; the manual’s Table 5.1 curves exclude hollow sections annealed after fabrication.

[p1889] The stainless parameter includes the modulus correction [5, Table 4.2]: . Since , the CHS is Class 1 in compression. Full area is effective and [5, Equation 4.25] gives  kN.

[p1890] Buckling and conclusion

[p1891] Both flexural axes have  mm and . Select the hollow-section curve ,  [5, 5.3.3, Table 5.1, Equations 5.2–5.5]:

[p1897] For the circular closed section , , , so [5, Equation 5.7a] reduces to  kN, far above flexural critical load. Circular symmetry eliminates torsional-flexural coupling.

[p1898] Conclusion. Flexure governs and the CHS passes: . No Class 4 reduction or compression-induced eccentricity is needed.

[p1899] C094 Staggered stainless steel angle connection

[p1900] Geometry and bolt resistance

[p1901] The grade 1.4401 L100 × 100 × 10 connects through one leg to a 10 mm gusset using eight austenitic class 50 M16 bolts in 18 mm holes, threads in single shear. The two rows have 60 mm same-row pitch, 30 mm stagger, 35 mm gauge and angle edge distances 40 and 25 mm. Bolt positions are  mm in the 270 mm overlap. The angle pulls left, so angle bearing end distances are measured toward its right end, gusset distances toward its left end.

[p1902] Use , ,  N/mm²,  mm²,  [5, Tables 3.1, 3.3; 9]. Ignore root fillets, conservatively giving  mm². Select Category A bearing-type behaviour and provide washers under head and nut [5, 6.2.3–6.2.4]. Assume straight symmetric gusset tapers, width  mm. Reversing which row contains the first bolt does not worsen the conservative checks below.

[p1903] Minimum end/edge distance is  mm; the supplied 30 mm ends and 25 mm minimum angle edge pass. Same-row pitch 60 exceeds  mm. The stagger exception permits 35 mm gauge because it exceeds 21.6 mm and diagonal spacing  mm [5, Figure 6.2].

[p1904] The austenitic bolt shear coefficient is 0.5 [5, Equation 6.9]:

[p1906] Joint length 210 mm is below  mm, so no long-joint reduction applies [4, 3.8]. Bolt shear resistance is  kN.

[p1907] For bearing use stainless reduced ultimate strength [5, Equations 6.1–6.2]:

[p1909] An end bolt gives ; an inner bolt gives . The less favourable 25 mm angle edge gives . Using these minimum coefficients for every bolt in both components is conservative; upper-angle and tapered-gusset edges are farther away:

[p1911] All bearing resistances exceed individual bolt shear resistance. The manual’s group rule [5, 6.2.3] therefore uses the smallest individual resistance times eight. The bolt-and-bearing group resistance is 251.200 kN.

[p1912] Angle and gusset sections

[p1913] For the angle, compare straight and staggered net paths [5, 4.6.4]:

[p1915] Gross yielding is  kN. For the net factor [5, Equation 4.24],  mm implies , so . Ordinary net rupture is  kN [5, Equations 6.4–6.5].

[p1916] The manual’s one-leg angle Equations 6.7–6.8 are stated for a single bolt row, not this staggered two-row geometry. As an explicit conservative engineering screen for shear lag, apply the lowest three-or-more-bolt factor  to the actual minimum net area, taking no benefit from the second row:

[p1918] This is below the single-row interpolation  at 60 mm pitch [5, Table 6.1]. Extending the lower factor to two rows is engineering interpretation, not a literal manual formula. Strictly codified acceptance requires a justified eccentric-connection model or testing under [5, 6.2.3 and Section 9]. The bolt-group result is independent of this extension.

[p1919] Force enters the tapered gusset progressively. After bolt , force is at most  kN and width is  mm. Gross yielding resistance is  kN, exceeding demand for every ; at the last bolt it is 480 kN versus 251.2 kN. The unloaded near edge does not carry the full group force.

[p1920] A conservative lower bound to any two-hole gusset net path uses the smallest bolt-plane width throughout:  mm². With , rupture resistance is at least 365.783 kN, exceeding the whole force.

[p1921] Block tearing and detailing

[p1922] Use the conservative eccentric expression [4, 3.10.2, Equation 3.10], applicable through [5, 6.2.3]:

[p1924] For a one-row four-bolt edge block, use ,  mm². Resistance is  kN, above that row’s 125.6 kN demand.

[p1925] For the full two-row L-block, conservatively shorten the shear length to 210 mm: ,  mm², giving 275.821 kN > 251.2. A full U-block has ,  mm² and resistance 409.483 kN.

[p1926] For partial two-row L-blocks containing  successive bolts, a conservative lower bound is  and  mm²:

[p1927] The one-bolt block has ,  mm² and resistance 57.529 kN > 31.4. U-paths and single-row blocks have minimum resistance/demand ratios 1.630 and 1.616 respectively. The wider gusset cannot reduce these rectangular-leg bounds. Block tearing does not govern the assumed bolt-force distribution.

[p1928] The manual recommends maximum edge distance  mm [5, 6.2.3]. At the last bolt the tapered-gusset distance is 95 mm if in the lower row, or 110 mm if in the upper row. Either exceeds 80 mm; no supplied dimension has been changed to conceal this.

[p1929] Conclusion. The Category A bolt-and-bearing resistance is 251.2 kN, governed by threaded bolt shear. Gross, net and block-tear screens exceed it. Full acceptance remains conditional on resolving the gusset maximum-edge-distance recommendation and justifying the two-row one-leg angle force-transfer model. Bolt-group strength alone does not establish full compliance of the proposed joint.

[p1930] C095 Stainless steel plate girder with load stiffener

[p1931] Actions and effective flange reserve

[p1932] The simply supported 2500 mm girder carries a 440 kN midspan ULS point load. Use two 12 × 200 mm flanges, a 4 × 500 mm web, paired 12 × 98 mm transverse stiffeners at both supports and midspan, and 4 mm weld throats. Panel spacing is 1250 mm. The top flange is laterally restrained. Use hot-rolled grade 1.4462, , ,  N/mm² and the Third Edition factors.

[p1933] Adopt full-depth stiffeners welded to both flanges with their ends held laterally; this design detail supports the manual’s minimum stiffener buckling length . Select the manual’s shear-buckling route including flange contribution, then verify stiffeners and welds [5, 5.4.3–5.4.5, 6.4.2].

[p1935] The stainless parameter is . Web  and flange outstand  are within [5, Table 4.1].

[p1936] For a conservative flange-only bending reserve, omit web bending strength and beneficial weld-toe deductions. Uniform compression outstand  exceeds welded Class 3 limit  when divided by thickness [5, Table 4.2]. Use  [5, Table 4.4]:

[p1939] Shear lag cannot simply be ignored because  mm [5, 4.4.2]. Select the conservative elastic option [3, 3.3(1)a, Table 3.1], with no longitudinal stiffeners, ,  and .

[p1940] The equivalent compression flange width is  mm; tension flange width is  mm. With centroids at  mm, their areas are 2326.19 and 2376.63 mm². Summation gives  mm,  mm⁴ and:

[p1943] Thus flanges alone carry 275 kNm at utilization 0.56485. The web is Class 4 in bending, , but its bending contribution is unnecessary for this lower-bound route [5, Equation 4.29]. A lower elastic flange resistance is conservative when used in Equation 5.17.

[p1944] Flange-induced web buckling satisfies [3, Equation 8.1]: with elastic , the limiting . Curling [5, 4.4.3; 2, Equation 5.3a], at yield stress, is approximately 0.027 mm, well below 5% of the 524 mm overall depth.

[p1945] Shear buckling and simultaneous bending

[p1946] Each panel has . With no longitudinal stiffeners [5, Equations 5.15–5.16]:

[p1948] The stiffened-web threshold is  for  [5, 5.4.3], below 125. Therefore:

[p1950] Since , select Equation 5.13b:

[p1953] Web strength alone is insufficient. Include flange contribution [5, Equation 5.17] using the smaller equivalent width  mm, conservatively including local buckling and shear lag. Each outstand is below  mm. Retain the Third Edition coefficient 0.17:

[p1956] Thus , and:

[p1958] Total  kN is below the Equation 5.12a cap  kN. Utilization is .

[p1959] Because , effective flanges can carry all longitudinal bending. The member is below the domain requiring the web bending/shear interaction penalty [5, Equations 5.21–5.23]. Flange contribution already includes the simultaneous bending reduction; no web bending strength is relied upon.

[p1960] Load and support stiffeners

[p1961] The middle pair carries 440 kN; each support pair carries 220 kN. For the middle pair [5, 5.4.5, Figure 5.6], effective attached-web width is  mm. Apply the same conservative welded-outstand reduction 0.978344 to the 98 mm stiffener wings. Then ,  mm², gross ,  mm⁴.

[p1962] At  mm, use ,  for stiffener flexure [5, 5.4.5]. Check the out-of-web direction and conservatively screen the weak direction despite continuous restraint from the web. Torsion uses ,  [5, 5.3.4]. Conservatively omit warping stiffness:

[p1966] All exceed 440 kN. Plate crushing is  kN, or 962.264 kN after the conservative local reduction.

[p1967] At supports omit all attached-web credit, avoiding an assumed one-sided effective-web centroid. Conservatively ignore the 4 mm gap between wings. The bare pair has ,  mm², ,  mm⁴. At 375 mm length, weak  kN, , , so  kN > 220. Out-of-web flexural resistance is 962.264 kN; torsional resistance is approximately 792.8 kN. Thus the conservative weak screen governs.

[p1968] The intermediate-stiffener stiffness condition [5, Equation 5.37], for , is  mm⁴. The plate-pair inertia  mm⁴ exceeds it. Equation 5.35 for an unloaded intermediate stiffener is not substituted for the actual 440 kN concentrated load.

[p1969] Welds and conclusion

[p1970] For stainless fillet welds take  [5, 6.4.2, Equation 6.12] and  N/mm². Gross girder inertia is  mm⁴. Flange/web shear flow is  N/mm; two 4 mm throats give 47.421 N/mm². A conservative full-web shear-yield transfer bound is  N/mm², also below weld resistance, covering more than elastic shear flow after post-buckling redistribution.

[p1971] Use four vertical weld lines per stiffener pair. Conservatively deduct  from 500 mm, giving 492 mm effective length per line. Capacity is  kN > 440. Specify fitting or welds to transfer the load into both flanges and provide the adopted end restraint. All weld lengths exceed 40 mm and  mm [5, 6.4.2].

[p1972] Conclusion. The trial passes shear, simultaneous bending, stiffener and weld checks, with governing girder shear utilization 0.9636, subject to the stated full-depth stiffener and end-restraint detail. The web alone is insufficient; the permitted flange contribution supplies the remaining shear resistance.

[p1973] C096 Existing girder under concentrated load

[p1974] Actions and local web resistance

[p1975] Retain the 2500 mm span, grade 1.4462, two 12 × 200 mm flanges, 4 × 500 mm web, 4 mm weld throats, top-flange restraint and 12 × 98 mm support stiffeners. The new 110 kN ULS load acts at midspan without an intermediate stiffener. Support stiffener verification is expressly outside this task.

[p1976] Use the Third Edition manual and the specified prEN 1993-1-5:2004 interaction. Material and factors remain , ,  N/mm², , . Reactions are 55 kN and maximum moment is  kNm.

[p1977] Conservatively take the direct stiff bearing length  mm along the girder from the load plate, without extra dispersion through an unspecified plate height. Flange dispersion is included separately below [5, 5.4.4, Figure 5.5]. Require centred contact over at least this length across the web position.

[p1978] Select load type a, one-flange load resisted by web shear toward the supports [5, Figure 5.4], with  mm:

[p1981] Assume , hence select the nonzero branch [5, Equations 5.25–5.27]:

[p1984] From [5, Equations 5.33–5.34]:

[p1987] The branch is consistent. Equations 5.31–5.32 give ,  mm. Therefore [5, Equation 5.24]:

[p1989] Local load utilization is .

[p1990] Bending and draft 2004 interaction

[p1991] The identical cross-section has the conservative effective-flange modulus established in C095,  mm³, including local flange reduction 0.978344 and elastic shear-lag factor 0.990261. Flanges alone give  kNm. No web bending credit is needed; flange-induced web buckling remains within the limit checked there.

[p1992] Retain the 2004 draft definitions and interaction [3d, Equations 4.14, 6.14 and 7.2]. With zero axial force:

[p1995] Both are below 1, and the edition-specific combined condition is:

[p1997] The lower-bound modulus makes this an upper bound on the full effective-section bending utilization; omitting web bending strength cannot create an unconservative pass.

[p1998] Shear and welds

[p1999] With stiffeners at supports only, select the Third Edition Equation 5.14, rather than the intermediate-stiffener Equation 5.15. Its shear-buckling threshold  is below  [5, 5.4.3]:

[p2001] Since this exceeds , Equation 5.13b gives  and:

[p2003] No flange shear contribution is required. Since , no further bending reduction for shear is needed [5, Equations 5.21–5.23].

[p2004] For the two 4 mm web/flange welds,  mm⁴ and  mm³ give  N/mm and longitudinal throat shear 11.8553 N/mm², below  N/mm² [5, 6.4.2].

[p2005] The transverse load transfers in compression from flange to web. Adopt fitted flange/web contact at the loaded zone, consistent with the Section 5.4.4 bearing model. A different fabricated load path needs its own connection assessment. Over the effective length, design web compression is  N/mm², below  N/mm².

[p2006] Conclusion. With the stated centred load-introduction and flange/web bearing detail, the girder passes: patch resistance 116.97 kN, patch utilization 0.9404, and draft-2004 force-plus-bending interaction 1.0534 < 1.4. Web shear and longitudinal weld transfer also pass. Support stiffeners have not been reverified, as instructed.

[p2007] C002 Notched secondary beam

[p2008] Model and section data

[p2009] Assess the 356 × 127 × 33 UKB over 5,000 mm using SCI P358, Section 5 design procedures, Checks 6 and 7, printed pp. 125–126. The notch dimensions are 50 deep and 100 long. The supporting 457 × 191 × 82 UKBs establish the connection arrangement; their bending resistance is outside the requested secondary-beam assessment.

[p2010] SCI P363, universal-beam section-property tables, gives:

[p2011] Use , ,  and  [BS EN 1993-1-1, 3.2.1 and 3.2.6; UK NA, NA.2.4 and NA.2.15]. The flange thickness is below 16 mm. The bending classification is Class 1 [Table 5.2]:

[p2015] Local notch stability and method limits

[p2016] For a single top-flange notch in S275, P358 Check 6 permits the following dimensional stability limits. Although the beam is unrestrained, these local limits are checked in addition to the overall-stability procedure in Check 7.

[p2020] The notch therefore meets the local dimensional criteria. The overall-stability method is also within its stated range:

[p2022] Effective length for the notched member

[p2023] Use the conservative P358 presets  and . For , the Check 7 table gives  and  for a UKB. This  is the notch-table coefficient, distinct from the supplied in-plane-curvature factor .

[p2029] Elastic critical moment and design resistance

[p2030] Use NCCI SN003b, Section 2, Eq. (1), with , and Table 3.2 for a UDL: , . The load acts at the upper flange surface, so  is destabilizing. Retain the prescribed ; no curvature benefit is included.

[p2034] Adopt the rolled-section route of BS EN 1993-1-1, 6.3.2.3, Eq. (6.57). UK NA.2.17 selects curve c for , hence ,  and  [also SCI P362, 6.3.2.3, Tables 6.5–6.6]. Conservatively take the optional moment-distribution modifier as .

[p2040] Conclusion. The notch meets the local stability criteria and the P358 effective-length method applies. The design buckling resistance of the specified notched beam is 40.4 kNm. A load-dependent notch shear, bearing or demand-to-capacity check cannot be made without a load magnitude and is not part of the requested resistance-only output.

[p2041] C003 Roof and end bay bracing actions

[p2042] Geometry and equivalent stabilizing load

[p2043] Use BS EN 1993-1-1, 5.3.3, equations (5.12)–(5.14), for the elastic imperfection-force method. The bracing span is the 9 m building width. The 3 m end bay is the bracing-system depth in plan; the 1.5 m dimension is the spacing of restraint load-transfer positions. Neither replaces the 9 m span in the imperfection equation. All six roof beams contribute the prescribed coexisting maximum moment of 260 kNm. No beam or CHS resistance check is required.

[p2044] For a 356 by 171 by 51 UKB, SCI P363 gives actual overall depth 355.0 mm. Equation (5.14) explicitly uses overall depth rather than the flange-centroid separation:

[p2047] The equivalent constant compression-flange force is conservative for a beam whose moment varies along its span [5.3.3, Figure 5.6]. With six equally loaded restrained members:

[p2050] The design wind pressure is already factored. The required half-height tributary model gives:

[p2053] The entire gable wind is  kN; only 18 kN enters the roof bracing. Do not apply another wind action factor or assign the whole wall load to the roof.

[p2054] For first-order bracing deflection , equation (5.13) requires:

[p2057] Here lengths are in metres, so the deflection coefficient is:

[p2059] Ignoring bracing movement initially gives  kN/m.

[p2060] Supplied response points and load reconciliation

[p2061] Retain the supplied analysis responses exactly: 0.406 mm under 7.92 kN/m, and 0.422 mm under 8.07 kN/m. Using these displacements with the independently assembled imperfection load gives:

[p2064] Thus the supplied final line load 8.07 is not precisely consistent with the actual 355 mm beam depth and the stated six-beam imperfection model. The supplied analysis outputs are not changed or represented as responses to these recomputed loads.

[p2065] To close the small remaining load–displacement iteration, adopt an explicit local linear continuation of the two supplied response points. This is an engineering response approximation, not an additional Eurocode coefficient. In mm, with q in kN/m:

[p2067] Substitute this relation into the load equation:

[p2070] Adopt the rounded envelope q = 8.16 kN/m. It gives  mm, and the corresponding required load is:

[p2072] The feedback coefficient is 0.046295, well below unity. This continuation is only 0.09 kN/m above the supplied higher-load response point. The design actions below use the rounded reconciled envelope; values directly associated with the supplied 8.07 kN/m load are also identified for comparison.

[p2073] Restraint loads and support reactions

[p2074] At the adopted total line load:

[p2077] For the seven transfer positions across six 1.5 m intervals, use half tributary widths at the edges:

[p2079] Check  kN. These are aggregate loads collected from the gable wind and all six beams. The stabilizing load attributable to one equally loaded beam is  kN/m, giving 1.540 kN at an interior restraint position and 0.770 kN at an edge. Wind adds 3.00 and 1.50 kN respectively to the aggregate interior and edge loads.

[p2080] Diagonal action envelope

[p2081] For an explicit conservative force path, idealize the roof end bay as a pin-jointed rectangle 9 m wide by 3 m deep, with one tension diagonal active for a given wind direction. Ignore sharing with the compression diagonal. Reverse the active diagonal when wind reverses. The CHS 114 by 5.0 designation is retained; its ability to sustain compression is not inferred or checked.

[p2083] The diagonal component parallel to the building length has ratio , so the maximum conservative roof-diagonal action is:

[p2085] For a 3 m long by 5 m high end-wall bracing panel, conservatively carry the full corresponding roof-support design reaction into one active wall diagonal:

[p2088] The associated vertical couple at the wall-bracing nodes is  kN. These are restraint-system design actions. The balancing forces applied to the restrained beams must remain in a compatible whole-building force model; imperfection forces are not additional external wind.

[p2089] BS EN 1993-1-1, 5.3.3(4)–(5), has an additional local-force check at splices in restrained compression members. No such beam splice or rotated plastic hinge is specified here, so neither that local splice force nor the plastic-hinge restraint force in 6.3.5 is added to this elastic assessment.

[p2090] Conclusion. On the declared imperfection and tension-only action model, use 8.16 kN/m total roof-bracing load, 36.72 kN at each support, and active diagonal envelopes of 116.12 kN in the roof and 71.37 kN in the end-wall panel. The small difference from the supplied 8.07 kN/m analysis load is explicitly reconciled above. Brace sizing and resistance verification are outside the task.

[p2091] C006 UKB beam with supplied critical moments

[p2092] Actions and classification

[p2093] Assess the fixed 457 by 191 by 67 UKB in S275 over 9000 mm. Use the given factored loading and upstream action diagrams: UDL 3.7 kN/m, point loads 140 and 70 kN, end hogging moments −260 and −223 kNm, interior moments +134 and +78 kNm, and shears 137 and 106 kN. The governing supplied absolute moment is 260 kNm. No lateral restraint is inferred merely from the three 3000 mm panels.

[p2094] The characteristic loads explain the rounded factored values. For the UK alternative fundamental combination, EN 1990 equation (6.10b), use  [UK NA, Table NA.A1.2(B)]:

[p2099] The two variable point loads belong to the same dependent action and act together. Neither one is reduced as an independent accompanying action. For comparison, the usual non-storage building  [UK NA, Table NA.A1.1] makes equation (6.10a) loads 4.05 kN/m, 117 kN and 58.5 kN. Those loads do not justify rescaling a mixed frame moment diagram. The task expressly supplies the governing upstream ULS analysis, which is retained without a new frame analysis or replacement by unrounded loads.

[p2100] SCI P363 gives , , , , , ,  and . Use  and .

[p2104] Both elements are Class 1 [BS EN 1993-1-1, Table 5.2], so:

[p2106] Shear and lateral torsional buckling

[p2107] Use 6.2.6(3):

[p2110] The maximum shear 137 is below half this resistance, 324.971, so 6.2.8(2) requires no bending reduction. The web slenderness 47.953 is also below , so no shear-buckling resistance calculation is required.

[p2111] Retain  and  kNm, including the stated bottom-flange loading and end fork conditions. Apply BS EN 1993-1-1, 6.3.2.3, and UK NA.2.17–NA.2.18. As , the UK rolled-section curve is c, , with  and .

[p2121] Conclusion. The specified UKB passes the requested ULS member checks on the supplied analysis. LTB governs at utilization 0.895. Plastic section resistance is appropriate because the section is Class 1. No additional load-height factor is applied to the supplied critical moment; frame redesign and vertical deflection are outside the stated task.

[p2122] C008 UKC beam with supplied critical moments

[p2123] Section resistance and supplied analysis

[p2124] Assess the fixed 305 by 305 by 97 UKC in S355 over the entire 9000 mm span. B and C mark the bottom-flange point loads; do not infer intermediate lateral restraints from the 3000 mm panels. Use the supplied upstream moments and shears: maximum absolute moment  kNm, other specified values −280, +320 and +250 kNm, and maximum  kN. Both end sections restrain lateral movement and twist, with minor-axis rotation and warping free, as encoded in the supplied critical moments.

[p2125] SCI P363 gives , , , , , ,  and . Use  for , and British .

[p2126] For classification [BS EN 1993-1-1, 5.5 and Table 5.2]:

[p2129] The flange exceeds the Class 2 limit , but is below : Class 3. The web has  and does not govern. Therefore use elastic, not plastic, modulus:

[p2131] For shear [6.2.6(3), rolled I and H sections]:

[p2134] Since , no bending reduction is needed [6.2.8(2)]. The clear web slenderness 24.919 is below , so shear buckling is unnecessary [6.2.6(6), EN 1993-1-5 recommended ].

[p2135] UK modified lateral torsional buckling route

[p2136] Retain the supplied values  and  kNm. They already represent the actual loading, bottom-flange application and prescribed restraints; do not apply a second load-height correction.

[p2137] Use BS EN 1993-1-1, 6.3.2.3, with UK NA.2.17. For a rolled section with , use curve b, ,  and  [UK replacement Table 6.5; Table 6.3].

[p2141] For the moment-distribution modification, use UK NA.2.18:

[p2146] Apply all bounds in 6.3.2.3:

[p2150] Conclusion. The fixed UKC beam passes the requested ULS member strength and stability checks. Class 3 elastic resistance must be used; LTB governs at utilization 0.803. The supplied upstream analysis and critical moments are retained. Frame redesign and vertical deflection are outside the task; concentrated-load connection or bearing details are not specified by this member assessment.

[p2151] C016 Opposing beam end plate connections

[p2152] Verification route and geometry

[p2153] Use SCI P358, Section 4.5, Checks 1, 2 and 4–10, for partial-depth flexible end plates. Retain the specified 200 mm width and 140 mm gauge on both sides. A wider plate is not rejected merely because 150 mm is the usual smaller-beam recommendation; its actual shear and block-tearing resistance is checked. Lateral-torsional buckling of both supported beams is explicitly restrained.

[p2154] The smaller plate height is ; the larger is . Their side edge distance is . Use ,  for both end plates and supported beam webs. The main beam has 22.1 mm flanges; conservatively take its entire cross-section yield strength as 265, with  [SCI P362, Table 4.1]. P363 properties used are:

[p2155] Both plates exceed the recommended minimum length :  and . Interpret the smaller lower-flange chamfer as a localized bolt-clearance cut that does not extend to the notch-root section or interrupt the web welds. The 50 mm notch clears both supported and supporting flange-plus-root dimensions: the largest is  [P358 Check 1]. Bolt end/edge distances 40 and 30 exceed 26.4; pitch 70 exceeds 48.4 and gauge 140 exceeds 52.8 [BS EN 1993-1-8, Table 3.3].

[p2156] Welds and supported beam web shear

[p2157] The 6 mm fillet leg gives . P358 Check 2 requires  for S275:  and . Thus the prescribed continuous web welds meet this full-strength-web criterion.

[p2158] P358 Check 4 takes :

[p2161] Resistance at each top notch

[p2162] For an independent conservative section calculation, omit root fillets and retain a flange rectangle  and a web rectangle , where . Measure the centroid  from the bottom face:

[p2167] For the smaller beam,  and . For the larger,  and . Subsequent values are:

[p2168] The shear and moment expressions are P358 Check 5:

[p2170] For example, the smaller area is . Both shears exceed half their respective notch shear resistance, so:

[p2173] Hence  and . The end-plate thickness is included in the lever arm. The problem permits full elastic resistance of these short tee sections without another classification check.

[p2174] Local notch stability also passes [P358 Check 6]. For S275,  and 52.782 are both below 54.3, so the limits are  and . Numerically, , ,  and . Overall notch LTB Check 7 is unnecessary because the beams are restrained.

[p2175] Bolts and plate shear

[p2176] For each M20 bolt,  kN. Use the P358 Check 8 reduction of 0.8 for accompanying bolt tension. Bearing coefficients, conservatively common to all end-plate bolts, are:

[p2180] This gives 84.214 and 101.057 kN per bolt. Therefore the smaller group resistance is , and the larger is  kN. Common through-bolts have two shear planes; checking each supported plate against its own shear plane is conservative for the stated opposing arrangement.

[p2181] P358 Check 9 gives:

[p2185] All expressions above give N before conversion to kN. The 1.27 factor accounts for accompanying in-plane bending. Since  on both sides, the short-plate half-tension block formula and additional short-plate bending check are not invoked.

[p2186] Supporting web and conclusion

[p2187] Use the supplied four-row boundary region as a conservative local envelope containing the entire two-sided force, rather than inventing an unprovided six-row boundary. P358 Check 10 for two supported beams gives:

[p2192] For supporting-web bearing, , :

[p2195] Even assigning all 890 kN to the common eight bolts gives  kN. Main-beam global bending and shear require the upstream beam actions, which are not supplied; this check concerns local connection effects.

[p2196] Conclusion. The specified 200 by 10 and 200 by 12 plates, M20 class 8.8 bolts, 6 mm welds and both notches satisfy the stated local ULS joint checks. The highest supported-web utilization is . No beam redesign or serviceability calculation is required by this task.

[p2197] C040 Column base with anchor tension

[p2198] Design basis and force model

[p2199] Use the component method in BS EN 1993-1-8, 6.2.5, 6.2.6.9–6.2.6.12 and 6.2.8.3. The specified tensile resultant acts on the anchor line, while compression acts through the compression-flange centroid. Keep both supplied load situations separate.

[p2200] For the 305 × 305 × 118 UKC, P363 gives , , , , ,  mm²,  mm³ and  mm³. The plate is 600 × 600 × 50. Each anchor line contains four M24 grade 8.8 bolts.

[p2201] Use the thickness-dependent product strengths: column  and base plate ,  [BS EN 10025-2:2004, strength data reproduced in SCI P362, Table 4.1; BS EN 1993-1-1 UK NA.2.4]. Adopt ,  [BS EN 1993-1-8 UK NA, 2.2(2)]. For C30/37 concrete, the prescribed bearing basis gives:

[p2203] The concrete coefficients follow BS EN 1992-1-1, 3.1.6 and its UK NA. No additional foundation enhancement is applied.

[p2204] With compression  positive in the following equilibrium equations:

[p2208] Both cases require tension anchors; a compression-only force model would be inappropriate.

[p2209] Compression component

[p2210] The compression projection follows 6.2.5, Eq. (6.5):

[p2212] The plate projections are  and , both greater than . Opposite flange patches do not overlap because . Omit the web patch in the moment-resisting model, as required by 6.2.8.3(1).

[p2216] The flange and adjacent web compression component, from 6.2.6.7, Eq. (6.21), is:

[p2218] The compression resistance is therefore 2187.33 kN. Utilizations are  and .

[p2219] Plate and anchors in tension

[p2220] Use 6.2.6.11 and the tension T-stub rules in 6.2.4. The prescribed  is retained. Divide the four-bolt line into two identical two-bolt T-stubs, each with tributary plate width , bolt gauge  and edge distances . Use the outside-tension-flange row of Table 6.6.

[p2221] For each pair, the circular-pattern candidates are:

[p2224] The non-circular candidates are:

[p2227] Thus the conservative total effective length is  mm. For four bolts, Table 6.2 defines  rows of two bolts. Its anchor-elongation criterion gives:

[p2229] For an anchor bolt,  mm before adding grout, washer and half-nut allowances. Therefore  and the no-prying branch applies without needing an assumed embedment length.

[p2233] From Table 3.4, using  and tensile stress area  mm² [BS EN ISO 898-1; metric-thread stress-area table]:

[p2236] The steel anchor utilizations are 0.179 and 0.983. Situation 2 governs the tension component.

[p2237] Column and the specified 12 mm flange weld

[p2238] The conservative extreme-fibre column checks use elastic section properties [BS EN 1993-1-1, 6.2.9.2]:

[p2241] The column is compact in uniform compression:  and  [Table 5.2]. Plastic compression-component resistance is therefore available.

[p2242] A sawn end transfers compression by contact. Conservatively assign moment and axial force to flange resultants for the tensile weld:

[p2246] For a right-angle 12 mm leg weld, . Take one external flange run and two internal outstand runs. Deduct  from each run [6.2.3(4), 4.5.1(2) and 4.5.2].

[p2248] Use the directional method in 4.5.3.2. The weaker plate has  and  [Table 4.1]. For flange tension normal to the plate, , .

[p2251] The separate normal-stress check is . The specified 12 mm leg weld passes by the directional method. The simplified weld method would give only 985.84 kN; it is not the adopted acceptance route.

[p2252] As a check on 6.2.3(4), the other components limit the joint moment to 365.66 kNm in Situation 1 and 355.05 kNm in Situation 2. The latter gives a tensile-flange force of  kN, still below 1207.40 kN. Thus the specified weld does not govern the joint resistance.

[p2253] Shear transfer and conclusion

[p2254] Conservatively ignore friction and distribute  kN to all eight anchors:  kN each. From 6.2.2(7), Eq. (6.2):

[p2257] The governing shear/tension interaction [Table 3.4] is:

[p2259] The plate-hole bearing resistance [Table 3.4] is:

[p2262] Minimum edge and pitch requirements are also satisfied: ,  and  [Table 3.3]. To transfer all shear through a compression-flange weld, the Eurocode minimum throat  mm already gives more than 300 kN resistance over the available runs; its actual size is not supplied and must meet that minimum [4.5.2 and 4.5.3.3].

[p2263] Conclusion. The specified plate, steel anchors and 12 mm tension-flange weld pass the adopted component and directional-weld checks in both situations. The governing utilization is 0.983, in anchor tension. Final base approval additionally requires the unspecified compression-flange weld to satisfy the stated minimum and the anchor embedment, concrete breakout/pull-out and foundation reinforcement to resist the calculated forces [6.2.6.12(3)–(6)]. Those resistances cannot be established from bolt grade and plate dimensions alone.

[p2264] C046 SHS tension member and tee connection

[p2265] Material and member resistance

[p2266] Use the fixed S355 hot-finished 100 by 100 by 6.3 SHS and 127 by 152 by 21 UKT. P363 gives SHS  mm². The actual tee dimensions are , , ,  and root radius 8.9. Use ,  on the British product-strength basis [SCI P362, Table 4.1]. The SHS has no bolt holes.

[p2268] Apply the required 2.5 to 1 spread through both sides of the tee flange and ignore its root radius. The effective loaded width of each of the two affected SHS walls is:

[p2270] As a conservative effective-area interpretation of this connection spread [BS EN 1993-1-8, 4.10, non-uniform stress distribution]:

[p2273] At the 120 mm wide tee web, check gross yielding and net fracture [BS EN 1993-1-1, 6.2.3]:

[p2277] Bolt bearing and block tearing

[p2278] For two threaded-plane M20 bolts,  kN. Distances satisfy ,  and  [BS EN 1993-1-8, Table 3.3]. For bearing [Table 3.4]:

[p2282] The transverse two-bolt group is concentric. Check its central U-shaped block using BS EN 1993-1-8, 3.10.2(2), with the conservative joint factor 1.25:

[p2285] For a possible single-edge block,  and . Use the eccentric block branch, equation (3.10):

[p2287] The conservative single-edge block check governs at ; bolt bearing utilization is .

[p2288] All round weld

[p2289] Use the simplified fillet-weld method [BS EN 1993-1-8, 4.5.3.3],  for S355 [Table 4.1], and conservative :

[p2291] Conservatively count only four straight SHS face lengths , omitting the curved corners, and deduct  per run [4.5.1]:

[p2294] The effective run length 72.615 exceeds both 30 and . The reduced SHS effective-area check above addresses load introduction into the walls. This model transfers load from the walls into the tee web by compression/shear spread through the flange; it does not assume an unsupported tee-flange tension cantilever.

[p2295] SHS subgrade selection

[p2296] Adopt the UK internal-building temperature basis °C and the PD 6695-1-10 tabulated route [2.2, Table 2; reproduced in SCI ED007, Appendix A]. The prescribed brittle-fracture force is 95 kN, so:

[p2298] Take the localized all-round weld as welded moderate under UK NA.2.1.1.2 to BS EN 1993-1-10. To allow explicitly for non-uniform gross wall loading, conservatively take . This gives a −10°C gross-concentration shift [UK NA.2.1.1.3], represented by one column to the right in the PD/ED007 tables. No additional radiation, strain-rate or cold-forming shift is required: radiation loss is zero, the rate is at most the reference rate, and the section is hot finished.

[p2299] For welded moderate at stress ratio 0.15, the internal table gives S355JR and J2 limits 37.5 and 100 mm; after the one-column shift they become 30 and 82.5 mm. Both exceed 6.3. JR is a table comparison, not the selected EN 10210 hollow-section designation. Specify S355J2H, with 27 J at −20°C [BS EN 10210-1, designation and impact requirements]. Its thickness limit comfortably exceeds 6.3; selecting the tee subgrade is outside the task.

[p2300] Conclusion. The fixed SHS, tee, two M20 bolts and 6 mm all-round weld satisfy the stated tension checks. The conservative tee-web edge-block check governs at utilization 0.920. Specify the SHS as S355J2H.

[p2301] C055 Hollow section roof truss

[p2302] Geometry loading and selected members

[p2303] Use a two-dimensional pin-jointed truss with A pinned and H a vertical roller. All imposed gravity loads act at the stated joints. Interpret the supplied area loads as horizontal plan-area loads. Preserve the exact panel and bottom-chord dimensions; the labelled 30 degree internal angle is rounded. From the 15 degree pitch:

[p2305] The adopted node coordinates are:

[p2306] Thus  degrees. For example ,  and .

[p2307] Select S355 hot-finished SHS members as follows [SCI P363, hot-finished square-hollow-section property tables; BS EN 10210]. Use  and British .

[p2308] Add the selected truss self-weight to the specified construction and services loads. Its mass and equivalent plan-area action are:

[p2309] The group lengths in metres are:

[p2314] Distribute this small self-weight through the same prescribed joint-load pattern. Then:

[p2316] The roof is category H, accessible only for normal maintenance and repair [BS EN 1991-1-1, 6.3.4 and UK NA, category H roof-load provisions]. Retain the specified  kN/m²; the smaller snow action is not the governing alternative gravity variable load. Do not add maintenance and snow loads together [6.3.4.2]. No wind or uplift action is supplied for this design situation.

[p2317] Use BS EN 1990 equation (6.10), , as a conservative fundamental route permitted by the UK NA:

[p2320] For the characteristic SLS combination:

[p2322] B, D and G each carry ; A and H each carry . Total downward load is , so support reactions are  kN at ULS. The 7 joints and 11 members satisfy  and form a stable, statically determinate planar triangulation.

[p2323] Independent axial analysis

[p2324] Use joint equilibrium with tension positive. At A, the net vertical force transmitted to the truss is :

[p2327] Apply  and  at each successive joint, using the coordinate-derived direction cosines. The complete solution is:

[p2328] As checks, joint C has  horizontally, to rounding. At D, the upward components from BD and DG total ; the downward diagonal components total , leaving exactly the applied .

[p2329] Member strength and buckling

[p2330] For S355, . The P363 flat-wall slenderness values are 12.9, 17.0 and 12.0, all below : the sections are Class 1 in compression [BS EN 1993-1-1, Table 5.2]. Use  because all wall thicknesses are below 16.

[p2331] For the four rafter members and the two compressed short internal members, retain the prescribed joint-to-joint effective length about both axes. Equal SHS properties make the two flexural checks identical. Hot-finished S355 hollow sections use buckling curve a,  [6.3.1.2, Tables 6.1–6.2]:

[p2334] For example  and  kN. The web calculation substitutes ,  and  into the same equations.

[p2335] Tension members have welded joints and no specified holes, so net area equals gross area. Check both yielding and fracture [6.2.3]:

[p2337] This gives 663.850 kN for AC, CE and EH, and 312.045 kN for CD and DE. The largest chord tension utilization is ; the diagonal tension utilization is . No compression buckling check is applied to a member that remains in tension under this specified gravity combination.

[p2338] Deflection calculation

[p2339] Use elastic axial stiffness  for each bar. For a bar with direction cosines , assemble the following matrix into the corresponding joint degrees of freedom:

[p2341] Set  and solve  with downward nodal values  at A, B, C, D, E, G, H. The table below gives the independently assembled solution for F = 1 kN, followed by the SLS vertical displacement using  kN. Positive horizontal values are to the right; positive vertical results in the last two columns are downward.

[p2343] The maximum occurs at C and E rather than at the ridge. The pin-jointed model has straight bars between nodes, so the maximum interpolated vertical displacement is also at one of these nodes.

[p2344] Conclusion. Adopt the listed 100 by 100 by 6.3 rafters, 100 by 100 by 5 tension chord and 60 by 60 by 4 internal SHS members in S355. They pass the stated gravity ULS and SLS member design; rafter buckling governs at utilization 0.648 and maximum deflection is 21.75 mm. This is an axial-member design on the supplied pin-jointed and joint-restraint model. A fabrication joint schedule requires weld and node geometry that the problem does not provide; local hollow-section joint resistance under BS EN 1993-1-8, Section 7, is not established by an axial member check.

[p2345] C066 Hybrid welded plate girder

[p2346] Resistance model and actions

[p2347] Use EN recommended values  [EN 1993-1-1, 6.1]. Adopt the nominal-strength option in 3.2.1 and Table 3.1:  for S460 flanges of thickness 20 and  for the 12 mm S355 web. This is an explicit EN recommended basis, rather than the British product-thickness option. Take ,  and  [3.2.6].

[p2350] Flange classification [Table 5.2] gives  and , between  and : Class 3. For the web,  and : Class 4 in pure bending.

[p2351] Adopt a conservative lower-bound bending model: take no web contribution to bending resistance, retain only the two Class 3 flanges, and check the web separately for shear buckling. This avoids assigning flange strength to the weaker web and avoids claiming an unreduced Class 4 web contribution. It is more conservative than an effective-web hybrid calculation under EN 1993-1-5, 4.3–4.4. Gross elastic properties are retained for the elastic critical moment as required by EN 1993-1-1, 6.3.2.2(2).

[p2352] Shear lag and flange bending resistance

[p2353] For each flange outstand,  and . Because , include elastic shear lag [EN 1993-1-5, 3.1–3.3, Table 3.1, sagging branch; no longitudinal stiffeners so ]:

[p2356] Using this conservative elastic effective width at ULS, the flange-only second moment and modulus are:

[p2360] Using the overall extreme-fibre distance 750 is conservative even though only the flanges contribute to this resistance.

[p2361] Lateral torsional buckling

[p2362] Assume ordinary fork supports with free warping and no intermediate lateral restraint, , consistent with a simply supported member; take non-destabilizing loading through the shear centre. For a doubly symmetric welded I-section, the derived thin-plate properties are:

[p2366] Use the standard fork-supported elastic critical-moment expression [Access Steel NCCI SN003b, equation (1), UDL coefficient ]:

[p2368] Apply the general LTB method, EN 1993-1-1, 6.3.2.2, not the UK rolled-section modification. A welded I-section with  uses curve d,  [Tables 6.3–6.4]. With the conservative flange-only reference resistance:

[p2373] The governing utilization is . The small margin makes the assumed fork restraints and non-destabilizing load position material to the result.

[p2374] Web shear and flange induced buckling

[p2375] Use EN 1993-1-5, 5.1–5.3, Annex A.3. For the single unstiffened panel, :

[p2379] Take recommended  for steel up to S460. For the specified non-rigid end posts, the slender branch of Table 5.1 is , not the rigid-end-post tension-field branch:

[p2382] No flange contribution to shear is needed. The upper shear cap  kN is not governing. Under EN 1993-1-5, 7.1, no further moment reduction is needed when the applied moment is below the flange-only resistance; . This also avoids relying on web bending while the web carries shear.

[p2383] For flange-induced web buckling, use the elastic resistance coefficient  [EN 1993-1-5, 8(1), equation (8.1)]:

[p2385] Support detail and conclusion

[p2386] The web-to-flange weld must transfer the bending shear flow. Since , EN 1993-1-5, 9.3.5 permits  N/mm. As an explicit weld design choice, provide a continuous 6 mm leg fillet on each web face. On the EN Table 3.1 nominal S355 web basis, ; the weaker connected steel governs. With  and  [EN 1993-1-8, 4.5.3.3 and Table 4.1]:

[p2388] This is a selected weld provision, not a weld size stated in the question. The support stiffeners and non-rigid end posts must satisfy EN 1993-1-5, 9.3.2, 9.4 and 9.3.5, including reaction transfer, effective web participation, stiffener buckling and welds. Their dimensions are not supplied. As a necessary yield-area requirement, an S355 support stiffener system would need  mm², with a larger area if buckling reduces its resistance. This is a requirement, not an assumed supplied stiffener size.

[p2389] Conclusion. The girder cross-section, shear-buckling resistance and LTB resistance pass on the explicitly adopted EN model. LTB governs at utilization 0.986. Acceptance of the actual support assembly remains conditional on the unspecified end stiffeners and welds developing the 1304 kN reactions and the assumed fork restraints.

[p2390] C079 Steel temperature and gypsum board thickness

[p2391] Thermal model and section factors

[p2392] Use the uniform steel-temperature model in EN 1993-1-2, 4.2.5.1, for the unprotected section, and 4.2.5.2 for the protected section. Use the prescribed 598.5°C limiting steel temperature directly. R90 means that this temperature must not be exceeded at 90 minutes in the thermal calculation. A mechanical member-resistance assessment is outside this question.

[p2393] Adopt initial steel and gas temperatures of 20°C. For the standard fire, select the recommended convection coefficient 25 W/(m²K), fire emissivity 1.0 and configuration factor 1.0 [EN 1991-1-2, 3.2.1 and 3.1]. Select carbon-steel surface emissivity 0.7 [EN 1993-1-2, 2.2(2)]. The gas temperature is [EN 1991-1-2, equation (3.4)]:

[p2395] The manufacturer’s HE 340 B section table gives , , , , root radius  mm and  mm². The four-sided exposed steel contour includes the flange faces, flange tips, web faces and four curved root surfaces:

[p2398] Per unit member length, . The unprotected and hollow-box factors are therefore:

[p2401] For an I section under nominal fire exposure, include shadowing using equation (4.26a) [EN 1993-1-2, 4.2.5.1]:

[p2404] For the board enclosure use its inner box perimeter, without a steel-contour shadow correction [4.2.5.2(4), Table 4.3]. No clearance is specified; adopt the tight hollow box. The same inner-perimeter factor is permitted by 4.2.5.2(4) where a clearance exists. No moisture delay is credited because no moisture or tested delay is supplied.

[p2405] Unprotected steel after 30 minutes

[p2406] Use steel density  kg/m³ [EN 1993-1-2, 3.2.2]. For the transient calculation use the temperature-dependent steel specific heat from 3.4.1.2, equations (3.2a)–(3.2d), in J/(kgK). With  in °C:

[p2411] The supplied constant 600 J/(kgK) is retained for the protection heat-storage correction below; it does not replace the temperature-dependent property in the EN transient calculation.

[p2412] Use explicit time increments  s, within the 5 s limit in 4.2.5.1(4). At the start of each step, calculate the net heat flux using EN 1991-1-2, 3.1, equations (3.1)–(3.3):

[p2414] Here flux is in W/m² and 273 is the absolute-temperature offset used in the Eurocode radiation equation. Apply EN 1993-1-2, equation (4.25), repeatedly from °C:

[p2416] This recurrence, the fire equation and the stated specific-heat branches fully define the calculation. Selected numerical results are:

[p2417] The gas temperature at 30 minutes is °C. Repeating with 0.25 s increments gives 732.078°C, a change of 0.013°C. Adopt 732°C for the unprotected steel temperature after 30 minutes.

[p2418] Protection heat storage and trial thickness

[p2419] Use the supplied hollow gypsum-board properties:  W/(mK),  J/(kgK) and  kg/m³. The heat-storage correction in ECCS No 89, Section 4, is:

[p2421] Here  is in metres. The corrected thermal factor is:

[p2423] For preliminary sizing, adopt a trial corrected factor H = 900 W/(m³K). This is an explicitly selected trial, not a prescribed Eurocode coefficient. As a numerical check of its thermal significance, integrate : H = 900 gives 581.86°C at 90 minutes, below 598.5°C. The limiting factor for this constant-specific-heat auxiliary model is 944.80 W/(m³K), found by solving for a 90-minute temperature of 598.5°C. The final thickness is verified with the EN protected-steel equation next.

[p2424] Setting H = 900 gives:

[p2427] Select 15 mm total board thickness, rounded upward from 14.395 mm. At 15 mm:

[p2430] Verification of the selected board thickness

[p2431] Verify 15 mm directly with EN 1993-1-2, 4.2.5.2, equation (4.27), including the protection heat capacity. Use temperature-dependent  in this EN verification, retain all supplied board properties and use 0.5 s increments, below the 30 s limit [4.2.5.2(3)]. At each step:

[p2435] Use  during the rising fire, as expressly required by equation (4.27), and update . The calculated 90-minute result is:

[p2437] A 0.25 s increment gives 574.746°C. Directly solving this EN recurrence for the limiting thickness gives 13.924 mm, which is below the selected 15 mm. These checks support the rounded selection without requiring a detailed temperature-history plot.

[p2438] Conclusion. The unprotected HEB 340 reaches approximately 732°C after 30 minutes. With the given constant board properties and continuous four-sided hollow encasement, 15 mm total gypsum-board thickness gives approximately 575°C at 90 minutes, satisfying the specified 598.5°C thermal limit. The enclosure, joints and fixing arrangement must retain that continuous protection for the stated duration [EN 1993-1-2, 3.4.3].

[p2439] C080 HEB column protection for R90

[p2440] Fire load section and restraint selections

[p2441] Retain the explicit material basis  and  even though a product-thickness strength reduction might otherwise be considered. Use EN recommended  [EN 1993-1-2, 2.3]. The prescribed fire load reduction gives:

[p2443] ArcelorMittal Orange Book, HE sections, HE 340 B property row, gives , , , , ,  cm²,  cm⁴ and  cm⁴. Use these rounded catalogue properties consistently, so  mm². They give  mm.

[p2444] For fire classification [EN 1993-1-2, 4.2.2]:

[p2448] The section is Class 1. Adopt fixed-fixed fire buckling length  in both planes. This follows the explicitly supplied fixed supports and braced fire model; it is consistent with the continuity treatment in EN 1993-1-2, 4.2.3.2. Do not use 0.7L, which describes a different end condition.

[p2453] Minor-axis flexural buckling governs. The fire compression model represents member imperfections; no separate arbitrary imperfection moment is added.

[p2454] Independent critical temperature

[p2455] Use EN 1993-1-2, 4.2.3.2, equations (4.5)–(4.7), for compression-member fire resistance. The compression imperfection parameter is:

[p2457] At a uniform steel temperature :

[p2462] This fire curve has no ambient 0.2 slenderness offset. Temperature factors come from Table 3.1. Between 600 and 700°C, interpolate  from 0.47 to 0.23 and  from 0.31 to 0.13. Solve :

[p2464] At this root, , , ,  and :

[p2466] This independently calculated critical temperature is distinct from the supplied 598.5°C original comparison temperature. A generic utilization-only critical-temperature equation for a non-buckling member would not replace this compression-member calculation.

[p2467] At the supplied unprotected 90 minute temperature 999.7°C, interpolate between 900 and 1000°C:

[p2470] The same compression equations give , ,  and:

[p2472] The bare column therefore fails R90 by a large margin.

[p2473] Section factors and nomogram protection thickness

[p2474] For four-sided exposure, include the rolled root curves in the steel perimeter. From geometric arc replacement:

[p2478] For a hollow rectangular board encasement, use its inner perimeter rather than the exposed steel contour [EN 1993-1-2, Table 4.3]:

[p2480] The corresponding bare-section shadow factor is [4.2.5.1, equation (4.26a)]:

[p2482] Use the ECCS No 89 fire-resistance nomogram, Sections 4 and 6, only for its general protected-heating relation. The compression temperature limit has already been derived independently. At approximately 600°C and 90 minutes, select a conservatively rounded modified thermal section factor H = 900 W/(m³ K) from the insulated-steel curves. The graphical reading is not treated as an exact temperature integration.

[p2483] ECCS Section 4 includes the protection heat-storage correction:

[p2485] Use the prescribed nomogram values , , ,  and  in SI units:

[p2488] The positive quadratic root gives  m. Select 15 mm total gypsum-board thickness. At this thickness:

[p2491] An independent zero-heat-storage integration with constant steel heat capacity 600 gives a 90 minute temperature of 581.86°C for , below 603.69°C. Its exact limiting value for that simpler model is  W/(m³ K), confirming that the chosen rounded graphical factor is conservative. The final thickness is also checked below with the EN protected-steel equation and variable heat capacity; the two different heat-storage formulas are not mixed.

[p2492] Supplementary thermal consistency calculations

[p2493] Use the ISO 834/EN 1991-1-2 standard curve , with  in minutes. The required 0.5 s explicit forward scheme samples the driving gas and steel temperatures at the start of each interval, initially 20°C. Use EN 1993-1-2, 3.4.1.2, carbon-steel heat capacity:

[p2495] The units are J/(kg K). For bare steel use equation (4.25), prescribed convection 25, steel emissivity 0.7, fire emissivity 1.0 and configuration factor 1.0:

[p2498] For the 15 mm protected column use EN 1993-1-2, 4.2.5.2, equation (4.27):

[p2501] Use  for the rising standard-fire curve, as required by the protected-temperature expression. Gas increments use the known start and end times; the heat-transfer driving temperature remains the start-of-step value. Thus no end-of-step gas temperature is substituted into the explicit heat-flow term. The first bare interval has zero heat input, and the first protected interval is clipped to zero cooling.

[p2502] The two 10800-step calculations give:

[p2503] The bare calculation gives 20.338 minutes to 598.5°C, reproducing the supplied 20.3 minute comparison after rounding. It reaches the independently derived 603.69°C critical temperature at 20.585 minutes. These are different crossing temperatures, not contradictory fire-resistance results.

[p2504] At the protected 90 minute temperature 574.749°C, Table 3.1 gives  and . Therefore ,  and :

[p2507] Conclusion. The unprotected HEB 340 fails R90. For the prescribed thermal properties and four-sided hollow encasement model, 15 mm total gypsum-board thickness gives 574.75°C at 90 minutes and fire buckling utilization 0.834, satisfying R90. This thickness is a calculation for the specified material properties and continuous hollow encasement; board joints, fixing and continuity must provide that protection configuration. It is not a product-specific certification.

[p2508] C087 Beam with two restraint arrangements

[p2509] Cross section resistance

[p2510] Use EN 1993-1-1 with recommended , ,  and  [3.2, 6.1]. ArcelorMittal Orange Book, IPE section properties, gives for IPE 400:

[p2514] Classification [Table 5.2] gives  and : Class 1 in bending.

[p2516] For a rolled I-section [6.2.6(3)]:

[p2520] Shear buckling is unnecessary because , using the recommended  [EN 1993-1-5, 5.1(2), 5.1(5)].

[p2521] The maxima are not co-located. Nevertheless,  everywhere, so there is no shear reduction of bending resistance [EN 1993-1-1, 6.2.8(2)]. The section utilizations are  and .

[p2522] Six metre beam braced only at its ends

[p2523] Adopt fork supports with free warping, . The supplied straight-sided moment diagram is used directly, with sagging positive:

[p2525] The slopes are in N;  is in mm. The moment-gradient jump corresponds to an equivalent mid-span vertical load:

[p2527] This load is used only to reproduce the prescribed moment field in the stability model. Retain the independently supplied 75.9 kN ordinate for the section shear check. Treat the upper-flange load as a vertical load whose application point follows the section during twist;  mm is destabilizing.

[p2528] Because unequal end moments and top-flange loading occur together, determine  by an elastic buckling calculation rather than assigning a coefficient for a different moment diagram. This follows EN 1993-1-1, 6.3.2.2(2), and the general-analysis route in SN003b, Section 1. A reproducible sine-series calculation is set out below.

[p2529] For , use  and . These satisfy zero lateral displacement and twist, with natural free-warping end conditions. The second-order elastic potential is:

[p2531] Here  scales the supplied moment and equivalent load together. With , the assembled terms are:

[p2535] Solve the coupled equations  and . Equivalently, find the smallest positive root of:

[p2537] For numerical reproduction, integrate the two linear pieces of  separately. The first entries are  N/mm,  Nmm,  N,  N and  Nmm.

[p2538] Adopt  kNm. The last refinement changes it by 0.0011%.

[p2539] Use the general LTB route in 6.3.2.2, Eq. (6.56). For a rolled I-section with , EN Table 6.4 gives curve b,  [Table 6.3]. These are EN recommended selections, not the UK modified rolled-section selections used in C002.

[p2545] Beam also braced at midspan

[p2546] The stated braces restrain the compressed flange laterally and prevent twist. Use two 3000 mm fork-supported segments with no warping fixity. Loads applied at the restraint sections contribute no destabilizing load-height term to the segment buckling model.

[p2547] Each segment has a linear moment diagram. Use SN003b, Section 2, Eq. (3), and interpolate  between , , and ,  in Table 3.1.

[p2549] The common uniform-moment value at  is  kNm. The numerical results, using the same curve-b equations, are:

[p2550] Conclusion. Both restraint arrangements pass the specified section and LTB checks. With end restraints only, 139.1 kNm governs the resistance; with the additional effective mid-span restraint, the governing resistance is 407.9 kNm. The central IPE 600 is not the governing member identified in the task.

[p2551] C089 Full column under compression and bending

[p2552] Assessment route and properties

[p2553] Verify the full 6000 mm member using EN 1993-1-1, 5.2.2(7)(b), 6.2.9 and 6.3.3, with Annex B Method 2. The supplied  kN and maximum  kNm already include global second-order effects. Retain  and ; do not amplify the global sway effects again.

[p2554] For stability, interpret the specified braces at A, B and C as effective full-section lateral and torsional restraints, without warping fixity. This explicit interpretation is needed to use 3000 mm LTB segments. A brace restraining only the centroid laterally would not, by itself, establish that condition.

[p2555] ArcelorMittal Orange Book gives IPE 360 properties:

[p2560] Retain the supplied , . Use  and EN recommended  [3.2.1, Table 3.1; 6.1].

[p2561] Classification and governing section

[p2562] The flange is Class 1: , where . The web clear depth is .

[p2563] Under the actual compression/bending combination, the plastic compression fraction is:

[p2565] The Table 5.2 Class 1 web limit is , exceeding . However, under uniform compression the web exceeds the Class 3 limit .

[p2566] Adopt a conservative Class 4 compression envelope throughout the interaction assessment: use  for uniform compression and the elastic bending modulus. This avoids relying on plastic interaction resistance for a section that is Class 4 under pure compression.

[p2567] For the uniformly compressed web, ,  [EN 1993-1-5, Table 4.1 and 4.4, Eqs. (4.2)–(4.3)]:

[p2571] The compression reduction is symmetric, so . Under pure bending the section is Class 1 and no local reduction is needed. Conservatively use  mm³ rather than the plastic modulus.

[p2572] At the governing top section [EN 1993-1-1, 6.2.9.3, Eq. (6.44)]:

[p2576] Shear is neglected as explicitly permitted in the task. No separate numerical checks of additional cross-sections are required.

[p2577] Flexural and torsional buckling

[p2578] For both axes use  and . Table 6.2 selects curve a about y and curve b about z for this rolled I-section, , : , .

[p2580] Also check torsion [6.3.1.4]. For a sinusoidal twist, equating the elastic torsion/warping energy and the destabilizing axial-force energy gives the critical force below. With no warping fixity and :

[p2584] Since this exceeds  kN and the same minor-axis curve applies, torsion does not govern. Doubly symmetric geometry eliminates flexural–torsional coupling.

[p2585] Lateral torsional buckling

[p2586] On the upper segment B–C, the end moments are 110 and 220 kNm of the same sign, so ,  [SN003b, Table 3.1]. This segment governs: A–B has  and  with the same length and section. There are no transverse loads between restraints; .

[p2589] Use the EN recommended rolled-section route in 6.3.2.3: Table 6.5 selects curve c, , , .

[p2593] The EN moment-distribution modification is included [6.3.2.3(2), Eq. (6.58), Table 6.6]:

[p2598] Full member interaction

[p2599] Use the elastic/Class 4 columns of Annex B Tables B.1–B.2. Table B.3 requires  for the sway mode. Between out-of-plane braces on B–C, .

[p2602] This is below its cap .

[p2605] The minor-axis moment and centroid-shift terms are zero. The two 6.3.3 interaction checks, Eqs. (6.61)–(6.62), become:

[p2608] Conclusion. The governing section and the full 6 m column pass, with governing utilization 0.953, provided the specified out-of-plane braces provide the lateral and torsional restraint used above. The full 6 m length remains in the major-axis flexural check. If the intermediate brace restrains only the centroid laterally, this numerical LTB conclusion does not apply until its torsional effectiveness is established.

[p2609] C090 HEB 320 first storey beam column

[p2610] Section model and classification

[p2611] Use the prescribed non-sway model, , and the full 4335 mm LTB segment. Retain  kN,  kNm at the base and −10.6 kNm at the top. Opposite signs refer to the internal member moment diagram. Shear is negligible by instruction. Do not use moment labels from other storeys or infer sway amplification from the surrounding building.

[p2612] Use the explicit material basis ,  and . Adopt EN recommended  [EN 1993-1-1, 6.1]. The material preset is retained even though the flange thickness exceeds 16 mm.

[p2613] The ArcelorMittal Orange Book HE 320 B row gives:

[p2614] Use the catalogue’s rounded properties consistently. For the most conservative uniform-compression classification [Table 5.2]:

[p2618] The section is Class 1, including under the stated compression plus bending. There is no effective-area reduction or effective-centroid eccentricity.

[p2619] Cross section resistance and compression buckling

[p2620] An elastic stress check provides a conservative section proof [EN 1993-1-1, 6.2.1(5) and 6.2.9]:

[p2622] The gross axial and plastic moment resistances are:

[p2625] For rolled H sections with  and , select curve b about y, , and curve c about z,  [6.3.1.2, Tables 6.1–6.2]. Use:

[p2629] For example,  kN. Both flexural compression checks pass.

[p2630] For completeness, consider open-section torsional buckling [6.3.1.4]. Use standard end restraint against twist with free warping, consistent with the restrained LTB segment; do not assume enhanced warping fixity. For the doubly symmetric section the shear centre and centroid coincide, so elastic torsional equilibrium gives:

[p2633] Use the z-axis curve c for this mode [6.3.1.4(3)]. The resulting ,  and  give  kN, above the governing minor-axis resistance 3967.86 kN. Symmetry decouples the elastic torsional and flexural modes.

[p2634] Lateral torsional buckling and member interaction

[p2635] Retain the supplied Mcr = 5045.1 kNm from LTBeam for the actual unequal end moments and end restraints. Use the EN general LTB procedure [6.3.2.2], not the British modified rolled-section route. A rolled I section with  uses curve a,  [Tables 6.3–6.4]:

[p2640] Select Method 2, Annex B, for the 6.3.3(4) beam-column interaction equations (6.61) and (6.62), with the torsionally susceptible I-section branch, Table B.2. The general LTB curve’s 0.2 plateau parameter is retained; a 0.4 parameter from another LTB method is not substituted.

[p2641] For the straight-line end-moment diagram [Table B.3]:

[p2644] Let  and . For Class 1 plastic properties, Table B.1 gives:

[p2648] For Table B.2, , so its normal Class 1 branch and lower bound apply:

[p2652] There is no minor-axis moment, so the  and  moment terms are zero. The two complete active interactions are:

[p2655] The equivalent-moment factors belong to the axial–bending interaction model; they do not replace the actual-diagram Mcr or justify an additional Mcr multiplier. Member imperfections are represented by the selected buckling curves and interaction rules, so no extra arbitrary imperfection moment is added.

[p2656] Conclusion. The HEB 320 beam-column passes the specified non-sway assessment. The governing interaction is the minor-axis equation at utilization 0.457. This result retains the prescribed 355 MPa strength, unit effective-length factors and supplied LTBeam critical moment.

[p2657] C093 Two fillet weld groups under eccentric loading

[p2658] Geometry and force sharing

[p2659] Use an elastic line-weld model with constant throat, as prescribed. Both identical weld groups share every applied force equally. Each lies in a y–z plane; x is normal to that plane and z is positive downwards. Take the vertical weld at original  mm, since each 175 mm horizontal run terminates at  mm relative to the column centreline.

[p2660] For one group, the effective full-size weld length is  mm. Measure  from the vertical run toward the free horizontal-run ends. Its centroid is:

[p2662] Thus the centroid is  mm relative to the column centreline. The load eccentricities from this centroid are:

[p2664] In local centroidal coordinates, the vertical run is at , the free ends at , and the horizontal runs at .

[p2665] The per-group forces and moments are:

[p2670] These moments follow directly from . In particular, the 300 mm load coordinate is not the eccentricity from the weld centroid.

[p2671] Line section properties and elastic tractions

[p2672] The line second moments, before multiplication by throat , are:

[p2677] Superpose the direct forces, out-of-plane bending and in-plane torsion. The line forces  are in N/mm; the stresses on the joint plane are :

[p2680] For example, at the upper free end , , with moments in Nmm:

[p2684] The endpoint values are:

[p2685] Each traction is linear along a straight run. The square of each relevant equivalent stress is a convex quadratic there, so a maximum occurs at an endpoint. At a junction, assess the throat orientation of each meeting run separately.

[p2686] Material and directional weld method

[p2687] Use annealed grade 1.4401 plate minimum  N/mm² [Stainless Design Manual, third edition, Table 3.1]. The matching or stronger weld metal is supplied. For stainless steel use  and  [Table 2.1; 6.4.2, Eqs. (6.12a)–(6.12b)].

[p2688] For horizontal runs the along-weld traction is . The 45° throat resolves  and  into  and . Assess both mirrored throat orientations for the pair of groups. At the governing upper free end, the adverse resolution is:

[p2692] At vertical runs interchange the in-plane normal and along-weld directions:  enters the 45° resolution and  is along the weld. The endpoint envelopes are:

[p2693] The directional equivalent-stress limit is . Therefore:

[p2695] The largest absolute normal-stress numerator for either mirrored orientation is 854.173 N/mm. The separate normal-stress condition gives:

[p2697] Thus the directional method requires a throat of at least 4.89 mm; a 5 mm throat satisfies it.

[p2698] Prescribed basic strength approach

[p2699] Also apply the requested conservative joint-plane equivalent-stress limit  N/mm². With normal stress  and in-plane shears , :

[p2701] At the upper free end:

[p2703] The other endpoint numerators are 1296.199, 1212.606 and 2071.205 N/mm, so the upper free end governs.

[p2705] Adopt  mm. The resulting basic equivalent stress is  and the directional equivalent stress is . The shortest run is 175 mm, exceeding both 40 mm and  mm [manual 6.4.2]. The supplied full-size length assumption means no end-length deduction is applied.

[p2706] Conclusion. Required throat is 4.89 mm by the directional method and 5.69 mm by the prescribed basic-strength method. To satisfy both, specify at least a 6 mm throat, equivalent to equal legs of  mm; a nominal 9 mm equal-leg weld provides this throat.

[p2707] C097 Stainless steel RHS column and fire resistance

[p2708] Geometry and ambient actions

[p2709] Use the stainless manual, third edition, with conservative annealed 1.4401 strengths , , , and . No section corner radii are given: use the explicitly adopted sharp-corner RHS model with outside depth 100, width 50 and uniform thickness 6. The narrow face is 50 mm wide; the force acts 90 mm outside that face, so the centroidal eccentricity is:

[p2711] With EN 1990 recommended fundamental factors:

[p2714] The base is pinned and the top is restrained against lateral translation. Use  about both axes; first-order moment varies linearly from zero at the base to  at the top. This preserves the problem’s boundary model; it is not a uniformly bent cantilever.

[p2715] Derived properties are:

[p2720] The material factor is . The largest internal compression slenderness is : Class 1 even under uniform compression [manual Table 4.2]. There is therefore no effective-centroid shift.

[p2721] Ambient compression and bending

[p2722] Manual 5.3.3, equations (5.2)–(5.5), uses hollow-section  and  [Table 5.1]:

[p2728] The cross-section linear interaction is  [manual 4.7.6]. Use the prescribed  in equation (5.40):

[p2730] The closed RHS does not require a separate open-section LTB reduction. The lateral force associated with the linear moment diagram is  kN. Even using only the two 88 by 6 webs gives  kN; there is no shear-related moment reduction.

[p2731] Fire action and temperature integration

[p2732] Use the supplied accidental combination  [EN 1990, 6.4.3.3; manual 2.3 and 7.1]:

[p2734] Use the externally exposed perimeter only; the closed cavity is not separately exposed. The section factor is:

[p2736] Use  for a convex hollow section [EN 1993-1-2, 4.2.5.1], steel density 7850 as prescribed, , resultant emissivity 0.2 and configuration factor 1. The gas curve and steel heat capacity are [EN 1991-1-2, 3.2.1; stainless manual 7.3.2, equation (7.4)]:

[p2739] For reproducibility use explicit forward heating, gas and steel temperature at the start of each 2 s interval [EN 1993-1-2, equation (4.25)]:

[p2742] At the first step both temperatures are 20 and the increment is zero. Repeating the same recurrence for 900 intervals gives:

[p2743] Fire resistance at 30 minutes

[p2744] Use stainless manual Table 7.1 for 1.4401, not carbon-steel strength factors. The values governing interpolation are:

[p2745] For example . Linear interpolation of the other columns gives the values shown. For Class 1 bending, manual 7.2 and 7.4.4 use the 2% total-strain strength factor:

[p2748] For compression, retain the room-temperature buckling parameters 0.49 and 0.4 [manual 7.4.3, equations (7.8)–(7.12)]:

[p2750] This gives  and . Applying the same  and  equations gives:

[p2751] For example  kN. Use .

[p2753] For the linear zero-to-maximum end-moment diagram,  and  [manual Table 7.3]. Equations (7.28)–(7.29) give:

[p2757] This is manual equation (7.24). For the closed RHS, no LTB reduction is required; the alternative equation (7.25), if conservatively checked with  and , gives , also satisfactory. A direct section check gives .

[p2758] Conclusion. The RHS passes the ambient check at 0.466 and the prescribed unprotected R30 check at 0.488. The adopted centroidal eccentricity is 140 mm, correctly including the stated 90 mm outside-face distance.

[p2759] C101 Welded stainless steel beam column

[p2760] Material and cross section model

[p2761] Verify the fixed welded I-section 200 × 200, with 6 mm flanges and web, grade 1.4401, length 3500. The design compression is 120 kN at eccentricity 200 mm, giving maximum first-order moment:

[p2763] Use annealed plate properties ,  and , . Adopt ,  [Stainless Design Manual, third edition, Tables 2.1 and 3.1, Sections 3.2–3.3]. No cold-work enhancement is assumed. Minor-axis flexural buckling is prevented as specified. Conservatively assess torsion and LTB over the full length rather than assuming the lateral restraints eliminate those modes.

[p2764] Neglect weld metal in section properties. The 3 mm weld throat gives leg  mm. Clear plate widths between weld toes are:

[p2767] The gross properties from the rectangular components are:

[p2771] Classification and effective properties

[p2772] The manual, Table 4.2, gives:

[p2774] For welded flange outstands, , hence Class 4. The uniformly compressed web has , hence Class 3. The section is Class 4 overall.

[p2775] Use welded-outstand reduction Eq. (4.1c), not the cold-formed reduction. With uniform flange compression,  [Table 4.4]:

[p2779] The uniform-compression reduction is symmetric, so . For pure bending only the compression flange is reduced. Its effective width is:

[p2781] Taking the bottom surface of the tension flange as , the component centroid positions are 3, 100 and 197 mm:

[p2785] Here the three local inertias are ,  and  mm⁴. Therefore:

[p2787] The effective neutral axis gives . Table 4.3 gives . The Table 4.2 Class 3 limit is , so no web reduction is required for .

[p2788] Cross section resistance

[p2789] Use manual 4.7.6, Eq. (4.34):

[p2793] Flexural and torsional buckling

[p2794] For welded open sections about the major axis, manual Table 5.1 gives , . Use Eqs. (5.2b)–(5.5b):

[p2800] For the doubly symmetric section, flexural–torsional coupling is absent, but pure torsion must still be checked [manual 5.3.1 and 5.3.4]. Use thin-wall torsion/warping properties [manual Appendix B; SN003b, Eq. (4)]:

[p2805] For torsion, Table 5.1 gives , :

[p2810] Thus  kN. No unsupported length for minor-axis flexural buckling is introduced.

[p2811] LTB and member interaction

[p2812] For a conservative full-length LTB check, take fork ends, free warping and  (no benefit from the eccentric-load moment gradient). There is no intermediate transverse load-height term. From manual Appendix B/SN003b, Eq. (3):

[p2814] Manual 5.4.2, Eqs. (5.8)–(5.11), gives  for welded open sections and plateau 0.4:

[p2819] For manual 5.5.2, use  and . The major-axis interaction factor before bounds is:

[p2822] The required bounds are , so adopt . The two required equations are:

[p2825] Conclusion. The fixed stainless steel section passes the cross-section and member checks. Governing utilization is 0.861, including full-length torsion and LTB. The 3 mm weld throat is used in the plate classification; a separate end-connection weld resistance is not implied because no end-connection weld arrangement or load-transfer detail is supplied.

[p2826] C102 Base plate under concentric compression

[p2827] Material and bearing strength

[p2828] Use BS EN 1993-1-8, 6.2.5 and 6.2.8.2, with the SCI P358 Section 7.5 effective-area method. For the 305 × 305 × 137 UKC, P363 gives , , , ,  and  mm². The base plate is 600 × 600 × 35, S275.

[p2829] Use ,  for the 35 mm plate and column  [BS EN 10025-2, strength data in SCI P362, Table 4.1; EC3 UK NA.2.4]. Take , . For C25/30 concrete [BS EN 1992-1-1, 3.1.6 and UK NA]:

[p2831] The prescribed distribution ratio gives , below the EC2 6.7 local-bearing cap of 3. The grout conditions permit  [BS EN 1993-1-8, 6.2.5(7)]. Therefore:

[p2834] Effective area and thickness

[p2835] From 6.2.5, Eq. (6.5):

[p2837] The available plate projections are 139.75 mm beyond the depth and 145.40 mm beyond the flange edges, so no clipping occurs. Also , so the flange regions do not overlap.

[p2838] For the rolled I-section perimeter:

[p2841] Conservatively round this down to  mm, consistent with P363 surface-area data. SCI P358 Section 7.5, Check 2, gives:

[p2846] As a separate thickness check, solve :

[p2849] The column bears directly on the plate, so compression transfer is by contact. Its direct stress is .

[p2850] Shear welds and interface

[p2851] Use the two 100 mm web-weld runs to carry all  kN. For the 8 mm leg, . Conservatively deduct  at each run [4.5.1(2)]:

[p2853] Each effective run exceeds both 40 mm and  mm. The weaker S275 plate gives  [Table 4.1]. From the simplified method, 4.5.3.3:

[p2857] For sand-cement grout, the permitted  gives  kN, exceeding 100 kN [6.2.2(6)]. Treating the specified grout as sand-cement mortar is an explicit interface assumption; a proprietary grout requires its tested friction coefficient. The minimum coefficient needed here is .

[p2858] Conclusion. The 35 mm plate and specified 8 mm web welds are adequate for the supplied compression and shear. Plate bearing/bending governs at 0.899 utilization. Interface shear transfer is adequate for sand-cement grout, or another grout verified to provide .

[p2859] C103 Fatigue of a hollow section chord

[p2860] Detail selection and geometric validity

[p2861] Use the nominal-stress method of EN 1993-1-9:2005, Sections 4–8 and Annex A, as permitted for stainless steel by the third-edition Stainless Design Manual, Section 8. Retain the supplied proof strength  for grade 1.4301. Do not substitute the carbon-steel fatigue curve for a different joint type.

[p2862] The two braces on the same chord face are interpreted as an in-plane K gap joint, assessed for chord fatigue. Table 8.7, detail 2, selects category 71 N/mm² at  cycles for , with slope m = 5.

[p2863] Brace inclinations and centreline eccentricities are not specified. To complete a numerical nominal-stress assessment, adopt symmetric 45° coplanar braces. This lies within Table 8.7’s 35°–50° interval and Table 4.2’s 30°–60° interval. For this interpretation:

[p2866] This lies between  and  mm;  satisfies the out-of-plane eccentricity restriction. The conclusion below is conditional on the actual joint satisfying these angle/eccentricity restrictions. The brace itself requires a separate fatigue assessment if its stress spectrum is to be verified.

[p2867] Design stress ranges and fatigue curve

[p2868] The specified damage-tolerant, low-consequence category gives  [EN 1993-1-9, 3(4)–(7), Table 3.1]. Take the supplied life spectrum as the fatigue-action spectrum, with ; no additional action factor is inferred from an unspecified operational load source.

[p2869] Conservatively interpret the nominal spectrum as arising from a pin-jointed truss analysis. Include secondary bending using the chord factor  for an RHS K gap joint [4(2), Table 4.2; 6.4, Eq. (6.3)]. The Table 4.2 geometric ranges are met by , ,  and the adopted 45° inclination.

[p2871] Thus the design ranges are 150, 105 and 60 N/mm². Do not reduce welded-joint fatigue ranges for mean compressive stress [7.2.1]. The largest range is below the Section 8 stress-range limit: .

[p2872] For category 71 with , use the Table 8.7 curve:

[p2874] All three ranges are above the -cycle cut-off  N/mm² and contribute to damage.

[p2875] Cumulative damage and conclusion

[p2876] Use Palmgren–Miner summation [Annex A, A.5]:

[p2879] Conclusion. The chord passes the fatigue-life check, including secondary-moment amplification, with D = 0.780. This result uses the stated geometric interpretation and requires the inspection and maintenance regime associated with damage-tolerant design. Actual brace angles and joint eccentricities must satisfy the identified validity ranges.

[p2880] C104 Selection of steel subgrades

[p2881] Adopted selection route

[p2882] Use the building procedure in PD 6695-1-10:2009, 2.2, Tables 2–3, as permitted by the UK NA to BS EN 1993-1-10. The applicable table is Table 3 for external steelwork, with standard minimum ambient temperature C. This is the adopted UK external-building basis; a colder project-specific minimum would require reassessment.

[p2883] The same original tables are reproduced in SCI P362, Table 4.4, printed p. 25. This route includes the UK treatment of detail type, stress ratio and steel grade directly in the limiting thicknesses. It is unnecessary to mix these tabulated limits with separate temperature shifts already embedded in them.

[p2884] The supplied strengths are for S355 to BS EN 10025-2:2004. Both flange thicknesses fall within , so  N/mm² [SCI P362, Table 4.1]. Therefore:

[p2886] The applied stresses are those due to , as specified; do not replace them with ULS factored stresses or infer an unprovided frequent-action reduction. Use the table’s at least 0.5 tensile-stress column for the beam. For the column, the supplied absence of tensile stress gives the at most zero column.

[p2887] Detail and temperature selections

[p2888] Use the default welded moderate category in UK NA.2.1.1.2. Check the attachment-length exception in Table NA.1 by measuring attachment extent along the longitudinal stress direction, including the 12 mm weld legs:

[p2891] The long-attachment exception is therefore not invoked for these localized flange welds. The column stiffeners and the explicit absence of gross beam-flange stress concentrations support  and  [UK NA.2.1.1.3; SCI P362, Table 4.3]. Weld residual stresses remain represented by the welded-detail category, even for the column with zero applied tensile stress.

[p2892] The corresponding Table 3 columns are combination 7 for the beam and combination 4 for the column. The Charpy test-temperature and steel-grade adjustments are already included in each sub-grade row.

[p2893] Limiting thickness comparison

[p2894] The beam satisfies , so select S355J0. The column satisfies , so also select S355J0. Zero applied tensile stress does not justify omitting the welded-column toughness selection.

[p2895] As a conservative sensitivity check, SCI ED007, Table 4.1, classifies typical stiffened welded beam–column details more severely. Taking the beam as welded severe gives a J0 limit of 22.5 mm; taking the column as welded very severe gives a J0 limit of 37.5 mm. Both still exceed the actual 19.6 and 31.4 mm thicknesses.

[p2896] Conclusion. Specify S355J0 for both the 457 × 191 × 98 UKB and the 305 × 305 × 198 UKC on the adopted −15°C UK external-building basis. J0 requires 27 J Charpy V-notch impact energy at 0°C [BS EN 10025-2:2004, sub-grade designation and impact-energy requirements]. The requirement concerns brittle fracture; it does not establish the strength of the welded connection.

[p2897] C105 Base plate under compression and moment

[p2898] Model and material basis

[p2899] Use BS EN 1993-1-8, 6.2.5 and 6.2.8.3. Assess only the simultaneous supplied combination,  kN and  kNm. Adopt two compression T-stubs under the flanges, with the web contribution omitted as required by 6.2.8.3(1). First establish whether tension anchors are needed; do not assume uplift simply because moment is present.

[p2900] For the 305 × 305 × 137 UKC, use the same P363 dimensions as C102: , , , ,  mm³. The plate is 600 × 600 × 40, S275. Use , column  and  [BS EN 10025-2:2004; SCI P362, Table 4.1; EC3 UK NA.2.4].

[p2901] For C25/30 concrete, use UK , . The stated dispersion and grout conditions permit ,  [EC2 3.1.6 and 6.7; EC3-1-8, 6.2.5(7)]:

[p2903] Force equilibrium and contact regime

[p2904] The flange resultants have lever arms:

[p2907] The applied eccentricity is:

[p2909] Accordingly both flange resultants are compressive in the adopted two-patch model [6.2.8.3, Table 6.7]. Their values are:

[p2912] Check equilibrium:  kN and  kNm. Both are positive; the specified action combination does not require tensile anchor resistance in this model.

[p2913] Plate bending and concrete bearing

[p2914] The available effective projection is:

[p2916] The plate-edge projections, 139.75 and 145.40 mm, both exceed . The flange bearing regions do not overlap because .

[p2917] For each flange T-stub:

[p2921] The compression-flange and adjacent-web resistance [6.2.6.7, Eq. (6.21)] is:

[p2923] Thus  kN per side. The two utilizations are:

[p2926] The maximum pressure over the effective compression patch is  N/mm².

[p2927] For the prescribed , the compression-only equilibrium limit is  kNm, above 185 kNm. This is the first-uplift limit of the adopted model, not the general ultimate moment resistance of a base with tension anchors.

[p2928] Conclusion. The 600 × 600 × 40 mm S275 base plate is adequate for the stated simultaneous compression and moment. Plate bending/concrete bearing governs at 0.820 utilization. No tensile-anchor capacity is needed for this combination. No shear action is supplied, and weld/anchor detailing beyond the specified bearing assessment cannot be verified without its geometry.

[p2929] C106 Bearing column splice

[p2930] Bearing and action model

[p2931] Use a prepared bearing splice: contacting plates transfer compression; bolts maintain alignment and transfer shear. Check tying separately. BS EN 1993-1-8, 6.2.7.1(14)–(15) requires splice material for 25% of maximum compression and transverse-force transfer. The non-bearing minima in paragraph (13) do not apply.

[p2932] SCI P363, universal-column tables, gives the following actual dimensions and properties:

[p2933] Both plates have , , with thickness 16. For M20 class 8.8 bolts,  mm² and  [BS EN ISO 898-1; metric coarse-thread stress-area table].

[p2934]  kN, and  kN.

[p2935] At the smaller section, the maximum and minimum elastic end stresses are:

[p2937] Both stresses are compressive and below 275. The permanent-load-only flange-force test also remains compressive [SCI P358, Section 6.5, Check 2]:

[p2938]  kNm.

[p2939]  kN.

[p2940] The conservative half-column model therefore requires no ordinary ULS plate separation. Full bearing preparation and contact are assumed.

[p2941] Compression distribution and alignment shear

[p2942] Adopt 45 degree compression spread through both contacting plates. Required offsets are:

[p2945] This assumes compression dispersion, not composite bending. Plate compression resistance on the upper footprint is  kN. Contact stress  also satisfies the lower-column material limit.

[p2946] For bolt shear and bearing [BS EN 1993-1-8, Table 3.4]:

[p2948] For shear parallel to the 140 mm pitch,  and . Thus:

[p2951] The other direction, , , also gives , . Plate gross shear resistance is  kN. Pitches exceed  and edge/end distances exceed  [Table 3.3]. Retain minimum end distance 87 despite the 1 mm nominal-depth rounding discrepancy.

[p2952] Separate vertical tying check

[p2953] The required tie force is the largest design single-storey reaction, 460 kN [BS EN 1991-1-7, A.6(2); SCI P358, 6.4]. Use accidental tying factor , separately from compressive ULS:

[p2956] Direct bolt tension passes before prying. Adopt a conservative one-way plate strip, simply supported at flange reaction lines, ignoring beneficial web support and flange rotational restraint. Use stipulated length 314.5, width 308 and thickness 16. Each bolt row carries half the tie force at distance:

[p2957]  mm.

[p2958] Beam equilibrium and BS EN 1993-1-1, 6.2.5 give:

[p2963] The plates bend separately. This one-way model does not demonstrate the required tie resistance; it does not predict the actual two-way collapse load. Acceptance through additional web/flange support requires a verified two-way model including weld restraint and prying.

[p2964] Weld dimensions are not supplied. As a necessary strength requirement for the 460 kN tie, an S275 fillet-weld group would need total effective throat area at least:

[p2966] Use the simplified weld method [BS EN 1993-1-8, 4.5.3.3; Table 4.1]. Actual weld dimensions remain unspecified.

[p2967] Conclusion. Bearing, 8 kN alignment shear and direct bolt tying resistance pass. The complete 460 kN tie check is not demonstrated by the conservative plate model, and weld sizes are unspecified. The supplied detail cannot receive an unconditional pass on this route.

[p2968] C107 Stainless steel staircase support channel

[p2969] Model and design actions

[p2970] Use the stainless manual, third edition, Table 3.1 and Sections 4.3–4.4, 5.4 and Appendix C. Adopt conservative annealed grade 1.4401 proof strength , ,  and ; take no cold-forming strength enhancement. Use the recommended . No bend radii are supplied, so interpret the nominal 200 by 75 by 5 channel as a sharp-corner section consisting of two full 75 by 5 flanges and a 190 by 5 web. The results apply to this stated geometric idealization.

[p2971] The only specified supporting channel is assigned the full 2.2 m stair width. Thus the characteristic stair line loads on the first 1.5 m are  and  kN/m. Adopt EN 1990 recommended fundamental factors 1.35 and 1.5, and the characteristic SLS combination . There is one variable action.

[p2974] For a partial UDL  over  m and a full-span UDL  over  m:

[p2977] Within A to C, . The maximum is at  m:

[p2980] The moment decreases from C to B because the shear is negative throughout that segment. The restrained A to C length therefore needs the section check at 12.596 kNm; the unrestrained C to B length needs the LTB check at 12.050 kNm.

[p2981] Effective section and shear resistance

[p2982] The stainless material factor [Table 4.2] is:

[p2984] The cold-formed outstand has , so it is Class 4. The web slenderness is , below the manual’s pure-bending Class 1 limit . Reduce only the compressed flange. For uniform outstand compression,  [Table 4.4; equations (4.1b) and (4.2)]:

[p2988] Keep the whole tension flange and web. The effective section area, neutral axis and inertia follow by three-rectangle summation:

[p2992] The shifted neutral axis leaves web compression fraction . Its Class 1 limit becomes , so the web remains fully effective [manual Table 4.2].

[p2993] The three local inertias in this sum are ,  and ; the corresponding areas and centroids are those in the preceding equation. Hence:

[p2996] Using only the web for shear [manual 4.7.5]:

[p2998] Maximum  kN, so there is no high-shear bending reduction. The web also satisfies , so shear buckling is unnecessary [manual 5.4.3, recommended ].

[p2999] Stability of segment C to B

[p3000] Retain the supplied  over 2700 mm even though the physical end at B approaches fixity. Take a uniform moment equal to the largest segment moment, so  conservatively ignores the favourable moment gradient. No stairs load acts on C to B. Assume the load transfer/brackets restrain static channel torsion and make the remaining gravity load non-destabilizing. The eccentric load path relative to a channel shear centre is not specified; this assumption is a condition of the following bending verification.

[p3001] Derived gross properties of the adopted plate section are ,  mm⁴ and horizontal centroid  from the back of the web. Thus:

[p3003] Use centreline web depth  and flange length . Thin-wall torsion and sectorial-coordinate integration give:

[p3007] The last expression follows from  in the web and  in the upper flange, imposing . It is a derived section property, not an assumed catalogue value. The equal-flanged channel has  [manual Appendix B, definitions following equation (B.1)]. With the adopted non-destabilizing load, the load-height term is zero:

[p3010] For cold-formed sections,  and the plateau parameter is 0.4 [manual 5.4.2, equations (5.8)–(5.11)]:

[p3015] Serviceability with secant modulus

[p3016] Use  and the specified more precise  kN/m. The same equilibrium equations give , ,  kNm and  kNm. Retain the ULS effective inertia for a conservative stiffness estimate; local-buckling effectiveness would improve at the lower service stress.

[p3017] Assume equal maximum tensile and compressive flange stress as instructed. With the smaller effective modulus:

[p3019] Use longitudinal  for 1.4401 [manual Appendix C, Table C.1] and equation (C.1):

[p3021] The equal-stress assumption makes the tensile and compressive secant moduli identical. Evaluate the full-span deflection with . In N and mm, Macaulay integration gives:

[p3024] Here ; . Solving  gives maximum downward deflection 6.831 mm at 1863.37 mm from A. The limit is  mm, so utilization is .

[p3025] Conclusion. The fixed channel satisfies cross-section resistance, C to B LTB and the stated deflection limit on the declared geometric and torsional-load-transfer model. LTB governs at 12.050/13.418 = 0.898. The physical stair attachments must provide the stated flange restraint and the assumed static-torsion load path.

[p3026] C108 Non bearing column splice

[p3027] Assessment route and material basis

[p3028] Use the non-preloaded Category A bearing-connection route [BS EN 1993-1-8, 3.4.1 and Table 3.2] and the general non-bearing column-splice procedure in SCI P358, Section 6.6, Checks 1–7, printed pages 184–195. All force crosses the 10 mm gap through plates and bolts. Assess the combined supplied ULS actions first, then the separate minimum moment and shear requirements [BS EN 1993-1-8, 6.2.7.1(13)]. The supplied 460 kN accidental tying tension is recorded; a separate numerical tying check is outside the requested scope.

[p3029] Select  and  for member net-section fracture [UK NA to BS EN 1993-1-1, NA.2.15]. Use joint  for bolts and bearing [UK NA to BS EN 1993-1-8, NA.2.2, Table NA.1]; the block-tearing results below also conservatively use 1.25 for their fracture term. Use  N/mm² [BS EN 1993-1-1, 3.2.6].

[p3030] Use the thickness-dependent S355 product-strength basis [BS EN 1993-1-1, 3.2.1 and UK NA.2.4; BS EN 10025-2, Tables 7–8; SCI P362, 4.1]. The 8 and 12 mm plates and upper column have  N/mm². The 25 mm packs and 17.3 mm lower flanges have  N/mm². Adopt  N/mm² throughout; the lower 10.3 mm web has  N/mm². SCI P363 gives:

[p3031] Geometry and detailing checks

[p3032] Preserve both 690 by 210 by 12 mm flange covers, both 350 by 150 by 8 mm web covers and the 340 by 210 by 25 mm upper flange packs. Bolts are M24 class 8.8 in 26 mm holes, threads in the shear planes;  mm² [BS EN ISO 898-1, M24 tensile-stress-area table],  N/mm² [BS EN 1993-1-8, Table 3.1].

[p3033] The stated dimensions close exactly: flange length  mm; web length  mm. The upper-column longitudinal web end distance is:

[p3035] Retain the explicitly labelled transverse upper-web edge distance  mm. Use 53 mm conservatively for the lower web as well. The nominal upper flange offset is  mm, versus the supplied 25 mm pack. Assume the 0.35 mm fit difference is accommodated in fabrication tolerances; all resistance calculations retain the specified 25 mm pack.

[p3036] P358 Check 1 gives:  mm; cover width  mm; cover thickness  mm; web-cover width  mm. Four M24 web bolts per column side exceed the four-M20 recommendation. A solid pack is one ply, below the four-ply limit;  mm. The column changes by one serial size.

[p3037] BS EN 1993-1-8, Table 3.3: minimum end/edge distance  mm; minimum longitudinal pitch  mm; minimum transverse pitch  mm. The smallest edge is 35 mm, longitudinal pitches are 80 and 110 mm and transverse pitches are 80 and 100 mm, all adequate. For compression, the governing thin web-cover maximum pitch is  mm, exceeding 110 mm. Its edge limit  mm exceeds 35 and 40 mm; the flange-cover limit is 88 mm, exceeding 50 and 55 mm. Assume ordinary internal exposure.

[p3038] The loaded bolt-group length is  mm, so no long-joint reduction applies [3.8]. The upper flange grip is  mm. Packing reduction is necessary as calculated below.

[p3039] Force distribution under the supplied actions

[p3040] Combine the supplied factored permanent and variable compression:

[p3042] Following P358 Checks 2 and 4, distribute axial force by upper-column component area, assign the major-axis moment to a flange couple and assign the shear to the web covers. Use the conservative upper-column overall depth  mm as the couple arm [Check 2]:

[p3047] Equilibrium gives  kN. Both flange covers are in compression. Even using permanent compression alone in the P358 tension expression:

[p3049] Thus ordinary ULS flange tension does not arise. For comparison, the column elastic extreme stresses are  N/mm² above and  N/mm² below.

[p3050] Cover plate compression and web stress

[p3051] For a flange cover, , so the P358 Check 2 shortcut  is unavailable. Use buckling length  mm, half-plate widths and curve c,  [P358 Check 2; BS EN 1993-1-1, 6.3.1.2]. Combining two equal half plates gives the following full-width calculation:

[p3058] The governing flange-cover compression utilization is 0.8570. Its gross yielding resistance is  kN.

[p3059] For each web cover,  kN. As an additional conservative local stability check, apply the same 66 mm buckling length and curve c to an 8 mm plate:  mm²,  mm⁴,  kN, , ,  and  kN. Gross yielding resistance per plate is  kN.

[p3060] Include the shear eccentricity from the column end to the web-bolt group centre,  mm [P358 Checks 4–5]. Per plate:

[p3064] This is an elastic combined-stress verification [BS EN 1993-1-1, 6.2.1(5)];  also remains below unity with the conservative plate-buckling reduction applied to the maximum normal stress.

[p3065] Bolt shear and bearing resistances

[p3066] For threads in the shear plane, Table 3.4 gives . The resistance per single shear plane is:

[p3068] The upper flange bolts pass through 25 mm of packing, greater than  mm. Apply 3.6.1(12), equation (3.3):

[p3071] Hence an eight-bolt upper flange group resists 877.280 kN, and an eight-bolt lower group 1084.416 kN. Each web bolt passes through both web covers and the column web, giving two shear planes and 271.104 kN per bolt. Web bolts have no packs.

[p3072] For bearing, use the conservative end-bolt and edge-bolt coefficients for every bolt [Table 3.4]:

[p3076] Define Y along the column and X transverse to the bolt lines; interchange the directional edge distances and pitches when evaluating X bearing. These values are per bolt and per connected ply:

[p3077] For example, web-cover Y bearing uses  and , giving  kN. Flange-cover Y bearing uses  and , giving 173.538 kN.

[p3078] For X bearing the flange-cover, upper-flange, lower-flange and pack alpha values are respectively 0.705128, 0.678205, 1.000000 and 0.705128, with . Web-cover X alpha is ; column-web X alpha is ; both use . These substitutions reproduce the transverse values needed for the minimum-resistance checks.

[p3079] Under the ordinary ULS flange load, each bolt carries  kN. This is below the packed upper shear resistance 109.660 kN and the least bearing resistance 173.538 kN. Upper group utilization is 0.8520; the lower group also passes.

[p3080] Web bolt group under combined ULS actions

[p3081] For each four-bolt group, use coordinates ,  mm. The web force passes through the group centre, and shear causes an in-plane moment  kNm:

[p3084] At the governing corner, the direct and moment-induced components add:

[p3088] Check orthogonal bearing, as permitted by Table 3.4, note 3. Use the conservative linear sum of component utilizations, so satisfying it also satisfies each individual directional check:

[p3091] The two web covers share the bolt force equally, whereas the central column web carries the full bolt force. The thicker lower web has larger bearing resistance and passes.

[p3092] End tear paths and net sections

[p3093] Check conservative block-tearing paths in the connected plates and upper column using BS EN 1993-1-8, 3.10.2, equations (3.9) and (3.10). For a symmetric two-line group with n rows, longitudinal pitch p and transverse gauge :

[p3096] For a single edge strip, use  and half the two-path shear area. Conservatively use the eccentric-path expression:

[p3098] For example, the flange-cover shear area is  mm². Its edge areas are  mm² and  mm². The other edge area pairs are 566.58 and 2825.8 mm² for the upper flange, 176 and 648 mm² for each web cover, and 376 and 855.4 mm² for the upper web.

[p3099] For flange covers compare 747.456 kN with 1312.774 kN and each equal bolt-line load 373.728 kN with 584.195 kN. For the web assembly, conservatively compare the summed axial-plus-shear force  kN with 541.502 kN in the column web, and half of that force with 428.059 kN in each cover. The governing column-web edge-strip load including the shear moment is  kN. The corresponding per-cover edge load is  kN. These supplementary tear-path checks pass; lower-column components are thicker and have larger end-path resistance.

[p3100] The flange-cover tension resistance is needed for the separate minimum moment check. Use BS EN 1993-1-1, 6.2.3, equations (6.6)–(6.7), with two holes at the critical section:

[p3104] The block paths above have higher resistance, so  kN. The upper column flange net resistance is  kN, also higher. The lower column flange is stronger.

[p3105] Separate minimum resistance requirements

[p3106] The weaker upper section is Class 1: ; the flange ratio  and the web ratio  [BS EN 1993-1-1, Table 5.2]. Its section capacities are:

[p3110] Therefore the minimum splice actions are [BS EN 1993-1-8, 6.2.7.1(13); P358 Checks 6–7]:

[p3114] P358 Check 6 explicitly treats these as stiffness-related minimum checks and recommends that combinations of the minimum forces and moments need not be imposed. Apply each minimum separately, including its own bolt-group eccentricity; the actual combined ULS actions have already been checked above.

[p3115] Major-axis minimum moment. Conservatively retain the 209.6 mm lever arm, below the actual external-cover centre spacing:

[p3117] This is below flange-cover compression resistance 872.150 kN, tension resistance 729.098 kN and packed bolt-group resistance 877.280 kN. The corresponding moment resistance is  kNm.

[p3118] Major-axis minimum shear. The two web covers resist [P358 Check 6(iii)]:

[p3120] For the four-bolt web group,  kNm. The moment increment is  kN; the direct shear per bolt is 16.95125 kN. Thus ,  and  kN. Bearing sums are  for the upper web and  for each cover; both pass.

[p3121] Minor-axis minimum moment. The elastic in-plane bending resistance of both external flange covers is [P358 Check 7(i)]:

[p3123] Each eight-bolt flange group carries  kNm. Its coordinates are  mm and  mm, giving:

[p3127] The bolt resultant is 20.94606 kN, below packed resistance 109.660 kN. Flange-cover bearing gives . Column flanges and packs have higher directional bearing resistances.

[p3128] Minor-axis minimum shear. P358 Check 7(iii) gives:

[p3130] Each flange group carries  kN. The end-to-group-centre lever arm is  mm; therefore  kNm [P358 Check 7(iv)]. Including direct shear and moment:

[p3133] The resultant is 12.93452 kN, below 109.660 kN; the cover bearing sum is . All four separate minimum requirements pass.

[p3134] Assessment result

[p3135] Conclusion. The specified non-bearing splice passes the supplied combined ULS actions and the separate minimum-resistance requirements. Flange-cover compression buckling governs at utilization 0.857, closely followed by packed upper flange-bolt shear at 0.852. The stated 460 kN structural-integrity action is noted; this conclusion covers the requested ULS assessment and does not constitute a separate tying verification.

[p3136] C039 Fixed Category B bolted beam splice

[p3137] Route material data and section model

[p3138] Check the prescribed elastic division of actions; SLS slip; ULS bolt shear and bearing; flange cover plate tension, compression and block tearing; web cover plate combined actions, local stability and block tearing; and the perforated parent beam. The restraint removes the additional strut-action moment specified as absent. No section or fastener is changed.

[p3139] Use BS EN 1993-1-8:2005 with its corrigenda and UK NA, BS EN 1993-1-1:2005+A1:2014 with UK NA, and SCI P398 §3 for the splice verification route. S275 plates and this beam have nominal thicknesses not exceeding 16 mm: fy = 275 MPa, fu = 410 MPa [BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1, NA.2.4]. E = 210000 MPa [BS EN 1993-1-1 §3.2.6]. Use γM0 = γM1 = 1.0, γM2 = 1.10 for member net fracture [UK NA to BS EN 1993-1-1 NA.2.15], γM2 = 1.25 for bolts and bearing, and γM3,ser = 1.10 [UK NA to BS EN 1993-1-8 Table NA.1]. In the reported block-tearing calculations only, retain 1.25 in the tensile term as a deliberate conservative lower bound relative to the UK member/plate fracture value 1.10; it is not presented as the mandatory UK plate factor.

[p3140] SCI P363, Tables B-4/B-5, gives the 457 × 191 × 67 UKB properties: h = 453.4 mm, b = 189.9 mm, tw = 8.5 mm, tf = 12.7 mm, r = 10.2 mm, A = 8550 mm² and Iy = 294.0 × 10^6 mm⁴. Use the original first-generation P363 section table consistently; a later producer table with different root radii is not mixed into these calculations.

[p3141] Let z = h − tf = 440.7 mm. Each rectangular flange has Af = btf = 189.9(12.7) = 2411.73 mm². Assign the root material to the web, so Aw = A − 2Af = 3726.54 mm². This reconciles the distribution exactly to the tabulated gross area rather than discarding the roots. Similarly,

[p3142] If = 2[btf³/12 + Af(z/2)²] = 234.264 × 10^6 mm⁴;

[p3143] Iw = Iy − If = 59.7363 × 10^6 mm⁴.

[p3144] The following action division follows elastic axial and bending compatibility and equilibrium [BS EN 1993-1-8 §§2.4, 6.2.1; prescribed problem model]: Nf = NAf/A; Nw = NAw/A; Mf = MIf/Iy; Mw = MIw/Iy; flange couple force FM = Mf/z.

[p3145] The web carries all VEd = 150 kN and VEd,ser = 100 kN.

[p3146] Bolt layout and elastic web group actions

[p3147] The flange rows lie 60, 140 and 220 mm from the butt on each side: 280 − 60 − 2(80) = 60 mm for the nearest row. Cross-joint row spacing is therefore 120 mm. Flange plate transverse edge distance is (180 − 120)/2 = 30 mm; beam flange edge distance is (189.9 − 120)/2 = 34.95 mm. The web bolt coordinates on each half are x = 70 and 155 mm, y = −120, 0, +120 mm. Its centroid is x̄ = 112.5 mm and, relative to it, x′ = ±42.5 mm. Thus Jg = Σ(x′² + y²) = 6(42.5²) + 4(120²) = 68437.5 mm² [elastic bolt-group equilibrium, BS EN 1993-1-8 §3.12].

[p3148] The adverse half-joint moment about this centroid is Mg = Mw + Vx̄ = 40.637 + 150(0.1125) = 57.512 kNm at ULS and 27.024 + 100(0.1125) = 38.274 kNm at SLS. Retaining the additive sign envelopes the more heavily loaded half. Bolt components are H = Nw/6 − Mg y/Jg and Q = V/6 + Mg x′/Jg. At the critical corner,

[p3149] Hmax = 65.378/6 + 57511.94(120)/68437.5 = 111.739 kN;

[p3150] Qmax = 150/6 + 57511.94(42.5)/68437.5 = 60.715 kN;

[p3151] Rmax = √(111.739² + 60.715²) = 127.169 kN.

[p3152] The corresponding service values are Hmax,ser = 74.374 kN, Qmax,ser = 40.435 kN and Rmax,ser = 84.655 kN. The six ULS resultants are 112.252, 127.169, 15.282, 61.685, 90.583 and 108.521 kN, with ΣRi = 515.492 kN; this sum is used below as a deliberately conservative group-tearing demand envelope. The flange bolts carry 403.925/6 = 67.321 kN at ULS and 268.680/6 = 44.780 kN at SLS.

[p3153] Minimum detailing distances are e ≥ 1.2d0 = 26.4 mm, p1 ≥ 2.2d0 = 48.4 mm and p2 ≥ 2.4d0 = 52.8 mm [BS EN 1993-1-8 Table 3.3]. The supplied minimum e = 30 mm, longitudinal pitch 80 mm and transverse spacing 85 mm all comply. In compression, the governing bolt spacing bound 14t for the 12 mm flange plate is 168 mm; both 80 mm pitch and the 120 mm cross-joint spacing comply [Table 3.3]. The web cover free edges are 50 mm away; these are not treated as beam-web free edges. The parent web is unnotched and continues into both flanges.

[p3154] SLS slip and ULS bolt resistance

[p3155] For M20 class 8.8, As = 245 mm² [SCI P363 bolt tables; BS EN ISO 898-1 tensile stress areas], fub = 800 MPa and αv = 0.6 [BS EN 1993-1-8 Tables 3.1, 3.4]. Normal round holes give ks = 1.0 [Table 3.6]. With μ = 0.5 and no applied bolt tension,

[p3156] Fp,C = 0.7fubAs = 0.7(800)(245) = 137.20 kN;

[p3157] Fs,Rd,ser = ks n μ Fp,C/γM3,ser = 1.0 n(0.5)(137.20)/1.10 = 62.364n kN [§3.9.1, Eqs. (3.6), (3.7); Table 3.7, Class A].

[p3158] Flange, n = 1: 44.780 < 62.364 kN, utilization 0.718. Web, n = 2: 84.655 < 124.727 kN, utilization 0.679. Both pass the stated Category B non-slip requirement. Category B also requires ULS shear and bearing, rather than ULS non-slip verification [§3.4.1 and Table 3.2].

[p3159] Fv,Rd = αv fubAs/γM2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane [Table 3.4]. Flange: 67.321 < 94.080 kN, utilization 0.716. Web: 127.169 < 2(94.080) = 188.160 kN, utilization 0.676. The longitudinal distances between end bolts, 160 mm and 85 mm, are less than 15d = 300 mm, so no long-joint reduction is required [§3.8].

[p3160] Bearing uses Fb,Rd = k1αb fu d t/γM2, αb = min[e1/(3d0), p1/(3d0) − 1/4, fub/fu, 1] and k1 = min[2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5] at governing end/edge bolts [Table 3.4].

[p3161] For the flange cover, αb = min(60/66, 80/66 − 0.25, 800/410, 1) = 0.9091 and k1 = min(2.8 × 30/22 − 1.7, 1.4 × 120/22 − 1.7, 2.5) = 2.1182.

[p3162] For parent-web horizontal bearing, e1 = 70 mm and p1 = 85 mm give αb = 1. For vertical bearing there is no cut free edge at y = ±170 mm; the adjacent pitches and unnotched web-to-flange continuity do not impose the cover plate's 50 mm edge distance. Even conservatively taking the distance to the inside flange surface, 428/2 − 120 = 94 mm, leaves αb = 1 and k1 = 2.5. The adopted oblique-bearing route uses the complete bolt resultant with the smallest bearing resistance obtained from the available end, edge and pitch dimensions, as permitted by SCI P398 §3, Step 2, printed p.55. The alternative directional-component route has its own linear interaction; the resultant route adopted here is used consistently and those two methods are not mixed.

[p3163] Flange plates and flange material

[p3164] Gross yielding: Npl,Rd = A fy/γM0 = 180(12)(275) = 594.000 kN [BS EN 1993-1-1 §6.2.3, Eq. (6.6)]. Net rupture: Nu,Rd = 0.9Anet fu/γM2 = 0.9[(180 − 2×22)12](410)/1.10 = 547.462 kN [§6.2.3, Eq. (6.7); UK member γM2]. Both exceed tension 319.302 kN.

[p3165] For the prescribed flange compression buckling model, Lcr = 0.6(120) = 72 mm; i = t/√12 = 3.464 mm; λ̄ = (72/3.464)√(275/210000)/π = 0.2394. Use curve c, α = 0.49, for the flat plate [BS EN 1993-1-1 §6.3.1, Tables 6.1, 6.2, other sections]. Φ = 0.5[1 + 0.49(0.2394 − 0.2) + 0.2394²] = 0.5383 and χ = 1/[Φ + √(Φ² − λ̄²)] = 0.97995. Therefore Nb,Rd = χAfy/γM1 = 0.97995(2160)(275) = 582.089 kN > 403.925 kN: pass. Local outstands 30/12 = 2.50 and the internal strip 120/12 = 10.0 are below the Class 3 limits 14ε = 12.94 and 42ε = 38.83 respectively, ε = √(235/275) = 0.9244 [Table 5.2].

[p3166] For the concentric two-column flange block, Anv = 2[60 + 2(80) − 2.5(22)]12 = 3960 mm² and Ant = (120 − 22)12 = 1176 mm². Veff,1,Rd = fuAnt/γM2 + fyAnv/(√3γM0) = 410(1176)/1.25 + 275(3960)/√3 = 1014.462 kN > 403.925 kN [BS EN 1993-1-8 §3.10.2, Eq. (3.9)]. The analogous parent-flange block has Anv = 4191 mm², Ant = 1244.6 mm² and resistance 1073.639 kN; pass. Parent flange net tensile resistance = 0.9(189.9 − 44)(12.7)(410)/1.10 = 621.6 kN > 319.302 kN [BS EN 1993-1-1 Eq. (6.7)].

[p3167] Web plates local stability and parent beam

[p3168] For both web plates together: Ap = 2(340)(10) = 6800 mm² and Ip = 2(10)(340³)/12 = 65.5067 × 10^6 mm⁴. At the butt, σmax = Nw/Ap + Mw(170)/Ip = 65.378×10³/6800 + 40.637×10^6(170)/(65.5067×10^6) = 115.074 MPa; τ = 150000/6800 = 22.059 MPa. Elastic combined stress √(σ² + 3τ²) = 121.251 MPa < 275 MPa [BS EN 1993-1-1 §6.2.1(5), Eq. (6.1)]: pass.

[p3169] SCI P398 §3, Step 5, printed p.58 gives the gross shear resistance of both web covers as Vg,Rd = 2fyht/(1.27√3γM0) = 2(275)(340)(10)/(1.27√3) = 850.114 kN. The net shear resistance is Vnet,Rd = 2(h − 3d0)t fu/(√3γM2) = 2(340 − 66)(10)(410)/(√3×1.10) = 1179.264 kN. Both exceed 150 kN. Since 150 < 0.5min(850.114,1179.264) = 425.057 kN, no high-shear reduction of bending resistance is required [BS EN 1993-1-1 §6.2.8; SCI P398 Step 5].

[p3170] A conservative perforated-section envelope uses the full web actions, all three holes in each cover, and the largest moment Mw + V(0.155) = 63.887 kNm, without deducting any intervening bolt transfer. An = 2(340 − 3×22)10 = 5480 mm²; In = Ip − 2(10)[3(22³/12) + 2(22)(120²)] = 52.7814 × 10^6 mm⁴. Hence σmax,n = 65.378×10³/5480 + 63.887×10^6(170)/(52.7814×10^6) = 217.699 MPa; τn = 150000/5480 = 27.372 MPa; σeq,n = 222.802 MPa < 275 MPa: pass [same elastic criterion]. The tensile net normal-stress limit 0.9fu/γM2 = 335.455 MPa is also greater than 217.699 MPa [§6.2.3].

[p3171] The web plate outstand ratio 50/10 = 5 and internal ratio 240/10 = 24 comply with the Class 3 limits 14ε = 12.94 and 42ε = 38.83 [BS EN 1993-1-1 Table 5.2]. Its depth/thickness 340/10 = 34 is below 72ε/η = 66.56 with UK η = 1.0; shear buckling is not governing [BS EN 1993-1-5 §5.1(2); UK NA]. Between the nearest cross-joint web bolt lines, p1 = 140 mm. Taking Lcr = 0.6p1 = 84 mm for the restrained splice strip gives λ̄ = (84/(10/√12))√(275/210000)/π = 0.3352, χc ≈ 0.931 and χfy ≈ 256 MPa, exceeding the conservative 217.699 MPa compressive stress [BS EN 1993-1-8 Table 3.3, Note 2; BS EN 1993-1-1 §6.3.1].

[p3172] Use the eccentric block-tearing equation Veff,2,Rd = 0.5fuAnt/γM2 + fyAnv/(√3γM0) [BS EN 1993-1-8 §3.10.2, Eq. (3.10)]. For both web covers, a horizontal full-group block has Anv = 2[50 + 85 − 1.5(22)](20) = 4080 mm² and Ant = (240 − 2×22)(20) = 3920 mm²: resistance = 1290.667 kN. A vertical block has Anv = 2[50 + 2(120) − 2.5(22)](20) = 9400 mm² and Ant = (85 − 22)(20) = 1260 mm²: resistance = 1699.090 kN. The parent-web horizontal block has Anv = 2[70 + 85 − 1.5(22)]8.5 = 2074 mm² and Ant = (240 − 2×22)8.5 = 1666 mm²: resistance = 602.516 kN. Each exceeds the deliberately conservative ΣRi = 515.492 kN envelope; pass. Local single-bolt edge tearing is included in the bearing checks above.

[p3173] As an additional conservative parent-beam check, place both flange holes and all three web holes in one section even though the actual longitudinal coordinates differ, and use M = 200 + 150(0.220) = 233 kNm. An = 8550 − 4(22)(12.7) − 3(22)(8.5) = 6871.4 mm². In = 294×10^6 − 4(22)[12.7³/12 + 12.7(220.35²)] − 8.5[3(22³/12) + 2(22)(120²)] = 234.313×10^6 mm⁴. σmax = 150000/6871.4 + 233×10^6(226.7)/(234.313×10^6) = 247.260 MPa. The conservative normal stress is below fy = 275 MPa. Parent-beam gross shear area Av = 8550 − 2(189.9)(12.7) + (8.5 + 2×10.2)(12.7) = 4093.57 mm² gives Vpl,Rd = 4093.57(275)/√3 = 649.942 kN. Thus 150 < 0.5Vpl,Rd = 324.971 kN and no high-shear bending reduction is needed [BS EN 1993-1-1 §§6.2.6, 6.2.8]. The perforated clear-web net shear resistance is also (428 − 66)(8.5)(410)/(√3×1.10) = 662.153 kN > 150 kN [SCI P398 Step 5]. These local section checks pass; member lateral stability is outside the splice assessment.

[p3174] Conclusion: the fixed splice passes the stated Category B SLS requirement and the developed ULS bolt, bearing, flange plate, web plate and perforated-parent checks. The highest direct bolt/slip utilization is 0.718. The conservative coincident-hole parent-section normal-stress envelope gives 247.260/275 = 0.899; it also passes.

[p3175] C041 Welded beam to column local components and fixed stiffeners

[p3176] Route forces and properties

[p3177] Check the unstiffened supporting column flange, transverse web tension and compression including panel-shear interaction, web panel shear, and the fixed tension and compression stiffener plates. These are local component checks. Beam member resistance, the complete beam-to-column weld design, and unspecified stiffener welds are not claimed verified.

[p3178] Use the same first-generation British Eurocodes, UK factors and S275 strengths as C039: E = 210000 MPa, fy = 275 MPa, fu = 410 MPa, γM0 = γM1 = 1.0 [BS EN 1993-1-1 §3.2.6; UK NA NA.2.4, NA.2.15; BS EN 10025-2 Table 7]. SCI P363 Tables B-4/B-5 give beam h = 306.6, b = 165.7, tw = 6.7, tf = 11.8 mm; column h = 528.3, b = 208.8, tw = 9.6, tf = 13.2, r = 12.7 mm and A = 10500 mm².

[p3179] Adopt the conventional conservative local flange-force model: z = hb − tfb = 306.6 − 11.8 = 294.8 mm; Ft,Ed = Fc,Ed = MEd/z = 170×10³/294.8 = 576.662 kN [BS EN 1993-1-8 §§6.2.1, 6.2.7.1; equilibrium]. The full vertical shear 57 kN is a separate beam-web attachment action [§6.2.2(1)]. No column shear or longitudinal compression was supplied for an offsetting reduction. Use the single-sided transformation β = 1 [Table 5.4].

[p3180] The column shear area is Avc = A − 2btf + (tw + 2r)tf = 10500 − 2(208.8)(13.2) + (9.6 + 25.4)(13.2) = 5449.68 mm² [BS EN 1993-1-1 §6.2.6(3)(a)].

[p3181] Unstiffened components

[p3182] For the supporting column flange, k = min[(tfc/tfb)(fy,fc/fy,fb),1] = min[(13.2/11.8)(275/275),1] = 1.0 and beff = twc + 2rc + 7ktfc = 9.6 + 25.4 + 7(13.2) = 127.4 mm [BS EN 1993-1-8 §4.10, Eqs. (4.6a)–(4.6c)]. The required ductility condition is beff ≥ (fy,fb/fu,fb)bb = (275/410)(165.7) = 111.140 mm; 127.4 ≥ 111.140 mm, so it is met [Eq. (4.7)]. Column flange bending resistance is Ffc,Rd = beff tfb fy,fb/γM0 = 127.4(11.8)(275)/1.0 = 413.413 kN < 576.662 kN: unstiffened flange fails [§6.2.6.4.3, Eq. (6.20)].

[p3183] The prescribed 10 mm beam-flange fillet leg gives ab = 10/√2 = 7.071 mm effective throat for load dispersion. The effective column-web width is beff,t,wc = tfb + 2√2ab + 5(tfc + rc) = 11.8 + 20 + 5(13.2 + 12.7) = 161.3 mm for transverse tension, and the same width applies to compression [§§6.2.6.3(2), 6.2.6.2(1), Eqs. (6.16), (6.10)].

[p3184] With β = 1, ω = ω1 = [1 + 1.3(beff twc/Avc)²]^−1/2 = [1 + 1.3(161.3×9.6/5449.68)²]^−1/2 = 0.951321 [Table 6.3]. Then Ft,wc,Rd = ωbeff twc fy,wc/γM0 = 0.951321(161.3)(9.6)(275) = 405.103 kN < 576.662 kN: unstiffened web tension fails [Eq. (6.15)].

[p3185] For compression, dwc = hc − 2(tfc + rc) = 528.3 − 2(13.2 + 12.7) = 476.5 mm. λ̄p = 0.932√[beff dwc fy,wc/(E twc²)] = 0.932√[161.3×476.5×275/(210000×9.6²)] = 0.973980. Since λ̄p > 0.72, ρ = (λ̄p − 0.2)/λ̄p² = 0.815886 [§6.2.6.2, Eqs. (6.13a)–(6.13c)]. The supplied absence of separately applied column longitudinal stress gives kwc = 1.0 [§6.2.6.2(2), Eq. (6.14)]. Thus Fc,wc,Rd = min[ωkwc beff twc fy/γM0, ωkwcρbeff twc fy/γM1] = min(405.103,330.518) = 330.518 kN < 576.662 kN: unstiffened web compression fails [Eq. (6.9)].

[p3186] Web-panel applicability: dwc/twc = 476.5/9.6 = 49.635 < 69ε = 69√(235/275) = 63.785 [§6.2.6.1(1)]. Vwp,Rd = 0.9fy,wcAvc/(√3γM0) = 0.9(275)(5449.68)/√3 = 778.728 kN. The single-sided local flange force gives Vwp,Ed = βFt,Ed = 576.662 kN; 576.662 < 778.728 kN: panel shear passes, utilization 0.740 [§5.3, Table 5.4; Eq. (6.7)]. No stiffener enhancement of panel shear is needed or credited.

[p3187] Fixed partial depth tension stiffeners

[p3188] The two 90 × 15 mm stiffeners are symmetric about the web. Check their whole-force capacity, conservatively assigning no resistance to the original column web. The gross width recommendation bsg ≥ 0.75(bc − twc)/2 = 0.75(208.8 − 9.6)/2 = 74.7 mm is met by 90 mm [SCI P398 §2.5, Step 6A, p.29]. Each 15 mm chamfer leaves bsn = 90 − 15 = 75 mm. Pair net area Asn = 2(75)(15) = 2250 mm² and Nt,Rd = Asn fy/γM0 = 2250(275) = 618.750 kN > 576.662 kN, utilization 0.932 [SCI P398 Step 6A; BS EN 1993-1-1 §6.2.3].

[p3189] For length Ls = 225 mm, stiffener shear resistance Vst,Rd = 2(0.9Ls ts)fy/(√3γM0) = 2(0.9)(225)(15)(275)/√3 = 964.536 kN > 576.662 kN [SCI P398 Step 6A p.30; BS EN 1993-1-1 §6.2.6]. Also Ls = 225 > 1.9bsn = 142.5 mm, so the short-stiffener rotation provision is not triggered [SCI P398 Step 6A, pp.30–31].

[p3190] Conservatively using a 0.9 rectangular shear-area factor for the two local column-web shear planes, Vweb,local,Rd = 2(0.9Ls twc)fy/(√3γM0) = 2(0.9)(225)(9.6)(275)/√3 = 617.303 kN > 576.662 kN, utilization 0.934 [SCI P398 Step 6A, p.30; BS EN 1993-1-1 §6.2.6]. The direct SCI web-plane limit without 0.9 is higher. Hence the fixed 225 mm length is adequate. SCI P398 Step 6A explicitly does not require the end-of-partial-stiffener transverse web tension check for this single-sided configuration.

[p3191] Fixed full depth compression stiffeners

[p3192] Use the required clear-flange buckling length Lcr = hc − 2tfc = 501.9 mm. The 80 mm gross outstand satisfies bsg/ts = 80/10 = 8.0 < 14ε = 12.942, ε = 0.924416 [SCI P398 Step 6B, p.32; BS EN 1993-1-1 Table 5.2].

[p3193] At the column flange, deduct each 15 mm chamfer and use the effective web width from load dispersion. Acontact = 2(80 − 15)(10) + 161.3(9.6) = 2848.48 mm². Nc,Rd = Acontact fy/γM0 = 2848.48(275) = 783.332 kN > 576.662 kN, utilization 0.736 [SCI P398 Step 6B, cross-sectional resistance].

[p3194] For buckling, the cruciform effective area is As,eff = [30εtwc + ts]twc + 2bsgts = [30(0.924416)(9.6) + 10](9.6) + 2(80)(10) = 4251.826 mm². Is = (2bsg + twc)³ts/12 = (169.6³)(10)/12 = 4.06533×10^6 mm⁴ and is = √(Is/As,eff) = 30.9215 mm [SCI P398 Step 6B]. λ1 = π√(E/fy) = 86.814; λ̄ = Lcr/(isλ1) = 501.9/(30.9215×86.814) = 0.18697 < 0.2. Therefore χ = 1.0 and Nb,Rd = As,eff fy/γM1 = 4251.826(275) = 1169.252 kN > 576.662 kN [BS EN 1993-1-1 §6.3.1.2(4); SCI P398 Step 6B]. The contact section, rather than flexural buckling, governs this stiffener pair.

[p3195] Conclusion: the unstiffened column flange and transverse web tension/compression components are inadequate, while panel shear is adequate. The prescribed tension and compression stiffener plates pass the developed plate checks. The tension-stiffener local web shear check is closest, 576.662/617.303 = 0.934. Their connection weld dimensions and bearing-fit specification are not supplied: the stiffener plates can be accepted as components, but complete stiffener attachment resistance is unresolved. Each tension stiffener attachment must transfer at least 576.662/2 = 288.331 kN; the compression pair must transfer 576.662 kN, by a verified bearing fit or designed welds [SCI P398 Steps 6A, 6B]. The 10 mm beam-flange weld input is used only for the requested effective-width calculations.

[p3196] C110 Tension rod weld alternatives

[p3197] Basis and calculation sequence

[p3198] Use SS EN 1993-1-1, 6.2.3, for the unperforated rod and SS EN 1993-1-8, 4.3.6, 4.5 and 4.9, for the assigned weld throats and elastic force distribution. Check the rod at the applied 200 kN and each weld arrangement at the explicitly amplified 400 kN. The amplification is a task requirement, not an additional Eurocode load factor. The specified rod yield strength 275 N/mm² overrides a thickness-dependent alternative. For matching S275 welds use fu = 410 N/mm² (EN 10025-2:2004, Table 7), βw = 0.85 (SS EN 1993-1-8, Table 4.1) and γM2 = 1.25 (Singapore NA to Part 1-8, 2.2(2), Table NA.1).

[p3199] The directional weld limits are sqrt[σ⊥² + 3(τ⊥² + τ∥²)] ≤ fu/(βw γM2) = 410/(0.85 × 1.25) = 385.88 N/mm² and σ⊥ ≤ 0.9fu/γM2 = 295.20 N/mm² (SS EN 1993-1-8, 4.5.3.2(6), Eq. 4.1). The longitudinal shear limit is fw,d = fu/(sqrt(3) βw γM2) = 222.79 N/mm² (4.5.3.3, Eq. 4.4).

[p3200] Rod gross section

[p3201] Ag = πd²/4 = π × 50²/4 = 1963.50 mm². Npl,Rd = Ag fy/γM0 = 1963.50 × 275/1.0 = 539.96 kN > 200 kN; utilization 0.370. Gross yielding passes (SS EN 1993-1-1, 6.2.3(2), Eq. 6.6; Singapore NA to 6.1(1), γM0 = 1.0). The slot reduces the Option 2 end section, but a slot depth/termination geometry is not supplied; the requested rod check is explicitly the gross section, so a net slotted-end resistance is not asserted.

[p3202] Option 1 Eccentric flare groove welds

[p3203] R = 50/2 = 25 mm. Credit exactly a = 3R/8 = 9.375 mm and L = 150 mm for each of two runs, as assigned. The 3R/4 annotation is not substituted for this throat. SS EN 1993-1-8, 4.3.6 and Fig. 4.2, address flare grooves; the credited minimum and GMAW procedure qualification boundary are fixed inputs here.

[p3204] Aw = 2aL = 2 × 9.375 × 150 = 2812.5 mm². With e = R = 25 mm, Mw,Ed = 400 × 0.025 = 10.000 kN m. Elastic line-group analysis gives Iw = 2aL³/12 = 5.27344 × 10⁶ mm⁴ and maximum transverse stress q⊥ = Mw,Ed(L/2)/Iw = 10 × 10⁶ × 75/(5.27344 × 10⁶) = 142.22 N/mm². Direct longitudinal shear τ∥ = Fw,Ed/Aw = 400000/2812.5 = 142.22 N/mm² (4.9(1); eccentricity retained under 4.12).

[p3205] Resolve the transverse resultant at the assigned 45° to the throat: σ⊥ = q⊥ sin45° = 100.57 N/mm² and τ⊥ = q⊥ cos45° = 100.57 N/mm². Thus σeq = sqrt[100.57² + 3(100.57² + 142.22²)] = 318.02 N/mm² < 385.88 N/mm²; σ⊥ = 100.57 < 295.20 N/mm². Both Eq. 4.1 conditions pass. Governing utilization is 0.824; proportional amplified-force resistance is 400/0.824 = 485.36 kN.

[p3206] Option 2 Four symmetric fillet welds

[p3207] Symmetry removes the assigned global eccentricity. Aw = 4aL = 4 × 5 × 100 = 2000 mm². The rod force acts along the four longitudinal weld runs, so τ∥ = 400000/2000 = 200.00 N/mm², with σ⊥ = τ⊥ = 0. Therefore σeq = sqrt(3) × 200 = 346.41 N/mm² < 385.88 N/mm², or equivalently Fw,Rd = 4 × 5 × 100 × 222.79 = 445.58 kN > 400 kN (4.5.3.2, Eq. 4.1). Utilization 0.898; passes.

[p3208] For the fillet runs, a = 5 ≥ 3 mm and L = 100 ≥ max(30, 6a) = 30 mm (4.5.1(2), 4.5.2(2)). The flare runs also exceed max(30, 6a) = 56.25 mm. All run lengths are already effective lengths; no further end deduction is applied (4.5.1(1)). L/a is below 150 in both options, so the long lap-joint reduction in 4.11(3) is inactive.

[p3209] Conclusion

[p3210] The rod gross section and both specified weld arrangements satisfy their assigned checks. Option 1 passes with eccentricity included; Option 2 has the higher weld utilization. Plate resistance, the local slotted rod end and welding procedure qualification are not established by these checks.

[p3211] C111 Turnbuckle connecting plate bolt and support welds

[p3212] Basis and calculation sequence

[p3213] Check connecting plate gross and net tension, single-bolt detailing, bolt shear and plate bearing, then resolve the upper and lower oblique fillet welds and allocate the 80 kN in proportion to their transverse resistances. Use SS EN 1993-1-1, 6.2.3, and SS EN 1993-1-8, Tables 3.3 and 3.4 and 4.5.3.2. Take S275 fy = 275 and fu = 410 N/mm² at 15 mm thickness (EN 10025-2:2004, Table 7); γM0 = 1.0 and member-rupture γM2 = 1.10 (Singapore NA to Part 1-1, 6.1(1)); connection γM2 = 1.25 (Singapore NA to Part 1-8, 2.2(2), Table NA.1). These differently defined γM2 values are kept distinct.

[p3214] Connecting plate and bolt

[p3215] Ag = bt = 120 × 15 = 1800 mm². Npl,Rd = Ag fy/γM0 = 1800 × 275/1.0 = 495.00 kN > 80 kN (Part 1-1, 6.2.3, Eq. 6.6). Anet = (b − d0)t = (120 − 26) × 15 = 1410 mm². Nu,Rd = 0.9Anet fu/γM2 = 0.9 × 1410 × 410/1.10 = 472.99 kN > 80 kN (Eq. 6.7). Plate gross and net tension pass.

[p3216] The central hole gives e2 = 120/2 = 60 mm and e1 = 60 mm. Both exceed 1.2d0 = 1.2 × 26 = 31.2 mm (Part 1-8, Table 3.3). No bolt pitch exists for a single bolt. The M24 coarse-thread tensile stress area is As = 353 mm² (ISO 898-1:2013, Table 4); class 8.8 has fub = 800 N/mm² (Part 1-8, Table 3.1). For one threaded shear plane, Fv,Rd = 0.6fub As/γM2 = 0.6 × 800 × 353/1.25 = 135.55 kN > 80 kN; utilization 0.590, passes (Table 3.4).

[p3217] For bearing, αb = min[e1/(3d0), fub/fu, 1] = min[60/(3 × 26), 800/410, 1] = 0.7692. k1 = min[2.8e2/d0 − 1.7, 2.5] = min[2.8 × 60/26 − 1.7, 2.5] = 2.5. Fb,Rd = k1 αb fu dt/γM2 = 2.5 × 0.7692 × 410 × 24 × 15/1.25 = 227.08 kN (Table 3.4). If the single-shear attachment is a single-lap joint, the additional one-row cap is Fb,Rd ≤ 1.5fu dt/γM2 = 1.5 × 410 × 24 × 15/1.25 = 177.12 kN, still > 80 kN (3.6.1(10), Eq. 3.2). Bearing passes even with this cap. Hardened washers are required by 3.6.1(11); their presence is a detailing requirement, not a supplied fact.

[p3218] As a supplementary lower-bound end tear-out screen, use two shear paths from the single hole to the loaded end: Anv = 2(e1 − d0/2)t = 2(60 − 13) × 15 = 1410 mm² and conservatively credit Ant = 0. Veff,Rd ≥ fy Anv/(sqrt(3) γM0) = 275 × 1410/(sqrt(3) × 1.0) = 223.87 kN > 80 kN (3.10.2, Eqs. 3.9–3.10). Thus the omitted positive tension ligament cannot make this screen govern.

[p3219] Oblique support attachment welds

[p3220] Both fusion-face angles, 60° and 120°, are within the permitted fillet-weld range (Part 1-8, 4.3.2.1(1)). For equal legs s and fusion angle φ, the inscribed-triangle throat is a = s cos(φ/2), from 4.5.2(1) and elementary geometry. Thus aupper = 10 cos30° = 8.660 mm and alower = 10 cos60° = 5.000 mm. Do not use 7.0 mm for both welds.

[p3221] For transverse resultant stress q at angle θ to the throat plane, σ⊥ = q sinθ, τ⊥ = q cosθ and τ∥ = 0. Eq. 4.1 gives qRd = min{[fu/(βw γM2)]/sqrt(sin²θ + 3cos²θ), [0.9fu/γM2]/sinθ}. Here βw = 0.85, fu/(βw γM2) = 385.88 and 0.9fu/γM2 = 295.20 N/mm² (Table 4.1 and 4.5.3.2).

[p3222] Upper: θ = 30°, qRd = min[385.88/sqrt(2.5), 295.20/0.5] = 244.05 N/mm². Fupper,Rd = qRd aL = 244.05 × 8.660 × 120 = 253.63 kN.

[p3223] Lower: θ = 60°, qRd = min[385.88/sqrt(1.5), 295.20/0.8660] = 315.07 N/mm². Flower,Rd = 315.07 × 5.000 × 120 = 189.04 kN. Combined transverse resistance is 442.67 kN > 80 kN.

[p3224] Under the prescribed resistance-proportional sharing, Fupper,Ed = 80 × 253.63/442.67 = 45.84 kN and Flower,Ed = 34.16 kN. Upper stresses are q = 44.11, σ⊥ = 22.05 and τ⊥ = 38.20 N/mm²; lower stresses are q = 56.94, σ⊥ = 49.31 and τ⊥ = 28.47 N/mm². Each has σeq = 69.74 < 385.88 N/mm²; both normal-stress limits also pass. Utilization is 80/442.67 = 0.181.

[p3225] Both throats exceed 3 mm, both effective lengths 120 mm exceed max(30, 6a) = 51.96 mm or 30 mm, and 120/a < 150, satisfying 4.5.1, 4.5.2 and the relevant 4.11 length threshold.

[p3226] Conclusion

[p3227] The defined connecting plate, one effective bolt shear plane, connecting-plate bearing and both support attachment weld segments pass at 80 kN. The proprietary turnbuckle, threaded rod, any unspecified mating lug bearing geometry and overall supporting member are outside the established resistance. The labelled 400 mm and 150 mm dimensions are not substituted for an unprovided weld eccentricity.

[p3228] C112 Local stiffener effect on an extended fin plate

[p3229] Basis and calculation sequence

[p3230] Check the compressed outstands, derive the exact non-overlapping L-section properties, evaluate elastic first yield at the prescribed 50 mm arm, then check the specified welds. Ideal plastic resistance is supplementary. Use SS EN 1993-1-1, 5.5 and Table 5.2, for classification, and 6.2.1 and 6.2.5 for elastic section resistance; use SS EN 1993-1-8, 4.5 and 4.9, for welds. S275 plates at 10/12 mm have fy = 275 and fu = 410 N/mm² (EN 10025-2:2004, Table 7); γM0 = 1.0 and connection γM2 = 1.25 under the respective Singapore NAs.

[p3231] Plate classification

[p3232] ε = sqrt(235/fy) = sqrt(235/275) = 0.9244. For a uniformly compressed outstand, Class 1/2/3 limits are 9ε = 8.3197, 10ε = 9.2442 and 14ε = 12.9419 (Part 1-1, Table 5.2, sheet 2). The clear fin outstand has c/t = 72.4/10 = 7.24 < 8.3197, Class 1. The added stiffener has c/t = 100/12 = 8.3333, just above the Class 1 limit and below the Class 2 limit: Class 2. The nominal assembled L is therefore no better than Class 2 for these compressed outstands. This does not replace the explicitly required elastic first-yield criterion.

[p3233] Geometry and elastic nominal moment

[p3234] Take x horizontal from the outside face of the fin and y vertical from the bottom of the fin leg. The fin rectangle is 10 × (72.4 + 12) = 10 × 84.4 mm, with centroid (5, 42.2) mm. The stiffener projects 100 mm from the adjoining fin face, so its rectangle occupies x = 10 to 110 mm and y = 72.4 to 84.4 mm; its centroid is (60, 78.4) mm. The rectangles meet at their faces without overlap. This keeps both the 100 mm projection and 72.4 mm clear leg.

[p3235] Using A = ΣAi and centroid and parallel-axis identities, A = 844 + 1200 = 2044 mm², x̄ = (844 × 5 + 1200 × 60)/2044 = 37.2896 mm, and ȳ = (844 × 42.2 + 1200 × 78.4)/2044 = 63.4524 mm. Ix = Σ[bi hi³/12 + Ai(yi − ȳ)²] = 1.164731 × 10⁶ mm⁴; Iy = Σ[hi bi³/12 + Ai(xi − x̄)²] = 2.505918 × 10⁶ mm⁴; Ixy = Σ[Ai(xi − x̄)(yi − ȳ)] = 0.986539 × 10⁶ mm⁴. These are derived geometric properties, not tabulated section values.

[p3236] Before stiffening, the stated nominal moment is 100 × 0.1374 = 13.74 kN m. For the fixed revised model, Mx,Ed = Ve = 100 × 0.050 = 5.000 kN m. No lateral-curvature restraint or balancing My is specified. Accordingly use elastic unsymmetric bending of the L for pure Mx, rather than assuming x is a principal axis (elastic stress analysis under 6.2.1):

[p3237] σ(x,y) = Mx [Iy(y − ȳ) − Ixy(x − x̄)]/(Ix Iy − Ixy²).

[p3238] At the six polygon vertices (0,0), (10,0), (10,72.4), (110,72.4), (110,84.4), (0,84.4), the stress coefficients σ/Mx are respectively −62.823, −67.894, +25.364, −25.346, −9.889 and +45.892 × 10⁻⁶ mm⁻³. Thus Wel,pure Mx = 1/(67.894 × 10⁻⁶) = 14728.94 mm³. Mel,Rd = fy Wel/γM0 = 275 × 14728.94/1.0 = 4.050 kN m < 5.000 kN m. Equivalently σmax = 5 × 10⁶/14728.94 = 339.47 N/mm² > 275 N/mm². The required first-yield criterion fails, utilization 1.234 (6.2.1(5) and elastic resistance principle in 6.2.5(2)). This moment-only failure is sufficient; adding shear cannot restore first-yield compliance.

[p3239] If an additional restraint enforcing plane bending were established, the alternative constrained value would be Wel,x = Ix/max(ȳ, 84.4 − ȳ) = 18355.97 mm³ and Mel,Rd = 5.048 kN m. That is conditional on a restraint absent from the given model and is not adopted as an unconditional pass.

[p3240] Supplementary ideal plastic resistance

[p3241] For pure Mx with zero axial force and zero My, a horizontal plastic neutral axis would introduce an unwanted My in this unsymmetric section. Instead solve ΣA+ = ΣA− and Σ(Ax)+ = Σ(Ax)− by clipping the two rectangles about a straight neutral axis. The resulting axis is y = 0.209788x + 62.142830 mm; each sign has area 1022 mm² and equal first moment about y. Direct integration gives Wpl,pure Mx = ∫A |y − yPNA(x)| dA = 29969.04 mm³ and Mpl,ideal = fy Wpl/γM0 = 275 × 29969.04/1.0 = 8.241 kN m. This is a supplementary ideal plastic section result under the plastic-resistance principle in 6.2.5; it is not substituted for first yield or treated as a member buckling resistance.

[p3242] Specified welds

[p3243] For matching S275 use βw = 0.85 and γM2 = 1.25, so fw,d = 410/(sqrt(3) × 0.85 × 1.25) = 222.79 N/mm² (Part 1-8, Table 4.1, 4.5.3.3, Eq. 4.4). Use the orientation-independent simplified method as a conservative route.

[p3244] Stiffener to fin plate: credit one 290 mm effective run, a = 5.6 mm. Aw = 290 × 5.6 = 1624 mm²; qEd = 100000/1624 = 61.58 N/mm² < 222.79; Fw,Rd = 1624 × 222.79 = 361.82 kN > 100 kN. Passes.

[p3245] Primary attachment: the assigned nominal arm is the 100 mm stiffener projection, so Mw,Ed = 100 × 0.100 = 10.00 kN m. The two equal effective 100 mm runs separated by 446 mm carry direct shear 100/2 = 50 kN each and opposite couple force H = Mw,Ed/0.446 = 22.42 kN (the prescribed force-couple equilibrium model under 4.9(1)). Resultant per run = sqrt(50² + 22.42²) = 54.80 kN. Stress = 54800/(100 × 5.6) = 97.85 N/mm² < 222.79; utilization 0.439. Passes. The inaccessible internal weld is not counted.

[p3246] All a = 5.6 mm ≥ 3 mm, and the shortest 100 mm effective run exceeds max(30, 6a) = 33.6 mm (4.5.1, 4.5.2). The 290/5.6 and 100/5.6 ratios are below 150, so no long lap-joint reduction is triggered (4.11).

[p3247] Conclusion

[p3248] The local welds pass and the plate outstands are no worse than Class 2. The fixed revised detail does not satisfy the specified first-yield moment criterion under pure moment in an unrestrained elastic L section. A plane-bending pass requires an additional restraint assumption; the supplementary plastic resistance cannot justify the required elastic check. The bolt group and overall beam resistance remain outside scope.

[p3249] C114 Hybrid beam splice developed bolted components

[p3250] Route and interpretation. Establish the elastic web/flange moment shares; evaluate the eccentric web bolt group and concentric flange bolts; verify Category C slip, bearing, net tension and the local web splice sections. The upper-flange weld and complete joint resistance classification remain outside the stated numerical scope. The hybrid-sharing condition requires ULS slip resistance and final tightening after welding SS EN 1993-1-8, 3.9.3; 3.12(2), [standard text].

[p3251] Use S355 fy = 355 N/mm² for the specified thicknesses up to 16 mm, fu = 470 N/mm²; γM0 = 1.00, γM2,joint = 1.25, γM3 = 1.25 and γM2,member = 1.10, as distinguished in the report's Singapore design basis. Bolt fub = 800 N/mm² and M20 tensile stress area As = 245 mm² SS EN 1993-1-8, Table 3.1 and Table 3.4; [SCI P362, material and bolt provisions].

[p3252] The consistent older UK section table gives h = 533.1, b = 209.3, tw = 10.1, tf = 15.6 and r = 12.7 mm, Iy = 55 200 cm⁴ = 552.0 × 10⁶ mm⁴ BCSA/SCI, universal-beam dimension and property tables, [table source]. Different production tables have slightly different radii; they must not be mixed within this calculation.

[p3253] 1. Elastic action distribution. Use the rectangular web between flange inner faces and assign the residual tabulated inertia, including root effects, to the flange system. This is the stated elastic load-sharing idealisation, using σ = My/I and equilibrium [SS EN 1993-1-1, 5.4.2 and 6.2.1].

[p3254] hw = h − 2tf = 533.1 − 31.2 = 501.9 mm.

[p3255] Iw = tw hw³/12 = 10.1(501.9)³/12 = 106.412 × 10⁶ mm⁴.

[p3256] Mw = MEd Iw/Iy = 100(106.412/552.0) = 19.278 kN m.

[p3257] Mf = 100 − 19.278 = 80.722 kN m; flange-centre separation z = h − tf = 517.5 mm.

[p3258] Ff = Mf/z = 80.722 × 10³/517.5 = 155.985 kN, tension in the lower flange and compression in the upper flange. The web carries VEd = 100 kN.

[p3259] 2. Web bolt actions. Relative coordinates are x = ±40 mm and y = −160, −80, 0, 80, 160 mm. Therefore Jb = Σ(x² + y²) = 144 000 mm². The marked 110 mm across-joint spacing gives a bolt-group centroid 110/2 + 80/2 = 95 mm from the splice centreline. The separately specified 50 mm beam end distance is retained for bearing. These two distances permit a 10 mm butt gap; it is not necessary to alter either input. Applying the supplied moment at the splice centre gives the conservative group moment

[p3260] Mg = Mw + Ve = 19.278 + 100(0.095) = 28.778 kN m.

[p3261] If the 100 kN m action were instead defined at the physical beam end, e = 50 + 40 = 90 mm and Mg = 28.278 kN m; all following verdicts are unchanged. The 95 mm datum is used consistently below. Elastic bolt action is qi,x = −Mg yi/Jb and qi,y = V/10 + Mg xi/Jb [SS EN 1993-1-8, 3.12(1)–(2)]. At the governing corner:

[p3262] 3. Slip and bolt shear. The supplied one interface per bolt is used, n = 1; it is not doubled. Normal holes give ks = 1.0, Class A gives μ = 0.50, and Fp,C = 0.7fub As = 0.7(800)(245) = 137.20 kN [SS EN 1993-1-8, 3.9.1, equations (3.6a), (3.7), Tables 3.6–3.7].

[p3263] Fs,Rd = ks n μ Fp,C/γM3 = 1(1)(0.5)(137.20)/1.25 = 54.88 kN/bolt.

[p3264] Web: 36.690/54.88 = 0.669 < 1; flange: 19.498/54.88 = 0.355 < 1. Both satisfy ULS slip resistance. The flange force is an in-plane plate force; it is not bolt-axis tension and does not require the bolt-tension deduction in 3.9.2.

[p3265] A conservative additional single threaded shear-plane check gives Fv,Rd = 0.6fub As/γM2,joint = 0.6(800)(245)/1.25 = 94.08 kN/bolt, also greater than both demands [SS EN 1993-1-8, Table 3.4]. No long-joint shear reduction is needed for the flange group: its four longitudinal rows span 3(80) = 240 mm < 15d = 300 mm [3.8].

[p3266] 4. Bearing. For each loading direction use Fb,Rd = k1 αb fu d t/γM2,joint, αb = min[e1/(3d0), p1/(3d0) − 1/4, fub/fu, 1] as applicable to end or internal bolts; k1 is limited to 2.5 [SS EN 1993-1-8, Table 3.4]. Here d0 = 22 mm, d = 20 mm. The 80 mm pitches give an internal αb = 80/66 − 0.25 = 0.962; end bolts govern. Transverse 80 mm pitch gives k1 = min[1.4(80)/22 − 1.7, 2.5] = 2.5.

[p3267] The actual top beam-web ligament is (501.9 − 320)/2 − 15 = 75.95 mm and its bottom ligament is 90.95 mm, so the deliberately smaller 60 mm vertical beam-web bearing distance is safe. At the worst web bolt a conservative linear directional interaction is 31.975/143.85 + 17.994/172.62 = 0.327 < 1; this is a conservative assessment combination of Table 3.4 directional resistances. Flange bearing utilisation is 19.498/222.18 = 0.088. All pass. Minimum e = 50 > 1.2d0 = 26.4 mm and p = 80 > 2.2d0 = 48.4 mm satisfy minimum spacing [SS EN 1993-1-8, Table 3.3]. The two transverse flange bolt lines follow from eight bolts in four longitudinal rows; their gauge is 209.3 − 2(50) = 109.3 mm.

[p3268] 5. Perforated tension flange and cover plate. Two holes cross each flange tension section. The Category C net-plastic check is Nnet,Rd = Anet fy/γM0 [SS EN 1993-1-8, 3.4.1(1)(c); SS EN 1993-1-1, 6.2.3(4)]. Also check gross yield and net rupture, Npl,Rd = Afy/γM0 and Nu,Rd = 0.9Anet fu/γM2,member [SS EN 1993-1-1, 6.2.3(2), equations (6.6)–(6.7)].

[p3269] All exceed 155.985 kN; the beam flange's Category C net-plastic resistance governs these tension checks. For completeness, using the deliberately conservative 1.25 rather than the 1.10 plate-fracture factor in the block-tearing tension term, the central two-column block path has Ant = (109.3 − 22)t = 87.3t and Anv = 2[50 + 3(80) − 3.5(22)]t = 426t. The end-to-edge alternative has the smaller Ant = (2 × 50 − 22)t = 78t. Using that conservative value at t = 15.6 gives Veff,1,Rd = 78(15.6)(470)/1.25 + 426(15.6)(355)/√3 = 1819.6 kN > 155.985 kN; the 16 mm cover is stronger [SS EN 1993-1-8, 3.10.2(2)].

[p3270] 6. Web plate and perforated beam web. Gross shear follows Vpl,Rd = Av fy/(√3γM0); net shear follows Vnet,Rd = Av,net fu/(√3γM2,member), a local connection-section check SS EN 1993-1-1, 6.2.6; [SCI P358, fin-plate checks for plate/beam-web shear]. To provide an additional conservative bound, the net values below use the larger joint factor 1.25; using the Singapore member factor 1.10 gives the values in parentheses.

[p3271] Both exceed VEd = 100 kN. The gross web slenderness after the one cut is 486.9/10.1 = 48.21, and the plate slenderness is 440/12 = 36.67. Both are below 72ε/η = 72√(235/355)/1.2 = 48.82, so the conservative η = 1.2 shear-buckling screening does not trigger further calculations [SS EN 1993-1-1, 6.2.6(6); SS EN 1993-1-5, 5.1(2)]. Retain the web moment: for the web plate, Inet = 12(440)³/12 − 12Σ[22yi² + 22³/12] = 68.235 × 10⁶ mm⁴ and Wnet = Inet/220 = 310 158 mm³. Hence σ = Mg/Wnet = 28.778 × 10⁶/310 158 = 92.78 N/mm²; τ = 100 000/3960 = 25.25 N/mm². The conservative elastic net-section equivalent stress is √(σ² + 3τ²) = 102.58 < 355 N/mm², pass [SS EN 1993-1-1, 6.2.1(5), equation (6.1)].

[p3272] For the beam web after the upper access cut, the net centroid is 9.689 mm below the original neutral axis, Inet = 82.807 × 10⁶ mm⁴ and Wnet,min = 337 110 mm³. Using the larger group moment throughout gives σ = 85.37, τ = 26.27 and √(σ² + 3τ²) = 96.73 < 355 N/mm², pass. Hole second moments are deducted by the parallel-axis theorem; the 15 mm upper cut is not incorrectly applied at both flanges.

[p3273] Using the deliberately conservative 1.25 rather than 1.10 in the block-tearing tension term, a conservative plate block path to the horizontal free edge has Anv = [60 + 4(80) − 4.5(22)]12 = 3372 mm² and Ant = [50 + 80 − 1.5(22)]12 = 1164 mm². Eccentric block tearing gives 0.5(1164)(470)/1.25 + 3372(355)/√3 = 909.95 kN > 100 kN [SS EN 1993-1-8, 3.10.2(3)]. In the beam, using the upper ligament 75.95 mm gives Anv = 2999.20 mm², Ant = 979.70 mm² and 798.90 kN > 100 kN. The combined elastic stress check above separately retains the moment-induced web stresses.

[p3274] Conclusion. The developed bolted components pass the stated ULS slip, bolt, bearing, tension and local web-section checks. The controlling listed utilisation is 0.669 for web-bolt slip. This is not a complete resistance or stiffness classification of the hybrid splice; the upper-flange weld remains outside scope.

[p3275] C115 Fixed double fin plate connection

[p3276] Sequence and model. Establish the 150 kN load per plate/bolt assembly; check its eccentric bolts, bearing and plate sections; check the long plate and secondary web; then check the two supporting weld groups. The unnotched secondary web is also conservatively checked for the full 300 kN reaction.

[p3277] Geometry. The upper plate distance is not 50: etop = 430 − 5 × 60 − 50 = 80 mm. Thus the fixed 430 mm height, six bolts, 60 mm pitch and lower 50 mm distance are mutually consistent. Each assembly has V = 300/2 = 150 kN and z = 120 mm.

[p3278] Bolts. Σyi² = 2(150² + 90² + 30²) = 63,000 mm². Vz = 18.000 kNm; Fv = 150/6 = 25.000 kN; Fh,max = 150 × 120 × 150/63,000 = 42.857 kN; Fmax = √(25² + 42.857²) = 49.616 kN < 94.08 kN. Utilisation 0.527: pass (E8 Table 3.4).

[p3279] Directional bearing. d0 = 22, evertical,min = 50 and eh = 50 give αv,b = min(50/66, 60/66 − 0.25, 1) = 0.65909; kv = 2.5; αh,b = 50/66 = 0.75758; kh = min(4.6636, 2.11818, 2.5) = 2.11818. Therefore, for the 12 mm plate:

[p3280] Fbv,Rd = 2.5 × 0.65909 × 470 × 20 × 12/1.25 = 148.691 kN > 25.000 kN;

[p3281] Fbh,Rd = 2.11818 × 0.75758 × 470 × 20 × 12/1.25 = 144.807 kN > 42.857 kN.

[p3282] For the connected 11.1 mm web, multiplying by 11.1/12 gives Fbv,Rd = 137.539 and Fbh,Rd = 133.946 kN, both exceeding the same components: pass. Even the resultant 49.616 is below the smaller directional capacity. The single-row lap bearing cap, if applicable under E8 3.6.1(10), is 1.5fu d t/γM2 = 125.208 kN for the web, still above 49.616 kN.

[p3283] Plate sections. Ag = 430 × 12 = 5,160 mm²; An = (430 − 6 × 22)12 = 3,576 mm²; Ant = (50 − 11)12 = 468 mm²; Anv = [430 − 80 − 5.5 × 22]12 = 2,748 mm². The common equations give:

[p3284] VRd,g = 5,160 × 355/(1.27√3) = 832.748 kN;

[p3285] VRd,n = 3,576 × 470/(1.25√3) = 776.291 kN;

[p3286] VRd,b = 0.5 × 470 × 468/1.25 + 355 × 2,748/√3 = 651.212 kN.

[p3287] All exceed 150 kN: pass. Wel = 12 × 430²/6 = 369,800 mm³; Mel,Rd = 369,800 × 355 = 131.279 kNm > 18.000 kNm: pass.

[p3288] Long plate. z = 120 > t/0.15 = 80, so a stability check is required. J5 3.2.4 gives λLT = 2.8√[hp zp/(1.5tp²)] = 2.8√[430 × 120/(1.5 × 12²)] = 43.277. Interpolation in J5 Appendix A for S355 gives fp,LT = 301 − (43.277 − 40)(301 − 276)/5 = 284.616 N/mm². Therefore:

[p3289] VRd,LT = min[369,800 × 284.616/(120 × 0.6 × 1.0), 369,800 × 355/(120 × 1.0)] = min(1,461.817, 1,093.992) = 1,093.992 kN > 150 kN: pass. This is a supplementary SCI fin-plate stability model, not an overall member LTB check.

[p3290] Secondary web shear. For UB 610 × 229 × 113, h = 607.6, b = 228.2, tw = 11.1, tf = 17.3, r = 12.7 and A = 14,400 mm². E1 6.2.6(3)(a) gives Av = A − 2btf + (tw + 2r)tf = 14,400 − 2 × 228.2 × 17.3 + (11.1 + 25.4)17.3 = 7,135.73 mm². Thus Vpl,Rd = 7,135.73 × 355/√3 = 1,462.535 kN > 300 kN. Av,net = 7,135.73 − 6 × 22 × 11.1 = 5,670.53 mm²; Vnet,Rd = 5,670.53 × 470/(1.25√3) = 1,230.980 kN > 300 kN. With hw = 607.6 − 34.6 = 573, hw/tw = 51.622 < 72ε/η = 72√(235/355)/1.0 = 58.580, so shear buckling does not reduce this section (E1 6.2.6(6), E5 5.1(2)).

[p3291] Local web shear/bending interaction. Use the J5 3.2.5.3 ABCD model, with web thickness 11.1, single-line bolt span s = 5 × 60 = 300 and eh = 50. Conservatively use the full V = 300 kN in this local web model, without doubling the web resistance. Horizontal-plane shear resistance FAB = min[50 × 11.1 × 355/√3, (50 − 11)11.1 × 470/(1.25√3)] = min(113.752, 93.976) = 93.976 kN. Vertical-plane resistance FBC = min[300 × 11.1 × 355/√3, (300 − 5 × 22)11.1 × 470/(1.25√3)] = min(682.515, 457.830) = 457.830 kN. Since 300 > 0.5FBC = 228.915, use the high-shear expression:

[p3292] Mc,BC,Rd = 11.1 × 355 × 300²/(4 × 10⁶) × [1 − (2 × 300/457.830 − 1)²] = 80.11 kNm.

[p3293] Then Vz = 300 × 120/1,000 = 36.000 kNm ≤ 80.11 + 93.976 × 300/1,000 = 108.30 kNm: pass. This avoids inferring the bolt line's unprovided vertical position within the beam depth.

[p3294] Supporting C welds. Each group carries Q = 300/2 = 150 kN. With b = 64.1, d = 543, n0 = 0 and a = 3.5: L = 543 + 2 × 64.1 = 671.2 mm; xbar = 64.1²/671.2 = 6.12159 mm; ybar = 271.5 mm; Ix,line = 22,791,827.70 mm³; Iy,line = 150,430.70 mm³; Jline = 22,942,258.40 mm³. Retain e = 175, giving Mw = 150,000 × 175 = 26,250,000 Nmm and qdirect = 150,000/671.2 = 223.480 N/mm. At an outer horizontal endpoint x = 64.1, |y − ybar| = 271.5: |qx| = 310.644 and |qy| = 289.818 N/mm. Thus σeq = √[3(310.644)² + 2(289.818)²]/3.5 = 193.251 < 417.78; σperp = 289.818/(√2 × 3.5) = 58.552 < 338.4. The vertical-run endpoints give σeq = 165.020 N/mm² and |σperp| = 62.760 N/mm², also passing. The group passes; prescribed e has not been replaced with a centroid-to-bolt dimension.

[p3295] Conclusion. The fixed, assessed C115 components pass. The upper plate end distance is 80 mm. The two assemblies each carry 150 kN; the local secondary-web check also passes when conservatively subjected to 300 kN.

[p3296] C116 Equal depth moment joint

[p3297] Sequence and model. Verify the full 400 kN shear through one seven-bolt fin assembly, plate and secondary web, calculate the flange couple for 400 kNm, assess the selected lower PPBW, and check the supporting C weld pair. Opposite-side action is not combined with this side's bolt group.

[p3298] Geometry and bolts. ebot = 500 − 70 − 6 × 60 = 70 mm. With yi = ±180, ±120, ±60, 0, Σyi² = 100,800 mm². Mbolt = 400 × 80/1,000 = 32.000 kNm; Fv = 400/7 = 57.143 kN; Fh,max = 400 × 80 × 180/100,800 = 57.143 kN; Fmax = 80.812 kN < βLf Fv,Rd = 0.985 × 94.08 = 92.669 kN, utilisation 0.872: pass (E8 Table 3.4 and 3.8(1)).

[p3299] Directional bearing. evertical = 70 and eh = 60 give αv,b = 0.65909; kv = 2.5; αh,b = 60/66 = 0.90909; kh = 2.11818. For the 15 mm plate, Fbv,Rd = 2.5 × 0.65909 × 470 × 20 × 15/1.25 = 185.864 kN and Fbh,Rd = 2.11818 × 0.90909 × 470 × 20 × 15/1.25 = 217.210 kN. For the 11.9 mm web these become 147.452 and 172.320 kN. Each exceeds the corresponding 57.143 kN force: pass. The optional single-row lap cap for the web is 1.5 × 470 × 20 × 11.9/1.25 = 134.232 kN > 80.812 kN.

[p3300] Plate sections. Ag = 500 × 15 = 7,500 mm²; An = (500 − 7 × 22)15 = 5,190 mm²; Ant = (60 − 11)15 = 735 mm²; Anv = [500 − 70 − 6.5 × 22]15 = 4,305 mm². Hence:

[p3301] VRd,g = 7,500 × 355/(1.27√3) = 1,210.390 kN;

[p3302] VRd,n = 5,190 × 470/(1.25√3) = 1,126.664 kN;

[p3303] VRd,b = 0.5 × 470 × 735/1.25 + 355 × 4,305/√3 = 1,020.530 kN.

[p3304] All exceed 400 kN: pass (common plate equations). Wel = 15 × 500²/6 = 625,000 mm³; Mel,Rd = 221.875 kNm > 32.000 kNm: pass. z = 80 < 15/0.15 = 100, so the supplementary long-plate stability and local web interaction routes are not triggered (J5 3.2.4 and 3.2.5.3).

[p3305] Secondary web. UB 610 × 229 × 125: h = 612.2, b = 229.0, tw = 11.9, tf = 19.6, r = 12.7, A = 15,900 mm². Av = 15,900 − 2 × 229 × 19.6 + (11.9 + 25.4)19.6 = 7,654.28 mm²; Vpl,Rd = 7,654.28 × 355/√3 = 1,568.816 kN. Av,net = 7,654.28 − 7 × 22 × 11.9 = 5,821.68 mm²; Vnet,Rd = 5,821.68 × 470/(1.25√3) = 1,263.792 kN. Both exceed 400 kN: pass (E1 6.2.6; J5 3.2.5.1). hw/tw = (612.2 − 39.2)/11.9 = 48.151 < 58.580, so no shear-buckling reduction is needed.

[p3306] Flange force and lower PPBW. Under the prescribed flange-only moment path, zfl = h − tf = 612.2 − 19.6 = 592.6 mm and |Ffl| = 400 × 10⁶/592.6 = 674.992 kN. The flange gross-section force resistance is Af fy/γM0 = 229 × 19.6 × 345/1.0 = 1,548.498 kN > 674.992 kN (E1 6.2.3 and 6.2.4; the 19.6 mm flange uses fy = 345). The 12 mm effective throat over width 229 gives Aw = 12 × 229 = 2,748 mm². For the normal-force throat model, σperp = 674,991.6/2,748 = 245.630 N/mm², τperp = τparallel = 0. E8 4.7.2 and 4.5.3.2 require both σperp ≤ 417.778 and σperp ≤ 338.4; the second governs. Therefore Fw,Rd = 338.4 × 12 × 229 = 929.923 kN > 674.992 kN: nominal section pass, utilisation 0.726. The upper full-penetration weld with matching consumables develops the weaker connected flange resistance under E8 4.7.1; the selected lower weld is the numerical weld check requested.

[p3307] The data do not identify whether the lower PPBW is a single-sided, locally eccentric penetration arrangement. E8 4.12 requires any additional local opening moment of a single-sided PPBW to be included. Consequently the nominal throat result above is established, while a full lower-weld detail verdict is conditional on the supplied throat/load model being concentric or having appropriate restraint. An unspecified opening-restraint condition is not invented.

[p3308] Supporting C welds. Q = 400/2 = 200 kN per group. b = 88.55, d = 573, n0 = 15 and a = 4.2 give L = 543 + 2 × 73.55 = 690.1 mm; xbar = (88.55² − 15²)/690.1 = 11.03623 mm; ybar = 286.5; Ix,line = 25,416,216.225 mm³; Iy,line = 376,583.357 mm³; Jline = 25,792,799.582 mm³. With the prescribed e = 162.62, Mw = 200,000 × 162.62 = 32,524,000 Nmm and qdirect = 289.813 N/mm. At the outer horizontal endpoints, |qx| = 32,524,000 × 286.5/25,792,799.582 = 361.268 N/mm and |qy| = 289.813 + 32,524,000(88.55 − 11.03623)/25,792,799.582 = 387.556 N/mm. Hence σeq = √[3(361.268)² + 2(387.556)²]/4.2 = 198.055 < 417.778 and σperp = 387.556/(√2 × 4.2) = 65.248 < 338.4. Vertical-run endpoint maxima are σeq = 161.969 and |σperp| = 57.638 N/mm²: pass.

[p3309] Conclusion. The developed bolt, bearing, plate, secondary-web and supporting-weld checks pass. The selected lower PPBW passes the nominal normal-force throat check; its final detail assessment retains the stated E8 4.12 qualification.

[p3310] C117 Unequal depth moment joint with bottom connecting plate

[p3311] Sequence and model. Verify one three-bolt fin assembly for 100 kN shear, plate and access-cut secondary web; then calculate the 100 kNm flange couple, check the lower PPBW and connecting-plate compression outstand; finally check the supporting weld pair.

[p3312] Bolts. ebot = 220 − 50 − 2 × 60 = 50. Σyi² = 60² + 0 + 60² = 7,200 mm²; Mbolt = 100 × 65/1,000 = 6.500 kNm; Fv = 100/3 = 33.333 kN; Fh,max = 100 × 65 × 60/7,200 = 54.167 kN. Fmax = √(33.333² + 54.167²) = 63.601 kN < 94.08 kN, utilisation 0.676: pass.

[p3313] Directional bearing. evertical = eh = 50 gives αv,b = 0.65909, kv = 2.5, αh,b = 0.75758 and kh = 2.11818. For the 12 mm plate, Fbv,Rd = 148.691 > 33.333 kN and Fbh,Rd = 144.807 > 54.167 kN. Substituting tw = 9.1 in the same E8 Table 3.4 equation gives web capacities Fbv,Rd = 112.757 and Fbh,Rd = 109.812 kN: pass. The optional one-row lap bearing cap is 1.5 × 470 × 20 × 9.1/1.25 = 102.648 kN > 63.601 kN.

[p3314] Plate sections. Ag = 220 × 12 = 2,640 mm²; An = (220 − 3 × 22)12 = 1,848 mm²; Ant = (50 − 11)12 = 468 mm²; Anv = [220 − 50 − 2.5 × 22]12 = 1,380 mm². Therefore VRd,g = 2,640 × 355/(1.27√3) = 426.057 kN; VRd,n = 1,848 × 470/(1.25√3) = 401.171 kN; VRd,b = 0.5 × 470 × 468/1.25 + 355 × 1,380/√3 = 370.828 kN. All exceed 100 kN: pass. Wel = 12 × 220²/6 = 96,800 mm³; Mel,Rd = 34.364 > 6.500 kNm. Since z = 65 < 12/0.15 = 80, the long-plate routes are not triggered (J5 3.2.4 and 3.2.5.3).

[p3315] Secondary web with access cuts. UB 356 × 171 × 67: h = 363.4, b = 173.2, tw = 9.1, tf = 15.7, r = 10.2. Conservatively omit the root-fillet contributions and take the clear rectangular web remaining between the two 25 mm access cuts: hv = 363.4 − 2 × 15.7 − 2 × 25 = 282.0 mm. Av = 282 × 9.1 = 2,566.2 mm²; Vpl,Rd = 2,566.2 × 355/√3 = 525.967 kN > 100 kN. Through the three-hole line, Av,net = (282 − 3 × 22)9.1 = 1,965.6 mm² and Vnet,Rd = 1,965.6 × 470/(1.25√3) = 426.700 kN > 100 kN: pass (E1 6.2.6 and J5 3.2.5.1). hv/tw = 30.989 < 58.580, so shear buckling is unnecessary.

[p3316] Flange couple, selected weld and bottom plate classification. zfl = 363.4 − 15.7 = 347.7 mm; |Ffl| = 100 × 10⁶/347.7 = 287.604 kN. The flange gross-section resistance is 173.2 × 15.7 × 355/1.0 = 965.330 kN > 287.604 kN (E1 6.2.3 and 6.2.4). With Aw = 12 × 173.2 = 2,078.4 mm², the normal throat stress is 287,604.3/2,078.4 = 138.378 N/mm². E8 4.7.2 and 4.5.3.2 give Fw,Rd = min[417.778, 338.4] × 2,078.4/1,000 = 703.331 kN > 287.604 kN: nominal throat pass, utilisation 0.409. The same E8 4.12 qualification as C116 applies to any unmodelled single-sided opening eccentricity; no unspecified restraint is assumed.

[p3317] The bottom connecting plate expressly matches the secondary flange, including the supported web/root region. Its compression outstand is therefore c = (b − tw − 2r)/2 = (173.2 − 9.1 − 20.4)/2 = 71.85 mm, with t = 15.7 mm; c/t = 4.576. E1 Table 5.2, outstand in uniform compression, gives Class 1 limit 9ε = 9√(235/355) = 7.323. Since 4.576 < 7.323, this is Class 1 locally. Treating the entire half flange as an unsupported outstand would contradict the stipulated central web/root support. This classification does not establish the plate's unprovided longitudinal buckling length or a complete moment-joint resistance.

[p3318] Supporting C welds. Each group takes Q = 100/2 = 50 kN. With b = 74.6, d = 332, n0 = 15, a = 3.5: L = 302 + 2 × 59.6 = 421.2 mm; xbar = (74.6² − 15²)/421.2 = 12.67844 mm; ybar = 166.0; Ix,line = 5,579,975.867 mm³; Iy,line = 206,819.046 mm³; Jline = 5,786,794.912 mm³. Mw = 50,000 × 142.76 = 7,138,000 Nmm; qdirect = 50,000/421.2 = 118.708 N/mm. At the outer horizontal endpoints, |qx| = 204.761 and |qy| = 195.089 N/mm; σeq = √[3(204.761)² + 2(195.089)²]/3.5 = 128.381 < 417.778; σperp = 195.089/(√2 × 3.5) = 39.414 < 338.4. Vertical-run endpoint maxima are σeq = 90.916 and |σperp| = 37.630 N/mm²: pass.

[p3319] Conclusion. The developed shear components and supporting weld pass. The connecting plate is locally Class 1. The lower PPBW passes its nominal throat check, with the E8 4.12 qualification stated above.

[p3320] C118 Diagonal chord welds chord web and paired stiffeners

[p3321] Route. Check each diagonal flange weld independently at 400 kN; check the separate diagonal web weld at the full 800 kN; assess local chord-web patch resistance at 692.82 kN; check the supplied paired stiffeners for bearing and out-of-plane buckling. Do not add flange-weld and web-weld resistances. The diagonal-to-diagonal full-penetration weld remains a specified, unevaluated detail.

[p3322] Use S355 fu = 470 N/mm², βw = 0.90, γM2,joint = 1.25, hence fvw,d = fu/(√3 βw γM2) = 470/[√3(0.90)(1.25)] = 241.204 N/mm² SS EN 1993-1-8, 4.5.3.3 and Table 4.1; [standard text]. S355 fy = 355 N/mm² for web/stiffeners up to 16 mm and 345 N/mm² for the chord's 17.5 mm flange [EN 10025-2, Table 7, thickness-dependent product strengths]. Use E = 210 000 N/mm² and γM0 = γM1 = 1.00 [SS EN 1993-1-1, 3.2.6 and Singapore NA to 6.1].

[p3323] The consistent older section tables give diagonal h = 454.6, b = 152.9, tw = 8.1, tf = 13.3, r = 10.2 mm; chord h = 754.0, b = 265.2, tw = 12.8, tf = 17.5, r = 16.5 mm BCSA/SCI universal-beam tables, [source; see also the BS 4 section table]. The chord clear depth between flange inner faces is hw = 754 − 2(17.5) = 719 mm; the smaller 686 mm dimension between fillets is not substituted for this conservative stiffener buckling length.

[p3324] 1. Inclined flange welds. Each flange receives Nf = 800/2 = 400 kN by the prescribed load distribution. The outer run is 152.9 mm long; the inner clear run is 152.9 − 8.1 − 2(10.2) = 124.4 mm. Equal legs s = 10 mm at the 60°/120° fusion angles have throats a60 = s cos30° = 8.660 mm and a120 = s cos60° = 5.000 mm, by inscribed-triangle geometry [SS EN 1993-1-8, 4.5.2(1)]. Both fusion angles are within the 60°–120° fillet-weld range [4.3.2.1].

[p3325] As the geometric widths are not explicitly declared effective lengths, conservatively deduct 2a at each run: leff = L − 2a [SS EN 1993-1-8, 4.5.1(1)]. Depending on which flange face is exterior, the two arrangements give:

[p3326] The resultant acts transversely to the weld axes; the acute angles to the throat planes are 30° and 60°. For a transverse resultant per unit throat area fT, the directional condition gives fT ≤ fu/[βwγM2√(sin²θ + 3cos²θ)], together with fT sinθ ≤ 0.9fu/γM2 SS EN 1993-1-8, 4.5.3.2, equation (4.1); [SCI P398, Step 7, transverse weld equation].

[p3327] To avoid relying on which face has which angle, use the lower strength over the entire 30°–60° range: Kmin = √[3/(1 + 2cos²30°)] = 1.09545. Thus

[p3328] FRd ≥ Kmin fvw,d min(Σa leff) = 1.09545(241.204)(1641.84)/1000 = 433.82 kN > 400 kN.

[p3329] A resistance-proportional equilibrium distribution is adequate: at a total 400 kN the largest adopted throat resultant is fT = 400 000/1641.84 = 243.63 N/mm²; the conservative normal bound fT sin60° = 210.99 < 0.9(470)/1.25 = 338.40 N/mm². The directional interaction is also satisfied because fT < Kmin fvw,d = 264.22 N/mm². Both flange weld arrangements pass. All credited runs exceed 30 mm and 6a [4.5.1(2)].

[p3330] 2. Separate diagonal-web weld. Supplied effective length L = 2(230 + 440) = 1340 mm, throat a = 7.0 mm. Using the orientation-independent simplified method:

[p3331] FRd = a L fvw,d = 7(1340)(241.204)/1000 = 2262.49 kN > 800 kN, utilisation 0.354 [SS EN 1993-1-8, 4.5.3.3]. No extra length deduction is made to lengths expressly given as effective. The specified 30° and 150° diagonal-to-diagonal joints are full-penetration butt welds, not ordinary fillet welds; they are excluded from numerical verification as requested [4.3.4 and 4.7.1].

[p3332] 3. Chord web under transverse load. FEd = 0.5[1600 sin60°] = 692.820 kN. Adopt the local load-through-flange type (a) patch-load model and the long-panel limit kF = 6; the finite-panel correction is positive [SS EN 1993-1-5, Figure 6.1 and 6.4]. For inclined loading take stiff bearing length ss = 0, as required by 6.3(1), rather than inventing a vertical-member contact length also [SCI P362, §6.5.3].

[p3333] m1 = fyf bf/(fyw tw) = 345(265.2)/[355(12.8)] = 20.135.

[p3334] m2 = 0.02(hw/tf)² = 0.02(719/17.5)² = 33.761.

[p3335] ly = ss + 2tf[1 + √(m1 + m2)] = 0 + 35[1 + √53.896] = 291.948 mm [SS EN 1993-1-5, 6.5, equation (6.10)].

[p3336] Fcr = 0.9kF E tw³/hw = 0.9(6)(210 000)(12.8)³/719 = 3307.608 kN [6.4, equation (6.5)].

[p3337] λF = √(ly tw fyw/Fcr) = √[291.948(12.8)(355)/(3 307 608)] = 0.6333 > 0.5, confirming the m2 branch used above. The m2 = 0 trial gives λF = 0.5137, also above 0.5.

[p3338] χF = min(1, 0.5/λF) = 0.7895; Leff = χF ly = 230.494 mm.

[p3339] FRd = Leff tw fyw/γM1 = 230.494(12.8)(355)/1000 = 1047.37 kN > 692.82 kN, utilisation 0.662 [SS EN 1993-1-5, 6.2 and 6.4, equations (6.1), (6.4)]. The given zero longitudinal compression requires no combined longitudinal-compression reduction. The local web passes without crediting the added stiffeners. The effective loaded length must not overlap adjacent stiffened panels; the stated long-panel idealisation is used for this unstiffened comparison.

[p3340] 4. Fixed paired 100 × 10 mm stiffeners. Each pair is conservatively checked against the full local 692.82 kN rather than an arbitrary residual split. Include an effective web strip of 15εtw each side, avoiding overlap [SS EN 1993-1-5, 9.1(2), 9.4; SCI P362 §6.5.6]. ε = √(235/355) = 0.81362, so the maximum credited strip per side is 15(0.81362)(12.8) = 156.214 mm. The following full-strip calculation is conditional on this width being available between the four load positions.

[p3341] Aeff = 2(100)(10) + 2(156.214)(12.8) = 5999.09 mm².

[p3342] At the 20 mm corner copes, Acontact = 2(100 − 20)(10) + 3999.09 = 5599.09 mm²; Ncontact,Rd = 5599.09(355)/1000 = 1987.68 kN > 692.82 kN [SS EN 1993-1-5, 9.4(2), cut-out end-section check; SS EN 1993-1-1, 6.2.4].

[p3343] For out-of-plane buckling about the chord web plane,

[p3344] Ieff = 2(10)[(100 + 6.4)³ − 6.4³]/3 + [2(156.214)](12.8)³/12 = 8.08319 × 10⁶ mm⁴.

[p3345] With the prescribed pin-ended Lcr = 719 mm, Ncr = π²EIeff/Lcr² = 32 407.38 kN; λ = √(Aeff fy/Ncr) = 0.25635. Use curve c, α = 0.49 [SS EN 1993-1-5, 9.4(2); SS EN 1993-1-1, 6.3.1.2, Table 6.1].

[p3346] Φ = 0.5[1 + 0.49(0.25635 − 0.2) + 0.25635²] = 0.54666.

[p3347] χ = 1/[Φ + √(Φ² − λ²)] = 0.97135.

[p3348] Nb,Rd = χAeff fy/γM1 = 0.97135(5999.09)(355)/1000 = 2068.66 kN > 692.82 kN.

[p3349] The outstand ratio is c/t = 100/10 = 10.0 < 14ε = 11.39, so it is at least Class 3 under uniform compression; gross stiffener area is applicable [SS EN 1993-1-1, Table 5.2]. Its flat-stiffener torsional criterion is also satisfied: c/t = 10 < 13ε = 10.577 SS EN 1993-1-5, 9.2.1(8), and [SCI P356 stiffener guidance].

[p3350] Availability limitation. Four stiffener centre spacings are not supplied, so the full 156.214 mm strips cannot be certified as non-overlapping. This does not prevent a useful bounded check: contact bearing needs only a total available web width

[p3351] Breq = [FEd/fy − 2(100 − 20)10]/tw = [692 820/355 − 1600]/12.8 = 27.47 mm, or 13.74 mm each side. At this minimum, Aeff = 2351.61 mm², the out-of-plane inertia remains about 8.033 × 10⁶ mm⁴, λ ≈ 0.161 < 0.2 and χ = 1; buckling resistance exceeds 834 kN. Thus the selected pair passes if at least this small non-overlapping web width and the assumed effective end contact are available. Without any web contribution its coped end resistance is 2(80)(10)(355) = 568 kN < 692.82 kN, so an unconditional stiffener-only pass would be unjustified. Stiffener attachment-weld sizes are not supplied and their resistance cannot be independently confirmed.

[p3352] Conclusion. The specified diagonal flange and web weld checks and the local chord web pass. The selected stiffener plates have ample resistance with normal effective-web participation, but their complete verification remains conditional on at least 27.47 mm total non-overlapping effective web width and effective attachment; the missing spacing and attachment-weld data are explicitly unresolved.

[p3353] C119 Haunched moment joint

[p3354] Sequence and model. Verify the six-bolt fin assembly for the full 300 kN shear and its plate; check the secondary web at the access cuts and the deeper haunch at the bolts and across its shear panel; check the lower flange weld for the prescribed normal-force throat model; finally assess the supporting C weld pair.

[p3355] Bolts. ebot = 400 − 50 − 5 × 60 = 50. Σyi² = 63,000 mm²; Mbolt = 300 × 75/1,000 = 22.500 kNm; Fv = 300/6 = 50.000 kN; Fh,max = 300 × 75 × 150/63,000 = 53.571 kN; Fmax = √(50² + 53.571²) = 73.280 kN < 94.08 kN. Utilisation 0.779: pass.

[p3356] Directional bearing. evertical = eh = 50 gives αv,b = 0.65909, kv = 2.5, αh,b = 0.75758, kh = 2.11818. For the 12 mm plate, Fbv,Rd = 148.691 > 50.000 kN and Fbh,Rd = 144.807 > 53.571 kN. For the connected 6.7 mm web, the corresponding capacities are 83.019 and 80.850 kN: pass. If E8 3.6.1(10)'s single-row lap cap applies, 1.5 × 470 × 20 × 6.7/1.25 = 75.576 kN still exceeds the 73.280 kN bolt resultant; this is the closest bearing comparison and requires hardened washers under E8 3.6.1(11).

[p3357] Plate sections. Ag = 400 × 12 = 4,800 mm²; An = (400 − 6 × 22)12 = 3,216 mm²; Ant = (50 − 11)12 = 468 mm²; Anv = [400 − 50 − 5.5 × 22]12 = 2,748 mm². Thus VRd,g = 4,800 × 355/(1.27√3) = 774.649 kN; VRd,n = 3,216 × 470/(1.25√3) = 698.141 kN; VRd,b = 0.5 × 470 × 468/1.25 + 355 × 2,748/√3 = 651.212 kN. All exceed 300 kN: pass. Wel = 12 × 400²/6 = 320,000 mm³; Mel,Rd = 113.600 > 22.500 kNm. Since z = 75 < 12/0.15 = 80, the long-plate supplementary route is not triggered.

[p3358] Secondary web at access cuts. For UB 305 × 165 × 46, h = 306.6, b = 165.7, tw = 6.7, tf = 11.8 and r = 8.9. Conservatively excluding root-fillet credit, hv = 306.6 − 2 × 11.8 − 2 × 25 = 233.0 mm; Av = 233 × 6.7 = 1,561.1 mm²; Vpl,Rd = 1,561.1 × 355/√3 = 319.962 kN > 300 kN: pass, utilisation 0.938. hv/tw = 34.776 < 58.580. The six-bolt line is in the supplied deep haunch region, not in this 233 mm-high secondary section: subtracting six holes from the shallow access-cut web would combine two different sections and is not a valid net-shear model.

[p3359] Haunch web shear at bolts. The stipulated web depth is 488.1 mm and tw = 6.7 mm. Ag,v = 488.1 × 6.7 = 3,270.27 mm²; An,v = (488.1 − 6 × 22)6.7 = 2,385.87 mm². Vg,Rd = 3,270.27 × 355/√3 = 670.272 kN; Vnet,Rd = 2,385.87 × 470/(1.25√3) = 517.933 kN. Both exceed 300 kN. A conservative free-edge block path using the guaranteed evertical ≥ 50 and eh = 50 gives Ant = 39 × 6.7 = 261.3 mm², Anv = (50 + 5 × 60 − 5.5 × 22)6.7 = 1,534.3 mm² and VRd,b = 0.5 × 470 × 261.3/1.25 + 355 × 1,534.3/√3 = 363.594 kN > 300 kN (E8 3.10.2(3)): pass.

[p3360] Haunch shear buckling. Check the maximum clear web depth hw = 513.1, tw = 6.7 and panel a = 460.2. ε = √(235/355) = 0.813617; hw/tw = 76.582 > 72ε/η = 58.580, so the panel requires E5 Section 5 verification. For a/hw = 0.896901 < 1 and transverse supports, E5 Annex A.3 Eq. (A.5) gives kτ = 4 + 5.34(hw/a)² = 4 + 5.34(513.1/460.2)² = 10.63823. With E = 210,000 and ν = 0.30 (E1 3.2.6):

[p3361] σE = [π²E/(12(1 − ν²))](tw/hw)² = [π² × 210,000/(12 × 0.91)](6.7/513.1)² = 32.36249 N/mm²;

[p3362] τcr = kτ σE = 10.63823 × 32.36249 = 344.27953 N/mm²;

[p3363] λw = 0.76√(fy/τcr) = 0.76√(355/344.27953) = 0.771742 (E5 Eqs. (5.3)–(5.4)).

[p3364] For a non-rigid end post, E5 Table 5.1 with η = 1.0 gives χw = min[η, 0.83/λw] = min[1.0, 1.07549] = 1.0. Omitting flange contribution conservatively:

[p3365] Vbw,Rd = χw fy hw tw/(√3γM1) = 1.0 × 355 × 513.1 × 6.7/(√3 × 1.0) = 704.603 kN > 300 kN (E5 Eq. (5.2)).

[p3366] The maximum-depth rectangular panel is a conservative use of the supplied variable-depth haunch envelope, with no tension-field benefit requiring a rigid end post. Stiffener support behaviour is assumed as stipulated; their unprovided detailed welds are outside this numerical panel check.

[p3367] Flange force and specified lower PPBW. The supplied overall haunch depth is 536.7 and flange thickness 11.8, so the flange-centroid lever arm is zfl = 536.7 − 11.8 = 524.9 mm. |Ffl| = 300 × 10⁶/524.9 = 571.537 kN. Each 165.7 × 11.8 flange has gross force resistance 165.7 × 11.8 × 355/1.0 = 694.117 kN, corresponding to a flange-only moment 694.117 × 0.5249 = 364.342 kNm > 300 kNm. Thus the stipulated flange-only moment path has sufficient gross-section resistance even with no longitudinal bending contribution from the web; the pure web shear comparison above does not credit simultaneous web bending capacity (E1 6.2.8). The specified 11 mm effective throat over 165.7 gives Aw = 11 × 165.7 = 1,822.7 mm². Under the expressly prescribed normal-force throat model and restraint against additional opening rotation, σperp = 571,537.4/1,822.7 = 313.566 N/mm², with throat shear zero. E8 4.7.2 and 4.5.3.2 require 313.566 < min[470/(0.9 × 1.25), 0.9 × 470/1.25] = 338.4 N/mm². Equivalently Fw,Rd = 338.4 × 1,822.7/1,000 = 616.802 kN > 571.537 kN, utilisation 0.927: pass. The 11 mm throat is below the 11.8 mm parent thickness and is the supplied credited penetration, not a leg-length conversion.

[p3368] Supporting C welds. Q = 300/2 = 150 kN per group; b = 74.6, d = 501.9, n0 = 15, a = 3.5. L = 471.9 + 2 × 59.6 = 591.1 mm; xbar = (74.6² − 15²)/591.1 = 9.03428 mm; ybar = 250.95; Ix,line = 16,263,996.491 mm³; Iy,line = 226,279.483 mm³; Jline = 16,490,275.974 mm³. Retain prescribed e = 144.77: Mw = 150,000 × 144.77 = 21,715,500 Nmm and qdirect = 150,000/591.1 = 253.764 N/mm. At the outer horizontal endpoints |qx| = 330.468 and |qy| = 340.106 N/mm. Hence σeq = √[3(330.468)² + 2(340.106)²]/3.5 = 213.612 < 417.778; σperp = 340.106/(√2 × 3.5) = 68.712 < 338.4 N/mm². Vertical-run endpoint maxima are σeq = 173.461 and |σperp| = 62.774 N/mm²: pass.

[p3369] Conclusion. The assessed fixed components pass using the specified load path and lower-weld restraint model. The closest checks are the secondary access-cut web shear (0.938), the selected lower PPBW (0.927), and, where applicable, the single-row lap bearing cap (73.280/75.576 = 0.970). Overall member resistance, stiffness classification and unprovided fabrication details are outside the stated component verification.

[p3370] C121 Tension bracing attachment including eccentric C weld

[p3371] Route. Use the concentric six-bolt action; verify bolt shear and directional bearing; check tab gross/net tension and block tearing; apply the prescribed 30° gusset load spread; check the tab weld independently; then check the complete eccentric C weld. Compression buckling and overall column resistance are excluded.

[p3372] Use S355 fy = 355 and fu = 470 N/mm², M20 8.8 fub = 800 N/mm², As = 245 mm², γM0 = 1.0, γM2,joint = 1.25, γM2,member = 1.10, and matching-weld βw = 0.9, fvw,d = 241.204 N/mm², as in the Singapore basis SS EN 1993-1-8, Tables 3.1, 3.4, 4.1 and 4.5.3.3; [standard text].

[p3373] 1. Bolts and bearing. For the concentric axial action, Fv,Ed = 200/6 = 33.333 kN/bolt [SS EN 1993-1-8, 3.12(3)]. One threaded shear plane gives

[p3374] Fv,Rd = 0.6(800)(245)/1.25 = 94.08 kN/bolt > 33.333 kN, utilisation 0.354 [Table 3.4].

[p3375] Use Fb,Rd = k1 αb fu d t/γM2,joint [Table 3.4]. The transverse gauge, not merely the transverse free edge, limits k1: k1 = min[2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5] = min[2.755 for the tab edge, 1.800 for p2 = 55, 2.5] = 1.800. The gusset edge is larger and also gives k1 = 1.800. Longitudinal internal bolts have αb = 55/(3 × 22) − 0.25 = 0.5833; loaded-end bolts govern:

[p3376] Tab: αb = 36/66 = 0.54545; Fb,Rd = 1.8(0.54545)(470)(20)(12.5)/1.25 = 92.291 kN/bolt.

[p3377] Gusset: αb = min(40/66, 0.5833) = 0.5833 conservatively taking the smaller internal-row coefficient throughout; Fb,Rd,min = 1.8(0.5833)(470)(20)(16)/1.25 = 126.336 kN/bolt. The actual gusset end-bolt value with 40/66 is 131.258 kN.

[p3378] Both exceed 33.333 kN. The tab bearing check governs the plate/bolt bearing checks. Minimum edge/end distance is 35 mm > 1.2d0 = 26.4 mm; pitch 55 mm > 2.2d0 = 48.4 mm and gauge 55 mm > 2.4d0 = 52.8 mm [SS EN 1993-1-8, Table 3.3]. Longitudinal group span 2(55) = 110 mm < 15d = 300 mm, so no bolt long-joint reduction applies [3.8].

[p3379] 2. Tab plate tension. Gross area Ag = 125(12.5) = 1562.5 mm². Net area through two holes is Anet = (125 − 2 × 22)(12.5) = 1012.5 mm² [SS EN 1993-1-1, 6.2.2.2].

[p3380] Npl,Rd = Ag fy/γM0 = 1562.5(355)/1000 = 554.688 kN.

[p3381] Nu,Rd = 0.9Anet fu/γM2,member = 0.9(1012.5)(470)/(1.10 × 1000) = 389.352 kN [SS EN 1993-1-1, 6.2.3, equations (6.6)–(6.7)].

[p3382] Both exceed 200 kN; net rupture governs, utilisation 0.514.

[p3383] 3. Tab block tearing. The calculations conservatively use 1.25 rather than the 1.10 plate-fracture factor in the tensile term. For the symmetric two-column, three-row block, Ant = (55 − 22)12.5 = 412.5 mm², Anv = 2[36 + 2(55) − 2.5(22)]12.5 = 2275 mm². The full group is concentric, so

[p3384] Veff,1,Rd = fu Ant/γM2,joint + fy Anv/(√3γM0)

[p3385] = 470(412.5)/1.25 + 355(2275)/√3 = 621.383 kN > 200 kN [SS EN 1993-1-8, 3.10.2(2), equation (3.9)]. Shorter one-row and two-row blocks give 283.200 and 452.291 kN respectively, against row shares 66.667 and 133.333 kN. An exterior single-column block has Ant = (35 − 11)12.5 = 300 mm² and Anv = [36 + 110 − 55]12.5 = 1137.5 mm²; even the eccentric form gives 0.5(470)(300)/1.25 + 355(1137.5)/√3 = 289.541 kN > 100 kN, the single-column action [3.10.2(3)]. The credible tab block paths pass.

[p3386] 4. Gusset tension with the prescribed 30° spread. The bolt gauge is 55 mm and the first-to-last-row distance is L = 2(55) = 110 mm. Therefore the specified spread width is beff = 55 + 2(110)tan30° = 182.017 mm. It is less than the stated available transverse width 71 + 55 + 71 = 197 mm. This 30° spread is a task-assigned model, not an independent Eurocode coefficient.

[p3387] Ag,eff = 182.017(16) = 2912.273 mm²; Anet,eff = (182.017 − 44)16 = 2208.273 mm².

[p3388] Npl,Rd = 2912.273(355)/1000 = 1033.857 kN;

[p3389] Nu,Rd = 0.9(2208.273)(470)/(1.10 × 1000) = 849.181 kN [SS EN 1993-1-1, 6.2.3].

[p3390] Both exceed 200 kN. Even using the larger joint factor 1.25 for this local net check gives 747.28 kN, still satisfactory. The full 197 mm plate width is not additionally credited beyond the specified spread.

[p3391] 5. Tab-to-brace weld. Use only the supplied effective lengths: L = 2(190) + 125 = 505 mm, a = 4.2 mm. A conservative uniform line-force equilibrium distribution gives q = 200 000/505 = 396.040 N/mm, and τequiv = q/a = 94.295 N/mm². The simplified orientation-independent condition is q ≤ a fvw,d [SS EN 1993-1-8, 4.5.3.3, equations (4.2)–(4.4)].

[p3392] FRd = 505(4.2)(241.204)/1000 = 511.594 kN > 200 kN, utilisation 0.391. This route safely includes the transverse end run without assuming a beneficial transverse strength factor. The effective runs exceed max(30, 6a) = 30 mm; 190 < 150a = 630 mm, so no lap-joint length reduction is needed [4.5.1(2), 4.11].

[p3393] 6. Eccentric gusset-to-column C weld. The cope interruptions are excluded exactly as given. Line lengths are Lv = d − 2n = 444.3 − 16 = 428.3 mm and Lh = b − n = 169.1 − 8 = 161.1 mm each; total L = 428.3 + 2(161.1) = 750.5 mm. With x = 0 on the vertical line and the lower return at y = 0,

[p3394] x̄ = [2∫n^b x dx]/L = (b² − n²)/L = 38.0157 mm; ȳ = d/2 = 222.150 mm.

[p3395] Use the elastic line-group polar second moment Jℓ = ∫[(x − x̄)² + (y − ȳ)²]dl [SS EN 1993-1-8, 4.9, elastic distribution and elementary elastic weld-group equilibrium]. Numerically,

[p3396] Jℓ = (d − 2n)³/12 + (d − 2n)x̄² + 2{(b³ − n³)/3 − x̄(b² − n²) + x̄²(b − n) + (b − n)(d/2)²}

[p3397] = 24.58671 × 10⁶ mm³. This is a line second moment in mm³; multiplying by throat a would give the throat-area polar moment in mm⁴.

[p3398] Fx = 200cos47° = 136.400 kN; Fy = 200sin47° = 146.271 kN. The supplied perpendicular eccentricity is retained, so |M| = 200(159.63)/1000 = 31.926 kN m, without recomputing it from an assumed force-line position.

[p3399] The line force is qx = Fx/L − M(y − ȳ)/Jℓ and qy = Fy/L + M(x − x̄)/Jℓ. Since the side of the force line is not specified, evaluate both signs of M. The endpoint maxima bound each straight segment because the resultant norm of an affine line-force field is convex.

[p3400] The envelope gives qmax/a = 595.317/4.2 = 141.742 N/mm² < fvw,d = 241.204 N/mm². Equivalently qmax = 595.317 < a fvw,d = 1013.057 N/mm; utilisation 0.588, pass [SS EN 1993-1-8, 4.5.3.3]. No omitted cope length or unprovided second C group is credited.

[p3401] Conclusion. All stated C121 component checks pass. The listed governing utilisation is 0.588 for the eccentric C weld, with tab net tension next at 0.514. This is a tension-only component verification.

[p3402] C122 Fin plate attachment weld and wall hierarchy

[p3403] Basis and calculation sequence

[p3404] Use the prescribed two coincident projected weld lines for direct shear plus nominal in-plane moment; then separately check the supporting plate wall hierarchy. The load eccentricity is the supplied 50 mm, not the marked 201.2 mm overall assembly dimension. Both plates are S275 with fy = 275 and fu = 410 N/mm² at 10 mm (EN 10025-2:2004, Table 7). For welds βw = 0.85 (SS EN 1993-1-8, Table 4.1), γM2 = 1.25 (Singapore NA to Part 1-8, 2.2(2), Table NA.1).

[p3405] Eccentric weld group

[p3406] Mw,Ed = Ve = 200 × 0.050 = 10.00 kN m. Two effective lengths L = 220 mm and throat a = 5.6 mm give Aw = 2aL = 2 × 5.6 × 220 = 2464 mm². The in-plane elastic line-group second moment is Iw = 2aL³/12 = 9.93813 × 10⁶ mm⁴ (Part 1-8, 4.9(1), elastic distribution). There is no credited spacing between projected weld lines.

[p3407] The longitudinal direct shear stress is τ∥ = V/Aw = 200000/2464 = 81.17 N/mm². The maximum transverse stress at either end is q⊥ = Mw,Ed(L/2)/Iw = 10 × 10⁶ × 110/(9.93813 × 10⁶) = 110.68 N/mm². For the 90° fillet geometry, σ⊥ = τ⊥ = q⊥/sqrt(2) = 78.27 N/mm².

[p3408] SS EN 1993-1-8, 4.5.3.2(6), Eq. 4.1 gives σeq = sqrt[78.27² + 3(78.27² + 81.17²)] = 210.40 N/mm² < fu/(βw γM2) = 410/(0.85 × 1.25) = 385.88 N/mm². The separate normal condition is 78.27 < 0.9 × 410/1.25 = 295.20 N/mm². Both pass, with utilization 0.545. At fixed e the proportional weld-group shear resistance is 200 × 385.88/210.40 = 366.81 kN > 200 kN.

[p3409] The 5.6 mm throat exceeds 3 mm; each effective length 220 mm exceeds max(30, 6a) = 33.6 mm; 220/5.6 = 39.29 < 150 (4.5.1, 4.5.2 and 4.11). Effective lengths are already specified, so no repeat end deduction is made.

[p3410] Supporting stiffener plate punching shear hierarchy

[p3411] Apply the explicitly assigned hollow-section-wall idealization. The conservative hierarchy condition is tp ≤ tc fu,c/(fy,p γM2,member), from SCI P358, Section 5, Check 10, p. 128. SCI AD 422 clarifies that this plate-strength check uses the Part 1-1 material-rupture factor 1.10, not the Part 1-8 bolt/weld factor 1.25; this is consistent with the Singapore NA to Part 1-1, 6.1(1).

[p3412] The thickness limit is tc fu,c/(fy,p γM2,member) = 10 × 410/(275 × 1.10) = 13.55 mm. Hence tp = 10.00 mm ≤ 13.55 mm; utilization 0.738. The prescribed hierarchy condition passes: the fin-plate yielding mechanism precedes the supporting wall punching mechanism within this idealization. Even the more conservative substitution 1.25 gives 11.93 mm > 10 mm, so the hierarchy conclusion is not sensitive to that distinction.

[p3413] Conclusion

[p3414] The two-line attachment weld passes the 200 kN shear with the 10 kN m eccentric moment. The specified supporting-plate hierarchy also passes. This is a mechanism-ordering assessment; it does not establish a complete tying-force capacity, wall plastification resistance or overall column resistance.

[p3415] C123 Reversed moment bottom PPBW and web with two access cuts

[p3416] Route and scope. Partition the moment elastically; obtain the bottom-flange tensile force; verify the fixed 4.2 mm PPBW with the expressly specified S275 consumable properties; then check gross and perforated local web shear after both 15 mm access cuts. The other flange weld and web bolt connection are outside this stated scope.

[p3417] Use the same consistent 533 × 210 × 92 table as C114: h = 533.1, b = 209.3, tw = 10.1, tf = 15.6 mm and Iy = 552 × 10⁶ mm⁴ BCSA/SCI section tables, [source]. The rectangular web model gives hw = 501.9 mm, Iw = 106.412 × 10⁶ mm⁴, Mw = 100(106.412/552) = 19.278 kN m, Mf = 80.722 kN m, and flange force Ff,Ed = 80.722 × 10³/(533.1 − 15.6) = 155.985 kN. Bottom-flange tension follows the specified moment reversal. This retains the web moment rather than assigning all 100 kN m to the flanges [SS EN 1993-1-1, 5.4.2 and 6.2.1; elastic section equilibrium].

[p3418] 1. Specified PPBW. Full effective length is b = 209.3 mm, a = 4.2 mm, throat area Aw = 879.06 mm². The achieved effective penetration is an assigned input; it is neither enlarged to the flange thickness nor reduced by an assumed preparation tolerance SS EN 1993-1-8, 4.7.2 and 4.5.2(3), [standard text].

[p3419] The consumable is explicitly S275, so do not use the matching-S355 weld strength. Adopt the weaker assigned weld basis fu,w = 410 N/mm² and βw = 0.85, with γM2,joint = 1.25 [S275 product-strength basis; SS EN 1993-1-8, Table 4.1 and 4.5.3.2]. For the prescribed transverse loading, adopt the conventional fillet-equivalent throat model with θ = 45°; the orientation-independent verification below also passes:

[p3420] fT,Ed = Ff,Ed/Aw = 155 985/879.06 = 177.446 N/mm².

[p3421] σ⊥ = fT sin45° = 125.473 N/mm²; τ⊥ = fT cos45° = 125.473 N/mm²; τ∥ = 0.

[p3422] √[σ⊥² + 3(τ⊥² + τ∥²)] = √2(177.446) = 250.946 N/mm²

[p3423] < fu,w/(βwγM2) = 410/[0.85(1.25)] = 385.882 N/mm².

[p3424] Also σ⊥ = 125.473 < 0.9fu,w/γM2 = 295.20 N/mm² [SS EN 1993-1-8, 4.5.3.2, equation (4.1)]. The equivalent transverse resistance is Aw fu,w/(√2 βwγM2) = 239.860 kN > 155.985 kN, utilisation 0.650.

[p3425] As a check independent of the credited throat orientation, the simplified strength fvw,d = 410/[√3(0.85)(1.25)] = 222.789 N/mm² also exceeds 177.446 N/mm²; its resistance is 195.845 kN > 155.985 kN, utilisation 0.796 [4.5.3.3]. Thus the numerical result does not depend on obtaining the transverse directional enhancement.

[p3426] The lower-grade consumable is an assigned undermatched-weld verification basis. The normal Eurocode consumable requirement in 4.2(2), which expects mechanical properties at least equal to the parent steel, is not demonstrated by an S275 label against S355 parent material. Consequently the assigned throat-strength check passes, but ordinary matching-consumable conformity cannot be claimed without the specified weld-metal properties and an accepted undermatched-weld procedure. A full-strength/full-penetration shortcut under 4.7.1 is inappropriate.

[p3427] 2. Beam-web shear, both access cuts retained. The clear shear height is hs = h − 2tf − 2(15) = 533.1 − 31.2 − 30 = 471.9 mm. Gross local shear area Av = hs tw = 471.9(10.1) = 4766.19 mm²; five holes give Av,net = (471.9 − 5 × 22)10.1 = 3655.19 mm². Root and flange contributions are omitted conservatively.

[p3428] Vpl,Rd = Av fy/(√3γM0) = 4766.19(355)/(√3 × 1000) = 976.875 kN > 100 kN [SS EN 1993-1-1, 6.2.6, equation (6.18)].

[p3429] Vnet,Rd = Av,net fu/(√3γM2,member) = 3655.19(470)/(√3 × 1.10 × 1000) = 901.684 kN > 100 kN SCI P358 local beam-web net-shear check, with the Singapore member rupture factor; [generic design provisions]. Even the larger joint factor 1.25 gives 793.482 kN, still comfortably satisfactory.

[p3430] Shear slenderness is hs/tw = 471.9/10.1 = 46.72. The usual unstiffened screening limit 72ε/η = 72√(235/355)/1.2 = 48.82 is greater, so a shear-buckling calculation is not triggered by this local gross web strip [SS EN 1993-1-1, 6.2.6(6); SS EN 1993-1-5, 5.1(2), conservative η = 1.2]. VEd/Vpl,Rd = 0.102 < 0.5, so no high-shear reduction of bending resistance is required [SS EN 1993-1-1, 6.2.8(2)]. Overall member design is not inferred from this local shear result.

[p3431] Conclusion. The specified bottom PPBW passes the assigned weaker-consumable throat-strength model; formal matching-consumable conformity is unresolved for the explicitly undermatched detail. The local web shear section, including both access cuts and all five holes, passes.

[p3432] C124 One sided joint with a single supplementary web plate

[p3433] Route and fixed geometry qualification

[p3434] Retain all supplied upstream component resistances. Check the supplementary plate's geometric eligibility, then calculate the changed web shear, tension and compression components, apply individual and group bolt-row constraints, the common shear/compression limits and the supplied 649 kNm beam limit. Check the specified supplementary-plate welds. No demand moment is invented.

[p3435] The first-generation method is BS EN 1993-1-8 §§6.2.6–6.2.7 with UK NA and SCI P398 §2.5 Steps 1B, 2, 3, 4 and 6C. Use γM0 = γM1 = 1.0; weld γM2 = 1.25, βw = 0.85 [UK NAs; BS EN 1993-1-8 Table 4.1]. For the UC, the nominal product strength corresponding to its 20.5 mm flange is fy,c = 265 MPa; S275 supplementary plate t = 15 mm has fy,s = 275 MPa. fu = 410 MPa [BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1 NA.2.4; SCI P363 §5.2]. The supplemented-column resistance conservatively uses the column strength 265 MPa throughout; the fixed plate's higher nominal yield strength does not artificially raise the column-web component formula.

[p3436] SCI P363 Tables B-8/B-9 give column h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7, clear toe-to-toe web depth d = 200.3 mm, A = 13600 mm². Tables B-4/B-5 give beam h = 533.1 and tf = 15.6 mm.

[p3437] The plate meets the grade requirement and ts = 15 ≥ twc = 12.8 mm. Its breadth satisfies the slenderness upper limit bs = 200 < 40εts = 40√(235/265)(15) = 565.018 mm [BS EN 1993-1-8 §6.2.6.1(8), (11), (13)]. However, the exact standard toe-to-toe breadth is 200.3 mm, so the stated 200 mm plate alone is 0.3 mm short of that width. The specified infill weld may engage the root region, but neither a tolerance nor extra plate breadth may be invented. Its actual cross-section must meet the toe/fillet engagement condition [§6.2.6.1(9); SCI P398 Step 6C, Figure 2.21].

[p3438] More materially, the length condition is not met by the supplied isolated-row effective widths. Take the beam top as y = 0, positive downward. Row 1 is y1 = −40 mm, row 2 = 60 mm, row 3 = 150 mm; the compression centroid is yc = 533.1 − 15.6/2 = 525.3 mm. Thus h1 = 565.3 mm, h2 = 465.3 mm and h3 = 375.3 mm. The row-1 effective tension zone extends to y = −40 − 233/2 = −156.5 mm, while the compression zone extends to y = 525.3 + 248/2 = 649.3 mm. The required overall envelope is 649.3 − (−156.5) = 805.8 mm, exceeding 725 mm by 80.8 mm [§6.2.6.1(10); SCI P398 Step 6C, Figure 2.20: end projections at least half the respective effective widths]. The isolated-row envelope suffices to establish the shortfall; no arbitrary distribution of the group width 422 mm is needed. No vertical positioning of a 725 mm plate can cover that envelope. Its actual vertical position is also unspecified.

[p3439] Consequently, the following fully supplemented component calculation is a conditional nominal resistance, not an unqualified resistance for the fixed 725 mm plate. A conservative resistance which gives this plate no strength credit is also calculated below. This preserves the specified detail and exposes the unresolved engagement issue instead of resizing it.

[p3440] Changed column web components conditional on full engagement

[p3441] Column shear area Avc = A − 2bc tfc + (twc + 2rc)tfc = 13600 − 2(258.8)(20.5) + (12.8 + 25.4)(20.5) = 3772.30 mm² [BS EN 1993-1-1 §6.2.6(3)(a)]. The supplementary plate increment is bs twc, not bs ts: Av,eff = 3772.30 + 200(12.8) = 6332.30 mm² [BS EN 1993-1-8 §6.2.6.1(6)]. With εc = √(235/265) = 0.941697, d/twc = 200.3/12.8 = 15.648 < 69εc = 64.977; the panel formula applies [§6.2.6.1(1)].

[p3442] Vwp,Rd = 0.9fy,c Av,eff/(√3γM0) = 0.9(265)(6332.30)/√3 = 871.945 kN [Eq. (6.7)]. For a one-sided joint, β = 1; the common tension sum therefore cannot exceed Vwp,Rd/β = 871.945 kN [Table 5.4; §6.2.7.2].

[p3443] The prescribed infill longitudinal welds are interpreted as the SCI P398 Step 6C effectively-butt-welded detail. Subject to the engagement qualification above, tw,eff = 1.5twc = 19.2 mm in tension [BS EN 1993-1-8 §6.2.6.3(8), Eq. (6.17); SCI P398 Step 6C]. This credit requires the specified infill to achieve full plate engagement; a generic 15 mm leg fillet alone would not establish a 15 mm full-penetration throat. For transverse compression, tw,eff = 1.5twc = 19.2 mm [§6.2.6.2(6)]. The plate thickness 15 mm is not simply added to 12.8 mm in either formula.

[p3444] For every supplied effective width b, use ω(b) = [1 + 1.3(b×19.2/6332.30)²]^−1/2 [Table 6.3, β = 1] and Ft,wc,Rd(b) = ω b(19.2)(265)/1000 kN [Eq. (6.15)].

[p3445] For compression b = 248 mm gives ωc = [1 + 1.3(248×19.2/6332.30)²]^−1/2 = 0.759175. The prescribed kwc = 1.0 is retained. λ̄p = 0.932√[248×200.3×265/(210000×19.2²)] = 0.3843 < 0.72, so ρ = 1.0 [Eqs. (6.13a), (6.13c)]. Fc,wc,Rd = min[ωc kwc b tw,eff fy/γM0, ωc kwcρb tw,eff fy/γM1] = 0.759175(248)(19.2)(265)/1000 = 957.946 kN [Eq. (6.9)].

[p3446] The supplied beam limit gives Fc,fb,Rd = Mb,Rd/(hb − tfb) = 649/0.5175 = 1254.106 kN [BS EN 1993-1-8 §6.2.6.7, Eq. (6.21)]. Therefore the common force cap is min(871.945,957.946,1254.106) = 871.945 kN, governed by web-panel shear.

[p3447] Bolt row assembly and conditional nominal moment resistance

[p3448] Work from the furthest row toward the compression centre and enforce all supplied group constraints [BS EN 1993-1-8 §6.2.7.2; SCI P398 Step 4]. No absent/N/A group resistance is invented.

[p3449] Row 1: F1 = min(column flange 398, end plate 377, changed web 923.239) = 377 kN.

[p3450] Row 2: the individual limit is min(398,406,675,946.671) = 398 kN. Group 1+2 limits the additional force to min(697,1109.660) − 377 = 320 kN. Hence F2 = 320 kN.

[p3451] Before the common cap, row 3 is limited to:

[p3452] individual min(398,406,675,946.671) = 398 kN;

[p3453] group 1+2+3: min(988,1213.949) − 377 − 320 = 291 kN;

[p3454] group 2+3: min(691,812,1052,1096.374) − 320 = 371 kN.

[p3455] Thus F3,pre = min(398,291,371) = 291 kN. The common web-panel cap reduces this to F3 = 871.945 − 377 − 320 = 174.945 kN. All resulting groups comply: F1+F2 = 697 kN; F2+F3 = 494.945 < 691 kN; F1+F2+F3 = 871.945 < 988 kN and < 957.946 kN compression. Row 4 is in compression and is excluded from the tension sum as instructed.

[p3456] Mj,Rd,nom = ΣFrhr = 377(0.5653) + 320(0.4653) + 174.945(0.3753) = 427.671 kNm [§6.2.7.2, Eq. (6.25)]. This is below the supplied beam resistance 649 kNm. Row 1 is also below 1.9 times the resistance of one M24 tension bolt: 1.9[0.9×800×353/1.25]/1000 = 386.323 kN, so the additional elastic row-force restriction of §6.2.7.2(9) is not activated by a row exceeding that threshold. Supplied upstream row capacities already include the associated bolts and T-stub action; they are retained rather than recalculated.

[p3457] Supplied supplementary plate weld detail

[p3458] For the 15 mm fillet-leg portions, a = 15/√2 = 10.607 mm [BS EN 1993-1-8 §4.5.2]. The simplified weld strength is fvw,d = fu/(√3βwγM2) = 410/(√3×0.85×1.25) = 222.789 MPa [§4.5.3.3, Eq. (4.4)]. The notional shear allocated to the added effective web area is ΔV = 0.9fy,c(bs twc)/√3 = 0.9(265)(200×12.8)/√3 = 352.507 kN. Allowing the conservative start/end deduction gives Leff = 200 − 2a = 178.787 mm [§4.5.1]. A single short horizontal weld resistance is Fw,Rd = aLeff fvw,d = 10.607(178.787)(222.789)/1000 = 422.480 kN > 352.507 kN: pass. Its stress is 352507/(178.787×10.607) = 185.890 MPa < 222.789 MPa. The other horizontal edge is not added to this resistance; each end transfer is checked separately.

[p3459] For a conservative force-transfer test at a vertical infill edge, use the actual-area elastic share ts/(twc + ts) = 15/(12.8 + 15) = 0.539568, giving Fs = 0.539568(871.945) = 470.474 kN. This exceeds the one-third allocation implicit in the credited component thickness 1.5twc and provides a stronger weld test. Take that complete compression-zone plate force over Lc = 248 mm on one edge, q⊥ = 470474/248 = 1897.073 N/mm, and the entire additional panel shear on the same edge, q∥ = 352507/725 = 486.216 N/mm. Even treating this infill as a 10.607 mm fillet for strength, σ⊥ = τ⊥ = q⊥/(√2a) = 126.472 MPa and τ∥ = q∥/a = 45.841 MPa. Therefore √[σ⊥² + 3(τ⊥² + τ∥²)] = 265.112 MPa < fu/(βwγM2) = 385.882 MPa and σ⊥ = 126.472 < 0.9fu/γM2 = 295.2 MPa [§4.5.3.2, Eq. (4.1)]. The row-1 local transverse plate share 377(0.539568) = 203.417 kN over 233 mm is less onerous than this compression-zone envelope. The leg sizes therefore have adequate nominal strength for the credited plate forces; this does not cure the plate coverage deficiency or establish full penetration from a leg-size label.

[p3460] Conservative resistance without supplementary plate strength credit

[p3461] A defensible lower-bound component assessment retains the supplied upstream flange/end-plate/beam-web values but uses the original web alone. Avc = 3772.30 mm² and tw = 12.8 mm give Vwp,Rd = 0.9(265)(3772.30)/√3 = 519.438 kN [Eq. (6.7)]. With the same supplied widths and ω = [1 + 1.3(b×12.8/3772.30)²]^−1/2, the web tension resistances for rows/groups 1, 2, 3, 1+2, 1+2+3, 2+3 are respectively 587.035, 600.541, 600.541, 691.813, 747.658 and 684.553 kN [Table 6.3; Eq. (6.15)]. Compression has ω = 0.721582, λ̄p = 0.5765 < 0.72 and Fc,wc,Rd = 0.721582(248)(12.8)(265)/1000 = 607.006 kN [Eq. (6.9)]. Panel shear remains the common cap.

[p3462] The feasible force allocation is F1 = 377 kN, F2 = 519.438 − 377 = 142.438 kN, F3 = 0. It meets both the individual and all group constraints, including the reduced web group values. Thus Mj,Rd,lower = 377(0.5653) + 142.438(0.4653) = 279.395 kNm [Eq. (6.25)]. This is a conservative resistance within the supplied component model, without relying on the inadequately defined supplementary-plate engagement.

[p3463] Conclusion: the fully engaged supplemented model gives 427.671 kNm, governed by column-web panel shear, and the specified weld leg sizes have adequate nominal strength. The fixed 725 mm plate cannot satisfy the 805.8 mm isolated-row-to-compression effective-zone coverage derived above; the exact 200 mm breadth is also 0.3 mm below the tabulated toe spacing before considering infill engagement. Accordingly, 427.671 kNm cannot be certified for the fixed detail from the information provided. The original-web model supports a conservative 279.395 kNm component resistance. The actual enhanced resistance requires a justified limited-effective-zone model and plate position/engagement details; no design demand is supplied, so no demand/capacity verdict is given.

[p3464] Sources for these three calculations

[p3465] BS EN 1993-1-8:2005, incorporating first-generation corrigenda, normative joint equations and tables: https://www.phd.eng.br/wp-content/uploads/2015/12/en.1993.1.8.2005-1.pdf . An alternative searchable normative text is https://studylib.net/doc/26148084/bs-en-1993-1-8-2005 .

[p3466] SCI P363, Steel Building Design Data, 2015 reprint, section-property tables B-4/B-5 and B-8/B-9, explanatory notes §5.1–5.2 and bolt tables: https://steelconstruction.info/upload/Wiki-Files/b/b7/SCI_P363.pdf .

[p3467] SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, generic §2.5 Steps 6A–6C, printed pp.29–34, and §3 splice design guidance: https://www.steelconstruction.info/images/5/5d/SCI_P398.pdf . Only normative rules, standard property tables and the generic design guidance form the calculation basis; no case-specific worked solution is used.

[p3468] Original batch context and references

[p3469] Original batch 1

[p3470] Cases C001, C005, C007, C009, C011, C012, C013, C014, C015, C017

[p3471] Logic_Batch_01_Answers.docx

[p3472] Ten worked solutions in English

[p3473] This document contains the first ten worked solutions, ordered by case number across the two supplied Logic Level task files. Each solution identifies the adopted verification route, the numerical calculations and the engineering conclusion. The calculations use first-generation Eurocodes, the relevant UK National Annexes and the SCI guidance identified below.

[p3474] Source task files: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx.

[p3475] Common calculation basis

[p3476] Section properties are taken consistently from SCI P363, 2015 reprint, Tables B-4/B-5 and B-8/B-9 [5]. Dimensions are in millimetres unless stated otherwise. Forces and moments marked as ULS design values are used directly, without applying load factors again.

[p3477] The common elastic constants and member resistance factors are [2, 7]:

[p3480] Steel strengths follow BS EN 1993-1-1 Section 3.2.1, UK NA.2.4 and BS EN 10025-2 [2, 7]. In particular, the S275 section with a 17.3 mm flange uses , and the S355 section with a 17.5 mm flange uses . The tying-specific factors are stated in C017.

[p3481] Classification and shear

[p3482] Use BS EN 1993-1-1 Table 5.2 [2], with:

[p3484] For a rolled I or H section carrying shear parallel to its web, Sections 6.2.6 and 6.2.8 give:

[p3486] The area is not less than , where  and  under the UK NA to BS EN 1993-1-5, NA.2.4. A separate shear-buckling resistance calculation is unnecessary where  [3, 12]. Where , bending resistance need not be reduced for shear.

[p3487] Compression buckling

[p3488] BS EN 1993-1-1 Sections 6.3.1.1 to 6.3.1.4 and Tables 6.1 and 6.2 [2] are used. For each flexural mode:

[p3493] For doubly symmetric sections, the independent torsional mode is checked using:

[p3495] The torsional reduction curve is selected in accordance with Section 6.3.1.4. Curve a has , curve b has  and curve c has .

[p3496] Lateral torsional buckling

[p3497] The adopted elastic critical moment is the SCI P360 Equation (2.13) form [6]:

[p3499] The resistance follows BS EN 1993-1-1 Section 6.3.2.3 and UK NA.2.17 [2, 6, 7]:

[p3504] Use  for Class 1 and 2 sections, and  for Class 3. The rolled-section parameters are  and . The optional enhancement through the  factor is conservatively omitted. UK NA.2.17 selects curve b for , curve c for  and curve d for .

[p3505] Combined compression and bending

[p3506] Where used, select Annex B Method 2, permitted by UK NA.2.21 [2]. Both member interaction expressions are checked:

[p3509] These are Equations (6.61) and (6.62). Class 1 and 2 sections use plastic moment properties, while Class 3 sections use elastic properties. Each case states its moment factors, restraint interpretation and selected interaction branches.

[p3510] References

[p3511] [1] BS EN 1990:2002+A1:2005 and UK National Annex. Basis of structural design. Equation (6.10), UK NA.2.2.3.2 and Table NA.A1.2(B). The load-combination treatment is also presented in SCI P362 Section 2.3.3.

[p3512] [2] BS EN 1993-1-1:2005 and the relevant first-generation amendments and UK National Annex. Design of steel structures, general rules and rules for buildings. Section 3.2.1; Table 5.2; Sections 6.2.1 to 6.2.9 and 6.3.1 to 6.3.3; Tables 6.1, 6.2 and 6.7; Annex B Tables B.1 to B.3; UK NA.2.4, NA.2.15, NA.2.17, NA.2.18, NA.2.21 and NA.2.23.

[p3513] [3] BS EN 1993-1-5:2006 including corrigenda and UK National Annex. Plated structural elements. Sections 5.1, 6.2 to 6.6, 7.2 and 8; UK NA.2.4. Standard text.

[p3514] [4] BS EN 1993-1-8:2005 and UK National Annex. Design of joints. Tables 3.3 and 3.4; Section 4.5.3.3 and Table 4.1; Section 6.2.4 and Table 6.2, as adapted by SCI P358 for tying resistance.

[p3515] [5] SCI P363, 2015 reprint. Steel building design, design data, in accordance with Eurocodes and the UK National Annexes. Tables B-4/B-5 and B-8/B-9; explanatory note 9.1. Publication.

[p3516] [6] SCI P360, 2011. Stability of steel beams and columns, in accordance with Eurocodes and the UK National Annexes. Sections 2.2, 2.4 and 3.3; Equation (2.13). Publication.

[p3517] [7] SCI P362, 2009. Steel building design, concise Eurocodes. Sections 2.3.3, 6.2.6, 6.3.2, 6.3.4 and 7.2; Tables 3.1, 4.1, 6.4 to 6.6 and 7.1. Publication.

[p3518] [8] SCI P358, 2014 reprint. Joints in steel construction, simple joints to Eurocode 3. Section 4.5, Checks 11 to 14; Appendices A and B. Publication.

[p3519] [9] SCI NCCI SN048b EN GB. Verification of columns in simple construction, a simplified interaction criterion. Sections 1 and 2.2.5. Document.

[p3520] [10] SCI NCCI SN005a EN EU. Determination of moments on columns in simple construction. Section 2, nominal eccentricity and distribution of nominal moments in proportion to I/L.

[p3521] [11] BS EN ISO 4014 dimensional data for M20 hexagon bolts. Minimum width across points, 32.95 mm; associated ISO nut dimensional data as applicable. Manufacturer dimensional data.

[p3522] [12] SCI Advisory Desk Note 368, June 2012. Shear-buckling screening, the distinction between clear web depth and flat web depth, and UK use of eta equal to 1.0. Note.

[p3523] [13] SCI technical guidance, March 2018. Members subject to combined bending and compression. Guidance on combined-action classification and the use of gross area with elastic moduli for Class 3 member verification. Technical paper.

[p3524] Original batch 2

[p3525] Cases C019, C020, C022, C024, C025, C026, C027, C028, C029, C030

[p3526] Logic_Batch_02_Answers.docx

[p3527] Ten worked solutions in English

[p3528] This batch covers ten connection and column-base verifications. The numerical resistance checks generally satisfy the supplied actions. C025 and C026 have a 25 mm division plate that falls below the adopted 45 degree load-spread requirement of 25.7 mm; those bearing-splice details require correction or a separate justified plate analysis. The local qualifications for C027 and C030 are stated with their conclusions.

[p3529] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case numbers follow the combined ascending order used in Batch 1.

[p3530] Common calculation basis

[p3531] Use the first-generation Eurocodes and UK National Annexes. SCI P358, 2014 reprint, supplies the connection-specific models [3]. All stated design actions are used directly. Shear and accidental tying are separate design situations, as required by P358 Appendix A; their utilizations are not added together.

[p3532] Dimensions are in mm, stresses in N/mm², forces in kN and moments in kNm unless stated otherwise. Formula substitutions using N and mm are converted explicitly to kN or kNm. The resistance factors are:

[p3534] The first two factors and the net-section factor follow BS EN 1993-1-1 and UK NA.2.15 [2]; the bolt/weld factor follows BS EN 1993-1-8 Table 2.1 and its UK NA [1]. For accidental tying, use  from P358 Appendix A [3]. The symbols for the two different UK factors are distinguished here to avoid applying the bolt factor to a net-section check.

[p3535] For ordinary grade 8.8 bolts, take  MPa, , , and conservatively place the threads in every shear plane. P358 Section 2.2, its individual design checks and BS EN 1993-1-8 Table 3.4 [1, 3] give:

[p3537] Thus, for example, M24 shear is  N. Under tying, replace 1.25 by 1.10: M20 shear is 106.909 kN and M20 tension is 160.364 kN. Hole diameters and stress areas are also tabulated in P363 Note 11.1 and its bolt tables [4].

[p3538] Steel strengths follow BS EN 1993-1-1 Section 3.2.1 and UK NA.2.4, using the product-standard values [2, 4, 5]. S275 plate uses  MPa up to 16 mm, 265 MPa above 16 to 40 mm, and 255 MPa above 40 to 63 mm. S355 uses 355 MPa up to 16 mm and 345 MPa above 16 to 40 mm. Use  MPa for S275 and 470 MPa for S355, consistent with P358.

[p3539] Bearing and weld equations

[p3540] For the force direction under consideration, BS EN 1993-1-8 Table 3.4 [1] gives:

[p3544] Here  are parallel to the force;  are perpendicular. Omit a pitch term if there is no adjacent bolt in that direction. Where one minimum coefficient is applied to all bolts, the group result is conservative. For tying, use .

[p3545] Use the P358 nominal throat . BS EN 1993-1-8 Sections 4.5.1 to 4.5.3 and Table 4.1 [1] give:

[p3547] Take  for the S275 connection fittings, except where a larger conservative value is explicitly selected. The P358 full-strength weld rules are used where specified, with the applied-action calculation added where useful.

[p3548] Section properties

[p3549] P363 Tables B-4/B-5 and B-8/B-9 [4] give the following values. The task label 254 × 253 × 73 UKC in C025/C026 is interpreted as the 73 kg/m UKC listed as 254 × 254 × 73 in that property table; no bespoke 253 mm wide fabricated section is assumed.

[p3550] The clear straight depth of each 305 UKC web is 246.7 mm. For the 73 kg/m UKC, ,  and  mm³.

[p3551] References

[p3552] [1] BS EN 1993-1-8:2005, incorporating corrigenda, and UK National Annex. Design of joints. Table 2.1; Sections 3.4–3.8 and 3.10.2; Tables 3.3 and 3.4; Sections 4.5.1–4.5.3 and Table 4.1; Sections 6.2.2, 6.2.4, 6.2.5 and 6.2.7.1. Standard text.

[p3553] [2] BS EN 1993-1-1:2005 and the relevant first-generation amendments and UK National Annex. General rules and rules for buildings. Section 3.2.1; Table 5.2; Sections 6.2.3, 6.2.4, 6.2.6 and 6.3.1; UK NA.2.4 and NA.2.15. Shear-buckling screening also uses BS EN 1993-1-5:2006 Section 5.1 and UK NA.2.4, with eta equal to 1.0.

[p3554] [3] SCI P358, 2014 reprint. Joints in Steel Construction, Simple Joints to Eurocode 3. General design procedures only: Section 4.7, pp. 83–95; Section 5.5, pp. 113–135; Sections 6.5/6.6, pp. 175–196; Sections 6.7/6.8, pp. 197–207; Sections 7.2–7.5, pp. 237–244; Appendices A–C, pp. 277–280. The numbered checks cited in each case identify the adopted equations and branches. Publication.

[p3555] [4] SCI P363, reprinted March 2015. Steel Building Design, Design Data, in accordance with Eurocodes and the UK National Annexes. Tables B-4/B-5 and B-8/B-9 for UB/UC dimensions and properties; explanatory Notes 5.1, 5.2 and 11.1 for factors, material strengths and bolts. Publication.

[p3556] [5] BS EN 10025-2:2004, Table 7. Minimum mechanical properties of S275 and S355 rolled products, including thickness-dependent yield strengths. Values are used through BS EN 1993-1-1 Section 3.2.1 and its UK NA. SCI Blue Book material-strength explanation.

[p3557] [6] BS EN ISO 4014 dimensional data for ordinary M20 hexagon bolts, with corresponding nut dimensions. Nominal width across flats 30 mm and minimum width across points 32.95 mm are used for the conservative no-washer prying and punching dimensions. Manufacturer dimensional data.

[p3558] [7] BS EN 1992-1-1:2004 and UK National Annex. Sections 3.1.6 and 6.7; UK values alpha cc equal to 0.85 and gamma c equal to 1.5. The column-base application is reproduced in P358 Section 7.5, Check 1.

[p3559] [8] BS EN 1991-1-7:2006 and UK National Annex. Annex A.6, vertical tying of columns. The splice application and accidental resistance factor are given in SCI P358 Section 6.4, Section 6.5 Check 6, Section 6.6 Check 8 and Appendix A.

[p3560] Original batch 3

[p3561] Cases C031, C032, C033, C035, C038, C047, C048, C049, C050, C051

[p3562] Logic_Batch_03_Answers.docx

[p3563] Batch 3 Questions 21 to 30

[p3564] This batch gives ten English worked solutions for column bases, connection stiffeners and hollow section members. Each solution identifies the design method, develops the numerical checks and states the conditions attached to its conclusion. All dimensions and actions retain the values in the questions. Calculations use the first generation Eurocodes and the relevant UK National Annexes.

[p3565] The strength checks developed below pass under the stated interpretations. The three base plate checks depend on the bedding and anchor hole arrangements described in their solutions. C038 establishes the required panel shear resistance; the horizontal part of the Morris stiffener also needs the bolt row force allocation and the flange termination detail identified there.

[p3566] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case numbers follow the supplied sequence and are not consecutive integers.

[p3567] Common design basis

[p3568] Standards and material values

[p3569] References [1] to [9] are listed at the end. Apply BS EN 1993-1-1, Section 6, with its UK NA [1], using . For welds use BS EN 1993-1-8, Sections 2.2 and 4.5 [2], with . Elastic properties are  and  N/mm² [1, Section 3.2.6]. Units are mm, N and N/mm² unless a conversion to kN or kNm is shown. Reported rounding does not replace the unrounded values used in subsequent calculations.

[p3570] Use thickness dependent yield strengths from the product standards, as required by the UK NA to [1, Section 3.2.1] and explained in SCI P363 [3, Note 5.1]. In particular, S275 plate has  N/mm² at 20 mm and  N/mm² at 90 mm. The 44.1 mm S355 flange in C031 has  N/mm². The 20.5 mm S275 column flange in C035 and the 16.2 mm S275 flange in C038 have  N/mm². S355 hollow sections up to 16 mm use  N/mm². The adopted S275 ultimate strength for weld checks is  N/mm² [3, Note 5.1; 7, Table 7].

[p3571] Hollow section properties

[p3572] The following are property table inputs, rather than precomputed case resistances [3, Tables B-20 and B-26]. The 200 by 100 by 10 RHS used in C032 has  mm² from Table B-24. The manufacturing route in that question is unspecified; adopt the hot finished geometry for that local base check. Radii of gyration used below are recalculated from the tabulated rounded  and , so every buckling calculation is internally reproducible.

[p3573] For SHS, the properties about both principal axes are equal. For the RHS beam,  mm³,  mm³ and  mm³ [3, Table B-26]. Hollow section flat widths for classification are  and  [3, property table notes].

[p3574] Base plate model

[p3575] C031 to C033 use SCI P358 Section 7.5, Checks 1 to 4 [4], supported by [2, Sections 6.2.2 and 6.2.5]. Compression passes directly through the fitted column end into the plate; the welds transfer the specified horizontal shear. No overturning moment is supplied or introduced.

[p3576] For C30 concrete, the UK values are  and  [6, Sections 2.4.2.4 and 3.1.6 and UK NA]. With the supplied  and :

[p3579] The effective width projection permitted by a plate of thickness  is [4, Check 3]:

[p3581] Required and available areas are checked separately; the entire plan area is not automatically effective. For holding down bolts, adopt the P358 Section 7.2 recommendation of 6 mm hole clearance. Anchor coordinates selected below are explicit detailing assumptions where the question supplies none.

[p3582] Adopt sand cement mortar beneath the plate. The friction coefficient is  [2, Section 6.2.2(6)]. On this load path, friction resists the specified horizontal action and the anchors have no design shear or uplift demand from those actions. Their grade and diameter alone do not establish embedment or concrete breakout resistance. Erection forces, foundation reinforcement and overall foundation capacity remain separate design matters.

[p3583] The supplied bearing factors require suitable foundation geometry and grout. P358 Check 1 associates  with foundation depth at least half the larger plate dimension and concrete edge distances at least one quarter of that dimension. For , grout below 50 mm thickness must also be thinner than 0.2 times both plate dimensions and have compressive strength at least  N/mm²; thicker grout requires at least  N/mm² [2, Section 6.2.5(7); 4, Check 1]. These are conditions of using the supplied factors.

[p3584] Flexural buckling calculation

[p3585] For the hollow section member checks, use [1, Sections 6.3.1.2 and 6.3.1.3, Equations 6.49 to 6.51]:

[p3589] Hot finished S355 hollow sections use curve a, , about either axis [1, Tables 6.1 and 6.2]. Compression stiffeners use curve c, , where a reduction is required [5, Section 2.5 Step 6B]. The explicit substitutions appear in each solution.

[p3590] References

[p3591] [1] BS EN 1993-1-1 2005 including applicable first generation amendments and corrigenda and UK National Annex. Sections 3.2.1, 3.2.6, 5.5, 6.2.4 to 6.2.10 and 6.3.1 to 6.3.3; Tables 5.2 and 6.1 to 6.4; Annex B Tables B.1 and B.3. UK NA partial factors and material strength provisions apply. Standard text.

[p3592] [2] BS EN 1993-1-8 2005 incorporating corrigenda and UK National Annex. Section 2.2; Table 3.3; Sections 4.5.1 and 4.5.3.3; Table 4.1; Sections 6.2.2, 6.2.5 and 6.2.7.2. Standard text.

[p3593] [3] SCI P363 Steel Building Design Design Data reprinted March 2015. Property Tables B-4, B-8, B-9, B-20, B-24 and B-26; explanatory Notes 3.3, 5.1, 6.1, 8.2.2, 9.2 and 10. General rules and property tables are used for the independent calculations. Publication.

[p3594] [4] SCI P358 Joints in Steel Construction Simple Joints to Eurocode 3 2014 reprint. Sections 7.2 and 7.5; general base plate design procedures, Checks 1 to 4, printed pages 241 to 244. Publication.

[p3595] [5] SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3 2013. Section 2.5 Steps 4, 6A, 6B and 6D; general design procedures for connection moment, full depth compression stiffeners and diagonal stiffeners, particularly printed pages 29 to 36. Publication.

[p3596] [6] BS EN 1992-1-1 2004 and UK National Annex. Sections 2.4.2.4, 3.1.6 and 6.7, for concrete factors and concentrated bearing. The base plate application and UK values are also set out in P358 Section 7.5 Check 1.

[p3597] [7] BS EN 10025-2 2004 Table 7 and BS EN 10210-1 2006. Product material strengths, applied through BS EN 1993-1-1 Section 3.2.1 and its UK NA; SCI P363 Note 5.1 records the adopted thickness dependent strength basis.

[p3598] [8] BS EN 1990 2002 including first generation amendments and UK National Annex. Sections 6.4.3.2 and 6.5.3, Equation 6.10 and UK NA Table NA.A1.2(B), for persistent ULS and characteristic SLS combinations. The L over 360 limit in C048 is supplied by the question.

[p3599] [9] SCI NCCI SN003b EN EU Elastic critical moment for lateral torsional buckling. Section 2 Equation 1 and Section 3 Table 3.2, for doubly symmetric members and the simply supported transverse load coefficients. Guidance.

[p3600] Shear buckling applicability also uses BS EN 1993-1-5 2006 Section 5.1, with the conservative  explicitly stated in the relevant calculations. Standard text.

[p3601] Original batch 4

[p3602] Cases C052, C054, C057, C058, C059, C061, C062, C063, C064, C065

[p3603] Logic_Batch_04_Answers.docx

[p3604] Logic Batch 4 Questions 31 to 40

[p3605] This document gives independent English worked solutions for the next ten questions in the supplied sequence. It covers simple columns, torsion and warping in beams, frame sway stability, a tension connection and high strength steel members. Each solution states its method, numerical checks and engineering conclusion.

[p3606] C058 passes the developed strength checks but exceeds the adopted SCI advisory twist limit. C065 passes for the storey between the two beam levels, but the same section fails below the lower level. The other conclusions include the connection, loading or serviceability conditions identified in the relevant solution. These conditions are part of the answers.

[p3607] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case identifiers retain the supplied order. No case specific worked answer has been used.

[p3608] Common design basis

[p3609] Standards and units

[p3610] References [1] to [15] are listed at the end. Use the first generation Eurocodes and relevant UK National Annexes. Unless a value is already supplied at ULS, permanent building loads use  under BS EN 1990 Expression 6.10 [4]. C054 instead uses its expressly prescribed Expression 6.10b. Serviceability calculations use characteristic loads with action factors 1.0.

[p3611] The UK resistance factors are  [1, 6.1 and UK NA] and  for bolts, welds and net section rupture [1, 6.2.3; 2, 2.2 and UK NA]. Use  and  N/mm² [1, 3.2.6]. Calculations use mm, N and N/mm² internally; reported forces and moments are converted to kN and kNm. Subsequent calculations retain unrounded values.

[p3612] Thickness dependent yield strengths follow the product standards, as required by the UK NA to [1, 3.2.1] and [3, Note 5.1]. Adopt  for the S355 hollow sections, 275 for the 14.2 mm S275 flange in C058, and conservatively 265 throughout the 17.4 mm S275 UB and 16.5 mm S275 channel in C059 and C061. The 40 mm S355 connection plate uses  and  N/mm² [11, Tables 7 and 8]. The 23.8 mm S460M flange uses  N/mm² [12, Table 4].

[p3613] Flexural and lateral torsional buckling

[p3614] For compression members, [1, 6.3.1.2 and 6.3.1.3, Equations 6.49 to 6.51] gives:

[p3618] For the fork supported beams, take  and use the elastic critical moment expression in [3, Note 8.1; 8, Section 2]:

[p3620] Here  is positive for a destabilizing load above the shear centre. For a UDL, select  and  [8, Table 3.1, fork supports and free warping]. For RHS take , which neglects beneficial warping stiffness. For the channel, symmetry about its horizontal axis makes the additional Wagner asymmetry term zero; the applied transverse eccentricity is treated separately as torsion. C059 uses the supplied  kNm instead of recomputing it.

[p3621] Use elastic bending resistances for all torsion beam checks, even where the section is Class 1. Thus  and . This avoids relying on plastic redistribution in the torsion analysis.

[p3623] For RHS and channels, use the conservative general curve d, , under [1, 6.3.2.2, Tables 6.3 and 6.4]:

[p3626] For the rolled UC and UB, use [1, 6.3.2.3 and UK NA], with , , curve b for  and curve c for :

[p3629] Omit the optional beneficial moment distribution modification to ; this is conservative.

[p3630] Elastic torsion and combined resistance

[p3631] Use Vlasov elastic torsion with twist prevented and warping free at the supports [5, Sections 2.1 to 2.4 and Appendix C]. With twist , bimoment , warping torque  and St Venant torque :

[p3634] For RHS use the tabulated torsional modulus : . At any section, conservatively add the absolute direct stresses and the absolute shear stresses before checking [1, 6.2.1(5), Equation 6.1]:

[p3636] Include the minor axis component , in addition to any applied horizontal bending [5, 3.1 and 3.2]. For an I section, write the bimoment as an equivalent flange moment  and take the elastic flange resistance conservatively as . The member interaction from [5, 3.2; 7, Annex A] is used with conservative  and :

[p3639] For the channel use its actual maximum warping stress in an elastic envelope, with coefficient 1.0 on the warping term, as explained in C061. This is a conservative engineering extension of the elastic stress and stability checks, not a quoted channel specific Eurocode equation.

[p3640] Loads at the bottom flange have a stabilizing effect which may be ignored. Loads above the shear centre require allowance for increased eccentricity [5, 3.3]. The solutions below include this explicitly.

[p3641] Serviceability criteria

[p3642] For the masonry lintels, adopt  for vertical displacement and 2° for twist as stated assessment screens. The former is an engineering selection; the latter is advisory guidance in [5, 3.4.1]. Neither is a universal Eurocode masonry criterion. Wall stiffness, finishes, lateral restraint and movement tolerances must determine the project acceptance criteria. C059 instead uses the crane runway limits in [7, Tables 7.1 and 7.2].

[p3643] References

[p3644] [1] BS EN 1993-1-1:2005, including the first generation amendments and corrigenda, and its UK National Annex. Sections 3.2, 5.2, 5.3, 5.5, 6.2 and 6.3; Tables 3.1, 5.2, 6.1 to 6.5; Annex B.

[p3645] [2] BS EN 1993-1-8:2005 and its UK National Annex. Sections 2.2, 3.4 to 3.10, 4.5 and 4.11; Tables 3.2 to 3.4 and 4.1. Bolted and welded connection resistance.

[p3646] [3] SCI P363 Steel Building Design Design Data, 2015 reprint. Notes 5.1, 6 and 8; property Tables B-4 to B-9, B-20, B-24, B-26 and B-42 to B-43. Geometric properties, section masses and member design background. Publication.

[p3647] [4] BS EN 1990:2002 and its UK National Annex. Sections 6.4 and 6.5, Expressions 6.10 and 6.10b, Annex A1 and UK NA Tables NA.A1.1 and NA.A1.2(B). Action combinations and partial factors.

[p3648] [5] SCI P385 Design of Steel Beams in Torsion, 2011. Sections 2, 3 and 4; Appendix A property Tables A.1 to A.3; Appendices B and C theory and formulae. Only general guidance and property data were used. Publication.

[p3649] [6] Access Steel SN048b NCCI Verification of Columns in Simple Construction A Simplified Interaction Criterion. Sections 1 and 2.2, including the pin ended applicability condition. NCCI. The simple construction concept is the one supplied in C052 with reference to SN020.

[p3650] [7] BS EN 1993-6:2007 and its UK National Annex. Sections 6.3, 6.5, 7.3, 7.4 and 9; Tables 7.1 and 7.2; Annex A. Crane supporting structures.

[p3651] [8] Access Steel SN003b NCCI Elastic Critical Moment for Lateral Torsional Buckling. Section 2 and Table 3.1. Elastic critical moment and load height coefficients for fork supported members.

[p3652] [9] BS EN 1991-3:2006 and its UK National Annex. Annex A, Table A.1 and Section A.3. Actions induced by cranes, ULS action factors and SLS factors.

[p3653] [10] BS EN 1993-1-5:2006 and its UK National Annex. Section 6, Figure 6.1, Equations 6.1 to 6.10; Section 7.2, Equation 7.2. Web resistance to transverse forces and interaction with bending.

[p3654] [11] BS EN 10025-2, first generation Eurocode compatible material specification, Tables 7 and 8. Thickness dependent strengths for S275 and S355. BS EN 10219-2, Annex A, cold formed rounded corner hollow section geometry. BS EN 1090-2, normal round hole clearance table. The applicable product certificate and execution specification must confirm the adopted material and hole values.

[p3655] [12] BS EN 10025-4, Table 4. Thickness dependent yield strength for S460M products, including 440 N/mm² for thickness over 16 mm and up to 40 mm.

[p3656] [13] D Brown, Columns in Simple Design According to the Eurocodes, New Steel Construction, May 2012, general guidance on nominal reaction eccentricities and equal distribution when the stiffness ratio is within 1.5. Technical article. Only its general rules were used.

[p3657] [14] BS EN 1993-1-12:2007 and its UK National Annex. Additional rules for extension of EN 1993 to steel grades up to S700, including material requirements and restrictions on plastic global analysis.

[p3658] [15] SCI P432 High Strength Steel Design and Execution Guide, 2020. Sections 5.3 and 5.4, particularly Table 5.2, buckling curves for grades S460 to S700. Only general member design guidance was used. Publication.

[p3659] Original batch 5

[p3660] Cases C075, C076, C078, C085, C086, C088, C091, C094, C095, C096

[p3661] Logic_Batch_05_Answers.docx

[p3662] Logic Batch 5 Questions 41 to 50

[p3663] This final batch gives independent English worked solutions for the remaining ten Logic questions. Each answer identifies the design route, numerical calculations, code selections and engineering conclusion. Additional assumptions are distinguished from supplied data.

[p3664] C078 does not pass the selected compression and bending interaction method. C094 has a calculated bolt-group resistance of 251.2 kN, with qualifications concerning the gusset edge distances and the two-row one-leg angle connection. These qualifications form part of the answers.

[p3665] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case identifiers retain the supplied sequence. Calculations use general standards, design recommendations and property tables.

[p3666] Common design basis

[p3667] Editions and factors

[p3668] References [1]–[10] are listed at the end. C075–C078 use EN 1993-1-3:2006 [2], including its corrigendum, and EN 1993-1-5 [3] for local plate buckling. Use the supplied core thickness, basic yield strength and resistance factors; no cold-forming strength enhancement is claimed.

[p3669] C085–C088 use first-generation EN 1993-1-1 [1] and EN 1993-1-8 [4], with recommended factors ,  [1, 6.1; 4, 2.2]. C085 uses S235 with ,  N/mm². C086 selects the product-standard strength route of [1, 3.2.1(1)a]: S355 at 21.5 mm flange thickness uses  N/mm² [8, Table 7]. C088 uses S275 with  N/mm². Use ,  N/mm² for these carbon steel calculations.

[p3670] C091–C096 retain the Design Manual for Structural Stainless Steel Third Edition, 2006, Part I [5], including its equation numbering. Select ,  [5, Table 2.1], , ,  N/mm² [5, 3.2.4]. Use annealed grade 1.4401 with , , and hot-rolled grade 1.4462 with ,  N/mm², conservatively taking the plate category in [5, Table 3.1]. No fabrication-induced strength increase is used.

[p3671] Internal units are N, mm and N/mm². Stated design actions are already factored. Reported results use kN and kNm; calculations retain unrounded values.

[p3672] Cold-formed effective-section procedure

[p3673] Adopt the sharp-intersection approximation with explicit corner corrections permitted by [2, 5.1(4)–(5), Equations 5.1a–d]. Define , , . For four 90° corners:

[p3676] The actual rounded midpoint widths [2, Figure 5.1] are also reported: , , , . The larger intersection widths are used consistently for plate slenderness and effective assembly. This conservatively forgoes the shorter rounded plate widths while retaining the prescribed corner-property correction.

[p3677] Take  horizontally from the web toward the lips,  vertically from mid-depth. Web and flange midlines are  and ; lips are at . For retained strip area :

[p3680] Also . Include strip self-inertias and then apply the corner factors above.

[p3681] For , . Local buckling uses [3, 4.4, Tables 4.1–4.2]:

[p3683] An internal plate has  below ; otherwise . For uniform flange compression select , , and .

[p3684] For the single lip [2, Equations 5.13a–c], ; select  when , otherwise . Its outstand reduction is 1 below 0.748 and  above it.

[p3685] The edge stiffener comprises  and . Calculate its area , horizontal centroidal inertia  and centroid distance  from the web, including its one-corner factors with . Then [2, Equations 5.10b and 5.15]:

[p3687] Use  in bending, 1 for equal flanges in compression. From [2, Equations 5.12a–d],  and:

[p3688] For , use . For , use . For , use .

[p3689] Apply  to the lip and adjacent flange strip, retaining  beside the web. This is the first-pass method; no benefit is taken from the optional stiffener refinement in [2, 5.5.3.2(9)–(10)]. Web stress gradients are iterated separately.

[p3690] Carbon steel member stability

[p3691] For compression [1, 6.3.1.1–6.3.1.3], use effective area for Class 4 strength and gross stiffness for critical loads:

[p3695] Double symmetry uncouples torsional and flexural buckling. Use [2, Equations 6.33–6.34]:

[p3697] References

[p3698] [1] EN 1993-1-1:2005, first-generation general rules and rules for buildings. Sections 3.2, 5.2–5.5, 6.2–6.3; Tables 5.2 and 6.1–6.4. Recommended resistance factors are explicitly selected where no National Annex is supplied.

[p3699] [2] EN 1993-1-3:2006, including AC:2009, cold-formed members and sheeting. Sections 5.1–5.5, 6.1–6.2; Table 6.3. Standard copy.

[p3700] [3] EN 1993-1-5:2006, plated structural elements. Sections 3.1–3.3, 4.4, 5.1 and 8; Tables 3.1, 4.1–4.2. Used for local plate buckling and general shear-lag/flange-induced buckling rules referenced by the stainless manual.

[p3701] [3d] prEN 1993-1-5:2004, designated draft edition for C096. Equations 4.14, 6.14 and Section 7.2, Equation 7.2: . The requested draft interaction is retained.

[p3702] [4] EN 1993-1-8:2005, design of joints. Sections 2.2, 3.4–3.10, 4.5, 4.11, 4.13; Tables 3.3, 3.4, 3.8 and 4.1. Bolt, weld, net-section and block-tearing rules.

[p3703] [5] Design Manual for Structural Stainless Steel Third Edition, Euro Inox and SCI, 2006, Part I Recommendations. Tables 2.1, 3.1, 3.3, 4.1–4.4, 5.1, 6.1; Sections 3.2.4, 4.4, 4.6–4.7, 5.3–5.4, 6.2–6.4. Manual equation numbers refer to this edition. Third Edition. The general recommendations, rather than Part II worked examples, form the design basis.

[p3704] [6] Access Steel SN003b NCCI Elastic Critical Moment for Lateral Torsional Buckling, Sections 1–2 and Table 3.2. General elastic theory, load-height treatment and fork-supported UDL coefficients. Guidance.

[p3705] [7] SCI P363 Steel Building Design Design Data, 2015 reprint, equal-angle geometric property table B-47. Property tables.

[p3706] [8] EN 10025-2, Tables 7–8, thickness-dependent S235, S275 and S355 strengths, used through EN 1993-1-1, 3.2.1(1)a.

[p3707] [9] ISO 898-1, M16 coarse-thread nominal tensile stress area 157 mm²; EN ISO 3506-1, austenitic stainless fastener property class 50. Stainless strengths and shear coefficient also follow the manual’s Table 3.3 and Equation 6.9.

[p3708] [10] ArcelorMittal section properties, HE 340 B and IPE 450 rows. Dimensions, area, inertias, torsion, warping and plastic modulus. Catalogue; IPE property table.

[p3709] New24 batch 1

[p3710] Cases C002, C040, C087, C089, C101, C102, C103, C104, C093, C105

[p3711] gptNew24_Logic_Batch_01_Answers.docx

[p3712] New Logic Prompts Batch 1 Questions 1 to 10

[p3713] Source tasks: ACC_New24_Logic_Level_Task_Prompts.docx

[p3714] Dimensions are in mm, forces in kN, moments in kNm and stresses in N/mm² unless indicated otherwise. Calculations retain unrounded values; displayed results are rounded. The original case identifiers and order are retained.

[p3715] The carbon-steel assessments use first-generation Eurocodes. British National Annex values apply where the task requires them; EN recommended values apply to C087 and C089. Stainless steel calculations follow the 2006 third edition of the Design Manual for Structural Stainless Steel, Part I. Assumptions affecting a particular conclusion are stated with that calculation.

[p3716] Reference register

[p3717] The clause and table references within each case identify the provisions used in that calculation. Supporting sources are listed here for document access.

[p3718] BS EN 1993-1-1:2005, including first-generation corrigenda, and its UK National Annex. Sections 3.2, 5.2, 5.5, 6.1–6.3; Tables 5.2, 6.1–6.6; Annex B.

[p3719] BS EN 1993-1-5:2006. Sections 4.4 and 5; Table 4.1, effective widths and shear buckling.

[p3720] BS EN 1993-1-8:2005, including corrigenda, and its UK National Annex. Sections 3.6, 4.5 and 6.2; Tables 3.3–3.4, 4.1, 6.2, 6.6–6.7.

[p3721] BS EN 1992-1-1:2004 and its UK National Annex. Sections 3.1.6 and 6.7, concrete strength and local bearing.

[p3722] BS EN 10025-2:2004. Thickness-dependent strengths and Charpy impact requirements; strength data reproduced in SCI P362, Table 4.1. BS EN ISO 898-1, bolt strength classes; metric-thread tensile stress-area data for M24, As = 353 mm².

[p3723] SCI P363, Steel Building Design Design Data. Universal-beam and universal-column dimension/property tables. SCI publication.

[p3724] SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3. Section 5 design procedures, Checks 6–7, pp. 125–126; Section 7.5, Checks 1–4, pp. 241–244.

[p3725] NCCI SN003b-EN-EU, Elastic critical moment for lateral torsional buckling. Sections 1–3, Eqs. (1)–(4), Tables 3.1–3.2. NCCI document.

[p3726] ArcelorMittal Orange Book, parallel-flange IPE section-property table, IPE 360 and IPE 400 rows. Manufacturer table.

[p3727] Euro Inox and SCI, Design Manual for Structural Stainless Steel, third edition, 2006, Part I Recommendations. Tables 2.1, 3.1, 4.2–4.4, 5.1; Sections 4.4, 4.7, 5.3–5.5, 6.4 and 8; Appendix B. Third-edition manual.

[p3728] EN 1993-1-9:2005, Sections 3–8, Tables 3.1, 4.2 and 8.7, Annex A. Standard text.

[p3729] BS EN 1993-1-10:2005 and UK National Annex; PD 6695-1-10:2009, 2.2, Tables 2–3. Original building thickness limits reproduced in SCI P362, Table 4.4, with UK rolled-section LTB choices in 6.3.2.3. SCI P362.

[p3730] SCI ED007, Selection of steel sub-grade in accordance with the Eurocodes, 2012. General guidance and typical-detail classifications, Sections 2–4; Appendix B. SCI guidance.

[p3731] New24 batch 2

[p3732] Cases C106, C016, C046, C066, C107, C097, C055, C008, C006, C080

[p3733] gptNew24_Logic_Batch_02_Answers.docx

[p3734] New Logic Prompts Batch 2 Questions 11 to 20

[p3735] Source tasks: ACC_New24_Logic_Level_Task_Prompts.docx

[p3736] These independent solutions retain the supplied case order, dimensions, loads and analysis presets. The main results are stated at the end of each assessment. In particular, C106 distinguishes a successful bearing check from a conservative plate model that does not demonstrate the required tying resistance; C066 distinguishes girder resistance from the unspecified support-stiffener detail.

[p3737] Unless otherwise stated, dimensions are in mm, forces in kN, moments in kNm and stresses in N/mm². Values shown are rounded after calculation. Carbon-steel calculations use first-generation Eurocodes. British National Annex values apply where requested. EN recommended values apply to C066 and C080. The stainless steel assessments use the 2006 third edition of the Design Manual for Structural Stainless Steel, Part I, abbreviated below as the stainless manual.

[p3738] For British carbon-steel member checks, use  and  for member net-section fracture [BS EN 1993-1-1, 6.1; UK NA.2.15]. For bolts, bearing and welds, use  [BS EN 1993-1-8, Table 2.1; UK NA]. The distinction matters: the end-plate guidance explicitly uses 1.1 for net shear and block tearing. Where stated, the more conservative joint value 1.25 is used for a tee block-tearing check. Material strengths for British sections follow the product-thickness basis in SCI P362, Table 4.1, as permitted by the UK NA to BS EN 1993-1-1, NA.2.4. Stainless manual Table 2.1 gives  and .

[p3739] References

[p3740] BS EN 1990:2002+A1:2005 and UK National Annex. Fundamental, accidental and characteristic serviceability combinations; equations (6.10), (6.10a), (6.10b), 6.4.3.3 and 6.5.3; UK Tables NA.A1.1 and NA.A1.2(B).

[p3741] BS EN 1991-1-1:2002 and UK National Annex, 6.3.4, category H roofs. BS EN 1991-1-3, alternative snow loading. BS EN 1991-1-7:2006, Annex A.6, vertical tying.

[p3742] BS EN 1993-1-1:2005 and UK National Annex. Material properties, classification, cross-section resistance and buckling; Tables 3.1, 5.2, 6.1–6.5; UK NA.2.4, NA.2.15, NA.2.17 and NA.2.18.

[p3743] EN 1993-1-5:2006. Sections 3–5 and 7–9, Table 5.1 and Annex A.3: shear lag, plate buckling, shear resistance, flange-induced buckling and stiffeners.

[p3744] BS EN 1993-1-8:2005 and UK National Annex. Tables 2.1, 3.3, 3.4 and 4.1; 3.10.2, 4.5, 4.10 and 6.2.7.1. BS EN ISO 898-1 and metric coarse-thread stress-area tables, M20 class 8.8 bolts, As 245 mm².

[p3745] SCI P363, Steel Building Design Design Data, 2009, rolled UKB, UKC and UKT and hot-finished SHS property tables. SCI P362, Steel Building Design Concise Eurocodes, Table 4.1, British material-strength basis.

[p3746] SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014. General design procedures only: Section 4.5, printed pp. 13–25, and Sections 6.4–6.5, column bearing splices and structural integrity. Case-specific worked solutions were not used.

[p3747] BS EN 1993-1-10:2005 and UK National Annex; PD 6695-1-10:2009, 2.2, Table 2. SCI ED007, Selection of steel sub-grade in accordance with the Eurocodes, 2012, general toughness guidance and Appendix A internal-environment thickness table. BS EN 10210-1:2006, S355J2H designation and impact requirements.

[p3748] Design Manual for Structural Stainless Steel, third edition, 2006, Part I Recommendations. Tables 2.1, 3.1, 4.2, 4.4, 5.1, 7.1, 7.3 and C.1; Sections 4.4, 4.7, 5.3–5.5 and 7; Appendices B and C. The fourth edition and Part II worked examples were not used.

[p3749] Access Steel NCCI SN003b, Elastic critical moment for lateral torsional buckling, general fork-supported critical-moment expression and UDL coefficient. BCSA Handbook of Structural Steelwork Eurocode Edition, Section 3.2, reproduces the UK modified LTB procedure and kc relation.

[p3750] EN 1991-1-2:2002, 3.2.1, standard fire and heat transfer. EN 1993-1-2:2005, Table 3.1, 3.4.1.2, 4.2.2, 4.2.3.2 and 4.2.5: fire resistance and unprotected/protected temperature equations. Public standard copy: https://phd.eng.br/wp-content/uploads/2015/12/en.1993.1.2.2005.pdf.

[p3751] ECCS Technical Committee 3, No 89, Fire Resistance of Steel Structures, general Sections 4–6, heat-storage correction and nomogram. https://people.fsv.cvut.cz/~wald/edu/134OK33-pozar/ECCS_No_89_Fire_resitance_of_St_Struct.pdf.

[p3752] ArcelorMittal Orange Book, HE section dimensions and properties, HE 340 B row. https://orangebook.arcelormittal.com/node/16.

[p3753] New24 batch 3

[p3754] Cases C003, C090, C079, C108

[p3755] gptNew24_Logic_Batch_03_Answers.docx

[p3756] New Logic Prompts Batch 3 Questions 21 to 24

[p3757] Source tasks: ACC_New24_Logic_Level_Task_Prompts.docx

[p3758] This final batch completes the 24 questions in the new logic file. Each solution states the model, code selections, numerical development and conclusion. C003 distinguishes the supplied software response points from a slightly higher independently reconciled load. C090 passes the non-sway member check; C079 requires 15 mm total board thickness on the specified thermal model. C108 passes the supplied ULS and separate minimum-resistance checks; numerical tying verification is excluded as requested.

[p3759] Unless indicated otherwise, dimensions are in mm, forces in kN, moments in kNm and stresses in N/mm². Calculations retain unrounded values internally. The original case identifiers and order are preserved. British National Annex values apply to C003 and C108. EN recommended values apply to C090 and C079, where no National Annex is specified. These are independent calculations using the general standards, design procedures and section tables identified with each check.

[p3760] References

[p3761] EN 1993-1-1:2005, Design of steel structures, General rules and rules for buildings, including the British National Annex where specified. Relevant provisions: 3.2, 5.3.3, Table 5.2, 6.2.1, 6.2.3, 6.3.1, 6.3.2.2, 6.3.3 and Annex B. British national choices are identified beside their use.

[p3762] EN 1993-1-8:2005, Design of joints, including its British National Annex. Relevant provisions: 3.4–3.6, Tables 3.1–3.4, 3.8, 3.10.2 and 6.2.7.1(13).

[p3763] EN 1991-1-2:2002, Actions on structures exposed to fire, 3.1 and 3.2.1; EN 1993-1-2:2005, Structural fire design, 2.2, 3.2.2, 3.4.1.2, 3.4.3 and 4.2.5. EN 1993-1-2 standard text.

[p3764] SCI P363, Steel Building Design Design Data, rolled UKB and UKC section-property tables. SCI P362, Steel Building Design Concise Eurocodes, 4.1, material-property basis.

[p3765] SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, Section 6.6, general non-bearing column-splice procedures, Checks 1–7, printed pages 184–195. Only general procedures are used.

[p3766] ArcelorMittal Orange Book, HE B section-property table, rows HE 320 B and HE 340 B. Manufacturer section table.

[p3767] ECCS Publication No 89, Fire Resistance of Steel Structures, 1995, general Sections 4–6: protection heat storage and section factors. Its corrected thermal factor is used for preliminary sizing; the final protection is checked by EN 1993-1-2 equation (4.27). ECCS general guidance.

[p3768] BS EN 10025-2, hot-rolled non-alloy structural-steel product strength tables; BS EN ISO 898-1, metric coarse-thread M24 bolt tensile-stress area. The prescribed bolt class and shear-plane location are retained.

[p3769] Connection cases

[p3770] Cases C039, C041, C110, C111, C112, C114, C115, C116, C117, C118, C119, C121, C122, C123, C124

[p3771] connection 15 logic response gpt.docx

[p3772] This report assesses the fifteen fixed steel connection details in the supplied questions. It gives component resistances, numerical demand comparisons and the limitations of each stated calculation model. A passing component check is not extended to components excluded from the question. The principal conclusions are collected below; the full calculations follow in the original question order.

[p3773] Assessment results

[p3774] Standards material data and interpretation

[p3775] C039, C041 and C124 use first-generation BS EN Eurocodes with the British National Annexes. The other questions use the first-generation SS EN adoptions and Singapore National Annexes. Clause references to Part 1-1, Part 1-5 and Part 1-8 refer respectively to EN 1993-1-1, EN 1993-1-5 and EN 1993-1-8 in the applicable national adoption. The Singapore Part 1-8 national foreword identifies SS EN 1993-1-8:2010 as the adoption of EN 1993-1-8:2005 with its 2005 and 2009 corrigenda. Its National Annex adopts the UK National Annex framework.

[p3776] Steel strengths use the product-standard route permitted by the applicable NA to Part 1-1, 3.2.1(1), rather than mixing the simplified Eurocode Table 3.1 with product-standard values. EN 10025-2:2004, Table 7, gives S275 fy = 275 N/mm² for t ≤ 16 mm and 265 N/mm² for 16 < t ≤ 40 mm; S355 gives 355 and 345 N/mm² respectively. For the thicknesses in these questions, use fu = 410 N/mm² for S275 and 470 N/mm² for S355, unless a question expressly assigns a different value. The C110 rod fy is expressly 275 N/mm². E = 210000 N/mm² and ν = 0.30 follow Part 1-1, 3.2.6.

[p3777] Resistance factors are γM0 = γM1 = 1.0 (applicable NA to Part 1-1, 6.1(1)); γM2 = 1.10 for member net tensile rupture (same provision); and γM2 = 1.25 for bolts, welds and plates in bearing (applicable NA to Part 1-8, 2.2(2), Table NA.1). Slip factors are identified separately where used. Where a conservative 1.25 is deliberately retained for block tearing or a perforated local shear section, that choice is stated beside the calculation.

[p3778] Section properties use the traditional SCI P363 tables cited in each relevant question. Dimensions and radii from different editions are not combined. Forces are in kN, moments in kN m, lengths in mm, areas in mm² and stresses in N/mm² unless stated otherwise. Values displayed to two or three decimal places are rounded after calculation. “Pass” means the assessed component satisfies the stated resistance comparison; “conditional” means a specifically identified model or detail input remains unresolved.

[p3779] General calculation sequence

[p3780] For each detail, establish geometry, section properties and action distribution first. Then check fastener or weld actions, connected plate and member sections, local stability and any prescribed interaction. Assemble component resistances only where the question requests a joint resistance. Each question contains its own sequence, equations, substitutions and conclusion. Supplementary results are identified separately from the required governing criterion.

[p3781] Reference sources

[p3782] The following sources provide standards, generic rules and property data. The individual calculation sections cite the applicable clauses and tables next to their use.

[p3783] EN 1993 Part 1 8 first generation standard text, with 2005 and 2009 corrigenda.

[p3784] SCI P363 Steel Building Design Data, reprinted 2015, section dimension tables and explanatory notes.

[p3785] SCI material property guidance, including the EN 10025-2 strength tables and NA material route.

[p3786] Singapore Part 1 8 National Annex publisher record and its national foreword and scope preview.

[p3787] SCI P358, Section 5, generic design procedures, especially Check 10 on p. 128 for the prescribed wall hierarchy. SCI AD 422 clarifies the plate-strength partial factor. The worked-example sections are not used.

[p3788] ISO 898-1:2013, Table 4, for tensile stress areas; EN 10025-2:2004, Table 7, for material strengths. Additional generic SCI and component-method sources appear in the relevant sections.

[p3789] Calculation basis for C115 C116 C117 and C119

[p3790] These four sections use the first-generation SS EN 1993-1-1:2010, SS EN 1993-1-8:2010 and SS EN 1993-1-5:2009 with Singapore National Annexes. The load sharing and eccentricities are those expressly supplied. Each moment connection's web transfers its full shear, while its flanges transfer the specified end moment; the bolt-group moment is therefore Vz, not the applied end moment.

[p3791] Notation: forces are in kN, dimensions in mm and stresses in N/mm² unless stated otherwise. For all plates and webs in these four tasks, fy = 355 and fu = 470 (EN 10025-2, thickness not exceeding 16 mm). The flange thicknesses above 16 mm have fy = 345; the flange force calculations below do not incorrectly apply 355 to those flanges. Adopt γM0 = γM1 = 1.00 (Singapore NA to SS EN 1993-1-1, 6.1(1)B), γM2 = 1.25 for connection failure and weld checks (Singapore NA to SS EN 1993-1-8, Table NA.1), and η = 1.0 (Singapore NA to SS EN 1993-1-5, 5.1(2)). Use γM2 = 1.25 conservatively for the local perforated-web checks below; this does not imply that the Singapore member net-tension factor in Part 1-1 is 1.25.

[p3792] The calculation references, including accessible source links, are:

[p3793] E8: EN 1993-1-8:2005, adopted by SS EN 1993-1-8:2010. Clauses and tables are identified beside the relevant calculations.

[p3794] E5: EN 1993-1-5:2006, adopted by SS EN 1993-1-5:2009.

[p3795] E1: EN 1993-1-1:2005, adopted by SS EN 1993-1-1:2010, particularly 6.2.6 and 6.2.8. The Singapore standard preview identifies its adoption and National Annex.

[p3796] J5: SCI/CTICM, Multi-Storey Steel Buildings, Part 5: Joint Design, generic design rules 3.2.1–3.2.5 and Appendix A. Its worked examples are not used.

[p3797] Section dimensions: SCI P363 traditional UK section dimensions, cross-checked against the manufacturer ArcelorMittal Orange Book. Root radii are kept consistent with the traditional section data: C115 and C116 r = 12.7; C117 r = 10.2; C119 r = 8.9. Current manufacturer tables can use slightly different root radii; none is substituted into the fixed geometry.

[p3798] Singapore NA publications: Part 1-8 preview, Part 1-5 publisher record. The public previews identify the NAs but do not display every numerical table. The adopted Part 1-1 and Part 1-8 factors are also corroborated by the SCIA first-generation National Annex implementation documentation, Singapore entries for 6.1(1)B and 2.2(2). The publisher records Part 1-5 NA as an identical adoption of the British NA; η = 1.0 is the corresponding NA.2.4 selection under 5.1(2); it is independently identified in SCI P385.

[p3799] Common bolt plate and weld equations

[p3800] The equations in this subsection are applied numerically in each following task.

[p3801] For M20 class 8.8 bolts, As = 245 mm² and fub = 800 N/mm² (E8 Table 3.1 and ISO 898-1:2013, Table 4, M20 coarse-thread tensile-stress area). With one threaded shear plane, E8 Table 3.4 gives:

[p3802] Fv,Rd = αv fub As / γM2 = 0.6 × 800 × 245 / 1.25 = 94.08 kN per bolt.

[p3803] Minimum distances (E8 Table 3.3) are e ≥ 1.2d0 = 26.4 and p ≥ 2.2d0 = 48.4. All specified distances and p = 60 satisfy these minimums. No slip check is appropriate for the stated non-preloaded bearing-type bolts. No packing is specified. Conservatively apply the long-joint rule in E8 3.8(1) to the seven-bolt C116 group: Lj = 360 > 15d = 300, βLf = 1 − (360 − 15 × 20)/(200 × 20) = 0.985. Its bolt resistance becomes 0.985 × 94.08 = 92.669 kN. The other bolt spans are no greater than 300 mm and use βLf = 1.0. The eccentric force distribution is explicitly retained.

[p3804] Elastic bolt-group equilibrium (E8 2.5 and 3.12, elastic distribution consistent with J5 3.2.1) gives Fv = V/n, Fh,i = Vz yi/Σyi² and Fi = √(Fv² + Fh,i²). The six-, seven- and three-bolt ordinate sets are respectively ±150, ±90, ±30; ±180, ±120, ±60, 0; and ±60, 0.

[p3805] Directional bearing follows E8 Table 3.4 and the J5 3.2.1 directional route. Fb,Rd = k1 αb fu d t / γM2. A conservative common envelope for all rows uses αv,b = min[evertical/(3d0), p/(3d0) − 1/4, fub/fu, 1], kv = 2.5; αh,b = min[eh/(3d0), fub/fu, 1], kh = min[2.8evertical/d0 − 1.7, 1.4p/d0 − 1.7, 2.5]. Using the minimum row resistance avoids crediting higher end-row coefficients. This is the directional component method: compare Fv with Fbv,Rd and Fh with Fbh,Rd, in addition to the resultant bolt shear check. For a horizontal force directed toward the support, using the free-edge coefficient is conservative.

[p3806] The J5 3.2.2 plate checks use:

[p3807] Gross shear with nominal-moment allowance: VRd,g = h t fy /(1.27√3 γM0).

[p3808] Net shear: VRd,n = (h − nd0)t fu /(√3 γM2).

[p3809] Eccentric block tearing: VRd,b = 0.5fu Ant/γM2 + fy Anv/(√3γM0), E8 3.10.2(3), Eq. (3.10); Ant = (eh − d0/2)t and Anv = [h − etop − (n − 1/2)d0]t. For C115 this is the actual downward path from the bottom edge to the upper bolt. Symmetric details give the same result for reversal.

[p3810] For plate bending, Wel = th²/6, Mel,Rd = Wel fy/γM0 and MEd = Vz (J5 3.2.3). Reporting the explicit elastic comparison also covers cases in which the depth criterion h ≥ 2.73z makes a separate nominal bending limit unnecessary.

[p3811] For two equal C-shaped attachment groups, each receives Q = Vtotal/2. The prescribed e is the perpendicular distance to the applied force line and is retained independently of the calculated weld centroid. For one group, with interruption n0 and equal throat a:

[p3812] L = d − 2n0 + 2(b − n0); xbar = (b² − n0²)/L; ybar = d/2;

[p3813] Ix,line = (d − 2n0)³/12 + 2(b − n0)(d/2)²;

[p3814] Iy,line = 2(b³ − n0³)/3 − L xbar²; Jline = Ix,line + Iy,line.

[p3815] These are direct line-integral results; multiplying by a gives the corresponding throat-area properties. With the applied vertical force to the right of the centroid, Mw = Qe, qx = Mw(y − ybar)/Jline and qy = −Q/L − Mw(x − xbar)/Jline. A reversed sign swaps equivalent critical ends without changing the maximum. For a horizontal run qparallel = qx and qtransverse = qy; for a vertical run qparallel = qy and qtransverse = qx. The directional method, E8 4.5.3.2, gives:

[p3816] σeq = √[3qparallel² + 2qtransverse²]/a ≤ fu/(βwγM2) = 470/(0.9 × 1.25) = 417.78 N/mm²;

[p3817] |σperp| = |qtransverse|/(√2 a) ≤ 0.9fu/γM2 = 338.4 N/mm².

[p3818] Here βw = 0.9 for S355 (E8 Table 4.1). All credited runs exceed max(30, 6a) (E8 4.5.1); the supplied effective lengths are used without a second end deduction. Each straight segment's equivalent stress is the square root of a convex quadratic, so checking its endpoints covers its maximum.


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


Quantity | Suspended bottom flange load | Top flange load

Effective length in mm | 7613.2 | 9013.2

Elastic critical moment in kNm | 120.714 | 97.797

LTB slenderness | 1.2807 | 1.4229

LTB phi factor | 1.2648 | 1.4331

LTB reduction factor | 0.5340 | 0.4619

Buckling resistance moment in kNm | 105.73 | 91.46

Moment utilization | 0.910 | 1.052


Table 3


Segment | Maximum moment in kNm | Buckling resistance in kNm | Utilization

AB | 396.45 | 420.41 | 0.943

BC | 396.45 | 420.41 | 0.943

CD | 324.45 | 420.41 | 0.772


Table 4


Mode | Alpha | Slenderness | Phi | Chi | Resistance in kN

Major axis flexural | 0.34 | 0.49444 | 0.67229 | 0.88667 | 5016.79

Minor axis flexural | 0.49 | 0.82044 | 0.98857 | 0.64932 | 3673.88

Torsional | 0.49 | 0.72011 | 0.88671 | 0.71220 | 4029.63


Table 5


Mode | Slenderness | Phi | Chi | Resistance in kN

Major axis flexural | 0.51444 | 0.68578 | 0.87776 | 2969.04

Minor axis flexural | 0.44825 | 0.66129 | 0.87149 | 2947.80

Torsional | 0.43286 | 0.65073 | 0.87980 | 2975.93


Table 6


Mode | Critical force in kN | Slenderness | Phi | Chi | Resistance in kN

Major axis | 3788.74 | 0.65274 | 0.79000 | 0.80971 | 1307.08

Minor axis | 1285.02 | 1.12080 | 1.35370 | 0.47330 | 764.02

Torsional | 2861.85 | 0.75104 | 0.91703 | 0.69289 | 1118.49


Table 7


Mode | Critical force in kN | Slenderness | Phi | Chi | Resistance in kN

Major axis | 16926.37 | 0.42346 | 0.61312 | 0.94650 | 2872.87

Minor axis | 3339.22 | 0.95340 | 1.08256 | 0.62681 | 1902.53

Torsional | 5332.48 | 0.75445 | 0.87886 | 0.75209 | 2282.79


Table 8


Mode | Critical force in kN | Slenderness | Chi | Resistance in kN

Major axis | 3788.74 | 0.65274 | 0.80971 | 1307.08

Minor axis | 1285.02 | 1.12080 | 0.47330 | 764.02

Torsional | 2861.85 | 0.75104 | 0.69289 | 1118.49


Table 9


Component | Resistance in kN

End plate and bolts | 380.40

Supported beam web | 1026.86

Welds using the conservative numerical check | 532.18

Supporting column web | 405.39


Table 10


Component | Verified tying resistance

Plate and bolts using the lower-bound effective length | 809.74 kN

Supported beam web | 1348.38 kN

Both flange weld groups together | 586.95 kN

Supporting column web | 405.39 kN


Table 11


Component | t | e | Ant 1 | Anv 1 | Ant 2 | Anv 2 | Anet

Fin plate | 10.0 | 50 | 1440 | 780.0 | 1730.0 | 390.0 | 2020

Beam web | 9.5 | 40 | 1368 | 551.0 | 1643.5 | 275.5 | 1919


Table 12


Component | Block path 1 | Block path 2 | Net section | Minimum

Fin plate | 660.57 | 706.74 | 677.62 | 660.57

Beam web | 597.37 | 656.32 | 643.74 | 597.37


Table 13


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


Table 14


Side and component | t | k1 v | Alpha v | F v | k1 h | Alpha h | F h

Left plate | 10.0 | 2.5000 | 0.606061 | 99.394 | 2.5 | 0.757576 | 124.242

Left beam web | 9.5 | 2.5000 | 0.606061 | 94.424 | 2.5 | 0.606061 | 94.424

Right plate | 10.0 | 2.118182 | 0.606061 | 84.214 | 2.5 | 0.659091 | 108.091

Right beam web | 10.1 | 2.118182 | 0.606061 | 85.056 | 2.5 | 0.606061 | 100.388


Table 15


Component | Numerical substitution | Group resistance

Left plate | 4 divided by sqrt of (1/99.394)² plus (0.857143/124.242)² | 327.89 kN

Left web | 4 divided by sqrt of (1/94.424)² plus (0.857143/94.424)² | 286.77 kN

Right plate | 10 divided by sqrt of (1.224299/84.214)² plus (1.046729/108.091)² | 572.48 kN

Right web | 10 divided by sqrt of (1.224299/85.056)² plus (1.046729/100.388)² | 562.63 kN


Table 16


Quantity | Left | Right

Gross area hp tp in mm² | 2900 | 3600

Av net in mm² | 2020 | 2500

Anv in mm² | 1730 | 2210

Ant in mm² | 390 | 770

Gross shear resistance in kN | 362.55 | 450.06

Net shear resistance in kN | 434.69 | 537.99

Block shear resistance in kN | 347.36 | 494.38

Governing plate shear resistance in kN | 347.36 | 450.06


Table 17


Check | Left | Right

Net area Av minus n1 d0 tw in mm² | 3348.4 | 4612.64

Gross shear resistance Av 275 divided by sqrt 3 in kN | 664.36 | 908.75

Net shear resistance Anet 410 divided by 1.1 sqrt 3 in kN | 720.56 | 992.61


Table 18


Component | Ant 1 | Anv 1 | Ant 2 | Anv 2 | Anet

Left plate | 1440 | 780.0 | 1730.0 | 390.0 | 2020

Left web | 1368 | 551.0 | 1643.5 | 275.5 | 1919

Right plate | 1920 | 1540.0 | 2210.0 | 770.0 | 2500

Right web | 1939.2 | 1353.4 | 2232.1 | 676.7 | 2525


Table 19


Component | Block path 1 | Block path 2 | Net tension | Minimum

Left plate | 660.57 | 706.74 | 677.62 | 660.57

Left web | 597.37 | 656.32 | 643.74 | 597.37

Right plate | 960.14 | 945.98 | 838.64 | 838.64

Right web | 937.67 | 939.41 | 847.02 | 847.02


Table 20


Tying check | Left | Right

Bolt group n 0.6 fub As divided by 1.1 | 427.64 kN | 1069.09 kN

Plate bearing n Fh 1.25 divided by 1.1 | 564.74 kN | 1228.31 kN

Beam bearing n Fh 1.25 divided by 1.1 | 429.20 kN | 1140.77 kN


Table 21


Location | Design force kN | Bearing kN | Buckling kN | Governing kN | Utilization

End support | 85.875 | 1215.52 | 1426.26 | 1215.52 | 0.0706

Midspan load | 129.000 | 1760.80 | 1426.26 | 1426.26 | 0.0904


Table 22


Level | Wind per bracing kN | EHF per bracing kN | Total level force kN

Floor 1 | 187.500 | 14.2128 | 201.7128

Floor 2 | 168.750 | 14.2128 | 182.9628

Floor 3 | 168.750 | 14.2128 | 182.9628

Roof | 168.750 | 2.7972 | 171.5472


Table 23


Storey | h mm | Drift mm | HEd kN | VEd kN | Alpha cr

Ground to floor 1 | 5000 | 10.2 | 739.1856 | 9087.12 | 39.875

Floor 1 to floor 2 | 4500 | 10.7 | 537.4728 | 6244.56 | 36.198

Floor 2 to floor 3 | 4500 | 10.2 | 354.5100 | 3402.00 | 45.973

Floor 3 to roof | 4500 | 8.9 | 171.5472 | 559.44 | 155.043


Table 24


x from left support mm | Equivalent stress envelope N/mm²

0 | 127.182

1000 | 163.321

1500 | 209.791

2000 | 274.160


Table 25


Action | Characteristic load kN/m | y coordinate mm | y minus yS mm

Outer leaf | 4.5000 | −131.0 | −98.7

Inner leaf | 3.0000 | 65.0 | 97.3

Channel | 0.4500 | 30.4 | 62.7

Underside plate | 0.1884 | −40.0 | −7.7


Table 26


Axis | Ncr kN | Lambda | Phi | Chi | Nb Rd kN

y | 4046.081 | 0.90475 | 0.95509 | 0.79296 | 2626.299

z | 7228.571 | 0.67689 | 0.76009 | 0.90428 | 2994.972


Table 27


Property | S460M target UC | S355 comparison UC

Section designation | 356 by 368 by 177 | 356 by 406 by 235

Mass kg/m | 177.0 | 235.1

Depth mm | 368.2 | 381.0

Width mm | 372.6 | 394.8

Web thickness mm | 14.4 | 18.4

Flange thickness mm | 23.8 | 30.2

Area mm² | 22600 | 29900

Iy mm⁴ | 571000000 | 791000000

Iz mm⁴ | 205000000 | 310000000


Table 28


Axis | Ncr kN | Lambda | Phi | Chi | Nb Rd kN

y | 73966.516 | 0.36666 | 0.58472 | 0.96136 | 9559.762

z | 26555.404 | 0.61193 | 0.73048 | 0.88542 | 8804.568


Table 29


Dimension or factor | Intersection model | Rounded midpoint geometry

Web, mm | 149.040 | 147.001

Compression flange, mm | 46.040 | 44.001

Tension flange, mm | 40.040 | 38.001

Each lip, mm | 15.520 | 14.501

Corner factor or offset |  |  mm


Table 30


Iteration | ψ | kσ | ρw | bc, mm | z centroid, mm

1 | −0.858684 | 20.4223 | 0.623350 | 80.1857 | −11.7900

2 | −0.725268 | 17.5164 | 0.578109 | 86.3866 | −12.7964

3 | −0.706204 | 17.1295 | 0.571827 | 87.3518 | −12.9380

11 converged | −0.703138 | 17.0680 | 0.570822 | 87.5091 | −12.9607


Table 31


Property | Gross section | Effective bending section

Area, mm² | 250.560 | 192.233

Iy, mm⁴ | 823235 | 627420

Iz, mm⁴ | 67648.6 | 49719.3

Iyz, mm⁴ | 18538.1 | −1406.30

Principal major inertia, mm⁴ | 823689 | 627424

Principal minor inertia, mm⁴ | 67194.0 | 49715.9

Principal rotation | −1.40461° | +0.13947°


Table 32


One channel calculation | Numerical selection or substitution | Result

Flange slenderness |  | 0.719404

Flange reduction |  | 0.964953

Each flange edge strip |  | 18.7394 mm

Lip ratio | , Equation 5.13c | kσ = 0.563711

Lip slenderness | 0.711477 < 0.748 | ceff = 14.42 mm

Corrected stiffener area and inertia | L-shaped strip summation | 36.9685 mm²; 722.719 mm⁴

Stiffener centroid | Area weighted distance from web | 33.5449 mm

Spring stiffness | Equation 5.10b with kf = 1 | 0.311627 N/mm²

Critical stress |  | 372.058 N/mm²

Distortional slenderness |  | 0.969904

Distortional reduction |  | 0.768759

Reduced thickness |  | 0.891761 mm


Table 33


Mode | Ncr, kN | Slenderness | Phi | Chi | Nb,Rd, kN

Major flexure a | 428.489 | 0.506454 | 0.660425 | 0.922258 | 101.361

Minor flexure b | 42.3413 | 1.61112 | 2.03774 | 0.304376 | 33.4525

Torsion b | 76.6762 | 1.19723 | 1.38621 | 0.479630 | 52.7138


Table 34


Distortional calculation | Compression | Bending

Opposite flange factor kf | 1 | 0

K, N/mm², Equation 5.10b | 0.399569 | 0.562298

Critical stress, N/mm², Equation 5.15 | 357.858 | 424.519

Slenderness, square root of 350 / stress | 0.988960 | 0.907999

Chi d, Equation 5.12b | 0.754982 | 0.813517

Reduced thickness, mm | 2.23475 | 2.40801


Table 35


Iteration | Psi | k sigma | Rho w | beff,w, mm | z centroid, mm

1 | −0.952820 | 22.6822 | 0.844691 | 150.112 | −9.38516

2 | −0.897377 | 21.3302 | 0.819521 | 149.895 | −10.3065

12 converged | −0.885908 | 21.0580 | 0.814370 | 149.858 | −10.4975


Table 36


Mode | Ncr, kN | Slenderness | Phi | Chi | Nb,Rd, kN

Major flexure | 8002.27 | 0.293163 | 0.552754 | 0.979085 | 673.366

Minor flexure | 802.994 | 0.925463 | 1.05157 | 0.644793 | 443.456

Torsion | 1372.77 | 0.707809 | 0.836824 | 0.779281 | 535.951


Table 37


Pair | Ag, mm² | Anet, mm² | Npl,Rd, kN | Nu,Rd, kN

2L50 × 50 × 5 | 960 | 780 | 225.600 | 157.248

2L60 × 60 × 6 | 1382 | 1166 | 324.770 | 235.066


Table 38


Mode | Curve | Slenderness | Phi | Chi | Nb,Rd, kN

Major flexure | b | 0.381869 | 0.603829 | 0.933205 | 5502.23

Minor flexure | c | 0.742760 | 0.908822 | 0.698068 | 4115.84

Torsion | c | 0.577794 | 0.759482 | 0.798467 | 4707.80


Table 39


Modes per field | Critical load factor alpha | Mcr, kNm

4 | 1.288602 | 134.2294

8 | 1.287555 | 134.1204

12 | 1.287522 | 134.1169

20 | 1.287518 | 134.1164

30 | 1.287517 | 134.1164


Table 40


Bolts m | Demand, kN | L-block resistance, kN | Resistance / demand

2 | 62.800 | 130.329 | 2.0753

3 | 94.200 | 144.185 | 1.5306

4 | 125.600 | 178.826 | 1.4238

5 | 157.000 | 192.683 | 1.2273

6 | 188.400 | 227.324 | 1.2066

7 | 219.800 | 241.180 | 1.0973

8 | 251.200 | 275.821 | 1.0980


Table 41


Middle stiffener mode | Ncr, kN | Slenderness | Chi | Resistance, kN

Weak flexure screen | 1478.29 | 0.890181 | 0.605876 | 645.222

Out-of-web flexure | 105695 | 0.105277 | 1.000000 | 1064.94

Torsion | 2988.72 | 0.626061 | 0.823767 | 877.262


Table 42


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


Table 43


Action | At supplied 8.07 kN/m | Adopted envelope 8.16 kN/m

Total roof-bracing line load | 8.070 kN/m | 8.160 kN/m

Total collected force | 72.630 kN | 73.440 kN

Reaction at each roof-bracing support | 36.315 kN | 36.720 kN

Interior transfer-position load | 12.105 kN | 12.240 kN

Edge transfer-position load | 6.0525 kN | 6.1200 kN

Maximum active roof-diagonal tension | 114.838 kN | 116.119 kN

Active wall-diagonal tension | 70.584 kN | 71.371 kN


Table 44


Property | 406 by 178 by 74 UKB | 533 by 210 by 92 UKB | 610 by 229 by 140 UKB

Overall depth | 412.8 | 533.1 | 617.2

Flange width | 179.5 | 209.3 | 230.2

Web thickness | 9.5 | 10.1 | 13.1

Flange thickness | 16.0 | 15.6 | 22.1

Root radius | 10.2 | 12.7 | 12.7


Table 45


Quantity | Smaller beam | Larger beam

Centroid from bottom | 104.916 | 150.602

Second moment IT | 83572690 mm⁴ | 198688976 mm⁴

Elastic modulus Wel T | 324071 mm³ | 597565 mm³

Notch shear area Av N | 3533.80 mm² | 4998.65 mm²

Notch shear resistance Vpl N | 561.07 kN | 793.64 kN

High-shear reduction rho | 0.044935 | 0.149007

Reduced notch moment resistance | 85.11 kNm | 139.84 kNm

Applied notch moment | 44.20 kNm | 67.10 kNm


Table 46


Plate quantity | Smaller 10 mm plate | Larger 12 mm plate

Net shear area per side | 2020 mm² | 3576 mm²

Ant and Anv | 190 and 1730 mm² | 228 and 3228 mm²

Gross shear resistance | 725.10 kN | 1290.17 kN

Net shear resistance | 869.38 kN | 1539.07 kN

Block tearing resistance | 690.99 kN | 1194.99 kN

Governing plate resistance | 690.99 kN | 1194.99 kN

Applied shear | 340 kN | 550 kN


Table 47


Quantity | Situation 1 | Situation 2

Compression Nc | 2000.0 kN | 350.0 kN

Moment MEd | 350.0 kNm | 350.0 kNm

Anchor-line tension T | (350000 − 2000 × 147.9)/372.9 = 145.35 kN | (350000 − 350 × 147.9)/372.9 = 799.77 kN

Bearing compression C | 2145.35 kN | 1149.77 kN


Table 48


Node | Horizontal coordinate | Vertical coordinate

A | 0 | 0

B | 3500 | 937.822

C | 3751 | 0

D | 7000 | 1875.644

E | 10249 | 0

G | 10500 | 937.822

H | 14000 | 0


Table 49


Member group | Selected SHS | Area | Second moment each axis | Mass

AB BD DG GH | 100 by 100 by 6.3 | 2320 mm² | 3360000 mm⁴ | 18.2 kg/m

AC CE EH | 100 by 100 by 5 | 1870 mm² | 2790000 mm⁴ | 14.7 kg/m

BC CD DE EG | 60 by 60 by 4 | 879 mm² | 454000 mm⁴ | 6.90 kg/m


Table 50


Member | Length | Force divided by F | ULS axial force | State

AB | 3623.467 | −5.795555 | −267.671 kN | Compression

BD | 3623.467 | −5.537013 | −255.730 kN | Compression

DG | 3623.467 | −5.537013 | −255.730 kN | Compression

GH | 3623.467 | −5.795555 | −267.671 kN | Compression

AC | 3751.000 | 5.598076 | 258.550 kN | Tension

CE | 6498.000 | 3.732051 | 172.367 kN | Tension

EH | 3751.000 | 5.598076 | 258.550 kN | Tension

BC | 970.830 | −0.965926 | −44.612 kN | Compression

CD | 3751.539 | 1.866293 | 86.196 kN | Tension

DE | 3751.539 | 1.866293 | 86.196 kN | Tension

EG | 970.830 | −0.965926 | −44.612 kN | Compression


Table 51


Compression group | AB BD DG GH | BC EG

Euler load | 530.408 kN | 998.363 kN

Slenderness | 1.246101 | 0.559068

Phi | 1.386225 | 0.693981

Chi | 0.501616 | 0.904863

Buckling resistance | 413.131 kN | 282.358 kN

Largest compression | 267.671 kN | 44.612 kN

Utilization | 0.6479 | 0.1580


Table 52


Node | Horizontal displacement per F | Downward displacement per F | SLS downward displacement

A | 0 | 0 | 0

B | 0.128973 mm/kN | 0.647874 mm/kN | 21.258 mm

C | 0.053472 mm/kN | 0.662822 mm/kN | 21.748 mm

D | 0.084349 mm/kN | 0.640443 mm/kN | 21.014 mm

E | 0.115226 mm/kN | 0.662822 mm/kN | 21.748 mm

G | 0.039725 mm/kN | 0.647874 mm/kN | 21.258 mm

H | 0.168698 mm/kN | 0 | 0


Table 53


Exposure | Steel temperature

10 min | 300.51°C

20 min | 591.23°C

30 min | 732.09°C


Table 54


Time | Bare steel | Steel with 15 mm encasement

0 min | 20.00°C | 20.00°C

10 min | 300.51°C | 74.95°C

20 min | 591.23°C | 155.45°C

30 min | 732.09°C | 232.90°C

40 min | 821.67°C | 304.73°C

50 min | 896.77°C | 370.42°C

60 min | 933.33°C | 429.94°C

70 min | 959.31°C | 483.54°C

80 min | 980.94°C | 531.63°C

90 min | 999.72°C | 574.75°C


Table 55


Terms for each field | Critical multiplier | Critical moment

8 | 1.535658 | 175.526 kNm

16 | 1.534621 | 175.407 kNm

32 | 1.534489 | 175.392 kNm

64 | 1.534472 | 175.390 kNm


Table 56


Parameter | Left segment | Right segment

End-moment ratio ψ | −93.7/114.3 = −0.81977 | −111.4/114.3 = −0.97463

Interpolated C1 | 2.56442 | 2.55203

Mcr = C1 × 684.81 | 1756.16 kNm | 1747.68 kNm

Slenderness √(465.05/Mcr) | 0.51460 | 0.51584

PhiLT | 0.68589 | 0.68674

ChiLT | 0.87769 | 0.87713

Mb,Rd = ChiLT × 465.05 | 408.17 kNm | 407.91 kNm

Utilization 114.3/Mb,Rd | 0.2800 | 0.2802


Table 57


Quantity | Major axis y | Minor axis z

Lcr | 6000 mm | 3000 mm

Ncr | π² × 210000 × 163 × 10⁶ / 6000² = 9384.35 kN | π² × 210000 × 10.4 × 10⁶ / 3000² = 2395.02 kN

Slenderness | √(2496.79/9384.35) = 0.51581 | √(2496.79/2395.02) = 1.02103

Phi | 0.66619 | 1.16082

Chi | 0.91929 | 0.58374

Nb,Rd = Chi × 2496.79 | 2295.28 kN | 1457.47 kN

NEd/Nb,Rd | 0.12199 | 0.19211


Table 58


Property | Adopted value

Depth and width | 320 and 300 mm

Web and flange thickness | 11.5 and 20.5 mm

Root radius and clear web depth | 27 and 225 mm

Area | 16100 mm²

Major and minor second moments | 308000000 and 92400000 mm⁴

Major elastic and plastic moduli | 1930000 and 2150000 mm³

Minor plastic modulus | 939000 mm³

Warping and torsion constants | 2070000000000 mm⁶ and 2300000 mm⁴


Table 59


Quantity | Major axis y | Minor axis z

Euler load | 33969.688 kN | 10190.906 kN

Slenderness | 0.410186 | 0.748895

Phi | 0.619858 | 0.914901

Chi | 0.922011 | 0.694228

Buckling resistance | 5269.757 kN | 3967.862 kN

NEd divided by buckling resistance | 0.323355 | 0.429450


Table 60


Point | y, mm | z, mm | qx, N/mm | qy, N/mm | qz, N/mm

Upper vertical-run junction | −51.042 | −125 | 39.762 | 746.673 | −44.683

Upper free end | 123.958 | −125 | −242.324 | 746.673 | 965.659

Lower vertical-run junction | −51.042 | 125 | 91.455 | −696.673 | −44.683

Lower free end | 123.958 | 125 | −190.632 | −696.673 | 965.659


Table 61


Location and run | Equivalent-stress numerator, N/mm

Upper junction, horizontal run | 1297.409

Upper free end, horizontal run | 2030.517

Lower junction, horizontal run | 1218.586

Lower free end, horizontal run | 1939.563

Upper junction, vertical run | 1087.920

Lower junction, vertical run | 1058.703


Table 62


Axis | Euler load | Slenderness | Phi | Chi | Buckling resistance

y | 543.890 kN | 0.818438 | 0.937438 | 0.717079 | 237.496 kN

z | 173.096 kN | 1.450767 | 1.809800 | 0.345809 | 114.532 kN


Table 63


Time | Steel temperature

0 min | 20.00°C

5 min | 191.25°C

10 min | 393.79°C

15 min | 558.71°C

20 min | 675.62°C

25 min | 752.35°C

30 min | 802.67°C


Table 64


Temperature | Proof strength factor | Elastic modulus factor | Ultimate strength factor | Parameter g2

800°C | 0.40 | 0.63 | 0.34 | 0.35

900°C | 0.19 | 0.45 | 0.18 | 0.38

At 802.673°C | 0.394386 | 0.625188 | 0.335723 | 0.350802


Table 65


Axis | Phi in fire | Chi in fire | Fire buckling resistance

y | 0.772537 | 0.840349 | 120.744 kN

z | 1.348164 | 0.488271 | 70.156 kN


Table 66


Geometric condition | Numerical check

Thickness ratio | t0/ti = 4/2 = 2.0

Chord and brace thickness | 4 and 2 mm, both at most 8 mm

Width ratio | bi/b0 = 30/50 = 0.60, within 0.4 to 1.0

Chord width/thickness | b0/t0 = 12.5; multiplied by t0/ti gives 25, at the Table 8.7 limit

Chord dimensions | b0 = h0 = 50 mm, below the tabulated size limits

Gap bounds | 0.5(50 − 30) = 10 ≤ g = 11 ≤ 1.1(50 − 30) = 22 mm

Additional gap condition | g = 11 ≥ 2t0 = 8 mm


Table 67


Nominal range | Design range | Applied cycles | Endurance Ni | Damage ni/Ni

100 N/mm² | 150 N/mm² | 10,000 | 2 × 10⁶(71/150)⁵ = 47,518.8 | 0.21044

70 N/mm² | 105 N/mm² | 100,000 | 2 × 10⁶(71/105)⁵ = 282,732.2 | 0.35369

40 N/mm² | 60 N/mm² | 1,000,000 | 2 × 10⁶(71/60)⁵ = 4,640,507.6 | 0.21549


Table 68


Parameter | Adopted value and basis

Minimum ambient temperature | −15°C, PD Table 3 external-building basis

Radiant-loss adjustment | 0°C, explicitly no radiation loss

Detail adjustment | 0°C, welded moderate, UK NA.2.1.1.2

Gross stress concentration | 0°C, kf = 1

Strain-rate adjustment | 0°C, reference strain rate specified

Cold-forming adjustment | 0°C, no cold forming

Applied stress ratio | Beam 0.50725, column ≤ 0


Table 69


Component and table column | S355JR limit | S355J0 limit | Actual thickness

Beam flange, moderate, stress ≥ 0.5fy | 12.5 mm | 37.5 mm | 19.6 mm

Column flange, moderate, stress ≤ 0 | 22.5 mm | 67.5 mm | 31.4 mm


Table 70


Property | Upper 254 by 254 by 73 UKC | Lower 305 by 305 by 118 UKC

Depth and width | 254.1 and 254.6 | 314.5 and 307.4

Web and flange thickness | 8.6 and 14.2 | 12.0 and 18.7

Gross area | 9310 mm² | 15000 mm²

Elastic major-axis modulus | 898000 mm³ | 1760000 mm³

Yield strength | 275 | 265


Table 71


Property | Upper 203 by 203 by 60 UKC | Lower 254 by 254 by 89 UKC

Overall depth | 209.6 mm | 260.3 mm

Flange width | 205.8 mm | 256.3 mm

Web thickness | 9.4 mm | 10.3 mm

Flange thickness | 14.2 mm | 17.3 mm

Root radius | 10.2 mm | 12.7 mm

Gross area | 7640 mm² | 11300 mm²

Elastic major axis modulus | 584000 mm³ | 1100000 mm³

Plastic major axis modulus | 656000 mm³ | 1220000 mm³

Plastic minor axis modulus | 305000 mm³ | 575000 mm³


Table 72


Connected ply | Y bearing coefficient alpha | Y coefficient k | Y resistance kN | X resistance kN

Flange cover 12 mm | 0.641026 | 2.500000 | 173.538 | 190.892

Upper flange 14.2 mm | 0.641026 | 2.500000 | 205.354 | 217.264

Lower flange 17.3 mm | 0.641026 | 2.500000 | 250.185 | 390.288

Flange pack 25 mm | 0.641026 | 2.500000 | 361.538 | 397.692

Each web cover 8 mm | 0.512821 | 2.069231 | 76.606 | 80.985

Upper column web 9.4 mm | 0.641026 | 2.500000 | 135.938 | 144.095

Lower column web 10.3 mm | 0.641026 | 2.500000 | 148.954 | 157.891


Table 73


Component and end path | Net tension area mm² | Net shear area mm² | Group resistance kN | One edge resistance kN

Flange cover | 888.0 | 4776.0 | 1312.774 | 584.195

Upper column flange | 1050.8 | 5651.6 | 1553.449 | 685.691

Each web cover | 432.0 | 1296.0 | 428.059 | 165.902

Upper column web | 507.6 | 1710.8 | 541.502 | 246.010


Table 74


Required verification | Governing demand and resistance | Result

Actual flange cover compression | 747.456 / 872.150 kN | Pass 0.857

Actual packed flange bolt group | 747.456 / 877.280 kN | Pass 0.852

Actual web bolt bearing | Upper web component interaction 0.810 | Pass

Major axis minimum moment | 58.220 / 152.819 kNm | Pass

Major axis minimum shear | 67.805 / 442.712 kN and bolt checks | Pass

Minor axis minimum moment | 27.069 / 62.622 kNm and bolt checks | Pass

Minor axis minimum shear | 67.805 / 929.696 kN and bolt checks | Pass


Table 75


Quantity | ULS | SLS

Axial compression in each flange, Nf | 42.311 kN | 28.207 kN

Axial compression in web, Nw | 65.378 kN | 43.585 kN

Moment carried by flange pair, Mf | 159.363 kNm | 105.976 kNm

Moment retained in web, Mw | 40.637 kNm | 27.024 kNm

Flange force from moment, FM | 361.613 kN | 240.473 kN

Tension flange resultant, FM − Nf | 319.302 kN | 212.266 kN

Compression flange resultant, FM + Nf | 403.925 kN | 268.680 kN


Table 76


Connected material | αb | k1 | Numerical bearing resistance | Demand and result

Flange cover, t = 12 | 0.9091 | 2.1182 | 2.1182×0.9091×410×20×12/1.25 = 151.585 kN | 67.321 < 151.585; pass

Beam flange, t = 12.7 | 0.9091 | 2.5 | 189.345 kN | 67.321 < 189.345; pass

Each web cover, horizontal or vertical component | 50/66 = 0.7576 | 2.5 | 2.5×0.7576×410×20×10/1.25 = 124.242 kN | Each plate carries half; 63.585 < 124.242; pass

Parent web, horizontal or vertical component | 1.0 | 2.5 | 2.5×1×410×20×8.5/1.25 = 139.400 kN | Even Rmax = 127.169 < 139.400; pass


Table 77


Action | Substitution | Result

Horizontal component | 28.778 × 10⁶ × 160/(144 000 × 1000) | 31.975 kN

Vertical component | 100/10 + 28.778 × 10⁶ × 40/(144 000 × 1000) | 17.994 kN

Resultant | √(31.975² + 17.994²) | 36.690 kN/bolt

Lower-flange bolt action | 155.985/8 | 19.498 kN/bolt


Table 78


Part and direction | End-distance coefficient | Resistance per end bolt

Beam web, horizontal, t = 10.1 | αb = 50/66 = 0.758 | 2.5(0.758)(470)(20)(10.1)/1.25 = 143.85 kN

Web plate, horizontal, t = 12 | αb = 50/66 = 0.758 | 170.91 kN

Web plate, vertical, t = 12 | αb = 60/66 = 0.909 | 205.09 kN

Beam web, vertical, conservative e1 = 60, t = 10.1 | αb = 0.909 | 172.62 kN

Beam lower flange, t = 15.6 | αb = 50/66 = 0.758 | 222.18 kN

Lower-flange cover, t = 16 | αb = 50/66 = 0.758 | 227.88 kN


Table 79


Part | A; Anet (mm²) | Gross yield | Net plastic | Net rupture

Beam flange | 209.3(15.6) = 3265.08; (209.3 − 44)(15.6) = 2578.68 | 1159.10 kN | 915.43 kN | 0.9(2578.68)(470)/1.10 = 991.62 kN

16 mm cover | 3348.80; 2644.80 | 1188.82 kN | 938.90 kN | 1017.05 kN


Table 80


Section | Gross area | Net area | Vpl,Rd | Vnet,Rd

440 × 12 web plate | 5280 mm² | (440 − 5 × 22)12 = 3960 mm² | 1082.19 kN | 859.65 kN (976.88 kN)

Beam web, upper 15 mm access cut | (501.9 − 15)10.1 = 4917.69 mm² | (486.9 − 110)10.1 = 3806.69 mm² | 1007.93 kN | 826.37 kN (939.06 kN)


Table 81


Outer/inner fusion angles | Effective outer/inner lengths | Σa leff

60° / 120° | 135.579 / 114.400 mm | 1746.15 mm²

120° / 60° | 142.900 / 107.079 mm | 1641.84 mm²


Table 82


Governing moment sign | Location | qx | qy | Resultant q

+M | (169.1, 0) mm | 470.208 N/mm | 365.111 N/mm | 595.317 N/mm

−M | (8, 444.3) mm | 470.208 N/mm | 233.873 N/mm | 525.160 N/mm


Table 83


Row or group | b (mm), supplied | ω | Changed web tension resistance (kN)

1 | 233 | 0.778774 | 0.778774×233×19.2×265/1000 = 923.239

2 | 243 | 0.765677 | 946.671

3 | 243 | 0.765677 | 946.671

1+2 | 332 | 0.656908 | 1109.660

1+2+3 | 422 | 0.565380 | 1213.949

2+3 | 323 | 0.667128 | 1096.374


Table 84


No | Case | Subject

1 | C001 | Beam restrained at the bottom flange only

2 | C005 | Fully restrained beam and transverse web resistance

3 | C007 | Beam restrained at the supports and load points

4 | C009 | Combined bending and eccentric torsion

5 | C011 | Pin ended column without intermediate restraint

6 | C012 | Column with a mid height restraint

7 | C013 | Column under compression and biaxial bending

8 | C014 | Beam column with a midpoint restraint

9 | C015 | Lower storey column in simple construction

10 | C017 | Partial depth end plate under tying force


Table 85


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


Table 86


Bolt | Standard hole | Tensile stress area | Single shear at ULS | Tension at ULS

M20 | 22 mm | 245 mm² | 94.080 kN | 141.120 kN

M24 | 26 mm | 353 mm² | 135.552 kN | 203.328 kN


Table 87


Section | Depth h | Width b | Web thickness | Flange thickness | Root radius | Area in mm²

406 × 178 × 74 UKB | 412.8 | 179.5 | 9.5 | 16.0 | 10.2 | 9450

533 × 210 × 92 UKB | 533.1 | 209.3 | 10.1 | 15.6 | 12.7 | 11700

305 × 305 × 137 UKC | 320.5 | 309.2 | 13.8 | 21.7 | 15.2 | 17400

305 × 305 × 118 UKC | 314.5 | 307.4 | 12.0 | 18.7 | 15.2 | 15000

254 × 254 × 73 UKC | 254.1 | 254.6 | 8.6 | 14.2 | 12.7 | 9310


Table 88


No | Case | Subject

21 | C031 | Heavy UC base under compression and shear

22 | C032 | RHS base under compression and shear

23 | C033 | CHS base under compression and shear

24 | C035 | Full depth compression stiffeners

25 | C038 | Morris stiffeners for column panel shear

26 | C047 | Pin ended SHS column

27 | C048 | Laterally restrained RHS beam

28 | C049 | Lateral torsional buckling of the RHS beam

29 | C050 | SHS under compression and biaxial bending

30 | C051 | SHS top chord under compression and bending


Table 89


Hot finished section | A mm² | Iy mm⁴ | Iz mm⁴ | Wpl y mm³ | IT mm⁴

SHS 200 by 200 by 6.3 | 4840 | 30100000 | 30100000 | 350000 | 46500000

RHS 250 by 150 by 16 | 11500 | 88800000 | 38700000 | 906000 | 88700000

SHS 150 by 150 by 6.3 | 3580 | 12200000 | 12200000 | 192000 | 19100000

SHS 150 by 150 by 5 | 2870 | 10000000 | 10000000 | 156000 | 15500000


Table 90


No | Case | Subject

31 | C052 | SHS column in simple construction

32 | C054 | RHS edge beam under eccentric permanent load

33 | C057 | Sway sensitivity of a braced building

34 | C058 | UC beam under an eccentric suspended load

35 | C059 | Crane runway beam with torsion and warping

36 | C061 | Channel lintel with a noncomposite support plate

37 | C062 | RHS lintel with a noncomposite support plate

38 | C063 | S460 tension member and bolted and welded connection

39 | C064 | S690 RHS top chord

40 | C065 | S460M internal column and weight comparison


Table 91


No | Case | Subject

41 | C075 | Effective properties of an unequal-flange lipped channel

42 | C076 | Back-to-back channel wall stud

43 | C078 | Cold-formed portal column under compression and bending

44 | C085 | Double-angle tension member and connections

45 | C086 | HEB 340 internal column

46 | C088 | IPE 450 frame beam under a top-flange load

47 | C091 | Stainless steel CHS column

48 | C094 | Staggered stainless steel angle connection

49 | C095 | Stainless steel plate girder with a load stiffener

50 | C096 | Stainless steel girder under a new concentrated load


Table 92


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


Table 93


No | Case | Assessment

11 | C106 | Bearing column splice and vertical tying

12 | C016 | Opposing beam connections with flexible end plates

13 | C046 | SHS tension member with a bolted tee connection

14 | C066 | Hybrid welded plate girder

15 | C107 | Stainless steel channel supporting a stair flight

16 | C097 | Stainless steel RHS column at ambient temperature and in fire

17 | C055 | Welded hollow section roof truss

18 | C008 | Restrained UKC beam using supplied critical moments

19 | C006 | Restrained UKB beam using supplied critical moments

20 | C080 | HEB column protection for 90 minutes of standard fire


Table 94


No | Case | Assessment

21 | C003 | Roof and end bay bracing actions

22 | C090 | HEB 320 beam column under compression and major axis bending

23 | C079 | Unprotected steel temperature and gypsum board protection

24 | C108 | Non bearing column splice with flange and web cover plates


Table 95


Question | Assessment | Governing result or qualification

C039 | Pass in stated scope | Category B SLS slip and developed ULS splice checks pass

C041 | Stiffeners required | Unstiffened local components fail; fixed stiffener plates pass; attachment welds remain unspecified

C110 | Pass in stated scope | Rod gross resistance 539.96 kN; weld alternatives pass at amplified 400 kN

C111 | Pass in stated scope | Bolt shear resistance 135.55 kN exceeds 80 kN; assessed plates and welds pass

C112 | First yield fails | Pure moment in the elastic L section gives 4.050 kN m below 5.000 kN m

C114 | Pass in stated scope | Developed bolted checks pass; web bolt ULS slip utilization 0.669

C115 | Pass in stated scope | Bolts, plates, secondary web and supporting welds pass

C116 | Conditional weld detail | Nominal lower PPBW and other developed checks pass; additional opening eccentricity is unresolved

C117 | Conditional weld detail | Nominal lower PPBW passes; connecting plate is locally Class 1; opening eccentricity is unresolved

C118 | Stiffeners conditional | Diagonal welds and chord web pass; effective web participation and stiffener attachments require the stated conditions

C119 | Pass in stated scope | Specified haunch model passes; secondary access cut web shear utilization 0.938

C121 | Pass in stated scope | Governing listed utilization 0.588 for the eccentric supporting C weld

C122 | Pass in stated scope | Eccentric weld utilization 0.545; supporting wall hierarchy passes

C123 | Assigned strength passes | Weld and web pass numerically; matching consumable conformity is unresolved for S275 weld metal joining S355

C124 | Enhanced value conditional | Full engagement gives 427.67 kN m; plate coverage is deficient; original web lower bound 279.40 kN m