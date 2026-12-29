[p45] C035 — Column Web Compression Stiffener — 254×254×107 UKC

[p46] 1. Properties and Material

[p47] Column: 254x254x107 UKC

[p48] h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7 mm

[p49] d = 200.3 mm (between fillets)

[p50] S275: tf = 20.5 mm > 16 -> fy = 265 MPa (BS EN 10025)

[p51] Stiffener plates (pair):

[p52] Gross outstand bsg = 110 mm, thickness ts = 15 mm

[p53] Corner snipe = 15 mm -> net width bsn = 95 mm

[p54] fy,s = 265 MPa (adopted, matching column)

[p55] epsilon = sqrt(235/265) = 0.942

[p56] hw = h - 2tf = 266.7 - 2x20.5 = 225.7 mm

[p57] 2. Stiffener Stability

[p58] 2a. Outstand slenderness

[p59] Outstand ratio: bsn/ts = 95/15 = 6.33

[p60] Class 3 limit (Table 5.2): 14e = 14 x 0.942 = 13.18

[p61] 6.33 <= 13.18 -> Outstand is Class 3 or better

[p62] 9e = 8.48 -> 6.33 <= 8.48 -> Class 1 outstand

[p63] Stiffener outstand is NOT slender -- no reduction needed

[p64] 2b. Flexural buckling of effective cruciform section

[p65] Effective web width = 2 x 15 x e x tw

[p66] = 2 x 15 x 0.942 x 12.8 = 361.6 mm

[p67] Limited to d = 200.3 mm

[p68] -> Adopt 200.3 mm (limited by web depth)

[p69] Effective area:

[p70] A_eff = 2 x bsn x ts + bw_eff x tw

[p71] = 2 x 95 x 15 + 200.3 x 12.8

[p72] = 2850 + 2564 = 5414 mm2

[p73] Second moment of area about web centreline:

[p74] I_stiff = 2 x ts/3 x [(tw/2 + bsn)^3 - (tw/2)^3]

[p75] = 2 x 15/3 x [(101.4)^3 - (6.4)^3]

[p76] = 10423286 mm4

[p77] I_web = bw_eff x tw^3/12 = 200.3 x 12.8^3/12 = 35005 mm4

[p78] I_s = 10423286 + 35005 = 10458291 mm4

[p79] i = sqrt(I_s/A_eff) = sqrt(10458291/5414) = 43.95 mm

[p80] Buckling length = hw = 225.7 mm (full depth, as specified)

[p81] lambda = L/i = 225.7/43.95 = 5.14

[p82] lambda_1 = pi x sqrt(E/fy) = pi x sqrt(210000/265) = 88.4

[p83] lambda_bar = 5.14/88.4 = 0.0581

[p84] lambda_bar = 0.0581 <= 0.2 -> chi = 1.0 (no buckling reduction)

[p85] Nb,Rd = chi x A_eff x fy / gM1 = 1.0000 x 5414 x 265 / 1000 = 1434.7 kN

[p86] F_comp = 988 kN (68.9%) -> OK

[p87] Stiffener buckling: Nb,Rd = 1434.7 kN -- 68.9%

[p88] 3. Crushing and Moment Resistance

[p89] 3a. Compression crushing resistance

[p90] Stiffener bearing: F_s = 2 x bsn x ts x fy / gM0

[p91] = 2 x 95 x 15 x 265 / 1000 = 755.2 kN

[p92] Web crushing: F_wc = beff x tw x fy / gM0

[p93] = 248 x 12.8 x 265 / 1000 = 841.2 kN

[p94] Total: F_Rd = F_s + F_wc = 755.2 + 841.2 = 1596.5 kN

[p95] F_comp = 988 kN <= 1596.5 kN (61.9%) -> OK

[p96] 3b. Joint moment resistance

[p97] Stiffened compression resistance = 1596.5 kN >= sum(Fr) = 988 kN

[p98] No reduction needed -- bolt rows can develop full tension

[p99] M_j,Rd = sum(Fr_i x z_i):

[p100] Row 1: 377 x 565 = 213005 kNmm

[p101] Row 2: 320 x 465 = 148800 kNmm

[p102] Row 3: 291 x 375 = 109125 kNmm

[p103] Total = 470930 kNmm = 470.9 kNm

[p104] Joint moment resistance M_j,Rd = 470.9 kNm

[p105] 4. Welds

[p106] 4a. Stiffener to column flange welds

[p107] 6mm leg length fillet welds

[p108] Throat: a = 6/sqrt(2) = 4.24 mm

[p109] fvw,d = fu/(sqrt(3) x Bw x gM2) = 410/(sqrt(3) x 0.85 x 1.25) = 222.8 MPa

[p110] Double-sided connection with equal opposing compression:

[p111] Compression transfers through stiffener by bearing.

[p112] Net out-of-balance at flange = 0 kN (equal opposing forces).

[p113] Flange welds are therefore nominal -- 6mm fillet welds adequate.

[p114] 4b. Stiffener to column web welds

[p115] For fitted bearing stiffeners, the web welds carry the

[p116] difference between the compression force and the stiffener

[p117] bearing resistance passed through the flanges.

[p118] Stiffener bearing capacity = 2 x bsn x ts x fy = 755.2 kN

[p119] Excess force for web welds = 988 - 755.2 = 232.8 kN

[p120] Weld length per run = hw - 2x snipe = 225.7 - 2x15 = 195.7 mm

[p121] 4 weld runs: force per mm = 232.8 x 1000 / (4 x 195.7) = 297.3 N/mm

[p122] Weld capacity = fvw,d x a = 222.8 x 4.24 = 945.2 N/mm

[p123] Utilisation = 31.5% -> OK

[p124] Welds: 6mm fillet welds adequate for fitted bearing stiffeners

[p125] 5. Summary and Conclusion

[p126] Summary Table

[p127] Check                               Capacity      Status

[p128] Outstand slenderness                 Class 1          OK

[p129] Cruciform buckling                 1434.7 kN       68.9%

[p130] Crushing resistance                1596.5 kN       61.9%

[p131] Flange welds                         Nominal  OK (bearing)

[p132] Web welds                         6mm fillet       31.5%

[p133] Joint moment resistance M_j,Rd = 470.9 kNm

[p134] Governing: Cruciform buckling at 68.9%

[p135] Stiffener design is ADEQUATE.

[p136] References

[p137] BS EN 1993-1-5:2006, 9.1 -- General stiffener rules

[p138] BS EN 1993-1-5:2006, 9.2.1 -- Outstand requirements

[p139] BS EN 1993-1-5:2006, 9.4 -- Effective cross-section and buckling

[p140] BS EN 1993-1-1:2005, Table 5.2 -- Classification limits

[p141] BS EN 1993-1-1:2005, 6.3.1 -- Flexural buckling resistance

[p142] BS EN 1993-1-8:2005, 6.2.6.2 -- Column web compression

[p143] BS EN 1993-1-8:2005, Table 4.1 -- Fillet weld correlation factor

[p144] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p145] SCI P363 -- Steel section properties

[p146] SCI P398 -- Joints in Steel Construction: Moment-Resisting Joints

[p147] 