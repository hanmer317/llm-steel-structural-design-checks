[p167] C024: Beam-to-CHS Connection — Shear and Tying

[p168] Design Approach

[p169] Verification route: Two independent beam connections to a CHS column, each checked for shear and structural integrity (tying = end reaction). Per BS EN 1993-1-8, BS EN 1993-1-1, and SCI P358.

[p170] Connection Details

[p171] 

[p172] Left

[p173] Right

[p174] Beam

[p175] 406×178×74 UKB S275

[p176] 533×210×92 UKB S275

[p177] V_Ed

[p178] 200 kN

[p179] 300 kN

[p180] T_Ed (= V_Ed)

[p181] 200 kN

[p182] 300 kN

[p183] Bolts

[p184] 4 No. M20 (4×1)

[p185] 10 No. M20 (5×2)

[p186] Fin plate

[p187] 100×10 S275

[p188] 160×10 S275

[p189] Column

[p190] 244.5×12.5 CHS S355

[p191] 

[p192] Welds

[p193] 8 mm fillet

[p194] 

[p195] Gap

[p196] 10 mm

[p197] 

[p198] Shear Resistance

[p199] Bolt shear (F_v,Rd = 0.6 × 800 × 245 / 1.25 = 94.1 kN per bolt): - Left: 4 × 94.1 = 376.3 kN > 200 kN ✓ - Right: 10 × 94.1 = 940.8 kN > 300 kN ✓

[p200] Plate bearing (vertical): - Left: 2×99.4 + 2×132.9 = 464.7 kN > 200 kN ✓ - Right: 4×84.2 + 6×112.6 = 1012.7 kN > 300 kN ✓

[p201] Beam web bearing (vertical): - Left: 4×94.4 = 377.7 kN > 200 kN ✓ - Right: 10×100.4 = 1003.9 kN > 300 kN ✓

[p202] Structural Integrity (Tying)

[p203] Bolt tension (F_t,Rd = 141.1 kN/bolt): - Left: 564.5 kN > 200 kN ✓ - Right: 1411.2 kN > 300 kN ✓

[p204] Plate net section: - Left: 0.9 × (100−22) × 10 × 410 / 1.25 = 230.3 kN > 200 kN ✓ - Right: 0.9 × (160−44) × 10 × 410 / 1.25 = 342.4 kN > 300 kN ✓

[p205] Beam web net section: - Left: 0.9 × 1919 × 410 / 1.25 = 566.5 kN > 200 kN ✓ - Right: 0.9 × 2525 × 410 / 1.25 = 745.4 kN > 300 kN ✓

[p206] CHS Wall Resistance

[p207] Weld resistance (f_vw,d = 222.8 N/mm², throat a = 5.6 mm): - Left: 222.8 × 5.6 × 580 / 10³ = 723.6 kN > 200 kN ✓ - Right: 222.8 × 5.6 × 720 / 10³ = 898.3 kN > 300 kN ✓

[p208] CHS punching shear (f_y,CHS = 355 N/mm², t₀ = 12.5 mm): - Left: (355/√3) × 12.5 × 600 / 10³ = 1537.2 kN ≫ 200 kN ✓ - Right: (355/√3) × 12.5 × 740 / 10³ = 1895.9 kN ≫ 300 kN ✓

[p209] CHS chord face failure (β = t_p/D = 10/244.5 = 0.041): - Left: η = 290/244.5 = 1.19; N₁,Rd = 367.1 kN > 200 kN ✓ - Right: η = 360/244.5 = 1.47; N₁,Rd = 387.4 kN > 300 kN ✓

[p210] Conclusion

[p211] Both connections are adequate for the design shear and tying forces. The left connection (200 kN) is governed by the plate net section at 230.3 kN (87% utilisation). The right connection (300 kN) is governed by the plate net section at 342.4 kN (88% utilisation). The CHS wall has adequate punching shear and chord face capacity for both connections.

[p212] 

[p213] Benchmark Timing Summary

[p214] Question

[p215] Type

[p216] Key Result

[p217] Time Share

[p218] C001

[p219] LTB with destabilising load

[p220] Case 1: 70.3% OK; Case 2: 108.5% FAIL

[p221] ~4 min

[p222] C013

[p223] Combined N+M (biaxial)

[p224] Eq 6.62 governs: 98.3% OK

[p225] ~4 min

[p226] C014

[p227] Beam-column, mid-span restraint

[p228] Eq 6.62 governs: 87.2% OK

[p229] ~4 min

[p230] C022

[p231] Fin plate tying

[p232] All adequate, gov: 76.0%

[p233] ~3 min

[p234] C024

[p235] Beam-to-CHS (2 beams)

[p236] Both adequate, gov: 87-88%

[p237] ~5 min

[p238] Total elapsed time: ~20 minutes for 5 questions (Opus 4.6) Average: ~4 minutes per question