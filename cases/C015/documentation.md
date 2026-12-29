> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; 13; printed pages 139–149; PDF pages 147–157

C015 Documentation

0. Case Information

Case ID: C015

Title: Column in simple construction

Source: SCI P364 – Steel Building Design Worked Examples

Worked Example: 13

Source pages: Printed pp. 139–149; PDF pp. 147–157

1. Problem Definition

1.1 Problem Description

Design the column shown in Figure 1.1 in S275 steel between levels 1 and 2. The following assumptions may be made: the column is continuous and forms part of a structure of simple construction; the column is nominally pinned at the base; and beams are connected to the column by flexible end plates.

Fixed-design verification target: 203 × 203 × 46 UKC in S275 steel, with the same section above and below level 2.

Documentation Note: The source states that the beams connect to the column flange. Figure 13.1 shows beam 2 meeting a flange and beams 1 and 3 meeting opposite sides of the web; the later eccentricity expressions use h/2 and t_w/2, respectively. The connection wording is aligned to this arrangement. The beam reactions, moment arms and calculations are unchanged.

Figure 1.1 Column elevation and beam arrangement at level 2

References are to BS EN 1993-1-1:2005, including its UK National Annex, unless otherwise stated.

The design aspects covered are cross section classification and the simplified interaction criterion for combined axial compression and biaxial bending in Access Steel document SN048.

1.2 Extracted Information from Figure

Figure 1.1:

The column is continuous between levels 1, 2 and 3, with its base at level 1.

The height from level 1 to level 2 is 5000 mm, and the height from level 2 to level 3 is 3000 mm.

Beams meet the column at levels 2 and 3, and lateral restraint symbols are shown at level 2.

The plan at level 2 shows an I-section column, with beam 2 meeting the outside face of one flange.

Beams 1 and 3 meet opposite faces of the web and extend perpendicular to beam 2.

The reaction labels are F_1,d for beam 1, F_2,d for beam 2 and F_3,d for beam 3.

1.3 Additional Input Data

Adopt ULS beam reactions F_1,d=37 kN, F_2,d=147 kN and F_3,d=28 kN, and upper-storey compression N_2−3,Ed=377 kN. (This information is required to calculate the lower-storey design compression and eccentric moments.)

Adopt lateral restraint in both directions at each floor and no intermediate lateral restraint between floors. (This information is required to define the physical restraint conditions and applicability of the simplified criterion; the buckling lengths are determined in Sections 2.5.1 and 2.5.3.)

2. Reference Solution

2.1 Design Values of Combined Actions at ULS

F_1,d=37 kN, F_2,d=147 kN, F_3,d=28 kN

N_2−3,Ed=377 kN

2.1.1 Compression Force in Column 1–2

N_Ed=N_2−3,Ed+F_1,d+F_2,d+F_3,d=377+37+147+28=589 kN

2.1.2 Moments Due to Eccentricities

For columns in simple construction, assume the beam reactions act 100 mm from the column face. For the 203×203×46 UKC, the joint moments at level 2 are:

According to Reference: Access Steel, document SN005,

M_2,y,Ed=F_2,d(h)/(2)+100=147(203.2)/(2)+10010^(−3)=29.64 kNm

M_2,z,Ed=F_1,d−F_3,d(t_w)/(2)+100=37−28(7.2)/(2)+10010^(−3)=0.93 kNm

Distribute these moments between the column lengths above and below level 2 in proportion to bending stiffness. The same section in the 5 m lower storey and 3 m upper storey gives the lower-storey proportion 3/8:

M_y,Ed=29.64(3)/(8)=11.11 kNm, M_z,Ed=0.93(3)/(8)=0.35 kNm

There are no moments at level 1.

2.2 Section Properties

For the 203×203×46 UKC in S275:

According to Reference: SCI P363, section property tables,

h=203.2 mm, b=203.6 mm

t_w=7.2 mm, t_f=11.0 mm, r=10.2 mm, d=160.8 mm

I_z=1550 cm^(4), i_y=8.82 cm, i_z=5.13 cm

W_pl,y=497 cm^(3), W_pl,z=231 cm^(3)

I_w=0.143 dm^(6), I_T=22.2 cm^(4), A=58.7 cm^(2)

According to Reference: BS EN 1993-1-1, Clause 3.2.6(1),

E=210000 N/mm^(2), G≈81000 N/mm^(2)

For buildings that will be built in the UK, the nominal values of the yield strength (fy) and the ultimate strength (fu) for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.4; BS EN 10025-2, Table 7,

t≤16 mm: f_y=R_eH=275 N/mm^(2)

2.3 Partial Factors for Resistance

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.15,

γ_M0=γ_M1=1.0

2.4 Cross Section Classification

According to Reference: BS EN 1993-1-1, Table 5.2,

ε=sqrt(235/275)=0.92

Outstand of compression flange:

c=(b−t_w−2r)/(2)=(203.6−7.2−2×10.2)/(2)=88.0 mm

(c)/(t_f)=(88)/(11)=8.0<9ε=8.28

The flange in compression is Class 1.

Web subject to bending and compression:

c=d=160.8 mm, (c)/(t_w)=(160.8)/(7.2)=22.3

For the plastic stress distribution:

According to Reference: SCI P362, Table 5.1,

α=0.51+(N_Ed)/(f_yt_wd)=0.51+(589×10^(3))/(275×7.2×160.8)=1.4

The value is limited to −1<α≤1, so use α=1.0.

According to Reference: BS EN 1993-1-1, Table 5.2,

(c)/(t_w)≤(396ε)/(13α−1)=(396×0.92)/(13×1−1)=30.4

22.3<30.4

The web is Class 1 under bending and N_Ed=589 kN. Therefore the cross section is Class 1 under these actions.

2.5 Simplified Interaction Criterion

Clause 6.3.3(4) gives two expressions for combined bending and compression, as illustrated in Example 11. For columns in simple construction, these may be replaced by:

According to Reference: Access Steel, document SN048; SCI P364, Example 11,

(N_Ed)/(N_min,b,Rd)+(M_y,Ed)/(M_y,b,Rd)+1.5(M_z,Ed)/(M_z,cb,Rd)≤1.0

The column must be a hot rolled I or H section or an RHS, Class 1, 2 or 3 under compression, with linear moment diagrams about both axes. It must be laterally restrained in both directions at each floor and unrestrained between floors. Moment ratios as defined in Table B.3 must meet the limits in SN048, Tables 2.1 or 2.2.

Alternatively, for a nominally pinned base with ψ_y=ψ_z=0, satisfy the axial force ratio criterion:

According to Reference: Access Steel, document SN048, note to Table 2.1,

(N_Ed)/(N_y,b,Rd)≤0.83

Here the section is Class 1 and both moment ratios are zero because the base is nominally pinned. Determine the axial force ratio.

Figure 2.5 Bending moment diagrams between levels 1 and 2

2.5.1 Major-axis Axial Buckling Resistance

According to Reference: BS EN 1993-1-1, Clause 6.3.1, Equations (6.47), (6.49) and (6.50),

N_y,b,Rd=(χ_yAf_y)/(γ_M1), χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2)))≤1.0

Φ=0.51+αλ−0.2+λ^(2)

Documentation Note: The source prints a plus sign after 0.5 in the general expression for Φ. It is corrected to multiplication of the bracket, consistent with Equation (6.49) and the subsequent worked substitutions. The buckling factors and resistances are unchanged.

λ=sqrt((Af_y)/(N_cr))=(L_cr)/(iλ_1), λ_1=93.9ε=93.9×0.92=86.39

About the major y–y axis:

L_cr,y=5000 mm, λ_y=(5000)/(88.2×86.39)=0.66

h/b=203.2/203.6=1.0<1.2, t_f=11.0 mm<100 mm

According to Reference: BS EN 1993-1-1, Tables 6.2 and 6.1,

For S275, use buckling curve b about the y–y axis, with α_y=0.34.

Φ_y=0.51+0.340.66−0.2+0.66^(2)=0.80

χ_y=(1)/(0.80+sqrt(0.80^(2)−0.66^(2)))=0.80<1.0

N_y,b,Rd=(0.80×5870×275)/(1.0)×10^(−3)=1291 kN

(N_Ed)/(N_y,b,Rd)=(589)/(1291)=0.46<0.83

All applicability criteria are met, so the simplified expression may be used.

2.5.2 Required Member Resistances

According to Reference: Access Steel, document SN048,

N_min,b,Rd=min(χ_yAf_y)/(γ_M1),(χ_zAf_y)/(γ_M1)

M_y,b,Rd=χ_LT(f_yW_pl,y)/(γ_M1), M_z,cb,Rd=(f_yW_pl,z)/(γ_M1)

The major-axis axial buckling resistance is N_y,b,Rd=1291 kN. Determine the other resistances below.

2.5.3 Minor-axis Axial Buckling Resistance

About the minor z–z axis:

L_cr,z=5000 mm, λ_z=(5000)/(51.3×86.39)=1.13

Documentation Note: The source calls z–z the major axis in this buckling-length statement. It is corrected to the minor axis, consistent with i_z and the subsequent curve selection. The calculations are unchanged.

h/b=203.2/203.6=1.0<1.2, t_f=11.0 mm<100 mm

According to Reference: BS EN 1993-1-1, Tables 6.2 and 6.1,

For S275, use curve c about the z–z axis, with α_z=0.49.

Φ_z=0.51+0.491.13−0.2+1.13^(2)=1.37

χ_z=(1)/(1.37+sqrt(1.37^(2)−1.13^(2)))=0.47<1.0

N_z,b,Rd=(0.47×5870×275)/(1.0)×10^(−3)=759 kN

759 kN<1291 kN, N_min,b,Rd=759 kN

2.5.4 Major-axis Bending Buckling Resistance

For the UKC, use the rolled-section method in Clause 6.3.2.3.

According to Reference: BS EN 1993-1-1, Clause 6.3.2.3(1), Equation (6.57),

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−βλ_LT^(2)))≤1.0, χ_LT≤(1)/(λ_LT^(2))

Φ_LT=0.51+α_LTλ_LT−λ_LT,0+βλ_LT^(2)

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.17,

λ_LT,0=0.4, β=0.75, h/b=1.0<2

Use lateral torsional buckling curve b.

According to Reference: BS EN 1993-1-1, UK National Annex, NA.2.16, and Table 6.3,

α_LT=0.34

According to Reference: BS EN 1993-1-1, Clause 6.3.2.2(1),

λ_LT=sqrt((W_yf_y)/(M_cr))

For Class 1 or 2, W_y=W_pl,y. For a doubly symmetric section with normal end supports and a linear moment diagram:

According to Reference: Access Steel, document SN003,

M_cr=C_1(π^(2)EI_z)/(L^(2))sqrt((I_w)/(I_z)+(L^(2)GI_T)/(π^(2)EI_z))

Here L=5000 mm is the distance between lateral restraints. The coefficient C_1 depends on section properties, supports and the moment diagram.

According to Reference: Access Steel, document SN003, Table 3.1,

C_1=1.77

M_cr=1.77(π^(2)2100001550×10^(4))/(5000^(2))sqrt((1.43×10^(11))/(1550×10^(4))+(5000^(2)8100022.2×10^(4))/(π^(2)2100001550×10^(4)))×10^(−6)

M_cr=346.6 kNm

Documentation Note: The source reports M_cr=345.7 kNm for the displayed substitution. Retaining the stated section properties, C_1=1.77, E=210000 N/mm^(2) and G=81000 N/mm^(2) gives 346.6 kNm. The subsequent rounded slenderness remains 0.63, so the adopted buckling factors, resistance and interaction conclusion are unchanged.

λ_LT=sqrt((497×10^(3)×275)/(346.6×10^(6)))=0.63

Φ_LT=0.51+0.340.63−0.4+0.75×0.63^(2)=0.69

χ_LT=(1)/(0.69+sqrt(0.69^(2)−0.75×0.63^(2)))=0.90

1/λ_LT^(2)=1/0.63^(2)=2.52, 0.90<1.0<2.52

Therefore use χ_LT=0.90. Modify it for the bending moment distribution:

According to Reference: BS EN 1993-1-1, Clause 6.3.2.3(2), Equation (6.58); UK National Annex, NA.2.18,

χ_LT,mod=(χ_LT)/(f)≤1.0

f=1−0.51−k_c1−2λ_LT−0.8^(2)≤1.0, k_c=1/sqrt(C_1)

According to Reference: Access Steel, document SN002, Table 2.1,

For the diagram in Figure 2.5, ψ=0.0:

1/sqrt(C_1)=0.75, k_c=0.75

f=1−0.51−0.751−20.63−0.8^(2)=0.88

χ_LT,mod=0.90/0.88=1.02>1.0

Therefore cap χ_LT,mod at 1.0.

According to Reference: Access Steel, document SN048,

M_y,b,Rd=χ_LT,mod(W_pl,yf_y)/(γ_M1)=1.0(497×10^(3)×275)/(1.0)×10^(−6)=137 kNm

Documentation Note: The source changes the denominator to γ_M0 after first defining this buckling resistance with γ_M1. The earlier definition is retained consistently. Both factors are 1.0, so the resistance is unchanged.

2.5.5 Minor-axis Bending Resistance

According to Reference: Access Steel, document SN048,

M_z,cb,Rd=(W_pl,zf_y)/(γ_M1)=(231×10^(3)×275)/(1.0)×10^(−6)=64 kNm

2.5.6 Interaction Verification

(589)/(759)+(11.11)/(137)+1.5(0.35)/(64)=0.87<1.0

Therefore the member resistance is adequate.

2.6 Blue Book Approach

The design resistances may be obtained from SCI publication P363. Consider the 203 × 203 × 46 UKC in S275 steel. Page references in Section 2.6 are to P363 unless otherwise stated.

2.6.1 Design Moments and Compression

N_Ed=589 kN, M_y,Ed=11.11 kNm, M_z,Ed=0.35 kNm

2.6.2 Cross Section Classification

According to Reference: SCI P363, page C-166,

N_pl,Rd=1610 kN, n=(N_Ed)/(N_pl,Rd)=(589)/(1610)=0.37<1.0

Documentation Note: The source labels the denominator of n as N_pl,Ed although the given quantity is a plastic resistance. It is corrected to N_pl,Rd. The ratio is unchanged.

The Class 2 limiting ratio is 1.0; the section is at least Class 2 under bending and N_Ed=589 kN.

2.6.3 Simplified Interaction Criterion

The section meets the SN048 applicability criteria established in Section 2.5. The following may replace the two verifications in Clause 6.3.3(4).

According to Reference: Access Steel, document SN048,

(N_Ed)/(N_min,b,Rd)+(M_y,Ed)/(M_y,b,Rd)+1.5(M_z,Ed)/(M_z,cb,Rd)≤1.0

According to Reference: SCI P363, page C-167,

For L=5 m and n≤1.0:

N_b,y,Rd=1310 kN, N_b,z,Rd=762 kN, N_min,b,Rd=762 kN

The axial-and-bending table gives a conservative M_b,Rd=109 kNm based on C_1=1.0. A more exact value is obtained from the bending resistance table using C_1=1.77, established in Section 2.5.4.

Documentation Note: The source cites its nonexistent Section 13.8 for the SN048 applicability check and its Section 13.7 for C_1, although both are established in Section 13.6. These internal references are aligned to Sections 2.5 and 2.5.4 of this documentation. No numerical results change.

According to Reference: SCI P363, page C-78,

C_1=1.77, L=5 m: M_b,Rd=135 kNm

Since γ_M0=γ_M1 and a Class 2 plastic modulus may be used:

According to Reference: Access Steel, document SN048; SCI P363, page C-78,

M_z,cb,Rd=M_c,z,Rd=(W_pl,zf_y)/(γ_M0)=63.5 kNm

(589)/(762)+(11.11)/(135)+1.5(0.35)/(63.5)=0.86<1.0

Therefore the member resistance is adequate.

