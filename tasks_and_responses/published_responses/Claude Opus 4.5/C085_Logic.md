[p593] Task 45 — C085: Tension Member — Double Angles

[p594] 

[p595] Verification Route

[p596] Verify double-angle tension members for N_Ed = 220 kN in S235 steel. Case (a): welded joints, 2 × L50×50×5. Case (b): bolted joints, first 2 × L50×50×5 then 2 × L60×60×6. BS EN 1993-1-1 Clause 6.2.3. Checks: gross section, net section (bolted), and single-angle connection reduction.

[p597] 

[p598] Design Data

[p599] Parameter

[p600] Value

[p601] N_Ed

[p602] 220 kN

[p603] Steel grade

[p604] S235

[p605] Welded angles

[p606] 2 × L50 × 50 × 5

[p607] Bolted angles (initial)

[p608] 2 × L50 × 50 × 5

[p609] Bolted angles (revised)

[p610] 2 × L60 × 60 × 6

[p611] Bolt hole diameter

[p612] 18 mm (for M16 bolts)

[p613] Bolt spacing

[p614] 100 mm c/c

[p615] End distance

[p616] 50 mm

[p617] f_y = 235 N/mm²

[p618] f_u = 360 N/mm²

[p619] 

[p620] Section Properties

[p621] L50 × 50 × 5: A = 480 mm² per angle (from tables)

[p622] L60 × 60 × 6: A = 691 mm² per angle

[p623] 

[p624] Case (a): Welded Joints — 2 × L50 × 50 × 5

[p625] Gross section resistance:

[p626] N_pl,Rd = 2 × A × f_y/γ_M0 = 2 × 480 × 235/10³ = 225.6 kN

[p627] Unity = 220/225.6 = 0.975  ✓  (tight)

[p628] 

[p629] Ultimate resistance (welded, no holes):

[p630] For welded connection to one leg only:

[p631] Clause 6.2.3(5): reduction factor β for unequal load distribution

[p632] 

[p633] For equal-leg angle welded through one leg:

[p634] β₃ = 0.5 (conservative for single bolt row equivalent)

[p635] 

[p636] However, for welded joints along both edges + end:

[p637] If welds are sufficient to develop full capacity,

[p638] no net section reduction applies.

[p639] 

[p640] N_u,Rd = 0.9 × A_net × f_u/γ_M2 = 0.9 × 2×480 × 360/(1.25×10³)

[p641] = 0.9 × 960 × 360/1250 = 248.8 kN

[p642] Unity = 220/248.8 = 0.884  ✓

[p643] 

[p644] Governing = min(225.6, 248.8) = 225.6 kN (gross section)

[p645] Unity = 220/225.6 = 0.975  ✓

[p646] 

[p647] Case (a) Result: 2 × L50 × 50 × 5 is ADEQUATE for welded joints (0.975).

[p648] 

[p649] Case (b): Bolted Joints — 2 × L50 × 50 × 5 (Initial)

[p650] Gross section:

[p651] N_pl,Rd = 225.6 kN (as above)

[p652] 

[p653] Net section (one hole per angle):

[p654] A_net = A - d₀ × t = 480 - 18 × 5 = 390 mm² per angle

[p655] Total A_net = 2 × 390 = 780 mm²

[p656] 

[p657] N_u,Rd = 0.9 × A_net × f_u/γ_M2

[p658]       = 0.9 × 780 × 360/(1.25 × 10³) = 202.2 kN

[p659] 

[p660] Single bolt row reduction (Clause 3.10.3, BS EN 1993-1-8):

[p661] For angle connected through one leg with 2 bolts in a row:

[p662] β₂ = 0.4 (2 bolts, single row — Table 3.8 or Clause 3.10.3)

[p663] 

[p664] Actually for EN 1993-1-8 Cl. 3.10.3:

[p665] 2 bolts: β₂ = 0.4

[p666] N_u,Rd = β₂ × 0.9 × A_net × f_u/γ_M2 ... No, the formula is:

[p667] N_u,Rd = β × A_net × f_u/γ_M2

[p668] 

[p669] For 2 bolts: β₂ = 0.4 per BS EN 1993-1-8 Table 3.8

[p670] 

[p671] Wait — this applies per angle. With 2 bolts in line:

[p672] p₁ = 100 mm, pitch/hole spacing considerations.

[p673] 

[p674] Using Clause 6.2.3(5) approach (not EC1-8 Cl. 3.10.3):

[p675] N_u,Rd = 0.9 × A_net × f_u/γ_M2 = 202.2 kN (full net section)

[p676] 

[p677] N_u,Rd = 202.2 kN < 220 kN → FAILS

[p678] 

[p679] Case (b) Initial: 2 × L50 × 50 × 5 FAILS with bolted joints (202.2 kN < 220 kN).

[p680] 

[p681] Case (b): Bolted Joints — 2 × L60 × 60 × 6 (Revised)

[p682] Gross section:

[p683] N_pl,Rd = 2 × 691 × 235/10³ = 324.8 kN

[p684] Unity = 220/324.8 = 0.677  ✓

[p685] 

[p686] Net section:

[p687] A_net = 691 - 18 × 6 = 583 mm² per angle

[p688] Total A_net = 2 × 583 = 1166 mm²

[p689] 

[p690] N_u,Rd = 0.9 × 1166 × 360/(1.25 × 10³) = 302.2 kN

[p691] Unity = 220/302.2 = 0.728  ✓

[p692] 

[p693] With connection reduction (2 bolts in line, angle):

[p694] EN 1993-1-8 Table 3.8:

[p695] 2 bolts in row, pitch p₁ = 100 mm

[p696] p₁ = 2.5d₀ = 2.5×18 = 45 mm < 100 → p₁ ≥ 2.5d₀

[p697] 

[p698] For 2 bolts: β₂ = 0.4 (conservative, but check):

[p699] β depends on (p₁/d₀): p₁/d₀ = 100/18 = 5.56

[p700] For p₁ ≥ 5d₀: β = 0.7 (2 bolts)

[p701] For p₁ = 2.5d₀: β = 0.4

[p702] Interpolate: β = 0.4 + (5.56-2.5)/(5.0-2.5) × (0.7-0.4)

[p703] = 0.4 + 3.06/2.5 × 0.3 = 0.4 + 0.367 = 0.767

[p704] But capped at 0.7 for 2 bolts. So β₂ = 0.7

[p705] 

[p706] N_u,Rd(reduced) = β₂ × A_net × f_u/γ_M2

[p707] = 0.7 × 1166 × 360/(1.25×10³) = 235.1 kN

[p708] Unity = 220/235.1 = 0.936  ✓

[p709] 

[p710] Case (b) Revised: 2 × L60 × 60 × 6 is ADEQUATE for bolted joints (0.936).

[p711] 

[p712] Summary

[p713] Case

[p714] Section

[p715] Resistance (kN)

[p716] N_Ed (kN)

[p717] Unity

[p718] (a) Welded

[p719] 2×L50×50×5

[p720] 225.6 (gross)

[p721] 220

[p722] 0.975

[p723] (b) Bolted initial

[p724] 2×L50×50×5

[p725] 202.2 (net)

[p726] 220

[p727] FAILS

[p728] (b) Bolted revised

[p729] 2×L60×60×6

[p730] 235.1 (β₂ net)

[p731] 220

[p732] 0.936

[p733] 

[p734] Conclusion

[p735] Welded: 2 × L50 × 50 × 5 ADEQUATE. Bolted: 2 × L60 × 60 × 6 required.

[p736] The bolt holes reduce the net section of the smaller angles below 220 kN, so the larger 60 × 60 × 6 angles are needed. Even with the net-area and connection reduction factor (beta = 0.7 for 2 bolts at p1/d0 = 5.56), the revised section passes at 0.936. For the welded case, the 50 × 50 × 5 angles are just adequate at 0.975 utilisation — the welds can develop the full gross area if properly sized.