[p188] C007 — Beam with Lateral-Torsional Buckling — 457×191×82 UKB

[p189] Span = 9 m, Lateral restraint at supports and load points

[p190] 1. Actions and Design Effects

[p191] ULS load combination (Eq. 6.10):

[p192] wEd = 1.35×3.0 = 4.05 kN/m

[p193] F1,Ed at B = 1.35×40.0 + 1.5×60.0 = 144.00 kN

[p194] F2,Ed at C = 1.35×20.0 + 1.5×30.0 = 72.00 kN

[p195] Reactions:

[p196] ΣMA = 0: RD × 9 = 4.050000000000001×9²/2 + 144.00×3 + 72.00×6

[p197] RD = 114.23 kN

[p198] RA = 4.050000000000001×9 + 144.00 + 72.00 - 114.23 = 138.22 kN

[p199] Shear forces:

[p200] VA = 138.22 kN

[p201] VB (left) = 138.22 - 4.050000000000001×3 = 126.07 kN

[p202] VB (right) = 126.07 - 144.00 = -17.93 kN

[p203] VC (left) = -17.93 - 4.050000000000001×3 = -30.08 kN

[p204] VC (right) = -30.08 - 72.00 = -102.08 kN

[p205] Bending moments:

[p206] MB = RA×3 - w×3²/2 = 138.22×3 - 4.050000000000001×9/2 = 396.45 kNm

[p207] MC = RA×6 - w×6²/2 - F1×3 = 324.45 kNm

[p208] Maximum moment: MEd = 396.45 kNm (at B)

[p209] Maximum shear: VEd = 138.22 kN

[p210] 2. Buckling Segment and Properties

[p211] Lateral restraints at A, B, C, D → buckling lengths: Lcr = 3000 mm each

[p212] Effective length parameter k = 1.0 (as given)

[p213] Governing segment: A-B (highest moment gradient)

[p214] Section: 457×191×82 UKB (SCI P363)

[p215] h = 460 mm, b = 191.3 mm, tw = 9.9 mm, tf = 16 mm

[p216] d = 407.6 mm, hw = 428 mm

[p217] Iy = 37050 cm⁴, Iz = 1871 cm⁴

[p218] Wpl,y = 1831 cm³, Wel,y = 1611 cm³

[p219] IT = 89.2 cm⁴, Iw = 922000×10⁶ mm⁶

[p220] fy = 275 MPa, ε = 0.9244

[p221] Classification (Table 5.2):

[p222] Flanges: cf/tf = 80.5/16 = 5.03, 9ε = 8.32 → Class 1

[p223] Web: cw/tw = 407.6/9.9 = 41.17, 72ε = 66.56 → Class 1

[p224] Overall: Class 1

[p225] 3. Cross-Sectional Resistance

[p226] 3a. Shear buckling (§6.2.6(6))

[p227] hw/tw = 428/9.9 = 43.2

[p228] 72ε/η = 66.6

[p229] 43.2 ≤ 66.6 → No shear buckling check required

[p230] 3b. Shear resistance (§6.2.6)

[p231] Av = A - 2btf + (tw+2r)tf = 4763.2 mm²

[p232] Vpl,Rd = 4763.2×(275.0/√3)/1.0/1000 = 756.26 kN

[p233] VEd = 138.22 kN → 18.3% OK ✓

[p234] At B: max shear = 126.07 kN, 0.5Vpl,Rd = 378.13 kN

[p235] No shear-bending interaction required

[p236] 3c. Bending resistance (§6.2.5)

[p237] Mc,Rd = Wpl,y × fy / γM0 = 1831×10³ × 275.0 / 1.0 / 10⁶ = 503.52 kNm

[p238] MEd / Mc,Rd = 396.45/503.52 = 78.7% OK ✓

[p239] Cross-section bending: 78.7% OK ✓

[p240] 4. Member Buckling Resistance (LTB)

[p241] Governing segment: A-B, Lcr = 3000 mm

[p242] Moment ratio: ψ = MA/MB = 0/396.45 = 0.00

[p243] C1 = 1.77 (NCCI SN003, Table for ψ = 0, k = 1.0)

[p244] Mcr = C1 × (π²EIz/Lcr²) × √(Iw/Iz + Lcr²GIT/(π²EIz))

[p245] π²EIz/Lcr² = 4308740.3 N·mm = 4.31 kN·m

[p246] Iw/Iz = 49278.4607

[p247] Lcr²GIT/(π²EIz) = 16768.7062

[p248] Mcr = 1.77×4.31×10⁶ × √(49278.4607 + 16768.7062)

[p249] = 1959.98 kNm

[p250] λ̄LT = √(Wy×fy/Mcr) = √(1831×10³×275.0/1959975674)

[p251] = 0.5069

[p252] h/b = 460.0/191.3 = 2.40 > 2 → curve b (Table 6.5, UK NA)

[p253] αLT = 0.34, λ̄LT,0 = 0.4, β = 0.75 (UK NA)

[p254] ΦLT = 0.5[1 + 0.34×(0.5069 - 0.4) + 0.75×0.5069²]

[p255] = 0.6145

[p256] χLT = 1/[Φ + √(Φ² - β×λ̄²)] = 0.9574

[p257] Modification factor f (UK NA §6.3.2.3(2)):

[p258] kc = 1/C1 = 1/1.77 = 0.5650

[p259] f = 1 - 0.5(1-0.5650)[1-2(0.5069-0.8)²] = 0.8199

[p260] χLT,mod = χLT/f = 0.9574/0.8199 = 1.0000

[p261] Mb,Rd = χLT,mod × Wy × fy / γM1

[p262] = 1.0000 × 1831×10³ × 275.0 / 1.0

[p263] = 503.52 kNm

[p264] MEd / Mb,Rd = 396.45 / 503.52 = 78.7%

[p265] OK ✓

[p266] LTB: 78.7% OK ✓

[p267] 5. Transverse Force Applicability

[p268] Secondary beams connected into the web with flexible end plates.

[p269] The loads are delivered through secondary beam connections, not bearing

[p270] directly onto the top flange. The web is not subject to concentrated

[p271] transverse force in the manner covered by BS EN 1993-1-5 §6.2.

[p272] Therefore, a separate web transverse force check is not required.

[p273] 6. Tabulated Resistance Route

[p274] From SCI P363 for 457×191×82 UKB, S275:

[p275] Mc,Rd = 503.52 kNm (Wpl,y × fy)

[p276] Vpl,Rd = 756.26 kN

[p277] LTB resistance from tables (SCI P362/P363):

[p278] For Lcr = 3 m, buckling curve b:

[p279] Mb,Rd from tabulated pb values would give similar result.

[p280] χLT,mod = 1.0000 (calculated)

[p281] 7. Summary and Conclusion

[p282] 457×191×82 UKB in S275 steel, span 9 m

[p283] Design loads: wEd = 4.05 kN/m, F1 = 144.00 kN, F2 = 72.00 kN

[p284] MEd = 396.45 kNm, VEd = 138.22 kN

[p285] Classification: Class 1

[p286] Summary Table

[p287] Check                             Capacity      Demand      Util    Status

[p288] Bending (§6.2.5)                 503.5 kNm   396.4 kNm     78.7%      OK ✓

[p289] Shear (§6.2.6)                    756.3 kN    138.2 kN     18.3%      OK ✓

[p290] LTB (§6.3.2.3)                   503.5 kNm   396.4 kNm     78.7%      OK ✓

[p291] Governing: Bending (§6.2.5) at 78.7%

[p292] The 457×191×82 UKB is ADEQUATE.

[p293] References

[p294] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Classification

[p295] BS EN 1993-1-1:2005+A1:2014, §6.2.5 — Bending resistance

[p296] BS EN 1993-1-1:2005+A1:2014, §6.2.6 — Shear resistance

[p297] BS EN 1993-1-1:2005+A1:2014, §6.3.2.3 — LTB (general case)

[p298] BS EN 1993-1-1:2005+A1:2014, Table 6.5 — LTB buckling curves

[p299] UK NA to BS EN 1993-1-1 — λLT,0 = 0.4, β = 0.75

[p300] NCCI SN003 — Elastic critical moment Mcr, C1 values

[p301] SCI P363 — Steel section properties (Blue Book)

[p302] 