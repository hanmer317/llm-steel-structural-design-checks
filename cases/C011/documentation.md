> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 9; printed pages 96–102; PDF pages 104–110

C011 Documentation

0. Case Information

Case ID: C011

Title: Pinned column using a Class 3 section

Source: SCI P364 – Steel Building Design Worked Examples

Worked Example: 9

Source pages: Printed pp. 96–102; PDF pp. 104–110

1. Problem Definition

1.1 Problem Description

The column shown in Figure 1.1 is pin-ended about both axes and has no intermediate restraint. Design the column in S355 steel.

Figure 1.1

The design aspects covered in this example are:

Cross section classification.

Cross-sectional resistance: compression.

Buckling resistance: flexural, torsional and torsional-flexural.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

1.2 Extracted Information from Figure

Figure 1.1:

The column length between its end restraints is L=6000 mm.

Equal and opposite axial compression forces N_Ed act towards the column at its upper and lower ends.

Restraint symbols are drawn beside the column.

The cross-section view shows an I-section with two flanges connected by a central web.

In the cross-section view, the y–y axis passes vertically through the web and the z–z axis passes horizontally through the centre of the section.

1.3 Additional Input Data

Adopt a 356×368×129 UKC in S355 steel. (This information is required to define the fixed section for classification and resistance verification.)

The design compression force at ULS is N_Ed=3500 kN. (This information is required to compare the applied compression force with the cross-sectional and buckling resistances.)

2. Reference Solution

2.1 Design Value of Force for Ultimate Limit State

N_Ed=3500 kN

2.2 Section Properties

356×368×129 UKC in S355 steel. From section property tables:

According to Reference: SCI P363,

h=355.6 mm, b=368.6 mm

t_w=10.4 mm, t_f=17.5 mm, r=15.2 mm

d=290.2 mm, i_y=15.6 cm, i_z=9.43 cm

I_T=153 cm^(4), I_w=4.18 dm^(6), A=164 cm^(2)

According to Reference: BS EN 1993-1-1, 3.2.6(1),

E=210000 N/mm^(2), G≈81000 N/mm^(2)

For buildings that will be built in the UK, the nominal values of the yield strength f_y and the ultimate strength f_u for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For S355 steel and 16<t≤40 mm:

According to Reference: BS EN 10025-2, Table 7,

f_y=R_eH=345 N/mm^(2)

2.3 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/f_y)=sqrt(235/345)=0.83

Outstand of compression flange:

c=(b−t_w−2r)/(2)=(368.6−10.4−2×15.2)/(2)=163.9 mm

c/t_f=163.9/17.5=9.37

The limiting value for Class 2 is:

c/t_f≤10ε=10×0.83=8.30

The limiting value for Class 3 is:

c/t_f≤14ε=14×0.83=11.62

8.30<9.37<11.62

Therefore the flange in compression is Class 3.

Web subject to compression:

c=d=290.2 mm, c/t_w=290.2/10.4=27.90

The limiting value for Class 1 is:

c/t_w≤33ε=33×0.83=27.39

The limiting value for Class 2 is:

c/t_w≤38ε=38×0.83=31.54

Documentation Note: The source labels the web Class 2 limit as c/t_f. This is corrected to c/t_w, consistent with the preceding web calculation. The numerical values and classification are unchanged.

27.39<27.90<31.54

Therefore the web is Class 2 under compression. Therefore the section is Class 3 under compression.

2.4 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15,

γ_M0=1.0, γ_M1=1.0

2.5 Cross-sectional Resistance

2.5.1 Compression Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.4(1), Equation (6.9),

N_Ed/N_c,Rd≤1.0

The design resistance of the cross section for uniform compression is, for Class 1, 2 and 3 cross sections:

According to Reference: BS EN 1993-1-1, 6.2.4(2), Equation (6.10),

N_c,Rd=Af_y/γ_M0

N_c,Rd=(164×10^(2)×345)/(1.0)×10^(−3)=5658 kN

N_Ed/N_c,Rd=3500/5658=0.62<1.0

Therefore the compression resistance of the cross section is adequate.

2.6 Member Buckling Resistance

2.6.1 Buckling Length

As the column is pin ended with no intermediate restraints, the buckling length may be taken as:

L_cr=L=6000 mm

2.6.2 Flexural Buckling Resistance

The resistance to flexural buckling about the minor axis is the critical case in this example. Therefore the flexural buckling resistance is determined for the z–z axis only.

Verify that:

According to Reference: BS EN 1993-1-1, 6.3.1.1(1), Equation (6.46),

N_Ed/N_b,Rd≤1.0

The design buckling resistance is determined from, for Class 1, 2 and 3 cross sections:

According to Reference: BS EN 1993-1-1, 6.3.1.1(3), Equation (6.47),

N_b,Rd=χAf_y/γ_M1

χ is the reduction factor for the buckling curve and is determined from:

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Equation (6.49),

χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2)))≤1.0

Where:

Φ=0.51+αλ−0.2+λ^(2)

Documentation Note: The source's general expressions for Φ and Φ_T use 0.5+ before the bracket. This is corrected to multiplication by 0.5, consistent with the subsequent numerical substitutions and Equation (6.49). The calculated results are unchanged.

λ is the slenderness for flexural buckling, for Class 1, 2 and 3 cross sections.

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Equation (6.50),

λ=sqrt(Af_y/N_cr)=L_cr/i1/λ_1

λ_1=93.9ε=93.9×0.83=77.94

Slenderness for buckling about the minor axis:

λ_z=L_cr/i_z1/λ_1=6000/94.31/77.94=0.82

As λ_z>0.2 and N_Ed/N_c,Rd>0.04, the flexural buckling effects need to be considered.

According to Reference: BS EN 1993-1-1, 6.3.1.2(4),

The appropriate buckling curve depends on h/b:

According to Reference: BS EN 1993-1-1, Table 6.2,

h/b=355.6/368.6=0.96<1.2, t_f=17.5 mm<100 mm

Therefore the buckling curve to consider for the z–z axis is ‘c’.

According to Reference: BS EN 1993-1-1, Table 6.1,

For buckling curve ‘c’ the imperfection factor is α=0.49. Then:

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Equation (6.49),

Φ=0.51+αλ_z−0.2+λ_z^(2)

Φ=0.51+0.490.82−0.2+0.82^(2)=0.99

χ=(1)/(0.99+sqrt(0.99^(2)−0.82^(2)))=0.65

0.65<1.0

Therefore, χ=0.65. The design resistance to flexural buckling is:

According to Reference: BS EN 1993-1-1, Equation (6.47),

N_b,Rd=(0.65×164×10^(2)×345)/(1.0)×10^(−3)=3678 kN

N_Ed/N_b,Rd=3500/3678=0.95<1.0

Therefore the flexural buckling resistance of the section is adequate.

2.6.3 Torsional and Torsional-flexural Buckling Resistances

For open sections the possibility that the torsional or torsional-flexural buckling resistance may be less than the flexural buckling resistance should be considered.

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

According to Reference: SCI P363, page A-15,

N_cr,T=(1)/(i_o^(2))GI_T+(π^(2)EI_w)/(L^(2))

i_o=sqrt(i_y^(2)+i_z^(2)+y_0^(2))

y_0 is the distance from the shear centre to the centroid of the gross cross section along the y–y axis. For doubly symmetric sections, y_0=0. Therefore:

i_o=sqrt(156^(2)+94.3^(2)+0)=182.29 mm

N_cr,T=(81000×153×10^(4))/(182.29^(2))+(π^(2)×210000×4.18×10^(12))/(182.29^(2)×6000^(2))

N_cr,T≈11×10^(6) N

λ_T=sqrt((164×10^(2)×345)/(11×10^(6)))=0.72

For torsional buckling, the buckling curve is obtained considering the z–z axis.

According to Reference: BS EN 1993-1-1, 6.3.1.4(3) and Table 6.2,

Documentation Note: The source refers to Table 6.3 for the torsional buckling curve. This is corrected to Table 6.2, consistent with the source's adjacent table reference and its h/b, flange-thickness and axis selection. Curve ‘c’ and the results are unchanged.

h/b=355.6/368.6=0.96<1.2, t_f=17.5 mm<100 mm

For S355 steel the buckling curve is ‘c’.

According to Reference: BS EN 1993-1-1, Table 6.1,

α=0.49

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Equation (6.49),

Φ_T=0.51+0.490.72−0.2+0.72^(2)=0.89

χ_T=(1)/(0.89+sqrt(0.89^(2)−0.72^(2)))=0.71<1.0

Therefore, χ_T=0.71. The design resistance to torsional buckling is:

According to Reference: BS EN 1993-1-1, based on Equation (6.47),

N_b,T,Rd=(0.71×164×10^(2)×345)/(1.0)×10^(−3)=4017 kN

N_Ed/N_b,T,Rd=3500/4017=0.87<1.0

Therefore the torsional buckling resistance is adequate.

2.7 Blue Book Approach

The design resistances may be obtained from SCI publication P363. Page references in this subsection are to P363 unless otherwise stated. Consider a 356×368×129 UKC in S355 steel.

2.7.1 Design Value of Force for Ultimate Limit State

N_Ed=3500 kN

2.7.2 Cross-section Classification

Under compression the cross section is at least Class 3.

According to Reference: SCI P363, Section 6.2(a) and page D-11,

2.7.3 Cross-sectional Resistance

Compression resistance:

According to Reference: SCI P363, page D-161,

N_c,Rd=N_pl,Rd=5660 kN

N_Ed/N_c,Rd=3500/5660=0.62<1.0

Therefore the compression resistance is adequate.

2.7.4 Member Buckling Resistance

As the column is pin ended with no intermediate restraints, the buckling length about both axes may be taken as:

L_cr=L=6.0 m

For a buckling length of 6.0 m, the flexural buckling resistances are:

According to Reference: SCI P363, page D-11,

N_b,y,Rd=5010 kN, N_b,z,Rd=3670 kN

For a buckling length of 6.0 m, the torsional buckling resistance is:

N_b,T,Rd=4040 kN

The critical buckling verification is:

N_Ed/N_b,z,Rd=3500/3670=0.95<1.0

Therefore the buckling resistance is adequate.

