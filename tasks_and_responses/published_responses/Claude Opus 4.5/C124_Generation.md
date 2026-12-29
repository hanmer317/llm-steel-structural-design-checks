[p254] C124 — One-Sided Beam-to-Column Joint with Supplementary Web Plate

[p255] C124 -- One-Sided Beam-to-Column Joint with Supplementary Web Plate

[p256] 

[p257] 1. Section Data and Plate Dimensions

[p258] 

[p259] Column: UC 254 × 254 × 107 (S275)

[p260]   h = 266.7 mm, b = 258.8 mm, tw = 12.8 mm, tf = 20.5 mm, r = 12.7 mm

[p261]   d_wc (clear web) = h - 2tf - 2r = 266.7 - 2×20.5 - 2×12.7 = 200.3 mm

[p262] 

[p263]   Avc = A - 2btf + (tw+2r)tf

[p264]       = 13600 - 2×258.8×20.5 + (12.8+2×12.7)×20.5

[p265]       = 13600 - 10611 + 783

[p266]       = 3772 mm²

[p267] 

[p268] Beam: UB 533 × 210 × 92 (S275)

[p269]   h = 533.1 mm, b = 209.3 mm, tw = 10.1 mm, tf = 15.6 mm, r = 12.7 mm

[p270] 

[p271] Material properties (S275 by thickness):

[p272]   Column flange (tf=20.5mm, 16<t≤40): fy = 265.0 MPa

[p273]   Column web (tw=12.8mm, t≤16): fy = 275.0 MPa

[p274]   Beam (tf=15.6mm, t≤16): fy = 275.0 MPa

[p275]   End plate (t=25mm, 16<t≤40): fy = 265.0 MPa

[p276]   Supplementary plate (t=15mm, t≤16): fy = 275.0 MPa

[p277]   fu = 410.0 MPa (all S275)

[p278]   γM0 = 1.0, γM2 = 1.25

[p279] 

[p280] Bolts: M24 class 8.8

[p281]   d = 24 mm, d0 = 26 mm, As = 353 mm², fub = 800 MPa

[p282] 

[p283] End plate: 670 × 250 × 25 mm

[p284]   Gauge = 100.0 mm, side edges = 75 mm each

[p285] 

[p286] Bolt row lever arms (from compression centre = bottom flange centroid):

[p287]   Compression centre: 7.8 mm from beam bottom

[p288]   Row 1: h_r1 = 533.1 + 40 - 7.8 = 565.3 mm

[p289]   Row 2: h_r2 = 565.3 - 100 = 465.3 mm

[p290]   Row 3: h_r3 = 465.3 - 90 = 375.3 mm

[p291]   Row 4: in compression zone — excluded from tension sum

[p292] 

[p293] Supplementary plate: 200 × 15 × 725 mm, S275

[p294]   Fillet welds: 15 mm legs all round

[p295] 

[p296] Plate dimension check:

[p297]   Plate breadth (200.0mm) > clear web depth between fillets? → 200.3 mm

[p298]   200.0 < 200.3 → Plate narrower than web depth

[p299] 

[p300] 

[p301] 2. Column Web Panel Shear Resistance

[p302] (EN 1993-1-8 Cl 6.2.6.1)

[p303] 

[p304]   Unsupplemented panel shear:

[p305]   Vwp,Rd = 0.9 × fy,wc × Avc / (√3 × γM0)

[p306]         = 0.9 × 275.0 × 3772 / (√3 × 1.0)

[p307]         = 539.0 kN

[p308] 

[p309]   Supplementary plate contribution:

[p310]   Effective thickness: ts = min(t_sp, t_wc) = min(15.0, 12.8) = 12.8 mm

[p311]   Additional shear area: dc × ts = 200.3 × 12.8 = 2564 mm²

[p312] 

[p313]   Total Avc = 3772 + 2564 = 6336 mm²

[p314]   Vwp,Rd (supplemented) = 0.9 × 275.0 × 6336 / (√3 × 1.0)

[p315]          = 905.4 kN

[p316] 

[p317]   Column web panel shear (supplemented): 905.4 kN

[p318] 

[p319] 

[p320] 3. Column Web in Transverse Tension

[p321] (EN 1993-1-8 Table 6.3, Component 3)

[p322] 

[p323]   Effective web thickness with supplement:

[p324]   t_wc,eff = twc + ts = 12.8 + 12.8 = 25.6 mm

[p325] 

[p326] Supplied effective widths (from upstream analysis):

[p327]   beff (r1) = 233.0 mm

[p328]   beff (r2) = 243.0 mm

[p329]   beff (r3) = 243.0 mm

[p330]   beff (r12) = 332.0 mm

[p331]   beff (r123) = 422.0 mm

[p332]   beff (r23) = 323.0 mm

[p333]   beff (compression) = 248.0 mm

[p334] 

[p335] Column web tension resistances (with supplementary plate):

[p336]   Formula: Ft,wc,Rd = ω × beff × twc,eff × fy,wc / γM0

[p337]   where ω = 1/√(1 + 1.3×(beff×twc/Avc)²)

[p338] 

[p339]   r1: ω = 0.7428, Ft,wc,Rd = 0.7428 × 233.0 × 25.6 × 275.0/1.0/1000 = 1218.4 kN

[p340]   r2: ω = 0.7286, Ft,wc,Rd = 0.7286 × 243.0 × 25.6 × 275.0/1.0/1000 = 1246.4 kN

[p341]   r3: ω = 0.7286, Ft,wc,Rd = 0.7286 × 243.0 × 25.6 × 275.0/1.0/1000 = 1246.4 kN

[p342]   r12: ω = 0.6143, Ft,wc,Rd = 0.6143 × 332.0 × 25.6 × 275.0/1.0/1000 = 1435.8 kN

[p343]   r123: ω = 0.5223, Ft,wc,Rd = 0.5223 × 422.0 × 25.6 × 275.0/1.0/1000 = 1551.7 kN

[p344]   r23: ω = 0.6248, Ft,wc,Rd = 0.6248 × 323.0 × 25.6 × 275.0/1.0/1000 = 1420.8 kN

[p345] 

[p346] 

[p347] 4. Column Web Compression and Beam Compression

[p348] (EN 1993-1-8 Table 6.3, Components 2 and 7)

[p349] 

[p350]   Column web compression:

[p351]   beff,c,wc = 248.0 mm, dwc = 200.3 mm

[p352]   kwc = 1.0 (given)

[p353] 

[p354]   Plate buckling: λ̄p = 0.932 × √(beff × dwc × fy / (E × twc²))

[p355]     = 0.932 × √(248.0 × 200.3 × 275.0 / (210000.0 × 12.8²))

[p356]     = 0.5873

[p357]   λ̄p = 0.5873 ≤ 0.72 → ρ = 1.0

[p358]   ρ = 1.0000

[p359] 

[p360]   ω = 0.7216

[p361]   Fc,wc,Rd = ω × kwc × ρ × beff × twc,eff × fy,wc / γM1

[p362]            = 0.7216 × 1.0 × 1.0000 × 248.0 × 25.6 × 275.0 / 1.0

[p363]            = 1259.8 kN

[p364] 

[p365]   Beam compression resistance:

[p366]   Mc,Rd (beam) = 649.0 kNm (given, no high-shear reduction)

[p367]   Fc,fb,Rd = Mc,Rd / (hb - tfb) = 649.0×10³ / 517.5 = 1254.1 kN

[p368] 

[p369]   Governing compression: min(1259.8, 1254.1) = 1254.1 kN (Beam flange)

[p370]   Compression resistance: 1254.1 kN

[p371] 

[p372] 

[p373] 5. Component Minima and Row Forces

[p374] (EN 1993-1-8 Cl 6.2.7.2)

[p375] 

[p376]   Bolt tension (per row, 2 bolts):

[p377]   Ft,Rd = 2 × 0.9 × fub × As / γM2 = 2 × 0.9 × 800 × 353 / 1.25

[p378]         = 406.7 kN

[p379] 

[p380] Individual row resistances (minimum of all components):

[p381] 

[p382]   Row 1:

[p383]     Column flange: 398.0 kN

[p384]     End plate: 377.0 kN

[p385]     Column web tension: 1218.4 kN

[p386]     Bolt tension (2 bolts): 406.7 kN

[p387]     → Min = 377.0 kN

[p388] 

[p389]   Row 2:

[p390]     Column flange: 398.0 kN

[p391]     End plate: 406.0 kN

[p392]     Column web tension: 1246.4 kN

[p393]     Beam web: 675.0 kN

[p394]     Bolt tension (2 bolts): 406.7 kN

[p395]     → Min = 398.0 kN

[p396] 

[p397]   Row 3:

[p398]     Column flange: 398.0 kN

[p399]     End plate: 406.0 kN

[p400]     Column web tension: 1246.4 kN

[p401]     Beam web: 675.0 kN

[p402]     Bolt tension (2 bolts): 406.7 kN

[p403]     → Min = 398.0 kN

[p404] 

[p405] Group resistances:

[p406] 

[p407]   Group 1+2:

[p408]     Column flange (1+2): 697.0 kN

[p409]     Column web tension (1+2): 1435.8 kN

[p410]     → Group limit = 697.0 kN

[p411]     Row 2 from group 1+2: 697.0 - 377.0 = 320.0 kN

[p412] 

[p413]   Group 1+2+3:

[p414]     Column flange (1+2+3): 988.0 kN

[p415]     Column web tension (1+2+3): 1551.7 kN

[p416]     → Group limit = 988.0 kN

[p417] 

[p418]   Group 2+3:

[p419]     Column flange (2+3): 691.0 kN

[p420]     End plate (2+3): 812.0 kN

[p421]     Column web tension (2+3): 1420.8 kN

[p422]     Beam web (2+3): 1052.0 kN

[p423]     → Group limit = 691.0 kN

[p424] 

[p425] Effective row forces (top-down assembly):

[p426] 

[p427]   Row 1: Ftr1 = 377.0 kN

[p428] 

[p429]   Row 2 candidates:

[p430]     Individual: 398.0 kN

[p431]     From group 1+2: 697.0 - 377.0 = 320.0 kN

[p432]     → Ftr2 = min = 320.0 kN

[p433] 

[p434]   Row 3 candidates:

[p435]     Individual: 398.0 kN

[p436]     From group 1+2+3: 988.0 - 377.0 - 320.0 = 291.0 kN

[p437]     From group 2+3: 691.0 - 320.0 = 371.0 kN

[p438]     → Ftr3 = min = 291.0 kN

[p439] 

[p440]   Total tension = 377.0 + 320.0 + 291.0 = 988.0 kN

[p441] 

[p442]   Compression capacity check:

[p443]   ΣFtr = 988.0 kN vs Fc,Rd = 1254.1 kN

[p444]   988.0 ≤ 1254.1 → OK, no reduction needed

[p445] 

[p446]   Panel shear check:

[p447]   ΣFtr = 988.0 kN vs Vwp,Rd = 905.4 kN

[p448]   Tension exceeds panel shear — reduce bottom row(s)

[p449]   Row 3 reduced: 291.0 → 208.4 kN

[p450] 

[p451]   Final row forces:

[p452]     Ftr1 = 377.0 kN at h_r1 = 565.3 mm

[p453]     Ftr2 = 320.0 kN at h_r2 = 465.3 mm

[p454]     Ftr3 = 208.4 kN at h_r3 = 375.3 mm

[p455] 

[p456] 

[p457] 6. Equilibrium and Joint Moment Resistance

[p458] (EN 1993-1-8 Eq 6.25)

[p459] 

[p460]   Mj,Rd = Σ(Ftri × hri)

[p461]         = 377.0×565.3 + 320.0×465.3 + 208.4×375.3

[p462]         = 213118 + 148896 + 78212

[p463]         = 440226 kN·mm

[p464]         = 440.2 kNm

[p465] 

[p466]   Beam moment resistance: Mc,Rd = 649.0 kNm

[p467]   Mj,Rd / Mc,Rd = 440.2 / 649.0 = 67.8%

[p468] 

[p469]   Joint moment resistance: Mj,Rd = 440.2 kNm

[p470] 

[p471] 

[p472] 7. Supplementary Plate Weld Detail and Conclusion

[p473] (EN 1993-1-8 Cl 6.2.6.1 — Detailing)

[p474] 

[p475]   Weld leg = 15 mm → throat a = 15.0/√2 = 10.6 mm

[p476] 

[p477]   Perimeter weld lengths:

[p478]     Horizontal (top + bottom): 2 × 200 = 400 mm

[p479]     Vertical (both sides): 2 × 725 = 1450 mm

[p480]     Total perimeter: 1850 mm

[p481] 

[p482]   Weld simplified strength: fvw,d = 410.0/(√3×0.85×1.25) = 222.8 N/mm²

[p483]   Weld capacity per mm: a × fvw,d = 10.6 × 222.8 = 2363.0 N/mm

[p484]   Plate yield per mm width: t × fy = 15.0 × 275.0 = 4125 N/mm

[p485] 

[p486]   Weld develops 57% of plate yield (adequate for proportional loading)

[p487] 

[p488]   Minimum throat check: a = 10.6 mm >> 3 mm (EN 1993-1-8 Cl 4.5.2) ✓

[p489] 

[p490]   Detailing note:

[p491]   Weld leg (15mm) compared to column web (12.8mm):

[p492]   Leg (15mm) > twc (12.8mm) — weld extends beyond web thickness.

[p493]   This requires the infill detail to be executed as specified,

[p494]   wrapping around the web edges. The specification states 15mm leg

[p495]   infill welds at vertical edges — this is constructible where the

[p496]   plate sits against the web + root fillet region.

[p497] 

[p498]   Supplementary plate weld detail: ACCEPTABLE

[p499]      (15mm leg fillet welds provide adequate connection)

[p500] 

[p501] 

[p502] 8. Summary

[p503] 

[p504] SUMMARY TABLE

[p505] Component/Check                                      Resistance

[p506] • -------------------------------------------------  ------------

[p507] Column web panel shear (supplemented)                   905.4 kN

[p508] Column web tension — Row 1                             1218.4 kN

[p509] Column web tension — Row 2                             1246.4 kN

[p510] Column web tension — Row 3                             1246.4 kN

[p511] Column web compression                                 1259.8 kN

[p512] Beam compression                                       1254.1 kN

[p513] Governing compression                                  1254.1 kN

[p514] Effective Row 1 force                                   377.0 kN

[p515] Effective Row 2 force                                   320.0 kN

[p516] Effective Row 3 force                                   208.4 kN

[p517] Joint moment resistance Mj,Rd                           440.2 kNm

[p518] Beam moment resistance Mc,Rd                              649 kNm

[p519] Supplementary plate weld detail                      ACCEPTABLE

[p520] 

[p521]   JOINT MOMENT RESISTANCE: Mj,Rd = 440.2 kNm

[p522]   (No demand-to-capacity check — no design moment supplied)

[p523] 

[p524] REFERENCES

[p525] • BS EN 1993-1-1:2005 + UK NA: General rules

[p526] • BS EN 1993-1-8:2005 + UK NA: Design of joints

[p527] • BS EN 1993-1-8 Table 6.3: Component method — tension/compression/shear

[p528] • BS EN 1993-1-8 Cl 6.2.6.1: Column web panel shear

[p529] • BS EN 1993-1-8 Cl 6.2.6.3: Column web in transverse tension

[p530] • BS EN 1993-1-8 Cl 6.2.6.2: Column web in transverse compression

[p531] • BS EN 1993-1-8 Eq 6.25: Joint moment resistance

[p532] • BS EN 1993-1-8 Cl 4.5.2/4.5.3.3: Fillet weld sizing

[p533] • SCI P398: Joints in Steel Construction — Moment Connections

[p534] 