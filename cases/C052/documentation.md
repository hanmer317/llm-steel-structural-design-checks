> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Hollow Sections; 7; printed pages 55–61; PDF pages 63–69

C052 Documentation

0. Case Information

Case ID: C052

Title: Column in simple construction

Source: SCI P374 – Steel Building Design Worked Examples Hollow Sections

Worked Example: 7

Source pages: Printed pp. 55–61; PDF pp. 63–69

1. Problem Definition

1.1 Problem Description

Verify the adequacy of the column shown in Figure 1.1 between levels A and B. The following assumptions may be made: the column is continuous and forms part of a structure of simple construction (simple construction is defined in the Access Steel document SN020); the column is nominally pinned at the base; and beams are connected to the column flange by flexible end plates.

Fixed-design verification target: hot finished 150 × 150 × 5 SHS in S355 steel, with the same section above and below B.

According to Reference: Access Steel, document SN020, definition of simple construction,

Figure 1.1 Column elevation and beam arrangement at B

References are to BS EN 1993-1-1:2005, including its UK National Annex, unless stated otherwise.

The design aspects covered are cross section classification and the simplified interaction criterion for combined axial compression and biaxial bending in Access Steel document SN048.

The ULS beam reactions are F_1,Ed=95 kN, F_2,Ed=130 kN and F_3,Ed=80 kN.

1.2 Extracted Information from Figure

Figure 1.1:

The column extends from the base at A through floor level B to level C.

The height between levels A and B is 3500 mm.

The elevation shows a beam meeting the column at B and lateral restraint symbols at that level.

The plan shows a square hollow column with beams 1 and 3 on opposite faces along the y–y line.

Beam 2 meets the adjacent face along the z–z line, perpendicular to beams 1 and 3.

The beam reactions are labelled F_1,Ed, F_2,Ed and F_3,Ed at their respective connections.

1.3 Additional Input Data

Adopt a height of 3.0 m between B and C and an upper-storey design compression N_1,Ed=165 kN. (This information is required to obtain the lower-storey compression and distribute the joint moments.)

Adopt lateral restraint in both directions at the floor levels and no intermediate lateral restraint between floors. (This information is required to define the physical restraint conditions and applicability of the simplified criterion; the buckling lengths are determined in Section 2.6.1.)

2. Reference Solution

2.1 Design Actions at ULS

F_1,Ed=95 kN, F_2,Ed=130 kN, F_3,Ed=80 kN

2.2 Design Force and Moments

2.2.1 Compression Force

The design compression in B–C is N_1,Ed=165 kN. The compression in A–B is:

N_Ed=N_1,Ed+F_1,Ed+F_2,Ed+F_3,Ed=165+95+130+80=470 kN

2.2.2 Moments Due to Eccentricity

For simple construction, beam reactions are assumed to act 100 mm from the column face. For the hot finished 150×150×5 SHS:

According to Reference: Access Steel, document SN005,

M_B,y,Ed=F_2,Ed(h)/(2)+100=130(150)/(2)+10010^(−3)=22.8 kNm

M_B,z,Ed=F_1,Ed−F_3,Ed(b)/(2)+100=95−80(150)/(2)+10010^(−3)=2.6 kNm

These moments are distributed between the column lengths above and below level B in proportion to their bending stiffness. For this purpose the stiffness is defined as the second moment of area about the appropriate axis divided by the storey height. Where the ratio of stiffness does not exceed 1.5, the moment may be shared equally between the columns above and below the joint. Here the ratio of stiffness is less than 1.5, therefore the moment may be distributed equally between the column lengths above and below the joint. However, to illustrate the other method, here the moment has been distributed based on the stiffness of the column above and below the joint.

As the section is continuous, the distribution of the moment is determined using storey heights. Storey A–B height is 3.5 m and Storey B–C height is 3.0 m. Therefore, the design bending moments acting on the column length between levels A and B are:

M_y,Ed=22.8(3)/(6.5)=10.5 kNm, M_z,Ed=2.6(3)/(6.5)=1.2 kNm

2.3 Section Properties

For the hot finished 150×150×5 SHS in S355:

According to Reference: SCI P363, section property tables,

h=b=150 mm, t=5.0 mm

I_y=I_z=1000 cm^(4), i_y=i_z=5.9 cm

W_el,y=W_el,z=134 cm^(3), W_pl,y=W_pl,z=156 cm^(3)

A=28.7 cm^(2)

According to Reference: BS EN 1993-1-1, Clause 3.2.6(1),

E=210000 N/mm^(2)

For buildings that will be built in the UK, the nominal values of the yield strength (fy) and the ultimate strength (fu) for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.4; BS EN 10210-1, Table A.3,

t≤16 mm: f_y=R_eH=355 N/mm^(2)

2.4 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2; SCI P374, Example 5,

ε=sqrt(235/355)=0.81

As shown in Example 5, the critical hollow-section criterion under combined compression and biaxial bending is the internal part in compression.

For the internal flange in compression:

c=b−3t=150−3×5=135 mm, c/t=135/5=27

33ε=26.73, 38ε=30.78

26.73<27<30.78

Therefore the cross section is Class 2 under combined biaxial bending and compression.

2.5 Partial Factors for Resistance

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.15,

γ_M0=γ_M1=1.0

2.6 Simplified Interaction Criterion

Clause 6.3.3(4) gives two expressions for members under combined bending and axial compression, as illustrated in Example 5. For columns in simple construction, separate cross section and buckling verifications may be replaced by the following criterion:

According to Reference: Access Steel, document SN048; SCI P374, Example 5,

(N_Ed)/(N_b,min,Rd)+(M_y,Ed)/(M_b,y,Rd)+1.5(M_z,Ed)/(M_cb,z,Rd)≤1.0

The criterion applies to hot rolled I or H sections or SHS; the section must be Class 1, 2 or 3 under compression; the bending moment diagrams must be linear; the column must be laterally restrained in both directions at each floor and unrestrained between floors; and the end moment ratios in EN 1993-1-1, Table B.3 must satisfy the limits in SN048, Tables 2.1 or 2.2.

Alternatively, for a nominally pinned base with ψ_y=ψ_z=0, satisfy the axial force ratio limit:

(N_Ed)/(N_b,y,Rd)≤0.83

Here the section is a Class 2 hot finished SHS and both moment ratios are zero because the base is nominally pinned. Determine the axial force ratio.

Figure 2.6 Bending moment diagrams in segment A–B

2.6.1 Axial Force Ratio

According to Reference: Access Steel, document SN048; BS EN 1993-1-1, Clause 6.3.1, Equations (6.47), (6.49) and (6.50),

N_b,y,Rd=(χ_yAf_y)/(γ_M1), χ_y=(1)/(Φ+sqrt(Φ^(2)−λ_y^(2)))≤1.0

λ_y=sqrt((Af_y)/(N_cr))=(L_cr)/(iλ_1), λ_1=93.9ε=93.9×0.81=76.1

L_cr,y=L_cr,z=3500 mm, λ_y=(3500)/(59×76.1)=0.78

For hot finished hollow sections in S355, use curve a with imperfection factor α=0.21.

According to Reference: BS EN 1993-1-1, Tables 6.2 and 6.1,

Documentation Note: The source associates Table 6.1 with selection of the buckling curve and Table 6.2 with the imperfection factor. These references are aligned to Table 6.2 for curve selection and Table 6.1 for the factor. Curve a and α=0.21 are unchanged.

Φ=0.51+αλ_y−0.2+λ_y^(2)=0.51+0.210.78−0.2+0.78^(2)=0.87

χ_y=(1)/(0.87+sqrt(0.87^(2)−0.78^(2)))=0.80

N_b,y,Rd=(0.80×2870×355)/(1.0)×10^(−3)=815 kN

(N_Ed)/(N_b,y,Rd)=(470)/(815)=0.58<0.83

All applicability criteria are met, so the simplified expression may be used.

2.6.2 Member Resistance Verification

The minimum axial buckling resistance is the lesser resistance about either axis. Since the section is square and both buckling lengths are equal:

N_b,min,Rd=N_b,y,Rd=N_b,z,Rd=815 kN

According to Reference: Access Steel, document SN048,

M_b,y,Rd=χ_LT(f_yW_pl,y)/(γ_M1), M_cb,z,Rd=(f_yW_pl,z)/(γ_M1)

Square hollow sections are not susceptible to lateral torsional buckling, so χ_LT=1.0.

M_b,y,Rd=1.0(355×156×10^(3))/(1.0)×10^(−6)=55 kNm

Since γ_M1=γ_M0:

M_cb,z,Rd=M_pl,z,Rd=(355×156×10^(3))/(1.0)×10^(−6)=55 kNm

(470)/(815)+(10.5)/(55)+1.5(1.2)/(55)=0.80<1.0

Therefore the resistance of the hot finished 150×150×5 SHS in S355 is adequate.

2.7 Blue Book Approach

The resistances calculated in Section 2.6 of this example could have been obtained from SCI publication P363. Page references in Section 2.7 are to P363 unless otherwise stated.

2.7.1 Forces and Moments at ULS

N_Ed=470 kN, M_y,Ed=10.5 kNm, M_z,Ed=1.2 kNm

2.7.2 Cross Section Classification

According to Reference: SCI P363, page D-186,

N_pl,Rd=1020 kN, n=(N_Ed)/(N_pl,Rd)=(470)/(1020)=0.46<1.0

The limiting value of n for Class 2 is 1.0. Therefore the section is at least Class 2 under combined compression and bending.

2.7.3 Simplified Interaction Criterion

According to Reference: Access Steel, document SN048,

(N_Ed)/(N_b,min,Rd)+(M_y,Ed)/(M_b,y,Rd)+1.5(M_z,Ed)/(M_cb,z,Rd)≤1.0

Both axial buckling resistances are equal because the section is square and both buckling lengths are equal. Since n=0.46<1.0, the tabulated resistances are valid.

Documentation Note: The source repeats the previously calculated ratio n=0.46 as 0.47. The earlier value is retained. The applicability conclusion is unchanged.

According to Reference: SCI P363, page D-187,

Linear interpolation for L_cr=3.5 m gives:

N_b,min,Rd=N_b,y,Rd=N_b,z,Rd=818 kN

Documentation Note: The source labels the axial buckling resistance 818 as kNm. The unit is corrected to kN. The resistance and interaction result are unchanged.

For square rolled hollow sections, M_b,y,Rd=M_c,Rd. Since γ_M1=γ_M0, M_cb,z,Rd=M_c,Rd also.

According to Reference: SCI P363, page D-186,

M_c,Rd=55.4 kNm

(470)/(818)+(10.5)/(55.4)+1.5(1.2)/(55.4)=0.80<1.0

The simplified criterion is satisfied, and the section resistance is adequate.

