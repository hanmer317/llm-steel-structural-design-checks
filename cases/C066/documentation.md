> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

High Strength Steel Design and Execution Guide; Example 4; printed pages 156–163; PDF pages 169–176

C066 Documentation

0. Case Information

Case ID: C066

Title: Hybrid girder

Source: SCI P432

Worked Example: Example 4

Source pages: Printed pp. 156–163; PDF pp. 169–176

1. Problem Definition

1.1 Problem Description

Verify the hybrid girder shown in Figure 1.1. The flanges are S460 and the web S355. The beam span is 8 m and the factored uniformly distributed load is 326 kN/m. The beam is simply supported at both ends, where transverse stiffeners form non-rigid end posts. There are no longitudinal or intermediate transverse web stiffeners.

References are to EN 1993-1-1:2005 unless otherwise stated.

Figure 1.1

The design aspects covered are cross-section bending, lateral-torsional buckling, shear and flange-induced buckling resistance.

1.2 Extracted Information from Figure

The welded I-section is 1500 mm deep overall, with two 400 mm wide, 20 mm thick flanges and a 12 mm thick web.

1.3 Additional Input Data

For lateral-torsional buckling, assume non-destabilizing load application. (This information is required because the load-application assumption is needed to establish the elastic critical moment and lateral-torsional buckling resistance consistently.)

2. Reference Solution

2.1 Design moment and shear for ultimate limit state

The clear web depth follows from the given dimensions:

h_w=h−2t_f=1500−220=1460 mm.

M_Ed=(wL^(2))/(8)=(3268^(2))/(8)=2610 kNm.

V_Ed=(wL)/(2)=(3268)/(2)=1300 kN.

Documentation Note: The source rounds the exact actions 2608 kNm and 1304 kN to 2610 kNm and 1300 kN. The source rounded actions are retained throughout its checks. The small rounding differences do not alter the adequacy conclusions.

2.2 Partial factors for resistance

According to Reference: EN 1993-1-1, 6.1(1),

γ_M0=γ_M1=1.0.

2.3 Material strength and classification

According to Reference: EN 10025-2; EN 1993-1-1, Table 5.2,

The flange is thicker than 16 mm, so f_yf=440 N/mm².

ε=sqrt(235/440)=0.731.

Flange outstand:

c=400−12/2=194 mm,  c/t=194/20=9.70.

Class 2 limit 10ε=7.3; Class 3 limit 14ε=10.2. The flange is Class 3.

For a hybrid girder, web classification uses the compression-flange yield strength. Thus ε=0.731 and:

c/t=1460/12=122>124ε=90.6.

The web and overall section are Class 4.

2.4 Effective cross section due to shear lag and plate buckling

2.4.1 Shear lag

According to Reference: EN 1993-1-5, 3.1(1), Table 3.1,

b_0=400/2=200 mm,  L_e/b_0=8000/200=40<50.

Shear lag cannot be neglected. With no longitudinal stiffeners, A_sl=0 and α_0=1.0.

κ=(α_0b_0)/(L_e)=(1.0200)/(8000)=0.025.

For 0.02<κ≤0.7 and sagging bending:

β=β_1=(1)/(1+6.4κ^(2))=(1)/(1+6.40.025^(2))=0.996.

2.4.2 Flange stress distribution

According to Reference: EN 1993-1-5, 3.2.2 and Figure 3.3,

Figure 2.4.1

σ_1/σ_2=1.25β−0.2=0.995.

The ratio is needed below and indicates very little shear-lag influence.

2.4.3 Flange plate buckling

According to Reference: EN 1993-1-5, 4.4, 4.4(2), Table 4.2,

For the outstand element:

ψ=σ_1/σ_2=0.995,  k_σ=(0.578)/(ψ+0.34)=(0.578)/(0.995+0.34)=0.433.

λ_p=(b/t)/(28.4εsqrt(k_σ))=(194/20)/(28.40.731sqrt(0.433))=0.711.

Here b=c=194 mm. Since λ_p<0.748, ρ=1.0.

A_c,eff=ρA_c=1.040020=8000 mm^(2).

2.4.4 Combined flange effects

According to Reference: EN 1993-1-5, 3.3(1), Note 3,

A_eff=A_c,effβ^(κ)=80000.996^(0.025)=7999 mm^(2).

There is virtually no reduction from combined shear lag and plate buckling.

2.4.5 Web plate buckling

The negligible flange reductions leave a symmetric gross cross section, with its neutral axis at web mid-height. The compressed web length is b_c=1460/2=730 mm.

According to Reference: EN 1993-1-5, Table 4.1, 4.3(6),

ψ=−1,  k_σ=23.9.

Use the flange yield strength 440 N/mm² for web effective-area calculation, giving ε=0.731.

λ_p=(1460/12)/(28.40.731sqrt(23.9))=1.20.

According to Reference: EN 1993-1-5, 4.4(2), Equation 4.2,

0.5+sqrt(0.085−0.055ψ)=0.5+sqrt(0.085−0.055−1)=0.874.

Since 1.20 > 0.874:

ρ=(λ_p−0.0553+ψ)/(λ_p^(2))=(1.20−0.0553−1)/(1.20^(2))=0.757.

b_eff=ρb_c=0.757730=553 mm.

b_e1=0.4b_eff=221 mm,  b_ineff=730−553=177 mm.

Documentation Note: The source flange-area substitution prints 400 × 200 although the given flange is 400 × 20 mm and the stated area is 8000 mm²; 200 is corrected to 20. The web paragraph prints fyf = 400 N/mm² although its established flange strength and ε correspond to 440 N/mm²; 440 is retained. The web reduction substitution omits a zero in 0.055 and a square on 1.20, while its general expression and 0.757 result use the correct values. These local expressions are corrected without changing the adopted effective widths.

2.5 Stress distribution

According to Reference: EN 1993-1-5, 4.3(5),

Flange stress is evaluated at the flange mid-plane. Postulate a neutral-axis location, calculate stresses through the section, and limit web stress to f_yw=355 N/mm². Sum tension and compression forces and adjust the neutral axis until equilibrium is achieved.

Figure 2.5

For the final stress block:

Compression element | Calculation | Force N

Flange | 440 × 400 × 20 | 3520000

Web plateau | 139 × 355 × 12 | 592140

Web above ineffective part | 0.5 × (308 + 355) × 82 × 12 | 326196

Web below ineffective part | 0.5 × 207 × 363 × 12 | 450846

Sum |  | approximately 4890 kN

Tension element | Calculation | Force N

Flange | 405 × 400 × 20 | 3240000

Web plateau | 355 × 77 × 12 | 328020

Web triangle | 0.5 × 622 × 355 × 12 | 1324860

Sum |  | approximately 4890 kN

Equilibrium is achieved at the displayed precision.

Documentation Note: The source tension-flange force line prints 405 × 440 × 20 = 3240000 N. Its 400 mm flange width gives 405 × 400 × 20 = 3240000 N, matching the stress block and established dimensions. The isolated 440 width is corrected to 400; the force and later moment resistance remain unchanged. The stress-block ordinates are outputs of the stated equilibrium iteration, rather than additional problem inputs.

2.6 Moment resistance

At equilibrium, sum each elemental force multiplied by its lever arm:

3520000771=2.71×10^(9) Nmm.

592140692=409×10^(6) Nmm.

326196581=189.5×10^(6) Nmm.

4508462/3363=109×10^(6) Nmm.

3240000709=2.30×10^(9) Nmm.

328020661=217×10^(6) Nmm.

13248602/3622=549×10^(6) Nmm.

According to Reference: EN 1993-1-1, 6.2.5(1), Equation 6.12,

M_c,Rd=6490 kNm,  (M_Ed)/(M_c,Rd)=(2610)/(6490)=0.40<1.0.

The hybrid cross-section bending resistance is adequate.

2.7 Lateral-torsional buckling

According to Reference: UK NCCI SN003,

I_z=2(20400^(3))/(12)+(146012^(3))/(12)=214×10^(6) mm^(4).

I_w=(I_zh_0^(2))/(4)=(214×10^(6)1500−20^(2))/(4)=1.17×10^(14) mm^(6).

I_t=(2)/(3)bt_f^(3)+(1)/(3)h_wt_w^(3)=(2)/(3)40020^(3)+(1)/(3)146012^(3)=2.97×10^(6) mm^(4).

Uniformly distributed loading gives C_1=1.13. The calculation assumes non-destabilizing load application.

Documentation Note: Non-destabilizing load application is an explicit modeling assumption in Section 1.3, carried forward from the reference LTB calculation. It is not extracted from the drawing. The LTB verification applies to this declared load-application model.

M_cr=C_1(π^(2)EI_z)/(L^(2))sqrt((I_w)/(I_z)+(L^(2)GI_t)/(π^(2)EI_z))=5970 kNm.

λ_LT=sqrt(6490/5970)=1.04.

According to Reference: EN 1993-1-1, 6.3.2.2, Tables 6.3 and 6.4,

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−λ_LT^(2)))≤1.0.

Φ_LT=0.51+α_LTλ_LT−0.2+λ_LT^(2).

h/b=1500/400=3.75, so use curve d with α_LT=0.76. The expressions give χ_LT=0.447.

According to Reference: EN 1993-1-1, 6.3.2.1(1), Equation 6.54,

M_b,Rd=0.4476490=2900 kNm,  (2610)/(2900)=0.90<1.0.

Lateral-torsional buckling resistance is adequate.

2.8 Shear resistance

According to Reference: EN 1993-1-1, 6.2.6(2), Equation 6.18; 6.2.6(3); EN 1993-1-5, 5.1(2),

V_pl,Rd=(A_vf_y)/(sqrt(3)γ_M0),  A_v=ηh_wt_w.

EN 1993-1-5 recommends η=1.20 through S460; the UK NA gives 1.0. This example uses the EN recommendation 1.20.

A_v=1.20146012=21000 mm^(2).

V_pl,Rd=(21000355)/(sqrt(3)1.0)10^(−3)=4310 kN.

(V_Ed)/(V_pl,Rd)=(1300)/(4310)=0.30<1.0.

Plastic shear resistance is adequate.

2.8.1 Shear buckling

According to Reference: EN 1993-1-1, 6.2.6(6),

ε=sqrt(235/355)=0.814.

h_w/t_w=1460/12=122>72ε/η=720.814/1.20=48.8.

A shear-buckling check is required.

According to Reference: EN 1993-1-5, Equation 5.1,

V_b,Rd=V_bw,Rd+V_bf,Rd≤(ηf_ywh_wt_w)/(sqrt(3)γ_M1).

V_bf,Rd is the flange contribution and V_bw,Rd the web contribution.

Flange contribution:

According to Reference: EN 1993-1-5, 5.4(1), Equation 5.8,

V_bf,Rd=(b_ft_f^(2)f_yf)/(cγ_M1)1−(M_Ed)/(M_f,Rd)^(2).

c=a0.25+(1.6b_ft_f^(2)f_yf)/(t_wh_w^(2)f_yw).

Here a=8000 mm because transverse stiffeners occur only at the ends. Each flange outstand is limited to 15εt_f:

400 mm<2150.73120+12=451 mm,  b_f=400 mm.

c=80000.25+(1.640020^(2)440)/(121460^(2)355)=2100 mm.

At the simple supports, M_Ed=0:

V_bf,Rd=(40020^(2)440)/(21001.0)10^(−3)=34 kN.

Web contribution:

According to Reference: EN 1993-1-5, Equations 5.2 and 5.5, Table 5.1,

V_bw,Rd=(χ_wf_ywh_wt_w)/(sqrt(3)γ_M1).

The end stiffeners form non-rigid end posts:

λ_w=(h_w)/(86.4t_wε)=(1460)/(86.4120.814)=1.73.

For λ_w>1.08:

χ_w=0.83/λ_w=0.83/1.73=0.480.

V_bw,Rd=(0.480355146012)/(sqrt(3)1.0)10^(−3)=1720 kN.

V_b,Rd=1720+34=1754 kN<4310 kN.

The flange contribution is less than 2% of the web contribution and small enough to neglect.

(V_Ed)/(V_b,Rd)=(1300)/(1754)=0.74<1.0.

Shear-buckling resistance is adequate.

2.9 Flange-induced buckling

According to Reference: EN 1993-1-5, 8(1), Equation 8.1,

(h_w)/(t_w)≤(kE)/(f_yf)sqrt((A_w)/(A_fc)).

For a Class 4 cross section, k=0.55:

(1460)/(12)≤(0.55210000)/(440)sqrt((146012)/(7999)),  122≤389.

The criterion is satisfied; there is no flange-induced web buckling.

