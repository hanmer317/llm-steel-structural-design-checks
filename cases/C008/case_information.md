# C008 Unrestrained beam with end bending moments using a Class 3 section

**case origin**

Published

**source**

SCI P364

**source example**

Example 5

**printed pages**

41–49

**pdf pages**

49–57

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

S355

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
The beam has moment-resisting end connections and carries concentrated loads, together with a uniformly distributed load. The intermediate concentrated loads are applied through the bottom flange and do not provide lateral-torsional restraint. Design the beam using a UKC in S355 steel.
References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated. The example covers classification, shear-buckling assessment, shear, bending and lateral-torsional buckling. Worked vertical-deflection calculations at SLS are not supplied.
Fixed-design verification target: 305 × 305 × 97 UKC in S355. The source section choice and both direct-calculation and Blue Book methods remain in Section 2.

Figure 1.1

Figure 1.2
1.2 Extracted Information from Figure
A–B–C–D is a 9000 mm beam with three 3000 mm panels. The frame detail shows end-plate connections at A and D, downward point loads at B and C and a downward full-span UDL. The supplied design-action diagram gives UDL 5.6 kN/m and point loads 240 kN at B and 120 kN at C. The end moments are hogging, 330 kNm at A and 280 kNm at D; the B and C moments are sagging, 320 and 250 kNm. Maximum support shear magnitudes are 225 kN at A and 185 kN at D.
The shear diagram labels +225 and +208 kN before the B load, −32 and −48 kN between B and C, then −168 and −185 kN from C to D.
1.3 Additional Input Data
The LTBeam model restrains lateral displacement and twist at both ends, while lateral-bending rotation and warping are free. Its elastic critical moments are 607.7 kNm for the actual load and moment distribution, and 460.5 kNm for uniform bending. These are supplied elastic-analysis outputs for the stated target section. (This information is required because the analysis boundary conditions and externally supplied eigenvalues are needed to establish lateral-torsional slenderness and the moment-distribution factor consistently.)

**metadata notes**



**source file**

C008_Documentation.docx

**source as documented**

SCI P364

**source publication title**

Steel Building Design: Worked Examples - Open Sections

**source publisher**

The Steel Construction Institute (SCI)