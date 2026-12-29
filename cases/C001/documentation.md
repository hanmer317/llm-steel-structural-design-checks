> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Stability of Steel Beams and Columns - In accordance with Eurocodes and the UK National Annexes; 1; printed pages 85-87; PDF pages 101-103

C001 Documentation

0. Case Information

Case ID: C001

Title: Beam with end restraint to bottom flange only

Source: SCI P360 - Stability of Steel Beams and Columns

Worked Example: 1

Source pages: Printed pp. 85-87; PDF pp. 101-103

1. Problem Definition

1.1 Problem Description

Calculate the design buckling resistance moment for a beam with end restraint to the bottom flange only, considering the effect of destabilizing load. The beam is subject to a central point load and is supported at either end on masonry walls spaced 7 m apart. Two cases are considered:

Case 1: the load is suspended from the bottom flange of the beam.

Case 2: the load is applied at the level of the top flange of the beam.

Positive connection is made between the beam and the walls by bolting the bottom flange of the beam to a plate fixed on the top of the wall, as illustrated below.

The beam is a 305 x 165 x 46 UKB, grade S275, and the design value of the applied load F_Ed is 55 kN. (An allowance for the self-weight of the beam has been made in this value.)

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The figure confirms that the beam is supported at its end on the top of a masonry wall.

The restraint is provided at the bottom-flange level only; no corresponding top-flange restraint is shown.

Vertical fixing elements are shown at the bottom-flange/support interface, consistent with the positive end-restraint arrangement described in the problem statement.

2. Reference Solution

2.1 Beam Properties

According to Reference: SCI P363 - Steel Building Design: Design Data,

Required beam properties for 305 x 165 x 46 UKB:

Property | Symbol | Value

Overall depth | h | 306.6 mm

Flange width | b | 165.7 mm

Plastic section modulus | W_pl,y | 720 cm³

Minor-axis second moment of area | I_z | 896 cm⁴

Warping constant | I_w | 0.195 dm⁶

Torsion constant | I_T | 22.2 cm⁴

Flange thickness | t_f | 11.8 mm

For material properties,

According to Reference: BS EN 1993-1-1, 3.2.1; UK National Annex to BS EN 1993-1-1, NA.2.4; BS EN 10025-2, Table 7,

t_f=11.8 mm≤16 mm

therefore,

f_y=275 N/mm^(2)

2.2 Design Value of Bending Moment

M_Ed=(F_EdL)/(4)=(55.0×7)/(4)=96.3 kNm

2.3 Case 1 - Load suspended from bottom flange

According to Reference: SCI P360 - Stability of Steel Beams and Columns, Section 3.3,

For a beam with end restraints to the bottom flange only, under a normal (i.e. non-destabilizing) load, the effective length is taken as

kL=L+2h=7000+2×306.6=7610 mm

According to Reference: SCI P360 - Stability of Steel Beams and Columns, Section 2.2.1, Equation (2.13),

On the basis of this effective length, the elastic critical moment of the beam, with C_1=1.35 for a central point load, may be calculated as

M_cr=C_1(π)/(kL)sqrt(EI_zGI_T1+(π^(2)EI_w)/(kL^(2)GI_T))

M_cr=(1.35π)/(7610)sqrt(210000896×10^(4)8100022.2×10^(4)1+(π^(2)2100000.195×10^(12))/(7610^(2)8100022.2×10^(4)))×10^(-6)=121 kNm

Hence, the non-dimensional slenderness is

λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((720×10^(3)×275)/(121×10^(6)))=1.28

and

(h)/(b)=(306.6)/(165.7)=1.85

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.17,

For the case of rolled and equivalent welded sections, for I sections with h/b≤2, use buckling curve ‘b’

α_LT=0.34

For rolled sections,

β=0.75

and

λ_LT,0=0.4

Hence,

According to Reference: BS EN 1993-1-1, 6.3.2.3,

Φ_LT=0.51+α_LTλ_LT-λ_LT,0+βλ_LT^(2)=0.51+0.341.28-0.4+0.751.28^(2)=1.26

and

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)-βλ_LT^(2)))=(1)/(1.26+sqrt(1.26^(2)-0.751.28^(2)))=0.53

According to Reference: BS EN 1993-1-1, 6.3.2.1,

The design buckling resistance moment is therefore given by

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.53×720×10^(3)×275)/(1.0)×10^(-6)=106 kNm

Since this is greater than

M_Ed=96.3 kNm

the beam has sufficient resistance to lateral torsional buckling.

2.4 Case 2 - Load applied to top flange

According to Reference: SCI P360 - Stability of Steel Beams and Columns, Section 3.3,

For this design situation, the load is destabilizing and thus the effective length is increased to

kL=1.2L+2h=1.2×7000+2×306.6=9010 mm

According to Reference: SCI P360 - Stability of Steel Beams and Columns, Section 2.2.1, Equation (2.13),

On the basis of this effective length, the elastic critical moment of the beam, with C_1=1.35 for a central point load, may be calculated as

M_cr=C_1(π)/(kL)sqrt(EI_zGI_T1+(π^(2)EI_w)/(kL^(2)GI_T))

M_cr=(1.35π)/(9010)sqrt(210000896×10^(4)8100022.2×10^(4)1+(π^(2)2100000.195×10^(12))/(9010^(2)8100022.2×10^(4)))×10^(-6)=97.8 kNm

Hence, the non-dimensional slenderness is

λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((720×10^(3)×275)/(97.8×10^(6)))=1.42

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.17,

As for Case 1, use buckling curve ‘b’ (α_LT=0.34), with

β=0.75

and

λ_LT,0=0.4

Hence,

According to Reference: BS EN 1993-1-1, 6.3.2.3,

Φ_LT=0.51+α_LTλ_LT-λ_LT,0+βλ_LT^(2)=0.51+0.341.42-0.4+0.751.42^(2)=1.43

and

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)-βλ_LT^(2)))=(1)/(1.43+sqrt(1.43^(2)-0.751.42^(2)))=0.46

According to Reference: BS EN 1993-1-1, 6.3.2.1,

The design buckling resistance moment is therefore given by

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.46×720×10^(3)×275)/(1.0)×10^(-6)=91.5 kNm

Due to the destabilizing nature of the load, the design buckling resistance moment has reduced from 106 kNm in Case 1 to 91.5 kNm in Case 2. As this value is lower than

M_Ed=96.3 kNm

the section is now inadequate and a larger section must be used.

