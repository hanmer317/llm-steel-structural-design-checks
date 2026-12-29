> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Column splices Example 3; printed pages 217–226; PDF pages 227–236

C027 Documentation

0. Case Information

Case ID: C027

Title: Non-bearing column splice

Source: SCI P358 – Joints in Steel Construction Simple Joints to Eurocode 3

Worked Example: Column splices Example 3

Source pages: Printed pp. 217–226; PDF pp. 227–236

1. Problem Definition

1.1 Problem Description

Check the non-bearing column splice shown in Figure 1.1. The upper column is a 254×254×73 UKC and the lower column a 305×305×118 UKC, both in S355 steel.

Figure 1.1 Non-bearing column splice elevations and bolt arrangements

The splice has two 250×12×690 mm flange cover plates; two 250×30×340 mm flange packs; two 150×8×350 mm web cover plates; and two 150×2×170 mm web packs. Bolts are M24 grade 8.8 and fittings are S275 steel.

Check the following design forces: permanent-action compression N_Ed,G=825 kN; total compression N_Ed=942 kN; major-axis moment M_y,Ed=15 kNm; shear V_Ed=8 kN; and vertical floor load below the splice N_Ed,u=400 kN.

1.2 Extracted Information from Figure

Figure 1.1:

The upper and lower column ends are separated vertically by a 10 mm gap. Cover plates bridge the gap on the flanges and on both sides of the web.

Each flange cover plate is 250 mm wide and 690 mm high. Its two bolt columns are 150 mm apart, with each bolt centreline 50 mm from the adjacent side edge.

On the upper-column side of each flange cover plate there are four bolt rows. The first row is 50 mm below the plate's top edge, the next three rows have successive pitches of 80 mm, and the fourth row is 50 mm above the upper column's end face.

On the lower-column side there are four bolt rows. The first row is 50 mm below the lower column's end face, the next three rows have successive pitches of 80 mm, and the last row is 50 mm above the plate's bottom edge.

The distance between the two flange bolt rows nearest the splice is therefore 50+10+50=110 mm. There are eight bolts connecting each column to each flange cover plate.

Each web cover plate is 150 mm wide. Its two bolt columns are 80 mm apart and each is 35 mm from the adjacent side edge.

The upper web bolt group has two rows: its outer row is 40 mm below the plate's top edge, the rows are 80 mm apart, and the row nearest the splice is 50 mm above the upper column's end face.

The lower web bolt group mirrors this arrangement: its row nearest the splice is 50 mm below the lower column's end face, the next row is 80 mm lower, and that outer row is 40 mm above the plate's bottom edge.

The web cover plates bridge the same 10 mm gap. Their four row positions give an overall height of 40+80+50+10+50+80+40=350 mm. Each column is connected by four web bolts through the paired cover plates.

1.3 Additional Input Data

Adopt ordinary bolts with slip acceptable for this splice. (This information is required to select the bearing-type bolt resistance route used in the checks.)

2. Reference Solution

2.1 Recommended Detailing Practice

According to Reference: SCI P358, Section 6.6, printed pp. 185–186,

Bolt diameter should be at least 75% of the packing thickness on either side.

24 mm>0.75×30=22.5 mm

If this is impractical, the packs may be welded to the column flanges and the requirement checked for any remaining loose packs. Other detailing requirements are satisfied as in Column splices Example 1, within reasonable practical limits.

According to Reference: SCI P358, Column splices Example 1, detailing verification,

2.2 Flange Cover Plate Resistance

2.2.1 Compression

According to Reference: SCI P358, Section 6.6, printed p. 187,

N_Ed,c≤N_c,Rd, N_Ed,c=M_y,Ed/h_1+N_EdA_f,1/A_1

According to Reference: SCI P363, section property tables for 254 × 254 × 73 UKC,

A_1=93.1×10^(2) mm^(2), b_1=254.6 mm, h_1=254.1 mm, t_f,1=14.2 mm

A_f,1=b_1t_f,1=254.6×14.2=3615.3 mm^(2)

Documentation Note: The source writes A_f,1=h_1t_f,1 but substitutes the flange width 254.6 mm. The symbol is corrected to b_1, retaining the numerical flange area. The source's later web-area calculation is also aligned to this same width.

N_Ed,c=(15×10^(6))/(254.1)+942×10^(3)(3615.3)/(9310)×10^(−3)=424.8 kN

Documentation Note: The problem states that 942 kN is the total compression, including the permanent-action component 825 kN. The source later substitutes 825+942, counting the permanent component twice. The compression calculation uses the controlling total 942 kN and gives 424.8 kN instead of 745 kN. The same total is used for web compression below. The permanent component remains appropriate to the separate net-tension check.

A_fp=250×12=3000 mm^(2)

According to Reference: BS EN 1993-1-8, Table 3.3, Note 2,

p_1,j=50+10+50=110 mm, p_1,j/t_fp=110/12=9.17

ε=sqrt(235/275)=0.92, 9ε=8.28

Because 9.17>8.28, plate buckling must be checked.

According to Reference: SCI P358, Section 6.6, printed p. 187; BS EN 1993-1-1, Clauses 6.3.1.2 and 6.3.1.3, Tables 6.1 and 6.2,

N_c,Rd=χA_fpf_y,fp/γ_M1

i_z=sqrt(I_z/A_fp)=sqrt(250×12^(3)/12/250×12)=3.46 mm

L_cr=0.6p_1,j=66 mm, λ=(66)/(3.46×93.9×0.92)=0.22

For a solid S275 section, use curve c with α=0.49.

Φ=0.51+αλ−0.2+λ^(2)=0.51+0.490.22−0.2+0.22^(2)=0.53

χ=(1)/(0.53+sqrt(0.53^(2)−0.22^(2)))=0.99≤1

N_c,Rd=0.99(250×12×275)/(1.0)×10^(−3)=817 kN

N_Ed,c=424.8 kN<817 kN

Documentation Note: The source writes γ_M0 in the buckling-resistance denominator. It is aligned to γ_M1 for member buckling. Both factors are 1.0 here, so resistance is unchanged.

O.K.

2.2.2 Tension

According to Reference: SCI P358, Section 6.6, printed p. 188,

N_Ed,t≤N_t,Rd, N_Ed,t=M_y,Ed/h_1−N_Ed,GA_f,1/A_1

N_Ed,t=(15×10^(6))/(254.1)−825×10^(3)(3615.3)/(9310)×10^(−3)=−261 kN

This represents a net compression of 261 kN; there is no net tension. With slip acceptable, ordinary bolts are satisfactory.

2.3 Flange Bolt Group

According to Reference: BS EN 1993-1-8, Table 3.4; Clauses 3.6.1 and 3.8,

N_Ed,c≤F_Rd,fp, F_Rd,fp=nminF_b,Rd,F_v,Rd

F_v,Rd=α_vf_ubA_s/γ_M2

For M24 grade 8.8 bolts, use d=24 mm, hole diameter d_0=26 mm, A_s=353 mm^(2), f_ub=800 N/mm^(2), α_v=0.6 and bolt resistance factor γ_M2=1.25. For the S275 cover plates, f_y=275 N/mm^(2) and f_u=410 N/mm^(2). Cross-section and buckling factors are 1.0; the UK net-section factor used below is 1.1.

According to Reference: SCI P358, Appendix G, material strengths and fastener resistances; Section 6.6, printed pp. 189–190; BS EN 1993-1-8, UK National Annex, Table NA.1,

L_j=3×80=240 mm<15d=360 mm

There is no long-joint reduction. Flange packing is t_pa=30 mm>d/3=8 mm, so reduce bolt shear resistance.

According to Reference: BS EN 1993-1-8, Clause 3.6.1, packing reduction,

β_p=(9d)/(8d+3t_pa)=(9×24)/(8×24+3×30)=0.77

F_v,Rd=0.77(0.6×800×353)/(1.25)×10^(−3)=105 kN

According to Reference: BS EN 1993-1-8, Table 3.4,

F_b,Rd=k_1α_bf_udt_fp/γ_M2

k_1=min{2.8e_2/d_0−1.7; 1.4p_2/d_0−1.7; 2.5}

k_1=min{2.8×50/26−1.7; 1.4×150/26−1.7; 2.5}=2.5

α_b=min{e_1/3d_0; p_1/3d_0−1/4; f_ub/f_u; 1.0}

α_b=min{50/3×26; 80/3×26−1/4; 800/410; 1.0}=0.64

F_b,Rd=(2.5×0.64×410×24×12)/(1.25)×10^(−3)=151 kN

F_v,Rd<F_b,Rd, F_Rd,fp=8×105=840 kN

N_Ed,c=424.8 kN<840 kN

O.K.

2.4 Web Cover Plate Resistance

According to Reference: SCI P358, Section 6.6, printed p. 191,

N_Ed,c,web/2≤N_c,Rd,wp

N_Ed,c,web=N_EdA_w/A_1, A_w=A_1−2A_f,1

A_w=9310−2×254.6×14.2=2079.4 mm^(2)

N_Ed,c,web=942×2079.4/9310=210.4 kN

Figure 2.4 Distribution of web compression to the paired cover plates

N_c,Rd,wp=(150×8×275)/(1.0)×10^(−3)=330 kN

N_Ed,c,web/2=210.4/2=105.2 kN<330 kN

Documentation Note: The source web area uses 254.1 mm instead of the earlier flange width 254.6 mm, giving 2094 mm^(2). The width is aligned and A_w=2079.4 mm^(2). Together with the corrected total compression, web demand becomes 210.4 kN, or 105.2 kN per cover plate, instead of 398 kN and 199 kN. Plate resistance remains 330 kN and the check passes.

O.K.

2.5 Web Cover Plate Bolt Group

According to Reference: BS EN 1993-1-8, Table 3.4 and Clause 3.8; SCI P358, Section 6.6, printed pp. 192–193,

N_Ed,c,web≤F_Rd,wp, F_Rd,wp=nminF_b,Rd,F_v,Rd

The four bolts in each column's web group act in double shear.

L_j=80 mm<15d=360 mm

No long-joint reduction is needed. The web packing on either side is 2 mm<d/3=8 mm, so no packing reduction is needed for this double-shear detail.

F_v,Rd=(2×0.6×800×353)/(1.25)×10^(−3)=272 kN

F_b,Rd=(2k_1α_bf_udt_wp)/(γ_M2)

k_1=min{2.8×35/26−1.7; 1.4×80/26−1.7; 2.5}=2.07

α_b=min{40/3×26; 80/3×26−1/4; 800/410; 1.0}=0.51

F_b,Rd=(2×2.07×0.51×410×24×8)/(1.25)×10^(−3)=133 kN

F_b,Rd<F_v,Rd, F_Rd,wp=4×133=532 kN

N_Ed,c,web=210.4 kN<532 kN

O.K.

2.6 Minimum Resistance Requirements about the Major Axis

According to Reference: BS EN 1993-1-8, Clause 6.2.7.1(13); SCI P358, Section 6.6, printed p. 194,

The splice must resist at least 25% of the weaker column's bending capacity and 2.5% of its compression capacity in shear. These stiffness-based minimum requirements are checked separately as in the source.

According to Reference: SCI P363, section resistance tables for 254 × 254 × 73 UKC in S355,

M_c,y,Rd=352 kNm, M_c,z,Rd=109 kNm, N_Rd,c=3310 kN

2.6.1 Bending Resistance of the Cover Plates

0.25M_c,y,Rd≤h_cN_C,Rd, h_c=314.5+12=326.5 mm

Here h_c is the cover-plate centroid spacing; the 314.5 mm depth is that of the lower column, obtained from its standard section properties.

N_C,Rd=N_pl,Rd=250×12×275×10^(−3)=825 kN

h_cN_C,Rd=326.5×825×10^(−3)=269 kNm

0.25M_c,y,Rd=0.25×352=88 kNm<269 kNm

Also verify net tension resistance of the cover plate.

According to Reference: BS EN 1993-1-1, Clause 6.2.3, Equation (6.7); UK National Annex, NA.2.15,

A_net=250×12−2×26×12=2376 mm^(2)

N_u,Rd=0.9×2376×410/1.1×10^(3)=797 kN

h_cN_u,Rd=326.5×797×10^(−3)=260 kNm>88 kNm

O.K.

2.6.2 Bending Resistance of the Bolt Group

0.25M_c,y,Rd≤h_cF_Rd,fp

h_cF_Rd,fp=326.5×840×10^(−3)=274 kNm>88 kNm

O.K.

2.6.3 Shear Resistance of the Cover Plates

0.025N_Rd,c=0.025×3310=83 kN

V_pl,Rd,wp=(2×0.9×8×150×275)/(sqrt(3)×1.0)×10^(−3)=343 kN>83 kN

O.K.

2.6.4 Shear Resistance of the Bolt Group

Check the web bolts for 83 kN shear and its eccentric moment, using the bolt-group centroid 50+80/2=90 mm from the column end.

Figure 2.6.4 Web bolt-group dimensions for eccentric shear

J_b=i​x_i^(2)+y_i^(2)=4×40^(2)+4×40^(2)=12800 mm^(2)

M=8350+0.5×80×10^(−3)=7.5 kNm

F_x,M=F_y,M=7.5×40×10^(3)/12800=23 kN

F_x,V=83/4=21 kN

F_res=sqrt(23+21^(2)+23^(2))=49.6 kN

F_res,plate=49.6/2=24.8 kN<272/2=136 kN

Single-shear bolt resistance is adequate. By inspection, bearing resistance is not critical.

Documentation Note: The source labels the sum of squared bolt-centre distances 12800 with units mm^(4). This bolt-group quantity is corrected to mm^(2), as required by the force-distribution expression. The same correction applies to 109000 mm^(2) below; the numerical bolt forces do not change.

2.7 Minimum Resistance Requirements about the Minor Axis

According to Reference: SCI P358, Section 6.6, printed p. 195,

2.7.1 Bending Resistance of the Cover Plates

0.25M_c,z,Rd≤M_c,Rd,fp

M_c,Rd,fp=(2×12×250^(2)×275)/(6×1.0)×10^(−6)=69 kNm

0.25M_c,z,Rd=0.25×109=27 kNm<69 kNm

O.K.

2.7.2 Bending Resistance of the Bolt Group

Check each flange bolt group for half the minimum splice moment, 0.125M_c,z,Rd.

Figure 2.7.2 Flange bolt-group layout and eccentricity

J_b=8×75^(2)+4×40^(2)+4×120^(2)=109000 mm^(2)

F_y,M=0.125×109×75×10^(3)/109000=9.4 kN

F_x,M=0.125×109×120×10^(3)/109000=15 kN

F_res=sqrt(15^(2)+9.4^(2))=17.7 kN<F_v,Rd=105 kN

O.K. By inspection, bearing resistance is not critical.

Documentation Note: The source text describes the moment in each flange as 0.025M_c,z,Rd, while its numerical substitutions correctly use 0.125M_c,z,Rd. The text is corrected to 0.125, consistent with half of the required 0.25M_c,z,Rd splice resistance and the design procedure. Bolt-force calculations are unchanged.

2.7.3 Shear Resistance of the Cover Plates

0.025N_Rd,c=83 kN≤V_pl,Rd,fp

V_pl,Rd,fp=(2×0.9×250×12×275)/(sqrt(3)×1.0)×10^(−3)=857 kN

83 kN<857 kN

Documentation Note: The source divides this gross-section shear resistance by 1.1, obtaining 779 kN. The denominator is corrected to γ_M0=1.0, as specified by the design procedure for this check, giving 857 kN. The minimum shear requirement and adequacy conclusion are unchanged.

O.K.

2.7.4 Shear Resistance of the Bolt Group

Apply 83 kN shear at the 170 mm eccentricity from the column end to the flange bolt-group centroid. This distance is 50+1.5×80 mm from the initial connection dimensions.

M=83×170×10^(−3)=14 kNm, M_flange=7 kNm

F_y,M=7×75×10^(3)/109000=4.8 kN

F_x,M=7×120×10^(3)/109000=7.7 kN

F_V=83/2×8=5.2 kN

F_res=sqrt(5.2+7.7^(2)+4.8^(2))=13.8 kN<105 kN

Documentation Note: The source first reports direct shear per bolt as 5.2 kN but then substitutes 5.3 in the resultant. The later substitution is aligned to 5.2, giving 13.8 kN rather than 13.9 kN. The check remains satisfactory.

O.K. The minimum major-axis shear requirement is larger than the specified 8 kN applied shear and has been checked with its eccentricity.

2.8 Tying Resistance

According to Reference: SCI P358, Section 6.6, printed p. 196,

A splice must resist a tensile force not less than the maximum factored vertical load applied from any floor down to the next splice.

N_Ed,u=400 kN, N_Ed,plate=400/2=200 kN

2.8.1 Cover Plate Resistance

N_Ed,plate≤N_t,Rd=minN_pl,Rd;N_u,Rd;N_bt,Rd

According to Reference: BS EN 1993-1-1, Clause 6.2.3, Equations (6.6) and (6.7),

A_fp=250×12=3000 mm^(2), N_pl,Rd=3000×275/1.0×10^(3)=825 kN

A_fp,net=12250−2×26=2376 mm^(2)

N_u,Rd=(0.9A_fp,netf_u,fp)/(γ_M2)=0.9×2376×410/1.1×10^(3)=797 kN

For concentric block tearing:

According to Reference: BS EN 1993-1-8, Clause 3.10.2; SCI P358, Section 6.6, printed p. 196,

N_bt,Rd=(f_u,fpA_fp,nt)/(γ_M2)+(f_y,fpA_fp,nv)/(sqrt(3)γ_M0)

p_2=150 mm>2e_2=100 mm

A_fp,nt=t_fp2e_2−d_0=122×50−26=888 mm^(2)

A_fp,nv=2t_fpe_1+n_1−1p_1−n_1−0.5d_0

A_fp,nv=2×1250+4−180−4−0.526=4776 mm^(2)

N_bt,Rd=(410×888)/(1.1)+(275×4776)/(sqrt(3)×1.0)×10^(−3)=1089 kN

N_t,Rd=min825;797;1089=797 kN>200 kN

O.K.

2.8.2 Bolt Group Resistance

F_Rd,fp=840 kN>N_Ed,plate=200 kN

O.K. The splice detail is adequate.

2.9 Summary of Full Design Checks

Table 2.9 Summary of full design checks for Example 3

Check | Resistance | Design effect | Conclusion

Detailing | Not applicable | 24>22.5 mm | Adopted

Flange cover plate | 817 kN | 424.8 kN | Pass, no net tension

Flange bolt group | 840 kN | 424.8 kN | Pass

Web cover plate | 330 kN | 105.2 kN per plate | Pass

Web bolt group | 532 kN | 210.4 kN | Pass

Major-axis bending plate | 269 kNm and 260 kNm | 88 kNm | Pass

Major-axis bending bolts | 274 kNm | 88 kNm | Pass

Major-axis shear plate | 343 kN | 83 kN | Pass

Major-axis shear bolts | 136 kN | 24.8 kN per plate | Pass

Minor-axis bending plate | 69 kNm | 27 kNm | Pass

Minor-axis bending bolts | 105 kN | 17.7 kN | Pass

Minor-axis shear plate | 857 kN | 83 kN | Pass

Minor-axis shear bolts | 105 kN | 13.8 kN | Pass

Tying cover plate | 797 kN | 200 kN | Pass

Tying bolt group | 840 kN | 200 kN | Pass

