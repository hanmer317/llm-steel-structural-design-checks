> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; Example 17; printed pages 181–194; PDF pages 189–202

C108 Documentation

0. Case Information

Case ID: C108

Title: Column splice Non bearing

Source: SCI P364

Worked Example: Example 17

Source pages: Printed pp. 181–194; PDF pp. 189–202

Numbering: New case beyond the original 100-case reference map.

1. Problem Definition

1.1 Problem Description

Verify the adequacy of the non-bearing column splice connecting a 203 × 203 × 60 UKC upper section to a 254 × 254 × 89 UKC lower section.

References are to BS EN 1993-1-8:2005, including its National Annex, unless otherwise stated. The worked checks cover component forces, flange cover plates and their bolt groups, web cover plates and their bolt groups, and the upper-column web bolt group. The source discusses structural integrity but does not supply a separate tying calculation.

Figure 1.1

1.2 Extracted Information from Figure

The upper and lower columns are connected by external flange cover plates and a cover plate on each side of the web. A vertical gap g_v separates the column ends. Each flange cover plate is 690 mm high, 210 mm wide and 12 mm thick, with two bolt lines 100 mm apart and 55 mm side edge distances. Each side of the splice has four flange-bolt rows at 80 mm pitch, with 50 mm outer end distance and 110 mm pitch across the splice: eight bolts connect each flange plate to the upper column and eight to the lower column.

The web cover-plate detail is 350 mm high and 150 mm wide, with two bolt lines 80 mm apart, 35 mm side edge distances, two rows at 80 mm pitch on each side of the splice, 40 mm outer end distances and 110 mm pitch across the splice. Four bolts connect each web plate to each column section. At the upper-column web, the transverse edge distance is labelled e_2,w=53 mm; the longitudinal end distance is labelled symbolically as e_1,w. Flange packing is shown between the smaller upper section and the flange plates.

1.3 Additional Input Data

The upper and lower columns, flange cover plates, flange packs and web cover plates are S355 steel. The flange packs are 340 × 210 × 25 mm and the web cover plates are 8 mm thick; the vertical column-end gap is 10 mm. (This information is required because the material and remaining component dimensions are needed to establish the splice geometry and component resistances consistently.)

The bolts are non-preloaded M24 class 8.8 in 26 mm holes, with the threads in the shear planes. (This information is required because the bolt specification and shear-plane assumption are needed to establish bearing, shear and packing reductions consistently.)

The persistent/transient design actions inherited from Example 16 are compressive N_Ed,G=825 kN and N_Ed,Q=942 kN, major-axis M_Ed=15 kNm and shear V_Ed=8 kN. (This information is required because the upstream connection actions are needed to establish the forces carried by the splice components consistently.)

The accidental design tying tension is 460 kN. (This information is required because the supplied tying demand is needed to interpret the structural-integrity comparison consistently.)

2. Reference Solution

2.1 Joint details and section properties

According to Reference: SCI P363; BS EN 10025-2, Table 7; BS EN 1993-1-1 UK NA.2.4,

For the S355 upper 203 × 203 × 60 UKC:

h_uc=209.6, b_uc=205.8, t_w,uc=9.4, t_f,uc=14.2, r_uc=10.2 mm.

A_uc=76.4 cm^(2),  A_f,uc=b_uct_f,uc=205.814.2/100=29.22 cm^(2).

A_w,uc=A_uc−2A_f,uc=76.4−229.22=17.96 cm^(2).

f_y,uc=355 N/mm^(2),  f_u,uc=470 N/mm^(2).

In the load-transfer direction, the 110 mm pitch across the splice and 10 mm column-end gap give e_1,w=110−10/2=50 mm. Also, p_1,w=p_1,wp=80 mm. Across the load-transfer direction, e_2,w=53 mm and p_2,w=p_2,wp=80 mm.

For the S355 lower 254 × 254 × 89 UKC:

h_lc=260.3, b_lc=256.3, t_w,lc=10.3, t_f,lc=17.3, r_lc=12.7 mm.

f_y,lc=345 N/mm^(2) 16<t≤40 mm,  f_u,lc=470 N/mm^(2).

The plate width and thickness guidance follows Access Steel NCCI SN024. The edge, end and spacing dimensions comply with the maximum and minimum limits of Table 3.3. The column-end gap is 10 mm.

The S355 flange cover plates are 210 × 690 × 12 mm. In the transfer direction, e_1,fp=50 mm, p_1,fp=80 mm and p_1,fp,j=110 mm. Across it, e_2,fp=55 mm and p_2,fp=100 mm. Each plate has eight bolts on the upper-column side. S355 flange packs are 340 × 210 × 25 mm.

For UK buildings, nominal steel strengths are obtained from the product standard; where a range is given, the lowest nominal value is used. The 12 mm flange plates have:

f_y,fp=355 N/mm^(2),  f_u,fp=470 N/mm^(2).

The S355 web cover plates are 350 × 150 × 8 mm, with four bolts per upper-column connection. Their distances are e_1,wp=40 mm, p_1,wp=80 mm, p_1,wp,j=110 mm, e_2,wp=35 mm and p_2,wp=80 mm:

f_y,wp=355 N/mm^(2),  f_u,wp=470 N/mm^(2).

Web packs are needed when connected web thicknesses differ significantly. Here the difference is approximately 1 mm, so none are required.

According to Reference: SCI P363, C-306; BS EN 1993-1-8, Table 3.1,

d=24 mm, d_0=26 mm, A_s=353 mm^(2), f_yb=640 N/mm^(2), f_ub=800 N/mm^(2).

According to Reference: BS EN 1993-1-8, 3.4.1(1),

Non-preloaded bolts form a Category A bearing-type connection.

Documentation Note: The source upper-web area expression omits the multiplier 2 on the two flange areas, although its established 17.96 cm² result uses both flanges. The formula is corrected. The web-plate material paragraph later says S275, but the earlier explicit web-plate specification is S355 and all its numerical strengths are 355/470 N/mm². The earlier S355 designation controls. These notation corrections leave the established areas and resistances unchanged.

2.2 Design forces at ULS

The forces inherited from Example 16 are:

N_Ed,G=825 kN, N_Ed,Q=942 kN, N_Ed=1767 kN.

M_Ed=15 kNm,  V_Ed=8 kN.

The accidental design tying force is 460 kN tension.

2.2.1 Flange cover-plate axial forces

Figure 2.2.1

Maximum compression is the sum of the moment-induced and allocated axial forces:

N_fp,Ed,c=(M_Ed)/(h_uc)+N_Ed(A_f,uc)/(A_uc).

N_fp,Ed,c=(15)/(209.6×10^(−3))+1767(29.22)/(76.4)=747.4 kN.

Maximum potential tension uses the permanent compression only:

N_fp,Ed,t=(M_Ed)/(h_uc)−N_Ed,G(A_f,uc)/(A_uc).

N_fp,Ed,t=(15)/(209.6×10^(−3))−825(29.22)/(76.4)=−244.0 kN.

The negative result means that no flange-plate tension occurs in this combination. A flange-plate tension resistance check is therefore unnecessary except for tying.

2.2.2 Web cover-plate forces

Compression on one web cover plate is:

N_wp,Ed=(N_Ed)/(2)(A_w,uc)/(A_uc)=(1767)/(2)(17.96)/(76.4)=207.7 kN.

2.2.3 Upper-column web force

N_ucw,Ed=2N_wp,Ed=2207.7=415.4 kN.

2.3 Partial factors for resistance

According to Reference: BS EN 1993-1-1, UK NA.2.15; BS EN 1993-1-8, Table NA.1,

For structural-steel buckling use γ_M1=1.0; for plate bearing and bolts use γ_M2=1.25.

2.4 Flange cover-plate compression resistance

According to Reference: BS EN 1993-1-8, Table 3.3, Note 2,

Local buckling between bolts need not be considered if p_1,fp,j/t_fp≤9ε:

ε=sqrt(235/355)≈0.81,  9ε=7.29.

p_1,fp,j/t_fp=110/12=9.2>7.29.

Plate buckling must be checked.

According to Reference: BS EN 1993-1-1, 6.3.1.1(3), 6.3.1.2 and 6.3.1.3, Equations 6.49 and 6.50,

N_fp,b,Rd=χA_fpf_y,fp/γ_M1,  A_fp=21012=2520 mm^(2).

χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2)))≤1, Φ=0.51+αλ−0.2+λ^(2).

λ=sqrt(Af_y/N_cr)=(L_cr)/(iλ_1),  λ_1=93.9ε.

L_cr=0.6p_1,fp,j=0.6110=66 mm.

λ_1=93.90.81=76.06,  i_z=t_fp/sqrt(12)=12/sqrt(12)=3.46 mm.

λ_z=66/3.46×76.06=0.25.

For solid S355 plate use curve c, α=0.49:

Φ=0.51+0.490.25−0.2+0.25^(2)≈0.54,  χ≈0.98.

N_fp,b,Rd=0.982520355/1000=877 kN.

N_fp,Ed,c/N_fp,b,Rd=747.4/877=0.85<1.0.

The flange cover plate is adequate.

2.5 Flange cover-plate bolt group

According to Reference: BS EN 1993-1-8, 3.7(1),

With F_b,Rd the bearing resistance and F_v,Rd the bolt shear resistance, the group resistance is:

V_group,Rd=∑F_b,Rd,F_v,Rd≥F_b,Rd_max,nF_b,Rd_min,F_b,Rd_min≤F_v,Rd<F_b,Rd_max,nF_v,Rd,F_v,Rd<F_b,Rd_min.

2.5.1 Single-bolt bearing

According to Reference: BS EN 1993-1-8, Table 3.4,

F_b,Rd=k_1α_bf_udt/γ_M2,  α_b=minα_d,f_ub/f_u,1.

In the load direction:

α_d,end=e_1,fp/3d_0=50/3×26=0.64.

α_d,inner=p_1,fp/3d_0−1/4=80/3×26−1/4=0.78.

f_ub/f_u,fp=800/470=1.70.

Thus α_b,end=0.64 and α_b,inner=0.78. There are two bolt lines, so all bolts are edge bolts transversely:

k_1=min2.8e_2,fp/d_0−1.7,2.5=min2.855/26−1.7,2.5=2.5.

The uncapped transverse expression is 4.22, greater than 2.5.

F_b,Rd,end=2.50.644702412/1.25×10^(−3)=173 kN.

F_b,Rd,inner=2.50.784702412/1.25×10^(−3)=211 kN.

2.5.2 Single-bolt shear with flange packing

According to Reference: BS EN 1993-1-8, Table 3.4, 3.6.1(12), Equation 3.3,

The 25 mm packing exceeds one-third of the 24 mm bolt diameter, so apply a packing reduction:

F_v,Rd=β_pα_vf_ubA_s/γ_M2,  β_p=(9d)/(8d+3t_pa)≤1.

β_p=(924)/(824+325)=0.81.

Class 8.8 gives α_v=0.6; the threaded shear plane uses A_s=353 mm²:

F_v,Rd=0.810.6800353/1.25×10^(−3)=110 kN.

2.5.3 Long-joint and group resistance

According to Reference: BS EN 1993-1-8, 3.8(1) and 3.7(1),

A reduction is required only if L_j>15d:

L_j=3p_1,fp=380=240 mm<15d=360 mm.

No long-joint reduction is needed. Since 110<173 kN, bolt shear controls:

V_fp,Rd=n_fpF_v,Rd=8110=880 kN.

N_fp,Ed,c/V_fp,Rd=747.4/880=0.85<1.0.

The flange-plate bolt group is adequate. The flange cover plate has lower bearing resistance than the column flanges, so separate flange-bearing checks are unnecessary here.

2.6 Web cover-plate compression resistance

According to Reference: BS EN 1993-1-8, Table 3.3, Note 2; BS EN 1993-1-1, 6.3.1, Equations 6.49 and 6.50,

p_1,wp,j/t_wp=110/8=13.75>9ε=7.29.

Buckling of the web cover plate between bolts must be considered:

A_wp=1508=1200 mm^(2), L_cr=0.6110=66 mm, λ_1=76.06.

i_z=t_wp/sqrt(12)=8/sqrt(12)=2.31 mm, λ_z=66/2.31×76.06=0.38.

Use solid-section curve c, α=0.49:

Φ=0.51+0.490.38−0.2+0.38^(2)≈0.62,  χ≈0.90.

N_wp,b,Rd=χA_wpf_y,wp/γ_M1=0.901200355/1000=383 kN.

N_wp,Ed/N_wp,b,Rd=207.7/383=0.54<1.0.

The web cover plate is adequate. Combined bending, shear and axial force should also be considered under BS EN 1993-1-1, 6.2.10 or 6.2.1(5). Here shear is small, and the interaction is judged satisfactory by inspection.

Documentation Note: The source web-plate subsection repeats flange-plate symbols and says buckling of the flange plate must be checked, although it uses the web dimensions 150 × 8 mm. These labels and the area symbol in its resistance formula are aligned to the web plate. Its isolated comparison 13.75 > 7.2 is aligned to the previously established 9epsilon = 7.29. The worked 383 kN resistance and conclusion are unchanged.

2.7 Web cover-plate bolt group

2.7.1 Single-bolt bearing

According to Reference: BS EN 1993-1-8, Table 3.4,

F_b,Rd=k_1α_bf_u,wpdt_wp/γ_M2.

α_d,end=40/3×26=0.51, α_d,inner=80/3×26−1/4=0.78.

f_ub/f_u,wp=800/470=1.70.

The minimum with 1.0 gives α_b,end=0.51 and α_b,inner=0.78. With two bolt lines, use edge-bolt transverse resistance:

k_1=min2.835/26−1.7,2.5=2.07.

F_b,Rd,end=2.070.51470248/1.25×10^(−3)=76 kN.

F_b,Rd,inner=2.070.78470248/1.25×10^(−3)=117 kN.

2.7.2 Single-bolt shear and long-joint check

According to Reference: BS EN 1993-1-8, Table 3.4, 3.6.1(12) and 3.8(1),

There is no web packing, so no packing reduction applies:

F_v,wp,Rd=0.6800353/1.25×10^(−3)=136 kN.

The web bolt pitches are the same 80 mm longitudinal pitch used for the flange group, and there are only two rows on each connection side:

L_j,wp=p_1,wp=80 mm<15d=360 mm.

No long-joint reduction is required.

2.7.3 Web cover-plate group resistance

According to Reference: BS EN 1993-1-8, 3.7(1),

Since F_b,Rd_max=117 kN is less than F_v,Rd=136 kN, sum the bearing resistances:

V_wp,Rd=276+2117=386 kN.

N_wp,Ed/V_wp,Rd=207.7/386=0.54<1.0.

The web cover-plate bolt group is adequate.

Documentation Note: The source states that the packing reduction is applied because there is no web packing, but its numerical expression correctly omits that reduction. The wording is corrected to no packing reduction. The source long-joint cross-reference uses a mistyped pitch symbol and references the flange check; the actual two-row web connection has Lj = 80 mm, also below 360 mm. The bolt and group resistances are unchanged.

2.8 Upper-column web bolt group

2.8.1 Bearing resistance

According to Reference: BS EN 1993-1-8, Table 3.4,

F_b,Rd=k_1α_bf_u,ucdt_w,uc/γ_M2.

α_d,end=50/3×26=0.64, α_d,inner=80/3×26−1/4=0.78.

f_ub/f_u,uc=800/470=1.70.

Thus α_b,end=0.64 and α_b,inner=0.78. For bolts in the column web, treat the two lines as inner bolts in the transverse direction:

k_1=min1.4p_2,w/d_0−1.7,2.5=min1.480/26−1.7,2.5=2.5.

The uncapped value is 2.61. Hence:

F_b,Rd,end=2.50.64470249.4/1.25×10^(−3)=136 kN.

F_b,Rd,inner=2.50.78470249.4/1.25×10^(−3)=165 kN.

2.8.2 Bolt shear and group resistance

There are two shear planes when considering the column web, so:

F_v,ucw,Rd=2F_v,wp,Rd=2136=272 kN.

Since the maximum bearing resistance 165 kN is below 272 kN, bearing controls the group:

V_ucw,Rd=2136+2165=602 kN.

N_ucw,Ed/V_ucw,Rd=415.4/602=0.69<1.0.

The upper-column web bolt group is adequate.

2.9 Structural integrity of the column splice

The tying resistance should be verified. The source states that it is not expected to govern a non-bearing splice because design compression is much greater than the design tying force; a separate verification is not included. This statement is retained as a scope boundary, not replaced by an invented tying Gold calculation.

