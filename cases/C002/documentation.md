> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Stability of Steel Beams and Columns - In accordance with Eurocodes and the UK National Annexes; Example 2; printed pages 88–90; PDF pages 104–106

C002 Documentation

0. Case Information

Case ID: C002

Title: Notched beam

Source: SCI P360 Stability of Steel Beams and Columns

Worked Example: Example 2

Source pages: Printed pp. 88–90; PDF pp. 104–106

1. Problem Definition

1.1 Problem Description

Determine the design buckling resistance of a 5.0 m long unrestrained secondary beam subjected to a uniformly distributed load at the level of the top flange and supported at its ends by primary beams. The primary beams are 457 × 191 × 82 UKBs and the secondary beam is a 356 × 127 × 33 UKB. All beams are grade S275.

The secondary beam is notched at its top flange, as shown in Figure 1.1, to accommodate the connection, following the recommendations given in SCI Publication P358. Verify that the notched region meets local stability criteria and determine its buckling resistance moment.

Figure 1.1

1.2 Extracted Information from Figure

The 356 × 127 × 33 UKB secondary beam connects to the web of a 457 × 191 × 82 UKB primary beam. The secondary beam has a top-flange notch 50 mm deep and 100 mm long.

1.3 Additional Input Data

For the unnotched reference member in the notch-reduction method, use fork supports at both ends: restrain lateral movement and twist, allow minor-axis end rotation and warping, and preset k=k_w=1.0. Neglect the beneficial in-plane-curvature effect by taking g=1.0. (This information is required because the declared reference-member idealization is needed to establish the elastic critical moment consistently.)

For the load-height model, apply the vertical uniformly distributed load at the upper flange surface, with its line of action moving laterally with the beam during buckling. (This information is required because the load level and destabilizing-load assumption are needed to include the top-flange loading effect consistently.)

2. Reference Solution

2.1 Beam properties

According to Reference: SCI P363,

Section properties for 356 × 127 × 33 UKB:

h=349.0 mm, b=125.4 mm, L=5.0 m.

t_f=8.5 mm, t_w=6.0 mm, W_pl,y=543 cm^(3).

I_z=280 cm^(4), I_w=0.0812 dm^(6), I_T=8.79 cm^(4).

According to Reference: BS EN 1993-1-1, 3.2.1; UK National Annex, NA.2.4; BS EN 10025-2,

Material properties: t_f≤16 mm, therefore f_y=275 N/mm^(2).

2.2 Local stability check

d_c1=50 mm<h/2=174.5 mm.

h/t_w=349/6=58.2>55.1  (for S275),

so verify:

According to Reference: SCI P360, Section 3.4.1,

c≤(167000h)/(h/t_w^(3))=(167000×349)/(349/6^(3))=296.2 mm.

Since c=100 mm<296.2 mm, the notched beam is OK with regard to local stability in the notched region.

Documentation Note: On printed p. 88 the source states h = 349 mm but writes h/2 = 128 mm. The value is corrected to 174.5 mm. On p. 89 the local-stability expression is written in terms of h/tw but the substitution uses the threshold 55.1 instead of the actual 349/6. The actual geometric ratio gives 296.2 mm rather than the source 348/348.4 mm. The 100 mm notch remains within the limit; the subsequent buckling-resistance calculation is unaffected.

2.3 Buckling resistance moment

The procedure to check overall stability is to calculate the elastic critical moment for the unnotched reference beam and then apply the notch reduction factor r_n to determine M_cr,n. The unnotched reference calculation must include the stated top-flange load height.

2.3.1 Original load-height-independent comparison

According to Reference: SCI P360, Section 2.2.1, Equation 2.13, and Table 2.5,

The original worked example uses C_1=1.13 and the following expression:

M_cr,0=C_1(π)/(kL)sqrt(EI_zGI_T)sqrt(1+(π^(2)EI_w)/(kL^(2)GI_T)).

M_cr,0=1.13(π)/(5000)sqrt(210000×280×10^(4)×81000×8.79×10^(4))

​×sqrt(1+(π^(2)×210000×0.0812×10^(12))/(5000^(2)×81000×8.79×10^(4)))×10^(−6)=64.08 kNm.

Documentation Note: The original substitution prints 9000 mm in its second length position despite the stated 5000 mm span. Using 5000 mm in both positions reproduces the original 64.1 kNm. This value is retained only as the load-height-independent comparison; it is not the governing critical moment for the stated destabilizing upper-flange load.

2.3.2 Critical moment with the stated load height

According to Reference: SCI P360, Sections 2.2.1 and 2.5, Equation 2.14, and Section 3.4.2; NCCI SN003b-EN-EU, Section 2 and Table 3.2,

For the declared fork-supported reference beam, k=k_w=g=1.0. Retain the rounded SCI P360 value C_1=1.13 and use C_2=0.454 for the simply supported beam under a uniformly distributed load. The load-height distance is calculated from the section geometry:

z_g=h/2=349.0/2=174.5 mm.

M_cr=C_1(π^(2)EI_z)/(L^(2))sqrt((I_w)/(I_z)+(L^(2)GI_T)/(π^(2)EI_z)+C_2z_g^(2))−C_2z_g.

With the section properties in Section 2.1:

M_cr=46.581 kNm≈46.6 kNm.

Documentation Note: The earliest problem information specifies loading at the top flange, whereas the original unnotched-beam calculation omits the load-height term. SCI P360 Section 3.4.2 identifies Equation 2.14 as the unnotched reference moment for the notch-reduction method. The stated loading is retained, and the declared upper-surface, laterally moving load model gives zg = 174.5 mm. Including the destabilizing term reduces Mcr from the original 64.1 kNm to 46.6 kNm. The top-flange form of the notch coefficient below is retained; it accounts for the notch effect and does not replace the load-height term of the unnotched reference beam. The reference supports are explicitly declared model assumptions, not information extracted from the connection drawing.

2.3.3 Notch reduction and member resistance

Calculate r_n:

d_c1/h=50/349=0.1433≤0.15.

According to Reference: SCI P360, Section 3.4.2, Equations 3.2 and 3.5,

For top-flange loading and a top-flange notch:

α=(h)/(2h−d_c1)+(2c)/(h)=(349)/(2349−50)+(2100)/(349)=1.1567.

r_n=1.0−(α)/(C_1L)sqrt((EI_w)/(GI_T)).

r_n=1.0−(1.1567)/(1.13×5000)sqrt((210000×0.0812×10^(12))/(81000×8.79×10^(4)))=0.6832.

The reduced elastic critical moment allowing for the notch is:

M_cr,n=r_nM_cr=31.823 kNm≈31.8 kNm.

Unrounded intermediate values are used in dependent calculations. The non-dimensional slenderness is:

λ_LT=sqrt((W_pl,yf_y)/(M_cr,n))=sqrt((543×10^(3)×275)/(31.823×10^(6)))=2.1662.

h/b=349.0/125.4=2.78.

According to Reference: BS EN 1993-1-1, 6.3.2.3 and UK National Annex, NA.2.17; SCI P360, Equations 2.19 and 2.20,

For the case of rolled and equivalent welded sections, for I sections with 2<h/b≤3.1, use buckling curve c, with α_LT=0.49. For rolled sections, β=0.75 and λ_LT,0=0.4.

Φ_LT=0.51+α_LTλ_LT−0.4+0.75λ_LT^(2)=2.6923.

χ_LT,calc=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.2163.

The code upper bounds must also be applied:

χ_LT=min0.2163,1.0,(1)/(2.1662^(2))=0.2131.

The design buckling resistance moment is therefore:

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.2131×543×10^(3)×275)/(1.0)×10^(−6)≈31.8 kNm.

Documentation Note: The load-height correction propagates through Mcr,n, slenderness and the buckling reduction. At the revised slenderness, the 1/lambdaLT squared upper bound in BS EN 1993-1-1 6.3.2.3 governs. The corrected resistance is 31.8 kNm, replacing the original 42.1 kNm; this is a material reduction, not a rounding change. The local notch-stability result in Section 2.2 is unchanged. No design load magnitude is given, so this case determines a resistance and does not establish an overall demand-to-resistance pass result.

