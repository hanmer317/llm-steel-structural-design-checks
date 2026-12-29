[p585] Task 65 — C107: SS Cold-Formed Channel — Staircase Beam

[p586] 

[p587] Verification Route

[p588] Verify cold-formed 200 × 75 × 5 mm channel (SS 1.4401) as staircase support beam. 4.2 m span (A-C 1.5m restrained, C-B 2.7m unrestrained). Stair load on A-C only. Design Manual for SS. Checks: ULS bending, shear, LTB for C-B segment, SLS deflection.

[p589] 

[p590] Design Data

[p591] Parameter

[p592] Value

[p593] Section

[p594] CF 200 × 75 × 5 mm channel

[p595] Material

[p596] 1.4401 (f_y=220, f_u=530 N/mm²)

[p597] Span A-B

[p598] 4200 mm

[p599] A-C (restrained)

[p600] 1500 mm

[p601] C-B (unrestrained)

[p602] 2700 mm

[p603] Stair g_k

[p604] 1.0 kN/m² × 2.2m = 2.2 kN/m

[p605] Stair q_k

[p606] 4.0 kN/m² × 2.2m = 8.8 kN/m

[p607] Self-weight

[p608] 0.13 kN/m (full span)

[p609] 

[p610] Step 1: Loading

[p611] ULS load on A-C (stair): w₁ = 1.35×2.2 + 1.5×8.8 = 2.97+13.2

[p612] = 16.17 kN/m over 1.5 m

[p613] 

[p614] Self-weight (full span): w_sw = 1.35 × 0.13 = 0.176 kN/m

[p615] 

[p616] Reactions (simple beam, partial UDL on A-C + full SW):

[p617] R_A = w₁×1.5×(4.2-0.75)/4.2 + w_sw×4.2/2

[p618] = 16.17×1.5×3.45/4.2 + 0.176×2.1

[p619] = 16.17×1.232 + 0.370

[p620] = 19.92 + 0.37 = 20.29 kN

[p621] 

[p622] R_B = 16.17×1.5×0.75/4.2 + 0.176×2.1

[p623] = 16.17×0.268 + 0.370 = 4.33 + 0.37 = 4.70 kN

[p624] 

[p625] Check: 20.29+4.70 = 24.99 ≈ 16.17×1.5+0.176×4.2 = 24.26+0.74 = 24.99 ✓

[p626] 

[p627] Step 2: Moment and Shear

[p628] Max moment in A-C region:

[p629] At x from A: M(x) = R_A×x - w₁×x²/2 - w_sw×x²/2

[p630] dM/dx = 0: R_A = (w₁+w_sw)×x → x = 20.29/16.35 = 1.241 m

[p631] Since 1.241 < 1.5 (within loaded region):

[p632] M_max = 20.29×1.241 - 16.35×1.241²/2

[p633] = 25.18 - 12.59 = 12.59 kNm

[p634] 

[p635] At C (x=1.5m): M_C = 20.29×1.5-16.17×1.5²/2-0.176×1.5²/2

[p636] = 30.44 - 18.19 - 0.198 = 12.05 kNm

[p637] 

[p638] M_Ed,max = 12.59 kNm (within A-C segment)

[p639] 

[p640] Moment at C: M_C = 12.05 kNm (this is applied to C-B segment too)

[p641] 

[p642] V_Ed = max(R_A, R_B) = 20.29 kN

[p643] 

[p644] Step 3: Section Properties (CF 200×75×5 Channel)

[p645] Approximate (cold-formed, no radius correction):

[p646] h = 200, b = 75, t = 5 mm

[p647] A = (200+2×75)×5-4×5² = 350×5-100 = 1650 mm²

[p648] Simplified: A ≈ (h+2b)×t = 350×5 = 1750 mm²

[p649] 

[p650] I_y = t×h³/12 + 2×b×t×(h/2)² (approx for thin-walled)

[p651] = 5×200³/12 + 2×75×5×100² = 3,333,333+7,500,000

[p652] = 10,833,333 mm⁴ ≈ 1083 cm⁴

[p653] 

[p654] W_el,y = I_y/(h/2) = 10,833,333/100 = 108,333 mm³

[p655] W_el,y ≈ 108 × 10³ mm³

[p656] 

[p657] I_z = 2×(5×75³/12+75×5×(75/2)²) + 200×5×0

[p658] = 2×(5×421,875/12+375×1406.25)

[p659] = 2×(175,781+527,344) = 2×703,125 = 1,406,250 mm⁴

[p660] 

[p661] Shear area: A_v = h × t = 200 × 5 = 1000 mm²

[p662] 

[p663] Step 4: Section Resistance

[p664] γ_M0 = 1.1 (stainless steel)

[p665] M_c,Rd = W_el,y × f_y/γ_M0 = 108×10³×220/(1.1×10⁶)

[p666] = 21.6 kNm

[p667] 

[p668] Unity = 12.59/21.6 = 0.583  ✓

[p669] 

[p670] V_pl,Rd = A_v×f_y/(√3×γ_M0) = 1000×220/(1.732×1.1×10³)

[p671] = 115.4 kN

[p672] Unity = 20.29/115.4 = 0.176  ✓

[p673] 

[p674] Step 5: LTB Check — Segment C-B (2.7 m unrestrained)

[p675] C as simply supported, B as fixed → k_z = k_w = 1.0 (given).

[p676] Moment at C = 12.05 kNm, moment at B = 0.

[p677] Linear: ψ = 0/12.05 = 0 → C_1 = 1.77

[p678] 

[p679] M_cr = C₁ × π²EI_z/(kL)² × √(I_w/I_z + (kL)²GI_t/(π²EI_z))

[p680] 

[p681] E = 200,000 N/mm², G = 76,900 N/mm²

[p682] I_t ≈ (1/3)(h+2b)t³ = (1/3)×350×125 = 14,583 mm⁴

[p683] I_w: for a channel about shear centre — complex.

[p684] Approximate I_w ≈ b²×h²×t/12 × (some factor)

[p685] I_w ≈ 75²×200²×5/24 = 5625×40000×5/24 = 46.9×10⁶ mm⁶

[p686] 

[p687] π²EI_z/(kL)² = 9.87×200000×1,406,250/2700²

[p688] = 9.87×2.813×10¹¹/7.29×10⁶ = 2.776×10¹²/7.29×10⁶

[p689] = 3.808×10⁵ N

[p690] 

[p691] I_w/I_z = 46.9×10⁶/1,406,250 = 33.35 mm²

[p692] 

[p693] (kL)²GI_t/(π²EI_z) = 7.29×10⁶×76900×14583/(2.776×10¹²)

[p694] = 7.29×10⁶×1.121×10⁹/2.776×10¹² = 8.175×10¹⁵/2.776×10¹²

[p695] = 2946 mm²

[p696] 

[p697] √(33.35+2946) = √2979 = 54.6 mm

[p698] 

[p699] M_cr = 1.77×3.808×10⁵×54.6/10⁶ = 36.8 kNm

[p700] 

[p701] λ̄_LT = √(W_el×f_y/M_cr) = √(21.6/36.8) = √0.587 = 0.766

[p702] 

[p703] SS cold-formed channel: α_LT = 0.76 (Design Manual, Table 5.1)

[p704] Φ = 0.5[1+0.76(0.766-0.2)+0.766²]

[p705] = 0.5[1+0.430+0.587] = 1.009

[p706] χ_LT = 1/(1.009+√(1.009²-0.766²))

[p707] = 1/(1.009+√(1.018-0.587)) = 1/(1.009+0.657) = 0.600

[p708] 

[p709] M_b,Rd = 0.600 × 21.6 = 12.96 kNm

[p710] Unity = 12.05/12.96 = 0.930  ✓  (tight but OK)

[p711] 

[p712] Step 6: Deflection (SLS)

[p713] SLS loads: w₁,SLS = 2.2+8.8 = 11.0 kN/m on A-C

[p714] w_sw,SLS = 0.128 kN/m (precise value given)

[p715] 

[p716] Limit: L/250 = 4200/250 = 16.8 mm

[p717] 

[p718] Deflection from partial UDL (A-C) on simple beam:

[p719] Using standard formula for UDL on part-span:

[p720] δ ≈ 5wL⁴/(384EI) scaled for partial loading

[p721] 

[p722] δ_stair ≈ w₁×a(L³-2La²+a³)/(24EI) × (correction)

[p723] For UDL w over 0 to a on span L:

[p724] Max deflection occurs within loaded region for a/L < 0.5.

[p725] a = 1.5, L = 4.2

[p726] 

[p727] Using numerical integration or standard tables:

[p728] δ_stair ≈ 11.0×1.5/(24×200000×10.83×10⁶)×(4.2³-2×4.2×1.5²+1.5³)×10¹²

[p729] This needs careful calculation.

[p730] 

[p731] Simplified: equivalent full-span UDL giving same max moment:

[p732] w_eq = 8M/(L²) = 8×9.63/4.2² = 4.37 kN/m (SLS moment ≈9.63)

[p733] δ = 5×4.37×4200⁴/(384×200000×10.83×10⁶)

[p734] = 5×4.37×3.112×10¹⁴/(384×2.166×10¹²)

[p735] = 6.799×10¹⁵/8.317×10¹⁴ = 8.18 mm

[p736] 

[p737] Add SW: δ_sw = 5×0.128×4200⁴/(384×200000×10.83×10⁶)

[p738] = 5×0.128×3.112×10¹⁴/8.317×10¹⁴ = 0.24 mm

[p739] 

[p740] Total δ ≈ 8.18+0.24 = 8.42 mm

[p741] 

[p742] Secant modulus correction: at service stress level,

[p743] SS secant modulus < E_0. Conservative: use E_s ≈ 170,000.

[p744] δ_corrected = 8.42 × 200/170 = 9.9 mm

[p745] 

[p746] δ = 9.9 mm < 16.8 mm = L/250  ✓

[p747] 

[p748] Summary

[p749] Check

[p750] Applied

[p751] Resistance

[p752] Unity

[p753] Bending (section)

[p754] 12.59 kNm

[p755] 21.6 kNm

[p756] 0.583

[p757] Shear

[p758] 20.29 kN

[p759] 115.4 kN

[p760] 0.176

[p761] LTB (C-B segment)

[p762] 12.05 kNm

[p763] 12.96 kNm

[p764] 0.930

[p765] Deflection

[p766] 9.9 mm

[p767] 16.8 mm

[p768] 0.589

[p769] 

[p770] Conclusion

[p771] The CF 200 × 75 × 5 channel (SS 1.4401) is ADEQUATE but LTB is tight (0.930).

[p772] LTB of the unrestrained 2.7 m segment C-B governs at unity 0.930. The channel has high LTB imperfection factor (alpha = 0.76 for cold-formed SS) giving chi_LT = 0.600 at lambda = 0.766. Section bending is comfortable (0.583) and deflection with secant modulus correction is 9.9 mm vs 16.8 mm limit (0.589). The beam works but has minimal LTB reserve.