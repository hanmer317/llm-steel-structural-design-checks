[p447] Task 89 — C124: Beam-Column Joint — Supplementary Web Plate

[p448] 

[p449] Verification Route

[p450] Determine moment resistance of one-sided joint with supplementary web plate. UC 254x254x107 column, UB 533x210x92 beam, S275. M24 cl 8.8 bolts. 25mm end plate. Supplementary plate 200x15mm with 15mm fillet welds. BS EN 1993-1-8 + UK NA.

[p451] 

[p452] Design Data

[p453] Parameter

[p454] Value

[p455] Column

[p456] UC 254 x 254 x 107, S275

[p457] Beam

[p458] UB 533 x 210 x 92, S275

[p459] End plate

[p460] 670 x 250 x 25 mm, S275

[p461] Bolts

[p462] M24 cl 8.8, 100mm gauge

[p463] Rows

[p464] R1: 40mm above beam, R2: 100mm below R1, R3: 90mm below R2

[p465] Supp. plate

[p466] 200 x 15 x 725 mm, S275, 15mm fillet welds

[p467] 

[p468] Section Properties

[p469] UC 254x254x107: h=266.7, b=258.8, t_f=20.5, t_w=12.8, r=12.7 mm

[p470] A = 13600 mm2. d_wc = 266.7-2x20.5-2x12.7 = 200.3 mm

[p471] 

[p472] UB 533x210x92: h=533.1, b=209.3, t_f=15.6, t_w=10.1, r=12.7 mm

[p473] A = 11740 mm2

[p474] 

[p475] S275: f_y = 275 (t<16) or 265 (16<t<40) or 255 (40<t<63) N/mm2

[p476] Column t_f=20.5: f_y=265; t_w=12.8: f_y=275

[p477] Beam t_f=15.6: f_y=275; t_w=10.1: f_y=275

[p478] End plate 25mm: f_y=265

[p479] f_u(S275) = 430 N/mm2

[p480] 

[p481] Step 1: Bolt Row Lever Arms

[p482] Compression centre at beam bottom flange centreline.

[p483] Row 1: 40mm above beam top = h + 40 - t_f/2

[p484] = 533.1 + 40 - 15.6/2 = 565.3 mm from compression centre

[p485] 

[p486] Actually: lever arm from bottom flange centre:

[p487] R1 is 40mm above beam top flange top surface.

[p488] h_r1 = 533.1 + 40 - t_fb/2 = 533.1+40-7.8 = 565.3 mm

[p489] 

[p490] R2 = h_r1 - 100 = 465.3 mm

[p491] R3 = h_r2 - 90 = 375.3 mm

[p492] 

[p493] Step 2: Column Web in Shear (with Supp. Plate)

[p494] Original web panel shear (EN 1993-1-8 Cl 6.2.6.1):

[p495] V_wp,Rd = 0.9 x f_y,wc x A_vc / (sqrt(3) x gamma_M0)

[p496] A_vc = A_col - 2 x b x t_f + (t_w+2r) x t_f

[p497] = 13600 - 2x258.8x20.5 + (12.8+25.4)x20.5

[p498] = 13600 - 10611 + 783.1 = 3772 mm2

[p499] 

[p500] V_wp,Rd = 0.9 x 275 x 3772/(sqrt(3)x1.0x10^3)

[p501] = 934082/1732 = 539.3 kN

[p502] 

[p503] Supplementary plate adds shear area:

[p504] A_s = 200 x 15 = 3000 mm2 (but only web-depth portion active)

[p505] Effective: b_s,eff = d_wc = 200.3 mm

[p506] ... plate is 200mm wide, fully in web zone.

[p507] A_s,eff = min(200, d_wc) x 15 = 200 x 15 = 3000 mm2

[p508] 

[p509] V_wp,add = 0.9 x 275 x 3000/(sqrt(3)x1.0x10^3) = 428.7 kN

[p510] V_wp,Rd,total = 539.3 + 428.7 = 968.0 kN

[p511] 

[p512] Step 3: Column Web in Transverse Compression

[p513] EN 1993-1-8 Cl 6.2.6.2:

[p514] F_c,wc,Rd = omega x k_wc x b_eff,c,wc x t_wc,eff x f_y,wc/gamma_M1

[p515] 

[p516] b_eff,c,wc = 248 mm (supplied)

[p517] k_wc = 1.0 (given)

[p518] 

[p519] Effective web thickness with supp plate:

[p520] t_wc,eff = t_wc + t_s = 12.8 + 15 = 27.8 mm

[p521] 

[p522] omega from Table 6.3 (transformation parameter beta=1):

[p523] beta = 1 (one-sided joint)

[p524] omega = omega_1 = 1/sqrt(1+1.3(b_eff x t_wc,eff/A_vc)^2)

[p525] = 1/sqrt(1+1.3(248x27.8/3772)^2)

[p526] = 1/sqrt(1+1.3x(1.826)^2)

[p527] = 1/sqrt(1+4.336) = 1/sqrt(5.336) = 0.433

[p528] 

[p529] But with supplementary plate, use combined A_vc:

[p530] A_vc,combined = 3772+3000 = 6772 mm2

[p531] omega = 1/sqrt(1+1.3(248x27.8/6772)^2)

[p532] = 1/sqrt(1+1.3(1.018)^2) = 1/sqrt(1+1.347) = 1/sqrt(2.347)

[p533] = 0.653

[p534] 

[p535] Plate buckling (EN 1993-1-5):

[p536] lambda_p = 0.932 x sqrt(b_eff x d_wc x f_y/(E x t_wc^2))

[p537] = 0.932 x sqrt(248x200.3x275/(210000x27.8^2))

[p538] = 0.932 x sqrt(13654200/162302400)

[p539] = 0.932 x sqrt(0.0841) = 0.932x0.290 = 0.270

[p540] lambda_p < 0.72 → rho = 1.0 (no reduction)

[p541] 

[p542] F_c,wc,Rd = 0.653x1.0x248x27.8x275/(1.0x10^3)

[p543] = 0.653x1897440/10^3 = 1239.0 kN

[p544] 

[p545] Step 4: Column Web in Transverse Tension

[p546] EN 1993-1-8 Cl 6.2.6.3:

[p547] F_t,wc,Rd = omega x b_eff,t,wc x t_wc,eff x f_y,wc/gamma_M0

[p548] 

[p549] For individual rows, b_eff,t,wc = same as T-stub eff lengths.

[p550] Supplied effective widths:

[p551] Row 1: b_eff = 233 mm

[p552] Row 2: b_eff = 243 mm

[p553] Row 3: b_eff = 243 mm

[p554] Rows 1+2: b_eff = 332 mm

[p555] Rows 1+2+3: b_eff = 422 mm

[p556] Rows 2+3: b_eff = 323 mm

[p557] 

[p558] t_wc,eff = 27.8 mm (web + supp plate)

[p559] 

[p560] Row 1 alone: omega from beta=1, b_eff=233:

[p561] omega = 1/sqrt(1+1.3(233x27.8/6772)^2)

[p562] = 1/sqrt(1+1.3x(0.956)^2) = 1/sqrt(1+1.188) = 1/sqrt(2.188)

[p563] = 0.676

[p564] F_t,wc = 0.676x233x27.8x275/10^3 = 1204 kN

[p565] 

[p566] Row 2 alone: b_eff=243

[p567] omega = 1/sqrt(1+1.3(243x27.8/6772)^2) = 0.669

[p568] F_t,wc = 0.669x243x27.8x275/10^3 = 1242 kN

[p569] 

[p570] Row 3 alone: same as row 2 = 1242 kN

[p571] 

[p572] Rows 1+2: b_eff=332

[p573] omega = 1/sqrt(1+1.3(332x27.8/6772)^2)

[p574] = 1/sqrt(1+1.3x1.362^2) = 1/sqrt(3.414) = 0.541

[p575] F_t,wc = 0.541x332x27.8x275/10^3 = 1374 kN

[p576] 

[p577] Rows 1+2+3: b_eff=422

[p578] omega = 1/sqrt(1+1.3(422x27.8/6772)^2)

[p579] = 1/sqrt(1+1.3x1.731^2) = 1/sqrt(4.894) = 0.452

[p580] F_t,wc = 0.452x422x27.8x275/10^3 = 1459 kN

[p581] 

[p582] Rows 2+3: b_eff=323

[p583] omega = 1/sqrt(1+1.3(323x27.8/6772)^2)

[p584] = 1/sqrt(1+1.3x1.325^2) = 1/sqrt(3.283) = 0.552

[p585] F_t,wc = 0.552x323x27.8x275/10^3 = 1363 kN

[p586] 

[p587] Step 5: Individual Row Resistances

[p588] For each row, take minimum of all components:

[p589] 

[p590] Supplied component resistances (kN):

[p591]                 Col.fl  EndPl  BmWeb  Col.web(new)

[p592] R1 alone:       398     377    N/A    1204

[p593] R2 alone:       398     406    675    1242

[p594] R3 alone:       398     406    675    1242

[p595] R1+2:           697     N/A    N/A    1374

[p596] R1+2+3:         988     N/A    N/A    1459

[p597] R2+3:           691     812    1052   1363

[p598] 

[p599] Individual row limits:

[p600] R1: min(398, 377, 1204) = 377 kN (end plate governs)

[p601] R2: min(398, 406, 675, 1242) = 398 kN (col flange governs)

[p602] R3: min(398, 406, 675, 1242) = 398 kN (col flange governs)

[p603] 

[p604] Step 6: Group Effects & Equilibrium

[p605] Group limits (take row with greatest lever arm first):

[p606] 

[p607] Start with R1 = 377 kN

[p608] 

[p609] R1+2 group limit: min(697, 1374) = 697

[p610] R2 ≤ 697 - 377 = 320 kN

[p611] Also R2 individual ≤ 398. So R2 = 320 kN

[p612] 

[p613] R1+2+3 group limit: min(988, 1459) = 988

[p614] R3 ≤ 988 - 377 - 320 = 291 kN

[p615] 

[p616] R2+3 group: min(691, 812, 1052, 1363) = 691

[p617] R3 ≤ 691 - 320 = 371 kN

[p618] 

[p619] R3 individual ≤ 398

[p620] R3 = min(291, 371, 398) = 291 kN

[p621] 

[p622] Check compression: F_c = R1+R2+R3 = 377+320+291 = 988 kN

[p623] F_c,wc,Rd = 1239 kN. 988 < 1239  OK

[p624] 

[p625] Check panel shear: V_wp = 988 kN (one-sided)

[p626] V_wp,Rd = 968 kN. 988 > 968 → panel shear limits!

[p627] 

[p628] Reduce: total bolt-row sum ≤ 968 kN

[p629] Reduce R3: R3 = 968 - 377 - 320 = 271 kN

[p630] 

[p631] Step 7: Joint Moment Resistance

[p632] M_j,Rd = Sum(F_r x h_r)

[p633] = 377x565.3 + 320x465.3 + 271x375.3

[p634] = 213118 + 148896 + 101706

[p635] = 463720 kNmm = 463.7 kNm

[p636] 

[p637] Check: M_j,Rd = 463.7 kNm

[p638] Beam moment resistance = 649 kNm

[p639] 463.7 < 649 → joint is partial strength

[p640] 

[p641] Step 8: Supplementary Plate Weld

[p642] Plate: 200 x 15 x 725 mm, 15mm fillet welds all round.

[p643] a = 15/sqrt(2) = 10.6 mm

[p644] 

[p645] Perimeter weld transfers shear/tension/compression.

[p646] Critical case: full panel shear of 968 kN through weld.

[p647] 

[p648] Horizontal welds (top and bottom): 2 x 200 = 400 mm

[p649] Vertical (infill) welds: 2 x 725 = 1450 mm

[p650] Total perimeter = 400 + 1450 = 1850 mm

[p651] 

[p652] Supplementary plate share of panel shear: 428.7 kN

[p653] tau = 428.7x10^3/(10.6x1450) = 27.9 N/mm2 (on vertical welds)

[p654] 

[p655] S275: f_vw,d = 430/(sqrt(3)x0.85x1.25) = 233.8 N/mm2

[p656] Unity = 27.9/233.8 = 0.119  OK

[p657] 

[p658] Transverse tension from most loaded row R1:

[p659] Web plate share = 377 x (15/27.8) = 203 kN

[p660] sigma = 203x10^3/(10.6x200) = 95.8 N/mm2

[p661] Unity = 95.8/233.8 = 0.410  OK

[p662] 

[p663] Summary

[p664] Check

[p665] Value

[p666] Status

[p667] R1

[p668] 377 kN

[p669] End plate governs

[p670] R2

[p671] 320 kN

[p672] Group 1+2 governs

[p673] R3

[p674] 271 kN

[p675] Panel shear governs

[p676] Total tension

[p677] 968 kN

[p678] = V_wp,Rd

[p679] M_j,Rd

[p680] 463.7 kNm

[p681] Partial strength

[p682] Web compression

[p683] 988 < 1239

[p684] OK

[p685] Panel shear

[p686] 968 kN governs

[p687] Limiting

[p688] Supp. plate weld

[p689] 0.119 / 0.410

[p690] OK

[p691] 

[p692] Conclusion

[p693] Joint moment resistance M_j,Rd = 463.7 kNm (partial strength).

[p694] The supplementary plate raises column web tension and compression resistance substantially, but panel shear (968 kN) becomes the governing limit. Row R1 is limited by end plate bending (377 kN), R2 by the R1+2 column flange group (320 kN), and R3 by panel shear equilibrium (271 kN). The joint is partial strength relative to the 649 kNm beam capacity. The supplementary plate welds are lightly loaded (unity 0.12-0.41).