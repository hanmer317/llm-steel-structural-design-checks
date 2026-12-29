[p140] C022: Fin Plate Tying Resistance

[p141] Design Approach

[p142] Verification route: Tying resistance of a fin plate connection per BS EN 1993-1-8 and SCI P358, checking: fin plate (net section, bearing, block tearing), bolt tension, beam web (net section, bearing, block tearing), and column web.

[p143] Connection Details

[p144] Supported beam: 406 × 178 × 74 UKB S275 (t_w = 9.5 mm)

[p145] Supporting column: 305 × 305 × 137 UKC S275 (t_wc = 13.8 mm)

[p146] Fin plate: 100 × 10 mm S275

[p147] Bolts: 4 No. M20 grade 8.8 (d₀ = 22 mm, A_s = 245 mm², f_ub = 800 N/mm²)

[p148] Welds: 8 mm leg fillet

[p149] F_Ed = 175 kN (tying force)

[p150] e₁ = 40 mm, p₁ = 70 mm, e₂ = 50 mm; beam end distance = 40 mm

[p151] Fin Plate Tying Resistance

[p152] (a) Net section (Eq 6.7): A_net = (100 − 22) × 10 = 780 mm² N_u,Rd = 0.9 × 780 × 410 / 1.25 = 230.3 kN > 175 kN ✓

[p153] (b) Bolt tension (Table 3.4): F_t,Rd = 0.9 × 800 × 245 / 1.25 = 141.1 kN/bolt F_t,Rd,group = 4 × 141.1 = 564.5 kN > 175 kN ✓

[p154] (c) Bearing on plate (horizontal, Table 3.4): α_b = min(e₂/(3d₀), f_ub/f_u, 1.0) = min(0.758, 1.95, 1.0) = 0.758 k₁ = min(2.8×40/22 − 1.7, 2.5) = 2.5 F_b,Rd = 2.5 × 0.758 × 410 × 20 × 10 / 1.25 = 124.2 kN/bolt Total = 4 × 124.2 = 497.0 kN > 175 kN ✓

[p155] (d) Block tearing (§3.10.2): A_nt = (50 − 11) × 10 = 390 mm²; A_nv = (290 − 4×22) × 10 = 2020 mm² V_eff,1,Rd = 410×390/1.25 + 275×2020/(√3×1.0) = 127.9 + 320.7 = 448.6 kN > 175 kN ✓

[p156] Governing plate resistance: 230.3 kN (net section)

[p157] Supported Beam Web

[p158] (a) Net section: A_net = 9.5 × (290 − 4×22) = 1919 mm² N_u,Rd = 0.9 × 1919 × 410 / 1.25 = 566.5 kN ✓

[p159] (b) Bearing (horizontal): α_b = 40/(3×22) = 0.606; k₁ = 2.5 F_b,Rd = 2.5 × 0.606 × 410 × 20 × 9.5 / 1.25 = 94.4 kN/bolt Total = 4 × 94.4 = 377.7 kN ✓

[p160] (c) Block tearing: A_nt = 275.5 mm², A_nv = 1919 mm² V_eff,1,Rd = 395.0 kN ✓

[p161] Governing beam web resistance: 377.7 kN (bearing)

[p162] Supporting Column Web

[p163] b_eff = 290 mm (fin plate connection height) F_t,wc,Rd = 290 × 13.8 × 275 / 1.0 = 1100.5 kN ≫ 175 kN ✓

[p164] Conclusion

[p165] All components are adequate for the 175 kN tying force. The governing resistance is the fin plate net section at 230.3 kN (76% utilisation). The connection has significant reserve capacity in bolt tension (564.5 kN), beam web (377.7 kN) and column web (1100.5 kN).

[p166] 