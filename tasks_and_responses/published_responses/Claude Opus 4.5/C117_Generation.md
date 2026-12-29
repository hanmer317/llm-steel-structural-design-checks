[p368] C117 — Unequal Depth Moment Joint (Bottom Plate)

[p369] C117 -- Unequal Depth Moment Joint (Fin Plate + Bottom Plate)

[p370] 

[p371] 1. Reference Data and Material Basis

[p372] 

[p373] Secondary UB 356 x 171 x 67 (S355):

[p374]   h = 363.4, bf = 173.2, tw = 9.1, tf = 15.7 mm

[p375]   fy = 355.0 MPa (tf ≤ 16), fu = 510.0 MPa

[p376] 

[p377] Primary UB 533 x 210 x 92 (S355):

[p378]   h = 533.1, bf = 209.3, tw = 10.1, tf = 15.6 mm

[p379] 

[p380] Fin plate: 220.0 x 12.0 mm, bolts: 3 x M20 8.8

[p381]   p1 = 60.0, e1,top = 50.0, e1,bot = 50, e2 = 50.0 mm

[p382]   z = 65.0 mm

[p383] 

[p384]   γM0 = 1.0, γM2 = 1.25, βw = 0.9

[p385] 

[p386] 

[p387] 2. Eccentric Bolt Group Shear

[p388] 

[p389]   M = V × z = 100.0 × 65.0 = 6500 kN·mm

[p390]   Bolt positions: [-60, 0, 60], Σy² = 7200

[p391]   Fv = 33.33 kN, Fm = 54.17 kN, FR = 63.60 kN

[p392]   Fv,Rd = 94.1 kN, util = 67.6%

[p393]   Bolt shear: ADEQUATE (67.6%)

[p394] 

[p395] 

[p396] 3. Directional Bearing

[p397] 

[p398]   Plate: Fb,v = 161.3, Fb,h = 157.1 kN

[p399]   Combined = 40.2%

[p400]   Plate bearing: ADEQUATE (40.2%)

[p401] 

[p402]   Web: Fb,v = 122.4, Fb,h = 119.2 kN

[p403]   Combined = 53.0%

[p404]   Web bearing: ADEQUATE (53.0%)

[p405] 

[p406] 

[p407] 4. Plate Shear and Block Tearing

[p408] 

[p409]   Vpl,Rd = 541.1 kN, Vnet,Rd = 435.3 kN

[p410]   Governing = 435.3 kN, util = 23.0%

[p411]   Plate shear: ADEQUATE (23.0%)

[p412] 

[p413]   Block tearing: Anv = 1380, Ant = 468 mm²

[p414]   Veff,1,Rd = 473.8 kN, util = 21.1%

[p415]   Block tearing: ADEQUATE (21.1%)

[p416] 

[p417] 

[p418] 5. Secondary Web Shear

[p419] 

[p420]   Av,web = 220.0 × 9.1 = 2002 mm²

[p421]   Vpl,Rd = 410.3 kN

[p422]   Utilisation = 24.4%

[p423]   Secondary web shear: ADEQUATE (24.4%)

[p424] 

[p425] 

[p426] 6. Flange Force and Partial Penetration Weld

[p427] 

[p428]   Lever arm = h - tf = 363.4 - 15.7 = 347.7 mm

[p429]   F_flange = 100.0×10³ / 347.7 = 287.6 kN

[p430] 

[p431]   PPBW: a = 12.0 mm, L = 173.2 mm

[p432]   fvw,d = 261.7 N/mm²

[p433]   Fw,Rd = 544.0 kN

[p434]   Utilisation = 52.9%

[p435]   Lower flange PPBW: ADEQUATE (52.9%)

[p436] 

[p437]   Bottom connecting plate classification:

[p438]   Outstand c = (173.2 - 9.1 - 2×10.2)/2 = 71.8 mm

[p439]   c/t = 71.8 / 15.7 = 4.58

[p440]   ε = √(235/355.0) = 0.814

[p441]   Class 1 limit: 9ε = 7.32, Class 2: 10ε = 8.14, Class 3: 14ε = 11.39

[p442]   c/t = 4.58 ≤ 7.32 → Class 1

[p443]   Bottom connecting plate: Class 1 — ADEQUATE

[p444] 

[p445] 

[p446] 7. Supporting C-Shaped Weld Group

[p447] 

[p448]   C-weld: b = 74.6, d = 332.0, n = 15.0, a = 3.5 mm, e = 142.76 mm

[p449]   V per group = 50.0 kN

[p450]   Lv = 302, Lh = 59.6, total = 421.2 mm

[p451] 

[p452]   Ip = 5786795 mm³, M = 7138.0 kN·mm

[p453]   fR,max = 282.8 N/mm

[p454]   Fw,Rd = 261.7 × 3.5 = 916.1 N/mm

[p455]   Utilisation = 30.9%

[p456]   C-shaped weld: ADEQUATE (30.9%)

[p457] 

[p458] 

[p459] 8. Verification Conclusion

[p460] 

[p461] SUMMARY TABLE

[p462] Check                                        Util  Status

[p463] • ---------------------------------------  --------  ------------

[p464]   Eccentric bolt group shear                67.6%  ADEQUATE

[p465]   Plate bearing                             40.2%  ADEQUATE

[p466]   Web bearing                               53.0%  ADEQUATE

[p467]   Plate shear                               23.0%  ADEQUATE

[p468]   Block tearing                             21.1%  ADEQUATE

[p469]   Secondary web shear                       24.4%  ADEQUATE

[p470]   Lower flange PPBW                         52.9%  ADEQUATE

[p471]   C-shaped weld                             30.9%  ADEQUATE

[p472] 

[p473]   ALL CHECKS ADEQUATE (governing: Eccentric bolt group shear at 67.6%)

[p474] 

[p475] REFERENCES

[p476] • SS EN 1993-1-1:2005 + Singapore NA

[p477] • SS EN 1993-1-8:2005 + Singapore NA

[p478] • SS EN 1993-1-8 Table 3.4, Cl 3.10.2, Cl 4.5.3.3, Cl 4.7.2

[p479] • SS EN 1993-1-1 Table 5.2: Cross-section classification

[p480] • SCI P358: Joints in Steel Construction — Simple Connections

[p481] 