[p888] C089 — IPE 360 Beam-Column — Method 2 Interaction, S355

[p889] 6.0 m sway frame column, S355

[p890] 1. Critical Section and Classification

[p891] 1a. IPE 360 cross-section properties

[p892] h   = 360 mm       b   = 170 mm

[p893] tw  = 8.0 mm       tf  = 12.7 mm

[p894] r   = 18 mm        hw  = h - 2tf = 334.6 mm

[p895] A   = 7273 mm2

[p896] Iy  = 16270 cm4      Iz  = 1043 cm4

[p897] Wpl,y = 1019 cm3   Wel,y = 904 cm3

[p898] It  = 37.32 cm4     Iw  = 313 x10^9 mm6

[p899] iy  = 149.6 mm        iz  = 37.87 mm

[p900] 1b. Material: S355 (tf = 12.7 mm <= 16 mm)

[p901] fy = 355 MPa, E = 210000 MPa, G = 81000 MPa

[p902] epsilon = sqrt(235/355) = 0.8136

[p903] 1c. Design loading

[p904] NEd = 280 kN (constant compression)

[p905] Moment: linear from 0 (base A) to 220 kNm (top C)

[p906] VEd neglected (as stated)

[p907] 1d. Buckling lengths

[p908] Lcr,y = 6000 mm (sway frame, 5.2.2(7)b, system length)

[p909] Lcr,z = 3000 mm (braced at base, mid-height, top)

[p910] 1e. Cross-section classification at top C (EN 1993-1-1, Table 5.2)

[p911] Governing section: top C (MEd = 220 kNm, NEd = 280 kN)

[p912] Flange (outstand, Table 5.2 Sheet 2):

[p913] c = b/2 - tw/2 - r = 85.0 - 4.0 - 18 = 63.0 mm

[p914] c/tf = 63.0/12.7 = 4.96

[p915] Class 1 limit: 9*epsilon = 7.32

[p916] 4.96 <= 7.32 -> Flange is Class 1

[p917] Web (internal, compression + bending, Table 5.2 Sheet 1):

[p918] c = h - 2tf - 2r = 360 - 25.4 - 36 = 298.6 mm

[p919] c/tw = 298.6/8.0 = 37.33

[p920] Plastic neutral axis parameter:

[p921] alpha = 0.5 + NEd/(2 x fy x tw x c)

[p922] = 0.5 + 280000/(2 x 355 x 8.0 x 298.6)

[p923] = 0.5 + 280000/1696048

[p924] = 0.5 + 0.1651

[p925] = 0.6651

[p926] alpha > 0.5: Class 1 limit = 396*epsilon/(13*alpha - 1)

[p927] = 396 x 0.8136 / (13 x 0.6651 - 1)

[p928] = 322.19 / 7.646

[p929] = 42.14

[p930] c/tw = 37.33 <= 42.14 -> Web is Class 1

[p931] Cross-section is Class 1

[p932] 2. Critical Cross-section Resistance

[p933] 2a. Characteristic resistances

[p934] NRk = A x fy = 7273 x 355 = 2581915 N = 2581.9 kN

[p935] My,Rk = Wpl,y x fy = 1019 x 10^3 x 355 = 361745000 Nmm = 361.7 kNm

[p936] Npl,Rd = NRk/gamma_M0 = 2581.9/1.0 = 2581.9 kN

[p937] Mpl,Rd = My,Rk/gamma_M1 = 361.7/1.0 = 361.7 kNm

[p938] 2b. Combined N + M resistance (EN 1993-1-1, 6.2.9.1)

[p939] n = NEd/Npl,Rd = 280/2581.9 = 0.1084

[p940] a = (A - 2btf)/A = (7273 - 2 x 170 x 12.7)/7273

[p941] = (7273 - 4318)/7273 = 2955/7273 = 0.4063

[p942] n = 0.1084 <= a = 0.4063

[p943] -> No reduction of plastic moment resistance (Eq 6.36)

[p944] MN,y,Rd = 361.7 kNm

[p945] MEd / MN,y,Rd = 220 / 361.7 = 60.8%

[p946] -> ADEQUATE

[p947] 3. Member Buckling Reductions

[p948] 3a. Flexural buckling about y-y (EN 1993-1-1, 6.3.1)

[p949] Ncr,y = pi^2.E.Iy / Lcr,y^2

[p950] = 9.8696 x 210000 x 16270e4 / 6000^2

[p951] = 9367077 N = 9367.1 kN

[p952] lambda_y = sqrt(A.fy / Ncr,y) = sqrt(2581915 / 9367077) = 0.5250

[p953] (Check: Lcr,y/iy = 6000/149.6 = 40.1; lambda_1 = 93.9*eps = 76.4;

[p954] lambda_bar = 40.1/76.4 = 0.5251) -- consistent

[p955] Buckling curve (Table 6.2): h/b = 2.12 > 1.2, tf <= 40

[p956] About y-y: curve a -> alpha = 0.21

[p957] Phi_y = 0.5[1 + alpha(lambda - 0.2) + lambda^2]

[p958] = 0.5[1 + 0.21 x (0.5250 - 0.2) + 0.5250^2]

[p959] = 0.5[1 + 0.0683 + 0.2756]

[p960] = 0.6719

[p961] chi_y = 1/(Phi + sqrt(Phi^2 - lambda^2))

[p962] = 1/(0.6719 + sqrt(0.4515 - 0.2756))

[p963] = 1/(0.6719 + 0.4194)

[p964] = 0.9163

[p965] Nb,Rd,y = chi_y x NRk/gamma_M1 = 0.9163 x 2581.9/1.0 = 2365.9 kN

[p966] 3b. Flexural buckling about z-z (EN 1993-1-1, 6.3.1)

[p967] Ncr,z = pi^2.E.Iz / Lcr,z^2

[p968] = 9.8696 x 210000 x 1043e4 / 3000^2

[p969] = 2401933 N = 2401.9 kN

[p970] lambda_z = sqrt(A.fy / Ncr,z) = sqrt(2581915 / 2401933) = 1.0368

[p971] Buckling curve (Table 6.2): About z-z: curve b -> alpha = 0.34

[p972] Phi_z = 0.5[1 + 0.34 x (1.0368 - 0.2) + 1.0368^2]

[p973] = 0.5[1 + 0.2845 + 1.0749]

[p974] = 1.1797

[p975] chi_z = 1/(1.1797 + sqrt(1.3917 - 1.0749))

[p976] = 1/(1.1797 + 0.5629)

[p977] = 0.5739

[p978] Nb,Rd,z = chi_z x NRk/gamma_M1 = 0.5739 x 2581.9/1.0 = 1481.7 kN

[p979] 3c. Lateral-torsional buckling (EN 1993-1-1, 6.3.2.3)

[p980] Governing segment: B to C (top half, 3.0 m)

[p981] M at B = 220 x 3000/6000 = 110.0 kNm

[p982] M at C = 220.0 kNm

[p983] psi = 110.0/220.0 = 0.5000

[p984] C1 = 1.75 - 1.05.psi + 0.3.psi^2

[p985] = 1.75 - 1.05 x 0.5000 + 0.3 x 0.5000^2

[p986] = 1.75 - 0.5250 + 0.0750

[p987] = 1.3000

[p988] Mcr = C1 x (pi^2.E.Iz/Lcr^2) x sqrt(Iw/Iz + Lcr^2.G.It/(pi^2.E.Iz))

[p989] pi^2.E.Iz/Lcr^2 = 2401933 Nmm

[p990] Iw/Iz = 30009.59 mm^2

[p991] Lcr^2.G.It/(pi^2.E.Iz) = 12585.36 mm^2

[p992] Mcr = 1.3000 x 2401933 x sqrt(30009.59 + 12585.36)

[p993] = 1.3000 x 2401933 x 206.39

[p994] = 644441147 Nmm = 644.4 kNm

[p995] lambda_LT = sqrt(Wpl,y.fy / Mcr) = sqrt(361745000 / 644441147) = 0.7492

[p996] Buckling curve (Table 6.5): h/b = 2.12 > 2, rolled -> curve c

[p997] alpha_LT = 0.49

[p998] lambda_LT,0 = 0.4 (EN recommended)

[p999] beta = 0.75 (EN recommended)

[p1000] Phi_LT = 0.5[1 + alpha_LT(lambda_LT - lambda_LT,0) + beta.lambda_LT^2]

[p1001] = 0.5[1 + 0.49 x (0.7492 - 0.4) + 0.75 x 0.7492^2]

[p1002] = 0.5[1 + 0.1711 + 0.4210]

[p1003] = 0.7961

[p1004] chi_LT = 1/(Phi_LT + sqrt(Phi_LT^2 - beta.lambda_LT^2))

[p1005] = 1/(0.7961 + sqrt(0.6337 - 0.4210))

[p1006] = 1/(0.7961 + 0.4612)

[p1007] = 0.7954

[p1008] 3d. Modification factor f (EN 1993-1-1, 6.3.2.3, Eq 6.58)

[p1009] kc = 1/C1 = 1/1.3000 = 0.7692 (Table 6.6, linear moment)

[p1010] f = 1 - 0.5(1 - kc)[1 - 2(lambda_LT - 0.8)^2]

[p1011] = 1 - 0.5(1 - 0.7692)[1 - 2(0.7492 - 0.8)^2]

[p1012] = 1 - 0.5 x 0.2308 x [1 - 2 x 0.002579]

[p1013] = 1 - 0.1154 x 0.994843

[p1014] = 0.8852

[p1015] f = 0.8852

[p1016] chi_LT,mod = chi_LT / f = 0.7954 / 0.8852 = 0.8985

[p1017] Check: chi_LT,mod <= 1.0 and <= 1/lambda_LT^2 = 1.7815 -> OK

[p1018] Mb,Rd = chi_LT,mod x My,Rk / gamma_M1

[p1019] = 0.8985 x 361.7 / 1.0

[p1020] = 325.0 kNm

[p1021] 4. Interaction Checks (Annex B, Method 2)

[p1022] 4a. Equivalent moment factors (EN 1993-1-1, Annex B, Table B.3)

[p1023] For Cmy (y-y bending, full member):

[p1024] Moment linear from 0 at A to 220 kNm at C

[p1025] psi_y = 0/220 = 0.0

[p1026] Cmy = 0.6 + 0.4.psi = 0.6 + 0.4 x 0.0 = 0.60 (>= 0.4) ✓

[p1027] For CmLT (LTB, governing segment B-C):

[p1028] Moment linear from 110.0 to 220.0 kNm

[p1029] psi_LT = 0.5000

[p1030] CmLT = 0.6 + 0.4.psi = 0.6 + 0.4 x 0.5000 = 0.80 (>= 0.4) ✓

[p1031] 4b. Interaction factors (Annex B, Table B.1/B.2, Class 1/2)

[p1032] NEd/(chi_y.NRk/gamma_M1) = 280/(0.9163 x 2581.9/1.0)

[p1033] = 280/2365.9 = 0.1183

[p1034] NEd/(chi_z.NRk/gamma_M1) = 280/(0.5739 x 2581.9/1.0)

[p1035] = 280/1481.7 = 0.1890

[p1036] kyy (Table B.1):

[p1037] kyy = Cmy x [1 + (lambda_y - 0.2) x NEd/(chi_y.NRk/gamma_M1)]

[p1038] = 0.60 x [1 + (0.5250 - 0.2) x 0.1183]

[p1039] = 0.60 x [1 + 0.0385]

[p1040] = 0.60 x 1.0385 = 0.6231

[p1041] Upper limit: Cmy x [1 + 0.8 x NEd/(chi_y.NRk/gamma_M1)]

[p1042] = 0.60 x [1 + 0.8 x 0.1183]

[p1043] = 0.60 x 1.0947 = 0.6568

[p1044] kyy = min(0.6231, 0.6568) = 0.6231

[p1045] kzy (Table B.2):

[p1046] lambda_z = 1.0368 >= 0.4

[p1047] kzy = max[1 - 0.1.lambda_z/(CmLT-0.25) x n_z,

[p1048] 1 - 0.1/(CmLT-0.25) x n_z]

[p1049] kzy_1 = 1 - 0.1 x 1.0368/(0.80 - 0.25) x 0.1890

[p1050] = 1 - 0.1 x 1.0368/0.55 x 0.1890

[p1051] = 1 - 0.0356 = 0.9644

[p1052] kzy_2 = 1 - 0.1/(0.80 - 0.25) x 0.1890

[p1053] = 1 - 0.1/0.55 x 0.1890

[p1054] = 1 - 0.0344 = 0.9656

[p1055] kzy = max(0.9644, 0.9656) = 0.9656

[p1056] 4c. Interaction expressions (EN 1993-1-1, Eq 6.61 and 6.62)

[p1057] chi_LT,mod.My,Rk/gamma_M1 = 0.8985 x 361.7 / 1.0

[p1058] = 325.0 kNm

[p1059] Eq 6.61:

[p1060] NEd/(chi_y.NRk/gM1) + kyy x My,Ed/(chi_LT,mod.My,Rk/gM1) <= 1.0

[p1061] = 280/2365.9 + 0.6231 x 220/325.0

[p1062] = 0.1183 + 0.6231 x 0.6769

[p1063] = 0.1183 + 0.4217

[p1064] = 0.5401 <= 1.0 -> ADEQUATE (54.0%)

[p1065] Eq 6.62:

[p1066] NEd/(chi_z.NRk/gM1) + kzy x My,Ed/(chi_LT,mod.My,Rk/gM1) <= 1.0

[p1067] = 280/1481.7 + 0.9656 x 220/325.0

[p1068] = 0.1890 + 0.9656 x 0.6769

[p1069] = 0.1890 + 0.6536

[p1070] = 0.8426 <= 1.0 -> ADEQUATE (84.3%)

[p1071] 5. Summary and Conclusions

[p1072] Summary Table

[p1073] Check                                           Utilisation    Status

[p1074] Cross-section class                            Class 1        --

[p1075] Cross-section N+M (6.2.9.1)                   60.8%        ADEQUATE

[p1076] Flexural buckling y-y  chi_y = 0.9163      11.8%        ADEQUATE

[p1077] Flexural buckling z-z  chi_z = 0.5739      18.9%        ADEQUATE

[p1078] LTB (modified)  chi_LT,mod = 0.8985   67.7%        ADEQUATE

[p1079] Interaction Eq 6.61                            54.0%        ADEQUATE

[p1080] Interaction Eq 6.62                            84.3%        ADEQUATE

[p1081] Governing check: Eq 6.62 (84.3%)

[p1082] The IPE 360 column in S355 steel is ADEQUATE for the

[p1083] combined compression (NEd = 280 kN) and major-axis bending

[p1084] (My,Ed = 220 kNm) using Method 2 (Annex B) interaction.

[p1085] The weak-axis flexural buckling (chi_z = 0.5739) governs the

[p1086] axial resistance, while the modified LTB reduction (chi_LT,mod = 0.8985)

[p1087] gives adequate bending resistance for the laterally restrained segments.

[p1088] OVERALL VERDICT: ADEQUATE (governing Eq 6.62 at 84.3%)

[p1089] References

[p1090] EN 1993-1-1:2005, 5.2.2(7)b -- Sway frame, system length approach

[p1091] EN 1993-1-1:2005, 5.5 / Table 5.2 -- Cross-section classification

[p1092] EN 1993-1-1:2005, 6.2.9.1, Eq 6.36 -- N+M cross-section resistance

[p1093] EN 1993-1-1:2005, 6.3.1, Table 6.1 -- Flexural buckling curves

[p1094] EN 1993-1-1:2005, 6.3.1, Table 6.2 -- Buckling curve selection

[p1095] EN 1993-1-1:2005, 6.3.2.3, Eq 6.57-6.58 -- LTB, rolled sections method

[p1096] EN 1993-1-1:2005, Table 6.5 -- LTB buckling curve selection

[p1097] EN 1993-1-1:2005, Table 6.6 -- kc correction factor

[p1098] EN 1993-1-1:2005, Annex B -- Interaction factors (Method 2)

[p1099] EN 1993-1-1:2005, Annex B, Table B.1 -- kyy factor

[p1100] EN 1993-1-1:2005, Annex B, Table B.2 -- kzy factor

[p1101] EN 1993-1-1:2005, Annex B, Table B.3 -- Cm factors

[p1102] ENV 1993-1-1:1992, Annex F -- C1 for end moments

[p1103] EN 10025-2 -- Material properties for S355