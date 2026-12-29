[p493] Task 49 — C095: Stainless Steel Plate Girder — Shear Resistance

[p494] 

[p495] Verification Route

[p496] Verify the shear resistance of a stainless steel plate girder (grade 1.4462 duplex). Simply supported, 2500 mm span, F_Ed = 440 kN at mid-span. Stiffeners at supports and mid-span. Web 4 × 500 mm, flanges 12 × 200 mm. Design Manual for Structural Stainless Steel 3rd Ed. Checks: web classification, shear buckling resistance (EN 1993-1-4/1-5 adapted).

[p497] 

[p498] Design Data

[p499] Parameter

[p500] Value

[p501] Steel grade

[p502] 1.4462 (duplex stainless)

[p503] Span

[p504] 2500 mm

[p505] F_Ed

[p506] 440 kN at mid-span

[p507] Web

[p508] 4 × 500 mm

[p509] Flanges

[p510] 2 × (12 × 200 mm)

[p511] Stiffeners

[p512] 12 × 98 mm plates (pairs)

[p513] Stiffener locations

[p514] Supports + mid-span

[p515] Weld throat

[p516] 4 mm

[p517] 

[p518] Material Properties — Grade 1.4462 (Duplex)

[p519] f_y = 460 N/mm² (Design Manual, Table 2.2)

[p520] f_u = 640 N/mm²

[p521] E = 200,000 N/mm²

[p522] G = 76,900 N/mm²

[p523] 

[p524] Step 1: Design Shear Force

[p525] V_Ed = F_Ed/2 = 440/2 = 220 kN (each panel)

[p526] 

[p527] Step 2: Web Classification and Shear Buckling Check

[p528] h_w = 500 mm, t_w = 4 mm

[p529] h_w/t_w = 500/4 = 125

[p530] 

[p531] ε = √(235/f_y) × √(E/210000)

[p532]   = √(235/460) × √(200000/210000)

[p533]   = 0.715 × 0.976 = 0.698

[p534] 

[p535] Shear buckling check required when h_w/t_w > 72ε/η

[p536] η = 1.2 (duplex, Design Manual) or η = 1.0 (conservative)

[p537] 72ε/η = 72 × 0.698/1.0 = 50.3

[p538] 125 > 50.3 → Shear buckling must be checked  ✓

[p539] 

[p540] Step 3: Shear Buckling Coefficient

[p541] Panel aspect ratio: a/h_w = 1250/500 = 2.5

[p542] 

[p543] k_τ = 5.34 + 4.00/(a/h_w)² (a/h_w ≥ 1)

[p544]    = 5.34 + 4.00/6.25 = 5.34 + 0.64 = 5.98

[p545] 

[p546] Step 4: Web Slenderness for Shear Buckling

[p547] λ̄_w = (h_w/t_w) / (37.4 × ε × √k_τ)

[p548] 

[p549] 37.4 × ε × √k_τ = 37.4 × 0.698 × √5.98

[p550] = 37.4 × 0.698 × 2.445 = 63.83

[p551] 

[p552] λ̄_w = 125/63.83 = 1.958

[p553] 

[p554] Step 5: Shear Buckling Resistance (Stainless Steel)

[p555] Design Manual, Section 5.4.3 (adapted from EN 1993-1-5):

[p556] For stainless steel, the post-critical method:

[p557] χ_w factor for λ̄_w = 1.958:

[p558] 

[p559] For rigid end post (stiffeners at supports):

[p560] λ̄_w > 1.08: χ_w = 1.37/(0.7 + λ̄_w)

[p561] = 1.37/(0.7 + 1.958) = 1.37/2.658 = 0.515

[p562] 

[p563] V_bw,Rd = χ_w × h_w × t_w × f_yw/(√3 × γ_M1)

[p564] = 0.515 × 500 × 4 × 460/(1.732 × 1.1 × 10³)

[p565] = 0.515 × 920000/1905.2

[p566] = 473800/1905.2 = 248.7 kN

[p567] 

[p568] Step 6: Flange Contribution

[p569] V_bf,Rd = b_f × t_f² × f_yf / (c × γ_M1 × h_w)

[p570] 

[p571] c = a × (0.25 + 1.6 × b_f × t_f² × f_yf/(t_w × h_w² × f_yw))

[p572] = 1250 × (0.25 + 1.6×200×12²×460/(4×500²×460))

[p573] = 1250 × (0.25 + 1.6×200×144×460/(4×250000×460))

[p574] = 1250 × (0.25 + 21,196,800/460,000,000)

[p575] = 1250 × (0.25 + 0.046) = 1250 × 0.296 = 370.2 mm

[p576] 

[p577] M_f,Rd (flange-only moment resistance):

[p578] M_f,Rd = b_f × t_f × (h_w + t_f) × f_yf/γ_M0

[p579] = 200 × 12 × 512 × 460/(1.1 × 10⁶) = 514.4 kNm

[p580] 

[p581] M_Ed = V_Ed × a/2 = 220 × 0.625 = 137.5 kNm

[p582] 

[p583] V_bf,Rd = b_f×t_f²×f_yf/(c×γ_M1) × (1-(M_Ed/M_f,Rd)²)

[p584] = 200×144×460/(370.2×1.1×10³) × (1-(137.5/514.4)²)

[p585] = 13,248,000/407,220 × (1-0.071)

[p586] = 32.5 × 0.929 = 30.2 kN

[p587] 

[p588] Step 7: Total Shear Resistance

[p589] V_b,Rd = V_bw,Rd + V_bf,Rd ≤ η×f_yw×h_w×t_w/(√3×γ_M1)

[p590] 

[p591] = 248.7 + 30.2 = 278.9 kN

[p592] 

[p593] Upper limit: 1.0 × 460×500×4/(1.732×1.1×10³)

[p594] = 920000/1905.2 = 482.8 kN

[p595] 

[p596] V_b,Rd = min(278.9, 482.8) = 278.9 kN

[p597] 

[p598] Unity = V_Ed/V_b,Rd = 220/278.9 = 0.789  ✓

[p599] 

[p600] Summary

[p601] Check

[p602] Value

[p603] Unity

[p604] V_Ed

[p605] 220 kN

[p606] -

[p607] Web shear buckling (chi_w)

[p608] 248.7 kN

[p609] 0.885

[p610] Flange contribution

[p611] 30.2 kN

[p612] -

[p613] Total V_b,Rd

[p614] 278.9 kN

[p615] 0.789

[p616] 

[p617] Conclusion

[p618] The plate girder is ADEQUATE for shear (0.789 utilisation).

[p619] The 4 mm web is slender (h_w/t_w = 125) requiring shear buckling verification. The web slenderness lambda_w = 1.958 gives chi_w = 0.515 (post-critical method with rigid end posts). Web shear buckling contributes 248.7 kN and the flange contributes 30.2 kN, giving a total of 278.9 kN against 220 kN applied. The duplex grade 1.4462 provides high yield (460 MPa) but the thin web limits the shear capacity.

[p620] 