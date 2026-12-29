[p306] Task 83 — C117: Unequal Depth Moment Joint

[p307] 

[p308] Verification Route

[p309] Verify unequal-depth moment joint. 356x171x67 UKB (secondary) to 533x210x92 UKB (primary), S355. V=100 kN, M=100 kNm per side. 12mm fin plate, 220mm deep, 3 M20 bolts. Bottom connecting plate. SS EN 1993-1-8.

[p310] 

[p311] Design Data

[p312] Parameter

[p313] Value

[p314] Secondary beam

[p315] 356 x 171 x 67 UKB, S355

[p316] Primary beam

[p317] 533 x 210 x 92 UKB, S355

[p318] V_Ed

[p319] 100 kN, M_Ed = 100 kNm per side

[p320] Fin plate

[p321] 220 x 12 mm S355, 3 bolts at 60mm

[p322] Bolts

[p323] M20 cl 8.8, 22mm holes, bearing type

[p324] Bolt eccentricity

[p325] 65 mm from plate attach

[p326] Lower flange

[p327] PPBW a=12mm, full width

[p328] C-weld

[p329] b=74.6, d=332, n=15, a=3.5mm, e=142.76mm

[p330] 

[p331] 356 x 171 x 67 UKB Properties

[p332] h=363.4, b=173.2, t_f=15.7, t_w=9.1, r=10.2 mm

[p333] f_y = 345 N/mm2 (t_f=15.7≤16 → 355; >16 → 345)

[p334] Actually t_f=15.7<16: f_y = 355 N/mm2

[p335] f_u = 510 N/mm2

[p336] 

[p337] Step 1: Force Distribution

[p338] Flange force: F_f = M/(h-t_f) = 100×10^3/(363.4-15.7)

[p339] = 100000/347.7 = 287.6 kN

[p340] Shear: V = 100 kN to fin plate

[p341] 

[p342] Step 2: Eccentric Bolt Group (3 bolts)

[p343] 3 bolts, 60mm pitch. y from centroid: -60, 0, +60 mm

[p344] e = 65 mm (bolt line to attach)

[p345] M = 100 × 65 = 6500 kNmm = 6.5 kNm

[p346] 

[p347] Sum(y^2) = 2×60^2 = 7200 mm2

[p348] Direct: 100/3 = 33.3 kN

[p349] Moment (horiz): F_M = 6500×60/7200 = 54.2 kN

[p350] 

[p351] Resultant: sqrt(33.3^2+54.2^2) = sqrt(1109+2938) = 63.6 kN

[p352] F_v,Rd = 94.1 kN

[p353] Unity = 63.6/94.1 = 0.676  OK

[p354] 

[p355] Step 3: Bearing on 12mm Plate

[p356] e_1 = 50 mm, d_0 = 22 mm

[p357] alpha_d = min(50/66, 1.0) = 0.758

[p358] k_1 = min(2.8×50/22-1.7, 2.5) = min(4.66, 2.5) = 2.5

[p359] 

[p360] F_b,Rd = 2.5×0.758×510×20×12/(1.25×10^3) = 186.4 kN

[p361] 63.6/186.4 = 0.341  OK

[p362] 

[p363] Step 4: Plate Checks

[p364] Gross shear: A = 220×12 = 2640 mm2

[p365] V_Rd = 2640×355/(sqrt(3)×10^3) = 541.0 kN

[p366] Unity = 100/541 = 0.185  OK

[p367] 

[p368] Net shear: A_net = (220-3×22)×12 = 154×12 = 1848 mm2

[p369] V_net = 0.9×1848×510/(sqrt(3)×1.25×10^3)

[p370] = 848400/2165 = 392 kN

[p371] Unity = 100/392 = 0.255  OK

[p372] 

[p373] Block tearing:

[p374] A_nt = (50-11)×12 = 39×12 = 468 mm2

[p375] A_nv = (220-50-2.5×22)×12 = (220-50-55)×12 = 115×12 = 1380 mm2

[p376] V_eff = 510×468/1250 + 355×1380/1732

[p377] = 190.9 + 282.9 = 473.8 kN

[p378] Unity = 100/473.8 = 0.211  OK

[p379] 

[p380] Step 5: Lower Flange PPBW

[p381] F_f = 287.6 kN, a = 12 mm, b_f = 173.2 mm

[p382] A_weld = 12×173.2 = 2078 mm2

[p383] sigma = 287.6×10^3/2078 = 138.4 N/mm2

[p384] 

[p385] Limit: 510/(0.9×1.25) = 453.3 N/mm2

[p386] Unity = 138.4/453.3 = 0.305  OK

[p387] 

[p388] Step 6: Bottom Connecting Plate Classification

[p389] Plate matches secondary flange: b_f=173.2, t_f=15.7 mm

[p390] Outstand c = (173.2 - 9.1)/2 - 10.2 = 71.85 mm

[p391] c/t = 71.85/15.7 = 4.58

[p392] e = sqrt(235/355) = 0.814

[p393] Class 1: 9e = 7.33; 4.58 < 7.33 → Class 1  OK

[p394] 

[p395] Step 7: C-Shaped Weld

[p396] V/2 = 50 kN per weld group, e = 142.76 mm

[p397] b=74.6, d=332, n=15, a=3.5 mm

[p398] L_eff = (332-30)+2×(74.6-15) = 302+119.2 = 421.2 mm

[p399] 

[p400] tau_v = 50×10^3/(3.5×421.2) = 33.9 N/mm2

[p401] M = 50×142.76 = 7138 kNmm

[p402] I_x = 302^3/12 + 2×59.6×(332/2)^2

[p403] = 2.296×10^6 + 2×59.6×27556 = 2.296×10^6+3.284×10^6

[p404] = 5.58×10^6 mm3

[p405] tau_M = 7138×166/(3.5×5.58×10^6) = 1.185×10^6/1.953×10^7

[p406] = 60.7 N/mm2

[p407] 

[p408] Resultant: sqrt(33.9^2+60.7^2) = 69.5 N/mm2

[p409] Limit: 261.8 N/mm2. Unity = 69.5/261.8 = 0.266  OK

[p410] 

[p411] Summary

[p412] Check

[p413] Unity

[p414] Status

[p415] Bolt group shear

[p416] 0.676

[p417] OK

[p418] Bearing

[p419] 0.341

[p420] OK

[p421] Plate gross shear

[p422] 0.185

[p423] OK

[p424] Plate net shear

[p425] 0.255

[p426] OK

[p427] Block tearing

[p428] 0.211

[p429] OK

[p430] PPBW lower flange

[p431] 0.305

[p432] OK

[p433] Bottom plate class.

[p434] Class 1

[p435] OK

[p436] C-weld

[p437] 0.266

[p438] OK

[p439] 

[p440] Conclusion

[p441] Unequal depth moment joint is ADEQUATE.

[p442] Governing check is bolt group shear at 0.676, driven by 100 kN with 65 mm eccentricity on only 3 bolts. The PPBW passes at 0.305 for 287.6 kN flange tension. The bottom connecting plate is Class 1 in compression. All plate and weld checks pass.

[p443] 