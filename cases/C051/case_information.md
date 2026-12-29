# C051 Top chord in a lattice girder

**case origin**

Published

**source**

SCI P374

**source example**

Example 6

**printed pages**

45–54

**pdf pages**

53–62

**design scenario**

Member

**design type**

Truss chord members

**structural object**

Truss / bracing member

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S355

**temperature condition**

Ambient

**code parts**

EN 1993-1-1

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-8:2005 where applicable

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

6

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
The top chord of the lattice girder shown in Figure 1.1 is laterally restrained at locations A, B and C. Verify the adequacy of a hot finished 150 × 150 × 5 SHS in S355 steel for this chord.
The design aspects covered in this example are:
Cross section classification
Cross-sectional resistance to combined shear, bending and axial compression
Buckling resistance for combined bending and axial compression
Welded-joint verification is outside the scope of this case.
References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

Figure 1.1
1.2 Extracted Information from Figure
Figure 1.1:
The top chord is shown with three labelled locations A, B and C, with A-B = 1800 mm and B-C = 1800 mm.
Three downward concentrated design forces, F_A,d, F_B,d and F_C,d, act at locations A, B and C, respectively.
The member cross-section is a square hollow section, with overall dimensions h and b, wall thickness t, and the y-y and z-z axes identified.
Additional Information:
Source-supplied ULS actions and analysis results: F_A,d=F_B,d=F_C,d=22.4 kN; between A and C, N_Ed=525 kN; at B, M_Ed=10.1 kNm and V_Ed=11.2 kN. The bending-moment diagram is +10.1 kNm at A, -10.1 kNm at B and +10.1 kNm at C. (This information is required because these source-supplied actions and analysis results are needed to reproduce the downstream cross-section and member-stability checks without re-analysing the complete lattice girder, consistently with the reference solution.)
Flexural buckling lengths: L_y,cr=3600 mm, L_z,cr=1800 mm. (This information is required because these direction-dependent buckling lengths are needed to reproduce the member buckling resistance consistently with the reference solution.)
For the shear-buckling applicability check, conservatively take η=1.0. (This information is required because this case-specific parameter is needed to reproduce the shear-buckling applicability check consistently with the reference solution.)

**metadata notes**



**source file**

C051 Documentation.docx

**source as documented**

SCI P374

**source publication title**

Steel Building Design: Worked Examples - Hollow Sections

**source publisher**

The Steel Construction Institute (SCI)