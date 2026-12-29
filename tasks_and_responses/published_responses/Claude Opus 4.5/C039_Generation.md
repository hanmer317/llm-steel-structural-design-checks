[p801] C039 — Bolted Cover-Plate Splice, Category B — 457×191×67 UKB, S275

[p802] 1. Section Data, Materials and Partial Factors

[p803] Beam: 457×191×67 UKB, S275

[p804] h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2 mm

[p805] d (between flanges) = 428.0 mm

[p806] A = 8550 mm²,  Iy = 29380 cm⁴

[p807] S275 (t ≤ 16 mm): fy = 275 MPa, fu = 430 MPa

[p808] Bolts: M20 Class 8.8, d₀ = 22 mm (normal holes)

[p809] fub = 800 MPa, As = 245 mm²

[p810] Flange cover plates: 180×12×560 mm, S275

[p811] Gauge = 120 mm, e₁ = 60, p₁ = 80, e₂ = 30.0 mm

[p812] 3 rows × 2 cols = 6 bolts per half, single shear

[p813] Web cover plates (×2): 410×340×10 mm, S275

[p814] Horizontal pitch = 85, vertical pitch = 120 mm

[p815] End dist = 50, edge dist = 50 mm

[p816] Nearest bolt line = 70 mm from joint

[p817] 3 rows × 2 cols = 6 bolts per half, double shear

[p818] Class A surfaces, μ = 0.5, ks = 1.0

[p819] γM0 = 1.0, γM1 = 1.0, γM2 = 1.25, γM3,ser = 1.1

[p820] ULS: V = 150.0, N = 150.0 kN (comp), M = 200.0 kNm

[p821] SLS: V = 100.0, N = 100.0 kN (comp), M = 133.0 kNm

[p822] 2. Distribution of Splice Actions

[p823] Aw = 428.0 × 8.5 = 3638.0 mm²

[p824] Af = 189.9 × 12.7 = 2411.7 mm² (per flange)

[p825] A_idealized = 8461.5 mm²

[p826] Iw = tw·d³/12 = 55.54×10⁶ mm⁴

[p827] yf = (h − tf)/2 = 220.35 mm

[p828] If (one flange) = 117.13×10⁶ mm⁴

[p829] I_idealized = 289.80×10⁶ mm⁴  (cf. Iy = 293.8×10⁶)

[p830] Area fractions:  web = 0.4299, each flange = 0.2850

[p831] I fractions:     web = 0.1916, flanges = 0.8084

[p832] --- ULS distribution ---

[p833] N_web = 64.49 kN,   N_flange = 42.75 kN (comp, per flange)

[p834] M_web = 38.33 kNm,  M_flanges = 161.67 kNm

[p835] F_M (flange bending force) = 366.75 kN per flange

[p836] Tension flange: 366.75 − 42.75 = 324.00 kN

[p837] Compression flange: 366.75 + 42.75 = 409.51 kN

[p838] V_web = 150.00 kN (full shear to web)

[p839] --- SLS distribution ---

[p840] N_web = 42.99 kN,   N_flange = 28.50 kN (comp, per flange)

[p841] M_web = 25.49 kNm,  M_flanges = 107.51 kNm

[p842] F_M (flange bending force) = 243.89 kN per flange

[p843] Tension flange: 243.89 − 28.50 = 215.39 kN

[p844] Compression flange: 243.89 + 28.50 = 272.39 kN

[p845] V_web = 100.00 kN (full shear to web)

[p846] 3. Bolt Strengths

[p847] Fp,C = 0.7 × 800 × 245 / 10³ = 137.2 kN

[p848] Slip resistance at SLS (γM3,ser = 1.1):

[p849] Single shear: Fs,Rd,ser = 1.0×1×0.5×137.2/1.1 = 62.36 kN

[p850] Double shear: Fs,Rd,ser = 1.0×2×0.5×137.2/1.1 = 124.73 kN

[p851] Shear resistance at ULS (threaded plane, αv = 0.6):

[p852] Per plane: Fv,Rd = 0.6×800.0×245.0/1.25/10³ = 94.08 kN

[p853] Single shear (flange): 94.08 kN

[p854] Double shear (web):    188.16 kN

[p855] Spacing checks (d₀ = 22 mm):

[p856] Min end distance e₁ ≥ 1.2d₀ = 26.4 mm

[p857] Flange plate e₁ = 60 ≥ 26.4 ✓

[p858] Web plate e₁ = 50 ≥ 26.4 ✓

[p859] Min edge distance e₂ ≥ 1.2d₀ = 26.4 mm

[p860] Flange plate e₂ = 30.0 ≥ 26.4 ✓

[p861] Web plate e₂ = 50 ≥ 26.4 ✓

[p862] Min pitch p₁ ≥ 2.2d₀ = 48.4 mm

[p863] Flange plate p₁ = 80 ≥ 48.4 ✓

[p864] Web plate p₁ = 85 ≥ 48.4 ✓

[p865] 4. Web Bolt Group — ULS and SLS

[p866] Bolt group centroid: x_cg = 112.5 mm from joint

[p867] dx = -42.5, 42.5 mm

[p868] dy = -120.0, 0.0, 120.0 mm

[p869] Ip = Σ(dx² + dy²) = 68437.5 mm²

[p870] 4a. ULS — bolt shear check

[p871] --- ULS web bolts (double shear) ---

[p872] M_web = 38.33 kNm = 38326762 N·mm

[p873] V × e = 150×112.5 = 16875 kN·mm = 16.875 kNm

[p874] M_bg = 55.20 kN·m = 55201762 N·mm

[p875] Critical bolt at dx=42.5, dy=-120.0:

[p876] Fx = 10.75 + 96.79 = 107.54 kN

[p877] Fy = 25.00 + 34.28 = 59.28 kN

[p878] F_resultant = 122.80 kN

[p879] vs Fv,Rd = 188.16 kN → utilisation = 65.3% → ADEQUATE

[p880] 4b. SLS — slip check

[p881] --- SLS web bolts (double shear) ---

[p882] M_web = 25.49 kNm = 25487297 N·mm

[p883] V × e = 100×112.5 = 11250 kN·mm = 11.250 kNm

[p884] M_bg = 36.74 kN·m = 36737297 N·mm

[p885] Critical bolt at dx=42.5, dy=-120.0:

[p886] Fx = 7.17 + 64.42 = 71.58 kN

[p887] Fy = 16.67 + 22.81 = 39.48 kN

[p888] F_resultant = 81.75 kN

[p889] vs Fv,Rd = 124.73 kN → utilisation = 65.5% → ADEQUATE

[p890] 5. Flange Plate — Tension and Block Tearing

[p891] Governing flange: tension flange

[p892] F_flange,tension (ULS) = 324.00 kN

[p893] Force per bolt = 54.00 kN

[p894] Flange bolt SLS slip (governing flange force = 272.39 kN):

[p895] F_bolt = 45.40 kN  vs  Fs,Rd,ser = 62.36 kN

[p896] Utilisation = 72.8% → ADEQUATE

[p897] Flange bolt ULS shear (governing = 409.51 kN):

[p898] F_bolt = 68.25 kN  vs  Fv,Rd = 94.08 kN (single shear)

[p899] Utilisation = 72.5% → ADEQUATE

[p900] Flange plate net section tension:

[p901] A_gross = 180.0×12.0 = 2160 mm²

[p902] A_net = (180.0 − 2×22.0)×12.0 = 1632 mm²

[p903] Nu,Rd = 0.9×1632×430.0/1.25 / 10³ = 505.3 kN

[p904] Npl,Rd = 2160×275.0/1.0 / 10³ = 594.0 kN

[p905] Nt,Rd = min(505.3, 594.0) = 505.3 kN

[p906] F_tension = 324.00 kN → utilisation = 64.1%

[p907] Flange plate net tension: ADEQUATE

[p908] Beam flange net section tension:

[p909] A_net = (189.9 − 2×22.0)×12.7 = 1852.9 mm²

[p910] Nu,Rd = 0.9×1852.9×430.0/1.25/10³ = 573.7 kN

[p911] Npl,Rd = 189.9×12.7×275.0/10³ = 663.2 kN

[p912] Nt,Rd = min = 573.7 kN → util = 56.5%

[p913] Block tearing — flange plate (Cl 3.10.2, Eq 3.9a):

[p914] Shear path length per side: e₁ + 2p₁ = 220 mm

[p915] Lv_net = 220 − 2.5×22.0 = 165.0 mm per side

[p916] Anv = 2 × 165.0 × 12.0 = 3960.0 mm²

[p917] Lt_net = 120.0 − 22.0 = 98.0 mm

[p918] Ant = 98.0 × 12.0 = 1176.0 mm²

[p919] Veff,1,Rd = fu·Ant/γM2 + fy·Anv/(√3·γM0)

[p920] = 430.0×1176.0/1.25/10³ + 275.0×3960.0/(1.732×1.0)/10³

[p921] = 404.5 + 628.7 = 1033.3 kN

[p922] F_tension = 324.00 kN → utilisation = 31.4%

[p923] Block tearing: ADEQUATE

[p924] 6. Flange Plate — Compression Buckling

[p925] Compression flange force (ULS) = 409.51 kN

[p926] Nearest cross-joint bolt row spacing = 2 × 60 = 120 mm

[p927] Effective buckling length: Lcr = 0.6 × 120 = 72.0 mm

[p928] i = t/√12 = 12.0/√12 = 3.464 mm

[p929] λ = Lcr/i = 72.0/3.464 = 20.78

[p930] λ₁ = 93.9ε = 93.9 × 0.9244 = 86.80

[p931] λ̄ = 20.78/86.80 = 0.2394

[p932] Buckling curve c: α = 0.49

[p933] Φ = 0.5[1 + 0.49(0.2394 − 0.2) + 0.2394²] = 0.5383

[p934] χ = 1/(Φ + √(Φ² − λ̄²)) = 0.9799

[p935] Nb,Rd = χ·A·fy/γM1 = 0.9799×2160×275.0/1.0/10³ = 582.1 kN

[p936] F_compression = 409.51 kN → utilisation = 70.4%

[p937] Flange plate compression buckling: ADEQUATE

[p938] 7. Web Plates and Beam Web — Shear

[p939] All shear is carried by the web: V_Ed = V_web

[p940] 7a. Web cover plates (each carries V/2 = 75.0 kN)

[p941] Av,gross = 340.0×10.0 = 3400 mm² per plate

[p942] Av,net = (340.0 − 3×22.0)×10.0 = 2740 mm²

[p943] Vpl,Rd = 3400×275.0/(√3×1.0)/10³ = 539.8 kN

[p944] Vnet,Rd = 2740×430.0/(√3×1.25)/10³ = 544.2 kN

[p945] VRd = min(539.8, 544.2) = 539.8 kN

[p946] Utilisation = 75.0/539.8 = 13.9% → ADEQUATE

[p947] 7b. Beam web (carries full V = 150 kN)

[p948] Av,gross = 428.0×8.5 = 3638.0 mm²

[p949] Av,net = (428.0 − 3×22.0)×8.5 = 3077.0 mm²

[p950] Vpl,Rd = 577.6 kN,  Vnet,Rd = 611.1 kN

[p951] VRd = 577.6 kN → util = 26.0% → ADEQUATE

[p952] 8. Web Plates — Combined Actions

[p953] Each web cover plate carries half the web actions:

[p954] V = 75.00 kN, N = 32.25 kN, M = 19.16 kNm

[p955] Net section (through bolt holes):

[p956] A_net = (340.0 − 3×22.0)×10.0 = 2740 mm²

[p957] I_gross = 32.75×10⁶ mm⁴

[p958] I_holes = 6.3626×10⁶ mm⁴

[p959] I_net = 26.39×10⁶ mm⁴

[p960] Stresses at extreme fibre:

[p961] σ_N = 32.25×10³ / 2740 = 11.8 MPa

[p962] σ_M = 19.16×10⁶ × 170 / 26390713 = 123.4 MPa

[p963] σ_total = 11.8 + 123.4 = 135.2 MPa

[p964] τ_avg = 75.00×10³ / 2740 = 27.4 MPa

[p965] Von Mises: σ_vm = √(σ² + 3τ²) = √(135.2² + 3×27.4²) = 143.3 MPa

[p966] fy = 275 MPa → utilisation = 52.1%

[p967] Web plate combined actions: ADEQUATE

[p968] 9. Bearing Checks

[p969] Bearing at ULS — checked for the most loaded bolt in each component.

[p970] d = 20 mm, d₀ = 22 mm, fub = 800 MPa

[p971] 9a. Flange cover plate (t = 12 mm, fu = 430 MPa)

[p972] End bolt: αd = 60.0/66 = 0.909

[p973] αb = min(0.909, 1.860, 1.0) = 0.909

[p974] k₁ = min(2.8×30.0/22.0 − 1.7, 2.5) = 2.118

[p975] Fb,Rd = 2.118×0.909×430.0×20.0×12.0/1.25/10³ = 159.0 kN

[p976] Inner bolt: αd = 80.0/66 − 0.25 = 0.962

[p977] αb = min(0.962, 1.860, 1.0) = 0.962

[p978] k₁ = 2.118

[p979] Fb,Rd = 168.3 kN

[p980] Governing Fb,Rd = 159.0 kN

[p981] F_bolt = 68.25 kN → util = 42.9% → ADEQUATE

[p982] 9b. Beam flange (tf = 12.7 mm, fu = 430 MPa)

[p983] e₂ = (189.9 − 120.0)/2 = 34.95 mm

[p984] Inner bolt (beam extends beyond): αd = p₁/(3d₀) − 1/4 = 0.962

[p985] αb = min(0.962, 1.860, 1.0) = 0.962

[p986] k₁ = min(2.8×34.95/22.0 − 1.7, 2.5) = 2.500

[p987] Fb,Rd = 210.2 kN

[p988] F_bolt = 68.25 kN → util = 32.5% → ADEQUATE

[p989] 9c. Web cover plate (t = 10 mm, fu = 430 MPa)

[p990] End bolt (line 2, e₁=50.0mm): αd = 50.0/66 = 0.758

[p991] αb = 0.758, k₁ = 2.500

[p992] Fb,Rd = 130.3 kN (per plate)

[p993] Inner bolt (line 1): αd = 85.0/66 − 0.25 = 1.038

[p994] αb = 1.000, k₁ = 2.500

[p995] Fb,Rd = 172.0 kN

[p996] Governing Fb,Rd = 130.3 kN per plate

[p997] Max bolt force per shear plane = 122.80/2 = 61.40 kN

[p998] Utilisation = 47.1% → ADEQUATE

[p999] 9d. Beam web (tw = 8.5 mm, fu = 430 MPa)

[p1000] e₁ (to joint face) = 70 mm

[p1001] e₂ (to root fillet) = (226.7 − 12.7 − 10.2) − 120.0 = 83.8 mm

[p1002] End bolt: αd = 70.0/66 = 1.061

[p1003] αb = 1.000, k₁ = 2.500

[p1004] Fb,Rd = 146.2 kN

[p1005] Inner bolt: αd = 85.0/66 − 0.25 = 1.038

[p1006] αb = 1.000

[p1007] Fb,Rd = 146.2 kN

[p1008] Governing Fb,Rd = 146.2 kN

[p1009] Max bolt resultant = 122.80 kN (full double-shear force on web)

[p1010] Utilisation = 84.0% → ADEQUATE

[p1011] 10. Summary

[p1012] Summary Table

[p1013] Check                                            Util.     Verdict

[p1014] Web bolt group — ULS shear                       65.3%    ADEQUATE

[p1015] Web bolt group — SLS slip                        65.5%    ADEQUATE

[p1016] Flange bolt — SLS slip                           72.8%    ADEQUATE

[p1017] Flange bolt — ULS shear                          72.5%    ADEQUATE

[p1018] Flange plate — net tension                       64.1%    ADEQUATE

[p1019] Flange plate — block tearing                     31.4%    ADEQUATE

[p1020] Flange plate — compression buckling              70.4%    ADEQUATE

[p1021] Web plate — gross/net shear                      13.9%    ADEQUATE

[p1022] Beam web — gross/net shear                       26.0%    ADEQUATE

[p1023] Web plate — combined actions                     52.1%    ADEQUATE

[p1024] Bearing — flange cover plate                     42.9%    ADEQUATE

[p1025] Bearing — beam flange                            32.5%    ADEQUATE

[p1026] Bearing — web cover plate                        47.1%    ADEQUATE

[p1027] Bearing — beam web                               84.0%    ADEQUATE

[p1028] Governing check: Bearing — beam web at 84.0%

[p1029] OVERALL SPLICE VERDICT: ADEQUATE

[p1030] References

[p1031] EN 1993-1-1:2005 + UK NA — General rules and rules for buildings

[p1032] EN 1993-1-8:2005 + UK NA — Design of joints

[p1033] EN 10025-2:2019 — Hot rolled structural steels

[p1034] SCI P363 — Steel building design: Design data (section properties)

[p1035] SCI P398 — Joints in Steel Construction: Moment-Resisting Joints