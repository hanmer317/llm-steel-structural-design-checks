[p759] C095 — Plate Girder Shear Design, Stainless Steel — Grade 1.4462

[p760] Grade 1.4462 (Duplex), Simply Supported, Point Load at Midspan

[p761] 1. Actions and Classification

[p762] Material: Stainless steel grade 1.4462 (Duplex)

[p763] (Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.2)

[p764] fy  = 460 MPa   (0.2% proof strength, t <= 25 mm)

[p765] fu  = 640 MPa   (ultimate tensile strength)

[p766] E   = 200000 MPa

[p767] G   = 76900 MPa

[p768] nu  = 0.3

[p769] Partial factors (Design Manual 3rd Ed, Section 2.3.1):

[p770] gamma_M0 = 1.1  (cross-section resistance)

[p771] gamma_M1 = 1.1  (member buckling resistance)

[p772] 1a. Cross-section geometry

[p773] Web:      hw x tw = 500 x 4 mm

[p774] Flanges:  bf x tf = 200 x 12 mm (top and bottom)

[p775] Stiffeners: 12 x 98 mm (pairs, on both sides of web)

[p776] Weld throat: a = 4 mm

[p777] Overall depth: h = hw + 2tf = 500 + 2x12 = 524 mm

[p778] Panel length:  a = L/2 = 2500/2 = 1250 mm

[p779] Aspect ratio:  a/hw = 1250/500 = 2.50

[p780] 1b. Design effects

[p781] Simply supported beam with point load at midspan:

[p782] VEd = FEd/2 = 440/2 = 220.0 kN (at each support)

[p783] MEd,max = FEd x L/4 = 440 x 2500/4 / 1000 = 275.0 kNm (at midspan)

[p784] Note: At the support, VEd = 220.0 kN and MEd = 0

[p785] At midspan,    VEd = 0 and MEd = 275.0 kNm

[p786] 1c. Section properties

[p787] Web area: Aw = hw x tw = 500 x 4 = 2000 mm2

[p788] Total area: A = 2.bf.tf + hw.tw = 2x200x12 + 500x4 = 6800 mm2

[p789] Overall depth: h = 524 mm

[p790] Iy = tw.hw^3/12 + 2.bf.tf.(hw/2+tf/2)^2 + 2.bf.tf^3/12

[p791] = 41666667 + 2x200x12x65536 + 57600

[p792] = 356297067 mm4 = 35629.7 cm4

[p793] Wel,y = Iy/(h/2) = 356297067/262 = 1359912 mm3 = 1359.9 cm3

[p794] 1d. Cross-section classification (Design Manual 3rd Ed, Table 5.2)

[p795] Modified epsilon for stainless steel:

[p796] epsilon = sqrt[(235/fy) x (E/210000)]

[p797] = sqrt[(235/460) x (200000/210000)]

[p798] = sqrt[0.5109 x 0.9524]

[p799] = 0.6975

[p800] epsilon^2 = 0.4865

[p801] eta = 1.2 (Design Manual 3rd Ed, stainless steel)

[p802] Flange (outstand in compression):

[p803] c = (bf - tw)/2 = (200 - 4)/2 = 98.0 mm

[p804] c/tf = 98.0/12 = 8.17

[p805] Class 1 limit: 9.epsilon = 9 x 0.6975 = 6.28

[p806] Class 2 limit: 10.epsilon = 6.98

[p807] Class 3 limit: 14.epsilon = 9.77

[p808] 8.17 > 6.28 -> Flange is Class 3

[p809] Web (internal part in bending):

[p810] c = hw = 500 mm

[p811] c/tw = 500/4 = 125.0

[p812] Class 1 limit: 72.epsilon = 50.2

[p813] Class 2 limit: 83.epsilon = 57.9

[p814] Class 3 limit: 124.epsilon = 86.5

[p815] 125.0 > 50.2 -> Web is Class 4

[p816] Overall section class: Class 4

[p817] Shear buckling check required when hw/tw > 72.epsilon/eta:

[p818] hw/tw = 125.0

[p819] 72.epsilon/eta = 72 x 0.6975 / 1.2 = 41.9

[p820] 125.0 > 41.9

[p821] -> Shear buckling check IS required

[p822] 2. Shear Buckling Resistance

[p823] 2a. Shear buckling coefficient

[p824] Panel aspect ratio: a/hw = 1250/500 = 2.50

[p825] a/hw >=1 -> k_tau = 5.34 + 4(hw/a)^2

[p826] k_tau = 5.34 + 4 x (500/1250)^2

[p827] = 5.980

[p828] 2b. Elastic critical shear stress

[p829] tau_cr = k_tau x pi^2 x E / [12(1-nu^2)] x (tw/hw)^2

[p830] = 5.980 x 9.8696 x 200000 / [12(1-0.3^2)] x (4/500)^2

[p831] = 5.980 x 1973921 / 10.92 x 0.00006400

[p832] = 69.18 MPa

[p833] 2c. Modified shear slenderness (Design Manual 3rd Ed, Eq 5.8)

[p834] lambda_w = 0.76 x sqrt(fy/tau_cr)

[p835] = 0.76 x sqrt(460/69.18)

[p836] = 0.76 x sqrt(6.6492)

[p837] = 0.76 x 2.5786 = 1.9597

[p838] Verification: lambda_w = (hw/tw)/(37.4.eps.sqrt(k_tau))

[p839] = 125.0/(37.4 x 0.6975 x 2.4454)

[p840] = 125.0/63.794 = 1.9594 OK

[p841] 2d. Shear buckling reduction factor

[p842] (Design Manual 3rd Ed, Table 5.3 -- Rigid end post)

[p843] Supports have transverse stiffeners -> rigid end post condition.

[p844] Threshold: 0.65/epsilon = 0.65/0.6975 = 0.9319

[p845] lambda_w = 1.9597 > 0.9319

[p846] lambda_w > 0.65/epsilon -> chi_w = 1.56/(0.91 + lambda_w)

[p847] chi_w = 1.56/(2.8697) = 0.5436

[p848] Check: chi_w <= eta = 1.2: 0.5436 <= 1.2

[p849] chi_w = 0.5436

[p850] 2e. Web contribution (Design Manual 3rd Ed, Eq 5.5)

[p851] Vbw,Rd = chi_w x fy x hw x tw / (sqrt(3) x gamma_M1)

[p852] = 0.5436 x 460 x 500 x 4 / (sqrt(3) x 1.1)

[p853] = 500115 / 1.9053

[p854] = 262492 N = 262.5 kN

[p855] 2f. Flange contribution (EN 1993-1-5, 5.4 / Design Manual 3rd Ed)

[p856] At the support, MEd = 0, so flange contribution is maximum.

[p857] Mf,Rd = Af x fy x (hw+tf) / gamma_M0

[p858] = 2400 x 460 x (500+12) / 1.1

[p859] = 565248000 / 1.1

[p860] = 513861818 Nmm = 513.9 kNm

[p861] c = a x [0.25 + 1.6.bf.tf^2.fyf / (tw.hw^2.fy)]

[p862] = 1250 x [0.25 + 1.6x200x12^2x460 / (4x500^2x460)]

[p863] = 1250 x [0.25 + 0.0461]

[p864] = 1250 x 0.2961

[p865] = 370.1 mm

[p866] Vbf,Rd = bf.tf^2.fy / (c.gamma_M1) x [1 - (MEd/Mf,Rd)^2]

[p867] = 200x12^2x460 / (370.1x1.1) x [1 - (0/513.9)^2]

[p868] = 13248000 / 407.1 x 1.0

[p869] = 32542 N = 32.5 kN

[p870] 2g. Total shear buckling resistance

[p871] Vb,Rd = Vbw,Rd + Vbf,Rd = 262.5 + 32.5 = 295.0 kN

[p872] Upper limit (Design Manual 3rd Ed):

[p873] V_max = eta x fy x hw x tw / (sqrt(3) x gamma_M1)

[p874] = 1.2 x 460 x 500 x 4 / (1.7321 x 1.1)

[p875] = 1104000 / 1.9053

[p876] = 579450 N = 579.4 kN

[p877] Vb,Rd = min(295.0, 579.4) = 295.0 kN

[p878] VEd / Vb,Rd = 220.0 / 295.0 = 74.6%

[p879] Shear buckling: VEd/Vb,Rd = 74.6% -> ADEQUATE

[p880] 3. Transverse Stiffeners

[p881] 3a. Stiffener stiffness (EN 1993-1-5, 9.3.3)

[p882] Stiffener configuration: pair of 12x98 mm plates

[p883] (one on each side of the web)

[p884] Stiffener second moment of area about web centreline:

[p885] Is = 2 x [ts.bs^3/12 + ts.bs.(tw/2 + bs/2)^2]

[p886] = 2 x [12x98^3/12 + 12x98x(4/2+98/2)^2]

[p887] = 2 x [941192 + 3058776]

[p888] = 2 x 3999968

[p889] = 7999936 mm4

[p890] Contributing web: 30.eps.tw = 30x0.6975x4 = 83.7 mm

[p891] (or panel width 2500 mm if less)

[p892] Web contribution: Is,web = 83.7 x 4^3/12 = 446 mm4

[p893] Total: Is = 8000382 mm4

[p894] a/hw = 2.50 >= sqrt(2) = 1.414

[p895] Required: Is >= 0.75.hw.tw^3

[p896] = 0.75 x 500 x 4^3

[p897] = 24000 mm4

[p898] Is,prov = 8000382 mm4 >= Is,req = 24000 mm4

[p899] -> Stiffener stiffness ADEQUATE

[p900] 3b. Stiffener crushing resistance (EN 1993-1-5, 9.4)

[p901] At support: stiffener must resist reaction VEd = 220.0 kN

[p902] Effective stiffener area (plates only):

[p903] As = 2 x bs x ts = 2 x 98 x 12 = 2352 mm2

[p904] Crushing resistance:

[p905] Nc,Rd = As x fy / gamma_M0

[p906] = 2352 x 460 / 1.1

[p907] = 1081920 / 1.1

[p908] = 983564 N = 983.6 kN

[p909] VEd/Nc,Rd = 220.0/983.6 = 22.4%

[p910] -> ADEQUATE

[p911] 3c. Stiffener flexural buckling (EN 1993-1-5, 9.4)

[p912] Buckling length: Lcr = 0.75 x hw = 0.75 x 500 = 375 mm

[p913] (stiffeners fitted to both flanges)

[p914] Effective section: stiffener plates + contributing web

[p915] As = 2x98x12 + 83.7x4 = 2687 mm2

[p916] Is = 8000382 mm4

[p917] i = sqrt(Is/As) = sqrt(8000382/2687) = 54.57 mm

[p918] Ncr = pi^2.E.Is/Lcr^2

[p919] = 9.8696 x 200000 x 8000382 / 375^2

[p920] = 112299534 N = 112299.5 kN

[p921] lambda_bar = sqrt(As.fy/Ncr) = sqrt(2687x460/112299534)

[p922] = sqrt(0.0110) = 0.1049

[p923] Buckling curve (Design Manual 3rd Ed, Table 6.1):

[p924] Welded open section -> alpha = 0.49, lambda_0 = 0.2

[p925] Phi = 0.5[1 + 0.49(0.1049-0.2) + 0.1049^2]

[p926] = 0.4822

[p927] chi = 1/[Phi + sqrt(Phi^2 - lambda^2)]

[p928] = 1.0000

[p929] Nb,Rd = chi x As x fy / gamma_M1

[p930] = 1.0000 x 2687 x 460 / 1.1

[p931] = 1123576 N = 1123.6 kN

[p932] VEd / Nb,Rd = 220.0 / 1123.6 = 19.6%

[p933] -> ADEQUATE

[p934] 4. Effective Section and M-V Interaction

[p935] 4a. Effective web properties

[p936] Web plate slenderness for bending:

[p937] k_sigma = 23.9 (pure bending, stress ratio psi = -1)

[p938] lambda_p = (hw/tw) / (28.4 x eps x sqrt(k_sigma))

[p939] = (500/4) / (28.4 x 0.6975 x sqrt(23.9))

[p940] = 125.0 / 96.85

[p941] = 1.2907

[p942] Design Manual 3rd Ed limit for stainless steel:

[p943] lambda_p > 0.651

[p944] -> Reduction factor rho = 0.4489

[p945] Effective compression zone: beff = rho x hw/2 = 0.4489 x 250 = 112.2 mm

[p946] Ineffective width: b_ineff = 250 - 112.2 = 137.8 mm

[p947] Effective section modulus: Weff,y = 1249696 mm3

[p948] 4b. Bending resistance

[p949] Section Class 4:

[p950] Mc,Rd = Weff,y x fy / gamma_M0

[p951] = 1249696 x 460 / 1.1

[p952] = 522600011 Nmm = 522.6 kNm

[p953] MEd,max / Mc,Rd = 275.0 / 522.6 = 52.6%

[p954] 4c. Bending-shear interaction (EN 1993-1-5, 7.1)

[p955] At the support: MEd = 0 kNm, VEd = 220.0 kN

[p956] -> Pure shear, no interaction required

[p957] At midspan: MEd = 275.0 kNm, VEd = 0 kN

[p958] -> Pure bending, no interaction required

[p959] Conservative evaluation at section just inside stiffened panel:

[p960] The moment varies linearly from 0 to 275.0 kNm across the panel,

[p961] while the shear remains constant at 220.0 kN.

[p962] Interaction check (EN 1993-1-5, Eq 7.1):

[p963] eta_1 = MEd/Mc,Rd = 275.0/522.6 = 0.526

[p964] eta_3 = VEd/Vbw,Rd = 220.0/262.5 = 0.838

[p965] Interaction applies when eta_3 > 0.5:

[p966] eta_3 = 0.838 > 0.5

[p967] -> Interaction IS required

[p968] Mf,Rd = 513.9 kNm (flanges-only moment resistance)

[p969] eta_1 + (1 - Mf,Rd/Mc,Rd)(2.eta_3 - 1)^2

[p970] = 0.526 + (1 - 513.9/522.6)(2x0.838 - 1)^2

[p971] = 0.526 + 0.017 x 0.457

[p972] = 0.534 <= 1.0 OK

[p973] 5. Summary and Conclusions

[p974] Summary Table

[p975] Check                                         Capacity        Util    Status

[p976] Cross-section classification                Class 4          --        OK

[p977] Shear buckling (Eq 5.5/5.2)                295.0 kN     74.6%  ADEQUATE

[p978] Bending resistance                          522.6 kNm    52.6%  ADEQUATE

[p979] Stiffener stiffness (9.3.3)             8000382 mm4          --    OK

[p980] Stiffener crushing (9.4)                   983.6 kN     22.4%  ADEQUATE

[p981] Stiffener buckling (9.4)                   1123.6 kN     19.6%  ADEQUATE

[p982] M-V interaction (7.1)                            --          --    OK

[p983] Governing design mechanism: Shear buckling (74.6%)

[p984] The stainless steel plate girder (grade 1.4462, duplex) with a

[p985] stiffened web (4x500 mm web, 12x200 mm flanges) adequately

[p986] resists the 440 kN midspan point load over a 2.5 m span.

[p987] The shear buckling resistance of 295.0 kN (web + flange

[p988] contributions) exceeds the design shear of 220.0 kN at 74.6%

[p989] utilisation.

[p990] Transverse stiffeners (12x98 mm plates in pairs) satisfy

[p991] stiffness, crushing and buckling requirements.

[p992] The bending-shear interaction is not critical due to the

[p993] separation of maximum moment (midspan) and maximum shear (supports).

[p994] OVERALL VERDICT: ADEQUATE (governing utilisation 74.6%)

[p995] References

[p996] Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.2 -- Grade 1.4462 properties

[p997] Design Manual for Structural Stainless Steel, 3rd Edition, Section 2.3.1 -- Partial factors

[p998] Design Manual for Structural Stainless Steel, 3rd Edition, Table 5.2 -- Classification

[p999] Design Manual for Structural Stainless Steel, 3rd Edition, Section 5.4.3, Eq 5.5-5.8, Table 5.3 -- Shear buckling

[p1000] EN 1993-1-5:2006, 5.2-5.4 -- Shear buckling resistance

[p1001] EN 1993-1-5:2006, 7.1 -- Bending and shear interaction

[p1002] EN 1993-1-5:2006, 9.3.3 -- Transverse stiffener stiffness

[p1003] EN 1993-1-5:2006, 9.4 -- Transverse stiffener buckling

[p1004] EN 1993-1-5:2006, Table 4.1 -- Effective width factors