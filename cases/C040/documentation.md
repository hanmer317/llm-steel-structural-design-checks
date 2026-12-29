> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3; Example E.1; printed pages 143–150; PDF pages 151–158

C040 Documentation

0. Case Information

Case ID: C040

Title: Unstiffened column base plate

Source: SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3

Worked Example: Example E.1

Source pages: Printed pp. 143–150; PDF pp. 151–158

1. Problem Definition

1.1 Problem Description

Verify the resistance of the unstiffened column base plate shown below.

Fixed-design verification target: the base arrangement with a 12 mm leg fillet weld to the tension flange. The original weld selection remains in Section 2.9.

References to clauses, etc. are to BS EN 1993-1-8 and its UK National Annex, unless otherwise stated.

Figure 1.1

Design values of forces at ULS:

Situation 1: M_Ed=350 kNm, N_Ed=−2000 kN (compression), V_Ed=75 kN.

Situation 2: M_Ed=350 kNm, N_Ed=−350 kN (compression), V_Ed=75 kN.

Sign convention is: force, tension positive; moment, clockwise positive (in the above elevation).

Note: the example considers a design moment in only one direction and for such a situation the base could be asymmetric. However, a symmetric arrangement is chosen, although the requirements for welding on the two flanges are considered separately.

1.2 Extracted Information from Figure

A 305 × 305 × 118 UKC column is centred on a 600 × 600 mm base plate. Two bolt lines, one on each side of the column, are 450 mm apart and 75 mm from the adjacent plate edges. Each line contains four bolts at 150 mm centres, with 75 mm end distances. The axial-force arrow N_Ed acts downwards; V_Ed and M_Ed denote the horizontal shear and bending moment at the column base.

1.3 Additional Input Data

The column is in S355 steel. (This information is required because the column strength is needed to check the flange and web resistances consistently.)

The base plate is 50 mm thick and in S275 steel. (This information is required because the plate thickness and strength are needed to determine the bearing width and T-stub bending resistance consistently.)

The concrete grade is C30/37, with typical foundation proportions. (This information is required because the concrete strength and foundation condition are needed to determine the bearing resistance consistently.)

The bolts are M24 grade 8.8, with 26 mm diameter holes. (This information is required because the bolt specification and connection dimensions are needed to establish the tension T-stub resistance consistently.)

The column has a sawn end. (This information is required because compression transfer in bearing must be established to assess the compression-flange weld consistently.)

For the tension T-stub, adopt the geometric parameter m_x=m=60 mm. (This information is required because the adopted T-stub geometry is needed to evaluate the effective lengths and plate bending resistance consistently.)

For typical foundation proportions, conservatively set the design joint bearing strength equal to the concrete design compressive strength, f_jd=f_cd. (This information is required because the adopted bearing-strength model is needed to determine the effective bearing width and compression resistance consistently.)

For the base-force model, take the tensile resultant on the bolt line and the compressive resultant through the centroid of the compression flange. (This information is required because the assumed resultant positions are needed to establish the lever arms and T-stub design forces consistently.)

2. Reference Solution

2.1 Dimensions and section properties

Column: from data tables for 305 × 305 × 118 UKC in S355.

According to Reference: SCI P363,

h_c=314.5 mm, b_c=307.4 mm.

t_f,c=18.7 mm, t_w,c=12.0 mm, r_c=15.2 mm.

W_el,y,c=1760000 mm^(3), W_pl,y,c=1960000 mm^(3).

A_c=15000 mm^(2).

Depth between flanges:

h_w,c=h_c−2t_f,c=314.5−2×18.7=277.1 mm.

Base plate: steel grade S275.

h_bp=600 mm, b_g,bp=600 mm, t_bp=50 mm.

Concrete: the concrete grade used for the base is C30/37.

Bolts: M24 8.8 bolts.

d=24 mm, d_0=26 mm, A_s=353 mm^(2) per bolt.

Number of bolts either side: n=4.

2.2 Material strengths

2.2.1 Column and base plate

The National Annex to BS EN 1993-1-1 refers to BS EN 10025-2 for values of nominal yield and ultimate strength. When ranges are given the lowest value should be adopted.

According to Reference: BS EN 1993-1-1, NA.2.4; BS EN 10025-2, Table 7,

For S355 steel and 16<t_f,c<40 mm:

f_y,c=R_eH=345 N/mm^(2),  f_u,c=R_m=470 N/mm^(2).

For S275 steel and 40<t_bp<63 mm:

f_y,bp=R_eH=255 N/mm^(2),  f_u,bp=R_m=410 N/mm^(2).

2.2.2 Concrete

For concrete grade C30/37:

According to Reference: BS EN 1992-1-1, Table 3.1,

f_ck=30 MPa=30 N/mm^(2).

The design compressive strength of the concrete is determined from:

According to Reference: BS EN 1992-1-1, 3.1.6(1) and UK National Annex, Table NA.1,

f_cd=(α_ccf_ck)/(γ_c).

Where α_cc=0.85 (conservative, according to the NA); γ_c=1.5 (for the persistent and transient design situation).

Thus,

f_cd=(0.85×30)/(1.5)=17 N/mm^(2).

For typical proportions of foundations (see the requirements of STEP 2), conservatively assume:

f_jd=f_cd=17 N/mm^(2).

2.2.3 Bolts

According to Reference: BS EN 1993-1-8, Table 3.1,

For 8.8 bolts:

f_yb=640 N/mm^(2),  f_ub=800 N/mm^(2).

2.3 Partial factors for resistance

Structural steel:

According to Reference: BS EN 1993-1-1, NA.2.15,

γ_M0=1.0,  γ_M1=1.0,  γ_M2=1.1.

Parts in connections:

According to Reference: BS EN 1993-1-8, UK National Annex, Table NA.1,

γ_M2=1.25  (bolts, welds, plates in bearing).

2.4 Distribution of forces at the column base

STEP 1.

The design moment resistance of the base plate depends on the resistances of two T-stubs, one for each flange of the column. Whether each T-stub is in tension or compression depends on the magnitudes of the axial force and bending moment. The design forces for each situation are therefore determined first.

2.4.1 Forces in column flanges

Forces at flange centroids, due to moment (situations 1 and 2):

N_L,f=(M_Ed)/(h−t_f)=(350)/(314.5−18.7)×10^(3)=1182 kN (tension).

N_R,f=−(M_Ed)/(h−t_f)=−(350)/(314.5−18.7)×10^(3)=−1182 kN (compression).

Forces due to axial force:

Situation 1:

N_L,f=N_R,f=N_Ed/2=−2000/2=−1000 kN.

Situation 2:

N_L,f=N_R,f=N_Ed/2=−350/2=−175 kN.

Total force, situation 1:

N_L,f=1182−1000=182 kN (tension).

N_R,f=−1182−1000=−2182 kN (compression).

Total force, situation 2:

N_L,f=1182−175=1007 kN (tension).

N_R,f=−1182−175=−1357 kN (compression).

In both cases, the left side is in tension and the right side is in compression. The resistances of the two T-stubs will therefore be centred along the lines shown below:

Figure 2.4

2.4.2 Forces in T stubs of base plate

Assuming that tension is resisted on the line of the bolts and that compression is resisted concentrically under the flange in compression, the lever arms from the column centre can be calculated as follows:

z_t=450/2=225 mm.

z_c=314.5−18.7/2=148 mm.

For both design situations, the left flange is in tension and the right in compression. Therefore, z_L=z_t and z_R=z_c.

For situation 1, which gives the greater value of design compression force:

N_L,T=(M_Ed)/(z_L+z_R)+(N_Edz_R)/(z_L+z_R).

N_L,T=(350)/(225+148)×10^(3)+(−2000×148)/(225+148)=144 kN.

N_R,T=−(M_Ed)/(z_L+z_R)+(N_Edz_L)/(z_L+z_R).

N_R,T=−(350)/(225+148)×10^(3)+(−2000×225)/(225+148)=−2144 kN.

For situation 2, which gives the greater value of tension on the left:

N_L,T=(350)/(225+148)×10^(3)+(−350×148)/(225+148)=799 kN.

N_R,T=−(350)/(225+148)×10^(3)+(−350×225)/(225+148)=−1149 kN.

2.5 Resistance of equivalent T stubs

2.5.1 Resistance of compression T stub

STEP 2.

The resistance of a T-stub in compression is the lesser of:

the resistance of concrete in compression under the flange (F_c,pl,Rd);

the resistance of the column flange and web in compression (F_c,fc,Rd).

2.6 Compressive resistance of concrete below column flange

The effective bearing area of the joint depends on the additional bearing width, as shown below.

Figure 2.6

Determine the available additional bearing width (c), which depends on the plate thickness, plate strength and joint strength.

According to Reference: BS EN 1993-1-8, Equation 6.5,

c=t_bpsqrt((f_y,bp)/(3f_jdγ_M0))=50sqrt((255)/(3×17×1.0))=112 mm.

The presence of welds is neglected.

Thus the dimensions of the bearing area are:

b_eff=2c+t_f,c=2×112+18.7=243 mm.

l_eff=2c+b_c=2×112+307.4=531 mm.

Area of bearing is:

A_eff=531×243=129000 mm^(2).

Thus, the compression resistance of the foundation is:

F_c,pl,Rd=A_efff_jd=129000×17×10^(−3)=2193 kN>N_R,T=2144 kN.

Maximum value, situation 1. Satisfactory.

2.7 Resistance of column flange and web in compression

The resistance of the column flange and web in compression is determined from:

According to Reference: BS EN 1993-1-8, 6.2.6.7(1), Equation 6.21,

F_c,fc,Rd=(M_c,Rd)/(h_c−t_f,c).

M_c,Rd is the design bending resistance of the column cross-section. If V_Ed>V_c,Rd/2, the effect of shear should be allowed for.

According to Reference: SCI P363,

V_c,Rd=856 kN,  V_Ed=75 kN.

By inspection, V_Ed<V_c,Rd/2. Therefore, the effects of shear may be neglected and hence M_c,Rd=675 kNm.

Therefore,

F_c,fc,Rd=(675×10^(6))/(314.5−18.7)×10^(−3)=2282 kN.

As F_c,pl,Rd<F_c,fc,Rd, the compression resistance of the right-hand T-stub is:

F_c,R,Rd=2193 kN.

F_c,R,Rd>N_R,T=2144 kN.

Maximum value, situation 1. Satisfactory.

Documentation Note: The source correctly calculates concrete resistance 2193 kN and column flange/web resistance 2282 kN, but reverses their inequality and selects 2282 kN although it defines the resistance as the lesser value. The earlier valid component resistances are retained, the inequality is corrected and the governing T-stub resistance is 2193 kN. This still exceeds the 2144 kN design compression demand, so the adequacy conclusion is unchanged.

2.8 Resistance of tension T stub

The resistance of the T-stub in tension is the lesser of:

the base plate in bending under the left column flange;

the column flange/web in tension.

According to Reference: BS EN 1993-1-8, 6.2.8.3(2),

Resistance of base plate in bending: the design resistance of the tension T-stub is given by:

According to Reference: BS EN 1993-1-8, 6.2.8.3, 6.2.6.11, 6.2.5 and 6.2.4.1(7),

F_t,pl,Rd=F_T,Rd=min{F_T,1−2,Rd,F_T,3,Rd}.

Where F_T,1−2,Rd is the ‘Mode 1 / Mode 2’ resistance in the absence of prying and F_T,3,Rd is the Mode 3 resistance (bolt failure).

According to Reference: BS EN 1993-1-8, Table 6.2,

F_T,1−2,Rd=(2M_pl,1,Rd)/(m).

M_pl,1,Rd=(0.25∑l_eff,1t_bp^(2)f_y,bp)/(γ_M0).

According to Reference: BS EN 1993-1-8, Table 6.6; SCI P398, STEP 3 Table 5.3,

∑l_eff,1 is the effective length of the T-stub, which is determined from Table 6.6. Since there are four bolts in the row, the effective lengths are given by Table 5.3 in STEP 3.

In most cases, the effective length of T-stub can be judged by inspection to be that for a simple yield line across the width of the base plate but, for illustration, the lengths for all possible yield-line patterns are evaluated below.

l_eff,1 is the smallest of the following lengths (in which the number of bolts has been taken as n=4):

Circular patterns:

l_eff,cp=22πm_x,  l_eff,cp=2πm_x+2e.

Non-circular patterns:

l_eff,nc=b_bp/2.

l_eff,nc=8m_x+2.5e_x.

l_eff,nc=6m_x+e+1.875e_x.

l_eff,nc=2m_x+0.625e_x+1.5w.

In which m_x is as defined in Figure 6.10 of BS EN 1993-1-8 and w is the gauge between the outermost bolts.

Evaluating each of the above gives:

22πm_x=22×π×60=754 mm.

2πm_x+2e=2π×60+2×75=677 mm.

0.5b_bp=0.5×600=300 mm.

8m_x+2.5e_x=8×60+2.5×75=668 mm.

6m_x+e+1.875e_x=6×60+75+1.875×75=576 mm.

2m_x+0.625e_x+1.5w=2×60+0.625×75+1.5×450=842 mm.

Documentation Note: The source defines w as the gauge between the outermost bolts but substitutes 150 mm, the spacing of adjacent bolts, in the last non-circular pattern and reports 392 mm. The source problem figure gives the outermost gauge as 3 × 150 = 450 mm. The earlier valid geometry is used consistently, giving 842 mm. The minimum effective length remains 300 mm and none of the subsequent T-stub resistances changes.

As expected, the minimum value is:

l_eff,1=300 mm.

Therefore,

M_pl,1,Rd=(0.25×300×50^(2)×255)/(1.0)×10^(−6)=47.8 kNm.

F_T,1−2,Rd=(2×47.8)/(60)×10^(3)=1593 kN.

According to Reference: BS EN 1993-1-8, Table 6.2; SCI P363,

F_T,3,Rd=∑F_t,Rd.

For class 8.8 M24 bolts, F_t,Rd=203 kN.

F_T,3,Rd=4×203=812 kN.

Hence the tension resistance of the T-stub is:

F_t,pl,Rd=F_T,Rd=812 kN.

F_t,pl,Rd>N_L,T=799 kN.

Maximum value, situation 2. Satisfactory.

2.9 Weld design

STEP 5.

2.9.1 Welds to the tension flange

The maximum tensile design force is significantly less than the resistance of the flange, so a full-strength weld is not required. The design force for the weld may be taken as that determined between column and base plate in STEP 1, i.e. 1182 kN (N_L,f due to moment for situation 2).

For a fillet weld with s=12 mm, a=8.4 mm.

The design resistance due to transverse force is:

F_nw,Rd=(Kaf_u)/(sqrt(3)β_wγ_M2).

Where K=1.225, f_u=410 N/mm^(2) and β_w=0.85 (using the properties of the material with the lower strength grade – the base plate).

F_nw,Rd=(1.225×8.4×410)/(sqrt(3)×0.85×1.25)×10^(−3)=2.29 kN/mm.

Length of weld, assuming a fillet weld all round the flange:

For simplicity, two weld runs will be assumed, along each face of the column flange. Conservatively, the thickness of the web will be deducted from the weld inside the flange. An allowance equal to the leg length will be deducted from each end of each weld run.

L=307.4−2×12+307.4−12−4×12=531 mm.

F_t,weld,Rd=2.29×531=1216 kN>1182 kN.

Satisfactory.

2.9.2 Welds to the compression flange

With a sawn end to the column, the compression force may be assumed to be transferred in bearing.

There is no design situation with moment in the opposite direction, so there should be no tension in the right-hand flange. Only a nominal weld is required.

Commonly, both flanges would have the same size weld.

2.9.3 Welds to the web

Although the web weld could be smaller, sufficient to resist the design shear, it would generally be convenient to continue the flange welds around the entire perimeter of the column.

