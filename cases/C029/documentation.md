> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Column splices - Example 5; printed pages 231-235; PDF pages 241–245

C029 Documentation

0. Case Information

Case ID: C029

Title: Splices - CHS tension splice

Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3

Worked Example: Column splices - Example 5

Source pages: Printed pp. 231-235

1. Problem Definition

1.1 Problem Description

Check the following connection for the design forces shown.

Design information given with the problem:

Total number of bolts: n=8.

End plates: t_p = 20 mm.

Bolts: M24, grade 8.8.

Material: S275 steel.

Weld: 10 mm leg-length fillet weld.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

Two 273 × 6.3 CHS members in S355 steel are shown on opposite sides of the splice, with a 750 kN tensile force acting away from the splice on each side.

Two 20 mm end plates are shown at the splice. The plan view shows eight bolt positions equally spaced around the CHS, and the end plate has an outside diameter of 480 mm.

The radial distance from the CHS outer face to the bolt centreline is e_1=53.5 mm, and the radial distance from the bolt centreline to the end-plate outer edge is e_2=50 mm.

2. Reference Solution

2.0 Connection Design Using Resistance Tables

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Table G.27,

273 × 6.3 CHS Grade S355 standard connection

Total number of bolts: n=8

End plate thickness: t_p=20 mm

Axial resistance:

N_Rd=943 kN

Applied force:

N_Ed=750 kN

750kN<943kN∴O.K.

Note: the resistance from Table G.27 is conservatively based on the thickest section in the range.

2.1 Check 1: Recommended Detailing Practice

End plates:

t_p≥12 mm, t_p<26 mm, t_p=20 mm∴O.K.

Spacing:

p≥2.5d=60 mm

p=(380π)/(8)=149 mm

p<10d=240 mm∴O.K.

Edge distance:

e_2≥1.2d_0=31 mm, e_2=50 mm∴O.K.

2.2 Check 2: Plate Resistance

Figure 2.2

Basic requirement:

F_Ed≤(t_p^(2)f_y,plateπf_3)/(2γ_M0)

f_3=(1)/(2k_1)k_3+k_3^(2)-4k_1^(0.5)

k_1=ln(r_2)/(r_3) ln=natural logarithm

r_2=(D)/(2)+e_1=(273)/(2)+53.5=190 mm

r_3=(D-t_w)/(2)=(273-6.3)/(2)=133.4 mm

k_1=ln(190)/(133.4)=0.354

k_3=k_1+2=2.354

f_3=(2.354+2.354^(2)-4×0.354^(0.5))/(2×0.354)=6.19

Plateresistance=20^(2)×265×π×6.19/2×1.0×10^(-3)=1030kN

F_Ed=750kN≤1030kN∴O.K.

Note that the resistance in Table G.27 conservatively assumes t=16 mm.

2.3 Check 3: Plate and Bolt Resistance

Figure 2.3

Basic requirement:

F_Ed≤(nF_t,Rd)/(1-1/f_3+1/f_3lnr_1/r_2γ_M0)

From Check 4,

F_t,Rd=203 kN

From Check 2,

f_3=6.19

r_1=(D)/(2)+e_1+e_eff

e_eff=mine_2,1.25e_1=min50,1.25×53.5=50 mm

r_1=(273)/(2)+53.5+50=240 mm

From Check 2,

r_2=190 mm

Boltgroupresistance=8×203/1-1/6.19+1/6.19ln240/190=1061kN

F_Ed=750kN<1061kN∴O.K.

2.4 Check 4: Bolt Group

Basic requirement:

F_Ed≤nF_t,Rd

nF_t,Rd=n(k_2f_ubA_s)/(γ_M2)=8(0.9×800×353)/(1.25)×10^(-3)=1624 kN

F_Ed=750kN<1624kN∴O.K.

2.5 Check 5: Welds

Figure 2.5

Basic requirement:

1t≤acontinuousfullstrengthweld

or

2 N_Ed≤(πDaf_u)/(sqrt(3)β_wγ_M2)

The weld throat is:

a=0.7s=0.7×10=7 mm

t=6.3mm≤7mm∴O.K.

