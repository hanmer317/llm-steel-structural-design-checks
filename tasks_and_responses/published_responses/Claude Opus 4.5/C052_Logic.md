[p517] Task 40 — C052: SHS Column in Simple Construction

[p518] 

[p519] Verification Route

[p520] Verify a 150 × 150 × 5 SHS column (S355, hot finished) between levels A and B in a structure of simple construction. Three beams frame into the column at B. BS EN 1993-1-1:2005 and SN020. Checks: cross-section classification, compression + nominal moments (from eccentricity), combined axial + bending interaction (Clause 6.3.3 simplified for simple construction).

[p521] 

[p522] Design Data

[p523] Parameter

[p524] Value

[p525] Section

[p526] 150 × 150 × 5 SHS (hot finished), S355

[p527] Height A-B

[p528] 3500 mm

[p529] Height B-C

[p530] 3000 mm

[p531] Upper storey N_1,Ed

[p532] 165 kN

[p533] F_1,Ed (beam 1)

[p534] 95 kN

[p535] F_2,Ed (beam 2)

[p536] 130 kN

[p537] F_3,Ed (beam 3)

[p538] 80 kN

[p539] Restraint

[p540] Both directions at floor levels

[p541] Base

[p542] Nominally pinned

[p543] 

[p544] Section Properties — 150 × 150 × 5 SHS

[p545] A = 2840 mm²

[p546] I = 1090 × 10⁴ mm⁴ (same both axes)

[p547] i = 58.1 mm

[p548] W_el = 145 × 10³ mm³

[p549] W_pl = 171 × 10³ mm³

[p550] t = 5 mm, h = b = 150 mm

[p551] 

[p552] f_y = 355 N/mm² (t ≤ 16 mm)

[p553] 

[p554] Step 1: Design Compression

[p555] Column A-B carries:

[p556] N_Ed = N_1,Ed + F_1,Ed + F_2,Ed + F_3,Ed

[p557]     = 165 + 95 + 130 + 80 = 470 kN

[p558] 

[p559] Step 2: Nominal Moments (Simple Construction — SN020)

[p560] In simple construction, beam reactions are assumed to act at an eccentricity from the column face. For hollow sections, eccentricity = h/2 from centreline:

[p561] Eccentricity e = h/2 = 150/2 = 75 mm

[p562] 

[p563] Beams 1 and 3 are on opposite faces along y-y:

[p564] M_y,Ed = (F_1,Ed - F_3,Ed) × e = (95 - 80) × 75/10³

[p565]       = 15 × 0.075 = 1.125 kNm

[p566] 

[p567] Beam 2 along z-z:

[p568] M_z,Ed = F_2,Ed × e = 130 × 75/10³ = 9.75 kNm

[p569] 

[p570] These moments are divided between upper and lower column segments. For a continuous column, the moment at the junction is distributed in proportion to stiffness (I/L):

[p571] Stiffness below (A-B): I/L_AB = I/3500

[p572] Stiffness above (B-C): I/L_BC = I/3000

[p573] Same I for both: ratio = (1/3500)/(1/3500 + 1/3000)

[p574] = (1/3500)/((3000+3500)/(3500×3000))

[p575] = 3000/6500 = 0.462 (for lower column A-B)

[p576] 

[p577] M_y,Ed (A-B) = 0.462 × 1.125 = 0.52 kNm

[p578] M_z,Ed (A-B) = 0.462 × 9.75 = 4.50 kNm

[p579] 

[p580] But conservatively, take the full eccentricity moment at the junction and distribute equally (simpler approach per SN020):

[p581] Take: M_y,Ed = 1.125 kNm, M_z,Ed = 9.75 kNm (conservative)

[p582] 

[p583] Step 3: Cross-Section Classification

[p584] ε = √(235/355) = 0.814

[p585] 

[p586] For SHS under axial + bending:

[p587] c/t = (150 - 3×5)/5 = 135/5 = 27.0

[p588] (or with r_o ≈ t: c = 150 - 4×5 = 130; c/t = 26.0)

[p589] 

[p590] Class 1 (compression): 33ε = 26.9

[p591] 26.0 < 26.9 → Class 1 for pure compression

[p592] 

[p593] Class 1 (bending): 72ε = 58.6

[p594] 26.0 < 58.6 → Class 1 for pure bending

[p595] 

[p596] Class 1 overall  ✓

[p597] 

[p598] Step 4: Flexural Buckling Resistance

[p599] L_cr = 1.0 × 3500 = 3500 mm (pin base to restraint at B)

[p600] Note: effectively 0.85L may apply for continuous column,

[p601] but conservatively take L_cr = L = 3500 mm

[p602] 

[p603] λ = L_cr/i = 3500/58.1 = 60.2

[p604] λ₁ = 93.9ε = 93.9 × 0.814 = 76.4

[p605] λ̄ = 60.2/76.4 = 0.788

[p606] 

[p607] Hot finished SHS: curve 'a', α = 0.21

[p608] Φ = 0.5[1 + 0.21(0.788-0.2) + 0.788²]

[p609]   = 0.5[1 + 0.124 + 0.621] = 0.5 × 1.745 = 0.872

[p610] 

[p611] χ = 1/(0.872 + √(0.872² - 0.788²))

[p612]   = 1/(0.872 + √(0.760 - 0.621))

[p613]   = 1/(0.872 + √0.139)

[p614]   = 1/(0.872 + 0.373) = 1/1.245 = 0.803

[p615] 

[p616] N_b,Rd = 0.803 × 2840 × 355/(1.0 × 10³) = 809.4 kN

[p617] 

[p618] Step 5: Interaction Check (Combined N + M)

[p619] For simple construction, the simplified interaction per Clause 6.3.3 (or SN020):

[p620] N_Ed/N_b,Rd + M_y,Ed/M_y,Rd + M_z,Ed/M_z,Rd ≤ 1.0

[p621] 

[p622] M_y,Rd = M_z,Rd = W_pl × f_y/γ_M1 = 171×10³×355/10⁶

[p623] = 60.7 kNm (same both axes for SHS)

[p624] 

[p625] 470/809.4 + 1.125/60.7 + 9.75/60.7

[p626] = 0.581 + 0.019 + 0.161 = 0.760  ✓

[p627] 

[p628] Note: moments are small relative to axial — the SHS column is predominantly in compression.

[p629] 

[p630] Cross-section check:

[p631] N_Ed/(A×f_y/γ_M0) + M_y/(W_pl×f_y/γ_M0) + M_z/(W_pl×f_y/γ_M0)

[p632] = 470/1008.2 + 1.125/60.7 + 9.75/60.7

[p633] = 0.466 + 0.019 + 0.161 = 0.645  ✓

[p634] 

[p635] (where A×f_y = 2840×355/10³ = 1008.2 kN)

[p636] 

[p637] Summary

[p638] Check

[p639] Value

[p640] Limit

[p641] Unity

[p642] Classification

[p643] Class 1

[p644] -

[p645] OK

[p646] N_b,Rd (buckling)

[p647] 809.4 kN

[p648] -

[p649] -

[p650] N_Ed

[p651] 470 kN

[p652] 809.4 kN

[p653] 0.581

[p654] Interaction (member)

[p655] -

[p656] ≤ 1.0

[p657] 0.760

[p658] Interaction (section)

[p659] -

[p660] ≤ 1.0

[p661] 0.645

[p662] 

[p663] Conclusion

[p664] The 150 × 150 × 5 SHS column is ADEQUATE between levels A and B.

[p665] Member interaction check gives 0.760 utilisation (governing). Axial compression dominates at 0.581, with the z-axis eccentricity moment from beam 2 (130 kN) adding 0.161. The y-axis net moment is small (0.019) because beams 1 and 3 are on opposite faces, largely balancing. The section is Class 1 throughout.