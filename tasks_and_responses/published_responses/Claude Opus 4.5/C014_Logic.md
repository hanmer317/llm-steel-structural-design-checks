[p250] Task 3 — C014: Beam-Column — 457×191×67 UKB S355

[p251] F_d,1 = 92 kN (mid-span), F_d,2 = 1.8 kN/m (UDL), N_Ed = 1100 kN, L = 6.0 m, mid-span restraint at B

[p252] 

[p253] 1. Verification Route

[p254] 1) Section properties; 2) Classification under combined N+M; 3) Design moments; 4) Flexural buckling; 5) LTB (3 m segments); 6) Interaction Eq 6.61/6.62

[p255] 

[p256] 2. Numerical Calculations

[p257] Section Properties — 457×191×67 UKB (SCI P363)

[p258] Property

[p259] Value

[p260] Property

[p261] Value

[p262] h

[p263] 453.4 mm

[p264] b

[p265] 189.9 mm

[p266] t_w

[p267] 8.5 mm

[p268] t_f

[p269] 12.7 mm

[p270] A

[p271] 85.5 cm²

[p272] I_y

[p273] 29 380 cm⁴

[p274] I_z

[p275] 1452 cm⁴

[p276] i_y

[p277] 18.5 cm

[p278] i_z

[p279] 4.12 cm

[p280] W_pl,y

[p281] 1470 cm³

[p282] W_el,y

[p283] 1296 cm³

[p284] I_T

[p285] 37.1 cm⁴

[p286] I_w

[p287] 0.705 dm⁶

[p288] d

[p289] 407.6 mm

[p290] 

[p291] S355: f_y = 355 MPa, ε = 0.814, γ_M0 = γ_M1 = 1.0

[p292] 

[p293] Design Forces

[p294] R_A = R_C = 92/2 + 1.8×6.0/2 = 46 + 5.4 = 51.4 kN

[p295] M_y,Ed (mid-span) = 51.4×3.0 − 1.8×3.0²/2 = 154.2 − 8.1 = 146.1 kN·m

[p296] N_Ed = 1100 kN (compression)

[p297] 

[p298] Cross-Section Classification

[p299] Flange: c_f/t_f = 80.5/12.7 = 6.34 < 9ε = 7.33 → Class 1

[p300] Web under combined N+M:

[p301] α = 0.5 + 1100×10³/(2×407.6×8.5×355) = 0.947

[p302] Stress ratio ψ = σ₂/σ₁ = 16.0/241.4 = 0.066

[p303] Class 3 limit: 42ε/(0.67+0.33×0.066) = 34.19/0.692 = 49.4

[p304] c_w/t_w = 47.95 < 49.4 → Web Class 3

[p305] Cross-section is Class 3 → use W_el,y.

[p306] 

[p307] Flexural Buckling

[p308] h/b = 2.39 > 2 → y-y: Curve a (α=0.21), z-z: Curve b (α=0.34)

[p309] λ₁ = π√(210000/355) = 76.4

[p310] 

[p311] Major axis: L_cr,y = 6000 mm

[p312] λ̄_y = (6000/185)/76.4 = 0.424

[p313] χ_y = 0.945; N_b,Rd,y = 0.945×8550×355 = 2868 kN

[p314] 

[p315] Minor axis: L_cr,z = 3000 mm (mid-span restraint)

[p316] λ̄_z = (3000/41.2)/76.4 = 0.953

[p317] χ_z = 0.627; N_b,Rd,z = 0.627×8550×355 = 1903 kN

[p318] 

[p319] LTB (3.0 m segment, ψ = 0, C₁ = 1.77)

[p320] M_cr = 1.77 × 3.342×10⁶ × 239.9 = 1419 kN·m

[p321] λ̄_LT = √(460.1×10⁶/1419×10⁶) = 0.570

[p322] h/b > 2 → Curve c (α_LT = 0.49)

[p323] χ_LT = 0.903; f = 0.889; χ_LT,mod = 1.016 → cap at 1.0

[p324] M_b,Rd = 1.0 × 1296×10³ × 355 = 460.1 kN·m

[p325] 

[p326] Interaction Formulae (Annex B)

[p327] C_my = 0.60

[p328] k_yy = 0.60 × [1+(0.424−0.2)×1100/2868] = 0.652

[p329] k_zy = 0.921

[p330] 

[p331] Eq 6.61:

[p332] 1100/2868 + 0.652×146.1/460.1 = 0.384 + 0.207 = 0.591 ≤ 1.0  ✓

[p333] 

[p334] Eq 6.62:

[p335] 1100/1903 + 0.921×146.1/460.1 = 0.578 + 0.292 = 0.870 ≤ 1.0  ✓

[p336] 

[p337] 3. Conclusions

[p338] Both interaction equations satisfied. Eq 6.62 governs (0.870). The 457×191×67 UKB in S355 is ADEQUATE. Cross-section is Class 3; governing mode is minor-axis buckling + major-axis bending.

[p339] 