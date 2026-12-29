> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CN1 Fin plate - beam to column ﬂange (shear and tying)

## Problem statement

A 406 x 178 x 60 UKB in S275 is connected to the flange of a 254 x 254 x 89 UKC in S275 by a single fin plate, 290 x 100 x 10 mm, in S275. The plate is fillet welded to the column flange with 8 mm leg-length welds on both sides. The beam web is bolted to the plate using one vertical line of four M20 class 8.8 bolts at 70 mm pitch. The vertical end distance on the plate is 40 mm and the horizontal plate edge distance is 50 mm. The beam-end to column-flange gap is 10 mm, and the top of the plate is 50 mm below the top of the beam. Verify the connection for a design vertical shear force of VEd = 250 kN and, separately, a design tying force of FEd = 80 kN.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Connections
CN1  Fin plate - beam to column ﬂange (shear and tying)
Problem statement
A 406 x 178 x 60 UKB in S275 is connected to the ﬂange of a 254 x 254 x 89 UKC in S275 by a
single ﬁn plate 290 x 100 x 10 mm (S275), ﬁllet welded to the column ﬂange with 8 mm leg-length
welds on both sides. The beam web is bolted to the plate with one vertical line of 4 No. M20 class 8.8
bolts at 70 mm pitch; the vertical end distance on the plate is 40 mm and the horizontal edge
distance is 50 mm. The gap between the beam end and the column ﬂange is 10 mm and the top of
the plate is 50 mm below the top of the beam. Check the connection for a design vertical shear force
VEd = 250 kN and, separately, a design tying force FEd = 80 kN.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C022, C024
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
Supporting column details
Section name; UC 254x254x89
Steel grade; S275
Yield strength; fy = 265 N/mm2
Ultimate strength; fu =410 N/mm2

[PDF PAGE 3]
Supported Beam A
Summary Results
Check Description Units DesignForce DesignResistance Utilisation
1 Recommended detailing practices PASS
2 Supported beam - Bolt group kN 250 276.1 0.905 PASS
3 Supported beam - Fin plate kN 250 347.4 0.720 PASS
4 Supported beam - Web in shear kN 250 545.3 0.458 PASS
8 Supported beam - Welds mm 5.6 5 0.893 PASS
11 Structural integrity - Plate and bolts kN 80 427.6 0.187 PASS
12 Structural integrity - Beam web kN 80 356.9 0.224 PASS
Design forces
Design shear; VEd1 = 250 kN
Design tying force; FEd1 = 80 kN
Supported beam details
Section name; UB 406x178x60
Steel grade; S275
Yield strength; fy,b = 275 N/mm2
Ultimate strength; fu,b = 410 N/mm2
Correlation factor; w,b = 0.85
Fin plate details
Plate height; hp = 290 mm
Plate width; bp = 100 mm
Plate thickness; tp = 10 mm
Gap to plate; gh = 10 mm
Plate grade; S275

[PDF PAGE 4]
Yield strength; fy,p = 275 N/mm2
Ultimate strength; fu,p = 410 N/mm2
Correlation factor; w,p = 0.85
Bolt details
Number of bolt rows; n1,1 = 4
Number of bolt lines; n2,1 = 1
Total number of bolts; Nb,tot = 4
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
Min rec plate height; 0.6  hb = 243.8 mm
Actual plate height; hp = 290 mm
Max rec depth to plate; 50 mm
Actual depth to plate; dp = 50 mm
Min rec gap distance; 10 mm = 10 mm
Actual gap distance; gh = 10 mm
Max rec thickness for rotation; 0.50  db = 10 mm
Actual thickness; Min(tp, tw,b) = 7.9 mm
Min rec edge distance; 2  db = 40 mm
Actual edge distance; Min(e1, e2) = 40 mm
Minimum horizontal clearance; 10 mm
Actual horizontal clearance; ln - (b - tw) / 2 + tp = -13 mm
PASS - Recommended detailing practices are met
Check 2: Supported beam - Bolt group
Bolt shear
Assumed line of shear transfer; zv = gh + e2,b = 50 mm
Coefficients; b,v = 0
b,v = 6  zv / (n1,1  (n1,1 + 1)  p1) = 0.21
Bolt shear area; As = 245 mm2
Bolt shear coefficient; v = 0.6
Individual bolt shear resistance; Fv,Rd = v  fu,bolt  As / M2,b = 94.08 kN
Bolt group shear resistance; VRd,b,v = Nb,tot  Fv,Rd / ((1 + b,v  Nb,tot)2 + (b,v  Nb,tot)2) =
285.72 kN
Utilisation; VEd1 / VRd,b,v = 0.875
Bolt bearing in the fin plate
Vertical coefficients; k1,ver,pl = Min(2.8  e2 / d0 - 1.7, 2.5) = 2.5
b,ver,pl = Min(e1 / (3  d0), p1 / (3  d0) - 1/4, fu,bolt / fu,p, 1) =
0.61

[PDF PAGE 5]
Horizontal coefficients; k1,hor,pl = Min(2.8  e1 / d0 - 1.7, 1.4  p1 / d0 - 1.7, 2.5) = 2.5
b,hor,pl = Min(e2 / (3  d0), fu,bolt / fu,p, 1) = 0.76
Vertical resistance single bolt; Fb,ver,pl,Rd = k1,ver,pl  b,ver,pl  fu,p  db  tp / M2,b = 99.39 kN
Horizontal resistance single bolt; Fb,hor,pl,Rd = k1,hor,pl  b,hor,pl  fu,p  db  tp / M2,b = 124.24 kN
Bolt bearing resistance; Vpl,Rd = Nb,tot / (((1 + b,v  Nb,tot) / Fb,ver,pl,Rd)2 + (b,v  Nb,tot /
Fb,hor,pl,Rd)2) = 327.89 kN
Utilisation; VEd1 / Vpl,Rd = 0.762
Bolt bearing in the beam web
Vertical coefficients; k1,ver,wb = Min(2.8  e2,b / d0 - 1.7, 2.5) = 2.5
b,ver,wb = Min(e1,b / (3  d0), p1 / (3  d0) - 1/4, fu,bolt / fu,b, 1) =
0.81
Horizontal coefficients; k1,hor,wb = Min(2.8  e1,b / d0 - 1.7, 1.4  p1 / d0 - 1.7, 2.5) =
2.5
b,hor,wb = Min(e2,b / (3  d0), fu,bolt / fu,b, 1) = 0.61
Vertical resistance single bolt; Fb,ver,wb,Rd = k1,ver,wb  b,ver,wb  fu,b  db  tw,b / M2,b = 105.02
kN
Horizontal resistance single bolt; Fb,hor,wb,Rd = k1,hor,wb  b,hor,wb  fu,b  db  tw,b / M2,b = 78.52
kN
Bolt bearing resistance; Vwb,Rd = Nb,tot / (((1 + b,v  Nb,tot) / Fb,ver,wb,Rd)2 + (b,v  Nb,tot /
Fb,hor,wb,Rd)2) = 276.14 kN
Utilisation; VEd1 / Vwb,Rd = 0.905
PASS - Bolt group resistance greater than design force
Check 3: Supported beam - Fin plate
Shear
Net shear area; Av,net = tp  (hp - n1,1  d0) = 2020 mm2
Net area subjected to tension; Ant = tp  (e2 - d0/2) = 390 mm2
Net area subjected to shear; Anv = tp  (hp - e1 - (n1,1 - 0.5)  d0) = 1730 mm2
Gross section shear resistance; VRd,g,pl = hp  tp / 1.27  fy,p / ((3)  M0) = 362.55 kN
Net section shear resistance; VRd,n,pl = Av,net  fu,p / ((3)  M2,c) = 434.69 kN
Block tearing shear resistance; VRd,b,pl = 0.5  fu,p  Ant / M2,c + fy,p / (3)  Anv / M0 = 347.36
kN
Shear resistance; VRd,min,pl = Min(VRd,g,pl, VRd,n,pl, VRd,b,pl) = 347.36 kN
Utilisation; VEd1 / VRd,min,pl = 0.720
Bending
Distance to bolt line; zp = e2,b + gh = 50 mm
Lever arm; z = zp = 50 mm
hp greater than 2.73z, bending check not required!
Lateral torsional buckling
Elastic modulus of plate; Wel,p = tp  hp2 / 6 = 140167 mm3
Plate bending resistance; VRd,bend = Wel,p / z  fy,p / M0 = 770.92 kN
Utilisation; VEd1 / VRd,bend = 0.324
PASS - Fin plate resistance greater than design force
Check 4: Supported beam - Web in shear
Shear

[PDF PAGE 6]
Shear area; Av = (hb - 2  tf,b)  tw,b + (tw,b + 2  rb)  tf,b = 3434.6 mm2
Net shear area; Av,net,wb = Av - n1,1  d0  tw,b = 2739.4 mm2
Net area subjected to tension; Ant,wb = tw,b  (e2,b - d0/2) = 229.1 mm2
Net area subjected to shear; Anv,wb = tw,b(e1,b + (n1,1 - 1)p1 - (n1,1 - 0.5)d0) = 1761.7
mm2
Gross section shear resistance; VRd,g,wb = Av  fy,b/((3)  M0) = 545.31 kN
Net section shear resistance; VRd,n,wb = Av,net,wb  fu,b/((3)  M2,c) = 589.49 kN
Shear resistance; VRd,min,wb = Min(VRd,n,wb, VRd,g,wb) = 545.31 kN
Utilisation; VEd1 / VRd,min,wb = 0.458
PASS - Beam web resistance greater than design force
Check 8: Supported member - Welds
Weld leg size; sw = 8.0 mm
Effective throat thickness; aw = 0.7  sw = 5.6 mm
Min throat thickness for full strength; aw,min = 0.5  tp = 5.0 mm
Utilisation; aw,min / aw = 0.893
PASS - Weld throat thickness greater than required for full strength
Check 11: Structural integrity - Plate and bolts
Tension resistance of fin plate
Shear area of plate; Anet,p = tp  (hp - d0  n1,1) = 2020 mm2
Net section tension resistance; FRd,n,pl = 0.9  Anet,p  fu,p / M,u = 677.62 kN
Case 1
Net area subject to tension; Ant,1,pl = tp  ((n1,1 - 1)  p1 - (n1,1 - 1)  d0) = 1440 mm2
Net area subject to shear; Anv,1,pl = 2  tp  (e2 - d0/2) = 780 mm2
Block tearing resistance; FRd,b,1,pl = fu,p  Ant,1,pl / M,u + fy,p/(3)  Anv,1,pl/M0 = 660.57 kN
Case 2
Net area subject to tension; Ant,2,pl = tp  ((n1,1 - 1)  p1 - (n1,1 - 0.5)  d0 + e1) = 1730 mm2
Net area subject to shear; Anv,2,pl = tp  (e2 - d0/2) = 390 mm2
Block tearing resistance; FRd,b,2,pl = fu,p  Ant,2,pl / M,u + fy,p/(3)  Anv,2,pl/M0 = 706.74 kN
Tension resistance; FRd,u,pl = Min(FRd,b,1,pl, FRd,b,2,pl, FRd,n,pl) = 660.57 kN
Utilisation; FEd1 / FRd,u,pl = 0.121
Bolt shear
Bolt coefficient; v = 0.6
Bolt shear area; As = 245 mm2
Bolt individual shear resistance; Fv,u = v  fu,bolt  As / M,u = 106.91 kN
Bolt group shear resistance; FRd,u,Bv = Nb,tot  Fv,u = 427.64 kN
Utilisation; FEd1 / FRd,u,Bv = 0.187
Bolt bearing in fin plate
Coefficients; b,pl = Min(e2 / (3  d0), fu,bolt / fu,p, 1) = 0.758
k1,pl = Min(2.8  e1 / d0 - 1.7, 1.4  p1 / d0 - 1.7, 2.5) = 2.5
Individual bearing resistance; Fb,hor,Rd,u,pl = k1,pl  b,pl  fu,p  db  tp / M,u = 141.18 kN
Group bearing resistance; FRd,u,b,pl = Nb,tot  Fb,hor,Rd,u,pl = 564.74 kN
Utilisation; FEd1 / FRd,u,b,pl = 0.142
PASS - Plate and bolt resistance greater than design force

[PDF PAGE 7]
Check 12: Structural integrity - Supported beam web
Tension resistance of beam web
Shear area of web; Anet,wb = tw,b  (hp - d0  n1,1) = 1595.8 mm2
Net section tension resistance; FRd,n,wb = 0.9  Anet,wb  fu,b / M,u = 535.32 kN
Net area subject to tension; Ant,1,wb = tw,b  ((n1,1 - 1)  p1 - (n1,1 - 1)  d0) = 1137.6 mm2
Net area subject to shear; Anv,1,wb = 2  tw,b  (e2,b - d0/2) = 458.2 mm2
Block tension resistance; FRd,b,1,wb = fu,b  Ant,1,wb / M,u + fy,b  Anv,1,wb / ((3)  M0) =
496.76 kN
Tension resistance; FRd,u,wb = Min(FRd,b,1,wb, FRd,n,wb) = 496.76 kN
Utilisation; FEd1 / FRd,u,wb = 0.161
Bolt bearing in beam web
Coefficients; b,wb = Min(e2,b / (3  d0), fu,bolt / fu,b, 1) = 0.606
k1,wb = Min(1.4  p1 / d0 - 1.7, 2.5) = 2.5
Individual bearing resistance; Fb,hor,Rd,u,wb = k1,wb  b,wb  fu,b  db  tw,b / M,u = 89.23 kN
Group bearing resistance; FRd,u,b,wb = Nb,tot  Fb,hor,Rd,u,wb = 356.91 kN
Utilisation; FEd1 / FRd,u,b,wb = 0.224
PASS - Supported beam web resistance greater than design force
;