> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; 6 – Bolted joint; printed pages 143–148; PDF pages 151–156

C094 Documentation

0. Case Information

Case ID: C094

Title: Stainless steel angle-to-gusset bolted joint in tension

Source: Design Manual for Structural Stainless Steel, Third Edition

Worked Example: 6 – Bolted joint

Source pages: Printed pp. 143–148; PDF pp. 151–156

1. Problem Definition

1.1 Problem Description

A 100×100×10 angle loaded in tension is connected by one leg to a 10 mm thick gusset plate. The angle and gusset plate are stainless steel grade 1.4401. Eight austenitic M16 bolts of property class 50 are arranged in staggered rows. Determine the design resistance of the proposed joint shown in Figure 1.1.

Figure 1.1 Proposed bolted joint

The connection is Category A, bearing type. The ultimate design load must not exceed either the design shear resistance or the design bearing resistance.

According to Reference: EN 1993-1-8, Clause 3.4.1,

1.2 Extracted Information from Figure

Figure 1.1:

One leg of the 100×100×10 angle is bolted to the 10 mm thick gusset plate; the other leg projects perpendicular to the plate.

The connection contains eight M16 property class 50 bolts in 18 mm diameter holes, arranged in two staggered longitudinal rows of four bolts each.

The connected angle leg is 100 mm wide. The upper bolt row is 40 mm from its upper edge; the rows are 35 mm apart; the lower row is 25 mm from its lower edge.

The longitudinal pitch between adjacent bolts in the same row is 60 mm. The two rows are offset by 30 mm in the longitudinal direction, so successive bolt centres in the alternating staggered sequence are 30 mm apart.

The first bolt centre is 30 mm from the near end of the gusset plate. The last bolt centre is 30 mm from the end of the angle. The dimensioned distance from that gusset edge to the angle end is nine intervals of 30 mm, or 270 mm.

The first and last bolt centres are therefore 210 mm apart, and the last bolt centre is 240 mm from the near gusset edge.

At the near gusset edge, the plate width is 100 mm. Its upper and lower edges slope outward toward the far end of the connection.

At the transverse plane of the last bolt centre, the plate extends 70 mm above and 70 mm below the connected 100 mm angle leg, giving a total plate width of 240 mm.

The section view shows both angle legs as 100 mm long and the plate thickness as 10 mm.

The tensile force on the angle is directed away from the bolted overlap toward the left.

1.3 Additional Input Data

Adopt bolts in single shear, with the shear plane passing through the threaded portion. (This information is required to select the bolt shear coefficient and tensile stress area.)

2. Reference Solution

Unless identified as EN 1993-1-8, section, table and equation references in this solution are to the Design Manual for Structural Stainless Steel, Third Edition.

2.1 Material Properties

The angle and plate are grade 1.4401. Use the 0.2% proof stress as the yield strength.

According to Reference: Design Manual for Structural Stainless Steel, Table 3.1 and Section 3.2.4,

f_y=220 N/mm^(2), f_u=530 N/mm^(2)

For property class 50 bolts:

According to Reference: Design Manual for Structural Stainless Steel, Table 3.3,

f_yb=210 N/mm^(2), f_ub=500 N/mm^(2)

2.2 Partial Safety Factors

According to Reference: Design Manual for Structural Stainless Steel, Table 2.1,

γ_M0=γ_M1=1.1

For net section resistance and bolt shear and bearing resistance:

γ_M2=1.25

2.3 Position and Size of Holes

According to Reference: Design Manual for Structural Stainless Steel, Section 6.2.3,

d_0=18 mm, e_1=30 mm, e_2=25 mm

1.2d_0=1.2×18=21.6 mm<e_1,e_2<4t+40=80 mm

For the staggered rows:

p_1=60 mm>2.2d_0=39.6 mm

sqrt(30^(2)+35^(2))=46.1 mm>2.4d_0=43.2 mm

p_2=35 mm>1.2d_0=21.6 mm

Note: Under compression loading, e_2 and p_1 would also require local buckling checks for outstand and internal elements, respectively, for both the angle and gusset plate.

2.4 Angle Resistance in Tension

2.4.1 Gross Cross Section

Gross cross-sectional area of the angle:

A_g=1915 mm^(2)

According to Reference: Design Manual for Structural Stainless Steel, Section 6.2.3, Equation (6.4),

N_pl,Rd=(A_gf_y)/(γ_M0)=(1915×220)/(1.1×10^(3))=383 kN

2.4.2 Net Cross Section

For staggered holes, take the lesser of the gross area minus the deduction for non-staggered holes and the staggered-path net area.

According to Reference: Design Manual for Structural Stainless Steel, Section 4.6.4,

A_net=A_g−tnd_0−∑(s^(2))/(4p)

For a straight path through one hole:

A_g−td_0=1915−10×18=1735 mm^(2)

For the path through two staggered holes, n=2, s=30 mm and p=35 mm:

Figure 2.4.2 Staggered net section through two holes

A_net=1915−102×18−(30^(2))/(4×35)≈1915−1036−6.4=1619 mm^(2)

Therefore use A_net=1619 mm^(2).

Conservatively use the reduction factor for an angle connected by one leg with a single row of bolts. Interpolating for more than three bolts in one row:

According to Reference: Design Manual for Structural Stainless Steel, Table 6.1,

β_3=0.57

According to Reference: Design Manual for Structural Stainless Steel, Section 6.2.3, Equation (6.8),

N_u,Rd=(β_3A_netf_u)/(γ_M2)=(0.57×1619×530)/(1.25×10^(3))=391.3 kN

2.5 Angle Resistance in Block Tearing

Use EN 1993-1-8 rather than EN 1993-1-1 because it explicitly covers angles. Figure 2.5 shows the potential block tearing path, with a transverse extent of 60 mm and longitudinal extent of 240 mm.

Figure 2.5 Block tearing of the connected angle leg

According to Reference: EN 1993-1-8, Clause 3.10.2(3), Equation (3.10),

V_eff,2,Rd=(0.5f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0)

Considering the rows as staggered:

A_nt=60−1810=420 mm^(2), A_nv=240−4×1810=1680 mm^(2)

V_eff,2,Rd=(0.5×530×420)/(1.25×10^(3))+(220×1680)/(sqrt(3)×1.1×10^(3))=89+194=283 kN

Considering the rows as if non-staggered:

A_nt=60−18−910=330 mm^(2), A_nv=240−3×18−910=1770 mm^(2)

According to Reference: EN 1993-1-8, Clause 3.10.2(3), Equation (3.10),

V_eff,2,Rd=(0.5×530×330)/(1.25×10^(3))+(220×1770)/(sqrt(3)×1.1×10^(3))=70+204=274 kN

Documentation Note: For the second angle block tearing check, the source cites Clause 3.10.2(2), Equation (3.9), although its expression is the eccentric block tearing expression with 0.5f_uA_nt. The citation is corrected to Clause 3.10.2(3), Equation (3.10), consistent with the preceding angle check. The resistance remains 274 kN.

2.6 Gross Cross Section of the Gusset Plate

According to Reference: Design Manual for Structural Stainless Steel, Section 4.7.2, Equation (4.22),

A_g=10100+70+70=2400 mm^(2)

N_pl,Rd=(A_gf_y)/(γ_M0)=(2400×220)/(1.1×10^(3))=480 kN

2.7 Net Cross Section of the Gusset Plate

2.7.1 Section Near the End of the Angle

At the wide end of the connection, where the plate carries the greatest transferred load, b=100+70+70=240 mm. For a path through one hole:

According to Reference: Design Manual for Structural Stainless Steel, Section 4.7.2,

A_net=A_g−d_0t=2400−18×10=2220 mm^(2)

For a path through two staggered holes, s=30 mm and p=35 mm:

A_net=A_g−2d_0t+(s^(2)t)/(4p)=2400−2×18×10+(30^(2)×10)/(4×35)≈2104 mm^(2)

Use A_net=2104 mm^(2).

According to Reference: Design Manual for Structural Stainless Steel, Section 4.7.2, Equations (4.23) and (4.24),

N_u,Rd=(k_rA_netf_u)/(γ_M2)

k_r=1+3r(d_0)/(u)−0.3≤1.0

Here, r is the number of bolts at the cross section divided by the total number of bolts in the connection, and u is the lesser of 2e_2 and p_2.

r=(2)/(8), u=min2e_2,p_2=35 mm

1+3×(2)/(8)(18)/(35)−0.3=1.16>1.0

Documentation Note: The source gives the general expression with 3r, but its numerical substitution prints 2×2/8. The multiplier is corrected to 3, consistent with Equation (4.24) and the source result 1.16. The capped value k_r=1.0 and net section resistance are unchanged.

k_r=1.0, N_u,Rd=(1.0×2104×530)/(1.25×10^(3))=892.1 kN

2.7.2 Intermediate Net Cross Section

Check the section at the first bolt hole near the gusset edge. The linear widening of the plate gives:

b=100+(30)/(240)×140=117.5 mm

According to Reference: Design Manual for Structural Stainless Steel, Section 4.6.4,

A_net=117.5×10−18×10=995 mm^(2)

This section must transmit the load from one bolt.

According to Reference: Design Manual for Structural Stainless Steel, Equation (4.23),

N_u,Rd=(1.0×995×530)/(1.25×10^(3))=421.88 kN

No other intermediate gusset net sections need checking in this example: the transferred load cannot exceed the angle resistance, which is smaller than this value.

2.8 Gusset Plate Resistance in Block Tearing

Figure 2.8 Block tearing of the gusset plate

The block tearing path has a transverse extent of 35 mm and longitudinal extent of 240 mm.

According to Reference: EN 1993-1-8, Clause 3.10.2(2), Equation (3.9),

V_eff,1,Rd=(f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0)

Considering the rows as staggered:

A_nt=35−910=260 mm^(2)

A_nv=240−4×18+240−3×18−910=3450 mm^(2)

V_eff,1,Rd=(530×260)/(1.25×10^(3))+(220×3450)/(sqrt(3)×1.1×10^(3))=110.2+398.4=508.6 kN

Considering the rows as if non-staggered:

A_nt=35−2×910=170 mm^(2)

A_nv=2×240−6×18−2×910=3540 mm^(2)

V_eff,1,Rd=(530×170)/(1.25×10^(3))+(220×3540)/(sqrt(3)×1.1×10^(3))=72.1+408.8=480.9 kN

2.9 Bolt Shear Resistance

The bolts are in single shear with the shear plane through the threads.

According to Reference: Design Manual for Structural Stainless Steel, Section 6.2.4, Equation (6.9),

α=0.5, A_s=157 mm^(2)

F_v,Rd=(αf_ubA_s)/(γ_M2)=(0.5×500×157)/(1.25×10^(3))=31.4 kN

The shear resistance of the bolt group is:

n_bF_v,Rd=8×31.4=251.2 kN

2.10 Bolt and Ply Bearing Resistance

According to Reference: Design Manual for Structural Stainless Steel, Section 6.2.3, Equation (6.2),

F_b,Rd=(k_1α_bf_u,reddt)/(γ_M2)

Consider bearing of the end M16 bolt on the 10 mm thick ply, with e_1=30 mm, e_2=25 mm, p_1=60 mm and p_2=35 mm. Use the reduced bearing stress to avoid excessive bolt-hole deformation at serviceability load levels.

According to Reference: Design Manual for Structural Stainless Steel, Equation (6.1),

f_u,red=0.5f_y+0.6f_u≤f_u

f_u,red=0.5×220+0.6×530=428 N/mm^(2)<530 N/mm^(2)

α_d=(e_1)/(3d_0)=(30)/(3×18)=0.556

α_b=minα_d,f_ub/f_u,red,1.0=min0.556,500/428,1.0=0.556

k_1=min2.8(e_2)/(d_0)−1.7,2.5=min2.8(25)/(18)−1.7,2.5=2.2

The bolt itself is not critical in bearing, since f_ub/f_u,red=500/428=1.17>1.0.

According to Reference: Design Manual for Structural Stainless Steel, Equation (6.2),

F_b,Rd=(2.2×0.556×428×16×10)/(1.25×10^(3))=67.0 kN

The bearing resistance of the bolt group is:

n_bF_b,Rd=8×67.0=536 kN

The critical failure mode for the bolts is shear.

2.11 Joint Design Resistance at ULS

The joint resistance is governed by the lowest resistance among the angle, gusset plate and bolt group checks. The minimum angle resistance is its block tearing resistance, 274 kN, but the bolt group shear resistance is lower:

N_Rd=n_bF_v,Rd=251.2 kN<274 kN

Therefore the design resistance of the joint is 251.2 kN, governed by bolt shear.

Documentation Note: The source concludes that the joint resistance is 274 kN, governed by angle block tearing, although it has already calculated a bolt group shear resistance of 251.2 kN. The conclusion is corrected to the minimum calculated resistance, 251.2 kN, governed by bolt shear. The individual check resistances are unchanged.

