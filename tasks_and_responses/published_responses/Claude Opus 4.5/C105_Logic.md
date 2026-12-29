[p538] Task 60 — C105: Base Plate with Moment and Compression

[p539] 

[p540] Verification Route

[p541] Verify 600 × 600 × 40 mm base plate (S275) under 305 × 305 × 137 UKC (S355). N_Ed = 1380 kN compression, M_Ed = 185 kNm. C25/30. BS EN 1993-1-8. Determine if axial force is within kern or if tension develops.

[p542] 

[p543] Design Data

[p544] Parameter

[p545] Value

[p546] Column

[p547] 305 × 305 × 137 UKC, S355

[p548] Base plate

[p549] 600 × 600 × 40 mm, S275

[p550] Concrete

[p551] C25/30

[p552] N_Ed

[p553] 1380 kN (compression)

[p554] M_Ed

[p555] 185 kNm

[p556] A_c1 = 2.25 A_c0

[p557] (enhanced bearing)

[p558] 

[p559] Column Properties — 305 × 305 × 137 UKC

[p560] h = 320.5 mm, b = 309.2 mm

[p561] t_w = 13.8 mm, t_f = 21.7 mm

[p562] 

[p563] Step 1: Bearing Strength

[p564] f_cd = 0.85 × 25/1.5 = 14.17 N/mm²

[p565] k_j = √(2.25) = 1.5

[p566] β_j = 2/3

[p567] f_jd = (2/3) × 1.5 × 14.17 = 14.17 N/mm²

[p568] 

[p569] Step 2: Eccentricity Check

[p570] e = M_Ed/N_Ed = 185/1380 = 0.1341 m = 134.1 mm

[p571] e_kern = L_plate/6 = 600/6 = 100 mm

[p572] 

[p573] e = 134.1 > e_kern = 100 mm

[p574] → Eccentricity outside kern → partial contact / possible tension

[p575] 

[p576] Step 3: Effective Width c

[p577] c = t_p × √(f_y/(3×f_jd×γ_M0))

[p578] = 40 × √(275/(3×14.17×1.0))

[p579] = 40 × √6.471 = 40 × 2.544 = 101.8 mm

[p580] 

[p581] Step 4: Compression Zone Approach

[p582] With eccentricity outside kern, use equivalent T-stub model (SCI P398 / BS EN 1993-1-8):

[p583] Compression resultant through an effective bearing zone on

[p584] one side; tension through holding-down bolts (if present).

[p585] 

[p586] However: problem states only N + M, no bolt details given.

[p587] Check if the base plate can resist by compression distribution

[p588] alone (triangular/trapezoidal bearing).

[p589] 

[p590] Effective compression zone approach:

[p591] Assume compression concentrated under the compression flange

[p592] with effective width c either side.

[p593] 

[p594] Compression flange at distance from plate centre:

[p595] z_cf = h/2 - t_f/2 = 320.5/2 - 21.7/2 = 149.4 mm

[p596] 

[p597] Effective bearing under compression flange:

[p598] A_eff,comp = b_eff × l_eff

[p599] b_eff = min(b + 2c, 600) = min(309.2+203.6, 600)

[p600]       = min(512.8, 600) = 512.8 mm

[p601] l_eff = t_f + c = 21.7 + 101.8 = 123.5 mm

[p602] (c on compression side only, plate edge may limit other side)

[p603] 

[p604] F_c,Rd = A_eff × f_jd = 512.8 × 123.5 × 14.17/10³

[p605] = 63,331 × 14.17/10³ = 897.2 kN

[p606] 

[p607] Extended compression zone

[p608] 897.2 kN < 1380 kN → compression flange alone is insufficient.

[p609] 

[p610] Include web contribution:

[p611] Web effective width = t_w + 2c = 13.8 + 203.6 = 217.4 mm

[p612] Web length (between flange zones) = h-2t_f-c = 277.1-101.8

[p613] = 175.3 mm (on compression side of centroid)

[p614] 

[p615] Actually, with the large effective width c = 101.8 mm,

[p616] flanges and web zones overlap.

[p617] 

[p618] Total effective area (full column footprint + c projection):

[p619] Same calculation as C102 but with c = 101.8 mm:

[p620] 

[p621] Check overlap: h-2t_f = 277.1, 2c = 203.6 < 277.1 → no overlap

[p622] 

[p623] A_eff = 2×(512.8×123.5) + 217.4×(277.1-203.6)

[p624] = 2×63,331 + 217.4×73.5

[p625] = 126,662 + 15,979 = 142,641 mm²

[p626] 

[p627] But we also have the full c projection below the lower flange

[p628] so: A_eff,total = 142,641 + 512.8×101.8 = 142,641 + 52,203

[p629] Total ≈ 194,844 mm²

[p630] 

[p631] This gives bearing capacity N_Rd = 194,844 × 14.17/10³ = 2761 kN

[p632] OK for N_Ed = 1380 kN.

[p633] 

[p634] Step 5: Moment Resistance Check

[p635] The moment resistance depends on whether the base plate

[p636] arrangement (with or without holding-down bolts) can develop

[p637] the required force couple.

[p638] 

[p639] Without tension bolts (compression-only):

[p640] Require N to be within the effective compression zone.

[p641] 

[p642] Triangular bearing model (no bolts in tension):

[p643] Maximum bearing length = 3×(L/2-e) = 3×(300-134.1) = 497.7 mm

[p644] Maximum bearing width ≤ 600 mm (plate width)

[p645] 

[p646] Peak bearing pressure (triangular):

[p647] σ_max = 2N/(b_eff × x) where x = bearing length

[p648] = 2×1380×10³/(600×497.7) = 2,760,000/298,620

[p649] = 9.24 N/mm² < f_jd = 14.17  ✓

[p650] 

[p651] The compression eccentricity of 134.1 mm means the resultant

[p652] is within the plate (L/2 = 300 mm), so pure compression

[p653] with triangular bearing is feasible.

[p654] 

[p655] Step 6: Plate Bending Check

[p656] Max cantilever projection c = 101.8 mm from column edge.

[p657] Peak pressure = 9.24 N/mm² (triangular model, conservative).

[p658] 

[p659] Plate moment: m = σ × c²/2 = 9.24 × 101.8²/2

[p660] = 9.24 × 5182 = 47,882 Nmm/mm

[p661] 

[p662] Plate resistance: m_Rd = t²f_y/(4γ_M0) = 40²×275/4

[p663] = 1600×275/4 = 110,000 Nmm/mm

[p664] 

[p665] Unity = 47,882/110,000 = 0.435  ✓

[p666] 

[p667] Summary

[p668] Check

[p669] Applied

[p670] Resistance

[p671] Unity

[p672] Eccentricity

[p673] 134.1 mm

[p674] L/6 = 100 mm

[p675] Outside kern

[p676] Bearing (triangular)

[p677] 9.24 N/mm²

[p678] 14.17 N/mm²

[p679] 0.652

[p680] Plate bending

[p681] 47,882

[p682] 110,000 Nmm/mm

[p683] 0.435

[p684] Bearing area check

[p685] 1380 kN

[p686] 2761 kN (full)

[p687] 0.500

[p688] 

[p689] Conclusion

[p690] The base plate is ADEQUATE under combined N = 1380 kN and M = 185 kNm.

[p691] The eccentricity of 134.1 mm exceeds the kern (100 mm), so bearing stress distribution is triangular with one edge having zero pressure. The peak bearing stress is 9.24 N/mm² (0.652 of f_jd = 14.17 N/mm²), and the 40 mm plate resists bending at unity 0.435. The compression can be carried entirely in bearing without requiring holding-down bolts in tension. The enhanced bearing factor k_j = 1.5 from the dispersion area is essential to the adequate performance.