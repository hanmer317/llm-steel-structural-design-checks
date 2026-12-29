[p691] Task 10 — C030: Column Base Design

[p692] 

[p693] Verification Route

[p694] Column base in compression with shear, checked to BS EN 1993-1-8, Clause 6.2.5 and SCI P398. The base plate is verified using the effective area method: the bearing strength f_jd is established from the concrete and grout properties; the maximum cantilever c of the plate is derived from f_jd and the plate thickness; the effective bearing area is calculated and compared with the required bearing area. Welds and holding-down bolts are also checked.

[p695] 

[p696] Design Data

[p697] Parameter

[p698] Value

[p699] Column

[p700] 305 × 305 × 137 UKC, S355

[p701] Base plate

[p702] 600 × 600 × 50 mm, S275

[p703] N_Ed

[p704] 4300 kN (compression)

[p705] V_Ed

[p706] 100 kN (horizontal)

[p707] HD bolts

[p708] 4 × M24, Grade 8.8

[p709] Welds

[p710] 8 mm fillet, 100 mm web weld

[p711] f_ck

[p712] 30 N/mm²

[p713] α (concentration factor)

[p714] 1.5

[p715] β_j (joint factor)

[p716] 2/3

[p717] 

[p718] Section Properties — 305 × 305 × 137 UKC

[p719] Property

[p720] Value

[p721] h

[p722] 320.5 mm

[p723] b

[p724] 309.2 mm

[p725] t_w

[p726] 13.8 mm

[p727] t_f

[p728] 21.7 mm

[p729] r

[p730] 15.2 mm

[p731] A

[p732] 174 cm²

[p733] d (web depth)

[p734] h - 2t_f - 2r = 246.7 mm

[p735] 

[p736] Material: S355 (t ≤ 40 mm): f_y = 345 N/mm², f_u = 470 N/mm².

[p737] Base plate S275 (40 < t ≤ 63 mm): f_y = 255 N/mm², f_u = 410 N/mm².

[p738] 

[p739] Check 1: Design Bearing Strength of Concrete

[p740] BS EN 1993-1-8, Clause 6.2.5:

[p741] f_cd = f_ck / γ_c = 30 / 1.5 = 20.0 N/mm²

[p742]   (BS EN 1992-1-1; for base plate bearing, SCI P398

[p743]    uses f_cd = f_ck/γ_c without the 0.85 reduction)

[p744] 

[p745] f_jd = β_j × α × f_cd

[p746]     = (2/3) × 1.5 × 20.0

[p747]     = 20.0 N/mm²

[p748] 

[p749] Check 2: Effective Area of Base Plate

[p750] The effective bearing area is the area within a distance c of the column steel profile, where c is the maximum cantilever the plate can span at the design bearing pressure:

[p751] c = t_p × √(f_y / (3 × f_jd × γ_M0))

[p752]   = 50 × √(255 / (3 × 20 × 1.0))

[p753]   = 50 × √4.25

[p754]   = 50 × 2.062 = 103.1 mm

[p755] 

[p756] Check plate extent:

[p757] Plate beyond flange (width): (600 - 309.2)/2 = 145.4 mm > c  ✓

[p758] Plate beyond flange (depth): (600 - 320.5)/2 = 139.8 mm > c  ✓

[p759] 

[p760] Check re-entrant dimensions:

[p761] (b - t_w)/2 = (309.2 - 13.8)/2 = 147.7 mm > c = 103.1  ✓

[p762] (h - 2t_f)/2 = (320.5 - 43.4)/2 = 138.6 mm > c = 103.1  ✓

[p763] Re-entrant notches remain (effective area does not fill the full plate rectangle).

[p764] 

[p765] Effective area calculation:

[p766] The effective area is the column profile expanded by c, minus the two re-entrant notches:

[p767] A_eff = (b + 2c)(h + 2c) - 2 × [(b - t_w)/2 - c] × [(h - 2t_f) - 2c]

[p768] 

[p769]      = (309.2 + 206.2)(320.5 + 206.2)

[p770]        - 2 × (147.7 - 103.1)(277.1 - 206.2)

[p771] 

[p772]      = 515.4 × 526.7 - 2 × 44.6 × 70.9

[p773] 

[p774]      = 271,461 - 6,324 = 265,137 mm²

[p775] 

[p776] Check: A_eff = 265,137 mm² < plate area = 360,000 mm² ✓

[p777] 

[p778] Check 3: Bearing Resistance

[p779] N_Rd = A_eff × f_jd = 265,137 × 20 / 10³

[p780]     = 5302.7 kN

[p781] 

[p782] Unity = N_Ed / N_Rd = 4300 / 5302.7 = 0.811  ✓

[p783] 

[p784] Check 4: Base Plate Bending (Implicit in Effective Area Method)

[p785] The effective area method inherently verifies the plate thickness. The cantilever c is derived such that the plate bending moment at the column face equals the plate moment resistance:

[p786] f_jd × c²/2  ≤  t_p² × f_y / (4 × γ_M0)

[p787] 20 × 103.1²/2 ≤ 50² × 255 / (4 × 1.0)

[p788] 106,248        ≤ 159,375   ✓

[p789] Since A_eff × f_jd (5302.7 kN) ≥ N_Ed (4300 kN), the actual bearing pressure is less than f_jd, and the plate is adequate.

[p790] 

[p791] Check 5: Weld Resistance

[p792] 8 mm fillet welds. Simplified method per BS EN 1993-1-8, Clause 4.5.3.3.

[p793] Weld configuration:

[p794] Flange welds (both flanges, inside + outside): 4 × b = 4 × 309.2

[p795]   = 1236.8 mm

[p796] Web welds (100 mm each side): 2 × 100 = 200 mm

[p797] Total weld length L = 1236.8 + 200 = 1436.8 mm

[p798] 

[p799] For direct bearing, the welds transfer the column to the base plate. The primary demand is shear transfer:

[p800] Throat: a = 0.7 × 8 = 5.6 mm

[p801] β_w = 0.85  (S275 plate governs, Table 4.1)

[p802] 

[p803] f_vw,d = f_u / (√3 × β_w × γ_M2)

[p804]       = 410 / (√3 × 0.85 × 1.25)

[p805]       = 410 / 1.840 = 222.8 N/mm²

[p806] 

[p807] F_w,Rd = f_vw,d × a × L

[p808]       = 222.8 × 5.6 × 1436.8 / 10³

[p809]       = 1793.0 kN

[p810] 

[p811] Shear: Unity = V_Ed / F_w,Rd = 100 / 1793.0 = 0.056  ✓

[p812] Note: In a bearing base, the compression is transferred by direct bearing through the plate, not through the welds. The welds primarily resist shear and provide connection integrity.

[p813] 

[p814] Check 6: Holding-Down Bolts — Shear

[p815] Under pure compression, the holding-down bolts resist horizontal shear and provide positional restraint. BS EN 1993-1-8, Table 3.4:

[p816] F_v,Rd = α_v × f_ub × A_s / γ_M2

[p817]       = 0.6 × 800 × 353 / 1.25

[p818]       = 135.6 kN per bolt

[p819] 

[p820] Shear per bolt = V_Ed / 4 = 100/4 = 25.0 kN

[p821] Unity = 25.0 / 135.6 = 0.184  ✓

[p822] 

[p823] Alternatively, shear by friction:

[p824] F_friction = μ × N_Ed = 0.3 × 4300 = 1290 kN >> V_Ed = 100 kN  ✓

[p825] 

[p826] Summary of Results

[p827] Check

[p828] Resistance

[p829] Applied

[p830] Unity

[p831] Bearing strength (f_jd)

[p832] 20.0 N/mm²

[p833] —

[p834] —

[p835] Effective area (A_eff)

[p836] 265,137 mm²

[p837] —

[p838] —

[p839] Bearing capacity

[p840] 5302.7 kN

[p841] 4300 kN

[p842] 0.811

[p843] Base plate bending

[p844] 159,375 N·mm/mm

[p845] 106,248 N·mm/mm

[p846] 0.667

[p847] Weld (shear)

[p848] 1793.0 kN

[p849] 100 kN

[p850] 0.056

[p851] HD bolt shear (per bolt)

[p852] 135.6 kN

[p853] 25.0 kN

[p854] 0.184

[p855] Friction (shear)

[p856] 1290 kN

[p857] 100 kN

[p858] 0.078

[p859] 

[p860] Conclusion

[p861] The column base is ADEQUATE for the given design forces.

[p862] The governing check is the bearing resistance at 0.811 utilisation (A_eff × f_jd = 5302.7 kN > N_Ed = 4300 kN). The 50 mm thick base plate is sufficient (effective cantilever c = 103.1 mm). Shear is comfortably resisted by both the welds (0.056) and holding-down bolts (0.184), with friction alone providing ample capacity (1290 kN vs 100 kN).