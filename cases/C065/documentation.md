> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

High Strength Steel Design and Execution Guide; Appendix C Example 3; printed pages 153–155; PDF pages 166–168

C065 Documentation

0. Case Information

Case ID: C065

Title: Column in multi-storey building S460

Source: SCI P432 – High Strength Steel Design and Execution Guide

Worked Example: Appendix C Example 3

Source pages: Printed pp. 153–155; PDF pp. 166–168

1. Problem Definition

1.1 Problem Description

This example shows the design of an internal column. It is assumed that the stiffness I/L of columns above and below are within a ratio of 1.5; applied moments are therefore distributed equally at floor levels. In all cases, the beam end reactions are assumed to be applied 100 mm from the face of the column (web or flange) in accordance with UK NCCI SN048b.

In this example, the beam spans and loading about each axis are identical; there are no out-of-balance loads – the column is subject to axial load only. The column buckling length is 4 m, and is shown, with design values of actions, in Figure 1.1.1 and Figure 1.1.2.

Figure 1.1.1 Internal column                         Figure 1.1.2 Beam reactions

References are to EN 1993-1-1:2005, unless otherwise stated.

1.2 Extracted Information from Figure

Figure 1.1.1:

An axial force of 7775 kN is shown acting downwards on the column from above the upper beam level.

At the upper beam level, four downward beam reactions of 225 kN are shown, one from each of the four beams meeting the column.

At the lower beam level, four further downward beam reactions of 225 kN are shown in the same arrangement.

The reactions at the two beam levels are separate sets of loads applied at their respective levels.

Figure 1.1.2:

The cross-section view shows reaction positions outside the column flange and web faces.

The vertical dimension of 100 mm extends from the outer flange face to the reaction position above it.

The horizontal dimension of 100 mm extends from the web face to the reaction position beside it.

Corresponding reaction positions are shown on the opposite sides of the column.

1.3 Additional Input Data

Adopt a 356×368×177 UC in S460M steel. (This information is required to define the section and material for the cross-section classification, compression resistance and minor-axis flexural buckling checks.)

For the weight comparison, adopt a 356×406×235 UC in S355 steel. (This information is required to define the comparison section.)

2. Reference Solution

2.1 Axial Design Force

The axial design force is equal to:

N_Ed=7775+4×225=8680 kN

The displayed total follows the source rounding to three significant figures.

2.2 Section Properties

Hot finished 356×368×177 UC in S460 steel.

According to Reference: SCI P363 – Steel Building Design: Design Data, page B-8,

h=368.2 mm, b=372.6 mm

t_f=23.8 mm, t_w=14.4 mm

A=22600 mm^(2), I_z=2.05×10^(8) mm^(4)

i_z=95.4 mm, r=15.2 mm

2.3 Classification of Cross-section

2.3.1 Outstand Flange under Compression

For S460M steel:

According to Reference: EN 10025-4, Table 5,

Yield strength for 16<t≤40 mm:

f_y=R_eH=440 N/mm^(2)

Therefore, the coefficient ε is:

ε=sqrt((235)/(f_y))=sqrt((235)/(440))=0.731

c=(b−t_w−2r)/(2)=(372.6−14.4−2×15.2)/(2)=164 mm

(c)/(t_f)=(163.9)/(23.8)=6.89

The limiting value for Class 2 is:

According to Reference: EN 1993-1-1, 5.5.2, Table 5.2,

(c)/(t_f)≤10ε=10×0.731=7.31

6.89<7.31

Therefore, the outstand flange in compression is Class 2.

2.3.2 Internal Compression Part Web under Compression

For S460 steel, yield strength for t≤16 mm is f_y=460 N/mm^(2).

However, since the cross-section and member resistances are calculated using the yield strength of the flanges (which is slightly lower than the yield strength of the web), the classification of the web should also be based on the yield strength of the flange, f_y=440 N/mm^(2). Therefore, for the web ε=0.731.

c=h−2t_f−2r=368.2−2×23.8−2×15.2=290.2 mm

(c)/(t_w)=(290.2)/(14.4)=20.2

The limiting value for Class 1 is:

According to Reference: EN 1993-1-1, Table 5.2,

(c)/(t_w)≤33ε=33×0.731=24.1

20.2<24.1

Therefore, the web subject to compression is Class 1. Overall cross-section classification is therefore Class 2.

2.4 Compression Resistance of Cross Section

For Class 1, 2 or 3 cross sections the design resistance is given by:

According to Reference: EN 1993-1-1, 6.2.4, Equation (6.10),

N_c,Rd=(Af_y)/(γ_M0)=(22600×440)/(1.0)×10^(−3)=9940 kN

N_c,Rd>N_Ed=8680 kN

2.5 Design Member Buckling Resistance Minor Axis

The design buckling resistance for members with Class 1, 2 and 3 cross-sections is taken as:

According to Reference: EN 1993-1-1, 6.3.1.1, Equation (6.47),

N_b,z,Rd=(χ_zAf_y)/(γ_M1)

According to Reference: EN 1993-1-1, 6.1(1),

Where γ_M1=1.0.

The non-dimensional slenderness is calculated as follows. For Class 1, 2 or 3 cross-sections:

According to Reference: EN 1993-1-1, 6.3.1.3, Equation (6.50),

λ_z=(L_cr,z)/(93.9εi_z)=(4000)/(93.9×0.731×95.4)=0.611

For a hot rolled (hot finished) UC with h/b≤1.2 and for steel grade S460, buckling curve a is chosen.

According to Reference: EN 1993-1-1, 6.3.1.2, Table 6.2 and Table 6.1,

For this curve, the imperfection factor is equal to 0.21. Therefore the reduction factor χ_z can be calculated as follows:

According to Reference: EN 1993-1-1, 6.3.1.2, Equation (6.49),

Φ_z=0.51+αλ_z−0.2+λ_z^(2)

Φ_z=0.51+0.210.611−0.2+0.611^(2)=0.730

Documentation Note: The source denotes the imperfection factor by a in the expression for Φ_z. This has been written as α to distinguish it from a geometric dimension and to follow the notation of the cited buckling rule. The adopted value remains 0.21; no calculation or conclusion changes.

χ_z=(1)/(Φ_z+sqrt(Φ_z^(2)−λ_z^(2)))=(1)/(0.730+sqrt(0.730^(2)−0.611^(2)))=0.885

Hence:

N_b,z,Rd=(0.885×22600×440)/(1.0)×10^(−3)=8810 kN

N_b,z,Rd>N_Ed=8680 kN

Therefore the buckling resistance of the chosen section is adequate.

2.6 Weight Saving from Using S460

The 356×368×177 UC in S460 has a weight of 177 kg/m. In S355, the most appropriate sections would be a 356×406×235 UC which weighs 235.1 kg/m. The percentage weight saving from using S460 for the UC section is 25%.

