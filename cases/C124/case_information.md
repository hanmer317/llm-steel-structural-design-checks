# C124 Single supplementary column web plate and joint moment resistance

**case origin**

Published

**source**

SCI P398

**source example**

Example C.4 with upstream Example C.1

**printed pages**

121–124, PDF 129–132

**pdf pages**

129–132

**design scenario**

Connection

**design type**

Beam-to-column connections

**structural object**

Beam-to-column connections

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275

**temperature condition**

Ambient

**code parts**

EN 1993-1-1; EN 1993-1-8

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-8:2005

**original source national annex**

UK National Annexes to BS EN 1993-1-1 and BS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

7

**in matched published subset**

Y

**problem description**

C124 Documentation
0 Case Information
Case ID: C124
Title: Single supplementary column web plate and joint moment resistance
Source: SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3
Worked example: Example C.4 with upstream Example C.1
Source pages: C.4 printed 121–124, PDF 129–132; C.1 printed 83–105, PDF 91–113; Step 6C printed 34
1 Problem Definition
1.1 Problem Description
Determine the resistance of the one-sided beam-to-column joint formed from Example C.1 by adding a single supplementary column-web plate. Verify the fixed plate dimensions, recalculate web shear, tension and compression, assemble bolt-row forces and determine joint moment resistance. Retain the source weld-detail requirement. The source prescribes no design moment, so this is a resistance-determination task.

Figure 1.1 Single supplementary plate from Example C.4
1.2 Extracted Information from Figures
One beam connects to one column flange. A supplementary plate lies beside the column web and spans the tension and compression regions. The inherited joint has an S275 254 × 254 × 107 UKC and S275 533 × 210 × 92 UKB, a 670 × 250 × 25 mm S275 end plate, and M24 class 8.8 bolts. Gauge is 100 mm; end-plate side edges are 75 mm. Row 1 is 40 mm above the beam top, with row spacings 1–2 = 100 mm and 2–3 = 90 mm. The plate top edge is 50 mm above row 1. Row 4 is in the compression zone and is excluded from the three-row tension sum.


Figure 1.2 Inherited C.1 geometry; omit the opposite beam for this one-sided case
1.3 Additional Information
Fix the original trial supplementary plate as S275, 200 mm breadth, 15 mm thickness and 725 mm length. Horizontal perimeter fillet welds have 15 mm legs. The vertical edges use infill welds, with the source 15 mm weld-leg detail, to engage the plate in transverse tension/compression as well as shear. (This information is required because the fixed plate and attachment specifications are needed to verify the adopted detail consistently.)
Use the parent effective tension widths: row 1 alone 233 mm; rows 2 and 3 each 243 mm; rows 1+2 332 mm; rows 1+2+3 422 mm; rows 2+3 323 mm. Effective compression width is 248 mm. (This information is required because the explicitly inherited effective lengths are needed to recompute the changed web components consistently.)
The unchanged parent-component resistances are upstream analysis results in Table 1.1. The parent beam moment resistance is 649 kN m, with no high-shear reduction. The column longitudinal-compression coefficient kwc is assumed to be 1.0, as in the parent example. (This information is required because the unchanged component limits and loading assumptions are needed to assemble the modified joint resistance consistently.)

Table 1.1 Explicit upstream results reproduced by C.4, not the modified web resistances or final row forces being assessed. N/A denotes no additional component group constraint supplied in the parent table.

2 Reference Solution
2.1 Section data and plate dimensions
References: P398 C.1 pp.84–85, C.4 p.121 and Step 6C p.34. The controlling 254 × 254 × 107 UKC has hc = 266.7 mm, bc = 258.8 mm, twc = 12.8 mm, tfc = 20.5 mm, rc = 12.7 mm, dc = 200.3 mm and Ac = 13,600 mm². Beam hb = 533.1 mm and tfb = 15.6 mm. Preserve the parent column-strength convention fy,c = 265 N/mm² throughout. For the S275 supplementary plate fy,s = 275 N/mm². E = 210,000 N/mm²; γM0 = γM1 = 1.0; weld/bolt γM2 = 1.25.
ts = 15 mm ≥ twc = 12.8 mm
εs = √(235/275) = 0.924416; bs = 200 mm < 40 εs ts = 554.650 mm
The original infill attachment reaches the column fillet regions. Retain the nominal 200 mm plate with that detail; the tabulated 200.3 mm root-to-root depth is not silently substituted for plate breadth.
L₁ = 233/2 = 116.500 mm
L₂ = hb − 60 − tfb/2 = 465.300 mm; L₃ = 248/2 = 124.000 mm
Lmin = 116.500 + 465.300 + 124.000 = 705.800 mm < 725 mm
Documentation Note: The source rounded the components to 117, 465 and 124 mm, giving 706 mm. Using tabulated hb gives 705.8 mm; the fixed 725 mm plate remains adequate.
2.2 Column web panel shear resistance
References: EN 1993-1-1 Section 6.2.6(3); EN 1993-1-8 Sections 6.2.6.1(2),(6). The area increase is bs twc, not bs ts.
Avc = Ac − 2bc tfc + tfc(twc + 2rc) = 3772.300 mm²
η hw twc = 1.0 × (266.7 − 41) × 12.8 = 2888.960 mm² < Avc
dc/twc = 15.648 < 69√(235/265) = 64.977
Avc,SWP = 3772.300 + 200 × 12.8 = 6332.300 mm²
Vwp,Rd = 0.9 × 265 × 6332.300/(√3 × 1.0)/1000 = 871.945 kN
Documentation Note: C.4 p.122 substitutes A = 9310 mm², b = 254.6 mm, tf = 14.2 mm and tw = 8.6 mm, inconsistent with the C.1 column retained on p.121. Correct these to the governing UKC. The shear calculation also changes fy from the parent 265 to 275 N/mm²; retain 265 consistently. Update all dependent reduction factors, row forces and moment resistance. The corrected shear resistance replaces the printed 612 kN.

2.3 Column web in transverse tension
References: EN 1993-1-8 Section 6.2.6.3, Eq.6.15, Table 6.3; P398 Step 6C. One infill-attached plate gives tw,eff = 1.5twc; one-sided joint β = 1.
tw,eff = 19.2 mm; ω(b) = 1/√[1 + 1.3(b tw,eff/Avc,SWP)²]
Ft,wc,Rd(b) = ω(b) b tw,eff fy,c/(1000 γM0)

2.4 Web and beam compression
References: EN 1993-1-8 Section 6.2.6.2; Step 6C. Use the corrected area, 19.2 mm effective thickness and 248 mm compression width.
λp = 0.932 √[248 × 200.3 × 265/(210,000 × 19.2²)] = 0.384321 < 0.72
ρ = 1.0; kwc = 1.0; ωc = 0.759175
Fc,wc,Rd = ωc × 248 × 19.2 × 265/1000 = 957.946 kN
Fc,beam,Rd = 649/(0.5331 − 0.0156) = 1254.106 kN
Fc,Rd = min(957.946, 1254.106) = 957.946 kN
Documentation Note: Correct the source compression paragraph from “in tension” to “in compression”, and its resistance symbol from Ft,wc,Rd to Fc,wc,Rd. The parent compression slenderness check is made explicit and remains in the stocky range.

2.5 Component minima and row forces
Combine the recalculated web values with the unchanged upstream components. References: C.4 p.124; EN 1993-1-8 Section 6.2.7.2.

F₁ = 377 kN; F₂ = min(398, 697 − 377) = 320 kN
F₃ = min(398, 988 − 377 − 320, 691 − 320) = 291 kN
The available tension sum is 988 kN. The upper-row resistances 377 and 320 kN remain below 1.9Ft,Rd ≈ 386 kN for the inherited M24 class 8.8 bolt; the parent row-ductility redistribution rule adds no reduction.
2.6 Equilibrium and joint moment resistance
ΣF ≤ min(Fc,Rd, Vwp,Rd/β) = min(957.946, 871.945) = 871.945 kN
Following the source allocation procedure, retain the outermost rows first and reduce row 3 to meet the governing panel-shear limit.
F₁,final = 377; F₂,final = 320; F₃,final = 174.945294 kN
h₁ = hb + 40 − tfb/2 = 565.300 mm
h₂ = h₁ − 100 = 465.300 mm; h₃ = h₂ − 90 = 375.300 mm
Mj,Rd = (565.3 × 377 + 465.3 × 320 + 375.3 × 174.945294)/1000
Mj,Rd = 427.671 kN m
All row/group limits remain satisfied. Panel shear governs. No pass against an applied moment is asserted because the source provides none. The corrected capacity replaces 322 kN m. Retaining the source rounded lever arms 565,465,375 mm would give 427.409 kN m.

2.7 Supplementary plate weld detail and conclusion
References: Step 6C and C.4 p.124. Vertical infill welds are required because the plate supplements transverse tension/compression. The source specifies 15 mm weld-leg details, equal to plate thickness, for horizontal and vertical edges. Preserve the infill attachment; an ordinary small fillet cannot be substituted while retaining the 50% effective-thickness increase. The fixed weld detail satisfies the source detailing rule. C.4 supplies no independent weld stress calculation.
The fixed 200 × 725 × 15 mm plate satisfies the developed thickness, width and length requirements. Under the stated upstream component inputs and attachment model, panel shear resistance is 871.945 kN, compression resistance is 957.946 kN and joint moment resistance is 427.671 kN m.
Documentation Note: All C.4 stages are retained: plate dimensions, shear, six individual/group tension cases, compression, component minima, equilibrium, moment resistance and weld detailing. The unchanged parent component limits are explicitly identified as upstream results. Re-deriving all 23 pages of C.1 is outside C.4’s original task; the required dependency is made explicit in Section 1.

**metadata notes**

Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C124_Documentation.docx

**source as documented**

SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3

**source publication title**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3

**source publisher**

The Steel Construction Institute (SCI)