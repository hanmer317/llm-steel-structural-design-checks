# C064 Top chord in a lattice girder in S690

**case origin**

Published

**source**

SCI P432

**source example**

2

**printed pages**

145–152

**pdf pages**

158–165

**design scenario**

Member

**design type**

Truss chord members

**structural object**

Truss / bracing member

**limit state**

ULS

**material type**

High-strength steel

**steel grades in problem**

S690

**temperature condition**

Ambient

**code parts**

EN 1993-1-1; EN 1993-1-12

**original source code basis**

EN 1993-1-1:2005+A1:2014; EN 1993-1-12:2007; other first-generation Parts where applicable

**original source national annex**

UK National Annex where cited; source-specific assumptions otherwise

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

4

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
The top chord of the lattice girder shown in Figure 1.1 is laterally restrained at locations A, B and C. Verify the adequacy of a hot finished 200×120×8 RHS in S690 steel for this chord.

Figure 1.1 Middle section of the truss where top-chord compression is maximum
References are to EN 1993-1-1:2005 unless otherwise stated. The design aspects covered are cross section classification; cross-sectional resistance to combined shear, bending and axial compression; and member buckling resistance under combined bending and axial compression. The welded joints should be verified using EN 1993-1-8; those verifications are not shown in this example.
1.2 Extracted Information from Figure
Figure 1.1:
The top chord is horizontal and passes through consecutive locations A, B and C. The distance from A to B is 1800 mm and from B to C is 1800 mm.
The bottom chord is horizontal, 1800 mm below the top chord. Two diagonal members run from A and C to a common bottom-chord joint directly below B.
The concentrated forces F_A,d, F_B,d and F_C,d act vertically downwards at A, B and C respectively.
The RHS cross section has vertical depth h, horizontal width b and wall thickness t. The y–y axis is horizontal and the z–z axis is vertical through the section centre.
1.3 Additional Input Data
Adopt ULS concentrated forces F_A,d=F_B,d=F_C,d=80 kN. (This information is required to define the concentrated design loading on the chord.)
Adopt an axial compression N_Ed=1880 kN between A and C, supplied by the analysis of the complete truss, and equal hogging end moments of magnitude 36 kNm at A and C. (This information is required because the whole-truss geometry and analysis are not provided by the local chord figure.)
Adopt buckling lengths L_cr,y=3600 mm and L_cr,z=1800 mm, corresponding to the restraint model used for the chord. (This information is required to distinguish the effective restraint spacings for buckling about the two axes.)

**metadata notes**



**source file**

C064_Documentation.docx

**source as documented**

SCI P432 – High Strength Steel Design and Execution Guide

**source publication title**

High Strength Steel Design and Execution Guide

**source publisher**

The Steel Construction Institute (SCI)