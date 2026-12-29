# C007 Simply supported beam with lateral restraint at load application points

**case origin**

Published

**source**

SCI P364

**source example**

4

**printed pages**

30–40

**pdf pages**

38–48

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

6

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
The beam shown in Figure 1.1 is laterally restrained at the ends and at the points of load application only. For the loading shown, design the beam in S275 steel.

Figure 1.1
The design aspects covered are calculation of design actions for ULS, cross section classification, cross-sectional resistance to shear buckling, shear and bending, and lateral torsional buckling resistance. Calculations for vertical deflection under serviceability limit state loading are not given.
References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated.
Permanent actions are a uniformly distributed self weight g=3 kN/m, a concentrated load G_1=40 kN at B and a concentrated load G_2=20 kN at C.
Variable actions are concentrated loads Q_1=60 kN at B and Q_2=30 kN at C. The variable actions are not due to storage and are not independent of each other.
1.2 Extracted Information from Figure
Figure 1.1:
The beam is simply supported at A and D, with a total span of 9000 mm.
Point B is 3000 mm from A, point C is 3000 mm from B, and D is 3000 mm from C.
The concentrated downward loads F_2,d and F_3,d act at B and C, respectively.
The uniformly distributed downward load F_1,d acts along the beam.
1.3 Additional Input Data
Adopt a 457×191×82 UKB in S275 steel. (This information is required to define the fixed section for classification and resistance verification.)
Adopt a buckling length equal to the distance between adjacent lateral restraints, L_cr=3000 mm, with effective length parameter k=1.0. (This information is required to define the member buckling model.)
Adopt secondary beams connected into the web of the primary beam and flexible end plate connections between the primary beam and the columns. (This information is required to establish whether a separate web transverse-force verification is necessary.)

**metadata notes**



**source file**

C007_Documentation.docx

**source as documented**

SCI P364 – Steel Building Design Worked Examples

**source publication title**

Steel Building Design: Worked Examples - Open Sections

**source publisher**

The Steel Construction Institute (SCI)