# C005 Simply supported laterally restrained beam

**case origin**

Published

**source**

SCI P364

**source example**

2

**printed pages**

9–19

**pdf pages**

17–27

**design scenario**

Member

**design type**

Beams

**structural object**

Beam / flexural member

**limit state**

ULS; SLS

**material type**

Mild steel

**steel grades in problem**

S275

**temperature condition**

Ambient

**code parts**

EN 1990; EN 1993-1-1; EN 1993-1-5

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-5:2006 where applicable

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

6

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
The beam shown in Figure 1.1 is fully laterally restrained along its length and has bearing lengths of 50 mm at the unstiffened supports and 75 mm under the point load. Design the beam in S275 steel for the loading shown below.

Figure 1.1
The design aspects covered in this example are:
Calculation of design values of actions for ULS and SLS.
Cross section classification.
Cross-sectional resistance: shear buckling, shear and bending moment.
Resistance of web to transverse forces.
Vertical deflection of beam at SLS.
References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.
Permanent actions: uniformly distributed load, including self weight, g_1=15 kN/m; concentrated load G_2=40 kN.
Variable actions: uniformly distributed load q_1=30 kN/m; concentrated load Q_2=50 kN.
The variable actions are not due to storage and are not independent of each other.
1.2 Extracted Information from Figure
Figure 1.1:
The beam is supported at both ends, with a span of 6500 mm between the supports.
The concentrated downward load F_2,d acts at mid-span, 3250 mm from each support.
The uniformly distributed downward load F_1,d acts along the beam.
Each support has a bearing length of 50 mm along the beam.
The concentrated load is applied through a bearing length of 75 mm along the beam at mid-span.
1.3 Additional Input Data
Adopt a 533×210×92 UKB in S275 steel. (This information is required to define the fixed section for classification and resistance verification.)
For the end-bearing verification, adopt an unstiffened web without longitudinal stiffeners and an end distance c=0 mm. (This information is required to define the transverse-force loading configuration and effective bearing length.)
For SLS, consider only vertical deflection under variable actions, with a limit of L/360. The permanent actions occur during construction before brittle finishes are added. (This information is required to define the serviceability load case and acceptance limit.)

**metadata notes**



**source file**

C005_Documentation.docx

**source as documented**

SCI P364 – Steel Building Design Worked Examples

**source publication title**

Steel Building Design: Worked Examples - Open Sections

**source publisher**

The Steel Construction Institute (SCI)