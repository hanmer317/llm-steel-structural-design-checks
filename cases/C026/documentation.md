> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Simple Joints to Eurocode 3; Column splices - Example 2; printed pages 213-216; PDF pages 223–226

C026 Documentation

0. Case Information

Case ID: C026

Title: Column splice - Bearing splice (Net tension developed)

Source: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3

Worked Example: Column splices - Example 2

Source pages: Printed pp. 213-216

1. Problem Definition

1.1 Problem Description

Check the column splice for the following design forces.

Design information given with the problem:

N_Ed,G = 760 kN (permanent actions).

N_Ed = 1630 kN (total actions).

M_y,Ed = 110 kNm (about the major axis of the column).

V_Ed = 60 kN.

Note: Net tension is developed in the flange cover plates.

Figure 1.1

1.2 Extracted Information from Figure

Figure 1.1:

The upper member is labelled 254 × 253 × 73 UKC in S355 steel, and the lower member is labelled 305 × 305 × 118 UKC in S355 steel.

In the left-hand view, two bolt rows are shown above and two below the splice level, with two bolts in each row. The vertical dimension chain is 40–160–50–25–50–160–40 mm, with an overall dimension of 525 mm.

The left-hand view shows an overall transverse width of 250 mm, with 150 mm between the two bolt lines and 50 mm from each bolt line to the corresponding outer edge.

In the right-hand view, a 25 mm plate is labelled at the splice level, with 50 mm vertical dimensions immediately above and below it. The transverse dimension chain is 35–80–35 mm over an overall width of 150 mm.

Additional Information:

Splice details inherited from Example 1: flange cover plates 2/250 × 12 × 525 mm; flange packs 2/250 × 30 × 240 mm; cleats 4/90 × 90 × 8 angles × 150 mm long; web packs 2/85 × 2 × 150 mm; division plate 265 × 25 × 310 mm; M20 grade 8.8 bolts; fittings in S275 steel. (This information is required because these splice details are inherited from the preceding worked example rather than repeated in Example 2, and are necessary to reproduce the recommended detailing, flange-cover-plate, plate-resistance, bolt-group, and minimum-resistance verifications consistently with the reference solution.)

As for the bearing splice in Example 1, shear is taken as resisted by friction across the bearing surfaces; no separate shear-resistance check is included. (This information is required because the splice details are inherited from the preceding worked example and are necessary to reproduce the plate and bolt verifications consistently with the reference solution.)

2. Reference Solution

2.1 Check 1: Recommended Detailing Practice

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Column Splices - Worked Example 1, Check 1,

2.2 Check 2: Flange Cover Plates

Presence of net tension

Basic requirement for no net tension:

M_Ed≤(N_Ed,Gh)/(2)

(N_Ed,Gh)/(2)=(760×254.1)/(2)×10^(-3)=96.6 kNm

M_Ed=110kNm>96.6kNm

Net tension does occur and the flange cover plates and their fastenings must be checked for a tensile force N_Ed.

N_Ed=(M_Ed)/(h)-(N_Ed,G)/(2)

N_Ed=(110×10^(6))/(254.1)-(760×10^(3))/(2)×10^(-3)=52.9 kN

Check for the suitability of ordinary bolts

It is sufficiently accurate to base the following calculation on the gross area of the flange.

(N_Ed)/(t_f,ucb_f,ucf_y,uc)=(52.9×10^(3))/(14.2×254.6×355)=0.04<0.1∴O.K.

There is no significant net tension in the column flange and the use of ordinary bolts in clearance holes is satisfactory.

2.3 Check 3: Plate Resistance

Basic requirement:

N_Ed≤N_t,Rd

N_t,Rd=minN_pl,Rd,N_u,Rd,N_bt,Rd

Tension resistance of the gross area

Gross area:

A_fp=250×12=3000 mm^(2)

Therefore,

N_pl,Rd=(A_fpf_y,fp)/(γ_M0)

N_pl,Rd=3000×275/1.0×10^(-3)=825kN

Tension resistance of the net area

Net area:

A_fp,net=12250-2×22=2472 mm^(2)

Therefore,

N_u,Rd=(0.9A_fp,netf_u,fp)/(γ_M2)

N_u,Rd=0.9×2472×410/1.1×10^(-3)=829kN

Block tearing resistance

For a concentrically loaded bolt group:

N_bt,Rd=(f_u,fpA_fp,nt)/(γ_M2)+(f_y,fpA_fp,nv)/(sqrt(3) γ_M0)

p_2=150 mm

2e_2=2×50=100 mm

p_2>2e_2

therefore:

A_fp,nt=t_p2e_2-d_0=122×50-22=936 mm^(2)

A_fp,nv=2t_pe_1+n_1-1p_1-n_1-0.5d_0

A_fp,nv=2×1240+2-1×160-2-0.5×22=4008 mm^(2)

N_bt,Rd=410×936/1.1+275×4008/sqrt(3)×1.0×10^(-3)=985kN

N_t,Rd=min825,829,985=825kN

F_Ed=52.9kN<825kN∴O.K.

2.4 Check 4: Bolt Group

Figure 2.4

Shear and bearing resistance of the bolt group.

Basic requirement:

N_Ed≤F_Rd,fp

The design resistance of the bolt group, F_Rd,fp:

F_Rd,fp=∑F_b,Rd if F_b,Rd≤F_v,Rd

F_Rd,fp=nF_v,Rd if F_v,Rd<F_b,Rd

The shear resistance of a single bolt, F_v,Rd, is:

F_v,Rd=(α_vf_ubA)/(γ_M2)

Joint length, L_j=160 mm

15d=15×20=300 mm

L_j<15d

Therefore there is no long joint effect.

Total thickness of flange pack, t_pa=30 mm

(d)/(3)=6.7 mm

t_pa>(d)/(3)

Therefore F_v,Rd must be multiplied by a reduction factor β_p.

β_p=(9d)/(8d+3t_pa)=(9×20)/(8×20+3×30)=0.72

F_v,Rd=0.72×0.6×800×245/1.25×10^(-3)=67.7kN

Bearing resistance:

F_b,Rd=(k_1α_bf_udt_fp)/(γ_M2)

k_1=min2.8(e_2)/(d_0)-1.7,1.4(p_2)/(d_0)-1.7,2.5

k_1=min2.8(50)/(22)-1.7,1.4(150)/(22)-1.7,2.5=min4.66,7.85,2.5=2.5

α_b=min(e_1)/(3d_0),(p_1)/(3d_0)-(1)/(4),(f_ub)/(f_u,fp),1.0

α_b=min(40)/(3×22), (160)/(3×22)-(1)/(4), (800)/(410), 1.0=min0.61,2.17,1.95,1.0=0.61

Documentation Note: The source substitutes 150 mm in the (p_1)/(3d_0) − (1)/(4) term, whereas the defined value is 160 mm. The substitution has been corrected to 160 mm. This changes the corresponding intermediate candidate value from 2.02 to 2.17 but does not affect the governing value α_b = 0.61, the subsequent resistance calculation, or the adequacy conclusion.

F_b,Rd,end=(2.5×0.61×410×20×12)/(1.25)×10^(-3)=120 kN

67.7kN<120kN

F_Rd,fp=nF_v,Rd=4×67.7=271kN

N_Ed=52.9kN<271kN∴O.K.

2.5 Check 5: Minimum Resistance

Cover plates

Basic requirement:

0.25N_Ed≤N_c,Rd

0.25N_Ed=0.25×1630=408kN

According to Reference: SCI P358 - Joints in Steel Construction: Simple Joints to Eurocode 3, Column Splices - Worked Example 1, Check 5,

The inherited compression resistance is 1650 kN.

408kN<1650kN∴O.K.

Bolt group

Basic requirement:

0.25N_Ed≤2F_Rd,fp

From Check 4, F_Rd,fp = 271 kN.

2×271=542kN

408kN<542kN∴O.K.

2.6 Check 6: Tying Resistance

If it is necessary to comply with structural integrity requirements, Checks 3, 4 and 5 should be carried out with:

N_Ed=N_Ed,u/2

According to Reference: BS EN 1991-1-7, Clause A.6,

Based on the conservative assumption that the tying force is resisted by the flange cover plates. The tying force is obtained from EN 1991-1-7, Clause A.6.

