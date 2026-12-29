[p1] ACC Generation Level Answers

[p2] Batch 4 of 5 covering questions 31 to 40 in numerical case order

[p3] These ten solutions cover columns, frame stability, beams under torsion, a tension connection and a high-strength chord. The strength and stability checks pass under the explicit load-path and detailing selections stated in each solution. C064 and C065 have small stability margins. C065 applies to the column between the two beam levels; the section would not carry the larger force below both levels at the same 4 m buckling length.

[p4] Calculation basis

[p5] Use first-generation Eurocodes with their UK National Annexes. Principal references are EN 1993-1-1 [R1], EN 1993-1-8 [R2], SCI P363 [R3], P385 general design guidance and formulae [R4], P362 [R5], and NCCI SN048b [R6]. Lengths are in mm, forces in kN and moments in kNm, except where a torsion equation expressly uses Nmm. Use ,  N/mm² from EN 1993-1-1, 3.2.6. Rounded table properties are retained consistently.

[p6] Use  and  under the UK NA to EN 1993-1-1, NA.2.15 [R1]. For bolt shear, bearing, welds and block tearing under EN 1993-1-8 use , UK NA.2.2 [R2]. The distinction between member net-section fracture and connection component resistance is maintained.

[p7] S275 rolled elements up to 16 mm use fy = 275, and elements over 16 up to 40 mm use fy = 265 N/mm². S355 plate over 16 up to 40 mm uses fy = 345 and fu = 470 N/mm². Hot-finished S355 hollow sections up to 16 mm use fy = 355 N/mm². Use the product-standard strengths under UK NA.2.4, EN 10025-2 and EN 10210-1, as explained in P363 Note 5.2 [R1, R3]. The different S460, S460M and S690 strengths are identified in their individual calculations.

[p8] For flexural buckling use EN 1993-1-1, 6.3.1, Tables 6.1–6.2 and Equations (6.49)–(6.50) [R1]. The imperfection factor, slenderness, phi, reduction and resistance are shown for each case. For a conservative general-case LTB check on open sections, use 6.3.2.2 and Tables 6.3–6.4, rather than the more favourable modified rolled-section method. Its reduction formula has the same form, with lambda-LT and alpha-LT. Class 1/2 I-sections use plastic moduli; the channel is deliberately checked elastically.

[p9] Elastic torsion model

[p10] For open sections use the elastic interaction of St Venant and warping torsion in EN 1993-1-1, 6.2.7(2)–(6), and P385 Sections 2–4 and Appendix C [R1, R4]. End twist is restrained and end warping is free: theta = 0 and theta-double-prime = 0 at both ends. Warping fixity is not credited. The following closed-form solution is used for a point torque Q at x = c, and superposed for multiple torques.

[p15] Here B is the bimoment in Nmm²; Q and both torsional moments are in Nmm. Differentiating the displayed B gives Tw. For a uniformly distributed torque m, write l = L/2 and u = l/a. The symmetric maximum values and support torque split are

[p19] These expressions follow the governing equation EIw theta-fourth-derivative − GIt theta-double-prime = m and the stated boundary conditions. P385 Sections 2.1–2.2 give torsional shear tau-t = Tt t/It, warping normal stress sigma-w = B Wn/Iw and warping shear tau-w = Tw Sw/(Iw t) [R4]. Hollow sections use St Venant torsion only, as permitted by EN 1993-1-1, 6.2.7(7).

[p20] C052 SHS column in simple construction

[p21] 1 Compression and eccentric moments

[p22] The checked storey is A–B, height 3500 mm. Upper storey B–C is 3000 mm and carries N1,Ed = 165 kN. Add the three beam reactions at B to determine compression below that level. Adopt the UK simple-construction reaction eccentricity 100 mm from the column face, from P362, 6.3.4(4), p. 60 [R5]. For the 150 mm SHS, e = 75 + 100 = 175 mm.

[p24] The same section above and below B gives a lower-storey distribution fraction proportional to I/L. Beams 1 and 3 are opposite each other along y, so their imbalance bends about z; beam 2 along z bends about y. The nominally pinned base has zero applied end moment.

[p28] 2 Properties classification and applicability

[p29] P363 Table B-20 [R3] gives A = 2870 mm², Iy = Iz = 10.00 × 10⁶ mm⁴ and Wpl,y = Wpl,z = 156000 mm³ for 150 × 150 × 5 hot-finished SHS. Use fy = 355 and the common resistance factors. EN 1993-1-1 Table 5.2 [R1] gives

[p32] The section is Class 2. The member is a hollow section, laterally restrained in both directions at floors and unrestrained between them; both moment diagrams are linear. SN048b Section 1 and Section 2.2.1, and P362 6.3.4 [R5, R6], permit the simplified interaction for a pinned-base moment ratio psi = 0 only if NEd/Nb,y,Rd does not exceed 0.83. Check that condition below.

[p33] 3 Member resistances and interaction

[p34] Take both buckling lengths as 3500 mm without beneficial rotational restraint. Hot-finished S355 SHS uses curve a, alpha = 0.21, EN 1993-1-1 Table 6.2 [R1]. The two axes are identical.

[p43] Ordinary LTB does not apply to a square hollow section, EN 1993-1-1, 6.3.2.1(2) [R1]. Apply the single SN048b Section 1 interaction, with coefficients 1.0 and 1.5 [R6].

[p46] 4 Tabulated route

[p47] P363 Table D-20 gives Nb,Rd = 880 kN at 3 m and 756 kN at 4 m for this SHS; linearly interpolate at 3.5 m. Table D-110 gives Mc,Rd = 55.4 kNm, and D-236 gives Npl,Rd = 1020 kN [R3]. Table rounding and linear interpolation explain the difference from the calculated buckling resistance.

[p51] Conclusion. The Class 2 SHS meets the pinned-base applicability condition and the simplified biaxial interaction. Both calculation and interpolation routes pass; the larger utilisation is 0.797.

[p52] C054 RHS edge beam under torsion

[p53] 1 Factored actions

[p54] Use the prescribed EN 1990 Expression (6.10b), with UK factors xi = 0.925 and gamma-G = 1.35: Annex A1 Table A1.2(B) and its UK NA [R7]. There is no variable action in this case. All permanent loads are unfavourable, so the multiplier is 0.925(1.35) = 1.24875. The brickwork alone is eccentric by 172 mm.

[p61] 2 Properties and classification

[p62] Adopt the hot-finished property route for the specified 250 × 150 × 8 RHS. P363 B-26 [R3] gives A = 6080, Iy = 51.10 × 10⁶, Iz = 23.00 × 10⁶, It = 50.20 × 10⁶ mm⁴, Wpl,y = 501000 and Wt = 506000 mm³. Use fy = 355, gamma-M0 = gamma-M1 = 1.0. EN 1993-1-1 Table 5.2 gives

[p65] The section is Class 1 in major-axis bending. The support details restrain twist while permitting ordinary simple-support bending rotation.

[p66] 3 Shear torsion and bending

[p67] Use EN 1993-1-1, 6.2.6(6), with conservative eta = 1.0. The clear web ratio (250 − 16)/8 = 29.25 is below 72 epsilon = 58.5804, so shear buckling needs no reduction. Use the closed-section torsion and shear interaction in 6.2.7(7), (9), Equation (6.28), and P385 Sections 3.1.2 and 6.2 [R1, R4].

[p75] The low transverse shear needs no further bending reduction under 6.2.8(2). Closed-section torsional shear coexists with flange bending stress, so P385 3.1.2 reduces the plastic bending resistance by 1 − eta-t even though transverse shear is small [R4].

[p79] 4 LTB and service twist

[p80] Use the conservative RHS expression in P363 Note 8.2.2, p. A-26, with C1 = 1.0 and no warping term [R3]. The loads are treated as acting at the shear-centre height for LTB; the stated transverse eccentricity is already included in the torsion calculation.

[p83] The UK limiting slenderness 0.4, used by P363 Note 8.2.2 and EN 1993-1-1 UK NA.2.17–2.18, permits LTB effects to be neglected. The independently derived limiting length is 12.525 m, also matching the P363 D-116 rounded value 12.5 m [R1, R3].

[p86] Conclusion. The RHS passes strength, shear/torsion interaction and LTB applicability. The service twist is 0.000914 rad. Each end connection must prevent twisting and resist 3.093 kNm design torque together with 30.981 kN vertical shear; a slip-resistant or equivalent positive rotational restraint is required. The unspecified weld size is not assigned an invented connection resistance.

[p87] C057 Braced building sway stability

[p88] 1 Combination and vertical actions

[p89] Use the wind-leading fundamental ULS combination EN 1990 Equation (6.10), with gamma-G = 1.35, leading wind factor 1.50, and accompanying factors 1.50 psi-0 [R7]. UK Table NA.A1.1 gives psi-0 = 0.7 for office floor loading and 0.5 for snow below 1000 m altitude. Thus the office factor is 1.05 and snow factor is 0.75. The plan area is 48(14) = 672 m², with three loaded floors and one roof.

[p94] 2 Wind and imperfection forces on one braced bay

[p95] Each end bracing carries half the whole-building horizontal loading. The total height is 5 + 3(4.5) = 18.5 m. As a necessary distribution selection, take the supplied resultant wind as uniform over height and distribute it to the roof and floor levels by half-storey tributary heights. The base tributary strip goes directly into the foundation. Treat the supplied analysis drifts as the response for this ULS combination and its imperfection forces.

[p98] EN 1993-1-1, 5.3.2(3) and (7) [R1], gives equivalent horizontal forces from phi = (1/200) alpha-h alpha-m = 0.005, using the supplied reduction factors 1.0. Apply this to the factored gravity load, then assign half to each braced bay.

[p101] The wind entries sum to 693.750 kN. The gravity allocation includes half the loads in all gravity columns whose P–delta effects are stabilised by this bracing; using only the braced-frame tributary gravity would omit the unbraced bays.

[p102] 3 Storey quantities and stability criterion

[p103] Use the storey approximation in EN 1993-1-1, 5.2.1(4), Equation (5.2) [R1]. HEd is the sum of horizontal floor/roof actions at and above the storey, excluding the direct base strip. VEd is the corresponding accumulated half-building gravity load. Storey drift is the difference between consecutive supplied lateral displacements.

[p113] Conclusion. The second storey governs at alpha-cr = 30.52. All four storeys exceed 10, so second-order sway effects may be neglected for elastic global analysis under EN 1993-1-1, 5.2.1(3). They also exceed the corresponding plastic-analysis threshold 15. This conclusion applies to the stated wind-leading combination and the explicit uniform-height wind distribution.

[p114] C058 UKC beam with eccentric suspension rod

[p115] 1 Properties actions and flange force estimate

[p116] P363 B-8/B-9 [R3] gives the 254 × 254 × 73 UKC: h = 254.1, b = 254.6, tw = 8.6, tf = 14.2, r = 12.7, A = 9310 mm², Iy = 114.0 × 10⁶, Iz = 39.10 × 10⁶ mm⁴, Wpl,y = 992000 and Wpl,z = 465000 mm³. Use fy = 275 and fu = 410 N/mm². P385 Table A.2, p. 53 [R4], supplies the more detailed torsion values It = 580000 mm⁴, Iw = 0.563 × 10¹² mm⁶ and Sw1 = 13.80 × 10⁶ mm⁴. The flange-centre spacing is h0 = 254.1 − 14.2 = 239.9 mm.

[p117] Use EN 1990 Equation (6.10), permanent-action factor 1.35 [R7]. The rod torque is applied at mid-span, and end connections prevent twist while leaving warping free.

[p122] The permitted simplified estimate neglects St Venant resistance and replaces the torque with opposing flange forces: EN 1993-1-1, 6.2.7(7), and P385 2.2 [R1, R4].

[p125] 2 Elastic torsion split

[p126] Use the shared free-warping model with L = 4000, c = 2000 and Q = 7.4925 × 10⁶ Nmm. For a central torque the hyperbolic solution simplifies as follows [R4, Appendix C].

[p135] The elastic interaction reduces the flange warping moment below the simplified 31.232 kNm estimate. The displayed torques sum to Q/2 = 3.74625 kNm on each half-span, with opposite signs on the two halves.

[p136] 3 Classification hole and bending resistance

[p137] EN 1993-1-1 Table 5.2 gives epsilon = sqrt(235/275) = 0.924416. The flange outstand ratio is (254.6 − 8.6 − 25.4)/(2 × 14.2) = 7.7676 < 9 epsilon = 8.3197. The web ratio 200.3/8.6 = 23.2907 < 72 epsilon = 66.5579. The section is Class 1 [R1].

[p138] The 27 mm rod hole is in the tension flange. Check the net tension-flange force condition of EN 1993-1-1, 6.2.5(4), with the UK net-fracture factor 1.1 [R1].

[p142] The gross major-axis plastic resistance may be retained. To be conservative for the eccentric hole under transverse flange bending, also reduce the bottom-flange plastic modulus explicitly. Model the hole as a 27 mm strip centred 75 mm from the web centreline. Equal net areas put the flange plastic neutral axis at y-p = −27/2 = −13.5 mm.

[p148] Use the plastic interaction in P385 3.1.2, p. 22 [R4]. It requires the minor-axis effect of section rotation. As an explicit engineering allowance for possible additional rotation during plastification, use 1.25 times the elastic ULS rotation; this 25% allowance is a conservative selection, not a Eurocode coefficient.

[p151] 4 Shear including torsion

[p152] Use EN 1993-1-1, 6.2.6 and 6.2.7(9), Equation (6.26), for the I-section web [R1]. The clear web ratio (254.1 − 28.4)/8.6 = 26.244 < 72 epsilon, so shear buckling is not required with eta = 1.0.

[p159] The maximum flange St Venant shear is 1.780462 × 10⁶(14.2)/580000 = 43.5906 N/mm². Even conservatively adding the flange warping shear gives less than 0.5 fy/sqrt(3) = 79.386 N/mm². No high-shear bending reduction is needed under 6.2.8 and P385 3.1.2 [R1, R4].

[p160] 5 LTB interaction and service rotation

[p161] For LTB, adopt a uniform-moment envelope C1 = 1.0 and ignore the favourable height of the load suspended below the shear centre. Use the fork-end, free-warping elastic Mcr in P362 6.3.2.2 [R5] and EN 1993-1-1 general-case curve a, alpha-LT = 0.21, Table 6.4, since h/b < 2 [R1].

[p166] Use EN 1993-6 Annex A Equation (A.1), as restated in P385 3.2, p. 24 [R4, R9]. Select conservative Cmz = 1.0. Its remaining factors and complete interaction are

[p172] Conclusion. The beam passes the adopted plastic cross-section, torsional shear and LTB interaction checks, including a conservative hole deduction and rotation allowance. The permanent rotation is about 2.20 degrees. The rod and its seating must accommodate that inclination through articulation and clearance, or their secondary bending must be assessed. No universal allowable rotation has been assumed.

[p173] C059 Crane runway beam

[p174] 1 Properties classification and actions

[p175] P363 B-2/B-3 [R3] gives the 533 × 210 × 101 UKB: h = 536.7, b = 210.0, tw = 10.8, tf = 17.4, r = 12.7, A = 12900 mm², Iy = 615.0 × 10⁶, Iz = 26.90 × 10⁶ mm⁴, Wpl,y = 2610000 and Wpl,z = 399000 mm³. P385 A.1, p. 51 [R4], gives It = 1.010 × 10⁶ mm⁴, Iw = 1.810 × 10¹² mm⁶ and Sw1 = 24.90 × 10⁶ mm⁴. Adopt fy = 265 N/mm² throughout, conservatively matching the thicker flange.

[p176] EN 1993-1-1 Table 5.2 [R1] gives epsilon = 0.941697. Flange outstand/tf = 4.9943 < 9 epsilon = 8.4753; web flat ratio = 476.5/10.8 = 44.1204 < 72 epsilon = 67.8022. The section is Class 1. The full clear-web ratio 501.9/10.8 = 46.4722 is also below 72 epsilon with eta = 1.0.

[p177] The supplied wheel forces and 2 kN/m are already ULS values. Retain the stated wheel positions x = 3 and 6 m on L = 7.5 m. Each wheel applies 50 kN vertically and 3 kN horizontally, both horizontal loads in the same direction. Vertical shear changes sign at the left wheel, so the maximum vertical moment is there.

[p183] 2 Torsion and rotation

[p184] The vertical wheels act at the top flange on the web centreline, through the elastomeric pad. Their height affects LTB but does not create a first-order torque. The horizontal wheel load acts at rail height h/2 + 65 = 333.35 mm above the shear centre. Use the shared elastic point-torque solution with free end warping [R4].

[p193] The maximum twist is the root of Tt = Ttotal − B-prime = 0 between the wheels. The detailed solution gives support St Venant torque 0.5864 kNm at the right end; use the prescribed conservative maximum 0.600 kNm for resistance. The total right support torque is 1.20006 kNm, so that value must not be confused with its St Venant part.

[p194] 3 Cross section and shear

[p195] Use the P385 3.1.2 plastic interaction [R4]. Include horizontal bending and the rotated-axis effect of vertical bending. As in C058, adopt a stated 25% allowance on elastic twist when evaluating this additional minor-axis moment.

[p200] EN 1993-1-1, 6.2.6 and 6.2.7(9), Equation (6.26) [R1], gives

[p206] Peak flange St Venant shear is 10.3366 N/mm². The largest warping torque, 0.62255 kNm just before the left wheel, gives tau-w = 0.62255 × 10⁶(24.90 × 10⁶)/(1.81 × 10¹² × 17.4) = 0.4922 N/mm². Horizontal shear contributes at most 3600/[2(210)(17.4)] = 0.4926 N/mm² on the flange-area estimate. Their combined envelope is well below 0.5 fy/sqrt(3) = 76.499 N/mm²; the low-shear branch applies.

[p207] 4 LTB and combined member resistance

[p208] Use the supplied LTBeam elastic critical moment Mcr = 320 kNm, which accounts for the specified load heights and restraint arrangement. Use the conservative general LTB method in EN 1993-1-1, 6.3.2.2: rolled I-section h/b = 2.5557 > 2, curve b, alpha-LT = 0.34, Table 6.4 [R1].

[p213] Use EN 1993-6 Annex A Equation (A.1) and P385 3.2, with conservative Cmz = 1.0 [R4, R9].

[p218] 5 Serviceability

[p219] For the characteristic SLS assessment, reverse the UK crane and permanent action factor 1.35, from EN 1991-3 Annex A Table A.1 and UK NA.2.6 [R8]. This assumes the supplied design wheel values include that partial factor; no further dynamic reduction is introduced. Thus each characteristic vertical wheel is 37.0370 kN, each horizontal wheel is 2.22222 kN, and the permanent UDL is 1.48148 kN/m. Apply the prescribed central twist, 5% above the left-wheel value.

[p221] For a point force P at c, simply supported elastic deflection on the left of that force is P(L − c)x[L² − (L − c)² − x²]/(6LEI), with its mirrored form on the right. Superpose the two wheels and the UDL w x(L³ − 2Lx² + x³)/(24EI). These elementary elastic expressions use the same simple supports as the force analysis.

[p224] The rail displacement includes section twist. At the centre, the prescribed rotation gives 9.07657 mm total horizontal rail movement. For a conservative whole-span envelope, add the maximum horizontal bending displacement to rail height times the larger calculated maximum twist, 0.01565693/1.35.

[p228] EN 1993-6, 7.3 and Tables 7.1(a) and 7.2(a) [R9], give these horizontal and vertical deformation limits, subject to agreement for the crane system. Both are satisfied.

[p229] Conclusion. The specified crane beam passes the requested bending, shear/torsion and member interaction checks. The member interaction utilisation is 0.685. The characteristic rail and vertical deflections also satisfy the stated code reference limits under the explicit 1.35 load-factor interpretation.

[p230] C061 Channel lintel with underside plate

[p231] 1 Properties and permanent actions

[p232] Use the exact 300 × 100 × 46 UKPFC in S275. P363 B-42/B-43 [R3] gives h = 300, b = 100, tw = 9, tf = 16.5, r = 15, A = 5800 mm², Iy = 82.30 × 10⁶, Iz = 5.680 × 10⁶ mm⁴, Wel,y = 549000 and Wel,z = 81700 mm³. Use fy = 265 N/mm², conservatively applying the flange strength throughout. P385 Table A.3, p. 54 [R4], gives It = 389000 mm⁴, Iw = 0.0813 × 10¹² mm⁶, Wn0 = 8330 mm² and Sw2 = 2.60 × 10⁶ mm⁴. Its refined It is used instead of the older P363 approximation.

[p233] The same table puts the shear centre 36.7 mm left of the web centre, and 62.7 mm left of the section centroid. With x = 0 at the outer left web face, xS = 4.5 − 36.7 = −32.2 mm and xC = −32.2 + 62.7 = 30.5 mm. The underside plate contributes weight, but no composite stiffness or resistance. Adopt the conservative steel unit weight 78.5 kN/m³ from EN 1991-1-1:2002 Annex A Table A.4 [R7].

[p235] Apply the explicit 2 m wall-height override in this case: brickwork = 2.25(2) = 4.50 kN/m and blockwork = 1.50(2) = 3.00 kN/m. This overrides the 5.18 kN/m label. Retain the supplied channel load 0.45 kN/m. Use EN 1990 Equation (6.10), permanent factor 1.35 [R7].

[p239] 2 Torque from the load positions

[p240] The geometry gives load positions relative to the outer web face: brickwork x = −80 − 102/2 = −131 mm; blockwork x = 20 + 90/2 = 65 mm; channel self weight x = 30.5 mm; plate centre x = −160 + 240/2 = −40 mm. Calculate torsion about the shear centre, not the centroid [R4, Section 4].

[p245] Use the shared UDL torsion solution with twist-restrained, free-warping ends. The plate is excluded from It and Iw.

[p250] 3 Classification and cross section

[p251] EN 1993-1-1 Table 5.2 [R1] gives epsilon = 0.941697. The tabulated flange outstand ratio 4.61 is below 9 epsilon = 8.4753, and web ratio 237/9 = 26.333 is below 72 epsilon = 67.8022. The section is Class 1 in bending. Select conservative elastic stress verification, permitted by 6.2.1(5), rather than using its available plastic reserve.

[p256] Use the flange-alone elastic modulus Welf = tf b²/6 = 27500 mm³ and define the equivalent flange warping moment by sigma-w Welf. This preserves the actual tabulated sectorial peak stress of the channel, including its web participation, rather than imposing a doubly symmetric I-section warping function [R4, 4.2].

[p259] 4 Shear and elastic yield interaction

[p260] The clear-web ratio (300 − 33)/9 = 29.667 < 72 epsilon, so shear buckling is not required for eta = 1.0, EN 1993-1-1, 6.2.6(6). For a rolled channel use the channel shear area and the combined St Venant/warping reduction in Equation (6.27) [R1].

[p267] For an additional conservative elastic check, combine the maximum direct-stress envelope with the web shear envelope, even though they occur at different points. EN 1993-1-1 Equation (6.1) [R1] gives

[p271] 5 LTB and service response

[p272] For the LTB load-height interpretation, take blockwork at the top flange, brickwork at the underside and plate weight at z = −155 mm. The combined UDL height is [4.5(−150) + 3(150) + 0.1884(−155)]/8.1384 = −31.235 mm, below the shear centre. Ignore that favourable stabilising height and use C1 = 1.0 in the fork-end elastic critical-moment expression of P362 6.3.2.2 [R5]. The channel is symmetric about its horizontal major axis, so the vertical monosymmetry term is zero. Its horizontal shear-centre eccentricity has already been included in the first-order torque.

[p275] Select general LTB curve d, alpha-LT = 0.76, for the channel under EN 1993-1-1 Table 6.4. Consistently retain elastic bending resistance in this conservative route [R1].

[p278] Use P385 3.2 and EN 1993-6 Annex A, with Cmz = 1.0 [R4, R9].

[p285] The outer brickwork is 98.8 mm from the shear centre. Its additional vertical movement from section twist is at most 98.8(0.01049583) = 1.03699 mm; a conservative combined vertical movement is 4.86911 mm. The underside plate is not credited with composite stiffness.

[p286] Conclusion. The channel passes the elastic section, torsional shear and LTB interaction checks; member utilisation is 0.581. The permanent twist is about 0.60 degrees. No masonry movement or rotation limit is supplied, so the calculated 4.87 mm outer-leaf movement and twist must be compared with the project detail and finish requirements before claiming full serviceability compliance.

[p287] C062 RHS lintel with underside plate

[p288] 1 Properties and actions

[p289] Use 300 × 100 × 8 hot-finished S355 RHS. P363 B-26 [R3] gives A = 6080 mm², Iy = 63.10 × 10⁶, Iz = 10.80 × 10⁶, It = 30.70 × 10⁶ mm⁴, Wpl,y = 546000, Wpl,z = 245000 and Wt = 387000 mm³. Use fy = 355 and gamma-M0 = gamma-M1 = 1.0. The plate is not composite; add its 0.1884 kN/m weight. Unlike C061, this case has no numerical wall-load override: retain the specified 5.18 kN/m outer leaf, 3.00 inner leaf and 0.47 RHS weight.

[p293] 2 Torsion and section classification

[p294] The RHS shear centre and centroid are both at x = 50 mm from its left face. Geometry gives brickwork at −131 mm, blockwork at 65 mm and the plate centre at −40 mm. Thus their eccentricities are −181, +15 and −90 mm. The RHS self weight has zero eccentricity. Use EN 1993-1-1 6.2.7(7) and P385 6.1 [R1, R4].

[p298] EN 1993-1-1 Table 5.2 [R1] gives epsilon = 0.813617; cf/t = (100 − 24)/8 = 9.5 < 33 epsilon = 26.8493, and cw/t = (300 − 24)/8 = 34.5 < 72 epsilon = 58.5804. The section is Class 1 in bending. The clear-web shear ratio (300 − 16)/8 = 35.5 is also below 72 epsilon for eta = 1.0.

[p299] 3 Combined resistance

[p300] Use the closed-section torsion/shear model and plastic bending reduction in P385 3.1.2 and 6.2 [R4], together with EN 1993-1-1 6.2.6–6.2.9 [R1].

[p308] Include the small rotated-axis moment using the ULS elastic twist 1.35 theta-k. With no axial force, the RHS biaxial exponents are alpha = beta = 1.66 in EN 1993-1-1 Equation (6.41), also used by P385 [R1, R4].

[p311] 4 Stability and serviceability

[p312] Use the P363 Note 8.2.2 RHS critical-moment expression with C1 = 1.0 [R3]. Taking all vertical load at shear-centre height ignores the net stabilising load height from the underside outer leaf; the opposite top/bottom wall loads have the same UDL pattern. No intermediate lateral restraint is credited.

[p316] LTB reduction is not required under the UK 0.4 threshold [R1, R3]. The section remains checked for the applied torsion separately.

[p320] Conclusion. The RHS passes the requested combined strength and stability checks. Its permanent twist is 0.0655 degrees and the outer-leaf vertical-movement envelope is 5.63 mm. The ends must resist 3.070 kNm ULS torque and prevent twist. A project limit for masonry movement is not supplied, so numerical service response is reported without inventing a universal acceptance limit.

[p321] C063 S460 SHS tension member and connection

[p322] 1 Geometry materials and factors

[p323] The fixed member is cold-formed 120 × 120 × 6.3 SHS in S460; the connection plate is 160 × 545 × 40 S355, with six M30 class 8.8 bolts in two transverse rows and three longitudinal positions. The pitches are 75 + 75 longitudinally and 80 transversely; end distances are 60 and side edges 40 mm. The bolt region is 60 + 75 + 75 + 60 = 270 mm long, leaving the specified 275 mm welded region, total 545 mm. The axial design force is 1220 kN. Interpret Class A as Eurocode Category A, the ordinary bearing-type connection in EN 1993-1-8 Table 3.2.

[p324] Use conservative S460MH strengths fy = 460 and fu = 530 N/mm², covering the lower tensile-strength option among the S460 hollow-section grades. These values are in the EN 10219-1 S460MH mechanical properties reported by Mannesmann [R11]. Use S355 plate fy = 345 and fu = 470 for its 40 mm thickness. Bolts have fub = 800, tensile stress area As = 561 mm² and normal holes d0 = 33 mm: EN 1993-1-8 Table 3.4 and EN 1090-2 normal-hole table [R2]. Take threads in the single shear plane, conservatively.

[p325] The exact 6.3 mm cold-formed size is not tabulated in the selected P363 range. Derive its area using the P363 Note 3.4 nominal cold-formed corner convention: outer radius 2.5t and inner radius 1.5t for 6 < t ≤ 10 mm [R3]. No cold-forming strength enhancement is credited.

[p328] Use the common UK factors: gamma-M0 = 1.0, member net-fracture factor 1.1, and connection bolt, block-tearing and weld factor 1.25 [R1, R2]. Adopt concentric force transfer through all four specified longitudinal weld lines. The intact SHS section lies outside the transfer region; any construction slots are taken to end within that completed region, with no unreinforced slot overrun. No unspecified bolt holes are deducted from the SHS.

[p329] 2 Detailing and SHS resistance

[p330] EN 1993-1-8, 3.5 and Table 3.3 [R2], gives the following minima for d0 = 33 mm. For this internal, unexposed connection, the relevant maximum spacings are comfortably above the specified values.

[p334] The longitudinal bolt-group length is 150 mm < 15d = 450 mm, so the long-joint bolt reduction is 1.0 under EN 1993-1-8, 3.8.1 [R2]. Use EN 1993-1-1, 6.2.3, for gross tension [R1].

[p336] For local wall shear alongside the four weld lines, conservatively use the same effective length as the weld, 275 − 2(8) = 259 mm, on each path. Check shear yielding and connection shear rupture; the latter uses the connection factor 1.25 [R1, 6.2.6; R2, 3.10.2].

[p340] 3 Plate tension and block tearing

[p341] Use gross yielding and net fracture under EN 1993-1-1, 6.2.3 [R1], with two normal holes through the critical transverse section.

[p345] EN 1993-1-8, 3.10.2, gives the concentric block resistance fu Ant/gamma-M2 + fy Anv/(sqrt(3) gamma-M0) [R2]. Use the conservative inner block bounded by the two longitudinal bolt lines; the tension leg is the net 80 mm gauge.

[p349] Also check a one-sided edge block against half the force. Apply the conservative eccentric block tension coefficient 0.5, rather than claiming concentric loading for that partial block.

[p353] 4 Bolts and complete group

[p354] Use EN 1993-1-8 Table 3.4 [R2]. The side-edge and transverse-pitch branches give the same bearing factor; distinguish longitudinal end bolts from internal bolts.

[p361] Every bolt bearing resistance exceeds its shear resistance. The ordinary bearing-type group is therefore governed by six single-shear bolt resistances; no slip resistance or pretension is credited.

[p363] 5 Four fillet welds and conclusion

[p364] Use the simplified weld method in EN 1993-1-8, 4.5.3.3 [R2], with the weaker S355 plate, fu = 470 and beta-w = 0.90. Deduct two legs per run for effective length under 4.5.1(2). Each 259 mm run exceeds max(30, 6a) = 33.6 mm. Its length is also below 150a = 840 mm, so no long-weld reduction applies under 4.11.

[p370] Conclusion. The SHS, plate, block-tearing paths, six-bolt group and four 8 mm weld lines pass. Gross SHS yielding governs at 1255.32 kN. This verification uses the stated concentric four-line transfer detail and the explicit absence of an unreinforced slot overrun.

[p371] C064 S690 RHS lattice girder chord

[p372] 1 Local effects and section properties

[p373] Use the supplied complete-truss compression NEd = 1880 kN. It cannot be reconstructed from only the three local 80 kN point forces. For the 3.6 m chord segment, the 80 kN load at B produces 40 kN internal shear on each side; the loads at A and C act directly at the boundary joints. Equal hogging end moments are −36 kNm. The central simple-span moment from B alone is 80(3.6)/4 = 72 kNm, so the moment at B is +36 kNm. The maximum absolute major-axis moment is therefore 36 kNm and VEd = 40 kN.

[p374] For 200 × 120 × 8 hot-finished RHS, P363 B-25 [R3] gives A = 4800 mm², Iy = 25.30 × 10⁶, Iz = 11.30 × 10⁶, It = 25.00 × 10⁶ mm⁴, Wpl,y = 313000 and Wpl,z = 218000 mm³. These geometric properties do not depend on steel grade. Use the specified S690 material, fy = 690 N/mm² for this 8 mm wall, under EN 1993-1-12, 2.1 and Table 1 [R10]. Use gamma-M0 = gamma-M1 = 1.0.

[p375] 2 Classification and cross section interaction

[p376] Conservatively classify under uniform compression, EN 1993-1-1 Table 5.2 [R1].

[p380] The web is Class 2 and the flange Class 1; adopt overall Class 2. For shear buckling use eta = 1.0 and EN 1993-1-1, 6.2.6(6).

[p384] No high-shear reduction is needed. Use the Class 2 RHS compression-and-bending rule in EN 1993-1-1, 6.2.9.1, Equations (6.39)–(6.40); EN 1993-1-12 introduces no change to that cross-section rule [R1, R10].

[p389] 3 Flexural buckling factors

[p390] EN 1993-1-12, 2.1, additional rule to EN 1993-1-1 Table 6.2, extends the S460 buckling selections to grades above S460 up to S700 [R10]. Thus the hot-finished S690 RHS uses curve a0, alpha = 0.13, about both axes. Retain the prescribed Ly,cr = 3600 and Lz,cr = 1800 mm.

[p391] Major axis:

[p397] Minor axis:

[p403] 4 LTB and both member equations

[p404] Check RHS LTB rather than relying solely on its hollow shape. P363 Note 8.2.2 gives the closed-section critical moment with C1 = 1.0; adopt a uniform absolute moment envelope and fork-end factors 1.0 [R3].

[p407] The UK limiting-slenderness branch applies. Use EN 1993-1-1, 6.3.3(4), Equations (6.61)–(6.62), Annex B Method 2 and Table B.1 RHS plastic branch [R1, R10].

[p408] Use a uniform absolute 36 kNm envelope over A–C, giving Cmy = 1.0 under Table B.3. This conservatively ignores the moment reversals. Mz,Ed = 0 eliminates the kzz and kyz terms.

[p414] Conclusion. The specified S690 RHS passes the requested classification, combined section and member checks. The major-axis member interaction governs at utilisation 0.967, retaining the prescribed buckling lengths. Welded joints and alternative material sections are outside this case.

[p415] C065 S460M internal column

[p416] 1 Checked segment axial force and properties

[p417] Interpret the 4 m checked column as the segment between the upper and lower beam levels. The 7775 kN arrives above the upper level. Its four separate 225 kN beam reactions enter the checked segment; the four lower-level reactions enter below that segment. Keep these two sets distinct.

[p420] Opposing beam reactions are equal at both levels. Their moments about each axis cancel at equal eccentricities, including the prescribed 100 mm offsets from the flange or web faces. Thus no nominal bending moment is left to distribute; the I/L ratio assumption does not change this axial-only result [R5, 6.3.4; R6].

[p421] P363 B-8/B-9 [R3] gives 356 × 368 × 177 UC: actual h = 368.2, b = 372.6, tw = 14.4, tf = 23.8, r = 15.2, clear web depth 290.2, A = 22600 mm², Iy = 571.0 × 10⁶ and Iz = 205.0 × 10⁶ mm⁴; mass = 177.0 kg/m. S460M to EN 10025-4 has fy = 440 N/mm² for 16 < t ≤ 40 mm, confirmed by the ArcelorMittal product-standard table [R11]. Conservatively use this flange-controlled strength for the whole section, including the thinner web. Use the common factors 1.0.

[p422] 2 Classification and section compression

[p423] Use EN 1993-1-1 Table 5.2 and 6.2.4 [R1].

[p428] The flange is Class 2, the web Class 1, and the whole section Class 2. The gross area is effective.

[p431] 3 Minor axis buckling

[p432] Use the supplied Lcr,z = 4000 mm. In EN 1993-1-1 Table 6.2, a rolled S460 H-section with h/b = 368.2/372.6 = 0.9882 ≤ 1.2 and tf ≤ 100 uses curve a, alpha = 0.21, about the minor axis [R1]. This is the rolled H-section selection; do not substitute the hot-finished hollow-section curve a0.

[p440] The specified 4 m segment between the two beam levels passes narrowly. For completeness, if the checked segment were instead below both sets of reactions while retaining a 4 m buckling length, its force would be 9575 kN and its utilisation would be 9575/8804.568 = 1.08750; that location would fail. The supplied geometry therefore matters to the conclusion.

[p441] 4 Weight comparison

[p442] Use the supplied 356 × 406 × 235 S355 comparison only for mass. P363 B-8 gives its tabulated mass 235.1 kg/m [R3]. No resistance verification or redesign of that alternative is performed.

[p446] Conclusion. The Class 2 S460M column between the two beam levels passes section compression and minor-axis buckling, with buckling utilisation 0.985. Its tabulated mass is 24.7% lower than the specified S355 comparison. The larger 9575 kN force below both levels is not covered by that passing result.

[p447] References

[p448] The calculations use general design rules, analytical formulae and property tables. Printed-page and clause references are given beside the relevant selections. Numerical results are independently developed for the supplied cases.

[p449] R1. BS EN 1993-1-1:2005 and UK National Annex. 3.2.6; 5.2.1 and Equation (5.2); 5.3.2; Table 5.2; 6.2.1, 6.2.3–6.2.10; 6.3.1 and Tables 6.1–6.2; 6.3.2.2 and Tables 6.3–6.4; 6.3.3 and Annex B Tables B.1/B.3. UK NA.2.4, NA.2.15 and NA.2.17–2.21. Standard.

[p450] R2. BS EN 1993-1-8:2005 and UK National Annex. 3.5 and Table 3.3 detailing; Table 3.4 bolt shear and bearing; 3.8.1 long joints; 3.10.2 block tearing; 4.5 and Table 4.1 welds; 4.11 long welds; UK NA.2.2 resistance factor. Normal M30 clearance holes and bolt stress areas are the standard EN 1090-2/ISO fastener dimensions used with those rules. Standard.

[p451] R3. SCI P363, Steel Building Design Design Data, 2015 reprint. Notes 3.4 and 5.2; Note 8.2.2, p. A-26; section Tables B-2/B-3, B-8/B-9, B-20, B-25/B-26, B-42/B-43; resistance Tables D-20, D-110, D-116 and D-236. Publication.

[p452] R4. SCI P385, Design of Steel Beams in Torsion, 2011. General Sections 2.1–2.3 elastic torsion; 3.1.1–3.1.2 cross-section interaction, pp. 20–23; 3.2 buckling interaction, pp. 23–24; 3.4 serviceability; 4.1–4.2 channels, pp. 27–28; 6.1–6.2 hollow sections; Appendix A Tables A.1–A.3, pp. 51–54; Appendix C general analytical formulae. Publication.

[p453] R5. SCI P362, Steel Building Design Concise Eurocodes, 2009. Section 6.3.2 for elastic critical moments and bending member checks; 6.3.4, pp. 59–60 for columns in simple construction, 100 mm reaction eccentricity and the 0.83 pinned-base axial-ratio condition. Publication.

[p454] R6. Access Steel NCCI SN048b-EN-GB, Verification of Columns in Simple Construction A Simplified Interaction Criterion. Section 1, p. 2, and 2.2.1, p. 3, with Tables 2.1–2.2. NCCI.

[p455] R7. BS EN 1990:2002+A1:2005 and UK National Annex. 6.4.3.2, Expressions (6.10) and (6.10b), Annex A1 Table A1.2(B), UK Table NA.A1.1 for combination factors and xi = 0.925; 6.5.3 for characteristic SLS actions. Steel unit weight is from BS EN 1991-1-1:2002 Annex A Table A.4. See P362 action-combination guidance. SCI guidance.

[p456] R8. BS EN 1991-3:2006 and UK National Annex. Annex A, A.2.2 and Table A.1; UK NA.2.6, unfavourable permanent and variable crane-action factors 1.35. Standard.

[p457] R9. BS EN 1993-6:2007. Annex A Equation (A.1) combined bending and torsion stability; 7.3 and Tables 7.1(a) and 7.2(a) horizontal rail and vertical runway-beam deformations. Standard.

[p458] R10. BS EN 1993-1-12:2007. 2.1, Table 1 for S690 strength and additional rule to EN 1993-1-1 Table 6.2 applying the S460 buckling selections to grades up to S700. Standard.

[p459] R11. Product strengths: BS EN 10025-4 S460M, fy = 440 N/mm² for 16 < t ≤ 40 mm, ArcelorMittal mechanical-property table. BS EN 10219-1 S460MH, fy = 460 and fu = 530 N/mm², Mannesmann mechanical-property table.


Table 1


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


Table 2


Level | Wind tributary height m | Wind kN | Imperfection kN | Gravity allocated to bay kN

First floor | 4.75 | 178.125 | 14.2128 | 2842.560

Second floor | 4.50 | 168.750 | 14.2128 | 2842.560

Third floor | 4.50 | 168.750 | 14.2128 | 2842.560

Roof | 2.25 | 84.375 | 2.7972 | 559.440

Base strip | 2.50 | 93.750 | 0 | 0


Table 3


Storey | h mm | Drift mm | HEd kN | VEd kN | alpha cr

1 | 5000 | 10.2 | 645.4356 | 9087.120 | 34.8174

2 | 4500 | 10.7 | 453.0978 | 6244.560 | 30.5154

3 | 4500 | 10.2 | 270.1350 | 3402.000 | 35.0315

4 | 4500 | 8.9 | 87.1722 | 559.440 | 78.7856


Table 4


Deflection at its maximum | Left wheel mm | Right wheel mm | UDL mm | Total mm

Vertical at x = 3772.5 mm | 2.377053 | 1.434122 | 0.472571 | 4.283746

Horizontal at x = 3774.75 mm | 3.260386 | 1.967586 | 0 | 5.227972