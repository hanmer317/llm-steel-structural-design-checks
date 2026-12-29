> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; Example 5; printed pages 41–49; PDF pages 49–57

C008 Documentation

0. Case Information

Case ID: C008

Title: Unrestrained beam with end bending moments using a Class 3 section

Source: SCI P364

Worked Example: Example 5

Source pages: Printed pp. 41–49; PDF pp. 49–57

1. Problem Definition

1.1 Problem Description

The beam has moment-resisting end connections and carries concentrated loads, together with a uniformly distributed load. The intermediate concentrated loads are applied through the bottom flange and do not provide lateral-torsional restraint. Design the beam using a UKC in S355 steel.

References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated. The example covers classification, shear-buckling assessment, shear, bending and lateral-torsional buckling. Worked vertical-deflection calculations at SLS are not supplied.

Fixed-design verification target: 305 × 305 × 97 UKC in S355. The source section choice and both direct-calculation and Blue Book methods remain in Section 2.

Figure 1.1

Figure 1.2

1.2 Extracted Information from Figure

A–B–C–D is a 9000 mm beam with three 3000 mm panels. The frame detail shows end-plate connections at A and D, downward point loads at B and C and a downward full-span UDL. The supplied design-action diagram gives UDL 5.6 kN/m and point loads 240 kN at B and 120 kN at C. The end moments are hogging, 330 kNm at A and 280 kNm at D; the B and C moments are sagging, 320 and 250 kNm. Maximum support shear magnitudes are 225 kN at A and 185 kN at D.

The shear diagram labels +225 and +208 kN before the B load, −32 and −48 kN between B and C, then −168 and −185 kN from C to D.

1.3 Additional Input Data

The LTBeam model restrains lateral displacement and twist at both ends, while lateral-bending rotation and warping are free. Its elastic critical moments are 607.7 kNm for the actual load and moment distribution, and 460.5 kNm for uniform bending. These are supplied elastic-analysis outputs for the stated target section. (This information is required because the analysis boundary conditions and externally supplied eigenvalues are needed to establish lateral-torsional slenderness and the moment-distribution factor consistently.)

2. Reference Solution

2.1 Design bending moments and shear forces

The supplied action diagram contains the design effects of the combined actions:

M_A,Ed=330, M_B,Ed=320, M_C,Ed=250, M_D,Ed=280 kNm.

V_A,Ed=225 kN,  V_D,Ed=185 kN.

The displayed magnitudes follow the signs and locations described in Section 1.2; the largest absolute moment and shear occur at A. These are upstream frame-analysis effects, not a separate re-analysis of the surrounding frame.

2.2 Buckling length

The beam is unrestrained between its supports, so it has one segment. BS EN 1993-1-1 does not prescribe a separate beam buckling-length derivation; unless restraint is established, use the span length:

L_cr=9.0 m.

2.3 Section properties and material

Consider 305 × 305 × 97 UKC in S355.

According to Reference: SCI P363; BS EN 1993-1-1, 3.2.6(1), UK NA.2.4; BS EN 10025-2, Table 7,

h=307.9, b=305.3, t_w=9.9, t_f=15.4, r=15.2, d=246.7 mm.

W_el,y=1450 cm^(3),  A=123 cm^(2),  E=210000 N/mm^(2).

For UK buildings, obtain nominal steel strengths from the product standard; where a range is given, use its lowest nominal value. All relevant thicknesses are at most 16 mm:

f_y=355 N/mm^(2).

2.4 Cross-section classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/355)≈0.81.

c_f=b−t_w−2r/2=305.3−9.9−215.2/2=132.5 mm.

c_f/t_f=132.5/15.4=8.6.

The Class 2 limit is 10ε=8.1, and the Class 3 limit is 14ε=11.3. Since 8.1<8.6<11.3, the compressed flange is Class 3.

The web in bending has clear depth between fillets c_w=d=246.7 mm:

c_w/t_w=246.7/9.9=24.92<72ε=58.32.

The web is Class 1 in bending; the whole section is therefore Class 3.

2.5 Partial factors for resistance

According to Reference: BS EN 1993-1-1, UK NA.2.15,

γ_M0=γ_M1=1.0.

2.6 Cross-sectional resistance

Shear buckling

According to Reference: BS EN 1993-1-1, 6.2.6(6), Equation 6.23; BS EN 1993-1-5, UK NA.2.4,

Web shear buckling requires verification if h_w/t_w>72ε/η. Here η=1.0:

h_w=h−2t_f=277.1 mm,  h_w/t_w=27.99<58.32.

A separate shear-buckling verification is unnecessary.

Shear resistance

According to Reference: BS EN 1993-1-1, 6.2.6(1)–(3), Equations 6.17 and 6.18,

Verify V_Ed/V_c,Rd≤1.0. For a rolled I or H section loaded parallel to its web:

A_v=A−2bt_f+t_w+2rt_f≥ηh_wt_w.

A_v=123×10^(2)−2305.315.4+9.9+215.215.4=3517.38 mm^(2).

ηh_wt_w=1.0277.19.9=2743.29 mm^(2)<A_v.

V_c,Rd=V_pl,Rd=(A_vf_y)/(sqrt(3)γ_M0)×10^(−3)≈721 kN.

V_A,Ed/V_c,Rd=225/721=0.31<1.0.

The shear resistance is adequate.

Bending resistance

According to Reference: BS EN 1993-1-1, 6.2.5(1)–(2), Equation 6.14; 6.2.8(2),

At the maximum moment, V_A,Ed=225 kN is less than half the shear resistance:

V_c,Rd/2=360.5 kN.

No reduction of bending resistance for shear is required. For Class 3, use the elastic section modulus:

M_c,Rd=M_el,Rd=(W_el,yf_y)/(γ_M0)=(1450×10^(3)355)/(1.0)10^(−6)≈515 kNm.

M_A,Ed/M_c,Rd=330/515=0.64<1.0.

The cross-section bending resistance is adequate.

Documentation Note: The source correctly establishes hw = 277.1 mm, but a later lower-bound shear-area line substitutes 276.8 mm and reports 2740.32 mm². Retaining the earlier geometry gives 277.1 × 9.9 = 2743.29 mm². This remains below 3517.38 mm²; the governing shear area and all subsequent resistances are unchanged. The web-classification limit is for c/tw, correcting its source tf denominator label.

2.7 Buckling resistance in bending

According to Reference: BS EN 1993-1-1, 6.3.2.2(1),(4); UK NA.2.17,

If λ_LT≤λ_LT,0, lateral-torsional effects may be neglected. For rolled sections λ_LT,0=0.4. The appropriate modulus is W_y=W_el,y for Class 3:

λ_LT=sqrt(W_yf_y/M_cr).

BS EN 1993-1-1 does not provide a method to calculate M_cr. The source uses LTBeam, with both end lateral displacements and twists fixed, and lateral-bending rotations and warping free. For the actual loading, the supplied result is M_cr=607.7 kNm:

λ_LT=sqrt(1450×10^(3)355/607.7×10^(6))≈0.92>0.4.

Therefore verify M_Ed/M_b,Rd≤1.0.

According to Reference: BS EN 1993-1-1, 6.3.2.1(1),(3), Equations 6.54–6.55; 6.3.2.3, Equations 6.57–6.58; UK NA.2.16–2.18 and Table 6.5,

M_b,Rd=χ_LTW_yf_y/γ_M1.

Use the rolled-section method, with λ_LT,0=0.4 and β=0.75:

Φ_LT=0.51+α_LTλ_LT−0.4+0.75λ_LT^(2).

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))≤min1,1/λ_LT^(2).

h/b=307.9/305.3=1.01.

Since h/b < 2, use curve b, with α_LT=0.34:

Φ_LT=0.51+0.340.92−0.4+0.750.92^(2)≈0.91.

χ_LT≈0.74,  1/λ_LT^(2)≈1.18.

The calculated reduction factor satisfies both bounds, so χ_LT=0.74. The moment-distribution modification is:

χ_LT,mod=χ_LT/f≤1.0.

f=1−0.51−k_c1−2λ_LT−0.8^(2)≤1.0,  k_c=1/sqrt(C_1).

C_1 may be obtained from NCCI tables, for example Access Steel SN003, or as the ratio of elastic critical moments under actual and uniform bending. The actual distribution is not tabulated in SN003, so use the supplied uniform-moment LTBeam result:

C_1=M_cr,actual/M_cr,uniform=607.7/460.5=1.32.

k_c=1/sqrt(1.32)=0.87.

f=1−0.51−0.871−20.92−0.8^(2)≈0.94.

χ_LT,mod=0.74/0.94≈0.79.

Retaining the source rounded intermediate values:

M_b,Rd=0.791450×10^(3)35510^(−6)/1.0≈407 kNm.

M_A,Ed/M_b,Rd=330/407=0.81<1.0.

The member lateral-torsional buckling resistance is adequate.

2.8 Transverse forces and serviceability scope

Check transverse web forces at supports and concentrated loads where applicable. In this detail, support reactions pass through end plates and the loads enter through the bottom flange, so a separate web transverse-force resistance check is not required.

2.9 Blue Book approach

According to Reference: SCI P363, pages D-76 and D-110,

The design resistances may alternatively be obtained from P363 for the same 305 × 305 × 97 UKC in S355. Page references in this subsection refer to P363.

The supplied diagram gives M_A,Ed=330 kNm, M_B,Ed=320 kNm and maximum V_A,Ed=225 kN. The section is Class 3 in bending.

The tabulated shear resistance is V_c,Rd=721 kN:

225/721=0.31<1.0.

Since V_A,Ed=225 kN is less than 721/2=360.5 kN, no bending reduction for shear is required. The tabulated bending resistance is M_c,y,Rd=513 kNm:

330/513=0.64<1.0.

For the already calculated C_1=1.32 and L=9.0 m, interpolation gives M_b,Rd=406 kNm:

330/406=0.81<1.0.

The alternative tabulated shear, bending and member-buckling checks are all satisfactory. Small tabular differences from the direct rounded calculation are retained as distinct valid methods.

