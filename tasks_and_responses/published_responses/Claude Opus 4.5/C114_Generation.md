[p535] C114 — Hybrid Beam Splice (Preloaded Bolts)

[p536] C114 -- Hybrid Beam Splice (Welded Upper, Bolted Web + Lower Flange)

[p537] 

[p538] 1. Reference Data and Material Basis

[p539] 

[p540] UB 533 × 210 × 92 (S355):

[p541]   h = 533.1 mm, b = 209.3 mm, tw = 10.1 mm, tf = 15.6 mm, r = 12.7 mm

[p542]   d (between fillets) = 476.5 mm

[p543]   A = 117.4 cm², Iy = 55230 cm⁴

[p544] 

[p545]   S355: fy = 355 MPa (all t ≤ 16), fu = 510.0 MPa

[p546]   γM0 = 1.0, γM2 = 1.25, γM3 = 1.25 (SS EN, slip at ULS)

[p547] 

[p548] Bolts: M20 class 8.8, d0 = 22 mm, As = 245 mm²

[p549] 

[p550]   Fp,C = 0.7 × fub × As = 0.7 × 800 × 245 / 1000 = 137.2 kN

[p551]   μ = 0.5 (Class A), ks = 1.0, n = 1

[p552] 

[p553] **Design actions: M_Ed = 100.0 kNm, V_Ed = 100.0 kN**

[p554] 

[p555] 

[p556] 2. Distribution of Actions

[p557] 

[p558]   I_total = 55230 cm⁴ = 552.30 × 10⁶ mm⁴

[p559]   I_flanges = 437.34 × 10⁶ mm⁴ (79.2%)

[p560]   I_web = 114.96 × 10⁶ mm⁴ (20.8%)

[p561] 

[p562]   Flange moment: M_flanges = 100.0 × 0.7918 = 79.18 kNm

[p563]   Web moment: M_web = 100.0 × 0.2082 = 20.82 kNm

[p564]   Flange force: F = M_fl × 10³ / (h-tf) = 79.18×10³ / 517.5 = 153.01 kN

[p565]     (Lower flange in tension)

[p566]   Web shear: V_Ed = 100.0 kN (all shear to web)

[p567] 

[p568]   Web bolt group eccentric loading:

[p569]   Bolt group centroid: 90.0 mm from splice line

[p570]     (50mm end distance + 80mm pitch → columns at 50, 130; centroid at 90mm)

[p571]   Total moment on bolt group: M_web + V×e = 20.82 + 100.0×90.0/1000

[p572]     = 20.82 + 9.00 = 29.82 kNm

[p573] 

[p574]   Σr² = Σ(x² + y²) = 144000 mm²

[p575]   r_max = √(160² + 40²) = 164.9 mm

[p576] 

[p577]   Direct shear per bolt: V/10 = 100.0/10 = 10.0 kN

[p578]   Moment force at extreme bolt: F_m = M×r_max/Σr²

[p579]     = 29.82×10³ × 164.9 / 144000

[p580]     = 34.15 kN

[p581] 

[p582]   Critical bolt (bottom corner) resultant:

[p583]     Fx (from moment) = 0.03 kN

[p584]     Fy (moment + direct) = 0.01 + 10.0 = 10.01 kN

[p585]     F_R = √(0.03² + 10.01²) = 10.01 kN

[p586] 

[p587] 

[p588] 3. Preloaded Bolt Slip Resistance

[p589] (SS EN 1993-1-8 Cl 3.9 — Slip at ULS)

[p590] 

[p591]   Fs,Rd = ks × n × μ × Fp,C / γM3

[p592]         = 1.0 × 1 × 0.5 × 137.2 / 1.25

[p593]         = 54.88 kN per bolt

[p594] 

[p595]   Web bolt group slip:

[p596]   Max bolt force = 10.01 kN

[p597]   Utilisation = 10.01 / 54.88 = 18.2%

[p598]   Web bolt slip: ADEQUATE (18.2%)

[p599] 

[p600]   Lower flange bolt group slip:

[p601]   Flange force = 153.01 kN shared by 8 bolts

[p602]   Per bolt = 19.13 kN

[p603]   Utilisation = 19.13 / 54.88 = 34.9%

[p604]   Flange bolt slip: ADEQUATE (34.9%)

[p605] 

[p606] 

[p607] 4. Bolt Bearing in Web Splice Components

[p608] (SS EN 1993-1-8 Table 3.4)

[p609] 

[p610]   Beam web (t = 10.1 mm):

[p611]   e1 = 50.0 mm, p1 = 80.0 mm, e2 = 50.0 mm, p2 = 80.0 mm

[p612]   αb = min(e1/3d0, p1/3d0-0.25, fub/fu, 1.0)

[p613]      = min(0.758, 0.962, 1.569, 1.0)

[p614]      = 0.758

[p615]   k1 = min(2.8×e2/d0-1.7, 1.4×p2/d0-1.7, 2.5)

[p616]      = min(4.664, 3.391, 2.5)

[p617]      = 2.500

[p618]   Fb,Rd = k1 × αb × fu × d × t / γM2

[p619]         = 2.500 × 0.758 × 510.0 × 20 × 10.1 / 1.25

[p620]         = 156.1 kN

[p621] 

[p622]   Web cover plate (t = 12 mm):

[p623]   αb = 0.758, k1 = 2.500

[p624]   Fb,Rd = 185.5 kN

[p625] 

[p626]   Governing: 156.1 kN (Beam web)

[p627]   Max bolt force / Fb,Rd = 10.01 / 156.1 = 6.4%

[p628]   Web bearing: ADEQUATE (6.4%)

[p629] 

[p630] 

[p631] 5. Lower Flange Bearing and Tension

[p632] 

[p633] Lower flange bolt layout: 4 rows × 2 columns per side

[p634]   Gauge = 209.3 - 2×50 = 109.3 mm

[p635]   Pitch = 80.0 mm, e1 = 50.0 mm, e2 = 50.0 mm

[p636] 

[p637]   Beam flange bearing (t = 15.6 mm):

[p638]   αb = 0.758, k1 = 2.500

[p639]   Fb,Rd = 241.1 kN per bolt

[p640]   Flange cover plate bearing (t = 16 mm):

[p641]   αb = 0.758, k1 = 2.500

[p642]   Fb,Rd = 247.3 kN per bolt

[p643] 

[p644]   Governing: 241.1 kN

[p645]   Per bolt = 19.13 kN

[p646]   Utilisation = 7.9%

[p647]   Flange bearing: ADEQUATE (7.9%)

[p648] 

[p649]   Lower flange net tension:

[p650]   Anet = (209.3 - 2×22) × 15.6 = 2578.7 mm²

[p651]   Nu,Rd = 0.9 × Anet × fu / γM2 = 0.9 × 2578.7 × 510.0 / 1.25

[p652]         = 946.9 kN

[p653]   Npl,Rd = b × tf × fy / γM0 = 209.3 × 15.6 × 355.0 / 1.0

[p654]          = 1159.1 kN

[p655] 

[p656]   Governing: min(946.9, 1159.1) = 946.9 kN

[p657]   Utilisation = 153.01 / 946.9 = 16.2%

[p658]   Flange tension: ADEQUATE (16.2%)

[p659] 

[p660] 

[p661] 6. Web Cover Plate Shear and Moment

[p662] 

[p663]   Cover plate gross shear:

[p664]   Av = 440.0 × 12.0 = 5280 mm²

[p665]   Vpl,Rd = Av × fy / (√3 × γM0) = 5280 × 355.0 / √3

[p666]          = 1082.2 kN

[p667] 

[p668]   Cover plate net shear:

[p669]   d_net = 440.0 - 5×22 = 330 mm

[p670]   Av,net = 330 × 12.0 = 3960 mm²

[p671]   Vnet,Rd = Av,net × fu / (√3 × γM2) = 3960 × 510.0 / (√3 × 1.25)

[p672]           = 932.8 kN

[p673] 

[p674]   Governing shear: min(1082.2, 932.8) = 932.8 kN

[p675]   Utilisation = 100.0 / 932.8 = 10.7%

[p676]   Web cover plate shear: ADEQUATE (10.7%)

[p677] 

[p678]   Cover plate bending (gross):

[p679]   Wel = 12.0 × 440.0² / 6 = 387200 mm³

[p680]   Mel,Rd = Wel × fy / γM0 = 387200 × 355.0 / 1.0 / 10⁶ = 137.46 kNm

[p681] 

[p682]   M_web / Mel,Rd = 20.82 / 137.46 = 15.1%

[p683]   Web cover plate bending: ADEQUATE (15.1%)

[p684] 

[p685] 

[p686] 7. Beam Web Shear at Access Hole

[p687] 

[p688]   Clear web: h - 2tf = 533.1 - 2×15.6 = 501.9 mm

[p689]   With access hole (upper root): 501.9 - 15.0 = 486.9 mm

[p690]   Av = 486.9 × 10.1 = 4917.7 mm²

[p691]   Vpl,Rd = 4917.7 × 355.0 / (√3 × 1.0)

[p692]          = 1007.9 kN

[p693] 

[p694]   V_Ed / Vpl,Rd = 100.0 / 1007.9 = 9.9%

[p695]   Beam web shear: ADEQUATE (9.9%)

[p696] 

[p697] 

[p698] 8. Conclusion and Task Boundary

[p699] 

[p700] SUMMARY TABLE

[p701] Check                                                   Value  Status

[p702] • -------------------------------------------------  ----------  ---------------

[p703] Web bolt slip                                           18.2%  ADEQUATE

[p704] Flange bolt slip                                        34.9%  ADEQUATE

[p705] Web bearing                                              6.4%  ADEQUATE

[p706] Flange bearing                                           7.9%  ADEQUATE

[p707] Flange net tension                                      16.2%  ADEQUATE

[p708] Web cover plate shear                                   10.7%  ADEQUATE

[p709] Web cover plate bending                                 15.1%  ADEQUATE

[p710] Beam web shear at access hole                            9.9%  ADEQUATE

[p711] 

[p712]   ALL ASSESSED CHECKS ADEQUATE (governing: Flange bolt slip at 34.9%)

[p713] 

[p714] Task boundary: Upper flange weld and overall connection

[p715] classification are outside this assessment scope.

[p716] 

[p717] REFERENCES

[p718] • SS EN 1993-1-1:2005 + Singapore NA: General rules

[p719] • SS EN 1993-1-8:2005 + Singapore NA: Design of joints

[p720] • SS EN 1993-1-8 Cl 3.9: Slip-resistant connections

[p721] • SS EN 1993-1-8 Table 3.4: Bearing resistance

[p722] • SS EN 1993-1-8 Table 3.6: Slip factors

[p723] • SS EN 1993-1-1 Cl 6.2.3: Tension resistance (net section)

[p724] • SS EN 1993-1-1 Cl 6.2.6: Shear resistance

[p725] 