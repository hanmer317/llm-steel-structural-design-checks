> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CO5 UKB strut with a Class 3 web

## Problem statement

A 406 x 178 x 74 UKB in S275 is used as a 3.0 m long strut, pin-ended about both axes with no intermediate restraint. Verify the strut for a design axial compression of NEd = 1400 kN.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Columns
CO5  UKB strut with a Class 3 web
Problem statement
A 406 x 178 x 74 UKB in S275 is used as a 3.0 m long strut, pin-ended about both axes with no
intermediate restraint. Classify the cross-section under the design axial force (the web is slender) and
verify the strut for a design axial compression NEd = 1400 kN, including torsional and torsional-
ﬂexural buckling.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C011, C076
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL COLUMN DESIGN (EN1993-1-1:2005)
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009 and the UK
national annex
Tedds calculation version 1.1.08
Design summary
Description Unit Provided Required Utilisation Result
Axial compression kN 2613 1400 0.536 PASS
Buckling in compression kN 1800 1400 0.778 PASS
Partial factors - Section 6.1
Resistance of cross-sections; M0 = 1
Resistance of members to instability; M1 = 1
Resistance of cross-sections in tension to fracture; M2 = 1.1
Column details
Column section UB 406x178x74
Steel grade S275
Yield strength fy = 275 N/mm2
Ultimate strength fu = 410 N/mm2
Modulus of elasticity E = 210 kN/mm2
Poisson’s ratio  = 0.3
Shear modulus G = E / [2  (1 + )] = 80.8 kN/mm2
Column geometry
System length for buckling - Major axis Ly = 3000 mm
System length for buckling - Minor axis Lz = 3000 mm
The column is not part of a sway frame in the direction of the minor axis
The column is not part of a sway frame in the direction of the major axis
Column loading
Axial load NEd = 1400 kN (Compression)
Major axis moment at end 1 - Bottom My,Ed1 = 0.0 kNm
Major axis moment at end 2 - Top My,Ed2 = 0.0 kNm
Minor axis moment at end 1 - Bottom Mz,Ed1 = 0.0 kNm
Minor axis moment at end 2 - Top Mz,Ed2 = 0.0 kNm
Major axis shear force Vy,Ed = 0 kN
Minor axis shear force Vz,Ed = 0 kN
Web section classification (Table 5.2)
Coefficient depending on fy;  = (235 N/mm2 / fy) = 0.924
Depth between fillets; cw = h - 2  (tf + r) = 355.4 mm
Ratio of c/t; ratiow = cw / tw = 37.41
Length of web taken by axial load; lw = min(NEd / (fy  tw), cw) =355.4 mm
For class 1 & 2 proportion in compression;  = (cw/2 + lw/2) / cw = 1.000
Limit for class 1 web; Limit1w = (396  ) / (13   - 1) = ;30.51

[PDF PAGE 3]
Limit for class 2 web; Limit2w = (456  ) / (13   - 1) = 35.13
Stress ratio; w = 2  NEd / (A  fy) - 1 = 0.072
Limit for class 3 web; Limit3w = (42  ) / (0.67 + 0.33  w) = 55.97
The web is class 3
Flange section classification (Table 5.2)
Outstand length; cf = (b - tw) / 2 - r = ;72.3; mm
Ratio of c/t; ratiof = cf / tf = 4.52
Limit for class 1 flange; Limit1f = 9   = 8.32
Limit for class 2 flange; Limit2f = 10   = 9.24
Limit for class 3 flange; Limit3f = 14   = 12.94
The flange is class 1
Overall section classification
The section is class 3
Resistance of cross section (cl. 6.2)
Compression (cl. 6.2.4)
Design force; NEd = 1400 kN
Design resistance; Nc,Rd = Npl,Rd = A  fy / M0 = 2613 kN
NEd / Nc,Rd = 0.536
PASS - The compression design resistance exceeds the design force
Buckling resistance (cl. 6.3)
Yield strength for buckling resistance; fy = 275 N/mm2
Flexural buckling - Major axis
Elastic critical buckling force; Ncr,y = 2  E  Iy / Lcr_y2 = 63286 kN
Non-dimensional slenderness; y = (A  fy / Ncr,y) = 0.203
Buckling curve (Table 6.2); a
Imperfection factor (Table 6.1); y = 0.21
Parameter ; y = 0.5  [1 + y  (y - 0.2) +y2] = 0.521
Reduction factor; y = min(1.0, 1 / [y + (y2 -y2)]) = 0.999
Design buckling resistance; Nb,y,Rd = y  A  fy  / M1 = 2610.7 kN
NEd / Nb,y,Rd = 0.536
PASS - The flexural buckling resistance exceeds the design axial load
Flexural buckling - Minor axis
Elastic critical buckling force; Ncr,z = 2  E  Iz / Lcr_z2 = 3560 kN
Non-dimensional slenderness; z = (A  fy / Ncr,z) = 0.857
Buckling curve (Table 6.2); b
Imperfection factor (Table 6.1); z = 0.34
Parameter ; z = 0.5  [1 + z  (z - 0.2) +z2] = 0.979
Reduction factor; z = min(1.0, 1 / [z + (z2 -z2)]) = 0.689
Design buckling resistance; Nb,z,Rd = z  A  fy  / M1 = 1799.8 kN
NEd / Nb,z,Rd = 0.778
PASS - The flexural buckling resistance exceeds the design axial load

[PDF PAGE 4]
Torsional and torsional-flexural buckling (cl. 6.3.1.4)
Torsional buckling length factor; KT = 1.00
Effective buckling length; Lcr_T = KT  max(Ly, Lz) = 3000 mm
; ;;
Distance from shear ctr to centroid along major axis; y0 = ;0.0; mm
Distance from shear ctr to centroid along minor axis; z0 = 0.0 mm
i0 = (iy2 + iz2 + y02 + z02) = 174.8 mm
T = 1 - (y0 / i0)2 = 1.000
Elastic critical torsional buckling force; Ncr,T = 1 / i02  (G  It + 2  E  Iw / Lcr_T2) = 6302 kN
Elastic critical torsional-flexural buckling force; Ncr,TF = Ncr,y/(2T)[1+Ncr,T/Ncr,y-[(1-Ncr,T/Ncr,y)2 +
4(y0/i0)2Ncr,T/Ncr,y]]
Ncr,TF = 6302 kN
Non-dimensional slenderness; T = (A  fy / min(Ncr,T, Ncr,TF)) = 0.644
Buckling curve (Table 6.2); b
Imperfection factor (Table 6.1); T = 0.34
Parameter ; T = 0.5  [1 + T  (T - 0.2) +T2] = 0.783
Reduction factor; T = min(1.0, 1 / [T + (T2 -T2)]) = 0.814
Design buckling resistance; Nb,T,Rd = T  A  fy  / M1 = 2127.7 kN
NEd / Nb,T,Rd = 0.658
PASS - The torsional/torsional-flexural buckling resistance exceeds the design axial load
Minimum buckling resistance
Minimum buckling resistance; Nb,Rd = min(Nb,y,Rd, Nb,z,Rd, Nb,T,Rd) = 1799.8 kN
NEd / Nb,Rd = 0.778
PASS - The axial load buckling resistance exceeds the design axial load