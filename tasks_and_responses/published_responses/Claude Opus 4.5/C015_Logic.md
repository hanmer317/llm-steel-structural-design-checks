[p588] Task 30 — C015: Column in Simple Construction (N + Nominal M)

[p589] 

[p590] Verification Route

[p591] Verify a column between levels 1 and 2 in a simple-construction braced frame. 203 × 203 × 46 UKC in S275. The column is continuous past level 2 with beams connected by flexible end plates. Checks: design load, nominal moments from beam eccentricity, cross-section classification, combined compression and bending interaction (Clause 6.3.3).

[p592] 

[p593] Design Data

[p594] Parameter

[p595] Value

[p596] Section

[p597] 203 × 203 × 46 UKC, S275

[p598] Level 1–2 height

[p599] 5000 mm

[p600] Level 2–3 height

[p601] 3000 mm

[p602] Beam 1 reaction F_1,d

[p603] 37 kN

[p604] Beam 2 reaction F_2,d

[p605] 147 kN

[p606] Beam 3 reaction F_3,d

[p607] 28 kN

[p608] N_2-3,Ed (from above)

[p609] 377 kN

[p610] Base condition

[p611] Nominally pinned

[p612] 

[p613] Section Properties — 203 × 203 × 46 UKC

[p614] Property

[p615] Value

[p616] h

[p617] 203.2 mm

[p618] b

[p619] 203.6 mm

[p620] t_w

[p621] 7.2 mm

[p622] t_f

[p623] 11.0 mm

[p624] r

[p625] 10.2 mm

[p626] A

[p627] 58.7 cm² = 5870 mm²

[p628] I_y

[p629] 4570 cm⁴

[p630] I_z

[p631] 1550 cm⁴

[p632] i_y

[p633] 8.82 cm = 88.2 mm

[p634] i_z

[p635] 5.13 cm = 51.3 mm

[p636] W_pl,y

[p637] 497 cm³

[p638] W_pl,z

[p639] 231 cm³

[p640] I_T

[p641] 22.2 cm⁴

[p642] I_w

[p643] 0.0535 dm⁶

[p644] S275 (t_f = 11.0 mm ≤ 16 mm): f_y = 275 N/mm².

[p645] 

[p646] Step 1: Design Axial Force at Level 1–2

[p647] N_Ed = N_2-3 + F_1 + F_2 + F_3 + self-weight

[p648]      = 377 + 37 + 147 + 28 + (0.46 × 5.0)

[p649]      = 377 + 212 + 2.3 = 591.3 kN

[p650] 

[p651] Step 2: Nominal Moments (Simple Construction)

[p652] In simple construction (SCI P397 / BS EN 1993-1-1), beam reactions are applied at an eccentricity from the column face. For flexible end plates, the eccentricity is taken as 100 mm from the column face, or h/2, whichever is greater.

[p653] 

[p654] About major axis (y-y):

[p655] Beams 1 and 3 connect to the web (opposite sides). Their eccentricity acts about y-y.

[p656] e_y = h/2 = 203.2/2 = 101.6 mm (> 100 mm)

[p657] 

[p658] Net moment (reactions on opposite sides of web):

[p659] M_y = (F_1 - F_3) × e_y = (37 - 28) × 0.1016 = 0.91 kNm

[p660] 

[p661] About minor axis (z-z):

[p662] Beam 2 connects to one flange face. Eccentricity acts about z-z.

[p663] For beam to flange: e_z = t_w/2 + 100 mm = 3.6 + 100 = 103.6 mm

[p664] (or e_z = b/2 if section assumed symmetric about web)

[p665] 

[p666] Taking e_z = 100 mm (minimum for end plate to column face):

[p667] M_z = F_2 × e_z = 147 × 0.100 = 14.7 kNm

[p668] 

[p669] Distribution: Moments distributed to column lengths above and below Level 2 in proportion to stiffness (I/L). Same section above and below:

[p670] Stiffness below: I/L_below = I/5000

[p671] Stiffness above: I/L_above = I/3000

[p672] 

[p673] Proportion to Level 1-2 segment:

[p674] r = (I/5000)/((I/5000)+(I/3000))

[p675]   = (1/5000)/((1/5000)+(1/3000))

[p676]   = 0.0002/(0.0002+0.000333) = 0.375

[p677] 

[p678] M_y,Ed (Level 1-2) = 0.375 × 0.91 = 0.34 kNm

[p679] M_z,Ed (Level 1-2) = 0.375 × 14.7 = 5.51 kNm

[p680] 

[p681] Step 3: Cross-Section Classification

[p682] ε = √(235/275) = 0.924

[p683] 

[p684] Flange: c_f/t_f = (203.6/2-7.2/2-10.2)/11.0

[p685] = (101.8-3.6-10.2)/11 = 88.0/11.0 = 8.00

[p686] Class 1: 9ε = 8.32;  8.00 < 8.32 → Class 1

[p687] 

[p688] Web (mostly axial): c_w/t_w = (203.2-2×11-2×10.2)/7.2

[p689] = 160.8/7.2 = 22.3

[p690] Class 1 (comp): 33ε = 30.5;  22.3 < 30.5 → Class 1

[p691] 

[p692] Classification: Class 1  ✓

[p693] 

[p694] Step 4: Flexural Buckling (Clause 6.3.1)

[p695] L_cr = 5000 mm (level 1-2, laterally restrained at floors)

[p696] 

[p697] λ_1 = 93.9ε = 93.9 × 0.924 = 86.76

[p698] 

[p699] λ̄_y = (5000/88.2)/86.76 = 56.7/86.76 = 0.653

[p700] λ̄_z = (5000/51.3)/86.76 = 97.5/86.76 = 1.123

[p701] h/b = 203.2/203.6 ≈ 1.0 ≤ 1.2, t_f ≤ 100:

[p702] y-y: curve b (α = 0.34);  z-z: curve c (α = 0.49)

[p703] 

[p704] About y-y:

[p705] Φ_y = 0.5[1 + 0.34(0.653-0.2) + 0.653²]

[p706]    = 0.5[1 + 0.154 + 0.426] = 0.790

[p707] χ_y = 1/(0.790 + √(0.790²-0.653²))

[p708]    = 1/(0.790 + 0.444) = 0.810

[p709] 

[p710] About z-z:

[p711] Φ_z = 0.5[1 + 0.49(1.123-0.2) + 1.123²]

[p712]    = 0.5[1 + 0.452 + 1.261] = 1.357

[p713] χ_z = 1/(1.357 + √(1.357²-1.123²))

[p714]    = 1/(1.357 + √(1.841-1.261))

[p715]    = 1/(1.357 + 0.761) = 0.472

[p716] 

[p717] Step 5: Interaction Check (Clause 6.3.3)

[p718] N_Rk = A × f_y = 5870 × 275/10³ = 1614 kN

[p719] M_y,Rk = 497×10³ × 275/10⁶ = 136.7 kNm

[p720] M_z,Rk = 231×10³ × 275/10⁶ = 63.5 kNm

[p721] 

[p722] Eq 6.61: N/(χ_y N_Rk/γ) + k_yy M_y/(M_yRk/γ) + k_yz M_z/(M_zRk/γ)

[p723] 

[p724] k_yy: C_my = 0.9 (pinned base, moment at one end)

[p725] k_yy ≈ 0.9(1 + 0.6×0.653×591.3/1307) = 0.9×1.177 = 1.059

[p726] (capped at 0.9(1+0.8×591.3/1307) = 0.9×1.362 = 1.226)

[p727] 

[p728] k_yz ≈ 0.6 k_zz

[p729] k_zz ≈ 0.9(1 + 0.6×1.123×591.3/762.2) = 0.9×1.522 = 1.370

[p730] (capped at 0.9(1+0.8×591.3/762.2) = 0.9×1.621 = 1.459)

[p731] k_yz = 0.6 × 1.370 = 0.822

[p732] 

[p733] Eq 6.61 = 591.3/1307 + 1.059×0.34/136.7 + 0.822×5.51/63.5

[p734]        = 0.452 + 0.003 + 0.071 = 0.526  ✓

[p735] 

[p736] Eq 6.62 = 591.3/762.2 + 0.6×1.059×0.34/136.7 + 1.370×5.51/63.5

[p737]        = 0.776 + 0.002 + 0.119 = 0.897  ✓

[p738] 

[p739] Summary

[p740] Check

[p741] Unity

[p742] Status

[p743] Cross-section N

[p744] 591.3/1614 = 0.366

[p745] OK

[p746] Buckling y-y

[p747] 591.3/1307 = 0.452

[p748] OK

[p749] Buckling z-z

[p750] 591.3/762.2 = 0.776

[p751] OK

[p752] Interaction Eq 6.61

[p753] 0.526

[p754] OK

[p755] Interaction Eq 6.62

[p756] 0.897

[p757] OK

[p758] 

[p759] Conclusion

[p760] The 203 × 203 × 46 UKC column is ADEQUATE.

[p761] Governing check: Eq 6.62 at 0.897 utilisation. The high z-z slenderness (λ̄_z = 1.123) over the 5000 mm storey height drives the design, with χ_z = 0.472 reducing the axial buckling capacity substantially. The nominal moments from beam eccentricities are small but the minor-axis moment from Beam 2 (14.7 kNm, distributed as 5.51 kNm to this segment) adds measurable demand through the k_zz amplifier.