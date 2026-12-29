> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3; C.5; printed pages 125–126; PDF pages 133–134

C038 Documentation

0. Case Information

Case ID: C038

Title: Haunched connection with Morris stiffener

Source: SCI P398 – Joints in Steel Construction Moment-resisting Joints to Eurocode 3

Worked Example: C.5

Source pages: Printed pp. 125–126; PDF pp. 133–134

1. Problem Definition

1.1 Problem Description

Morris stiffeners, or other diagonal stiffeners, can be provided to resist high web panel shear forces. In portal frame design the columns are usually a universal beam section and diagonal stiffeners are often found to be necessary, in addition to compression stiffeners.

Figure 1.1

References to clauses, etc. are to BS EN 1993-1-8 and its UK National Annex, unless otherwise stated.

The column is a 686×254×125 UKB in S275. The Morris stiffener is in S275, with overall width b_sg=100 mm.

1.2 Extracted Information from Figure

Figure 1.1:

The column is labelled 686×254×125 UKB, S275, and the rafter is labelled 533×210×92 UKB.

The rafter is connected to the column flange through a bolted end plate and has a haunch beneath it.

The Morris stiffener runs diagonally across the column web panel from the lower connection level at one flange to the upper level at the opposite flange.

The stiffener makes an angle of 55^(∘) with the horizontal, and its thickness is labelled t_s.

A horizontal width of 100 mm is marked at the upper end of the stiffener.

Opposing horizontal arrows indicate the column-web panel shear, labelled V_Ed=1344 kN.

Section A–A shows the stiffener end adjacent to the column flange and web.

The two dimensions in Section A–A share the same outer-edge datum: the 90 mm dimension extends to the web line, while the 75 mm dimension extends to the boundary of the corner cut at the flange.

1.3 Additional Input Data

Adopt a total effective bolt-row tension resistance of 1500 kN and an unstiffened column-web shear resistance of 1280 kN. Design the stiffened web for a shear resistance of at least 1500 kN. (This information is required to establish the resistance increase required from the Morris stiffener.)

Adopt a pair of Morris stiffeners, each 100 mm wide and 10 mm thick, one on each side of the column web, with 8 mm leg length fillet welds to the column flanges and web. (This information is required to define the fixed stiffener and weld details for verification.)

2. Reference Solution

2.1 Dimensions and Properties

2.1.1 Column

For a 686×254×125 UKB in S275:

h_c=677.9 mm, b_c=253.0 mm

t_w,c=11.7 mm, t_f,c=16.2 mm

For S275 and 16 mm<t_f,c≤40 mm:

According to Reference: BS EN 10025-2, Table 7,

f_y,c=R_eH=265 N/mm^(2)

2.1.2 Morris Stiffener

Morris stiffener in S275:

b_sg=100 mm

For S275 and t_s≤16 mm:

According to Reference: BS EN 10025-2, Table 7,

f_y,s=R_eH=275 N/mm^(2)

2.2 Resistances of Stiffened Joint

2.2.1 Moment Resistance

With the Morris stiffener acting as a tension stiffener between bolt rows 1 and 2, the total effective tension resistance of all the bolt rows is 1500 kN.

However, the shear resistance of the unstiffened column web is only 1280 kN and this would limit the moment resistance. The design requirement for the Morris stiffener is to increase the column-web shear resistance to at least 1500 kN.

2.2.2 Shear Resistance of Stiffened Column Web

To achieve a shear resistance at least equal to the total tension resistance, the gross areas of the stiffeners must be such that:

A_sg≥(V_Ed−V_Rd)/(f_ycosθ)

Where:

A_sg=2b_sgt_s

b_sg is the gross width of the stiffener on each side of the column web, 100 mm; t_s is the stiffener thickness.

For this resistance-balancing check, V_Ed is taken as the total bolt-row tension resistance, 1500 kN. This target is distinct from the applied panel shear of 1344 kN shown in Figure 1.1.

V_Rd is the unstiffened column-web shear resistance, 1280 kN. f_y is the weaker yield strength of the stiffener or column, taken as 265 N/mm^(2); θ is the stiffener angle to the horizontal, 55^(∘).

A_sg≥(1500−128010^(3))/(265cos55^(∘))≈1450 mm^(2)

Therefore the minimum required thickness is:

t_s=(A_sg)/(2b_sg)=(1450)/(2×100)=7.25 mm

Therefore, adopt a thickness for the Morris stiffener of t_s=10 mm.

2.3 Weld Design

2.3.1 Stiffener to Column Flange Welds

Provide full strength fillet welds between the Morris stiffeners and column flanges.

a_req=t_s/2=10/2=5 mm

An 8 mm leg length fillet weld provides a throat of:

a=8/sqrt(2)=5.7 mm>5 mm

OK.

2.3.2 Stiffener to Column Web Welds

Provide a nominal fillet weld between the column web and Morris stiffener. Therefore, adopt a weld with a leg length of 8 mm.

