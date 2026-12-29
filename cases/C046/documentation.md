> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Hollow Sections; Example 1; printed pages 6–17; PDF pages 14–25

C046 Documentation

0. Case Information

Case ID: C046

Title: Tension member and tee connection

Source: SCI P374

Worked Example: Example 1

Source pages: Printed pp. 6–17; PDF pp. 14–25

1. Problem Definition

1.1 Problem Description

Verify the adequacy of the internal steelwork tension member and tee connection shown in Figure 1.1.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

Fixed-design verification target: a hot-finished 100 × 100 × 6.3 SHS in S355, a 127 × 152 × 21 UKT in S355, and a 6 mm leg fillet weld all round the SHS. The original weld consideration and both resistance methods remain in Section 2.

Figure 1.1

The design aspects covered are cross-sectional tension resistance, SHS resistance at the connection, Tee-web tension resistance, bolt-group and fillet-weld resistance, and SHS steel sub-grade selection.

1.2 Extracted Information from Figure

The SHS is connected through the flange of a tee. The tee web is 120 mm wide at its two-bolt connection, with 30 mm edge distances on either side and 60 mm spacing between the bolts transverse to the tension direction. The bolt end distance in the force direction is 40 mm. The axial force acts in tension along the member.

1.3 Additional Input Data

The ULS design tension force is 140 kN. (This information is required because the design force is needed to verify member and connection resistances consistently.)

The bolts are non-preloaded M20 class 8.8, in 22 mm holes. (This information is required because the bolt and hole specifications are needed to calculate bolt and net-section resistances consistently.)

The connection is not exposed to weather or other corrosive influences. (This information is required because the exposure condition is needed to apply the connection dimensional limits consistently.)

For the brittle-fracture action combination, the design tension force is 95 kN. (This information is required because the action level for toughness selection is needed to determine the detail stress consistently.)

There is no radiation loss, and the strain rate does not exceed the reference strain rate. (This information is required because these conditions are needed to assess the reference-temperature adjustments consistently.)

For the bolt shear check, assume that the shear plane passes through the threaded portion. (This information is required because the shear-plane assumption is needed to select the bolt area for the shear resistance consistently.)

For the SHS connection resistance model, assume 2.5:1 load spread through the tee flange and conservatively ignore the tee root radius. (This information is required because the load-spread and root-radius assumptions are needed to establish the effective SHS width consistently.)

2. Reference Solution

2.1 Design force for ultimate limit state

N_Ed=140 kN.

2.2 Section properties

According to Reference: SCI P363; BS EN 10210-1, Table A.3; BS EN 10025-2, Table 7; BS EN 1993-1-1, NA.2.4,

Hot-finished 100 × 100 × 6.3 SHS in S355:

h=b=100 mm, t=6.3 mm, A=23.20 cm^(2).

f_y=355 N/mm^(2) t≤16 mm,  f_u=470 N/mm^(2).

For UK buildings, strengths are obtained from the product standard; where a range is given, the lowest nominal value is used.

127 × 152 × 21 UKT cut from a 305 × 127 × 42 UKB in S355:

t_w=8.0 mm, t_f=12.1 mm, f_y=355, f_u=470 N/mm^(2).

2.3 Connection details and dimensional limits

Figure 2.3

According to Reference: BS EN 1993-1-8, 3.4.1(1), Table 3.1 and Table 3.3; SCI P363, p. D-303,

M20 class 8.8 bolts form a category A bearing connection.

d=20, d_0=22 mm, A_s=245 mm^(2), f_yb=640, f_ub=800 N/mm^(2).

e_1=40, e_2=30, p_2=60 mm.

For a connection not exposed to weather or other corrosive influences:

1.2d_0=26.4 mm<e_1=40 mm,  26.4 mm<e_2=30 mm.

2.4d_0≤p_2≤min14t_w,200 mm.

14t_w=148=112 mm,  2.4d_0=52.8 mm.

52.8 mm < 60 mm < 112 mm. The connection dimensions are satisfactory.

2.4 Partial factors for resistance

According to Reference: BS EN 1993-1-1, NA.2.15; BS EN 1993-1-8, UK NA Table NA.1,

γ_M0=1.0, γ_M2=1.1 for cross sections.

For plates in bearing, bolts and welds, γ_M2=1.25.

2.5 Cross-sectional resistance

2.5.1 Whole SHS cross section

According to Reference: BS EN 1993-1-1, 6.2.3(1),

N_t,Rd=N_pl,Rd=(Af_y)/(γ_M0)=(2320355)/(1.0)10^(−3)=824 kN.

(N_Ed)/(N_t,Rd)=(140)/(824)=0.17<1.0.

The SHS cross-sectional tension resistance is adequate.

2.5.2 SHS at the welded connection

Figure 2.5.1

According to Reference: Parker and Henderson, Hollow Structural Section Connections and Trusses A Design Guide, 2nd edition, 1997,

Assume load distribution of 2.5:1 through the tee flange:

b_eff=5t_f+t_w≤b.

b_eff=512.1+8=68.5 mm<100 mm.

The tee root radius is conservatively ignored.

N_t,Rd=(2b_efff_yt)/(γ_M0)=(268.53556.3)/(1.0)10^(−3)=306 kN.

(140)/(306)=0.46<1.0.

The SHS resistance at the connection is adequate.

2.5.3 Tee-stub web tension resistance

Three possible failure surfaces are considered: net tension and two block-tearing paths.

Figure 2.5.2

Net tension, failure surface 1:

According to Reference: BS EN 1993-1-1, 6.2.3(1), 6.2.3(2), Equations 6.6 and 6.7; 6.2.2.2,

For a section with holes, take the smaller of plastic and net ultimate resistances.

A=A_web=120t_w=1208=960 mm^(2).

N_pl,Rd=(960355)/(1.0)10^(−3)=341 kN.

A_net=960−2228=608 mm^(2).

N_u,Rd=(0.9A_netf_u)/(γ_M2)=(0.9608470)/(1.1)10^(−3)=234 kN.

N_t,Rd=234 kN,  (140)/(234)=0.60<1.0.

Failure surface 1 is adequate.

For block tearing consider the more onerous of surfaces 2 and 3. Here p_2=2e_2, so surface 2 is considered.

Figure 2.5.3

According to Reference: BS EN 1993-1-8, 3.10.2(2),

For a symmetric group under concentric loading:

V_Eff,1,Rd=(f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0).

A_nt=p_2−d_0t_w=60−228=304 mm^(2).

A_nv=2e_1−d_0/2t_w=240−118=464 mm^(2).

V_Eff,1,Rd=(470304)/(1.1)+(355464)/(sqrt(3)1)10^(−3)=225 kN.

(140)/(225)=0.62<1.0.

The block-tearing resistance and tee-web tension resistance are adequate.

2.6 Resistance of the bolts

References in this section are to BS EN 1993-1-8 including its National Annex. Verify N_Ed/F_Rd,joint≤1.

2.6.1 Bearing resistance of one bolt

According to Reference: BS EN 1993-1-8, Table 3.4,

F_b,Rd=(k_1α_bf_udt_w)/(γ_M2).

α_b=min(e_1)/(3d_0),(f_ub)/(f_u),1=min(40)/(322),(800)/(470),1=0.61.

k_1=min2.8(e_2)/(d_0)−1.7,2.5=min2.12,2.5=2.12.

F_b,Rd=(2.120.61470208)/(1.25)10^(−3)=78 kN.

According to Reference: BS EN 1993-1-8, 3.6.1(10),

The single-row lap joint also has the limit:

F_b,Rd≤(1.5f_udt_w)/(γ_M2)=(1.5470208)/(1.25)10^(−3)=90 kN.

78 kN < 90 kN, so the adopted bearing resistance is 78 kN.

2.6.2 Shear resistance of one bolt

With threads in the shear plane, α_v=0.6 and A=A_s=245 mm².

F_v,Rd=(0.6800245)/(1.25)10^(−3)=94 kN.

2.6.3 Bolt-group resistance

According to Reference: BS EN 1993-1-8, 3.7(1),

Bearing governs since 78 kN < 94 kN.

F_Rd,joint=278=156 kN,  F_v,Ed=N_Ed=140 kN.

(140)/(156)=0.90<1.0.

Two M20 class 8.8 bolts are satisfactory. Tee-web bearing is critical. If the gusset plate were thinner than the tee web, its bearing resistance would instead be critical.

2.7 Fillet weld design using the simplified method

According to Reference: BS EN 1993-1-8, 4.5.3.3(1)–(3), 4.5.3.2(6), Table 4.1,

Consider a 6 mm leg weld with throat a=4.2 mm. Verify F_w,Ed≤F_w,Rd.

F_w,Rd=f_vw,da,  f_vw,d=(f_u/sqrt(3))/(β_wγ_M2).

For S355, β_w=0.9; the weaker-part strength is f_u=470 N/mm².

f_vw,d=(470/sqrt(3))/(0.91.25)=241 N/mm^(2).

F_w,Rd=2414.210^(−3)=1.01 kN/mm.

The load is transferred over effective width on two SHS walls:

l=2b_eff=268.5=137 mm.

F_w,Ed=(140)/(137)=1.02 kN/mm.

(F_w,Ed)/(F_w,Rd)=(1.02)/(1.01)=1.01>1.0.

Documentation Note: The source reverses demand and resistance in the numerical utilization ratio, reporting 1.01/1.02 = 0.99 and concluding that the simplified check is satisfactory. Its earlier displayed demand is 1.02 kN/mm and resistance 1.01 kN/mm, so the correct ratio is about 1.01 and the simplified check is slightly unsatisfactory. The original 6 mm weld is retained for the independent directional-method verification below, which gives 0.82 and satisfies the requirement. The two methods must not be assigned the same resistance or the same intermediate conclusion.

The fillet weld is provided all round the SHS. A larger resistance is obtained with the more rigorous directional method, used for the SCI P363 values below.

2.8 Selection of steel sub-grade

Only the SHS sub-grade is selected here; in practice the UKT sub-grade should also be determined. BS EN 1993-1-10 gives limiting thicknesses for sub-grades, stress levels and reference temperatures, with six reference-temperature variables. Its UK NA gives a modified table and stress-level adjustment, and refers to PD 6695-1-10 for NCCI. The procedure in PD 6695-1-10, 2.2, and Tables 2 and 3 is used.

2.8.1 Design combination and actions

According to Reference: BS EN 1993-1-10, Equation 2.1; BS EN 1993-1-1, UK NA,

AT_Ed+∑G_k+ψ_1Q_k1+∑ψ_2,iQ_k,i.

For internal building steelwork the reference temperature is −5°C. For this combination, N_Ed=95 kN.

Attachment weld length is 6 mm, the weld leg length; transverse width is 100 mm, the SHS width. These dimensions are defined by Table NA.1: length parallel and width transverse to tensile stress.

According to Reference: PD 6695-1-10, 2.2(i), Table 2; BS EN 1993-1-10, UK NA Table NA.1 and NA.2.1.1.2,

The attachment falls outside the listed length limits; ΔT_RD=0^(∘)C. For internal steelwork the detail is “welded – moderate”.

2.8.2 Stress and initial table column

σ_Ed=(N_Ed)/(2b_efft)=(95×10^(3))/(268.56.3)=110 N/mm^(2).

(σ_Ed)/(f_yt)=(110)/(355)=0.31.

According to Reference: PD 6695-1-10, 2.2(ii), 2.2(vi), Table 2,

The stress is between Comb 6 and Comb 7. Interpolation is allowed for borderline cases. Start at Comb 6 and interpolate rightwards once adjustments are complete.

2.8.3 Adjustments to table selection

Check the criteria in Note A to Table 2.

Charpy test-temperature adjustments of UK NA.2.1.1.4 are already incorporated in the PD tables, so no alteration is required.

Gross stress concentration is not added because stress was determined over an effective width on only two SHS sides; ΔT_Rg=0.

There is no radiation loss, so ΔT_r=0.

The strain rate does not exceed the reference 4×10^(−4) /s, so ΔT_ε=0.

The SHS is hot finished, so there is no cold forming and ΔT_ε_cf=0.

Documentation Note: The source strain-rate paragraph cites BS EN 1993-1-5. It belongs to the material-toughness procedure of BS EN 1993-1-10; the cross-reference is corrected. The source stress expression omits wall thickness in its symbolic denominator but includes 6.3 mm in the numerical substitution; t is restored in the symbolic expression. The stress and subsequent sub-grade result are unchanged.

All four criteria are met, so the table column needs no adjustment. For S355, welded–moderate, interpolate between Comb 6 at stress ratio 0.3 and Comb 7 at 0.5:

t_lim,J0=54.5 mm,  t_lim,J2=81.8 mm.

6.3 mm < 54.5 mm < 81.8 mm. S355J0 is an appropriate SHS grade.

2.9 Blue Book approach

Bolt and weld resistances may instead be obtained from SCI P363. It does not give the connected cross-sectional tension resistances, so the preceding section checks are still required.

2.9.1 Design axial tension

N_Ed=140 kN.

2.9.2 Bolts

According to Reference: SCI P363, p. D-303,

For a single M20 non-preloaded class 8.8 bolt, 8 mm S355 ply, e_1=40 mm and e_2=30 mm:

F_b,Rd=77.2 kN,  F_v,Rd=94.1 kN.

F_Rd,joint=277.2=154.4 kN,  (140)/(154.4)=0.91<1.0.

The bolt resistance is adequate.

2.9.3 Weld

According to Reference: SCI P363, p. D-316,

For a 4.2 mm throat, 6 mm leg fillet weld, the transverse directional resistance is:

F_w,T,Rd=1.24 kN/mm.

This exceeds the simplified-method resistance because the Blue Book uses the directional method.

l=137 mm, F_w,Ed=140/137=1.02 kN/mm.

(F_w,Ed)/(F_w,T,Rd)=(1.02)/(1.24)=0.82<1.0.

The weld resistance is adequate by the directional method.

