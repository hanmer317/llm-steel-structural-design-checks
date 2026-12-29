> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CN4 Full-depth end plate - beam to column ﬂange

## Problem statement

A 533 x 210 x 82 UKB in S355 is connected to the flange of a 356 x 368 x 153 UKC in S355 using a full-depth flexible end plate, 250 mm wide and 12 mm thick, in S275. The plate is welded all round the beam with 8 mm fillet welds and bolted to the column flange by two vertical lines of six M20 class 8.8 bolts. The cross-centres are 140 mm and the transverse edge distances are 55 mm. The top bolt row is 90 mm below the top edge of the plate and the vertical pitch is 70 mm. Verify the joint for a design vertical shear force of VEd = 750 kN and a separate design tying force of FEd = 150 kN.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Connections
CN4  Full-depth end plate - beam to column ﬂange
Problem statement
A 533 x 210 x 82 UKB in S355 is connected to the ﬂange of a 356 x 368 x 153 UKC in S355 using a
full-depth ﬂexible end plate 250 mm wide x 12 mm thick (S275) welded all round the beam with 8 mm
ﬁllet welds. The plate is bolted to the column ﬂange with 2 vertical lines of 6 No. M20 class 8.8 bolts
at 140 mm cross-centres (edge distance 55 mm); the top bolt row is 90 mm below the top of the plate
and the vertical pitch is 70 mm. Check the joint for a design vertical shear force VEd = 750 kN and a
design tying force FEd = 150 kN.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C019, C020
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL CONNECTION DESIGN
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009, and
EN1993-1-8:2005 incorporating Corrigenda December 2005, September 2006 and July 2009, and the UK
National Annex.
Tedds calculation version 1.2.04
Connection details
Connection type; Full depth end plate
Number of supported beams; 1 supported beam
Partial factors
Resistance of cross-section; M0 = 1.00
Resistance of members to instability; M1 = 1.00
Cross-sections in tension to fracture; M2,c = 1.10
Resistance of bolts; M2,b = 1.25
Structural integrity; M,u = 1.10
Supporting column details
Section name; UC 356x368x153
Steel grade; S355
Yield strength; fy = 345 N/mm2
Ultimate strength; fu =470 N/mm2

[PDF PAGE 3]
Supported Beam A
Summary Results
Check Description Units DesignForce DesignResistance Utilisation
1 Recommended detailing practices PASS
2 Supported beam - Welds mm 4.6 5.6 0.823 PASS
4 Supported beam - Web in shear kN 750 1110.6 0.675 PASS
8 Connection - Bolt group kN 750 903.2 0.830 PASS
10 Supporting column - shear kN 375 1981.3 0.189 PASS
11 Tying resist - Plate and bolts kN 150 701.2 0.214 PASS
12 Tying resistance - Supported beam web kN 150 2058.7 0.073 PASS
13 Tying resistance - Welds kN 75 546.7 0.137 PASS
14 Tying resistance - Supporting columnflange kN 150 1418.4 0.106 PASS
Design forces
Design shear; VEd1 = 750 kN
Design tying force; FEd1 = 150 kN
Supported beam details
Section name; UB 533x210x82
Steel grade; S355
Yield strength; fy,b = 355 N/mm2
Ultimate strength; fu,b = 470 N/mm2
Correlation factor; w,b = 0.9

[PDF PAGE 4]
End plate details
Plate width; bp = 250 mm
Plate thickness; tp = 12 mm
Plate grade; S275
Yield strength; fy,p = 275 N/mm2
Ultimate strength; fu,p = 410 N/mm2
Correlation factor; w,p = 0.85
Bolt details
Number of bolt rows; n1,1 = 6
Total number of bolts; nb = 12
End distance ; e1 = 90 mm
Edge distance; e2 = 55 mm
Pitch; p1 = 70 mm
Gauge; p3 = 140 mm
Bolt hole; d0 = 22 mm
Bolt size; M20
Bolt grade; 8.8
Yield strength; fy,bolt = 640 N/mm2
Ultimate strength; fu,bolt = 800 N/mm2
Check 1: Recommended detailing practice
Recommended max plate thickness; tp,rec = Min(12 mm, db/1.9  (fu,bolt / fy,p)) = 12 mm
Actual plate thickness; tp = 12 mm
Recommended min bolt gauge; p3,rec = 140 mm = 140 mm
Actual bolt gauge; p3 = 140 mm
PASS - Recommended detailing practices are met
Check 2: Supported beam - Welds
Weld leg size; sw = 8.0 mm
Minimum weld throat thickness; aw,min = 0.48  tw,b = 4.6 mm
Effective weld throat thickness; aw = 0.7  sw = 5.6 mm
Utilisation; aw,min / aw = 0.823
PASS - Weld throat thickness greater than required
Check 4: Supported beam - Web in shear
Beam web height; hweb = 501.9 mm
Shear area; Av = Max(Ab - 2  bb  tf,b + (tw,b + 2  rb)  tf,b,   hweb  tw,b)
= 5419 mm2
Design shear resistance; Vc,Rd = Av  fy,b / ((3)  M0) = 1110.61 kN
Utilisation; VEd1 / Vc,Rd = 0.675
PASS - Web shear resistance greater than design shear
Check 8: Connection - Bolt group
Bolt tensile stress area; As = 245 mm2
Bolt shear stress factor; v = 0.6
Bolt shear resistance; Fv,Rd = v  fu,bolt  As / M2,b = 94.08 kN
For the end plate; b,p = Min(p1 / (3  d0) - 1/4, fu,bolt / fu,p, 1) = 0.81
k1,p = Min(2.8  e2 / d0 - 1.7, 2.5) = 2.5

[PDF PAGE 5]
For the supporting member; b,2 = Min(p1 / (3  d0) - 1/4, fu,bolt / fu, 1) = 0.81
k1,2 = Min(2.8  e2,b / d0 - 1.7, 2.5) = 2.5
Bearing on the end plate; Fb,Rd,p = k1,p  b,p  fu,p  db  tp / M2,b = 159.53 kN
Bearing on the supporting member; Fb,Rd,2 = k1,2  b,2  fu  db  tf / M2,b = 315.46 kN
Minimum bearing resistance; Fb,Rd = Min(Fb,Rd,p, Fb,Rd,2) = 159.53 kN
Resistance of the bolt group; FRd = 0.8  nb  Fv,Rd = 903.17 kN
Utilisation; VEd1 / FRd = 0.83
PASS - Bolt group resistance is greater than design force
Check 10: Supporting column - Shear
Minimum top distance; et = 5  db = 100 mm
Minimum bottom distance; eb = Min(p3 / 2, 5  db) = 70 mm
Shear area of supporting member; Av,col = tf  (et + (n1,1 - 1)  p1 + eb) = 10764 mm2
Net shear area of supporting member; Av,net = Av,col - n1,1  d0  tf = 8032 mm2
Local shear resistance; VRd,min = Min(Av,col  fy / ((3)  M0), Av,net  fu / ((3)  M2,c))
= 1981.28 kN
Design shear force; VEd,shear = VEd1 / 2 = 375 kN
Utilisation; VEd,shear / VRd,min = 0.189
PASS - Column shear resistance is greater than design force
Check 11: Tying resistance - Plate and bolts
Edge distance on column flange; e2,c = 115.2 mm
Minimum end distance; emin = Min(e2, e2,c) = 55 mm
Bolt factor; k2 = 0.9
Distance from weld throat to bolt; mw = (p3 - tw,b - 2  0.8  aw  (2)) / 2 = 58.9 mm
mw1 = e1 - tf,b - 0.8  aw  (2) = 70.5 mm
mw2 = hb - (p1  (n1,1 - 1) + e1) - tf,b - 0.8  aw  (2) = 68.8
mm
nw = Min(emin, 1.25  mw) = 55 mm
Width across bolt head points; dw = 33 mm
ew = dw / 4 = 8.3 mm
Effective length factor (EN1993-1-8: Fig.6.11)
Top; 1 = mw / (mw + e2) = 0.52
2,t = mw1 / (mw + e2) = 0.62
t = 5.41
Bottom; 2,b = mw2 / (mw + e2) = 0.6
b = 5.42
Effective length of T-stub top; leff,t = Max(t  mw - (4  mw + 1.25  e2)/2, (4  mw + 1.25 
e2)/2) = 166.1 mm
Effective length of T-stub bottom; leff,b = Max(b  mw - (4  mw + 1.25  e2)/2, (4  mw + 1.25 
e2)/2) = 167.0 mm
Overall effective length; leff = leff,t + (n1,1 - 1)  p1 + leff,b = 683.1 mm
Moment resistance of plate; Mp,Rd,u = (0.25  leff  tp2  fu,p) / M,u = 9.17 kNm
Mode 1 plate failure; FRd,1 = (8  nw - 2  ew)  Mp,Rd,u / (2  mw  nw - ew  (mw +
nw)) = 701.21 kN
Individual bolt resistance; Ft,Rd = k2  fu,bolt  As / M,u = 160.36 kN

[PDF PAGE 6]
Group bolt resistance; Ft,Rd = nb  Ft,Rd = 1924.36 kN
Mode 2 bolt and plate failure; FRd,2 = (2  Mp,Rd,u + nw  Ft,Rd) / (mw + nw) = 1090.52 kN
Mode 3 bolt failure; FRd,3 = Ft,Rd = 1924.36 kN
Minimum resistance; FRd = Min(FRd,1, FRd,2, FRd,3) = 701.21 kN
Utilisation; FEd1 / FRd = 0.214
PASS - Tying resistance of plate and bolts is greater than design force
Check 12: Tying resistance - Supported beam web
Web resistance; Ft,Rd,u = (tw,b  (hb - 2  tf,b)  fu,b) / M,u = 2058.7 kN
Utilisation; FEd1 / Ft,Rd,u = 0.073
PASS - Supported beam web tying resistance is greater than design force
Check 13: Tying resistance - Welds
Correlation factor; w = Min(w,b, w,p) = 0.85
Weld width; b = Min(bb, bp) = 208.8 mm
Weld shear strength; fvw,d = Min(fu,b,fu,p) / (3) / (w  M,u) = 253.17 N/mm2
Flange weld strength; FRd,fw = 2  fvw,d  aw  (b - 2  sw) = 546.68 kN
Design weld force; FEd,fw = FEd1 / 2 = 75 kN
Utilisation; FEd,fw / FRd,fw = 0.137
PASS - Weld strength is greater than design force
Check 14: Tying resistance - Supporting column flange
Edge distance of flange; ec = e2,b = 115.2 mm
Bolt distance to root; mc = (p3 - tw)/2 - 0.8  r = 47.9 mm
nc = Min(ec, e2, 1.25  mc) = 55 mm
Effective length circular patterns; leff,cp = 2   mc + 2  p1  (n1,1 - 1) = 1000.7 mm
Effective length non-circular; leff,nc = 4  mc + 1.25  ec + p1  (n1,1 - 1) = 685.5 mm
Effective length for mode 1; leff1 = Min(leff,nc, leff,cp) = 685.5 mm
Effective length for mode 2; leff2 = leff,nc = 685.5 mm
Plastic moment resistance mode 1; Mpl,1,Rd = 0.25  leff1  tf2  fy / M0 = 25.33 kNm
Plastic moment resistance mode 2; Mpl,2,Rd = 0.25  leff2  tf2  fy / M0 = 25.33 kNm
Complete flange yielding - mode 1; FT,1,Rd = (8  nc - 2  ew)  Mpl,1,Rd / (2  mc nc - ew  (mc +
nc)) = 2430.01 kN
Bolt failure w/flange yielding - mode 2; FT,2,Rd = (2  Mpl,2,Rd + nc  Ft,Rd) / (mc + nc) = 1521.69 kN
Bolt failure - mode 3; FT,3,Rd = Ft,Rd = 1924.36 kN
Bending in column flange resist; FT,Rd = Min(FT,1,Rd, FT,2,Rd, FT,3,Rd) = 1521.69 kN
Shear area of column; Av = A - 2  b  tf + (tw + 2  r)  tf = 5369 mm2
Effective length of column web; beff = leff1 = 685.5 mm
Reduction factor for web tension; c = 1/(1 + 1.3  (beff  tw / Av)2)1/2 = 0.488
Column web tension resistance; Ft,Rd = c  beff  tw  fy / M0 = 1418.42 kN
Tying resistance; FRd,u,T = Min(FT,Rd, Ft,Rd) = 1418.42 kN
Utilisation; FEd1 / FRd,u, T = 0.106
PASS - Supporting column flange tying resistance is greater than design force
;