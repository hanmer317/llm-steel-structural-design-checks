> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 2.4.4 Example 10; printed pages 214-231; PDF pages 239-256

C119 Documentation

0. Case Information

Case ID: C119

Selection identifier: NC11

Title: Haunched moment joint shear component checks

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 2.4.4 Example 10

Source pages: Printed pp. 214-231; PDF pp. 239-256

Review status: INPUT COMPLETE — approved benchmark variant with an 11 mm effective throat for the lower-flange partial-penetration weld. The developed checks pass for the prescribed analytical model.

1. Problem Definition

1.1 Problem Description

Verify the fixed haunched moment joint shear component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check the secondary web and haunch shear resistance and the haunch shear buckling resistance. The supplied lower flange weld is also checked. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

Figure 1.1

1.2 Extracted Information from Figure

S355 UB 305 x 165 x 46 secondary beams connect through haunches to an S355 UB 533 x 210 x 101 primary member. The actions on each secondary side are 300 kN vertical shear and 300 kNm end moment. Each fin plate is 400 mm deep with six M20 class 8.8 bolts in one vertical line, 60 mm pitch, 50 mm upper end distance and 50 mm horizontal edge distance. A haunch extends the lower part of the secondary beam to the primary member.

1.3 Additional Information

Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)

The bolt line is 75 mm horizontally from the plate attachment line. The connected web has horizontal free edge distance 50 mm; its vertical bolt end distances are no smaller than the plate upper end distance 50 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)

The fin plate and its bolt group transfer the full shear on the assessed side. The applied end moment is transferred by the beam flanges. (This information is required because the action distribution defines the component forces consistently.)

The plate thickness is 12 mm. (This information is required because the selected plate thickness fixes the object being checked consistently.)

Each secondary beam has two 25 mm weld access cutouts. The haunch has web thickness 6.7 mm, flange width 165.7 mm and flange thickness 11.8 mm, matching the secondary beam. Its web depth at the bolts is 488.1 mm, maximum clear web depth is 513.1 mm, overall depth is 536.7 mm and panel length is 460.2 mm. Transverse stiffeners occur at the panel supports; the end post is non-rigid. (This information is required because the fixed haunch and support geometry define local shear and shear buckling consistently.)

The lower flange weld is a specified 11 mm effective-throat partial-penetration detail over the 165.7 mm flange width, using matching S355 consumables and a groove angle greater than 60 degrees. The credited effective penetration is 11 mm throughout the stated weld width. Adopt the original normal-force throat model with restraint against additional local opening rotation. The haunch and secondary flange thicknesses are both 11.8 mm. (This information is required because the specified weld preparation and thinner connected part define the credited flange weld resistance consistently.)

The supporting attachment uses two equal C-shaped weld groups sharing the full 300 kN shear. The weld-line model has width b = 74.6 mm, height d = 501.9 mm and cope interruption n = 15 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 144.77 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 3.5 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

2. Reference Solution

2.1 Reference data and material basis

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

Use f_y=355 N/mm² and f_u=490 N/mm² for the plate and web, γ_M0=γ_M1=1.0, γ_M2=1.25, and M20 class 8.8 bolt properties A_s=245 mm², f_ub=800 N/mm² and α_v=0.6. The connected section is UB 305 x 165 x 46, with web thickness 6.7 mm. These are standard section and material data.

2.2 Eccentric bolt group shear

L_j=6−160=300 mm,  β_Lj=1.000000.

F_v,Rd=(0.6800245)/(1.25)β_Lj10^(−3)=94.080 kN.

β=(6z)/(nn+1p)=(675)/(6760)=0.178571.

V_Rd,bolts=(nF_v,Rd)/(sqrt(1+nβ^(2)))=385.16 kN>300 kN.

The parameter nβ is the ratio of the extreme horizontal bolt force to the direct vertical force in the elastic bolt group. The long-joint factor follows the retained conservative worked-example treatment.

2.3 Directional bearing in the connected components

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

F_b,Rd=k_1α_bf_udt/γ_M2.

For a single vertical bolt line, vertical bearing uses k_1,v=min2.8e_2/d_0−1.7,2.5 and α_b,v=mine_1/3d_0,p/3d_0−0.25,f_ub/f_u,1. Horizontal bearing uses k_1,h=min2.8e_1/d_0−1.7,1.4p/d_0−1.7,2.5 and α_b,h=mine_2/3d_0,f_ub/f_u,1.

Component | k_1,v | α_b,v | k_1,h | α_b,h

Plate | 2.500000 | 0.659091 | 2.118182 | 0.757576

Connected web | 2.500000 | 0.659091 | 2.118182 | 0.757576

Component | F_b,v,Rd kN | F_b,h,Rd kN | Group resistance kN

Plate | 155.02 | 150.97 | 625.61

Connected web | 86.55 | 84.29 | 349.30

V_Rd,bearing=(n)/(sqrt(1/F_b,v,Rd^(2)+nβ/F_b,h,Rd^(2))).

Both group bearing resistances exceed the component action 300 kN. Connected web bearing uses the supplied minimum end clearance conservatively; larger actual clearances do not reduce resistance. Unrounded coefficients are used throughout.

2.4 Plate shear and block tearing

According to Reference: SCI P358 fin plate shear checks; SS EN 1993-1-8 Section 3.10.2.

A_g=40012=4800,  A_v,net=400−62212=3216 mm^(2).

A_nt=50−1112=468, A_nv=400−50−6−0.52212=2748 mm^(2).

V_g,Rd=(A_gf_y)/(1.27sqrt(3)γ_M0)=774.65 kN, V_net,Rd=(A_v,netf_u)/(sqrt(3)γ_M2)=727.85 kN.

V_block,Rd=(0.5f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0)=654.96 kN.

The plate shear resistance is 654.96 kN and exceeds 300 kN.

2.5 Secondary web and haunch shear

According to Reference: BCA Example 10 Checks 3 and 4; SS EN 1993-1-5 Section 5.

A_v,beam=5870−211.8165.7−2256.7=1624.48 mm^(2), V_Rd,beam=332.95 kN.

V_g,Rd,haunch=670.27 kN, V_net,Rd,haunch=539.97 kN.

d/t_w=513.1/6.7=76.582>72ε=58.580.

The haunch requires shear buckling verification. The web slenderness limit for flange-induced buckling, using the elastic moment basis k=0.55, is:

0.55(210000)/(355)sqrt((513.16.7)/(165.711.8))=431.41>d/t_w.

λ_w=(513.1)/(86.46.7sqrt(235/355))=1.089416, χ_w=0.83/λ_w=0.761876.

V_bw,Rd=536.82 kN, M_f,Rd=355165.711.8536.7−11.810^(−6)=364.342 kNm.

c=460.20.25+(1.6165.711.8^(2))/(6.7513.1^(2))=124.681 mm.

V_bf,Rd=(165.711.8^(2)355)/(c)1−(300)/(M_f,Rd)^(2)10^(−3)=21.15 kN.

V_b,Rd=V_bw,Rd+V_bf,Rd=557.97 kN>300 kN.

Documentation Note: The opening drawing gives a 300 kNm moment, whereas later haunch calculations use 250 kNm. The 300 kNm value governs and the flange contribution to shear buckling resistance is reduced accordingly. Bearing uses the drawing pitch of 60 mm throughout, replacing the later 66 mm substitution. The eccentric bolt coefficient is calculated without the inconsistent rounded values 0.16 and 0.18. The displayed haunch flange contribution expression gives c = 124.681 mm, replacing the printed 115.87 mm; its dependent shear contribution is recalculated. The shear checks still pass. The previously omitted lower flange and eccentric C-shaped weld calculations are restored below under the stated geometric model.

2.6 Supporting C shaped weld verification

According to Reference: BCA supporting weld worked-example calculation; SS EN 1993-1-8 Section 4.5, simplified method.

L=d−2n+2b−n,  x_c=b^(2)−n^(2)/L,  y_c=d/2.

L=591.1000 mm, x_c=9.034275 mm, y_c=250.95 mm.

J=(d−2n^(3))/(12)+d−2nx_c^(2)+2(b−x_c^(3)−n−x_c^(3))/(3)+b−nd/2^(2).

J=16490275.974 mm^(3), F=300/2=150 kN, M=Fe=21715.5 kN mm.

For an envelope covering both moment signs, combine each direct component with the magnitude of its moment-induced component. Evaluate all segment endpoints; the norm of a linearly varying force vector cannot have an interior maximum greater than both endpoint values.

q_x≤F_x/L+M y−y_c/J,  q_y≤F_y/L+M x−x_c/J.

q_x,*=0.330468, q_y,*=0.340106, q_Ed,max≤0.474216 kN/mm.

The governing endpoint of this conservative envelope is x = 74.6, y = 501.9 mm.

q_w,Rd=(3.5470)/(sqrt(3)0.91.25)10^(−3)=0.844214 kN/mm,  q_Ed,max/q_w,Rd≤0.561724<1.

The supporting weld passes for the stated analytical geometry and prescribed eccentricity. No directional enhancement is needed to reach this result.

Documentation Note: The source-prescribed force-to-weld-centroid arm is supplied in Section 1 as upstream geometry. The earlier gross-centroid translation is withdrawn. All weld-group properties and endpoint forces use the same credited paths; none of the calculated results is used as an input.

2.7 Lower flange weld geometry and resistance

According to Reference: BCA Example 10 printed pp230–231, resistance model; SS EN 1993-1-8 Section 4.7.2 and the directional weld stress limit.

The revised fixed detail has an 11 mm effective throat over the full 165.7 mm flange width. The specified groove and penetration conditions in Section 1 allow the effective throat to equal the credited penetration depth. The thinner parent flange remains 11.8 mm. Retain the source model of a normal flange force without additional local opening eccentricity.

F_f,Ed=300000/536.7−11.8=571.537436 kN.

F_f,Rd=165.711.835510^(−3)=694.1173 kN>F_f,Ed.

a=11.0 mm<t_min=11.8 mm.

The specified effective penetration is contained within the thinner parent part. The source’s supplementary minimum-throat comparison is also met: 11>2sqrt(11.8)=6.8702 mm. This is retained as a source convention and not described as a separate Eurocode minimum.

q_w,T,Rd=(0.947011)/(1.25)10^(−3)=3.7224 kN/mm.

F_w,Rd=3.7224165.7=616.801680 kN>571.537436 kN.

F_f,Ed/F_w,Rd=0.926615<1.

Both parent-flange resistance and the revised lower-flange weld resistance pass under the prescribed source force and throat model.

Documentation Note: The original 12 mm partial-penetration throat exceeds the 11.8 mm thinner parent flange. The approved benchmark revision explicitly replaces it with an 11 mm effective throat and corresponding penetration and groove assumptions in Section 1. This is a revised fixed detail, not an original source value or a throat selected by the solver. The earliest 300 kNm moment remains in force, replacing the source’s later 250 kNm substitution. The 11.8 mm S355 flange uses fy = 355 MPa. The previous capped-throat diagnostic and negative conclusion are superseded by this explicitly revised specification and recalculation.

2.8 Verification conclusion

The developed bolt, plate, haunch, supporting weld and revised lower-flange weld checks pass for the prescribed worked-example model. Section 1 supplies the revised fixed throat and its force, geometry and penetration conditions; Section 2 calculates the resulting resistance. Overall member design and joint stiffness remain outside the developed component scope.

