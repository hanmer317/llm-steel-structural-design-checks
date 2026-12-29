> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 1; printed pages 117–118; PDF pages 125–126

C091 Documentation

0. Case Information

Case ID: C091

Title: CHS column

Source: Design Manual for Structural Stainless Steel Third Edition

Worked Example: Design Example 1

Source pages: Printed pp. 117–118; PDF pp. 125–126

1. Problem Definition

1.1 Problem Description

The circular hollow section column to be designed is an interior column of a multi-storey building. The column is simply supported at its ends. The inter-storey height is 3.50 m.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The column has a pinned support at its lower end and a lateral restraint permitting vertical movement at its upper end.

The distance between the end supports is l.

A vertical axial compression force N_Ed acts downwards at the upper end.

The circular hollow cross section has outside diameter d and wall thickness t.

1.3 Additional Input Data

The vertical design compression force from permanent and variable actions is N_Ed=250 kN. (This information is required to define the applied force for the compression and flexural buckling checks.)

Adopt a 159×4 CHS in stainless steel grade 1.4401. (This information is required to define the section and material for the cross-section classification, compression resistance and flexural buckling checks.)

2. Reference Solution

2.1 Structure

Simply supported column, length between supports:

l=3.50 m

2.2 Actions

Permanent and variable actions result into a vertical design compression force equal to:

N_Ed=250 kN

2.3 Cross-section Properties

Adopted section: 159×4 CHS, grade 1.4401.

2.3.1 Geometric Properties

d=159 mm, t=4 mm

A=19.5 cm^(2), I=585.3 cm^(4)

W_el=73.6 cm^(3), W_pl=96.1 cm^(3)

2.3.2 Material Properties

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Table 3.1,

The 0.2% proof stress is 220 N/mm^(2). Take:

f_y=220 N/mm^(2)

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Section 3.2.4,

E=200000 N/mm^(2), G=76900 N/mm^(2)

2.4 Classification of the Cross-section

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Table 4.2,

ε=1.01

Section in compression:

(d)/(t)=(159)/(4)=39.8

For Class 1:

(d)/(t)≤50ε^(2)

Therefore the section is Class 1.

2.5 Compression Resistance of the Cross-section

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Section 4.7.3, Equation (4.25),

For a Class 1 cross-section:

N_c,Rd=(A_gf_y)/(γ_M0)

N_c,Rd=(19.5×220×10^(−1))/(1.1)=390 kN

2.6 Resistance to Flexural Buckling

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Section 5.3.3, Equation (5.2a),

N_b,Rd=(χAf_y)/(γ_M1)

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Equation (5.4),

φ=0.51+αλ−λ_0+λ^(2)

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Equation (5.3),

χ=(1)/(φ+sqrt(φ^(2)−λ^(2)))≤1

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Equation (5.5a),

λ=sqrt((Af_y)/(N_cr))

Determine the elastic critical buckling load:

N_cr=(π^(2)EI)/(L_cr^(2))

N_cr=(π^(2)×200000×585.3×10^(4))/(3.50×10^(3)^(2))×10^(−3)=943.1 kN

Determine the flexural buckling slenderness:

λ=sqrt((19.5×10^(2)×220)/(943.1×10^(3)))=0.67

According to Reference: Design Manual for Structural Stainless Steel Third Edition, Table 5.1,

Using an imperfection factor α=0.49 and λ_0=0.4 for hollow sections:

φ=0.51+0.490.67−0.4+0.67^(2)=0.79

χ=(1)/(0.79+sqrt(0.79^(2)−0.67^(2)))=0.83

N_b,Rd=(0.83×19.5×220×10^(−1))/(1.1)=323.7 kN

The applied axial load is N_Ed=250 kN. Thus the member has adequate resistance to flexural buckling.

