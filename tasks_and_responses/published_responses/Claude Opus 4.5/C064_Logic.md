[p314] Task 43 — C064: RHS Truss Top Chord (S690 Steel)

[p315] 

[p316] Verification Route

[p317] Verify a 200 × 120 × 8 RHS (S690, hot finished) as the top chord of a lattice girder. Combined compression (1880 kN) and end moments (36 kNm). Different buckling lengths per axis. BS EN 1993-1-1, Clause 6.3.3 interaction.

[p318] 

[p319] Design Data

[p320] Parameter

[p321] Value

[p322] Section

[p323] 200 × 120 × 8 RHS (hot finished)

[p324] Steel grade

[p325] S690

[p326] N_Ed

[p327] 1880 kN (compression)

[p328] M_y,Ed

[p329] 36 kNm (hogging, equal at A and C)

[p330] Point loads

[p331] 80 kN each at A, B, C

[p332] L_cr,y

[p333] 3600 mm

[p334] L_cr,z

[p335] 1800 mm

[p336] 

[p337] Section Properties — 200 × 120 × 8 RHS

[p338] A = 4740 mm²

[p339] I_y = 3000 × 10⁴ mm⁴, I_z = 1360 × 10⁴ mm⁴

[p340] W_el,y = 300 × 10³ mm³, W_pl,y = 366 × 10³ mm³

[p341] W_el,z = 227 × 10³ mm³, W_pl,z = 265 × 10³ mm³

[p342] i_y = 79.5 mm, i_z = 53.6 mm

[p343] h = 200, b = 120, t = 8 mm

[p344] 

[p345] f_y = 690 N/mm² (t ≤ 16 mm)

[p346] 

[p347] Step 1: Cross-Section Classification

[p348] ε = √(235/690) = 0.583

[p349] 

[p350] Web (compression + bending): c/t = (200-3×8)/8 = 176/8 = 22.0

[p351] Class 1 (compression): 33ε = 19.2; 22.0 > 19.2

[p352] Class 2: 38ε = 22.2; 22.0 < 22.2 → Class 2  ✓

[p353] 

[p354] Flange: c/t = (120-3×8)/8 = 96/8 = 12.0

[p355] Class 1: 33ε = 19.2; 12.0 < 19.2 → Class 1  ✓

[p356] 

[p357] Overall: Class 2 — plastic section moduli may be used.

[p358] 

[p359] Step 2: Cross-Section Resistance

[p360] N_c,Rd = A × f_y/γ_M0 = 4740 × 690/10³ = 3270.6 kN

[p361] N_Ed/N_c,Rd = 1880/3270.6 = 0.575  ✓

[p362] 

[p363] M_y,Rd = W_pl,y × f_y/γ_M0 = 366×10³×690/10⁶ = 252.5 kNm

[p364] M_y,Ed/M_y,Rd = 36/252.5 = 0.143  ✓

[p365] 

[p366] Step 3: Flexural Buckling — y-y axis

[p367] λ₁ = 93.9ε = 93.9 × 0.583 = 54.7

[p368] λ_y = L_cr,y/i_y = 3600/79.5 = 45.3

[p369] λ̄_y = 45.3/54.7 = 0.828

[p370] 

[p371] Hot finished RHS: curve 'a', α = 0.21

[p372] Φ_y = 0.5[1+0.21(0.828-0.2)+0.828²]

[p373]     = 0.5[1+0.132+0.686] = 0.909

[p374] χ_y = 1/(0.909+√(0.909²-0.828²))

[p375]     = 1/(0.909+√(0.826-0.686))

[p376]     = 1/(0.909+√0.140) = 1/(0.909+0.374) = 0.780

[p377] 

[p378] Step 4: Flexural Buckling — z-z axis

[p379] λ_z = L_cr,z/i_z = 1800/53.6 = 33.6

[p380] λ̄_z = 33.6/54.7 = 0.614

[p381] 

[p382] Φ_z = 0.5[1+0.21(0.614-0.2)+0.614²]

[p383]     = 0.5[1+0.087+0.377] = 0.732

[p384] χ_z = 1/(0.732+√(0.732²-0.614²))

[p385]     = 1/(0.732+√(0.536-0.377))

[p386]     = 1/(0.732+√0.159) = 1/(0.732+0.399) = 0.884

[p387] 

[p388] Step 5: Interaction Factors (Clause 6.3.3, Method 2 — Annex B)

[p389] For combined axial compression + bending, Method 2 (Annex B, UK NA):

[p390] N_b,Rd,y = χ_y × A × f_y/γ_M1 = 0.780 × 3270.6 = 2551 kN

[p391] N_b,Rd,z = χ_z × A × f_y/γ_M1 = 0.884 × 3270.6 = 2891 kN

[p392] 

[p393] Moment diagram: equal end moments (ψ = +1)

[p394] C_my = 0.6 + 0.4ψ = 0.6 + 0.4(1.0) = 1.0 (but ≥ 0.4)

[p395] 

[p396] k_yy = C_my × (1 + (λ̄_y - 0.2) × N_Ed/N_b,Rd,y)

[p397]      ≤ C_my × (1 + 0.8 × N_Ed/N_b,Rd,y)

[p398] 

[p399] = 1.0 × (1 + (0.828-0.2) × 1880/2551)

[p400] = 1.0 × (1 + 0.628 × 0.737) = 1.0 × 1.463 = 1.463

[p401] Limit: 1.0 × (1 + 0.8×0.737) = 1.590

[p402] k_yy = min(1.463, 1.590) = 1.463

[p403] 

[p404] k_zy = 0.6 × k_yy = 0.6 × 1.463 = 0.878

[p405] 

[p406] Step 6: Interaction Checks

[p407] Equation 6.61 (y-y):

[p408] N_Ed/(χ_y×N_Rd) + k_yy × M_y,Ed/(χ_LT × M_y,Rd) ≤ 1.0

[p409] 

[p410] χ_LT = 1.0 (RHS not susceptible to LTB)

[p411] 

[p412] = 1880/2551 + 1.463 × 36/252.5

[p413] = 0.737 + 0.209 = 0.946  ✓

[p414] 

[p415] Equation 6.62 (z-z):

[p416] N_Ed/(χ_z×N_Rd) + k_zy × M_y,Ed/(χ_LT × M_y,Rd) ≤ 1.0

[p417] 

[p418] = 1880/2891 + 0.878 × 36/252.5

[p419] = 0.650 + 0.125 = 0.775  ✓

[p420] 

[p421] Summary

[p422] Check

[p423] Value

[p424] Limit

[p425] Unity

[p426] Classification

[p427] Class 2

[p428] -

[p429] OK

[p430] Section compression

[p431] 3270.6 kN

[p432] 1880 kN

[p433] 0.575

[p434] Buckling y-y (chi)

[p435] 2551 kN

[p436] 1880 kN

[p437] 0.737

[p438] Buckling z-z (chi)

[p439] 2891 kN

[p440] 1880 kN

[p441] 0.650

[p442] Interaction Eq. 6.61

[p443] -

[p444] ≤ 1.0

[p445] 0.946

[p446] Interaction Eq. 6.62

[p447] -

[p448] ≤ 1.0

[p449] 0.775

[p450] 

[p451] Conclusion

[p452] The 200 × 120 × 8 RHS (S690) truss top chord is ADEQUATE.

[p453] Governing check: Eq. 6.61 at 0.946 — tight but passing. The y-y axis buckling governs (lambda = 0.828, chi = 0.780) due to the 3600 mm buckling length. The 36 kNm end moments add 0.209 to the interaction. S690 steel allows this compact section to carry 1880 kN axial with an adequate margin.

[p454] 