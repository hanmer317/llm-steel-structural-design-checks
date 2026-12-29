[p166] C106 — Column Bearing Splice — 254×254×73 to ×89 UKC, S355

[p167] 1. Actions, Properties and Stiffness Continuity

[p168] 1a. Section Properties

[p169] Upper column: 254×254×73 UKC

[p170] h = 254.1, b = 254.6, tw = 8.6, tf = 14.2, r = 12.7 mm

[p171] A = 93 cm², Iy = 11400 cm⁴

[p172] Lower column: 305×305×118 UKC

[p173] h = 314.5, b = 307.4, tw = 12.0, tf = 18.7, r = 15.2 mm

[p174] A = 150 cm², Iy = 27700 cm⁴

[p175] S275 yield (EN 10025-2): upper fy = 275 MPa (tf ≤ 16), lower fy = 265 MPa (16 < tf ≤ 40)

[p176] S275 ultimate: fu = 430 MPa

[p177] 1b. Plate and Bolt Properties

[p178] Plates: 315 × 308 × 16 mm S275 (effective length 314.5 mm per lower column depth)

[p179] fy,p = 275 MPa, fu,p = 430 MPa

[p180] Bolts: 4× M20 class 8.8, d0 = 22 mm holes, threads in shear

[p181] p₁ = 140, e₁ = 87, p₂ = 120, e₂ = 94 mm

[p182] fub = 800 MPa, As = 245 mm², A = 314.2 mm²

[p183] γM0 = 1.0, γM2 = 1.25 (UK NA)

[p184] 1c. ULS Design Actions

[p185] NEd,G = 825 kN (permanent compression)

[p186] NEd,Q = 942 kN (variable compression)

[p187] NEd = NEd,G + NEd,Q = 825 + 942 = 1767 kN

[p188] MEd = 15 kNm

[p189] VEd = 8 kN

[p190] Largest single floor load: 460 kN

[p191] Splice location: 600 mm above floor level

[p192] 1d. Net Tension Check

[p193] Eccentricity: e = MEd/NEd = 15×10³/1767 = 8.5 mm

[p194] Upper column h/6 = 254.1/6 = 42.4 mm

[p195] e = 8.5 mm < h/6 = 42.4 mm → resultant within kern

[p196] All loads are compressive; no net tension at splice. ✓

[p197] 1e. Stiffness Continuity

[p198] Iy,upper / Iy,lower = 11400 / 27700 = 0.412

[p199] Upper section is smaller (lighter) → stiffness reduces at splice.

[p200] Splice at 600 mm above floor in a braced frame → moment is small.

[p201] Section change is typical and acceptable for this application.

[p202] Upper column capacity: Nc,Rd = A×fy/γM0 = 9310×275/1.0/10³ = 2560.2 kN

[p203] Lower column capacity: Nc,Rd = 15000×265/1.0/10³ = 3975.0 kN

[p204] NEd/Nc,Rd(upper) = 1767/2560.2 = 0.690 (69.0%)

[p205] 2. Compression and Moment

[p206] (Ref: SCI P398, BS EN 1993-1-8:2005)

[p207] 2a. Bearing Transfer

[p208] Compression transferred by direct bearing through splice plates.

[p209] Bearing stress on upper column end:

[p210] σ = NEd/A_upper = 1767×10³/9310 = 189.8 N/mm²

[p211] fy,plate = 275 N/mm² → σ/fy = 0.690 (69.0%)

[p212] Bearing transfer: ADEQUATE

[p213] 2b. Moment at Splice

[p214] e = 8.5 mm < h_upper/6 = 42.4 mm

[p215] → Moment resisted by non-uniform bearing pressure (no bolt tension needed)

[p216] σ = N/A ± M/Wy

[p217] Wy = Iy/(h/2) = 11400×10⁴/(254.1/2) = 897285 mm³ = 897 cm³

[p218] σ_max = 1767×10³/9310 + 15×10⁶/897285 = 189.8 + 16.7 = 206.5 N/mm²

[p219] σ_min = 189.8 - 16.7 = 173.1 N/mm²

[p220] σ_min = 173.1 N/mm² > 0 → all compression, no tension ✓

[p221] σ_max = 206.5 N/mm² < fy = 275 N/mm²

[p222] Compression and moment: ADEQUATE

[p223] 3. Horizontal Shear

[p224] (Ref: BS EN 1993-1-8:2005, Table 3.4)

[p225] 3a. Bolt Shear Resistance

[p226] Fv,Rd = αv × fub × As / γM2

[p227] = 0.6 × 800 × 245 / 1.25 / 10³

[p228] = 94.1 kN per bolt (single shear)

[p229] Fv,Ed per bolt = VEd / n = 8 / 4 = 2.0 kN

[p230] Fv,Ed/Fv,Rd = 2.0/94.1 = 0.021 (2.1%)

[p231] Bolt shear: ADEQUATE

[p232] 3b. Plate Bearing Resistance

[p233] Bearing in the direction of shear (across width):

[p234] Edge bolt: αd = e₂/(3d0) = 94/(3×22) = 1.424

[p235] Inner bolt: αd = p₂/(3d0) - 1/4 = 120/(3×22) - 0.25 = 1.568

[p236] fub/fu = 800/430 = 1.860

[p237] αb (edge) = min(1.424, 1.860, 1.0) = 1.000

[p238] k1 (perpendicular to shear):

[p239] End bolt: k1 = min(2.8×e₁/d0 - 1.7, 2.5) = min(2.8×87/22 - 1.7, 2.5)

[p240] = min(9.37, 2.5) = 2.50

[p241] Inner bolt: k1 = min(1.4×p₁/d0 - 1.7, 2.5) = min(1.4×140/22 - 1.7, 2.5)

[p242] = min(7.21, 2.5) = 2.50

[p243] Fb,Rd = k1 × αb × fu × d × t / γM2

[p244] = 2.50 × 1.000 × 430 × 20 × 16 / 1.25 / 10³

[p245] = 275.2 kN per bolt

[p246] Fv,Ed/Fb,Rd = 2.0/275.2 = 0.0073 (0.73%)

[p247] Plate bearing: ADEQUATE

[p248] 3c. Bolt Group Resistance

[p249] Bolt group shear resistance: VRd = min(Fv,Rd, Fb,Rd) × n

[p250] = min(94.1, 275.2) × 4

[p251] = 94.1 × 4 = 376.3 kN

[p252] VEd/VRd = 8/376.3 = 0.0213 (2.13%)

[p253] Bolt group for horizontal shear: ADEQUATE

[p254] 4. Weld Sizing

[p255] (Ref: BS EN 1993-1-8:2005, Clause 4.5)

[p256] 4a. Weld Design for Load Transfer

[p257] Weld runs around upper column profile:

[p258] 2 flanges: 2 × 254.6 = 509.2 mm

[p259] 2 web faces: 2 × (h - 2tf) = 2 × (254.1 - 2×14.2) = 2 × 225.7 = 451.4 mm

[p260] Total effective weld length: Lw = 960.6 mm

[p261] Simplified weld resistance: fvw,d = fu/(√3 × βw × γM2)

[p262] = 430/(√3 × 0.85 × 1.25) = 233.7 N/mm²

[p263] Force per unit length: VEd/Lw = 8×10³/960.6 = 8.33 N/mm

[p264] Required throat: a = 8.33/233.7 = 0.036 mm

[p265] Minimum practical weld: adopt a = 4 mm throat (5.7 mm leg → say 6 mm leg)

[p266] Note: weld adequacy for tying will be verified in Section 5.

[p267] 4b. Weld Check for Horizontal Shear

[p268] Weld resistance per mm: fvw,d × a = 233.7 × 4.24 = 991.3 N/mm

[p269] Total weld resistance: 991.3 × 960.6 / 10³ = 952.3 kN

[p270] VEd/VRd = 8/952.3 = 0.0084 (0.84%)

[p271] Weld for horizontal shear: ADEQUATE

[p272] 5. Tying Resistance

[p273] (Ref: BS EN 1993-1-8:2005, Cl 6.2.4; SCI P398)

[p274] 5a. Tying Demand

[p275] Tying force = largest single floor load = 460 kN

[p276] (Structural robustness requirement)

[p277] 5b. Bolt Tension Resistance

[p278] Ft,Rd = k2 × fub × As / γM2 = 0.9 × 800 × 245 / 1.25 / 10³

[p279] = 141.1 kN per bolt

[p280] Total bolt tension: 4 × 141.1 = 564.5 kN

[p281] Ftie/ΣFt,Rd = 460/564.5 = 0.815 (81.5%)

[p282] Bolt tension: ADEQUATE

[p283] 5c. Bolt Punching Shear

[p284] dm = (s + e)/2 = (30.0 + 34.6)/2 = 32.3 mm (M20 bolt head/nut)

[p285] Bp,Rd = 0.6 × π × dm × tp × fu / γM2

[p286] = 0.6 × π × 32.3 × 16 × 430 / 1.25 / 10³

[p287] = 335.1 kN per bolt

[p288] Ftie per bolt = 460/4 = 115.0 kN

[p289] Ftie,bolt/Bp,Rd = 115.0/335.1 = 0.343 (34.3%)

[p290] Bolt punching: ADEQUATE

[p291] 5d. Plate Bending — T-Stub Modes

[p292] Column centred on plate:

[p293] Overhang along depth: (314.5 - 254.1)/2 = 30.2 mm

[p294] Overhang across width: (308 - 254.6)/2 = 26.7 mm

[p295] T-stub dimension m (bolt to weld toe):

[p296] m = e₁ - overhang - 0.8×s = 87 - 30.2 - 0.8×6

[p297] = 56.8 - 4.8 = 52.0 mm

[p298] n = min(e₁, 1.25m) = min(87, 1.25×52.0) = min(87, 65.0) = 65.0 mm

[p299] Effective T-stub length (per bolt row of 2 bolts):

[p300] Circular pattern:

[p301] Isolated: 2 × 2πm = 2 × 2π×52.0 = 653.5 mm

[p302] Group: 2 × (πm + p₂) = 2 × (π×52.0 + 120) = 566.7 mm

[p303] Governing: leff,cp = 566.7 mm

[p304] Non-circular pattern:

[p305] Isolated: 2 × (4m + 1.25e₂) = 2 × (4×52.0 + 1.25×94) = 651.0 mm

[p306] Group: 2 × (2m + 0.625e₂ + 0.5p₂) = 2 × (2×52.0 + 0.625×94 + 0.5×120) = 445.5 mm

[p307] Governing: leff,nc = 445.5 mm

[p308] Mode 1: leff,1 = min(cp, nc) = min(566.7, 445.5) = 445.5 mm

[p309] Mode 2: leff,2 = leff,nc = 445.5 mm

[p310] Mpl,1,Rd = 0.25 × leff,1 × tp² × fy / γM0

[p311] = 0.25 × 445.5 × 16² × 275 / 1.0

[p312] = 7.84 × 10⁶ N·mm = 7.84 kNm

[p313] Mpl,2,Rd = 0.25 × leff,2 × tp² × fy / γM0

[p314] = 0.25 × 445.5 × 16² × 275 / 1.0

[p315] = 7.84 × 10⁶ N·mm = 7.84 kNm

[p316] Mode 1 (complete flange yielding):

[p317] FT,1,Rd = 4 × Mpl,1 / m = 4 × 7.84×10⁶ / 52.0 / 10³ = 603.1 kN

[p318] Mode 2 (bolt failure with flange yielding):

[p319] FT,2,Rd = (2×Mpl,2 + n×ΣFt,Rd) / (m + n)

[p320] = (2×7.84×10³ + 65.0×282.2) / (52.0 + 65.0)

[p321] = (15681.6 + 18345.6) / 117.0

[p322] = 34027.2 / 117.0 = 290.8 kN

[p323] Mode 3 (bolt failure):

[p324] FT,3,Rd = ΣFt,Rd = 2 × 141.1 = 282.2 kN

[p325] Governing: Mode 3, FT,Rd = 282.2 kN per bolt row

[p326] Total T-stub plate bending resistance: 2 × 282.2 = 564.5 kN

[p327] Ftie/FT,Rd = 460/564.5 = 0.815 (81.5%)

[p328] T-stub plate bending: ADEQUATE

[p329] 5e. Weld Tension Resistance

[p330] Weld resists tying force (tension perpendicular to weld):

[p331] Weld resistance per mm = fvw,d × a = 233.7 × 4.24 = 991.3 N/mm

[p332] Total weld length: 960.6 mm

[p333] Weld tension capacity: 991.3 × 960.6 / 10³ = 952.3 kN

[p334] Ftie/Fw,Rd = 460/952.3 = 0.483 (48.3%)

[p335] Weld in tension (tying): ADEQUATE

[p336] 6. Conclusion

[p337] Adopted weld: 6 mm leg fillet weld (a = 4.24 mm throat) all round column profile

[p338] Governing check: Bolt tension (tying) at 81.5% — ADEQUATE

[p339] Summary Table

[p340] Check                                    Demand         Capacity       Util.      Status

[p341] Bearing (compression)                    1767 kN        2560 kN        69.0%      ADEQUATE

[p342] Bolt shear (horizontal)                  2.0 kN         94.1 kN        2.1%       ADEQUATE

[p343] Plate bearing (horizontal)               2.0 kN         275.2 kN       0.73%      ADEQUATE

[p344] Bolt tension (tying)                     460 kN         564.5 kN       81.5%      ADEQUATE

[p345] Bolt punching (tying)                    115 kN         335.1 kN       34.3%      ADEQUATE

[p346] T-stub Mode 3 (tying)           460 kN         564.5 kN       81.5%      ADEQUATE

[p347] Weld tension (tying)                     460 kN         952.3 kN       48.3%      ADEQUATE

[p348] References

[p349] BS EN 1993-1-8:2005, Clause 3.6.1 — Bolt shear and tension resistance

[p350] BS EN 1993-1-8:2005, Table 3.4 — Bearing resistance

[p351] BS EN 1993-1-8:2005, Clause 6.2.4 — T-stub flange in bending

[p352] BS EN 1993-1-8:2005, Clause 4.5 — Fillet weld design (simplified method)

[p353] UK NA to BS EN 1993-1-1 — Partial factors γM0 = 1.0, γM2 = 1.25

[p354] BS EN 10025-2:2004 — S275 yield and tensile strengths

[p355] SCI P398 — Joints in Steel Construction: Moment-resisting Joints to Eurocode 3

[p356] BS EN 1991-1-7 / Approved Document A — Structural robustness tying requirements

[p357] 