[p621] Task 50 — C096: Stainless Steel Plate Girder — Transverse Force

[p622] 

[p623] Verification Route

[p624] Verify the resistance to transverse force (web crippling/bearing) of a stainless steel plate girder (grade 1.4462 duplex). Concentrated load F_Ed = 110 kN at mid-span through 12 mm plate, no stiffener at load point. EN 1993-1-5 Section 6 adapted for stainless steel (Design Manual). Checks: web resistance to transverse force (patch loading).

[p625] 

[p626] Design Data

[p627] Parameter

[p628] Value

[p629] Steel grade

[p630] 1.4462 (duplex stainless)

[p631] Span

[p632] 2500 mm

[p633] F_Ed

[p634] 110 kN at mid-span

[p635] Web

[p636] 4 × 500 mm

[p637] Flanges

[p638] 2 × (12 × 200 mm)

[p639] Load plate

[p640] 12 mm thick

[p641] Stiffeners

[p642] At supports only (not at load)

[p643] 

[p644] Material Properties — Grade 1.4462

[p645] f_y = 460 N/mm² (f_yw = f_yf = 460 N/mm²)

[p646] E = 200,000 N/mm²

[p647] 

[p648] Step 1: Effective Load Length (EN 1993-1-5, Cl. 6.3)

[p649] Type (a): Load applied through flange, resisted by shear in web.

[p650] s_s = load bearing length on top flange

[p651] For load through 12 mm plate: s_s = 12 mm (conservative)

[p652] 

[p653] Effective loaded length: l_y = s_s + 2t_f(1+√(m₁+m₂))

[p654] 

[p655] m₁ = f_yf×b_f/(f_yw×t_w) = 460×200/(460×4) = 50.0

[p656] 

[p657] m₂ = 0.02(h_w/t_f)² if λ̄_F > 0.5 (check later)

[p658]    = 0.02 × (500/12)² = 0.02 × 1736 = 34.7

[p659] 

[p660] l_y = 12 + 2×12×(1+√(50.0+34.7))

[p661]    = 12 + 24×(1+√84.7)

[p662]    = 12 + 24×(1+9.20)

[p663]    = 12 + 24×10.20 = 12 + 244.9 = 256.9 mm

[p664] 

[p665] Step 2: Critical Force for Web Buckling

[p666] F_cr = 0.9 × k_F × E × t_w³/h_w

[p667] 

[p668] k_F = 6 + 2(h_w/a)² (Type a, load between stiffeners)

[p669] a = panel length = 2500 mm (full span, no intermediate stiffener)

[p670] 

[p671] k_F = 6 + 2×(500/2500)² = 6 + 2×0.04 = 6.08

[p672] 

[p673] F_cr = 0.9 × 6.08 × 200000 × 4³/500

[p674]      = 0.9 × 6.08 × 200000 × 64/500

[p675]      = 0.9 × 6.08 × 25600 = 140,083 N = 140.1 kN

[p676] 

[p677] Step 3: Slenderness and Reduction Factor

[p678] F_y = f_yw × l_y × t_w = 460 × 256.9 × 4 = 472,696 N = 472.7 kN

[p679] 

[p680] λ̄_F = √(F_y/F_cr) = √(472.7/140.1) = √3.374 = 1.837

[p681] λ̄_F > 0.5 → m₂ ≠ 0 (confirmed)  ✓

[p682] 

[p683] χ_F = 0.5/λ̄_F = 0.5/1.837 = 0.272

[p684] 

[p685] Step 4: Effective Length (Check)

[p686] l_eff = χ_F × l_y = 0.272 × 256.9 = 69.9 mm

[p687] 

[p688] Step 5: Design Resistance to Transverse Force

[p689] F_Rd = f_yw × l_eff × t_w/γ_M1

[p690]      = 460 × 69.9 × 4/(1.1 × 10³)

[p691]      = 128,616/1100 = 116.9 kN

[p692] 

[p693] Unity = F_Ed/F_Rd = 110/116.9 = 0.941  ✓

[p694] 

[p695] Step 6: Interaction with Bending

[p696] M_Ed = F_Ed × L/4 = 110 × 2500/4 / 10³ = 68.75 kNm

[p697] 

[p698] M_Rd = W_eff × f_y/γ_M0 (need to determine)

[p699] For Class 3/4 web: effective section modulus.

[p700] 

[p701] Approximate: use gross section

[p702] Overall depth h = 500 + 2×12 = 524 mm

[p703] I = 2×(200×12×262²) + 4×500³/12

[p704] = 2×200×12×68644 + 4×125×10⁶/12

[p705] = 329,491,200 + 41,666,667 = 371.2 × 10⁶ mm⁴

[p706] 

[p707] W_el = 371.2×10⁶/262 = 1,417×10³ mm³

[p708] M_Rd = 1417×10³ × 460/(1.1×10⁶) = 592.5 kNm

[p709] 

[p710] η₁ = F_Ed/F_Rd = 110/116.9 = 0.941

[p711] η₂ = M_Ed/M_Rd = 68.75/592.5 = 0.116

[p712] 

[p713] Interaction: η₁ + 0.8η₂ ≤ 1.4 (EN 1993-1-5, Eq. 7.2)

[p714] = 0.941 + 0.8×0.116 = 0.941 + 0.093 = 1.034 ≤ 1.4  ✓

[p715] 

[p716] Summary

[p717] Check

[p718] Value

[p719] Limit

[p720] Unity

[p721] F_Rd (transverse)

[p722] 116.9 kN

[p723] 110 kN

[p724] 0.941

[p725] M_Rd

[p726] 592.5 kNm

[p727] 68.75 kNm

[p728] 0.116

[p729] Interaction

[p730] 1.034

[p731] ≤ 1.4

[p732] OK

[p733] 

[p734] Conclusion

[p735] The plate girder is ADEQUATE for the concentrated transverse force (0.941).

[p736] Web resistance to transverse force is tight at 0.941 utilisation. Without a stiffener at the load point, the web must resist the 110 kN concentrated load through patch loading. The slenderness lambda_F = 1.837 gives a low reduction factor chi_F = 0.272, resulting in an effective length of only 69.9 mm. The interaction with bending (eta_1 + 0.8*eta_2 = 1.034 < 1.4) is satisfactory. Adding a stiffener at the load point would significantly improve the capacity.