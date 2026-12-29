> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# BM5 Short transfer beam with high shear

## Problem statement

A 610 x 229 x 125 UKB in S275 spans 3.0 m and carries a single design point load of 1300 kN at 0.75 m from the left support. Lateral and torsional restraint is provided at both supports and at the load point. At ULS, the supplied maximum moment is My,Ed = 731 kNm under the load, and the shear in the short shear span is Vz,Ed = 975 kN. In the longer 2.25 m segment, the bending moment varies linearly from 731 kNm to zero. Verify the beam for the specified loading and restraint arrangement.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Beams
BM5  Short transfer beam with high shear
Problem statement
A 610 x 229 x 125 UKB in S275 spans 3.0 m and carries a single design point load of 1300 kN
applied 0.75 m from the left support. Lateral and torsional restraint is provided at both supports and
at the load point. At ULS the maximum moment is My,Ed = 731 kNm (under the load) and the shear
in the short shear span is Vz,Ed = 975 kN. Check whether the shear is high enough to reduce the
bending resistance, and verify the cross-section and the buckling resistance of the longer (2.25 m)
segment, in which the moment varies linearly from 731 kNm to zero.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C058, C062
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
Section type; UB 610x229x125 (British Steel Section Range 2022 (BS4-
1))
Steel grade - EN 10025-2:2004; S275
Nominal thickness of element; tnom = max(tf, tw) = 19.6 mm
Nominal yield strength; fy = 265 N/mm2
Nominal ultimate tensile strength; fu = 410 N/mm2
Modulus of elasticity; E = 210000 N/mm2
Analysis results
Design bending moment - Major axis; My,Ed = 731 kNm
Design shear force - Minor axis; Vz,Ed = 975 kN
Restraint spacing
Major axis lateral restraint; Ly = 3000 mm
Minor axis lateral restraint; Lz = 2250 mm
Torsional restraint; LT = 2250 mm
Classification of cross sections - Section 5.5
 = [235 N/mm2 / fy] = 0.94
Internal compression parts subject to bending - Table 5.2 (sheet 1 of 3)
Width of section; c = d = 533 mm
c / tw = 44.8 = 47.6   <= 72  ; Class 1

[PDF PAGE 3]
Outstand flanges - Table 5.2 (sheet 2 of 3)
Width of section; c = (b - tw - 2  r) / 2 = 88.6 mm
c / tf = 4.5 = 4.8   <= 9  ; Class 1
Section is class 1
Check shear - Section 6.2.6
Design shear force; Vz,Ed = 975 kN
Shear area - cl 6.2.6(3); Av = 2  b  tf - (tw + 2  r)  tf = 7960 mm2
Design shear resistance - cl 6.2.6(2); Vc,z,Rd = Vpl,z,Rd = Av  (fy / (3)) / M0 = 1217.8 kN
Vz,Ed / Vc,z,Rd = 0.801
PASS - Design shear resistance exceeds design shear force
Shear reduction factor - cl.6.2.8(3); z,v = (2  Vz,Ed / Vpl,z,Rd - 1)2 = 0.362
Check bending moment - Section 6.2.5
Design bending moment; My,Ed = 731 kNm
Design bending resistance moment - eq 6.13; Mc,y,Rd = Mpl,y,Rd = Wpl.y  fy / M0 = 989.4 kNm
My,Ed / Mc,y,Rd = 0.739
PASS - Design bending resistance moment exceeds design bending moment
Slenderness ratio for lateral torsional buckling
Correction factor - User defined; kc = 0.752
C1 = 1 / kc2 = 1.768
Poissons ratio;  = 0.3
Shear modulus; G = E / [2  (1 + )] = 80769 N/mm2
Unrestrained effective length; L = 1.0  Lz_s1 = 2250 mm
Elastic critical buckling moment; Mcr = C1  2  E  Iz / L2  (Iw / Iz + L2  G  It / (2  E  Iz))
= 8837.6 kNm
Slenderness ratio for lateral torsional buckling; LT = (Wpl.y  fy / Mcr) = 0.335
Limiting slenderness ratio; LT,0 = 0.4
     LT <
     LT,0 - Lateral torsional buckling can be ignored