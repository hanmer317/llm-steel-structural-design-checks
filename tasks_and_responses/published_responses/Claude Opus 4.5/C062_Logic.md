[p489] Task 19 — C062: RHS Lintel

[p490] 

[p491] Verification Route

[p492] A 300 × 100 × 8 RHS lintel in a cavity wall, verified to BS EN 1993-1-1. As a closed hollow section, the RHS is not susceptible to LTB and has excellent torsional resistance. Checks: classification, major-axis bending, shear, torsional effects from eccentric loads, and combined bending + torsion. Non-composite underside plate.

[p493] 

[p494] Design Data

[p495] Parameter

[p496] Value

[p497] Section

[p498] 300 × 100 × 8 RHS, S355

[p499] Span

[p500] 5000 mm (simply supported)

[p501] Outer leaf

[p502] 5.18 kN/m

[p503] Inner leaf

[p504] 3.00 kN/m

[p505] Self-weight

[p506] 0.47 kN/m

[p507] End conditions

[p508] Torsion restrained, warping free

[p509] Plate

[p510] 240 × 10 (non-composite)

[p511] 

[p512] Section Properties — 300 × 100 × 8 RHS

[p513] Hot-finished to BS EN 10210, S355 (t = 8 mm ≤ 16 mm): f_y = 355 N/mm², f_u = 470 N/mm².

[p514] Property

[p515] Value

[p516] h × b × t

[p517] 300 × 100 × 8 mm

[p518] A

[p519] 60.4 cm² = 6040 mm²

[p520] I_y

[p521] 6466 cm⁴

[p522] I_z

[p523] 1097 cm⁴

[p524] W_el,y

[p525] 431 cm³

[p526] W_pl,y

[p527] 556 cm³

[p528] W_pl,z

[p529] 249 cm³

[p530] I_T

[p531] 3098 cm⁴ (closed section)

[p532] 

[p533] Check 1: Cross-Section Classification

[p534] ε = √(235/355) = 0.814

[p535] 

[p536] Flange (short side): c/t = (b-3t)/t = (100-24)/8 = 9.5

[p537] Class 1: 33ε = 26.9;  9.5 < 26.9  → Class 1

[p538] 

[p539] Web (long side, bending): c/t = (h-3t)/t = (300-24)/8 = 34.5

[p540] Class 1: 72ε = 58.6;  34.5 < 58.6  → Class 1

[p541] 

[p542] Classification: Class 1  ✓

[p543] 

[p544] Check 2: ULS Bending and Shear

[p545] Treating all line loads as characteristic permanent (γ_G = 1.35):

[p546] w_Ed = 1.35 × (5.18 + 3.00 + 0.47) = 1.35 × 8.65

[p547]     = 11.68 kN/m

[p548] 

[p549] M_y,Ed = 11.68 × 5²/8 = 36.5 kNm

[p550] V_Ed = 11.68 × 5/2 = 29.2 kN

[p551] 

[p552] M_pl,y,Rd = W_pl,y × f_y / γ_M0 = 556×10³×355/10⁶ = 197.4 kNm

[p553] Unity = 36.5 / 197.4 = 0.185  ✓

[p554] 

[p555] A_v = A × h/(b+h) = 6040 × 300/400 = 4530 mm²

[p556] V_pl,Rd = 4530 × 355/(√3 × 1.0) / 10³ = 928.5 kN

[p557] Unity = 29.2 / 928.5 = 0.031  ✓

[p558] 

[p559] Check 3: Lateral-Torsional Buckling

[p560] No LTB check required — closed hollow section.

[p561] Per BS EN 1993-1-1, Clause 6.3.2.1(2), closed hollow sections are not susceptible to LTB. M_b,Rd = M_pl,y,Rd = 197.4 kNm.

[p562] 

[p563] Check 4: Torsional Effects

[p564] The eccentric wall loads create torque about the centroid (= shear centre for a doubly-symmetric RHS). The closed section resists this very efficiently via St Venant torsion.

[p565] 

[p566] Load eccentricities from RHS centroid:

[p567] From figure geometry — the RHS centroid is at the geometric centre (50 mm from each face in the short direction):

[p568] Outer leaf centroid: e_1 ≈ 80 + 51 - 50 = 81 mm

[p569] Inner leaf centroid: e_2 ≈ 50 - 20 - 45 = -15 mm

[p570] 

[p571] Distributed torque (characteristic):

[p572] t_k = 5.18 × 0.081 + 3.00 × (-0.015) + 0 = 0.375 kNm/m

[p573] t_Ed = 1.35 × 0.375 = 0.506 kNm/m

[p574] 

[p575] Max torque (at support): T_Ed = t_Ed × L/2 = 0.506 × 2.5

[p576]                        = 1.27 kNm

[p577] 

[p578] Torsional shear stress (closed section):

[p579] A_m = (h-t)(b-t) = 292 × 92 = 26,864 mm²

[p580] τ_Ed = T / (2 × A_m × t) = 1.27×10⁶ / (2 × 26,864 × 8)

[p581]     = 1,270,000 / 429,824 = 2.95 N/mm²

[p582] 

[p583] τ_Rd = f_y / (√3 × γ_M0) = 355/1.732 = 205.0 N/mm²

[p584] Unity = 2.95 / 205.0 = 0.014  ✓  (negligible)

[p585] 

[p586] Check 5: Combined Bending + Torsion

[p587] The low torsional stress has negligible effect on the bending resistance:

[p588] Combined: (M_y,Ed/M_pl,y,Rd)² + (τ_Ed/τ_Rd)²

[p589] = (0.185)² + (0.014)² = 0.034 + 0.000 = 0.034  ✓

[p590] 

[p591] Summary

[p592] Check

[p593] Resistance

[p594] Applied

[p595] Unity

[p596] Classification

[p597] Class 1

[p598] -

[p599] -

[p600] Bending

[p601] 197.4 kNm

[p602] 36.5 kNm

[p603] 0.185

[p604] Shear

[p605] 928.5 kN

[p606] 29.2 kN

[p607] 0.031

[p608] LTB

[p609] Not susceptible

[p610] -

[p611] -

[p612] Torsion

[p613] 205.0 N/mm²

[p614] 2.95 N/mm²

[p615] 0.014

[p616] 

[p617] Conclusion

[p618] The 300 × 100 × 8 RHS lintel is ADEQUATE.

[p619] Governing check: major-axis bending at 0.185 utilisation. The closed section provides immunity to LTB and excellent torsional resistance (τ = 2.95 N/mm² vs capacity 205 N/mm²). This confirms the RHS as a far superior choice over the channel (C061) for an unrestrained lintel.

[p620] 