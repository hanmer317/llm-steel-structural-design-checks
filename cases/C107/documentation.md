> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 9; printed pages 161–168; PDF pages 169–176

C107 Documentation

0. Case Information

Case ID: C107

Title: Beam with unrestrained compression flange

Source: Structural Stainless Steel Manual 3rd Ed

Worked Example: Design Example 9

Source pages: Printed pp. 161–168; PDF pp. 169–176

1. Problem Definition

1.1 Problem Description

Design a staircase support beam. The beam is a single channel, simply supported between columns. The flight of stairs lands between A and C and restrains the top flange there. The top flange is unrestrained between B and C. The overall span is 4.2 m.

Fixed-design verification target: a cold-formed 200 × 75 mm channel of 5 mm thickness in stainless steel grade 1.4401. The original trial-section statement and calculations are retained in Section 2.

Figure 1.1

1.2 Extracted Information from Figure

The beam extends from support A through point C to support B. Segment A–C is 1.5 m long and restrained by the stair flight; C–B is 2.7 m long and unrestrained. The stair width used for loading is 2.2 m.

1.3 Additional Input Data

The beam carries the first stair run to the landing only. The characteristic permanent stair load is 1.0 kN/m² and variable stair load is 4.0 kN/m², acting on A–C. (This information is required because the tributary loading and loaded length are needed to determine beam actions and deflection consistently.)

The beam self-weight is 0.13 kN/m over the full span. (This information is required because the full-span permanent action is needed to determine the beam actions and deflection consistently.)

For the stability model of segment C–B, idealize C as simply supported and B as approaching full fixity, and conservatively preset k_z=k_w=1.0. (This information is required because the segment-end idealization and effective-length factors are needed to establish the lateral-torsional buckling model consistently.)

For the deflection calculation, use the more precise full-span self-weight of 0.128 kN/m; use 0.13 kN/m in the action calculation. (This information is required because the specified self-weight precision is needed to reproduce the action and deflection calculations consistently.)

For the secant-modulus deflection model, conservatively use equal tensile and compressive flange stress. (This information is required because the flange-stress assumption is needed to establish the two secant moduli and their average consistently.)

For the serviceability check, adopt a maximum permitted vertical deflection of span/250. (This information is required because the adopted deflection limit is needed to assess the calculated serviceability displacement consistently.)

2. Reference Solution

2.1 Actions

The beam carries the first stair run only.

G_k,stairs=1.02.2=2.2 kN/m, G_k,beam=0.13 kN/m.

Q_k=4.02.2=8.8 kN/m.

According to Reference: Design Manual for Structural Stainless Steel, Equation 2.3 and Section 2.3.2,

j≥1​γ_G,jG_k,j+γ_Q,1Q_k,1+i>1​γ_Q,iψ_0,iQ_k,i.

There is only one variable action, so the final term is omitted. Use γ_G=1.35 for unfavourable effects and γ_Q=1.5.

G_Ed,stairs=1.352.2=2.97, G_Ed,beam=1.350.13=0.17 kN/m.

Q_Ed=1.58.8=13.2 kN/m.

2.2 Structural analysis

R_A+R_B=2.97+13.21.5+0.174.2=24.97 kN.

Taking moments about A:

R_B=(1.516.170.75+0.174.24.2/2)/(4.2)=4.69 kN.

R_A=24.97−4.69=20.28 kN.

The maximum moment occurs approximately at:

x=1.51−(1.5)/(24.2)=1.23 m from A.

M_max=20.281.23−16.17(1.23^(2))/(2)−0.17(1.23^(2))/(2)=12.58 kNm.

The maximum shear occurs at A: F_Sd=20.28 kN.

2.3 Material and trial section

According to Reference: Design Manual for Structural Stainless Steel, Table 3.1 and Section 3.2.4,

Use grade 1.4401 and take 0.2% proof stress as f_y:

f_y=220 N/mm^(2), E=200000 N/mm^(2), G=76900 N/mm^(2).

Try a 200 × 75 mm channel, thickness 5 mm.

I_y=9.456×10^(6), I_z=0.850×10^(6), I_t=1.372×10^(4) mm^(4).

I_w=5085×10^(6) mm^(6), A_g=1650 mm^(2).

W_el,y=94.56×10^(3), W_pl,y=112.9×10^(3) mm^(3).

2.4 Cross-section classification

According to Reference: Design Manual for Structural Stainless Steel, Table 4.2,

ε=1.01.

Conservatively take web clear width c=h−2t=190 mm.

c/t=190/5=38<56ε.

The web in bending is Class 1. For the compression flange:

c/t=75/5=15>11.9ε=12.0.

The outstand flange and overall section are Class 4.

2.5 Effective section properties

According to Reference: Design Manual for Structural Stainless Steel, Equations 4.1b and 4.2, Table 4.4,

For cold-formed outstands:

ρ=(1)/(λ_p)−(0.231)/(λ_p^(2))≤1,  λ_p=(b/t)/(28.4εsqrt(k_σ)).

Here b=c=75 mm. Uniform compression gives ψ=σ_2/σ_1=1 and k_σ=0.43.

λ_p=(75/5)/(28.41.01sqrt(0.43))=0.797.

ρ=(1)/(0.797)−(0.231)/(0.797^(2))=0.891.

c_eff=0.89175=66.8 mm.

A_eff=A_g−1−ρct=1650−1−0.891755=1609 mm^(2).

Figure 2.5

Neutral-axis location under bending:

y=(A_gh/2−1−ρcth−t/2)/(A_eff).

y=(1650200/2−1−0.891755200−5/2)/(1609)=97.53 mm.

Δy=200/2−97.53=2.47 mm.

I_eff,y=I_y−(1−ρct^(3))/(12)−1−ρcth/2−t/2^(2)−A_effΔy^(2).

I_eff,y=9.456×10^(6)−(1−0.891755^(3))/(12)

​−1−0.891755100−2.5^(2)−16092.47^(2)=9.06×10^(6) mm^(4).

W_eff,y=(I_eff,y)/(h/2+Δy)=(9.06×10^(6))/(100+2.47)=88.4×10^(3) mm^(3).

2.6 Shear lag and flange curling

According to Reference: Design Manual for Structural Stainless Steel, Section 4.4.2,

For an outstand shear lag may be neglected if b_0≤L_e/50. Here L_e=4200 mm between zero-moment points; L_e/50=84 mm > b_0=75 mm, so shear lag is negligible.

According to Reference: Design Manual for Structural Stainless Steel, Section 4.4.3; prEN 1993-1-3:2004, 5.4(2), Equation 5.3a, and 5.4(1),

u=(2σ_a^(2)b_s^(4))/(E^(2)t^(2)z).

Take the maximum possible average flange stress σ_a=220 N/mm², b_s=75−5=70 mm and z=100−2.5=97.5 mm.

u=(2220^(2)70^(4))/(200000^(2)5^(2)97.5)=0.024 mm.

0.024 mm < 0.05 × 200 = 10 mm. Flange curling is negligible.

2.7 Partial factors

According to Reference: Design Manual for Structural Stainless Steel, Table 2.1,

γ_M0=γ_M1=1.1.

2.8 Cross-section moment and shear resistance

According to Reference: Design Manual for Structural Stainless Steel, 4.7.4, Equation 4.29,

M_c,Rd=(W_eff,minf_y)/(γ_M0)=(88.4×10^(3)220)/(1.110^(6))=17.7 kNm>12.58 kNm.

Moment resistance is satisfactory.

According to Reference: Design Manual for Structural Stainless Steel, 4.7.5, Equation 4.30,

A_v=ht=2005=1000 mm^(2).

V_pl,Rd=(A_vf_y)/(sqrt(3)γ_M0)=(1000220)/(sqrt(3)1.11000)=115.5 kN>20.28 kN.

Shear resistance is satisfactory.

According to Reference: Design Manual for Structural Stainless Steel, 5.4.3,

h_w/t=190/5=38<52ε/η=43.2ε.

Shear resistance is not limited by shear buckling.

2.9 Lateral-torsional buckling

Check the unrestrained C–B segment.

According to Reference: Design Manual for Structural Stainless Steel, 5.4.2, Equations 5.8–5.11,

M_b,Rd=(χ_LTW_eff,yf_y)/(γ_M1).

χ_LT=(1)/(ϕ_LT+sqrt(ϕ_LT^(2)−λ_LT^(2)))≤1.

ϕ_LT=0.51+α_LTλ_LT−0.4+λ_LT^(2),  λ_LT=sqrt(W_yf_y/M_cr).

According to Reference: Design Manual for Structural Stainless Steel, Appendix B, B.1,

M_cr=C_1(π^(2)EI_z)/(k_zL^(2))sqrt((k_z)/(k_w)^(2)(I_w)/(I_z)+(k_zL^(2)GI_t)/(π^(2)EI_z)+C_2z_g−C_3z_j^(2))−C_2z_g−C_3z_j.

C is simply supported while B approaches full fixity. Conservatively use k_z=k_w=1.0. The moment diagram has ψ=0; Table B.1 gives C_1=1.77, C_2=0, C_3=1.0. Equal flanges give z_j=0.

M_cr=1.77(π^(2)2000000.850×10^(6))/(2700^(2))

​×sqrt((5085×10^(6))/(0.850×10^(6))+(2700^(2)769001.372×10^(4))/(π^(2)2000000.850×10^(6)))=41.9 kNm.

λ_LT=sqrt((88.4×10^(3)220)/(41.9×10^(6)))=0.68.

For cold-formed sections, α_LT=0.34.

ϕ_LT=0.51+0.340.68−0.4+0.68^(2)=0.779.

χ_LT=(1)/(0.779+sqrt(0.779^(2)−0.68^(2)))=0.863.

M_b,Rd=(0.86388.4×10^(3)220)/(1.1)10^(−6)=15.3 kNm.

The maximum moment in the unrestrained part is 12.0 kNm. Lateral-torsional buckling resistance is adequate.

2.10 Deflection

According to Reference: Design Manual for Structural Stainless Steel, 5.4.6, Equation 2.8,

∑G_k,j+Q_k,1+i>1​ψ_0,iQ_k,i.

With one variable action the final summation is omitted. Use the secant modulus; first determine maximum stress under unfactored permanent and variable actions.

According to Reference: Design Manual for Structural Stainless Steel, Appendix C and Table C.1,

E_S=(E_S1+E_S2)/(2),  E_S,i=(E)/(1+0.002E/σ_i,Ed,serσ_i,Ed,ser/f_y^(n)).

Structural analysis gives maximum permanent-action moment 1.90 kNm and variable-action moment 6.68 kNm, totalling 8.58 kNm. Use the Class 4 effective modulus. Conservatively take equal tensile and compressive flange stress, so E_S1=E_S2. For grade 1.4401 in the longitudinal direction, n=7.0.

σ_i,Ed,ser=(8.58×10^(6))/(88.4×10^(3))=97.1 N/mm^(2).

E_S,i=(200000)/(1+0.002200000/97.197.1/220^(7))=197348 N/mm^(2).

Maximum patch-load deflection is approximately 1.9 m from A.

According to Reference: Steel Designer’s Manual, 5th edition,

For a patch of length a from A and x≥a:

δ=(waL^(4))/(24aE_SI)n^(2)2m^(3)−6m^(2)+m4+n^(2)−n^(2),  m=x/L, n=a/L.

m=1.9/4.2=0.452,  n=1.5/4.2=0.357.

Patch load is w=11.0 kN/m; full-span self-weight is 0.128 kN/m.

δ_1=(110001.54200^(4))/(2415001973489.06×10^(6))

​×0.357^(2)20.452^(3)−60.452^(2)+0.4524+0.357^(2)−0.357^(2)=7.09 mm.

Mid-span self-weight deflection:

δ_2=(5)/(384)(wLL^(3))/(E_SI)=(5)/(384)(0.128×10^(3)×4.24200^(3))/(1973489.06×10^(6))=0.29 mm.

δ_total≈δ_1+δ_2=7.09+0.29=7.38 mm.

δ_lim=L/250=4200/250=16.8 mm.

Deflection is acceptably small.

Documentation Note: The source labels the warping constant Iw in mm4; its correct dimension is mm6. Its final deflection line writes δ2 + δ2, but adds 7.09 and 0.29 mm; the symbols are corrected to δ1 + δ2. The addition combines the patch-load deflection near 1.9 m with the self-weight mid-span maximum and remains an approximation, not an exact total-deflection extremum. Self-weight 0.13 kN/m for action calculations and 0.128 kN/m for deflection are retained at their original precisions.

