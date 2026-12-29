> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# BM1 Simply supported beam with restrained compression ﬂange

## Problem statement

A 457 x 191 x 67 UKB in S275 spans 7.2 m between simple supports and carries a uniformly distributed design load. The compression (top) flange is laterally restrained by the floor deck at 600 mm centres. At ULS, the supplied design bending moment at mid-span is My,Ed = 330 kNm and the design shear force at the supports is Vz,Ed = 185 kN. Verify the beam under these design actions.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Beams
BM1  Simply supported beam with restrained compression ﬂange
Problem statement
A 457 x 191 x 67 UKB in S275 spans 7.2 m between simple supports and carries a uniformly
distributed design load. The compression (top) ﬂange is laterally restrained by the ﬂoor deck at 600
mm centres. At ULS the design bending moment at mid-span is My,Ed = 330 kNm and the design
shear force at the supports is Vz,Ed = 185 kN. Classify the section and verify the shear, bending and
lateral-torsional buckling resistances.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C005, C008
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
Section type; UB 457x191x67 (British Steel Section Range 2022 (BS4-1))
Steel grade - EN 10025-2:2004; S275
Nominal thickness of element; tnom = max(tf, tw) = 12.7 mm
Nominal yield strength; fy = 275 N/mm2
Nominal ultimate tensile strength; fu = 410 N/mm2
Modulus of elasticity; E = 210000 N/mm2
Analysis results
Design bending moment - Major axis; My,Ed = 330 kNm
Design shear force - Minor axis; Vz,Ed = 185 kN
Restraint spacing
Major axis lateral restraint; Ly = 7200 mm
Minor axis lateral restraint; Lz = 600 mm
Torsional restraint; LT = 600 mm
Classification of cross sections - Section 5.5
 = [235 N/mm2 / fy] = 0.92
Internal compression parts subject to bending - Table 5.2 (sheet 1 of 3)
Width of section; c = d = 402.6 mm
c / tw = 47.4 = 51.2   <= 72  ; Class 1

[PDF PAGE 3]
Outstand flanges - Table 5.2 (sheet 2 of 3)
Width of section; c = (b - tw - 2  r) / 2 = 78 mm
c / tf = 6.1 = 6.6   <= 9  ; Class 1
Section is class 1
Check shear - Section 6.2.6
Design shear force; Vz,Ed = 185 kN
Shear area - cl 6.2.6(3); Av = 2  b  tf - (tw + 2  r)  tf = 4393 mm2
Design shear resistance - cl 6.2.6(2); Vc,z,Rd = Vpl,z,Rd = Av  (fy / (3)) / M0 = 697.5 kN
Vz,Ed / Vc,z,Rd = 0.265
PASS - Design shear resistance exceeds design shear force
Check bending moment - Section 6.2.5
Design bending moment; My,Ed = 330 kNm
Design bending resistance moment - eq 6.13; Mc,y,Rd = Mpl,y,Rd = Wpl.y  fy / M0 = 407.4 kNm
My,Ed / Mc,y,Rd = 0.81
PASS - Design bending resistance moment exceeds design bending moment
Slenderness ratio for lateral torsional buckling
Correction factor - User defined; kc = 1
C1 = 1 / kc2 = 1
Poissons ratio;  = 0.3
Shear modulus; G = E / [2  (1 + )] = 80769 N/mm2
Unrestrained effective length; L = 1.0  Lz_s1 = 600 mm
Elastic critical buckling moment; Mcr = C1  2  E  Iz / L2  (Iw / Iz + L2  G  It / (2  E  Iz))
= 18497.3 kNm
Slenderness ratio for lateral torsional buckling; LT = (Wpl.y  fy / Mcr) = 0.148
Limiting slenderness ratio; LT,0 = 0.4
     LT <
     LT,0 - Lateral torsional buckling can be ignored