# C104 Choosing a steel sub-grade

**case origin**

Published

**source**

SCI P364

**source example**

Example 1

**printed pages**

3–8

**pdf pages**

11–16

**design scenario**

Others

**design type**

Material selection

**structural object**

Material selection

**limit state**

Material selection / fracture toughness; no separate ULS/SLS label established

**material type**

Mild steel

**steel grades in problem**

S355

**temperature condition**

Ambient

**code parts**

BS EN 1993-1-10

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-5:2006 where applicable

**original source national annex**

UK National Annexes / UK NDPs used by the source

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

3

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
An exposed steel structure is proposed with:
S355 steel to BS EN 10025-2:2004;
the beams welded to the column flange, as shown in Figure 1.1;
the elements are hot rolled sections and the thickest parts are 31.4 mm (column flange) and 19.6 mm (beam flange);
the maximum tensile stress in the beam flange of 175 N/mm²;
there is no tensile stress in the column.
Choose appropriate sub-grades to avoid brittle fracture.
References are to BS EN 1993-1-10:2005 including its National Annex unless otherwise stated.

Figure 1.1
BS EN 1993-1-10 presents a table with limiting thicknesses for different steel sub-grades with different stress levels for a range of reference temperatures. Six variables are used in the expression given to determine the required reference temperature that should be considered. The UK National Annex presents a modified table for a single stress level, with an adjustment to reference temperature for actual stress level.
The UK National Annex also refers to Non Contradictory Complimentary Information (NCCI) given in Published Document PD 6695-1-10:2009 for further guidance.
The procedure for determining the maximum thickness values for steelwork in buildings is given in 2.2 of PD 6695-1-10, with reference to Tables 2 and 3 in that document. That guidance is used in this example.
1.2 Extracted Information from Figure
The beam flanges are welded to the column flange. Stiffeners are present in the column at the beam-flange levels. The tensile force N_Ed acts away from the column along the upper beam flange.
1.3 Additional Input Data
The beam is a 457 × 191 × 98 UKB and the column is a 305 × 305 × 198 UKC. (This information is required because the section designations are needed to obtain the member dimensions consistently.)
The fillet-weld leg length is 12 mm. (This information is required because the weld size is needed to determine the attachment dimensions consistently.)
The design stresses are those due to G_k and Q_k1. (This information is required because the stress combination is needed to assess brittle fracture consistently.)
There are no areas of gross stress concentration on the beam flange. (This information is required because the stress-concentration condition is needed to determine the temperature adjustment consistently.)
There is no radiation loss at the joint. (This information is required because the radiation condition is needed to determine the temperature adjustment consistently.)
The strain rate equals the reference strain rate. (This information is required because the strain-rate condition is needed to determine the temperature adjustment consistently.)
There is no cold forming. (This information is required because the forming condition is needed to determine the temperature adjustment consistently.)

**metadata notes**

Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content. No ULS/SLS label is assigned to this material-selection case without a stated basis.

**source file**

C104_Documentation.docx

**source as documented**

SCI P364 Steel Building Design Worked Examples Open Sections

**source publication title**

Steel Building Design: Worked Examples - Open Sections

**source publisher**

The Steel Construction Institute (SCI)