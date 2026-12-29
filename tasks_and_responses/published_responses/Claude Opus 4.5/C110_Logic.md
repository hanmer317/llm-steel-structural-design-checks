[p199] Task 77 — C110: Tension Rod Weld Verification

[p200] 

[p201] Verification Route

[p202] Verify two weld options joining 50 mm dia S275 tension rod to plate. F=200 kN, design weld force = 400 kN. Option 1: flare bevel groove, a=3R/8. Option 2: slotted rod, four fillet welds. SS EN 1993-1-8.

[p203] 

[p204] Design Data

[p205] Parameter

[p206] Value

[p207] Rod

[p208] 50 mm dia, S275, f_y=275 MPa

[p209] Applied tension

[p210] 200 kN

[p211] Design weld force

[p212] 400 kN (2x applied)

[p213] Option 1

[p214] Flare bevel, a=3R/8=9.375mm, 2x150mm runs

[p215] Option 2

[p216] 4 fillet welds, 100mm each, a=5mm

[p217] f_u (S275)

[p218] 430 N/mm2

[p219] 

[p220] Step 1: Rod Gross Section Check

[p221] A_rod = pi/4 x 50^2 = 1963.5 mm2

[p222] N_pl,Rd = A x f_y / gamma_M0 = 1963.5 x 275 / (1.0 x 10^3)

[p223] = 540.0 kN > 200 kN  OK (unity 0.370)

[p224] 

[p225] Step 2: Option 1 — Flare Bevel Groove Weld

[p226] Rod radius R = 25 mm

[p227] Effective throat a = 3R/8 = 3x25/8 = 9.375 mm

[p228] Two longitudinal runs, each L = 150 mm

[p229] Eccentricity e = R = 25 mm (one radius)

[p230] 

[p231] Design weld force F_w = 400 kN

[p232] 

[p233] SS EN 1993-1-8 Cl 4.5.3 (directional method):

[p234] beta_w = 0.85 (S275)

[p235] f_vw,d = f_u/(sqrt(3) x beta_w x gamma_M2)

[p236] = 430/(1.732 x 0.85 x 1.25) = 233.8 N/mm2

[p237] 

[p238] Total weld area = 2 x 150 x 9.375 = 2812.5 mm2

[p239] 

[p240] Direct stress: sigma_direct = 400x10^3/2812.5 = 142.2 N/mm2

[p241] 

[p242] Eccentric moment: M = F x e = 400 x 25 = 10000 kNmm = 10 kNm

[p243] Section modulus of weld group:

[p244] S = 2 x (a x L^2/6) = 2 x 9.375 x 150^2/6

[p245] = 2 x 35156 = 70312 mm3

[p246] sigma_M = M/S = 10x10^6/70312 = 142.2 N/mm2

[p247] 

[p248] Combined (max at one side):

[p249] sigma_max = 142.2 + 142.2 = 284.4 N/mm2

[p250] 

[p251] With angle 45 degrees to throat plane:

[p252] EN 1993-1-8 Eq 4.1:

[p253] sigma_perp = sigma_max x sin45 = 284.4 x 0.707 = 201.1

[p254] tau_perp = sigma_max x cos45 = 284.4 x 0.707 = 201.1

[p255] tau_parallel = 0 (longitudinal welds carry axial only)

[p256] 

[p257] Check 1: sqrt(sigma_perp^2 + 3(tau_perp^2+tau_par^2))

[p258] = sqrt(201.1^2 + 3x201.1^2)

[p259] = sqrt(4x201.1^2) = 2x201.1 = 402.2 N/mm2

[p260] Limit: f_u/(beta_w x gamma_M2) = 430/(0.85x1.25) = 404.7

[p261] Unity = 402.2/404.7 = 0.994  OK (marginal)

[p262] 

[p263] Check 2: sigma_perp <= 0.9 f_u/gamma_M2

[p264] = 0.9x430/1.25 = 309.6 N/mm2

[p265] 201.1 < 309.6  OK

[p266] 

[p267] Step 3: Option 2 — Slotted Rod Fillet Welds

[p268] 4 longitudinal fillet welds, each L=100mm, a=5mm

[p269] Symmetric about plate → no eccentricity.

[p270] 

[p271] F_w = 400 kN

[p272] Total weld area = 4 x 100 x 5 = 2000 mm2

[p273] 

[p274] Stress on each weld (longitudinal shear only):

[p275] tau_parallel = F_w / (4 x 100 x 5) = 400x10^3/2000

[p276] = 200.0 N/mm2

[p277] 

[p278] sigma_perp = 0, tau_perp = 0

[p279] 

[p280] Check 1: sqrt(0 + 3(0 + 200^2)) = sqrt(3) x 200

[p281] = 346.4 N/mm2

[p282] Limit: 404.7 N/mm2

[p283] Unity = 346.4/404.7 = 0.856  OK

[p284] 

[p285] Check 2: sigma_perp = 0 < 309.6  trivially OK

[p286] 

[p287] Long joint reduction (EN 1993-1-8 Cl 4.11):

[p288] L_j = 100 mm, 150d = 150x ... not applicable

[p289] (joint length << 150 x throat, so no reduction)

[p290] 

[p291] Summary

[p292] Check

[p293] Unity

[p294] Status

[p295] Rod gross section

[p296] 0.370

[p297] OK

[p298] Option 1: flare groove

[p299] 0.994

[p300] OK (marginal)

[p301] Option 2: fillet welds

[p302] 0.856

[p303] OK

[p304] 

[p305] Conclusion

[p306] Both weld options are ADEQUATE.

[p307] The rod gross section is adequate (unity 0.370). Option 1 (flare bevel groove) passes marginally at 0.994 unity due to the eccentricity moment doubling the weld stress. Option 2 (slotted rod with four symmetric fillet welds) is more efficient at 0.856, benefiting from symmetric load transfer with no eccentricity.

[p308] 