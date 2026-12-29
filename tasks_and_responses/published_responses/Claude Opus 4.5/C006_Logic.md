[p513] Task 69 — C006: 457 × 191 × 67 UKB Beam — LTB (S275)

[p514] 

[p515] Verification Route

[p516] Verify 457 × 191 × 67 UKB in S275 as beam with moment-resisting connections. 9m span, 3 × 3m panels. UDL 3.7 kN/m + point loads 140 kN (B) and 70 kN (C). Bottom flange loads. M_cr = 355.7 kNm (actual), 134.2 kNm (uniform). EN 1993-1-1 + UK NA.

[p517] 

[p518] Design Data

[p519] Parameter

[p520] Value

[p521] Section

[p522] 457 × 191 × 67 UKB, S275

[p523] Span

[p524] 9000 mm (3 × 3000 mm)

[p525] M_A (hogging)

[p526] -260 kNm

[p527] M_D (hogging)

[p528] -223 kNm

[p529] M_B (sagging)

[p530] +134 kNm

[p531] M_C (sagging)

[p532] +78 kNm

[p533] V_A / V_D

[p534] 137 kN / 106 kN

[p535] M_cr (actual)

[p536] 355.7 kNm

[p537] M_cr (uniform)

[p538] 134.2 kNm

[p539] 

[p540] Step 1: Section Properties

[p541] 457×191×67 UKB: h=453.4, b=189.9, t_w=8.5, t_f=12.7 mm

[p542] A = 8560 mm², I_y = 29380 cm⁴

[p543] W_el,y = 1296 cm³, W_pl,y = 1470 cm³

[p544] i_z = 41.5 mm

[p545] 

[p546] f_y = 275 N/mm² (t_f ≤ 16 mm)

[p547] 

[p548] Step 2: Classification

[p549] ε = √(235/275) = 0.924

[p550] 

[p551] Flange: c/t_f = (189.9-8.5)/2/12.7 = 90.7/12.7 = 7.14

[p552] Deduct root: c = 90.7-10.2 = 80.5, c/t = 80.5/12.7 = 6.34

[p553] Class 1: 9ε = 8.32; 6.34 < 8.32 → Class 1  ✓

[p554] 

[p555] Web: d/t_w = (453.4-2×12.7-2×10.2)/8.5 = 407.6/8.5 = 47.95

[p556] Class 1: 72ε = 66.5; 47.95 < 66.5 → Class 1  ✓

[p557] 

[p558] Overall: Class 1

[p559] 

[p560] Step 3: Section Resistances

[p561] M_c,Rd = W_pl,y × f_y/γ_M0 = 1470×10³×275/(1.0×10⁶)

[p562] = 404.3 kNm

[p563] 

[p564] Shear: A_v = A-2bt_f+(t_w+2r)t_f

[p565] = 8560-2×189.9×12.7+(8.5+2×10.2)×12.7

[p566] = 8560-4823+367 = 4104 mm²

[p567] V_pl,Rd = 4104×275/(1.732×10³) = 651.6 kN

[p568] 

[p569] V_Ed,max = 137 kN, unity = 137/651.6 = 0.210

[p570] < 0.5 → no shear-moment interaction  ✓

[p571] 

[p572] Step 4: LTB Check

[p573] M_cr = 355.7 kNm (actual loading, supplied)

[p574] 

[p575] λ̄_LT = √(W_pl,y f_y/M_cr)

[p576] = √(404.3/355.7) = √1.137 = 1.066

[p577] 

[p578] UK NA: rolled UKB with h/b = 453.4/189.9 = 2.39 > 2:

[p579] → buckling curve c: α_LT = 0.49

[p580] λ̄_LT,0 = 0.4, β = 0.75 (UK NA)

[p581] 

[p582] Φ_LT = 0.5[1+0.49(1.066-0.4)+0.75×1.066²]

[p583] = 0.5[1+0.326+0.852] = 1.089

[p584] 

[p585] χ_LT = 1/(Φ_LT+√(Φ_LT²-β×λ̄_LT²))

[p586] = 1/(1.089+√(1.186-0.852))

[p587] = 1/(1.089+√0.334) = 1/(1.089+0.578) = 0.600

[p588] 

[p589] Check: χ_LT ≤ 1/λ̄² = 0.880 → 0.600 ≤ 0.880 ✓

[p590] 

[p591] f modification factor (UK NA Clause 6.3.2.3(2)):

[p592] Need correction factor f based on moment distribution.

[p593] k_c = M_cr,uniform/M_cr,actual = 134.2/355.7 = 0.377

[p594] Wait: k_c = √(M_cr,uniform/M_cr,actual) approach:

[p595] Actually: f = 1-0.5(1-k_c)[1-2(λ̄_LT-0.8)²]

[p596] k_c = 1/C₁ where C₁ = M_cr/M_cr,uniform = 355.7/134.2 = 2.651

[p597] Wait: C₁ = M_cr(actual)/M_cr(uniform) = 607.7/460.5 → no.

[p598] Actually the problem gives M_cr for actual and uniform.

[p599] C₁ = M_cr(actual)/M_cr(uniform) = 355.7/134.2 = 2.651

[p600] k_c = 1/√C₁ = 1/√2.651 = 0.614

[p601] 

[p602] f = 1-0.5(1-0.614)[1-2(1.066-0.8)²]

[p603] = 1-0.5×0.386×[1-2×0.071]

[p604] = 1-0.193×0.859 = 1-0.166 = 0.834

[p605] 

[p606] χ_LT,mod = χ_LT/f = 0.600/0.834 = 0.719

[p607] But χ_LT,mod ≤ 1.0 and ≤ 1/λ̄² = 0.880 → 0.719 OK

[p608] 

[p609] M_b,Rd = 0.719 × 404.3 = 290.7 kNm

[p610] 

[p611] M_Ed,max = 260 kNm (hogging at A)

[p612] Unity = 260/290.7 = 0.894  ✓

[p613] 

[p614] Summary

[p615] Check

[p616] Applied

[p617] Resistance

[p618] Unity

[p619] Section bending

[p620] 260 kNm

[p621] 404.3 kNm

[p622] 0.643

[p623] Shear

[p624] 137 kN

[p625] 651.6 kN

[p626] 0.210

[p627] LTB

[p628] 260 kNm

[p629] 290.7 kNm

[p630] 0.894

[p631] 

[p632] Conclusion

[p633] The 457 × 191 × 67 UKB (S275) is ADEQUATE but LTB is tight (0.894).

[p634] LTB governs at unity 0.894 with chi_LT,mod = 0.719. The UKB has h/b = 2.39 > 2 so uses curve c (alpha = 0.49). The f modification factor (0.834) from the non-uniform moment distribution helps slightly. lambda_LT = 1.066 using M_cr = 355.7 kNm. Section bending (0.643) and shear (0.210) are comfortable.

[p635] 