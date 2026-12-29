[p141] Task 42 — C058: UKC Beam with Eccentric Bottom Flange Load

[p142] 

[p143] Verification Route

[p144] Verify 254 UKC 73 (S275) as a 4 m beam with 74 kN permanent mid-span load at 75 mm eccentricity from bottom flange. Simplified torsion method: eccentric load resolved into symmetric bending + lateral force on bottom flange. Checks: classification, bending, LTB (unrestrained), torsion effects, and net section at bolt hole.

[p145] 

[p146] Design Data

[p147] Parameter

[p148] Value

[p149] Section

[p150] 254 × 254 × 73 UKC, S275

[p151] Span

[p152] 4000 mm

[p153] Load

[p154] 74 kN permanent at mid-span

[p155] Eccentricity

[p156] 75 mm from web centreline

[p157] Self-weight

[p158] 0.716 kN/m

[p159] Bolt hole

[p160] 27 mm dia in bottom flange at mid-span

[p161] End conditions

[p162] Twist restrained, warping free

[p163] 

[p164] Section Properties — 254 × 254 × 73 UKC

[p165] h = 254.1 mm, b = 254.6 mm, t_w = 8.6 mm, t_f = 14.2 mm

[p166] r = 12.7 mm

[p167] A = 9310 mm²

[p168] I_y = 11400 × 10⁴ mm⁴, I_z = 3910 × 10⁴ mm⁴

[p169] W_pl,y = 992 × 10³ mm³, W_el,y = 897 × 10³ mm³

[p170] W_pl,z = 465 × 10³ mm³

[p171] I_t = 57.6 × 10⁴ mm⁴, I_w = 0.562 × 10¹² mm⁶

[p172] i_z = 64.8 mm

[p173] f_y = 275 N/mm² (t_f ≤ 16 mm)

[p174] 

[p175] Step 1: ULS Loading

[p176] γ_G = 1.35 (permanent only, Eq. 6.10)

[p177] 

[p178] F_Ed = 1.35 × 74 = 99.9 kN

[p179] w_sw = 1.35 × 0.716 = 0.967 kN/m

[p180] 

[p181] Step 2: Bending Moment

[p182] M_y,Ed = F_Ed × L/4 + w_sw × L²/8

[p183]       = 99.9 × 4/4 + 0.967 × 4²/8

[p184]       = 99.9 + 1.93 = 101.8 kNm

[p185] 

[p186] Step 3: Simplified Torsion (Eccentric Load on Open Section)

[p187] For open sections, the simplified torsion method resolves the eccentric load into a symmetric load (bending) plus a pair of lateral forces on the flanges:

[p188] Lateral force on each flange from eccentricity:

[p189] H_f = F_Ed × e / (h - t_f)

[p190]    = 99.9 × 75 / (254.1 - 14.2) = 7493/(239.9) = 31.2 kN

[p191] 

[p192] This lateral force is applied at mid-span on the bottom flange.

[p193] 

[p194] Bottom flange minor-axis moment:

[p195] M_z,bot = H_f × L/4 = 31.2 × 4/4 = 31.2 kNm

[p196] (moment in half the bottom flange, lateral bending)

[p197] 

[p198] Step 4: Cross-Section Classification

[p199] ε = √(235/275) = 0.924

[p200] 

[p201] Flange: c/t_f = ((254.6-8.6-2×12.7)/2)/14.2 = 110.3/14.2 = 7.77

[p202] Class 1: 9ε = 8.3; 7.77 < 8.3 → Class 1  ✓

[p203] 

[p204] Web (bending): c/t_w = (254.1-2×14.2-2×12.7)/8.6 = 200.3/8.6

[p205] = 23.3; Class 1: 72ε = 66.5; 23.3 < 66.5 → Class 1  ✓

[p206] 

[p207] Step 5: LTB Resistance (Clause 6.3.2)

[p208] L_cr = 4000 mm, k = k_w = 1.0

[p209] 

[p210] M_cr (SCI method / NCCI):

[p211] C_1 = 1.365 (mid-span point load, simply supported)

[p212] 

[p213] M_cr = C_1 × π²EI_z/(kL)² × √(I_w/I_z + (kL)²GI_t/(π²EI_z))

[p214] 

[p215] π²EI_z/(kL)² = π²×210000×3910×10⁴/4000²

[p216] = 9.87×8.101×10¹²/1.6×10⁷ = 5.016×10⁸ Nmm = 501.6 kNm

[p217] 

[p218] I_w/I_z = 0.562×10¹²/(3910×10⁴) = 14,373 mm²

[p219] 

[p220] (kL)²GI_t/(π²EI_z) = 1.6×10⁷×80769×57.6×10⁴/(8.101×10¹³)

[p221] = 1.6×10⁷×4.652×10¹⁰/(8.101×10¹³) = 7.444×10¹⁷/8.101×10¹³

[p222] = 9189 mm²

[p223] 

[p224] √(14373 + 9189) = √23562 = 153.5 mm

[p225] 

[p226] M_cr = 1.365 × 501.6 × 153.5/10³ = 1.365 × 77.0 = 105.1 kNm

[p227] 

[p228] Hmm, that seems low. Recalculate carefully:

[p229] M_cr = C_1 × (π²EI_z)/(kL)² × √[(I_w/I_z) + (kL)²GI_t/(π²EI_z)]

[p230] 

[p231] Term1 = π²×210000×3910×10⁴/(4000²)

[p232] = 9.87×210000×3.91×10⁷/1.6×10⁷

[p233] = 9.87×2.1×10⁵×3.91×10⁷/1.6×10⁷

[p234] = 9.87×2.1×3.91/1.6 × 10⁵ = 50.68 × 10⁵ = 5.068×10⁶ Nmm

[p235] 

[p236] Wait — units: I in mm⁴, E in N/mm², L in mm:

[p237] π²EI_z/(kL)² = 9.87 × 210000 × 3.91×10⁷ / (4000²)

[p238] = 9.87 × 8.211×10¹² / 1.6×10⁷ = 8.1×10¹³/1.6×10⁷

[p239] = 5.063×10⁶ Nmm ... × 1/10⁶ for kNm = 5.063 kNm

[p240] 

[p241] That's too small. Let me re-check I_z = 3910 cm⁴ = 3910×10⁴ mm⁴

[p242] EI_z = 210000 × 3910×10⁴ = 8.211×10¹² Nmm²

[p243] π²EI_z = 9.87×8.211×10¹² = 8.1×10¹³

[p244] /(kL)² = 8.1×10¹³/1.6×10⁷ = 5.063×10⁶ Nmm = 5063 kNmm

[p245] 

[p246] Hmm I think the confusion is units in the square root.

[p247] Actually the formula gives M_cr in Nmm, so:

[p248] 

[p249] M_cr = C₁ × π²EI_z/(kL)² × √[I_w/I_z + (kL)²GI_t/(π²EI_z)]

[p250] 

[p251] = 1.365 × 5.063×10⁶ × √[14373 + 9189]

[p252] = 1.365 × 5.063×10⁶ × 153.5

[p253] = 1.365 × 7.77×10⁸ = 1.061×10⁹ Nmm = 1061 kNm

[p254] 

[p255] λ̄_LT = √(W_pl×f_y/M_cr) = √(992×10³×275/(1061×10⁶))

[p256] = √(272.8×10⁶/1061×10⁶) = √0.257 = 0.507

[p257] 

[p258] Rolled section, curve 'b': α_LT = 0.34

[p259] λ̄_LT,0 = 0.4 (UK NA), β = 0.75

[p260] 

[p261] Φ_LT = 0.5[1+α_LT(λ̄_LT-λ̄_LT,0)+β×λ̄_LT²]

[p262] = 0.5[1+0.34(0.507-0.4)+0.75×0.507²]

[p263] = 0.5[1+0.036+0.193] = 0.615

[p264] 

[p265] χ_LT = 1/(Φ_LT+√(Φ_LT²-β×λ̄_LT²))

[p266] = 1/(0.615+√(0.378-0.193))

[p267] = 1/(0.615+√0.185) = 1/(0.615+0.430) = 0.957

[p268] 

[p269] M_b,Rd = 0.957 × 992×10³ × 275/10⁶ = 261.1 kNm

[p270] 

[p271] Step 6: Combined Major Bending + Minor Axis (Simplified Torsion)

[p272] Interaction (simplified approach per SCI P385):

[p273] M_y,Ed/M_b,Rd + M_z,Ed/M_z,Rd ≤ 1.0

[p274] 

[p275] M_z,Rd = W_pl,z × f_y/γ_M0 = 465×10³×275/10⁶ = 127.9 kNm

[p276] 

[p277] 101.8/261.1 + 31.2/127.9 = 0.390 + 0.244 = 0.634  ✓

[p278] 

[p279] Step 7: Net Section at Bolt Hole

[p280] Bottom flange: A_f = b_f × t_f = 254.6 × 14.2 = 3615 mm²

[p281] Hole: 27 mm × 14.2 = 383 mm²

[p282] A_f,net = 3615 - 383 = 3232 mm²

[p283] Reduction = 383/3615 = 10.6%

[p284] 

[p285] Af,net/Af = 0.894 > 0.5 → OK, minor reduction.

[p286] Allow for hole in bending: negligible effect on W_pl.

[p287] 

[p288] Summary

[p289] Check

[p290] Resistance

[p291] Applied

[p292] Unity

[p293] Major bending

[p294] 272.8 kNm (section)

[p295] 101.8 kNm

[p296] 0.373

[p297] LTB

[p298] 261.1 kNm

[p299] 101.8 kNm

[p300] 0.390

[p301] Minor axis (torsion)

[p302] 127.9 kNm

[p303] 31.2 kNm

[p304] 0.244

[p305] Combined interaction

[p306] -

[p307] ≤ 1.0

[p308] 0.634

[p309] 

[p310] Conclusion

[p311] The 254 × 254 × 73 UKC beam is ADEQUATE.

[p312] Combined major-axis bending + simplified torsion (minor-axis bending of flanges) gives 0.634 interaction. The 75 mm eccentricity produces a significant lateral force of 31.2 kN on the bottom flange, resolved by the simplified method. LTB resistance is 261.1 kNm (chi = 0.957) — the UKC's wide flanges give good lateral stability. The 27 mm bolt hole reduces the bottom flange by 10.6%, which is not critical.

[p313] 