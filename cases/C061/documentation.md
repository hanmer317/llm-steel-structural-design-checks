> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design of Steel Beams in Torsion - In accordance with Eurocodes and the UK National Annexes; Example 4; printed pages 117–126; PDF pages 129–138

C061 Documentation

0. Case Information

Case ID: C061 Title: Lintel in Cavity Wall using a UKPFC Source: SCI P385 - Design of Steel Beams in Torsion Worked Example: 4 Source pages: Printed pp. 117-126

1. Problem Definition

1.1 Problem Description

A 300 × 100 UKPFC acts as a lintel to support a 2 m high cavity wall. A 240 × 10 plate welded to the underside of the channel supports the outer leaf, but will not be considered to act compositely.

The beam is laterally unrestrained over its effective span of 5 m. Assume that each end is restrained against torsion but not against warping.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The figure identifies a 300 × 100 UKPFC in S275 steel with a 240 × 10 mm plate beneath the channel.

The source figure labels 5.18 kN/m at the outer leaf, 3.0 kN/m at the inner leaf and 0.45 kN/m at the channel.

The transverse dimensions define the load-line geometry: the outer leaf is 102 mm thick; the horizontal distance from the inner face of the outer leaf to the outer (left) face of the channel web is 80 mm; the distance from that web face to the near face of the inner leaf is 20 mm; and the inner leaf is 90 mm thick. The 160 mm underside dimension is from the outer edge of the 240 × 10 plate to the same outer face of the channel web.

The figure identifies the shear centre S and centroid C as distinct points of the channel section.

Additional Information:

Exact section: 300 × 100 × 46 UKPFC in S275 steel. (This information is required to reproduce the section-property, torsion, buckling and resistance checks consistently with the reference solution.)

For the wall loading, use 2.25 kN/m² for the outer-leaf brickwork and 1.50 kN/m² for the inner-leaf blockwork. Consistent with the 2.0 m wall height stated in Section 1.1, adopt line loads of 4.50 kN/m for the outer leaf and 3.00 kN/m for the inner leaf for the benchmark calculation. (This information is required to resolve the source inconsistency in the outer-leaf load and to reproduce the corrected action and torsion calculations consistently with the reference solution.)

The lintel is treated as simply supported for vertical bending over its 5.0 m effective span. (This information is required to reproduce the bending and shear calculations consistently with the reference solution.)

2. Reference Solution

2.1 Section Properties

According to Reference: SCI P363.

For a 300 × 100 × 46 UK PFC

Property | Symbol | Value

Flange thickness | t_f | 16.5 mm

Web thickness | t_w | 9 mm

Depth | h | 300 mm

Width | b | 100 mm

Root radius | r | 15 mm

Torsion constant | I_T | 36.8×10^(4) mm⁴

Radius of gyration z-z | i_z | 31.3 mm

Plastic modulus y-y | W_pl,y | 641 cm³

Area | A | 58.0×10^(2) mm²

According to Reference: SCI P385, Appendix A.

e_0=36.8 mm  from centreline of web

e_s,c=62.7 mm  shear centre to centroid

I_w=81.3×10^(9) mm^(6)

a=765 mm

According to Reference: BS EN 10025-2.

For t_f>16 mm and S275

f_y=R_eH=265 N/mm^(2)

2.2 Actions

The permanent loads on the beam are:

Outer leaf: 2.0 m height of brickwork at 2.25 kN/m²

g_k,1=4.50 kN/m

Documentation Note: The original source configuration specifies a 2.0 m high cavity wall, whereas the original source figure and Actions calculation use an outer-leaf line load of 5.18 kN/m corresponding to 2.3 m of brickwork at 2.25 kN/m². To keep the Reference Solution consistent with the Background Information, the outer-leaf height is retained as 2.0 m and the adopted outer-leaf line load is revised to 4.50 kN/m. All dependent action, torsion, resistance-interaction and serviceability calculations have been updated accordingly.

Inner leaf: 2.0 m height of blockwork at 1.5 kN/m²

g_k,2=3 kN/m

Beam: 46 kg/m

g_k,3=0.45 kN/m

Plate:

0.24×0.01×7850=18.8 kg/m  g_k,4=0.18 kN/m

Total:

g_k,tot=8.13 kN/m

Taking moments about the shear centre (clockwise positive), the torques are:

Outer leaf:

4.50×−0.131−0.0045+0.0367=−0.445 kNm/m

Inner leaf:

3×0.065−0.0045+0.0367=0.292 kNm/m

Beam:

0.45×0.0627=0.028 kNm/m

Plate:

0.18×−0.040−0.0045+0.0367=−0.001 kNm/m

Total torque:

−0.126 kNm/m

According to Reference: BS EN 1990 Table NA.A1.2.

Partial factor for permanent actions

γ_G=1.35

2.3 Combination of Actions

As there are only permanent actions present, equation 6.10(a) will be more onerous than 6.10(b) and will therefore govern. The design value for the combination of actions at ULS is:

According to Reference: BS EN 1990.

f_d=∑γ_Gg_k,i=1.35g_k,tot=1.35×8.13=10.98 kN/m

The design value of the total applied torque on the 5 m long beam is:

T_d=1.35×0.126×5=0.85 kNm  acting anticlockwise

2.4 Design Value of Vertical Bending Moment and Shear

Bending moment at mid-span (ULS):

M_y,Ed=(10.98×5^(2))/(8)=34.3 kNm

The design shear force at each support is:

V_Ed=(10.98×5)/(2)=27.5 kN

2.5 Design Value of Torsional Effects at ULS

2.5.1 Simplified Assessment of Effects

Consider the torsion resisted only by warping. The total torque is equivalent to a couple

F=(0.85)/(h−t_f)=(0.85)/(0.2835)=3.00 kN

This force acts as a UDL along each flange and thus the bending moment in each flange is given by:

M_w,Ed=(3.00×5)/(8)=1.88 kNm

2.5.2 Assessment of Effects, Allowing for Elastic Interaction between St Venant Torsion and Warping Torsion

The flanges are assumed to be unrestrained against warping at the member ends and thus Graphs C and D in Appendix D and the expressions in Case 4 in Appendix C are applicable.

For this beam:

(L)/(a)=(5.0)/(0.765)=6.54

From Graph C, curve A, with L/a=6.54:

(ϕGI_T)/(T_Eda)=0.675

From Graph D, curve A, with L/a=6.54:

−(ϕ″aGI_T)/(T_Ed)=0.14

whence:

ϕ=(0.675×0.85×0.765)/(81×10^(6)×36.8×10^(−8))=0.0147 rad 0.84^(∘)

Minor axis moment due to rotation:

M_z,Ed=ϕM_y,Ed=0.0147×34.3=0.504 kNm

ϕ″=(0.140×0.85)/(G×36.8×10^(−8)×0.765)=(422×10^(3))/(G)

Warping moment

M_w,Ed=±(EI_w)/(h−t_f)ϕ″

Taking E/G=2.6, this gives:

M_w,Ed=±2.6×(8.13×10^(−8)×422×10^(3))/(0.3−0.0165)=0.31 kNm

The moment in the top flange (0.31+0.50/2=0.56 kNm) is significantly less than calculated by the simplified assessment (1.88 kNm).

Commentary: Evaluation of the expressions in Appendix D would give the variation of warping moment and torsional moments along the beam. They are shown below for information.

Documentation Note: Figures 2.5.2.1 and 2.5.2.2 are reproduced from the original source and correspond to the source's original 5.18 kN/m outer-leaf load. The corrected benchmark calculations use 4.50 kN/m; the figures are retained for qualitative source provenance only and no numerical value is taken from them in the corrected calculations.

Figure 2.5.2.1

Figure 2.5.2.2

2.6 Cross Sectional Resistance

According to Reference: UK NA to BS EN 1993-1-1, NA.2.15.

Partial factor for resistance

γ_M0=1.0

2.6.1 Bending Resistance

The channel is a Class 1 section.

According to Reference: BS EN 1993-1-1, 6.2.5(2).

For a Class 1 section, the bending resistance about the major axis is given by:

M_c,y,Rd=(W_pl,yf_y)/(γ_M0)=(641×10^(3)×265)/(1.0)×10^(−6)=170 kNm

M_c,y,Rd>M_y,Ed=34.3 kNm

The bending resistance about the minor axis is:

M_c,z,Rd=(W_pl,zf_y)/(γ_M0)=39 kNm

M_c,z,Rd=(148×10^(−6)×265×10^(3))/(1.0)=39 kNm

The warping resistance of one flange (on its own, without part of the web) is:

M_w,Rd=(W_f,plf_y)/(γ_M0)=10.9 kNm

M_w,Rd=(100^(2)×16.5/4×265)/(1.0)×10^(−6)=10.9 kNm

M_w,Rd>M_w,Ed=0.56 kNm

2.6.2 Shear Resistance

Shear would not be expected to be significant. However, with a channel section the need arises to consider web shear arising from warping as well as St Venant, so the opportunity is taken to demonstrate the procedure.

The elastic shear stress in the web due to warping is given by

τ_w=−(ES_w2)/(t_w)ϕ‴

The shear stress in the web due to St Venant is given by

τ_t=Gt_wϕ'

For this simply supported beam, both effects are greatest at the supports (where x=0). The expressions from Appendix C, when x=0 are:

ϕ'=(T_Ed)/(GI_T)(a)/(L)(L)/(2a)−tanh(L)/(2a)

ϕ‴=(T_Ed)/(GI_Ta^(2))(a)/(L)(L)/(2a)−tanh(L)/(2a)

Hence:

ϕ'=(0.85)/(81×10^(6)×36.8×10^(−8))(0.765)/(5)(5.0)/(2×0.765)−tanh(5.0)/(2×0.765)=0.0099 rad/m

ϕ'=0.0099 rad/m

Therefore, the shear stress due to St Venant torsion is:

τ_t,Ed=Gt_wϕ'=81×10^(3)×9×0.0099×10^(−3)=7.2 N/mm^(2)

And

ϕ'''=(0.85)/(81×10^(6)×36.8×10^(−8)×0.765)(0.765)/(5.0)−tanh(5.0)/(2×0.765)=−0.0072 rad/m^(3)

ϕ‴=−0.0072 rad/m^(3)

The shear stress due to warping torsion is:

τ_w,Ed=−(ES_w2ϕ‴)/(t_w)

According to Reference: SCI P385, Appendix A.

where

S_w2=260 cm^(4)  S_w2>S_w3

τ_w,Ed=−(210×10^(3)×260×10^(4)×−0.0072×10^(−9))/(9)=0.44 N/mm^(2)

τ_w,Ed=0.44 N/mm^(2)

The shear stresses will reduce the vertical shear resistance of the web.

According to Reference: BS EN 1993-1-1, Eq. 6.27.

The reduction factor applied to V_pl,Rd is:

sqrt(1−(τ_t,Ed)/(1.25f_y/sqrt(3)))−(τ_w,Ed)/(f_y/sqrt(3))=0.98

sqrt(1−(7.2sqrt(3))/(1.25×265))−(0.44×sqrt(3))/(265)=0.98−0.00=0.98

The shear resistance in the absence of torsion is:

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)

Where, for a channel section:

A_v=A−2bt_f+b_ft_w+r=58×10^(2)−2×100×16.5+16.5×9+15=2896 mm^(2)

Therefore:

V_pl,Rd=(2896×265/sqrt(3))/(1.0)×10^(−3)=443 kN

Thus, the shear resistance in the presence of torsion is:

V_pl,T,Rd=0.98×443=434 kN>V_Ed=27.5 kN  Satisfactory

2.7 Buckling Resistance

2.7.1 Lateral Torsional Buckling

Bending resistance of this unrestrained beam will be limited by lateral torsional buckling. The non-dimensional slenderness needs to be evaluated. For this example the load is not destabilizing and the conservative approximation in publication P362 will be used. (The LTBeam software used for the other examples in this publication is restricted to sections symmetrical about their z-axis.)

According to Reference: SCI P362, Section 6.3.2.3.

λ≈λ_LT=(L)/(i_z×96)  for S275

where:

L is the effective span of the beam = 5 m.

λ=(5)/(0.0313×96)=1.664

According to Reference: UK NA to BS EN 1993-1-1, NA.2.17.

According to the NA to BS EN 1993-1-1, for hot rolled sections that are not doubly symmetric, buckling curve ‘d’ should be used.

For λ_LT=1.66,

χ_LT=0.29

According to Reference: BS EN 1993-1-1, 6.3.2.3.

In this case, with a large slenderness value, the modification factor in 3-1-1/§6.3.2.3(2) does not offer any enhancement.

Therefore,

M_b,Rd=(χ_LTW_yf_y)/(γ_M1)

Since γ_M0=γ_M1 this can be expressed as

M_b,Rd=χ_LTM_c,Rd

According to Reference: SCI P385, Appendix E, 4.7.1.

M_b,Rd=0.29×170=49 kNm

2.7.2 Interaction of LTB with Minor Axis Bending and Torsion

As discussed in Section 3.2, use the formula in Annex A of BS EN 1993-6. For γ_M0=γ_M1 this may be re-expressed as:

(M_y,Ed)/(M_b,Rd)+C_m(M_z,Ed)/(M_z,Rd)+k_wk_zwk_α(M_w,Ed)/(M_w,Rd)≤1

According to Reference: BS EN 1993-1-1, Table B.3; SCI P385, Section 3.2.

where:

C_m=0.95  for a simply supported beam with a uniform load

k_w=0.7−0.2(M_w,Ed)/(M_w,Rd)

k_z,w=1−(M_z,Ed)/(M_z,Rd)

k_α=(1)/(1−M_y,Ed/M_cr)

In this case:

(M_w,Ed)/(M_w,Rd)=(0.31)/(10.9)=0.03

(M_z,Ed)/(M_z,Rd)=(0.50)/(39)=0.01

(M_y,Ed)/(M_b,Rd)=(34.3)/(49)=0.70

Since M_cr has not been calculated whilst determining λ_LT, it will be back calculated from:

According to Reference: BS EN 1993-1-1, 6.3.2.2(1).

λ_LT=sqrt((W_yf_y)/(M_cr))

M_cr=(W_yf_y)/(λ_LT^(2))

For a Class 1 section, according to the UK NA to BS EN 1993-1-1:

W_yf_y=W_pl,yf_y=M_y,Rd

M_cr=(170)/(1.664^(2))=61.4 kNm

Therefore:

k_w=0.7−0.2×0.03=0.69

k_zw=1−0.01=0.99

k_α=(1)/(1−34.3/61.4)=2.27

Therefore the criterion is evaluated as:

(34.3)/(49)+0.95×0.01+0.69×0.99×2.27×0.03=0.76<1.0

Therefore, the resistance of the member to combined bending and torsion is satisfactory.

2.8 Serviceability Limit State

The rotation at SLS will be

ϕ=(0.0147)/(1.35)=0.0109 rad, 0.62^(∘)

If a complete prefabricated wall were placed on the beam, the top of the 2 m high wall would, at mid-span, lean approximately 22 mm out from its intended position.

In reality, since the wall will be laid in courses, a considerable degree of compensation may be expected, especially if the bricklayer is aware of the potential problem. Also, if the two leaves are not brought up in parallel, a greater twist will occur when the outer leaf is constructed. The designer should consider whether any special requirements for verticality need to be specified.

The vertical deflection is:

w=(5f_d,serL^(4))/(384EI_y)=3.8 mm

w=(5×8.13×5000^(4))/(384×210000×8230×10^(4))=3.8 mm

There is no commonly accepted limit for deflection due to permanent actions but this modest deflection would normally be satisfactory.

2.9 Commentary

This traditional detail is probably better suited to shorter spans, because of the twist. Substitution of a RHS, or a proprietary closed section lintel would significantly reduce twist - see Example 5.

The simplified method of assessment, ignoring St Venant torsion, gives much greater warping moment than that determined by evaluating interaction (it is approximately six times greater) and the interaction would fail the limiting criterion. The rotation using that simplification has not been evaluated but would certainly be greater.

The stresses associated with the interacting effects are generally modest.

The plate welded to the bottom flange of the channel has been ignored in this assessment. If the ‘composite’ welded section were to be assessed, the calculation of torsional properties and effects would be quite complex; the position of the shear centre would move horizontally slightly (toward the channel) and downwards; since the warping resistance is controlled by the top flange, there would be very little effect on its value.

