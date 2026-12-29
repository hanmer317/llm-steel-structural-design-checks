[p348] Task 8 — C028: RHS Bolted End Plate Splice

[p349] 

[p350] Verification Route

[p351] Bolted end plate splice for RHS in tension, checked to BS EN 1993-1-8. The connection is verified for: (1) bolt tension with prying via equivalent T-stub model (Clause 6.2.4); (2) fillet weld resistance (Clause 4.5.3.3); (3) end plate bending (T-stub Modes 1, 2 and 3); (4) punching shear; (5) member tension capacity.

[p352] 

[p353] Design Data

[p354] Parameter

[p355] Value

[p356] RHS member

[p357] 200 × 100 × 8.0, S355

[p358] Tension force

[p359] N_Ed = 800 kN

[p360] End plates

[p361] 280 × 310 × 25 mm, S275

[p362] Bolts

[p363] 6 × M24, Grade 8.8

[p364] Bolt layout

[p365] 2 lines × 3 rows

[p366] Weld

[p367] 12 mm fillet weld (all round)

[p368] e_1 (RHS to bolt)

[p369] 55 mm

[p370] e_2 (bolt to plate edge)

[p371] 50 mm

[p372] e_3 (top/bottom edge)

[p373] 50 mm

[p374] p (bolt pitch)

[p375] 90 mm

[p376] 

[p377] Section and Material Properties

[p378] 200 × 100 × 8.0 RHS (S355, hot-finished to BS EN 10210):

[p379] A = 44.8 cm² = 4480 mm²

[p380] f_y = 355 N/mm²,  f_u = 470 N/mm²  (t ≤ 16 mm)

[p381] 

[p382] End plate S275 (t = 25 mm, 16 < t ≤ 40 mm):

[p383] f_y = 265 N/mm²,  f_u = 410 N/mm²

[p384] 

[p385] M24 Grade 8.8: f_ub = 800 N/mm², A_s = 353 mm², d_0 = 26 mm.

[p386] 

[p387] Geometry

[p388] Plate height h_p = 280 mm: e_3 + p + p + e_3 = 50 + 90 + 90 + 50 = 280 mm ✓

[p389] Plate width b_p = 310 mm: RHS width/2 + e_1 + e_2 = 50 + 55 + 50 = 155 mm per side → 2 × 155 = 310 mm ✓

[p390] Two bolt lines (one each side of RHS narrow face), 3 bolts per line. Each bolt line carries half the applied tension.

[p391] Force per bolt line = N_Ed / 2 = 800 / 2 = 400 kN

[p392] Force per bolt = N_Ed / 6 = 133.3 kN

[p393] 

[p394] Check 1: Bolt Tension Resistance

[p395] BS EN 1993-1-8, Table 3.4:

[p396] F_t,Rd = k_2 × f_ub × A_s / γ_M2

[p397]       = 0.9 × 800 × 353 / 1.25

[p398]       = 203.3 kN per bolt

[p399] 

[p400] Force per bolt = 800/6 = 133.3 kN

[p401] Unity = 133.3 / 203.3 = 0.656  ✓

[p402] 

[p403] Check 2: End Plate Bending — Equivalent T-Stub

[p404] The end plate is modelled as an equivalent T-stub per BS EN 1993-1-8, Clause 6.2.4. The T-stub flange is the end plate; the T-stub web is the RHS face connected by the weld.

[p405] 

[p406] T-stub geometry:

[p407] Weld throat: a = 0.7 × 12 = 8.4 mm

[p408] m = e_1 - 0.8a√2 = 55 - 0.8 × 8.4 × 1.414

[p409]   = 55 - 9.5 = 45.5 mm

[p410] 

[p411] n = min(e_2, 1.25m) = min(50, 56.9) = 50 mm

[p412] 

[p413] Effective lengths per bolt line (3 bolt rows):

[p414] Non-circular pattern (group):

[p415] End rows: l_eff = 0.5p + e_3 = 0.5×90 + 50 = 95 mm  (each)

[p416] Inner row: l_eff = p = 90 mm

[p417] Σl_eff,nc = 2×95 + 90 = 280 mm

[p418] Circular pattern (individual, summed for group):

[p419] Each end row: l_eff,cp = min(2πm, πm + e_3)

[p420]             = min(286, 192.9) = 192.9 mm

[p421] Inner row: l_eff,cp = min(2πm, 2p) = min(286, 180) = 180 mm

[p422] Group: Σl_eff,cp = 2e_3 + (n-1)p = 2×50 + 2×90 = 280 mm

[p423] Governing: Σl_eff = min(280, 280) = 280 mm

[p424] 

[p425] Mode 1 — Complete flange yielding (per bolt line):

[p426] M_pl,1 = 0.25 × Σl_eff × t_p² × f_y / γ_M0

[p427]       = 0.25 × 280 × 25² × 265 / 1.0

[p428]       = 0.25 × 280 × 625 × 265

[p429]       = 11,594 kN·mm

[p430] 

[p431] F_T,1,Rd = 4 M_pl,1 / m = 4 × 11594 / 45.5

[p432]         = 1019 kN

[p433] 

[p434] Mode 2 — Bolt failure with flange yielding:

[p435] ΣF_t,Rd = 3 × 203.3 = 609.9 kN

[p436] 

[p437] F_T,2,Rd = (2 M_pl,2 + n × ΣF_t,Rd) / (m + n)

[p438]         = (2 × 11594 + 50 × 609.9) / (45.5 + 50)

[p439]         = (23188 + 30495) / 95.5

[p440]         = 53683 / 95.5 = 562.1 kN

[p441] 

[p442] Mode 3 — Bolt failure:

[p443] F_T,3,Rd = ΣF_t,Rd = 3 × 203.3 = 609.9 kN

[p444] 

[p445] Governing resistance per bolt line:

[p446] F_T,Rd = min(1019, 562.1, 609.9) = 562.1 kN  (Mode 2 governs)

[p447] 

[p448] Two bolt lines: 2 × 562.1 = 1124.2 kN

[p449] Unity = N_Ed / F_T,Rd = 800 / 1124.2 = 0.712  ✓

[p450] 

[p451] Check 3: Punching Shear

[p452] BS EN 1993-1-8, Table 3.4:

[p453] d_m ≈ (s + e)/2 = (36.9 + 41.6)/2 = 39.3 mm

[p454]   (M24: s = 36 mm across flats, e = 41.6 across corners)

[p455] 

[p456] B_p,Rd = 0.6 × π × d_m × t_p × f_u / γ_M2

[p457]       = 0.6 × π × 39.3 × 25 × 410 / 1.25

[p458]       = 611.8 kN per bolt

[p459] 

[p460] Force per bolt = 133.3 kN

[p461] Unity = 133.3 / 611.8 = 0.218  ✓

[p462] 

[p463] Check 4: Fillet Weld Resistance

[p464] 12 mm fillet weld around RHS perimeter. Simplified method per BS EN 1993-1-8, Clause 4.5.3.3.

[p465] Connecting S355 RHS to S275 plate — use weaker grade for weld design.

[p466] Throat: a = 0.7 × 12 = 8.4 mm

[p467] β_w = 0.85  (S275, Table 4.1)

[p468] 

[p469] f_vw,d = f_u / (√3 × β_w × γ_M2)

[p470]       = 410 / (√3 × 0.85 × 1.25)

[p471]       = 410 / 1.840 = 222.8 N/mm²

[p472] 

[p473] Weld length = perimeter = 2(200 + 100) = 600 mm

[p474] 

[p475] F_w,Rd = f_vw,d × a × L

[p476]       = 222.8 × 8.4 × 600 / 10³ = 1122.9 kN

[p477] 

[p478] Unity = 800 / 1122.9 = 0.712  ✓

[p479] 

[p480] Check 5: RHS Member Tension Capacity

[p481] BS EN 1993-1-1, Clause 6.2.3:

[p482] N_pl,Rd = A × f_y / γ_M0 = 4480 × 355 / 1.0 × 10⁻³

[p483]        = 1590.4 kN

[p484] Unity = 800 / 1590.4 = 0.503  ✓

[p485] 

[p486] N_u,Rd = 0.9 × A_net × f_u / γ_M2 (A_net = A, no holes in RHS)

[p487]       = 0.9 × 4480 × 470 / 1.25 × 10⁻³

[p488]       = 1515.5 kN

[p489] Unity = 800 / 1515.5 = 0.528  ✓

[p490] 

[p491] Summary of Results

[p492] Check

[p493] Resistance

[p494] Applied

[p495] Unity

[p496] Bolt tension (per bolt)

[p497] 203.3 kN

[p498] 133.3 kN

[p499] 0.656

[p500] T-stub Mode 1 (per line)

[p501] 1019 kN

[p502] 400 kN

[p503] 0.393

[p504] T-stub Mode 2 (per line)

[p505] 562.1 kN

[p506] 400 kN

[p507] 0.712

[p508] T-stub Mode 3 (per line)

[p509] 609.9 kN

[p510] 400 kN

[p511] 0.656

[p512] Punching shear (per bolt)

[p513] 611.8 kN

[p514] 133.3 kN

[p515] 0.218

[p516] Fillet weld

[p517] 1122.9 kN

[p518] 800 kN

[p519] 0.712

[p520] RHS tension (gross)

[p521] 1590.4 kN

[p522] 800 kN

[p523] 0.503

[p524] RHS tension (net)

[p525] 1515.5 kN

[p526] 800 kN

[p527] 0.528

[p528] 

[p529] Conclusion

[p530] The RHS bolted end plate splice is ADEQUATE for 800 kN tension.

[p531] The governing checks are the T-stub Mode 2 (bolt failure with plate yielding) and the fillet weld, both at 0.712 utilisation. All bolt, plate, and weld capacities are satisfactory.

[p532] 