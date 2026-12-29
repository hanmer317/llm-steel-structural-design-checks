> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 2; printed pages 119–122; PDF pages 127–130

C101 Documentation

0. Case Information

Case ID: C101

Title: Welded I-section beam-column with lateral restraints

Source: Design Manual for Structural Stainless Steel 3rd Edition

Worked Example: Design Example 2

Source pages: Printed pp. 119–122; PDF pp. 127–130

1. Problem Definition

1.1 Problem Description

The beam-column to be designed is a welded I-section, simply supported at its ends. Minor axis buckling is prevented by lateral restraints. The inter-storey height is equal to 3.50 m. The column is loaded by a vertical single load with an eccentricity.

Fixed-design verification target: a bi-symmetric welded I-section 200 × 200 mm, with 6 mm flange and web thickness, grade 1.4401. The original trial-section selection and its calculations are retained in Section 2.

Figure 1.1

1.2 Extracted Information from Figure

The column has a hinged lower support and a lateral roller support at the upper end, separated by distance l. A downward compression force N_Ed acts at eccentricity e to the left of the column axis. The welded I-section measures 200 × 200 mm, with 6 mm web and flange thicknesses.

1.3 Additional Input Data

The load eccentricity is e=20 cm. (This information is required because the eccentricity is needed to determine the bending moment consistently with the axial load.)

Permanent and variable actions give a design compression force N_Ed=120 kN. (This information is required because the design force is needed to check axial compression and combined bending consistently.)

The weld thickness is a=3 mm. (This information is required because the weld thickness is needed to determine the clear plate widths for section classification and effective-section calculations consistently.)

2. Reference Solution

2.1 Structural analysis

Maximum bending moment occurs at the top of the column:

M_y,max,Ed=120×0.20=24 kNm.

2.2 Cross section properties

Try a bi-symmetric welded I-section 200 × 200, thickness = 6 mm, grade 1.4401.

Geometric properties:

b=200 mm, t_f=6 mm, h_w=188 mm, t_w=6 mm.

a=3 mm (weld thickness),  A_g=35.3 cm^(2).

W_el,y=259.1 cm^(3), W_pl,y=285.8 cm^(3).

I_y=2591.1 cm^(4),  i_y=8.6 cm.

2.3 Material properties

According to Reference: Design Manual for Structural Stainless Steel, Table 3.1 and Section 3.2.4,

0.2% proof stress = 220 N/mm². Take f_y=220 N/mm^(2).

E=200000 N/mm^(2),  G=76900 N/mm^(2).

2.4 Classification of the cross section

According to Reference: Table 4.2,

ε=1.01.

Web subject to compression:

(c)/(t)=(188−3−3)/(6)=30.3.

For Class 3, c/t≤30.7ε, therefore web is Class 3 (at least).

Outstand flange subject to compression:

(c)/(t)=(200/2−6/2−3)/(6)=(94)/(6)=15.7.

For Class 3, c/t≤11.0ε, therefore outstand flange is Class 4.

Therefore, overall classification of cross-section is Class 4.

2.5 Effective section properties

Calculate reduction factor ρ for welded outstand elements.

According to Reference: Equations 4.1c and 4.2,

ρ=(1)/(λ_p)−(0.242)/(λ_p^(2))≤1,  λ_p=(b/t)/(28.4εsqrt(k_σ)).

Where b=c=94 mm. Assuming uniform stress distribution within the compression flange,

According to Reference: Table 4.4,

ψ=(σ_2)/(σ_1)=1,  k_σ=0.43.

λ_p=(94/6)/(28.4×1.01×sqrt(0.43))=0.833.

ρ=(1)/(0.833)−(0.242)/(0.833^(2))=0.852.

b_eff=0.852×94=80.1 mm.

Calculate effective cross-section for compression only:

A_eff=A_g−41−ρct.

A_eff=35.3−41−0.852×94×6×10^(−2)=31.9 cm^(2).

Calculate effective cross-section for major axis bending:

A_eff=A_g−21−ρct.

A_eff=35.3−21−0.852×94×6×10^(−2)=33.6 cm^(2).

Taking area moments about the neutral axis of the gross cross-section, calculate the shift in the position of the neutral axis:

z′=(21−ρcth_w+t_f/2)/(A_eff).

z′=(21−0.852×94×6×188+6/2)/(33.6×10^(2))=4.8 mm.

Shifted in the direction away from the compression flange.

Calculate effective second moment of inertia for major axis bending:

I_y,eff=I_y−21−ρct(t^(2))/(12)+(h_w+t_f^(2))/(4)−z′^(2)A_eff.

I_y,eff=2591.1−21−0.852×94×6(6^(2))/(12)+(188+6^(2))/(4)×10^(−4)−4.8^(2)×33.6×10^(−2).

I_y,eff=2426.2 cm^(4).

And

W_eff,y=(I_y,eff)/(h_w/2+t_f+z′)=(2426.2)/(18.8/2+0.6+0.48)=231.5 cm^(3).

2.6 Resistance to major axis flexural buckling

According to Reference: Equations 5.2b, 5.3 and 5.4,

N_b,Rd=(χA_efff_y)/(γ_M1).

A_eff=31.9 cm^(2) for Class 4 cross-section subject to compression.

χ=(1)/(ϕ+sqrt(ϕ^(2)−λ^(2)))≤1.

ϕ=0.51+αλ−λ_0+λ^(2),  λ=sqrt((A_efff_y)/(N_cr)).

l=350 cm (buckling length is equal to actual length).

N_cr=(π^(2)EI)/(l^(2))=(π^(2)×200000×2591.1×10^(4))/(350^(2)×10^(2))×10^(−3)=4175.2 kN.

λ=sqrt((31.9×10^(2)×220)/(4175.2×10^(3)))=0.410.

According to Reference: Table 5.1,

Using imperfection factor α=0.49 and initial slenderness λ_0=0.2 for welded open sections, major axis bending,

ϕ=0.51+0.490.410−0.2+0.410^(2)=0.636.

χ=(1)/(0.636+sqrt(0.636^(2)−0.410^(2)))=0.891.

N_b,y,Rd=0.891×31.9×10^(2)×220×10^(−3)/1.1=568.46 kN.

2.7 Resistance to axial compression and uniaxial major axis moment

According to Reference: Section 5.5.2 and Equation 5.40,

(N_Ed)/(N_b,Rd,min)+(k_yM_y,Ed+N_Ede_Ny)/(β_W,yW_pl,yf_y/γ_M1)≤1.

β_W,y=(W_eff,y)/(W_pl,y)=(231.5)/(285.8)=0.810

for a Class 4 cross-section.

e_Ny is zero, due to the symmetry of the cross-section.

k_y=1.0+2λ_y−0.5(N_Ed)/(N_b,Rd,y)=1.0+20.410−0.5(120.0)/(568.46)=0.962.

1.2+2(N_Ed)/(N_b,Rd,y)=1.2+2(120)/(568.46)=1.62.

But 1.2≤k_y≤1.62, therefore k_y=1.2.

(120.0)/(568.46)+(1.2×24.0×10^(6))/(0.810×285.8×10^(3)×220/1.1)=0.833≤1.

Thus the member has adequate resistance.

