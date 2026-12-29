[p210] C028: RHS End Plate Splice — T-Stub Analysis

[p211] 

[p212] Design Approach

[p213] End plate splice of 200×100×8.0 RHS under axial tension, using equivalent T-stub model per BS EN 1993-1-8 §6.2.4. Three failure modes; weld verification per §4.5.3.3 simplified method.

[p214] Section and Material Properties

[p215] RHS: 200×100×8.0 S355 (fy=355, fu=510). Cold-formed: rext = 2.0t = 16 mm.

[p216] End plates: 280×310×25 mm, S275 (16<t≤40 → fy=265, fu=410).

[p217] Bolts: 6×M24 gr 8.8 (d₀=26, As=353, fub=800). Weld: 12mm leg, a=8.49mm.

[p218] NEd = 800 kN tension. Layout: 2 lines × 3 rows, e₁=55, e₂=50, e₃=50, p=90 mm.

[p219] 2.1 Recommended Detailing

[p220] Check

[p221] Requirement

[p222] Actual

[p223] Status

[p224] e₂,min

[p225] 1.2d₀ = 31.2 mm

[p226] 50 mm

[p227] ✓

[p228] e₃,min

[p229] 1.2d₀ = 31.2 mm

[p230] 50 mm

[p231] ✓

[p232] p,min

[p233] 2.2d₀ = 57.2 mm

[p234] 90 mm

[p235] ✓

[p236] e_max

[p237] 4t+40 = 140 mm

[p238] 50 mm

[p239] ✓

[p240] p,max

[p241] min(14t,200) = 200 mm

[p242] 90 mm

[p243] ✓

[p244] Geometry: 2×50+210=310=bp ✓; 2×50+2×90=280=hp ✓. All checks satisfied.

[p245] 2.2 T-Stub Failure Modes

[p246] RHS wall = T-stub "web", end plate = T-stub "flange". Each bolt line (3 bolts) is one T-stub. Total = 2 × T-stub.

[p247] T-stub dimensions: m = e₁ − 0.8s = 55 − 9.6 = 45.4 mm; n = min(50, 56.8) = 50.0 mm

[p248] Effective lengths:

[p249] Non-circular: end bolt = 0.5p+e₃ = 95.0; inner = p = 90; Σ = 280.0 mm. Group = 2×50+2×90 = 280.0 mm.

[p250] Circular: each = 2πm = 285.3; Σ = 855.8 mm.

[p251] Governing: leff,1 = leff,2 = min(855.8, 280.0, 280.0) = 280.0 mm (non-circular governs)

[p252] 2.3 Plate and Bolt Resistance

[p253] Mpl,Rd = 0.25 × 280.0 × 25² × 265 / 1.0 = 11,593,750 N·mm

[p254] Ft,Rd = 0.9×800×353/1.25/10³ = 203.3 kN/bolt; ΣFt per line = 3×203.3 = 610.0 kN

[p255] Punching: Bp,Rd = 599.7 kN >> 203.3 → does not govern ✓

[p256] 

[p257] Mode 1 (plate yielding, Eq 6.2): FT,1 = 4Mpl/m = 4×11,593,750/45.4/10³ = 1021.5 kN/line

[p258] Mode 2 (bolt+plate, Eq 6.3): FT,2 = (2Mpl+n·ΣFt)/(m+n) = 53,687,500/95.4/10³ = 562.8 kN/line

[p259] Mode 3 (bolt failure, Eq 6.4): FT,3 = ΣFt = 610.0 kN/line

[p260] Governing: Mode 2 = 562.8 kN per bolt line

[p261] 2.4 Bolt Group Resistance

[p262] Total = 2 × 562.8 = 1125.5 kN

[p263] Utilisation = 800/1125.5 = 71.1% → ADEQUATE ✓

[p264] 2.5 Weld Verification

[p265] 12mm leg fillet, a=8.49mm. S355→S275 joint, use weaker (S275): βw=0.85

[p266] fvw,d = 410/(√3×0.85×1.25) = 222.8 N/mm²

[p267] Weld length: long 336.0 + short 136.0 + corners 100.5 = 572.5 mm

[p268] Fw,Rd = 222.8×8.49×572.5/10³ = 1082.3 kN

[p269] Utilisation = 800/1082.3 = 73.9% → ADEQUATE ✓

[p270] Conclusion

[p271] Check

[p272] Resistance (kN)

[p273] Utilisation

[p274] T-stub Mode 2 (governs)

[p275] 1125.5

[p276] 71.1%

[p277] Welds

[p278] 1082.3

[p279] 73.9%

[p280] → CONNECTION IS ADEQUATE. Governing utilisation = 73.9% (weld).

[p281] 