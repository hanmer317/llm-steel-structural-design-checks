# C116 Equal depth moment joint component checks

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.4.3 Example 9

**printed pages**

199-213

**pdf pages**

224-238

**design scenario**

Connection

**design type**

Beam-to-beam connections

**structural object**

Beam-to-beam connections

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S355

**temperature condition**

Ambient

**code parts**

Not established from the case problem statement

**original source code basis**

SS EN 1993-1-8:2010 (2016), first-generation EC3 basis; SS EN 1993-1-1 as referenced

**original source national annex**

Singapore National Annex to SS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

7

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
Verify the fixed equal depth moment joint component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check secondary web shear, the secondary flange force and the selected lower flange weld. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

Figure 1.1
1.2 Extracted Information from Figure
S355 UB 610 x 229 x 125 beams connect on both sides of the supporting member. Each secondary side carries 400 kN shear and 400 kNm end moment. Each fin plate is 500 mm deep and has one line of seven M20 class 8.8 bolts at 60 mm pitch over a 360 mm bolt span. The upper end distance is 70 mm and horizontal edge distance is 60 mm. The upper flange weld is marked full penetration and the lower flange weld partial penetration.
1.3 Additional Information
Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)
The bolt line is 80 mm horizontally from the plate attachment line. The connected web has horizontal free edge distance 60 mm; its vertical bolt end distances are no smaller than the plate upper end distance 70 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)
The fin plate and its bolt group transfer the full shear on the assessed side. The applied end moment is transferred by the beam flanges. (This information is required because the action distribution defines the component forces consistently.)
The plate thickness is 15 mm. (This information is required because the selected plate thickness fixes the object being checked consistently.)
The lower flange partial penetration butt weld has an effective throat of 12 mm over the full secondary flange width; its groove angle is at least 60 degrees. The upper flange weld is full penetration, using matching consumables. (This information is required because the fixed weld preparation defines the flange weld check consistently.)
The supporting attachment uses two equal C-shaped weld groups sharing the full 400 kN shear. The weld-line model has width b = 88.55 mm, height d = 573 mm and cope interruption n = 15 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 162.62 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 4.2 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C116_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)