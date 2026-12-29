# C057 Frame stability

**case origin**

Published

**source**

SCI P387

**source example**

Example 12

**printed pages**

93–96

**pdf pages**

99–102

**design scenario**

Others

**design type**

Structural systems

**structural object**

Structural system

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

Not established from the problem statement

**temperature condition**

Ambient

**code parts**

EN 1993-1-1

**original source code basis**

BS EN 1990:2002; first-generation BS EN 1991 / BS EN 1993 Parts as cited

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

5

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
Assess the building for susceptibility to sway instability (second-order effects). Beam-and-column type plane frames are checked using first-order analysis and the following approximate stability measure:
α_cr=(H_Ed)/(V_Ed)(h)/(δ_H,Ed)
If α_cr≥10, second-order effects may be ignored.
Braced bays are provided at each end gable of the 48 m long building, with unbraced bays at 6 m spacing (8 bays in total). Each braced bay attracts one half of the total wind loading on the windward face of the building, transferred to the bracing through the roof wind girder and floor diaphragm action.
The bracing must also carry the equivalent horizontal forces that arise from frame imperfections such as a lack of verticality. The equivalent imperfection forces are based on 1/200 (0.5%) of the total factored permanent and variable load acting on each roof and floor level. These imperfection forces are also distributed to the end bracing via wind girder and floor diaphragm action such that each braced bay receives one half of the total equivalent horizontal force calculated for the whole building.
The susceptibility-to-second-order-effects check is carried out at ULS using BS EN 1990 Equation 6.10b, for one load combination with wind as the leading action.

Figure 1.1.1

Figure 1.1.2
1.2 Extracted Information from Figure
Figure 1.1.1:
The braced frame is 14 m wide overall, comprising an 8 m bay and a 6 m braced bay.
The vertical geometry consists of a 5.0 m first storey and three 4.5 m upper storeys.
The bracing is located within the 6 m bay.
Figure 1.1.2:
The computer-analysis lateral deflections are 0 mm at ground level, 10.2 mm at the first floor, 20.9 mm at the second floor, 31.1 mm at the third floor and 40.0 mm at roof level.
The corresponding storey sways are 10.2 mm, 10.7 mm, 10.2 mm and 8.9 mm from the first to the fourth storey, respectively.
Additional Information:
Characteristic actions: wind force on the windward face Fw = 925 kN; roof gk = 0.90 kN/m² and qk = 0.60 kN/m² (snow loading for H ≤ 1000 m a.s.l.); floor gk = 3.70 kN/m² and qk = 3.30 kN/m² (office imposed load). (This information is required to reproduce the ULS action combination, wind actions and equivalent imperfection-force calculations consistently with the reference solution.)
Imperfection-force reduction factors: α_h=α_m=1.0. (This information is required to reproduce the equivalent horizontal imperfection forces and frame-stability assessment consistently with the reference solution.)

**metadata notes**

Steel grade requires review of original inputs or equations.

**source file**

C057 Documentation.docx

**source as documented**

SCI P387

**source publication title**

Steel Building Design: Worked Examples for Students - In accordance with Eurocodes and the UK National Annexes

**source publisher**

The Steel Construction Institute (SCI)