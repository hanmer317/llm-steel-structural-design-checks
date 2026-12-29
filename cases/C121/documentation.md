> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8; Section 5.4.2 Example 3; printed pages 612-626; PDF pages 637-651

C121 Documentation

0. Case Information

Case ID: C121

Selection identifier: NC13

Title: Bracing gusset and welded tab tension checks

Source: BCA SSSS Design Guide for Buildable Steel Connections 2019

Worked Example: Section 5.4.2 Example 3

Source pages: Printed pp. 612-626; PDF pp. 637-651

Review status: INPUT COMPLETE FOR THE PRESCRIBED SOURCE MODEL — force-to-weld-centroid eccentricity is an explicit upstream input. The developed local component checks pass.

1. Problem Definition

1.1 Problem Description

Verify the fixed bracing attachment in tension: bolt shear and bearing, tab plate gross and net tension and block tearing, gusset plate tension, and the tab to brace weld. The brace action is tensile; compression buckling is outside this task. The eccentric gusset to column C-shaped weld is included. Overall column member resistance is outside this component verification.

Figure 1.1

1.2 Extracted Information from Figure

An S355 UC 152 x 152 x 30 brace connects to an S355 UC 356 x 368 x 129 column through an S355 16 mm gusset plate. The brace tensile action is 200 kN. Six M20 class 8.8 bolts form three rows and two columns, with 55 mm longitudinal pitch and 55 mm transverse gauge. The gusset loaded end distance is 40 mm and transverse edge distance is 71 mm.

1.3 Additional Information

A separate S355 tab welded to the brace is 12.5 mm thick and 125 mm wide. Its bolt layout has 36 mm loaded end distance and 35 mm transverse edge distance on each side of the two-column group. Use 22 mm normal holes and one threaded shear plane. (This information is required because the fixed tab and hole geometry define bolt bearing and tab tension consistently.)

The bolt group is concentric with the axial tensile action. For the plate tension check, use a 30 degree load spread from the first bolt row to the last row over the two longitudinal pitches; the full resulting width is contained within the gusset plate. (This information is required because the load path and available plate width define the gross and perforated tension sections consistently.)

The tab to brace weld has matching S355 consumables, 6 mm legs and 4.2 mm effective throat, with two 190 mm effective longitudinal lines and a 125 mm effective transverse end line. (This information is required because the selected weld size and effective lengths define the tab attachment check consistently.)

The supporting attachment uses one C-shaped weld group transferring the 200 kN force at 47 degrees to the horizontal. The weld-line model has width b = 169.1 mm, height d = 444.3 mm and cope interruption n = 8 mm at each inside corner. Use the vertical segment x = 0, n ≤ y ≤ d − n, and horizontal returns n ≤ x ≤ b at y = 0 and y = d. The prescribed perpendicular distance from the applied force line to the centroid of the credited weld group is 159.63 mm. Retain this as an independently supplied upstream geometric parameter. The welds have 4.2 mm effective throat and matching S355 consumables. (This information is required because the fixed weld paths, force direction, centroidal eccentricity, load sharing and throat determine the supporting weld actions consistently.)

2. Reference Solution

2.1 Reference data

According to Reference: BCA SSSS Design Guide for Buildable Steel Connections 2019; SS EN 1993-1-8 Table 3.4 and Section 3.8; SCI P358 fin plate procedures.

Use plate f_y=355, f_u=490 N/mm², γ_M0=1.0, γ_M2=1.25, bolt A_s=245 mm² and f_ub=800 N/mm². Use the retained conservative S355 weld basis f_u=470 N/mm² and β_w=0.9. The 12.5 mm part is the separately specified welded tab, not an assumed standard UC web thickness.

2.2 Bolt group resistance

F_v,Rd=0.6800245/1.25×10^(−3)=94.08 kN.

k_1=min2.835/22−1.7,1.455/22−1.7,2.5=1.800000.

α_b,tab=min36/66,55/66−0.25,800/490,1=0.545455.

α_b,gusset=min40/66,55/66−0.25,800/490,1=0.583333.

F_b,Rd,tab=96.22 kN,  F_b,Rd,gusset=131.71 kN.

N_Rd,bolts=6min94.08,F_b,Rd,tab,F_b,Rd,gusset=564.48 kN>200 kN.

2.3 Tab tension and block tearing

According to Reference: SS EN 1993-1-1 Section 6.2.3; SS EN 1993-1-8 Section 3.10.2.

A_g=12512.5=1562.5, A_net=125−22212.5=1012.5 mm^(2).

A_nt=55−2212.5=412.5, A_nv=236+255−2.52212.5=2275 mm^(2).

N_pl,Rd=554.69 kN,  N_u,Rd=0.91012.5490/1.25×10^(−3)=357.21 kN.

The conservative eccentric block tearing expression retained from the worked example is used even for the defined concentric bolt group:

V_block,Rd=0.5f_uA_nt/γ_M2+f_yA_nv/sqrt(3)γ_M0=547.13 kN.

The tab tension resistance is 357.21 kN, exceeding 200 kN.

2.4 Gusset tension

b_eff=55+2255tan30^(∘)=182.017059 mm.

A_g=b_eff16=2912.2729, A_net=b_eff−22216=2208.2729 mm^(2).

A_nt=55−2216=528, A_nv=240+255−2.52216=3040 mm^(2).

N_pl,Rd=1033.86 kN, N_u,Rd=779.08 kN, V_block,Rd=726.56 kN.

The controlling developed gusset tension resistance is 726.56 kN, exceeding 200 kN.

2.5 Tab attachment weld

According to Reference: SS EN 1993-1-8 Section 4.5 directional weld method.

q_L,Rd=(4.2470)/(sqrt(3)0.91.25)10^(−3)=1.013057 kN/mm.

q_T,Rd=sqrt(1.5)q_L,Rd=1.240737 kN/mm.

N_w,Rd=2190q_L,Rd+125q_T,Rd=540.05 kN>200 kN.

2.6 Supporting C shaped weld verification

According to Reference: BCA supporting weld worked-example calculation; SS EN 1993-1-8 Section 4.5, simplified method.

L=d−2n+2b−n,  x_c=b^(2)−n^(2)/L,  y_c=d/2.

L=750.5000 mm, x_c=38.015736 mm, y_c=222.15 mm.

J=(d−2n^(3))/(12)+d−2nx_c^(2)+2(b−x_c^(3)−n−x_c^(3))/(3)+b−nd/2^(2).

J=24586708.837 mm^(3), F=200/1=200 kN, M=Fe=31926 kN mm.

F_x=200cos47^(∘)=136.399672 kN, F_y=200sin47^(∘)=146.270740 kN.

For an envelope covering both moment signs, combine each direct component with the magnitude of its moment-induced component. Evaluate all segment endpoints; the norm of a linearly varying force vector cannot have an interior maximum greater than both endpoint values.

q_x≤F_x/L+M y−y_c/J,  q_y≤F_y/L+M x−x_c/J.

q_x,*=0.470208, q_y,*=0.365111, q_Ed,max≤0.595317 kN/mm.

The governing endpoint of this conservative envelope is x = 169.1, y = 444.3 mm.

q_w,Rd=(4.2470)/(sqrt(3)0.91.25)10^(−3)=1.013057 kN/mm,  q_Ed,max/q_w,Rd≤0.587644<1.

The supporting weld passes for the stated analytical geometry and prescribed eccentricity. No directional enhancement is needed to reach this result.

Documentation Note: The source-prescribed force-to-weld-centroid arm is supplied in Section 1 as upstream geometry. The earlier gross-centroid translation is withdrawn. All weld-group properties and endpoint forces use the same credited paths; none of the calculated results is used as an input.

2.7 Compression branch applicability

The specified force is tensile. Compression-only Whitmore-strip buckling would require a separate compressive action and its restraint conditions. The original compression branch is retained as conditional scope, not as a passed compression load case under the specified tension action.

Documentation Note: The 12.5 mm part is the separate welded tab, not the standard UC 152×152×30 web. Its section areas and attachment weld remain separate from the supporting gusset weld.

2.8 Verification conclusion

The developed local plate, bolt and weld checks pass for the explicitly prescribed worked-example model. The model is fully stated in Section 1; overall member design and joint stiffness remain outside the developed component scope.

