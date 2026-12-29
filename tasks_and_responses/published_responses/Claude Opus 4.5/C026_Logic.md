[p210] Task 7 — C026: Column Splice with Net Tension

[p211] 

[p212] Verification Route

[p213] Column splice (bearing type, with net flange tension) checked to BS EN 1993-1-8 and SCI guidance. Compression transferred by direct bearing. Flange cover plates must resist net tension that develops under the critical load combination (minimum favourable axial compression with full moment). Shear by friction as for C025.

[p214] 

[p215] Design Data

[p216] Parameter

[p217] Value

[p218] Upper column

[p219] 254 × 253 × 73 UKC, S355

[p220] Lower column

[p221] 305 × 305 × 118 UKC, S355

[p222] N_Ed,G (permanent)

[p223] 760 kN

[p224] N_Ed (total)

[p225] 1630 kN

[p226] M_y,Ed

[p227] 110 kNm

[p228] V_Ed

[p229] 60 kN

[p230] Splice details

[p231] As C025 (inherited)

[p232] Bolts

[p233] M20, Grade 8.8, S275 fittings

[p234] 

[p235] Section Properties

[p236] Upper column: 254 × 253 × 73 UKC — as C025.

[p237] h = 254.1 mm, b = 254.6 mm, t_w = 8.6 mm, t_f = 14.2 mm, A = 93.1 cm² = 9310 mm².

[p238] 

[p239] Check 1: Flange Force Distribution

[p240] Lever arm:

[p241] h_s = h - t_f = 254.1 - 14.2 = 239.9 mm

[p242] 

[p243] Moment-induced flange force:

[p244] F_M = M_y,Ed / h_s = 110 × 10³ / 239.9 = 458.5 kN

[p245] 

[p246] Case 1: Total design actions (N_Ed = 1630 kN, M_y,Ed = 110 kNm)

[p247] Compression flange: N_Ed/2 + F_M = 815 + 458.5 = 1273.5 kN  (comp.)

[p248] Tension flange:     N_Ed/2 - F_M = 815 - 458.5 = 356.5 kN   (comp.)

[p249] Both flanges in compression — bearing transfers all forces.

[p250] 

[p251] Case 2: Minimum axial with full moment (N_Ed,G = 760 kN, M_y,Ed = 110 kNm)

[p252] Engineering interpretation: The permanent axial compression (favourable, resisting the moment) is used to find the worst-case net tension in the flange cover plate.

[p253] Compression flange: N_Ed,G/2 + F_M = 380 + 458.5 = 838.5 kN   (comp.)

[p254] Tension flange:     N_Ed,G/2 - F_M = 380 - 458.5 = -78.5 kN  (TENSION)

[p255] 

[p256] Net tension of 78.5 kN develops in the tension flange cover plate under the critical load combination.

[p257] 

[p258] Check 2: Cover Plate Design Force

[p259] The tension flange cover plate must resist the net tension:

[p260] F_f,Ed = F_M - N_Ed,G/2 = 458.5 - 380 = 78.5 kN

[p261] This exceeds the minimum holding-together force of 25% × N_Ed,G/2 = 95.0 kN.

[p262] Adopt F_f,Ed = max(78.5, 95.0) = 95.0 kN for the cover plate design.

[p263] 

[p264] Check 3: Bolt Shear — Tension Flange Cover Plate

[p265] 4 bolts on one side of splice, single shear (BS EN 1993-1-8, Table 3.4):

[p266] F_v,Rd = α_v × f_ub × A_s / γ_M2

[p267]       = 0.6 × 800 × 245 / 1.25 = 94.1 kN per bolt

[p268] 

[p269] 4 bolts: F_v,Rd = 4 × 94.1 = 376.3 kN

[p270] Unity = 95.0 / 376.3 = 0.252  ✓

[p271] 

[p272] Check 4: Bolt Bearing — Cover Plate

[p273] As C025, cover plate t = 12 mm, S275 (f_u = 410 N/mm²):

[p274] End bolt: F_b,Rd = 119.3 kN   (α_b = 0.606, e_1 = 40 mm)

[p275] Inner bolt: F_b,Rd = 196.8 kN (α_b = 1.0, p_1 = 160 mm)

[p276] 

[p277] Total: 2 × 119.3 + 2 × 196.8 = 632.2 kN

[p278] Unity = 95.0 / 632.2 = 0.150  ✓

[p279] 

[p280] Check 5: Cover Plate Net and Gross Section

[p281] A_net = (250 - 2×22) × 12 = 2472 mm²

[p282] N_u,Rd = 0.9 × 2472 × 410 / 1.25 = 729.6 kN

[p283] Unity = 95.0 / 729.6 = 0.130  ✓

[p284] 

[p285] A_g = 250 × 12 = 3000 mm²

[p286] N_pl,Rd = 3000 × 275 / 1.0 = 825.0 kN

[p287] Unity = 95.0 / 825.0 = 0.115  ✓

[p288] 

[p289] Check 6: Compression Flange Cover Plate

[p290] Under the total design actions, the compression flange cover plate resists the moment-induced compression force:

[p291] F_f,Ed,comp = F_M = 458.5 kN  (through bearing, cover plate

[p292]              provides restraint only — not critically loaded

[p293]              for compression transfer in a bearing splice)

[p294] The compression is transferred by direct bearing. The cover plate on the compression side provides positional restraint and is not governed by force transfer.

[p295] 

[p296] Check 7: Shear Resistance by Friction

[p297] Per problem statement, shear is resisted by friction across the bearing surfaces.

[p298] Minimum friction resistance (μ = 0.3, slip factor for

[p299]   prepared steel surfaces):

[p300] F_friction = μ × N_Ed,G = 0.3 × 760 = 228 kN

[p301] V_Ed = 60 kN

[p302] Unity = 60 / 228 = 0.263  ✓

[p303] Even under the minimum axial compression, friction capacity greatly exceeds the applied shear.

[p304] 

[p305] Check 8: Direct Bearing

[p306] σ_bearing = N_Ed / A = 1630 × 10³ / 9310 = 175.1 N/mm²

[p307] f_y = 355 N/mm²

[p308] Unity = 175.1 / 355 = 0.493  ✓

[p309] 

[p310] Summary of Results

[p311] Check

[p312] Capacity

[p313] Applied

[p314] Unity

[p315] Net tension in cover plate

[p316] —

[p317] 78.5 kN

[p318] —

[p319] Bolt shear (4 bolts)

[p320] 376.3 kN

[p321] 95.0 kN

[p322] 0.252

[p323] Bolt bearing

[p324] 632.2 kN

[p325] 95.0 kN

[p326] 0.150

[p327] Cover plate net section

[p328] 729.6 kN

[p329] 95.0 kN

[p330] 0.130

[p331] Cover plate gross section

[p332] 825.0 kN

[p333] 95.0 kN

[p334] 0.115

[p335] Friction (shear)

[p336] 228 kN

[p337] 60 kN

[p338] 0.263

[p339] Direct bearing stress

[p340] 355 N/mm²

[p341] 175.1 N/mm²

[p342] 0.493

[p343] 

[p344] Conclusion

[p345] The column splice with net tension is ADEQUATE for the given design forces.

[p346] Under the critical load combination (permanent axial only with full moment), a net tension of 78.5 kN develops in the tension flange cover plate. The design force for the cover plate (95.0 kN, governed by the minimum positional restraint) is well within the bolt shear capacity (376.3 kN, unity 0.252). All other component checks are satisfactory. Shear is adequately resisted by friction (unity 0.263).

[p347] 