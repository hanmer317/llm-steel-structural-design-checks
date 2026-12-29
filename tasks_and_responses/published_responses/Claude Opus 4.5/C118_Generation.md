[p482] C118 — Truss Diagonal-to-Chord Joint

[p483] C118 -- Truss Diagonal-to-Chord Joint

[p484] 

[p485] 1. Reference Data and Material Basis

[p486] 

[p487] Diagonal: UB 457 x 152 x 60 (S355)

[p488]   h = 454.6, bf = 152.9, tw = 8.1, tf = 13.3, r = 10.2 mm

[p489]   Clear web depth d = 454.6 - 2×13.3 - 2×10.2 = 407.6 mm

[p490]   fy = 355.0 MPa, fu = 510.0 MPa

[p491] 

[p492] Chord: UB 762 x 267 x 147 (S355)

[p493]   h = 754.0, bf = 265.2, tw = 12.8, tf = 17.5, r = 16.5 mm

[p494]   Clear web depth d = 686.0 mm

[p495]   fy,web = 355.0 MPa, fy,flange = 345.0 MPa, fu = 510.0 MPa

[p496] 

[p497]   γM0 = 1.0, γM1 = 1.0, γM2 = 1.25, βw = 0.9

[p498]   N per diagonal = 800.0 kN, θ = 60.0°

[p499] 

[p500]   Intermediate member force = 1600 sin60° = 1385.6 kN

[p501] 

[p502] 

[p503] 2. Diagonal Flange and Web Welds

[p504] 

[p505]   Flange weld:

[p506]   F_flange = N/2 = 800.0/2 = 400 kN per flange

[p507]   Outer weld: L = bf = 152.9 mm (full width)

[p508]   Inner weld: L = bf - tw - 2r = 124.4 mm (clear width)

[p509]   Total weld per flange = 277.3 mm

[p510]   Throat a = 10.0/√2 = 7.07 mm

[p511]   fvw,d = 510.0/(√3 × 0.9 × 1.25) = 261.7 N/mm²

[p512]   Force per mm = 400.0×10³/277.3 = 1442.5 N/mm

[p513]   Fw,Rd = 261.7 × 7.07 = 1850.7 N/mm

[p514]   Utilisation = 77.9%

[p515]   Diagonal flange weld: ADEQUATE (77.9%)

[p516] 

[p517]   Diagonal web weld (separate check):

[p518]   Two lines × (230 + 440) = 1340 mm total, a = 7.0 mm

[p519]   Checked against full N = 800.0 kN

[p520]   Force per mm = 800.0×10³/1340 = 597.0 N/mm

[p521]   Fw,Rd = 261.7 × 7.0 = 1832.1 N/mm

[p522]   Utilisation = 32.6%

[p523]   Diagonal web weld: ADEQUATE (32.6%)

[p524] 

[p525] 

[p526] 3. Unstiffened Chord Web Under Transverse Loading

[p527] (SS EN 1993-1-5 Cl 6)

[p528] 

[p529]   Transverse load at one position: 1385.6/2 = 692.8 kN

[p530] 

[p531]   ss = tf_d / sin(60.0°) = 13.3 / 0.8660 = 15.4 mm

[p532]   hw = 686.0 mm (chord clear web)

[p533]   kF = 6.0 (long panel, SS EN 1993-1-5 Cl 6.1)

[p534] 

[p535]   Fcr = 0.9 × 6.0 × 210000 × 12.8³ / 686.0 = 3466.7 kN

[p536]   m1 = 510.0 × 265.2 / (355.0 × 12.8) = 29.76

[p537]   ly = 15.4 + 2×17.5×(1 + √(m1+m2)) = 322.6 mm

[p538]   λF = 0.650, χF = 0.769

[p539]   Leff = 248.0 mm

[p540]   FRd = 355.0 × 248.0 × 12.8 / 1.0 = 1127.1 kN

[p541]   Utilisation = 692.8 / 1127.1 = 61.5%

[p542]   Unstiffened chord web: ADEQUATE (61.5%)

[p543] 

[p544] 

[p545] 4. Local Chord Web Compression

[p546] 

[p547]   The local chord-web compression resistance is governed by the

[p548]   transverse force resistance computed in §3.

[p549]   FRd = 1127.1 kN, applied = 692.8 kN

[p550]   Local chord web compression: ADEQUATE (61.5%)

[p551] 

[p552] 

[p553] 5. Fixed Stiffener Resistance

[p554] (SS EN 1993-1-5 Cl 9.4)

[p555] 

[p556]   Stiffener: 2 × 100.0 × 10.0 mm, cope = 20.0 mm

[p557]   Effective outstand: b_eff = 100.0 - 20.0 = 80 mm

[p558]   Clear height h_s = 686.0 mm (pin-ended)

[p559]   ε = √(235/355.0) = 0.814

[p560]   c/t = 80/10.0 = 8.0, Class 3 limit = 14ε = 11.39

[p561]   c/t = 8.0 ≤ 11.39 → Class 3 or better

[p562] 

[p563]   A_stiff = 2 × 80 × 10.0 = 1600 mm²

[p564]   Web contribution = 312.4 × 12.8 = 3999 mm²

[p565]   A_total = 5599 mm²

[p566]   I_total = 4352670 mm⁴, i = 27.9 mm

[p567]   Lcr = 686.0 mm, λ̄ = 0.322

[p568]   Curve c: α = 0.49, φ = 0.582, χ = 0.938

[p569]   Nb,Rd = 0.938 × 5599 × 355.0 / 1.0 = 1864.2 kN

[p570]   Utilisation = 692.8 / 1864.2 = 37.2%

[p571]   Stiffener resistance: ADEQUATE (37.2%)

[p572] 

[p573] 

[p574] 6. Engineering Conclusion

[p575] 

[p576] SUMMARY TABLE

[p577] Check                                        Util  Status

[p578] • ---------------------------------------  --------  ------------

[p579]   Diagonal flange weld                      77.9%  ADEQUATE

[p580]   Diagonal web weld                         32.6%  ADEQUATE

[p581]   Unstiffened chord web                     61.5%  ADEQUATE

[p582]   Stiffener resistance                      37.2%  ADEQUATE

[p583] 

[p584]   ALL CHECKS ADEQUATE (governing: Diagonal flange weld at 77.9%)

[p585] 

[p586] REFERENCES

[p587] • SS EN 1993-1-1:2005 + Singapore NA

[p588] • SS EN 1993-1-5:2006 Cl 6: Transverse force resistance

[p589] • SS EN 1993-1-5:2006 Cl 9.4: Stiffener design

[p590] • SS EN 1993-1-8:2005 Cl 4.5.3.3: Simplified weld method

[p591] • SS EN 1993-1-1 Cl 6.3.1: Flexural buckling of stiffener

[p592] 