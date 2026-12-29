[p157] Task 82 — C116: Equal Depth Moment Joint

[p158] 

[p159] Verification Route

[p160] Verify equal-depth moment joint. 610x229x125 UKB S355 both sides. V=400 kN, M=400 kNm per side. 15mm fin plate, 500mm deep, 7 bolts. Lower flange PPBW a=12mm. C-weld for plate attachment. SS EN 1993-1-8.

[p161] 

[p162] Design Data

[p163] Parameter

[p164] Value

[p165] Beams

[p166] 610 x 229 x 125 UKB, S355

[p167] V_Ed

[p168] 400 kN, M_Ed = 400 kNm per side

[p169] Fin plate

[p170] 500 x 15 mm S355, 7 bolts at 60mm pitch

[p171] Bolts

[p172] M20 cl 8.8, 22mm holes, bearing type

[p173] End distances

[p174] 70mm upper, bolt span=360mm

[p175] Bolt line

[p176] 80mm from plate attach

[p177] Lower flange

[p178] PPBW a=12mm, full width

[p179] C-weld

[p180] b=88.55, d=573, n=15, a=4.2mm, e=162.62mm

[p181] 

[p182] 610 x 229 x 125 UKB Properties

[p183] h=612.2, b=229.0, t_f=19.6, t_w=11.9, r=12.7 mm

[p184] A = 15930 mm2

[p185] f_y = 345 N/mm2 (t_f=19.6>16), f_u = 510 N/mm2

[p186] 

[p187] Step 1: Force Distribution

[p188] Moment transferred by flanges, shear by fin plate.

[p189] Flange force: F_f = M/(h-t_f) = 400×10^3/(612.2-19.6)

[p190] = 400000/592.6 = 675.0 kN

[p191] 

[p192] Step 2: Eccentric Bolt Group

[p193] 7 bolts, 60mm pitch. Bolt span = 6×60 = 360mm.

[p194] Upper end dist = 70mm. Lower end dist = 500-360-70 = 70mm.

[p195] y from centroid: -180,-120,-60,0,+60,+120,+180 mm

[p196] 

[p197] Eccentricity = 80 mm (bolt line to plate attach)

[p198] M = V × e = 400 × 80 = 32 kNm

[p199] 

[p200] Sum(y^2) = 2(180^2+120^2+60^2) = 2(32400+14400+3600)

[p201] = 100800 mm2

[p202] 

[p203] Direct: V/7 = 400/7 = 57.1 kN

[p204] Moment (horiz at extreme): F_M = 32×10^3×180/100800

[p205] = 5760000/100800 = 57.1 kN

[p206] 

[p207] Resultant: F_r = sqrt(57.1^2+57.1^2) = 80.8 kN

[p208] 

[p209] F_v,Rd = 94.1 kN

[p210] Unity = 80.8/94.1 = 0.859  OK

[p211] 

[p212] Step 3: Bearing — Plate 15mm

[p213] End bolt (e_1=70): alpha_d = min(70/66, 1.0) = 1.0

[p214] k_1 = min(2.8×60/22-1.7, 2.5) = min(5.94, 2.5) = 2.5

[p215] 

[p216] F_b,Rd = 2.5×1.0×510×20×15/(1.25×10^3) = 306.0 kN

[p217] 80.8/306.0 = 0.264  OK

[p218] 

[p219] Step 4: Plate Checks

[p220] Gross shear: A_v = 500×15 = 7500 mm2

[p221] V_Rd = 7500×345/(sqrt(3)×10^3) = 1493 kN >> 400  OK (0.268)

[p222] 

[p223] Net shear: A_net = (500-7×22)×15 = 346×15 = 5190 mm2

[p224] V_net = 0.9×5190×510/(sqrt(3)×1.25×10^3)

[p225] = 2382000/2165 = 1100 kN >> 400  OK (0.364)

[p226] 

[p227] Block tearing:

[p228] A_nt = (60-22/2)×15 = 49×15 = 735 mm2

[p229] A_nv = (500-70-6.5×22)×15 = (500-70-143)×15 = 287×15 = 4305 mm2

[p230] V_eff = 510×735/1250 + 345×4305/1732

[p231] = 299.9 + 857.5 = 1157 kN >> 400  OK (0.346)

[p232] 

[p233] Step 5: Secondary Flange Force & PPBW Check

[p234] F_f = 675.0 kN (tension in lower flange)

[p235] 

[p236] Lower flange PPBW: a = 12 mm, width = 229.0 mm

[p237] Weld area = 12 × 229.0 = 2748 mm2

[p238] 

[p239] Normal stress on throat: sigma = 675×10^3/2748 = 245.6 N/mm2

[p240] 

[p241] For normal force on throat (Cl 4.7.2):

[p242] sigma_perp = sigma = 245.6 N/mm2

[p243] tau_perp = 0 (normal force)

[p244] 

[p245] Eq 4.1: sqrt(sigma^2 + 3×0) = 245.6 N/mm2

[p246] Limit: f_u/(beta_w×gamma_M2) = 510/(0.9×1.25) = 453.3

[p247] Unity = 245.6/453.3 = 0.542  OK

[p248] 

[p249] sigma_perp limit: 0.9×510/1.25 = 367.2

[p250] 245.6 < 367.2  OK

[p251] 

[p252] Step 6: C-Shaped Weld

[p253] Each C-weld takes V/2 = 200 kN at e = 162.62 mm

[p254] b=88.55, d=573, n=15, a=4.2 mm

[p255] 

[p256] Effective vertical = 573-2×15 = 543 mm

[p257] Effective returns = 2×(88.55-15) = 147.1 mm

[p258] Total L = 543+147.1 = 690.1 mm

[p259] 

[p260] Direct shear: tau_v = 200×10^3/(4.2×690.1) = 69.0 N/mm2

[p261] 

[p262] Eccentric moment: M = 200 × 162.62 = 32524 kNmm = 32.52 kNm

[p263] 

[p264] I_x approx = 543^3/12 + 2×73.55×(573/2)^2

[p265] = 1.334×10^7 + 2×73.55×82082 = 1.334×10^7+1.208×10^7

[p266] = 2.542×10^7 mm3

[p267] 

[p268] tau_M (at y=573/2=286.5):

[p269] = M×y_max/(a×I_x) = 32.52×10^6×286.5/(4.2×2.542×10^7)

[p270] = 9.32×10^9/1.068×10^8 = 87.3 N/mm2

[p271] 

[p272] Resultant: tau_r = sqrt(69.0^2+87.3^2) = 111.3 N/mm2

[p273] Limit: 261.8 N/mm2 (S355)

[p274] Unity = 111.3/261.8 = 0.425  OK

[p275] 

[p276] Summary

[p277] Check

[p278] Unity

[p279] Status

[p280] Bolt group shear

[p281] 0.859

[p282] OK

[p283] Bearing

[p284] 0.264

[p285] OK

[p286] Plate gross shear

[p287] 0.268

[p288] OK

[p289] Plate net shear

[p290] 0.364

[p291] OK

[p292] Block tearing

[p293] 0.346

[p294] OK

[p295] Lower flange PPBW

[p296] 0.542

[p297] OK

[p298] C-shaped weld

[p299] 0.425

[p300] OK

[p301] 

[p302] Conclusion

[p303] Equal depth moment joint is ADEQUATE.

[p304] Governing check is bolt group shear at 0.859 unity, driven by the 400 kN shear with 80 mm eccentricity to the 7-bolt group. The lower flange PPBW passes at 0.542 for 675 kN tension from 400 kNm moment. All plate checks and C-weld pass comfortably.

[p305] 