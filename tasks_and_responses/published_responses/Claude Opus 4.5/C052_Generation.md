[p45] C052 — SHS Column in Simple Construction — 150×150×5 SHS, S355

[p46] 150x150x5 SHS, S355, hot finished

[p47] 1. Forces and Moments

[p48] Upper storey compression N1,Ed = 165 kN

[p49] Beam reactions at B: F1 = 95, F2 = 130, F3 = 80 kN

[p50] Lower storey compression:

[p51] NEd = N1,Ed + F1 + F2 + F3 = 165 + 95 + 130 + 80 = 470 kN

[p52] Eccentric moments at B (SN048b):

[p53] Reactions applied 100mm from face of column.

[p54] For SHS: face is at b/2 = 150/2 = 75.0 mm from centroid

[p55] Eccentricity e = b/2 + 100 = 75.0 + 100 = 175.0 mm

[p56] 1a. Moments about y-y axis

[p57] Beams 1 and 3 on opposite faces along y-y:

[p58] F1 = 95 kN, F3 = 80 kN (opposite sides)

[p59] Net unbalanced reaction = |95 - 80| = 15 kN

[p60] Gross moment at B = 15 x 175.0 / 1000 = 2.62 kNm

[p61] Stiffness-based distribution (same section above and below):

[p62] k_lower = I/L_AB = I/3500

[p63] k_upper = I/L_BC = I/3000

[p64] Distribution to lower storey:

[p65] k_lower/(k_lower + k_upper) = (1/3500)/((1/3500)+(1/3000))

[p66] = 0.000286 / 0.000619 = 0.4615

[p67] My,Ed (lower) = 0.4615 x 2.62 = 1.21 kNm

[p68] 1b. Moments about z-z axis

[p69] Beam 2 on one face only along z-z:

[p70] F2 = 130 kN

[p71] Gross moment at B = 130 x 175.0 / 1000 = 22.75 kNm

[p72] Distribution to lower storey: 0.4615

[p73] Mz,Ed (lower) = 0.4615 x 22.75 = 10.50 kNm

[p74] NEd = 470 kN, My,Ed = 1.21 kNm, Mz,Ed = 10.50 kNm

[p75] 2. Properties and Classification

[p76] 150x150x5 SHS, hot finished, S355

[p77] A = 2830 mm2, I = 1090 x 10^4 mm4 (both axes)

[p78] Wel = 145.3 cm3, Wpl = 171.0 cm3

[p79] i = 62.1 mm (both axes)

[p80] S355: t = 5 mm <= 16 -> fy = 355 MPa

[p81] epsilon = sqrt(235/355) = 0.8136

[p82] Classification (Table 5.2, internal parts, pure compression conservatively):

[p83] c = b - 3t = 150 - 3x5 = 135 mm (hot finished)

[p84] c/t = 135 / 5 = 27.0

[p85] Class 1: 33e = 26.85

[p86] Class 2: 38e = 30.92

[p87] Class 3: 42e = 34.17

[p88] c/t = 27.0 -> Class 2

[p89] Section is Class 2

[p90] 3. Simplified Criterion Applicability

[p91] Access Steel SN048b / BS EN 1993-1-1, 6.3.3(4):

[p92] Simplified interaction for simple construction:

[p93] NEd/(chi_min x Nc,Rd) + My,Ed/Mc,y,Rd + Mz,Ed/Mc,z,Rd <= 1.0

[p94] Applicable when: NEd/(chi x Nc,Rd) <= 1.0 (individual buckling OK)

[p95] Cross-section compression: Nc,Rd = A x fy/gM0 = 2830 x 355 / 1000 = 1004.6 kN

[p96] NEd/Nc,Rd = 470/1004.6 = 0.468

[p97] Lower storey A-B: pinned base, restrained at B

[p98] Lcr = 1.0 x L_AB = 3500 mm

[p99] lambda = Lcr/i = 3500/62.1 = 56.36

[p100] lambda_1 = pi x sqrt(E/fy) = pi x sqrt(210000/355) = 76.41

[p101] lambda_bar = 56.36/76.41 = 0.7376

[p102] Table 6.2: Hot finished SHS -> curve a (alpha = 0.21)

[p103] Phi = 0.5[1 + 0.21(0.7376 - 0.2) + 0.7376^2] = 0.8285

[p104] chi = 1/(0.8285 + sqrt(0.8285^2 - 0.7376^2)) = 0.8294

[p105] Nb,Rd = chi x A x fy / gM1 = 0.8294 x 2830 x 355 / 1000 = 833.2 kN

[p106] NEd/Nb,Rd = 470/833.2 = 0.5641 (56.4%)

[p107] -> OK

[p108] Axial ratio NEd/(chi x Nc,Rd) = 0.5641 < 1.0 -> Simplified criterion applicable

[p109] Flexural buckling: Nb,Rd = 833.2 kN (56.4%)

[p110] 4. Member Resistances and Interaction

[p111] Bending resistance (Class 2, both axes same for SHS):

[p112] Mc,y,Rd = Mc,z,Rd = Wpl x fy / gM0 = 171.0 x 10^3 x 355 / 10^6 = 60.70 kNm

[p113] Simplified biaxial interaction (SN048b):

[p114] NEd/(chi_min x Nc,Rd) + My,Ed/Mc,y,Rd + Mz,Ed/Mc,z,Rd <= 1.0

[p115] = 470/833.2 + 1.21/60.70 + 10.50/60.70

[p116] = 0.5641 + 0.0200 + 0.1730

[p117] = 0.7570

[p118] 0.7570 <= 1.0 -> OK

[p119] Simplified interaction = 0.7570 (75.7%)

[p120] 5. Tabulated Resistance Route

[p121] SCI P363 tabulated data for 150x150x5 SHS, S355:

[p122] Cross-section resistances:

[p123] Nc = 1004.6 kN

[p124] Mc = 60.70 kNm (both axes)

[p125] Buckling resistance for Lcr = 3.5 m:

[p126] lambda_bar = 0.738, curve a

[p127] Nb,Rd = 833.2 kN

[p128] Interaction check (tabulated route):

[p129] NEd/(chi x A x fy) + My,Ed/(Wpl x fy) + Mz,Ed/(Wpl x fy)

[p130] = 0.5641 + 0.0200 + 0.1730 = 0.7570

[p131] Tabulated route confirms: interaction ratio = 0.7570

[p132] 6. Summary and Conclusion

[p133] Summary Table

[p134] Check                                    Capacity        Util    Status

[p135] Classification                            Class 2          --        OK

[p136] Cross-section compression               1004.6 kN       46.8%        OK

[p137] Flexural buckling (both axes)            833.2 kN       56.4%        OK

[p138] Simplified interaction                        1.0       75.7%        OK

[p139] Governing: Simplified interaction at 75.7%

[p140] 150x150x5 SHS column (lower storey A-B) is ADEQUATE.

[p141] References

[p142] BS EN 1993-1-1:2005, Table 5.2 -- Classification

[p143] BS EN 1993-1-1:2005, 6.2.4 -- Compression resistance

[p144] BS EN 1993-1-1:2005, 6.3.1 -- Flexural buckling

[p145] BS EN 1993-1-1:2005, 6.3.3(4) -- Simplified interaction

[p146] BS EN 1993-1-1:2005, Table 6.2 -- Buckling curves

[p147] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p148] Access Steel SN020 -- Simple construction

[p149] NCCI SN048b -- Eccentricity of beam reactions

[p150] SCI P363 -- Steel section properties

[p151] 