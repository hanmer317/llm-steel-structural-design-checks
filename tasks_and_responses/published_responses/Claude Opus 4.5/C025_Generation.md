[p30] C025: Bearing Column Splice — Low Moment

[p31] 

[p32] Design Approach

[p33] Verification route: Column splice in bearing, low applied moment producing no net tension in flange cover plates. Compression transferred by direct bearing through the division plate; cover plates checked against minimum resistance requirements.

[p34] Standards: BS EN 1993-1-8:2005 (connection design), UK National Annex, SCI P358 §4.6 (bearing column splices).

[p35] Method: Packing reduction per cl 3.6.1(15); bolt shear, bearing, and plate resistance per Table 3.4 and §3.6; minimum holding-together force per SCI P358 §4.6.

[p36] Section and Material Properties

[p37] Upper column: 254 × 254 × 73 UKC (BS EN 10365)

[p38] Property

[p39] Value

[p40] h

[p41] 254.1 mm

[p42] b

[p43] 254.6 mm

[p44] tw

[p45] 8.6 mm

[p46] tf

[p47] 14.2 mm

[p48] r

[p49] 12.7 mm

[p50] A

[p51] 9310 mm²

[p52] S355 (tf ≤ 16)

[p53] fy = 355, fu = 510 N/mm²

[p54] 

[p55] Lower column: 305 × 305 × 118 UKC

[p56] Property

[p57] Value

[p58] h

[p59] 314.5 mm

[p60] b

[p61] 307.4 mm

[p62] tw

[p63] 12.0 mm

[p64] tf

[p65] 18.7 mm

[p66] A

[p67] 15000 mm²

[p68] S355 (16 < tf ≤ 40)

[p69] fy = 345 N/mm²

[p70] 

[p71] Fittings (S275): fy = 275, fu = 410 N/mm². Cover plates: 2/250×12×525. Packs: 2/250×30×240. Division plate: 265×25×310. Cleats: 4/90×90×8×150.

[p72] Bolts: M20 grade 8.8, d₀ = 22 mm, As = 245 mm², fub = 800 N/mm²

[p73] Partial factors (UK NA): γM0 = 1.00, γM2 = 1.25

[p74] Design Actions

[p75] Action

[p76] Value

[p77] NEd,G (permanent)

[p78] 825 kN

[p79] NEd (total)

[p80] 1767 kN

[p81] My,Ed

[p82] 15 kNm

[p83] VEd

[p84] 8 kN

[p85] Shear resisted by friction across bearing surfaces — no separate shear check required.

[p86] 2.1 Recommended Detailing

[p87] Bolt layout — flange cover plates: e₁=40, e₂=50, p₁=160, gauge g=150 mm.

[p88] BS EN 1993-1-8 Table 3.3:

[p89] Check

[p90] Requirement

[p91] Actual

[p92] Status

[p93] e₁,min

[p94] 1.2d₀ = 26.4 mm

[p95] 40 mm

[p96] ✓

[p97] e₂,min

[p98] 1.2d₀ = 26.4 mm

[p99] 50 mm

[p100] ✓

[p101] p₁,min

[p102] 2.2d₀ = 48.4 mm

[p103] 160 mm

[p104] ✓

[p105] e_max

[p106] 4t+40 = 88 mm

[p107] 40, 50 mm

[p108] ✓

[p109] p₁,max

[p110] min(14t,200) = 168 mm

[p111] 160 mm

[p112] ✓

[p113] 

[p114] Packing reduction (BS EN 1993-1-8 cl 3.6.1(15)):

[p115] tp = 30 mm > d/3 = 6.7 mm → reduction factor applies

[p116] βp = 9d/(8d+3tp) = 9×20/(8×20+3×30) = 180/250 = 0.720

[p117] Web cleats: e₁ = 35 ≥ 26.4 ✓; p = 80 ≥ 48.4 ✓

[p118] → All detailing checks satisfied.

[p119] 2.2 Flange Cover Plate Demand

[p120] Lever arm: z = h − tf = 254.1 − 14.2 = 239.9 mm

[p121] Force from moment: Ff,M = My,Ed/z = 15×10³/239.9 = 62.5 kN

[p122] Force from axial: Ff,N = NEd/2 = 1767/2 = 883.5 kN (compression)

[p123] Net flange force = 62.5 − 883.5 = −821.0 kN (compression)

[p124] Engineering interpretation: The net flange force is compressive. No tensile demand develops in the cover plates. Compression is transferred by direct bearing through the division plate.

[p125] 2.3 Minimum Resistance

[p126] Per SCI P358 §4.6: minimum holding-together force = 25% of flange yield of smaller column.

[p127] Af = 254.6 × 14.2 = 3615.3 mm²

[p128] Nf,Rd = 3615.3 × 355 / 10³ = 1283.4 kN

[p129] Fmin = 0.25 × 1283.4 = 320.9 kN

[p130] Bolt shear (4 bolts, upper side, with packing):

[p131] Fv,Rd = 0.6×800×245/1.25/10³ = 94.1 kN/bolt

[p132] With packing: 94.1 × 0.720 = 67.7 kN/bolt

[p133] Total = 4 × 67.7 = 271.0 kN

[p134] Bearing on cover plate (12 mm, fu=410):

[p135] End rows: αb=0.606, Fb,Rd=119.3 kN; Inner rows: αb=1.000, Fb,Rd=196.8 kN

[p136] Total bearing = 2×119.3+2×196.8 = 632.1 kN

[p137] Cover plate sections:

[p138] Net: Anet=(250-2×22)×12=2472 mm², Nu,Rd=0.9×2472×410/1.25/10³ = 729.7 kN

[p139] Gross: Npl,Rd = 250×12×275/10³ = 825.0 kN

[p140] Minimum resistance summary:

[p141] Resistance

[p142] Value (kN)

[p143] Bolt shear (with packing)

[p144] 271.0

[p145] Bearing on cover plate

[p146] 632.1

[p147] Plate net section

[p148] 729.7

[p149] Plate gross section

[p150] 825.0

[p151] Governing

[p152] 271.0

[p153] Required (25% flange)

[p154] 320.9

[p155] Utilisation = 320.9/271.0 = 118.4%

[p156] Conclusion

[p157] The bearing splice transfers design compression by direct bearing. No net tension develops in cover plates. However, the bolt group on the upper column side (reduced by packing βp=0.720) provides only 271.0 kN, which falls short of the 320.9 kN minimum resistance requirement.

[p158] → SPLICE IS NOT ADEQUATE for minimum resistance (118.4% utilisation).

[p159] 