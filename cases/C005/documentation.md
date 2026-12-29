> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 2; printed pages 9–19; PDF pages 17–27

C005 Documentation

0. Case Information

Case ID: C005

Title: Simply supported laterally restrained beam

Source: SCI P364 – Steel Building Design Worked Examples

Worked Example: 2

Source pages: Printed pp. 9–19; PDF pp. 17–27

1. Problem Definition

1.1 Problem Description

The beam shown in Figure 1.1 is fully laterally restrained along its length and has bearing lengths of 50 mm at the unstiffened supports and 75 mm under the point load. Design the beam in S275 steel for the loading shown below.

Figure 1.1

The design aspects covered in this example are:

Calculation of design values of actions for ULS and SLS.

Cross section classification.

Cross-sectional resistance: shear buckling, shear and bending moment.

Resistance of web to transverse forces.

Vertical deflection of beam at SLS.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

Permanent actions: uniformly distributed load, including self weight, g_1=15 kN/m; concentrated load G_2=40 kN.

Variable actions: uniformly distributed load q_1=30 kN/m; concentrated load Q_2=50 kN.

The variable actions are not due to storage and are not independent of each other.

1.2 Extracted Information from Figure

Figure 1.1:

The beam is supported at both ends, with a span of 6500 mm between the supports.

The concentrated downward load F_2,d acts at mid-span, 3250 mm from each support.

The uniformly distributed downward load F_1,d acts along the beam.

Each support has a bearing length of 50 mm along the beam.

The concentrated load is applied through a bearing length of 75 mm along the beam at mid-span.

1.3 Additional Input Data

Adopt a 533×210×92 UKB in S275 steel. (This information is required to define the fixed section for classification and resistance verification.)

For the end-bearing verification, adopt an unstiffened web without longitudinal stiffeners and an end distance c=0 mm. (This information is required to define the transverse-force loading configuration and effective bearing length.)

For SLS, consider only vertical deflection under variable actions, with a limit of L/360. The permanent actions occur during construction before brittle finishes are added. (This information is required to define the serviceability load case and acceptance limit.)

2. Reference Solution

2.1 Actions Loading

2.1.1 Permanent Actions

Uniformly distributed load, including self weight:

g_1=15 kN/m

Concentrated load:

G_2=40 kN

2.1.2 Variable Actions

q_1=30 kN/m, Q_2=50 kN

The variable actions are not due to storage and are not independent of each other.

2.1.3 Partial Factors for Actions

For structural members not involving geotechnical actions, the partial factors for ULS design should be obtained from Table A1.2(B), as modified by the National Annex.

According to Reference: BS EN 1990, A1.3.1(4); UK National Annex to BS EN 1990, Table NA.A1.2(B),

γ_G=1.35, γ_Q=1.50, ξ=0.925

Note: For this example, the combination coefficient ψ_0 is not required; see Section 2.1.4.

2.1.4 Design Values of Combined Actions for Ultimate Limit State

BS EN 1990 presents two options for determining the effect due to combination of actions for ULS verification: Expression (6.10), or the less favourable combination from Expressions (6.10a) and (6.10b). The UK National Annex allows the designer to choose either option. Here Expressions (6.10a) and (6.10b) are considered.

According to Reference: BS EN 1990, Expressions (6.10a) and (6.10b); UK National Annex, Table NA.A1.2(B),

γ_Gj,supG_j,sup+γ_Gj,infG_j,inf+γ_Q,1ψ_0,1Q_1+γ_Q,iψ_0,iQ_i

ξγ_Gj,supG_j,sup+γ_Gj,infG_j,inf+γ_Q,1Q_1+γ_Q,iψ_0,iQ_i

Subscript ‘sup’ defines an unfavourable action; ‘inf’ defines a favourable action.

According to the National Annex, these expressions may be used where ULS ‘STR’ is considered, the structure is to be constructed in the UK, and only one variable action is present from categories A to H except E, storage.

Expression (6.10b) will normally govern in the UK, except where permanent actions are greater than 4.5 times the variable actions. As this is not the case here, only Expression (6.10b) is considered. The variable actions are not independent, so there are no accompanying variable actions and Q_i is not considered.

UDL, including self weight:

F_1,d=ξγ_Gg_1+γ_Qq_1=0.925×1.35×15+1.5×30=63.7 kN/m

Concentrated load:

F_2,d=ξγ_GG_2+γ_QQ_2=0.925×1.35×40+1.5×50=125.0 kN

2.2 Design Bending Moments and Shear Forces

L=6500 mm

Maximum design bending moment occurs at mid-span:

M_Ed=(F_1,dL^(2))/(8)+(F_2,dL)/(4)=(63.7×6.5^(2))/(8)+(125×6.5)/(4)=539.5 kNm

Maximum design shear force occurs at the supports:

V_Ed=(F_1,dL)/(2)+(F_2,d)/(2)=(63.7×6.5)/(2)+(125)/(2)=269.5 kN

Design shear force at mid-span:

V_c,Ed=V_Ed−(F_1,dL)/(2)=269.50−(63.7×6.5)/(2)=62.5 kN

2.3 Section Properties

533×210×92 UKB in S275. From section property tables:

According to Reference: SCI P363,

h=533.1 mm, b=209.3 mm

t_w=10.1 mm, t_f=15.6 mm, r=12.7 mm

d=476.5 mm, I_y=55200 cm^(4)

W_pl,y=2360 cm^(3), A=117 cm^(2)

According to Reference: BS EN 1993-1-1, 3.2.6(1),

E=210000 N/mm^(2)

For buildings that will be built in the UK, nominal yield and ultimate strengths should be obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For S275 steel and t≤16 mm:

According to Reference: BS EN 10025-2, Table 7,

f_y=R_eH=275 N/mm^(2)

2.4 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt((235)/(f_y))=sqrt((235)/(275))=0.92

Outstand of compression flange:

c=(b−t_w−2r)/(2)=(209.3−10.1−2×12.7)/(2)=86.90 mm

(c)/(t_f)=(86.90)/(15.6)=5.57

The limiting value for Class 1 is:

(c)/(t_f)≤9ε=9×0.92=8.28

5.57<8.28

Therefore the flange is Class 1 under compression.

Web subject to bending:

c=d=476.5 mm, (c)/(t_w)=(476.5)/(10.1)=47.18

The limiting value for Class 1 is:

(c)/(t_w)≤72ε=72×0.92=66.24

47.18<66.24

Therefore the web is Class 1 under bending. Therefore the section is Class 1 under bending.

2.5 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15,

γ_M0=1.0, γ_M1=1.0

2.6 Cross-sectional Resistance

2.6.1 Shear Buckling

The shear buckling resistance for webs should be verified according to Section 5 of BS EN 1993-1-5 if:

According to Reference: BS EN 1993-1-1, 6.2.6(6), Equation (6.22),

(h_w)/(t_w)>(72ε)/(η)

Documentation Note: The source labels this shear-buckling condition as Equation (6.23). The reference is corrected to Equation (6.22) in BS EN 1993-1-1, 6.2.6(6). The condition and calculation are unchanged.

According to Reference: UK National Annex to BS EN 1993-1-5, NA.2.4,

η=1.0

h_w=h−2t_f=533.1−2×15.6=501.9 mm

(h_w)/(t_w)=(501.9)/(10.1)=49.7, (72ε)/(η)=72(0.92)/(1.0)=66.2

49.7<66.2

Therefore the shear buckling resistance of the web does not need to be verified.

2.6.2 Shear Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.6(1), Equation (6.17),

(V_Ed)/(V_c,Rd)≤1.0

V_c,Rd is the design plastic shear resistance V_pl,Rd.

According to Reference: BS EN 1993-1-1, 6.2.6(2), Equation (6.18),

V_c,Rd=V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)

A_v is the shear area for rolled I and H sections with the load applied parallel to the web.

According to Reference: BS EN 1993-1-1, 6.2.6(3),

A_v=A−2bt_f+t_ft_w+2r, A_v≥ηh_wt_w

A_v=117×10^(2)−2×209.3×15.6+15.610.1+2×12.7

A_v=5723.6 mm^(2)

ηh_wt_w=1.0×501.9×10.1=5069.2 mm^(2)

Therefore, A_v=5723.6 mm^(2).

V_pl,Rd=(5723.6275/sqrt(3))/(1.0)×10^(−3)=909 kN

V_Ed=269.5 kN, (V_Ed)/(V_c,Rd)=(269.5)/(909)=0.30<1.0

Therefore the shear resistance of the section is adequate.

2.6.3 Resistance to Bending

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.5(1), Equation (6.12),

(M_Ed)/(M_c,Rd)≤1.0

At mid-span, the point of maximum bending moment, verify whether shear reduces bending resistance.

According to Reference: BS EN 1993-1-1, 6.2.8(2),

V_c,Rd/2=909/2=454.5 kN

V_c,Ed=62.5 kN<454.5 kN

Therefore no reduction in bending resistance due to shear is required. The design resistance for Class 1 and 2 cross sections is:

According to Reference: BS EN 1993-1-1, 6.2.5(2), Equation (6.13),

M_c,Rd=M_pl,Rd=(W_pl,yf_y)/(γ_M0)=(2360×10^(3)×275)/(1.0)×10^(−6)=649.0 kNm

(M_Ed)/(M_c,Rd)=(539.5)/(649)=0.83<1.0

Therefore the bending moment resistance is adequate.

2.7 Resistance of the Web to Transverse Forces

This verification is only required when there is bearing on the beam. BS EN 1993-1-1 does not give design verifications for web resistance; designers are referred to BS EN 1993-1-5. References in this subsection are to BS EN 1993-1-5.

Verify that:

According to Reference: BS EN 1993-1-5, 6.6(1), Equation (6.14),

η_2=(F_Ed)/(f_ywL_efft_w/γ_M1)≤1.0

F_Ed is the design transverse force, taken here as the support shear because the supports have the smallest bearing lengths, 50 mm.

F_Rd=(f_ywL_efft_w)/(γ_M1), L_eff=χ_Fℓ_y

According to Reference: BS EN 1993-1-5, 6.4(1), Equations (6.3) and (6.4),

χ_F=(0.5)/(λ_F)≤1.0, λ_F=sqrt((ℓ_yt_wf_yw)/(F_cr))

Determine ℓ_y and λ_F. The force is applied to one flange adjacent to an unstiffened end, with the compression flange restrained; therefore the loading is Type c).

According to Reference: BS EN 1993-1-5, 6.1(2)c) and Figure 6.1,

The stiff bearing length is the length over which load is effectively distributed at a slope of 1:1. It should not exceed h_w.

According to Reference: BS EN 1993-1-5, 6.3(1) and Figure 6.2,

s_s=50 mm<h_w=501.9 mm

For webs without longitudinal stiffeners, obtain k_F from Figure 6.1. For Type c):

According to Reference: BS EN 1993-1-5, 6.4(2) and Figure 6.1,

k_F=2+6(s_s+c)/(h_w)≤6, c=0 mm

k_F=2+6(50+0)/(501.9)=2.60<6

For Type c), ℓ_y is the smallest of the values from Equations (6.10), (6.11) and (6.12).

According to Reference: BS EN 1993-1-5, 6.5(2), Equation (6.10),

ℓ_y=s_s+2t_f1+sqrt(m_1+m_2)

This length is limited to the distance between adjacent stiffeners. There are no stiffeners here, so this limit is neglected.

According to Reference: BS EN 1993-1-5, 6.5(3), Equations (6.11) and (6.12),

ℓ_y=ℓ_e+t_fsqrt((m_1)/(2)+(ℓ_e)/(t_f)^(2)+m_2)

ℓ_y=ℓ_e+t_fsqrt(m_1+m_2)

Where:

According to Reference: BS EN 1993-1-5, Equation (6.13),

ℓ_e=(k_FEt_w^(2))/(2f_ywh_w)≤s_s+c

ℓ_e=(2.6×210000×10.1^(2))/(2×275×501.9)=201.77 mm>50.0 mm

Therefore ℓ_e=s_s+c=50.0 mm. Factors m_1 and m_2 are:

According to Reference: BS EN 1993-1-5, 6.5(1), Equation (6.8),

m_1=(f_yfb_f)/(f_ywt_w)=(275×209.3)/(275×10.1)=20.72

According to Reference: BS EN 1993-1-5, 6.5(1), Equation (6.9),

m_2=0.02h_w/t_f^(2)=0.02501.9/15.6^(2)=20.70 λ_F>0.5

m_2=0 λ_F≤0.5

a) First, consider m_2=0.

According to Reference: BS EN 1993-1-5, Equation (6.10),

ℓ_y=50+2×15.61+sqrt(20.72+0)=223.22 mm

According to Reference: BS EN 1993-1-5, Equation (6.11),

ℓ_y=50+15.6sqrt(20.72/2+50/15.6^(2)+0)=120.86 mm

According to Reference: BS EN 1993-1-5, Equation (6.12),

ℓ_y=50+15.6sqrt(20.72+0)=121.01 mm

120.86<121.01<223.22

Therefore ℓ_y=120.86 mm.

According to Reference: BS EN 1993-1-5, 6.4(1), Equation (6.5),

F_cr=0.9k_FE(t_w^(3))/(h_w)=0.9×2.6×210000(10.1^(3))/(501.9)×10^(−3)=1009 kN

According to Reference: BS EN 1993-1-5, 6.4(1), Equation (6.4),

λ_F=sqrt((120.86×10.1×275)/(1009×10^(3)))=0.58>0.5

As λ_F>0.5, m_2 must be determined and ℓ_y recalculated.

b) Recalculate for m_2=20.70.

According to Reference: BS EN 1993-1-5, Equation (6.10),

ℓ_y=50+2×15.61+sqrt(20.72+20.70)=282.00 mm

According to Reference: BS EN 1993-1-5, Equation (6.11),

ℓ_y=50+15.6sqrt(20.72/2+50/15.6^(2)+20.70)=150.29 mm

According to Reference: BS EN 1993-1-5, Equation (6.12),

ℓ_y=50+15.6sqrt(20.72+20.70)=150.40 mm

150.29<150.40<282.00

Therefore ℓ_y=150.29 mm.

According to Reference: BS EN 1993-1-5, 6.4(1), Equation (6.4),

λ_F=sqrt((150.29×10.1×275)/(1009×10^(3)))=0.64>0.5

As 0.64>0.5, adopt λ_F=0.64. Determine χ_F:

According to Reference: BS EN 1993-1-5, 6.4(1), Equation (6.3),

χ_F=0.5/λ_F=0.5/0.64=0.78≤1.0

Determine L_eff:

According to Reference: BS EN 1993-1-5, 6.2(1), Equation (6.2),

L_eff=χ_Fℓ_y=0.78×150.29=117.23 mm

Determine F_Rd:

According to Reference: BS EN 1993-1-5, 6.2(1), Equation (6.1),

F_Rd=(275×117.23×10.1)/(1.0)×10^(−3)=326 kN

Determine η_2:

According to Reference: BS EN 1993-1-5, 6.6(1), Equation (6.14),

η_2=(F_Ed)/(f_ywL_efft_w/γ_M1)=(V_Ed)/(F_Rd)=(269.5)/(326)=0.83<1.0

Therefore the web resistance to transverse forces is adequate.

2.8 Vertical Deflection at Serviceability Limit State

A structure should be designed and constructed such that all relevant serviceability criteria are satisfied.

According to Reference: BS EN 1993-1-1, 7.1(1),

No specific requirements at SLS are given in BS EN 1993-1-1, 7.1; it is left for the project to specify limits, associated combinations of actions and the analysis model. Guidance on selection of criteria is given in BS EN 1990, A.1.4.

For this example, only vertical deflection under variable actions is considered, because excessive deflection would damage brittle finishes added after the permanent actions have occurred. The limiting deflection is span/360, consistent with common design practice.

2.8.1 Design Values of Combined Actions at Serviceability Limit State

SLS partial factors on actions are unity and Expression (6.14a) is used. The variable actions are not independent, so no combination factors ψ_i are required.

According to Reference: BS EN 1990, A1.4.1(1) and Expression (6.14a),

F_1,d,ser=g_1+q_1, F_2,d,ser=G_2+Q_2

The permanent actions occur during construction, so only variable actions are considered for the functioning of the structure.

According to Reference: BS EN 1990, A1.4.3(3),

F_1,d,ser=q_1=30.0 kN/m, F_2,d,ser=Q_2=50.0 kN

2.8.2 Design Value of Deflection

The vertical deflection is given by:

w=(1)/(EI_y)(5F_1,d,serL^(4))/(384)+(F_2,d,serL^(3))/(48)

w=(1)/(210000×55200×10^(4))(5×30×6500^(4))/(384)+(50000×6500^(3))/(48)

w=8.5 mm

The vertical deflection limit is:

w_lim=L/360=6500/360=18.1 mm

8.5 mm<18.1 mm

Therefore the vertical deflection of the beam is satisfactory.

2.9 Blue Book Approach

The design resistances may be obtained from SCI publication P363. Page references in this subsection are to P363 unless otherwise stated. Consider the 533×210×92 UKB in S275.

2.9.1 Design Values of Actions for Ultimate Limit State

V_Ed=269.5 kN, V_c,Ed=62.5 kN, M_Ed=539.5 kNm

2.9.2 Cross Section Classification

Under bending about the major y–y axis the cross section is Class 1.

According to Reference: SCI P363, page C-66,

2.9.3 Shear Resistance

According to Reference: SCI P363, page C-103,

V_c,Rd=909 kN, (V_Ed)/(V_c,Rd)=(269.5)/(909)=0.30<1.0

Therefore the shear resistance is adequate.

2.9.4 Bending Resistance

V_c,Rd/2=909/2=454.5 kN>V_c,Ed=62.5 kN

Therefore there is no reduction in bending resistance.

According to Reference: SCI P363, page C-66,

M_c,y,Rd=649 kNm, (M_Ed)/(M_c,y,Rd)=(539.5)/(649)=0.83<1.0

Therefore the bending moment resistance is adequate.

2.9.5 Resistance of the Web to Transverse Forces at the End of the Beam

F_Ed=V_Ed=269.5 kN, s_s+c=50+0=50 mm

For s_s=50 mm and c=0:

According to Reference: SCI P363, page C-103,

F_Rd=324 kN, (F_Ed)/(F_Rd)=(269.5)/(324)=0.83<1.0

Therefore the resistance of the web to transverse forces is adequate.

Note: The Blue Book does not include deflection values, so the SLS verification must be carried out as in Section 2.8 of this documentation.

