> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 5.4.1 Example 2; printed pages 603-610; PDF pages 628-635

C111 Documentation

0. Case Information

Case ID: C111

Selection identifier: NC03

Title: Tension rod and gusset plate attachment

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 5.4.1 Example 2

Source pages: Printed pp. 603-610; PDF pp. 628-635

1. Problem Definition

1.1 Problem Description

Verify the connecting plate, single bolt connection and support attachment welds in a tension rod and turnbuckle assembly carrying 80 kN. This task covers the stated plate bolt and weld checks. It does not determine the proprietary turnbuckle rating, threaded rod resistance or overall supporting member resistance.

Figure 1.1

1.2 Extracted Information from Figure

An S275 30 mm diameter steel rod is connected through a turnbuckle to S275 plates, both labelled 15 mm thick. Dimensions of 400 mm and 150 mm are marked alongside the rod end attachment. The support plate has dimensions labelled 200 mm and 150 mm. An M24 class 8.8 bolt is indicated. The tensile action follows the rod axis.

1.3 Additional Information

The connecting plate is 120 mm wide and has one 26 mm bolt hole centred across that width, with a 60 mm end distance in the force direction. Use one effective threaded bolt shear plane. (This information is required because the hole layout and shear plane are needed to evaluate net section, bolt shear and bearing consistently.)

Use matching S275 fillet welds with 10 mm leg length at both support attachment segments. Each segment has 120 mm effective length. The upper and lower fusion face angles are 60 and 120 degrees respectively. (This information is required because the fixed weld lengths and joint angles are needed to establish the effective throats and attachment resistance consistently.)

The attachment force acts transversely to both weld axes. Take its angles to the effective throat planes as 30 degrees for the upper segment and 60 degrees for the lower segment, with load sharing according to their transverse resistances. (This information is required because the force orientation and weld group idealisation are needed to evaluate the attachment consistently.)

2. Reference Solution

2.1 Connecting plate in tension

According to Reference: SS EN 1993-1-1, Section 6.2.3; SS EN 1993-1-8 and Singapore National Annex; BCA SSSS 2019 Section 5.4.1.

Use f_y=275 N/mm², f_u=410 N/mm², γ_M0=1.0 and γ_M2=1.25. The governing drawing gives t_p=15 mm. The explicitly fixed connecting plate width is b_p=120 mm.

A_g=12015=1800 mm^(2),  A_net=120−2615=1410 mm^(2).

N_pl,Rd=180027510^(−3)=495.00 kN,

N_u,Rd=(0.94101410)/(1.25)10^(−3)=416.23 kN.

The plate tension resistance is 416.23 kN, exceeding 80 kN.

Documentation Note: The governing drawing specifies 15 mm plates. Later calculations substitute 10 mm, which is corrected to 15 mm. The separately stated 120 mm connecting plate width is retained. The 150 mm annotation near the rod is not reinterpreted as a plate width. The printed net section result 227.49 kN also conflicts with the later 277.49 kN. Recalculation from the governing geometry gives 416.23 kN. No resistance value is introduced into Section 1.

2.2 Bolt shear and plate bearing

According to Reference: SS EN 1993-1-8, Table 3.4.

For M24 class 8.8, A_s=353 mm² and f_ub=800 N/mm²:

F_v,Rd=(0.6800353)/(1.25)10^(−3)=135.55 kN.

The centred hole gives e_2=120/2=60 mm. Therefore:

k_1=min2.860/26−1.7,2.5=2.5,

α_b=min(60)/(326),(800)/(410),1=0.76923.

F_b,Rd=(2.50.769234102415)/(1.25)10^(−3)=227.08 kN.

The bolt connection resistance is min135.55,227.08=135.55 kN, exceeding 80 kN.

Documentation Note: The original bearing factor 0.91 does not follow from the stated 60 mm end distance and 26 mm hole. It is corrected to 0.76923. Bearing is recalculated with the governing 15 mm plate. Bolt shear remains controlling.

2.3 Support attachment welds

According to Reference: SS EN 1993-1-8, Section 4.5.3 and Table 4.1.

For matching S275 welds, use f_u=410 N/mm², β_w=0.85 and γ_M2=1.25:

f_vw,d=(410)/(sqrt(3)0.851.25)=222.79 N/mm^(2).

For leg length s=10 mm, the effective throat is a=scosγ/2. Hence a_1=8.6603 mm and a_2=5.0000 mm. The directional amplification for transverse loading is:

Kθ=sqrt((3)/(1+2cos^(2)θ)).

For the upper segment, K_1=1.09545 and F_w,T,Rd,1=2.11366 kN/mm. For the lower segment, K_2=1.41421 and F_w,T,Rd,2=1.57526 kN/mm.

F_w,Rd=1202.11366+1.57526=442.67 kN>80 kN.

Documentation Note: The source weld calculation uses β_w=0.9 although the specified weld is S275. The S275 factor 0.85 is used consistently. The 120 mm effective attachment lengths are retained as fixed case data. The source bearing check uses a 75 mm side edge while the centred hole in the 120 mm connecting plate has 60 mm. Both give the same capped bearing factor of 2.5, so the smaller connecting plate distance is checked. The local plate bolt and weld conclusions remain satisfactory. This conclusion does not certify the unverified proprietary turnbuckle or supporting structure.

