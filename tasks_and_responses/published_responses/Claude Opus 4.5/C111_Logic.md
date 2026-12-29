[p309] Task 78 — C111: Tension Rod Turnbuckle Connection

[p310] 

[p311] Verification Route

[p312] Verify plate, bolt and weld checks for tension rod/turnbuckle assembly. F=80 kN. S275 plates, M24 class 8.8 bolt, one thread shear plane. Unequal fusion-face angle welds. SS EN 1993-1-8.

[p313] 

[p314] Design Data

[p315] Parameter

[p316] Value

[p317] Applied tension

[p318] 80 kN

[p319] Rod

[p320] 30 mm dia S275

[p321] Plates

[p322] 15 mm thick S275

[p323] Connecting plate

[p324] 120 mm wide, 60mm end dist, 1 x M24 bolt

[p325] Bolt

[p326] M24 class 8.8, 26mm hole, 1 thread shear plane

[p327] Welds

[p328] 10mm leg, 120mm each segment, S275 matching

[p329] Angles to throat

[p330] 30 deg (upper), 60 deg (lower)

[p331] 

[p332] Step 1: Bolt Shear (SS EN 1993-1-8 Table 3.4)

[p333] M24 class 8.8: f_ub = 800 N/mm2, A_s = 353 mm2

[p334] One threaded shear plane:

[p335] F_v,Rd = alpha_v f_ub A_s / gamma_M2

[p336] = 0.6 x 800 x 353 / (1.25 x 10^3)

[p337] = 135.6 kN > 80 kN  OK (unity 0.590)

[p338] 

[p339] Step 2: Bolt Bearing on Plate

[p340] Plate: 15 mm thick, f_u = 430 N/mm2

[p341] e_1 = 60 mm (end distance), d_0 = 26 mm, d = 24 mm

[p342] 

[p343] alpha_d = min(e_1/(3d_0), f_ub/f_u, 1.0)

[p344] = min(60/78, 800/430, 1.0)

[p345] = min(0.769, 1.860, 1.0) = 0.769

[p346] 

[p347] k_1 = min(2.8 e_2/d_0 - 1.7, 2.5)

[p348] e_2 = (120-0)/2 = 60 mm (centred bolt)

[p349] = min(2.8x60/26 - 1.7, 2.5) = min(4.76, 2.5) = 2.5

[p350] 

[p351] F_b,Rd = k_1 alpha_d f_u d t / gamma_M2

[p352] = 2.5 x 0.769 x 430 x 24 x 15 / (1.25 x 10^3)

[p353] = 2.5 x 0.769 x 430 x 360 / 1250

[p354] = 2.5 x 0.769 x 154800 / 1250

[p355] = 237.5 kN > 80 kN  OK (unity 0.337)

[p356] 

[p357] Step 3: Plate Net Section

[p358] A_net = (120 - 26) x 15 = 94 x 15 = 1410 mm2

[p359] N_u,Rd = 0.9 A_net f_u / gamma_M2

[p360] = 0.9 x 1410 x 430 / (1.25 x 10^3)

[p361] = 0.9 x 606300 / 1250 = 436.5 kN

[p362] 

[p363] N_pl,Rd = A_gross f_y / gamma_M0 = 120 x 15 x 275/10^3

[p364] = 495.0 kN

[p365] 

[p366] N_Rd = min(436.5, 495.0) = 436.5 kN

[p367] 80 kN < 436.5  OK (unity 0.183)

[p368] 

[p369] Step 4: Support Attachment Welds

[p370] Two weld segments, each L_eff = 120 mm, leg = 10 mm

[p371] a = 10/sqrt(2) = 7.07 mm

[p372] 

[p373] Transverse loading, angles to throat plane:

[p374] Upper: theta_1 = 30 deg

[p375] Lower: theta_2 = 60 deg

[p376] 

[p377] EN 1993-1-8 Cl 4.5.3.2, directional method.

[p378] For transverse load at angle theta:

[p379] sigma_perp = F/(a.L) x sin(theta)

[p380] tau_perp = F/(a.L) x cos(theta)

[p381] 

[p382] Per-weld transverse resistance (Eq 4.1):

[p383] R(theta) = f_u a L / (gamma_M2 sqrt(1+2cos^2(theta)))

[p384] ... simplified for pure transverse.

[p385] 

[p386] Upper weld (30 deg):

[p387] Denominator: sqrt(1+2cos^2(30)) = sqrt(1+2x0.75)

[p388] = sqrt(2.5) = 1.581

[p389] R_upper = 430 x 7.07 x 120 / (1.25 x 1.581 x 10^3)

[p390] = 364700 / 1976 = 184.6 kN

[p391] 

[p392] Lower weld (60 deg):

[p393] sqrt(1+2cos^2(60)) = sqrt(1+2x0.25) = sqrt(1.5) = 1.225

[p394] R_lower = 430 x 7.07 x 120 / (1.25 x 1.225 x 10^3)

[p395] = 364700 / 1531 = 238.2 kN

[p396] 

[p397] Load sharing by transverse resistance:

[p398] Total R = 184.6 + 238.2 = 422.8 kN

[p399] F_upper = 80 x 184.6/422.8 = 34.9 kN

[p400] F_lower = 80 x 238.2/422.8 = 45.1 kN

[p401] 

[p402] Upper unity: 34.9/184.6 = 0.189

[p403] Lower unity: 45.1/238.2 = 0.189

[p404] Equal utilisation (as expected from proportional sharing)  OK

[p405] 

[p406] Summary

[p407] Check

[p408] Resistance (kN)

[p409] Applied (kN)

[p410] Unity

[p411] Bolt shear

[p412] 135.6

[p413] 80

[p414] 0.590

[p415] Bolt bearing

[p416] 237.5

[p417] 80

[p418] 0.337

[p419] Plate net section

[p420] 436.5

[p421] 80

[p422] 0.183

[p423] Plate gross section

[p424] 495.0

[p425] 80

[p426] 0.162

[p427] Welds (combined)

[p428] 422.8

[p429] 80

[p430] 0.189

[p431] 

[p432] Conclusion

[p433] All connection components are ADEQUATE.

[p434] The governing check is bolt shear at unity 0.590. The plate and weld checks are well within capacity. The unequal-angle weld segments share load proportionally to their transverse resistances, achieving equal utilisation of 0.189 each. The connection is dominated by the single M24 bolt in shear.

[p435] 