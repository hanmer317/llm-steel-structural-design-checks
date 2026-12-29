> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Example 3; printed pages 252–254; PDF pages 262–264

C032 Documentation

0. Case Information

Case ID: C032 Title: Column Base - RHS Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3 Worked Example: Column bases - Example 3 Source pages: Printed pp. 252-254

1. Problem Definition

1.1 Problem Description

Check the RHS column base for the design forces shown.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The column is a 200 × 100 × 10 mm RHS in S355 steel, centrally located on a 400 × 300 × 20 mm S275 base plate. A concentric design axial force of N_Ed = 900 kN acts through the column, together with a horizontal design shear force of V_Ed=100 kN.

The plan view shows four M20 grade 8.8 holding-down bolts and 6 mm fillet welds at the column-to-base-plate connection. The plan gives the 100 mm RHS dimension within the 400 × 300 mm base plate.

The supporting concrete has f_ck=30 N/mm^(2), and the contact faces of the column and base plate are specified as being in direct bearing.

Additional Information:

For the concrete bearing check, take α=1.5, β_j=(2)/(3). (This information is required because these case-specific assumptions are needed to reproduce the concrete bearing strength consistently with the reference solution.)

2. Reference Solution

2.0 Base Design Using Resistance Tables

For a 400 × 300 × 20 base plate with C30/37 concrete:

According to Reference: SCI P358, Table G.35.

Resistance given in the tables=1269kN>900kN

Therefore the base is adequate.

2.1 Check 1: Required Area

Basic requirement:

A_p≥A_req

Area of base plate:

A_p=h_pb_p=400×300=120000mm^(2)

Design strength of the concrete:

f_cd=(α_ccf_ck)/(γ_M0)=(0.85×30)/(1.5)=17 N/mm^(2)

Assuming α=1.5 and β_j=2/3:

f_jd=αβ_jf_cd=1.5×(2)/(3)×17=17 N/mm^(2)

Area required:

A_req=(N_Ed)/(f_jd)=(900×10^(3))/(17)=52900 mm^(2)

A_p=120000mm^(2)>52900mm^(2)∴O.K.

2.2 Check 2: Effective Area

Figure 2.2.1

Basic requirement:

A_eff=A_req

To calculate the effective area, assume first that there is no overlap.

A_eff=P_colt+2c

Mean wall perimeter:

P_col=2h+b-2t=2200+100-2×10=560 mm

56010+2c=52900=A_req

5600+1120c=52900→c=42mm

To ensure that there is no overlap, c has to be less than half the width between flanges:

(b-2t_f)/(2)=100-2×10/2=40mm<42mm

Therefore the assumption of no overlap is incorrect.

Recalculate c on the basis of a revised effective area.

Figure 2.2.2

A_eff=h+2cb+2c=4c^(2)+2h+bc+hb

Equating the effective area, A_eff, to the required area A_req (from Check 1) gives:

4c^(2)+2200+100c+200×100=52900

c=43mm

Also check that the effective area fits on the base plate:

h_fc+2c=200+2×43=286mm<h_p=400mm

b_fc+2c=100+2×43=186mm<b_p=300mm

Hence the new calculated value of c is valid.

2.3 Check 3: Plate Thickness

t_p,min=csqrt((3f_jdγ_M0)/(f_yp))

Yield strength of the 20 mm plate:

f_yp=265 N/mm^(2)

t_p,min=43sqrt((3×17×1.0)/(265))=19 mm

t_p=20mm>19mm∴O.K.

2.4 Check 4: Welds

Basic requirement:

V_Ed≤F_w,Rdl_w,eff

F_w,Rd=f_vw,da=(f_u)/(sqrt(3) β_wγ_M2)a

F_w,Rd=(410)/(sqrt(3)×0.85×1.25)×0.7×6=936 N/mm

l_w,eff=2l-2s=2100-2×6=176mm

F_w,Rdl_w,eff=936×176×10^(-3)=165kN

V_Ed=100kN<165kN∴O.K.

