[p45] C057 — Frame Stability: Susceptibility to Second-Order Effects

[p46] 1. Building Geometry

[p47] Building: 48.0m long × 14.0m wide

[p48] Storeys: 4 storeys, heights = [5.0, 4.5, 4.5, 4.5] m

[p49] Total height = 18.5 m

[p50] Floor levels = [0.0, 5.0, 9.5, 14.0, 18.5] m

[p51] Braced bays: 2 (one at each gable end, in 6m bay)

[p52] Floor plan area = 48.0 × 14.0 = 672.0 m²

[p53] 2. ULS Action Combination

[p54] Verification route: BS EN 1990, Eq 6.10 (STR/GEO, Set B)

[p55] Σ γG,j × Gk,j  +  γQ,1 × Qk,1  +  Σ γQ,i × ψ0,i × Qk,i

[p56] Wind is the leading variable action (Qk,1 = Wk).

[p57] Partial factors (BS EN 1990, Table A1.2(B)):

[p58] γG = 1.35  (permanent, unfavourable)

[p59] γQ = 1.50  (variable)

[p60] Combination factors (UK NA to BS EN 1990, Table NA.A1.1):

[p61] ψ0 = 0.7  for office imposed loads (Category B)

[p62] ψ0 = 0.5  for snow (altitude ≤ 1000m a.s.l.)

[p63] ULS combination (wind leading):

[p64] 1.35 × Gk  +  1.50 × Wk  +  0.7 × 1.50 × Qk,floor  +  0.5 × 1.50 × Qk,roof

[p65] = 1.35 Gk  +  1.50 Wk  +  1.05 Qk,floor  +  0.75 Qk,roof

[p66] Note: BS EN 1990 UK NA permits use of Expressions 6.10a/6.10b as alternatives.

[p67] Expression 6.10 is used here as it is conservative (gives both maximum gravity

[p68] and maximum wind simultaneously) and is widely used for αcr assessments.

[p69] 3. Characteristic Actions

[p70] Wind on windward face: Fw,k = 925.0 kN (characteristic)

[p71] Roof: gk = 0.9 kN/m², qk = 0.6 kN/m² (snow)

[p72] Floor: gk = 3.7 kN/m², qk = 3.3 kN/m² (office)

[p73] Frame imperfection: φ₀ = 1/200 = 0.005

[p74] αh = 1.0, αm = 1.0

[p75] φ = φ₀ × αh × αm = 0.005 × 1.0 × 1.0 = 0.005

[p76] Computer-analysis storey drifts: [10.2, 10.7, 10.2, 8.9] mm (storey 1 to 4)

[p77] Absolute deflections: [0.0, 10.2, 20.9, 31.1, 40.0] mm (ground to roof)

[p78] 4. Vertical Actions (Accompanying Design Loads)

[p79] Roof: 1.35 × 0.9 + 0.5 × 1.5 × 0.6

[p80] = 1.215 + 0.450

[p81] = 1.665 kN/m²

[p82] Floor: 1.35 × 3.7 + 0.7 × 1.5 × 3.3

[p83] = 4.995 + 3.465

[p84] = 8.460 kN/m²

[p85] Total factored vertical load per level (whole building, A = 672.0 m²):

[p86] Roof:  1.665 × 672.0 = 1118.9 kN

[p87] Floor: 8.460 × 672.0 = 5685.1 kN

[p88] Per braced bay (÷ 2):

[p89] Roof:  559.4 kN

[p90] Floor: 2842.6 kN

[p91] Cumulative VEd at bottom of each storey (per braced bay):

[p92] Storey 1 (ground–1st): VEd = 9087.1 kN

[p93] Storey 2 (1st–2nd): VEd = 6244.6 kN

[p94] Storey 3 (2nd–3rd): VEd = 3402.0 kN

[p95] Storey 4 (3rd–roof): VEd = 559.4 kN

[p96] 5. Horizontal Actions

[p97] 5a. Design Wind Forces

[p98] Total characteristic wind: Fw,k = 925.0 kN

[p99] Design wind (whole building): γQ × Fw,k = 1.5 × 925.0 = 1387.5 kN

[p100] Per braced bay: 693.75 kN

[p101] Assuming uniform wind pressure over building height:

[p102] Wind intensity = 925.0 / 18.5 = 50.00 kN/m (characteristic, whole building)

[p103] Tributary heights for wind distribution:

[p104] 1st floor: h_trib = 4.75 m

[p105] 2nd floor: h_trib = 4.50 m

[p106] 3rd floor: h_trib = 4.50 m

[p107] Roof: h_trib = 2.25 m

[p108] Ground (to foundation): h_trib = 2.50 m

[p109] Total = 18.50 m (= 18.5 m ✓)

[p110] Design wind at each level (per braced bay):

[p111] 1st floor: (4.75/18.5) × 693.75 = 178.12 kN

[p112] 2nd floor: (4.50/18.5) × 693.75 = 168.75 kN

[p113] 3rd floor: (4.50/18.5) × 693.75 = 168.75 kN

[p114] Roof: (2.25/18.5) × 693.75 = 84.38 kN

[p115] Sum at bracing levels = 600.00 kN

[p116] Ground (to foundation) = 93.75 kN

[p117] Total = 693.75 kN (= 693.75 ✓)

[p118] 5b. Equivalent Horizontal Forces (EHF)

[p119] BS EN 1993-1-1 §5.3.2(3)

[p120] φ = 1/200 = 0.005

[p121] αh = 1.0, αm = 1.0

[p122] EHF at each level = φ × (factored vertical load at that level)

[p123] 1st floor: EHF = 0.005 × 5685.1 = 28.43 kN → per bay = 14.21 kN

[p124] 2nd floor: EHF = 0.005 × 5685.1 = 28.43 kN → per bay = 14.21 kN

[p125] 3rd floor: EHF = 0.005 × 5685.1 = 28.43 kN → per bay = 14.21 kN

[p126] Roof: EHF = 0.005 × 1118.9 = 5.59 kN → per bay = 2.80 kN

[p127] Total EHF per braced bay = 45.44 kN

[p128] 5c. Total Horizontal Force at Each Level (per braced bay)

[p129] 1st floor: H = 178.12 + 14.21 = 192.34 kN

[p130] 2nd floor: H = 168.75 + 14.21 = 182.96 kN

[p131] 3rd floor: H = 168.75 + 14.21 = 182.96 kN

[p132] Roof: H = 84.38 + 2.80 = 87.17 kN

[p133] Total = 645.44 kN

[p134] 5d. Storey Shears (per braced bay)

[p135] Storey shear = sum of all horizontal forces at and above the storey

[p136] Storey 1 (ground–1st): HEd = 192.34 + 182.96 + 182.96 + 87.17 = 645.44 kN

[p137] Storey 2 (1st–2nd): HEd = 182.96 + 182.96 + 87.17 = 453.10 kN

[p138] Storey 3 (2nd–3rd): HEd = 182.96 + 87.17 = 270.13 kN

[p139] Storey 4 (3rd–roof): HEd = 87.17 = 87.17 kN

[p140] 6. Storey Sway Quantities

[p141] Storey       h (mm)     δ (mm)     HEd (kN)     VEd (kN)

[p142] 1          5000       10.2       645.44       9087.1

[p143] 2          4500       10.7       453.10       6244.6

[p144] 3          4500       10.2       270.13       3402.0

[p145] 4          4500       8.9        87.17        559.4

[p146] 7. Frame Stability Assessment

[p147] BS EN 1993-1-1 §5.2.1(4)B:

[p148] αcr = (HEd × h) / (VEd × δH,Ed)

[p149] where:

[p150] HEd   = design horizontal reaction at bottom of storey (storey shear)

[p151] [kN]

[p152] VEd   = total design vertical load at bottom of storey (cumulative)

[p153] [kN]

[p154] h     = storey height [mm]

[p155] δH,Ed = inter-storey drift from first-order analysis [mm]

[p156] Criterion (BS EN 1993-1-1 §5.2.1(3)):

[p157] αcr ≥ 10  →  second-order effects may be neglected (elastic analysis)

[p158] αcr < 10  →  second-order effects must be accounted for

[p159] αcr < 3   →  first-order elastic analysis insufficient

[p160] Storey 1: αcr = (645.44 × 5000) / (9087.1 × 10.2)

[p161] = 3227178 / 92689

[p162] = 34.8

[p163] ≥ 10 → Second-order effects may be NEGLECTED

[p164] Storey 2: αcr = (453.10 × 4500) / (6244.6 × 10.7)

[p165] = 2038940 / 66817

[p166] = 30.5

[p167] ≥ 10 → Second-order effects may be NEGLECTED

[p168] Storey 3: αcr = (270.13 × 4500) / (3402.0 × 10.2)

[p169] = 1215608 / 34700

[p170] = 35.0

[p171] ≥ 10 → Second-order effects may be NEGLECTED

[p172] Storey 4: αcr = (87.17 × 4500) / (559.4 × 8.9)

[p173] = 392275 / 4979

[p174] = 78.8

[p175] ≥ 10 → Second-order effects may be NEGLECTED

[p176] Summary Table

[p177] Storey     h (m)    δ (mm)     HEd (kN)     VEd (kN)     αcr

[p178] 1        5.0      10.2       645.44       9087.1       34.8

[p179] 2        4.5      10.7       453.10       6244.6       30.5     ← MIN

[p180] 3        4.5      10.2       270.13       3402.0       35.0

[p181] 4        4.5      8.9        87.17        559.4        78.8

[p182] 8. Conclusion

[p183] Minimum αcr = 30.5 at storey 2

[p184] Since αcr,min = 30.5 ≥ 10:

[p185] The frame is NOT susceptible to significant second-order effects

[p186] for this wind-leading ULS combination.

[p187] Second-order effects may be neglected in the global analysis

[p188] (BS EN 1993-1-1 §5.2.1(3)).

[p189] References

[p190] BS EN 1993-1-1:2005+A1:2014, §5.2.1(3) — Criterion for neglecting 2nd-order effects

[p191] BS EN 1993-1-1:2005+A1:2014, §5.2.1(4)B — Horne method formula for αcr

[p192] BS EN 1993-1-1:2005+A1:2014, §5.3.2(3) — Equivalent horizontal forces (imperfections)

[p193] BS EN 1990:2002+A1:2005, Eq 6.10 — ULS combination of actions

[p194] UK NA to BS EN 1990, Table NA.A1.1 — Combination factors ψ0

[p195] 