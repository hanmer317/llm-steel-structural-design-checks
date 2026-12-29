> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 7.4.1 Example 1; printed pages 636-647; PDF pages 661-672

C118 Documentation

0. Case Information

Case ID: C118

Selection identifier: NC10

Title: Truss joint weld and chord stiffener checks

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 7.4.1 Example 1

Source pages: Printed pp. 636-647; PDF pp. 661-672

1. Problem Definition

1.1 Problem Description

Verify the fixed welds between the tension diagonal and chord, the chord web under the local transverse load, and the selected paired chord stiffeners. The task checks supplied components and does not select a new truss or certify the complete truss system. The diagonal-to-diagonal full penetration weld is a specified detail, not a numerically assessed component.

Figure 1.1

1.2 Extracted Information from Figure

Two S355 UB 457 x 152 x 60 diagonals meet an S355 UB 762 x 267 x 147 bottom chord. Each diagonal has an 800 kN tensile axial force and is inclined at 60 degrees to the chord. The intermediate vertical member carries a downward force marked 1600 sin(60 degrees) kN. S355 100 x 10 mm stiffener plates are shown at the chord loading positions.

1.3 Additional Information

Provide paired 100 x 10 mm stiffeners on both sides of the chord web at all four loading positions, with 20 mm corner cope cutouts. The clear stiffener height is the clear chord web depth; assume pin-ended out-of-plane effective length equal to that height. (This information is required because the fixed stiffener arrangement, cope size and end conditions define its resistance check consistently.)

Use matching S355 fillet welds with 10 mm equal legs at the diagonal flange to chord interfaces. Each diagonal flange force is shared by the outer full-width weld and inner weld over the clear flange width between the web fillets. (This information is required because the specified weld size and effective welded edges define the flange attachment check consistently.)

For the separate diagonal web weld check, two weld lines each contain a 230 mm segment and a 440 mm segment, with 7.0 mm effective throat. Use full penetration butt welds between the diagonals where fusion-face angles are 30 and 150 degrees. (This information is required because the selected web weld geometry and diagonal-to-diagonal weld detail define the fixed attachment consistently.)

Distribute each diagonal axial force equally between its two flanges for the flange weld check. Evaluate the diagonal web weld separately against the full diagonal axial force without adding its resistance to that of the flange welds. For the chord web transverse load check use one-half of the vertical member force at one flange load position. (This information is required because the load allocation defines the local component actions consistently.)

The chord web panel is long between transverse stiffeners. The chord web is free from a separately applied longitudinal compressive stress at the checked load position. (This information is required because the panel proportions and local stress state define the patch-loading and web compression models consistently.)

2. Reference Solution

2.1 Reference data and material basis

According to Reference: BCA Section 7.4.1 Example 1; SS EN 1993-1-8 Section 4; SS EN 1993-1-5 Sections 5, 6 and 9; SCI P398 web compression procedures.

Standard UB 457 x 152 x 60 properties are b=152.9, t_f=13.3, t_w=8.1 and root radius 10.2 mm. UB 762 x 267 x 147 properties are h=754, b=265.2, t_w=12.8, t_f=17.5, root radius 16.5 mm, clear web depth 686 mm and area 18700 mm². Use web and stiffener f_y=355, chord flange f_y=345 N/mm², E=210000 N/mm², γ_M0=γ_M1=1.0 and γ_M2=1.25. For the welds, use the retained conservative S355 matching-weld basis f_u=470 N/mm² and β_w=0.9.

2.2 Diagonal flange and web welds

F_flange,Ed=800/2=400 kN.

a_A=10cos30^(∘)=8.6603 mm,  a_B=10cos60^(∘)=5.0000 mm.

q_L,Rd=af_u/sqrt(3)β_wγ_M2,  K=sqrt(3/1+2cos^(2)θ).

The force-to-throat angles are 30 degrees for weld A and 60 degrees for weld B, obtained from the 60 degree diagonal and the two fusion-face arrangements. The transverse line resistances are 2.28826 and 1.70557 kN/mm.

F_flange,w,Rd=152.92.28826+152.9−8.1−210.21.70557=562.05 kN>400 kN.

L_w=2230+440=1340 mm, F_web,w,Rd=13407(470)/(sqrt(3)0.91.25)10^(−3)=2262.49 kN>800 kN.

The separate flange and web weld checks pass. Fillet weld resistance at the 30 and 150 degree diagonal-to-diagonal fusion faces is not assumed; the specified full penetration detail addresses those interfaces.

2.3 Unstiffened chord web under transverse loading

F_Ed=(1600sin60^(∘))/(2)=692.82 kN.

d/t_w=686/12.8=53.594<72sqrt(235/355)=58.580.

With the retained national-annex factor η=1.0, a separate chord web shear buckling reduction is not needed for this slenderness. For the transverse patch load, the long panel gives k_F=6.

m_2=0.02686/17.5^(2)=30.732800, s_s=13.3+210=33.3 mm.

l_y=s_s+2t_f1+sqrt((f_yfb)/(f_ywt_w)+m_2)=317.9261 mm.

λ_F=sqrt((l_yf_ywd)/(0.9k_FEt_w^(2)))=0.645540>0.5,  χ_F=0.774546.

F_patch,Rd=355χ_Fl_y12.810^(−3)=1118.95 kN>692.82 kN.

2.4 Local chord web compression

A_v,chord=18700−2265.217.5+12.8+216.517.5=10219.50 mm^(2).

b_eff,c=13.3+210+517.5+16.5=203.30 mm.

λ_p=0.932sqrt((b_eff,cdf_y)/(Et_w^(2)))=1.117998, ρ=0.734445.

ω=1+1.3(b_eff,ct_w)/(A_v,chord)^(2)^(−1/2)=0.960345.

F_c,Rd=ωρb_eff,ct_wf_y10^(−3)=651.57 kN<692.82 kN.

The unstiffened local web compression check fails; the specified stiffeners are therefore assessed. This local failure is not the final outcome for the stiffened detail.

2.5 Fixed stiffener resistance

b_s/t_s=100/10=10<1/sqrt(5.3355/210000)=10.5647.

I_min=0.7568612.8^(3)=1078984.70 mm^(4).

I_s=(102100+12.8^(3))/(12)+(30ε12.812.8^(3))/(12)=8084935.17 mm^(4)>I_min.

A_s,net=30ε12.8+1012.8+2100−2010=5727.09 mm^(2).

N_pl,Rd=A_s,net35510^(−3)=2033.12 kN.

i_s=sqrt(I_s/A_s,net)=37.57261 mm, λ_s=(686)/(i_s93.9ε)=0.238983.

Φ_s=0.51+0.49λ_s−0.2+λ_s^(2)=0.538107, χ_s=0.980167.

N_b,Rd=χ_sA_s,net35510^(−3)=1992.79 kN>692.82 kN.

2.6 Conclusion and corrections

The diagonal-to-chord flange and web welds and the selected paired stiffener section checks pass. The unstiffened chord web compression resistance is insufficient. Stiffeners remain specified at all four load positions. Stiffener attachment welds, global truss stability and diagonal-to-diagonal butt weld execution are not certified by these numerical checks.

Documentation Note: The printed chord shear-area substitution contains a root radius of 165.5 mm; the standard section value is 16.5 mm and gives the stated 10219.5 mm² area. Dimensionless m_2 is not a length. Derived quantities and buckling factors are recalculated without early rounding, so small differences from printed resistances do not change the conclusions. The 692.82 kN local force is derived explicitly from one-half of the vertical member force rather than ambiguously described as one-half of a diagonal force.

