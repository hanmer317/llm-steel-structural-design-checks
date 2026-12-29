[p101] C032 — RHS Column Base: 200×100×10 RHS

[p102] Problem Definition

[p103] Check the RHS column base for a 200×100×10 RHS S355 column centrally located on a 400×300×20 mm S275 base plate. Design forces: NEd = 900 kN, VEd = 100 kN. Concrete fck = 30 N/mm², α = 1.5, βj = 2/3. M20 grade 8.8 bolts. 6 mm fillet welds. Contact faces in direct bearing.

[p104] Design Data

[p105] Column: 200×100×10 RHS S355

[p106] h = 200 mm, b = 100 mm, t = 10 mm

[p107] fy = 355 N/mm² (t ≤ 16 mm)

[p108] r_ext = 1.5t = 15 mm (assumed hot-finished, BS EN 10210-2)

[p109] Base plate: 400 × 300 × 20 mm, S275

[p110] fy = 265 N/mm² (16 < tp = 20 ≤ 40 mm), fu = 410 N/mm²

[p111] Concrete: fcd = 0.85 × 30 / 1.5 = 17.00 N/mm²; fjd = (2/3) × 1.5 × 17.00 = 17.00 N/mm²

[p112] 2.1 Required Bearing Area

[p113] Areq = 900 × 10³ / 17.00 = 52,941 mm²

[p114] Available = 400 × 300 = 120,000 mm². Ratio = 0.441 → OK

[p115] 2.2 Effective Bearing Area

[p116] c = 20 × √(265 / (3 × 17.00)) = 20 × 2.2795 = 45.6 mm

[p117] Outer effective rectangle:

[p118] h_eff = min(200 + 91.2, 300) = 291.2 mm

[p119] b_eff = min(100 + 91.2, 400) = 191.2 mm

[p120] Inner hollow of RHS: (200 − 2×10) × (100 − 2×10) = 180 × 80 mm

[p121] Check if hollow fills: shorter half-dimension = 80/2 = 40.0 mm ≤ c = 45.6 mm → hollow completely filled by cantilever expansion from the shorter walls.

[p122] Aeff = 291.2 × 191.2 = 55,668 mm²

[p123] Utilisation = 52,941 / 55,668 = 95.1% → ADEQUATE ✓

[p124] 2.3 Base-Plate Thickness

[p125] σ = 900 × 10³ / 55,668 = 16.17 N/mm² ≤ 17.00 ✓

[p126] mEd = 17.00 × 45.6² / 2 = 17,667 N·mm/mm

[p127] mRd = 265 × 20² / 4 = 26,500 N·mm/mm

[p128] Utilisation = 17,667 / 26,500 = 66.7% → ADEQUATE ✓

[p129] 2.4 Welds

[p130] Compression by direct bearing → welds carry VEd = 100 kN only.

[p131] 6 mm fillet: a = 4.24 mm. fvw,d = 410 / (√3 × 0.85 × 1.25) = 222.8 N/mm²

[p132] Weld length: straight portions 2×(200−30) + 2×(100−30) = 480 mm; corner arcs 4×(π/2)×15 = 94.2 mm; net (less 24 mm): 550.2 mm

[p133] Fw,Rd = 222.8 × 4.24 × 550.2 / 10³ = 520.1 kN

[p134] Utilisation = 100 / 520.1 = 19.2% → ADEQUATE ✓

[p135] Friction: 0.3 × 900 = 270 kN >> 100 kN ✓

[p136] Conclusion

[p137] The RHS column base is ADEQUATE. Governing utilisation is 95.1% (bearing area).

[p138] ---

[p139] 