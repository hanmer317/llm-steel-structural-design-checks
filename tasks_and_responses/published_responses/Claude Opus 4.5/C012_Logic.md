[p467] Task 29 — C012: UKC Column with Mid-Height Tie

[p468] 

[p469] Verification Route

[p470] Design verification of a column with a tie at mid-height providing restraint about the z-z axis. 305 × 305 × 97 UKC in S275 steel, L = 6000 mm, N_Ed = 2850 kN. Different buckling lengths for each axis: L_cr,y = 6000 mm (full height), L_cr,z = 3000 mm (half-height between tie and support).

[p471] 

[p472] Design Data

[p473] Parameter

[p474] Value

[p475] Section

[p476] 305 × 305 × 97 UKC, S275

[p477] Column length L

[p478] 6000 mm

[p479] Mid-height tie

[p480] z-z restraint + torsional

[p481] L_cr,y

[p482] 6000 mm (pin-pin)

[p483] L_cr,z

[p484] 3000 mm (pin-pin with tie)

[p485] N_Ed

[p486] 2850 kN

[p487] 

[p488] Section Properties — 305 × 305 × 97 UKC

[p489] Property

[p490] Value

[p491] h

[p492] 307.9 mm

[p493] b

[p494] 305.3 mm

[p495] t_w

[p496] 9.9 mm

[p497] t_f

[p498] 15.4 mm

[p499] r

[p500] 15.2 mm

[p501] A

[p502] 123 cm² = 12,300 mm²

[p503] I_y

[p504] 22,200 cm⁴

[p505] I_z

[p506] 7,310 cm⁴

[p507] i_y

[p508] 13.4 cm = 134 mm

[p509] i_z

[p510] 7.69 cm = 76.9 mm

[p511] S275 (t_f = 15.4 mm ≤ 16 mm): f_y = 275 N/mm².

[p512] 

[p513] Check 1: Cross-Section Classification (Compression)

[p514] ε = √(235/275) = 0.924

[p515] 

[p516] Flange: c_f/t_f = (305.3/2-9.9/2-15.2)/15.4

[p517] = (152.65-4.95-15.2)/15.4 = 132.5/15.4 = 8.60

[p518] Class 1: 9ε = 8.32;  Class 2: 10ε = 9.24

[p519] 8.60 < 9.24 → Class 2

[p520] 

[p521] Web: c_w/t_w = (307.9-2×15.4-2×15.2)/9.9

[p522] = 246.7/9.9 = 24.9

[p523] Class 1: 33ε = 30.5;  24.9 < 30.5 → Class 1

[p524] 

[p525] Overall: Class 2  ✓

[p526] 

[p527] Check 2: Cross-Section Compression

[p528] N_c,Rd = A × f_y / γ_M0 = 12300 × 275/10³ = 3383 kN

[p529] Unity = 2850/3383 = 0.843  ✓

[p530] 

[p531] Check 3: Flexural Buckling (Clause 6.3.1)

[p532] λ_1 = 93.9ε = 93.9 × 0.924 = 86.76

[p533] 

[p534] About y-y (L_cr = 6000 mm):

[p535] λ̄_y = (6000/134)/86.76 = 44.8/86.76 = 0.516

[p536] 

[p537] About z-z (L_cr = 3000 mm — tie at mid-height):

[p538] λ̄_z = (3000/76.9)/86.76 = 39.0/86.76 = 0.449

[p539] 

[p540] Buckling curves (Table 6.2):

[p541] 305 × 305 × 97 UKC: h/b = 307.9/305.3 = 1.009 ≤ 1.2, t_f = 15.4 ≤ 100 mm:

[p542] y-y axis: curve b (α = 0.34)

[p543] z-z axis: curve c (α = 0.49)

[p544] 

[p545] About y-y:

[p546] Φ_y = 0.5[1 + 0.34(0.516-0.2) + 0.516²]

[p547]    = 0.5[1 + 0.107 + 0.266] = 0.687

[p548] χ_y = 1/(0.687 + √(0.687²-0.516²))

[p549]    = 1/(0.687 + √(0.472-0.266))

[p550]    = 1/(0.687 + 0.454) = 0.877

[p551] 

[p552] About z-z:

[p553] Φ_z = 0.5[1 + 0.49(0.449-0.2) + 0.449²]

[p554]    = 0.5[1 + 0.122 + 0.202] = 0.662

[p555] χ_z = 1/(0.662 + √(0.662²-0.449²))

[p556]    = 1/(0.662 + √(0.438-0.202))

[p557]    = 1/(0.662 + 0.486) = 0.871

[p558] 

[p559] Buckling resistance (governing axis):

[p560] χ_min = min(0.877, 0.871) = 0.871 (z-z governs)

[p561] 

[p562] N_b,Rd = 0.871 × 12300 × 275/10³ = 2946 kN

[p563] 

[p564] Unity = 2850/2946 = 0.967  ✓

[p565] 

[p566] Summary

[p567] Check

[p568] Resistance (kN)

[p569] N_Ed (kN)

[p570] Unity

[p571] Cross-section

[p572] 3383

[p573] 2850

[p574] 0.843

[p575] Buckling y-y

[p576] 2967

[p577] 2850

[p578] 0.961

[p579] Buckling z-z

[p580] 2946

[p581] 2850

[p582] 0.967

[p583] 

[p584] Conclusion

[p585] The 305 × 305 × 97 UKC column is ADEQUATE.

[p586] Governing check: z-z flexural buckling at 0.967 utilisation. The mid-height tie halves the z-z buckling length from 6000 to 3000 mm, making the two axes nearly equally critical (0.961 vs 0.967). Without the tie, the z-z slenderness would be λ̄_z = 0.898 giving χ_z ≈ 0.670, and the column would fail. The tie is essential to the design.

[p587] 