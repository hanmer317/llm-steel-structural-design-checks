> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Hollow Sections; Example 6; printed pages 45–54; PDF pages 53–62

C051 Documentation

0. Case Information

Case ID: C051 Title: Top chord in a lattice girder Source: SCI P374 - Steel Building Design: Worked Examples - Hollow Sections Worked Example: 6 Source pages: Printed pp. 45-54

1. Problem Definition

1.1 Problem Description

The top chord of the lattice girder shown in Figure 1.1 is laterally restrained at locations A, B and C. Verify the adequacy of a hot finished 150 × 150 × 5 SHS in S355 steel for this chord.

The design aspects covered in this example are:

Cross section classification

Cross-sectional resistance to combined shear, bending and axial compression

Buckling resistance for combined bending and axial compression

Welded-joint verification is outside the scope of this case.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The top chord is shown with three labelled locations A, B and C, with A-B = 1800 mm and B-C = 1800 mm.

Three downward concentrated design forces, F_A,d, F_B,d and F_C,d, act at locations A, B and C, respectively.

The member cross-section is a square hollow section, with overall dimensions h and b, wall thickness t, and the y-y and z-z axes identified.

Additional Information:

Source-supplied ULS actions and analysis results: F_A,d=F_B,d=F_C,d=22.4 kN; between A and C, N_Ed=525 kN; at B, M_Ed=10.1 kNm and V_Ed=11.2 kN. The bending-moment diagram is +10.1 kNm at A, -10.1 kNm at B and +10.1 kNm at C. (This information is required because these source-supplied actions and analysis results are needed to reproduce the downstream cross-section and member-stability checks without re-analysing the complete lattice girder, consistently with the reference solution.)

Flexural buckling lengths: L_y,cr=3600 mm, L_z,cr=1800 mm. (This information is required because these direction-dependent buckling lengths are needed to reproduce the member buckling resistance consistently with the reference solution.)

For the shear-buckling applicability check, conservatively take η=1.0. (This information is required because this case-specific parameter is needed to reproduce the shear-buckling applicability check consistently with the reference solution.)

2. Reference Solution

2.1 Design Values of Actions at Ultimate Limit State

Design concentrated force at A

F_A,d=22.4 kN

Design concentrated force at B

F_B,d=22.4 kN

Design concentrated force at C

F_C,d=22.4 kN

2.2 Design Moments and Forces at Ultimate Limit State

From analysis:

Compression force between A and C

N_Ed=525 kN

The design bending moments and shear force are shown in Figure 2.2.

Figure 2.2

The design bending moment (M_Ed) and corresponding design shear force (V_Ed) at B are:

M_Ed=10.1 kNm

V_Ed=11.2 kN

2.3 Section Properties

According to Reference: SCI P363.

For a hot finished 150 × 150 × 5.0 SHS in S355 steel:

Property | Symbol | Value

Depth of section | h | 150 mm

Width of section | b | 150 mm

Wall thickness | t | 5.0 mm

Second moment of area | I | 1000 cm⁴

Radius of gyration | i | 5.90 cm

Elastic modulus | W_el | 134 cm³

Plastic modulus | W_pl | 156 cm³

Area | A | 28.70 cm²

According to Reference: BS EN 1993-1-1, 3.2.6(1).

Modulus of elasticity

E=210000 N/mm^(2)

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4.

For buildings that will be built in the UK, the nominal values of the yield strength (f_y) and the ultimate strength (f_u) for structural steel should be those obtained from the product standard. Where a range is given the lowest nominal value should be used.

According to Reference: BS EN 10210-1, Table A.3.

For S355 steel and t≤16 mm

f_y=R_eH=355 N/mm^(2)

2.4 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2.

ε=sqrt((235)/(f_y))=sqrt((235)/(355))=0.81

The elastic stress distribution in a square hollow section under combined bending about one axis and compression can be sketched as shown in Figure 2.4. Therefore the classification of the section may be conservatively determined by using the class limits in the ‘part subject to compression’ section of Table 5.2 given in BS EN 1993-1-1.

Figure 2.4

Internal compression part (web)

c=h-3t=150-3×5=135 mm

(c)/(t)=(135)/(5)=27

The limiting value for Class 1 is

(c)/(t)≤33ε=33×0.81=26.73

According to Reference: BS EN 1993-1-1, Table 5.2.

The limiting value for Class 2 is

(c)/(t)≤38ε=38×0.81=30.78

26.73<27<30.78

Therefore, the cross section is Class 2 under combined bending and compression about the y-y axis shown in Figure 1.1.

2.5 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15.

γ_M0=1.0

γ_M1=1.0

2.6 Cross-sectional Resistance

2.6.1 Bending, Shear and Axial Force

At cross section B

According to Reference: BS EN 1993-1-1, 6.2.10(2).

If the design shear force (V_Ed) is less than 50% of the design plastic shear resistance (V_pl,Rd), allowance for the shear force on the resistance moment is not required, except where shear buckling reduces the section resistance.

According to Reference: BS EN 1993-1-1, 6.2.6(2), Eq. (6.18).

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)

A_v is the shear area and is determined as follows for an SHS.

According to Reference: BS EN 1993-1-1, 6.2.6(3)(f).

A_v=(Ah)/(b+h)=(2870×150)/(150+150)=1435.0 mm^(2)

V_pl,Rd=(1435355/sqrt(3))/(1.0)×10^(-3)=294 kN

Design shear force

V_Ed=11.2 kN

(V_pl,Rd)/(2)=(294)/(2)=147 kN

11.2 kN<147 kN

Therefore, the criterion is satisfied, subject to verification of shear buckling.

Verify whether shear buckling reduces the resistance

According to Reference: BS EN 1993-1-1, 6.2.6(6), Eq. (6.22).

The shear buckling resistance for webs should be verified according to Section 5 of BS EN 1993-1-5 if:

(h_w)/(t_w)>(72ε)/(η)

According to Reference: BS EN 1993-1-5, Figure 5.1.

h_w=h-2t=150-2×5=140 mm

η may be obtained from BS EN 1993-1-5 or conservatively taken as η=1.0.

t_w=t=5 mm

(h_w)/(t_w)=(140)/(5)=28.0

(72ε)/(η)=(72×0.81)/(1.0)=58.3

28.0<58.3

Therefore, the shear buckling resistance of the SHS web does not need to be verified.

The effect of the shear force on the resistance to combined bending and axial force does not need to be allowed for.

Combined bending and axial force

According to Reference: BS EN 1993-1-1, 6.2.9.1(1), Eq. (6.31).

For Class 1 and 2 cross sections, verify that:

M_Ed≤M_N,Rd

where:

M_N,Rd is the design plastic moment resistance reduced due to the axial force.

According to Reference: BS EN 1993-1-1, 6.2.9.1(5), Eq. (6.39).

Where fastener holes are not to be accounted for, the design moment resistance for the major axis (M_N,y,Rd) is determined from:

M_N,y,Rd=M_pl,y,Rd(1-n)/(1-0.5a_w)  but  M_N,y,Rd≤M_pl,y,Rd

According to Reference: BS EN 1993-1-1, 6.2.5(2), Eq. (6.13).

The design plastic moment resistance of the cross section about the major axis (M_pl,y,Rd) for Class 1 and 2 cross sections is determined from:

M_pl,y,Rd=(W_pl,yf_y)/(γ_M0)=(156×10^(3)×355)/(1.0)×10^(-6)=55 kNm

According to Reference: BS EN 1993-1-1, 6.2.9.1(5).

n=(N_Ed)/(N_pl,Rd)

According to Reference: BS EN 1993-1-1, Eq. (6.6).

N_pl,Rd is the design plastic resistance of the gross cross section:

N_pl,Rd=(Af_y)/(γ_M0)=(2870×355)/(1.0)×10^(-3)=1019 kN

n=(525)/(1019)=0.52

According to Reference: BS EN 1993-1-1, 6.2.9.1(5).

a_w=(A-2bt)/(A)  but  a_w≤0.5

a_w=(2870-2×150×5)/(2870)=0.48<0.5

Therefore,

a_w=0.48

According to Reference: BS EN 1993-1-1, Eq. (6.39).

M_N,Rd=(1-n)/(1-0.5a_w)M_pl,y,Rd=(1-0.52)/(1-0.5×0.48)×55=35 kNm

M_Ed=10.1 kNm<35 kNm

(M_Ed)/(M_N,Rd)=(10.1)/(35)=0.29<1.0

Therefore the resistance of the cross section at B to combined bending, shear and axial force is adequate.

By inspection, the resistance of the cross section at A and C is also adequate.

2.7 Buckling Resistance of Member

2.7.1 Combined Bending and Axial Compression

According to Reference: BS EN 1993-1-1, 6.3.3(2).

Cross-sectional resistance at the ends of the member (A and C) to combined bending, shear and axial force is satisfactory (see 6.7.1 above).

For combined bending and axial compression of the member, the following criteria should be satisfied.

According to Reference: BS EN 1993-1-1, Eq. (6.61).

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

According to Reference: BS EN 1993-1-1, Eq. (6.62).

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

For Class 1, 2 and 3 cross sections ΔM_y,Ed and ΔM_z,Ed are zero.

According to Reference: BS EN 1993-1-1, Table 6.7.

N_Rk=Af_y=2870×355×10^(-3)=1019 kN  for Class 1 and 2 cross sections

According to Reference: BS EN 1993-1-1, Table 6.7.

M_Rk=W_pl,yf_y  for Class 1 and 2 cross sections

As the section is square

M_z,Rk=M_y,Rk=156×10^(3)×355×10^(-6)=55 kNm

Calculation of reduction factors for buckling χ_y, χ_z and χ_LT

According to Reference: BS EN 1993-1-1, 6.3.1.2(1), Eq. (6.49).

For flexural buckling χ_y=χ

χ=(1)/(Φ+sqrt(Φ^(2)-λ^(2)))  but  χ≤1.0

where:

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Eq. (6.50).

λ=sqrt((Af_y)/(N_cr))=(L_cr)/(i)(1)/(λ_1)  For Class 1, 2 and 3 cross sections

The buckling lengths may be taken as the distance between restraints, therefore:

For buckling about y-y axis

L_y,cr=3600 mm

For buckling about the z-z axis

L_z,cr=1800 mm

λ_1=93.9ε=93.9×0.81=76.06

Buckling about the y-y axis:

λ_y=(3600)/(59.0)(1)/(76.06)=0.80

According to Reference: BS EN 1993-1-1, 6.3.1.2(1).

Φ_y=0.51+αλ_y-0.2+λ_y^(2)

According to Reference: BS EN 1993-1-1, Table 6.2.

For hot finished SHS in S355 steel use buckling curve ‘a’.

According to Reference: BS EN 1993-1-1, Table 6.1.

For curve ‘a’ the imperfection factor is

α=0.21

According to Reference: BS EN 1993-1-1, 6.3.1.2(1).

Φ_y=0.51+0.21×0.80-0.2+0.80^(2)=0.88

According to Reference: BS EN 1993-1-1, Eq. (6.49).

χ_y=(1)/(Φ_y+sqrt(Φ_y^(2)-λ_y^(2)))

χ_y=(1)/(0.88+sqrt(0.88^(2)-0.80^(2)))=0.80

0.80<1.0

Therefore,

χ_y=0.80

Buckling about the z-z axis:

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Eq. (6.50).

λ_z=(1800)/(59.0)(1)/(76.1)=0.40

According to Reference: BS EN 1993-1-1, 6.3.1.2(1).

Φ_z=0.51+0.21×0.40-0.2+0.40^(2)=0.60

According to Reference: BS EN 1993-1-1, Eq. (6.49).

χ_z=(1)/(Φ_z+sqrt(Φ_z^(2)-λ_z^(2)))

χ_z=(1)/(0.60+sqrt(0.60^(2)-0.40^(2)))=0.95

0.95<1.0

Therefore,

χ_z=0.95

Lateral torsional buckling

According to Reference: BS EN 1993-1-1, 6.3.2.1(2).

Square hollow sections are not susceptible to lateral torsional buckling.

Therefore,

χ_LT=1.0

Calculation of interaction factors k_yy, k_yz, k_zy and k_zz

According to Reference: BS EN 1993-1-1, 6.3.3(5).

For sections not susceptible to torsional deformation, use Table B.1 to determine the interaction factors k_yy, k_yz, k_zy and k_zz. However, for this example, the design bending moment about the minor axis is zero, therefore values for k_yz and k_zz are not required.

For Class 1 and 2 cross sections

According to Reference: BS EN 1993-1-1, Table B.1.

k_yy=C_my1+λ_y-0.2(N_Ed)/(χ_yN_Rk/γ_M1)

but

k_yy≤C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1)

According to Reference: BS EN 1993-1-1, Table B.3.

For bending about the y-y axis consider points braced in the z-z direction. Points A and C are braced in the z-z direction. Therefore, the following bending moment diagram between A and C needs to be considered when calculating C_my.

Figure 2.7.1

From the above bending moment diagram:

ψ=1.0

α_s=(M_s)/(M_h)=(-10.1)/(10.1)=-1.0

Therefore,

C_my=-0.8α_s≥0.4

C_my=-0.8×-1.0=0.8>0.4

Hence,

C_my=0.8

According to Reference: BS EN 1993-1-1, Table B.1.

k_yy=C_my1+λ_y-0.2(N_Ed)/(χ_yN_Rk/γ_M1)≤C_my1+(0.8N_Ed)/(χ_yN_Rk/γ_M1)

k_yy=0.81+0.8-0.2(525)/(0.8×1019/1.0)=1.11

C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1)=0.81+(0.8×525)/(0.8×1019/1.0)=1.21

1.11<1.21

Therefore,

k_yy=1.11

According to Reference: BS EN 1993-1-1, Eq. (6.61).

k_zy=0.6k_yy=0.6×1.11=0.67

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

(525)/(0.8×1019/1.0)+1.11×(10.1+0)/(1.0×55/1.0)+0=0.85<1.0

According to Reference: BS EN 1993-1-1, Eq. (6.62).

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

(525)/(0.95×1019/1.0)+0.67×(10.1+0)/(1.0×55/1.0)+0=0.67<1.0

As both criteria are satisfied, the buckling resistance of the member is adequate.

