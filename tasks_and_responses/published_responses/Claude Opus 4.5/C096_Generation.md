[p45] C096 — Concentrated Transverse Force — UKB 610×229×101, S275

[p46] Grade 1.4462 (Duplex), 12×200 flanges, 4×500 web

[p47] 1. Actions and Classification

[p48] 1a. Material properties (Design Manual 3rd Ed, Table 2.2)

[p49] Material: Stainless steel grade 1.4462 (Duplex)

[p50] fy  = 460 MPa   (0.2% proof strength, t <= 25 mm)

[p51] fu  = 640 MPa   (ultimate tensile strength)

[p52] E   = 200000 MPa (Young's modulus, Table 2.3)

[p53] Partial factors (Design Manual 3rd Ed, Section 2.3.1):

[p54] gamma_M0 = 1.1  (cross-section resistance)

[p55] gamma_M1 = 1.1  (member buckling/plate buckling)

[p56] 1b. Section geometry

[p57] Flanges:  12 x 200 mm

[p58] Web:      4 x 500 mm

[p59] Overall depth: h = 500 + 2 x 12 = 524 mm

[p60] 1c. Actions at midspan (simply supported, point load at midspan)

[p61] FEd = 110.0 kN (concentrated force through 12 mm plate)

[p62] Span L = 2500 mm

[p63] MEd = FEd x L / 4 = 110.0 x 2500 / 4

[p64] = 68.75 kNm = 68.75 kNm

[p65] VEd = FEd / 2 = 110.0 / 2 = 55.0 kN

[p66] 1d. Cross-section classification (Design Manual 3rd Ed, Table 5.2)

[p67] Modified epsilon for stainless steel:

[p68] epsilon = sqrt[(235/fy) x (E/210000)]

[p69] = sqrt[(235/460) x (200000/210000)]

[p70] = sqrt[0.5109 x 0.9524] = 0.6975

[p71] Web (internal element in bending):

[p72] c/t = 500 / 4 = 125.0

[p73] Class 1 limit: 72.epsilon = 72 x 0.6975 = 50.22

[p74] Class 2 limit: 76.epsilon = 76 x 0.6975 = 53.01

[p75] Class 3 limit: 90.epsilon = 90 x 0.6975 = 62.78

[p76] 125.0 > 62.78 -> Web is Class 4

[p77] Flange (outstand element in compression):

[p78] c/t = (200 - 4)/(2 x 12) = 98.0 / 12 = 8.17

[p79] Class 1 limit: 9.epsilon = 9 x 0.6975 = 6.28

[p80] Class 2 limit: 9.4.epsilon = 9.4 x 0.6975 = 6.56

[p81] Class 3 limit: 14.epsilon = 14 x 0.6975 = 9.77

[p82] 8.17 <= 6.28 -> Flange is Class 3

[p83] Overall cross-section: Class 4

[p84] 2. Concentrated Force Resistance

[p85] 2a. Buckling coefficient kF (EN 1993-1-5, Figure 6.1 / Eq 6.1)

[p86] Loading type (a): concentrated force applied through one flange

[p87] and resisted by shear forces in the web.

[p88] Panel length a = L = 2500 mm (no intermediate stiffener)

[p89] kF = 6 + 2(hw/a)^2

[p90] = 6 + 2 x (500/2500)^2

[p91] = 6 + 2 x 0.2000^2

[p92] = 6 + 2 x 0.0400

[p93] = 6 + 0.0800 = 6.0800

[p94] 2b. Elastic critical force (EN 1993-1-5, Eq 6.5)

[p95] Fcr = 0.9 x kF x E x tw^3 / hw

[p96] = 0.9 x 6.0800 x 200000 x 4^3 / 500

[p97] = 0.9 x 6.0800 x 200000 x 64 / 500

[p98] = 70041600 / 500

[p99] = 140083 N = 140.08 kN

[p100] 2c. Effective loaded length (EN 1993-1-5, Eq 6.8-6.12)

[p101] m1 = fyf x bf / (fyw x tw) = 460 x 200 / (460 x 4)

[p102] = bf / tw = 200 / 4 = 50.00

[p103] (same material for flange and web)

[p104] m2 = 0.02 x (hw/tf)^2 = 0.02 x (500/12)^2

[p105] = 0.02 x 41.67^2 = 0.02 x 1736.11 = 34.72

[p106] (subject to lambda_F > 0.5 check)

[p107] Trial effective loaded length (Eq 6.10, type (a)):

[p108] ly = ss + 2.tf.(1 + sqrt(m1 + m2))

[p109] = 12 + 2 x 12 x (1 + sqrt(50.00 + 34.72))

[p110] = 12 + 24 x (1 + sqrt(84.72))

[p111] = 12 + 24 x (1 + 9.2045)

[p112] = 12 + 24 x 10.2045

[p113] = 256.91 mm

[p114] Check: ly <= a = 2500 mm: 256.91 <= 2500 OK

[p115] Adopted ly = 256.91 mm

[p116] 2d. Slenderness and reduction factor

[p117] Yield load:

[p118] Fy = ly x tw x fy = 256.91 x 4 x 460

[p119] = 472709 N = 472.71 kN

[p120] lambda_F = sqrt(Fy / Fcr) = sqrt(472.71 / 140.08)

[p121] = sqrt(3.3745) = 1.8370

[p122] lambda_F = 1.8370 > 0.5

[p123] -> m2 = 34.72 (retained)

[p124] Reduction factor (EN 1993-1-5, Eq 6.3):

[p125] chi_F = 0.5 / lambda_F = 0.5 / 1.8370 = 0.2722

[p126] chi_F = min(0.2722, 1.0) = 0.2722

[p127] 2e. Concentrated force resistance (EN 1993-1-5, Eq 6.1)

[p128] Effective length:

[p129] Leff = chi_F x ly = 0.2722 x 256.91 = 69.93 mm

[p130] FRd = Leff x tw x fy / gamma_M1

[p131] = 69.93 x 4 x 460 / 1.1

[p132] = 128665 / 1.1

[p133] = 116968 N = 116.97 kN

[p134] FEd / FRd = 110.0 / 116.97 = 94.0%

[p135] Concentrated force: FEd/FRd = 94.0% -> ADEQUATE

[p136] 3. Transverse Force and Bending Interaction

[p137] 3a. Effective section properties for bending

[p138] Web in bending (stress ratio psi = -1.0):

[p139] Plate buckling coefficient k_sigma = 23.9 (EN 1993-1-5, Table 4.1)

[p140] Web plate slenderness:

[p141] lambda_p = (hw/tw) / (28.4 x eps x sqrt(k_sigma))

[p142] = (500/4) / (28.4 x 0.6975 x sqrt(23.9))

[p143] = 125.0 / (28.4 x 0.6975 x 4.8888)

[p144] = 125.0 / 96.8451

[p145] = 1.2907

[p146] Reduction factor (Design Manual 3rd Ed, Section 5.3.4):

[p147] lambda_p = 1.2907 > 0.651

[p148] rho = 0.772/lambda_p - 0.079/lambda_p^2

[p149] = 0.772/1.2907 - 0.079/1.2907^2

[p150] = 0.5981 - 0.0474

[p151] = 0.5507

[p152] Compression zone of web = hw/2 = 500/2 = 250.0 mm

[p153] Effective width: beff = rho x b_comp = 0.5507 x 250.0 = 137.67 mm

[p154] be1 = 0.4 x beff = 55.07 mm (near compression flange)

[p155] be2 = 0.6 x beff = 82.60 mm (near neutral axis)

[p156] Non-effective width = 250.0 - 137.67 = 112.33 mm

[p157] 3b. Gross section properties

[p158] A_gross = 2 x 200 x 12 + 500 x 4

[p159] = 4800 + 2000 = 6800 mm2

[p160] y_bar (gross) = h/2 = 524/2 = 262.0 mm (symmetric)

[p161] I_gross = 2[bf.tf^3/12 + bf.tf.(h/2-tf/2)^2] + tw.hw^3/12

[p162] = 2[200x12^3/12 + 200x12x256.0^2] + 4x500^3/12

[p163] = 2[28800 + 157286400] + 41666667

[p164] = 314630400 + 41666667

[p165] = 356297067 mm4

[p166] 3c. Effective section (removing non-effective web strip)

[p167] Non-effective strip: 112.33 mm x 4 mm = 449.30 mm2

[p168] Centroid of removed strip from bottom:

[p169] y_removed = (456.93 + 344.60)/2 = 400.77 mm

[p170] A_eff = 6800 - 449.30 = 6350.70 mm2

[p171] New neutral axis from bottom:

[p172] y_eff = (6800 x 262.0 - 449.30 x 400.77) / 6350.70

[p173] = (1781600 - 180067) / 6350.70

[p174] = 252.18 mm

[p175] Effective I about new NA:

[p176] I_eff = 346560549 mm4

[p177] Distances to extreme fibres:

[p178] y_comp = 524 - 252.18 = 271.82 mm (to compression flange)

[p179] y_tens = 252.18 mm (to tension flange)

[p180] Weff,min = I_eff / max(y_comp, y_tens)

[p181] = 346560549 / 271.82

[p182] = 1274974 mm3

[p183] 3d. Bending resistance

[p184] MRd = Weff x fy / gamma_M0

[p185] = 1274974 x 460 / 1.1

[p186] = 586488252 / 1.1

[p187] = 533171138 Nmm = 533.17 kNm

[p188] 3e. Interaction check (prEN 1993-1-5:2004, Eq 6.15)

[p189] eta_1 = MEd / MRd = 68.75 / 533.17 = 0.1289

[p190] eta_2 = FEd / FRd = 110.0 / 116.97 = 0.9404

[p191] Interaction: eta_2 + 0.8 x eta_1 <= 1.4

[p192] 0.9404 + 0.8 x 0.1289 = 0.9404 + 0.1032

[p193] = 1.0436 <= 1.4

[p194] Transverse force + bending interaction: 1.0436 / 1.4 = 74.5% -> ADEQUATE

[p195] 4. Shear Buckling Resistance (Unstiffened Web)

[p196] 4a. Shear buckling check requirement

[p197] hw/tw = 500/4 = 125.0

[p198] Limit = 59.2 x epsilon / eta = 59.2 x 0.6975 / 1.2

[p199] = 41.2935 / 1.2 = 34.41

[p200] 125.0 > 34.41

[p201] -> Shear buckling check IS required

[p202] 4b. Shear buckling coefficient

[p203] a/hw = 2500/500 = 5.00 >= 1.0

[p204] k_tau = 5.34 + 4.0/(a/hw)^2

[p205] = 5.34 + 4.0/5.00^2

[p206] = 5.34 + 0.1600 = 5.5000

[p207] 4c. Web slenderness for shear (EN 1993-1-5, Eq 5.3)

[p208] lambda_w = (hw/tw) / (37.4 x eps x sqrt(k_tau))

[p209] = (500/4) / (37.4 x 0.6975 x sqrt(5.5000))

[p210] = 125.0 / (37.4 x 0.6975 x 2.3452)

[p211] = 125.0 / 61.1805

[p212] = 2.0431

[p213] 4d. Shear buckling reduction factor (Design Manual 3rd Ed, Table 5.5)

[p214] Rigid end post (support stiffeners provided).

[p215] Stainless steel: eta = 1.2

[p216] Limit: 0.65/eta = 0.65/1.2 = 0.5417

[p217] lambda_w = 2.0431 > 0.5417

[p218] chi_w = 1.56/(0.91 + lambda_w) = 1.56/(2.9531) = 0.5283

[p219] 4e. Shear buckling resistance (EN 1993-1-5, Eq 5.2)

[p220] Conservative treatment: flange contribution = 0 (as specified)

[p221] Vbw,Rd = chi_w x hw x tw x fy / (sqrt(3) x gamma_M1)

[p222] = 0.5283 x 500 x 4 x 460 / (sqrt(3) x 1.1)

[p223] = 485992 / 1.9053

[p224] = 255080 N = 255.08 kN

[p225] Vbf,Rd = 0 kN (conservative flange contribution)

[p226] Vb,Rd = Vbw,Rd + Vbf,Rd = 255.08 + 0 = 255.08 kN

[p227] Upper bound: eta.hw.tw.fy/(sqrt(3).gamma_M1) = 579.45 kN

[p228] Vb,Rd = min(255.08, 579.45) = 255.08 kN

[p229] VEd / Vb,Rd = 55.0 / 255.08 = 21.6%

[p230] Shear buckling: VEd/Vb,Rd = 21.6% -> ADEQUATE

[p231] 5. Shear-Bending Interaction Applicability

[p232] 5a. Assessment of need for shear-bending interaction

[p233] VEd = 55.0 kN

[p234] Vb,Rd = 255.08 kN

[p235] eta_3 = VEd / Vb,Rd = 55.0 / 255.08 = 0.2156

[p236] Interaction check required when eta_3 > 0.5:

[p237] 0.2156 <= 0.5

[p238] -> Separate shear-bending interaction check is NOT required

[p239] Since eta_3 = 0.2156 <= 0.5, the shear force is sufficiently

[p240] low that no separate shear-bending interaction verification is needed.

[p241] The concentrated force interaction check in Section 3 above is the

[p242] governing combined check.

[p243] 6. Summary and Conclusions

[p244] Summary Table

[p245] Check                                         Capacity        Util    Status

[p246] Cross-section classification                   Class 4          --        OK

[p247] Concentrated force (EN 1993-1-5, Eq 6.1)    117.0 kN     94.0%  ADEQUATE

[p248] F+M interaction (prEN 1993-1-5, Eq 6.15)       1.40     74.5%  ADEQUATE

[p249] Shear buckling (EN 1993-1-5, Eq 5.2)        255.1 kN     21.6%  ADEQUATE

[p250] M-V interaction                                  --          --   Not required

[p251] Governing check: Concentrated force (Eq 6.1) (94.0%)

[p252] The stainless steel plate girder in grade 1.4462 (duplex) is

[p253] ADEQUATE for the concentrated load of 110 kN at midspan.

[p254] The web has Class 4 proportions for bending, requiring effective

[p255] section properties. The concentrated force resistance is 117.0 kN

[p256] against the applied 110 kN. The prEN 1993-1-5:2004 interaction

[p257] between transverse force and bending gives a combined utilisation of

[p258] 74.5%. The shear-bending interaction check is

[p259] not required (eta_3 = 0.216 <= 0.5).

[p260] OVERALL VERDICT: ADEQUATE (governing utilisation 94.0%)

[p261] References

[p262] Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.2 -- Material properties for 1.4462

[p263] Design Manual for Structural Stainless Steel, 3rd Edition, Section 2.3.1 -- Partial factors

[p264] Design Manual for Structural Stainless Steel, 3rd Edition, Section 5.3.2, Table 5.2 -- Classification

[p265] Design Manual for Structural Stainless Steel, 3rd Edition, Section 5.3.4, Eq 5.3 -- Plate buckling reduction

[p266] Design Manual for Structural Stainless Steel, 3rd Edition, Table 5.5 -- Shear buckling chi_w

[p267] EN 1993-1-5:2006, Section 5 -- Shear resistance

[p268] EN 1993-1-5:2006, Section 6 -- Concentrated force resistance

[p269] prEN 1993-1-5:2004, Eq 6.15 -- Transverse force and bending interaction

[p270] 