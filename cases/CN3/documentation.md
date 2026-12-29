> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CN3 Partial-depth end plate - beam to column web

## Problem statement

A 457 x 191 x 67 UKB in S275 is connected to the web of a 305 x 305 x 118 UKC in S275 by a partial-depth flexible end plate, 290 x 150 x 10 mm, in S275. The plate is welded to the beam web with 6 mm fillet welds on both sides and bolted to the column web by two vertical lines of four M20 class 8.8 bolts. The vertical pitch is 70 mm, the end distance is 40 mm, the cross-centres are 90 mm, and the transverse edge distance is 30 mm. The top of the plate is 50 mm below the beam top. Verify the joint for a design vertical shear force of VEd = 300 kN and a separate design tying force of FEd = 90 kN.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Connections
CN3  Partial-depth end plate - beam to column web
Problem statement
A 457 x 191 x 67 UKB in S275 is connected to the web of a 305 x 305 x 118 UKC in S275 using a
partial-depth ﬂexible end plate 290 x 150 x 10 mm (S275), welded to the beam web with 6 mm ﬁllet
welds on both sides. The plate is bolted to the column web with 2 vertical lines of 4 No. M20 class 8.8
bolts: vertical pitch 70 mm, end distance 40 mm, cross-centres 90 mm (edge distance 30 mm). The
top of the end plate is 50 mm below the top of the beam. Check the joint for a design vertical shear
force VEd = 300 kN and a design tying force FEd = 90 kN.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C017, C019
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL CONNECTION DESIGN
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009, and
EN1993-1-8:2005 incorporating Corrigenda December 2005, September 2006 and July 2009, and the UK
National Annex.
Tedds calculation version 1.2.04
Connection details
Connection type; Partial depth end plate
Number of supported beams; 1 supported beam
Partial factors
Resistance of cross-section; M0 = 1.00
Resistance of members to instability; M1 = 1.00
Cross-sections in tension to fracture; M2,c = 1.10
Resistance of bolts; M2,b = 1.25
Structural integrity; M,u = 1.10
Supporting column details
Section name; UC 305x305x118
Steel grade; S275
Yield strength; fy = 265 N/mm2
Ultimate strength; fu =410 N/mm2

[PDF PAGE 3]
Supported Beam A
Summary Results
Check Description Units DesignForce DesignResistance Utilisation
1 Recommended detailing practices PASS
2 Supported beam - Welds kN 156.6 308.4 0.508 PASS
4 Supported beam - Web in shear kN 300 352.2 0.852 PASS
8 Connection - Bolt group kN 300 602.1 0.498 PASS
9 Connection - End plate in shear kN 300 691 0.434 PASS
10 Supporting column - Shear kN 150 651.8 0.230 PASS
11 Tying resistance - Plate and bolts kN 90 373.9 0.241 PASS
12 Tying resistance - Supported beam web kN 90 918.8 0.098 PASS
14 Tying resistance - Supporting columnweb kN 90 315.8 0.285 PASS
Design forces
Design shear; VEd1 = 300 kN
Design tying force; FEd1 = 90 kN
Supported beam details
Section name; UB 457x191x67
Steel grade; S275
Yield strength; fy,b = 275 N/mm2
Ultimate strength; fu,b = 410 N/mm2
Correlation factor; w,b = 0.85

[PDF PAGE 4]
End plate details
Plate height; hp = 290 mm
Plate width; bp = 150 mm
Plate thickness; tp = 10 mm
Plate grade; S275
Yield strength; fy,p = 275 N/mm2
Ultimate strength; fu,p = 410 N/mm2
Correlation factor; w,p = 0.85
Bolt details
Number of bolt rows; n1,1 = 4
Total number of bolts; nb = 8
End distance; e1 = 40 mm
Edge distance; e2 = 30 mm
Pitch; p1 = 70 mm
Gauge; p3 = 90 mm
Bolt hole; d0 = 22 mm
Bolt size; M20
Bolt grade; 8.8
Yield strength; fy,bolt = 640 N/mm2
Ultimate strength; fu,bolt = 800 N/mm2
Check 1: Recommended detailing practice
Minimum plate height; 0.6  hb = 272 mm
Actual plate height; hp = 290 mm
Maximum depth to plate; 50 mm
Actual depth to plate; dp = 50 mm
Maximum plate thickness; 10 mm
Actual plate thickness; tp = 10 mm
Minimum bolt gauge; 90 mm
Actual bolt gauge; p3 = 90 mm
PASS - Recommended detailing practices are met
Check 2: Supported beam - Welds
Weld leg size; sw = 6.0 mm
Minimum weld throat thickness; 0.4  tw,b = 3.4 mm
Effective weld throat thickness; aw = 0.7  sw = 4.2 mm
Correlation factor; w = Min(w,b, w,p) = 0.85
Design shear strength; fvw,d = Min(fu,b,fu,p) / (3) / (w  M2,c) = 253.17 N/mm2
Design resistance; Fw,Rd = fvw,d  aw  hp = 308.36 kN
Design weld force; Fw,Ed = (VEd12 + FEd12) / 2 = 156.6 kN
Utilisation; Fw,Ed / Fw,Rd = 0.508
PASS - Weld throat thickness greater than required
Check 4: Supported beam - Web in shear
Shear area; Av = 0.9  hp  tw,b = 2219 mm2
Plastic shear resistance of beam web; Vpl,Rd = Av  (fy,b / (3)) / M0 = 352.23 kN
Design shear resistance; Vc,Rd = Vpl,Rd = 352.23 kN
Utilisation; VEd1 / Vc,Rd = 0.852

[PDF PAGE 5]
PASS - Web shear resistance greater than design shear
Check 8: Connection - Bolt group
Bolt tensile stress area; As = 245 mm2
Bolt shear stress factor; v = 0.6
Bolt shear resistance; Fv,Rd = v  fu,bolt  As / M2,b = 94.08 kN
For the end plate; b,p = Min(e1 / (3  d0), p1 / (3  d0) - 1/4, fu,bolt / fu,p, 1) = 0.61
k1,p = Min(2.8  e2 / d0 - 1.7, 1.4  p3 / d0 - 1.7, 2.5) = 2.12
For the supporting member; b,2 = Min(p1 / (3  d0) - 1/4, fu,bolt / fu, 1) = 0.81
k1,2 = Min(1.4  p3 / d0 - 1.7, 2.5) = 2.5
Bearing on the end plate; Fb,Rd,p = k1,p  b,p  fu,p  db  tp / M2,b = 84.21 kN
Bearing on the supporting member; Fb,Rd,2 = k1,2  b,2  fu  db  tw / M2,b = 159.53 kN
Minimum bearing resistance; Fb,Rd1 = Min(Fb,Rd,p, Fb,Rd,2) = 84.21 kN
Resistance of the bolt group; FRd = 0.8  nb  Fv,Rd = 602.11 kN
Utilisation; VEd1 / FRd = 0.498
PASS - Bolt group resistance is greater than design force
Check 9: Connection - End plate in shear
Net shear area; Av,net = tp  (hp - n1,1  d0) = 2020 mm2
Edge shear area; Ant = tp  (e2 - d0 / 2) = 190 mm2
Shear area from end bolt; Anv = tp  (hp - e1 - (n1,1 - 0.5)  d0) = 1730 mm2
Gross section shear resistance; VRd,g = (2  hp  tp) / 1.27  fy,p / ((3)  M0) = 725.1 kN
Net section shear resistance; VRd,n = 2  Av,net,A_c1  fu,plate,A_c1 / ((3)  M2,c) = 869.38 kN
Block tearing resistance; VRd,b = 2  (fu,p  Ant / M2,c + fy,p  Anv / ((3)  M0)) = 690.99
kN
End plate in-plane bending resistance; hp < 1.36p3 - No additional requirements
End plate shear resistance; VRd,pl,min = Min(VRd,g, VRd,n, VRd,b) = 690.99 kN
Utilisation; _PlateShearUtilisationA_c1 = 0.434
PASS - Shear resistance of end plate greater than design force
Check 10: Supporting column - Shear
Minimum top distance; et = 5  db = 100 mm
Minimum bottom distance; eb = Min(p3 / 2, 5  db) = 45 mm
Shear area of supporting member; Av = tw  (et + (n1,1 - 1)  p1 + eb) = 4260 mm2
Net shear area of supporting member; Av,net = Av - n1,1  d0  tw = 3204 mm2
Local shear resistance; VRd,min = Min(Av  fy / ((3)  M0), Av,net  fu / ((3)  M2,c)) =
651.77 kN
Utilisation; VEd1/2 / VRd,min = 0.23
PASS - Column shear resistance is greater than design force
Check 11: Tying resistance - Plate and bolts
Effective end distance; e1A = Min(e1, 0.5  (p3 - tw,b - 2  aw  (2)) + d0/2) = 40 mm
Effective bolt pitch; p1A = Min(p1, p3 - tw,b - 2  aw  (2) + d0) = 70 mm
Minimum end distance; emin = e2 = 30 mm
Bolt factor; k2 = 0.9
Distance from weld throat to bolt; mw = (p3 - tw,b - 2  0.8  aw  (2)) / 2 = 36 mm
nw = Min(emin, 1.25  mw) = 30 mm
Width across bolt head points; dw = 33 mm

[PDF PAGE 6]
ew = dw / 4 = 8.3 mm
Effective length of equivalent T-stub; leff = 2  e1A + (n1,1 - 1)  p1A = 290.0 mm
Moment resistance of plate; Mpl,1,Rd,u = (0.25  leff  tp2  fu,p) / M,u = 2.7 kNm
Mpl,2,Rd,u = Mpl,1,Rd,u = 2.7 kNm
Mode 1 plate failure; FRd,u,1 = (8  nw - 2  ew)  Mpl,1,Rd,u / (2  mw  nw - ew  (mw +
nw)) = 373.87 kN
Individual bolt resistance; Ft,Rd,u = k2  fu,bolt  As / M,u = 160.36 kN
Group bolt resistance; Ft,Rd,u = nb  Ft,Rd,u = 1282.91 kN
Mode 2 bolt and plate failure; FRd,u,2 = (2  Mpl,2,Rd,u + nw  Ft,Rd,u) / (mw + nw) = 665.05 kN
Mode 3 bolt failure; FRd,u,3 = Ft,Rd,u = 1282.91 kN
Minimum resistance; FRd,u,min = Min(FRd,u,1, FRd,u,2, FRd,u,3) = 373.87 kN
Utilisation; FEd1 / FRd,u,min = 0.241
PASS - Tying resistance of plate and bolts is greater than design force
Check 12: Tying resistance - Supported beam web
Web resistance; FRd,u = (tw,b  hp  fu,b) / M,u = 918.77 kN
Utilisation; FEd1 / FRd,u = 0.098
PASS - Supported beam web tying resistance is greater than design force
Check 14: Tying resistance - Supporting column web
Geometric properties; 1 = ((n1,1 - 1)  p1 - n1,1 / 2  d0) / df = 0.7
1 = p3 / df = 0.38
1 = d0 / df = 0.09
Web moment resistance; Mpl,Rd,u = fu  tw2 / (4  M,u) = 13.42 kNm/m
Web resistance; FRd,u = 8  Mpl,Rd,u / (1 - 1)  (1 + 1.5  (1 - 1)  (1 - 1))
= 315.85 kN
Utilisation; FEd1 / FRd,u = 0.285
PASS - Supporting column web tying resistance is greater than design force
;