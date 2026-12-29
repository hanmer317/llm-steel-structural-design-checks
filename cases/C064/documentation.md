> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

High Strength Steel Design and Execution Guide; 2; printed pages 145–152; PDF pages 158–165

C064 Documentation

0. Case Information

Case ID: C064

Title: Top chord in a lattice girder in S690

Source: SCI P432 – High Strength Steel Design and Execution Guide

Worked Example: 2

Source pages: Printed pp. 145–152; PDF pp. 158–165

1. Problem Definition

1.1 Problem Description

The top chord of the lattice girder shown in Figure 1.1 is laterally restrained at locations A, B and C. Verify the adequacy of a hot finished 200×120×8 RHS in S690 steel for this chord.

Figure 1.1 Middle section of the truss where top-chord compression is maximum

References are to EN 1993-1-1:2005 unless otherwise stated. The design aspects covered are cross section classification; cross-sectional resistance to combined shear, bending and axial compression; and member buckling resistance under combined bending and axial compression. The welded joints should be verified using EN 1993-1-8; those verifications are not shown in this example.

1.2 Extracted Information from Figure

Figure 1.1:

The top chord is horizontal and passes through consecutive locations A, B and C. The distance from A to B is 1800 mm and from B to C is 1800 mm.

The bottom chord is horizontal, 1800 mm below the top chord. Two diagonal members run from A and C to a common bottom-chord joint directly below B.

The concentrated forces F_A,d, F_B,d and F_C,d act vertically downwards at A, B and C respectively.

The RHS cross section has vertical depth h, horizontal width b and wall thickness t. The y–y axis is horizontal and the z–z axis is vertical through the section centre.

1.3 Additional Input Data

Adopt ULS concentrated forces F_A,d=F_B,d=F_C,d=80 kN. (This information is required to define the concentrated design loading on the chord.)

Adopt an axial compression N_Ed=1880 kN between A and C, supplied by the analysis of the complete truss, and equal hogging end moments of magnitude 36 kNm at A and C. (This information is required because the whole-truss geometry and analysis are not provided by the local chord figure.)

Adopt buckling lengths L_cr,y=3600 mm and L_cr,z=1800 mm, corresponding to the restraint model used for the chord. (This information is required to distinguish the effective restraint spacings for buckling about the two axes.)

2. Reference Solution

2.1 Design Values of Actions at ULS

F_A,d=F_B,d=F_C,d=80 kN

2.2 Design Moments and Forces at ULS

The supplied complete-truss analysis gives N_Ed=1880 kN between A and C. The design bending moment and corresponding shear force at B are:

M_Ed=F_B,dL/8=80×3.6/8=36 kNm

V_Ed=F_B,d/2=80/2=40 kN

Figure 2.2 Bending moment and shear force diagrams for A–C

The bending diagram has equal end ordinates +36 kNm at A and C and a mid-span ordinate −36 kNm at B, using the signs in Figure 2.2. The shear is +40 kN on A–B and −40 kN on B–C.

2.3 Section Properties

For a hot finished 200×120×8 RHS in S690:

According to Reference: SCI P363, page B-23,

h=200 mm, b=120 mm, t=8.0 mm

i_y=7.26 cm, i_z=4.85 cm, A=48 cm^(2)

W_el,y=253 cm^(3), W_el,z=188 cm^(3)

W_pl,y=313 cm^(3), W_pl,z=218 cm^(3)

According to Reference: EN 1993-1-1, Clause 3.2.6(1),

E=210000 N/mm^(2)

According to Reference: EN 1993-1-12, Table 1,

t≤50 mm: f_y=R_eH=690 N/mm^(2)

The source notes that its edition of EN 10210-1 did not include S690 and anticipated a revision covering strengths up to S960. This statement is retained as the source's publication context.

2.4 Cross Section Classification

According to Reference: EN 1993-1-1, Table 5.2,

ε=sqrt(235/f_y)=sqrt(235/690)=0.584

The elastic stress distribution under uniaxial bending and compression is shown in Figure 2.4. Classification may conservatively be based on pure compression.

Figure 2.4 Stress distributions for compression, bending and their combination

The figure combines uniform compression with a linearly varying bending stress. It is not drawn to scale.

For the internal compression part:

c=h−3t=200−3×8=176 mm, c/t=176/8=22

Class 1 limit=33ε=19.3, Class 2 limit=38ε=22.2

19.3<22<22.2

The cross section is Class 2 in pure compression and may therefore conservatively be treated as Class 2 under combined compression and bending about either axis. In the source description it is Class 2 for z–z bending and at least Class 2 for y–y bending.

2.5 Partial Factors for Resistance

According to Reference: EN 1993-1-1, Clause 6.1(1),

γ_M0=γ_M1=1.0

2.6 Cross-sectional Resistance

2.6.1 Bending, Shear and Axial Force

At B, no allowance for shear in the moment resistance is required when the design shear is below half the plastic shear resistance, except where shear buckling reduces section resistance.

According to Reference: EN 1993-1-1, Clause 6.2.10(2); Clause 6.2.6(2), Equation (6.18),

V_pl,Rd=(A_vf_y)/(sqrt(3)γ_M0)

For the RHS with load parallel to its depth:

According to Reference: EN 1993-1-1, Clause 6.2.6(3)(f),

A_v=(Ah)/(b+h)=(4800×200)/(120+200)=3000 mm^(2)

V_pl,Rd=(3000×690)/(sqrt(3)×1.0)×10^(−3)=1200 kN

V_Ed=40 kN<V_pl,Rd/2=600 kN

The criterion is satisfied, subject to verification of shear buckling.

Shear buckling verification to EN 1993-1-5, Section 5, is required if:

According to Reference: EN 1993-1-1, Clause 6.2.6(6), Equation (6.22),

h_w/t_w>72ε/η

According to Reference: EN 1993-1-5, Clause 5.1(2),

The parameter η may be obtained from EN 1993-1-5 or conservatively taken as 1.0.

h_w=h−3t=176 mm, t_w=t=8 mm, η=1.0

h_w/t_w=22<72×0.584/1.0=42

No separate web shear buckling verification is required. Shear therefore need not reduce resistance to combined bending and axial force.

For Class 1 and 2 sections:

According to Reference: EN 1993-1-1, Clause 6.2.9.1(2), Equation (6.31),

M_Ed≤M_N,Rd

Here M_N,Rd is the plastic moment resistance reduced for axial force. For an RHS without fastener holes:

According to Reference: EN 1993-1-1, Clause 6.2.9.1(5), Equation (6.39),

M_N,y,Rd=M_pl,y,Rd(1−n)/(1−0.5a_w)≤M_pl,y,Rd

According to Reference: EN 1993-1-1, Clause 6.2.5(2), Equation (6.13),

M_pl,y,Rd=(W_pl,yf_y)/(γ_M0)=(313×10^(3)×690)/(1.0)×10^(−6)=216 kNm

According to Reference: EN 1993-1-1, Clause 6.2.4(1), Equation (6.6); Clause 6.2.9.1(5),

N_pl,Rd=Af_y/γ_M0=4800×690×10^(−3)=3310 kN

n=N_Ed/N_pl,Rd=1880/3310=0.568

a_w=A−2bt/A=4800−2×120×8/4800=0.6

The limit is a_w≤0.5, so use a_w=0.5.

M_N,y,Rd=216(1−0.568)/(1−0.5×0.5)=124 kNm

M_Ed/M_N,y,Rd=36/124=0.29<1.0

Documentation Note: The source first reports N_pl,Rd=3310 kN but later uses the unrounded value 3312 kN in two substitutions. The displayed substitutions are aligned to the earlier reported 3310 kN. The adopted rounding, resistance 124 kNm and adequacy conclusion are unchanged.

Cross-sectional resistance at B is adequate. A and C have the same force magnitudes, so no further cross-sectional checks are needed for the whole member.

2.7 Buckling Resistance of the Member

2.7.1 Combined Bending and Axial Compression

The end cross sections A and C satisfy the combined resistance requirements established above.

According to Reference: EN 1993-1-1, Clause 6.3.3(2), Equations (6.61) and (6.62),

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_yz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed+ΔM_y,Ed)/(χ_LTM_y,Rk/γ_M1)+k_zz(M_z,Ed+ΔM_z,Ed)/(M_z,Rk/γ_M1)≤1

According to Reference: EN 1993-1-1, Table 6.7,

For Classes 1, 2 and 3, ΔM_y,Ed=ΔM_z,Ed=0. For this Class 2 section:

N_Rk=Af_y=3310 kN, M_y,Rk=W_pl,yf_y=216 kNm

There is no applied z–z bending moment, so M_z,Rk is not needed in these substitutions.

2.7.2 Flexural Buckling Reduction Factors

According to Reference: EN 1993-1-1, Clause 6.3.1.2(1), Equation (6.49); Clause 6.3.1.3(1), Equation (6.50),

χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2)))≤1, λ=sqrt(Af_y/N_cr)=(L_cr)/(iλ_1)

λ_1=93.9ε=93.9×0.584=54.8

L_cr,y=3600 mm, L_cr,z=1800 mm

For hot finished S690 RHS, use curve a_0.

According to Reference: EN 1993-1-12, amended Table 6.2; EN 1993-1-1, Table 6.1,

α=0.13

According to Reference: EN 1993-1-1, Clause 6.3.1.2(1),

Φ=0.51+αλ−0.2+λ^(2)

λ_y=3600/72.6×54.8=0.905

Φ_y=0.51+0.130.905−0.2+0.905^(2)=0.955

χ_y=(1)/(0.955+sqrt(0.955^(2)−0.905^(2)))=0.794<1

λ_z=1800/48.5×54.8=0.677

Φ_z=0.51+0.130.677−0.2+0.677^(2)=0.760

χ_z=(1)/(0.760+sqrt(0.760^(2)−0.677^(2)))=0.905<1

2.7.3 Lateral Torsional Buckling

According to Reference: EN 1993-1-1, Clause 6.3.2.1(2),

The RHS is not susceptible to lateral torsional buckling.

χ_LT=1.0

2.7.4 Interaction Factors

According to Reference: EN 1993-1-1, Clause 6.3.3(5), Annex B, Table B.1,

For sections not susceptible to torsional deformation, use Table B.1. With no minor-axis bending, k_yz and k_zz are not required.

k_yy=C_my1+λ_y−0.2(N_Ed)/(χ_yN_Rk/γ_M1)≤C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1)

k_zy=0.6k_yy

For y–y bending, consider the points braced in the z–z direction, namely A and C.

Figure 2.7.4 Moment diagram used to determine the equivalent moment factor

According to Reference: EN 1993-1-1, Table B.3,

ψ=1.0, α_s=M_s/M_h=−36/36=−1.0

C_my=−0.8α_s≥0.4, C_my=0.8

k_yy=0.81+0.905−0.2(1880)/(0.794×3310/1.0)=1.20

k_yy≤0.81+0.8(1880)/(0.794×3310/1.0)=1.26

k_zy=0.6×1.20=0.720

Documentation Note: The interaction-factor substitution uses coarser values λ_y=0.90 and χ_y=0.80 than the preceding calculation. It is aligned to the earlier 0.905 and 0.794, together with N_Rk=3310 kN. The upper bound rounds to 1.26 rather than 1.25; the adopted k_yy=1.20 and k_zy=0.720 are unchanged.

2.7.5 Member Interaction Checks

According to Reference: EN 1993-1-1, Equations (6.61) and (6.62),

(1880)/(0.794×3310/1.0)+1.20(36)/(1.0×216/1.0)+0=0.915<1

(1880)/(0.905×3310/1.0)+0.720(36)/(1.0×216/1.0)+0=0.748<1

Both criteria are satisfied. The member is adequate under combined compression and y–y bending.

2.8 Weight Saving

The source comparison identifies the 200×120×8 S690 RHS, of mass 37.6 kg/m, as the lightest S690 hollow section supporting these actions. Its comparison with the lightest S420 option, 250×150×8 RHS of 47.7 kg/m, gives a 21% saving. The lightest S355 option is reported as 250×150×10 RHS of 58.8 kg/m, giving a 36% saving. These comparative selections are reported by the source; the verification above concerns the prescribed S690 section.

