> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 10; printed pages 103–110; PDF pages 111–118

C012 Documentation

0. Case Information

Case ID: C012

Title: Pinned column with intermediate restraints

Source: SCI P364 – Steel Building Design Worked Examples

Worked Example: 10

Source pages: Printed pp. 103–110; PDF pp. 111–118

1. Problem Definition

1.1 Problem Description

The column shown in Figure 1.1 has a tie at mid-height providing restraint about the z–z axis. Design the column in S275 steel.

Figure 1.1

The design aspects covered in this example are:

Cross section classification.

Cross-sectional resistance: compression.

Buckling resistance: flexural, torsional and torsional-flexural.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

1.2 Extracted Information from Figure

Figure 1.1:

The overall column length is L=6000 mm.

The intermediate tie is positioned at mid-height, 3000 mm from each end of the column.

Equal and opposite axial compression forces N_Ed act towards the column at its upper and lower ends.

Restraint symbols are drawn beside the column, and a tie symbol is shown at mid-height.

The cross-section view shows an I-section with two flanges connected by a central web, with the tie indicated through the section at mid-height.

The y–y axis is vertical and the z–z axis is horizontal in the cross-section view.

1.3 Additional Input Data

Adopt a 305×305×97 UKC in S275 steel. (This information is required to define the fixed section for classification and resistance verification.)

The design compression force at ULS is N_Ed=2850 kN. (This information is required to compare the applied compression force with the cross-sectional and buckling resistances.)

Adopt end restraints that hold the member in position but do not restrain its direction. The mid-height tie restrains position for buckling about the z–z axis, does not restrain direction, and also provides torsional restraint. (This information is required to determine the flexural and torsional buckling lengths.)

2. Reference Solution

2.1 Design Value of Force for Ultimate Limit State

N_Ed=2850 kN

2.2 Section Properties

305×305×97 UKC in S275 steel. From section property tables:

According to Reference: SCI P363,

h=307.9 mm, b=305.3 mm

t_w=9.9 mm, t_f=15.4 mm, r=15.2 mm

d=246.7 mm, i_y=13.4 cm, i_z=7.69 cm

I_T=91.2 cm^(4), I_w=1.56 dm^(6), A=123 cm^(2)

According to Reference: BS EN 1993-1-1, 3.2.6(1),

E=210000 N/mm^(2), G≈81000 N/mm^(2)

For buildings that will be built in the UK, the nominal values of the yield strength f_y and the ultimate strength f_u for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For S275 steel and t<16 mm:

According to Reference: BS EN 10025-2, Table 7,

f_y=R_eH=275 N/mm^(2)

2.3 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/f_y)=sqrt(235/275)=0.92

Outstand of compression flange:

c=(b−t_w−2r)/(2)=(305.3−9.9−2×15.2)/(2)=132.5 mm

c/t_f=132.5/15.4=8.60

Documentation Note: The source substitutes b=305.9 mm and gives c=132.8 mm. These are aligned with the earlier section-property value b=305.3 mm, giving c=132.5 mm and c/t_f=8.60. The flange remains Class 2 and the subsequent resistances are unaffected.

The limiting value for Class 1 is:

c/t_f≤9ε=9×0.92=8.3

The limiting value for Class 2 is:

c/t_f≤10ε=10×0.92=9.2

8.3<8.60<9.2

Documentation Note: The source comparison reads 98.3<8.6<9.2. The extra leading digit is removed, consistent with the preceding Class 1 limit. The classification is unchanged.

Therefore the flange is Class 2.

Web subject to compression:

c=d=246.7 mm, c/t_w=246.7/9.9=24.9

The limiting value for Class 1 is:

c/t_w≤33ε=33×0.92=30.4

24.9<30.4

Therefore the web is Class 1 under compression. Therefore the cross section is Class 2 under compression.

2.4 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15,

γ_M0=1.0, γ_M1=1.0

2.5 Cross-sectional Resistance

2.5.1 Compression Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.4(1), Equation (6.9),

N_Ed/N_c,Rd≤1.0

The design resistance of the cross section for compression is, for Class 1, 2 and 3 cross sections:

According to Reference: BS EN 1993-1-1, 6.2.4(2), Equation (6.10),

N_c,Rd=Af_y/γ_M0

N_c,Rd=(12300×275)/(1.0)×10^(−3)=3383 kN

N_Ed/N_c,Rd=2850/3383=0.84<1.0

Therefore the compression resistance of the cross section is adequate.

2.6 Member Buckling Resistance

2.6.1 Buckling Length

The member is effectively held in position at both ends, but not restrained in direction at either end. The tie provides restraint in position only for buckling about the z–z axis; the member is not restrained in direction by the tie. Torsional restraint is also provided by the tie. Therefore the buckling lengths are:

L_cr,y=L=6000 mm, L_cr,z=L/2=3000 mm

2.6.2 Flexural Buckling Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.3.1.1(1), Equation (6.46),

N_Ed/N_b,Rd≤1.0

The design buckling resistance is determined from, for Class 1, 2 and 3 cross sections:

According to Reference: BS EN 1993-1-1, 6.3.1.1(3), Equation (6.47),

N_b,Rd=χAf_y/γ_M1

χ is the reduction factor for the buckling curve and is determined from:

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Equation (6.49),

χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2)))≤1.0

Φ=0.51+αλ−0.2+λ^(2)

Documentation Note: The source's general expressions for Φ and Φ_T use 0.5+ before the bracket. This is corrected to multiplication by 0.5, consistent with the later substitutions and Equation (6.49). Numerical results are unchanged.

λ is the slenderness for flexural buckling, for Class 1, 2 and 3 cross sections.

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Equation (6.50),

λ=sqrt(Af_y/N_cr)=L_cr/i1/λ_1

λ_1=93.9ε=93.9×0.92=86.39

Slenderness for buckling about the minor axis:

λ_z=3000/76.91/86.39=0.45

Slenderness for buckling about the major axis:

λ_y=6000/1341/86.39=0.52

As both slendernesses are greater than 0.2 and N_Ed/N_c,Rd>0.04, the effects of flexural buckling need to be considered.

According to Reference: BS EN 1993-1-1, 6.3.1.2(4),

The appropriate buckling curve depends on h/b:

According to Reference: BS EN 1993-1-1, Table 6.2,

h/b=307.9/305.3=1.01<1.2, t_f=15.4 mm<100 mm

For S275 steel, use curve ‘c’ about the z–z axis and curve ‘b’ about the y–y axis.

According to Reference: BS EN 1993-1-1, Table 6.1,

α_z=0.49, α_y=0.34

Minor axis:

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Equation (6.49),

Φ_z=0.51+α_zλ_z−0.2+λ_z^(2)

Φ_z=0.51+0.490.45−0.2+0.45^(2)=0.66

Documentation Note: The source's symbolic minor-axis expression uses λ_z−0.5. This is corrected to λ_z−0.2, consistent with its numerical substitution and Equation (6.49). Results are unchanged.

χ_z=(1)/(0.66+sqrt(0.66^(2)−0.45^(2)))=0.88<1.0

Therefore, χ_z=0.88.

Major axis:

Φ_y=0.51+α_yλ_y−0.2+λ_y^(2)

Φ_y=0.51+0.340.52−0.2+0.52^(2)=0.69

χ_y=(1)/(0.69+sqrt(0.69^(2)−0.52^(2)))=0.87<1.0

Therefore, χ_y=0.87.

The more onerous effects are for buckling about the y–y axis. The design buckling resistance is:

According to Reference: BS EN 1993-1-1, Equation (6.47),

N_b,Rd=(0.87×12300×275)/(1.0)×10^(−3)=2943 kN

N_Ed/N_b,Rd=2850/2943=0.97<1.0

Therefore the flexural buckling resistance of the section is adequate.

2.6.3 Torsional and Torsional-flexural Buckling Resistance

For open sections, the possibility that the torsional or torsional-flexural buckling resistance may be less than the flexural buckling resistance should be considered.

According to Reference: BS EN 1993-1-1, 6.3.1.4(1),

Doubly symmetrical sections do not suffer from torsional-flexural buckling. Therefore, here only the resistance of the UKC section to torsional buckling needs to be considered, as the section is doubly symmetric.

Thus, verify:

N_Ed/N_b,T,Rd≤1.0

Where N_b,T,Rd is the design resistance to torsional buckling, for Class 1, 2 and 3 cross sections:

According to Reference: BS EN 1993-1-1, based on Equations (6.47) and (6.49),

N_b,T,Rd=χ_TAf_y/γ_M1

χ_T=(1)/(Φ_T+sqrt(Φ_T^(2)−λ_T^(2)))≤1.0

Φ_T=0.51+αλ_T−0.2+λ_T^(2)

λ_T is the slenderness for torsional buckling.

According to Reference: BS EN 1993-1-1, 6.3.1.4(2), Equation (6.52),

λ_T=sqrt(Af_y/N_cr,T)

N_cr,T is the elastic torsional buckling force.

According to Reference: SCI P363, Section 6.1(ii),

N_cr,T=(1)/(i_o^(2))GI_T+(π^(2)EI_w)/(L^(2))

i_o=sqrt(i_y^(2)+i_z^(2)+y_0^(2))

y_0 is the distance from the shear centre to the centroid of the gross cross section along the y–y axis. For doubly symmetric sections, y_0=0. Therefore:

i_o=sqrt(134^(2)+76.9^(2)+0)=154.50 mm

Documentation Note: The source omits the squares in the general i_o expression and labels 154.50 as mm^(2). The expression and unit are corrected to i_o=sqrt(i_y^(2)+i_z^(2)+y_0^(2)) and mm, consistent with the numerical substitution. The value is unchanged.

N_cr,T=(81000×91.2×10^(4))/(154.5^(2))+(π^(2)×210000×1.56×10^(12))/(154.5^(2)×3000^(2))

N_cr,T≈18.1×10^(6) N

λ_T=sqrt((123×10^(2)×275)/(18.1×10^(6)))=0.43

Documentation Note: The source prints 18.1×10^(3) N for N_cr,T and in the slenderness denominator. The displayed force calculation gives approximately 18.1×10^(6) N, which is also required to obtain the source's λ_T=0.43. Both exponents are corrected; the later resistance values and adequacy conclusion are unchanged.

For torsional buckling, the buckling curve is obtained considering the z–z axis.

According to Reference: BS EN 1993-1-1, 6.3.1.4(3) and Table 6.2,

Documentation Note: The source refers to Table 6.3 and later repeats h=307.6 mm and t_f=17.5 mm. These are corrected to Table 6.2, h=307.9 mm and t_f=15.4 mm, consistent with the earlier section properties and curve-selection calculation. Curve ‘c’ and the results are unchanged.

h/b=307.9/305.3=1.01<1.2, t_f=15.4 mm<100 mm

For S275 steel use buckling curve ‘c’.

According to Reference: BS EN 1993-1-1, Table 6.1,

α=0.49

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Equation (6.49),

Φ_T=0.51+0.490.43−0.2+0.43^(2)=0.65

χ_T=(1)/(0.65+sqrt(0.65^(2)−0.43^(2)))=0.88<1.0

Therefore, χ_T=0.88. The design resistance to torsional buckling is:

According to Reference: BS EN 1993-1-1, based on Equation (6.47),

N_b,T,Rd=(0.88×123×10^(2)×275)/(1.0)×10^(−3)=2977 kN

N_Ed/N_b,T,Rd=2850/2977=0.96<1.0

Therefore the torsional buckling resistance is adequate.

2.7 Blue Book Approach

The design resistances may be obtained from SCI publication P363. Page references in this subsection are to P363 unless otherwise stated. Consider a 305×305×97 UKC in S275 steel.

2.7.1 Design Value of Force for Ultimate Limit State

N_Ed=2850 kN

2.7.2 Cross-section Classification

Under compression the cross section is at least Class 3.

According to Reference: SCI P363, Section 6.2(a) and page C-12,

2.7.3 Cross-sectional Resistance

Compression resistance:

According to Reference: SCI P363, page C-162,

N_c,Rd=3380 kN

N_Ed/N_c,Rd=2850/3380=0.84<1.0

Therefore the compression resistance is adequate.

2.7.4 Member Buckling Resistance

The buckling lengths may be taken as:

L_cr,y=6.0 m, L_cr,z=3.0 m

The flexural buckling resistances are:

According to Reference: SCI P363, page C-12,

N_b,z,Rd=2950 kN L_cr,z=3.0 m

N_b,y,Rd=2970 kN L_cr,y=6.0 m

For a buckling length of 3.0 m, the torsional buckling resistance is:

N_b,T,Rd=2980 kN

The critical buckling verification is:

N_Ed/N_b,z,Rd=2850/2950=0.97<1.0

Therefore the buckling resistance is adequate.

