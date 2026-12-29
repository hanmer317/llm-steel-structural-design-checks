[p282] C029: CHS Circular End Plate Splice — T-Stub Analysis

[p283] 

[p284] Design Approach

[p285] End plate splice of 273×6.3 CHS under axial tension. Each bolt treated as individual T-stub segment of circular plate. leff per bolt = min(2πm, 2πRyield/n).

[p286] Section and Material Properties

[p287] CHS: 273×6.3 S355 (fy=355, fu=510). End plates: circular OD=480mm, tp=20mm, S275 (fy=265, fu=410).

[p288] Bolts: 8×M24 gr 8.8 (As=353, fub=800). Weld: 10mm leg, a=7.07mm.

[p289] NEd = 750 kN. 8 bolts equally spaced, rbolt = RCHS+e₁ = 136.5+53.5 = 190.0 mm.

[p290] 2.1 Recommended Detailing

[p291] Check

[p292] Requirement

[p293] Actual

[p294] Status

[p295] e₁,min

[p296] 1.2d₀ = 31.2 mm

[p297] 53.5 mm

[p298] ✓

[p299] e₂,min

[p300] 1.2d₀ = 31.2 mm

[p301] 50 mm

[p302] ✓

[p303] Arc pitch

[p304] 2.2d₀ = 57.2 mm

[p305] 149.2 mm

[p306] ✓

[p307] All detailing checks satisfied.

[p308] 2.2 Plate Resistance — Mode 1

[p309] T-stub: Ryield = RCHS + 0.8s = 136.5+8.0 = 144.5 mm

[p310] m = rbolt − Ryield = 190.0−144.5 = 45.5 mm; n = min(50, 56.9) = 50.0 mm

[p311] leff per bolt: individual circular = 2πm = 285.9 mm; arc at yield line = 2πRyield/8 = 113.5 mm

[p312] leff = min(285.9, 113.5) = 113.5 mm (arc governs)

[p313] Mpl = 0.25×113.5×20²×265 = 3,007,486 N·mm

[p314] FT,1 = 4Mpl/m = 4×3,007,486/45.5/10³ = 264.4 kN/bolt

[p315] Total = 8×264.4 = 2115.2 kN → 35.5% ✓

[p316] 2.3 Mode 2 — Bolt + Plate

[p317] Ft,Rd = 0.9×800×353/1.25/10³ = 203.3 kN/bolt

[p318] Punching: Bp,Rd = 479.8 kN >> 203.3 ✓

[p319] FT,2 = (2×3,007,486+50.0×203,328)/(45.5+50.0)/10³ = 169.4 kN/bolt

[p320] Total = 8×169.4 = 1355.5 kN → 55.3% ✓

[p321] 2.4 Mode 3 — Bolt Failure

[p322] FT,3 = Ft,Rd = 203.3 kN/bolt; Total = 8×203.3 = 1626.6 kN → 46.1%

[p323] T-stub summary:

[p324] Mode

[p325] Per Bolt (kN)

[p326] Total (kN)

[p327] Status

[p328] Mode 1 (plate)

[p329] 264.4

[p330] 2115.2

[p331] ✓

[p332] Mode 2 (bolt+plate)

[p333] 169.4

[p334] 1355.5

[p335] GOVERNS

[p336] Mode 3 (bolt)

[p337] 203.3

[p338] 1626.6

[p339] ✓

[p340] 2.5 Weld Verification

[p341] 10mm leg, a=7.07mm. S275: βw=0.85, fvw,d=222.8 N/mm²

[p342] Lw = πD = π×273 = 857.7 mm

[p343] Fw,Rd = 222.8×7.07×857.7/10³ = 1351.1 kN

[p344] Utilisation = 750/1351.1 = 55.5% → ADEQUATE ✓

[p345] Conclusion

[p346] → CONNECTION IS ADEQUATE. Governing utilisation = 55.5% (weld).

[p347] 