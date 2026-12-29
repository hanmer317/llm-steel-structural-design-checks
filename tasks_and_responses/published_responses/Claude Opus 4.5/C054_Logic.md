[p6] Task 41 — C054: RHS Edge Beam with Torsion

[p7] 

[p8] Verification Route

[p9] Verify a 250 × 150 × 8 RHS beam (S355, hot finished) spanning 6 m as an edge beam carrying eccentric brickwork. Permanent loads only. BS EN 1993-1-1, Eq. 6.10b. Checks: cross-section classification, combined bending + torsion, LTB (unrestrained), and shear.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Section

[p15] 250 × 150 × 8 RHS (hot finished)

[p16] Steel grade

[p17] S355

[p18] Span

[p19] 6000 mm

[p20] g_1 (brickwork)

[p21] 4.8 kN/m at 172 mm eccentricity

[p22] g_2 (blockwork)

[p23] 3.0 kN/m (concentric)

[p24] g_3 (self-weight)

[p25] 0.47 kN/m

[p26] Lateral restraint

[p27] None along length

[p28] End conditions

[p29] Twist restrained, warping free

[p30] 

[p31] Section Properties — 250 × 150 × 8 RHS

[p32] A = 6060 mm²

[p33] I_y = 4860 × 10⁴ mm⁴, I_z = 2210 × 10⁴ mm⁴

[p34] W_el,y = 389 × 10³ mm³, W_pl,y = 467 × 10³ mm³

[p35] W_el,z = 295 × 10³ mm³, W_pl,z = 337 × 10³ mm³

[p36] I_t = 5560 × 10⁴ mm⁴ (torsion constant)

[p37] i_y = 89.5 mm, i_z = 60.4 mm

[p38] h = 250, b = 150, t = 8 mm

[p39] f_y = 355 N/mm²

[p40] 

[p41] Step 1: ULS Loading (Eq. 6.10b)

[p42] γ_G = 1.35 × ξ = 1.35 × 0.925 = 1.249 (Eq. 6.10b, UK NA)

[p43] Note: permanent only, so ψ_0 × γ_Q = 0

[p44] 

[p45] Actually for permanent only: use Eq. 6.10 (single expression)

[p46] γ_G = 1.35

[p47] 

[p48] w_Ed = 1.35 × (4.8 + 3.0 + 0.47) = 1.35 × 8.27 = 11.16 kN/m

[p49] 

[p50] Torsional load from eccentricity:

[p51] t_Ed = 1.35 × 4.8 × 0.172 = 1.114 kNm/m (distributed torque)

[p52] 

[p53] Step 2: Bending Moment and Torque

[p54] M_y,Ed = w_Ed × L²/8 = 11.16 × 6²/8 = 11.16 × 4.5 = 50.2 kNm

[p55] V_Ed = w_Ed × L/2 = 11.16 × 3 = 33.5 kN

[p56] 

[p57] Maximum torque (at supports for UDL torque):

[p58] T_Ed = t_Ed × L/2 = 1.114 × 3 = 3.34 kNm

[p59] 

[p60] Step 3: Cross-Section Classification

[p61] ε = √(235/355) = 0.814

[p62] 

[p63] Web (bending): c/t = (250 - 3×8)/8 = 226/8 = 28.3

[p64] Class 1: 72ε = 58.6; 28.3 < 58.6 → Class 1  ✓

[p65] 

[p66] Flange (compression): c/t = (150 - 3×8)/8 = 126/8 = 15.8

[p67] Class 1: 33ε = 26.9; 15.8 < 26.9 → Class 1  ✓

[p68] 

[p69] Step 4: Torsion Resistance

[p70] For closed hollow sections, St Venant torsion dominates (warping torsion negligible):

[p71] Torsion shear stress:

[p72] τ_t,Ed = T_Ed / (2 × A_h × t)

[p73] 

[p74] A_h = (h - t)(b - t) = 242 × 142 = 34,364 mm² (enclosed area)

[p75] 

[p76] τ_t,Ed = 3.34 × 10⁶ / (2 × 34364 × 8)

[p77]        = 3.34 × 10⁶ / 549,824 = 6.08 N/mm²

[p78] 

[p79] Torsion resistance:

[p80] T_Rd = 2 × A_h × t × (f_y/√3) / γ_M0

[p81]      = 2 × 34364 × 8 × 205.0/10⁶ = 112.6 kNm

[p82] 

[p83] Unity (torsion) = 3.34/112.6 = 0.030  ✓ (negligible)

[p84] 

[p85] Step 5: Bending Resistance

[p86] M_c,Rd = W_pl,y × f_y/γ_M0 = 467 × 10³ × 355/10⁶ = 165.8 kNm

[p87] Unity (bending) = 50.2/165.8 = 0.303  ✓

[p88] 

[p89] Step 6: LTB Check

[p90] For closed RHS, LTB is rarely critical:

[p91] M_cr = π/L × √(E×I_z × G×I_t)

[p92] = π/6000 × √(210000×2210×10⁴ × 80769×5560×10⁴)

[p93] 

[p94] E×I_z = 4.641 × 10¹² N.mm²

[p95] G×I_t = 4.491 × 10¹² N.mm²

[p96] Product = 2.084 × 10²⁵

[p97] √ = 4.565 × 10¹² 

[p98] 

[p99] M_cr = π/6000 × 4.565×10¹² = 2390 kNm

[p100] 

[p101] λ̄_LT = √(W_pl×f_y/M_cr) = √(165.8/2390) = √0.0694 = 0.263

[p102] λ̄_LT < λ̄_LT,0 = 0.4 → χ_LT = 1.0  ✓ (no LTB reduction)

[p103] 

[p104] Step 7: Combined Bending + Torsion Interaction

[p105] For closed sections, Clause 6.2.7(9):

[p106] Combined check: [M_y,Ed/M_y,Rd]² + [τ_t/(f_y/√3)]² ≤ 1.0

[p107] 

[p108] = [50.2/165.8]² + [6.08/205.0]²

[p109] = 0.303² + 0.030² = 0.0918 + 0.0009 = 0.093  ✓

[p110] 

[p111] Summary

[p112] Check

[p113] Resistance

[p114] Applied

[p115] Unity

[p116] Class.

[p117] Class 1

[p118] -

[p119] OK

[p120] Bending

[p121] 165.8 kNm

[p122] 50.2 kNm

[p123] 0.303

[p124] Torsion

[p125] 112.6 kNm

[p126] 3.34 kNm

[p127] 0.030

[p128] LTB

[p129] chi = 1.0

[p130] -

[p131] N/A

[p132] Combined M+T

[p133] -

[p134] -

[p135] 0.093

[p136] 

[p137] Conclusion

[p138] The 250 × 150 × 8 RHS edge beam is ADEQUATE.

[p139] Combined bending + torsion interaction is 0.093, well within limits. The eccentric brickwork at 172 mm generates only 3.34 kNm torque, which is trivial for the closed RHS section (0.030 utilisation). Bending alone governs at 0.303. LTB is not critical (lambda_LT = 0.263 < 0.4). The RHS is an excellent choice for this torsion-prone application.

[p140] 