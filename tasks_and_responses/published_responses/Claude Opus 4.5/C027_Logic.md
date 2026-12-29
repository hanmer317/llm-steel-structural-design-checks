[p328] Task 34 — C027: Non-Bearing Column Splice

[p329] 

[p330] Verification Route

[p331] Check a non-bearing column splice between 254 × 254 × 73 UKC (upper) and 305 × 305 × 118 UKC (lower), both S355. Flange and web cover plates with M24 Grade 8.8 bolts. Design forces: N_Ed = 942 kN, M_y = 15 kNm, V = 8 kN. Checks per BS EN 1993-1-8: bolt shear, bolt bearing, cover plate tension/compression, and weld (if applicable).

[p332] 

[p333] Design Data

[p334] Parameter

[p335] Value

[p336] Upper column

[p337] 254 × 254 × 73 UKC, S355

[p338] Lower column

[p339] 305 × 305 × 118 UKC, S355

[p340] N_Ed (total compression)

[p341] 942 kN

[p342] N_Ed,G (permanent)

[p343] 825 kN

[p344] M_y,Ed

[p345] 15 kNm

[p346] V_Ed

[p347] 8 kN

[p348] N_Ed,u (floor load below)

[p349] 400 kN

[p350] Flange cover plates

[p351] 250 × 12 × 690 mm (×2), S275

[p352] Web cover plates

[p353] 150 × 8 × 350 mm (×2), S275

[p354] Bolts

[p355] M24 Grade 8.8 (d₀ = 26 mm)

[p356] Gap between columns

[p357] 10 mm

[p358] 

[p359] Bolt Properties — M24 Grade 8.8

[p360] A_s = 353 mm²

[p361] F_v,Rd = 0.6 × 800 × 353/(1.25 × 10³) = 135.6 kN (single shear)

[p362] F_v,Rd = 2 × 135.6 = 271.1 kN (double shear — web)

[p363] F_t,Rd = 0.9 × 800 × 353/(1.25 × 10³) = 203.3 kN

[p364] 

[p365] Step 1: Force Distribution

[p366] Non-bearing splice: all forces transferred through cover plates and bolts (10 mm gap means no direct bearing). SCI P358 method:

[p367] Flange force from N + M:

[p368] h = 254.1 mm (upper column depth)

[p369] h_s = h - t_f = 254.1 - 14.2 = 239.9 mm

[p370] 

[p371] Force per flange from axial: N/2 = 942/2 = 471 kN

[p372] Force per flange from moment: M/h_s = 15/0.2399 = 62.5 kN

[p373] 

[p374] Max flange force = 471 + 62.5 = 533.5 kN (compression)

[p375] Min flange force = 471 - 62.5 = 408.5 kN (compression)

[p376] 

[p377] Web force from shear: V_Ed = 8 kN

[p378] 

[p379] Step 2: Flange Cover Plate — Bolt Shear

[p380] 8 bolts per flange cover plate (each side of splice): 4 on upper column, 4 on lower column. Single shear plane through each bolt.

[p381] Force per bolt = 533.5/4 = 133.4 kN (governs — upper side)

[p382] F_v,Rd = 135.6 kN (single shear)

[p383] Unity = 133.4/135.6 = 0.984  ✓  (tight)

[p384] 

[p385] Step 3: Flange Cover Plate — Bolt Bearing

[p386] On cover plate (t = 12 mm, S275, f_u = 430 N/mm²):

[p387] End distance e_1 = 50 mm

[p388] α_d = e_1/(3d₀) = 50/(3×26) = 0.641

[p389] α_b = min(0.641, f_ub/f_u, 1.0) = min(0.641, 1.86, 1.0) = 0.641

[p390] 

[p391] e_2 = 50 mm

[p392] k_1 = min(2.8×50/26-1.7, 2.5) = min(3.68, 2.5) = 2.5

[p393] 

[p394] F_b,Rd = 2.5 × 0.641 × 430 × 24 × 12/(1.25 × 10³)

[p395]       = 2.5 × 0.641 × 430 × 288/1250 = 158.9 kN

[p396] Unity = 133.4/158.9 = 0.840  ✓

[p397] 

[p398] On column flange (254 × 254 × 73, t_f = 14.2 mm):

[p399] F_b,Rd = 2.5 × 0.641 × 470 × 24 × 14.2/(1.25 × 10³)

[p400]       = 2.5 × 0.641 × 470 × 340.8/1250 = 205.3 kN

[p401] (S355: f_u = 470 N/mm²)

[p402] Unity = 133.4/205.3 = 0.650  ✓

[p403] 

[p404] Step 4: Cover Plate Net Section (Tension/Compression)

[p405] A_net = (250 - 2×26) × 12 = 198 × 12 = 2376 mm²

[p406] N_u,Rd = 0.9 × A_net × f_u / γ_M2

[p407]       = 0.9 × 2376 × 430/(1.25 × 10³) = 734.2 kN

[p408] Unity = 533.5/734.2 = 0.727  ✓

[p409] 

[p410] Step 5: Web Cover Plate — Bolt Shear

[p411] 4 bolts per column side, double shear (two cover plates):

[p412] V per bolt = 8/4 = 2.0 kN

[p413] F_v,Rd = 271.1 kN (double shear)

[p414] Unity = 2.0/271.1 = 0.007  ✓  (negligible)

[p415] 

[p416] Summary

[p417] Check

[p418] Resistance

[p419] Applied

[p420] Unity

[p421] Flange bolt shear

[p422] 135.6 kN/bolt

[p423] 133.4 kN/bolt

[p424] 0.984

[p425] Flange bolt bearing (plate)

[p426] 158.9 kN/bolt

[p427] 133.4 kN/bolt

[p428] 0.840

[p429] Flange bolt bearing (column)

[p430] 205.3 kN/bolt

[p431] 133.4 kN/bolt

[p432] 0.650

[p433] Flange cover plate net

[p434] 734.2 kN

[p435] 533.5 kN

[p436] 0.727

[p437] Web bolt shear

[p438] 271.1 kN/bolt

[p439] 2.0 kN/bolt

[p440] 0.007

[p441] 

[p442] Conclusion

[p443] The non-bearing column splice is ADEQUATE.

[p444] Governing check: flange bolt shear at 0.984 utilisation — very tight. The 4 M24 bolts per flange side must each resist 133.4 kN against a single-shear capacity of 135.6 kN. If moment were slightly higher, the splice would need additional bolts or larger bolt diameter. Bearing on the cover plate (0.840) is the second-most critical check. Web forces are negligible.

[p445] 