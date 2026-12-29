[p6] Task 76 — C041: Welded Beam-to-Column Connection

[p7] 

[p8] Verification Route

[p9] Verify local resistance of single-sided welded beam-to-column connection. 305x165x46 UKB beam welded to 533x210x82 UKB column. M_Ed=170 kNm, V_Ed=57 kN. S275. EN 1993-1-8 component method. Check unstiffened tension/compression, column web panel shear, and fixed stiffeners.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Beam

[p15] 305 x 165 x 46 UKB, S275

[p16] Column

[p17] 533 x 210 x 82 UKB, S275

[p18] M_Ed

[p19] 170 kNm

[p20] V_Ed

[p21] 57 kN

[p22] Beam flange welds

[p23] 10 mm leg fillet

[p24] Tension stiffeners

[p25] 90 x 15 x 225 mm (pair), 15mm chamfers

[p26] Compression stiffeners

[p27] 80 x 10 mm (pair), full depth, 15mm chamfers

[p28] 

[p29] Section Properties

[p30] 305x165x46 UKB (beam):

[p31] h_b=306.6, b_b=165.7, t_fb=11.8, t_wb=6.7, r_b=8.9 mm

[p32] 

[p33] 533x210x82 UKB (column):

[p34] h_c=528.3, b_c=208.8, t_fc=13.2, t_wc=9.6, r_c=12.7 mm

[p35] d_wc = h_c - 2t_fc - 2r_c = 528.3-26.4-25.4 = 476.5 mm

[p36] A_vc = A - 2b_c t_fc + (t_wc+2r_c)t_fc

[p37]      = 10450 - 2(208.8)(13.2) + (9.6+25.4)(13.2)

[p38]      = 10450 - 5512 + 462 = 5400 mm2

[p39] 

[p40] f_y = 275 N/mm2 (all, t <= 16 mm)

[p41] f_u = 430 N/mm2

[p42] 

[p43] Step 1: Beam Flange Forces

[p44] F_c = F_t = M_Ed/(h_b - t_fb)

[p45] = 170 x 10^3/(306.6 - 11.8) = 170000/294.8

[p46] = 576.7 kN

[p47] 

[p48] Step 2: Column Web Panel Shear (EN 1993-1-8 Cl 6.2.6.1)

[p49] V_wp,Rd = 0.9 f_y A_vc / (sqrt(3) gamma_M0)

[p50] = 0.9 x 275 x 5400 / (1.732 x 1.0 x 10^3)

[p51] = 1336500 / 1732 = 771.6 kN

[p52] 

[p53] V_wp,Ed = F_c = 576.7 kN (one-sided connection)

[p54] Unity = 576.7/771.6 = 0.747  OK

[p55] 

[p56] Step 3: Column Web in Transverse Compression (Cl 6.2.6.2)

[p57] Effective width of web in compression:

[p58] b_eff,c,wc = t_fb + 2sqrt(2)a_p + 5(t_fc + r_c)

[p59] where a_p = throat of beam flange weld = 10/sqrt(2) = 7.07 mm

[p60] = 11.8 + 2(1.414)(7.07) + 5(13.2+12.7)

[p61] = 11.8 + 20.0 + 129.5 = 161.3 mm

[p62] 

[p63] omega reduction factor for plate slenderness:

[p64] lambda_p = 0.932 sqrt(b_eff d_wc f_y / (E t_wc^2))

[p65] = 0.932 sqrt(161.3 x 476.5 x 275 / (210000 x 9.6^2))

[p66] = 0.932 sqrt(21131000/19354000)

[p67] = 0.932 sqrt(1.092) = 0.932 x 1.045 = 0.974

[p68] lambda_p > 0.72: omega = (lambda_p - 0.2)/lambda_p^2

[p69] = (0.974-0.2)/0.949 = 0.815

[p70] 

[p71] F_c,wc,Rd = omega k_wc b_eff t_wc f_y / gamma_M1

[p72] k_wc = 1.0 (no column axial stress)

[p73] = 0.815 x 1.0 x 161.3 x 9.6 x 275 / (1.0 x 10^3)

[p74] = 0.815 x 425200/10^3 = 346.6 kN

[p75] 

[p76] 576.7 > 346.6 → FAILS without compression stiffener.

[p77] Stiffener required → check compression stiffener.

[p78] 

[p79] Step 4: Column Web in Transverse Tension (Cl 6.2.6.3)

[p80] b_eff,t,wc = same formula for tension side:

[p81] = 161.3 mm (same as compression for this geometry)

[p82] 

[p83] F_t,wc,Rd = omega b_eff,t,wc t_wc f_y / gamma_M0

[p84] omega = 1.0 (for tension, no reduction)

[p85] = 1.0 x 161.3 x 9.6 x 275 / (1.0 x 10^3)

[p86] = 425.8 kN

[p87] 

[p88] 576.7 > 425.8 → FAILS without tension stiffener.

[p89] Tension stiffener required → check tension stiffener.

[p90] 

[p91] Step 5: Compression Stiffener Check

[p92] Pair of 80 x 10 mm stiffeners, full depth, 15mm chamfers.

[p93] Net width each = 80 - 15 = 65 mm

[p94] 

[p95] Area of cruciform section (stiffener + web):

[p96] A_s = 2 x 65 x 10 + (15 x 9.6 + 15 x 9.6) = 1300 + 288

[p97] Actually: web length = min(25 x 9.6, d_wc) each side

[p98] = min(240, 476.5) = 240 mm total

[p99] A_cr = 2 x 65 x 10 + 240 x 9.6 = 1300 + 2304 = 3604 mm2

[p100] 

[p101] I_s = (2×65+9.6)^3 x 10/12 (approximate)

[p102] = 139.6^3 x 10/12 = 2721000 x 10/12 = 2267500 mm4

[p103] 

[p104] Wait, more careful for cruciform:

[p105] I_s = 2 x (10 x 65^3/12 + 10 x 65 x ((65/2+9.6/2))^2) + 9.6 x 240^3/12

[p106] Simplified: I_s about web axis:

[p107] = (2×65×2+9.6)×t_s^3/12 for stiffeners + web contribution

[p108] Actually: use (2b_s + t_w) = 2×65+9.6 = 139.6 mm total width

[p109] I = 10^3/12 x 139.6 ... no, this is for buckling about weak axis.

[p110] 

[p111] For compression stiffener buckling:

[p112] L_cr = clear depth between flanges = d_wc = 476.5 mm

[p113] i = sqrt(I_s/A_cr)

[p114] 

[p115] Simplify: treat as flat plate:

[p116] I_s = (2×65+9.6)×10^3/12 = 139.6×1000/12 = 11633 mm4

[p117] i = sqrt(11633/3604) = sqrt(3.23) = 1.80 mm

[p118] 

[p119] Hmm, that's very slender. Use stiffener plate buckling:

[p120] i = t_s/sqrt(12) = 10/3.464 = 2.887 mm

[p121] lambda = L_cr/i = 476.5/2.887 = 165 → very slender

[p122] 

[p123] More correctly: use effective section (stiffener pair + web):

[p124] Width of effective section = 2×65 + 9.6 = 139.6 mm

[p125] Thickness = 10 mm for stiffeners, 9.6 for web

[p126] I about axis through web: = 10(2×65+9.6)^3/12

[p127] = 10 × 139.6^3/12 = 10×2.72×10^6/12 = 2.27×10^6 mm4

[p128] i = sqrt(I/A) = sqrt(2.27×10^6/3604) = sqrt(630) = 25.1 mm

[p129] 

[p130] lambda = 476.5/25.1 = 19.0

[p131] lambda_bar = 19.0/76.41 = 0.249

[p132] Curve c (a=0.49): Phi = 0.5[1+0.49(0.249-0.2)+0.249^2]

[p133] = 0.5[1+0.024+0.062] = 0.543

[p134] chi = 1/(0.543+sqrt(0.543^2-0.249^2))

[p135] = 1/(0.543+0.483) = 0.975

[p136] 

[p137] N_b,Rd = chi A_cr f_y/gamma_M1 = 0.975×3604×275/10^3

[p138] = 966.1 kN > 576.7  OK (unity 0.597)

[p139] 

[p140] Step 6: Tension Stiffener Check

[p141] Pair of 90 x 15 x 225 mm, 15mm chamfers.

[p142] Net width each = 90 - 15 = 75 mm

[p143] 

[p144] Stiffener tensile resistance:

[p145] A_s = 2 × 75 × 15 = 2250 mm2

[p146] F_t,s,Rd = A_s × f_y / gamma_M0 = 2250 × 275/10^3 = 618.8 kN

[p147] 

[p148] Column web + stiffener combined tension:

[p149] F_t,Rd = F_t,wc,Rd + F_t,s,Rd = 425.8 + 618.8 = 1044.6 kN

[p150] > 576.7  OK (unity 0.552)

[p151] 

[p152] Step 7: Effective Width of Beam Flange Welds

[p153] 10 mm leg fillet welds, throat a = 7.07 mm

[p154] f_vw,d = f_u/(sqrt(3) × beta_w × gamma_M2)

[p155] beta_w = 0.85 (S275), gamma_M2 = 1.25

[p156] = 430/(1.732 × 0.85 × 1.25) = 430/1.839 = 233.8 N/mm2

[p157] 

[p158] Weld length (both sides of beam flange):

[p159] L_w = 2 × b_b + 2(b_b - t_wb) = 2×165.7 + 2×(165.7-6.7)

[p160] = 331.4 + 318.0 = 649.4 mm (full perimeter estimate)

[p161] 

[p162] F_w,Rd = f_vw,d × a × L_w = 233.8 × 7.07 × 649.4/10^3

[p163] = 1073 kN > 576.7 OK

[p164] 

[p165] Summary

[p166] Component

[p167] Resistance (kN)

[p168] Applied (kN)

[p169] Unity

[p170] Column web panel shear

[p171] 771.6

[p172] 576.7

[p173] 0.747

[p174] Web compression (unstiffened)

[p175] 346.6

[p176] 576.7

[p177] FAILS

[p178] Web tension (unstiffened)

[p179] 425.8

[p180] 576.7

[p181] FAILS

[p182] Compression stiffener

[p183] 966.1

[p184] 576.7

[p185] 0.597

[p186] Tension stiffener

[p187] 1044.6

[p188] 576.7

[p189] 0.552

[p190] Beam flange welds

[p191] 1073

[p192] 576.7

[p193] ~0.54

[p194] 

[p195] Conclusion

[p196] Connection is ADEQUATE with stiffeners. Unstiffened web FAILS.

[p197] The unstiffened column web fails in both transverse compression (346.6 vs 576.7 kN) and tension (425.8 vs 576.7 kN). The compression stiffeners (80x10, full depth) provide adequate buckling resistance (966.1 kN, unity 0.597) and the partial-depth tension stiffeners (90x15x225) contribute 618.8 kN for a combined tension capacity of 1044.6 kN (unity 0.552). Column web panel shear passes at unity 0.747.

[p198] 