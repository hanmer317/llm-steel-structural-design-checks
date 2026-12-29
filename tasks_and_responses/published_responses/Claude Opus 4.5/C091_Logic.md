[p265] Task 47 — C091: Stainless Steel CHS Column

[p266] 

[p267] Verification Route

[p268] Verify a 159 × 4 CHS column in stainless steel grade 1.4401 (austenitic). N_Ed = 250 kN, inter-storey height 3.5 m, pinned both ends. Design Manual for Structural Stainless Steel 3rd Edition, with EN 1993-1-4. Checks: classification, cross-section compression, flexural buckling.

[p269] 

[p270] Design Data

[p271] Parameter

[p272] Value

[p273] Section

[p274] 159 × 4 CHS

[p275] Steel grade

[p276] 1.4401 (austenitic)

[p277] N_Ed

[p278] 250 kN

[p279] Column height

[p280] 3500 mm

[p281] End conditions

[p282] Pinned-pinned (L_cr = L)

[p283] 

[p284] Material Properties — Grade 1.4401

[p285] From Design Manual for Structural Stainless Steel, Table 2.2:

[p286] f_y (0.2% proof stress) = 220 N/mm²

[p287] f_u = 520 N/mm²

[p288] E = 200,000 N/mm²

[p289] G = 76,900 N/mm²

[p290] 

[p291] Section Properties — 159 × 4 CHS

[p292] d = 159 mm, t = 4 mm

[p293] A = π(d-t)t = π × 155 × 4 = 1948 mm²

[p294] I = π(d⁴-(d-2t)⁴)/64 = π(159⁴-151⁴)/64

[p295]   = π(639,128,961 - 519,885,601)/64

[p296]   = π × 119,243,360/64 = 5,850,840 mm⁴ ≈ 585 × 10⁴ mm⁴

[p297] i = √(I/A) = √(5,850,840/1948) = √3004 = 54.8 mm

[p298] W_el = I/(d/2) = 5,850,840/79.5 = 73,594 mm³ ≈ 73.6 × 10³ mm³

[p299] 

[p300] Step 1: Cross-Section Classification

[p301] EN 1993-1-4, Table 5.2 (CHS in compression):

[p302] ε = √(235/f_y) × √(E/210000)

[p303]   = √(235/220) × √(200000/210000)

[p304]   = 1.033 × 0.976 = 1.009

[p305] 

[p306] d/t = 159/4 = 39.8

[p307] 

[p308] Class 1: 50ε² = 50 × 1.018 = 50.9; 39.8 < 50.9 → Class 1  ✓

[p309] 

[p310] Step 2: Cross-Section Compression Resistance

[p311] N_c,Rd = A × f_y/γ_M0 = 1948 × 220/10³ = 428.6 kN

[p312] Unity = 250/428.6 = 0.583  ✓

[p313] 

[p314] Step 3: Flexural Buckling (Stainless Steel)

[p315] Design Manual for Structural Stainless Steel, 3rd Ed., Section 5.4:

[p316] N_cr = π²EI/L_cr² = π² × 200000 × 585×10⁴ / 3500²

[p317]      = 9.87 × 1.170×10¹² / 1.225×10⁷ = 942.5 kN

[p318] 

[p319] λ̄ = √(A×f_y/N_cr) = √(428.6/942.5) = √0.4547 = 0.674

[p320] 

[p321] For stainless steel CHS (austenitic, cold formed):

[p322] Buckling curve: α = 0.49 (Design Manual Table 5.1,

[p323]                austenitic hollow sections)

[p324] λ̄₀ = 0.2 (no plateau shift for stainless)

[p325] 

[p326] Φ = 0.5[1 + α(λ̄ - λ̄₀) + λ̄²]

[p327]   = 0.5[1 + 0.49(0.674-0.2) + 0.674²]

[p328]   = 0.5[1 + 0.232 + 0.454] = 0.843

[p329] 

[p330] χ = 1/(Φ + √(Φ² - λ̄²))

[p331]   = 1/(0.843 + √(0.711-0.454))

[p332]   = 1/(0.843 + √0.257) = 1/(0.843+0.507) = 0.741

[p333] 

[p334] N_b,Rd = χ × A × f_y/γ_M1

[p335]       = 0.741 × 1948 × 220/(1.1 × 10³)

[p336]       = 0.741 × 428.6/1.1 = 288.8 kN

[p337] 

[p338] Unity = 250/288.8 = 0.866  ✓

[p339] 

[p340] Summary

[p341] Check

[p342] Resistance (kN)

[p343] N_Ed (kN)

[p344] Unity

[p345] Classification

[p346] Class 1

[p347] -

[p348] OK

[p349] Section compression

[p350] 428.6

[p351] 250

[p352] 0.583

[p353] Flexural buckling

[p354] 288.8

[p355] 250

[p356] 0.866

[p357] 

[p358] Conclusion

[p359] The 159 × 4 CHS in stainless steel grade 1.4401 is ADEQUATE.

[p360] Flexural buckling governs at 0.866 utilisation. The slenderness ratio lambda = 0.674 with chi = 0.741. The higher imperfection factor (alpha = 0.49) for austenitic stainless steel CHS, combined with gamma_M1 = 1.1, reduces the buckling capacity relative to carbon steel. The section is Class 1 (d/t = 39.8 < 50.9).

[p361] 