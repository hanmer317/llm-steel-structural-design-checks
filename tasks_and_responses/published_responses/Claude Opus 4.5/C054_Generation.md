[p152] C054 — RHS Edge Beam with Torsion — 250×150×8 RHS, S355

[p153] 250x150x8.0 RHS, S355 hot finished | Span = 6m

[p154] 1. Actions and Effects

[p155] Permanent loads (no variable actions):

[p156] g1 = 4.8 kN/m (brickwork, eccentric at 172 mm)

[p157] g2 = 3.0 kN/m (blockwork, centred)

[p158] g3 = 0.47 kN/m (self-weight)

[p159] Total permanent = 8.27 kN/m

[p160] ULS combination 6.10b (permanent only):

[p161] qEd = 1.35 x 8.27 = 11.16 kN/m

[p162] MEd = 11.16 x 6^2 / 8 = 50.24 kNm

[p163] VEd = 11.16 x 6 / 2 = 33.49 kN

[p164] Torsion from eccentric brickwork:

[p165] Torque per unit length = 1.35 x g1 x ecc

[p166] = 1.35 x 4.8 x 172 / 1000 = 1.1146 kNm/m

[p167] T_Ed (at support) = 1.1146 x 6.0 / 2 = 3.34 kNm

[p168] MEd = 50.24 kNm, VEd = 33.49 kN, TEd = 3.34 kNm

[p169] 2. Properties and Classification

[p170] 250x150x8.0 RHS, hot finished, S355

[p171] h = 250, b = 150, t = 8 mm

[p172] A = 5970 mm2

[p173] Iy = 3870 x 10^4 mm4, Iz = 1780 x 10^4 mm4

[p174] Wel,y = 309.6 cm3, Wpl,y = 373.4 cm3

[p175] It = 4490 x 10^4 mm4

[p176] Iw = 0 (closed section)

[p177] S355: t = 8 mm <= 16 -> fy = 355 MPa

[p178] epsilon = sqrt(235/355) = 0.8136

[p179] Classification (Table 5.2, hot finished):

[p180] Flange: c = b - 3t = 150 - 3x8 = 126 mm, c/t = 15.8

[p181] Web:    c = h - 3t = 250 - 3x8 = 226 mm, c/t = 28.2

[p182] Flange in compression (bending): Class 1 limit = 33e = 26.8

[p183] c/t = 15.8 vs 26.8 -> Class 1

[p184] Web in bending: Class 1 limit = 72e = 58.6

[p185] c/t = 28.2 vs 58.6 -> Class 1

[p186] Section is Class 1

[p187] 3. Shear and Torsion

[p188] 3a. Shear resistance

[p189] Shear area (6.2.6(3)(h)): Av = A x h/(b+h) = 5970 x 250/400 = 3731.2 mm2

[p190] Vpl,Rd = Av x fy/sqrt(3) / gM0 = 3731.2 x 205.0 / 1000 = 764.8 kN

[p191] VEd = 33.49 kN (4.4%) -> OK

[p192] Shear buckling (EN 1993-1-5, 5.1):

[p193] hw/tw = 234/8 = 29.2 vs 72e/eta = 72x0.8136/1.0 = 58.6

[p194] -> Shear buckling need not be considered

[p195] 3b. Torsion resistance

[p196] For closed RHS, St Venant torsion only (no warping torsion).

[p197] Shear stress from torsion: tau_t = T / (2 x Ah x t)

[p198] Ah = (h-t)(b-t) = (250-8)(150-8) = 34364 mm2

[p199] tau_t = 3.34 x 10^6 / (2 x 34364 x 8) = 6.08 MPa

[p200] T_Rd = 2 x Ah x t x (fy/sqrt(3)) / gM0

[p201] = 2 x 34364 x 8 x 205.0 / 10^6 = 112.69 kNm

[p202] TEd = 3.34 kNm (3.0%) -> OK

[p203] 3c. Shear-torsion interaction

[p204] BS EN 1993-1-1, 6.2.7(9): VEd / Vpl,T,Rd <= 1.0

[p205] tau_t,Ed = 6.08 MPa

[p206] fy / (sqrt(3) x gM0) = 205.0 MPa

[p207] 1 - tau_t,Ed / (fy/sqrt(3)/gM0) = 1 - 6.08/205.0 = 0.9703

[p208] Vpl,T,Rd = Vpl,Rd x (1 - tau_t/(fy/sqrt(3)))

[p209] = 764.8 x 0.9703 = 742.1 kN

[p210] VEd = 33.49 kN <= 742.1 kN (4.5%) -> OK

[p211] Shear + torsion interaction: 4.5%

[p212] 4. Bending Interaction

[p213] Low shear check: VEd = 33.49 vs 0.5 x Vpl,T,Rd = 371.0 kN

[p214] -> Low shear

[p215] No reduction for shear-torsion on bending (6.2.8(2))

[p216] Effect of torsion on bending (von Mises):

[p217] sigma_max = sqrt(fy^2 - 3 x tau_t^2)

[p218] = sqrt(355^2 - 3 x 6.08^2)

[p219] = sqrt(126025 - 110.9) = 354.8 MPa

[p220] Reduced bending resistance:

[p221] Mc,Rd,red = Wpl,y x fy,red / gM0 = 373.4 x 10^3 x 354.8 / 10^6 = 132.50 kNm

[p222] (Unreduced: Mc,Rd = 132.56 kNm)

[p223] MEd = 50.24 kNm <= 132.50 kNm (37.9%) -> OK

[p224] Bending with torsion: 37.9%

[p225] 5. Lateral Torsional Buckling

[p226] Closed RHS section: Iw = 0, It = 4490 x 10^4 mm4

[p227] Mcr = C1 x pi/(kL) x sqrt(E*Iz*G*It)

[p228] = 1.0 x pi/6000 x sqrt(3.738e+12 x 3.637e+12)

[p229] = 1930.6 kNm

[p230] lambda_LT = sqrt(Wpl x fy / Mcr)

[p231] = sqrt(373400.0 x 355 / 1.931e+09)

[p232] = 0.2620

[p233] lambda_LT = 0.2620 <= 0.4 (UK NA limit)

[p234] -> LTB effects may be neglected (6.3.2.2(4))

[p235] LTB: lambda_LT = 0.2620 -> negligible

[p236] 6. Serviceability Twist

[p237] Unfactored permanent torque per unit length:

[p238] t_k = g1 x ecc = 4.8 x 172 / 1000 = 0.826 kNm/m

[p239] T_k (at support) = 0.826 x 6.0 / 2 = 2.48 kNm

[p240] For St Venant torsion (closed section, twist-restrained ends):

[p241] phi_max = t x L^2 / (8 x G x It)

[p242] t = g1 x ecc = 4.8 x 172 = 825.6 N.mm/mm

[p243] phi_max = 825.6 x 6000^2 / (8 x 81000 x 44900000)

[p244] = 2.972e+10 / 2.910e+13

[p245] = 0.001022 rad = 0.0585 deg

[p246] Engineering interpretation:

[p247] The maximum twist of 0.0585 degrees at mid-span is very small.

[p248] This confirms the RHS section is excellent at resisting torsion

[p249] due to its high torsional stiffness (It = 4490 cm4).

[p250] Torsional end restraint: the connections must prevent twisting

[p251] at the supports. Friction grip connections (or similar) with

[p252] bolts near the RHS corners provide this restraint.

[p253] SLS twist: phi_max = 0.0585 deg (0.001022 rad)

[p254] 7. Summary and Conclusion

[p255] Summary Table

[p256] Check                                    Capacity        Util    Status

[p257] Classification                            Class 1          --        OK

[p258] Shear                                    764.8 kN        4.4%        OK

[p259] Torsion                                112.69 kNm        3.0%        OK

[p260] Shear+torsion interaction                742.1 kN        4.5%        OK

[p261] Bending (with torsion reduction)       132.50 kNm       37.9%        OK

[p262] LTB                                            --  negligible        OK

[p263] SLS twist                              0.0585 deg          --        OK

[p264] Governing: Bending with torsion at 37.9%

[p265] 250x150x8.0 RHS edge beam is ADEQUATE.

[p266] References

[p267] BS EN 1993-1-1:2005, Table 5.2 -- Classification

[p268] BS EN 1993-1-1:2005, 6.2.6 -- Shear resistance

[p269] BS EN 1993-1-1:2005, 6.2.7 -- Torsion resistance

[p270] BS EN 1993-1-1:2005, 6.2.7(9) -- Shear-torsion interaction

[p271] BS EN 1993-1-1:2005, 6.2.8 -- Bending and shear

[p272] BS EN 1993-1-1:2005, 6.3.2.2(4) -- LTB slenderness limit

[p273] BS EN 1990, Expression 6.10b -- ULS combination

[p274] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p275] SCI P363 -- Steel section properties

[p276] SCI P385 -- Design of Steel Beams in Torsion

[p277] 