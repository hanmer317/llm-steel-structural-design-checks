[p222] C097 — RHS Column, Ambient + 30-min Fire — 100×50×6 RHS, SS 1.4401

[p223] 1. Actions and Eccentricity

[p224] 1a. Characteristic actions

[p225] G_k = 6.0 kN (permanent)

[p226] Q_k = 7.0 kN (variable)

[p227] Column length = 2700.0 mm

[p228] 1b. Eccentricity

[p229] RHS: h = 100.0 mm (depth, eccentricity direction), b = 50.0 mm (width)

[p230] Load point: 90 mm from narrow face, along depth direction

[p231] Centroidal eccentricity: e = 90 - h/2 = 90 - 50 = 40 mm

[p232] Moment about major (strong) axis: M = N × e

[p233] 1c. Ambient ULS combination (BS EN 1990 Eq 6.10)

[p234] N_Ed = 1.35×6.0 + 1.5×7.0 = 8.1 + 10.5 = 18.6 kN

[p235] M_Ed = N_Ed × e = 18.6 × 40/1000 = 0.744 kNm

[p236] 1d. Fire combination (EN 1991-1-2, accidental)

[p237] N_fi,Ed = G_k + ψ₁,₁ × Q_k = 6.0 + 1.0×7.0 = 13.0 kN

[p238] M_fi,Ed = N_fi,Ed × e = 13.0 × 40/1000 = 0.520 kNm

[p239] 1e. End-moment distribution

[p240] Pinned base → M_base = 0

[p241] Translation-restrained upper end → M_top = N × e

[p242] Moment ratio: ψ = M_base/M_top = 0

[p243] Linear moment distribution: 0.744 kNm at top → 0 at base

[p244] Equivalent moment factor: β_M = 1.8 - 0.7ψ = 1.8 (for ψ = 0)

[p245] 2. Ambient Verification

[p246] 2a. Material — Stainless steel 1.4401 (austenitic)

[p247] f_y = 220.0 MPa, f_u = 520.0 MPa, E_0 = 200000 MPa

[p248] γ_M0 = 1.1, γ_M1 = 1.1 (DM3)

[p249] 2b. Section properties — 100×50×6 RHS

[p250] h = 100.0, b = 50.0, t = 6.0 mm

[p251] A = 2×6.0×(100.0+50.0-2×6.0) = 2×6.0×138 = 1656 mm²

[p252] Strong axis (y-y, bending in h-direction):

[p253] I_y = [50.0×100.0³ - 38.0×88.0³]/12 = 2008672 mm⁴ = 2.009×10⁶ mm⁴

[p254] W_el,y = I_y/(h/2) = 40173 mm³

[p255] W_pl,y = [50.0×100.0² - 38.0×88.0²]/4 = 51432 mm³

[p256] i_y = √(I_y/A) = 34.83 mm

[p257] Weak axis (z-z, bending in b-direction):

[p258] I_z = [100.0×50.0³ - 88.0×38.0³]/12 = 639272 mm⁴ = 0.639×10⁶ mm⁴

[p259] W_el,z = I_z/(b/2) = 25571 mm³

[p260] i_z = √(I_z/A) = 19.65 mm

[p261] 2c. Classification (EN 1993-1-1 Table 5.2, stainless ε)

[p262] ε = √(235/220.0 × 200000.0/210000) = 1.0086

[p263] Flanges (b-face, internal, compression): c/t = (50.0-2×6.0)/6.0 = 6.33

[p264] Class 1 limit: 33ε = 33.3

[p265] 6.33 ≤ 33.3 → Flanges Class 1

[p266] Webs (h-face, internal): c/t = (100.0-2×6.0)/6.0 = 14.67

[p267] Even under pure compression: 33ε = 33.3

[p268] 14.67 ≤ 33.3 → Webs Class 1 (conservative for combined loading)

[p269] Overall classification: Class 1 → plastic section moduli apply

[p270] 2d. Cross-section resistances

[p271] N_pl,Rd = A × f_y / γ_M0 = 1656×220.0/1.1/1000 = 331.2 kN

[p272] M_c,Rd = W_pl,y × f_y / γ_M0 = 51432×220.0/1.1/10⁶ = 10.29 kNm

[p273] 2e. Flexural buckling

[p274] Pinned base + translation-restrained top: L_cr = L = 2700 mm

[p275] Buckling curve: cold-formed hollow section

[p276] α = 0.49, λ̄_0 = 0.4 (DM3 Table 6.1)

[p277] λ₁ = π√(E/f_y) = π√(200000.0/220.0) = 94.7

[p278] Strong axis (y-y):

[p279] λ̄_y = L_cr/(i_y × λ₁) = 2700.0/34.83×94.7 = 0.8184

[p280] Φ_y = 0.5[1 + 0.49×(0.8184-0.4) + 0.8184²] = 0.9374

[p281] χ_y = 1/[0.9374 + √(0.8788-0.6698)] = 0.7171

[p282] Weak axis (z-z):

[p283] λ̄_z = L_cr/(i_z × λ₁) = 2700.0/19.65×94.7 = 1.4508

[p284] Φ_z = 0.5[1 + 0.49×(1.4508-0.4) + 1.4508²] = 1.8098

[p285] χ_z = 1/[1.8098 + √(3.2754-2.1047)] = 0.3458

[p286] N_b,Rd,y = χ_y × A × f_y / γ_M1 = 237.5 kN

[p287] N_b,Rd,z = χ_z × A × f_y / γ_M1 = 114.5 kN

[p288] Governing: N_b,Rd = 114.5 kN (weak axis z-z)

[p289] 2f. Combined compression and bending — ambient interaction

[p290] Preset interaction factor: k_y = 1.2

[p291] RHS — no LTB susceptibility (closed section)

[p292] Interaction check (EN 1993-1-1, simplified):

[p293] N_Ed/(χ_min A f_y/γ_M1) + k_y × M_Ed/(W_pl,y f_y/γ_M0) ≤ 1.0

[p294] N_Ed/N_b,Rd = 18.6/114.5 = 0.1624

[p295] k_y × M_Ed/M_c,Rd = 1.2×0.744/10.29 = 0.0868

[p296] Sum = 0.2492

[p297] Ambient interaction                     24.9%  ADEQUATE

[p298] 3. Fire Temperature

[p299] 3a. Thermal model parameters

[p300] Section factor: A_m/V = 2(100.0+50.0)/1656 = 300/1656 = 0.1812 mm⁻¹ = 181.2 m⁻¹

[p301] Shadow effect: k_sh = 1.0 (convex RHS)

[p302] α_c = 25.0 W/(m²K), ε_res = 0.2

[p303] Φ = 1.0, ρ = 7850.0 kg/m³

[p304] σ_SB = 5.67e-08 W/(m²K⁴)

[p305] Δt = 2.0 s, duration = 30.0 min

[p306] Initial θ_a = 20.0°C

[p307] 3b. Specific heat

[p308] For stainless steel: c_a = 500 J/(kg·K) constant (EN 1993-1-2 Annex C)

[p309] 3c. Incremental thermal analysis

[p310] Standard fire curve: θ_g(t) = 20 + 345 log₁₀(8t + 1), t in minutes

[p311] Heat flux: ḣ_net = α_c(θ_g-θ_a) + Φ ε_res σ_SB [(θ_g+273)⁴ - (θ_a+273)⁴]

[p312] Temperature increment: Δθ_a = k_sh × (A_m/V) / (ρ c_a) × ḣ_net × Δt

[p313] Time (min)    θ_g (°C)    θ_a (°C)    ḣ_net (W/m²)

[p314] 1       349.2        37.5          9409.5

[p315] 2       444.5        68.2         12290.8

[p316] 5       576.4       185.9         15204.2

[p317] 10       678.4       394.3         14196.8

[p318] 15       738.6       567.0         10568.1

[p319] 20       781.4       686.3          6827.3

[p320] 25       814.6       761.3          4247.8

[p321] 30       841.8       809.1          2807.5

[p322] Steel temperature at 30 minutes: θ_a = 809.1°C

[p323] (900 time steps of 2.0 s)

[p324] 4. Elevated-Temperature Properties

[p325] 4a. Reduction factors (EN 1993-1-2 Annex C, Table C.1, austenitic)

[p326] Interpolation at θ_a = 809.1°C

[p327] Bracketing: 800°C and 900°C

[p328] At 800°C: k_0.2p = 0.20, k_E = 0.63

[p329] At 900°C: k_0.2p = 0.10, k_E = 0.45

[p330] Fraction: (809.1-800)/(900-800) = 0.0907

[p331] k_0.2p,θ = 0.1909 (0.2% proof strength reduction)

[p332] k_E,θ    = 0.6137 (elastic modulus reduction)

[p333] k_2,θ    = 0.2591 (ultimate strength reduction)

[p334] 4b. Elevated-temperature material properties

[p335] f_0.2p,θ = k_0.2p,θ × f_y = 0.1909 × 220.0 = 42.0 MPa

[p336] E_θ = k_E,θ × E_0 = 0.6137 × 200000 = 122736 MPa

[p337] f_u,θ = k_2,θ × f_u = 0.2591 × 520.0 = 134.7 MPa

[p338] 5. Fire Verification

[p339] 5a. Fire partial factor

[p340] γ_M,fi = 1.0 (EN 1993-1-2 Cl 2.3)

[p341] 5b. Cross-section resistance in fire

[p342] N_fi,pl,Rd = A × f_0.2p,θ / γ_M,fi = 1656×42.0/1.0 / 1000 = 69.6 kN

[p343] M_fi,c,Rd = W_pl,y × f_0.2p,θ / γ_M,fi = 51432×42.0/1.0 / 10⁶ = 2.16 kNm

[p344] 5c. Fire buckling resistance

[p345] EN 1993-1-2 Cl 4.2.3.2, adapted for stainless steel

[p346] α_fi = 0.65√(235/f_y) = 0.65×√(235/220.0) = 0.6718

[p347] Fire slenderness: λ̄_θ = λ̄ × √(k_0.2p,θ / k_E,θ)

[p348] √(k_0.2p,θ/k_E,θ) = √(0.1909/0.6137) = 0.5578

[p349] λ̄_y,θ = 0.8184 × 0.5578 = 0.4565

[p350] λ̄_z,θ = 1.4508 × 0.5578 = 0.8092

[p351] Strong axis (y-y):

[p352] Φ_y,θ = 0.5[1 + 0.6718×0.4565 + 0.4565²] = 0.7575

[p353] χ_y,fi = 1/[Φ + √(Φ²-λ̄²)] = 0.7342

[p354] Weak axis (z-z):

[p355] Φ_z,θ = 0.5[1 + 0.6718×0.8092 + 0.8092²] = 1.0992

[p356] χ_z,fi = 1/[Φ + √(Φ²-λ̄²)] = 0.5425

[p357] Governing χ_fi = min(0.7342, 0.5425) = 0.5425

[p358] N_b,fi,Rd = χ_fi × A × f_0.2p,θ / γ_M,fi = 0.5425×1656×42.0/1.0/1000

[p359] = 37.7 kN

[p360] 5d. Fire interaction check

[p361] EN 1993-1-2 Cl 4.2.3.5: interaction for combined N + M in fire

[p362] β_M = 1.8 - 0.7ψ = 1.8 (linear moment, ψ = 0)

[p363] μ_y = (1.2×1.8 - 3)×0.4565 + 0.44×1.8 - 0.29

[p364] = (-0.84)×0.4565 + 0.50

[p365] = 0.1185 → μ_y = 0.1185 (capped at 0.8)

[p366] k_y,fi = 1 - μ_y × N_fi,Ed / (χ_y,fi A f_0.2p,θ/γ_M,fi)

[p367] = 1 - 0.1185 × 13.0 / 51.1 = 0.9698

[p368] N_fi,Ed / N_b,fi,Rd = 13.0 / 37.7 = 0.3445

[p369] k_y,fi × M_fi,Ed / M_fi,c,Rd = 0.9698 × 0.520 / 2.16 = 0.2334

[p370] Sum = 0.5779

[p371] Fire interaction (30 min)                57.8%  ADEQUATE

[p372] 5e. Thermal analysis notes

[p373] Integration scheme: explicit forward Euler, Δt = 2.0 s (900 steps)

[p374] Specific heat: c_a = 500.0 J/(kg·K), constant (EN 1993-1-2 Annex C)

[p375] Section factor: A_m/V = 181.2 m⁻¹ (4-sided exposure, no shadow)

[p376] Emissivity: ε_res = 0.2 (given), configuration factor Φ = 1.0

[p377] Rounding: temperatures carried to full floating-point precision

[p378] Final gas temperature: θ_g(30 min) = 841.8°C

[p379] Final steel temperature: θ_a = 809.1°C

[p380] 6. Summary

[p381] Summary Table

[p382] Ambient cross-section N      N_Ed/N_pl,Rd      = 5.6%  ADEQUATE

[p383] Ambient cross-section M      M_Ed/M_c,Rd       = 7.2%  ADEQUATE

[p384] Ambient flexural buckling    N_Ed/N_b,Rd        = 16.2%  ADEQUATE

[p385] Ambient interaction          Σ                  = 24.9%  ADEQUATE

[p386] Fire temperature (30 min)    θ_a                = 809.1°C

[p387] Fire interaction             Σ                  = 57.8%  ADEQUATE

[p388] Governing: fire interaction at 57.8%

[p389] 100×50×6 RHS in 1.4401 stainless steel: ADEQUATE for ambient and 30-min fire

[p390] References

[p391] Design Manual for Structural Stainless Steel, 3rd Edition (DM3)

[p392] DM3 Table 3.1, 3.2 — Material properties for 1.4401

[p393] DM3 Table 6.1 — Buckling curve parameters

[p394] EN 1993-1-1:2005 — Cl 6.2.4, 6.2.5, 6.3.1 (flexural buckling)

[p395] EN 1993-1-2:2005 — Cl 4.2.3.2, 4.2.3.5 (fire buckling and interaction)

[p396] EN 1993-1-2:2005 — Annex C, Table C.1 (stainless steel reduction factors)

[p397] EN 1993-1-2:2005 — Cl 3.2.1 (standard fire curve)

[p398] BS EN 1990:2002 + UK NA — Load combinations

[p399] BS EN 1991-1-2:2002 — Fire action combinations

[p400] 