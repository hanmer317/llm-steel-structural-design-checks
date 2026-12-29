[p1] Eurocode steel design verification — Batch 5 (C075–C096)

[p2] Oct 17, 2026 · @hanmo

[p3] Batch 5 of 5: worked solutions for C075, C076, C078, C085, C086, C088, C091, C094, C095 and C096. Carbon-steel cases use the first-generation Eurocodes with the UK National Annexes and British/SCI guidance. The stainless-steel cases use the Design Manual for Structural Stainless Steel (3rd edition) and keep its equation numbering.

[p4] Results at a glance

[p5] Key judgements that affect the results:

[p6] C076. The internal wall is taken to receive simply supported joists from both sides.

[p7] C078. First-order actions are used with the given 4 m buckling lengths and the UDL value of C1, as instructed.

[p8] C094. k1 is controlled by the 35 mm spacing between the staggered rows (EN 1993-1-8 definition of p2).

[p9] C096. The stiff bearing length is taken as the 12 mm plate thickness.

[p10] Stainless cases. These follow the Design Manual (3rd edition): γM0 = γM1 = 1.10, γM2 = 1.25, the 2006 stainless shear-buckling curve with η = 1.2, and fu,red for bearing.

[p11] C075 — Effective section properties of a cold-formed lipped channel in major-axis bending (ACC_24)

[p12] Result.

[p13] The distortional reduction of the compression-flange edge stiffener converges to χd = 0.683, which gives a reduced stiffener thickness tred = 0.656 mm.

[p14] The web is effective over 50.0 mm of its 77.9 mm compression zone.

[p15] Effective properties: Ieff,y = 70.6 cm⁴, Weff,y,com = 8.46 cm³ and Weff,y,ten = 10.76 cm³.

[p16] Bending resistance: Mc,Rd = Weff,min fyb/γM0 = 2.96 kNm.

[p17] For comparison, the gross values are Iy = 85.6 cm⁴ and Wy,com = 11.76 cm³.

[p18] Verification route

[p19] BS EN 1993-1-3, with BS EN 1993-1-5 for the effective widths:

[p20] Notional flat widths, the rounded-corner rule (5.1(3)) and the geometric limits (Table 5.1, 5.2).

[p21] Effective width of the compression flange, as an internal element with ψ = 1 and kσ = 4 (5.5.2; EN 1993-1-5 4.4, Eq. 4.2). Effective width of the lip, as an outstand with kσ from Eq. (5.13b) or (5.13c) and Eq. (4.3).

[p22] Edge stiffener (5.5.3.2): As and Is; spring stiffness K1, Eq. (5.10b), with kf = 0 because flange 2 is in tension; σcr,s, Eq. (5.15); λ̄d and χd, Eqs. (5.12a–d).

[p23] Optional iteration of χd with λ̄p,red = λ̄p√χd (5.5.3.2(10)), until it converges. The reduced stiffener thickness is tred = χd t (5.5.3.2(12)).

[p24] Effective width of the web. Its stress ratio comes from the effective compression flange plus the gross web (EN 1993-1-5 4.4(3), Table 4.1).

[p25] Effective section properties and Mc,Rd = Weff fyb/γM0 (6.1.4.1).

[p26] Engineering interpretation

[p27] The section is idealised with sharp corners on its midline (notional widths), because r/t = 3.1 ≤ 5 and r/bp ≤ 0.10 (5.1(3)).

[p28] Section moduli are taken to the midlines of the flanges.

[p29] The wider 47 mm flange is in compression. The 41 mm flange and its lip are in tension and fully effective.

[p30] The stiffener iteration is carried to convergence, as 5.5.3.2(10) allows. For the web, the single-step rule of EN 1993-1-5 4.4(3) is adopted. Iterating the web neutral axis as well is reported as a sensitivity check.

[p31] Design data

[p32] 1. Compression flange and lip, with the stiffener fully effective

[p33] \bar{\lambda}_p = \frac{b_{p1}/t}{28.4\varepsilon\sqrt{k_\sigma}} = \frac{46.04/0.96}{28.4(0.819)\sqrt{4}} = 1.030, \quad \rho = \frac{\bar{\lambda}_p - 0.055(3+\psi)}{\bar{\lambda}_p^2} = \frac{1.030 - 0.22}{1.030^2} = 0.763

[p34] This gives beff = 0.763(46.04) = 35.14 mm, so be1 = be2 = 17.57 mm.

[p35] Lip: cp/bp1 = 0.337 ≤ 0.35, so kσ = 0.5 (Eq. 5.13b).

[p36] \bar{\lambda}_p = \frac{15.52/0.96}{28.4(0.819)\sqrt{0.5}} = 0.982, \quad \rho = \frac{0.982 - 0.188}{0.982^2} = 0.823, \quad c_{eff} = 0.823(15.52) = 12.77\ \text{mm}

[p37] 2. Edge stiffener and distortional buckling (first step)

[p38] As = t(be2 + ceff) = 0.96(17.57 + 12.77) = 29.13 mm².

[p39] The centroid lies 2.69 mm below the flange midline, so Is = 457.7 mm⁴ about its own axis parallel to the flange.

[p40] b1 = bp1 − (be2²/2)/(be2 + ceff) = 46.04 − 5.09 = 40.95 mm.

[p41] K_1 = \frac{Et^3}{4(1-\nu^2)}\cdot\frac{1}{b_1^2h_w + b_1^3 + 0.5b_1b_2h_wk_f} = \frac{210\,000(0.96)^3}{4(0.91)}\cdot\frac{1}{40.95^2(149.04) + 40.95^3} = 0.1602\ \text{N/mm}^2

[p43] \sigma_{cr,s} = \frac{2\sqrt{K_1EI_s}}{A_s} = \frac{2\sqrt{0.1602(210\,000)(457.7)}}{29.13} = 269.4\ \text{N/mm}^2, \quad \bar{\lambda}_d = \sqrt{\frac{350}{269.4}} = 1.140, \quad \chi_d = 1.47 - 0.723(1.140) = 0.646

[p44] 3. Iteration (5.5.3.2(10)), λ̄p,red = λ̄p√χd

[p45] Final stiffener values:

[p46] As = 33.35 mm², Is = 694.1 mm⁴, b1 = 40.25 mm.

[p47] K1 = 0.1664 N/mm² and λ̄d = 1.089.

[p48] tred = χd t = 0.683(0.96) = 0.656 mm, applied to be2 and ceff.

[p49] 4. Web (EN 1993-1-5 Table 4.1)

[p50] The section with the effective compression flange and the gross web puts the neutral axis 71.17 mm above the tension-flange midline. The compressed depth is therefore hc = 149.04 − 71.17 = 77.87 mm, and ψ = −71.17/77.87 = −0.914.

[p51] k_\sigma = 7.81 - 6.29\psi + 9.78\psi^2 = 21.73, \quad \bar{\lambda}_p = \frac{149.04/0.96}{28.4(0.819)\sqrt{21.73}} = 1.431, \quad \rho = \frac{1.431 - 0.055(3 - 0.914)}{1.431^2} = 0.643

[p52] heff = 0.643(77.87) = 50.05 mm. Of this, he1 = 0.4heff = 20.02 mm lies next to the compression flange and he2 = 0.6heff = 30.03 mm next to the neutral axis. A 27.82 mm zone between them is ineffective. The tension part of the web is fully effective.

[p53] 5. Effective section properties

[p54] M_{c,Rd} = \frac{W_{eff,y,min}f_{yb}}{\gamma_{M0}} = \frac{8.46 \times 10^3(350)}{1.0} = 2.96\ \text{kNm}

[p55] Sensitivity check: iterating the web neutral axis to convergence gives hc = 84.4 mm, Ieff = 69.9 cm⁴ and Weff,com = 8.28 cm³ (−2%).

[p56] Conclusions

[p57] Under major-axis bending the lipped channel has Ieff = 70.6 cm⁴ (82% of gross) and Weff,y,com = 8.46 cm³ (72% of gross), so Mc,Rd = 2.96 kNm.

[p58] Distortional buckling of the compression-flange stiffener (χd = 0.683) and local buckling of the web compression zone (ρ = 0.643) cause most of the loss.

[p59] The stiffener iteration raises χd from 0.646 to 0.683. It is worth doing for this slender section.

[p60] C076 — Built-up wall stud of two back-to-back lipped channels in compression, H = 3.0 m (ACC_24)

[p61] Result. The stud is adequate. Minor-axis flexural buckling governs, with Nb,z,Rd = 35.9 kN against NEd = 30.5 kN (0.85).

[p62] NEd assumes the floor joists from both sides are simply supported on the internal wall. If the joists were continuous over the wall, the reaction would be 1.25qL and NEd = 36.4 kN, giving 1.01, which is marginally inadequate.

[p63] Verification route

[p64] Design axial force from the floor-joist reactions plus the 7.0 kN load from above. The given factors are used: γG = 1.35 and γQ = 1.50 (BS EN 1990 Eq. 6.10).

[p65] Effective area of each channel in uniform compression at fyb (BS EN 1993-1-3 5.5.2 and 5.5.3.2, with BS EN 1993-1-5 4.4):

[p66] flanges and lips, with the edge stiffener and its distortional buckling (χd, iterated);

[p67] web as an internal element.

[p68] Gross properties of the built-up section: Iy, Iz, It and Iw.

[p69] Flexural buckling about y–y and z–z, and torsional buckling (BS EN 1993-1-3 6.2.2 and 6.2.3; BS EN 1993-1-1 6.3.1). λ̄ = √(Aeff fyb/Ncr), with curve b (EN 1993-1-3 Table 6.3).

[p70] Engineering interpretation

[p71] The stud carries floor joists on both sides of the internal wall. The joists are at 0.6 m centres, the same spacing as the studs, and each spans 6 m simply supported. So R = 2(qEd L/2) = qEd L, and the reactions are balanced, so there is no eccentric moment.

[p72] The two channels are rigidly connected, so the built-up doubly symmetric I-section acts as one member. There is no shift of the effective centroid, so eN = 0. For torsion the welded double web is taken as a single plate of thickness 2t.

[p73] Local and distortional buckling are evaluated for each channel separately, which is conservative. Each web is taken at thickness t, and no extra restraint from the adjacent web is credited in K.

[p74] The section is idealised with sharp corners on its midline, because r/t = 2.6 ≤ 5 and r/bp = 0.08 ≤ 0.10 (5.1(3)).

[p75] The ends are pinned, with no intermediate restraint, so Lcr,y = Lcr,z = LT = 3.0 m.

[p76] Design data

[p77] 1. Design axial force

[p78] q_{Ed} = 1.35(0.9) + 1.5(1.8) = 3.915\ \text{kN/m}, \qquad N_{Ed} = 2\left(\frac{q_{Ed}L}{2}\right) + Q = 3.915(6.0) + 7.0 = 30.5\ \text{kN}

[p79] 2. Effective area of one channel (uniform compression at fyb)

[p80] Flange, internal element with ψ = 1 and kσ = 4:

[p81] \bar{\lambda}_p = \frac{38.84/1.16}{28.4(0.819)(2)} = 0.719, \quad \rho = \frac{0.719 - 0.22}{0.719^2} = 0.965, \quad b_{e1} = b_{e2} = 18.74\ \text{mm}

[p82] Lip: cp/bp = 0.371 > 0.35, so kσ = 0.5 + 0.83∛(0.021²) = 0.564 (Eq. 5.13c). Then λ̄p = 0.711 ≤ 0.748, so ρ = 1.0 and ceff = 14.42 mm.

[p83] Edge stiffener (5.5.3.2), first step:

[p84] As = 1.16(18.74 + 14.42) = 38.46 mm² and Is = 783.7 mm⁴.

[p85] b1 = 33.54 mm. The section is symmetric in compression, so kf = 1.

[p86] K_1 = \frac{Et^3}{4(1-\nu^2)}\cdot\frac{1}{b_1^2h_w + b_1^3 + 0.5b_1^2h_w} = 0.3116\ \text{N/mm}^2, \quad \sigma_{cr,s} = \frac{2\sqrt{K_1EI_s}}{A_s} = 372.4\ \text{N/mm}^2

[p88] \bar{\lambda}_d = \sqrt{350/372.4} = 0.970 \;\Rightarrow\; \chi_d = 1.47 - 0.723(0.970) = 0.769 \quad \text{(Eq. 5.12b)}

[p89] Iteration (5.5.3.2(10)):

[p90] Flange: λ̄p,red = 0.719√0.769 = 0.631 ≤ 0.673, so ρ = 1.0 and be1 = be2 = 19.42 mm.

[p91] The lip stays fully effective.

[p92] Recomputed stiffener: As = 39.25 mm², Is = 791.4 mm⁴, K1 = 0.3172 N/mm², σcr,s = 369.9 N/mm², giving χd = 0.767. This has converged, and tred = 0.889 mm.

[p93] Web, internal element with ψ = 1:

[p94] \bar{\lambda}_p = \frac{148.84/1.16}{28.4(0.819)(2)} = 2.757, \quad \rho = \frac{2.757 - 0.22}{2.757^2} = 0.334, \quad h_{eff} = 49.68\ \text{mm}

[p96] A_{eff,1} = t\left[2b_{e1} + 2\chi_d(b_{e2} + c_{eff}) + h_{eff}\right] = 1.16[38.84 + 2(0.767)(33.84) + 49.68] = 162.9\ \text{mm}^2

[p97] 3. Built-up section properties

[p98] 4. Buckling resistance (curve b, α = 0.34)

[p99] N_{cr,z} = \frac{\pi^2EI_z}{L^2} = \frac{\pi^2(210\,000)(19.89 \times 10^4)}{3000^2} = 45.8\ \text{kN}, \quad N_{cr,T} = \frac{1}{i_0^2}\left(GI_t + \frac{\pi^2EI_w}{L_T^2}\right) = 94.2\ \text{kN}

[p100] Cross-section: Nc,Rd = Aeff fyb/γM0 = 325.8(350) = 114.0 kN, giving 0.27.

[p101] The section is doubly symmetric, so flexural–torsional coupling does not arise. Torsional buckling is not critical, because Ncr,T > Ncr,z. With the webs acting separately for torsion (It = 266 mm⁴), Ncr,T would be 83.8 kN, which is still above Ncr,z.

[p102] Conclusions

[p103] The built-up stud is adequate for NEd = 30.5 kN. Minor-axis buckling governs: iz = 18.3 mm and λ̄z = 1.58. Local and distortional buckling reduce the effective area to 55% of gross. The result depends on how the joists bear on the wall:

[p104] simply supported joists from both sides (adopted): 0.85;

[p105] joists continuous over the wall: 1.01 (marginal);

[p106] joists from one side only: 0.52.

[p107] If the joists are continuous, a minor-axis restraint at mid-height (noggings or bracing) would halve Lcr,z and restore a comfortable margin.

[p108] C078 — Cold-formed built-up portal-frame column (2 × 350×96×32×2.96 lipped channels) in compression and bending (ACC_24)

[p109] Result. The column is adequate, but with little margin.

[p110] Governing check: BS EN 1993-1-1 6.3.3 interaction, Eq. (6.62), at 0.94.

[p111] LTB alone uses MEd/Mb,Rd = 68.95/81.4 = 0.85.

[p112] The cross-section check, BS EN 1993-1-3 Eq. (6.25), is 0.68.

[p113] The simplified alternative of BS EN 1993-1-3 6.2.5(2), (N/Nb)^0.8 + (M/Mb)^0.8, gives 1.03 and is slightly exceeded.

[p114] Verification route

[p115] Effective section in uniform compression (Aeff) and in major-axis bending (Weff,y) for each channel, by BS EN 1993-1-3 5.5. This covers local buckling (BS EN 1993-1-5 4.4) and distortional buckling of the edge stiffeners (5.5.3.2), with χd iterated.

[p116] Gross properties of the built-up section: Iy, Iz, It and Iw.

[p117] Cross-section resistance: Nc,Rd, Mc,Rd and Eq. (6.25) (EN 1993-1-3 6.1.9). Shear is checked by EN 1993-1-3 6.1.5.

[p118] Member buckling:

[p119] flexural (y, z) and torsional buckling (EN 1993-1-3 6.2.2 and 6.2.3, curve b);

[p120] LTB by EN 1993-1-1 6.3.2.2, curve b (EN 1993-1-3 6.2.4), with Mcr for a simply supported member under UDL, as stated.

[p121] Interaction by EN 1993-1-1 6.3.3, Annex B, Table B.2 for Class 4, with EN 1993-1-3 Eq. (6.36) as the alternative.

[p122] Engineering interpretation

[p123] The section is idealised with sharp corners on its midline, because r/t = 1.0 and r/bp = 0.03 (5.1(3)).

[p124] The built-up section is doubly symmetric, so eN = 0 and there is no additional moment ΔM.

[p125] The channels are connected back to back at intervals. For torsion the webs are taken as separate plates (It = Σbt³/3), which is conservative.

[p126] Local and distortional buckling are evaluated for each channel separately.

[p127] Moments and buckling lengths: first-order actions are used with Lcr,y = Lcr,z = LT = 4.0 m, as stated. Mcr uses C1 = 1.127 (UDL, k = kw = 1, zg = 0), as instructed.

[p128] In Annex B the column belongs to a sway portal frame, so Cmy = 0.9 (Table B.3, sway mode). CmLT = 0.95 is taken to match the UDL idealisation of Mcr. Taking Cmy = CmLT = 0.6 for ψ = 0 gives almost the same result.

[p129] Design data

[p130] 1. Effective section of one channel

[p131] Compression flange, internal element with ψ = 1:

[p132] \bar{\lambda}_p = \frac{93.04/2.96}{28.4(0.819)(2)} = 0.675, \quad \rho = \frac{0.675 - 0.22}{0.675^2} = 0.998, \quad b_{e1} = b_{e2} = 46.44\ \text{mm}

[p133] Lip: cp/bp = 0.328 ≤ 0.35, so kσ = 0.5. Then λ̄p = 0.627 ≤ 0.748, so ceff = 30.52 mm.

[p134] Edge stiffener: As = 227.8 mm², Is = 19 808 mm⁴, b1 = 79.03 mm.

[p135] The values come from K1 by Eq. (5.10b) and σcr,s = 2√(K1EIs)/As by Eq. (5.15). After one iteration with λ̄p,red = λ̄p√χd < 0.673, the flange is fully effective (be = 46.52 mm), and χd is unchanged to three figures.

[p136] Web in compression: λ̄p = (347.04/2.96)/(28.4 × 0.819 × 2) = 2.519 and ρ = 0.362, so heff = 125.7 mm.

[p137] A_{eff,1} = t[2b_{e1} + 2\chi_d(b_{e2} + c_{eff}) + h_{eff}] = 2.96[93.04 + 2(0.755)(77.04) + 125.7] = 991.9\ \text{mm}^2

[p138] Web in bending: with the effective compression flange and the gross web, the neutral axis is 169.4 mm above the tension-flange midline. So hc = 177.7 mm and ψ = −0.953.

[p139] k_\sigma = 22.69, \quad \bar{\lambda}_p = 1.058, \quad \rho = \frac{1.058 - 0.055(3 - 0.953)}{1.058^2} = 0.845, \quad h_{eff} = 150.1\ \text{mm}\ (h_{e1} = 60.0,\ h_{e2} = 90.1)

[p140] For one channel this gives Ieff = 2928 cm⁴, with the neutral axis 164.2 mm above the tension flange. Then Weff,com = 160.1 cm³ and Weff,ten = 178.3 cm³.

[p141] 2. Built-up section and cross-section resistance

[p142] N_{c,Rd} = A_{eff}f_{yb} = 1984(350) = 694.3\ \text{kN}, \quad M_{c,Rd} = W_{eff,y}f_{yb} = 320.2 \times 10^3(350) = 112.1\ \text{kNm}

[p144] \text{Eq. (6.25)}: \quad \frac{44.82}{694.3} + \frac{68.95}{112.1} = 0.065 + 0.615 = 0.68 \leq 1.0

[p145] Shear, EN 1993-1-3 6.1.5:

[p146] VEd = 68.95/4.0 = 17.2 kN.

[p147] λ̄w = 0.346(347.04/2.96)√(350/210 000) = 1.66, so fbv = 0.67fyb/λ̄w² = 85.5 N/mm² (Table 6.1, no stiffening at the support).

[p148] Vb,Rd = 2(347.04)(2.96)(85.5) = 175.7 kN, giving 0.10.

[p149] 3. Member buckling resistances (curve b, α = 0.34)

[p150] LTB, with C1 = 1.127:

[p151] M_{cr} = C_1\frac{\pi^2EI_z}{L^2}\sqrt{\frac{I_w}{I_z} + \frac{L^2GI_t}{\pi^2EI_z}} = 1.127(850.7\ \text{kN})\sqrt{32\,836 + 975}\ \text{mm} = 176.3\ \text{kNm}

[p153] \bar{\lambda}_{LT} = \sqrt{\frac{112.1}{176.3}} = 0.797, \quad \Phi_{LT} = 0.5[1 + 0.34(0.797 - 0.2) + 0.797^2] = 0.919, \quad \chi_{LT} = 0.726, \quad M_{b,Rd} = 81.4\ \text{kNm}

[p154] 4. Interaction

[p155] EN 1993-1-1 6.3.3, Annex B, Table B.2 for a Class 4 section susceptible to torsional deformation:

[p156] ny = NEd/(χyNRk) = 0.067 and nz = 0.098.

[p157] kyy = Cmy(1 + 0.6λ̄y ny) = 0.9(1 + 0.6 × 0.292 × 0.067) = 0.911.

[p158] kzy = 1 − 0.05λ̄z nz/(CmLT − 0.25) = 0.994.

[p159] \text{(6.61)}: \ 0.067 + 0.911\frac{68.95}{81.4} = 0.84; \qquad \text{(6.62)}: \ 0.098 + 0.994\frac{68.95}{81.4} = \mathbf{0.94} \leq 1.0

[p160] Alternative, EN 1993-1-3 Eq. (6.36):

[p161] \left(\frac{N_{Ed}}{N_{b,Rd}}\right)^{0.8} + \left(\frac{M_{Ed}}{M_{b,Rd}}\right)^{0.8} = (0.098)^{0.8} + (0.847)^{0.8} = 0.156 + 0.876 = 1.03

[p162] Conclusions

[p163] The built-up column is adequate by the EN 1993-1-1 6.3.3 interaction. The member is bending dominated: the 68.95 kNm moment uses 85% of Mb,Rd, and axial load adds little. Local and distortional buckling cut the bending resistance to 88% of the gross elastic value. LTB with the conservative UDL value of C1 controls. The simplified Eq. (6.36) is slightly exceeded, which confirms the small margin. Using C1 for the actual linear moment diagram (about 1.77), or intermediate torsional restraint, would increase the reserve substantially.

[p164] C085 — Truss tie AB of two equal angles, S235, NEd = 220 kN: welded and bolted alternatives (ACC_26, European guidance)

[p165] Result.

[p166] (a) Welded, 2 × L50×50×5: adequate. Gross-section yield governs: Nt,Rd = 225.7 kN ≥ 220 kN (0.97).

[p167] (b) Bolted:

[p168] 2 × L50×50×5 is not adequate. The angles are connected by one leg through two holes, giving Nu,Rd = 157.2 kN < 220 kN (1.40).

[p169] The revised 2 × L60×60×6 is adequate, with Nu,Rd = 235.1 kN ≥ 220 kN (0.94).

[p170] Verification route

[p171] Tension resistance by BS EN 1993-1-1 6.2.3: Nt,Rd = min(Npl,Rd, Nu,Rd), with recommended partial factors (EN 1993-1-1 6.1, Note 2B).

[p172] Welded end, one leg connected: effective area by BS EN 1993-1-8 4.13. For an equal-leg angle it is the gross area.

[p173] Bolted end, one leg connected through a single row of two bolts: BS EN 1993-1-8 3.10.3(2), Eq. (3.12), Nu,Rd = β2Anet fu/γM2, with β2 from Table 3.8. Spacing is checked against Table 3.3.

[p174] Engineering interpretation

[p175] AB is the end diagonal in tension. Each angle of the pair is connected through one leg to a common gusset, so each is treated as an angle connected by one leg (EN 1993-1-8 3.10.3 and 4.13).

[p176] The welded detail, with longitudinal and end welds, leaves no holes. The bolted detail has one 18 mm hole (M16) per angle at each net section.

[p177] European guidance is used without National Annex changes: γM0 = 1.0, γM2 = 1.25, and fy and fu from EN 1993-1-1 Table 3.1.

[p178] Bolt class and the gusset are not specified, so the bolt and gusset resistances are outside this member design (see the note in the conclusions).

[p179] Design data

[p180] (a) Welded joints, 2 × L50×50×5

[p181] For equal-leg angles welded through one leg, the effective area equals the gross area (EN 1993-1-8 4.13(2)).

[p182] N_{pl,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{2(480)(235)}{1.0} = 225.7\ \text{kN}, \qquad N_{u,Rd} = \frac{0.9A_{net}f_u}{\gamma_{M2}} = \frac{0.9(960)(360)}{1.25} = 248.8\ \text{kN}

[p184] N_{t,Rd} = \min(225.7,\ 248.8) = 225.7\ \text{kN} \geq N_{Ed} = 220\ \text{kN} \quad (0.97)

[p185] (b) Bolted joints

[p186] Spacing (Table 3.3): e1 = 50 mm ≥ 1.2d0 = 21.6 mm and p1 = 100 mm ≥ 2.2d0 = 39.6 mm.

[p187] Reduction factor (Table 3.8, two bolts): p1 = 100 mm ≥ 5.0d0 = 90 mm, so β2 = 0.7.

[p188] Initial: 2 × L50×50×5

[p189] A_{net} = 480 - 18(5) = 390\ \text{mm}^2\ \text{(each)}, \quad N_{u,Rd} = 2\frac{\beta_2A_{net}f_u}{\gamma_{M2}} = 2\frac{0.7(390)(360)}{1.25} = 157.2\ \text{kN} < 220\ \text{kN} \quad (1.40)\ \textbf{FAIL}

[p190] Revised: 2 × L60×60×6

[p191] N_{pl,Rd} = 2(691)(235) = 324.8\ \text{kN}; \quad A_{net} = 691 - 18(6) = 583\ \text{mm}^2, \quad N_{u,Rd} = 2\frac{0.7(583)(360)}{1.25} = 235.1\ \text{kN}

[p193] N_{t,Rd} = \min(324.8,\ 235.1) = 235.1\ \text{kN} \geq 220\ \text{kN} \quad (0.94)

[p194] Conclusions

[p195] The bolted joint needs the next angle size up. For the L50×50×5 the hole removes 19% of the angle area, and the eccentric single-leg connection with only two bolts reduces the net resistance further, through β2 = 0.7.

[p196] The bolts themselves still need checking once the bolt class and the leg gauge are fixed. For example, two M16 class 8.8 bolts in double shear (angle–gusset–angle) give 4 × 0.6(800)(157)/1.25 = 241 kN ≥ 220 kN. The bearing check depends on the edge distance e2, which is not given.

[p197] C086 — Inner column E-3, HEB 340 in S355, axial compression NEd = 3326 kN, L = 4.335 m (ACC_24)

[p198] Result. The HEB 340 is adequate. Minor-axis flexural buckling (curve c) governs, with Nb,z,Rd = 4116 kN against NEd = 3326 kN (0.81). The cross-section uses 0.56 and major-axis buckling 0.60.

[p199] Verification route

[p200] Material by thickness (BS EN 10025-2 via UK NA NA.2.4) and classification in compression (Table 5.2).

[p201] Cross-section resistance, Eq. (6.10).

[p202] Flexural buckling about both axes (6.3.1.2, Eqs. 6.47 to 6.50). Curves come from Table 6.2 for a rolled H-section with h/b ≤ 1.2 and tf ≤ 100 mm.

[p203] Torsional buckling is screened (6.3.1.4) for a doubly symmetric I-section.

[p204] Engineering interpretation

[p205] The building is braced in both directions, and the inner column has negligible moments, as stated. The member is therefore checked for axial compression only.

[p206] Buckling lengths LEy = LEz = 4.335 m, as given (conservative).

[p207] Steel strength: tf = 21.5 mm > 16 mm, so the UK NA product-standard rule gives fy = 345 N/mm². Using EN 1993-1-1 Table 3.1 instead (355 N/mm²) changes the result only slightly (0.79).

[p208] Design data

[p209] 1. Classification and cross-section resistance

[p210] Flange: c/tf = (300 − 12 − 54)/2/21.5 = 5.44 ≤ 9ε = 7.43, so Class 1.

[p211] Web: c/tw = 243/12 = 20.3 ≤ 33ε = 27.2, so Class 1.

[p212] N_{c,Rd} = \frac{Af_y}{\gamma_{M0}} = \frac{17\,090(345)}{1.0} = 5896\ \text{kN} \geq 3326\ \text{kN} \quad (0.56)

[p213] 2. Flexural buckling

[p214] h/b = 340/300 = 1.13 ≤ 1.2 and tf ≤ 100 mm, so Table 6.2 (S355) gives curve b (α = 0.34) about y–y and curve c (α = 0.49) about z–z.

[p215] \lambda_1 = \pi\sqrt{\frac{E}{f_y}} = \pi\sqrt{\frac{210\,000}{345}} = 77.51; \quad \bar{\lambda}_y = \frac{4335}{146.5(77.51)} = 0.382, \quad \bar{\lambda}_z = \frac{4335}{75.3(77.51)} = 0.743

[p217] \Phi_z = 0.5[1 + 0.49(0.743 - 0.2) + 0.743^2] = 0.909, \quad \chi_z = \frac{1}{0.909 + \sqrt{0.909^2 - 0.743^2}} = 0.698

[p219] N_{b,z,Rd} = \frac{\chi_zAf_y}{\gamma_{M1}} = 0.698(5896) = 4116\ \text{kN} \geq 3326\ \text{kN} \quad (0.81)

[p220] About y–y: Φy = 0.604, χy = 0.933 and Nb,y,Rd = 5502 kN (0.60).

[p221] 3. Torsional buckling (screening)

[p222] N_{cr,T} = \frac{1}{i_0^2}\left(GI_t + \frac{\pi^2EI_w}{L^2}\right) = \frac{81\,000(257 \times 10^4) + \pi^2(210\,000)(2.454 \times 10^{12})/4335^2}{146.5^2 + 75.3^2} = 17\,650\ \text{kN}

[p223] Ncr,z = π²EIz/L² = 10 690 kN < Ncr,T, so flexural buckling about z–z governs.

[p224] Conclusions

[p225] The HEB 340 in S355 is adequate for the inner column E-3. Minor-axis buckling governs, with λ̄z = 0.74 on curve c.

[p226] C088 — Beam A–B of a beam–column frame, IPE 450 in S275, with LTB under top-flange loading (ACC_26, European guidance)

[p227] Result. The IPE 450 beam is adequate. LTB of the 10 m unbraced length governs:

[p228] Mb,Rd = 129.6 kNm against MEd = 104.2 kNm (0.80), using 6.3.2.3 for rolled sections.

[p229] The cross-section checks are low: bending 0.22 and shear 0.09.

[p230] The general method of 6.3.2.2 would give 0.94.

[p231] Verification route

[p232] Frame analysis. The frame is statically determinate (three reaction components), so the beam's M, V and N follow from equilibrium. Global stability is screened with αcr (EN 1993-1-1 5.2.1).

[p233] Classification (Table 5.2), bending (6.2.5) and shear (6.2.6) of the beam.

[p234] Mcr for the actual moment diagram, with fork ends (kz = kw = 1.0) and the load at the top flange. It is found from an energy (Rayleigh–Ritz) solution of the LTB problem. The result is expressed through equivalent C1 and C2 factors in the format of the three-factor Mcr formula, as instructed.

[p235] LTB resistance by 6.3.2.3 (rolled sections, recommended λ̄LT,0 = 0.4 and β = 0.75, Table 6.5 curve c), with the f-modification taking kc = 1/√C1. The general case, 6.3.2.2, is shown for comparison.

[p236] Engineering interpretation

[p237] Supports: A carries vertical load only (roller), C is a pin, and the joint at B is rigid. The 20 kN horizontal load at B goes into the column and the pin at C, so the beam has no axial force.

[p238] The moment diagram on A–B is a parabola:

[p239] zero at A;

[p240] +104.2 kNm sagging at 4.17 m;

[p241] −100 kNm hogging at B, caused by the horizontal load through the rigid joint.

[p242] Lateral restraint is provided at A and B only, by the secondary beams, so LTB is checked over the full 10 m.

[p243] Lateral bending and warping restraint at A and B are neglected (kz = kw = 1.0, as instructed). The 12 kN/m acts on the top flange: zg = +h/2 = 225 mm, which is destabilising.

[p244] No standard tabulated case fits this moment diagram, so C1 and C2 are taken from the energy solution. That solution was checked against the uniform-moment exact Mcr and against the UDL case (C1 = 1.13, C2 = 0.46).

[p245] European guidance without National Annex changes: γM0 = γM1 = 1.0, η = 1.2 (EN 1993-1-5), and fy from Table 3.1.

[p246] Design data

[p247] 1. Frame statics

[p248] \Sigma M_C = 0: \quad V_A(10) = 12(10)(5) - 20(5) \;\Rightarrow\; V_A = 50.0\ \text{kN}; \quad V_C = 70.0\ \text{kN}, \quad H_C = 20.0\ \text{kN}

[p250] M(x) = 50x - 6x^2: \quad M_{max} = M(4.17) = 104.2\ \text{kNm}, \quad M_B = 50(10) - 6(10)^2 = -100.0\ \text{kNm}, \quad V_B = -70.0\ \text{kN}

[p251] Global sway check. A horizontal force H at B deflects the frame by δ = H·h²L/(3EI) + H·h³/(3EI). With EI = 70 854 kNm² this gives δ = 35.3 mm, so:

[p252] \alpha_{cr} = \frac{H_{Ed}}{V_{Ed}}\cdot\frac{h}{\delta} = \frac{20}{70}\cdot\frac{5000}{35.3} = 40 \geq 10

[p253] First-order analysis is therefore adequate (5.2.1(3)). The A support is a roller and adds no P–Δ effect.

[p254] 2. Cross-section checks

[p255] Classification: flange c/tf = 4.75 ≤ 9ε = 8.32 and web c/tw = 40.3 ≤ 72ε = 66.6, so Class 1.

[p256] Bending: Mpl,Rd = 1702 × 10³ × 275 = 468.1 kNm, giving 104.2/468.1 = 0.22.

[p257] Shear: Av = A − 2btf + (tw + 2r)tf = 5082 mm² ≥ ηhwtw = 4747 mm². Vpl,Rd = 5082(275)/√3 = 806.9 kN, giving 70/806.9 = 0.09. This is below 0.5, so there is no M–V interaction at B (6.2.8(2)). hw/tw = 44.8 < 72ε/η = 55.5, so shear buckling need not be checked.

[p258] 3. Elastic critical moment

[p259] The energy solution uses the actual parabolic diagram with fork ends and 40 sine terms each for u and φ, which has converged. The load-height term is q·zg = 12 × 225 N.

[p260] \frac{\pi^2EI_z}{L^2} = 347.4\ \text{kN}, \quad M_{cr,0} = \frac{\pi^2EI_z}{L^2}\sqrt{\frac{I_w}{I_z} + \frac{L^2GI_t}{\pi^2EI_z}} = 347.4\sqrt{47\,196 + 155\,928}\ \text{mm} = 156.6\ \text{kNm (uniform moment)}

[p261] Check against the three-factor formula:

[p262] M_{cr} = C_1\frac{\pi^2EI_z}{L^2}\left[\sqrt{\frac{I_w}{I_z} + \frac{L^2GI_t}{\pi^2EI_z} + (C_2z_g)^2} - C_2z_g\right] = 1.207(347.4)\left[\sqrt{203\,124 + 157.5^2} - 157.5\right] = 134.2\ \text{kNm}

[p263] 4. LTB resistance

[p264] \bar{\lambda}_{LT} = \sqrt{\frac{W_{pl,y}f_y}{M_{cr}}} = \sqrt{\frac{468.1}{134.2}} = 1.868

[p265] The section is rolled with h/b = 2.37 > 2, so curve c applies (αLT = 0.49; Table 6.5).

[p266] \Phi_{LT} = 0.5[1 + 0.49(1.868 - 0.4) + 0.75(1.868)^2] = 2.168, \quad \chi_{LT} = \frac{1}{2.168 + \sqrt{2.168^2 - 0.75(1.868)^2}} = 0.277 \leq \frac{1}{\bar{\lambda}_{LT}^2} = 0.287

[p267] The f-factor with kc = 1/√1.207 = 0.910 gives f = 1.06, which is capped at 1.0. So χLT,mod = 0.277.

[p268] M_{b,Rd} = \chi_{LT}W_{pl,y}\frac{f_y}{\gamma_{M1}} = 0.277(468.1) = 129.6\ \text{kNm} \geq M_{Ed} = 104.2\ \text{kNm} \quad (0.80)

[p269] General case for comparison (6.3.2.2, curve b, λ̄LT,0 = 0.2, β = 1.0): ΦLT = 2.528 and χLT = 0.236, so Mb,Rd = 110.6 kNm (0.94).

[p270] Conclusions

[p271] The IPE 450 in S275 is adequate for beam A–B. LTB over the 10 m unbraced length controls the design. The cross-section uses only 22% of Mpl, but with the destabilising top-flange load Mcr falls to 134 kNm (C2 = 0.70). The hogging moment from the horizontal load raises the equivalent C1 to 1.21.

[p272] C091 — Stainless steel CHS 159×4 column in grade 1.4401, pinned, L = 3.5 m, NEd = 250 kN (ACC_26)

[p273] Result. The CHS is adequate. Flexural buckling governs, with Nb,Rd = 340.7 kN against NEd = 250 kN (0.73). The cross-section uses 0.59.

[p274] Verification route

[p275] Design Manual for Structural Stainless Steel, 3rd edition (the Manual), on the first-generation Eurocode basis:

[p276] Partial factors (Manual Table 2.1) and material (Manual Table 3.1; E = 200 000 N/mm²).

[p277] Cross-section classification for a CHS (Manual Table 4.2).

[p278] Cross-section compression resistance, Nc,Rd = Ag fy/γM0 (Manual Section 4.7).

[p279] Flexural buckling (Manual Section 5.3):

[p280] resistance, Eq. (5.2a);

[p281] reduction factor, Eqs. (5.3) and (5.4);

[p282] slenderness, Eq. (5.5a);

[p283] imperfection factor α and limiting slenderness λ̄0 for hollow sections, from Table 5.1.

[p284] Engineering interpretation

[p285] The column is pinned at both ends, with the top restrained laterally, so Lcr = l = 3.5 m about every axis.

[p286] NEd = 250 kN is applied concentrically. No moments act on the interior column.

[p287] The CHS is a welded tube formed from cold-rolled strip (t = 4 mm ≤ 6 mm), so the cold-rolled-strip strengths of Table 3.1 apply.

[p288] A CHS is not susceptible to torsional or torsional–flexural buckling, so flexural buckling is the only member mode.

[p289] Design data

[p290] 1. Classification (Manual Table 4.2)

[p291] \varepsilon = \left[\frac{235}{f_y}\cdot\frac{E}{210\,000}\right]^{0.5} = \left[\frac{235}{240}\cdot\frac{200\,000}{210\,000}\right]^{0.5} = 0.966, \qquad \frac{d}{t} = \frac{159}{4} = 39.8 \leq 50\varepsilon^2 = 46.6 \;\Rightarrow\; \text{Class 1}

[p292] 2. Cross-section resistance

[p293] N_{c,Rd} = \frac{A_gf_y}{\gamma_{M0}} = \frac{1948(240)}{1.10} = 425.0\ \text{kN} \geq 250\ \text{kN} \quad (0.59)

[p294] 3. Flexural buckling (Manual Section 5.3)

[p295] \bar{\lambda} = \frac{L_{cr}}{i}\cdot\frac{1}{\pi}\sqrt{\frac{f_y}{E}} = \frac{3500}{54.8}\cdot\frac{1}{\pi}\sqrt{\frac{240}{200\,000}} = 0.704 \quad \text{(5.5a)}

[p296] Table 5.1, hollow sections (welded and seamless): α = 0.49 and λ̄0 = 0.40.

[p297] \varphi = 0.5\left[1 + \alpha(\bar{\lambda} - \bar{\lambda}_0) + \bar{\lambda}^2\right] = 0.5[1 + 0.49(0.704 - 0.40) + 0.704^2] = 0.822 \quad \text{(5.4)}

[p299] \chi = \frac{1}{\varphi + [\varphi^2 - \bar{\lambda}^2]^{0.5}} = \frac{1}{0.822 + [0.822^2 - 0.704^2]^{0.5}} = 0.802 \leq 1 \quad \text{(5.3)}

[p301] N_{b,Rd} = \frac{\chi Af_y}{\gamma_{M1}} = \frac{0.802(1948)(240)}{1.10} = 340.7\ \text{kN} \geq N_{Ed} = 250\ \text{kN} \quad (0.73) \quad \text{(5.2a)}

[p302] Conclusions

[p303] The 159×4 CHS in 1.4401 is adequate for the 3.5 m interior column. The stainless buckling curve, with α = 0.49 and the plateau ending at λ̄0 = 0.40, and γM1 = 1.10 together account for the 20% reduction from the cross-section resistance.

[p304] C094 — Stainless steel angle 100×100×10 bolted by one leg to a 10 mm gusset: 8 × M16 class 50 bolts, staggered (ACC_26)

[p305] Result. The design resistance of the joint is 232.6 kN. Bearing governs: the end bolt on the angle, with e1 = 30 mm, has a reduced k1 because the two staggered rows are only 35 mm apart. Every bolt must be taken at that lowest bolt resistance (EN 1993-1-8 3.7(1)), giving 8 × 29.1 kN.

[p306] The other modes are not critical:

[p307] bolt shear: 251.2 kN;

[p308] block tearing: 263.2 kN;

[p309] angle gross yield: 349.1 kN;

[p310] angle net section: 368.2 kN.

[p311] Verification route

[p312] Design Manual for Structural Stainless Steel, 3rd edition (the Manual), Section 6.2 (bolted connections). The Manual applies the BS EN 1993-1-8 framework with its stainless-specific values.

[p313] Spacing and edge distances (EN 1993-1-8 Table 3.3, Figure 3.1 for staggered rows).

[p314] Bolt shear: Fv,Rd = αfubA/γM2. For a threaded shear plane, α = 0.5 and A = As.

[p315] Bearing: Fb,Rd = k1αb fu,red d t/γM2, with the Manual's reduced tensile strength fu,red = 0.5fy + 0.6fu ≤ fu, and k1 and αb as in EN 1993-1-8 Table 3.4. The group resistance follows EN 1993-1-8 3.7(1).

[p316] Angle: gross yield Ag fy/γM0; net section with staggered holes (EN 1993-1-1 6.2.2.2(4)); eccentric single-leg connection by EN 1993-1-8 3.10.3 (β3).

[p317] Block tearing under eccentric loading, Veff,2,Rd (EN 1993-1-8 3.10.2(3)). The gusset is checked at the last bolt.

[p318] Engineering interpretation

[p319] Category A bearing connection, with the bolts in single shear through the threads, as stated.

[p320] The rows are staggered, so k1 uses the transverse row spacing p2 = 35 mm (EN 1993-1-8 Figure 3.1 definition). This value controls k1. In bearing, each angle bolt pushes towards the angle end (αb from e1 = 30 mm or 60 mm, or p1 = 60 mm within a row). Each gusset bolt pushes towards the near gusset edge.

[p321] The figure does not say which row holds the bolt 30 mm from the angle end. For block tearing, the conservative arrangement is assumed. The alternative is reported.

[p322] Materials, from Manual Table 3.1:

[p323] The angle, as a section, uses the bars, rods and sections values: fy = 200 N/mm² and fu = 500 N/mm².

[p324] The 10 mm gusset uses the hot-rolled plate values: fy = 220 N/mm² and fu = 520 N/mm².

[p325] The austenitic class 50 bolts have fub = 500 N/mm².

[p326] The angle is connected by one leg through two staggered rows. EN 1993-1-8 3.10.3 strictly covers a single row. Its β3 is applied with the in-row pitch p1 = 60 mm, which is conservative compared with the Manual's kr net-section rule (kr = 1.0 here).

[p327] Design data

[p328] 1. Spacing (EN 1993-1-8 Table 3.3)

[p329] e1 = 30 mm ≥ 1.2d0 = 21.6 mm

[p330] e2 = 25 mm ≥ 21.6 mm

[p331] p1 = 60 mm ≥ 2.2d0 = 39.6 mm

[p332] Staggered rows: p2 = 35 mm ≥ 1.2d0, with diagonal L = √(30² + 35²) = 46.1 mm ≥ 2.4d0 = 43.2 mm

[p333] All limits are satisfied.

[p334] 2. Bolt shear

[p335] F_{v,Rd} = \frac{\alpha f_{ub}A_s}{\gamma_{M2}} = \frac{0.5(500)(157)}{1.25} = 31.4\ \text{kN per bolt}, \qquad 8F_{v,Rd} = 251.2\ \text{kN}

[p336] 3. Bearing

[p337] k_1 = \min\left(2.8\frac{e_2}{d_0} - 1.7;\ 1.4\frac{p_2}{d_0} - 1.7;\ 2.5\right) = \min(2.19;\ 1.4\tfrac{35}{18} - 1.7 = 1.02;\ 2.5) = 1.02 \quad \text{(both rows)}

[p338] Fv,Rd = 31.4 kN is less than Fb,Rd for some bolts and greater for others, so 3.7(1) requires n × the smallest individual resistance:

[p339] F_{Rd,group} = 8\min(F_{v,Rd},\ F_{b,Rd}) = 8(29.1) = 232.6\ \text{kN}

[p340] 4. Angle: gross and net section

[p341] N_{pl,Rd} = \frac{A_gf_y}{\gamma_{M0}} = \frac{1920(200)}{1.10} = 349.1\ \text{kN}

[p343] A_{net} = \min\left[1920 - 18(10);\ 1920 - 2(18)(10) + \frac{s^2t}{4p_2}\right] = \min\left[1740;\ 1560 + \frac{30^2(10)}{4(35)}\right] = 1624\ \text{mm}^2

[p345] \beta_3 = 0.5 + 0.2\frac{p_1/d_0 - 2.5}{2.5} = 0.567\ (p_1 = 60\ \text{mm}), \qquad N_{u,Rd} = \frac{\beta_3A_{net}f_u}{\gamma_{M2}} = \frac{0.567(1624)(500)}{1.25} = 368.2\ \text{kN}

[p346] 5. Block tearing (eccentric, EN 1993-1-8 3.10.2(3))

[p347] Whole bolt group. Tension runs from the heel-side row to the toe through the staggered hole: Ant = (75 − 0.5 × 18 − 18 + 30²/(4 × 35)) × 10 = 544 mm². Shear runs along the heel-side row, assumed to hold the e1 = 30 mm bolt (conservative): Anv = (210 − 3.5 × 18) × 10 = 1470 mm².

[p348] V_{eff,2,Rd} = \frac{0.5f_uA_{nt}}{\gamma_{M2}} + \frac{f_yA_{nv}}{\sqrt{3}\,\gamma_{M0}} = \frac{0.5(500)(544)}{1.25} + \frac{200(1470)}{\sqrt{3}(1.10)} = 108.8 + 154.3 = 263.2\ \text{kN}

[p349] With the other row arrangement, Anv = 1770 mm² and the resistance is 294.7 kN. The toe strip alone carries only four bolts, giving 2 × 216.3 kN, which is not critical. The gusset at the last bolt, 240 mm wide, gives Npl = 240(10)(220)/1.10 = 480 kN, which is not critical either.

[p350] Conclusions

[p351] The joint resistance is NRd = 232.6 kN. The ultimate design load must not exceed this value, which satisfies both the shear and the bearing criteria of a Category A connection.

[p352] Bearing controls only because the tight 35 mm row spacing reduces k1 to 1.02. If the staggered layout were credited by using the 46 mm diagonal in place of p2, k1 would rise to 1.89 and bolt shear (251.2 kN) would govern. Increasing e1 at the angle end to 60 mm would also lift the group resistance to the shear limit.

[p353] C095 — Duplex stainless plate girder (1.4462) designed for shear: web 4×500, flanges 12×200, stiffened panels a = 1250 mm (ACC_26)

[p354] Result. The girder is adequate in shear: Vb,Rd = 204.5 + 25.4 = 229.9 kN against VEd = 220 kN (0.96). The supporting checks are satisfied:

[p355] bending, carried by the flanges alone: 0.54;

[p356] the load-bearing mid-span stiffener, including the tension-field force: 0.47;

[p357] the web–flange welds: 0.49.

[p358] Verification route

[p359] Design Manual for Structural Stainless Steel, 3rd edition (the Manual), Section 5.4 (flexural members), on the BS EN 1993-1-5 basis with the stainless-specific factors.

[p360] Material and partial factors (Manual Table 3.1, Table 2.1). Classification (Manual Table 4.2) and the need for a shear-buckling check: hw/t > 23ε√kτ/η.

[p361] Shear resistance (Manual 5.4.3): Vb,Rd = Vbw,Rd + Vbf,Rd ≤ ηfyw hw t/(√3γM1), with η = 1.20. The 3rd-edition stainless web factor is χw = 0.11 + 0.64/λ̄w − 0.05/λ̄w² for λ̄w > 0.60/η. The stainless flange anchorage length is c = a[0.17 + 3.5bftf²fyf/(thw²fyw)].

[p362] Bending and shear interaction (EN 1993-1-5 7.1) and flange-induced buckling (EN 1993-1-5 8).

[p363] Transverse stiffeners (Manual 5.4.5; EN 1993-1-5 9.1, 9.3, 9.4):

[p364] the load-bearing stiffener at mid-span, checked as a strut, with the tension-field force added (9.3.3(3));

[p365] rigidity, and torsional buckling of the flat stiffeners;

[p366] end stiffeners.

[p367] Welds (Manual Section 6.3; βw = 1.0): web–flange welds for the shear flow ηfyw t/(√3γM1), because VEd > Vbw,Rd (EN 1993-1-5 9.3.5(2)); stiffener–web welds.

[p368] Engineering interpretation

[p369] Simply supported span of 2.5 m with F = 440 kN at mid-span. Each 1250 mm panel carries VEd = 220 kN, and the moment rises to 275 kNm at mid-span. The flange contribution is evaluated with this maximum panel moment, which is conservative.

[p370] Stiffener pairs at the supports and under the load make a/hw = 2.5.

[p371] Only the top flange is laterally restrained. The stiffener buckling length is therefore conservatively taken as hw, rather than 0.75hw.

[p372] The 3rd-edition stainless web factor is the same for rigid and non-rigid end posts, so the end-post type does not affect Vbw,Rd.

[p373] Hot-rolled plate strengths are used for both the 4 mm web and the 12 mm flanges: fy = 460 N/mm² and fu = 640 N/mm².

[p374] The flange outstand measured from the weld toe is c/t = 7.70, just above the welded Class 3 limit of 11.0ε = 7.67. Its effective-width factor, ρ = 0.998 (Manual Eq. 4.1c), makes it effectively fully effective.

[p375] Design data

[p376] 1. Shear-buckling check needed?

[p377] k_\tau = 5.34 + 4.00\left(\frac{h_w}{a}\right)^2 = 5.34 + 4\left(\frac{500}{1250}\right)^2 = 5.98, \qquad \frac{h_w}{t} = 125 > \frac{23\varepsilon\sqrt{k_\tau}}{\eta} = \frac{23(0.698)\sqrt{5.98}}{1.2} = 32.7

[p378] The web is slender, so its shear-buckling resistance must be checked.

[p379] 2. Shear resistance (Manual 5.4.3)

[p380] \bar{\lambda}_w = \frac{h_w}{37.4t\varepsilon\sqrt{k_\tau}} = \frac{500}{37.4(4)(0.698)\sqrt{5.98}} = 1.959 > \frac{0.60}{\eta} = 0.50

[p382] \chi_w = 0.11 + \frac{0.64}{\bar{\lambda}_w} - \frac{0.05}{\bar{\lambda}_w^2} = 0.11 + 0.327 - 0.013 = 0.424, \quad V_{bw,Rd} = \frac{\chi_wf_{yw}h_wt}{\sqrt{3}\,\gamma_{M1}} = \frac{0.424(460)(500)(4)}{\sqrt{3}(1.10)} = 204.5\ \text{kN}

[p383] Flange contribution (bf = 200 mm ≤ 2 × 15εtf + tw = 255 mm):

[p384] c = a\left[0.17 + \frac{3.5b_ft_f^2f_{yf}}{th_w^2f_{yw}}\right] = 1250\left[0.17 + \frac{3.5(200)(12)^2}{4(500)^2}\right] = 338.5\ \text{mm}\ (c/a = 0.27)

[p386] V_{bf,Rd} = \frac{b_ft_f^2f_{yf}}{c\,\gamma_{M1}}\left[1 - \left(\frac{M_{Ed}}{M_{f,Rd}}\right)^2\right] = \frac{200(144)(460)}{338.5(1.10)}\left[1 - \left(\frac{275}{513.9}\right)^2\right] = 25.4\ \text{kN}

[p388] V_{b,Rd} = 204.5 + 25.4 = 229.9\ \text{kN} \leq \frac{\eta f_{yw}h_wt}{\sqrt{3}\gamma_{M1}} = 579.4\ \text{kN}; \qquad \frac{V_{Ed}}{V_{b,Rd}} = \frac{220}{229.9} = 0.96

[p389] 3. Bending and interaction

[p390] MEd = 275 kNm ≤ Mf,Rd = 513.9 kNm (0.54), so the flanges alone carry the moment.

[p391] η̄1 = 275/618.4 = 0.445, which is below Mf,Rd/Mpl,Rd = 0.831. The M–V interaction criterion of EN 1993-1-5 7.1(1) is therefore not required, even though η̄3 = 220/204.5 = 1.08.

[p392] Flange-induced buckling: hw/t = 125 ≤ 0.55(E/fyf)√(Aw/Afc) = 0.55(200 000/460)√(2000/2400) = 218.

[p393] 4. Transverse stiffeners

[p394] Mid-span load-bearing stiffener:

[p395] Effective section: 2 × 12×98 plus a web strip of 2(15εt) + ts = 95.7 mm, giving As = 2735 mm², Is = 12(200)³/12 = 8.0 × 10⁶ mm⁴ and is = 54.1 mm.

[p396] Tension-field force (EN 1993-1-5 9.3.3(3)): NEd = VEd − (1/λ̄w²)fyw hw t/(√3γM1) = 220 − 125.8 = 94.2 kN. This is added to F = 440 kN.

[p397] \bar{\lambda} = \frac{h_w}{i_s}\cdot\frac{1}{\pi}\sqrt{\frac{f_y}{E}} = \frac{500}{54.1}\cdot\frac{1}{\pi}\sqrt{\frac{460}{200\,000}} = 0.141 < \bar{\lambda}_0 = 0.20 \Rightarrow \chi = 1.0;\quad N_{b,Rd} = \frac{2735(460)}{1.10} = 1144\ \text{kN} \geq 534\ \text{kN}\ (0.47)

[p398] The buckling curve is Manual Table 5.1, welded open section, with α = 0.76 and λ̄0 = 0.20.

[p399] Stiffener outstand: b/t = 8.17 gives ρ = 0.978 (Manual Eq. 4.1c), a negligible loss.

[p400] Torsional buckling: It/Ip = (12/98)² = 0.0150 ≥ 5.3fy/E = 0.0122 (EN 1993-1-5 9.2.1(8)).

[p401] Rigidity: Ist = 8.0 × 10⁶ mm⁴ ≥ 0.75hwt³ = 24 000 mm⁴ (9.3.3).

[p402] End stiffeners: As = 2567 mm² (web strip on one side), giving Nb,Rd = 1074 kN against 220 kN (0.20).

[p403] 5. Welds (βw = 1.0, fu = 640 N/mm²)

[p404] f_{vw,d} = \frac{f_u}{\sqrt{3}\,\beta_w\gamma_{M2}} = \frac{640}{\sqrt{3}(1.0)(1.25)} = 295.6\ \text{N/mm}^2, \quad F_{w,Rd} = af_{vw,d} = 4(295.6) = 1182\ \text{N/mm per weld}

[p405] Web–flange welds: VEd > Vbw,Rd, so they are designed for ηfyw t/(√3γM1) = 1159 N/mm, or 579.5 N/mm per weld. This gives 579.5/1182 = 0.49. The elastic shear flow, VS/I = 190 N/mm per weld, is far lower.

[p406] Stiffener–web welds: 4 × 500 mm × 1.182 kN/mm = 2365 kN ≥ 440 kN (0.19).

[p407] Conclusions

[p408] The 4 mm duplex web (hw/t = 125) is adequate in shear, mainly through its post-buckling web contribution: 204.5 kN, with χw = 0.42. The flanges add 25.4 kN, enough to cover the 220 kN design shear with a 4% margin. The stiffener arrangement and welds are adequate.

[p409] C096 — Existing duplex plate girder (1.4462) under a new unstiffened mid-span point load, F = 110 kN through a 12 mm plate (ACC_26)

[p410] Result. The girder can carry the new load without a load-bearing stiffener.

[p411] Resistance of the web to the transverse force: FRd = 117.0 kN ≥ 110 kN (0.94).

[p412] Force–moment interaction (prEN 1993-1-5:2004 7.2): η2 + 0.8η1 = 0.94 + 0.8(0.13) = 1.04 ≤ 1.4.

[p413] Shear: 0.25. Bending: 0.13.

[p414] Verification route

[p415] Design Manual for Structural Stainless Steel, 3rd edition (the Manual), 5.4.4 (resistance of webs to transverse forces). The Manual adopts prEN 1993-1-5:2004 Section 6 with the stainless partial factor γM1 = 1.10.

[p416] Load type (a), applied through one flange and resisted by web shear: kF = 6 + 2(hw/a)². Then Fcr, the effective loaded length ℓy (m1, m2), λ̄F, χF = 0.5/λ̄F and FRd = fyw Leff tw/γM1.

[p417] Effective section in bending, with the Class 4 web (Manual 4.4, Eq. 4.1a), giving Mc,Rd = Weff fy/γM0.

[p418] Interaction of transverse force and bending: η2 + 0.8η1 ≤ 1.4 (prEN 1993-1-5:2004 7.2, as specified).

[p419] Shear resistance of the unstiffened 2.5 m panel (Manual 5.4.3), and the need for M–V interaction.

[p420] The support-stiffener verification is outside this task.

[p421] Engineering interpretation

[p422] The load is applied through a 12 mm thick plate bearing on the top flange, transverse to the girder. The stiff bearing length is therefore ss = 12 mm, with no further dispersion credited.

[p423] There is no stiffener under the load, so the web panel spans the full length between the support stiffeners: a = 2500 mm.

[p424] The previous UDL is replaced by the new load. Self-weight is not given and is neglected (it is small compared with 110 kN).

[p425] The top flange is laterally restrained, so LTB does not arise.

[p426] Materials: hot-rolled plate 1.4462, fy = 460 N/mm² (Manual Table 3.1), with E = 200 000 N/mm².

[p427] Section values as in C095: flanges 12×200, web 4×500, ε = 0.698.

[p428] Design data

[p429] 1. Resistance to the transverse force

[p430] k_F = 6 + 2\left(\frac{h_w}{a}\right)^2 = 6 + 2\left(\frac{500}{2500}\right)^2 = 6.08, \quad F_{cr} = 0.9k_FE\frac{t_w^3}{h_w} = 0.9(6.08)(200\,000)\frac{4^3}{500} = 140.1\ \text{kN}

[p432] m_1 = \frac{f_{yf}b_f}{f_{yw}t_w} = \frac{200}{4} = 50, \quad m_2 = 0.02\left(\frac{h_w}{t_f}\right)^2 = 0.02\left(\frac{500}{12}\right)^2 = 34.72\ (\text{since } \bar{\lambda}_F > 0.5)

[p434] \ell_y = s_s + 2t_f\left(1 + \sqrt{m_1 + m_2}\right) = 12 + 2(12)\left(1 + \sqrt{84.72}\right) = 256.9\ \text{mm} \leq a

[p436] \bar{\lambda}_F = \sqrt{\frac{\ell_yt_wf_{yw}}{F_{cr}}} = \sqrt{\frac{256.9(4)(460)}{140\,083}} = 1.837, \quad \chi_F = \frac{0.5}{\bar{\lambda}_F} = 0.272, \quad L_{eff} = \chi_F\ell_y = 69.9\ \text{mm}

[p438] F_{Rd} = \frac{f_{yw}L_{eff}t_w}{\gamma_{M1}} = \frac{460(69.9)(4)}{1.10} = 117.0\ \text{kN} \geq F_{Ed} = 110\ \text{kN}, \qquad \eta_2 = \frac{110}{117.0} = 0.94

[p439] 2. Bending resistance (effective section)

[p440] Web in bending, ψ = −1 and kσ = 23.9:

[p441] \bar{\lambda}_p = \frac{h_w/t_w}{28.4\varepsilon\sqrt{k_\sigma}} = \frac{125}{28.4(0.698)\sqrt{23.9}} = 1.291, \quad \rho = \frac{0.772}{\bar{\lambda}_p} - \frac{0.125}{\bar{\lambda}_p^2} = 0.598 - 0.075 = 0.523 \quad \text{(Manual 4.1a)}

[p442] beff = 0.523(250) = 130.8 mm. Of this, be1 = 52.3 mm lies next to the compression flange and be2 = 78.5 mm next to the neutral axis. The 119.2 mm between them is ineffective.

[p443] The flanges are effectively fully effective (ρ = 0.998).

[p444] Effective section: Ieff = 34 595 cm⁴, with the neutral axis 239.6 mm above the bottom of the web. So Weff,com = 1270 cm³ and Weff,ten = 1375 cm³.

[p445] M_{c,Rd} = \frac{W_{eff,min}f_y}{\gamma_{M0}} = \frac{1270 \times 10^3(460)}{1.10} = 531.1\ \text{kNm}, \qquad \eta_1 = \frac{68.75}{531.1} = 0.13

[p446] 3. Interaction of transverse force and bending (prEN 1993-1-5:2004 7.2)

[p447] \eta_2 + 0.8\eta_1 = 0.940 + 0.8(0.129) = 1.04 \leq 1.4

[p448] 4. Shear (unstiffened panel, a = 2500 mm)

[p449] k_\tau = 5.34 + 4\left(\frac{500}{2500}\right)^2 = 5.50, \quad \bar{\lambda}_w = \frac{500}{37.4(4)(0.698)\sqrt{5.50}} = 2.043, \quad \chi_w = 0.11 + \frac{0.64}{2.043} - \frac{0.05}{2.043^2} = 0.411

[p451] V_{bw,Rd} = \frac{0.411(460)(500)(4)}{\sqrt{3}(1.10)} = 198.6\ \text{kN}; \quad V_{b,Rd} = 198.6 + 17.5 = 216.1\ \text{kN} \geq V_{Ed} = 55\ \text{kN}\ (0.25)

[p452] η̄3 = 55/198.6 = 0.28 ≤ 0.5, so the bending resistance is not reduced for shear (EN 1993-1-5 7.1(1)).

[p453] Conclusions

[p454] The existing girder can resist the new 110 kN load applied through the 12 mm plate without an added stiffener. The margin is small (FRd = 117.0 kN). The 4 mm web is very slender (λ̄F = 1.84), so the resistance depends almost entirely on the effective loaded length, and the stiff bearing length matters a great deal. A longer bearing plate, or a pair of stiffeners under the load, would be needed if FEd increased by more than about 6%.


Table 1


Case | Member and topic | Governing check | Result | Verdict

C075 | Cold-formed lipped channel, major-axis bending | Effective properties (χd = 0.683) | Ieff = 70.6 cm⁴, Weff,com = 8.46 cm³, Mc,Rd = 2.96 kNm | Determined

C076 | Built-up back-to-back stud, compression | Flexural buckling z–z | 0.85 | Adequate (1.01 if joists continuous)

C078 | Built-up portal column, N + M | EN 1993-1-1 Eq. (6.62) | 0.94 | Adequate (EN 1993-1-3 Eq. 6.36: 1.03)

C085 | Double-angle truss tie, S235 | (a) gross yield; (b) net section, β2 | (a) 0.97; (b) 1.40 → 0.94 with 2 × L60×60×6 | (a) OK; (b) L50 fails, L60 OK

C086 | HEB 340 inner column, S355 | Flexural buckling z–z | 0.81 | Adequate

C088 | IPE 450 frame beam, top-flange load | LTB, 6.3.2.3 (energy-method Mcr) | 0.80 | Adequate

C091 | Stainless CHS 159×4 column | Flexural buckling (Manual 5.3) | 0.73 | Adequate

C094 | Stainless angle bolted joint | Bolt bearing (group rule) | NRd = 232.6 kN | Resistance determined

C095 | Duplex plate girder, shear | Vbw,Rd + Vbf,Rd | 0.96 | Adequate

C096 | Duplex girder, unstiffened point load | Transverse force FRd | 0.94 (η2 + 0.8η1 = 1.04 ≤ 1.4) | Adequate


Table 2


Item | Value | Source

Dimensions | h = 150, b1 = 47 (compression), b2 = 41, c = 16, r = 3 mm; tnom = 1.0 mm, t = 0.96 mm (steel core) | Problem; EN 1993-1-3 3.2.4

Material | fyb = 350 N/mm², E = 210 000 N/mm², ν = 0.3, γM0 = 1.0; ε = √(235/350) = 0.819 | Problem

Notional widths | hp = h − t = 149.04, bp1 = 46.04, bp2 = 40.04, cp = c − t/2 = 15.52 mm | 5.1(3), Figure 5.1

Limits | b/t = 49 ≤ 60; c/t = 16.7 ≤ 50; h/t = 156 ≤ 500; c/b = 0.34 and 0.39, within 0.2 to 0.6 | Table 5.1; 5.2(2)

Gross section (midline) | A = 255.5 mm²; zG = 76.2 mm above the tension-flange midline; Iy = 85.64 cm⁴; Wy,com = 11.76 cm³ | Calculated


Table 3


Step | χd used | Flange λ̄p,red / ρ | be1 = be2 (mm) | Lip λ̄p,red / ρ | ceff (mm) | σcr,s (N/mm²) | χd new

1 | 0.646 | 0.828 / 0.887 | 20.41 | 0.790 / 0.965 | 14.98 | — | 0.688

2 | 0.688 | 0.855 / 0.869 | 20.00 | 0.815 / 0.944 | 14.65 | — | 0.682

3 to 5 (converged) | 0.683 | 0.852 / 0.871 | 20.05 | 0.812 / 0.946 | 14.69 | 295.4 | 0.683


Table 4


Property | Gross | Effective

Neutral axis above the tension-flange midline (mm) | 76.20 | 65.63

Iy (cm⁴) | 85.64 | 70.61

Wy,com, to the compression-flange midline (cm³) | 11.76 | 8.46

Wy,ten (cm³) | 11.24 | 10.76


Table 5


Item | Value | Source

Channel (each) | h = 150, b = 40, c = 15, r = 3 mm; t = 1.16 mm (tnom = 1.2 mm) | Problem

Notional widths | hp = 148.84, bp = 38.84, cp = 14.42 mm | 5.1(3)

Limits | b/t = 34.5 ≤ 60; c/t = 12.9 ≤ 50; h/t = 129 ≤ 500; c/b = 0.375 | Table 5.1; 5.2(2)

S350GD+Z | fyb = 350 N/mm², E = 210 000 N/mm², G = 81 000 N/mm²; ε = 0.819 | Problem

Partial factors | γM0 = γM1 = 1.0; γG = 1.35, γQ = 1.50 | Problem


Table 6


Property | Value

A (gross), Aeff | 592.4 mm², 325.8 mm² (Aeff/A = 0.550)

Iy, iy | 193.9 cm⁴, 57.2 mm

Iz, iz | 19.89 cm⁴, 18.3 mm

It (double web as 2t) | Σbt³/3 = 4(38.84 + 14.42)(1.16)³/3 + 148.84(2.32)³/3 = 730 mm⁴

Iw (pole at centroid; flanges plus lips) | 4t[(hp/2)²b′³ + b′²((hp/2 + cp)³ − (hp/2)³)]/3 = 1219 cm⁶ (b′ = bp + t/2)

i0² = iy² + iz² | 3608 mm²


Table 7


Mode | Ncr (kN) | λ̄ = √(Aeff fyb/Ncr) | Φ | χ | Nb,Rd = χAeff fyb/γM1 (kN) | NEd/Nb,Rd

Flexural y–y | 446.5 | 0.505 | 0.680 | 0.882 | 100.5 | 0.30

Flexural z–z | 45.8 | 1.578 | 1.979 | 0.315 | 35.9 | 0.85

Torsional | 94.2 | 1.100 | 1.258 | 0.535 | 61.0 | 0.50


Table 8


Check | Utilisation | Verdict

Cross-section, Aeff fyb | 0.27 | OK

Flexural buckling y–y | 0.30 | OK

Flexural buckling z–z | 0.85 | OK

Torsional buckling | 0.50 | OK


Table 9


Item | Value | Source

Channel (each) | h = 350, b = 96, c = 32, r = 3 mm; t = 2.96 mm | Problem

Notional widths | hp = 347.04, bp = 93.04, cp = 30.52 mm | 5.1(3)

Limits | b/t = 32.4; c/t = 10.8; h/t = 118; c/b = 0.333 | Table 5.1; 5.2(2)

S350GD+Z | fyb = 350 N/mm², E = 210 000, G = 81 000 N/mm²; ε = 0.819; γM0 = γM1 = 1.0 | Problem

Actions (first order) | NEd = 44.82 kN, My,Ed = 68.95 kNm | Problem


Table 10


Load case | kf | K1 (N/mm²) | σcr,s (N/mm²) | λ̄d | χd, converged

Compression | 1 | 0.400 | 357.8 | 0.989 | 0.755

Bending (flange 2 in tension) | 0 | 0.563 | 424.4 | 0.908 | 0.814


Table 11


Property | Value

A, Aeff | 3517 mm², 1984 mm² (0.564)

Iy, iy / Iz, iz | 6287 cm⁴, 133.7 mm / 656.7 cm⁴, 43.2 mm

Weff,y (2 × 160.1) | 320.2 cm³ (gross Wel,y = 362.3 cm³)

It (separate webs), Iw | 1.03 cm⁴; 215 650 cm⁶


Table 12


Mode | Ncr (kN) | λ̄ | χ | Nb,Rd (kN)

Flexural y–y | 8144 | 0.292 | 0.967 | 671.4

Flexural z–z | 850.7 | 0.903 | 0.659 | 457.5

Torsional | 1457 | 0.690 | 0.789 | 547.9


Table 13


Check | Utilisation | Verdict

Cross-section, Eq. (6.25) | 0.68 | OK

Shear (6.1.5) | 0.10 | OK

Flexural buckling z–z | 0.10 | OK

LTB | 0.85 | OK

Interaction, EN 1993-1-1 Eq. (6.62) | 0.94 | OK

Simplified alternative, EN 1993-1-3 Eq. (6.36) | 1.03 | Slightly exceeded


Table 14


Item | Value | Source

S235, t ≤ 40 mm | fy = 235 N/mm², fu = 360 N/mm² | EN 1993-1-1 Table 3.1

L50×50×5 | A = 4.80 cm² (each) | EN 10056-1

L60×60×6 | A = 6.91 cm² (each) | EN 10056-1

Bolted detail | d0 = 18 mm, p1 = 100 mm, e1 = 50 mm, two bolts in one line | Figure 1.1

Partial factors | γM0 = 1.0, γM2 = 1.25 | EN 1993-1-1 6.1 (recommended)


Table 15


Alternative | Section | Governing check | Nt,Rd (kN) | Utilisation | Verdict

(a) Welded | 2 × L50×50×5 | Gross yield | 225.7 | 0.97 | Adequate

(b) Bolted | 2 × L50×50×5 | Net section, β2 = 0.7 | 157.2 | 1.40 | Not adequate

(b) Bolted, revised | 2 × L60×60×6 | Net section, β2 = 0.7 | 235.1 | 0.94 | Adequate


Table 16


Item | Value | Source

HEB 340 | h = 340, b = 300, tw = 12.0, tf = 21.5, r = 27 mm; A = 170.9 cm², Iy = 36 660 cm⁴, Iz = 9690 cm⁴, iy = 14.65 cm, iz = 7.53 cm, It = 257 cm⁴, Iw = 2.454 dm⁶ | European section tables (verified by integration of the dimensions)

S355, 16 < t ≤ 40 mm | fy = 345 N/mm²; ε = √(235/345) = 0.825 | BS EN 10025-2 Table 7; UK NA NA.2.4

Partial factors | γM0 = γM1 = 1.0 | UK NA NA.2.15

Actions | NEd = 3326 kN; L = LEy = LEz = 4335 mm | Problem


Table 17


Check | Resistance (kN) | Utilisation | Verdict

Cross-section, Eq. (6.10) | 5896 | 0.56 | OK

Flexural buckling y–y | 5502 | 0.60 | OK

Flexural buckling z–z | 4116 | 0.81 | OK

Torsional buckling | Ncr,T = 17 650 ≫ Ncr,z | — | Not critical


Table 18


Item | Value | Source

IPE 450 | h = 450, b = 190, tw = 9.4, tf = 14.6, r = 21 mm; A = 98.8 cm², Iy = 33 740 cm⁴, Wpl,y = 1702 cm³, Iz = 1676 cm⁴, It = 66.87 cm⁴, Iw = 0.791 dm⁶ | European section tables (checked by integration)

S275, t ≤ 40 mm | fy = 275 N/mm²; ε = 0.924 | EN 1993-1-1 Table 3.1

Loads (design) | pEd = 12 kN/m on the top flange of A–B; PEd = 20 kN horizontal at B | Problem

Geometry | Beam 10 m, column 5 m | Figure 1.1


Table 19


Load position | Mcr, related to Mmax = 104.2 kNm | Equivalent factor

At the shear centre (zg = 0) | 188.9 kNm | C1 = 188.9/156.6 = 1.207

At the top flange (zg = +225 mm) | 134.2 kNm | C2 = 0.70


Table 20


Check | Utilisation | Verdict

Bending, 6.2.5 | 0.22 | OK

Shear, 6.2.6 | 0.09 | OK

LTB, 6.3.2.3 (curve c, top-flange load) | 0.80 | OK

LTB, 6.3.2.2 (comparison) | 0.94 | OK

Frame sway, αcr | 40 ≥ 10 | First order OK


Table 21


Item | Value | Source

CHS 159×4 | A = π(d − t)t = 1948 mm², I = π[d⁴ − (d − 2t)⁴]/64 = 585.3 cm⁴, i = 54.8 mm | Calculated

Grade 1.4401, cold-rolled strip | fy = 240 N/mm², fu = 530 N/mm², E = 200 000 N/mm² | Manual Table 3.1, Section 3

Partial factors | γM0 = 1.10, γM1 = 1.10 | Manual Table 2.1


Table 22


Check | Resistance (kN) | Utilisation | Verdict

Classification | d/t = 39.8 ≤ 50ε² | Class 1 | —

Cross-section compression | 425.0 | 0.59 | OK

Flexural buckling | 340.7 | 0.73 | OK


Table 23


Item | Value | Source

Angle 100×100×10 | A = 19.2 cm² | EN 10056-1

Holes | d0 = 18 mm (M16, As = 157 mm²) | Problem

Geometry | Rows 40 mm from the toe and 25 mm from the heel edge, p2 = 35 mm; p1 = 60 mm per row; stagger s = 30 mm; e1 = 30 mm at the angle end and at the gusset edge | Figure 1.1

Partial factors | γM0 = 1.10, γM2 = 1.25 | Manual Table 2.1

fu,red | Angle: 0.5(200) + 0.6(500) = 400 N/mm². Gusset: 0.5(220) + 0.6(520) = 422 N/mm² | Manual Section 6.2


Table 24


Bolt (ply) | αb | Fb,Rd = k1αb fu,red d t/γM2 (kN)

Angle, end bolt e1 = 30 mm | 30/54 = 0.556 | 1.02(0.556)(400)(16)(10)/1.25 = 29.1

Angle, end bolt of the other row (e1 = 60 mm) | min(1.11, fub/fu = 1.0) = 1.0 | 52.3

Angle, inner bolts (p1 = 60 mm) | 60/54 − 0.25 = 0.861 | 45.1

Gusset, end bolt e1 = 30 mm | 0.556 | 30.7

Gusset, inner bolts | 0.861 | 47.5


Table 25


Mode | Resistance (kN)

Bearing, group (end bolt on the angle) | 232.6

Bolt shear (8 × 31.4) | 251.2

Block tearing, angle | 263.2

Gross yield, angle | 349.1

Net section, angle (β3) | 368.2

Gusset at the last bolt | 480


Table 26


Item | Value | Source

Grade 1.4462, hot-rolled plate | fy = 460 N/mm², fu = 640 N/mm², E = 200 000 N/mm² | Manual Table 3.1

ε | [(235/460)(200 000/210 000)]^0.5 = 0.698 | Manual Table 4.2

Partial factors | γM0 = γM1 = 1.10, γM2 = 1.25; η = 1.20 | Manual Table 2.1, 5.4.3

Section | Flanges 12×200, web 4×500 (hw/t = 125), stiffeners 2 × 12×98, welds a = 4 mm | Problem

Derived | Wpl = 1.479 × 10⁶ mm³, Mpl,Rd = 618.4 kNm; Mf,Rd = bftf(hw + tf)fy/γM0 = 513.9 kNm | Calculated


Table 27


Check | Utilisation | Verdict

Shear buckling resistance, Vbw,Rd + Vbf,Rd | 0.96 | OK

Bending (flanges alone) | 0.54 | OK; no M–V interaction needed

Flange-induced buckling | 125 ≤ 218 | OK

Mid-span load-bearing stiffener | 0.47 | OK

End stiffeners | 0.20 | OK

Web–flange welds | 0.49 | OK

Stiffener welds | 0.19 | OK


Table 28


Item | Value | Source

Section | bf = 200, tf = 12, hw = 500, tw = 4 mm; support stiffeners 12×98 (pairs) | Problem

Material | fyf = fyw = 460 N/mm², E = 200 000 N/mm² | Manual Table 3.1

Partial factors | γM0 = γM1 = 1.10 | Manual Table 2.1

Actions | FEd = 110 kN at mid-span; MEd = FL/4 = 68.75 kNm; VEd = 55 kN | Problem, statics


Table 29


Check | Utilisation | Verdict

Transverse force on the unstiffened web, η2 | 0.94 | OK

Force–bending interaction, η2 + 0.8η1 ≤ 1.4 | 1.04 / 1.4 | OK

Bending, η1 | 0.13 | OK

Shear | 0.25 | OK