# C016 Partial depth end plate Beam to beam

**case origin**

Published

**source**

SCI P358

**source example**

Example 1

**printed pages**

32–43

**pdf pages**

42–53

**design scenario**

Connection

**design type**

Beam-to-beam connections

**structural object**

Connection

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275

**temperature condition**

Ambient

**code parts**

EN 1993-1-1; EN 1993-1-8

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-8:2005

**original source national annex**

UK National Annexes to BS EN 1993-1-1 and BS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

5

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
Check the beam-to-beam joint for the design forces shown in Figure 1.1. The yellow pages of SCI P358 are used for the initial selection of the connection detail.

Figure 1.1

Figure 1.2
Fixed-design verification target: the selected detail has S275 end plates 200 mm wide, 10 mm thick for the smaller beam and 12 mm thick for the larger beam, with M20 class 8.8 bolts. The original connection selection using the resistance tables is retained in Section 2.1.
Note: End-plate size and details are governed by the larger beam; the smaller beam therefore has a 200 × 10 mm plate rather than the recommended 150 × 10 mm plate.
1.2 Extracted Information from Figure
A 610 × 229 × 140 UKB supports a 406 × 178 × 74 UKB on one side and a 533 × 210 × 92 UKB on the other. All members are S275. The smaller and larger beams carry design shears of 340 kN and 550 kN respectively. Both have a 50 mm top-flange notch; the smaller-beam notch is labelled l_n=120 mm. The smaller beam’s lower flange is chamfered to clear the bolts. Each end plate has two bolt columns 140 mm apart, at 70 mm vertical pitch and 40 mm top and bottom end distances. The smaller and larger connections have four and six rows respectively. All indicated welds have 6 mm leg length.
The supporting-web detail gives a 90 mm upper boundary distance and a 357 mm lower boundary distance for the four-row shear region, together with the 140 mm transverse bolt spacing.
1.3 Additional Input Data
For the larger beam, the clear notch length is 110 mm. (This information is required because its notch length is needed to calculate the eccentric moment at the critical section consistently.)
Both supported beams are restrained against lateral-torsional buckling. (This information is required because the restraint condition is needed to determine the applicable notch-stability checks consistently.)
For the bolt checks, use 22 mm clearance holes and assume that the bolt shear plane passes through the threaded portion. (This information is required because the hole size and shear-plane assumption are needed to establish bolt bearing and shear resistances consistently.)
For the short notched beam lengths, assume that full elastic section resistance can be reached; no separate section-class check is included. (This information is required because the resistance assumption is needed to establish the scope and basis of the notched-section checks consistently.)

**metadata notes**



**source file**

C016_Documentation.docx

**source as documented**

SCI P358

**source publication title**

Joints in Steel Construction: Simple Joints to Eurocode 3

**source publisher**

The Steel Construction Institute (SCI)