[p766] C063 — SHS Tension Member and Connection Verification

[p767] 120 × 120 × 6.3 SHS S460 | 160 × 545 × 40 Plate S355

[p768] NEd = 1220 kN

[p769] 1. Section and Material Properties

[p770] SHS: 120 × 120 × 6.3 (cold-formed, BS EN 10219)

[p771] h = b = 120.0 mm, t = 6.3 mm

[p772] r_o = 2t = 12.6 mm, r_i = t = 6.3 mm

[p773] A = 2t(h+b-2t) - (4-π)(ro²-ri²)

[p774] = 2865 - 102 = 2763 mm²

[p775] Adopt tabulated A = 2810 mm² (SCI P363)

[p776] SHS material: S460 (BS EN 10219)

[p777] t = 6.3 mm ≤ 16 mm → fy = 460.0 MPa, fu = 550.0 MPa

[p778] Plate: 160 × 545 × 40 mm

[p779] S355, t = 40.0 mm (16 < t ≤ 40) → fy = 345.0 MPa, fu = 470.0 MPa

[p780] (BS EN 10025-2:2019, Table 7)

[p781] Bolts: M30 Class 8.8

[p782] d = 30.0 mm, d0 = 33.0 mm (standard hole)

[p783] fub = 800.0 MPa

[p784] As = 561.0 mm² (tensile stress area)

[p785] A_shank = πd²/4 = 706.9 mm²

[p786] Design tension force: NEd = 1220.0 kN

[p787] Partial factors (UK NA to BS EN 1993-1-1 & 1-8):

[p788] γM0 = 1.0, γM1 = 1.0, γM2 = 1.25

[p789] 2. Connection Details

[p790] Bolt layout: 2 rows × 3 bolts = 6 bolts

[p791] Longitudinal: e1=60.0, p1=75.0, p1=75.0, e1=60.0 mm

[p792] Bolt group length = 2×60.0+2×75.0 = 270 mm

[p793] Transverse: e2=40.0, p2=80.0, e2=40.0 mm

[p794] Total = 160 mm = plate width 160 mm ✓

[p795] Welds: 4 longitudinal fillet welds

[p796] Leg length = 8.0 mm → throat a = 8.0/√2 = 5.66 mm

[p797] Weld length per line = 275.0 mm

[p798] --- Detailing checks (EC3-1-8 Table 3.3) ---

[p799] End distance e1 = 60.0 mm ≥ 1.2d0 = 39.6 mm → OK ✓

[p800] Edge distance e2 = 40.0 mm ≥ 1.2d0 = 39.6 mm → OK ✓

[p801] Pitch p1 = 75.0 mm ≥ 2.2d0 = 72.6 mm → OK ✓

[p802] Gauge p2 = 80.0 mm ≥ 2.4d0 = 79.2 mm → OK ✓

[p803] Maximum distances (not exposed, Table 3.3):

[p804] p1 = 75.0 mm ≤ 14t = 560 or 200 → 200 mm → OK ✓

[p805] p2 = 80.0 mm ≤ 14t = 560 or 200 → 200 mm → OK ✓

[p806] 3. SHS Resistance (§6.2.3)

[p807] 3a. Gross section tension (§6.2.3(2)(a))

[p808] Npl,Rd = A × fy / γM0 = 2810 × 460.0 / 1.0 / 1000

[p809] = 1292.6 kN

[p810] NEd / Npl,Rd = 1220 / 1292.6 = 0.944 (94.4%)

[p811] OK ✓

[p812] 3b. Net section tension

[p813] §6.2.3(2)(b) applies for sections with holes for fasteners.

[p814] The SHS is connected by welds only — no bolt holes in the SHS.

[p815] Therefore the net section check is NOT applicable to the SHS.

[p816] SHS tension resistance = Npl,Rd = 1292.6 kN (gross section governs)

[p817] 3c. Local shear resistance at welded connection

[p818] Four longitudinal welds transfer NEd from SHS walls to plate.

[p819] Shear planes: 4 planes through SHS wall thickness = 4 × Lw × t

[p820] Av = 4 × 275.0 × 6.3 = 6930 mm²

[p821] Local shear resistance = Av × fy/(√3 × γM0)

[p822] = 6930 × 460.0 / (√3 × 1.0) / 1000

[p823] = 1840.5 kN

[p824] NEd / Vw,Rd = 1220 / 1840.5 = 0.663 (66.3%)

[p825] OK ✓

[p826] 4. Steel Plate Resistance

[p827] 4a. Plate gross section tension (§6.2.3(2)(a))

[p828] A_gross = 160.0 × 40.0 = 6400 mm²

[p829] Npl,Rd = A × fy / γM0 = 6400 × 345.0 / 1.0 / 1000

[p830] = 2208.0 kN

[p831] NEd / Npl,Rd = 1220 / 2208.0 = 0.553 (55.3%)

[p832] 4b. Plate net section tension (§6.2.3(2)(b))

[p833] Two bolt holes per transverse cross-section

[p834] A_net = (160.0 - 2×33.0) × 40.0

[p835] = (160.0 - 66.0) × 40.0 = 3760 mm²

[p836] Nu,Rd = 0.9 × Anet × fu / γM2 = 0.9 × 3760 × 470.0 / 1.25

[p837] = 1272.4 kN

[p838] NEd / Nu,Rd = 1220 / 1272.4 = 0.959 (95.9%)

[p839] 4c. Block tearing (EC3-1-8 §3.10.2)

[p840] Symmetric centric loading → Veff,1,Rd (Eq. 3.9)

[p841] Block pattern: 2 longitudinal shear planes + 1 transverse tension plane

[p842] Shear path length (each): e1 + 2p1 = 60.0+2×75.0 = 210 mm

[p843] Agv = 2 × 210 × 40.0 = 16800 mm²

[p844] Anv = 2 × (210 - 2.5×33.0) × 40.0

[p845] = 2 × (127.5) × 40.0 = 10200 mm²

[p846] Tension path: p2 = 80.0 mm (between bolt rows, no holes)

[p847] Ant = 80 × 40.0 = 3200 mm²

[p848] Veff,1,Rd = fu×Ant/γM2 + fy×Anv/(√3×γM0)

[p849] = 470.0×3200/1.25 + 345.0×10200/(√3×1.0)

[p850] = 1203200 + 2031696 = 3234896 N = 3234.9 kN

[p851] NEd / Veff,1,Rd = 1220 / 3234.9 = 0.377 (37.7%)

[p852] OK ✓

[p853] 5. Bolt Group Resistance (EC3-1-8)

[p854] 5a. Bolt shear (Table 3.4)

[p855] Class 8.8: αv = 0.6 (shear through threaded portion)

[p856] Fv,Rd = αv × fub × As / γM2 = 0.6 × 800.0 × 561.0 / 1.25

[p857] = 215.4 kN per bolt (single shear)

[p858] Total: 6 × 215.4 = 1292.5 kN

[p859] NEd / Fv,total = 1220 / 1292.5 = 0.944 (94.4%)

[p860] OK ✓

[p861] 5b. Bearing resistance (Table 3.4)

[p862] Bearing on plate: t = 40.0 mm, fu = 470.0 MPa

[p863] End bolts (e1 = 60.0 mm):

[p864] αb = min(e1/(3d0), fub/fu, 1.0)

[p865] = min(60.0/(3×33.0), 800.0/470.0, 1.0)

[p866] = min(0.606, 1.702, 1.0) = 0.606

[p867] Inner bolts (p1 = 75.0 mm):

[p868] αb = min(p1/(3d0) - 1/4, fub/fu, 1.0)

[p869] = min(75.0/(3×33.0) - 0.25, 800.0/470.0, 1.0)

[p870] = min(0.508, 1.702, 1.0) = 0.508

[p871] k1 (perpendicular to load):

[p872] Edge: min(2.8×e2/d0 - 1.7, 2.5) = min(2.8×40.0/33.0 - 1.7, 2.5)

[p873] = min(1.694, 2.5) = 1.694

[p874] Inner: min(1.4×p2/d0 - 1.7, 2.5) = min(1.4×80.0/33.0 - 1.7, 2.5)

[p875] = min(1.694, 2.5) = 1.694

[p876] Adopt k1 = 1.694

[p877] Fb,Rd = k1 × αb × fu × d × t / γM2

[p878] End bolts:   Fb,Rd = 1.694 × 0.606 × 470.0 × 30.0 × 40.0 / 1.25

[p879] = 463.2 kN

[p880] Inner bolts: Fb,Rd = 1.694 × 0.508 × 470.0 × 30.0 × 40.0 / 1.25

[p881] = 387.9 kN

[p882] Total bearing: 4 end bolts × 463.2 + 2 inner × 387.9

[p883] = 1852.9 + 775.9 = 2628.7 kN

[p884] NEd / Fb,total = 1220 / 2628.7 = 0.464 (46.4%)

[p885] OK ✓

[p886] 5c. Combined bolt group resistance

[p887] Per-bolt: min(Fv,Rd, Fb,Rd)

[p888] End bolts: min(215.4, 463.2) = 215.4 kN

[p889] Inner bolts: min(215.4, 387.9) = 215.4 kN

[p890] Total = 4×215.4 + 2×215.4

[p891] = 1292.5 kN

[p892] NEd / Bolt group = 1220 / 1292.5 = 0.944 (94.4%)

[p893] OK ✓

[p894] 6. Fillet Weld Resistance (EC3-1-8 §4.5)

[p895] Simplified method (§4.5.3.3)

[p896] Connected parts: S460 SHS (fu=550.0) to S355 plate (fu=470.0)

[p897] Weld strength based on weaker part: fu = 470.0 MPa

[p898] βw = 0.9 (Table 4.1, for S355)

[p899] fvw,d = fu / (√3 × βw × γM2)

[p900] = 470.0 / (√3 × 0.9 × 1.25)

[p901] = 241.2 MPa

[p902] Effective weld length per line:

[p903] Leff = L - 2a = 275.0 - 2×5.66 = 263.69 mm

[p904] Check: Leff = 263.7 ≥ max(6a=33.9, 30) → OK

[p905] Lj = 263.7 ≤ 150a = 848.5 → no long joint reduction

[p906] Resistance per weld line:

[p907] Fw,Rd = fvw,d × a × Leff × βLw

[p908] = 241.2 × 5.66 × 263.69 × 1.000

[p909] = 359.8 kN

[p910] Total weld resistance (4 lines):

[p911] Fw,total = 4 × 359.8 = 1439.2 kN

[p912] NEd / Fw,total = 1220 / 1439.2 = 0.848 (84.8%)

[p913] OK ✓

[p914] 7. Summary and Conclusion

[p915] Check                              Demand   Capacity    Util.   Status

[p916] SHS gross tension (Npl,Rd)         1220.0     1292.6    94.4%       OK

[p917] SHS net tension (Nu,Rd)            1220.0     1292.6    94.4%       OK

[p918] SHS local shear                    1220.0     1840.5    66.3%       OK

[p919] Plate gross tension                1220.0     2208.0    55.3%       OK

[p920] Plate net tension                  1220.0     1272.4    95.9%       OK

[p921] Block tearing                      1220.0     3234.9    37.7%       OK

[p922] Bolt shear (group)                 1220.0     1292.5    94.4%       OK

[p923] Bolt bearing (group)               1220.0     2628.7    46.4%       OK

[p924] Bolt group combined                1220.0     1292.5    94.4%       OK

[p925] Fillet welds                       1220.0     1439.2    84.8%       OK

[p926] ALL CHECKS PASS — Member and connection are ADEQUATE.

[p927] Governing check: Plate net tension (95.9%)

[p928] References

[p929] BS EN 1993-1-1:2005+A1:2014, §6.2.3 — Tension resistance

[p930] BS EN 1993-1-8:2005, Table 3.3 — Spacing and end/edge distances

[p931] BS EN 1993-1-8:2005, Table 3.4 — Bearing and shear resistance of bolts

[p932] BS EN 1993-1-8:2005, §3.10.2 — Block tearing

[p933] BS EN 1993-1-8:2005, §4.5.3.3 — Simplified weld resistance

[p934] BS EN 1993-1-8:2005, Table 4.1 — Correlation factor βw

[p935] BS EN 1993-1-8:2005, §4.11 — Long joints

[p936] UK NA to BS EN 1993-1-1, Table NA.1 — Partial factors

[p937] BS EN 10025-2:2019, Table 7 — Yield & ultimate strength

[p938] BS EN 10219-1:2006 — Cold-formed SHS properties

[p939] SCI P363 — Steel section properties