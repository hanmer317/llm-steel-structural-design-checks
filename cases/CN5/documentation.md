> Figures are omitted from this repository release. This is a newly constructed study case with no published original to consult. The textual problem statement and reference-solution extraction are supplied here. Refer to the authors for the original report or any diagram information not established by the text.

**Source**

This is a newly constructed study case. The supplied reference report was prepared using Tekla Tedds.

# CN5 Bearing-type column splice with external ﬂange cover plates

## Problem statement

Two 305 x 305 x 118 UKC column lengths in S355 are spliced with their ends prepared for full contact in bearing. External flange cover plates, 15 mm thick, are bolted to each flange with preloaded M20 class 8.8 bolts. The slip factor is 0.2 for class D surfaces. Each flange plate has two bolts across its width at 150 mm gauge and 30 mm edge distances, with three rows on each side of the joint at 90 mm pitch. The longitudinal end distances are 75 mm on the plate and 60 mm on the column. Web cover plates, 10 mm thick, have two rows of two M20 class 8.8 bolts on each side of the joint: pitch 75 mm, gauge 100 mm, column end distance 40 mm, plate end distance 35 mm and transverse edge distance 35 mm. At ULS, NEd = 1500 kN in compression, including NEd,G = 900 kN from permanent actions, and MEd = 260 kNm. At SLS, the axial compression is 1100 kN, including 700 kN from permanent actions, and the moment is 145 kNm. The accidental-limit-state tying force is 300 kN. Verify the specified splice.

## Supplied reference solution text

[PDF PAGE 1]
Steel design question set · Connections
CN5  Bearing-type column splice with external ﬂange cover plates
Problem statement
Two 305 x 305 x 118 UKC column lengths (S355) are spliced with the upper and lower column ends
prepared for full contact in bearing. External ﬂange cover plates 15 mm thick are bolted to each
ﬂange with preloaded M20 class 8.8 bolts (slip factor 0.2, class D surfaces): 2 bolts across each
ﬂange at 150 mm gauge (edge distance 30 mm) and 3 rows on each side of the joint at 90 mm pitch
(end distance 75 mm on the plate, 60 mm on the column). Web cover plates 10 mm thick are bolted
with 2 rows of 2 No. M20 8.8 bolts on each side (pitch 75 mm, gauge 100 mm, end distances 40 mm
on the column and 35 mm on the plate, edge distance 35 mm). The splice carries: ULS design axial
compression NEd = 1500 kN with NEd,G = 900 kN from permanent actions only, design moment
MEd = 260 kNm; SLS axial force 1100 kN (700 kN permanent) with moment 145 kNm; and an
accidental-limit-state tying force of 300 kN. Check the splice, including net tension in the ﬂange cover
plates, bolt slip at SLS and tying resistance.
Design basis
BS EN 1993-1-1 and BS EN 1993-1-8 with their UK National Annexes, using the partial factors given
in the National Annexes.
Similar source cases: C025, C026
Solution
The Tekla Tedds calculation report on the following pages is the answer to this question.

[PDF PAGE 2]
STEEL COLUMN SPLICE DESIGN (EN1993)
In accordance with EN1993-1-1:2005 incorporating Corrigenda February 2006 and April 2009, and
EN1993-1-8:2005 incorporating Corrigenda December 2005, September 2006 and July 2009, and the UK
National Annex.
Tedds calculation version 1.0.02
Design summary
Overall design status; PASS
Overall design utilisation; 0.742
Description Unit Design Resistance Utilisation Result
Flange plate kN 376.7 835.3 0.451 PASS
Flange plate bolt group kN 376.7 564.5 0.667 PASS
Flange plate slip resist. kN 111 149.7 0.742 PASS
Flange plate min. resist. kN 375 1129 0.332 PASS
Tying resistance kN 150 641.5 0.234 PASS
Splice details
Splice type CoverPlates
Bearing type Bearing
Cover plates External flange plates
Design forces
Design moment MEd = 260 kNm
Design axial force NEd = 1500 kN
Design axial permanent force NEd,G = 900 kN

[PDF PAGE 3]
Serviceability forces
Serviceability moment MEd,ser = 145 kNm
Serviceability axial force NEd,ser = 1100 kN
Serviceability axial permanent force NEd,g,ser = 700 kN
Tying force
Tying force NEd,u = 300 kN
Partial factors
Resistance of cross-section M0 = 1.00
Resistance of members to instability M1 = 1.00
Cross-sections in tension to fracture M2,c = 1.10
Resistance of bolts and welds M2,b = 1.25
Slip resistance M3 = 1.25
Slip resistance at serviceability M3,ser = 1.10
Structural integrity M,u = 1.10
Upper column details
Section name UC 305x305x118
Steel grade S355
Yield strength fy,uc = 345 N/mm2
Ultimate strength fu,uc =470 N/mm2
Section height huc = 314.5 mm
Section width buc = 307.4 mm
Flange thickness tf,uc = 18.7 mm
Web thickness tw,uc = 12 mm
Lower column details
Section name UC 305x305x118
Steel grade S355
Yield strength fy,lc = 345 N/mm2
Ultimate strength fu,lc =470 N/mm2
Section height hlc = 314.5 mm
Section width blc = 307.4 mm
Flange thickness tf,lc = 18.7 mm
Web thickness tw,lc = 12 mm

[PDF PAGE 4]
Flange plate details
Plate height hfp = 630 mm
Plate width bfp,ext = 210 mm
Plate thickness tfp = 15 mm
Plate grade S275
Yield strength fy,fp = 275 N/mm2
Ultimate strength fu,fp = 410 N/mm2
Web plate details
Plate height hwp = 300 mm
Plate width bwp = 170 mm
Plate thickness twp = 10 mm
Plate grade S275
Yield strength fy,wp = 275 N/mm2
Ultimate strength fu,wp = 410 N/mm2
Flange bolt details
Number of bolt rows n1,fp = 3
Bolt size M20
Bolt grade 8.8
Yield strength fyb,fp = 640 N/mm2
Ultimate strength fub,fp = 800 N/mm2
End distance in plate e1,fp = 75 mm
End distance in column e1,cf = 60 mm
Edge distance in plate e2,fp = 30 mm
Bolt pitch p1,fp = 90 mm
Bolt gauge p2,fp = 150 mm

[PDF PAGE 5]
Web bolt details
Number of bolt rows n1,wp = 2
Bolt size M20
Bolt grade 8.8
Yield strength fyb,wp = 640 N/mm2
Ultimate strength fub,wp = 800 N/mm2
End distance in plate e1,wp = 35 mm
End distance in column e1,cw = 40 mm
Edge distance in plate e2,wp = 35 mm
Bolt pitch p1,wp = 75 mm
Bolt gauge p2,wp = 100 mm
Flange cover plates - Check for net tension
Size of lever arm; hl = huc = 314.5 mm
Check for net tension; MEd > NEd,G  hl/2; (Net tension)
Design net tension; NEd,net = MEd/hl - NEd,G/2 = 376.71 kN
Check for significant net tension; NEd,net / (tf,uc  buc fy,uc) > 0.1; (Significant net tension)
Serviceability net tension; NEd,net,ser = MEd,ser/hl - NEd,g,ser/2 = 111.05 kN
Net tension occurs. Significant net tension so preloaded bolts should be used.
Flange cover plates - Resistance of plates
Gross area of plate to 1 flange; Afp = bfp,ext  tfp = 3150 mm2
Net area of plate to 1 flange; Afp,net = Afp - 2  tfp  d0,fp = 2490 mm2
Net area of plate to subject to shear; Afp,nv = 2  tfp  (e1,fp + (n1,fp - 1)  p1,fp - (n1,fp - 0.5)  d0,fp) =
6000 mm2
Net area of plate to subject to tension; Afp,nt = tfp  (2  e2,fp - d0,fp) = 570 mm2
Tension resistance of gross area; Npl,Rd = Afp  fy,fp / M0 = 866.25 kN
Tension resistance of net area; Nu,Rd = 0.9  Afp,net  fu,fp / M2,c = 835.28 kN
Block tearing resistance; Nbt,Rd = fu,fp  Afp,nt / M2,c + fy,fp  Afp,nv / ((3)  M0) = 1165.08
kN
Overall tension resistance; Nt,Rd = Min(Npl,Rd, Nu,Rd, Nbt,Rd) = 835.28 kN
Utilisation; NEd,net / Nt,Rd = 0.451
PASS - Plate resistance is greater than net tension.
Flange cover plates - Bolt group
Flange plate bearing strength; fu,fp  tfp = 6150 kN/m
Column flange bearing strength; fu,uc  tf,uc = 8789 kN/m
Critical section for bearing; flange plate
Bolt shear area; As,fp = 245.0 mm2
Shear area factor; v,fp = 0.6
Bolt bearing factors; b,fp = Min(e1,fp/(3  d0,fp), p1,fp/(3  d0,fp) - 1/4, fub,fp/fu,fp, 1.0) =
1
k1,fp = Min(2.8  e2,fp/d0,fp - 1.7, 1.4  p2,fp/d0,fp - 1.7, 2.5) =
2.12
Shear resistance of single bolt; Fv,Rd = v,fp  fub,fp  As,fp / M2,b = 94.08 kN
Bearing resistance of single bolt; Fb,Rd = k1,fp  b,fp  fu,fp  db,fp  tfp / M2,b = 208.43 kN
Design resistance of bolt group; FRd,fp = 2  n1,fp  Min(Fv,Rd, Fb,Rd) = 564.48 kN

[PDF PAGE 6]
Utilisation; NEd,net / FRd,fp = 0.667
PASS - Bolt group resistance is greater than net tension.
For Preloaded bolts:
Number of friction surfaces; ns = 1
k factor for bolt holes; ks = 1.0
Slip factor;  = 0.2
Preloading force; Fp,C = 0.7  fub,fp  As,fp = 137.2 kN
Design slip resistance; Fs,Rd,ser = 2  n1,fp  ks  ns   / M3,ser  Fp,C = 149.67 kN
Utilisation; Abs(NEd,net,ser) / Fs,Rd,ser = 0.742
PASS - Slip resistance is greater than serviceability tension.
Minimum resistance
Minimum plate resistance Npl,Rd,min = 2  Afp  fy,fp / M0 = 1732.5 kN
Minimum bolt group resistance Nb,Rd,min = 2  FRd,fp = 1128.96 kN
Overall minimum resistance NRd,min = Min(Npl,Rd,min, Nb,Rd,min) = 1128.96 kN
Utilisation; 0.25  NEd / NRd,min = 0.332
PASS - Minimum resistance is greater than design force.
Tying resistance
Flange plates
Tension resistance of gross area; Npl,Rd,u = Afp  fy,fp / M,u = 787.5 kN
Tension resistance of net area; Nu,Rd,u = 0.9  Afp,net  fu,fp / M,u = 835.28 kN
Block tearing resistance; Nbt,Rd,u = fu,fp  Afp,nt / M,u + fy,fp  Afp,nv / ((3)  M,u) =
1078.48 kN
Overall tension resistance; Nt,Rd,u = Min(Npl,Rd,u, Nu,Rd,u, Nbt,Rd,u) = 787.5 kN
Utilisation; NEd,u / (2  Nt,Rd,u) = 0.190
Bolt group
Shear resistance of single bolt; Fv,Rd,u = v,fp  fub,fp  As,fp / M,u = 106.91 kN
Bearing resistance of single bolt; Fb,Rd,u = k1,fp  b,fp  fu,fp  db,fp  tfp / M,u = 236.85 kN
Design resistance of bolt group; FRd,fp,u = 2  n1,fp  Min(Fv,Rd,u, Fb,Rd,u) = 641.45 kN
Utilisation; NEd,u / (2  FRd,fp,u) = 0.234
PASS - Tying resistance is greater than design force.