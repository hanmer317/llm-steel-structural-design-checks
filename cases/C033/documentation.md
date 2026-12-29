> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Example 4; printed pages 255–257; PDF pages 265–267

C033 Documentation

0. Case Information

Case ID: C033 Title: Column Base - CHS Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3 Worked Example: Column bases - Example 4 Source pages: Printed pp. 255-257

1. Problem Definition

1.1 Problem Description

Check the CHS column base for the design forces shown.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The column is a 273 × 10 mm CHS, centrally located on a 400 × 400 × 20 mm S275 base plate. A concentric design axial force of N_Ed = 1400 kN acts through the column, together with a horizontal design shear force of V_Ed=100 kN.

The plan view shows four M20 grade 8.8 holding-down bolts and 6 mm fillet welds around the CHS-to-base-plate connection.

The supporting concrete has f_ck=30 N/mm^(2), and the contact faces of the column and base plate are specified as being in direct bearing.

Additional Information:

For the concrete bearing check, take α=1.5, β_j=(2)/(3). (This information is required because these case-specific assumptions are needed to reproduce the concrete bearing strength consistently with the reference solution.)

2. Reference Solution

2.0 Base Design Using Resistance Tables

For a 400 × 400 × 20 base plate with C30 concrete:

According to Reference: SCI P358, Table G.33.

Resistance given in the tables = 1376 kN < 1400 kN

Documentation Note: The source prints 1376 kN > 1400 kN and concludes that the base is adequate. The comparison is corrected to 1376 kN < 1400 kN, so the preliminary resistance-table check is inadequate; the subsequent detailed manual verification is retained.

Therefore, the base is inadequate based on the resistance-table check.

2.1 Check 1: Required Area

Basic requirement:

A_p≥A_req

Area of base plate:

A_p=h_pb_p=400×400=160000mm^(2)

Design compressive strength of the concrete:

f_cd=(α_ccf_ck)/(γ_c)=(0.85×30)/(1.5)=17 N/mm^(2)

Assuming α=1.5 and β_j=2/3:

f_jd=αβ_jf_cd=1.5×(2)/(3)×17=17 N/mm^(2)

Area required:

A_req=(N_Ed)/(f_jd)=(1400×10^(3))/(17)=82400 mm^(2)

A_p=160000mm^(2)>82400mm^(2)∴O.K.

2.2 Check 2: Effective Area

Figure 2.2

Basic requirement:

A_eff=A_req

To calculate the effective area, assume first that there is no overlap.

A_eff=πd−tt+2c

π273−1010+2c=82400=A_req

526πc=82400−2630π

To ensure that there is no overlap, c has to be less than half the internal diameter:

(d−2t)/(2)=273−2×10/2=126.5mm>45mm

Therefore the assumption that there is no overlap is correct.

To check that the effective area fits on the base plate:

d+2c=273+2×45=363mm<400mm

Therefore the calculated value of c is valid.

2.3 Check 3: Plate Thickness

t_p,min=csqrt((3f_jdγ_M0)/(f_yp))

Yield strength of the 20 mm plate:

f_yp=265 N/mm^(2)

t_p,min=45sqrt((3×17×1.0)/(265))=20 mm

t_p=20mm≥20mm∴O.K.

2.4 Check 4: Welds

Basic requirement:

V_Ed≤F_w,Rdl_w,eff

F_w,Rd=f_vw,da=(f_u)/(sqrt(3) β_wγ_M2)a

F_w,Rd=(410)/(sqrt(3)×0.85×1.25)×0.7×6=936 N/mm

Conservatively assume 25% of the circumference is effective.

l_w,eff=2(πd)/(4)=2(π×273)/(4)=429 mm

F_w,Rdl_w,eff=936×429×10^(−3)=402kN

V_Ed=100kN<402kN∴O.K.

