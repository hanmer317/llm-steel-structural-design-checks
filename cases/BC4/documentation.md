> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# BC4 RHS under compression and biaxial bending

## Problem statement

A 300 x 200 x 10.0 hot-finished RHS in S355H is 5.0 m long and pinned at both ends. It carries a design axial compression of NEd = 1100 kN with end moments at the top of My,Ed = 120 kNm and Mz,Ed = 40 kNm. Both end moments are zero at the bottom. Verify the member under combined compression and biaxial bending.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Beam-columns
BC4  RHS under compression and biaxial bending
Problem statement
A 300 x 200 x 10.0 hot-ﬁnished RHS in S355H is 5.0 m long and pinned at both ends. It carries NEd
= 1100 kN with end moments at the top only: My,Ed = 120 kNm and Mz,Ed = 40 kNm (zero at the
bottom). Verify the member for combined compression and biaxial bending.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C050, C101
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
Section type; RHS 300x200x10.0 (Tata Steel Celsius (Gr355 Gr420
Gr460))
Steel grade - EN 10210-1:2006; S355H
Nominal thickness of element; tnom = t = 10 mm
Nominal yield strength; fy = 355 N/mm2
Nominal ultimate tensile strength; fu = 470 N/mm2
Modulus of elasticity; E = 210000 N/mm2
Analysis results
Design bending moment - Major axis; My,Ed = 120 kNm
Design bending moment - Minor axis; Mz,Ed = 40 kNm
Design shear force - Major axis; Vy,Ed = 8 kN
Design shear force - Minor axis; Vz,Ed = 24 kN
Design axial compression force; NEd = 1100 kN
Restraint spacing
Major axis lateral restraint; Ly = 5000 mm
Minor axis lateral restraint; Lz = 5000 mm
Torsional restraint; LT = 5000 mm
Classification of cross sections - Section 5.5
 = [235 N/mm2 / fy] = 0.81

[PDF PAGE 3]
Internal compression parts subject to bending and compression - Table 5.2 (sheet 1 of 3)
Width of section; c = h - 3  t = 270 mm
 = min([h / 2 + NEd / (2  2  t  fy) - 3  t / 2] / c, 1) = 0.787
c / t = 27 = 33.2   <= 396   / (13   - 1); Class 1
Internal compression parts subject to compression - Table 5.2 (sheet 1 of 3)
Width of section; c = b - 3  t = 170 mm
c / t = 17 = 20.9   <= 33  ; Class 1
Section is class 1
Check compression - Section 6.2.4
Design compression force; NEd = 1100 kN
Design resistance of section - eq 6.10; Nc,Rd = A  fy / M0 = 3369.9 kN
NEd / Nc,Rd = 0.326
PASS - Design compression resistance exceeds design compression
Slenderness ratio for y-y axis flexural buckling - Section 6.3.1.3
Critical buckling length; Lcr,y = Ly_s1 = 5000 mm
Critical buckling force; Ncr,y = 2  E  Iy / Lcr,y2 = 9798.9 kN
Slenderness ratio for buckling - eq 6.50; y = (A  fy / Ncr,y) = 0.586
Check y-y axis flexural buckling resistance - Section 6.3.1.1
Buckling curve - Table 6.2; a
Imperfection factor - Table 6.1; y = 0.21
Buckling reduction determination factor; y = 0.5  (1 + y  (y - 0.2) + y2) = 0.713
Buckling reduction factor - eq 6.49; y = min(1 / (y + (y2 - y2)), 1) = 0.895
Design buckling resistance - eq 6.47; Nb,y,Rd = y  A  fy / M1 = 3016.3 kN
NEd / Nb,y,Rd = 0.365
PASS - Design buckling resistance exceeds design compression
Slenderness ratio for z-z axis flexural buckling - Section 6.3.1.3
Critical buckling length; Lcr,z = Lz_s1 = 5000 mm
Critical buckling force; Ncr,z = 2  E  Iz / Lcr,z2 = 5204.4 kN
Slenderness ratio for buckling - eq 6.50; z = (A  fy / Ncr,z) = 0.805
Check z-z axis flexural buckling resistance - Section 6.3.1.1
Buckling curve - Table 6.2; a
Imperfection factor - Table 6.1; z = 0.21
Buckling reduction determination factor; z = 0.5  (1 + z  (z - 0.2) + z2) = 0.887
Buckling reduction factor - eq 6.49; z = min(1 / (z + (z2 - z2)), 1) = 0.793
Design buckling resistance - eq 6.47; Nb,z,Rd = z  A  fy / M1 = 2672.4 kN
NEd / Nb,z,Rd = 0.412
PASS - Design buckling resistance exceeds design compression
Check shear - Section 6.2.6
Height of web; hw = h - 2  t = 280 mm;  = 1.000
hw / t = 28 = 34.4   /  < 72   / 
Shear buckling resistance can be ignored
Design shear force; Vy,Ed = 8 kN
Shear area - cl 6.2.6(3); Av = A  h / (b + h) = 5696 mm2

[PDF PAGE 4]
Design shear resistance - cl 6.2.6(2); Vc,y,Rd = Vpl,y,Rd = Av  (fy / (3)) / M0 = 1167.4 kN
Vy,Ed / Vc,y,Rd = 0.007
PASS - Design shear resistance exceeds design shear force
Height of web; bw = b - 2  t = 180 mm;  = 1.000
bw / t = 18 = 22.1   /  < 72   / 
Shear buckling resistance can be ignored
Design shear force; Vz,Ed = 24 kN
Shear area - cl 6.2.6(3); Av = A  b / (b + h) = 3797 mm2
Design shear resistance - cl 6.2.6(2); Vc,z,Rd = Vpl,z,Rd = Av  (fy / (3)) / M0 = 778.2 kN
Vz,Ed / Vc,z,Rd = 0.031
PASS - Design shear resistance exceeds design shear force
Check bending moment - Section 6.2.5
Design bending moment; My,Ed = 120 kNm
Design bending resistance moment - eq 6.13; Mc,y,Rd = Mpl,y,Rd = Wpl.y  fy / M0 = 339.2 kNm
My,Ed / Mc,y,Rd = 0.354
PASS - Design bending resistance moment exceeds design bending moment
Check bending moment - Section 6.2.5
Design bending moment; Mz,Ed = 40 kNm
Design bending resistance moment - eq 6.13; Mc,z,Rd = Mpl,z,Rd = Wpl.z  fy / M0 = 255.9 kNm
Mz,Ed / Mc,z,Rd = 0.156
PASS - Design bending resistance moment exceeds design bending moment
Check bending and axial force - Section 6.2.9
Normal force to plastic resistance force ratio; n = NEd / Npl,Rd = 0.326
aw = min((A - 2  b  t) / A, 0.5) = 0.5
Reduced plastic moment resistance - Eq.6.39; MN,y,Rd = Mpl,y,Rd  min((1 - n) / (1 - 0.5  aw), 1) = 304.6 kNm
My,Ed / MN,y,Rd = 0.394
PASS - Reduced bending resistance moment exceeds design bending moment
Normal force to plastic resistance force ratio; n = NEd / Npl,Rd = 0.326
af = min((A - 2  h  t) / A, 0.5) = 0.368
Reduced plastic moment resistance - Eq.6.40; MN,z,Rd = Mpl,z,Rd  min((1 - n) / (1 - 0.5  af), 1) = 211.2 kNm
Mz,Ed / MN,z,Rd = 0.189
PASS - Reduced bending resistance moment exceeds design bending moment
N = min(1.66 / (1 - 1.13  n2), 6) = 1.887
N = min(1.66 / (1 - 1.13  n2), 6) = 1.887
For bi-axial bending - eq.6.41; [My,Ed / MN,y,Rd]N + [Mz,Ed / MN,z,Rd]N = 0.216
PASS - Biaxial bending utilisation is acceptable
Check combined bending and compression - Section 6.3.3
Equivalent uniform moment factors - Table B.3; Cmy = 0.600
Cmz = 0.600
CmLT = 0.600
Interaction factors kij for members not susceptible to torsional deformations - Table B.1
Characteristic moment resistance; My,Rk = Wpl.y  fy = 339.2 kNm
Characteristic moment resistance; Mz,Rk = Wpl.z  fy = 255.9 kNm
Characteristic resistance to normal force; NRk = A  fy = 3369.9 kN

[PDF PAGE 5]
Interaction factors; kyy = Cmy  (1 + min(y - 0.2, 0.8)  NEd / (y  NRk / M1)) =
0.685
kzy = 0.6  kyy = 0.411
; kzz = Cmz  (1 + min(z - 0.2, 0.8)  NEd / (z  NRk / M1)) =
0.749
kyz = 0.6  kzz = 0.450
; LT = 1.000
Interaction formulae - eq 6.61 & eq 6.62; NEd / (y  NRk / M1) + kyy  My,Ed / (LT  My,Rk / M1) + kyz 
Mz,Ed / (Mz,Rk / M1) = 0.677
NEd / (z  NRk / M1) + kzy  My,Ed / (LT  My,Rk / M1) + kzz 
Mz,Ed / (Mz,Rk / M1) = 0.674
PASS - Combined bending and compression checks are satisfied