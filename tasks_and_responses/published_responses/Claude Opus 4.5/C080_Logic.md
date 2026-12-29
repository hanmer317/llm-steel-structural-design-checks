[p636] Task 70 — C080: HEB 340 Column — Fire R90

[p637] 

[p638] Verification Route

[p639] Assess HEB 340 (S355) column for R90 fire resistance. L = 4.335 m, N_Ed = 3326 kN. Four-sided heating. Unprotected: 999.7 C at 90 min. Protection with gypsum board. EN 1993-1-2.

[p640] 

[p641] Design Data

[p642] Parameter

[p643] Value

[p644] Section

[p645] HEB 340, S355

[p646] Length

[p647] 4335 mm, fixed ends, braced

[p648] N_Ed (normal temp)

[p649] 3326 kN

[p650] Fire load factor

[p651] eta_fi = 0.65

[p652] Unprotected 90min temp

[p653] 999.7 deg C

[p654] Protection

[p655] Gypsum board: lambda=0.20, c=1700, rho=800

[p656] 

[p657] HEB 340 Properties

[p658] h = 340, b = 300, t_w = 12, t_f = 21.5 mm

[p659] A = 17090 mm², I_y = 36660 cm⁴, I_z = 9690 cm⁴

[p660] i_y = 146.4 mm, i_z = 75.3 mm

[p661] f_y = 355 N/mm², E = 210,000 N/mm²

[p662] 

[p663] Step 1: Fire Actions

[p664] N_fi,Ed = η_fi × N_Ed = 0.65 × 3326 = 2161.9 kN

[p665] 

[p666] Step 2: Ambient Buckling Resistance

[p667] Fixed both ends in braced frame: L_cr = 0.5 × 4335 = 2168 mm

[p668] (Conservative: take 0.7L = 3035 mm for fire)

[p669] 

[p670] λ̄_z = L_cr/(i_z × π × √(E/f_y))

[p671] = 2168/(75.3 × 76.41) = 2168/5754 = 0.377

[p672] 

[p673] Curve b (HEB, h/b ≤ 1.2): α = 0.34

[p674] Φ = 0.5[1+0.34(0.377-0.2)+0.377²] = 0.5[1+0.060+0.142] = 0.601

[p675] χ = 1/(0.601+√(0.601²-0.377²)) = 1/(0.601+0.470) = 0.934

[p676] 

[p677] N_b,Rd = 0.934 × 17090 × 355/(10³) = 5666 kN

[p678] Unity at ambient = 3326/5666 = 0.587

[p679] 

[p680] Step 3: Critical Temperature

[p681] EN 1993-1-2 Clause 4.2.4:

[p682] μ₀ = N_fi,Ed/N_Rd = 2161.9/(17090×355/10³)

[p683] = 2161.9/6067 = 0.356

[p684] 

[p685] For buckling in fire, need to account for buckling length.

[p686] In fire: L_fi = 0.5L or 0.7L (fixed ends).

[p687] Take L_fi = 0.5 × 4335 = 2168 mm (fixed-fixed in braced frame)

[p688] 

[p689] λ̄_z,20 = 0.377 (as above)

[p690] 

[p691] EN 1993-1-2 Clause 4.2.3.2:

[p692] N_b,fi,Rd = χ_fi × A × k_y,θ × f_y/γ_M,fi

[p693] 

[p694] At critical temperature θ_cr where N_b,fi = N_fi,Ed:

[p695] Need iterative solution.

[p696] 

[p697] Trial θ = 500°C:

[p698] k_y,θ = 0.780, k_E,θ = 0.600

[p699] λ̄_θ = λ̄_20 × √(k_y/k_E) = 0.377 × √(0.780/0.600)

[p700] = 0.377 × 1.140 = 0.430

[p701] α_fi = 0.65√(235/f_y) = 0.65×0.814 = 0.529

[p702] Φ_fi = 0.5[1+0.529×0.430+0.430²] = 0.5[1+0.227+0.185] = 0.706

[p703] χ_fi = 1/(0.706+√(0.706²-0.430²)) = 1/(0.706+0.561) = 0.789

[p704] N_fi = 0.789×17090×0.780×355/(1.0×10³) = 3733 kN > 2162

[p705] 

[p706] Trial θ = 600°C:

[p707] k_y,θ = 0.470, k_E,θ = 0.310

[p708] λ̄_θ = 0.377×√(0.470/0.310) = 0.377×1.231 = 0.464

[p709] Φ_fi = 0.5[1+0.529×0.464+0.464²] = 0.5[1+0.245+0.215] = 0.730

[p710] χ_fi = 1/(0.730+√(0.730²-0.464²)) = 1/(0.730+0.556) = 0.777

[p711] N_fi = 0.777×17090×0.470×355/10³ = 2215 kN ≈ 2162 ✓

[p712] 

[p713] θ_cr ≈ 598-600°C

[p714] (Supplied comparison temperature = 598.5°C — consistent)

[p715] 

[p716] Step 4: Unprotected Assessment

[p717] Unprotected: θ_90min = 999.7°C >> 598.5°C → FAILS

[p718] Time to 598.5°C = 20.3 minutes (supplied) << 90 min → FAILS

[p719] 

[p720] Protection is required.

[p721] 

[p722] Step 5: Section Factor

[p723] HEB 340, four-sided exposure, boxed protection:

[p724] A_m = 2(h+b) = 2(340+300) = 1280 mm = 1.280 m per m length

[p725] V = A = 17090 mm² = 0.01709 m² per m length

[p726] A_m/V = 1.280/0.01709 = 74.9 m⁻¹

[p727] 

[p728] Step 6: Required Protection Thickness

[p729] Gypsum board: λ_p = 0.20 W/(mK), c_p = 1700 J/(kgK),

[p730] ρ_p = 800 kg/m³

[p731] 

[p732] EN 1993-1-2 nomogram / Equation 4.4 approach:

[p733] Need θ_s < 598.5°C at t = 90 min.

[p734] 

[p735] Heat storage correction factor φ:

[p736] φ = (c_p ρ_p)/(c_s ρ_s) × d_p × A_m/V

[p737] With c_s = 600, ρ_s = 7850 (presets):

[p738] φ = (1700×800)/(600×7850) × d_p × 74.9

[p739] = 0.2887 × d_p × 74.9 = 21.62 × d_p

[p740] 

[p741] Temperature rise equation (simplified lumped):

[p742] Δθ_s = (λ_p A_m)/(d_p c_s ρ_s V) × (θ_g-θ_s) × Δt / (1+φ/3)

[p743] 

[p744] Trial d_p = 15 mm:

[p745] φ = 21.62 × 0.015 = 0.324

[p746] (λ_p/d_p) × (A_m/V)/(c_s ρ_s) = (0.20/0.015)×74.9/(600×7850)

[p747] = 13.33 × 74.9/4,710,000 = 998.6/4,710,000 = 2.12×10⁻⁴ s⁻¹

[p748] 

[p749] Over 5400 s (90 min):

[p750] Rough exponential approach: θ_s → θ_g (1-exp(-t/τ))

[p751] τ = (1+φ/3)/factor = (1+0.108)/2.12×10⁻⁴ = 5230 s

[p752] θ_g,90min ≈ 1006°C

[p753] θ_s ≈ 1006(1-exp(-5400/5230)) = 1006×0.644 = 648°C > 598

[p754] 

[p755] Trial d_p = 20 mm:

[p756] φ = 21.62 × 0.020 = 0.432

[p757] factor = (0.20/0.020)×74.9/4,710,000 = 10×74.9/4.71×10⁶

[p758] = 1.59×10⁻⁴

[p759] τ = (1+0.144)/1.59×10⁻⁴ = 7191 s

[p760] θ_s ≈ 1006(1-exp(-5400/7191)) = 1006×0.528 = 531°C < 598 ✓

[p761] 

[p762] d_p = 20 mm gypsum board protection → adequate for R90.

[p763] 

[p764] Summary

[p765] Check

[p766] Result

[p767] Status

[p768] Critical temperature

[p769] 598.5 deg C

[p770] Reference

[p771] Unprotected at 90 min

[p772] 999.7 deg C

[p773] FAILS

[p774] Time to θ_cr unprotected

[p775] 20.3 min

[p776] < 90 min

[p777] Protected (20mm gypsum)

[p778] ~531 deg C < 598.5

[p779] PASS

[p780] 

[p781] Conclusion

[p782] HEB 340 column requires fire protection for R90. 20 mm gypsum board encasement is ADEQUATE.

[p783] The unprotected column reaches 999.7 C at 90 minutes, far exceeding the critical temperature of 598.5 C (reached in just 20.3 minutes). With 20 mm hollow gypsum-board encasement (lambda = 0.20 W/mK), the steel temperature after 90 minutes is approximately 531 C, below the critical temperature. The fire load-reduction factor of 0.65 gives N_fi,Ed = 2162 kN. The short buckling length (fixed ends, braced frame) allows a relatively high critical temperature.