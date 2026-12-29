> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# BM4 Edge beam under biaxial bending

## Problem statement

A 305 x 305 x 97 UKC in S275 is used as a 5.0 m simply supported edge beam restrained only at its ends. Vertical floor loads give My,Ed = 250 kNm and Vz,Ed = 200 kN. Horizontal wind on the cladding gives Mz,Ed = 45 kNm and Vy,Ed = 36 kN. Both sets of actions arise from uniformly distributed loads. Verify the beam under the stated biaxial loading.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Beams
BM4  Edge beam under biaxial bending
Problem statement
A 305 x 305 x 97 UKC in S275 is used as a 5.0 m simply supported edge beam restrained only at its
ends. Vertical ﬂoor loads give My,Ed = 250 kNm and Vz,Ed = 200 kN; horizontal wind on the cladding
gives Mz,Ed = 45 kNm and Vy,Ed = 36 kN, both from uniformly distributed loads. Verify the section
for shear, biaxial bending and lateral-torsional buckling.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C054, C061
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
Section type; UC 305x305x97 (British Steel Section Range 2022 (BS4-1))
Steel grade - EN 10025-2:2004; S275
Nominal thickness of element; tnom = max(tf, tw) = 15.4 mm
Nominal yield strength; fy = 275 N/mm2
Nominal ultimate tensile strength; fu = 410 N/mm2
Modulus of elasticity; E = 210000 N/mm2
Analysis results
Design bending moment - Major axis; My,Ed = 250 kNm
Design bending moment - Minor axis; Mz,Ed = 45 kNm
Design shear force - Major axis; Vy,Ed = 36 kN
Design shear force - Minor axis; Vz,Ed = 200 kN
Restraint spacing
Major axis lateral restraint; Ly = 5000 mm
Minor axis lateral restraint; Lz = 5000 mm
Torsional restraint; LT = 5000 mm
Classification of cross sections - Section 5.5
 = [235 N/mm2 / fy] = 0.92
Internal compression parts subject to bending - Table 5.2 (sheet 1 of 3)
Width of section; c = d = 237.1 mm

[PDF PAGE 3]
c / tw = 23.9 = 25.9   <= 72  ; Class 1
Outstand flanges - Table 5.2 (sheet 2 of 3)
Width of section; c = (b - tw - 2  r) / 2 = 127.7 mm
c / tf = 8.3 = 9   <= 9  ; Class 1
Section is class 1
Check shear - Section 6.2.6
Height of web; hw = h - 2  tf = 277.1 mm;  = 1.000
hw / tw = 28 = 30.3   /  < 72   / 
Shear buckling resistance can be ignored
Design shear force; Vy,Ed = 36 kN
Shear area - cl 6.2.6(3); Av = max(A - 2  b  tf + (tw + 2  r)  tf,   hw  tw) = 3855
mm2
Design shear resistance - cl 6.2.6(2); Vc,y,Rd = Vpl,y,Rd = Av  (fy / (3)) / M0 = 612.1 kN
Vy,Ed / Vc,y,Rd = 0.059
PASS - Design shear resistance exceeds design shear force
Design shear force; Vz,Ed = 200 kN
Shear area - cl 6.2.6(3); Av = 2  b  tf - (tw + 2  r)  tf = 8635 mm2
Design shear resistance - cl 6.2.6(2); Vc,z,Rd = Vpl,z,Rd = Av  (fy / (3)) / M0 = 1371 kN
Vz,Ed / Vc,z,Rd = 0.146
PASS - Design shear resistance exceeds design shear force
Check bending moment - Section 6.2.5
Design bending moment; My,Ed = 250 kNm
Design bending resistance moment - eq 6.13; Mc,y,Rd = Mpl,y,Rd = Wpl.y  fy / M0 = 443.1 kNm
My,Ed / Mc,y,Rd = 0.564
PASS - Design bending resistance moment exceeds design bending moment
Slenderness ratio for lateral torsional buckling
Correction factor - User defined; kc = 0.94
C1 = 1 / kc2 = 1.132
Poissons ratio;  = 0.3
Shear modulus; G = E / [2  (1 + )] = 80769 N/mm2
Unrestrained effective length; L = 1.0  Lz_s1 = 5000 mm
Elastic critical buckling moment; Mcr = C1  2  E  Iz / L2  (Iw / Iz + L2  G  It / (2  E  Iz))
= 1274 kNm
Slenderness ratio for lateral torsional buckling; LT = (Wpl.y  fy / Mcr) = 0.59
Limiting slenderness ratio; LT,0 = 0.4
     LT >
     LT,0 - Lateral torsional buckling cannot be ignored
Check buckling resistance - Section 6.3.2.1
Buckling curve - Table 6.5; b
Imperfection factor - Table 6.3; LT = 0.34
Correction factor for rolled sections;  = 0.75
LTB reduction determination factor; LT = 0.5  (1 + LT  (LT - LT,0) +   LT2) = 0.663
LTB reduction factor - eq 6.57; LT = min(1 / (LT + (LT2 -   LT2)), 1, 1 / LT2) = 0.922
Modification factor; f = min(1 - 0.5  (1 - kc)  [1 - 2  (LT - 0.8)2], 1) = 0.973

[PDF PAGE 4]
Modified LTB reduction factor - eq 6.58; LT,mod = min(LT / f, 1, 1 / LT2) = 0.948
Design buckling resistance moment - eq 6.55; Mb,y,Rd = LT,mod  Wpl.y  fy / M1 = 419.9 kNm
My,Ed / Mb,y,Rd = 0.595
PASS - Design buckling resistance moment exceeds design bending moment
Check bending moment - Section 6.2.5
Design bending moment; Mz,Ed = 45 kNm
Design bending resistance moment - eq 6.13; Mc,z,Rd = Mpl,z,Rd = Wpl.z  fy / M0 = 200.1 kNm
Mz,Ed / Mc,z,Rd = 0.225
PASS - Design bending resistance moment exceeds design bending moment
Check bending and axial force - Section 6.2.9
N = 2
N = 1
For bi-axial bending - eq.6.41; [My,Ed / Mpl,y,Rd]N + [Mz,Ed / Mpl,z,Rd]N = 0.543
PASS - Biaxial bending utilisation is acceptable
Check combined bending and compression - Section 6.3.3
Equivalent uniform moment factors - Table B.3; Cmy = 0.950
Cmz = 0.950
CmLT = 0.950
Interaction factors kij for members susceptible to torsional deformations - Table B.2
Characteristic moment resistance; My,Rk = Wpl.y  fy = 443.1 kNm
Characteristic moment resistance; Mz,Rk = Wpl.z  fy = 200.1 kNm
Characteristic resistance to normal force; NRk = A  fy = 3434.7 kN
Interaction factors; kyy = Cmy = 0.950
kzy = 1 = 1.000
; kzz = Cmz = 0.950
kyz = 0.6  kzz = 0.570
Interaction formulae - eq 6.61 & eq 6.62; kyy  My,Ed / (LT  My,Rk / M1) + kyz  Mz,Ed / (Mz,Rk / M1) = 0.71
kzy  My,Ed / (LT  My,Rk / M1) + kzz  Mz,Ed / (Mz,Rk / M1) =
0.826
PASS - Combined bending and compression checks are satisfied