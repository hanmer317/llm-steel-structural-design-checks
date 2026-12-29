> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 8; printed pages 155–160; PDF pages 163–168

C096 Documentation

0. Case Information

Case ID: C096

Title: Resistance of a stainless steel plate girder to concentrated loads

Source: Design Manual for Structural Stainless Steel, Third Edition

Worked Example: Design Example 8

Source pages: Printed pp. 155–160; PDF pp. 163–168

1. Problem Definition

1.1 Problem Description

An existing plate girder previously subjected to an evenly distributed load is to be refurbished and subjected to a concentrated load. Check whether it can resist the new load applied through a 12 mm thick plate. The girder is a simply supported I-section with the span shown in Figure 1.1. The top flange is laterally restrained.

Figure 1.1 Refurbished plate girder under a concentrated load

The documentation retains the methods, equation numbering and design basis of the Third Edition source, including its explicitly cited prEN 1993-1-5:2004 provisions.

1.2 Extracted Information from Figure

Figure 1.1:

A downward concentrated design load F_Ed=110 kN acts on the top flange at mid-span.

The load is 1250 mm from each support, giving a total span of 2500 mm.

The left support is shown as a pin and the right support as a roller. Vertical stiffeners are shown at the supports; no intermediate stiffener is drawn beneath the new load.

The I-section sketch shows a vertical web depth of 500 mm between horizontal flanges and a flange width of 200 mm.

1.3 Additional Input Data

Adopt hot rolled grade 1.4462, two 12×200 mm flanges, a 4×500 mm web, 12×98 mm support stiffeners, and 4 mm weld throat thickness. (This information is required to define the existing girder's section, material and welded details.)

2. Reference Solution

2.1 Structural Analysis and Material Data

V_Ed=F_Ed/2=110/2=55 kN

M_Ed=F_EdL/4=110×2.5/4=68.75 kNm

Use hot rolled grade 1.4462.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Table 3.1 and Section 3.2.4,

f_y=460 N/mm^(2), E=200000 N/mm^(2)

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Table 2.1,

γ_M0=γ_M1=1.1

2.2 Classification of the Cross Section

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Section 4.3 and Table 4.2,

ε=sqrt((235)/(460)(200)/(210))=0.698

For the web subject to bending:

(c)/(εt)=(500−2sqrt(2)×4)/(4×0.698)=175>74.8

The web is Class 4. For the compression flange:

(c)/(εt)=(200−4−2sqrt(2)×4)/(2×12×0.698)=11.0≤11.0

The compression flange is Class 3. The overall cross section is Class 4.

2.3 Resistance to Concentrated Force

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Section 5.4.4, Equation (5.24),

F_Ed≤F_Rd=f_ywL_efft_w/γ_M1, L_eff=χ_Fl_y

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (5.32) and (5.33),

χ_F=0.5/λ_F≤1.0, λ_F=sqrt(l_yt_wf_yw/F_cr)

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (5.25), (5.26a), (5.26b) and (5.27),

l_y=s_s+2t_f1+sqrt(m_1+m_2), m_1=(f_yfb_f)/(f_ywt_w)

m_2=0.02h_w/t_f^(2) for λ_F>0.5, m_2=0 for λ_F≤0.5

The stiff bearing length is conservatively twice the load-bearing plate thickness.

s_s=2×12=24 mm, m_1=(460×200)/(460×4)=50

m_2=0.02500/12^(2)=34.72 assuming λ_F>0.5

l_y=24+2×121+sqrt(50+34.72)=268.90 mm

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equation (5.34) and Figure 5.4, load situation type a,

F_cr=0.9k_FE(t_w^(3))/(h_w), k_F=6+2h_w/a^(2)

k_F=6+2500/2500^(2)=6.08

F_cr=0.9×6.08×200000(4^(3))/(500)×10^(−3)=140.08 kN

λ_F=sqrt((268.90×4×460)/(140.08×10^(3)))=1.88>0.5

The assumed branch is correct.

χ_F=0.5/1.88=0.266≤1.0, L_eff=0.266×268.90=71.53 mm

F_Ed=110 kN<F_Rd=(460×71.53×4)/(1.1×10^(3))=119.65 kN

Resistance exceeds the concentrated load.

2.4 Interaction of Transverse Force, Bending and Axial Force

The source checks concentrated load and bending interaction to prEN 1993-1-5:2004.

According to Reference: prEN 1993-1-5:2004, Equation (7.2),

0.8η_1+η_2≤1.4

According to Reference: prEN 1993-1-5:2004, Equation (4.14),

η_1=(N_Ed)/(f_yA_eff/γ_M0)+(M_Ed+N_Ede_N)/(f_yW_eff/γ_M0)≤1.0

According to Reference: prEN 1993-1-5:2004, Equation (6.14),

η_2=F_Ed/f_ywL_efft_w/γ_M1≤1.0

There is no applied axial force in this example.

2.4.1 Effective Cross-section Properties

The Class 3 flanges are fully effective. Reduce the compression part of the welded web using:

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (4.1a) and (4.2),

ρ=(0.772)/(λ_p)−(0.125)/(λ_p^(2))≤1, λ_p=(b/t)/(28.4εsqrt(k_σ))

b=d=500−2×4sqrt(2)=488.68 mm

Assume a linearly varying symmetric web stress distribution.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Table 4.3,

ψ=σ_2/σ_1=−1, k_σ=23.9

λ_p=(488.68/4)/(28.4×0.698sqrt(23.9))=1.26

ρ=0.772/1.26−0.125/1.26^(2)=0.534

b_eff=ρb_c=(ρb)/(1−ψ)=(0.534×488.68)/(1−−1)=130.48 mm

b_e1=0.4b_eff=52.19 mm, b_e2=0.6b_eff=78.29 mm

Measure e_i positively downwards from the upper flange centroid. The two flange centroids are at 0 and h_w+t_f=512 mm. The effective web strips adjacent to the top of the web and to its neutral-axis end have centroids b_e1+t_f/2 and h_w+t_f/2−b_e2/2. The tension half-web centroid is 0.75h_w+0.5t_f.

A_eff=i​A_i=2b_ft_f+b_e1t_w+b_e2t_w+h_w/2t_w=6321.92 mm^(2)

e_eff=(i​A_ie_i)/(A_eff)

e_eff=(b_ft_f0+b_ft_fh_w+t_f+b_e1t_wb_e1+t_f/2)/(A_eff)

+(b_e2t_wh_w+t_f/2−b_e2/2+h_w/2t_w0.75h_w+0.5t_f)/(A_eff)=266.44 mm

I_eff=i​I_i+i​A_ie_eff−e_i^(2)

I_eff=(2b_ft_f^(3)+t_wb_e1^(3)+t_wb_e2^(3)+t_wh_w/2^(3))/(12)

+b_ft_fe_eff^(2)+b_ft_fe_eff−h_w+t_f^(2)

+b_e1t_we_eff−b_e1+t_f/2^(2)

+b_e2t_we_eff−h_w+t_f/2−b_e2/2^(2)

+h_w/2t_we_eff−0.75h_w+0.5t_f^(2)=3.459×10^(8) mm^(4)

Documentation Note: In the second-moment expression, the source places the b_e2 strip at h_w+t_f+b_e2/2, although its preceding centroid expression places that compression strip at h_w+t_f−b_e2/2. The later plus sign is corrected to a minus sign. The reported I_eff=3.459×10^(8) mm^(4) already corresponds to the corrected position, so the numerical result and subsequent conclusions are unchanged.

2.4.2 Interaction Evaluation

W_eff=I_eff/e_eff+0.5t_f=1.270×10^(6) mm^(3)

η_1=(68.75×10^(6))/(460×1.270×10^(6)/1.1)=0.129

η_2=110/119.65=0.920

Documentation Note: The source later repeats concentrated-load resistance as 119.63 kN after reporting 119.65 kN. The denominator is aligned to the earlier 119.65 kN; the rounded utilisation 0.920 and conclusion are unchanged.

0.8η_1+η_2=0.8×0.129+0.920=1.023<1.4

The girder is adequate for interaction between the concentrated load and bending moment.

2.5 Shear Resistance

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Section 5.4.3,

For an unstiffened web, shear buckling requires checking when:

h_w/t_w≥52/ηε

h_w/t_w=500/4=125≥52/1.2×0.698=30.2

Shear buckling resistance must therefore be checked.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (5.12a), (5.12b), (5.13a), (5.13b) and (5.14),

V_b,Rd=V_bw,Rd+V_bf,Rd≤(ηf_ywh_wt_w)/(sqrt(3)γ_M1)

V_bw,Rd=(χ_wf_ywh_wt_w)/(sqrt(3)γ_M1)

χ_w=η=1.2 for λ_w≤0.60/η=0.5

χ_w=0.11+0.64/λ_w−0.05/λ_w^(2) for λ_w>0.5

λ_w=(h_w)/(86.4t_wε)=(500)/(86.4×4×0.698)=2.072>0.5

χ_w=0.11+0.64/2.072−0.05/2.072^(2)=0.407

Flange contribution could be used because the flanges are not fully utilised by bending. Its contribution is small and is conservatively omitted.

V_bf,Rd=0

V_bw,Rd=(0.407×460×500×4)/(1.1sqrt(3))×10^(−3)=196.53 kN>V_Ed=55 kN

Shear resistance is adequate.

2.6 Interaction of Shear and Bending

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equation (5.23),

If η_3≤0.5, bending and axial-force resistance need not be reduced for shear.

η_3=V_Ed/V_bw,Rd=55/196.53=0.280≤0.5

No shear–bending interaction check is required.

2.7 Concluding Remarks

The girder's resistance exceeds the imposed load for the checks shown. The vertical stiffeners at the supports have not been checked in this example. They should be checked by the procedure used in Design Example 7.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Design Example 7, transverse stiffener verification,

