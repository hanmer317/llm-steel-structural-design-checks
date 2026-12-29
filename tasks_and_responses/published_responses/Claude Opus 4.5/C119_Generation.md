[p593] C119 — Haunched Moment Joint (Haunch + PPBW)

[p594] C119 -- Haunched Moment Joint (Fin Plate + Haunch)

[p595] 

[p596] 1. Reference Data and Material Basis

[p597] 

[p598] Secondary: UB 305 x 165 x 46 (S355)

[p599]   h = 306.6, bf = 165.7, tw = 6.7, tf = 11.8, r = 8.9 mm

[p600]   fy = 355.0 MPa, fu = 510.0 MPa

[p601] 

[p602] Primary: UB 533 x 210 x 101 (S355)

[p603]   h = 536.7, bf = 210.0, tw = 10.8, tf = 17.4 mm

[p604] 

[p605] Fin plate: 400.0 x 12.0 mm, 6×M20 8.8, z = 75.0 mm

[p606]   e1,top = 50.0, e1,bot = 50, e2 = 50.0, p1 = 60.0 mm

[p607] 

[p608] Haunch: tw = 6.7, bf = 165.7, tf = 11.8 mm

[p609]   Web depth at bolts = 488.1 mm

[p610]   Max clear web = 513.1, overall = 536.7 mm

[p611]   Panel length = 460.2 mm

[p612] 

[p613]   γM0 = 1.0, γM1 = 1.0, γM2 = 1.25, βw = 0.9

[p614]   VEd = 300.0 kN, MEd = 300.0 kNm

[p615] 

[p616] 

[p617] 2. Eccentric Bolt Group Shear

[p618] 

[p619]   e = z = 75.0 mm, M = 300.0 × 75.0 = 22500 kN·mm

[p620]   Positions: [-150, -90, -30, 30, 90, 150], Σy² = 63000

[p621]   Fv = 50.00 kN, Fm = 53.57 kN, FR = 73.28 kN

[p622]   Fv,Rd = 94.1 kN, util = 77.9%

[p623]   Bolt shear: ADEQUATE (77.9%)

[p624] 

[p625] 

[p626] 3. Directional Bearing

[p627] 

[p628]   Plate: Fb,v = 161.3, Fb,h = 157.1 kN, combined = 46.1%

[p629]   Plate bearing: ADEQUATE (46.1%)

[p630] 

[p631]   Web (haunch tw = 6.7): Fb,v = 90.1, Fb,h = 87.7 kN

[p632]   Combined = 82.5%

[p633]   Web bearing: ADEQUATE (82.5%)

[p634] 

[p635] 

[p636] 4. Plate Shear and Block Tearing

[p637] 

[p638]   Vpl,Rd = 983.8 kN, Vnet,Rd = 757.6 kN

[p639]   Governing = 757.6 kN, util = 39.6%

[p640]   Plate shear: ADEQUATE (39.6%)

[p641] 

[p642]   Block: Anv = 2748, Ant = 468 mm²

[p643]   Veff,1,Rd = 754.2 kN, util = 39.8%

[p644]   Block tearing: ADEQUATE (39.8%)

[p645] 

[p646] 

[p647] 5. Secondary Web and Haunch Shear

[p648] 

[p649]   Haunch web shear at bolt line:

[p650]   Av = 488.1 × 6.7 = 3270 mm²

[p651]   Vpl,Rd = 670.3 kN, util = 44.8%

[p652]   Haunch web shear: ADEQUATE (44.8%)

[p653] 

[p654]   Shear buckling check:

[p655]   hw/tw = 513.1/6.7 = 76.6

[p656]   72ε/η = 72 × 0.814 / 1.2 = 48.8

[p657]   76.6 > 48.8 → Shear buckling check required

[p658] 

[p659]   a (panel) = 460.2 mm

[p660]   kτ = 5.34 + 4.0×(513.1/460.2)² = 10.31

[p661]   τcr = 333.7 MPa

[p662]   λ̄w = 0.76 × √(355.0/333.7) = 0.784

[p663]   χw = 1.059 (non-rigid end post)

[p664]   Vbw,Rd = 1.059 × 355.0 × 513.1 × 6.7 / (√3 × 1.0)

[p665]          = 746.1 kN

[p666]   Utilisation = 40.2%

[p667]   Shear buckling: ADEQUATE (40.2%)

[p668] 

[p669] 

[p670] 6. Supporting C-Shaped Weld Group

[p671] 

[p672]   C-weld: b = 74.6, d = 501.9, n = 15.0, a = 3.5 mm, e = 144.77 mm

[p673]   V per group = 150.0 kN

[p674]   Lv = 471.9, Lh = 59.6, total = 591.1 mm

[p675] 

[p676]   Ip = 16490276 mm³, M = 21715.5 kN·mm

[p677]   fR,max = 474.2 N/mm, Fw,Rd = 916.1 N/mm

[p678]   Utilisation = 51.8%

[p679]   C-shaped weld: ADEQUATE (51.8%)

[p680] 

[p681] 

[p682] 7. Lower Flange Weld Geometry and Resistance

[p683] 

[p684]   Lever arm = overall depth - tf = 536.7 - 11.8 = 524.9 mm

[p685]   F_flange = 300.0×10³ / 524.9 = 571.5 kN

[p686] 

[p687]   PPBW: a = 11.0 mm, L = 165.7 mm

[p688]   σ⊥ = 571.5×10³ / (11.0×165.7) = 313.6 N/mm²

[p689]   σ⊥ limit = 0.9×510.0/1.25 = 367.2 N/mm²

[p690]   σ⊥ check: 85.4%

[p691] 

[p692]   Simplified: fvw,d = 261.7 N/mm²

[p693]   Fw,Rd = 261.7 × 11.0 × 165.7 / 10³ = 477.1 kN

[p694]   Utilisation = 119.8%

[p695] 

[p696]   Governing: 119.8%

[p697]   Lower flange PPBW: INADEQUATE (119.8%)

[p698] 

[p699] 

[p700] 8. Verification Conclusion

[p701] 

[p702] SUMMARY TABLE

[p703] Check                                        Util  Status

[p704] • ---------------------------------------  --------  ------------

[p705]   Eccentric bolt group shear                77.9%  ADEQUATE

[p706]   Plate bearing                             46.1%  ADEQUATE

[p707]   Web bearing                               82.5%  ADEQUATE

[p708]   Plate shear                               39.6%  ADEQUATE

[p709]   Block tearing                             39.8%  ADEQUATE

[p710]   Haunch web shear                          44.8%  ADEQUATE

[p711]   Shear buckling                            40.2%  ADEQUATE

[p712]   C-shaped weld                             51.8%  ADEQUATE

[p713]   Lower flange PPBW                        119.8%  INADEQUATE

[p714] 

[p715]   GOVERNING: Lower flange PPBW at 119.8% — INADEQUATE

[p716] 

[p717] REFERENCES

[p718] • SS EN 1993-1-1:2005 + Singapore NA

[p719] • SS EN 1993-1-5:2006 Cl 5: Shear buckling

[p720] • SS EN 1993-1-8:2005 + Singapore NA

[p721] • SS EN 1993-1-8 Cl 4.5.3.2/3: Directional and simplified weld methods

[p722] • SS EN 1993-1-8 Cl 4.7.2: PPBW treated as fillet weld

[p723] • SCI P358: Simple Connections