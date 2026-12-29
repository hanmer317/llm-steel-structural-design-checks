[p225] Task 13 — C033: CHS Column Base

[p226] 

[p227] Verification Route

[p228] CHS column base in compression with shear, checked to BS EN 1993-1-8 Clause 6.2.5 and SCI P398. For a CHS, the effective area is an annulus expanding c from both outer and inner tube surfaces. If the inner expansion from opposite walls meets (i.e. inner diameter < 2c), the void is filled.

[p229] 

[p230] Design Data

[p231] Parameter

[p232] Value

[p233] Column

[p234] 273 × 10 CHS (S355 assumed)

[p235] Base plate

[p236] 400 × 400 × 20 mm, S275

[p237] N_Ed

[p238] 1400 kN

[p239] V_Ed

[p240] 100 kN

[p241] HD bolts

[p242] 4 × M20, Grade 8.8

[p243] Welds

[p244] 6 mm fillet (all round CHS)

[p245] f_ck = 30, α = 1.5, β_j = 2/3

[p246] 

[p247] 

[p248] Engineering interpretation: The CHS steel grade is not explicitly stated. S355 is adopted as the standard grade for hot-finished structural hollow sections to BS EN 10210.

[p249] 

[p250] Section Properties — 273 × 10 CHS

[p251] d = 273 mm,  t = 10 mm

[p252] A = π(d - t)t = π × 263 × 10 = 8262 mm²

[p253] d_i = 273 - 2×10 = 253 mm  (inner diameter)

[p254] 

[p255] Check 1: Bearing Strength and Effective Area

[p256] f_jd = (2/3) × 1.5 × (30/1.5) = 20.0 N/mm²

[p257] 

[p258] c = 20 × √(265/60) = 20 × 2.102 = 42.0 mm

[p259] 

[p260] Outer radius of effective area:

[p261]   R_out = d/2 + c = 136.5 + 42.0 = 178.5 mm

[p262] 

[p263] Inner radius of effective area:

[p264]   R_in = d/2 - t - c = 136.5 - 10 - 42 = 84.5 mm  (> 0)

[p265] Since R_in > 0, the inner void is not completely filled. The effective area is an annulus:

[p266] A_eff = π(R_out² - R_in²)

[p267]      = π(178.5² - 84.5²)

[p268]      = π(31,862 - 7,140)

[p269]      = π × 24,722 = 77,659 mm²

[p270] 

[p271] Check: plate half-width = 200 mm > R_out = 178.5 mm  ✓

[p272] 

[p273] Check 2: Bearing Resistance

[p274] N_Rd = A_eff × f_jd = 77,659 × 20 / 10³ = 1553.2 kN

[p275] 

[p276] Unity = 1400 / 1553.2 = 0.901  ✓

[p277] 

[p278] Check 3: Weld Resistance

[p279] 6 mm fillet: a = 4.2 mm

[p280] L = πd = π × 273 = 857.5 mm

[p281] F_w,Rd = 222.8 × 4.2 × 857.5 / 10³ = 802.3 kN

[p282] Shear: Unity = 100 / 802.3 = 0.125  ✓

[p283] 

[p284] Check 4: Holding-Down Bolts

[p285] M20 Gr 8.8: F_v,Rd = 94.1 kN per bolt

[p286] Per bolt: 100/4 = 25.0 kN;  Unity = 0.266  ✓

[p287] Friction: 0.3 × 1400 = 420 kN > 100 kN  ✓

[p288] 

[p289] Summary

[p290] Check

[p291] Resistance

[p292] Applied

[p293] Unity

[p294] Bearing capacity

[p295] 1553.2 kN

[p296] 1400 kN

[p297] 0.901

[p298] Weld (shear)

[p299] 802.3 kN

[p300] 100 kN

[p301] 0.125

[p302] HD bolt shear

[p303] 94.1 kN

[p304] 25.0 kN

[p305] 0.266

[p306] 

[p307] Conclusion

[p308] The CHS column base is ADEQUATE.

[p309] Governing check: effective area bearing at 0.901 utilisation. The inner void is not filled (R_in = 84.5 mm > 0), giving an annular effective area of 77,659 mm².

[p310] 