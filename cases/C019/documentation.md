> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Full depth end plates Example 1; printed pages 97–101; PDF pages 107–111

C019 Documentation

0. Case Information

Case ID: C019

Title: Full depth end plate beam to column

Source: SCI P358 – Joints in Steel Construction Simple Joints to Eurocode 3

Worked Example: Full depth end plates Example 1

Source pages: Printed pp. 97–101; PDF pp. 107–111

1. Problem Definition

1.1 Problem Description

Check the following beam to column joint for the design forces shown. Yellow pages are used for the initial selection of the connection detail.

Figure 1.1

Design Information:

Bolts: M20 8.8 at 90 mm cross centres.

End plates: 150×10 mm.

Web welds: 6 mm leg length fillet weld.

Flange welds: 6 mm leg length fillet weld (assumed).

Material: All S275.

According to Reference: SCI P358, Table G.11,

Use the applicable SCI P358 design procedures and the British Eurocode and UK National Annex provisions adopted in that publication.

1.2 Extracted Information from Figure

Figure 1.1:

The supported beam is labelled 406×178×74 UKB in grade S275, and the supporting column is labelled 305×305×137 UKC in grade S275.

The elevation and plan views show the beam connected to the column web through a full depth end plate.

A vertical design shear force of 400 kN is shown acting upwards at the connection.

The end plate has four bolt rows arranged vertically.

The uppermost bolt row is centred 90 mm below the top surface of the beam.

The remaining three bolt rows are positioned successively below the uppermost row at a vertical centre-to-centre spacing of 70 mm.

The plan view shows two bolt lines on opposite sides of the beam web, with a transverse centre-to-centre spacing of 90 mm.

The weld symbol in the plan view indicates a fillet weld with a leg length of 6 mm connecting the end plate to the beam web.

1.3 Additional Input Data

The connection is not near the top of the column. (This information is required to determine the upper effective shear length used in the supporting-column web shear check.)

2. Reference Solution

2.1 Joint Design Using Resistance Tables

Figure 2.1

Supported beam: 406×178×74 UKB, S275. End plate: 150×10 mm. Web welds: 6 mm leg length fillet weld. Flange welds: 6 mm leg length fillet weld (assumed). Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts.

According to Reference: SCI P358, Table G.11 in the Yellow pages,

F_Rd=602 kN>400 kN

Web thickness of supporting column:

t_w,2=13.8 mm

Minimum support thickness:

5.7 mm<13.8 mm

Joint is adequate.

2.2 Summary of Full Design Checks

Table 2.2 Summary of full design checks for Example 1

Sheet | Check | 406 UKB S275 resistance | Design force | 305 UKC S275 resistance | Design force

4 | 1 Recommended detailing | All recommendations adopted | — | — | —

4 | 2 Supported beam welds | Full strength welds provided to web | — | — | —

— | 3 | Not applicable | — | Not applicable | —

4 | 4 Beam web in shear | 664 kN | 400 kN | Not applicable | —

— | 5 6 7 | Not applicable | — | Not applicable | —

4 | 8 Bolt group | 602 kN | 400 kN | Not applicable | —

— | 9 | Not applicable | — | Not applicable | —

5 | 10 Supporting column shear and bearing | Not applicable | — | 749 kN | 400 kN total

Documentation Note: The source summary labels the supporting member as a “supporting beam” in Checks 8 and 10, although the problem specifies a supporting column. The labels have been aligned with the column connection shown in Figure 1.1. No input, resistance or conclusion changes. For Check 10, the source lists the total 400 kN shear; the detailed comparison remains V_Ed/2=200 kN per shear plane.

2.3 Connection Design Following the Design Procedures

2.3.1 Check 1 Recommended Detailing Practice

End plate: 150×10 mm thick. Web bolts: 20 mm diameter at 90 mm cross centres.

2.3.2 Check 2 Supported Beam Welds

Resistance of fillet welds connecting end plate to beam web. Web welds are designed as full strength.

Basic requirement for S275 supported beam:

a≥0.40t_w,b1

0.40×9.5=3.8 mm

a=4.24 mm≥3.8 mm

OK.

2.3.3 Check 4 Supported Beam Web in Shear

Shear resistance of beam web at the end plate.

Basic requirement:

V_Ed≤V_c,Rd

V_c,Rd=(A_vf_y,b1)/(sqrt(3)γ_M0)

Shear area of beam web:

A_v=A_b1−2b_b1t_f,b1+t_w,b1+2r_b1t_f,b1

A_v=9450−2×179.5×16+9.5+2×10.2×16=4184 mm^(2)

t_f,b1=16 mm, hence f_y,b1=275 N/mm^(2).

V_c,Rd=(4184×275)/(sqrt(3)×1.0)×10^(−3)=664 kN

V_Ed=400 kN<664 kN

OK.

2.3.4 Check 8 Connection Bolt Group

Basic requirement:

V_Ed≤F_Rd

Shear resistance of a single bolt:

F_v,Rd=(α_vf_ubA)/(γ_M2)

For M20 8.8 bolts:

F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94 kN

Bearing resistance of a single bolt:

F_b,Rd=minF_b,Rd,p;F_b,Rd,2

F_b,Rd,p=(k_1,pα_b,pf_u,pdt_p)/(γ_M2)

F_b,Rd,2=(k_1,2α_b,2f_u,2dt_2)/(γ_M2)

Bearing on the end plate:

k_1,p=min2.8(e_2)/(d_0)−1.7;2.5

k_1,p=min2.8(30)/(22)−1.7;2.5=min2.12;2.5=2.12

α_b,p=min(p_1)/(3d_0)−(1)/(4);(f_ub)/(f_u,p);1.0

α_b,p=min(70)/(3×22)−0.25;(800)/(410);1.0

α_b,p=min0.81;1.95;1.0=0.81

F_b,Rd,p=(2.12×0.81×410×20×10)/(1.25)×10^(−3)=113 kN

Bearing on the supporting column: The thickness of the web of the supporting column is thicker than the end plate, the edge and end distances and bolt spacings are equal or larger than those in the end plate and the ultimate strength of the supporting column is the same as the ultimate strength in the end plate. Therefore the bearing resistance of the supporting column will be greater than that obtained for the end plate.

Documentation Note: The source compares the supporting column and end plate by stating that their yield strengths are the same. This has been corrected to their ultimate strengths, because the bearing equations use f_u=410 N/mm^(2) for both S275 components; the subsequent column shear check uses the thickness-dependent yield strength 265 N/mm^(2). No bearing resistance or adequacy conclusion changes.

0.8F_v,Rd=0.8×94=75.2 kN

F_b,Rd=113 kN

0.8F_v,Rd<F_b,Rd, therefore:

F_Rd=0.8nF_v,Rd

F_Rd=0.8×94×8=602 kN

V_Ed=400 kN<602 kN

OK.

2.3.5 Check 10 Supporting Column Shear and Bearing

Local shear resistance of column web supporting the beam. Basic requirement:

(V_Ed)/(2)≤V_Rd,min

Shear resistance of supporting column web:

V_Rd,min=min(A_vf_y,2)/(sqrt(3)γ_M0);(A_v,netf_u,2)/(sqrt(3)γ_M2)

Shear area of gross section:

A_v=e_t+n_1−1p_1+e_bt_2

e_t=mine_1,t;5d=5×20=100 mm

Since the connection is not near the top of the column, e_1,t is not applicable.

e_b=minp_3/2;5d=min90/2;5×20=45 mm

A_v=100+4−1×70+45×13.8=4899 mm^(2)

t_f,c=21.7 mm, hence f_y,2=265 N/mm^(2).

Documentation Note: The source writes f_y,b1=265 N/mm^(2) in this supporting-column check. The subscript is corrected to f_y,2, identifying the supporting column rather than the supported beam. The adopted 265 N/mm^(2) value and all numerical results are unchanged. The source phrase “supporting beam web” is likewise corrected to “supporting column web”.

Therefore the shear resistance of the gross section is:

(A_vf_y,2)/(sqrt(3)γ_M0)=(4899×265)/(sqrt(3)×1.0)×10^(−3)=749 kN

Shear area of net section:

A_v,net=A_v−n_1d_0t_2

A_v,net=4899−4×22×13.8=3685 mm^(2)

Therefore the shear resistance of the net section is:

(A_v,netf_u,2)/(sqrt(3)γ_M2)=(3685×410)/(sqrt(3)×1.1)×10^(−3)=793 kN

Here the source uses γ_M2=1.1 for ultimate resistance of the steel cross section, as specified in SCI P358 Check 10; the bolt resistance in Check 8 uses γ_M2=1.25.

V_Rd,min=min749;793=749 kN

(V_Ed)/(2)=(400)/(2)=200 kN<749 kN

OK.

