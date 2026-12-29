[p507] Task 54 — C089: IPE 360 Column — Sway Frame

[p508] 

[p509] Verification Route

[p510] Verify IPE 360 column (S355), 6 m height. N_Ed = 280 kN, M_y,Ed linear from 0 at base to 220 kNm at top. Sway frame (2nd-order forces given), L_cr,y = 6 m, L_cr,z = 3 m (braced at mid-height). EN 1993-1-1 Cl. 6.3.3 interaction.

[p511] 

[p512] Section Properties — IPE 360

[p513] h = 360 mm, b = 170 mm, t_w = 8.0 mm, t_f = 12.7 mm, r = 18 mm

[p514] A = 7270 mm²

[p515] I_y = 16270 × 10⁴ mm⁴, I_z = 1043 × 10⁴ mm⁴

[p516] W_pl,y = 1019 × 10³ mm³, W_el,y = 904 × 10³ mm³

[p517] I_t = 37.3 × 10⁴ mm⁴, I_w = 0.314 × 10¹² mm⁶

[p518] i_y = 149.6 mm, i_z = 37.9 mm

[p519] f_y = 355 N/mm²

[p520] 

[p521] Step 1: Classification

[p522] ε = √(235/355) = 0.814

[p523] Flange: c/t_f = ((170-8.0-2×18)/2)/12.7 = 63.0/12.7 = 4.96

[p524] Class 1: 9ε = 7.33; 4.96 < 7.33 → Class 1  ✓

[p525] Web (N+M): need to check α parameter.

[p526] Conservative: 311.6/8.0 = 38.9 < 72ε = 58.6 → Class 1  ✓

[p527] 

[p528] Step 2: Section Resistances

[p529] N_c,Rd = A × f_y/γ_M0 = 7270 × 355/10³ = 2580.9 kN

[p530] M_y,Rd = W_pl,y × f_y/γ_M0 = 1019×10³×355/10⁶ = 361.7 kNm

[p531] 

[p532] Step 3: Flexural Buckling

[p533] λ₁ = 93.9ε = 93.9 × 0.814 = 76.4

[p534] 

[p535] y-y: λ_y = L_cr,y/i_y = 6000/149.6 = 40.1

[p536] λ̄_y = 40.1/76.4 = 0.525

[p537] Curve 'a' (h/b=2.12>1.2, t_f≤40): α=0.21

[p538] Φ_y = 0.5[1+0.21(0.525-0.2)+0.525²] = 0.5[1+0.068+0.276]=0.672

[p539] χ_y = 1/(0.672+√(0.672²-0.525²))=1/(0.672+√(0.452-0.276))

[p540]     = 1/(0.672+0.419) = 0.917

[p541] 

[p542] z-z: λ_z = L_cr,z/i_z = 3000/37.9 = 79.2

[p543] λ̄_z = 79.2/76.4 = 1.037

[p544] Curve 'b' (h/b>1.2, t_f≤40): α=0.34

[p545] Φ_z = 0.5[1+0.34(1.037-0.2)+1.037²]=0.5[1+0.285+1.075]=1.180

[p546] χ_z = 1/(1.180+√(1.180²-1.037²))=1/(1.180+√(1.392-1.075))

[p547]     = 1/(1.180+0.563) = 0.574

[p548] 

[p549] Step 4: LTB

[p550] L_cr,LTB = 3000 mm (braced at mid-height for z-z)

[p551] Linear moment 0 to -220: ψ = 0/220 = 0

[p552] C_1 = 1.77 (for the 3m segment with moment from 110→220 kNm)

[p553] 

[p554] M_cr = C₁ × π²EI_z/(kL)² × √(I_w/I_z + (kL)²GI_t/(π²EI_z))

[p555] 

[p556] π²EI_z/(3000)² = 9.87×210000×1043×10⁴/9×10⁶

[p557] = 9.87×2.190×10¹²/9×10⁶ = 2.402×10⁶ N

[p558] 

[p559] I_w/I_z = 0.314×10¹²/(1043×10⁴) = 30,106 mm²

[p560] (kL)²GI_t/(π²EI_z) = 9×10⁶×80769×37.3×10⁴/(2.161×10¹³)

[p561] = 9×10⁶×3.013×10¹⁰/2.161×10¹³ = 2.712×10¹⁷/2.161×10¹³

[p562] = 12,550 mm²

[p563] 

[p564] √(30106+12550) = √42656 = 206.5 mm

[p565] M_cr = 1.77 × 2.402×10⁶ × 206.5/10⁶ = 877.7 kNm

[p566] 

[p567] λ̄_LT = √(361.7/877.7) = √0.412 = 0.642

[p568] Curve 'b': α_LT = 0.34, λ̄_LT,0 = 0.4, β = 0.75

[p569] Φ_LT = 0.5[1+0.34(0.642-0.4)+0.75×0.642²]

[p570] = 0.5[1+0.082+0.309] = 0.696

[p571] χ_LT = 1/(0.696+√(0.696²-0.75×0.642²))

[p572] = 1/(0.696+√(0.484-0.309)) = 1/(0.696+0.418) = 0.898

[p573] 

[p574] Step 5: Interaction Factors (Method 2, Annex B)

[p575] N_Ed = 280 kN, M_y,Ed = 220 kNm (at top)

[p576] 

[p577] Moment diagram: linear 0 → 220 kNm, ψ = 0

[p578] C_my = 0.6 + 0.4ψ = 0.6 + 0 = 0.6 (≥ 0.4)

[p579] 

[p580] N_b,Rd,y = χ_y×N_Rd = 0.917×2580.9 = 2366.7 kN

[p581] N_b,Rd,z = χ_z×N_Rd = 0.574×2580.9 = 1481.4 kN

[p582] 

[p583] k_yy = C_my(1+(λ̄_y-0.2)×N_Ed/(χ_y×N_Rd))

[p584] = 0.6×(1+(0.525-0.2)×280/2366.7)

[p585] = 0.6×(1+0.325×0.118) = 0.6×1.0385 = 0.623

[p586] Limit: 0.6×(1+0.8×280/2366.7) = 0.6×1.0946 = 0.657

[p587] k_yy = min(0.623, 0.657) = 0.623

[p588] 

[p589] k_zy = 0.6×k_yy = 0.6×0.623 = 0.374

[p590] 

[p591] Step 6: Interaction Checks

[p592] Eq. 6.61: N_Ed/(χ_y×N_Rd) + k_yy×M_y,Ed/(χ_LT×M_y,Rd)

[p593] = 280/2366.7 + 0.623×220/(0.898×361.7)

[p594] = 0.118 + 137.1/324.8 = 0.118 + 0.422 = 0.540  ✓

[p595] 

[p596] Eq. 6.62: N_Ed/(χ_z×N_Rd) + k_zy×M_y,Ed/(χ_LT×M_y,Rd)

[p597] = 280/1481.4 + 0.374×220/324.8

[p598] = 0.189 + 82.3/324.8 = 0.189 + 0.253 = 0.442  ✓

[p599] 

[p600] Summary

[p601] Check

[p602] Value

[p603] Unity

[p604] Section N

[p605] 2580.9 kN

[p606] 0.108

[p607] Buckling y-y

[p608] 2366.7 kN

[p609] 0.118

[p610] Buckling z-z

[p611] 1481.4 kN

[p612] 0.189

[p613] Eq. 6.61

[p614] ≤ 1.0

[p615] 0.540

[p616] Eq. 6.62

[p617] ≤ 1.0

[p618] 0.442

[p619] 

[p620] Conclusion

[p621] The IPE 360 column is ADEQUATE (Eq. 6.61 governs at 0.540).

[p622] Despite the sway frame with 2nd-order effects included, the column has substantial reserve. Bending (220 kNm) is the main contributor (0.422 in Eq. 6.61) while axial compression (280 kN) adds only 0.118. Minor-axis buckling at L_cr,z = 3 m gives chi_z = 0.574 but the interaction factor k_zy is small (0.374), so Eq. 6.62 is not critical.

[p623] 