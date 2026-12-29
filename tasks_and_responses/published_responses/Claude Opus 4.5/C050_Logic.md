[p311] Task 14 — C050: SHS Beam-Column (Biaxial Bending)

[p312] 

[p313] Verification Route

[p314] Hot-finished SHS under combined compression and biaxial bending, verified to BS EN 1993-1-1. Checks: (1) cross-section classification (Table 5.2); (2) cross-section resistance under N + My + Mz (Clause 6.2.9); (3) flexural buckling (Clause 6.3.1); (4) member buckling interaction with biaxial bending (Clause 6.3.3, Annex B per UK NA). No LTB for closed sections (χ_LT = 1.0).

[p315] 

[p316] Design Data

[p317] Parameter

[p318] Value

[p319] Section

[p320] 150 × 150 × 6.3 SHS, S355 (hot-finished)

[p321] Length

[p322] 3500 mm

[p323] L_cr,y = L_cr,z

[p324] 3500 mm

[p325] N_Ed

[p326] 600 kN (compression)

[p327] M_y,Ed

[p328] 20 kNm (linear: 0 to M_y,Ed)

[p329] M_z,Ed

[p330] 5 kNm (linear: 0 to M_z,Ed)

[p331] 

[p332] Section Properties — 150 × 150 × 6.3 SHS

[p333] Property

[p334] Value

[p335] h = b

[p336] 150 mm

[p337] t

[p338] 6.3 mm

[p339] A

[p340] 35.8 cm² = 3580 mm²

[p341] I_y = I_z

[p342] 1140 cm⁴

[p343] W_el,y = W_el,z

[p344] 152 cm³

[p345] W_pl,y = W_pl,z

[p346] 178 cm³

[p347] i_y = i_z

[p348] 5.64 cm = 56.4 mm

[p349] S355 (t ≤ 16 mm): f_y = 355 N/mm², f_u = 470 N/mm².

[p350] 

[p351] Check 1: Cross-Section Classification

[p352] BS EN 1993-1-1, Table 5.2 — internal compression element:

[p353] c = h - 3t = 150 - 3 × 6.3 = 131.1 mm  (conservative)

[p354] c/t = 131.1 / 6.3 = 20.8

[p355] 

[p356] ε = √(235/355) = 0.814

[p357] Class 1 limit: 33ε = 33 × 0.814 = 26.9

[p358] 

[p359] c/t = 20.8 < 26.9  → Class 1  ✓

[p360] 

[p361] Check 2: Cross-Section Resistance

[p362] N_pl,Rd = A × f_y / γ_M0 = 3580 × 355 / 10³ = 1270.9 kN

[p363] M_pl,y,Rd = M_pl,z,Rd = 178 × 10³ × 355 / 10⁶ = 63.19 kNm

[p364] 

[p365] Reduced moment capacity (Clause 6.2.9.1(5) for RHS):

[p366] n = N_Ed / N_pl,Rd = 600 / 1270.9 = 0.472

[p367] 

[p368] a_w = (A - 2bt) / A = (3580 - 2×150×6.3) / 3580

[p369]    = (3580 - 1890) / 3580 = 0.472

[p370] 

[p371] M_N,y,Rd = M_pl,Rd × (1 - n)/(1 - 0.5a_w)

[p372]         = 63.19 × (1 - 0.472)/(1 - 0.236)

[p373]         = 63.19 × 0.528/0.764 = 43.68 kNm

[p374] 

[p375] Biaxial interaction (Clause 6.2.9.1(6)):

[p376] α = β = 1.66/(1 - 1.13n²)

[p377]      = 1.66/(1 - 1.13 × 0.472²)

[p378]      = 1.66/(1 - 0.252) = 1.66/0.748 = 2.22

[p379] 

[p380] [M_y,Ed/M_N,y,Rd]^α + [M_z,Ed/M_N,z,Rd]^β ≤ 1.0

[p381] [20/43.68]^2.22 + [5/43.68]^2.22

[p382] = (0.458)^2.22 + (0.114)^2.22

[p383] = 0.176 + 0.008 = 0.184  ≤ 1.0  ✓

[p384] 

[p385] Check 3: Flexural Buckling

[p386] BS EN 1993-1-1, Clause 6.3.1. Hot-finished SHS: buckling curve a (Table 6.2), α = 0.21.

[p387] λ_1 = π√(E/f_y) = π√(210000/355) = 76.4

[p388] 

[p389] λ̄ = (L_cr/i) / λ_1 = (3500/56.4) / 76.4

[p390]   = 62.06 / 76.4 = 0.812

[p391] 

[p392] Φ = 0.5[1 + α(λ̄ - 0.2) + λ̄²]

[p393]   = 0.5[1 + 0.21(0.812 - 0.2) + 0.812²]

[p394]   = 0.5[1 + 0.128 + 0.660] = 0.894

[p395] 

[p396] χ = 1/(Φ + √(Φ² - λ̄²))

[p397]   = 1/(0.894 + √(0.799 - 0.660))

[p398]   = 1/(0.894 + 0.373) = 1/1.267 = 0.789

[p399] 

[p400] N_b,Rd = χ × A × f_y / γ_M1 = 0.789 × 1270.9 = 1002.7 kN

[p401] Unity = 600 / 1002.7 = 0.598  ✓

[p402] 

[p403] Check 4: Member Buckling Interaction (Annex B)

[p404] BS EN 1993-1-1, Clause 6.3.3 with UK NA (Annex B). No LTB for SHS → χ_LT = 1.0.

[p405] 

[p406] Equivalent moment factors (Table B.3):

[p407] Moments vary linearly from 0 to maximum → ψ = 0:

[p408] C_my = C_mz = 0.6 + 0.4ψ = 0.6 + 0 = 0.6  (≥ 0.4 ✓)

[p409] 

[p410] Interaction factors (Table B.1, Class 1):

[p411] N_Ed/(χ_y × N_Rk/γ_M1) = 600/(0.789 × 1270.9) = 0.598

[p412] 

[p413] k_yy = C_my[1 + (λ̄_y - 0.2) × N_Ed/(χ_y N_Rk/γ_M1)]

[p414]     = 0.6[1 + (0.812 - 0.2) × 0.598]

[p415]     = 0.6[1 + 0.366] = 0.6 × 1.366 = 0.820

[p416] 

[p417] Upper limit: C_my[1 + 0.8 × 0.598] = 0.6 × 1.479 = 0.887

[p418] k_yy = min(0.820, 0.887) = 0.820

[p419] 

[p420] k_zz = 0.820  (by symmetry for SHS)

[p421] k_yz = 0.6 × k_zz = 0.6 × 0.820 = 0.492

[p422] k_zy = 0.6 × k_yy = 0.6 × 0.820 = 0.492

[p423] 

[p424] Equation 6.61 (y-y buckling):

[p425] N/(χ_y N_Rk/γ_M1) + k_yy·M_y/M_y,Rk + k_yz·M_z/M_z,Rk

[p426] = 0.598 + 0.820 × 20/63.19 + 0.492 × 5/63.19

[p427] = 0.598 + 0.260 + 0.039

[p428] = 0.897  ≤ 1.0  ✓

[p429] 

[p430] Equation 6.62 (z-z buckling):

[p431] N/(χ_z N_Rk/γ_M1) + k_zy·M_y/M_y,Rk + k_zz·M_z/M_z,Rk

[p432] = 0.598 + 0.492 × 20/63.19 + 0.820 × 5/63.19

[p433] = 0.598 + 0.156 + 0.065

[p434] = 0.819  ≤ 1.0  ✓

[p435] 

[p436] Summary

[p437] Check

[p438] Value

[p439] Limit

[p440] Unity

[p441] Classification

[p442] c/t = 20.8

[p443] 33ε = 26.9

[p444] Class 1

[p445] Biaxial x-section

[p446] 0.184

[p447] 1.0

[p448] 0.184

[p449] Flexural buckling

[p450] 1002.7 kN

[p451] 600 kN

[p452] 0.598

[p453] Eq 6.61 (y-y)

[p454] 0.897

[p455] 1.0

[p456] 0.897

[p457] Eq 6.62 (z-z)

[p458] 0.819

[p459] 1.0

[p460] 0.819

[p461] 

[p462] Conclusion

[p463] The 150 × 150 × 6.3 SHS is ADEQUATE for combined compression and biaxial bending.

[p464] Governing check: Annex B interaction Eq 6.61 at 0.897 utilisation. The section is Class 1. No LTB applies to the closed section.

[p465] 