[p158] C088 — IPE 450 Beam in Rigid Portal Frame — S275

[p159] Beam A-B (10 m) + Column B-C (5 m)

[p160] 1. Frame Analysis

[p161] Frame geometry:

[p162] Beam A-B: span L = 10 m (horizontal)

[p163] Column B-C: height H = 5 m (vertical)

[p164] Support conditions:

[p165] A: roller (vertical reaction only, horizontal free)

[p166] C: pin (both translations restrained, no moment)

[p167] B: rigid joint (full moment transfer)

[p168] Loading:

[p169] pEd = 12 kN/m UDL on beam A-B (top flange)

[p170] PEd = 20 kN horizontal at B (to the right)

[p171] 1a. Method: slope-deflection (elastic frame analysis)

[p172] Both members use IPE 450, same EI.

[p173] Modified stiffness (far end pinned):

[p174] Beam at B:   k_beam = 3EI/L = 3EI/10

[p175] Column at B: k_col  = 3EI/H = 3EI/5

[p176] Fixed-end moment for propped cantilever (beam):

[p177] FEM_BA = -wL^2/8 = -12 x 10^2 / 8 = -150.0 kNm (hogging)

[p178] 1b. Horizontal equilibrium

[p179] No horizontal reaction at A (roller).

[p180] Therefore HC = PEd = 20 kN (horizontal reaction at C)

[p181] Column BC (pin at base, moment at top):

[p182] VBC = MBC / H

[p183] From horizontal equilibrium: VBC = PEd = 20 kN

[p184] MBC = VBC x H = 20 x 5 = 100.0 kNm

[p185] 1c. Joint B moment equilibrium

[p186] MBA + MBC = 0

[p187] MBA = -MBC = -100.0 kNm (hogging at B end of beam)

[p188] 1d. Verification via slope-deflection

[p189] From the two equilibrium equations (moment at B + sway),

[p190] solving gives: delta = 0 (no sway, since roller at A

[p191] provides no horizontal resistance).

[p192] theta_B = 500/(3EI)

[p193] MBA = (3EI/L) x theta_B + FEM_BA

[p194] = (3EI/10) x 500/(3EI) + (-150.0) = 50 + (-150.0) = -100.0 kNm

[p195] MBC = (3EI/H) x theta_B = (3EI/5) x 500/(3EI) = 100.0 kNm

[p196] Check: MBA + MBC = -100.0 + 100.0 = 0 OK

[p197] 1e. Beam reactions and internal forces

[p198] Taking moments about B for beam A-B:

[p199] VA x L - w x L^2/2 + MBA = 0

[p200] VA = (wL^2/2 - MBA) / L = (600 - 100.0) / 10 = 50.0 kN

[p201] VB = wL - VA = 120 - 50.0 = 70.0 kN

[p202] Maximum sagging moment:

[p203] V(x) = VA - w.x = 0  =>  x = VA/w = 50.0/12 = 4.167 m

[p204] M_max = VA^2/(2w) = 50.0^2 / (2x12) = 104.2 kNm (sagging)

[p205] Moment at B: M(L) = VA x L - wL^2/2

[p206] = 50.0 x 10 - 12 x 10^2/2 = -100.0 kNm (hogging) OK

[p207] Shear force envelope:

[p208] VA = 50.0 kN, VB = -70.0 kN

[p209] VEd (governing) = 70.0 kN

[p210] Governing moment: MEd = 104.2 kNm

[p211] (maximum sagging at x = 4.17 m from A)

[p212] 2. Section Classification and Resistance

[p213] Section: IPE 450, S275

[p214] h=450, b=190, tw=9.4, tf=14.6, r=21 mm

[p215] A=9880 mm2, Iy=33740 cm4, Iz=1676 cm4

[p216] Wpl,y=1702 cm3, It=66.9 cm4, Iw=791 x10^3 cm6

[p217] fy = 275 MPa (tf = 14.6 mm <= 16 mm, EN 10025-2)

[p218] 2a. Cross-section classification (EN 1993-1-1, Table 5.2)

[p219] epsilon = sqrt(235/fy) = sqrt(235/275) = 0.9244

[p220] Flange (outstand in compression):

[p221] c = (b - tw - 2r)/2 = (190 - 9.4 - 42)/2 = 69.3 mm

[p222] c/tf = 69.3 / 14.6 = 4.75

[p223] Class 1 limit: 9 x epsilon = 8.32

[p224] 4.75 <= 8.32 -> Flange is Class 1

[p225] Web (internal part in bending):

[p226] d = h - 2tf - 2r = 450 - 29.2 - 42 = 378.8 mm

[p227] d/tw = 378.8 / 9.4 = 40.3

[p228] Class 1 limit: 72 x epsilon = 66.6

[p229] 40.3 <= 66.6 -> Web is Class 1

[p230] Overall section classification: Class 1

[p231] 2b. Preliminary bending requirement

[p232] Wpl,y,req = MEd / fy = 104.2 x 10^6 / 275 = 379 cm3

[p233] Wpl,y,provided = 1702 cm3

[p234] Wpl,y / Wpl,req = 1702 / 379 = 4.49 -> OK

[p235] 2c. Bending resistance (6.2.5)

[p236] Mc,y,Rd = Wpl,y x fy / gamma_M0

[p237] = 1702 x 10^3 x 275 / 1.0 / 10^6 = 468.1 kNm

[p238] MEd/Mc,y,Rd = 104.2 / 468.1 = 22.3%

[p239] 2d. Shear resistance (6.2.6)

[p240] Av = A - 2btf + (tw+2r)tf  (6.2.6(3)(a))

[p241] = 9880 - 2x190x14.6 + (9.4+42)x14.6

[p242] = 9880 - 5548 + 750 = 5082 mm2

[p243] Vpl,Rd = Av x fy / (sqrt(3) x gamma_M0)

[p244] = 5082 x 275 / (1.732 x 1.0) / 1000 = 806.9 kN

[p245] VEd/Vpl,Rd = 70.0 / 806.9 = 8.7%

[p246] 2e. Shear buckling (6.2.6(6))

[p247] hw/tw = (450 - 2x14.6)/9.4 = 420.8/9.4 = 44.8

[p248] Limit: 72 x epsilon / eta = 72.0 x 0.9244 / 1.0 = 66.6

[p249] 44.8 <= 66.6 -> No shear buckling check required

[p250] 2f. Effect of shear on bending (6.2.8)

[p251] VEd = 70.0 kN

[p252] 0.5 x Vpl,Rd = 0.5 x 806.9 = 403.5 kN

[p253] VEd <= 0.5 x Vpl,Rd -> Low shear, no reduction to bending resistance

[p254] Section resistance: MEd/Mc,Rd = 22.3%, VEd/Vpl,Rd = 8.7% -> OK

[p255] 3. Lateral Torsional Buckling

[p256] LTB length: L = 10 m (laterally braced at A and B)

[p257] End conditions: kz = 1.0, kw = 1.0

[p258] Loading: UDL on top flange (destabilizing)

[p259] 3a. Elastic critical moment Mcr

[p260] Using ECCS / NCCI SN003 three-factor formula:

[p261] Mcr = C1 x [pi^2.E.Iz/(kz.L)^2] x

[p262] {sqrt[(kz/kw)^2.(Iw/Iz) + (kz.L)^2.G.It/(pi^2.E.Iz)

[p263] + (C2.zg)^2] - C2.zg}

[p264] Quarter-point moments (kNm):

[p265] M1(x=0) = 0.0

[p266] M2(x=L/4) = 87.5

[p267] M3(x=L/2) = 100.0

[p268] M4(x=3L/4) = 37.5

[p269] M5(x=L) = -100.0

[p270] M_max (absolute) = 104.2 kNm (sagging at x = 4.17 m)

[p271] C1 = M_max x sqrt(14) / sqrt(2.M1^2 + 3.M2^2 + 4.M3^2 + 3.M4^2 + 2.M5^2)

[p272] = 104.2 x 3.742 / sqrt(87188)

[p273] = 389.756 / 295.3 = 1.320

[p274] C2 = 0.454 (UDL, fork supports, ECCS Table)

[p275] zg = h/2 = 450/2 = 225.0 mm (top flange loading, destabilizing)

[p276] pi^2.E.Iz / (kz.L)^2 = 347371 N

[p277] Term 1: (kz/kw)^2.(Iw/Iz) = 47196 mm2

[p278] Term 2: (kz.L)^2.G.It / (pi^2.E.Iz) = 155998 mm2

[p279] Term 3: (C2.zg)^2 = (0.454 x 225.0)^2 = 10435 mm2

[p280] sqrt[Term1 + Term2 + Term3] = sqrt[213628] = 462.2 mm

[p281] C2.zg = 0.454 x 225.0 = 102.2 mm

[p282] Mcr = C1 x 347371 x (462.2 - 102.2) / 10^6

[p283] = 1.320 x 347371 x 360.0 / 10^6 = 165.1 kNm

[p284] 3b. LTB slenderness

[p285] lambda_LT_bar = sqrt(Wpl,y x fy / Mcr)

[p286] = sqrt(1702000 x 275 / 165089871)

[p287] = sqrt(2.8351) = 1.684

[p288] 3c. LTB reduction factor (6.3.2.3, rolled sections)

[p289] h/b = 450/190 = 2.37

[p290] h/b > 2 -> Buckling curve c (Table 6.5)

[p291] alpha_LT = 0.49

[p292] lambda_LT,0 = 0.4 (recommended)

[p293] beta = 0.75 (recommended)

[p294] Phi_LT = 0.5[1 + alpha_LT(lambda_LT - lambda_LT,0) + beta.lambda_LT^2]

[p295] = 0.5[1 + 0.49(1.684 - 0.4) + 0.75 x 1.684^2]

[p296] = 0.5[1 + 0.6291 + 2.1263] = 1.8777

[p297] chi_LT = 1 / [Phi_LT + sqrt(Phi_LT^2 - beta.lambda_LT^2)]

[p298] = 1 / [1.8777 + sqrt(3.5257 - 2.1263)]

[p299] = 1 / [1.8777 + 1.1830] = 0.3267

[p300] Check: chi_LT <= 1.0 and chi_LT <= 1/lambda_LT^2 = 0.3527

[p301] chi_LT = 0.3267

[p302] 3d. Modification factor f (6.3.2.3(2))

[p303] kc = 1/C1 = 1/1.320 = 0.758 (general moment diagram)

[p304] f = 1 - 0.5(1-kc)[1 - 2(lambda_LT - 0.8)^2]

[p305] = 1 - 0.5(1-0.758)[1 - 2(1.684 - 0.8)^2]

[p306] = 1 - 0.5 x 0.2424 x [1 - 2 x 0.7811]

[p307] = 1 - 0.5 x 0.2424 x -0.5621 = 1.0681

[p308] f = min(1.0681, 1.0) = 1.000

[p309] chi_LT,mod = chi_LT / f = 0.3267 / 1.000 = 0.3267

[p310] 3e. LTB design resistance

[p311] Mb,Rd = chi_LT,mod x Wpl,y x fy / gamma_M1

[p312] = 0.3267 x 1702 x 10^3 x 275 / 1.0 / 10^6

[p313] = 152.9 kNm

[p314] MEd = 104.2 kNm

[p315] MEd / Mb,Rd = 104.2 / 152.9 = 68.1%

[p316] LTB check: MEd/Mb,Rd = 68.1% -> ADEQUATE

[p317] 4. Summary and Conclusions

[p318] Summary Table

[p319] Check                                         Capacity        Util    Status

[p320] Cross-section classification                   Class 1          --        OK

[p321] Bending resistance (6.2.5)                   468.1 kNm       22.3%        OK

[p322] Shear resistance (6.2.6)                      806.9 kN        8.7%        OK

[p323] Shear-bending interaction (6.2.8)                   --   Low shear        OK

[p324] Shear buckling (6.2.6(6))                   66.6 limit        44.8        OK

[p325] LTB resistance (6.3.2.3)                     152.9 kNm       68.1%  ADEQUATE

[p326] Governing design mechanism: Lateral torsional buckling (68.1%)

[p327] The IPE 450 beam in the rigid-jointed frame is governed by LTB

[p328] resistance at 68.1% utilisation. The beam spans 10 m between

[p329] lateral restraint points with a non-uniform moment distribution

[p330] (sagging maximum of 104.2 kNm and hogging of 100.0 kNm at B).

[p331] Top flange loading from the UDL reduces the elastic critical

[p332] moment by lowering Mcr from 206.7 kNm (shear centre loading)

[p333] to 165.1 kNm (top flange loading).

[p334] Cross-section resistance is not critical (bending: 22.3%,

[p335] shear: 8.7%).

[p336] OVERALL VERDICT: ADEQUATE (governing utilisation 68.1%)

[p337] References

[p338] EN 1993-1-1:2005, 5.2 -- Classification of cross-sections, Table 5.2

[p339] EN 1993-1-1:2005, 6.2.5 -- Bending resistance

[p340] EN 1993-1-1:2005, 6.2.6 -- Shear resistance

[p341] EN 1993-1-1:2005, 6.2.8 -- Bending and shear interaction

[p342] EN 1993-1-1:2005, 6.3.2.3 -- LTB for rolled sections, Table 6.5

[p343] ECCS Publication 119 / NCCI SN003 -- C1, C2 factors for Mcr

[p344] EN 10025-2 -- S275 material properties

[p345] EN 10365 -- IPE 450 section properties

[p346] 