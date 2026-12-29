[p277] C003 — Bracing Stabilising Forces — IPE 500 Floor Beams, S275

[p278] 1. Section Data and Parameters

[p279] 1a. Building geometry

[p280] Building width: 9.0 m

[p281] Building height: 5.0 m

[p282] Building length: 15.0 m

[p283] End-bay bracing length: 3.0 m

[p284] Number of roof beams restrained: m = 6

[p285] Purlin spacing / restraint spacing: 1.5 m

[p286] 1b. Beam section — 356 × 171 × 51 UKB

[p287] h = 355.0 mm, b = 171.5 mm

[p288] t_w = 7.4 mm, t_f = 11.5 mm

[p289] A = 6490 mm²

[p290] 1c. Design actions

[p291] Wind pressure on gable: q_w = 0.8 kN/m²

[p292] Maximum coexisting beam moment: M_Ed = 260 kNm

[p293] All 6 beams equally loaded by M_Ed = 260 kNm

[p294] Steel: S275 for 356×171×51 UKB (tf = 11.5 mm ≤ 16 mm)

[p295] f_y = 275 MPa (S275)

[p296] 1d. Bracing members — CHS 114 × 5.0

[p297] Outer diameter: 114.3 mm

[p298] Wall thickness: 5.0 mm

[p299] A = 1716 mm²

[p300] I = 244.9 × 10⁴ mm⁴ (approx)

[p301] 2. Bracing Imperfection

[p302] 2a. Initial bow imperfection (EN 1993-1-1 Cl 5.3.3)

[p303] For bracing systems restraining m members:

[p304] e₀ = α_m × L / 500

[p305] where α_m = √(0.5 × (1 + 1/m))

[p306] m = 6 members

[p307] α_m = √(0.5 × (1 + 1/6)) = √(0.5 × 1.1667) = 0.7638

[p308] Span of bracing system: L = 9.0 m

[p309] e₀ = 0.7638 × 9.0/500 = 0.013748 m = 13.75 mm

[p310] Equivalent initial bow imperfection: e₀ = 13.75 mm

[p311] 3. Compression Flange Forces

[p312] 3a. Compression flange force per beam

[p313] EN 1993-1-1 Cl 5.3.3(2): the force in the flange being restrained

[p314] is the compression force from the bending moment.

[p315] For a symmetric I-beam under major-axis bending:

[p316] N_Ed,flange ≈ M_Ed / (h - t_f)

[p317] where (h - t_f) is the lever arm between flange centroids

[p318] Lever arm: h - t_f = 355.0 - 11.5 = 343.5 mm = 0.3435 m

[p319] N_Ed,flange = M_Ed / (h - t_f) = 260 / 0.3435 = 756.9 kN

[p320] 3b. Total compression force requiring restraint

[p321] Total: ΣN = m × N_Ed,flange = 6 × 756.9 = 4541.5 kN

[p322] Total compression flange force: ΣN = 4541.5 kN

[p323] 4. Stabilizing Action

[p324] 4a. Equivalent stabilizing force (EN 1993-1-1 Cl 5.3.3)

[p325] The equivalent stabilizing force per unit length:

[p326] q_d = ΣN × (8 × e₀ / L²)

[p327] or equivalently: q_d = ΣN × 8 × α_m / (500 × L)

[p328] (This is the force from m beams' imperfection, distributed over the bracing span)

[p329] q_stab = ΣN × 8 × e₀ / L²

[p330] = 4541.5 × 8 × 0.013748 / 9.0²

[p331] = 6.1664 kN/m

[p332] Initial stabilizing line load (δ_q = 0):

[p333] q_stab,0 = 4541.5 × 8 × 0.013748 / 9.0²

[p334] = 6.1664 kN/m = 6.17 kN/m

[p335] 4b. Gable wind action on bracing

[p336] Wind pressure on gable: q_w = 0.8 kN/m²

[p337] Tributary model: roof bracing receives half of wind action over 5m wall height

[p338] Tributary height = 5.0/2 = 2.5 m

[p339] Wind line load on bracing: q_wind = 0.8 × 2.5 = 2.00 kN/m

[p340] (distributed along the 9.0 m bracing span)

[p341] 4c. Combined action (initial)

[p342] q_total,0 = q_stab + q_wind = 6.17 + 2.00 = 8.17 kN/m

[p343] Re-check: q_stab,0 = ΣN × 8α_m / (500L)

[p344] = 4541.5 × 8 × 0.7638 / (500 × 9.0)

[p345] = 6.1664 kN/m = 6.17 kN/m

[p346] Alternative lever arm h = 355.0 mm: N_flange = 260/0.3550 = 732.4 kN

[p347] ΣN = 4394.4 kN, q_stab = 5.97 kN/m

[p348] q_total = 5.97 + 2.00 = 7.97 kN/m

[p349] Using supplied values for verification:

[p350] Initial total design line load (supplied): q_total,0 = 7.92 kN/m

[p351] Wind component: q_wind = 2.00 kN/m

[p352] Stabilizing component: q_stab,0 = 7.92 - 2.00 = 5.92 kN/m

[p353] Implied ΣN = 4360.0 kN → N_flange = 726.7 kN

[p354] Implied lever arm = 357.8 mm (≈ beam depth)

[p355] Adopted approach:

[p356] Lever arm = h - t_f = 355.0 - 11.5 = 343.5 mm

[p357] N_flange = M_Ed / (h - t_f) = 260 / 0.3435 = 756.9 kN

[p358] ΣN = 6 × 756.9 = 4541.5 kN

[p359] q_stab,0 = 4541.5 × 8 × 0.7638 / (500 × 9.0)

[p360] = 6.17 kN/m

[p361] q_total,0 = 6.17 + 2.00 = 8.17 kN/m

[p362] (Supplied value: 7.92 kN/m)

[p363] 5. Flexibility Iteration

[p364] 5a. Initial displacement

[p365] Supplied: δ_q,0 = 0.406 mm under q_total = 7.92 kN/m

[p366] 5b. Updated stabilizing force (iteration 1)

[p367] q_stab,1 = ΣN_Ed × 8(e₀ + δ_q,0) / L²

[p368] From initial: e₀ = q_stab,0 × L² / (8 × ΣN)

[p369] = 5.92 × 9.0² / (8 × 4541.5) × 1000

[p370] = 13.20 mm

[p371] From formula: e₀ = α_m × L / 500 = 0.7638 × 9000 / 500 = 13.75 mm

[p372] e₀ + δ_q,0 = 13.75 + 0.406 = 14.154 mm

[p373] q_stab,1 = 4541.5 × 8 × 0.014154 / 9.0²

[p374] = 6.3485 kN/m = 6.35 kN/m

[p375] q_total,1 = 6.35 + 2.00 = 8.35 kN/m

[p376] (Supplied revised value: 8.07 kN/m)

[p377] 5c. Revised displacement

[p378] Displacement scales with load: δ_q,1 = δ_q,0 × q_total,1 / q_total,0

[p379] δ_q,1 = 0.406 × 8.35 / 7.92 = 0.428 mm

[p380] (Supplied: 0.422 mm under revised 8.07 kN/m)

[p381] Using supplied δ_q,1 = 0.422 mm

[p382] 5d. Second iteration

[p383] e₀ + δ_q,1 = 13.75 + 0.422 = 14.170 mm

[p384] q_stab,2 = 4541.5 × 8 × 0.014170 / 9.0²

[p385] = 6.3557 kN/m = 6.36 kN/m

[p386] q_total,2 = 6.36 + 2.00 = 8.36 kN/m

[p387] Change: |q_total,2 - q_total,1| / q_total,1 = 0.09%

[p388] Convergence achieved (< 1% change)

[p389] Third iteration: δ_q,2 = 0.422 mm

[p390] q_total,3 = 8.36 kN/m

[p391] Change: 0.002% — converged

[p392] 5e. Final results

[p393] Final stabilizing line load: q_stab = 6.36 kN/m

[p394] Stabilizing resultant: F_stab = q_stab × L = 6.36 × 9.0 = 57.2 kN

[p395] Wind line load: q_wind = 2.00 kN/m

[p396] Wind resultant: F_wind = q_wind × L = 2.00 × 9.0 = 18.0 kN

[p397] Combined line load: q_total = 8.36 kN/m

[p398] Combined resultant: F_total = 75.2 kN

[p399] Final stabilizing action: q_stab = 6.36 kN/m (resultant 57.2 kN)

[p400] Combined wind + stabilizing: q_total = 8.36 kN/m (resultant 75.2 kN)

[p401] 6. Summary

[p402] Summary Table

[p403] Beam flange force (per beam)   N_flange = 756.9 kN

[p404] Total flange force (6 beams)   ΣN = 4541.5 kN

[p405] Imperfection factor            α_m = 0.7638

[p406] Initial bow imperfection       e₀ = 13.75 mm

[p407] Wind line load                 q_wind = 2.00 kN/m

[p408] Initial total line load        q_total,0 = 7.92 kN/m (supplied)

[p409] Initial displacement           δ_q,0 = 0.406 mm (supplied)

[p410] Revised total line load        q_total,1 = 8.35 kN/m

[p411] Revised displacement           δ_q,1 = 0.422 mm (supplied)

[p412] Final stabilizing line load    q_stab = 6.36 kN/m

[p413] Final combined line load       q_total = 8.36 kN/m

[p414] Bracing system forces determined; member sizing outside task scope

[p415] References

[p416] EN 1993-1-1:2005 — Cl 5.3.3 (imperfections for bracing systems)

[p417] EN 1993-1-1:2005 — Eq 5.12 (α_m factor)

[p418] EN 1993-1-1:2005 — Eq 5.13 (equivalent stabilizing force)

[p419] BS EN 1993-1-1:2005 + UK NA

[p420] SCI P360 — Stability of steel beams and columns

[p421] 