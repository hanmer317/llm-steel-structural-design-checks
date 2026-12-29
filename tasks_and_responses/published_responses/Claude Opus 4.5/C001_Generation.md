[p4] C001: Lateral-Torsional Buckling with Destabilising Load

[p5] Design Approach

[p6] Verification route: Lateral-torsional buckling resistance of a simply supported beam under central point load, comparing stabilising (bottom flange) and destabilising (top flange) load application points.

[p7] Standards: BS EN 1993-1-1:2005+A1 (general rules), UK National Annex, NCCI SN003 (elastic critical moment for LTB).

[p8] Method: §6.3.2.3 (Method 2, general case) with UK NA parameters λ̄_LT,0 = 0.4, β = 0.75.

[p9] Section and Material Properties

[p10] Section: 305 × 165 × 46 UKB (BS EN 10365)

[p11] Property

[p12] Value

[p13] Unit

[p14] h

[p15] 306.6

[p16] mm

[p17] b

[p18] 165.7

[p19] mm

[p20] t_w

[p21] 6.7

[p22] mm

[p23] t_f

[p24] 11.8

[p25] mm

[p26] r

[p27] 8.9

[p28] mm

[p29] A

[p30] 5875

[p31] mm²

[p32] I_y

[p33] 9899

[p34] cm⁴

[p35] I_z

[p36] 896

[p37] cm⁴

[p38] W_pl,y

[p39] 720

[p40] cm³

[p41] I_t

[p42] 22.2

[p43] cm⁴

[p44] I_w

[p45] 0.195

[p46] dm⁶

[p47] Material: S275 (BS EN 10025-2 Table 7, t_f = 11.8 mm ≤ 16 mm): f_y = 275 N/mm², f_u = 410 N/mm²

[p48] Partial factors (UK NA): γ_M0 = 1.00, γ_M1 = 1.00

[p49] Design Actions

[p50] Span L = 7000 mm, central point load F_Ed = 55 kN

[p51] M_Ed = F_Ed × L / 4 = 55 × 7000 / (4 × 10³) = 96.25 kNm

[p52] Cross-Section Classification (BS EN 1993-1-1 Table 5.2)

[p53] ε = √(235/275) = 0.9244

[p54] Flange outstand: c/t_f = [(165.7 − 6.7 − 2×8.9)/2] / 11.8 = 65.6/11.8 = 5.56 ≤ 9ε = 8.32 → Class 1

[p55] Web in bending: c/t_w = (306.6 − 2×11.8 − 2×8.9) / 6.7 = 265.2/6.7 = 39.58 ≤ 72ε = 66.56 → Class 1

[p56] Section is Class 1.

[p57] Elastic Critical Moment (NCCI SN003)

[p58] M_cr = C₁ × (π²EI_z)/(k_zL)² × [√((k_z/k_w)²·I_w/I_z + (k_zL)²·GI_t/(π²EI_z) + (C₂z_g)²) − C₂z_g]

[p59] Parameters: C₁ = 1.348, C₂ = 0.630 (central point load, SN003 Table 3.1); k_z = k_w = 1.0

[p60] Case 1 — Bottom flange loading (stabilising): z_g = −h/2 = −153.3 mm

[p61] M_cr = 1.348 × 24,578 × [√(21,763 + 17,006 + 9,329) + 96.6] = 192.5 kNm

[p62] λ̄_LT = √(W_pl,y·f_y / M_cr) = √(720×10³ × 275 / 192.5×10⁶) = 1.0186

[p63] h/b = 306.6/165.7 = 1.85 ≤ 2 → Curve b (Table 6.5), α_LT = 0.34

[p64] Φ_LT = 0.5[1 + 0.34(1.0186 − 0.4) + 0.75 × 1.0186²] = 0.9940

[p65] χ_LT = 1/(0.9940 + √(0.9940² − 0.75 × 1.0186²)) = 0.691

[p66] M_b,Rd = 0.691 × 720×10³ × 275 / 10⁶ = 136.8 kNm

[p67] Utilisation = 96.25/136.8 = 70.3% → ADEQUATE ✓

[p68] Case 2 — Top flange loading (destabilising): z_g = +h/2 = +153.3 mm

[p69] M_cr = 1.348 × 24,578 × [√(21,763 + 17,006 + 9,329) − 96.6] = 93.8 kNm

[p70] λ̄_LT = √(720×10³ × 275 / 93.8×10⁶) = 1.4590

[p71] Φ_LT = 0.5[1 + 0.34(1.4590 − 0.4) + 0.75 × 1.4590²] = 1.4782

[p72] χ_LT = min(1/(Φ_LT + √(Φ_LT² − β·λ̄²)), 1/λ̄²) = 0.448

[p73] M_b,Rd = 0.448 × 720×10³ × 275 / 10⁶ = 88.7 kNm

[p74] Utilisation = 96.25/88.7 = 108.5% → NOT ADEQUATE ✗

[p75] Conclusion

[p76] The 305 × 165 × 46 UKB is adequate when the 55 kN point load is applied to the bottom flange (stabilising, 70.3% utilisation) but not adequate when applied to the top flange (destabilising, 108.5% utilisation). This demonstrates the significant effect of load application point on LTB resistance: top flange loading reduces M_cr by more than half, from 192.5 kNm to 93.8 kNm.

[p77] 