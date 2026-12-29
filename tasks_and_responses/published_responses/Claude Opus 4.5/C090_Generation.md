[p422] C090 — Beam-Column Interaction — HEB 320, S355

[p423] 1. Properties and Classification

[p424] 1a. Section properties — HEB 320

[p425] h = 320.0 mm, b = 300.0 mm, tw = 11.5 mm, tf = 20.5 mm, r = 27.0 mm

[p426] d = h - 2tf - 2r = 320.0 - 2×20.5 - 2×27.0 = 225 mm

[p427] A = 16130 mm²

[p428] I_y = 308.2 × 10⁶ mm⁴, I_z = 94.0 × 10⁶ mm⁴

[p429] i_y = 138.2 mm, i_z = 76.3 mm

[p430] W_el,y = 1926 × 10³ mm³, W_pl,y = 2149 × 10³ mm³

[p431] W_el,z = 626.9 × 10³ mm³, W_pl,z = 958.8 × 10³ mm³

[p432] 1b. Material

[p433] f_y = 355.0 MPa (preset, EN recommended basis)

[p434] E = 210000 MPa, G = 81000 MPa (preset)

[p435] γ_M0 = 1.0, γ_M1 = 1.0 (EN recommended values)

[p436] 1c. Design actions

[p437] N_Ed = 1704.0 kN (compression)

[p438] M_y,Ed = 24.8 kNm (major axis, base)

[p439] M_y,Ed (upper end) = 10.6 kNm (opposite sense)

[p440] Shear: sufficiently small to neglect

[p441] Simplified to straight-line moment diagram

[p442] L = 4335 mm, L_cr = L = 4335 mm (preset, both axes)

[p443] 1d. Classification (EN 1993-1-1 Table 5.2)

[p444] ε = √(235/355.0) = 0.8136

[p445] σ_N = N_Ed/A = 1704000/16130 = 105.6 MPa

[p446] σ_M = M_y,Ed/W_el,y = 24800000/1926000 = 12.9 MPa

[p447] σ_max = 118.5 MPa, σ_min = 92.8 MPa

[p448] Entire cross-section in compression → classify as pure compression

[p449] Flange outstand: c/t = (300.0-11.5-2×27.0)/(2×20.5) = 117.2/20.5 = 5.72

[p450] Class 1 limit: 9ε = 7.32

[p451] 5.72 ≤ 7.32 → Flanges Class 1

[p452] Web (pure compression): c/t = 225/11.5 = 19.57

[p453] Class 1 limit: 33ε = 26.85

[p454] 19.57 ≤ 26.85 → Web Class 1

[p455] Overall classification: Class 1

[p456] 2. Cross-Section Resistance

[p457] 2a. Axial resistance

[p458] N_pl,Rd = A × f_y / γ_M0 = 16130.0×355.0/1.0/1000 = 5726.1 kN

[p459] 2b. Major-axis bending resistance

[p460] M_c,y,Rd = W_pl,y × f_y / γ_M0 = 2149000×355.0/1.0/10⁶ = 762.9 kNm

[p461] 2c. Cross-section verification — effect of compression on bending

[p462] EN 1993-1-1 Cl 6.2.9.1: for Class 1 I-sections

[p463] n = N_Ed/N_pl,Rd = 1704.0/5726.1 = 0.2976

[p464] a = (A - 2bt_f)/A = (16130.0 - 2×300.0×20.5)/16130.0 = 0.2374

[p465] a = min(0.2374, 0.5) = 0.2374

[p466] n > a → M_N,y,Rd = M_pl,y,Rd × (1-n)/(1-0.5a)

[p467] = 762.9 × (1-0.2976)/(1-0.5×0.2374)

[p468] = 608.1 kNm

[p469] M_y,Ed / M_N,y,Rd = 24.8 / 608.1 = 0.0408 = 4.1%

[p470] Cross-section resistance               4.1%  ADEQUATE

[p471] 3. Member Buckling

[p472] 3a. Characteristic resistances

[p473] N_Rk = A × f_y = 16130.0×355.0/1000 = 5726.1 kN

[p474] M_y,Rk = W_pl,y × f_y = 2149000×355.0/10⁶ = 762.9 kNm

[p475] 3b. Flexural buckling — strong axis (y-y)

[p476] λ₁ = π√(E/f_y) = π√(210000.0/355.0) = 76.4

[p477] λ̄_y = L_cr/(i_y × λ₁) = 4335/(138.2×76.4) = 0.4105

[p478] h/b = 320.0/300.0 = 1.067 ≤ 1.2, tf = 20.5 ≤ 100 mm

[p479] EN 1993-1-1 Table 6.2: y-y → curve b (α = 0.34)

[p480] Φ_y = 0.5[1 + 0.34(0.4105-0.2) + 0.4105²] = 0.6201

[p481] χ_y = 1/[0.6201 + √(0.3845 - 0.1685)] = 0.9219

[p482] 3c. Flexural buckling — weak axis (z-z)

[p483] λ̄_z = L_cr/(i_z × λ₁) = 4335/(76.3×76.4) = 0.7436

[p484] EN 1993-1-1 Table 6.2: z-z → curve c (α = 0.49)

[p485] Φ_z = 0.5[1 + 0.49(0.7436-0.2) + 0.7436²] = 0.9096

[p486] χ_z = 1/[0.9096 + √(0.8274 - 0.5529)] = 0.6976

[p487] 3d. Lateral-torsional buckling

[p488] Supplied: M_cr = 5045.1 kNm (LTBeam analysis)

[p489] λ̄_LT = √(W_pl,y × f_y / M_cr)

[p490] = √(2149000×355.0 / 5045100000)

[p491] = 0.3889

[p492] Modified method (EN 1993-1-1 Cl 6.3.2.3):

[p493] h/b = 1.067 ≤ 2.0 → LTB curve a (α_LT = 0.21)

[p494] λ̄_LT,0 = 0.4, β = 0.75 (EN recommended values)

[p495] Φ_LT = 0.5[1 + 0.21(0.3889-0.4) + 0.75×0.3889²]

[p496] = 0.5555

[p497] χ_LT = 1/[0.5555 + √(0.3086 - 0.75×0.1512)]

[p498] = 1.0000

[p499] Moment ratio: ψ = M_top/M_base = -10.6/24.8 = -0.4274

[p500] kc from EN 1993-1-1 Table 6.6:

[p501] C1 = 1.88 - 1.40×(-0.4274) + 0.52×(-0.4274)²

[p502] = 2.5734

[p503] kc = 1/√C1 = 1/√2.5734 = 0.6234

[p504] f = 1 - 0.5(1-0.6234)[1 - 2(0.3889-0.8)²]

[p505] = 1 - 0.5×0.3766×[1 - 2×0.1690]

[p506] = 0.8753

[p507] χ_LT,mod = χ_LT/f = 1.0000/0.8753 = 1.0000

[p508] (capped at 1.0 if exceeded)

[p509] χ_LT,mod = 1.0 (λ̄_LT very low → no LTB reduction)

[p510] 4. Interaction Checks — Method 2

[p511] 4a. End-moment ratio and equivalent moment factors

[p512] End moments: M_base = 24.8 kNm, M_top = -10.6 kNm

[p513] ψ_y = M_top/M_base = -10.6/24.8 = -0.4274 (opposite signs → ψ < 0)

[p514] 4b. Equivalent moment factor C_my (EN 1993-1-1 Table B.3)

[p515] Method 2 (EN 1993-1-1 Annex B, Table B.3)

[p516] For members not susceptible to torsional deformations (Method 2):

[p517] For uniform members with end moments, no transverse loading:

[p518] C_my = 0.6 + 0.4ψ = 0.6 + 0.4×(-0.4274) = 0.4290

[p519] C_my = max(0.4290, 0.4) = 0.4290

[p520] C_mLT (for beam-column susceptible to LTB):

[p521] For members with end moments only, no transverse loading:

[p522] C_mLT = max(0.6 + 0.4×(-0.4274), 0.4) = 0.4290

[p523] 4c. Interaction factors k_yy and k_zy (Method 2, Annex B)

[p524] EN 1993-1-1 Annex B, Table B.1:

[p525] For Class 1 cross-sections:

[p526] n_y = N_Ed / (χ_y × N_Rk/γ_M1) = 1704.0 / (0.9219×5726.1/1.0)

[p527] = 1704.0 / 5278.8 = 0.3228

[p528] k_yy = C_my × [1 + (λ̄_y - 0.2) × N_Ed/(χ_y N_Rk/γ_M1)]

[p529] = 0.4290 × [1 + (0.4105 - 0.2) × 0.3228]

[p530] = 0.4582

[p531] ≤ C_my × [1 + 0.8 × N_Ed/(χ_y N_Rk/γ_M1)]

[p532] = 0.4290 × [1 + 0.8 × 0.3228]

[p533] = 0.5398

[p534] k_yy = min(0.4582, 0.5398) = 0.4582

[p535] n_z = N_Ed / (χ_z × N_Rk/γ_M1) = 1704.0 / (0.6976×5726.1/1.0)

[p536] = 1704.0 / 3994.4 = 0.4266

[p537] k_zy = 1 - [0.1 λ̄_z / (C_mLT - 0.25)] × N_Ed/(χ_z N_Rk/γ_M1)

[p538] = 1 - [0.1 × 0.7436 / (0.4290 - 0.25)] × 0.4266

[p539] = 0.8228

[p540] ≥ 1 - [0.1 / (C_mLT - 0.25)] × N_Ed/(χ_z N_Rk/γ_M1)

[p541] = 1 - [0.1 / (0.4290 - 0.25)] × 0.4266

[p542] = 0.7617

[p543] k_zy = max(0.8228, 0.7617) = 0.8228

[p544] 4d. Interaction expressions (EN 1993-1-1 Eq 6.61 and 6.62)

[p545] Eq 6.61: N_Ed/(χ_y N_Rk/γ_M1) + k_yy × M_y,Ed/(χ_LT M_y,Rk/γ_M1) ≤ 1.0

[p546] = 1704.0/(0.9219×5726.1/1.0) + 0.4582×24.8/(1.0000×762.9/1.0)

[p547] = 0.3228 + 0.0149

[p548] = 0.3377 = 33.8%

[p549] Eq 6.61                              33.8%  ADEQUATE

[p550] Eq 6.62: N_Ed/(χ_z N_Rk/γ_M1) + k_zy × M_y,Ed/(χ_LT M_y,Rk/γ_M1) ≤ 1.0

[p551] = 1704.0/(0.6976×5726.1/1.0) + 0.8228×24.8/(1.0000×762.9/1.0)

[p552] = 0.4266 + 0.0267

[p553] = 0.4534 = 45.3%

[p554] Eq 6.62                              45.3%  ADEQUATE

[p555] 5. Summary

[p556] Summary Table

[p557] Cross-section N         N_Ed/N_pl,Rd         = 29.8%  ADEQUATE

[p558] Cross-section M+N       M_Ed/M_N,Rd          = 4.1%  ADEQUATE

[p559] Flexural buckling y-y   χ_y                  = 0.9219

[p560] Flexural buckling z-z   χ_z                  = 0.6976

[p561] LTB reduction           χ_LT,mod             = 1.0000

[p562] Interaction Eq 6.61     Σ                    = 33.8%  ADEQUATE

[p563] Interaction Eq 6.62     Σ                    = 45.3%  ADEQUATE

[p564] Governing: Eq 6.62 at 45.3%

[p565] HEB 320 beam-column: ADEQUATE

[p566] References

[p567] EN 1993-1-1:2005 — Table 5.2 (classification)

[p568] EN 1993-1-1:2005 — Table 6.2 (buckling curves for rolled sections)

[p569] EN 1993-1-1:2005 — Cl 6.2.9.1 (cross-section bending + axial, Eq 6.36)

[p570] EN 1993-1-1:2005 — Cl 6.3.1 (flexural buckling)

[p571] EN 1993-1-1:2005 — Cl 6.3.2.3 (modified LTB method, Eq 6.57, 6.58)

[p572] EN 1993-1-1:2005 — Table 6.5 (LTB curves for modified method)

[p573] EN 1993-1-1:2005 — Table 6.6 (kc correction factor)

[p574] EN 1993-1-1:2005 — Cl 6.3.3 (Method 2 interaction, Eq 6.61, 6.62)

[p575] EN 1993-1-1:2005 — Annex B, Table B.1, B.2 (interaction factors)

[p576] EN 1993-1-1:2005 — Annex B, Table B.3 (equivalent moment factors)

[p577] 