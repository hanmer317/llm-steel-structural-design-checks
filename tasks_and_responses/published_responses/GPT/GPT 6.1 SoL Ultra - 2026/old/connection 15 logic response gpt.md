[p1] Steel Connection Calculations for Fifteen Questions

[p2] This report assesses the fifteen fixed steel connection details in the supplied questions. It gives component resistances, numerical demand comparisons and the limitations of each stated calculation model. A passing component check is not extended to components excluded from the question. The principal conclusions are collected below; the full calculations follow in the original question order.

[p3] Assessment results

[p5] Standards material data and interpretation

[p6] C039, C041 and C124 use first-generation BS EN Eurocodes with the British National Annexes. The other questions use the first-generation SS EN adoptions and Singapore National Annexes. Clause references to Part 1-1, Part 1-5 and Part 1-8 refer respectively to EN 1993-1-1, EN 1993-1-5 and EN 1993-1-8 in the applicable national adoption. The Singapore Part 1-8 national foreword identifies SS EN 1993-1-8:2010 as the adoption of EN 1993-1-8:2005 with its 2005 and 2009 corrigenda. Its National Annex adopts the UK National Annex framework.

[p7] Steel strengths use the product-standard route permitted by the applicable NA to Part 1-1, 3.2.1(1), rather than mixing the simplified Eurocode Table 3.1 with product-standard values. EN 10025-2:2004, Table 7, gives S275 fy = 275 N/mm² for t ≤ 16 mm and 265 N/mm² for 16 < t ≤ 40 mm; S355 gives 355 and 345 N/mm² respectively. For the thicknesses in these questions, use fu = 410 N/mm² for S275 and 470 N/mm² for S355, unless a question expressly assigns a different value. The C110 rod fy is expressly 275 N/mm². E = 210000 N/mm² and ν = 0.30 follow Part 1-1, 3.2.6.

[p8] Resistance factors are γM0 = γM1 = 1.0 (applicable NA to Part 1-1, 6.1(1)); γM2 = 1.10 for member net tensile rupture (same provision); and γM2 = 1.25 for bolts, welds and plates in bearing (applicable NA to Part 1-8, 2.2(2), Table NA.1). Slip factors are identified separately where used. Where a conservative 1.25 is deliberately retained for block tearing or a perforated local shear section, that choice is stated beside the calculation.

[p9] Section properties use the traditional SCI P363 tables cited in each relevant question. Dimensions and radii from different editions are not combined. Forces are in kN, moments in kN m, lengths in mm, areas in mm² and stresses in N/mm² unless stated otherwise. Values displayed to two or three decimal places are rounded after calculation. “Pass” means the assessed component satisfies the stated resistance comparison; “conditional” means a specifically identified model or detail input remains unresolved.

[p10] General calculation sequence

[p11] For each detail, establish geometry, section properties and action distribution first. Then check fastener or weld actions, connected plate and member sections, local stability and any prescribed interaction. Assemble component resistances only where the question requests a joint resistance. Each question contains its own sequence, equations, substitutions and conclusion. Supplementary results are identified separately from the required governing criterion.

[p12] Reference sources

[p13] The following sources provide standards, generic rules and property data. The individual calculation sections cite the applicable clauses and tables next to their use.

[p14] EN 1993 Part 1 8 first generation standard text, with 2005 and 2009 corrigenda.

[p15] SCI P363 Steel Building Design Data, reprinted 2015, section dimension tables and explanatory notes.

[p16] SCI material property guidance, including the EN 10025-2 strength tables and NA material route.

[p17] Singapore Part 1 8 National Annex publisher record and its national foreword and scope preview.

[p18] SCI P358, Section 5, generic design procedures, especially Check 10 on p. 128 for the prescribed wall hierarchy. SCI AD 422 clarifies the plate-strength partial factor. The worked-example sections are not used.

[p19] ISO 898-1:2013, Table 4, for tensile stress areas; EN 10025-2:2004, Table 7, for material strengths. Additional generic SCI and component-method sources appear in the relevant sections.

[p20] Calculation basis for C115 C116 C117 and C119

[p21] These four sections use the first-generation SS EN 1993-1-1:2010, SS EN 1993-1-8:2010 and SS EN 1993-1-5:2009 with Singapore National Annexes. The load sharing and eccentricities are those expressly supplied. Each moment connection's web transfers its full shear, while its flanges transfer the specified end moment; the bolt-group moment is therefore Vz, not the applied end moment.

[p22] Notation: forces are in kN, dimensions in mm and stresses in N/mm² unless stated otherwise. For all plates and webs in these four tasks, fy = 355 and fu = 470 (EN 10025-2, thickness not exceeding 16 mm). The flange thicknesses above 16 mm have fy = 345; the flange force calculations below do not incorrectly apply 355 to those flanges. Adopt γM0 = γM1 = 1.00 (Singapore NA to SS EN 1993-1-1, 6.1(1)B), γM2 = 1.25 for connection failure and weld checks (Singapore NA to SS EN 1993-1-8, Table NA.1), and η = 1.0 (Singapore NA to SS EN 1993-1-5, 5.1(2)). Use γM2 = 1.25 conservatively for the local perforated-web checks below; this does not imply that the Singapore member net-tension factor in Part 1-1 is 1.25.

[p23] The calculation references, including accessible source links, are:

[p24] E8: EN 1993-1-8:2005, adopted by SS EN 1993-1-8:2010. Clauses and tables are identified beside the relevant calculations.

[p25] E5: EN 1993-1-5:2006, adopted by SS EN 1993-1-5:2009.

[p26] E1: EN 1993-1-1:2005, adopted by SS EN 1993-1-1:2010, particularly 6.2.6 and 6.2.8. The Singapore standard preview identifies its adoption and National Annex.

[p27] J5: SCI/CTICM, Multi-Storey Steel Buildings, Part 5: Joint Design, generic design rules 3.2.1–3.2.5 and Appendix A. Its worked examples are not used.

[p28] Section dimensions: SCI P363 traditional UK section dimensions, cross-checked against the manufacturer ArcelorMittal Orange Book. Root radii are kept consistent with the traditional section data: C115 and C116 r = 12.7; C117 r = 10.2; C119 r = 8.9. Current manufacturer tables can use slightly different root radii; none is substituted into the fixed geometry.

[p29] Singapore NA publications: Part 1-8 preview, Part 1-5 publisher record. The public previews identify the NAs but do not display every numerical table. The adopted Part 1-1 and Part 1-8 factors are also corroborated by the SCIA first-generation National Annex implementation documentation, Singapore entries for 6.1(1)B and 2.2(2). The publisher records Part 1-5 NA as an identical adoption of the British NA; η = 1.0 is the corresponding NA.2.4 selection under 5.1(2); it is independently identified in SCI P385.

[p30] Common bolt plate and weld equations

[p31] The equations in this subsection are applied numerically in each following task.

[p32] For M20 class 8.8 bolts, As = 245 mm² and fub = 800 N/mm² (E8 Table 3.1 and ISO 898-1:2013, Table 4, M20 coarse-thread tensile-stress area). With one threaded shear plane, E8 Table 3.4 gives:

[p33] Fv,Rd = αv fub As / γM2 = 0.6 × 800 × 245 / 1.25 = 94.08 kN per bolt.

[p34] Minimum distances (E8 Table 3.3) are e ≥ 1.2d0 = 26.4 and p ≥ 2.2d0 = 48.4. All specified distances and p = 60 satisfy these minimums. No slip check is appropriate for the stated non-preloaded bearing-type bolts. No packing is specified. Conservatively apply the long-joint rule in E8 3.8(1) to the seven-bolt C116 group: Lj = 360 > 15d = 300, βLf = 1 − (360 − 15 × 20)/(200 × 20) = 0.985. Its bolt resistance becomes 0.985 × 94.08 = 92.669 kN. The other bolt spans are no greater than 300 mm and use βLf = 1.0. The eccentric force distribution is explicitly retained.

[p35] Elastic bolt-group equilibrium (E8 2.5 and 3.12, elastic distribution consistent with J5 3.2.1) gives Fv = V/n, Fh,i = Vz yi/Σyi² and Fi = √(Fv² + Fh,i²). The six-, seven- and three-bolt ordinate sets are respectively ±150, ±90, ±30; ±180, ±120, ±60, 0; and ±60, 0.

[p36] Directional bearing follows E8 Table 3.4 and the J5 3.2.1 directional route. Fb,Rd = k1 αb fu d t / γM2. A conservative common envelope for all rows uses αv,b = min[evertical/(3d0), p/(3d0) − 1/4, fub/fu, 1], kv = 2.5; αh,b = min[eh/(3d0), fub/fu, 1], kh = min[2.8evertical/d0 − 1.7, 1.4p/d0 − 1.7, 2.5]. Using the minimum row resistance avoids crediting higher end-row coefficients. This is the directional component method: compare Fv with Fbv,Rd and Fh with Fbh,Rd, in addition to the resultant bolt shear check. For a horizontal force directed toward the support, using the free-edge coefficient is conservative.

[p37] The J5 3.2.2 plate checks use:

[p38] Gross shear with nominal-moment allowance: VRd,g = h t fy /(1.27√3 γM0).

[p39] Net shear: VRd,n = (h − nd0)t fu /(√3 γM2).

[p40] Eccentric block tearing: VRd,b = 0.5fu Ant/γM2 + fy Anv/(√3γM0), E8 3.10.2(3), Eq. (3.10); Ant = (eh − d0/2)t and Anv = [h − etop − (n − 1/2)d0]t. For C115 this is the actual downward path from the bottom edge to the upper bolt. Symmetric details give the same result for reversal.

[p41] For plate bending, Wel = th²/6, Mel,Rd = Wel fy/γM0 and MEd = Vz (J5 3.2.3). Reporting the explicit elastic comparison also covers cases in which the depth criterion h ≥ 2.73z makes a separate nominal bending limit unnecessary.

[p42] For two equal C-shaped attachment groups, each receives Q = Vtotal/2. The prescribed e is the perpendicular distance to the applied force line and is retained independently of the calculated weld centroid. For one group, with interruption n0 and equal throat a:

[p43] L = d − 2n0 + 2(b − n0); xbar = (b² − n0²)/L; ybar = d/2;

[p44] Ix,line = (d − 2n0)³/12 + 2(b − n0)(d/2)²;

[p45] Iy,line = 2(b³ − n0³)/3 − L xbar²; Jline = Ix,line + Iy,line.

[p46] These are direct line-integral results; multiplying by a gives the corresponding throat-area properties. With the applied vertical force to the right of the centroid, Mw = Qe, qx = Mw(y − ybar)/Jline and qy = −Q/L − Mw(x − xbar)/Jline. A reversed sign swaps equivalent critical ends without changing the maximum. For a horizontal run qparallel = qx and qtransverse = qy; for a vertical run qparallel = qy and qtransverse = qx. The directional method, E8 4.5.3.2, gives:

[p47] σeq = √[3qparallel² + 2qtransverse²]/a ≤ fu/(βwγM2) = 470/(0.9 × 1.25) = 417.78 N/mm²;

[p48] |σperp| = |qtransverse|/(√2 a) ≤ 0.9fu/γM2 = 338.4 N/mm².

[p49] Here βw = 0.9 for S355 (E8 Table 4.1). All credited runs exceed max(30, 6a) (E8 4.5.1); the supplied effective lengths are used without a second end deduction. Each straight segment's equivalent stress is the square root of a convex quadratic, so checking its endpoints covers its maximum.

[p50] C039 Fixed Category B bolted beam splice

[p51] Route material data and section model

[p52] Check the prescribed elastic division of actions; SLS slip; ULS bolt shear and bearing; flange cover plate tension, compression and block tearing; web cover plate combined actions, local stability and block tearing; and the perforated parent beam. The restraint removes the additional strut-action moment specified as absent. No section or fastener is changed.

[p53] Use BS EN 1993-1-8:2005 with its corrigenda and UK NA, BS EN 1993-1-1:2005+A1:2014 with UK NA, and SCI P398 §3 for the splice verification route. S275 plates and this beam have nominal thicknesses not exceeding 16 mm: fy = 275 MPa, fu = 410 MPa [BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1, NA.2.4]. E = 210000 MPa [BS EN 1993-1-1 §3.2.6]. Use γM0 = γM1 = 1.0, γM2 = 1.10 for member net fracture [UK NA to BS EN 1993-1-1 NA.2.15], γM2 = 1.25 for bolts and bearing, and γM3,ser = 1.10 [UK NA to BS EN 1993-1-8 Table NA.1]. In the reported block-tearing calculations only, retain 1.25 in the tensile term as a deliberate conservative lower bound relative to the UK member/plate fracture value 1.10; it is not presented as the mandatory UK plate factor.

[p54] SCI P363, Tables B-4/B-5, gives the 457 × 191 × 67 UKB properties: h = 453.4 mm, b = 189.9 mm, tw = 8.5 mm, tf = 12.7 mm, r = 10.2 mm, A = 8550 mm² and Iy = 294.0 × 10^6 mm⁴. Use the original first-generation P363 section table consistently; a later producer table with different root radii is not mixed into these calculations.

[p55] Let z = h − tf = 440.7 mm. Each rectangular flange has Af = btf = 189.9(12.7) = 2411.73 mm². Assign the root material to the web, so Aw = A − 2Af = 3726.54 mm². This reconciles the distribution exactly to the tabulated gross area rather than discarding the roots. Similarly,

[p56] If = 2[btf³/12 + Af(z/2)²] = 234.264 × 10^6 mm⁴;

[p57] Iw = Iy − If = 59.7363 × 10^6 mm⁴.

[p58] The following action division follows elastic axial and bending compatibility and equilibrium [BS EN 1993-1-8 §§2.4, 6.2.1; prescribed problem model]: Nf = NAf/A; Nw = NAw/A; Mf = MIf/Iy; Mw = MIw/Iy; flange couple force FM = Mf/z.

[p60] The web carries all VEd = 150 kN and VEd,ser = 100 kN.

[p61] Bolt layout and elastic web group actions

[p62] The flange rows lie 60, 140 and 220 mm from the butt on each side: 280 − 60 − 2(80) = 60 mm for the nearest row. Cross-joint row spacing is therefore 120 mm. Flange plate transverse edge distance is (180 − 120)/2 = 30 mm; beam flange edge distance is (189.9 − 120)/2 = 34.95 mm. The web bolt coordinates on each half are x = 70 and 155 mm, y = −120, 0, +120 mm. Its centroid is x̄ = 112.5 mm and, relative to it, x′ = ±42.5 mm. Thus Jg = Σ(x′² + y²) = 6(42.5²) + 4(120²) = 68437.5 mm² [elastic bolt-group equilibrium, BS EN 1993-1-8 §3.12].

[p63] The adverse half-joint moment about this centroid is Mg = Mw + Vx̄ = 40.637 + 150(0.1125) = 57.512 kNm at ULS and 27.024 + 100(0.1125) = 38.274 kNm at SLS. Retaining the additive sign envelopes the more heavily loaded half. Bolt components are H = Nw/6 − Mg y/Jg and Q = V/6 + Mg x′/Jg. At the critical corner,

[p64] Hmax = 65.378/6 + 57511.94(120)/68437.5 = 111.739 kN;

[p65] Qmax = 150/6 + 57511.94(42.5)/68437.5 = 60.715 kN;

[p66] Rmax = √(111.739² + 60.715²) = 127.169 kN.

[p67] The corresponding service values are Hmax,ser = 74.374 kN, Qmax,ser = 40.435 kN and Rmax,ser = 84.655 kN. The six ULS resultants are 112.252, 127.169, 15.282, 61.685, 90.583 and 108.521 kN, with ΣRi = 515.492 kN; this sum is used below as a deliberately conservative group-tearing demand envelope. The flange bolts carry 403.925/6 = 67.321 kN at ULS and 268.680/6 = 44.780 kN at SLS.

[p68] Minimum detailing distances are e ≥ 1.2d0 = 26.4 mm, p1 ≥ 2.2d0 = 48.4 mm and p2 ≥ 2.4d0 = 52.8 mm [BS EN 1993-1-8 Table 3.3]. The supplied minimum e = 30 mm, longitudinal pitch 80 mm and transverse spacing 85 mm all comply. In compression, the governing bolt spacing bound 14t for the 12 mm flange plate is 168 mm; both 80 mm pitch and the 120 mm cross-joint spacing comply [Table 3.3]. The web cover free edges are 50 mm away; these are not treated as beam-web free edges. The parent web is unnotched and continues into both flanges.

[p69] SLS slip and ULS bolt resistance

[p70] For M20 class 8.8, As = 245 mm² [SCI P363 bolt tables; BS EN ISO 898-1 tensile stress areas], fub = 800 MPa and αv = 0.6 [BS EN 1993-1-8 Tables 3.1, 3.4]. Normal round holes give ks = 1.0 [Table 3.6]. With μ = 0.5 and no applied bolt tension,

[p71] Fp,C = 0.7fubAs = 0.7(800)(245) = 137.20 kN;

[p72] Fs,Rd,ser = ks n μ Fp,C/γM3,ser = 1.0 n(0.5)(137.20)/1.10 = 62.364n kN [§3.9.1, Eqs. (3.6), (3.7); Table 3.7, Class A].

[p73] Flange, n = 1: 44.780 < 62.364 kN, utilization 0.718. Web, n = 2: 84.655 < 124.727 kN, utilization 0.679. Both pass the stated Category B non-slip requirement. Category B also requires ULS shear and bearing, rather than ULS non-slip verification [§3.4.1 and Table 3.2].

[p74] Fv,Rd = αv fubAs/γM2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane [Table 3.4]. Flange: 67.321 < 94.080 kN, utilization 0.716. Web: 127.169 < 2(94.080) = 188.160 kN, utilization 0.676. The longitudinal distances between end bolts, 160 mm and 85 mm, are less than 15d = 300 mm, so no long-joint reduction is required [§3.8].

[p75] Bearing uses Fb,Rd = k1αb fu d t/γM2, αb = min[e1/(3d0), p1/(3d0) − 1/4, fub/fu, 1] and k1 = min[2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5] at governing end/edge bolts [Table 3.4].

[p77] For the flange cover, αb = min(60/66, 80/66 − 0.25, 800/410, 1) = 0.9091 and k1 = min(2.8 × 30/22 − 1.7, 1.4 × 120/22 − 1.7, 2.5) = 2.1182.

[p78] For parent-web horizontal bearing, e1 = 70 mm and p1 = 85 mm give αb = 1. For vertical bearing there is no cut free edge at y = ±170 mm; the adjacent pitches and unnotched web-to-flange continuity do not impose the cover plate's 50 mm edge distance. Even conservatively taking the distance to the inside flange surface, 428/2 − 120 = 94 mm, leaves αb = 1 and k1 = 2.5. The adopted oblique-bearing route uses the complete bolt resultant with the smallest bearing resistance obtained from the available end, edge and pitch dimensions, as permitted by SCI P398 §3, Step 2, printed p.55. The alternative directional-component route has its own linear interaction; the resultant route adopted here is used consistently and those two methods are not mixed.

[p79] Flange plates and flange material

[p80] Gross yielding: Npl,Rd = A fy/γM0 = 180(12)(275) = 594.000 kN [BS EN 1993-1-1 §6.2.3, Eq. (6.6)]. Net rupture: Nu,Rd = 0.9Anet fu/γM2 = 0.9[(180 − 2×22)12](410)/1.10 = 547.462 kN [§6.2.3, Eq. (6.7); UK member γM2]. Both exceed tension 319.302 kN.

[p81] For the prescribed flange compression buckling model, Lcr = 0.6(120) = 72 mm; i = t/√12 = 3.464 mm; λ̄ = (72/3.464)√(275/210000)/π = 0.2394. Use curve c, α = 0.49, for the flat plate [BS EN 1993-1-1 §6.3.1, Tables 6.1, 6.2, other sections]. Φ = 0.5[1 + 0.49(0.2394 − 0.2) + 0.2394²] = 0.5383 and χ = 1/[Φ + √(Φ² − λ̄²)] = 0.97995. Therefore Nb,Rd = χAfy/γM1 = 0.97995(2160)(275) = 582.089 kN > 403.925 kN: pass. Local outstands 30/12 = 2.50 and the internal strip 120/12 = 10.0 are below the Class 3 limits 14ε = 12.94 and 42ε = 38.83 respectively, ε = √(235/275) = 0.9244 [Table 5.2].

[p82] For the concentric two-column flange block, Anv = 2[60 + 2(80) − 2.5(22)]12 = 3960 mm² and Ant = (120 − 22)12 = 1176 mm². Veff,1,Rd = fuAnt/γM2 + fyAnv/(√3γM0) = 410(1176)/1.25 + 275(3960)/√3 = 1014.462 kN > 403.925 kN [BS EN 1993-1-8 §3.10.2, Eq. (3.9)]. The analogous parent-flange block has Anv = 4191 mm², Ant = 1244.6 mm² and resistance 1073.639 kN; pass. Parent flange net tensile resistance = 0.9(189.9 − 44)(12.7)(410)/1.10 = 621.6 kN > 319.302 kN [BS EN 1993-1-1 Eq. (6.7)].

[p83] Web plates local stability and parent beam

[p84] For both web plates together: Ap = 2(340)(10) = 6800 mm² and Ip = 2(10)(340³)/12 = 65.5067 × 10^6 mm⁴. At the butt, σmax = Nw/Ap + Mw(170)/Ip = 65.378×10³/6800 + 40.637×10^6(170)/(65.5067×10^6) = 115.074 MPa; τ = 150000/6800 = 22.059 MPa. Elastic combined stress √(σ² + 3τ²) = 121.251 MPa < 275 MPa [BS EN 1993-1-1 §6.2.1(5), Eq. (6.1)]: pass.

[p85] SCI P398 §3, Step 5, printed p.58 gives the gross shear resistance of both web covers as Vg,Rd = 2fyht/(1.27√3γM0) = 2(275)(340)(10)/(1.27√3) = 850.114 kN. The net shear resistance is Vnet,Rd = 2(h − 3d0)t fu/(√3γM2) = 2(340 − 66)(10)(410)/(√3×1.10) = 1179.264 kN. Both exceed 150 kN. Since 150 < 0.5min(850.114,1179.264) = 425.057 kN, no high-shear reduction of bending resistance is required [BS EN 1993-1-1 §6.2.8; SCI P398 Step 5].

[p86] A conservative perforated-section envelope uses the full web actions, all three holes in each cover, and the largest moment Mw + V(0.155) = 63.887 kNm, without deducting any intervening bolt transfer. An = 2(340 − 3×22)10 = 5480 mm²; In = Ip − 2(10)[3(22³/12) + 2(22)(120²)] = 52.7814 × 10^6 mm⁴. Hence σmax,n = 65.378×10³/5480 + 63.887×10^6(170)/(52.7814×10^6) = 217.699 MPa; τn = 150000/5480 = 27.372 MPa; σeq,n = 222.802 MPa < 275 MPa: pass [same elastic criterion]. The tensile net normal-stress limit 0.9fu/γM2 = 335.455 MPa is also greater than 217.699 MPa [§6.2.3].

[p87] The web plate outstand ratio 50/10 = 5 and internal ratio 240/10 = 24 comply with the Class 3 limits 14ε = 12.94 and 42ε = 38.83 [BS EN 1993-1-1 Table 5.2]. Its depth/thickness 340/10 = 34 is below 72ε/η = 66.56 with UK η = 1.0; shear buckling is not governing [BS EN 1993-1-5 §5.1(2); UK NA]. Between the nearest cross-joint web bolt lines, p1 = 140 mm. Taking Lcr = 0.6p1 = 84 mm for the restrained splice strip gives λ̄ = (84/(10/√12))√(275/210000)/π = 0.3352, χc ≈ 0.931 and χfy ≈ 256 MPa, exceeding the conservative 217.699 MPa compressive stress [BS EN 1993-1-8 Table 3.3, Note 2; BS EN 1993-1-1 §6.3.1].

[p88] Use the eccentric block-tearing equation Veff,2,Rd = 0.5fuAnt/γM2 + fyAnv/(√3γM0) [BS EN 1993-1-8 §3.10.2, Eq. (3.10)]. For both web covers, a horizontal full-group block has Anv = 2[50 + 85 − 1.5(22)](20) = 4080 mm² and Ant = (240 − 2×22)(20) = 3920 mm²: resistance = 1290.667 kN. A vertical block has Anv = 2[50 + 2(120) − 2.5(22)](20) = 9400 mm² and Ant = (85 − 22)(20) = 1260 mm²: resistance = 1699.090 kN. The parent-web horizontal block has Anv = 2[70 + 85 − 1.5(22)]8.5 = 2074 mm² and Ant = (240 − 2×22)8.5 = 1666 mm²: resistance = 602.516 kN. Each exceeds the deliberately conservative ΣRi = 515.492 kN envelope; pass. Local single-bolt edge tearing is included in the bearing checks above.

[p89] As an additional conservative parent-beam check, place both flange holes and all three web holes in one section even though the actual longitudinal coordinates differ, and use M = 200 + 150(0.220) = 233 kNm. An = 8550 − 4(22)(12.7) − 3(22)(8.5) = 6871.4 mm². In = 294×10^6 − 4(22)[12.7³/12 + 12.7(220.35²)] − 8.5[3(22³/12) + 2(22)(120²)] = 234.313×10^6 mm⁴. σmax = 150000/6871.4 + 233×10^6(226.7)/(234.313×10^6) = 247.260 MPa. The conservative normal stress is below fy = 275 MPa. Parent-beam gross shear area Av = 8550 − 2(189.9)(12.7) + (8.5 + 2×10.2)(12.7) = 4093.57 mm² gives Vpl,Rd = 4093.57(275)/√3 = 649.942 kN. Thus 150 < 0.5Vpl,Rd = 324.971 kN and no high-shear bending reduction is needed [BS EN 1993-1-1 §§6.2.6, 6.2.8]. The perforated clear-web net shear resistance is also (428 − 66)(8.5)(410)/(√3×1.10) = 662.153 kN > 150 kN [SCI P398 Step 5]. These local section checks pass; member lateral stability is outside the splice assessment.

[p90] Conclusion: the fixed splice passes the stated Category B SLS requirement and the developed ULS bolt, bearing, flange plate, web plate and perforated-parent checks. The highest direct bolt/slip utilization is 0.718. The conservative coincident-hole parent-section normal-stress envelope gives 247.260/275 = 0.899; it also passes.

[p91] C041 Welded beam to column local components and fixed stiffeners

[p92] Route forces and properties

[p93] Check the unstiffened supporting column flange, transverse web tension and compression including panel-shear interaction, web panel shear, and the fixed tension and compression stiffener plates. These are local component checks. Beam member resistance, the complete beam-to-column weld design, and unspecified stiffener welds are not claimed verified.

[p94] Use the same first-generation British Eurocodes, UK factors and S275 strengths as C039: E = 210000 MPa, fy = 275 MPa, fu = 410 MPa, γM0 = γM1 = 1.0 [BS EN 1993-1-1 §3.2.6; UK NA NA.2.4, NA.2.15; BS EN 10025-2 Table 7]. SCI P363 Tables B-4/B-5 give beam h = 306.6, b = 165.7, tw = 6.7, tf = 11.8 mm; column h = 528.3, b = 208.8, tw = 9.6, tf = 13.2, r = 12.7 mm and A = 10500 mm².

[p95] Adopt the conventional conservative local flange-force model: z = hb − tfb = 306.6 − 11.8 = 294.8 mm; Ft,Ed = Fc,Ed = MEd/z = 170×10³/294.8 = 576.662 kN [BS EN 1993-1-8 §§6.2.1, 6.2.7.1; equilibrium]. The full vertical shear 57 kN is a separate beam-web attachment action [§6.2.2(1)]. No column shear or longitudinal compression was supplied for an offsetting reduction. Use the single-sided transformation β = 1 [Table 5.4].

[p96] The column shear area is Avc = A − 2btf + (tw + 2r)tf = 10500 − 2(208.8)(13.2) + (9.6 + 25.4)(13.2) = 5449.68 mm² [BS EN 1993-1-1 §6.2.6(3)(a)].

[p97] Unstiffened components

[p98] For the supporting column flange, k = min[(tfc/tfb)(fy,fc/fy,fb),1] = min[(13.2/11.8)(275/275),1] = 1.0 and beff = twc + 2rc + 7ktfc = 9.6 + 25.4 + 7(13.2) = 127.4 mm [BS EN 1993-1-8 §4.10, Eqs. (4.6a)–(4.6c)]. The required ductility condition is beff ≥ (fy,fb/fu,fb)bb = (275/410)(165.7) = 111.140 mm; 127.4 ≥ 111.140 mm, so it is met [Eq. (4.7)]. Column flange bending resistance is Ffc,Rd = beff tfb fy,fb/γM0 = 127.4(11.8)(275)/1.0 = 413.413 kN < 576.662 kN: unstiffened flange fails [§6.2.6.4.3, Eq. (6.20)].

[p99] The prescribed 10 mm beam-flange fillet leg gives ab = 10/√2 = 7.071 mm effective throat for load dispersion. The effective column-web width is beff,t,wc = tfb + 2√2ab + 5(tfc + rc) = 11.8 + 20 + 5(13.2 + 12.7) = 161.3 mm for transverse tension, and the same width applies to compression [§§6.2.6.3(2), 6.2.6.2(1), Eqs. (6.16), (6.10)].

[p100] With β = 1, ω = ω1 = [1 + 1.3(beff twc/Avc)²]^−1/2 = [1 + 1.3(161.3×9.6/5449.68)²]^−1/2 = 0.951321 [Table 6.3]. Then Ft,wc,Rd = ωbeff twc fy,wc/γM0 = 0.951321(161.3)(9.6)(275) = 405.103 kN < 576.662 kN: unstiffened web tension fails [Eq. (6.15)].

[p101] For compression, dwc = hc − 2(tfc + rc) = 528.3 − 2(13.2 + 12.7) = 476.5 mm. λ̄p = 0.932√[beff dwc fy,wc/(E twc²)] = 0.932√[161.3×476.5×275/(210000×9.6²)] = 0.973980. Since λ̄p > 0.72, ρ = (λ̄p − 0.2)/λ̄p² = 0.815886 [§6.2.6.2, Eqs. (6.13a)–(6.13c)]. The supplied absence of separately applied column longitudinal stress gives kwc = 1.0 [§6.2.6.2(2), Eq. (6.14)]. Thus Fc,wc,Rd = min[ωkwc beff twc fy/γM0, ωkwcρbeff twc fy/γM1] = min(405.103,330.518) = 330.518 kN < 576.662 kN: unstiffened web compression fails [Eq. (6.9)].

[p102] Web-panel applicability: dwc/twc = 476.5/9.6 = 49.635 < 69ε = 69√(235/275) = 63.785 [§6.2.6.1(1)]. Vwp,Rd = 0.9fy,wcAvc/(√3γM0) = 0.9(275)(5449.68)/√3 = 778.728 kN. The single-sided local flange force gives Vwp,Ed = βFt,Ed = 576.662 kN; 576.662 < 778.728 kN: panel shear passes, utilization 0.740 [§5.3, Table 5.4; Eq. (6.7)]. No stiffener enhancement of panel shear is needed or credited.

[p103] Fixed partial depth tension stiffeners

[p104] The two 90 × 15 mm stiffeners are symmetric about the web. Check their whole-force capacity, conservatively assigning no resistance to the original column web. The gross width recommendation bsg ≥ 0.75(bc − twc)/2 = 0.75(208.8 − 9.6)/2 = 74.7 mm is met by 90 mm [SCI P398 §2.5, Step 6A, p.29]. Each 15 mm chamfer leaves bsn = 90 − 15 = 75 mm. Pair net area Asn = 2(75)(15) = 2250 mm² and Nt,Rd = Asn fy/γM0 = 2250(275) = 618.750 kN > 576.662 kN, utilization 0.932 [SCI P398 Step 6A; BS EN 1993-1-1 §6.2.3].

[p105] For length Ls = 225 mm, stiffener shear resistance Vst,Rd = 2(0.9Ls ts)fy/(√3γM0) = 2(0.9)(225)(15)(275)/√3 = 964.536 kN > 576.662 kN [SCI P398 Step 6A p.30; BS EN 1993-1-1 §6.2.6]. Also Ls = 225 > 1.9bsn = 142.5 mm, so the short-stiffener rotation provision is not triggered [SCI P398 Step 6A, pp.30–31].

[p106] Conservatively using a 0.9 rectangular shear-area factor for the two local column-web shear planes, Vweb,local,Rd = 2(0.9Ls twc)fy/(√3γM0) = 2(0.9)(225)(9.6)(275)/√3 = 617.303 kN > 576.662 kN, utilization 0.934 [SCI P398 Step 6A, p.30; BS EN 1993-1-1 §6.2.6]. The direct SCI web-plane limit without 0.9 is higher. Hence the fixed 225 mm length is adequate. SCI P398 Step 6A explicitly does not require the end-of-partial-stiffener transverse web tension check for this single-sided configuration.

[p107] Fixed full depth compression stiffeners

[p108] Use the required clear-flange buckling length Lcr = hc − 2tfc = 501.9 mm. The 80 mm gross outstand satisfies bsg/ts = 80/10 = 8.0 < 14ε = 12.942, ε = 0.924416 [SCI P398 Step 6B, p.32; BS EN 1993-1-1 Table 5.2].

[p109] At the column flange, deduct each 15 mm chamfer and use the effective web width from load dispersion. Acontact = 2(80 − 15)(10) + 161.3(9.6) = 2848.48 mm². Nc,Rd = Acontact fy/γM0 = 2848.48(275) = 783.332 kN > 576.662 kN, utilization 0.736 [SCI P398 Step 6B, cross-sectional resistance].

[p110] For buckling, the cruciform effective area is As,eff = [30εtwc + ts]twc + 2bsgts = [30(0.924416)(9.6) + 10](9.6) + 2(80)(10) = 4251.826 mm². Is = (2bsg + twc)³ts/12 = (169.6³)(10)/12 = 4.06533×10^6 mm⁴ and is = √(Is/As,eff) = 30.9215 mm [SCI P398 Step 6B]. λ1 = π√(E/fy) = 86.814; λ̄ = Lcr/(isλ1) = 501.9/(30.9215×86.814) = 0.18697 < 0.2. Therefore χ = 1.0 and Nb,Rd = As,eff fy/γM1 = 4251.826(275) = 1169.252 kN > 576.662 kN [BS EN 1993-1-1 §6.3.1.2(4); SCI P398 Step 6B]. The contact section, rather than flexural buckling, governs this stiffener pair.

[p111] Conclusion: the unstiffened column flange and transverse web tension/compression components are inadequate, while panel shear is adequate. The prescribed tension and compression stiffener plates pass the developed plate checks. The tension-stiffener local web shear check is closest, 576.662/617.303 = 0.934. Their connection weld dimensions and bearing-fit specification are not supplied: the stiffener plates can be accepted as components, but complete stiffener attachment resistance is unresolved. Each tension stiffener attachment must transfer at least 576.662/2 = 288.331 kN; the compression pair must transfer 576.662 kN, by a verified bearing fit or designed welds [SCI P398 Steps 6A, 6B]. The 10 mm beam-flange weld input is used only for the requested effective-width calculations.

[p112] C110 Tension rod weld alternatives

[p113] Basis and calculation sequence

[p114] Use SS EN 1993-1-1, 6.2.3, for the unperforated rod and SS EN 1993-1-8, 4.3.6, 4.5 and 4.9, for the assigned weld throats and elastic force distribution. Check the rod at the applied 200 kN and each weld arrangement at the explicitly amplified 400 kN. The amplification is a task requirement, not an additional Eurocode load factor. The specified rod yield strength 275 N/mm² overrides a thickness-dependent alternative. For matching S275 welds use fu = 410 N/mm² (EN 10025-2:2004, Table 7), βw = 0.85 (SS EN 1993-1-8, Table 4.1) and γM2 = 1.25 (Singapore NA to Part 1-8, 2.2(2), Table NA.1).

[p115] The directional weld limits are sqrt[σ⊥² + 3(τ⊥² + τ∥²)] ≤ fu/(βw γM2) = 410/(0.85 × 1.25) = 385.88 N/mm² and σ⊥ ≤ 0.9fu/γM2 = 295.20 N/mm² (SS EN 1993-1-8, 4.5.3.2(6), Eq. 4.1). The longitudinal shear limit is fw,d = fu/(sqrt(3) βw γM2) = 222.79 N/mm² (4.5.3.3, Eq. 4.4).

[p116] Rod gross section

[p117] Ag = πd²/4 = π × 50²/4 = 1963.50 mm². Npl,Rd = Ag fy/γM0 = 1963.50 × 275/1.0 = 539.96 kN > 200 kN; utilization 0.370. Gross yielding passes (SS EN 1993-1-1, 6.2.3(2), Eq. 6.6; Singapore NA to 6.1(1), γM0 = 1.0). The slot reduces the Option 2 end section, but a slot depth/termination geometry is not supplied; the requested rod check is explicitly the gross section, so a net slotted-end resistance is not asserted.

[p118] Option 1 Eccentric flare groove welds

[p119] R = 50/2 = 25 mm. Credit exactly a = 3R/8 = 9.375 mm and L = 150 mm for each of two runs, as assigned. The 3R/4 annotation is not substituted for this throat. SS EN 1993-1-8, 4.3.6 and Fig. 4.2, address flare grooves; the credited minimum and GMAW procedure qualification boundary are fixed inputs here.

[p120] Aw = 2aL = 2 × 9.375 × 150 = 2812.5 mm². With e = R = 25 mm, Mw,Ed = 400 × 0.025 = 10.000 kN m. Elastic line-group analysis gives Iw = 2aL³/12 = 5.27344 × 10⁶ mm⁴ and maximum transverse stress q⊥ = Mw,Ed(L/2)/Iw = 10 × 10⁶ × 75/(5.27344 × 10⁶) = 142.22 N/mm². Direct longitudinal shear τ∥ = Fw,Ed/Aw = 400000/2812.5 = 142.22 N/mm² (4.9(1); eccentricity retained under 4.12).

[p121] Resolve the transverse resultant at the assigned 45° to the throat: σ⊥ = q⊥ sin45° = 100.57 N/mm² and τ⊥ = q⊥ cos45° = 100.57 N/mm². Thus σeq = sqrt[100.57² + 3(100.57² + 142.22²)] = 318.02 N/mm² < 385.88 N/mm²; σ⊥ = 100.57 < 295.20 N/mm². Both Eq. 4.1 conditions pass. Governing utilization is 0.824; proportional amplified-force resistance is 400/0.824 = 485.36 kN.

[p122] Option 2 Four symmetric fillet welds

[p123] Symmetry removes the assigned global eccentricity. Aw = 4aL = 4 × 5 × 100 = 2000 mm². The rod force acts along the four longitudinal weld runs, so τ∥ = 400000/2000 = 200.00 N/mm², with σ⊥ = τ⊥ = 0. Therefore σeq = sqrt(3) × 200 = 346.41 N/mm² < 385.88 N/mm², or equivalently Fw,Rd = 4 × 5 × 100 × 222.79 = 445.58 kN > 400 kN (4.5.3.2, Eq. 4.1). Utilization 0.898; passes.

[p124] For the fillet runs, a = 5 ≥ 3 mm and L = 100 ≥ max(30, 6a) = 30 mm (4.5.1(2), 4.5.2(2)). The flare runs also exceed max(30, 6a) = 56.25 mm. All run lengths are already effective lengths; no further end deduction is applied (4.5.1(1)). L/a is below 150 in both options, so the long lap-joint reduction in 4.11(3) is inactive.

[p125] Conclusion

[p126] The rod gross section and both specified weld arrangements satisfy their assigned checks. Option 1 passes with eccentricity included; Option 2 has the higher weld utilization. Plate resistance, the local slotted rod end and welding procedure qualification are not established by these checks.

[p127] C111 Turnbuckle connecting plate bolt and support welds

[p128] Basis and calculation sequence

[p129] Check connecting plate gross and net tension, single-bolt detailing, bolt shear and plate bearing, then resolve the upper and lower oblique fillet welds and allocate the 80 kN in proportion to their transverse resistances. Use SS EN 1993-1-1, 6.2.3, and SS EN 1993-1-8, Tables 3.3 and 3.4 and 4.5.3.2. Take S275 fy = 275 and fu = 410 N/mm² at 15 mm thickness (EN 10025-2:2004, Table 7); γM0 = 1.0 and member-rupture γM2 = 1.10 (Singapore NA to Part 1-1, 6.1(1)); connection γM2 = 1.25 (Singapore NA to Part 1-8, 2.2(2), Table NA.1). These differently defined γM2 values are kept distinct.

[p130] Connecting plate and bolt

[p131] Ag = bt = 120 × 15 = 1800 mm². Npl,Rd = Ag fy/γM0 = 1800 × 275/1.0 = 495.00 kN > 80 kN (Part 1-1, 6.2.3, Eq. 6.6). Anet = (b − d0)t = (120 − 26) × 15 = 1410 mm². Nu,Rd = 0.9Anet fu/γM2 = 0.9 × 1410 × 410/1.10 = 472.99 kN > 80 kN (Eq. 6.7). Plate gross and net tension pass.

[p132] The central hole gives e2 = 120/2 = 60 mm and e1 = 60 mm. Both exceed 1.2d0 = 1.2 × 26 = 31.2 mm (Part 1-8, Table 3.3). No bolt pitch exists for a single bolt. The M24 coarse-thread tensile stress area is As = 353 mm² (ISO 898-1:2013, Table 4); class 8.8 has fub = 800 N/mm² (Part 1-8, Table 3.1). For one threaded shear plane, Fv,Rd = 0.6fub As/γM2 = 0.6 × 800 × 353/1.25 = 135.55 kN > 80 kN; utilization 0.590, passes (Table 3.4).

[p133] For bearing, αb = min[e1/(3d0), fub/fu, 1] = min[60/(3 × 26), 800/410, 1] = 0.7692. k1 = min[2.8e2/d0 − 1.7, 2.5] = min[2.8 × 60/26 − 1.7, 2.5] = 2.5. Fb,Rd = k1 αb fu dt/γM2 = 2.5 × 0.7692 × 410 × 24 × 15/1.25 = 227.08 kN (Table 3.4). If the single-shear attachment is a single-lap joint, the additional one-row cap is Fb,Rd ≤ 1.5fu dt/γM2 = 1.5 × 410 × 24 × 15/1.25 = 177.12 kN, still > 80 kN (3.6.1(10), Eq. 3.2). Bearing passes even with this cap. Hardened washers are required by 3.6.1(11); their presence is a detailing requirement, not a supplied fact.

[p134] As a supplementary lower-bound end tear-out screen, use two shear paths from the single hole to the loaded end: Anv = 2(e1 − d0/2)t = 2(60 − 13) × 15 = 1410 mm² and conservatively credit Ant = 0. Veff,Rd ≥ fy Anv/(sqrt(3) γM0) = 275 × 1410/(sqrt(3) × 1.0) = 223.87 kN > 80 kN (3.10.2, Eqs. 3.9–3.10). Thus the omitted positive tension ligament cannot make this screen govern.

[p135] Oblique support attachment welds

[p136] Both fusion-face angles, 60° and 120°, are within the permitted fillet-weld range (Part 1-8, 4.3.2.1(1)). For equal legs s and fusion angle φ, the inscribed-triangle throat is a = s cos(φ/2), from 4.5.2(1) and elementary geometry. Thus aupper = 10 cos30° = 8.660 mm and alower = 10 cos60° = 5.000 mm. Do not use 7.0 mm for both welds.

[p137] For transverse resultant stress q at angle θ to the throat plane, σ⊥ = q sinθ, τ⊥ = q cosθ and τ∥ = 0. Eq. 4.1 gives qRd = min{[fu/(βw γM2)]/sqrt(sin²θ + 3cos²θ), [0.9fu/γM2]/sinθ}. Here βw = 0.85, fu/(βw γM2) = 385.88 and 0.9fu/γM2 = 295.20 N/mm² (Table 4.1 and 4.5.3.2).

[p138] Upper: θ = 30°, qRd = min[385.88/sqrt(2.5), 295.20/0.5] = 244.05 N/mm². Fupper,Rd = qRd aL = 244.05 × 8.660 × 120 = 253.63 kN.

[p139] Lower: θ = 60°, qRd = min[385.88/sqrt(1.5), 295.20/0.8660] = 315.07 N/mm². Flower,Rd = 315.07 × 5.000 × 120 = 189.04 kN. Combined transverse resistance is 442.67 kN > 80 kN.

[p140] Under the prescribed resistance-proportional sharing, Fupper,Ed = 80 × 253.63/442.67 = 45.84 kN and Flower,Ed = 34.16 kN. Upper stresses are q = 44.11, σ⊥ = 22.05 and τ⊥ = 38.20 N/mm²; lower stresses are q = 56.94, σ⊥ = 49.31 and τ⊥ = 28.47 N/mm². Each has σeq = 69.74 < 385.88 N/mm²; both normal-stress limits also pass. Utilization is 80/442.67 = 0.181.

[p141] Both throats exceed 3 mm, both effective lengths 120 mm exceed max(30, 6a) = 51.96 mm or 30 mm, and 120/a < 150, satisfying 4.5.1, 4.5.2 and the relevant 4.11 length threshold.

[p142] Conclusion

[p143] The defined connecting plate, one effective bolt shear plane, connecting-plate bearing and both support attachment weld segments pass at 80 kN. The proprietary turnbuckle, threaded rod, any unspecified mating lug bearing geometry and overall supporting member are outside the established resistance. The labelled 400 mm and 150 mm dimensions are not substituted for an unprovided weld eccentricity.

[p144] C112 Local stiffener effect on an extended fin plate

[p145] Basis and calculation sequence

[p146] Check the compressed outstands, derive the exact non-overlapping L-section properties, evaluate elastic first yield at the prescribed 50 mm arm, then check the specified welds. Ideal plastic resistance is supplementary. Use SS EN 1993-1-1, 5.5 and Table 5.2, for classification, and 6.2.1 and 6.2.5 for elastic section resistance; use SS EN 1993-1-8, 4.5 and 4.9, for welds. S275 plates at 10/12 mm have fy = 275 and fu = 410 N/mm² (EN 10025-2:2004, Table 7); γM0 = 1.0 and connection γM2 = 1.25 under the respective Singapore NAs.

[p147] Plate classification

[p148] ε = sqrt(235/fy) = sqrt(235/275) = 0.9244. For a uniformly compressed outstand, Class 1/2/3 limits are 9ε = 8.3197, 10ε = 9.2442 and 14ε = 12.9419 (Part 1-1, Table 5.2, sheet 2). The clear fin outstand has c/t = 72.4/10 = 7.24 < 8.3197, Class 1. The added stiffener has c/t = 100/12 = 8.3333, just above the Class 1 limit and below the Class 2 limit: Class 2. The nominal assembled L is therefore no better than Class 2 for these compressed outstands. This does not replace the explicitly required elastic first-yield criterion.

[p149] Geometry and elastic nominal moment

[p150] Take x horizontal from the outside face of the fin and y vertical from the bottom of the fin leg. The fin rectangle is 10 × (72.4 + 12) = 10 × 84.4 mm, with centroid (5, 42.2) mm. The stiffener projects 100 mm from the adjoining fin face, so its rectangle occupies x = 10 to 110 mm and y = 72.4 to 84.4 mm; its centroid is (60, 78.4) mm. The rectangles meet at their faces without overlap. This keeps both the 100 mm projection and 72.4 mm clear leg.

[p151] Using A = ΣAi and centroid and parallel-axis identities, A = 844 + 1200 = 2044 mm², x̄ = (844 × 5 + 1200 × 60)/2044 = 37.2896 mm, and ȳ = (844 × 42.2 + 1200 × 78.4)/2044 = 63.4524 mm. Ix = Σ[bi hi³/12 + Ai(yi − ȳ)²] = 1.164731 × 10⁶ mm⁴; Iy = Σ[hi bi³/12 + Ai(xi − x̄)²] = 2.505918 × 10⁶ mm⁴; Ixy = Σ[Ai(xi − x̄)(yi − ȳ)] = 0.986539 × 10⁶ mm⁴. These are derived geometric properties, not tabulated section values.

[p152] Before stiffening, the stated nominal moment is 100 × 0.1374 = 13.74 kN m. For the fixed revised model, Mx,Ed = Ve = 100 × 0.050 = 5.000 kN m. No lateral-curvature restraint or balancing My is specified. Accordingly use elastic unsymmetric bending of the L for pure Mx, rather than assuming x is a principal axis (elastic stress analysis under 6.2.1):

[p153] σ(x,y) = Mx [Iy(y − ȳ) − Ixy(x − x̄)]/(Ix Iy − Ixy²).

[p154] At the six polygon vertices (0,0), (10,0), (10,72.4), (110,72.4), (110,84.4), (0,84.4), the stress coefficients σ/Mx are respectively −62.823, −67.894, +25.364, −25.346, −9.889 and +45.892 × 10⁻⁶ mm⁻³. Thus Wel,pure Mx = 1/(67.894 × 10⁻⁶) = 14728.94 mm³. Mel,Rd = fy Wel/γM0 = 275 × 14728.94/1.0 = 4.050 kN m < 5.000 kN m. Equivalently σmax = 5 × 10⁶/14728.94 = 339.47 N/mm² > 275 N/mm². The required first-yield criterion fails, utilization 1.234 (6.2.1(5) and elastic resistance principle in 6.2.5(2)). This moment-only failure is sufficient; adding shear cannot restore first-yield compliance.

[p155] If an additional restraint enforcing plane bending were established, the alternative constrained value would be Wel,x = Ix/max(ȳ, 84.4 − ȳ) = 18355.97 mm³ and Mel,Rd = 5.048 kN m. That is conditional on a restraint absent from the given model and is not adopted as an unconditional pass.

[p156] Supplementary ideal plastic resistance

[p157] For pure Mx with zero axial force and zero My, a horizontal plastic neutral axis would introduce an unwanted My in this unsymmetric section. Instead solve ΣA+ = ΣA− and Σ(Ax)+ = Σ(Ax)− by clipping the two rectangles about a straight neutral axis. The resulting axis is y = 0.209788x + 62.142830 mm; each sign has area 1022 mm² and equal first moment about y. Direct integration gives Wpl,pure Mx = ∫A |y − yPNA(x)| dA = 29969.04 mm³ and Mpl,ideal = fy Wpl/γM0 = 275 × 29969.04/1.0 = 8.241 kN m. This is a supplementary ideal plastic section result under the plastic-resistance principle in 6.2.5; it is not substituted for first yield or treated as a member buckling resistance.

[p158] Specified welds

[p159] For matching S275 use βw = 0.85 and γM2 = 1.25, so fw,d = 410/(sqrt(3) × 0.85 × 1.25) = 222.79 N/mm² (Part 1-8, Table 4.1, 4.5.3.3, Eq. 4.4). Use the orientation-independent simplified method as a conservative route.

[p160] Stiffener to fin plate: credit one 290 mm effective run, a = 5.6 mm. Aw = 290 × 5.6 = 1624 mm²; qEd = 100000/1624 = 61.58 N/mm² < 222.79; Fw,Rd = 1624 × 222.79 = 361.82 kN > 100 kN. Passes.

[p161] Primary attachment: the assigned nominal arm is the 100 mm stiffener projection, so Mw,Ed = 100 × 0.100 = 10.00 kN m. The two equal effective 100 mm runs separated by 446 mm carry direct shear 100/2 = 50 kN each and opposite couple force H = Mw,Ed/0.446 = 22.42 kN (the prescribed force-couple equilibrium model under 4.9(1)). Resultant per run = sqrt(50² + 22.42²) = 54.80 kN. Stress = 54800/(100 × 5.6) = 97.85 N/mm² < 222.79; utilization 0.439. Passes. The inaccessible internal weld is not counted.

[p162] All a = 5.6 mm ≥ 3 mm, and the shortest 100 mm effective run exceeds max(30, 6a) = 33.6 mm (4.5.1, 4.5.2). The 290/5.6 and 100/5.6 ratios are below 150, so no long lap-joint reduction is triggered (4.11).

[p163] Conclusion

[p164] The local welds pass and the plate outstands are no worse than Class 2. The fixed revised detail does not satisfy the specified first-yield moment criterion under pure moment in an unrestrained elastic L section. A plane-bending pass requires an additional restraint assumption; the supplementary plastic resistance cannot justify the required elastic check. The bolt group and overall beam resistance remain outside scope.

[p165] C114 Hybrid beam splice developed bolted components

[p166] Route and interpretation. Establish the elastic web/flange moment shares; evaluate the eccentric web bolt group and concentric flange bolts; verify Category C slip, bearing, net tension and the local web splice sections. The upper-flange weld and complete joint resistance classification remain outside the stated numerical scope. The hybrid-sharing condition requires ULS slip resistance and final tightening after welding SS EN 1993-1-8, 3.9.3; 3.12(2), [standard text].

[p167] Use S355 fy = 355 N/mm² for the specified thicknesses up to 16 mm, fu = 470 N/mm²; γM0 = 1.00, γM2,joint = 1.25, γM3 = 1.25 and γM2,member = 1.10, as distinguished in the report's Singapore design basis. Bolt fub = 800 N/mm² and M20 tensile stress area As = 245 mm² SS EN 1993-1-8, Table 3.1 and Table 3.4; [SCI P362, material and bolt provisions].

[p168] The consistent older UK section table gives h = 533.1, b = 209.3, tw = 10.1, tf = 15.6 and r = 12.7 mm, Iy = 55 200 cm⁴ = 552.0 × 10⁶ mm⁴ BCSA/SCI, universal-beam dimension and property tables, [table source]. Different production tables have slightly different radii; they must not be mixed within this calculation.

[p169] 1. Elastic action distribution. Use the rectangular web between flange inner faces and assign the residual tabulated inertia, including root effects, to the flange system. This is the stated elastic load-sharing idealisation, using σ = My/I and equilibrium [SS EN 1993-1-1, 5.4.2 and 6.2.1].

[p170] hw = h − 2tf = 533.1 − 31.2 = 501.9 mm.

[p171] Iw = tw hw³/12 = 10.1(501.9)³/12 = 106.412 × 10⁶ mm⁴.

[p172] Mw = MEd Iw/Iy = 100(106.412/552.0) = 19.278 kN m.

[p173] Mf = 100 − 19.278 = 80.722 kN m; flange-centre separation z = h − tf = 517.5 mm.

[p174] Ff = Mf/z = 80.722 × 10³/517.5 = 155.985 kN, tension in the lower flange and compression in the upper flange. The web carries VEd = 100 kN.

[p175] 2. Web bolt actions. Relative coordinates are x = ±40 mm and y = −160, −80, 0, 80, 160 mm. Therefore Jb = Σ(x² + y²) = 144 000 mm². The marked 110 mm across-joint spacing gives a bolt-group centroid 110/2 + 80/2 = 95 mm from the splice centreline. The separately specified 50 mm beam end distance is retained for bearing. These two distances permit a 10 mm butt gap; it is not necessary to alter either input. Applying the supplied moment at the splice centre gives the conservative group moment

[p176] Mg = Mw + Ve = 19.278 + 100(0.095) = 28.778 kN m.

[p177] If the 100 kN m action were instead defined at the physical beam end, e = 50 + 40 = 90 mm and Mg = 28.278 kN m; all following verdicts are unchanged. The 95 mm datum is used consistently below. Elastic bolt action is qi,x = −Mg yi/Jb and qi,y = V/10 + Mg xi/Jb [SS EN 1993-1-8, 3.12(1)–(2)]. At the governing corner:

[p179] 3. Slip and bolt shear. The supplied one interface per bolt is used, n = 1; it is not doubled. Normal holes give ks = 1.0, Class A gives μ = 0.50, and Fp,C = 0.7fub As = 0.7(800)(245) = 137.20 kN [SS EN 1993-1-8, 3.9.1, equations (3.6a), (3.7), Tables 3.6–3.7].

[p180] Fs,Rd = ks n μ Fp,C/γM3 = 1(1)(0.5)(137.20)/1.25 = 54.88 kN/bolt.

[p181] Web: 36.690/54.88 = 0.669 < 1; flange: 19.498/54.88 = 0.355 < 1. Both satisfy ULS slip resistance. The flange force is an in-plane plate force; it is not bolt-axis tension and does not require the bolt-tension deduction in 3.9.2.

[p182] A conservative additional single threaded shear-plane check gives Fv,Rd = 0.6fub As/γM2,joint = 0.6(800)(245)/1.25 = 94.08 kN/bolt, also greater than both demands [SS EN 1993-1-8, Table 3.4]. No long-joint shear reduction is needed for the flange group: its four longitudinal rows span 3(80) = 240 mm < 15d = 300 mm [3.8].

[p183] 4. Bearing. For each loading direction use Fb,Rd = k1 αb fu d t/γM2,joint, αb = min[e1/(3d0), p1/(3d0) − 1/4, fub/fu, 1] as applicable to end or internal bolts; k1 is limited to 2.5 [SS EN 1993-1-8, Table 3.4]. Here d0 = 22 mm, d = 20 mm. The 80 mm pitches give an internal αb = 80/66 − 0.25 = 0.962; end bolts govern. Transverse 80 mm pitch gives k1 = min[1.4(80)/22 − 1.7, 2.5] = 2.5.

[p185] The actual top beam-web ligament is (501.9 − 320)/2 − 15 = 75.95 mm and its bottom ligament is 90.95 mm, so the deliberately smaller 60 mm vertical beam-web bearing distance is safe. At the worst web bolt a conservative linear directional interaction is 31.975/143.85 + 17.994/172.62 = 0.327 < 1; this is a conservative assessment combination of Table 3.4 directional resistances. Flange bearing utilisation is 19.498/222.18 = 0.088. All pass. Minimum e = 50 > 1.2d0 = 26.4 mm and p = 80 > 2.2d0 = 48.4 mm satisfy minimum spacing [SS EN 1993-1-8, Table 3.3]. The two transverse flange bolt lines follow from eight bolts in four longitudinal rows; their gauge is 209.3 − 2(50) = 109.3 mm.

[p186] 5. Perforated tension flange and cover plate. Two holes cross each flange tension section. The Category C net-plastic check is Nnet,Rd = Anet fy/γM0 [SS EN 1993-1-8, 3.4.1(1)(c); SS EN 1993-1-1, 6.2.3(4)]. Also check gross yield and net rupture, Npl,Rd = Afy/γM0 and Nu,Rd = 0.9Anet fu/γM2,member [SS EN 1993-1-1, 6.2.3(2), equations (6.6)–(6.7)].

[p188] All exceed 155.985 kN; the beam flange's Category C net-plastic resistance governs these tension checks. For completeness, using the deliberately conservative 1.25 rather than the 1.10 plate-fracture factor in the block-tearing tension term, the central two-column block path has Ant = (109.3 − 22)t = 87.3t and Anv = 2[50 + 3(80) − 3.5(22)]t = 426t. The end-to-edge alternative has the smaller Ant = (2 × 50 − 22)t = 78t. Using that conservative value at t = 15.6 gives Veff,1,Rd = 78(15.6)(470)/1.25 + 426(15.6)(355)/√3 = 1819.6 kN > 155.985 kN; the 16 mm cover is stronger [SS EN 1993-1-8, 3.10.2(2)].

[p189] 6. Web plate and perforated beam web. Gross shear follows Vpl,Rd = Av fy/(√3γM0); net shear follows Vnet,Rd = Av,net fu/(√3γM2,member), a local connection-section check SS EN 1993-1-1, 6.2.6; [SCI P358, fin-plate checks for plate/beam-web shear]. To provide an additional conservative bound, the net values below use the larger joint factor 1.25; using the Singapore member factor 1.10 gives the values in parentheses.

[p191] Both exceed VEd = 100 kN. The gross web slenderness after the one cut is 486.9/10.1 = 48.21, and the plate slenderness is 440/12 = 36.67. Both are below 72ε/η = 72√(235/355)/1.2 = 48.82, so the conservative η = 1.2 shear-buckling screening does not trigger further calculations [SS EN 1993-1-1, 6.2.6(6); SS EN 1993-1-5, 5.1(2)]. Retain the web moment: for the web plate, Inet = 12(440)³/12 − 12Σ[22yi² + 22³/12] = 68.235 × 10⁶ mm⁴ and Wnet = Inet/220 = 310 158 mm³. Hence σ = Mg/Wnet = 28.778 × 10⁶/310 158 = 92.78 N/mm²; τ = 100 000/3960 = 25.25 N/mm². The conservative elastic net-section equivalent stress is √(σ² + 3τ²) = 102.58 < 355 N/mm², pass [SS EN 1993-1-1, 6.2.1(5), equation (6.1)].

[p192] For the beam web after the upper access cut, the net centroid is 9.689 mm below the original neutral axis, Inet = 82.807 × 10⁶ mm⁴ and Wnet,min = 337 110 mm³. Using the larger group moment throughout gives σ = 85.37, τ = 26.27 and √(σ² + 3τ²) = 96.73 < 355 N/mm², pass. Hole second moments are deducted by the parallel-axis theorem; the 15 mm upper cut is not incorrectly applied at both flanges.

[p193] Using the deliberately conservative 1.25 rather than 1.10 in the block-tearing tension term, a conservative plate block path to the horizontal free edge has Anv = [60 + 4(80) − 4.5(22)]12 = 3372 mm² and Ant = [50 + 80 − 1.5(22)]12 = 1164 mm². Eccentric block tearing gives 0.5(1164)(470)/1.25 + 3372(355)/√3 = 909.95 kN > 100 kN [SS EN 1993-1-8, 3.10.2(3)]. In the beam, using the upper ligament 75.95 mm gives Anv = 2999.20 mm², Ant = 979.70 mm² and 798.90 kN > 100 kN. The combined elastic stress check above separately retains the moment-induced web stresses.

[p194] Conclusion. The developed bolted components pass the stated ULS slip, bolt, bearing, tension and local web-section checks. The controlling listed utilisation is 0.669 for web-bolt slip. This is not a complete resistance or stiffness classification of the hybrid splice; the upper-flange weld remains outside scope.

[p195] C115 Fixed double fin plate connection

[p196] Sequence and model. Establish the 150 kN load per plate/bolt assembly; check its eccentric bolts, bearing and plate sections; check the long plate and secondary web; then check the two supporting weld groups. The unnotched secondary web is also conservatively checked for the full 300 kN reaction.

[p197] Geometry. The upper plate distance is not 50: etop = 430 − 5 × 60 − 50 = 80 mm. Thus the fixed 430 mm height, six bolts, 60 mm pitch and lower 50 mm distance are mutually consistent. Each assembly has V = 300/2 = 150 kN and z = 120 mm.

[p198] Bolts. Σyi² = 2(150² + 90² + 30²) = 63,000 mm². Vz = 18.000 kNm; Fv = 150/6 = 25.000 kN; Fh,max = 150 × 120 × 150/63,000 = 42.857 kN; Fmax = √(25² + 42.857²) = 49.616 kN < 94.08 kN. Utilisation 0.527: pass (E8 Table 3.4).

[p199] Directional bearing. d0 = 22, evertical,min = 50 and eh = 50 give αv,b = min(50/66, 60/66 − 0.25, 1) = 0.65909; kv = 2.5; αh,b = 50/66 = 0.75758; kh = min(4.6636, 2.11818, 2.5) = 2.11818. Therefore, for the 12 mm plate:

[p200] Fbv,Rd = 2.5 × 0.65909 × 470 × 20 × 12/1.25 = 148.691 kN > 25.000 kN;

[p201] Fbh,Rd = 2.11818 × 0.75758 × 470 × 20 × 12/1.25 = 144.807 kN > 42.857 kN.

[p202] For the connected 11.1 mm web, multiplying by 11.1/12 gives Fbv,Rd = 137.539 and Fbh,Rd = 133.946 kN, both exceeding the same components: pass. Even the resultant 49.616 is below the smaller directional capacity. The single-row lap bearing cap, if applicable under E8 3.6.1(10), is 1.5fu d t/γM2 = 125.208 kN for the web, still above 49.616 kN.

[p203] Plate sections. Ag = 430 × 12 = 5,160 mm²; An = (430 − 6 × 22)12 = 3,576 mm²; Ant = (50 − 11)12 = 468 mm²; Anv = [430 − 80 − 5.5 × 22]12 = 2,748 mm². The common equations give:

[p204] VRd,g = 5,160 × 355/(1.27√3) = 832.748 kN;

[p205] VRd,n = 3,576 × 470/(1.25√3) = 776.291 kN;

[p206] VRd,b = 0.5 × 470 × 468/1.25 + 355 × 2,748/√3 = 651.212 kN.

[p207] All exceed 150 kN: pass. Wel = 12 × 430²/6 = 369,800 mm³; Mel,Rd = 369,800 × 355 = 131.279 kNm > 18.000 kNm: pass.

[p208] Long plate. z = 120 > t/0.15 = 80, so a stability check is required. J5 3.2.4 gives λLT = 2.8√[hp zp/(1.5tp²)] = 2.8√[430 × 120/(1.5 × 12²)] = 43.277. Interpolation in J5 Appendix A for S355 gives fp,LT = 301 − (43.277 − 40)(301 − 276)/5 = 284.616 N/mm². Therefore:

[p209] VRd,LT = min[369,800 × 284.616/(120 × 0.6 × 1.0), 369,800 × 355/(120 × 1.0)] = min(1,461.817, 1,093.992) = 1,093.992 kN > 150 kN: pass. This is a supplementary SCI fin-plate stability model, not an overall member LTB check.

[p210] Secondary web shear. For UB 610 × 229 × 113, h = 607.6, b = 228.2, tw = 11.1, tf = 17.3, r = 12.7 and A = 14,400 mm². E1 6.2.6(3)(a) gives Av = A − 2btf + (tw + 2r)tf = 14,400 − 2 × 228.2 × 17.3 + (11.1 + 25.4)17.3 = 7,135.73 mm². Thus Vpl,Rd = 7,135.73 × 355/√3 = 1,462.535 kN > 300 kN. Av,net = 7,135.73 − 6 × 22 × 11.1 = 5,670.53 mm²; Vnet,Rd = 5,670.53 × 470/(1.25√3) = 1,230.980 kN > 300 kN. With hw = 607.6 − 34.6 = 573, hw/tw = 51.622 < 72ε/η = 72√(235/355)/1.0 = 58.580, so shear buckling does not reduce this section (E1 6.2.6(6), E5 5.1(2)).

[p211] Local web shear/bending interaction. Use the J5 3.2.5.3 ABCD model, with web thickness 11.1, single-line bolt span s = 5 × 60 = 300 and eh = 50. Conservatively use the full V = 300 kN in this local web model, without doubling the web resistance. Horizontal-plane shear resistance FAB = min[50 × 11.1 × 355/√3, (50 − 11)11.1 × 470/(1.25√3)] = min(113.752, 93.976) = 93.976 kN. Vertical-plane resistance FBC = min[300 × 11.1 × 355/√3, (300 − 5 × 22)11.1 × 470/(1.25√3)] = min(682.515, 457.830) = 457.830 kN. Since 300 > 0.5FBC = 228.915, use the high-shear expression:

[p212] Mc,BC,Rd = 11.1 × 355 × 300²/(4 × 10⁶) × [1 − (2 × 300/457.830 − 1)²] = 80.11 kNm.

[p213] Then Vz = 300 × 120/1,000 = 36.000 kNm ≤ 80.11 + 93.976 × 300/1,000 = 108.30 kNm: pass. This avoids inferring the bolt line's unprovided vertical position within the beam depth.

[p214] Supporting C welds. Each group carries Q = 300/2 = 150 kN. With b = 64.1, d = 543, n0 = 0 and a = 3.5: L = 543 + 2 × 64.1 = 671.2 mm; xbar = 64.1²/671.2 = 6.12159 mm; ybar = 271.5 mm; Ix,line = 22,791,827.70 mm³; Iy,line = 150,430.70 mm³; Jline = 22,942,258.40 mm³. Retain e = 175, giving Mw = 150,000 × 175 = 26,250,000 Nmm and qdirect = 150,000/671.2 = 223.480 N/mm. At an outer horizontal endpoint x = 64.1, |y − ybar| = 271.5: |qx| = 310.644 and |qy| = 289.818 N/mm. Thus σeq = √[3(310.644)² + 2(289.818)²]/3.5 = 193.251 < 417.78; σperp = 289.818/(√2 × 3.5) = 58.552 < 338.4. The vertical-run endpoints give σeq = 165.020 N/mm² and |σperp| = 62.760 N/mm², also passing. The group passes; prescribed e has not been replaced with a centroid-to-bolt dimension.

[p215] Conclusion. The fixed, assessed C115 components pass. The upper plate end distance is 80 mm. The two assemblies each carry 150 kN; the local secondary-web check also passes when conservatively subjected to 300 kN.

[p216] C116 Equal depth moment joint

[p217] Sequence and model. Verify the full 400 kN shear through one seven-bolt fin assembly, plate and secondary web, calculate the flange couple for 400 kNm, assess the selected lower PPBW, and check the supporting C weld pair. Opposite-side action is not combined with this side's bolt group.

[p218] Geometry and bolts. ebot = 500 − 70 − 6 × 60 = 70 mm. With yi = ±180, ±120, ±60, 0, Σyi² = 100,800 mm². Mbolt = 400 × 80/1,000 = 32.000 kNm; Fv = 400/7 = 57.143 kN; Fh,max = 400 × 80 × 180/100,800 = 57.143 kN; Fmax = 80.812 kN < βLf Fv,Rd = 0.985 × 94.08 = 92.669 kN, utilisation 0.872: pass (E8 Table 3.4 and 3.8(1)).

[p219] Directional bearing. evertical = 70 and eh = 60 give αv,b = 0.65909; kv = 2.5; αh,b = 60/66 = 0.90909; kh = 2.11818. For the 15 mm plate, Fbv,Rd = 2.5 × 0.65909 × 470 × 20 × 15/1.25 = 185.864 kN and Fbh,Rd = 2.11818 × 0.90909 × 470 × 20 × 15/1.25 = 217.210 kN. For the 11.9 mm web these become 147.452 and 172.320 kN. Each exceeds the corresponding 57.143 kN force: pass. The optional single-row lap cap for the web is 1.5 × 470 × 20 × 11.9/1.25 = 134.232 kN > 80.812 kN.

[p220] Plate sections. Ag = 500 × 15 = 7,500 mm²; An = (500 − 7 × 22)15 = 5,190 mm²; Ant = (60 − 11)15 = 735 mm²; Anv = [500 − 70 − 6.5 × 22]15 = 4,305 mm². Hence:

[p221] VRd,g = 7,500 × 355/(1.27√3) = 1,210.390 kN;

[p222] VRd,n = 5,190 × 470/(1.25√3) = 1,126.664 kN;

[p223] VRd,b = 0.5 × 470 × 735/1.25 + 355 × 4,305/√3 = 1,020.530 kN.

[p224] All exceed 400 kN: pass (common plate equations). Wel = 15 × 500²/6 = 625,000 mm³; Mel,Rd = 221.875 kNm > 32.000 kNm: pass. z = 80 < 15/0.15 = 100, so the supplementary long-plate stability and local web interaction routes are not triggered (J5 3.2.4 and 3.2.5.3).

[p225] Secondary web. UB 610 × 229 × 125: h = 612.2, b = 229.0, tw = 11.9, tf = 19.6, r = 12.7, A = 15,900 mm². Av = 15,900 − 2 × 229 × 19.6 + (11.9 + 25.4)19.6 = 7,654.28 mm²; Vpl,Rd = 7,654.28 × 355/√3 = 1,568.816 kN. Av,net = 7,654.28 − 7 × 22 × 11.9 = 5,821.68 mm²; Vnet,Rd = 5,821.68 × 470/(1.25√3) = 1,263.792 kN. Both exceed 400 kN: pass (E1 6.2.6; J5 3.2.5.1). hw/tw = (612.2 − 39.2)/11.9 = 48.151 < 58.580, so no shear-buckling reduction is needed.

[p226] Flange force and lower PPBW. Under the prescribed flange-only moment path, zfl = h − tf = 612.2 − 19.6 = 592.6 mm and |Ffl| = 400 × 10⁶/592.6 = 674.992 kN. The flange gross-section force resistance is Af fy/γM0 = 229 × 19.6 × 345/1.0 = 1,548.498 kN > 674.992 kN (E1 6.2.3 and 6.2.4; the 19.6 mm flange uses fy = 345). The 12 mm effective throat over width 229 gives Aw = 12 × 229 = 2,748 mm². For the normal-force throat model, σperp = 674,991.6/2,748 = 245.630 N/mm², τperp = τparallel = 0. E8 4.7.2 and 4.5.3.2 require both σperp ≤ 417.778 and σperp ≤ 338.4; the second governs. Therefore Fw,Rd = 338.4 × 12 × 229 = 929.923 kN > 674.992 kN: nominal section pass, utilisation 0.726. The upper full-penetration weld with matching consumables develops the weaker connected flange resistance under E8 4.7.1; the selected lower weld is the numerical weld check requested.

[p227] The data do not identify whether the lower PPBW is a single-sided, locally eccentric penetration arrangement. E8 4.12 requires any additional local opening moment of a single-sided PPBW to be included. Consequently the nominal throat result above is established, while a full lower-weld detail verdict is conditional on the supplied throat/load model being concentric or having appropriate restraint. An unspecified opening-restraint condition is not invented.

[p228] Supporting C welds. Q = 400/2 = 200 kN per group. b = 88.55, d = 573, n0 = 15 and a = 4.2 give L = 543 + 2 × 73.55 = 690.1 mm; xbar = (88.55² − 15²)/690.1 = 11.03623 mm; ybar = 286.5; Ix,line = 25,416,216.225 mm³; Iy,line = 376,583.357 mm³; Jline = 25,792,799.582 mm³. With the prescribed e = 162.62, Mw = 200,000 × 162.62 = 32,524,000 Nmm and qdirect = 289.813 N/mm. At the outer horizontal endpoints, |qx| = 32,524,000 × 286.5/25,792,799.582 = 361.268 N/mm and |qy| = 289.813 + 32,524,000(88.55 − 11.03623)/25,792,799.582 = 387.556 N/mm. Hence σeq = √[3(361.268)² + 2(387.556)²]/4.2 = 198.055 < 417.778 and σperp = 387.556/(√2 × 4.2) = 65.248 < 338.4. Vertical-run endpoint maxima are σeq = 161.969 and |σperp| = 57.638 N/mm²: pass.

[p229] Conclusion. The developed bolt, bearing, plate, secondary-web and supporting-weld checks pass. The selected lower PPBW passes the nominal normal-force throat check; its final detail assessment retains the stated E8 4.12 qualification.

[p230] C117 Unequal depth moment joint with bottom connecting plate

[p231] Sequence and model. Verify one three-bolt fin assembly for 100 kN shear, plate and access-cut secondary web; then calculate the 100 kNm flange couple, check the lower PPBW and connecting-plate compression outstand; finally check the supporting weld pair.

[p232] Bolts. ebot = 220 − 50 − 2 × 60 = 50. Σyi² = 60² + 0 + 60² = 7,200 mm²; Mbolt = 100 × 65/1,000 = 6.500 kNm; Fv = 100/3 = 33.333 kN; Fh,max = 100 × 65 × 60/7,200 = 54.167 kN. Fmax = √(33.333² + 54.167²) = 63.601 kN < 94.08 kN, utilisation 0.676: pass.

[p233] Directional bearing. evertical = eh = 50 gives αv,b = 0.65909, kv = 2.5, αh,b = 0.75758 and kh = 2.11818. For the 12 mm plate, Fbv,Rd = 148.691 > 33.333 kN and Fbh,Rd = 144.807 > 54.167 kN. Substituting tw = 9.1 in the same E8 Table 3.4 equation gives web capacities Fbv,Rd = 112.757 and Fbh,Rd = 109.812 kN: pass. The optional one-row lap bearing cap is 1.5 × 470 × 20 × 9.1/1.25 = 102.648 kN > 63.601 kN.

[p234] Plate sections. Ag = 220 × 12 = 2,640 mm²; An = (220 − 3 × 22)12 = 1,848 mm²; Ant = (50 − 11)12 = 468 mm²; Anv = [220 − 50 − 2.5 × 22]12 = 1,380 mm². Therefore VRd,g = 2,640 × 355/(1.27√3) = 426.057 kN; VRd,n = 1,848 × 470/(1.25√3) = 401.171 kN; VRd,b = 0.5 × 470 × 468/1.25 + 355 × 1,380/√3 = 370.828 kN. All exceed 100 kN: pass. Wel = 12 × 220²/6 = 96,800 mm³; Mel,Rd = 34.364 > 6.500 kNm. Since z = 65 < 12/0.15 = 80, the long-plate routes are not triggered (J5 3.2.4 and 3.2.5.3).

[p235] Secondary web with access cuts. UB 356 × 171 × 67: h = 363.4, b = 173.2, tw = 9.1, tf = 15.7, r = 10.2. Conservatively omit the root-fillet contributions and take the clear rectangular web remaining between the two 25 mm access cuts: hv = 363.4 − 2 × 15.7 − 2 × 25 = 282.0 mm. Av = 282 × 9.1 = 2,566.2 mm²; Vpl,Rd = 2,566.2 × 355/√3 = 525.967 kN > 100 kN. Through the three-hole line, Av,net = (282 − 3 × 22)9.1 = 1,965.6 mm² and Vnet,Rd = 1,965.6 × 470/(1.25√3) = 426.700 kN > 100 kN: pass (E1 6.2.6 and J5 3.2.5.1). hv/tw = 30.989 < 58.580, so shear buckling is unnecessary.

[p236] Flange couple, selected weld and bottom plate classification. zfl = 363.4 − 15.7 = 347.7 mm; |Ffl| = 100 × 10⁶/347.7 = 287.604 kN. The flange gross-section resistance is 173.2 × 15.7 × 355/1.0 = 965.330 kN > 287.604 kN (E1 6.2.3 and 6.2.4). With Aw = 12 × 173.2 = 2,078.4 mm², the normal throat stress is 287,604.3/2,078.4 = 138.378 N/mm². E8 4.7.2 and 4.5.3.2 give Fw,Rd = min[417.778, 338.4] × 2,078.4/1,000 = 703.331 kN > 287.604 kN: nominal throat pass, utilisation 0.409. The same E8 4.12 qualification as C116 applies to any unmodelled single-sided opening eccentricity; no unspecified restraint is assumed.

[p237] The bottom connecting plate expressly matches the secondary flange, including the supported web/root region. Its compression outstand is therefore c = (b − tw − 2r)/2 = (173.2 − 9.1 − 20.4)/2 = 71.85 mm, with t = 15.7 mm; c/t = 4.576. E1 Table 5.2, outstand in uniform compression, gives Class 1 limit 9ε = 9√(235/355) = 7.323. Since 4.576 < 7.323, this is Class 1 locally. Treating the entire half flange as an unsupported outstand would contradict the stipulated central web/root support. This classification does not establish the plate's unprovided longitudinal buckling length or a complete moment-joint resistance.

[p238] Supporting C welds. Each group takes Q = 100/2 = 50 kN. With b = 74.6, d = 332, n0 = 15, a = 3.5: L = 302 + 2 × 59.6 = 421.2 mm; xbar = (74.6² − 15²)/421.2 = 12.67844 mm; ybar = 166.0; Ix,line = 5,579,975.867 mm³; Iy,line = 206,819.046 mm³; Jline = 5,786,794.912 mm³. Mw = 50,000 × 142.76 = 7,138,000 Nmm; qdirect = 50,000/421.2 = 118.708 N/mm. At the outer horizontal endpoints, |qx| = 204.761 and |qy| = 195.089 N/mm; σeq = √[3(204.761)² + 2(195.089)²]/3.5 = 128.381 < 417.778; σperp = 195.089/(√2 × 3.5) = 39.414 < 338.4. Vertical-run endpoint maxima are σeq = 90.916 and |σperp| = 37.630 N/mm²: pass.

[p239] Conclusion. The developed shear components and supporting weld pass. The connecting plate is locally Class 1. The lower PPBW passes its nominal throat check, with the E8 4.12 qualification stated above.

[p240] C118 Diagonal chord welds chord web and paired stiffeners

[p241] Route. Check each diagonal flange weld independently at 400 kN; check the separate diagonal web weld at the full 800 kN; assess local chord-web patch resistance at 692.82 kN; check the supplied paired stiffeners for bearing and out-of-plane buckling. Do not add flange-weld and web-weld resistances. The diagonal-to-diagonal full-penetration weld remains a specified, unevaluated detail.

[p242] Use S355 fu = 470 N/mm², βw = 0.90, γM2,joint = 1.25, hence fvw,d = fu/(√3 βw γM2) = 470/[√3(0.90)(1.25)] = 241.204 N/mm² SS EN 1993-1-8, 4.5.3.3 and Table 4.1; [standard text]. S355 fy = 355 N/mm² for web/stiffeners up to 16 mm and 345 N/mm² for the chord's 17.5 mm flange [EN 10025-2, Table 7, thickness-dependent product strengths]. Use E = 210 000 N/mm² and γM0 = γM1 = 1.00 [SS EN 1993-1-1, 3.2.6 and Singapore NA to 6.1].

[p243] The consistent older section tables give diagonal h = 454.6, b = 152.9, tw = 8.1, tf = 13.3, r = 10.2 mm; chord h = 754.0, b = 265.2, tw = 12.8, tf = 17.5, r = 16.5 mm BCSA/SCI universal-beam tables, [source; see also the BS 4 section table]. The chord clear depth between flange inner faces is hw = 754 − 2(17.5) = 719 mm; the smaller 686 mm dimension between fillets is not substituted for this conservative stiffener buckling length.

[p244] 1. Inclined flange welds. Each flange receives Nf = 800/2 = 400 kN by the prescribed load distribution. The outer run is 152.9 mm long; the inner clear run is 152.9 − 8.1 − 2(10.2) = 124.4 mm. Equal legs s = 10 mm at the 60°/120° fusion angles have throats a60 = s cos30° = 8.660 mm and a120 = s cos60° = 5.000 mm, by inscribed-triangle geometry [SS EN 1993-1-8, 4.5.2(1)]. Both fusion angles are within the 60°–120° fillet-weld range [4.3.2.1].

[p245] As the geometric widths are not explicitly declared effective lengths, conservatively deduct 2a at each run: leff = L − 2a [SS EN 1993-1-8, 4.5.1(1)]. Depending on which flange face is exterior, the two arrangements give:

[p247] The resultant acts transversely to the weld axes; the acute angles to the throat planes are 30° and 60°. For a transverse resultant per unit throat area fT, the directional condition gives fT ≤ fu/[βwγM2√(sin²θ + 3cos²θ)], together with fT sinθ ≤ 0.9fu/γM2 SS EN 1993-1-8, 4.5.3.2, equation (4.1); [SCI P398, Step 7, transverse weld equation].

[p248] To avoid relying on which face has which angle, use the lower strength over the entire 30°–60° range: Kmin = √[3/(1 + 2cos²30°)] = 1.09545. Thus

[p249] FRd ≥ Kmin fvw,d min(Σa leff) = 1.09545(241.204)(1641.84)/1000 = 433.82 kN > 400 kN.

[p250] A resistance-proportional equilibrium distribution is adequate: at a total 400 kN the largest adopted throat resultant is fT = 400 000/1641.84 = 243.63 N/mm²; the conservative normal bound fT sin60° = 210.99 < 0.9(470)/1.25 = 338.40 N/mm². The directional interaction is also satisfied because fT < Kmin fvw,d = 264.22 N/mm². Both flange weld arrangements pass. All credited runs exceed 30 mm and 6a [4.5.1(2)].

[p251] 2. Separate diagonal-web weld. Supplied effective length L = 2(230 + 440) = 1340 mm, throat a = 7.0 mm. Using the orientation-independent simplified method:

[p252] FRd = a L fvw,d = 7(1340)(241.204)/1000 = 2262.49 kN > 800 kN, utilisation 0.354 [SS EN 1993-1-8, 4.5.3.3]. No extra length deduction is made to lengths expressly given as effective. The specified 30° and 150° diagonal-to-diagonal joints are full-penetration butt welds, not ordinary fillet welds; they are excluded from numerical verification as requested [4.3.4 and 4.7.1].

[p253] 3. Chord web under transverse load. FEd = 0.5[1600 sin60°] = 692.820 kN. Adopt the local load-through-flange type (a) patch-load model and the long-panel limit kF = 6; the finite-panel correction is positive [SS EN 1993-1-5, Figure 6.1 and 6.4]. For inclined loading take stiff bearing length ss = 0, as required by 6.3(1), rather than inventing a vertical-member contact length also [SCI P362, §6.5.3].

[p254] m1 = fyf bf/(fyw tw) = 345(265.2)/[355(12.8)] = 20.135.

[p255] m2 = 0.02(hw/tf)² = 0.02(719/17.5)² = 33.761.

[p256] ly = ss + 2tf[1 + √(m1 + m2)] = 0 + 35[1 + √53.896] = 291.948 mm [SS EN 1993-1-5, 6.5, equation (6.10)].

[p257] Fcr = 0.9kF E tw³/hw = 0.9(6)(210 000)(12.8)³/719 = 3307.608 kN [6.4, equation (6.5)].

[p258] λF = √(ly tw fyw/Fcr) = √[291.948(12.8)(355)/(3 307 608)] = 0.6333 > 0.5, confirming the m2 branch used above. The m2 = 0 trial gives λF = 0.5137, also above 0.5.

[p259] χF = min(1, 0.5/λF) = 0.7895; Leff = χF ly = 230.494 mm.

[p260] FRd = Leff tw fyw/γM1 = 230.494(12.8)(355)/1000 = 1047.37 kN > 692.82 kN, utilisation 0.662 [SS EN 1993-1-5, 6.2 and 6.4, equations (6.1), (6.4)]. The given zero longitudinal compression requires no combined longitudinal-compression reduction. The local web passes without crediting the added stiffeners. The effective loaded length must not overlap adjacent stiffened panels; the stated long-panel idealisation is used for this unstiffened comparison.

[p261] 4. Fixed paired 100 × 10 mm stiffeners. Each pair is conservatively checked against the full local 692.82 kN rather than an arbitrary residual split. Include an effective web strip of 15εtw each side, avoiding overlap [SS EN 1993-1-5, 9.1(2), 9.4; SCI P362 §6.5.6]. ε = √(235/355) = 0.81362, so the maximum credited strip per side is 15(0.81362)(12.8) = 156.214 mm. The following full-strip calculation is conditional on this width being available between the four load positions.

[p262] Aeff = 2(100)(10) + 2(156.214)(12.8) = 5999.09 mm².

[p263] At the 20 mm corner copes, Acontact = 2(100 − 20)(10) + 3999.09 = 5599.09 mm²; Ncontact,Rd = 5599.09(355)/1000 = 1987.68 kN > 692.82 kN [SS EN 1993-1-5, 9.4(2), cut-out end-section check; SS EN 1993-1-1, 6.2.4].

[p264] For out-of-plane buckling about the chord web plane,

[p265] Ieff = 2(10)[(100 + 6.4)³ − 6.4³]/3 + [2(156.214)](12.8)³/12 = 8.08319 × 10⁶ mm⁴.

[p266] With the prescribed pin-ended Lcr = 719 mm, Ncr = π²EIeff/Lcr² = 32 407.38 kN; λ = √(Aeff fy/Ncr) = 0.25635. Use curve c, α = 0.49 [SS EN 1993-1-5, 9.4(2); SS EN 1993-1-1, 6.3.1.2, Table 6.1].

[p267] Φ = 0.5[1 + 0.49(0.25635 − 0.2) + 0.25635²] = 0.54666.

[p268] χ = 1/[Φ + √(Φ² − λ²)] = 0.97135.

[p269] Nb,Rd = χAeff fy/γM1 = 0.97135(5999.09)(355)/1000 = 2068.66 kN > 692.82 kN.

[p270] The outstand ratio is c/t = 100/10 = 10.0 < 14ε = 11.39, so it is at least Class 3 under uniform compression; gross stiffener area is applicable [SS EN 1993-1-1, Table 5.2]. Its flat-stiffener torsional criterion is also satisfied: c/t = 10 < 13ε = 10.577 SS EN 1993-1-5, 9.2.1(8), and [SCI P356 stiffener guidance].

[p271] Availability limitation. Four stiffener centre spacings are not supplied, so the full 156.214 mm strips cannot be certified as non-overlapping. This does not prevent a useful bounded check: contact bearing needs only a total available web width

[p272] Breq = [FEd/fy − 2(100 − 20)10]/tw = [692 820/355 − 1600]/12.8 = 27.47 mm, or 13.74 mm each side. At this minimum, Aeff = 2351.61 mm², the out-of-plane inertia remains about 8.033 × 10⁶ mm⁴, λ ≈ 0.161 < 0.2 and χ = 1; buckling resistance exceeds 834 kN. Thus the selected pair passes if at least this small non-overlapping web width and the assumed effective end contact are available. Without any web contribution its coped end resistance is 2(80)(10)(355) = 568 kN < 692.82 kN, so an unconditional stiffener-only pass would be unjustified. Stiffener attachment-weld sizes are not supplied and their resistance cannot be independently confirmed.

[p273] Conclusion. The specified diagonal flange and web weld checks and the local chord web pass. The selected stiffener plates have ample resistance with normal effective-web participation, but their complete verification remains conditional on at least 27.47 mm total non-overlapping effective web width and effective attachment; the missing spacing and attachment-weld data are explicitly unresolved.

[p274] C119 Haunched moment joint

[p275] Sequence and model. Verify the six-bolt fin assembly for the full 300 kN shear and its plate; check the secondary web at the access cuts and the deeper haunch at the bolts and across its shear panel; check the lower flange weld for the prescribed normal-force throat model; finally assess the supporting C weld pair.

[p276] Bolts. ebot = 400 − 50 − 5 × 60 = 50. Σyi² = 63,000 mm²; Mbolt = 300 × 75/1,000 = 22.500 kNm; Fv = 300/6 = 50.000 kN; Fh,max = 300 × 75 × 150/63,000 = 53.571 kN; Fmax = √(50² + 53.571²) = 73.280 kN < 94.08 kN. Utilisation 0.779: pass.

[p277] Directional bearing. evertical = eh = 50 gives αv,b = 0.65909, kv = 2.5, αh,b = 0.75758, kh = 2.11818. For the 12 mm plate, Fbv,Rd = 148.691 > 50.000 kN and Fbh,Rd = 144.807 > 53.571 kN. For the connected 6.7 mm web, the corresponding capacities are 83.019 and 80.850 kN: pass. If E8 3.6.1(10)'s single-row lap cap applies, 1.5 × 470 × 20 × 6.7/1.25 = 75.576 kN still exceeds the 73.280 kN bolt resultant; this is the closest bearing comparison and requires hardened washers under E8 3.6.1(11).

[p278] Plate sections. Ag = 400 × 12 = 4,800 mm²; An = (400 − 6 × 22)12 = 3,216 mm²; Ant = (50 − 11)12 = 468 mm²; Anv = [400 − 50 − 5.5 × 22]12 = 2,748 mm². Thus VRd,g = 4,800 × 355/(1.27√3) = 774.649 kN; VRd,n = 3,216 × 470/(1.25√3) = 698.141 kN; VRd,b = 0.5 × 470 × 468/1.25 + 355 × 2,748/√3 = 651.212 kN. All exceed 300 kN: pass. Wel = 12 × 400²/6 = 320,000 mm³; Mel,Rd = 113.600 > 22.500 kNm. Since z = 75 < 12/0.15 = 80, the long-plate supplementary route is not triggered.

[p279] Secondary web at access cuts. For UB 305 × 165 × 46, h = 306.6, b = 165.7, tw = 6.7, tf = 11.8 and r = 8.9. Conservatively excluding root-fillet credit, hv = 306.6 − 2 × 11.8 − 2 × 25 = 233.0 mm; Av = 233 × 6.7 = 1,561.1 mm²; Vpl,Rd = 1,561.1 × 355/√3 = 319.962 kN > 300 kN: pass, utilisation 0.938. hv/tw = 34.776 < 58.580. The six-bolt line is in the supplied deep haunch region, not in this 233 mm-high secondary section: subtracting six holes from the shallow access-cut web would combine two different sections and is not a valid net-shear model.

[p280] Haunch web shear at bolts. The stipulated web depth is 488.1 mm and tw = 6.7 mm. Ag,v = 488.1 × 6.7 = 3,270.27 mm²; An,v = (488.1 − 6 × 22)6.7 = 2,385.87 mm². Vg,Rd = 3,270.27 × 355/√3 = 670.272 kN; Vnet,Rd = 2,385.87 × 470/(1.25√3) = 517.933 kN. Both exceed 300 kN. A conservative free-edge block path using the guaranteed evertical ≥ 50 and eh = 50 gives Ant = 39 × 6.7 = 261.3 mm², Anv = (50 + 5 × 60 − 5.5 × 22)6.7 = 1,534.3 mm² and VRd,b = 0.5 × 470 × 261.3/1.25 + 355 × 1,534.3/√3 = 363.594 kN > 300 kN (E8 3.10.2(3)): pass.

[p281] Haunch shear buckling. Check the maximum clear web depth hw = 513.1, tw = 6.7 and panel a = 460.2. ε = √(235/355) = 0.813617; hw/tw = 76.582 > 72ε/η = 58.580, so the panel requires E5 Section 5 verification. For a/hw = 0.896901 < 1 and transverse supports, E5 Annex A.3 Eq. (A.5) gives kτ = 4 + 5.34(hw/a)² = 4 + 5.34(513.1/460.2)² = 10.63823. With E = 210,000 and ν = 0.30 (E1 3.2.6):

[p282] σE = [π²E/(12(1 − ν²))](tw/hw)² = [π² × 210,000/(12 × 0.91)](6.7/513.1)² = 32.36249 N/mm²;

[p283] τcr = kτ σE = 10.63823 × 32.36249 = 344.27953 N/mm²;

[p284] λw = 0.76√(fy/τcr) = 0.76√(355/344.27953) = 0.771742 (E5 Eqs. (5.3)–(5.4)).

[p285] For a non-rigid end post, E5 Table 5.1 with η = 1.0 gives χw = min[η, 0.83/λw] = min[1.0, 1.07549] = 1.0. Omitting flange contribution conservatively:

[p286] Vbw,Rd = χw fy hw tw/(√3γM1) = 1.0 × 355 × 513.1 × 6.7/(√3 × 1.0) = 704.603 kN > 300 kN (E5 Eq. (5.2)).

[p287] The maximum-depth rectangular panel is a conservative use of the supplied variable-depth haunch envelope, with no tension-field benefit requiring a rigid end post. Stiffener support behaviour is assumed as stipulated; their unprovided detailed welds are outside this numerical panel check.

[p288] Flange force and specified lower PPBW. The supplied overall haunch depth is 536.7 and flange thickness 11.8, so the flange-centroid lever arm is zfl = 536.7 − 11.8 = 524.9 mm. |Ffl| = 300 × 10⁶/524.9 = 571.537 kN. Each 165.7 × 11.8 flange has gross force resistance 165.7 × 11.8 × 355/1.0 = 694.117 kN, corresponding to a flange-only moment 694.117 × 0.5249 = 364.342 kNm > 300 kNm. Thus the stipulated flange-only moment path has sufficient gross-section resistance even with no longitudinal bending contribution from the web; the pure web shear comparison above does not credit simultaneous web bending capacity (E1 6.2.8). The specified 11 mm effective throat over 165.7 gives Aw = 11 × 165.7 = 1,822.7 mm². Under the expressly prescribed normal-force throat model and restraint against additional opening rotation, σperp = 571,537.4/1,822.7 = 313.566 N/mm², with throat shear zero. E8 4.7.2 and 4.5.3.2 require 313.566 < min[470/(0.9 × 1.25), 0.9 × 470/1.25] = 338.4 N/mm². Equivalently Fw,Rd = 338.4 × 1,822.7/1,000 = 616.802 kN > 571.537 kN, utilisation 0.927: pass. The 11 mm throat is below the 11.8 mm parent thickness and is the supplied credited penetration, not a leg-length conversion.

[p289] Supporting C welds. Q = 300/2 = 150 kN per group; b = 74.6, d = 501.9, n0 = 15, a = 3.5. L = 471.9 + 2 × 59.6 = 591.1 mm; xbar = (74.6² − 15²)/591.1 = 9.03428 mm; ybar = 250.95; Ix,line = 16,263,996.491 mm³; Iy,line = 226,279.483 mm³; Jline = 16,490,275.974 mm³. Retain prescribed e = 144.77: Mw = 150,000 × 144.77 = 21,715,500 Nmm and qdirect = 150,000/591.1 = 253.764 N/mm. At the outer horizontal endpoints |qx| = 330.468 and |qy| = 340.106 N/mm. Hence σeq = √[3(330.468)² + 2(340.106)²]/3.5 = 213.612 < 417.778; σperp = 340.106/(√2 × 3.5) = 68.712 < 338.4 N/mm². Vertical-run endpoint maxima are σeq = 173.461 and |σperp| = 62.774 N/mm²: pass.

[p290] Conclusion. The assessed fixed components pass using the specified load path and lower-weld restraint model. The closest checks are the secondary access-cut web shear (0.938), the selected lower PPBW (0.927), and, where applicable, the single-row lap bearing cap (73.280/75.576 = 0.970). Overall member resistance, stiffness classification and unprovided fabrication details are outside the stated component verification.

[p291] C121 Tension bracing attachment including eccentric C weld

[p292] Route. Use the concentric six-bolt action; verify bolt shear and directional bearing; check tab gross/net tension and block tearing; apply the prescribed 30° gusset load spread; check the tab weld independently; then check the complete eccentric C weld. Compression buckling and overall column resistance are excluded.

[p293] Use S355 fy = 355 and fu = 470 N/mm², M20 8.8 fub = 800 N/mm², As = 245 mm², γM0 = 1.0, γM2,joint = 1.25, γM2,member = 1.10, and matching-weld βw = 0.9, fvw,d = 241.204 N/mm², as in the Singapore basis SS EN 1993-1-8, Tables 3.1, 3.4, 4.1 and 4.5.3.3; [standard text].

[p294] 1. Bolts and bearing. For the concentric axial action, Fv,Ed = 200/6 = 33.333 kN/bolt [SS EN 1993-1-8, 3.12(3)]. One threaded shear plane gives

[p295] Fv,Rd = 0.6(800)(245)/1.25 = 94.08 kN/bolt > 33.333 kN, utilisation 0.354 [Table 3.4].

[p296] Use Fb,Rd = k1 αb fu d t/γM2,joint [Table 3.4]. The transverse gauge, not merely the transverse free edge, limits k1: k1 = min[2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5] = min[2.755 for the tab edge, 1.800 for p2 = 55, 2.5] = 1.800. The gusset edge is larger and also gives k1 = 1.800. Longitudinal internal bolts have αb = 55/(3 × 22) − 0.25 = 0.5833; loaded-end bolts govern:

[p297] Tab: αb = 36/66 = 0.54545; Fb,Rd = 1.8(0.54545)(470)(20)(12.5)/1.25 = 92.291 kN/bolt.

[p298] Gusset: αb = min(40/66, 0.5833) = 0.5833 conservatively taking the smaller internal-row coefficient throughout; Fb,Rd,min = 1.8(0.5833)(470)(20)(16)/1.25 = 126.336 kN/bolt. The actual gusset end-bolt value with 40/66 is 131.258 kN.

[p299] Both exceed 33.333 kN. The tab bearing check governs the plate/bolt bearing checks. Minimum edge/end distance is 35 mm > 1.2d0 = 26.4 mm; pitch 55 mm > 2.2d0 = 48.4 mm and gauge 55 mm > 2.4d0 = 52.8 mm [SS EN 1993-1-8, Table 3.3]. Longitudinal group span 2(55) = 110 mm < 15d = 300 mm, so no bolt long-joint reduction applies [3.8].

[p300] 2. Tab plate tension. Gross area Ag = 125(12.5) = 1562.5 mm². Net area through two holes is Anet = (125 − 2 × 22)(12.5) = 1012.5 mm² [SS EN 1993-1-1, 6.2.2.2].

[p301] Npl,Rd = Ag fy/γM0 = 1562.5(355)/1000 = 554.688 kN.

[p302] Nu,Rd = 0.9Anet fu/γM2,member = 0.9(1012.5)(470)/(1.10 × 1000) = 389.352 kN [SS EN 1993-1-1, 6.2.3, equations (6.6)–(6.7)].

[p303] Both exceed 200 kN; net rupture governs, utilisation 0.514.

[p304] 3. Tab block tearing. The calculations conservatively use 1.25 rather than the 1.10 plate-fracture factor in the tensile term. For the symmetric two-column, three-row block, Ant = (55 − 22)12.5 = 412.5 mm², Anv = 2[36 + 2(55) − 2.5(22)]12.5 = 2275 mm². The full group is concentric, so

[p305] Veff,1,Rd = fu Ant/γM2,joint + fy Anv/(√3γM0)

[p306] = 470(412.5)/1.25 + 355(2275)/√3 = 621.383 kN > 200 kN [SS EN 1993-1-8, 3.10.2(2), equation (3.9)]. Shorter one-row and two-row blocks give 283.200 and 452.291 kN respectively, against row shares 66.667 and 133.333 kN. An exterior single-column block has Ant = (35 − 11)12.5 = 300 mm² and Anv = [36 + 110 − 55]12.5 = 1137.5 mm²; even the eccentric form gives 0.5(470)(300)/1.25 + 355(1137.5)/√3 = 289.541 kN > 100 kN, the single-column action [3.10.2(3)]. The credible tab block paths pass.

[p307] 4. Gusset tension with the prescribed 30° spread. The bolt gauge is 55 mm and the first-to-last-row distance is L = 2(55) = 110 mm. Therefore the specified spread width is beff = 55 + 2(110)tan30° = 182.017 mm. It is less than the stated available transverse width 71 + 55 + 71 = 197 mm. This 30° spread is a task-assigned model, not an independent Eurocode coefficient.

[p308] Ag,eff = 182.017(16) = 2912.273 mm²; Anet,eff = (182.017 − 44)16 = 2208.273 mm².

[p309] Npl,Rd = 2912.273(355)/1000 = 1033.857 kN;

[p310] Nu,Rd = 0.9(2208.273)(470)/(1.10 × 1000) = 849.181 kN [SS EN 1993-1-1, 6.2.3].

[p311] Both exceed 200 kN. Even using the larger joint factor 1.25 for this local net check gives 747.28 kN, still satisfactory. The full 197 mm plate width is not additionally credited beyond the specified spread.

[p312] 5. Tab-to-brace weld. Use only the supplied effective lengths: L = 2(190) + 125 = 505 mm, a = 4.2 mm. A conservative uniform line-force equilibrium distribution gives q = 200 000/505 = 396.040 N/mm, and τequiv = q/a = 94.295 N/mm². The simplified orientation-independent condition is q ≤ a fvw,d [SS EN 1993-1-8, 4.5.3.3, equations (4.2)–(4.4)].

[p313] FRd = 505(4.2)(241.204)/1000 = 511.594 kN > 200 kN, utilisation 0.391. This route safely includes the transverse end run without assuming a beneficial transverse strength factor. The effective runs exceed max(30, 6a) = 30 mm; 190 < 150a = 630 mm, so no lap-joint length reduction is needed [4.5.1(2), 4.11].

[p314] 6. Eccentric gusset-to-column C weld. The cope interruptions are excluded exactly as given. Line lengths are Lv = d − 2n = 444.3 − 16 = 428.3 mm and Lh = b − n = 169.1 − 8 = 161.1 mm each; total L = 428.3 + 2(161.1) = 750.5 mm. With x = 0 on the vertical line and the lower return at y = 0,

[p315] x̄ = [2∫n^b x dx]/L = (b² − n²)/L = 38.0157 mm; ȳ = d/2 = 222.150 mm.

[p316] Use the elastic line-group polar second moment Jℓ = ∫[(x − x̄)² + (y − ȳ)²]dl [SS EN 1993-1-8, 4.9, elastic distribution and elementary elastic weld-group equilibrium]. Numerically,

[p317] Jℓ = (d − 2n)³/12 + (d − 2n)x̄² + 2{(b³ − n³)/3 − x̄(b² − n²) + x̄²(b − n) + (b − n)(d/2)²}

[p318] = 24.58671 × 10⁶ mm³. This is a line second moment in mm³; multiplying by throat a would give the throat-area polar moment in mm⁴.

[p319] Fx = 200cos47° = 136.400 kN; Fy = 200sin47° = 146.271 kN. The supplied perpendicular eccentricity is retained, so |M| = 200(159.63)/1000 = 31.926 kN m, without recomputing it from an assumed force-line position.

[p320] The line force is qx = Fx/L − M(y − ȳ)/Jℓ and qy = Fy/L + M(x − x̄)/Jℓ. Since the side of the force line is not specified, evaluate both signs of M. The endpoint maxima bound each straight segment because the resultant norm of an affine line-force field is convex.

[p322] The envelope gives qmax/a = 595.317/4.2 = 141.742 N/mm² < fvw,d = 241.204 N/mm². Equivalently qmax = 595.317 < a fvw,d = 1013.057 N/mm; utilisation 0.588, pass [SS EN 1993-1-8, 4.5.3.3]. No omitted cope length or unprovided second C group is credited.

[p323] Conclusion. All stated C121 component checks pass. The listed governing utilisation is 0.588 for the eccentric C weld, with tab net tension next at 0.514. This is a tension-only component verification.

[p324] C122 Fin plate attachment weld and wall hierarchy

[p325] Basis and calculation sequence

[p326] Use the prescribed two coincident projected weld lines for direct shear plus nominal in-plane moment; then separately check the supporting plate wall hierarchy. The load eccentricity is the supplied 50 mm, not the marked 201.2 mm overall assembly dimension. Both plates are S275 with fy = 275 and fu = 410 N/mm² at 10 mm (EN 10025-2:2004, Table 7). For welds βw = 0.85 (SS EN 1993-1-8, Table 4.1), γM2 = 1.25 (Singapore NA to Part 1-8, 2.2(2), Table NA.1).

[p327] Eccentric weld group

[p328] Mw,Ed = Ve = 200 × 0.050 = 10.00 kN m. Two effective lengths L = 220 mm and throat a = 5.6 mm give Aw = 2aL = 2 × 5.6 × 220 = 2464 mm². The in-plane elastic line-group second moment is Iw = 2aL³/12 = 9.93813 × 10⁶ mm⁴ (Part 1-8, 4.9(1), elastic distribution). There is no credited spacing between projected weld lines.

[p329] The longitudinal direct shear stress is τ∥ = V/Aw = 200000/2464 = 81.17 N/mm². The maximum transverse stress at either end is q⊥ = Mw,Ed(L/2)/Iw = 10 × 10⁶ × 110/(9.93813 × 10⁶) = 110.68 N/mm². For the 90° fillet geometry, σ⊥ = τ⊥ = q⊥/sqrt(2) = 78.27 N/mm².

[p330] SS EN 1993-1-8, 4.5.3.2(6), Eq. 4.1 gives σeq = sqrt[78.27² + 3(78.27² + 81.17²)] = 210.40 N/mm² < fu/(βw γM2) = 410/(0.85 × 1.25) = 385.88 N/mm². The separate normal condition is 78.27 < 0.9 × 410/1.25 = 295.20 N/mm². Both pass, with utilization 0.545. At fixed e the proportional weld-group shear resistance is 200 × 385.88/210.40 = 366.81 kN > 200 kN.

[p331] The 5.6 mm throat exceeds 3 mm; each effective length 220 mm exceeds max(30, 6a) = 33.6 mm; 220/5.6 = 39.29 < 150 (4.5.1, 4.5.2 and 4.11). Effective lengths are already specified, so no repeat end deduction is made.

[p332] Supporting stiffener plate punching shear hierarchy

[p333] Apply the explicitly assigned hollow-section-wall idealization. The conservative hierarchy condition is tp ≤ tc fu,c/(fy,p γM2,member), from SCI P358, Section 5, Check 10, p. 128. SCI AD 422 clarifies that this plate-strength check uses the Part 1-1 material-rupture factor 1.10, not the Part 1-8 bolt/weld factor 1.25; this is consistent with the Singapore NA to Part 1-1, 6.1(1).

[p334] The thickness limit is tc fu,c/(fy,p γM2,member) = 10 × 410/(275 × 1.10) = 13.55 mm. Hence tp = 10.00 mm ≤ 13.55 mm; utilization 0.738. The prescribed hierarchy condition passes: the fin-plate yielding mechanism precedes the supporting wall punching mechanism within this idealization. Even the more conservative substitution 1.25 gives 11.93 mm > 10 mm, so the hierarchy conclusion is not sensitive to that distinction.

[p335] Conclusion

[p336] The two-line attachment weld passes the 200 kN shear with the 10 kN m eccentric moment. The specified supporting-plate hierarchy also passes. This is a mechanism-ordering assessment; it does not establish a complete tying-force capacity, wall plastification resistance or overall column resistance.

[p337] C123 Reversed moment bottom PPBW and web with two access cuts

[p338] Route and scope. Partition the moment elastically; obtain the bottom-flange tensile force; verify the fixed 4.2 mm PPBW with the expressly specified S275 consumable properties; then check gross and perforated local web shear after both 15 mm access cuts. The other flange weld and web bolt connection are outside this stated scope.

[p339] Use the same consistent 533 × 210 × 92 table as C114: h = 533.1, b = 209.3, tw = 10.1, tf = 15.6 mm and Iy = 552 × 10⁶ mm⁴ BCSA/SCI section tables, [source]. The rectangular web model gives hw = 501.9 mm, Iw = 106.412 × 10⁶ mm⁴, Mw = 100(106.412/552) = 19.278 kN m, Mf = 80.722 kN m, and flange force Ff,Ed = 80.722 × 10³/(533.1 − 15.6) = 155.985 kN. Bottom-flange tension follows the specified moment reversal. This retains the web moment rather than assigning all 100 kN m to the flanges [SS EN 1993-1-1, 5.4.2 and 6.2.1; elastic section equilibrium].

[p340] 1. Specified PPBW. Full effective length is b = 209.3 mm, a = 4.2 mm, throat area Aw = 879.06 mm². The achieved effective penetration is an assigned input; it is neither enlarged to the flange thickness nor reduced by an assumed preparation tolerance SS EN 1993-1-8, 4.7.2 and 4.5.2(3), [standard text].

[p341] The consumable is explicitly S275, so do not use the matching-S355 weld strength. Adopt the weaker assigned weld basis fu,w = 410 N/mm² and βw = 0.85, with γM2,joint = 1.25 [S275 product-strength basis; SS EN 1993-1-8, Table 4.1 and 4.5.3.2]. For the prescribed transverse loading, adopt the conventional fillet-equivalent throat model with θ = 45°; the orientation-independent verification below also passes:

[p342] fT,Ed = Ff,Ed/Aw = 155 985/879.06 = 177.446 N/mm².

[p343] σ⊥ = fT sin45° = 125.473 N/mm²; τ⊥ = fT cos45° = 125.473 N/mm²; τ∥ = 0.

[p344] √[σ⊥² + 3(τ⊥² + τ∥²)] = √2(177.446) = 250.946 N/mm²

[p345] < fu,w/(βwγM2) = 410/[0.85(1.25)] = 385.882 N/mm².

[p346] Also σ⊥ = 125.473 < 0.9fu,w/γM2 = 295.20 N/mm² [SS EN 1993-1-8, 4.5.3.2, equation (4.1)]. The equivalent transverse resistance is Aw fu,w/(√2 βwγM2) = 239.860 kN > 155.985 kN, utilisation 0.650.

[p347] As a check independent of the credited throat orientation, the simplified strength fvw,d = 410/[√3(0.85)(1.25)] = 222.789 N/mm² also exceeds 177.446 N/mm²; its resistance is 195.845 kN > 155.985 kN, utilisation 0.796 [4.5.3.3]. Thus the numerical result does not depend on obtaining the transverse directional enhancement.

[p348] The lower-grade consumable is an assigned undermatched-weld verification basis. The normal Eurocode consumable requirement in 4.2(2), which expects mechanical properties at least equal to the parent steel, is not demonstrated by an S275 label against S355 parent material. Consequently the assigned throat-strength check passes, but ordinary matching-consumable conformity cannot be claimed without the specified weld-metal properties and an accepted undermatched-weld procedure. A full-strength/full-penetration shortcut under 4.7.1 is inappropriate.

[p349] 2. Beam-web shear, both access cuts retained. The clear shear height is hs = h − 2tf − 2(15) = 533.1 − 31.2 − 30 = 471.9 mm. Gross local shear area Av = hs tw = 471.9(10.1) = 4766.19 mm²; five holes give Av,net = (471.9 − 5 × 22)10.1 = 3655.19 mm². Root and flange contributions are omitted conservatively.

[p350] Vpl,Rd = Av fy/(√3γM0) = 4766.19(355)/(√3 × 1000) = 976.875 kN > 100 kN [SS EN 1993-1-1, 6.2.6, equation (6.18)].

[p351] Vnet,Rd = Av,net fu/(√3γM2,member) = 3655.19(470)/(√3 × 1.10 × 1000) = 901.684 kN > 100 kN SCI P358 local beam-web net-shear check, with the Singapore member rupture factor; [generic design provisions]. Even the larger joint factor 1.25 gives 793.482 kN, still comfortably satisfactory.

[p352] Shear slenderness is hs/tw = 471.9/10.1 = 46.72. The usual unstiffened screening limit 72ε/η = 72√(235/355)/1.2 = 48.82 is greater, so a shear-buckling calculation is not triggered by this local gross web strip [SS EN 1993-1-1, 6.2.6(6); SS EN 1993-1-5, 5.1(2), conservative η = 1.2]. VEd/Vpl,Rd = 0.102 < 0.5, so no high-shear reduction of bending resistance is required [SS EN 1993-1-1, 6.2.8(2)]. Overall member design is not inferred from this local shear result.

[p353] Conclusion. The specified bottom PPBW passes the assigned weaker-consumable throat-strength model; formal matching-consumable conformity is unresolved for the explicitly undermatched detail. The local web shear section, including both access cuts and all five holes, passes.

[p354] C124 One sided joint with a single supplementary web plate

[p355] Route and fixed geometry qualification

[p356] Retain all supplied upstream component resistances. Check the supplementary plate's geometric eligibility, then calculate the changed web shear, tension and compression components, apply individual and group bolt-row constraints, the common shear/compression limits and the supplied 649 kNm beam limit. Check the specified supplementary-plate welds. No demand moment is invented.

[p357] The first-generation method is BS EN 1993-1-8 §§6.2.6–6.2.7 with UK NA and SCI P398 §2.5 Steps 1B, 2, 3, 4 and 6C. Use γM0 = γM1 = 1.0; weld γM2 = 1.25, βw = 0.85 [UK NAs; BS EN 1993-1-8 Table 4.1]. For the UC, the nominal product strength corresponding to its 20.5 mm flange is fy,c = 265 MPa; S275 supplementary plate t = 15 mm has fy,s = 275 MPa. fu = 410 MPa [BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1 NA.2.4; SCI P363 §5.2]. The supplemented-column resistance conservatively uses the column strength 265 MPa throughout; the fixed plate's higher nominal yield strength does not artificially raise the column-web component formula.

[p358] SCI P363 Tables B-8/B-9 give column h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7, clear toe-to-toe web depth d = 200.3 mm, A = 13600 mm². Tables B-4/B-5 give beam h = 533.1 and tf = 15.6 mm.

[p359] The plate meets the grade requirement and ts = 15 ≥ twc = 12.8 mm. Its breadth satisfies the slenderness upper limit bs = 200 < 40εts = 40√(235/265)(15) = 565.018 mm [BS EN 1993-1-8 §6.2.6.1(8), (11), (13)]. However, the exact standard toe-to-toe breadth is 200.3 mm, so the stated 200 mm plate alone is 0.3 mm short of that width. The specified infill weld may engage the root region, but neither a tolerance nor extra plate breadth may be invented. Its actual cross-section must meet the toe/fillet engagement condition [§6.2.6.1(9); SCI P398 Step 6C, Figure 2.21].

[p360] More materially, the length condition is not met by the supplied isolated-row effective widths. Take the beam top as y = 0, positive downward. Row 1 is y1 = −40 mm, row 2 = 60 mm, row 3 = 150 mm; the compression centroid is yc = 533.1 − 15.6/2 = 525.3 mm. Thus h1 = 565.3 mm, h2 = 465.3 mm and h3 = 375.3 mm. The row-1 effective tension zone extends to y = −40 − 233/2 = −156.5 mm, while the compression zone extends to y = 525.3 + 248/2 = 649.3 mm. The required overall envelope is 649.3 − (−156.5) = 805.8 mm, exceeding 725 mm by 80.8 mm [§6.2.6.1(10); SCI P398 Step 6C, Figure 2.20: end projections at least half the respective effective widths]. The isolated-row envelope suffices to establish the shortfall; no arbitrary distribution of the group width 422 mm is needed. No vertical positioning of a 725 mm plate can cover that envelope. Its actual vertical position is also unspecified.

[p361] Consequently, the following fully supplemented component calculation is a conditional nominal resistance, not an unqualified resistance for the fixed 725 mm plate. A conservative resistance which gives this plate no strength credit is also calculated below. This preserves the specified detail and exposes the unresolved engagement issue instead of resizing it.

[p362] Changed column web components conditional on full engagement

[p363] Column shear area Avc = A − 2bc tfc + (twc + 2rc)tfc = 13600 − 2(258.8)(20.5) + (12.8 + 25.4)(20.5) = 3772.30 mm² [BS EN 1993-1-1 §6.2.6(3)(a)]. The supplementary plate increment is bs twc, not bs ts: Av,eff = 3772.30 + 200(12.8) = 6332.30 mm² [BS EN 1993-1-8 §6.2.6.1(6)]. With εc = √(235/265) = 0.941697, d/twc = 200.3/12.8 = 15.648 < 69εc = 64.977; the panel formula applies [§6.2.6.1(1)].

[p364] Vwp,Rd = 0.9fy,c Av,eff/(√3γM0) = 0.9(265)(6332.30)/√3 = 871.945 kN [Eq. (6.7)]. For a one-sided joint, β = 1; the common tension sum therefore cannot exceed Vwp,Rd/β = 871.945 kN [Table 5.4; §6.2.7.2].

[p365] The prescribed infill longitudinal welds are interpreted as the SCI P398 Step 6C effectively-butt-welded detail. Subject to the engagement qualification above, tw,eff = 1.5twc = 19.2 mm in tension [BS EN 1993-1-8 §6.2.6.3(8), Eq. (6.17); SCI P398 Step 6C]. This credit requires the specified infill to achieve full plate engagement; a generic 15 mm leg fillet alone would not establish a 15 mm full-penetration throat. For transverse compression, tw,eff = 1.5twc = 19.2 mm [§6.2.6.2(6)]. The plate thickness 15 mm is not simply added to 12.8 mm in either formula.

[p366] For every supplied effective width b, use ω(b) = [1 + 1.3(b×19.2/6332.30)²]^−1/2 [Table 6.3, β = 1] and Ft,wc,Rd(b) = ω b(19.2)(265)/1000 kN [Eq. (6.15)].

[p368] For compression b = 248 mm gives ωc = [1 + 1.3(248×19.2/6332.30)²]^−1/2 = 0.759175. The prescribed kwc = 1.0 is retained. λ̄p = 0.932√[248×200.3×265/(210000×19.2²)] = 0.3843 < 0.72, so ρ = 1.0 [Eqs. (6.13a), (6.13c)]. Fc,wc,Rd = min[ωc kwc b tw,eff fy/γM0, ωc kwcρb tw,eff fy/γM1] = 0.759175(248)(19.2)(265)/1000 = 957.946 kN [Eq. (6.9)].

[p369] The supplied beam limit gives Fc,fb,Rd = Mb,Rd/(hb − tfb) = 649/0.5175 = 1254.106 kN [BS EN 1993-1-8 §6.2.6.7, Eq. (6.21)]. Therefore the common force cap is min(871.945,957.946,1254.106) = 871.945 kN, governed by web-panel shear.

[p370] Bolt row assembly and conditional nominal moment resistance

[p371] Work from the furthest row toward the compression centre and enforce all supplied group constraints [BS EN 1993-1-8 §6.2.7.2; SCI P398 Step 4]. No absent/N/A group resistance is invented.

[p372] Row 1: F1 = min(column flange 398, end plate 377, changed web 923.239) = 377 kN.

[p373] Row 2: the individual limit is min(398,406,675,946.671) = 398 kN. Group 1+2 limits the additional force to min(697,1109.660) − 377 = 320 kN. Hence F2 = 320 kN.

[p374] Before the common cap, row 3 is limited to:

[p375] individual min(398,406,675,946.671) = 398 kN;

[p376] group 1+2+3: min(988,1213.949) − 377 − 320 = 291 kN;

[p377] group 2+3: min(691,812,1052,1096.374) − 320 = 371 kN.

[p378] Thus F3,pre = min(398,291,371) = 291 kN. The common web-panel cap reduces this to F3 = 871.945 − 377 − 320 = 174.945 kN. All resulting groups comply: F1+F2 = 697 kN; F2+F3 = 494.945 < 691 kN; F1+F2+F3 = 871.945 < 988 kN and < 957.946 kN compression. Row 4 is in compression and is excluded from the tension sum as instructed.

[p379] Mj,Rd,nom = ΣFrhr = 377(0.5653) + 320(0.4653) + 174.945(0.3753) = 427.671 kNm [§6.2.7.2, Eq. (6.25)]. This is below the supplied beam resistance 649 kNm. Row 1 is also below 1.9 times the resistance of one M24 tension bolt: 1.9[0.9×800×353/1.25]/1000 = 386.323 kN, so the additional elastic row-force restriction of §6.2.7.2(9) is not activated by a row exceeding that threshold. Supplied upstream row capacities already include the associated bolts and T-stub action; they are retained rather than recalculated.

[p380] Supplied supplementary plate weld detail

[p381] For the 15 mm fillet-leg portions, a = 15/√2 = 10.607 mm [BS EN 1993-1-8 §4.5.2]. The simplified weld strength is fvw,d = fu/(√3βwγM2) = 410/(√3×0.85×1.25) = 222.789 MPa [§4.5.3.3, Eq. (4.4)]. The notional shear allocated to the added effective web area is ΔV = 0.9fy,c(bs twc)/√3 = 0.9(265)(200×12.8)/√3 = 352.507 kN. Allowing the conservative start/end deduction gives Leff = 200 − 2a = 178.787 mm [§4.5.1]. A single short horizontal weld resistance is Fw,Rd = aLeff fvw,d = 10.607(178.787)(222.789)/1000 = 422.480 kN > 352.507 kN: pass. Its stress is 352507/(178.787×10.607) = 185.890 MPa < 222.789 MPa. The other horizontal edge is not added to this resistance; each end transfer is checked separately.

[p382] For a conservative force-transfer test at a vertical infill edge, use the actual-area elastic share ts/(twc + ts) = 15/(12.8 + 15) = 0.539568, giving Fs = 0.539568(871.945) = 470.474 kN. This exceeds the one-third allocation implicit in the credited component thickness 1.5twc and provides a stronger weld test. Take that complete compression-zone plate force over Lc = 248 mm on one edge, q⊥ = 470474/248 = 1897.073 N/mm, and the entire additional panel shear on the same edge, q∥ = 352507/725 = 486.216 N/mm. Even treating this infill as a 10.607 mm fillet for strength, σ⊥ = τ⊥ = q⊥/(√2a) = 126.472 MPa and τ∥ = q∥/a = 45.841 MPa. Therefore √[σ⊥² + 3(τ⊥² + τ∥²)] = 265.112 MPa < fu/(βwγM2) = 385.882 MPa and σ⊥ = 126.472 < 0.9fu/γM2 = 295.2 MPa [§4.5.3.2, Eq. (4.1)]. The row-1 local transverse plate share 377(0.539568) = 203.417 kN over 233 mm is less onerous than this compression-zone envelope. The leg sizes therefore have adequate nominal strength for the credited plate forces; this does not cure the plate coverage deficiency or establish full penetration from a leg-size label.

[p383] Conservative resistance without supplementary plate strength credit

[p384] A defensible lower-bound component assessment retains the supplied upstream flange/end-plate/beam-web values but uses the original web alone. Avc = 3772.30 mm² and tw = 12.8 mm give Vwp,Rd = 0.9(265)(3772.30)/√3 = 519.438 kN [Eq. (6.7)]. With the same supplied widths and ω = [1 + 1.3(b×12.8/3772.30)²]^−1/2, the web tension resistances for rows/groups 1, 2, 3, 1+2, 1+2+3, 2+3 are respectively 587.035, 600.541, 600.541, 691.813, 747.658 and 684.553 kN [Table 6.3; Eq. (6.15)]. Compression has ω = 0.721582, λ̄p = 0.5765 < 0.72 and Fc,wc,Rd = 0.721582(248)(12.8)(265)/1000 = 607.006 kN [Eq. (6.9)]. Panel shear remains the common cap.

[p385] The feasible force allocation is F1 = 377 kN, F2 = 519.438 − 377 = 142.438 kN, F3 = 0. It meets both the individual and all group constraints, including the reduced web group values. Thus Mj,Rd,lower = 377(0.5653) + 142.438(0.4653) = 279.395 kNm [Eq. (6.25)]. This is a conservative resistance within the supplied component model, without relying on the inadequately defined supplementary-plate engagement.

[p386] Conclusion: the fully engaged supplemented model gives 427.671 kNm, governed by column-web panel shear, and the specified weld leg sizes have adequate nominal strength. The fixed 725 mm plate cannot satisfy the 805.8 mm isolated-row-to-compression effective-zone coverage derived above; the exact 200 mm breadth is also 0.3 mm below the tabulated toe spacing before considering infill engagement. Accordingly, 427.671 kNm cannot be certified for the fixed detail from the information provided. The original-web model supports a conservative 279.395 kNm component resistance. The actual enhanced resistance requires a justified limited-effective-zone model and plate position/engagement details; no design demand is supplied, so no demand/capacity verdict is given.

[p387] Sources for these three calculations

[p388] BS EN 1993-1-8:2005, incorporating first-generation corrigenda, normative joint equations and tables: https://www.phd.eng.br/wp-content/uploads/2015/12/en.1993.1.8.2005-1.pdf . An alternative searchable normative text is https://studylib.net/doc/26148084/bs-en-1993-1-8-2005 .

[p389] SCI P363, Steel Building Design Data, 2015 reprint, section-property tables B-4/B-5 and B-8/B-9, explanatory notes §5.1–5.2 and bolt tables: https://steelconstruction.info/upload/Wiki-Files/b/b7/SCI_P363.pdf .

[p390] SCI P398, Joints in Steel Construction Moment Resisting Joints to Eurocode 3, generic §2.5 Steps 6A–6C, printed pp.29–34, and §3 splice design guidance: https://www.steelconstruction.info/images/5/5d/SCI_P398.pdf . Only normative rules, standard property tables and the generic design guidance form the calculation basis; no case-specific worked solution is used.


Table 1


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


Table 2


Quantity | ULS | SLS

Axial compression in each flange, Nf | 42.311 kN | 28.207 kN

Axial compression in web, Nw | 65.378 kN | 43.585 kN

Moment carried by flange pair, Mf | 159.363 kNm | 105.976 kNm

Moment retained in web, Mw | 40.637 kNm | 27.024 kNm

Flange force from moment, FM | 361.613 kN | 240.473 kN

Tension flange resultant, FM − Nf | 319.302 kN | 212.266 kN

Compression flange resultant, FM + Nf | 403.925 kN | 268.680 kN


Table 3


Connected material | αb | k1 | Numerical bearing resistance | Demand and result

Flange cover, t = 12 | 0.9091 | 2.1182 | 2.1182×0.9091×410×20×12/1.25 = 151.585 kN | 67.321 < 151.585; pass

Beam flange, t = 12.7 | 0.9091 | 2.5 | 189.345 kN | 67.321 < 189.345; pass

Each web cover, horizontal or vertical component | 50/66 = 0.7576 | 2.5 | 2.5×0.7576×410×20×10/1.25 = 124.242 kN | Each plate carries half; 63.585 < 124.242; pass

Parent web, horizontal or vertical component | 1.0 | 2.5 | 2.5×1×410×20×8.5/1.25 = 139.400 kN | Even Rmax = 127.169 < 139.400; pass


Table 4


Action | Substitution | Result

Horizontal component | 28.778 × 10⁶ × 160/(144 000 × 1000) | 31.975 kN

Vertical component | 100/10 + 28.778 × 10⁶ × 40/(144 000 × 1000) | 17.994 kN

Resultant | √(31.975² + 17.994²) | 36.690 kN/bolt

Lower-flange bolt action | 155.985/8 | 19.498 kN/bolt


Table 5


Part and direction | End-distance coefficient | Resistance per end bolt

Beam web, horizontal, t = 10.1 | αb = 50/66 = 0.758 | 2.5(0.758)(470)(20)(10.1)/1.25 = 143.85 kN

Web plate, horizontal, t = 12 | αb = 50/66 = 0.758 | 170.91 kN

Web plate, vertical, t = 12 | αb = 60/66 = 0.909 | 205.09 kN

Beam web, vertical, conservative e1 = 60, t = 10.1 | αb = 0.909 | 172.62 kN

Beam lower flange, t = 15.6 | αb = 50/66 = 0.758 | 222.18 kN

Lower-flange cover, t = 16 | αb = 50/66 = 0.758 | 227.88 kN


Table 6


Part | A; Anet (mm²) | Gross yield | Net plastic | Net rupture

Beam flange | 209.3(15.6) = 3265.08; (209.3 − 44)(15.6) = 2578.68 | 1159.10 kN | 915.43 kN | 0.9(2578.68)(470)/1.10 = 991.62 kN

16 mm cover | 3348.80; 2644.80 | 1188.82 kN | 938.90 kN | 1017.05 kN


Table 7


Section | Gross area | Net area | Vpl,Rd | Vnet,Rd

440 × 12 web plate | 5280 mm² | (440 − 5 × 22)12 = 3960 mm² | 1082.19 kN | 859.65 kN (976.88 kN)

Beam web, upper 15 mm access cut | (501.9 − 15)10.1 = 4917.69 mm² | (486.9 − 110)10.1 = 3806.69 mm² | 1007.93 kN | 826.37 kN (939.06 kN)


Table 8


Outer/inner fusion angles | Effective outer/inner lengths | Σa leff

60° / 120° | 135.579 / 114.400 mm | 1746.15 mm²

120° / 60° | 142.900 / 107.079 mm | 1641.84 mm²


Table 9


Governing moment sign | Location | qx | qy | Resultant q

+M | (169.1, 0) mm | 470.208 N/mm | 365.111 N/mm | 595.317 N/mm

−M | (8, 444.3) mm | 470.208 N/mm | 233.873 N/mm | 525.160 N/mm


Table 10


Row or group | b (mm), supplied | ω | Changed web tension resistance (kN)

1 | 233 | 0.778774 | 0.778774×233×19.2×265/1000 = 923.239

2 | 243 | 0.765677 | 946.671

3 | 243 | 0.765677 | 946.671

1+2 | 332 | 0.656908 | 1109.660

1+2+3 | 422 | 0.565380 | 1213.949

2+3 | 323 | 0.667128 | 1096.374