> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 4; printed pages 131–133; PDF pages 139–141

C103 Documentation

0. Case Information

Case ID: C103

Title: Fatigue strength of a welded hollow section joint

Source: Design Manual for Structural Stainless Steel 3rd Edition

Worked Example: Design Example 4

Source pages: Printed pp. 131–133; PDF pp. 139–141

1. Problem Definition

1.1 Problem Description

This example considers the fatigue strength of the chord of a welded hollow section joint. Fatigue may be a problem in stainless steel structures, which are subjected to repeated fluctuations of stresses. Fatigue of welded hollow section joints may be a problem e.g. in oil platforms, masts, chimneys, bridges, cranes and transport equipment.

EN 1993-1-9:2005 is applicable to stainless steels for estimating the fatigue strength of steel structures also. Therefore the section and clause references in this example are to EN 1993-1-9:2005.

According to Reference: Design Manual for Structural Stainless Steel, Section 8,

The example shows the following design tasks for fatigue assessment:

determination of the fatigue strength curve;

determination of secondary bending moments in the joint;

determination of the partial safety factor for fatigue strength;

fatigue assessment for variable amplitude loading.

The chords of the joint are RHS 50 × 50 × 4 and braces RHS 30 × 30 × 2. The material is grade 1.4301 stainless steel with 0.2% proof stress of 220 N/mm².

Figure 1.1

1.2 Extracted Information from Figure

Two inclined 30 × 30 × 2 mm hollow-section braces are welded to the same face of a 50 × 50 × 4 mm hollow-section chord. The clear gap between the adjacent brace toes is 11 mm.

1.3 Additional Input Data

The chord’s nominal fatigue stress spectrum over the design life is Δσ_1=100 N/mm^(2) for n_1=10×10^(3) cycles; Δσ_2=70 N/mm^(2) for n_2=100×10^(3) cycles; and Δσ_3=40 N/mm^(2) for n_3=1000×10^(3) cycles. (This information is required because the stress ranges and cycle counts are needed to calculate cumulative fatigue damage consistently.)

The structure is damage-tolerant, with a low consequence of failure. (This information is required because the assessment approach and consequence class are needed to select the fatigue-strength partial factor consistently.)

2. Reference Solution

2.1 Structural analysis and detail category

The detail category of the joint depends on the dimensions of chord and braces. In this example,

b_0=50 mm, b_i=30 mm, t_0=4 mm, t_i=2 mm.

According to Reference: EN 1993-1-9:2005, Table 8.7,

Because t_0/t_i=2, the detail category is 71.

0.5b_0−b_i=10 mm,  g=11 mm.

1.1b_0−b_i=22 mm,  2t_0=8 mm.

The joint also satisfies the conditions

0.5b_0−b_i≤g≤1.1b_0−b_i,  g≥2t_0.

2.2 Effect of secondary bending moments in the joint

According to Reference: EN 1993-1-9:2005, Clause 4(2) and Table 4.1,

The effects of secondary bending moments are taken into account by multiplying the stress ranges due to axial member forces by coefficient

k_1.0=1.5.

2.3 Partial safety factors

According to Reference: EN 1993-1-9:2005, Clause 3(7) and Table 3.1,

When it is assumed that the structure is damage tolerant and the consequence of failure is low, the safety factor for fatigue strength is

γ_Mf=1.0.

Partial safety factor for loading is

γ_Ff=1.0.

2.4 Fatigue assessment

Reference stress range corresponding to 2×10^(6) stress fluctuations for detail category 71 is

Δσ_C=71 N/mm^(2).

According to Reference: EN 1993-1-9:2005, Figure 7.1,

The fatigue strength curve for lattice girders has a constant slope m=5.

The number of stress fluctuations corresponding to nominal stress range Δσ_i is

N_i=2×10^(6)(Δσ_C)/(γ_Mfγ_Ffk_1.0Δσ_i)^(m).

For Δσ_1=100 N/mm^(2), N_1=47.5×10^(3).

For Δσ_2=70 N/mm^(2), N_2=283×10^(3).

For Δσ_3=40 N/mm^(2), N_3=4640×10^(3).

2.5 Palmgren Miner rule of cumulative damage

According to Reference: EN 1993-1-9:2005, A.5(1),

Partial damage because of n_i cycles of stress range Δσ_i is

D_d,i=(n_Ei)/(N_Ri).

Therefore, for Δσ_1=100 N/mm^(2), D_d,1=0.21.

For Δσ_2=70 N/mm^(2), D_d,2=0.35.

For Δσ_3=40 N/mm^(2), D_d,3=0.22.

The cumulative damage during the design life is

D_d=i​(n_Ei)/(N_Ri)=i​D_d,i=0.78.

Documentation Note: The source uses NEi in the denominator of the partial-damage expression, but NRi in the cumulative-damage expression. The denominator represents the allowable number of cycles calculated from the fatigue-strength curve, rather than the applied cycles nEi. The notation is aligned to NRi in both expressions. The source damage values and the cumulative result 0.78 are unchanged.

According to Reference: EN 1993-1-9:2005, Clause 8(4),

Because the cumulative damage is less than unity, the calculated design life of the chord is more than the required design life.

The procedure described above shall also be repeated for the brace.

