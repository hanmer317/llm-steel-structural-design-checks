[p1] Eurocode steel design verifications — Batch 4 (C052–C065)

[p2] Oct 17, 2026 · @hanmo

[p3] Batch 4 of 5 covers C052, C054, C057, C058, C059, C061, C062, C063, C064 and C065, in case-ID order across ACC_24 and ACC_26. The batch covers columns in simple construction, beams in torsion (SCI P385 approach), sway stability, and high-strength steel members, all verified to BS EN 1993 with the UK National Annexes.

[p4] Results at a glance

[p5] Key judgements that affect the results:

[p6] C063. The 160 mm plate is wider than the 120 mm SHS, so it must pass through slots in two SHS walls. The net section at the end of the slot then governs and fails. Remedies are given in that case.

[p7] C058, C059 and C061. The SCI P385 (Lindner) bending–torsion interaction is used with the elastic bimoment resistance, which is conservative.

[p8] C065. NEd is taken for the column length between the two beam levels.

[p9] C064. The S690 strengths are taken from BS EN 1993-1-12, and curve a0 from the S460 row of Table 6.2.

[p10] C052 — 150×150×5 SHS column in simple construction, S355, A–B = 3.5 m (ACC_26)

[p11] Result. The 150×150×5 SHS is adequate between A and B. The simplified interaction for simple construction gives 0.57 + 0.21 + 0.04 = 0.81 ≤ 1.0. The full Annex B check gives 0.74.

[p12] Verification route

[p13] Simple construction as defined in Access Steel SN020: beam reactions applied 100 mm from the column face (NCCI SN005). Nominal moments act at B only, because the base A is nominally pinned.

[p14] Distribution of the moments at B between the column lengths above and below. They are split equally when the stiffness ratio is ≤ 1.5 (SN005).

[p15] Resistances: Nb,Rd (6.3.1, hot-finished curve a) and Mc,Rd = Wpl·fy. A closed SHS is not susceptible to LTB, so Mb,Rd = Mc,Rd.

[p16] Simplified interaction for columns in simple construction (NCCI SN048b), with Annex B (6.3.3) as an independent check. Cross-section check by 6.2.9.1.

[p17] Engineering interpretation

[p18] Beams 1 and 3 bear on opposite faces along the y–y line, so their reactions cause a net moment about z–z. Beam 2 bears on a face along the z–z line, so its reaction causes a moment about y–y. For an SHS the eccentricity is b/2 + 100 = 175 mm on every face.

[p19] Floors restrain the column in both directions, with no intermediate restraint: Lcr,y = Lcr,z = 3500 mm for A–B.

[p20] The same section continues above B (3.0 m), so the stiffness ratio is (EI/3.0)/(EI/3.5) = 1.17 ≤ 1.5 and the moments at B are shared equally.

[p21] The SN048b expression was developed for H-sections. Its factor 1.5 on the minor-axis term is kept here, which is conservative for an SHS.

[p22] Design data

[p23] 1. Axial force and nominal moments

[p24] N_{Ed} = N_{1,Ed} + F_{1,Ed} + F_{2,Ed} + F_{3,Ed} = 165 + 95 + 130 + 80 = 470\ \text{kN}

[p26] e = \frac{b}{2} + 100 = 175\ \text{mm}: \quad M_{y,B} = F_{2,Ed}e = 130(0.175) = 22.75\ \text{kNm}, \quad M_{z,B} = (F_{1,Ed} - F_{3,Ed})e = 15(0.175) = 2.63\ \text{kNm}

[p27] Shared equally (stiffness ratio 1.17 ≤ 1.5), the moments in A–B are My,Ed = 11.38 kNm and Mz,Ed = 1.31 kNm at B, falling to zero at A.

[p28] 2. Resistances

[p29] \bar{\lambda} = \frac{3500}{59.0(76.4)} = 0.776, \quad \Phi = 0.861, \quad \chi = 0.809\ (\text{curve a}), \quad N_{b,Rd} = 0.809(2873)(355) = 825.4\ \text{kN}

[p31] M_{c,y,Rd} = M_{c,z,Rd} = W_{pl}f_y = 156 \times 10^3(355) = 55.3\ \text{kNm} = M_{b,Rd}\ (\chi_{LT} = 1.0)

[p32] 3. Simplified interaction (NCCI SN048b)

[p33] \frac{N_{Ed}}{N_{b,Rd}} + \frac{M_{y,Ed}}{M_{b,Rd}} + 1.5\frac{M_{z,Ed}}{M_{z,Rd}} = \frac{470}{825.4} + \frac{11.38}{55.3} + 1.5\frac{1.31}{55.3} = 0.569 + 0.206 + 0.036 = 0.81 \leq 1.0

[p34] 4. Cross-checks

[p35] Annex B (Table B.1, RHS, Class 2): Cmy = Cmz = 0.6 (ψ = 0), ny = nz = 0.569, kyy = kzz = 0.6[1 + 0.576(0.569)] = 0.797, kyz = kzy = 0.478. Eq. (6.61): 0.569 + 0.797(0.206) + 0.478(0.024) = 0.745. Eq. (6.62): 0.687.

[p36] Cross-section at B (6.2.9.1(5)): n = 470/1020 = 0.461 and MN,Rd = 55.3(1 − 0.461)/(1 − 0.5 × 0.478) = 39.2 kNm. Eq. (6.41) with α = β = 2.18 gives (11.38/39.2)^2.18 + (1.31/39.2)^2.18 = 0.07.

[p37] Conclusions

[p38] The 150×150×5 SHS is adequate for the 3.5 m length A–B. The equal moment split (stiffness ratio 1.17) puts half of the 22.75 kNm nominal moment from beam 2 into this length. Axial buckling (0.57) remains the dominant term.

[p39] C054 — 250×150×8.0 RHS edge beam in bending and torsion, S355, L = 6 m (ACC_26)

[p40] Result. The RHS is adequate. Bending governs at 0.26. Torsion uses only 3% of the St Venant resistance, and the shear–torsion interaction is 0.04. Lateral–torsional buckling does not need to be considered (λ̄LT = 0.28). The permanent-load deflection is 13.0 mm (span/462).

[p41] Verification route

[p42] ULS actions by BS EN 1990 Expression (6.10b), as prescribed.

[p43] Section classification (Table 5.2) and bending resistance at mid-span (6.2.5).

[p44] Lateral–torsional buckling of the unrestrained span (6.3.2.2, 6.3.2.3).

[p45] Torsion at the supports. For a closed section warping is neglected (6.2.7(7)), so the torque is resisted by St Venant torsion. Resistance check by 6.2.7(1); combined shear and torsion by Eq. (6.28).

[p46] SLS deflection and twist under characteristic loads, for information.

[p47] Engineering interpretation

[p48] The brickwork load acts 172 mm from the centroid, which is also the shear centre of the doubly symmetric RHS. It produces a uniformly distributed torque. The blockwork is centred on the RHS and the self-weight acts at the centroid, so neither produces torsion.

[p49] The beam is simply supported in bending. The end connections prevent twist, so each support resists half the total torque. The torque is largest at the supports and zero at mid-span, while the moment is largest at mid-span. The critical combinations are therefore shear with torsion at the supports and bending at mid-span.

[p50] No lateral restraint is credited to the masonry.

[p51] Expression (6.10a) is not assessed, as instructed.

[p52] The projecting brickwork support at the bottom of the RHS and the end-plate connection are not designed here, because no dimensions are given. The connection must transmit VEd = 31.0 kN together with TEd = 3.10 kNm.

[p53] Design data

[p54] 1. Design actions (BS EN 1990 Eq. 6.10b)

[p55] \xi\gamma_G = 0.925 \times 1.35 = 1.25 \quad (\text{UK NA to BS EN 1990, Table NA.A1.2(B)})

[p57] w_{Ed} = 1.25(4.8 + 3.0 + 0.47) = 10.34\ \text{kN/m}, \qquad t_{Ed} = 1.25(4.8)(0.172) = 1.032\ \text{kNm/m}

[p59] M_{y,Ed} = \frac{w_{Ed}L^2}{8} = \frac{10.34(6.0)^2}{8} = 46.5\ \text{kNm}, \quad V_{Ed} = \frac{w_{Ed}L}{2} = 31.0\ \text{kN}, \quad T_{Ed} = \frac{t_{Ed}L}{2} = 3.10\ \text{kNm}

[p60] 2. Classification and bending

[p61] ε = √(235/355) = 0.814. With c = b − 3t and c = h − 3t for hot-finished hollow sections:

[p62] Flange: c/t = 126/8 = 15.75 ≤ 33ε = 26.8, Class 1.

[p63] Web: c/t = 226/8 = 28.25 ≤ 72ε = 58.6, Class 1.

[p64] M_{c,Rd} = \frac{W_{pl,y}f_y}{\gamma_{M0}} = 501 \times 10^3(355) = 177.7\ \text{kNm}, \qquad \frac{M_{y,Ed}}{M_{c,Rd}} = \frac{46.5}{177.7} = 0.26

[p65] 3. Lateral–torsional buckling

[p66] For a closed section the warping term is negligible:

[p67] M_{cr} = \frac{\pi}{L}\sqrt{EI_zGI_t} = \frac{\pi}{6000}\sqrt{(210\,000)(2298 \times 10^4)(81\,000)(5021 \times 10^4)} = 2320\ \text{kNm}

[p69] \bar{\lambda}_{LT} = \sqrt{\frac{177.7}{2320}} = 0.28 \leq \bar{\lambda}_{LT,0} = 0.4 \;\Rightarrow\; \chi_{LT} = 1.0 \quad (6.3.2.3(2),\ \text{UK NA NA.2.17})

[p70] Also MEd/Mcr = 46.5/2320 = 0.02 ≤ λ̄LT,0² = 0.16, so LTB effects may be ignored (6.3.2.2(4)).

[p71] 4. Shear and torsion at the supports

[p72] Shear area for an RHS loaded parallel to its depth (6.2.6(3)(f)):

[p73] A_v = \frac{Ah}{b + h} = \frac{6075(250)}{400} = 3797\ \text{mm}^2, \qquad V_{pl,Rd} = \frac{3797(355)}{\sqrt{3}} = 778.2\ \text{kN}

[p74] St Venant torsion (6.2.7(7), so warping is neglected):

[p75] \tau_{t,Ed} = \frac{T_{Ed}}{W_t} = \frac{3.096 \times 10^6}{505.6 \times 10^3} = 6.12\ \text{N/mm}^2 \quad \left(\text{Bredt check: } \frac{T_{Ed}}{2A_m t} = \frac{3.096 \times 10^6}{2(34\,278)(8)} = 5.64\ \text{N/mm}^2\right)

[p77] T_{Rd} = \frac{W_t f_y}{\sqrt{3}\,\gamma_{M0}} = \frac{505.6 \times 10^3(355)}{\sqrt{3}} = 103.6\ \text{kNm}, \qquad \frac{T_{Ed}}{T_{Rd}} = \frac{3.10}{103.6} = 0.03 \quad \text{Eq. (6.23)}

[p78] Combined shear and torsion for a structural hollow section, Eq. (6.28):

[p79] V_{pl,T,Rd} = \left[1 - \frac{\tau_{t,Ed}}{f_y/(\sqrt{3}\gamma_{M0})}\right]V_{pl,Rd} = \left[1 - \frac{6.12}{205.0}\right]778.2 = 755.0\ \text{kN}, \qquad \frac{V_{Ed}}{V_{pl,T,Rd}} = \frac{31.0}{755.0} = 0.04

[p80] VEd < 0.5Vpl,T,Rd, so the bending resistance is not reduced (6.2.8(2), (4)). At an intermediate section, for example x = L/4 (MEd = 34.9 kNm, TEd = 1.55 kNm), the elastic criterion (6.1) gives √(85.3² + 3 × 3.1²) = 85.5 N/mm² ≤ 355 N/mm². The interaction of torsion with bending is therefore negligible along the whole span.

[p81] 5. Serviceability (characteristic loads, for information)

[p82] \delta = \frac{5w_kL^4}{384EI_y} = \frac{5(8.27)(6000)^4}{384(210\,000)(5111 \times 10^4)} = 13.0\ \text{mm} = \frac{L}{462}

[p84] \phi_{max} = \frac{t_kL^2}{8GI_t} = \frac{(4.8 \times 0.172 \times 10^3)(6000)^2}{8(81\,000)(5021 \times 10^4)} = 9.1 \times 10^{-4}\ \text{rad} = 0.05^{\circ}

[p85] The UK NA (NA.2.23) gives deflection limits for variable actions only. For information, 13.0 mm is less than span/360 = 16.7 mm. Most of this deflection occurs while the masonry is being built.

[p86] Conclusions

[p87] The 250×150×8.0 RHS in S355 is adequate as an edge beam. Its closed section carries the 3.10 kNm support torque at very low stress (6 N/mm²) and twists by only 0.05°. This confirms that an RHS is the right choice for an eccentrically loaded, laterally unrestrained edge beam.

[p88] C057 — Sensitivity of a four-storey braced building to second-order effects (ACC_24)

[p89] Result. The minimum storey value is αcr = 31.8, in the second storey. This exceeds 10, so the bracing system is not sensitive to second-order (sway) effects and first-order elastic analysis is adequate (BS EN 1993-1-1 5.2.1(3)). The equivalent horizontal forces must still be included in the bracing design, because HEd < 0.15VEd below roof level.

[p90] Verification route

[p91] ULS combination with wind leading: BS EN 1990 Expression (6.10b) with the UK NA factors.

[p92] Wind force per level, from tributary façade heights. Each of the two gable braced bays takes half.

[p93] Equivalent horizontal forces for frame imperfection (5.3.2(3) and (7)): φ = 1/200 of the design vertical load per level. Each braced bay takes half.

[p94] Storey shear HEd and storey vertical load VEd for one braced bay.

[p95] αcr per storey by Eq. (5.2), using the given storey sways, and comparison with the criterion αcr ≥ 10 of Eq. (5.1).

[p96] Engineering interpretation

[p97] Wind pressure is taken as uniform over the 18.5 m height, so Fw/H = 925/18.5 = 50 kN per metre height. Each level receives the wind on half the storey above and half the storey below. The share on the lower half of the ground storey (2.5 m, 125 kN) goes straight to the foundation and causes no frame shear.

[p98] The plan is 48 m × 14 m = 672 m² per level, for the roof and three suspended floors. The ground-floor slab bears on the ground. No separate cladding or column self-weight is given, so none is added.

[p99] Accompanying actions: office imposed load has ψ₀ = 0.7 and snow has ψ₀ = 0.5 (UK NA to BS EN 1990 Table NA.A1.1).

[p100] Each braced bay stabilises half the building. Its VEd is therefore half the total design vertical load, including the gravity load on the leaning columns.

[p101] The given computer deflections are taken as the first-order sways of one braced bay under the same design horizontal forces (wind plus EHF) used for HEd. Eq. (5.2) is applied storey by storey, as in UK practice for braced frames. Axial forces in the floor beams of the bracing system are assumed not significant (5.2.1(4)B, Note 2B).

[p102] αh = αm = 1.0, as instructed. This is conservative compared with αh = 2/√h ≥ 2/3 and αm < 1 from 5.3.2(3).

[p103] Design data

[p104] 1. Design vertical loads and EHF per level

[p105] \text{Roof: } 1.25(0.90) + 1.5(0.5)(0.60) = 1.575\ \text{kN/m}^2 \;\Rightarrow\; 1.575(672) = 1058.4\ \text{kN}

[p107] \text{Floor: } 1.25(3.70) + 1.5(0.7)(3.30) = 8.09\ \text{kN/m}^2 \;\Rightarrow\; 8.09(672) = 5436.5\ \text{kN}

[p109] \text{EHF (whole building)} = \frac{V_{level}}{200}: \quad \text{roof } 5.29\ \text{kN}, \quad \text{each floor } 27.18\ \text{kN}

[p110] 2. Design wind force per level

[p111] F_{w,Ed,i} = \gamma_Q \frac{F_w}{H}h_{trib,i} = 1.5(50)h_{trib,i}: \quad \text{roof } (2.25\ \text{m}) = 168.8\ \text{kN}, \quad \text{3rd, 2nd } (4.5\ \text{m}) = 337.5\ \text{kN}, \quad \text{1st } (4.75\ \text{m}) = 356.3\ \text{kN}

[p112] 3. Forces on one braced bay (half of the building)

[p113] 4. αcr per storey, Eq. (5.2)

[p114] \alpha_{cr} = \left(\frac{H_{Ed}}{V_{Ed}}\right)\left(\frac{h}{\delta_{H,Ed}}\right)

[p115] HEd and VEd are the cumulative totals at the bottom of each storey.

[p116] For example, storey 2: αcr = (451.70/5965.7)(4500/10.7) = 0.0757 × 420.6 = 31.8.

[p117] 5. Assessment

[p118] αcr,min = 31.8 ≥ 10, so first-order elastic analysis may be used (5.2.1(3), Eq. (5.1)). No amplification of the horizontal forces is required (5.2.2).

[p119] HEd/VEd is 0.074 to 0.083 below roof level, which is less than 0.15. The sway imperfection therefore cannot be disregarded (5.3.2(4)B), and the EHF must be carried by the bracing together with the wind. Only the top storey (0.164) would meet the 0.15 exemption.

[p120] The minimum, 31.8, gives a margin of more than three on the threshold. The conclusion is therefore not sensitive to the simplifying assumptions above, such as uniform wind pressure, no added cladding or column weight, and αh = αm = 1.0.

[p121] Conclusions

[p122] The end-gable bracing gives a stiff system: αcr ≥ 31.8 in every storey. Second-order effects may be neglected, so the bracing members and connections can be designed from a first-order analysis. Per braced bay, that analysis uses the ULS wind (600 kN) plus EHF (43.4 kN), with a base shear of 643.4 kN.

[p123] C058 — 254×254×73 UKC beam with an eccentric mid-span load: bending and warping torsion, S275 (ACC_26)

[p124] Result. The 254×254×73 UKC is adequate at ULS.

[p125] The governing check is the elastic cross-section stress at mid-span: 113.4 + 137.7 = 251.1 N/mm² against 275 N/mm² (0.91).

[p126] The bending–torsion buckling interaction is 0.71.

[p127] At SLS the mid-span twist is 2.2°. This is at the level where twist normally needs the designer's attention (see 6).

[p128] Verification route

[p129] ULS actions. Permanent actions only, so BS EN 1990 Expression (6.10a) governs: γG = 1.35 (UK NA Table NA.A1.2(B)).

[p130] Classification (Table 5.2), bending (6.2.5, including the flange hole by 6.2.5(4)) and shear (6.2.6).

[p131] Warping-torsion analysis for a concentrated torque, with ends that prevent twist but are free to warp. This uses the closed-form solutions of torsion theory, as presented in SCI P385. It gives the bimoment, the St Venant and warping torques, and the twist.

[p132] Cross-section check by the elastic criterion (6.2.1(5), Eq. 6.1): σb + σw at mid-span; shear with torsion at the supports, Eq. (6.26).

[p133] LTB resistance (NCCI SN003 Mcr; 6.3.2.3 with UK NA NA.2.17 and NA.2.18). Buckling interaction for bending plus torsion from SCI P385, after Lindner.

[p134] SLS twist and vertical deflection.

[p135] Engineering interpretation

[p136] The load hangs from a tension rod through the bottom flange, 75 mm from the web centreline. It applies a torque F·e about the shear centre, which is at the web centreline of the doubly symmetric section.

[p137] The load acts below the shear centre, which is stabilising for LTB. This benefit is conservatively ignored (zg = 0).

[p138] The end plates restrain twist but are taken as free to warp, as stated: φ = φ″ = 0 at both ends.

[p139] The beam self-weight acts at the shear centre and produces no torque.

[p140] The bending and warping normal stresses are largest together at mid-span, at the flange tips. The warping shear stresses are zero there.

[p141] The interaction uses the elastic bimoment resistance, Bw,Rk = fy·Iw/ωn,max. This is conservative and consistent with the elastic torsion analysis. The plastic value is given for comparison.

[p142] Design data

[p143] 1. Design actions

[p144] F_{Ed} = 1.35(74) = 99.9\ \text{kN}, \quad w_{Ed} = 1.35(0.716) = 0.967\ \text{kN/m}, \quad T_{Ed} = F_{Ed}e = 99.9(0.075) = 7.49\ \text{kNm}

[p146] M_{y,Ed} = \frac{F_{Ed}L}{4} + \frac{w_{Ed}L^2}{8} = 99.9 + 1.93 = 101.8\ \text{kNm}, \qquad V_{Ed} = \frac{99.9}{2} + 0.967(2) = 51.9\ \text{kN}

[p147] 2. Classification, bending and shear

[p148] ε = 0.924. Flange c/tf = 110.3/14.2 = 7.77 ≤ 9ε = 8.32, so Class 1. Web c/tw = 200.3/8.6 = 23.3 ≤ 72ε = 66.6, so Class 1.

[p149] Mc,Rd = Wpl,y fy = 992 × 10³ × 275 = 272.8 kNm, giving 101.8/272.8 = 0.37.

[p150] Hole of 27 mm in the tension flange (6.2.5(4)). Af,net 0.9fu/γM2 = 0.9(227.6 × 14.2)(410)/1.1 = 1084 kN ≥ Af fy/γM0 = 994 kN, so the hole may be ignored.

[p151] Av = A − 2btf + (tw + 2r)tf = 2562 mm² ≥ ηhwtw = 1941 mm². Vpl,Rd = 2562(275)/√3 = 406.8 kN, and hw/tw = 26.2 < 72ε, so shear buckling need not be checked.

[p152] 3. Warping-torsion analysis

[p153] a = \sqrt{\frac{EI_w}{GI_t}} = \sqrt{\frac{210\,000(0.562 \times 10^{12})}{81\,000(57.6 \times 10^4)}} = 1590\ \text{mm}, \qquad \frac{L}{2a} = \frac{4000}{2(1590)} = 1.257

[p154] Concentrated torque at mid-span, with ends pinned for torsion:

[p155] B_{Ed} = \frac{T_{Ed}\,a}{2}\tanh\frac{L}{2a} = \frac{7.49(1.590)}{2}(0.850) = 5.07\ \text{kNm}^2 \quad (\text{mid-span})

[p157] T_{t,Ed}(0) = \frac{T_{Ed}}{2}\left[1 - \frac{1}{\cosh(L/2a)}\right] = 1.78\ \text{kNm}, \qquad T_{w,Ed}(0) = \frac{T_{Ed}}{2\cosh(L/2a)} = 1.97\ \text{kNm} \quad (\text{supports})

[p158] Warping normal stress at the flange tips, with hs = h − tf = 239.9 mm:

[p159] \omega_{n,max} = \frac{h_s b}{4} = \frac{239.9(254.6)}{4} = 15\,270\ \text{mm}^2, \qquad \sigma_{w,Ed} = \frac{B_{Ed}\,\omega_{n,max}}{I_w} = \frac{5.07 \times 10^9(15\,270)}{0.562 \times 10^{12}} = 137.7\ \text{N/mm}^2

[p160] 4. Cross-section checks

[p161] At mid-span, flange tip, elastic criterion (6.1):

[p162] \sigma_{x,Ed} = \frac{M_{y,Ed}}{W_{el,y}} + \sigma_{w,Ed} = \frac{101.8 \times 10^6}{898 \times 10^3} + 137.7 = 113.4 + 137.7 = 251.1\ \text{N/mm}^2 \leq f_y/\gamma_{M0} = 275 \quad (0.91)

[p163] At the supports, stresses from St Venant torsion and from warping shear:

[p164] \tau_{t,w} = \frac{T_t t_w}{I_t} = \frac{1.78 \times 10^6(8.6)}{57.6 \times 10^4} = 26.5\ \text{N/mm}^2, \quad \tau_{t,f} = 43.8\ \text{N/mm}^2, \quad \tau_{w,f} = \frac{1.5\,T_w/h_s}{bt_f} = 3.4\ \text{N/mm}^2

[p166] V_{pl,T,Rd} = \sqrt{1 - \frac{\tau_{t,Ed}}{1.25(f_y/\sqrt{3})/\gamma_{M0}}}\;V_{pl,Rd} = \sqrt{1 - \frac{26.5}{198.5}}\,(406.8) = 378.7\ \text{kN} \geq 51.9\ \text{kN} \quad (0.14,\ \text{Eq. 6.26})

[p167] 5. Buckling resistance: LTB with torsion

[p168] NCCI SN003, central point load: C1 = 1.348, zg = 0, k = kw = 1.

[p169] M_{cr} = C_1\frac{\pi^2EI_z}{L^2}\sqrt{\frac{I_w}{I_z} + \frac{L^2GI_t}{\pi^2EI_z}} = 1.348(5062\ \text{kN})\sqrt{14\,381 + 9216}\ \text{mm} = 1048\ \text{kNm}

[p170] h/b = 1.0 ≤ 2, so curve b (αLT = 0.34), with λ̄LT,0 = 0.4 and β = 0.75 (UK NA NA.2.17).

[p171] λ̄LT = √(272.8/1048) = 0.510, ΦLT = 0.616 and χLT = 0.956.

[p172] f = 1 − 0.5(1 − 0.86)[1 − 2(0.510 − 0.8)²] = 0.942, with kc = 0.86 from Table 6.6 (UK NA NA.2.18). Then χLT,mod = 1.015, capped at 1.0, so Mb,Rd = 272.8 kNm.

[p173] Interaction for bending plus torsion (SCI P385, after Lindner), with Mz,Ed = 0 so kzw = 1:

[p174] \frac{M_{y,Ed}}{\chi_{LT}M_{y,Rk}/\gamma_{M1}} + k_w k_{zw} k_\alpha \frac{B_{Ed}}{B_{w,Rk}/\gamma_{M1}} \leq 1.0

[p176] B_{w,Rk} = \frac{f_y I_w}{\omega_{n,max}} = 10.12\ \text{kNm}^2, \quad k_w = 0.7 - 0.2\frac{5.07}{10.12} = 0.600, \quad k_\alpha = \frac{1}{1 - M_{y,Ed}/M_{cr}} = \frac{1}{1 - 101.8/1048} = 1.108

[p178] \frac{101.8}{272.8} + 0.600(1.0)(1.108)\frac{5.07}{10.12} = 0.373 + 0.333 = 0.71 \leq 1.0

[p179] With the plastic bimoment resistance, Bw,pl = fy tf b²hs/4 = 15.18 kNm², the interaction would be 0.61.

[p180] 6. Serviceability (characteristic loads)

[p181] \phi_{max} = \frac{T_k\,a}{2GI_t}\left[\frac{L}{2a} - \tanh\frac{L}{2a}\right] = \frac{5.55 \times 10^6(1590)}{2(81\,000)(57.6 \times 10^4)}(1.257 - 0.850) = 0.0385\ \text{rad} = 2.2^{\circ}

[p182] Vertical deflection at mid-span: FkL³/48EIy + 5gkL⁴/384EIy = 4.2 mm (span/948).

[p183] Twist adds 75(0.0385) = 2.9 mm at the load point, giving 7.1 mm in total (span/563).

[p184] The Eurocodes give no twist limit. A rotation of about 2° is commonly regarded as the level at which twist becomes noticeable and starts to matter for attached items. The 2.2° calculated here should therefore be accepted explicitly for the item hung from the rod.

[p185] Local check, for information. The bottom flange cantilevers from the web under the rod nut: m = 75 − 4.3 − 0.8(12.7) = 60.5 mm, leff = min(2πm, 4m + 1.25e) = 308 mm. With no prying, 2Mpl/m = 2(0.25 × 308 × 14.2² × 275)/60.5 = 141 kN ≥ 99.9 kN (EN 1993-1-8 Table 6.2 model).

[p186] Conclusions

[p187] The 254×254×73 UKC is adequate at ULS. Warping torsion governs: the warping stress (138 N/mm²) exceeds the bending stress (113 N/mm²), and together they reach 91% of fy. If the 2.2° twist is unacceptable for the hung item, the eccentricity should be reduced, for example by hanging the rod on the web line. Alternatively, a closed section or torsional restraint at the load point can be provided.

[p188] C059 — 533×210×101 UKB crane beam: bending, lateral load and torsion, S275, L = 7.5 m (ACC_24)

[p189] Result. The 533×210×101 UKB is adequate.

[p190] Governing ULS check: lateral–torsional buckling, with Mb,Rd = 277.2 kNm against MEd = 133.5 kNm (0.48).

[p191] Combined LTB, minor-axis bending and torsion interaction (SCI P385): 0.62.

[p192] SLS: the rail-level horizontal deflection is 9.1 mm, against span/600 = 12.5 mm.

[p193] Verification route

[p194] Design actions for the given wheel positions, which give the maximum vertical moment: vertical moment My, minor-axis moment Mz from the horizontal loads, and torque from the horizontal loads applied at rail level.

[p195] Warping-torsion analysis for two concentrated torques, with ends that prevent twist but are free to warp (closed-form solution, as presented in SCI P385). The result is checked against the given support St Venant torque of 0.6 kNm.

[p196] Cross-section checks: elastic stresses (Eq. 6.1) and shear with torsion (Eq. 6.26).

[p197] LTB resistance from the given LTBeam value Mcr = 320 kNm (6.3.2.3, UK NA NA.2.17). Interaction for bending, minor-axis bending and torsion from SCI P385, after Lindner.

[p198] Web resistance to the wheel load (BS EN 1993-1-5 Section 6), conservatively.

[p199] SLS deflection limits of BS EN 1993-6 7.3.

[p200] Engineering interpretation

[p201] The vertical wheel loads act at top-flange level, which is destabilising. This load-height effect is already included in the given Mcr = 320 kNm. The vertical loads have no lateral eccentricity, as stated.

[p202] Each 3 kN horizontal load acts at rail level, h/2 + 65 = 333.4 mm above the shear centre. It is resolved into a horizontal force at the shear centre, which causes Mz on the whole section, plus a torque T = 3 × 0.3334 = 1.0 kNm. The two horizontal loads act in the same direction.

[p203] Both the maximum My and the maximum bimoment occur under the left-hand wheel (x = 3.0 m), so that section governs.

[p204] Because Mcr comes from LTBeam for the actual moment diagram, the f-modification of 6.3.2.3(2) is not applied (f = 1.0, conservative).

[p205] The interaction uses the elastic bimoment resistance, which is conservative.

[p206] For SLS, characteristic crane loads are taken as the design values divided by γQ = 1.35 (BS EN 1991-3 Annex A, Table A.1, recommended value). The rail-level check is also shown with the design values.

[p207] Fatigue and the local wheel-load checks that need rail data (rail eccentricity, effective loaded length) are outside the data given.

[p208] Design data

[p209] 1. Design actions

[p210] R_A = 50(0.6) + 50(0.2) + 7.5 = 47.5\ \text{kN}, \quad R_B = 67.5\ \text{kN}, \quad M_{y,Ed}(3.0) = 47.5(3.0) - \frac{2(3.0)^2}{2} = 133.5\ \text{kNm}

[p212] H_A = 3(0.6) + 3(0.2) = 2.4\ \text{kN}, \quad M_{z,Ed}(3.0) = 2.4(3.0) = 7.2\ \text{kNm}, \quad T_{Ed} = 3(0.3334) = 1.0\ \text{kNm per wheel}

[p213] At x = 6.0 m: My = 99.0 kNm, Mz = 5.4 kNm.

[p214] 2. Torsion analysis

[p215] a = \sqrt{\frac{EI_w}{GI_t}} = \sqrt{\frac{210\,000(1.81 \times 10^{12})}{81\,000(101 \times 10^4)}} = 2155\ \text{mm}

[p216] For a torque T at z = c on a span with ends pinned for torsion, the bimoment at z ≤ c is

[p217] B(z) = T a\,\frac{\sinh((L-c)/a)}{\sinh(L/a)}\,\sinh\frac{z}{a}

[p218] The calculated St Venant torque at the right-hand support, 0.59 kNm, confirms the given 0.6 kNm. The given value is used below.

[p219] \omega_{n,max} = \frac{h_s b}{4} = \frac{519.3(210)}{4} = 27\,263\ \text{mm}^2, \quad \sigma_{w,Ed} = \frac{B\,\omega_{n,max}}{I_w} = \frac{1.186 \times 10^9(27\,263)}{1.81 \times 10^{12}} = 17.9\ \text{N/mm}^2

[p220] 3. Cross-section checks

[p221] Classification: ε = 0.942. Flange c/tf = 4.99 ≤ 9ε = 8.48 and web c/tw = 44.1 ≤ 72ε = 67.8, so the section is Class 1.

[p222] Elastic check at x = 3.0 m, flange tip (6.1):

[p223] \sigma = \frac{133.5 \times 10^6}{2292 \times 10^3} + \frac{7.2 \times 10^6}{256 \times 10^3} + 17.9 = 58.2 + 28.1 + 17.9 = 104.2\ \text{N/mm}^2 \leq 265\ \text{N/mm}^2 \quad (0.39)

[p224] Shear with torsion at the right-hand support, Eq. (6.26):

[p225] A_v = 6222\ \text{mm}^2,\ V_{pl,Rd} = \frac{6222(265)}{\sqrt{3}} = 951.9\ \text{kN}; \quad \tau_{t,Ed} = \frac{0.6 \times 10^6(10.8)}{101 \times 10^4} = 6.4\ \text{N/mm}^2; \quad V_{pl,T,Rd} = \sqrt{1 - \frac{6.4}{191.2}}\,(951.9) = 935.8\ \text{kN}

[p226] VEd/Vpl,T,Rd = 67.5/935.8 = 0.07, and hw/tw = 46.5 < 72ε = 67.8.

[p227] Wheel load on the web, BS EN 1993-1-5 Section 6, type (a), conservatively with ss = 0:

[p228] kF = 6.0 and Fcr = 0.9kF Etw³/hw = 2850 kN.

[p229] m1 = 19.4. Since λ̄F < 0.5, m2 = 0, giving ℓy = 2tf(1 + √m1) = 188 mm and λ̄F = 0.43.

[p230] χF = 1.0, so FRd = 265(188)(10.8) = 539 kN ≥ 50 kN.

[p231] Interaction (7.2): η2 + 0.8η1 = 0.09 + 0.8(0.22) = 0.27 ≤ 1.4.

[p232] 4. LTB and the combined interaction

[p233] \bar{\lambda}_{LT} = \sqrt{\frac{W_{pl,y}f_y}{M_{cr}}} = \sqrt{\frac{692.2}{320}} = 1.471

[p234] h/b = 2.56, so 2 < h/b ≤ 3.1 and curve c applies (αLT = 0.49; UK NA NA.2.17).

[p235] \Phi_{LT} = 0.5[1 + 0.49(1.471 - 0.4) + 0.75(1.471)^2] = 1.573, \quad \chi_{LT} = 0.400 \leq 1/\bar{\lambda}_{LT}^2 = 0.462, \quad M_{b,Rd} = 0.400(692.2) = 277.2\ \text{kNm}

[p236] SCI P385 interaction, with Mz,Rk = Wpl,z fy = 105.7 kNm, Bw,Rk = fy Iw/ωn,max = 17.59 kNm², and Cmz = 0.90 (Table B.3, concentrated loads, αh = 0):

[p237] k_w = 0.7 - 0.2\frac{1.186}{17.59} = 0.687, \quad k_{zw} = 1 - \frac{7.2}{105.7} = 0.932, \quad k_\alpha = \frac{1}{1 - 133.5/320} = 1.716

[p239] \frac{133.5}{277.2} + 0.90\frac{7.2}{105.7} + 0.687(0.932)(1.716)\frac{1.186}{17.59} = 0.482 + 0.061 + 0.074 = 0.62 \leq 1.0

[p240] At x = 6.0 m the same expression gives 0.47.

[p241] 5. Serviceability (BS EN 1993-6 7.3)

[p242] Characteristic loads: Hk = 3/1.35 = 2.22 kN and Pk = 50/1.35 = 37.0 kN.

[p243] Twist at the left wheel is 0.0110 rad. The centre twist is 1.05 × 0.0110 = 0.0115 rad (0.66°). The calculated ratio is 1.055, which confirms the given 5%.

[p244] Horizontal deflection of the shear centre at mid-span, from Pbx(L² − b² − x²)/6EIzL summed for both wheels: 5.2 mm.

[p245] Total at rail level (Table 7.1(a)):

[p246] \delta_y = 5.2 + 0.0115(333.4) = 5.2 + 3.8 = 9.1\ \text{mm} \leq \frac{L}{600} = 12.5\ \text{mm} \quad (\text{with design values: } 12.2\ \text{mm} \leq 12.5\ \text{mm})

[p247] Vertical deflection from the crane loads: 3.8 mm ≤ L/600 = 12.5 mm and ≤ 25 mm (Table 7.2(a)).

[p248] Conclusions

[p249] The 533×210×101 UKB is adequate as a crane beam for the given wheel loads. LTB under the destabilising top-flange wheel loads controls the strength (χLT = 0.40). The torsion from the rail-level horizontal loads adds only 0.07 to the interaction, but it contributes about 40% of the rail-level horizontal deflection.

[p250] C061 — 300×100×46 PFC lintel with a welded plate supporting the outer leaf, S275, L = 5 m (ACC_24)

[p251] Result. The PFC lintel is adequate.

[p252] Governing check: lateral–torsional buckling, with Mb,Rd = 90.2 kNm against MEd = 33.5 kNm (0.37). Including torsion in the interaction (SCI P385) gives 0.40.

[p253] The two leaves straddle the shear centre, so the net torque is small: 0.16 kNm/m at ULS.

[p254] Even with only the outer leaf built, the interaction is 0.32.

[p255] Verification route

[p256] Loads and their lines of action, then the distributed torque about the channel shear centre. Permanent actions only, so BS EN 1990 Expression (6.10a) governs: γG = 1.35 (UK NA Table NA.A1.2(B)).

[p257] Section properties, including the shear-centre position and the warping constant (thin-walled theory).

[p258] Classification, bending and shear (6.2.5, 6.2.6, 6.2.6(3)(c)).

[p259] Warping torsion for a uniformly distributed torque, with ends pinned for torsion (closed-form solution, SCI P385): bimoment and warping stress at mid-span; St Venant and warping torques at the supports.

[p260] Cross-section checks: elastic criterion (6.1); shear with torsion for a channel, Eq. (6.27).

[p261] LTB (NCCI SN003 Mcr; 6.3.2.3 with UK NA NA.2.17 and NA.2.18, curve d) and the bending–torsion interaction of SCI P385.

[p262] Cantilever plate under the outer leaf; SLS deflection and twist.

[p263] Engineering interpretation

[p264] Load lines, measured from the back of the web, positive towards the flange tips and the inner leaf:

[p265] Outer leaf centreline: −80 − 102/2 = −131 mm.

[p266] Inner leaf centreline: 20 + 90/2 = +65 mm.

[p267] Channel self-weight acts at its centroid: +30.5 mm.

[p268] The 240×10 plate spans from −160 mm to +80 mm.

[p269] Other interpretations:

[p270] The plate is not composite, as stated. It only carries the outer leaf to the channel. Its own self-weight (about 0.19 kN/m) is not in the stated loads and is neglected (about 2%).

[p271] The ends are restrained against twist and free to warp (φ = φ″ = 0).

[p272] The masonry is not taken to restrain the lintel.

[p273] Load height for LTB: inner leaf at the top flange (+150 mm), outer leaf at the plate top (−150 mm), self-weight at 0. The resultant is 28 mm below the shear centre, which is stabilising, so zg = 0 is conservative.

[p274] The UK NA (NA.2.17) assigns curve d to hot-rolled sections other than I, H and hollow sections.

[p275] The bending–torsion interaction of SCI P385 (Lindner) is applied to the channel, using the elastic bimoment resistance.

[p276] A construction stage with only the outer leaf built is checked, because it maximises the torque.

[p277] The welds between the plate and the channel, and end bearing, are not covered (no weld data).

[p278] Design data

[p279] 1. Design actions

[p280] The shear centre is at x = −33.1 mm. Characteristic torque about it:

[p281] t_k = 4.50(-131 + 33.1) + 3.00(65 + 33.1) + 0.45(30.5 + 33.1) = -0.441 + 0.294 + 0.029 = -0.118\ \text{kNm/m}

[p282] The net torque acts towards the outer leaf.

[p283] w_{Ed} = 1.35(7.95) = 10.73\ \text{kN/m}, \quad t_{Ed} = 1.35(0.118) = 0.159\ \text{kNm/m}, \quad M_{y,Ed} = \frac{10.73(5.0)^2}{8} = 33.5\ \text{kNm}, \quad V_{Ed} = 26.8\ \text{kN}

[p284] 2. Classification, bending, shear

[p285] ε = 0.942. Flange c/tf = (100 − 9 − 15)/16.5 = 4.6 ≤ 9ε and web c/tw = 237/9 = 26.3 ≤ 72ε, so Class 1.

[p286] Mc,Rd = 641 × 10³ × 265 = 169.8 kNm (0.20).

[p287] Av = A − 2btf + (tw + r)tf = 5800 − 3300 + 396 = 2896 mm² ≥ ηhwtw = 2403 mm², so Vpl,Rd = 2896(265)/√3 = 443.1 kN.

[p288] 3. Warping torsion (uniform torque)

[p289] a = \sqrt{\frac{EI_w}{GI_t}} = \sqrt{\frac{210\,000(0.0788 \times 10^{12})}{81\,000(36.4 \times 10^4)}} = 749\ \text{mm}, \qquad \frac{L}{2a} = 3.34

[p291] B_{Ed} = t_{Ed}a^2\left[1 - \frac{1}{\cosh(L/2a)}\right] = 0.159(0.749)^2(1 - 0.071) = 0.083\ \text{kNm}^2

[p293] T_{t,Ed}(0) = \frac{t_{Ed}L}{2} - t_{Ed}a\tanh\frac{L}{2a} = 0.397 - 0.119 = 0.278\ \text{kNm}, \qquad T_{w,Ed}(0) = 0.119\ \text{kNm}

[p294] The largest normalised warping function is at the flange tips: ωn,max = (h′/2)(b′ − e) = 141.75(57.9) = 8207 mm². Then σw = Bωn/Iw = 0.083 × 10⁹(8207)/0.0788 × 10¹² = 8.6 N/mm².

[p295] 4. Cross-section checks

[p296] Mid-span, flange tip, Eq. (6.1):

[p297] \sigma = \frac{M_{y,Ed}}{W_{el,y}} + \sigma_w = \frac{33.5 \times 10^6}{549 \times 10^3} + 8.6 = 61.1 + 8.6 = 69.7\ \text{N/mm}^2 \leq 265\ \text{N/mm}^2 \quad (0.26)

[p298] Supports: St Venant shear stress τt = Tt tw/It = 6.9 N/mm² (web) and 12.6 N/mm² (flange). Warping shear stress in the web τw = 0.4 N/mm². For a channel, Eq. (6.27):

[p299] V_{pl,T,Rd} = \left[\sqrt{1 - \frac{6.9}{1.25(153.0)}} - \frac{0.4}{153.0}\right]443.1 = 433.9\ \text{kN}, \qquad \frac{26.8}{433.9} = 0.06

[p300] 5. LTB and the interaction with torsion

[p301] NCCI SN003, UDL: C1 = 1.127, zg = 0, k = kw = 1.

[p302] M_{cr} = C_1\frac{\pi^2EI_z}{L^2}\sqrt{\frac{I_w}{I_z} + \frac{L^2GI_t}{\pi^2EI_z}} = 1.127(470.7\ \text{kN})\sqrt{13\,880 + 62\,703}\ \text{mm} = 146.8\ \text{kNm}

[p303] Curve d (αLT = 0.76), with λ̄LT,0 = 0.4 and β = 0.75:

[p304] \bar{\lambda}_{LT} = \sqrt{\frac{169.8}{146.8}} = 1.075, \quad \Phi_{LT} = 1.190, \quad \chi_{LT} = 0.518

[p306] f = 1 - 0.5(1 - 0.94)[1 - 2(1.075 - 0.8)^2] = 0.975, \quad \chi_{LT,mod} = 0.531, \quad M_{b,Rd} = 0.531(169.8) = 90.2\ \text{kNm}

[p307] Here kc = 0.94 (Table 6.6, UDL). MEd/Mb,Rd = 33.5/90.2 = 0.37.

[p308] SCI P385 interaction, with Bw,Rk = fy Iw/ωn,max = 2.54 kNm²:

[p309] \frac{33.5}{90.2} + k_w k_\alpha\frac{B_{Ed}}{B_{w,Rk}} = 0.372 + 0.693(1.296)\frac{0.083}{2.54} = 0.372 + 0.029 = 0.40 \leq 1.0

[p310] Here kw = 0.7 − 0.2(0.033) = 0.693 and kα = 1/(1 − 33.5/146.8) = 1.296.

[p311] Construction stage, outer leaf only. w = 6.68 kN/m and t = 0.556 kNm/m give MEd = 20.9 kNm and B = 0.290 kNm². Then:

[p312] σ = 38.1 + 30.2 = 68.2 N/mm².

[p313] Interaction: 0.232 + 0.677(1.166)(0.114) = 0.32.

[p314] Shear with torsion: 0.04.

[p315] 6. Plate and serviceability

[p316] Plate. The plate cantilevers from the back of the web, which carries the outer-leaf line load at 131 mm.

[p317] m_{Ed} = 1.35(4.50)(0.131) = 0.80\ \text{kNm/m} \leq M_{el,Rd} = \frac{f_y t^2}{6} = \frac{275(10)^2}{6} = 4.58\ \text{kNm/m} \quad (0.17)

[p318] SLS (characteristic loads).

[p319] Deflection: 5wkL⁴/384EIy = 5(7.95)(5000)⁴/(384 × 210 000 × 8229 × 10⁴) = 3.7 mm (span/1336).

[p320] Mid-span twist: (tka²/GIt)[L²/8a² + sech(L/2a) − 1] = 0.0104 rad (0.59°). This lowers the outer leaf by a further 1.0 mm.

[p321] Conclusions

[p322] The 300×100×46 PFC lintel is adequate. The two leaves almost balance about the shear centre, which lies 33 mm behind the web. The torsion is therefore minor, and lateral–torsional buckling of the unrestrained 5 m span governs (utilisation 0.37).

[p323] C062 — 300×100×8.0 RHS lintel with a welded plate supporting the outer leaf, S355, L = 5 m (ACC_24)

[p324] Result. The RHS lintel is adequate.

[p325] Bending governs at 0.19.

[p326] The 3.01 kNm support torque uses 4% of the St Venant resistance. The shear–torsion interaction is 0.03.

[p327] LTB need not be considered (λ̄LT = 0.36).

[p328] The mid-span twist is only 0.06°.

[p329] Verification route

[p330] Loads and lines of action, then the distributed torque about the RHS shear centre, which is at the centroid. Permanent actions only, so BS EN 1990 Expression (6.10a) governs: γG = 1.35 (UK NA Table NA.A1.2(B)).

[p331] Classification and bending (Table 5.2, 6.2.5).

[p332] Lateral–torsional buckling (6.3.2.2(4), 6.3.2.3).

[p333] Torsion of a closed section with warping neglected (6.2.7(7)): TEd ≤ TRd (Eq. 6.23), and shear with torsion by Eq. (6.28).

[p334] Cantilever plate under the outer leaf; SLS deflection and twist.

[p335] Engineering interpretation

[p336] Load lines, measured from the left face of the RHS (positive towards the inner leaf):

[p337] outer leaf centreline at −131 mm (inner face −80 mm, 102 mm thick);

[p338] inner leaf centreline at +65 mm;

[p339] RHS self-weight at its centre, +50 mm.

[p340] The labelled line loads are used as given: 5.18, 3.0 and 0.47 kN/m.

[p341] The doubly symmetric RHS has its shear centre at +50 mm. The outer leaf therefore acts at a lever arm of 181 mm.

[p342] The plate is not composite, as stated. It transfers the outer leaf to the RHS. Its grade is not stated, so S275 is assumed (conservative); its self-weight is neglected.

[p343] Ends: simply supported in bending, restrained against twist, free to warp. For a closed section, warping restraint is irrelevant (6.2.7(7)). The torque is resisted by St Venant torsion and is largest at the supports.

[p344] The masonry is not taken to restrain the lintel.

[p345] Design data

[p346] 1. Design actions

[p347] t_k = 5.18(-131 - 50) + 3.0(65 - 50) + 0.47(0) = -0.938 + 0.045 = -0.893\ \text{kNm/m} \quad (\text{towards the outer leaf})

[p349] w_{Ed} = 1.35(8.65) = 11.68\ \text{kN/m}, \quad t_{Ed} = 1.35(0.893) = 1.205\ \text{kNm/m}

[p351] M_{y,Ed} = \frac{11.68(5.0)^2}{8} = 36.5\ \text{kNm}, \quad V_{Ed} = 29.2\ \text{kN}, \quad T_{Ed} = \frac{t_{Ed}L}{2} = 1.205(2.5) = 3.01\ \text{kNm}

[p352] 2. Classification and bending

[p353] ε = 0.814. Flange c/t = (100 − 24)/8 = 9.5 ≤ 33ε = 26.8 and web c/t = (300 − 24)/8 = 34.5 ≤ 72ε = 58.6, so Class 1.

[p354] Mc,Rd = 546 × 10³ × 355 = 193.7 kNm, giving 36.5/193.7 = 0.19.

[p355] 3. Lateral–torsional buckling

[p356] M_{cr} = \frac{\pi}{L}\sqrt{EI_zGI_t} = \frac{\pi}{5000}\sqrt{(210\,000)(1078 \times 10^4)(81\,000)(3069 \times 10^4)} = 1491\ \text{kNm}

[p358] \bar{\lambda}_{LT} = \sqrt{\frac{193.7}{1491}} = 0.36 \leq 0.4 \;\Rightarrow\; \chi_{LT} = 1.0 \quad (6.3.2.3,\ \text{UK NA NA.2.17}); \quad M_{Ed}/M_{cr} = 0.02 \leq 0.16

[p359] 4. Torsion and shear at the supports

[p360] \tau_{t,Ed} = \frac{T_{Ed}}{W_t} = \frac{3.01 \times 10^6}{387 \times 10^3} = 7.8\ \text{N/mm}^2 \quad \left(\text{Bredt: } \frac{T_{Ed}}{2A_mt} = \frac{3.01 \times 10^6}{2(26\,778)(8)} = 7.0\ \text{N/mm}^2\right)

[p362] T_{Rd} = \frac{W_tf_y}{\sqrt{3}\,\gamma_{M0}} = \frac{387 \times 10^3(355)}{\sqrt{3}} = 79.3\ \text{kNm}, \qquad \frac{3.01}{79.3} = 0.04

[p364] A_v = \frac{Ah}{b+h} = 4557\ \text{mm}^2,\ V_{pl,Rd} = 933.9\ \text{kN}; \quad V_{pl,T,Rd} = \left[1 - \frac{7.8}{205.0}\right]933.9 = 898.4\ \text{kN}; \quad \frac{29.2}{898.4} = 0.03 \quad \text{Eq. (6.28)}

[p365] At x = L/4, M = 27.4 kNm and T = 1.51 kNm. Eq. (6.1) gives √(65.1² + 3 × 3.9²) = 65.5 N/mm² ≤ 355 N/mm², so the interaction of torsion with bending is negligible.

[p366] 5. Plate and serviceability

[p367] Plate. The plate cantilevers 131 mm from the face of the RHS to the outer-leaf load line.

[p368] m_{Ed} = 1.35(5.18)(0.131) = 0.92\ \text{kNm/m} \leq M_{el,Rd} = \frac{275(10)^2}{6} = 4.58\ \text{kNm/m} \quad (0.20)

[p369] SLS (characteristic loads).

[p370] Deflection: δ = 5wkL⁴/384EIy = 5(8.65)(5000)⁴/(384 × 210 000 × 6305 × 10⁴) = 5.3 mm (span/941).

[p371] Twist: φ = tkL²/8GIt = 0.893 × 10³(5000)²/(8 × 81 000 × 3069 × 10⁴) = 1.12 × 10⁻³ rad (0.06°). This lowers the outer leaf by only 0.2 mm.

[p372] Conclusions

[p373] The 300×100×8.0 RHS lintel is adequate. Its shear centre is at the centroid, so the eccentric outer leaf produces a much larger torque (0.89 kNm/m characteristic) than in the open-channel lintel of C061. Even so, the closed section keeps the torsional stress below 8 N/mm² and the twist at 0.06°, which is about a tenth of the channel's 0.59°.

[p374] C063 — 120×120×6.3 cold-formed SHS tie (S460) with a slotted 40 mm plate and six M30 bolts, NEd = 1220 kN (ACC_24)

[p375] Result. As detailed, the tension member is not adequate.

[p376] The SHS passes gross-section yield (0.97).

[p377] The 40 mm plate is slotted through two walls, and the slot removes 18% of the area. The net section at the end of the slot gives Nu,Rd = 965 kN < 1220 kN (1.26).

[p378] The connection components are adequate: bolts 0.94, welds 0.86, plate net section 0.84, block tearing 0.45.

[p379] Verification route

[p380] Interpret the detail from the dimensions.

[p381] SHS in tension (BS EN 1993-1-1 6.2.3): gross yield (6.6) and net section at the slot (6.7).

[p382] Bolts, Category A bearing type (BS EN 1993-1-8 3.4.1): spacing (Table 3.3), shear and bearing (Table 3.4), group resistance (3.7), long-joint check (3.8).

[p383] Connection plate: gross yield, net section (6.2.3) and block tearing (BS EN 1993-1-8 3.10.2).

[p384] Fillet welds, plate to SHS: simplified method (4.5.3.3), effective length (4.5.1), long-weld check (4.11). Shear of the SHS walls along the welds.

[p385] Engineering interpretation

[p386] The 545 mm plate has a bolted end (60 + 75 + 75 + 60 = 270 mm) and a 275 mm welded overlap.

[p387] The plate is 160 mm wide but the SHS only 120 mm, so the plate must pass through slots in two opposite SHS walls and project 20 mm beyond each. The four longitudinal weld lines are where both plate faces meet both slotted walls.

[p388] The slot width is taken as the plate thickness, 40 mm. Any fit-up clearance would reduce the net area further.

[p389] The longitudinal welds pass the force gradually from the plate into the tube. Near the end of the slot the tube carries the full NEd with the two 40 mm openings still present, so the net section there is critical. The 0.9 factor in Eq. (6.7) is retained; shear lag from the slotted faces into the side walls would reduce the effective area further.

[p390] The second ply (gusset) is not defined. The bolts are therefore checked in single shear with the threads in the shear plane (conservative), and only the given plate is checked in bearing.

[p391] Steel strengths:

[p392] The S460 delivery condition is not stated, so the lower cold-formed tensile strength, fu = 530 N/mm² (S460MH/MLH), is adopted.

[p393] The plate is 40 mm thick (16 < t ≤ 40 mm), giving fy = 345 N/mm² and fu = 470 N/mm².

[p394] The connection is internal and not exposed, so no corrosion limits on maximum spacing apply (Table 3.3).

[p395] Design data

[p396] 1. SHS member

[p397] Gross-section yield, Eq. (6.6):

[p398] N_{pl,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{2729(460)}{1.0} = 1255\ \text{kN} \geq 1220\ \text{kN} \quad (0.97)

[p399] Net section at the end of the slot, Eq. (6.7):

[p400] A_{net} = A - 2t_p t = 2729 - 2(40)(6.3) = 2225\ \text{mm}^2 \quad (-18.5\%)

[p402] N_{u,Rd} = \frac{0.9A_{net}f_u}{\gamma_{M2}} = \frac{0.9(2225)(530)}{1.1} = 965\ \text{kN} < N_{Ed} = 1220\ \text{kN} \quad (1.26)\ \textbf{FAIL}

[p403] Nt,Rd = min(Npl,Rd, Nu,Rd) = 965 kN (6.2.3(2)). The member as detailed is inadequate.

[p404] 2. Bolts

[p405] Spacing (Table 3.3):

[p406] e1 = 60 mm ≥ 1.2d0 = 39.6 mm

[p407] e2 = 40 mm ≥ 39.6 mm

[p408] p1 = 75 mm ≥ 2.2d0 = 72.6 mm

[p409] p2 = 80 mm ≥ 2.4d0 = 79.2 mm

[p410] All minima are met, though they are tight.

[p411] Shear resistance per bolt (Table 3.4):

[p412] F_{v,Rd} = \frac{\alpha_v f_{ub}A_s}{\gamma_{M2}} = \frac{0.6(800)(561)}{1.25} = 215.4\ \text{kN}

[p413] Bearing on the 40 mm plate (Table 3.4):

[p414] k1 = min(2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5) = 1.69.

[p415] αb,end = e1/3d0 = 0.606 and αb,inner = p1/3d0 − 1/4 = 0.508. Both are below fub/fu = 1.70.

[p416] F_{b,Rd} = \frac{k_1\alpha_b f_u d t}{\gamma_{M2}}: \quad \text{end bolts } \frac{1.69(0.606)(470)(30)(40)}{1.25} = 463.2\ \text{kN}, \quad \text{inner bolts } 387.9\ \text{kN}

[p417] Fv,Rd < Fb,Rd for every bolt, so the group resistance is ΣFv,Rd (3.7(1)). The joint length is 150 mm ≤ 15d = 450 mm, so βLf = 1.0 (3.8).

[p418] F_{Rd} = 6(215.4) = 1292.5\ \text{kN} \geq 1220\ \text{kN} \quad (0.94)

[p419] With the shank in the shear plane the group resistance is 1629 kN (0.75). In double shear it would be 0.47.

[p420] 3. Connection plate

[p421] Gross yield: Npl,Rd = 160(40)(345) = 2208 kN, giving 0.55.

[p422] Net section: Anet = (160 − 2 × 33)(40) = 3760 mm². Nu,Rd = 0.9(3760)(470)/1.1 = 1446 kN, giving 0.84. With γM2 = 1.25 it would be 1272 kN (0.96).

[p423] Block tearing, Eq. (3.9), concentric load: Ant = (80 − 33)(40) = 1880 mm² and Anv = 2(210 − 2.5 × 33)(40) = 10 200 mm². The outer-strip pattern gives the same areas.

[p424] V_{eff,1,Rd} = \frac{f_uA_{nt}}{\gamma_{M2}} + \frac{f_yA_{nv}}{\sqrt{3}\,\gamma_{M0}} = \frac{470(1880)}{1.25} + \frac{345(10\,200)}{\sqrt{3}} = 706.9 + 2031.7 = 2739\ \text{kN} \quad (0.45)

[p425] 4. Welds and SHS walls

[p426] The design strength uses the weaker part joined: the S355 plate, with fu = 470 N/mm² and βw = 0.9 (Table 4.1).

[p427] f_{vw,d} = \frac{f_u}{\sqrt{3}\,\beta_w\gamma_{M2}} = \frac{470}{\sqrt{3}(0.9)(1.25)} = 241.2\ \text{N/mm}^2, \quad F_{w,Rd} = af_{vw,d} = 5.6(241.2) = 1.351\ \text{kN/mm}

[p429] F_{w,Rd,total} = 4\ell_{eff}F_{w,Rd} = 4(275 - 2 \times 5.6)(1.351) = 4(263.8)(1.351) = 1425\ \text{kN} \geq 1220\ \text{kN} \quad (0.86)

[p430] Lw = 275 mm ≤ 150a = 840 mm, so no long-weld reduction applies (4.11). Shear of the SHS walls along the four weld toes: 4(275)(6.3)(460)/√3 = 1840 kN (0.66).

[p431] Conclusions

[p432] The connection components are adequate, but the slotted SHS is not. Slotting a 6.3 mm wall to take a 40 mm plate removes 504 mm². The low fu/fy ratio of S460 (530/460 = 1.15) leaves too little reserve to cover that loss. Possible remedies:

[p433] Use a 120×120×10 cold-formed SHS in S460: Anet = 3257 mm², Nu,Rd = 1412 kN (0.86), Npl,Rd = 1866 kN.

[p434] Reinforce the slotted length with welded collar or side plates.

[p435] Use an end detail that does not cut the tube, such as a cap plate with a welded tee. In that case only gross yield (0.97) governs the member.

[p436] C064 — 200×120×8 RHS top chord in S690 under compression and bending (ACC_26)

[p437] Result. The hot-finished 200×120×8 RHS in S690 is adequate for the top chord A–C. The in-plane buckling interaction, Eq. (6.61), governs at 0.92. The out-of-plane interaction, Eq. (6.62), is 0.75, and the cross-section check is 0.29.

[p438] Verification route

[p439] Material for S690 under BS EN 1993-1-12, which extends BS EN 1993-1-1 to S700. Partial factors from the UK NA.

[p440] Classification under combined compression and bending (Table 5.2).

[p441] Cross-section resistance for N + My at A, B and C (6.2.9.1).

[p442] Flexural buckling about both axes, with the given buckling lengths (6.3.1; Table 6.2, curve a0).

[p443] Member interaction by Eqs. (6.61) and (6.62), with Annex B interaction factors (Table B.1; Cmy from Table B.3).

[p444] Engineering interpretation

[p445] FA,d and FC,d act at the nodes, where the diagonals meet the chord, and pass into the truss. FB,d = 80 kN is applied between nodes, so it bends the chord over the 3.6 m length A–C.

[p446] With equal hogging end moments of 36 kNm, the moment diagram is −36 kNm at A, +80(3.6)/4 − 36 = +36 kNm at B, and −36 kNm at C.

[p447] Bending is about the horizontal y–y axis (h = 200 mm vertical). The lateral restraints at A, B and C give Lcr,z = 1800 mm, and in-plane Lcr,y = 3600 mm, as given.

[p448] A closed RHS is not susceptible to torsional deformation or LTB, so χLT = 1.0 and Table B.1 applies.

[p449] S690 hot-finished hollow section: fy and fu are taken from the S690Q values of BS EN 1993-1-12. The buckling curve is the one Table 6.2 gives for hot-finished hollow sections in S460, which is a0.

[p450] Joints and the local introduction of FB,d are outside the scope.

[p451] Design data

[p452] 1. Classification (Table 5.2)

[p453] ε = √(235/690) = 0.584. With c = h − 3t = 176 mm (web) and c = b − 3t = 96 mm (flange):

[p454] Flange in compression: c/t = 12.0 ≤ 33ε = 19.3, Class 1.

[p455] Web in compression plus bending. For the plastic neutral axis, α = 0.5 + NEd/(2 × 2ctfy) = 0.5 + 1880 × 10³/(4 × 176 × 8 × 690) = 0.984.

[p456] \frac{c}{t} = 22.0 \leq \frac{456\varepsilon}{13\alpha - 1} = \frac{456(0.584)}{13(0.984) - 1} = 22.6 \;\Rightarrow\; \text{Class 2} \quad (\text{Class 1 limit } 19.6)

[p457] The section is Class 2, so plastic cross-section resistances are used. Even in pure compression the web (22.0 ≤ 38ε = 22.2) is Class 2, but only just.

[p458] 2. Cross-section resistance (6.2.9.1(5))

[p459] N_{pl,Rd} = Af_y = 4795(690) = 3309\ \text{kN}, \quad M_{pl,y,Rd} = W_{pl,y}f_y = 313 \times 10^3(690) = 215.7\ \text{kNm}

[p461] n = \frac{1880}{3309} = 0.568, \quad a_w = \frac{A - 2bt}{A} = 0.600 \to 0.5, \quad M_{N,y,Rd} = M_{pl,y,Rd}\frac{1-n}{1-0.5a_w} = 215.7\frac{0.432}{0.75} = 124.2\ \text{kNm}

[p462] My,Ed/MN,y,Rd = 36/124.2 = 0.29 at A, B and C. Shear is 40 kN against Vpl,Rd = (2997)(690)/√3 = 1194 kN, so it is negligible (0.03).

[p463] 3. Flexural buckling (6.3.1, curve a0, α = 0.13)

[p464] \lambda_1 = \pi\sqrt{\frac{E}{f_y}} = 54.81; \quad \bar{\lambda}_y = \frac{3600}{72.6(54.81)} = 0.905, \quad \bar{\lambda}_z = \frac{1800}{48.5(54.81)} = 0.677

[p466] \chi_y = 0.793 \Rightarrow N_{b,y,Rd} = 0.793(3309) = 2624\ \text{kN}; \qquad \chi_z = 0.904 \Rightarrow N_{b,z,Rd} = 2992\ \text{kN}

[p467] These use Φy = 0.955 and Φz = 0.760.

[p468] 4. Member interaction (6.3.3, Annex B)

[p469] Equivalent moment factor, Table B.3: end moments Mh = −36 kNm with ψ = 1, and span moment Ms = +36 kNm from a concentrated load. Then αs = Ms/Mh = −1.0 and Cmy = −0.8αs = 0.80 (≥ 0.4).

[p470] n_y = \frac{1880}{2624} = 0.716, \quad k_{yy} = C_{my}\left[1 + (\bar{\lambda}_y - 0.2)n_y\right] = 0.8[1 + 0.705(0.716)] = 1.204 \leq 0.8(1 + 0.8n_y) = 1.258

[p472] \text{Eq. (6.61)}: \quad \frac{N_{Ed}}{\chi_yN_{Rk}} + k_{yy}\frac{M_{y,Ed}}{\chi_{LT}M_{y,Rk}} = 0.716 + 1.204\frac{36}{215.7} = 0.716 + 0.201 = 0.92 \leq 1.0

[p474] \text{Eq. (6.62)}: \quad \frac{N_{Ed}}{\chi_zN_{Rk}} + k_{zy}\frac{M_{y,Ed}}{M_{y,Rk}} = 0.628 + 0.722(0.167) = 0.75 \leq 1.0 \quad (k_{zy} = 0.6k_{yy})

[p475] NEd/Ncr,y = 1880/4044 = 0.46, so in-plane second-order amplification is substantial. Through kyy, it accounts for most of the bending term in Eq. (6.61).

[p476] Conclusions

[p477] The 200×120×8 RHS in S690 is adequate as the top chord. In-plane buckling over the 3.6 m length A–C governs (0.92). The section is Class 2 only by a small margin (web c/t 22.0 against 22.6), so a thinner wall would lose the plastic bending resistance.

[p478] C065 — Internal column 356×368×177 UC in S460M under axial load, Lcr = 4 m; weight comparison with S355 (ACC_26)

[p479] Result. The 356×368×177 UC in S460M is adequate. Minor-axis flexural buckling governs, with Nb,z,Rd = 8806 kN against NEd = 8675 kN (0.99).

[p480] For comparison, the 356×406×235 UC in S355 gives Nb,z,Rd = 8661 kN. Its utilisation is 1.00: it is 14 kN (0.2%) short and sits at the limit. The S460 column is 58 kg/m lighter, a saving of 25%.

[p481] Verification route

[p482] Design axial force in the column length between the two beam levels. Nominal moments from the beam reactions use the NCCI SN048b eccentricities (100 mm from the face), split equally above and below because the stiffness ratio is ≤ 1.5.

[p483] Material by thickness (BS EN 10025-4 for S460M; BS EN 10025-2 for S355; UK NA NA.2.4) and classification in compression (Table 5.2).

[p484] Cross-section resistance, Eq. (6.10).

[p485] Flexural buckling about both axes (6.3.1.2, Eqs. 6.47 to 6.50), with the curve selected from Table 6.2 by steel grade.

[p486] Repeat for the S355 alternative and compare weights.

[p487] Engineering interpretation

[p488] The column length checked runs between the upper and lower beam levels.

[p489] It carries the 7775 kN from above plus the four 225 kN reactions applied at the upper level.

[p490] The four reactions at the lower level act at the bottom of this length and enter the column below. They are not part of NEd for this length.

[p491] Beam spans and loading are identical about each axis. The opposed reactions (at 100 mm from the flange faces and at 100 mm from the web faces) therefore cancel, and the nominal moments are zero. The column is checked for axial load only.

[p492] The buckling length is 4 m about both axes, as given.

[p493] The self-weight of this length is not shown in the design actions. It would add about 9 kN at ULS (0.1%) and is neglected.

[p494] The yield strength is taken from the flange thickness, the thicker element, as in UK practice.

[p495] Design data

[p496] 1. Design axial force

[p497] N_{Ed} = 7775 + 4(225) = 8675\ \text{kN}, \qquad M_{y,Ed} = M_{z,Ed} = 0\ (\text{balanced reactions})

[p498] 2. S460M 356×368×177 UC

[p499] Classification (compression). ε = √(235/440) = 0.731.

[p500] Flange: c/tf = 163.9/23.8 = 6.89. This exceeds 9ε = 6.58 but is within 10ε = 7.31, so Class 2.

[p501] Web: c/tw = 290.2/14.4 = 20.2 ≤ 33ε = 24.1, so Class 1.

[p502] The section is Class 2 and the full area is effective.

[p503] N_{c,Rd} = \frac{Af_y}{\gamma_{M0}} = 22\,600(440) = 9944\ \text{kN} \geq 8675\ \text{kN} \quad (0.87)

[p504] Buckling curve (Table 6.2). The section is rolled with h/b = 0.99 ≤ 1.2 and tf ≤ 100 mm. For S460 this gives curve a (α = 0.21) about both axes.

[p505] \lambda_1 = \pi\sqrt{\frac{E}{f_y}} = \pi\sqrt{\frac{210\,000}{440}} = 68.63; \quad \bar{\lambda}_z = \frac{L_{cr}}{i_z\lambda_1} = \frac{4000}{95.3(68.63)} = 0.612, \quad \bar{\lambda}_y = \frac{4000}{159(68.63)} = 0.367

[p507] \Phi_z = 0.5\left[1 + 0.21(0.612 - 0.2) + 0.612^2\right] = 0.730, \quad \chi_z = \frac{1}{0.730 + \sqrt{0.730^2 - 0.612^2}} = 0.886

[p509] N_{b,z,Rd} = \frac{\chi_zAf_y}{\gamma_{M1}} = 0.886(9944) = 8806\ \text{kN} \geq 8675\ \text{kN} \quad (0.99)

[p510] About y–y: Φy = 0.585, χy = 0.961 and Nb,y,Rd = 9560 kN (0.91).

[p511] 3. S355 356×406×235 UC (weight comparison)

[p512] ε = √(235/345) = 0.825. Flange c/tf = 173.0/30.2 = 5.73 ≤ 9ε = 7.43, so Class 1.

[p513] NRk = 29 900(345) = 10 316 kN.

[p514] Table 6.2 for S355, h/b ≤ 1.2: curve b about y–y and curve c (α = 0.49) about z–z.

[p515] \lambda_1 = 77.51; \quad \bar{\lambda}_z = \frac{4000}{102(77.51)} = 0.506, \quad \Phi_z = 0.5[1 + 0.49(0.306) + 0.506^2] = 0.703, \quad \chi_z = 0.840

[p517] N_{b,z,Rd} = 0.840(10\,316) = 8661\ \text{kN} \approx N_{Ed} = 8675\ \text{kN} \quad (1.00;\ 14\ \text{kN short})

[p518] About y–y, Nb,y,Rd = 9882 kN (0.88).

[p519] 4. Weight comparison

[p520] \frac{235.1 - 177.0}{235.1} = 24.7\% \text{ lighter with S460M}

[p521] The S460 section gains in two ways. Its yield strength is higher, 440 against 345 N/mm². It also takes the more favourable curve a about z–z, against curve c for S355, because Table 6.2 recognises the lower relative residual stresses in higher-strength rolled sections.

[p522] Conclusions

[p523] The 356×368×177 UC in S460M is adequate for the 8675 kN axial load over the 4 m buckling length. It saves about 25% in weight compared with the heavier S355 column, which is only at the threshold of adequacy. The column length below the lower beam level carries 9575 kN and must be checked separately: with the same 4 m buckling length, this section would not be sufficient.


Table 1


Case | Member and topic | Governing check | Utilisation | Verdict

C052 | 150×150×5 SHS column, simple construction | SN048b simplified interaction | 0.81 | Adequate

C054 | 250×150×8 RHS edge beam, torsion (Eq. 6.10b) | Bending; torsion 0.03 | 0.26 | Adequate

C057 | Braced four-storey building, sway sensitivity | αcr,min (storey 2) | 31.8 ≥ 10 | First-order analysis OK

C058 | 254×254×73 UKC, eccentric point load, warping torsion | Elastic σb + σw at mid-span | 0.91 | Adequate (SLS twist 2.2°)

C059 | 533×210×101 UKB crane beam | LTB + Mz + torsion interaction | 0.62 | Adequate

C061 | 300×100×46 PFC lintel | LTB + torsion (P385) | 0.40 | Adequate

C062 | 300×100×8 RHS lintel | Bending; torsion 0.04 | 0.19 | Adequate

C063 | 120×120×6.3 SHS tie (S460) and bolted/welded connection | Net section of slotted SHS | 1.26 | Not adequate

C064 | 200×120×8 RHS chord, S690 | Eq. (6.61) in-plane interaction | 0.92 | Adequate

C065 | 356×368×177 UC column, S460M | Minor-axis buckling | 0.99 | Adequate (S355 alternative 1.00)


Table 2


Item | Value | Source

SHS 150×150×5, hot finished, S355 | A = 28.7 cm², i = 5.90 cm, Wpl = 156 cm³; fy = 355 N/mm² | SCI P363 / BS EN 10210-2

Classification | c/t = (150 − 15)/5 = 27.0 ≤ 38ε = 30.9: Class 2 | Table 5.2

Reactions at B | F1,Ed = 95 kN, F2,Ed = 130 kN, F3,Ed = 80 kN; N1,Ed = 165 kN from above | Problem

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15


Table 3


Check | Utilisation | Verdict

SN048b simplified interaction | 0.81 | OK

Annex B Eq. (6.61) | 0.74 | OK

Cross-section Eq. (6.41) | 0.07 | OK


Table 4


Item | Value | Source

RHS 250×150×8.0, hot finished | A = 60.8 cm², Iy = 5111 cm⁴, Iz = 2298 cm⁴, Wel,y = 409 cm³, Wpl,y = 501 cm³, It = 5021 cm⁴, Wt = 506 cm³ | BS EN 10210-2 (ro = 1.5t, ri = t); SCI P363

Steel S355, t = 8 mm ≤ 16 mm | fy = 355 N/mm² | BS EN 10210-1 via UK NA NA.2.4

Characteristic permanent loads | g1 = 4.8 kN/m (brickwork, e = 172 mm), g2 = 3.0 kN/m (blockwork), g3 = 0.47 kN/m (self-weight) | Problem

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15

Elastic constants | E = 210 000 N/mm², G = 81 000 N/mm² | 3.2.6


Table 5


Check | Location | Result | Verdict

Bending, 6.2.5 | Mid-span | 0.26 | OK

LTB, 6.3.2 | Span | λ̄LT = 0.28 ≤ 0.4 | Not critical

Torsion, Eq. (6.23) | Supports | 0.03 | OK

Shear with torsion, Eq. (6.28) | Supports | 0.04 | OK

Deflection (SLS) | Mid-span | 13.0 mm = L/462 | Acceptable

Twist (SLS) | Mid-span | 0.05° | Negligible


Table 6


Item | Value | Source

Wind on the windward face | Fw,k = 925 kN | Problem

Roof | gk = 0.90 kN/m², qk = 0.60 kN/m² (snow) | Problem

Floors | gk = 3.70 kN/m², qk = 3.30 kN/m² (office) | Problem

ULS factors, Eq. (6.10b) | ξGγG = 0.925 × 1.35 = 1.25; γQ = 1.5; ψ₀ = 0.7 (office), 0.5 (snow) | UK NA to BS EN 1990, Tables NA.A1.1 and NA.A1.2(B)

Imperfection | φ = φ₀αhαm = (1/200)(1.0)(1.0) = 1/200 | 5.3.2(3) Eq. (5.5); problem

Storey heights | 5.0 / 4.5 / 4.5 / 4.5 m | Figure 1.1.1

Storey sways δH,Ed | 10.2 / 10.7 / 10.2 / 8.9 mm (storeys 1 to 4) | Figure 1.1.2


Table 7


Level | Wind (kN) | EHF (kN) | H at level (kN) | V at level (kN)

Roof | 84.38 | 2.65 | 87.02 | 529.2

3rd floor | 168.75 | 13.59 | 182.34 | 2718.2

2nd floor | 168.75 | 13.59 | 182.34 | 2718.2

1st floor | 178.13 | 13.59 | 191.72 | 2718.2


Table 8


Storey | h (mm) | HEd (kN) | VEd (kN) | HEd/VEd | δH,Ed (mm) | h/δ | αcr

4 (3rd floor to roof) | 4500 | 87.02 | 529.2 | 0.164 | 8.9 | 505.6 | 83.1

3 (2nd to 3rd) | 4500 | 269.36 | 3247.4 | 0.083 | 10.2 | 441.2 | 36.6

2 (1st to 2nd) | 4500 | 451.70 | 5965.7 | 0.076 | 10.7 | 420.6 | 31.8

1 (ground to 1st) | 5000 | 643.42 | 8683.9 | 0.074 | 10.2 | 490.2 | 36.3


Table 9


Storey | αcr | Criterion | Verdict

1 | 36.3 | ≥ 10 | Not sway sensitive

2 | 31.8 (minimum) | ≥ 10 | Not sway sensitive

3 | 36.6 | ≥ 10 | Not sway sensitive

4 | 83.1 | ≥ 10 | Not sway sensitive


Table 10


Item | Value | Source

254×254×73 UKC | h = 254.1, b = 254.6, tw = 8.6, tf = 14.2, r = 12.7 mm; A = 93.1 cm², Iy = 11 410 cm⁴, Iz = 3908 cm⁴, Wel,y = 898 cm³, Wpl,y = 992 cm³, It = 57.6 cm⁴, Iw = 0.562 dm⁶ | SCI P363

S275, tf = 14.2 mm ≤ 16 mm | fy = 275 N/mm², fu = 410 N/mm² | BS EN 10025-2 Table 7, via UK NA NA.2.4

Partial factors | γM0 = γM1 = 1.0; γM2 = 1.1 | UK NA NA.2.15

Loads | Gk = 74 kN at mid-span (e = 75 mm); gk = 0.716 kN/m | Problem


Table 11


Check | Location | Utilisation | Verdict

Bending, 6.2.5 | Mid-span | 0.37 | OK

Elastic σb + σw, Eq. (6.1) | Mid-span, flange tip | 0.91 | OK

Shear with torsion, Eq. (6.26) | Supports | 0.14 | OK

LTB plus torsion interaction (P385) | Span | 0.71 | OK

Twist (SLS) | Mid-span | 2.2° | Borderline; accept for the hung item

Deflection (SLS) | Load point | 7.1 mm = span/563 | OK


Table 12


Item | Value | Source

533×210×101 UKB | h = 536.7, b = 210.0, tw = 10.8, tf = 17.4, r = 12.7 mm; A = 129 cm², Iy = 61 520 cm⁴, Iz = 2692 cm⁴, Wel,y = 2292 cm³, Wel,z = 256 cm³, Wpl,y = 2612 cm³, Wpl,z = 399 cm³, It = 101 cm⁴, Iw = 1.81 dm⁶ | SCI P363

S275, tf = 17.4 mm > 16 mm | fy = 265 N/mm² | BS EN 10025-2 Table 7, via UK NA NA.2.4

ULS loads | 2 × (50 kN vertical + 3 kN horizontal) at x = 3.0 m and 6.0 m; 2 kN/m | Problem

Given values | Mcr = 320 kNm (LTBeam); Tt = 0.6 kNm at the right support; centre rotation = 1.05 × rotation at the left wheel | Problem

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15


Table 13


Quantity | x = 0 | x = 3.0 m | x = 6.0 m | x = 7.5 m

Bimoment B (kNm²) | 0 | 1.19 | 1.00 | 0

St Venant torque Tt (kNm) | 0.51 | 0.18 | 0.43 | 0.59

Warping torque Tw (kNm) | 0.29 | 0.62 | 0.23 | 0.61


Table 14


Check | Location | Utilisation | Verdict

Elastic stresses, Eq. (6.1) | x = 3.0 m | 0.39 | OK

Shear with torsion, Eq. (6.26) | Right support | 0.07 | OK

Web under wheel load (EN 1993-1-5) | Wheel | 0.27 | OK

LTB, 6.3.2.3 | Span | 0.48 | OK

LTB + Mz + torsion (P385) | x = 3.0 m | 0.62 | OK

Horizontal deflection at rail (SLS) | Mid-span | 9.1 / 12.5 mm | OK

Vertical deflection (SLS) | Mid-span | 3.8 / 12.5 mm | OK


Table 15


Item | Value | Source

300×100×46 PFC | h = 300, b = 100, tw = 9.0, tf = 16.5, r = 15 mm | SCI P363

Properties (computed from dimensions) | A = 58.0 cm², cy = 30.5 mm, Iy = 8229 cm⁴, Iz = 568 cm⁴, Wel,y = 549 cm³, Wpl,y = 641 cm³, It = 36.4 cm⁴ | Numerical integration; It = [2btf³ + (h − 2tf)tw³]/3

Shear centre and warping constant | e = 3b′²tf/(6b′tf + h′tw) = 37.6 mm from the web centreline (33.1 mm behind the web back); Iw = 0.0788 dm⁶ | Thin-walled theory (b′ = 95.5 mm, h′ = 283.5 mm)

S275, tf = 16.5 mm > 16 mm | fy = 265 N/mm² (plate, t = 10 mm: 275 N/mm²) | BS EN 10025-2 Table 7, via UK NA NA.2.4

Characteristic loads | outer leaf 4.50 kN/m, inner leaf 3.00 kN/m, channel 0.45 kN/m | Problem

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15


Table 16


Check | Location | Utilisation | Verdict

Elastic stresses, Eq. (6.1) | Mid-span | 0.26 | OK

Shear with torsion, Eq. (6.27) | Supports | 0.06 | OK

LTB, 6.3.2.3 (curve d) | Span | 0.37 | OK

LTB + torsion (P385) | Mid-span | 0.40 (0.32 at construction stage) | OK

Plate cantilever | Plate root | 0.17 | OK

Deflection / twist (SLS) | Mid-span | span/1336; 0.59° | OK


Table 17


Item | Value | Source

RHS 300×100×8.0, hot finished | A = 60.8 cm², Iy = 6305 cm⁴, Iz = 1078 cm⁴, Wel,y = 420 cm³, Wpl,y = 546 cm³, It = 3069 cm⁴, Wt = 387 cm³ | BS EN 10210-2 (ro = 1.5t, ri = t); SCI P363

S355, t = 8 mm | fy = 355 N/mm² | BS EN 10210-1 via UK NA NA.2.4

Plate 240×10 (S275 assumed) | fy = 275 N/mm² | BS EN 10025-2 Table 7

Characteristic loads | outer leaf 5.18 kN/m, inner leaf 3.0 kN/m, RHS 0.47 kN/m | Problem (Figure 1.1)

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15


Table 18


Check | Location | Utilisation | Verdict

Bending, 6.2.5 | Mid-span | 0.19 | OK

LTB | Span | λ̄LT = 0.36 ≤ 0.4 | Not critical

Torsion, Eq. (6.23) | Supports | 0.04 | OK

Shear with torsion, Eq. (6.28) | Supports | 0.03 | OK

Plate cantilever | Plate root | 0.20 | OK

Deflection / twist (SLS) | Mid-span | span/941; 0.06° | OK


Table 19


Item | Value | Source

SHS 120×120×6.3, cold formed | ro = 2.5t = 15.75 mm, ri = 1.5t = 9.45 mm; A = 2t(2B − 2t) − (4 − π)(ro² − ri²) = 2729 mm² | BS EN 10219-2 Annex B

S460 (cold formed), t ≤ 16 mm | fy = 460 N/mm², fu = 530 N/mm² | BS EN 10219-1; BS EN 1993-1-1 Table 3.1; UK NA NA.2.4

Plate 160×545×40, S355 | fy = 345 N/mm², fu = 470 N/mm² | BS EN 10025-2 Table 7

Bolts M30 8.8 | d0 = 33 mm, As = 561 mm², fub = 800 N/mm² | BS EN 1993-1-8 Table 3.1

Geometry | e1 = 60, p1 = 75, e2 = 40, p2 = 80 mm; welds s = 8 mm (a = 5.6 mm), 4 × 275 mm | Figure 1.1, problem

Partial factors | γM0 = 1.0, γM2 = 1.1 (net sections); γM2 = 1.25 (bolts, bearing, welds, block tearing) | UK NA to BS EN 1993-1-1 NA.2.15; UK NA to BS EN 1993-1-8


Table 20


Component | Check | Utilisation | Verdict

SHS | Gross yield, Eq. (6.6) | 0.97 | OK

SHS | Net section at slot, Eq. (6.7) | 1.26 | FAIL

Bolts (6 × M30 8.8) | Shear and bearing, Table 3.4 | 0.94 | OK

Plate | Net section / gross / block tearing | 0.84 / 0.55 / 0.45 | OK

Fillet welds | 4.5.3.3 | 0.86 | OK

SHS walls at welds | Shear | 0.66 | OK


Table 21


Item | Value | Source

RHS 200×120×8, hot finished | A = 47.95 cm², Iy = 2529 cm⁴, Iz = 1128 cm⁴, Wel,y = 253 cm³, Wpl,y = 313 cm³, iy = 72.6 mm, iz = 48.5 mm | BS EN 10210-2 (ro = 1.5t, ri = t)

S690, t ≤ 50 mm | fy = 690 N/mm², fu = 770 N/mm²; fu/fy = 1.12 ≥ 1.05 | BS EN 1993-1-12 Table 1 and 3.2.2

Actions (ULS) | NEd = 1880 kN; MA = MC = −36 kNm; FB,d = 80 kN | Problem

Buckling lengths | Lcr,y = 3600 mm, Lcr,z = 1800 mm | Problem

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15 (via BS EN 1993-1-12)


Table 22


Check | Utilisation | Verdict

Cross-section N + My, 6.2.9.1 | 0.29 | OK

In-plane buckling interaction, Eq. (6.61) | 0.92 | OK

Out-of-plane buckling interaction, Eq. (6.62) | 0.75 | OK

Shear | 0.03 | OK


Table 23


Item | 356×368×177 UC | 356×406×235 UC | Source

Dimensions | h = 368.2, b = 372.6, tw = 14.4, tf = 23.8, r = 15.2, d = 290.2 mm | h = 381.0, b = 394.8, tw = 18.4, tf = 30.2, r = 15.2, d = 290.2 mm | SCI P363

Properties | A = 226 cm², iy = 15.9 cm, iz = 9.53 cm | A = 299 cm², iy = 16.3 cm, iz = 10.2 cm | SCI P363

Steel | S460M, 16 < tf ≤ 40 mm: fy = 440 N/mm² | S355, 16 < tf ≤ 40 mm: fy = 345 N/mm² | BS EN 10025-4; BS EN 10025-2 Table 7; UK NA NA.2.4

Mass | 177.0 kg/m | 235.1 kg/m | SCI P363

Partial factors | γM0 = γM1 = 1.0 | γM0 = γM1 = 1.0 | UK NA NA.2.15


Table 24


Section | Governing check | NEd/Nb,Rd | Verdict | Mass

356×368×177 UC, S460M | Minor-axis buckling | 0.99 | Adequate | 177.0 kg/m

356×406×235 UC, S355 | Minor-axis buckling | 1.00 (8661 vs 8675 kN) | At the limit | 235.1 kg/m