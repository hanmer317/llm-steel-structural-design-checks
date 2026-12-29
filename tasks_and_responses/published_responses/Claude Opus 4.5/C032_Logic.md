[p132] Task 12 — C032: RHS Column Base

[p133] 

[p134] Verification Route

[p135] RHS column base in compression with shear, checked to BS EN 1993-1-8 Clause 6.2.5 and SCI P398. For a hollow section, the effective bearing area extends c from each outer face of the tube walls. The inner void is also reduced by c from each inner face; if the expansion from opposite walls meets, the void is filled.

[p136] 

[p137] Design Data

[p138] Parameter

[p139] Value

[p140] Column

[p141] 200 × 100 × 10 RHS, S355

[p142] Base plate

[p143] 400 × 300 × 20 mm, S275

[p144] N_Ed

[p145] 900 kN

[p146] V_Ed

[p147] 100 kN

[p148] HD bolts

[p149] 4 × M20, Grade 8.8

[p150] Welds

[p151] 6 mm fillet (all round)

[p152] f_ck

[p153] 30 N/mm²

[p154] α = 1.5, β_j = 2/3

[p155] 

[p156] 

[p157] Section Properties — 200 × 100 × 10 RHS

[p158] Hot-finished to BS EN 10210, S355 (t ≤ 16 mm): f_y = 355 N/mm², f_u = 470 N/mm².

[p159] A ≈ 55.1 cm² = 5510 mm²

[p160] Outer: 200 × 100 mm;  Inner: 180 × 80 mm

[p161] Base plate S275 (16 < t ≤ 40 mm): f_y = 265 N/mm².

[p162] 

[p163] Check 1: Design Bearing Strength

[p164] f_jd = β_j × α × f_cd = (2/3) × 1.5 × (30/1.5) = 20.0 N/mm²

[p165] 

[p166] Check 2: Effective Area

[p167] c = t_p × √(f_y / (3 × f_jd × γ_M0))

[p168]   = 20 × √(265 / 60) = 20 × 2.102 = 42.0 mm

[p169] 

[p170] Outer expansion:

[p171] (200 + 2c) × (100 + 2c) = 284 × 184 = 52,256 mm²

[p172] Inner void reduction:

[p173] Inner dimensions: 180 × 80 mm

[p174] Reduction from each wall: c = 42 mm from each side

[p175] 

[p176] Short direction: 80 - 2c = 80 - 84 = -4 mm  → FILLED

[p177] Long direction:  180 - 2c = 180 - 84 = 96 mm → Not filled

[p178] Since the short inner dimension (80 mm) is fully bridged by c from both walls, the inner void is completely filled.

[p179] A_eff = (200 + 2c)(100 + 2c) = 284 × 184 = 52,256 mm²

[p180] 

[p181] Check: A_eff < plate area = 400 × 300 = 120,000 mm²  ✓

[p182] 

[p183] Check 3: Bearing Resistance

[p184] N_Rd = A_eff × f_jd = 52,256 × 20 / 10³ = 1045.1 kN

[p185] 

[p186] Unity = 900 / 1045.1 = 0.861  ✓

[p187] 

[p188] Check 4: Weld Resistance

[p189] 6 mm fillet weld: a = 0.7 × 6 = 4.2 mm

[p190] L = 2(200 + 100) = 600 mm

[p191] f_vw,d = 222.8 N/mm²  (S275, β_w = 0.85)

[p192] 

[p193] F_w,Rd = 222.8 × 4.2 × 600 / 10³ = 561.5 kN

[p194] Shear: Unity = 100 / 561.5 = 0.178  ✓

[p195] 

[p196] Check 5: Holding-Down Bolts

[p197] M20 Gr 8.8: F_v,Rd = 0.6 × 800 × 245 / 1.25 = 94.1 kN

[p198] Per bolt: V_Ed/4 = 25.0 kN

[p199] Unity = 25.0 / 94.1 = 0.266  ✓

[p200] 

[p201] Friction: 0.3 × 900 = 270 kN > 100 kN  ✓

[p202] 

[p203] Summary

[p204] Check

[p205] Resistance

[p206] Applied

[p207] Unity

[p208] Bearing capacity

[p209] 1045.1 kN

[p210] 900 kN

[p211] 0.861

[p212] Weld (shear)

[p213] 561.5 kN

[p214] 100 kN

[p215] 0.178

[p216] HD bolt shear

[p217] 94.1 kN

[p218] 25.0 kN

[p219] 0.266

[p220] 

[p221] Conclusion

[p222] The RHS column base is ADEQUATE.

[p223] Governing check: effective area bearing at 0.861 utilisation. The inner void of the RHS is completely filled (short inner dimension 80 mm < 2c = 84 mm), giving a solid effective bearing area.

[p224] 