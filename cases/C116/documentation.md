> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 2.4.3 Example 9; printed pages 199-213; PDF pages 224-238

C116 Documentation

0. Case Information

Case ID: C116

Selection identifier: NC07

Title: Equal depth moment joint component checks

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 2.4.3 Example 9

Source pages: Printed pp. 199-213; PDF pp. 224-238

Review status: INPUT COMPLETE FOR THE PRESCRIBED SOURCE MODEL — force-to-weld-centroid eccentricity is an explicit upstream input. The developed local component checks pass.

1. Problem Definition

1.1 Problem Description

Verify the fixed equal depth moment joint component checks. Check eccentric bolt group shear, directional bearing in the plate and connected web, and plate gross shear, net shear and block tearing. Also check secondary web shear, the secondary flange force and the selected lower flange weld. The supporting C-shaped attachment weld is included. Overall member design and joint stiffness classification are outside this component verification.

Figure 1.1

1.2 Extracted Information from Figure

S355 UB 610 x 229 x 125 beams connect on both sides of the supporting member. Each secondary side carries 400 kN shear and 400 kNm end moment. Each fin plate is 500 mm deep and has one line of seven M20 class 8.8 bolts at 60 mm pitch over a 360 mm bolt span. The upper end distance is 70 mm and horizontal edge distance is 60 mm. The upper flange weld is marked full penetration and the lower flange weld partial penetration.

1.3 Additional Information

Use normal 22 mm bolt holes. The bolt threads intersect one shear plane; bolts are non-preloaded bearing-type bolts. (This information is required because the hole and shear-plane specifications define the fixed bolt resistance check consistently.)

The bolt line is 80 mm horizontally from the plate attachment line. The connected web has horizontal free edge distance 60 mm; its vertical bolt end distances are no smaller than the plate upper end distance 70 mm. (This information is required because the fixed attachment location and member edge clearances define eccentric bolt loading and conservative web bearing consistently.)

The fin plate and its bolt group transfer the full shear on the assessed side. The applied end moment is transferred by the beam flanges. (This information is required because the action distribution defines the component forces consistently.)

The plate thickness is 15 mm. (This information is required because the selected plate thickness fixes the object being checked consistently.)

The lower flange partial penetration butt weld has an effective throat of 12 mm over the full secondary flange width; its groove angle is at least 60 degrees. The upper flange weld is full penetration, using matching consumables. (This information is required because the fixed weld preparation defines the flange weld check consistently.)

The supporting attachment uses two equal C-shaped weld groups sharing the full 400 kN shear. The weld-line model has width b = 88.55 mm, height d = 573 mm and cope interruption n = 15 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 162.62 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 4.2 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

2. Reference Solution

2.1 Reference data and material basis

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

Use f_y=355 N/mm² and f_u=490 N/mm² for the plate and web, γ_M0=γ_M1=1.0, γ_M2=1.25, and M20 class 8.8 bolt properties A_s=245 mm², f_ub=800 N/mm² and α_v=0.6. The connected section is UB 610 x 229 x 125, with web thickness 11.9 mm. These are standard section and material data.

2.2 Eccentric bolt group shear

L_j=7−160=360 mm,  β_Lj=0.985000.

F_v,Rd=(0.6800245)/(1.25)β_Lj10^(−3)=92.669 kN.

β=(6z)/(nn+1p)=(680)/(7860)=0.142857.

V_Rd,bolts=(nF_v,Rd)/(sqrt(1+nβ^(2)))=458.69 kN>400 kN.

The parameter nβ is the ratio of the extreme horizontal bolt force to the direct vertical force in the elastic bolt group. The long-joint factor follows the retained conservative worked-example treatment.

2.3 Directional bearing in the connected components

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

F_b,Rd=k_1α_bf_udt/γ_M2.

For a single vertical bolt line, vertical bearing uses k_1,v=min2.8e_2/d_0−1.7,2.5 and α_b,v=mine_1/3d_0,p/3d_0−0.25,f_ub/f_u,1. Horizontal bearing uses k_1,h=min2.8e_1/d_0−1.7,1.4p/d_0−1.7,2.5 and α_b,h=mine_2/3d_0,f_ub/f_u,1.

Component | k_1,v | α_b,v | k_1,h | α_b,h

Plate | 2.500000 | 0.659091 | 2.118182 | 0.909091

Connected web | 2.500000 | 0.659091 | 2.118182 | 0.909091

Component | F_b,v,Rd kN | F_b,h,Rd kN | Group resistance kN

Plate | 193.77 | 226.45 | 1030.60

Connected web | 153.73 | 179.65 | 817.61

V_Rd,bearing=(n)/(sqrt(1/F_b,v,Rd^(2)+nβ/F_b,h,Rd^(2))).

Both group bearing resistances exceed the component action 400 kN. Connected web bearing uses the supplied minimum end clearance conservatively; larger actual clearances do not reduce resistance. Unrounded coefficients are used throughout.

2.4 Plate shear and block tearing

According to Reference: SCI P358 fin plate shear checks; SS EN 1993-1-8 Section 3.10.2.

A_g=50015=7500,  A_v,net=500−72215=5190 mm^(2).

A_nt=60−1115=735, A_nv=500−70−7−0.52215=4305 mm^(2).

V_g,Rd=(A_gf_y)/(1.27sqrt(3)γ_M0)=1210.39 kN, V_net,Rd=(A_v,netf_u)/(sqrt(3)γ_M2)=1174.61 kN.

V_block,Rd=(0.5f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0)=1026.41 kN.

The plate shear resistance is 1026.41 kN and exceeds 400 kN.

2.5 Secondary web shear

According to Reference: SS EN 1993-1-1 Section 6.2.6 and the local web area model in the worked example.

A_v=15900−222919.6+11.9+212.719.6=7654.28 mm^(2), A_v,net=A_v−72211.9=5821.68 mm^(2).

V_g,Rd=1568.82 kN,  V_net,Rd=1317.57 kN.

The local web shear check passes against 400 kN. The plate is short because z=80≤t/0.15=100 mm.

Documentation Note: The source net web resistance is not the value obtained from its displayed area and denominator. It is recalculated here; the net section controls the local web shear resistance. The pass conclusion is unchanged.

2.6 Flange force and partial penetration weld

According to Reference: SS EN 1993-1-8 Section 4.7.2 and directional weld normal stress limit.

F_f,Ed=(4001000)/(612.2−19.6)=674.99 kN.

F_f,Rd=22919.634510^(−3)=1548.50 kN.

q_w,Rd=(0.947012)/(1.25)10^(−3)=4.06080 kN/mm, F_w,Rd=4.06080229=929.92 kN.

The flange and selected lower flange weld both exceed the flange force. Matching full penetration weld resistance follows that of the connected weaker part; supporting member local resistance and joint stiffness are outside this component task. Welding precedes any final tightening if a separate slip-critical bolt specification is later adopted.

2.7 Supporting C shaped weld verification

According to Reference: BCA supporting weld worked-example calculation; SS EN 1993-1-8 Section 4.5, simplified method.

L=d−2n+2b−n,  x_c=b^(2)−n^(2)/L,  y_c=d/2.

L=690.1000 mm, x_c=11.036230 mm, y_c=286.5 mm.

J=(d−2n^(3))/(12)+d−2nx_c^(2)+2(b−x_c^(3)−n−x_c^(3))/(3)+b−nd/2^(2).

J=25792799.582 mm^(3), F=400/2=200 kN, M=Fe=32524 kN mm.

For an envelope covering both moment signs, combine each direct component with the magnitude of its moment-induced component. Evaluate all segment endpoints; the norm of a linearly varying force vector cannot have an interior maximum greater than both endpoint values.

q_x≤F_x/L+M y−y_c/J,  q_y≤F_y/L+M x−x_c/J.

q_x,*=0.361268, q_y,*=0.387556, q_Ed,max≤0.529825 kN/mm.

The governing endpoint of this conservative envelope is x = 88.55, y = 573 mm.

q_w,Rd=(4.2470)/(sqrt(3)0.91.25)10^(−3)=1.013057 kN/mm,  q_Ed,max/q_w,Rd≤0.522996<1.

The supporting weld passes for the stated analytical geometry and prescribed eccentricity. No directional enhancement is needed to reach this result.

Documentation Note: The source-prescribed force-to-weld-centroid arm is supplied in Section 1 as upstream geometry. The earlier gross-centroid translation is withdrawn. All weld-group properties and endpoint forces use the same credited paths; none of the calculated results is used as an input.

2.8 Verification conclusion

The developed local plate, bolt and weld checks pass for the explicitly prescribed worked-example model. The model is fully stated in Section 1; overall member design and joint stiffness remain outside the developed component scope.

