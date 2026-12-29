[p78] C013: Combined Bending and Compression — 203 × 203 × 46 UKC

[p79] Design Approach

[p80] Verification route: Combined axial compression with biaxial bending — cross-section resistance (§6.2.9) and member stability interaction (§6.3.3, Annex B Method 2).

[p81] Standards: BS EN 1993-1-1:2005+A1, UK National Annex.

[p82] Section and Material Properties

[p83] Section: 203 × 203 × 46 UKC (BS EN 10365)

[p84] h = 203.2 mm, b = 203.6 mm, t_w = 7.2 mm, t_f = 11.0 mm, r = 10.2 mm A = 5870 mm², I_y = 4568 cm⁴, I_z = 1548 cm⁴, i_y = 88.2 mm, i_z = 51.3 mm W_pl,y = 497 cm³, W_pl,z = 231 cm³, I_t = 22.2 cm⁴, I_w = 0.143 dm⁶

[p85] Material: S275 (t_f = 11.0 mm ≤ 16 mm): f_y = 275 N/mm²

[p86] Design Actions

[p87] N_Ed = 590 kN (compression), M_y,Ed = 30 kNm, M_z,Ed = 1 kNm L_y,cr = L_z,cr = 5000 mm

[p88] Cross-Section Classification

[p89] ε = √(235/275) = 0.9244

[p90] Flange: c/t_f = 88.0/11.0 = 8.00 ≤ 9ε = 8.32 → Class 1

[p91] Web (combined N+M): α = 0.5(1 + N_Ed/(d·t_w·f_y)) > 1.0 → entire web in compression; c/t_w = 22.33 ≤ 396ε/(13×1−1) = 30.51 → Class 1

[p92] Section is Class 1.

[p93] Cross-Section Resistance (§6.2.9)

[p94] N_pl,Rd = 5870 × 275 / 10³ = 1614.2 kN; n = 590/1614.2 = 0.366 M_pl,y,Rd = 497×10³ × 275 / 10⁶ = 136.7 kNm M_pl,z,Rd = 231×10³ × 275 / 10⁶ = 63.5 kNm

[p95] a_w = min((A − 2bt_f)/A, 0.5) = 0.237

[p96] M_N,y,Rd = 136.7 × (1−0.366)/(1−0.5×0.237) = 98.4 kNm M_N,z,Rd = 61.7 kNm

[p97] Biaxial interaction (Eq 6.41): [30/98.4]² + [1/61.7]^1.83 = 0.094 ≤ 1.0 → ADEQUATE ✓

[p98] Member Stability (§6.3.3)

[p99] λ₁ = 93.9ε = 86.8

[p100] λ̄_y = 5000/(88.2 × 86.8) = 0.653 → curve b (h/b ≤ 1.2): χ_y = 0.810 λ̄_z = 5000/(51.3 × 86.8) = 1.123 → curve c: χ_z = 0.472

[p101] LTB: C₁ = 1.77 (ψ = 0), M_cr = 346.4 kNm, λ̄_LT = 0.628, χ_LT = 0.904

[p102] Interaction factors (Annex B, Table B.2): C_my = 0.6 (ψ = 0); k_yy = 0.723; k_zy = 0.779; k_zz = 1.250; k_yz = 0.750

[p103] Eq 6.61: 590/(0.810×1614.2) + 0.723×30/(0.904×136.7) + 0.750×1/(63.5) = 0.452 + 0.175 + 0.012 = 0.639 ≤ 1.0 ✓

[p104] Eq 6.62: 590/(0.472×1614.2) + 0.779×30/(0.904×136.7) + 1.250×1/(63.5) = 0.774 + 0.189 + 0.020 = 0.983 ≤ 1.0 ✓

[p105] Conclusion

[p106] The 203 × 203 × 46 UKC is adequate for the combined compression and biaxial bending. Eq 6.62 governs at 98.3% utilisation — the member is close to its stability limit, driven primarily by minor-axis buckling with the 590 kN axial compression.

[p107] 