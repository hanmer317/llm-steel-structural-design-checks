[p160] C026: Column Splice with Net Tension

[p161] 

[p162] Design Approach

[p163] Same splice geometry as C025 but with My,Ed = 110 kNm producing tension in the flange cover plates. Comprehensive checks: plate resistance, bolt group, minimum resistance, and tying.

[p164] Standards: BS EN 1993-1-8:2005, UK NA, SCI P358 §4.6, BS EN 1991-1-7 (tying).

[p165] Design Actions

[p166] Action

[p167] Value

[p168] NEd,G

[p169] 760 kN

[p170] NEd

[p171] 1630 kN

[p172] My,Ed

[p173] 110 kNm

[p174] VEd

[p175] 60 kN

[p176] 2.1 Detailing

[p177] Same geometry as C025 — all checks satisfied. Packing reduction βp = 0.720.

[p178] 2.2 Tensile Demand in Flange Cover Plates

[p179] Lever arm: z = h − tf = 254.1 − 14.2 = 239.9 mm

[p180] Engineering interpretation: In a bearing splice, axial compression transfers by direct bearing. The moment creates a couple in the cover plates. Tensile demand = My,Ed/z.

[p181] Fcp = My,Ed/z = 110×10³/239.9 = 458.5 kN (TENSION)

[p182] Cross-check: NEd/2 = 815.0 kN compression per flange; net = 815.0−458.5 = 356.5 kN (compression). Although the flange is in net compression, the cover plate develops 458.5 kN tension because bearing contact carries all compression.

[p183] 2.3 Plate Resistance

[p184] Gross section: Npl,Rd = 250×12×275/10³ = 825.0 kN

[p185] Net section: Anet = (250−2×22)×12 = 2472 mm²; Nu,Rd = 0.9×2472×410/1.25/10³ = 729.7 kN

[p186] Block tearing (BS EN 1993-1-8 §3.10.2, Eq 3.9):

[p187] Ant = (150−22)×12 = 1536 mm²; Anv = 2×(40+160−33)×12 = 4008 mm²

[p188] Veff,1,Rd = 410×1536/1250 + 275×4008/(√3×1000) = 503.8 + 636.4 = 1140.2 kN

[p189] Governing: min(825.0, 729.7, 1140.2) = 729.7 kN (net section)

[p190] 458.5/729.7 = 62.8% → ADEQUATE ✓

[p191] 2.4 Bolt Group Resistance

[p192] 4 bolts on upper side, packing 30 mm:

[p193] Bolt shear: Fv,Rd = 94.1 kN/bolt → with packing: 67.7 kN → Total = 271.0 kN

[p194] Bearing on plate: 2×119.3+2×196.8 = 632.1 kN

[p195] Bearing on column: 2×175.6+2×289.7 = 930.5 kN

[p196] Governing: min(271.0, 632.1, 930.5) = 271.0 kN (bolt shear)

[p197] 458.5/271.0 = 169.2% → NOT ADEQUATE ✗

[p198] 2.5 Minimum Resistance

[p199] Ff,comp = NEd/2 + My,Ed/z = 815.0 + 458.5 = 1273.5 kN

[p200] Minimum = 0.25 × 1273.5 = 318.4 kN

[p201] Governing demand = max(458.5, 318.4) = 458.5 kN

[p202] Utilisation = 458.5/271.0 = 169.2% → NOT ADEQUATE ✗

[p203] 2.6 Tying Resistance

[p204] Tying force Ti = 0.8(gk+ψ₁·qk)·s·L per BS EN 1991-1-7 — requires frame layout data not provided (storey heights, bay dimensions, floor loads, ψ₁).

[p205] Available bolt tension: Ft,Rd = 0.9×800×245/1.25/10³ = 141.1 kN/bolt; 4 bolts = 564.5 kN.

[p206] Conclusion

[p207] The splice develops 458.5 kN tension from the 110 kNm moment. Cover plate net section (729.7 kN) is adequate, but bolt group (271.0 kN with packing reduction) is insufficient.

[p208] → SPLICE IS NOT ADEQUATE (169.2% utilisation on bolt shear). Tying requires additional data.

[p209] 