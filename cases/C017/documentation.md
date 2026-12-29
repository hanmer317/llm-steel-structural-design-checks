> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Partial depth end plates Example 2; printed pages 44–49; PDF pages 54–59

C017 Documentation

0. Case Information

Case ID: C017

Title: Partial depth end plate beam to column web tying resistance

Source: SCI P358 – Joints in Steel Construction Simple Joints to Eurocode 3

Worked Example: Partial depth end plates Example 2

Source pages: Printed pp. 44–49; PDF pp. 54–59

1. Problem Definition

1.1 Problem Description

Check the following beam to column joint for the tying force shown.

Figure 1.1

Design Information:

Bolts: M20 8.8 at 90 mm cross centres.

End plates: 150×10 mm.

Welds: 6 mm leg length fillet welds.

Material: All S275.

Use the applicable SCI P358 design procedures and the British Eurocode and UK National Annex provisions adopted in that publication.

1.2 Extracted Information from Figure

Figure 1.1:

The supported beam is labelled 406×178×74 UKB in grade S275, and the supporting column is labelled 305×305×137 UKC in grade S275.

The elevation and plan views show the beam connected to the column web through a partial depth end plate.

A tying force of 175 kN acts along the beam axis, pulling the beam away from the column.

The end plate has four bolt rows arranged vertically.

Its top edge is 50 mm below the top surface of the beam, and the uppermost bolt row is centred 40 mm below this edge.

The remaining three bolt rows are positioned successively below the uppermost row at a vertical centre-to-centre spacing of 70 mm.

The bottom edge of the end plate is 40 mm below the centre of the lowermost bolt row.

The plan view shows two bolt lines on opposite sides of the beam web, with a transverse centre-to-centre spacing of 90 mm.

The weld symbol in the plan view indicates a fillet weld with a leg length of 6 mm connecting the end plate to the beam web.

1.3 Additional Input Data

Adopt the conservative assumption that no washers are used. (This information is required to determine the bearing width used in the end-plate T-stub resistance calculation.)

2. Reference Solution

2.1 Connection Design Using Resistance Tables

Figure 2.1

Supported beam: 406×178×74 UKB, grade S275. Supporting column: 305×305×137 UKC, grade S275. Tying force: 175 kN.

End plate: 150×10 mm. Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. Weld: 6 mm leg length fillet welds.

According to Reference: SCI P358, Table G.4,

F_Rd=381 kN

F_Ed=175 kN<381 kN

The beam side of the connection is adequate. O.K.

Notes:

(1) The tying resistance of the connection given in the Tables is the least of the values obtained from Checks 11, 12 and 13.

(2) The column web must also be checked for web bending as shown in Check 14.

2.2 Summary of Full Design Checks

Table 2.2 Summary of full design checks for Example 2

Sheet | Check | 406 UKB S275 resistance | Design force | 305 UKC S275 resistance | Design force

4 | 11 Plate and bolts | 381 kN | 175 kN | Not applicable | —

5 | 12 Supported beam web | 1027 kN | 175 kN | Not applicable | —

5 | 13 Welds | Full strength welds adopted not critical | — | Not applicable | —

5–6 | 14 Column web | Not applicable | — | 405 kN | 175 kN

2.3 Connection Design Following the Design Procedures

2.3.1 Check 11 Tying Resistance Plates and Bolts

Resistance of end plate.

Figure 2.3.1.1

Basic requirement:

F_Ed≤minF_Rd,u,1;F_Rd,u,2;F_Rd,u,3

F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)

∑l_eff=2e_1A+n_1−1p_1A

e_1A=e_1 but e_1A≤0.5p_3−t_w,b1−2asqrt(2)+(d_0)/(2)

0.590−9.5−2×4.24sqrt(2)+(22)/(2)=45.3 mm

Therefore, e_1A=40 mm.

p_1A=p_1 but p_1A≤p_3−t_w,b1−2asqrt(2)+d_0

p_3−t_w,b1−2asqrt(2)+d_0=90−9.5−2×4.24sqrt(2)+22=90.5 mm

Therefore, p_1A=70 mm.

∑l_eff=2×40+4−1×70=290 mm

M_pl,1,Rd,u=(0.25∑l_efft_p^(2)f_u,p)/(γ_M,u)

M_pl,1,Rd,u=(0.25×290×10^(2)×410)/(1.1)×10^(−6)=2.7 kNm

m=(p_3−t_w,b1−2×0.8asqrt(2))/(2)

m=(90−9.5−2×0.8×4.24sqrt(2))/(2)=35.4 mm

n=mine_2;1.25m=min30;44.3=30 mm

Assuming no washer is used, d_w is taken as the width across points from Table G.66.

According to Reference: SCI P358, Table G.66,

e_w=(d_w)/(4)=(33)/(4)=8.25 mm

F_Rd,u,1=(8×30−2×8.25×2.7×10^(6))/(2×35.4×30−8.2535.4+30)×10^(−3)

F_Rd,u,1=381 kN

F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)

M_pl,2,Rd,u=M_pl,1,Rd,u=2.7 kNm

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN

F_Rd,u,2=(2×2.7×10^(6)+30×8×160×10^(3))/(35.4+30)×10^(−3)=670 kN

F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

Figure 2.3.1.2

minF_Rd,u,1;F_Rd,u,2;F_Rd,u,3=min381;670;1280=381 kN

F_Ed=175 kN<381 kN

O.K.

2.3.2 Check 12 Tying Resistance Supported Beam

Resistance of the beam web.

Figure 2.3.2

Basic requirement:

F_Ed≤F_Rd

F_Rd=(t_w,b1h_pf_u,b1)/(γ_M,u)=(9.5×290×410)/(1.1)×10^(−3)=1027 kN

F_Ed=175 kN<1027 kN

O.K.

2.3.3 Check 13 Tying Resistance Welds

Resistance of fillet welds connecting end plate to beam web.

Basic requirement:

a≥0.40t_w,b1

Throat thickness:

0.40t_w,b1=0.40×9.5=3.8 mm

a=4.24 mm>3.8 mm

O.K.

2.3.4 Check 14 Tying Resistance Supporting Column Web

Basic requirement:

F_Ed≤F_Rd

Figure 2.3.4

F_Rd=(8M_pl,Rd,u)/(1−β_1)η_1+1.5sqrt(1−β_1)sqrt(1−γ_1)

M_pl,Rd,u=(f_u,2t_w,2^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm

Documentation Note: The source labels M_pl,Rd,u=17.7 as kNm/mm. The unit is corrected to kN mm/mm: f_ut_w^(2)/4γ_M,u is the plastic moment resistance per unit width, and the displayed conversion uses 10^(−3) rather than 10^(−6). The adopted numerical value, force resistance and adequacy conclusion are unchanged.

β_1=(p_3)/(d_2)=(90)/(246.7)=0.365

γ_1=(d_0)/(d_2)=(22)/(246.7)=0.089

η_1=(n_1−1p_1−n_1d_0/2)/(d_2)=(4−170−4×22/2)/(246.7)=0.673

F_Rd=(8×17.7)/(1−0.365)0.673+1.5sqrt(1−0.365)sqrt(1−0.089)

F_Rd=405 kN

F_Ed=175 kN<405 kN

O.K.

