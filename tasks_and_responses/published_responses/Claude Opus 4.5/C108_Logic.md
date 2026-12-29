[p450] Task 74 — C108: Non-Bearing Column Splice

[p451] 

[p452] Verification Route

[p453] Verify non-bearing column splice connecting 203 x 203 x 60 UKC (upper) to 254 x 254 x 89 UKC (lower). S355. External flange + web cover plates. M24 class 8.8 bolts, 26mm holes, threads in shear. EN 1993-1-8.

[p454] 

[p455] Design Data

[p456] Parameter

[p457] Value

[p458] Upper column

[p459] 203 x 203 x 60 UKC, S355

[p460] Lower column

[p461] 254 x 254 x 89 UKC, S355

[p462] Flange plates

[p463] 690 x 210 x 12 mm S355

[p464] Web plates

[p465] 350 x 150 x 8 mm S355 (each side)

[p466] Flange packs

[p467] 340 x 210 x 25 mm S355

[p468] Bolts

[p469] M24 class 8.8, 26mm holes, threads in shear

[p470] N_Ed

[p471] 825+942 = 1767 kN comp

[p472] M_Ed

[p473] 15 kNm

[p474] V_Ed

[p475] 8 kN

[p476] Tying force

[p477] 460 kN (noted, not checked)

[p478] 

[p479] Step 1: Force Distribution

[p480] Non-bearing splice: all forces via bolts/plates (gap=10mm).

[p481] 

[p482] Compression distributed by flange area:

[p483] Upper column 203×203×60: A=7640, b_f=205.8, t_f=14.2, t_w=9.4

[p484] A_f = 2 × 205.8 × 14.2 = 5845 mm2

[p485] A_w = (209.6-2×14.2) × 9.4 = 181.2×9.4 = 1703 mm2

[p486] 

[p487] Flange share = A_f/A × N_Ed = 5845/7640 × 1767

[p488] = 0.765 × 1767 = 1352 kN (compression, flanges total)

[p489] Per flange = 676 kN

[p490] 

[p491] Web share = A_w/A × N_Ed = 0.223 × 1767 = 394 kN

[p492] 

[p493] Moment to flanges: F_M = M_Ed/(h-t_f)

[p494] = 15×10^3/(209.6-14.2) = 15000/195.4 = 76.8 kN

[p495] 

[p496] Per flange: one flange gets 676+76.8 = 752.8 kN comp

[p497] Other: 676-76.8 = 599.2 kN comp

[p498] 

[p499] Web shear: V_Ed = 8 kN (distributed to web bolts)

[p500] 

[p501] Step 2: Flange Bolt Check

[p502] 8 bolts per flange per column (16 total per flange).

[p503] Each half has 8 bolts connecting plate to column.

[p504] 

[p505] M24 class 8.8: f_ub = 800, A_s = 353 mm2

[p506] Threads in shear plane:

[p507] F_v,Rd = 0.6×800×353/(1.25×10^3) = 135.6 kN per bolt

[p508] 

[p509] Max flange force per half = 752.8 kN

[p510] Per bolt = 752.8/8 = 94.1 kN

[p511] Unity = 94.1/135.6 = 0.694  OK

[p512] 

[p513] Step 3: Flange Bolt Bearing

[p514] On 12mm flange plate, f_u = 510 N/mm2:

[p515] e1 = 50 mm (end), p1 = 80 mm (pitch), d0 = 26 mm

[p516] 

[p517] End bolt: alpha_d = min(50/(3×26), 800/510, 1.0)

[p518] = min(0.641, 1.569, 1.0) = 0.641

[p519] Inner bolt: alpha_d = min(80/(3×26)-0.25, 1.0)

[p520] = min(0.776, 1.0) = 0.776

[p521] 

[p522] k1 = min(2.8×55/26-1.7, 2.5) = min(4.22, 2.5) = 2.5

[p523] 

[p524] F_b,Rd(end) = 2.5×0.641×510×24×12/(1.25×10^3) = 237.4 kN

[p525] F_b,Rd(inner) = 2.5×0.776×510×24×12/(1.25×10^3) = 287.4 kN

[p526] 

[p527] 8 bolts per half: 4 end + 4 inner (2 lines × 4 rows each side)

[p528] Actually: 2 bolt lines × 3 rows per half = 6 bolts per half?

[p529] No: '4 rows at 80mm pitch': 4 flange-bolt rows per half.

[p530] 2 bolt lines × 4 rows = 8 bolts per half.

[p531] 2 end bolts (row 1) + 6 inner bolts:

[p532] Total bearing = 2×237.4 + 6×287.4 = 474.8+1724.4 = 2199 kN

[p533] Per bolt max = 94.1 kN << 237.4 kN  OK

[p534] 

[p535] Step 4: Web Bolt Check

[p536] Web plates: 4 bolts per half per side (2 lines × 2 rows).

[p537] 2 web plates → 8 bolts per half, double shear.

[p538] 

[p539] Web force = 394 kN comp + 8 kN shear

[p540] Resultant = sqrt(394^2 + 8^2) = 394.1 kN

[p541] 

[p542] M24 double shear: 2 × 135.6 = 271.2 kN per bolt

[p543] But: web plate 8mm → bearing governs:

[p544] 

[p545] F_b,Rd(web plate) = 2.5×alpha×510×24×8/(1.25×10^3)

[p546] End bolt: alpha = 40/(3×26) = 0.513

[p547] F_b = 2.5×0.513×510×24×8/(1.25×10^3) = 125.8 kN per plane

[p548] Double shear (2 plates): 2×125.8 = 251.6 kN per bolt

[p549] 

[p550] Per bolt from web = 394.1/4 = 98.5 kN (4 bolts per half)

[p551] Unity = 98.5/251.6 = 0.392  OK

[p552] 

[p553] Step 5: Flange Plate Net Section

[p554] Plate: 210 × 12 mm, 2 bolt lines at 100 mm apart

[p555] Holes: 2 × 26 = 52 mm

[p556] A_net = (210-52) × 12 = 158 × 12 = 1896 mm2

[p557] f_u = 510 N/mm2

[p558] N_u,Rd = 0.9 × 1896 × 510/(1.25×10^3) = 696.2 kN

[p559] 

[p560] Max flange force = 752.8 kN > 696.2 kN → CRITICAL

[p561] 

[p562] Gross: N_pl = 210×12×355/10^3 = 894.6 kN > 752.8 OK

[p563] 

[p564] Net section is critical (unity 1.08). The plate net section

[p565] at two bolt holes may be marginally inadequate.

[p566] 

[p567] Summary

[p568] Check

[p569] Applied

[p570] Resistance

[p571] Unity

[p572] Flange bolt shear

[p573] 94.1 kN/bolt

[p574] 135.6 kN

[p575] 0.694

[p576] Flange bolt bearing

[p577] 94.1 kN/bolt

[p578] 237+ kN

[p579] ~0.40

[p580] Flange plate net

[p581] 752.8 kN

[p582] 696.2 kN

[p583] 1.08*

[p584] Flange plate gross

[p585] 752.8 kN

[p586] 894.6 kN

[p587] 0.842

[p588] Web bolt (double shear)

[p589] 98.5 kN/bolt

[p590] 251.6 kN

[p591] 0.392

[p592] 

[p593] Conclusion

[p594] Splice is generally ADEQUATE but flange plate net section is CRITICAL.

[p595] The flange bolt shear (unity 0.694) and web bolt checks (0.392) pass. However, the 12 mm flange plate net section at the bolt holes is marginally overstressed at unity 1.08, driven by the high compression on the most-loaded flange (752.8 kN from N+M). The gross section (894.6 kN) is adequate. Tying tension of 460 kN is noted but not numerically verified per scope.

[p596] 