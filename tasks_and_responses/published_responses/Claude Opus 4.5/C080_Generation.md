[p45] C080 — Column Fire Design R90 — HEB 340, 15 mm Gypsum Protection

[p46] 1. Fire Action and Member Properties

[p47] 1a. Fire design compression

[p48] Normal-temperature axial compression: N_Ed = 3326.0 kN

[p49] Fire load-reduction factor (preset): η_fi = 0.65

[p50] N_fi,Ed = η_fi × N_Ed = 0.65 × 3326.0 = 2161.9 kN

[p51] N_fi,Ed = 2161.9 kN

[p52] 1b. Section properties — HEB 340

[p53] h = 340.0 mm, b = 300.0 mm, tw = 12.0 mm, tf = 21.5 mm, r = 27.0 mm

[p54] d = h - 2tf - 2r = 340.0 - 2×21.5 - 2×27.0 = 243 mm

[p55] A = 17090 mm²

[p56] I_y = 366.6 × 10⁶ mm⁴, I_z = 96.0 × 10⁶ mm⁴

[p57] i_y = 146.0 mm, i_z = 74.9 mm

[p58] 1c. Material properties

[p59] f_y = 355.0 MPa (preset), E = 210000 MPa (preset)

[p60] γ_M0 = 1.0, γ_M1 = 1.0 (UK NA)

[p61] γ_M,fi = 1.0 (EN 1993-1-2 Cl 2.3)

[p62] 1d. Buckling lengths in fire

[p63] Column length: L = 4335.0 mm

[p64] Fixed supports, braced frame (fire design situation)

[p65] EN 1993-1-2 Cl 4.2.3.2(2): for continuous columns in braced frames,

[p66] buckling length in fire l_fi = 0.5L for intermediate storeys

[p67] or l_fi = 0.7L for top storey. Base level → intermediate → l_fi = 0.5L

[p68] l_fi = 0.5 × 4335.0 = 2167.5 mm

[p69] 1e. Classification in fire

[p70] ε = √(235/f_y) = √(235/355.0) = 0.8136

[p71] Flange outstand: c = (b - tw - 2r)/2 = (300.0-12.0-2×27.0)/2 = 117.0 mm

[p72] c/t_f = 117.0/21.5 = 5.44

[p73] Class 1 limit: 9ε = 7.32

[p74] 5.44 ≤ 7.32 → Flanges Class 1

[p75] Web (pure compression): c/t_w = 243/12.0 = 20.25

[p76] Class 1 limit: 33ε = 26.85

[p77] 20.25 ≤ 26.85 → Web Class 1 (pure compression)

[p78] Cross-section: Class 1 in fire → plastic section moduli apply

[p79] 1f. Ambient (normal-temperature) buckling resistance

[p80] Needed to establish degree of utilisation μ₀

[p81] λ₁ = π√(E/f_y) = π√(210000.0/355.0) = 76.4

[p82] h/b = 340.0/300.0 = 1.13

[p83] h/b ≤ 1.2, tf ≤ 100 mm → EN 1993-1-1 Table 6.2:

[p84] y-y: buckling curve b (α = 0.34)

[p85] z-z: buckling curve c (α = 0.49)

[p86] Ambient buckling (Lcr = L = 4335 mm, conservative):

[p87] λ̄_y = Lcr/(i_y × λ₁) = 4335/(146.0×76.4) = 0.3886

[p88] λ̄_z = Lcr/(i_z × λ₁) = 4335/(74.9×76.4) = 0.7575

[p89] Weak axis (z-z, curve c, α = 0.49):

[p90] Φ_z = 0.5[1 + 0.49×(0.7575-0.2) + 0.7575²] = 0.9235

[p91] χ_z = 1/[Φ + √(Φ²-λ̄²)] = 0.6889

[p92] Strong axis (y-y, curve b, α = 0.34):

[p93] Φ_y = 0.5[1 + 0.34×(0.3886-0.2) + 0.3886²] = 0.6076

[p94] χ_y = 0.9306

[p95] χ_min = min(0.9306, 0.6889) = 0.6889

[p96] N_b,Rd = χ_min × A × f_y / γ_M1 = 0.6889×17090.0×355.0/1.0/1000 = 4179.3 kN

[p97] 1g. Degree of utilisation

[p98] μ₀ = N_fi,Ed / N_b,Rd = 2161.9 / 4179.3 = 0.5173

[p99] 2. Critical Temperature

[p100] 2a. Critical temperature by iteration

[p101] EN 1993-1-2 Cl 4.2.4: the critical temperature θ_a,cr is that at which

[p102] the fire design resistance equals the fire design effect.

[p103] For a column: N_b,fi,t,Rd(θ_cr) = N_fi,Ed

[p104] Method: iteratively find θ where χ_fi(θ) × A × k_y,θ × f_y / γ_M,fi = N_fi,Ed

[p105] Using fire buckling length l_fi and temperature-dependent material properties.

[p106] Fire buckling lengths: l_fi = 2167.5 mm

[p107] λ̄_y,20 = l_fi/(i_y × λ₁) = 2167.5/(146.0×76.4) = 0.1943

[p108] λ̄_z,20 = l_fi/(i_z × λ₁) = 2167.5/(74.9×76.4) = 0.3787

[p109] Weak axis (z-z) governs

[p110] α_fi = 0.65√(235/f_y) = 0.65×√(235/355.0) = 0.5289

[p111] 2b. Iteration for θ_a,cr

[p112] Target: N_b,fi,Rd(θ_cr) = N_fi,Ed = 2161.9 kN

[p113] θ = 400°C: k_y = 1.0000, k_E = 0.7000, N_b,fi,Rd = 4722.0 kN

[p114] θ = 500°C: k_y = 0.7800, k_E = 0.6000, N_b,fi,Rd = 3732.8 kN

[p115] θ = 550°C: k_y = 0.6250, k_E = 0.4550, N_b,fi,Rd = 2968.1 kN

[p116] θ = 580°C: k_y = 0.5320, k_E = 0.3680, N_b,fi,Rd = 2507.7 kN

[p117] θ = 590°C: k_y = 0.5010, k_E = 0.3390, N_b,fi,Rd = 2353.8 kN

[p118] θ = 595°C: k_y = 0.4855, k_E = 0.3245, N_b,fi,Rd = 2276.8 kN

[p119] θ = 598°C: k_y = 0.4762, k_E = 0.3158, N_b,fi,Rd = 2230.5 kN

[p120] θ = 600°C: k_y = 0.4700, k_E = 0.3100, N_b,fi,Rd = 2199.6 kN

[p121] Converged: θ_a,cr = 603.3°C

[p122] At θ_cr: k_y,θ = 0.4621, k_E,θ = 0.3041

[p123] λ̄_z,θ = 0.3787 × √(0.4621/0.3041) = 0.4669

[p124] Φ_θ = 0.5[1 + 0.5289×0.4669 + 0.4669²] = 0.7324

[p125] χ_fi = 0.7711

[p126] N_b,fi,Rd = 0.7711×17090.0×0.4621×355.0/1.0/1000 = 2161.9 kN

[p127] Critical temperature: θ_a,cr = 603.3°C

[p128] 3. Unprotected Fire Resistance

[p129] 3a. Section factors

[p130] Contour (exposed) perimeter: P = 2h + 4b - 2t_w = 2×340.0+4×300.0-2×12.0 = 1856 mm

[p131] Box perimeter: P_box = 2(h+b) = 2×(340.0+300.0) = 1280 mm

[p132] [A_m/V]_contour = P/A = 1856/17090 = 0.1086 mm⁻¹ = 108.6 m⁻¹

[p133] [A_m/V]_box = P_box/A = 1280/17090 = 0.0749 mm⁻¹ = 74.9 m⁻¹

[p134] 3b. Shadow effect

[p135] EN 1993-1-2 Cl 4.2.5.1(2): Shadow effect correction factor

[p136] k_sh = 0.9 × [A_m/V]_box / [A_m/V]_contour (for I-sections)

[p137] k_sh = 0.9 × 74.9/108.6 = 0.6207

[p138] 3c. Supplied unprotected thermal analysis

[p139] The problem supplies: unprotected HEB 340, 4-sided ISO 834:

[p140] θ_a(90 min) = 999.7°C (from Elefir-EN)

[p141] Time to reach θ_a,cr = 598.5°C: t = 20.3 minutes

[p142] 3d. Temperature domain verification

[p143] θ_a(90 min) = 999.7°C > θ_a,cr = 603.3°C

[p144] Unprotected column FAILS R90 in temperature domain

[p145] 3e. Resistance domain verification

[p146] At 90 min, θ_a = 999.7°C

[p147] k_y,θ(999.7°C) = 0.0401, k_E,θ(999.7°C) = 0.0451

[p148] N_b,fi,Rd(999.7°C) = 200.7 kN < N_fi,Ed = 2161.9 kN

[p149] Unprotected column FAILS R90 in resistance domain

[p150] 3f. Time domain verification

[p151] Time to reach θ_a,cr = 598.5°C (supplied): t_cr = 20.3 min

[p152] Required: 90 min → 20.3 min < 90 min

[p153] Unprotected column FAILS R90 in time domain (fire resistance ≈ 20 min)

[p154] Conclusion: Fire protection is required for R90

[p155] 4. Thermal Consistency Calculation

[p156] 4a. Integration parameters

[p157] Incremental method: EN 1993-1-2 Cl 4.2.5.1

[p158] Unprotected steel, 4-sided ISO 834 exposure

[p159] α_c = 25.0 W/(m²K), ε_m = 0.7 (carbon steel), ε_f = 1.0, Φ = 1.0

[p160] ε_res = ε_m × ε_f = 0.7

[p161] σ_SB = 5.67 × 10⁻⁸ W/(m²K⁴)

[p162] ρ_s = 7850 kg/m³, c_a = variable (EN 1993-1-2 Cl 3.4.1.2)

[p163] Δt = 0.5 s (preset), θ_a(0) = 20°C

[p164] k_sh × [A_m/V] = 0.6207 × 108.6 = 67.41 m⁻¹

[p165] 4b. Unprotected thermal integration (Δt = 0.5 s)

[p166] Time (min)    θ_g (°C)    θ_a (°C)    c_a (J/kgK)

[p167] 1       348.1        29.6         446.4

[p168] 2       443.9        48.9         458.9

[p169] 5       576.2       132.2         502.7

[p170] 10       678.3       300.6         564.9

[p171] 15       738.5       463.0         640.8

[p172] 20       781.3       591.4         750.0

[p173] 25       814.6       682.9         901.7

[p174] 30       841.8       732.1        2866.6

[p175] 45       902.3       867.3         675.8

[p176] 60       945.3       933.3         650.0

[p177] 75       978.7       970.5         650.0

[p178] 90      1006.0       999.7         650.0

[p179] Calculated unprotected temperature at 90 min: θ_a = 999.7°C

[p180] (Supplied Elefir-EN value: 999.7°C)

[p181] Difference: 0.0°C — consistent

[p182] Time to reach θ_a,cr = 603.3°C: t = 20.6 min

[p183] (Supplied value for 598.5°C: 20.3 min)

[p184] 5. Gypsum Protection Design

[p185] 5a. Protection material properties

[p186] Hollow gypsum-board encasement

[p187] λ_p = 0.20 W/(mK) (thermal conductivity)

[p188] c_p = 1700 J/(kgK) (specific heat)

[p189] ρ_p = 800 kg/m³ (density)

[p190] 5b. Protected section factor

[p191] Hollow encasement: A_p = inner perimeter of protection = P_box

[p192] A_p/V = P_box/A = 1280/17090 = 0.07490 mm⁻¹ = 74.9 m⁻¹

[p193] 5c. Initial protection thickness

[p194] EN 1993-1-2 Eq 4.7 (rearranged for insulation method):

[p195] Simplified approach: for hollow encasement heated on all sides,

[p196] the protection thickness from the d_p formula:

[p197] d_p = λ_p × (A_p/V) × t_fi,requ / [θ_cr - θ_g,mean_correction]

[p198] More precisely, EN 1993-1-2 Annex D or iterative approach:

[p199] Using the simplified formula for initial estimate:

[p200] For R90, the required time t_fi = 90 min = 5400 s

[p201] Initial estimate based on thermal resistance requirement

[p202] θ_g(90 min) = 1006.0°C

[p203] θ_a,cr = 603.3°C

[p204] Preset steel c_a = 600.0 J/(kgK), ρ_s = 7850.0 kg/m³

[p205] V/A_p = 1/74.9 = 13.35 mm = 0.01335 m

[p206] Using iterative approach: find d_p such that protected θ_a(90 min) = θ_a,cr

[p207] 5d. Initial thickness estimate

[p208] d_p = 10 mm → θ_a(90 min) = 727.6°C (target < 603.3°C)

[p209] d_p = 15 mm → θ_a(90 min) = 573.2°C (target < 603.3°C)

[p210] d_p = 20 mm → θ_a(90 min) = 460.4°C (target < 603.3°C)

[p211] d_p = 25 mm → θ_a(90 min) = 377.2°C (target < 603.3°C)

[p212] d_p = 30 mm → θ_a(90 min) = 313.8°C (target < 603.3°C)

[p213] d_p = 35 mm → θ_a(90 min) = 264.3°C (target < 603.3°C)

[p214] d_p = 40 mm → θ_a(90 min) = 224.7°C (target < 603.3°C)

[p215] Initial protection thickness: d_p,0 = 13.9 mm

[p216] Verification: θ_a(90 min, d_p,0) = 603.3°C ≈ θ_a,cr = 603.3°C

[p217] 5e. Heat-storage correction (nomogram method)

[p218] EN 1993-1-2 Cl 4.2.5.2: the heat-storage factor φ accounts for

[p219] heat absorbed by the protection material itself

[p220] φ = c_p × ρ_p × d_p × (A_p/V) / (c_a × ρ_s)

[p221] = 1700.0×800.0×0.0139×74.9 / (600.0×7850.0)

[p222] = 0.3005

[p223] Heat storage increases the required thickness.

[p224] Iterate: increase d_p, recalculate φ, check θ_a(90 min)

[p225] Without heat storage correction: d_p,init = 15.7 mm

[p226] With heat storage (full Eq 4.22):  d_p,req = 13.9 mm

[p227] Increase due to heat storage: -1.8 mm (-11.7%)

[p228] 5f. Nominal thickness selection

[p229] Required: d_p = 13.9 mm

[p230] Select nominal: d_p = 15.0 mm

[p231] Reduction from initial no-storage estimate: 15.7 → 15.0 mm

[p232] 5g. Verification of selected thickness

[p233] d_p = 15 mm:

[p234] θ_a(90 min) = 573.2°C

[p235] θ_a,cr = 603.3°C

[p236] 573.2°C ≤ 603.3°C → ADEQUATE

[p237] Temperature development with d_p = 15.0 mm:

[p238] Time (min)    θ_g (°C)    θ_a (°C)

[p239] 5       576.4        34.5

[p240] 10       678.4        65.0

[p241] 15       738.6        99.4

[p242] 20       781.4       135.2

[p243] 30       841.8       207.3

[p244] 45       902.3       311.5

[p245] 60       945.3       407.7

[p246] 75       978.7       494.9

[p247] 90      1006.0       573.2

[p248] Protected θ_a(90 min) = 573.2°C < θ_a,cr = 603.3°C → ADEQUATE

[p249] Selected gypsum-board thickness: 15.0 mm

[p250] 6. Summary

[p251] Summary Table

[p252] Fire design compression     N_fi,Ed = 2161.9 kN (η_fi = 0.65)

[p253] Degree of utilisation       μ₀ = 0.5173

[p254] Critical temperature        θ_a,cr = 603.3°C

[p255] Unprotected θ_a(90 min)     999.7°C → FAILS R90

[p256] Unprotected fire resistance ≈ 20.3 min (supplied)

[p257] Calculated unprot. θ(90)    999.7°C (consistency check)

[p258] Gypsum thickness (initial)  15.7 mm (no heat storage)

[p259] Gypsum thickness (required) 13.9 mm (with heat storage)

[p260] Gypsum thickness (selected) 15.0 mm

[p261] Protected θ_a(90 min)       573.2°C ≤ 603.3°C → ADEQUATE

[p262] Unprotected HEB 340: FAILS R90 (fire resistance ≈ 20 min)

[p263] With 15.0 mm gypsum-board encasement: ADEQUATE for R90

[p264] Critical temperature: 603.3°C

[p265] References

[p266] EN 1993-1-1:2005 — Cl 6.3.1 (flexural buckling)

[p267] EN 1993-1-1:2005 — Table 6.2 (buckling curves)

[p268] EN 1993-1-2:2005 — Cl 2.4.2 (fire reduction factor η_fi)

[p269] EN 1993-1-2:2005 — Cl 3.2.1 (standard fire curve)

[p270] EN 1993-1-2:2005 — Cl 3.4.1.2 (specific heat of carbon steel)

[p271] EN 1993-1-2:2005 — Table 3.1 (reduction factors at elevated temperature)

[p272] EN 1993-1-2:2005 — Cl 4.2.3.2 (buckling resistance in fire)

[p273] EN 1993-1-2:2005 — Cl 4.2.4 (critical temperature)

[p274] EN 1993-1-2:2005 — Cl 4.2.5.1 (unprotected members, shadow effect)

[p275] EN 1993-1-2:2005 — Cl 4.2.5.2 Eq 4.22 (protected member thermal response)

[p276] 