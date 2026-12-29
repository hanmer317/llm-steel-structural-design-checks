[p205] Task 52 — C040: Unstiffened Column Base Plate

[p206] 

[p207] Verification Route

[p208] Verify a 600 × 600 × 50 mm base plate (S275) under a 305 × 305 × 118 UKC (S355). M24 grade 8.8 bolts, C30/37 concrete. Two load cases. BS EN 1993-1-8. Checks: bearing stress, tension T-stub, compression side, moment resistance.

[p209] 

[p210] Design Data

[p211] Parameter

[p212] Value

[p213] Column

[p214] 305 × 305 × 118 UKC, S355

[p215] Base plate

[p216] 600 × 600 × 50 mm, S275

[p217] Concrete

[p218] C30/37

[p219] Bolts

[p220] M24 grade 8.8, 26 mm holes

[p221] Bolt layout

[p222] 2 rows × 4 bolts, 450 mm apart

[p223] Sit. 1

[p224] M=350 kNm, N=-2000 kN (comp), V=75 kN

[p225] Sit. 2

[p226] M=350 kNm, N=-350 kN (comp), V=75 kN

[p227] 

[p228] Column Properties — 305 × 305 × 118 UKC

[p229] h = 314.5 mm, b = 307.4 mm

[p230] t_w = 12.0 mm, t_f = 18.7 mm

[p231] 

[p232] Step 1: Bearing Strength

[p233] f_cd = α_cc × f_ck / γ_c = 0.85 × 30/1.5 = 17.0 N/mm²

[p234] f_jd = f_cd = 17.0 N/mm² (given: conservative, no enhancement)

[p235] 

[p236] Step 2: Effective Width (Compression Side)

[p237] c = t_p × √(f_y/(3×f_jd×γ_M0))

[p238]   = 50 × √(275/(3×17.0×1.0))

[p239]   = 50 × √(275/51.0) = 50 × √5.392 = 50 × 2.322 = 116.1 mm

[p240] 

[p241] Effective area under compression flange:

[p242] b_eff = min(b_f + 2c, b_plate) = min(307.4+232.2, 600)

[p243]       = min(539.6, 600) = 539.6 mm

[p244] l_eff = t_f + 2c = 18.7 + 232.2 = 250.9 mm

[p245] 

[p246] A_eff,comp = b_eff × l_eff = 539.6 × 250.9 = 135,386 mm²

[p247] F_c,Rd = A_eff × f_jd = 135,386 × 17.0/10³ = 2301.6 kN

[p248] 

[p249] Step 3: Tension Side — Bolt Resistance

[p250] M24 grade 8.8: f_ub = 800 N/mm², A_s = 353 mm²

[p251] 

[p252] F_t,Rd per bolt = k₂ × f_ub × A_s / γ_M2

[p253] = 0.9 × 800 × 353/(1.25×10³) = 203.3 kN

[p254] 

[p255] 4 bolts on tension side: F_t,Rd(total) = 4 × 203.3 = 813.2 kN

[p256] 

[p257] Step 4: T-Stub Resistance (Tension Side)

[p258] m_x = m = 60 mm (given)

[p259] e_min = 75 mm (edge distance)

[p260] n = min(e, 1.25m) = min(75, 75) = 75 mm

[p261] 

[p262] Effective length of T-stub (per bolt):

[p263] Circular pattern: l_eff,cp = 2πm = 2π×60 = 376.8 mm

[p264] Non-circular: l_eff,nc = 4m+1.25e = 4×60+1.25×75 = 333.8 mm

[p265] 

[p266] For bolt row: l_eff = min(376.8, 333.8) = 333.8 mm (per bolt pair)

[p267] For 4 bolts: l_eff,total = 2 × 333.8 = 667.6 mm

[p268] 

[p269] Mode 1 (plate yielding): M_pl = 0.25 × l_eff × t_p² × f_y

[p270] = 0.25 × 667.6 × 50² × 275/10⁶ = 0.25 × 667.6 × 2500 × 275/10⁶

[p271] = 114,805,000/10⁶ = 114.8 kNm ... per side

[p272] 

[p273] F_T,1,Rd = 4 × M_pl,1 / m = 4 × 114.8×10⁶/(60×10³) = 7653 kN

[p274] 

[p275] Mode 2: F_T,2,Rd = (2M_pl + n×ΣF_t,Rd)/(m+n)

[p276] = (2×114.8×10⁶ + 75×813.2×10³)/(60+75)×10⁻³

[p277] = (229.6×10⁶ + 60.99×10⁶)/135×10⁻³

[p278] = 290.6×10⁶/135000 = 2152 kN

[p279] 

[p280] Mode 3: F_T,3,Rd = ΣF_t,Rd = 813.2 kN

[p281] 

[p282] F_T,Rd = min(7653, 2152, 813.2) = 813.2 kN (Mode 3 governs)

[p283] 

[p284] Step 5: Moment Resistance

[p285] Lever arm model: tension through bolt line, compression through flange centroid.

[p286] z = distance between bolt line and compression flange centroid

[p287] Bolt line: at 450/2 = 225 mm from centre

[p288] Comp. flange centroid: at h/2 - t_f/2 = 314.5/2-9.35 = 147.9 mm

[p289] 

[p290] For moment about compression flange centroid:

[p291] z = 225 + 147.9 = 372.9 mm

[p292] 

[p293] Wait — the bolt rows are 450 mm apart, symmetric about column.

[p294] Tension bolt row is at 225 mm from column centre.

[p295] Compression resultant through compression flange: at h/2-t_f/2 =

[p296] 314.5/2-18.7/2 = 157.25-9.35 = 147.9 mm from centre.

[p297] z = 225 + 147.9 = 372.9 mm

[p298] 

[p299] Situation 1: M = 350 kNm, N = -2000 kN

[p300] Large compression + moment → all compression, no tension in bolts.

[p301] e = M/N = 350/2000 = 0.175 m = 175 mm

[p302] e < h/6 = 314.5/6 = 52.4 mm → No, 175 > 52.4

[p303] 

[p304] Actually e > d/6 means compression not uniformly distributed.

[p305] Column depth d = 314.5 mm. e = 175 mm > d/2 = 157 mm.

[p306] So the eccentricity puts the load outside the kern → tension side.

[p307] 

[p308] But N = 2000 kN compression is very large.

[p309] Check: M/N = 350/2000 = 0.175 m

[p310] Lever arm (bolt to comp. flange) = 0.373 m

[p311] 

[p312] T = (M - N×z_c)/z_bolt = (350 - 2000×0.148)/0.373

[p313] = (350 - 296)/0.373 = 54/0.373 = 144.8 kN (tension)

[p314] 

[p315] C = N + T = 2000 + 144.8 = 2144.8 kN

[p316] 

[p317] Check T ≤ F_T,Rd: 144.8 ≤ 813.2  ✓

[p318] Check C ≤ F_c,Rd: 2144.8 ≤ 2301.6  ✓

[p319] 

[p320] M_Rd(Sit.1) > 350 kNm  ✓

[p321] 

[p322] Situation 2: M = 350 kNm, N = -350 kN

[p323] Lower compression + same moment → higher bolt tension.

[p324] T = (M - N×z_c)/z_bolt = (350 - 350×0.148)/0.373

[p325]   = (350 - 51.8)/0.373 = 298.2/0.373 = 799.5 kN

[p326] 

[p327] C = N + T = 350 + 799.5 = 1149.5 kN

[p328] 

[p329] Check T ≤ F_T,Rd: 799.5 ≤ 813.2  ✓  (tight, 0.983)

[p330] Check C ≤ F_c,Rd: 1149.5 ≤ 2301.6  ✓

[p331] 

[p332] M_Rd(Sit.2) > 350 kNm  ✓  (just adequate)

[p333] 

[p334] Step 6: Weld Verification (Tension Flange)

[p335] 12 mm leg fillet weld to tension flange:

[p336] a = 0.7 × 12 = 8.4 mm (throat)

[p337] 

[p338] Weld length (both sides of flange): L_w = 2 × 307.4 = 614.8 mm

[p339] 

[p340] F_w,Rd = a × L_w × f_w / (√3 × β_w × γ_M2)

[p341] f_u = 510 N/mm² (S355 column), β_w = 0.9

[p342] = 8.4 × 614.8 × 510/(1.732 × 0.9 × 1.25 × 10³)

[p343] = 2,634,062/1948.5 = 1351.9 kN

[p344] 

[p345] Sit. 2 tension = 799.5 kN ≤ 1351.9  ✓

[p346] 

[p347] Summary

[p348] Check

[p349] Sit. 1

[p350] Sit. 2

[p351] Limit

[p352] Bolt tension T (kN)

[p353] 144.8

[p354] 799.5

[p355] 813.2

[p356] Compression C (kN)

[p357] 2144.8

[p358] 1149.5

[p359] 2301.6

[p360] Weld capacity (kN)

[p361] -

[p362] 1351.9

[p363] OK

[p364] Status

[p365] OK

[p366] OK (tight)

[p367] 

[p368] 

[p369] Conclusion

[p370] The unstiffened base plate is ADEQUATE for both situations.

[p371] Situation 2 governs: the lower compression (350 kN) with the same moment (350 kNm) produces near-maximum bolt tension (799.5 kN vs 813.2 kN capacity = 0.983). Situation 1 has large compression (2000 kN) so bolt tension is only 144.8 kN. The 50 mm plate is adequate for T-stub bending (Mode 3 bolt tension governs). The 12 mm fillet weld provides 1352 kN capacity, sufficient for the maximum tension.

[p372] 