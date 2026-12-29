[p229] C102 — Compression Base Plate — 305×305×137 UKC, S355

[p230] 1. Actions, Materials and Factors

[p231] 1a. Design actions

[p232] NEd = 2635 kN (compression)

[p233] VEd = 100 kN (horizontal shear)

[p234] 1b. Column section — 305×305×137 UKC, S355

[p235] Section properties (from section tables):

[p236] h  = 320.5 mm

[p237] b  = 309.2 mm

[p238] tw = 13.8 mm

[p239] tf = 21.7 mm

[p240] r  = 15.2 mm

[p241] d  = h − 2(tf + r) = 320.5 − 2×(21.7+15.2) = 246.7 mm

[p242] S355 steel, tf = 21.7 mm > 16 mm:

[p243] fy,col = 345 MPa  (BS EN 10025-2, Table 7)

[p244] fu,col = 510 MPa

[p245] 1c. Base plate — 600×600×35, S275

[p246] Plate dimensions: 600 × 600 × 35 mm

[p247] fy,plate = 275 MPa  (S275, t ≤ 40 mm)

[p248] fu,plate = 430 MPa

[p249] 1d. Concrete — C25/30

[p250] fck = 25 MPa

[p251] αcc = 0.85  (UK NA to BS EN 1992-1-1)

[p252] γc  = 1.50

[p253] fcd = αcc × fck / γc = 0.85×25/1.50 = 14.17 MPa

[p254] 1e. Weld details

[p255] Fillet weld leg length = 8 mm

[p256] Throat thickness a = 8/√2 = 5.7 mm

[p257] Web weld runs: 100 mm long each side of web

[p258] 1f. Partial safety factors

[p259] γM0 = 1.00  (UK NA to BS EN 1993-1-1)

[p260] γM2 = 1.25

[p261] 2. Concrete Bearing and Effective Area

[p262] 2a. Joint bearing strength fjd

[p263] BS EN 1993-1-8, Clause 6.2.5(7)

[p264] Given: Ac1 = 2.25 × Ac0  (foundation dispersion model)

[p265] √(Ac1/Ac0) = √2.25 = 1.50

[p266] Check: √(Ac1/Ac0) = 1.50 ≤ 3.0 ✓  (BS EN 1992-1-1, Eq 6.63)

[p267] βj = 2/3 = 0.6667

[p268] (BS EN 1993-1-8, 6.2.5(7): grout strength ≥ 0.2fck and

[p269] grout thickness ≤ 0.2 × smallest plate width — both satisfied)

[p270] fjd = βj × fcd × √(Ac1/Ac0)

[p271] = 0.6667 × 14.17 × 1.50

[p272] = 14.17 MPa

[p273] 2b. Bearing projection c

[p274] BS EN 1993-1-8, Eq 6.5:

[p275] c = tp × √(fy / (3 × fjd × γM0))

[p276] = 35 × √(275 / (3 × 14.17 × 1.0))

[p277] = 35 × √(6.471)

[p278] = 35 × 2.544

[p279] = 89.0 mm

[p280] 2c. Effective bearing area

[p281] The effective bearing area is formed by extending a strip of width c

[p282] outward from each part of the column cross-section.

[p283] Plate overhang beyond column in b-direction: (600−309.2)/2 = 145.4 mm

[p284] Plate overhang beyond column in h-direction: (600−320.5)/2 = 139.8 mm

[p285] Both > c = 89.0 mm ✓ (plate is large enough for full cantilever strips)

[p286] Flange effective strips:

[p287] Outer cantilever = min(c, overhang_h) = min(89.0, 139.8) = 89.0 mm

[p288] Inner cantilever = min(c, (h−2tf)/2) = min(89.0, 138.6) = 89.0 mm

[p289] Total strip width = tf + c_outer + c_inner = 21.7 + 89.0 + 89.0 = 199.8 mm

[p290] Strip length = min(b + 2c, bp) = min(487.3, 600) = 487.3 mm

[p291] Area of two flange strips = 2 × 487.3 × 199.8 = 194672 mm²

[p292] Gap between flange effective areas = (h−2tf) − 2×c_inner

[p293] = 277.1 − 2×89.0 = 99.0 mm

[p294] Gap > 0 → No overlap between flange effective areas

[p295] Web effective strip in the gap:

[p296] Strip width = min(tw + 2c, bp) = min(191.9, 600) = 191.9 mm

[p297] Strip height = gap = 99.0 mm

[p298] Web strip area = 191.9 × 99.0 = 19002 mm²

[p299] Total effective bearing area:

[p300] Aeff = A_flanges + A_web = 194672 + 19002 = 213674 mm²

[p301] 2d. Bearing resistance

[p302] FRd = Aeff × fjd = 213674 × 14.17 / 1000 = 3027.0 kN

[p303] NEd/FRd = 2635/3027.0 = 0.870 (87.0%)

[p304] Bearing check: ADEQUATE

[p305] Required area = NEd/fjd = 2635000/14.17 = 186000 mm²

[p306] Aeff = 213674 mm² ≥ 186000 mm² ✓

[p307] 3. Plate Thickness Verification

[p308] The bearing projection c was derived from the supplied plate thickness:

[p309] tp = 35 mm → c = 89.0 mm

[p310] If the effective area with this c is sufficient to carry NEd, the plate is adequate.

[p311] FRd = 3027.0 kN ≥ NEd = 2635 kN ✓

[p312] Alternative check — required plate thickness from bending of cantilever:

[p313] The plate cantilever of length c is loaded by uniform pressure fjd.

[p314] Moment at root of cantilever: M = fjd × c²/2

[p315] M = 14.17 × 89.0²/2 = 56145.8 N·mm/mm

[p316] Required tp = √(6M/(fy/γM0)) = √(6×56145.8/(275/1.0))

[p317] = √(336875.0/275.0)

[p318] = 35.0 mm

[p319] tp,provided = 35 mm ≥ tp,required = 35.0 mm ✓

[p320] Plate thickness check (35 mm provided): ADEQUATE

[p321] 4. Weld Resistance for Shear

[p322] BS EN 1993-1-8, Clause 4.5.3.3 (Simplified method)

[p323] 4a. Direct bearing load transfer

[p324] Under concentric compression, the column flanges bear directly on the base plate.

[p325] The compression is transferred by direct bearing through the flange-plate interface.

[p326] Only the horizontal shear VEd needs to be transferred through the web welds.

[p327] (BS EN 1993-1-8, 4.5.1(1): welds may be designed for the shear only)

[p328] 4b. Weld design resistance

[p329] Weld material: weaker parent metal governs → S275 base plate

[p330] fu = 430 MPa  (S275)

[p331] βw = 0.85  (EN 1993-1-8, Table 4.1 for S275)

[p332] γM2 = 1.25

[p333] fvw,d = fu / (√3 × βw × γM2)

[p334] = 430 / (√3 × 0.85 × 1.25)

[p335] = 430 / 1.840

[p336] = 233.7 N/mm²

[p337] 4c. Effective weld length

[p338] Two web weld runs, each 100 mm long (one on each side of web)

[p339] Throat thickness a = 5.7 mm

[p340] Effective length per run (EN 1993-1-8, 4.5.1):

[p341] Leff = L − 2a = 100 − 2×5.7 = 88.7 mm

[p342] Minimum effective length = max(30, 6a) = max(30, 33.9) = 33.9 mm

[p343] Leff = 88.7 mm > 33.9 mm ✓

[p344] Total effective weld length = 2 × 88.7 = 177.4 mm

[p345] 4d. Shear resistance of web welds

[p346] Fw,Rd = ΣLeff × a × fvw,d

[p347] = 177.4 × 5.7 × 233.7 / 1000

[p348] = 234.4 kN

[p349] VEd/Fw,Rd = 100/234.4 = 0.427 (42.7%)

[p350] Web weld shear check: ADEQUATE

[p351] 5. Summary

[p352] Concrete bearing fjd                     14.17 MPa

[p353] Bearing projection c                     89.0 mm

[p354] Effective bearing area Aeff              213674 mm²

[p355] Bearing resistance FRd                   3027.0 kN

[p356] Bearing utilisation NEd/FRd              0.870  (87.0%)  ADEQUATE

[p357] Plate thickness tp = 35 mm ≥ req'd 35.0 mm   ADEQUATE

[p358] Web weld shear Fw,Rd                     234.4 kN

[p359] Weld utilisation VEd/Fw,Rd               0.427  (42.7%)  ADEQUATE

[p360] Governing utilisation: 87.0% (Bearing)

[p361] The 600×600×35 S275 base plate with 8mm fillet welds is ADEQUATE

[p362] for NEd = 2635 kN compression and VEd = 100 kN shear.

[p363] References

[p364] BS EN 1993-1-8:2005, Clause 6.2.5 (Column bases)

[p365] BS EN 1993-1-8:2005, Clause 4.5.3.3 (Simplified weld method)

[p366] BS EN 1992-1-1:2004, Clause 6.7 (Concentrated forces)

[p367] UK NA to BS EN 1993-1-1 (γM0 = 1.0)

[p368] UK NA to BS EN 1992-1-1 (αcc = 0.85)

[p369] 