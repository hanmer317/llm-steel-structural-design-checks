[p146] C123 — Bottom-Flange PPBW + Beam Web Shear at Access Holes

[p147] C123 -- Bottom-Flange PPBW and Beam Web Shear at Access Holes

[p148] 

[p149] 1. Section and Material Data

[p150] 

[p151] UB 533 × 210 × 92 (S355):

[p152]   h = 533.1 mm, b = 209.3 mm, tw = 10.1 mm, tf = 15.6 mm, r = 12.7 mm

[p153]   d (between fillets) = 476.5 mm

[p154]   A = 117.4 cm², Iy = 55230 cm⁴

[p155] 

[p156] Material:

[p157]   S355: fy = 355.0 MPa, fu = 510.0 MPa (t ≤ 16 mm)

[p158]   Weld metal: S275, fu = 430.0 MPa

[p159]   βw = 0.85 (S275, EN 1993-1-8 Table 4.1)

[p160] 

[p161] Partial factors (SS EN):

[p162]   γM0 = 1.0, γM2 = 1.25

[p163] 

[p164] Design actions:

[p165]   M_Ed = 100.0 kNm (reversed — bottom flange in tension)

[p166]   V_Ed = 100.0 kN

[p167] 

[p168] 

[p169] 2. Flange Force from Moment

[p170] 

[p171]   I_total (UB 533×210×92) = 55230 cm⁴ = 552.3 × 10⁶ mm⁴

[p172] 

[p173]   Flange centroid from NA: y_f = (h - tf)/2 = (533.1 - 15.6)/2 = 258.75 mm

[p174]   I_one_flange = b×tf³/12 + b×tf×y_f²

[p175]               = 209.3×15.6³/12 + 209.3×15.6×258.75²

[p176]               = 66216 + 218602208 = 218668424 mm⁴

[p177]   I_flanges = 2 × 218668424 = 437336847 mm⁴

[p178] 

[p179]   I_web = I_total - I_flanges = 552300000 - 437336847 = 114963153 mm⁴

[p180] 

[p181]   M_flanges = M_Ed × I_flanges/I_total = 100.0 × 0.7918 = 79.18 kNm

[p182]   M_web = M_Ed × I_web/I_total = 100.0 × 0.2082 = 20.82 kNm

[p183] 

[p184]   Flange lever arm = h - tf = 533.1 - 15.6 = 517.5 mm

[p185]   F_flange = M_flanges × 10³ / lever = 79.18 × 10³ / 517.5

[p186]            = 153.01 kN (tension in bottom flange)

[p187] 

[p188] 

[p189] 3. Bottom Flange Partial Penetration Weld

[p190] (SS EN 1993-1-8 Cl 4.7.2 — Partial Penetration Butt Weld)

[p191] 

[p192]   Effective throat: a = 4.2 mm (specified)

[p193]   Effective weld length = full flange width = 209.3 mm

[p194] 

[p195]   fvw,d = fu_weld / (√3 × βw × γM2)

[p196]         = 430.0 / (√3 × 0.85 × 1.25)

[p197]         = 233.7 N/mm²

[p198] 

[p199]   Fw,Rd = fvw,d × a × L_eff

[p200]         = 233.7 × 4.2 × 209.3

[p201]         = 205.4 kN

[p202] 

[p203]   F_flange / Fw,Rd = 153.01 / 205.4 = 74.5%

[p204]   Bottom flange PPBW: ADEQUATE (74.5%)

[p205] 

[p206] 

[p207] 4. Beam Web Shear at Net Section

[p208] (SS EN 1993-1-1 Cl 6.2.6 — Shear resistance)

[p209] 

[p210]   Clear web between flanges: d_w = h - 2tf = 533.1 - 2×15.6 = 501.9 mm

[p211]   With access cuts: d_w,net = 501.9 - 2×15.0 = 471.9 mm

[p212] 

[p213]   Bolt holes: 5 × 22.0 mm = 110 mm

[p214]   Net web height: d_net = 471.9 - 5×22.0 = 361.9 mm

[p215]   Av,net = tw × d_net = 10.1 × 361.9 = 3655.2 mm²

[p216] 

[p217]   Gross shear resistance (with access cuts):

[p218]   Av,gross = d_w,net × tw = 471.9 × 10.1 = 4766.2 mm²

[p219]   Vpl,Rd = Av × fy / (√3 × γM0) = 4766.2 × 355.0 / (√3 × 1.0)

[p220]          = 976.9 kN

[p221] 

[p222]   Net section shear resistance:

[p223]   Vpl,Rd,net = Av,net × fu / (√3 × γM2)

[p224]             = 3655.2 × 510.0 / (√3 × 1.25)

[p225]             = 861.0 kN

[p226] 

[p227]   Governing: min(976.9, 861.0) = 861.0 kN (Net section)

[p228] 

[p229]   V_Ed / V_Rd = 100.0 / 861.0 = 11.6%

[p230]   Beam web shear: ADEQUATE (11.6%)

[p231] 

[p232] 

[p233] 5. Summary

[p234] 

[p235] SUMMARY TABLE

[p236] Check                                                   Value  Status

[p237] • -------------------------------------------------  ----------  ---------------

[p238] Flange force from moment                               153.0 kN  —

[p239] Bottom flange PPBW                                      74.5%  ADEQUATE

[p240] Beam web shear (gross, with access cuts)               976.9 kN  —

[p241] Beam web shear (net, with holes)                       861.0 kN  —

[p242] Beam web shear utilisation                              11.6%  ADEQUATE

[p243] 

[p244]   ALL CHECKS ADEQUATE (governing: Bottom flange PPBW at 74.5%)

[p245] 

[p246] REFERENCES

[p247] • SS EN 1993-1-1:2005 + Singapore NA: General rules

[p248] • SS EN 1993-1-8:2005 + Singapore NA: Design of joints

[p249] • SS EN 1993-1-8 Cl 4.5.3.3: Simplified weld method

[p250] • SS EN 1993-1-8 Cl 4.7.2: Partial penetration butt welds

[p251] • SS EN 1993-1-8 Table 4.1: Correlation factor βw

[p252] • SS EN 1993-1-1 Cl 6.2.6: Shear resistance

[p253] 