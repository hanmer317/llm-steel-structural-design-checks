[p1] ACC Generation Level Answers

[p2] Batch 3 of 5 covering questions 21 to 30 in numerical case order

[p3] These solutions cover three column bases, two stiffener arrangements and five hollow-section member checks. The specified sizes satisfy the calculations within the stated scope and the explicit detailing assumptions below. C031 and C033 have small bearing margins. C033 requires the stated CHS material assumption; C048 requires continuously welded end sealing plates at least as thick as the RHS wall.

[p4] Calculation basis

[p5] Use the first-generation Eurocodes and their British National Annexes, with the general design procedures in SCI P358, P398 and P363 [R1–R5]. The solutions are independently calculated from those rules and section tables. Dimensions are in mm, forces in kN and moments in kNm unless stated otherwise. Equations show the conversions from N and Nmm. Displayed results are rounded; calculations retain full precision.

[p6] Use  and  N/mm²: BS EN 1993-1-1, 3.2.6 [R1]. Use  under its UK NA.2.15. For welds use  under the UK NA to BS EN 1993-1-8, NA.2.2 [R2]. All specified actions are already ULS design actions except the explicitly unfactored actions in C048 and C049.

[p7] For S275 plate and rolled products, BS EN 10025-2 Table 7, reproduced in P358 Table G.36 [R3, R6], gives  for , 265 for , 255 for , 245 for , and 235 N/mm² for . Use  N/mm². The hot-finished S355 hollow sections, all with , use  N/mm² under BS EN 10210-1 Table A.3 and P363 Note 5.2 [R5, R7].

[p8] For the S275 weaker-part fillet welds, use  and , from EN 1993-1-8, 4.5.2, 4.5.3 and Table 4.1 [R2]. The simplified resistance per unit throat area is

[p10] For C031–C033, follow P358 Section 7.5, Checks 1–4, pp. 241–244 [R3], implementing EN 1993-1-8, 6.2.5 and 6.2.8 [R2]. The supplied bearing parameters are alpha = 1.5 and beta-j = 2/3. The fraction is two thirds. UK concrete values are alpha-cc = 0.85 and gamma-c = 1.5: EN 1992-1-1, 2.4.2.4 and 3.1.6, with its UK NA [R8].

[p13] The supplied beta-j is used with the grout conditions of EN 1993-1-8, 6.2.5(7). Direct contact transfers axial compression; the base welds are checked for horizontal shear. Anchor tension and the final shear transfer into the foundation are separate from the requested plate-and-weld checks.

[p14] C031 UKC column compression base

[p15] 1 Required bearing area

[p16] The design actions are N = 9000 kN and V = 115 kN. A centred 305 × 305 × 283 UKC in S355 bears directly on an 800 × 800 × 90 S275 plate. Four M36 grade 8.8 holding-down bolts and 8 mm fillet welds are specified. Use the common concrete strength calculation above and P358 Check 1 [R3].

[p19] 2 Effective bearing area and overlap

[p20] P363 Tables B-8/B-9 [R5] give , , , ,  and  mm². P358 Check 2 and Figures 7.3–7.4 [R3] require overlapping effective strips to be counted only once. First test the non-overlap solution. The rolled perimeter, including the four root fillets, is

[p26] The flange strips overlap, so the preceding area expression cannot be used for the final resistance. Use the fully overlapped rectangular footprint of P358 Figure 7.3(iii).

[p31] The required projection is below both plate-edge limits and above 138.55 mm. Thus the overlap branch is geometrically consistent and needs no edge truncation.

[p32] 3 Plate thickness and available resistance

[p33] The 90 mm S275 plate uses  N/mm², not the thin-plate value of 275: BS EN 10025-2 Table 7 [R6]. P358 Check 3, p. 243 [R3], gives

[p40] The actual projection remains within both plate edges. The 90 mm plate passes, with only about 0.6% nominal bearing resistance above the applied compression.

[p41] 4 Weld arrangement

[p42] Use P358 Check 4, p. 244, and EN 1993-1-8, 4.5.1 and 4.5.3.3 [R2, R3]. Interpret the centred 150 mm web callout as a nominal run on each side of the web. Conservatively count those two runs only and deduct two weld legs from each run for end effects.

[p47] Conclusion. The effective area, 90 mm plate and conservatively counted web welds resist the prescribed loads. Bearing and plate bending are close to their limits. Compression transfers by direct contact. This conclusion covers the requested checks; it does not establish the anchor embedment or foundation shear resistance.

[p48] C032 RHS column compression base

[p49] 1 Required bearing area

[p50] The centred 200 × 100 × 10 S355 RHS bears directly on a 400 × 300 × 20 S275 plate, with four M20 grade 8.8 anchors and 6 mm fillet welds. The design actions are N = 900 kN and V = 100 kN. Orient the 200 mm RHS dimension along the 400 mm plate dimension. Use P358 Check 1 and the common concrete calculation [R3].

[p52] 2 Effective area

[p53] Use the rectangular-wall effective-strip idealisation in P358 Figure 7.4 and Check 2 [R3]. For the preliminary non-overlap test, the wall centreline perimeter is 2(h + b − 2t). It is an idealised perimeter for this branch, rather than the exact perimeter of the rounded RHS corners.

[p58] Because c exceeds 40 mm, the internal strips overlap across the narrow opening. Use the fully overlapped rectangular footprint, counting the middle area once.

[p62] The required footprint fits inside the plate in both directions.

[p63] 3 Thickness and available bearing resistance

[p64] Use fy,p = 265 N/mm² for the 20 mm S275 plate, from BS EN 10025-2 Table 7 [R6], and P358 Check 3 [R3].

[p70] The actual footprint is 291.18 × 191.18 mm, below the 400 × 300 mm plate dimensions. The overlap model remains applicable.

[p71] 4 Welds

[p72] The all-round 6 mm weld is specified. Conservatively count only the two opposite 100 mm nominal short-side runs. EN 1993-1-8, 4.5.1(2) and 4.5.3.3 [R2], gives the effective lengths and simplified resistance below. The complete perimeter has additional capacity.

[p77] Conclusion. The effective bearing area, 20 mm plate and specified weld arrangement are adequate for the requested compression-and-weld verification. The compression resistance is 946.35 kN. Foundation shear transfer and anchor embedment remain outside this calculation.

[p78] C033 CHS column compression base

[p79] 1 Required bearing area and material interpretation

[p80] The 273 × 10 CHS bears directly on a centred 400 × 400 × 20 S275 plate, with four M20 grade 8.8 anchors and a continuous 6 mm circumferential fillet weld. N = 1400 kN and V = 100 kN. The CHS grade is not supplied. For the weld calculation explicitly adopt CHS steel of at least S275, with ultimate strength at least 410 N/mm², so the S275 plate governs the weaker-part weld strength. The plate bearing calculation does not need the CHS yield strength.

[p82] The bearing strength and required-area rule are the common calculation and P358 Check 1 [R3].

[p83] 2 Annular effective area

[p84] Use the CHS strip model in P358 Figure 7.4 and Check 2 [R3]. The annular strip extends c outside and inside the wall; its mean diameter is D − t and its radial width is t + 2c. This gives the exact annular area while the inner radius remains positive.

[p90] The required projection is below 126.5 mm and 63.5 mm. There is neither internal overlap nor clipping by a plate edge.

[p91] 3 Plate thickness and available resistance

[p92] Use fy,p = 265 N/mm² for the 20 mm S275 plate [R6] and P358 Check 3 [R3].

[p98] 4 Circumferential weld

[p99] Use the simplified resultant-force method in EN 1993-1-8, 4.5.3.3 [R2]. A continuous closed weld has no start/end loss in its effective closed circumference; assume it is full size throughout, including the closure. The direct-bearing compression is not assigned to the weld.

[p103] Conclusion. The 20 mm plate provides 1421.18 kN bearing resistance and passes with a small margin. The continuous 6 mm weld carries the 100 kN shear under the explicit minimum CHS material-strength assumption. Anchor embedment and foundation shear transfer are not established by this plate-and-weld calculation.

[p104] C035 Full depth compression stiffeners

[p105] 1 Properties and prescribed force

[p106] Provide two S275 stiffeners to the 254 × 254 × 107 UKC, one on each side of its web, in the connection to a 533 × 210 × 92 UKB. Each plate has gross outstand 110 mm, thickness 15 mm and a 15 mm corner snipe, leaving 95 mm contact width at the flange. The required compression resistance is 377 + 320 + 291 = 988 kN. Adopt fy,s = fy,c = 265 N/mm² as prescribed.

[p107] P363 Tables B-8/B-9 [R5] give column , , , , , straight web depth 200.3 and  mm². The prescribed full-depth buckling length is the distance between the flange inner faces, not the shorter straight web dimension.

[p110] 2 Outstand stability and cruciform buckling

[p111] Use P398 Step 6B, pp. 32–33 [R4], with EN 1993-1-1, Table 5.2 and 6.3.1 [R1]. Limiting the outstand to 14 epsilon prevents torsional buckling of the stiffener outstand.

[p113] For flexural buckling, take an effective web width of 15 epsilon tw on each side of the stiffener, plus the web under the plate thickness. Both gross stiffener outstands participate away from the local end snipes.

[p119] The P398 low-slenderness branch permits flexural buckling reduction to be omitted. Use chi = 1.0. Its alpha = 0.49 branch would apply only if slenderness exceeded 0.2.

[p121] 3 Contact crushing and joint moment

[p122] P398 Step 6B cross-sectional resistance uses the stiffeners actually in contact with the flange and the effective web length dispersed from the beam flange [R4]. Use the supplied effective web length 248 mm and net plate outstand 95 mm. Do not use the larger cruciform buckling area for this local contact check.

[p126] The compression zone can balance all three supplied potential row resistances. Use the moment summation of EN 1993-1-8, 6.2.7.2, and P398 Step 4 [R2, R4]. No new bolt-row resistance is inferred beyond the values supplied.

[p130] 4 Flange and web welds

[p131] P398 Step 6B, p. 33 [R4], permits nominal 6 mm leg fillet welds to the column flanges when the compression stiffeners are fitted for bearing. That condition is expressly supplied here. Their throat is a = 0.7(6) = 4.2 mm, exceeding the 3 mm minimum in EN 1993-1-8, 4.5.2(2) [R2]. Compression passes through the fitted ends.

[p133] The equal opposing compression forces act along the same stiffener level in the supplied double-sided arrangement. There is no net force to transfer into the column web at that level. The specified 6 mm web fillets therefore serve as nominal attachment welds; assigning the full 988 kN to them would contradict the supplied load path.

[p134] Conclusion. The paired 110 × 15 stiffeners pass outstand stability, cruciform buckling and flange-contact crushing. Crushing is the smaller resistance, 1596.47 kN. The compression zone supports the 470.93 kNm moment developed by the supplied rows. The 6 mm welds are appropriate for the prescribed fitted-bearing and balanced-force arrangement.

[p135] C038 Morris diagonal stiffeners

[p136] 1 Properties, strengths and target

[p137] Use the prescribed pair of 100 × 10 S275 Morris stiffeners at 55 degrees to the horizontal, one on each side of the 686 × 254 × 125 UKB column web. The rafter is a 533 × 210 × 92 UKB. P363 Tables B-2/B-3 [R5] give column h = 677.9, b = 253.0, tw = 11.7, tf = 16.2, r = 15.2, straight web depth 615.1 and area 15900 mm².

[p138] The 10 mm S275 stiffeners have fy = 275, while the 16.2 mm column flange has fy = 265 N/mm² [R6]. P398 Step 6D, p. 35 [R4], uses the lesser column/stiffener strength, so adopt 265 N/mm² throughout the balancing calculation. The design panel shear is 1344 kN, but the required resistance is the higher potential bolt-row tension, 1500 kN. The unstiffened web resistance is supplied as 1280 kN.

[p139] 2 Required area and prescribed thickness

[p140] Use the diagonal-stiffener balancing rule in P398 Step 6D [R4]. Only the horizontal component of diagonal stiffener resistance supplements the panel shear resistance.

[p147] P398 also requires the net stiffener ends to transfer their diagonal force [R4]. The 90 and 75 mm dimensions share an outer datum: their difference is a 15 mm corner cut, not a 15 mm remaining contact width. Conservatively credit only the shown 75 mm flange-contact width on each plate in the following net-end check.

[p153] This conservative net-end interpretation, rather than the 2000 mm² gross area, controls the credited strengthened-panel resistance.

[p154] 3 Flange weld throat and web welds

[p155] P398 Step 6D and Figure 2.22, pp. 35–36 [R4], specify a fill-in flange weld with a sealing run and combined throat at least equal to the stiffener thickness. Detail the specified 8 mm leg welds on both sides of each plate to achieve that full throat, including the corner/end region. P398 Step 7, p. 38, gives the corresponding full-strength S275 transverse-weld criterion.

[p157] Thus the prescribed two-sided 8 mm flange welds satisfy the combined-throat requirement. This is a full-strength weld-detail check; it presumes the P398 fill-in and sealing-run configuration is achieved, with full-size terminations. The horizontal portion of each Morris stiffener must also retain that force-carrying flange attachment. A nominal isolated sealing run would not meet this requirement.

[p158] P398 Step 6D expressly permits nominal 6 or 8 mm fillet welds from the stiffener to the column web. The specified 8 mm web fillets meet that recommendation. They attach the stiffener to the panel; the flange welds transfer the stiffener end forces.

[p159] Conclusion. Two 100 × 10 plates provide the required strengthening. Gross-area balancing gives 1584.00 kN; the conservative net-end check gives 1508.00 kN, still above the 1500 kN target. The specified flange weld size meets the full-strength throat criterion when detailed as stated, and 8 mm web welds are an appropriate nominal attachment.

[p160] C047 Pin-ended SHS compression member

[p161] 1 Properties and classification

[p162] Check a hot-finished 200 × 200 × 6.3 SHS in S355 for NEd = 920 kN. It is pin-ended over 6000 mm in both principal directions. P363 Table B-20 [R5] gives A = 4840 mm², Iy = Iz = 3010 cm⁴ = 30.10 × 10⁶ mm⁴, Wel = 301 cm³ and Wpl = 350 cm³. Use fy = 355 N/mm², E = 210000 N/mm² and gamma-M0 = gamma-M1 = 1.0 [R1, R7].

[p163] Use EN 1993-1-1, Table 5.2, internal elements under uniform compression, with the hollow-section flat-width convention c = b − 3t as tabulated in P363 [R1, R5]. All four walls are equivalent.

[p167] The section is Class 2 in uniform compression. The gross area may therefore be used for both section and flexural buckling resistance.

[p168] 2 Cross-section compression

[p169] EN 1993-1-1, 6.2.4 and Equation (6.10) [R1], gives

[p172] 3 Flexural buckling

[p173] Use EN 1993-1-1, 6.3.1.1–6.3.1.3 and Tables 6.1–6.2 [R1]. Hot-finished S355 hollow sections use buckling curve a, alpha = 0.21. Pin-ended buckling length is Lcr = 6000 mm. The same result applies about both axes. Compute the radius from the rounded tabulated A and I for internal consistency; P363 prints i = 78.9 mm.

[p182] 4 Tabulated resistance route

[p183] For the 200 × 200 × 6.3 hot-finished SHS in S355, P363 Table D-238 lists Npl,Rd = 1720 kN. Its compression table D-20 lists Nb,Rd = 1150 kN at 6.0 m buckling length [R5]. These rounded table resistances reproduce the independent calculation.

[p185] Conclusion. The SHS is Class 2 and passes section compression and flexural buckling about both axes. Flexural buckling governs, with calculated resistance 1148.76 kN and utilisation 0.801.

[p186] C048 Fully restrained RHS beam

[p187] 1 ULS actions and internal effects

[p188] Check the hot-finished 250 × 150 × 16 S355 RHS with its 250 mm depth vertical. The span is 5.0 m, simply supported, with full lateral restraint. Permanent actions are 3 kN/m and 40 kN at mid-span; variable actions are 3 kN/m and 50 kN at mid-span. Treat the given permanent loading as the complete specified permanent action. The two variable components are correlated parts of one action and are applied together.

[p189] Adopt the single fundamental combination EN 1990 Equation (6.10), with 1.35 for unfavourable permanent action and 1.50 for the leading variable action, as permitted by its UK NA and Annex A1 Table A1.2(B) [R9]. No accompanying-action reduction is applied to the correlated variable components.

[p196] 2 Section properties and classification

[p197] P363 Table B-26, 250 × 150 × 16 hot-finished RHS row [R5], gives the following properties. Use the actual rounded-corner section values, rather than a sharp-corner area approximation.

[p198] Use fy = 355 N/mm² and epsilon = sqrt(235/355) = 0.813617 [R1, R7]. EN 1993-1-1, Table 5.2 [R1], gives the Class 1 limits 33 epsilon for the uniformly compressed flange and 72 epsilon for the web in pure major-axis bending.

[p201] The section is Class 1 in major-axis bending.

[p202] 3 Shear buckling, shear and bending

[p203] Use EN 1993-1-1, 6.2.6(6) [R1]. Conservatively take eta = 1.0 for the shear-buckling applicability threshold. Using the full clear depth between walls is conservative for this test.

[p205] No shear-buckling resistance reduction is needed. For the RHS shear area use EN 1993-1-1, 6.2.6(3), and P363 Note 8.2.2 [R1, R5].

[p209] EN 1993-1-1, 6.2.8(2) [R1], permits the effect of shear on bending resistance to be neglected at this low shear. Full lateral restraint removes the member LTB check for this case.

[p212] 4 Local bearing under transverse forces

[p213] Use P363 Note 9.2, pp. A-30–A-32 [R5]. It expressly supplies the hollow-section transverse-force model because EN 1993-1-5 does not cover these sections. The 75 mm lengths are taken as stiff bearing lengths b1 at both supports and mid-span. No load-spreading flange plate is supplied, so do not increase b1 for such a plate. A sealing plate closes the beam end; it is not a welded flange bearing plate.

[p214] For the supplied end sealing plates, adopt a plate thickness of at least 16 mm, with a continuous weld around the RHS end. This is the explicit detailing selection needed to use the continuous-web/end-sealed buckling branch and the footnote to P363 Table D-155 [R5].

[p215] P363 Note 9.2(a) gives FRd,bearing = (b1 + nk)2t fy/gamma-M0, with k = t, n = 2 at an end and n = 5 where the member is continuous over the bearing.

[p220] 5 Independent web buckling calculation

[p221] Use the eccentric-load branch of P363 Note 9.2(b) [R5], because no welded flange bearing plate is specified. For the wall buckling reduction, conservatively model a pinned wall strip over the full clear depth 218 mm and use curve c, alpha = 0.49, for a solid rectangular strip under EN 1993-1-1, Tables 6.1–6.2 [R1]. This explicit wall-restraint model is conservative; it is not intended to reproduce the table calibration exactly.

[p227] P363 Note 9.2(b), p. A-31, gives the eccentricity e and the web mid-height moment-to-force ratio k. Write the section aspect ratio as a-r to distinguish it from a weld throat.

[p233] For one dispersed wall strip, P363 p. A-32 derives the limiting force from combined compression and elastic bending, using strip area ht/2 and elastic modulus ht²/12:

[p236] There are two webs and two load-dispersion directions. The factor four is available at an end only because of the adopted continuously welded sealing plate. P363 Note 9.2(b) gives C1 = 4F, C2 = C1/h, and FRd,buckling = C1 + b1C2.

[p241] Both local buckling checks pass. This lower-bound strip calculation is deliberately more conservative than the standard tabulated restraint model used below.

[p242] 6 Variable-action deflection

[p243] The brittle finishes are installed after the permanent actions act. Use only q = 3 kN/m = 3 N/mm and Q = 50 kN, without ULS factors, as requested. EN 1990, 6.5.3 and Equation (6.14b), and EN 1993-1-1, 7.2.1 [R1, R9], provide the SLS framework; the limit L/360 is supplied. For a simply supported beam, the symmetric load components have their maximum deflection at mid-span.

[p248] 7 Tabulated resistance route

[p249] P363 Table D-116, row 250 × 150 × 16, gives Mc,y,Rd = 322 kNm and Vc,Rd = 1470 kN [R5]. Table D-155 gives the transverse-force factors below. Use the buckling columns without a welded flange plate, while retaining the separately required end sealing plate. The small bearing differences from the independent calculation are table rounding; the buckling difference also reflects the conservative pinned-strip choice above.

[p253] Conclusion. The fully restrained beam passes classification, shear, bending, local transverse-force resistance and the specified variable-load deflection limit. Both independent and tabulated routes pass. This result requires the adopted at-least-16 mm end sealing plates with continuous perimeter welds. Bending is the largest ULS utilisation, 0.584; deflection utilisation is 0.597.

[p254] C049 Lateral torsional buckling of RHS beam

[p255] 1 Properties and design bending demand

[p256] This case concerns only LTB of the same 250 × 150 × 16 hot-finished S355 RHS over 5000 mm. It is laterally restrained only at its supports, with k = kw = 1.0. The 250 mm dimension is vertical. Use P363 Table B-26 [R5]: Iz = 38.70 × 10⁶ mm⁴, It = 88.70 × 10⁶ mm⁴, Wpl,y = 906000 mm³. Use E = 210000, G = 81000 and fy = 355 N/mm² [R1, R7]. The section is Class 1 in major-axis bending as established by the wall ratios in C048.

[p257] Use the same EN 1990 Equation (6.10) combination and correlated variable action interpretation [R9]. The factored actions and major-axis bending demand are

[p261] 2 Elastic critical moment and slenderness

[p262] Use the closed-RHS elastic critical moment in P363 Note 8.2.2(iii), p. A-26 [R5]. This model neglects the small warping contribution and takes C1 = 1.0, a conservative uniform-moment envelope. The vertical position of load application is not stated; adopt loading through the shear centre, consistent with this selected expression and the table route. The end conditions are the supplied k = kw = 1.0.

[p266] EN 1993-1-1, 6.3.2.2 and 6.3.2.3, with UK NA.2.17–2.18 [R1], permits LTB effects to be neglected below lambda-LT,0 = 0.4, the threshold explicitly used by P363 Note 8.2.2.

[p270] The threshold branch is satisfied, so no imperfection curve or post-threshold reduction calculation is needed under this adopted route.

[p271] 3 Tabulated limiting length

[p272] P363 Table D-116, 250 × 150 × 16 hot-finished RHS in S355, gives Lc = 11.9 m [R5]. This is the length at which lambda-LT = 0.4 with C1 = 1.0. Its independent derivation from the same expression is

[p276] Conclusion. LTB effects may be neglected for this 5 m RHS under the stated shear-centre loading interpretation. Both the calculated slenderness and tabulated limiting length confirm this. The conclusion is confined to LTB; the cross-section and transverse-force checks are not repeated here.

[p277] C050 SHS under compression and biaxial bending

[p278] 1 Actions and section properties

[p279] Use the supplied ULS actions NEd = 600 kN, My,Ed = 20 kNm and Mz,Ed = 5 kNm. Each bending moment varies linearly from zero at one end to its stated maximum at the other. Ly,cr = Lz,cr = 3500 mm. No additional load factors apply.

[p280] For the hot-finished 150 × 150 × 6.3 S355 SHS, P363 Table B-20 [R5] gives A = 3580 mm², Iy = Iz = 1220 cm⁴ = 12.20 × 10⁶ mm⁴, Wel,y = Wel,z = 163000 mm³ and Wpl,y = Wpl,z = 192000 mm³. Use fy = 355 N/mm² and E = 210000 N/mm² [R1, R7].

[p281] 2 Classification and resistance factors

[p282] Conservatively classify every wall in uniform compression, although bending relieves part of the section. This is the most severe internal-element stress distribution in EN 1993-1-1, Table 5.2 [R1].

[p285] The whole section is Class 1. Use gamma-M0 = gamma-M1 = 1.0 under the UK NA.2.15 [R1]; no effective-section reduction or centroid shift is needed.

[p286] 3 Combined cross-section resistance

[p287] Use EN 1993-1-1, 6.2.9.1, Equations (6.39)–(6.41) [R1], for a uniform-thickness rectangular hollow section without fastener holes. Square symmetry makes the two reduced moment resistances equal. Select the permitted conservative biaxial interaction exponents alpha = beta = 1.

[p296] 4 Flexural buckling parameters

[p297] Use EN 1993-1-1, 6.3.1 and Tables 6.1–6.2 [R1]. Hot-finished S355 SHS uses curve a, alpha = 0.21, about both axes. The identical properties and buckling lengths give the same reduction factor in each direction.

[p305] 5 Member interaction by Annex B Method 2

[p306] Use EN 1993-1-1, 6.3.3(4), Equations (6.61)–(6.62), and Annex B Method 2, as allowed by UK NA.2.21 [R1]. Select Table B.1 for a member not susceptible to torsional deformation, its RHS plastic Class 1/2 branch. A square hollow section is not susceptible to ordinary LTB under 6.3.2.1(2), so chi-LT = 1.0. Class 1 gives no effective-centroid additional moments.

[p307] Table B.3 gives Cm = 0.6 + 0.4 psi, at least 0.4, for a linear end-moment diagram. Here psi = 0/maximum = 0 about each axis, so Cmy = Cmz = 0.6. Use the RHS kzz expression, which is identical in form to kyy; the I-section kzz branch is not applicable.

[p312] The cap is not active, since lambda − 0.2 = 0.584665 < 0.8. Substitute into both member interaction equations, using characteristic moments divided by gamma-M1 = 1.0.

[p317] Conclusion. The Class 1 SHS passes the reduced-plastic cross-section interaction and both member stability equations. The y-axis member interaction governs at utilisation 0.859.

[p318] C051 SHS lattice-girder top chord

[p319] 1 Actions, restraints and properties

[p320] Use the source-supplied ULS analysis results without re-factoring: FA,d = FB,d = FC,d = 22.4 kN, chord compression NEd = 525 kN, maximum absolute major-axis moment My,Ed = 10.1 kNm and VEd = 11.2 kN at B. The moment diagram is +10.1 at A, −10.1 at B and +10.1 kNm at C; Mz,Ed = 0. A–B and B–C are each 1800 mm.

[p321] Retain the prescribed buckling lengths Ly,cr = 3600 mm and Lz,cr = 1800 mm. The lateral restraint at B must not be used to halve the supplied in-plane buckling length. For the 150 × 150 × 5 hot-finished S355 SHS, P363 Table B-20 [R5] gives A = 2870 mm², Iy = Iz = 1000 cm⁴ = 10.00 × 10⁶ mm⁴, Wel = 134000 mm³ and Wpl = 156000 mm³. Use fy = 355 and E = 210000 N/mm² [R1, R7].

[p322] 2 Classification and partial factors

[p323] Use EN 1993-1-1, Table 5.2 [R1], and conservatively classify all four walls under uniform compression. This avoids relying on the varying combined-stress neutral axis.

[p326] Adopt Class 2. It is close to, but does not meet, the Class 1 uniform-compression limit. The gross area and plastic modulus remain valid for resistance. Use gamma-M0 = gamma-M1 = 1.0 under UK NA.2.15 [R1].

[p327] 3 Combined shear, compression and bending

[p328] Use the supplied conservative eta = 1.0 with EN 1993-1-1, 6.2.6(6) [R1].

[p330] Shear buckling does not govern. For a square hollow section, the RHS shear-area expression in 6.2.6(3) gives half the gross area.

[p334] Under EN 1993-1-1, 6.2.8(2) and 6.2.10(2) [R1], this shear needs no reduction of the compression-and-bending resistance. Use the rectangular hollow-section plastic interaction in 6.2.9.1, Equations (6.39)–(6.40).

[p341] 4 Flexural buckling about both axes

[p342] Use curve a, alpha = 0.21, for hot-finished S355 SHS: EN 1993-1-1, 6.3.1, Tables 6.1–6.2 [R1]. The radius is the same about both axes, but the different prescribed buckling lengths produce different reductions.

[p354] 5 Member interaction and moment diagram

[p355] Use EN 1993-1-1, 6.3.3(4), Equations (6.61)–(6.62), Annex B Method 2, and its Table B.1 RHS plastic Class 1/2 branch, permitted by UK NA.2.21 [R1]. The square section is not susceptible to ordinary LTB under 6.3.2.1(2), so chi-LT = 1.0. There is no Class 4 centroid-shift moment.

[p356] For the full 3600 mm y-axis buckling segment, the actual moment reverses at B and cannot be represented by the end-moment ratio of A–B alone. Explicitly adopt a conservative uniform absolute moment envelope of 10.1 kNm over A–C, giving Cmy = 1.0 from Table B.3 with psi = 1. This retains the stated maximum moment while taking no favourable allowance for its reversals. It is a deliberate envelope, not the exact equivalent-moment factor of the supplied diagram.

[p361] Since Mz,Ed = 0, the kyz and kzz terms vanish. Retain the general kzy interaction rather than seeking any uniaxial special-case relaxation. The two required member equations reduce to

[p366] Conclusion. The Class 2 chord passes the requested shear, combined cross-section resistance and member stability checks. The in-plane member equation governs at utilisation 0.900, even with the conservative uniform-moment envelope. The specified 3600/1800 mm buckling lengths are retained. Welded-joint verification is outside the stated scope.

[p367] References

[p368] Clause, table and printed-page references are attached to the relevant calculations. These sources provide general rules and section/design tables; the numerical solutions above are independent applications of those rules.

[p369] R1. BS EN 1993-1-1:2005 and its first-generation UK National Annex. Sections 3.2.6, 5.5 and Table 5.2; 6.2.4, 6.2.6, 6.2.8–6.2.10; 6.3.1–6.3.3 and Tables 6.1–6.2; Annex B Tables B.1 and B.3; 7.2.1. UK NA.2.15, NA.2.17–2.18 and NA.2.21 for the factor and stability selections. Standard text.

[p370] R2. BS EN 1993-1-8:2005 and its first-generation UK National Annex. 4.5.1–4.5.3 and Table 4.1 for fillet welds; 6.2.5 and 6.2.8 for bases; 6.2.7.2 for moment resistance; UK NA.2.2 for weld factor gamma-M2. Standard text.

[p371] R3. SCI and BCSA. SCI P358, Joints in Steel Construction Simple Joints to Eurocode 3, 2014 reprint. Section 7.5, Checks 1–4, pp. 241–244; Figures 7.3–7.4, pp. 239–240; Appendix G Table G.36 for material strengths. Publication.

[p372] R4. SCI and BCSA. SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, 2013. General design Step 4 for moment summation; Step 6B, pp. 32–33 for compression stiffeners; Step 6D and Figure 2.22, pp. 35–36 for diagonal and Morris stiffeners; Step 7, p. 38 for weld throat criteria. Publication.

[p373] R5. SCI and Tata Steel. SCI P363, Steel Building Design Design Data, 2015 reprint. Property Tables B-2/B-3, B-8/B-9, B-20 and B-26; material Note 5.2; compression Note 6; RHS bending/LTB Note 8.2.2, p. A-26; hollow-section transverse-force Note 9.2, pp. A-30–A-32. Resistance Tables D-20, D-116, D-155 and D-238. Publication.

[p374] R6. BS EN 10025-2, Table 7. Minimum yield and tensile strengths for S275 rolled products and plate. The thickness bands used here are also in P358 Table G.36 and P363 Note 5.2. UK standards catalogue.

[p375] R7. BS EN 10210-1:2006, Table A.3, material strengths for hot-finished S355 hollow sections; BS EN 10210-2:2006, section dimensions and tolerances. Implemented in P363 hot-finished hollow-section tables and Note 5.2. UK standards catalogue.

[p376] R8. BS EN 1992-1-1:2004 and its first-generation UK National Annex. 2.4.2.4, 3.1.6 and 6.7 for concrete factor, design compressive strength and concentrated bearing. The steel-base application and UK concrete choices are set out in P358 Section 7.5. Eurocode catalogue.

[p377] R9. BS EN 1990:2002+A1:2005 and its UK National Annex. 6.4.3.2, Equation (6.10), Annex A1 Table A1.2(B), and UK NA.2.2 for the fundamental ULS combination; 6.5.3 and Equation (6.14b) for the characteristic SLS combination. See also SCI P362, Steel Building Design Concise Eurocodes, action-combination guidance. SCI publication.


Table 1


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


Table 2


Property | Value | Unit

A | 11500 | mm²

Iy | 88.80 × 10⁶ | mm⁴

Iz | 38.70 × 10⁶ | mm⁴

Wel,y | 710000 | mm³

Wpl,y | 906000 | mm³

Wel,z / Wpl,z | 516000 / 625000 | mm³

Torsion constant It | 88.70 × 10⁶ | mm⁴


Table 3


Check | C1 | C2 | Resistance with b1 = 75

End bearing | 364 kN | 11.4 kN/mm | 364 + 75(11.4) = 1219 kN

Continuous bearing at mid-span | 909 kN | 11.4 kN/mm | 909 + 75(11.4) = 1764 kN

Buckling without flange plate | 1210 kN | 4.82 kN/mm | 1210 + 75(4.82) = 1571.5 kN