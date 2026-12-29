# C006 Unrestrained beam with end bending moments

**case origin**

Published

**source**

SCI P364

**source example**

Example 3

**printed pages**

20–29

**pdf pages**

28–37

**design scenario**

Member

**design type**

Beams

**structural object**

Beam / flexural member

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275

**temperature condition**

Ambient

**code parts**

EN 1993-1-1

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-5:2006 where applicable

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

5

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
The beam has moment-resisting end connections and carries concentrated loads. The intermediate concentrated loads are applied through the bottom flange and do not provide lateral-torsional restraint. Design the beam using S275 steel.
References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated. The example covers ULS actions, classification, shear-buckling assessment, shear, bending and lateral-torsional buckling. Worked vertical-deflection calculations at SLS are not supplied.
Fixed-design verification target: 457 × 191 × 67 UKB in S275. The source section choice and both direct-calculation and Blue Book methods remain in Section 2.

Figure 1.1

Figure 1.2
1.2 Extracted Information from Figure
A–B–C–D is a 9000 mm beam with three 3000 mm panels. The frame detail shows end-plate connections at A and D, downward point loads at B and C and a downward full-span UDL. The supplied design-action diagram gives UDL 3.7 kN/m and point loads 140 kN at B and 70 kN at C. The end moments are hogging, 260 kNm at A and 223 kNm at D; the B and C moments are sagging, 134 and 78 kNm. Maximum support shear magnitudes are 137 kN at A and 106 kN at D.
The shear diagram labels +137 and +126 kN before the B load, −14 and −25 kN between B and C, then −95 and −106 kN from C to D.
1.3 Additional Input Data
The characteristic self-weight UDL is 3 kN/m; permanent point loads are G1 = 40 kN at B and G2 = 20 kN at C, with corresponding variable loads Q1 = 60 kN and Q2 = 30 kN. (This information is required because the separate permanent and variable actions are needed to form the ULS design loads consistently.)
The variable actions are not storage loads and are not independent of each other. (This information is required because the relationship between the variable actions is needed to establish the accompanying-action treatment consistently.)
The LTBeam model restrains lateral displacement and twist at both ends, while lateral-bending rotation and warping are free. Its elastic critical moments are 355.7 kNm for the actual load and moment distribution, and 134.2 kNm for uniform bending. These are supplied elastic-analysis outputs for the stated target section. (This information is required because the analysis boundary conditions and externally supplied eigenvalues are needed to establish lateral-torsional slenderness and the moment-distribution factor consistently.)

**metadata notes**



**source file**

C006_Documentation.docx

**source as documented**

SCI P364

**source publication title**

Steel Building Design: Worked Examples - Open Sections

**source publisher**

The Steel Construction Institute (SCI)