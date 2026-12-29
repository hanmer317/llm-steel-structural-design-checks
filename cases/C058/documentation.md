> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design of Steel Beams in Torsion - In accordance with Eurocodes and the UK National Annexes; Appendix E, Example 1; printed pages 87–95; PDF pages 99–107

C058 Documentation

0. Case Information

Case ID: C058

Title: Unrestrained beam with eccentric point load

Source: SCI P385 – Design of Steel Beams in Torsion

Worked Example: Appendix E, Example 1

Source pages: Printed pp. 87–95; PDF pp. 99–107

1. Problem Definition

1.1 Problem Description

A simply supported beam spans 4 m without intermediate restraint. It is subject to a permanent concentrated load of 74 kN at mid-span, which is attached to the bottom flange at an eccentricity of 75 mm. Verify the trial section 254 UKC 73 (S275).

Figure 1.1 Beam elevation and eccentric loading detail

Any restraint provided by the end plate connections against warping is partial, unreliable and unquantifiable. The member ends are therefore assumed free to warp.

Note: This example is similar to Example 6 in SCI P364, which uses only a simplified assessment of torsional effects.

1.2 Extracted Information from Figure

Figure 1.1:

The beam is labelled 254 UKC 73 and has supports at both ends.

The downward 74 kN point load acts at mid-span, 2 m from each support.

The cross section shows the load attached to the bottom flange, with its load line offset transversely by 0.075 m from the web centreline.

The end connections are shown at both beam ends, and the central section is indicated for the eccentric loading detail.

1.3 Additional Input Data

Adopt a permanent uniformly distributed beam self weight g_k=0.716 kN/m. (This information is required to include self weight in the design bending moment and shear force.)

Adopt end connections that restrain twist while leaving warping free. (This information is required to define the torsional boundary conditions for the beam model.)

Adopt a tension rod passing through a 27 mm diameter hole in the bottom flange at mid-span. (This information is required to assess whether the hole reduces the bending resistance and to judge the effect of SLS rotation on the loading attachment.)

2. Reference Solution

References to sections, appendices, tables and graphs without an identified standard are to SCI P385.

2.1 Section Properties

For 254 UKC 73 in S275:

According to Reference: SCI P363, section property tables,

b=254.6 mm, h=254.1 mm, t_w=8.6 mm, t_f=14.2 mm

I_w=0.562 dm^(6), I_T=57.6 cm^(4), r=12.7 mm

A=9310 mm^(2), W_pl,y=992 cm^(3), W_pl,z=465 cm^(3)

Documentation Note: The source labels both plastic section moduli as cm^(2). The units are corrected to cm^(3), consistent with section modulus dimensions and the later resistance calculations. The numerical properties are unchanged.

I_z=3910 cm^(4)

According to Reference: SCI P385, Table A.2,

a=1.59 m

For S275 and t<16 mm:

According to Reference: BS EN 10025-2, Table 7,

f_y=R_eH=275 N/mm^(2)

2.2 Actions

2.2.1 Partial Factor for Actions

According to Reference: BS EN 1990, UK National Annex, Table NA.A1.2(B),

γ_G=1.35

2.2.2 Combination of Actions at ULS

BS EN 1990 permits Expression (6.10), or the less favourable combination of Expressions (6.10a) and (6.10b). The latter pair is considered here. Expression (6.10b) normally governs in the UK unless permanent actions exceed 4.5 times variable actions. With permanent actions only, (6.10a) is more onerous and governs.

According to Reference: BS EN 1990, Clause 6.4.3.2; UK National Annex, NA.2.2.3.2,

F_d=γ_GG_k=1.35×74≈100 kN

T_d=0.075F_d=0.075×100=7.5 kNm

For the beam self weight:

f_d=γ_Gg_k=1.35×0.716=0.97 kN/m

2.3 Design Bending Moment and Shear Force

At mid-span:

M_y,Ed=100(4)/(4)+0.97(4^(2))/(8)≈102 kNm

At the supports:

V_Ed=100/2+0.97×4/2≈52 kN

2.4 Design Torsional Effects at ULS

2.4.1 Simplified Assessment

As a simplification, for members with open cross sections, the effects of St Venant torsion may be neglected. The torque should then be considered as a couple, applied to the flanges, where the force is given by:

According to Reference: BS EN 1993-1-1, Clause 6.2.7(7),

F_w,d=(T_d)/(h−t_f)≈(7.5)/(0.2541−0.0142)=31.3 kN

The bending moment in each flange at mid-span is:

M_w,Ed=(31.3×4)/(4)=31.3 kNm

2.4.2 Elastic Interaction of St Venant and Warping Torsion

The flanges are unrestrained against warping at their ends and the beam is subject to a point torque; Graphs A and B in Appendix D and the expressions in Case 3 in Appendix C are thus applicable.

According to Reference: SCI P385, Appendix D, Graphs A and B; Appendix C, Case 3,

L/a=4/1.59=2.52, α=0.5

The torque acts at mid-span.

Rotation:

According to Reference: SCI P385, Appendix D, Graph A,

(ϕGI_T)/(T_da)≈0.21

ϕ=(0.21×7.5×1.59)/(81×10^(6)×57.6×10^(−8))=0.0537 rad≈0.054 rad≈3.1^(∘)

The minor-axis moment induced by rotation is:

M_z,Ed=ϕM_y,Ed=0.054×102=5.5 kNm

Documentation Note: Using the source chart coefficient 0.21, a=1.59 m and the stated torsional stiffness gives ϕ=0.0537 rad, rounded to 0.054 rad, rather than 0.053 rad. The induced minor-axis moment is aligned to this value, 5.5 kNm instead of 5.4 kNm. The dependent interaction and SLS calculations are updated below.

Warping moment:

According to Reference: SCI P385, Appendix D, Graph B,

(−ϕ″GI_Ta)/(T_d)≈0.425

−ϕ″=(0.425×7.5)/(81×10^(6)×57.6×10^(−8)×1.59)=0.043 rad/m^(2)

At mid-span, with I_f≈I_z/2:

M_w,Ed=−EI_f(h−t_f)/(2)ϕ″, I_f≈19.55×10^(−6) m^(4)

M_w,Ed≈(210×10^(6)×19.55×10^(−6)0.2541−0.0142×0.043)/(2)=21.2 kNm

Documentation Note: The source reports 21.1 kNm for this substitution. Using the earlier section dimensions and the stated curvature gives 21.176 kNm, rounded to 21.2 kNm. The subsequent comparisons and interaction terms use this corrected value; the adequacy conclusion is unchanged.

This moment occurs in opposite directions in the two flanges. Only in the top flange does it act in the same direction as the minor-axis moment induced by rotation.

Commentary: Evaluating Appendix C, Case 3 along the beam gives the warping moment diagram in Figure 2.4.2.1. Interaction with St Venant torsion reduces the peak warping moment by approximately 33% relative to the simplified assessment, about 21.2 kNm instead of 31.3 kNm.

Figure 2.4.2.1 Warping moment due to point torque

St Venant torsional moment:

According to Reference: SCI P385, Section 2.3 and Appendix C, Case 3,

T_t,Ed=GI_Tϕ′

Appendix D does not provide a graph for ϕ′, which is obtained from Appendix C. For a central point torque, α=0.5:

ϕ′=(T_d)/(GI_T)(1)/(2)+(sinhL/2a)/(tanhL/a)−coshL/2acoshx/a

At the member end, x=0:

ϕ′=(T_d)/(GI_T)(1)/(2)+(sinh1.26)/(tanh2.52)−cosh1.26cosh0=(T_d)/(GI_T)×0.238

T_t,Ed=0.238T_d=0.238×7.50=1.78 kNm

Further evaluation of Appendix C gives the sharing of total torque between St Venant and warping torsion along the beam, as shown in Figure 2.4.2.2.

Figure 2.4.2.2 Variation of torsional moments along the beam

2.5 Cross-sectional Resistance

2.5.1 Bending Resistance

For this Class 1 section, the major-axis resistance is:

According to Reference: BS EN 1993-1-1, Clause 6.2.5(2); UK National Annex, NA.2.15,

γ_M0=1.0, M_y,Rd=(W_pl,yf_y)/(γ_M0)=(992×10^(3)×275)/(1.0)×10^(−6)=273 kNm

M_y,Ed=102 kNm<M_y,Rd=273 kNm

The minor-axis resistance is:

M_z,Rd=M_pl,z,Rd=(465×10^(3)×275)/(1.0)×10^(−6)=128 kNm

M_z,Ed=5.5 kNm<M_z,Rd=128 kNm

The warping resistance of one flange is:

M_w,Rd=M_pl,f,Rd=M_pl,z,Rd/2=64 kNm>M_w,Ed=21.2 kNm

Documentation Note: The source labels the minor-axis resistance comparison as M_y,Rd and the plastic moment divided by two as M_pl,z,Ed. They are corrected to M_z,Rd and M_pl,z,Rd, respectively. The resistances 128 and 64 kNm are unchanged.

Consider the plastic interaction criterion:

According to Reference: SCI P385, Section 3.1.2,

(M_y,Ed)/(M_pl,y,Rd)^(2)+(M_w,Ed)/(M_pl,f,Rd)+(M_z,Ed)/(M_pl,z,Rd)≤1

(102)/(273)^(2)+(21.2)/(64)+(5.5)/(128)=0.14+0.33+0.04=0.51≤1

OK.

The mid-span load is applied through a tension rod passing through a 27 mm diameter hole in the bottom flange. Check whether bending resistances need reduction for this hole.

According to Reference: BS EN 1993-1-1, Clause 6.2.5(4),

(0.9A_f,netf_u)/(γ_M2)≥(A_ff_y)/(γ_M0)

According to Reference: BS EN 10025-2; BS EN 1993-1-1, UK National Annex,

f_u=430 N/mm^(2), γ_M2=1.10

Using the stated flange width and thickness:

A_f=254.6×14.2=3615.3 mm^(2)

A_f,net=A_f−27×14.2=3231.9 mm^(2)

(3231.9×0.9×430)/(1.1)×10^(−3)=1137 kN

(3615.3×275)/(1.0)×10^(−3)=994 kN

Documentation Note: The source later substitutes a flange width of 254 mm instead of the earlier stated 254.6 mm. The earlier dimension is retained consistently, giving A_f=3615.3 mm^(2) and A_f,net=3231.9 mm^(2) instead of 3610 and 3220 mm^(2). The comparison becomes 1137>994 kN, replacing 1130>993 kN; the hole can still be ignored for major-axis bending. The shear-area substitution below also uses the earlier width, with its adopted rounded resistance unchanged.

Therefore the hole may be ignored for major-axis bending.

For lateral bending of the bottom flange, there is no simple criterion to permit neglecting the hole. The value of the section modulus for transverse bending should therefore be evaluated for the flange with the hole, although the calculation of an appropriate plastic modulus for a flange with a hole on one side is not straightforward. Considering here that the hole removes approximately 20% of the area of one flange outstand, that the utilization of the top flange calculated above is only 51% and that the warping moment and minor axis moment are in opposite directions in the bottom flange, the adequacy of the bottom flange is judged satisfactory.

2.5.2 Shear Resistance

Without torsion, the plastic shear resistance is:

According to Reference: BS EN 1993-1-1, Clause 6.2.6,

V_pl,Rd=(A_vf_y)/(sqrt(3)γ_M0), A_v=A−2bt_f+t_w+2rt_f≥ηh_wt_w

A_v=9310−2254.6×14.2+8.6+2×12.714.2=2562.2 mm^(2)≈2560 mm^(2)

h_w=254.1−2×14.2=225.7 mm

According to Reference: BS EN 1993-1-5, UK National Annex, NA.2.4,

η=1.0, ηh_wt_w=1.0×225.7×8.6≈1940 mm^(2)

2560 mm^(2)>1940 mm^(2), A_v=2560 mm^(2)

V_pl,Rd=(2560×275)/(sqrt(3)×1.0)×10^(−3)=406 kN

St Venant torsional shear stress in the web reduces the available shear resistance:

τ_t,Ed=(T_t,Edt_w)/(I_T)=(1.78×10^(6)×8.6)/(57.6×10^(4))=26.6 N/mm^(2)

According to Reference: BS EN 1993-1-1, Clause 6.2.7(9),

sqrt(1−(τ_t,Ed)/(1.25f_y/sqrt(3)))=sqrt(1−(26.6sqrt(3))/(1.25×275))=0.93

V_pl,T,Rd=0.93×406=378 kN>V_Ed=52 kN

OK. This shear stress would not reduce plastic bending resistance even if the effects occurred together. There is no St Venant torque at mid-span in this example.

2.6 Buckling Resistance

2.6.1 Lateral Torsional Buckling Resistance

According to Reference: BS EN 1993-1-1, Clause 6.3.2.1; UK National Annex, NA.2.15,

M_b,Rd=χ_LT(W_yf_y)/(γ_M1), γ_M1=1.0

For this Class 1 section, W_y=W_pl,y. Determine the reduction factor from the buckling curve and non-dimensional slenderness:

According to Reference: BS EN 1993-1-1, Clause 6.3.2.2(1),

λ_LT=sqrt((W_yf_y)/(M_cr))

For the beam configuration, elastic critical moment analysis with LTBeam gives:

M_cr=1049 kNm, λ_LT=sqrt(273/1049)=0.51

For a doubly symmetric rolled section with h/b<2, use curve b of Clause 6.3.2.3.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.17, buckling curve b,

λ_LT=0.51: χ_LT=0.95

According to Reference: BS EN 1993-1-1, Clause 6.3.2.1,

M_b,Rd=(0.95×992×10^(3)×275)/(1.0)×10^(−6)=259 kNm

Documentation Note: The source substitutes 273 MPa in this resistance expression although the stated yield strength is 275 MPa. The substitution is aligned to 275 MPa; the source resistance 259 kNm already corresponds to that value and is unchanged.

2.6.2 Interaction of LTB, Minor-axis Bending and Torsion

Use the Annex A formula discussed in Section 3.2. With equal resistance factors it may be written as:

According to Reference: SCI P385, Section 3.2; BS EN 1993-6, Annex A,

(M_y,Ed)/(M_b,Rd)+(C_mzM_z,Ed)/(M_z,Rd)+(k_wk_zwk_αM_w,Ed)/(M_w,Rd)≤1

According to Reference: BS EN 1993-1-1, Table B.3,

C_mz=0.9

The minor-axis moment diagram is near triangular.

k_w=0.7−0.2(M_w,Ed)/(M_w,Rd)=0.7−0.2(21.2)/(64)=0.63

k_zw=1−(M_z,Ed)/(M_z,Rd)=1−(5.5)/(128)=0.96

k_α=(1)/(1−M_y,Ed/M_cr)=(1)/(1−102/1049)=1.11

(102)/(259)+(0.9×5.5)/(128)+(0.63×0.96×1.11×21.2)/(64)≈0.39+0.04+0.22=0.65<1

Documentation Note: The source rounds the warping interaction term to 0.23 and reports a total of 0.66. Using the displayed factors consistently, with the corrected moments above, gives approximately 0.22 for that term and 0.65 for the total. The member buckling resistance remains satisfactory.

Therefore the buckling resistance is satisfactory.

2.7 Serviceability Limit State

The SLS permanent-action factor is 1.0, compared with 1.35 at ULS. Therefore SLS action effects are the ULS values divided by 1.35.

ϕ_ser=0.054/1.35=0.040 rad≈2.29^(∘)

Documentation Note: The SLS rotation is aligned to the corrected ULS rotation 0.054 rad, giving about 2.29^(∘) instead of 2.25^(∘). The source provides no universal acceptance limit for this permanent rotation, so its judgement-based SLS conclusion is retained.

There are no commonly agreed limits for permanent deflections at SLS and the matter is for the designer’s judgement. In this example, the designer might need to consider the effect of such a rotation on the suspension rod, unless it is attached in a way which permits rotation. If, instead of a suspension rod, the load were connected via a cable attached to an eye bolt, a rotation in excess of two degrees might be judged less of a concern.

