# C122 Vertical stiffener plate connection weld and punching hierarchy

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.5.4 Example 22 Section c

**printed pages**

442–445

**pdf pages**

467–470

**design scenario**

Connection

**design type**

Joints and stiffeners

**structural object**

Joints and stiffeners

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275; S355

**temperature condition**

Ambient

**code parts**

SS EN 1993-1-8

**original source code basis**

SS EN 1993-1-8:2010 (2016), first-generation EC3 basis; SS EN 1993-1-1 as referenced

**original source national annex**

Singapore National Annex to SS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

3

**in matched published subset**

N

**problem description**

C122 Documentation
0 Case Information
Case ID: C122
Title: Vertical stiffener plate connection weld and punching hierarchy
Source: BCA SSSS Design Guide for Buildable Steel Connections 2019
Worked example: Section 2.5.4 Example 22 Section c
Source pages: Printed 442–445; PDF 467–470
1 Problem Definition
1.1 Problem Description
Verify the fin plate attachment weld under the specified vertical shear and eccentricity, and verify the supporting stiffener plate punching-shear hierarchy condition. Retain both checks developed in Section 2.5.4. The hierarchy check identifies which plate mechanism occurs first; it does not determine a complete tying-force capacity.

Figure 1.1 Source Section c arrangement from printed page 442
1.2 Extracted Information from Figure
An S275 fin plate of thickness 10 mm connects to an S275 vertical stiffener plate of thickness 10 mm at the minor-axis face of an S355 UC 203 × 203 × 86. The fin plate is 220 mm deep. Three holes lie on one vertical line with 60 mm pitches and 50 mm top and bottom end distances. A 201.2 mm dimension is marked across the supporting assembly; it is not the weld-to-load eccentricity.

1.3 Additional Information
The design vertical shear is 200 kN, acting 50 mm horizontally from the attachment weld lines. The source assumes the welded attachment is stiffer than the bolted attachment, so the weld carries the corresponding nominal moment. (This information is required because the action, force-line position and transfer assumption are needed to determine weld actions consistently.)
Fix the original selected attachment detail as two parallel vertical fillet weld lines, one on each fin-plate face, each with 220 mm effective length, 8 mm leg length and 5.6 mm effective throat, with matching S275 weld metal. In the source in-plane model their projections coincide, and each line takes half the direct shear and half the moment. (This information is required because the effective weld geometry and equal sharing are needed to calculate weld forces consistently.)
For the second check, idealise the supporting 10 mm stiffener plate as a hollow-section wall, as explicitly assumed by the source. The 10 mm fin plate meets that wall normally. Both plates are S275. (This information is required because the wall analogy and plate identities are needed to apply the punching hierarchy rule consistently.)
2 Reference Solution
2.1 Weld model and nominal actions
References: SS EN 1993-1-8 Sections 4.5.3.2 and 4.5.3.3; BCA pp.443–444. All q values are line forces in kN/mm, not material stresses.
L = 220 mm; Aₗ = 2L = 440 mm; M = Ve = 200 × 50 = 10,000 kN mm
J₁ = L³/12 = 887,333.333 mm³; Jgroup = 2J₁ = 1,774,666.667 mm³
ymax = 110 mm; q∥ = V/(2L) = 0.454545 kN/mm
q⊥,max = M ymax/Jgroup = 0.619835 kN/mm
qmax = √(q∥² + q⊥,max²) = 0.768639 kN/mm
The moment-induced horizontal force changes sign at mid-height. Both welds together recover 200 kN vertical shear and 10,000 kN mm moment. Maximum demand occurs at the weld ends.

2.2 Weld resistance
For S275 use fu = 410 N/mm², βw = 0.85 and γM2 = 1.25. These material/code parameters belong in the solution.
fvw,d = fu/(√3 βw γM2) = 222.789 N/mm²
Fw,L,Rd = a fvw,d/1000 = 1.247620 kN/mm
Fw,T,Rd = √(3/2) Fw,L,Rd = 1.528016 kN/mm
Simplified method: 0.768639 < 1.247620 kN/mm, satisfactory. The directional interaction for the 45-degree throat is:
U = (0.454545/1.247620)² + (0.619835/1.528016)² = 0.297286 < 1
σ⊥ = 1000 q⊥/(√2 a) = 78.266 N/mm² < 0.9fu/γM2 = 295.200 N/mm²
The independent normal-stress limit also passes. The source rounded the two line resistances to 1.25 and 1.53 kN/mm.
2.3 Supporting plate punching hierarchy
References: BCA p.445; SCI P358 Section 5.5 Check 8. With tp the fin-plate thickness and t₂ the supporting stiffener thickness, retain the source wall analogy:
tp ≤ t₂ fu,₂/(fy,p γM2)
10.000 ≤ 10 × 410/(275 × 1.25) = 11.9273 mm
The hierarchy criterion passes: fin-plate yielding precedes supporting-plate punching under this model. The minimum-thickness recommendation t₂ ≥ tp also passes, with both 10 mm. The original note says a full connection design can follow the T-stub procedure; this example supplies no tying force and develops no complete T-stub check.
Documentation Note: The source calls line forces “stress” although their units are kN/mm. Terminology and the square-root resultant expression are corrected. The source-selected weld is fixed in Section 1 for verification; no calculated resistance is added to the inputs. Both original checks are retained.

Figure 2.3 Source plate identities and wall analogy from printed page 445

**metadata notes**

Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C122_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)