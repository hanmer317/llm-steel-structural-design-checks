[p763] C111 — Tension Rod/Turnbuckle: Plate, Bolt & Welds

[p764] C111 -- Tension Rod/Turnbuckle Assembly: Plate, Bolt & Weld Checks

[p765] Design tension: F_Ed = 80 kN

[p766] Material: S275, fy = 275.0 MPa, fu = 430.0 MPa

[p767] **Partial factors: γM0 = 1.0, γM2 = 1.25**

[p768] 

[p769] 

[p770] 1. Connecting Plate in Tension

[p771] 

[p772] Plate: 120 × 15 mm, S275

[p773]   Width = 120.0 mm, thickness = 15.0 mm

[p774]   One 26.0 mm bolt hole centred across width

[p775]   e1 = 60.0 mm (end distance), e2 = 60 mm (edge distance)

[p776] 

[p777] 1a. Gross Section

[p778]   A_gross = 120.0 × 15.0 = 1800 mm²

[p779]   Npl,Rd = A × fy / γM0 = 1800 × 275.0 / 1.0 / 1000 = 495.00 kN

[p780]   Utilisation = 80.0/495.00 = 16.2%

[p781]   Plate gross tension: ADEQUATE (16.2%)

[p782] 

[p783] 1b. Net Section

[p784]   A_net = (w - d0) × t = (120.0 - 26.0) × 15.0 = 1410 mm²

[p785]   Nu,Rd = 0.9 × Anet × fu / γM2 = 0.9 × 1410 × 430.0 / 1.25 / 1000 = 436.54 kN

[p786]   Utilisation = 80.0/436.54 = 18.3%

[p787]   Plate net tension: ADEQUATE (18.3%)

[p788] 

[p789] 1c. Block Tearing

[p790] (EN 1993-1-8, Cl 3.10.2, Eq 3.9)

[p791] 

[p792]   Single bolt block tearing (Eq 3.9a):

[p793]   Ant = (w - d0) × t = (120.0 - 26.0) × 15.0 = 1410 mm²

[p794]   Anv = (e1 - d0/2) × t = (60.0 - 13.0) × 15.0 = 705 mm²

[p795]   Veff,1,Rd = fu×Ant/γM2 + fy×Anv/(√3×γM0)

[p796]            = 430.0×1410/1.25 + 275.0×705/(√3×1.0)

[p797]            = 485040 + 111934

[p798]            = 596974 N = 596.97 kN

[p799]   Utilisation = 80.0/596.97 = 13.4%

[p800]   Block tearing: ADEQUATE (13.4%)

[p801] 

[p802] 

[p803] 2. Bolt Shear and Plate Bearing

[p804] 

[p805] M24 Class 8.8 bolt, one effective shear plane (threaded)

[p806]   d = 24.0 mm, d0 = 26.0 mm, fub = 800.0 MPa, As = 353.0 mm²

[p807] 

[p808] 2a. Bolt Shear (EN 1993-1-8, Table 3.4)

[p809]   Fv,Rd = αv × fub × As / γM2 = 0.6 × 800.0 × 353.0 / 1.25 / 1000

[p810]         = 135.55 kN

[p811]   Utilisation = 80.0/135.55 = 59.0%

[p812]   Bolt shear: ADEQUATE (59.0%)

[p813] 

[p814] 2b. Plate Bearing (EN 1993-1-8, Table 3.4)

[p815] 

[p816]   αd = e1/(3d0) = 60.0/(3×26.0) = 0.7692

[p817]   fub/fu = 800.0/430.0 = 1.8605

[p818]   αb = min(0.7692, 1.8605, 1.0) = 0.7692

[p819] 

[p820]   k1 = min(2.8e2/d0 - 1.7, 2.5) = min(2.8×60/26.0 - 1.7, 2.5)

[p821]      = min(4.762, 2.5) = 2.500

[p822] 

[p823]   Fb,Rd = k1 × αb × fu × d × t / γM2

[p824]         = 2.500 × 0.7692 × 430.0 × 24.0 × 15.0 / 1.25 / 1000

[p825]         = 238.15 kN

[p826]   Utilisation = 80.0/238.15 = 33.6%

[p827]   Plate bearing: ADEQUATE (33.6%)

[p828] 

[p829] 

[p830] 3. Support Attachment Welds

[p831] (EN 1993-1-8, Cl 4.5.3.2 — Directional Method)

[p832] 

[p833] **Weld specification:**

[p834]   Leg = 10.0 mm, throat a = 10.0/√2 = 7.07 mm

[p835]   Two segments, each 120.0 mm effective length

[p836]   βw = 0.85 (S275)

[p837] 

[p838]   Upper segment: fusion face 60°, force-to-throat angle = 30.0°

[p839]   Lower segment: fusion face 120°, force-to-throat angle = 60.0°

[p840] 

[p841] Transverse resistance enhancement factors:

[p842]   k(θ) = 1/√(1 + 2cos²θ)

[p843]   Upper (θ=30.0°): k = 1/√(1 + 2cos²30.0°) = 1/√(1 + 2×0.7500)

[p844]        = 1/√2.5000 = 0.6325

[p845]   Lower (θ=60.0°): k = 1/√(1 + 2cos²60.0°) = 1/√(1 + 2×0.2500)

[p846]        = 1/√1.5000 = 0.8165

[p847] 

[p848] Load distribution (proportional to transverse resistance):

[p849]   F_upper = F × k_u/(k_u + k_l) = 80.0 × 0.6325/(0.6325 + 0.8165)

[p850]          = 80.0 × 0.4365 = 34.92 kN

[p851]   F_lower = F × k_l/(k_u + k_l) = 80.0 × 0.8165/(0.6325 + 0.8165)

[p852]          = 80.0 × 0.5635 = 45.08 kN

[p853] 

[p854] 3a. Upper Segment Check

[p855] 

[p856]   Stress on throat = F/(a×L) = 34.919333848296674×10³/(7.07×120.0) = 41.2 N/mm²

[p857]   σ⊥ = f × sin(30.0°) = 41.2 × 0.5000 = 20.6 N/mm²

[p858]   τ⊥ = f × cos(30.0°) = 41.2 × 0.8660 = 35.6 N/mm²

[p859]   τ∥ = 0

[p860] 

[p861]   Eq 4.1: √(σ⊥² + 3(τ⊥² + τ∥²)) = √(20.6² + 3×35.6²)

[p862]         = 65.1 N/mm²

[p863]   Limit = fu/(βw×γM2) = 430.0/(0.85×1.25) = 404.7 N/mm²

[p864]   Utilisation (Eq 4.1) = 16.1%

[p865] 

[p866]   Eq 4.2: σ⊥ = 20.6 ≤ 0.9fu/γM2 = 309.6 N/mm²

[p867]   Utilisation (Eq 4.2) = 6.6%

[p868]   Upper weld segment: ADEQUATE (16.1%)

[p869] 

[p870] 3b. Lower Segment Check

[p871] 

[p872]   Stress on throat = F/(a×L) = 45.08066615170332×10³/(7.07×120.0) = 53.1 N/mm²

[p873]   σ⊥ = f × sin(60.0°) = 53.1 × 0.8660 = 46.0 N/mm²

[p874]   τ⊥ = f × cos(60.0°) = 53.1 × 0.5000 = 26.6 N/mm²

[p875]   τ∥ = 0

[p876] 

[p877]   Eq 4.1: √(σ⊥² + 3(τ⊥² + τ∥²)) = √(46.0² + 3×26.6²)

[p878]         = 65.1 N/mm²

[p879]   Limit = 404.7 N/mm²

[p880]   Utilisation (Eq 4.1) = 16.1%

[p881] 

[p882]   Eq 4.2: σ⊥ = 46.0 ≤ 0.9fu/γM2 = 309.6 N/mm²

[p883]   Utilisation (Eq 4.2) = 14.9%

[p884]   Lower weld segment: ADEQUATE (16.1%)

[p885] 

[p886] 

[p887] 4. Summary

[p888] 

[p889] SUMMARY TABLE

[p890] Check                                       Util.  Verdict

[p891] • ---------------------------------------  --------  ----------

[p892] Plate gross tension                         16.2%  ADEQUATE

[p893] Plate net tension                           18.3%  ADEQUATE

[p894] Block tearing                               13.4%  ADEQUATE

[p895] Bolt shear (single plane)                   59.0%  ADEQUATE

[p896] Plate bearing                               33.6%  ADEQUATE

[p897] Upper weld (Eq 4.1)                         16.1%  ADEQUATE

[p898] Upper weld (Eq 4.2)                          6.6%  ADEQUATE

[p899] Lower weld (Eq 4.1)                         16.1%  ADEQUATE

[p900] Lower weld (Eq 4.2)                         14.9%  ADEQUATE

[p901] 

[p902] Governing check: Bolt shear (single plane) at 59.0%

[p903] 

[p904]   OVERALL VERDICT: ALL CHECKS ADEQUATE

[p905] 

[p906] Scope: This task covers the connecting plate, single bolt and support welds.

[p907] The proprietary turnbuckle rating, threaded rod resistance and overall supporting

[p908] member resistance are outside this scope.

[p909] 

[p910] REFERENCES

[p911] • SS EN 1993-1-1:2005 + Singapore NA: General rules, tension resistance

[p912] • SS EN 1993-1-8:2005 + Singapore NA: Design of joints

[p913] • SS EN 1993-1-8 Table 3.4: Bolt shear and bearing resistance

[p914] • SS EN 1993-1-8 Cl 3.10.2: Block tearing (Eq 3.9a)

[p915] • SS EN 1993-1-8 Cl 4.5.3.2: Directional method for fillet welds (Eq 4.1, 4.2)

[p916] • SS EN 1993-1-8 Table 4.1: Correlation factor βw

[p917] 