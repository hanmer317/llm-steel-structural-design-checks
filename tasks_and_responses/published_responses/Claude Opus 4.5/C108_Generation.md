[p52] C108 — Non-Bearing Column Splice (Packing Reduction)

[p53] C108 -- Non-Bearing Column Splice Verification

[p54] 

[p55] 1. Actions and Component Forces

[p56] 

[p57] Design actions (persistent/transient ULS):

[p58]   N_Ed,G = 825.0 kN (permanent component)

[p59]   N_Ed,Q = 942.0 kN (variable component)

[p60]   N_Ed   = N_Ed,G + N_Ed,Q = 825.0 + 942.0 = 1767.0 kN (compression)

[p61]   M_Ed   = 15.0 kNm

[p62]   V_Ed   = 8.0 kN

[p63] 

[p64] Non-bearing splice (column ends not in bearing contact, g_v = 10 mm gap).

[p65] All design forces must be transferred through the splice plates and bolts.

[p66] 

[p67] 1a. Section Properties

[p68] 

[p69] Upper column: 203×203×60 UKC

[p70]   h = 209.6 mm, b = 205.8 mm, tw = 9.4 mm, tf = 14.2 mm, r = 10.2 mm

[p71]   A = 7640.0 mm², Iy = 61.25 × 10⁶ mm⁴

[p72] 

[p73] Lower column: 254×254×89 UKC

[p74]   h = 260.3 mm, b = 256.3 mm, tw = 10.3 mm, tf = 17.3 mm, r = 12.7 mm

[p75]   A = 11400.0 mm²

[p76] 

[p77] 1b. Material Properties

[p78] 

[p79] All components S355 steel.

[p80] EN 10025-2, Table 7 / EN 1993-1-1 Table 3.1:

[p81]   Upper column (tf=14.2 mm ≤ 16): fy = 355 MPa, fu = 510 MPa

[p82]   Lower column flange (tf=17.3 mm > 16): fy = 345 MPa

[p83]   Lower column web (tw=10.3 mm ≤ 16): fy = 355 MPa, fu = 510 MPa

[p84]   Flange cover plate (12.0 mm): fy = 355 MPa, fu = 510 MPa

[p85]   Web cover plate (8.0 mm): fy = 355 MPa, fu = 510 MPa

[p86]   Flange packing (25.0 mm): fy = 345 MPa

[p87] 

[p88] Partial factors (UK NA to EN 1993-1-1 / EN 1993-1-8):

[p89]   γM0 = 1.0, γM1 = 1.0, γM2 = 1.25

[p90] 

[p91] 1c. Bolt Properties

[p92] 

[p93]   M24 Class 8.8: d = 24.0 mm, d0 = 26.0 mm

[p94]   fub = 800 MPa, As = 353 mm²

[p95]   Threads in shear plane → αv = 0.6

[p96] 

[p97]   Fv,Rd = αv × fub × As / γM2 = 0.6 × 800.0 × 353.0 / 1.25 / 1000

[p98]          = 135.55 kN per shear plane

[p99]   (EN 1993-1-8, Table 3.4)

[p100] 

[p101] 1d. Force Distribution

[p102] 

[p103] Forces distributed based on upper column section (smaller section governs).

[p104] 

[p105]   Aw = (h - 2tf) × tw = (209.6 - 2×14.2) × 9.4 = 181.2 × 9.4 = 1703.3 mm²

[p106]   Af = b × tf = 205.8 × 14.2 = 2922.4 mm² (per flange)

[p107]   A_id = Aw + 2Af = 1703.3 + 2×2922.4 = 7548.0 mm²

[p108] 

[p109]   yf = (h - tf)/2 = (209.6 - 14.2)/2 = 97.7 mm

[p110]   Iw = tw×(h-2tf)³/12 = 9.4×181.2³/12 = 4.66 × 10⁶ mm⁴

[p111]   If = b×tf³/12 + b×tf×yf² = 205.8×14.2³/12 + 205.8×14.2×97.7² = 27.94 × 10⁶ mm⁴

[p112]   I_id = Iw + 2If = 4.66 + 2×27.94 = 60.55 × 10⁶ mm⁴

[p113] 

[p114]   N_web = NEd × Aw/A_id = 1767.0 × 1703.3/7548.0 = 398.74 kN

[p115]   N_fl  = NEd × Af/A_id = 1767.0 × 2922.4/7548.0 = 684.13 kN (per flange)

[p116] 

[p117]   M_web = MEd × Iw/I_id = 15.0 × 4.66/60.55 = 1.155 kNm

[p118]   M_fl  = MEd × If/I_id = 15.0 × 27.94/60.55 = 6.923 kNm (per flange)

[p119] 

[p120] Flange force from bending (elastic stress method):

[p121]   F_M = MEd × yf × Af / I_id

[p122]       = 15.0×10³ × 97.7 × 2922.4 / 60.55×10⁶

[p123]       = 70.73 kN

[p124] 

[p125] Flange component forces:

[p126]   Tension flange:     F_t = -N_fl + F_M = -684.13 + 70.73 = -613.40 kN

[p127]   (Net compression: 613.40 kN)

[p128]   Compression flange: F_c = N_fl + F_M = 684.13 + 70.73 = 754.86 kN

[p129] 

[p130]   Governing flange force = 754.86 kN (compression)

[p131] 

[p132]   V_web = V_Ed = 8.0 kN (all shear to web)

[p133] 

[p134] Upper column web demand:

[p135]   N_web = 398.74 kN (axial, compression)

[p136]   M_web = 1.155 kNm (from moment distribution)

[p137]   V_web = 8.0 kN

[p138] 

[p139] 

[p140] 2. Flange Cover Plates

[p141] 

[p142] Flange cover plate geometry:

[p143]   690 × 210 × 12 mm, S355

[p144]   Bolt layout: 2 columns at 100.0 mm gauge, e2 = 55.0 mm

[p145]   4 rows per side at p1 = 80.0 mm pitch, e1 = 50.0 mm end distance

[p146]   8 bolts per column side (8 upper, 8 lower)

[p147]   Pitch across splice = 110.0 mm

[p148] 

[p149] Flange packing:

[p150]   340 × 210 × 25.0 mm, S355

[p151]   Required because upper column flange is thinner than lower column flange

[p152]   Packing thickness tp = 25.0 mm

[p153] 

[p154] 2a. Packing Reduction Factor

[p155] 

[p156] EN 1993-1-8, Cl 3.6.1(12):

[p157] Where bolts pass through packing > 1/3 of bolt diameter,

[p158] the design shear resistance is reduced by factor βp.

[p159] 

[p160]   d/3 = 24.0/3 = 8.0 mm

[p161]   tp = 25.0 mm > 8.0 mm → packing reduction applies

[p162] 

[p163]   βp = 9d / (8d + 3tp) = 9×24 / (8×24 + 3×25)

[p164]      = 216 / (192 + 75) = 216 / 267

[p165]      = 0.8090

[p166] 

[p167]   Fv,Rd (with packing) = 135.55 × 0.8090 = 109.66 kN

[p168]   Applies to upper column side only (packing present)

[p169] 

[p170] 2b. Long Joint Check

[p171] 

[p172]   Lj = 3 × 80.0 = 240 mm (one side)

[p173]   15d = 15 × 24.0 = 360 mm

[p174]   Lj = 240 mm ≤ 15d = 360 mm → No long joint reduction (βLf = 1.0)

[p175]   (EN 1993-1-8, Cl 3.8)

[p176] 

[p177] 2c. Flange Bolt Group Shear

[p178] 

[p179]   Upper column side: Fv,Rd = 109.66 × 1.0000 = 109.66 kN/bolt

[p180]   Lower column side: Fv,Rd = 135.55 × 1.0000 = 135.55 kN/bolt

[p181] 

[p182]   Bolt group capacity (upper side, governs):

[p183]   = 8 × 109.66 = 877.28 kN

[p184] 

[p185]   Flange force = 754.86 kN

[p186]   Utilisation = 754.86 / 877.28 = 86.0%

[p187]   Flange bolt group shear: ADEQUATE (86.0%)

[p188] 

[p189] 2d. Flange Bearing Checks

[p190] 

[p191] Bearing on flange cover plate (t = 12 mm):

[p192]   End bolt: αd = e1/(3d0) = 50.0/(3×26.0) = 0.641

[p193]   Inner bolt: αd = p1/(3d0) - 1/4 = 80.0/(3×26.0) - 0.25 = 0.776

[p194]   fub/fu = 800.0/510.0 = 1.569

[p195]   αb (end) = min(0.641, 1.569, 1.0) = 0.641

[p196]   αb (inner) = min(0.776, 1.569, 1.0) = 0.776

[p197] 

[p198]   k1 (edge, e2): 2.8×55.0/26.0 - 1.7 = 4.223

[p199]   k1 (inner, p2): 1.4×100.0/26.0 - 1.7 = 3.685

[p200]   k1 = min(2.500, 2.500, 2.5) = 2.500

[p201] 

[p202]   Fb,Rd (end) = k1 × αb × fu × d × t / γM2

[p203]              = 2.500 × 0.641 × 510.0 × 24.0 × 12.0 / 1.25 / 1000

[p204]              = 188.31 kN

[p205]   Fb,Rd (inner) = 2.500 × 0.776 × 510.0 × 24.0 × 12.0 / 1.25

[p206]                = 227.85 kN

[p207] 

[p208] Bearing on upper column flange (tf = 14.2 mm):

[p209]   e2 = (b - gauge)/2 = (205.8 - 100.0)/2 = 52.9 mm

[p210]   Column extends above splice → all bolts are inner (αd = p1/(3d0) - 1/4)

[p211]   αd = 80.0/(3×26.0) - 0.25 = 0.776

[p212]   αb = min(0.776, 1.569, 1.0) = 0.776

[p213]   k1 = min(2.8×52.9/26.0 - 1.7, 2.5) = min(3.997, 2.5) = 2.500

[p214] 

[p215]   Fb,Rd = 2.500 × 0.776 × 510.0 × 24.0 × 14.2 / 1.25 / 1000

[p216]         = 269.63 kN per bolt

[p217] 

[p218]   Governing bearing per bolt = min(188.31, 269.63) = 188.31 kN

[p219]   Governing bolt resistance = min(shear=109.66, bearing=188.31) = 109.66 kN

[p220]   Bolt group = 8 × 109.66 = 877.28 kN

[p221] 

[p222]   Flange bolt group (governed by shear): ADEQUATE (86.0%)

[p223] 

[p224] 2e. Flange Cover Plate Compression

[p225] 

[p226]   A_gross = 210.0 × 12.0 = 2520 mm²

[p227]   Npl,Rd = A × fy / γM0 = 2520 × 355.0 / 1.0 / 1000 = 894.60 kN

[p228]   Utilisation = 754.86 / 894.60 = 84.4%

[p229]   Flange plate gross compression: ADEQUATE (84.4%)

[p230] 

[p231]   (For compression, bolt holes filled by bolts → gross section governs)

[p232] 

[p233] 

[p234] 3. Web Cover Plates

[p235] 

[p236] Web cover plate geometry:

[p237]   350 × 150 × 8 mm, S355 (one plate each side of web)

[p238]   Bolt layout: 2 columns at 80.0 mm gauge, e2 = 35.0 mm

[p239]   2 rows per side at p1 = 80.0 mm, e1 = 40.0 mm end distance

[p240]   4 bolts per column per web plate

[p241]   Two web plates → bolts in double shear

[p242] 

[p243] 3a. Web Bolt Group Analysis

[p244] 

[p245]   Bolt positions relative to centroid: (±40, ±40) mm

[p246]   Ip = n × (dx² + dy²) = 4 × (40² + 40²) = 12800 mm²

[p247] 

[p248]   M_bg = M_web = 1.155 kNm

[p249]   (Shear acts through bolt group centroid → no additional eccentricity)

[p250] 

[p251]   Direct N per bolt = 398.74/4 = 99.69 kN (vertical)

[p252]   Direct V per bolt = 8.0/4 = 2.00 kN (horizontal)

[p253]   Moment force per bolt = M × r / Ip = 1.155×10³ × 56.6 / 12800 = 5.102 kN

[p254] 

[p255]   Moment force x-component = 5.102 × 40/56.6 = 3.608 kN

[p256]   Moment force y-component = 5.102 × 40/56.6 = 3.608 kN

[p257]   Critical bolt: Fx = 2.00 + 3.608 = 5.608 kN

[p258]                  Fy = 99.69 + 3.608 = 103.293 kN

[p259]   Resultant = √(5.608² + 103.293²) = 103.45 kN

[p260] 

[p261]   Bolt shear (double shear, no packing): 2 × 135.55 = 271.10 kN

[p262] 

[p263] Bearing on web cover plate (t = 8 mm):

[p264]   αd (end) = e1/(3d0) = 40.0/(3×26.0) = 0.513

[p265]   αd (inner) = p1/(3d0) - 1/4 = 0.776

[p266]   αb = min(0.513, 1.569, 1.0) = 0.513

[p267]   k1 (edge): 2.8×35.0/26.0 - 1.7 = 2.069

[p268]   k1 (inner): 1.4×80.0/26.0 - 1.7 = 2.500

[p269]   k1 = min(2.069, 2.500, 2.5) = 2.069

[p270] 

[p271]   Fb,Rd (one plate) = 2.069 × 0.513 × 510.0 × 24.0 × 8.0 / 1.25 / 1000 = 83.13 kN

[p272]   Fb,Rd (two plates) = 2 × 83.13 = 166.25 kN

[p273] 

[p274] Bearing on upper column web (tw = 9.4 mm):

[p275]   e2,w = 53.0 mm (given)

[p276]   αd = p1/(3d0) - 1/4 = 0.776 (inner bolts, column extends)

[p277]   αb = min(0.776, 1.569, 1.0) = 0.776

[p278]   k1 = min(2.8×53.0/26.0 - 1.7, 2.5) = min(4.008, 2.5) = 2.500

[p279]   Fb,Rd = 2.500 × 0.776 × 510.0 × 24.0 × 9.4 / 1.25 / 1000 = 178.48 kN

[p280] 

[p281]   Bolt shear (double) = 271.10 kN

[p282]   Plate bearing (2 plates) = 166.25 kN

[p283]   Column web bearing = 178.48 kN

[p284]   Governing = 166.25 kN (web plate bearing)

[p285] 

[p286]   Critical bolt force = 103.45 kN

[p287]   Utilisation = 103.45 / 166.25 = 62.2%

[p288]   Web bolt group: ADEQUATE (62.2%)

[p289] 

[p290] 3b. Web Cover Plate Compression

[p291] 

[p292]   A_gross = 150.0 × 8.0 = 1200 mm² (one plate)

[p293]   Npl,Rd = 2 × A × fy / γM0 = 2 × 1200.0 × 355.0 / 1.0 / 1000 = 852.00 kN

[p294]   N_web = 398.74 kN

[p295]   Utilisation = 398.74 / 852.00 = 46.8%

[p296]   Web plate compression: ADEQUATE (46.8%)

[p297] 

[p298] 

[p299] 4. Upper Column Web

[p300] 

[p301] 4a. Longitudinal End Distance e1,w

[p302] 

[p303]   Distance from splice centre to innermost web bolt = p_splice/2 = 55 mm

[p304]   Distance from splice centre to column end = gv/2 = 5 mm

[p305]   e1,w = p_splice/2 - gv/2 = 55 - 5 = 50 mm

[p306] 

[p307] 4b. Upper Column Web Bearing and Shear at Inner Bolt

[p308] 

[p309]   Inner bolt (nearest gap), e1,w = 50 mm:

[p310]   αd = e1,w/(3d0) = 50/(3×26.0) = 0.641

[p311]   αb = min(0.641, 1.569, 1.0) = 0.641

[p312]   k1 = 2.500 (from e2,w = 53.0 mm, as before)

[p313]   Fb,Rd = 2.500 × 0.641 × 510.0 × 24.0 × 9.4 / 1.25 / 1000

[p314]         = 147.51 kN

[p315] 

[p316]   Force on critical bolt (from bolt group analysis) = 103.45 kN

[p317]   Utilisation = 103.45 / 147.51 = 70.1%

[p318]   Upper column web bearing (inner bolt): ADEQUATE (70.1%)

[p319] 

[p320]   Bolt shear resistance already verified in Section 3.

[p321] 

[p322] 

[p323] 5. Structural Integrity Scope

[p324] 

[p325] Accidental design tying tension = 460 kN

[p326] 

[p327] The structural integrity tying force requires separate verification of:

[p328] • Net section tension through bolt holes in cover plates

[p329] • Bolt tension/shear under tying force

[p330] • Block tearing of plates and column flanges/web

[p331] 

[p332] This separate numerical tying verification is outside the scope of this task.

[p333] The adequacy under compression and shear ULS does not, by itself, demonstrate

[p334] structural integrity under the 460 kN accidental tying tension.

[p335] 

[p336]   Structural integrity tying check: NOTED — separate verification required

[p337] 

[p338] 

[p339] 6. Summary

[p340] 

[p341] SUMMARY TABLE

[p342] Check                                         Util.  Verdict

[p343] • -----------------------------------------  --------  ----------

[p344] Flange bolt shear (with packing)              86.0%  ADEQUATE

[p345] Flange bolt group (gov.)                      86.0%  ADEQUATE

[p346] Flange plate compression                      84.4%  ADEQUATE

[p347] Web bolt group                                62.2%  ADEQUATE

[p348] Web plate compression                         46.8%  ADEQUATE

[p349] Upper column web bearing                      70.1%  ADEQUATE

[p350] 

[p351] Governing check: Flange bolt shear (with packing) at 86.0%

[p352] 

[p353]   OVERALL VERDICT: ALL ULS CHECKS ADEQUATE

[p354]   Structural integrity (460 kN tying): Separate verification required (outside scope)

[p355] 

[p356] REFERENCES

[p357] • EN 1993-1-1:2005 + UK NA: General rules

[p358] • EN 1993-1-8:2005 + UK NA: Design of joints

[p359] • EN 1993-1-8 Table 3.4: Bearing resistance and bolt shear

[p360] • EN 1993-1-8 Cl 3.6.1(12): Packing reduction factor

[p361] • EN 1993-1-8 Cl 3.8: Long joints

[p362] • EN 10025-2: Material properties

[p363] • Blue Book (SCI P363): Section properties for UKC sections

[p364] 