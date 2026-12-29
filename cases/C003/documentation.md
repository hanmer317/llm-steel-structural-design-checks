> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Stability of Steel Beams and Columns - In accordance with Eurocodes and the UK National Annexes; Example 3; printed pages 91–92; PDF pages 107–108

C003 Documentation

0. Case Information

Case ID: C003

Title: Restraint forces acting on a bracing system

Source: SCI P360

Worked Example: Example 3

Source pages: Printed pp. 91–92; PDF pp. 107–108

1. Problem Definition

1.1 Problem Description

A portal-frame building, 9 m wide, 5 m high and 15 m long, is braced in one of the end bays by cross-bracing, as shown in Figure 1.1. The bracing system provides lateral restraint to six roof beams. The roof beams are all 356 × 171 × 51 UKB sections and the bracing members are CHS 114 × 5.0 sections.

The design value of the wind pressure acting on the gable ends is 0.8 kN/m². The maximum design beam moment coexisting with this wind load is 260 kNm. Determine the forces acting on the bracing system.

Figure 1.1

1.2 Extracted Information from Figure

The roof and end-wall bracing occupy an end bay 3 m long, across the 9 m building width. The roof restraint layout has a marked 1.5 m spacing. The roof beams are 356 × 171 × 51 UKB and the diagonal bracing is CHS 114 × 5.0; purlins run longitudinally between the roof frames.

1.3 Additional Input Data

Assume that all six beams are equally loaded by the stated coexisting design moment. (This information is required because the equal-loading assumption is needed to establish the total compression-flange force consistently.)

The bracing analysis gives a maximum displacement of 0.406 mm under the initial total design line load of 7.92 kN/m, and 0.422 mm under the revised total design line load of 8.07 kN/m. These are supplied software-analysis responses for the bracing arrangement. (This information is required because the externally supplied displacement responses are needed to include bracing flexibility in the stabilizing-force iteration consistently.)

For gable-wind transfer, use the tributary model in which the roof bracing receives one-half of the wind action over the 5 m wall height. (This information is required because the wind-load allocation assumption is needed to establish the external line load carried by the roof bracing consistently.)

2. Reference Solution

2.1 Imperfection for analysis of the bracing system

According to Reference: BS EN 1993-1-1, 5.3.3(1),

Before calculating bracing forces, determine the imperfection of the restrained members:

e_0=α_mL/500,  α_m=sqrt(0.51+1/m).

There are six beams to restrain:

m=6, α_m=sqrt(0.51+1/6)=0.764.

e_0=0.7649000/500=13.7 mm.

2.2 Force in the compression flanges

According to Reference: BS EN 1993-1-1, 5.3.3(3),

The compression-flange force may be taken as M_Ed/h, where h is the overall beam height. The section-table depth is approximately 0.358 m. For equally loaded beams:

∑N_Ed=mM_Ed/h=6260/0.358≈4360 kN.

2.3 Equivalent stabilizing force and iteration

According to Reference: BS EN 1993-1-1, 5.3.3(2),

Initially neglect bracing deflection, δ_q=0:

q_d=(8∑N_Ede_0+δ_q)/(L^(2))≈5.92 kN/m.

This stabilizing force acts together with the external actions in the load combination. The gable wind line load follows the half-height tributary assumption in Section 1.3:

q_w=0.85/2=2.0 kN/m.

The initial total design line load is therefore 5.92+2.0=7.92 kN/m. Its supplied software response is δ_q=0.406 mm. Explicitly allowing for flexibility gives:

q_d=(8436013.7+0.406)/(9^(2))×10^(−3)≈6.07 kN/m.

The software response to the enhanced load is 0.422 mm, sufficiently close to 0.406 mm to avoid further iteration. The bracing should therefore resist:

q_total=6.07+2.0=8.07 kN/m.

The total force required specifically to stabilize the beams is:

F_stab=6.079.0=54.63≈54.6 kN.

100F_stab/∑N_Ed=10054.6/4360=1.25%.

Thus the stabilizing force is 1.25% of the sum of the beam compression-flange forces; external wind is additional.

Documentation Note: The original final multiplication states 6.07 × 9.0 = 56.4 kN, but the correct product is 54.63 kN. The following source percentage already uses 54.6 kN and remains 1.25%. The source stabilizing line loads 5.92 and 6.07 kN/m use unreported intermediate precision; substituting the displayed rounded 4360 kN and 13.7 mm gives approximately 5.90 and 6.07 kN/m. Their reported design line loads and associated supplied software responses are retained, with no change to the final design requirement.

