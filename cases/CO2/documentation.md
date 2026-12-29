> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CO2 Column with minor-axis restraint at mid-height

## Problem statement

A 254 x 254 x 89 UKC in S275 is 7.0 m long and pinned at both ends. A horizontal tie at mid-height prevents minor-axis displacement but provides no torsional restraint. Verify the column for a design axial compression of NEd = 1800 kN.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Columns
CO2  Column with minor-axis restraint at mid-height
Problem statement
A 254 x 254 x 89 UKC in S275 is 7.0 m long and pinned at both ends. A horizontal tie at mid-height
prevents minor-axis displacement (but provides no torsional restraint). Verify the column for a design
axial compression NEd = 1800 kN.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C012, C015
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL COLUMN DESIGN (EN1993-1-1:2005)
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009 and the UK
national annex
Tedds calculation version 1.1.08
Design summary
Description Unit Provided Required Utilisation Result
Axial compression kN 3057 1800 0.589 PASS
Buckling in compression kN 2204 1800 0.817 PASS
Partial factors - Section 6.1
Resistance of cross-sections; M0 = 1
Resistance of members to instability; M1 = 1
Resistance of cross-sections in tension to fracture; M2 = 1.1
Column details
Column section UC 254x254x89
Steel grade S275
Yield strength fy = 265 N/mm2
Ultimate strength fu = 410 N/mm2
Modulus of elasticity E = 210 kN/mm2
Poisson’s ratio  = 0.3
Shear modulus G = E / [2  (1 + )] = 80.8 kN/mm2
Column geometry
System length for buckling - Major axis Ly = 7000 mm
System length for buckling - Minor axis Lz = 3500 mm
The column is not part of a sway frame in the direction of the minor axis
The column is not part of a sway frame in the direction of the major axis
Column loading
Axial load NEd = 1800 kN (Compression)
Major axis moment at end 1 - Bottom My,Ed1 = 0.0 kNm
Major axis moment at end 2 - Top My,Ed2 = 0.0 kNm
Minor axis moment at end 1 - Bottom Mz,Ed1 = 0.0 kNm
Minor axis moment at end 2 - Top Mz,Ed2 = 0.0 kNm
Major axis shear force Vy,Ed = 0 kN
Minor axis shear force Vz,Ed = 0 kN
Web section classification (Table 5.2)
Coefficient depending on fy;  = (235 N/mm2 / fy) = 0.942
Depth between fillets; cw = h - 2  (tf + r) = 185.7 mm
Ratio of c/t; ratiow = cw / tw = 18.03
Length of web taken by axial load; lw = min(NEd / (fy  tw), cw) =185.7 mm
For class 1 & 2 proportion in compression;  = (cw/2 + lw/2) / cw = 1.000
Limit for class 1 web; Limit1w = (396  ) / (13   - 1) = ;31.08
The web is class 1

[PDF PAGE 3]
Flange section classification (Table 5.2)
Outstand length; cf = (b - tw) / 2 - r = ;103.0; mm
Ratio of c/t; ratiof = cf / tf = 5.95
Limit for class 1 flange; Limit1f = 9   = 8.48
Limit for class 2 flange; Limit2f = 10   = 9.42
Limit for class 3 flange; Limit3f = 14   = 13.18
The flange is class 1
Overall section classification
The section is class 1
Resistance of cross section (cl. 6.2)
Compression (cl. 6.2.4)
Design force; NEd = 1800 kN
Design resistance; Nc,Rd = Npl,Rd = A  fy / M0 = 3057 kN
NEd / Nc,Rd = 0.589
PASS - The compression design resistance exceeds the design force
Buckling resistance (cl. 6.3)
Yield strength for buckling resistance; fy = 265 N/mm2
Flexural buckling - Major axis
Elastic critical buckling force; Ncr,y = 2  E  Iy / Lcr_y2 = 6135 kN
Non-dimensional slenderness; y = (A  fy / Ncr,y) = 0.706
Buckling curve (Table 6.2); b
Imperfection factor (Table 6.1); y = 0.34
Parameter ; y = 0.5  [1 + y  (y - 0.2) +y2] = 0.835
Reduction factor; y = min(1.0, 1 / [y + (y2 -y2)]) = 0.780
Design buckling resistance; Nb,y,Rd = y  A  fy  / M1 = 2385.6 kN
NEd / Nb,y,Rd = 0.755
PASS - The flexural buckling resistance exceeds the design axial load
Flexural buckling - Minor axis
Elastic critical buckling force; Ncr,z = 2  E  Iz / Lcr_z2 = 8223 kN
Non-dimensional slenderness; z = (A  fy / Ncr,z) = 0.610
Buckling curve (Table 6.2); c
Imperfection factor (Table 6.1); z = 0.49
Parameter ; z = 0.5  [1 + z  (z - 0.2) +z2] = 0.786
Reduction factor; z = min(1.0, 1 / [z + (z2 -z2)]) = 0.780
Design buckling resistance; Nb,z,Rd = z  A  fy  / M1 = 2383.3 kN
NEd / Nb,z,Rd = 0.755
PASS - The flexural buckling resistance exceeds the design axial load
Torsional and torsional-flexural buckling (cl. 6.3.1.4)
Torsional buckling length factor; KT = 1.00
Effective buckling length; Lcr_T = KT  max(Ly, Lz) = 7000 mm
; ;;
Distance from shear ctr to centroid along major axis; y0 = ;0.0; mm

[PDF PAGE 4]
Distance from shear ctr to centroid along minor axis; z0 = 0.0 mm
i0 = (iy2 + iz2 + y02 + z02) = 129.6 mm
T = 1 - (y0 / i0)2 = 1.000
Elastic critical torsional buckling force; Ncr,T = 1 / i02  (G  It + 2  E  Iw / Lcr_T2) = 7276 kN
Elastic critical torsional-flexural buckling force; Ncr,TF = Ncr,y/(2T)[1+Ncr,T/Ncr,y-[(1-Ncr,T/Ncr,y)2 +
4(y0/i0)2Ncr,T/Ncr,y]]
Ncr,TF = 6135 kN
Non-dimensional slenderness; T = (A  fy / min(Ncr,T, Ncr,TF)) = 0.706
Buckling curve (Table 6.2); c
Imperfection factor (Table 6.1); T = 0.49
Parameter ; T = 0.5  [1 + T  (T - 0.2) +T2] = 0.873
Reduction factor; T = min(1.0, 1 / [T + (T2 -T2)]) = 0.721
Design buckling resistance; Nb,T,Rd = T  A  fy  / M1 = 2204.2 kN
NEd / Nb,T,Rd = 0.817
PASS - The torsional/torsional-flexural buckling resistance exceeds the design axial load
Minimum buckling resistance
Minimum buckling resistance; Nb,Rd = min(Nb,y,Rd, Nb,z,Rd, Nb,T,Rd) = 2204.2 kN
NEd / Nb,Rd = 0.817
PASS - The axial load buckling resistance exceeds the design axial load