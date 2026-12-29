> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design of Steel Beams in Torsion - In accordance with Eurocodes and the UK National Annexes; Example 5; printed pages 128–130; PDF pages 140–142

C062 Documentation

0. Case Information

Case ID: C062 Title: Lintel in Cavity Wall using a Hollow Section Source: SCI P385 - Design of Steel Beams in Torsion Worked Example: 5 Source pages: Printed pp. 127-130

1. Problem Definition

1.1 Problem Description

A 300 × 100 × 8 rectangular hollow section is used as a lintel in a cavity wall, with a 240 × 10 plate attached below the section to support the outer leaf.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The figure identifies a 300 × 100 RHS in S355 steel with a 240 × 10 mm plate beneath the hollow section.

The labelled line loads are 5.18 kN/m at the outer leaf, 3.0 kN/m at the inner leaf and 0.47 kN/m at the RHS.

The transverse dimensions define the load-line geometry: the outer leaf is 102 mm thick; the horizontal distance from the inner face of the outer leaf to the left face of the RHS is 80 mm; the distance from the left face of the RHS to the near face of the inner leaf is 20 mm; and the inner leaf is 90 mm thick. The 160 mm underside dimension is from the outer edge of the 240 × 10 plate to the left face of the RHS.

A vertical load line is also shown through the underside plate.

Additional Information:

Member-level configuration inherited from the preceding lintel example: the effective span is 5.0 m; the member is treated as simply supported for vertical bending and laterally unrestrained; and both ends are restrained against torsion but not against warping.

(This information is required to reproduce the member bending, torsional and stability checks consistently with the reference solution.)

The 240 × 10 mm underside plate is not considered to act compositely with the RHS in the member resistance calculations.

(This information is required to reproduce the member resistance and torsional-property basis consistently with the reference solution.)

2. Reference Solution

2.1 Section Properties

According to Reference: BS EN 10025-2.

For a 300 × 100 × 8 RHS

Property | Symbol | Value

Depth | h | 300 mm

Width | b | 100 mm

Wall thickness | t | 8 mm

Torsion constant | I_T | 3070 cm⁴

Plastic modulus y-y | W_pl,y | 546 cm³

Torsion modulus | W_t | 387 cm³

The shear centre and the centroid are both located at the middle of the RHS.

For t_f<16 mm and S355

f_y=R_eH=355 N/mm^(2)

2.2 Actions

According to Reference: BS EN 1990 Table NA.A1.2.

The permanent loads on the beam are:

Outer leaf: 2.3 m height of brickwork at 2.25 kN/m²

g_k,1=5.18 kN/m

Inner leaf: 2.0 m height of blockwork at 1.5 kN/m²

g_k,2=3 kN/m

Beam: 47.7 kg/m

g_k,3=0.47 kN/m

Plate:

0.24×0.01×7850=18.8 kg/m  g_k,4=0.18 kN/m

Total:

g_k,tot=8.83 kN/m

Taking moments about the shear centre (clockwise positive), the torques are:

Outer leaf:

5.18×-0.181=-0.938 kNm/m

Inner leaf:

3×0.015=0.045 kNm/m

Beam:

0.47×0=0

Documentation Note: The source states the beam self-weight as 0.47 kN/m, but substitutes 0.45 in the torque calculation. This has been corrected to 0.47. This correction has no effect on the total torque because the beam eccentricity is zero.

Plate:

0.18×-0.090=-0.016 kNm/m

Total torque:

-0.909 kNm/m

Partial factor for permanent actions

γ_G=1.35

2.3 Combination of Actions

According to Reference: BS EN 1990.

As there are only permanent actions present, equation 6.10(a) will be more onerous than 6.10(b) and will therefore govern. The design value for the combination of actions at ULS is:

f_d=∑γ_Gg_k,i=1.35g_k,tot=1.35×8.83=11.9 kN/m

The design value of the total applied torque on the 5 m long beam is:

T_d=1.35×0.909×5=6.14 kNm  acting anticlockwise

2.4 Design Value of Vertical Bending Moment

Bending moment at mid-span (ULS):

M_y,Ed=(11.9×5^(2))/(8)=37.2 kNm

2.5 Design Values of Torsional Effects

2.5.1 Torsional Moments

Consider the torsion resisted only by St Venant torsion (as allowed by BS EN 1993-1-1, 6.2.7(7)).

The design value of torsional moment is zero at mid-span, increasing linearly (but in opposite senses) to

T_t,Ed=T_Ed=6.14/2=3.07 kNm

at each support.

2.5.2 Rotation

The average torque over each half of the beam is 3.07/2=1.54 kNm so rotation at mid-span is given by:

ϕ=(T_av,t,EdL/2)/(GI_T)=(1.54×2.5)/(81×10^(6)×3070×10^(-8))=0.00156 rad 0.09^(∘)

The minor axis moment due to this very small rotation is negligible.

2.6 Cross Sectional Resistance

Partial factor for resistance:

γ_M0=1.0

2.6.1 Bending Resistance

According to Reference: BS EN 1993-1-1, 6.2.5(2).

The RHS is a Class 2 section in bending. For a Class 2 section:

M_c,y,Rd=(W_pl,yf_y)/(γ_M0)=(546×10^(3)×355)/(1.0)×10^(-6)=194 kNm

M_c,y,Rd=194 kNm>M_y,Ed=37.2 kNm  OK

Documentation Note: The source prints 194 kN and 37.2 kN in the bending-resistance comparison. These units have been corrected to kNm. This is a unit correction only and does not affect the numerical comparison or the adequacy conclusion.

2.6.2 Torsion Resistance

The design resistance to St Venant torsion is given by:

T_Rd=(W_tf_y/sqrt(3))/(γ_M0)=(387×10^(3)×355/sqrt(3))/(1.0)×10^(-6)=79 kNm

The shear stress due to the St Venant torsional moment is:

τ=(T_t,Ed)/(W_t)=(3.07×10^(6))/(387×10^(3))=7.9 N/mm^(2)

2.6.3 Shear Resistance

According to Reference: BS EN 1993-1-1, 6.2.6(2).

Shear resistance in the absence of torsion is:

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)

According to Reference: BS EN 1993-1-1, 6.2.6(3).

For a RHS with the load applied parallel to the height,

A_v=(Ah)/(b+h)=4.56×10^(-3) m^(2)

A_v=(60.8×10^(-4)×0.3)/(0.1+0.3)=4.56×10^(-3) m^(2)

V_pl,Rd=(4.56×10^(-3)×355×10^(3)/sqrt(3))/(1.0)=934 kN

V_pl,Rd=934 kN

According to Reference: BS EN 1993-1-1, 6.2.7(9).

The reduced shear resistance accounting for torsion is:

V_pl,T,Rd=1-(τ_t,Ed)/(f_y/sqrt(3))V_pl,Rd=1-(7.9)/(355/sqrt(3))934=898 kN

V_pl,T,Rd=898 kN>V_Ed=30 kN  OK

2.6.4 Combined Bending and Torsion

The maximum values of design bending moment (M_Ed) and design torque (T_Ed) occur in different locations and thus no interaction between these values need be considered.

At intermediate locations, there are combined effects of lesser design values; to verify the combination at all locations, one could conservatively consider the maximum values to be coexistent. However, the very low St Venant shear stress (7.9 N/mm² at maximum) would give rise to very little reduction in bending resistance (see Section 6.2) and the interaction at all locations is satisfactory by inspection.

2.7 Buckling Resistance

The RHS section is not susceptible to lateral torsional buckling (see Section 6.2) and thus the buckling resistance (and interaction with torsion) does not need to be verified.

2.8 Serviceability Limit State

The rotation at SLS will be

ϕ=(0.00156)/(1.35)=0.00116 rad 0.066^(∘)

which is satisfactory.

f_d=g_k,tot=8.83 kN/m

The vertical deflection is:

w=(5f_dL^(4))/(384EI_y)=5.4 mm

w=(5×8.83×5000^(4))/(384×210000×6310×10^(4))=5.4 mm

There is no common limit for deflection due to permanent actions but this modest deflection would normally be satisfactory.

2.9 Commentary

The trial section is more than adequate; the rotation is very much less than that of the channel section in Example 4. A smaller, lighter RHS would suffice, although the vertical deflection would be greater and is likely to become the limiting criterion.

