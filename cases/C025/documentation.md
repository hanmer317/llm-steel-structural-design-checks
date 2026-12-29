> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Column splices - Example 1; printed pages 209-212; PDF pages 219–222

C025 Documentation

0. Case Information

Case ID: C025

Title: Column splice - Bearing splice (No net tension)

Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3

Worked Example: Column splices - Example 1

Source pages: Printed pp. 209-212

1. Problem Definition

1.1 Problem Description

Check the column splice for the following design forces.

Design information given with the problem:

N_Ed,G = 825 kN (permanent actions).

N_Ed = 1767 kN (total actions).

M_y,Ed = 15 kNm about the major axis of the column.

V_Ed=8 kN.

Splice details given with the problem:

Flange cover plates: 2/250 × 12 × 525 mm

Flange packs: 2/250 × 30 × 240 mm

Cleats: 4/90 × 90 × 8 angles × 150 mm long

Web packs: 2/85 × 2 × 150 mm

Division plate: 265 × 25 × 310 mm

Bolts: M20, grade 8.8

Fittings material: S275 steel

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The upper member is labelled 254 × 253 × 73 UKC in S355 steel, and the lower member is labelled 305 × 305 × 118 UKC in S355 steel.

In the left-hand view, two bolt rows are shown above and two below the splice level, with two bolts in each row. The vertical dimension chain is 40–160–50–25–50–160–40 mm, with an overall dimension of 525 mm.

The left-hand view shows an overall transverse width of 250 mm, with 150 mm between the two bolt lines and 50 mm from each bolt line to the corresponding outer edge.

In the right-hand view, a 25 mm plate is labelled at the splice level, with 50 mm vertical dimensions immediately above and below it. The transverse dimension chain is 35–80–35 mm over an overall width of 150 mm.

Additional Information:

Shear is assumed to be resisted by friction across the bearing surfaces; no separate shear-resistance check is required. (This information is required because the assumed shear-transfer mechanism defines the scope of the splice verification and is necessary to reproduce the omission of a separate shear-resistance check consistently with the reference solution.)

2. Reference Solution

2.1 Check 1: Recommended Detailing Practice

External flange cover plates

Height,

h_fp≥2b_uc+t_dp

Therefore, acceptable.

and

Width,

b_fp≥b_uc=254.6 mm

Say 250 mm. Therefore, acceptable.

Maximum vertical bolt spacing, p_1=14t, i.e. minimum thickness is p_1/14.

Thickness,

t_fp≥(t_f,uc)/(2), 10 mm, (p_1)/(14)

t_fp≥(14.2)/(2), 10 mm, (160)/(14)

t_fp≥7.1 mm, 10 mm, 11.4 mm

Say 12 mm. Therefore, acceptable.

Packs,

t_pa=(h_lc-h_uc)/(2)=(314.5-254.1)/(2)=30.2 mm

Say 30 mm.

Division plate

Thickness,

t_dp≥(h_lc-2t_f,lc-h_uc-2t_f,uc)/(2)

t_dp≥(314.5-2×18.7-254.1-2×14.2)/(2)=25.7 mm

Say 25 mm.

Web cleats

Use 90 × 90 × 8 angles to accommodate M20 bolts.

Length,

Length≥0.5h_uc=0.5×254.1=127 mm

Say 150 mm. Therefore, acceptable.

Packs,

t_p=(t_w,lc-t_w,uc)/(2)=(12.0-8.6)/(2)=1.7 mm

Say 2 mm. Therefore, acceptable.

2.2 Check 2: Flange Cover Plates - Presence of Net Tension

Basic requirement for no net tension:

M_Ed≤(N_Ed,Gh)/(2)

(N_Ed,Gh)/(2)=(825×254.1)/(2)×10^(-3)=105 kNm

M_Ed=15 kNm≤105 kNm

Tension does not occur. O.K.

2.3 Check 5: Minimum Resistance

Cover plates

Basic requirement:

0.25N_Ed≤N_Rd

0.25N_Ed=0.25×1767=442 kN

Documentation Note: The source includes a factor of 10^(−3) in this line. This has been omitted because N_Ed is already expressed in kN. This correction does not affect the stated result of 442 kN or the subsequent verification.

N_Rd=(2A_fpf_y,fp)/(γ_M0)=(2×250×12×275)/(1.0)×10^(-3)=1650 kN

1650kN>442kN∴O.K.

Bolt group

Basic requirement:

0.25N_Ed≤2F_Rd,fp

F_Rd,fp=nF_b,RdifF_b,Rd≤F_v,Rd

F_Rd,fp=nF_v,RdifF_v,Rd<F_b,Rd

Shear resistance of one bolt

F_v,Rd=β_p(α_vf_ubA)/(γ_M2)

β_p=(9d)/(8d+3t_pa)=(9×20)/(8×20+3×30)=0.72

F_v,Rd=0.72(0.6×800×245)/(1.25)×10^(-3)=68 kN

Bearing resistance of one bolt

F_b,Rd=(k_1α_bf_udt_fp)/(γ_M2)

α_d=min(e_1)/(3d_0),(p_1)/(3d_0)-(1)/(4),(f_ub)/(f_u,p),1.0

α_d=min(40)/(3×22),(160)/(3×22)-(1)/(4),(800)/(410),1.0=min0.61,2.17,1.95,1.0=0.61

k_1=min2.8(e_2)/(d_0)-1.7, 1.4(p_1)/(d_0)-1.7, 2.5

k_1=min2.8(50)/(22)-1.7,1.4(150)/(22)-1.7,2.5=min4.66,7.85,2.5=2.5

Documentation Note: The source substitutes 160 mm in the (1.4p_1)/(d_0) − 1.7 term, whereas the defined value is 150 mm. The substitution has therefore been corrected to 150 mm. This changes the corresponding intermediate candidate value from 8.48 to 7.85 but does not affect the governing value k_1 = 2.5, the subsequent resistance calculation, or the adequacy conclusion.

F_b,Rd=2.5×0.61×410×20×12/1.25×10^(-3)=120kN

As the column flange is thicker, with no reduced edge or end distances, and of higher grade, it is not necessary to check bearing in the flange.

F_Rd,fp=nF_v,Rd=4×68=272kN

2F_Rd,fp=2×272=544kN

442kN<544kN∴O.K.

