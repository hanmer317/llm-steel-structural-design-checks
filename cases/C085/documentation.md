> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN – Design of Steel Buildings Eurocode 3 Worked Examples; Chapter 1 Example 2; printed pages 40–42; PDF pages 56–58

C085 Documentation

0. Case Information

Case ID: C085

Title: Tension member of a steel truss welded and bolted joint alternatives

Source: EUR 27346 EN – Design of Steel Buildings Eurocode 3 Worked Examples

Worked Example: Chapter 1 Example 2

Source pages: Printed pp. 40–42; PDF pp. 56–58

1. Problem Definition

1.1 Problem Description

Consider the member AB of the steel truss, indicated in Figure 1.1, assuming it is submitted to a design tensile axial force of N_Ed=220 kN. The cross section consists of two angles of equal legs, in steel grade S235. Design member AB assuming two distinct possibilities for the joints:

a) welded joints;

b) bolted joints.

Figure 1.1 Steel truss

1.2 Extracted Information from Figure

Figure 1.1:

Member AB is the right-hand end diagonal of the truss, extending from lower-chord node A to upper-chord node B.

Downward loads are shown at the upper-chord nodes, with upward reactions at the two end nodes of the lower chord.

The cross-section symbol indicates a pair of angles.

Two alternative connection details are shown, each connecting an angle through one leg.

The welded detail shows welds along both longitudinal edges and the end edge of the connected leg.

The bolted detail shows two bolt holes in a single line along the member.

The bolt-hole centre-to-centre spacing is 100 mm.

The end distance from the member end to the first hole centre is 50 mm.

The bolt-hole diameter is 18 mm.

1.3 Additional Input Data

Adopt two 50×50×5 mm equal-leg angles for the welded alternative. For the bolted alternative, assess two 50×50×5 mm equal-leg angles initially and two 60×60×6 mm equal-leg angles as the revised candidate. (This information is required to define the sections assessed in the welded and bolted alternatives.)

2. Reference Solution

2.1 Welded Joints

The member is made up by two angles of equal legs, but the joint is made only in one leg of the angle. Thus, according to clause 4.13 of EC3-1-8, the effective area can be considered equal to the gross area. Therefore, the following conditions must be satisfied:

According to Reference: EN 1993-1-8, 4.13,

N_Ed≤N_t,Rd=(Af_y)/(γ_M0)

Where γ_M0=1.00, f_y=235 MPa and A is the gross area of the section. Considering the design axial force, N_Ed=220 kN, then:

220 kN≤(A×235×10^(3))/(1.0)

A≥9.36×10^(−4) m^(2)=9.36 cm^(2)

From a table of commercial profiles, a solution with two angles 50×50×5 mm, with a total area of 2×4.8=9.6 cm^(2), satisfies the above safety requirement.

2.2 Bolted Connections

In this case, the member, made up by angles of equal legs, is connected by 2 bolts only in one leg. According to clause 3.10.3 of EC3-1-8, the following design conditions must be ensured:

According to Reference: EN 1993-1-8, 3.10.3,

N_Ed≤N_t,Rd

N_t,Rd=minN_pl,Rd=(Af_y)/(γ_M0); N_u,Rd=(β_2A_netf_u)/(γ_M2)

Where γ_M0=1.00, γ_M2=1.25, f_y=235 MPa, f_u=360 MPa, A is the gross area of the cross section, A_net is the net area of the bolted section, and β_2 is a factor obtained from Table 2.2 (source Table 1.18; Table 3.8 of EC3-1-8). A first check based on the plastic design of the gross cross section leads to:

220 kN≤(A×235×10^(3))/(1.00)

A≥9.36×10^(−4) m^(2)=9.36 cm^(2)

Hence, the section obtained in the previous design, two angles 50×50×5 mm A=9.6 cm^(2), also satisfies this safety requirement.

The second condition, reproduced above, requires the evaluation of the net area A_net (see Figure 2.2) and the factor β_2, both evaluated according to clause 3.10.3 of EC3-1-8.

Figure 2.2 Net area in the bolted connection

For d_0=18 mm, 2.5d_0=45 mm and 5d_0=90 mm. As p_1=100 mm>90 mm, in accordance with the following table (Table 3.8 of EC3-1-8), β_2=0.70 is obtained.

According to Reference: EN 1993-1-8, Table 3.8,

Table 2.2 Reduction factors β_2 and β_3

Distance p_1 | Factor | ≤2.5d_0 | ≥5.0d_0

2 bolts | β_2 | 0.4 | 0.7

3 bolts or more | β_3 | 0.5 | 0.7

The net area of the bolted section made up of two angles is given by:

A_net=A−2td_0=9.6−2×0.5×1.8=7.8 cm^(2)

Thus, the design ultimate resistance in accordance with clause 3.10.3(1) of EC3-1-8 is given by:

According to Reference: EN 1993-1-8, 3.10.3(1),

N_u,Rd=(0.7×7.8×10^(−4)×360×10^(3))/(1.25)=157.2 kN

Documentation Note: The source prints “157.2 kNs”. The unit has been corrected to kN, because this quantity is a force. The numerical resistance and subsequent conclusion are unchanged.

However, N_Ed=220 kN>N_u,Rd=157.2 kN; therefore, the chosen cross section is not appropriate. By adopting a cross section with enhanced resistance, for example, two angles 60×60×6 mm (A=13.82 cm^(2) and A_net=11.66 cm^(2)), then:

N_pl,Rd=(13.82×10^(−4)×235×10^(3))/(1.00)=324.8 kN>N_Ed=220 kN

N_u,Rd=(0.7×11.66×10^(−4)×360×10^(3))/(1.25)=235.1 kN>N_Ed=220 kN

As N_pl,Rd=324.8 kN>N_u,Rd=235.1 kN, failure is non-ductile; however, since this is not a design condition, the section defined by two angles 60×60×6 mm can be accepted.

