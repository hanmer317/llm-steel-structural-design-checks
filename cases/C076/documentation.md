> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN / JRC96658; Section 4.4.2.3; printed pages 237–246; PDF pages 253–262

C076 Documentation

0. Case Information

Case ID: C076 Title: Internal wall stud in compression Source: EUR 27346 EN - Cold-formed Steel Design Essentials Worked Example: Section 4.4.2.3 Source pages: Printed pp. 237-242

1. Problem Definition

1.1 Background Information

Verify the adequacy of the specified internal wall stud in compression. The stud has pinned end conditions and is composed of two thin-walled cold-formed back-to-back lipped channel sections. The connection between the channels is assumed to be rigid, such as a welded connection. No restraints against buckling are applied between the ends.

Basic Data

Height of column:

H=3,0 m

Span of floor:

L=6,00 m

Spacing between floor joists:

S=0,6 m

Distributed loads applied to the floor:

dead load: 1,5 kN/m^(2), q_G=1,5×0,6=0,9 kN/m

imposed load: 3,0 kN/m^(2), q_Q=3,0×0,6=1,8 kN/m

Ultimate Limit State concentrated load from upper level and roof:

Q=7,0 kN

The dimensions of a lipped channel section and the material properties are:

h=150 mm, b=40 mm, c=15 mm, r=3 mm

t_nom=1,2 mm, t=1,16 mm

Steel grade S350GD+Z

f_yb=350 N/mm^(2), E=210000 N/mm^(2), ν=0,3

G=(E)/(21+ν)=81000 N/mm^(2)

γ_M0=1,0, γ_M1=1,0, γ_G=1,35, γ_Q=1,50

Figure 1.1

1.2 Figure Extracted Information

None.

The figure is retained for visual reference only; the Background Information in Section 1.1 independently provides the member geometry, loading, material and boundary conditions required for the subsequent design checks.

Additional Information:

None.

2. Reference Solution

2.1 Applied concentrated load at the Ultimate Limit State

Figure 2.1

The applied concentrated load on the internal wall stud (compression) at the Ultimate Limit State is:

Documentation Note: The source refers to the member as the “external column” in the ULS load calculation. This has been corrected to “internal wall stud” to match the stated design example. This correction is terminological only and does not affect the calculation or conclusion.

Documentation Note: The Basic Data specifies a floor span of 6.00 m, whereas the source substitutes 5.00 m in the ULS load calculation. The calculation and the affected downstream utilisation ratios have therefore been updated using the stated 6.00 m span. The verification route and adequacy conclusion are unchanged.

N_Ed=γ_Gq_G+γ_Qq_QL/2+Q

=1,35×0,9+1,50×1,80×6/2+7=18,75 kN

2.2 Properties of the gross cross-section

Area of gross cross-section:

A=592 mm^(2)

Radii of gyration:

i_y=57,2 mm, i_z=18 mm

Second moment of area about y-y:

I_y=1,936×10^(6) mm^(4)

Second moment of area about z-z:

I_z=19,13×10^(4) mm^(4)

Warping constant:

I_w=4,931×10^(8) mm^(6)

Torsion constant:

I_t=266 mm^(4)

2.3 Effective section properties of the cross-section

Effective area of the cross-section when subjected to compression only:

A_eff=322 mm^(2)

2.4 Resistance check of the cross-section

The following criterion should be met:

(N_Ed)/(N_c,Rd)≤1

where:

N_c,Rd=A_efff_yb/γ_M0

The cross-section is doubly symmetric and so the shift of the centroidal y-y axis is:

e_Ny=0

The resistance check is:

(18,75×10^(3))/(322×350/1,0)=0,166<1 −OK

2.5 Buckling resistance check

Members which are subjected to axial compression should:

(N_Ed)/(N_b,Rd)≤1

N_b,Rd=(χA_efff_y)/(γ_M1)

where χ is the reduction factor for the relevant buckling mode.

The non-dimensional slenderness is:

λ=sqrt((A_efff_yb)/(N_cr))

Determination of the reduction factors χ_y, χ_z, χ_T

Flexural buckling

λ_cr,F=(L_cr)/(iλ_1)sqrt((A_eff)/(A))

N_cr – the elastic critical force for the relevant buckling mode.

The buckling length:

L_cr,y=L_cr,z=H=3000 mm

λ_1=πsqrt((E)/(f_yb))=πsqrt((210000)/(350))=76,95

Buckling about y-y axis:

λ_y=(3000)/(57,2×76,95)sqrt((322)/(592))=0,503

α_y=0,21 – buckling curve a, §§4.2.1.2, Table 4.1

ϕ_y=0,51+0,210,503−0,2+0,503^(2)=0,658

χ_y=(1)/(0,658+sqrt(0,658^(2)−0,503^(2)))=0,924

Buckling about z-z axis:

λ_z=(3000)/(18×76,95)sqrt((322)/(592))=1,597

α_z=0,34 – buckling curve b, §§4.2.1.2, Table 4.1

ϕ_z=0,51+0,341,597−0,2+1,597^(2)=2,013

χ_z=(1)/(2,013+sqrt(2,013^(2)−1,597^(2)))=0,309

Torsional buckling:

N_cr,T=(1)/(i_0^(2))GI_t+(π^(2)EI_w)/(l_T^(2))

where:

i_0^(2)=i_y^(2)+i_z^(2)+y_0^(2)+z_0^(2)

y_0,z_0 – the shear centre coordinates with respect to the centroid of the gross cross-section:

y_0=z_0=0

i_0^(2)=57,2^(2)+18^(2)+0+0=3594 mm^(2)

l_T=H=3000 mm

The elastic critical force for torsional buckling is:

N_cr,T=(1)/(3594)81000×266+(π^(2)×210000×4,931×10^(8))/(3000^(2))=37,59×10^(3) N

The elastic critical force will be:

N_cr=N_cr,T=37,59 kN

The non-dimensional slenderness is:

λ_T=sqrt((322×350)/(37,59×10^(3)))=1,731

α_T=0,34 – buckling curve b

ϕ_T=0,51+0,341,731−0,2+1,731^(2)=2,258

The reduction factor for torsional buckling is:

χ_T=(1)/(2,258+sqrt(2,258^(2)−1,731^(2)))=0,270

χ_min=minχ_y;χ_z;χ_T=min0,924;0,309;0,270=0,270

N_b,Rd=(0,270×322×350)/(1,00)=30429 N=30,429 kN

(N_Ed)/(N_b,Rd)=(18,75)/(30,429)=0,616<1 −OK

