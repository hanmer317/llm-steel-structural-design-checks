[p1] Structural Design Verification

[p2] Logic Batch 4 Questions 31 to 40

[p3] This document gives independent English worked solutions for the next ten questions in the supplied sequence. It covers simple columns, torsion and warping in beams, frame sway stability, a tension connection and high strength steel members. Each solution states its method, numerical checks and engineering conclusion.

[p4] C058 passes the developed strength checks but exceeds the adopted SCI advisory twist limit. C065 passes for the storey between the two beam levels, but the same section fails below the lower level. The other conclusions include the connection, loading or serviceability conditions identified in the relevant solution. These conditions are part of the answers.

[p5] Source tasks: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx. Case identifiers retain the supplied order. No case specific worked answer has been used.

[p6] Common design basis

[p7] Standards and units

[p8] References [1] to [15] are listed at the end. Use the first generation Eurocodes and relevant UK National Annexes. Unless a value is already supplied at ULS, permanent building loads use  under BS EN 1990 Expression 6.10 [4]. C054 instead uses its expressly prescribed Expression 6.10b. Serviceability calculations use characteristic loads with action factors 1.0.

[p9] The UK resistance factors are  [1, 6.1 and UK NA] and  for bolts, welds and net section rupture [1, 6.2.3; 2, 2.2 and UK NA]. Use  and  N/mm² [1, 3.2.6]. Calculations use mm, N and N/mm² internally; reported forces and moments are converted to kN and kNm. Subsequent calculations retain unrounded values.

[p10] Thickness dependent yield strengths follow the product standards, as required by the UK NA to [1, 3.2.1] and [3, Note 5.1]. Adopt  for the S355 hollow sections, 275 for the 14.2 mm S275 flange in C058, and conservatively 265 throughout the 17.4 mm S275 UB and 16.5 mm S275 channel in C059 and C061. The 40 mm S355 connection plate uses  and  N/mm² [11, Tables 7 and 8]. The 23.8 mm S460M flange uses  N/mm² [12, Table 4].

[p11] Flexural and lateral torsional buckling

[p12] For compression members, [1, 6.3.1.2 and 6.3.1.3, Equations 6.49 to 6.51] gives:

[p16] For the fork supported beams, take  and use the elastic critical moment expression in [3, Note 8.1; 8, Section 2]:

[p18] Here  is positive for a destabilizing load above the shear centre. For a UDL, select  and  [8, Table 3.1, fork supports and free warping]. For RHS take , which neglects beneficial warping stiffness. For the channel, symmetry about its horizontal axis makes the additional Wagner asymmetry term zero; the applied transverse eccentricity is treated separately as torsion. C059 uses the supplied  kNm instead of recomputing it.

[p19] Use elastic bending resistances for all torsion beam checks, even where the section is Class 1. Thus  and . This avoids relying on plastic redistribution in the torsion analysis.

[p21] For RHS and channels, use the conservative general curve d, , under [1, 6.3.2.2, Tables 6.3 and 6.4]:

[p24] For the rolled UC and UB, use [1, 6.3.2.3 and UK NA], with , , curve b for  and curve c for :

[p27] Omit the optional beneficial moment distribution modification to ; this is conservative.

[p28] Elastic torsion and combined resistance

[p29] Use Vlasov elastic torsion with twist prevented and warping free at the supports [5, Sections 2.1 to 2.4 and Appendix C]. With twist , bimoment , warping torque  and St Venant torque :

[p32] For RHS use the tabulated torsional modulus : . At any section, conservatively add the absolute direct stresses and the absolute shear stresses before checking [1, 6.2.1(5), Equation 6.1]:

[p34] Include the minor axis component , in addition to any applied horizontal bending [5, 3.1 and 3.2]. For an I section, write the bimoment as an equivalent flange moment  and take the elastic flange resistance conservatively as . The member interaction from [5, 3.2; 7, Annex A] is used with conservative  and :

[p37] For the channel use its actual maximum warping stress in an elastic envelope, with coefficient 1.0 on the warping term, as explained in C061. This is a conservative engineering extension of the elastic stress and stability checks, not a quoted channel specific Eurocode equation.

[p38] Loads at the bottom flange have a stabilizing effect which may be ignored. Loads above the shear centre require allowance for increased eccentricity [5, 3.3]. The solutions below include this explicitly.

[p39] Serviceability criteria

[p40] For the masonry lintels, adopt  for vertical displacement and 2° for twist as stated assessment screens. The former is an engineering selection; the latter is advisory guidance in [5, 3.4.1]. Neither is a universal Eurocode masonry criterion. Wall stiffness, finishes, lateral restraint and movement tolerances must determine the project acceptance criteria. C059 instead uses the crane runway limits in [7, Tables 7.1 and 7.2].

[p41] C052 SHS column in simple construction

[p42] Load interpretation and nominal moments

[p43] Verify AB only, using the supplied simple construction model, a pinned base and lateral restraint at B in both directions. Adopt  mm, without credit for rotational restraint from the column above. The upper storey is 3000 mm long and has the same 150 by 150 by 5 hot finished S355 SHS. The vertical actions are already design values.

[p44] Under the UK simple column convention, locate flexible end plate reactions 100 mm outside the column face [6, Section 1 and background; 13, general simple column guidance]. Therefore:

[p47] Beams 1 and 3 act on opposite faces along the y direction, producing opposing moments about z. Beam 2 produces moment about y:

[p50] The stiffness ratio is . Adopt equal moment distribution above and below B, as permitted by the UK simple construction convention [13]:

[p53] Both moments decrease linearly to zero at the pinned base, giving . No frame sway moment is introduced into the specified braced simple construction model.

[p54] Classification and section resistance

[p55] P363 Table B-20 [3] gives  mm²,  mm⁴ and  mm³. With :

[p57] The uniform compression Class 1 and Class 2 limits are  and  [1, Table 5.2]. The section is Class 2.

[p60] A conservative linear cross section check, avoiding any benefit from a nonlinear biaxial interaction [1, 6.2.1(7)], gives:

[p62] Flexural buckling and simple column interaction

[p63] Hot finished S355 SHS uses curve a, , about both axes [1, Tables 6.1 and 6.2]:

[p69] The SHS does not require an LTB reduction [3, Note 8.2.1], so  kNm. SN048b Section 2.2.5 permits its simplified interaction for a pin ended moment diagram when :

[p71] All other SN048b conditions are met: a Class 2 RHS, linear moment diagrams and lateral restraint in both directions at the floor. Its Section 1 expression gives:

[p73] Conclusion. The prescribed SHS is adequate between A and B under the stated simple construction assumptions. Member interaction governs at 0.811. The floor restraints and flexible connections must provide the assumed load paths.

[p74] C054 RHS edge beam under eccentric permanent load

[p75] Prescribed combination and section properties

[p76] Use BS EN 1990 Expression 6.10b only, as required. The UK value is  [4, UK NA, Table NA.A1.2(B)]:

[p82] Adopt hot finished geometry for the specified 250 by 150 by 8 RHS; this is consistent with the stated self weight. P363 Table B-26 [3] gives  mm², ,  and  mm⁴, ,  and  mm³. The wall thickness gives  N/mm².

[p83] The flange ratio is  and the bending web ratio is  [1, Table 5.2]. The section is Class 1; use elastic resistance throughout this solution.

[p84] Torque and twist

[p85] The centred blockwork and self weight cause no initial torsion. The brickwork gives:

[p88] For a closed RHS with both ends prevented from twisting [5, 2.1 and Appendix C]:

[p92] For a conservative upper bound on load height effects, place all vertical loads 125 mm above the shear centre, including loads actually applied lower down. A uniform added torque based on maximum twist bounds the actual varying added torque. If , solve  [engineering bound implementing 5, 3.3]:

[p99] Combined section resistance and stability

[p100] Under [1, 6.2.6(3)], the RHS major axis shear area is:

[p102] For the elastic combined stress check, bound the first moment by  mm³. The two webs share vertical shear, so [1, 6.2.6(5)]:

[p105] Using maxima together is conservative because the maximum bending moment and torque occur at different sections:

[p108] For the unrestrained 6 m length, use the common  expression with , ,  mm and :

[p114] General curve d gives ,  and  kNm. A conservative linear biaxial member check gives:

[p116] Serviceability and end connection requirements

[p120] Each end connection must transfer  kN and a torsional reaction of at least 3.097 kNm while preventing twist. The four corner bolt holes and an all around weld symbol do not establish slip resistance, bolt capacity, plate bending or weld resistance: bolt grade and coordinates, plate thickness, weld size and the mating support are missing. Those checks cannot be assigned numerical resistances from the supplied detail.

[p121] Conclusion. The RHS member passes the developed ULS checks and the adopted serviceability screens. Complete assembly adequacy remains conditional on a verified torsion resisting end connection and agreed masonry movement criteria.

[p122] C057 Sway sensitivity of the braced building

[p123] Combination and imperfection forces

[p124] Assess the single wind leading ULS combination requested, using [4, Expression 6.10 and UK NA]. Take , , office  and low altitude snow  [4, Table A1.1 and UK NA]. There are three occupied floors and one roof, each of area:

[p129] Under [1, 5.3.2(3) and (7)], the specified reduction factors give:

[p133] Each end bracing system receives half of every imperfection force and half of the wind. Its total wind action is  kN. Gravity contributing to sway is also half of the whole building gravity; using only the 6 m braced bay gravity would omit the destabilizing effect of the other columns.

[p134] Explicit wind distribution assumption

[p135] The question supplies the total wind resultant and the displacements, but not the wind force at each level. Adopt uniform pressure over height, lumping each storey strip at its upper floor. Thus distribute the 693.75 kN per bracing system in proportion to the storey heights 5.0, 4.5, 4.5 and 4.5 m. Treat the supplied computer displacements as corresponding to this adopted load distribution and combination. The resulting assessment is conditional on that consistency; the total wind resultant alone cannot determine all storey shears.

[p138] Storey stability parameter

[p139] Use the approximate storey criterion in [1, 5.2.1(4), Equation 5.2]:

[p141] Here  is the sum of horizontal level forces at and above the storey,  is the corresponding gravity carried through that storey and  is relative storey drift, not the absolute floor displacement. For example, at the second storey:

[p146] For elastic global analysis, first order analysis is adequate when  [1, 5.2.1(3)]. All four storeys satisfy this condition. The governing storey is the second, not the storey with the largest absolute displacement. The indicative maximum sway amplification is:

[p148] Conclusion. The building is not sway sensitive for this wind leading combination under the stated load distribution interpretation. Second order sway amplification need not be included in the elastic analysis. Confirm that the supplied drifts arise from the same combination and force distribution; this result does not verify other load combinations or bracing member strength.

[p149] C058 UC beam under an eccentric suspended load

[p150] Model and design actions

[p151] Use a simply supported 4000 mm beam with twist prevented and warping free at both ends. No reliable end warping restraint is credited. The 74 kN permanent load acts 75 mm transversely from the web at midspan, through a 27 mm bottom flange hole. The bottom load is stabilizing; conservatively ignore that benefit [5, 3.3].

[p152] P363 Tables B-8 and B-9 [3] give the 254 by 254 by 73 UKC: , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  and  mm³. P385 Table A.2 [5] gives maximum normalized warping ordinate  mm² and  mm⁴. Use the P363 stiffness values consistently despite minor rounding differences between the publications.

[p153] With , . The flange ratio is ; the web ratio is  [1, Table 5.2]. The gross section is Class 1, but elastic section resistance is adopted.

[p158] Independent torsion and warping solution

[p159] For a central point torque, let  mm. The fork support solution derived from the common differential equations is [5, 2.3 and Appendix C]:

[p167] Immediately beside the point torque,  kNm and . Thus St Venant torque cannot be equated to the total torque at every section.

[p173] Elastic combined stress and member stability

[p174] The largest direct stress envelope occurs at midspan:

[p176] For vertical shear, use the elastic expression  [1, 6.2.6(5)], with the conservative rectangular component first moment:

[p178] Conservatively place the remaining root fillet area,  mm², at the largest available web ordinate:

[p180] Immediately beside midspan,  kN and  N/mm². Conservatively place this web maximum together with the maximum flange direct stress and warping shear:

[p182] The maxima at the supports must not be combined with the midspan moment as though they occurred together. Evaluate the envelope along each half span using:

[p185] Use  and . Substitution in the common stress envelope gives:

[p186] Evaluation of the continuous functions on the half span gives the maximum at 2000 mm. The gross section passes narrowly on this deliberately conservative elastic envelope.

[p187] For LTB, take , conservatively ignoring beneficial moment gradient, and , ignoring the stabilizing bottom load. Substitution in the common expression gives:

[p192] The rolled section ratio is , so select curve b,  [1, 6.3.2.3 and Table 6.5]. The common rolled section equations give:

[p197] Bottom flange hole

[p198] The tension flange hole cannot be ignored under [1, 6.2.5(4)]:

[p201] Check the net flange explicitly. Conservatively assign all major axis bending to the flange couple. Take the hole centre at  mm, with gross flange edges at  mm. The net area and centroid are:

[p204] The net flange plastic neutral axis is  mm. Integrating the two remaining intervals gives:

[p206] Use the net rupture design stress  N/mm² [1, 6.2.3 and 6.2.5]. A conservative linear axial and bending interaction of the remaining flange provides a lower bound to its plastic stress block capacity:

[p209] Take the adverse sign of the centroid shift:

[p214] This is an explicitly conservative engineering net flange interaction, not an additional Eurocode equation. The gross yielding and member checks above remain necessary. Rod, nut or washer bearing and local flange bending at the load introduction require their actual dimensions, which are not supplied.

[p215] Serviceability and conclusion

[p218] Vertical deflection is small, but the twist exceeds the adopted 2° advisory screen in [5, 3.4.1]. It also produces approximately  mm of additional vertical movement at the eccentric rod position.

[p219] Conclusion. Gross section strength, the explicit net flange check and member stability pass under the adopted model. The beam does not satisfy the adopted twist screen. A project limit allowing 2.207° would be needed to accept its rotation, or the torsion response would need to be reduced. The rod load introduction detail remains to be verified.

[p220] C059 Crane runway beam with torsion and warping

[p221] Beam model and wheel position

[p222] Use the specified S275 533 by 210 by 101 UKB, simply supported over 7500 mm, with fork supports and free end warping. Retain the supplied wheel positions  and 6000 mm, both 3 kN horizontal forces acting in the same direction. The given 50 kN vertical wheel forces and 2 kN/m UDL are already ULS values.

[p223] P363 Tables B-4 and B-5 [3] give , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  and  mm³. P385 Table A.1 [5] gives  mm² and  mm⁴. Use  N/mm² throughout, conservatively taking the flange thickness strength.

[p224] The flange ratio 4.99 is below , and the web bending ratio 44.1 is below . The section is Class 1 [1, Table 5.2]; use elastic resistance.

[p228] The horizontal reaction is  kN, giving:

[p230] For two moving equal wheels and no UDL, the maximum moment position is exactly the supplied 3 m and 6 m. Including the specified UDL shifts the continuous optimum slightly. If the first wheel is at  m,  and . Hence:

[p233] The full checks below retain the prescribed arrangement, for which  and the torsion datum were supplied. The 0.03924 kNm increase in the moving load envelope changes the governing member interaction by less than 0.001 and does not change the conclusion.

[p234] Torsion including destabilizing wheel height

[p235] The elastomeric pad requires the vertical reaction to act at top flange level [7, 6.3.2.2(2)]. The horizontal force acts at rail level:

[p239] An independent Green function solution allows direct superposition [5, Section 2 and Appendix C]. For a point torque  at , let  and :

[p242] Applying a unit torque at each wheel gives the wheel rotation flexibility matrix, in rad/Nmm:

[p244] Without vertical load feedback, the wheel rotations are 0.0148449 and 0.00982167 rad, and the maximum bimoment is  Nmm² at the left wheel. The additional torque from vertical wheel load is  [5, 3.3]. Solve it directly in the small rotation elastic model:

[p250] Superposing these torques gives  Nmm² at the left wheel. For the ULS secondary bending component, use the maximum rotation from the continuous solution, 0.0189572 rad; this is slightly greater than  rad.

[p254] Cross section resistance and LTB interaction

[p255] Use the source supplied maximum St Venant torque of 0.6 kNm at the right support for the prescribed first order torsion. The added top load feedback contributes a further 0.116463 kNm at that support; retain the supplied value and add this increment conservatively:

[p258] The shear area and conservative shear stress are [1, 6.2.6(3)]:

[p260] Use elastic web shear in the combined stress check. The rectangular component first moment is  mm³. Conservatively add the remaining 171.48 mm² root area at  mm:

[p263] The right support warping torque from the superposition is 0.720469 kNm, giving:

[p265] Use the maxima together as a conservative section envelope:

[p268] Use the prescribed  kNm. Since , select rolled section curve c,  [1, 6.3.2.3 and Table 6.5]:

[p275] The common Annex A interaction [7, Annex A; 5, 3.2] gives:

[p277] Local wheel force resistance

[p278] Check web patch loading under [7, 6.5; 10, Section 6]. Use a deliberately conservative stiff bearing length , taking no load spreading benefit from the rail or pad. The clear web depth is  mm; adopt an unstiffened panel length  mm and load case a of [10, Figure 6.1]:

[p281] With the conservative common yield strength 265 N/mm², [10, 6.5, Equations 6.8 to 6.10] gives:

[p283] Select the  branch and verify it below:

[p286] The selected  branch is therefore consistent. Under [10, 6.4], :

[p288] The wheel load spacing of 3000 mm greatly exceeds the effective length, so individual wheel patches do not overlap. The moment interaction is [10, 7.2, Equation 7.2]:

[p290] Here  kNm is used only for this prescribed local interaction; the global torsion analysis remains elastic. Also, , so excessive web breathing can be neglected under [7, 7.4(3)]. Support bearing, rail fastening, local rail contact stresses and fatigue require the actual rail, pad, end support and crane duty details.

[p291] Serviceability

[p292] Adopt characteristic forces by dividing the supplied ULS forces by 1.35:  kN,  kN and  kN/m [9, Annex A, Table A.1]. This assumes the supplied design values use that adverse crane factor. Any dynamic enhancement already included is retained, conservatively, rather than removed without data. SLS factors are 1.0 [9, A.3.2].

[p293] Recompute the torsion feedback with  Nmm and  kNm. The same matrix equation gives:

[p295] Use the specified SLS central rotation relationship:

[p297] For a point force  at , the simply supported deflection at  is:

[p299] For , reflect the coordinates. Add the two point load functions and . Substitution of the given wheel positions and section stiffness gives maximum vertical ULS elastic deflection 5.78306 mm at  mm, and horizontal ULS elastic deflection 7.05776 mm at  mm. Thus:

[p302] Include rail movement due to twist, using the sum of maxima as an upper bound:

[p304] Under [7, Tables 7.1(a) and 7.2(a)], the horizontal rail limit is  mm and the vertical limit is  mm. Both checks pass.

[p305] Conclusion. The prescribed beam passes the developed global ULS, wheel patch and SLS checks under the stated reconstruction of characteristic loads. This does not establish fatigue adequacy or the resistance of unspecified rail and support details. The supplied wheel arrangement and  have been retained; the small UDL induced shift of the moving load moment maximum does not affect the result.

[p306] C061 Channel lintel with a support plate

[p307] Geometry and loading interpretation

[p308] Check the 300 by 100 by 46 UKPFC over 5000 mm. Both ends prevent twist and permit warping; there is no intermediate lateral restraint. The 240 by 10 plate carries the outer leaf but contributes no composite member stiffness or bending resistance. Use the expressly prescribed outer leaf load  kN/m, overriding the 5.18 label in this case only. The inner leaf is  kN/m and channel self weight is 0.45 kN/m.

[p309] Take coordinate  at the outer left web face, positive towards the channel opening. The outer leaf centroid is  mm; the inner leaf centroid is  mm. The plate extends from  to  mm, so its centroid is  mm.

[p310] P363 Tables B-42 and B-43 [3] give , , , ,  mm;  mm²; , ,  mm⁴;  mm⁶;  and  mm³. The shear centre is 36.8 mm outside the web centreline:

[p312] P385 Table A.3 [5] gives centroid to shear centre distance 62.7 mm, so  mm. Its normalized maximum warping ordinate and statical moment are  mm² and  mm⁴. Use P363 stiffnesses consistently; recalculate  rather than using P385’s value based on its slightly different .

[p313] Include the previously unspecified plate self weight, derived using steel unit weight 78.5 kN/m³ [BS EN 1991-1-1, Annex A]:

[p319] Torque about the shear centre

[p320] Calculate torque about S, rather than the centroid, and retain the signs of opposing load eccentricities [5, 2.5]:

[p323] The following resistance calculations use absolute torque. For uniform torsional loading and free warping ends [5, Section 2 and Appendix C], let :

[p327] Without load height feedback, the characteristic maximum twist is:

[p330] As a conservative bound where application heights are not fully dimensioned, place all vertical load 150 mm above S and ignore stabilizing load height effects. Bound the added torque by using the maximum rotation uniformly over the beam. This gives:

[p335] Substitution of  Nmm/mm into the elastic torsion expressions gives:

[p340] Classification and combined section resistance

[p341] Use  N/mm² throughout, conservatively based on the 16.5 mm flange. The flange ratio 4.61 is below  and the web bending ratio 26.3 is below  [1, Table 5.2]. The section is Class 1; use elastic resistance.

[p345] For a conservative channel shear bound, use the maximum warping statical moment with the minimum wall thickness, 9 mm:

[p347] The channel shear area is [1, 6.2.6(3)]:

[p349] For elastic web shear, the rectangular first moment is  mm³. Bound the residual root fillet area by placing  mm² at  mm:

[p354] The shear maxima have been added at their worst values, even though their locations and stress components do not all coincide.

[p355] Lateral torsional buckling

[p356] Use the full unrestrained length, , ,  mm and the tabulated channel ,  and . The common elastic critical moment expression gives:

[p362] General curve d gives:

[p365] Use the actual channel warping stress in a conservative elastic stability envelope based on [5, 3.1 and 3.2]. Take coefficient 1.0 on the warping term, exceeding the 0.7 upper bound used for an I section flange; also use maximum moments and stresses together:

[p368] This stated elastic channel envelope is an engineering application of the SCI combined torsion method; the independently checked elastic stress and LTB resistances are both retained.

[p369] Plate bending and serviceability

[p370] Assume the support plate is S275 and that its attachment provides an effective support line at the outer web face. These are necessary detail assumptions. The characteristic outer leaf load line is 131 mm outside that line. For a 1 m longitudinal strip:

[p373] This checks transverse plate bending, without adding the plate to the channel section properties. The attachment must transmit 6.075 kN/m outer leaf load, plate self weight and the stated cantilever moment. Its unspecified weld size prevents a weld resistance check. The 102 mm leaf overhangs the plate edge by 22 mm; its resultant remains on the plate, but actual masonry bearing and edge detail require confirmation.

[p377] However, rotation of a 2 m wall would correspond to approximately  mm movement at its top if the wall followed the lintel rigidly. That is a movement estimate, not an assumed wall deformation mechanism or an accepted masonry limit.

[p378] Conclusion. The developed member strength and plate bending checks pass. The selected vertical displacement and 2° twist screens pass, but actual masonry compatibility remains conditional on the wall restraints and permitted movement. Verify the support plate welds and the torsion resisting end connections; each end must carry approximately 27.467 kN vertical force and 0.494 kNm torque under the conservative model.

[p379] C062 RHS lintel with a support plate

[p380] Section and actions

[p381] Use the specified 300 by 100 by 8 S355 RHS over 5000 mm, with twist prevented and warping free at both ends. The 240 by 10 underside plate is noncomposite. In this case retain the figure’s outer leaf load of 5.18 kN/m, together with 3.00 kN/m inner leaf and 0.47 kN/m RHS self weight. Do not carry the C061 load override into this question.

[p382] Adopt hot finished geometry, consistent with the stated self weight. P363 Table B-26 [3] gives  mm²; , ,  mm⁴; ,  and  mm³. Take  N/mm². The flange ratio is  and the web bending ratio is ; the section is Class 1 [1, Table 5.2].

[p383] The transverse coordinates relative to the left RHS face are the same as C061: outer leaf −131 mm, inner leaf +65 mm and plate centroid −40 mm. For the RHS, both shear centre and centroid are at +50 mm. Plate self weight is again  kN/m.

[p388] Torque and combined resistance

[p389] The initial torque per unit length is:

[p392] The closed RHS twist without load height amplification is:

[p394] Use the same conservative all loads at upper face bound as C061, now with  mm. With  rad/(kNm/m):

[p402] For elastic shear, use the conservative first moment bound  mm³. The two webs share vertical shear:

[p407] Lateral torsional buckling

[p408] Use the conservative common UDL expression with , ,  mm and . Its numerical substitution is:

[p414] General curve d gives:

[p418] Plate and serviceability checks

[p419] For the same explicitly assumed S275 plate and support line at the left RHS face:

[p422] The weld attachment must transmit the outer leaf design load  kN/m, plate self weight and the calculated cantilever moment. Weld dimensions are not supplied. As in C061, the 22 mm masonry edge overhang requires an actual bearing detail.

[p426] The corresponding rigid wall top movement estimate is  mm. This is much smaller than the channel result, but still requires an agreed masonry tolerance.

[p427] Conclusion. The RHS member, the assumed S275 plate in transverse bending, and the selected serviceability screens pass. Final assembly acceptance requires the plate weld, end connections and masonry bearing detail. Each end must transfer approximately 29.830 kN vertical reaction and 3.077 kNm torque.

[p428] C063 S460 tension member and connection

[p429] Geometry and material selections

[p430] Verify the prescribed cold formed 120 by 120 by 6.3 SHS, 160 by 545 by 40 S355 plate, six M30 grade 8.8 bolts and four 275 mm longitudinal fillet welds with 8 mm legs under  kN. Treat the bearing connection as Category A under [2, Table 3.2], with one shear plane per bolt and threads in the shear plane. The mating connected part must provide at least the same bearing and net section resistance as the plate checked here; its dimensions are not supplied.

[p431] The bolt layout has two transverse lines, each of three bolts: end distance 60 mm, longitudinal pitches 75 mm, transverse gauge 80 mm and side distances 40 mm. The bolt region length is  mm, followed by the 275 mm weld region, giving  mm.

[p432] For the SHS geometry, explicitly adopt nominal cold formed radii  mm and  mm [BS EN 10219-2, Annex A, rounded corner section formula]. Because an exact section area is not supplied, the radii are a declared geometric selection; confirm the manufacturer’s area for final procurement.

[p434] Adopt  N/mm² and the conservative  N/mm² lower grade value for S460 hollow section material [1, Table 3.1 continued]. For the 40 mm S355 plate take  and  N/mm² [11]. The weaker S355 ultimate strength governs the weld resistance.

[p435] Member and plate tension resistance

[p436] For an intact gross SHS section [1, 6.2.3(2)(a)]:

[p439] Use normal M30 clearance holes  mm [BS EN 1090-2, normal round hole clearance table]. Through the two holes across the plate:

[p444] The straight section through a transverse bolt pair governs the plate net area. No stagger benefit is taken.

[p445] Bolt shear and bearing

[p446] For M30 coarse thread bolts,  mm². Grade 8.8 has  N/mm² and  [2, Table 3.4]. Therefore:

[p449] For plate bearing, [2, Table 3.4] gives . The transverse coefficient is:

[p451] End and inner bolt coefficients are:

[p456] Both exceed 203.333 kN. Since bearing resistance exceeds bolt shear resistance for every bolt, the group shear resistance may be obtained by summing the bolt shear resistances [2, 3.7]. Its utilization is .

[p457] The minimum end and side distances are  mm, minimum longitudinal pitch  mm and minimum transverse pitch  mm [2, Table 3.3]. The supplied 60, 40, 75 and 80 mm values satisfy them. The maximum distances intended to prevent corrosion or compression plate buckling do not govern this internal, noncorrosive tension joint [2, Table 3.3, Note 1]. The joint length in the force direction is  mm, so no long joint reduction is required [2, 3.8]. No packing or long grip reduction is introduced without such a detail.

[p458] Block tearing and welds

[p459] Consider the block enclosing both bolt lines, from the loaded plate end to the final bolt pair. With longitudinal length  mm, [2, 3.10.2] gives:

[p462] The concentric block resistance is:

[p464] Even using the eccentric block coefficient 0.5 instead of 1.0 on the net tension term gives:

[p466] For the four equal weld lines, use the simplified method in [2, 4.5.3.3], with  for the weaker S355 material [2, Table 4.1]. Conservatively take throat  mm and deduct two throats from each nominal line length [2, 4.5.1]:

[p471] Each line has  mm. The 275 mm overlap is below  mm, so the long lap weld reduction in [2, 4.11] is not required. This calculation assumes equal load sharing by four symmetric longitudinal lines.

[p472] Tube end load introduction

[p473] Four weld lines alone do not define the tube end geometry. In particular, the prompt does not state whether the 40 mm plate passes through two slots in the SHS walls, whether slot overcuts remain at a full force section, or whether reinforcement restores the tube area. It is therefore unsafe to equate the intact gross section check with complete connection adequacy.

[p474] As an explicit conditional assessment, if two unreinforced 40 mm wide slots cross a section carrying the full tension, the net tube area is at most:

[p476] Using the net rupture expression [1, 6.2.3(2)(b)] as a conservative section assessment:

[p479] Thus that unreinforced full force slot interpretation fails, despite the nominal bolt, plate and weld checks passing. A detail in which load is transferred before the reduced section, or in which reinforcement restores the section, requires its actual geometry and load path to be checked. The slot calculation is conditional; the question has not supplied such a detail as a fact.

[p480] Conclusion. The intact member, specified plate, six bolts and four weld lines pass the numerical checks developed above. Complete connection adequacy is not established without the tube end detail and mating plate information. An unreinforced two slot detail carrying the full force would be inadequate.

[p481] C064 S690 RHS top chord

[p482] Actions and section classification

[p483] Verify only the specified hot finished 200 by 120 by 8 S690 RHS. Use the supplied full truss axial force  kN, rather than trying to infer it from the two drawn diagonals. The in plane buckling length is 3600 mm; the out of plane length is 1800 mm, with lateral restraint at A, B and C. Welded joint design and alternative sections are outside the prescribed scope.

[p484] The local chord model has equal hogging end moments of −36 kNm, and an 80 kN intermediate load at B over the 3.6 m distance A to C. Loads at A and C enter at the end nodes and do not add another midspan bending term. The local end reactions to the B load are  kN. Therefore:

[p487] Thus the maximum absolute moment is 36 kNm and the maximum shear is 40 kN. The moment diagram changes sign in each half of the chord.

[p488] Use BS EN 1993-1-12 to extend the member rules to S690 [1, Section 6; 14, Sections 3 to 6]. For the 8 mm wall take  N/mm², assuming certified S690 material with that characteristic yield strength. P363 Table B-24 [3] gives the geometric properties:  mm²; ,  and  mm⁴;  and  mm³.

[p490] For the conservative uniform compression classification [1, Table 5.2]:

[p494] The section is Class 2. Use plastic cross section resistances, with elastic global analysis. No plastic global redistribution or plastic hinge mechanism is used; this distinction is required for high strength steel under [14, 5.4.3].

[p495] Cross section compression and bending

[p498] For the RHS compression and uniaxial bending approximation [1, 6.2.9.1(5), Equation 6.39]:

[p503] The major axis shear area is  mm² [1, 6.2.6(3)]:

[p506] Hence no shear reduction to bending resistance is required [1, 6.2.8(2)]. The two gross section checks are not substitutes for member buckling.

[p507] Flexural and torsional buckling

[p508] Select hot finished hollow section curve a0, , for S460 to S700 [14, application of 6.3; 15, Table 5.2]. Using the common equations:

[p511] For example,  and ; the remaining values follow directly from the common reduction equation.

[p512] The closed, doubly symmetric section has no coupled flexural torsional mode. Even neglecting all warping stiffness, its torsional elastic force is [1, 6.3.1.4; 3, Note 6]:

[p516] Torsional buckling therefore does not reduce the gross compression resistance [1, 6.3.1.2(4)].

[p517] For LTB, use the P363 RHS limiting length route [3, Note 8.2.2], conservatively taking  and neglecting the favourable moment gradient:

[p521] Thus  under the selected UK RHS limiting length route. This is a different expressly selected route from the conservative general curve d beam checks earlier in the batch.

[p522] Member interaction by Method 2

[p523] Use [1, 6.3.3(4), Equations 6.61 and 6.62; Annex B, Table B.1] for an RHS not susceptible to torsional deformation. There is no minor axis moment. For the moment diagram with equal end hogging and equal maximum sagging,  and . The concentrated load branch in [1, Table B.3] gives:

[p526] For Class 2 plastic properties, select:

[p529] Conservatively retain , without using the optional zero value for uniaxial bending. The two checks are:

[p532] Conclusion. The prescribed S690 chord is adequate for the supplied actions and buckling lengths. Major axis compression and bending interaction governs at 0.916. The result depends on the stated lateral restraints, Class 2 geometry and certified S690 properties; it does not include the excluded welded joint checks.

[p533] C065 S460M internal column and weight comparison

[p534] Separate storey forces

[p535] The balanced opposing beam reactions cancel their nominal moments, not their axial forces. For the S460M UC, the reaction lever arms are  mm from a flange face pair and  mm from a web face pair. Each opposing pair gives equal and opposite  moments, so  at each floor under the stated symmetrical loading.

[p536] The column carries 7775 kN above the upper level. Each beam level adds  kN compression. Therefore:

[p539] The column between the two shown levels must be checked at 8675 kN. The lower reactions do not act in that upper segment. If the same section continues below the lower level, its separate demand is 9575 kN. No additional permanent action is invented on top of the supplied design forces.

[p540] Section properties and thickness strength

[p541] P363 Tables B-8 and B-9 [3] give:

[p542] The S460M flange is thicker than 16 mm. Its product standard strength is  N/mm², not 460 [12, Table 4; 1, 3.2.1 and UK NA]. Conservatively use 440 throughout the target section.

[p544] The tabulated flange ratio 6.89 lies between  and ; the web ratio 20.2 is below  [1, Table 5.2]. Thus the target section is Class 2 in compression, and:

[p546] Both 8675 and 9575 kN are below the squash resistance, so member buckling is decisive.

[p547] Flexural buckling of the target column

[p548] Use the supplied 4000 mm buckling length about both axes. Since  and  mm, the first generation S460 rolled section choice is curve a about both axes,  [1, Tables 6.1 and 6.2; 15, Table 5.2]. The thickness reduction in yield strength does not change the nominal steel grade for curve selection.

[p551] For example,  and . The common reduction equation gives  and  kN.

[p552] Torsional buckling

[p553] Explicitly assume the floor framing restrains twist, with torsional buckling length  mm. The beam and floor connections must deliver that restraint. For the doubly symmetric UC, flexural torsional coupling vanishes, but pure torsional buckling still needs consideration [1, 6.3.1.4; 3, Note 6.1]:

[p557] Use curve a, consistent with the weak axis curve [1, 6.3.1.4(3)]:

[p560] Weak axis flexural buckling governs over strong axis and torsional buckling.

[p561] Storey conclusions and weight saving

[p564] The prescribed section therefore passes between the shown beam levels, with approximately 1.5% resistance margin, but fails if it is also used for the 4 m segment below the lower level with the same restraint model.

[p565] Using the actual tabulated masses, rather than rounded section names:

[p568] Conclusion. The S460M UC passes at 8675 kN between floors but fails at 9575 kN below the lower floor. Its mass saving is 24.713%, or 232.4 kg per 4 m.

[p569] References

[p570] [1] BS EN 1993-1-1:2005, including the first generation amendments and corrigenda, and its UK National Annex. Sections 3.2, 5.2, 5.3, 5.5, 6.2 and 6.3; Tables 3.1, 5.2, 6.1 to 6.5; Annex B.

[p571] [2] BS EN 1993-1-8:2005 and its UK National Annex. Sections 2.2, 3.4 to 3.10, 4.5 and 4.11; Tables 3.2 to 3.4 and 4.1. Bolted and welded connection resistance.

[p572] [3] SCI P363 Steel Building Design Design Data, 2015 reprint. Notes 5.1, 6 and 8; property Tables B-4 to B-9, B-20, B-24, B-26 and B-42 to B-43. Geometric properties, section masses and member design background. Publication.

[p573] [4] BS EN 1990:2002 and its UK National Annex. Sections 6.4 and 6.5, Expressions 6.10 and 6.10b, Annex A1 and UK NA Tables NA.A1.1 and NA.A1.2(B). Action combinations and partial factors.

[p574] [5] SCI P385 Design of Steel Beams in Torsion, 2011. Sections 2, 3 and 4; Appendix A property Tables A.1 to A.3; Appendices B and C theory and formulae. Only general guidance and property data were used. Publication.

[p575] [6] Access Steel SN048b NCCI Verification of Columns in Simple Construction A Simplified Interaction Criterion. Sections 1 and 2.2, including the pin ended applicability condition. NCCI. The simple construction concept is the one supplied in C052 with reference to SN020.

[p576] [7] BS EN 1993-6:2007 and its UK National Annex. Sections 6.3, 6.5, 7.3, 7.4 and 9; Tables 7.1 and 7.2; Annex A. Crane supporting structures.

[p577] [8] Access Steel SN003b NCCI Elastic Critical Moment for Lateral Torsional Buckling. Section 2 and Table 3.1. Elastic critical moment and load height coefficients for fork supported members.

[p578] [9] BS EN 1991-3:2006 and its UK National Annex. Annex A, Table A.1 and Section A.3. Actions induced by cranes, ULS action factors and SLS factors.

[p579] [10] BS EN 1993-1-5:2006 and its UK National Annex. Section 6, Figure 6.1, Equations 6.1 to 6.10; Section 7.2, Equation 7.2. Web resistance to transverse forces and interaction with bending.

[p580] [11] BS EN 10025-2, first generation Eurocode compatible material specification, Tables 7 and 8. Thickness dependent strengths for S275 and S355. BS EN 10219-2, Annex A, cold formed rounded corner hollow section geometry. BS EN 1090-2, normal round hole clearance table. The applicable product certificate and execution specification must confirm the adopted material and hole values.

[p581] [12] BS EN 10025-4, Table 4. Thickness dependent yield strength for S460M products, including 440 N/mm² for thickness over 16 mm and up to 40 mm.

[p582] [13] D Brown, Columns in Simple Design According to the Eurocodes, New Steel Construction, May 2012, general guidance on nominal reaction eccentricities and equal distribution when the stiffness ratio is within 1.5. Technical article. Only its general rules were used.

[p583] [14] BS EN 1993-1-12:2007 and its UK National Annex. Additional rules for extension of EN 1993 to steel grades up to S700, including material requirements and restrictions on plastic global analysis.

[p584] [15] SCI P432 High Strength Steel Design and Execution Guide, 2020. Sections 5.3 and 5.4, particularly Table 5.2, buckling curves for grades S460 to S700. Only general member design guidance was used. Publication.


Table 1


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


Table 2


Level | Wind per bracing kN | EHF per bracing kN | Total level force kN

Floor 1 | 187.500 | 14.2128 | 201.7128

Floor 2 | 168.750 | 14.2128 | 182.9628

Floor 3 | 168.750 | 14.2128 | 182.9628

Roof | 168.750 | 2.7972 | 171.5472


Table 3


Storey | h mm | Drift mm | HEd kN | VEd kN | Alpha cr

Ground to floor 1 | 5000 | 10.2 | 739.1856 | 9087.12 | 39.875

Floor 1 to floor 2 | 4500 | 10.7 | 537.4728 | 6244.56 | 36.198

Floor 2 to floor 3 | 4500 | 10.2 | 354.5100 | 3402.00 | 45.973

Floor 3 to roof | 4500 | 8.9 | 171.5472 | 559.44 | 155.043


Table 4


x from left support mm | Equivalent stress envelope N/mm²

0 | 127.182

1000 | 163.321

1500 | 209.791

2000 | 274.160


Table 5


Action | Characteristic load kN/m | y coordinate mm | y minus yS mm

Outer leaf | 4.5000 | −131.0 | −98.7

Inner leaf | 3.0000 | 65.0 | 97.3

Channel | 0.4500 | 30.4 | 62.7

Underside plate | 0.1884 | −40.0 | −7.7


Table 6


Axis | Ncr kN | Lambda | Phi | Chi | Nb Rd kN

y | 4046.081 | 0.90475 | 0.95509 | 0.79296 | 2626.299

z | 7228.571 | 0.67689 | 0.76009 | 0.90428 | 2994.972


Table 7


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


Table 8


Axis | Ncr kN | Lambda | Phi | Chi | Nb Rd kN

y | 73966.516 | 0.36666 | 0.58472 | 0.96136 | 9559.762

z | 26555.404 | 0.61193 | 0.73048 | 0.88542 | 8804.568