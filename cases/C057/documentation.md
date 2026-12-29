> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples for Students - In accordance with Eurocodes and the UK National Annexes; Example 12; printed pages 93–96; PDF pages 99–102

C057 Documentation

0. Case Information

Case ID: C057 Title: Frame stability Source: SCI P387 - Steel Building Design: Worked Examples for Students Worked Example: Example 12 Source pages: Printed pp. 93-96

1. Problem Definition

1.1 Problem Description

Assess the building for susceptibility to sway instability (second-order effects). Beam-and-column type plane frames are checked using first-order analysis and the following approximate stability measure:

α_cr=(H_Ed)/(V_Ed)(h)/(δ_H,Ed)

If α_cr≥10, second-order effects may be ignored.

Braced bays are provided at each end gable of the 48 m long building, with unbraced bays at 6 m spacing (8 bays in total). Each braced bay attracts one half of the total wind loading on the windward face of the building, transferred to the bracing through the roof wind girder and floor diaphragm action.

The bracing must also carry the equivalent horizontal forces that arise from frame imperfections such as a lack of verticality. The equivalent imperfection forces are based on 1/200 (0.5%) of the total factored permanent and variable load acting on each roof and floor level. These imperfection forces are also distributed to the end bracing via wind girder and floor diaphragm action such that each braced bay receives one half of the total equivalent horizontal force calculated for the whole building.

The susceptibility-to-second-order-effects check is carried out at ULS using BS EN 1990 Equation 6.10b, for one load combination with wind as the leading action.

Figure 1.1.1

Figure 1.1.2

1.2 Extracted Information from Figure

Figure 1.1.1:

The braced frame is 14 m wide overall, comprising an 8 m bay and a 6 m braced bay.

The vertical geometry consists of a 5.0 m first storey and three 4.5 m upper storeys.

The bracing is located within the 6 m bay.

Figure 1.1.2:

The computer-analysis lateral deflections are 0 mm at ground level, 10.2 mm at the first floor, 20.9 mm at the second floor, 31.1 mm at the third floor and 40.0 mm at roof level.

The corresponding storey sways are 10.2 mm, 10.7 mm, 10.2 mm and 8.9 mm from the first to the fourth storey, respectively.

Additional Information:

Characteristic actions: wind force on the windward face Fw = 925 kN; roof gk = 0.90 kN/m² and qk = 0.60 kN/m² (snow loading for H ≤ 1000 m a.s.l.); floor gk = 3.70 kN/m² and qk = 3.30 kN/m² (office imposed load). (This information is required to reproduce the ULS action combination, wind actions and equivalent imperfection-force calculations consistently with the reference solution.)

Imperfection-force reduction factors: α_h=α_m=1.0. (This information is required to reproduce the equivalent horizontal imperfection forces and frame-stability assessment consistently with the reference solution.)

2. Reference Solution

2.1 Ultimate Limit State (ULS)

The check for susceptibility to second-order effects is a ULS check. In this example, the frame will be checked using Equation 6.10b, and only under one load combination with wind as the leading action. In practice, Equation 6.10a would need to be considered, and additional load combinations.

According to Reference: BS EN 1990, Eq. 6.10b.

Design value of actions is:

ξγ_GG_k+γ_QQ_k+ψ_0γ_QQ_k

2.1.1 Partial factors for actions

According to Reference: BS EN 1990, NA.2.2.3.2; Table NA.A1.2(B).

Partial factor for permanent action:

γ_G=1.35,  γ_Q=1.50,  ξ=0.925

2.1.2 ψ_0 factors

According to Reference: BS EN 1990, NA.2.2.2; Table NA.A1.1.

For imposed floor loads (office areas) and snow loads on roofs (H≤1000 m a.s.l), the accompanying-action factors are:

ψ_0,floor=0.70,  ψ_0,roof=0.50

2.2 Design Value of Wind Load, as the Leading Action

Total wind load on windward face of building:

F_w,Ed=1.50925=1388 kN

Total wind load resisted by braced bay:

F_w,Ed,bay=0.501388=694 kN

Distribution:

At roof level:

H_w,roof=(694)/(8)=86.8 kN

At floor levels:

H_w,floor=(694)/(4)=173.5 kN

Wind loading on braced bay.

2.3 Design Value of the Vertical Loads, in Combination with Wind as the Leading Action

2.3.1 Roof loading

Roof loading on one braced frame:

V_Ed,roof,frame=1460.9251.350.90+1.500.500.60=132.2 kN

Total roof loading:

V_Ed,roof,total=8132.2=1058 kN

The characteristic roof actions used above are g_k=0.9 kN/m² and q_k=0.6 kN/m² (see arrangement and actions).

2.3.2 Equivalent horizontal force at roof level

According to Reference: BS EN 1993-1-1, 5.3.2(3).

Equivalent horizontal force (acting as a point load) at roof level in end frame:

H_imp,roof=0.500.5%1058=2.7 kN

Equivalent horizontal force at roof level: 2.7 kN.

2.3.3 Floor loading

Floor loading on one braced frame:

V_Ed,floor,frame=1460.9251.353.70+1.500.703.30=679 kN

Total floor loading:

V_Ed,floor,total=8679=5433 kN

The characteristic floor actions used above are g_k=3.7 kN/m² and q_k=3.3 kN/m² (see arrangement and actions).

2.3.4 Equivalent horizontal force at each floor level

According to Reference: BS EN 1993-1-1, 5.3.2(3).

Equivalent horizontal force (acting as a point load) at each floor level in end frame:

H_imp,floor=0.500.5%5433=13.6 kN

Equivalent horizontal force at each floor level: 13.6 kN.

Note that in accordance with 5.3.2(3) the equivalent imperfection forces may be modified (reduced) by α_h and α_m. It is conservative to ignore these reduction factors. Whereas α_h and α_m reduce the magnitude of the forces transferred to the stability system (in this example, the bracing in the end bays), the effect of α_h and α_m on the value of α_cr is modest. In this example, α_h and α_m have been set to 1.0.

2.4 Braced Bay Layout and Sway Analysis

The design horizontal loads acting on the braced bay are obtained by combining the wind load and the equivalent horizontal forces:

At roof level:

H_Ed,roof=86.8+2.7=89.5 kN

At each floor level:

H_Ed,floor=173.5+13.6=187.1 kN

Figure 2.3.4

2.4.1 Assumed Section Sizes

Columns: 203 × 203 × 52 UKC

Beams: 254 × 146 × 31 UKB

Bracing: 219.1 × 10.0 CHS

2.4.2 Sway Analysis

The sway analysis is carried out for horizontal loading only as shown.

Deflections from computer analysis:

Roof level: 40.0 mm.

Third-floor level: 31.1 mm.

Second-floor level: 20.9 mm.

First-floor level: 10.2 mm.

Ground level: 0 mm.

The corresponding storey sways are:

δ_H,Ed,4=40.0−31.1=8.9 mm

δ_H,Ed,3=31.1−20.9=10.2 mm

δ_H,Ed,2=20.9−10.2=10.7 mm

δ_H,Ed,1=10.2−0=10.2 mm

Figure 2.4.2

2.5 Assumptions

Column bases both pinned.

Columns continuous over full height.

Bracing and beams pinned to columns.

2.6 Frame Stability

The measure of frame stability, α_cr, is verified as follows:

According to Reference: BS EN 1993-1-1, 5.2.1(4)B.

α_cr=(H_Ed)/(V_Ed)(h)/(δ_H,Ed)

where H_Ed is the total design horizontal reaction at the bottom of the storey, V_Ed is the total design vertical load at the bottom of the storey, h is the storey height and δ_H,Ed is the storey sway.

If α_cr≥10, second-order effects may be ignored.

2.6.1 Fourth Storey

H_Ed,4=89.5 kN

V_Ed,4=10580.50=529 kN

α_cr,4=(89.5)/(529)(4500)/(8.9)=85.5>10

Not sway sensitive.

2.6.2 Third Storey

H_Ed,3=89.5+187.1=276.6 kN

V_Ed,3=529+0.505433=3246 kN

α_cr,3=(276.6)/(3246)(4500)/(10.2)=37.6>10

Not sway sensitive.

2.6.3 Second Storey

H_Ed,2=276.6+187.1=463.7 kN

V_Ed,2=3246+0.505433=5963 kN

α_cr,2=(463.7)/(5963)(4500)/(10.7)=32.7>10

Not sway sensitive.

2.6.4 First Storey

H_Ed,1=463.7+187.1=650.8 kN

V_Ed,1=5963+0.505433=8680 kN

α_cr,1=(650.8)/(8680)(5000)/(10.2)=36.8>10

Not sway sensitive.

Therefore, the frame is not sway sensitive and second-order effects can be ignored.

