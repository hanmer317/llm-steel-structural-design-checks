> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 5; printed pages 135–142; PDF pages 143–150

C093 Documentation

0. Case Information

Case ID: C093

Title: Welded joint

Source: Structural Stainless Steel Manual 3rd Ed

Worked Example: Design Example 5

Source pages: Printed pp. 135–142; PDF pp. 143–150

1. Problem Definition

1.1 Problem Description

The joint configuration and its loading are shown in Figure 1.1. There are two identical plane fillet-weld joints of constant throat size sharing the applied loading. Determine the required throat size. Right-angle equal-leg welds are used throughout.

Figure 1.1

1.2 Extracted Information from Figure

Each weld group lies in a y–z plane and consists of two horizontal runs 175 mm long joined by a vertical run 250 mm long. The two groups are placed symmetrically. The total applied force components are N_x=−20 kN, N_y=+30 kN and N_z=+300 kN, with z positive downwards. The load point is 140 mm above the weld-group centroid. The horizontal weld runs terminate at the column face, 100 mm in the positive y direction from the column centreline; the load line is 300 mm in the positive y direction from that centreline.

1.3 Additional Input Data

The material is stainless steel grade 1.4401. (This information is required because the parent-metal grade is needed to determine the weld design strength consistently.)

The yield and ultimate tensile strengths of the weld exceed those of the parent metal. (This information is required because the weld-metal strength condition is needed to use the parent-metal resistance basis consistently.)

For the elastic weld-group model, the two identical joints share the applied loading equally, and the effective load point is taken in the plane of each weld group, with e_xc=0. (This information is required because the load-sharing and application-plane assumptions are needed to establish the forces and moments on each weld group consistently.)

The weld throat is assumed to be full size over the entire indicated weld length. (This information is required because the effective weld-length assumption is needed to use the indicated geometry in the weld resistance checks consistently.)

For the basic-strength approach, adopt the conservative equivalent-stress acceptance limit 0.9f_u/γ_M2 used in the numerical throat calculation. (This information is required because the declared conservative acceptance criterion is needed to reproduce the throat requirement without treating a calculated strength or selected throat size as an input consistently.)

2. Reference Solution

2.1 Material properties and partial safety factor

According to Reference: Design Manual for Structural Stainless Steel, Table 3.1, Sections 3.2.4, 6.4.1 and 6.4.2; Table 2.1,

Use grade 1.4401. Take the 0.2% proof stress as the yield strength:

f_y=220 N/mm^(2), f_u=530 N/mm^(2), E=200000 N/mm^(2), G=76900 N/mm^(2).

It is assumed that the yield and ultimate tensile strengths of the weld exceed those of the parent metal.

γ_M2=1.25,  β_w=1.0.

The need for a length reduction factor will be examined.

2.2 Elastic analysis

According to Reference: EN 1993-1-8, 2.5,

An elastic analysis is used to design the right-angle equal-leg fillet weld for the indicated load case. This gives a conservative estimate of joint resistance.

Coordinates x_c,y_c,z_c refer to right-handed principal axes at the weld-group centroid. The joint lies in the y–z plane, so x_c=0. The purpose is to find forces at the most severely loaded, or critical, points. A point furthest from the centroid is a candidate critical point.

For a general weld group, the applied force and eccentricity vectors are:

N_w,Ed=N_x,Ed,N_y,Ed,N_z,Ed,  e_N=e_xc,e_yc,e_zc.

The eccentricity vector gives the coordinates of the force application point. The effective point in the plane of each weld group is an elastic-analysis idealization used here. The moments are:

M_xc,Ed=e_ycN_z,Ed−e_zcN_y,Ed.

M_yc,Ed=e_zcN_x,Ed−e_xcN_z,Ed.

M_zc,Ed=e_xcN_y,Ed−e_ycN_x,Ed.

With throat size a, linear elastic analysis gives forces per unit weld length:

F_wx,Ed=a(N_x,Ed)/(A_w)+(z_cM_yc,Ed)/(I_yc)−(y_cM_zc,Ed)/(I_zc).

F_wy,Ed=a(N_y,Ed)/(A_w)+(x_cM_zc,Ed)/(I_zc)−(z_cM_xc,Ed)/(I_xc).

F_wz,Ed=a(N_z,Ed)/(A_w)+(y_cM_xc,Ed)/(I_xc)−(x_cM_yc,Ed)/(I_yc).

The resisting throat area and principal inertias are:

A_w=∫a dl=∑a_il_i.

I_xc=∫ay_c^(2)+z_c^(2) dl, I_yc=∫ax_c^(2)+z_c^(2) dl, I_zc=∫ax_c^(2)+y_c^(2) dl.

For constant throat and x_c=0:

A_w/a=∫dl=∑l_i.

I_zc/a=∫y_c^(2) dl, I_yc/a=∫z_c^(2) dl, I_xc/a=∫y_c^(2)+z_c^(2) dl=I_yc+I_zc/a.

2.3 Design approaches

According to Reference: Design Manual for Structural Stainless Steel, Section 6.4.2,

Two procedures are allowed. The simplified procedure uses the vector sum of all induced force components and compares it with shear strength multiplied by throat size. It ignores throat orientation and is more conservative. The directional procedure compares the weaker connected part’s basic strength with a von Mises type throat stress, accounting for throat orientation, and is the more precise procedure.

2.3.1 Simplified design shear strength

According to Reference: EN 1993-1-8, 4.5.3.3,

F_w,Ed=sqrt(F_wx,Ed^(2)+F_wy,Ed^(2)+F_wz,Ed^(2))≤F_w,Rd=af_vw,d.

f_vw,d=(f_u)/(sqrt(3)β_wγ_M2),  a≥(F_w,Ed)/(f_vw,d).

For stainless steel, β_w may be taken as 1.0. F_w,Rd is the resistance per unit length for throat size a.

2.3.2 Basic design strength

The throat stresses σ_⊥, τ_⊥ and τ_∥ account for throat-plane orientation relative to the resultant weld force.

According to Reference: Design Manual for Structural Stainless Steel, Equations 6.12a and 6.12b,

sqrt(σ_⊥^(2)+3τ_⊥^(2)+τ_∥^(2))≤(f_u)/(β_wγ_M2).

σ_⊥≤(0.9f_u)/(γ_M2).

The separate normal-stress check is not critical for this plane right-angle equal-leg weld group, but may be critical for partial-penetration bevel joints.

For these welds the following force-based expression can replace explicit throat-stress calculations. Here F_w,x abbreviates F_wx,Ed, and similarly for the other components:

2F_w,x^(2)+2F_w,y^(2)+2F_w,z^(2)+F_w,y^(2)cos^(2)θ+F_w,z^(2)sin^(2)θ

​−2F_w,xF_w,ysinθ+2F_w,xF_w,zcosθ+2F_w,yF_w,zsinθcosθ≤(af_u)/(β_wγ_M2)^(2).

The angle θ is between the y axis and weld axis.

Figure 2.3

The critical-point force components are determined in the appendix below.

2.4 Design using the simplified approach

According to Reference: EN 1993-1-8, Equation 4.4,

f_vw,d=(530)/(1.01.25sqrt(3))≈245 N/mm^(2).

For a 1 mm throat:

F_w,Ed=sqrt(243^(2)+747^(2)+966^(2))=1245 N/mm.

a≥(1245)/(245)=5.08 mm.

Documentation Note: The source rounds the simplified-method required throat to 5.0 mm, although its displayed 1245/245 gives 5.08 mm. The numerical requirement is retained as 5.08 mm here. The separate basic-strength calculation below establishes its own 5 mm selection; the rounded simplified-method value is not used as proof that 5 mm meets the simplified check.

2.5 Design using the basic-strength approach

The strength value used in the source numerical check is:

(0.9f_u)/(γ_M2)=(0.9530)/(1.25)=381.6 N/mm^(2).

f_u is the ultimate strength of the weaker connected part. At point (a), θ=0^(∘), so the force expression becomes:

2F_wx,Ed^(2)+3F_wy,Ed^(2)+2F_wz,Ed^(2)+2F_wx,EdF_wz,Ed≤(af_u)/(β_wγ_M2)^(2).

Using the source’s more conservative numerical strength 381.6 N/mm²:

a≥(sqrt(2−243^(2)+3747^(2)+2966^(2)+2−243966))/(381.6)=4.7 mm.

Adopt a 5 mm throat and assume it is full size over its entire length.

Documentation Note: The general equivalent-stress expression uses fu/(βwγM2) = 424 N/mm², whereas the source numerical throat calculation uses 0.9fu/γM2 = 381.6 N/mm². This is a lower, conservative numerical limit, and its 4.7 mm result and adopted 5 mm throat are retained. The unexplained symbol γMw in the source’s point-(a) formula is aligned with the earlier βwγM2 notation; it does not introduce an extra material factor.

According to Reference: EN 1993-1-8, Equation 4.9,

A reduction is required for splice joints when the effective fillet-weld length exceeds 150a. It seems less relevant to this joint type, but conservatively consider the full weld-group length:

β_LW,1=1.2−0.2(L_j)/(150a)=1.2−0.2(600)/(1505)=1.04.

Take β_LW,1=1.0. A length reduction of weld design strength is not required.

2.6 Appendix Calculation of force components at the critical point

2.6.1 Geometry and centroid

There are two similar joints, one on each side of the column, sharing the loads. Only one is examined; it lies in the y–z plane.

For a constant throat and straight segments, per unit throat:

A_w/a=∑L_i=2175+250=600 mm^(2)/mm.

The centroid distance from the vertical weld run is:

y=(∑y_iA_w,i/a)/(∑A_w,i/a)=(∑y_iL_i)/(∑L_i)=(287.5175+0250)/(600)≈51 mm.

Figure 2.6

At critical point (a):

y_ca=175−51=+124 mm,  z_ca=−125 mm.

Point (d) is another candidate, with y_cd=+124 mm and z_cd=+125 mm. For this load case point (a) is the most critical.

2.6.2 Inertias

I_yc/a=∫z_c^(2) ds=2175125^(2)+250^(3)/12=6.77×10^(6) mm^(4)/mm.

I_zc/a=∫y_c^(2) ds=25051^(2)+2175^(3)/12+217587.5−51^(2).

I_zc/a=2.01×10^(6) mm^(4)/mm.

I_xc=a∫r_c^(2) ds=I_zc+I_yc,  I_xc/a=6.77+2.0110^(6)=8.78×10^(6) mm^(4)/mm.

2.6.3 Applied forces and moments

Each joint carries half the total actions:

N_x,Ed=−20/2=−10, N_y,Ed=30/2=+15, N_z,Ed=300/2=+150 kN.

The effective load point is taken in the joint plane:

e_xc=0, e_yc=300−100+175−51=+324 mm, e_zc=−140 mm.

M_xc,Ed=324150−−14015=+50.7 kNm.

M_yc,Ed=−140−10−0150=+1.4 kNm.

M_zc,Ed=015−324−10=+3.24 kNm.

2.6.4 Critical-point force components

For the plane joint:

F_wx,Ed=(N_x,Ed)/(A_w/a)+(z_caM_yc,Ed)/(I_yc/a)−(y_caM_zc,Ed)/(I_zc/a).

F_wy,Ed=(N_y,Ed)/(A_w/a)−(z_caM_xc,Ed)/(I_xc/a),  F_wz,Ed=(N_z,Ed)/(A_w/a)+(y_caM_xc,Ed)/(I_xc/a).

Direct-force contributions, applicable at all points:

F_w,x^(N_x)=(−10)/(600)=−0.017, F_w,y^(N_y)=(15)/(600)=0.025, F_w,z^(N_z)=(150)/(600)=0.25 kN/mm.

Moment contributions at (a):

F_w,y^(M_xc)=−50.7×10^(6)(−125)/(8.78×10^(6))=+722 N/mm.

F_w,z^(M_xc)=50.7×10^(6)(124)/(8.78×10^(6))=+716 N/mm.

F_w,x^(M_yc)=1.41×10^(6)(−125)/(6.77×10^(6))=−26 N/mm.

F_w,x^(M_zc)=−3.24×10^(6)(124)/(2.01×10^(6))=−200 N/mm.

Combining forces and moments:

F_wx,Ed=−17−26−200=−243 N/mm.

F_wy,Ed=25+722=747 N/mm,  F_wz,Ed=250+716=966 N/mm.

These force components are for a weld with 1 mm throat throughout its effective length.

