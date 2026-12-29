> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CO4 Hot-ﬁnished RHS column

## Problem statement

A 250 x 150 x 10.0 hot-finished RHS in S355H is 6.0 m long and pin-ended about both axes. Verify the column for a design axial compression of NEd = 1150 kN.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Columns
CO4  Hot-ﬁnished RHS column
Problem statement
A 250 x 150 x 10.0 hot-ﬁnished RHS in S355H is 6.0 m long and pin-ended about both axes. Verify
the column for a design axial compression NEd = 1150 kN.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C047, C052
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL COLUMN DESIGN (EN1993-1-1:2005)
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009 and the UK
national annex
Tedds calculation version 1.1.08
Design summary
Description Unit Provided Required Utilisation Result
Axial compression kN 2660 1150 0.432 PASS
Buckling in compression kN 1259 1150 0.914 PASS
Partial factors - Section 6.1
Resistance of cross-sections; M0 = 1
Resistance of members to instability; M1 = 1
Resistance of cross-sections in tension to fracture; M2 = 1.1
Column details
Column section RHS 250x150x10.0
Steel grade S355H
Yield strength fy = 355 N/mm2
Ultimate strength fu = 470 N/mm2
Modulus of elasticity E = 210 kN/mm2
Poisson’s ratio  = 0.3
Shear modulus G = E / [2  (1 + )] = 80.8 kN/mm2
Column geometry
System length for buckling - Major axis Ly = 6000 mm
System length for buckling - Minor axis Lz = 6000 mm
The column is not part of a sway frame in the direction of the minor axis
The column is not part of a sway frame in the direction of the major axis
Column loading
Axial load NEd = 1150 kN (Compression)
Major axis moment at end 1 - Bottom My,Ed1 = 0.0 kNm
Major axis moment at end 2 - Top My,Ed2 = 0.0 kNm
Minor axis moment at end 1 - Bottom Mz,Ed1 = 0.0 kNm
Minor axis moment at end 2 - Top Mz,Ed2 = 0.0 kNm
Major axis shear force Vy,Ed = 0 kN
Minor axis shear force Vz,Ed = 0 kN
Web section classification (Table 5.2)
Coefficient depending on fy;  = (235 N/mm2 / fy) = 0.814
Depth between fillets; cw = h - 3  t = 220.0 mm
Ratio of c/t; ratiow = cw / t = 22.00
Length of web taken by axial load; lw = min(NEd / (2  fy  t), cw) =162.0 mm
For class 1 & 2 proportion in compression;  = (cw/2 + lw/2) / cw = 0.868
Limit for class 1 web; Limit1w = (396  ) / (13   - 1) = ;31.32
The web is class 1

[PDF PAGE 3]
Flange section classification (Table 5.2)
Depth between fillets; cf = b - 3  t = 120.0 mm
Ratio of c/t; ratiof = cf / t = 12.00
Limit for class 1 flange; Limit1f = 33   = 26.85
Limit for class 2 flange; Limit2f = 38   = 30.92
Limit for class 3 flange; Limit3f = 42   = 34.17
The flange is class 1
Overall section classification
The section is class 1
Resistance of cross section (cl. 6.2)
Compression (cl. 6.2.4)
Design force; NEd = 1150 kN
Design resistance; Nc,Rd = Npl,Rd = A  fy / M0 = 2660 kN
NEd / Nc,Rd = 0.432
PASS - The compression design resistance exceeds the design force
Buckling resistance (cl. 6.3)
Yield strength for buckling resistance; fy = 355 N/mm2
Flexural buckling - Major axis
Elastic critical buckling force; Ncr,y = 2  E  Iy / Lcr_y2 = 3554 kN
Non-dimensional slenderness; y = (A  fy / Ncr,y) = 0.865
Buckling curve (Table 6.2); a
Imperfection factor (Table 6.1); y = 0.21
Parameter ; y = 0.5  [1 + y  (y - 0.2) +y2] = 0.944
Reduction factor; y = min(1.0, 1 / [y + (y2 -y2)]) = 0.756
Design buckling resistance; Nb,y,Rd = y  A  fy  / M1 = 2012.2 kN
NEd / Nb,y,Rd = 0.572
PASS - The flexural buckling resistance exceeds the design axial load
Flexural buckling - Minor axis
Elastic critical buckling force; Ncr,z = 2  E  Iz / Lcr_z2 = 1586 kN
Non-dimensional slenderness; z = (A  fy / Ncr,z) = 1.295
Buckling curve (Table 6.2); a
Imperfection factor (Table 6.1); z = 0.21
Parameter ; z = 0.5  [1 + z  (z - 0.2) +z2] = 1.454
Reduction factor; z = min(1.0, 1 / [z + (z2 -z2)]) = 0.473
Design buckling resistance; Nb,z,Rd = z  A  fy  / M1 = 1258.5 kN
NEd / Nb,z,Rd = 0.914
PASS - The flexural buckling resistance exceeds the design axial load
Minimum buckling resistance
Minimum buckling resistance; Nb,Rd = min(Nb,y,Rd, Nb,z,Rd) = 1258.5 kN
NEd / Nb,Rd = 0.914
PASS - The axial load buckling resistance exceeds the design axial load