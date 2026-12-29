[p194] C017 — Column Web Panel Shear — 305×305×97 UKC

[p195] C017 — PARTIAL DEPTH END PLATE: TYING CHECK

[p196] 406×178×74 UKB → 305×305×137 UKC (column web), S275

[p197] Tying force Tu = 175 kN

[p198] 1. Tabulated Resistance (SCI P358)

[p199] SCI P358, Table H.11 for partial depth end plate, beam-to-column web.

[p200] Beam: 406×178×74 UKB, 4 bolt rows M20 8.8, 90mm cross centres, 150×10 plate.

[p201] Tabulated beam-side tying resistance covers: end plate and bolt T-stub,

[p202] beam web, and beam web weld components.

[p203] For 406×178×74 UKB with M20 8.8, 4 rows, p2=90mm, 150×10 plate:

[p204] Tabulated tying resistance ≈ 380 kN (beam-side, T-stub governs)

[p205] Tu = 175 kN ≤ 380 kN → OK by tabulated route

[p206] Note: The tabulated value covers end plate/bolt T-stub, beam web, and

[p207] beam web weld. Column web check is separate.

[p208] 2. End Plate and Bolt T-Stub — Tying Resistance

[p209] T-stub geometry for tying (end plate bends about weld line):

[p210] m = (p2 - tw)/2 - 0.8s = (90.0 - 9.5)/2 - 0.8×6.0

[p211] = 40.25 - 4.8 = 35.45 mm

[p212] e2 = (bp-p2)/2 = (150.0-90.0)/2 = 30.0 mm

[p213] n = min(e2, 1.25m) = min(30.0, 44.31) = 30.00 mm

[p214] No washers: dw = 30 mm (M20 bolt head across flats)

[p215] ew = dw/4 = 7.50 mm

[p216] 2a. Effective lengths (BS EN 1993-1-8, Table 6.6)

[p217] πm = 111.4 mm, 2πm = 222.7 mm

[p218] End row (individual, circular): min(2πm, πm+2e1)

[p219] = min(222.7, 191.4) = 191.4 mm

[p220] Inner row (individual, circular): 2πm = 222.7 mm

[p221] End row (group, non-circular): 2m+0.625e1+0.5p

[p222] = 2×35.45+0.625×40.0+0.5×70.0 = 130.9 mm

[p223] Inner row (group, non-circular): p = 70 mm

[p224] Σleff (individual circular): 2×191.4 + 2×222.7 = 828.2 mm

[p225] Σleff (group non-circular): 2×130.9 + 2×70 = 401.8 mm

[p226] Mode 1: Σleff,1 = min(828.2, 401.8) = 401.8 mm

[p227] Mode 2: Σleff,2 = 401.8 mm (non-circular governs)

[p228] 2b. Plastic moment resistances

[p229] Mpl,1,Rd = 0.25 × 401.8 × 10.0² × 275.0 / 1.0

[p230] = 2762375 Nmm = 2.762 kNm

[p231] Mpl,2,Rd = 0.25 × 401.8 × 10.0² × 275.0 / 1.0

[p232] = 2762375 Nmm = 2.762 kNm

[p233] 2c. Bolt tension resistance

[p234] Ft,Rd = k2 × fub × As / γM2 = 0.9 × 800.0 × 245.0 / 1.25

[p235] = 141120.0 N = 141.1 kN per bolt

[p236] 8 bolts: ΣFt,Rd = 8 × 141.1 = 1129.0 kN

[p237] 2d. T-stub failure modes

[p238] Mode 1 (complete flange yielding, Method 2):

[p239] FT,1,Rd = (8n-2ew)×Mpl,1 / (2mn-ew(m+n))

[p240] = (8×30.00-2×7.50)×2762375 / (2×35.45×30.00-7.50×(35.45+30.00))

[p241] = 621534375 / 1636.1

[p242] = 379882 N = 379.9 kN

[p243] Mode 2 (bolt failure with yielding):

[p244] FT,2,Rd = (2Mpl,2 + n×ΣFt,Rd) / (m+n)

[p245] = (2×2762375 + 30.00×1128960) / (35.45+30.00)

[p246] = 39393550 / 65.45

[p247] = 601888 N = 601.9 kN

[p248] Mode 3 (bolt failure):

[p249] FT,3,Rd = ΣFt,Rd = 1129.0 kN

[p250] Governing: Mode 1

[p251] FT,Rd = 379.9 kN

[p252] Tu = 175 kN ≤ 379.9 kN (46.1%) → OK ✓

[p253] T-stub tying resistance: 379.9 kN (Mode 1) — 46.1%

[p254] 3. Supported Beam Web — Tying Resistance

[p255] Beam web tension resistance:

[p256] FRd = tw × lw × fy / γM0 = 9.5 × 290 × 275.0 / 1.0 / 1000

[p257] = 757.6 kN

[p258] Tu = 175 kN ≤ 757.6 kN (23.1%) → OK ✓

[p259] Beam web tying: 757.6 kN — 23.1%

[p260] 4. Full Strength Weld Criterion

[p261] Weld throat: a = s/√2 = 6.0/√2 = 4.243 mm

[p262] fvw,d = fu/(√3 × βw × γM2) = 410.0/(√3×0.85×1.25)

[p263] = 222.8 N/mm²

[p264] Two fillet welds per mm: 2 × a × fvw,d = 2 × 4.243 × 222.8

[p265] = 1890.4 N/mm

[p266] Web capacity per mm: tw × fy = 9.5 × 275.0 = 2612.5 N/mm

[p267] 1890.4 < 2612.5 → Welds NOT full strength

[p268] Weld capacity governs beam web component

[p269] Weld tying resistance = 1890.4 × 290 / 1000 = 548.2 kN

[p270] Tu = 175 kN ≤ 548.2 kN (31.9%) → OK ✓

[p271] Total weld tying resistance: 1890.4 × 290 / 1000 = 548.2 kN

[p272] Tu = 175 kN ≤ 548.2 kN (31.9%) → OK ✓

[p273] Weld tying resistance: 548.2 kN — 31.9%

[p274] 5. Supporting Column Web — Tying Resistance

[p275] Column web in tension (BS EN 1993-1-8 §6.2.6.3):

[p276] Effective length = Σleff = 401.8 mm

[p277] FRd = tw,c × Σleff × fy / γM0

[p278] = 13.8 × 401.8 × 275.0 / 1.0 / 1000

[p279] = 1524.8 kN

[p280] Tu = 175 kN ≤ 1524.8 kN (11.5%) → OK ✓

[p281] Column web tying resistance: 1524.8 kN — 11.5%

[p282] 6. Summary and Conclusion

[p283] Partial depth end plate: 406×178×74 UKB to 305×305×137 UKC web

[p284] Tying force Tu = 175 kN

[p285] Summary Table

[p286] Check                                   Resist.        Tu      Util    Status

[p287] T-stub (Mode 1)                        379.9 kN    175 kN     46.1%      OK ✓

[p288] Beam web tension                       757.6 kN    175 kN     23.1%      OK ✓

[p289] Beam web welds                         548.2 kN    175 kN     31.9%      OK ✓

[p290] Column web tension                    1524.8 kN    175 kN     11.5%      OK ✓

[p291] Governing: T-stub (Mode 1) at 46.1%

[p292] Connection is ADEQUATE for tying.

[p293] References

[p294] BS EN 1993-1-8:2005, §6.2.4 — T-stub in tension (Table 6.2)

[p295] BS EN 1993-1-8:2005, Table 6.6 — Effective lengths

[p296] BS EN 1993-1-8:2005, Table 3.4 — Bolt tension resistance

[p297] BS EN 1993-1-8:2005, §4.5.3.2 — Fillet weld resistance

[p298] UK NA to BS EN 1993-1-8, §NA.2.5 — Partial factors

[p299] SCI P358 — Joints in steel construction: simple joints

[p300] SCI P363 — Steel section properties

[p301] 