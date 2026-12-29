> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; Example 3; printed pages 20–29; PDF pages 28–37

C006 Documentation

0. Case Information

Case ID: C006

Title: Unrestrained beam with end bending moments

Source: SCI P364

Worked Example: Example 3

Source pages: Printed pp. 20–29; PDF pp. 28–37

1. Problem Definition

1.1 Problem Description

The beam has moment-resisting end connections and carries concentrated loads. The intermediate concentrated loads are applied through the bottom flange and do not provide lateral-torsional restraint. Design the beam using S275 steel.

References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated. The example covers ULS actions, classification, shear-buckling assessment, shear, bending and lateral-torsional buckling. Worked vertical-deflection calculations at SLS are not supplied.

Fixed-design verification target: 457 × 191 × 67 UKB in S275. The source section choice and both direct-calculation and Blue Book methods remain in Section 2.

Figure 1.1

Figure 1.2

1.2 Extracted Information from Figure

A–B–C–D is a 9000 mm beam with three 3000 mm panels. The frame detail shows end-plate connections at A and D, downward point loads at B and C and a downward full-span UDL. The supplied design-action diagram gives UDL 3.7 kN/m and point loads 140 kN at B and 70 kN at C. The end moments are hogging, 260 kNm at A and 223 kNm at D; the B and C moments are sagging, 134 and 78 kNm. Maximum support shear magnitudes are 137 kN at A and 106 kN at D.

The shear diagram labels +137 and +126 kN before the B load, −14 and −25 kN between B and C, then −95 and −106 kN from C to D.

1.3 Additional Input Data

The characteristic self-weight UDL is 3 kN/m; permanent point loads are G1 = 40 kN at B and G2 = 20 kN at C, with corresponding variable loads Q1 = 60 kN and Q2 = 30 kN. (This information is required because the separate permanent and variable actions are needed to form the ULS design loads consistently.)

The variable actions are not storage loads and are not independent of each other. (This information is required because the relationship between the variable actions is needed to establish the accompanying-action treatment consistently.)

The LTBeam model restrains lateral displacement and twist at both ends, while lateral-bending rotation and warping are free. Its elastic critical moments are 355.7 kNm for the actual load and moment distribution, and 134.2 kNm for uniform bending. These are supplied elastic-analysis outputs for the stated target section. (This information is required because the analysis boundary conditions and externally supplied eigenvalues are needed to establish lateral-torsional slenderness and the moment-distribution factor consistently.)

2. Reference Solution

2.1 Actions and ULS combinations

Permanent actions are self-weight g=3 kN/m, G_1=40 kN and G_2=20 kN. The non-storage variable actions are Q_1=60 kN and Q_2=30 kN and are not independent.

According to Reference: BS EN 1990, Expression 6.10b; UK NA Table NA.A1.2(B); SCI P364 Example 2, 2.2.4,

γ_G=1.35,  γ_Q=1.50,  ξ=0.925.

As permanent actions do not exceed 4.5 times variable actions, only Expression 6.10b is considered, following the source preceding-example discussion:

∑ξγ_G,supG_k,sup+∑γ_G,infG_k,inf+γ_Q,1Q_k,1+i>1​γ_Q,iψ_0,iQ_k,i.

The variable loads are dependent, so no accompanying independent variable action is added; the combination coefficient is not required here.

F_1,d=ξγ_Gg=0.9251.353=3.74625≈3.7 kN/m.

F_2,d=ξγ_GG_1+γ_QQ_1=0.9251.3540+1.560=139.95≈140.0 kN.

F_3,d=ξγ_GG_2+γ_QQ_2=0.9251.3520+1.530=69.975≈70.0 kN.

2.2 Design bending moments and shear forces

The supplied action diagram contains the design effects of the combined actions:

M_A,Ed=260, M_B,Ed=134, M_C,Ed=78, M_D,Ed=223 kNm.

V_A,Ed=137 kN,  V_D,Ed=106 kN.

The displayed magnitudes follow the signs and locations described in Section 1.2; the largest absolute moment and shear occur at A. These are upstream frame-analysis effects, not a separate re-analysis of the surrounding frame.

2.3 Buckling length

The beam is unrestrained between its supports, so it has one segment. BS EN 1993-1-1 does not prescribe a separate beam buckling-length derivation; unless restraint is established, use the span length:

L_cr=9.0 m.

2.4 Section properties and material

Consider 457 × 191 × 67 UKB in S275.

According to Reference: SCI P363; BS EN 1993-1-1, 3.2.6(1), UK NA.2.4; BS EN 10025-2, Table 7,

h=453.4, b=189.9, t_w=8.5, t_f=12.7, r=10.2, d=407.6 mm.

W_pl,y=1470 cm^(3),  A=85.5 cm^(2),  E=210000 N/mm^(2).

For UK buildings, obtain nominal steel strengths from the product standard; where a range is given, use its lowest nominal value. All relevant thicknesses are at most 16 mm:

f_y=275 N/mm^(2).

2.5 Cross-section classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/275)≈0.92.

c_f=b−t_w−2r/2=189.9−8.5−210.2/2=80.5 mm.

c_f/t_f=80.5/12.7=6.34.

The Class 1 flange limit is 9ε=8.28. Since 6.34<8.28, the flange is Class 1.

The web in bending has clear depth between fillets c_w=d=407.6 mm:

c_w/t_w=407.6/8.5=47.95<72ε=66.24.

The web is Class 1 in bending; the whole section is therefore Class 1.

2.6 Partial factors for resistance

According to Reference: BS EN 1993-1-1, UK NA.2.15,

γ_M0=γ_M1=1.0.

2.7 Cross-sectional resistance

Shear buckling

According to Reference: BS EN 1993-1-1, 6.2.6(6), Equation 6.23; BS EN 1993-1-5, UK NA.2.4,

Web shear buckling requires verification if h_w/t_w>72ε/η. Here η=1.0:

h_w=h−2t_f=428.0 mm,  h_w/t_w=50.35<66.24.

A separate shear-buckling verification is unnecessary.

Shear resistance

According to Reference: BS EN 1993-1-1, 6.2.6(1)–(3), Equations 6.17 and 6.18,

Verify V_Ed/V_c,Rd≤1.0. For a rolled I or H section loaded parallel to its web:

A_v=A−2bt_f+t_w+2rt_f≥ηh_wt_w.

A_v=85.5×10^(2)−2189.912.7+8.5+210.212.7=4093.57 mm^(2).

ηh_wt_w=1.0428.08.5=3638.00 mm^(2)<A_v.

V_c,Rd=V_pl,Rd=(A_vf_y)/(sqrt(3)γ_M0)×10^(−3)≈650 kN.

V_A,Ed/V_c,Rd=137/650=0.21<1.0.

The shear resistance is adequate.

Bending resistance

According to Reference: BS EN 1993-1-1, 6.2.5(1)–(2), Equation 6.13; 6.2.8(2),

At the maximum moment, V_A,Ed=137 kN is less than half the shear resistance:

V_c,Rd/2=325.0 kN.

No reduction of bending resistance for shear is required. For Class 1, use the plastic section modulus:

M_c,Rd=M_pl,Rd=(W_pl,yf_y)/(γ_M0)=(1470×10^(3)275)/(1.0)10^(−6)≈404 kNm.

M_A,Ed/M_c,Rd=260/404=0.64<1.0.

The cross-section bending resistance is adequate.

2.8 Buckling resistance in bending

According to Reference: BS EN 1993-1-1, 6.3.2.2(1),(4); UK NA.2.17,

If λ_LT≤λ_LT,0, lateral-torsional effects may be neglected. For rolled sections λ_LT,0=0.4. The appropriate modulus is W_y=W_pl,y for Class 1:

λ_LT=sqrt(W_yf_y/M_cr).

BS EN 1993-1-1 does not provide a method to calculate M_cr. The source uses LTBeam, with both end lateral displacements and twists fixed, and lateral-bending rotations and warping free. For the actual loading, the supplied result is M_cr=355.7 kNm:

λ_LT=sqrt(1470×10^(3)275/355.7×10^(6))≈1.07>0.4.

Therefore verify M_Ed/M_b,Rd≤1.0.

According to Reference: BS EN 1993-1-1, 6.3.2.1(1),(3), Equations 6.54–6.55; 6.3.2.3, Equations 6.57–6.58; UK NA.2.16–2.18 and Table 6.5,

M_b,Rd=χ_LTW_yf_y/γ_M1.

Use the rolled-section method, with λ_LT,0=0.4 and β=0.75:

Φ_LT=0.51+α_LTλ_LT−0.4+0.75λ_LT^(2).

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))≤min1,1/λ_LT^(2).

h/b=453.4/189.9=2.39.

Since 2 < h/b < 3.1, use curve c, with α_LT=0.49:

Φ_LT=0.51+0.491.07−0.4+0.751.07^(2)≈1.09.

χ_LT≈0.6,  1/λ_LT^(2)≈0.87.

The calculated reduction factor satisfies both bounds, so χ_LT=0.6. The moment-distribution modification is:

χ_LT,mod=χ_LT/f≤1.0.

f=1−0.51−k_c1−2λ_LT−0.8^(2)≤1.0,  k_c=1/sqrt(C_1).

C_1 may be obtained from NCCI tables, for example Access Steel SN003, or as the ratio of elastic critical moments under actual and uniform bending. The actual distribution is not tabulated in SN003, so use the supplied uniform-moment LTBeam result:

C_1=M_cr,actual/M_cr,uniform=355.7/134.2=2.65.

k_c=1/sqrt(2.65)=0.61.

f=1−0.51−0.611−21.07−0.8^(2)≈0.83.

χ_LT,mod=0.6/0.83≈0.72.

Retaining the source rounded intermediate values:

M_b,Rd=0.721470×10^(3)27510^(−6)/1.0≈291 kNm.

M_A,Ed/M_b,Rd=260/291=0.89<1.0.

The member lateral-torsional buckling resistance is adequate.

2.9 Transverse forces and serviceability scope

The source states that vertical deflections should be verified but supplies no SLS calculation. This statement is retained; no independent deflection Gold answer is invented.

2.10 Blue Book approach

According to Reference: SCI P363, pages C-67 and C-104,

The design resistances may alternatively be obtained from P363 for the same 457 × 191 × 67 UKB in S275. Page references in this subsection refer to P363.

The supplied diagram gives M_A,Ed=260 kNm and maximum V_A,Ed=137 kN. The section is Class 1 in bending.

The tabulated shear resistance is V_c,Rd=650 kN:

137/650=0.21<1.0.

Since V_A,Ed=137 kN is less than 650/2=325.0 kN, no bending reduction for shear is required. The tabulated bending resistance is M_c,y,Rd=405 kNm:

260/405=0.64<1.0.

For the already calculated C_1=2.65 and L=9.0 m, interpolation gives M_b,Rd=290 kNm:

260/290=0.90<1.0.

The alternative tabulated shear, bending and member-buckling checks are all satisfactory. Small tabular differences from the direct rounded calculation are retained as distinct valid methods.

Documentation Note: The Blue Book subsection attributes C1 to the earlier cross-section-resistance subsection, but C1 is established in the lateral-torsional buckling calculation. The cross-reference is corrected to that calculation; C1 = 2.65 and the tabulated 290 kNm resistance remain unchanged.

