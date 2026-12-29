# C123 Double flange welded beam splice local weld and web checks

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.6.2 Example 25

**printed pages**

476–478

**pdf pages**

501–503

**design scenario**

Connection

**design type**

Beam-to-beam connections

**structural object**

Beam-to-beam connections

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275; S355

**temperature condition**

Ambient

**code parts**

SS EN 1993-1-1; SS EN 1993-1-8

**original source code basis**

SS EN 1993-1-8:2010 (2016), first-generation EC3 basis; SS EN 1993-1-1 as referenced

**original source national annex**

Singapore National Annex to SS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

4

**in matched published subset**

Y

**problem description**

C123 Documentation
0 Case Information
Case ID: C123
Title: Double flange welded beam splice local weld and web checks
Source: BCA SSSS Design Guide for Buildable Steel Connections 2019
Worked example: Section 2.6.2 Example 25
Source pages: Printed 476–478; PDF 501–503; upstream Section 2.6.1 pp.462–464
1 Problem Definition
1.1 Problem Description
Verify the bottom-flange partial-penetration butt weld for the reversed moment case, and the beam-web shear resistance with access cuts at both flanges. These are the two checks developed in Example 25. The example inherits the moment-distribution method of Example 24, while the top and bottom flanges are now welded and the web remains bolted.

Figure 1.1 Double flange welded splice from printed page 476
1.2 Extracted Information from Figure
Two S355 UB 533 × 210 × 92 beams meet at a butt splice. The web cover plate is 12 mm S355. Web bolts have five vertical rows and two columns on each side. The drawing marks an upper 60 mm plate end distance, 80 mm vertical pitches, 110 mm across the joint and lower/side 50 mm dimensions. Both flanges are welded; the bottom joint is labelled PPBW. Five web holes intersect the checked net-shear section.

1.3 Additional Information
The inherited actions are major-axis moment 100 kN m, vertical shear 100 kN and zero axial force. Use the reversal direction putting the bottom flange in tension. Share moment between web and flanges according to elastic second moments of area; the web carries all vertical shear. (This information is required because the inherited actions and distribution model are needed to determine flange and web demands consistently.)
Fix the source-selected bottom-flange PPBW with effective throat 4.2 mm, full-flange effective length and S275 weld metal. Use the source transverse-loaded weld model. The stated throat denotes the effective penetration achieved by the specified weld detail. (This information is required because the original selected weld specification and force direction are needed to verify its resistance consistently.)
Provide 15 mm weld-access cuts at both web-to-flange roots. Use 22 mm normal bolt holes, with five holes crossing the checked vertical section. (This information is required because access-cut losses and the perforation layout are needed to calculate web shear areas consistently.)
2 Reference Solution
2.1 Section and material data
References: BCA Section 2.6.1 and SS EN 1993-1-1/1-8. For UB 533 × 210 × 92: h = 533.1 mm, b = 209.3 mm, tf = 15.6 mm, tw = 10.1 mm, A = 11,700 mm² and Iy = 55,200 cm⁴. Retain the source S355 convention fy = 355 and fu = 510 N/mm²; γM0 = 1.0 and γM2 = 1.25. For S275 weld metal fu,w = 410 N/mm² and βw = 0.85.
2.2 Flange force from moment
Iw = (h − 2tf)³ tw/12 = 106,412,271.731 mm⁴ = 10,641.2272 cm⁴
η = Iw/Iy = 0.192776; Mw = ηM = 19.2776 kN m
Ff,M = (1 − η) × 100,000/(533.1 − 15.6) = 155.9853 kN
The flange-force couple plus web share recover the full moment: 155.9853 × 0.5175 + 19.2776 = 100.0000 kN m.

2.3 Bottom flange partial penetration weld
Reference: SS EN 1993-1-8 Section 4.7.2, with the source transverse weld model.
qEd = Ff,M/b = 155.9853/209.3 = 0.745272 kN/mm
Fw,L,Rd = 4.2 × 410/(√3 × 0.85 × 1.25)/1000 = 0.935715 kN/mm
Fw,T,Rd = √(3/2) Fw,L,Rd = 1.146012 kN/mm
FRd = 209.3 × 1.146012 = 239.8603 kN > 155.9853 kN
The bottom weld passes with utilisation 0.650317. Effective penetration 4.2 mm is smaller than the 15.6 mm flange thickness. Fabrication must achieve that effective throat; this remains a partial-penetration weld.
2.4 Beam web shear
Av,g = A − 2btf − 2 × 15tw
Av,g = 11,700 − 2 × 209.3 × 15.6 − 2 × 15 × 10.1 = 4866.84 mm²
Vg,Rd = Av,g fy/(√3 γM0) = 997.5043 kN
Av,net = Av,g − 5d₀tw = 4866.84 − 5 × 22 × 10.1 = 3755.84 mm²
Vnet,Rd = Av,net fu/(√3 γM2) = 884.7216 kN
Vweb,Rd = min(997.5043, 884.7216) = 884.7216 kN > 100 kN
Net web shear governs, with utilisation 0.113030. Both checks developed in Example 25 pass. The source does not independently repeat top-weld, web-bolt or cover-plate checks in this example, so these results describe the original local-check scope.
Documentation Note: The source tabular weld resistances 0.94 and 1.15 kN/mm are rounded. The solution recalculates them without intermediate rounding. Both 15 mm web-access losses and all five holes remain explicit. The selected 4.2 mm detail is fixed for verification and is not attributed to the original problem drawing. Both source checks are retained.

**metadata notes**

Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C123_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)