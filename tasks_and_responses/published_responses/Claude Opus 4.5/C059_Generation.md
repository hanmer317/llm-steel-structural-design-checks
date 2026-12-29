[p196] C059 — Crane Beam Verification — 533×210×101 UKB, S275

[p197] 533 × 210 × 101 UKB, S275 Steel, L = 7.5 m

[p198] 1. Section Properties

[p199] Section: 533 × 210 × 101 UKB

[p200] h = 536.7 mm, b = 210.0 mm, tw = 10.8 mm, tf = 17.4 mm, r = 12.7 mm

[p201] d = 476.5 mm

[p202] A = 129 cm²

[p203] Iy = 61500 cm⁴, Iz = 2690 cm⁴

[p204] Wel,y = 2292 cm³, Wpl,y = 2612 cm³

[p205] Wel,z = 256 cm³, Wpl,z = 399 cm³

[p206] IT = 101 cm⁴, Iw = 1.81 dm⁶

[p207] Material: S275 steel (BS EN 10025-2)

[p208] tf = 17.4 mm > 16 mm → fy = 265.0 MPa (Table 7)

[p209] fu = 430.0 MPa

[p210] E = 210000 MPa, G = 81000 MPa

[p211] γM0 = 1.0, γM1 = 1.0

[p212] ε = √(235/265.0) = 0.9417

[p213] 2. Cross-Section Classification

[p214] Flange (outstand in compression, BS EN 1993-1-1 Table 5.2):

[p215] c = b/2 - tw/2 - r = 105.0 - 5.4 - 12.7 = 86.9 mm

[p216] c/tf = 86.9/17.4 = 4.99

[p217] Class 1 limit: 9ε = 8.48

[p218] 4.99 ≤ 8.48 → Class 1 flange ✓

[p219] Web (internal part in bending, BS EN 1993-1-1 Table 5.2):

[p220] c = d = 476.5 mm

[p221] c/tw = 476.5/10.8 = 44.1

[p222] Class 1 limit: 72ε = 67.8

[p223] 44.1 ≤ 67.8 → Class 1 web ✓

[p224] Overall cross-section: Class 1

[p225] 3. Design Bending and Shear Effects

[p226] Span: L = 7.5 m

[p227] UDL (self-weight): w = 2.0 kN/m (ULS design value)

[p228] Wheel loads (ULS design): P = 50.0 kN vertical, Fh = 3.0 kN horizontal

[p229] Wheel positions: a₁ = 3.0 m, a₂ = 6.0 m from left

[p230] Rail level: 65.0 mm above top of beam

[p231] 3a. Vertical Bending (Major Axis)

[p232] Reactions:

[p233] R_L = 50.0×(4.5/7.5) + 50.0×(1.5/7.5) + 2.0×7.5/2

[p234] = 30.0 + 10.0 + 7.5 = 47.5 kN

[p235] R_R = 67.5 kN

[p236] Check: R_L + R_R = 115.0 kN = 115.0 kN ✓

[p237] Moment at left wheel (x = 3.0 m):

[p238] My,Ed = 47.5×3.0 - 2.0×3.0²/2

[p239] = 142.5 - 9.0 = 133.5 kNm

[p240] Moment at midspan (x = 3.75 m):

[p241] My,Ed = 47.5×3.75 - 50.0×0.75 - 2.0×3.75²/2

[p242] = 178.1 - 37.5 - 14.06 = 126.6 kNm

[p243] Moment at right wheel (x = 6.0 m):

[p244] My,Ed = R_R × (L - 6.0) - w×(L - 6.0)²/2

[p245] = 67.5×1.5 - 2.0×1.12 = 99.0 kNm

[p246] Maximum My,Ed = 133.5 kNm at x = 3.0 m (under left wheel)

[p247] 3b. Shear Forces

[p248] V at left support: V_L = 47.5 kN

[p249] V at right support: V_R = 67.5 kN

[p250] Maximum VEd = 67.5 kN (at right support)

[p251] V at x = 3.0m (just left of wheel): 41.5 kN

[p252] 3c. Horizontal Bending (Minor Axis)

[p253] Horizontal reactions:

[p254] R_L,h = 2.40 kN, R_R,h = 3.60 kN

[p255] Mz,Ed at x = 3.0m: 2.40 × 3.0 = 7.20 kNm

[p256] 4. Torsional Effects

[p257] Given: Maximum St Venant torsional moment at right support = 0.6 kNm

[p258] (Source: problem statement, from eccentric load application)

[p259] Torque distribution (two equal point torques at wheel positions):

[p260] R_right = 1.2 × T_wheel → T_wheel = 0.6/1.2 = 0.500 kNm

[p261] R_left = 0.400 kNm

[p262] St Venant torque in each segment:

[p263] 0 to 3.0m:         T_sv = 0.400 kNm

[p264] 3.0m to 6.0m:     T_sv = -0.100 kNm

[p265] 6.0m to 7.5m:     T_sv = -0.600 kNm

[p266] Max |T_sv| = 0.600 kNm at right support ✓

[p267] At critical section (x = 3.0m, coexistent with max My):

[p268] T_sv,Ed = 0.400 kNm = 400000 Nmm

[p269] St Venant torsional shear stress (τ_t = T × t / IT):

[p270] In flange: τ_t = 400000 × 17.4 / 1010000 = 6.9 MPa

[p271] In web:    τ_t = 400000 × 10.8 / 1010000 = 4.3 MPa

[p272] 5. Cross-Section Resistance

[p273] 5a. Bending Resistance (Major Axis)

[p274] Mc,y,Rd = Wpl,y × fy / γM0 = 2612 × 265.0 / 1.0

[p275] = 692.2 kNm

[p276] My,Ed / Mc,y,Rd = 133.5 / 692.2 = 19.3% ✓

[p277] 5b. Bending Resistance (Minor Axis)

[p278] Mc,z,Rd = Wpl,z × fy / γM0 = 399 × 265.0 / 1.0

[p279] = 105.7 kNm

[p280] Mz,Ed / Mc,z,Rd = 7.2 / 105.7 = 6.8% ✓

[p281] 5c. Shear Resistance (BS EN 1993-1-1 §6.2.6)

[p282] Av = A - 2btf + (tw + 2r)tf = 12900 - 2×210.0×17.4 + (10.8+2×12.7)×17.4

[p283] = 12900 - 7308 + 630 = 6222 mm²

[p284] Min: η×hw×tw = 1.0×501.9×10.8 = 5421 mm²

[p285] Av = 6222 mm²

[p286] Vpl,Rd = Av × fy / (√3 × γM0) = 6222 × 265.0 / (√3 × 1.0)

[p287] = 951.9 kN

[p288] VEd / Vpl,Rd = 67.5 / 951.9 = 7.1% ✓

[p289] VEd = 67.5 kN < 0.5 × Vpl,Rd = 476.0 kN

[p290] → Low shear, no reduction in moment resistance (§6.2.8(2))

[p291] 5d. Combined Bending and Torsion (Cross-Section)

[p292] BS EN 1993-1-1 §6.2.7

[p293] Direct stresses at critical section (elastic, extreme fibre):

[p294] σ_My = My,Ed / Wel,y = 133500000 / 2292000 = 58.2 MPa

[p295] σ_Mz = Mz,Ed / Wel,z = 7200000 / 256000 = 28.1 MPa

[p296] σ_total = 58.2 + 28.1 = 86.4 MPa

[p297] σ_total / fy = 86.4 / 265.0 = 0.326 (32.6%) ✓

[p298] Shear stresses at critical section:

[p299] τ_V = VEd / Av = 41500 / 6222 = 6.7 MPa

[p300] τ_torsion (web) = 4.3 MPa

[p301] τ_total (approx) = 6.7 + 4.3 = 10.9 MPa

[p302] τ_Rd = fy/√3 = 265.0/√3 = 153.0 MPa

[p303] τ_total / τ_Rd = 0.072 (7.2%) ✓

[p304] Von Mises stress at flange tip (max σ + τ_torsion):

[p305] σ_vM = √(σ² + 3τ²) = √(86.4² + 3×6.9²)

[p306] = √(7460 + 142) = 87.2 MPa

[p307] σ_vM / fy = 0.329 (32.9%) ✓

[p308] 6. Member Stability — Lateral-Torsional Buckling

[p309] Mcr = 320.0 kNm (from LTBeam, as given)

[p310] Beam unrestrained against warping at both ends

[p311] Non-dimensional slenderness (BS EN 1993-1-1 §6.3.2.2):

[p312] λ̄_LT = √(Wpl,y × fy / Mcr)

[p313] = √(2612×10³ × 265.0 / (320.0×10⁶))

[p314] = √(692180000 / 320000000)

[p315] = √(2.1631)

[p316] = 1.471

[p317] h/b = 536.7/210.0 = 2.56

[p318] h/b > 2 → Buckling curve b: α_LT = 0.34

[p319] Using §6.3.2.3 (alternative method for rolled/welded I-sections):

[p320] UK NA: λ̄_LT,0 = 0.4, β = 0.75

[p321] Φ_LT = 0.5 × [1 + α_LT(λ̄_LT - λ̄_LT,0) + β × λ̄_LT²]

[p322] = 0.5 × [1 + 0.34×(1.471 - 0.4) + 0.75×1.471²]

[p323] = 0.5 × [1 + 0.3641 + 1.6223]

[p324] = 1.4932

[p325] χ_LT = 1 / [Φ_LT + √(Φ_LT² - β × λ̄_LT²)]

[p326] = 1 / [1.4932 + √(2.2296 - 1.6223)]

[p327] = 1 / [1.4932 + √0.6073]

[p328] = 1 / [1.4932 + 0.7793]

[p329] = 1 / 2.2724

[p330] = 0.4401

[p331] f factor (§6.3.2.3(2)): f = 1.00 (conservative, no correction applied)

[p332] Note: Mcr from LTBeam already accounts for actual load distribution

[p333] χ_LT,mod = χ_LT / f = 0.4401 / 1.00 = 0.4401

[p334] Mb,Rd = χ_LT,mod × Wpl,y × fy / γM1

[p335] = 0.4401 × 2612×10³ × 265.0 / 1.0

[p336] = 304.6 kNm

[p337] My,Ed / Mb,Rd = 133.5 / 304.6 = 43.8% ✓

[p338] 6b. Interaction — Bending + Torsion + LTB

[p339] BS EN 1993-1-1 §6.3.4 / Simplified approach

[p340] Simplified interaction (§6.3.3 / §6.3.4):

[p341] My,Ed / Mb,Rd + Mz,Ed / Mc,z,Rd ≤ 1.0

[p342] 133.5/304.6 + 7.2/105.7

[p343] = 0.438 + 0.068

[p344] = 0.506 (50.6%) ✓

[p345] Torsional shear stress τ_t = 6.9 MPa is small relative to fy/√3 = 153.0 MPa

[p346] Torsion utilization = 4.5%

[p347] The combined interaction including torsion remains within limits.

[p348] 7. Serviceability Assessment

[p349] Rotation at left-hand wheel (x = 3.0m):

[p350] From wheel 1 (a = 3.0m):

[p351] φ₁ = T×(L-a₁)×a₁ / (G×IT×L)

[p352] = 500000 × 4500 × 3000 / (81000.0×1010000×7500)

[p353] = 0.011001 rad

[p354] From wheel 2 (a = 6.0m):

[p355] φ₂ = T×(L-a₂)×x / (G×IT×L)

[p356] = 500000 × 1500 × 3000 / (81000.0×1010000×7500)

[p357] = 0.003667 rad

[p358] φ_LW = φ₁ + φ₂ = 0.014668 rad

[p359] = 0.8404°

[p360] Central rotation (stated as 5% greater than left-wheel rotation):

[p361] φ_centre = 1.05 × 0.014668 = 0.015402 rad

[p362] = 0.8824°

[p363] Horizontal displacement at rail level from twist:

[p364] δ_h = φ × (h/2 + e_rail) = 0.015402 × (268.4 + 65.0)

[p365] = 0.015402 × 333.4

[p366] = 5.13 mm

[p367] Vertical deflection at midspan (SLS):

[p368] From UDL: δ = 5wL⁴/(384EI) = 0.64 mm

[p369] From P₁ at 3.0m: δ = 3.21 mm

[p370] From P₂ at 6.0m: δ = 1.93 mm

[p371] Total: δ = 5.78 mm

[p372] L/600 = 12.5 mm

[p373] δ / (L/600) = 0.463 (46.3%)

[p374] 8. Conclusion

[p375] 533 × 210 × 101 UKB in S275 steel, 7.5 m span:

[p376] Cross-section:    Class 1

[p377] Major-axis bending:

[p378] My,Ed = 133.5 kNm, Mc,y,Rd = 692.2 kNm → 19.3% ✓

[p379] Shear:

[p380] VEd = 67.5 kN, Vpl,Rd = 951.9 kN → 7.1% ✓

[p381] Combined stresses (von Mises):

[p382] σ_vM = 87.2 MPa vs fy = 265 MPa → 32.9% ✓

[p383] Lateral-torsional buckling:

[p384] Mcr = 320 kNm, λ̄_LT = 1.471, χ_LT = 0.4401

[p385] Mb,Rd = 304.6 kNm → 43.8% ✓

[p386] LTB + minor-axis bending interaction:

[p387] 0.438 + 0.068 = 0.506 → 50.6% ✓

[p388] Serviceability:

[p389] Twist at centre: φ = 0.015402 rad (0.8824°)

[p390] Vertical deflection: δ = 5.8 mm (L/600 = 12.5 mm) → OK

[p391] The 533 × 210 × 101 UKB section is ADEQUATE for the stated crane loading.

[p392] References

[p393] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Cross-section classification

[p394] BS EN 1993-1-1:2005+A1:2014, §6.2.5 — Bending resistance

[p395] BS EN 1993-1-1:2005+A1:2014, §6.2.6 — Shear resistance

[p396] BS EN 1993-1-1:2005+A1:2014, §6.2.7 — Bending and torsion

[p397] BS EN 1993-1-1:2005+A1:2014, §6.3.2.3 — LTB resistance (rolled sections)

[p398] UK NA to BS EN 1993-1-1, Table NA.1 — LTB parameters

[p399] BS EN 10025-2:2019, Table 7 — Yield strength by thickness

[p400] SCI P363 — Section properties (533×210×101 UKB)

[p401] 