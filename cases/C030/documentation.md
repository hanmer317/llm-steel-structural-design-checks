> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Column bases - Example 1; printed pages 246-248; PDF pages 256–258

C030 Documentation

0. Case Information

Case ID: C030

Title: Column Base - I-section column - No overlap

Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3

Worked Example: Column bases - Example 1

Source pages: Printed pp. 246-248

1. Problem Definition

1.1 Problem Description

Check the column base for the design forces shown.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

A 305 × 305 × 137 UKC in S355 steel is supported on a 600 × 600 × 50 mm base plate in S275 steel.

A vertical design force N_Ed=4300 kN acts through the column centreline, and a horizontal design force V_Ed=100 kN acts at the base-plate level.

Four M24 grade 8.8 holding-down bolts are shown near the four corners of the base plate.

The plan view shows 8 mm fillet welds at the column-to-base-plate connection, with a 100 mm nominal weld length indicated in the central web region.

The concrete strength is f_ck=30 N/mm².

The contact faces of the column and the base plate are in direct bearing.

Additional Information:

For the bearing-strength calculation, adopt α=1.5 and β_j=2/3. (This information is required to reproduce the bearing strength and required base-plate area consistently with the reference solution.)

2. Reference Solution

2.0 Base Design Using Resistance Tables

For a 600 × 600 × 50 base plate with C30/37 concrete:

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Table G.32,

Resistancegiveninthetables=4461kN>4300kN

Therefore the base is adequate.

2.1 Check 1: Required Area

Basic requirement:

A_p≥A_req

Area of base plate:

A_p=h_pb_p=600×600=360000mm^(2)

Design compressive strength of the concrete:

f_cd=(α_ccf_ck)/(γ_c)=(0.85×30)/(1.5)=17 N/mm^(2)

f_jd=αβ_jf_cd

Assuming α=1.5 and β_j=2/3:

f_jd=αβ_jf_cd=1.5×(2)/(3)×17=17 N/mm^(2)

Area required:

A_req=(N_Ed)/(f_jd)=(4300×10^(3))/(17)=253000 mm^(2)

A_p=360000mm^(2)>253000mm^(2)∴O.K.

2.2 Check 2: Effective Area

Figure 2.2

Basic requirement:

A_eff=A_req

To calculate the effective area, assume first that there is no overlap.

A_eff=4c^(2)+cP_col+A_col

Column perimeter:

P_col=1820 mm

Area of column:

A_col=17400 mm^(2)

4c^(2)+1820c+17400=253000=A_req

c=105mm

To check that there is no overlap, c has to be less than half the depth between flanges:

(h−2t_f)/(2)=320.5−2×21.7/2=138.6mm>105mm

Therefore the assumption that there is no overlap is correct.

To check that the effective area fits on the base plate:

h+2c=320.5+2×105=530.5mm<600mm

b+2c=309.2+2×105=519.2mm<600mm

Therefore the calculated value of c is valid.

2.3 Check 3: Plate Thickness

t_p,min=csqrt((3f_jdγ_M0)/(f_yp))

Yield strength of the 50 mm plate:

f_yp=255 N/mm^(2)

t_p,min=105sqrt((3×17×1.0)/(255))=47 mm

t_p=50mm>47mm∴O.K.

2.4 Check 4: Welds

Basic requirement:

V_Ed≤F_w,Rdl_w,eff

F_w,Rd=f_vw,da=(f_u)/(sqrt(3) β_wγ_M2)a

F_w,Rd=(410)/(sqrt(3)×0.85×1.25)×0.7×8=1248 N/mm

l_w,eff=2l−2s=2100−2×8=168mm

F_w,Rdl_w,eff=1248×168×10^(−3)=210kN

V_Ed=100kN<210kN∴O.K.

