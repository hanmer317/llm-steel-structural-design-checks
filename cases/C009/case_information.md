# C009 Beam under combined bending and torsion using the simple method

**case origin**

Published

**source**

SCI P364

**source example**

6

**printed pages**

50–61

**pdf pages**

58–69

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

BS EN 1993-1-1:2005; BS EN 1993-1-5:2006 where applicable

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

8

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
The simply supported (but with torsionally restraining end plate connections at each end) beam (254 × 254 × 89 UKC) shown in Figure 1.1 is unrestrained along its length. An eccentric load is applied to the bottom flange at the centre of the span in such a way that it does not provide any lateral restraint to the member. The end conditions are considered to be simply supported for bending and fixed against torsion, but free for warping. For the load shown, verify the resistance of the beam in S275 steel.

Figure 1.1 Beam elevation and eccentric loading detail
References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated.
The design aspects covered in this example are: deflections and twist at SLS; cross section classification; cross-sectional resistance for bending about the y–y axis (shear buckling, shear and bending moment); buckling resistance in bending; and resistance to combined bending and torsion (cross-sectional resistance and buckling resistance).
A complete and exhaustive method on combined bending and torsion is given in SCI publication P385. However, the following simplified method may be used for I and H-sections subject to combined bending and torsion. The method has been used in practice in building design for many years. It ignores the pure St Venant stiffness of the beam and the small component of the major axis bending moment that is applied as a minor axis bending moment due to the twist of the section. The beam is then verified using the principles of 6.3.3 in BS EN 1993-1-1 with the axial force taken as zero.
1.2 Extracted Information from Figure
Figure 1.1:
The beam extends from end A to end C, with a span L=4000 mm.
Point B is at mid-span, where the concentrated downward load F_1,d is applied.
The cross-sectional detail shows the load acting on the bottom flange, with transverse eccentricity e=75 mm from the web centreline.
End plates are shown at both beam ends, and the central section is indicated for the eccentric loading detail.
1.3 Additional Input Data
Adopt permanent uniformly distributed self weight g_k=0.9 kN/m and a variable concentrated load Q_k=60 kN at B. (This information is required to calculate the ULS and SLS action effects.)

**metadata notes**



**source file**

C009_Documentation.docx

**source as documented**

SCI P364 – Steel Building Design Worked Examples

**source publication title**

Steel Building Design: Worked Examples - Open Sections

**source publisher**

The Steel Construction Institute (SCI)