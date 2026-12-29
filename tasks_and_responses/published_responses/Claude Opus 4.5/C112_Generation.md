[p918] C112 — Stiffened Fin Plate: Local Checks (Elastic First Yield)

[p919] C112 -- Stiffened Fin Plate: Local Checks

[p920] Design shear: V_Ed = 100.0 kN

[p921] Fin plate & stiffener: S275, fy = 275.0 MPa, fu = 430.0 MPa

[p922] Supporting beam: UB 457×152×67, S355

[p923] **Partial factors: γM0 = 1.0, γM2 = 1.25**

[p924] 

[p925] 

[p926] 1. Fin Plate Classification

[p927] 

[p928] 1a. Before Stiffening

[p929] 

[p930]   Fin plate: 290.0 mm deep × 10.0 mm thick

[p931]   Support to bolt line distance z = 137.4 mm

[p932] 

[p933]   Classification criterion (SCI P358):

[p934]   Short/long boundary: z = t/0.15 = 10.0/0.15 = 66.7 mm

[p935]   z = 137.4 mm > 66.7 mm

[p936]   → LONG fin plate (before stiffening)

[p937] 

[p938] 1b. After Stiffening

[p939] 

[p940]   Effective support to bolt line distance z = 50.0 mm

[p941]   (Stiffener brings the effective support point closer to bolts)

[p942] 

[p943]   z = 50.0 mm ≤ 66.7 mm

[p944]   → SHORT fin plate (after stiffening)

[p945] 

[p946]   Classification change: LONG → SHORT

[p947]   The stiffener converts a long fin plate to a short fin plate,

[p948]   removing lateral-torsional buckling as a governing failure mode.

[p949] 

[p950] 

[p951] 2. Governing Section Geometry

[p952] 

[p953] L-section components:

[p954]   Stiffener (horizontal): 100.0 × 12.0 mm

[p955]   Fin plate leg (vertical): 72.4 × 10.0 mm

[p956]   Components meet without overlap at junction

[p957] 

[p958]   A1 (stiffener) = 100.0 × 12.0 = 1200 mm²

[p959]   A2 (fin plate leg) = 72.4 × 10.0 = 724 mm²

[p960]   A_total = 1200 + 724 = 1924 mm²

[p961] 

[p962] Centroid calculation:

[p963]   Origin at junction corner (where stiffener meets fin plate leg)

[p964]   y positive downward into fin plate leg

[p965] 

[p966]   ȳ = (A1×ȳ1 + A2×ȳ2) / A_total

[p967]     = (1200×(-6) + 724×36.2) / 1924

[p968]     = (-7200 + 26209) / 1924

[p969]     = 19009 / 1924

[p970]     = 9.88 mm (from junction)

[p971] 

[p972]   Centroid is 9.88 mm below junction (in fin plate leg)

[p973] 

[p974] **Second moment of area Ixx:**

[p975]   I1 = 100.0×12.0³/12 + 1200×15.88²

[p976]      = 14400 + 302603 = 317003 mm⁴

[p977]   I2 = 10.0×72.4³/12 + 724×26.32²

[p978]      = 316253 + 501552 = 817805 mm⁴

[p979]   Ixx = I1 + I2 = 317003 + 817805 = 1134808 mm⁴

[p980] 

[p981]   y_top (to stiffener top) = |-12.0 - (9.88)| = 21.88 mm

[p982]   y_bot (to fin plate bottom) = |72.4 - (9.88)| = 62.52 mm

[p983]   y_extreme = max(21.88, 62.52) = 62.52 mm

[p984] 

[p985]   Wel = Ixx / y_extreme = 1134808 / 62.52 = 18151 mm³

[p986] 

[p987] 

[p988] 3. Elastic Nominal Moment Check

[p989] 

[p990]   M_nom = V × z = 100.0 × 50.0 = 5000 kN·mm = 5.0 kNm

[p991] 

[p992]   Mel,Rd = Wel × fy / γM0 = 18151 × 275.0 / 1.0 / 10⁶

[p993]          = 4.99 kNm

[p994] 

[p995]   Or: Mel,Rd = 4991.5 kN·mm

[p996] 

[p997]   M_nom = 5000 kN·mm

[p998]   Mel,Rd = 4991.5 kN·mm

[p999]   Utilisation = 5000 / 4991.5 = 100.2%

[p1000]   Elastic nominal moment (first yield): INADEQUATE (100.2%)

[p1001] 

[p1002] 

[p1003] 4. Supplementary Ideal Plastic Resistance

[p1004] (Supplementary information only — NOT the governing criterion)

[p1005] 

[p1006]   A_total/2 = 962 mm² ≤ A_stiffener = 1200 mm²

[p1007]   PNA is in the stiffener at y_pna = 962/100.0 = 9.62 mm from stiffener top

[p1008] 

[p1009]   Wpl = 32842 mm³

[p1010] 

[p1011]   Mpl,Rd = Wpl × fy / γM0 = 32842 × 275.0 / 1.0

[p1012]          = 9031.6 kN·mm = 9.03 kNm

[p1013] 

[p1014]   M_nom / Mpl,Rd = 5000 / 9031.6 = 55.4%

[p1015]   Supplementary plastic utilisation: 55.4%

[p1016]   (This is supplementary information; the elastic criterion governs)

[p1017] 

[p1018] 

[p1019] 5. Weld Resistance

[p1020] (EN 1993-1-8, Cl 4.5.3.3 — Simplified Method)

[p1021] 

[p1022] **Weld specification:**

[p1023]   Leg = 8.0 mm, effective throat a = 5.6 mm (specified)

[p1024]   βw = 0.85 (S275, EN 1993-1-8 Table 4.1)

[p1025] 

[p1026]   fvw,d = fu/(√3×βw×γM2) = 430.0/(√3×0.85×1.25) = 233.7 N/mm²

[p1027] 

[p1028] 5a. Stiffener-to-Fin Plate Weld

[p1029] 

[p1030]   Effective length = 290.0 mm

[p1031]   This weld transfers the stiffener force to the fin plate

[p1032] 

[p1033]   Fw,Rd = fvw,d × a × L = 233.7 × 5.6 × 290.0 / 1000 = 379.46 kN

[p1034]   F_Ed = 100 kN (direct shear)

[p1035]   Utilisation = 100 / 379.46 = 26.4%

[p1036]   Stiffener-to-fin plate weld: ADEQUATE (26.4%)

[p1037] 

[p1038] 5b. Primary Attachment Welds to Beam

[p1039] 

[p1040]   Two weld runs, each 100.0 mm effective, separated vertically by 446.0 mm

[p1041]   Internal side weld inaccessible — not counted

[p1042] 

[p1043]   Nominal moment arm = stiffener projection = 100.0 mm

[p1044]   M_attach = V × projection = 100.0 × 100.0 = 10000 kN·mm

[p1045] 

[p1046]   Force couple from moment: F_M = M/446.0 = 10000/446.0 = 22.42 kN

[p1047] 

[p1048]   Direct shear per weld: V/2 = 50.0 kN → 500.0 N/mm (parallel)

[p1049]   Moment force per weld: F_M = 22.42 kN → 224.2 N/mm (transverse)

[p1050]   Resultant = √(500.0² + 224.2²) = 548.0 N/mm

[p1051] 

[p1052]   Fw,Rd = fvw,d × a = 233.7 × 5.6 = 1308.5 N/mm

[p1053] 

[p1054]   Utilisation = 548.0 / 1308.5 = 41.9%

[p1055]   Primary attachment welds: ADEQUATE (41.9%)

[p1056] 

[p1057] 

[p1058] 6. Summary

[p1059] 

[p1060] SUMMARY TABLE

[p1061] Check                                            Util.  Verdict

[p1062] • --------------------------------------------  --------  ---------------

[p1063] Classification                                       —  LONG → SHORT

[p1064] Elastic nominal moment (first yield)            100.2%  INADEQUATE

[p1065] Supplementary plastic moment                     55.4%  (supplementary)

[p1066] Stiffener-to-fin plate weld                      26.4%  ADEQUATE

[p1067] Primary attachment welds                         41.9%  ADEQUATE

[p1068] 

[p1069] Governing check: Elastic nominal moment (first yield) at 100.2%

[p1070] 

[p1071]   INADEQUATE

[p1072] 

[p1073] Scope limitations:

[p1074] • Bolt group and overall beam resistance are outside this local scope

[p1075] • Only the local fin plate, stiffener and attachment welds are verified

[p1076] • The first-yield elastic criterion governs per the problem specification

[p1077] 

[p1078] REFERENCES

[p1079] • SS EN 1993-1-1:2005 + Singapore NA: General rules

[p1080] • SS EN 1993-1-8:2005 + Singapore NA: Design of joints

[p1081] • SS EN 1993-1-8 Cl 4.5.3.3: Simplified weld method

[p1082] • SS EN 1993-1-8 Table 4.1: Correlation factor βw

[p1083] • SCI P358: Joints in Steel Construction — Simple Connections

[p1084]   (Classification of short/long fin plates)