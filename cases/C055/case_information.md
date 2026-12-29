# C055 Roof truss

**case origin**

Published

**source**

SCI P387

**source example**

Example 06

**printed pages**

55–59

**pdf pages**

61–65

**design scenario**

Others

**design type**

Structural systems

**structural object**

Truss / bracing system

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

Not established from the problem statement

**temperature condition**

Ambient

**code parts**

EN 1993-1-1; EN 1993-1-8

**original source code basis**

BS EN 1990:2002; first-generation BS EN 1991 / BS EN 1993 Parts as cited

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

5

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
Design a fully welded hollow-section roof truss for a roof accessible only for normal maintenance and repair. The span is 14 m and the pitch is 15°. The snow load obtained from BS EN 1991-1-3 is less than 0.6 kN/m², so the characteristic imposed roof load is taken from BS EN 1991-1-1 and its National Annex. Hollow sections are used for the tension chord, rafters and internal members. Loads are concentrated at the joints; all joints are assumed pinned in the analysis, so members carry axial forces only.
Unless otherwise stated, references are to BS EN 1993-1-1. The member design and serviceability check are included; connection design is discussed but not worked out.

Figure 1.1
1.2 Extracted Information from Figure
The top-chord joints are A–B–D–G–H and the bottom-chord joints are A–C–E–H. The internal members are BC, CD, DE and EG. The four top-node horizontal panels are each 3500 mm; bottom-chord segments AC and EH are labelled 3751 mm and CE is labelled 6498 mm. The roof slope is 15° and the diagonals CD and DE meet the bottom chord at 30°. Downward nodal loads are F_d at B, D and G, and F_d/2 at A and H.
1.3 Additional Input Data
Characteristic permanent roof loading comprises 0.75 kN/m² roof construction and 0.15 kN/m² services; the characteristic imposed roof load is 0.60 kN/m². (This information is required because the permanent and variable actions are needed to form the ULS and SLS nodal loads consistently.)
The purlin span between trusses is 6 m. (This information is required because the tributary truss spacing is needed to convert roof area loading into nodal forces consistently.)
The maximum permitted vertical deflection is assumed to be span/300. (This information is required because the adopted serviceability criterion is needed to assess the truss deflection consistently.)
For the planar pin-jointed model, provide a pin support at A and a vertical roller support at H, with lateral stability outside the planar model supplied separately. (This information is required because the support idealization is needed to establish a stable axial-force and vertical-deflection model consistently.)
For the member-buckling checks, take the effective buckling length as 1.0 times the joint-to-joint length of each compressed member, with restraint at its end joints in the buckling mode being checked. (This information is required because the member restraint and effective-length assumptions are needed to establish the chord and internal-member buckling resistances consistently.)

**metadata notes**

Steel grade requires review of original inputs or equations.

**source file**

C055_Documentation.docx

**source as documented**

SCI P387

**source publication title**

Steel Building Design: Worked Examples for Students - In accordance with Eurocodes and the UK National Annexes

**source publisher**

The Steel Construction Institute (SCI)