> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Example 1; printed pages 32–43; PDF pages 42–53

C016 Documentation

0. Case Information

Case ID: C016

Title: Partial depth end plate Beam to beam

Source: SCI P358

Worked Example: Example 1

Source pages: Printed pp. 32–43; PDF pp. 42–53

1. Problem Definition

1.1 Problem Description

Check the beam-to-beam joint for the design forces shown in Figure 1.1. The yellow pages of SCI P358 are used for the initial selection of the connection detail.

Figure 1.1

Figure 1.2

Fixed-design verification target: the selected detail has S275 end plates 200 mm wide, 10 mm thick for the smaller beam and 12 mm thick for the larger beam, with M20 class 8.8 bolts. The original connection selection using the resistance tables is retained in Section 2.1.

Note: End-plate size and details are governed by the larger beam; the smaller beam therefore has a 200 × 10 mm plate rather than the recommended 150 × 10 mm plate.

1.2 Extracted Information from Figure

A 610 × 229 × 140 UKB supports a 406 × 178 × 74 UKB on one side and a 533 × 210 × 92 UKB on the other. All members are S275. The smaller and larger beams carry design shears of 340 kN and 550 kN respectively. Both have a 50 mm top-flange notch; the smaller-beam notch is labelled l_n=120 mm. The smaller beam’s lower flange is chamfered to clear the bolts. Each end plate has two bolt columns 140 mm apart, at 70 mm vertical pitch and 40 mm top and bottom end distances. The smaller and larger connections have four and six rows respectively. All indicated welds have 6 mm leg length.

The supporting-web detail gives a 90 mm upper boundary distance and a 357 mm lower boundary distance for the four-row shear region, together with the 140 mm transverse bolt spacing.

1.3 Additional Input Data

For the larger beam, the clear notch length is 110 mm. (This information is required because its notch length is needed to calculate the eccentric moment at the critical section consistently.)

Both supported beams are restrained against lateral-torsional buckling. (This information is required because the restraint condition is needed to determine the applicable notch-stability checks consistently.)

For the bolt checks, use 22 mm clearance holes and assume that the bolt shear plane passes through the threaded portion. (This information is required because the hole size and shear-plane assumption are needed to establish bolt bearing and shear resistances consistently.)

For the short notched beam lengths, assume that full elastic section resistance can be reached; no separate section-class check is included. (This information is required because the resistance assumption is needed to establish the scope and basis of the notched-section checks consistently.)

2. Reference Solution

2.1 Connection design using resistance tables

Figure 2.1

According to Reference: SCI P358, Table G.4,

For the 406 × 178 × 74 UKB S275, use a 200 × 10 mm end plate, 6 mm fillet welds, M20 class 8.8 bolts at 140 mm cross centres and four rows. The table values for a 150 × 10 mm plate may be used for the 200 × 10 mm plate.

V_Rd=394 kN>340 kN,  l_n,max=192 mm>120 mm.

For the 533 × 210 × 92 UKB S275, use a 200 × 12 mm plate, 6 mm fillet welds, M20 class 8.8 bolts at 140 mm cross centres and six rows.

V_Rd=621 kN>550 kN,  l_n,max=186 mm>122 mm.

The 122 mm comparison also exceeds the adopted 110 mm clear notch, so the tabulated limit is satisfied.

The supporting-web thickness is 13.1 mm. The minimum supporting thicknesses from the connection resistances are:

3.7+3.9=7.6 mm<13.1 mm.

The connection is adequate. These minima are based on connection resistance rather than applied shear. If necessary the actual minimum is:

3.7(340)/(394)+3.9(550)/(621)=6.7 mm.

2.2 Summary of full design checks

Check | 406 UKB resistance / demand | 533 UKB resistance / demand | Supporting 610 UKB

1 Detailing | Recommendations adopted | Recommendations adopted | Recommendations adopted

2 Welds | Full-strength weld adopted | Full-strength weld adopted | Not applicable

3 | Not applicable | Not applicable | Not applicable

4 Web shear | 394 / 340 kN | 621 / 550 kN | Not applicable

5 Notch bending | 85.1 / 44.2 kNm | 140 / 67 kNm | Not applicable

6 Local notch stability | 412.8 / 120 mm | 533.1 / 110 mm | Not applicable

7 Overall stability | Beam restrained | Beam restrained | Not applicable

8 Bolt group | 602 / 340 kN | 902 / 550 kN | Not applicable

9 Plate shear | 691 / 340 kN | 1195 / 550 kN | Not applicable

10 Support shear and bearing | Not applicable | Not applicable | 742 / 354 kN shear; 174 / 88 kN bearing

2.3 Connection design following the design procedures

2.3.1 Check 1 Recommended detailing practice

The plates are 200 × 10 mm and 200 × 12 mm. Their heights are 290 mm and 430 mm, both exceeding 0.6h_b1 for their beams. Use M20 class 8.8 bolts at 140 mm cross centres.

2.3.2 Check 2 Supported beam welds

According to Reference: SCI P358, partial-depth end-plate design procedure, Check 2,

The basic requirement for web-to-plate fillet welds is a≥0.40t_w,b1.

a=(6)/(sqrt(2))=4.24 mm.

For the 406 beam, 0.409.5=3.8 mm < 4.24 mm. For the 533 beam, 0.4010.1=4.04 mm < 4.24 mm. Both welds are satisfactory.

2.3.3 Check 4 Supported beam web in shear

According to Reference: SCI P358, design procedure, Check 4,

V_Ed≤V_c,Rd=(A_vf_y,b1)/(sqrt(3)γ_M0),  A_v=0.9h_pt_w,b1.

For 406 × 178 × 74 UKB:

A_v=0.92909.5=2480 mm^(2).

With t_f=16.0 mm, f_y=275 N/mm² and γ_M0=1.0:

V_pl,Rd=(2480275)/(sqrt(3)1.0)10^(−3)=394 kN>340 kN.

For 533 × 210 × 92 UKB:

A_v=0.943010.1=3909 mm^(2).

With t_f=15.6 mm, f_y=275 N/mm²:

V_pl,Rd=(3909275)/(sqrt(3)1.0)10^(−3)=621 kN>550 kN.

Both webs are satisfactory.

2.3.4 Check 5 Supported beam resistance at a notch

According to Reference: SCI P358, design procedure, Check 5,

Verify shear and bending interaction:

V_Edt_p+l_n≤M_v,N,Rd.

Low shear requires V_Ed≤0.5V_pl,N,Rd, where:

V_pl,N,Rd=(A_v,Nf_y,b1)/(sqrt(3)γ_M0).

406 × 178 × 74 UKB:

Figure 2.3.1

A_Tee=363−169.5+16179.5=6169 mm^(2).

A_v,N=6169−179.516+9.5+210.2(16)/(2)=3536 mm^(2).

V_pl,N,Rd=(3536275)/(sqrt(3)1.0)10^(−3)=561 kN.

0.5V_pl,N,Rd=281 kN < 340 kN, so high shear applies:

M_v,N,Rd=(f_y,b1W_el,N,y)/(γ_M0)1−(2V_Ed)/(V_pl,N,Rd)−1^(2).

Taking area moments about the bottom flange gives:

z=(179.5168+3479.5347/2+16)/(179.516+3479.5)=105 mm.

I_yy=(179.516^(3))/(12)+179.51697^(2)10^(−4)

​+(9.5347^(3))/(12)+3479.584.5^(2)10^(−4)=8370 cm^(4).

W_el,N,y=(8370×10^(4))/(258)10^(−3)=324 cm^(3).

M_v,N,Rd=324×10^(3)2751−(2340)/(561)−1^(2)10^(−6)=85.1 kNm.

V_Edt_p+l_n=34010+12010^(−3)=44.2 kNm<85.1 kNm.

533 × 210 × 92 UKB:

Figure 2.3.2

A_Tee=483−15.610.1+15.6209.3=7986 mm^(2).

A_v,N=7986−209.315.6+10.1+212.7(15.6)/(2)=4998 mm^(2).

V_pl,N,Rd=(4998275)/(sqrt(3))10^(−3)=794 kN.

0.5V_pl,N,Rd=397 kN < 550 kN, so high shear applies. Taking moments of area gives:

z=(209.315.615.6/2+467.410.1467.4/2+15.6)/(209.315.6+467.410.1)=151 mm.

I_yy=(209.315.6^(3))/(12)+209.315.6143.2^(2)10^(−4)

​+(10.1467.4^(3))/(12)+467.410.198.3^(2)10^(−4)=19858 cm^(4).

W_el,N,y=(19858×10^(4))/(332)10^(−3)=598 cm^(3).

M_v,N,Rd=598×10^(3)2751−(2550)/(794)−1^(2)10^(−6)=140 kNm.

V_Edt_p+l_n=550110+1210^(−3)=67 kNm<140 kNm.

The source assumes full elastic resistance can be reached because the notched length is relatively small; a separate section-class check is not undertaken.

Documentation Note: The first problem drawing labels the smaller-beam notch ln = 120 mm, whereas the later calculations use 110 mm and an overall lever arm of 120 mm. The earlier explicit 120 mm notch is retained for the smaller beam, giving lever arm 130 mm and moment 44.2 kNm instead of 41 kNm. Its local-stability comparison and summary are aligned to 120 mm. Both remain satisfactory. For the larger beam the explicitly calculated clear notch 110 mm and overall 122 mm lever arm are retained. The larger-beam source centroid substitution contains isolated 483 mm terms where the web length is 467.4 mm; the consistent geometry giving 151 mm is used. Its moment-resistance conversion is 10^-6 for Nmm to kNm, rather than the source’s printed 10^-3; the stated 140 kNm is retained.

2.3.5 Check 6 Local stability of notched beam

According to Reference: SCI P358, design procedure, Check 6,

For a restrained S275 beam with one flange notched:

d_n,t≤h_b1/2.

l_n≤h_b1 if h_b1/t_w,b1≤54.3.

l_n≤(160000h_b1)/(h_b1/t_w,b1^(3)) if h_b1/t_w,b1>54.3.

406 beam:

h_b1/2=412.8/2=206.4 mm>50 mm.

h_b1/t_w=412.8/9.5=43.5<54.3,  120<412.8 mm.

533 beam:

h_b1/2=533.1/2=266.6 mm>50 mm.

h_b1/t_w=533.1/10.1=52.8<54.3,  110<533.1 mm.

Both notches are satisfactory. Overall stability Check 7 is not applicable because the beams are restrained.

2.3.6 Check 8 Bolt group

According to Reference: SCI P358, design procedure, Check 8; BS EN 1993-1-8, Table 3.4,

For the bolt checks, use the standard 22 mm clearance holes and conservatively use the threaded tensile-stress area for bolt shear, as in the design procedure. These checking assumptions are stated in Section 1.3.

V_Ed≤F_Rd,  F_Rd=nF_b,Rd,F_b,Rd≤0.8F_v,Rd,0.8nF_v,Rd,F_b,Rd>0.8F_v,Rd.

F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6800245)/(1.25)10^(−3)=94 kN.

F_b,Rd=minF_b,Rd,p,F_b,Rd,2,  F_b,Rd,i=(k_1,iα_b,if_u,idt_i)/(γ_M2).

Supporting-beam bearing is verified in Check 10.

Figure 2.3.3

For both end plates:

k_1,p=min2.8(30)/(22)−1.7,1.4(140)/(22)−1.7,2.5=min2.12,7.21,2.5=2.12.

α_b,p=min(40)/(322),(70)/(322)−(1)/(4),(800)/(410),1=min0.61,0.81,1.95,1=0.61.

406 beam:

F_b,Rd,p=(2.120.614102010)/(1.25)10^(−3)=85 kN>0.894=75.2 kN.

F_Rd=0.8894=602 kN>340 kN.

Figure 2.3.4

533 beam:

F_b,Rd,p=(2.120.614102012)/(1.25)10^(−3)=102 kN>75.2 kN.

F_Rd=0.81294=902 kN>550 kN.

Both bolt groups are satisfactory.

2.3.7 Check 9 End plate in shear

According to Reference: SCI P358, design procedure, Check 9,

V_Ed≤V_Rd,min=minV_Rd,g,V_Rd,n,V_Rd,b.

V_Rd,g=(2h_pt_p)/(1.27)(f_y,p)/(sqrt(3)γ_M0),  V_Rd,n=(2A_v,netf_u,p)/(sqrt(3)γ_M2).

For h_p>1.36p_3:

V_Rd,b=2(f_u,pA_nt)/(γ_M2)+(f_y,pA_nv)/(sqrt(3)γ_M0).

The cross-sectional partial factor used in the source is 1.1, and the bolt/plate bearing factor is 1.25.

406 beam:

Figure 2.3.5

V_Rd,g=(229010)/(1.27)(275)/(sqrt(3)1)10^(−3)=725 kN.

A_v,net=29010−42210=2020 mm^(2).

V_Rd,n=(22020410)/(sqrt(3)1.1)10^(−3)=869 kN.

1.36p_3=1.36140=190 mm<290 mm.

A_nt=1030−22/2=190 mm^(2).

A_nv=10290−40−4−0.522=1730 mm^(2).

V_Rd,b=2(410190)/(1.1)+(2751730)/(sqrt(3)1)10^(−3)=691 kN.

V_Rd,min=min725,869,691=691 kN>340 kN.

533 beam:

Figure 2.3.6

V_Rd,g=(243012)/(1.27)(275)/(sqrt(3))10^(−3)=1290 kN.

A_v,net=43012−62212=3576 mm^(2).

V_Rd,n=(23576410)/(sqrt(3)1.1)10^(−3)=1539 kN.

A_nt=1230−22/2=228 mm^(2).

A_nv=12430−40−6−0.522=3228 mm^(2).

V_Rd,b=2(410228)/(1.1)+(2753228)/(sqrt(3))10^(−3)=1195 kN.

V_Rd,min=min1290,1539,1195=1195 kN>550 kN.

Both plates are satisfactory. No additional end-plate bending check is required: 1.36 × 140 = 190 mm is below both plate heights, 290 mm and 430 mm.

2.3.8 Check 10 Supporting beam shear and bearing

According to Reference: SCI P358, design procedure, Check 10,

Figure 2.3.7

The local shear demand is the sum of the contributions from both beams. Over the upper four rows:

550(4)/(6)+340=707 kN, or 354 kN per shear plane.

V_Rd,min=min(A_vf_y,2)/(sqrt(3)γ_M0),(A_v,netf_u,2)/(sqrt(3)γ_M2).

e_t=min90,5d=90 mm, e_b=min357,p_3/2,5d=70 mm.

For one plane:

A_v=13.190+4−170+70=4847 mm^(2).

The supporting flange is 22.1 mm thick, so f_y=265 N/mm².

(A_vf_y)/(sqrt(3)γ_M0)=(4847265)/(sqrt(3)1)10^(−3)=742 kN.

A_v,net=4847−42213.1=3694 mm^(2).

(A_v,netf_u)/(sqrt(3)γ_M2)=(3694410)/(sqrt(3)1.1)10^(−3)=795 kN.

V_Rd,min=742 kN>354 kN.

Bearing demand and resistance:

(V_Ed,1)/(2n_1)+(V_Ed,3)/(2n_3)≤F_b,Rd=(k_1,b2α_df_u,b2dt_w,b2)/(γ_M2).

k_1,b2=min1.4(140)/(22)−1.7,2.5=2.5.

α_d=min(70)/(322)−0.25,(800)/(410),1=0.81.

F_b,Rd=(2.50.814102013.1)/(1.25)10^(−3)=174 kN.

(550)/(26)+(340)/(24)=88 kN<174 kN.

The supporting web is satisfactory in shear and bearing.

Documentation Note: The source gross-area definition includes a leading 2 but its 4847 mm² substitution and resistance are for one shear plane, paired with a per-plane demand of 354 kN. The area expression is aligned with that per-plane basis. The source net-section resistance label shows γM0, while the general expression and substitution use 1.1 for γM2; the label is aligned to the actual calculation. The original capacities and adequacy conclusions are unchanged.

