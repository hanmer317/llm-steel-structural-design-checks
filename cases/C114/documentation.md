> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 2.6.1 Example 24; printed pages 462-475; PDF pages 487-500

C114 Documentation

0. Case Information

Case ID: C114

Selection identifier: NC09

Title: Hybrid welded and bolted beam splice

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 2.6.1 Example 24

Source pages: Printed pp. 462-475; PDF pp. 487-500

1. Problem Definition

1.1 Problem Description

Verify the developed bolted component checks for a hybrid beam splice with a welded upper flange and bolted web and lower flange. Check action distribution, bolt slip and bearing, the perforated tension flange and web splice resistance. The upper flange weld and a complete connection resistance classification are outside the numerical scope developed here.

Figure 1.1

1.2 Extracted Information from Figure

Two S355 UB 533 × 210 × 92 beams meet at a butt splice. The web cover plate is S355 and 12 mm thick. The lower flange cover plate is S355 and 16 mm thick. The web bolts form five vertical rows and two columns on each side of the splice. A vertical pitch of 80 mm, a 60 mm upper end distance, an 80 mm horizontal pitch and a 110 mm distance across the joint are marked. Lower flange bolt dimensions marked in the diagram include 50 mm end distances and 80 mm pitch. The upper flange is continuous through a welded joint.

1.3 Additional Information

The design moment is 100 kNm and the vertical design shear is 100 kN. There is no applied axial force. The direction of moment puts the bolted lower flange in tension. (This information is required because the actions and moment direction are needed to establish the flange and web forces consistently.)

Use M20 class 8.8 preloaded bolts in normal 22 mm holes. Each bolt has one effective friction interface with a Class A surface and slip factor 0.5. Check slip at ULS. Complete welding before final bolt tightening. (This information is required because the bolt specification, interface condition, limit state and erection sequence are needed to assess the hybrid connection consistently.)

The web plate is 440 mm deep with 60 mm upper and lower end distances and 50 mm horizontal free edge distances. Its bolt group on either side has ten bolts. The lower flange has eight bolts per side, 50 mm side and loaded end distances. The flange cover plate spans the full beam flange width. (This information is required because the unshown fixed dimensions and bolt counts are needed to check the selected splice consistently.)

The web bolt group is centred vertically on the beam overall depth. The beam web has a 50 mm horizontal loaded end distance. A 15 mm weld access hole is present at the upper web root. (This information is required because the local member end geometry is needed to establish bearing and net web shear areas consistently.)

Distribute moment between web and flanges in proportion to elastic second moments of area. The web transfers all vertical shear and its bolt group responds elastically to direct shear and the eccentric web moment. (This information is required because the load distribution idealisation is needed to derive the component actions consistently.)

2. Reference Solution

2.1 Reference data and material basis

According to Reference: BCA SSSS 2019 Section 2.6.1 Example 24; SCI P398 splice procedures; SS EN 1993-1-8 and Singapore National Annex.

The UB section data are h=533.1 mm, b=209.3 mm, t_w=10.1 mm, t_f=15.6 mm, r=12.7 mm, A=11700 mm² and I_y=55200 cm⁴. The clear depth between fillets is 476.5 mm. Retain the worked example material convention f_y=355 N/mm² and f_u=510 N/mm² for the beam and plates. Use γ_M0=1.0 and γ_M2=γ_M3=1.25 for the developed connection checks. The bolt properties are A_s=245 mm² and f_ub=800 N/mm².

2.2 Distribution of actions

According to Reference: SCI P398 STEP 1; SS EN 1993-1-8 Section 6.2.7.1.

I_w=(533.1−215.6^(3)10.1)/(12)10^(−4)=10641.23 cm^(4).

η_M=I_w/I_y=0.192776,

F_f,M=(1−η_M1001000)/(533.1−15.6)=155.99 kN.

The web share is M_w=19.278 kNm. The group centroid lies e=110/2+80/2=95 mm from the joint. Therefore:

M_ecc=1009510^(−3)=9.500 kNm,

M_group=19.278+9.500=28.778 kNm.

Each lower flange bolt transfers 155.99/8=19.499 kN. For the ten web bolts, take x=±40 mm and z=0,±80,±160 mm:

I_bolts=480^(2)+4160^(2)+1040^(2)=144000 mm^(2).

F_z,V=100/10=10 kN,

F_z,M=28.778100040/144000=7.994 kN,

F_x,M=28.7781000160/144000=31.975 kN.

F_v,max=sqrt(10+7.994^(2)+31.975^(2))=36.69 kN.

2.3 Preloaded bolt slip resistance

According to Reference: SS EN 1993-1-8 Sections 3.9.1 and 3.9.3, Tables 3.6 and 3.7.

F_p,C=0.780024510^(−3)=137.2 kN.

F_s,Rd=(1.010.5)/(1.25)137.2=54.88 kN.

This exceeds both the extreme web bolt demand 36.69 kN and the flange bolt demand 19.499 kN. Slip resistance passes at ULS under the specified interface conditions. Friction surface preparation or testing must support the prescribed slip factor. Final tightening follows welding for the stated hybrid detail.

2.4 Bolt bearing in web splice components

According to Reference: SS EN 1993-1-8 Table 3.4; the conservative directional bearing interaction used by the worked example.

The general bearing resistance is F_b,Rd=k_1α_bf_udt/γ_M2. For this layout k_1=2.5 in both directions. Plate vertical bearing has:

α_b,v=min[60/66,80/66−0.25,800/510,1]=0.909091.

Horizontal bearing has α_b,h=50/66=0.757576. Thus the 12 mm plate resistances are 222.55 kN vertically and 185.45 kN horizontally. The interaction is:

(17.994)/(222.55)+(31.975)/(185.45)=0.253<1.

The centred five-row beam web group has e_1,b=533.1−480/2=106.55 mm. This vertical end distance leaves the pitch controlling:

α_b,v=80/66−0.25=0.962121.

For t_w=10.1 mm, the bearing resistances are 198.24 kN vertically and 156.09 kN horizontally:

(17.994)/(198.24)+(31.975)/(156.09)=0.296<1.

Both web component bearing checks pass. The decimal coefficients are evaluated before rounding; the displayed factors 0.91, 0.96 and 0.76 are not substituted as exact values.

2.5 Lower flange bearing and tension

According to Reference: SS EN 1993-1-8 Table 3.4; SCI P358 and SCI P398 tension splice checks.

The flange transverse gauge is derived as 209.3−250=109.3 mm. The lower flange layout gives k_1=2.5 and α_b=50/66=0.757576. For the 16 mm cover plate and 15.6 mm beam flange:

F_b,Rd,plate=247.27 kN,  F_b,Rd,flange=241.09 kN.

Both exceed 19.499 kN per bolt. The beam tension flange areas are:

A_g=209.315.6=3265.08 mm^(2),

A_net=209.3−22215.6=2578.68 mm^(2).

N_pl,Rd=3265.0835510^(−3)=1159.10 kN,

N_u,Rd=(0.92578.68510)/(1.25)10^(−3)=946.89 kN.

The controlling flange tension resistance is 946.89 kN, exceeding 155.99 kN.

Documentation Note: The source heading mentions both the tension flange and cover plate, but only develops the beam flange gross and net tension calculations. Those calculations are retained without claiming an additional independently completed cover plate tension or block tearing check. The task description uses the same numerical scope.

2.6 Web cover plate shear and moment

According to Reference: SCI P398 web splice procedures; SS EN 1993-1-1 Section 6.2.10.

V_g,Rd=(44012355)/(1.27sqrt(3))10^(−3)=852.11 kN.

A_v,net=440−52212=3960 mm^(2),

V_net,Rd=(3960510)/(sqrt(3)1.25)10^(−3)=932.81 kN.

The controlling shear resistance is 852.11 kN, exceeding 100 kN. Since 100<852.11/2, no high shear bending reduction is needed:

W_el=(12440^(2))/(6)=387200 mm^(3),

M_el,Rd=38720035510^(−6)=137.46 kNm>28.778 kNm.

Documentation Note: The printed minimum list contains 9322.81 kN. It is corrected to the calculated 932.81 kN. Gross shear remains controlling and the adequacy conclusion is unchanged.

2.7 Beam web shear at the access hole

According to Reference: BCA SSSS 2019 Section 2.6.1, Check 3, local net web area model.

The local effective gross shear area includes one upper root access hole:

A_v=11700−2209.315.6+(10.1+212.715.6)/(2)−1510.1

A_v=5295.24 mm^(2).

V_g,Rd=5295.24355/sqrt(3)×10^(−3)=1085.31 kN.

A_net=5295.24−52210.1=4184.24 mm^(2),

V_net,Rd=(4184.24510)/(sqrt(3)1.25)10^(−3)=985.64 kN.

The controlling local web shear resistance is 985.64 kN, exceeding 100 kN.

2.8 Conclusion and task boundary

The developed ULS bolt slip and bearing, perforated tension flange, web plate shear and moment and beam web shear checks pass. This numerical conclusion does not certify the upper flange weld, lower flange plate block tearing, complete hybrid connection ductility or overall member resistance. These checks are not numerically developed in this example and are not added to the assessment scope merely because the connection sketch contains the associated components.

