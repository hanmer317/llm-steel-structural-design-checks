# C115 Double fin plate beam connection component checks

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.3.9 Example 7

**printed pages**

150-166

**pdf pages**

175-191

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

6

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
Verify the fixed double fin plate beam connection component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check the long plate and local secondary web shear and bending interaction. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification. The 430 mm plate height, six-bolt count,60 mm pitch and explicitly marked lower 50 mm end distance govern the geometry; the upper end distance is derived.

Figure 1.1
1.2 Extracted Information from Figure
An S355 UB 610 x 229 x 113 secondary beam connects to an S355 UB 610 x 229 x 113 primary beam through S355 12 mm plates. The vertical reaction is 300 kN. The plates are 430 mm deep. Each visible bolt line uses six M20 class 8.8 bolts with 60 mm vertical pitch, a 50 mm lower end-distance label and 50 mm horizontal free edge distance. The horizontal plate projection to the bolt line is 120 mm.
1.3 Additional Information
Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)
The connected web has horizontal free edge distance 50 mm; its vertical bolt end distances are at least 50 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)
The 300 kN reaction is shared equally by two identical plate and bolt assemblies, each containing six bolts. The primary member is laterally restrained at the joint. (This information is required because the load sharing and restraint define the two connection components consistently.)
The supporting attachment uses two equal C-shaped weld groups sharing the full 300 kN shear. The credited effective C runs are b = 64.1 mm for each horizontal return and d = 543 mm for the vertical line. Use x = 0, 0 ≤ y ≤ d, with returns 0 ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 175 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 3.5 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C115_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)