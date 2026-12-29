[p401] C055 — Hollow-Section Roof Truss — SHS Members, S355

[p402] 1. Actions and Truss Analysis

[p403] 1a. Geometry

[p404] Pitch = 15.0°,  tan(15°) = 0.267949

[p405] Top-chord panels: 4 × 3500 mm = 14000 mm span

[p406] Joint coordinates (derived from pitch and panel geometry):

[p407] A: (0.0, 0.0) mm

[p408] B: (3500.0, 937.8) mm

[p409] C: (3751.0, 0.0) mm

[p410] D: (7000.0, 1875.6) mm

[p411] E: (10249.0, 0.0) mm

[p412] G: (10500.0, 937.8) mm

[p413] H: (14000.0, 0.0) mm

[p414] Bottom chord: AC = 3751, CE = 6498, EH = 3751 mm (as labelled)

[p415] Verification: 3751 + 6498 + 3751 = 14000 mm = 14000 mm ✓

[p416] Diagonal CD angle = arctan(1875.6/3249.0) = 30.0° to horizontal ✓

[p417] Member lengths:

[p418] AB: 3623.5 mm

[p419] BD: 3623.5 mm

[p420] DG: 3623.5 mm

[p421] GH: 3623.5 mm

[p422] AC: 3751.0 mm

[p423] CE: 6498.0 mm

[p424] EH: 3751.0 mm

[p425] BC: 970.8 mm

[p426] CD: 3751.5 mm

[p427] DE: 3751.5 mm

[p428] EG: 970.8 mm

[p429] 1b. Loading

[p430] Permanent: g_k = 0.75 + 0.15 = 0.90 kN/m²

[p431] Variable:  q_k = 0.60 kN/m² (Category H, BS EN 1991-1-1 UK NA)

[p432] Purlin span = 6.0 m

[p433] 1c. ULS combination (BS EN 1990 Eq 6.10a/b, UK NA)

[p434] Category H: ψ_0 = 0 (UK NA Table NA.A1.1)

[p435] Eq 6.10a: 1.35 × 0.90 + 1.5 × 0 × 0.60 = 1.215 kN/m²

[p436] Eq 6.10b: 0.925×1.35×0.9 + 1.5×0.6 = 1.124 + 0.900 = 2.024 kN/m²

[p437] Eq 6.10b governs: w_d = 2.024 kN/m²

[p438] Panel area (plan) = 3.5 × 6.0 = 21.0 m²

[p439] F_d = 2.024 × 21.0 = 42.50 kN (at B, D, G)

[p440] F_d/2 = 21.25 kN (at A, H)

[p441] 1d. Pin-jointed truss analysis

[p442] Pin support at A (Ax, Ay);  Roller at H (Hy only)

[p443] Reactions:

[p444] Ax = -0.00 kN (≈ 0)

[p445] Ay = 85.00 kN

[p446] Hy = 85.00 kN

[p447] Check: Ay + Hy = 170.01 kN = Total load = 170.01 kN ✓

[p448] Member forces (positive = tension, negative = compression):

[p449] Member     Force (kN)  Type

[p450] AB            -246.32  Compression

[p451] BD            -235.33  Compression

[p452] DG            -235.33  Compression

[p453] GH            -246.32  Compression

[p454] AC             237.93  Tension

[p455] CE             158.62  Tension

[p456] EH             237.93  Tension

[p457] BC             -41.05  Compression

[p458] CD              79.32  Tension

[p459] DE              79.32  Tension

[p460] EG             -41.05  Compression

[p461] 2. Material and Top-Chord Members

[p462] 2a. Material — S355 hot-finished hollow sections (EN 10210)

[p463] f_y = 355.0 MPa, f_u = 510.0 MPa (t ≤ 16 mm)

[p464] E = 210000.0 MPa, ε = 0.8136

[p465] γ_M0 = 1.0, γ_M1 = 1.0 (UK NA)

[p466] 2b. Top-chord member selection

[p467] Maximum top-chord compression: GH = -246.32 kN

[p468] Member length = 3623.5 mm, L_cr = 1.0 × 3623.5 = 3623.5 mm

[p469] Trial SHS sections for top chord:

[p470] Section          A mm²     λ̄      χ  N_b,Rd kN   Util% Class

[p471] 60×60×5           1050  2.195  0.187       69.9   352.6     1

[p472] 70×70×5           1250  1.845  0.258      114.6   214.9     1

[p473] 80×80×5           1470  1.581  0.340      177.6   138.7     1

[p474] 90×90×5           1670  1.379  0.429      254.1    97.0     1 ← SELECTED

[p475] 90×90×6.3         2050  1.403  0.416      303.1    81.3     1

[p476] 100×100×5         1870  1.222  0.516      342.6    71.9     1

[p477] 100×100×6.3       2310  1.238  0.506      415.3    59.3     1

[p478] 120×120×5         2270  1.003  0.664      534.9    46.0     1

[p479] 120×120×6.3       2810  1.015  0.655      653.2    37.7     1

[p480] Adopted top chord: 90×90×5 SHS, S355 (hot-finished)

[p481] A = 1670 mm², I = 197 cm⁴, i = 34.4 mm

[p482] Classification: c/t = (90-3×5)/5 = 15.0

[p483] Class 1 (limit 33ε = 26.8)

[p484] λ̄ = 1.379, χ = 0.429

[p485] N_b,Rd = 254.1 kN

[p486] N_Ed/N_b,Rd = 246.32/254.1 = 97.0%

[p487] 2c. Top-chord verification

[p488] AB: N_Ed = 246.32 kN, L_cr = 3623 mm, N_b,Rd = 254.1 kN → 97.0% ADEQUATE

[p489] BD: N_Ed = 235.33 kN, L_cr = 3623 mm, N_b,Rd = 254.1 kN → 92.6% ADEQUATE

[p490] DG: N_Ed = 235.33 kN, L_cr = 3623 mm, N_b,Rd = 254.1 kN → 92.6% ADEQUATE

[p491] GH: N_Ed = 246.32 kN, L_cr = 3623 mm, N_b,Rd = 254.1 kN → 97.0% ADEQUATE

[p492] 3. Bottom-Chord Members (Tension)

[p493] Maximum bottom-chord tension: EH = 237.93 kN

[p494] For tension, N_t,Rd = A × f_y / γ_M0 (no holes — fully welded)

[p495] Section          A mm²  N_t,Rd kN   Util%

[p496] 60×60×5           1050      372.8    63.8 ← SELECTED

[p497] 70×70×5           1250      443.8    53.6

[p498] 80×80×5           1470      521.9    45.6

[p499] 90×90×5           1670      592.9    40.1

[p500] 90×90×6.3         2050      727.8    32.7

[p501] 100×100×5         1870      663.9    35.8

[p502] 100×100×6.3       2310      820.0    29.0

[p503] 120×120×5         2270      805.9    29.5

[p504] 120×120×6.3       2810      997.5    23.9

[p505] Adopted bottom chord: 60×60×5 SHS, S355

[p506] A = 1050 mm², N_t,Rd = 372.8 kN, Util = 63.8%

[p507] 3b. Bottom-chord verification

[p508] AC: N_Ed = 237.93 kN (tension), N_t,Rd = 372.8 kN → 63.8% ADEQUATE

[p509] CE: N_Ed = 158.62 kN (tension), N_t,Rd = 372.8 kN → 42.6% ADEQUATE

[p510] EH: N_Ed = 237.93 kN (tension), N_t,Rd = 372.8 kN → 63.8% ADEQUATE

[p511] 4. Internal Members

[p512] Internal member forces:

[p513] BC: -41.05 kN (compression), L = 970.8 mm

[p514] CD: 79.32 kN (tension), L = 3751.5 mm

[p515] DE: 79.32 kN (tension), L = 3751.5 mm

[p516] EG: -41.05 kN (compression), L = 970.8 mm

[p517] Max internal compression: BC = -41.05 kN, L = 970.8 mm

[p518] Max internal tension: CD = 79.32 kN

[p519] 4a. Compression internal selection

[p520] BC: N_Ed = 41.05 kN, L_cr = 970.8 mm

[p521] Adopt: 60×60×5 SHS → λ̄ = 0.588, χ = 0.894, N_b,Rd = 333.4 kN, Util = 12.3% ADEQUATE

[p522] EG: N_Ed = 41.05 kN, L_cr = 970.8 mm

[p523] Adopt: 60×60×5 SHS → λ̄ = 0.588, χ = 0.894, N_b,Rd = 333.4 kN, Util = 12.3% ADEQUATE

[p524] 4b. Tension internal selection

[p525] CD: N_Ed = 79.32 kN (tension)

[p526] Adopt: 60×60×5 SHS → N_t,Rd = 372.8 kN, Util = 21.3% ADEQUATE

[p527] DE: N_Ed = 79.32 kN (tension)

[p528] Adopt: 60×60×5 SHS → N_t,Rd = 372.8 kN, Util = 21.3% ADEQUATE

[p529] 4c. Summary of adopted member sizes

[p530] Member   Section          A mm²   Force kN Type

[p531] AB       90×90×5           1670    -246.32 Comp

[p532] BD       90×90×5           1670    -235.33 Comp

[p533] DG       90×90×5           1670    -235.33 Comp

[p534] GH       90×90×5           1670    -246.32 Comp

[p535] AC       60×60×5           1050     237.93 Tens

[p536] CE       60×60×5           1050     158.62 Tens

[p537] EH       60×60×5           1050     237.93 Tens

[p538] BC       60×60×5           1050     -41.05 Comp

[p539] CD       60×60×5           1050      79.32 Tens

[p540] DE       60×60×5           1050      79.32 Tens

[p541] EG       60×60×5           1050     -41.05 Comp

[p542] 5. Serviceability

[p543] 5a. SLS loading

[p544] Category H: ψ_0 = 0 → characteristic combination = G_k + ψ_0 Q_k = G_k + 0

[p545] For deflection of roof truss, unfactored permanent + variable:

[p546] Using the characteristic combination (BS EN 1990 Cl 6.5.3):

[p547] w_SLS = g_k + q_k = 0.90 + 0.60 = 1.50 kN/m²

[p548] F_d,SLS = 1.50 × 21.0 = 31.50 kN (at B, D, G)

[p549] F_d,SLS/2 = 15.75 kN (at A, H)

[p550] 5b. SLS member forces

[p551] Scale factor = F_d,SLS / F_d,ULS = 31.50/42.50 = 0.7412

[p552] 5c. Virtual work deflection (unit-load method)

[p553] δ = Σ (F_i × f_i × L_i) / (E × A_i)

[p554] where F_i = SLS force, f_i = virtual force (unit load at midspan)

[p555] Virtual forces (unit load at D):

[p556] AB: f = -1.931852 kN/kN

[p557] BD: f = -1.931852 kN/kN

[p558] DG: f = -1.931852 kN/kN

[p559] GH: f = -1.931852 kN/kN

[p560] AC: f = 1.866025 kN/kN

[p561] CE: f = 1.866025 kN/kN

[p562] EH: f = 1.866025 kN/kN

[p563] BC: f = -0.000000 kN/kN

[p564] CD: f = -0.000000 kN/kN

[p565] DE: f = -0.000000 kN/kN

[p566] EG: f = -0.000000 kN/kN

[p567] Member    F_SLS   f_virt     L mm   A mm²     δ_i mm

[p568] AB      -182.56  -1.9319   3623.5    1670      3.644

[p569] BD      -174.42  -1.9319   3623.5    1670      3.481

[p570] DG      -174.42  -1.9319   3623.5    1670      3.481

[p571] GH      -182.56  -1.9319   3623.5    1670      3.644

[p572] AC       176.34   1.8660   3751.0    1050      5.598

[p573] CE       117.56   1.8660   6498.0    1050      6.465

[p574] EH       176.34   1.8660   3751.0    1050      5.598

[p575] BC       -30.43  -0.0000    970.8    1050      0.000

[p576] CD        58.79  -0.0000   3751.5    1050     -0.000

[p577] DE        58.79  -0.0000   3751.5    1050     -0.000

[p578] EG       -30.43  -0.0000    970.8    1050      0.000

[p579] Total midspan deflection δ = 31.91 mm

[p580] Limit: span/300 = 14000/300 = 46.7 mm

[p581] SLS deflection                          68.4%  ADEQUATE

[p582] 6. Summary

[p583] Summary Table

[p584] Top chord (90×90×5 SHS)        compression    97.0%  ADEQUATE

[p585] Bottom chord (60×60×5 SHS)     tension        63.8%  ADEQUATE

[p586] BC (60×60×5 SHS)             compression    12.3%  ADEQUATE

[p587] CD (60×60×5 SHS)             tension        21.3%  ADEQUATE

[p588] DE (60×60×5 SHS)             tension        21.3%  ADEQUATE

[p589] EG (60×60×5 SHS)             compression    12.3%  ADEQUATE

[p590] SLS deflection                             68.4%  ADEQUATE

[p591] All members ADEQUATE. Detailed joint design outside task scope.

[p592] References

[p593] BS EN 1990:2002 + UK NA — Eq 6.10a/b, Table NA.A1.1

[p594] BS EN 1991-1-1:2002 + UK NA — Table NA.3, Category H

[p595] EN 1993-1-1:2005 + UK NA — Table 5.2, Cl 6.2.3, 6.2.4, 6.3.1

[p596] EN 1993-1-1 Table 6.1, 6.2 — Buckling curves (curve a for hot-finished SHS)

[p597] EN 10210 — Hot-finished structural hollow sections

[p598] SCI P363 — Section properties for hollow sections

[p599] 