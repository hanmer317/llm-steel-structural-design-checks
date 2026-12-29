[p1] I'll read the document first to see what the question is.

[p2] I checked the tabulated section properties against the section dimensions and reran all the arithmetic in a script. The column passes. Flexural buckling about the minor axis governs: Nb,z,Rd = 3329 kN against NEd = 3200 kN, which is a utilisation of 0.96. The full worked solution is below.

[p3] Design basis and adopted route

[p4] Standards: BS EN 1993-1-1:2005+A1:2014 ("EC3-1-1") with its UK National Annex ("UK NA"). Ultimate limit state, partial-factor method.

[p5] Route: The checks run in this order:

[p6] Classify the section (cl. 5.5, Table 5.2).

[p7] Check the cross-section resistance (cl. 6.2.4).

[p8] Check the member resistance with the buckling-curve method (cl. 6.3.1). This covers flexural buckling (6.3.1.3) and torsional or torsional-flexural buckling (6.3.1.4).

[p9] The buckling curves (Tables 6.1 and 6.2) allow for member imperfections, so no second-order analysis is needed.

[p10] Interpretations (my assumptions, not supplied facts):

[p11] "Pin-ended about both axes, non-sway, no intermediate restraint" means both ends are held in position and free to rotate about y and z. This is the Euler strut case, so Lcr,y = Lcr,z = L = 5.0 m (k = 1.0, with no credit for end fixity) [NCCI SN008a-EN-EU].

[p12] Torsion: I take the pinned end connections to stop twisting about the member axis but not to restrain warping (fork ends). So lT = L = 5.0 m, which is conservative.

[p13] The load is concentric with no moments or shears. This is pure axial compression, so no interaction check (cl. 6.3.3) is needed.

[p14] I take NEd = 3200 kN as the total design force, including the column's self-weight. Section 2.6 shows what happens if self-weight is added.

[p15] BS EN 1993-1-8: no connection checks are in scope. It matters only because the end joints must act as nominally pinned [EN 1993-1-8 cl. 5.2.2.2] while giving the position and twist restraint assumed in items 1 and 2.

[p16] 2.1 Section and material properties

[p17] 305 × 305 × 118 UKC [SCI P363 "Blue Book", UKC dimensions and properties table]

[p18] Check from the dimensions:

[p19] A = 2btf + (h − 2tf)tw + (4 − π)r² = 15 020 mm² ✓

[p20] Iw = Iz(h − tf)²/4 = 9060×10⁴ × 295.8²/4 = 1.98×10¹² mm⁶ ✓

[p21] Material: S355

[p22] fy: tf = 18.7 mm falls in the 16 < t ≤ 40 mm band. UK NA NA.2.4 (to cl. 3.2.1(1)) requires the product-standard value, not the Table 3.1 simplification. So fy = ReH = 345 N/mm² [BS EN 10025-2:2004, Table 7]. I use this flange value (the thickest element) for the whole section.

[p23] E = 210 000 N/mm² and G = E/2(1+ν) ≈ 81 000 N/mm² [cl. 3.2.6(1)]

[p24] ε = √(235/345) = 0.825 [Table 5.2]

[p25] γM0 = 1.00 and γM1 = 1.00 [UK NA, NA.2.15 to cl. 6.1(1)]

[p26] A·fy = 15 000 × 345 = 5175 kN

[p27] 2.2 Cross-section classification [cl. 5.5.2, Table 5.2]

[p28] Web (internal part in compression, sheet 1): cw = 314.5 − 2(18.7) − 2(15.2) = 246.7 mm. cw/tw = 246.7/12.0 = 20.6, which is ≤ 33ε = 27.2, so Class 1.

[p29] Flange (outstand in compression, sheet 2): cf = (307.4 − 12.0 − 30.4)/2 = 132.5 mm. cf/tf = 132.5/18.7 = 7.09, which is ≤ 9ε = 7.43, so Class 1.

[p30] Section: Class 1 [cl. 5.5.2(6)]. 

[p31] If the 12 mm web is checked with fy = 355 instead, 33ε = 26.9 and the web is still Class 1.

[p32] The Class 1–3 branch applies throughout, so the gross area is used with no effective area.

[p33] 2.3 Cross-section compression resistance [cl. 6.2.4]

[p34] Nc,Rd = A·fy/γM0 = 15 000 × 345/1.00 = 5175 kN [Eq. (6.10)] 

[p35] This uses the gross area. I assume no oversize or unfilled holes [6.2.4(3)].

[p36] NEd/Nc,Rd = 3200/5175 = 0.62 ≤ 1.0 ✓ [Eq. (6.9)]

[p37] 2.4 Flexural buckling [cl. 6.3.1.1–6.3.1.3]

[p38] Equations used:

[p39] Ncr = π²EI/Lcr², using the gross section

[p40] λ̄ = √(A·fy/Ncr) = Lcr/(i·λ1) [Eq. (6.50), Class 1–3]

[p41] Φ = 0.5[1 + α(λ̄ − 0.2) + λ̄²] and χ = 1/[Φ + √(Φ² − λ̄²)] ≤ 1.0 [Eq. (6.49)]

[p42] Nb,Rd = χ·A·fy/γM1 [Eq. (6.47)]

[p43] Buckling curves [Table 6.2]: rolled I-section, h/b = 1.02 ≤ 1.2, tf ≤ 100 mm, S355.

[p44] y–y: curve b (α = 0.34) [Table 6.1]

[p45] z–z: curve c (α = 0.49) [Table 6.1]

[p46] Major axis (y–y), Lcr = 5000 mm

[p47] Ncr,y = π² × 210 000 × 27 700×10⁴ / 5000² = 22 965 kN

[p48] λ̄y = √(5175/22 965) = 0.4747

[p49] Φy = 0.5[1 + 0.34(0.2747) + 0.2253] = 0.6594

[p50] χy = 1/(0.6594 + √(0.4348 − 0.2253)) = 1/(0.6594 + 0.4576) = 0.8953

[p51] Nb,y,Rd = 0.8953 × 5175 = 4633 kN, so NEd/Nb,y,Rd = 0.69 ✓

[p52] Minor axis (z–z), Lcr = 5000 mm

[p53] Ncr,z = π² × 210 000 × 9060×10⁴ / 5000² = 7511 kN

[p54] λ̄z = √(5175/7511) = 0.8300 

[p55] Cross-check with λ1 = π√(E/fy) = 77.5: 5000/(77.7 × 77.5) = 0.830 ✓

[p56] Φz = 0.5[1 + 0.49(0.6300) + 0.6890] = 0.9988

[p57] χz = 1/(0.9988 + √(0.9977 − 0.6890)) = 1/(0.9988 + 0.5556) = 0.6433

[p58] Nb,z,Rd = 0.6433 × 5175 = 3329 kN, so NEd/Nb,z,Rd = 0.96 ✓

[p59] Buckling can't be ignored in any mode. λ̄ > 0.2 for every mode, and NEd/Ncr > 0.04 (0.139 for y–y, 0.426 for z–z) [cl. 6.3.1.2(4)].

[p60] 2.5 Torsional and torsional-flexural buckling [cl. 6.3.1.4]

[p61] Applicability: cl. 6.3.1.4(1) requires open sections to be checked for torsional (T) and torsional-flexural (TF) buckling.

[p62] The UKC is doubly symmetric, so its shear centre is at the centroid (y0 = z0 = 0).

[p63] The general elastic stability equation is i0²(N − Ncr,y)(N − Ncr,z)(N − Ncr,T) − N²y0²(N − Ncr,z) − N²z0²(N − Ncr,y) = 0.

[p64] With y0 = z0 = 0 it reduces to (N − Ncr,y)(N − Ncr,z)(N − Ncr,T) = 0. The modes separate into two pure flexural modes and one pure torsional mode.

[p65] Coupled TF buckling therefore can't happen, and the TF check is the same as the torsional check.

[p66] Torsional critical force: Ncr,T = (1/i0²)(G·IT + π²E·Iw/lT²) [NCCI SN001a-EN-EU; the same expression is in BS EN 1993-1-3 cl. 6.2.3(5)], with lT = 5000 mm.

[p67] i0² = (Iy + Iz)/A + y0² + z0² = 36 760×10⁴/15 000 = 24 507 mm²

[p68] G·IT = 81 000 × 161×10⁴ = 1.304×10¹¹ N·mm²

[p69] π²E·Iw/lT² = π² × 210 000 × 1.98×10¹²/5000² = 1.642×10¹¹ N·mm²

[p70] Ncr,T = 2.946×10¹¹/24 507 = 12 020 kN

[p71] Equivalence in code form: BS EN 1993-1-3 cl. 6.2.3(7) with y0 = 0 (β = 1) gives Ncr,TF = (Ncr,y/2)[1 + ρ − |1 − ρ|], where ρ = 12 020/22 965 = 0.523.

[p72] So Ncr,TF = min(Ncr,y, Ncr,T) = 12 020 kN = Ncr,T.

[p73] Clause 6.3.1.4(2) takes Ncr = Ncr,TF, not more than Ncr,T, so Ncr = 12 020 kN.

[p74] Resistance:

[p75] λ̄T = √(5175/12 020) = 0.6562 [Eq. (6.52)]

[p76] The curve is the z–z one [cl. 6.3.1.4(3)], so curve c, α = 0.49.

[p77] ΦT = 0.5[1 + 0.49(0.4562) + 0.4305] = 0.8270

[p78] χT = 1/(0.8270 + √(0.6840 − 0.4305)) = 1/(0.8270 + 0.5034) = 0.7516

[p79] Nb,T,Rd = 0.7516 × 5175 = 3890 kN, so NEd/Nb,T,Rd = 0.82 ✓

[p80] Ncr,T (12 020 kN) is well above Ncr,z (7511 kN), so torsional buckling doesn't govern. That is normal for a stocky hot-rolled H-section.

[p81] 2.6 Governing resistance and conclusion

[p82] Governing mode: flexural buckling about the minor (z–z) axis. Nb,Rd = 3329 kN ≥ NEd = 3200 kN, so NEd/Nb,Rd = 0.961 ≤ 1.0 [Eq. (6.46)].

[p83] The 305 × 305 × 118 UKC in S355 is adequate for 3200 kN over a 5.0 m pin-ended, non-sway length, with about 4% spare capacity.

[p84] Because the margin is small, the result depends on three things: 

[p85] the end connections really holding the column in position about both axes and stopping it twisting;

[p86] the load being truly concentric. Any nominal eccentricity moments would need a cl. 6.3.3 interaction check and would use up the margin.

[p87] using the UK NA value fy = 345 N/mm². Table 3.1's 355 N/mm² isn't permitted under the UK NA and would overstate the resistance as 3386 kN.

[p88] Self-weight: adding the factored self-weight (1.35 × 117.9 kg/m × 9.81 × 5.0 m ≈ 7.8 kN) on top of NEd raises the utilisation to 0.964. The column is still adequate.

[p89] References:

[p90] BS EN 1993-1-1:2005+A1:2014 and NA to BS EN 1993-1-1:2005+A1:2014

[p91] BS EN 10025-2:2004

[p92] BS EN 1993-1-3:2006, cl. 6.2.3 (for the elastic torsional and TF expressions)

[p93] BS EN 1993-1-8:2005, cl. 5.2.2.2

[p94] SCI P363 (Blue Book)

[p95] NCCI SN001a-EN-EU and SN008a-EN-EU

[p96] I can also put this into a Word file or a shareable doc as a calc sheet.


Table 1


Property | Value

h / b | 314.5 mm / 307.4 mm

tw / tf / r | 12.0 mm / 18.7 mm / 15.2 mm

d (depth between fillets) | 246.7 mm

A | 150 cm²

Iy / Iz | 27 700 cm⁴ / 9 060 cm⁴

iy / iz | 13.6 cm / 7.77 cm

IT | 161 cm⁴

Iw | 1.98 dm⁶ = 1.98 × 10¹² mm⁶


Table 2


Mode | Ncr (kN) | λ̄ | Curve | χ | NRd (kN) | NEd/NRd

Cross-section | – | – | – | – | 5175 | 0.62

Flexural y–y | 22 965 | 0.475 | b | 0.895 | 4633 | 0.69

Flexural z–z | 7511 | 0.830 | c | 0.643 | 3329 | 0.96

Torsional (≡ TF) | 12 020 | 0.656 | c | 0.752 | 3890 | 0.82