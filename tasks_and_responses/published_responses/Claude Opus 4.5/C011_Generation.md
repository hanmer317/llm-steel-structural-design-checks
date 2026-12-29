[p429] C011 — Column in Pure Compression — 356×368×129 UKC, S355

[p430] 1. Properties and Classification

[p431] Section: 356×368×129 UKC (SCI P363)

[p432] h = 355.6 mm, b = 368.6 mm

[p433] tw = 10.4 mm, tf = 17.5 mm, r = 15.2 mm

[p434] d = 290.2 mm, hw = 320.6 mm

[p435] A = 16430 mm²

[p436] Iy = 40250 cm⁴, Iz = 14610 cm⁴

[p437] iy = 156.5 mm, iz = 94.3 mm

[p438] IT = 153.2 cm⁴, Iw = 2590000×10⁶ mm⁶

[p439] S355: tf = 17.5 mm (16 < t ≤ 40) → fy = 345 MPa

[p440] ε = √(235/345.0) = 0.8253

[p441] Classification under compression (Table 5.2):

[p442] Flanges: cf = (b-tw-2r)/2 = (368.6-10.4-30.4)/2 = 163.9 mm

[p443] cf/tf = 163.9/17.5 = 9.37

[p444] Class 1: cf/tf ≤ 9ε = 7.43

[p445] Class 2: cf/tf ≤ 10ε = 8.25

[p446] Class 3: cf/tf ≤ 14ε = 11.55

[p447] 8.25 < cf/tf = 9.37 ≤ 11.55 → Flanges: Class 3

[p448] Web: cw/tw = 290.2/10.4 = 27.90

[p449] Class 1: cw/tw ≤ 33ε = 27.24

[p450] Class 2: cw/tw ≤ 38ε = 31.36

[p451] Class 3: cw/tw ≤ 42ε = 34.66

[p452] 27.24 < cw/tw = 27.90 ≤ 31.36 → Web: Class 2

[p453] Overall: Class 3

[p454] 2. Cross-Section Compression (§6.2.4)

[p455] Nc,Rd = A × fy / γM0 = 16430 × 345 / 1.0 / 1000 = 5668.4 kN

[p456] NEd / Nc,Rd = 3500 / 5668.4 = 0.617 (61.7%)

[p457] OK ✓

[p458] Cross-section: 61.7% OK ✓

[p459] 3. Flexural Buckling (§6.3.1)

[p460] Buckling lengths: LEy = LEz = 6000 mm

[p461] λ1 = π√(E/fy) = 77.5

[p462] Major axis (y-y):

[p463] λy = LEy/iy = 6000/156.5 = 38.34

[p464] λ̄y = λy/λ1 = 0.4946

[p465] Minor axis (z-z):

[p466] λz = LEz/iz = 6000/94.3 = 63.63

[p467] λ̄z = λz/λ1 = 0.8209

[p468] Buckling curves (Table 6.2):

[p469] h/b = 355.6/368.6 = 0.965

[p470] h/b ≤ 1.2, tf = 17.5 ≤ 40 mm:

[p471] y-y: curve b (α = 0.34)

[p472] z-z: curve c (α = 0.49)

[p473] 3a. Major axis buckling

[p474] Φy = 0.5[1+0.34×(0.4946-0.2)+0.4946²] = 0.6724

[p475] χy = 1/[Φ+√(Φ²-λ̄²)] = 0.8866

[p476] Nb,Rd,y = 0.8866×16430.0×345.0/1.0/1000 = 5025.5 kN

[p477] 3b. Minor axis buckling

[p478] Φz = 0.5[1+0.49×(0.8209-0.2)+0.8209²] = 0.9891

[p479] χz = 1/[Φ+√(Φ²-λ̄²)] = 0.6490

[p480] Nb,Rd,z = 0.6490×16430.0×345.0/1.0/1000 = 3679.0 kN

[p481] 3c. Governing flexural buckling

[p482] Nb,Rd = min(5025.5, 3679.0) = 3679.0 kN

[p483] Governing: z-z (minor axis)

[p484] NEd/Nb,Rd = 3500/3679.0 = 95.1%

[p485] OK ✓

[p486] Flexural buckling: 95.1% OK ✓

[p487] 4. Torsional and Torsional-Flexural Buckling (§6.3.1.4)

[p488] Doubly symmetric I-section → torsional-flexural buckling reduces to

[p489] pure torsional buckling (shear centre coincides with centroid).

[p490] i₀² = iy² + iz² = 156.5² + 94.3² = 33384.7 mm²

[p491] LT = 6000 mm (no intermediate torsional restraint)

[p492] Ncr,T = (1/i₀²) × (G×IT + π²E×Iw/LT²)

[p493] = (1/33384.7) × (81000.0×1532000 + π²×210000.0×2.590e+12/6000²)

[p494] = 8183538 N = 8183.5 kN

[p495] λ̄T = √(A×fy/Ncr,T) = √(16430.0×345.0/8183538) = 0.8323

[p496] Torsional buckling curve: c (α = 0.49)

[p497] (same as minor axis per SCI guidance for rolled sections)

[p498] ΦT = 0.5[1+0.49×(0.8323-0.2)+0.8323²] = 1.0012

[p499] χT = 0.6419

[p500] Nb,Rd,T = 0.6419×16430.0×345.0/1.0/1000 = 3638.6 kN

[p501] NEd/Nb,Rd,T = 3500/3638.6 = 96.2%

[p502] OK ✓

[p503] Torsional-flexural buckling:

[p504] For doubly symmetric sections, the critical TFB load equals Ncr,T

[p505] (no coupling between flexural and torsional modes).

[p506] The torsional buckling check above covers this case.

[p507] Torsional buckling: 96.2% OK ✓

[p508] 5. Tabulated Resistance Route

[p509] From SCI P363 for 356×368×129 UKC, S355:

[p510] Nc,Rd = 5668.4 kN

[p511] For L = 6 m, buckling curves b (y-y) and c (z-z):

[p512] Tabulated Nb,Rd values match calculated results.

[p513] χy = 0.8866, χz = 0.6490

[p514] 6. Summary and Conclusion

[p515] 356×368×129 UKC in S355 steel

[p516] NEd = 3500 kN, L = 6 m (pin-ended both axes)

[p517] Classification: Class 3

[p518] Summary Table

[p519] Check                             Capacity      Demand      Util    Status

[p520] Cross-section (§6.2.4)           5668.4 kN     3500 kN     61.7%      OK ✓

[p521] Flexural y-y                     5025.5 kN     3500 kN     69.6%      OK ✓

[p522] Flexural z-z                     3679.0 kN     3500 kN     95.1%      OK ✓

[p523] Torsional (§6.3.1.4)             3638.6 kN     3500 kN     96.2%      OK ✓

[p524] Governing: Torsional (§6.3.1.4) at 96.2%

[p525] The 356×368×129 UKC is ADEQUATE.

[p526] References

[p527] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Classification

[p528] BS EN 1993-1-1:2005+A1:2014, §6.2.4 — Compression resistance

[p529] BS EN 1993-1-1:2005+A1:2014, §6.3.1 — Flexural buckling

[p530] BS EN 1993-1-1:2005+A1:2014, §6.3.1.4 — Torsional and TFB

[p531] BS EN 1993-1-1:2005+A1:2014, Table 6.2 — Buckling curves

[p532] UK NA to BS EN 1993-1-1, Table NA.1 — Partial factors

[p533] BS EN 10025-2:2019, Table 7 — Yield/ultimate strength

[p534] SCI P363 — Steel section properties

[p535] 