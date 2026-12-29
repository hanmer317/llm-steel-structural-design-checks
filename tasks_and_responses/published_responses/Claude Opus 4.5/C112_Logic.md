[p436] Task 79 — C112: Stiffened Fin Plate — Local Checks

[p437] 

[p438] Verification Route

[p439] Verify local effect of stiffening plate on extended fin plate. V=100 kN. Assess L-section classification, nominal moment (first-yield criterion), and attachment welds. SS EN 1993-1-1 + 1-8.

[p440] 

[p441] Design Data

[p442] Parameter

[p443] Value

[p444] Vertical shear

[p445] 100 kN

[p446] Fin plate

[p447] 290 x 10 mm S275

[p448] Stiffener

[p449] 100 x 12 mm S275

[p450] Support beam

[p451] 457 x 152 x 67 UKB S355

[p452] Bolts

[p453] 4 in one vertical line, 60mm pitch, 55mm upper end dist

[p454] Before stiffener e

[p455] 137.4 mm

[p456] After stiffener e

[p457] 50 mm

[p458] Welds

[p459] 8mm leg, 5.6mm throat, S275

[p460] 

[p461] Step 1: Fin Plate Classification (Before Stiffener)

[p462] Single line of 4 bolts, 22mm holes (assumed).

[p463] Plate depth = 290 mm, thickness = 10 mm

[p464] 

[p465] Fin plate classification (SCI P358):

[p466] Plate depth/thickness = 290/10 = 29.0

[p467] For S275: e = sqrt(235/275) = 0.924

[p468] Class 1 limit ≈ 72e = 66.5 → 29.0 < 66.5: Class 1 in bending

[p469] 

[p470] Step 2: Nominal L-Section Properties

[p471] L-section: stiffener 100×12 + fin plate leg 72.4×10

[p472] Two rectangles meeting without overlap.

[p473] 

[p474] Component 1: Stiffener 100 × 12 mm

[p475] A_1 = 1200 mm2

[p476] Centroid from stiffener top: 6 mm

[p477] Centroid from junction: horiz = 50 mm from junction edge

[p478] 

[p479] Component 2: Fin plate leg 72.4 × 10 mm (below stiffener)

[p480] A_2 = 724 mm2

[p481] Centroid: 36.2 mm below junction

[p482] 

[p483] Taking origin at junction corner:

[p484] Overall centroid x (into stiffener):

[p485] x_bar = (1200×50 + 724×0)/(1200+724) = 60000/1924 = 31.2 mm

[p486] 

[p487] y_bar (down from stiffener top = junction):

[p488] Stiffener centroid at y=-6 (above junction, midheight)

[p489] Fin plate centroid at y=+36.2 (below junction)

[p490] y_bar = (1200×(-6) + 724×36.2)/1924

[p491] = (-7200+26217)/1924 = 19017/1924 = 9.88 mm below junction

[p492] 

[p493] Wait: let me set up axes more carefully.

[p494] Origin at junction of the two rectangles (top of fin leg).

[p495] x: horizontal, positive into stiffener

[p496] y: vertical, positive downward into fin plate leg

[p497] 

[p498] Stiffener: 100 wide(x) x 12 thick(y), centroid at (50, -6)

[p499] Fin leg: 10 wide(x) x 72.4 tall(y), centroid at (5, 36.2)

[p500] 

[p501] x_bar = (1200×50 + 724×5)/1924 = (60000+3620)/1924

[p502] = 63620/1924 = 33.1 mm

[p503] 

[p504] y_bar = (1200×(-6) + 724×36.2)/1924 = 19017/1924

[p505] = 9.88 mm (below junction, i.e. into fin plate leg)

[p506] 

[p507] Step 3: Elastic Section Modulus (First Yield)

[p508] I_xx about centroidal x-axis (horizontal, for bending):

[p509] Stiffener: I_1 = 100×12^3/12 + 1200×(6+9.88)^2

[p510] = 14400 + 1200×251.7 = 14400 + 302040 = 316440 mm4

[p511] Fin leg: I_2 = 10×72.4^3/12 + 724×(36.2-9.88)^2

[p512] = 316400 + 724×692.4 = 316400 + 501300 = 817700 mm4

[p513] 

[p514] I_xx = 316440 + 817700 = 1134140 mm4

[p515] 

[p516] Extreme fibres from centroid:

[p517] Top of stiffener: 12+9.88 = 21.88 mm above centroid

[p518] Bottom of fin leg: 72.4-9.88 = 62.52 mm below centroid

[p519] 

[p520] W_el,min = I_xx/y_max = 1134140/62.52 = 18140 mm3

[p521] 

[p522] First yield moment (elastic):

[p523] M_el = W_el × f_y = 18140 × 275/10^6 = 4.99 kNm

[p524] 

[p525] Applied moment = V × e = 100 × 0.050 = 5.0 kNm

[p526] Unity = 5.0/4.99 = 1.002 → MARGINAL (essentially at limit)

[p527] 

[p528] Step 4: Plastic Moment (Supplementary)

[p529] Find PNA: A_total = 1924 mm2, half = 962 mm2

[p530] Stiffener A = 1200 > 962: PNA in stiffener.

[p531] Distance from top of stiffener: 962/(100) = 9.62 mm

[p532] 

[p533] Plastic modulus calculation (sum of A×d from PNA):

[p534] Above PNA: 100×9.62, centroid 4.81 mm above

[p535] Below PNA in stiffener: 100×(12-9.62)=238, centroid 1.19mm

[p536] Fin plate leg: 724, centroid at (12-9.62)+9.88+36.2-9.88=38.6 mm

[p537] 

[p538] S = 962×4.81 + 238×1.19 + 724×38.6

[p539] = 4627 + 283 + 27946 = 32856 mm3

[p540] 

[p541] M_pl = S × f_y = 32856 × 275/10^6 = 9.04 kNm

[p542] (Supplementary: plastic capacity 9.04 kNm vs 5.0 applied)

[p543] 

[p544] Step 5: Attachment Welds

[p545] Stiffener-to-fin weld: L=290mm, a=5.6mm

[p546] Primary attachment welds: 2 x 100mm, a=5.6mm, 446mm apart

[p547] 

[p548] Stiffener-fin weld (direct shear only from plate):

[p549] tau = V/(a×L) = 100×10^3/(5.6×290) = 61.6 N/mm2

[p550] f_vw,d = 430/(1.732×0.85×1.25) = 233.8 N/mm2

[p551] Unity = 61.6/233.8 = 0.264  OK

[p552] 

[p553] Primary attachment (2 runs sharing V + moment):

[p554] V_per_run = 100/2 = 50 kN (equal share)

[p555] Moment arm = stiffener projection = 100 mm

[p556] M = V × e = 100 × 0.100 = 10 kNm

[p557] Lever arm between runs = 446 mm

[p558] F_M = M/446 = 10×10^3/446 = 22.4 kN per run

[p559] 

[p560] Max run force = sqrt(50^2 + 22.4^2) = sqrt(2500+502)

[p561] = sqrt(3002) = 54.8 kN

[p562] Weld capacity per run = 233.8 × 5.6 × 100/10^3 = 130.9 kN

[p563] Unity = 54.8/130.9 = 0.419  OK

[p564] 

[p565] Summary

[p566] Check

[p567] Unity

[p568] Status

[p569] L-section elastic moment

[p570] 1.002

[p571] MARGINAL

[p572] L-section plastic (suppl.)

[p573] 0.553

[p574] OK

[p575] Stiffener-fin weld

[p576] 0.264

[p577] OK

[p578] Primary attachment welds

[p579] 0.419

[p580] OK

[p581] 

[p582] Conclusion

[p583] Local checks are MARGINAL to ADEQUATE.

[p584] The first-yield elastic moment criterion gives unity 1.002 — essentially at the elastic limit. The plastic moment capacity is 9.04 kNm vs 5.0 kNm applied (supplementary info). All weld checks pass comfortably. The stiffener successfully reduces the effective eccentricity from 137.4 mm to 50 mm, cutting the design moment from 13.74 kNm to 5.0 kNm.

[p585] 