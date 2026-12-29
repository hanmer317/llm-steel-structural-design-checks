> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design of Steel Beams in Torsion - In accordance with Eurocodes and the UK National Annexes; Example 2; printed pages 96–105; PDF pages 108–117

C059 Documentation

0. Case Information

Case ID: C059 Title: Crane beam subject to two wheel loads Source: SCI P385 - Design of Steel Beams in Torsion Worked Example: 2 Source pages: Printed pp. 96-105

1. Problem Definition

1.1 Problem Description

A crane beam spans 7.5 m without intermediate restraint. Verify the specified 533 × 210 UKB 101 section under two wheel loads 3 m apart acting at rail level 65 mm above the beam.

The ULS design values of the loads from the wheels of the crane are 50 kN vertical together with 3 kN horizontal.

Allow 2 kN/m for the design value of the self weight of the beam and crane rail.

Consider the loading position that gives the maximum vertical bending moment.

Assume that an elastomeric pad is provided between the rail and the beam. Take the vertical wheel reaction as effectively applied at the level of the top flange and the horizontal load at the level of the rail.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The specified 533 × 210 UKB 101 in S275 steel is simply supported over a span of 7.5 m.

The two wheel positions are 3.0 m apart and are located 3.0 m and 6.0 m from the left support.

Each wheel is labelled with a 50 kN vertical load and a 3 kN horizontal load, and a 2 kN/m uniformly distributed load is shown over the beam span. In plan view, both 3 kN horizontal loads act in the same direction.

The rail level is shown 65 mm above the beam.

Additional Information:

The beam flanges are taken as unrestrained against warping at the member ends. (This information is required to reproduce the torsional response and warping-torsion calculations consistently with the reference solution.)

For the specified beam and loading arrangement, use the source-supplied elastic critical moment of 320 kNm from LTBeam. (This information is required to reproduce the lateral-torsional buckling resistance consistently with the reference solution because the source obtains this value from LTBeam rather than deriving it in the worked calculation.)

The maximum St Venant torsional moment at the right-hand support is 0.6 kNm. (This information is required to reproduce the torsional shear-stress calculation consistently with the reference solution because the calculation of this value is not provided in the source and the source states that it is obtained from the preceding plot.)

For the SLS assessment, the central rotation is taken as 5% greater than the rotation at the left-hand wheel. (This information is required to reproduce the serviceability rotation and lateral-displacement calculation consistently with the reference solution.)

2. Reference Solution

2.1 Section Properties

According to Reference: SCI P363; Table A.1.

For 533 × 210 UKB101, section properties include:

Property | Symbol | Value

Depth | h | 536.7 mm

Width | b | 210 mm

Web thickness | t_w | 10.8 mm

Flange thickness | t_f | 17.4 mm

Plastic modulus y-y | W_pl,y | 2610 cm³

Plastic modulus z-z | W_pl,z | 399 cm³

Root radius | r | 12.7 mm

Area | A | 12900 mm²

Minor-axis second moment | I_z | 2690 cm⁴ = 2690×10^(−8) m⁴

Torsion constant | I_T | 101 cm⁴ = 101×10^(−8) m⁴

Warping constant | I_w | 1.8 dm⁶ = 1.81×10^(−6) m⁶

Torsional parameter | a | 2.16 m

Flange second moment | I_f=I_z/2 | 1345 cm⁴

Documentation Note: The source lists I_z=26.8 cm⁴ and I_f=13.4 cm⁴, whereas the subsequent SLS deflection calculation uses I_z=2690×10^(4) mm⁴ = 2690 cm⁴. The section properties have therefore been corrected to I_z=2690 cm⁴ and I_f=1345 cm⁴. This correction aligns the property table with the subsequent calculation and does not change the reported SLS result because the later calculation already uses the corrected I_z magnitude.

According to Reference: BS EN 10025-2, Table 7.

For t>16 mm and S275

f_y=R_eH=265 N/mm^(2)

2.2 Design Values of Vertical and Horizontal Bending Moments and Shear

The bending moment due to the vertical point loads and the self weight UDL is:

M_y,Ed=50×0.6+50×0.2×3.0+7.5×3.0−2×(3.0^(2))/(2)=133.5 kNm

The bending moment due to the horizontal point loads is:

M_z,Ed=3×0.6+3×0.2×3.0=7.2 kNm

Note: This is not the full M_z,Ed since rotation will induce an additional ϕM_y.

At the left hand support:

V_Ed=500.6+0.2+2×7.5/2=47.5 kN  under the given loading

V_Ed=501+0.6+2×7.5/2=87.5 kN  with the left hand wheel adjacent to the support

Documentation Note: The source reports the two support-shear values from the wheel point loads only. Because the stated 2 kN/m beam-and-rail UDL is also present, its 7.5 kN support reaction has been included, giving VEd = 47.5 kN for the shown wheel position and VEd = 87.5 kN when the left-hand wheel is adjacent to the support. The adequacy conclusion is unchanged.

2.3 Design Values of Torsional Effects at ULS

The member is subject to horizontal forces at two points, applied at rail level.

Distance from centroid/shear centre of beam:

d=536.7/2+65=333 mm

Torque applied at each position

T_d=333×3×10^(−3)=1.0 kNm

2.3.1 Simplified Assessment of Effects

According to Reference: BS EN 1993-1-1, 6.2.7(7).

As a simplification, for members with open cross sections, the effects of St Venant torsion may be neglected.

Each torque should then be considered as a couple, applied to the flanges, where the force is given by:

F_w,d=(T_d)/(h−t_f)=(1.00)/(0.537−0.017)=1.92 kN

The bending moments in a flange are thus:

M_w,Ed=1.92×0.6+1.92×0.2×3.0=4.61 kNm  at the left wheel

M_w,Ed=1.92×0.8+1.92×0.4×1.5=2.88 kNm  at the right wheel

Figure 2.3.1

2.3.2 Assessment of Effects, Allowing for Elastic Interaction between St Venant Torsion and Warping Torsion

The flanges are assumed to be unrestrained against warping at the member ends and thus Graphs A and B in Appendix D and the expressions in Case 3 in Appendix C are applicable. Since the graphs do not cater for α>0.5, the expressions in the Appendix will be used directly.

For this beam:

(L)/(a)=(7.5)/(2.16)=3.47

Concentrated torques T_d=1 kNm at α=0.4 and 0.8 will be considered in turn. Since the calculation is a linear elastic one, the principle of superposition applies.

Rotations

According to Reference: SCI P385, Appendix C, Case 3.

The rotations in the beam ϕ are given by:

ϕ=(T_d)/(GI_T)1−α(x)/(a)+(sinhαL/a)/(tanhL/a)−coshαL/asinhx/a  for x≤αL

ϕ=(T_d)/(GI_T)α(L−x)/(a)+(sinhαL/a)/(tanhL/a)sinhx/a−sinhαL/acoshx/a  for x≥αL

At the left-hand wheel, due to its torque (α=0.4 and x=αL):

ϕ=(T_da)/(GI_T)(0.6×3.0)/(2.16)+(sinh3.0/2.16)/(tanh7.5/2.16)−sinh3.0/2.16cosh3.0/2.16sinh3.0/2.16

ϕ=(T_da)/(GI_T)0.371

At the left-hand wheel due to the right-hand wheel torque (α=0.8 and x<αL):

ϕ=(T_da)/(GI_T)(0.2×3.0)/(2.16)+(sinh6.0/2.16)/(tanh7.5/2.16)−cosh6.0/2.16sinh3.0/2.16

ϕ=(T_da)/(GI_T)0.190

The torque at each location is 1.00 kNm, hence superposition gives:

ϕ=(T_da)/(GI_T)0.371+0.190=(1.00×2.16)/(81×10^(6)×101×10^(−8))×0.561=0.0146 rad 0.84^(∘)

Commentary: Evaluating the rotation along the beam would give the following deflection diagram:

Figure 2.3.2.1

The maximum rotation occurs between the two wheels and is slightly greater than that at the left-hand wheel.

Minor axis bending

The additional minor axis bending moment due to the rotation is:

M_z,Ed=0.0146M_y,Ed=0.0146×133.5=1.95 kNm

The total minor axis moment is thus:

M_z,Ed=1.95+7.2=9.2 kNm

Warping moment

The warping moment in the flange depends on ϕ″, which is given by:

ϕ″=−(T_d)/(GI_Ta)(sinhαL/a)/(tanhL/a)−coshαL/asinhx/a  for x≤αL

ϕ″=−(T_d)/(GI_Ta)(sinhαL/a)/(tanhL/a)sinhx/a−sinhαL/acoshx/a  for x≥αL

At the left-hand wheel, due to its torque (α=0.4 and x=αL):

ϕ''=−(T_d)/(GI_Ta)(sinh3.0/2.16)/(tanh7.5/2.16)sinh3.0/2.16−sinh3.0/2.16cosh3.0/2.16

ϕ″=−(T_d)/(GI_Ta)0.462

At the left-hand wheel due to the right-hand wheel torque (α=0.8 and x<αL):

ϕ''=−(T_d)/(GI_Ta)(sinh6.0/2.16)/(tanh7.5/2.16)−cosh6.0/2.16sinh3.0/2.16

ϕ″=−(T_d)/(GI_Ta)0.088

Superposition gives:

ϕ″=−(T_d)/(GI_Ta)−0.462−0.088=−3.11×10^(−3)

The warping moment in each flange is given by:

M_w,Ed=±(EI_w)/(h−t_f)ϕ″=±2.28 kNm

M_w,Ed=±(210×10^(6)×1.81×10^(−6))/(0.537−0.017)×3.11×10^(−3)=±2.28 kNm

Alternatively, M_w,Ed could be derived directly from the value −0.550 above using

M_w,Ed=±(T_da)/(h−t_f)0.550

Figure 2.3.2.2

It may be noted that the interaction with St Venant torsion has reduced the peak warping torsional moment, relative to that determined by the simplified assessment in 2.3.1, by approximately 50% (2.29 kNm compared to 4.61 kNm).

There is an equal and opposite warping moment in the bottom flange but only in the top flange does warping moment act in the same direction as M_z.

Further calculations would reveal the sharing of torsional moment between St Venant torsion and warping torsion, along the beam.

Figure 2.3.2.3

2.4 Cross Sectional Resistance

2.4.1 Bending Resistance

According to Reference: BS EN 1993-1-1, 6.2.5(2).

For this Class 1 section, the bending resistance about the major axis is:

M_y,Rd=(W_pl,yf_y)/(γ_M0)

γ_M0=1.0  according to the UK NA

M_y,Rd=(2610×10^(−6)×265×10^(3))/(1.0)=692 kNm

M_y,Ed=133.5 kNm<M_y,Rd=692 kNm

The bending resistance about the minor axis is:

M_z,Rd=(W_pl,zf_y)/(γ_M0)=399×10^(−6)×265×10^(3)=106 kNm>M_z,Ed=9.2 kNm

The bending resistance of one flange is:

M_f,Rd=M_z,Rd/2=53 kNm>M_w,Ed=2.28 kNm

By inspection, the plastic interaction criterion in Section 3.1.2 is satisfied.

2.4.2 Shear Resistance

According to Reference: BS EN 1993-1-1, 6.2.6(2).

The plastic shear resistance in the absence of torsion is:

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)

where:

According to Reference: BS EN 1993-1-1, 6.2.6(3).

A_v=A−2bt_f+t_w+2rt_f  but not less than ηh_wt_w

A_v=12900−2×210×17.4+10.8+2×12.7×17.4=6220 mm^(2)

h_w=h−2t_f=536.7−2×17.4=501.9 mm

Documentation Note: The source defines h_w=h−2t_f, but the numerical substitution is printed as 536.7−17.4=501.9 mm. This has been corrected to 536.7−2×17.4=501.9 mm. This correction does not affect the subsequent calculation because the source already uses the correct value h_w=501.9 mm.

According to Reference: UK NA to BS EN 1993-1-5, NA.2.4.

η=1.0  according to the UK NA to BS EN 1993-1-5

ηh_wt_w=1×501.9×10.8=5420 mm^(2)

6220 mm^(2)>5420 mm^(2)

Therefore:

A_v=6220 mm^(2)

V_pl,Rd=(6220265/sqrt(3))/(1.0)×10^(−3)=952 kN

The maximum St Venant torsional moment, at the right hand support, is T_t,Ed=0.6 kNm (calculation not given here but may be seen on plot above) hence the St Venant shear stress in the web is:

τ_t,Ed=(T_t,Edt_w)/(I_T)=(0.60×10^(6)×10.8)/(101×10^(4))=6 N/mm^(2)

The reduction of shear resistance due to St Venant torsion is thus small and by inspection of the values of V_Ed, the shear resistance of the beam is adequate.

2.5 Buckling Resistance

2.5.1 Lateral Torsional Buckling Resistance

According to Reference: BS EN 1993-1-1, 6.3.2.1(1).

M_b,Rd=(χ_LTW_yf_y)/(γ_M1)

For Class 1 and Class 2 sections W_y=W_pl,y.

The reduction factor for lateral torsional buckling χ_LT is determined directly from a buckling curve using λ_LT.

According to Reference: BS EN 1993-1-1, 6.3.2.1(1).

λ_LT=sqrt((W_yf_y)/(M_cr))

For a Class 1 section

W_y=W_pl,y

Under the given pattern of loading, LTBeam gives

M_cr=320 kNm

According to Reference: BS EN 1993-6, 6.3.2.2.

Had there been no elastomeric pad between the rail and the beam, the vertical load could have been assumed to act at the level of the shear centre and M_cr would be 455 kNm.

According to Reference: BS EN 1993-1-1, 6.3.2.1(1).

λ_LT=sqrt((2610×10^(−6)×265×10^(3))/(320))=sqrt((692)/(320))=1.47

According to Reference: UK NA to BS EN 1993-1-1, NA.2.17.

For a UKB with h/b>2 use buckling curve ‘c’.

According to Reference: BS EN 1993-1-1, 6.3.2.3(1).

Buckling curve ‘c’ for λ_LT=1.47 gives:

χ_LT=0.401

The UK National Annex to BS EN 1993-6 refers to the NA to BS EN 1993-1-1 for partial factors γ_M0 and γ_M1 and this gives values of both equal to 1.0.

M_b,Rd=χ_LTM_y,Rd

M_b,Rd=0.401×692=277 kNm

2.5.2 Combined Bending and Torsion Resistance

According to Reference: SCI P385, Section 3.2.

Interaction between LTB, minor axis bending and torsion effects will be verified using BS EN 1993-6 (A.1), re-expressed as:

(M_y,Ed)/(M_b,Rd)+C_mz(M_z,Ed)/(M_z,Rd)+k_wk_zwk_α(M_w,Ed)/(M_w,Rd)≤1

where:

C_mz is the equivalent uniform moment factor for bending about the z-axis, from EN 1993-1-1 Table B.3.

In this example, since two-point loading is not considered in Table B.3, it seems reasonable to take C_mz=0.95 as for a parabolic bending moment diagram under uniformly distributed load.

(M_y,Ed)/(M_b,Rd)=(133.5)/(277)=0.482

M_z,Rd=(W_pl,zf_y)/(γ_M0)=106 kNm

M_z,Rd=(399×10^(−6)×265×10^(3))/(1)=106 kNm

(M_z,Ed)/(M_z,Rd)=(9.2)/(106)=0.09

M_w,Rd=(W_pl,ff_y)/(γ_M0)=50.8 kNm

M_w,Rd=(0.0174×0.21^(2)/4×265×10^(3))/(1)=50.8 kNm

(M_w,Ed)/(M_w,Rd)=(2.33)/(50.8)=0.05

k_w=0.7−(M_w,Ed)/(M_w,Rd)=0.7−0.05=0.65

k_zw=1−(M_z,Ed)/(M_z,Rd)=1−0.09=0.91

k_α=(1)/(1−M_y,Ed/M_cr)=(1)/(1−133.5/320)=1.72

The interaction expression is evaluated as:

0.48+0.95×0.09+0.65×0.91×1.72×0.05=0.62<1

2.6 Serviceability Limit State

2.6.1 Displacements

Maximum rotation in service will be between the wheels, not under them. Also, it may well be experienced when the crane is in a different position from the one which generates maximum moment. The same is true of the rotation under a wheel, if that is taken as the design criterion.

According to Reference: BS EN 1993-6, 7; BS EN 1993-6, Table 7.1.

According to BS EN 1993-6, limits for deformations and displacements should be agreed for each project. The limiting value of horizontal deformation of L/600 given in BS EN 1993-6 for the SLS characteristic combination of actions is considered here.

For the ULS combination of actions, ϕ=0.0146 rad, under the left-hand wheel.

According to Reference: BS EN 1991-3, Table A.1, NA.2.6.

The partial factors on permanent actions and crane actions at ULS are both equal to 1.35 according to BS EN 1991-3 and the UK NA. Hence the SLS rotation is 1/1.35 times the ULS rotation.

Assuming that the central rotation is 5% greater than at the left-hand wheel, the SLS rotation at mid-span is:

0.0146×1.05/1.35=0.0114 rad 0.65^(∘)

Documentation Note: The source uses the word “deflection” in the two sentences that scale the 0.0146 rad quantity, although that quantity is a rotation and the subsequent calculation is explicitly the SLS rotation. The wording has therefore been corrected from “deflection” to “rotation”; the numerical calculation is unchanged.

At top of rail level, the displacement due to twist is

0.0114×0.333=0.0038 m=3.8 mm

To determine the horizontal displacement of the beam under the influence of the two horizontal forces, for simplicity consider the central deflection due to two symmetrically placed loads at a distance d from the ends:

w=(FL^(3)3d/4L−d/L^(3))/(6EI)

Here

d=7.5−3/2=2.25 m

The force should be taken as that from the crane plus a component of the vertical load due to the rotation:

F=3/1.35+50/1.35×0.0114=2.64 kN

w=(2640×7500^(3))/(6×210000×2690×10^(4))(3×2250)/(4×7500)−(2250)/(7500)^(3)=6.5 mm

w=6.5 mm

Total lateral displacement at rail level at mid-span:

w=3.8+6.5=10.3 mm

Limit=L/600=7500/600=12.5 mm  OK

