[p280] Task 58 — C104: Brittle Fracture Sub-Grade Selection

[p281] 

[p282] Verification Route

[p283] Select appropriate S355 steel sub-grades to avoid brittle fracture for a welded beam-column joint. 457 × 191 × 98 UKB beam welded to 305 × 305 × 198 UKC column. Max tensile stress 175 N/mm² in beam flange. BS EN 1993-1-10 + UK NA + PD 6695-1-10:2009.

[p284] 

[p285] Design Data

[p286] Parameter

[p287] Value

[p288] Beam

[p289] 457 × 191 × 98 UKB, S355

[p290] Column

[p291] 305 × 305 × 198 UKC, S355

[p292] Beam flange thickness

[p293] 19.6 mm

[p294] Column flange thickness

[p295] 31.4 mm

[p296] Weld leg

[p297] 12 mm

[p298] Max tensile stress

[p299] 175 N/mm² (beam flange)

[p300] No stress in column

[p301] -

[p302] External exposure

[p303] Yes

[p304] 

[p305] Step 1: Reference Temperature (PD 6695-1-10, Cl. 2.2)

[p306] T_Ed = T_md + ΔT_r + ΔT_σ + ΔT_R + ΔT_cf + ΔT_ε̇

[p307] 

[p308] T_md = minimum air temperature for exposure

[p309] External structure in UK: T_md = -5°C (BS EN 1991-1-5 UK NA,

[p310] typical inland value for T_min = -5°C)

[p311] 

[p312] ΔT_r = -5°C for radiation loss? Given: no radiation loss → ΔT_r = 0

[p313] ΔT_σ = adjustment for stress level (addressed via PD 6695-1-10)

[p314] ΔT_R = 0 (no restraint — stiffeners present)

[p315] ΔT_cf = 0 (no cold forming — given)

[p316] ΔT_ε̇ = 0 (strain rate = reference strain rate — given)

[p317] 

[p318] Step 2: PD 6695-1-10 Table 2 (Beam Flange)

[p319] For the beam flange (thickest element in tension):

[p320] σ_Ed = 175 N/mm², f_y = 355 N/mm²

[p321] σ_Ed/f_y = 175/355 = 0.493

[p322] 

[p323] PD 6695-1-10 Table 3 — stress adjustment:

[p324] For σ_Ed = 0.5 f_y: ΔT_σ = 0°C (reference case)

[p325] For σ_Ed < 0.75 f_y, interpolate.

[p326] At 0.493 f_y: ΔT_σ ≈ 0°C

[p327] 

[p328] T_Ed (beam) = -5 + 0 + 0 + 0 + 0 = -5°C

[p329] 

[p330] Beam flange: t = 19.6 mm, welded

[p331] PD 6695-1-10 Table 2: S355 at T_Ed = -5°C

[p332] Maximum thickness for each sub-grade:

[p333]   S355 JR (20°C): t_max = 22 mm at -5°C → 19.6 ≤ 22  ✓

[p334]   S355 J0 (0°C): t_max = 37 mm at -5°C

[p335]   S355 J2 (-20°C): t_max = 53 mm at -5°C

[p336]   S355 K2 (-20°C): t_max = 63 mm at -5°C

[p337] 

[p338] Beam flange (19.6 mm): S355 JR is sufficient

[p339] (19.6 ≤ 22 mm limit at -5°C)

[p340] 

[p341] Step 3: Column Flange Sub-Grade

[p342] Column flange: t = 31.4 mm

[p343] Given: no tensile stress in column

[p344] σ_Ed = 0, so σ_Ed/f_y = 0

[p345] 

[p346] PD 6695-1-10 Table 3: for σ = 0, ΔT_σ = +30°C

[p347] T_Ed (column) = -5 + 30 = +25°C

[p348] 

[p349] At T_Ed = +25°C, S355:

[p350]   S355 JR: t_max at +25°C ≈ 50 mm

[p351]   31.4 ≤ 50  ✓

[p352] 

[p353] Column flange (31.4 mm): S355 JR is sufficient

[p354] (no tensile stress → very favourable temperature adjustment)

[p355] 

[p356] Step 4: Welded Connection Consideration

[p357] 12 mm fillet weld: weld introduces residual stresses.

[p358] The procedure in PD 6695-1-10 already accounts for welding

[p359] effects through the basic table values (Tables 2 and 3).

[p360] 

[p361] The thickest element at the welded joint is the column

[p362] flange at 31.4 mm — but it has no applied tension.

[p363] The beam flange at 19.6 mm carries the tension.

[p364] 

[p365] Summary

[p366] Element

[p367] Thickness (mm)

[p368] Stress

[p369] T_Ed (°C)

[p370] Sub-Grade

[p371] Beam flange

[p372] 19.6

[p373] 175 N/mm²

[p374] -5

[p375] S355 JR

[p376] Column flange

[p377] 31.4

[p378] 0 (comp)

[p379] +25

[p380] S355 JR

[p381] 

[p382] Conclusion

[p383] Adopt S355 JR for both beam and column.

[p384] For external exposure (T_md = -5°C) with no radiation loss, cold forming or abnormal strain rate, the beam flange (19.6 mm, 175 N/mm² tension) requires S355 JR (t_max = 22 mm at -5°C). The column flange (31.4 mm, no tension) benefits from a +30°C temperature adjustment, giving T_Ed = +25°C where JR is also adequate. S355 JR is the minimum sub-grade for both elements per PD 6695-1-10.

[p385] 