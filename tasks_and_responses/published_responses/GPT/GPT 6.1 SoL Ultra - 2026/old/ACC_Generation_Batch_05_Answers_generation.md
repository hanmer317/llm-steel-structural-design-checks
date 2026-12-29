[p1] ACC Generation Level Answers

[p2] Batch 5 of 5 covering questions 41 to 50 in numerical case order

[p3] These solutions complete the final ten generation-level tasks. They develop effective sections, member stability and connection resistances using the specified first-generation design basis. C078 exceeds the adopted compression and bending interaction limit. C094 has a nominal component resistance of 251.2 kN, but its flared gusset does not satisfy the Third Edition manual’s recommended maximum edge distances. The other conclusions are stated with the relevant load and detailing selections.

[p4] Calculation basis

[p5] Carbon-steel and cold-formed checks use EN 1993-1-1:2005 [R1], EN 1993-1-3:2006 [R2], EN 1993-1-5:2006 [R3] and EN 1993-1-8:2005 [R4]. The British basis is retained where required by the prompt. The stainless solutions use the Design Manual for Structural Stainless Steel, Third Edition, 2006, Part I Recommendations [R5]. Its equation numbers and material factors are retained. C096 expressly uses the 2004 draft interaction provisions identified in its calculation, rather than substituting second-generation rules.

[p6] Unless identified otherwise, lengths are in mm, stresses in N/mm², forces in kN and moments in kNm. Carbon steel uses E = 210000 and G = 81000 N/mm², EN 1993-1-1, 3.2.6; the cold-formed questions also prescribe these values. Stainless steel uses E = 200000 and Poisson ratio 0.3, hence G = 76923.08 N/mm², Third Edition 3.2.4. No enhancement from cold forming or strain hardening is credited.

[p7] For C075, C076 and C078 use the supplied gamma-M0 = gamma-M1 = 1.0 and basic yield strength 350 N/mm². For C086 use the UK values gamma-M0 = gamma-M1 = 1.0, EN 1993-1-1 UK NA.2.15. C085 and C088 use the EN recommended values 1.0 for these factors; C085 net fracture and welds use gamma-M2 = 1.25. Stainless checks use gamma-M0 = gamma-M1 = 1.10 and gamma-M2 = 1.25, Third Edition Table 2.1. These factors are not interchanged between materials.

[p8] For carbon-steel member buckling use EN 1993-1-1, 6.3.1 and Equations (6.49)–(6.50). The general LTB route is 6.3.2.2. In each case, the applicable curve, slenderness and reduction factor are calculated explicitly. Stainless buckling instead uses Third Edition Equations (5.2)–(5.5) and Table 5.1, including its different limiting slenderness lambda-zero.

[p11] Engineering selections needed to close a load path or interpret a dimension are stated beside the affected check. Numerical rounding is applied only for presentation; calculations retain unrounded values. The case identifiers preserve the numbering in the supplied question files.

[p12] Cold formed effective section method

[p13] 1 Geometry and rounded corners

[p14] For C075, C076 and C078 use the thin-wall, intersection-of-midline idealisation with the rounded-corner corrections permitted by EN 1993-1-3, 5.1(4)–(5), Equations (5.1a)–(5.1d) [R2]. The supplied h, b and c are outside dimensions. Let z = 0 at mid-depth and x = 0 on the web midline. The wider flange of C075 is the upper compression flange. The notional lengths used in this approximation are

[p18] There are four 90 degree bends. The same corner approximation is retained for the final effective section, as allowed by 5.1(5). This route deliberately retains the larger intersection widths for plate slenderness. It does not treat rounded corners as extra fully effective material. Sheet-thickness cubed contributions to bending inertia are negligible in these thin-wall section sums.

[p19] A strip from (x1,z1) to (x2,z2), length l and thickness t, contributes A = tl, x-bar = (x1+x2)/2 and z-bar = (z1+z2)/2. The following expressions give the complete summation rule used for all gross and effective properties. Thus the listed lengths, thicknesses and centroids permit independent reproduction.

[p24] 2 Local and distortional buckling

[p25] EN 1993-1-3, 5.5.2, refers local plate buckling to EN 1993-1-5, 4.4 and Tables 4.1–4.2 [R2, R3]. The uniform compression flange uses k-sigma = 4, with half of its effective width at each edge. The single lip uses the outstand reduction, with the special k-sigma from EN 1993-1-3, 5.5.3.2(5), Equation (5.13).

[p32] The effective edge stiffener comprises be2 of flange plus the effective lip ce. Let s = be2+ce and apply the same corner approximation to its one bend: delta-s = 0.43r/s. With the flange at local z = 0, the centroid of this L-shaped part is z-s = −ce²/(2s). Its sharp inertia is t ce³/3 − ts z-s². Its horizontal centroid arm from the web is b-arm = [be2(B−be2/2)+ce B]/s.

[p35] This is EN 1993-1-3 Equation (5.10b): kf = 1 for symmetric uniform compression and kf = 0 when the opposite flange is in tension. The two stages are calculated separately in C078. Use Equations (5.15), (5.12) and (5.17) for the stiffener stress, reduction and effective thickness. The optional refinement of the distortional reduction is omitted, as expressly permitted by 5.5.3.2(3); the first reduction is retained conservatively.

[p39] C075 Effective lipped channel in major axis bending

[p40] 1 Geometrical applicability

[p41] Use the prescribed steel core thickness 0.96 mm, not the 1.00 mm coated nominal thickness. The 47 mm flange is in compression. For the conventional horizontal major-axis property calculation, compression in that flange is treated uniformly; its local and distortional widths are based on the full yield stress. The small asymmetry and product of inertia are reported rather than discarded.

[p44] Both lip ratios lie between 0.2 and 0.6 and the bends are 90 degrees: EN 1993-1-3, 5.2, Table 5.1, Equation (5.2), and 5.5.3.2(1). The large-radius test-only threshold in 5.1(6) is r > 0.04tE/fyb; here 0.04(0.96)(210000)/350 = 23.04 mm > r = 3 mm. The calculation route applies.

[p45] 2 Gross section

[p48] The five sharp-model strips are the web H at x = 0, upper flange B1 at z = H/2, upper lip C at x = B1, lower flange B2 at z = −H/2 and lower lip C at x = B2. Both lips point inward. Apply the shared strip sums.

[p52] 3 Compression flange and lip

[p53] For major-axis bending with kf = 0, apply the preceding local and distortional rules [R2, 5.5.3; R3, Table 4.1–4.2].

[p63] 4 Effective web

[p64] For the web use the compression-flange effective section and iterate the web stress ratio and effective centroid under EN 1993-1-3, 5.5.2(3). The iteration starts with the effective compression flange and gross web. Its converged values are shown; both the first and final iterations are retained below.

[p70] The retained web strips are z = −74.52000 to 17.00653, and z = 54.53930 to +74.52000 mm, each at full thickness 0.96 mm. The first strip includes the whole tension zone. The compression flange retains be1 at full thickness next to the web; be2 next to the lip and ce of lip use t-red.

[p71] 5 Resulting effective section

[p75] Conclusion. Aeff = 192.24 mm², Iy,eff = 0.62732 × 10⁶ mm⁴ and Wtop = 7131.5 mm³. Retain Iyz = −1454.49 mm⁴ in a subsequent unsymmetrical bending calculation.

[p76] C076 Back to back wall stud in compression

[p77] 1 Applied compression

[p78] The 7 kN upper-level force is already ULS and is not factored again. Adopt the conservative interpretation of an internal supporting wall: equal 6 m joist spans deliver end reactions from both sides, one joist per 0.6 m stud tributary width. A one-sided floor produces the smaller value shown. EN 1990, 6.4.3.2, Expression (6.10), is used with the supplied factors 1.35 and 1.50 [R8].

[p82] 2 Gross built up section

[p85] The rigid back-to-back connection is taken to develop full composite action. In the thin-wall idealisation the two web midlines coincide, with two thickness-t web contributions. No separation gap is credited. The built-up I-section is doubly symmetric and its shear centre coincides with its centroid. Individual-channel separation or connector slip is excluded by the prescribed rigid connection.

[p88] For global torsion conservatively sum the St Venant constants of the two original sheets, without the more favourable solid-double-thickness web term. The shared corner corrections are retained. For the symmetric I-shaped thin-wall path, direct sectorial integration gives

[p92] 3 Effective section in compression

[p93] The geometry meets EN 1993-1-3 Table 5.1: h/t = 129.31 < 500, b/t = 34.48 < 60 and c/b = 0.375 within 0.2–0.6. Apply the edge calculation to both identical flanges, with kf = 1.

[p94] For uniform compression, apply the preceding local and distortional rules [R2, 5.5.3; R3, Table 4.1–4.2].

[p109] 4 Cross section and member resistance

[p110] EN 1993-1-3, 6.1.3, Equation (6.2), gives the compression resistance. Symmetry leaves no centroid shift under uniform compression, so no additional eccentricity moment is generated.

[p112] For pin-ended unrestrained length 3000 mm, use flexural curve a about y and b about z, EN 1993-1-3 Table 6.3. Torsional buckling uses the z-axis curve b under 6.2.3(4). Doubly symmetric geometry makes the flexural and torsional modes uncoupled. Ncr is based on gross properties; slenderness uses Aeff fy under EN 1993-1-1, 6.3.1.3.

[p131] Conclusion. The rigidly built-up stud passes for the conservative two-sided floor reaction. Minor-axis flexural buckling governs at Nb,Rd = 33.44 kN against NEd = 30.49 kN. For a floor on one side only, utilisation is 18.745/33.444 = 0.5605.

[p132] C078 Cold formed portal frame column

[p133] 1 Frame loading and design actions

[p134] Use the supplied line loads for the 4 m bay. The roof angle is 10 degrees; each half-rafter length is 6/cos(10 degrees) = 6.09256 m. The roof area actions give the following ULS line load under EN 1990 Expression (6.10), using the supplied action factors [R8].

[p137] The prescribed first-order analysis already includes member self-weight. Using steel unit weight 78.5 kN/m³, EN 1991-1-1 Annex A Table A.4 [R8], the derived built-up area below gives the following member weight; it is not added a second time to the supplied analysis actions.

[p141] The supplied compression and hogging moment are retained; their signs select the compression flange. Equal flanges make either bending sense equivalent. The specified 4 m flexural and torsional lengths and simply supported UDL idealisation are used for the member checks; these are not replaced by lengths inferred from the portal frame.

[p142] 2 Gross built up section

[p145] Use the same rigid back-to-back, doubly symmetric thin-wall model as C076. Geometric limits are h/t = 118.24 < 500, b/t = 32.43 < 60, c/b = 1/3 within 0.2–0.6 and r = 3 < 0.04tE/fyb = 71.04 mm [R2, 5.1–5.2].

[p150] 3 Effective section for compression

[p151] For uniform compression with kf = 1, apply the preceding local and distortional rules [R2, 5.5.3; R3, Table 4.1–4.2].

[p164] 4 Effective section for bending

[p165] The local flange and lip widths are unchanged because their limiting stress is still fyb. With the opposite flange in tension, kf falls from 1 to 0 in Equation (5.10b). Recalculate the distortional reduction rather than reusing the compression value.

[p168] For the web use the compression-flange effective section and iterate the web stress ratio and effective centroid under EN 1993-1-3, 5.5.2(3). The iteration starts with the effective compression flange and gross web. Its converged values are shown; both the first and final iterations are retained below.

[p174] The retained web strips are z = −173.52000 to 79.39180, and z = 113.57698 to +173.52000 mm, each at full thickness 2.96 mm. The first strip includes the whole tension zone. The compression flange retains be1 at full thickness next to the web; be2 next to the lip and ce of lip use t-red.

[p175] Reflect the effective channel across x = 0 and sum the two channels. Their product inertias cancel, so the built-up bending axes remain principal.

[p176] 5 Cross section interaction

[p177] Use EN 1993-1-3, 6.1.3, 6.1.4.1 and 6.1.9 [R2], with Aeff,N and pure-bending Weff. Symmetry makes the compression-induced centroid-shift moment zero.

[p181] 6 Flexural torsional and lateral torsional buckling

[p182] Use Table 6.3 curves a for y and b for z and torsion, with all critical lengths 4000 mm. Double symmetry uncouples the modes [R2, 6.2.2–6.2.3].

[p189] Use the prescribed simply supported UDL idealisation at the shear centre, with no additional eccentricity: kz = kw = 1 and C1 = 1.127, SN003b Section 3. EN 1993-1-3, 6.2.4, requires LTB curve b [R2, R7].

[p194] Apply EN 1993-1-3, 6.2.5(2), Equation (6.36), with exponent 0.8 on both ratios. Nb,Rd is the minimum checked compression resistance; the centroid-shift moment is zero.

[p197] Conclusion. Section resistance passes at U = 0.705. The member interaction fails at U = 1.070, so adequacy is not demonstrated for the specified unrestrained column and 4 m buckling lengths.

[p198] C085 Double angle tension member alternatives

[p199] 1 Material and welded member

[p200] Use S235 strengths fy = 235 and fu = 360 N/mm² for these thicknesses, EN 1993-1-1 Table 3.1. EN 1993-1-1, 6.2.3, gives gross yielding and net fracture. Use gamma-M0 = 1.0 and gamma-M2 = 1.25 on this European design basis. SCI P363 Table B-47, equal angles, gives area 480 mm² for L50 × 50 × 5 and 691 mm² for L60 × 60 × 6 [R1, R6].

[p201] The welded detail connects the equal-leg angle on both longitudinal edges and its end. EN 1993-1-8, 4.13(1)–(2), permits the effective area of an equal-leg angle connected by one leg to equal its gross area. There are no bolt-hole deductions in this alternative.

[p205] 2 Weld provision to develop the member

[p206] Because weld sizes and run lengths are not prescribed, the following is an explicit design selection, not a supplied dimension. Adopt matching consumables, 3 mm throat fillet welds, 140 mm physical heel run and 60 mm physical toe run on each angle, together with the shown end return. The end return is conservatively omitted from resistance. EN 1993-1-8, 4.5.2, 4.5.3.3 and Table 4.1 give minimum throat 3 mm, effective-length deduction 2a, and beta-w = 0.8 for S235 [R4].

[p208] P363 gives the L50 × 50 × 5 centroid 14 mm from the heel. Balance the angle force 110 kN between longitudinal weld lines 50 mm apart: heel share = (50−14)/50 = 0.72 and toe share = 14/50 = 0.28.

[p213] The selected longitudinal welds can develop gross member yielding. Their effective lengths 134 and 54 mm exceed max(30,6a) = 30 mm and are below the 150a = 450 mm long-joint threshold. The gusset itself is not dimensioned in this task.

[p214] 3 Initial bolted alternative

[p215] The two holes are in one longitudinal row on each connected leg. EN 1993-1-8, 3.10.3(2), Equation (3.12), and Table 3.8 apply directly. The spacing p1 = 100 ≥ 5d0 = 90 mm gives beta-2 = 0.7. Only one hole lies on each normal transverse net section; two holes in series are not subtracted from the same section.

[p219] 4 Revised bolted alternative and ductility

[p224] The end distance 50 mm exceeds the normal minimum 1.2d0 = 21.6 mm; the pitch exceeds 2.2d0 = 39.6 mm, EN 1993-1-8 Table 3.3. Transverse gauge, bolt grade and gusset thickness are not specified, so bolt shear, ply bearing and gusset design are not represented by the member net-section resistance.

[p225] Conclusion. The welded L50 pair passes, and the selected welds develop its 225.6 kN member resistance. The initial bolted L50 pair fails. The revised bolted L60 pair passes at 235.07 kN, governed by effective net fracture. Because 235.07 < 324.77 kN, fracture precedes gross-section yielding; a requirement for gross-yield ductility would not be satisfied by this revised bolted alternative, EN 1993-1-1, 6.2.3(3).

[p226] C086 HEB 340 column in compression

[p227] 1 Properties and classification

[p228] ArcelorMittal European Sections, HE tables, gives HE 340 B: h = 340, b = 300, tw = 12, tf = 21.5 and r = 27 mm; A = 17090 mm², Iy = 366.60 × 10⁶ and Iz = 96.90 × 10⁶ mm⁴ [R9, HE 340 B rows]. Use S355 flange-controlled fy = 345 N/mm² throughout, conservatively applying EN 10025-2 Table 7 for 16 < t ≤ 40 mm under the UK product-standard route, EN 1993-1-1 UK NA.2.4 [R1].

[p232] Both elements are Class 1 under uniform compression, EN 1993-1-1 Table 5.2. No effective-area reduction is required. Bending and shear are neglected as expressly permitted by the task.

[p233] 2 Cross section compression

[p236] 3 Member buckling

[p237] Retain LEy = LEz = 4335 mm. For h/b = 340/300 = 1.1333 ≤ 1.2, tf = 21.5 ≤ 100 and S355, EN 1993-1-1 Table 6.2 selects curve b about y (alpha = 0.34) and c about z (alpha = 0.49). Use gross properties for both elastic critical forces and slenderness [R1, 6.3.1].

[p252] Conclusion. The HEB 340 S355 column passes cross-section compression and both flexural buckling checks. Minor-axis buckling governs at utilisation 0.808 for the specified 4.335 m effective lengths.

[p253] C088 IPE 450 beam in a beam and column frame

[p254] 1 Elastic frame actions

[p255] The roller at A restrains vertical movement but allows horizontal movement, as specifically required. With the pin at C, the complete frame has three external reaction components and is statically determinate for this loading. The beam and column stiffnesses therefore do not enter the reactions. The rigid joint transmits bending at B; it does not make the beam simply supported in bending.

[p258] Let x in metres run from A to B. There is no beam axial force because A has no horizontal reaction. The column transmits the 20 kN horizontal force to C and supplies the 100 kNm joint moment.

[p262] 2 Preliminary bending and section resistance

[p263] Use S275 fy = 275 N/mm² for both the 14.6 mm flange and 9.4 mm web. ArcelorMittal IPE tables give IPE 450: h = 450, b = 190, tw = 9.4, tf = 14.6, r = 21 mm; A = 9880 mm², Iy = 337.40 × 10⁶, Iz = 16.76 × 10⁶, It = 0.669 × 10⁶ mm⁴, Iw = 0.791 × 10¹² mm⁶, Wpl,y = 1702000 mm³ and Av,z = 5090 mm² [R9].

[p268] The section is Class 1 in bending, EN 1993-1-1 Table 5.2. Verify shear under 6.2.6. The clear web depth for shear-buckling applicability is hw = 450−2(14.6) = 420.8 mm. Even using eta = 1.2, its ratio is below 72epsilon/eta, so no web shear-buckling check is required by 6.2.6(6).

[p273] Low shear causes no bending reduction under EN 1993-1-1, 6.2.8(2). The flange remains unrestrained between A and B, so this large cross-section reserve does not replace the LTB check.

[p274] 3 Elastic critical moment for the actual moment diagram

[p275] Use v = theta = 0 at A and B, with lateral bending rotation and warping free, kz = kw = 1. The top-flange UDL has destabilising height zg = +225 mm. An elastic Vlasov eigenvalue calculation retains the sign-changing moment diagram and load-height effect, under EN 1993-1-1, 6.3.2.2(2), and SN003b Section 2 [R1, R7].

[p276] Use x and L in mm, q0 = 12 N/mm and M0(x) = 50000x−6x² Nmm. Sine functions satisfy the end conditions. The eigenvalue alpha multiplies all load effects, including the end moment and load-height term.

[p281] The first positive eigenvalue gives alpha-cr. The integrals contain only a quadratic polynomial and sine products; 160-point Gauss integration evaluates them. For checking units, K-v multiplies displacement in mm, K-theta multiplies twist, and P11 = −12(225)(10000)/2 = −13.50 × 10⁶ Nmm. The converged results are

[p282] The 16-to-24-term change is 0.000083 percent. A generic simple-UDL check with zg = 0 matches the conservative SN003b C1 = 1.127 expression within 0.32 percent. The final result uses the actual frame moment diagram.

[p283] 4 LTB resistance and conclusion

[p284] Use the conservative general LTB method in EN 1993-1-1, 6.3.2.2, rather than its modified rolled-section alternative. For rolled IPE with h/b = 450/190 = 2.368 > 2, Table 6.4 selects curve b, alpha-LT = 0.34 [R1].

[p290] Conclusion. The prescribed IPE 450 S275 beam passes the requested ULS checks. LTB governs at utilisation 0.941; cross-section bending and shear have substantially more reserve. This result includes the destabilising top-flange load and retains the prescribed absence of end warping fixity.

[p291] C091 Stainless CHS column

[p292] 1 Material geometry and classification

[p293] Use grade 1.4401 nominal annealed base-material strengths fy = 220 and fu = 530 N/mm² from Third Edition Table 3.1, hot-rolled strip branch. This is a conservative choice where the CHS manufacturing route is not identified; no cold-work enhancement is used. E = 200000 N/mm² and gamma-M0 = gamma-M1 = 1.1 [R5, 3.2.4 and Table 2.1]. The fabrication is not assumed to include a final whole-section anneal, so the ordinary hollow-section buckling curve is retained.

[p300] The CHS is Class 1 in compression under Third Edition Table 4.2, tubular sections. Both principal axes are identical.

[p301] 2 Cross section compression

[p304] 3 Flexural buckling

[p305] The lower pin and upper lateral restraint allow end rotation; the upper restraint also allows axial shortening. Thus Lcr = 3500 mm, not 0.7L. Use Third Edition Table 5.1 hollow-section values alpha = 0.49 and lambda-zero = 0.40 in Equations (5.2a)–(5.5a). Do not substitute a carbon-steel curve or limiting slenderness 0.2.

[p312] Conclusion. The 159 × 4 grade 1.4401 CHS passes. Flexural buckling governs at Nb,Rd = 320.75 kN and utilisation 0.779. The cross-section compression resistance is 389.56 kN.

[p313] C094 Stainless angle with staggered bolts

[p314] 1 Materials geometry and detailing

[p315] Use grade 1.4401 hot-rolled material fy = 220 and fu = 530 N/mm², Third Edition Table 3.1. Austenitic property class 50 bolts have fub = 500 N/mm², Table 3.3. M16 tensile stress area As = 157 mm² comes from EN ISO 3506 and the normal metric tensile-stress area table. Use gamma-M0 = 1.10 and gamma-M2 = 1.25, Third Edition Table 2.1. No root-radius dimensions are supplied for the angle; use the conservative sharp-area value A = 2(100)(10)−10² = 1900 mm².

[p316] Set x = 0 at the near gusset edge. As an explicit row interpretation, upper-row bolts at y = 40 mm occur at x = 30, 90, 150 and 210; lower-row bolts at y = 75 mm occur at x = 60, 120, 180 and 240. The angle end is x = 270 mm. The plate flares symmetrically from width 100 at x = 0 to width 240 at x = 240, so its edges are y-top = −7x/24 and y-bottom = 100+7x/24. The angle pulls to the left; the gusset receives its force progressively through the bolts.

[p320] The 60 mm same-row pitch, 35 mm line spacing, 30 mm end distances and minimum angle edge distance 25 mm meet the staggered minimum rules in Third Edition 6.2.2 and Figure 6.2. The 30 mm offset is not incorrectly tested as the same-row pitch. The group length 210 mm is below 15d = 240 mm, so no long-joint reduction applies, EN 1993-1-8, 3.8.1 [R4].

[p324] The gusset therefore exceeds the Third Edition 6.2.2 recommended maximum edge distance at its wide end. Swapping which staggered row starts first does not remove this excess. The strength calculations below establish nominal component capacity; they do not waive this detailing requirement.

[p325] 2 Angle yielding net fracture and block tearing

[p326] Use Third Edition Equations (4.22)–(4.24) and (6.4)–(6.5). For a staggered fracture path, EN 1993-1-1, 6.2.2.2(4), adds s²/(4p) for each stagger. Compare one-hole normal and two-hole zigzag paths.

[p331] For the normal section r = 1/8 and for the zigzag r = 2/8. With u = min(2e2,p2) = min(50,35) = 35 mm, both kr values reach their upper cap 1.0. This uses the Third Edition kr rule, rather than the carbon-steel factor 0.9.

[p335] The manual’s beta-2/beta-3 formulae in 6.2.3 apply to a single row and are not directly imposed on this two-row layout. As a conservative shear-lag screen for the one-leg load introduction, also omit the outstanding leg entirely from the net-fracture area. This additional engineering screen gives

[p338] For block tearing use EN 1993-1-8, 3.10.2, Equations (3.9)–(3.10), as adopted in Third Edition 6.2.3. Conservatively use the eccentric coefficient 0.5 on the tension term and omit favourable stagger credit in the block tension leg. The two shear legs back to the angle end are 270−30 = 240 and 270−60 = 210 mm.

[p342] For a one-sided edge block, compare each row resistance with half the total force because each row contains four equally loaded bolts. Bottom edge Ant = (25−9)10 = 160 and Anv = [210−3.5(18)]10 = 1470 mm². Top edge Ant = (40−9)10 = 310 and Anv = [240−3.5(18)]10 = 1770 mm².

[p345] 3 Gusset gross and net sections

[p346] Plate width is w(x) = 100+7x/12. The near edge x = 0 is free and carries zero longitudinal force; its 100 mm gross width cannot be checked against the entire joint force. With the specified direct-shear idealisation, a section just after bolt i carries iN/8. Check its gross yield capacity as a corresponding full-joint resistance, 8Npl,i/i. At a hole use Anet = [w(x)−18]10 and kr = 1. The results are

[p347] Gross yielding governs this set at 480 kN after all eight bolt forces have transferred. The transverse net resistance there is 941.28 kN. For a conservative intermediate zigzag section, use the smaller plate width at the first of its two bolts, subtract two holes and add one stagger. Apply the entire joint force even though only part of it has transferred there; this is conservative.

[p349] The smallest intermediate zigzag bound is 372.817 kN. For the central gusset block, shear legs from x = 0 are 210 and 240 mm; Ant = 170 and Anv = 3240 mm² give 410.163 kN. For the upper edge block use Ant = (101.25−9)10 = 922.5 and Anv = (210−63)10 = 1470 mm²; for the lower block use Ant = (95−9)10 = 860 and Anv = (240−63)10 = 1770 mm². The eccentric block expression gives

[p352] 4 Bolt shear and ply bearing

[p353] Single shear through the threads uses alpha = 0.5 in Third Edition Equation (6.9), not the carbon-steel class 8.8 value. Use the stainless hole-elongation reduction fu,red in Equation (6.1), then bearing under Equation (6.2). Each of the two rows is an outer edge row; its transverse factor uses its relevant free-edge distance, not an interior-row formula.

[p360] On the angle, the end bolts are at x = 210 and 240, with end distances 60 and 30 mm. On the gusset they are at x = 30 and 60, with end distances 30 and 60 mm. Other bolts use the 60 mm pitch. The full individual calculation is

[p361] Every bearing resistance exceeds 31.4 kN, so the group is governed by eight bolt shear resistances, Third Edition 6.2.3. At N = 251.2 kN each row carries 125.6 kN, below both one-sided block resistances. The connected-leg net-fracture screen also exceeds 251.2 kN.

[p362] 5 Nominal resistance and detailing conclusion

[p365] Conclusion. Bolt shear controls the nominal component resistance at 251.2 kN for the stated direct single-shear/bearing model. The proposed gusset layout is not fully verified to the Third Edition detailing recommendations because its wide-end edge distances exceed 80 mm. The one-leg connection also relies on the stated direct-force end idealisation; any separately imposed eccentric end moment or prying action requires its own connection model. The nominal component number is not an unconditional approval of the whole proposed detail.

[p366] C095 Stiffened stainless plate girder

[p367] 1 Actions and section classification

[p368] The central design force is 440 kN on a 2500 mm simply supported span. There is a double-sided transverse stiffener at each support and beneath the load; each web panel is 1250 mm long. The top flange is laterally restrained as specified, so no unrestrained-member LTB reduction is introduced.

[p371] Grade 1.4462 hot-rolled strip uses fy = 460 and fu = 700 N/mm² for the 4 and 12 mm components, Third Edition Table 3.1. Adopt E = 200000, G = 76923.08 N/mm², gamma-M0 = gamma-M1 = 1.1 and gamma-M2 = 1.25. To make the section calculation conservative, ignore the favourable support width at the 4 mm weld throats: use the full clear 500 mm web and full 98 mm flange outstands. The specified physical dimensions and weld throats are retained.

[p375] Under this conservative full-width interpretation, both welded flange and web are Class 4, Third Edition Table 4.2. Use effective widths from Equations (4.1a) and (4.1c), Equation (4.2), and Tables 4.3–4.4. This deliberately avoids relying on a very small weld-toe deduction to classify the flange as fully effective.

[p379] 2 Web and flange shear buckling resistance

[p380] Use Third Edition 5.4.3, Equations (5.12)–(5.19), with eta = 1.2. The slenderness below exceeds 0.60/eta = 0.50, so Equation (5.13b) applies. Panel aspect ratio a/hw = 1250/500 = 2.5 ≥ 1 and there are no longitudinal stiffeners. The stiffness verification below confirms the rigid-transverse-stiffener assumption.

[p385] The web alone is below 220 kN, so the flange contribution is required. Use the least effective flange width, bf,eff = Afc,eff/12, conservatively in both Equation (5.17) and its c expression. Its outstand width remains below the 15epsilon tf cap. Use the effective flange pair alone to determine Mf,Rd; the web is excluded from that moment resistance.

[p394] 3 Transverse stiffener stiffness and crushing

[p395] Use each prescribed pair of 12 × 98 mm plates. The plates extend from x = ±2 to ±100 mm across the web, so each plate centroid is 51 mm from the web centre. Third Edition Equation (5.37), for a/hw ≥ 2, gives the minimum transverse bending stiffness.

[p398] The same conservative welded-outstand local reduction rho-f = 0.978344 is applied to the stiffener flats. At the central stiffener include 11epsilon tw of web on each side, Third Edition Figure 5.6. At an end, only one side is available; conservatively omit all web contribution there instead of crediting a fictitious second web strip.

[p405] 4 Stiffener flexural and torsional buckling

[p406] Both stiffener ends are welded to flanges and restrained laterally. Adopt the permitted minimum buckling length 0.75hw = 375 mm, Third Edition 5.4.5. The web restrains in-plane movement; check out-of-plane flexural buckling with alpha = 0.49 and lambda-zero = 0.2. Also check torsion of the cruciform section with alpha = 0.34 and lambda-zero = 0.2 under 5.3.4. Use gross stiffnesses and effective area for the slenderness.

[p407] The inertia sums are Ist plus b-web tw³/12 out of plane, and 2(98)(12³)/12 + tw b-web³/12 for the orthogonal polar contribution. It = [2(98)(12³)+b-web(4³)]/3. The radial cruciform idealisation has Iw = 0; omitting any beneficial warping stiffness is conservative.

[p420] The external actions are 440 kN at the central stiffener and 220 kN at each end, both below the crushing and buckling values. As an additional conservative force envelope, also add the web-field force from Equation (5.35). Calculate it with the central stiffener removed, giving the support-only slenderness 2.074130. Adding both adjacent field forces to the central load is conservative.

[p424] For the given 4 mm throats, select matching E 25 7 2 N L consumables, Third Edition Tables 6.2–6.3. The simplified fillet-weld method uses beta-w = 1.0, 6.4.2, and EN 1993-1-8, 4.5.3.3. Two web-to-flange weld lines provide 2a fvw,d = 2586.5 N/mm, exceeding the conservative maximum shear flow eta fy tw/(sqrt(3) gamma-M1) = 1158.9 N/mm. Four 500 mm stiffener weld runs, even reducing each to 492 mm, provide 4(492)(4)(323.316)/1000 = 2545.1 kN, exceeding the central force envelope.

[p425] 5 Effective bending section and interaction

[p426] The tension flange remains 200 × 12 mm. With only the compression flange reduced, the initial centroid is found from the two flange areas and the gross 2000 mm² web. The flange centroids are z = ±256 mm. Third Edition 4.4.1 requires the web stress ratio from this effective-flange/gross-web section.

[p433] The effective web strips are z = −250 to 76.546610 mm, and z = 197.680912 to +250 mm. Their thickness is 4 mm. Sum their rectangles with the 2400 mm² tension flange and 2349.06505 mm² compression flange, including the flanges’ own 12 mm thickness inertia.

[p439] The effective-section bending check gives 275/521.037 = 0.52779 < 1. For the shear and bending applicability check, retain the Third Edition Equations (5.21)–(5.23): Mpl,Rd is based on the effective flanges and the fully effective web, irrespective of web class. Mf,Rd excludes the web. Use the smaller effective flange for both terms, conservatively.

[p443] Although eta-3 > 0.5, eta-1 = 0.45267 is below Mf,Rd/Mpl,Rd = 0.82791; the bending moment is carried by the flanges alone and the web interaction branch is not activated. Nevertheless, a conservative evaluation is provided: replace the plastic bending ratio by the larger effective elastic-section ratio and evaluate the expression even outside its required branch.

[p446] Conclusion. The prescribed girder passes. Shear resistance is 229.16 kN against 220 kN, utilisation 0.960, and requires the calculated flange contribution. The central and end stiffeners pass stiffness, crushing, out-of-plane buckling and conservative torsional checks. The effective bending section and the additional conservative interaction evaluation also pass.

[p447] C096 Stainless girder under a new concentrated load

[p448] 1 Actions material and classification

[p449] The new central design load is 110 kN on the same 2500 mm span. Only support stiffeners are present. Keep the top flange laterally restrained. Support-stiffener design is expressly outside this task; the support-only web panel length is 2500 mm, not the 1250 mm half-span.

[p451] Grade 1.4462 hot-rolled strip uses fy = 460 and fu = 700 N/mm² for the 4 and 12 mm components, Third Edition Table 3.1. Adopt E = 200000, G = 76923.08 N/mm², gamma-M0 = gamma-M1 = 1.1 and gamma-M2 = 1.25. To make the section calculation conservative, ignore the favourable support width at the 4 mm weld throats: use the full clear 500 mm web and full 98 mm flange outstands. The specified physical dimensions and weld throats are retained.

[p455] Under this conservative full-width interpretation, both welded flange and web are Class 4, Third Edition Table 4.2. Use effective widths from Equations (4.1a) and (4.1c), Equation (4.2), and Tables 4.3–4.4. This deliberately avoids relying on a very small weld-toe deduction to classify the flange as fully effective.

[p459] 2 Resistance to the concentrated force

[p460] Use Third Edition 5.4.4, Figure 5.4 type a: force applied through one flange and resisted by web shear. For the prescribed 12 mm thick load-introduction plate, take its edge footprint along the beam as ss = 12 mm. This is a conservative explicit loading-detail selection. No additional 1:1 spreading through an unprovided plate height is credited; spreading within the beam flange is already in the effective loaded-length formula.

[p467] The assumed branch for m2 is confirmed. Third Edition Equations (5.31)–(5.34) give the reduction and effective resistance length.

[p471] 3 Effective section and transverse force interaction

[p472] The tension flange remains 200 × 12 mm. With only the compression flange reduced, the initial centroid is found from the two flange areas and the gross 2000 mm² web. The flange centroids are z = ±256 mm. Third Edition 4.4.1 requires the web stress ratio from this effective-flange/gross-web section.

[p479] The effective web strips are z = −250 to 76.546610 mm, and z = 197.680912 to +250 mm. Their thickness is 4 mm. Sum their rectangles with the 2400 mm² tension flange and 2349.06505 mm² compression flange, including the flanges’ own 12 mm thickness inertia.

[p485] Retain the prEN 1993-1-5:2004 interaction definitions requested by the task: eta-1 from Equation (4.14), eta-2 from Equation (6.14), and the interaction in Equation (7.2). Here NEd = 0, so the effective-section term is MEd/(fy Weff/gamma-M0). These are the first-generation draft provisions used with the Third Edition, not a second-generation interaction rule [R10].

[p489] 4 Support only web shear resistance

[p490] Use Third Edition Equation (5.14) for a web with support stiffeners only, rather than introducing an imaginary middle stiffener. The clear web ratio 125 exceeds 52epsilon/eta = 30.2261, so shear buckling requires verification. Conservatively omit all flange contribution, as permitted in 5.4.3. The calculated slenderness exceeds 0.60/eta = 0.50, so use Equation (5.13b).

[p496] Conclusion. The girder passes the concentrated-force resistance and the requested 2004 draft force–bending interaction. FRd = 116.97 kN exceeds 110 kN under the conservative 12 mm bearing-footprint selection. Support-only shear resistance is 196.50 kN against 55 kN. Because eta-3 = 0.27990 ≤ 0.5, no separate shear and bending interaction reduction is required, Third Edition 5.4.3. No support-stiffener verification is claimed within this case.

[p497] References

[p498] The calculations use general rules, material tables, section-property tables and independent section or stability calculations. References identify the edition and the local clause, table or equation used. The stainless reference below is Part I Recommendations.

[p499] R1. BS EN 1993-1-1:2005 and UK National Annex. Sections 3.2.6, 5.5 and Table 5.2; 6.2.2–6.2.8; 6.3.1–6.3.2 and Tables 6.1–6.4. UK NA.2.4 and NA.2.15; EN 10025-2 Table 7 for the S355 product strength. Standard.

[p500] R2. BS EN 1993-1-3:2006. Section 5.1 and Equations (5.1a)–(5.1d); 5.2 and Table 5.1; 5.5.2–5.5.3, Equations (5.10b), (5.12)–(5.17); 6.1.3, 6.1.4, 6.1.9; 6.2.2–6.2.5 and Table 6.3, Equation (6.36). Standard.

[p501] R3. EN 1993-1-5:2006. Section 4.4, Equation (4.2), Equation (4.3), Tables 4.1–4.2 for local plate effective widths. Standard.

[p502] R4. EN 1993-1-8:2005. Tables 3.3–3.4 and 3.8; 3.8.1, 3.10.2–3.10.3; 4.5.2–4.5.3, Table 4.1, 4.11 and 4.13. Standard.

[p503] R5. Euro Inox and SCI, Design Manual for Structural Stainless Steel, Third Edition, 2006, Part I Recommendations. Tables 2.1, 3.1 and 3.3; 3.2.4; Tables 4.2–4.4, Equations (4.1)–(4.2), (4.22)–(4.29); 5.3 and Table 5.1, Equations (5.2)–(5.7); 5.4.3–5.4.5, Equations (5.12)–(5.37); 6.2 and 6.4, Tables 6.2–6.3. Part I in the published manual.

[p504] R6. SCI P363, Steel Building Design Design Data, 2015 reprint. Equal-angle area and centroid properties, Table B-47. Property tables.

[p505] R7. NCCI SN003b-EN-EU, Elastic critical moment for lateral torsional buckling. Section 2, elastic formulation and load-height sign; Section 3, UDL coefficients and end restraints. NCCI.

[p506] R8. EN 1990:2002 and applicable UK NA, 6.4.3.2, Expression (6.10), Annex A1. EN 1991-1-1:2002, Annex A Table A.4 for steel unit weight. The questions specify action factors 1.35 and 1.50 for the cold-formed cases.

[p507] R9. ArcelorMittal European Sections, Sections and Merchant Bars catalogue. IPE 450 dimensional and property rows, PDF pages 76–77; HE 340 B rows, PDF pages 84–85. The property-table scale factors are 10⁴ mm⁴ for Iy, Iz and It, 10³ mm³ for section moduli, and 10⁹ mm⁶ for Iw. Manufacturer tables.

[p508] R10. prEN 1993-1-5:2004, Plated structural elements. Equations (4.14), (6.14) and (7.2), retained for the C096 design basis. Their effective-section, transverse-force and combined interaction definitions are written explicitly in the calculation.


Table 1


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


Table 2


Quantity | Sharp model | With corner correction

A mm² | 255.514 | 250.560

Iy mm⁴ | 856435.775 | 823228.617

Iz mm⁴ | 70364.073 | 67635.799

Iyz mm⁴ | 19285.867 | 18538.083


Table 3


Stiffener quantity | Numerical result

delta s | 0.0425115

As mm² | 27.89253

z s mm | -2.68876

Is mm⁴ | 417.62531

b arm mm | 40.95304

K N/mm² | 0.1601849


Table 4


Iteration | psi | rho web | Centroid z mm

1 | -0.8649228 | 0.6255166 | -11.749754

2 | -0.7276043 | 0.5788820 | -12.786294

13 | -0.7036158 | 0.5709782 | -12.964515


Table 5


Effective quantity | Value

A mm² | 192.23892

Centroid x mm | 11.64909

Centroid z mm | -12.96452

Iy mm⁴ | 627317.482

Iz mm⁴ | 49698.526

Iyz mm⁴ | -1454.489

W top mm³ | 7131.4834

W bottom mm³ | 10112.2363


Table 6


Quantity | Sharp model | With corner correction

A mm² | 592.435 | 580.464

Iy mm⁴ | 1938983.225 | 1860622.061

Iz mm⁴ | 191557.132 | 183815.631

Iyz mm⁴ | -0.000 | -0.000


Table 7


Stiffener quantity | Numerical result

delta s | 0.0389030

As mm² | 36.96849

z s mm | -3.13541

Is mm⁴ | 720.47145

b arm mm | 33.54490

K N/mm² | 0.3116274


Table 8


Effective quantity | Value

A mm² | 313.93260

Iy mm⁴ | 1471584.376

Iz mm⁴ | 141716.702

Centroid shift and Iyz | 0 by double symmetry


Table 9


Quantity | Sharp model | With corner correction

A mm² | 3517.427 | 3486.880

Iy mm⁴ | 62866309.915 | 61774381.279

Iz mm⁴ | 6306690.924 | 6197149.639

Iyz mm⁴ | -0.000 | -0.000


Table 10


Stiffener quantity | Numerical result

delta s | 0.0167611

As mm² | 223.99415

z s mm | -6.05136

Is mm⁴ | 19046.53725

b arm mm | 79.02679

K N/mm² | 0.3995695


Table 11


Compression property | Result

Aeff N mm² | 1964.17892

Iy eff N mm⁴ | 50271696.014

Iz eff N mm⁴ | 4765750.756

Centroid shift mm | 0 by double symmetry


Table 12


Iteration | psi | rho web | Centroid z mm

1 | -0.9526108 | 0.8445955 | -9.409198

2 | -0.8971274 | 0.8194083 | -10.331502

14 | -0.8856491 | 0.8142541 | -10.522723


Table 13


Effective quantity | Value

A mm² | 3200.76037

Centroid z mm | -10.52272

Iy mm⁴ | 57166445.702

W top mm³ | 308137.1643

W bottom mm³ | 347564.3971


Table 14


Mode | alpha | lambda | Phi | chi | Nb Rd kN

y | 0.21 | 0.293103 | 0.552731 | 0.979099 | 673.09388

z | 0.34 | 0.925399 | 1.051499 | 0.644834 | 443.29924

T | 0.34 | 0.707648 | 0.836683 | 0.779373 | 535.78992


Table 15


Sine terms per field | alpha cr | Mcr kNm

4 | 1.28954279 | 134.327373

8 | 1.28849461 | 134.218189

16 | 1.28845750 | 134.214323

24 | 1.28845643 | 134.214211


Table 16


x mm | Bolts transferred | Width mm | Npl kN | Nu kN | 8 Npl per bolt count kN

30 | 1 | 117.5 | 235.00 | 421.88 | 1880.00

60 | 2 | 135.0 | 270.00 | 496.08 | 1080.00

90 | 3 | 152.5 | 305.00 | 570.28 | 813.33

120 | 4 | 170.0 | 340.00 | 644.48 | 680.00

150 | 5 | 187.5 | 375.00 | 718.68 | 600.00

180 | 6 | 205.0 | 410.00 | 792.88 | 546.67

210 | 7 | 222.5 | 445.00 | 867.08 | 508.57

240 | 8 | 240.0 | 480.00 | 941.28 | 480.00


Table 17


First bolt x mm | Conservative net area mm² | Nu kN

30 | 879.286 | 372.817

60 | 1054.286 | 447.017

90 | 1229.286 | 521.217

120 | 1404.286 | 595.417

150 | 1579.286 | 669.617

180 | 1754.286 | 743.817

210 | 1929.286 | 818.017


Table 18


Row and x mm | k1 angle | alpha angle | Fb angle kN | k1 gusset | alpha gusset | Fb gusset kN

upper 30 | 2.5000 | 0.8611 | 117.938 | 2.5000 | 0.5556 | 76.089

upper 90 | 2.5000 | 0.8611 | 117.938 | 2.5000 | 0.8611 | 117.938

upper 150 | 2.5000 | 0.8611 | 117.938 | 2.5000 | 0.8611 | 117.938

upper 210 | 2.5000 | 1.0000 | 136.960 | 2.5000 | 0.8611 | 117.938

lower 60 | 2.1889 | 0.8611 | 103.261 | 2.5000 | 1.0000 | 136.960

lower 120 | 2.1889 | 0.8611 | 103.261 | 2.5000 | 0.8611 | 117.938

lower 180 | 2.1889 | 0.8611 | 103.261 | 2.5000 | 0.8611 | 117.938

lower 240 | 2.1889 | 0.5556 | 66.620 | 2.5000 | 0.8611 | 117.938


Table 19


Stiffener model | Gross A mm² | Out of plane I mm⁴ | Other I mm⁴ | It mm⁴

Central with available web | 2597.529 | 8000263.372 | 105315.742 | 114205.489

End with web omitted | 2352.000 | 7999936.000 | 28224.000 | 112896.000