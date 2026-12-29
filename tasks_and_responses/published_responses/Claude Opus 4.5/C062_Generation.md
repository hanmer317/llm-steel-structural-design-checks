[p603] C062 — RHS Lintel with Torsion — 300×100×8 RHS, S355

[p604] 300 × 100 × 8 RHS, S355 Steel, L = 5.0 m

[p605] 1. Section Properties

[p606] Section: 300 × 100 × 8 RHS (hot-finished, BS EN 10210)

[p607] h = 300.0 mm, b = 100.0 mm, t = 8.0 mm

[p608] r_o = 2t = 16.0 mm, r_i = t = 8.0 mm

[p609] A = 2t(h+b-2t) - (4-π)(ro²-ri²)

[p610] = 6144 - 165 = 5979 mm²

[p611] (SCI P363 tabulated: A = 5890 mm² — adopt tabulated value)

[p612] Iy = (bh³ - bi·hi³)/12 = (100.0×300.0³ - 84.0×284.0³)/12

[p613] = 64655872 mm⁴ = 6466 cm⁴

[p614] Iz = (hb³ - hi·bi³)/12 = (300.0×100.0³ - 284.0×84.0³)/12

[p615] = 10972672 mm⁴ = 1097 cm⁴

[p616] Wel,y = 2Iy/h = 431039 mm³ = 431 cm³

[p617] Wpl,y = bh²/4 - bi·hi²/4 = 556224 mm³ = 556 cm³

[p618] Wel,z = 2Iz/b = 219453 mm³ = 219 cm³

[p619] Wpl,z = hb²/4 - hi·bi²/4 = 249024 mm³ = 249 cm³

[p620] Torsion constant (Bredt formula, §6.2.7):

[p621] Am = (h-t)(b-t) = 292.0×92.0 = 26864 mm²

[p622] s = 2(h-t)+2(b-t) = 768 mm

[p623] IT = 4Am²t/s = 4×26864²×8.0/768 = 30069771 mm⁴ = 3007 cm⁴

[p624] Iw ≈ 0 (closed section — warping torsion negligible)

[p625] iy = √(Iy/A) = 104.8 mm = 10.48 cm

[p626] iz = √(Iz/A) = 43.2 mm = 4.32 cm

[p627] Plate: 240 × 10 mm (non-composite)

[p628] Plate self-weight = 0.188 kN/m

[p629] Material: S355 steel

[p630] t = 8.0 mm ≤ 16 mm → fy = 355.0 MPa, fu = 510.0 MPa

[p631] E = 210000 MPa, G = 81000 MPa

[p632] ε = √(235/355.0) = 0.8136

[p633] 2. Actions and Load Eccentricities

[p634] Characteristic loads (all permanent actions, from C062 figure):

[p635] Outer leaf: 5.18 kN/m

[p636] Inner leaf: 3.0 kN/m

[p637] RHS self-weight: 0.47 kN/m

[p638] Plate self-weight: 0.188 kN/m

[p639] Transverse positions (from outer face of RHS, +ve = outer leaf side):

[p640] Outer leaf centroid: +131 mm

[p641] Inner leaf centroid: -65 mm

[p642] RHS centroid/shear centre: -50 mm

[p643] Plate centroid: +40 mm

[p644] Eccentricities from shear centre (= centroid):

[p645] Outer leaf: 131 - (-50) = +181 mm

[p646] Inner leaf: -65 - (-50) = -15 mm

[p647] RHS CG: 0 mm (at centroid, no torsion from self-weight)

[p648] Plate CG: 40 - (-50) = +90 mm

[p649] Characteristic torque per unit length about shear centre:

[p650] Outer leaf: 5.18 × 181 = 937.6 Nmm/mm

[p651] Inner leaf: 3.0 × -15 = -45.0 Nmm/mm

[p652] RHS SW: 0.47 × 0 = 0.0 Nmm/mm

[p653] Plate: 0.188 × 90 = 17.0 Nmm/mm

[p654] Total: 909.5 Nmm/mm = 0.9095 kNm/m

[p655] 3. ULS Load Combination

[p656] All permanent loads: γG = 1.35

[p657] Total characteristic UDL: 8.838 kN/m

[p658] Design UDL: wEd = 1.35 × 8.838 = 11.93 kN/m

[p659] Design torque: tEd = 1.35 × 0.9095 = 1.2279 kNm/m

[p660] 4. Bending Moment and Shear

[p661] SS beam, L = 5.0 m, w = 11.93 kN/m

[p662] My,Ed = wL²/8 = 11.93 × 5.0² / 8 = 37.29 kNm

[p663] VEd = wL/2 = 11.93 × 5.0 / 2 = 29.83 kN

[p664] 5. Torsional Effects

[p665] Closed section (RHS) → pure St Venant torsion (warping negligible)

[p666] Design torque per unit length: 1.2279 kNm/m

[p667] St Venant torque at support:

[p668] T_sv = t_Ed × L/2 = 1.2279 × 5.0/2 = 3.070 kNm

[p669] Torsional shear stress at support (Bredt formula):

[p670] τ_t = T/(2Am t) = 3069684 / (2 × 26864 × 8.0)

[p671] = 7.1 MPa

[p672] Rotation at midspan:

[p673] φ(L/2) = tEd × L² / (8GIT)

[p674] = 1227.8736 × 5000.0² / (8 × 81000.0 × 30069771)

[p675] = 0.001575 rad = 0.0903°

[p676] 6. Cross-Section Classification (Table 5.2)

[p677] Flanges (short sides, internal elements):

[p678] c = b - 3t = 100.0 - 3×8.0 = 76 mm

[p679] c/t = 76/8.0 = 9.5

[p680] 33ε = 26.8 → c/t = 9.5 ≤ 26.8 → Class 1 ✓

[p681] Webs (long sides, internal elements in bending):

[p682] c = h - 3t = 300.0 - 3×8.0 = 276 mm

[p683] c/t = 276/8.0 = 34.5

[p684] 72ε = 58.6 → c/t = 34.5 ≤ 58.6 → Class 1 ✓

[p685] Overall: Class 1

[p686] 7. Cross-Section Resistance

[p687] 7a. Bending Resistance (Major Axis)

[p688] Mc,y,Rd = Wpl,y × fy / γM0 = 556224 × 355.0 / 1.0 / 10⁶

[p689] = 197.5 kNm

[p690] My,Ed / Mc,y,Rd = 37.29 / 197.5 = 0.189 (18.9%)

[p691] 7b. Shear Resistance

[p692] Av = A×h/(b+h) = 5890×300.0/(100.0+300.0) = 4418 mm²

[p693] Vpl,Rd = Av×fy/(√3×γM0) = 4418×355.0/(√3×1.0)/1000 = 905.4 kN

[p694] VEd / Vpl,Rd = 29.8 / 905.4 = 0.033 (3.3%)

[p695] VEd < 0.5 Vpl,Rd → Low shear ✓

[p696] 7c. Combined Bending, Shear and Torsion

[p697] τ_t,Ed = 7.1 MPa at support

[p698] τ_Rd = fy/√3 = 355.0/√3 = 205.0 MPa

[p699] τ_t / τ_Rd = 0.035 (3.5%)

[p700] At support:

[p701] τ_V = VEd/Av = 29830/4418 = 6.8 MPa

[p702] τ_total = τ_V + τ_t = 6.8 + 7.1 = 13.9 MPa

[p703] τ_total / τ_Rd = 0.068 (6.8%)

[p704] At midspan (max bending, no torsion, no shear):

[p705] σ_My = My,Ed / Wel,y = 37287000 / 431039 = 86.5 MPa

[p706] σ_My / fy = 0.244 (24.4%)

[p707] 8. Member Stability — Lateral-Torsional Buckling

[p708] Mcr = C1 × (π²EIz/L²) × [√(L²GIT/(π²EIz) + (C2zg)²) - C2zg]

[p709] C1 = 1.132, C2 = 0.459, zg = 150 mm (destabilizing)

[p710] π²EIz/L² = 909686 N

[p711] L²GIT/(π²EIz) = 2677464 mm²

[p712] (C2×zg)² = 4740 mm²

[p713] Non-destabilizing Mcr (Iw=0):

[p714] Mcr = C1(π/L)√(EIz·GIT) = 1.132×(π/5000.0)×√(210000.0×10972672×81000.0×30069771)

[p715] = 1685.0 kNm

[p716] With destabilizing load (C2 method):

[p717] Mcr = 1615.6 kNm

[p718] λ̄_LT = √(Wpl,y × fy / Mcr) = √(197459520 / 1615590907) = 0.350

[p719] Hot-finished hollow section → Buckling curve a: α_LT = 0.21

[p720] Φ_LT = 0.5[1 + 0.21(0.350-0.2) + 0.350²] = 0.5768

[p721] χ_LT = 1/[Φ + √(Φ²-λ̄²)] = 0.9656

[p722] Mb,Rd = χ_LT × Wpl,y × fy / γM1 = 0.9656 × 556224 × 355.0 / 1.0

[p723] = 190.7 kNm

[p724] My,Ed / Mb,Rd = 37.29 / 190.7 = 0.196 (19.6%)

[p725] LTB check OK ✓

[p726] 9. Serviceability

[p727] Vertical deflection at midspan (SLS):

[p728] w_SLS = 8.838 kN/m = 8.838 N/mm

[p729] δ = 5wL⁴/(384EI) = 5×8.838×5000.0⁴ / (384×210000.0×64655872)

[p730] = 5.30 mm

[p731] L/360 = 13.9 mm

[p732] δ/(L/360) = 0.381 (38.1%)

[p733] Rotation at midspan (SLS, characteristic torque):

[p734] t_SLS = 0.9095 kNm/m = 909.5360 Nmm/mm

[p735] φ_SLS = tSLS × L² / (8GIT)

[p736] = 0.001167 rad = 0.0669°

[p737] 10. Conclusion

[p738] 300 × 100 × 8 RHS lintel in S355 steel, 5.0 m span:

[p739] Cross-section: Class 1

[p740] Major-axis bending:

[p741] My,Ed = 37.29 kNm, Mc,y,Rd = 197.5 kNm → 18.9%

[p742] Shear:

[p743] VEd = 29.8 kN, Vpl,Rd = 905.4 kN → 3.3%

[p744] Torsional shear (support):

[p745] τ_t = 7.1 MPa, τ_Rd = 205.0 MPa → 3.5%

[p746] Combined shear + torsion (support):

[p747] τ_total = 13.9 MPa → 6.8%

[p748] LTB:

[p749] Mcr = 1615.6 kNm, λ̄_LT = 0.350, χ_LT = 0.9656

[p750] Mb,Rd = 190.7 kNm → 19.6%

[p751] SLS deflection: δ = 5.3 mm (L/360 = 13.9 mm) → 38.1%

[p752] SLS rotation: φ = 0.001167 rad = 0.0669°

[p753] The RHS section is ADEQUATE.

[p754] References

[p755] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Cross-section classification

[p756] BS EN 1993-1-1:2005+A1:2014, §6.2.5 — Bending resistance

[p757] BS EN 1993-1-1:2005+A1:2014, §6.2.6 — Shear resistance

[p758] BS EN 1993-1-1:2005+A1:2014, §6.2.7 — Torsion resistance (Bredt formula)

[p759] BS EN 1993-1-1:2005+A1:2014, §6.3.2.2 — LTB resistance

[p760] UK NA to BS EN 1993-1-1, Table NA.1 — Buckling curves

[p761] SCI P360 / NCCI SN003 — Elastic critical moment Mcr

[p762] BS EN 10025-2:2019, Table 7 — Yield strength

[p763] BS EN 10210-2:2006 — Hot-finished RHS dimensions and properties

[p764] SCI P363 — Section properties

[p765] 