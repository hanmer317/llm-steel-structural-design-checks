> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 2.5.1 Example 20; printed pages 422-429; PDF pages 447-454

C112 Documentation

0. Case Information

Case ID: C112

Selection identifier: NC04

Title: Stiffened extended fin plate local verification

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 2.5.1 Example 20

Source pages: Printed pp. 422-429; PDF pp. 447-454

Revision: Approved benchmark variant with a 12 mm stiffener. The original source illustration is retained in Section 2 for provenance.

1. Problem Definition

1.1 Problem Description

Check the local effect of a stiffening plate added to an extended fin plate. Assess the fin plate classification, local nominal moment resistance and specified attachment welds for a vertical shear of 100 kN. The required nominal moment criterion is first yield of the elastic L section; report ideal plastic resistance only as supplementary information. Treat this as a fixed detail verification, not a redesign exercise. The bolt group and overall beam resistance are outside this local scope. The fixed revised detail has a 10 mm S275 fin plate and a 12 mm S275 stiffener. The supporting member is an S355 UB 457 × 152 × 67. The fin plate is 290 mm deep with four holes in one vertical line at 60 mm pitch and a 55 mm upper end distance.

Figure 1.1 Revised benchmark nominal section

1.2 Extracted Information from Figure

The nominal L section has a 10 mm thick S275 fin plate and a 12 mm thick S275 stiffener. The stiffener projects 100 mm from the adjacent face of the fin plate. The clear vertical fin-plate leg below the stiffener is 72.4 mm. The two rectangular components meet without overlap.

1.3 Additional Information

The local design shear is 100 kN. Before adding the stiffener, the support to bolt line distance is 137.4 mm. After adding it, the effective support to bolt line distance is 50 mm. (This information is required because the action and support idealisation are needed to classify and load the local fin plate consistently.)

For the nominal moment model, use an L shaped section made of a 100 mm wide stiffener and the adjoining fin plate portion. The clear fin plate leg below the stiffener is 72.4 mm. The rectangles meet without overlap. (This information is required because the local section idealisation and clear dimension are needed to derive its properties consistently.)

Use a 290 mm effective weld between the stiffener and fin plate, and two 100 mm effective attachment welds to the primary beam separated vertically by 446 mm. All have 8 mm leg length, 5.6 mm effective throat and matching S275 weld metal. The internal side weld is inaccessible and is not counted. For the primary attachment model, the two equal runs share the direct shear equally, and the nominal moment arm equals the stiffener projection. (This information is required because the fixed accessible weld geometry is needed to evaluate force transfer consistently.)

2. Reference Solution

2.1 Fin plate classification

According to Reference: SCI P358 fin plate guidance; BCA SSSS 2019 Section 2.5.1.

Without the added restraint:

t_p/z_p=10/137.4=0.0728<0.15.

With the adopted stiffener restraint:

t_p/z′_p=10/50=0.20>0.15.

Within this handbook model the stiffener changes the plate from a long to a short fin plate. This local classification does not constitute a complete joint check.

2.2 Governing section geometry

According to Reference: BCA SSSS 2019 Section 2.5.1, local L section model; SS EN 1993-1-1, elastic cross section resistance.

The approved revised detail uses a 12 mm stiffener and a 10 mm fin plate. The clear vertical leg remains 72.4 mm, so the overall vertical fin-plate portion is calculated as b_f=72.4+12=84.4 mm. Measure y downwards from the section top. The two non-overlapping rectangles have:

A_fp=84.410=844 mm^(2),  y_fp=42.2 mm.

A_sp=10012=1200 mm^(2),  y_sp=6 mm.

A=2044 mm^(2),  y=(84442.2+12006)/(2044)=20.947554 mm.

I=(10012^(3))/(12)+1200y−6^(2)+(1084.4^(3))/(12)+84442.2−y^(2).

I=1164731.391 mm^(4),  c=84.4−y=63.452446 mm.

W_el=I/c=18355.973034 mm^(3).

2.3 Elastic nominal moment check

For S275 at these thicknesses, use f_y=275 N/mm² and γ_M0=1.0.

M_el,Rd=27518355.97303410^(−6)=5.047893 kNm.

M_Ed=1005010^(−3)=5.000000 kNm,  M_Ed/M_el,Rd=0.990512<1.

The revised fixed 12 mm stiffener satisfies the prescribed first-yield criterion. Its margin is small; use unrounded section properties when determining the result.

Documentation Note: The original opening illustration labels the stiffener 10 mm, while its later local section calculation uses 12 mm. With a consistent 10 mm model, elastic resistance is 4.804603 kNm and the check fails. This approved benchmark variant explicitly specifies a 12 mm stiffener in Section 1 and its new schematic, retaining the 10 mm fin plate and 100 kN action. The revised centroid, inertia, section modulus and resistance are recalculated here. The change is not attributed to the original illustration. This remains a fixed-detail verification task; no thickness selection is required from the solver.

2.4 Supplementary ideal plastic resistance

The plastic neutral axis divides the 2044 mm² area equally and lies in the top 12 mm, where the combined width is 110 mm.

y_pl=(2044/2)/(110)=9.290909 mm.

W_pl=(110y_pl^(2))/(2)+(11012−y_pl^(2))/(2)+72448.2−y_pl.

W_pl=33321.490909 mm^(3),  M_pl=9.163410 kNm.

This ideal plastic result is supplementary. The acceptance criterion remains the elastic first-yield check in Section 2.3.

Documentation Note: The plastic modulus uses the equal-area plastic neutral axis, not the elastic centroid. Moment conversion is 10^(−6) from N mm to kNm. The calculation is updated for the approved 12 mm stiffener and does not replace the elastic criterion.

2.5 Weld resistance

According to Reference: SS EN 1993-1-8, Section 4.5.3.

For a=5.6 mm, f_u=410 N/mm², β_w=0.85 and γ_M2=1.25:

F_w,L,Rd=1.2476 kN/mm,  F_w,T,Rd=1.5280 kN/mm.

The fin plate to stiffener weld has:

q_L=100/290=0.34483 kN/mm<1.2476 kN/mm.

At the primary beam attachment:

q_v=(100)/(2100)=0.5000 kN/mm,

q_L=(100100)/(2446100)=0.11211 kN/mm.

q_r=0.51242 kN/mm<1.2476 kN/mm.

SF=(0.11211)/(1.2476)^(2)+(0.5000)/(1.5280)^(2)=0.1151<1.

The specified accessible welds pass. With the approved 12 mm stiffener, the defined local task also satisfies the elastic nominal moment requirement. The effective weld lengths, 446 mm separation, throat and action idealisation remain the explicitly prescribed values in Section 1.

2.6 Original source illustration for provenance

Documentation Note: This historical source illustration shows the original 10 mm stiffener. It is retained to identify the approved change; it is not the input drawing for the revised task. Use the 12 mm stiffener explicitly prescribed in Section 1 and Figure 1.1.

Figure 2.1 Original source illustration

