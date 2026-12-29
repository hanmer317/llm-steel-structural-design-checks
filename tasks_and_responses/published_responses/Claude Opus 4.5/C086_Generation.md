[p572] C086 — HEB 340 Column in Pure Compression — S355

[p573] NEd = 3326.0 kN, L = 4.335 m

[p574] 1. Section and Material Properties

[p575] Section: HEB 340 (BS EN 10034, SCI P363)

[p576] h = 340 mm, b = 300 mm

[p577] tw = 12 mm, tf = 21.5 mm

[p578] r = 27 mm

[p579] d = h - 2tf - 2r = 340.0 - 43.0 - 54.0 = 243 mm

[p580] hw = h - 2tf = 340.0 - 43.0 = 297 mm

[p581] A = 17090 mm² (171 cm²)

[p582] Iy = 366600 cm⁴, Iz = 96900 cm⁴

[p583] iy = 146.4 mm, iz = 75.3 mm

[p584] Wpl,y = 235200 mm³ (235 cm³)

[p585] Material: S355 steel (BS EN 10025-2)

[p586] tf = 21.5 mm (16 < t ≤ 40) → fy = 345 MPa, fu = 470 MPa

[p587] ε = √(235/345.0) = 0.8253

[p588] Partial factors (UK NA): γM0 = 1.0, γM1 = 1.0

[p589] Design compression: NEd = 3326.0 kN

[p590] Buckling lengths: LEy = LEz = 4335 mm (4.335 m)

[p591] 2. Cross-Section Classification (Table 5.2)

[p592] Flanges (outstand, Table 5.2 sheet 2):

[p593] cf = (b - tw - 2r) / 2 = (300.0 - 12.0 - 54.0) / 2 = 117.0 mm

[p594] cf/tf = 117.0 / 21.5 = 5.44

[p595] 9ε = 7.43, 10ε = 8.25, 14ε = 11.55

[p596] cf/tf = 5.44 ≤ 7.43 → Flanges: Class 1

[p597] Web (internal element, compression, Table 5.2 sheet 1):

[p598] cw = d = 243 mm

[p599] cw/tw = 243 / 12 = 20.25

[p600] 33ε = 27.24, 38ε = 31.36, 42ε = 34.66

[p601] cw/tw = 20.25 ≤ 27.24 → Web: Class 1

[p602] Overall: Class 1

[p603] 3. Cross-Section Compression Resistance (§6.2.4)

[p604] Class 1 → Nc,Rd = A × fy / γM0

[p605] = 17090 × 345 / 1.0 / 1000

[p606] = 5896.1 kN

[p607] NEd / Nc,Rd = 3326.0 / 5896.1 = 0.564 (56.4%)

[p608] OK ✓

[p609] Cross-section: 56.4% OK ✓

[p610] 4. Member Buckling Resistance (§6.3.1)

[p611] λ1 = π√(E/fy) = π×√(210000.0/345.0) = 77.5

[p612] Major axis (y-y):

[p613] λy = LEy / iy = 4335 / 146.4 = 29.61

[p614] λ̄y = λy / λ1 = 29.61 / 77.5 = 0.3820

[p615] Minor axis (z-z):

[p616] λz = LEz / iz = 4335 / 75.3 = 57.57

[p617] λ̄z = λz / λ1 = 57.57 / 77.5 = 0.7428

[p618] Buckling curves (Table 6.2):

[p619] h/b = 340.0/300.0 = 1.133

[p620] h/b ≤ 1.2, tf = 21.5 mm ≤ 40 mm:

[p621] y-y: curve b (α = 0.34)

[p622] z-z: curve c (α = 0.49)

[p623] 4a. Major axis (y-y) buckling

[p624] Φy = 0.5[1 + 0.34×(0.3820 - 0.2) + 0.3820²]

[p625] = 0.6039

[p626] χy = 1/[Φ + √(Φ²-λ̄²)] = 0.9331

[p627] Nb,Rd,y = χy × A × fy / γM1 = 0.9331 × 17090 × 345 / 1.0

[p628] = 5501.9 kN

[p629] 4b. Minor axis (z-z) buckling

[p630] Φz = 0.5[1 + 0.49×(0.7428 - 0.2) + 0.7428²]

[p631] = 0.9088

[p632] χz = 1/[Φ + √(Φ²-λ̄²)] = 0.6981

[p633] Nb,Rd,z = χz × A × fy / γM1 = 0.6981 × 17090 × 345 / 1.0

[p634] = 4115.9 kN

[p635] 4c. Governing buckling resistance

[p636] Nb,Rd = min(5501.9, 4115.9) = 4115.9 kN

[p637] Governing: z-z (minor axis)

[p638] NEd / Nb,Rd = 3326.0 / 4115.9 = 0.808 (80.8%)

[p639] OK ✓

[p640] Member buckling: 80.8% OK ✓

[p641] 5. Summary and Conclusion

[p642] HEB 340 column in S355 steel

[p643] Design compression: NEd = 3326.0 kN

[p644] Buckling lengths: LEy = LEz = 4335 mm (4.335 m)

[p645] Classification: Class 1

[p646] Cross-section resistance:

[p647] Nc,Rd = 5896.1 kN → 56.4%

[p648] Member buckling resistance:

[p649] y-y: χy = 0.9331, Nb,Rd,y = 5501.9 kN

[p650] z-z: χz = 0.6981, Nb,Rd,z = 4115.9 kN

[p651] Governing: z-z (minor axis)

[p652] Nb,Rd = 4115.9 kN → 80.8%

[p653] The HEB 340 column is ADEQUATE.

[p654] References

[p655] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Cross-section classification

[p656] BS EN 1993-1-1:2005+A1:2014, §6.2.4 — Compression resistance

[p657] BS EN 1993-1-1:2005+A1:2014, §6.3.1 — Flexural buckling

[p658] BS EN 1993-1-1:2005+A1:2014, Table 6.2 — Buckling curves

[p659] UK NA to BS EN 1993-1-1, Table NA.1 — Partial factors

[p660] BS EN 10025-2:2019, Table 7 — Yield and ultimate strength

[p661] SCI P363 — Steel section properties (HEB 340)