# C035 Column web compression stiffener

**case origin**

Published

**source**

SCI P398

**source example**

C.2

**printed pages**

107–110

**pdf pages**

115–118

**design scenario**

Connection

**design type**

Joints and stiffeners

**structural object**

Connection

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275

**temperature condition**

Ambient

**code parts**

EN 1993-1-1; EN 1993-1-8

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-8:2005

**original source national annex**

UK National Annexes to BS EN 1993-1-1 and BS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

4

**in matched published subset**

N

**problem description**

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

**metadata notes**



**source file**

C035_Documentation.docx

**source as documented**

SCI P398 – Joints in Steel Construction Moment-resisting Joints to Eurocode 3

**source publication title**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3

**source publisher**

The Steel Construction Institute (SCI)