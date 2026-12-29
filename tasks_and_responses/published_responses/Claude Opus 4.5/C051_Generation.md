[p232] C051 — Lattice Chord: 150×150×5 SHS S355

[p233] Problem Definition

[p234] Verify the adequacy of a hot-finished 150×150×5 SHS in S355 steel as the top chord of a lattice girder. Laterally restrained at A, B and C (A-B = B-C = 1800 mm). Design actions: NEd = 525 kN (compression), MEd = 10.1 kNm (reversed: +10.1 at A, −10.1 at B, +10.1 at C), VEd = 11.2 kN. Lcr,y = 3600 mm, Lcr,z = 1800 mm. η = 1.0 for shear buckling check.

[p235] 2.1 Design Actions and Internal Forces

[p236] NEd = 525 kN (compression, constant between A and C)

[p237] MEd = 10.1 kNm (reversed curvature: +10.1 at A, −10.1 at B, +10.1 at C)

[p238] VEd = 11.2 kN

[p239] Concentrated forces: FA,d = FB,d = FC,d = 22.4 kN

[p240] 2.2 Section and Material Properties

[p241] 150×150×5 SHS, hot-finished S355 (Blue Book values):

[p242] h = b = 150 mm, t = 5.0 mm, r_ext = 1.5t = 7.5 mm

[p243] A = 2,850 mm², Iy = Iz = 1,040 cm⁴

[p244] Wel,y = 139 cm³, Wpl,y = 164 cm³

[p245] Av = A × h/(b + h) = 2,850 × 150/300 = 1,425 mm² (BS EN 1993-1-1 §6.2.6(3)(g))

[p246] fy = 355 N/mm² (t ≤ 16 mm), E = 210,000 N/mm²

[p247] 2.3 Cross-Section Classification

[p248] ε = √(235/355) = 0.8136

[p249] c = h − 3t = 150 − 15 = 135 mm; c/t = 135/5 = 27.0

[p250] Class limits (Table 5.2, internal, compression): Class 1 ≤ 33ε = 26.8, Class 2 ≤ 38ε = 30.9

[p251] c/t = 27.0 > 26.8 but ≤ 30.9 → Class 2 (plastic section modulus applicable)

[p252] Shear buckling (§6.2.6(6)): hw/t = (150 − 10)/5 = 28.0 ≤ 72ε/η = 58.6 → No shear buckling check required ✓

[p253] 2.4 Partial Factors

[p254] γM0 = 1.0, γM1 = 1.0 (UK NA)

[p255] 2.5 Cross-Section Resistance

[p256] Shear: Vpl,Rd = 1,425 × (355/√3) / 1.0 / 10³ = 292.1 kN

[p257] VEd/Vpl,Rd = 11.2/292.1 = 3.8% — low shear, no reduction required ✓

[p258] Axial: Npl,Rd = 2,850 × 355 / 1.0 / 10³ = 1,011.8 kN

[p259] Bending: Mpl,Rd = 164,000 × 355 / 10⁶ = 58.2 kNm

[p260] Combined N + M (§6.2.9.1(5)):

[p261] n = 525/1,011.8 = 0.519; aw = (2,850 − 1,500)/2,850 = 0.474

[p262] MN,Rd = 58.2 × (1 − 0.519)/(1 − 0.5 × 0.474) = 36.7 kNm

[p263] MEd/MN,Rd = 10.1/36.7 = 27.5% → ADEQUATE ✓

[p264] 2.6 Member Stability

[p265] BS EN 1993-1-1 §6.3.3: Combined compression + uniaxial bending (Mz = 0).

[p266] No LTB for closed sections → χLT = 1.0.

[p267] Flexural buckling:

[p268] Ncr,y = π² × 210,000 × 10,400,000 / 3,600² = 1,663.2 kN (in-plane, full chord)

[p269] Ncr,z = π² × 210,000 × 10,400,000 / 1,800² = 6,652.8 kN (out-of-plane, between restraints)

[p270] λ̄y = √(2,850 × 355 / 1,663,211) = 0.780

[p271] λ̄z = √(2,850 × 355 / 6,652,844) = 0.390

[p272] Buckling curve a (hot-finished SHS): α = 0.21

[p273] y-axis: Φ = 0.865, χy = 0.807

[p274] z-axis: Φ = 0.596, χz = 0.955

[p275] Interaction factors (Annex B):

[p276] Moment ratio ψ = −1.0 (reversed curvature between A and B):

[p277] Cmy = max(0.6 + 0.4 × (−1.0), 0.4) = 0.4 (Table B.3)

[p278] ny = 525/(0.807 × 1,011.8) = 0.643

[p279] kyy = 0.4 × min[1 + (0.780 − 0.2) × 0.643, 1 + 0.8 × 0.643] = 0.4 × min[1.373, 1.514] = 0.549

[p280] kzy = 0.6 × kyy = 0.330

[p281] Eq 6.61: NEd/(χy·NRk/γM1) + kyy·MEd/(χLT·My,Rk/γM1)

[p282] = 0.643 + 0.549 × 10.1/58.2 = 0.643 + 0.095 = 0.738 ≤ 1.0 ✓

[p283] Eq 6.62: NEd/(χz·NRk/γM1) + kzy·MEd/(χLT·My,Rk/γM1)

[p284] = 0.543 + 0.330 × 10.1/58.2 = 0.543 + 0.057 = 0.600 ≤ 1.0 ✓

[p285] Conclusion

[p286] The 150×150×5 SHS S355 is ADEQUATE as the top chord. Cross-section is Class 2. The governing check is member stability Eq 6.61 at 73.8%. The reversed curvature moment (Cmy = 0.4) significantly reduces the interaction demand compared to a uniform moment. The out-of-plane check (Eq 6.62 = 0.600) benefits from the shorter buckling length Lcr,z = 1800 mm.