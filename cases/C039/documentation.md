> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3; Example D.1; printed pages 129-140; PDF pages 137-148

C039 Documentation

0. Case Information

Case ID: C039

Title: Bolted cover plate beam splice

Source: SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3

Worked Example: Example D.1

Source pages: Printed pp. 129-140; PDF pp. 137-148

Review status: INPUT COMPLETE — the beam web and the two cover plates have separate bearing geometries. The developed fixed splice checks pass.

1. Problem Definition

1.1 Problem Description

Verify a fixed bolted cover plate splice connecting two S275 457 × 191 × 67 UKB beams. The splice transfers shear, axial compression and major axis bending and must remain non slip at serviceability as a Category B connection. It is near a restraint and carries no additional strut action moment.

At ULS, V_Ed=150 kN, N_Ed=150 kN compression and M_Ed=200 kNm. At SLS, V_Ed,ser=100 kN, N_Ed,ser=100 kN compression and M_Ed,ser=133 kNm.

Figure 1.1

The selected configuration is shown below. Verify this configuration rather than selecting new plates or fasteners.

Figure 1.2

1.2 Extracted Information from Figure

The splice is symmetric about the beam butt joint. Flange cover plates are 180 mm wide, 12 mm thick and 560 mm long. The flange bolt lines have 60 mm plate end distances and 80 mm longitudinal pitches. Each half has three longitudinal rows of two bolts. Two web cover plates are each 410 mm long, 340 mm deep and 10 mm thick. On each side of the joint there are two vertical bolt lines with three bolts each, at 120 mm vertical pitch and 85 mm horizontal pitch. The nearest web bolt line is 70 mm from the joint centreline. The web plates have 50 mm end and upper and lower edge distances. All selected bolts are M20 class 8.8 preloaded bolts.

1.3 Additional Information

The flange and web cover plates are S275. The flange bolt transverse gauge is 120 mm. (This information is required because the plate material and transverse flange bolt layout are needed to evaluate the fixed flange splice consistently.)

Use normal 22 mm holes and threaded shear planes. The flange bolts act in single shear and the web bolts in double shear. Provide Class A friction surfaces with slip factor 0.5. (This information is required because the hole type, shear planes and surface condition are needed to establish bearing shear and slip resistances consistently.)

Distribute axial force by gross web and flange areas and bending moment by their elastic second moments, retaining the web share of moment. The six web bolts on each half share the web actions elastically about their group centroid. (This information is required because the splice force distribution idealisation is needed to establish the component design actions consistently.)

For the flange plate compression check, take the effective buckling length between the nearest cross joint bolt rows as 0.6 times their spacing. (This information is required because the effective length assumption is needed to assess the fixed compression plate consistently.)

The beam is unnotched, and the web bolt group is centred vertically on the beam depth. The 50 mm top, bottom and longitudinal free edge distances describe the two web cover plates. They are not beam-web edge distances. Retain the 70 mm nearest bolt-line distance from the beam butt face and the specified 85 mm horizontal and 120 mm vertical spacings. (This information is required because the beam web and the cover plates require separate bearing dimensions and thicknesses consistently.)

2. Reference Solution

2.1 Section data materials and factors

According to Reference: SCI P363; SCI P398 Example D.1; BS EN 1993-1-1 and BS EN 1993-1-8 with UK National Annexes.

For the beam use h=453.4 mm, b=189.9 mm, t_w=8.5 mm, t_f=12.7 mm, r=10.2 mm, A=8550 mm², I_y=29400×10^(4) mm⁴ and W_pl,y=1470×10^(3) mm³. The depth between flange fillets is 407.6 mm.

S275 beam and cover plates have f_y=275 N/mm² and f_u=410 N/mm². M20 class 8.8 bolts have A_s=245 mm² and f_ub=800 N/mm². Use γ_M0=γ_M1=1.0, the UK structural net tension factor 1.1, connection shear bearing and block tearing factor 1.25 and SLS slip factor γ_M3,ser=1.10.

Documentation Note: The source uses 1.1 for block tearing through an analogy with member net section strength. Here block tearing follows BS EN 1993-1-8 Section 3.10.2 with its connection factor 1.25. The net tension and handbook net web shear calculations retain the separately identified UK structural strength convention. These factors are not interchanged.

2.2 Distribution of splice actions

According to Reference: BS EN 1993-1-8, Section 6.2.7.1(16); SCI P398 STEP 1.

h_w=453.4−212.7=428 mm,

I_w=(8.5428^(3))/(12)=55.5353×10^(6) mm^(4),  η_M=I_w/I_y=0.188896.

A_w=4288.5=3638 mm^(2),  η_N=A_w/A=0.425497.

For each limit state, M_w=η_MM, N_w=η_NN and all vertical shear is transferred through the web. The flange couple and axial force per flange are:

F_f,M=(1−η_MM)/(h−t_f),  F_f,N=(1−η_NN)/(2).

Use consistent force and length units in this expression. The resulting forces are:

Action | ULS | SLS

Tension flange | 325.01 kN | 216.06 kN

Compression flange | 411.19 kN | 273.51 kN

Web moment at joint | 37.779 kNm | 25.123 kNm

Web axial compression | 63.825 kN | 42.550 kN

Web vertical shear | 150 kN | 100 kN

2.3 Bolt strengths and selected arrangement

According to Reference: BS EN 1993-1-8, Tables 3.2 and 3.4 and Section 3.9.

F_v,Rd=(0.6800245)/(1.25)10^(−3)=94.08 kN per shear plane.

F_p,C=0.780024510^(−3)=137.2 kN.

For normal holes k_s=1.0 and Class A friction surfaces μ=0.5:

F_s,Rd,ser=(k_snμF_p,C)/(1.10).

This gives 62.36 kN for a single friction interface and 124.73 kN for two interfaces. The six flange bolts on each half provide 564.48 kN ULS shear and 374.18 kN SLS slip resistance, exceeding the governing flange actions 411.19 and 273.51 kN.

The flange plate side distance is 180−120/2=30 mm. The maximum bearing resistance per bolt in 12 mm plate is 196.8 kN. The actual end and internal bolt factors give at least 151.58 kN in the selected plate, exceeding 94.08 kN. The 12.7 mm beam flange does not reduce this bound. The group length is 280=160 mm, less than 15d=300 mm, so no long joint reduction is required.

For the web connection the maximum bearing resistance in the 8.5 mm beam web is:

F_b,max,Rd=(2.5410208.5)/(1.25)10^(−3)=139.4 kN.

The corresponding full bearing detailing requirements are e_1≥66 mm, p_1≥82.5 mm, e_2≥33 mm and p_2≥66 mm, applied according to the force direction. The critical resultant at the outer web bolt is evaluated below. The distances across the splice and between bolt lines satisfy the full bearing dimensions for its dominant horizontal component.

2.4 Web bolt group actions at ULS and SLS

According to Reference: SCI P398 STEP 4 and Example D.1 elastic bolt group analysis.

The group centroid lies e=70+85/2=112.5 mm from the joint centreline. With x=±42.5 mm and y=0,±120 mm:

I_bolts=4120^(2)+642.5^(2)=68437.5 mm^(2).

M_group=M_w+Ve.

At ULS M_group=37.779+1500.1125=54.654 kNm. The extreme bolt force is:

F_Ed,max=sqrt((150)/(6)+(54.654100042.5)/(68437.5)^(2)+(63.825)/(6)+(54.6541000120)/(68437.5)^(2))

F_Ed,max=121.70 kN<139.4 kN<188.16 kN.

At SLS, M_group=25.123+1000.1125=36.373 kNm. Applying the same equation with SLS actions gives:

F_Ed,max,ser=81.01 kN<124.73 kN.

The selected web bolts satisfy bolt shear and serviceability slip checks. Section 2.9 completes the bearing verification separately for the beam web and both cover plates. The source trial with one vertical bolt line gives about 201 kN moment force per extreme bolt before direct force, so the final two line layout is retained.

Documentation Note: The printed ULS eccentric moment is 16.6 kNm although the fixed geometry gives 1500.1125=16.875 kNm. The bolt group polar sum is also 68437.5 rather than the rounded 68400 mm². Dependent ULS and SLS bolt forces are recomputed from the same geometry. The adequacy conclusion remains unchanged.

2.5 Flange plate tension and block tearing

According to Reference: BS EN 1993-1-1, Section 6.2.3; BS EN 1993-1-8, Section 3.10.2.

A_g=18012=2160 mm^(2),  A_net=180−22212=1632 mm^(2).

N_pl,Rd=594.00 kN,  N_u,Rd=(0.91632410)/(1.1)10^(−3)=547.46 kN.

Both exceed the tension flange force 325.01 kN. For the pair of side block paths, the actual three bolt rows on one half give:

A_nt=12230−22=456 mm^(2),

A_nv=2123−180+60−3−0.522=3960 mm^(2).

N_b,Rd=(410456)/(1.25)+(2753960)/(sqrt(3))10^(−3)=778.30 kN>325.01 kN.

The beam flange is both thicker and wider than the cover plate, so it does not control this block path.

Documentation Note: The source declares three bolt rows but substitutes four in the flange block tearing area. The actual selected three row geometry governs. Correcting the area and the connection partial factor gives 778.30 kN rather than the printed 1020 kN. The tension flange remains adequate.

2.6 Flange plate compression buckling

According to Reference: BS EN 1993-1-8, Table 3.3 Note 2; BS EN 1993-1-1, Section 6.3.1.

ε=sqrt(235/275)=0.9244,  120/12=10>9ε=8.32.

A compression plate buckling check is required across the joint. Use L_cr=0.6120=72 mm and i_z=12/sqrt(12)=3.464 mm:

λ=(72)/(3.46493.90.9244)≈0.2395.

For curve c, α=0.49:

Φ=(1+αλ−0.2+λ^(2))/(2),  χ=min1,(1)/(Φ+sqrt(Φ^(2)−λ^(2)))≈0.980.

N_b,Rd=χ216027510^(−3)≈582 kN>411.19 kN.

The source expression for Φ is typographically corrected to the standard half bracket form. The compression plate passes.

2.7 Web plates and beam web in shear

According to Reference: SCI P398 STEP 4; BS EN 1993-1-8 Section 3.10.2 for block tearing.

For the two 340 × 10 mm web plates:

V_g,Rd=(234010275)/(1.27sqrt(3))10^(−3)=850.11 kN.

A_net=10340−322=2740 mm^(2) per plate,

V_net,Rd=(22740410)/(sqrt(3)1.1)10^(−3)=1179.26 kN.

For the displayed single line block path on each plate, A_nt=390 mm² and A_nv=2350 mm²:

V_b,Rd=2(410390)/(1.25)+(2752350)/(sqrt(3))10^(−3)=1002.07 kN.

The controlling value is 850.11 kN, exceeding 150 kN.

The beam gross shear area based on the governing section data is:

A_v=8550−2189.912.7+8.5+210.212.7=4093.57 mm^(2).

This exceeds h_wt_w=3638 mm². The net area is 4093.57−3228.5=3532.57 mm². With the handbook net web shear convention:

V_net,w,Rd=(3532.57410)/(sqrt(3)1.1)10^(−3)=760.2 kN>150 kN.

The beam is unnotched, so no notched beam web block tearing check is developed.

Documentation Note: The source minimum list includes 870 kN although its own net plate result is about 1180 kN. The list is corrected. Its later beam web calculation also changes the tabulated area and root radius to 8552 mm² and 10.7 mm. The earlier section data, 8550 mm² and 10.2 mm, govern the recalculation. These corrections do not change the controlling shear check.

2.8 Web plates under combined actions

According to Reference: BS EN 1993-1-1, Sections 6.2.9 and 6.2.10; SCI P398 Example D.1 conservative elastic interaction.

The shear action is 150 kN, below half the governing 850.11 kN shear resistance. No high shear reduction of bending resistance is needed.

For two web plates:

N_pl,Rd=23401027510^(−3)=1870 kN,

W_el=2(10340^(2))/(6)=385333.33 mm^(3),

M_el,Rd=385333.3327510^(−6)=105.97 kNm.

(N_w,Ed)/(N_pl,Rd)+(M_group,Ed)/(M_el,Rd)=(63.825)/(1870)+(54.654)/(105.97)=0.550<1.

The developed bolt shear, plate section, web bearing and SLS slip checks pass. The bearing basis is completed in Section 2.9. Gross beam member resistance away from the splice remains outside this splice verification scope.

2.9 Separate bearing checks for the beam web and cover plates

According to Reference: SCI P398 printed p55, conservative lesser-bearing method; BS EN 1993-1-8 Table 3.4.

The 50 mm edge distances belong to the cover plates. They must not be combined with the 8.5 mm beam-web thickness. The unnotched beam web extends beyond the top and bottom of the cover plates. Conservatively use the edge of the flat web between root fillets, rather than the more distant outer beam surface:

e_v,web=407.6/2−120=83.8 mm>3d_0=66 mm.

The nearest beam end distance is 70 mm. The horizontal pitch is 85 mm and vertical pitch 120 mm. Thus the web geometry meets the full-bearing minima for both horizontal and vertical directions: end distance 66 mm, longitudinal pitch 82.5 mm, transverse edge distance 33 mm and transverse pitch 66 mm. Using the lesser resistance for any assignment of the end and edge directions therefore gives:

F_b,web,Rd=2.5410208.5/1.25×10^(−3)=139.40 kN.

Each cover plate has 50 mm top, bottom and outer end distances. Use the conservative lesser end distance and the lesser pitch for both orthogonal directions. Both pitches meet the full-bearing minimum; the 50 mm end distance governs. The two equal 10 mm plates share the bearing force equally:

α_b,cp=50/3×22=0.757576,  k_1,cp=2.5.

2F_b,cp,Rd=22.5(50)/(66)(4102010)/(1.25)10^(−3)=248.48 kN.

F_Ed,max=121.70<min139.40,248.48=139.40 kN.

The web bearing check passes using the conservative lesser-bearing method expressly permitted by SCI P398. A separate linear interaction is an alternative method, not an additional condition to apply after this check. Bolt shear and serviceability slip were checked in Section 2.4.

Documentation Note: The previous documentation mixed the 50 mm cover-plate edge distance with the 8.5 mm beam-web thickness. Its 105.6061 kN resistance and 1.3219 interaction therefore did not represent either actual connected component and are withdrawn. The actual beam-web flat-zone clearance is 83.8 mm; the two cover plates have their own combined resistance. The flange end-bolt bearing lower bound is also corrected from 160.43 to 151.58 kN, which still exceeds 94.08 kN bolt shear. Neither correction changes a fixed plate or bolt dimension.

