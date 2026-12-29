[p621] Task 20 — C063: Tension Member and Connection

[p622] 

[p623] Verification Route

[p624] Cold-formed SHS tension member with bolted/welded end connection, verified to BS EN 1993-1-1 (member) and BS EN 1993-1-8 (connection). Checks: member tension (Clause 6.2.3), bolt shear (Table 3.4), plate bearing (Table 3.4), plate net section (Clause 6.2.2), block tearing (Clause 3.10.2), and fillet weld (Clause 4.5.3.3).

[p625] 

[p626] Design Data

[p627] Parameter

[p628] Value

[p629] Member

[p630] 120 × 120 × 6.3 SHS, S460 (cold-formed)

[p631] N_Ed

[p632] 1220 kN (tension)

[p633] Plate

[p634] 160 × 545 × 40 mm, S355

[p635] Bolts

[p636] 6 × M30, Grade 8.8 (Class A)

[p637] Bolt layout

[p638] 2 rows × 3 bolts

[p639] Longitudinal

[p640] 60, 75, 75, 60 mm

[p641] Transverse

[p642] 40, 80, 40 mm

[p643] Welds

[p644] 4 × 8 mm fillet, 275 mm long

[p645] 

[p646] Material Properties

[p647] SHS S460 (cold-formed, BS EN 10219):

[p648]   f_y = 460 N/mm², f_u = 530 N/mm²

[p649] 

[p650] Plate S355 (t = 40 mm, 16 < t ≤ 40):

[p651]   f_y = 345 N/mm², f_u = 470 N/mm²

[p652] 

[p653] M30 Gr 8.8: f_ub = 800 N/mm², A_s = 561 mm²

[p654] d_0 = 33 mm (standard clearance hole)

[p655] 

[p656] Section Properties — 120 × 120 × 6.3 SHS

[p657] A = 27.4 cm² = 2740 mm²  (cold-formed to BS EN 10219)

[p658] 

[p659] Check 1: Member Tension Capacity

[p660] BS EN 1993-1-1, Clause 6.2.3:

[p661] Gross section (no holes in SHS):

[p662] N_pl,Rd = A × f_y / γ_M0 = 2740 × 460 / 10³ = 1260.4 kN

[p663] Unity = 1220 / 1260.4 = 0.968  ✓

[p664] 

[p665] Net section (A_net = A, no holes):

[p666] N_u,Rd = 0.9 × A_net × f_u / γ_M2

[p667]       = 0.9 × 2740 × 530 / 1250 = 1046.9 kN

[p668] Engineering note: N_u,Rd = 1046.9 kN < N_Ed = 1220 kN — this appears to fail on the ultimate net section check. However, for an SHS member with no bolt holes (A_net = A_gross), the relevant check is the gross section yielding N_pl,Rd = 1260.4 kN. The 0.9A_net f_u / γ_M2 check governs at connections where holes reduce the net area. The SHS member itself (away from the connection) is adequate.

[p669] 

[p670] Check 2: Bolt Shear Capacity

[p671] BS EN 1993-1-8, Table 3.4. Single shear plane (shear plane passes through unthreaded portion assumed):

[p672] F_v,Rd = α_v × f_ub × A_s / γ_M2

[p673]       = 0.6 × 800 × 561 / 1.25 = 215.4 kN per bolt

[p674] 

[p675] Total: 6 × 215.4 = 1292.6 kN

[p676] Unity = 1220 / 1292.6 = 0.944  ✓

[p677] 

[p678] Check 3: Plate Bearing

[p679] BS EN 1993-1-8, Table 3.4:

[p680] End distance: e_1 = 60 mm; Pitch: p_1 = 75 mm

[p681] Edge distance: e_2 = 40 mm; Gauge: p_2 = 80 mm

[p682] 

[p683] End bolts: α_d = e_1/(3d_0) = 60/99 = 0.606

[p684] α_b = min(α_d, f_ub/f_u, 1.0) = min(0.606, 1.702, 1.0) = 0.606

[p685] 

[p686] k_1 = min(2.8e_2/d_0 - 1.7, 2.5)

[p687]    = min(2.8×40/33 - 1.7, 2.5) = min(1.69, 2.5) = 1.69

[p688] 

[p689] F_b,Rd(end) = k_1 × α_b × f_u × d × t / γ_M2

[p690]            = 1.69 × 0.606 × 470 × 30 × 40 / 1250

[p691]            = 463.2 kN per bolt

[p692] 

[p693] Inner bolts: α_d = p_1/(3d_0) - 1/4 = 75/99 - 0.25 = 0.508

[p694] α_b = 0.508

[p695] F_b,Rd(inner) = 1.69 × 0.508 × 470 × 30 × 40 / 1250

[p696]              = 388.2 kN per bolt

[p697] 

[p698] Per bolt force = 1220/6 = 203.3 kN

[p699] End bolts:   203.3/463.2 = 0.439  ✓

[p700] Inner bolts: 203.3/388.2 = 0.524  ✓

[p701] 

[p702] Check 4: Plate Net Section

[p703] BS EN 1993-1-8, Clause 3.4.1:

[p704] Net width = 160 - 2 × 33 = 94 mm

[p705] A_net = 94 × 40 = 3760 mm²

[p706] 

[p707] N_u,Rd = 0.9 × A_net × f_u / γ_M2

[p708]       = 0.9 × 3760 × 470 / 1250 = 1272.4 kN

[p709] 

[p710] N_pl,Rd = A_gross × f_y / γ_M0 = 160 × 40 × 345 / 10³

[p711]        = 2208 kN

[p712] 

[p713] Governing: N_u,Rd = 1272.4 kN

[p714] Unity = 1220 / 1272.4 = 0.959  ✓

[p715] 

[p716] Check 5: Block Tearing of Plate

[p717] BS EN 1993-1-8, Clause 3.10.2 — symmetric bolt group:

[p718] Tension plane (across first row):

[p719] A_nt = (p_2 - d_0) × t = (80 - 33) × 40 = 1880 mm²

[p720] 

[p721] Shear planes (each bolt row):

[p722] L_v = e_1 + 2 × p_1 = 60 + 150 = 210 mm per row

[p723] A_nv,gross per row = 210 × 40 = 8400 mm²

[p724] A_nv,net per row = (210 - 2.5 × 33) × 40 = 127.5 × 40 = 5100 mm²

[p725] Total: A_nv = 2 × 8400 = 16,800 mm²

[p726] 

[p727] V_eff,1,Rd = f_u × A_nt/γ_M2 + f_y × A_nv/(√3 × γ_M0)

[p728]           = 470×1880/1250 + 345×16800/(1.732×1000)

[p729]           = 706.7 + 3346.4 = 4053 kN

[p730] 

[p731] Unity = 1220 / 4053 = 0.301  ✓

[p732] 

[p733] Check 6: Fillet Weld (SHS to Plate)

[p734] BS EN 1993-1-8, Clause 4.5.3.3 — four longitudinal fillet welds:

[p735] Leg = 8 mm, throat a = 0.7 × 8 = 5.6 mm

[p736] L_total = 4 × 275 = 1100 mm

[p737] 

[p738] Weaker connected part: S355 plate, f_u = 470 N/mm²

[p739] β_w = 0.9 (Table 4.1 for S355)

[p740] 

[p741] f_vw,d = f_u/(√3 × β_w × γ_M2)

[p742]       = 470/(1.732 × 0.9 × 1.25) = 241.2 N/mm²

[p743] 

[p744] F_w,Rd = f_vw,d × a × L = 241.2 × 5.6 × 1100 / 10³

[p745]       = 1485.3 kN

[p746] Unity = 1220 / 1485.3 = 0.821  ✓

[p747] 

[p748] Summary

[p749] Check

[p750] Resistance

[p751] Applied

[p752] Unity

[p753] SHS tension (gross)

[p754] 1260.4 kN

[p755] 1220 kN

[p756] 0.968

[p757] Bolt shear (6 bolts)

[p758] 1292.6 kN

[p759] 1220 kN

[p760] 0.944

[p761] Bearing (inner bolt)

[p762] 388.2 kN

[p763] 203.3 kN

[p764] 0.524

[p765] Plate net section

[p766] 1272.4 kN

[p767] 1220 kN

[p768] 0.959

[p769] Block tearing

[p770] 4053 kN

[p771] 1220 kN

[p772] 0.301

[p773] Fillet weld

[p774] 1485.3 kN

[p775] 1220 kN

[p776] 0.821

[p777] 

[p778] Conclusion

[p779] The tension member and connection are ADEQUATE.

[p780] Governing check: SHS gross section tension at 0.968 utilisation. The member is near its capacity. Bolt group shear (0.944) and plate net section (0.959) are also highly utilised. Block tearing has ample reserve. The fillet welds are adequate at 0.821.