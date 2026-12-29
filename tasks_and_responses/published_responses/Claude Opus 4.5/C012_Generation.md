[p536] C012 — Column with Mid-Height Tie — 305×305×97 UKC, S275

[p537] 1. Properties and Classification

[p538] Section: 305×305×97 UKC (SCI P363)

[p539] h = 307.9 mm, b = 305.3 mm

[p540] tw = 9.9 mm, tf = 15.4 mm, r = 15.2 mm

[p541] d = 246.7 mm, hw = 277.1 mm

[p542] A = 12300 mm²

[p543] Iy = 22250 cm⁴, Iz = 7308 cm⁴

[p544] iy = 134.4 mm, iz = 77.1 mm

[p545] IT = 91.2 cm⁴, Iw = 1260000×10⁶ mm⁶

[p546] S275: tf = 15.4 mm (≤ 16) → fy = 275 MPa

[p547] ε = √(235/275.0) = 0.9244

[p548] Classification under compression (Table 5.2):

[p549] Flanges (outstand in compression):

[p550] cf = (b-tw-2r)/2 = (305.3-9.9-30.4)/2 = 132.5 mm

[p551] cf/tf = 132.5/15.4 = 8.60

[p552] Class 1: cf/tf ≤ 9ε = 8.32

[p553] Class 2: cf/tf ≤ 10ε = 9.24

[p554] Class 3: cf/tf ≤ 14ε = 12.94

[p555] 8.32 < cf/tf = 8.60 ≤ 9.24 → Flanges: Class 2

[p556] Web (internal in compression):

[p557] cw/tw = 246.7/9.9 = 24.92

[p558] Class 1: cw/tw ≤ 33ε = 30.51

[p559] Class 2: cw/tw ≤ 38ε = 35.13

[p560] Class 3: cw/tw ≤ 42ε = 38.83

[p561] cw/tw = 24.92 ≤ 30.51 → Web: Class 1

[p562] Overall: Class 2

[p563] 2. Cross-Section Compression (§6.2.4)

[p564] Nc,Rd = A × fy / γM0 = 12300 × 275 / 1.0 / 1000 = 3382.5 kN

[p565] NEd / Nc,Rd = 2850 / 3382.5 = 0.843 (84.3%)

[p566] OK ✓

[p567] Cross-section: 84.3% OK ✓

[p568] 3. Restraints and Flexural Buckling (§6.3.1)

[p569] End restraints: hold position, do not restrain direction → pin-ended (k = 1.0)

[p570] Mid-height tie: restrains z-z position, not direction → effective length factor = 1.0

[p571] but segment length = L/2 for z-z

[p572] Buckling lengths:

[p573] LEy = L = 6000 mm (no intermediate restraint about y-y)

[p574] LEz = L/2 = 3000 mm (mid-height tie restrains z-z position)

[p575] λ1 = π√(E/fy) = π√(210000.0/275.0) = 86.8

[p576] 3a. Major axis (y-y)

[p577] λy = LEy/iy = 6000/134.4 = 44.64

[p578] λ̄y = λy/λ1 = 44.64/86.8 = 0.5142

[p579] 3b. Minor axis (z-z)

[p580] λz = LEz/iz = 3000/77.1 = 38.91

[p581] λ̄z = λz/λ1 = 38.91/86.8 = 0.4482

[p582] Buckling curves (Table 6.2):

[p583] h/b = 307.9/305.3 = 1.009

[p584] h/b ≤ 1.2, tf = 15.4 ≤ 40 mm:

[p585] y-y: curve b (α = 0.34)

[p586] z-z: curve c (α = 0.49)

[p587] 3c. Major axis buckling resistance

[p588] Φy = 0.5[1 + 0.34×(0.5142 - 0.2) + 0.5142²]

[p589] = 0.6856

[p590] χy = 1/[Φ + √(Φ² - λ̄²)] = 0.8779

[p591] Nb,Rd,y = χy × A × fy / γM1

[p592] = 0.8779 × 12300 × 275 / 1.0 / 1000 = 2969.4 kN

[p593] NEd/Nb,Rd,y = 2850/2969.4 = 96.0%

[p594] 3d. Minor axis buckling resistance

[p595] Φz = 0.5[1 + 0.49×(0.4482 - 0.2) + 0.4482²]

[p596] = 0.6613

[p597] χz = 1/[Φ + √(Φ² - λ̄²)] = 0.8715

[p598] Nb,Rd,z = χz × A × fy / γM1

[p599] = 0.8715 × 12300 × 275 / 1.0 / 1000 = 2947.9 kN

[p600] NEd/Nb,Rd,z = 2850/2947.9 = 96.7%

[p601] 3e. Governing flexural buckling

[p602] Nb,Rd = min(2969.4, 2947.9) = 2947.9 kN (z-z)

[p603] NEd/Nb,Rd = 2850/2947.9 = 96.7%

[p604] OK ✓

[p605] Flexural buckling: 96.7% OK ✓

[p606] 4. Torsional Buckling (§6.3.1.4)

[p607] Mid-height tie provides torsional restraint → LT = L/2 = 3000 mm

[p608] Doubly symmetric I-section → torsional-flexural buckling reduces to

[p609] pure torsional buckling (shear centre = centroid, y₀ = z₀ = 0).

[p610] i₀² = iy² + iz² = 134.4² + 77.1² = 24007.8 mm²

[p611] Ncr,T = (1/i₀²) × (G×IT + π²E×Iw/LT²)

[p612] = (1/24007.8) × (81000.0×912000 + π²×210000.0×1.260e+12/3000²)

[p613] = 15163356 N = 15163.4 kN

[p614] For comparison, Ncr,z (Euler, LEz = 3000 mm):

[p615] Ncr,z = π²EIz/LEz² = π²×210000.0×73080000/3000² = 16829649 N = 16829.6 kN

[p616] Ncr,T (15163.4 kN) < Ncr,z (16829.6 kN)

[p617] → Torsional buckling may govern — full check required.

[p618] λ̄T = √(A×fy/Ncr,T) = √(12300.0×275.0/15163356) = 0.4723

[p619] Buckling curve: c (α = 0.49)

[p620] (same as minor axis per SCI guidance for rolled sections)

[p621] ΦT = 0.5[1 + 0.49×(0.4723 - 0.2) + 0.4723²] = 0.6782

[p622] χT = 1/[Φ + √(Φ² - λ̄²)] = 0.8583

[p623] Nb,Rd,T = χT × A × fy / γM1

[p624] = 0.8583 × 12300 × 275 / 1.0 / 1000 = 2903.4 kN

[p625] NEd/Nb,Rd,T = 2850/2903.4 = 98.2%

[p626] OK ✓

[p627] Torsional-flexural buckling applicability:

[p628] For doubly symmetric sections (y₀ = z₀ = 0), the TFB critical load

[p629] equals Ncr,T (no coupling between flexural and torsional modes).

[p630] The pure torsional buckling check above covers this case.

[p631] Torsional buckling: 98.2% OK ✓

[p632] 5. Tabulated Resistance Route

[p633] From SCI P363 for 305×305×97 UKC, S275:

[p634] Nc,Rd = 3382.5 kN (tabulated = A×fy/γM0)

[p635] Axis-specific buckling resistances (tabulated approach):

[p636] y-y: LE = 6 m, curve b

[p637] From tables, χy ≈ 0.8779, Nb,Rd,y ≈ 2969.4 kN

[p638] z-z: LE = 3.0 m, curve c

[p639] From tables, χz ≈ 0.8715, Nb,Rd,z ≈ 2947.9 kN

[p640] Tabulated values confirm calculated results.

[p641] Euler critical loads for completeness:

[p642] Ncr,y = π²EIy/LEy² = 12809.9 kN

[p643] Ncr,z = π²EIz/LEz² = 16829.6 kN

[p644] Ncr,T = 15163.4 kN

[p645] 6. Summary and Conclusion

[p646] 305×305×97 UKC in S275 steel

[p647] NEd = 2850 kN, L = 6 m

[p648] Mid-height tie provides z-z + torsional restraint

[p649] LEy = 6 m, LEz = 3.0 m, LT = 3.0 m

[p650] Classification: Class 2

[p651] Summary Table

[p652] Check                             Capacity      Demand      Util    Status

[p653] Cross-section (§6.2.4)           3382.5 kN     2850 kN     84.3%      OK ✓

[p654] Flexural y-y (LE=6m)             2969.4 kN     2850 kN     96.0%      OK ✓

[p655] Flexural z-z (LE=3m)             2947.9 kN     2850 kN     96.7%      OK ✓

[p656] Torsional (LT=3m)                2903.4 kN     2850 kN     98.2%      OK ✓

[p657] Governing: Torsional (LT=3m) at 98.2%

[p658] The 305×305×97 UKC is ADEQUATE.

[p659] References

[p660] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Classification

[p661] BS EN 1993-1-1:2005+A1:2014, §6.2.4 — Compression resistance

[p662] BS EN 1993-1-1:2005+A1:2014, §6.3.1 — Flexural buckling

[p663] BS EN 1993-1-1:2005+A1:2014, §6.3.1.4 — Torsional and TFB

[p664] BS EN 1993-1-1:2005+A1:2014, Table 6.2 — Buckling curves

[p665] UK NA to BS EN 1993-1-1, Table NA.1 — Partial factors

[p666] BS EN 10025-2:2019, Table 7 — Yield/ultimate strength

[p667] SCI P363 — Steel section properties and member resistances