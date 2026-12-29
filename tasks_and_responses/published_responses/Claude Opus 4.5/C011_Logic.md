[p349] Task 28 — C011: UKC Column in Compression (S355)

[p350] 

[p351] Verification Route

[p352] Design verification of a pin-ended column under pure axial compression. 356 × 368 × 129 UKC in S355 steel, L = 6000 mm, no intermediate restraint. Checks: classification, cross-section compression, and flexural buckling to BS EN 1993-1-1, Clause 6.3.1.

[p353] 

[p354] Design Data

[p355] Parameter

[p356] Value

[p357] Section

[p358] 356 × 368 × 129 UKC, S355

[p359] Length

[p360] 6000 mm (pin-ended both axes)

[p361] N_Ed

[p362] 3500 kN

[p363] Intermediate restraint

[p364] None

[p365] 

[p366] Section Properties — 356 × 368 × 129 UKC

[p367] Property

[p368] Value

[p369] h

[p370] 355.6 mm

[p371] b

[p372] 368.6 mm

[p373] t_w

[p374] 10.4 mm

[p375] t_f

[p376] 17.5 mm

[p377] r

[p378] 15.2 mm

[p379] A

[p380] 164 cm² = 16,400 mm²

[p381] I_y

[p382] 40,200 cm⁴

[p383] I_z

[p384] 14,600 cm⁴

[p385] i_y

[p386] 15.6 cm = 156 mm

[p387] i_z

[p388] 9.43 cm = 94.3 mm

[p389] S355 (t_f = 17.5 mm, 16 < t ≤ 40 mm): f_y = 345 N/mm².

[p390] 

[p391] Check 1: Cross-Section Classification (Compression)

[p392] ε = √(235/345) = 0.825

[p393] 

[p394] Flange: c_f/t_f = (368.6/2 - 10.4/2 - 15.2)/17.5

[p395] = (184.3 - 5.2 - 15.2)/17.5 = 163.9/17.5 = 9.37

[p396] Class 1: 9ε = 7.43;  Class 2: 10ε = 8.25;

[p397] Class 3: 14ε = 11.55;  9.37 < 11.55 → Class 3

[p398] 

[p399] Web: c_w/t_w = (355.6-2×17.5-2×15.2)/10.4

[p400] = 290.2/10.4 = 27.9

[p401] Class 1: 33ε = 27.2;  Class 2: 38ε = 31.35

[p402] 27.9 < 31.35 → Class 2 for web

[p403] 

[p404] Overall: Class 3 (governed by flanges)

[p405] 

[p406] Check 2: Cross-Section Compression (Clause 6.2.4)

[p407] N_c,Rd = A × f_y / γ_M0 = 16400 × 345/10³ = 5658 kN

[p408] Unity = 3500/5658 = 0.619  ✓

[p409] 

[p410] Check 3: Flexural Buckling (Clause 6.3.1)

[p411] L_cr = 6000 mm (pinned-pinned, both axes)

[p412] 

[p413] λ̄_y = (L_cr/i_y) / λ_1

[p414] λ_1 = 93.9ε = 93.9 × 0.825 = 77.47

[p415] λ̄_y = (6000/156)/77.47 = 38.5/77.47 = 0.497

[p416] 

[p417] λ̄_z = (L_cr/i_z) / λ_1 = (6000/94.3)/77.47

[p418]    = 63.6/77.47 = 0.821

[p419] 

[p420] Buckling curves (Table 6.2):

[p421] 356 × 368 × 129 UKC: h/b = 355.6/368.6 = 0.965 ≤ 1.2, t_f = 17.5 ≤ 100 mm:

[p422] y-y axis: curve b (α = 0.34)

[p423] z-z axis: curve c (α = 0.49)

[p424] 

[p425] About y-y:

[p426] Φ_y = 0.5[1 + 0.34(0.497-0.2) + 0.497²]

[p427]    = 0.5[1 + 0.101 + 0.247] = 0.674

[p428] χ_y = 1/(0.674 + √(0.674²-0.497²))

[p429]    = 1/(0.674 + √(0.454-0.247))

[p430]    = 1/(0.674 + 0.455) = 0.886

[p431] 

[p432] About z-z (governing):

[p433] Φ_z = 0.5[1 + 0.49(0.821-0.2) + 0.821²]

[p434]    = 0.5[1 + 0.304 + 0.674] = 0.989

[p435] χ_z = 1/(0.989 + √(0.989²-0.821²))

[p436]    = 1/(0.989 + √(0.978-0.674))

[p437]    = 1/(0.989 + 0.551) = 0.650

[p438] 

[p439] Buckling resistance:

[p440] N_b,Rd = min(χ_y, χ_z) × A × f_y / γ_M1

[p441]       = 0.650 × 16400 × 345/10³ = 3677 kN

[p442] 

[p443] Unity = 3500/3677 = 0.952  ✓

[p444] 

[p445] Summary

[p446] Check

[p447] Resistance (kN)

[p448] N_Ed (kN)

[p449] Unity

[p450] Cross-section

[p451] 5658

[p452] 3500

[p453] 0.619

[p454] Buckling y-y

[p455] 5013

[p456] 3500

[p457] 0.698

[p458] Buckling z-z

[p459] 3677

[p460] 3500

[p461] 0.952

[p462] 

[p463] Conclusion

[p464] The 356 × 368 × 129 UKC column is ADEQUATE.

[p465] Governing check: minor-axis flexural buckling at 0.952 utilisation. The 6000 mm unrestrained length produces a slenderness of λ̄_z = 0.821, giving χ_z = 0.650 on curve c. The column is highly utilised but within limits. The flanges are Class 3, so the full area A is used (not A_eff). The section is slightly unusual in that h/b < 1, which is typical of broad UC sections.

[p466] 