[p384] Task 24 — C086: HEB 340 Column in Compression

[p385] 

[p386] Verification Route

[p387] Safety verification of an inner column of a braced multi-storey building. The column carries axial compression only (bending and shear neglected). Verified to BS EN 1993-1-1, Clause 6.2.4 (cross-section compression) and Clause 6.3.1 (flexural buckling).

[p388] 

[p389] Design Data

[p390] Parameter

[p391] Value

[p392] Section

[p393] HEB 340, S355

[p394] Column length

[p395] 4335 mm

[p396] L_cr,y = L_cr,z

[p397] 4335 mm (conservative)

[p398] N_Ed

[p399] 3326.0 kN

[p400] Bending moments

[p401] Neglected

[p402] 

[p403] Section Properties — HEB 340

[p404] Property

[p405] Value

[p406] h

[p407] 340 mm

[p408] b

[p409] 300 mm

[p410] t_w

[p411] 12.0 mm

[p412] t_f

[p413] 21.5 mm

[p414] r

[p415] 27 mm

[p416] A

[p417] 170.9 cm² = 17,090 mm²

[p418] I_y

[p419] 36,660 cm⁴

[p420] I_z

[p421] 9,690 cm⁴

[p422] i_y

[p423] 14.6 cm = 146 mm

[p424] i_z

[p425] 7.53 cm = 75.3 mm

[p426] S355 (16 < t_f = 21.5 ≤ 40 mm): f_y = 345 N/mm², f_u = 470 N/mm².

[p427] 

[p428] Check 1: Cross-Section Classification (Compression)

[p429] ε = √(235/345) = 0.825

[p430] 

[p431] Flange (outstand): c_f/t_f = (b/2 - t_w/2 - r)/t_f

[p432] = (150 - 6 - 27)/21.5 = 117/21.5 = 5.44

[p433] Class 1: 9ε = 7.43;  5.44 < 7.43  → Class 1

[p434] 

[p435] Web (internal, compression): c_w/t_w = (h-2t_f-2r)/t_w

[p436] = (340 - 43 - 54)/12 = 243/12 = 20.25

[p437] Class 1: 33ε = 27.2;  20.25 < 27.2  → Class 1

[p438] 

[p439] Classification: Class 1  ✓

[p440] 

[p441] Check 2: Cross-Section Compression Resistance

[p442] N_pl,Rd = A × f_y / γ_M0 = 17090 × 345 / 10³ = 5896 kN

[p443] Unity = 3326 / 5896 = 0.564  ✓

[p444] 

[p445] Check 3: Flexural Buckling Resistance

[p446] BS EN 1993-1-1, Clause 6.3.1:

[p447] λ̄_y = L_cr,y / (i_y × λ_1)

[p448] λ_1 = 93.9ε = 93.9 × 0.825 = 77.47

[p449] λ̄_y = 4335 / (146 × 77.47) ... wait,

[p450] 

[p451] λ̄_y = (L_cr/i_y) / λ_1 = (4335/146)/77.47 = 29.7/77.47 = 0.383

[p452] λ̄_z = (L_cr/i_z) / λ_1 = (4335/75.3)/77.47 = 57.6/77.47 = 0.743

[p453] 

[p454] Buckling curves (Table 6.2, BS EN 1993-1-1):

[p455] HEB 340: h/b = 340/300 = 1.13 ≤ 1.2, t_f = 21.5 ≤ 100 mm:

[p456] y-y axis: buckling curve b, α = 0.34

[p457] z-z axis: buckling curve c, α = 0.49

[p458] 

[p459] About y-y axis:

[p460] Φ_y = 0.5[1 + α(λ̄_y - 0.2) + λ̄_y²]

[p461]    = 0.5[1 + 0.34(0.383-0.2) + 0.383²]

[p462]    = 0.5[1 + 0.062 + 0.147] = 0.605

[p463] 

[p464] χ_y = 1/(Φ + √(Φ² - λ̄²))

[p465]    = 1/(0.605 + √(0.366 - 0.147))

[p466]    = 1/(0.605 + 0.468) = 0.932

[p467] 

[p468] About z-z axis (governing):

[p469] Φ_z = 0.5[1 + 0.49(0.743-0.2) + 0.743²]

[p470]    = 0.5[1 + 0.266 + 0.552] = 0.909

[p471] 

[p472] χ_z = 1/(0.909 + √(0.909² - 0.743²))

[p473]    = 1/(0.909 + √(0.826 - 0.552))

[p474]    = 1/(0.909 + 0.524) = 0.698

[p475] 

[p476] Buckling resistance:

[p477] N_b,Rd = min(χ_y, χ_z) × A × f_y / γ_M1

[p478]       = 0.698 × 17090 × 345 / 10³ = 4115 kN

[p479] 

[p480] Unity = N_Ed / N_b,Rd = 3326 / 4115 = 0.808  ✓

[p481] 

[p482] Summary

[p483] Check

[p484] Resistance (kN)

[p485] N_Ed (kN)

[p486] Unity

[p487] Cross-section

[p488] 5896

[p489] 3326

[p490] 0.564

[p491] Buckling y-y

[p492] 5495

[p493] 3326

[p494] 0.605

[p495] Buckling z-z

[p496] 4115

[p497] 3326

[p498] 0.808

[p499] 

[p500] Conclusion

[p501] The HEB 340 column is ADEQUATE.

[p502] Governing check: minor-axis flexural buckling at 0.808 utilisation. The z-z axis governs due to the lower radius of gyration (75.3 mm vs 146 mm) and the less favourable buckling curve c (α = 0.49). χ_z = 0.698, reducing the capacity from 5896 kN (cross-section) to 4115 kN (buckling). The column has adequate reserve for the 3326 kN design load.

[p503] 