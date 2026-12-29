> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 12; printed pages 125-138; PDF pages 133-146

C014 Documentation

0. Case Information

Case ID: C014

Title: Major axis bending and compression of a Class 3 section

Source: SCI P364 - Steel Building Design: Worked Examples - Open Sections

Worked Example: 12

Source pages: Printed pp. 125-138; PDF pp. 133-146

1. Problem Definition

1.1 Problem Description

The beam shown in Figure 1.1 is subject to compression force and a concentrated load at its mid-span. The beam is restrained against lateral movement and torsion by the secondary beam connected at its mid-span, but is otherwise unrestrained. The beam is assumed to be pinned at its ends in both the major and minor axes. Verify the adequacy of a 457 × 191 × 67 UKB in S355 steel.

The design aspects covered are:

Cross section classification

Cross sectional resistance:

Shear buckling

Shear

Moment

Lateral torsional buckling resistance

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The beam extends from A to C over an overall length of 6000 mm.

Point B is located at mid-span, 3000 mm from A and 3000 mm from C.

A secondary beam is connected at B and provides the intermediate restraint against lateral movement and torsion described in the problem statement.

Additional Information:

ULS design actions: a concentrated load F_d,1=92 kN at mid-span and a UDL F_d,2=1.8 kN/m over the 6.0 m span. (This information is required to reproduce the design bending moment and shear forces consistently with the reference solution.)

Design compression force: N_Ed=1100 kN. (This information is required to reproduce the cross-section classification and combined bending-and-compression verifications consistently with the reference solution.)

2. Reference Solution

2.1 Design Value of Combined Actions for Ultimate Limit State

Concentrated load

F_d,1=92 kN

UDL

F_d,2=1.8 kN/m

The action that gives rise to the compression force is not independent of the variable actions included in the concentrated load and UDL, and therefore is present in the same combination of actions.

2.2 Design Values of Bending Moment and Forces

Design compression force

N_Ed=1100 kN

Maximum design bending moment (mid-span)

M_Ed=146.10 kNm

Maximum design shear force (at A and C)

V_Ed=51.40 kN

Design shear force at the mid-span (B)

V_B,Ed=46.00 kN

The shear force and bending moment diagrams are shown in Figure 2.2.

Figure 2.2

2.3 Section Properties

According to Reference: SCI P363 - Steel Building Design: Design Data,

For a 457 × 191 × 67 UKB in S355 steel.

From section property tables:

Property | Symbol | Value

Depth | h | 453.4 mm

Width | b | 189.9 mm

Web thickness | t_w | 8.5 mm

Flange thickness | t_f | 12.7 mm

Root radius | r | 10.2 mm

Depth between fillets | d | 407.6 mm

Radius of gyration y-y axis | i_y | 18.5 cm

Radius of gyration z-z axis | i_z | 4.12 cm

Plastic modulus y-y axis | W_pl,y | 1470.0 cm³

Elastic modulus y-y axis | W_el,y | 1300.0 cm³

Elastic modulus z-z axis | W_el,z | 153.0 cm³

Area | A | 85.5 cm²

According to Reference: BS EN 1993-1-1, 3.2.6(1),

Modulus of elasticity

E=210 000 N/mm^(2)

Shear modulus

G≈81 000 N/mm^(2)

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For buildings that will be built in the UK, the nominal values of the yield strength (f_y) and the ultimate strength (f_u) for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

For S355 steel and t≤16 mm

According to Reference: BS EN 10025-2, Table 7,

f_y=R_eH=355 N/mm^(2)

2.3.1 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt((235)/(f_y))=sqrt((235)/(355))=0.81

Outstand of compression flange

According to Reference: BS EN 1993-1-1, Table 5.2,

c=(b-t_w-2r)/(2)=(189.9-8.5-2×10.2)/(2)=80.5 mm

(c)/(t_f)=(80.5)/(12.7)=6.34

The limiting value for Class 1 is

(c)/(t_f)≤9ε=9×0.81=7.29

6.34<7.29

Therefore the flange is Class 1.

Web subject to bending and to compression force N_Ed=1100 kN

According to Reference: BS EN 1993-1-1, Table 5.2,

c=d=407.6 mm

(c)/(t_w)=(407.6)/(8.5)=47.95

For plastic stress distribution,

According to Reference: SCI P362 - Steel Building Design: Concise Eurocodes, Table 5.1,

α=0.51+(N_Ed)/(f_yt_wd)=0.51+(1100×10^(3))/(355×8.5×407.6)=0.95

but

-1<α≤1

Therefore

α=0.95

As α>0.5 the limiting value for Class 2 is:

(c)/(t_w)≤(456ε)/(13α-1)=(456×0.81)/(13×0.95-1)=32.54<47.95

Therefore the web is not Class 1 or 2.

For elastic stress distribution,

According to Reference: SCI P362 - Steel Building Design: Concise Eurocodes, Table 5.1,

ψ=(2N_Ed)/(Af_y)-1=(2×1100×10^(3))/(8550×355)-1=-0.28

Documentation Note: The source substitutes 110 × 10^(3) in this expression. This has been corrected to 1100 × 10^(3), consistent with the stated design compression force and the reported value ψ = −0.28. This correction does not affect the subsequent classification because the source result already corresponds to N_Ed = 1100 kN.

As ψ>-1.

The limiting value for Class 3 is

(c)/(t_w)≤(42ε)/(0.67+0.33ψ)=(42×0.81)/(0.67+0.33×-0.28)=58.90

32.54<47.95<58.90

Therefore the web is Class 3 under combined bending and N_Ed=1100 kN.

Therefore the cross section is Class 3 under combined bending and N_Ed=1100 kN.

2.4 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15,

γ_M0=1.0

γ_M1=1.0

2.5 Cross-sectional Resistance

2.5.1 Shear Buckling

According to Reference: BS EN 1993-1-1, 6.2.6(6), Equation (6.23),

The shear buckling resistance for webs should be verified according to Section 5 of BS EN 1993-1-5 if:

(h_w)/(t_w)>72(ε)/(η)

According to Reference: BS EN 1993-1-5,

η=1.0

According to Reference: UK National Annex to BS EN 1993-1-5, NA.2.4,

h_w=h-2t_f=453.4-2×12.7=428.0 mm

(h_w)/(t_w)=(428.0)/(8.5)=50.35

72(ε)/(η)=72×(0.81)/(1.0)=58.32

50.35<58.32

Therefore the shear buckling resistance of the web does not need to be verified.

2.5.2 Shear Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.6(1), Equation (6.17),

(V_Ed)/(V_c,Rd)≤1.0

V_c,Rd is the design plastic shear resistance (V_pl,Rd).

According to Reference: BS EN 1993-1-1, 6.2.6(2), Equation (6.18),

V_c,Rd=V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)

A_v is the shear area and is determined as follows for rolled I and H sections with the load applied parallel to the web.

A_v=A-2bt_f+t_ft_w+2r  but not less than  ηh_wt_w

A_v=85.5×10^(2)-2×189.9×12.7+12.7×8.5+2×10.2=4094 mm^(2)

Documentation Note: The source prints 4024 mm^(2) for this intermediate shear-area calculation. This has been corrected to 4094 mm^(2) based on the stated dimensions. This correction does not affect the subsequent result because the reference solution already uses A_v = 4094 mm^(2) in the shear-resistance calculation.

A_v=4094 mm^(2)

ηh_wt_w=1.0×428×8.5=3638.00 mm^(2)

Therefore,

According to Reference: BS EN 1993-1-1, 6.2.6(2), Equation (6.18),

Therefore the design plastic shear resistance is:

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)=(4094×355/sqrt(3))/(1.0)×10^(-3)=839 kN

From Sheet 2,

Maximum design shear

V_Ed=51.4 kN

(V_Ed)/(V_c,Rd)=(51.4)/(839)=0.06<1.0

Therefore the shear resistance of the section is adequate.

2.5.3 Resistance for Combined Bending, Shear and Axial Force

Check whether the presence of shear reduces the resistance of the section for bending and compression.

(V_pl,Rd)/(2)=(839.0)/(2)=419.50 kN

The design shear force at maximum moment is,

V_B,Ed=46.0 kN

46.0 kN<419.50 kN

According to Reference: BS EN 1993-1-1, 6.2.10(2),

Therefore no reduction in resistance for bending and axial force need be made.

According to Reference: BS EN 1993-1-1, 6.2.9.2(1), Equation (6.42),

For Class 3 cross sections, the maximum longitudinal stress, in the absence of shear, (σ_x,Ed) should satisfy the following:

σ_x,Ed≤(f_y)/(γ_M0)

The maximum longitudinal design stress (σ_x,Ed) is:

σ_x,Ed=(N_Ed)/(A)+(M_Ed)/(W_el,y)=(1100×10^(3))/(8550)+(146×10^(6))/(1300×10^(3))=241 N/mm^(2)

(f_y)/(γ_M0)=(355)/(1.0)=355 N/mm^(2)

241 N/mm^(2)<355 N/mm^(2)

Therefore the resistance of the section for combined bending, shear and axial force is adequate.

2.6 Buckling Resistance

2.6.1 Buckling Length

The beam is pinned at both ends and restrained against lateral movement and torsion at its mid-span. Therefore the buckling lengths may be taken as:

Major axis

L_cr,y=6000 mm

Minor axis

L_cr,z=3000 mm

2.6.2 Combined Bending and Compression

According to Reference: BS EN 1993-1-1, Equation (6.61),

For combined bending about the y-y axis and compression, verify that:

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.0

And

According to Reference: BS EN 1993-1-1, Equation (6.62),

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.0

where:

χ_y and χ_z are the reduction factors for flexural buckling about the major and minor axes.

χ_LT is the reduction factor for lateral-torsional buckling.

k_yy and k_zy are the interaction factors.

For Class 3 cross sections:

According to Reference: BS EN 1993-1-1, Table 6.7,

N_Rk=Af_y=8550×355×10^(-3)=3035.3 kN

M_y,Rk=W_el,yf_y=1300×10^(3)×355×10^(-6)=461.5 kNm

ΔM_y,Ed=0.0 kNm

Reduction factor for flexural buckling

According to Reference: BS EN 1993-1-1, Equation (6.49),

The flexural reduction factor is determined from:

χ=(1)/(Φ+sqrt(Φ^(2)-λ^(2)))≤1.0

where

Φ=0.51+αλ-0.2+λ^(2)

λ is the non-dimensional slenderness for flexural buckling.

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Equation (6.50),

λ=sqrt((Af_y)/(N_cr))=(L_cr)/(i)(1)/(λ_1)  (For Class 1, 2 and 3 cross sections)

λ_1=93.9ε=93.9×0.81=76.06

Buckling about the minor axis (z-z)

According to Reference: BS EN 1993-1-1, Equation (6.50),

λ_z=(L_cr,z)/(i_z)(1)/(λ_1)=(3000)/(41.2)(1)/(76.06)=0.96

According to Reference: BS EN 1993-1-1, Table 6.2,

The appropriate buckling curve depends on h/b:

(h)/(b)=(453.4)/(189.9)=2.39>1.2,  t_f=12.7 mm<40 mm

Therefore, for S355, the buckling curve to consider for the z-z axis is b.

According to Reference: BS EN 1993-1-1, Table 6.1,

For buckling curve b

α_z=0.34

Φ_z=0.51+α_zλ_z-0.2+λ_z^(2)

According to Reference: BS EN 1993-1-1, 6.3.1.2(1),

Φ_z=0.51+0.340.96-0.2+0.96^(2)=1.09

According to Reference: BS EN 1993-1-1, Equation (6.49),

χ_z=(1)/(Φ_z+sqrt(Φ_z^(2)-λ_z^(2)))=(1)/(1.09+sqrt(1.09^(2)-0.96^(2)))=0.62

0.62<1.0

Therefore,

χ_z=0.62

Buckling about the major axis (y-y)

According to Reference: BS EN 1993-1-1, Equation (6.50),

λ_y=(L_cr,y)/(i_y)(1)/(λ_1)=(6000)/(185)(1)/(76.06)=0.43

According to Reference: BS EN 1993-1-1, Table 6.2,

The appropriate buckling curve depends on h/b:

(h)/(b)=(453.4)/(189.9)=2.39>1.2,  t_f=12.7 mm<40 mm

Therefore, for S355, the buckling curve to consider for the y-y axis is a.

According to Reference: BS EN 1993-1-1, Table 6.1,

For buckling curve a

α_y=0.21

According to Reference: BS EN 1993-1-1, 6.3.1.2(1),

Φ_y=0.51+α_yλ_y-0.2+λ_y^(2)

Φ_y=0.51+0.210.43-0.2+0.43^(2)=0.62

According to Reference: BS EN 1993-1-1, Equation (6.49),

χ_y=(1)/(Φ_y+sqrt(Φ_y^(2)-λ_y^(2)))=(1)/(0.62+sqrt(0.62^(2)-0.43^(2)))=0.94

0.94<1.0

Therefore,

χ_y=0.94

Reduction factor for lateral torsional buckling

According to Reference: BS EN 1993-1-1, 6.3.2.3(1), Equation (6.57),

As a UKB is being considered, the method given in 6.3.2.3 for determining the reduction factor for lateral-torsional buckling (χ_LT) for rolled sections is used.

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)-βλ_LT^(2)))  but  χ_LT≤1.0 and χ_LT≤(1)/(λ_LT^(2))

where:

Φ_LT=0.51+α_LTλ_LT-λ_LT,0+βλ_LT^(2)

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.17,

From the UK National Annex,

λ_LT,0=0.4  and  β=0.75

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.17,

The appropriate buckling curve depends on h/b:

(h)/(b)=(453.4)/(189.9)=2.39

As 2<2.39<3.1 use buckling curve c.

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.16; BS EN 1993-1-1, Table 6.3,

For buckling curve c

α_LT=0.49

λ_LT=sqrt((W_yf_y)/(M_cr))

BS EN 1993-1-1 does not give a method for determining the elastic critical moment for lateral-torsional buckling (M_cr). The approach given in SCI publication P362 is used to determine λ_LT.

It should be noted that the approach for determining λ_LT given in P362 is conservative, other approaches that may be used are:

Determine M_cr from either:

Hand calculations

Software programmes e.g. LTBeam

Determine λ_LT using the more exact method.

Using the P362 method:

Consider the span between lateral restraints.

Figure 2.6.2.1

According to Reference: SCI P362 - Steel Building Design: Concise Eurocodes, Section 5.6.2.1(5),

λ_LT=(1)/(sqrt(C_1)) 0.9λ_zsqrt(β_w)

Based on the bending moment diagram, ψ=0, therefore,

According to Reference: SCI P362 - Steel Building Design: Concise Eurocodes, Table 5.5,

(1)/(sqrt(C_1))=0.75

From Sheet 4,

λ_z=0.96

For Class 3 cross sections

β_w=(W_el,y)/(W_pl,y)=(1300)/(1470)=0.88

λ_LT=0.75×0.9×0.96×sqrt(0.88)=0.61

According to Reference: BS EN 1993-1-1, 6.3.2.3(1),

Φ_LT=0.51+0.490.61-0.4+0.75×0.61^(2)=0.69

According to Reference: BS EN 1993-1-1, Equation (6.57),

χ_LT=(1)/(0.69+sqrt(0.69^(2)-0.75×0.61^(2)))=0.88

(1)/(λ_LT^(2))=(1)/(0.61^(2))=2.69

0.88<1.0<2.69

Therefore,

χ_LT=0.88

According to Reference: BS EN 1993-1-1, 6.3.2.3(2), Equation (6.58),

To account for the moment distribution, χ_LT may be modified as follows:

χ_LT,mod=(χ_LT)/(f)  but  χ_LT,mod≤1.0

According to Reference: BS EN 1993-1-1, 6.3.2.3(2),

f=1-0.51-k_c1-2λ_LT-0.8^(2)  but  f≤1.0

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.18,

k_c=(1)/(sqrt(C_1))

From Sheet 8,

(1)/(sqrt(C_1))=0.75

According to Reference: BS EN 1993-1-1, 6.3.2.3(2),

f=1-0.51-0.751-20.61-0.8^(2)=0.88

Documentation Note: The source substitutes 0.69 in the (λ_LT − 0.8)^(2) term, whereas λ_LT = 0.61 was calculated immediately above. The substitution has been corrected to 0.61. This correction changes only the unrounded intermediate value; f remains 0.88 when rounded to two decimal places, so the subsequent calculation and conclusion are unchanged.

Therefore,

According to Reference: BS EN 1993-1-1, Equation (6.58),

χ_LT,mod=(0.88)/(0.88)=1.0

Interaction factors (C_my and C_mLT)

Factor C_my

According to Reference: BS EN 1993-1-1, Table B.3,

C_my is determined from the bending moment diagram along the whole span of the beam.

Figure 2.6.2.2

Therefore for C_my

M_h=0 kNm

M_s=146 kNm

As M_h<M_s

α_h=(M_h)/(M_s)=(0)/(146)=0  and  ψ=1.0

Therefore, as the moment is predominantly due to the concentrated load,

C_my=0.9+0.1α_h

C_my=0.9+0.1×0=0.9

Factor C_mLT

According to Reference: BS EN 1993-1-1, Table B.3,

C_mLT is determined from the bending moment diagram between the end of the beam and the location of the secondary beam, as this beam restrains the primary beam against lateral torsional buckling at this point.

Figure 2.6.2.3

Therefore for C_mLT

M_h=146 kNm

M_s=79 kNm

ψ=0

As M_h>M_s

α_s=(M_s)/(M_h)=(79)/(146)=0.54

Therefore, as the moment is predominantly due to the concentrated load,

C_mLT=0.2+0.8α_s≥0.4

C_mLT=0.2+0.8×0.54=0.63>0.4

Therefore,

C_mLT=0.63

For members susceptible to torsional deformations, the expressions given in Table B.2 should be used to calculate the interaction factors.

k_yy

Table B.2 refers to the expression given in Table B.1.

For Class 3 and 4 sections.

According to Reference: BS EN 1993-1-1, Table B.1,

k_yy=C_my1+0.6λ_y(N_Ed)/(χ_yN_Rk/γ_M1)≤C_my1+0.6(N_Ed)/(χ_yN_Rk/γ_M1)

0.91+0.6×0.43(1100)/(0.94×3035.3/1.0)=0.99

0.91+0.6(1100)/(0.94×3035.3/1.0)=1.11

0.99<1.11

Therefore,

k_yy=0.99

k_zy

For Class 3 and 4 sections.

According to Reference: BS EN 1993-1-1, Table B.2,

k_zy=1-(0.05λ_z)/(C_mLT-0.25)(N_Ed)/(χ_zN_Rk/γ_M1)

k_zy≥1-(0.05)/(C_mLT-0.25)(N_Ed)/(χ_zN_Rk/γ_M1)

1-(0.05×0.96)/(0.63-0.25)(1100)/(0.62×3035.3/1.0)=0.93

1-(0.05)/(0.63-0.25)(1100)/(0.62×3035.3/1.0)=0.92

0.93>0.92

Therefore,

k_zy=0.93

Verification

According to Reference: BS EN 1993-1-1, Equation (6.61),

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.0

And

According to Reference: BS EN 1993-1-1, Equation (6.62),

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.0

From Sheet 2,

M_y,Ed=M_Ed=146 kNm

According to Reference: BS EN 1993-1-1, Equation (6.61),

(1100)/(0.94×3035.3/1.0)+0.99(146)/(1.0×461.5/1.0)=0.70<1.0

According to Reference: BS EN 1993-1-1, Equation (6.62),

(1100)/(0.62×3035.3/1.0)+0.93(146)/(1.0×461.5/1.0)=0.88<1.0

Documentation Note: The source derives k_zy = 0.93 but substitutes 0.92 in the subsequent Equation (6.62) verification. The substitution has been corrected to 0.93. The rounded utilization remains 0.88, so the adequacy conclusion is unchanged.

0.70<1.0  and  0.88<1.0

Therefore, the bending and compression buckling resistance is adequate.

