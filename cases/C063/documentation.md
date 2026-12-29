> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

High Strength Steel Design and Execution Guide; Example 1; printed pages 138–144; PDF pages 151–157

C063 Documentation

0. Case Information

Case ID: C063 Title: Tension member (S460) Source: SCI P432 - High Strength Steel Design & Execution Guide Worked Example: Appendix C, Example 1 Source pages: Printed pp. 138-144

1. Problem Definition

1.1 Problem Description

Verify the adequacy of the internal steelwork tension member and its connection.

The design checks cover:

Tension resistance of the SHS.

Resistance of the SHS to local shear.

Resistance of the connection plate.

Resistance of the bolts.

Resistance of the fillet welds.

Design force for ultimate limit state

Design tension force

N_Ed=1220 kN

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The design tension force acts axially along the member and connection.

Six bolts are arranged in two rows of three bolts.

The longitudinal dimensions shown along the bolt group and connection are 60 mm, 75 mm, 75 mm, 60 mm and 275 mm.

The transverse bolt-group dimensions shown are 40 mm, 80 mm and 40 mm.

Additional Information:

Fixed member and connection: cold-formed 120 × 120 × 6.3 SHS in S460 steel; 160 × 545 × 40 mm S355 connection plate; and M30 Class 8.8 bolts in a Class A bearing-type connection. (This information is required to fix the member and connection being checked and to reproduce the section, plate and bolt resistance checks consistently with the reference solution.)

The connection is treated as not exposed to weather or other corrosive influences. (This information is required to reproduce the applicable bolt-spacing and edge-distance limits consistently with the reference solution.)

The plate is connected to the SHS by four longitudinal fillet-weld lines over the 275 mm connection region, using an 8 mm weld leg length. (This information is required to reproduce the local shear and fillet-weld resistance checks consistently with the reference solution.)

2. Reference Solution

2.1 Section Properties

Cold formed 120 × 120 × 6.3 SHS in S460 steel.

According to Reference: EN 10219-2, Table B.2.

Depth of section

h=120 mm.

Width of section

b=120 mm.

Wall thickness

t=6.3 mm.

Cross-sectional area

A=2730 mm².

For S460 MH steel:

According to Reference: EN 10219-1, Table B.5.

For thickness t≤16 mm:

f_y=460 N/mm^(2),  f_u=530 N/mm^(2)

Steel plate for connection: 160 × 545 × 40 S355.

Thickness of plate

For S355 steel:

According to Reference: EN 10025-2, Table 6.

For the 40 mm plate:

t_p=40 mm,  f_y=345 N/mm^(2),  f_u=470 N/mm^(2)

2.2 Connection Details

Figure 2.2

According to Reference: EN 1993-1-8, 3.4.1(1).

M30 Class 8.8 bolts (Class A: Bearing type connection).

Bolt diameter and hole diameter:

d=30 mm,  d_0=32 mm

According to Reference: P363, Page D-381.

Tensile stress area of the bolt:

According to Reference: EN 1993-1-8, Table 3.1.

A_s=561 mm^(2),  f_yb=640 N/mm^(2),  f_ub=800 N/mm^(2)

Dimensions:

e_1=60 mm, e_2=40 mm, p_1=75 mm, p_2=80 mm

Dimensional limits for a connection that is not exposed to the weather or other corrosive influences.

According to Reference: EN 1993-1-8, Table 3.3.

End and edge distances:

1.2d_0=1.232=38.4 mm<e_1=60 mm

1.2d_0=38.4 mm<e_2=40 mm

Spacing limits:

For the 40 mm plate, 14t_p=560 mm>200 mm, so the 200 mm upper limit governs.

2.2d_0=70.4 mm<p_1=75 mm<200 mm

2.4d_0=76.8 mm<p_2=80 mm<200 mm

Therefore, the detailing of the connection is satisfactory.

2.3 Partial Factors for Resistance

For the resistance checks, use the following partial factors:

γM0 = 1.0 for EN 1993-1-1 section resistance; γM2 = 1.1 for EN 1993-1-1 net-section tension resistance in accordance with the UK National Annex; γM2 = 1.25 for EN 1993-1-8 connection resistance.

Documentation Note: The source worked example uses the EN 1993-1-1 recommended value γM2 = 1.25 while noting that the UK National Annex gives γM2 = 1.1. For benchmark consistency with the stated UK National Annex basis, the EN 1993-1-1 net-section tension check is corrected to γM2 = 1.1; EN 1993-1-8 checks retain γM2 = 1.25.

2.4 Resistance of the SHS

2.4.1 Tension Resistance

According to Reference: EN 1993-1-1, 6.2.3(1), Eq. 6.5.

Verify that:

(N_Ed)/(N_t,Rd)<1.0

The design tension resistance of the cross-section is:

According to Reference: EN 1993-1-1, Eq. 6.6.

N_t,Rd=(Af_y)/(γ_M0)

N_t,Rd=(2730460)/(1.0)×10^(−3)=1260 kN

(1220)/(1260)=0.97<1.0

Therefore, the tension resistance of the SHS cross-section is adequate.

2.4.2 Resistance to Local Shear

The resistance to local shear in the SHS member is given by:

According to Reference: EN 1993-1-1, Eq. 6.18.

V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)

The effective shear area is:

A_v=h_pt

where h_p is the length of the plate welded to the SHS multiplied by the number of welds.

h_p=4275=1100 mm

A_v=11006.3=6930 mm^(2)

V_pl,Rd=(6930460/sqrt(3))/(1.0)×10^(−3)=1840 kN

(N_Ed)/(V_pl,Rd)=(1220)/(1840)=0.66<1.0

Therefore, the shear resistance of the SHS at the steel plate weld connection is adequate.

2.5 Resistance of the Steel Plate

Four possible types of failure should be considered when determining the tension resistance of the steel plate.

Figure 2.5

2.5.1 Tension Failure

According to Reference: EN 1993-1-1, 6.2.3(1), Eq. 6.5.

Verify that:

(N_Ed)/(N_t,Rd)<1.0

For a cross section with holes, the design tension resistance is taken as the smaller of Npl,Rd and Nu,Rd.

According to Reference: EN 1993-1-1, 6.2.3(2), Eq. 6.6.

Tension resistance of the gross area:

Gross area:

A=A_p=2e_2+p_2t_p=16040=6400 mm^(2)

N_pl,Rd=(Af_y)/(γ_M0)=(6400345)/(1.0)×10^(−3)=2210 kN

Tension resistance of the net area:

According to Reference: EN 1993-1-1, Eq. 6.7 and 6.2.2.2.

Net area:

A_net=A_p−2d_0t_p=6400−23240=3840 mm^(2)

N_u,Rd=(0.9A_netf_u)/(γ_M2)

N_u,Rd=(0.93840470)/(1.1)×10^(−3)=1480 kN

Since N_u,Rd<N_pl,Rd, the tension resistance of the plate is:

N_t,Rd=1480 kN

(1220)/(1480)=0.82<1.0

Therefore, the resistance of the steel plate to tension of the gross and net area is adequate.

2.5.2 Block Tearing Failure

For block tearing, since p_2=2e_2, failure types 1 and 2 are equally critical. The resistance of the plate to failure types 1 and 2 is calculated in the same way. Figure 2.5.2 illustrates how the plate resists block tearing failure type 1.

Figure 2.5.2

Verify that N_Ed/V_eff,1,Rd≤1.0.

According to Reference: EN 1993-1-8, 3.10.2(2).

For a symmetric bolt group subject to concentric loading, the design block tearing resistance V_eff,1,Rd is determined from:

V_eff,1,Rd=(f_uA_nt)/(γ_M2)+(1)/(sqrt(3))(f_yA_nv)/(γ_M0)

where Ant is the net area subject to tension and Anv is the net area subject to shear.

Net tension area:

A_nt=p_2−d_0t_p=80−3240=1920 mm^(2)

Net shear area:

A_nv=2e_1−(d_0)/(2)t_p=260−(32)/(2)40=3520 mm^(2)

V_eff,1,Rd=(4701920)/(1.25)+(1)/(sqrt(3))(3453520)/(1.0)10^(−3)=1420 kN

(1220)/(1420)=0.86<1.0

Therefore, the block tearing resistance of the steel plate is adequate.

The governing steel-plate resistance is therefore the block-tearing resistance of 1420 kN, which exceeds the design tension force of 1220 kN.

2.6 Resistance of the Bolts

Verify that N_Ed/F_Rd,joint≤1.0, where F_Rd,joint is the resistance of the group of bolts.

2.6.1 Design Bearing Resistance of a Single Bolt

According to Reference: EN 1993-1-8, Table 3.4.

F_b,Rd=(k_1α_bf_udt_p)/(γ_M2)

where α_b is the smaller of α_d, f_ub/f_u and 1.0.

For end bolts:

α_d=(e_1)/(3d_0)=(60)/(332)=0.625

For inner bolts:

α_d=(p_1)/(3d_0)−(1)/(4)=(75)/(332)−(1)/(4)=0.531

Taking the smallest α_d:

Taking the smallest value gives α_d=0.531. Also:

(f_ub)/(f_u)=(800)/(470)=1.70

Therefore:

α_b=0.531

For edge bolts, k_1 is the smallest of 2.8e_2/d_0−1.7, 1.4p_2/d_0−1.7 and 2.5.

k_1=min2.8(e_2)/(d_0)−1.7, 1.4(p_2)/(d_0)−1.7, 2.5=1.80

For inner bolts, k_1 is the smallest of 1.4p_2/d_0−1.7 and 2.5. The same governing value applies.

The same governing value applies to the inner bolts, so k_1=1.80.

Taking the smallest k_1, the design bearing resistance of a single bolt is:

F_b,Rd=(1.800.5314703040)/(1.25)10^(−3)=431 kN

Therefore, the design bearing resistance of a single bolt is 431 kN.

2.6.2 Design Shear Resistance of a Single Bolt

According to Reference: EN 1993-1-8, Table 3.4.

For Class 8.8 bolts, assuming that the shear plane passes through the threaded portion of the bolt, α_v=0.6.

The tensile stress area of the bolt is A_s=561 mm².

F_v,Rd=(α_vf_ubA_s)/(γ_M2)

F_v,Rd=(0.6800561)/(1.25)10^(−3)=215 kN

Therefore, the design shear resistance of one bolt in single shear is 215 kN.

2.6.3 Design Resistance of the Bolt Group

For a single bolt:

F_b,Rd=431 kN > F_v,Rd=215 kN.

Therefore the resistance of the group of 6 bolts is:

F_Rd,joint=6215=1290 kN

According to Reference: EN 1993-1-8, 3.7(1).

Design shear force applied to the joint is:

F_v,Ed=N_Ed=1220 kN

(1220)/(1290)=0.95<1.0

Therefore six M30 grade 8.8 bolts are satisfactory.

2.7 Fillet Weld Design

The simplified method for calculating the design resistance of the fillet weld is used here. However, due to the orientation of the load relative to the longitudinal axis of the weld and the symmetry of the connection, the same result can be obtained by using the Directional method given in clause 4.5.3.2 of EN 1993-1-8.

Consider a fillet weld with an 8 mm leg length (i.e. throat a=0.7×8=5.6 mm).

a=0.78=5.6 mm

According to Reference: EN 1993-1-8, 4.5.3.3(1), Eq. 4.2.

Verify that F_w,Ed≤F_w,Rd.

The design weld resistance per unit length is:

According to Reference: EN 1993-1-8, Eq. 4.3 and Eq. 4.4.

For S355 steel, β_w=0.9. The ultimate strength f_u relates to the weaker part joined, therefore f_u=470 N/mm².

f_vw,d=(f_u/sqrt(3))/(β_wγ_M2)=(470/sqrt(3))/(0.91.25)=241 N/mm^(2)

Therefore, the design weld resistance per mm is:

F_w,Rd=f_vw,da=2415.610^(−3)=1.35 kN/mm

The effective weld length l is equal to the welded region between the plate and the SHS minus a leg length at either side of a continuous weld:

l=4275−28=1036 mm

The design weld force per mm is:

F_w,Ed=(N_Ed)/(l)=(1220)/(1036)=1.18 kN/mm

(F_w,Ed)/(F_w,Rd)=(1.18)/(1.35)=0.87<1.0

Therefore the design resistance of the weld with a leg length of 8 mm and throat thickness of 5.6 mm is satisfactory.

2.8 Weight Saving

The 120 × 120 × 6.3 SHS in S460 has a weight of 21.4 kg/m.

In addition, the lightest cold formed SHS which can resist the design tension force of 1220 kN with the same connection arrangement and material in S355 is 110 × 110 × 8.8 SHS. This has a weight of 26.40 kg/m.

The percentage weight saving from using S460 for the SHS section is 18.9%.

