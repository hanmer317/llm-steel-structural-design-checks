[p466] Task 15 — C051: SHS Lattice Girder Top Chord

[p467] 

[p468] Verification Route

[p469] Top chord of a lattice girder (SHS in compression + bending) verified to BS EN 1993-1-1. Laterally restrained at A, B, C (1800 mm spacing). Checks: classification (Table 5.2), shear (Clause 6.2.6), shear buckling, cross-section N + M (Clause 6.2.9), flexural buckling (Clause 6.3.1), and member interaction (Clause 6.3.3, Annex B). No LTB for closed section.

[p470] 

[p471] Design Data

[p472] Parameter

[p473] Value

[p474] Section

[p475] 150 × 150 × 5 SHS, S355 (hot-finished)

[p476] Segment A-B = B-C

[p477] 1800 mm

[p478] L_cr,y

[p479] 3600 mm

[p480] L_cr,z

[p481] 1800 mm

[p482] N_Ed

[p483] 525 kN (compression)

[p484] M_Ed

[p485] 10.1 kNm (±10.1 at A, B, C)

[p486] V_Ed

[p487] 11.2 kN

[p488] F_A,d = F_B,d = F_C,d

[p489] 22.4 kN

[p490] Moment diagram: +10.1 kNm at A, -10.1 kNm at B, +10.1 kNm at C (double curvature).

[p491] 

[p492] Section Properties — 150 × 150 × 5 SHS

[p493] Property

[p494] Value

[p495] h = b

[p496] 150 mm

[p497] t

[p498] 5 mm

[p499] A

[p500] 28.7 cm² = 2870 mm²

[p501] I_y = I_z

[p502] 929 cm⁴

[p503] W_el

[p504] 124 cm³

[p505] W_pl

[p506] 144 cm³

[p507] i_y = i_z

[p508] 5.69 cm = 56.9 mm

[p509] S355: f_y = 355 N/mm², ε = 0.814.

[p510] 

[p511] Check 1: Cross-Section Classification

[p512] c/t = (h - 3t)/t = (150 - 15)/5 = 27.0

[p513] 

[p514] Class 1 limit: 33ε = 26.9   → 27.0 > 26.9  (NOT Class 1)

[p515] Class 2 limit: 38ε = 30.9   → 27.0 < 30.9   ✓

[p516] 

[p517] Classification: Class 2 (W_pl may be used)

[p518] 

[p519] Check 2: Shear Resistance

[p520] BS EN 1993-1-1, Clause 6.2.6:

[p521] A_v = A × h/(b + h) = 2870 × 150/300 = 1435 mm²

[p522] 

[p523] V_pl,Rd = A_v × f_y/(√3 × γ_M0)

[p524]        = 1435 × 355/(√3 × 1.0) / 10³ = 294.0 kN

[p525] 

[p526] Unity = V_Ed/V_pl,Rd = 11.2/294.0 = 0.038  ✓

[p527] V_Ed < 0.5 V_pl,Rd → no shear-moment interaction

[p528] 

[p529] Shear buckling (Clause 6.2.6(6), η = 1.0):

[p530] h_w/t = (150 - 2×5)/5 = 140/5 = 28

[p531] 72ε/η = 72 × 0.814/1.0 = 58.6

[p532] 28 < 58.6 → No shear buckling check required  ✓

[p533] 

[p534] Check 3: Cross-Section Resistance (N + M)

[p535] N_pl,Rd = 2870 × 355 / 10³ = 1018.9 kN

[p536] M_pl,Rd = 144 × 10³ × 355 / 10⁶ = 51.12 kNm

[p537] 

[p538] n = N_Ed/N_pl,Rd = 525/1018.9 = 0.515

[p539] 

[p540] For SHS (Clause 6.2.9.1(5)):

[p541] a_w = (A - 2bt)/A = (2870 - 2×150×5)/2870 = 0.477

[p542] M_N,Rd = M_pl,Rd(1 - n)/(1 - 0.5a_w)

[p543]       = 51.12 × (1 - 0.515)/(1 - 0.239)

[p544]       = 51.12 × 0.485/0.761 = 32.59 kNm

[p545] 

[p546] Unity = M_Ed/M_N,Rd = 10.1/32.59 = 0.310  ✓

[p547] 

[p548] Check 4: Flexural Buckling

[p549] Buckling curve a (hot-finished SHS), α = 0.21:

[p550] λ_1 = π√(E/f_y) = 76.4

[p551] 

[p552] y-y axis (L_cr,y = 3600 mm):

[p553] λ̄_y = (3600/56.9)/76.4 = 63.27/76.4 = 0.828

[p554] Φ_y = 0.5[1 + 0.21(0.828 - 0.2) + 0.828²]

[p555]    = 0.5[1 + 0.132 + 0.686] = 0.909

[p556] χ_y = 1/(0.909 + √(0.826 - 0.686)) = 1/1.283 = 0.780

[p557] 

[p558] z-z axis (L_cr,z = 1800 mm):

[p559] λ̄_z = (1800/56.9)/76.4 = 31.63/76.4 = 0.414

[p560] Φ_z = 0.5[1 + 0.21(0.414 - 0.2) + 0.414²]

[p561]    = 0.5[1 + 0.045 + 0.171] = 0.608

[p562] χ_z = 1/(0.608 + √(0.370 - 0.171)) = 1/1.054 = 0.949

[p563] 

[p564] N_b,Rd (y-y) = 0.780 × 1018.9 = 794.7 kN  (governs)

[p565] N_b,Rd (z-z) = 0.949 × 1018.9 = 966.9 kN

[p566] Unity (y-y) = 525/794.7 = 0.661  ✓

[p567] 

[p568] Check 5: Member Interaction (Annex B)

[p569] BS EN 1993-1-1, Clause 6.3.3 with UK NA Annex B. Uniaxial bending about y-y only. χ_LT = 1.0 (no LTB for SHS).

[p570] 

[p571] Equivalent moment factor C_my:

[p572] Over L_cr,y = 3600 mm, the member has a concentrated load at mid-span (node B) and end moments. Using Table B.3 for mid-span concentrated load:

[p573] N_cr,y = π²EI/(L_cr,y²) = π² × 210000 × 929×10⁴ / 3600²

[p574]       = 1486 kN

[p575] 

[p576] C_my,0 = 1 - 0.18 × N_Ed/N_cr,y

[p577]       = 1 - 0.18 × 525/1486 = 1 - 0.064 = 0.936

[p578] With equal end moments (+10.1 at both A and C) and mid-span reversal (-10.1 at B), the full C_my formula gives a value close to C_my,0. Adopt C_my = 0.936 (slightly conservative; the end moments do not increase C_my above C_my,0 since the moment distribution is dominated by the transverse load reversal).

[p579] 

[p580] Interaction factors (Table B.1, Class 2):

[p581] k_yy = C_my[1 + (λ̄_y - 0.2) × N_Ed/(χ_y N_Rk/γ_M1)]

[p582]     = 0.936[1 + (0.828 - 0.2) × 525/794.7]

[p583]     = 0.936[1 + 0.628 × 0.661]

[p584]     = 0.936 × 1.415 = 1.324

[p585] 

[p586] Upper limit: 0.936[1 + 0.8 × 0.661] = 0.936 × 1.529 = 1.431

[p587] k_yy = min(1.324, 1.431) = 1.324

[p588] 

[p589] k_zy = 0.6 × k_yy = 0.6 × 1.324 = 0.794

[p590] 

[p591] Equation 6.61 (y-y in-plane buckling):

[p592] N_Ed/(χ_y N_Rk/γ_M1) + k_yy × M_y,Ed/(M_y,Rk/γ_M1)

[p593] = 525/794.7 + 1.324 × 10.1/51.12

[p594] = 0.661 + 0.262

[p595] = 0.923  ≤ 1.0  ✓

[p596] 

[p597] Equation 6.62 (z-z out-of-plane buckling):

[p598] N_Ed/(χ_z N_Rk/γ_M1) + k_zy × M_y,Ed/(M_y,Rk/γ_M1)

[p599] = 525/966.9 + 0.794 × 10.1/51.12

[p600] = 0.543 + 0.157

[p601] = 0.700  ≤ 1.0  ✓

[p602] 

[p603] Summary

[p604] Check

[p605] Value

[p606] Limit

[p607] Unity

[p608] Classification

[p609] c/t = 27.0

[p610] 38ε = 30.9

[p611] Class 2

[p612] Shear

[p613] 11.2 kN

[p614] 294.0 kN

[p615] 0.038

[p616] X-section N+M

[p617] 10.1 kNm

[p618] 32.59 kNm

[p619] 0.310

[p620] Buckling (y-y)

[p621] 525 kN

[p622] 794.7 kN

[p623] 0.661

[p624] Buckling (z-z)

[p625] 525 kN

[p626] 966.9 kN

[p627] 0.543

[p628] Eq 6.61

[p629] 0.923

[p630] 1.0

[p631] 0.923

[p632] Eq 6.62

[p633] 0.700

[p634] 1.0

[p635] 0.700

[p636] 

[p637] Conclusion

[p638] The 150 × 150 × 5 SHS top chord is ADEQUATE.

[p639] The section is Class 2 (c/t = 27.0, just exceeding the Class 1 limit of 26.9). The governing check is the Annex B interaction Eq 6.61 at 0.923 utilisation (in-plane y-y buckling with combined compression and bending). The out-of-plane check (Eq 6.62) gives 0.700. Shear is negligible at 0.038.