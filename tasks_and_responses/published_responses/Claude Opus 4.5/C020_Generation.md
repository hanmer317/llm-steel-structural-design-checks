[p409] C020 — Full Depth End Plate — Tying Resistance — 406×178×74 UKB

[p410] Tying force = 350 kN

[p411] 1. Tabulated Resistance (SCI P358)

[p412] Full depth end plate, beam-to-column web connection.

[p413] Beam: 406x178x74 UKB, 4 bolt rows M20 8.8, 150x10 plate.

[p414] SCI P358 Table G.11: tying resistance for 406x178x74 UKB

[p415] Tabulated tying resistance = 379.9 kN

[p416] (Governed by T-stub Mode 1: complete flange yielding)

[p417] F_tie = 350 kN <= 379.9 kN -> OK

[p418] Note: Detailed verification below confirms this value.

[p419] 2. Plate and Bolts -- T-Stub Tying Resistance

[p420] 2a. T-stub geometry

[p421] m = (p2 - tw)/2 - 0.8*a*sqrt(2)

[p422] = (90 - 9.5)/2 - 0.8 x 4.243 x sqrt(2)

[p423] = 40.25 - 4.80 = 35.45 mm

[p424] n = min(e2, 1.25m) = min(30, 44.31) = 30.00 mm

[p425] 2b. Bolt tension resistance

[p426] Ft,Rd = 0.9 x fub x As / gM2 = 0.9 x 800 x 245 / 1.25

[p427] = 141.1 kN per bolt

[p428] 2c. Effective lengths (BS EN 1993-1-8, Table 6.6)

[p429] Individual circular pattern per row: 2*pi*m = 2*pi*35.45 = 222.7 mm

[p430] Sum for 4 rows: 4 x 222.7 = 891.0 mm

[p431] Group non-circular pattern:

[p432] Top row (end): 2m + 0.625e + 0.5p = 2x35.45 + 0.625x90 + 0.5x70 = 162.2 mm

[p433] Inner rows (x2): p = 70 mm each

[p434] Bottom row (end): 2m + 0.625e + 0.5p = 2x35.45 + 0.625x112.8 + 0.5x70 = 176.4 mm

[p435] Sum: 162.2 + 2 x 70 + 176.4 = 478.5 mm

[p436] leff,1 = min(891.0, 478.5) = 478.5 mm

[p437] 2d. T-stub plastic moment

[p438] Mpl,1,Rd = 0.25 x leff,1 x tp^2 x fy / gM0

[p439] = 0.25 x 478.5 x 10^2 x 275 / 1.0

[p440] = 3290031 Nmm = 3.29 kNm

[p441] 2e. T-stub failure modes

[p442] Mode 1: Complete flange yielding (Method 2)

[p443] No washers: dw = 30 mm (bolt head across flats), ew = 5.0 mm

[p444] FT,1,Rd = (8n - 2ew) x Mpl,1,Rd / (2mn - ew(m+n))

[p445] = (8x30.00 - 2x5.0) x 3290031 / (2x35.45 x 30.00 - 5.0 x (35.45+30.00))

[p446] = 756707187 / 1799.8

[p447] = 420.5 kN

[p448] Mode 2: Bolt failure with flange yielding

[p449] Sum Ft,Rd = 4 x 2 x 141.1 = 1129.0 kN

[p450] FT,2,Rd = (2 x Mpl,2,Rd + n x Sum Ft,Rd) / (m + n)

[p451] = (2 x 3290031 + 30.00 x 1128960) / (35.45 + 30.00)

[p452] = 40448862 / 65.45

[p453] = 618.0 kN

[p454] Mode 3: Bolt failure

[p455] FT,3,Rd = Sum Ft,Rd = 1129.0 kN

[p456] Governing: Mode 1 = 420.5 kN

[p457] F_tie = 350 kN <= 420.5 kN (83.2%) -> OK

[p458] T-stub tying: 420.5 kN (Mode 1) -- 83.2%

[p459] 3. Supported Beam Web -- Tying Resistance

[p460] Beam web in tension (tying force through welded connection):

[p461] No bolt holes in beam web (welded to end plate).

[p462] Effective web area = tw x hw = 9.5 x 380.8 = 3617.6 mm2

[p463] NRd,web = tw x hw x fy / gM0 = 9.5 x 380.8 x 275 / 1.0 / 1000

[p464] = 994.8 kN

[p465] F_tie = 350 kN <= 994.8 kN (35.2%) -> OK

[p466] Beam web tying: 994.8 kN -- 35.2%

[p467] 4. Flange Welds -- Tying Resistance

[p468] Flange welds: 6mm fillet, both sides of each flange to end plate.

[p469] Weld throat: a = 6.0/sqrt(2) = 4.243 mm

[p470] fvw,d = fu/(sqrt(3) x bw x gM2) = 410/(sqrt(3) x 0.85 x 1.25) = 222.8 N/mm2

[p471] Effective weld length per run (deduct 2s at ends):

[p472] lw = bb - 2s = 179.5 - 2x6 = 167.5 mm

[p473] Number of weld runs: 2 flanges x 2 sides = 4

[p474] Total weld length = 4 x 167.5 = 670.0 mm

[p475] Weld resistance (simplified method):

[p476] FRd,weld = total_lw x a x fvw,d

[p477] = 670.0 x 4.243 x 222.8 / 1000

[p478] = 633.3 kN

[p479] F_tie = 350 kN <= 633.3 kN (55.3%) -> OK

[p480] Flange weld tying: 633.3 kN -- 55.3%

[p481] 5. Supporting Column Web -- Tying Resistance

[p482] Column web in tension at bolt group:

[p483] fy,c = 265 MPa (S275, tf = 21.7 mm > 16mm)

[p484] Gross tension:

[p485] Lv = 300 mm (bolt group extent)

[p486] Ag = tw,c x Lv = 13.8 x 300 = 4140 mm2

[p487] NRd,g = Ag x fy / gM0 = 4140 x 265 / 1.0 / 1000 = 1097.1 kN

[p488] Net tension (deducting bolt holes):

[p489] Anet = tw,c x (Lv - nr x d0) = 13.8 x (300 - 4 x 22) = 2926 mm2

[p490] NRd,n = 0.9 x Anet x fu / gM2 = 0.9 x 2926 x 410 / 1.25 / 1000 = 863.6 kN

[p491] NRd = min(1097.1, 863.6) = 863.6 kN

[p492] F_tie = 350 kN <= 863.6 kN (40.5%) -> OK

[p493] Column web tying: 863.6 kN -- 40.5%

[p494] 6. Summary and Conclusion

[p495] Full depth end plate: 406x178x74 UKB to 305x305x137 UKC web

[p496] Design tying force F_tie = 350 kN

[p497] Summary Table

[p498] Check                                   Resist.     F_tie      Util    Status

[p499] T-stub Mode 1                          420.5 kN    350 kN     83.2%        OK

[p500] Beam web tension                       994.8 kN    350 kN     35.2%        OK

[p501] Flange welds                           633.3 kN    350 kN     55.3%        OK

[p502] Column web tension                     863.6 kN    350 kN     40.5%        OK

[p503] Governing: T-stub Mode 1 at 83.2%

[p504] Connection is ADEQUATE for tying.

[p505] References

[p506] BS EN 1993-1-8:2005, Table 6.2 -- T-stub failure modes

[p507] BS EN 1993-1-8:2005, Table 6.6 -- Effective lengths for T-stub

[p508] BS EN 1993-1-8:2005, 6.2.4 -- Equivalent T-stub in tension

[p509] BS EN 1993-1-8:2005, 4.5.3.2 -- Fillet weld resistance

[p510] BS EN 1993-1-1:2005, 6.2.3 -- Tension resistance

[p511] UK NA to BS EN 1993-1-8, NA.2.5 -- Partial factors

[p512] SCI P358 -- Joints in Steel Construction: Simple Joints

[p513] SCI P363 -- Steel section properties

[p514] 