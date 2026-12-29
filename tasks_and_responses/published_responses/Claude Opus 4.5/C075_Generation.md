[p39] C075 — Cold-Formed Lipped Channel — Effective Section Properties Under Bending

[p40] h=150.0, b1=47.0, b2=41.0, c=16.0, r=3.0, t=0.96 mm, fyb=350.0 MPa

[p41] 1. Geometrical Applicability (BS EN 1993-1-3 §5.2)

[p42] Flat web height: hp = h - 2r - 2t = 150.0 - 2×3.0 - 2×0.96 = 142.08 mm

[p43] Notional flat widths (mid-line model, §5.1):

[p44] hp  = h - 2r - 2t  = 150.0 - 2×3.0 - 2×0.96 = 142.08 mm

[p45] bp1 = b1 - 2r - 2t = 47.0 - 2×3.0 - 2×0.96 = 39.08 mm

[p46] bp2 = b2 - 2r - 2t = 41.0 - 2×3.0 - 2×0.96 = 33.08 mm

[p47] cp  = c - r - t    = 16.0 - 3.0 - 0.96 = 12.04 mm

[p48] Geometrical proportions check (Table 5.1):

[p49] b/t: b1/t = 49.0, b2/t = 42.7 — limit 60 → OK ✓

[p50] h/t = 156.2 — limit 500 → OK ✓

[p51] c/t = 16.7 — limit: 50 for unstiffened → OK ✓

[p52] c/b1 = 16.0/47.0 = 0.340 — limits 0.2 ≤ c/b ≤ 0.6 → OK ✓

[p53] c/b2 = 16.0/41.0 = 0.390 — limits 0.2 ≤ c/b ≤ 0.6 → OK ✓

[p54] r/t = 3.0/0.96 = 3.12 — limit 5 → OK ✓

[p55] r/t ≤ 10 (§5.1): 3.12 ≤ 10 → OK ✓

[p56] All geometrical proportions satisfied — effective section rules applicable.

[p57] 2. Gross Cross-Section Properties

[p58] Mid-line model (sharp corners, §5.1):

[p59] h_m = h - t = 149.04 mm (web mid-line length)

[p60] b1_m = b1 - t/2 = 46.52 mm (compression flange mid-line, from web)

[p61] b2_m = b2 - t/2 = 40.52 mm (tension flange mid-line, from web)

[p62] c_m = c - t/2 = 15.52 mm (lip mid-line length)

[p63] Element areas and centroids (t = 0.96 mm):

[p64] Bottom lip: L = 15.52 mm, A = 14.90 mm², xc = 40.52, yc = 7.76

[p65] Bottom flange: L = 40.52 mm, A = 38.90 mm², xc = 20.26, yc = 0.00

[p66] Web: L = 149.04 mm, A = 143.08 mm², xc = 0.00, yc = 74.52

[p67] Top flange: L = 46.52 mm, A = 44.66 mm², xc = 23.26, yc = 149.04

[p68] Top lip: L = 15.52 mm, A = 14.90 mm², xc = 46.52, yc = 141.28

[p69] Total area (sharp corners): A = 256.44 mm²

[p70] Centroid from bottom flange mid-line: ȳ = 76.19 mm

[p71] Centroid from web mid-line: x̄ = 12.18 mm

[p72] Second moment of area (sharp corners, major axis):

[p73] Iy = 861563 mm⁴ = 86.16 cm⁴

[p74] Distance to bottom fibre: 76.67 mm

[p75] Distance to top fibre: 73.33 mm

[p76] Rounded corner corrections (§5.1(3)):

[p77] rm = r + t/2 = 3.0 + 0.48 = 3.48 mm

[p78] Number of 90° corners: 4

[p79] Area correction per corner: (2 - π/2) × rm × t = 0.4292 × 3.48 × 0.96 = 1.434 mm²

[p80] Total area correction: 4 × 1.434 = 5.74 mm²

[p81] Ag = 256.44 - 5.74 = 250.70 mm²

[p82] δ = 4 × (2-π/2) × rm × t / A_sharp = 5.74 / 256.44 = 0.02237

[p83] Iy,g = Iy,sharp × (1 - 2δ) = 861563 × (1 - 0.04473) = 823023 mm⁴

[p84] = 82.30 cm⁴

[p85] Wel,bot = Iy / y_bot = 823023 / 76.67 = 10734.1 mm³

[p86] Wel,top = Iy / y_top = 823023 / 73.33 = 11224.1 mm³

[p87] Governing Wel = min(10734.1, 11224.1) = 10734.1 mm³

[p88] Gross section: Ag = 250.70 mm², Iy,g = 823023 mm⁴ (82.30 cm⁴)

[p89] 3. Compression Flange and Lip (Edge Stiffener)

[p90] BS EN 1993-1-3 §5.5.3.2 — Edge stiffener design

[p91] Compression flange: bp1 = 39.08 mm

[p92] Compression lip: cp = 12.04 mm

[p93] Stress ratio on flange: ψ = 1.0 (uniform compression)

[p94] ε = √(235/fyb) = √(235/350.0) = 0.8194

[p95] kσ,flange = 4.0 (internal element, ψ = 1, Table 4.1 EN 1993-1-5)

[p96] λ̄p,flange = (bp1/t) / (28.4 × ε × √kσ) = (39.08/0.96) / (28.4 × 0.8194 × √4.0)

[p97] = 40.71 / 46.542 = 0.8747

[p98] ρ = (λ̄p - 0.055(3+ψ)) / λ̄p² = (0.8747 - 0.055×4.0) / 0.8747²

[p99] = 0.8557

[p100] beff = ρ × bp1 = 0.8557 × 39.08 = 33.44 mm

[p101] be1 = be2 = beff/2 = 16.72 mm (symmetric for ψ = 1)

[p102] Lip (outstand element):

[p103] kσ,lip = 0.5 (outstand, uniform compression)

[p104] λ̄p,lip = (cp/t) / (28.4 × ε × √kσ) = (12.04/0.96) / (28.4 × 0.8194 × √0.5)

[p105] = 12.54 / 16.455 = 0.7622

[p106] ρ = (λ̄p - 0.188) / λ̄p² = (0.7622 - 0.188) / 0.7622²

[p107] = 0.9884

[p108] ceff = ρ × cp = 0.9884 × 12.04 = 11.90 mm

[p109] Edge stiffener assembly (§5.5.3.2(3)):

[p110] Consists of: be2 = 16.72 mm (flange) + ceff = 11.90 mm (lip)

[p111] As = (be2 + ceff) × t = (16.72 + 11.90) × 0.96 = 27.48 mm²

[p112] Stiffener centroid from flange: z̄s = 11.42 × 5.95 / 27.48 = 2.47 mm

[p113] Is,flange = be2×t³/12 + be2×t×z̄² = 99.5 mm⁴

[p114] Is,lip = t×ceff³/12 + ceff×t×(ceff/2-z̄)² = 272.9 mm⁴

[p115] Is = 372.4 mm⁴

[p116] Spring stiffness K (§5.5.3.2(6)):

[p117] Web flexibility (cantilever strip, depth hp = 142.08):

[p118] δ_web = 4hp³(1-ν²)/(Et³) = 4×142.08³×(1-0.3²)/(210000.0×0.96³)

[p119] = 56.191061 mm/(N/mm)

[p120] Flange flexibility (cantilever strip, span bp1 = 39.08):

[p121] δ_flange = 4bp1³(1-ν²)/(Et³) = 1.169316 mm/(N/mm)

[p122] Total: δ = δ_web + δ_flange = 57.360378 mm/(N/mm)

[p123] K = 1/δ = 0.017 N/mm/mm = 0.017 N/mm²

[p124] Elastic critical stress of edge stiffener (Eq. 5.15d):

[p125] σcr,s = 2√(K × E × Is) / As

[p126] = 2 × √(0.017 × 210000.0 × 372.4) / 27.48

[p127] = 2 × 1167.6 / 27.48

[p128] = 85.0 MPa

[p129] Distortional buckling slenderness:

[p130] λ̄d = √(fyb/σcr,s) = √(350.0/85.0) = 2.0293

[p131] λ̄d ≥ 1.38 → χd = 0.66/2.0293 = 0.3252

[p132] Reduced thickness: t_red = χd × t = 0.3252 × 0.96 = 0.3122 mm

[p133] Effective area of edge stiffener: As,eff = As × χd = 27.48 × 0.3252 = 8.94 mm²

[p134] Edge stiffener: χd = 0.3252, σcr,s = 85.0 MPa

[p135] 4. Web Effective Properties

[p136] Web stress gradient under major-axis bending:

[p137] Top of web flat: y = h_m - rm = 149.04 - 3.48 = 145.56 mm from bottom flange mid-line

[p138] Distance from NA: 69.37 mm (compression)

[p139] Bottom of web flat: y = rm = 3.48 mm from bottom flange mid-line

[p140] Distance from NA: -72.71 mm (tension)

[p141] Stress ratio: ψ = σ2/σ1 = -72.71 / 69.37 = -1.0483

[p142] Buckling coefficient for web (Table 4.1, EN 1993-1-5):

[p143] kσ = 7.81 - 6.29ψ + 9.78ψ² = 7.81 - 6.29×(-1.0483) + 9.78×(-1.0483)²

[p144] = 25.088

[p145] λ̄p,web = (hp/t) / (28.4 × ε × √kσ) = (142.08/0.96) / (28.4 × 0.8194 × √25.088)

[p146] = 148.00 / 116.561 = 1.2697

[p147] Threshold: λ̄p ≤ 0.8777 → ρ = 1.0?

[p148] ρ_web = (λ̄p - 0.055(3+ψ)) / λ̄p²

[p149] = (1.2697 - 0.055×(1.9517)) / 1.2697²

[p150] = 0.7210

[p151] Web effective widths (Table 4.1, EN 1993-1-5, ψ < 0):

[p152] Compressed zone: bc = hp/(1-ψ) = 142.08/(1-(-1.0483)) = 69.37 mm

[p153] Tension zone: bt = hp - bc = 142.08 - 69.37 = 72.71 mm (fully effective)

[p154] beff = ρ × bc = 0.7210 × 69.37 = 50.01 mm

[p155] be1 = 0.4 × beff = 20.00 mm (near compression flange)

[p156] be2 = 0.6 × beff = 30.01 mm (near neutral axis)

[p157] Ineffective zone in web: 19.35 mm

[p158] Web: ρ = 0.7210, bc = 69.37 mm, ineffective = 19.35 mm

[p159] 5. Final Effective Cross-Section Properties

[p160] Effective section calculation (flat-width model):

[p161] NA from bottom of flat web: 72.71 mm

[p162] Compression zone of flat web (above NA): bc_flat = hp - y_NA_flat = 69.37 mm

[p163] Previously computed bc = 69.37 mm (should match)

[p164] Check: compressed depth = y_top_web - ybar = 145.56 - 76.19 = 69.37 mm

[p165] (bc from ψ calculation: 69.37 mm — close match ✓)

[p166] Element-by-element effective section (flat widths + corners):

[p167] Reference axis: bottom outer fibre of section (y = 0)

[p168] Effective section elements:

[p169] Element                             A (mm²)    y (mm)     Iy,own

[p170] Bottom lip (tension)                11.56      6.02       139.6

[p171] Bottom flange (tension)             38.90      0.00       3.0

[p172] Web tension zone                    73.15      38.10      35387.5

[p173] Web comp. near NA (be2)             28.81      91.20      2161.6

[p174] Web comp. near flange (be1)         19.20      135.56     640.5

[p175] Web-flange corner (top)             3.34       147.30     3.4

[p176] Top flange be1 (web side)           16.05      149.04     1.2

[p177] Top flange be2 (lip side, t_red)    5.22       149.04     0.0

[p178] Top lip (compression, t_red)        3.72       143.09     43.8

[p179] Total effective area: A_eff = 199.94 mm²

[p180] Centroid (from bottom flange mid-line): ȳ_eff = 12281.0 / 199.94 = 61.42 mm

[p181] Iy,eff (sharp corners) = 604228 mm⁴ = 60.42 cm⁴

[p182] Rounded corner corrections (same δ = 0.02237):

[p183] Iy,eff = 604228 × (1 - 2×0.02237) = 577199 mm⁴

[p184] A_eff = 199.94 - 5.74 = 194.21 mm²

[p185] Effective section moduli:

[p186] Distance to bottom outer fibre: 61.90 mm

[p187] Distance to top outer fibre: 88.10 mm

[p188] Wel,eff,bot = Iy,eff / z_bot = 577199 / 61.90 = 9324.4 mm³

[p189] Wel,eff,top = Iy,eff / z_top = 577199 / 88.10 = 6551.8 mm³

[p190] Governing Wel,eff = min(9324.4, 6551.8) = 6551.8 mm³

[p191] Mc,Rd = Weff,min × fyb / γM0 = 6551.8 × 350.0 / 1.0 / 10⁶

[p192] = 2.29 kNm

[p193] 6. Summary and Conclusion

[p194] Cold-formed lipped channel: h=150.0, b1=47.0, b2=41.0, c=16.0, r=3.0, t=0.96 mm

[p195] Material: fyb = 350.0 MPa, E = 210000.0 MPa

[p196] Geometrical applicability: ALL CHECKS SATISFIED ✓

[p197] Gross section properties:

[p198] Ag = 250.70 mm²

[p199] Iy,g = 823023 mm⁴ (82.30 cm⁴)

[p200] ȳ (from bottom flange mid-line) = 76.19 mm

[p201] Wel,min = 10734.1 mm³

[p202] Compression flange effective widths:

[p203] λ̄p,flange = 0.8747, ρ_flange = 0.8557

[p204] beff = 33.44 mm, be1 = be2 = 16.72 mm

[p205] Edge stiffener (lip):

[p206] λ̄p,lip = 0.7622, ρ_lip = 0.9884

[p207] ceff = 11.90 mm

[p208] Is = 372.4 mm⁴, σcr,s = 85.0 MPa

[p209] λ̄d = 2.0293, χd = 0.3252

[p210] t_red = 0.3122 mm

[p211] Web effective widths:

[p212] ψ = -1.0483, kσ = 25.088

[p213] λ̄p,web = 1.2697, ρ_web = 0.7210

[p214] Compression zone bc = 69.37 mm

[p215] be1 = 20.00 mm, be2 = 30.01 mm

[p216] Ineffective zone = 19.35 mm

[p217] Effective section properties:

[p218] Aeff = 194.21 mm²

[p219] Iy,eff = 577199 mm⁴ (57.72 cm⁴)

[p220] ȳ_eff (from bottom flange mid-line) = 61.42 mm

[p221] Wel,eff,min = 6551.8 mm³

[p222] Mc,Rd = 2.29 kNm

[p223] References

[p224] BS EN 1993-1-3:2006, §5.1 — Notional flat widths and rounded corner corrections

[p225] BS EN 1993-1-3:2006, §5.2, Table 5.1 — Geometrical proportions

[p226] BS EN 1993-1-3:2006, §5.5.2 — Effective widths of internal and outstand elements

[p227] BS EN 1993-1-3:2006, §5.5.3.1 — Distortional buckling reduction factor χd

[p228] BS EN 1993-1-3:2006, §5.5.3.2 — Edge stiffener design

[p229] BS EN 1993-1-5:2006, §4.4, Table 4.1 — Plate buckling reduction factors

[p230] UK NA to BS EN 1993-1-3 — Partial factors

[p231] 