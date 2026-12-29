# C090 Beam-column of the first storey

**case origin**

Published

**source**

EUR 27346 EN

**source example**

Chapter 1 Example 7

**printed pages**

72–75

**pdf pages**

88–91

**design scenario**

Member

**design type**

Beam-columns

**structural object**

Beam-column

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

Not separately established

**original source national annex**

Not separately established

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

4

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
Verify the safety of the first-storey beam-column of the case-study building. Its length is 4.335 m and its section is HEB 320 in S355 steel. The structural-analysis envelopes for the load combinations are illustrated in Figure 1.1.
For the subsequent member checks, assume that shear is sufficiently small to neglect and simplify the member bending-moment diagram to a straight line. The governing base design forces are N_Ed=1704.0 kN and M_y,Ed=24.8 kNm.

Figure 1.1
1.2 Extracted Information from Figure
The highlighted member is the bottom storey of the illustrated building. The axial-force diagram labels 1704 kN for the governing compression. The first-storey moment diagram labels a 24.8 kNm base value and an opposite-sense 10.6 kNm upper-end value. Values from other storeys are not assigned to this member.
1.3 Additional Input Data
For the simplified member model, brace the base and top in both lateral directions and use a non-sway member check. (This information is required because the restraint and frame assumptions are needed to establish the effective lengths and equivalent moment factors consistently.)
Use E=210 GPa, G=81 GPa and the specified S355 yield-strength basis of 355 MPa. (This information is required because the material basis is needed to establish the reference member resistances consistently.)
The LTBeam elastic analysis for the member between its end restraints and the unequal end-moment distribution gives M_cr=5045.1 kNm. (This information is required because the externally supplied critical moment is needed to establish lateral-torsional slenderness consistently.)
For the non-sway member model, preset the effective-length factor to 1.0 about both principal axes; the lateral-torsional segment extends over the full 4.335 m member length. (This information is required because the effective-length and segment assumptions are needed to establish flexural and lateral-torsional slenderness consistently.)

**metadata notes**



**source file**

C090_Documentation.docx

**source as documented**

EUR 27346 EN

**source publication title**

EUR 27346 EN

**source publisher**

Not separately established