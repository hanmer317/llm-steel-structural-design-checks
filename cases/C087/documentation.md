> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN JRC96658 Eurocodes Background and Applications Design of Steel Buildings; Chapter 1 Example 4; printed pages 57–59; PDF pages 73–75

C087 Documentation

0. Case Information

Case ID: C087

Title: Safety check of a beam with two lateral-restraint cases

Source: EUR 27346 EN JRC96658 Eurocodes Background and Applications Design of Steel Buildings

Worked Example: Chapter 1 Example 4

Source pages: Printed pp. 57–59; PDF pp. 73–75

1. Problem Definition

1.1 Problem Description

Safety check of a beam of the building illustrated in Figure 1.1 (along line E). The beam is composed by an IPE 600 at the central span with 9 m length. The lateral spans with 6 m length (the governing spans) are composed by a section IPE 400 in steel S355. For the lateral buckling check two cases are considered:

a beam with 6 m length, laterally braced only at the end support sections;

a beam with 6 m length, laterally braced at the end support sections and at mid-span section.

Figure 1.1

The internal forces diagrams (neglecting the axial force) are represented in Figure 1.2.

Figure 1.2

1.2 Extracted Information from Figure

In the checked left-hand end span, the bending-moment diagram M_y,Ed has a left-end ordinate of 93.7 kNm above the baseline, an interior maximum of 114.3 kNm below the baseline and a right-end ordinate of 111.4 kNm above the baseline. The lines connecting these ordinates are straight. The shear-force diagram V_z,Ed gives 75.9 kN above the baseline in the right-hand part of this span. This shear ordinate and the maximum bending-moment ordinate occur at different positions.

1.3 Additional Input Data

For the 6 m beam braced only at its ends, the support conditions correspond to the “standard case” and the load acts at upper-flange level. (This information is required because the support and load application conditions are needed to determine the elastic critical moment consistently.)

For the beam additionally braced at mid-span, the secondary beams prevent lateral displacement of the compressed flange and twisting at the braced sections; the load acts at laterally restrained sections. (This information is required because the restraint and load positions are needed to assess the 3 m segments consistently.)

The 114.3 kNm sagging maximum occurs at mid-span of the checked 6 m span, 3 m from its left end; the end moments are hogging. (This information is required because the position and signs of the bending moments are needed to define the moment diagrams for the unbraced lengths consistently.)

2. Reference Solution

2.1 Beam laterally braced only at the end support sections

2.1.1 Diagrams of internal forces

From Figure 1.2, the critical cross-section is the mid-span cross-section (left span). Hence, the design values are:

M_Ed=114.3 kNm,  V_Ed=75.9 kN.

Documentation Note: The source introduces both values immediately after naming the maximum-moment cross-section, although the 75.9 kN shear is a separate ordinate of the supplied shear diagram. The original conservative resistance checks use these magnitudes separately and remain unchanged. The input extraction distinguishes their locations rather than assigning both to the same section.

2.1.2 Cross section classification

Section IPE 400 in pure bending. The geometric characteristics of the section IPE 400 are:

A=84.46 cm^(2), b=180 mm, h=400 mm.

t_f=13.5 mm, t_w=8.6 mm, r=21 mm.

I_y=23130 cm^(4), i_y=16.55 cm, I_z=1318 cm^(4), i_z=3.95 cm.

I_T=51.08 cm^(4),  I_W=490×10^(3) cm^(6).

The mechanical properties of the steel S355 are f_y=355 MPa and E=210 GPa.

According to Reference: EN 1993-1-1, Table 5.2,

Web (internal part) in bending:

(c)/(t)=(331)/(8.6)=38.49<72ε=72×0.81=58.32.

Class 1.

Flange (outstand part) in compression:

(c)/(t)=(180/2−8.6/2−21)/(13.5)=4.79<9ε=9×0.81=7.29.

Class 1.

Hence, the IPE 400 cross-section, steel S355, in bending is Class 1.

2.1.3 Cross section verification

Bending resistance: for a Class 1 cross-section, the bending resistance is verified by the following condition:

M_Ed=114.3 kNm<W_pl,yf_y/γ_M0=1307×10^(−6)×355×10^(3)/1.00=464.0 kNm.

Verification of shear force: the shear area of the IPE 400 cross-section is given by A_v=42.69 cm^(2). Hence:

V_Ed=75.9 kN<V_c,Rd=V_pl,Rd=(42.69×10^(−4)×355×10^(3)/sqrt(3))/(1.00)=875.0 kN.

As

(h_w)/(t_w)=43.4<(72ε)/(η)=(72×0.81)/(1.00)=58.3

(conservatively taking η=1.0), it is not necessary to verify the shear buckling resistance of the web. Therefore the IPE 400 cross-section meets the requirements concerning shear force.

Bending-shear force interaction: as

V_Ed=75.9 kN<0.50V_pl,Rd=437.5 kN,

it is not necessary to reduce the bending resistance to account for the shear force.

2.1.4 Lateral torsional buckling resistance

Assuming the support conditions of the “standard case” and the loading applied at the upper flange level, the critical moment is obtained from Equation (1.45), with L=6.00 m, k_z=k_w=1.0, C_1=1.80, C_2=1.60 (Boissonnade et al., 2006) and z_g=200 mm.

According to Reference: EUR 27346 EN, Chapter 1, Equation 1.45; Boissonnade et al., 2006,

M_cr=164.7 kNm.

λ_LT=(W_yf_y)/(M_cr)^(0.5)=(1307×10^(−6)×355×10^(3))/(164.7)^(0.5)=1.68.

Since α_LT=0.34 for an I rolled section, with h/b>2 (in accordance with general method),

Φ_LT=0.51+α_LTλ_LT−0.2+λ_LT^(2)=2.16.

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−λ_LT^(2)))=(1)/(2.16+sqrt(2.16^(2)−1.68^(2)))=0.28.

The design buckling resistance is given by:

M_b,Rd=0.28×1307×10^(−6)×(355×10^(3))/(1.00)=129.9 kNm>M_Ed=114.3 kNm.

So, the safety with an IPE 400 (S355) is verified (utilization ratio = 114.3/129.9 = 0.88).

2.2 Beam laterally braced at the end support sections and at mid span section

2.2.1 Cross section resistance

Previous verifications are not changed.

2.2.2 Lateral torsional buckling resistance

If in addition the beam is laterally braced at the mid-span section by secondary beams (which prevent the lateral displacement of the compressed flange and consequently, the twist rotations), the lateral-torsional buckling behaviour is improved. The resistance to lateral-torsional buckling is performed for a beam segment with 3.00 m length, submitted to a linear bending moment diagram (M_Ed,left=−93.7 kNm and M_Ed,right=114.3 kNm), as shown in Figure 1.2. The critical moment of the beam is not aggravated by the loads applied at the upper flange, because these are applied at sections laterally restrained.

The elastic critical moment is given by Equation (1.45) (neglecting the continuity at mid-span cross-section) with L=3.00 m, k_z=k_w=1.0 and C_1=2.60 (from Table 1.20):

According to Reference: EUR 27346 EN, Chapter 1, Equation 1.45 and Table 1.20,

M_cr=1778.8 kNm.

λ_LT=(W_yf_y)/(M_cr)^(0.5)=(1307×10^(−6)×355×10^(3))/(1778.8)^(0.5)=0.51.

Since α_LT=0.34 for an I rolled section, with h/b>2 (in accordance with general method),

Φ_LT=0.51+α_LTλ_LT−0.2+λ_LT^(2)=0.68.

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−λ_LT^(2)))=(1)/(0.68+sqrt(0.68^(2)−0.51^(2)))=0.89.

The design buckling resistance is given by:

M_b,Rd=0.89×1307×10^(−6)×(355×10^(3))/(1.00)=412.9 kNm>M_Ed=114.3 kNm.

So, the safety with an IPE 400 (S355) is verified (utilization ratio = 114.3/412.9 = 0.28).

