> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN JRC96658 Eurocodes Background and Applications Design of Steel Buildings; Chapter 1 Example 6; printed pages 68–72; PDF pages 84–88

C089 Documentation

0. Case Information

Case ID: C089

Title: Column A–C under major-axis bending and compression

Source: EUR 27346 EN JRC96658 Eurocodes Background and Applications Design of Steel Buildings

Worked Example: Chapter 1 Example 6

Source pages: Printed pp. 68–72; PDF pp. 84–88

1. Problem Definition

1.1 Problem Description

Verify the safety of the full 6.0 m column A–C of a typical industrial building, illustrated in Figure 1.1. The column’s section is an IPE 360 (E=210 GPa and G=81 GPa) in S355 steel. The design loading is described in Figure 1.1. It can be assumed that shear is small enough to be neglected in the verification of the member. The structure is assumed to be a sway frame. So, in accordance with the second method described in 5.2.2(7)b of EC3-1-1, the design internal forces (given in Figure 1.1) were obtained from a second-order analysis and the buckling length in the plane of the framework (plane x-z) to be used in the design checks is given by L_E,y=6.0 m, equal to the real length. For the buckling length in the x-y plane, consider that the column is braced at the bottom, at mid-height and at the top.

Figure 1.1

1.2 Extracted Information from Figure

The column has base A, mid-height point B and top C. Its total height is 6.0 m, divided into two 3.0 m portions. A is shown fixed, with lateral restraints at B and C. The x axis is vertical, z is horizontal and y is perpendicular to the drawing plane. The major-axis bending-moment diagram is linear, from zero at A to a negative moment of magnitude 220.0 kNm at C. The axial-force diagram gives constant compression of 280.0 kN over the full height.

1.3 Additional Input Data

No additional input data are required beyond Sections 1.1 and 1.2.

2. Reference Solution

2.1 Geometrical characteristics and cross section classification

Documentation Note: The original opening calls the member column A–B, but the same problem specifies the full 6.0 m column and its drawing labels A at the base, B at mid-height and C at the top. The verification target is named A–C to match that geometry and the existing full-height calculation. The 6.0 m in-plane length, 3.0 m lateral segments, design actions and numerical results are unchanged.

Geometrical characteristics of the IPE 360:

A=72.73 cm^(2), h=360 mm, b=170 mm.

W_el,y=903.6 cm^(3), W_pl,y=1019 cm^(3).

I_y=16270 cm^(4), i_y=14.95 cm.

W_el,z=122.8 cm^(3), W_pl,z=191.1 cm^(3).

I_z=1043 cm^(4), i_z=3.79 cm.

I_T=37.32 cm^(4),  I_W=313.6×10^(3) cm^(6).

EC3-1-1 does not provide criteria for the definition of the cross-sectional class to be considered in the verification of the stability of a member, for the common case in which the class varies along the member as a consequence of varying internal forces. Following the guidance from the SEMI-COMP+ project (Greiner et al., 2011), the classification for member buckling design may be established as an equivalent class based on the cross-section with maximum first-order utilization factor. In this case (see Figure 2.1), since the utilization factor is maximum at cross-section C (UF=0.61), the classification of the beam-column for member buckling design corresponds to the cross-sectional class of section C.

As this section is subjected to bending and compression, the position of the neutral axis for the situation of complete plastification of the section, which is necessary for the classification of the web, depends on the relation between the bending moment and the axial force. Following again the guidance from the SEMI-COMP+ project, the position of the neutral axis, for fully plastic stress distributions, may be obtained by the following equation:

According to Reference: SEMI-COMP+ project, Greiner et al., 2011 (as cited by EUR 27346 EN, Chapter 1 Example 6),

Using c=298.6×10^(−3) m, t_w=8×10^(−3) m, W_pl,y=1019×10^(−6) m^(3), N=−280 kN and M=−220 kNm, the substitution is evaluated below. The radicand R of the expression is evaluated separately below.

α=(1)/(2)+(M)/(N)(1)/(c)−(1)/(2c)sqrt(R).

R=c(N)/(M)^(2)+(N^(2)4W_pl,y−c^(2)t_w)/(M^(2)t_w)+4.

R=298.6×10^(−3)(−280)/(−220)^(2)+

(−280^(2)4×1019×10^(−6)−298.6×10^(−3)^(2)×8×10^(−3))/(−220^(2)×8×10^(−3))+4=4.82513.

α=(1)/(2)+(−220)/(−280)(1)/(298.6×10^(−3))−(1)/(2×298.6×10^(−3))sqrt(4.82513)=0.759.

Figure 2.1

For the web in bending and compression,

According to Reference: EN 1993-1-1, Table 5.2,

(c)/(t)=(298.6)/(8)=37.3>(396ε)/(13α−1)=(396×0.81)/(13×0.759−1)=36.2.

Not of Class 1.

(c)/(t)=(298.6)/(8)=37.3<(456ε)/(13α−1)=(456×0.81)/(13×0.759−1)=41.7.

Class 2.

Compressed flange:

(c)/(t)=(170/2−8/2−18)/(12.7)=5.0<9ε=9×0.81=7.3.

Class 1.

Therefore, the section is Class 2. Note that if the cross-sectional class were established based on the internal forces at section A (compression only), the class of the member for the stability check would be 4.

2.2 Verification of the cross section resistance

Based on the internal-force diagrams, section C is the critical cross-section, with M_y,Ed=220.0 kNm and N_Ed=280.0 kN.

Since

N_pl,Rd=f_yA/γ_M0=2581.9 kN,

N_Ed=280.0 kN<0.25N_pl,Rd=645.5 kN,

and

N_Ed=280.0 kN<0.5h_wt_wf_y/γ_M0=475.1 kN,

According to Reference: EN 1993-1-1, 6.2.9.1(4),

it is not necessary to reduce the plastic bending resistance, which is therefore given by:

M_pl,y,Rd=W_pl,yf_y/γ_M0=361.7 kNm>M_y,Ed=220.0 kNm.

It is further noted that strictly speaking the resistance of cross-section A and the section 1.20 m apart from the top (Class 4 and 3, respectively) should also be checked; although those calculations are not here presented, the safety of those sections is also verified.

2.3 Verification of the stability of the member

In this example only Method 2 is applied. As the member is susceptible to torsional deformations (thin-walled open cross-section), it is assumed that lateral-torsional buckling constitutes the relevant instability mode. Since M_z,Ed=0, the following conditions must be verified:

According to Reference: EN 1993-1-1, 6.3.3; EUR 27346 EN, Chapter 1, Equations 1.71 and 1.72,

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.00.

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.00.

The following steps are required to calculate the buckling reduction factors χ_y, χ_z, χ_LT and the interaction factors k_yy and k_zy.

2.3.1 Characteristic resistance of the section

Step 1:

N_Rk=Af_y=72.73×10^(−4)×355×10^(3)=2581.9 kN.

M_y,Rk=W_pl,yf_y=1019×10^(−6)×355×10^(3)=361.7 kNm.

2.3.2 Reduction coefficients due to flexural buckling

Step 2: reduction coefficients χ_y and χ_z.

Plane x-z: L_E,y=6.0 m.

λ_y=(L_E,y)/(i_y)(1)/(λ_1)=(6.0)/(14.95×10^(−2))(1)/(93.9×0.81)=0.53.

According to Reference: EN 1993-1-1, Table 6.2,

Since α_y=0.21 (I rolled section, with h/b>1.2, t_f<40 mm and buckling about y axis),

Φ_y=0.68,  χ_y=0.90.

Plane x-y: L_E,z=3.0 m, assuming that secondary beams prevent displacements of the braced cross-sections in the y direction.

λ_z=(L_E,z)/(i_z)(1)/(λ_1)=(3.0)/(3.79×10^(−2))(1)/(93.9×0.81)=1.04.

Since α_z=0.34 (I rolled section, with h/b>1.2, t_f<40 mm and buckling about z axis),

Φ_z=1.18,  χ_z=0.58.

Documentation Note: The source uses the symbol αLT for the two flexural-buckling imperfection factors and calls the IPE member an H rolled section. These labels are corrected to αy and αz for the I rolled section. The stated factors, buckling reductions and subsequent source calculation are unchanged.

2.3.3 Lateral torsional buckling reduction

Step 3: calculation of χ_LT using the alternative method applicable to rolled or equivalent welded sections.

According to Reference: EN 1993-1-1, 6.3.2.3; EUR 27346 EN, Equation 1.45 and Table 1.20,

The length between braced sections is L=3.00 m. Using Equation (1.45) and Table 1.20 for a member subjected to unequal end moments gives:

ψ=0.50,  C_1=1.31,  M_cr=649.9 kNm,  λ_LT=0.75.

As α_LT=0.49 (rolled I sections with h/b>2: curve c), taking λ_LT,0=0.4 and β=0.75 gives:

Φ_LT=0.80,  χ_LT=0.79.

The correction factor k_c, according to Table 1.24 (Table 6.6 of EC3-1-1), with ψ=0.50, is given by:

k_c=(1)/(1.33−0.33ψ)=0.86.

According to Reference: EUR 27346 EN, Equation 1.60,

f=1−0.51−0.861−2.00.75−0.8^(2)=0.93.

The modified lateral-torsional buckling reduction factor is obtained:

χ_LT,mod=0.79/0.93=0.85.

2.3.4 Interaction factors

Step 4: interaction factors k_yy and k_zy.

Because the member is susceptible to torsional deformations, the interaction factors are obtained from Table B.2 of EC3-1-1.

First, the equivalent factors of uniform moment C_my and C_mLT are obtained based on the bending moment diagram, between braced sections according to the z direction in case of C_my and laterally in case of C_mLT. The factor C_my is taken for a non-sway structure, in accordance with the second method described in clause 5.2.2(7)b of EC3-1-1, that was adopted in this example.

Assuming a member braced in z direction and laterally at the base and top, the factors C_my and C_mLT must be calculated based on the bending moment diagram along the total length of the member; since the bending moment diagram is linear, defined by M_y,Ed,base=0 kNm, M_y,Ed,1/2height=−110 kNm and M_y,Ed,top=−220 kNm, based on Table B.2 of EC3-1-1,

ψ=(M_y,Ed,base)/(M_y,Ed,top)=(0)/(−220)=0.0.

C_my=0.60+0.40.0=0.60 >0.40.

And

ψ=(M_y,Ed,1/2height)/(M_y,Ed,top)=(−110)/(−220)=0.5.

C_mLT=0.60+0.40.5=0.80 >0.40.

The interaction factors k_yy and k_zy are given by:

k_yy=C_my1+λ_y−0.2(N_Ed)/(χ_yN_Rk/γ_M1).

k_yy=0.601+0.53−0.2(280.0)/(0.90×2581.9/1.00)≈0.624.

As

k_yy=0.624≤C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1)=0.658,

then k_yy=0.624.

k_zy=1−(0.1λ_z)/(C_mLT−0.25)(N_Ed)/(χ_zN_Rk/γ_M1).

k_zy=1−(0.1×1.04)/(0.80−0.25)(280.0)/(0.58×2581.9/1.00)=0.965.

The lower bound is

1−(0.1)/(C_mLT−0.25)(N_Ed)/(χ_zN_Rk/γ_M1)=0.966,

The calculated value 0.965 is below the lower bound 0.966, therefore adopt k_zy=0.966.

Documentation Note: The source reports the direct kzy calculation as 0.966 and its lower-bound expression as 0.947. Substituting the preceding displayed values C_mLT = 0.80, λz = 1.04, NEd = 280.0 kN, χz = 0.58, NRk = 2581.9 kN and γM1 = 1.00 gives 0.965 for the direct expression and 0.966 for the bound. The comparison is corrected and the bound governs. The adopted kzy = 0.966 and both final adequacy checks remain unchanged.

2.3.5 Final interaction checks

Step 5: finally, the verification of Equations (1.71) and (1.72) yields:

(280.0)/(0.90×2581.9/1.00)+0.624(220.0)/(0.85×361.7/1.00)≈0.57<1.00.

(280.0)/(0.58×2581.9/1.00)+0.966(220.0)/(0.85×361.7/1.00)=0.88<1.00.

It is concluded that the section IPE 360 in steel S355 is adequate.

Documentation Note: The first final interaction is printed as 0.56; the displayed source factors give 0.567, reported here as 0.57. The adequacy conclusion is unchanged. The concluding section name HEB320 belongs to the next example; it is corrected to the IPE360 used throughout this example. The following Example 7 is not part of this case.

