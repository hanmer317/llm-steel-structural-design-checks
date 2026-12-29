> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Example 2; printed pages 249–251; PDF pages 259–261

C031 Documentation

0. Case Information

Case ID: C031 Title: Column base - I-section column - With overlap Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3 Worked Example: Column bases - Example 2 Source pages: Printed pp. 249-251

1. Problem Definition

1.1 Problem Description

Check the column base for the design forces shown.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The column is a 305 × 305 × 283 UKC in S355 steel, centrally located on an 800 × 800 × 90 mm S275 base plate. A concentric design axial force of N_Ed = 9000 kN acts through the column, together with a horizontal design shear force of V_Ed=115 kN.

The plan view shows four M36 grade 8.8 holding-down bolts and 8 mm fillet welds at the column-to-base-plate connection. A 150 mm horizontal dimension is shown along the column web, centred on the column centreline.

The supporting concrete has f_ck=30 N/mm^(2), and the contact faces of the column and base plate are specified as being in direct bearing.

Additional Information:

For the concrete bearing check, take α=1.5, β_j=(2)/(3). (This information is required because these case-specific assumptions are needed to reproduce the concrete bearing strength consistently with the reference solution.)

2. Reference Solution

2.0 Base Design Using Resistance Tables

For an 800 × 800 × 90 base plate with C30/37 concrete:

According to Reference: SCI P358, Table G.32.

Resistance given in the tables=8164kN<9000kN→unsatisfactory

Although the resistance tables indicate that the base is inadequate, the table values are calculated using the smallest section in any serial size and are therefore conservative for heavier columns in the range. A higher resistance may be obtained for a heavier column if the design is completed manually, as demonstrated in the following calculations.

2.1 Check 1: Required Area

Basic requirement:

A_p≥A_req

Area of base plate:

A_p=h_pb_p=800×800=640000mm^(2)

Design compressive strength of the concrete:

f_cd=(α_ccf_ck)/(γ_M0)=(0.85×30)/(1.5)=17 N/mm^(2)

Assuming α=1.5 and β_j=2/3:

f_jd=αβ_jf_cd=1.5×(2)/(3)×17=17 N/mm^(2)

Area required:

A_req=(N_Ed)/(f_jd)=(9000×10^(3))/(17)=529000 mm^(2)

A_p=640000mm^(2)>529000mm^(2)∴O.K.

2.2 Check 2: Effective Area

Basic requirement:

A_eff=A_req

To calculate the effective area, assume first that there is no overlap.

A_eff=4c^(2)+cP_col+A_col

Column perimeter:

P_col=1940 mm

Area of column:

A_col=36000 mm^(2)

4c^(2)+1940c+36000=529000=A_req

c=184mm

To ensure that there is no overlap, c has to be less than half the depth between flanges:

(h-2t_f)/(2)=365.3-2×44.1/2=138.6mm<184mm

Therefore the assumption of no overlap is incorrect.

Recalculate c on the basis of a revised effective area as shown in Figure 7.3(iii).

A_eff=h+2cb+2c=4c^(2)+2h+bc+hb

Equating the effective area, A_eff, to the required area A_req (from Check 1) gives:

4c^(2)+2365.3+322.2c+365.3×322.2=529000

c=192mm

Also check that the effective area fits on the base plate:

h+2c=365.3+2×192=749.3mm<h_p=800mm

b+2c=322.3+2×192=706.3mm<b_p=800mm

Hence the new calculated value of c is valid.

2.3 Check 3: Plate Thickness

t_p,min=csqrt((3f_jdγ_M0)/(f_yp))

Yield strength of the 90 mm plate:

f_y,p=235 N/mm^(2)

t_p,min=192sqrt((3×17×1.0)/(235))=89 mm

t_p=90mm>89mm∴O.K.

2.4 Check 4: Welds

Basic requirement:

V_Ed≤F_w,Rdl_w,eff

F_w,Rd=f_vw,da=(f_u)/(sqrt(3) β_wγ_M2)a

F_w,Rd=(410)/(sqrt(3)×0.85×1.25)×0.7×8=1248 N/mm

l_w,eff=2l-2s=2150-2×8=268mm

F_w,Rdl_w,eff=1248×268×10^(-3)=334kN

V_Ed=115kN<334kN∴O.K.

