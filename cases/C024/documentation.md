> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Fin plates - Example 4; printed pages 167-171; PDF pages 177–181

C024 Documentation

0. Case Information

Case ID: C024

Title: Fin plates - Beam to CHS column

Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3

Worked Example: Fin plates - Example 4

Source pages: Printed pp. 167-171

1. Problem Definition

1.1 Problem Description

Check the following beam-to-CHS-column connection for the design forces shown. Assume that the tying force is equal to the end reaction. Check the connections independently for shear forces and tying forces.

Design information given with the problem:

Bolts: M20, grade 8.8.

Welds: 8 mm fillet welds.

Column: S355.

Beams: S275.

Fin plates: S275.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The figure shows a 244.5 × 12.5 CHS in S355 steel, with a 406 × 178 × 74 UKB in S275 steel on the left and a 533 × 210 × 92 UKB in S275 steel on the right. The corresponding design shear forces are V_Ed=200 kN and V_Ed=300 kN, with a 10 mm gap between each beam end and the CHS.

The left connection has four bolts in one vertical line, with 40 mm top and bottom end distances and three successive 70 mm vertical spacings. A 50 mm horizontal dimension is shown from the CHS-side connection line to the bolt line.

The right connection has ten bolts arranged in five rows and two vertical lines, with 40 mm top and bottom end distances and four successive 70 mm vertical spacings. Horizontally, the figure shows 50 mm from the CHS-side connection line to the first bolt line and 60 mm between the two bolt lines.

The transverse view labels the left and right fin plates as 100 × 10 mm and 160 × 10 mm, respectively, with an 8 mm weld callout at each fin-plate-to-CHS connection.

2. Reference Solution

2.0 Connection Design Using Resistance Tables

Figure 2.0

406 × 178 × 74 UKB, S275

Fin plate: S275

Bolts: M20, 8.8; 4 rows of bolts

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Table G.18,

From Resistance Table G.18

Connection shear resistance=286kN>200kN

Maximum notch length: N/A

M_inimumsupportthicknessinS355=2.7mm<12.5mm

Connectiont_yingresistance=428kN>200kN

Beam side of connection is adequate.

533 × 210 × 92 UKB, S275

Fin plate: S275

Bolts: M20, 8.8; 5 rows of bolts

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Table G.19,

From Resistance Table G.19

Connectionshearresistance=450kN>300kN

Maximum notch length: N/A

M_inimumsupportthicknessinS355=3.4mm<12.5mm

Connectiont_yingresistance=839kN>300kN

Beam side of connection is adequate.

2.1 Check 10: Supporting Beam - Shear and Bearing

Figure 2.1

Local Shear

Basic requirement:

V_Ed/2≤F_v,Rd

F_v,Rd=A_vf_y,2/sqrt(3)γ_M0

406 × 178 × 74 UKB, S275

A_v=h_pt2=290×12.5=3625mm^(2)

F_v,Rd=3625×355/sqrt(3)×1.0×10^(-3)=743kN

V_Ed/2=100kN<743kN∴O.K.

533 × 210 × 92 UKB, S275

A_v=h_pt2=360×12.5=4500mm^(2)

F_v,Rd=4500×355/sqrt(3)×1.0×10^(-3)=922kN

V_Ed/2=150kN<922kN∴O.K.

Documentation Note: The source uses f_y,2 = 275 N/mm^(2) in the local-shear calculation, although the supporting CHS is specified as S355. This has been corrected to f_y,2 = 355 N/mm^(2). The resulting local-shear resistances change from 576 kN to 743 kN and from 714 kN to 922 kN, respectively. Both adequacy conclusions remain unchanged.

Punching Shear Resistance

Basic requirement (using the conservative method for both beam sides):

t_p≤t2f_u,2/f_y,p

t2f_u,2/f_y,p=12.5×470/275=21.4mm

t_p=10mm<21.4mm∴O.K.

2.2 Check 11: Structural Integrity - Plate and Bolts

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Fin Plates - Worked Example 3,

2.3 Check 12: Structural Integrity - Supported Beam Web

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Fin Plates - Worked Example 3,

2.4 Check 16: Structural Integrity - Supporting Column Wall

Figure 2.4

Basic requirement:

F_Ed≤F_Rd,u

F_Rd,u=5f_u,2t2^(2)1+0.25η×0.67/γ_Mu

η=h_p/d2

406 × 178 × 74 UKB, S275

η=290/244.5=1.186

F_Rd,u=5×470×12.5^(2)×1+0.25×1.186×0.67/1.1×10^(-3)=290kN

F_Ed=200kN≤290kN∴O.K.

533 × 210 × 92 UKB, S275

η=360/244.5=1.472

F_Rd,u=5×470×12.5^(2)×1+0.25×1.472×0.67/1.1×10^(-3)=306kN

F_Ed=300kN<306kN∴O.K.

