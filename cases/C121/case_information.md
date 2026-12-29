# C121 Bracing gusset and welded tab tension checks

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 5.4.2 Example 3

**printed pages**

612-626

**pdf pages**

637-651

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

7

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
Verify the fixed bracing attachment in tension: bolt shear and bearing, tab plate gross and net tension and block tearing, gusset plate tension, and the tab to brace weld. The brace action is tensile; compression buckling is outside this task. The eccentric gusset to column C-shaped weld is included. Overall column member resistance is outside this component verification.

Figure 1.1
1.2 Extracted Information from Figure
An S355 UC 152 x 152 x 30 brace connects to an S355 UC 356 x 368 x 129 column through an S355 16 mm gusset plate. The brace tensile action is 200 kN. Six M20 class 8.8 bolts form three rows and two columns, with 55 mm longitudinal pitch and 55 mm transverse gauge. The gusset loaded end distance is 40 mm and transverse edge distance is 71 mm.
1.3 Additional Information
A separate S355 tab welded to the brace is 12.5 mm thick and 125 mm wide. Its bolt layout has 36 mm loaded end distance and 35 mm transverse edge distance on each side of the two-column group. Use 22 mm normal holes and one threaded shear plane. (This information is required because the fixed tab and hole geometry define bolt bearing and tab tension consistently.)
The bolt group is concentric with the axial tensile action. For the plate tension check, use a 30 degree load spread from the first bolt row to the last row over the two longitudinal pitches; the full resulting width is contained within the gusset plate. (This information is required because the load path and available plate width define the gross and perforated tension sections consistently.)
The tab to brace weld has matching S355 consumables, 6 mm legs and 4.2 mm effective throat, with two 190 mm effective longitudinal lines and a 125 mm effective transverse end line. (This information is required because the selected weld size and effective lengths define the tab attachment check consistently.)
The supporting attachment uses one C-shaped weld group transferring the 200 kN force at 47 degrees to the horizontal. The weld-line model has width b = 169.1 mm, height d = 444.3 mm and cope interruption n = 8 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 159.63 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 4.2 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C121_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)