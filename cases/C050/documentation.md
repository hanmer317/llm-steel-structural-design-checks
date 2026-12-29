> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Hollow Sections; Example 5; printed pages 36–44; PDF pages 44–52

C050 Documentation

0. Case Information

Case ID: C050 Title: SHS subject to combined compression and bi-axial bending Source: SCI P374 - Steel Building Design: Worked Examples - Hollow Sections Worked Example: 5 Source pages: Printed pp. 36-44

1. Problem Definition

1.1 Problem Description

Verify the adequacy of a hot finished SHS in S355 steel to resist the compression and bending about both axes shown in Figure 1.1.

The design aspects covered in this example are:

Cross section classification

Cross-sectional resistance to combined compression and bi-axial bending

Buckling resistance for combined compression and bi-axial bending using the verifications given in 6.3.3 of BS EN 1993-1-1

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The member has a length of 3500 mm and is subjected to a design axial compression force N_Ed acting at both ends.

The member is subjected to bending about both principal axes. The major-axis bending moment varies linearly from zero at one end to M_y,Ed at the other end, and the minor-axis bending moment varies linearly from zero at one end to M_z,Ed at the other end.

The cross-section is a square hollow section, with overall dimensions h and b, wall thickness t, and the y-y and z-z axes identified.

Additional Information:

ULS design actions: N_Ed=600 kN, M_y,Ed=20 kNm, and M_z,Ed=5 kNm. (This information is required because these design actions are needed to reproduce the cross-section and member-stability checks consistently with the reference solution.)

Section to be checked: hot-finished 150 × 150 × 6.3 SHS in S355 steel. (This information is required because the specified section is needed to reproduce the section properties, classification and resistance checks consistently with the reference solution.)

Major- and minor-axis buckling lengths: L_cr,y=L_cr,z=3500 mm. (This information is required because these buckling lengths are needed to reproduce the member buckling resistance consistently with the reference solution.)

2. Reference Solution

2.1 Design Force and Moments at Ultimate Limit State

Design compression force

N_Ed=600 kN

Design moment about the y-y axis (major axis)

M_y,Ed=20 kNm

Design moment about the z-z axis (minor axis)

M_z,Ed=5 kNm

2.2 Section Properties

According to Reference: SCI P363.

For a hot finished 150 × 150 × 6.3 SHS in S355 steel:

Property | Symbol | Value

Depth of section | h | 150 mm

Width of section | b | 150 mm

Wall thickness | t | 6.3 mm

Second moment of area | I | 1223 cm⁴

Radius of gyration | i | 5.85 cm

Elastic modulus | W_el | 163 cm³

Plastic modulus | W_pl | 192 cm³

Area | A | 35.8 cm²

According to Reference: BS EN 1993-1-1, 3.2.6(1).

Modulus of elasticity

E=210000 N/mm^(2)

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4.

For buildings that will be built in the UK, the nominal values of the yield strength (f_y) and the ultimate strength (f_u) for structural steel should be those obtained from the product standard. Where a range is given the lowest nominal value should be used.

According to Reference: BS EN 10210-1, Table A.3.

For S355 steel and t≤16 mm:

f_y=R_eH=355 N/mm^(2)

2.3 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2.

ε=sqrt((235)/(f_y))=sqrt((235)/(355))=0.81

An elastic stress distribution in a SHS under combined compression and biaxial bending can be sketched as shown in Figure 2.3. The classification of the section may be conservatively determined by using the limits in the ‘part subject to compression’ section of Table 5.2 given in BS EN 1993-1-1.

Figure 2.3

Internal compression part.

c=h-3t=150-3×6.3=131.1 mm

(c)/(t)=(131.1)/(6.3)=20.81

According to Reference: BS EN 1993-1-1, Table 5.2.

The most onerous limit is for Class 1, which is,

(c)/(t)≤33ε=33×0.81=26.73

20.81<26.73

Therefore, the cross section is Class 1 under combined compression and bi-axial bending.

2.4 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15.

γ_M0=1.0

γ_M1=1.0

2.5 Cross-sectional Resistance

2.5.1 Bending and Axial Force

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.9.1(1), Eq. (6.31).

M_Ed≤M_N,Rd

According to Reference: BS EN 1993-1-1, 6.2.9.1(6), Eq. (6.41).

For bi-axial bending, verify that:

(M_y,Ed)/(M_N,y,Rd)^(α)+(M_z,Ed)/(M_N,z,Rd)^(β)≤1.0

where:

M_N,Rd is the design plastic moment resistance reduced due to the axial force.

For a square hollow section:

M_N,Rd=M_N,y,Rd=M_N,z,Rd

According to Reference: BS EN 1993-1-1, 6.2.9.1(5).

Therefore, where fastener holes are not to be accounted for:

M_N,Rd=M_N,y,Rd=M_pl,y,Rd(1-n)/(1-0.5a_w)  but  M_N,y,Rd≤M_pl,y,Rd

According to Reference: BS EN 1993-1-1, 6.2.5(2), (6.13).

The design bending moment resistance of the cross section (M_pl,Rd) is:

M_pl,y,Rd=(W_pl,yf_y)/(γ_M0)=(192×10^(3)×355)/(1.0)×10^(-6)=68 kNm

According to Reference: BS EN 1993-1-1, 6.2.9.1(5).

n=(N_Ed)/(N_pl,Rd)

The design resistance of the cross section to compression (N_pl,Rd) is:

According to Reference: BS EN 1993-1-1, 6.2.3(2), Eq. (6.6).

N_pl,Rd=(Af_y)/(γ_M0)=(3580×355)/(1.0)×10^(-3)=1271 kN

According to Reference: BS EN 1993-1-1, 6.2.9.1(5).

n=(600)/(1271)=0.47

a_w=(A-2bt)/(A)  but  a_w≤0.5 for hollow sections

a_w=(3580-2×150×6.3)/(3580)=0.47<0.5

As 0.47<0.5,

a_w=0.47

According to Reference: BS EN 1993-1-1, 6.2.9.1(5).

M_N,y,Rd=M_pl,y,Rd(1-n)/(1-0.5a_w)=68×(1-0.47)/(1-0.5×0.47)=47 kNm

47 kNm<68 kNm=M_pl,y,Rd

Therefore,

M_N,Rd=M_N,y,Rd=47 kNm

According to Reference: BS EN 1993-1-1, 6.2.9.1(1), Eq. (6.31).

M_y,Ed=20 kNm<47 kNm

M_z,Ed=5 kNm<47 kNm

Therefore the cross-sectional resistance is satisfactory for each effect separately.

Combined resistance to bi-axial bending and axial force:

According to Reference: BS EN 1993-1-1, 6.2.9.1(6).

For SHS

α=β=(1.66)/(1-1.13n^(2))  but  α=β≤6

α=β=(1.66)/(1-1.13×0.47^(2))=2.21

2.21<6

Therefore,

α=β=2.21

According to Reference: BS EN 1993-1-1, 6.2.9.1(6), Eq. (6.41).

(M_y,Ed)/(M_N,y,Rd)^(α)+(M_z,Ed)/(M_N,z,Rd)^(β)≤1.0

(20)/(47)^(2.21)+(5)/(47)^(2.21)=0.16<1.0

Therefore, the cross-sectional resistance to combined compression and bending is adequate.

2.6 Buckling Resistance of Member

2.6.1 Combined Bending and Axial Compression

The following criteria should be satisfied.

According to Reference: BS EN 1993-1-1, Eq. (6.61).

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

According to Reference: BS EN 1993-1-1, Eq. (6.62).

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

where:

For Class 1, 2 and 3 cross sections ΔM_y,Ed and ΔM_z,Ed are zero.

For Class 1 cross sections

According to Reference: BS EN 1993-1-1, Table 6.7.

N_Rk=Af_y=3580×355×10^(-3)=1271 kN

M_z,Rk=M_y,Rk=W_pl,yf_y=192×10^(3)×355×10^(-6)=68 kNm

For square hollow sections with flexural buckling lengths that are equal about both axes:

χ_y=χ_z

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Eq. (6.49).

For flexural buckling

χ=(1)/(Φ+sqrt(Φ^(2)-λ^(2)))≤1.0

where:

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Eq. (6.50).

λ=sqrt((Af_y)/(N_cr))=(L_cr)/(i)(1)/(λ_1)  For Class 1, 2 and 3 cross sections

For this example it is assumed that the buckling length about both axes is:

L_cr=L=3500 mm

λ_1=93.9ε=93.9×0.81=76

λ=(3500)/(58.5)(1)/(76)=0.79

According to Reference: BS EN 1993-1-1, Table 6.2.

For a hot finished SHS in S355 steel, use buckling curve ‘a’.

According to Reference: BS EN 1993-1-1, Table 6.1.

For curve ‘a’ the imperfection factor is

α=0.21

According to Reference: BS EN 1993-1-1, 6.3.1.2(1).

Φ=0.51+αλ-0.2+λ^(2)=0.51+0.21×0.79-0.2+0.79^(2)=0.87

According to Reference: BS EN 1993-1-1, Eq. (6.49).

χ=(1)/(Φ+sqrt(Φ^(2)-λ^(2)))

χ=(1)/(0.87+sqrt(0.87^(2)-0.79^(2)))=0.81

0.81<1.0

Therefore,

χ=0.81

According to Reference: BS EN 1993-1-1, 6.3.2.1(2).

Square hollow sections are not susceptible to failure by lateral torsional buckling.

Therefore, the lateral torsional buckling reduction factor is:

χ_LT=1.0

For sections not susceptible to torsional deformation use Table B.1 to determine the interaction factors k_yy, k_zz, k_yz and k_zy.

According to Reference: BS EN 1993-1-1, Table B.1.

For Class 1 and 2 cross sections

k_yy=C_my1+λ_y-0.2(N_Ed)/(χ_yN_Rk/γ_M1)

but

k_yy≤C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1)

Figure 2.6.1

According to Reference: BS EN 1993-1-1, Table B.3.

From the bending moment diagrams for both the y-y and z-z axes ψ=0.

Therefore,

C_my=C_mz=C_mLT=0.6+0.4ψ≥0.4

C_my=C_mz=C_mLT=0.6>0.4

Therefore,

C_my=C_mz=C_mLT=0.6

According to Reference: BS EN 1993-1-1, Table B.1.

k_yy=C_my1+λ_y-0.2(N_Ed)/(χ_yN_Rk/γ_M1)

k_yy=0.61+0.79-0.2(600)/(0.81×1271/1.0)=0.81

but

k_yy≤C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1)

0.61+0.8(600)/(0.81×1271/1.0)=0.88

0.81<0.88

Therefore k_yy=0.81.

k_zy=0.6k_yy=0.6×0.81=0.49

By inspection of the formula given in Table B.1 it can be seen that for a SHS

k_zz=k_yy=0.81

k_yz=k_zy=0.49

According to Reference: BS EN 1993-1-1, Eq. (6.61).

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

(600)/(0.81×1271/1.0)+0.81×(20+0)/(1.0×68/1.0)+0.49×(5+0)/(68/1.0)=0.86<1.0

According to Reference: BS EN 1993-1-1, Eq. (6.62).

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

(600)/(0.81×1271/1.0)+0.49×(20+0)/(1.0×68/1.0)+0.81×(5+0)/(68/1.0)=0.79<1.0

Both criteria are met, therefore the buckling resistance of the hot finished SHS 150 × 150 × 6.3 in S355 steel is adequate.

