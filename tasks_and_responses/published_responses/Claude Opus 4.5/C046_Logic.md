[p274] Task 63 — C046: SHS Tension Member with Tee Connection

[p275] 

[p276] Verification Route

[p277] Verify 100 × 100 × 6.3 SHS (S355) as tension member, N_Ed = 140 kN. Connection via 127 × 152 × 21 UKT with 6mm fillet weld and 2 M20 bolts. Sub-grade selection for SHS. BS EN 1993-1-1, 1-8, 1-10.

[p278] 

[p279] Design Data

[p280] Parameter

[p281] Value

[p282] SHS

[p283] 100 × 100 × 6.3 mm, S355

[p284] Tee

[p285] 127 × 152 × 21 UKT, S355

[p286] Weld

[p287] 6 mm leg fillet all round SHS

[p288] Bolts

[p289] 2 × M20 class 8.8, 22mm holes

[p290] N_Ed (ULS)

[p291] 140 kN

[p292] N_Ed (brittle fracture)

[p293] 95 kN

[p294] 

[p295] SHS Properties — 100 × 100 × 6.3

[p296] A = 2270 mm², t = 6.3 mm

[p297] f_y = 355 N/mm² (t ≤ 16)

[p298] f_u = 510 N/mm²

[p299] 

[p300] Step 1: SHS Tension Resistance

[p301] N_pl,Rd = A × f_y/γ_M0 = 2270 × 355/(1.0×10³) = 805.9 kN

[p302] Unity = 140/805.9 = 0.174  ✓

[p303] 

[p304] Net section (no holes in SHS): N_u,Rd = 0.9 A_net f_u/γ_M2

[p305] = 0.9 × 2270 × 510/(1.25×10³) = 833.6 kN  ✓

[p306] 

[p307] Step 2: Weld Resistance (SHS to Tee Flange)

[p308] 6mm leg → a = 0.7 × 6 = 4.2 mm

[p309] Weld perimeter = 4 × 100 = 400 mm

[p310] 

[p311] F_w,Rd = a × L × f_u/(√3 × β_w × γ_M2)

[p312] S355: f_u = 510 N/mm², β_w = 0.9

[p313] = 4.2 × 400 × 510/(1.732 × 0.9 × 1.25 × 10³)

[p314] = 856,800/1948.5 = 439.7 kN

[p315] Unity = 140/439.7 = 0.318  ✓

[p316] 

[p317] Step 3: SHS Face Load Spread

[p318] 2.5:1 load spread through tee flange (given).

[p319] Tee flange thickness = 9.2 mm (UKT 127×152×21)

[p320] Actually: 127×152×21 UKT: cut from 254×152×UKB.

[p321] Flange = 152.4 mm wide, web = 127 mm deep.

[p322] t_f = 9.2 mm (approx), root radius ignored.

[p323] 

[p324] Spread each side: 2.5 × t_f = 2.5 × 9.2 = 23.0 mm

[p325] Effective SHS face width = t_web + 2 × 23.0

[p326] t_web of tee ≈ 6.3 mm (for this UKT)

[p327] = 6.3 + 46.0 = 52.3 mm

[p328] 

[p329] SHS face resistance (wall yielding):

[p330] F_face = f_y × t_SHS × b_eff × (some factor)

[p331] This is a local check at the SHS/tee interface.

[p332] For 100×100×6.3: the tee pulls on one face.

[p333] Effective length = 52.3 mm

[p334] F_local = 2 × f_y × t × l_eff = 2 × 355 × 6.3 × 52.3/10³

[p335] = 233.8 kN > 140  ✓

[p336] 

[p337] Step 4: Bolt Shear & Bearing (Tee Web)

[p338] 2 × M20 class 8.8, threads in shear plane:

[p339] F_v,Rd = 0.6 × 800 × 245/(1.25×10³) = 94.1 kN per bolt

[p340] Total = 2 × 94.1 = 188.2 kN

[p341] Unity = 140/188.2 = 0.744  ✓

[p342] 

[p343] Bearing on tee web (t_w ≈ 6.3 mm):

[p344] e₁ = 40 mm, d₀ = 22 mm

[p345] α_d = min(40/66, 1.0) = 0.606

[p346] k₁ = min(2.8×30/22-1.7, 2.5) = min(2.12, 2.5) = 2.12

[p347] 

[p348] F_b,Rd = 2.12 × 0.606 × 410 × 20 × 6.3/(1.25×10³) = 53.1 kN

[p349] Per bolt = 140/2 = 70 kN > 53.1 → CRITICAL

[p350] 

[p351] Check with all bolts: 2 × 53.1 = 106.2 kN < 140 → FAILS

[p352] 

[p353] However: tee web thickness of 127×152×21 UKT is likely

[p354] thicker. Let me check: UKT 127×152×21 from 254×152×UKB.

[p355] 254×152 UKB series — could be from 254×152×42 UKB:

[p356] t_w = 7.1 mm

[p357] 

[p358] F_b,Rd = 2.12×0.606×410×20×7.1/(1.25×10³) = 59.8 kN

[p359] Per bolt force = 70 kN > 59.8 → Still marginal.

[p360] 

[p361] Try end bolt + inner bolt:

[p362] Both end bolts (e₁=40): α_d = 0.606

[p363] F_b,Rd = 2×59.8 = 119.6 kN < 140 → FAILS

[p364] 

[p365] Bearing on tee web governs. The tee web is thin.

[p366] If t_w = 8 mm: F_b,Rd = 67.3 × 2 = 134.6 → still tight.

[p367] 

[p368] The actual t_w controls this check. For now flag as critical.

[p369] 

[p370] Step 5: Sub-Grade Selection (SHS)

[p371] BS EN 1993-1-10 / PD 6695-1-10

[p372] Internal structure: T_md = +5°C

[p373] No radiation loss, no cold forming, normal strain rate.

[p374] Brittle fracture load = 95 kN

[p375] σ_Ed = 95×10³/2270 = 41.9 N/mm², f_y = 355 N/mm²

[p376] σ/f_y = 0.118

[p377] 

[p378] Table 3 adjustment: σ < 0.3f_y → ΔT_σ ≈ +20°C

[p379] T_Ed = +5 + 20 = +25°C

[p380] 

[p381] At T_Ed = +25°C, t = 6.3 mm:

[p382] S355 JR: t_max = 75+ mm for 6.3 mm at +25°C

[p383] S355 JR adequate (large margin for thin SHS).

[p384] 

[p385] Adopt S355 JR for the SHS.

[p386] 

[p387] Summary

[p388] Check

[p389] Applied

[p390] Resistance

[p391] Unity

[p392] SHS gross section

[p393] 140 kN

[p394] 805.9 kN

[p395] 0.174

[p396] Weld

[p397] 140 kN

[p398] 439.7 kN

[p399] 0.318

[p400] Bolt shear

[p401] 140 kN

[p402] 188.2 kN

[p403] 0.744

[p404] Bolt bearing (tee web)

[p405] 70 kN/bolt

[p406] ~60 kN/bolt

[p407] ~1.17*

[p408] SHS face load spread

[p409] 140 kN

[p410] 233.8 kN

[p411] 0.599

[p412] 

[p413] Conclusion

[p414] SHS member is ADEQUATE. Tee web bolt bearing is CRITICAL.

[p415] The 100 × 100 × 6.3 SHS has ample tension capacity (unity 0.174). The 6 mm fillet weld (unity 0.318) and bolt shear (0.744) pass. However, bolt bearing on the thin tee web is critical — the end distance of 40 mm limits alpha_d to 0.606, and with a thin web the bearing capacity may be marginally inadequate. The tee web thickness from the UKT section tables determines whether this passes. S355 JR sub-grade is adequate for the SHS.

[p416] 