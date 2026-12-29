[p140] C033 — CHS Column Base: 273×10 CHS

[p141] Problem Definition

[p142] Check the CHS column base for a 273×10 CHS S355 column centrally located on a 400×400×20 mm S275 base plate. Design forces: NEd = 1400 kN, VEd = 100 kN. Concrete fck = 30 N/mm², α = 1.5, βj = 2/3. M20 grade 8.8 bolts. 6 mm fillet welds. Contact faces in direct bearing.

[p143] Design Data

[p144] Column: 273×10 CHS S355

[p145] D = 273 mm, t = 10 mm, R_out = 136.5 mm, R_in = 126.5 mm

[p146] A = π(136.5² − 126.5²) = 8,262 mm²

[p147] fy = 355 N/mm² (t ≤ 16 mm)

[p148] Base plate: 400 × 400 × 20 mm, S275

[p149] fy = 265 N/mm² (16 < tp = 20 ≤ 40 mm), fu = 410 N/mm²

[p150] Concrete: fjd = (2/3) × 1.5 × 17.00 = 17.00 N/mm²

[p151] 2.1 Required Bearing Area

[p152] Areq = 1,400 × 10³ / 17.00 = 82,353 mm²

[p153] Available = 400 × 400 = 160,000 mm². Ratio = 0.515 → OK

[p154] 2.2 Effective Bearing Area

[p155] c = 20 × √(265 / (3 × 17.00)) = 45.6 mm

[p156] For the CHS, the effective area is an annular ring:

[p157] R_eff,out = min(136.5 + 45.6, 200.0) = 182.1 mm (≤ half-plate = 200)

[p158] R_eff,in = max(0, 126.5 − 45.6) = 80.9 mm (unfilled central circle)

[p159] Aeff = π × (182.1² − 80.9²) = π × (33,157 − 6,546) = 83,599 mm²

[p160] Utilisation = 82,353 / 83,599 = 98.5% → ADEQUATE ✓

[p161] 2.3 Base-Plate Thickness

[p162] σ = 1,400 × 10³ / 83,599 = 16.75 N/mm² ≤ 17.00 ✓

[p163] mEd = 17.00 × 45.6² / 2 = 17,667 N·mm/mm

[p164] mRd = 265 × 20² / 4 = 26,500 N·mm/mm

[p165] Utilisation = 17,667 / 26,500 = 66.7% → ADEQUATE ✓

[p166] 2.4 Welds

[p167] Compression by direct bearing → welds carry VEd = 100 kN only.

[p168] 6 mm fillet: a = 4.24 mm. fvw,d = 222.8 N/mm²

[p169] Weld length: π × 273 = 857.7 mm; net (less 24 mm): 833.7 mm

[p170] Fw,Rd = 222.8 × 4.24 × 833.7 / 10³ = 788.0 kN

[p171] Utilisation = 100 / 788.0 = 12.7% → ADEQUATE ✓

[p172] Friction: 0.3 × 1400 = 420 kN >> 100 kN ✓

[p173] Conclusion

[p174] The CHS column base is ADEQUATE. Governing utilisation is 98.5% (bearing area). The 20 mm base plate is adequate (66.7%) and the circumferential fillet welds are satisfactory (12.7%).

[p175] ---

[p176] 