> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Hollow Sections; 4; printed pages 32–35; PDF pages 40–43

C049 Documentation

0. Case Information

Case ID: C049

Title: Laterally unrestrained beam

Source: SCI P374 – Steel Building Design Worked Examples Hollow Sections

Worked Example: 4

Source pages: Printed pp. 32–35; PDF pp. 40–43

1. Problem Definition

1.1 Problem Description

Consider the beam given in Example 3 but without lateral restraint, other than at the supports.

In addition to all the verifications for a restrained beam given in Example 3, a laterally unrestrained beam must be checked for lateral torsional buckling.

Lateral torsional buckling is usually the mode of failure for laterally unrestrained open section beams. Circular and square hollow sections are not usually susceptible to this failure mode, but, in unusual situations only, rectangular hollow sections which have a large slenderness λ_LT are susceptible to lateral torsional buckling.

Figure 1.1

The design aspect covered in this example is lateral torsional buckling.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

1.2 Extracted Information from Figure

Figure 1.1:

The beam is supported at both ends, with a span of 5000 mm between the support positions.

The concentrated transverse load F_d,2 acts downwards at mid-span, 2500 mm from each support.

The uniformly distributed transverse load F_d,1 acts downwards along the beam.

The bearing length at each end support is 75 mm.

The concentrated load is applied through a bearing length of 75 mm along the beam at mid-span.

1.3 Additional Input Data

Adopt a hot finished 250×150×16 RHS in S355 steel, with its 250 mm depth vertical. (This information is required to identify the section and bending axis for the lateral torsional buckling verification.)

Adopt permanent actions g_1=3 kN/m uniformly distributed and G_2=40 kN concentrated at mid-span; adopt variable actions q_1=3 kN/m uniformly distributed and Q_2=50 kN concentrated at mid-span. The variable actions are not due to storage and are not independent of each other; no other variable actions are considered. (This information is required to establish the design bending moment and its distribution.)

Adopt simply supported end conditions with effective length factors k=k_w=1.0. (This information is required to define the end conditions used in the elastic critical moment expression.)

Adopt sealing plates welded to the ends of the RHS. (This information is required to reproduce the referenced web resistance to transverse forces when confirming the beam adequacy.)

2. Reference Solution

2.1 Design Shear Force and Moments at Ultimate Limit State

The design shear force and bending moment diagrams at ULS are the same as in Example 3 and are shown in Figure 2.1.

According to Reference: SCI P374, Example 3, Actions and Design bending moments and shear forces at ultimate limit state, printed pages 22–24,

Figure 2.1

2.2 Section Properties

For a hot finished 250×150×16 RHS in S355 steel, the same section as in Example 3:

According to Reference: SCI P363,

h=250.0 mm, b=150.0 mm, t=16.0 mm

I_y=8880 cm^(4), I_z=3870 cm^(4)

W_pl,y=906 cm^(3), I_T=8870 cm^(4)

For buildings that will be built in the UK, the nominal values of the yield strength f_y and the ultimate strength f_u for structural steel should be those obtained from the product standard. Where a range is given the lowest nominal value should be used.

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For S355 steel and t≤16 mm:

According to Reference: BS EN 10210-1, Table A.3,

f_y=R_eH=355 N/mm^(2)

2.3 Material Properties

According to Reference: BS EN 1993-1-1, 3.2.6(1),

E=210000 N/mm^(2), G=81000 N/mm^(2)

2.4 Lateral Torsional Buckling

If the slenderness for lateral torsional buckling λ_LT is less than or equal to λ_LT,0 the effects of lateral torsional buckling may be neglected, and only cross-sectional verifications apply.

According to Reference: BS EN 1993-1-1, 6.3.2.2(4),

In the UK National Annex the value for rolled sections is:

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.17,

λ_LT,0=0.4

According to Reference: BS EN 1993-1-1, 6.3.2.2(1),

λ_LT=sqrt(W_yf_y/M_cr)

W_y=W_pl,y for Class 1 or 2 cross sections.

BS EN 1993-1-1 does not give an expression for the determination of the elastic critical buckling moment for lateral torsional buckling M_cr. Access Steel document SN003 presents expressions that may be used to determine it.

The general expression for doubly symmetrical sections is:

According to Reference: Access Steel document SN003,

M_cr=C_1(π^(2)EI_z)/(kL^(2))sqrt((k)/(k_w)^(2)(I_w)/(I_z)+(kL^(2)GI_T)/(π^(2)EI_z)+C_2z_g^(2))−C_2z_g

Where L is the member length between points of lateral restraint; z_g is the distance between the shear centre and the point of application of the transverse loading; k and k_w are effective length factors; and C_1 and C_2 are coefficients depending on the shape of the bending moment and the end restraint conditions.

Take k_w=1.0 unless advised otherwise, and k=1.0 for simply supported members.

For RHS the effects of warping I_w/I_z are negligible compared with the effects of torsion kL^(2)GI_T/π^(2)EI_z, so may be neglected when determining M_cr.

Also, the effect of applying the actions above or below the shear centre may be neglected for RHS sections, i.e. take z_g=0.

Therefore, the terms k/k_w^(2)I_w/I_z and C_2z_g may be removed and the following simplified expression used for RHS sections:

M_cr=C_1(π^(2)EI_z)/(kL^(2))sqrt((kL^(2)GI_T)/(π^(2)EI_z))

For the design bending moment shown in Figure 2.1:

According to Reference: Access Steel document SN003, Table 3.2,

C_1=1.127

M_cr=1.127(π^(2)×210000×3870×10^(4))/(1×5000^(2))sqrt((1×5000^(2)×81000×8870×10^(4))/(π^(2)×210000×3870×10^(4)))

M_cr=5411×10^(6) Nmm

Documentation Note: The source gives M_cr=5500×10^(6) Nmm. Its displayed substitution, using C_1=1.127, E=210000 N/mm^(2), G=81000 N/mm^(2), I_z=3870 cm^(4), I_T=8870 cm^(4) and L=5000 mm, gives approximately 5411×10^(6) Nmm. The result and the following slenderness denominator are corrected. The rounded λ_LT=0.24 and adequacy conclusion are unchanged.

According to Reference: BS EN 1993-1-1, 6.3.2.2(1),

λ_LT=sqrt((906×10^(3)×355)/(5411×10^(6)))=0.24

According to Reference: BS EN 1993-1-1, 6.3.2.2(4),

Since λ_LT<λ_LT,0, i.e. 0.24<0.4, the lateral torsional buckling effects are neglected and only cross-sectional verifications apply.

Since the cross-sectional verifications are satisfied in Example 3, the 250×150×16 RHS in S355 steel is adequate to be unrestrained between the supports shown in Figure 1.1.

According to Reference: SCI P374, Example 3, Cross-sectional resistance and Resistance of the web to transverse forces, printed pages 25–28,

2.5 Blue Book Approach

The verification given in Section 2.4 of this documentation could have been obtained from SCI publication P363. Page references in this subsection are to P363 unless otherwise stated.

2.5.1 Design Moment at Ultimate Limit State

Maximum design moment occurs at mid-span:

M_Ed=182 kNm

2.5.2 Cross Section Classification

Under bending about the major y–y axis the cross section is Class 1.

According to Reference: SCI P363, page D-87,

2.5.3 Lateral Torsional Buckling Resistance

The limiting length above which the lateral torsional buckling resistance should be verified is:

According to Reference: SCI P363, page D-87,

L_c=11.9 m

L=5 m<11.9 m

Therefore the lateral torsional buckling effects may be neglected.

