> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 11; printed pages 111-124; PDF pages 119-132

C013 Documentation

0. Case Information

Case ID: C013

Title: Biaxial bending and compression of a Class 1/2 section

Source: SCI P364 - Steel Building Design: Worked Examples - Open Sections

Worked Example: 11

Source pages: Printed pp. 111-124; PDF pp. 119-132

1. Problem Definition

1.1 Problem Description

Verify the adequacy of a 203 × 203 × 46 UKC in S275 steel shown in Figure 1.1 to resist combined bending and compression.

The design aspects covered are:

Cross section classification

Cross-sectional resistance

Compression

Bending

Buckling resistance under bending and compression

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The member length shown is 5000 mm.

A design compression force of 590 kN acts axially at the two ends of the member.

The major-axis design bending moment is 30 kNm.

The minor-axis design bending moment is 1 kNm.

The figure identifies the major-axis and minor-axis bending directions.

The major-axis bending-moment diagram varies linearly from zero at one end to 30 kNm at the other.

The minor-axis bending-moment diagram varies linearly from zero at one end to 1 kNm at the other.

Additional Information:

Major- and minor-axis buckling lengths: L_y,cr=L_z,cr=5000 mm. (This information is required to reproduce the flexural-buckling verification consistently with the reference solution.)

2. Reference Solution

2.1 Design bending moments and compression force

Design bending moment about the y-y axis

M_y,Ed=30 kNm

Design bending moment about the z-z axis

M_z,Ed=1 kNm

Design compression force

N_Ed=590 kN

2.2 Section properties

According to Reference: SCI P363 - Steel Building Design: Design Data,

203 × 203 × 46 UKC in S275 steel

From section property tables:

Property | Symbol | Value

Depth | h | 203.2 mm

Width | b | 203.6 mm

Web thickness | t_w | 7.2 mm

Flange thickness | t_f | 11.0 mm

Root radius | r | 10.2 mm

Depth between fillets | d | 160.8 mm

Radius of gyration y-y axis | i_y | 8.82 cm

Radius of gyration z-z axis | i_z | 5.13 cm

Plastic modulus y-y axis | W_pl,y | 497 cm³

Plastic modulus z-z axis | W_pl,z | 231 cm³

Area | A | 58.7 cm²

According to Reference: BS EN 1993-1-1, 3.2.6(1),

Modulus of elasticity

E=210 000 N/mm^(2)

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For buildings that will be built in the UK, the nominal values of the yield strength (f_y) and the ultimate strength (f_u) for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: BS EN 10025-2, Table 7,

For S275 steel and t≤16 mm

f_y=R_eH=275 N/mm^(2)

2.3 Cross section classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt((235)/(f_y))=sqrt((235)/(275))=0.92

Outstand of compression flange

c=(b-t_w-2r)/(2)=(203.6-7.2-2×10.2)/(2)=88.0 mm

(c)/(t_f)=(88)/(11)=8

The limiting value for Class 1 is

(c)/(t_f)≤9ε=9×0.92=8.28

8<8.28

Therefore the flange is Class 1.

Web subject to bending and compression

c=d=160.8 mm

(c)/(t_w)=(160.8)/(7.2)=22.33

α=0.51+(N_Ed)/(f_yt_wd)=0.51+(590000)/(275×7.2×160.8)=1.43

but -1<α≤1

Therefore α=1.0

As α>0.5, the limiting value for Class 1 is

(c)/(t_w)≤(396ε)/(13α-1)=(396×0.92)/(13×1.0-1)=30.36

22.33<30.36

Therefore the web is Class 1 under bending and compression.

Therefore the cross section is Class 1 under bending and compression.

2.4 Partial factors for resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15,

γ_M0=1.0

γ_M1=1.0

2.5 Cross-sectional resistance

2.5.1 Compression resistance

According to Reference: BS EN 1993-1-1, 6.2.4(1),

Verify that:

(N_Ed)/(N_c,Rd)≤1.0

According to Reference: BS EN 1993-1-1, 6.2.4(2), Equation (6.10),

The design resistance of the cross section for compression is:

N_c,Rd=(Af_y)/(γ_M0)

(For Class 1, 2 and 3 cross sections)

N_c,Rd=(Af_y)/(γ_M0)=(5870×275)/(1.0)×10^(-3)=1614.3 kN

According to Reference: BS EN 1993-1-1, 6.2.4(1), Equation (6.9),

(N_Ed)/(N_c,Rd)=(590)/(1614.3)=0.37<1.0

Therefore the compression resistance of the cross section is adequate.

2.5.2 Resistance to bending

According to Reference: BS EN 1993-1-1, 6.2.9.1(6),

For members subject to biaxial bending verify that:

(M_y,Ed)/(M_N,y,Rd)^(α)+(M_z,Ed)/(M_N,z,Rd)^(β)≤1.0

According to Reference: BS EN 1993-1-1, 6.2.9.1(4),

For doubly symmetrical Class 1 and 2 I and H sections.

Consider whether an allowance needs to be made for the effect of the axial force on the plastic moment resistance.

For bending about the y-y axis – both criteria must be satisfied for the effect of the axial compression to be neglected.

N_Ed≤0.25×N_pl,Rd  and  N_Ed≤(0.5h_wt_wf_y)/(γ_M0)

0.25N_pl,Rd=0.25×1614.3=403.6 kN<590 kN

As this verification fails, the second verification does not need to be carried out.

Therefore the effect of the axial force needs to be allowed for in bending about the y-y axis.

For bending about the z-z axis - the effect of the axial force may be neglected when:

N_Ed≤(h_wt_wf_y)/(γ_M0)

h_w=h-2t_f=203.2-2×11.0=181.2 mm

(h_wt_wf_y)/(γ_M0)=(181×7.2×275)/(1.0)×10^(-3)=358.8 kN

N_Ed=590 kN>358.8 kN

Therefore the effect of the axial force needs to be allowed for in bending about the z-z axis.

According to Reference: BS EN 1993-1-1, 6.2.9.1(2),

The design plastic moment resistance for the major axis (y-y) is:

M_pl,y,Rd=(W_pl,yf_y)/(γ_M0)=(497×10^(3)×275)/(1.0)×10^(-6)=136.7 kNm

According to Reference: BS EN 1993-1-1, 6.2.9.1(2),

The design plastic moment resistance for the minor axis (z-z) is:

M_pl,z,Rd=(W_pl,zf_y)/(γ_M0)=(231×10^(3)×275)/(1.0)×10^(-6)=63.5 kNm

According to Reference: BS EN 1993-1-1, 6.2.9.1(5),

Design plastic moment resistance reduced due to the effects of the axial force may be found using the following approximations.

M_N,y,Rd=M_pl,y,Rd(1-n)/(1-0.5a) but M_N,y,Rd≤M_pl,y,Rd

where:

n=(N_Ed)/(N_pl,Rd)=(590.0)/(1614.3)=0.37

a=(A-2bt_f)/(A) but a≤0.5

a=(5870-2×203.6×11.0)/(5870)=0.24<0.5

M_N,y,Rd=M_pl,y,Rd(1-n)/(1-0.5a)=136.7×(1-0.37)/(1-0.5×0.24)=97.9 kNm

97.9 kNm<M_pl,y,Rd 136.7 kNm

Therefore,

M_N,y,Rd=97.9 kNm

As n>a

According to Reference: BS EN 1993-1-1, 6.2.9.1(5),

M_N,z,Rd=M_pl,z,Rd1-(n-a)/(1-a)^(2)=63.5×1-(0.37-0.24)/(1-0.24)^(2)=61.6 kNm

According to Reference: BS EN 1993-1-1, 6.2.9.1(6),

For biaxial bending of I and H sections

α=2

β=5n but β≥1.0

β=5×0.37=1.85>1.0

Then:

According to Reference: BS EN 1993-1-1, Equation (6.41),

(30)/(97.9)^(2)+(1.0)/(61.6)^(1.85)=0.09<1.0

Therefore the resistance to combined bending and axial force is adequate.

2.6 Buckling resistance

2.6.1 Buckling length

The buckling lengths may be taken as:

Major axis

L_y,cr=L=5000 mm

Minor axis

L_z,cr=L=5000 mm

2.6.2 Combined bending and compression

According to Reference: BS EN 1993-1-1, Equation (6.61),

Verify that:

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

And:

According to Reference: BS EN 1993-1-1, Equation (6.62),

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

where:

χ_y,χ_z are the reduction factors for flexural buckling about the major and minor axes

χ_LT is the reduction factor for lateral-torsional buckling

k_yy,k_yz,k_zz and k_zy are the interaction factors

According to Reference: BS EN 1993-1-1, Table 6.7,

For Class 1 cross sections:

N_Rk=Af_y=5870×275×10^(-3)=1614.3 kN

M_y,Rk=W_pl,yf_y=497×10^(3)×275×10^(-6)=136.7 kNm

M_z,Rk=W_pl,zf_y=231×10^(3)×275×10^(-6)=63.5 kNm

ΔM_y,Ed=0.0 kNm (section is not Class 4)

ΔM_z,Ed=0.0 kNm (section is not Class 4)

Reduction factor for flexural buckling

According to Reference: BS EN 1993-1-1, Equation (6.49),

The reduction factor for flexural buckling is determined from:

χ=(1)/(Φ+sqrt(Φ^(2)-λ^(2)))≤1.0

where:

Φ=0.51+αλ-0.2+λ^(2)

λ is the non-dimensional slenderness for flexural buckling

According to Reference: BS EN 1993-1-1, 6.3.1.3(1), Equation (6.50),

λ=sqrt((Af_y)/(N_cr))=(L_cr)/(i)(1)/(λ_1)  (For Class 1, 2 and 3 cross sections)

λ_1=93.9ε=93.9×0.92=86.39

According to Reference: BS EN 1993-1-1, Equation (6.50),

Flexural buckling about the minor axis (z-z)

λ_z=(L_cr)/(i_z)(1)/(λ_1)=(5000)/(51.3)(1)/(86.39)=1.13

According to Reference: BS EN 1993-1-1, Table 6.2,

The appropriate buckling curve depends on h/b and steel grade:

(h)/(b)=(203.2)/(203.6)=1.0<1.2,  t_f=11.0 mm<100 mm

Therefore, for S275, the buckling curve to consider for the z-z axis is ‘c’

According to Reference: BS EN 1993-1-1, Table 6.1,

For buckling curve ‘c’

α_z=0.49

According to Reference: BS EN 1993-1-1, 6.3.1.2(1),

Φ_z=0.51+α_zλ_z-0.2+λ_z^(2)

0.5×1+0.49×1.13-0.2+1.13^(2)=1.37

According to Reference: BS EN 1993-1-1, Equation (6.49),

χ_z=(1)/(Φ_z+sqrt(Φ_z^(2)-λ_z^(2)))=(1)/(1.37+sqrt(1.37^(2)-1.13^(2)))=0.47

0.47<1.0

Therefore,

χ_z=0.47

Buckling about the major axis (y-y)

According to Reference: BS EN 1993-1-1, Equation (6.50),

λ_y=(L_cr)/(i_y)(1)/(λ_1)=(5000)/(88.2)(1)/(86.39)=0.66

According to Reference: BS EN 1993-1-1, Table 6.2,

The appropriate buckling curve depends on h/b:

(h)/(b)=(203.2)/(203.6)=1.0<1.2,  t_f=11.0 mm<100 mm

Therefore, for S275, the buckling curve to consider for the y-y axis is ‘b’

According to Reference: BS EN 1993-1-1, Table 6.1,

For buckling curve ‘b’

α_y=0.34

According to Reference: BS EN 1993-1-1, 6.3.1.2(1),

Φ_y=0.51+α_yλ_y-0.2+λ_y^(2)

0.5×1+0.34×0.66-0.2+0.66^(2)=0.80

According to Reference: BS EN 1993-1-1, Equation (6.49),

χ_y=(1)/(Φ_y+sqrt(Φ_y^(2)-λ_y^(2)))=(1)/(0.80+sqrt(0.80^(2)-0.66^(2)))=0.80

0.8<1.0

Therefore,

χ_y=0.8

Reduction factor for lateral-torsional buckling

According to Reference: BS EN 1993-1-1, 6.3.2.3(1), Equation (6.57),

As a UKC is being considered, the method given in 6.3.2.3 for determining the reduction factor for lateral-torsional buckling (χ_LT) of rolled sections is used.

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)-βλ_LT^(2)))  but  χ_LT≤1.0 and χ_LT≤(1)/(λ_LT^(2))

where:

Φ_LT=0.51+α_LTλ_LT-λ_LT,0+βλ_LT^(2)

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.17,

λ_LT,0=0.4 and β=0.75

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.17,

The appropriate buckling curve depends on h/b:

(h)/(b)=1.0<2 therefore use curve ‘b’

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.16; BS EN 1993-1-1, Table 6.3,

For buckling curve ‘b’

α_LT=0.34

According to Reference: BS EN 1993-1-1, 6.3.2.2(1),

λ_LT=sqrt((W_yf_y)/(M_cr))

BS EN1993-1-1 does not give a method for determining the elastic critical moment for lateral-torsional buckling (M_cr). The approach given in SCI publication P362 is used to determine λ_LT.

It should be noted that the approach for determining λ_LT given in SCI P362 is conservative; other approaches that may be used are:

Determine M_cr from either:

Hand calculations

Software programmes e.g. ‘LTBeam’

Determine λ_LT using the more exact method.

According to Reference: SCI P362 - Steel Building Design: Concise Eurocodes, Section 5.6.2.1(5),

Using the P362 method:

λ_LT=(1)/(sqrt(C_1))0.9λ_zsqrt(β_w)

According to Reference: SCI P362 - Steel Building Design: Concise Eurocodes, Table 5.5,

Based on the bending moment diagram in Figure 1.1

(1)/(sqrt(C_1))=0.75

According to Reference: SCI P362 - Steel Building Design: Concise Eurocodes, Table 5.2,

λ_1=86  (for S275 Steel)

λ_z=(L_z)/(i_z)(1)/(λ_1)=(5000)/(51.3)(1)/(86)=1.13

For Class 1 and 2 sections

β_w=1.00

λ_LT=(1)/(sqrt(C_1))0.9λ_zsqrt(β_w)=0.75×0.9×1.13×1=0.76

According to Reference: BS EN 1993-1-1, 6.3.2.3(1),

Φ_LT=0.51+α_LTλ_LT-λ_LT,0+βλ_LT^(2)

0.5×1+0.34×0.76-0.4+0.75×0.76^(2)=0.78

According to Reference: BS EN 1993-1-1, Equation (6.57),

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)-βλ_LT^(2)))

χ_LT=(1)/(0.78+sqrt(0.78^(2)-0.75×0.76^(2)))=0.83

(1)/(λ_LT^(2))=(1)/(0.76^(2))=1.73

According to Reference: BS EN 1993-1-1, 6.3.2.3(2),

0.83<1.0<1.73

Documentation Note: The source prints 0.83 < 1.0 < 1.78 in this comparison. This has been corrected to 0.83 < 1.0 < 1.73 because (1)/(0.76^(2)) = 1.73. This correction does not affect χ_LT = 0.83 or the subsequent adequacy conclusion.

Therefore,

According to Reference: BS EN 1993-1-1, Equation (6.58),

χ_LT=0.83

To account for the bending moment distribution between restraints, χ_LT may be modified as follows:

χ_LT,mod=(χ_LT)/(f) but χ_LT,mod≤1.0

According to Reference: BS EN 1993-1-1, 6.3.2.3(2),

f=1-0.51-k_c1-2λ_LT-0.8^(2) but f≤1.0

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.18,

k_c=(1)/(sqrt(C_1))

Figure 2.6.2.1

For the above major axis bending moment diagram

ψ=0.0 therefore,

According to Reference: Access Steel SN002, Table 2.1,

k_c=(1)/(sqrt(C_1))=0.75

According to Reference: BS EN 1993-1-1, 6.3.2.3(2),

f=1-0.5×1-0.75×1-2×0.76-0.8^(2)=0.88

0.88<1.0

Therefore,

f=0.88

Thus,

According to Reference: BS EN 1993-1-1, Equation (6.58),

χ_LT,mod=(0.83)/(0.88)=0.94

0.94<1.0

Therefore,

χ_LT,mod=0.94

Interaction factors (k_yi & k_zi)

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.21,

The interaction factors are determined from either Annex A (method 1) or Annex B (method 2) of BS EN 1993-1-1. For doubly symmetric sections, the UK National Annex allows the use of either method.

Here the method given in Annex B is used, which is recommended for hand calculations.

Figure 2.6.2.2

According to Reference: BS EN 1993-1-1, Table B.3,

From the bending moment diagrams for both the y-y and z-z axes, ψ=0.0

Therefore

C_my=C_mz=C_mLT=0.6+0.4×0=0.6

For members susceptible to torsional deformations, the expressions given in Table B.2 should be used to calculate the interaction factors.

Factor k_yy

Table B.2 refers to the expression given in Table B.1.

For Class 1 and 2 sections.

According to Reference: BS EN 1993-1-1, Table B.1,

k_yy=C_my1+λ_y-0.2(N_Ed)/(χ_yN_Rk/γ_M1)≤C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1)

0.6×1+0.66-0.2(590)/(0.8×1614.3/1)=0.73

0.6×1+0.8×(590)/(0.8×1614.3/1)=0.82

0.73<0.82

Therefore

k_yy=0.73

Factor k_zz

Table B.2 refers to the expression given in Table B.1.

For Class 1 and 2 I sections.

According to Reference: BS EN 1993-1-1, Table B.1,

k_zz=C_mz1+2λ_z-0.6(N_Ed)/(χ_zN_Rk/γ_M1)≤C_mz1+1.4(N_Ed)/(χ_zN_Rk/γ_M1)

0.6×1+2×1.13-0.6(590)/(0.47×1614.3/1)=1.37

0.6×1+1.4×(590)/(0.47×1614.3/1)=1.25

1.37>1.25

Therefore,

k_zz=1.25

Factor k_yz

Table B.2 refers to the expression given in Table B.1.

For Class 1 and 2 sections.

k_yz=0.6k_zz=0.6×1.25=0.75

Factor k_zy

As λ_z>0.4

According to Reference: BS EN 1993-1-1, Table B.2,

k_zy=1-(0.1λ_z)/(C_mLT-0.25)(N_Ed)/(χ_zN_Rk/γ_M1)

≥1-(0.1)/(C_mLT-0.25)(N_Ed)/(χ_zN_Rk/γ_M1)

1-(0.1×1.13)/(0.6-0.25)(590)/(0.471614.3/1)=0.75

1-(0.1)/(0.6-0.25)(590)/(0.47×1614.3/1)=0.78

0.78>0.75

Therefore,

k_zy=0.78

Verification

Verify that:

According to Reference: BS EN 1993-1-1, Equation (6.61),

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

And:

According to Reference: BS EN 1993-1-1, Equation (6.62),

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1.0

According to Reference: BS EN 1993-1-1, Equation (6.61),

(590)/(0.8×1614.3/1)+0.73×(30)/(0.94×136.7/1)+0.75×(1)/(63.5/1)=0.64

According to Reference: BS EN 1993-1-1, Equation (6.62),

(590)/(0.47×1614.3/1)+0.78×(30)/(0.94×136.7/1)+1.25×(1)/(63.5/1)=0.98

As, 0.64 < 1.0 and 0.98 < 1.0

The buckling resistance of the 203 × 203 × 46 UKC in S275 steel under combined bending and compression is adequate.

