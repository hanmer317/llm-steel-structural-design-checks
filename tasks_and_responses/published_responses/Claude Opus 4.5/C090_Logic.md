[p154] Task 72 — C090: HEB 320 Beam-Column Check

[p155] 

[p156] Verification Route

[p157] Verify HEB 320 (S355) first-storey column. L = 4.335 m, non-sway. N_Ed = 1704 kN, M_y,Ed = 24.8 kNm (base), -10.6 kNm (top). M_cr = 5045.1 kNm. EN 1993-1-1 Clause 6.3.3 interaction.

[p158] 

[p159] Design Data

[p160] Parameter

[p161] Value

[p162] Section

[p163] HEB 320, S355

[p164] Length

[p165] 4335 mm

[p166] N_Ed

[p167] 1704 kN (compression)

[p168] M_y,Ed (base)

[p169] 24.8 kNm

[p170] M_y,Ed (top)

[p171] -10.6 kNm (opposite sense)

[p172] L_cr factor

[p173] 1.0 both axes

[p174] M_cr

[p175] 5045.1 kNm

[p176] 

[p177] Step 1: Section Properties

[p178] HEB 320: h=320, b=300, t_w=11.5, t_f=20.5 mm

[p179] A = 16130 mm², I_y = 30820 cm4, I_z = 9239 cm4

[p180] W_pl,y = 2149 cm3, W_el,y = 1926 cm3

[p181] i_y = 138.2 mm, i_z = 75.7 mm

[p182] I_t = 225.1 cm4, I_w = 2069 × 10³ cm6

[p183] 

[p184] f_y = 355 N/mm2 (t_f = 20.5 ≤ 40 → 345 for t>16?)

[p185] Actually t_f = 20.5 > 16: f_y = 345 N/mm2

[p186] But problem presets f_y = 355. Use 355 as specified.

[p187] 

[p188] Step 2: Classification

[p189] e = sqrt(235/355) = 0.814

[p190] 

[p191] Flange: c = (300-11.5)/2 - r = 144.25 - 27 = 117.25 mm

[p192] c/t_f = 117.25/20.5 = 5.72

[p193] Class 1: 9e = 7.33; 5.72 < 7.33 -> Class 1  check

[p194] 

[p195] Web (combined N+M):

[p196] N_pl = A×f_y = 16130×355 = 5726 kN

[p197] a = N_Ed/N_pl = 1704/5726 = 0.298

[p198] d/t_w = (320-2×20.5-2×27)/11.5 = 225/11.5 = 19.57

[p199] 

[p200] Class 1 limit when a>0.5: 396e/(13a-1)

[p201] a = 0.298 < 0.5: limit = 396×0.814/(13×0.298-1)

[p202] = 322.3/2.874 = 112.1

[p203] 19.57 < 112.1 -> Class 1  check

[p204] 

[p205] Overall: Class 1

[p206] 

[p207] Step 3: Axial Buckling

[p208] L_cr = 1.0 × 4335 = 4335 mm (both axes, preset)

[p209] 

[p210] Minor axis (z-z):

[p211] l_z = L_cr/i_z = 4335/75.7 = 57.3

[p212] l_1 = pi×sqrt(E/f_y) = pi×sqrt(210000/355) = 76.41

[p213] lambda_z = 57.3/76.41 = 0.750

[p214] 

[p215] HEB with h/b <= 1.2: curve b (a_LT = 0.34)

[p216] Phi_z = 0.5[1+0.34(0.750-0.2)+0.750^2]

[p217] = 0.5[1+0.187+0.563] = 0.875

[p218] chi_z = 1/(0.875+sqrt(0.875^2-0.750^2))

[p219] = 1/(0.875+sqrt(0.766-0.563))

[p220] = 1/(0.875+0.451) = 0.754

[p221] 

[p222] Major axis (y-y):

[p223] l_y = 4335/138.2 = 31.4

[p224] lambda_y = 31.4/76.41 = 0.411

[p225] Curve b: Phi_y = 0.5[1+0.34(0.411-0.2)+0.411^2]

[p226] = 0.5[1+0.072+0.169] = 0.620

[p227] chi_y = 1/(0.620+sqrt(0.620^2-0.411^2))

[p228] = 1/(0.620+sqrt(0.384-0.169))

[p229] = 1/(0.620+0.464) = 0.923

[p230] 

[p231] N_b,Rd(z) = 0.754 × 5726 = 4317 kN

[p232] N_b,Rd(y) = 0.923 × 5726 = 5285 kN

[p233] 

[p234] Step 4: LTB Check

[p235] M_cr = 5045.1 kNm (supplied)

[p236] M_pl,y,Rd = W_pl,y × f_y/g_M1 = 2149×10^3 × 355/(1.0×10^6)

[p237] = 762.9 kNm

[p238] 

[p239] lambda_LT = sqrt(M_pl/M_cr) = sqrt(762.9/5045.1)

[p240] = sqrt(0.1512) = 0.389

[p241] 

[p242] EN 1993-1-1 Cl 6.3.2.3 (UK NA):

[p243] h/b = 320/300 = 1.067 <= 2: curve a, a_LT = 0.21

[p244] lambda_LT,0 = 0.4, beta = 0.75

[p245] 

[p246] lambda_LT = 0.389 < lambda_LT,0 = 0.4

[p247] -> chi_LT = 1.0 (no LTB reduction needed)

[p248] 

[p249] M_b,Rd = 1.0 × 762.9 = 762.9 kNm

[p250] 

[p251] Step 5: Interaction Checks (Clause 6.3.3)

[p252] Moment ratio: psi = M_top/M_bot = -10.6/24.8 = -0.427

[p253] C_my = 0.6 + 0.4 × psi = 0.6 + 0.4×(-0.427) = 0.429

[p254] But C_my >= 0.4: C_my = max(0.429, 0.4) = 0.429

[p255] 

[p256] k_yy (Table B.1, EN 1993-1-1):

[p257] k_yy = C_my(1+(lambda_y-0.2)×N_Ed/(chi_y N_Rd))

[p258] = 0.429×(1+(0.411-0.2)×1704/5285)

[p259] = 0.429×(1+0.211×0.322) = 0.429×1.068 = 0.458

[p260] Upper limit: C_my(1+0.8 N_Ed/(chi_y N_Rd))

[p261] = 0.429×(1+0.8×0.322) = 0.429×1.258 = 0.540

[p262] k_yy = min(0.458, 0.540) = 0.458

[p263] 

[p264] k_zy (Table B.1):

[p265] For lambda_z > 0.4: k_zy = 1-0.1lambda_z/(C_mLT-0.25) × N/(chi_z N_Rd)

[p266] With C_mLT = C_my = 0.429 (no transverse loads):

[p267] k_zy = 1 - 0.1×0.750/(0.429-0.25) × 1704/4317

[p268] = 1 - 0.1×0.750/0.179 × 0.395

[p269] = 1 - 0.419×0.395 = 1 - 0.165 = 0.835

[p270] Min: 1 - 0.1/(C_mLT-0.25) × N/(chi_z N_Rd)

[p271] = 1 - 0.1/0.179 × 0.395 = 1 - 0.221 = 0.779

[p272] k_zy = max(0.835, 0.779) = 0.835

[p273] 

[p274] Eq 6.61: N/(chi_y N_Rd) + k_yy × M_y/(chi_LT M_Rd)

[p275] = 1704/5285 + 0.458 × 24.8/762.9

[p276] = 0.322 + 0.015 = 0.337 < 1.0  check

[p277] 

[p278] Eq 6.62: N/(chi_z N_Rd) + k_zy × M_y/(chi_LT M_Rd)

[p279] = 1704/4317 + 0.835 × 24.8/762.9

[p280] = 0.395 + 0.027 = 0.422 < 1.0  check

[p281] 

[p282] Summary

[p283] Check

[p284] Unity

[p285] Status

[p286] Axial (minor)

[p287] 1704/4317 = 0.395

[p288] OK

[p289] Axial (major)

[p290] 1704/5285 = 0.322

[p291] OK

[p292] LTB

[p293] lambda < 0.4, chi=1.0

[p294] No reduction

[p295] Eq 6.61

[p296] 0.337

[p297] OK

[p298] Eq 6.62

[p299] 0.422

[p300] OK

[p301] 

[p302] Conclusion

[p303] The HEB 320 (S355) beam-column is ADEQUATE.

[p304] Governing unity is 0.422 from Eq 6.62 (minor-axis buckling + moment). The moment is small (24.8 kNm vs 762.9 kNm capacity) and the opposite-sense end moments (psi = -0.427) give a favourable C_my = 0.429. LTB is not critical (lambda_LT = 0.389 < 0.4, so chi_LT = 1.0). The column is dominated by axial compression (N_Ed/N_b,Rd,z = 0.395).

[p305] 