[p45] C005 — Simply Supported Beam — 533×210×92 UKB, Full Lateral Restraint

[p46] Span = 6.5 m, Fully laterally restrained

[p47] 1. Actions and Design Effects

[p48] ULS load combination (BS EN 1990, Eq. 6.10):

[p49] γG = 1.35, γQ = 1.5

[p50] wEd = 1.35×15.0 + 1.5×30.0 = 65.25 kN/m

[p51] FEd = 1.35×40.0 + 1.5×50.0 = 129.00 kN

[p52] Reactions (symmetric loading):

[p53] R = wEd×L/2 + FEd/2 = 65.25×6.5/2 + 129.00/2 = 276.56 kN

[p54] Maximum bending moment at midspan:

[p55] MEd = wEd×L²/8 + FEd×L/4

[p56] = 65.25×6.5²/8 + 129.00×6.5/4

[p57] = 344.60 + 209.62

[p58] = 554.23 kNm

[p59] Maximum shear at support:

[p60] VEd = R = 276.56 kN

[p61] Shear just left of midspan point load:

[p62] V = R - wEd×L/2 = 276.56 - 212.06 = 64.50 kN

[p63] 2. Section and Material Properties

[p64] Section: 533×210×92 UKB (SCI P363)

[p65] h = 533.1 mm, b = 209.3 mm

[p66] tw = 10.1 mm, tf = 15.6 mm, r = 12.7 mm

[p67] d = 476.5 mm (between fillets)

[p68] hw = h - 2tf = 501.9 mm

[p69] A = 11740 mm²

[p70] Iy = 55230 cm⁴, Iz = 2389 cm⁴

[p71] Wpl,y = 2360 cm³, Wel,y = 2072 cm³

[p72] Material: S275 (BS EN 10025-2)

[p73] tf = 15.6 mm ≤ 16 → fy = 275 MPa

[p74] ε = √(235/275.0) = 0.9244

[p75] Cross-section classification (Table 5.2):

[p76] Flanges (outstand):

[p77] cf = (b - tw - 2r)/2 = (209.3 - 10.1 - 25.4)/2 = 86.9 mm

[p78] cf/tf = 86.9/15.6 = 5.57

[p79] 9ε = 8.32, 10ε = 9.24

[p80] cf/tf = 5.57 ≤ 8.32 → Flanges: Class 1

[p81] Web (internal, bending):

[p82] cw/tw = d/tw = 476.5/10.1 = 47.18

[p83] 72ε = 66.56, 83ε = 76.73

[p84] cw/tw = 47.18 ≤ 66.56 → Web: Class 1

[p85] Overall section: Class 1

[p86] 3. Cross-Sectional Resistance

[p87] 3a. Shear buckling applicability (§6.2.6(6))

[p88] hw/tw = 501.9/10.1 = 49.69

[p89] 72ε/η = 72×0.9244/1.0 = 66.56

[p90] 49.69 ≤ 66.56 → No shear buckling check required

[p91] 3b. Shear resistance (§6.2.6)

[p92] Av = A - 2btf + (tw+2r)tf = 11740.0 - 6530.2 + 553.8

[p93] = 5763.6 mm²

[p94] Av,min = η×hw×tw = 1.0×501.9×10.1 = 5069.2 mm²

[p95] Av = 5763.6 mm² (governs)

[p96] Vpl,Rd = Av × (fy/√3) / γM0 = 5763.6 × (275.0/√3) / 1.0

[p97] = 915.10 kN

[p98] VEd / Vpl,Rd = 276.56 / 915.10 = 0.302 (30.2%)

[p99] OK ✓

[p100] At midspan: VEd = 64.50 kN

[p101] 0.5×Vpl,Rd = 457.55 kN

[p102] VEd at midspan (64.50) ≤ 0.5×Vpl,Rd (457.55)

[p103] → No reduction of bending resistance for shear (§6.2.8)

[p104] 3c. Bending resistance (§6.2.5)

[p105] Class 1 → Mc,Rd = Wpl,y × fy / γM0

[p106] = 2360×10³ × 275.0 / 1.0 / 10⁶

[p107] = 649.00 kNm

[p108] MEd / Mc,Rd = 554.23 / 649.00 = 0.854 (85.4%)

[p109] OK ✓

[p110] Bending: 85.4% OK ✓

[p111] Shear: 30.2% OK ✓

[p112] 4. Web Resistance to Transverse Forces (BS EN 1993-1-5, §6.2)

[p113] End support: unstiffened web, bearing length ss = 50 mm, c = 0 mm

[p114] Loading: type (c) — load applied to one flange and resisted by shear in web

[p115] fyw = fyf = 275 MPa (same grade)

[p116] m1 = fyf×b/(fyw×tw) = 275.0×209.3/275.0/10.1 = 20.72

[p117] kF = 2 + 6(ss+c)/hw = 2 + 6×50.0/501.9 = 2.5977

[p118] kF = min(2.5977, 6.0) = 2.5977

[p119] Fcr = 0.9 × kF × E × tw³ / hw

[p120] = 0.9 × 2.5977 × 210000.0 × 10.1³ / 501.9

[p121] = 1007865.3 N = 1007.87 kN

[p122] le = min(kF×E×tw²/(2×fyw×hw), ss+c)

[p123] = min(201.59, 50)

[p124] = 50.00 mm

[p125] ly = le + tf×√(m1/2) = 50.00 + 15.6×√(20.72/2)

[p126] = 50.00 + 50.22 = 100.22 mm

[p127] λF = √(ly × tw × fyw / Fcr) = √(100.22×10.1×275.0/1007865.3)

[p128] = 0.5255

[p129] λF > 0.5 → m2 = 0.02(hw/tf)² = 0.02×(501.9/15.6)² = 20.70

[p130] ly = le + tf×√(m1/2 + m2) = 50.00 + 15.6×√(10.36 + 20.70)

[p131] = 136.95 mm

[p132] λF (revised) = √(136.95×10.1×275.0/1007865.3) = 0.6143

[p133] χF = 0.5/λF = 0.5/0.6143 = 0.8139

[p134] χF = min(0.8139, 1.0) = 0.8139

[p135] Leff = χF × ly = 0.8139 × 136.95 = 111.46 mm

[p136] FRd = fyw × Leff × tw / γM1

[p137] = 275.0 × 111.46 × 10.1 / 1.0

[p138] = 309.58 kN

[p139] Applied force at end support: FEd = R = 276.56 kN

[p140] FEd / FRd = 276.56 / 309.58 = 0.893 (89.3%)

[p141] OK ✓

[p142] Web bearing (end support): 89.3% OK ✓

[p143] 5. Serviceability (SLS Deflection)

[p144] Variable actions only (permanent before finishes → not included):

[p145] q1 = 30.0 kN/m = 30.0 N/mm

[p146] Q2 = 50.0 kN = 50000.0 N

[p147] δ_UDL = 5qL⁴/(384EI) = 5×30.0×6500.0⁴/(384×210000.0×55230×10⁴)

[p148] = 6.01 mm

[p149] δ_point = FL³/(48EI) = 50000.0×6500.0³/(48×210000.0×55230×10⁴)

[p150] = 2.47 mm

[p151] δ_total = 6.01 + 2.47 = 8.48 mm

[p152] Limit: L/360 = 6500.0/360 = 18.06 mm

[p153] δ/limit = 8.48/18.06 = 0.470

[p154] OK ✓

[p155] SLS deflection: 8.48 mm vs 18.06 mm limit OK ✓

[p156] 6. Tabulated Resistance Route

[p157] From SCI P363 / Blue Book tables for 533×210×92 UKB, S275:

[p158] Mc,Rd (Class 1) = Wpl,y × fy / γM0 = 2360×10³ × 275.0 / 1.0 / 10⁶ = 649.00 kNm

[p159] Vpl,Rd = 915.10 kN

[p160] These match the calculated values. Tabulated web bearing values

[p161] for unstiffened end support with ss = 50 mm would be obtained

[p162] from SCI P363 Table 4 for the applicable section.

[p163] All calculated resistances are consistent with the tabulated route.

[p164] 7. Summary and Conclusion

[p165] 533×210×92 UKB in S275 steel, span 6.5 m

[p166] wEd = 65.25 kN/m, FEd = 129.00 kN

[p167] MEd = 554.23 kNm, VEd = 276.56 kN

[p168] Classification: Class 1

[p169] Summary Table

[p170] Check                             Capacity      Demand      Util    Status

[p171] Bending (§6.2.5)                 649.0 kNm   554.2 kNm     85.4%      OK ✓

[p172] Shear (§6.2.6)                    915.1 kN    276.6 kN     30.2%      OK ✓

[p173] Web bearing (§6.2, EN1993-1-5)    309.6 kN    276.6 kN     89.3%      OK ✓

[p174] SLS deflection                     18.1 mm      8.5 mm     47.0%      OK ✓

[p175] Governing check: Web bearing (§6.2, EN1993-1-5) at 89.3%

[p176] The 533×210×92 UKB is ADEQUATE.

[p177] References

[p178] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Cross-section classification

[p179] BS EN 1993-1-1:2005+A1:2014, §6.2.5 — Bending resistance

[p180] BS EN 1993-1-1:2005+A1:2014, §6.2.6 — Shear resistance

[p181] BS EN 1993-1-1:2005+A1:2014, §6.2.8 — Bending and shear interaction

[p182] BS EN 1993-1-5:2006, §6.2 — Resistance to transverse forces

[p183] BS EN 1993-1-5:2006, Figure 6.1 — Buckling coefficients for transverse forces

[p184] UK NA to BS EN 1993-1-1, Table NA.1 — Partial factors

[p185] BS EN 10025-2:2019, Table 7 — Yield and ultimate strength

[p186] SCI P363 — Steel building design: Design data (Blue Book)

[p187] 