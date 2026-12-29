> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 5.3.1 Example 1; printed pages 598-602; PDF pages 623-627

C110 Documentation

0. Case Information

Case ID: C110

Selection identifier: NC02

Title: Steel rod to plate weld arrangements

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 5.3.1 Example 1

Source pages: Printed pp. 598-602; PDF pp. 623-627

1. Problem Definition

1.1 Problem Description

Verify two fixed weld arrangements joining a steel tension rod to a steel plate under an applied tensile force of 200 kN. Check the rod gross section and the weld arrangements. Option 1 uses an eccentric flare bevel groove weld arrangement. Option 2 uses a slotted rod with four effective longitudinal fillet weld runs.

Figure 1.1

1.2 Extracted Information from Figure

The tension rod diameter is 50 mm. Option 1 places the round rod against the plate surface and uses flare groove welding. The cross-section annotations are 3R/4 and 3R/8, with R the rod radius. Option 2 places a 25 mm thick plate in a longitudinal slot in the rod and uses fillet welds along both sides of the plate. The applied load acts along the rod axis.

1.3 Additional Information

The rod, plate and matching weld metal are S275. (This information is required because the material specification is needed to determine the rod and weld resistances consistently.)

For the welds, use a design action equal to twice the applied tension. (This information is required because the specified weld action amplification is needed to reproduce both weld checks consistently.)

For Option 1, use GMAW and two effective longitudinal weld runs, each 150 mm long. Take the eccentricity of the amplified action as one rod radius. (This information is required because the welding process, fixed length, number of runs and load eccentricity are needed to establish the effective weld geometry and actions consistently.)

For Option 1, take the angle between the transverse resultant and the effective throat plane as 45 degrees. (This information is required because this geometric idealisation is needed to resolve the directional weld stresses consistently.)

For Option 2, use four effective longitudinal weld runs, each 100 mm long with 5 mm effective throat. Treat the layout as symmetric about the plate. (This information is required because the fixed weld dimensions and symmetry are needed to verify the selected arrangement consistently.)

For the fixed Option 1 detail, credit the conservative effective throat a=3R/8 specified by the worked-example model. This is an assigned minimum effective throat for checking; qualifying a welding procedure to achieve it is outside the task. The specified rod design yield strength is 275 N/mm². (This information is required because the credited effective throat and supplied rod property fix the source model without requiring an unsupported generic AWS inference consistently.)

2. Reference Solution

2.1 Material and rod resistance

According to Reference: SS EN 1993-1-1, Section 6.2.3; SS EN 1993-1-8, Section 4.5.3 and Singapore National Annex; BCA SSSS 2019, Section 5.3.1.

Use f_y=275 N/mm² for the rod, and f_u=410 N/mm², β_w=0.85, γ_M2=1.25 for the matching welds. The effective weld design action is 2F_Ed=400 kN. This amplification is a case specific requirement, not a general Eurocode load factor.

R=25 mm, A=π25^(2)=1963.50 mm^(2).

N_pl,Rd=1963.5027510^(−3)=539.96 kN>200 kN.

The weld shear strength is:

f_vw,d=(410)/(sqrt(3)0.851.25)=222.79 N/mm^(2).

2.2 Option 1 flare groove welds

According to Reference: BCA SSSS Section 5.3.1 assigned conservative throat model; SS EN1993-1-8 directional weld verification.

a=3R/8=9.375 mm,

F_w,L,Rd=222.799.37510^(−3)=2.08865 kN/mm.

The direct load alone requires:

L_req=(400)/(22.08865)=95.76 mm<150 mm.

This is a length comparison for the fixed 150 mm detail, not an additional design input.

M_Ed=40025=10000 kN mm.

For two 150 mm weld runs, the relevant line group inertia and extreme distance are:

J=2(150^(3))/(12)=562500 mm^(3),  y=75 mm.

q_L=(400)/(2150)=1.3333 kN/mm,

q_T=(1000075)/(562500)=1.3333 kN/mm.

For the prescribed 45 degree throat orientation, K=sqrt(1.5)=1.224745:

F_w,T,Rd=KF_w,L,Rd=2.55806 kN/mm.

SF=(1.3333)/(2.08865)^(2)+(1.3333)/(2.55806)^(2)=0.6792<1.

The fixed Option 1 welds pass the specified directional check.

Documentation Note: The original calculation specifies 150 mm welds but calculates the single run inertia using 192^(3)/12=589824 mm³. The earliest selected weld length, 150 mm, governs. Replacing that inconsistent inertia and consistently using the pair of welds changes the transverse line force from 0.636 to 1.333 kN/mm and the interaction from approximately 0.47 to 0.679. The pass conclusion is unchanged.

2.3 Option 2 symmetric fillet welds

a=5 mm,  F_w,L,Rd=222.79510^(−3)=1.11395 kN/mm.

L_req=(400)/(41.11395)=89.77 mm<100 mm.

F_w,Rd=41001.11395=445.58 kN>400 kN.

The symmetric Option 2 welds pass. The preference for a symmetric detail follows from avoiding the eccentric moment inherent in Option 1. Plate end fastening, fatigue and product qualification are outside this local weld verification.

Documentation Note: The 3R/8 relation is retained as the credited source-specific throat assumption, not presented as a verified general AWS D1.1:2015 rule for all GMAW flare-bevel welds. Rod fy=275 MPa is an explicit property of this fixed benchmark, rather than a claim about the product-standard minimum for every 50 mm S275 rod. The radius, 9.375 mm throat and 25 mm eccentricity are calculated in Section 2.

