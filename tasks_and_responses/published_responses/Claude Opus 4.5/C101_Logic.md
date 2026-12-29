[p624] Task 55 — C101: SS Welded I-Section Beam-Column

[p625] 

[p626] Verification Route

[p627] Verify a welded I-section 200 × 200 mm (6 mm flanges and web) in stainless steel 1.4401. N_Ed = 120 kN at 200 mm eccentricity (M = 24 kNm). L = 3.5 m, minor-axis buckling prevented. Design Manual for Structural Stainless Steel. Checks: classification, section N+M, major-axis buckling, LTB, interaction.

[p628] 

[p629] Design Data

[p630] Parameter

[p631] Value

[p632] Section

[p633] Welded I: 200×200, t_w=6, t_f=6 mm

[p634] Steel grade

[p635] 1.4401 (austenitic)

[p636] N_Ed

[p637] 120 kN

[p638] Eccentricity

[p639] e = 200 mm

[p640] M_y,Ed

[p641] 120 × 0.2 = 24 kNm

[p642] Length

[p643] 3500 mm

[p644] Lateral restraint

[p645] Minor-axis buckling prevented

[p646] 

[p647] Material Properties

[p648] f_y = 220 N/mm², f_u = 520 N/mm²

[p649] E = 200,000 N/mm², G = 76,900 N/mm²

[p650] γ_M0 = 1.1, γ_M1 = 1.1

[p651] 

[p652] Section Properties (Calculated)

[p653] h = 200 mm, b = 200 mm, t_w = 6 mm, t_f = 6 mm

[p654] d = h - 2t_f = 200 - 12 = 188 mm (web depth clear)

[p655] 

[p656] A = 2×200×6 + 188×6 = 2400 + 1128 = 3528 mm²

[p657] 

[p658] I_y = 2×(200×6×97²) + 6×188³/12

[p659]    = 2×200×6×9409 + 6×6,644,672/12

[p660]    = 22,581,600 + 3,322,336 = 25,903,936 mm⁴ ≈ 2590 × 10⁴ mm⁴

[p661] 

[p662] W_el,y = I_y/(h/2) = 25,903,936/100 = 259,039 mm³ ≈ 259 × 10³ mm³

[p663] 

[p664] W_pl,y: flanges: 2×200×6×97 = 232,800

[p665]         web: 6×94²×2/2 = 6×94² = 53,016

[p666]         = 232,800+53,016 = 285,816 mm³ ≈ 286 × 10³ mm³

[p667] 

[p668] I_z = 2×6×200³/12 + 188×6³/12

[p669]    = 2×6×8,000,000/12 + 188×216/12

[p670]    = 8,000,000 + 3,384 = 8,003,384 mm⁴ ≈ 800 × 10⁴ mm⁴

[p671] 

[p672] i_y = √(2590×10⁴/3528) = √7339 = 85.7 mm

[p673] i_z = √(800×10⁴/3528) = √2268 = 47.6 mm

[p674] 

[p675] I_t ≈ (1/3)×(2×200×6³+188×6³) = (1/3)×(14400+40608)×... No.

[p676] I_t = (1/3)Σ(b×t³) = (1/3)(2×200×6³+188×6³)

[p677] = (1/3)(2×200×216+188×216) = (1/3)(86400+40608)

[p678] = (1/3)×127008 = 42,336 mm⁴ ≈ 4.23 × 10⁴ mm⁴

[p679] 

[p680] I_w = I_z×(h-t_f)²/4 = 800×10⁴×194²/4 = 800×10⁴×9409

[p681] = 7.527×10¹⁰ mm⁶ = 0.0753 × 10¹² mm⁶

[p682] 

[p683] Step 1: Classification

[p684] ε = √(235/220) × √(200000/210000) = 1.033 × 0.976 = 1.009

[p685] 

[p686] Flange (welded outstand): c/t_f = ((200-6)/2)/6 = 97/6 = 16.2

[p687] Class 3: 14ε = 14.1; 16.2 > 14.1 → Class 4!

[p688] Class 4 flange. Need effective width.

[p689] 

[p690] Web (combined N+M): c/t_w = 188/6 = 31.3

[p691] For compression: 42ε = 42.4; 31.3 < 42.4 → Class 3 OK

[p692] 

[p693] Step 2: Effective Flange Width (Class 4)

[p694] Outstand flange under compression (welded):

[p695] c = 97 mm, t = 6 mm

[p696] λ̄_p = (c/t)/(28.4ε√k_σ)

[p697] For outstand in uniform compression: k_σ = 0.43

[p698] λ̄_p = (97/6)/(28.4×1.009×√0.43)

[p699] = 16.17/(28.65×0.656) = 16.17/18.80 = 0.860

[p700] 

[p701] Reduction factor (stainless steel, EN 1993-1-4):

[p702] ρ = (1/λ̄_p - 0.188/λ̄_p²) for outstand

[p703] = (1/0.860 - 0.188/0.740) = 1.163 - 0.254 = 0.909

[p704] 

[p705] But ρ ≤ 1.0, so ρ = 0.909

[p706] b_eff = ρ × c = 0.909 × 97 = 88.2 mm

[p707] Reduction per flange outstand: 97-88.2 = 8.8 mm

[p708] Total A_eff loss: 4 × 8.8 × 6 = 211.2 mm²

[p709] 

[p710] A_eff = 3528 - 211 = 3317 mm²

[p711] 

[p712] W_eff,y ≈ W_el,y × (A_eff/A) ≈ 259×10³ × 0.940 = 243.5×10³ mm³

[p713] (approximate — the flanges are slightly narrower)

[p714] 

[p715] Step 3: Section Resistance

[p716] N_c,Rd = A_eff × f_y/γ_M0 = 3317 × 220/(1.1×10³) = 663.0 kN

[p717] M_y,Rd = W_eff,y × f_y/γ_M0 = 243.5×10³×220/(1.1×10⁶) = 48.7 kNm

[p718] 

[p719] Cross-section check:

[p720] N_Ed/N_c,Rd + M_Ed/M_y,Rd = 120/663+24/48.7

[p721] = 0.181 + 0.493 = 0.674  ✓

[p722] 

[p723] Step 4: Major-Axis Buckling

[p724] Minor-axis buckling prevented → only y-y buckling.

[p725] λ₁ = π√(E/f_y) = π√(200000/220) = π×30.15 = 94.7

[p726] λ_y = L_cr/i_y = 3500/85.7 = 40.8

[p727] λ̄_y = 40.8/94.7 = 0.431

[p728] 

[p729] Buckling curve for stainless welded I-section:

[p730] α = 0.49 (Design Manual, Table 5.1, welded open sections)

[p731] 

[p732] Φ_y = 0.5[1+0.49(0.431-0.2)+0.431²]

[p733] = 0.5[1+0.113+0.186] = 0.650

[p734] χ_y = 1/(0.650+√(0.650²-0.431²))

[p735] = 1/(0.650+√(0.423-0.186)) = 1/(0.650+0.487) = 0.879

[p736] 

[p737] N_b,Rd = χ_y × A_eff × f_y/γ_M1

[p738] = 0.879 × 3317 × 220/(1.1×10³) = 583.0 kN

[p739] 

[p740] Step 5: LTB

[p741] Minor axis restrained, but LTB can still occur for major-axis bending:

[p742] With lateral restraint preventing minor-axis buckling,

[p743] LTB is also prevented since twist is restrained.

[p744] χ_LT = 1.0

[p745] 

[p746] Step 6: Interaction Check

[p747] Eq. 6.61 (y-y governs since z-z prevented):

[p748] N_Ed/(χ_y×N_Rd) + k_yy×M_y,Ed/(χ_LT×M_y,Rd)

[p749] 

[p750] Moment: constant M = N×e = 24 kNm (applied at both ends equally)

[p751] Actually: simply supported with eccentric axial → M = N×e = 24 kNm

[p752] at both ends. Uniform moment: C_my = 1.0

[p753] 

[p754] But for beam-column with eccentric axial load (pinned ends):

[p755] M_y,Ed = N_Ed × e = 120 × 0.2 = 24 kNm (end moments)

[p756] First-order: uniform moment ψ = 1.0 → C_my = 1.0

[p757] 

[p758] k_yy = C_my × (1 + (λ̄_y-0.2) × N_Ed/(χ_y×N_Rd))

[p759] = 1.0 × (1 + (0.431-0.2) × 120/583.0)

[p760] = 1.0 × (1 + 0.231 × 0.206) = 1.0 × 1.048 = 1.048

[p761] Limit: 1.0 × (1 + 0.8 × 120/583.0) = 1.165

[p762] k_yy = 1.048

[p763] 

[p764] Interaction: 120/583.0 + 1.048 × 24/48.7

[p765] = 0.206 + 25.2/48.7 = 0.206 + 0.517 = 0.723  ✓

[p766] 

[p767] Summary

[p768] Check

[p769] Resistance

[p770] Applied

[p771] Unity

[p772] Cross-section N+M

[p773] -

[p774] -

[p775] 0.674

[p776] Major-axis buckling

[p777] 583.0 kN

[p778] 120 kN

[p779] 0.206

[p780] LTB

[p781] chi=1.0

[p782] -

[p783] -

[p784] Interaction Eq. 6.61

[p785] ≤ 1.0

[p786] -

[p787] 0.723

[p788] 

[p789] Conclusion

[p790] The welded I-section beam-column (stainless 1.4401) is ADEQUATE.

[p791] Interaction unity = 0.723. The flanges are Class 4 (c/t = 16.2 vs 14.1 limit) requiring effective width calculation (rho = 0.909). The 200 mm eccentricity dominates — bending contributes 0.517 to the interaction while axial adds only 0.206. Major-axis buckling is modest (chi_y = 0.879, lambda = 0.431). LTB is prevented by lateral restraint.