[p402] C061 — Channel Lintel with Torsion — 300×100×46 UKPFC, S275

[p403] 300 × 100 × 46 UKPFC, S275 Steel, L = 5.0 m

[p404] 1. Section Properties

[p405] Section: 300 × 100 × 46 UKPFC

[p406] h = 300.0 mm, b = 100.0 mm, tw = 9.0 mm, tf = 16.5 mm, r = 15.0 mm

[p407] d = 237.0 mm (between fillets)

[p408] A = 5870 mm² (58.7 cm²)

[p409] Iy = 7220 cm⁴, Iz = 584 cm⁴

[p410] Wel,y = 481 cm³, Wpl,y = 568 cm³

[p411] cy = 29.1 mm (centroid from back of web)

[p412] IT = 25.5 cm⁴, Iw = 9.64 × 10⁹ mm⁶

[p413] Plate: 240 × 10 mm (non-composite)

[p414] Plate self-weight: 0.240 × 0.010 × 78.5 = 0.188 kN/m

[p415] Material: S275 steel

[p416] tf = 16.5 mm > 16 mm → fy = 265.0 MPa

[p417] E = 210000 MPa, G = 81000 MPa

[p418] ε = √(235/265.0) = 0.9417

[p419] Shear Centre Position

[p420] bf = b - tw/2 = 100.0 - 4.5 = 95.5 mm (web CL to flange tip)

[p421] hs = h - tf = 300.0 - 16.5 = 283.5 mm (between flange centroids)

[p422] es = 3bf²tf / (6bftf + hstw)

[p423] = 3×95.5²×16.5 / (6×95.5×16.5 + 283.5×9.0)

[p424] = 451452 / 12006

[p425] = 37.6 mm (from web CL, towards back of web)

[p426] From back of web: es = 37.6 - 4.5 = 33.1 mm (behind web)

[p427] Centroid to shear centre: 29.1 + 33.1 = 62.2 mm

[p428] 2. Actions and Load Eccentricities

[p429] Characteristic loads (all permanent actions):

[p430] Outer leaf: 4.5 kN/m (2.25 kN/m² × 2.0 m wall)

[p431] Inner leaf: 3.0 kN/m (1.50 kN/m² × 2.0 m wall)

[p432] Channel self-weight: 0.45 kN/m

[p433] Plate self-weight: 0.188 kN/m

[p434] Transverse positions (from web outer face, +ve = outer leaf side):

[p435] Outer leaf centroid: +131 mm

[p436] Inner leaf centroid: -65 mm

[p437] Channel centroid: -29.1 mm

[p438] Plate centroid: +40 mm

[p439] Shear centre: +33.1 mm

[p440] Eccentricities from shear centre:

[p441] Outer leaf: 131 - 33.1 = +97.9 mm

[p442] Inner leaf: -65 - 33.1 = -98.1 mm

[p443] Channel CG: -29.1 - 33.1 = -62.2 mm

[p444] Plate CG: 40 - 33.1 = +6.9 mm

[p445] Characteristic torque per unit length about shear centre:

[p446] t = Σ(wi × ei)

[p447] = 4.5×97.9 + 3.0×-98.1 + 0.45×-62.2 + 0.188×6.9

[p448] Outer: 440.5 N = 0.4405 kNm/m

[p449] Inner: -294.3 N = -0.2943 kNm/m

[p450] SW: -28.0 N = -0.0280 kNm/m

[p451] Plate: 1.3 N = 0.0013 kNm/m

[p452] Total: 119.5 Nmm/mm = 0.1195 kNm/m = 0.1195 kNm/m

[p453] 3. ULS Load Combination

[p454] All loads are permanent (masonry + self-weight)

[p455] BS EN 1990, Eq 6.10: γG = 1.35

[p456] Total characteristic UDL: 4.5 + 3.0 + 0.45 + 0.188 = 8.138 kN/m

[p457] Design UDL: 1.35 × 8.138 = 10.99 kN/m

[p458] Design torque: 1.35 × 0.1195 = 0.1614 kNm/m = 161381.4 Nmm/mm

[p459] 4. Bending Moment and Shear

[p460] Simply supported beam, L = 5.0 m, w = 10.99 kN/m

[p461] My,Ed = wL²/8 = 10.99 × 5.0² / 8 = 34.33 kNm

[p462] VEd = wL/2 = 10.99 × 5.0 / 2 = 27.47 kN

[p463] 5. Torsional Effects

[p464] Beam restrained against torsion at ends, unrestrained against warping

[p465] Uniform design torque: t_Ed = 0.1614 kNm/m = 0.1614 × 10³ Nmm/mm

[p466] Torsion parameter:

[p467] a² = GIT/(EIw) = 81000.0×255000 / (210000.0×9.64e+09)

[p468] = 2.07e+10 / 2.02e+15

[p469] = 1.020302e-05 mm⁻²

[p470] a = 0.003194 mm⁻¹

[p471] k = aL = 0.003194 × 5000 = 15.97

[p472] k = 15.97 >> 1 → St Venant torsion dominates

[p473] C = (1 - cosh(aL))/sinh(aL) = -tanh(aL/2) = -1.000000

[p474] St Venant torque at support:

[p475] T_sv(0) = t × [C/a + L/2]

[p476] = 161.3814 × [-1.000000/0.003194 + 5000/2]

[p477] = 161.3814 × [-313.07 + 2500]

[p478] = 0.353 kNm

[p479] Pure St Venant (no warping): t×L/2 = 0.403 kNm

[p480] Ratio: 0.875 (≈ 0.875 expected for large k)

[p481] Bi-moment at midspan:

[p482] B(L/2) = -(t/a²) × [1/cosh(aL/2) - 1]

[p483] = -(161.3814/1.02e-05) × [1/cosh(7.99) - 1]

[p484] = -15817022.27 × [0.000681 - 1]

[p485] = 15806256 Nmm²

[p486] = 15.806 kNm²

[p487] Warping function (sectorial coordinate):

[p488] At flange tip: ω = hs/2 × (bf - es) = 141.8 × (95.5 - 37.6) = 8207 mm²

[p489] At web-flange junction: ω = hs/2 × es = 141.8 × 37.6 = 5330 mm²

[p490] ω_max = 8207 mm²

[p491] Warping normal stress at midspan:

[p492] σ_w = |B| × ω_max / Iw = 15806256 × 8207 / 9.64e+09

[p493] = 13.5 MPa

[p494] St Venant torsional shear stress at support:

[p495] τ_t,flange = |T_sv| × tf / IT = 352931 × 16.5 / 255000 = 22.8 MPa

[p496] τ_t,web = |T_sv| × tw / IT = 352931 × 9.0 / 255000 = 12.5 MPa

[p497] Rotation at midspan:

[p498] φ(L/2) = 0.023651 rad = 1.3551°

[p499] 6. Cross-Section Classification

[p500] Flange (outstand, BS EN 1993-1-1 Table 5.2):

[p501] c = b - tw - r = 100.0 - 9.0 - 15.0 = 76.0 mm

[p502] c/tf = 76.0/16.5 = 4.61

[p503] 9ε = 8.48 → c/tf = 4.61 ≤ 8.48 → Class 1 ✓

[p504] Web (internal, in bending, Table 5.2):

[p505] c/tw = d/tw = 237.0/9.0 = 26.3

[p506] 72ε = 67.8 → 26.3 ≤ 67.8 → Class 1 ✓

[p507] Overall: Class 1

[p508] 7. Cross-Section Resistance

[p509] 7a. Bending Resistance (Major Axis)

[p510] Mc,y,Rd = Wpl,y × fy / γM0 = 568×10³ × 265.0 / 1.0

[p511] = 150.5 kNm

[p512] My,Ed / Mc,y,Rd = 34.33 / 150.5 = 0.228 (22.8%)

[p513] 7b. Shear Resistance

[p514] Av = A - 2btf + (tw + 2r)tf = 5870 - 2×100.0×16.5 + (9.0+2×15.0)×16.5

[p515] = 5870 - 3300 + 644 = 3214 mm²

[p516] Min: η×hw×tw = 1.0×267×9.0 = 2403 mm²

[p517] Av = 3214 mm²

[p518] Vpl,Rd = 3214 × 265.0 / (√3 × 1.0) / 1000 = 491.7 kN

[p519] VEd / Vpl,Rd = 27.5 / 491.7 = 0.056 (5.6%)

[p520] VEd < 0.5 Vpl,Rd → Low shear ✓

[p521] 7c. Combined Bending + Warping Stresses at Midspan

[p522] σ_My = My,Ed / Wel,y = 34333875 / 481000 = 71.4 MPa

[p523] σ_w = 13.5 MPa (warping normal stress)

[p524] σ_total = 71.4 + 13.5 = 84.8 MPa

[p525] σ_total / fy = 84.8 / 265.0 = 0.320 (32.0%)

[p526] σ_total ≤ fy → Cross-section OK ✓

[p527] 7d. Shear Check at Support

[p528] τ_V = VEd/Av = 27467/3214 = 8.5 MPa

[p529] τ_torsion (web) = 12.5 MPa

[p530] τ_total = 21.0 MPa vs τ_Rd = fy/√3 = 153.0 MPa

[p531] τ_total / τ_Rd = 0.137 (13.7%)

[p532] 8. Member Stability — Lateral-Torsional Buckling

[p533] Elastic critical moment (SCI P360 / NCCI SN003):

[p534] C1 = 1.132 (UDL on SS beam)

[p535] C2 = 0.459 (UDL on SS beam)

[p536] zg = h/2 = 300.0/2 = 150 mm (load at top flange, above shear centre)

[p537] Mcr = C1 × (π²EIz/L²) × [√(Iw/Iz + L²GIT/(π²EIz) + (C2zg)²) - C2zg]

[p538] Term: π²EIz/L² = 484163 N

[p539] Iw/Iz = 1650.7 mm²

[p540] L²GIT/(π²EIz) = 42661.2 mm²

[p541] (C2×zg)² = (0.459×150)² = 4740 mm²

[p542] √inner = √49052 = 221.5 mm

[p543] [√inner - C2zg] = 221.5 - 68.9 = 152.6 mm

[p544] Mcr = 1.132 × 484163 × 152.6 / 10⁶

[p545] = 83.7 kNm

[p546] λ̄_LT = √(Wpl,y × fy / Mcr) = √(150520000 / 83650929) = 1.341

[p547] h/b = 300.0/100.0 = 3.0

[p548] Channel section → Buckling curve d: α_LT = 0.76

[p549] Φ_LT = 0.5[1 + 0.76(1.341 - 0.2) + 1.341²]

[p550] = 0.5[1 + 0.8675 + 1.7994]

[p551] = 1.8334

[p552] χ_LT = 1/[1.8334 + √(3.3615 - 1.7994)]

[p553] = 1/[1.8334 + 1.2498]

[p554] = 0.3243

[p555] Mb,Rd = χ_LT × Wpl,y × fy / γM1

[p556] = 0.3243 × 568×10³ × 265.0 / 1.0

[p557] = 48.8 kNm

[p558] My,Ed / Mb,Rd = 34.33 / 48.8 = 0.703 (70.3%)

[p559] 8b. Interaction with Warping Torsion

[p560] My,Ed / Mb,Rd + σ_w / fy

[p561] = 34.33/48.8 + 13.5/265.0

[p562] = 0.703 + 0.051

[p563] = 0.754 (75.4%) ✓

[p564] 9. Serviceability

[p565] Vertical deflection at midspan (SLS, characteristic loads):

[p566] w_SLS = 8.138 kN/m = 8.138 N/mm

[p567] δ = 5wL⁴/(384EI) = 5×8.138×5000⁴ / (384×210000×72200000)

[p568] = 4.37 mm

[p569] L/360 = 13.9 mm

[p570] δ/(L/360) = 0.315 (31.5%)

[p571] Rotation at midspan (SLS):

[p572] φ_SLS ≈ φ_ULS / γG = 0.023651 / 1.35 = 0.017519 rad

[p573] = 1.0038°

[p574] 10. Conclusion

[p575] 300 × 100 × 46 UKPFC lintel in S275 steel, 5.0 m span:

[p576] Cross-section: Class 1

[p577] Major-axis bending:

[p578] My,Ed = 34.33 kNm, Mc,y,Rd = 150.5 kNm → 22.8%

[p579] Shear:

[p580] VEd = 27.5 kN, Vpl,Rd = 491.7 kN → 5.6%

[p581] Combined bending + warping (midspan):

[p582] σ_total = 84.8 MPa vs fy = 265.0 MPa → 32.0%

[p583] LTB (destabilizing load, curve d):

[p584] Mcr = 83.7 kNm, λ̄_LT = 1.341, χ_LT = 0.3243

[p585] Mb,Rd = 48.8 kNm → 70.3%

[p586] Interaction (LTB + warping torsion):

[p587] 0.703 + 0.051 = 0.754 → 75.4% ✓

[p588] SLS deflection: δ = 4.4 mm (L/360 = 13.9 mm) → 31.5%

[p589] SLS rotation: φ = 0.017519 rad = 1.0038°

[p590] The channel section is ADEQUATE.

[p591] References

[p592] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Cross-section classification

[p593] BS EN 1993-1-1:2005+A1:2014, §6.2.5 — Bending resistance

[p594] BS EN 1993-1-1:2005+A1:2014, §6.2.6 — Shear resistance

[p595] BS EN 1993-1-1:2005+A1:2014, §6.2.7 — Bending and torsion

[p596] BS EN 1993-1-1:2005+A1:2014, §6.3.2.2 — LTB resistance (general method)

[p597] UK NA to BS EN 1993-1-1, Table NA.1 — Buckling curves

[p598] SCI P360 / NCCI SN003 — Elastic critical moment Mcr

[p599] BS EN 10025-2:2019, Table 7 — Yield strength

[p600] SCI P363 — Section properties (300×100×46 UKPFC)

[p601] Vlasov thin-wall torsion theory — Warping analysis

[p602] 