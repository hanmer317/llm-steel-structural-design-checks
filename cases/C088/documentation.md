> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN – Design of Steel Structures; Chapter 1, Example 5; printed pages 59–61; PDF pages 75–77

C088 Documentation

0. Case Information

Case ID: C088

Title: Beam of a single-bay frame under vertical and horizontal loading

Source: EUR 27346 EN – Design of Steel Structures

Worked Example: Chapter 1, Example 5

Source pages: Printed pp. 59–61; PDF pp. 75–77

1. Problem Definition

1.1 Problem Description

The frame in Figure 1.1 is composed of a beam and a column with the same cross section. The beam is simply supported at its left end A and connected to the column at B through a rigid joint. The column base C is pinned. A vertical distributed design load of 12 kN/m acts at the top flange of the beam, and a horizontal design point load of 20 kN acts at B. Design beam A–B using an IPE section in S275 steel for the ultimate limit states. End sections A and B may be assumed laterally braced by secondary beams.

Figure 1.1 Steel frame

1.2 Extracted Information from Figure

Figure 1.1:

Horizontal beam A–B has a span of 10 m, and vertical column B–C has a height of 5 m.

Beam A–B is supported at A and meets the column at B; the column is supported at its base C.

The uniformly distributed load p_Ed=12 kN/m acts vertically downward along beam A–B.

The concentrated load P_Ed=20 kN acts horizontally to the right at B.

The coordinate symbol shows the x direction upward, the z direction to the right, and the y direction perpendicular to the frame plane.

1.3 Additional Input Data

Adopt an IPE 450 section in S275 steel for both the beam and column. (This information is required to define the fixed section for verification while retaining the preliminary section selection.)

Adopt a support at A that restrains vertical translation and allows horizontal translation, and a pin at C that restrains both in-plane translations. (This information is required to define the elastic frame analysis unambiguously.)

For the elastic critical moment, neglect lateral bending and warping restraints at A and B and adopt k_z=k_w=1.0. (This information is required to define the lateral torsional buckling boundary conditions.)

2. Reference Solution

2.1 Internal Forces

An elastic analysis of the frame gives the internal force diagrams shown in Figure 2.1. The beam is subjected to the following design actions:

The design shear at B is V_Ed=70.0 kN, and the maximum bending moment along the beam is M_Ed=104.2 kNm.

Figure 2.1 Diagrams of internal forces

2.2 Cross Section Resistance to Bending and Shear

2.2.1 Preliminary Section Selection

A preliminary bending design, assuming a Class 1 or 2 section, gives:

According to Reference: EN 1993-1-1, Clause 6.2.5(2), Equation (6.13),

M_Ed=104.2 kNm≤(W_pl,yf_y)/(γ_M0)

W_pl,y≥(104.2×10^(6)×1.00)/(275)=378.9×10^(3) mm^(3)=378.9 cm^(3)

An IPE 270 with W_pl,y=484.0 cm^(3) satisfies this preliminary requirement. Because the open section is laterally braced only at its ends, lateral torsional buckling is expected to govern; therefore adopt an IPE 450.

2.2.2 Section and Material Properties

The relevant properties of the IPE 450 section are:

A=98.82 cm^(2), b=190 mm, h=450 mm

t_f=14.6 mm, t_w=9.4 mm, r=21 mm

I_z=1676 cm^(4), I_T=66.87 cm^(4)

I_w=791×10^(3) cm^(6), W_pl,y=1702 cm^(3)

For S275 steel:

f_y=275 MPa, E=210 GPa, G=81 GPa

Use the resistance factors applied in this example:

γ_M0=1.00, γ_M1=1.00

2.2.3 Cross Section Classification

According to Reference: EN 1993-1-1, Table 5.2,

ε=sqrt(235/275)=0.92

Web in bending:

(c)/(t_w)=(378.8)/(9.4)=40.3<72ε=72×0.92=66.2

Flange in compression:

(c)/(t_f)=(190/2−9.4/2−21)/(14.6)=4.7<9ε=9×0.92=8.3

The web and flange are Class 1. The section is therefore Class 1, and the bending resistance based on plastic capacity is verified.

2.2.4 Shear Resistance and Shear Buckling

The shear area of the IPE 450 is A_v=50.85 cm^(2). Conservatively take η=1.0.

According to Reference: EN 1993-1-1, Clause 6.2.6(2), Equation (6.18),

V_Ed=70.0 kN<V_pl,Rd=(A_vf_y)/(γ_M0sqrt(3))=(50.85×10^(2)×275)/(1.00sqrt(3))×10^(−3)=807.4 kN

According to Reference: EN 1993-1-1, Clause 6.2.6(6), Equation (6.22),

(h_w)/(t_w)=(420.8)/(9.4)=44.8<(72ε)/(η)=(72×0.92)/(1.00)=66.2

Shear resistance is adequate, and no separate shear buckling verification is required.

According to Reference: EN 1993-1-1, Clause 6.2.8(2),

V_Ed=70.0 kN<0.50V_pl,Rd=0.50×807.4=403.7 kN

No reduction in bending resistance due to shear is required.

2.3 Lateral Torsional Buckling Resistance

Use the general method in Clause 6.3.2.2. Neglect lateral bending and warping restraints at A and B when evaluating the critical moment.

According to Reference: EUR 27346 EN, Chapter 1, Equation (1.45); Boissonnade et al. (2006), moment-diagram coefficients,

M_cr=C_1(π^(2)EI_z)/(k_zL^(2))sqrt((k_z)/(k_w)^(2)(I_w)/(I_z)+(k_zL^(2)GI_T)/(π^(2)EI_z)+C_2z_g^(2))−C_2z_g

For the bending moment diagram in Figure 2.1:

C_1≈1.20, C_2≈0.70

L=10 m, k_z=k_w=1.0, z_g=h/2=225 mm

The load acts at the upper flange level, giving:

M_cr=133.4 kNm

According to Reference: EN 1993-1-1, Clause 6.3.2.2(1),

λ_LT=sqrt((W_yf_y)/(M_cr))=sqrt((1702×10^(3)×275)/(133.4×10^(6)))=1.87

Documentation Note: The source substitutes 355 MPa in the slenderness expression although the specified steel is S275 and the properties give f_y=275 MPa. The substitution is corrected to 275 MPa. The source result λ_LT=1.87 already corresponds to this corrected value, so the subsequent numerical results are unchanged.

For a rolled I section with h/b>2, the general method uses α_LT=0.34.

According to Reference: EN 1993-1-1, Clause 6.3.2.2, Tables 6.3 and 6.4,

Φ_LT=0.51+α_LTλ_LT−0.2+λ_LT^(2)

Φ_LT=0.51+0.341.87−0.2+1.87^(2)=2.53

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−λ_LT^(2)))=0.24

According to Reference: EN 1993-1-1, Clause 6.3.2.1(3), Equation (6.55),

M_b,Rd=χ_LTW_pl,y(f_y)/(γ_M1)=0.24×1702×10^(3)×(275)/(1.00)×10^(−6)=112.3 kNm

M_b,Rd=112.3 kNm>M_Ed=104.2 kNm, (M_Ed)/(M_b,Rd)=0.93

The IPE 450 in S275 steel is satisfactory.

Documentation Note: The source conclusion names an IPE 400 in S355, while the adopted section and all resistance calculations use an IPE 450 in S275. The conclusion is corrected to IPE 450 in S275. The resistance and utilization ratio are unchanged.

Lateral torsional buckling governs this beam design. The section sufficient for cross-sectional resistance, IPE 270, is appreciably smaller than the IPE 450 required for member buckling. The open I section is slender and has low lateral and torsional stiffness, with downward loading at the top flange. Intermediate lateral bracing would improve the design if it could be introduced.

