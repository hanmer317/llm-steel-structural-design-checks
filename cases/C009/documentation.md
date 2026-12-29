> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 6; printed pages 50–61; PDF pages 58–69

C009 Documentation

0. Case Information

Case ID: C009

Title: Beam under combined bending and torsion using the simple method

Source: SCI P364 – Steel Building Design Worked Examples

Worked Example: 6

Source pages: Printed pp. 50–61; PDF pp. 58–69

1. Problem Definition

1.1 Problem Description

The simply supported (but with torsionally restraining end plate connections at each end) beam (254 × 254 × 89 UKC) shown in Figure 1.1 is unrestrained along its length. An eccentric load is applied to the bottom flange at the centre of the span in such a way that it does not provide any lateral restraint to the member. The end conditions are considered to be simply supported for bending and fixed against torsion, but free for warping. For the load shown, verify the resistance of the beam in S275 steel.

Figure 1.1 Beam elevation and eccentric loading detail

References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated.

The design aspects covered in this example are: deflections and twist at SLS; cross section classification; cross-sectional resistance for bending about the y–y axis (shear buckling, shear and bending moment); buckling resistance in bending; and resistance to combined bending and torsion (cross-sectional resistance and buckling resistance).

A complete and exhaustive method on combined bending and torsion is given in SCI publication P385. However, the following simplified method may be used for I and H-sections subject to combined bending and torsion. The method has been used in practice in building design for many years. It ignores the pure St Venant stiffness of the beam and the small component of the major axis bending moment that is applied as a minor axis bending moment due to the twist of the section. The beam is then verified using the principles of 6.3.3 in BS EN 1993-1-1 with the axial force taken as zero.

1.2 Extracted Information from Figure

Figure 1.1:

The beam extends from end A to end C, with a span L=4000 mm.

Point B is at mid-span, where the concentrated downward load F_1,d is applied.

The cross-sectional detail shows the load acting on the bottom flange, with transverse eccentricity e=75 mm from the web centreline.

End plates are shown at both beam ends, and the central section is indicated for the eccentric loading detail.

1.3 Additional Input Data

Adopt permanent uniformly distributed self weight g_k=0.9 kN/m and a variable concentrated load Q_k=60 kN at B. (This information is required to calculate the ULS and SLS action effects.)

2. Reference Solution

2.1 Actions

Replace the applied actions (Figure 1.1) by an equivalent arrangement, comprising a vertical force applied through the shear centre and a torsional moment as shown in Figure 2.1.1.

Figure 2.1.1 Equivalent vertical force and torque

The torque is T_Ed=eF_1,d. The diagram indicates clockwise rotation as a negative angle of twist.

The separate plane-bending and torsional load models are shown in Figure 2.1.2.

Figure 2.1.2 Plane bending and torsional loading models

2.1.1 Permanent and Variable Actions

g_k=0.9 kN/m, Q_k=60 kN

2.1.2 Partial Factors for Actions

For the design of structural members not involving geotechnical actions, the partial factors for actions to be used for ultimate limit state design should be obtained from Table A1.2(B).

According to Reference: BS EN 1990, A1.3.1(4); UK National Annex, Table NA.A1.2(B),

γ_G=1.35, γ_Q=1.50, ξ=0.925

The combination coefficient ψ_0 is not required because there is only one variable action.

2.2 Design Values of Combined Actions

2.2.1 ULS Values

According to Reference: BS EN 1990, Expression (6.10b),

F_2,d=ξγ_Gg_k=0.925×1.35×0.9=1.12 kN/m

F_1,d=γ_QQ_k=1.5×60=90.0 kN

The point load acts 75 mm from the beam centreline, giving an equivalent concentric force and torque:

T_Ed=F_1,de=90×0.075=6.75 kNm

2.2.2 Flange Forces Due to Torsion

In the simplified method, represent the torque by equal and opposite lateral flange forces.

Figure 2.2.2 Torque represented by lateral flange forces

F_f,Ed=(T_Ed)/(h−t_f)=(6.75)/(260.3−17.310^(−3))=27.8 kN

2.2.3 SLS Values

F_1,d,ser=Q_k=60.0 kN

F_f,Ed,ser=(T_Ed,ser)/(h−t_f)=(60×0.075)/(260.3−17.310^(−3))=18.5 kN

2.3 Design Bending Moment and Shear Forces at ULS

At B:

M_y,Ed=(90×4)/(4)+(1.12×4^(2))/(8)≈92 kNm

At A and C:

V_A,Ed=V_C,Ed=90/2+1.12×4/2≈47 kN

Immediately to either side of the concentrated load at mid-span:

|V_B,Ed|=F_1,d/2=45.0 kN

Documentation Note: The source states that the mid-span shear is 47 kN, equal to the support shear. For the given symmetric UDL and central point load, the UDL contribution is zero at mid-span, giving |V_B,Ed|=45.0 kN. The bending–shear comparison is aligned to this value. The maximum support shear and adequacy conclusions are unchanged.

2.4 Buckling Length

Since the beam is unrestrained between the supports, there is only one segment length to consider in this example, with a length equal to the beam length. In bending, the beam is simply supported. BS EN 1993-1-1 does not give guidance for determining buckling lengths. For beams, the buckling length should be taken as being equal to the span length unless the designer considers the beam to be restrained.

L=4000 mm, L_cr=1.0L=4000 mm

2.5 Section Properties

For 254×254×89 UKC in S275:

According to Reference: SCI P363, section property tables,

h=260.3 mm, b=256.3 mm, t_w=10.3 mm, t_f=17.3 mm

d=200.3 mm, r=12.7 mm

W_pl,y=1220 cm^(3), W_el,y=1100 cm^(3), i_z=6.55 cm

I_T=102 cm^(4), A=113 cm^(2)

According to Reference: BS EN 1993-1-1, Clause 3.2.6(1),

E=210000 N/mm^(2)

For buildings that will be built in the UK, the nominal values of the yield strength (fy) and the ultimate strength (fu) for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.4; BS EN 10025-2, Table 7,

16 mm<t≤40 mm: f_y=R_eH=265 N/mm^(2)

2.6 Deflections and Twist at SLS

Before carrying out the resistance verifications, it is advisable to verify the acceptability of the deflection and twist of the section under serviceability limit state loading. The vertical deflection of the beam should be determined using the method given in Example 2 using the SLS loads. For brevity the calculation is not given here.

According to Reference: SCI P364, Example 2, vertical deflection verification,

The twist of the beam is determined from the horizontal displacement of the flanges. Considering one flange, the inertia of a single flange, If, is given by:

I_f=(t_fb^(3))/(12)=(17.3×256.3^(3))/(12)×10^(−4)=2427.2 cm^(4)

u=(F_f,Ed,serL^(3))/(48EI_f)=(18.5×10^(3)×4000^(3))/(48×210000×2427.2×10^(4))=4.8 mm

ϕ=(2u)/(h−t_f)=(2×4.8)/(260.3−17.3)≈0.04 rad=2.3^(∘)

According to Reference: SCI P385, Section 3.4.1, printed p. 25 (suggested rotation limit); Appendix C (rigorous torsional analysis),

This twist is greater than the suggested limit of 2.0° given in SCI publication P385. However, if the more rigorous approach given in P385 is used, a twist of 1.26° is determined. Therefore, this example will continue to use the 254 × 254 × 89 UKC in S275 steel. The twist is in addition to any rotations due to the movement of the connections or deflections of the supporting structure.

2.7 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/265)=0.94

Outstand of compression flange:

c=(b−t_w−2r)/(2)=(256.3−10.3−2×12.7)/(2)=110.3 mm

c/t_f=110.3/17.3=6.4<9ε=8.46

The flange is Class 1.

Web subject to bending:

c=d=200.3 mm, c/t_w=200.3/10.3=19.4<72ε=67.7

The web is Class 1; therefore the cross section is Class 1.

2.8 Partial Factors for Resistance

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.15,

γ_M0=γ_M1=1.0

2.9 Cross-sectional Resistance

2.9.1 Shear Buckling

Verify shear buckling to BS EN 1993-1-5, Section 5, if:

According to Reference: BS EN 1993-1-1, Clause 6.2.6(6), Equation (6.22),

h_w/t_w>72ε/η

Documentation Note: The source cites Equation (6.23) for the web shear buckling condition. It is corrected to Equation (6.22). The expression and numerical result are unchanged.

η=1.0, h_w=h−2t_f=260.3−2×17.3=225.7 mm

h_w/t_w=225.7/10.3=21.9<72×0.94/1.0=67.7

No separate web shear buckling verification is required.

2.9.2 Shear Resistance

According to Reference: BS EN 1993-1-1, Clause 6.2.6(1), Equation (6.17),

V_Ed/V_c,Rd≤1.0, V_c,Rd=V_pl,Rd

For a rolled I or H section with load parallel to the web:

A_v=A−2bt_f+t_ft_w+2r≥ηh_wt_w

A_v=113×10^(2)−2×256.3×17.3+17.310.3+2×12.7=3049.6 mm^(2)

ηh_wt_w=1.0×225.7×10.3=2324.7 mm^(2)<3049.6 mm^(2)

According to Reference: BS EN 1993-1-1, Clause 6.2.6(2), Equation (6.18),

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)=(3049.6265/sqrt(3))/(1.0)×10^(−3)=467 kN

V_Ed=47.0 kN, V_Ed/V_c,Rd=47/467=0.10<1.0

The shear resistance is adequate.

2.9.3 Resistance to Bending

According to Reference: BS EN 1993-1-1, Clause 6.2.5(1), Equation (6.12); Clause 6.2.8(2),

M_y,Ed/M_c,Rd≤1.0

At maximum bending moment, the corrected mid-span shear is 45.0 kN:

V_B,Ed/V_c,Rd=45/467=0.10<0.5

Therefore no reduction in bending resistance due to shear is required.

According to Reference: BS EN 1993-1-1, Clause 6.2.5(2), Equation (6.13),

M_c,Rd=M_pl,Rd=(1220×10^(3)×265)/(1.0)×10^(−6)=323 kNm

M_Ed/M_c,Rd=92/323=0.29<1.0

The cross-sectional bending resistance is adequate.

2.10 Buckling Resistance in Bending

According to Reference: BS EN 1993-1-1, Clause 6.3.2.1, Equations (6.54) and (6.55),

M_Ed/M_b,Rd≤1.0, M_b,Rd=χ_LT(W_yf_y)/(γ_M1)

For Class 1 or 2, W_y=W_pl,y. For the UKC, use the rolled-section method in Clause 6.3.2.3.

According to Reference: BS EN 1993-1-1, Clause 6.3.2.3(1), Equation (6.57),

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−βλ_LT^(2)))≤1.0, χ_LT≤1/λ_LT^(2)

Φ_LT=0.51+α_LTλ_LT−λ_LT,0+βλ_LT^(2)

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.17,

λ_LT,0=0.4, β=0.75

According to Reference: BS EN 1993-1-1, Clause 6.3.2.2(1),

λ_LT=sqrt(W_yf_y/M_cr)

BS EN 1993-1-1 does not give a method for determining Mcr. However, the conservative method given in SCI publication P362 allows a value for the non-dimensional lateral torsional slenderness to be determined directly without having to calculate Mcr. That method is used here.

According to Reference: SCI P362, Section 5.6.2.1(5),

λ_LT=(1)/(sqrt(C_1))0.9λ_zsqrt(β_w)

Self weight is negligible relative to the point load when determining the moment-diagram coefficient.

According to Reference: SCI P362, Table 5.5,

1/sqrt(C_1)=0.86

According to Reference: SCI P362, Section 5.6.2.1(5) and Table 5.2,

λ_z=(L_c)/(i_zλ_1), L_c=4.0 m, λ_1=86

β_w=W_y/W_pl,y=1.0, λ_z=(4000)/(65.5×86)=0.71

λ_LT=0.86×0.9×0.71sqrt(1.0)=0.55>0.4

Therefore lateral torsional buckling must be verified.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.17,

h/b=260.3/256.3=1.02<2

Use buckling curve b.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.16, and Table 6.3,

α_LT=0.34

Documentation Note: The source cites Table 6.5 for the lateral torsional imperfection factor. The reference is corrected to Table 6.3, which gives the factors for the buckling curves. Curve b and α_LT=0.34 are unchanged.

Φ_LT=0.51+0.340.55−0.4+0.75×0.55^(2)=0.64

χ_LT=(1)/(0.64+sqrt(0.64^(2)−0.75×0.55^(2)))=0.94

1/λ_LT^(2)=1/0.55^(2)=3.31, 0.94<1.0<3.31

Use χ_LT=0.94. Modify it for moment distribution:

According to Reference: BS EN 1993-1-1, Clause 6.3.2.3(2), Equation (6.58); UK National Annex, NA.2.18,

χ_LT,mod=χ_LT/f≤1.0

f=1−0.51−k_c1−2λ_LT−0.8^(2)≤1.0, k_c=1/sqrt(C_1)=0.86

f=1−0.51−0.861−20.55−0.8^(2)=0.94<1.0

χ_LT,mod=0.94/0.94=1.0

M_b,Rd=χ_LT,mod(W_yf_y)/(γ_M1)=1.0(1220×10^(3)×265)/(1.0)×10^(−6)=323 kNm

Documentation Note: The source repeats the buckling resistance expression with γ_M0 rather than the earlier γ_M1. The denominator is aligned to γ_M1. Both are 1.0, so the resistance is unchanged.

M_y,Ed/M_b,Rd=92/323=0.29<1.0

The lateral torsional buckling resistance is adequate.

2.11 Resistance to Combined Bending and Torsion

2.11.1 Cross-sectional Resistance

According to Reference: BS EN 1993-1-1, Equation (6.41), adapted for the flange-force model; Clause 6.2.9.1(6),

(M_Ed)/(M_c,Rd)^(α)+(M_f,Ed)/(M_f,Rd)^(β)≤1.0

Conservatively use α=β=1.0. Here M_Ed=M_y,Ed=92 kNm and M_c,Rd=323 kNm. The flange moment M_f,Ed is due to the lateral flange force, and M_f,Rd is the flange lateral bending resistance.

The flange force acts at mid-span. With flanges free to rotate in plan at the supports:

M_f,Ed=(F_f,EdL)/(4)=(27.8×4)/(4)=27.8 kNm

The plastic modulus of one flange about its major axis, corresponding to minor-axis bending of the beam, is:

W_pl,f=(t_fb^(2))/(4)=(17.3×256.3^(2))/(4)=284.1×10^(3) mm^(3)

M_f,Rd=(W_pl,ff_y)/(γ_M0)=(284.1×10^(3)×265)/(1.0)×10^(−6)=75 kNm

Verify the combined cross-sectional resistance:

(92)/(323)^(1)+(27.8)/(75)^(1)=0.66<1.0

The cross-sectional resistance to combined bending and torsion is adequate.

2.11.2 Buckling Resistance

With no compression force, verify the adapted member interaction expressions:

According to Reference: BS EN 1993-1-1, Equations (6.61) and (6.62), adapted for the flange-force model,

k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

According to Reference: BS EN 1993-1-1, Table 6.7,

For Class 1, 2 and 3 sections, ΔM_y,Ed=ΔM_z,Ed=0. For this Class 1 beam, the characteristic bending resistances use the plastic section moduli:

M_y,Rk=f_yW_pl,y, M_z,Rk=f_yW_pl,z

With γ_M1=1.0, the expressions reduce to:

k_yy(M_y,Ed)/(M_b,y,Rd)+k_yz(M_z,Ed)/(M_c,z,Rd)≤1.0

k_zy(M_y,Ed)/(M_b,y,Rd)+k_zz(M_z,Ed)/(M_c,z,Rd)≤1.0

The simplified method represents the torsional effect by the moment and resistance of one flange: M_z,Ed=M_f,Ed and M_c,z,Rd=M_f,Rd for these adapted interaction checks.

Interaction factors may be obtained from Annex A, Method 1, or Annex B, Method 2. The UK National Annex permits either for a doubly symmetric section; use Annex B here.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.21,

Figure 2.11.2 Bending moment diagram for the equivalent moment factors

According to Reference: BS EN 1993-1-1, Table B.3,

For the moment diagrams about both axes, ψ=1.0 and:

α_h=M_h/M_s=0/92=0

The load is predominantly concentrated, so:

C_my=C_mz=C_mLT=0.9+0.1α_h=0.9

According to Reference: BS EN 1993-1-1, Tables B.1 and B.2,

With N_Ed=0:

k_yy=C_my=0.9, k_zz=C_mz=0.9

k_yz=0.6k_zz=0.54, k_zy=1.0

M_b,y,Rd=323.0 kNm, M_c,z,Rd=M_f,Rd=75.0 kNm

M_y,Ed=92.0 kNm, M_z,Ed=M_f,Ed=27.8 kNm

0.9(92.0)/(323)+0.54(27.8)/(75)=0.46<1.0

1.0(92.0)/(323)+0.9(27.8)/(75)=0.62<1.0

The member buckling resistance is adequate.

