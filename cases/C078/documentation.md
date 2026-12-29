> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN / JRC96658; Section 4.4.4.3; printed pages 254–263; PDF pages 270–279

C078 Documentation

0. Case Information

Case ID: C078 Title: Cold-formed built-up column in compression and bending Source: EUR 27346 EN - Cold-formed Steel Design Essentials Worked Example: Section 4.4.4.3 Source pages: Printed pp. 254-263

1. Problem Definition

1.1 Background Information

Verify the adequacy of the specified cold-formed steel built-up column under combined compression and uniaxial bending. The member forms part of a pitched-roof cold-formed steel portal frame consisting of back-to-back lipped channel sections and bolted joints. The column bases are pinned, while the ridge and eave connections are rigid.

Basic Data

Height of column:

H=4,00 m

Span:

L=12,00 m

Bay:

T=4,00 m

Roof angle:

10^(∘)

The dimensions of one lipped channel section and the material properties are:

h=350 mm, b=96 mm, c=32 mm, r=3 mm

t_nom=3,0 mm, t=2,96 mm

Steel grade S350GD + Z

f_yb=350 N/mm^(2), E=210 000 N/mm^(2), ν=0,3

G=(E)/(21+ν)=81 000 N/mm^(2)

Partial factors

γ_M0=1,0, γ_M1=1,0, γ_G=1,35, γ_Q=1,50

Distributed loads applied to the frame:

self-weight of the structure (applied by the static computer program)

dead load – the roof structure: 0,20 kN/m^(2)

q_G=0,2×4,0=0,8 kN/m

snow load: 1,00 kN/m^(2)

q_s=1,00×4,00 kN/m

Figure 1.1

1.2 Figure Extracted Information

None.

The figure is retained for visual reference only; the frame geometry, loading, material and boundary conditions are defined in Section 1.1, while the governing design actions are provided explicitly in the Additional Information.

Additional Information:

First-order design actions from the source static analysis at the governing column section: axial compression force −44.82 kN and major-axis bending moment −68.95 kNm. (This information is required to reproduce the cross-section and member-stability checks consistently with the reference solution without re-analysing the complete portal frame.)

For member stability, the flexural buckling lengths about both principal axes and the torsional buckling length are all taken as 4.00 m. (This information is required to reproduce the flexural- and torsional-buckling checks consistently with the reference solution.)

For the elastic critical moment assessment, the 4.00 m member is idealised as simply supported under uniformly distributed transverse loading. (This information is required to reproduce the elastic critical moment and lateral-torsional buckling calculation consistently with the reference solution.)

2. Reference Solution

2.1 Uniform distributed load at the Ultimate Limit State

Only one load combination at the Ultimate Limit State was considered in the analysis. The uniform distributed load on the frame, according to §§2.3.1 (see Flowchart 2.1) is:

γ_Gq_G+γ_Qq_QT=1,35×0,2+1,50×1,00×cos10^(∘)×4≈7,00 kN/m

2.2 Properties of the gross cross-section

Area of gross cross-section:

A=3502 mm^(2)

Radii of gyration:

i_y=133,5 mm; i_z=45,9 mm

Second moment of area about strong axis y-y:

I_y=6240,4×10^(4) mm^(4)

Second moment of area about weak axis z-z:

I_z=737,24×10^(4) mm^(4)

Warping constant:

I_w=179274×10^(6) mm^(6)

Torsion constant:

I_t=10254,8 mm^(4)

2.3 Effective section properties of the cross-section

Effective area of the cross-section when subjected to compression only:

A_eff,c=1982,26 mm^(2)

Second moment of area of effective cross-section about strong axis y-y:

I_eff,y=5850,85×10^(4) mm^(4)

Effective section modulus in bending:

with respect to the flange in compression:

W_eff,y,c=319968 mm^(3)

with respect to the flange in tension:

W_eff,y,t=356448 mm^(3)

W_eff,y,min=minW_eff,y,c,W_eff,y,t=319968 mm^(3)

The built-up column has to be designed for the relevant values in N_Ed and M_y,Ed diagrams displayed in Figure 2.3, respectively i.e.:

– the axial force (compression): N_Ed=−44,82 kN

– the maximum bending moment: M_y,Ed=−68,95 kNm

Figure 2.3

2.4 Resistance check of the cross-section

The following criterion should be met:

(N_Ed)/(N_c,Rd)+(M_y,Ed+ΔM_y,Ed)/(M_cy,Rd,com)≤1

where:

N_c,Rd=A_efff_yb/γ_M0

M_cy,Rd,com=W_eff,comf_yb/γ_M0

ΔM_y,Ed=N_Ede_Ny

e_Ny – is the shift of the centroidal y-y axis; but as the cross-section is doubly symmetric:

e_Ny=0 §§3.8.9

The resistance check is:

(44,82×10^(3))/(1982×350/1,0)+(68,95×10^(6)+0)/(319968×350/1,0)=0,680<1  −OK

2.5 Buckling resistance check

Members which are subjected to combined axial compression and uniaxial bending should satisfy:

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1

where:

N_Rk=f_ybA_eff=350×1982=693,7×10^(3) N=693,7 kN

M_y,Rk=f_ybW_eff,y,min=350×319968=112×10^(6) Nmm=112 kNm

ΔM_y,Ed – additional moment due to the shift of the centroidal axes;

ΔM_y,Ed=0

χ=(1)/(ϕ+sqrt(ϕ^(2)−λ^(2))) but χ≤1,0

ϕ=0,51+αλ−0,2+λ^(2)

α – imperfection factor

The non-dimensional slenderness is:

λ=sqrt((A_efff_yb)/(N_cr))

N_cr – the elastic critical force for the relevant buckling mode

2.5.1 Determination of the reduction factors χ_y,χ_z,χ_T

Flexural buckling

λ_F=(L_cr)/(iλ_1)sqrt((A_eff)/(A))

The buckling length:

L_cr,y=L_cr,z=H=4000 mm

λ_1=πsqrt((E)/(f_yb))=πsqrt((210000)/(350))=76,95

Buckling about y-y axis

λ_y=(4000)/(133,5×76,95)sqrt((1982,26)/(3502))=0,293

α_y=0,21 – buckling curve a

ϕ_y=0,51+0,210,293−0,2+0,293^(2)=0,553

χ_y=(1)/(0,553+sqrt(0,553^(2)−0,293^(2)))=0,978

Buckling about z-z axis

λ_z=(4000)/(45,9×76,95)sqrt((1982,26)/(3502))=0,852

α_z=0,34 – buckling curve b

ϕ_z=0,51+0,340,852−0,2+0,852^(2)=0,974

χ_z=(1)/(0,974+sqrt(0,974^(2)−0,852^(2)))=0,692

Torsional buckling

N_cr,T=(1)/(i_0^(2))GI_t+(π^(2)EI_w)/(l_T^(2))

where:

i_0^(2)=i_y^(2)+i_z^(2)+y_0^(2)+z_0^(2)

y_0,z_0 – the shear centre coordinates with respect to the centroid of the gross cross-section:

y_0=z_0=0

i_0^(2)=133,5^(2)+45,9^(2)+0+0=19929,1 mm^(2)

l_T=H=4000 mm

The elastic critical force for torsional buckling is:

N_cr,T=(1)/(19929,1)81000×10254,8+(π^(2)×210000×179274×10^(6))/(4000^(2))

1206,96×10^(3) N

The non-dimensional slenderness is:

λ_T=sqrt((1982,26×350)/(1206,96×10^(3)))=0,758

α_T=0,34 – buckling curve b

ϕ_T=0,51+0,340,758−0,2+0,758^(2)=0,882

The reduction factor for torsional and flexural-torsional buckling is:

χ_T=(1)/(0,882+sqrt(0,882^(2)−0,758^(2)))=0,750

2.5.2 Determination of the reduction factor χ_LT

Lateral-torsional buckling

χ_LT=(1)/(ϕ_LT+sqrt(ϕ_LT^(2)−λ_LT^(2))) but χ_LT≤1,0

ϕ_LT=0,51+α_LTλ_LT−0,2+λ_LT^(2)

α_LT=0,34 – buckling curve b

The non-dimensional slenderness is:

λ_LT=sqrt((W_eff,y,minf_yb)/(M_cr))

M_cr – the elastic critical moment for lateral-torsional buckling

M_cr=C_1(π^(2)EI_z)/(L^(2))sqrt((I_w)/(I_z)+(L^(2)GI_t)/(π^(2)EI_z))

where C_1=1,77 for a simply supported beam under uniform loading

M_cr=268,27 kNm

Documentation Note: The source prints 282,27 kNm, whereas evaluation of the stated expression gives 268,27 kNm, which is also the value used in the subsequent lateral-torsional slenderness calculation. The value has therefore been corrected to 268,27 kNm. This correction does not change the subsequent results because the Reference Solution already uses the corrected value downstream.

λ_LT=sqrt((319968×350)/(268,27×10^(6)))=0,646

ϕ_LT=0,51+0,340,646−0,2+0,646^(2)=0,784

χ_LT=(1)/(0,784+sqrt(0,784^(2)−0,646^(2)))=0,814

2.5.3 Determination of interaction factors kyy and kzy – Method 1

k_yy=C_myC_mLT(μ_y)/(1−N_Ed/N_cr,y);  k_zy=C_myC_mLT(μ_z)/(1−N_Ed/N_cr,y)

where:

μ_y=(1−N_Ed/N_cr,y)/(1−χ_yN_Ed/N_cr,y);  μ_z=(1−N_Ed/N_cr,z)/(1−χ_zN_Ed/N_cr,z)

N_cr,y=(π^(2)EI_y)/(L_cr,y^(2))=8083,72×10^(3) N=8083,72 kN

N_cr,z=(π^(2)EI_z)/(L_cr,z^(2))=955×10^(3) N=955 kN

μ_y=1,00

μ_z=0,985

C_my=C_my,0+1−C_my,0(ε_ya_LT)/(1+ε_ya_LT);  C_mLT=C_my(a_LT^(2))/(sqrt(1−N_Ed/N_cr,z1−N_Ed/N_cr,T))

C_my,0=1+0,03(N_Ed)/(N_cr,y)=1+0,03×(44,82)/(8083,72)=1,0002

ε_y=(M_y,Ed)/(N_Ed)(A_eff)/(W_eff,y,min)=(68,95×10^(6))/(44,82×10^(3))×(1982,26)/(319968)=9,53

a_LT=1−(I_t)/(I_y)=1−(10254,8)/(6240,4×10^(4))=1

C_my=1,0002+1−1,0002×(sqrt(9,53)×1)/(1+sqrt(9,53)×1)=1

C_mLT=1^(2)×(1)/(sqrt(1−44,82/9551−44,82/1206,96))=1,090

The interaction factors are:

k_yy=C_myC_mLT(μ_y)/(1−N_Ed/N_cr,y)=1×1,090×(1)/(1−44,82/8083,72)=1,096

k_zy=C_myC_mLT(μ_z)/(1−N_Ed/N_cr,y)=1×1,090×(0,985)/(1−44,82/8083,72)=1,080

2.5.4 Buckling resistance check

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)

(44,82)/(0,978×693,7/1,0)+1,096×(68,95+0)/(0,814×112/1,0)=0,895<1  −OK

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)

(44,82)/(0,692×693,7/1,0)+1,080×(68,95+0)/(0,814×112/1,0)=0,910<1  −OK

As an alternative, the interaction formula may be used:

(N_Ed)/(N_b,Rd)^(0,8)+(M_Ed)/(M_b,Rd)^(0,8)≤1,0

χ=minχ_y;χ_z;χ_T=min0,978;0,692;0,750=0,692

N_b,Rd=(χA_efff_y)/(γ_M1)=(0,692×1982,26×350)/(1,00)=480,10×10^(3) N=480,10 kN

