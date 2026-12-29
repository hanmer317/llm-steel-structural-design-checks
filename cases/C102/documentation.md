> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; Example 19; printed pages 201–206; PDF pages 209–214

C102 Documentation

0. Case Information

Case ID: C102

Title: Base plate nominally pinned

Source: SCI P364 Steel Building Design Worked Examples Open Sections

Worked Example: Example 19

Source pages: Printed pp. 201–206; PDF pp. 209–214

1. Problem Definition

1.1 Problem Description

Verify the adequacy of the base plate shown in Figure 1.1.

References are to BS EN 1993-1-8:2005, including its National Annex, unless otherwise stated.

Figure 1.1

The design aspects covered in this example are:

resistance of joint;

effective area of base plate;

thickness of base plate verification;

base plate welds.

1.2 Extracted Information from Figure

A 305 × 305 × 137 UKC column in S355 steel bears directly on a 600 × 600 × 35 mm S275 base plate. Fillet welds have an 8 mm leg length; the web-weld runs on either side of the web are each 100 mm long. The axial compression N_Ed acts downwards through the column, and V_Ed acts horizontally to the right at base-plate level.

1.3 Additional Input Data

The ULS design forces are N_Ed=2635 kN in compression and V_Ed=100 kN. (This information is required because the design actions are needed to establish the bearing area and weld demand consistently.)

The concrete grade is C25/30. (This information is required because the concrete strength is needed to determine the joint bearing resistance consistently.)

For the bearing-force dispersion model, assume that the foundation dimensions permit a distribution area A_c1=2.25A_c0, where A_c0 is the loaded area and A_c1 is the distribution area within the concrete. (This information is required because the assumed foundation dispersion area is needed to determine the concrete bearing-strength enhancement consistently.)

The grout characteristic strength is at least 0.2 times the concrete-foundation characteristic strength, and the grout thickness is at most 0.2 times the smallest base-plate width. (This information is required because these grout conditions are needed to apply the joint coefficient consistently.)

2. Reference Solution

2.1 Design forces at ULS

Design compression force acting in the column:

N_Ed=2635 kN.

Design shear force:

V_Ed=100 kN.

2.2 Joint details and section properties

According to Reference: SCI P363,

Column: 305 × 305 × 137 UKC in S355 steel.

h=320.5 mm, b=309.2 mm, t_w=13.8 mm.

t_f=21.7 mm, r=15.2 mm, A=174 cm^(2).

For buildings that will be built in the UK, the nominal values of the yield strength (f_y) and the ultimate strength (f_u) for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: BS EN 1993-1-1, NA.2.4; BS EN 10025-2, Table 7,

For S355 steel:

f_y=R_eH=345 N/mm^(2) 16 mm<t≤40 mm.

f_u=R_m=470 N/mm^(2) 3 mm≤t≤100 mm.

Base plate:

b_bp=600 mm, l_bp=600 mm, t_bp=35 mm.

For S275 steel:

f_y,bp=R_eH=265 N/mm^(2) 16 mm<t≤40 mm.

f_u,bp=R_m=410 N/mm^(2) 3 mm≤t≤100 mm.

Fillet welds: leg length 8 mm; throat a=5.7 mm.

2.3 Concrete

Grade of concrete below base plate is C25/30.

According to Reference: BS EN 1992-1-1, Table 3.1,

Characteristic cylinder strength f_ck=25 N/mm^(2); characteristic cube strength f_ck,cube=30 N/mm^(2).

According to Reference: BS EN 1992-1-1, 3.1.6(1) and UK National Annex, Table NA.1,

Design compressive strength of the concrete is determined from:

f_cd=(α_ccf_ck)/(γ_c).

Where α_cc=0.85 (for compression), γ_c=1.5 (for the persistent and transient design situation).

f_cd=(0.85×25)/(1.5)=14.2 N/mm^(2).

2.4 Partial factors for resistance

Structural steel:

According to Reference: BS EN 1993-1-1, NA.2.15,

γ_M0=1.0.

Weld:

According to Reference: BS EN 1993-1-8, UK National Annex, Table NA.1,

γ_M2=1.25.

2.5 Resistance of joint and effective area of base plate

Figure 2.5.1

According to Reference: BS EN 1993-1-8, 6.2.5(1),

The flange of an equivalent T-stub in compression is used to represent the design resistance of the concrete in bearing.

According to Reference: BS EN 1993-1-8, 6.2.5(7), Equation 6.6,

The design bearing strength of the joint is

f_jd=(β_jF_Rd,u)/(b_effl_eff).

Where β_j=2/3, assuming that the characteristic strength of the grout is not less than 0.2 times the characteristic strength of the concrete foundation and the thickness of the grout is not greater than 0.2 times the smallest width of the base plate.

b_eff and l_eff are shown in Figure 2.5.1.

F_Rd,u is the concentrated design resistance force given in BS EN 1992, where A_c0 is to be taken as b_effl_eff.

According to Reference: BS EN 1992-1-1, 6.7(2), Equation 6.63,

F_Rd,u=A_c0f_cdsqrt((A_c1)/(A_c0))≤3f_cdA_c0.

Where sqrt(A_c1/A_c0) accounts for the concrete bearing strength enhancement due to diffusion of the force within the concrete.

If the foundation dimensions are not known it is reasonable to assume that in most cases the foundation size relative to the size of the base plate (see Figure 2.5.2) will allow

sqrt(A_c1/A_c0)=1.5.

Note: As shown below, when sqrt(A_c1/A_c0)=1.5, f_jd=f_cd.

Guidance on the calculation of sqrt(A_c1/A_c0) is given in Annex A of the Access-steel document SN037a (available at www.access-steel.com).

Figure 2.5.2

Assume that the foundation size will allow the distribution of the load as shown in Figure 2.5.2, therefore,

sqrt(A_c1/A_c0)=1.5.

A_c0f_cdsqrt(A_c1/A_c0)=1.5A_c0f_cd.

As 1.5A_c0f_cd<3f_cdA_c0,

F_Rd,u=1.5A_c0f_cd.

Taking A_c0=b_effl_eff gives

F_Rd,u=1.5b_effl_efff_cd.

Therefore,

f_jd=(β_j1.5b_effl_efff_cd)/(b_effl_eff)=1.5β_jf_cd.

f_jd=1.5β_jf_cd=1.5×(2)/(3)f_cd=f_cd=14.2 N/mm^(2).

Making the design compression resistance of the joint (F_c,Rd) equal to the axial design force (N_Ed), the bearing area required is determined as:

A_eff=(N_Ed)/(f_jd)=(2635×10^(3))/(14.2)=185600 mm^(2).

The bearing area provided is approximately:

4c^(2)+p_colc+A.

c is defined in Figure 2.5.1.

A=17400 mm^(2), cross-sectional area of column.

According to Reference: SCI P363,

p_col=1820 mm, perimeter of the column taken from member property tables.

Taking the area provided to equal the area required gives:

4c^(2)+p_colc+A=185600 mm^(2).

4c^(2)+1820c+17400=185600 mm^(2).

Solving gives c=79 mm.

Verify that the T-stubs do not overlap for c=79 mm:

(h−2t_f)/(2)=(320.5−2×21.7)/(2)=139 mm.

As c<139 mm, the T-stubs do not overlap, therefore no allowance for overlapping is required.

Verify that the plan size of the base plate is adequate.

Width required is

b_eff=h+2c=320.5+2×79=478.5 mm.

Length required is

l_eff=b+2c=309.2+2×79=467.2 mm.

As both b_eff and l_eff are less than 600 mm, the plan size is adequate.

2.6 Thickness of base plate

Rearranging Equation (6.5) of BS EN 1993-1-8 gives the minimum thickness of the base plate.

According to Reference: BS EN 1993-1-8, Equation 6.5,

t=(c)/(sqrt(f_y/3f_jdγ_M0))=(79)/(sqrt(265/3×14.2×1))=31.6 mm.

31.6 mm < 35 mm.

Therefore the 600 × 600 × 35 mm S275 base plate is adequate.

2.7 Base plate welds

BS EN 1993-1-8 gives two methods for determining the strength of a fillet weld, the directional method (4.5.3.2) and the simplified method (4.5.3.3). Here the simplified method is used.

Documentation Note: The source introductory sentence labels these methods 6.5.3.2 and 6.5.3.3. The subsequent references and the methods in BS EN 1993-1-8 are 4.5.3.2 and 4.5.3.3; the cross-references are corrected. No numerical calculation changes.

Verify that

(F_w,Ed)/(F_w,Rd)≤1.0.

Where F_w,Ed is the design value of the weld force per unit length and F_w,Rd is the design weld resistance per unit length.

According to Reference: BS EN 1993-1-8, 4.5.3.3(2),

F_w,Rd=f_vw,da.

a is the throat thickness of the fillet weld = 5.7 mm (for a fillet weld with an 8 mm leg length).

According to Reference: BS EN 1993-1-8, Equation 4.4 and Table 4.1,

f_vw,d=(f_u/sqrt(3))/(β_wγ_M2).

f_u is the nominal ultimate tensile strength of the weaker part jointed. Therefore, f_u=f_u,bp=410 N/mm^(2). For S275 steel β_w=0.85.

f_vw,d=(410/sqrt(3))/(0.85×1.25)=223 N/mm^(2).

F_w,Rd=f_vw,da=223×5.7=1271.0 N/mm.

Here, in direct bearing the weld only needs to resist the shear force. Conservatively consider only the welds that run parallel to the applied shear.

L_w=length of weld−2×leg length=100−2×8=84 mm.

F_w,Ed=(V_Ed)/(2L_w)=(100×10^(3))/(2×84)=595 N/mm.

(F_w,Ed)/(F_w,Rd)=(595)/(1271)=0.47<1.

Therefore an 8 mm fillet weld of 100 mm along either side of the web is adequate.

