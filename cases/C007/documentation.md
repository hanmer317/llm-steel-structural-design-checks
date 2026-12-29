> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 4; printed pages 30–40; PDF pages 38–48

C007 Documentation

0. Case Information

Case ID: C007

Title: Simply supported beam with lateral restraint at load application points

Source: SCI P364 – Steel Building Design Worked Examples

Worked Example: 4

Source pages: Printed pp. 30–40; PDF pp. 38–48

1. Problem Definition

1.1 Problem Description

The beam shown in Figure 1.1 is laterally restrained at the ends and at the points of load application only. For the loading shown, design the beam in S275 steel.

Figure 1.1

The design aspects covered are calculation of design actions for ULS, cross section classification, cross-sectional resistance to shear buckling, shear and bending, and lateral torsional buckling resistance. Calculations for vertical deflection under serviceability limit state loading are not given.

References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated.

Permanent actions are a uniformly distributed self weight g=3 kN/m, a concentrated load G_1=40 kN at B and a concentrated load G_2=20 kN at C.

Variable actions are concentrated loads Q_1=60 kN at B and Q_2=30 kN at C. The variable actions are not due to storage and are not independent of each other.

1.2 Extracted Information from Figure

Figure 1.1:

The beam is simply supported at A and D, with a total span of 9000 mm.

Point B is 3000 mm from A, point C is 3000 mm from B, and D is 3000 mm from C.

The concentrated downward loads F_2,d and F_3,d act at B and C, respectively.

The uniformly distributed downward load F_1,d acts along the beam.

1.3 Additional Input Data

Adopt a 457×191×82 UKB in S275 steel. (This information is required to define the fixed section for classification and resistance verification.)

Adopt a buckling length equal to the distance between adjacent lateral restraints, L_cr=3000 mm, with effective length parameter k=1.0. (This information is required to define the member buckling model.)

Adopt secondary beams connected into the web of the primary beam and flexible end plate connections between the primary beam and the columns. (This information is required to establish whether a separate web transverse-force verification is necessary.)

2. Reference Solution

2.1 Actions Loading

2.1.1 Permanent and Variable Actions

g=3 kN/m, G_1=40 kN, G_2=20 kN

Q_1=60 kN, Q_2=30 kN

2.1.2 Partial Factors for Actions

According to Reference: BS EN 1990, UK National Annex, Table NA.A1.2(B),

γ_G=1.35, γ_Q=1.50, ξ=0.925

The combination coefficient ψ_0 is not required for the adopted combination below.

2.1.3 ULS Combined Actions

As the permanent actions are not greater than 4.5 times the variable actions, only Expression (6.10b) is considered. The variable actions are not independent, so there are no accompanying variable actions.

According to Reference: SCI P364, Example 2, Section 2.2.4, printed pp. 10–11; BS EN 1990, Expression (6.10b),

ξγ_G,j,supG_j,sup+γ_G,j,infG_j,inf+γ_Q,1Q_1+γ_Q,iψ_0,iQ_i

F_1,d=ξγ_Gg=0.925×1.35×3=3.7 kN/m

F_2,d=ξγ_GG_1+γ_QQ_1=0.925×1.35×40+1.5×60=140.0 kN

F_3,d=ξγ_GG_2+γ_QQ_2=0.925×1.35×20+1.5×30=70.0 kN

2.2 Design Bending Moments and Shear Forces

The design bending moments and shear forces are obtained from the simply supported beam under the combined design actions, as shown in Figure 2.2.

Figure 2.2 Design actions, shear force and bending moment diagrams

V_A,Ed=133 kN, V_B,Ed=122 kN

M_B,Ed=382 kNm, M_C,Ed=313 kNm

2.3 Buckling Length

There are three segments between the lateral restraints. The maximum bending moment occurs in segment B–C, so only this segment is considered. BS EN 1993-1-1 does not give guidance for determining buckling lengths; take the length between lateral restraints:

L_cr=3000 mm

2.4 Section Properties and Classification

2.4.1 Section Properties

An initial trial section is selected and verified; if inadequate, another section would be selected. Try the adopted 457×191×82 UKB in S275.

According to Reference: SCI P363, section property tables,

h=460.0 mm, b=191.3 mm

t_w=9.9 mm, t_f=16.0 mm, r=10.2 mm

d=407.6 mm, I_y=37100 cm^(4), I_z=1870 cm^(4)

I_w=0.922 dm^(6), i_y=18.8 cm, i_z=4.23 cm

Documentation Note: The source lists the unit of the warping constant as dm^(3). It is corrected to dm^(6), consistent with the dimension of a warping constant and the later substitution I_w=0.922×10^(12) mm^(6). The numerical property and calculations are unchanged.

W_pl,y=1830 cm^(3), W_pl,z=304 cm^(3)

W_el,y=1610 cm^(3), W_el,z=196 cm^(3), A=104 cm^(2)

According to Reference: BS EN 1993-1-1, Clause 3.2.6(1),

E=210000 N/mm^(2)

For buildings in the UK, nominal steel strengths are obtained from the product standard, using the lowest nominal value where a range is given.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.4; BS EN 10025-2, Table 7,

t≤16 mm: f_y=R_eH=275 N/mm^(2)

2.4.2 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt((235)/(f_y))=sqrt((235)/(275))=0.92

Outstand of compression flange:

c=(b−t_w−2r)/(2)=(191.3−9.9−2×10.2)/(2)=80.50 mm

(c)/(t_f)=(80.5)/(16.0)=5.03<9ε=8.28

The flange in compression is Class 1.

Web subject to bending:

c=d=407.6 mm, (c)/(t_w)=(407.6)/(9.9)=41.17<72ε=66.24

Documentation Note: The source labels the Class 1 web limit as c/t_f. It is corrected to c/t_w, consistent with the web ratio already evaluated and Table 5.2. The classification is unchanged.

The web is Class 1 under bending; therefore the section is Class 1 under bending.

2.5 Partial Factors for Resistance

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.15,

γ_M0=1.0, γ_M1=1.0

2.6 Cross-sectional Resistance

2.6.1 Shear Buckling Resistance

The web requires shear buckling verification to BS EN 1993-1-5, Section 5, if:

According to Reference: BS EN 1993-1-1, Clause 6.2.6(6), Equation (6.22),

(h_w)/(t_w)>(72ε)/(η)

Documentation Note: The source cites Equation (6.23) for this web slenderness condition. The reference is corrected to Equation (6.22); the condition, substitutions and conclusion are unchanged.

According to Reference: BS EN 1993-1-5, UK National Annex, NA.2.4,

η=1.0, h_w=h−2t_f=460.0−2×16.0=428.0 mm

(h_w)/(t_w)=(428.0)/(9.9)=43.23<(72×0.92)/(1.0)=66.24

Therefore a separate web shear buckling verification is not required.

2.6.2 Shear Resistance

According to Reference: BS EN 1993-1-1, Clause 6.2.6(1), Equation (6.17),

(V_Ed)/(V_c,Rd)≤1.0

For Class 1 and 2 cross sections, V_c,Rd=V_pl,Rd. For rolled I and H sections with loading parallel to the web:

According to Reference: BS EN 1993-1-1, Clause 6.2.6(3),

A_v=A−2bt_f+t_ft_w+2r≥ηh_wt_w

A_v=104×10^(2)−2×191.3×16.0+16.09.9+2×10.2=4763.2 mm^(2)

ηh_wt_w=1.0×428×9.9=4237.20 mm^(2)

According to Reference: BS EN 1993-1-1, Clause 6.2.6(2), Equation (6.18),

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)=(4763.2275/sqrt(3))/(1.0)×10^(−3)=756 kN

Maximum shear occurs at A:

(V_A,Ed)/(V_c,Rd)=(133)/(756)=0.18<1.0

Therefore the shear resistance is adequate.

2.6.3 Resistance to Bending

According to Reference: BS EN 1993-1-1, Clause 6.2.5(1), Equation (6.12),

(M_Ed)/(M_c,Rd)≤1.0

At the point of maximum moment, B, check whether shear reduces bending resistance:

According to Reference: BS EN 1993-1-1, Clause 6.2.8(2),

V_B,Ed=122 kN<(V_c,Rd)/(2)=(756)/(2)=378 kN

No reduction in bending resistance due to shear is required.

According to Reference: BS EN 1993-1-1, Clause 6.2.5(2), Equation (6.13),

M_c,Rd=M_pl,Rd=(W_pl,yf_y)/(γ_M0)=(1830×10^(3)×275)/(1.0)×10^(−6)=503 kNm

(M_B,Ed)/(M_c,Rd)=(382)/(503)=0.76<1.0

Therefore the bending moment resistance is adequate.

2.7 Buckling Resistance of Member in Bending

If λ_LT≤λ_LT,0, lateral torsional buckling effects may be neglected and only cross-sectional resistances apply.

According to Reference: BS EN 1993-1-1, Clause 6.3.2.2(4); UK National Annex, NA.2.17,

λ_LT,0=0.4

According to Reference: BS EN 1993-1-1, Clause 6.3.2.2(1),

λ_LT=sqrt((W_yf_y)/(M_cr))

For Class 1 or 2 cross sections, use W_y=W_pl,y.

BS EN 1993-1-1 does not give a method for determining M_cr. The Access Steel method below determines λ_LT directly, without calculating M_cr. Consider segment B–C.

Figure 2.7.1 Bending moment distribution in segment B–C

According to Reference: Access Steel, document SN002,

λ_LT=(1)/(sqrt(C_1))UVλ_zsqrt(β_w)

U=sqrt((W_pl,yg)/(A)sqrt((I_z)/(I_w))), g=sqrt(1−(I_z)/(I_y))

g=sqrt(1−(1870)/(37100))=0.97

U=sqrt((1830×10^(3)×0.97)/(104×10^(2))sqrt((1870×10^(4))/(0.922×10^(12))))=0.88

For doubly symmetric sections:

V=1+(1)/(20)(λ_z)/(h/t_f)^(2)^(−1/4)

λ_z=(kL)/(i_z)=(3000)/(42.3)=70.92

V=1+(1)/(20)(70.92)/(460/16)^(2)^(−1/4)=0.94

β_w=(W_y)/(W_pl,y)=1.0

λ_z=(λ_z)/(λ_1), λ_1=πsqrt((E)/(f_y))=πsqrt((210000)/(275))=86.8

λ_z=(70.92)/(86.8)=0.82

The factor 1/sqrt(C_1) accounts for the shape of the bending moment diagram:

ψ=(M_C,Ed)/(M_B,Ed)=(313)/(382)=0.82

According to Reference: Access Steel, document SN002, Table 2.1,

For ψ=0.82, the coefficient is 1/sqrt(C_1)=0.92.

λ_LT=0.92×0.88×0.94×0.82sqrt(1.0)=0.62>0.4

The lateral torsional buckling resistance must therefore be verified.

According to Reference: BS EN 1993-1-1, Clause 6.3.2.1(1), Equation (6.54),

(M_Ed)/(M_b,Rd)≤1.0

According to Reference: BS EN 1993-1-1, Clause 6.3.2.1(3), Equation (6.55),

M_b,Rd=χ_LTW_y(f_y)/(γ_M1)

For UKB sections, use the rolled-section method in Clause 6.3.2.3:

According to Reference: BS EN 1993-1-1, Clause 6.3.2.3(1), Equation (6.57),

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−βλ_LT^(2)))≤1.0, χ_LT≤(1)/(λ_LT^(2))

Φ_LT=0.51+α_LTλ_LT−λ_LT,0+βλ_LT^(2)

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.17,

λ_LT,0=0.4, β=0.75, (h)/(b)=(460.0)/(191.3)=2.40

Since 2<2.40<3.1, use buckling curve c.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.16, and Table 6.3,

α_LT=0.49

Φ_LT=0.51+0.490.62−0.4+0.75×0.62^(2)=0.70

χ_LT=(1)/(0.70+sqrt(0.70^(2)−0.75×0.62^(2)))=0.87

(1)/(λ_LT^(2))=(1)/(0.62^(2))=2.60, 0.87<1.0<2.60

Therefore, adopt χ_LT=0.87.

To account for the bending moment distribution:

According to Reference: BS EN 1993-1-1, Clause 6.3.2.3(2), Equation (6.58); UK National Annex, NA.2.18,

χ_LT,mod=(χ_LT)/(f)≤1.0

f=1−0.51−k_c1−2λ_LT−0.8^(2)≤1.0, k_c=(1)/(sqrt(C_1))=0.92

f=1−0.51−0.921−20.62−0.8^(2)=0.96

χ_LT,mod=(0.87)/(0.96)≈0.91

Documentation Note: The source first adopts χ_LT=0.87, but then substitutes 0.88 in the modified reduction factor. The earlier adopted value is retained: χ_LT,mod=0.87/0.96≈0.91, replacing 0.92. Using this rounded factor consistently gives M_b,Rd=458 kNm instead of 463 kNm. The utilization remains approximately 0.83 and the adequacy conclusion is unchanged.

For this beam, use χ_LT=χ_LT,mod in the buckling resistance:

M_b,Rd=χ_LT,modW_pl,y(f_y)/(γ_M1)=0.91×1830×10^(3)×(275)/(1.0)×10^(−6)=458 kNm

Documentation Note: The source repeats Equation (6.55) with γ_M0 in the denominator. It is corrected to γ_M1, consistent with the earlier equation and Clause 6.3.2.1(3). Both factors are 1.0, so this notation correction has no numerical effect.

(M_B,Ed)/(M_b,Rd)=(382)/(458)=0.83<1.0

Therefore the member buckling resistance is adequate.

2.7.1 Resistance of the Web to Transverse Forces

No separate transverse-force verification is required because secondary beams connect into the primary beam web and flexible end plates connect the primary beam to the columns.

2.8 Blue Book Approach

Design resistances may also be obtained from SCI P363. Page references in this section are to that publication unless stated otherwise. Consider the 457×191×82 UKB in S275.

2.8.1 Design Bending Moments and Shear Forces

V_A,Ed=133 kN, V_B,Ed=122 kN, M_Ed=382 kNm

2.8.2 Cross Section Classification

According to Reference: SCI P363, page C-67,

The section is Class 1 under bending.

2.8.3 Cross-sectional Resistance

According to Reference: SCI P363, page C-104,

V_c,Rd=756 kN, (V_Ed)/(V_c,Rd)=(133)/(756)=0.18<1.0

Therefore the shear resistance is adequate.

V_B,Ed=122 kN<(756)/(2)=378 kN

No reduction in bending resistance is required.

According to Reference: SCI P363, page C-67,

M_c,y,Rd=504 kNm, (M_Ed)/(M_c,y,Rd)=(382)/(504)=0.76<1.0

Therefore the bending moment resistance is adequate.

2.8.4 Member Buckling Resistance

Consider span B–C, with L_cr=3.0 m.

Figure 2.8.4 Bending moment distribution in segment B–C

From Section 2.7 of this documentation:

(1)/(sqrt(C_1))=0.92, C_1=(1)/(0.92)^(2)=1.18

Documentation Note: The source refers to its Section 4.7 for 1/sqrt(C_1), although that factor is derived in its Section 4.8. The internal reference is aligned to Section 2.7 of this documentation. The factor and Blue Book calculation are unchanged.

According to Reference: SCI P363, page C-67,

Interpolating for C_1=1.18 and L=3 m:

M_b,Rd=449 kNm, (M_Ed)/(M_b,Rd)=(382)/(449)=0.85<1.0

Therefore the buckling resistance is adequate.

