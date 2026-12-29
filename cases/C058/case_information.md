# C058 Unrestrained beam with eccentric point load

**case origin**

Published

**source**

SCI P385

**source example**

Appendix E, Example 1

**printed pages**

87–95

**pdf pages**

99–107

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

S275

**temperature condition**

Ambient

**code parts**

EN 1993-1-1

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-5:2006; BS EN 1993-1-8:2005 / EN 1993-6 where applicable

**original source national annex**

UK National Annexes used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

6

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
A simply supported beam spans 4 m without intermediate restraint. It is subject to a permanent concentrated load of 74 kN at mid-span, which is attached to the bottom flange at an eccentricity of 75 mm. Verify the trial section 254 UKC 73 (S275).

Figure 1.1 Beam elevation and eccentric loading detail
Any restraint provided by the end plate connections against warping is partial, unreliable and unquantifiable. The member ends are therefore assumed free to warp.
Note: This example is similar to Example 6 in SCI P364, which uses only a simplified assessment of torsional effects.
1.2 Extracted Information from Figure
Figure 1.1:
The beam is labelled 254 UKC 73 and has supports at both ends.
The downward 74 kN point load acts at mid-span, 2 m from each support.
The cross section shows the load attached to the bottom flange, with its load line offset transversely by 0.075 m from the web centreline.
The end connections are shown at both beam ends, and the central section is indicated for the eccentric loading detail.
1.3 Additional Input Data
Adopt a permanent uniformly distributed beam self weight g_k=0.716 kN/m. (This information is required to include self weight in the design bending moment and shear force.)
Adopt end connections that restrain twist while leaving warping free. (This information is required to define the torsional boundary conditions for the beam model.)
Adopt a tension rod passing through a 27 mm diameter hole in the bottom flange at mid-span. (This information is required to assess whether the hole reduces the bending resistance and to judge the effect of SLS rotation on the loading attachment.)

**metadata notes**



**source file**

C058_Documentation.docx

**source as documented**

SCI P385 – Design of Steel Beams in Torsion

**source publication title**

Design of Steel Beams in Torsion - In accordance with Eurocodes and the UK National Annexes

**source publisher**

The Steel Construction Institute (SCI)