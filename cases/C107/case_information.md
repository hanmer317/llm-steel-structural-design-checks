# C107 Beam with unrestrained compression flange

**case origin**

Published

**source**

Stainless Manual 3rd ed.

**source example**

Design Example 9

**printed pages**

161–168

**pdf pages**

169–176

**design scenario**

Member

**design type**

Beams

**structural object**

Beams

**limit state**

ULS

**material type**

Stainless steel

**steel grades in problem**

1.4401

**temperature condition**

Ambient

**code parts**

Not established from the case problem statement

**original source code basis**

Design Manual for Structural Stainless Steel, 3rd ed. (2006); first-generation EC3 basis; applicable EN/prEN Parts as cited in each example

**original source national annex**

Source-specific recommended/assumed values; no single National Annex stated in the example sheets

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

5

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
Design a staircase support beam. The beam is a single channel, simply supported between columns. The flight of stairs lands between A and C and restrains the top flange there. The top flange is unrestrained between B and C. The overall span is 4.2 m.
Fixed-design verification target: a cold-formed 200 × 75 mm channel of 5 mm thickness in stainless steel grade 1.4401. The original trial-section statement and calculations are retained in Section 2.

Figure 1.1
1.2 Extracted Information from Figure
The beam extends from support A through point C to support B. Segment A–C is 1.5 m long and restrained by the stair flight; C–B is 2.7 m long and unrestrained. The stair width used for loading is 2.2 m.
1.3 Additional Input Data
The beam carries the first stair run to the landing only. The characteristic permanent stair load is 1.0 kN/m² and variable stair load is 4.0 kN/m², acting on A–C. (This information is required because the tributary loading and loaded length are needed to determine beam actions and deflection consistently.)
The beam self-weight is 0.13 kN/m over the full span. (This information is required because the full-span permanent action is needed to determine the beam actions and deflection consistently.)
For the stability model of segment C–B, idealize C as simply supported and B as approaching full fixity, and conservatively preset k_z=k_w=1.0. (This information is required because the segment-end idealization and effective-length factors are needed to establish the lateral-torsional buckling model consistently.)
For the deflection calculation, use the more precise full-span self-weight of 0.128 kN/m; use 0.13 kN/m in the action calculation. (This information is required because the specified self-weight precision is needed to reproduce the action and deflection calculations consistently.)
For the secant-modulus deflection model, conservatively use equal tensile and compressive flange stress. (This information is required because the flange-stress assumption is needed to establish the two secant moduli and their average consistently.)
For the serviceability check, adopt a maximum permitted vertical deflection of span/250. (This information is required because the adopted deflection limit is needed to assess the calculated serviceability displacement consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C107_Documentation.docx

**source as documented**

Structural Stainless Steel Manual 3rd Ed

**source publication title**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples

**source publisher**

Euro Inox / The Steel Construction Institute (SCI)