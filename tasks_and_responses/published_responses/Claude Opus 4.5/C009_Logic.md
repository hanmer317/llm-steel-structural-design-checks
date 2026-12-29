[p178] Task 27 — C009: Beam with Eccentric Bottom-Flange Load

[p179] 

[p180] Verification Route

[p181] Verify a 254 × 254 × 89 UKC used as a simply supported beam (L = 4000 mm) carrying an eccentric point load on the bottom flange at midspan. The simplified torsion method resolves the eccentricity into flange lateral forces, then verifies combined major-axis bending and minor-axis bending using BS EN 1993-1-1, Clause 6.3.3 with N_Ed = 0. The beam is unrestrained along its length; end connections are torsionally fixed but free to warp.

[p182] 

[p183] Design Data

[p184] Parameter

[p185] Value

[p186] Section

[p187] 254 × 254 × 89 UKC, S275

[p188] Span

[p189] 4000 mm

[p190] Self-weight g_k

[p191] 0.9 kN/m (permanent)

[p192] Q_k (midspan, bottom flange)

[p193] 60 kN (variable)

[p194] Eccentricity e

[p195] 75 mm from web centreline

[p196] End conditions

[p197] Fixed torsion, free warping

[p198] 

[p199] Section Properties — 254 × 254 × 89 UKC

[p200] Property

[p201] Value

[p202] h

[p203] 260.3 mm

[p204] b

[p205] 256.3 mm

[p206] t_w

[p207] 10.3 mm

[p208] t_f

[p209] 17.3 mm

[p210] r

[p211] 12.7 mm

[p212] A

[p213] 113 cm²

[p214] I_y

[p215] 14,300 cm⁴

[p216] I_z

[p217] 4,860 cm⁴

[p218] W_pl,y

[p219] 1220 cm³

[p220] W_el,y

[p221] 1100 cm³

[p222] W_pl,z

[p223] 575 cm³

[p224] I_T

[p225] 102 cm⁴

[p226] I_w

[p227] 0.486 dm⁶

[p228] S275 (t_f = 17.3 mm, 16 < t ≤ 40): f_y = 265 N/mm².

[p229] 

[p230] Step 1: ULS Actions

[p231] Self-weight: w_Ed = 1.25 × 0.9 = 1.125 kN/m

[p232] Point load: F_Ed = 1.5 × 60 = 90 kN

[p233] 

[p234] Major-axis bending moment at midspan:

[p235] M_y,Ed = w_Ed L²/8 + F_Ed L/4

[p236]       = 1.125 × 4²/8 + 90 × 4/4

[p237]       = 2.25 + 90.0 = 92.25 kNm

[p238] 

[p239] Shear at support:

[p240] V_Ed = 1.125 × 2 + 45 = 47.25 kN

[p241] 

[p242] Step 2: Torsional Moment and Flange Forces

[p243] Simplified method (SCI P385 simplified approach): The eccentric load Q × e is resolved into flange lateral forces. The torsional moment is resisted by a pair of equal and opposite horizontal forces in the flanges.

[p244] Torsional moment: T_Ed = F_Ed × e = 90 × 0.075 = 6.75 kNm

[p245] 

[p246] Lever arm between flange centrelines:

[p247] h_s = h - t_f = 260.3 - 17.3 = 243.0 mm

[p248] 

[p249] Flange lateral force at midspan (from torsion):

[p250] H_f = T_Ed / h_s = 6.75 / 0.243 = 27.8 kN

[p251] 

[p252] This force acts as a point load at midspan on each flange

[p253] (opposite directions — one in tension, one compression).

[p254] 

[p255] Minor-axis bending moment at midspan from flange force:

[p256] M_z,Ed = H_f × L / 4 = 27.8 × 4/4 = 27.8 kNm

[p257] 

[p258] Step 3: Cross-Section Classification

[p259] ε = √(235/265) = 0.942

[p260] 

[p261] Flange: c_f/t_f = (256.3/2-10.3/2-12.7)/17.3

[p262] = (128.15-5.15-12.7)/17.3 = 110.3/17.3 = 6.38

[p263] Class 1: 9ε = 8.48;  6.38 < 8.48  → Class 1

[p264] 

[p265] Web: c_w/t_w = (260.3-2×17.3-2×12.7)/10.3

[p266] = 200.3/10.3 = 19.4

[p267] Class 1: 72ε = 67.8;  19.4 < 67.8  → Class 1

[p268] 

[p269] Classification: Class 1  ✓

[p270] 

[p271] Step 4: LTB — Elastic Critical Moment

[p272] Unrestrained length = 4000 mm, fixed torsion, free warping.

[p273] M_cr = C_1 × (π²EI_z/L²)×√[(I_w/I_z)+(L²GI_T)/(π²EI_z)]

[p274] 

[p275] For midspan point load, C_1 ≈ 1.35

[p276] Bottom-flange load: destabilising; C_2 correction applies.

[p277] 

[p278] Using the simplified approach (load at bottom flange is

[p279] stabilising for LTB as load is below shear centre):

[p280] For point load at bottom flange: C_2 effect is beneficial.

[p281] 

[p282] EI_z = 210000 × 4860 × 10⁴ = 1.021 × 10¹³ Nmm²

[p283] π²EI_z/L² = 9.87 × 1.021×10¹³/16×10⁶ = 6.295 × 10⁶ N

[p284] 

[p285] I_w/I_z = 0.486×10¹²/(4860×10⁴) = 10,000 mm²

[p286] 

[p287] GI_T = 81000 × 102 × 10⁴ = 8.262 × 10¹⁰ Nmm²

[p288] L²GI_T/(π²EI_z) = 16×10⁶×8.262×10¹⁰/(9.87×1.021×10¹³)

[p289] = 1.322×10¹⁸/(1.007×10¹⁴) = 13,130

[p290] 

[p291] M_cr = 1.35 × 6.295×10⁶ × √(10000+13130)

[p292]     = 8.498×10⁶ × √23130 = 8.498×10⁶ × 152.1

[p293]     = 1293 × 10⁶ Nmm = 1293 kNm

[p294] 

[p295] Step 5: LTB Reduction Factor

[p296] λ̄_LT = √(W_pl,y × f_y / M_cr)

[p297]      = √(1220×10³ × 265/(1293×10⁶))

[p298]      = √(323.3/1293) = √0.250 = 0.500

[p299] h/b = 260.3/256.3 = 1.016 ≤ 2 → buckling curve b (α_LT = 0.34).

[p300] UK NA Clause 6.3.2.3: β = 0.75, λ_LT,0 = 0.4.

[p301] Φ_LT = 0.5[1 + 0.34(0.500-0.4) + 0.75×0.500²]

[p302]      = 0.5[1 + 0.034 + 0.1875] = 0.611

[p303] 

[p304] χ_LT = 1/(0.611 + √(0.611²-0.75×0.25))

[p305]     = 1/(0.611 + √(0.373-0.1875))

[p306]     = 1/(0.611 + 0.431) = 0.960

[p307] 

[p308] M_b,Rd = 0.960 × 1220×10³ × 265/10⁶ = 310.3 kNm

[p309] 

[p310] Step 6: Interaction Check (Clause 6.3.3, N = 0)

[p311] BS EN 1993-1-1, Clause 6.3.3 with N_Ed = 0 simplifies to:

[p312] M_y,Ed/(χ_LT × M_y,Rk/γ_M1) + k_yz × M_z,Ed/(M_z,Rk/γ_M1) ≤ 1.0

[p313] 

[p314] M_y,Rk = W_pl,y × f_y = 1220×10³ × 265 = 323.3 kNm

[p315] M_z,Rk = W_pl,z × f_y = 575×10³ × 265 = 152.4 kNm

[p316] 

[p317] χ_LT M_y,Rk/γ_M1 = 0.960 × 323.3 = 310.3 kNm

[p318] M_z,Rk/γ_M1 = 152.4 kNm

[p319] 

[p320] k_yz ≈ 0.6 (conservative, Annex B, Table B.3)

[p321] 

[p322] Eq 6.62: M_y,Ed/M_b,Rd + k_yz × M_z,Ed/(M_z,Rk/γ_M1)

[p323] = 92.25/310.3 + 0.6 × 27.8/152.4

[p324] = 0.297 + 0.109 = 0.406 ≤ 1.0  ✓

[p325] 

[p326] Eq 6.61: M_y,Ed/(M_y,Rk/γ_M1) + k_yy×0 + k_yz × M_z,Ed/(M_z,Rk/γ_M1)

[p327] (with χ_y = 1 for N=0)

[p328] = 92.25/323.3 + 0.6 × 27.8/152.4

[p329] = 0.285 + 0.109 = 0.394 ≤ 1.0  ✓

[p330] 

[p331] Summary

[p332] Check

[p333] Unity

[p334] Status

[p335] Cross-section bending

[p336] 92.25/323.3 = 0.285

[p337] OK

[p338] LTB alone

[p339] 92.25/310.3 = 0.297

[p340] OK

[p341] Interaction Eq 6.62

[p342] 0.406

[p343] OK

[p344] 

[p345] Conclusion

[p346] The 254 × 254 × 89 UKC beam is ADEQUATE.

[p347] The combined bending + torsion interaction gives 0.406 utilisation. The minor-axis bending from the eccentric load is significant (M_z,Ed = 27.8 kNm) but the stocky UKC section has substantial minor-axis capacity (W_pl,z = 575 cm³). The LTB reduction is modest (χ_LT = 0.960) due to the low slenderness (λ̄_LT = 0.500) of the compact UC section.

[p348] 