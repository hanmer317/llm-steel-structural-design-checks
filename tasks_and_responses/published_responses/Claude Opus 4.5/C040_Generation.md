[p491] C040 — Column Base Plate Design — 305×305×118 UKC, S355

[p492] 305x305x118 UKC, S355 on 600x600x50 S275 plate

[p493] 1. Geometry, Materials and Factors

[p494] 1a. Column properties: 305x305x118 UKC

[p495] hc  = 314.5 mm     bc  = 307.4 mm

[p496] twc = 12.0 mm     tfc = 18.7 mm

[p497] rc  = 15.2 mm

[p498] Material: S355 (tfc = 18.7 mm, 16 < t <= 40 mm)

[p499] fy,col = 345 MPa (EN 10025-2)

[p500] fu,col = 470 MPa

[p501] 1b. Base plate

[p502] Dimensions: 600 x 600 x 50 mm

[p503] Material: S275 (tp = 50 mm, 40 < t <= 63 mm)

[p504] fy,plate = 255 MPa (EN 10025-2)

[p505] 1c. Concrete foundation: C30/37

[p506] fck = 30 MPa

[p507] fcd = fck/gamma_c = 30/1.5 = 20.0 MPa

[p508] Design joint bearing strength:

[p509] fjd = fcd = 20.0 MPa (conservative, as specified)

[p510] 1d. Bolts: M24 grade 8.8

[p511] d = 24 mm, d0 = 26 mm

[p512] As = 353 mm2

[p513] fub = 800 MPa

[p514] 1e. Weld: 12 mm leg fillet to tension flange

[p515] Leg length = 12 mm

[p516] Throat a = 12/sqrt(2) = 8.49 mm

[p517] 1f. Partial factors (UK NA to BS EN 1993-1-8)

[p518] gamma_M0 = 1.0

[p519] gamma_M2 = 1.25

[p520] 1g. Design forces

[p521] Situation 1: MEd = 350 kNm, NEd = -2000 kN (comp), VEd = 75 kN

[p522] Situation 2: MEd = 350 kNm, NEd = -350 kN (comp), VEd = 75 kN

[p523] 2. Joint Force Distribution

[p524] 2a. Lever arm geometry

[p525] Column centred on base plate.

[p526] Compression flange centroid: 314.5/2 - 18.7/2 = 147.9 mm from plate centre

[p527] Tension bolt line: 450/2 = 225 mm from plate centre

[p528] Lever arm (opposite sides of centre):

[p529] z = 147.9 + 225 = 372.9 mm

[p530] 2b. Force distribution

[p531] Lever arm: z = 372.9 mm = 0.3729 m

[p532] Eccentricity:

[p533] Sit 1: e = MEd/|NEd| = 350/2000 = 175.0 mm

[p534] Sit 2: e = MEd/|NEd| = 350/350 = 1000.0 mm

[p535] Taking moments about compression flange centroid:

[p536] T x z = MEd - |NEd| x d_comp

[p537] Situation 1: MEd = 350 kNm, NEd = -2000 kN

[p538] T x z = 350 - 2000 x 0.1479

[p539] = 350 - 295.8 = 54.2 kNm

[p540] T1 = 54.2 / 0.3729 = 145.3 kN

[p541] C1 = T1 + |NEd| = 145.3 + 2000 = 2145.3 kN

[p542] Situation 2: MEd = 350 kNm, NEd = -350 kN

[p543] T x z = 350 - 350 x 0.1479

[p544] = 350 - 51.8 = 298.2 kNm

[p545] T2 = 298.2 / 0.3729 = 799.8 kN

[p546] C2 = T2 + |NEd| = 799.8 + 350 = 1149.8 kN

[p547] 3. Compression Components

[p548] 3a. Effective bearing width (EN 1993-1-8, Eq 6.5)

[p549] fjd = fcd = 20.0 MPa (conservative, as specified)

[p550] c = tp x sqrt(fy,plate / (3 x fjd x gamma_M0))

[p551] = 50 x sqrt(255 / (3 x 20.0 x 1.0))

[p552] = 50 x sqrt(255 / 60.0)

[p553] = 50 x sqrt(4.2500)

[p554] = 50 x 2.0616

[p555] = 103.08 mm

[p556] 3b. Compression T-stub (flange bearing)

[p557] Effective width under compression flange:

[p558] beff = min(bc + 2c, bp) = min(307.4 + 2 x 103.08, 600)

[p559] = min(513.56, 600) = 513.56 mm

[p560] Effective length under compression flange:

[p561] leff = min(tfc + 2c, dp) = min(18.7 + 2 x 103.08, 600)

[p562] = min(224.86, 600) = 224.86 mm

[p563] Effective area: Aeff = 513.56 x 224.86 = 115476 mm2

[p564] Compression T-stub resistance:

[p565] Fc,Rd = fjd x Aeff = 20.0 x 115476

[p566] = 2309512 N = 2309.5 kN

[p567] 3c. Column flange and web in compression

[p568] The column has a sawn end bearing directly on the base plate.

[p569] For a sawn end, the compression is transferred by direct bearing

[p570] and the column section capacity is not the limiting factor for

[p571] the compression T-stub (BS EN 1993-1-8, 6.2.6.7).

[p572] The compression flange can transfer the full bearing capacity.

[p573] 3d. Compression verification

[p574] Situation 1: C1 = 2145.3 kN vs Fc,Rd = 2309.5 kN

[p575] Ratio = 92.9% -> ADEQUATE

[p576] Situation 2: C2 = 1149.8 kN vs Fc,Rd = 2309.5 kN

[p577] Ratio = 49.8% -> ADEQUATE

[p578] 4. Tension Components

[p579] 4a. T-stub geometry

[p580] m = 60 mm (given parameter)

[p581] e = 75 mm (bolt line to plate edge)

[p582] n = min(e, 1.25m) = min(75, 75) = 75 mm

[p583] Bolt pitch p = 150 mm

[p584] Number of tension bolts = 4 (one bolt row)

[p585] 4b. Effective lengths (EN 1993-1-8, Table 6.6)

[p586] Individual bolt patterns:

[p587] Circular: leff,cp = 2.pi.m = 2 x pi x 60 = 377.0 mm

[p588] Non-circular: leff,nc = 4m + 1.25e = 4x60 + 1.25x75 = 333.75 mm

[p589] Group pattern:

[p590] Sum(leff,nc) = 4 x 333.75 = 1335 mm

[p591] Group(leff,nc) = 2e + (nb-1)p = 2x75 + 3x150 = 600 mm

[p592] Governing: leff = min(circular, non-circular) = min(1508.0, 600)

[p593] = 600.0 mm

[p594] 4c. T-stub failure modes (EN 1993-1-8, Table 6.2)

[p595] Plate plastic moment resistance:

[p596] Mpl,1,Rd = 0.25 x leff x tp^2 x fy / gamma_M0

[p597] = 0.25 x 600.0 x 50^2 x 255 / 1.0

[p598] = 0.25 x 600.0 x 2500 x 255 / 1.0

[p599] = 95625000 Nmm

[p600] Bolt tension resistance (per bolt):

[p601] Ft,Rd = 0.9 x fub x As / gamma_M2

[p602] = 0.9 x 800 x 353 / 1.25

[p603] = 254160 / 1.25

[p604] = 203328 N = 203.3 kN

[p605] Total bolt tension: 4 x 203.3 = 813.3 kN

[p606] Mode 1: Complete flange yielding

[p607] FT,1,Rd = 4 x Mpl,1,Rd / m

[p608] = 4 x 95625000 / 60

[p609] = 382500000 / 60

[p610] = 6375000 N = 6375.0 kN

[p611] Mode 2: Bolt failure with flange yielding

[p612] FT,2,Rd = (2.Mpl,2,Rd + n.Sum(Ft,Rd)) / (m + n)

[p613] = (2 x 95625.0 + 75 x 813.3) / (60 + 75)

[p614] = (191250.0 + 60998.4) / 135

[p615] = 252248.4 / 135

[p616] = 1868.5 kN

[p617] Mode 3: Bolt failure

[p618] FT,3,Rd = Sum(Ft,Rd) = 813.3 kN

[p619] Governing mode: Mode 3

[p620] FT,Rd = 813.3 kN

[p621] 4d. Tension verification

[p622] Situation 1: T1 = 145.3 kN vs FT,Rd = 813.3 kN

[p623] Ratio = 17.9% -> ADEQUATE

[p624] Situation 2: T2 = 799.8 kN vs FT,Rd = 813.3 kN

[p625] Ratio = 98.3% -> ADEQUATE

[p626] 5. Weld Verification

[p627] 5a. Tension flange weld (12mm leg fillet)

[p628] Weld throat: a = 12/sqrt(2) = 8.49 mm

[p629] For S355 column steel (EN 1993-1-8, Table 4.1):

[p630] beta_w = 0.9

[p631] Weld design shear strength:

[p632] fvw,d = fu / (sqrt(3) x beta_w x gamma_M2)

[p633] = 470 / (sqrt(3) x 0.9 x 1.25)

[p634] = 470 / 1.9486

[p635] = 241.20 MPa

[p636] Weld resistance per unit length:

[p637] Fw,Rd = a x fvw,d = 8.49 x 241.20 = 2046.68 N/mm

[p638] Total weld length around tension flange:

[p639] Lw = 2 x bc = 2 x 307.4 = 614.8 mm

[p640] Total weld capacity:

[p641] Fw,Rd,total = 2046.68 x 614.8 = 1258302 N = 1258.3 kN

[p642] Governing tension force: T = 799.8 kN (Situation 2)

[p643] Utilisation = 799.8 / 1258.3 = 63.6%

[p644] -> ADEQUATE

[p645] 5b. Compression flange weld

[p646] The column has a sawn end, therefore compression is transferred

[p647] by direct bearing between the column flange and the base plate.

[p648] BS EN 1993-1-8, 6.2.6.7: With a sawn end, the compression flange

[p649] weld does not need to be designed for the compression force.

[p650] A nominal weld is sufficient on the compression side.

[p651] 5c. Web weld for horizontal shear

[p652] VEd = 75 kN (both situations)

[p653] Web weld length (each side):

[p654] Lw,web = hc - 2.tfc - 2.r = 314.5 - 2x18.7 - 2x15.2

[p655] = 314.5 - 37.4 - 30.4 = 246.7 mm

[p656] Total: 2 x 246.7 = 493.4 mm

[p657] Using minimum 6 mm leg web fillet weld:

[p658] a_web = 6/sqrt(2) = 4.24 mm

[p659] Fw,web = a_web x fvw,d = 4.24 x 241.20 = 1023.34 N/mm

[p660] Total = 1023.34 x 493.4 = 504917 N = 504.9 kN

[p661] VEd / Fw,web = 75 / 504.9 = 14.9%

[p662] -> ADEQUATE

[p663] 6. Summary and Conclusions

[p664] Summary Table

[p665] Check                                    Sit 1       Sit 2       Status

[p666] Compression (bearing)  C/Fc,Rd        92.9%     49.8%     ADEQUATE

[p667] Tension T-stub  T/FT,Rd (Mode 3)     17.9%     98.3%     ADEQUATE

[p668] Tension flange weld                    --         63.6%     ADEQUATE

[p669] Web weld (shear)                       14.9%     14.9%     ADEQUATE

[p670] Governing check: Tension T-stub (Sit 2) (98.3%)

[p671] The column base plate arrangement with 305x305x118 UKC on a

[p672] 600x600x50 mm base plate is ADEQUATE for

[p673] both design situations.

[p674] Situation 1 (MEd=350 kNm, NEd=-2000 kN):

[p675] High compression, low tension: T1=145.3 kN, C1=2145.3 kN

[p676] Situation 2 (MEd=350 kNm, NEd=-350 kN):

[p677] Lower compression, higher tension: T2=799.8 kN, C2=1149.8 kN

[p678] The 12 mm leg fillet weld to the tension flange is adequate.

[p679] The compression flange weld is nominal (sawn column end).

[p680] OVERALL VERDICT: ADEQUATE (governing utilisation 98.3%)

[p681] References

[p682] BS EN 1993-1-8:2005, Section 6.2.6 -- Column bases

[p683] BS EN 1993-1-8:2005, Table 6.2 -- T-stub failure modes

[p684] BS EN 1993-1-8:2005, Eq 6.5 -- Effective bearing width

[p685] BS EN 1993-1-8:2005, Table 4.1 -- Correlation factor beta_w

[p686] UK NA to BS EN 1993-1-8 -- Partial factors

[p687] EN 10025-2 -- Material properties

[p688] EN 1992-1-1 -- Concrete design strength

[p689] 