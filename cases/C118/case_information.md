# C118 Truss joint weld and chord stiffener checks

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 7.4.1 Example 1

**printed pages**

636-647

**pdf pages**

661-672

**design scenario**

Connection

**design type**

Bracing, truss and tension-rod connections

**structural object**

Bracing, truss and tension-rod connections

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

5

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
Verify the fixed welds between the tension diagonal and chord, the chord web under the local transverse load, and the selected paired chord stiffeners. The task checks supplied components and does not select a new truss or certify the complete truss system. The diagonal-to-diagonal full penetration weld is a specified detail, not a numerically assessed component.

Figure 1.1
1.2 Extracted Information from Figure
Two S355 UB 457 x 152 x 60 diagonals meet an S355 UB 762 x 267 x 147 bottom chord. Each diagonal has an 800 kN tensile axial force and is inclined at 60 degrees to the chord. The intermediate vertical member carries a downward force marked 1600 sin(60 degrees) kN. S355 100 x 10 mm stiffener plates are shown at the chord loading positions.
1.3 Additional Information
Provide paired 100 x 10 mm stiffeners on both sides of the chord web at all four loading positions, with 20 mm corner cope cutouts. The clear stiffener height is the clear chord web depth; assume pin-ended out-of-plane effective length equal to that height. (This information is required because the fixed stiffener arrangement, cope size and end conditions define its resistance check consistently.)
Use matching S355 fillet welds with 10 mm equal legs at the diagonal flange to chord interfaces. Each diagonal flange force is shared by the outer full-width weld and inner weld over the clear flange width between the web fillets. (This information is required because the specified weld size and effective welded edges define the flange attachment check consistently.)
For the separate diagonal web weld check, two weld lines each contain a 230 mm segment and a 440 mm segment, with 7.0 mm effective throat. Use full penetration butt welds between the diagonals where fusion-face angles are 30 and 150 degrees. (This information is required because the selected web weld geometry and diagonal-to-diagonal weld detail define the fixed attachment consistently.)
Distribute each diagonal axial force equally between its two flanges for the flange weld check. Evaluate the diagonal web weld separately against the full diagonal axial force without adding its resistance to that of the flange welds. For the chord web transverse load check use one-half of the vertical member force at one flange load position. (This information is required because the load allocation defines the local component actions consistently.)
The chord web panel is long between transverse stiffeners. The chord web is free from a separately applied longitudinal compressive stress at the checked load position. (This information is required because the panel proportions and local stress state define the patch-loading and web compression models consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C118_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)