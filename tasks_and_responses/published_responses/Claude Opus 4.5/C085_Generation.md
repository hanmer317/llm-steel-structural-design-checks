[p45] C085 — Double Angle Tension Member — 2×L60×60×6, S235

[p46] NEd = 220 kN

[p47] 1. Material Properties and General Data

[p48] Steel grade: S235 (EN 10025-2)

[p49] fy = 235 MPa, fu = 360 MPa (t <= 40 mm)

[p50] E = 210000 MPa

[p51] Partial factors (EN 1993-1-1, recommended values):

[p52] gamma_M0 = 1.0, gamma_M2 = 1.25

[p53] Design tensile force: NEd = 220 kN

[p54] Two equal-leg angles forming a pair (one each side of gusset plate).

[p55] Eccentricity of single-angle connection cancels for symmetric pair.

[p56] 2. Welded Alternative -- Two L50x50x5

[p57] Section: 2 x L50x50x5 (EN 10056-1)

[p58] A per angle = 480 mm2

[p59] A_total = 2 x 480 = 960 mm2

[p60] Weld configuration: longitudinal welds on both edges plus

[p61] transverse weld across end of connected leg.

[p62] No bolt holes; net area equals gross area.

[p63] 2a. Gross section yielding (6.2.3(2)(a))

[p64] Npl,Rd = A x fy / gamma_M0

[p65] = 960 x 235 / 1.0 / 1000 = 225.6 kN

[p66] NEd = 220 kN (97.5%)

[p67] 2b. Net section fracture (6.2.3(2)(b))

[p68] No holes: Anet = Agross = 960 mm2

[p69] Nu,Rd = 0.9 x Anet x fu / gamma_M2

[p70] = 0.9 x 960 x 360 / 1.25 / 1000 = 248.8 kN

[p71] NEd = 220 kN (88.4%)

[p72] 2c. Governing resistance (welded)

[p73] Nt,Rd = min(225.6, 248.8) = 225.6 kN

[p74] Governing: Gross section yielding

[p75] Welded alternative (2 x L50x50x5): NEd/Nt,Rd = 97.5% -> OK

[p76] 3. Initial Bolted Alternative -- Two L50x50x5

[p77] Section: 2 x L50x50x5

[p78] A per angle = 480 mm2, t = 5 mm

[p79] Bolt holes: d0 = 18 mm (M16 bolts)

[p80] Number of bolts per angle: 2 (single line in one leg)

[p81] Pitch p1 = 100 mm, end distance e1 = 50 mm

[p82] 3a. Gross section yielding (6.2.3(2)(a))

[p83] Npl,Rd = 960 x 235 / 1.0 / 1000 = 225.6 kN

[p84] NEd = 220 kN (97.5%) -> OK

[p85] 3b. Net section -- angles connected by one leg

[p86] EN 1993-1-8, clause 3.10.3, Table 3.9

[p87] Anet per angle = A - d0 x t = 480 - 18 x 5 = 390 mm2

[p88] For 2 bolts in one row:

[p89] p1/d0 = 100/18 = 5.56

[p90] Limits: 2.5d0 -> beta2 = 0.4; 5.0d0 -> beta2 = 0.7

[p91] p1/d0 = 5.56 >= 5.0 -> beta2 = 0.7

[p92] Nu,Rd = beta2 x Anet x fu / gamma_M2  (per angle)

[p93] = 0.7 x 390 x 360 / 1.25 / 1000 = 78.6 kN

[p94] For 2 angles: Nu,Rd = 2 x 78.6 = 157.2 kN

[p95] NEd = 220 kN (139.9%) -> FAIL

[p96] 3c. Governing resistance (initial bolted)

[p97] Nt,Rd = min(225.6, 157.2) = 157.2 kN

[p98] Governing: Net section (with beta2 reduction)

[p99] Initial bolted (2 x L50x50x5): NEd/Nt,Rd = 139.9% -> FAIL

[p100] 4. Revised Bolted Alternative -- Two L60x60x6

[p101] Section: 2 x L60x60x6 (EN 10056-1)

[p102] A per angle = 691 mm2, t = 6 mm

[p103] 4a. Gross section yielding (6.2.3(2)(a))

[p104] Npl,Rd = 2 x 691 x 235 / 1.0 / 1000 = 324.8 kN

[p105] NEd = 220 kN (67.7%) -> OK

[p106] 4b. Net section (3.10.3, Table 3.9)

[p107] Anet per angle = 691 - 18 x 6 = 583 mm2

[p108] beta2 = 0.7 (same p1/d0 ratio)

[p109] Nu,Rd = beta2 x Anet x fu / gamma_M2  (per angle)

[p110] = 0.7 x 583 x 360 / 1.25 / 1000 = 117.5 kN

[p111] For 2 angles: Nu,Rd = 2 x 117.5 = 235.1 kN

[p112] NEd = 220 kN (93.6%) -> OK

[p113] 4c. Ductility assessment (6.2.3(2))

[p114] Full net section fracture (without beta2):

[p115] Nu,Rd(full) = 0.9 x Anet x fu / gamma_M2 = 0.9 x 583 x 360 / 1.25 / 1000

[p116] = 151.1 kN per angle

[p117] Npl,Rd(gross) = 691 x 235 / 1.0 / 1000 = 162.4 kN per angle

[p118] 0.9 x Anet x fu / gamma_M2 = 151.1 < A x fy / gamma_M0 = 162.4

[p119] Non-ductile: net section fracture occurs before full yielding

[p120] of the gross section. This is a brittle failure mode.

[p121] Furthermore, with the beta2 reduction for single-leg connection:

[p122] Connection efficiency = 117.5 / 162.4 = 72.4%

[p123] The eccentricity of the single-leg bolted connection

[p124] further reduces the effective resistance, amplifying the

[p125] non-ductile failure tendency.

[p126] 4d. Governing resistance (revised bolted)

[p127] Nt,Rd = min(324.8, 235.1) = 235.1 kN

[p128] Revised bolted (2 x L60x60x6): NEd/Nt,Rd = 93.6% -> OK

[p129] 5. Summary and Conclusions

[p130] Summary Table

[p131] Check                                         Capacity        Util    Status

[p132] Welded (2xL50x50x5): Gross section            225.6 kN       97.5%        OK

[p133] Welded (2xL50x50x5): Net section              248.8 kN       88.4%        OK

[p134] Welded: GOVERNING                             225.6 kN       97.5%        OK

[p135] Bolted initial (2xL50x50x5): Gross            225.6 kN       97.5%        OK

[p136] Bolted initial (2xL50x50x5): Net              157.2 kN      139.9%      FAIL

[p137] Bolted initial: GOVERNING                     157.2 kN      139.9%      FAIL

[p138] Bolted revised (2xL60x60x6): Gross            324.8 kN       67.7%        OK

[p139] Bolted revised (2xL60x60x6): Net              235.1 kN       93.6%        OK

[p140] Bolted revised: GOVERNING                     235.1 kN       93.6%        OK

[p141] Conclusions:

[p142] a) Welded alternative (2 x L50x50x5): ADEQUATE at 97.5%.

[p143] Gross section yielding governs. Full section capacity developed

[p144] through the welded connection.

[p145] b) Initial bolted alternative (2 x L50x50x5): INADEQUATE at 139.9%.

[p146] Net section with beta2 reduction governs. The single-leg

[p147] bolted connection reduces the effective resistance below NEd.

[p148] c) Revised bolted alternative (2 x L60x60x6): ADEQUATE at 93.6%.

[p149] Net section with beta2 reduction governs. The larger angles

[p150] provide sufficient resistance, but the failure mode is non-ductile

[p151] (net section fracture before full gross section yielding).

[p152] References

[p153] EN 1993-1-1:2005, 6.2.3 -- Tension resistance

[p154] EN 1993-1-8:2005, 3.10.3 -- Angles connected by one leg, Table 3.9

[p155] EN 10025-2 -- S235 material properties

[p156] EN 10056-1 -- Equal-leg angle section dimensions

[p157] 