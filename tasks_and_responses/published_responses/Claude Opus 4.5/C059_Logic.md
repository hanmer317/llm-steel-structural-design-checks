[p146] Task 17 — C059: Crane Beam

[p147] 

[p148] Verification Route

[p149] Simply supported crane beam under two moving wheel loads plus self-weight, verified to BS EN 1993-1-1 and BS EN 1993-6 (crane supporting structures). Checks: classification (Table 5.2), major-axis bending, shear (Clause 6.2.6), LTB (Clause 6.3.2 with given M_cr), minor-axis bending from horizontal crane forces, torsion (St Venant), and combined effects.

[p150] 

[p151] Design Data

[p152] Parameter

[p153] Value

[p154] Section

[p155] 533 × 210 × 101 UKB, S275

[p156] Span

[p157] 7500 mm (simply supported)

[p158] Wheel loads (ULS)

[p159] 50 kN vertical + 3 kN horizontal each

[p160] Wheel spacing

[p161] 3000 mm (at 3.0 m and 6.0 m from left)

[p162] Self-weight (ULS)

[p163] 2 kN/m

[p164] Rail height above beam

[p165] 65 mm

[p166] End conditions

[p167] Unrestrained against warping

[p168] M_cr (given)

[p169] 320 kNm (from LTBeam)

[p170] T_sv,max (right support)

[p171] 0.6 kNm

[p172] 

[p173] Section Properties — 533 × 210 × 101 UKB

[p174] Property

[p175] Value

[p176] h

[p177] 536.7 mm

[p178] b

[p179] 210.0 mm

[p180] t_w

[p181] 10.8 mm

[p182] t_f

[p183] 17.4 mm

[p184] r

[p185] 12.7 mm

[p186] A

[p187] 129 cm²

[p188] I_y

[p189] 61500 cm⁴

[p190] W_pl,y

[p191] 2612 cm³

[p192] W_pl,z

[p193] 399 cm³

[p194] I_T

[p195] 101 cm⁴

[p196] S275 (16 < t_f ≤ 40 mm): f_y = 265 N/mm², f_u = 410 N/mm².

[p197] 

[p198] Check 1: Cross-Section Classification

[p199] ε = √(235/265) = 0.942

[p200] 

[p201] Flange: c_f/t_f = (b/2 - t_w/2 - r)/t_f

[p202]       = (105 - 5.4 - 12.7)/17.4 = 86.9/17.4 = 5.0

[p203] Class 1 limit: 9ε = 8.48;  5.0 < 8.48  → Class 1

[p204] 

[p205] Web: c_w/t_w = (h - 2t_f - 2r)/t_w

[p206]    = (536.7 - 60.2)/10.8 = 476.5/10.8 = 44.1

[p207] Class 1 limit: 72ε = 67.8;  44.1 < 67.8  → Class 1

[p208] 

[p209] Section classification: Class 1  ✓

[p210] 

[p211] Check 2: Bending Moment from Vertical Loads

[p212] Two 50 kN loads at x = 3.0 m and x = 6.0 m, UDL = 2 kN/m:

[p213] R_L = 50×4.5/7.5 + 50×1.5/7.5 + 2×7.5/2

[p214]    = 30 + 10 + 7.5 = 47.5 kN

[p215] 

[p216] R_R = 50×3.0/7.5 + 50×6.0/7.5 + 7.5

[p217]    = 20 + 40 + 7.5 = 67.5 kN

[p218] 

[p219] V(3.0⁻) = 47.5 - 2×3 = 41.5 kN  (+ve)

[p220] V(3.0⁺) = 41.5 - 50 = -8.5 kN    (-ve)

[p221] → Max moment at x = 3.0 m

[p222] 

[p223] M_y,Ed = 47.5 × 3.0 - 2 × 3²/2

[p224]       = 142.5 - 9.0 = 133.5 kNm

[p225] 

[p226] Check 3: Bending Moment from Horizontal Loads

[p227] Both 3 kN loads act in the same direction at rail level:

[p228] R_Lh = 3×4.5/7.5 + 3×1.5/7.5 = 1.8 + 0.6 = 2.4 kN

[p229] 

[p230] M_z,Ed at x = 3.0 m = 2.4 × 3.0 = 7.2 kNm

[p231] 

[p232] Check 4: Cross-Section Bending Resistance

[p233] M_pl,y,Rd = W_pl,y × f_y / γ_M0

[p234]          = 2612 × 10³ × 265 / 10⁶ = 692.2 kNm

[p235] Unity = 133.5 / 692.2 = 0.193  ✓

[p236] 

[p237] M_pl,z,Rd = 399 × 10³ × 265 / 10⁶ = 105.7 kNm

[p238] Unity = 7.2 / 105.7 = 0.068  ✓

[p239] 

[p240] Check 5: Shear Resistance

[p241] V_Ed,max = R_R = 67.5 kN

[p242] 

[p243] A_v = A - 2bt_f + (t_w + 2r)t_f

[p244]    = 12900 - 2×210×17.4 + (10.8+25.4)×17.4

[p245]    = 12900 - 7308 + 630 = 6222 mm²

[p246] 

[p247] V_pl,Rd = 6222 × 265/(√3 × 1.0) / 10³ = 952.6 kN

[p248] Unity = 67.5 / 952.6 = 0.071  ✓

[p249] 

[p250] Check 6: Lateral-Torsional Buckling

[p251] BS EN 1993-1-1, Clause 6.3.2 with M_cr = 320 kNm (given from LTBeam). Rolled section with h/b = 536.7/210 = 2.56 > 2: buckling curve b (UK NA), α_LT = 0.34.

[p252] λ̄_LT = √(W_pl,y × f_y / M_cr)

[p253]      = √(692.2/320) = √2.163 = 1.471

[p254] 

[p255] Φ_LT = 0.5[1 + α_LT(λ̄_LT - 0.2) + λ̄_LT²]

[p256]     = 0.5[1 + 0.34(1.271) + 2.164]

[p257]     = 0.5[1 + 0.432 + 2.164] = 1.798

[p258] 

[p259] χ_LT = 1/(Φ + √(Φ² - λ̄²))

[p260]     = 1/(1.798 + √(3.233 - 2.164))

[p261]     = 1/(1.798 + 1.034) = 0.353

[p262] 

[p263] M_b,Rd = χ_LT × W_pl,y × f_y / γ_M1

[p264]       = 0.353 × 692.2 = 244.4 kNm

[p265] 

[p266] Unity = M_y,Ed / M_b,Rd = 133.5 / 244.4 = 0.546  ✓

[p267] 

[p268] Check 7: Torsion

[p269] St Venant torsional moment T_sv = 0.6 kNm at right support (given):

[p270] τ_Ed = T × t_f / I_T = 0.6×10⁶ × 17.4 / (101×10⁴)

[p271]      = 10.3 N/mm²

[p272] 

[p273] τ_Rd = f_y / (√3 × γ_M0) = 265/1.732 = 153.0 N/mm²

[p274] Unity = 10.3 / 153.0 = 0.067  ✓

[p275] 

[p276] Check 8: Combined Bending (Simplified)

[p277] Conservative combined check of LTB + minor-axis bending:

[p278] M_y,Ed/M_b,Rd + M_z,Ed/M_pl,z,Rd

[p279] = 133.5/244.4 + 7.2/105.7

[p280] = 0.546 + 0.068 = 0.614  ≤ 1.0  ✓

[p281] 

[p282] Summary

[p283] Check

[p284] Resistance

[p285] Applied

[p286] Unity

[p287] Bending M_y

[p288] 692.2 kNm

[p289] 133.5 kNm

[p290] 0.193

[p291] Bending M_z

[p292] 105.7 kNm

[p293] 7.2 kNm

[p294] 0.068

[p295] Shear

[p296] 952.6 kN

[p297] 67.5 kN

[p298] 0.071

[p299] LTB

[p300] 244.4 kNm

[p301] 133.5 kNm

[p302] 0.546

[p303] Torsion

[p304] 153.0 N/mm²

[p305] 10.3 N/mm²

[p306] 0.067

[p307] Combined (M_y + M_z)

[p308] 1.0

[p309] 0.614

[p310] 0.614

[p311] 

[p312] Conclusion

[p313] The 533 × 210 × 101 UKB crane beam is ADEQUATE.

[p314] Governing check: combined LTB + minor-axis bending at 0.614 utilisation. The LTB reduction is significant (χ_LT = 0.353) due to the 7.5 m unrestrained length with flanges unrestrained against warping at both ends.

[p315] 