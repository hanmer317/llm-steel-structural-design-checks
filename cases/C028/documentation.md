> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Column splices - Example 4; printed pages 227-230; PDF pages 237–240

C028 Documentation

0. Case Information

Case ID: C028

Title: Splices - RHS tension splice

Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3

Worked Example: Column splices - Example 4

Source pages: Printed pp. 227-230

1. Problem Definition

1.1 Problem Description

Check the following connection for the design forces shown.

Design information given with the problem:

Total number of bolts: n=6.

End plates: 280 × 310 × 25 mm.

Bolts: M24, grade 8.8.

Material: S275 steel.

Weld: 12 mm leg-length fillet weld.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

Two 200 × 100 × 8.0 RHS members in S355 steel are shown on opposite sides of the splice, with an 800 kN tensile force acting away from the splice on each side.

The splice has two 25 mm end plates. Six bolt positions are arranged in two bolt lines with three positions in each line. The end plate has an overall height h_p=280 mm and width b_p=310 mm.

The horizontal distance from the RHS side face to the adjacent bolt centreline is e_1=55 mm, and the distance from that bolt centreline to the end-plate side edge is e_2=50 mm. The top and bottom vertical edge distances from the plate edge to the nearest bolt row are e_3=50 mm, and the vertical pitch between successive bolt rows is p=90 mm.

2. Reference Solution

2.0 Connection Design Using Resistance Tables

200 × 100 × 8.0 RHS S355 standard connection

Total number of bolts: n=6

End plate thickness: t_p=25 mm

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Table G.29,

N_Rd=809 kN

N_Ed=800 kN

800kN<809kN∴O.K.

Note: the resistance from Table G.29 is conservatively based on the thickest section in the range.

2.1 Check 1: Recommended Detailing Practice

End plates:

t_p≥12 mm, t_p<26 mm, t_p=25 mm∴O.K.

Bolts:

n≤(2h)/(p)+2=(2×200)/(90)+2=6.4,  n=6≥4  O.K.

Spacing:

p≥2.5d=2.5×24=60 mm

Documentation Note: The source prints 2.5d = 48 mm for the M24 bolts. This has been corrected to 2.5d = 60 mm. This correction does not affect the detailing conclusion because the provided pitch is p = 90 mm.

Edge distance:

e_2≥1.2d_0=31 mm, e_2=50 mm

Edge distance:

e_3≥1.2d_0=31 mm, e_3=50 mm∴O.K.

2.2 Check 2: Complete End Plate Yielding - Not Applicable

Not applicable because the end plate is within the recommended detailing rules.

2.3 Check 3: Plate and Bolt Resistance

Figure 2.3

Basic requirement:

F_Ed≤F_Rd

F_Rd=(t_p^(2)1+δαn)/(K)

e_eff=mine_2,1.25e_1=min50,1.25×55=50 mm

δ=1-(d_0)/(p)=1-(26)/(90)=0.711

K=(4e_1-d/2+t10^(3))/(f_y,platep)

K=(455-24/2+8.010^(3))/(265×90)=8.55

α=(KF_t,Rd)/(t_p^(2))-1(e_eff+d/2)/(δe_eff+e_1+t)

α=(8.55×203)/(25^(2))-1(50+24/2)/(0.71150+55+8.0)=1.374

F_Rd=25^(2)1+0.711×1.374×6/8.55=867kN

F_Ed=800kN<867kN∴O.K.

Note that the resistances in Table G.29 conservatively assume t=16 mm.

2.4 Check 4: Bolt Group

Figure 2.4

Basic requirement:

F_Ed≤nF_t,Rd

nF_t,Rd=n(k_2f_ubA_s)/(γ_M2)

nF_t,Rd=6(0.9×800×353)/(1.25)×10^(-3)=1218 kN

F_Ed=800kN<1218kN∴O.K.

2.5 Check 5: Welds

Figure 2.5

Basic requirement:

t≤a (continuous full-strength weld)

or

N_Ed≤2ha×1.225×(f_u)/(sqrt(3) β_wγ_M2)

The weld throat is:

a=0.7s=0.7×12=8.4 mm

t=8.0 mm≤8.4 mm∴O.K.

