> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Fin plates - Example 2; printed pages 152-157; PDF pages 162–167

C022 Documentation

0. Case Information

Case ID: C022

Title: Fin plates - Beam to column web - Tying resistance

Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3

Worked Example: Fin plates - Example 2

Source pages: Printed pp. 152-157

1. Problem Definition

1.1 Problem Description

Check the following beam to column connection for the tying force shown.

Design information given with the problem:

Bolts: M20, grade 8.8.

Welds: 8 mm leg-length fillet welds.

Material: All S275.

Fin plate: 100 × 10 mm.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The supported beam is a 406 × 178 × 74 UKB in S275 steel and the supporting member is a 305 × 305 × 137 UKC in S275 steel. The design tying force is F_Ed=175 kN and acts along the beam axis away from the column.

Four bolts are arranged in a single vertical line through the beam-web/fin-plate connection.

Vertically, a separate 50 mm dimension is shown immediately above the fin plate. Within the fin plate, the first and last bolts are each 40 mm from the corresponding plate edge, with three successive vertical bolt spacings of 70 mm.

Horizontally, the bolt line divides the 100 mm fin-plate width into two 50 mm dimensions.

Section A-A shows the transverse fin-plate-to-column-web connection, with an 8 mm weld callout at the connection.

Additional Information:

For the supported beam-web tying check, the horizontal distance from the bolt centreline to the beam end is 40 mm. (This information is required to reproduce the supported beam-web block-tearing and bearing verifications consistently with the reference solution.)

2. Reference Solution

2.0 Connection Design Using Resistance Tables

Figure 2.0

Fin plate: 100 × 10, S275

Bolts: M20, 8.8

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Table G.18,

Welds: 8 mm fillet welds

From resistance tables G.18:

Connection tying resistance = 428 kN>175 kN

Documentation Note: The source prints 428 kN < 175 kN. The comparison sign has been corrected to >, consistent with the stated values. This correction does not affect the numerical calculation and is consistent with the source conclusion that the connection is adequate.

Therefore, the beam side of the connection is adequate. O.K.

Note:

(1)  The tying resistance of the connection given in the table in the yellow pages is the lesser of the values obtained from Checks 11 and 12.

(2)  When beams connect into a column web, the column web must also be checked for column web bending as shown in Check 14.

2.1 Check 11: Tying Resistance – Plate and Bolts

Tension Resistance of Fin Plate

Figure 2.1

Basic requirement:

F_Ed≤F_Rd,u

The ultimate tying resistance is taken as:

F_Rd,u=minF_Rd,b,F_Rd,n

Block tearing

F_Rd,b=(f_u,pA_nt)/(γ_Mu)+(f_y,pA_nv)/(sqrt(3) γ_M0)

The net tension area is:

A_nt=t_pn_1-1p_1-n_1-1d_0

A_nt=104-1×70-4-1×22=1440 mm^(2)

The net shear area is:

A_nv=2t_pe_2-(d_0)/(2)

A_nv=2×1050-(22)/(2)=780 mm^(2)

Therefore,

F_Rd,b=(410×1440)/(1.1)+(275×780)/(sqrt(3)×1.0)×10^(-3)=661 kN

Net tension

F_Rd,n=(0.9A_net,pf_u,p)/(γ_Mu)

A_net,p=t_ph_p-d_0n_1

A_net,p=10290-22×4=2020 mm^(2)

Therefore,

F_Rd,n=(0.9×2020×410)/(1.1)×10^(-3)=678 kN

Hence,

F_Rd,u=min661,678=661 kN

F_Ed=175 kN<661 kN

Therefore, the fin plate is adequate in tension.

Bolt Shear

Basic requirement:

F_Ed≤F_Rd,u

F_Rd,u=nF_v,u

The shear resistance of one bolt is:

F_v,u=(α_vf_ubA)/(γ_Mu)

F_v,u=(0.6×800×245)/(1.1)×10^(-3)=107 kN

Therefore,

F_Rd,u=4×107=428 kN

F_Ed=175 kN<428 kN

Therefore, the bolt group is adequate in shear.

Bolt Bearing in the Fin Plate

Basic requirement:

F_Ed≤F_Rd,u

F_Rd,u=nF_b,hor,Rd,u

The bearing resistance of one bolt is:

F_b,hor,Rd,u=(k_1α_bf_u,pdt_p)/(γ_Mu)

For the transverse factor:

k_1=min2.8(e_1)/(d_0)-1.7; 1.4(p_1)/(d_0)-1.7; 2.5

k_1=min2.8(40)/(22)-1.7; 1.4(70)/(22)-1.7; 2.5

k_1=min3.39;2.75;2.5=2.5

For the longitudinal factor:

α_b=min(e_2)/(3d_0); (f_ub)/(f_u,p); 1.0

α_b=min(50)/(3×22); (800)/(410); 1.0

α_b=min0.75;1.95;1.0=0.75

Therefore,

F_b,hor,Rd,u=(2.5×0.75×410×20×10)/(1.1)×10^(-3)=140 kN

F_Rd,u=4×140=560 kN

F_Ed=175 kN<560 kN

Therefore, bearing of the bolts in the fin plate is adequate.

2.2 Check 12: Tying Resistance – Supported Beam Web

Tension Resistance

Figure 2.2

Basic requirement:

F_Ed≤F_Rd,u

For the beam web:

F_Rd,u=minF_Rd,b,F_Rd,n

Block tearing

F_Rd,b=(f_u,b1A_nt)/(γ_Mu)+(f_y,b1A_nv)/(sqrt(3) γ_M0)

A_nt=t_w,b1n_1-1p_1-n_1-1d_0

A_nt=9.54-1×70-4-1×22=1368 mm^(2)

A_nv=2t_w,b1e_2,b-(d_0)/(2)

A_nv=2×9.540-(22)/(2)=551 mm^(2)

Therefore,

F_Rd,b=(1368×410)/(1.1)+(551×275)/(sqrt(3)×1.0)×10^(-3)=597 kN

Net tension

F_Rd,n=(0.9A_net,wbf_u,b1)/(γ_Mu)

A_net,wb=t_w,b1h_wb-d_0n_1t_w,b1

A_net,wb=9.5×290-22×4×9.5=1919 mm^(2)

Therefore,

F_Rd,n=(0.9×1919×410)/(1.1)×10^(-3)=644 kN

Hence,

F_Rd,u=min597,644=597 kN

F_Ed=175 kN<597 kN

Therefore, the supported beam web is adequate in tension.

Bearing Resistance

Basic requirement:

F_Ed≤F_Rd,u

F_Rd,u=nF_b,hor,Rd,u

F_b,hor,Rd,u=(k_1α_bf_u,b1dt_w,b1)/(γ_Mu)

For the beam-web bearing factor:

k_1=min1.4(p_1)/(d_0)-1.7; 2.5

k_1=min1.4(70)/(22)-1.7; 2.5=min2.75;2.5=2.5

α_b=min(e_2,b)/(3d_0); (f_ub)/(f_u,b1); 1.0

α_b=min(40)/(3×22); (800)/(410); 1.0=min0.61;1.95;1.0=0.61

Therefore,

F_b,hor,Rd,u=(2.5×0.61×410×20×9.5)/(1.1)×10^(-3)=108 kN

F_Rd,u=4×108=432 kN

F_Ed=175 kN<432 kN

Therefore, bearing of the bolts in the supported beam web is adequate.

2.3 Check 14: Tying Resistance – Supporting Column Web

Figure 2.3

Basic requirement:

F_Ed≤F_Rd,u

The source evaluates the column-web tying resistance from:

F_Rd,u=(8M_pl,Rd,u)/(γ_Mu1-β_1)η_1+1.51-β_1^(0.5)

The plastic resistance per unit length is:

M_pl,Rd,u=(1)/(4)f_u,2t_w,2^(2)

M_pl,Rd,u=0.25×410×13.8^(2)×10^(-3)=19.5 kN⋅mm/mm

Documentation Note: The source labels this result as 19.5 kNm/mm. The unit has been corrected to kN·mm/mm (equivalent to kN) based on the dimensions of the expression. This correction does not affect the numerical resistance calculation or conclusion.

The geometric parameters are:

η_1=(h_p)/(d_2)=(290)/(246.7)=1.18

β_1=(t_p+2s)/(d_2)=(10+2×8)/(246.7)=0.105

Therefore,

F_Rd,u=(8×19.5)/(1.11-0.105)1.18+1.51-0.105^(0.5)=412 kN

F_Ed=175 kN<412 kN

Therefore, the supporting column web is adequate for the tying force. If the column web does not satisfy this criterion, the source states that the column should be strengthened.

