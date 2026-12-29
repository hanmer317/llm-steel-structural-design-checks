[p129] Task 2 — C013: Combined Bending & Compression

[p130] 203×203×46 UKC, S275 steel, L = 5000 mm

[p131] N_Ed = 590 kN, M_y,Ed = 30 kN·m, M_z,Ed = 1 kN·m

[p132] 

[p133] 1. Verification Route

[p134] 1) Section properties and material strength

[p135] 2) Cross-section classification under combined N + M

[p136] 3) Cross-section resistance (N, M_y, M_z, combined — Clause 6.2.9)

[p137] 4) Flexural buckling resistance (y-y and z-z axes — Clause 6.3.1)

[p138] 5) LTB resistance (Clause 6.3.2.3)

[p139] 6) Interaction formulae — Eq 6.61 and Eq 6.62 (Clause 6.3.3, Annex B)

[p140] 

[p141] 2. Numerical Calculations

[p142] Section Properties — 203×203×46 UKC (SCI P363)

[p143] Property

[p144] Value

[p145] Property

[p146] Value

[p147] h

[p148] 203.2 mm

[p149] b

[p150] 203.6 mm

[p151] t_w

[p152] 7.2 mm

[p153] t_f

[p154] 11.0 mm

[p155] r

[p156] 10.2 mm

[p157] d

[p158] 160.8 mm

[p159] A

[p160] 58.7 cm²

[p161] I_y

[p162] 4568 cm⁴

[p163] I_z

[p164] 1548 cm⁴

[p165] i_y

[p166] 8.82 cm

[p167] i_z

[p168] 5.13 cm

[p169] W_pl,y

[p170] 497 cm³

[p171] W_el,y

[p172] 449 cm³

[p173] W_pl,z

[p174] 231 cm³

[p175] W_el,z

[p176] 152 cm³

[p177] I_T

[p178] 22.2 cm⁴

[p179] I_w

[p180] 0.0550 dm⁶

[p181] 

[p182] 

[p183] 

[p184] S275: f_y = 275 MPa, ε = 0.924, γ_M0 = γ_M1 = 1.0

[p185] 

[p186] Cross-Section Classification

[p187] Flange:

[p188] c_f/t_f = 88.0/11.0 = 8.0 < 9ε = 8.32 → Class 1

[p189] Web (conservative — pure compression):

[p190] c_w/t_w = 160.8/7.2 = 22.3 < 33ε = 30.5 → Class 1

[p191] Cross-section is Class 1.

[p192] 

[p193] Cross-Section Resistance (Clause 6.2.9)

[p194] N_pl,Rd = 58.7×10² × 275 / 1.0 = 1614 kN

[p195] n = N_Ed/N_pl,Rd = 590/1614 = 0.366

[p196] M_pl,y,Rd = 497×10³ × 275 / 1.0 = 136.7 kN·m

[p197] M_pl,z,Rd = 231×10³ × 275 / 1.0 = 63.5 kN·m

[p198] 

[p199] a = min((A−2bt_f)/A, 0.5) = min(0.237, 0.5) = 0.237

[p200] M_N,y,Rd = 136.7 × (1−0.366)/(1−0.5×0.237) = 98.2 kN·m

[p201] M_N,z,Rd = 63.5 × [1−((0.366−0.237)/(1−0.237))²] = 61.7 kN·m

[p202] 

[p203] Biaxial interaction (Clause 6.2.9.1(6)):

[p204] α = 2, β = 5n = 1.83

[p205] (30/98.2)² + (1/61.7)^1.83 = 0.094 ≤ 1.0  ✓

[p206] 

[p207] Flexural Buckling (Clause 6.3.1)

[p208] λ₁ = π√(E/f_y) = 86.8

[p209] 

[p210] Major axis (y-y) — Curve b (α = 0.34):

[p211] λ̄_y = (5000/88.2)/86.8 = 0.653

[p212] Φ_y = 0.5[1+0.34(0.653−0.2)+0.653²] = 0.790

[p213] χ_y = 1/(0.790+√(0.624−0.426)) = 0.809

[p214] N_b,Rd,y = 0.809 × 5870 × 275 = 1306 kN

[p215] 

[p216] Minor axis (z-z) — Curve c (α = 0.49):

[p217] λ̄_z = (5000/51.3)/86.8 = 1.123

[p218] Φ_z = 0.5[1+0.49(1.123−0.2)+1.123²] = 1.357

[p219] χ_z = 1/(1.357+√(1.841−1.261)) = 0.472

[p220] N_b,Rd,z = 0.472 × 5870 × 275 = 762 kN

[p221] 

[p222] LTB Resistance (Clause 6.3.2.3)

[p223] Moment diagram: 0 → 30 kN·m (ψ = 0), C₁ = 1.77

[p224] M_cr = 1.77 × 1.283×10⁶ × 132.5 = 300.9 kN·m

[p225] λ̄_LT = √(136.7×10⁶/300.9×10⁶) = 0.674

[p226] h/b ≤ 2 → Curve b (α_LT = 0.34)

[p227] Φ_LT = 0.717; χ_LT = 0.882

[p228] k_c = 0.752; f = 0.880; χ_LT,mod = 1.002 → cap at 1.0

[p229] M_b,Rd = 1.0 × 497×10³ × 275 = 136.7 kN·m

[p230] 

[p231] Interaction Formulae (Clause 6.3.3, Annex B)

[p232] Equivalent uniform moment factors:

[p233] C_my = 0.6 + 0.4×0 = 0.60; C_mz = 0.60; C_mLT = 0.60

[p234] 

[p235] Interaction factors:

[p236] k_yy = 0.60 × [1+(0.653−0.2)×590/1306] = 0.723

[p237] k_zy = max(0.876, 0.889) = 0.889

[p238] k_zz = min(1.364, 1.250) = 1.250

[p239] k_yz = 0.6 × 1.250 = 0.750

[p240] 

[p241] Equation 6.61:

[p242] 590/1306 + 0.723×30/136.7 + 0.750×1/63.5 = 0.452+0.159+0.012 = 0.623 ≤ 1.0  ✓

[p243] 

[p244] Equation 6.62:

[p245] 590/762 + 0.889×30/136.7 + 1.250×1/63.5 = 0.774+0.195+0.020 = 0.989 ≤ 1.0  ✓

[p246] 

[p247] 3. Conclusions

[p248] Both interaction equations satisfied. Eq 6.62 governs at 0.989 (≈99%). The 203×203×46 UKC in S275 is ADEQUATE but with negligible margin. Governing mode: minor-axis flexural buckling combined with major-axis bending.

[p249] 