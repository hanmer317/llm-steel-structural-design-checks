[p160] Task 37 — C047: SHS Column in Compression

[p161] 

[p162] Verification Route

[p163] Verify a pin-ended 200 × 200 × 6.3 SHS column (S355, hot finished) for N_Ed = 920 kN over 6 m length. BS EN 1993-1-1:2005. Checks: cross-section classification, cross-section resistance, and flexural buckling resistance (Clause 6.3.1).

[p164] 

[p165] Design Data

[p166] Parameter

[p167] Value

[p168] Section

[p169] 200 × 200 × 6.3 SHS (hot finished)

[p170] Steel grade

[p171] S355

[p172] Length

[p173] 6000 mm

[p174] End conditions

[p175] Pin-ended (L_cr = L)

[p176] N_Ed

[p177] 920 kN

[p178] 

[p179] Section Properties — 200 × 200 × 6.3 SHS

[p180] A = 4740 mm² (from tables)

[p181] I = 3370 × 10⁴ mm⁴

[p182] i = 78.6 mm (radius of gyration, same both axes)

[p183] W_el = 337 × 10³ mm³

[p184] t = 6.3 mm

[p185] b = h = 200 mm

[p186] c = b - 3t = 200 - 3×6.3 = 181.1 mm (for hot finished,

[p187]     c = b - 2t - 2r_o; with r_o ≈ t: c ≈ 200 - 4×6.3 = 174.8 mm)

[p188] 

[p189] f_y = 355 N/mm² (t ≤ 16 mm)

[p190] 

[p191] Step 1: Cross-Section Classification (Table 5.2)

[p192] ε = √(235/355) = 0.814

[p193] 

[p194] For SHS in compression (internal part):

[p195] c/t = 174.8/6.3 = 27.7

[p196] 

[p197] Class 1: c/t ≤ 33ε = 33 × 0.814 = 26.9

[p198] 27.7 > 26.9 → Not Class 1

[p199] 

[p200] Class 2: c/t ≤ 38ε = 38 × 0.814 = 30.9

[p201] 27.7 < 30.9 → Class 2  ✓

[p202] 

[p203] Full cross-section is effective in compression.

[p204] 

[p205] Step 2: Cross-Section Compression Resistance

[p206] N_c,Rd = A × f_y / γ_M0 = 4740 × 355/10³ = 1682.7 kN

[p207] Unity = 920/1682.7 = 0.547  ✓

[p208] 

[p209] Step 3: Flexural Buckling (Clause 6.3.1)

[p210] Non-dimensional slenderness:

[p211] L_cr = 6000 mm (pin-ended)

[p212] 

[p213] N_cr = π²EI/L_cr² = π² × 210000 × 3370 × 10⁴/(6000²)

[p214]      = π² × 7.077 × 10¹¹/3.6 × 10⁷ = 19,381 kN

[p215] 

[p216] λ̄ = √(A × f_y/N_cr) = √(1682.7/19381) = √0.0868 = 0.295

[p217] 

[p218] Alternatively: λ̄ = L_cr/(i × λ₁)

[p219] λ₁ = 93.9ε = 93.9 × 0.814 = 76.4

[p220] λ̄ = 6000/(78.6 × 76.4) = 6000/6005 = 0.999

[p221] 

[p222] Wait — recalculate: let me use the proper formula.

[p223] λ = L_cr/i = 6000/78.6 = 76.3

[p224] λ̄ = λ/λ₁ = 76.3/76.4 = 0.999

[p225] 

[p226] Buckling curve and reduction factor:

[p227] Hot finished SHS: buckling curve 'a' (Table 6.2)

[p228] α = 0.21 (Table 6.1)

[p229] 

[p230] Φ = 0.5[1 + α(λ̄ - 0.2) + λ̄²]

[p231]   = 0.5[1 + 0.21(0.999 - 0.2) + 0.999²]

[p232]   = 0.5[1 + 0.168 + 0.998] = 0.5 × 2.166 = 1.083

[p233] 

[p234] χ = 1/(Φ + √(Φ² - λ̄²))

[p235]   = 1/(1.083 + √(1.083² - 0.999²))

[p236]   = 1/(1.083 + √(1.173 - 0.998))

[p237]   = 1/(1.083 + √0.175)

[p238]   = 1/(1.083 + 0.418) = 1/1.501 = 0.666

[p239] 

[p240] Buckling resistance:

[p241] N_b,Rd = χ × A × f_y / γ_M1

[p242]       = 0.666 × 4740 × 355/(1.0 × 10³) = 1120.7 kN

[p243] 

[p244] Unity = 920/1120.7 = 0.821  ✓

[p245] 

[p246] Summary

[p247] Check

[p248] Resistance (kN)

[p249] N_Ed (kN)

[p250] Unity

[p251] Cross-section (Class 2)

[p252] 1682.7

[p253] 920

[p254] 0.547

[p255] Flexural buckling

[p256] 1120.7

[p257] 920

[p258] 0.821

[p259] 

[p260] Conclusion

[p261] The 200 × 200 × 6.3 SHS column is ADEQUATE for N_Ed = 920 kN.

[p262] Flexural buckling governs at 0.821 utilisation (curve 'a', chi = 0.666). The non-dimensional slenderness of 0.999 is approaching 1.0, indicating moderate susceptibility to buckling over the 6 m pin-ended length. The section is Class 2 and fully effective. By symmetry, both axes give identical results for the SHS.

[p263] 