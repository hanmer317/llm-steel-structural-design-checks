[p1] Eurocode 3 Structural Verification — Worked Solutions

[p2] 20 benchmark cases: CO1–CO5, BM1–BM5, BC1–BC5, CN1–CN5

[p3] 10 December 2026

[p4] Summary of results

[p5] All 20 designs are adequate. Each solution follows BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, with supporting SCI guidance (P358, P363) and NCCI where the Eurocode gives no expression. The cases appear in this order: CO1, BM1–BM5, CO2–CO5, BC1–BC5, CN1–CN5.

[p6] Notation used in references: “EC3-1-1” = BS EN 1993-1-1:2005+A1:2014; “UK NA” = its UK National Annex; clause and equation numbers in square brackets refer to BS EN 1993-1-1 unless BS EN 1993-1-8 is stated or the context is a joint check.

[p7] CO1 — 305 × 305 × 118 UKC, S355: 5.0 m pin-ended column, NEd = 3200 kN

[p8] Result: adequate. Flexural buckling about the minor axis governs: Nb,z,Rd = 3329 kN against NEd = 3200 kN, a utilisation of 0.96.

[p9] Design basis and adopted route

[p10] Standards: BS EN 1993-1-1:2005+A1:2014 (“EC3-1-1”) with its UK National Annex (“UK NA”). ULS, partial-factor method.

[p11] Route:

[p12] Classify the section (cl. 5.5, Table 5.2).

[p13] Check the cross-section resistance (cl. 6.2.4).

[p14] Check the member resistance with the buckling-curve method (cl. 6.3.1), covering flexural buckling (6.3.1.3) and torsional or torsional-flexural buckling (6.3.1.4). The buckling curves (Tables 6.1 and 6.2) allow for member imperfections, so no second-order analysis is needed.

[p15] Interpretations (assumptions, not supplied facts):

[p16] “Pin-ended about both axes, non-sway, no intermediate restraint” means both ends are held in position and free to rotate about y and z. This is the Euler strut case, so Lcr,y = Lcr,z = L = 5.0 m (k = 1.0, no credit for end fixity) [NCCI SN008a-EN-EU].

[p17] Torsion: the pinned end connections stop twisting about the member axis but do not restrain warping (fork ends). So lT = L = 5.0 m, which is conservative.

[p18] The load is concentric with no moments or shears. This is pure axial compression, so no interaction check (cl. 6.3.3) is needed.

[p19] NEd = 3200 kN is taken as the total design force, including the column’s self-weight.

[p20] BS EN 1993-1-8: no connection checks are in scope. The end joints must act as nominally pinned [EN 1993-1-8 cl. 5.2.2.2] while giving the position and twist restraint assumed in items 1 and 2.

[p21] 2.1 Section and material properties

[p22] Section [SCI P363 “Blue Book”, UKC table]:

[p23] Check from the dimensions: A = 2btf + (h − 2tf)tw + (4 − π)r² = 15 020 mm² ✓; Iw = Iz(h − tf)²/4 = 9060×10⁴ × 295.8²/4 = 1.98×10¹² mm⁶ ✓.

[p24] fy: tf = 18.7 mm falls in the 16 < t ≤ 40 mm band. UK NA NA.2.4 (to cl. 3.2.1(1)) requires the product-standard value, so fy = ReH = 345 N/mm² [BS EN 10025-2:2004, Table 7]. This flange value is used for the whole section.

[p25] E = 210 000 N/mm² and G ≈ 81 000 N/mm² [cl. 3.2.6(1)]; ε = √(235/345) = 0.825 [Table 5.2]; γM0 = γM1 = 1.00 [UK NA NA.2.15].

[p26] A·fy = 15 000 × 345 = 5175 kN.

[p27] 2.2 Cross-section classification [cl. 5.5.2, Table 5.2]

[p28] Web (internal part in compression, sheet 1): c = h − 2tf − 2r = 246.7 mm; c/tw = 20.6 ≤ 33ε = 27.2 → Class 1.

[p29] Flange (outstand in compression, sheet 2): c = (307.4 − 12.0 − 30.4)/2 = 132.5 mm; c/tf = 7.09 ≤ 9ε = 7.43 → Class 1.

[p30] Section: Class 1 [cl. 5.5.2(6)]. With fy = 355 N/mm² for the 12 mm web, 33ε = 26.9 > 20.6, still Class 1. The gross area A is used throughout.

[p31] 2.3 Cross-section compression resistance [cl. 6.2.4]

[p32] Nc,Rd = A·fy/γM0 = 15 000 × 345/1.00 = 5175 kN [Eq. (6.10)]; holes filled by fasteners need not be deducted [6.2.4(3)].

[p33] NEd/Nc,Rd = 3200/5175 = 0.62 ✓ [Eq. (6.9)].

[p34] 2.4 Flexural buckling [cl. 6.3.1.1–6.3.1.3]

[p35] Method: Ncr = π²EI/Lcr²; λ̄ = √(A·fy/Ncr) [Eq. (6.50)]; Φ = 0.5[1 + α(λ̄ − 0.2) + λ̄²]; χ = 1/(Φ + √(Φ² − λ̄²)) ≤ 1.0 [Eq. (6.49)]; Nb,Rd = χ·A·fy/γM1 [Eq. (6.47)].

[p36] Buckling curves [Table 6.2]: rolled I-section, h/b = 1.02 ≤ 1.2, tf ≤ 100 mm, S355 → y–y curve b (α = 0.34); z–z curve c (α = 0.49) [Table 6.1].

[p37] Major axis (y–y), Lcr = 5000 mm

[p38] Ncr,y = π² × 210 000 × 27 700×10⁴/5000² = 22 965 kN

[p39] λ̄y = √(5175/22 965) = 0.4747 (λ̄ > 0.2 and NEd/Ncr,y = 0.139 > 0.04, so buckling must be checked — cl. 6.3.1.2(4))

[p40] Φy = 0.5[1 + 0.34(0.2747) + 0.2253] = 0.6594

[p41] χy = 1/(0.6594 + 0.4576) = 0.8953

[p42] Nb,y,Rd = 0.8953 × 5175 = 4633 kN; NEd/Nb,y,Rd = 0.69 ✓

[p43] Minor axis (z–z), Lcr = 5000 mm

[p44] Ncr,z = π² × 210 000 × 9 060×10⁴/5000² = 7511 kN

[p45] λ̄z = √(5175/7511) = 0.8300 (cross-check: λ1 = 77.5; 5000/(77.7 × 77.5) = 0.830 ✓)

[p46] Φz = 0.5[1 + 0.49(0.6300) + 0.6890] = 0.9988

[p47] χz = 1/(0.9988 + 0.5556) = 0.6433

[p48] Nb,z,Rd = 0.6433 × 5175 = 3329 kN; NEd/Nb,z,Rd = 0.96 ✓

[p49] 2.5 Torsional and torsional-flexural buckling [cl. 6.3.1.4]

[p50] Applicability: cl. 6.3.1.4(1) requires open sections to be checked for torsional (T) and torsional-flexural (TF) buckling. The UKC is doubly symmetric, so y0 = z0 = 0. The elastic stability equation i0²(N − Ncr,y)(N − Ncr,z)(N − Ncr,T) − N²y0²(N − Ncr,z) − N²z0²(N − Ncr,y) = 0 reduces to (N − Ncr,y)(N − Ncr,z)(N − Ncr,T) = 0: the modes separate, coupled TF buckling cannot happen, and the TF check is the same as the torsional check.

[p51] Ncr,T = (1/i0²)(G·IT + π²E·Iw/lT²) [NCCI SN001a-EN-EU; same expression in BS EN 1993-1-3 cl. 6.2.3(5)], lT = 5000 mm:

[p52] i0² = (27 700 + 9 060)×10⁴/15 000 = 24 507 mm²

[p53] G·IT = 81 000 × 161×10⁴ = 1.304×10¹¹ N·mm²

[p54] π²E·Iw/lT² = π² × 210 000 × 1.98×10¹²/5000² = 1.642×10¹¹ N·mm²

[p55] Ncr,T = 2.946×10¹¹/24 507 = 12 020 kN

[p56] Equivalence in code form: BS EN 1993-1-3 cl. 6.2.3(7) with y0 = 0 (β = 1) gives Ncr,TF = min(Ncr,y, Ncr,T) = 12 020 kN = Ncr,T; so Ncr = 12 020 kN [cl. 6.3.1.4(2)].

[p57] λ̄T = √(5175/12 020) = 0.6562 [Eq. (6.52)]; z–z curve c, α = 0.49 [6.3.1.4(3)]

[p58] ΦT = 0.5[1 + 0.49(0.4562) + 0.4305] = 0.8270; χT = 1/(0.8270 + 0.5034) = 0.7516

[p59] Nb,T,Rd = 0.7516 × 5175 = 3890 kN; NEd/Nb,T,Rd = 0.82 ✓. Ncr,T is well above Ncr,z, so torsional buckling does not govern.

[p60] 2.6 Governing resistance and conclusion

[p61] Governing check: flexural buckling about the minor (z–z) axis; Nb,Rd = 3329 kN ≥ NEd = 3200 kN [Eq. (6.46)].

[p62] The 305 × 305 × 118 UKC in S355 is adequate, with about 4% spare capacity. This relies on the ends giving positional and twist restraint, on the load being concentric, and on the UK NA value fy = 345 N/mm² (Table 3.1’s 355 N/mm² is not permitted and would give 3386 kN). Adding factored self-weight (≈ 7.8 kN) raises the utilisation to 0.964 — still adequate.

[p63] References: BS EN 1993-1-1:2005+A1:2014 and NA; BS EN 10025-2:2004; BS EN 1993-1-3:2006 cl. 6.2.3; BS EN 1993-1-8:2005 cl. 5.2.2.2; SCI P363; NCCI SN001a-EN-EU; NCCI SN008a-EN-EU.

[p64] BM1 — 457 × 191 × 67 UKB, S275: 7.2 m simply supported beam, deck-restrained

[p65] Result: adequate. Cross-section bending governs, utilisation 0.82 (330 / 404.3 kNm). Lateral-torsional buckling (LTB) does not apply: the deck restraints at 600 mm give λ̄LT = 0.15 ≤ 0.4.

[p66] Design basis and adopted route

[p67] Standards: BS EN 1993-1-1:2005+A1:2014 (“EC3-1-1”) with its UK NA. ULS, partial-factor method. BS EN 1993-1-8: no connection checks are in scope.

[p68] Route: classification (5.5, Table 5.2) → shear (6.2.6) → bending with shear interaction (6.2.5, 6.2.8) → LTB of the segments between restraints (6.3.2.2 / 6.3.2.3, UK NA values).

[p69] Interpretations:

[p70] The simple supports are fork supports: laterally and torsionally restrained, warping free.

[p71] The whole span is in sagging, so the top flange is in compression everywhere. The deck fixings at 600 mm centres are effective lateral restraints to it; the longest unrestrained length is 0.6 m.

[p72] For the UDL, VEd = 0 at mid-span and MEd = 0 at the supports. Statics gives w = 8M/L² = 50.9 kN/m and wL/2 = 183 kN, so the supplied 185 kN is slightly conservative.

[p73] 2.1 Section and material properties

[p74] Section [SCI P363, UKB table]:

[p76] hw = h − 2tf = 428.0 mm

[p77] tf = 12.7 mm ≤ 16 mm → fy = 275 N/mm² [UK NA NA.2.4; BS EN 10025-2:2004, Table 7]

[p78] E = 210 000 N/mm², G = 81 000 N/mm² [3.2.6(1)]; ε = 0.924; γM0 = γM1 = 1.00 [UK NA NA.2.15]

[p79] 2.2 Cross-section classification [Table 5.2]

[p80] Web in bending: c/tw = 407.6/8.5 = 47.9 ≤ 72ε = 66.6 → Class 1

[p81] Flange outstand: c = (189.9 − 8.5 − 20.4)/2 = 80.5 mm; c/tf = 6.34 ≤ 9ε = 8.32 → Class 1

[p82] Section: Class 1 [5.5.2(6)] — plastic resistance with Wpl,y.

[p83] 2.3 Shear resistance [6.2.6]

[p84] Av = A − 2btf + (tw + 2r)tf = 8550 − 4823.5 + 367.0 = 4094 mm² ≥ ηhwtw = 3638 mm² [6.2.6(3)(a)]

[p85] Vpl,Rd = 4094 × 275/√3 = 649.9 kN [Eq. (6.18)]; 185/649.9 = 0.29 ✓

[p86] Shear buckling: hw/tw = 50.4 ≤ 72ε/η = 66.6 (η = 1.0, note to 6.2.6(3)); also ≤ 60ε = 55.5 → not required [6.2.6(6)].

[p87] 2.4 Bending resistance and shear interaction

[p88] Mc,Rd = 1470×10³ × 275 = 404.3 kNm [Eq. (6.13)]; 330/404.3 = 0.82 ✓

[p89] Max shear 185 kN (at supports, M = 0) ≤ 0.5Vpl,Rd = 325.0 kN, and V = 0 at mid-span → no reduction [6.2.8(2)].

[p90] 2.5 Lateral-torsional buckling

[p91] Lc = 0.6 m; mid-span segment under nearly uniform moment → C1 = 1.0 (conservative); k = kw = 1.0; zg = 0.

[p92] Mcr = C1(π²EIz/L²)√[Iw/Iz + L²GIT/(π²EIz)] [NCCI SN003a-EN-EU]:

[p93] π²EIz/L² = 83 480 kN; Iw/Iz = 48 621 mm²; L²GIT/(π²EIz) = 360 mm²

[p94] Mcr = 83 480 × 221.3 mm = 18 476 kNm

[p95] λ̄LT = √(404.3/18 476) = 0.148 ≤ λ̄LT,0 = 0.4 [UK NA NA.2.17]; MEd/Mcr = 0.018 ≤ 0.16 → LTB may be ignored [6.3.2.2(4)]; χLT = 1.0; Mb,Rd = Mc,Rd. (h/b = 2.39 would select curve c.)

[p96] 2.6 Governing resistance and conclusion

[p97] The 457 × 191 × 67 UKB in S275 is adequate, provided the deck fixings act as effective lateral restraints at 600 mm centres.

[p98] References: BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN003a-EN-EU.

[p99] BM2 — 533 × 210 × 92 UKB, S275: 6.0 m span, restrained at the supports only

[p100] Result: adequate. LTB governs: Mb,Rd = 378.3 kNm against 360 kNm, utilisation 0.95. The result depends on the load being non-destabilising.

[p101] Design basis and adopted route

[p102] Standards: BS EN 1993-1-1 with UK NA; ULS. BS EN 1993-1-8 not in scope.

[p103] Route: classification → shear → bending and interaction → LTB by 6.3.2.3 (UK NA values), Mcr from NCCI SN003a, f-modification with kc from Table 6.6, as instructed.

[p104] Interpretations:

[p105] Fork supports: k = kw = 1.0; LTB length L = 6.0 m.

[p106] The UDL is applied through a connection that does not move with the flange → non-destabilising, treated as acting at the shear centre (zg = 0).

[p107] w = 8M/L² = 80 kN/m; wL/2 = 240 kN — consistent with the supplied actions.

[p108] 2.1 Section and material properties

[p110] hw = 501.9 mm; tf ≤ 16 mm → fy = 275 N/mm²; ε = 0.924; γM0 = γM1 = 1.00.

[p111] 2.2 Classification

[p112] Web: 476.5/10.1 = 47.2 ≤ 66.6 → Class 1. Flange: c = 86.9 mm; 5.57 ≤ 8.32 → Class 1. Section Class 1.

[p113] 2.3 Shear

[p114] Av = 11 700 − 6530.2 + 553.8 = 5724 mm² ≥ 5069 mm²; Vpl,Rd = 908.7 kN; 240/908.7 = 0.26 ✓

[p115] hw/tw = 49.7 ≤ 66.6 (and ≤ 55.5) → no shear buckling check.

[p116] 2.4 Bending and interaction

[p117] Mc,Rd = 2360×10³ × 275 = 649.0 kNm; 360/649.0 = 0.55 ✓

[p118] VEd,max = 240 ≤ 0.5Vpl,Rd = 454.4 kN → no reduction.

[p119] 2.5 Lateral-torsional buckling

[p120] L = 6000 mm, C1 = 1.127 (UDL, k = 1) [SN003a], zg = 0.

[p121] π²EIz/L² = 1376.0 kN; Iw/Iz = 66 946 mm²; L²GIT/(π²EIz) = 44 562 mm²

[p122] Mcr = 1.127 × 1376.0 × 333.9 mm = 517.8 kNm

[p123] λ̄LT = √(649.0/517.8) = 1.1195

[p124] h/b = 2.55 → curve c, αLT = 0.49; λ̄LT,0 = 0.4, β = 0.75 [UK NA NA.2.17; Table 6.3]

[p125] ΦLT = 0.5[1 + 0.49(0.7195) + 0.75(1.2533)] = 1.1463

[p126] χLT = 1/[1.1463 + √(1.3139 − 0.9400)] = 1/(1.1463 + 0.6115) = 0.5689 (≤ 1/λ̄² = 0.798) [Eq. (6.57)]

[p127] kc = 0.94 [Table 6.6] (1/√C1 = 0.942 gives the same result)

[p128] f = 1 − 0.5(0.06)[1 − 2(0.3195)²] = 0.9761; χLT,mod = 0.5689/0.9761 = 0.5828 [Eq. (6.58)]

[p129] Mb,Rd = 0.5828 × 649.0 = 378.3 kNm [Eq. (6.55)]; 360/378.3 = 0.95 ✓

[p130] 2.6 Governing resistance and conclusion

[p131] The 533 × 210 × 92 UKB in S275 is adequate, about 5% spare. If the load were destabilising (zg = +267 mm, C2 = 0.454), Mcr = 363 kNm and Mb,Rd = 301 kNm, utilisation 1.20 — the beam would fail. The connection detail described must be provided.

[p132] References: BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN003a-EN-EU.

[p133] BM3 — 406 × 178 × 60 UKB, S355: 8.0 m span, point loads at the third points

[p134] Result: adequate. LTB of the central segment governs: Mb,Rd = 338.2 kNm against 300 kNm, utilisation 0.89.

[p135] Design basis and adopted route

[p136] Standards: BS EN 1993-1-1 with UK NA; ULS. Secondary-beam connections outside scope; assumed to give the stated restraint.

[p137] Route: classification → shear → bending and interaction → LTB of the central segment (6.3.2.3, UK NA), Mcr from SN003a.

[p138] Interpretations:

[p139] Restraint at the third points and fork supports at the ends → three segments of 2.667 m, k = kw = 1.0.

[p140] Loads act at restraint points → not destabilising.

[p141] Reactions 112.5 kN; M = 112.5 × 2.667 = 300 kNm. Central segment: uniform moment (ψ = 1), zero shear.

[p142] 2.1 Section and material properties

[p144] hw = 380.8 mm; tf ≤ 16 mm → fy = 355 N/mm²; ε = 0.814; γM0 = γM1 = 1.00.

[p145] 2.2 Classification

[p146] Web: 45.6 ≤ 72ε = 58.6 → Class 1. Flange: c = 74.8 mm; 5.84 ≤ 7.32 → Class 1. Section Class 1.

[p147] 2.3 Shear

[p148] Av = 7650 − 4554.2 + 362.2 = 3458 mm² ≥ 3008 mm²; Vpl,Rd = 708.7 kN; 112.5/708.7 = 0.16 ✓

[p149] hw/tw = 48.2 ≤ 58.6, also ≤ 60ε = 48.8 → no shear buckling check.

[p150] 2.4 Bending and interaction

[p151] Mc,Rd = 1200×10³ × 355 = 426.0 kNm; 300/426.0 = 0.70 ✓

[p152] V = 112.5 kN at the load points ≤ 0.5Vpl,Rd = 354.4 kN; V = 0 in the central segment → no reduction.

[p153] 2.5 LTB of the central segment

[p154] L = 2667 mm, ψ = 1 → C1 = 1.00, kc = 1.0.

[p155] π²EIz/L² = 3497.5 kN; Iw/Iz = 38 750 mm²; L²GIT/(π²EIz) = 7 712 mm²

[p156] Mcr = 3497.5 × 215.55 mm = 753.9 kNm

[p157] λ̄LT = √(426.0/753.9) = 0.7517; MEd/Mcr = 0.398 > 0.16 → LTB applies

[p158] h/b = 2.28 → curve c, αLT = 0.49 [UK NA NA.2.17]

[p159] ΦLT = 0.5[1 + 0.1723 + 0.4238] = 0.7981; χLT = 1/(0.7981 + 0.4616) = 0.7938; f = 1.0

[p160] Mb,Rd = 0.7938 × 426.0 = 338.2 kNm; 300/338.2 = 0.89 ✓

[p161] End segments (ψ = 0): C1 = 1.77, Mcr = 1334 kNm, λ̄LT = 0.565, χLT = 0.906, kc = 0.752, f = 0.890, χLT,mod capped at 1.0 → Mb,Rd = 426.0 kNm (0.70).

[p162] 2.6 Governing resistance and conclusion

[p163] The 406 × 178 × 60 UKB in S355 is adequate.

[p164] References: BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN003a-EN-EU.

[p165] BM4 — 305 × 305 × 97 UKC, S275: 5.0 m edge beam under biaxial bending

[p166] Result: adequate. Member interaction eq. (6.62) governs at 0.82.

[p167] Design basis and adopted route

[p168] Standards: BS EN 1993-1-1 with UK NA; ULS.

[p169] Route: classification → shear about both axes → bending about both axes with the biaxial criterion (6.2.9.1(6)) → LTB (6.3.2.3) → member interaction (6.61)/(6.62) by Method 2 (Annex B), NEd = 0.

[p170] Interpretations:

[p171] Fork supports at both ends, no intermediate restraint → L = 5.0 m, k = kw = 1.0.

[p172] Vertical floor load assumed non-destabilising (zg = 0); destabilising case given as a sensitivity.

[p173] Wind via the cladding assumed to act through the shear centre — no torsion.

[p174] Both moments peak at mid-span where shears are zero. wz = 80 kN/m → 200 kN; wy = 14.4 kN/m → 36 kN. No axial force.

[p175] 2.1 Section and material properties

[p177] hw = 277.1 mm; tf ≤ 16 mm → fy = 275 N/mm²; ε = 0.924; γM0 = γM1 = 1.00.

[p178] 2.2 Classification

[p179] Web (bending): 24.9 ≤ 66.6 → Class 1.

[p180] Flange outstand: c = 132.5 mm; c/tf = 8.60 > 9ε = 8.32 but ≤ 10ε = 9.24 → Class 2. Under Mz the compressed outstand is wholly in compression, same limits.

[p181] Section Class 2 — plastic resistances apply about both axes.

[p182] 2.3 Shear resistance

[p183] Vz: Av,z = 12 300 − 9403.2 + 620.6 = 3517 mm² ≥ 2743 mm²; Vpl,z,Rd = 558.5 kN; 200/558.5 = 0.36 ✓

[p184] Vy: no rolled-section expression in 6.2.6(3); item (e) adopted by analogy: Av,y = A − hwtw = 9557 mm²; Vpl,y,Rd = 1517 kN; 36/1517 = 0.02 ✓ (flanges only, 2btf, gives 1493 kN — same conclusion).

[p185] hw/tw = 28.0 ≤ 66.6 → no shear buckling.

[p186] 2.4 Biaxial bending and interaction (mid-span)

[p187] Mc,y,Rd = 1590×10³ × 275 = 437.3 kNm → 0.572; Mc,z,Rd = 726×10³ × 275 = 199.7 kNm → 0.225

[p188] Vz,Ed ≤ 0.5Vpl,z,Rd = 279.2 kN; Vy,Ed ≤ 759 kN; both zero at mid-span → no reduction.

[p189] Eq. (6.41) with n = 0: α = 2, β = 1 → 0.572² + 0.225 = 0.55 ≤ 1 ✓ (linear sum 6.2.1(7): 0.80 ✓)

[p190] 2.5 Member stability

[p191] LTB: L = 5000 mm, C1 = 1.127, zg = 0.

[p192] π²EIz/L² = 6060.3 kN; Iw/Iz = 21 341 mm²; L²GIT/(π²EIz) = 12 189 mm²

[p193] Mcr = 1.127 × 6060.3 × 183.11 mm = 1250.7 kNm; λ̄LT = 0.5913

[p194] h/b = 1.01 → curve b, αLT = 0.34

[p195] ΦLT = 0.6636; χLT = 1/(0.6636 + 0.4221) = 0.9210; kc = 0.94 → f = 0.9726; χLT,mod = 0.9470

[p196] Mb,Rd = 0.9470 × 437.3 = 414.1 kNm; My,Ed/Mb,Rd = 0.604

[p197] Member interaction [6.3.3(4), Annex B, NEd = 0, Class 2]:

[p198] Cmy = Cmz = CmLT = 0.95 + 0.05αh = 0.95 (αh = 0) [Table B.3]

[p199] λ1 = 86.8; λ̄z = 5000/(76.9 × 86.8) = 0.749 ≥ 0.4

[p200] ny = nz = 0 → kyy = kzz = 0.95; kyz = 0.6kzz = 0.57; kzy = 1.0 [Tables B.1, B.2]

[p201] (6.61): 0.95(0.604) + 0.57(0.225) = 0.70 ✓

[p202] (6.62): 1.0(0.604) + 0.95(0.225) = 0.82 ✓

[p203] 2.6 Governing resistance and conclusion

[p204] The 305 × 305 × 97 UKC in S275 is adequate. If the vertical load were destabilising (zg = +154 mm), Mcr = 861 kNm, Mb,Rd = 389 kNm and (6.62) = 0.86 — still adequate.

[p205] References: BS EN 1993-1-1 (incl. Annex B) and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN003a-EN-EU.

[p206] BM5 — 610 × 229 × 125 UKB, S275: 3.0 m span, 1300 kN point load at 0.75 m

[p207] Result: adequate. Bending under high shear, just left of the load, governs at 0.85 (731 / 860.7 kNm). LTB of the 2.25 m segment does not reduce the resistance.

[p208] Design basis and adopted route

[p209] Standards: BS EN 1993-1-1 with UK NA; ULS.

[p210] Route: classification → shear → bending with high shear (6.2.8(3)–(5), Eqs. 6.29/6.30) → LTB of the 2.25 m segment.

[p211] Interpretations:

[p212] Statics: RA = 975 kN (short-span shear), RB = 325 kN (long-segment shear), M = 731.25 kNm.

[p213] Critical section: just left of the load, M = 731 kNm with V = 975 kN.

[p214] Restraint at supports and load point → segments 0.75 m and 2.25 m, k = kw = 1.0; load at a restraint point.

[p215] Web resistance to the concentrated forces (BS EN 1993-1-5 §6) is outside the scope but must be checked; stiffeners are likely.

[p216] 2.1 Section and material properties

[p218] hw = 573.0 mm; tf = 19.6 mm (16 < t ≤ 40) → fy = 265 N/mm²; ε = 0.942; γM0 = γM1 = 1.00.

[p219] 2.2 Classification

[p220] Web: 46.0 ≤ 72ε = 67.8 → Class 1. Flange: c = 95.85 mm; 4.89 ≤ 8.48 → Class 1. Section Class 1.

[p221] 2.3 Shear resistance

[p222] Av = 15 900 − 8976.8 + 731.1 = 7654 mm² ≥ 6819 mm²; Vpl,Rd = 1171.1 kN

[p223] Short span: 975/1171.1 = 0.83 ✓

[p224] hw/tw = 48.2 ≤ 67.8 (and ≤ 56.5) → no shear buckling.

[p225] 2.4 Bending resistance under high shear

[p226] Mc,Rd = 3680×10³ × 265 = 975.2 kNm

[p227] VEd = 975 > 0.5Vpl,Rd = 585.5 kN → reduce [6.2.8(3)]

[p228] ρ = (2 × 975/1171.1 − 1)² = (0.6651)² = 0.4424 [Eq. (6.29)]

[p229] Aw = 573.0 × 11.9 = 6819 mm²; Aw²/(4tw) = 976 779 mm³

[p230] My,V,Rd = (3 680 000 − 0.4424 × 976 779) × 265 = 3 247 891 × 265 = 860.7 kNm [Eq. (6.30)]

[p231] 731/860.7 = 0.85 ✓

[p232] Right of the load: V = 325 kN = 0.28Vpl,Rd → no reduction; 731/975.2 = 0.75 ✓

[p233] 2.5 LTB of the longer segment

[p234] L = 2250 mm, ψ = 0 → C1 = 1.77, kc = 0.752; shear here is 325 kN (≤ 0.5Vpl,Rd), so full Wpl,y.

[p235] π²EIz/L² = 16 089.6 kN; Iw/Iz = 87 786 mm²; L²GIT/(π²EIz) = 7 753 mm²

[p236] Mcr = 1.77 × 16 089.6 × 309.09 mm = 8803 kNm

[p237] λ̄LT = √(975.2/8803) = 0.333 ≤ 0.4; MEd/Mcr = 0.083 ≤ 0.16 → LTB ignored; Mb,Rd = 975.2 kNm; 0.75 ✓

[p238] Even with C1 = 1.0: λ̄LT = 0.443, χLT = 0.976, f = 0.908 → χLT,mod capped at 1.0.

[p239] Short segment: λ̄LT = 0.11 — negligible.

[p240] 2.6 Governing resistance and conclusion

[p241] The 610 × 229 × 125 UKB in S275 is adequate for the checks in scope. Web bearing and buckling under the concentrated forces (BS EN 1993-1-5 §6) still need checking.

[p242] References: BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN003a-EN-EU; BS EN 1993-1-5 (noted).

[p243] CO2 — 254 × 254 × 89 UKC, S275: 7.0 m pin-ended column with a minor-axis tie at mid-height

[p244] Result: adequate. Torsional buckling governs: the tie halves the minor-axis length but gives no torsional restraint. Nb,T,Rd = 2224.5 kN against NEd = 1800 kN, utilisation 0.81.

[p245] Design basis and adopted route

[p246] Standards: BS EN 1993-1-1 with UK NA; ULS.

[p247] Route: classification → cross-section compression (6.2.4) → flexural buckling (6.3.1.1–6.3.1.3) → torsional / TF buckling (6.3.1.4), Ncr,T from NCCI SN001a-EN-EU.

[p248] Interpretations:

[p249] Ends held in position about both axes and free to rotate; fork ends (twist prevented, warping free).

[p250] Lcr,y = 7.0 m; the tie holds mid-height in position, so Lcr,z = 3.5 m (tie assumed adequate).

[p251] The tie gives no torsional restraint → lT = 7.0 m (conservative).

[p252] Concentric load, pure compression.

[p253] 2.1 Section and material properties

[p255] tf = 17.3 mm (16 < t ≤ 40) → fy = 265 N/mm²; ε = 0.942; γM0 = γM1 = 1.00; A·fy = 2994.5 kN.

[p256] 2.2 Classification

[p257] Web: 19.4 ≤ 33ε = 31.1 → Class 1 (also Class 1 with fy = 275 for the web). Flange: c = 110.3 mm; 6.38 ≤ 8.48 → Class 1. Section Class 1.

[p258] 2.3 Cross-section compression

[p259] Nc,Rd = 2994.5 kN; 1800/2994.5 = 0.60 ✓

[p260] 2.4 Flexural buckling

[p261] Curves: h/b = 1.02 ≤ 1.2 → y–y curve b (α = 0.34), z–z curve c (α = 0.49).

[p262] y–y, Lcr = 7000 mm: Ncr,y = 6048.7 kN; λ̄y = 0.7036; Φy = 0.8331; χy = 1/(0.8331 + 0.4462) = 0.7817; Nb,y,Rd = 2340.7 kN (0.77 ✓)

[p263] z–z, Lcr = 3500 mm: Ncr,z = 8222.8 kN; λ̄z = 0.6035; Φz = 0.7809; χz = 1/(0.7809 + 0.4957) = 0.7833; Nb,z,Rd = 2345.7 kN (0.77 ✓)

[p264] 2.5 Other applicable instability modes

[p265] Doubly symmetric section (y0 = z0 = 0): the stability equation splits into three independent modes; no coupled TF mode exists. The flexural roots are checked in 2.4; the torsional root is the only extra mode, Ncr = Ncr,T [6.3.1.4(2)].

[p266] Ncr,T = (1/i0²)(G·IT + π²E·Iw/lT²), lT = 7000 mm:

[p267] i0² = 16 956 mm²; G·IT = 8.262×10¹⁰ N·mm²; π²E·Iw/lT² = 3.033×10¹⁰ N·mm²

[p268] Ncr,T = 6661.3 kN

[p269] λ̄T = 0.6705 (curve c, 6.3.1.4(3)); ΦT = 0.8400; χT = 1/(0.8400 + 0.5061) = 0.7429

[p270] Nb,T,Rd = 2224.5 kN; 1800/2224.5 = 0.81 ✓

[p271] Why it governs: the tie raises Ncr,z but not Ncr,T, which takes curve c. With lT = 3.5 m, Nb,T,Rd would be 2526 kN.

[p272] A literal reading taking min(Ncr,y, Ncr,T) = 6049 kN as “Ncr,TF” with curve c gives 2163 kN (0.83), still adequate; but that root is the pure major-axis flexural mode, already checked with curve b.

[p273] 2.6 Governing resistance and conclusion

[p274] The 254 × 254 × 89 UKC in S275 is adequate.

[p275] References: BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN001a-EN-EU; BS EN 1993-1-3 cl. 6.2.3.

[p276] CO3 — 203 × 203 × 60 UKC, S355: 4.5 m column, fixed base, pinned top, Lcr = 0.85L

[p277] Result: adequate. Minor-axis flexural buckling governs: Nb,z,Rd = 1525.5 kN against 1300 kN, utilisation 0.85.

[p278] Design basis and adopted route

[p279] Standards: BS EN 1993-1-1 with UK NA; ULS.

[p280] Interpretations:

[p281] Lcr,y = Lcr,z = 0.85L = 3.825 m, as specified (EC3-1-1 gives no factors; 0.85L rather than the theoretical 0.7L allows for imperfect base fixity). Non-sway.

[p282] Twist prevented at both ends; warping restraint at the base not relied on → lT = 4.5 m.

[p283] Concentric load. Base and cap details (BS EN 1993-1-8) outside scope.

[p284] 2.1 Section and material properties

[p286] tf ≤ 16 mm → fy = 355 N/mm²; ε = 0.814; A·fy = 2712.2 kN.

[p287] 2.2 Classification

[p288] Web: 17.1 ≤ 26.9 → Class 1. Flange: c = 88.0 mm; 6.20 ≤ 7.32 → Class 1. Section Class 1.

[p289] 2.3 Cross-section compression

[p290] Nc,Rd = 2712.2 kN; 1300/2712.2 = 0.48 ✓

[p291] 2.4 Flexural buckling

[p292] Curves: h/b = 1.02 → y–y b (0.34), z–z c (0.49).

[p293] y–y: Ncr,y = 8683.9 kN; λ̄y = 0.5589; Φy = 0.7172; χy = 0.8572; Nb,y,Rd = 2324.8 kN (0.56 ✓)

[p294] z–z: Ncr,z = 2932.4 kN; λ̄z = 0.9617; Φz = 1.1491; χz = 1/(1.1491 + 0.6289) = 0.5625; Nb,z,Rd = 1525.5 kN (0.85 ✓)

[p295] 2.5 Other applicable instability modes

[p296] Doubly symmetric → no TF coupling; TF ≡ torsional.

[p297] lT = 4500 mm: i0² = 10 733 mm²; G·IT = 3.823×10¹⁰; π²E·Iw/lT² = 2.016×10¹⁰; Ncr,T = 5440.7 kN

[p298] λ̄T = 0.7060 (curve c); ΦT = 0.8732; χT = 0.7209; Nb,T,Rd = 1955.3 kN (0.66 ✓) — not governing.

[p299] 2.6 Governing resistance and conclusion

[p300] The 203 × 203 × 60 UKC in S355 is adequate. Base fixity is essential: with Lcr,z = 4.5 m, Nb,z,Rd = 1268.7 kN, utilisation 1.02 — the column would fail.

[p301] References: BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN001a-EN-EU; BS EN 1993-1-3 cl. 6.2.3.

[p302] CO4 — 250 × 150 × 10.0 hot-finished RHS, S355H: 6.0 m pin-ended column

[p303] Result: adequate. Minor-axis flexural buckling governs: Nb,z,Rd = 1258.6 kN against 1150 kN, utilisation 0.91. Torsional and TF buckling do not apply to this closed section.

[p304] Design basis and adopted route

[p305] Standards: BS EN 1993-1-1 with UK NA; ULS.

[p306] Interpretations:

[p307] Pin-ended, no intermediate restraint → Lcr,y = Lcr,z = 6.0 m.

[p308] y–y is the major axis (h = 250 mm).

[p309] Hot-finished → BS EN 10210 product; curve a. Concentric load.

[p310] 2.1 Section and material properties

[p311] Calculated from the nominal BS EN 10210-2 geometry with ro = 1.5t = 15 mm, ri = 1.0t = 10 mm:

[p312] A = 2t(b + h − 2t) − (4 − π)(ro² − ri²) = 7493 mm² (58.8 kg/m). IT from the thin-walled closed-section (Bredt) expression.

[p313] S355H, t ≤ 16 mm → fy = 355 N/mm² [BS EN 10210-1:2006, Table A.3]; ε = 0.814; λ1 = 76.4.

[p314] 2.2 Classification

[p315] Flat width c = h − 3t / b − 3t (SCI P363 convention). 250 walls: c/t = 22.0 ≤ 33ε = 26.9 → Class 1; 150 walls: 12.0 → Class 1. Section Class 1.

[p316] 2.3 Cross-section compression

[p317] Nc,Rd = 7493 × 355 = 2660.0 kN; 1150/2660 = 0.43 ✓

[p318] 2.4 Flexural buckling

[p319] Hot-finished hollow section → curve a (α = 0.21) both axes [Table 6.2].

[p320] y–y: Ncr,y = 3554.5 kN; λ̄y = 0.8651; Φy = 0.9440; χy = 0.7565; Nb,y,Rd = 2012.3 kN (0.57 ✓)

[p321] z–z: Ncr,z = 1586.1 kN; λ̄z = 1.2950; Φz = 1.4535; χz = 1/(1.4535 + 0.6600) = 0.4731; Nb,z,Rd = 1258.6 kN (0.91 ✓)

[p322] 2.5 Other applicable instability modes

[p323] Torsional buckling: cl. 6.3.1.4(1) applies to open sections only. For illustration, Ncr,T ≈ G·IT/i0² = 81 000 × 6090×10⁴/11 916 ≈ 414 000 kN — about 260 × Ncr,z.

[p324] TF buckling: doubly symmetric, no coupled mode. Only flexural buckling needs checking.

[p325] 2.6 Governing resistance and conclusion

[p326] The 250 × 150 × 10.0 RHS in S355H is adequate, about 9% spare.

[p327] References: BS EN 1993-1-1 and UK NA; BS EN 10210-1:2006; BS EN 10210-2:2006; SCI P363.

[p328] CO5 — 406 × 178 × 74 UKB, S275: 3.0 m pin-ended strut

[p329] Result: adequate. Minor-axis flexural buckling governs: Nb,z,Rd = 1795.9 kN against 1400 kN, utilisation 0.78. The web is Class 3 in compression, but Class 3 still uses the gross area.

[p330] Design basis and adopted route

[p331] Interpretations: Lcr,y = Lcr,z = 3.0 m; fork ends → lT = 3.0 m; concentric load.

[p332] 2.1 Section and material properties

[p334] tf = 16.0 mm (within t ≤ 16) → fy = 275 N/mm²; ε = 0.924; A·fy = 2598.8 kN.

[p335] 2.2 Classification

[p336] Web: c/tw = 37.9 > 38ε = 35.1 but ≤ 42ε = 38.8 → Class 3. Flange: 4.68 ≤ 8.32 → Class 1.

[p337] Section Class 3 — gross area A applies for compression (Eqs. 6.10, 6.47, 6.50); effective area only for Class 4.

[p338] 2.3 Cross-section compression

[p339] Nc,Rd = 2598.8 kN [Eq. (6.10)]; 1400/2598.8 = 0.54 ✓

[p340] 2.4 Flexural buckling

[p341] h/b = 2.30 > 1.2, tf ≤ 40 → y–y curve a (0.21), z–z curve b (0.34).

[p342] y–y: Ncr,y = 62 869 kN; λ̄y = 0.2033; NEd/Ncr,y = 0.022 ≤ 0.04 → may be ignored [6.3.1.2(4)] (formally χy = 0.9993, 2596.9 kN).

[p343] z–z: Ncr,z = 3569.5 kN; λ̄z = 0.8533; Φz = 0.9751; χz = 1/(0.9751 + 0.4719) = 0.6911; Nb,z,Rd = 1795.9 kN (0.78 ✓)

[p344] 2.5 Other applicable instability modes

[p345] Doubly symmetric → TF ≡ torsional.

[p346] lT = 3000 mm: i0² = 30 529 mm²; G·IT = 5.087×10¹⁰; π²E·Iw/lT² = 1.400×10¹¹; Ncr,T = 6252.6 kN

[p347] λ̄T = 0.6447 (z-curve b); ΦT = 0.7834; χT = 0.8140; Nb,T,Rd = 2115.4 kN (0.66 ✓) — not governing.

[p348] 2.6 Governing resistance and conclusion

[p349] The 406 × 178 × 74 UKB in S275 is adequate as a strut.

[p350] References: BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN001a-EN-EU.

[p351] BC1 — 254 × 254 × 73 UKC, S275: 5.0 m beam-column, N + end moments at the top

[p352] Result: adequate. Member interaction eq. (6.62) governs at 0.81, with Annex B interaction factors as instructed.

[p353] Design basis and adopted route

[p354] Standards: BS EN 1993-1-1 with UK NA; ULS.

[p355] Route: classification under N + M → cross-section resistance (6.2.4, 6.2.6, 6.2.5, 6.2.9.1) → flexural and torsional buckling (6.3.1) → LTB (6.3.2) → member interaction (6.61)/(6.62), Method 2 (Annex B).

[p356] Interpretations:

[p357] Pinned, fork ends, no intermediate restraint → Lcr,y = Lcr,z = 5.0 m; LTB length and lT = 5.0 m.

[p358] Both moments linear from the top value to zero (ψ = 0); Vz = 12 kN, Vy = 1 kN constant.

[p359] Critical cross-section: the top end.

[p360] Open section without intermediate torsional restraint → Table B.2.

[p361] 2.1 Section and material properties

[p363] hw = 225.7 mm; tf ≤ 16 → fy = 275 N/mm²; ε = 0.924.

[p364] Npl,Rd = 2560.3 kN; Mpl,y,Rd = 272.8 kNm; Mpl,z,Rd = 127.9 kNm.

[p365] 2.2 Classification

[p366] Web under N + My: α = 0.5 + NEd/(2c·tw·fy) = 0.5 + 900/(2 × 473.7) = 1.45 > 1 → whole web in compression → limit 33ε = 30.5; c/tw = 23.3 → Class 1.

[p367] Flange: c = 110.3 mm; 7.77 ≤ 8.32 → Class 1. Section Class 1.

[p368] 2.3 Cross-section resistance (top end)

[p369] Compression: 900/2560.3 = 0.352 ✓

[p370] Shear: Av,z = 2562 mm² ≥ 1941 mm² → Vpl,z,Rd = 406.8 kN (0.03); Av,y = A − hwtw = 7369 mm² → 1170 kN (≈ 0). No reduction; hw/tw = 26.2 → no shear buckling.

[p371] Allowance for N needed: NEd > 0.25Npl,Rd = 640.1 kN [6.33]; NEd > hwtwfy = 533.8 kN [6.35].

[p372] n = 0.3515; a = 0.2233

[p373] MN,y,Rd = 272.8 × 0.6485/0.8883 = 199.1 kNm [Eq. (6.36)]

[p374] n > a → MN,z,Rd = 127.9 × [1 − (0.1650)²] = 124.4 kNm [Eq. (6.38)]

[p375] Eq. (6.41), α = 2, β = 5n = 1.758: (60/199.1)² + (5/124.4)^1.758 = 0.0908 + 0.0035 = 0.09 ✓ (linear: 0.61 ✓)

[p376] 2.4 Compression buckling

[p377] Curves: h/b = 1.00 → y–y b, z–z c.

[p378] y–y: Ncr,y = 9451.1 kN; λ̄y = 0.5205; Φy = 0.6899; χy = 0.8750; Nb,y,Rd = 2240.3 kN

[p379] z–z: Ncr,z = 3241.6 kN; λ̄z = 0.8887; Φz = 1.0636; χz = 0.6068; Nb,z,Rd = 1553.5 kN (N alone 0.58)

[p380] Torsional: i0² = 16 445 mm²; Ncr,T = 9.325×10¹⁰/16 445 = 5670.4 kN; λ̄T = 0.672 (curve c); χT = 0.742; Nb,T,Rd = 1899.6 kN — not governing.

[p381] 2.5 Lateral-torsional buckling

[p382] ψ = 0 → C1 = 1.77 [SN003a]; kc = 0.752 [Table 6.6].

[p383] π²EIz/L² = 3241.6 kN; Iw/Iz = 14 373 mm²; L²GIT/(π²EIz) = 14 393 mm²; Mcr = 1.77 × 3241.6 × 169.61 mm = 973.1 kNm

[p384] λ̄LT = 0.530; MEd/Mcr = 0.062 ≤ 0.16 → LTB may be ignored → χLT = 1.0 (6.3.2.3 route agrees: χLT,mod capped at 1.0).

[p385] For a beam-column, LTB enters through χLT in (6.61)/(6.62): My,Ed/(χLT·Mpl,y,Rd) = 0.220.

[p386] 2.6 Combined bending and compression [Annex B]

[p387] Cmy = Cmz = CmLT = 0.6 + 0.4ψ = 0.60 [Table B.3]

[p388] ny = 900/2240.3 = 0.4017; nz = 900/1553.5 = 0.5793

[p389] kyy = 0.6[1 + 0.3205 × 0.4017] = 0.6772 (≤ 0.7928) [Table B.1]

[p390] kzz = 0.6[1 + 1.1774 × 0.5793] = 1.0093 (≤ 1.0866) [Table B.1]

[p391] kyz = 0.6kzz = 0.6056

[p392] kzy = 1 − 0.1 × 0.8887 × 0.5793/0.35 = 0.8529 (≥ 0.8345) [Table B.2]

[p393] (6.61): 0.4017 + 0.6772(0.2199) + 0.6056(0.0391) = 0.57 ✓

[p394] (6.62): 0.5793 + 0.8529(0.2199) + 1.0093(0.0391) = 0.81 ✓

[p395] 2.7 Governing resistance and conclusion

[p396] The 254 × 254 × 73 UKC in S275 is adequate. With Table B.1 (not susceptible), (6.62) would be 0.71.

[p397] References: BS EN 1993-1-1 (incl. Annex B) and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN001a-EN-EU; NCCI SN003a-EN-EU.

[p398] BC2 — 305 × 305 × 118 UKC, S355: 4.5 m braced-frame column, N + double-curvature My

[p399] Result: adequate. Member interaction eq. (6.62) governs at 0.80. Double curvature (ψ = −0.5) reduces Cm to its floor of 0.4.

[p400] Design basis and adopted route

[p401] Standards: BS EN 1993-1-1 with UK NA; ULS. Route as BC1, Annex B.

[p402] Interpretations:

[p403] Braced frame; restraint only at floors → Lcr,y = Lcr,z = 4.5 m; LTB length = lT = 4.5 m.

[p404] +180 kNm top, −90 kNm bottom → ψ = −0.5; V = 270/4.5 = 60 kN.

[p405] Critical section: top end. No Mz. Table B.2 applies.

[p406] 2.1 Section and material properties

[p408] tf = 18.7 mm → fy = 345 N/mm²; ε = 0.825; Npl,Rd = 5175 kN; Mpl,y,Rd = 676.2 kNm.

[p409] 2.2 Classification

[p410] Web: α = 0.5 + 2200/(2 × 1021.3) = 1.58 > 1 → 33ε = 27.2; c/tw = 20.6 → Class 1. Flange: 7.09 ≤ 7.43 → Class 1. Section Class 1.

[p411] 2.3 Cross-section resistance

[p412] Compression: 2200/5175 = 0.43 ✓

[p413] Shear: Av = 4296 mm² ≥ 3325 mm²; Vpl,z,Rd = 855.7 kN; 60/855.7 = 0.07 → no reduction.

[p414] NEd > 0.25Npl,Rd = 1293.8 kN → allowance needed. n = 0.4251; a = 0.2335.

[p415] MN,y,Rd = 676.2 × 0.5749/0.8832 = 440.1 kNm [Eq. (6.36)]; 180/440.1 = 0.41 ✓

[p416] 2.4 Compression buckling

[p417] y–y (curve b): Ncr,y = 28 351 kN; λ̄y = 0.4272; Φy = 0.6299; χy = 0.9151; Nb,y,Rd = 4735.7 kN

[p418] z–z (curve c): Ncr,z = 9273.0 kN; λ̄z = 0.7470; Φz = 0.9131; χz = 0.6954; Nb,z,Rd = 3598.6 kN

[p419] Torsional: Ncr,T = 3.331×10¹¹/24 507 = 13 591 kN; λ̄T = 0.617; χT = 0.775; Nb,T,Rd = 4011.8 kN — not governing.

[p420] 2.5 Lateral-torsional buckling

[p421] ψ = −0.5 → C1 = 2.33 [SN003a]; kc = 0.669.

[p422] π²EIz/L² = 9273.0 kN; Iw/Iz = 21 854; L²GIT/(π²EIz) = 14 063; Mcr = 2.33 × 9273.0 × 189.52 mm = 4094.8 kNm

[p423] λ̄LT = 0.406; MEd/Mcr = 0.044 ≤ 0.16 → χLT = 1.0. Even with C1 = 1.0, MEd/Mcr = 0.10.

[p424] My,Ed/(χLT·Mpl,y,Rd) = 0.266.

[p425] 2.6 Combined bending and compression

[p426] Cmy = CmLT = 0.6 + 0.4(−0.5) = 0.40 (minimum) [Table B.3]

[p427] ny = 0.4646; nz = 0.6113

[p428] kyy = 0.4[1 + 0.2272 × 0.4646] = 0.4422 (≤ 0.5487)

[p429] kzy = 1 − 0.1(0.7470)(0.6113)/0.15 = 0.6955 (≥ 0.5924)

[p430] (6.61): 0.4646 + 0.4422 × 0.2662 = 0.58 ✓

[p431] (6.62): 0.6113 + 0.6955 × 0.2662 = 0.80 ✓

[p432] 2.7 Governing resistance and conclusion

[p433] The 305 × 305 × 118 UKC in S355 is adequate.

[p434] References: BS EN 1993-1-1 (incl. Annex B) and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN001a-EN-EU; NCCI SN003a-EN-EU.

[p435] BC3 — 406 × 178 × 60 UKB, S275: 9.0 m member, N = 250 kN + UDL (My = 220 kNm), purlins at 3.0 m

[p436] Result: adequate, with very little margin. Member interaction eq. (6.62) governs at 0.99.

[p437] Design basis and adopted route

[p438] Interpretations:

[p439] Pinned ends, no in-plane restraint → Lcr,y = 9.0 m.

[p440] Purlins restrain the compression flange laterally and torsionally → Lcr,z = lT = 3.0 m; LTB segments 3.0 m.

[p441] Critical LTB segment is the middle one (195.6 → 220 → 195.6 kNm), treated conservatively as uniform moment (C1 = 1.0, kc = 1.0).

[p442] Mid-span: N + Mmax, V = 0; supports: N + V = 98 kN, M = 0. Table B.2.

[p443] 2.1 Section and material properties

[p445] fy = 275 N/mm²; ε = 0.924; Npl,Rd = 2103.8 kN; Mpl,y,Rd = 330.0 kNm.

[p446] 2.2 Classification

[p447] Web: α = 0.660 → limit 396ε/(13α − 1) = 48.3; c/tw = 45.6 → Class 1. Flange: 5.84 → Class 1. Section Class 1.

[p448] 2.3 Cross-section resistance

[p449] Compression 0.12 ✓; shear Vpl,Rd = 549.0 kN, 98/549.0 = 0.18 ✓; hw/tw = 48.2 ≤ 66.6.

[p450] NEd = 250 ≤ 0.25Npl,Rd = 525.9 and ≤ 0.5hwtwfy = 413.6 kN → no allowance for N → MN,y,Rd = 330.0 kNm; 220/330 = 0.67 ✓

[p451] 2.4 Compression buckling

[p452] h/b = 2.28 → y–y curve a (0.21), z–z curve b (0.34).

[p453] y–y (9.0 m): Ncr,y = 5527.0 kN; λ̄y = 0.6170; Φy = 0.7341; χy = 0.8835; Nb,y,Rd = 1858.6 kN

[p454] z–z (3.0 m): Ncr,z = 2763.5 kN; λ̄z = 0.8725; Φz = 0.9950; χz = 0.6788; Nb,z,Rd = 1428.1 kN

[p455] Torsional (3.0 m): Ncr,T = 4498.0 kN; λ̄T = 0.684; χT = 0.793; Nb,T,Rd = 1667.7 kN — not governing.

[p456] 2.5 Lateral-torsional buckling (middle segment)

[p457] π²EIz/L² = 2763.5 kN; Iw/Iz = 38 750; L²GIT/(π²EIz) = 9 760; Mcr = 2763.5 × 220.25 mm = 608.7 kNm

[p458] λ̄LT = 0.7363; curve c; ΦLT = 0.7857; χLT = 0.8034; f = 1.0

[p459] Mb,Rd = 265.1 kNm (bending alone 0.83)

[p460] 2.6 Combined bending and compression

[p461] Cmy = 0.95 (simply supported UDL over 9 m); CmLT = 0.95 + 0.05 × 0.889 = 0.994 [Table B.3]

[p462] ny = 0.1345; nz = 0.1751

[p463] kyy = 0.95[1 + 0.4170 × 0.1345] = 1.0033 (≤ 1.0522)

[p464] kzy = 1 − 0.1(0.8725)(0.1751)/0.744 = 0.9795 (≥ 0.9765)

[p465] My,Ed/(χLT·Mpl,y,Rd) = 0.8298

[p466] (6.61): 0.1345 + 1.0033 × 0.8298 = 0.97 ✓

[p467] (6.62): 0.1751 + 0.9795 × 0.8298 = 0.99 ✓

[p468] 2.7 Governing resistance and conclusion

[p469] The 406 × 178 × 60 UKB in S275 is adequate, about 1% spare. It relies on effective purlin restraint and the conservative C1 = 1.0, kc = 1.0. Load reversal (uplift) is outside the stated actions.

[p470] References: BS EN 1993-1-1 (incl. Annex B) and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN001a-EN-EU; NCCI SN003a-EN-EU.

[p471] BC4 — 300 × 200 × 10.0 hot-finished RHS, S355H: 5.0 m, N + biaxial end moments

[p472] Result: adequate. Member interaction eq. (6.61) governs at 0.68 ((6.62) = 0.67).

[p473] Design basis and adopted route

[p474] Interpretations:

[p475] Pinned, no intermediate restraint → Lcr,y = Lcr,z = 5.0 m.

[p476] Major-axis bending in the plane of the 300 mm dimension.

[p477] Moments linear to zero (ψ = 0); Vz = 24 kN, Vy = 8 kN.

[p478] Closed section → not susceptible to torsional deformation; Table B.1 (RHS expressions).

[p479] 2.1 Section and material properties

[p480] From the nominal BS EN 10210-2 geometry (ro = 1.5t, ri = 1.0t):

[p481] fy = 355 N/mm² [BS EN 10210-1, Table A.3]; ε = 0.814.

[p482] Npl,Rd = 3370.0 kN; Mpl,y,Rd = 339.2 kNm; Mpl,z,Rd = 255.9 kNm.

[p483] 2.2 Classification

[p484] 300 mm walls: c/t = 27.0. Under N + My alone α = 0.787 → Class 1 limit 34.9. With Mz the wall can be wholly compressed: 27.0 > 33ε = 26.9, ≤ 38ε = 30.9 → Class 2.

[p485] 200 mm walls: c/t = 17.0 → Class 1.

[p486] Section taken as Class 2 — plastic resistances apply.

[p487] 2.3 Cross-section resistance

[p488] Compression: 0.33 ✓

[p489] Shear [6.2.6(3)(f)]: Av,z = 5696 mm² → 1167.4 kN (0.02); Av,y = 3797 mm² → 778.3 kN (0.01).

[p490] n = 0.3264; aw = 0.5 (capped); af = 0.368

[p491] MN,y,Rd = 339.2 × 0.6736/0.75 = 304.7 kNm [Eq. (6.39)]; MN,z,Rd = 255.9 × 0.6736/0.816 = 211.3 kNm [Eq. (6.40)]

[p492] α = β = 1.66/(1 − 1.13n²) = 1.887

[p493] (120/304.7)^1.887 + (40/211.3)^1.887 = 0.172 + 0.043 = 0.22 ✓ [Eq. (6.41)]

[p494] 2.4 Compression buckling

[p495] Curve a both axes.

[p496] y–y: Ncr,y = 9798.5 kN; λ̄y = 0.5865; χy = 0.8951; Nb,y,Rd = 3016.3 kN

[p497] z–z: Ncr,z = 5204.8 kN; λ̄z = 0.8047; χz = 0.7930; Nb,z,Rd = 2672.5 kN

[p498] Torsional/TF: not applicable (closed, doubly symmetric); Ncr,T ≈ 548 000 kN.

[p499] 2.5 Lateral-torsional buckling

[p500] Mcr = C1(π/L)√(E·Iz·G·IT), C1 = 1.77 → 13 057 kNm; λ̄LT = 0.16 ≤ 0.4 → χLT = 1.0. No separate check needed.

[p501] 2.6 Combined bending and compression [Table B.1, Class 2 RHS]

[p502] Cmy = Cmz = 0.60; ny = 0.3647; nz = 0.4116

[p503] kyy = 0.6[1 + 0.3865 × 0.3647] = 0.6846; kzz (RHS) = 0.6[1 + 0.6047 × 0.4116] = 0.7493

[p504] kyz = 0.4496; kzy = 0.6kyy = 0.4107

[p505] My/Mpl,y = 0.3538; Mz/Mpl,z = 0.1563

[p506] (6.61): 0.3647 + 0.2422 + 0.0703 = 0.68 ✓

[p507] (6.62): 0.4116 + 0.1453 + 0.1171 = 0.67 ✓

[p508] 2.7 Governing resistance and conclusion

[p509] The 300 × 200 × 10.0 RHS in S355H is adequate.

[p510] References: BS EN 1993-1-1 (incl. Annex B) and UK NA; BS EN 10210-1:2006; BS EN 10210-2:2006; SCI P363; NCCI SN003a-EN-EU.

[p511] BC5 — 203 × 203 × 52 UKC, S355: 6.0 m, mid-height restraint, N + biaxial moments

[p512] Result: adequate. Member interaction eq. (6.62) governs at 0.70, with segment-based Cm factors.

[p513] Design basis and adopted route

[p514] Interpretations:

[p515] Mid-height restraint prevents minor-axis displacement and twist → Lcr,y = 6.0 m; Lcr,z = 3.0 m; lT = 3.0 m; LTB segments 3.0 m.

[p516] Upper segment: moments from max to half (ψ = 0.5); lower: half to zero.

[p517] Cm (Table B.3, over braced points): Cmy over 6.0 m (ψ = 0) = 0.6; Cmz over upper 3.0 m (ψ = 0.5) = 0.8; CmLT over upper 3.0 m = 0.8.

[p518] Critical: top end; Table B.2.

[p519] 2.1 Section and material properties

[p521] fy = 355 N/mm²; ε = 0.814; Npl,Rd = 2353.7 kN; Mpl,y,Rd = 201.3 kNm; Mpl,z,Rd = 93.7 kNm.

[p522] 2.2 Classification

[p523] Web: α = 1.17 > 1 → 33ε = 26.9; c/tw = 20.4 → Class 1. Flange: 7.04 ≤ 7.32 → Class 1. Section Class 1.

[p524] 2.3 Cross-section resistance

[p525] Compression 0.25 ✓; shear Vpl,z,Rd = 384.6 kN vs 6.7 kN; Vy = 2.0 kN — negligible.

[p526] Allowance for N about both axes (600 > 588.4; 600 > 508.2 kN). n = 0.2549; a = 0.2296.

[p527] MN,y,Rd = 169.4 kNm; MN,z,Rd = 93.6 kNm

[p528] β = 1.275: (40/169.4)² + (12/93.6)^1.275 = 0.056 + 0.073 = 0.13 ✓

[p529] 2.4 Compression buckling

[p530] y–y (6.0 m, curve b): Ncr,y = 3028.3 kN; λ̄y = 0.8816; χy = 0.6730; Nb,y,Rd = 1584.0 kN

[p531] z–z (3.0 m, curve c): Ncr,z = 4099.2 kN; λ̄z = 0.7577; χz = 0.6887; Nb,z,Rd = 1620.9 kN

[p532] Torsional (3.0 m): Ncr,T = 6047.7 kN; χT = 0.771; Nb,T,Rd = 1815.0 kN — not governing.

[p533] 2.5 Lateral-torsional buckling (upper segment)

[p534] ψ = 0.5 → C1 = 1.31; kc = 0.858

[p535] Mcr = 1.31 × 4099.2 × 125.16 mm = 672.1 kNm; λ̄LT = 0.547; MEd/Mcr = 0.060 ≤ 0.16 → χLT = 1.0 (with C1 = 1.0: 0.078). Lower segment: 0.022.

[p536] My,Ed/(χLT·Mpl,y,Rd) = 0.199

[p537] 2.6 Combined bending and compression

[p538] ny = 0.3788; nz = 0.3702

[p539] kyy = 0.6[1 + 0.6816 × 0.3788] = 0.7549

[p540] kzz = 0.8[1 + 0.9154 × 0.3702] = 1.0711; kyz = 0.6427

[p541] kzy = 1 − 0.1(0.7577)(0.3702)/0.55 = 0.9490

[p542] Mz,Ed/Mpl,z,Rd = 0.1280

[p543] (6.61): 0.3788 + 0.1500 + 0.0823 = 0.61 ✓

[p544] (6.62): 0.3702 + 0.1886 + 0.1371 = 0.70 ✓

[p545] 2.7 Governing resistance and conclusion

[p546] The 203 × 203 × 52 UKC in S355 is adequate. Using Cmz = CmLT = 0.6 from the full-length diagram would understate (6.62) at 0.66.

[p547] References: BS EN 1993-1-1 (incl. Annex B) and UK NA; BS EN 10025-2:2004; SCI P363; NCCI SN001a-EN-EU; NCCI SN003a-EN-EU.

[p548] CN1 — Fin plate: 406 × 178 × 60 UKB to the flange of a 254 × 254 × 89 UKC (all S275)

[p549] Result: adequate. Shear: bolt-group bearing on the 7.9 mm beam web governs, VRd = 276.1 kN against 250 kN, utilisation 0.91. Tying: lowest resistance 356.9 kN against 80 kN, 0.22.

[p550] Design basis and adopted route

[p551] Standards: BS EN 1993-1-8:2005 with UK NA; BS EN 1993-1-1 with UK NA; SCI P358 fin-plate procedure (incl. tying).

[p552] Interpretations:

[p553] Nominally pinned [1-8, 5.2.2.2]; eccentricity z = 50 mm; bolt group, plate and welds checked for V and V·z (P358).

[p554] Beam unnotched; top bolt 90 mm below beam top; e2,b = 40 mm.

[p555] Threads in the shear plane (As); normal holes d0 = 22 mm.

[p556] Tying separate, γMu = 1.1. Column flange outside scope apart from the weld.

[p557] 2.1 Section and material properties

[p558] Beam: h = 406.4 mm, tw = 7.9 mm, Av = 3458 mm²; fy = 275, fu = 410 N/mm².

[p559] Fin plate S275: 290 × 100 × 10 mm; fy,p = 275, fu,p = 410 N/mm².

[p560] Bolts M20 8.8: fub = 800 N/mm², As = 245 mm²; Fv,Rd = 94.08 kN.

[p561] Welds: 8 mm leg, a = 5.6 mm; βw = 0.85.

[p562] γM0 = 1.0; γM2 = 1.25 (also used conservatively for net section and block tearing); γMu = 1.1.

[p563] Geometry: n = 4, p1 = 70, e1 = 40, e2 = 50, z = 50, gap 10, e2,b = 40, e1,b = 90 mm.

[p564] 2.2 Connection detailing

[p565] 2.3 Bolt group under shear

[p566] α = 0; β = 6z/[n(n + 1)p1] = 0.2143; βn = 0.857.

[p567] Bolt shear: VRd = 4 × 94.08/√(1 + 0.857²) = 285.7 kN (0.88 ✓)

[p568] Plate bearing: Fb,ver = 2.5 × 0.606 × 410 × 20 × 10/1.25 = 99.4 kN; Fb,hor (αb = 0.758) = 124.2 kN; VRd = 327.9 kN (0.76 ✓)

[p569] Web bearing: Fb,ver (αb = 0.811) = 105.0 kN; Fb,hor (αb = 0.606) = 78.5 kN; VRd = 276.1 kN (0.91 ✓, governs)

[p570] 2.4 Fin plate resistance

[p571] Gross shear: (290 × 10/1.27) × 275/√3 = 362.5 kN (0.69)

[p572] Net shear: 2020 × 410/(√3 × 1.25) = 382.5 kN (0.65)

[p573] Block tearing [Eq. (3.10)]: Ant = 390 mm², Anv = 1730 mm² → 64.0 + 274.7 = 338.6 kN (0.74)

[p574] Bending: hp = 290 ≥ 2.73z = 136.5 → not critical. Short plate → no plate LTB check.

[p575] 2.5 Supported beam web

[p576] Gross shear: 3458 × 275/√3 = 549.0 kN (0.46); net: 2763 × 410/(√3 × 1.25) = 523.2 kN (0.48)

[p577] Unnotched → no block tearing or notch checks. M = V·z = 12.5 kNm with V/Vpl = 0.46 < 0.5 — no interaction.

[p578] 2.6 Weld resistance

[p579] Full strength: a ≥ 0.85 × 1.25 × 275 × 10/(1.414 × 410) = 5.04 mm; a = 5.6 ✓

[p580] Direct: fvw,d = 222.8 N/mm²; Fw,Rd = 1247.6 N/mm; shear 431.0 + bending 445.9 N/mm → resultant 620.2 N/mm (0.50 ✓)

[p581] 2.7 Tying resistance (FEd = 80 kN, γMu = 1.1)

[p582] Lowest 356.9 kN → 0.22 ✓.

[p583] 2.8 Governing resistance and conclusion

[p584] The fin plate connection is adequate. The plate thickness is exactly at the tp ≤ 0.5d ductility limit.

[p585] References: BS EN 1993-1-8 and UK NA; BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; BS EN 1090-2; SCI P358; SCI P363.

[p586] CN2 — Fin plate: notched 356 × 171 × 51 UKB secondary beam to the web of a 533 × 210 × 92 UKB primary beam (all S275)

[p587] Result: adequate. Shear: bolt-group bearing on the 7.4 mm secondary web governs, VRd = 168.9 kN against 150 kN, 0.89. Notch checks satisfied (web block tearing 0.73). Tying 250.7 kN against 60 kN, 0.24.

[p588] Design basis and adopted route

[p589] Standards: BS EN 1993-1-8 and BS EN 1993-1-1 with UK NAs; SCI P358 fin-plate procedure incl. notched beams and tying.

[p590] Interpretations:

[p591] Nominally pinned; z = 50 mm; V and V·z checked.

[p592] Top bolt 110 mm below beam tops → e1,b = 60 mm below the notched edge; e2,b = 40 mm.

[p593] Notch length from the beam end → notch root at gh + c = 130 mm from the supporting face; M = VEd(gh + c) (conservative).

[p594] Secondary beam assumed laterally restrained → restrained-beam notch stability rules.

[p595] Threads in shear plane; d0 = 22 mm; tying with γMu = 1.1.

[p596] 2.1 Section and material properties

[p597] Secondary beam: h = 355.0, b = 171.5, tw = 7.4, tf = 11.5, r = 10.2 mm; fy = 275, fu = 410 N/mm².

[p598] Primary web: tw,s = 10.1 mm, fy = 275, fu = 410 N/mm².

[p599] Fin plate: 220 × 100 × 10 mm S275. Bolts: 3 × M20 8.8, Fv,Rd = 94.08 kN. Welds: a = 5.6 mm, βw = 0.85.

[p600] Notched tee (depth 305 mm): A_T = 4189 mm², centroid 84.9 mm above bottom, I = 3988 cm⁴, Wel,N = 181.2 cm³ (top of web); Av,N = A_T − btf + (tw + 2r)tf/2 = 2376 mm².

[p601] 2.2 Connection detailing

[p602] 2.3 Bolt group under shear

[p603] β = 300/840 = 0.3571; βn = 1.071.

[p604] Bolt shear: 282.2/1.466 = 192.6 kN (0.78)

[p605] Plate bearing: Fb,ver = 99.4, Fb,hor = 124.2 kN → 226.4 kN (0.66)

[p606] Web bearing: Fb,ver = 98.4 kN (αb = 0.811), Fb,hor = 73.55 kN (αb = 0.606) → 168.9 kN (0.89, governs)

[p607] 2.4 Fin plate and beam web

[p608] Plate: gross 275.0 kN (0.55); net 291.6 kN (0.51); block (Ant = 390, Anv = 1250 mm²) 262.4 kN (0.57); bending not critical.

[p609] Notched web: Vpl,N,Rd = 377.3 kN (0.40); net 357.5 kN (0.42); block (Anv = 1073, Ant = 214.6 mm²) 35.2 + 170.4 = 205.6 kN (0.73).

[p610] 2.5 Notched beam resistance

[p611] MEd = 150 × 0.130 = 19.5 kNm; V/Vpl,N = 0.40 < 0.5 → no interaction.

[p612] Mc,N,Rd = 275 × 181.2×10³ = 49.8 kNm; 19.5/49.8 = 0.39 ✓

[p613] 2.6 Local stability at the notch

[p614] hb/tw = 47.97 ≤ 54.3 (S275) → limits c ≤ hb and dc ≤ hb/2.

[p615] c = 120 ≤ 355 ✓; dc = 50 ≤ 177.5 ✓ → no further check (if not laterally restrained, stricter P358 rules apply).

[p616] 2.7 Weld and supporting member

[p617] Weld full strength: a ≥ 5.04 mm; a = 5.6 ✓. Direct: 340.9 (shear) and 464.9 N/mm (bending) → 576.5 N/mm vs 1247.6 (0.46).

[p618] Primary web local shear: 220 × 10.1 × 275/√3 = 352.8 kN (0.43).

[p619] Punching (P358): tp ≤ tw,s·fu/(fy,p·γM2) = 12.05 mm; tp = 10 ✓.

[p620] 2.8 Tying resistance (FEd = 60 kN)

[p621] Lowest 250.7 kN → 0.24 ✓.

[p622] 2.9 Governing resistance and conclusion

[p623] The connection and notched secondary beam are adequate, with notch stability relying on lateral restraint of the secondary beam.

[p624] References: BS EN 1993-1-8 and UK NA; BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P358; SCI P363.

[p625] CN3 — Partial-depth end plate: 457 × 191 × 67 UKB to the web of a 305 × 305 × 118 UKC (all S275)

[p626] Result: adequate. Shear: supported beam web governs, 391.4 kN against 300 kN, 0.77. Tying: end-plate mode 1, 300.3 kN against 90 kN, 0.30.

[p627] Design basis and adopted route

[p628] Standards: BS EN 1993-1-8 and BS EN 1993-1-1 with UK NAs; SCI P358 partial-depth end plate procedure.

[p629] Interpretations:

[p630] Nominally pinned; plate welded to the beam web only.

[p631] Shear: beam web → welds → plate → 8 bolts in single shear → column web.

[p632] Threads in shear plane; d0 = 22 mm.

[p633] Column fy = 265 N/mm² (flange value, conservative), fu = 410 N/mm².

[p634] Tying separate, γMu = 1.1.

[p635] 2.1 Section and material properties

[p636] Beam: h = 453.4, tw = 8.5 mm; fy = 275, fu = 410.

[p637] Column: tw,c = 12.0 mm; d = 246.7 mm.

[p638] End plate: 290 × 150 × 10 mm S275; n1 = 4, p1 = 70, e1 = 40, p3 = 90, e2 = 30 mm.

[p639] Bolts: 8 × M20 8.8; Fv,Rd = 94.08 kN; Ft,Rd,u = 160.4 kN.

[p640] Welds: 6 mm fillets, a = 4.2 mm.

[p641] 2.2 Connection detailing

[p642] 2.3 Beam-web welds

[p643] leff = 290 − 12 = 278 mm each side; Fw,Rd = 222.8 × 4.2 = 935.7 N/mm.

[p644] VRd = 2 × 935.7 × 278 = 520.3 kN (0.58 ✓)

[p645] 2.4 Supported beam web

[p646] VRd = tw·hp·fy/√3 = 8.5 × 290 × 158.77 = 391.4 kN (0.77 ✓, governs)

[p647] 2.5 Bolt group and end plate

[p648] Bolt shear: 0.8 × 8 × 94.08 = 602.1 kN (0.50)

[p649] Plate bearing: αb = 0.606, k1 = 2.12 → Fb,Rd = 84.2 kN; 8 × 84.2 = 673.7 kN (0.45)

[p650] Column web bearing: αb = 0.811, k1 = 2.5 → 159.5 kN; 1276 kN

[p651] Plate shear (two planes): gross 725.1 kN; net 765.1 kN; block (Ant = 190, Anv = 1730 mm²) 611.7 kN (0.49)

[p652] 2.6 Supporting column web

[p653] Local shear (one plane over hp): 290 × 12 × 265/√3 = 532.4 kN (0.56); net: 459.0 kN (0.65). Bearing 1276 kN ✓.

[p654] 2.7 Tying resistance (FEd = 90 kN)

[p655] End plate T-stub (Σleff = hp = 290 mm): m = 36.0 mm, n = 30 mm, Mpl,u = 2.702 kNm → mode 1 300.3 kN; mode 2 665.0 kN; mode 3 1283 kN.

[p656] Beam web tension: 8.5 × 290 × 410/1.1 = 918.8 kN.

[p657] Welds: full strength ✓.

[p658] Column web (P358 yield-line expression): mpl,u = 13 418 N·mm/mm; η1 = 0.851, β1 = 0.365, γ1 = 0.089 → FRd,u = 336.7 kN (0.27).

[p659] Governing: mode 1, 300.3 kN → 0.30 ✓.

[p660] 2.8 Governing resistance and conclusion

[p661] The partial-depth end-plate joint is adequate.

[p662] References: BS EN 1993-1-8 and UK NA; BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P358; SCI P363.

[p663] CN4 — Full-depth end plate: 533 × 210 × 82 UKB (S355) to the flange of a 356 × 368 × 153 UKC (S355); end plate S275

[p664] Result: adequate. Shear: bolt shear governs, 903.2 kN against 750 kN, 0.83. Tying: end-plate mode 1, 383.0 kN against 150 kN, 0.39.

[p665] Design basis and adopted route

[p666] Standards: BS EN 1993-1-8 and BS EN 1993-1-1 with UK NAs; SCI P358.

[p667] Interpretations:

[p668] Nominally pinned; only the web welds carry shear (conservative).

[p669] Plate projects 8 mm above the beam (90 − 82); same assumed at the bottom → hp = 544.3 mm; bottom bolt row 104.3 mm above plate bottom.

[p670] Threads in shear plane; d0 = 22 mm.

[p671] Plate fy = 275, fu = 410; beam fy = 355, fu = 470; column fy = 345, fu = 470 N/mm². Welds use the weaker part (fu = 410, βw = 0.85).

[p672] Tying separate, γMu = 1.1.

[p673] 2.1 Section and material properties

[p674] Beam: h = 528.3, b = 208.8, tw = 9.6, tf = 13.2, r = 12.7 mm, A = 105 cm²; Av = 5450 mm².

[p675] Column: h = 362.0, b = 370.5, tw = 12.3, tf = 20.7, r = 15.2 mm.

[p676] End plate 544.3 × 250 × 12 mm. Bolts 12 × M20 8.8 (2 × 6), p1 = 70, p3 = 140, e2 = 55 mm.

[p677] Welds: 8 mm fillets, a = 5.6 mm; Fw,Rd = 1247.6 N/mm.

[p678] 2.2 Connection detailing

[p679] 2.3 Beam-to-plate welds

[p680] lw = 501.9 − 16 = 485.9 mm each side; VRd = 2 × 485.9 × 1247.6 = 1212.4 kN (0.62 ✓)

[p681] 2.4 Supported beam web

[p682] Vpl,Rd = 5450 × 355/√3 = 1117.0 kN (0.67 ✓)

[p683] 2.5 Bolt group and connected parts

[p684] Bolt shear: 0.8 × 12 × 94.08 = 903.2 kN (0.83 ✓, governs)

[p685] Plate bearing: αb = 0.811, k1 = 2.5 → 159.5 kN per bolt (> Fv,Rd)

[p686] Column-flange bearing: 315.5 kN per bolt → 3786 kN

[p687] Plate shear: gross 1633 kN; net 1874 kN; block (Ant = 528, Anv = 3828 mm²) 1389 kN — not critical.

[p688] 2.6 Supporting column

[p689] Flange bearing 3786 kN (0.20 ✓). Member design of the column for the added reaction is outside the scope.

[p690] 2.7 Tying resistance (FEd = 150 kN)

[p691] End plate T-stub (Σleff = 6 × 70 = 420 mm): m = 58.9 mm, n = 55 mm, Mpl,u = 5.636 kNm → mode 1 383.0 kN; mode 2 1028.5 kN; mode 3 1924 kN.

[p692] Column flange T-stub: m = 51.7, n = 64.6 mm → mode 1 1487.6 kN; mode 2 1399.7 kN.

[p693] Beam web tension over the bolt group: 1722.8 kN. Welds full strength ✓.

[p694] Governing: 383.0 kN → 0.39 ✓.

[p695] 2.8 Governing resistance and conclusion

[p696] The full-depth end-plate joint is adequate. The 12 mm plate is close to the 12.3 mm ductility limit; a thicker plate should not be substituted without rechecking.

[p697] References: BS EN 1993-1-8 and UK NA; BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P358; SCI P363.

[p698] CN5 — Bearing splice of two 305 × 305 × 118 UKC (S355) column lengths; S275 cover plates; preloaded M20 8.8 bolts

[p699] Result: adequate. Governing check: SLS slip, 149.7 kN against 140.2 kN net tension, 0.94. ULS flange bolt group 0.76.

[p700] Design basis and adopted route

[p701] Standards: BS EN 1993-1-8 and BS EN 1993-1-1 with UK NAs; SCI P358 bearing-splice procedure. Category B bolts (slip-resistant at SLS, shear/bearing at ULS).

[p702] Load transfer and interpretations:

[p703] Axial compression in direct bearing.

[p704] Moment: compression-flange force in bearing; tension flange carries net tension MEd/hc − N/2 through its cover plate.

[p705] hc = h − tf = 295.8 mm (conservative; plates act ~329.5 mm apart).

[p706] No design shear given; web plates taken as a pair (double shear).

[p707] NEd,G = 900 kN (ULS) and 700 kN (SLS) used as supplied.

[p708] γM0 = 1.0; γM2 = 1.25; γM3,ser = 1.1; γMu = 1.1.

[p709] 2.1 Section and material properties

[p710] Column: h = 314.5, b = 307.4, tw = 12.0, tf = 18.7 mm, A = 150 cm²; fy = 345, fu = 470 N/mm².

[p711] Flange plates S275: 630 × 210 × 15 mm; fy = 275, fu = 410; gauge 150, edge 30, pitch 90, end 75 (plate) / 60 (column); 6 bolts each side.

[p712] Web plates S275: 300 × 170 × 10 mm; pitch 75, gauge 100, end 35 (plate) / 40 (column), edge 35; 4 bolts each side.

[p713] Bolts: As = 245 mm²; Fv,Rd = 94.08 kN; Fp,C = 137.2 kN; Fv,Rd,u = 106.9 kN.

[p714] 2.2 Splice detailing and load transfer

[p715] Ends in full contact; splice material needed for the minimum resistance and alignment [1-8, 6.2.7.1(14)–(15)].

[p716] Flange plate tp ≥ max(tf/2 = 9.4; 10) mm → 15 ✓ [P358].

[p717] Table 3.3 spacings all comply (e1 75/60, e2 30, p1 90, p2 150 ≤ 200; web 35/40/35/75/100).

[p718] Lj = 180 mm < 15d = 300 mm → no long-joint reduction.

[p719] 2.3 Net tension in the flange plates

[p720] Net tension occurs at ULS and SLS and is significant: about half the gross plate resistance at ULS, and its presence at SLS means slip could open the contact — hence preloaded bolts checked for SLS slip.

[p721] 2.4 Flange cover-plate resistance (429.0 kN)

[p722] Gross: 210 × 15 × 275 = 866.3 kN (0.50)

[p723] Net: Anet = 2490 mm²; 0.9 × 2490 × 410/1.25 = 735.0 kN (0.58) (835.3 kN with γM2 = 1.10)

[p724] Block tearing [Eq. (3.9)]: Anv = 6000 mm²; edge blocks Ant = 570 mm² → 1139.6 kN; central block 1582.4 kN (0.38)

[p725] 2.5 Flange bolt-group resistance (ULS)

[p726] Plate bearing: αb = 1.0, k1 = 2.12 → 208.4 kN per bolt

[p727] Column-flange bearing: αb = 0.909, k1 = 2.5 → 319.6 kN per bolt

[p728] Group: 6 × min(94.08; 208.4; 319.6) = 564.5 kN → 0.76 ✓

[p729] 2.6 Slip at serviceability (Category B)

[p730] Fs,Rd,ser = 1.0 × 1 × 0.2 × 137.2/1.1 = 24.95 kN per bolt; 6 bolts = 149.7 kN

[p731] 140.2/149.7 = 0.94 ✓ (governs). With hc = h: 111.0 kN, 0.74.

[p732] 2.7 Minimum splice resistance [1-8, 6.2.7.1(14)]

[p733] 0.25 × 1500 = 375 kN. Each flange share (Af/A = 0.383): 143.7 kN vs 564.5 kN (0.25 ✓). Web share 87.6 kN vs 546.9 kN (0.16 ✓).

[p734] 2.8 Tying resistance (300 kN, γMu = 1.1)

[p735] Flange bolts: 12 × 106.9 = 1282.9 kN (0.23 ✓); flange plates net 2 × 835.3 = 1670.6 kN ✓; bearing 236.9 kN per bolt — not governing.

[p736] 2.9 Web connection and conclusion

[p737] Web plates carry only their share of the 25% minimum (87.6 kN) and keep the ends aligned; with no design shear, other web checks are exempt.

[p738] Web bolts (double shear): per bolt min(188.2; 173.9; 136.7) = 136.7 kN; 4 bolts 546.9 kN ✓.

[p739] The bearing splice is adequate. It depends on preloaded bolts and achieving the class D (μ = 0.2) surface; a better surface class adds margin.

[p740] References: BS EN 1993-1-8 and UK NA; BS EN 1993-1-1 and UK NA; BS EN 10025-2:2004; SCI P358; SCI P363.


Table 1


Case | Member / joint | Governing check | Utilisation

CO1 | 305×305×118 UKC S355 column, 5.0 m | Minor-axis flexural buckling | 0.96

BM1 | 457×191×67 UKB S275, 7.2 m, deck-restrained | Cross-section bending | 0.82

BM2 | 533×210×92 UKB S275, 6.0 m, end restraint only | Lateral-torsional buckling | 0.95

BM3 | 406×178×60 UKB S355, 8.0 m, third-point loads | LTB of central segment | 0.89

BM4 | 305×305×97 UKC S275, biaxial edge beam | Member interaction (6.62) | 0.82

BM5 | 610×229×125 UKB S275, 1300 kN point load | Bending under high shear | 0.85

CO2 | 254×254×89 UKC S275, mid-height tie | Torsional buckling | 0.81

CO3 | 203×203×60 UKC S355, Lcr = 0.85L | Minor-axis flexural buckling | 0.85

CO4 | 250×150×10 RHS S355H, 6.0 m | Minor-axis flexural buckling | 0.91

CO5 | 406×178×74 UKB S275 strut, 3.0 m | Minor-axis flexural buckling | 0.78

BC1 | 254×254×73 UKC S275 beam-column | Member interaction (6.62) | 0.81

BC2 | 305×305×118 UKC S355, ψ = −0.5 | Member interaction (6.62) | 0.80

BC3 | 406×178×60 UKB S275, N + UDL, purlins 3 m | Member interaction (6.62) | 0.99

BC4 | 300×200×10 RHS S355H, N + biaxial | Member interaction (6.61) | 0.68

BC5 | 203×203×52 UKC S355, mid-height restraint | Member interaction (6.62) | 0.70

CN1 | Fin plate to column flange | Bolt bearing on beam web | 0.91

CN2 | Fin plate to primary web, notched beam | Bolt bearing on beam web | 0.89

CN3 | Partial-depth end plate to column web | Supported beam web shear | 0.77

CN4 | Full-depth end plate to column flange | Bolt shear | 0.83

CN5 | Bearing column splice | Slip at SLS | 0.94


Table 2


Property | Value

h / b | 314.5 mm / 307.4 mm

tw / tf / r | 12.0 mm / 18.7 mm / 15.2 mm

d (depth between fillets) | 246.7 mm

A | 150 cm²

Iy / Iz | 27 700 cm⁴ / 9 060 cm⁴

iy / iz | 13.6 cm / 7.77 cm

IT | 161 cm⁴

Iw | 1.98 dm⁶ = 1.98 × 10¹² mm⁶


Table 3


Mode | Ncr (kN) | λ̄ | Curve | χ | NRd (kN) | NEd/NRd

Cross-section | – | – | – | – | 5175 | 0.62

Flexural y–y | 22 965 | 0.475 | b | 0.895 | 4633 | 0.69

Flexural z–z | 7511 | 0.830 | c | 0.643 | 3329 | 0.96

Torsional (≡ TF) | 12 020 | 0.656 | c | 0.752 | 3890 | 0.82


Table 4


h | b | tw | tf | r | d (= cw)

453.4 mm | 189.9 mm | 8.5 mm | 12.7 mm | 10.2 mm | 407.6 mm


Table 5


A | Iz | Wpl,y | IT | Iw

85.5 cm² | 1 450 cm⁴ | 1 470 cm³ | 37.1 cm⁴ | 0.705 dm⁶


Table 6


Check | Action | Resistance | Utilisation

Shear | 185 kN | 649.9 kN | 0.29

Bending | 330 kNm | 404.3 kNm | 0.82

LTB (χLT = 1.0) | 330 kNm | 404.3 kNm | 0.82


Table 7


h | b | tw | tf | r | d (= cw)

533.1 mm | 209.3 mm | 10.1 mm | 15.6 mm | 12.7 mm | 476.5 mm


Table 8


A | Iz | Wpl,y | IT | Iw

117 cm² | 2 390 cm⁴ | 2 360 cm³ | 75.7 cm⁴ | 1.60 dm⁶


Table 9


Check | Action | Resistance | Utilisation

Shear | 240 kN | 908.7 kN | 0.26

Bending | 360 kNm | 649.0 kNm | 0.55

LTB, L = 6.0 m | 360 kNm | 378.3 kNm | 0.95


Table 10


h | b | tw | tf | r | d (= cw)

406.4 mm | 177.9 mm | 7.9 mm | 12.8 mm | 10.2 mm | 360.4 mm


Table 11


A | Iz | Wpl,y | IT | Iw

76.5 cm² | 1 200 cm⁴ | 1 200 cm³ | 33.3 cm⁴ | 0.465 dm⁶


Table 12


Check | Action | Resistance | Utilisation

Shear | 112.5 kN | 708.7 kN | 0.16

Bending | 300 kNm | 426.0 kNm | 0.70

LTB, central segment | 300 kNm | 338.2 kNm | 0.89

LTB, end segments | 300 kNm | 426.0 kNm | 0.70


Table 13


h | b | tw | tf | r | d | A

307.9 mm | 305.3 mm | 9.9 mm | 15.4 mm | 15.2 mm | 246.7 mm | 123 cm²


Table 14


Iz | iz | Wpl,y | Wpl,z | IT | Iw

7 310 cm⁴ | 7.69 cm | 1 590 cm³ | 726 cm³ | 91.2 cm⁴ | 1.56 dm⁶


Table 15


Check | Utilisation

Shear Vz / Vy | 0.36 / 0.02

Cross-section, biaxial (6.41) | 0.55

LTB alone | 0.60

Interaction (6.61) | 0.70

Interaction (6.62) | 0.82


Table 16


h | b | tw | tf | r | d (= cw)

612.2 mm | 229.0 mm | 11.9 mm | 19.6 mm | 12.7 mm | 547.6 mm


Table 17


A | Iz | Wpl,y | IT | Iw

159 cm² | 3 930 cm⁴ | 3 680 cm³ | 154 cm⁴ | 3.45 dm⁶


Table 18


Check | Action | Resistance | Utilisation

Shear, short span | 975 kN | 1171.1 kN | 0.83

Bending + high shear (left of load) | 731 kNm | 860.7 kNm | 0.85

Bending, right of load | 731 kNm | 975.2 kNm | 0.75

LTB, 2.25 m segment | 731 kNm | 975.2 kNm | 0.75


Table 19


h | b | tw | tf | r | d

260.3 mm | 256.3 mm | 10.3 mm | 17.3 mm | 12.7 mm | 200.3 mm


Table 20


A | Iy | Iz | IT | Iw

113 cm² | 14 300 cm⁴ | 4 860 cm⁴ | 102 cm⁴ | 0.717 dm⁶


Table 21


Mode | Lcr (m) | Ncr (kN) | λ̄ | Curve | χ | NRd (kN) | NEd/NRd

Cross-section | – | – | – | – | – | 2994.5 | 0.60

Flexural y–y | 7.0 | 6048.7 | 0.704 | b | 0.782 | 2340.7 | 0.77

Flexural z–z | 3.5 | 8222.8 | 0.604 | c | 0.783 | 2345.7 | 0.77

Torsional (≡ TF) | 7.0 | 6661.3 | 0.671 | c | 0.743 | 2224.5 | 0.81


Table 22


h | b | tw | tf | r | d

209.6 mm | 205.8 mm | 9.4 mm | 14.2 mm | 10.2 mm | 160.8 mm


Table 23


A | Iy | Iz | IT | Iw

76.4 cm² | 6 130 cm⁴ | 2 070 cm⁴ | 47.2 cm⁴ | 0.197 dm⁶


Table 24


Mode | Lcr (m) | Ncr (kN) | λ̄ | Curve | χ | NRd (kN) | NEd/NRd

Cross-section | – | – | – | – | – | 2712.2 | 0.48

Flexural y–y | 3.825 | 8683.9 | 0.559 | b | 0.857 | 2324.8 | 0.56

Flexural z–z | 3.825 | 2932.4 | 0.962 | c | 0.563 | 1525.5 | 0.85

Torsional | 4.5 | 5440.7 | 0.706 | c | 0.721 | 1955.3 | 0.66


Table 25


h | b | t | A | Iy | Iz | iy | iz | IT

250 mm | 150 mm | 10.0 mm | 74.9 cm² | 6 174 cm⁴ | 2 755 cm⁴ | 9.08 cm | 6.06 cm | 6 090 cm⁴


Table 26


Mode | Ncr (kN) | λ̄ | Curve | χ | NRd (kN) | NEd/NRd

Cross-section | – | – | – | – | 2660.0 | 0.43

Flexural y–y | 3554.5 | 0.865 | a | 0.757 | 2012.3 | 0.57

Flexural z–z | 1586.1 | 1.295 | a | 0.473 | 1258.6 | 0.91


Table 27


h | b | tw | tf | r | d

412.8 mm | 179.5 mm | 9.5 mm | 16.0 mm | 10.2 mm | 360.4 mm


Table 28


A | Iy | Iz | IT | Iw

94.5 cm² | 27 300 cm⁴ | 1 550 cm⁴ | 62.8 cm⁴ | 0.608 dm⁶


Table 29


Mode | Ncr (kN) | λ̄ | Curve | χ | NRd (kN) | NEd/NRd

Cross-section (Class 3) | – | – | – | – | 2598.8 | 0.54

Flexural y–y | 62 869 | 0.203 | a | 0.999 | 2596.9 | 0.54

Flexural z–z | 3569.5 | 0.853 | b | 0.691 | 1795.9 | 0.78

Torsional | 6252.6 | 0.645 | b | 0.814 | 2115.4 | 0.66


Table 30


h | b | tw | tf | r | d

254.1 mm | 254.6 mm | 8.6 mm | 14.2 mm | 12.7 mm | 200.3 mm


Table 31


A | Iy | Iz | Wpl,y | Wpl,z | IT | Iw

93.1 cm² | 11 400 cm⁴ | 3 910 cm⁴ | 992 cm³ | 465 cm³ | 57.6 cm⁴ | 0.562 dm⁶


Table 32


Check | Utilisation

Cross-section (6.41) | 0.09

Shear | 0.03

Flexural buckling y / z (N alone) | 0.40 / 0.58

Torsional buckling | 0.47

LTB | χLT = 1.0

Interaction (6.61) | 0.57

Interaction (6.62) | 0.81


Table 33


h | b | tw | tf | r | d

314.5 mm | 307.4 mm | 12.0 mm | 18.7 mm | 15.2 mm | 246.7 mm


Table 34


A | Iy | Iz | Wpl,y | IT | Iw

150 cm² | 27 700 cm⁴ | 9 060 cm⁴ | 1 960 cm³ | 161 cm⁴ | 1.98 dm⁶


Table 35


Check | Utilisation

Cross-section, N + My | 0.41

Shear | 0.07

Flexural buckling y / z | 0.46 / 0.61

Torsional buckling | 0.55

LTB | χLT = 1.0

Interaction (6.61) | 0.58

Interaction (6.62) | 0.80


Table 36


h | b | tw | tf | r | d

406.4 mm | 177.9 mm | 7.9 mm | 12.8 mm | 10.2 mm | 360.4 mm


Table 37


A | Iy | Iz | Wpl,y | IT | Iw

76.5 cm² | 21 600 cm⁴ | 1 200 cm⁴ | 1 200 cm³ | 33.3 cm⁴ | 0.465 dm⁶


Table 38


Check | Utilisation

Cross-section, N + My | 0.67

Shear | 0.18

Flexural buckling y / z | 0.13 / 0.18

LTB (bending alone) | 0.83

Interaction (6.61) | 0.97

Interaction (6.62) | 0.99


Table 39


A | Iy | Iz | iy | iz | Wpl,y | Wpl,z | IT

94.9 cm² | 11 819 cm⁴ | 6 278 cm⁴ | 11.16 cm | 8.13 cm | 955.5 cm³ | 720.9 cm³ | 12 908 cm⁴


Table 40


Check | Utilisation

Cross-section (6.41) | 0.22

Shear z / y | 0.02 / 0.01

Flexural buckling y / z | 0.36 / 0.41

Interaction (6.61) | 0.68

Interaction (6.62) | 0.67


Table 41


h | b | tw | tf | r | d

206.2 mm | 204.3 mm | 7.9 mm | 12.5 mm | 10.2 mm | 160.8 mm


Table 42


A | Iy | Iz | Wpl,y | Wpl,z | IT | Iw

66.3 cm² | 5 260 cm⁴ | 1 780 cm⁴ | 567 cm³ | 264 cm³ | 31.8 cm⁴ | 0.167 dm⁶


Table 43


Check | Utilisation

Cross-section (6.41) | 0.13

Flexural buckling y / z | 0.38 / 0.37

Torsional buckling | 0.33

LTB | χLT = 1.0

Interaction (6.61) | 0.61

Interaction (6.62) | 0.70


Table 44


Item | Requirement | Provided | 

e1 (plate) | ≥ 1.2d0 = 26.4 mm | 40 | ✓

e2 (plate) | ≥ 26.4 mm | 50 | ✓

e2,b | ≥ 2d = 40 mm (P358) | 40 | ✓

p1 | 48.4 ≤ p1 ≤ 110.6 mm | 70 | ✓

Plate thickness | tp ≤ 0.5d = 10 mm | 10 | ✓ (at limit)

Plate depth | hp ≥ 0.6hb = 243.8 mm | 290 | ✓

Short fin plate | z ≤ tp/0.15 = 66.7 mm | 50 | ✓

Weld | full strength, a ≥ 0.50tp | 5.6 | ✓


Table 45


Mode | Resistance (kN)

Bolts in shear | 427.6

Plate bearing | 564.7

Beam-web bearing | 356.9

Plate gross / net tension | 797.5 / 677.6

Plate block tearing | 660.6

Beam web net tension / block tearing | 535.3 / 496.8


Table 46


Check | Resistance | Utilisation

Bolt shear | 285.7 kN | 0.88

Plate bearing | 327.9 kN | 0.76

Beam-web bearing | 276.1 kN | 0.91

Fin plate (block) | 338.6 kN | 0.74

Beam web (net) | 523.2 kN | 0.48

Welds | 1247.6 N/mm | 0.50

Tying | 356.9 kN | 0.22


Table 47


Item | Requirement | Provided | 

e1 / e2 (plate) | ≥ 26.4 mm | 40 / 50 | ✓

e1,b (to notched edge) | ≥ 26.4 mm | 60 | ✓

e2,b | ≥ 2d = 40 mm | 40 | ✓

p1 | 48.4 ≤ p1 ≤ 103.6 mm | 70 | ✓

tp ≤ 0.5d | 10 mm | 10 | ✓

hp ≥ 0.6hb | 213 mm | 220 | ✓

Short plate z ≤ tp/0.15 | 66.7 mm | 50 | ✓

Notch depth | ≤ hb/2 = 177.5; clears tf + r = 28.3 mm | 50 | ✓

Notch length | clears flange outstand 89.6 mm | 120 | ✓

Plate within notched depth | — | top 20 mm below notch root | ✓


Table 48


Mode | Resistance (kN)

Bolt shear | 320.7

Plate bearing | 423.6

Web bearing | 250.7

Plate net / block | 516.6 / 481.7

Web net / block | 382.3 / 332.9


Table 49


Check | Utilisation

Bolt group, web bearing | 0.89

Bolt shear / plate bearing | 0.78 / 0.66

Fin plate (block) | 0.57

Notched web, block / net shear | 0.73 / 0.42

Notch moment | 0.39

Welds / primary web | 0.46 / 0.43

Tying | 0.24


Table 50


Item | Requirement | Provided | 

e1 / e2 | ≥ 26.4 mm | 40 / 30 | ✓

p1 / p3 | ≥ 48.4 / 52.8 mm | 70 / 90 | ✓

hp ≥ 0.6hb | 272 mm | 290 | ✓

tp ≤ 0.36d√(fub/fy) [Eq. (6.32)] | 12.3 mm | 10 | ✓

Welds full strength | shear ≥ 3.03, tension ≥ 2.14 mm | 4.2 | ✓


Table 51


Check | Resistance (kN) | Utilisation

Supported beam web | 391.4 | 0.77

Column web, net local shear | 459.0 | 0.65

Beam-web welds | 520.3 | 0.58

Bolt shear | 602.1 | 0.50

End-plate block | 611.7 | 0.49

End-plate bearing | 673.7 | 0.45

Tying (mode 1) | 300.3 | 0.30


Table 52


Item | Requirement | Provided | 

e2 | ≥ 26.4 mm | 55 | ✓

e1 top / bottom | ≥ 26.4 mm | 90 / 104.3 | ✓

p1 / p3 | ≥ 48.4 / 52.8 mm | 70 / 140 | ✓

Column-flange edge distance | ≥ 26.4 mm | 115 | ✓

tp ≤ 0.36d√(fub/fy,p) [Eq. (6.32)] | 12.3 mm | 12 | ✓ (close to limit)

Welds full strength | shear ≥ 4.42, tension ≥ 3.12 mm | 5.6 | ✓


Table 53


Check | Resistance (kN) | Utilisation

Bolt shear | 903.2 | 0.83

Beam web shear | 1117.0 | 0.67

End-plate bearing | 1129.0 | 0.66

Web welds | 1212.4 | 0.62

End-plate block | 1389 | 0.54

Column-flange bearing | 3786 | 0.20

Tying (mode 1) | 383.0 | 0.39


Table 54


Combination | M/hc (kN) | N/2 (kN) | Net tension (kN)

ULS, permanent only (900 kN) | 879.0 | 450 | 429.0

ULS, total (1500 kN) | 879.0 | 750 | 129.0

SLS, permanent only (700 kN) | 490.2 | 350 | 140.2

SLS, total (1100 kN) | 490.2 | 550 | −59.8 (none)


Table 55


Check | Utilisation

Slip at SLS | 0.94

Flange bolt group, ULS | 0.76

Flange plate net / gross / block | 0.58 / 0.50 / 0.38

25% rule flange / web | 0.25 / 0.16

Tying | 0.23