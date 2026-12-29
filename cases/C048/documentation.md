> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Hollow Sections; 3; printed pages 22–31; PDF pages 30–39

C048 Documentation

0. Case Information

Case ID: C048

Title: Simply supported laterally restrained beam

Source: SCI P374 – Steel Building Design Worked Examples Hollow Sections

Worked Example: 3

Source pages: Printed pp. 22–31; PDF pp. 30–39

1. Problem Definition

1.1 Problem Description

The beam shown in Figure 1.1 is fully restrained laterally along its length. Verify the adequacy of a hot finished 250×150×16 RHS in S355 steel for this beam.

Figure 1.1

The design aspects covered in this example are:

Calculation of design values of actions for ULS and SLS.

Cross section classification.

Cross-sectional resistance: shear buckling, shear and bending moment.

Resistance of web to transverse forces.

Vertical deflection of beam at SLS.

References are to BS EN 1993-1-1:2005, including its National Annex, unless otherwise stated.

Permanent actions: uniformly distributed load g_1=3 kN/m and concentrated load G_2=40 kN.

Variable actions: uniformly distributed load q_1=3 kN/m and concentrated load Q_2=50 kN.

The variable actions given above are not due to storage and are not independent of each other. There are no other variable actions to be considered.

1.2 Extracted Information from Figure

Figure 1.1:

The beam is supported at both ends, with a span of 5000 mm between the support positions.

The concentrated transverse load F_d,2 acts downwards at mid-span, 2500 mm from each support.

The uniformly distributed transverse load F_d,1 acts downwards along the beam.

The bearing length at each end support is 75 mm.

The concentrated load is applied through a bearing length of 75 mm along the beam at mid-span.

1.3 Additional Input Data

Adopt sealing plates welded to the ends of the RHS. (This information is required to establish the end detail used in the web resistance to transverse forces.)

For SLS, consider only vertical deflection under variable actions, with a limit of L/360. The permanent actions occur during construction before brittle finishes are added. (This information is required to define the serviceability load case and acceptance limit.)

2. Reference Solution

2.1 Actions Loading

2.1.1 Permanent Actions

g_1=3 kN/m, G_2=40 kN

2.1.2 Variable Actions

q_1=3 kN/m, Q_2=50 kN

The variable actions are not due to storage and are not independent of each other. There are no other variable actions to be considered.

2.1.3 Partial Factors for Actions

For the design of structural members not involving geotechnical actions, the partial factors for ULS strength verifications should be obtained from Table A1.2(B). Note 2 allows the National Annex to specify different values for the partial factors.

According to Reference: BS EN 1990, A1.3.1(4) and Table A1.2(B),

According to Reference: UK National Annex to BS EN 1990, Table NA.A1.2(B),

γ_G=1.35, γ_Q=1.50, ξ=0.925

For this example the factor for the combination value of a variable action is:

According to Reference: UK National Annex to BS EN 1990, Table NA.A1.1,

ψ_0=0.7

2.1.4 Design Values of Combined Actions for Ultimate Limit State

BS EN 1990 presents two methods for determining the effects due to combination of actions for ULS resistance verification: expression (6.10) on its own, or the less favourable of expressions (6.10a) and (6.10b). Note 1 to Table NA.A1.2(B) in the UK National Annex allows either method to be used.

Note: The two methods are briefly discussed in the introductory text to this publication.

The second method using expressions (6.10a) and (6.10b) is used here. The design values are taken as the most onerous values obtained from the following expressions:

According to Reference: BS EN 1990, Table A1.2(B), Expressions (6.10a) and (6.10b),

γ_Gj,supG_j,sup+γ_Q,1ψ_0,1Q_1+γ_Q,iψ_0,iQ_i

ξγ_Gj,supG_j,sup+γ_Q,1Q_1+γ_Q,iψ_0,iQ_i

Here Q_i is not required as the variable actions are not independent of each other, and expression (6.10b) gives the more onerous value. The design values are:

Combination of uniformly distributed loads:

According to Reference: UK National Annex to BS EN 1990, Table NA.A1.2(B); BS EN 1990, Expression (6.10b),

F_d,1=ξγ_Gg_1+γ_Qq_1=0.925×1.35×3+1.5×3=8.2 kN/m

Combination of concentrated loads:

F_d,2=ξγ_GG_2+γ_QQ_2=0.925×1.35×40+1.5×50=125.0 kN

2.2 Design Bending Moments and Shear Forces at Ultimate Limit State

L=5000 mm

Maximum design bending moment occurs at mid-span:

M_Ed=F_d,1L^(2)/8+F_d,2L/4

M_Ed=8.2×5^(2)/8+125×5/4=182.0 kNm

Maximum design shear force occurs at the supports:

V_Ed=F_d,1L/2+F_d,2/2=8.2×5/2+125/2=83.0 kN

Design shear force at mid-span:

V_Ed,C=V_Ed−F_d,1L/2=83−8.2×5/2=62.5 kN

The design shear force and bending moment diagrams are shown in Figure 2.2.

Figure 2.2

2.3 Section Properties

For a hot finished 250×150×16 RHS in S355 steel:

According to Reference: SCI P363,

h=250.0 mm, b=150.0 mm, t=16.0 mm

I_y=8880 cm^(4), i_y=8.79 cm, i_z=5.80 cm

W_pl,y=906 cm^(3), A=115 cm^(2)

For buildings that will be built in the UK the nominal values of the yield strength f_y and the ultimate strength f_u for structural steel should be those obtained from the product standard. Where a range is given the lowest nominal value should be used.

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.4,

For S355 steel and t≤16 mm:

According to Reference: BS EN 10210-1, Table A.3,

f_y=R_eH=355 N/mm^(2)

2.4 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/f_y)=sqrt(235/355)=0.81

Internal part subject to bending, web:

c=h−3t=250−3×16=202 mm

c/t=202/16=12.63

The limiting value for Class 1 is:

c/t≤72ε=72×0.81=58.32

12.63<58.32

Therefore the internal part in bending is Class 1.

Internal part subject to compression, flange:

c=b−3t=150−3×16=102 mm

c/t=102/16=6.38

The limiting value for Class 1 is:

c/t≤33ε=33×0.81=26.73

6.38<26.73

Therefore the internal part in compression is Class 1. Therefore the section is Class 1 for bending about the y–y axis.

2.5 Partial Factors for Resistance

According to Reference: UK National Annex to BS EN 1993-1-1, NA.2.15,

γ_M0=1.0, γ_M1=1.0

2.6 Cross-sectional Resistance

2.6.1 Shear Buckling

The shear buckling resistance for webs should be verified according to Section 5 of BS EN 1993-1-5 if:

According to Reference: BS EN 1993-1-1, 6.2.6(6), Equation (6.22),

h_w/t_w>72ε/η

Take η=1.0, conservatively.

h_w=h−2t=250−2×16=218 mm

h_w/t_w=218/16=13.6

72ε/η=72×0.81/1.0=58.3

13.6<58.3

Therefore the shear buckling resistance of the web does not need to be verified.

2.6.2 Shear Resistance

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.6(1), Equation (6.17),

V_Ed/V_c,Rd≤1.0

For plastic design V_c,Rd is the design plastic shear resistance V_pl,Rd.

According to Reference: BS EN 1993-1-1, 6.2.6(2), Equation (6.18),

V_c,Rd=V_pl,Rd=A_vf_y/sqrt(3)/γ_M0

A_v is the shear area and is determined as follows for rolled RHS sections with the load applied parallel to the depth.

According to Reference: BS EN 1993-1-1, 6.2.6(3)(f),

A_v=Ah/b+h=11500×250/150+250=7187.5 mm^(2)

V_c,Rd=(7187.5355/sqrt(3))/(1.0)×10^(−3)=1473 kN

V_Ed=83.0 kN

V_Ed/V_c,Rd=83/1473=0.06<1.0

Therefore the shear resistance of the RHS is adequate.

2.6.3 Resistance to Bending

Verify that:

According to Reference: BS EN 1993-1-1, 6.2.5(1), Equation (6.12),

M_Ed/M_c,Rd≤1.0

At the point of maximum bending moment, mid-span, check whether the shear force will reduce the bending resistance of the section.

According to Reference: BS EN 1993-1-1, 6.2.8(2),

V_c,Rd/2=1473/2=736.5 kN

V_Ed,C=62.5 kN<736.5 kN

Therefore no reduction in bending resistance due to shear is required.

The design resistance for bending for Class 1 and 2 cross sections is:

According to Reference: BS EN 1993-1-1, 6.2.5(2), Equation (6.13),

M_c,Rd=M_pl,Rd=W_pl,yf_y/γ_M0

M_c,Rd=(906×10^(3)×355)/(1.0)×10^(−6)=322 kNm

M_Ed/M_c,Rd=182/322=0.57<1.0

Therefore the bending resistance is adequate.

2.7 Resistance of the Web to Transverse Forces

The design verification given in BS EN 1993-1-5 does not relate to closed hollow sections. Therefore, a method based on established practice is used. The design resistance of the web to transverse forces should be taken as the smaller of the bearing and buckling resistances of the web.

According to Reference: SCI P363,

Figure 2.7 End detail

As there are sealing plates welded to the ends of the RHS the bearing resistance of the webs may be determined from:

According to Reference: SCI P363, Section 9.2(a),

F_Rd,bearing=b_1+nk2tf_y/γ_M0

Where b_1 is the stiff bearing length; n=2 for end bearing or n=5 for continuous over bearing. Therefore:

b_1=75 mm, n=2, k=t=16 mm, f_y=355 N/mm^(2)

F_Rd,bearing=75+2×162×16×355/1.0×10^(−3)

F_Rd,bearing=1216 kN

The buckling resistance of the two webs is determined as follows:

According to Reference: SCI P363, derived from Section 9.2(b),

F_Rd,buckling=b_1+n_12tχf_y/γ_M0

Where b_1=75 mm, and n_1 is the length obtained by dispersion at 45^(∘) through half depth of the section.

n_1=h/2=250/2=125 mm, t=16 mm

According to Reference: BS EN 1993-1-1, 6.3.1.2(1),

χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2))), χ≤1.0

Φ=0.51+αλ−0.2+λ^(2)

λ=sqrt(λ^(2)f_y/π^(2)E)

λ=1.5(h−2t)/(t)sqrt(3)=1.5(250−2×16)/(16)sqrt(3)=35.4

λ=sqrt((35.4^(2)×355)/(π^(2)×210000))=0.46

Each web may be considered as a solid rectangular section. Therefore use buckling curve ‘c’.

According to Reference: BS EN 1993-1-1, Table 6.2 and Table 6.1,

α=0.49

According to Reference: BS EN 1993-1-1, 6.3.1.2(1),

Φ=0.51+0.490.46−0.2+0.46^(2)=0.67

χ=(1)/(0.67+sqrt(0.67^(2)−0.46^(2)))=0.86<1.0

Therefore χ=0.86.

F_Rd,buckling=75+1252×16×0.86×355/1.0×10^(−3)

F_Rd,buckling=1954 kN

Documentation Note: The source substitutes 135 N/mm^(2) in this line although the earlier yield strength is 355 N/mm^(2). The substitution is corrected to 355 N/mm^(2), which gives the source's 1954 kN result. The governing resistance and adequacy conclusion are unchanged.

Documentation Note: The source introduces this hand calculation by referring to welded flange plates, while its end-detail figure identifies a sealing plate and the later Blue Book calculation specifies no bottom flange plates. The wording here is limited to the displayed end detail and the two source calculation routes are retained separately. Both give buckling resistances above the bearing resistance, so bearing continues to govern.

F_Rd,bearing=1216 kN<F_Rd,buckling=1954 kN

Therefore the resistance of the two webs of the RHS to transverse forces is:

F_Rd=1216 kN

V_Ed/F_Rd=83/1216=0.07<1.0

The resistance of the web to transverse forces is adequate.

2.8 Vertical Deflection at Serviceability Limit State

A structure should be designed and constructed such that all relevant serviceability criteria are satisfied.

According to Reference: BS EN 1993-1-1, 7.1(1),

No specific requirements at SLS are given in BS EN 1993-1-1, 7.1; it is left for the project to specify the limits, associated actions and analysis model. Guidance on the selection of criteria is given in BS EN 1990, A.1.4.

For this example, the only serviceability limit state to be considered is vertical deflection under variable actions, because excessive deflection would damage brittle finishes added after the permanent actions have occurred. The limiting deflection is taken to be span/360, consistent with common design practice.

2.8.1 Design Values of Actions

The SLS partial factors on actions are taken as unity and expression (6.14a) is used to determine design effects. The variable actions are not independent, so no combination factors ψ_i are required. The combination values are:

According to Reference: BS EN 1990, A1.4.1(1) and Expression (6.14a),

F_d,1,ser=g_1+q_1, F_d,2,ser=G_2+Q_2

The permanent actions occur during construction, so only the variable actions need to be considered in the serviceability verification for the functioning of the structure.

According to Reference: BS EN 1990, A1.4.3(3),

F_d,1,ser=q_1=3.0 kN/m, F_d,2,ser=Q_2=50.0 kN

Therefore the vertical deflection is given by:

w=(1)/(EI_y)(5F_d,1,serL^(4))/(384)+(F_d,2,serL^(3))/(48)

According to Reference: BS EN 1993-1-1, 3.2.6(1),

E=210000 N/mm^(2)

w=(1)/(210000×8880×10^(4))(5×3×5000^(4))/(384)+(50×10^(3)×5000^(3))/(48)

w=8.3 mm

The vertical deflection limit is:

w_lim=L/360=5000/360=13.9 mm

8.3 mm<13.9 mm

Therefore the vertical deflection of the beam is satisfactory.

2.9 Blue Book Approach

The resistances calculated in Sections 2.6.2, 2.6.3 and 2.7 of this documentation could have been obtained from SCI publication P363. Page references in this subsection are to P363 unless otherwise stated.

2.9.1 Design Moments and Shear Forces at Ultimate Limit State

Maximum design bending moment occurs at mid-span:

M_Ed=182.0 kNm

Maximum design shear force occurs at the supports:

V_Ed=83.0 kN

Design shear force at mid-span:

V_Ed,C=62.5 kN

2.9.2 Cross Section Classification

Under bending about the major y–y axis the cross section is Class 1.

According to Reference: SCI P363, page D-87,

2.9.3 Cross-sectional Resistance

Shear resistance:

According to Reference: SCI P363, page D-87,

V_c,Rd=1470 kN

V_Ed/V_c,Rd=83/1470=0.06<1.0

Therefore the shear resistance is adequate.

Bending resistance:

V_c,Rd/2=1470/2=735 kN

V_Ed,C=62.5 kN<735 kN

Therefore the shear is low and:

M_c,y,Rd=322 kNm

M_Ed/M_c,y,Rd=182/322=0.57<1.0

Therefore the bending resistance is adequate.

2.9.4 Resistance of the Web to Transverse Forces at the End of the Beam

The Blue Book gives separate verifications for the bearing and buckling resistance of the webs.

Bearing resistance:

According to Reference: SCI P363, Section 9.2(a),

F_Rd,bearing=b_1C_2+C_1, b_1=75 mm

For end bearing:

According to Reference: SCI P363, page D-117,

C_1=364, C_2=11.4

F_Rd,bearing=75×11.4+364=1219 kN

Buckling resistance:

According to Reference: SCI P363, Section 9.2(b),

F_Rd,buckling=b_1C_2+C_1

Without welded flange plates to the bottom of the rolled hollow section:

According to Reference: SCI P363, page D-117,

C_1=1200, C_2=4.82

F_Rd,buckling=75×4.82+1200=1561 kN

F_Rd,bearing=1219 kN<F_Rd,buckling=1561 kN

Therefore the bearing resistance is critical.

F_Ed/F_Rd,bearing=83/1219=0.07<1.0

Note: The Blue Book (P363) does not include deflection values, so the SLS deflection verification must be carried out as in Section 2.8 of this documentation.

