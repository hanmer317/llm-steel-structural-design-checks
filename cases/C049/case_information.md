# C049 Laterally unrestrained beam

**case origin**

Published

**source**

SCI P374

**source example**

4

**printed pages**

32–35

**pdf pages**

40–43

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

S355

**temperature condition**

Ambient

**code parts**

EN 1993-1-1

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-8:2005 where applicable

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

1

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
Consider the beam given in Example 3 but without lateral restraint, other than at the supports.
In addition to all the verifications for a restrained beam given in Example 3, a laterally unrestrained beam must be checked for lateral torsional buckling.
Lateral torsional buckling is usually the mode of failure for laterally unrestrained open section beams. Circular and square hollow sections are not usually susceptible to this failure mode, but, in unusual situations only, rectangular hollow sections which have a large slenderness λ_LT are susceptible to lateral torsional buckling.

Figure 1.1
The design aspect covered in this example is lateral torsional buckling.
References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.
1.2 Extracted Information from Figure
Figure 1.1:
The beam is supported at both ends, with a span of 5000 mm between the support positions.
The concentrated transverse load F_d,2 acts downwards at mid-span, 2500 mm from each support.
The uniformly distributed transverse load F_d,1 acts downwards along the beam.
The bearing length at each end support is 75 mm.
The concentrated load is applied through a bearing length of 75 mm along the beam at mid-span.
1.3 Additional Input Data
Adopt a hot finished 250×150×16 RHS in S355 steel, with its 250 mm depth vertical. (This information is required to identify the section and bending axis for the lateral torsional buckling verification.)
Adopt permanent actions g_1=3 kN/m uniformly distributed and G_2=40 kN concentrated at mid-span; adopt variable actions q_1=3 kN/m uniformly distributed and Q_2=50 kN concentrated at mid-span. The variable actions are not due to storage and are not independent of each other; no other variable actions are considered. (This information is required to establish the design bending moment and its distribution.)
Adopt simply supported end conditions with effective length factors k=k_w=1.0. (This information is required to define the end conditions used in the elastic critical moment expression.)
Adopt sealing plates welded to the ends of the RHS. (This information is required to reproduce the referenced web resistance to transverse forces when confirming the beam adequacy.)

**metadata notes**



**source file**

C049_Documentation.docx

**source as documented**

SCI P374 – Steel Building Design Worked Examples Hollow Sections

**source publication title**

Steel Building Design: Worked Examples - Hollow Sections

**source publisher**

The Steel Construction Institute (SCI)