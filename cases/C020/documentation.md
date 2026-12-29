> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Full depth end plates Example 2; printed pages 102–107; PDF pages 112–117

C020 Documentation

0. Case Information

Case ID: C020

Title: Full depth end plate beam to column tying resistance

Source: SCI P358 – Joints in Steel Construction Simple Joints to Eurocode 3

Worked Example: Full depth end plates Example 2

Source pages: Printed pp. 102–107; PDF pp. 112–117

1. Problem Definition

1.1 Problem Description

Check the following beam to column connection for the tying force shown.

Figure 1.1

Design Information:

Bolts: M20 8.8 at 90 mm cross centres.

End plates: 150×10 mm.

Web welds: 6 mm fillet.

Flange welds: 6 mm fillet assumed – see Check 13.

Material: All S275.

Use the applicable SCI P358 design procedures and the British Eurocode and UK National Annex provisions adopted in that publication.

1.2 Extracted Information from Figure

Figure 1.1:

The supported beam is labelled 406×178×74 UKB in grade S275, and the supporting column is labelled 305×305×137 UKC in grade S275.

The elevation and plan views show the beam connected to the column web through a full depth end plate.

A tying force of 350 kN acts along the beam axis, pulling the beam away from the column.

The end plate has four bolt rows arranged vertically.

The uppermost bolt row is centred 90 mm below the top surface of the beam.

The remaining three bolt rows are positioned successively below the uppermost row at a vertical centre-to-centre spacing of 70 mm.

The plan view shows two bolt lines on opposite sides of the beam web, with a transverse centre-to-centre spacing of 90 mm.

The weld symbol in the plan view indicates a fillet weld with a leg length of 6 mm connecting the end plate to the beam web.

1.3 Additional Input Data

Adopt fillet welds on both sides of each beam flange connecting it to the end plate. (This information is required to determine the flange-weld resistance.)

Adopt the conservative assumption that no washers are used. (This information is required to determine the bearing width used in the end-plate T-stub resistance calculation.)

2. Reference Solution

2.1 Connection Design Using Resistance Tables

Figure 2.1

End plate: 150×10 mm. Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. Weld: 6 mm fillet web weld; 6 mm fillet flange weld assumed – see Check 13.

According to Reference: SCI P358, Resistance Table G.11,

F_Rd=515 kN

F_Ed=350 kN<515 kN

The beam side of the connection is adequate.

Notes:

(1) The tying resistance of the connection given in the tables in the yellow pages is the least of the values obtained from Checks 11 and 12.

(2) The flange weld size must be determined by calculation, or a full strength weld provided.

(3) The resistance of the column web must also be checked as shown in Check 14.

2.2 Summary of Full Design Checks

Table 2.2 Summary of full design checks for Example 2

Sheet | Check | 406 UKB S275 resistance | Design force | 305 UKC S275 resistance | Design force

4 | 11 Plate and bolts | 517 kN | 350 kN | Not applicable | —

5 | 12 Supported beam web | 1348 kN | 350 kN | Not applicable | —

5 | 13 Welds | 293 kN | 175 kN per flange | Not applicable | —

6 | 14 Supporting column web | Not applicable | — | 404 kN | 350 kN

2.3 Connection Design Following the Design Procedures

2.3.1 Check 11 Tying Resistance Plate and Bolts

Resistance of end plate. Basic requirement:

F_Ed≤minF_Rd,u,1;F_Rd,u,2;F_Rd,u,3

Mode 1:

F_Rd,u,1=(8n−2e_wM_pl,Rd,u)/(2mn−e_wm+n)

Force assumed in flange:

350/2=175 kN

Length of weld around flange is approximately:

2×180=360 mm

Load per unit length:

175/360=0.49 kN/mm

According to Reference: SCI P358, Table G.64,

A 6 mm fillet weld will be adequate 1.15 kN/mm. Therefore, assuming a 6 mm fillet weld to the flange:

m_1,t=90−t_f,b1−0.8s=90−16−0.8×6=69.2 mm

m=(p_3−t_w,b1−2×0.8asqrt(2))/(2)

m=(90−9.5−2×0.8×4.2sqrt(2))/(2)=35.5 mm

l_eff=l_eff,t+n_1−1p_1+l_eff,b

l_eff,t=maxα_tm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)

λ_1,t=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

λ_2,t=(m_1,t)/(m+e_2)=(69.2)/(35.5+30)=1.06

Documentation Note: The source labels the denominators of λ_2,t and λ_2,b as m+e_1, although its numerical substitutions use 35.5+30. Both denominators are corrected to m+e_2, consistent with Figure 7 and the adopted transverse edge distance e_2=30 mm. This notation correction does not change the numerical substitutions; the separate bottom-distance correction is recorded below.

According to Reference: SCI P358, Figure 7,

From Figure 7, α_t=5.2.

l_eff,t=max5.2×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)

l_eff,t=max95;90=95 mm

l_eff,b=maxα_bm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)

m_1,b=h_b1−t_f,b1−90−n_1−1p_1−0.8asqrt(2)

m_1,b=412.8−16−90−4−170−0.8×4.2sqrt(2)=92.0 mm

λ_1,b=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

λ_2,b=(m_1,b)/(m+e_2)=(92.0)/(35.5+30)=1.40

Documentation Note: The source calculates m_1,b=108 mm without subtracting the bottom-flange thickness. Figure 7 defines this distance from the flange face, allowing for the weld; the corrected expression includes t_f,b1=16 mm and gives m_1,b=92.0 mm and λ_2,b=1.40 instead of 1.65. Figure 7 still gives approximately α_b=5, so l_eff,b=90 mm and the subsequent adopted resistances and adequacy conclusion remain unchanged.

According to Reference: SCI P358, Figure 7,

From Figure 7, α_b=5.

l_eff,b=max5×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)

l_eff,b=max88;90=90 mm

l_eff=95+4−1×70+90=395 mm

M_pl,Rd,u=(0.25∑l_eff,1t_p^(2)f_u,p)/(γ_M,u)

M_pl,Rd,u=(0.25×395×10^(2)×410)/(1.1)×10^(−6)=3.68 kNm

Assuming no washer is used, d_w is taken as the width across points from Table G.66.

According to Reference: SCI P358, Table G.66,

e_w=(d_w)/(4)=(33)/(4)=8.25 mm

n=e_min but n≤1.25m

e_min=mine_2;e_2,c, but e_2,c is not relevant when the connection is to the web.

e_min=e_2=30 mm, 1.25m=44 mm

n=30 mm

F_Rd,u,1=(8×30−2×8.25×3.68×10^(6))/(2×35.5×30−8.2535.5+30)×10^(−3)=517 kN

Mode 2:

F_Rd,u,2=(2M_pl,Rd,u+n∑F_t,Rd,u)/(m+n)

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN

F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN

Mode 3:

F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

minF_Rd,u,1;F_Rd,u,2;F_Rd,u,3=min517;699;1280=517 kN

F_Ed=350 kN<517 kN

O.K.

2.3.2 Check 12 Tying Resistance Supported Beam Web

Resistance of the beam web. Basic requirement:

F_Ed≤F_Rd,u

F_Rd,u=(t_w,b1h_b1−2t_f,b1f_u,b1)/(γ_M,u)

F_Rd,u=(9.5412.8−2×16×410)/(1.1)×10^(−3)=1348 kN

F_tie=350 kN<1348 kN

OK.

2.3.3 Check 13 Tying Resistance Welds

For the flush end plate the flange welds are designed for the applied tying force, and the web welds are designed for the applied shear force. In this example, the end plate is welded on both sides of the beam flange.

The web welds are full strength, as verified in Example 1, Check 2. OK.

According to Reference: SCI P358, Full depth end plates Example 1, Check 2,

For the flange welds, 6 mm fillet welds were assumed, therefore:

a=(6)/(sqrt(2))=4.24 mm

For S275, β=0.85.

f_vw,d=(410/sqrt(3))/(0.85×1.1)=253 N/mm^(2)

F_Rd,flangeweld=2f_vw,dab_p−2s

F_Rd,flangeweld=2×253×4.2150−2×6×10^(−3)=293 kN

(F_Ed)/(2)=(350)/(2)=175 kN<293 kN

OK.

2.3.4 Check 14 Tying Resistance Supporting Column Web

Basic requirement:

F_Ed<F_Rd

F_Rd,u=(8M_pl,Rd,u)/(1−β_1)η_1+1.5sqrt(1−β_1)sqrt(1−γ_1)

M_pl,Rd,u=(f_u,ct_w,c^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm

Documentation Note: The source labels M_pl,Rd,u=17.7 as kNm/mm. This has been corrected to kN mm/mm, consistent with f_ut_w^(2)/4γ_M,u and the displayed 10^(−3) conversion. The numerical value and subsequent resistance calculation are unchanged.

β_1=(p_3)/(d_c)=(90)/(246.7)=0.365

γ_1=(d_0)/(d_c)=(22)/(246.7)=0.089

η_1=(n_1−1p_1−n_1d_0/2)/(d_c)=(4−170−4×22/2)/(246.7)=0.673

F_Rd,u=(8×17.7)/(1−0.365)0.673+1.5sqrt(1−0.365)sqrt(1−0.089)

F_Rd,u=404 kN

F_Ed=350 kN<404 kN

OK.

