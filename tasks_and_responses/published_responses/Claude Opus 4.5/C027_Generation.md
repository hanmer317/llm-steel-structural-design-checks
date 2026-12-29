[p515] C027 — Non-Bearing Column Splice — 254×254×73 UKC to 305×305×118 UKC

[p516] 1. Detailing -- Packing and Bolt Diameter

[p517] M24 bolts: d = 24 mm, d/3 = 8.0 mm

[p518] Flange packing: tp = 30 mm

[p519] tp = 30 > d/3 = 8.0 -> Packing reduction applies

[p520] Bp = 9d/(8d + 3tp) = 9x24/(8x24 + 3x30) = 216/282 = 0.766

[p521] Web packing: tp = 2 mm

[p522] tp = 2 <= d/3 = 8.0 -> No packing reduction

[p523] Flange bolt packing factor Bp = 0.766; Web Bp = 1.000

[p524] 2. Flange Cover Plates and Bolts

[p525] 2a. Flange forces

[p526] Lever arm = h_u - tf_u = 254.1 - 14.2 = 239.9 mm

[p527] Axial per flange: Nf = NEd/2 = 942/2 = 471.0 kN

[p528] Moment force: FM = My,Ed/lever = 15 x 1e6 / 239.9 / 1000 = 62.5 kN

[p529] Compression flange: Ff = 471.0 + 62.5 = 533.5 kN (compression)

[p530] Less loaded flange: Ff = 471.0 - 62.5 = 408.5 kN (compression)

[p531] Both flanges in compression -- no net tension check required for ULS.

[p532] 2b. Flange cover plate compression

[p533] Plate: 250 x 12 mm, S275 (fy = 275 MPa)

[p534] Area per plate = 250 x 12 = 3000 mm2

[p535] Two plates per flange:

[p536] NRd = 2 x Ap x fy / gM0 = 2 x 3000 x 275 / 1.0 / 1000 = 1650.0 kN

[p537] Ff = 533.5 kN <= 1650.0 kN (32.3%) -> OK

[p538] 2c. Flange cover plate buckling

[p539] Unrestrained length Lb = 50 + 10 + 50 = 110 mm

[p540] i = tp/sqrt(12) = 12/sqrt(12) = 3.46 mm

[p541] lambda = Lb/i = 110/3.46 = 31.75

[p542] lambda_1 = pi x sqrt(E/fy) = pi x sqrt(210000/275) = 86.8

[p543] lambda_bar = 31.75 / 86.8 = 0.3658

[p544] Buckling curve c: alpha = 0.49

[p545] Phi = 0.5[1 + 0.49 x (0.3658 - 0.2) + 0.3658^2] = 0.6075

[p546] chi = 1/(Phi + sqrt(Phi^2 - lambda_bar^2)) = 0.9153

[p547] NRd,buck = chi x 2 x Ap x fy / gM1 = 0.9153 x 2 x 3000 x 275 / 1.0 / 1000 = 1510.2 kN

[p548] Ff = 533.5 kN <= 1510.2 kN (35.3%) -> OK

[p549] 2d. Flange bolt shear and bearing

[p550] Bolt shear (single shear per bolt, per side of splice):

[p551] Fv,Rd = av x fub x As / gM2 = 0.6 x 800 x 353 / 1.25 = 135.6 kN (raw)

[p552] With packing: Fv,Rd = 135.6 x 0.766 = 103.8 kN

[p553] Long joint check:

[p554] Lj = (nr-1) x p = 3 x 80 = 240 mm

[p555] 15d = 15 x 24 = 360 mm

[p556] Lj = 240 <= 15d = 360 -> No long joint reduction

[p557] Fv,Rd (final) = 103.8 x 1.000 = 103.8 kN per bolt

[p558] 8 bolts per side: Sum Fv,Rd = 8 x 103.8 = 830.6 kN

[p559] Bearing on cover plate (tp=12mm, S275, fu=410):

[p560] End bolt: ad = e1/(3d0) = 50/(3x26) = 0.641

[p561] ab = min(0.641, 1.951, 1.0) = 0.641

[p562] Inner: ad = p/(3d0)-1/4 = 80/(3x26)-0.25 = 0.776

[p563] ab = min(0.776, 1.951, 1.0) = 0.776

[p564] k1 = min(2.8 x e2/d0 - 1.7, 2.5) = min(3.68, 2.5) = 2.50

[p565] Fb,Rd (end) = 2.50 x 0.641 x 410 x 24 x 12 / 1.25 = 151.4 kN

[p566] Fb,Rd (inner) = 2.50 x 0.776 x 410 x 24 x 12 / 1.25 = 183.2 kN

[p567] Per bolt capacity: min(Fv,Rd, Fb,Rd,plate, Fb,Rd,flange)

[p568] End bolt: min(103.8, 151.4, 205.4) = 103.8 kN

[p569] Inner bolt: min(103.8, 183.2, 248.5) = 103.8 kN

[p570] Total: 4 end + 4 inner = 4x103.8 + 4x103.8 = 830.6 kN

[p571] Ff = 533.5 kN <= 830.6 kN (64.2%) -> OK

[p572] Flange bolts: 830.6 kN capacity -- 64.2%

[p573] 3. Web Cover Plates and Bolts

[p574] 3a. Web cover plate compression

[p575] Web cover plate: 150 x 8 mm, S275

[p576] Web cover plates primarily carry shear VEd = 8 kN.

[p577] Web plate compression from any axial share is negligible

[p578] compared to plate capacity: 2 x 1200 x 275 x 1 / 1000 = 660.0 kN

[p579] 3b. Web bolt group (double shear)

[p580] Fv,Rd per plane = 0.6 x 800 x 353 / 1.25 = 135.6 kN

[p581] Packing factor = 1.000 -> Fv,Rd = 135.6 kN per plane

[p582] Double shear: 2 x 135.6 = 271.1 kN per bolt

[p583] 4 bolts: VRd = 4 x 271.1 = 1084.4 kN

[p584] Bearing on web cover plate (tp=8mm, fu=410):

[p585] k1 = min(2.8x35/26 - 1.7, 2.5) = min(2.07, 2.5) = 2.07

[p586] End bolt: ab = min(0.513, 1.951, 1.0) = 0.513

[p587] Fb,Rd (end, per plate) = 2.07 x 0.513 x 410 x 24 x 8 / 1.25 = 66.8 kN

[p588] Inner: ab = 0.776

[p589] Fb,Rd (inner, per plate) = 101.1 kN

[p590] Per bolt: min(Fv,Rd[double], 2xFb,plate, Fb,web)

[p591] End: min(271.1, 2x66.8=133.7, 82.4) = 82.4 kN

[p592] Inner: min(271.1, 202.2, 124.6) = 124.6 kN

[p593] Web bolt group: 2 end + 2 inner = 2x82.4 + 2x124.6 = 413.8 kN

[p594] VEd = 8 kN <= 413.8 kN (1.9%) -> OK

[p595] Web bolts: 413.8 kN capacity -- 1.9%

[p596] 4. Major Axis Minimum Resistances

[p597] Upper column: Mpl,y,Rd = Wpl,y x fy / gM0 = 992200.0 x 355 / 1e6 = 352.2 kNm

[p598] Lower column: Mpl,y,Rd = Wpl,y x fy / gM0 = 1958000.0 x 345 / 1e6 = 675.5 kNm

[p599] Minimum = 352.2 kNm (upper column governs)

[p600] Required My,Rd >= 25% x 352.2 = 88.1 kNm

[p601] Splice major-axis moment capacity:

[p602] My,Rd = flange bolt capacity x lever arm

[p603] = 830.6 x 239.9 / 1000 = 199.3 kNm

[p604] My,Rd = 199.3 kNm >= max(15.0, 88.1) = 88.1 kNm (44.2%) -> OK

[p605] Major axis shear minimum:

[p606] Npl,Rd (upper) = A x fy / gM0 = 9310 x 355 / 1000 = 3305.1 kN

[p607] Vz,min = 2.5% x 3305.1 = 82.6 kN

[p608] VEd = 8 kN

[p609] Required: max(8, 82.6) = 82.6 kN

[p610] Web bolt group VRd = 413.8 kN >= 82.6 kN (20.0%) -> OK

[p611] Major axis: My,Rd = 199.3 kNm, Vz,Rd = 413.8 kN -- OK

[p612] 5. Minor Axis Minimum Resistances

[p613] Upper column: Mpl,z,Rd = Wpl,z x fy / gM0 = 465100.0 x 355 / 1e6 = 165.1 kNm

[p614] Lower column: Mpl,z,Rd = Wpl,z x fy / gM0 = 892000.0 x 345 / 1e6 = 307.7 kNm

[p615] Minimum = 165.1 kNm (upper governs)

[p616] Required Mz,Rd >= 25% x 165.1 = 41.3 kNm

[p617] Minor axis moment capacity of splice:

[p618] Flange bolt couples (2 columns per flange, spacing p2 = 150 mm):

[p619] Per flange: M_z = nr x Fv,Rd x p2 = 4 x 103.8 x 150 / 1000 = 62.3 kNm

[p620] Total (2 flanges): M_z,Rd = 2 x 62.3 = 124.6 kNm

[p621] M_z,Rd = 124.6 kNm >= 41.3 kNm (33.1%) -> OK

[p622] Minor axis shear minimum:

[p623] Vy,min = 2.5% x Npl,Rd = 2.5% x 3305.1 = 82.6 kN

[p624] Flange bolt shear in y: 2 x 8 x 103.8 = 1661.2 kN

[p625] VRd,y = 1661.2 kN >= 82.6 kN (5.0%) -> OK

[p626] Minor axis: Mz,Rd = 124.6 kNm, Vy,Rd = 1661.2 kN -- OK

[p627] 6. Tying Resistance

[p628] Tying force = NEd,u = 400 kN

[p629] Per flange: F_tie = 400 / 2 = 200 kN

[p630] 6a. Flange cover plate net section

[p631] Anet = (bp - 2d0) x tp = (250 - 2x26) x 12 = 2376 mm2 per plate

[p632] NRd,net = 2 x 0.9 x Anet x fu / gM2 = 2 x 0.9 x 2376 x 410 / 1.25 / 1000 = 1402.8 kN

[p633] F_tie = 200 kN <= 1402.8 kN (14.3%) -> OK

[p634] 6b. Flange bolt group tying

[p635] Ft,Rd per bolt = 0.9 x fub x As / gM2 = 0.9 x 800 x 353 / 1.25 = 203.3 kN

[p636] 8 bolts: NRd = 8 x 203.3 = 1626.6 kN

[p637] F_tie = 200 kN <= 1626.6 kN (12.3%) -> OK

[p638] 6c. Flange cover plate gross section

[p639] NRd,gross = 2 x bp x tp x fy / gM0 = 2 x 250 x 12 x 275 / 1000 = 1650.0 kN

[p640] F_tie = 200 kN <= 1650.0 kN (12.1%) -> OK

[p641] Governing tying = min(1402.8, 1626.6, 1650.0) = 1402.8 kN

[p642] F_tie = 200 kN (14.3%)

[p643] Tying: 1402.8 kN per flange, 14.3% utilisation

[p644] 7. Summary and Conclusion

[p645] Non-bearing column splice: 254x254x73 UKC (S355) to 305x305x118 UKC (S355)

[p646] Design: NEd=942 kN, My,Ed=15 kNm, VEd=8 kN

[p647] Summary Table

[p648] Check                                       Capacity      Util    Status

[p649] Flange plate compression                   1650.0 kN     32.3%        OK

[p650] Flange plate buckling                      1510.2 kN     35.3%        OK

[p651] Flange bolt group                           830.6 kN     64.2%        OK

[p652] Web bolt group (shear)                      413.8 kN      1.9%        OK

[p653] Major axis moment                          199.3 kNm     44.2%        OK

[p654] Major axis shear                            413.8 kN     20.0%        OK

[p655] Minor axis moment                          124.6 kNm     33.1%        OK

[p656] Minor axis shear                           1661.2 kN      5.0%        OK

[p657] Tying (per flange)                         1402.8 kN     14.3%        OK

[p658] Governing: Flange bolt group at 64.2%

[p659] Splice is ADEQUATE.

[p660] References

[p661] BS EN 1993-1-1:2005, 6.2.3 -- Tension resistance

[p662] BS EN 1993-1-1:2005, 6.2.4 -- Compression resistance

[p663] BS EN 1993-1-1:2005, 6.3.1 -- Flexural buckling

[p664] BS EN 1993-1-8:2005, Table 3.3 -- Bolt detailing

[p665] BS EN 1993-1-8:2005, Table 3.4 -- Bolt shear and bearing

[p666] BS EN 1993-1-8:2005, 3.6.1(12) -- Packing reduction

[p667] BS EN 1993-1-8:2005, 3.8 -- Long joints

[p668] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p669] SCI P358 -- Joints in Steel Construction: Simple Joints

[p670] SCI P363 -- Steel section properties