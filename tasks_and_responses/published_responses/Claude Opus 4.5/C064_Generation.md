[p440] C064 — RHS Top Chord of Lattice Girder — 200×120×8 RHS, S690

[p441] 200x120x8 RHS, S690 hot finished

[p442] NEd = 1880 kN, M_end = 36 kNm, Lcr,y = 3600 mm, Lcr,z = 1800 mm

[p443] 1. Actions and Properties

[p444] 200x120x8 RHS, hot finished, S690

[p445] h = 200, b = 120, t = 8 mm

[p446] A = 4700 mm2

[p447] Iy = 2890 x 10^4 mm4, Iz = 1320 x 10^4 mm4

[p448] Wely = 289.0 cm3, Wply = 351.2 cm3

[p449] Welz = 220.0 cm3, Wplz = 255.5 cm3

[p450] iy = 78.4 mm, iz = 53.0 mm

[p451] It = 3340 x 10^4 mm4, Iw = 0

[p452] S690 (EN 10025-6): t = 8 <= 50 -> fy = 690 MPa, fu = 770 MPa

[p453] epsilon = sqrt(235/690) = 0.5836

[p454] Design effects:

[p455] NEd = 1880 kN (compression from truss analysis)

[p456] End moments: MA = MC = 36 kNm (hogging, equal)

[p457] Concentrated forces: FA = FB = FC = 80 kN

[p458] 1a. Local bending and shear

[p459] Chord A-C treated as simply supported for local effects.

[p460] FB = 80 kN at mid-span B (x = 1800mm from A).

[p461] Equal end moments: MA = MC = 36 kNm (hogging)

[p462] Reactions from FB: RA = RC = 80/2 = 40 kN

[p463] Moment at B:

[p464] M_B = -36 + 40 x 1.8 = -36 + 72 = +36 kNm (sagging)

[p465] Design moment: My,Ed = 36 kNm (equal magnitude at A, B, C)

[p466] Design shear: Vy,Ed = 40 kN (in each half-span)

[p467] Moment diagram: hogging 36 kNm at A, sagging 36 kNm at B,

[p468] hogging 36 kNm at C (anti-symmetric in each half-span).

[p469] NEd = 1880 kN, My,Ed = 36 kNm, Vy,Ed = 40 kN

[p470] 2. Classification

[p471] Classification under compression (conservative).

[p472] epsilon = sqrt(235/690) = 0.5836

[p473] Flange (shorter wall, b = 120):

[p474] c = b - 3t = 120 - 3x8 = 96 mm

[p475] c/t = 96 / 8 = 12.0

[p476] Class 1 limit: 33e = 33 x 0.5836 = 19.26

[p477] Class 2 limit: 38e = 38 x 0.5836 = 22.18

[p478] Class 3 limit: 42e = 42 x 0.5836 = 24.51

[p479] -> Class 1 flange

[p480] Web (longer wall, h = 200):

[p481] c = h - 3t = 200 - 3x8 = 176 mm

[p482] c/t = 176 / 8 = 22.0

[p483] -> Class 2 web

[p484] Section is Class 2 under compression

[p485] 3. Cross-Section Interaction

[p486] 3a. Shear and shear buckling

[p487] Shear area: Av = A x h/(b+h) = 4700 x 200/320 = 2937.5 mm2

[p488] Vpl,Rd = 2937.5 x 690/sqrt(3) / 1000 = 1170.2 kN

[p489] VEd = 40 kN (3.4%) -> OK

[p490] Shear buckling: hw/t = 184/8 = 23.0 vs 72e/eta = 42.0

[p491] -> Not required

[p492] VEd = 40 vs 0.5Vpl,Rd = 585.1 -> Low shear

[p493] 3b. Combined bending and axial compression

[p494] Nc,Rd = A x fy / gM0 = 4700 x 690 / 1000 = 3243.0 kN

[p495] n = NEd/Nc,Rd = 1880/3243.0 = 0.5797

[p496] Mc,y,Rd = Wpl,y x fy / gM0 = 351.2 x 690 / 10^6 = 242.33 kNm

[p497] Reduced moment (6.2.9.1(5) for RHS):

[p498] aw = (A - 2bt)/A = (4700 - 2x120x8)/4700 = 0.5915

[p499] MN,y,Rd = Mc,y,Rd x (1-n)/(1-0.5aw)

[p500] = 242.33 x (1-0.5797)/(1-0.5x0.5915)

[p501] = 242.33 x 0.4203/0.7043 = 144.62 kNm

[p502] My,Ed = 36 kNm (24.9%) -> OK

[p503] Cross-section interaction: 24.9%

[p504] 4. Flexural Buckling Factors

[p505] 4a. About y-y axis (Lcr,y = 3600 mm)

[p506] lambda_y = Lcr,y / iy = 3600 / 78.4 = 45.92

[p507] lambda_1 = pi x sqrt(E/fy) = pi x sqrt(210000/690) = 54.81

[p508] lambda_bar_y = 45.92 / 54.81 = 0.8378

[p509] Table 6.2: Hot finished RHS -> curve a (alpha = 0.21)

[p510] Phi_y = 0.5[1 + 0.21(0.8378 - 0.2) + 0.8378^2] = 0.9179

[p511] chi_y = 1/(0.9179 + sqrt(0.8426 - 0.7019)) = 0.7734

[p512] Nb,y,Rd = chi_y x A x fy / gM1 = 0.7734 x 4700 x 690 / 1000 = 2508.1 kN

[p513] 4b. About z-z axis (Lcr,z = 1800 mm)

[p514] lambda_z = Lcr,z / iz = 1800 / 53.0 = 33.96

[p515] lambda_bar_z = 33.96 / 54.81 = 0.6197

[p516] Phi_z = 0.5[1 + 0.21(0.6197 - 0.2) + 0.6197^2] = 0.7361

[p517] chi_z = 0.8824

[p518] Nb,z,Rd = chi_z x A x fy / gM1 = 0.8824 x 4700 x 690 / 1000 = 2861.6 kN

[p519] chi_y = 0.7734 (Nb,y = 2508.1 kN), chi_z = 0.8824 (Nb,z = 2861.6 kN)

[p520] 5. Member Interaction

[p521] 5a. LTB susceptibility

[p522] Closed RHS section: Iw = 0, It very large.

[p523] Between lateral restraints: L = 1800 mm

[p524] Mcr = pi/L x sqrt(E*Iz*G*It) = pi/1800 x 2.738e+12 = 4779.6 kNm

[p525] lambda_LT = sqrt(Wpl x fy / Mcr) = 0.2252

[p526] lambda_LT = 0.2252 <= 0.4 -> LTB can be neglected

[p527] 5b. Interaction factors

[p528] Moment ratio about y-y (span A-B):

[p529] MA = -36 kNm (hogging), MB = +36 kNm (sagging)

[p530] psi = -36/36 = -1.0 (anti-symmetric)

[p531] Table B.3: Cmy = max(0.6 + 0.4 x psi, 0.4) = max(0.6 + 0.4x(-1), 0.4) = max(0.2, 0.4) = 0.4

[p532] Table B.1: kyy = Cmy x (1 + (lam_y - 0.2) x NEd/(chi_y x NRk/gM1))

[p533] NRk = A x fy = 4700 x 690 / 1000 = 3243.0 kN

[p534] kyy = 0.4 x (1 + (0.8378 - 0.2) x 1880 / (0.7734 x 3243.0))

[p535] = 0.4 x (1 + 0.4781) = 0.5912

[p536] kyy,max = 0.4 x (1 + 0.8 x 1880 / (0.7734 x 3243.0)) = 0.6399

[p537] kyy = min(0.5912, 0.6399) = 0.5912

[p538] kzy = 0.6 x kyy = 0.6 x 0.5912 = 0.3547 (Table B.2)

[p539] 5c. Interaction expressions (6.3.3, equations 6.61 and 6.62)

[p540] No z-z moments (Mz,Ed = 0), so only y-y bending terms matter.

[p541] Expression 6.61:

[p542] NEd/(chi_y x NRk/gM1) + kyy x My,Ed/(chi_LT x My,Rk/gM1)

[p543] = 1880/(0.7734 x 3243.0) + 0.5912 x 36/(1.0000 x 242.33)

[p544] = 0.7496 + 0.0878 = 0.8374

[p545] -> OK

[p546] Expression 6.62:

[p547] NEd/(chi_z x NRk/gM1) + kzy x My,Ed/(chi_LT x My,Rk/gM1)

[p548] = 1880/(0.8824 x 3243.0) + 0.3547 x 36/(1.0000 x 242.33)

[p549] = 0.6570 + 0.0527 = 0.7097

[p550] -> OK

[p551] Expr 6.61 = 0.8374, Expr 6.62 = 0.7097

[p552] 6. Summary and Conclusion

[p553] Summary Table

[p554] Check                                    Capacity        Util    Status

[p555] Classification                            Class 2          --        OK

[p556] Shear                                   1170.2 kN        3.4%        OK

[p557] Cross-section N+M                              --       24.9%        OK

[p558] Buckling y-y                            2508.1 kN       75.0%        OK

[p559] Buckling z-z                            2861.6 kN       65.7%        OK

[p560] LTB                                            --  negligible        OK

[p561] Interaction 6.61                              1.0       83.7%        OK

[p562] Interaction 6.62                              1.0       71.0%        OK

[p563] Governing: Expression 7 at 83.7%

[p564] 200x120x8 RHS top chord in S690 is ADEQUATE.

[p565] References

[p566] BS EN 1993-1-1:2005, Table 5.2 -- Classification

[p567] BS EN 1993-1-1:2005, 6.2.4 -- Compression resistance

[p568] BS EN 1993-1-1:2005, 6.2.6 -- Shear resistance

[p569] BS EN 1993-1-1:2005, 6.2.9.1 -- Combined N+M cross-section

[p570] BS EN 1993-1-1:2005, 6.3.1 -- Flexural buckling

[p571] BS EN 1993-1-1:2005, 6.3.3 -- Member interaction (Method 2, Annex B)

[p572] BS EN 1993-1-1:2005, Table 6.2 -- Buckling curves

[p573] BS EN 1993-1-1:2005, Table B.1, B.2, B.3 -- Interaction factors

[p574] BS EN 1993-1-12:2007 -- Use of S690 steel

[p575] EN 10025-6 -- S690 material properties

[p576] UK NA to BS EN 1993-1-1 -- Partial factors

[p577] SCI P363 -- Steel section properties

[p578] 