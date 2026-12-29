[p1] Eurocode steel design verifications — Batch 1 (C001–C017)

[p2] Oct 17, 2026 · @hanmo

[p3] Batch 1 of 5 covers C001, C005, C007, C009, C011, C012, C013, C014, C015 and C017, taken in case-ID order across ACC_24 and ACC_26. Each case is solved independently to the first-generation Eurocodes with the UK National Annexes and SCI guidance, with clause references and full numerical development.

[p4] Results at a glance

[p5] Every member and joint in this batch is adequate except C001 Case 2 (load at top-flange level), which fails LTB with a utilisation of 1.16.

[p6] Common basis: first-generation Eurocodes with the UK National Annexes, section data from SCI P363, and SCI/NCCI guidance where the Eurocode is silent. Two material points recur. First, fy drops to 265 N/mm² (S275) or 345 N/mm² (S355) once tf > 16 mm (C009, C011). Second, the ULS combination is the less favourable of Expressions 6.10a and 6.10b.

[p7] C001 — LTB resistance of a 305×165×46 UKB with end restraint to the bottom flange only (ACC_24)

[p8] Result. Case 1 (load suspended from the bottom flange): Mb,Rd = 109.6 kNm ≥ MEd = 96.3 kNm, adequate (utilisation 0.88). Case 2 (load at top-flange level, destabilising): Mb,Rd = 82.9 kNm < 96.3 kNm, not adequate (utilisation 1.16).

[p9] Verification route

[p10] Design actions from the factored central load (self-weight already included in FEd).

[p11] Material, section classification, cross-section bending and shear: BS EN 1993-1-1 Table 5.2, 6.2.5, 6.2.6, 6.2.8.

[p12] Effective length for a beam whose ends restrain only the bottom flange (UK effective-length guidance).

[p13] Elastic critical moment Mcr from the general expression of NCCI SN003, with C1, C2 and the load height zg.

[p14] Reduction factor χLT by 6.3.2.3 (rolled sections, UK NA curves) with the modification factor f; Mb,Rd by Eq. (6.55).

[p15] Independent cross-check of Case 2 with the UK destabilising effective length 1.2L + 2h.

[p16] Engineering interpretation

[p17] The beam spans L = 7.0 m and is simply supported in bending.

[p18] Bolting the bottom flange to the wall plate restrains the bottom (tension) flange laterally and gives only partial torsional restraint. The top (compression) flange is free to move laterally at the supports, so the ends are not full fork supports. UK practice allows for this support twist by adding 2h to the effective length (BS 5950-1:2000 Table 13, the source of the effective-length values used in UK Eurocode practice; EN 1993-1-1 gives no equivalent rule).

[p19] Case 1: the load hangs from the bottom flange, below the shear centre, so it is not destabilising ("normal" loading). The stabilising benefit is conservatively ignored (zg = 0).

[p20] Case 2: the load acts at top-flange level and moves laterally with the flange, so it is destabilising: zg = +h/2. In the adopted route the destabilising effect is represented only through C2·zg. The 1.2 effective-length factor is therefore not also applied, to avoid double counting.

[p21] Warping is not restrained at the supports: kw = k.

[p22] Bearing on the masonry and web bearing are outside the requested scope (no bearing length given).

[p23] Design data

[p24] 1. Design actions

[p25] M_{Ed} = \frac{F_{Ed}L}{4} = \frac{55 \times 7.0}{4} = 96.25\ \text{kNm}, \qquad V_{Ed} = \frac{F_{Ed}}{2} = 27.5\ \text{kN}

[p26] 2. Section classification (BS EN 1993-1-1 Table 5.2)

[p27] ε = √(235/fy) = √(235/275) = 0.924

[p28] Outstand flange: c = (b − tw − 2r)/2 = (165.7 − 6.7 − 17.8)/2 = 70.6 mm; c/tf = 70.6/11.8 = 5.98 ≤ 9ε = 8.32 → Class 1.

[p29] Web in bending: c/tw = 265.2/6.7 = 39.6 ≤ 72ε = 66.6 → Class 1.

[p30] The section is Class 1, so Wy = Wpl,y.

[p31] 3. Cross-section resistance

[p32] Bending, 6.2.5 Eq. (6.13):

[p33] M_{c,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{720 \times 10^{3} \times 275}{1.0} = 198.0\ \text{kNm} \;\geq\; 96.25\ \text{kNm}

[p34] Shear, 6.2.6(3)(a) and Eq. (6.18), with η = 1.0 (UK NA to BS EN 1993-1-5):

[p35] A_v = A - 2bt_f + (t_w + 2r)t_f = 5870 - 2(165.7)(11.8) + (6.7 + 17.8)(11.8) = 2249\ \text{mm}^2 \;\geq\; \eta h_w t_w = 1896\ \text{mm}^2

[p37] V_{pl,Rd} = \frac{A_v f_y}{\sqrt{3}\,\gamma_{M0}} = \frac{2249 \times 275}{\sqrt{3} \times 1.0} = 357.0\ \text{kN}

[p38] VEd/Vpl,Rd = 27.5/357.0 = 0.08 < 0.5, so no bending–shear interaction (6.2.8(2)).

[p39] hw/tw = 283.0/6.7 = 42.2 < 72ε/η = 66.6, so no shear-buckling check (6.2.6(6)).

[p40] 4. Lateral–torsional buckling

[p41] 4.1 Effective length. Compression flange laterally unrestrained at the ends, both flanges free to rotate on plan, partial torsional restraint from the bolted bottom flange (normal-loading row of the UK table):

[p42] L_{cr} = kL = 1.0L + 2h = 7000 + 2(306.6) = 7613\ \text{mm}, \qquad k = k_w = 1.088

[p43] 4.2 Elastic critical moment (NCCI SN003, general expression). For a central point load on a simply supported span, C1 = 1.348 and C2 = 0.630 (SN003, transverse-load table, k = 1).

[p44] M_{cr} = C_1\frac{\pi^2 E I_z}{(kL)^2}\left\{\sqrt{\left(\frac{k}{k_w}\right)^2\frac{I_w}{I_z} + \frac{(kL)^2 G I_t}{\pi^2 E I_z} + (C_2 z_g)^2} - C_2 z_g\right\}

[p45] Common terms:

[p46] \frac{\pi^2 E I_z}{(kL)^2} = \frac{\pi^2 (210\,000)(896 \times 10^{4})}{7613^2} = 320.4\ \text{kN}

[p48] \frac{I_w}{I_z} = \frac{0.195 \times 10^{12}}{896 \times 10^{4}} = 21\,763\ \text{mm}^2, \qquad \frac{(kL)^2 G I_t}{\pi^2 E I_z} = \frac{7613^2 (81\,000)(22.1 \times 10^{4})}{\pi^2 (210\,000)(896 \times 10^{4})} = 55\,871\ \text{mm}^2

[p49] Case 1 (zg = 0):

[p50] M_{cr,1} = 1.348 \times 320.4 \times \sqrt{21\,763 + 55\,871} \times 10^{-3} = 1.348 \times 320.4 \times 278.6 \times 10^{-3} = 120.3\ \text{kNm}

[p51] Case 2 (zg = +h/2 = +153.3 mm, C2·zg = 96.6 mm, (C2·zg)² = 9328 mm²):

[p52] M_{cr,2} = 1.348 \times 320.4 \times \left(\sqrt{21\,763 + 55\,871 + 9328} - 96.6\right) \times 10^{-3} = 431.9 \times (294.9 - 96.6) \times 10^{-3} = 85.7\ \text{kNm}

[p53] 4.3 Reduction factor (6.3.2.3, UK NA NA.2.17). Rolled I-section with h/b = 306.6/165.7 = 1.85 ≤ 2 → curve b, αLT = 0.34 (Table 6.3); λ̄LT,0 = 0.4; β = 0.75. Modification factor f per 6.3.2.3(2) with kc = 0.86 for a central point load (Table 6.6; equal to 1/√C1 = 0.861, UK NA NA.2.18).

[p54] \bar{\lambda}_{LT} = \sqrt{\frac{W_{pl,y} f_y}{M_{cr}}}, \quad \Phi_{LT} = 0.5\left[1 + \alpha_{LT}(\bar{\lambda}_{LT} - 0.4) + 0.75\bar{\lambda}_{LT}^2\right], \quad \chi_{LT} = \frac{1}{\Phi_{LT} + \sqrt{\Phi_{LT}^2 - 0.75\bar{\lambda}_{LT}^2}}

[p56] f = 1 - 0.5(1 - k_c)\left[1 - 2(\bar{\lambda}_{LT} - 0.8)^2\right] \leq 1.0, \qquad \chi_{LT,mod} = \chi_{LT}/f \leq \min\left(1.0,\ 1/\bar{\lambda}_{LT}^2\right)

[p57] 4.4 Cross-check of Case 2 (UK destabilising effective length). Lcr = 1.2L + 2h = 8400 + 613 = 9013 mm, zg = 0.

[p58] With C1 = 1.0 (the uniform-moment basis on which the 1.2 factor was calibrated): Mcr = 72.3 kNm, λ̄LT = 1.655, χLT = 0.365, Mb,Rd = 72.3 kNm.

[p59] With C1 = 1.348: Mcr = 97.5 kNm, Mb,Rd = 92.7 kNm. This is not adopted: for fork supports, 1.2L with C1 = 1.348 overestimates the rigorous top-flange Mcr (106.3 kNm vs 93.6 kNm, +14%).

[p60] Every route gives Mb,Rd < MEd = 96.25 kNm, so the Case 2 conclusion does not depend on the route.

[p61] For information, crediting the stabilising position in Case 1 (zg = −153.3 mm) would raise Mcr to 169.1 kNm and Mb,Rd to 136.6 kNm. This is not needed for adequacy.

[p62] Conclusions

[p63] The cross-section is Class 1 and its bending and shear resistances are adequate. LTB governs.

[p64] Moving the load from the bottom flange to top-flange level reduces Mb,Rd by 24% (109.6 → 82.9 kNm).

[p65] For Case 2 the 305×165×46 UKB is inadequate. Even full fork restraint at the supports would give only Mb,Rd ≈ 89.5 kNm. A heavier section, or lateral restraint to the top flange at the load point, is required.

[p66] C005 — Fully restrained 533×210×92 UKB, S275, 6.5 m span (ACC_26)

[p67] Result. The 533×210×92 UKB is adequate. The governing checks are bending (MEd = 539.8 kNm vs Mc,Rd = 649.0 kNm, 0.83) and web bearing at the supports (269.7 kN vs 324.3 kN, 0.83). Deflection under variable actions is 8.5 mm vs L/360 = 18.1 mm.

[p68] Verification route

[p69] ULS combination: BS EN 1990 with UK NA (less favourable of Expressions 6.10a and 6.10b).

[p70] Classification (BS EN 1993-1-1 Table 5.2); bending 6.2.5; shear 6.2.6; bending–shear 6.2.8.

[p71] Resistance of the unstiffened web to transverse forces: BS EN 1993-1-5 Section 6 (support: type (c); point load: type (a)); interaction 7.2; flange-induced buckling Section 8.

[p72] SLS vertical deflection under variable actions (BS EN 1990 6.5.3 characteristic combination; limit L/360 as specified).

[p73] Lateral–torsional buckling is not checked: the beam is fully laterally restrained (6.3.2.1(2)).

[p74] Engineering interpretation

[p75] Simply supported span L = 6.5 m; the point load acts at mid-span.

[p76] Variable actions are not storage (ψ0 = 0.7) and not independent, so q1 and Q2 act together as one leading variable action.

[p77] Supports are unstiffened with bearing length ss = 50 mm and end distance c = 0 (as specified): BS EN 1993-1-5 Figure 6.1 type (c). The point load is applied through ss = 75 mm to the top flange and resisted by web shear on both sides: type (a), with no transverse stiffeners (kF = 6).

[p78] SLS: the permanent actions occur before brittle finishes, so only the variable actions are checked.

[p79] Design data

[p80] 1. Design actions (ULS)

[p81] UK NA to BS EN 1990, Table NA.A1.2(B): γG = 1.35, γQ = 1.5, ξ = 0.925; Table NA.A1.1: ψ0 = 0.7.

[p82] Expression 6.10b governs.

[p83] M_{Ed} = \frac{F_{1,d}L^2}{8} + \frac{F_{2,d}L}{4} = \frac{63.75(6.5)^2}{8} + \frac{125.0(6.5)}{4} = 336.7 + 203.1 = 539.8\ \text{kNm}

[p85] V_{Ed} = R_{Ed} = \frac{F_{1,d}L}{2} + \frac{F_{2,d}}{2} = 207.2 + 62.5 = 269.7\ \text{kN}

[p86] For reference, the single Expression 6.10 would give MEd = 554.2 kNm and VEd = 276.6 kN. These also satisfy every check below (bending 0.85, support bearing 0.85).

[p87] 2. Section classification (Table 5.2)

[p88] ε = √(235/275) = 0.924

[p89] Flange outstand: c = (209.3 − 10.1 − 2 × 12.7)/2 = 86.9 mm; c/tf = 86.9/15.6 = 5.57 ≤ 9ε = 8.32 → Class 1.

[p90] Web in bending: c/tw = 476.5/10.1 = 47.2 ≤ 72ε = 66.6 → Class 1.

[p91] Section Class 1.

[p92] 3. Bending resistance (6.2.5)

[p93] M_{c,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{2360 \times 10^3 \times 275}{1.0} = 649.0\ \text{kNm} \geq M_{Ed} = 539.8\ \text{kNm} \quad (0.83)

[p94] 4. Shear resistance (6.2.6)

[p95] A_v = A - 2bt_f + (t_w + 2r)t_f = 11\,700 - 2(209.3)(15.6) + (10.1 + 25.4)(15.6) = 5724\ \text{mm}^2 \geq \eta h_w t_w = 1.0(501.9)(10.1) = 5069\ \text{mm}^2

[p97] V_{pl,Rd} = \frac{A_v f_y}{\sqrt{3}\gamma_{M0}} = \frac{5724 \times 275}{\sqrt{3}} = 908.7\ \text{kN} \geq V_{Ed} = 269.7\ \text{kN} \quad (0.30)

[p98] Shear buckling: hw/tw = 501.9/10.1 = 49.7 ≤ 72ε/η = 66.6, so no check is needed (6.2.6(6)).

[p99] Bending–shear: at mid-span VEd = 62.5 kN ≤ 0.5Vpl,Rd = 454 kN, so Mc,Rd is not reduced (6.2.8(2)).

[p100] 5. Web resistance to transverse forces (BS EN 1993-1-5 Section 6)

[p101] Common terms: hw = 501.9 mm; m1 = fyf bf/(fyw tw) = 209.3/10.1 = 20.72 (Eq. 6.6); m2 = 0.02(hw/tf)² = 0.02(501.9/15.6)² = 20.70 (Eq. 6.7, valid because λ̄F > 0.5 in both cases below).

[p102] 5.1 End support, type (c), ss = 50 mm, c = 0, FEd = 269.7 kN

[p103] k_F = 2 + 6\frac{s_s + c}{h_w} = 2 + 6\frac{50}{501.9} = 2.598 \leq 6, \qquad F_{cr} = 0.9k_F E\frac{t_w^3}{h_w} = 0.9(2.598)(210\,000)\frac{10.1^3}{501.9} = 1008\ \text{kN}

[p105] \ell_e = \frac{k_F E t_w^2}{2 f_{yw} h_w} = \frac{2.598(210\,000)(10.1^2)}{2(275)(501.9)} = 201.6\ \text{mm} > s_s + c = 50\ \text{mm} \Rightarrow \ell_e = 50\ \text{mm}

[p107] \ell_y = \min\left\{\ell_e + t_f\sqrt{\frac{m_1}{2} + \left(\frac{\ell_e}{t_f}\right)^2 + m_2};\ \ell_e + t_f\sqrt{m_1 + m_2}\right\} = \min\{150.3;\ 150.4\} = 150.3\ \text{mm}

[p109] \bar{\lambda}_F = \sqrt{\frac{\ell_y t_w f_{yw}}{F_{cr}}} = \sqrt{\frac{150.3(10.1)(275)}{1008 \times 10^3}} = 0.644, \qquad \chi_F = \frac{0.5}{\bar{\lambda}_F} = 0.777 \leq 1.0

[p111] L_{eff} = \chi_F \ell_y = 116.8\ \text{mm}, \qquad F_{Rd} = \frac{f_{yw}L_{eff}t_w}{\gamma_{M1}} = \frac{275(116.8)(10.1)}{1.0} = 324.3\ \text{kN} \geq 269.7\ \text{kN} \quad (0.83)

[p112] References: Eqs. (6.1)–(6.5), (6.9)–(6.11) and Figure 6.1 of BS EN 1993-1-5; for type (a) below, ly is Eq. (6.8).

[p113] 5.2 Mid-span point load, type (a), ss = 75 mm, FEd = 125.0 kN

[p114] k_F = 6 \ (\text{no transverse stiffeners}), \qquad F_{cr} = 0.9(6)(210\,000)\frac{10.1^3}{501.9} = 2328\ \text{kN}

[p116] \ell_y = s_s + 2t_f\left(1 + \sqrt{m_1 + m_2}\right) = 75 + 2(15.6)(1 + 6.436) = 307.0\ \text{mm}

[p118] \bar{\lambda}_F = \sqrt{\frac{307.0(10.1)(275)}{2328 \times 10^3}} = 0.605, \quad \chi_F = 0.826, \quad L_{eff} = 253.6\ \text{mm}, \quad F_{Rd} = 275(253.6)(10.1) = 704.5\ \text{kN} \geq 125.0\ \text{kN} \quad (0.18)

[p119] 5.3 Interaction of transverse force and bending at mid-span (BS EN 1993-1-5 7.2, Eq. 7.2). η2 = 125.0/704.5 = 0.177; conservatively η1 = MEd/(fy Wel,y/γM0) = 539.8/569.8 = 0.947.

[p120] \eta_2 + 0.8\eta_1 = 0.177 + 0.8(0.947) = 0.935 \leq 1.4

[p121] 5.4 Flange-induced buckling (BS EN 1993-1-5 Eq. 8.1, k = 0.4 for plastic moment resistance). Aw = 501.9 × 10.1 = 5069 mm²; Afc = 209.3 × 15.6 = 3265 mm².

[p122] \frac{h_w}{t_w} = 49.7 \leq k\frac{E}{f_{yf}}\sqrt{\frac{A_w}{A_{fc}}} = 0.4\frac{210\,000}{275}\sqrt{\frac{5069}{3265}} = 380.6

[p123] 6. SLS deflection under variable actions

[p124] Characteristic values q1 = 30 kN/m and Q2 = 50 kN; Iy = 55 230 × 10⁴ mm⁴.

[p125] \delta = \frac{5q_1L^4}{384EI_y} + \frac{Q_2L^3}{48EI_y} = \frac{5(30)(6500^4)}{384(210\,000)(55\,230 \times 10^4)} + \frac{50\,000(6500^3)}{48(210\,000)(55\,230 \times 10^4)} = 6.0 + 2.5 = 8.5\ \text{mm}

[p126] Limit L/360 = 6500/360 = 18.1 mm ≥ 8.5 mm, so the deflection is acceptable.

[p127] Conclusions

[p128] The 533×210×92 UKB in S275 is adequate. Bending and support web bearing govern, with about 17% reserve. No bearing stiffeners are needed at the supports or under the point load.

[p129] C007 — 457×191×82 UKB, S275, restrained at the ends and load points, 9.0 m span (ACC_26)

[p130] Result. The 457×191×82 UKB is adequate. LTB of the central segment BC governs: MEd = 383.8 kNm vs Mb,Rd = 440.6 kNm (utilisation 0.87). Cross-section bending is 0.76 and shear 0.18.

[p131] Verification route

[p132] ULS combination: BS EN 1990 + UK NA, less favourable of 6.10a and 6.10b.

[p133] Reactions, shear force and bending moment at A, B, C, D.

[p134] Classification (Table 5.2), bending (6.2.5), shear (6.2.6), bending–shear (6.2.8).

[p135] LTB of each segment between restraints (6.3.2): Mcr from NCCI SN003 with C1 for the end-moment ratio, curve per UK NA, modification factor f, Mb,Rd.

[p136] Supplementary SLS deflection under variable actions.

[p137] Engineering interpretation

[p138] Simple supports at A and D. Flexible end-plate connections give nominally pinned, torsionally restrained (fork) supports.

[p139] Secondary beams connect into the web at B and C. They provide lateral and torsional restraint there and apply their loads through the web, close to the shear centre. The loads are therefore not destabilising, and no flange-bearing (web crippling) check is needed at B, C or the supports.

[p140] Each segment AB, BC, CD has Lcr = 3000 mm with k = kw = 1.0 (as specified).

[p141] The self-weight UDL is small (3.75 kN/m), so segment moment diagrams are treated as linear for C1.

[p142] Design data

[p143] 1. Design actions

[p144] 6.10b governs (ξγG = 0.925 × 1.35 = 1.25).

[p145] R_A = 140\frac{6}{9} + 70\frac{3}{9} + \frac{3.75(9)}{2} = 93.33 + 23.33 + 16.88 = 133.5\ \text{kN}, \qquad R_D = 140\frac{3}{9} + 70\frac{6}{9} + 16.88 = 110.2\ \text{kN}

[p147] M_B = 133.5(3) - \frac{3.75(3)^2}{2} = 383.8\ \text{kNm}, \qquad M_C = 110.2(3) - \frac{3.75(3)^2}{2} = 313.8\ \text{kNm}

[p148] Shear: VA = 133.5 kN (maximum), just left of B 122.3 kN, between B and C −17.7 to −29.0 kN, VD = −110.2 kN.

[p149] 2. Classification (Table 5.2)

[p150] ε = 0.924. Flange: c = (191.3 − 9.9 − 20.4)/2 = 80.5 mm, c/tf = 5.03 ≤ 9ε = 8.32 → Class 1. Web: c/tw = 407.6/9.9 = 41.2 ≤ 72ε = 66.6 → Class 1. Section Class 1.

[p151] 3. Cross-section resistance

[p152] M_{c,Rd} = \frac{W_{pl,y}f_y}{\gamma_{M0}} = \frac{1831 \times 10^3 (275)}{1.0} = 503.5\ \text{kNm} \geq 383.8\ \text{kNm} \quad (0.76)

[p154] A_v = 10\,400 - 2(191.3)(16.0) + (9.9 + 20.4)(16.0) = 4763\ \text{mm}^2 \geq \eta h_w t_w = 4237\ \text{mm}^2, \qquad V_{pl,Rd} = \frac{4763(275)}{\sqrt{3}} = 756.3\ \text{kN} \geq 133.5\ \text{kN} \quad (0.18)

[p155] hw/tw = 428.0/9.9 = 43.2 ≤ 72ε/η = 66.6: no shear buckling (6.2.6(6)).

[p156] At B, VEd = 122.3 kN < 0.5Vpl,Rd = 378 kN: no moment reduction (6.2.8(2)).

[p157] 4. Lateral–torsional buckling (6.3.2)

[p158] 4.1 Mcr for a 3 m segment (NCCI SN003, zg = 0, k = kw = 1).

[p159] M_{cr} = C_1\frac{\pi^2EI_z}{L^2}\sqrt{\frac{I_w}{I_z} + \frac{L^2GI_t}{\pi^2EI_z}}

[p161] \frac{\pi^2EI_z}{L^2} = \frac{\pi^2(210\,000)(1871 \times 10^4)}{3000^2} = 4309\ \text{kN}, \quad \frac{I_w}{I_z} = \frac{0.922 \times 10^{12}}{1871 \times 10^4} = 49\,278\ \text{mm}^2, \quad \frac{L^2GI_t}{\pi^2EI_z} = 13\,009\ \text{mm}^2

[p163] M_{cr} = C_1 \times 4309 \times \sqrt{49\,278 + 13\,009} \times 10^{-3} = C_1 \times 1075.4\ \text{kNm}

[p164] 4.2 Segment moment ratios and C1 (SN003 table for end moments, k = 1, linear interpolation).

[p165] 4.3 Reduction factor (6.3.2.3, UK NA NA.2.17). h/b = 460.0/191.3 = 2.40, so 2 < h/b ≤ 3.1 → curve c, αLT = 0.49; λ̄LT,0 = 0.4, β = 0.75. kc = 1/√C1 (UK NA NA.2.18).

[p166] Segment BC (critical: highest and most uniform moment):

[p167] \bar{\lambda}_{LT} = \sqrt{\frac{503.5}{1186.0}} = 0.652, \quad \Phi_{LT} = 0.5[1 + 0.49(0.652 - 0.4) + 0.75(0.652)^2] = 0.721, \quad \chi_{LT} = \frac{1}{0.721 + \sqrt{0.721^2 - 0.75(0.652)^2}} = 0.855

[p169] k_c = \frac{1}{\sqrt{1.103}} = 0.952, \quad f = 1 - 0.5(1 - 0.952)[1 - 2(0.652 - 0.8)^2] = 0.977, \quad \chi_{LT,mod} = \frac{0.855}{0.977} = 0.875 \leq 1.0

[p171] M_{b,Rd} = \chi_{LT,mod}\frac{W_{pl,y}f_y}{\gamma_{M1}} = 0.875 \times 503.5 = 440.6\ \text{kNm} \geq M_{Ed} = 383.8\ \text{kNm} \quad (0.87)

[p172] Using kc from Table 6.6 (kc = 1/(1.33 − 0.33ψ) = 0.943) instead gives Mb,Rd = 442.6 kNm, which makes no practical difference.

[p173] Segment AB (and CD): λ̄LT = √(503.5/2020.6) = 0.499; χLT = 0.944; kc = 1/√1.879 = 0.730; f = 0.889; χLT,mod = 1.062 → 1.0. Mb,Rd = 503.5 kNm ≥ 383.8 kNm (0.76).

[p174] 5. Supplementary SLS check

[p175] No deflection limit is stated. The UK NA suggested limit span/360 for beams carrying brittle finishes (UK NA NA.2.23) is adopted. Under the characteristic variable loads (60 kN at B, 30 kN at C), the maximum deflection, by superposition of the point-load solutions, is 15.0 mm at 4.36 m from A. This is ≤ 9000/360 = 25.0 mm, so it is acceptable.

[p176] Conclusions

[p177] The 457×191×82 UKB in S275 is adequate. LTB of the 3 m central segment BC governs with 13% reserve.

[p178] C009 — 254×254×89 UKC, S275, eccentric bottom-flange load: combined bending and torsion, simplified method (ACC_26)

[p179] Result. The 254×254×89 UKC is adequate. The governing interaction, Eq. (6.62), gives 0.61 (Eq. (6.61) gives 0.45). LTB does not reduce the major-axis resistance (χLT,mod = 1.0).

[p180] Verification route (prescribed simplified method)

[p181] ULS actions: BS EN 1990 + UK NA, less favourable of 6.10a and 6.10b.

[p182] Torsional moment T = Fd·e resisted entirely by lateral bending of the two flanges. St Venant stiffness is ignored, and so is the minor-axis component of My caused by twist (as prescribed).

[p183] Flange lateral moment converted to an equivalent minor-axis moment of the whole section.

[p184] Classification, cross-section resistances, LTB resistance (6.3.2.3).

[p185] Member verification by 6.3.3, Eqs. (6.61) and (6.62), with NEd = 0 and interaction factors from Annex B (Table B.2, member susceptible to torsional deformation).

[p186] Rigorous torsion analysis and vertical deflection are outside the task scope.

[p187] Engineering interpretation

[p188] Supports: simply supported in bending; the end plates prevent twist; warping is free. Each flange therefore behaves as a beam bending in its own plane, simply supported at the ends.

[p189] The load hangs from the bottom flange 75 mm from the web centreline and gives no lateral restraint. Lcr = L = 4.0 m (k = kw = 1.0).

[p190] The load acts below the shear centre, which is stabilising for LTB. This is conservatively ignored (zg = 0).

[p191] T = Fd·e is replaced by equal and opposite horizontal forces Ff = T/hs at the flange centroids (hs = h − tf).

[p192] Each flange provides about half of the section's minor-axis resistance (Wpl,z ≈ 2tf b²/4). The equivalent section moment is therefore Mz,Ed = 2Mf,Ed, so Mz,Ed/Mz,Rk equals the utilisation of one flange.

[p193] Design data

[p194] 1. Design actions

[p195] 6.10a: gd = 1.35(0.9) = 1.215 kN/m; Fd = 1.5(0.7)(60) = 63.0 kN.

[p196] 6.10b: gd = 1.25(0.9) = 1.125 kN/m; Fd = 1.5(60) = 90.0 kN. 6.10b governs.

[p197] M_{y,Ed} = \frac{F_dL}{4} + \frac{g_dL^2}{8} = \frac{90(4.0)}{4} + \frac{1.125(4.0)^2}{8} = 90.0 + 2.25 = 92.25\ \text{kNm}, \qquad V_{Ed} = 45.0 + 2.25 = 47.25\ \text{kN}

[p199] T_{Ed} = F_d\,e = 90 \times 0.075 = 6.75\ \text{kNm}, \qquad h_s = h - t_f = 260.3 - 17.3 = 243.0\ \text{mm}

[p201] F_f = \frac{T_{Ed}}{h_s} = \frac{6.75}{0.243} = 27.78\ \text{kN}, \qquad M_{f,Ed} = \frac{F_f L}{4} = \frac{27.78(4.0)}{4} = 27.78\ \text{kNm (each flange)}

[p203] M_{z,Ed} = 2M_{f,Ed} = 55.56\ \text{kNm (equivalent minor-axis moment of the section)}

[p204] 2. Classification (Table 5.2)

[p205] ε = √(235/265) = 0.942

[p206] Flange: c = (256.3 − 10.3 − 25.4)/2 = 110.3 mm; c/tf = 6.38 ≤ 9ε = 8.48 → Class 1.

[p207] Web: c/tw = 200.3/10.3 = 19.4 ≤ 72ε = 67.8 → Class 1.

[p208] 3. Cross-section resistances

[p209] M_{y,Rk} = W_{pl,y}f_y = 1224 \times 10^3 (265) = 324.4\ \text{kNm}, \qquad M_{z,Rk} = W_{pl,z}f_y = 575 \times 10^3 (265) = 152.4\ \text{kNm}

[p210] Check of one flange: Wpl,f = tf b²/4 = 17.3(256.3)²/4 = 284.1 cm³, so Mf,Rd = 75.3 kNm and Mf,Ed/Mf,Rd = 0.37. This matches Mz,Ed/Mz,Rk = 0.36, confirming the equivalence.

[p211] Shear: Av = 11 300 − 2(256.3)(17.3) + (10.3 + 25.4)(17.3) = 3050 mm²; Vpl,Rd = 3050(265)/√3 = 466.6 kN ≥ 47.25 kN (0.10). There is no bending–shear interaction.

[p212] Flange lateral shear Ff/2 = 13.9 kN per flange end is negligible (flange Vpl,Rd ≈ 678 kN).

[p213] Biaxial bending at mid-span (6.2.9.1, Eq. (6.41), n = 0 so α = 2, β = 1): (92.25/324.4)² + (55.56/152.4)¹ = 0.081 + 0.365 = 0.45 ≤ 1.0.

[p214] 4. Lateral–torsional buckling resistance

[p215] Mcr from NCCI SN003 with C1 = 1.348 (central point load, k = 1), zg = 0:

[p216] M_{cr} = 1.348\frac{\pi^2(210\,000)(4857 \times 10^4)}{4000^2}\sqrt{\frac{0.717 \times 10^{12}}{4857 \times 10^4} + \frac{4000^2(81\,000)(102 \times 10^4)}{\pi^2(210\,000)(4857 \times 10^4)}} = 1.348(6292)\sqrt{14\,762 + 13\,132} \times 10^{-3} = 1416\ \text{kNm}

[p217] Curve b (rolled, h/b = 1.02 ≤ 2; UK NA NA.2.17), αLT = 0.34, λ̄LT,0 = 0.4, β = 0.75; kc = 1/√1.348 = 0.861.

[p218] \bar{\lambda}_{LT} = \sqrt{\frac{324.4}{1416}} = 0.479, \quad \Phi_{LT} = 0.599, \quad \chi_{LT} = 0.969, \quad f = 0.945, \quad \chi_{LT,mod} = \frac{0.969}{0.945} = 1.025 \Rightarrow 1.0

[p219] So χLT My,Rk/γM1 = 324.4 kNm.

[p220] 5. Member verification, 6.3.3 with NEd = 0 (Annex B, Table B.2)

[p221] Equivalent uniform moment factors (Table B.3, concentrated load between supports, Mh = 0): Cmy = 0.90 for My; Cmz = 0.90 for the flange (Mz) diagram, which is triangular from the point torque.

[p222] With NEd = 0: kyy = Cmy = 0.90; kzz = Cmz = 0.90; kyz = 0.6kzz = 0.54; kzy = 1 − 0.1λ̄z·nz/(CmLT − 0.25) = 1.0.

[p223] \frac{M_{y,Ed}}{\chi_{LT}M_{y,Rk}/\gamma_{M1}} = \frac{92.25}{324.4} = 0.284, \qquad \frac{M_{z,Ed}}{M_{z,Rk}/\gamma_{M1}} = \frac{55.56}{152.4} = 0.365

[p225] \text{(6.61):}\quad k_{yy}(0.284) + k_{yz}(0.365) = 0.90(0.284) + 0.54(0.365) = 0.453 \leq 1.0

[p227] \text{(6.62):}\quad k_{zy}(0.284) + k_{zz}(0.365) = 1.0(0.284) + 0.90(0.365) = 0.613 \leq 1.0

[p228] Conclusions

[p229] The 254×254×89 UKC in S275 is adequate for combined bending and torsion. The torsion term contributes 0.33 of the governing 0.61 (about 54%), so the flange bending caused by the 75 mm eccentricity matters more than the major-axis moment, even though My is the larger moment.

[p230] C011 — 356×368×129 UKC, S355, pin-ended column, L = 6.0 m, NEd = 3500 kN (ACC_26)

[p231] Result. The 356×368×129 UKC is adequate. Flexural buckling about the minor axis governs: Nb,z,Rd = 3672 kN ≥ NEd = 3500 kN (utilisation 0.95).

[p232] Verification route

[p233] Material strength for the flange thickness (BS EN 10025-2 via UK NA).

[p234] Classification for pure compression (Table 5.2).

[p235] Cross-section compression resistance, 6.2.4.

[p236] Flexural buckling about y–y and z–z, 6.3.1.1–6.3.1.3, with curves from Table 6.2.

[p237] Torsional buckling, 6.3.1.4, shown not to govern.

[p238] Engineering interpretation

[p239] Pinned about both axes with no intermediate restraint, so Lcr,y = Lcr,z = 6000 mm and the torsional buckling length LT = 6000 mm (ends assumed to prevent twist, warping free).

[p240] The axial load is concentric (no moments specified), so the column is in pure compression. Self-weight is taken as included in NEd.

[p241] Design data

[p242] 1. Classification (pure compression, Table 5.2)

[p243] ε = √(235/345) = 0.825

[p244] Flange outstand: c = (368.6 − 10.4 − 30.4)/2 = 163.9 mm; c/tf = 9.37. This exceeds 10ε = 8.25 but is ≤ 14ε = 11.55, so the flange is Class 3.

[p245] Web in compression: c/tw = 290.2/10.4 = 27.9. This exceeds 33ε = 27.2 but is ≤ 38ε = 31.4, so the web is Class 2.

[p246] The section is Class 3. For compression the full area is effective, so Eq. (6.10) and (6.47) use A.

[p247] 2. Cross-section resistance (6.2.4)

[p248] N_{c,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{16\,400 \times 345}{1.0} = 5658\ \text{kN} \geq 3500\ \text{kN} \quad (0.62)

[p249] 3. Flexural buckling (6.3.1)

[p250] Buckling curves (Table 6.2, rolled H, h/b = 0.965 ≤ 1.2, tf ≤ 100 mm, S355): y–y curve b (α = 0.34); z–z curve c (α = 0.49).

[p251] \lambda_1 = \pi\sqrt{\frac{E}{f_y}} = \pi\sqrt{\frac{210\,000}{345}} = 77.5, \qquad \bar{\lambda} = \frac{L_{cr}}{i\,\lambda_1}\ \text{(Eq. 6.50)}

[p253] \Phi = 0.5\left[1 + \alpha(\bar{\lambda} - 0.2) + \bar{\lambda}^2\right], \qquad \chi = \frac{1}{\Phi + \sqrt{\Phi^2 - \bar{\lambda}^2}} \leq 1.0\ \text{(Eq. 6.49)}, \qquad N_{b,Rd} = \frac{\chi A f_y}{\gamma_{M1}}\ \text{(Eq. 6.47)}

[p254] 4. Torsional buckling (6.3.1.4)

[p255] For a doubly symmetric section, i0² = iy² + iz² = 156.0² + 94.3² = 33 228 mm².

[p256] N_{cr,T} = \frac{1}{i_0^2}\left(GI_t + \frac{\pi^2EI_w}{L_T^2}\right) = \frac{1}{33\,228}\left(81\,000(153 \times 10^4) + \frac{\pi^2(210\,000)(4.18 \times 10^{12})}{6000^2}\right) = \frac{1.239 \times 10^{11} + 2.407 \times 10^{11}}{33\,228} = 10\,972\ \text{kN}

[p257] Ncr,T = 10 972 kN > Ncr,z = π²EIz/L² = 8411 kN. As a check, λ̄T = √(5658/10 972) = 0.718 gives χT = 0.713 (z–z curve) and Nb,T,Rd = 4037 kN > 3672 kN. Torsional buckling does not govern.

[p258] Conclusions

[p259] The 356×368×129 UKC in S355 is adequate as a 6.0 m pin-ended column carrying 3500 kN. Minor-axis flexural buckling governs with 5% reserve. Note that fy = 345 N/mm², not 355, because tf > 16 mm.

[p260] C012 — 305×305×97 UKC, S275, column with mid-height tie, NEd = 2850 kN (ACC_26)

[p261] Result. The 305×305×97 UKC is adequate. Minor-axis flexural buckling between the end and the tie governs: Nb,z,Rd = 2946 kN ≥ 2850 kN (0.97). Major-axis buckling over the full height is almost as critical (2967 kN, 0.96).

[p262] Verification route

[p263] Material strength (BS EN 10025-2 via UK NA) and classification for pure compression (Table 5.2).

[p264] Cross-section resistance, 6.2.4.

[p265] Flexural buckling: y–y over 6.0 m, z–z over 3.0 m (6.3.1.1–6.3.1.3, Table 6.2).

[p266] Torsional buckling over 3.0 m (6.3.1.4), using the torsional restraint from the tie.

[p267] Engineering interpretation

[p268] End restraints hold position but not direction (pinned), so Lcr,y = 6000 mm.

[p269] The mid-height tie restrains position for z–z buckling but not direction, so Lcr,z = 3000 mm. It also provides torsional restraint, so LT = 3000 mm.

[p270] The load is concentric (pure compression), with self-weight taken as included in NEd.

[p271] Design data

[p272] 1. Classification (pure compression)

[p273] ε = √(235/275) = 0.924

[p274] Flange: c = (305.3 − 9.9 − 30.4)/2 = 132.5 mm; c/tf = 8.60. This exceeds 9ε = 8.32 but is ≤ 10ε = 9.24, so the flange is Class 2.

[p275] Web: c/tw = 246.7/9.9 = 24.9 ≤ 33ε = 30.5, so the web is Class 1.

[p276] The section is Class 2 (gross area effective).

[p277] 2. Cross-section resistance (6.2.4)

[p278] N_{c,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{12\,300 \times 275}{1.0} = 3382.5\ \text{kN} \geq 2850\ \text{kN} \quad (0.84)

[p279] 3. Flexural buckling (6.3.1)

[p280] λ1 = π√(210 000/275) = 86.8. Curves (Table 6.2, rolled H, h/b = 1.01 ≤ 1.2, tf ≤ 100 mm): y–y curve b (α = 0.34); z–z curve c (α = 0.49). Equations (6.47), (6.49), (6.50) as in C011.

[p281] Worked line for z–z:

[p282] \bar{\lambda}_z = \frac{3000}{76.9 \times 86.8} = 0.449, \quad \Phi_z = 0.5[1 + 0.49(0.449 - 0.2) + 0.449^2] = 0.662, \quad \chi_z = \frac{1}{0.662 + \sqrt{0.662^2 - 0.449^2}} = 0.871

[p284] N_{b,z,Rd} = \frac{\chi_z A f_y}{\gamma_{M1}} = 0.871 \times 3382.5 = 2946\ \text{kN} \geq 2850\ \text{kN}

[p285] 4. Torsional buckling (6.3.1.4), LT = 3000 mm

[p286] i0² = 134.0² + 76.9² = 23 870 mm².

[p287] N_{cr,T} = \frac{1}{23\,870}\left(81\,000(91.2 \times 10^4) + \frac{\pi^2(210\,000)(1.56 \times 10^{12})}{3000^2}\right) = \frac{7.39 \times 10^{10} + 3.593 \times 10^{11}}{23\,870} = 18\,145\ \text{kN}

[p288] λ̄T = √(3382.5/18 145) = 0.432, so χT = 0.880 (z–z curve) and Nb,T,Rd = 2978 kN > 2946 kN. Torsional buckling does not govern.

[p289] Conclusions

[p290] The 305×305×97 UKC in S275 is adequate. The mid-height tie works well: it halves the z–z length, so both axes reach almost the same capacity. Without the tie (Lcr,z = 6.0 m), Nb,z,Rd would fall well below 2850 kN.

[p291] C013 — 203×203×46 UKC, S275, compression plus biaxial bending, L = 5.0 m (ACC_24)

[p292] Result. The 203×203×46 UKC is adequate. The governing member interaction is Eq. (6.62) by Annex B: 0.96 ≤ 1.0. Minor-axis flexural buckling (nz = 0.77) dominates this term. The Annex A cross-check gives 0.88.

[p293] Verification route

[p294] Material and classification under the combined actions (Table 5.2).

[p295] Cross-section resistance under N + My + Mz: 6.2.9.1, Eqs. (6.33)–(6.41).

[p296] Flexural buckling resistances Nb,y,Rd and Nb,z,Rd: 6.3.1.

[p297] LTB resistance Mb,Rd: Mcr by NCCI SN003, χLT by 6.3.2.3 with UK NA curves and f.

[p298] Member interaction: 6.3.3 Eqs. (6.61)/(6.62) with Annex B (Method 2, Table B.2 for a member susceptible to torsional deformation). Annex A (Method 1) is used as a cross-check. The UK NA permits either method.

[p299] Engineering interpretation

[p300] Pinned in both planes: Lcr,y = Lcr,z = 5000 mm. The LTB length is also 5000 mm, with fork conditions at the ends (k = kw = 1).

[p301] Both moment diagrams are linear from zero to the end value, so ψy = ψz = 0. The same diagram applies between lateral restraints for LTB (ψLT = 0).

[p302] The axial force is constant, NEd = 590 kN. The member is an open I-section, so it is susceptible to torsional deformation (Table B.2 applies).

[p303] The critical cross-section is the end carrying My = 30 kNm and Mz = 1 kNm.

[p304] Design data

[p305] Characteristic resistances: NRk = 5870 × 275 = 1614 kN; My,Rk = 497 × 275 = 136.7 kNm; Mz,Rk = 231 × 275 = 63.5 kNm.

[p306] 1. Classification (Table 5.2)

[p307] ε = 0.924

[p308] Flange: c = (203.6 − 7.2 − 20.4)/2 = 88.0 mm; c/tf = 8.00 ≤ 9ε = 8.32 → Class 1.

[p309] Web: NEd/(fy d tw) = 590 000/(275 × 160.8 × 7.2) = 1.85 > 1, so the whole web is in compression. c/tw = 22.3 ≤ 33ε = 30.5 → Class 1.

[p310] The section is Class 1, so plastic resistances apply.

[p311] 2. Cross-section resistance (6.2.9.1)

[p312] n = \frac{N_{Ed}}{N_{pl,Rd}} = \frac{590}{1614} = 0.366, \qquad a = \frac{A - 2bt_f}{A} = \frac{5870 - 2(203.6)(11.0)}{5870} = 0.237 \leq 0.5

[p314] M_{N,y,Rd} = M_{pl,y,Rd}\frac{1 - n}{1 - 0.5a} = 136.7\frac{0.634}{0.882} = 98.4\ \text{kNm} \quad \text{(6.36)}

[p316] n > a:\quad M_{N,z,Rd} = M_{pl,z,Rd}\left[1 - \left(\frac{n - a}{1 - a}\right)^2\right] = 63.5\left[1 - \left(\frac{0.129}{0.763}\right)^2\right] = 61.7\ \text{kNm} \quad \text{(6.38)}

[p318] \left[\frac{M_{y,Ed}}{M_{N,y,Rd}}\right]^{2} + \left[\frac{M_{z,Ed}}{M_{N,z,Rd}}\right]^{\beta} = \left(\frac{30}{98.4}\right)^2 + \left(\frac{1}{61.7}\right)^{1.83} = 0.093 + 0.001 = 0.094 \leq 1.0 \quad \text{(6.41), } \alpha = 2,\ \beta = 5n = 1.83

[p319] 3. Flexural buckling (6.3.1)

[p320] λ1 = π√(210 000/275) = 86.8. Curves (Table 6.2, h/b = 1.00 ≤ 1.2): y–y curve b (α = 0.34); z–z curve c (α = 0.49).

[p321] 4. LTB resistance (6.3.2)

[p322] Mcr (NCCI SN003, ψ = 0, so C1 = 1.879; zg = 0):

[p323] M_{cr} = 1.879\frac{\pi^2(210\,000)(1548 \times 10^4)}{5000^2}\sqrt{\frac{0.143 \times 10^{12}}{1548 \times 10^4} + \frac{5000^2(81\,000)(22.2 \times 10^4)}{\pi^2(210\,000)(1548 \times 10^4)}} = 1.879(1283.4)\sqrt{9238 + 14\,012} \times 10^{-3} = 367.7\ \text{kNm}

[p324] Curve b (h/b ≤ 2, UK NA NA.2.17), λ̄LT,0 = 0.4, β = 0.75; kc = 1/√C1 = 0.730 (NA.2.18).

[p325] \bar{\lambda}_{LT} = \sqrt{\frac{136.7}{367.7}} = 0.610, \quad \Phi_{LT} = 0.675, \quad \chi_{LT} = 0.913, \quad f = 0.875, \quad \chi_{LT,mod} = 1.044 \Rightarrow 1.0

[p326] So χLT My,Rk/γM1 = 136.7 kNm.

[p327] 5. Member interaction, 6.3.3 with Annex B (Method 2)

[p328] Equivalent uniform moment factors (Table B.3, linear diagrams, ψ = 0): Cmy = Cmz = CmLT = 0.6 + 0.4ψ = 0.60 (≥ 0.4).

[p329] n_y = \frac{N_{Ed}}{\chi_y N_{Rk}/\gamma_{M1}} = \frac{590}{1306.9} = 0.451, \qquad n_z = \frac{590}{762.4} = 0.774

[p330] Interaction factors (Table B.1 for kyy, kzz; Table B.2 for kzy; Class 1):

[p331] k_{yy} = C_{my}[1 + (\bar{\lambda}_y - 0.2)n_y] = 0.6[1 + 0.453(0.451)] = 0.723 \leq C_{my}(1 + 0.8n_y) = 0.817

[p333] k_{zz} = C_{mz}[1 + (2\bar{\lambda}_z - 0.6)n_z] = 0.6[1 + 1.645(0.774)] = 1.364 > C_{mz}(1 + 1.4n_z) = 1.250 \Rightarrow k_{zz} = 1.250, \qquad k_{yz} = 0.6k_{zz} = 0.750

[p335] k_{zy} = \max\left\{1 - \frac{0.1\bar{\lambda}_z n_z}{C_{mLT} - 0.25};\ 1 - \frac{0.1n_z}{C_{mLT} - 0.25}\right\} = \max\{0.752;\ 0.779\} = 0.779

[p336] Moment ratios: My,Ed/(χLT My,Rk/γM1) = 30/136.7 = 0.219; Mz,Ed/(Mz,Rk/γM1) = 1/63.5 = 0.016.

[p337] \text{(6.61):}\quad 0.451 + 0.723(0.219) + 0.750(0.016) = 0.451 + 0.159 + 0.012 = 0.622 \leq 1.0

[p339] \text{(6.62):}\quad 0.774 + 0.779(0.219) + 1.250(0.016) = 0.774 + 0.171 + 0.020 = 0.964 \leq 1.0

[p340] Cross-check by Annex A (Method 1). Inputs: Ncr,y = 3787 kN, Ncr,z = 1283 kN, Ncr,T = 2866 kN, aLT = 0.995, λ̄0 = 0.836 (C1 = 1). Results: Cmy = 0.874, Cmz = 0.735, CmLT = 1.160; kyy = 1.189, kyz = 1.205, kzy = 0.425, kzz = 0.931. This gives (6.61) = 0.73 and (6.62) = 0.88, so the verdict is the same.

[p341] Conclusions

[p342] The 203×203×46 UKC in S275 is adequate for 590 kN with 30 kNm major-axis and 1 kNm minor-axis moments over 5.0 m. The margin is small (4% by Annex B). It is driven by minor-axis buckling, so a mid-height minor-axis restraint would be the most effective improvement if more capacity were needed.

[p343] C014 — 457×191×67 UKB, S355, axial compression plus mid-span load, restrained at mid-span (ACC_24)

[p344] Result. The 457×191×67 UKB is adequate. The section is Class 3 (web just inside the Class 3 limit). The governing member check is Eq. (6.62): 0.87 ≤ 1.0. Eq. (6.61) gives 0.70, and the cross-section stress check gives 0.68.

[p345] Verification route

[p346] Design actions: My,Ed and VEd from the given ULS loads; NEd = 1100 kN constant.

[p347] Classification under combined N + My (Table 5.2). Flange checked as an outstand. Web checked with α (Class 1/2) and with the elastic stress ratio ψ (Class 3).

[p348] Cross-section resistance for a Class 3 section: 6.2.9.2, Eq. (6.42).

[p349] Flexural buckling about y–y (6.0 m) and z–z (3.0 m), plus torsional buckling (3.0 m): 6.3.1.

[p350] LTB of segment AB (3.0 m): Mcr by NCCI SN003, χLT by 6.3.2.3 (UK NA).

[p351] Member interaction 6.3.3, Eqs. (6.61)/(6.62), Annex B (Class 3 expressions, Table B.2).

[p352] Engineering interpretation

[p353] Pinned at A and C in both planes: Lcr,y = 6000 mm. The secondary beam at B restrains lateral movement and twist, so Lcr,z = 3000 mm, LT = 3000 mm and the LTB segment length is 3000 mm.

[p354] The point load arrives through the secondary-beam connection to the web, at the restrained point B. It is therefore not destabilising, and no web-bearing check is needed.

[p355] In segment AB the moment rises from 0 at A to 146.1 kNm at B. It is almost linear (75.1 kNm at the quarter point vs 73.1 kNm linear), so ψ = 0 is used for C1 and CmLT.

[p356] Design data

[p357] 1. Design actions

[p358] M_{y,Ed} = \frac{F_{d,1}L}{4} + \frac{F_{d,2}L^2}{8} = \frac{92(6.0)}{4} + \frac{1.8(6.0)^2}{8} = 138.0 + 8.1 = 146.1\ \text{kNm}, \qquad V_{Ed} = 46.0 + 5.4 = 51.4\ \text{kN}

[p359] 2. Classification (Table 5.2), ε = √(235/355) = 0.814

[p360] Flange outstand: c = (189.9 − 8.5 − 20.4)/2 = 80.5 mm; c/tf = 6.34 ≤ 9ε = 7.32 → Class 1.

[p361] Web (c = d = 407.6 mm, c/tw = 47.95):

[p362] \alpha = \frac{1}{2}\left(1 + \frac{N_{Ed}}{f_y c\,t_w}\right) = \frac{1}{2}\left(1 + \frac{1100 \times 10^3}{355(407.6)(8.5)}\right) = 0.947 \Rightarrow \text{Class 2 limit } \frac{456\varepsilon}{13\alpha - 1} = 32.8 < 47.95

[p363] Elastic stresses at the ends of the flat web (±d/2 = ±203.8 mm):

[p364] \sigma_N = \frac{N_{Ed}}{A} = \frac{1100 \times 10^3}{8550} = 128.7\ \text{N/mm}^2, \qquad \sigma_M = \frac{M_{y,Ed}(d/2)}{I_y} = \frac{146.1 \times 10^6 (203.8)}{29\,380 \times 10^4} = 101.3\ \text{N/mm}^2

[p366] \psi = \frac{128.7 - 101.3}{128.7 + 101.3} = \frac{27.3}{230.0} = 0.119, \qquad \text{Class 3 limit} = \frac{42\varepsilon}{0.67 + 0.33\psi} = \frac{34.17}{0.709} = 48.2 \geq 47.95

[p367] The web is Class 3, so the section is Class 3: use A and Wel,y. The margin is only 0.5%. Classifying the web for pure compression instead (42ε = 34.2) would make it Class 4 and require effective properties to BS EN 1993-1-5. The design-stress distribution used here is the basis of Table 5.2.

[p368] 3. Cross-section resistance (6.2.9.2, Class 3)

[p369] \sigma_{x,Ed} = \frac{N_{Ed}}{A} + \frac{M_{y,Ed}}{W_{el,y}} = 128.7 + \frac{146.1 \times 10^6}{1296 \times 10^3} = 128.7 + 112.7 = 241.4\ \text{N/mm}^2 \leq \frac{f_y}{\gamma_{M0}} = 355 \quad (0.68)

[p370] Shear: Av = 8550 − 2(189.9)(12.7) + (8.5 + 20.4)(12.7) = 4094 mm², so Vpl,Rd = 4094(355)/√3 = 839 kN ≫ 51.4 kN. hw/tw = 50.4 ≤ 72ε/η = 58.6, so there is no shear buckling. There is no M–V interaction.

[p371] 4. Buckling resistances to compression (6.3.1)

[p372] NRk = Afy = 8550 × 355 = 3035 kN; λ1 = π√(210 000/355) = 76.4. Curves (Table 6.2, rolled I, h/b = 2.39 > 1.2, tf ≤ 40 mm): y–y curve a (α = 0.21); z–z curve b (α = 0.34).

[p373] Torsional buckling uses i0² = 185² + 41.2² = 35 922 mm²:

[p374] N_{cr,T} = \frac{1}{i_0^2}\left(GI_t + \frac{\pi^2EI_w}{L_T^2}\right) = \frac{81\,000(37.1 \times 10^4) + \pi^2(210\,000)(0.705 \times 10^{12})/3000^2}{35\,922} = 5356\ \text{kN} > N_{cr,z} = 3344\ \text{kN}

[p375] Torsional buckling does not govern.

[p376] 5. LTB resistance, segment AB (6.3.2)

[p377] Mcr with C1 = 1.879 (ψ = 0, NCCI SN003), k = kw = 1, zg = 0:

[p378] M_{cr} = 1.879\frac{\pi^2(210\,000)(1452 \times 10^4)}{3000^2}\sqrt{\frac{0.705 \times 10^{12}}{1452 \times 10^4} + \frac{3000^2(81\,000)(37.1 \times 10^4)}{\pi^2(210\,000)(1452 \times 10^4)}} = 1.879(3344)\sqrt{48\,554 + 8987} \times 10^{-3} = 1507\ \text{kNm}

[p379] Class 3, so Wy = Wel,y and My,Rk = 1296 × 355 = 460.1 kNm. Curve c (h/b = 2.39, UK NA NA.2.17), αLT = 0.49; kc = 1/√1.879 = 0.730.

[p380] \bar{\lambda}_{LT} = \sqrt{\frac{460.1}{1507}} = 0.553, \quad \Phi_{LT} = 0.652, \quad \chi_{LT} = 0.914, \quad f = 0.881, \quad \chi_{LT,mod} = 1.037 \Rightarrow 1.0

[p381] 6. Member interaction (6.3.3, Annex B, Class 3)

[p382] Moment factors (Table B.3): Cmy = 0.90 (whole span between y–y supports, dominated by the central point load, Mh = 0); CmLT = 0.6 + 0.4(0) = 0.60 for segment AB.

[p383] n_y = \frac{1100}{2872} = 0.383, \qquad n_z = \frac{1100}{1903} = 0.578, \qquad \frac{M_{y,Ed}}{\chi_{LT}M_{y,Rk}/\gamma_{M1}} = \frac{146.1}{460.1} = 0.318

[p385] k_{yy} = C_{my}(1 + 0.6\bar{\lambda}_y n_y) = 0.90[1 + 0.6(0.424)(0.383)] = 0.988 \leq C_{my}(1 + 0.6n_y) = 1.107

[p387] k_{zy} = \max\left\{1 - \frac{0.05\bar{\lambda}_z n_z}{C_{mLT} - 0.25};\ 1 - \frac{0.05n_z}{C_{mLT} - 0.25}\right\} = \max\{0.921;\ 0.917\} = 0.921

[p389] \text{(6.61):}\quad 0.383 + 0.988(0.318) = 0.697 \leq 1.0, \qquad \text{(6.62):}\quad 0.578 + 0.921(0.318) = 0.870 \leq 1.0

[p390] Sensitivity: taking Cmy = 0.95 (the UDL form) raises Eq. (6.61) to 0.71. Eq. (6.62) is unchanged.

[p391] Conclusions

[p392] The 457×191×67 UKB in S355 is adequate for NEd = 1100 kN with the 92 kN mid-span load. The governing interaction is driven by minor-axis buckling between A and B. The web classification is borderline Class 3/4, which should be noted if loads increase.

[p393] C015 — 203×203×46 UKC, S275, column in simple construction, levels 1–2 (ACC_26)

[p394] Result. The 203×203×46 UKC is adequate between levels 1 and 2. The simplified interaction for columns in simple construction gives 0.77 + 0.10 + 0.01 = 0.88 ≤ 1.0, governed by minor-axis buckling under NEd = 589 kN.

[p395] Verification route

[p396] Axial force below level 2 = upper-storey compression + the three beam reactions.

[p397] Nominal moments from the beam reactions acting 100 mm from the column face (NCCI SN005, simple construction).

[p398] Distribution of the nominal moments between the column lengths above and below level 2 by relative stiffness (SN005 rule: equal split only when the stiffness ratio ≤ 1.5).

[p399] Resistances: Nb,y,Rd and Nb,z,Rd (6.3.1), Mb,Rd (6.3.2, Mcr by NCCI SN003), Mz,cb,Rd = Wpl,z fy/γM1.

[p400] Simplified interaction for columns in simple construction (NCCI SN048b): NEd/Nmin,b,Rd + My,Ed/Mb,Rd + 1.5Mz,Ed/Mz,cb,Rd ≤ 1.0.

[p401] Engineering interpretation

[p402] Simple construction: flexible end-plate beam connections transmit only shear, applied at a nominal eccentricity. The base is nominally pinned. The column is continuous through level 2 with the same section above and below.

[p403] Restraint in both directions at each floor and none in between: Lcr,y = Lcr,z = LLT = 5000 mm for the 1–2 length.

[p404] Beam 2 bears on a flange face, so ey = h/2 + 100 mm. Beams 1 and 3 bear on opposite web faces, so ez = tw/2 + 100 mm and their moments partly cancel.

[p405] The nominal moments act only at level 2 (base pinned), so the moment in the 1–2 length falls from its level-2 value to zero at the base. LTB is conservatively assessed with C1 = 1.0.

[p406] Column self-weight is not given. It is about 3 kN at ULS (under 0.5% of NEd), so it is neglected.

[p407] Design data

[p408] 1. Design axial force

[p409] N_{Ed} = N_{2-3,Ed} + F_{1,d} + F_{2,d} + F_{3,d} = 377 + 37 + 147 + 28 = 589\ \text{kN}

[p410] 2. Nominal moments at level 2 (NCCI SN005)

[p411] e_y = \frac{h}{2} + 100 = 101.6 + 100 = 201.6\ \text{mm}, \qquad e_z = \frac{t_w}{2} + 100 = 3.6 + 100 = 103.6\ \text{mm}

[p413] M_{y,2} = F_{2,d}e_y = 147(0.2016) = 29.64\ \text{kNm}, \qquad M_{z,2} = (F_{1,d} - F_{3,d})e_z = (37 - 28)(0.1036) = 0.93\ \text{kNm}

[p414] 3. Distribution to the 1–2 length

[p415] The same section is used above (3.0 m) and below (5.0 m). The stiffness ratio is (EI/3.0)/(EI/5.0) = 1.67 > 1.5, so the moment is divided in proportion to stiffness, not equally.

[p416] \text{share below} = \frac{1/5.0}{1/5.0 + 1/3.0} = 0.375, \qquad M_{y,Ed} = 0.375(29.64) = 11.11\ \text{kNm}, \qquad M_{z,Ed} = 0.375(0.93) = 0.35\ \text{kNm}

[p417] 4. Resistances

[p418] Compression (6.3.1; curves b about y–y and c about z–z, h/b ≤ 1.2; λ1 = 86.8):

[p419] \bar{\lambda}_y = \frac{5000}{88.2(86.8)} = 0.653 \Rightarrow \chi_y = 0.810,\ N_{b,y,Rd} = 1307\ \text{kN}; \qquad \bar{\lambda}_z = \frac{5000}{51.3(86.8)} = 1.123 \Rightarrow \chi_z = 0.472,\ N_{b,z,Rd} = 762.4\ \text{kN}

[p420] So Nmin,b,Rd = 762.4 kN.

[p421] LTB (NCCI SN003 with C1 = 1.0, L = 5000 mm, zg = 0):

[p422] M_{cr} = 1.0\frac{\pi^2EI_z}{L^2}\sqrt{\frac{I_w}{I_z} + \frac{L^2GI_t}{\pi^2EI_z}} = 1283.4\sqrt{9238 + 14\,012} \times 10^{-3} = 195.7\ \text{kNm}

[p424] \bar{\lambda}_{LT} = \sqrt{\frac{136.7}{195.7}} = 0.836, \quad \Phi_{LT} = 0.5[1 + 0.34(0.436) + 0.75(0.836)^2] = 0.836, \quad \chi_{LT} = 0.797, \quad f = 1.0\ (k_c = 1.0)

[p426] M_{b,Rd} = 0.797 \times 136.7 = 109.0\ \text{kNm}, \qquad M_{z,cb,Rd} = \frac{W_{pl,z}f_y}{\gamma_{M1}} = 231 \times 10^3(275) = 63.5\ \text{kNm}

[p427] Curve b and λ̄LT,0 = 0.4, β = 0.75 (UK NA NA.2.17).

[p428] 5. Simplified interaction (NCCI SN048b)

[p429] \frac{N_{Ed}}{N_{min,b,Rd}} + \frac{M_{y,Ed}}{M_{b,Rd}} + 1.5\frac{M_{z,Ed}}{M_{z,cb,Rd}} = \frac{589}{762.4} + \frac{11.11}{109.0} + 1.5\frac{0.35}{63.5} = 0.773 + 0.102 + 0.008 = 0.883 \leq 1.0

[p430] Sensitivity: using C1 = 1.88 for the triangular moment diagram gives Mb,Rd = 136.7 kNm and a total of 0.862. The conclusion does not change.

[p431] Cross-section check at level 2 (6.2.1(7), linear): 589/1614 + 11.11/136.7 + 0.35/63.5 = 0.365 + 0.081 + 0.006 = 0.45 ≤ 1.0.

[p432] Conclusions

[p433] The 203×203×46 UKC in S275 is adequate for the 5.0 m length between levels 1 and 2. The stiffer 3.0 m length above attracts 62.5% of the nominal moment, which keeps the moments in the critical lower length small.

[p434] C017 — Partial-depth end plate, 406×178×74 UKB to 305×305×137 UKC web: tying force 175 kN (ACC_26)

[p435] Result. The joint is adequate for the 175 kN tying force. The weakest component is the end plate in bending (T-stub mode 1): 380.4 kN, utilisation 0.46. The more conservative mode 1 expression gives 304.9 kN (0.57).

[p436] Verification route (SCI P358, structural integrity checks)

[p437] Detailing check (P358 recommended details).

[p438] End plate and bolts in tension: equivalent T-stub, BS EN 1993-1-8 6.2.4 and Table 6.2 (modes 1, 2, 3). Effective lengths from Table 6.6 patterns for the bolt group.

[p439] Supported beam web in tension.

[p440] Supporting column web in tension, using the P358 yield-line expression for a web loaded through a bolt group.

[p441] Fillet welds, end plate to beam web, in tension.

[p442] All tying resistances use ultimate strengths fu with the structural-integrity partial factor γMu = 1.1 (SCI P358). This value is consistent with γM2 = 1.1 for fracture in the UK NA to BS EN 1993-1-1.

[p443] Engineering interpretation

[p444] The tying force is an accidental-situation (structural integrity) action and is checked alone, not combined with shear.

[p445] The end plate is 150 × 10 × 290 mm (hp = 40 + 3 × 70 + 40). It has 4 rows of 2 M20 8.8 bolts at 90 mm cross centres and is welded to the beam web only (no flange welds). The whole plate acts as one T-stub, with its "flange" yielding about the weld toes.

[p446] No washers (as specified): dw = width across points of the M20 nut or head = 32.95 mm, so ew = dw/4 = 8.24 mm (Table 6.2 note). This gives the lower mode 1 resistance.

[p447] The column web is loaded in tension by the bolt group, so it bends out of plane. Its resistance comes from a yield-line mechanism within the depth between root radii, d = 246.7 mm.

[p448] Design data

[p449] 1. Detailing (SCI P358)

[p450] hp = 290 mm ≥ 0.6hb = 0.6(412.8) = 248 mm ✓ (adequate torsional restraint to the beam).

[p451] tp = 10 mm with M20 8.8 bolts is the P358 standard detail. It keeps the plate thin enough for ductility: tp ≤ 0.36d√(fub/fy) = 0.36(20)√(800/275) = 12.3 mm ✓.

[p452] Cross centres 90 mm and plate width 150 mm match the P358 standard; e = (150 − 90)/2 = 30 mm, e1 = 40 mm, p = 70 mm ✓.

[p453] 2. End plate and bolts in tension (T-stub, BS EN 1993-1-8 Table 6.2)

[p454] Geometry (Figure 6.2):

[p455] m = \frac{g - t_{w,b} - 2(0.8s)}{2} = \frac{90 - 9.5 - 2(0.8)(6)}{2} = 35.45\ \text{mm}, \qquad e = 30\ \text{mm}, \qquad n = \min(e;\ 1.25m) = 30\ \text{mm}

[p456] Effective length of the 4-row group (Table 6.6 patterns, end rows next to the free plate edge with e1 = 40 mm):

[p457] \Sigma\ell_{eff,nc} = 2\min\{2m + 0.625e + 0.5p;\ e_1 + 0.5p\} + 2p = 2\min\{124.6;\ 75\} + 2(70) = 290\ \text{mm}

[p459] \Sigma\ell_{eff,cp} = 2\min\{\pi m + p;\ 2e_1 + p\} + 2(2p) = 2(150) + 280 = 580\ \text{mm}

[p460] The group non-circular pattern governs and equals the plate depth: Σleff,1 = Σleff,2 = 290 mm = hp. The sum of individual-row patterns is larger (618 mm).

[p461] M_{pl,1,Rd} = M_{pl,2,Rd} = \frac{0.25\,\Sigma\ell_{eff}\,t_p^2 f_{u,p}}{\gamma_{Mu}} = \frac{0.25(290)(10^2)(410)}{1.1} = 2.702\ \text{kNm}

[p462] Bolt tension resistance (Table 3.4, k2 = 0.9, with γMu for tying):

[p463] F_{t,Rd,u} = \frac{k_2 f_{ub} A_s}{\gamma_{Mu}} = \frac{0.9(800)(245)}{1.1} = 160.4\ \text{kN}, \qquad \Sigma F_{t,Rd,u} = 8(160.4) = 1283\ \text{kN}

[p464] Mode 1, complete yielding of the plate (method 2, ew = 8.24 mm):

[p465] F_{T,1,Rd} = \frac{(8n - 2e_w)M_{pl,1,Rd}}{2mn - e_w(m + n)} = \frac{(240 - 16.48)(2.702 \times 10^6)}{2(35.45)(30) - 8.24(65.45)} = \frac{6.040 \times 10^8}{1587.7} = 380.4\ \text{kN}

[p466] Method 1 (4Mpl,1,Rd/m) gives 304.9 kN, as a conservative check.

[p467] Mode 2, bolt failure with plate yielding:

[p468] F_{T,2,Rd} = \frac{2M_{pl,2,Rd} + n\Sigma F_{t,Rd,u}}{m + n} = \frac{2(2.702 \times 10^6) + 30(1283 \times 10^3)}{65.45} = 670.6\ \text{kN}

[p469] Mode 3, bolt failure: FT,3,Rd = ΣFt,Rd,u = 1283 kN.

[p470] End plate and bolts: FRd = min(380.4; 670.6; 1283) = 380.4 kN ≥ 175 kN (0.46).

[p471] 3. Supported beam web in tension

[p472] F_{Rd} = \frac{t_{w,b}\,h_p\,f_{u,b}}{\gamma_{Mu}} = \frac{9.5(290)(410)}{1.1} = 1027\ \text{kN} \geq 175\ \text{kN} \quad (0.17)

[p473] 4. Supporting column web in tension (P358 yield-line expression)

[p474] M_{pl,Rd,u} = \frac{f_{u,c}t_{w,c}^2}{4\gamma_{Mu}} = \frac{410(13.8^2)}{4(1.1)} = 17\,746\ \text{Nmm/mm}

[p476] \beta_1 = \frac{g}{d} = \frac{90}{246.7} = 0.365, \qquad \gamma_1 = \frac{d_0}{d} = \frac{22}{246.7} = 0.089, \qquad \eta_1 = \frac{(n_1 - 1)p}{d} = \frac{3(70)}{246.7} = 0.851

[p478] F_{Rd,u} = \frac{8M_{pl,Rd,u}}{1 - \beta_1}\left[\eta_1 + 1.5(1 - \beta_1)^{0.5}(1 - \gamma_1)^{0.5}\right] = \frac{8(17\,746)}{0.635}\left[0.851 + 1.5(0.797)(0.954)\right] = 445.3\ \text{kN} \geq 175\ \text{kN} \quad (0.39)

[p479] 5. Welds, end plate to beam web, in tension

[p480] Effective length per weld: leff = hp − 2a = 290 − 8.4 = 281.6 mm (BS EN 1993-1-8 4.5.1). Simplified method (4.5.3.3), βw = 0.85 for S275 (Table 4.1):

[p481] f_{vw,u} = \frac{f_u}{\sqrt{3}\beta_w\gamma_{Mu}} = \frac{410}{\sqrt{3}(0.85)(1.1)} = 253.2\ \text{N/mm}^2, \qquad F_{w,Rd,u} = 2\,\ell_{eff}\,a\,f_{vw,u} = 2(281.6)(4.2)(253.2) = 598.9\ \text{kN} \geq 175\ \text{kN} \quad (0.29)

[p482] The welds are not full strength relative to the web (that would need a ≈ 5.7 mm, about an 8 mm leg). They are adequate for the specified tying force.

[p483] Conclusions

[p484] The partial-depth end plate joint resists the 175 kN tying force. End-plate bending governs, with more than 2× reserve, followed by the column web. All P358 detailing rules are met.


Table 1


Case | File | Member / joint | Governing check | Utilisation | Verdict

C001 | ACC_24 | 305×165×46 UKB S275, 7.0 m, end restraint to bottom flange only | LTB: Mb,Rd = 109.6 kNm (Case 1) / 82.9 kNm (Case 2) vs MEd = 96.3 kNm | 0.88 / 1.16 | Case 1 OK; Case 2 not adequate

C005 | ACC_26 | 533×210×92 UKB S275, 6.5 m, fully restrained | Bending 539.8/649.0 kNm; support web bearing 269.7/324.3 kN | 0.83 | OK

C007 | ACC_26 | 457×191×82 UKB S275, 9.0 m, restrained at load points | LTB of segment BC: 383.8/440.6 kNm | 0.87 | OK

C009 | ACC_26 | 254×254×89 UKC S275, 4.0 m, eccentric bottom-flange load | Bending + torsion, Eq. (6.62) | 0.61 | OK

C011 | ACC_26 | 356×368×129 UKC S355, 6.0 m pin-ended column | Flexural buckling z–z: 3500/3672 kN | 0.95 | OK

C012 | ACC_26 | 305×305×97 UKC S275, 6.0 m, tie at mid-height | Flexural buckling z–z: 2850/2946 kN | 0.97 | OK

C013 | ACC_24 | 203×203×46 UKC S275, 5.0 m, N + My + Mz | Annex B Eq. (6.62) | 0.96 | OK

C014 | ACC_24 | 457×191×67 UKB S355, 6.0 m, N + mid-span load (Class 3) | Annex B Eq. (6.62) | 0.87 | OK

C015 | ACC_26 | 203×203×46 UKC S275, simple-construction column | NCCI SN048b interaction | 0.88 | OK

C017 | ACC_26 | Partial-depth end plate to column web, tying 175 kN | End plate T-stub mode 1: 380.4 kN | 0.46 | OK


Table 2


Item | Value | Source

Section 305×165×46 UKB | h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm | SCI P363 (Blue Book)

Properties | A = 58.7 cm², Iz = 896 cm⁴, Wpl,y = 720 cm³, It = 22.1 cm⁴, Iw = 0.195 dm⁶ | SCI P363

Steel S275, tf = 11.8 mm ≤ 16 mm | fy = 275 N/mm² | BS EN 10025-2 Table 7, via UK NA NA.2.4

Elastic constants | E = 210 000 N/mm², G = 81 000 N/mm² | BS EN 1993-1-1 3.2.6

Partial factors | γM0 = 1.0, γM1 = 1.0 | UK NA NA.2.15


Table 3


Quantity | Case 1 | Case 2

Mcr (kNm) | 120.3 | 85.7

λ̄LT = √(198.0/Mcr) | 1.283 | 1.520

ΦLT | 1.267 | 1.557

χLT, Eq. (6.57) | 0.533 | 0.419

f | 0.963 | 1.000 (calculated 1.003, capped)

χLT,mod, Eq. (6.58) | 0.554 (≤ 1/λ̄² = 0.608) | 0.419 (≤ 1/λ̄² = 0.433)

Mb,Rd = χLT,mod Wpl,y fy/γM1 (kNm), Eq. (6.55) | 109.6 | 82.9

MEd/Mb,Rd, Eq. (6.54) | 0.88 | 1.16


Table 4


Case | Load position | Lcr (mm) | zg (mm) | Mb,Rd (kNm) | MEd (kNm) | Utilisation | Verdict

1 | Suspended from bottom flange | 7613 | 0 | 109.6 | 96.25 | 0.88 | Adequate

2 | Top-flange level | 7613 | +153.3 | 82.9 | 96.25 | 1.16 | Not adequate


Table 5


Item | Value | Source

Section 533×210×92 UKB | h = 533.1, b = 209.3, tw = 10.1, tf = 15.6, r = 12.7, d = 476.5 mm | SCI P363

Properties | A = 117 cm², Iy = 55 230 cm⁴, Wel,y = 2072 cm³, Wpl,y = 2360 cm³ | SCI P363

Steel S275, tf = 15.6 mm ≤ 16 mm | fy = 275 N/mm² (fyf = fyw) | BS EN 10025-2 Table 7, UK NA NA.2.4

Elastic modulus | E = 210 000 N/mm² | BS EN 1993-1-1 3.2.6

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15; UK NA to BS EN 1993-1-5

η (shear area, shear buckling) | 1.0 | UK NA to BS EN 1993-1-5


Table 6


Expression | UDL F1,d (kN/m) | Point load F2,d (kN)

6.10a: 1.35Gk + 1.5ψ0Qk | 1.35(15) + 1.05(30) = 51.75 | 1.35(40) + 1.05(50) = 106.5

6.10b: ξγG Gk + 1.5Qk (ξγG = 0.925 × 1.35 = 1.25) | 1.25(15) + 1.5(30) = 63.75 | 1.25(40) + 1.5(50) = 125.0


Table 7


Check | Design effect | Resistance | Utilisation | Verdict

Bending (6.2.5) | 539.8 kNm | 649.0 kNm | 0.83 | OK

Shear (6.2.6) | 269.7 kN | 908.7 kN | 0.30 | OK

Web at support, type (c) (EN 1993-1-5 §6) | 269.7 kN | 324.3 kN | 0.83 | OK

Web under point load, type (a) | 125.0 kN | 704.5 kN | 0.18 | OK

Force–bending interaction (EN 1993-1-5 7.2) | 0.935 | 1.4 | 0.67 | OK

Deflection, variable actions | 8.5 mm | 18.1 mm | 0.47 | OK


Table 8


Item | Value | Source

Section 457×191×82 UKB | h = 460.0, b = 191.3, tw = 9.9, tf = 16.0, r = 10.2, d = 407.6 mm | SCI P363

Properties | A = 104 cm², Iy = 37 050 cm⁴, Iz = 1871 cm⁴, Wpl,y = 1831 cm³, It = 69.2 cm⁴, Iw = 0.922 dm⁶ | SCI P363

Steel S275, tf = 16.0 mm ≤ 16 mm | fy = 275 N/mm² | BS EN 10025-2 Table 7, UK NA NA.2.4

Constants | E = 210 000 N/mm², G = 81 000 N/mm²; γM0 = γM1 = 1.0 | 3.2.6; UK NA NA.2.15


Table 9


Expression (UK NA Table NA.A1.2(B), ψ0 = 0.7) | UDL F1,d (kN/m) | F2,d at B (kN) | F3,d at C (kN)

6.10a: 1.35Gk + 1.05Qk | 4.05 | 1.35(40) + 1.05(60) = 117.0 | 1.35(20) + 1.05(30) = 58.5

6.10b: 1.25Gk + 1.5Qk | 3.75 | 1.25(40) + 1.5(60) = 140.0 | 1.25(20) + 1.5(30) = 70.0


Table 10


Segment | End moments (kNm) | ψ | C1 | Mcr (kNm)

AB | 0 / 383.8 | 0 | 1.879 | 2020.6

BC | 383.8 / 313.8 | 0.818 | 1.141 − (0.818 − 0.75)/0.25 × 0.141 = 1.103 | 1186.0

CD | 313.8 / 0 | 0 | 1.879 | 2020.6 (lower MEd)


Table 11


Check | Design effect | Resistance | Utilisation

Bending at B (6.2.5) | 383.8 kNm | 503.5 kNm | 0.76

Shear at A (6.2.6) | 133.5 kN | 756.3 kN | 0.18

LTB, segment BC (6.3.2.3) | 383.8 kNm | 440.6 kNm | 0.87

LTB, segments AB/CD | 383.8 kNm | 503.5 kNm | 0.76

Deflection, variable actions | 15.0 mm | 25.0 mm | 0.60


Table 12


Item | Value | Source

Section 254×254×89 UKC | h = 260.3, b = 256.3, tw = 10.3, tf = 17.3, r = 12.7, d = 200.3 mm | SCI P363

Properties | A = 113 cm², Iz = 4857 cm⁴, Wpl,y = 1224 cm³, Wpl,z = 575 cm³, It = 102 cm⁴, Iw = 0.717 dm⁶ | SCI P363

Steel S275, tf = 17.3 mm (16 < t ≤ 40 mm) | fy = 265 N/mm² | BS EN 10025-2 Table 7, UK NA NA.2.4

Constants | E = 210 000 N/mm², G = 81 000 N/mm²; γM0 = γM1 = 1.0 | 3.2.6; UK NA NA.2.15


Table 13


Check | Value | Limit | Verdict

Cross-section, Eq. (6.41) | 0.45 | 1.0 | OK

Shear | 0.10 | 1.0 | OK

LTB reduction χLT,mod | 1.0 | — | No reduction

Member interaction, Eq. (6.61) | 0.45 | 1.0 | OK

Member interaction, Eq. (6.62) | 0.61 | 1.0 | OK (governs)


Table 14


Item | Value | Source

Section 356×368×129 UKC | h = 355.6, b = 368.6, tw = 10.4, tf = 17.5, r = 15.2, d = 290.2 mm | SCI P363

Properties | A = 164 cm², iy = 15.6 cm, iz = 9.43 cm, Iz = 14 610 cm⁴, It = 153 cm⁴, Iw = 4.18 dm⁶ | SCI P363

Steel S355, tf = 17.5 mm (16 < t ≤ 40 mm) | fy = 345 N/mm² | BS EN 10025-2 Table 7, UK NA NA.2.4

Constants | E = 210 000 N/mm², G = 81 000 N/mm²; γM0 = γM1 = 1.0 | 3.2.6; UK NA NA.2.15


Table 15


Axis | Lcr (mm) | i (mm) | λ̄ | α | Φ | χ | Nb,Rd (kN) | NEd/Nb,Rd

y–y | 6000 | 156.0 | 6000/(156.0 × 77.5) = 0.496 | 0.34 | 0.673 | 0.886 | 5012 | 0.70

z–z | 6000 | 94.3 | 6000/(94.3 × 77.5) = 0.821 | 0.49 | 0.989 | 0.649 | 3672 | 0.95


Table 16


Check | NEd (kN) | Resistance (kN) | Utilisation

Cross-section, Eq. (6.10) | 3500 | 5658 | 0.62

Flexural buckling y–y | 3500 | 5012 | 0.70

Flexural buckling z–z | 3500 | 3672 | 0.95

Torsional buckling | 3500 | 4037 | 0.87


Table 17


Item | Value | Source

Section 305×305×97 UKC | h = 307.9, b = 305.3, tw = 9.9, tf = 15.4, r = 15.2, d = 246.7 mm | SCI P363

Properties | A = 123 cm², iy = 13.4 cm, iz = 7.69 cm, It = 91.2 cm⁴, Iw = 1.56 dm⁶ | SCI P363

Steel S275, tf = 15.4 mm ≤ 16 mm | fy = 275 N/mm² | BS EN 10025-2 Table 7, UK NA NA.2.4

Constants | E = 210 000, G = 81 000 N/mm²; γM0 = γM1 = 1.0 | 3.2.6; UK NA NA.2.15


Table 18


Axis | Lcr (mm) | i (mm) | λ̄ = Lcr/(iλ1) | α | Φ | χ | Nb,Rd (kN) | NEd/Nb,Rd

y–y | 6000 | 134.0 | 0.516 | 0.34 | 0.687 | 0.877 | 2967 | 0.96

z–z | 3000 | 76.9 | 0.449 | 0.49 | 0.662 | 0.871 | 2946 | 0.97


Table 19


Check | NEd (kN) | Resistance (kN) | Utilisation

Cross-section | 2850 | 3382.5 | 0.84

Flexural buckling y–y (6.0 m) | 2850 | 2967 | 0.96

Flexural buckling z–z (3.0 m) | 2850 | 2946 | 0.97

Torsional buckling (3.0 m) | 2850 | 2978 | 0.96


Table 20


Item | Value | Source

Section 203×203×46 UKC | h = 203.2, b = 203.6, tw = 7.2, tf = 11.0, r = 10.2, d = 160.8 mm | SCI P363

Properties | A = 58.7 cm², iy = 8.82 cm, iz = 5.13 cm, Iz = 1548 cm⁴, Wpl,y = 497 cm³, Wpl,z = 231 cm³, It = 22.2 cm⁴, Iw = 0.143 dm⁶ | SCI P363

Steel S275, tf = 11.0 mm ≤ 16 mm | fy = 275 N/mm² | BS EN 10025-2 Table 7, UK NA NA.2.4

Constants | E = 210 000, G = 81 000 N/mm²; γM0 = γM1 = 1.0 | 3.2.6; UK NA NA.2.15


Table 21


Axis | λ̄ = Lcr/(iλ1) | Φ | χ | Nb,Rd = χNRk/γM1 (kN)

y–y | 5000/(88.2 × 86.8) = 0.653 | 0.790 | 0.810 | 1306.9

z–z | 5000/(51.3 × 86.8) = 1.123 | 1.356 | 0.472 | 762.4


Table 22


Check | Utilisation | Verdict

Cross-section, Eq. (6.41) | 0.09 | OK

Flexural buckling alone, z–z | 0.77 | OK

Interaction Eq. (6.61), Annex B | 0.62 | OK

Interaction Eq. (6.62), Annex B | 0.96 | OK (governs)

Interaction Eq. (6.62), Annex A (check) | 0.88 | OK


Table 23


Item | Value | Source

Section 457×191×67 UKB | h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2, d = 407.6 mm | SCI P363

Properties | A = 85.5 cm², Iy = 29 380 cm⁴, Iz = 1452 cm⁴, iy = 18.5 cm, iz = 4.12 cm, Wel,y = 1296 cm³, It = 37.1 cm⁴, Iw = 0.705 dm⁶ | SCI P363

Steel S355, tf = 12.7 mm ≤ 16 mm | fy = 355 N/mm² | BS EN 10025-2 Table 7, UK NA NA.2.4

Constants | E = 210 000, G = 81 000 N/mm²; γM0 = γM1 = 1.0 | 3.2.6; UK NA NA.2.15


Table 24


Mode | Length (mm) | λ̄ | Φ | χ | Nb,Rd (kN)

Flexural y–y | 6000 | 6000/(185 × 76.4) = 0.424 | 0.614 | 0.946 | 2872

Flexural z–z | 3000 | 3000/(41.2 × 76.4) = 0.953 | 1.082 | 0.627 | 1903

Torsional | 3000 | √(3035/5356) = 0.753 | 0.878 | 0.753 (z–z curve b) | 2286


Table 25


Check | Utilisation | Verdict

Cross-section (Class 3), Eq. (6.42) | 0.68 | OK

Flexural buckling z–z alone | 0.58 | OK

Interaction Eq. (6.61) | 0.70 | OK

Interaction Eq. (6.62) | 0.87 | OK (governs)


Table 26


Item | Value | Source

Section 203×203×46 UKC | h = 203.2, b = 203.6, tw = 7.2, tf = 11.0 mm; A = 58.7 cm², iy = 8.82 cm, iz = 5.13 cm, Iz = 1548 cm⁴, Wpl,y = 497 cm³, Wpl,z = 231 cm³, It = 22.2 cm⁴, Iw = 0.143 dm⁶ | SCI P363

Steel S275, tf ≤ 16 mm | fy = 275 N/mm² | BS EN 10025-2 Table 7, UK NA NA.2.4

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15

Classification | Class 1 in compression and bending (flange c/tf = 8.00 ≤ 8.32; web c/tw = 22.3 ≤ 30.5) | Table 5.2 (as C013)


Table 27


Item | Value

NEd (level 1–2) | 589 kN

My,Ed / Mz,Ed in length 1–2 | 11.11 kNm / 0.35 kNm

Nmin,b,Rd (z–z) | 762.4 kN

Mb,Rd / Mz,cb,Rd | 109.0 kNm / 63.5 kNm

SN048b interaction | 0.88 ≤ 1.0, adequate


Table 28


Item | Value | Source

Beam 406×178×74 UKB, S275 | h = 412.8 mm, tw,b = 9.5 mm; fu,b = 410 N/mm² | SCI P363; BS EN 10025-2

Column 305×305×137 UKC, S275 | tw,c = 13.8 mm, d = 246.7 mm; fu,c = 410 N/mm² | SCI P363; BS EN 10025-2

End plate S275 | 150 × 10 mm, hp = 290 mm; fu,p = 410 N/mm² | Problem; BS EN 10025-2

Bolts M20 8.8 | fub = 800 N/mm², As = 245 mm², d0 = 22 mm | BS EN 1993-1-8 Table 3.1

Welds | 6 mm leg fillet, both sides of web: a = 0.7 × 6 = 4.2 mm | Problem

Partial factor | γMu = 1.1 | SCI P358


Table 29


Component (tying) | Resistance (kN) | FEd (kN) | Utilisation

End plate, mode 1 (method 2, no washers) | 380.4 | 175 | 0.46

End plate, mode 1 (method 1, check) | 304.9 | 175 | 0.57

End plate + bolts, mode 2 | 670.6 | 175 | 0.26

Bolts, mode 3 | 1283 | 175 | 0.14

Beam web in tension | 1027 | 175 | 0.17

Column web (yield lines) | 445.3 | 175 | 0.39

Web welds | 598.9 | 175 | 0.29