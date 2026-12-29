[p533] Task 9 — C029: CHS Bolted End Plate Splice

[p534] 

[p535] Verification Route

[p536] Bolted end plate splice for CHS in tension, checked to BS EN 1993-1-8. Verification follows the equivalent T-stub model adapted for a circular bolt pattern (Clause 6.2.4). Checks: bolt tension, end plate bending (T-stub modes), fillet weld, punching shear, and member tension capacity.

[p537] 

[p538] Design Data

[p539] Parameter

[p540] Value

[p541] CHS member

[p542] 273 × 6.3, S355

[p543] Tension force

[p544] N_Ed = 750 kN

[p545] End plates

[p546] t_p = 20 mm, OD = 480 mm, S275

[p547] Bolts

[p548] 8 × M24, Grade 8.8

[p549] Bolt arrangement

[p550] Equally spaced around CHS

[p551] Weld

[p552] 10 mm fillet weld (all round)

[p553] e_1 (CHS face to bolt)

[p554] 53.5 mm

[p555] e_2 (bolt to plate edge)

[p556] 50 mm

[p557] 

[p558] Section and Material Properties

[p559] 273 × 6.3 CHS (S355, hot-finished to BS EN 10210):

[p560] A = π(d - t)t = π(273 - 6.3)(6.3) = 5277 mm² ≈ 52.8 cm²

[p561] f_y = 355 N/mm²,  f_u = 470 N/mm²

[p562] 

[p563] End plate S275 (t = 20 mm, 16 < t ≤ 40 mm):

[p564] f_y = 265 N/mm²,  f_u = 410 N/mm²

[p565] 

[p566] M24 Gr 8.8: f_ub = 800 N/mm², A_s = 353 mm², d_0 = 26 mm.

[p567] 

[p568] Geometry

[p569] Bolt circle diameter = d + 2e_1 = 273 + 2×53.5 = 380 mm

[p570] Plate OD = 480 mm; e_2 = 480/2 - 380/2 = 50 mm  ✓

[p571] Circumferential bolt spacing = π × 380 / 8 = 149.2 mm

[p572] Force per bolt = 750 / 8 = 93.75 kN

[p573] 

[p574] Check 1: Bolt Tension Resistance

[p575] BS EN 1993-1-8, Table 3.4:

[p576] F_t,Rd = 0.9 × f_ub × A_s / γ_M2

[p577]       = 0.9 × 800 × 353 / 1.25 = 203.3 kN

[p578] 

[p579] Unity = 93.75 / 203.3 = 0.461  ✓

[p580] 

[p581] Check 2: End Plate Bending — Equivalent T-Stub

[p582] For a CHS with circularly arranged bolts, each bolt is modelled as an individual T-stub segment with effective length governed by the circumferential pitch.

[p583] 

[p584] T-stub geometry per bolt:

[p585] Weld throat: a = 0.7 × 10 = 7.0 mm

[p586] m = e_1 - 0.8a√2 = 53.5 - 0.8 × 7.0 × 1.414

[p587]   = 53.5 - 7.9 = 45.6 mm

[p588] 

[p589] n = min(e_2, 1.25m) = min(50, 57.0) = 50 mm

[p590] 

[p591] Effective length per bolt (individual T-stub):

[p592] l_eff = min(2πm, circumferential pitch)

[p593]      = min(2π × 45.6, 149.2)

[p594]      = min(286.5, 149.2) = 149.2 mm

[p595] 

[p596] Mode 1 — Complete flange yielding (per bolt):

[p597] M_pl,1 = 0.25 × l_eff × t_p² × f_y / γ_M0

[p598]       = 0.25 × 149.2 × 20² × 265 / 1.0

[p599]       = 0.25 × 149.2 × 400 × 265

[p600]       = 3,953.8 kN·mm

[p601] 

[p602] F_T,1,Rd = 4 M_pl,1 / m = 4 × 3953.8 / 45.6

[p603]         = 346.8 kN per bolt

[p604] 

[p605] Mode 2 — Bolt failure with flange yielding:

[p606] F_T,2,Rd = (2 M_pl,2 + n × F_t,Rd) / (m + n)

[p607]         = (2 × 3953.8 + 50 × 203.3) / (45.6 + 50)

[p608]         = (7907.6 + 10165) / 95.6

[p609]         = 18072.6 / 95.6 = 189.0 kN per bolt

[p610] 

[p611] Mode 3 — Bolt failure:

[p612] F_T,3,Rd = F_t,Rd = 203.3 kN per bolt

[p613] 

[p614] Governing resistance per bolt:

[p615] F_T,Rd = min(346.8, 189.0, 203.3) = 189.0 kN  (Mode 2)

[p616] 

[p617] Total: 8 × 189.0 = 1512.0 kN

[p618] Unity = 750 / 1512.0 = 0.496  ✓

[p619] 

[p620] Per bolt: Unity = 93.75 / 189.0 = 0.496  ✓

[p621] 

[p622] Check 3: Punching Shear

[p623] BS EN 1993-1-8, Table 3.4:

[p624] d_m ≈ 39.3 mm (M24)

[p625] B_p,Rd = 0.6 × π × d_m × t_p × f_u / γ_M2

[p626]       = 0.6 × π × 39.3 × 20 × 410 / 1.25

[p627]       = 489.4 kN per bolt

[p628] 

[p629] Unity = 93.75 / 489.4 = 0.192  ✓

[p630] 

[p631] Check 4: Fillet Weld Resistance

[p632] 10 mm fillet weld around CHS perimeter. Simplified method (BS EN 1993-1-8, Cl. 4.5.3.3):

[p633] Throat: a = 0.7 × 10 = 7.0 mm

[p634] β_w = 0.85  (S275 plate governs)

[p635] 

[p636] f_vw,d = f_u / (√3 × β_w × γ_M2)

[p637]       = 410 / (√3 × 0.85 × 1.25)

[p638]       = 410 / 1.840 = 222.8 N/mm²

[p639] 

[p640] Weld length = πd = π × 273 = 857.5 mm

[p641] 

[p642] F_w,Rd = f_vw,d × a × L

[p643]       = 222.8 × 7.0 × 857.5 / 10³ = 1337.1 kN

[p644] 

[p645] Unity = 750 / 1337.1 = 0.561  ✓

[p646] 

[p647] Check 5: CHS Member Tension Capacity

[p648] BS EN 1993-1-1, Clause 6.2.3:

[p649] N_pl,Rd = A × f_y / γ_M0 = 5277 × 355 / 1.0 × 10⁻³

[p650]        = 1873.3 kN

[p651] Unity = 750 / 1873.3 = 0.400  ✓

[p652] 

[p653] Summary of Results

[p654] Check

[p655] Resistance

[p656] Applied

[p657] Unity

[p658] Bolt tension (per bolt)

[p659] 203.3 kN

[p660] 93.75 kN

[p661] 0.461

[p662] T-stub Mode 1 (per bolt)

[p663] 346.8 kN

[p664] 93.75 kN

[p665] 0.270

[p666] T-stub Mode 2 (per bolt)

[p667] 189.0 kN

[p668] 93.75 kN

[p669] 0.496

[p670] T-stub Mode 3 (per bolt)

[p671] 203.3 kN

[p672] 93.75 kN

[p673] 0.461

[p674] Punching shear (per bolt)

[p675] 489.4 kN

[p676] 93.75 kN

[p677] 0.192

[p678] Fillet weld

[p679] 1337.1 kN

[p680] 750 kN

[p681] 0.561

[p682] CHS tension (gross)

[p683] 1873.3 kN

[p684] 750 kN

[p685] 0.400

[p686] 

[p687] Conclusion

[p688] The CHS bolted end plate splice is ADEQUATE for 750 kN tension.

[p689] The governing check is the T-stub Mode 2 (bolt failure with plate yielding) at 0.496 utilisation per bolt. The fillet weld utilisation is 0.561. All checks are satisfactory with comfortable margins.

[p690] 