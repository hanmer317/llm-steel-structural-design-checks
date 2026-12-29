[p45] C101 — Welded I-Section Beam-Column — 200×200×6, Grade 1.4401

[p46] 1. Actions and Properties

[p47] 1a. Design actions

[p48] NEd = 120.0 kN (compression)

[p49] Eccentricity e = 200 mm

[p50] MEd = NEd × e = 120.0 × 200/1000 = 24.0 kNm

[p51] (EN 1993-1-1, 5.2 — first-order moment from eccentricity)

[p52] 1b. Material properties — Grade 1.4401 (austenitic)

[p53] Reference: Design Manual for Structural Stainless Steel 3rd Ed., Table 2.2

[p54] fy  = 220 MPa (0.2% proof stress)

[p55] fu  = 520 MPa

[p56] E   = 200000 MPa

[p57] G   = 76923 MPa

[p58] Partial factors (Design Manual 3rd Ed., EN recommended values):

[p59] γM0 = 1.10   γM1 = 1.10   γM2 = 1.25

[p60] 1c. Section geometry — Welded I-section 200×200×6

[p61] h = 200 mm, b = 200 mm, tw = 6 mm, tf = 6 mm

[p62] hw = h − 2tf = 200 − 12 = 188 mm

[p63] Weld throat a = 3 mm

[p64] Column height L = 3500 mm

[p65] Gross area A = 2×200×6 + 188×6

[p66] = 2400 + 1128 = 3528 mm²

[p67] Iy = tw×hw³/12 + 2×b×tf×(hw/2 + tf/2)²

[p68] = 6×188³/12 + 2×200×6×97.0²

[p69] = 3322336 + 22581600

[p70] = 25903936 mm⁴  (2590.4 cm⁴)

[p71] Wel,y = Iy / (h/2) = 25903936 / 100 = 259039 mm³  (259.0 cm³)

[p72] Wpl,y = 2×[b×tf×(hw/2+tf/2) + tw×(hw/2)×(hw/4)]

[p73] = 2×[200×6×97.0 + 6×94×47]

[p74] = 2×[116400 + 26508]

[p75] = 285816 mm³  (285.8 cm³)

[p76] Iz = 2×tf×b³/12 + hw×tw³/12 = 8003384 mm⁴  (800.3 cm⁴)

[p77] 2. Classification and Effective Properties

[p78] ε = √(235/fy × E/210000)  (Design Manual 3rd Ed., Table 4.2)

[p79] = √(235/220 × 200000/210000)

[p80] = √(1.0682 × 0.95238) = √1.0173

[p81] = 1.0086

[p82] 2a. Flange classification (outstand, Table 4.2)

[p83] cf = (b − tw)/2 = (200 − 6)/2 = 97.0 mm

[p84] cf/tf = 97.0/6 = 16.17

[p85] Class limits for outstand elements (Design Manual Table 4.2):

[p86] Class 1: cf/tf ≤ 9ε  = 9×1.0086 = 9.08

[p87] Class 2: cf/tf ≤ 10ε = 10×1.0086 = 10.09

[p88] Class 3: cf/tf ≤ 14ε = 14×1.0086 = 14.12

[p89] 16.17 > 14.12  →  Flanges are Class 4

[p90] 2b. Web classification (internal, Table 4.2)

[p91] cw = hw = 188 mm (welded section, no root radius)

[p92] cw/tw = 188/6 = 31.33

[p93] For combined N+M (plastic stress distribution):

[p94] α = 0.5 + NEd/(2·fy·tw·cw)

[p95] = 0.5 + 120000/(2×220×6×188)

[p96] = 0.5 + 0.2418 = 0.7418

[p97] Class 1 limit: 396ε/(13α−1) = 396×1.0086/(9.643−1) = 46.21

[p98] Class 2 limit: 456ε/(13α−1) = 456×1.0086/(9.643−1) = 53.21

[p99] Elastic stress check for Class 3:

[p100] σ_top_web = N/A + M·(hw/2)/Iy = 121.10 MPa (compression)

[p101] σ_bot_web = N/A − M·(hw/2)/Iy = -53.08 MPa (tension)

[p102] ψ = -53.08/121.10 = -0.4383

[p103] Class 3 limit: 42ε/(0.67+0.33ψ) = 80.63

[p104] 31.33 < 46.21  →  Web is Class 1

[p105] Overall cross-section classification: Class 4

[p106] (governed by flanges)

[p107] 2c. Effective flange properties

[p108] EN 1993-1-5 Section 4, adapted per EN 1993-1-4/Design Manual 3rd Ed.

[p109] --- Effective area under pure compression ---

[p110] Buckling factor kσ = 0.43  (Table 4.2 EN 1993-1-5, outstand, uniform compr.)

[p111] λ̄p = (cf/tf)/(28.4·ε·√kσ)

[p112] = 16.17/(28.4×1.0086×√0.43)

[p113] = 16.17/18.784 = 0.8607

[p114] λ̄p = 0.8607 > 0.748 → plate reduction applies

[p115] ρ = 1/λ̄p − 0.188/λ̄p²  (EN 1993-1-5 Eq. 4.2, outstand)

[p116] = 1/0.8607 − 0.188/0.7408

[p117] = 1.1619 − 0.2538 = 0.9081

[p118] beff = ρ × cf = 0.9081 × 97.0 = 88.1 mm

[p119] Area lost per outstand = (cf − beff)×tf = (97.0 − 88.1)×6 = 53.5 mm²

[p120] Total area lost (4 outstands) = 4×53.5 = 214.0 mm²

[p121] Aeff (pure compression) = 3528 − 214.0 = 3314.0 mm²

[p122] Under pure compression, effective section remains doubly symmetric.

[p123] Neutral axis shift eN = 0

[p124] --- Web under pure compression ---

[p125] kσ,web = 4.0  (internal, ψ=1)

[p126] λ̄p,web = 31.33/(28.4×1.0086×√4.0) = 0.5469

[p127] λ̄p = 0.5469 < 0.651 → Web fully effective under compression

[p128] 2d. Effective bending properties

[p129] Under pure bending about y-y:

[p130] Top flange: uniform compression → reduction applies

[p131] Bottom flange: tension → fully effective (ρ = 1.0)

[p132] Web: bending ψ = −1 → check:

[p133] kσ,web = 23.9  (internal, ψ=−1)

[p134] λ̄p,web = 31.33/(28.4×1.0086×√23.9) = 0.2237

[p135] λ̄p = 0.2237 < 0.651 → Web fully effective under bending

[p136] Compression flange reduction (same ρ = 0.9081):

[p137] beff = 88.1 mm per outstand

[p138] Area lost from top flange = 2×53.5 = 107.0 mm²

[p139] Aeff (bending) = 3528 − 107.0 = 3421.0 mm²

[p140] Neutral axis shift (toward tension flange):

[p141] ΔzNA = A_lost × ȳ_removed / Aeff_bend

[p142] = 107.0 × 97.0 / 3421.0

[p143] = 3.03 mm

[p144] Iy,eff (about original centroid):

[p145] I_removed = 2×[(cf−beff)×tf³/12 + (cf−beff)×tf×ȳ²]

[p146] = 2×[160.5 + 503331.8]

[p147] = 1006985 mm⁴

[p148] Iy,eff (orig.) = 25903936 − 1006985 = 24896951 mm⁴

[p149] Iy,eff (about shifted centroid):

[p150] = 24896951 − 3421.0×3.03²

[p151] = 24896951 − 31483

[p152] = 24865469 mm⁴  (2486.5 cm⁴)

[p153] Distance to compression edge: z_c = h/2 + ΔzNA = 100 + 3.03 = 103.03 mm

[p154] Distance to tension edge:     z_t = h/2 − ΔzNA = 100 − 3.03 = 96.97 mm

[p155] Weff,y = Iy,eff / z_c = 24865469 / 103.03 = 241334 mm³  (241.3 cm³)

[p156] 3. Major Axis Flexural Buckling

[p157] EN 1993-1-4 Clause 5.4, Design Manual 3rd Ed. Section 5.3

[p158] Lcr,y = 3500 mm (pin-ended column)

[p159] Ncr,y = π²EIy / Lcr²

[p160] = π²×200000×25903936 / 3500²

[p161] = 4174067 N  (4174.1 kN)

[p162] (using gross Iy for elastic critical load)

[p163] NRk = Aeff × fy = 3314.0 × 220 = 729085 N  (729.1 kN)

[p164] λ̄y = √(NRk/Ncr,y) = √(729085/4174067) = 0.4179

[p165] Buckling curve: welded open section, stainless steel

[p166] Design Manual 3rd Ed., Table 5.2: α = 0.49, λ̄₀ = 0.20

[p167] Φ = 0.5×[1 + α×(λ̄ − λ̄₀) + λ̄²]

[p168] = 0.5×[1 + 0.49×(0.4179 − 0.2) + 0.1747]

[p169] = 0.5×[1 + 0.1068 + 0.1747]

[p170] = 0.6407

[p171] χy = 1/(Φ + √(Φ² − λ̄²))

[p172] = 1/(0.6407 + √(0.4105 − 0.1747))

[p173] = 1/(0.6407 + 0.4857)

[p174] = 0.8878

[p175] Nb,Rd = χy × Aeff × fy / γM1

[p176] = 0.8878 × 3314.0 × 220 / 1.10

[p177] = 588434 N = 588.4 kN

[p178] NEd/Nb,Rd = 120.0/588.4 = 0.204 (20.4%)  ADEQUATE

[p179] 4. Combined Axial Compression and Major-Axis Bending

[p180] EN 1993-1-1 Eq 6.61, adapted per Design Manual 3rd Ed. Section 5.6

[p181] Engineering interpretation:

[p182] Minor axis buckling is prevented → only Eq 6.61 applies (major axis)

[p183] Lateral-torsional buckling is also prevented by the lateral restraints

[p184] → χLT = 1.0

[p185] My,Rk = Weff,y × fy = 241334 × 220 = 53093390 N·mm

[p186] My,Rd = My,Rk / γM1 = 53093390 / 1.10 = 48266719 N·mm = 48.3 kNm

[p187] Additional moment ΔMy,Ed = NEd × eN = 120.0 × 0.0/1000 = 0.000 kNm

[p188] (eN = 0 because effective section under pure compression remains doubly symmetric)

[p189] My,Ed,total = MEd + ΔMy,Ed = 24.0 + 0.000 = 24.000 kNm

[p190] --- Interaction factor kyy (EN 1993-1-1, Annex B, Table B.1) ---

[p191] For pin-ended column with eccentric load → uniform moment (ψ = 1)

[p192] ψ = 1.0 (equal end moments from constant eccentricity)

[p193] Cmy = 0.6 + 0.4×ψ = 0.6 + 0.4×1.0 = 1.00  (≥ 0.4) ✓

[p194] (EN 1993-1-1, Table B.3)

[p195] χy·NRk/γM1 = 0.8878×729.1/1.10 = 588.4 kN

[p196] kyy = Cmy × [1 + (λ̄y − 0.2) × NEd/(χy·NRk/γM1)]

[p197] = 1.00 × [1 + (0.4179 − 0.2) × 120.0/588.4]

[p198] = 1.00 × [1 + 0.2179 × 0.2039]

[p199] = 1.00 × 1.0444

[p200] = 1.0444

[p201] Upper bound: Cmy × [1 + 0.8 × NEd/(χy·NRk/γM1)]

[p202] = 1.00 × [1 + 0.8 × 0.2039]

[p203] = 1.1631

[p204] kyy = min(1.0444, 1.1631) = 1.0444

[p205] --- Interaction check (Eq 6.61) ---

[p206] NEd/(χy·NRk/γM1) + kyy × My,Ed/(χLT·My,Rk/γM1) ≤ 1.0

[p207] Term 1: NEd/(χy·Aeff·fy/γM1) = 120.0/588.4 = 0.2039

[p208] Term 2: kyy × My,Ed/(Weff,y·fy/γM1) = 1.0444 × 24.000/48.3 = 0.5193

[p209] Total = 0.2039 + 0.5193 = 0.7233

[p210] Combined interaction (Eq 6.61): 0.723 (72.3%)  ADEQUATE

[p211] 5. Summary

[p212] Cross-section classification             Class 4 (Class 4 flanges, Class 1 web)

[p213] Aeff (pure compression)                  3314.0 mm²

[p214] Weff,y (bending, compression side)       241334 mm³

[p215] Neutral axis shift eN (pure compr.)      0.0 mm (symmetric)

[p216] Flexural buckling  χy = 0.8878        Nb,Rd = 588.4 kN

[p217] Compression check  NEd/Nb,Rd             0.204  (20.4%)  ADEQUATE

[p218] Combined Eq 6.61                         0.723  (72.3%)  ADEQUATE

[p219] Governing utilisation: 72.3%

[p220] Governing check: Combined Eq 6.61

[p221] The 200×200×6 welded I-section in grade 1.4401 stainless steel is ADEQUATE

[p222] for NEd = 120 kN at eccentricity e = 20 cm (MEd = 24.0 kNm).

[p223] References

[p224] Design Manual for Structural Stainless Steel, 3rd Edition

[p225] EN 1993-1-4:2006 (Stainless steel)

[p226] EN 1993-1-1:2005, Clause 6.3.3 and Annex B (Beam-columns)

[p227] EN 1993-1-5:2006, Section 4 (Plate buckling, effective widths)

[p228] 