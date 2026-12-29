> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 2.4.5 Example 11; printed pages 232-246; PDF pages 257-271

C117 Documentation

0. Case Information

Case ID: C117

Selection identifier: NC08

Title: Unequal depth moment joint with connecting plate component checks

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 2.4.5 Example 11

Source pages: Printed pp. 232-246; PDF pp. 257-271

Review status: INPUT COMPLETE FOR THE PRESCRIBED SOURCE MODEL — force-to-weld-centroid eccentricity is an explicit upstream input. The developed local component checks pass.

1. Problem Definition

1.1 Problem Description

Verify the fixed unequal depth moment joint with connecting plate component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check local secondary web shear, flange force, the selected lower flange weld and local classification of the fixed bottom connecting plate. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

Figure 1.1

1.2 Extracted Information from Figure

S355 UB 356 x 171 x 67 secondary beams connect to an S355 UB 533 x 210 x 92 primary member. Each secondary side carries 100 kN shear and 100 kNm moment. Each fin plate is 220 mm deep and has three M20 class 8.8 bolts at 60 mm pitch, with 50 mm upper end distance and 50 mm horizontal edge distance. A bottom connecting plate bridges the different beam depths. Upper flange welds are marked full penetration and lower flange welds partial penetration.

1.3 Additional Information

Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)

The bolt line is 65 mm horizontally from the plate attachment line. The connected web has horizontal free edge distance 50 mm; its vertical bolt end distances are no smaller than the plate upper end distance 50 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)

The fin plate and its bolt group transfer the full shear on the assessed side. The applied end moment is transferred by the beam flanges. (This information is required because the action distribution defines the component forces consistently.)

The plate thickness is 12 mm. (This information is required because the selected plate thickness fixes the object being checked consistently.)

The lower flange partial penetration butt weld has an effective throat of 12 mm over the full secondary flange width; its groove angle is at least 60 degrees. The upper flange weld is full penetration, using matching consumables. (This information is required because the fixed weld preparation defines the flange weld check consistently.)

The secondary beam has a 25 mm weld access cutout at each flange root. (This information is required because the fixed access cutouts define the local net web area consistently.)

The bottom connecting plate matches the secondary flange thickness and compression outstand geometry, including the supported central web and fillet region. (This information is required because the fixed connecting plate cross section defines its local classification consistently.)

The supporting attachment uses two equal C-shaped weld groups sharing the full 100 kN shear. The weld-line model has width b = 74.6 mm, height d = 332 mm and cope interruption n = 15 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 142.76 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 3.5 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

2. Reference Solution

2.1 Reference data and material basis

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

Use f_y=355 N/mm² and f_u=490 N/mm² for the plate and web, γ_M0=γ_M1=1.0, γ_M2=1.25, and M20 class 8.8 bolt properties A_s=245 mm², f_ub=800 N/mm² and α_v=0.6. The connected section is UB 356 x 171 x 67, with web thickness 9.1 mm. These are standard section and material data.

2.2 Eccentric bolt group shear

L_j=3−160=120 mm,  β_Lj=1.000000.

F_v,Rd=(0.6800245)/(1.25)β_Lj10^(−3)=94.080 kN.

β=(6z)/(nn+1p)=(665)/(3460)=0.541667.

V_Rd,bolts=(nF_v,Rd)/(sqrt(1+nβ^(2)))=147.92 kN>100 kN.

The parameter nβ is the ratio of the extreme horizontal bolt force to the direct vertical force in the elastic bolt group. The long-joint factor follows the retained conservative worked-example treatment.

2.3 Directional bearing in the connected components

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

F_b,Rd=k_1α_bf_udt/γ_M2.

For a single vertical bolt line, vertical bearing uses k_1,v=min2.8e_2/d_0−1.7,2.5 and α_b,v=mine_1/3d_0,p/3d_0−0.25,f_ub/f_u,1. Horizontal bearing uses k_1,h=min2.8e_1/d_0−1.7,1.4p/d_0−1.7,2.5 and α_b,h=mine_2/3d_0,f_ub/f_u,1.

Component | k_1,v | α_b,v | k_1,h | α_b,h

Plate | 2.500000 | 0.659091 | 2.118182 | 0.757576

Connected web | 2.500000 | 0.659091 | 2.118182 | 0.757576

Component | F_b,v,Rd kN | F_b,h,Rd kN | Group resistance kN

Plate | 155.02 | 150.97 | 239.07

Connected web | 117.56 | 114.48 | 181.29

V_Rd,bearing=(n)/(sqrt(1/F_b,v,Rd^(2)+nβ/F_b,h,Rd^(2))).

Both group bearing resistances exceed the component action 100 kN. Connected web bearing uses the supplied minimum end clearance conservatively; larger actual clearances do not reduce resistance. Unrounded coefficients are used throughout.

2.4 Plate shear and block tearing

According to Reference: SCI P358 fin plate shear checks; SS EN 1993-1-8 Section 3.10.2.

A_g=22012=2640,  A_v,net=220−32212=1848 mm^(2).

A_nt=50−1112=468, A_nv=220−50−3−0.52212=1380 mm^(2).

V_g,Rd=(A_gf_y)/(1.27sqrt(3)γ_M0)=426.06 kN, V_net,Rd=(A_v,netf_u)/(sqrt(3)γ_M2)=418.24 kN.

V_block,Rd=(0.5f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0)=374.57 kN.

The plate shear resistance is 374.57 kN and exceeds 100 kN.

2.5 Secondary web shear

According to Reference: SS EN 1993-1-1 Section 6.2.6 and the local web area model in the worked example.

A_v=8550−2173.215.7−2259.1=2656.52 mm^(2), A_v,net=A_v−3229.1=2055.92 mm^(2).

V_g,Rd=544.48 kN,  V_net,Rd=465.30 kN.

The local web shear check passes against 100 kN. The plate is short because z=65≤t/0.15=80 mm.

Documentation Note: The source net web resistance is not the value obtained from its displayed area and denominator. It is recalculated here; the net section controls the local web shear resistance. The pass conclusion is unchanged.

2.6 Flange force and partial penetration weld

According to Reference: SS EN 1993-1-8 Section 4.7.2 and directional weld normal stress limit.

F_f,Ed=(1001000)/(363.4−15.7)=287.60 kN.

F_f,Rd=173.215.735510^(−3)=965.33 kN.

q_w,Rd=(0.947012)/(1.25)10^(−3)=4.06080 kN/mm, F_w,Rd=4.06080173.2=703.33 kN.

The flange and selected lower flange weld both exceed the flange force. Matching full penetration weld resistance follows that of the connected weaker part; supporting member local resistance and joint stiffness are outside this component task. Welding precedes any final tightening if a separate slip-critical bolt specification is later adopted.

c=173.2−9.1−210.2/2=71.85 mm, c/t=4.576<9sqrt(235/355)=7.323.

The UB section root radius used for this matched outstand is 10.2 mm. The connecting plate compression outstand is Class 1.

Documentation Note: The bolt eccentricity coefficient requires the factor 6 in 6z/nn+1p; the printed substitution contains 3 while its numerical answer uses 6. The correct equation is retained. The copied flange weld thickness comparison involving 19.6 mm is not applicable to this 15.7 mm flange. The selected 12 mm effective throat is retained and the flange weld arithmetic is evaluated without rounding its line resistance first.

2.7 Supporting C shaped weld verification

According to Reference: BCA supporting weld worked-example calculation; SS EN 1993-1-8 Section 4.5, simplified method.

L=d−2n+2b−n,  x_c=b^(2)−n^(2)/L,  y_c=d/2.

L=421.2000 mm, x_c=12.678443 mm, y_c=166 mm.

J=(d−2n^(3))/(12)+d−2nx_c^(2)+2(b−x_c^(3)−n−x_c^(3))/(3)+b−nd/2^(2).

J=5786794.912 mm^(3), F=100/2=50 kN, M=Fe=7138 kN mm.

For an envelope covering both moment signs, combine each direct component with the magnitude of its moment-induced component. Evaluate all segment endpoints; the norm of a linearly varying force vector cannot have an interior maximum greater than both endpoint values.

q_x≤F_x/L+M y−y_c/J,  q_y≤F_y/L+M x−x_c/J.

q_x,*=0.204761, q_y,*=0.195089, q_Ed,max≤0.282819 kN/mm.

The governing endpoint of this conservative envelope is x = 74.6, y = 332 mm.

q_w,Rd=(3.5470)/(sqrt(3)0.91.25)10^(−3)=0.844214 kN/mm,  q_Ed,max/q_w,Rd≤0.335008<1.

The supporting weld passes for the stated analytical geometry and prescribed eccentricity. No directional enhancement is needed to reach this result.

Documentation Note: The source-prescribed force-to-weld-centroid arm is supplied in Section 1 as upstream geometry. The earlier gross-centroid translation is withdrawn. All weld-group properties and endpoint forces use the same credited paths; none of the calculated results is used as an input.

2.8 Verification conclusion

The developed local plate, bolt and weld checks pass for the explicitly prescribed worked-example model. The model is fully stated in Section 1; overall member design and joint stiffness remain outside the developed component scope.

