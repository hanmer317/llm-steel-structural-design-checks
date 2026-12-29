> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CN2 Fin plate - notched beam to beam (shear and tying)

## Problem statement

A 356 x 171 x 51 UKB secondary beam in S275 frames into the web of a 533 x 210 x 92 UKB primary beam in S275, with their top flanges at the same level. The secondary beam has a top-flange notch 50 mm deep and 120 mm long. A 220 x 100 x 10 mm S275 fin plate is welded to the primary-beam web with 8 mm fillet welds and bolted to the secondary-beam web by one line of three M20 class 8.8 bolts at 70 mm pitch. The plate end distance is 40 mm and its horizontal edge distance is 50 mm. The beam-end to primary-web gap is 10 mm, and the top of the fin plate is 70 mm below the beam tops. Verify the connection and notched secondary beam for a design vertical shear force of VEd = 150 kN and a separate design tying force of FEd = 60 kN.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Connections
CN2  Fin plate - notched beam to beam (shear and tying)
Problem statement
A 356 x 171 x 51 UKB secondary beam (S275) frames into the web of a 533 x 210 x 92 UKB primary
beam (S275), both with their top ﬂanges at the same level. The secondary beam is notched at the
top ﬂange; the notch is 50 mm deep and 120 mm long. The connection is a ﬁn plate 220 x 100 x 10
mm (S275) welded to the primary-beam web with 8 mm ﬁllet welds and bolted to the secondary-
beam web with one line of 3 No. M20 class 8.8 bolts at 70 mm pitch (end distance 40 mm, edge
distance 50 mm). The gap between the secondary-beam end and the primary-beam web is 10 mm
and the top of the ﬁn plate is 70 mm below the top of the beams. Check the connection, including the
notched beam, for a design shear force VEd = 150 kN and a design tying force FEd = 60 kN.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C016, C112
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL CONNECTION DESIGN
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009, and
EN1993-1-8:2005 incorporating Corrigenda December 2005, September 2006 and July 2009, and the UK
National Annex.
Tedds calculation version 1.2.04
Connection details
Connection type; Fin plate
Number of supported beams; 1 supported beam
Partial factors
Resistance of cross-section; M0 = 1.00
Resistance of members to instability; M1 = 1.00
Cross-sections in tension to fracture; M2,c = 1.10
Resistance of bolts; M2,b = 1.25
Structural integrity; M,u = 1.10
Supporting beam details
Section name; UB 533x210x92
Steel grade; S275
Yield strength; fy = 275 N/mm2
Ultimate strength; fu =410 N/mm2

[PDF PAGE 3]
Supported Beam A
Summary Results
Check Description Units DesignForce DesignResistance Utilisation
1 Recommended detailing practices PASS
2 Supported beam - Bolt group kN 150 158 0.949 PASS
3 Supported beam - Fin plate kN 150 271.1 0.553 PASS
4 Supported beam - Web in shear kN 150 210.4 0.713 PASS
5 Supported beam - Resistance at notch kNm 19.5 49.7 0.392 PASS
6 Supported beam - Local stability atnotch PASS
8 Supported beam - Welds mm 5.6 5 0.893 PASS
10 Supporting member - Shear and bearing mm 10 13.7 0.730 PASS
11 Structural integrity - Plate and bolts kN 60 320.7 0.187 PASS
12 Structural integrity - Beam web kN 60 250.7 0.239 PASS
Design forces
Design shear; VEd1 = 150 kN
Design tying force; FEd1 = 60 kN
Supported beam details
Section name; UB 356x171x51
Steel grade; S275
Yield strength; fy,b = 275 N/mm2
Ultimate strength; fu,b = 410 N/mm2
Correlation factor; w,b = 0.85
Fin plate details
Plate height; hp = 220 mm

[PDF PAGE 4]
Plate width; bp = 100 mm
Plate thickness; tp = 10 mm
Gap to plate; gh = 10 mm
Plate grade; S275
Yield strength; fy,p = 275 N/mm2
Ultimate strength; fu,p = 410 N/mm2
Correlation factor; w,p = 0.85
Bolt details
Number of bolt rows; n1,1 = 3
Number of bolt lines; n2,1 = 1
Total number of bolts; Nb,tot = 3
Fin plate end distance; e1 = 40 mm
Fin plate edge distance; e2 = 50 mm
Beam edge distance; e2,b = 40 mm
Pitch; p1 = 70 mm
Bolt hole; d0 = 22 mm
Bolt size; M20
Bolt grade; 8.8
Yield strength; fy,bolt = 640 N/mm2
Ultimate strength; fu,bolt = 800 N/mm2
Check 1: Recommended detailing practice
Min rec plate height; 0.6  hb = 213 mm
Actual plate height; hp = 220 mm
Max rec depth to plate; 50 mm
Actual depth to plate; dp = 70 mm
Min rec gap distance; 10 mm = 10 mm
Actual gap distance; gh = 10 mm
Max rec thickness for rotation; 0.50  db = 10 mm
Actual thickness; Min(tp, tw,b) = 7.4 mm
Min rec edge distance; 2  db = 40 mm
Actual edge distance; Min(e1, e2) = 40 mm
Top Notch
Depth of notch; dnt = 50 mm
Length of notch; ln = 120 mm
Minimum vertical clearance; Max(tf,b + rb, tf + r) = 28.3 mm
Actual vertical clearance; dnt = 50 mm
PASS - Recommended detailing practices are met
Check 2: Supported beam - Bolt group
Bolt shear
Assumed line of shear transfer; zv = gh + e2,b + tw/2 = 55.1 mm
Coefficients; b,v = 0
b,v = 6  zv / (n1,1  (n1,1 + 1)  p1) = 0.39
Bolt shear area; As = 245 mm2
Bolt shear coefficient; v = 0.6
Individual bolt shear resistance; Fv,Rd = v  fu,bolt  As / M2,b = 94.08 kN

[PDF PAGE 5]
Bolt group shear resistance; VRd,b,v = Nb,tot  Fv,Rd / ((1 + b,v  Nb,tot)2 + (b,v  Nb,tot)2) =
182.51 kN
Utilisation; VEd1 / VRd,b,v = 0.822
Bolt bearing in the fin plate
Vertical coefficients; k1,ver,pl = Min(2.8  e2 / d0 - 1.7, 2.5) = 2.5
b,ver,pl = Min(e1 / (3  d0), p1 / (3  d0) - 1/4, fu,bolt / fu,p, 1) =
0.61
Horizontal coefficients; k1,hor,pl = Min(2.8  e1 / d0 - 1.7, 1.4  p1 / d0 - 1.7, 2.5) = 2.5
b,hor,pl = Min(e2 / (3  d0), fu,bolt / fu,p, 1) = 0.76
Vertical resistance single bolt; Fb,ver,pl,Rd = k1,ver,pl  b,ver,pl  fu,p  db  tp / M2,b = 99.39 kN
Horizontal resistance single bolt; Fb,hor,pl,Rd = k1,hor,pl  b,hor,pl  fu,p  db  tp / M2,b = 124.24 kN
Bolt bearing resistance; Vpl,Rd = Nb,tot / (((1 + b,v  Nb,tot) / Fb,ver,pl,Rd)2 + (b,v  Nb,tot /
Fb,hor,pl,Rd)2) = 216.86 kN
Utilisation; VEd1 / Vpl,Rd = 0.692
Bolt bearing in the beam web
Vertical coefficients; k1,ver,wb = Min(2.8  e2,b / d0 - 1.7, 2.5) = 2.5
b,ver,wb = Min(e1,b / (3  d0), p1 / (3  d0) - 1/4, fu,bolt / fu,b, 1) =
0.81
Horizontal coefficients; k1,hor,wb = Min(2.8  e1,b / d0 - 1.7, 1.4  p1 / d0 - 1.7, 2.5) =
2.5
b,hor,wb = Min(e2,b / (3  d0), fu,bolt / fu,b, 1) = 0.61
Vertical resistance single bolt; Fb,ver,wb,Rd = k1,ver,wb  b,ver,wb  fu,b  db  tw,b / M2,b = 98.38 kN
Horizontal resistance single bolt; Fb,hor,wb,Rd = k1,hor,wb  b,hor,wb  fu,b  db  tw,b / M2,b = 73.55
kN
Bolt bearing resistance; Vwb,Rd = Nb,tot / (((1 + b,v  Nb,tot) / Fb,ver,wb,Rd)2 + (b,v  Nb,tot /
Fb,hor,wb,Rd)2) = 157.99 kN
Utilisation; VEd1 / Vwb,Rd = 0.949
PASS - Bolt group resistance greater than design force
Check 3: Supported beam - Fin plate
Shear
Net shear area; Av,net = tp  (hp - n1,1  d0) = 1540 mm2
Net area subjected to tension; Ant = tp  (e2 - d0/2) = 390 mm2
Net area subjected to shear; Anv = tp  (hp - e1 - (n1,1 - 0.5)  d0) = 1250 mm2
Gross section shear resistance; VRd,g,pl = hp  tp / 1.27  fy,p / ((3)  M0) = 275.04 kN
Net section shear resistance; VRd,n,pl = Av,net  fu,p / ((3)  M2,c) = 331.4 kN
Block tearing shear resistance; VRd,b,pl = 0.5  fu,p  Ant / M2,c + fy,p / (3)  Anv / M0 = 271.15
kN
Shear resistance; VRd,min,pl = Min(VRd,g,pl, VRd,n,pl, VRd,b,pl) = 271.15 kN
Utilisation; VEd1 / VRd,min,pl = 0.553
Bending
Distance to bolt line; zp = e2,b + gh = 50 mm
Lever arm; z = zp = 50 mm
hp greater than 2.73z, bending check not required!
Lateral torsional buckling
Elastic modulus of plate; Wel,p = tp  hp2 / 6 = 80667 mm3

[PDF PAGE 6]
Plate bending resistance; VRd,bend = Wel,p / z  fy,p / M0 = 443.67 kN
Utilisation; VEd1 / VRd,bend = 0.338
PASS - Fin plate resistance greater than design force
Check 4: Supported beam - Web in shear
Shear
Area of Tee section; ATee = 4144.2 mm2
Shear area; Av = ATee - bb  tf,b + (tw,b + 2  rb)  tf,b/2 = 2360.5 mm2
Net shear area; Av,net,wb = Av - n1,1  d0  tw,b = 1872.1 mm2
Net area subjected to tension; Ant,wb = tw,b  (e2,b - d0/2) = 214.6 mm2
Net area subjected to shear; Anv,wb = tw,b(e1,b + (n1,1 - 1)p1 - (n1,1 - 0.5)d0) = 1073 mm2
Gross section shear resistance; VRd,g,wb = Av  fy,b/((3)  M0) = 374.78 kN
Net section shear resistance; VRd,n,wb = Av,net,wb  fu,b/((3)  M2,c) = 402.87 kN
Block tearing shear resistance; VRd,b,wb = 0.5  fu,b  Ant,wb / M2,c + fy,b  Anv,wb / ((3) M0) =
210.36 kN
Shear resistance; VRd,min,wb = Min(VRd,n,wb, VRd,g,wb, VRd,b,wb) = 210.36 kN
Utilisation; VEd1 / VRd,min,wb = 0.713
Shear and bending interaction 1 line of bolts
Elastic section modulus at notch; Wel,N = 180786 mm3
Shear resistance at notch; Vpl,N,Rd = Min(VRd,g,wb, VRd,n,wb) = 374.78 kN
Distance to bottom bolt row; he = 105 mm
Moment resistance at notch; Mc,Rd = fy,b  Wel,N / M0 = 49.72 kNm
Design moment at notch; Mc,Ed = VEd1  (gh + e2,b) = 7.5 kNm
Utilisation; Mc,Ed / Mc,Rd = 0.151
PASS - Beam web resistance greater than design force
Check 5: Supported beam - Resistance at notch
Area of Tee section; ATee = 4144.2 mm2
Elastic section modulus at notch; Wel,N = 180786 mm3
Shear area at notch; Av,N = ATee - bb  tf,b + (tw,b + 2  rb)  tf,b/2 = 2360.5 mm2
Shear resistance at notch; Vpl,N,Rd = Av,N  fy,b/((3)  M0) = 374.78 kN
Moment resistance at notch; Mv,N,Rd = fy,b  Wel,N / M0 = 49.72 kNm
Design moment at notch; Mv,N,Ed = Max(VEd1  (gh + ln), VEd1  (gh + e2,b)) = 19.5 kNm
Utilisation; Mv,N,Ed / Mv,N,Rd = 0.392
PASS - Notch resistance greater than design force
Check 6: Supported beam - Local stability of notched beam
Single notch
Maximum notch depth; hb / 2 = 177.5 mm
Actual notch depth; dnt = 50 mm
Maximum notch length (hb/tw,b <= 54.3); hb = 355 mm
Actual notch length; ln = 120 mm
PASS - Local stability is accounted for
Check 8: Supported member - Welds
Weld leg size; sw = 8.0 mm
Effective throat thickness; aw = 0.7  sw = 5.6 mm
Min throat thickness for full strength; aw,min = 0.5  tp = 5.0 mm

[PDF PAGE 7]
Utilisation; aw,min / aw = 0.893
PASS - Weld throat thickness greater than required for full strength
Check 10: Supporting member - Shear and bearing
Local shear
Shear area of web Av,supp = tw  hp = 2222 mm2
Resistance of web Fsupp,Rd = Av,supp  fy / ((3)  M0) = 352.79 kN
Design force Fsupp,Ed = VEd1 / 2 = 75 kN
Utilisation Fsupp,Ed / Fsupp,Rd = 0.213
PASS - Web resistance greater than design force
Punching shear
Plate thickness; tp = 10 mm
Plate yielding limit; tp,limit = tw  fu / (fy,p  M2,c) = 13.7 mm
Utilisation; tp / tp,limit = 0.730
PASS - Yielding of plate occurs before punching shear failure
Check 11: Structural integrity - Plate and bolts
Tension resistance of fin plate
Shear area of plate; Anet,p = tp  (hp - d0  n1,1) = 1540 mm2
Net section tension resistance; FRd,n,pl = 0.9  Anet,p  fu,p / M,u = 516.6 kN
Case 1
Net area subject to tension; Ant,1,pl = tp  ((n1,1 - 1)  p1 - (n1,1 - 1)  d0) = 960 mm2
Net area subject to shear; Anv,1,pl = 2  tp  (e2 - d0/2) = 780 mm2
Block tearing resistance; FRd,b,1,pl = fu,p  Ant,1,pl / M,u + fy,p/(3)  Anv,1,pl/M0 = 481.66 kN
Case 2
Net area subject to tension; Ant,2,pl = tp  ((n1,1 - 1)  p1 - (n1,1 - 0.5)  d0 + e1) = 1250 mm2
Net area subject to shear; Anv,2,pl = tp  (e2 - d0/2) = 390 mm2
Block tearing resistance; FRd,b,2,pl = fu,p  Ant,2,pl / M,u + fy,p/(3)  Anv,2,pl/M0 = 527.83 kN
Tension resistance; FRd,u,pl = Min(FRd,b,1,pl, FRd,b,2,pl, FRd,n,pl) = 481.66 kN
Utilisation; FEd1 / FRd,u,pl = 0.125
Bolt shear
Bolt coefficient; v = 0.6
Bolt shear area; As = 245 mm2
Bolt individual shear resistance; Fv,u = v  fu,bolt  As / M,u = 106.91 kN
Bolt group shear resistance; FRd,u,Bv = Nb,tot  Fv,u = 320.73 kN
Utilisation; FEd1 / FRd,u,Bv = 0.187
Bolt bearing in fin plate
Coefficients; b,pl = Min(e2 / (3  d0), fu,bolt / fu,p, 1) = 0.758
k1,pl = Min(2.8  e1 / d0 - 1.7, 1.4  p1 / d0 - 1.7, 2.5) = 2.5
Individual bearing resistance; Fb,hor,Rd,u,pl = k1,pl  b,pl  fu,p  db  tp / M,u = 141.18 kN
Group bearing resistance; FRd,u,b,pl = Nb,tot  Fb,hor,Rd,u,pl = 423.55 kN
Utilisation; FEd1 / FRd,u,b,pl = 0.142
PASS - Plate and bolt resistance greater than design force
Check 12: Structural integrity - Supported beam web
Tension resistance of beam web
Shear area of plate; Anet,wb = tw,b  (hp - d0  n1,1) = 1139.6 mm2

[PDF PAGE 8]
Net section tension resistance; FRd,n,wb = 0.9  Anet,wb  fu,b / M,u = 382.28 kN
Case 1
Net area subject to tension; Ant,1,wb = tw,b  ((n1,1 - 1)  p1 - (n1,1 - 1)  d0) = 710.4 mm2
Net area subject to shear; Anv,1,wb = 2  tw,b  (e2,b - d0/2) = 429.2 mm2
Block tension resistance; FRd,b,1,wb = fu,b  Ant,1,wb / M,u + fy,b  Anv,1,wb / ((3)  M0) =
332.93 kN
Case 2
Net area subject to tension; Ant,2,wb = tw,b  ((n1,1 - 1)  p1 - (n1,1 - 0.5)  d0 + e1,b) = 1073
mm2
Net area subject to shear; Anv,2,wb = tw,b  (e2,b - d0/2) = 214.6 mm2
Block tension resistance; FRd,b,2,wb = fu,b  Ant,2,wb / M,u + fy,b  Anv,2,wb / ((3)  M0) =
434.01 kN
Tension resistance; FRd,u,wb = Min(FRd,b,1,wb, FRd,b,2,wb, FRd,n,wb) = 332.93 kN
Utilisation; FEd1 / FRd,u,wb = 0.180
Bolt bearing in beam web
Coefficients; b,wb = Min(e2,b / (3  d0), fu,bolt / fu,b, 1) = 0.606
k1,wb = Min(1.4  p1 / d0 - 1.7, 2.5) = 2.5
Individual bearing resistance; Fb,hor,Rd,u,wb = k1,wb  b,wb  fu,b  db  tw,b / M,u = 83.58 kN
Group bearing resistance; FRd,u,b,wb = Nb,tot  Fb,hor,Rd,u,wb = 250.74 kN
Utilisation; FEd1 / FRd,u,b,wb = 0.239
PASS - Supported beam web resistance greater than design force
;