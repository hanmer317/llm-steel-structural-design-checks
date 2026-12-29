# C059 Crane beam subject to two wheel loads

**case origin**

Published

**source**

SCI P385

**source example**

Example 2

**printed pages**

96–105

**pdf pages**

108–117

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

EN 1993-1-1; EN 1993-6

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-5:2006; BS EN 1993-1-8:2005 / EN 1993-6 where applicable

**original source national annex**

UK National Annexes used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

6

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
A crane beam spans 7.5 m without intermediate restraint. Verify the specified 533 × 210 UKB 101 section under two wheel loads 3 m apart acting at rail level 65 mm above the beam.
The ULS design values of the loads from the wheels of the crane are 50 kN vertical together with 3 kN horizontal.
Allow 2 kN/m for the design value of the self weight of the beam and crane rail.
Consider the loading position that gives the maximum vertical bending moment.
Assume that an elastomeric pad is provided between the rail and the beam. Take the vertical wheel reaction as effectively applied at the level of the top flange and the horizontal load at the level of the rail.

Figure 1.1
1.2 Extracted Information from Figure
Figure 1.1:
The specified 533 × 210 UKB 101 in S275 steel is simply supported over a span of 7.5 m.
The two wheel positions are 3.0 m apart and are located 3.0 m and 6.0 m from the left support.
Each wheel is labelled with a 50 kN vertical load and a 3 kN horizontal load, and a 2 kN/m uniformly distributed load is shown over the beam span. In plan view, both 3 kN horizontal loads act in the same direction.
The rail level is shown 65 mm above the beam.
Additional Information:
The beam flanges are taken as unrestrained against warping at the member ends. (This information is required to reproduce the torsional response and warping-torsion calculations consistently with the reference solution.)
For the specified beam and loading arrangement, use the source-supplied elastic critical moment of 320 kNm from LTBeam. (This information is required to reproduce the lateral-torsional buckling resistance consistently with the reference solution because the source obtains this value from LTBeam rather than deriving it in the worked calculation.)
The maximum St Venant torsional moment at the right-hand support is 0.6 kNm. (This information is required to reproduce the torsional shear-stress calculation consistently with the reference solution because the calculation of this value is not provided in the source and the source states that it is obtained from the preceding plot.)
For the SLS assessment, the central rotation is taken as 5% greater than the rotation at the left-hand wheel. (This information is required to reproduce the serviceability rotation and lateral-displacement calculation consistently with the reference solution.)

**metadata notes**



**source file**

C059 Documentation.docx

**source as documented**

SCI P385

**source publication title**

Design of Steel Beams in Torsion - In accordance with Eurocodes and the UK National Annexes

**source publisher**

The Steel Construction Institute (SCI)