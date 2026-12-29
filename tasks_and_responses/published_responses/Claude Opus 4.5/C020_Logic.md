[p220] Task 33 — C020: Full-Depth End Plate Tying (350 kN)

[p221] 

[p222] Verification Route

[p223] Check a full-depth end plate connection for tying force of 350 kN. Same beam/column/bolt configuration as C019, but now under axial tying (robustness). Includes flange weld tying check. SCI P358 / BS EN 1993-1-8.

[p224] 

[p225] Design Data

[p226] Parameter

[p227] Value

[p228] Beam

[p229] 406 × 178 × 74 UKB, S275

[p230] Column

[p231] 305 × 305 × 137 UKC, S275

[p232] Tying force

[p233] 350 kN

[p234] Bolts

[p235] M20 Grade 8.8

[p236] End plate

[p237] 150 × 10 mm (full depth)

[p238] Web welds

[p239] 6 mm fillet

[p240] Flange welds

[p241] 6 mm fillet (both sides each flange)

[p242] 

[p243] Check 1: Bolt Tension (Tying)

[p244] F_t,Rd = 0.9 × 800 × 245/(1.25 × 10³) = 141.1 kN per bolt

[p245] Total = 8 × 141.1 = 1129 kN

[p246] Unity = 350/1129 = 0.310  ✓

[p247] 

[p248] Check 2: End Plate T-Stub (Tying)

[p249] For the full-depth end plate, the tying force is resisted by T-stubs formed by each bolt row:

[p250] p = 90 mm (cross-centres), t_p = 10 mm

[p251] m = (90 - 9.5 - 9.6)/2 = 35.45 mm (as C017)

[p252] e = 30 mm, n = 30 mm

[p253] 

[p254] For inner bolt rows (pitch p₁ = 70 mm):

[p255] l_eff = 70 mm per row

[p256] 

[p257] Mode 1: F_T,1,Rd = 4×M_pl,1/m

[p258] M_pl,1 = 0.25 × 70 × 10² × 275 / 10³ = 48.13 kNm/row

[p259] 

[p260] Wait — units: M_pl,Rd = 0.25 × l_eff × tp² × fy

[p261] = 0.25 × 70 × 100 × 275 = 481,250 Nmm = 481.25 kNmm

[p262] 

[p263] F_T,1,Rd = 4 × 481.25/35.45 = 54.3 kN/row

[p264] 

[p265] Mode 2: F_T,2,Rd = (2×481.25 + 30×2×141.1)/(35.45+30)

[p266] = (962.5 + 8466)/65.45 = 143.9 kN/row

[p267] 

[p268] Mode 3: F_T,3,Rd = 2 × 141.1 = 282.2 kN/row

[p269] 

[p270] Per row: min(54.3, 143.9, 282.2) = 54.3 kN (Mode 1)

[p271] Total (4 rows): 4 × 54.3 = 217.2 kN

[p272] 

[p273] 217.2 kN < 350 kN — Web bolt rows alone insufficient.

[p274] However: Full-depth end plate has flange welds providing additional tying capacity.

[p275] 

[p276] Check 3: Flange Weld Tying Resistance

[p277] Both flanges are welded to the end plate with 6 mm fillets on each side:

[p278] Beam flange: b_f = 179.5 mm, t_f = 16.0 mm

[p279] a = 0.7 × 6 = 4.2 mm

[p280] f_vw,d = 233.8 N/mm²

[p281] 

[p282] Weld length per flange (both sides):

[p283] l_w = 2 × (b_f - t_w) = 2 × (179.5 - 9.5) = 340 mm

[p284] (each side of web, both sides of flange plate)

[p285] 

[p286] F_w,flange = a × l_w × f_vw,d

[p287] = 4.2 × 340 × 233.8/10³ = 333.9 kN per flange

[p288] 

[p289] Two flanges: 2 × 333.9 = 667.8 kN

[p290] 

[p291] Check 4: Combined Tying Resistance

[p292] Total tying resistance = Web T-stub + Flange welds

[p293] = 217.2 + 667.8 = 885.0 kN

[p294] 

[p295] Unity = 350/885.0 = 0.395  ✓

[p296] 

[p297] Note: The tying force distribution between web and flange paths depends on relative stiffness. Conservative approach: check each path can carry its share.

[p298] If tying split proportionally to capacity:

[p299] Web share = 217.2/885.0 × 350 = 85.9 kN (< 217.2 ✓)

[p300] Flange share = 667.8/885.0 × 350 = 264.1 kN (< 667.8 ✓)

[p301] 

[p302] Summary

[p303] Check

[p304] Resistance (kN)

[p305] Applied (kN)

[p306] Unity

[p307] Bolt tension

[p308] 1129

[p309] 350

[p310] 0.310

[p311] End plate T-stub (web)

[p312] 217.2

[p313] -

[p314] Mode 1 governs

[p315] Flange weld tying

[p316] 667.8

[p317] -

[p318] -

[p319] Combined tying

[p320] 885.0

[p321] 350

[p322] 0.395

[p323] 

[p324] Conclusion

[p325] The full-depth end plate connection is ADEQUATE for 350 kN tying.

[p326] The web T-stub alone (217.2 kN) cannot resist the 350 kN tying force, but the flange welds provide substantial additional capacity (667.8 kN). The combined resistance of 885.0 kN gives 0.395 utilisation. The full-depth configuration with flange welds is essential for this level of robustness tying.

[p327] 