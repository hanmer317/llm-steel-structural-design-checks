# C040 Unstiffened column base plate

**case origin**

Published

**source**

SCI P398

**source example**

Example E.1

**printed pages**

143–150

**pdf pages**

151–158

**design scenario**

Connection

**design type**

Column-to-foundation connections

**structural object**

Connection

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275; S355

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

5

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
Verify the resistance of the unstiffened column base plate shown below.
Fixed-design verification target: the base arrangement with a 12 mm leg fillet weld to the tension flange. The original weld selection remains in Section 2.9.
References to clauses, etc. are to BS EN 1993-1-8 and its UK National Annex, unless otherwise stated.

Figure 1.1
Design values of forces at ULS:
Situation 1: M_Ed=350 kNm, N_Ed=−2000 kN (compression), V_Ed=75 kN.
Situation 2: M_Ed=350 kNm, N_Ed=−350 kN (compression), V_Ed=75 kN.
Sign convention is: force, tension positive; moment, clockwise positive (in the above elevation).
Note: the example considers a design moment in only one direction and for such a situation the base could be asymmetric. However, a symmetric arrangement is chosen, although the requirements for welding on the two flanges are considered separately.
1.2 Extracted Information from Figure
A 305 × 305 × 118 UKC column is centred on a 600 × 600 mm base plate. Two bolt lines, one on each side of the column, are 450 mm apart and 75 mm from the adjacent plate edges. Each line contains four bolts at 150 mm centres, with 75 mm end distances. The axial-force arrow N_Ed acts downwards; V_Ed and M_Ed denote the horizontal shear and bending moment at the column base.
1.3 Additional Input Data
The column is in S355 steel. (This information is required because the column strength is needed to check the flange and web resistances consistently.)
The base plate is 50 mm thick and in S275 steel. (This information is required because the plate thickness and strength are needed to determine the bearing width and T-stub bending resistance consistently.)
The concrete grade is C30/37, with typical foundation proportions. (This information is required because the concrete strength and foundation condition are needed to determine the bearing resistance consistently.)
The bolts are M24 grade 8.8, with 26 mm diameter holes. (This information is required because the bolt specification and connection dimensions are needed to establish the tension T-stub resistance consistently.)
The column has a sawn end. (This information is required because compression transfer in bearing must be established to assess the compression-flange weld consistently.)
For the tension T-stub, adopt the geometric parameter m_x=m=60 mm. (This information is required because the adopted T-stub geometry is needed to evaluate the effective lengths and plate bending resistance consistently.)
For typical foundation proportions, conservatively set the design joint bearing strength equal to the concrete design compressive strength, f_jd=f_cd. (This information is required because the adopted bearing-strength model is needed to determine the effective bearing width and compression resistance consistently.)
For the base-force model, take the tensile resultant on the bolt line and the compressive resultant through the centroid of the compression flange. (This information is required because the assumed resultant positions are needed to establish the lever arms and T-stub design forces consistently.)

**metadata notes**



**source file**

C040_Documentation.docx

**source as documented**

SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3

**source publication title**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3

**source publisher**

The Steel Construction Institute (SCI)