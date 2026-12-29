> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; Example 20; printed pages 207–213; PDF pages 215–221

C105 Documentation

0. Case Information

Case ID: C105

Title: Base plate Column with moment

Source: SCI P364

Worked Example: Example 20

Source pages: Printed pp. 207–213; PDF pp. 215–221

1. Problem Definition

1.1 Problem Description

Verify the adequacy of the base plate for the column shown in Figure 1.1, which transfers moment and axial force.

References are to BS EN 1993-1-8:2005, including its National Annex, unless otherwise stated.

Figure 1.1

The design aspects covered in this example are:

resistance of the right side of joint;

moment resistance of column base;

verification of base plate dimensions.

1.2 Extracted Information from Figure

A 305 × 305 × 137 UKC column in S355 steel is centred on a 600 × 600 × 40 mm S275 base plate. The axial force acts downwards and the applied bending moment acts clockwise. The base arrangement is symmetrical.

1.3 Additional Input Data

The simultaneous ULS design actions are a compression force of 1380 kN and a clockwise bending moment of 185 kNm; no other combination of actions is considered. (This information is required because the simultaneous actions are needed to determine the flange forces and joint eccentricity consistently.)

The concrete below the plate is C25/30. (This information is required because the concrete grade is needed to determine the bearing strength consistently.)

For the foundation-bearing model, assume the dispersion area A_c1=2.25A_c0. (This information is required because the assumed foundation dispersion is needed to establish the concrete bearing enhancement consistently.)

The characteristic grout strength is at least 0.2 times the concrete-foundation characteristic strength. (This information is required because the grout-strength condition is needed to establish the applicability of the joint bearing model consistently.)

The grout thickness is at most 0.2 times the smallest base-plate width. (This information is required because the grout-thickness condition is needed to establish the applicability of the joint bearing model consistently.)

2. Reference Solution

2.1 Design values of forces due to combined actions at ULS

The design value of compression force and bending moment are simultaneous. No other combination of actions is considered here.

N_Ed=1380 kN,  M_y,Ed=185 kNm.

2.2 Joint details and section properties

According to Reference: SCI P363,

305 × 305 × 137 UKC:

h=320.5 mm, b=309.2 mm, t_w=13.8 mm.

t_f=21.7 mm, r=15.2 mm, W_pl,y=2300 cm^(3), A=174 cm^(2).

For buildings that will be built in the UK, the nominal values of the yield strength and the ultimate strength for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: BS EN 1993-1-1, NA.2.4; BS EN 10025-2, Table 7,

For S355 steel:

f_y=345 N/mm^(2) 16<t≤40 mm,  f_u=470 N/mm^(2) 3≤t≤100 mm.

Base plate:

b_bp=l_bp=600 mm,  t_bp=40 mm.

For S275 steel:

f_y,bp=265 N/mm^(2) 16<t≤40 mm,  f_u,bp=410 N/mm^(2).

Concrete: C25/30.

According to Reference: BS EN 1992-1-1, Table 3.1; 3.1.6(1); UK National Annex, Table NA.1,

f_ck=25 N/mm^(2),  f_ck,cube=30 N/mm^(2).

f_cd=(α_ccf_ck)/(γ_c),  α_cc=0.85, γ_c=1.5.

The factors are for compression and the persistent and transient design situation.

f_cd=(0.85×25)/(1.5)=14.2 N/mm^(2).

2.3 Design forces on equivalent T-stubs

Figure 2.3.1

According to Reference: BS EN 1993-1-8, 6.2.8.3(1) and Table 6.7,

The design moment resistance of a column base subject to combined axial force and moment may be determined using Table 6.7, where the contribution of the concrete under T-stub 2 to the compression resistance is neglected.

Figure 2.3.2

In this example, the connection is subject to a significant compression force. The lever arms are therefore:

z=h−t_f=320.5−21.7=298.8 mm.

z_C,l=z_C,r=(298.8)/(2)=149.4 mm.

The design forces on the T-stubs are:

F_c,l,Ed=(N_Ed)/(2)−(M_y,Ed)/(z)=(1380)/(2)−(185×10^(3))/(298.8)=71 kN (compression).

F_c,r,Ed=(N_Ed)/(2)+(M_y,Ed)/(z)=(1380)/(2)+(185×10^(3))/(298.8)=1309 kN (compression).

2.4 Partial factors for resistance

According to Reference: BS EN 1993-1-1, NA.2.15,

γ_M0=1.0.

2.5 Resistance of joint

As the joint is symmetrical, the resistance of the left and right sides will be equal. The right side is required to resist a greater compression, so only the resistance of the right side, T-stub 3, needs to be considered.

Note: If the applied forces were such that tension occurred at T-stub 1, a separate verification for the tension resistance would be required.

2.5.1 Right side of joint

According to Reference: BS EN 1993-1-8, 6.2.8.3(5),

The design compression resistance is the smaller of the concrete in compression under the right column flange, F_c,pl,Rd, and the right column flange and web in compression, F_c,fc,Rd.

Concrete in compression under the right column flange:

According to Reference: BS EN 1993-1-8, 6.2.6.9(2), 6.2.5(3),

F_c,pl,Rd=F_C,Rd=f_jdl_effb_eff.

The design bearing strength follows the conservative approach of SCI P364 Example 19, Section 19.5. For this reference calculation, adopt that example’s assumed foundation dispersion area A_c1=2.25A_c0 and its grout applicability conditions: characteristic grout strength at least 0.2 times the concrete-foundation characteristic strength, and grout thickness at most 0.2 times the smallest base-plate width.

Documentation Note: The foundation dispersion and grout conditions are assumptions inherited from the referenced bearing model and are explicitly supplied in Section 1.3 for this verification. They are not independently measured foundation or grout data in the original problem. The joint verification uses these declared assumptions; the bearing strength remains a calculated result.

According to Reference: SCI P364 Example 19, Section 19.5; BS EN 1993-1-8, 6.2.5(7); BS EN 1992-1-1, 6.7(2),

β_j=(2)/(3),  sqrt(A_c1/A_c0)=sqrt(2.25)=1.5.

f_jd=β_jf_cdsqrt(A_c1/A_c0)=(2)/(3)×14.2×1.5=14.2 N/mm^(2).

Here l_eff and b_eff are the effective length and breadth of the equivalent T-stub flange.

The effective area required under T-stub 3 is:

A_eff,3=(F_c,r,Ed)/(f_jd)=(1309.1×10^(3))/(14.2)=92190 mm^(2).

Determine the minimum c_3 required to provide adequate bearing area:

A_eff,3=4c_3^(2)+p_fc_3+A_f.

Here c_3 is the additional effective bearing width around the flange; A_f is the flange cross-sectional area and p_f its perimeter.

A_f=t_fb=21.7×309.2=6709.6 mm^(2).

p_f=2t_f+2b=221.7+2309.2=661.8 mm.

Equating the required area to the effective area gives:

92190=4c_3^(2)+661.8c_3+6709.6,  c_3=85.2 mm.

According to Reference: BS EN 1993-1-8, 6.2.5(4), Equation 6.5,

The plate thickness limits the maximum cantilever:

c≤tsqrt((f_y)/(3f_jdγ_M0))=40sqrt((265)/(3×14.2×1))=99.8 mm.

85.2 mm < 99.8 mm, so c_3 is acceptable.

l_eff,3=b+2c_3,  b_eff,3=t_f+2c_3.

Since the design force was used to determine c_3, the concrete resistance under the right flange is:

F_c,pl,Rd=F_c,r,Ed=1309 kN.

Right column flange and web in compression:

According to Reference: BS EN 1993-1-8, 6.2.8.3(5), 6.2.6.7 and Equation 6.21,

F_c,fc,Rd=F_c,fb,Rd=(M_c,Rd)/(h−t_fb).

M_c,Rd is the column design bending resistance from BS EN 1993-1-1; here t_fb=t_f.

Determine whether axial force reduces the bending resistance. Both of the following conditions must be satisfied to neglect axial force:

According to Reference: BS EN 1993-1-1, 6.2.9.1(4),

N_Ed≤0.25N_pl,Rd,  N_Ed≤(0.5h_wt_wf_y)/(γ_M0).

N_pl,Rd=(Af_y)/(γ_M0)=(17400×345)/(1.0)×10^(−3)=6003 kN.

0.25N_pl,Rd=1501 kN>1380 kN.

The first criterion is satisfied.

h_w=h−2t_f=320.5−221.7=277.1 mm.

(0.5h_wt_wf_y)/(γ_M0)=(0.5×277.1×13.8×345)/(1.0)×10^(−3)=659.6 kN.

1380 kN > 659.6 kN, so the second criterion is not satisfied and an allowance for axial force is required.

According to Reference: BS EN 1993-1-1, 6.2.5(2), Equation 6.13; 6.2.9.1(5),

M_pl,y,Rd=(W_pl,yf_y)/(γ_M0)=(2300×10^(3)×345)/(1.0)×10^(−6)=794 kNm.

M_N,y,Rd=M_pl,y,Rd(1−n)/(1−0.5α)≤M_pl,y,Rd.

n=(N_Ed)/(N_pl,Rd)=(1380)/(6003)=0.23.

α=(A−2bt_f)/(A)=(17400−2309.221.7)/(17400)=0.23.

M_N,y,Rd=794(1−0.23)/(1−0.50.23)=691 kNm.

Thus M_c,Rd=691 kNm, and:

F_c,fc,Rd=(691×10^(6))/(320.5−21.7)×10^(−3)=2313 kN.

Since 1309 kN < 2313 kN, the design compression resistance of the right side is:

F_c,r,Rd=F_c,pl,Rd=1309 kN.

2.5.2 Design moment resistance of column base

According to Reference: BS EN 1993-1-8, Table 6.7,

Clockwise moment and tension are positive. Therefore M_Ed=185 kNm and N_Ed=−1380 kN.

e=(M_Ed)/(N_Ed)=(185)/(−1380)×10^(3)=−134.1 mm,  z=298.8 mm.

For N_Ed<0 and −z_C,r<e≤0, the resistance is the smaller of:

(−F_C,l,Rdz)/(z_C,r/e+1),  (−F_C,r,Rdz)/(z_C,l/e−1).

The base is symmetrical and the moment clockwise, so the second expression gives the smaller value:

M_j,Rd=(−1309×298.8)/(149.4/−134.1−1)×10^(−3)=185 kNm.

(M_Ed)/(M_j,Rd)=(185)/(185)=1.0.

The design moment resistance of the joint is adequate.

2.5.3 Dimensions of base plate

Plan dimensions:

l_eff,r=b+2c_3=309.2+285.2=479.6 mm<600 mm.

b_eff=h+2c_3=320.5+285.2=490.9 mm<600 mm.

Documentation Note: The source reports 190.9 mm for 320.5 + 2 × 85.2. The correct sum is 490.9 mm. It remains below 600 mm; the plate-size and thickness conclusions are unchanged. The 185 kNm joint resistance is based on the demand-sized effective area and is retained as the demonstrated verification, rather than reinterpreted as an optimized maximum capacity.

A 600 × 600 mm base plate is adequate. Since the maximum allowable cantilever check was satisfied, a thickness of 40 mm is adequate.

