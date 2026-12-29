[p5] Task 1 — C001: Lateral-Torsional Buckling

[p6] 305×165×46 UKB, S275 steel, 7.0 m span, central point load 55 kN

[p7] 

[p8] 1. Verification Route

[p9] 1) Section properties and material strength

[p10] 2) Cross-section classification under bending (Table 5.2)

[p11] 3) Design bending moment M_Ed from central point load

[p12] 4) Elastic critical moment M_cr for two load application cases (NCCI SN003a)

[p13] 5) LTB slenderness λ̄_LT and reduction factor χ_LT (Clause 6.3.2.3 + UK NA)

[p14] 6) Design buckling resistance moment M_b,Rd

[p15] 7) Adequacy check: M_Ed ≤ M_b,Rd

[p16] 

[p17] 2. Numerical Calculations

[p18] Section Properties — 305×165×46 UKB (SCI P363)

[p19] Property

[p20] Value

[p21] Property

[p22] Value

[p23] h

[p24] 306.6 mm

[p25] b

[p26] 165.7 mm

[p27] t_w

[p28] 6.7 mm

[p29] t_f

[p30] 11.8 mm

[p31] r

[p32] 8.9 mm

[p33] A

[p34] 58.7 cm²

[p35] I_y

[p36] 9899 cm⁴

[p37] I_z

[p38] 896 cm⁴

[p39] W_pl,y

[p40] 720 cm³

[p41] W_el,y

[p42] 646 cm³

[p43] I_T

[p44] 22.2 cm⁴

[p45] I_w

[p46] 0.1950 dm⁶

[p47] 

[p48] Material Strength

[p49] S275 steel, t_f = 11.8 mm ≤ 16 mm → f_y = 275 MPa (BS EN 10025-2, Table 7)

[p50] γ_M0 = γ_M1 = 1.0 (UK NA to BS EN 1993-1-1)

[p51] ε = √(235/275) = 0.924

[p52] 

[p53] Cross-Section Classification (Table 5.2)

[p54] Flange (outstand, compression):

[p55] c_f = (b − t_w − 2r)/2 = (165.7 − 6.7 − 17.8)/2 = 70.6 mm

[p56] c_f/t_f = 70.6/11.8 = 5.98

[p57] Class 1 limit: 9ε = 9 × 0.924 = 8.32 → 5.98 < 8.32 → Flange Class 1

[p58] Web (bending):

[p59] c_w = h − 2t_f − 2r = 306.6 − 23.6 − 17.8 = 265.2 mm

[p60] c_w/t_w = 265.2/6.7 = 39.6

[p61] Class 1 limit: 72ε = 72 × 0.924 = 66.5 → 39.6 < 66.5 → Web Class 1

[p62] Cross-section is Class 1 → use W_pl,y.

[p63] 

[p64] Design Bending Moment

[p65] M_Ed = F_Ed × L/4 = 55 × 7.0/4 = 96.25 kN·m

[p66] 

[p67] Elastic Critical Moment M_cr (NCCI SN003a)

[p68] General formula with load-height effect:

[p69] M_cr = C₁ × π²EI_z/(kL)² × {√[I_w/I_z + (kL)²GI_T/(π²EI_z) + (C₂z_g)²] − C₂z_g}

[p70] 

[p71] Parameters: E = 210 000 MPa, G = 81 000 MPa, k = 1.0, L = 7000 mm

[p72] C₁ = 1.348, C₂ = 0.630 (simply supported, central point load)

[p73] 

[p74] Intermediate quantities:

[p75] π²EI_z/(kL)² = 9.870 × 210 000 × 8.96×10⁶ / 7000² = 3.790 × 10⁵ N

[p76] I_w/I_z = 1.950×10¹¹ / 8.96×10⁶ = 21 763 mm²

[p77] (kL)²GI_T/(π²EI_z) = 47 445 mm²

[p78] 

[p79] Case 1 — Load at bottom flange (stabilising):

[p80] z_g = −h/2 = −153.3 mm (load below shear centre)

[p81] C₂z_g = 0.630 × (−153.3) = −96.6 mm

[p82] √(21763 + 47445 + 9332) = √78 540 = 280.2 mm

[p83] M_cr,1 = 1.348 × 3.790×10⁵ × (280.2 + 96.6) = 192.5 kN·m

[p84] 

[p85] Case 2 — Load at top flange (destabilising):

[p86] z_g = +153.3 mm (load above shear centre)

[p87] C₂z_g = +96.6 mm

[p88] M_cr,2 = 1.348 × 3.790×10⁵ × (280.2 − 96.6) = 93.8 kN·m

[p89] 

[p90] LTB Reduction Factor (Clause 6.3.2.3 + UK NA)

[p91] h/b = 306.6/165.7 = 1.85 ≤ 2 → Curve b: α_LT = 0.34; λ̄_LT,0 = 0.4; β = 0.75

[p92] 

[p93] Case 1:

[p94] λ̄_LT = √(W_pl,y × f_y / M_cr,1) = √(198.0×10⁶ / 192.5×10⁶) = 1.014

[p95] Φ_LT = 0.5[1 + 0.34(1.014−0.4) + 0.75×1.014²] = 0.990

[p96] χ_LT = 1/(0.990 + √(0.990²−0.75×1.028)) = 0.691

[p97] k_c = 0.86 (Table 6.6, central point load)

[p98] f = 1 − 0.5(1−0.86)[1 − 2(1.014−0.8)²] = 0.936

[p99] χ_LT,mod = 0.691/0.936 = 0.738

[p100] M_b,Rd,1 = 0.738 × 720×10³ × 275 / 1.0 = 146.1 kN·m

[p101] 

[p102] Case 2:

[p103] λ̄_LT = √(198.0×10⁶ / 93.8×10⁶) = 1.453

[p104] Φ_LT = 0.5[1 + 0.34(1.453−0.4) + 0.75×1.453²] = 1.471

[p105] χ_LT = 1/(1.471 + √(1.471²−0.75×2.112)) = 0.448

[p106] f = 1 − 0.07[1−2(1.453−0.8)²] = 0.990

[p107] χ_LT,mod = 0.448/0.990 = 0.453

[p108] M_b,Rd,2 = 0.453 × 720×10³ × 275 / 1.0 = 89.6 kN·m

[p109] 

[p110] 3. Conclusions

[p111] Case

[p112] M_b,Rd (kN·m)

[p113] M_Ed (kN·m)

[p114] Ratio

[p115] Verdict

[p116] 1 — Bottom flange (stabilising)

[p117] 146.1

[p118] 96.25

[p119] 0.66

[p120] ADEQUATE

[p121] 2 — Top flange (destabilising)

[p122] 89.6

[p123] 96.25

[p124] 1.07

[p125] INADEQUATE

[p126] 

[p127] The destabilising effect of top-flange loading reduces M_cr by ~51%, which is sufficient to change the verdict from adequate to inadequate. The governing failure mode is lateral-torsional buckling.

[p128] 