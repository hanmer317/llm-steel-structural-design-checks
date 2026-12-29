[p177] C050 — SHS Member: 150×150×6.3 SHS S355

[p178] Problem Definition

[p179] Verify the adequacy of a hot-finished 150×150×6.3 SHS in S355 steel for combined compression and biaxial bending. Design actions: NEd = 600 kN, My,Ed = 20 kNm, Mz,Ed = 5 kNm. Member length 3500 mm. Moment varies linearly from zero at one end to maximum at the other. Lcr,y = Lcr,z = 3500 mm.

[p180] 2.1 Design Actions

[p181] NEd = 600 kN (compression at both ends)

[p182] My,Ed = 20 kNm (linear: 0 to 20 kNm, ψ = 0)

[p183] Mz,Ed = 5 kNm (linear: 0 to 5 kNm, ψ = 0)

[p184] 2.2 Section and Material Properties

[p185] 150×150×6.3 SHS, hot-finished S355:

[p186] h = b = 150 mm, t = 6.3 mm, r_ext = 1.5t = 9.45 mm

[p187] A = 3,553 mm² (calculated); using Blue Book: I = 1,263 cm⁴, Wpl = 200 cm³, Wel = 168.4 cm³

[p188] fy = 355 N/mm² (t ≤ 16 mm), E = 210,000 N/mm²

[p189] 2.3 Cross-Section Classification

[p190] ε = √(235/355) = 0.8136

[p191] Flat width: c = h − 3t = 150 − 18.9 = 131.1 mm (BS EN 10210, hot-finished)

[p192] c/t = 131.1 / 6.3 = 20.8

[p193] Class limits (Table 5.2, internal element in compression): Class 1 ≤ 33ε = 26.8

[p194] c/t = 20.8 ≤ 26.8 → Class 1

[p195] 2.4 Partial Factors

[p196] γM0 = 1.0, γM1 = 1.0 (UK NA to BS EN 1993-1-1)

[p197] 2.5 Cross-Section Resistance

[p198] Axial: Npl,Rd = A × fy / γM0 = 3,553 × 355 / 1.0 / 10³ = 1,261.4 kN

[p199] Bending: Mpl,y,Rd = Mpl,z,Rd = 200,000 × 355 / 10⁶ = 71.0 kNm

[p200] Combined N + biaxial M (BS EN 1993-1-1 §6.2.9.1(6)):

[p201] n = NEd/Npl,Rd = 600/1,261.4 = 0.4757

[p202] aw = (A − 2bt)/A = (3,553 − 1,890)/3,553 = 0.4681

[p203] MN,y,Rd = 71.0 × (1 − 0.4757)/(1 − 0.5 × 0.4681) = 48.6 kNm

[p204] Biaxial interaction exponent: α = β = 1.66/(1 − 1.13 × 0.4757²) = 2.23

[p205] [My/MN,y]^α + [Mz/MN,z]^β = [20/48.6]^2.23 + [5/48.6]^2.23 = 0.138 + 0.006 = 0.144 ≤ 1.0 ✓

[p206] 2.6 Member Stability

[p207] BS EN 1993-1-1 §6.3.3: Combined compression + biaxial bending.

[p208] No lateral-torsional buckling for closed sections → χLT = 1.0.

[p209] Flexural buckling:

[p210] Ncr,y = Ncr,z = π² × 210,000 × 12,630,000 / 3,500² = 2,136,910 N = 2,136.9 kN

[p211] λ̄y = λ̄z = √(3,553 × 355 / 2,136,910) = 0.768

[p212] Buckling curve a (hot-finished SHS, Table 6.2): α = 0.21

[p213] Φ = 0.5 × [1 + 0.21 × (0.768 − 0.2) + 0.768²] = 0.855

[p214] χy = χz = 1/(0.855 + √(0.855² − 0.768²)) = 0.813

[p215] Interaction factors (Annex B, Table B.1):

[p216] Cmy = Cmz = 0.6 + 0.4 × 0 = 0.6 (triangular moment, ψ = 0)

[p217] NRk = 1,261.4 kN, My,Rk = 71.0 kNm

[p218] ny = NEd/(χy × NRk/γM1) = 600/(0.813 × 1,261.4) = 0.585

[p219] kyy = 0.6 × min[1 + (0.768 − 0.2) × 0.585, 1 + 0.8 × 0.585] = 0.6 × min[1.332, 1.468] = 0.799

[p220] kzz = 0.799 (symmetric)

[p221] kyz = 0.6 × kzz = 0.480; kzy = 0.6 × kyy = 0.480

[p222] Eq 6.61: NEd/(χy·NRk/γM1) + kyy·My,Ed/(χLT·My,Rk/γM1) + kyz·Mz,Ed/(Mz,Rk/γM1)

[p223] = 0.585 + 0.799 × 20/71.0 + 0.480 × 5/71.0

[p224] = 0.585 + 0.225 + 0.034 = 0.844 ≤ 1.0 ✓

[p225] Eq 6.62: NEd/(χz·NRk/γM1) + kzy·My,Ed/(χLT·My,Rk/γM1) + kzz·Mz,Ed/(Mz,Rk/γM1)

[p226] = 0.585 + 0.480 × 20/71.0 + 0.799 × 5/71.0

[p227] = 0.585 + 0.135 + 0.056 = 0.776 ≤ 1.0 ✓

[p228] Conclusion

[p229] The 150×150×6.3 SHS S355 member is ADEQUATE. Cross-section is Class 1. The governing check is member stability Eq 6.61 at 84.4%. Cross-section biaxial interaction is 0.144 (well within unity).

[p230] ---

[p231] 