> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# BM3 Beam with point loads and intermediate restraints

## Problem statement

A 406 x 178 x 60 UKB in S355 spans 8.0 m and supports two secondary beams at the third points. Each secondary beam applies a design point load of 112.5 kN and provides lateral and torsional restraint at its load point. At ULS, My,Ed = 300 kNm, constant between the load points, and the supplied design shear force is Vz,Ed = 112.5 kN. Verify the beam under these actions, including the central segment between the load points.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Beams
BM3  Beam with point loads and intermediate restraints
Problem statement
A 406 x 178 x 60 UKB in S355 spans 8.0 m and supports two secondary beams at the third points;
each applies a design point load of 112.5 kN. The secondary beams provide lateral and torsional
restraint at the load points. At ULS My,Ed = 300 kNm (constant between the load points) and Vz,Ed
= 112.5 kN. Verify the cross-section and the buckling resistance of the critical (central) segment.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C009, C059
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL MEMBER DESIGN (EN1993-1-1:2005)
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009 and the UK
national annex
Tedds calculation version 4.5.08
Partial factors - Section 6.1
Resistance of cross-sections; M0 = 1
Resistance of members to instability; M1 = 1
Resistance of tensile members to fracture; M2 = 1.1
Design section 1
Section details
Section type; UB 406x178x60 (British Steel Section Range 2022 (BS4-1))
Steel grade - EN 10025-2:2004; S355
Nominal thickness of element; tnom = max(tf, tw) = 12.8 mm
Nominal yield strength; fy = 355 N/mm2
Nominal ultimate tensile strength; fu = 470 N/mm2
Modulus of elasticity; E = 210000 N/mm2
Analysis results
Design bending moment - Major axis; My,Ed = 300 kNm
Design shear force - Minor axis; Vz,Ed = 112.5 kN
Restraint spacing
Major axis lateral restraint; Ly = 8000 mm
Minor axis lateral restraint; Lz = 2667 mm
Torsional restraint; LT = 2667 mm
Classification of cross sections - Section 5.5
 = [235 N/mm2 / fy] = 0.81
Internal compression parts subject to bending - Table 5.2 (sheet 1 of 3)
Width of section; c = d = 355.4 mm
c / tw = 45 = 55.3   <= 72  ; Class 1

[PDF PAGE 3]
Outstand flanges - Table 5.2 (sheet 2 of 3)
Width of section; c = (b - tw - 2  r) / 2 = 72.3 mm
c / tf = 5.6 = 6.9   <= 9  ; Class 1
Section is class 1
Check shear - Section 6.2.6
Design shear force; Vz,Ed = 112.5 kN
Shear area - cl 6.2.6(3); Av = 2  b  tf - (tw + 2  r)  tf = 4128 mm2
Design shear resistance - cl 6.2.6(2); Vc,z,Rd = Vpl,z,Rd = Av  (fy / (3)) / M0 = 846.1 kN
Vz,Ed / Vc,z,Rd = 0.133
PASS - Design shear resistance exceeds design shear force
Check bending moment - Section 6.2.5
Design bending moment; My,Ed = 300 kNm
Design bending resistance moment - eq 6.13; Mc,y,Rd = Mpl,y,Rd = Wpl.y  fy / M0 = 429.1 kNm
My,Ed / Mc,y,Rd = 0.699
PASS - Design bending resistance moment exceeds design bending moment
Slenderness ratio for lateral torsional buckling
Correction factor - User defined; kc = 1
C1 = 1 / kc2 = 1
Poissons ratio;  = 0.3
Shear modulus; G = E / [2  (1 + )] = 80769 N/mm2
Unrestrained effective length; L = 1.0  Lz_s1 = 2667 mm
Elastic critical buckling moment; Mcr = C1  2  E  Iz / L2  (Iw / Iz + L2  G  It / (2  E  Iz))
= 758.1 kNm
Slenderness ratio for lateral torsional buckling; LT = (Wpl.y  fy / Mcr) = 0.752
Limiting slenderness ratio; LT,0 = 0.4
     LT >
     LT,0 - Lateral torsional buckling cannot be ignored
Check buckling resistance - Section 6.3.2.1
Buckling curve - Table 6.5; c
Imperfection factor - Table 6.3; LT = 0.49
Correction factor for rolled sections;  = 0.75
LTB reduction determination factor; LT = 0.5  (1 + LT  (LT - LT,0) +   LT2) = 0.799
LTB reduction factor - eq 6.57; LT = min(1 / (LT + (LT2 -   LT2)), 1, 1 / LT2) = 0.793
Modification factor; f = min(1 - 0.5  (1 - kc)  [1 - 2  (LT - 0.8)2], 1) = 1.000
Modified LTB reduction factor - eq 6.58; LT,mod = min(LT / f, 1, 1 / LT2) = 0.793
Design buckling resistance moment - eq 6.55; Mb,y,Rd = LT,mod  Wpl.y  fy / M1 = 340.4 kNm
My,Ed / Mb,y,Rd = 0.881
PASS - Design buckling resistance moment exceeds design bending moment