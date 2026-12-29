> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; Example 16; printed pages 170–180; PDF pages 178–188

C106 Documentation

0. Case Information

Case ID: C106

Title: Column splice Bearing with welded cap and base plates

Source: SCI P364

Worked Example: Example 16

Source pages: Printed pp. 170–180; PDF pp. 178–188

1. Problem Definition

1.1 Problem Description

Verify the adequacy of the column bearing splice shown in Figure 1.1 that connects a 254 × 254 × 73 UKC upper section to a 305 × 305 × 118 UKC lower section.

References are to BS EN 1993-1-8:2005, including its National Annex, unless otherwise stated.

Figure 1.1

The design aspects covered are continuity of column stiffness, resistance to compression and moment, horizontal shear, weld design, and tying resistance of bolts in tension, punching, plates in bending and welds in tension.

1.2 Extracted Information from Figure

The S275 upper and lower columns are aligned on their centre lines. A welded cap plate on the lower column bears against a welded base plate on the upper column. Four bolts connect the plates in a rectangular arrangement, with spacings p_1 along the section depth and p_2 across its width; edge distances are e_1 and e_2 respectively.

1.3 Additional Input Data

Both plates are 315 × 308 × 16 mm S275, with p_1=140 mm, e_1=87 mm, p_2=120 mm and e_2=94 mm. (This information is required because the plate dimensions and bolt positions are needed to check compression transfer, bearing and plate bending consistently.)

The four bolts are non-preloaded M20 class 8.8 bolts in 22 mm holes, with threads in the shear plane and non-countersunk heads. (This information is required because the bolt specifications are needed to determine shear, tension and punching resistances consistently.)

For persistent and transient design situations, N_Ed,G=825 kN and N_Ed,Q=942 kN are compressive, M_Ed=15 kNm and V_Ed=8 kN. (This information is required because the simultaneous design forces are needed to establish net tension and the splice demands consistently.)

The largest design vertical force applied to the column by a single floor is 460 kN. (This information is required because the floor action is needed to determine the accidental vertical tying demand consistently.)

The splice is 600 mm above floor level in a braced steel frame. (This information is required because the frame and splice location are needed to assess stiffness continuity consistently.)

For the plate-bending model, use the lower-column depth of 314.5 mm as the conservative effective plate length, rather than the nominal 315 mm plate depth. (This information is required because the effective-length convention is needed to reproduce the plate-bending model consistently.)

2. Reference Solution

2.1 Joint data and section properties

According to Reference: SCI P363; BS EN 1993-1-1, NA.2.4; BS EN 10025-2, Table 7,

Upper column, 254 × 254 × 73 UKC in S275:

h_uc=254.1, b_uc=254.6, t_w,uc=8.6, t_f,uc=14.2, d_uc=200.3 mm.

A_uc=93.1 cm^(2), f_y,uc=275, f_u,uc=410 N/mm^(2).

For buildings in the UK, nominal yield and ultimate strengths are obtained from the product standard; where a range is given, use the lowest nominal value.

Lower column, 305 × 305 × 118 UKC in S275:

h_Lc=314.5, b_Lc=307.4, t_w,Lc=12.0, t_f,Lc=18.7, d_Lc=246.7 mm.

A_Lc=150.0 cm^(2), f_y,Lc=265, f_u,Lc=410 N/mm^(2).

Cap and base plates, 315 × 308 × 16 mm S275:

h_p=315, b_p=308, t_p=16, d_0=22 mm.

f_y,p=275, f_u,p=410 N/mm^(2).

p_1=140, e_1=87, p_2=120, e_2=94 mm.

Bolts: non-preloaded M20 class 8.8.

According to Reference: SCI P363, p. C-306; BS EN 1993-1-8, Table 3.1 and 3.4.1(1),

d=20 mm, A_s=245 mm^(2), f_yb=640, f_ub=800 N/mm^(2).

The connection is category A, bearing type with non-preloaded bolts.

2.2 Design forces at Ultimate Limit State

Persistent and transient design situations:

N_Ed,G=825, N_Ed,Q=942, N_Ed=1767 kN (compression).

M_Ed=15 kNm,  V_Ed=8 kN.

According to Reference: BS EN 1991-1-7, A.6(2),

For framed buildings the vertical tying force is the largest design vertical force applied to the column by a single floor from permanent and variable actions. This accidental action is not combined with other permanent and variable actions; action partial factors for the accidental state are unity. Here the force is 460 kN, so the splice must resist N_Ed=460 kN in tension.

2.3 Net tension

Figure 2.3

For persistent and transient design situations, determine whether any bolt needs to resist net tension. The criterion for no net tension is:

M_Ed≤(N_Ed,Gp_1)/(2)=(825×140×10^(−3))/(2)=57.8 kNm.

15 kNm < 57.8 kNm. No net tension is present at the splice.

2.4 Partial factors for resistance

According to Reference: BS EN 1993-1-8, Table 2.1 and UK NA Table NA.1; BS EN 1993-1-1, NA.2.15; Access Steel SN015,

Table 2.1 specifies partial factors for member cross sections and connection components. Here different values are required:

γ_M2=1.25 for plates in bearing, bolts and welds;

γ_M2=1.1 for cross sections;  γ_M,u=1.1 for tying resistance.

2.5 Continuity of column stiffness at splice

According to Reference: Access Steel SN025,

As the splice is 600 mm above a floor in a braced frame, full continuity of stiffness through it is not required.

2.6 Resistance to compression and moment

Consider transfer of compression from the upper to lower column flanges. Direct compression transfer within a 45° dispersal is possible if:

t_p,uc+t_p,Lc≥(h_Lc−h_uc)/(2).

t_p,uc+t_p,Lc=216=32 mm.

(314.5−254.1)/(2)=30.2 mm<32 mm.

The forces can be transferred in compression. If this condition were not satisfied, transverse web compression would need checking under BS EN 1993-1-8, 6.2.6.2.

2.7 Resistance to horizontal shear

2.7.1 Bolts in shear

According to Reference: BS EN 1993-1-8, Table 3.4,

F_v,Rd=(α_vf_ubA)/(γ_M2).

For class 8.8, α_v=0.6. The shear plane passes through the threads, so A=A_s=245 mm². For one shear plane:

F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94.1 kN/bolt.

2.7.2 Cap and base plates in bearing

F_b,Rd=(k_1α_bf_u,pdt_p)/(γ_M2).

α_b is the least of the applicable geometry coefficient, f_ub/f_u,p, and 1.0. For end bolts the end-distance term is not applicable because the column flange is welded to the plates. For inner bolts:

(p_1)/(3d_0)−(1)/(4)=(140)/(322)−(1)/(4)=1.87.

(f_ub)/(f_u,p)=(800)/(410)=1.95,  α_b=1.0.

For edge bolts:

k_1=min2.8(e_2)/(d_0)−1.7,2.5,  2.8(94)/(22)−1.7=10.3>2.5.

For inner bolts:

k_1=min1.4(p_2)/(d_0)−1.7,2.5,  1.4(120)/(22)−1.7=5.9>2.5.

Thus k_1=2.5 for both.

F_b,Rd=(2.5×1.0×410×20×16)/(1.25)×10^(−3)=262 kN.

The factor 1.25 is used because the equation uses the ultimate strength of the plate.

Documentation Note: The source evaluates 140/(3 × 22) − 1/4 as 1.81. The correct value is 1.87. The adopted minimum remains 1.0; all bearing and group resistances are unchanged.

2.7.3 Resistance of a group of bolts

According to Reference: BS EN 1993-1-8, 3.7(1),

Since F_v,Rd=94.1 kN < F_b,Rd=262 kN, the group of four bolts has:

V_Rd=4F_v,Rd=494.1=376 kN.

(V_Ed)/(V_Rd)=(8)/(376)=0.02<1.0.

The horizontal shear resistance is adequate.

2.8 Weld design

BS EN 1993-1-8 presents the directional and simplified methods for fillet weld resistance. The simplified method is used here.

2.8.1 Resistance to horizontal shear

Verify V_Ed/V_w,Rd≤1.

According to Reference: BS EN 1993-1-8, 4.5.3.3(2), 4.5.3.3(3), 4.5.3.2(6), Table 4.1,

F_w,Rd=f_vw,da,  f_vw,d=(f_u/sqrt(3))/(β_wγ_M2).

For S275, β_w=0.85 and f_u=410 N/mm² for the weaker part.

f_vw,d=(410/sqrt(3))/(0.851.25)=223 N/mm^(2).

A 6 mm weld leg corresponds to throat a=4.2 mm.

F_w,Rd=2234.2=937 N/mm.

Conservatively take effective weld length:

l=2b_uc+d_uc=2254.6+200.3=910 mm.

V_w,Rd=93791010^(−3)=853 kN.

(V_Ed)/(V_w,Rd)=(8)/(853)=0.01<1.0.

The weld is satisfactory. Tying is the critical weld verification below.

2.9 Tying resistance

BS EN 1993-1-8 does not give guidance on connection tying resistance. Access Steel SN015 is used. Because large strains and deformations accompany tying failure, SN015 recommends ultimate strengths and γ_M,u=1.1.

According to Reference: BS EN 1993-1-8, 6.2.7(14); Access Steel SN015,

Bearing splice material should transmit 25% of maximum compression:

0.25N_Ed=0.251767=442 kN<460 kN.

Tying governs, so the separate 25% check is not required here.

2.9.1 Bolts in tension

Verify N_Ed/N_Rd<1.0. Non-countersunk bolts have k_2=0.9.

F_t,Rd=(k_2f_ubA_s)/(γ_M,u)=(0.9800245)/(1.1)×10^(−3)=160 kN.

N_Rd=4160=640 kN,  (460)/(640)=0.72<1.0.

The bolt tension resistance is adequate.

2.9.2 Punching failure of bolts

According to Reference: BS EN 1993-1-8, Table 3.4 and 1.5(1); SCI P358,

B_p,Rd=(0.6πd_mt_pf_u)/(γ_M,u).

For tying, replace γ_M2 by γ_M,u. The mean head or nut dimension d_m uses the smaller head/nut dimensions. The nut and head have the same dimensions here, so only the head is considered.

Figure 2.9.1

e=30.0 mm, s=34.6 mm, d_m=(e+s)/(2)=32.3 mm.

B_p,Rd=(0.6π32.316410)/(1.1)×10^(−3)=363 kN.

4B_p,Rd=1452 kN,  (460)/(1452)=0.32<1.0.

The division plate punching resistance is adequate.

2.9.3 Cap and base plates in bending

Both plates should be verified. With identical plate dimensions and a thicker lower-column web, the base plate is critical. The end-plate approach of SCI P364 Example 14 is applied to the base plate alone. Its equivalent T-stub resistance is the lesser of Mode 1 complete plate yielding and Mode 2 bolt failure with plate yielding.

Figure 2.9.2

According to Reference: Access Steel SN015; BS EN 1993-1-8, Table 6.2,

Mode 1:

F_T,1,Rd=(8n_p−2e_wM_pl,1,Rd,u)/(2m_pn_p−e_wm_p+n_p).

e_w=(d_w)/(4)=(37)/(4)=9.25 mm.

d_w is washer diameter or width across bolt/nut points. Take n_p as the least of e_2, e_2,c and 1.25m_p. Here e_2=94 mm; e_2,c is not applicable because the plates have identical dimensions.

m_p=(p_3−t_w,b1−20.8asqrt(2))/(2).

p_3=p_2=120 mm,  t_w,b1=t_w,uc=8.6 mm.

m_p=(120−8.6−20.84.2sqrt(2))/(2)=50.95 mm.

1.25m_p=63.68 mm<94 mm,  n_p=63.68 mm.

The effective length may be obtained from SCI P358, or conservatively taken as the plate depth. Taking ∑l_eff,1=h_p:

M_pl,1,Rd,u=(∑l_eff,1t_p^(2)f_u,p)/(4γ_M,u).

M_pl,1,Rd,u=(314.516^(2)410)/(41.1)10^(−6)=7.5 kNm.

F_T,1,Rd=(863.68−29.257.5×10^(3))/(250.9563.68−9.2550.95+63.68)=678 kN.

Mode 2:

F_T,2,Rd=(2M_pl,2,Rd,u+n_p∑F_t,Rd,u)/(m_p+n_p).

F_t,Rd,u=(0.9800245)/(1.1)10^(−3)=160.4 kN.

∑F_t,Rd,u=4160.4=641.6 kN.

The Mode 2 effective length may similarly be determined using SCI P358 or conservatively taken as h_p.

M_pl,2,Rd,u=(∑l_eff,2t_p^(2)f_u,p)/(4γ_M,u)=M_pl,1,Rd,u=7.5 kNm.

F_T,2,Rd=(27.510^(6)+63.68641.610^(3))/(50.95+63.6810^(3))=487 kN.

487 kN < 678 kN, so Mode 2 governs:

N_Rd,u,2=487 kN,  (460)/(487)=0.94<1.0.

The plate bending resistance is adequate.

Documentation Note: The source defines plate depth as 315 mm but uses 314.5 mm, the lower-column depth, for its conservative effective length; this slightly shorter adopted length and its calculations are retained. The Mode 2 line gives 7.28 kNm although Mode 1 establishes 7.5 kNm and the Mode 2 substitution also uses 7.5. The isolated 7.28 is corrected to 7.5; the reported 487 kN and adequacy conclusion are unchanged.

2.9.4 Welds in tension

Verify N_Ed/N_w,Rd≤1.

N_w,Rd=F_w,Rdl=93791010^(−3)=853 kN.

(N_Ed)/(N_w,Rd)=(460)/(853)=0.54<1.

Documentation Note: The final source weld substitution writes 957 N/mm although the preceding valid resistance is 937 N/mm and the stated 853 kN total corresponds to 937 × 910. It also gives 460/853 as 0.53; this is 0.54 to two decimal places. The adopted weld resistance and adequacy conclusion are unchanged.

A 6 mm leg fillet weld with 4.2 mm throat is adequate.

