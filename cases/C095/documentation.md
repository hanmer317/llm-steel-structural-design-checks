> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 7; printed pages 149–154; PDF pages 157–162

C095 Documentation

0. Case Information

Case ID: C095

Title: Shear resistance of a stainless steel plate girder

Source: Design Manual for Structural Stainless Steel, Third Edition

Worked Example: Design Example 7

Source pages: Printed pp. 149–154; PDF pp. 157–162

1. Problem Definition

1.1 Problem Description

Design a plate girder with respect to shear resistance. The girder is a simply supported I-section with the span shown in Figure 1.1. Its top flange is laterally restrained. Verify the prescribed trial cross section in hot rolled stainless steel grade 1.4462.

Figure 1.1 Simply supported plate girder and its I-section

The documentation retains the methods, equation numbering and design basis of the Third Edition source; its references below are to that manual unless another standard is named.

1.2 Extracted Information from Figure

Figure 1.1:

A vertical downward concentrated design load F_Ed=440 kN acts at mid-span on the top flange.

The distance from the left support to the load is 1250 mm and from the load to the right support is 1250 mm, giving a total span of 2500 mm.

The left end is shown as a pinned support and the right end as a roller support.

Vertical transverse stiffeners are shown at both supports and at the load position. The spacing from each end stiffener to the middle stiffener is 1250 mm.

The cross-section sketch shows an I-section with a vertical web between two horizontal flanges. Its web depth is labelled h_w and its flange width is labelled b_f; numerical section dimensions are stated separately in the problem data.

1.3 Additional Input Data

Adopt two 12×200 mm flanges, a 4×500 mm web, 12×98 mm stiffener plates, and a weld throat thickness of 4 mm. (This information is required to define the fixed trial cross section and welded details.)

Adopt a pair of the stated stiffener plates, one on either side of the web, at each transverse stiffener location. (This information is required to define the two-sided stiffener cross section used in the resistance checks.)

2. Reference Solution

2.1 Structural Analysis and Material Data

V_Ed=F_Ed/2=440/2=220 kN

M_Ed=F_EdL/4=440×2.5/4=275 kNm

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

2.3 Shear Resistance

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Section 5.4.3,

For a vertically stiffened web, shear buckling resistance requires checking when:

h_w/t_w≥23/ηεsqrt(k_τ)

a/h_w=1250/500=2.5>1

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equation (5.16a),

k_τ=5.34+4h_w/a^(2)=5.34+4500/1250^(2)=5.98

The recommended parameter in EN 1993-1-4, as reported by the manual, is η=1.2.

h_w/t_w=125≥23/1.2×0.698sqrt(5.98)=32.7

Therefore shear buckling resistance must be checked.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (5.12a) and (5.12b),

V_b,Rd=V_bw,Rd+V_bf,Rd≤(ηf_ywh_wt_w)/(sqrt(3)γ_M1)

(1.2×460×500×4)/(sqrt(3)×1.1)×10^(−3)=579.47 kN

V_bw,Rd=(χ_wf_ywh_wt_w)/(sqrt(3)γ_M1)

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (5.13a), (5.13b) and (5.15),

χ_w=η=1.2 for λ_w≤0.60/η=0.5

χ_w=0.11+0.64/λ_w−0.05/λ_w^(2) for λ_w>0.5

λ_w=(h_w)/(37.4t_wεsqrt(k_τ))=(500)/(37.4×4×0.698sqrt(5.98))=1.958>0.5

χ_w=0.11+0.64/1.958−0.05/1.958^(2)=0.424

V_bw,Rd=(0.424×460×500×4)/(sqrt(3)×1.1)×10^(−3)=204.74 kN

Flange contribution may be used when the flanges are not fully utilised by bending. The resistance of a cross section consisting only of the flanges is:

M_f,Rd=12×200×(460)/(1.1)500+12×10^(−6)=513.86 kNm

M_f,Rd>M_Ed=275 kNm

The flanges may therefore contribute to shear buckling resistance.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equation (5.17),

V_bf,Rd=(b_ft_f^(2)f_yf)/(cγ_M1)1−(M_Ed)/(M_f,Rd)^(2)

c=a0.17+(3.5b_ft_f^(2)f_yf)/(t_wh_w^(2)f_yw), c/a≤0.65

c=12500.17+(3.5×200×12^(2)×460)/(4×500^(2)×460)=338 mm<0.65×1250=812 mm

V_bf,Rd=(200×12^(2)×460)/(338×1.1)1−275/513.86^(2)×10^(−3)=25.43 kN

V_b,Rd=204.74+25.43=230.17 kN<579.47 kN

V_Ed=220 kN<V_b,Rd=230.17 kN

2.4 Transverse Stiffeners

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Section 5.4.5,

Check crushing and flexural buckling with α=0.49 and λ_0=0.2. Use an effective section consisting of the stiffener plates and adjacent web strips, each 11εt_w wide. The transverse stiffener effective cross section is Class 3.

a/h_w=2.5≥sqrt(2)

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equation (5.37),

I_st≥0.75h_wt_w^(3)=0.75×500×4^(3)=24000 mm^(4)

Each 98 mm outstand plate has its centroid 49+2=51 mm from the web centreline.

b_s=11×0.698×4=30.712 mm

I_st=2(12×98^(3))/(12)+12×98×51^(2)+2(b_s4^(3))/(12)≈8.00×10^(6) mm^(4)

The required stiffness is satisfied.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equation (4.25),

N_c,Rd=A_sf_y/γ_M0

A_s=2×12×98+211εt_wt_w=2597.70 mm^(2)

N_c,Rd=2597.70×460/1.1×10^(3)=1086.31 kN

Documentation Note: The source replaces the two specified 12×98 mm stiffeners by a 12×200 mm strip and omits the web thickness from the effective-web area term, obtaining 2461.42 mm^(2). The area is corrected to the actual two plates plus two effective web strips, 2597.70 mm^(2). Crushing resistance becomes 1086.31 kN instead of 1029.32 kN. The properly assembled second moment still rounds to 8.00×10^(6) mm^(4).

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (5.2a), (5.3), (5.4) and (5.5a),

N_b,Rd=χA_sf_y/γ_M1, χ=(1)/(φ+sqrt(φ^(2)−λ^(2)))≤1

φ=0.51+αλ−λ_0+λ^(2), λ=(L_cr)/(iπ)sqrt(f_yw/E)

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Section 5.4.5,

L_cr=0.75h_w=375 mm, i=sqrt(I_st/A_s)

λ=(375)/(πsqrt(8.00×10^(6)/2597.70))sqrt(460/200000)=0.103

φ≈0.482, χ≈1.05>1, χ=1.0

N_b,Rd=N_c,Rd=1086.31 kN>N_Ed=440 kN

Documentation Note: The corrected effective area changes stiffener slenderness from approximately 0.100 to 0.103. The calculated reduction factor remains above 1 and is capped at 1.0. The central stiffener resists the full 440 kN load; the end reactions are smaller. The stiffeners remain adequate.

2.5 Interaction of Shear and Bending

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Section 5.4.3, Equation (5.23),

When web shear utilisation exceeds 0.5, check the combined effect of bending and shear.

η_3=V_Ed/V_bw,Rd=220/204.74=1.075>0.5

The source prints a further upper limit η_3≤1.0, although this value exceeds 1.0 and the source uses the permitted flange contribution.

Documentation Note: The source's displayed η_3≤1.0 bound conflicts with its own subsequent interaction calculation at η_3=1.075. Web-only utilisation is used as the interaction parameter; the total shear resistance is checked separately as 220<230.17 kN. The contradictory web-only bound is not adopted as a separate pass condition. The numerical interaction calculation is retained.

According to Reference: Design Manual for Structural Stainless Steel, Third Edition, Equations (5.21) and (5.22),

η_1=(M_Ed)/(M_pl,Rd), η_1+1−(M_f,Rd)/(M_pl,Rd)2η_3−1^(2)≤1

The interaction expression applies when η_1≥M_f,Rd/M_pl,Rd. The source additionally calculates the effective cross-section properties as follows.

2.5.1 Effective Cross-section Properties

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

2.5.2 Evaluation of the Interaction Conditions

The plastic resistance of the cross section is:

M_pl,Rd=M_f,Rd+(t_wh_w^(2)f_y)/(4γ_M0)=513.86+(4×500^(2)×460)/(4×1.1×10^(6))=618.40 kNm

η_1=275/618.40=0.44≤1.0

0.44+1−513.86/618.402×1.075−1^(2)≈0.664<1.0

The source evaluates the interaction expression even though the stated applicability threshold is not exceeded: 0.44<513.86/618.40≈0.83. It gives a conservative passing result. The total shear resistance also exceeds the applied shear.

Under the stated conditions, the plate girder is sufficient with respect to shear, bending and their interaction.

