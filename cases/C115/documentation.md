> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 2.3.9 Example 7; printed pages 150-166; PDF pages 175-191

C115 Documentation

0. Case Information

Case ID: C115

Selection identifier: NC06

Title: Double fin plate beam connection component checks

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 2.3.9 Example 7

Source pages: Printed pp. 150-166; PDF pp. 175-191

Review status: INPUT COMPLETE FOR THE PRESCRIBED SOURCE MODEL — force-to-weld-centroid eccentricity is an explicit upstream input. The developed local component checks pass.

1. Problem Definition

1.1 Problem Description

Verify the fixed double fin plate beam connection component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check the long plate and local secondary web shear and bending interaction. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification. The 430 mm plate height, six-bolt count,60 mm pitch and explicitly marked lower 50 mm end distance govern the geometry; the upper end distance is derived.

Figure 1.1

1.2 Extracted Information from Figure

An S355 UB 610 x 229 x 113 secondary beam connects to an S355 UB 610 x 229 x 113 primary beam through S355 12 mm plates. The vertical reaction is 300 kN. The plates are 430 mm deep. Each visible bolt line uses six M20 class 8.8 bolts with 60 mm vertical pitch, a 50 mm lower end-distance label and 50 mm horizontal free edge distance. The horizontal plate projection to the bolt line is 120 mm.

1.3 Additional Information

Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)

The connected web has horizontal free edge distance 50 mm; its vertical bolt end distances are at least 50 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)

The 300 kN reaction is shared equally by two identical plate and bolt assemblies, each containing six bolts. The primary member is laterally restrained at the joint. (This information is required because the load sharing and restraint define the two connection components consistently.)

The supporting attachment uses two equal C-shaped weld groups sharing the full 300 kN shear. The credited effective C runs are b = 64.1 mm for each horizontal return and d = 543 mm for the vertical line. Use x = 0, 0 ≤ y ≤ d, with returns 0 ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 175 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 3.5 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

2. Reference Solution

2.1 Reference data and material basis

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

Use f_y=355 N/mm² and f_u=490 N/mm² for the plate and web, γ_M0=γ_M1=1.0, γ_M2=1.25, and M20 class 8.8 bolt properties A_s=245 mm², f_ub=800 N/mm² and α_v=0.6. The connected section is UB 610 x 229 x 113, with web thickness 11.1 mm. These are standard section and material data.

2.2 Eccentric bolt group shear

L_j=6−160=300 mm,  β_Lj=1.000000.

F_v,Rd=(0.6800245)/(1.25)β_Lj10^(−3)=94.080 kN.

β=(6z)/(nn+1p)=(6120)/(6760)=0.285714.

V_Rd,bolts=(nF_v,Rd)/(sqrt(1+nβ^(2)))=284.43 kN>150 kN.

The parameter nβ is the ratio of the extreme horizontal bolt force to the direct vertical force in the elastic bolt group. The long-joint factor follows the retained conservative worked-example treatment.

2.3 Directional bearing in the connected components

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

F_b,Rd=k_1α_bf_udt/γ_M2.

For a single vertical bolt line, vertical bearing uses k_1,v=min2.8e_2/d_0−1.7,2.5 and α_b,v=mine_1/3d_0,p/3d_0−0.25,f_ub/f_u,1. Horizontal bearing uses k_1,h=min2.8e_1/d_0−1.7,1.4p/d_0−1.7,2.5 and α_b,h=mine_2/3d_0,f_ub/f_u,1.

Component | k_1,v | α_b,v | k_1,h | α_b,h

Plate | 2.500000 | 0.659091 | 2.118182 | 0.757576

Connected web | 2.500000 | 0.659091 | 2.118182 | 0.757576

Component | F_b,v,Rd kN | F_b,h,Rd kN | Group resistance kN

Plate | 155.02 | 150.97 | 459.43

Connected web | 143.39 | 139.65 | 424.97

V_Rd,bearing=(n)/(sqrt(1/F_b,v,Rd^(2)+nβ/F_b,h,Rd^(2))).

Both group bearing resistances exceed the component action 150 kN. Connected web bearing uses the supplied minimum end clearance conservatively; larger actual clearances do not reduce resistance. Unrounded coefficients are used throughout.

2.4 Plate shear and block tearing

According to Reference: SCI P358 fin plate shear checks; SS EN 1993-1-8 Section 3.10.2.

A_g=43012=5160,  A_v,net=430−62212=3576 mm^(2).

A_nt=50−1112=468, A_nv=430−80−6−0.52212=2748 mm^(2).

V_g,Rd=(A_gf_y)/(1.27sqrt(3)γ_M0)=832.75 kN, V_net,Rd=(A_v,netf_u)/(sqrt(3)γ_M2)=809.32 kN.

V_block,Rd=(0.5f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0)=654.96 kN.

The plate shear resistance is 654.96 kN and exceeds 150 kN.

2.5 Long plate and secondary web checks

According to Reference: SCI P358 long fin plate and secondary web shear and bending procedures.

h_p=430>2.73z=327.60 mm,  z=120>t/0.15=80 mm.

The long-plate route is required. Using buckling curve c for the plate strip and the retained SCI resistance cap gives:

λ=0.453362, χ=0.868710, W_el=369800 mm^(3), V_Rd,LT=1093.99 kN>150 kN.

A_v=14400−2228.217.3+11.1+212.717.3=7135.73 mm^(2).

A_v,net=A_v−62211.1=5670.53 mm^(2).

Gross and net web shear resistances are 1462.53 kN and 1283.36 kN, both exceeding the full 300 kN reaction.

V_AB,Rd=113.752 kN, V_BC,Ed=300300/607.6=148.124 kN<V_BC,Rd/2=341.257 kN.

M_BC,Rd=35511.1300^(2)/6×10^(−6)=59.1075 kNm.

V_Rd,interaction=(59.10751000+113.752437300)/(120)=776.94 kN>300 kN.

Documentation Note: The drawing marks the lower end 50 mm, not both ends 50 mm. The upper distance is 430−5(60)−50=80 mm. The associated net block shear area is 2748 mm² and block tearing resistance 654.96 kN. Earlier wording that changed the marked lower distance to 80 mm is withdrawn. The 60 mm pitch replaces later 66 mm substitutions.

2.6 Supporting C shaped weld verification

According to Reference: BCA supporting weld worked-example calculation; SS EN 1993-1-8 Section 4.5, simplified method.

For the uninterrupted credited C runs, set n=0 in the following common segment expressions.

L=d−2n+2b−n,  x_c=b^(2)−n^(2)/L,  y_c=d/2.

L=671.2000 mm, x_c=6.121588 mm, y_c=271.5 mm.

J=(d−2n^(3))/(12)+d−2nx_c^(2)+2(b−x_c^(3)−n−x_c^(3))/(3)+b−nd/2^(2).

J=22942258.405 mm^(3), F=300/2=150 kN, M=Fe=26250 kN mm.

For an envelope covering both moment signs, combine each direct component with the magnitude of its moment-induced component. Evaluate all segment endpoints; the norm of a linearly varying force vector cannot have an interior maximum greater than both endpoint values.

q_x≤F_x/L+M y−y_c/J,  q_y≤F_y/L+M x−x_c/J.

q_x,*=0.310644, q_y,*=0.289818, q_Ed,max≤0.424846 kN/mm.

The governing endpoint of this conservative envelope is x = 64.1, y = 543 mm.

q_w,Rd=(3.5470)/(sqrt(3)0.91.25)10^(−3)=0.844214 kN/mm,  q_Ed,max/q_w,Rd≤0.503244<1.

The supporting weld passes for the stated analytical geometry and prescribed eccentricity. No directional enhancement is needed to reach this result.

Documentation Note: The source-prescribed force-to-weld-centroid arm is supplied in Section 1 as upstream geometry. The earlier gross-centroid translation is withdrawn. All weld-group properties and endpoint forces use the same credited paths; none of the calculated results is used as an input. The printed centroid 3.57 mm is corrected to 6.121588 mm. The stated effective run lengths govern; later extra 15 mm endpoint offsets are removed. Both weld groups consistently share the 300 kN action.

2.7 Verification conclusion

The developed local plate, bolt and weld checks pass for the explicitly prescribed worked-example model. The model is fully stated in Section 1; overall member design and joint stiffness remain outside the developed component scope.

