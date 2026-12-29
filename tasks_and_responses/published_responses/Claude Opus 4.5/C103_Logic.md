[p154] Task 57 — C103: Fatigue of Welded Hollow Section Joint

[p155] 

[p156] Verification Route

[p157] Fatigue check of RHS 50×50×4 chord with RHS 30×30×2 braces (grade 1.4301 stainless steel). Three stress ranges. EN 1993-1-9:2005. Palmgren-Miner damage summation. Damage-tolerant, low consequence of failure.

[p158] 

[p159] Design Data

[p160] Parameter

[p161] Value

[p162] Chord

[p163] RHS 50 × 50 × 4 mm

[p164] Braces

[p165] RHS 30 × 30 × 2 mm

[p166] Material

[p167] 1.4301 (f_y = 220 N/mm²)

[p168] Gap

[p169] 11 mm between brace toes

[p170] Δσ₁ = 100 N/mm²

[p171] n₁ = 10 × 10³ cycles

[p172] Δσ₂ = 70 N/mm²

[p173] n₂ = 100 × 10³ cycles

[p174] Δσ₃ = 40 N/mm²

[p175] n₃ = 1000 × 10³ cycles

[p176] 

[p177] Step 1: Partial Factor for Fatigue

[p178] Damage-tolerant with low consequence of failure:

[p179] Table 3.1 (EN 1993-1-9): γ_Mf = 1.0

[p180] (Damage tolerant + low consequence)

[p181] 

[p182] Step 2: Detail Category

[p183] EN 1993-1-9, Table 8.6 — CHS/RHS lattice joints:

[p184] Joint parameters:

[p185] b₁/b₀ = 30/50 = 0.60 (brace/chord width ratio)

[p186] b₀/t₀ = 50/4 = 12.5 (chord width/thickness)

[p187] t₁/t₀ = 2/4 = 0.5 (brace/chord thickness)

[p188] g = 11 mm (gap)

[p189] 

[p190] For RHS K/N-joints with gap (Table 8.7, EN 1993-1-9):

[p191] Chord face failure check:

[p192] Detail category for chord: Δσ_C = 71 N/mm²

[p193] (RHS lattice joint, gap joint, chord face, Table 8.7)

[p194] 

[p195] Condition checks:

[p196] 0.4 ≤ b₁/b₀ = 0.60 ≤ 1.0  ✓

[p197] b₀/t₀ = 12.5 (within range)  ✓

[p198] t ≥ 2.0 mm  ✓

[p199] 

[p200] Step 3: S-N Curve Parameters

[p201] Δσ_C = 71 N/mm² (detail category at N_C = 2×10⁶)

[p202] m₁ = 3 (slope for N ≤ 5×10⁶)

[p203] m₂ = 5 (slope for 5×10⁶ < N ≤ 10⁸)

[p204] 

[p205] Constant amplitude fatigue limit (CAFL):

[p206] Δσ_D = (2/5)^(1/3) × Δσ_C = 0.737 × 71 = 52.3 N/mm²

[p207] Actually: Δσ_D = Δσ_C × (2×10⁶/5×10⁶)^(1/3)

[p208] = 71 × (0.4)^(1/3) = 71 × 0.7368 = 52.3 N/mm²

[p209] 

[p210] Cut-off limit: Δσ_L = Δσ_D × (5×10⁶/10⁸)^(1/5)

[p211] = 52.3 × (0.05)^(1/2) × ... No.

[p212] Δσ_L = (2/5)^(1/5) × Δσ_D = 0.7248 × 52.3 = 37.9 N/mm²

[p213] Actually: Δσ_L = Δσ_C × (2×10⁶/10⁸)^(1/5)

[p214] Wait, let me use the standard formulas properly:

[p215] 

[p216] At N_C = 2×10⁶: Δσ_C = 71

[p217] At N_D = 5×10⁶: Δσ_D = Δσ_C × (N_C/N_D)^(1/m₁)

[p218] = 71 × (2/5)^(1/3) = 71 × 0.7368 = 52.3 N/mm²

[p219] 

[p220] At N_L = 10⁸: Δσ_L = Δσ_D × (N_D/N_L)^(1/m₂)

[p221] = 52.3 × (5×10⁶/10⁸)^(1/5) = 52.3 × (0.05)^(0.2)

[p222] = 52.3 × 0.5493 = 28.7 N/mm²

[p223] 

[p224] Step 4: Fatigue Life at Each Stress Range

[p225] Design stress ranges (with gamma_Mf = 1.0):

[p226] Δσ₁/γ_Mf = 100/1.0 = 100 N/mm² > Δσ_D: slope m₁ = 3

[p227] N₁ = N_C × (Δσ_C/Δσ₁)^m₁ = 2×10⁶ × (71/100)³

[p228]    = 2×10⁶ × 0.358 = 715,822 cycles

[p229] 

[p230] Δσ₂/γ_Mf = 70 N/mm² > Δσ_D = 52.3: slope m₁ = 3

[p231] N₂ = 2×10⁶ × (71/70)³ = 2×10⁶ × 1.043 = 2,086,591 cycles

[p232] 

[p233] Δσ₃/γ_Mf = 40 N/mm² < Δσ_D but > Δσ_L = 28.7: slope m₂ = 5

[p234] N₃ = 5×10⁶ × (Δσ_D/40)⁵ = 5×10⁶ × (52.3/40)⁵

[p235]    = 5×10⁶ × 1.308⁵ = 5×10⁶ × 3.826 = 19,128,000 cycles

[p236] 

[p237] Step 5: Palmgren-Miner Damage Summation

[p238] D = Σ(n_i/N_i)

[p239] 

[p240] D₁ = n₁/N₁ = 10,000/715,822 = 0.01397

[p241] D₂ = n₂/N₂ = 100,000/2,086,591 = 0.04793

[p242] D₃ = n₃/N₃ = 1,000,000/19,128,000 = 0.05228

[p243] 

[p244] D_total = 0.01397 + 0.04793 + 0.05228 = 0.1142

[p245] 

[p246] Limit: D ≤ 1.0

[p247] D = 0.114 << 1.0  ✓  (very satisfactory)

[p248] 

[p249] Summary

[p250] Stress Range

[p251] Δσ (N/mm²)

[p252] n_i

[p253] N_i

[p254] D_i

[p255] 1

[p256] 100

[p257] 10,000

[p258] 715,822

[p259] 0.0140

[p260] 2

[p261] 70

[p262] 100,000

[p263] 2,086,591

[p264] 0.0479

[p265] 3

[p266] 40

[p267] 1,000,000

[p268] 19,128,000

[p269] 0.0523

[p270] Total

[p271] 

[p272] 

[p273] 

[p274] 0.114

[p275] 

[p276] Conclusion

[p277] The chord is ADEQUATE for fatigue (D = 0.114 << 1.0).

[p278] The RHS 50 × 50 × 4 chord at a K-joint (detail category 71) has ample fatigue life under the given spectrum. The highest stress range (100 N/mm²) has only 10,000 cycles against 715,822 capacity; the most damaging block is the 40 N/mm² range (D₃ = 0.052) due to its 10⁶ cycles, though still well within limits. The total Miner sum of 0.114 indicates the joint could sustain approximately 9 times the given spectrum.

[p279] 