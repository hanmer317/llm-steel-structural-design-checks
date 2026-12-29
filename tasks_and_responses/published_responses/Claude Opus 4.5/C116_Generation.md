[p236] C116 — Equal Depth Moment Joint (Fin Plate + Flange Welds)

[p237] C116 -- Equal Depth Moment Joint (Fin Plate + Flange Welds)

[p238] 

[p239] 1. Reference Data and Material Basis

[p240] 

[p241] UB 610 x 229 x 125 (S355):

[p242]   h = 612.2 mm, bf = 229.0 mm, tw = 11.9 mm, tf = 19.6 mm, r = 12.7 mm

[p243]   fy,flange = 345.0 MPa (tf = 19.6 > 16), fy,web = 355.0 MPa, fu = 510.0 MPa

[p244] 

[p245] Fin plate: 500.0 x 15.0 mm, S355

[p246] 

[p247] Bolts: 7 x M20 8.8, p1 = 60.0 mm, bolt span = 360.0 mm

[p248]   e1,top = 70.0 mm, e1,bot = 70 mm, e2 = 60.0 mm

[p249]   z (bolt line to weld) = 80.0 mm

[p250] 

[p251]   γM0 = 1.0, γM2 = 1.25, βw = 0.9

[p252]   VEd = 400.0 kN, MEd = 400.0 kNm

[p253] 

[p254] 

[p255] 2. Eccentric Bolt Group Shear

[p256] 

[p257]   e = z = 80.0 mm, M = V × e = 400.0 × 80.0 = 32000 kN·mm

[p258]   Bolt positions: [-180, -120, -60, 0, 60, 120, 180]

[p259]   Σy² = 100800

[p260] 

[p261]   Fv = 400.0/7 = 57.14 kN

[p262]   Fm = 32000 × 180.0 / 100800 = 57.14 kN

[p263]   FR = √(57.14² + 57.14²) = 80.81 kN

[p264] 

[p265]   Fv,Rd = 0.6 × 800 × 245 / 1.25 = 94.1 kN

[p266]   Utilisation = 80.81 / 94.1 = 85.9%

[p267]   Eccentric bolt group shear: ADEQUATE (85.9%)

[p268] 

[p269] 

[p270] 3. Directional Bearing

[p271] 

[p272]   Plate bearing (end bolt):

[p273]   αb,v = min(1.061, 0.659, 1.569, 1.0) = 0.659

[p274]   k1,v = min(5.936, 2.5) = 2.500

[p275]   Fb,Rd,v = 201.7 kN

[p276]   αb,h = 0.909, k1,h = 2.118, Fb,Rd,h = 235.7 kN

[p277]   Combined = 37.3%

[p278]   Plate bearing: ADEQUATE (37.3%)

[p279] 

[p280]   Web bearing:

[p281]   Fb,Rd,v = 160.0 kN, Fb,Rd,h = 187.0 kN

[p282]   Combined = 47.0%

[p283]   Web bearing: ADEQUATE (47.0%)

[p284] 

[p285] 

[p286] 4. Plate Shear and Block Tearing

[p287] 

[p288]   Gross: Vpl,Rd = 7500 × 355.0 / √3 = 1537.2 kN

[p289]   Net: Av,net = (500.0 - 7×22)×15.0 = 5190 mm²

[p290]        Vnet,Rd = 1222.6 kN

[p291]   Governing = 1222.6 kN, util = 32.7%

[p292]   Plate shear: ADEQUATE (32.7%)

[p293] 

[p294]   Block tearing: Lv = 430 mm

[p295]   Anv = (430 - 6.5×22)×15.0 = 4305 mm²

[p296]   Ant = (60.0 - 0.5×22)×15.0 = 735 mm²

[p297]   Veff,1,Rd = 1182.2 kN, util = 33.8%

[p298]   Block tearing: ADEQUATE (33.8%)

[p299] 

[p300] 

[p301] 5. Secondary Web Shear

[p302] 

[p303]   Av,web = dp × tw = 500.0 × 11.9 = 5950 mm²

[p304]   Vpl,Rd = 1219.5 kN

[p305]   Utilisation = 400.0 / 1219.5 = 32.8%

[p306]   Secondary web shear: ADEQUATE (32.8%)

[p307] 

[p308] 

[p309] 6. Flange Force and Partial Penetration Weld

[p310] 

[p311]   Lever arm: h - tf = 612.2 - 19.6 = 592.6 mm

[p312]   Flange force: F = MEd / lever = 400.0×10³ / 592.6 = 675.0 kN

[p313] 

[p314]   Lower flange PPBW:

[p315]   Effective throat a = 12.0 mm, length L = 229.0 mm

[p316]   fvw,d = 510.0/(√3 × 0.9 × 1.25) = 261.7 N/mm²

[p317]   Fw,Rd = 261.7 × 12.0 × 229.0 / 1000 = 719.2 kN

[p318]   Utilisation = 675.0 / 719.2 = 93.8%

[p319]   Lower flange PPBW: ADEQUATE (93.8%)

[p320] 

[p321] 

[p322] 7. Supporting C-Shaped Weld Group

[p323] 

[p324]   C-weld: b = 88.55 mm, d = 573.0 mm, n = 15.0 mm, a = 4.2 mm

[p325]   e = 162.62 mm (prescribed)

[p326]   V per group = 200.0 kN

[p327]   Lv,eff = 573.0 - 2×15.0 = 543 mm

[p328]   Lh,eff = 88.55 - 15.0 = 73.55 mm, total = 690.10 mm

[p329] 

[p330]   Centroid: x̄ = 11.04 mm, ȳ = 286.50 mm

[p331] 

[p332]   Ip = 25792800 mm³

[p333] 

[p334]   M = 200.0 × 162.62 = 32524.0 kN·mm

[p335]   fv,direct = 289.8 N/mm

[p336] 

[p337]   Critical: Top-right (b,0), fR = 529.8 N/mm

[p338]   fvw,d = 261.7 N/mm², Fw,Rd = 1099.3 N/mm

[p339]   Utilisation = 529.8 / 1099.3 = 48.2%

[p340]   C-shaped weld: ADEQUATE (48.2%)

[p341] 

[p342] 

[p343] 8. Verification Conclusion

[p344] 

[p345] SUMMARY TABLE

[p346] Check                                        Util  Status

[p347] • ---------------------------------------  --------  ------------

[p348]   Eccentric bolt group shear                85.9%  ADEQUATE

[p349]   Plate bearing (combined)                  37.3%  ADEQUATE

[p350]   Web bearing (combined)                    47.0%  ADEQUATE

[p351]   Plate shear                               32.7%  ADEQUATE

[p352]   Block tearing                             33.8%  ADEQUATE

[p353]   Secondary web shear                       32.8%  ADEQUATE

[p354]   Lower flange PPBW                         93.8%  ADEQUATE

[p355]   C-shaped weld                             48.2%  ADEQUATE

[p356] 

[p357]   ALL CHECKS ADEQUATE (governing: Lower flange PPBW at 93.8%)

[p358] 

[p359] REFERENCES

[p360] • SS EN 1993-1-1:2005 + Singapore NA

[p361] • SS EN 1993-1-8:2005 + Singapore NA

[p362] • SS EN 1993-1-8 Table 3.4: Bolt shear and bearing

[p363] • SS EN 1993-1-8 Cl 3.10.2: Block tearing

[p364] • SS EN 1993-1-8 Cl 4.5.3.3: Simplified weld method

[p365] • SS EN 1993-1-8 Cl 4.7.2: PPBW as fillet weld

[p366] • SCI P358: Simple Connections

[p367] 