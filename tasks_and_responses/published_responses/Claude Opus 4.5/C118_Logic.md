[p444] Task 84 — C118: Truss Diagonal-Chord Connection

[p445] 

[p446] Verification Route

[p447] Verify welds between tension diagonals and chord, chord web under transverse load, and paired stiffeners. 457x152x60 UKB diagonals (800 kN, 60 deg) to 762x267x147 UKB chord. S355. SS EN 1993-1-8 + 1-5.

[p448] 

[p449] Design Data

[p450] Parameter

[p451] Value

[p452] Diagonals

[p453] 457 x 152 x 60 UKB, S355, 800 kN tension each

[p454] Chord

[p455] 762 x 267 x 147 UKB, S355

[p456] Diagonal angle

[p457] 60 degrees to chord

[p458] Vertical force

[p459] 1600sin60 = 1385.6 kN downward

[p460] Stiffeners

[p461] 100 x 10 mm S355 pairs at 4 positions, 20mm copes

[p462] Flange welds

[p463] 10mm fillet, matching S355

[p464] Web welds

[p465] 7mm throat, 230+440mm segments per side

[p466] 

[p467] Section Properties

[p468] 457×152×60: h=454.6, b=152.9, t_f=13.3, t_w=8.1, r=10.2 mm

[p469] A = 7620 mm2

[p470] 

[p471] 762×267×147: h=754.0, b=265.2, t_f=17.5, t_w=12.8, r=16.5 mm

[p472] d_wc = 754-2×17.5-2×16.5 = 686.0 mm

[p473] 

[p474] f_y = 355 N/mm2 (S355, t≤16 for diag), f_u = 510 N/mm2

[p475] f_y,chord = 345 (t_f=17.5>16)

[p476] 

[p477] Step 1: Diagonal Flange Welds

[p478] Each diagonal: axial = 800 kN, split equally to 2 flanges:

[p479] F_f = 800/2 = 400 kN per flange

[p480] 

[p481] Flange weld throat: a = 10/sqrt(2) = 7.07 mm

[p482] Outer weld length = b_f = 152.9 mm (full width)

[p483] Inner weld length = b_f - t_w - 2r = 152.9-8.1-20.4 = 124.4 mm

[p484] Total weld per flange = 152.9 + 124.4 = 277.3 mm

[p485] 

[p486] f_vw,d = 510/(1.732×0.9×1.25) = 261.8 N/mm2

[p487] 

[p488] Stress = F/(a×L) = 400×10^3/(7.07×277.3) = 204.0 N/mm2

[p489] Unity = 204.0/261.8 = 0.779  OK

[p490] 

[p491] Step 2: Diagonal Web Welds (Separate Check)

[p492] Against full diagonal force: 800 kN

[p493] 2 weld lines per side, each = 230+440 = 670 mm

[p494] Total weld = 2 × 670 = 1340 mm (both sides)

[p495] a = 7.0 mm

[p496] 

[p497] Stress = 800×10^3/(7.0×1340) = 85.3 N/mm2

[p498] Unity = 85.3/261.8 = 0.326  OK

[p499] 

[p500] (This is checked separately; not combined with flange welds.)

[p501] 

[p502] Step 3: Chord Web Transverse Load

[p503] Vertical member force = 1600×sin60 = 1385.6 kN

[p504] At one flange position: F = 1385.6/2 = 692.8 kN

[p505] 

[p506] Chord web transverse resistance (EN 1993-1-5 Cl 6):

[p507] Effective loaded length (dispersion through flange):

[p508] s_s = t_fb,diag/sin60 = 13.3/0.866 = 15.4 mm

[p509] 

[p510] Yield length: l_y = s_s + 2t_fc(1+sqrt(f_yf/f_yw)×sqrt(b_fc/t_wc))

[p511] ... simplified EN 1993-1-5 Eq 6.9:

[p512] For type (a) patch loading (no web buckling check):

[p513] F_Rd = f_yw × l_eff × t_wc / gamma_M1

[p514] 

[p515] l_y = s_s + 2×17.5×(1+sqrt(345/345×265.2/12.8))

[p516] = 15.4 + 35×(1+sqrt(20.72))

[p517] = 15.4 + 35×(1+4.55) = 15.4+194.3 = 209.7 mm

[p518] 

[p519] F_Rd = 345×209.7×12.8/(1.0×10^3) = 925.8 kN

[p520] Unity = 692.8/925.8 = 0.748  OK

[p521] 

[p522] Step 4: Stiffener Check

[p523] 100 × 10 mm stiffeners, 20mm copes. Paired both sides.

[p524] Net width each = 100-20 = 80 mm

[p525] 

[p526] Cruciform section (stiffener pair + web):

[p527] A = 2×80×10 + (15×12.8+15×12.8) = 1600 + 384 = 1984 mm2

[p528] 

[p529] Wait: include effective web width = min(25×t_w, d_wc) = 320 mm

[p530] A = 2×80×10 + 320×12.8 = 1600+4096 = 5696 mm2

[p531] 

[p532] I about axis through web centre:

[p533] = 10×(2×80+12.8)^3/12 = 10×172.8^3/12

[p534] = 10×5.16×10^6/12 = 4.30×10^6 mm4

[p535] i = sqrt(4.30×10^6/5696) = sqrt(755) = 27.5 mm

[p536] 

[p537] L_cr = clear height = 686.0 mm (pin-ended)

[p538] lambda = 686/27.5 = 24.9

[p539] lambda_bar = 24.9/76.41 = 0.326

[p540] 

[p541] Curve c (a=0.49):

[p542] Phi = 0.5[1+0.49(0.326-0.2)+0.326^2]

[p543] = 0.5[1+0.062+0.106] = 0.584

[p544] chi = 1/(0.584+sqrt(0.584^2-0.326^2))

[p545] = 1/(0.584+0.484) = 0.936

[p546] 

[p547] N_b,Rd = 0.936×5696×345/10^3 = 1840 kN

[p548] Applied = 692.8 kN

[p549] Unity = 692.8/1840 = 0.377  OK

[p550] 

[p551] Summary

[p552] Check

[p553] Unity

[p554] Status

[p555] Diagonal flange welds

[p556] 0.779

[p557] OK

[p558] Diagonal web welds

[p559] 0.326

[p560] OK

[p561] Chord web transverse

[p562] 0.748

[p563] OK

[p564] Stiffener buckling

[p565] 0.377

[p566] OK

[p567] 

[p568] Conclusion

[p569] Truss diagonal-chord connection is ADEQUATE.

[p570] Governing check is the diagonal flange welds at 0.779, driven by 400 kN per flange through 10 mm fillet welds. The chord web transverse resistance is 0.748 (925.8 vs 692.8 kN). The 100x10 stiffeners pass at 0.377 with 1840 kN buckling capacity. Diagonal web welds have separate capacity well in excess.

[p571] 