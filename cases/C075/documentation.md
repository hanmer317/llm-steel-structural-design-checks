> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN / JRC96658; Section 4.3.5.3; printed pages 222–236; PDF pages 238–252

C075 Documentation

0. Case Information

Case ID: C075 Title: Effective cross-section properties of a cold-formed lipped channel Source: EUR 27346 EN - Cold-formed Steel Design Essentials Worked Example: Section 4.3.5.3 Source pages: Printed pp. 225-230

1. Problem Definition

1.1 Background Information

Determine the effective cross-section properties of the cold-formed lipped channel under major-axis bending.

Basic Data

The dimensions of the cross-section and the material properties are:

Total height

h=150 mm

Total width of flange in compression

b_1=47 mm

Total width of flange in tension

b_2=41 mm

Total width of edge fold

c=16 mm

Internal radius

r=3 mm

Nominal thickness

t_nom=1 mm

Steel core thickness (§§2.4.2.3)

t=0,96 mm

Basic yield strength

f_yb=350 N/mm^(2)

Modulus of elasticity

E=210 000 N/mm^(2)

Poisson’s ratio

ν=0,3

Partial factor

γ_M0=1,00

Figure 1.1

1.2 Figure Extracted Information

Figure 1.1:

The cross-section is a lipped channel comprising one web, two flanges and an edge lip at each flange tip.

The figure identifies the flat-element dimensions used subsequently as h_p, b_p1, b_p2 and c_p.

The internal corner radius is identified by r and the steel core thickness by t.

Additional Information:

None.

2. Reference Solution

2.1 Checking of geometrical proportions

Web height

h_p=h-t_nom=150-1=149 mm

Width of flange in compression

b_p1=b_1-t_nom=47-1=46 mm

Width of flange in tension

b_p2=b_2-t_nom=41-1=40 mm

Width of edge fold

c_p=c-t_nom/2=16-1/2=15,5 mm

The design method of EN1993-1-3 can be applied if the following conditions are satisfied:

b/t≤60  b_1/t=47/0,96=48,96<60  -OK

c/t≤50  c/t=16/0,96=16,67<50  -OK

h/t≤500  h/t=150/0,96=156,25<500  -OK

In order to provide sufficient stiffness and to avoid primary buckling of the stiffener itself, the size of stiffener should be within the following range:

0,2≤c/b≤0,6

c/b_1=16/47=0,34  0,2<0,34<0,6  -OK

c/b_2=16/41=0,39  0,2<0,39<0,6  -OK

The influence of rounding of the corners is neglected if (§§3.2.1, Eqn. (3.2)):

r/t≤5  r/t=3/0,96=3,125<5  -OK

r/b_p≤0,10

r/b_p1=3/47=0,06<0,10  -OK

r/b_p2=3/41=0,07<0,10  -OK

2.2 Gross cross-section properties

Gross cross-section properties

A_br=t2c_p+b_p1+b_p2+h_p=0,962×15,5+46+40+149=255,36 mm^(2)

Position of the neutral axis with respect to the flange in compression:

z_b1=(c_ph_p-c_p/2+b_p2h_p+h_p^(2)/2+c_p^(2)/2t)/(A_br)=72,82 mm

2.3 Effective section properties of the flange and lip in compression

The general (iterative) procedure is applied to calculate the effective properties of the compressed flange and the lip (plane element with edge stiffener). The calculation should be carried out in three steps (§§3.7.3.2.2):

Step 1: Obtain an initial effective cross-section for the stiffener using effective widths of the flange determined by assuming that the compressed flange is doubly supported, the stiffener gives full restraint K=∞ and that design strength is not reduced σ_com,Ed=f_yb/γ_M0.

Effective width of the compressed flange

The stress ratio: ψ=1 (uniform compression), so the buckling factor is k_σ=4 for internal compression element

ε=sqrt(235/f_yb)

The relative slenderness:

λ_p,b=(b_p1/t)/(28,4εsqrt(k_σ))=(46/0,96)/(28,4sqrt(235/350)sqrt(4))=1,03

The width reduction factor is:

ρ=(λ_p,b-0,0553+ψ)/(λ_p,b^(2))=(1,03-0,0553+1)/(1,03^(2))=0,764<1

The effective width is:

b_eff=ρb_p1=0,764×46=35,14 mm

b_e1=b_e2=0,5b_eff=0,5×35,14=17,57 mm

Effective width of the edge fold

The buckling factor is:

if c_p/b_p1≤0,35:

k_σ=0,5

if 0,35<c_p/b_p1≤0,6:

k_σ=0,5+0,83sqrt(c_p/b_p1-0,35^(2))

c_p/b_p1=15,5/46=0,337<0,35  so  k_σ=0,5

The relative slenderness (§§3.7.2, Eqn. (3.38)):

λ_p,c=(c_p/t)/(28,4εsqrt(k_σ))=(15,5/0,96)/(28,4sqrt(235/350)sqrt(0,5))=0,981

The width reduction factor is:

ρ=(λ_p,c-0,188)/(λ_p,c^(2))=(0,981-0,188)/(0,981^(2))=0,824, ρ≤1

The effective width is (§§3.7.3.2.2, Eqn. (3.47)):

c_eff=ρc_p=0,824×15,5=12,77 mm

Effective area of the edge stiffener (§§3.7.3.2.2, Eqn. (3.48)):

A_s=tb_e2+c_eff=0,9617,57+12,77=29,126 mm^(2)

Step 2: Use the initial effective cross-section of the stiffener to determine the reduction factor, allowing for the effects of the continuous spring restraint.

The elastic critical buckling stress for the edge stiffener is

σ_cr,s=(2sqrt(KEI_s))/(A_s)

where:

K is the spring stiffness per unit length (§§3.7.3.1, Eqn. (3.44)):

K=(Et^(3))/(41-ν^(2))(1)/(b_1^(2)h_p+b_1^(3)+0,5b_1b_2h_pk_f)

with:

b_1 – distance from the web to the centre of the effective area of the stiffener in compression (upper flange)

b_1=b_p1-(b_e2t b_e2/2)/(b_e2+c_efft)=46-(17,57×0,96×17,57/2)/(17,57+12,77×0,96)=40,913 mm

k_f=0 for bending about the y-y axis

K=0,161 N/mm^(2)

I_s is the effective second moment of area of the stiffener:

I_s=(b_e2t^(3))/(12)+(c_eff^(3)t)/(12)+b_e2t(c_eff^(2))/(2b_e2+c_eff)^(2)+c_efft(c_eff)/(2)-(c_eff^(2))/(2b_e2+c_eff)^(2)

⇒I_s=457,32 mm^(4)

so, the elastic critical buckling stress for the edge stiffener is

σ_cr,s=(2sqrt(0,161×210000×457,32))/(29,126)=270,011 N/mm^(2)

Thickness reduction factor χ_d for the edge stiffener

The relative slenderness:

λ_d=sqrt(f_yb/σ_cr,s)=sqrt(350/270,011)=1,139

The reduction factor will be:

if λ_d≤0,65

χ_d=1,0

if 0,65<λ_d<1,38

χ_d=1,47-0,723×λ_d

if λ_d>1,38

χ_d=0,66/λ_d

⇒0,65<λ_d=1,139<1,38  so  χ_d=1,47-0,723×1,139=0,646

Step 3: As the reduction factor for buckling of the stiffener is χ_d<1, iterate to refine the value of the reduction factor for buckling of the stiffener.

The iterations are carried out based on modified values of ρ obtained using:

σ_com,Ed,i=χ_df_yb/γ_M0  and  λ_p,red=λ_psqrt(χ_d)

The iteration stops when the reduction factor χ converges.

Initial values (iteration 1):

χ_d=0,646  b_e2=17,57 mm  c_eff=12,77 mm

Final values (iteration n):

χ_d=χ_d,n=0,614  b_e2=b_e2,n=20,736 mm  c_eff=c_eff,n=12,77 mm

Final values of effective properties for flange and lip in compression are:

χ_d=0,614  b_e2=20,736 mm  c_eff=12,77 mm

and b_e1=17,57 mm

t_red=tχ_d=0,96×0,614=0,589 mm

2.4 Effective Section Properties of the Web

The position of the neutral axis with regard to the flange in compression:

h_c=(c_ph_p-c_p^(2)/2+b_p2h_p+h_p^(2)/2+c_eff^(2)χ_d/2)/(c_p+b_p2+h_p+b_e1+b_e2+c_effχ_d)

h_c=79,5 mm

The stress ratio:

ψ=(h_c-h_p)/(h_c)=(79,5-149)/(79,5)=-0,874

The buckling factor:

k_σ=7,81-6,29ψ+9,78ψ^(2)=20,76

The relative slenderness:

λ_p,h=(h_p/t)/(28,4εsqrt(k_σ))=(149/0,96)/(28,4sqrt(235/350)sqrt(20,76))=1,464

The width reduction factor is:

ρ=(λ_p,h-0,0553+ψ)/(λ_p,h^(2))=(1,464-0,0553-0,874)/(1,464^(2))=0,629

The effective width of the zone in compression of the web is:

h_eff=ρh_c=0,629×79,5=50 mm

Near the flange in compression:

h_e1=0,4h_eff=0,4×50=20 mm

Near the neutral axis:

h_e2=0,6h_eff=0,6×50=30 mm

The effective width of the web near the flange in compression:

h_1=h_e1=20 mm

Near the flange in tension:

h_2=h_p-h_c-h_e2=149-79,5-30=99,5 mm

Figure 2.4

2.5 Effective section properties

Effective cross-section area:

A_eff=tc_p+b_p2+h_1+h_2+b_e1+b_e2+c_effχ_d

A_eff=0,9615,5+40+20+99,5+17,57+20,736+12,77×0,614

A_eff=204,62 mm^(2)

Position of the neutral axis with regard to the flange in compression:

z_c=(tc_ph_p-c_p^(2)/2+b_p2h_p+h_2h_p-h_2/2+h_1^(2)/2+c_eff^(2)χ_d/2)/(A_eff)

z_c=85,75 mm

Position of the neutral axis with regard to the flange in tension:

z_t=h_p-z_c=149-85,75=63,25 mm

Second moment of area:

I_eff,y=(h_1^(3)t)/(12)+(h_2^(3)t)/(12)+(b_p2t^(3))/(12)+(c_p^(3)t)/(12)+(b_e1t^(3))/(12)+(b_e2χ_dt^(3))/(12)+(c_eff^(3)χ_dt)/(12)

+c_ptz_t-c_p/2^(2)+b_p2tz_t^(2)+h_2tz_t-h_2/2^(2)+h_1tz_c-h_1/2^(2)

+b_e1tz_c^(2)+b_e2χ_dtz_c^(2)+c_effχ_dtz_c-c_eff/2^(2)

I_eff,y=668103 mm^(4)

Effective section modulus:

with regard to the flange in compression

W_eff,y,c=(I_eff,y)/(z_c)=(668103)/(85,75)=7791 mm^(3)

with regard to the flange in tension

W_eff,y,t=(I_eff,y)/(z_t)=(668103)/(63,25)=10563 mm^(3)

