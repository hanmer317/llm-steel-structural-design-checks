[p45] C105 — Moment Base Plate — 356×368×129 UKC, S355

[p46] 1. Actions and Joint Properties

[p47] 1a. ULS Design Actions

[p48] NEd = 1380 kN (compression)

[p49] MEd = 185 kNm (clockwise)

[p50] Eccentricity: e = MEd/NEd = 185×10³/1380 = 134.1 mm

[p51] 1b. Column Properties — 305×305×137 UKC, S355

[p52] h = 320.5 mm, b = 309.2 mm

[p53] tw = 13.8 mm, tf = 21.7 mm, r = 15.2 mm

[p54] d = h - 2tf - 2r = 320.5 - 2×21.7 - 2×15.2 = 246.7 mm

[p55] A = 175 cm² = 17460 mm²

[p56] S355: fy = 345 N/mm² (tf = 21.7 mm ≤ 40 mm, EN 10025-2)

[p57] 1c. Base Plate Properties — 600×600×40, S275

[p58] Plate: 600 × 600 × 40 mm

[p59] S275: fy = 275 N/mm² (tp = 40 mm ≤ 40 mm)

[p60] 1d. Concrete Bearing Properties

[p61] Concrete: C25/30 → fck = 25 N/mm²

[p62] (Ref: BS EN 1992-1-1, Clause 3.1)

[p63] fcd = αcc × fck / γC = 0.85 × 25 / 1.5 = 14.17 N/mm²

[p64] Ac1/Ac0 = 2.25 (given) → kj = √(Ac1/Ac0) = √2.25 = 1.50

[p65] Grout conditions: fgrout ≥ 0.2fck, tgrout ≤ 0.2×min(bp) → βj = 0.6667

[p66] fjd = βj × kj × fcd = 0.6667 × 1.50 × 14.17 = 14.17 N/mm²

[p67] (Ref: BS EN 1993-1-8:2005, Clause 6.2.5)

[p68] 1e. Resistance Factors

[p69] γM0 = 1.0 (UK NA to BS EN 1993-1-1)

[p70] γM2 = 1.25 (UK NA to BS EN 1993-1-8)

[p71] 2. Equivalent T-Stub Forces

[p72] (Ref: BS EN 1993-1-8:2005, Clause 6.2.8)

[p73] Lever arm between column flange centres:

[p74] z = h - tf = 320.5 - 21.7 = 298.8 mm

[p75] Eccentricity e = 134.1 mm

[p76] Column depth / 6 = 53.4 mm

[p77] z/2 = 298.8/2 = 149.4 mm

[p78] e = 134.1 mm < z/2 = 149.4 mm

[p79] Since e < z/2, the load resultant falls between the flanges.

[p80] Both flanges are in compression — no holding-down bolt tension required.

[p81] Compression T-stub demands:

[p82] Heavy side: FC1 = NEd × (z/2 + e)/z = 1380 × (149.4 + 134.1)/298.8

[p83] = 1380 × 283.5/298.8 = 1309.1 kN

[p84] Light side: FC2 = NEd × (z/2 - e)/z = 1380 × (149.4 - 134.1)/298.8

[p85] = 1380 × 15.3/298.8 = 70.9 kN

[p86] Check: FC1 + FC2 = 1309.1 + 70.9 = 1380.0 kN = NEd = 1380 kN ✓

[p87] Check: (FC1 - FC2) × z/2 = (1309.1 - 70.9) × 298.8/(2×1000) = 185.0 kNm = MEd ✓ ✓

[p88] 3. Joint Resistance — Effective Bearing Area

[p89] (Ref: BS EN 1993-1-8:2005, Clause 6.2.5)

[p90] 3a. Bearing Projection c

[p91] c = tp × √(fy / (3 × fjd × γM0))

[p92] = 40 × √(275 / (3 × 14.17 × 1.0))

[p93] = 40 × √(6.4706)

[p94] = 40 × 2.5437

[p95] = 101.7 mm

[p96] 3b. Effective Areas Under Each Flange

[p97] Effective width: beff = min(b_col + 2c, bp)

[p98] = min(309.2 + 2×101.7, 600)

[p99] = min(512.7, 600) = 512.7 mm

[p100] Effective length per flange strip: leff = tf + 2c = 21.7 + 2×101.7 = 225.2 mm

[p101] Effective area per flange: Aeff,f = beff × leff = 512.7 × 225.2

[p102] = 115459 mm²

[p103] Bearing resistance per flange T-stub:

[p104] FRd,f = fjd × Aeff,f = 14.17 × 115459 / 10³ = 1635.7 kN

[p105] Gap between flange effective areas = h - 2(tf + c)

[p106] = 320.5 - 2×(21.7 + 101.7) = 320.5 - 246.9 = 73.6 mm

[p107] Gap = 73.6 mm > 0 → no overlap of flange effective areas

[p108] Web effective strip between flanges: beff,w = tw + 2c = 13.8 + 2×101.7 = 217.3 mm

[p109] BUT the web strip is NOT part of either flange T-stub in the

[p110] standard base-plate T-stub model; each T-stub is independent.

[p111] 3c. Resistance Check — Heavy Side

[p112] FC1 = 1309.1 kN

[p113] FRd,f = 1635.7 kN

[p114] FC1/FRd,f = 1309.1/1635.7 = 0.800 (80.0%)

[p115] ADEQUATE

[p116] 3d. Resistance Check — Light Side

[p117] FC2 = 70.9 kN

[p118] FRd,f = 1635.7 kN

[p119] FC2/FRd,f = 70.9/1635.7 = 0.043 (4.3%)

[p120] ADEQUATE

[p121] 3e. Moment Resistance

[p122] Maximum moment resistance (with NEd = 1380 kN):

[p123] MRd = (2×FRd,f - NEd) × z / 2

[p124] = (2×1635.7 - 1380) × 298.8 / (2×10³)

[p125] = (3271.3 - 1380) × 298.8 / 2000

[p126] = 1891.3 × 298.8 / 2000

[p127] = 282.6 kNm

[p128] MEd/MRd = 185/282.6 = 0.655 (65.5%)

[p129] ADEQUATE

[p130] 4. Plate Dimension Checks

[p131] 4a. Plate Thickness

[p132] Bearing pressure under heavy flange:

[p133] q = FC1/Aeff,f = 1309.1×10³/115459 = 11.34 N/mm²

[p134] q = 11.34 N/mm² ≤ fjd = 14.17 N/mm²

[p135] → Plate thickness is ADEQUATE (tp = 40 mm)

[p136] tp,req = c × √(3q×γM0/fy) = 101.7 × √(3×11.34×1.0/275)

[p137] = 101.7 × 0.3517 = 35.8 mm

[p138] tp = 40 mm ≥ tp,req = 35.8 mm → ADEQUATE

[p139] 4b. Plate Plan Dimensions

[p140] Plate overhang beyond column flange: (600 - 309.2)/2 = 145.4 mm

[p141] Plate overhang beyond column depth: (600 - 320.5)/2 = 139.8 mm

[p142] Both overhang ≥ c = 101.7 mm → plate extends adequately beyond effective area

[p143] Total effective bearing area: 2 × 115459 = 230918 mm²

[p144] Plate area: 600 × 600 = 360000 mm²

[p145] Aeff/Aplate = 0.641 (64.1%)

[p146] Governing check: Heavy-side bearing at 80.0% — ADEQUATE

[p147] Summary Table

[p148] Check                                    Value           Limit        Status

[p149] Concrete fcd                             14.17 N/mm²     --           C25/30

[p150] Bearing strength fjd                     14.17 N/mm²     --           Cl 6.2.5

[p151] Bearing projection c                     101.7 mm        --           --

[p152] Eccentricity e                           134.1 mm        z/2=149.4    Both comp.

[p153] Heavy flange FC1                         1309.1 kN       1636 kN      ADEQUATE

[p154] Light flange FC2                         70.9 kN         1636 kN      ADEQUATE

[p155] Compression (heavy) util.                80.0%           ≤ 100%       ADEQUATE

[p156] Moment resistance MRd                    282.6 kNm       ≥ 185        ADEQUATE

[p157] Plate thickness tp                       40 mm           ≥ 35.8       ADEQUATE

[p158] References

[p159] BS EN 1993-1-8:2005, Clause 6.2.5 — Design resistance of column base joints

[p160] BS EN 1993-1-8:2005, Clause 6.2.8 — Design moment resistance of column bases

[p161] BS EN 1992-1-1:2004, Clause 6.7 — Bearing design strength (fcd)

[p162] UK NA to BS EN 1992-1-1, Clause NA.2.4.6 — αcc = 0.85

[p163] BS EN 10025-2:2004 — Yield strengths for S355 and S275

[p164] SCI P398 — Joints in Steel Construction: Moment-resisting joints to Eurocode 3

[p165] 