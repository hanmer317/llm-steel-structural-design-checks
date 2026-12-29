[p45] C107 — Staircase Support Beam — Cold-Formed 200×75×5 Channel, SS 1.4401

[p46] 1. Actions and Structural Analysis

[p47] 1a. Design loads

[p48] Span A-B = 4200.0 mm

[p49] Segment A-C = 1500.0 mm (restrained by stair)

[p50] Segment C-B = 2700.0 mm (unrestrained)

[p51] Stair width = 2.2 m

[p52] Permanent stair load: g_k = 1.0 kN/m²

[p53] Variable stair load:  q_k = 4.0 kN/m²

[p54] Self-weight = 0.13 kN/m (ULS), 0.128 kN/m (SLS)

[p55] 1b. ULS combination (BS EN 1990 Eq 6.10a/b, UK NA)

[p56] Stair variable action — conservatively treat as Category C

[p57] (areas of congregation / public stairs), ψ_0 = 0.7

[p58] Eq 6.10a: 1.35×1.0 + 1.05×4.0 = 5.550 kN/m²

[p59] Eq 6.10b: 1.25×1.0 + 1.5×4.0  = 7.249 kN/m²

[p60] Governing: 7.249 kN/m² (Eq 6.10b)

[p61] Stair line load on A-C: w_stair = 7.249 × 2.2 = 15.947 kN/m

[p62] Self-weight (factored, 6.10b): w_sw = 0.925×1.35×0.13 = 0.1623 kN/m (full span)

[p63] Total on A-C: w₁ = 15.947 + 0.1623 = 16.1096 kN/m

[p64] Total on C-B: w₂ = 0.1623 kN/m (self-weight only)

[p65] 1c. Reactions and moment/shear diagrams

[p66] Simply supported beam A-B, span L = 4.2 m

[p67] Partial UDL w₁ on [0, 1.5m] + UDL w₂ on [0, 4.2m]

[p68] Decompose: w_full = 0.1623 kN/m (full span) + w_part = 15.947 kN/m (A-C)

[p69] Full-span UDL: R_A = R_B = 0.1623×4.2/2 = 0.3409 kN

[p70] Partial UDL:   R_A = 15.947×1.5-4.2716 = 19.6493 kN

[p71] R_B = 15.947×1.5×(1.5/2)/4.2 = 4.2716 kN

[p72] Total: R_A = 19.9902 kN, R_B = 4.6125 kN

[p73] Check: R_A + R_B = 24.6027 kN = w₁×a + w₂×L = 24.6027 kN ✓

[p74] Moment at C (x = 1.5 m):

[p75] M_C = R_A × 1.5 - w₁ × 1.5²/2

[p76] = 19.9902 × 1.5 - 16.1096 × 2.25/2

[p77] = 29.9853 - 18.1233 = 11.8620 kNm

[p78] Maximum moment at x = R_A/w₁ = 19.9902/16.1096 = 1.2409 m

[p79] This is within A-C segment ✓

[p80] M_max = 19.9902×1.2409 - 16.1096×1.2409²/2 = 12.4028 kNm

[p81] Shear: V_A = +19.9902 kN

[p82] V_C = -4.1742 kN

[p83] V_B = -4.6125 kN

[p84] Governing: M_Ed = 12.40 kNm, V_Ed = 19.99 kN

[p85] 2. Properties and Classification

[p86] 2a. Material — Stainless steel 1.4401 (austenitic)

[p87] Design Manual for Structural Stainless Steel, 3rd Edition (DM3)

[p88] f_y = 220.0 MPa, f_u = 520.0 MPa, E_0 = 200000.0 MPa

[p89] G = 77000.0 MPa, n (Ramberg-Osgood) = 7.0

[p90] γ_M0 = 1.1, γ_M1 = 1.1 (DM3)

[p91] 2b. Section properties — cold-formed 200×75×5 channel

[p92] Overall: h = 200.0, b = 75.0, t = 5.0 mm

[p93] Mid-line: web height d = 195.0 mm, flange projection c_f = 72.5 mm

[p94] A (thin-walled) = 5.0×(195.0+2×72.5) = 1700 mm²

[p95] Centroid from web: z̄ = c_f²/(d+2c_f) = 72.5²/340 = 15.46 mm

[p96] I_y = t d³/12 + 2 c_f t (d/2)² = 3089531 + 6893542 = 9983073 mm⁴

[p97] = 9.983 × 10⁶ mm⁴

[p98] W_el,y = I_y/(h/2) = 9983073/100 = 99831 mm³ = 99.8 × 10³ mm³

[p99] I_z (about centroid) = 865995 mm⁴ = 866.0 × 10³ mm⁴

[p100] i_z = √(I_z/A) = 22.6 mm

[p101] I_t = t³(d+2c_f)/3 = 5.0³×340/3 = 14167 mm⁴

[p102] Shear centre from web mid-line: e = 3c_f²/(d+6c_f) = 3×72.5²/(195.0+6×72.5)

[p103] = 15768.8/630.0 = 25.03 mm

[p104] I_w = d²c_f²t/12 × (3d+2c_f)/(6c_f+d)

[p105] = 195.0²×72.5²×5.0/12 × (730)/(630)

[p106] = 96497554 mm⁶ = 0.096 × 10⁹ mm⁶

[p107] 2c. Classification (EN 1993-1-1 Table 5.2, with stainless ε)

[p108] ε = √(235/f_y × E/210000) = √(235/220.0 × 200000.0/210000) = 1.0086

[p109] Web (internal, bending): c/t = (200.0-2×5.0)/5.0 = 38.0

[p110] Class 1: 72ε = 72.6 → 38.0 < 72.6 → Web Class 1

[p111] Flange outstand: c/t = (75.0-5.0)/5.0 = 14.0

[p112] Class 1: 9ε = 9.08

[p113] Class 2: 10ε = 10.09

[p114] Class 3: 14ε = 14.12

[p115] c/t = 14.0: Class 3

[p116] Overall classification: Class 3

[p117] W_y = W_el,y = 99831 mm³ (Class 3)

[p118] 2d. Shear lag and flange curling

[p119] For a channel beam of this span and flange width:

[p120] b/L = 75.0/4200.0 = 0.01786 — very small, shear lag negligible

[p121] Flange curling: for cold-formed channels, EN 1993-1-3 Cl 5.4

[p122] Flange width 75.0 mm with t = 5.0 mm — curling deformation negligible for this geometry

[p123] 3. Cross-Section Resistance

[p124] 3a. Shear resistance (Cl 6.2.6)

[p125] A_v ≈ h × t = 200.0×5.0 = 1000 mm² (web contribution)

[p126] V_pl,Rd = A_v × (f_y/√3) / γ_M0 = 1000 × (220.0/√3) / 1.1 / 1000

[p127] = 115.47 kN

[p128] V_Ed = 19.99 kN

[p129] V_Ed/V_pl,Rd = 17.3%

[p130] Shear resistance                        17.3%  ADEQUATE

[p131] 3b. Bending resistance (Cl 6.2.5)

[p132] M_c,Rd = W_y × f_y / γ_M0 = 99831 × 220.0 / 1.1 / 10⁶ = 19.97 kNm

[p133] M_Ed = 12.40 kNm

[p134] M_Ed/M_c,Rd = 62.1%

[p135] Cross-section bending                   62.1%  ADEQUATE

[p136] 4. Unrestrained Segment — LTB

[p137] 4a. Segment C-B

[p138] Unrestrained length: L = 2700.0 mm

[p139] End conditions: C simply supported, B approaching full fixity

[p140] Preset: k_z = k_w = 1.0 (conservative)

[p141] No direct loading on C-B; moment from M_C = 11.86 kNm to M_B ≈ 0

[p142] 4b. Moment distribution factor

[p143] ψ = M_B/M_C ≈ 0/11.86 ≈ 0.0

[p144] C_1 = 1.75 - 1.05ψ + 0.3ψ² = 1.750

[p145] 4c. Elastic critical moment

[p146] M_cr = C_1 × (π²EI_z)/(k_zL)² × √[I_w/I_z + (k_zL)²GI_t/(π²EI_z)]

[p147] (No transverse load in C-B, so C_2 z_g term = 0)

[p148] π²EI_z / (k_zL)² = π²×200000.0×865995 / (1.0×2700.0)² = 234486.4 N

[p149] I_w/I_z = 111.4

[p150] (k_zL)²GI_t/(π²EI_z) = 4652.011

[p151] √(111.4 + 4652.011) = 69.018

[p152] M_cr = 1.750 × 234486.4 × 69.018 / 10⁶ = 28.32 kNm

[p153] 4d. LTB slenderness and resistance

[p154] DM3: use cold-formed hollow/channel buckling parameters

[p155] For cold-formed open section (channel): α = 0.76, λ̄_LT,0 = 0.40 (DM3 Table 6.1)

[p156] W_y f_y = 99831 × 220.0 / 10⁶ = 21.96 kNm

[p157] λ̄_LT = √(W_y f_y / M_cr) = √(21.96/28.32) = 0.8806

[p158] Φ_LT = 0.5[1 + 0.76(0.8806-0.4) + 0.75×0.8806²]

[p159] = 0.5[1 + 0.3653 + 0.5816]

[p160] = 0.9734

[p161] χ_LT = 1/[0.9734 + √(0.9476 - 0.5816)]

[p162] = 0.6336

[p163] M_b,Rd = χ_LT × W_y × f_y / γ_M1 = 0.6336 × 99831 × 220.0 / 1.1 / 10⁶

[p164] = 12.65 kNm

[p165] M_Ed (at C) = 11.86 kNm

[p166] M_Ed/M_b,Rd = 93.8%

[p167] LTB resistance (segment C-B)            93.8%  ADEQUATE

[p168] 5. Deflection with Secant Modulus

[p169] 5a. SLS actions

[p170] Characteristic combination: G_k + Q_k (no ψ factor for leading variable)

[p171] Stair SLS: (1.0+4.0) × 2.2 = 11.00 kN/m (on A-C)

[p172] Self-weight (precise): 0.128 kN/m (full span)

[p173] w₁,SLS (A-C) = 11.128 kN/m

[p174] w₂,SLS (C-B) = 0.128 kN/m

[p175] R_A,SLS = 13.8224 kN, R_B,SLS = 3.2152 kN

[p176] Maximum SLS moment at x = 1.2421 m: M_SLS = 8.5846 kNm

[p177] 5b. Flange stresses at maximum moment

[p178] σ = M_SLS / W_el,y = 8.5846×10⁶ / 99831 = 85.99 MPa

[p179] Problem states: conservatively use equal tensile and compressive flange stress

[p180] σ_comp = σ_tens = 85.99 MPa

[p181] 5c. Secant modulus (DM3, Ramberg-Osgood model)

[p182] ε = σ/E_0 + 0.002 × (σ/f_y)^n

[p183] E_s = σ / ε = E_0 / [1 + 0.002 × E_0/σ × (σ/f_y)^n]

[p184] ε_elastic = σ/E_0 = 85.99/200000.0 = 4.299558e-04

[p185] ε_plastic = 0.002 × (85.99/220.0)^7.0 = 0.002 × 0.3909^7.0

[p186] = 0.002 × 1.393855e-03 = 2.787710e-06

[p187] ε_total = 4.327435e-04

[p188] E_s = 85.99 / 4.327435e-04 = 198712 MPa

[p189] E_0/E_s = 1.0065

[p190] 5d. Deflection calculation

[p191] Elastic deflection components with E_0, then multiply by E_0/E_s

[p192] Self-weight (full span, uniform):

[p193] δ_sw = 5×0.128×4200.0⁴/(384×200000.0×9983073)

[p194] = 0.260 mm

[p195] Combined deflection at midspan (elastic, E_0):

[p196] δ_elastic = 6.512 mm (numerical integration)

[p197] Secant-modulus deflection:

[p198] δ_secant = δ_elastic × E_0/E_s = 6.512 × 1.0065 = 6.554 mm

[p199] Note: component maxima occur at different positions (self-weight max at midspan,

[p200] stair load max closer to A-C). The above uses the combined deflection at midspan

[p201] as an approximate upper-bound sum of components.

[p202] Limit: span/250 = 4200.0/250 = 16.8 mm

[p203] δ/δ_limit = 6.554/16.8 = 39.0%

[p204] SLS deflection                          39.0%  ADEQUATE

[p205] 6. Summary

[p206] Summary Table

[p207] Cross-section shear              V_Ed/V_pl,Rd     = 17.3%  ADEQUATE

[p208] Cross-section bending            M_Ed/M_c,Rd      = 62.1%  ADEQUATE

[p209] LTB (segment C-B)               M_Ed/M_b,Rd      = 93.8%  ADEQUATE

[p210] SLS deflection (secant modulus)  δ/δ_limit        = 39.0%  ADEQUATE

[p211] Governing check at 93.8%

[p212] Cold-formed 200×75×5 channel in 1.4401 stainless steel: ADEQUATE

[p213] References

[p214] Design Manual for Structural Stainless Steel, 3rd Edition (DM3)

[p215] DM3 Table 3.1, 3.2 — Material properties for 1.4401

[p216] DM3 Table 6.1 — Buckling curve parameters for stainless steel

[p217] DM3 Section 5.4 — Secant modulus deflection method

[p218] EN 1993-1-1:2005 — Table 5.2 (classification), Cl 6.2.5, 6.2.6, 6.3.2

[p219] EN 1993-1-3:2006 — Cold-formed steel provisions

[p220] BS EN 1990:2002 + UK NA — Eq 6.10a/b, SLS combinations

[p221] 