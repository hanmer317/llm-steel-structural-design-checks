# C117 Unequal depth moment joint with connecting plate component checks

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.4.5 Example 11

**printed pages**

232-246

**pdf pages**

257-271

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
Verify the fixed unequal depth moment joint with connecting plate component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check local secondary web shear, flange force, the selected lower flange weld and local classification of the fixed bottom connecting plate. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

Figure 1.1
1.2 Extracted Information from Figure
S355 UB 356 x 171 x 67 secondary beams connect to an S355 UB 533 x 210 x 92 primary member. Each secondary side carries 100 kN shear and 100 kNm moment. Each fin plate is 220 mm deep and has three M20 class 8.8 bolts at 60 mm pitch, with 50 mm upper end distance and 50 mm horizontal edge distance. A bottom connecting plate bridges the different beam depths. Upper flange welds are marked full penetration and lower flange welds partial penetration.
1.3 Additional Information
Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)
The bolt line is 65 mm horizontally from the plate attachment line. The connected web has horizontal free edge distance 50 mm; its vertical bolt end distances are no smaller than the plate upper end distance 50 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)
The fin plate and its bolt group transfer the full shear on the assessed side. The applied end moment is transferred by the beam flanges. (This information is required because the action distribution defines the component forces consistently.)
The plate thickness is 12 mm. (This information is required because the selected plate thickness fixes the object being checked consistently.)
The lower flange partial penetration butt weld has an effective throat of 12 mm over the full secondary flange width; its groove angle is at least 60 degrees. The upper flange weld is full penetration, using matching consumables. (This information is required because the fixed weld preparation defines the flange weld check consistently.)
The secondary beam has a 25 mm weld access cutout at each flange root. (This information is required because the fixed access cutouts define the local net web area consistently.)
The bottom connecting plate matches the secondary flange thickness and compression outstand geometry, including the supported central web and fillet region. (This information is required because the fixed connecting plate cross section defines its local classification consistently.)
The supporting attachment uses two equal C-shaped weld groups sharing the full 100 kN shear. The weld-line model has width b = 74.6 mm, height d = 332 mm and cope interruption n = 15 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 142.76 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 3.5 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C117_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)