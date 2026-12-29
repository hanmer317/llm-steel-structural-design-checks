# C093 Welded joint

**case origin**

Published

**source**

Stainless Manual 3rd ed.

**source example**

Design Example 5

**printed pages**

135–142

**pdf pages**

143–150

**design scenario**

Connection

**design type**

Joints and stiffeners

**structural object**

Connection

**limit state**

ULS

**material type**

Stainless steel

**steel grades in problem**

1.4401

**temperature condition**

Ambient

**code parts**

EN 1993-1-4; EN 1993-1-8

**original source code basis**

Design Manual for Structural Stainless Steel, 3rd ed. (2006); first-generation EC3 basis; applicable EN/prEN Parts as cited in each example

**original source national annex**

Source-specific recommended/assumed values; no single National Annex stated in the example sheets

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

4

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
The joint configuration and its loading are shown in Figure 1.1. There are two identical plane fillet-weld joints of constant throat size sharing the applied loading. Determine the required throat size. Right-angle equal-leg welds are used throughout.

Figure 1.1
1.2 Extracted Information from Figure
Each weld group lies in a y–z plane and consists of two horizontal runs 175 mm long joined by a vertical run 250 mm long. The two groups are placed symmetrically. The total applied force components are N_x=−20 kN, N_y=+30 kN and N_z=+300 kN, with z positive downwards. The load point is 140 mm above the weld-group centroid. The horizontal weld runs terminate at the column face, 100 mm in the positive y direction from the column centreline; the load line is 300 mm in the positive y direction from that centreline.
1.3 Additional Input Data
The material is stainless steel grade 1.4401. (This information is required because the parent-metal grade is needed to determine the weld design strength consistently.)
The yield and ultimate tensile strengths of the weld exceed those of the parent metal. (This information is required because the weld-metal strength condition is needed to use the parent-metal resistance basis consistently.)
For the elastic weld-group model, the two identical joints share the applied loading equally, and the effective load point is taken in the plane of each weld group, with e_xc=0. (This information is required because the load-sharing and application-plane assumptions are needed to establish the forces and moments on each weld group consistently.)
The weld throat is assumed to be full size over the entire indicated weld length. (This information is required because the effective weld-length assumption is needed to use the indicated geometry in the weld resistance checks consistently.)
For the basic-strength approach, adopt the conservative equivalent-stress acceptance limit 0.9f_u/γ_M2 used in the numerical throat calculation. (This information is required because the declared conservative acceptance criterion is needed to reproduce the throat requirement without treating a calculated strength or selected throat size as an input consistently.)

**metadata notes**



**source file**

C093_Documentation.docx

**source as documented**

Structural Stainless Steel Manual 3rd Ed

**source publication title**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples

**source publisher**

Euro Inox / The Steel Construction Institute (SCI)