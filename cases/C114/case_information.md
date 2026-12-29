# C114 Hybrid welded and bolted beam splice

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.6.1 Example 24

**printed pages**

462-475

**pdf pages**

487-500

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
Verify the developed bolted component checks for a hybrid beam splice with a welded upper flange and bolted web and lower flange. Check action distribution, bolt slip and bearing, the perforated tension flange and web splice resistance. The upper flange weld and a complete connection resistance classification are outside the numerical scope developed here.

Figure 1.1
1.2 Extracted Information from Figure
Two S355 UB 533 × 210 × 92 beams meet at a butt splice. The web cover plate is S355 and 12 mm thick. The lower flange cover plate is S355 and 16 mm thick. The web bolts form five vertical rows and two columns on each side of the splice. A vertical pitch of 80 mm, a 60 mm upper end distance, an 80 mm horizontal pitch and a 110 mm distance across the joint are marked. Lower flange bolt dimensions marked in the diagram include 50 mm end distances and 80 mm pitch. The upper flange is continuous through a welded joint.
1.3 Additional Information
The design moment is 100 kNm and the vertical design shear is 100 kN. There is no applied axial force. The direction of moment puts the bolted lower flange in tension. (This information is required because the actions and moment direction are needed to establish the flange and web forces consistently.)
Use M20 class 8.8 preloaded bolts in normal 22 mm holes. Each bolt has one effective friction interface with a Class A surface and slip factor 0.5. Check slip at ULS. Complete welding before final bolt tightening. (This information is required because the bolt specification, interface condition, limit state and erection sequence are needed to assess the hybrid connection consistently.)
The web plate is 440 mm deep with 60 mm upper and lower end distances and 50 mm horizontal free edge distances. Its bolt group on either side has ten bolts. The lower flange has eight bolts per side, 50 mm side and loaded end distances. The flange cover plate spans the full beam flange width. (This information is required because the unshown fixed dimensions and bolt counts are needed to check the selected splice consistently.)
The web bolt group is centred vertically on the beam overall depth. The beam web has a 50 mm horizontal loaded end distance. A 15 mm weld access hole is present at the upper web root. (This information is required because the local member end geometry is needed to establish bearing and net web shear areas consistently.)
Distribute moment between web and flanges in proportion to elastic second moments of area. The web transfers all vertical shear and its bolt group responds elastically to direct shear and the eccentric web moment. (This information is required because the load distribution idealisation is needed to derive the component actions consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C114_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)