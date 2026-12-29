[p317] Task 88 — C123: Bottom Flange PPBW & Web Shear

[p318] 

[p319] Verification Route

[p320] Verify bottom-flange PPBW for reversed moment (tension) and beam-web shear with 15mm access cuts and 5 bolt holes. 533x210x92 UKB S355. M=100 kNm, V=100 kN. SS EN 1993-1-8.

[p321] 

[p322] Design Data

[p323] Parameter

[p324] Value

[p325] Beams

[p326] 533 x 210 x 92 UKB, S355

[p327] Web plate

[p328] 12 mm S355

[p329] M_Ed

[p330] 100 kNm (reversed, bottom tension)

[p331] V_Ed

[p332] 100 kN

[p333] N_Ed

[p334] 0

[p335] PPBW

[p336] a = 4.2 mm, S275 weld metal

[p337] Access cuts

[p338] 15 mm at both flanges

[p339] Bolt holes

[p340] 22mm, 5 in checked section

[p341] 

[p342] 533 x 210 x 92 UKB Properties

[p343] h = 533.1, b = 209.3, t_f = 15.6, t_w = 10.1, r = 12.7 mm

[p344] d = 533.1-2x15.6-2x12.7 = 476.6 mm (web clear depth)

[p345] I_y = 55230 cm4 = 55230x10^4 mm4

[p346] A = 11740 mm2

[p347] f_y = 355 N/mm2 (t_f=15.6<16), f_u = 510 N/mm2

[p348] 

[p349] Step 1: Moment Distribution (Elastic)

[p350] Flange contribution to I_y:

[p351] I_f = 2 x b x t_f x ((h-t_f)/2)^2

[p352] = 2 x 209.3 x 15.6 x ((533.1-15.6)/2)^2

[p353] = 2 x 209.3 x 15.6 x 258.75^2

[p354] = 6530.16 x 66951.6 = 4.371x10^8 mm4

[p355] 

[p356] I_w = I_total - I_f = 5.523x10^8 - 4.371x10^8 = 1.152x10^8 mm4

[p357] 

[p358] Flange share: M_f = M x I_f/I_total

[p359] = 100 x 4.371/5.523 = 79.1 kNm

[p360] Web share: M_w = 100 x 1.152/5.523 = 20.9 kNm

[p361] 

[p362] Flange force: F_f = M_f/( h - t_f )

[p363] = 79.1x10^3/(533.1-15.6) = 79100/517.5 = 152.9 kN

[p364] 

[p365] Bottom flange in tension (reversed moment).

[p366] 

[p367] Step 2: Bottom Flange PPBW Check

[p368] a = 4.2 mm, effective length = b = 209.3 mm

[p369] Weld area = 4.2 x 209.3 = 879.1 mm2

[p370] 

[p371] Flange stress on throat:

[p372] sigma_w = F_f/A_weld = 152.9x10^3/879.1 = 173.9 N/mm2

[p373] 

[p374] Transverse loaded weld model (EN 1993-1-8 Cl 4.5.3.2):

[p375] For transverse butt/partial pen: sigma_perp = sigma_w = 173.9

[p376] tau_perp = 0 (pure tension, no shear)

[p377] 

[p378] S275 weld metal: f_u,w = 430 N/mm2, beta_w = 0.85

[p379] Eq 4.1: sqrt(sigma_perp^2 + 3(tau_perp^2 + tau_parallel^2))

[p380] = sqrt(173.9^2 + 0) = 173.9 N/mm2

[p381] Limit: f_u/(beta_w x gamma_M2) = 430/(0.85x1.25) = 404.7

[p382] Unity = 173.9/404.7 = 0.430  OK

[p383] 

[p384] sigma_perp limit: 0.9 x 430/1.25 = 309.6

[p385] 173.9 < 309.6  OK

[p386] 

[p387] Step 3: Web Shear — Gross Section with Access Cuts

[p388] Web carries all shear: V = 100 kN

[p389] Also web moment: M_w = 20.9 kNm

[p390] 

[p391] Gross shear area with access cuts:

[p392] Web clear depth d = 476.6 mm

[p393] With 15mm cuts at both flanges: d_eff = 476.6 - 2x15 = 446.6 mm

[p394] 

[p395] A_v,gross = d_eff x t_w = 446.6 x 10.1 = 4510.7 mm2

[p396] V_pl,Rd = A_v x f_y/(sqrt(3) x gamma_M0)

[p397] = 4510.7 x 355/(1.732 x 10^3) = 924.5 kN

[p398] Unity (shear) = 100/924.5 = 0.108  OK

[p399] 

[p400] Step 4: Web Net Section Shear (5 Bolt Holes)

[p401] 5 holes x 22 mm in vertical section:

[p402] A_v,net = (446.6 - 5x22) x 10.1 = (446.6-110) x 10.1

[p403] = 336.6 x 10.1 = 3399.7 mm2

[p404] 

[p405] V_Rd,net = 0.9 x A_v,net x f_u/(sqrt(3) x gamma_M2)

[p406] = 0.9 x 3399.7 x 510/(1.732 x 1.25 x 10^3)

[p407] = 1560552/2165 = 720.6 kN

[p408] Unity = 100/720.6 = 0.139  OK

[p409] 

[p410] Step 5: Web Shear-Moment Interaction

[p411] Low shear: V_Ed/V_pl,Rd = 100/924.5 = 0.108 < 0.5

[p412] No shear-moment interaction needed (EN 1993-1-1 Cl 6.2.8).

[p413] 

[p414] Web moment capacity (rectangular section):

[p415] W_pl,web = t_w x d_eff^2/4 = 10.1 x 446.6^2/4

[p416] = 10.1 x 199472/4 = 503668 mm3 = 503.7 cm3

[p417] M_pl,web = 503.7x10^3 x 355/10^6 = 178.8 kNm

[p418] M_w = 20.9 kNm. Unity = 20.9/178.8 = 0.117  OK

[p419] 

[p420] Summary

[p421] Check

[p422] Unity

[p423] Status

[p424] Bottom flange PPBW (Eq 4.1)

[p425] 0.430

[p426] OK

[p427] PPBW sigma_perp

[p428] 173.9 < 309.6

[p429] OK

[p430] Web gross shear

[p431] 0.108

[p432] OK

[p433] Web net shear

[p434] 0.139

[p435] OK

[p436] Web moment

[p437] 0.117

[p438] OK

[p439] Shear-moment interaction

[p440] Not required

[p441] OK

[p442] 

[p443] Conclusion

[p444] Bottom-flange PPBW and beam-web shear are ADEQUATE.

[p445] The PPBW governs at 0.430 for 152.9 kN flange tension (79.1% of 100 kNm). The web shear passes easily at 0.108 (gross) and 0.139 (net with 5 holes). Low shear ratio means no interaction penalty. The 15 mm access cuts reduce effective depth but the section retains ample capacity.

[p446] 