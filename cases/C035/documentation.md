> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3; C.2; printed pages 107–110; PDF pages 115–118

C035 Documentation

0. Case Information

Case ID: C035

Title: Column web compression stiffener

Source: SCI P398 – Joints in Steel Construction Moment-resisting Joints to Eurocode 3

Worked Example: C.2

Source pages: Printed pp. 107–110; PDF pp. 115–118

1. Problem Definition

1.1 Problem Description

This example shows how the column web compression resistance of the connection in Example C.1 can be enhanced by adding stiffeners to the web.

Full depth compression stiffeners will be designed for the column. The stiffened compression zone should have at least sufficient resistance to balance the total potential tension resistances of the upper three bolt rows, as determined in the previous example, i.e. a resistance of at least 988 kN.

Figure 1.1.1

The chosen stiffeners provide approximately the same overall width and thickness as the compression flange of the beam and are shaped as shown below.

Figure 1.1.2

References to clauses, etc. are to BS EN 1993-1-8 and its UK National Annex, unless otherwise stated.

1.2 Extracted Information from Figure

Figure 1.1.1:

The beam is labelled 533×210×92 UKB and the column is labelled 254×254×107 UKC.

The beam is connected to the column through an end plate and upper tension bolt rows.

The three upper bolt-row forces F_r1, F_r2 and F_r3 act horizontally away from the column.

A compression force equal to ∑F_rl=988 kN acts horizontally towards the column at the lower beam-flange level.

Figure 1.1.2:

The plan detail shows a pair of stiffener plates, one on each side of the column web, extending between the column flanges.

Each stiffener has gross outstand width b_sg=110 mm measured from the web face to its outer edge, and thickness t_s=15 mm.

A corner snipe of 15 mm reduces the width in contact with the flange to b_sn=95 mm.

1.3 Additional Input Data

Adopt S275 steel for the column and stiffeners. Conservatively adopt f_y,s=265 N/mm^(2) for the stiffeners, matching the column yield strength used in the calculation. (This information is required to establish the material strengths for the effective stiffener checks.)

Adopt an effective column-web length of 248 mm for the crushing-resistance calculation. (This information is required to define the part of the web included with the stiffener plates in the crushing area.)

Adopt potential tension resistances of 377 kN, 320 kN and 291 kN for bolt rows 1, 2 and 3, with corresponding lever arms of 565 mm, 465 mm and 375 mm measured from the centre of compression. (This information is required to determine the joint moment resistance after compression stiffening.)

Adopt a double-sided connection with equal opposing compression forces, and stiffeners fitted for bearing against the column flanges with 6 mm leg length fillet welds. (This information is required to establish the flange-weld detail and whether an unbalanced force must be transferred through the web welds.)

Adopt a stiffener buckling length equal to its full depth between the column flanges. (This information is required to determine the non-dimensional stiffener slenderness.)

2. Reference Solution

2.1 Dimensions and Section Properties

2.1.1 Column

From data tables for 254×254×107 UKC in S275:

According to Reference: SCI P363,

h_c=266.7 mm, b_c=258.8 mm

t_f,c=20.5 mm, t_w,c=12.8 mm

Depth between flanges:

h_w,c=h_c−2t_f,c=266.7−2×20.5≈226 mm

2.1.2 Web Compression Stiffeners

h_s=226 mm, b_sg=110.0 mm

b_sn=95.0 mm, t_s=15 mm

The net width is the width in contact with the flange.

2.2 Material Strengths

The UK National Annex to BS EN 1993-1-1 refers to BS EN 10025-2 for values of nominal yield and ultimate strength. When ranges are given the lowest value should be adopted. As for Example C.1:

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4; BS EN 10025-2, Table 7,

f_y,c=265 N/mm^(2)

Stiffener yield strength, assuming t_s not greater than 16 mm:

f_y,s=275 N/mm^(2)

Conservatively, use the same strength for the stiffener as for the column, i.e.:

f_y,s=265 N/mm^(2)

2.3 Compression Resistance of Effective Stiffener Section

2.3.1 Flexural Buckling Resistance

Determine the flexural buckling resistance of the cruciform stiffener section shown below.

Figure 2.3.1

The width of web that may be considered as part of the stiffener section is 15εt_w,c either side of the stiffener.

According to Reference: BS EN 1993-1-5, 9.1,

The width/thickness ratio of the outstand should be limited to prevent torsional buckling, but conservatively the Class 3 limit for compression flange outstands may be used.

According to Reference: BS EN 1993-1-1, Table 5.2,

c/t_lim=14ε

Here:

ε=sqrt(235/265)=0.94

14ε=14×0.94=13.2

c/t=110/15=7.3<13.2

OK. Effective area of stiffener for buckling:

A_s,eff=2A_s+t_w,c30εt_w,c+t_s

A_s,eff=2×110×15+12.82×15×0.941×12.8+15

A_s,eff≈8110 mm^(2)

The second moment of area of the stiffener section may be conservatively determined as:

I_s=(2b_sg+t_w,c^(3)t_s)/(12)=(2×110+12.8^(3)×15)/(12)

I_s=15.8×10^(6) mm^(4)

The radius of gyration of the stiffener section is given by:

i_s=sqrt(I_s/A_s,eff)=sqrt((15.8×10^(6))/(8110))=44.1 mm

Documentation Note: The source substitutes 15.8×10^(7) in the radius-of-gyration calculation. The exponent is corrected to 10^(6), consistent with the preceding I_s value and the displayed result i_s=44.1 mm. The later slenderness and conclusions are unchanged.

Non-dimensional flexural slenderness:

According to Reference: BS EN 1993-1-1, 6.3.1.2,

λ=ℓ/i_sλ_1, λ_1=93.9ε

Assume that the buckling length ℓ is equal to the length of the stiffener.

λ=226/44.1×93.9×0.94=0.06

The reduction factor χ is given by buckling curve ‘c’ according to the value of λ.

According to Reference: BS EN 1993-1-5, 9.4,

Since λ<0.2, the buckling effects may be ignored. Only the resistance of the cross section need be considered.

According to Reference: BS EN 1993-1-1, 6.3.1.2(4),

2.3.2 Resistance of Cross Section Crushing Resistance

The effective area of the stiffener comprises the area of the additional plates, making a deduction for corner snipes, together with a length of web. The length of web that may be considered depends on dispersal from the beam flange; its value was calculated as 248 mm in Example C.1.

According to Reference: SCI P398, Example C.1, Compression Zone – Column web in transverse compression, printed page 102,

The effective area for crushing is:

A_s,eff=2110−1515+248×12.8≈6020 mm^(2)

Thus:

N_c,Rd=A_s,efff_y,s/γ_M0=(6020×265)/(1.0)×10^(−3)=1595 kN

With such a stiffener added to the connection in Example C.1, no reduction of bolt row forces in the tension zone would be needed. The moment resistance of the connection would then be:

According to Reference: SCI P398, Example C.1, Effective Resistances of Bolt Rows and Moment Resistance of Joint, printed pages 103–104,

M_j,Rd=565×377+465×320+375×291×10^(−3)=471 kNm

2.4 Weld Design

2.4.1 Weld to Flanges

It is usual for the stiffeners to be fitted for bearing. Therefore, use 6 mm leg length fillet welds. If the stiffeners are not fitted, use full strength welds.

2.4.2 Welds to Web

In this double-sided connection, no force is transferred to the column web.

If the connection were one-sided, or was subject to unequal compression forces, the web welds would need to be designed to transfer the unbalanced force into the web.

