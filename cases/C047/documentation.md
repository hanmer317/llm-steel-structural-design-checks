> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Hollow Sections; 2; printed pages 18–21; PDF pages 26–29

C047 Documentation

0. Case Information

Case ID: C047

Title: Pin-ended column

Source: SCI P374 – Steel Building Design Worked Examples Hollow Sections

Worked Example: 2

Source pages: Printed pp. 18–21; PDF pp. 26–29

1. Problem Definition

1.1 Problem Description

The pin-ended column shown in Figure 1.1 is subject to compression. Verify the adequacy of a hot finished 200×200×6.3 SHS in S355 steel.

Figure 1.1

The design aspects covered in this example are:

Cross section classification.

Cross-sectional resistance to axial compression.

Flexural buckling resistance.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

1.2 Extracted Information from Figure

Figure 1.1:

The column is pin-ended, with a distance of 6 m between its end supports.

Equal and opposite axial compression forces N_Ed act towards the column at its upper and lower ends.

The square hollow cross section has overall width b, overall depth h, wall thickness t, and an internal flat width c as indicated.

The centroidal y–y axis is horizontal and the centroidal z–z axis is vertical in the cross-section view.

1.3 Additional Input Data

The design compression force for the ultimate limit state is N_Ed=920 kN. (This information is required to define the applied force for the cross-sectional and member resistance checks.)

2. Reference Solution

2.1 Design Force for Ultimate Limit State

N_Ed=920 kN

2.2 Section Properties

Hot finished 200×200×6.3 SHS in S355 steel.

According to Reference: SCI P363 – Steel Building Design: Design Data,

h=200 mm, b=200 mm, t=6.3 mm

i=7.89 cm, A=48.40 cm^(2)

For buildings that will be built in the UK the nominal values of the yield strength f_y and the ultimate strength f_u for structural steel should be those obtained from the product standard. Where a range is given the lowest nominal value should be used.

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For S355 steel and t≤16 mm:

According to Reference: BS EN 10210-1, Table A.3,

f_y=R_eH=355 N/mm^(2)

2.3 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt((235)/(f_y))=sqrt((235)/(355))=0.81

Internal compression parts:

c=h−3t=200−3×6.3=181.1 mm

(c)/(t)=(181.1)/(6.3)=28.75

The limiting value for Class 1 is:

(c)/(t)≤33ε=33×0.81=26.73

The limiting value for Class 2 is:

(c)/(t)≤38ε=38×0.81=30.78

26.73<28.75<30.78

Therefore the internal compression parts are Class 2. As b=h only one check is required; therefore the cross section is Class 2.

2.4 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15,

γ_M0=1.0, γ_M1=1.0

2.5 Cross-sectional Resistance

2.5.1 Compression Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.4(1), Equation (6.9),

(N_Ed)/(N_c,Rd)≤1.0

The design resistance of the cross section to compression is:

According to Reference: BS EN 1993-1-1, 6.2.4(2), Equation (6.10),

N_c,Rd=(Af_y)/(γ_M0)

For Class 1, 2 and 3 cross sections.

N_c,Rd=(4840×355)/(1.0)×10^(−3)=1718 kN

(N_Ed)/(N_c,Rd)=(920)/(1718)=0.54<1.0

Therefore the compressive resistance of the SHS cross section is adequate.

2.6 Flexural Buckling Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.3.1.1(1), Equation (6.46),

(N_Ed)/(N_b,Rd)≤1.0

The design buckling resistance is determined from:

According to Reference: BS EN 1993-1-1, 6.3.1.1(3), Equation (6.47),

N_b,Rd=(χAf_y)/(γ_M1)

For Class 1 and 2 cross sections. χ is the reduction factor for the relevant buckling mode and is determined from:

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Equation (6.49),

χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2))), χ≤1.0

Where:

Φ=0.51+αλ−0.2+λ^(2)

For hot finished SHS in S355 steel, use buckling curve ‘a’.

According to Reference: BS EN 1993-1-1, Table 6.2 and Table 6.1,

For buckling curve ‘a’ the imperfection factor is α=0.21.

For flexural buckling the slenderness is determined from:

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Equation (6.50),

λ=sqrt((Af_y)/(N_cr))=(L_cr)/(i)(1)/(λ_1)

For Class 1, 2 and 3 cross sections.

λ_1=93.9ε=93.9×0.81=76.1

The buckling length about both axes is:

L_cr=L=6000 mm

As the cross section is square:

λ_y=λ_z

λ=(6000)/(78.9)(1)/(76.1)=1.00

Φ=0.51+0.211.0−0.2+1.0^(2)=1.08

χ=(1)/(1.08+sqrt(1.08^(2)−1.0^(2)))=0.67

0.67<1.0

Therefore, χ=0.67.

N_b,Rd=(χAf_y)/(γ_M1)=(0.67×4840×355)/(1.0)×10^(−3)=1151 kN

(N_Ed)/(N_b,Rd)=(920)/(1151)=0.80<1.0

Therefore, the flexural buckling resistance of SHS is adequate.

2.7 Blue Book Approach

The resistances calculated in Sections 2.5 and 2.6 of this documentation could have been obtained from SCI publication P363. Page references in this subsection are to P363 unless otherwise stated.

2.7.1 Design Value of Compression Force

N_Ed=920 kN

2.7.2 Cross Section Classification

According to Reference: SCI P363, Section 6.2(a) and page D-17,

Under compression the cross section is at least Class 3.

2.7.3 Cross-sectional Resistance

Resistance to compression:

According to Reference: SCI P363, page D-188,

N_c,Rd=N_pl,Rd=1720 kN

(N_Ed)/(N_c,Rd)=(920)/(1720)=0.53<1.0

Therefore the resistance to compression is adequate.

2.7.4 Buckling Resistance

Flexural buckling. The buckling length about both axes is L_cr=L=6000 mm.

For buckling about both axes with a buckling length of 6.0 m, the buckling resistance is:

According to Reference: SCI P363, page D-17,

N_b,Rd=1150 kN

(N_Ed)/(N_b,Rd)=(920)/(1150)=0.80<1.0

Therefore the flexural buckling resistance is adequate.

