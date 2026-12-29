> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples for Students - In accordance with Eurocodes and the UK National Annexes; 04; printed pages 45–50; PDF pages 51–56

C054 Documentation

0. Case Information

Case ID: C054

Title: Edge beam with torsion

Source: SCI P387 – Steel Building Design Worked Examples for Students

Worked Example: 04

Source pages: Printed pp. 45–50; PDF pp. 51–56

1. Problem Definition

1.1 Problem Description

Each 6 m span edge beam is unrestrained along its length and carries permanent loads only. The brickwork load is applied with an eccentricity of 172 mm to the centroidal axis and induces torsion in the beam. The chosen member is an RHS, which is excellent at resisting torsion.

Fixed-design verification target: 250 × 150 × 8.0 RHS in S355 steel.

Figure 1.1 Edge beam cross section and end detail

Unless stated otherwise, references are to BS EN 1993-1-1 and its UK National Annex.

Permanent uniformly distributed actions are brickwork g_1=4.8 kN/m, blockwork g_2=3.0 kN/m and assumed self weight g_3=0.47 kN/m.

1.2 Extracted Information from Figure

Figure 1.1:

The RHS lies beneath the blockwork, with the blockwork centred over the RHS.

The brickwork is beside the blockwork and is supported on a projecting part at the bottom of the RHS.

The brickwork load line is 172 mm horizontally from the RHS centreline.

The end detail shows the RHS connected to a rectangular end plate, with one bolt hole near each of its four corners.

An all-around weld symbol is shown for the RHS-to-end-plate connection; no weld size is specified in the figure.

1.3 Additional Input Data

Adopt simple supports for bending and end connections that prevent twisting, such as friction grip connections or equivalent. (This information is required to define the bending, torsion and twist boundary conditions.)

2. Reference Solution

2.1 Actions at Ultimate Limit State

2.1.1 Partial Factors for Actions

For the design of structural members not involving geotechnical actions, the partial factors for actions to be used for ultimate limit state design should be obtained from Table A1.2(B) and the National Annex.

According to Reference: BS EN 1990, A1.3.1(4); UK National Annex, NA.2.2.3.2 and Table NA.A1.2(B),

γ_G=1.35, ξ=0.925

2.1.2 Combination of Actions

This example uses BS EN 1990 Equation (6.10b). Expression (6.10a) should also be checked, which may be more onerous.

According to Reference: BS EN 1990, Table A1.2(B) and Equation (6.10b); UK National Annex, NA.2.2.3.2,

F_d=ξγ_Gg_1+g_2+g_3=0.925×1.354.8+3.0+0.47=10.33 kN/m

Only the brickwork action induces torsion:

F_d,T=ξγ_Gg_1=0.925×1.35×4.8=5.99 kN/m

2.2 Design Moments and Shear Force

L=6000 mm, e=172 mm

The maximum bending moment occurs at mid-span:

M_Ed=(F_dL^(2))/(8)=(10.33×6^(2))/(8)=46.5 kNm

The maximum shear force occurs at the supports:

V_Ed=(F_dL)/(2)=(10.33×6)/(2)=31.0 kN

The maximum torsional moment occurs at the supports:

T_Ed=(F_d,TeL)/(2)=(5.99×0.172×6)/(2)=3.1 kNm

Figure 2.2 Bending moment, shear force and torsional moment diagrams

2.3 Trial Section and Material Properties

According to Reference: SCI P363, section property tables,

Try the adopted 250×150×8.0 RHS in S355 steel. The RHS is Class 1 under the given loading.

h=250 mm, b=150 mm, t=8 mm

W_pl,y=501 cm^(3), A=6080 mm^(2)

Documentation Note: The source labels A=6080 as cm^(2). The unit is corrected to mm^(2), consistent with the shear-area substitution and the section size. The numerical property and resistances are unchanged.

I_T=5020 cm^(4), W_t=506 cm^(3), I_z=2300 cm^(4)

For S355 steel and t<16 mm:

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.4; BS EN 10210-1, Table A.3,

f_y=355 N/mm^(2)

2.4 Partial Factor for Resistance

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.15,

γ_M0=1.0

2.5 Resistance of the Cross Section

Note that the following verification assumes that the maximum shear, bending and torsion are coincident, which is conservative.

2.5.1 Plastic Shear Resistance

According to Reference: BS EN 1993-1-1, Clause 6.2.6,

A_v=(Ah)/(b+h)=(6080×250)/(250+150)=3800 mm^(2)

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)=(3800355/sqrt(3))/(1.0×10^(3))=779 kN>V_Ed=31.0 kN

Documentation Note: The source compares the plastic shear resistance with 28.5 kN, although its preceding shear calculation gives 31.0 kN. The earlier valid design shear, 31.0 kN, is retained consistently in the comparison. The check remains satisfactory.

OK.

2.5.2 Shear Buckling Resistance

Verify web shear buckling to BS EN 1993-1-5, Section 5, if:

According to Reference: BS EN 1993-1-1, Clause 6.2.6(6), Equation (6.22),

(h_w)/(t_w)>(72ε)/(η)

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/355)=0.81, η=1.0

h_w=h−3t=250−3×8.0=226 mm

(h_w)/(t_w)=(226)/(8.0)=28.3<(72×0.81)/(1.0)≈58

Therefore the web shear buckling resistance does not need a separate check.

2.5.3 Torsional Resistance

According to Reference: BS EN 1993-1-1, Clause 6.2.7,

T_Ed=T_t,Ed+T_w,Ed

For hollow sections, warping torsion may be neglected.

According to Reference: BS EN 1993-1-1, Clause 6.2.7(7),

T_Rd=(f_yW_t)/(sqrt(3)γ_M0)=(355×506×10^(3))/(sqrt(3)×1.0)×10^(−6)=103.7 kNm

103.7 kNm>3.1 kNm

OK.

2.5.4 Shear and Torsion

According to Reference: BS EN 1993-1-1, Clause 6.2.7(9), Equation (6.25),

(V_Ed)/(V_pl,T,Rd)≤1.0

For a structural hollow section:

V_pl,T,Rd=1−(τ_t,Ed)/(f_y/sqrt(3)/γ_M0)V_pl,Rd

τ_t,Ed=(T_t,Ed)/(W_t)=(3.1×10^(6))/(506×10^(3))=6.1 N/mm^(2)

V_pl,T,Rd=1−(6.1)/(355/sqrt(3)/1.0)779=756 kN

Documentation Note: The source calculates τt,Ed = 6.1 N/mm² but later substitutes 5.5 N/mm². The earlier valid stress, 6.1 N/mm², is used consistently, giving Vpl,T,Rd = 756 kN instead of 758 kN. All dependent resistance comparisons are updated; the adequacy conclusions are unchanged.

31.0 kN<756 kN

OK.

2.5.5 Bending and Shear

According to Reference: BS EN 1993-1-1, Clause 6.2.8(2),

V_Ed=31.0 kN<0.5V_pl,Rd=0.5×779=389.5 kN

No reduction in bending resistance due to shear is required.

2.5.6 Bending, Shear and Torsion

According to Reference: BS EN 1993-1-1, Clause 6.2.8(4),

V_Ed=31.0 kN<0.5V_pl,T,Rd=0.5×756=378 kN

Therefore ρ=0, and the yield strength used for bending resistance need not be reduced.

2.6 Bending Resistance

According to Reference: BS EN 1993-1-1, Clause 6.2.5(2),

For a Class 1 or 2 cross section:

M_c,Rd=M_pl,Rd=(W_pl,yf_y)/(γ_M0)=(501×10^(3)×355)/(1.0×10^(6))=177.9 kNm

177.9 kNm>46.5 kNm

OK.

2.7 Buckling Resistance

Lateral torsional buckling effects may be neglected when λ_LT<λ_LT,0.

According to Reference: BS EN 1993-1-1, Clause 6.3.2.2(4); UK National Annex, NA.2.17,

λ_LT,0=0.4

According to Reference: BS EN 1993-1-1, Clause 6.3.2.2(1),

λ_LT=sqrt((W_yf_y)/(M_cr))

For non-destabilising loads, and where warping is neglected, the elastic critical moment for lateral torsional buckling, Mcr, is given by:

According to Reference: Access Steel, document SN003a-EN-EU,

M_cr=C_1(π^(2)EI_z)/(L^(2))sqrt((L^(2)GI_T)/(π^(2)EI_z))

Here E=210000 N/mm^(2), G=81000 N/mm^(2), I_z is the minor-axis second moment of area, I_T is the St Venant torsional constant, and L is the length between lateral restraints. The coefficient C_1 accounts for moment distribution.

According to Reference: Access Steel, document SN003a, Table 3.2,

C_1=1.127

For the simply supported beam under UDL:

M_cr=1.127(π^(2)2100002300×10^(4))/(6000^(2))sqrt((6000^(2)810005020×10^(4))/(π^(2)2100002300×10^(4)))×10^(−6)

M_cr=2615 kNm

λ_LT=sqrt((501×10^(3)×355)/(2615×10^(6)))=0.26<0.4

Therefore lateral torsional buckling effects may be neglected.

2.8 Serviceability Limit State

Assess twist under the unfactored permanent loading.

γ_G=1.0

The maximum torsional moment is:

T_Ed,ser = (3.1 × 1.0)/(1.35 × 0.925) = 2.48 kNm

The maximum rate of twist is:

(T_Ed,ser)/(GI_T)=(2.48×10^(6))/(81000×5020×10^(4))=6.1×10^(−7) rad/mm

The rate varies linearly from each support to mid-span. Integrating over half the span gives:

ϕ_mid=0.5×6.1×10^(−7)×3000=0.9×10^(−3) rad≈0.05^(∘)

Note that this calculation assumes that the support conditions prevent any form of twisting, so friction grip connections or similar may be required.

