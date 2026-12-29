# C119 Haunched moment joint shear component checks

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.4.4 Example 10

**printed pages**

214-231

**pdf pages**

239-256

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
Verify the fixed haunched moment joint shear component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check the secondary web and haunch shear resistance and the haunch shear buckling resistance. The supplied lower flange weld is also checked. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

Figure 1.1
1.2 Extracted Information from Figure
S355 UB 305 x 165 x 46 secondary beams connect through haunches to an S355 UB 533 x 210 x 101 primary member. The actions on each secondary side are 300 kN vertical shear and 300 kNm end moment. Each fin plate is 400 mm deep with six M20 class 8.8 bolts in one vertical line, 60 mm pitch, 50 mm upper end distance and 50 mm horizontal edge distance. A haunch extends the lower part of the secondary beam to the primary member.
1.3 Additional Information
Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)
The bolt line is 75 mm horizontally from the plate attachment line. The connected web has horizontal free edge distance 50 mm; its vertical bolt end distances are no smaller than the plate upper end distance 50 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)
The fin plate and its bolt group transfer the full shear on the assessed side. The applied end moment is transferred by the beam flanges. (This information is required because the action distribution defines the component forces consistently.)
The plate thickness is 12 mm. (This information is required because the selected plate thickness fixes the object being checked consistently.)
Each secondary beam has two 25 mm weld access cutouts. The haunch has web thickness 6.7 mm, flange width 165.7 mm and flange thickness 11.8 mm, matching the secondary beam. Its web depth at the bolts is 488.1 mm, maximum clear web depth is 513.1 mm, overall depth is 536.7 mm and panel length is 460.2 mm. Transverse stiffeners occur at the panel supports; the end post is non-rigid. (This information is required because the fixed haunch and support geometry define local shear and shear buckling consistently.)
The lower flange weld is a specified 11 mm effective-throat partial-penetration detail over the 165.7 mm flange width, using matching S355 consumables and a groove angle greater than 60 degrees. The credited effective penetration is 11 mm throughout the stated weld width. Adopt the original normal-force throat model with restraint against additional local opening rotation. The haunch and secondary flange thicknesses are both 11.8 mm. (This information is required because the specified weld preparation and thinner connected part define the credited flange weld resistance consistently.)
The supporting attachment uses two equal C-shaped weld groups sharing the full 300 kN shear. The weld-line model has width b = 74.6 mm, height d = 501.9 mm and cope interruption n = 15 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 144.77 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 3.5 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C119_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)