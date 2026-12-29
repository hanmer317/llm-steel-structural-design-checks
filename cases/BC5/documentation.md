> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# BC5 Column with minor-axis restraint at mid-height

## Problem statement

A 203 x 203 x 52 UKC in S355 is 6.0 m long and pinned at both ends. A restraint at mid-height prevents minor-axis displacement and twist. The member carries a design axial compression of NEd = 600 kN with top end moments of My,Ed = 40 kNm and Mz,Ed = 12 kNm, both reducing linearly to zero at the bottom. Over the upper 3.0 m segment, the moments vary from their maximum values at the top to half those values at mid-height. Verify the member under the combined actions.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Beam-columns
BC5  Column with minor-axis restraint at mid-height
Problem statement
A 203 x 203 x 52 UKC in S355 is 6.0 m long and pinned at both ends. A restraint at mid-height
prevents minor-axis and torsional displacement. The member carries NEd = 600 kN with top end
moments My,Ed = 40 kNm and Mz,Ed = 12 kNm (zero at the bottom). Verify the member; the critical
segment for minor-axis and lateral-torsional buckling is the upper 3.0 m, in which the moments vary
from their maximum to half that value.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C013, C014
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
Section type; UC 203x203x52 (British Steel Section Range 2022 (BS4-1))
Steel grade - EN 10025-2:2004; S355
Nominal thickness of element; tnom = max(tf, tw) = 12.5 mm
Nominal yield strength; fy = 355 N/mm2
Nominal ultimate tensile strength; fu = 470 N/mm2
Modulus of elasticity; E = 210000 N/mm2
Analysis results
Design bending moment - Major axis; My,Ed = 40 kNm
Design bending moment - Minor axis; Mz,Ed = 12 kNm
Design shear force - Major axis; Vy,Ed = 2 kN
Design shear force - Minor axis; Vz,Ed = 6.7 kN
Design axial compression force; NEd = 600 kN
Restraint spacing
Major axis lateral restraint; Ly = 6000 mm
Minor axis lateral restraint; Lz = 3000 mm
Torsional restraint; LT = 3000 mm
Classification of cross sections - Section 5.5
 = [235 N/mm2 / fy] = 0.81

[PDF PAGE 3]
Internal compression parts subject to bending and compression - Table 5.2 (sheet 1 of 3)
Width of section; c = d = 155.8 mm
 = min([h / 2 + NEd / (2  tw  fy) - (tf + r)] / c, 1) = 1.000
c / tw = 19.7 = 24.2   <= 396   / (13   - 1); Class 1
Outstand flanges - Table 5.2 (sheet 2 of 3)
Width of section; c = (b - tw - 2  r) / 2 = 85.5 mm
c / tf = 6.8 = 8.4   <= 9  ; Class 1
Section is class 1
Check compression - Section 6.2.4
Design compression force; NEd = 600 kN
Design resistance of section - eq 6.10; Nc,Rd = A  fy / M0 = 2370.5 kN
NEd / Nc,Rd = 0.253
PASS - Design compression resistance exceeds design compression
Slenderness ratio for y-y axis flexural buckling - Section 6.3.1.3
Critical buckling length; Lcr,y = Ly_s1 = 6000 mm
Critical buckling force; Ncr,y = 2  E  Iy / Lcr,y2 = 3049 kN
Slenderness ratio for buckling - eq 6.50; y = (A  fy / Ncr,y) = 0.882
Check y-y axis flexural buckling resistance - Section 6.3.1.1
Buckling curve - Table 6.2; b
Imperfection factor - Table 6.1; y = 0.34
Buckling reduction determination factor; y = 0.5  (1 + y  (y - 0.2) + y2) = 1.005
Buckling reduction factor - eq 6.49; y = min(1 / (y + (y2 - y2)), 1) = 0.673
Design buckling resistance - eq 6.47; Nb,y,Rd = y  A  fy / M1 = 1595.1 kN
NEd / Nb,y,Rd = 0.376
PASS - Design buckling resistance exceeds design compression
Slenderness ratio for z-z axis flexural buckling - Section 6.3.1.3
Critical buckling length; Lcr,z = Lz_s1 = 3000 mm
Critical buckling force; Ncr,z = 2  E  Iz / Lcr,z2 = 4094.5 kN
Slenderness ratio for buckling - eq 6.50; z = (A  fy / Ncr,z) = 0.761
Check z-z axis flexural buckling resistance - Section 6.3.1.1
Buckling curve - Table 6.2; c
Imperfection factor - Table 6.1; z = 0.49
Buckling reduction determination factor; z = 0.5  (1 + z  (z - 0.2) + z2) = 0.927
Buckling reduction factor - eq 6.49; z = min(1 / (z + (z2 - z2)), 1) = 0.687
Design buckling resistance - eq 6.47; Nb,z,Rd = z  A  fy / M1 = 1627.8 kN
NEd / Nb,z,Rd = 0.369
PASS - Design buckling resistance exceeds design compression
Check torsional and torsional-flexural buckling - Section 6.3.1.4
Torsional buckling length; Lcr,T = LT_s1 = 3000 mm
Distance from shear centre to centroid in y axis; y0 = 0.0 mm
Distance from shear centre to centroid in z axis; z0 = 0.0 mm
Radius of gyration; i0 = (iy2 + iz2) = 102.9 mm
Elastic critical torsional buckling force; Ncr,T = (G  It +  2  E  Iw / Lcr,T2) / i02 = 6156.1 kN

[PDF PAGE 4]
Torsion factor; T = 1 - (y0 / i0)2 = 1
Elastic critical torsional-flexural buckling force; Ncr,TF = 3049 kN
Elastic critical buckling force; Ncr = min(Ncr,T, Ncr,TF) = 3049 kN
Slenderness ratio for torsional buckling - eq 6.52; T = (A  fy / Ncr) = 0.882
Design resistance for torsional and torsional-flexural buckling - Section 6.3.1.1
Buckling curve - Table 6.2; c
Imperfection factor - Table 6.1; T = 0.49
Buckling reduction determination factor; T = 0.5  (1 + T  (T - 0.2) + T2) = 1.056
Buckling reduction factor - eq 6.49; T = min(1 / (T + (T2 - T2)), 1) = 0.611
Design buckling resistance - eq 6.47; Nb,T,Rd = T  A  fy / M1 = 1448.6 kN
NEd / Nb,T,Rd = 0.414
PASS - Design buckling resistance exceeds design compression
Check shear - Section 6.2.6
Height of web; hw = h - 2  tf = 181.2 mm;  = 1.000
hw / tw = 22.9 = 28.2   /  < 72   / 
Shear buckling resistance can be ignored
Design shear force; Vy,Ed = 2 kN
Shear area - cl 6.2.6(3); Av = max(A - 2  b  tf + (tw + 2  r)  tf,   hw  tw) = 1986
mm2
Design shear resistance - cl 6.2.6(2); Vc,y,Rd = Vpl,y,Rd = Av  (fy / (3)) / M0 = 407.1 kN
Vy,Ed / Vc,y,Rd = 0.005
PASS - Design shear resistance exceeds design shear force
Design shear force; Vz,Ed = 6.7 kN
Shear area - cl 6.2.6(3); Av = 2  b  tf - (tw + 2  r)  tf = 4691 mm2
Design shear resistance - cl 6.2.6(2); Vc,z,Rd = Vpl,z,Rd = Av  (fy / (3)) / M0 = 961.5 kN
Vz,Ed / Vc,z,Rd = 0.007
PASS - Design shear resistance exceeds design shear force
Check bending moment - Section 6.2.5
Design bending moment; My,Ed = 40 kNm
Design bending resistance moment - eq 6.13; Mc,y,Rd = Mpl,y,Rd = Wpl.y  fy / M0 = 202.9 kNm
My,Ed / Mc,y,Rd = 0.197
PASS - Design bending resistance moment exceeds design bending moment
Slenderness ratio for lateral torsional buckling
Correction factor - User defined; kc = 0.858
C1 = 1 / kc2 = 1.358
Poissons ratio;  = 0.3
Shear modulus; G = E / [2  (1 + )] = 80769 N/mm2
Unrestrained effective length; L = 1.0  Lz_s1 = 3000 mm
Elastic critical buckling moment; Mcr = C1  2  E  Iz / L2  (Iw / Iz + L2  G  It / (2  E  Iz))
= 701.9 kNm
Slenderness ratio for lateral torsional buckling; LT = (Wpl.y  fy / Mcr) = 0.538
Limiting slenderness ratio; LT,0 = 0.4
     LT >
     LT,0 - Lateral torsional buckling cannot be ignored

[PDF PAGE 5]
Check buckling resistance - Section 6.3.2.1
Buckling curve - Table 6.5; b
Imperfection factor - Table 6.3; LT = 0.34
Correction factor for rolled sections;  = 0.75
LTB reduction determination factor; LT = 0.5  (1 + LT  (LT - LT,0) +   LT2) = 0.632
LTB reduction factor - eq 6.57; LT = min(1 / (LT + (LT2 -   LT2)), 1, 1 / LT2) = 0.944
Modification factor; f = min(1 - 0.5  (1 - kc)  [1 - 2  (LT - 0.8)2], 1) = 0.939
Modified LTB reduction factor - eq 6.58; LT,mod = min(LT / f, 1, 1 / LT2) = 1.000
Design buckling resistance moment - eq 6.55; Mb,y,Rd = LT,mod  Wpl.y  fy / M1 = 202.9 kNm
My,Ed / Mb,y,Rd = 0.197
PASS - Design buckling resistance moment exceeds design bending moment
Check bending moment - Section 6.2.5
Design bending moment; Mz,Ed = 12 kNm
Design bending resistance moment - eq 6.13; Mc,z,Rd = Mpl,z,Rd = Wpl.z  fy / M0 = 93.9 kNm
Mz,Ed / Mc,z,Rd = 0.128
PASS - Design bending resistance moment exceeds design bending moment
Check bending and axial force - Section 6.2.9
Bending and axial force check - eq.6.33 & eq.6.34; Ny,lim = min(0.25  Npl,Rd, 0.5  hw  tw  fy / M0) = 254.1 kN
NEd / Ny,lim = 2.361
Allowance needs to be made for the effect of the axial force on the plastic resistance moment about the
y-y axis
Normal force to plastic resistance force ratio; n = NEd / Npl,Rd = 0.253
a = min((A - 2  b  tf) / A, 0.5) = 0.235
Reduced plastic moment resistance - Eq.6.36; MN,y,Rd = Mpl,y,Rd  min((1 - n) / (1 - 0.5  a), 1) = 171.8 kNm
My,Ed / MN,y,Rd = 0.233
PASS - Reduced bending resistance moment exceeds design bending moment
Bending and axial force check - eq.6.35; Nz,lim = hw  tw  fy / M0 = 508.2 kN
NEd / Nz,lim = 1.181
Allowance needs to be made for the effect of the axial force on the plastic resistance moment about the
z-z axis
Normal force to plastic resistance force ratio; n = NEd / Npl,Rd = 0.253
a = min((A - 2  b  tf) / A, 0.5) = 0.235
Reduced plastic moment resistance - Eq.6.38; MN,z,Rd = Mpl,z,Rd  (1 - ((n - a) / (1 - a))2) = 93.9 kNm
Mz,Ed / MN,z,Rd = 0.128
PASS - Reduced bending resistance moment exceeds design bending moment
N = 2
N = max(5  n, 1) = 1.266
For bi-axial bending - eq.6.41; [My,Ed / MN,y,Rd]N + [Mz,Ed / MN,z,Rd]N = 0.128
PASS - Biaxial bending utilisation is acceptable
Check combined bending and compression - Section 6.3.3
Equivalent uniform moment factors - Table B.3; Cmy = 0.600
Cmz = 0.800
CmLT = 0.800

[PDF PAGE 6]
Interaction factors kij for members susceptible to torsional deformations - Table B.2
Characteristic moment resistance; My,Rk = Wpl.y  fy = 202.9 kNm
Characteristic moment resistance; Mz,Rk = Wpl.z  fy = 93.9 kNm
Characteristic resistance to normal force; NRk = A  fy = 2370.5 kN
Interaction factors; kyy = Cmy  (1 + min(y - 0.2, 0.8)  NEd / (y  NRk / M1)) =
0.754
kzy = 1 - 0.1  min(1,z)  NEd / ((CmLT - 0.25)  z  NRk /
M1) = 0.949
; kzz = Cmz  (1 + min(2 z - 0.6, 1.4)  NEd / (z  NRk / M1))
= 1.072
kyz = 0.6  kzz = 0.643
Interaction formulae - eq 6.61 & eq 6.62; NEd / (y  NRk / M1) + kyy  My,Ed / (LT  My,Rk / M1) + kyz 
Mz,Ed / (Mz,Rk / M1) = 0.616
NEd / (z  NRk / M1) + kzy  My,Ed / (LT  My,Rk / M1) + kzz 
Mz,Ed / (Mz,Rk / M1) = 0.704
PASS - Combined bending and compression checks are satisfied