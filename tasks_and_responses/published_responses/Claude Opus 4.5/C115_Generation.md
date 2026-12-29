[p52] C115 — Double Fin Plate Beam Connection

[p53] C115 -- Double Fin Plate Beam Connection

[p54] 

[p55] 1. Reference Data and Material Basis

[p56] 

[p57] UB 610 x 229 x 113 (S355):

[p58]   h = 607.6 mm, bf = 228.2 mm, tw = 11.1 mm, tf = 17.3 mm, r = 12.7 mm

[p59]   fy,web = 355.0 MPa (tw = 11.1 ≤ 16), fu = 510.0 MPa

[p60] 

[p61] Fin plate: 430.0 x 12.0 mm, S355

[p62]   fy = 355.0 MPa, fu = 510.0 MPa

[p63] 

[p64] Bolts: 6 x M20 8.8 (bearing-type, threads in shear plane)

[p65]   d0 = 22 mm, As = 245 mm², fub = 800 MPa

[p66]   p1 = 60.0 mm, e1,bot = 50.0 mm, e1,top = 80 mm, e2 = 50.0 mm

[p67]   Plate projection z = 120.0 mm

[p68] 

[p69]   γM0 = 1.0, γM2 = 1.25, βw = 0.9

[p70]   V_total = 300.0 kN, V per plate = 150.0 kN

[p71] 

[p72] 

[p73] 2. Eccentric Bolt Group Shear

[p74] (SS EN 1993-1-8 Table 3.4)

[p75] 

[p76]   Eccentricity e = z = 120.0 mm

[p77]   M = V × e = 150.0 × 120.0 = 18000 kN·mm

[p78]   Bolt y-positions from centroid: [-150, -90, -30, 30, 90, 150]

[p79]   Σy² = 63000

[p80] 

[p81]   Direct shear: Fv = V/6 = 25.00 kN (vertical)

[p82]   Moment shear: Fm = M × ymax / Σy² = 18000 × 150.0 / 63000

[p83]               = 42.86 kN (horizontal)

[p84]   Resultant: FR = √(25.00² + 42.86²) = 49.62 kN

[p85]   Angle from vertical: θ = 59.7°

[p86] 

[p87]   Fv,Rd = 0.6 × 800 × 245 / 1.25 / 1000 = 94.1 kN

[p88]   (SS EN 1993-1-8 Table 3.4, αv = 0.6 for grade 8.8)

[p89]   Utilisation = 49.62 / 94.1 = 52.7%

[p90]   Eccentric bolt group shear: ADEQUATE (52.7%)

[p91] 

[p92] 

[p93] 3. Directional Bearing

[p94] (SS EN 1993-1-8 Table 3.4)

[p95] 

[p96]   Plate bearing — vertical component (bottom bolt):

[p97]   e1 = 50.0 mm, p1 = 60.0 mm, e2 = 50.0 mm

[p98]   αb = min(e1/3d0, p1/3d0-0.25, fub/fu, 1.0)

[p99]      = min(0.758, 0.659, 1.569, 1.0) = 0.659

[p100]   k1 = min(2.8×e2/d0 - 1.7, 2.5) = min(4.664, 2.5) = 2.500

[p101]   Fb,Rd,v = 2.500 × 0.659 × 510.0 × 20 × 12.0 / 1.25

[p102]           = 161.3 kN

[p103] 

[p104]   Plate bearing — horizontal component (bottom bolt):

[p105]   αb = min(e2/3d0, fub/fu, 1.0) = min(0.758, 1.569, 1.0) = 0.758

[p106]   k1 = min(2.8×e1/d0-1.7, 1.4×p1/d0-1.7, 2.5)

[p107]      = min(4.664, 2.118, 2.5) = 2.118

[p108]   Fb,Rd,h = 157.1 kN

[p109] 

[p110]   Combined: √((Fv/Fb,v)² + (Fh/Fb,h)²)

[p111]           = √((25.00/161.3)² + (42.86/157.1)²)

[p112]           = 31.4%

[p113]   Plate directional bearing: ADEQUATE (31.4%)

[p114] 

[p115]   Web bearing — vertical component:

[p116]   αb = min(0.758, 0.659, 1.569, 1.0) = 0.659

[p117]   k1 = min(4.664, 2.5) = 2.500

[p118]   Fb,Rd,v = 149.2 kN

[p119] 

[p120]   Web bearing — horizontal component:

[p121]   αb = 0.758, k1 = 2.118

[p122]   Fb,Rd,h = 145.3 kN

[p123] 

[p124]   Combined: 33.9%

[p125]   Web directional bearing: ADEQUATE (33.9%)

[p126] 

[p127] 

[p128] 4. Plate Shear and Block Tearing

[p129] (SS EN 1993-1-8 Cl 3.10.2)

[p130] 

[p131]   Gross shear:

[p132]   Av = 430.0 × 12.0 = 5160 mm²

[p133]   Vpl,Rd = 5160 × 355.0 / (√3 × 1.0) = 1057.6 kN

[p134] 

[p135]   Net shear:

[p136]   Av,net = (430.0 - 6×22) × 12.0 = 3576 mm²

[p137]   Vnet,Rd = 3576 × 510.0 / (√3 × 1.25) = 842.4 kN

[p138] 

[p139]   Governing: min(1057.6, 842.4) = 842.4 kN

[p140]   Utilisation = 150 / 842.4 = 17.8%

[p141]   Plate shear: ADEQUATE (17.8%)

[p142] 

[p143]   Block tearing (Cl 3.10.2):

[p144]   Shear length Lv = 50.0 + 5×60.0 = 350 mm

[p145]   Anv = (350 - 5.5×22) × 12.0 = 2748 mm²

[p146]   Ant = (50.0 - 0.5×22) × 12.0 = 468 mm²

[p147]   Veff,1,Rd = 510.0×468/1.25 + 355.0×2748/√3

[p148]             = 190.9 + 563.2

[p149]             = 754.2 kN

[p150]   Utilisation = 150 / 754.2 = 19.9%

[p151]   Block tearing: ADEQUATE (19.9%)

[p152] 

[p153] 

[p154] 5. Long Plate and Secondary Web Checks

[p155] (SCI P358 Appendix B)

[p156] 

[p157]   Classification: z = 120.0 mm, t/0.15 = 12.0/0.15 = 80.0 mm

[p158]   z = 120.0 > 80.0 → LONG fin plate

[p159] 

[p160]   Plate bending — long plate check:

[p161]   Wel = tp×dp²/6 = 12.0×430.0²/6 = 369800 mm³

[p162]   Mel,Rd = 369800×355.0/1.0/10⁶ = 131.28 kNm

[p163]   M = V×z = 150.0×120.0/10³ = 18.0 kNm

[p164]   Utilisation = 13.7%

[p165]   Plate bending (long plate): ADEQUATE (13.7%)

[p166] 

[p167]   Secondary web local shear:

[p168]   Av,web = dp × tw = 430.0 × 11.1 = 4773 mm²

[p169]   Vpl,Rd = 4773 × 355.0 / √3 = 978.3 kN

[p170]   V_total = 300.0 kN

[p171]   Utilisation = 30.7%

[p172]   Secondary web shear: ADEQUATE (30.7%)

[p173] 

[p174]   Web bending from eccentricity:

[p175]   Mel,web = tw×dp²×fy/6 = 11.1×430.0²×355.0/6 = 121.43 kNm

[p176]   M_web = V×z = 150.0×120.0/10³ = 18.0 kNm

[p177]   Bending utilisation = 14.8%

[p178] 

[p179]   Shear-bending interaction:

[p180]   √((V/Vpl)² + (M/Mel)²) = √(0.0940 + 0.0220)

[p181]                           = 34.1%

[p182]   Web shear-bending interaction: ADEQUATE (34.1%)

[p183] 

[p184] 

[p185] 6. Supporting C-Shaped Weld Group

[p186] (SS EN 1993-1-8 Cl 4.5.3.3)

[p187] 

[p188]   C-weld: b = 64.1 mm, d = 543.0 mm, a = 3.5 mm

[p189]   e = 175.0 mm (prescribed centroidal distance)

[p190]   V per group = 150.0 kN

[p191]   Lengths: Lv = 543.0 mm, 2×Lh = 2×64.1 mm, total = 671.2 mm

[p192] 

[p193]   Centroid: x̄ = 6.12 mm, ȳ = 271.50 mm

[p194] 

[p195]   Ix = 22791828 mm³, Iy = 150431 mm³

[p196]   Ip = Ix + Iy = 22942258 mm³

[p197] 

[p198]   M = V × e = 150.0 × 175.0 = 26250 kN·mm

[p199]   Direct shear: fv,d = 150.0×1000/671.2 = 223.5 N/mm

[p200] 

[p201]   Critical point: Bot-right end (b,d)

[p202]     fx = -310.6 N/mm, fy = 289.8 N/mm

[p203]     fR = 424.8 N/mm

[p204] 

[p205]   fvw,d = 510.0/(√3 × 0.9 × 1.25) = 261.7 N/mm²

[p206]   Fw,Rd = 261.7 × 3.5 = 916.1 N/mm

[p207]   Utilisation = 424.8 / 916.1 = 46.4%

[p208]   C-shaped weld: ADEQUATE (46.4%)

[p209] 

[p210] 

[p211] 7. Verification Conclusion

[p212] 

[p213] SUMMARY TABLE

[p214] Check                                        Util  Status

[p215] • ---------------------------------------  --------  ------------

[p216]   Eccentric bolt group shear                52.7%  ADEQUATE

[p217]   Plate directional bearing                 31.4%  ADEQUATE

[p218]   Web directional bearing                   33.9%  ADEQUATE

[p219]   Plate shear (gross/net)                   17.8%  ADEQUATE

[p220]   Block tearing                             19.9%  ADEQUATE

[p221]   Plate bending (long plate)                13.7%  ADEQUATE

[p222]   Secondary web shear                       30.7%  ADEQUATE

[p223]   Web shear-bending interaction             34.1%  ADEQUATE

[p224]   C-shaped weld                             46.4%  ADEQUATE

[p225] 

[p226]   ALL CHECKS ADEQUATE (governing: Eccentric bolt group shear at 52.7%)

[p227] 

[p228] REFERENCES

[p229] • SS EN 1993-1-1:2005 + Singapore NA

[p230] • SS EN 1993-1-8:2005 + Singapore NA

[p231] • SS EN 1993-1-8 Table 3.4: Bearing resistance

[p232] • SS EN 1993-1-8 Cl 3.10.2: Block tearing

[p233] • SS EN 1993-1-8 Cl 4.5.3.3: Simplified weld method

[p234] • SCI P358: Joints in Steel Construction — Simple Connections

[p235] 