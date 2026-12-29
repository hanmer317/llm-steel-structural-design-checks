[p120] Task 32 — C019: Beam-to-Column Shear (Full-Depth End Plate)

[p121] 

[p122] Verification Route

[p123] Check a full-depth end plate connection for a vertical shear of 400 kN to SCI P358 / BS EN 1993-1-8. 406 × 178 × 74 UKB to 305 × 305 × 137 UKC via column web. M20 Grade 8.8 bolts, 4 rows at 70 mm pitch, 150 × 10 mm end plate. Checks: bolt shear, bolt bearing (plate and column web), end plate and beam web shear, weld resistance.

[p124] 

[p125] Design Data

[p126] Parameter

[p127] Value

[p128] Beam

[p129] 406 × 178 × 74 UKB, S275

[p130] Column

[p131] 305 × 305 × 137 UKC, S275

[p132] V_Ed

[p133] 400 kN

[p134] Bolts

[p135] M20 Grade 8.8 (d_0 = 22 mm)

[p136] End plate

[p137] 150 × 10 mm (full depth)

[p138] Welds (web)

[p139] 6 mm leg fillet

[p140] Top bolt 90 mm below beam top

[p141] 

[p142] 

[p143] Check 1: Bolt Shear

[p144] Each bolt in single shear through end plate:

[p145] F_v,Rd = α_v × f_ub × A_s / γ_M2

[p146]       = 0.6 × 800 × 245 / (1.25 × 10³) = 94.1 kN per bolt

[p147] 

[p148] n_bolts = 8 (4 rows × 2 bolts)

[p149] Total shear resistance = 8 × 94.1 = 752.6 kN

[p150] 

[p151] V_Ed per bolt = 400/8 = 50.0 kN

[p152] Unity = 50.0/94.1 = 0.531  ✓

[p153] 

[p154] Check 2: Bolt Bearing

[p155] On end plate (t = 10 mm):

[p156] Bearing: F_b,Rd = k_1 × α_b × f_u × d × t / γ_M2

[p157] 

[p158] End distance e_1 ≈ 90 mm (top bolt to beam top = 90 mm)

[p159] α_d = e_1/(3d_0) = 90/(3×22) = 1.364

[p160] α_b = min(α_d, f_ub/f_u, 1.0) = min(1.364, 1.86, 1.0) = 1.0

[p161] 

[p162] e_2 = (150-90)/2 = 30 mm

[p163] k_1 = min(2.8×e_2/d_0-1.7, 2.5) = min(2.8×30/22-1.7, 2.5)

[p164]    = min(2.12, 2.5) = 2.12

[p165] 

[p166] F_b,Rd = 2.12 × 1.0 × 430 × 20 × 10/(1.25 × 10³) = 146.0 kN

[p167] Unity = 50.0/146.0 = 0.342  ✓

[p168] 

[p169] On column web (t_w = 13.8 mm):

[p170] F_b,Rd = k_1 × α_b × f_u × d × t / γ_M2

[p171]       = 2.5 × 1.0 × 430 × 20 × 13.8/(1.25 × 10³) = 237.4 kN

[p172] Unity = 50.0/237.4 = 0.211  ✓

[p173] 

[p174] Check 3: Shear of End Plate (Block Tearing / Gross Shear)

[p175] Plate depth ≈ beam depth = 403 mm

[p176] 

[p177] Gross shear: V_Rd = A_v × f_y/(√3 × γ_M0)

[p178] A_v = (plate depth - 4×22) × 10 = (403 - 88) × 10 = 3150 mm²

[p179] V_Rd = 3150 × 275/(√3 × 10³) = 500.2 kN

[p180] Unity = 400/500.2 = 0.800  ✓

[p181] 

[p182] Check 4: Weld Resistance (Shear)

[p183] a = 0.7 × 6 = 4.2 mm

[p184] f_vw,d = 430/(√3 × 0.85 × 1.25) = 233.8 N/mm²

[p185] 

[p186] Effective weld length ≈ 2 × (403 - 2×6) = 782 mm

[p187] F_w,Rd = 4.2 × 782 × 233.8/10³ = 768.0 kN

[p188] Unity = 400/768.0 = 0.521  ✓

[p189] 

[p190] Summary

[p191] Check

[p192] Resistance (kN)

[p193] V_Ed (kN)

[p194] Unity

[p195] Bolt shear (8 bolts)

[p196] 752.6

[p197] 400

[p198] 0.531

[p199] Bearing (end plate)

[p200] 8 × 146.0 = 1168

[p201] 400

[p202] 0.342

[p203] Bearing (column web)

[p204] 8 × 237.4 = 1899

[p205] 400

[p206] 0.211

[p207] End plate shear

[p208] 500.2

[p209] 400

[p210] 0.800

[p211] Weld (shear)

[p212] 768.0

[p213] 400

[p214] 0.521

[p215] 

[p216] Conclusion

[p217] The full-depth end plate connection is ADEQUATE for 400 kN shear.

[p218] Governing check: end plate shear at 0.800 utilisation. All bolt and weld checks pass comfortably. The full-depth end plate provides good shear distribution across 4 bolt rows.

[p219] 