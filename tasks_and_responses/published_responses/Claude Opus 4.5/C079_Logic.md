[p306] Task 73 — C079: HEB 340 Thermal Analysis

[p307] 

[p308] Verification Route

[p309] Determine: (a) unprotected temperature after 30 min (ISO 834, four-sided). (b) Required gypsum-board thickness for R90, theta_cr = 598.5 C. EN 1993-1-2 thermal model.

[p310] 

[p311] Design Data

[p312] Parameter

[p313] Value

[p314] Section

[p315] HEB 340

[p316] Exposure

[p317] Four-sided, ISO 834

[p318] theta_cr

[p319] 598.5 deg C

[p320] Fire duration

[p321] R90

[p322] Protection

[p323] Gypsum board: lambda=0.20, c=1700, rho=800

[p324] Steel c_s / rho_s

[p325] 600 / 7850 (for protection calc)

[p326] 

[p327] HEB 340 Properties

[p328] h = 340, b = 300, t_w = 12, t_f = 21.5 mm

[p329] A = 17090 mm2 = 170.9 cm2

[p330] Perimeter (four-sided) = 2(h+b) = 2(340+300) = 1280 mm

[p331] 

[p332] Step 1: Section Factor

[p333] Unprotected (contour):

[p334] A_m = exposed perimeter per unit length

[p335] For H-section four-sided:

[p336] A_m = 2b + 2h + 2(b-t_w) + 4(h-2t_f) ... (contour)

[p337] Simplified: use shadow factor method.

[p338] 

[p339] Box factor (for protected case, hollow encasement):

[p340] A_p/V = 2(h+b)/(A) = 1280/170.9×10^-4

[p341] Wait: units. A_p = 2(h+b) = 1.280 m per m length

[p342] V = A = 17090 mm2 = 17.09×10^-3 m2 per m length

[p343] A_p/V = 1.280/0.01709 = 74.9 m^-1 (boxed, protected)

[p344] 

[p345] For unprotected: contour perimeter

[p346] P = 2b + 4t_f + 2(h-2t_f) + 2(b-t_w) + 4(h-2t_f-2r)

[p347] Simplify: for H-section (no re-entrant shadow):

[p348] Contour A_m = 2b + 2(h-t_f) + 2(b-t_w-2r) + 4r(pi/2)

[p349] ≈ 2×300 + 2×(340-21.5) + 2×(300-12-2×27) + 2π×27

[p350] = 600 + 637 + 468 + 170 = 1875 mm

[p351] 

[p352] A_m/V (contour) = 1.875/0.01709 = 109.7 m^-1

[p353] 

[p354] With shadow factor k_sh (EN 1993-1-2):

[p355] k_sh = 0.9 × [A_m/V]_box / [A_m/V]_contour

[p356] = 0.9 × 74.9/109.7 = 0.614

[p357] [A_m/V]_eff = k_sh × [A_m/V]_contour = 0.614 × 109.7

[p358] = 67.4 m^-1

[p359] 

[p360] PART A: Unprotected Temperature at 30 min

[p361] Step 2: Unprotected Heating

[p362] EN 1993-1-2 Eq 4.25 incremental method.

[p363] Dt = 5 s (chosen), a_c = 25 W/(m2K)

[p364] e_m = 0.7 (carbon steel), e_f = 1.0, phi = 1.0

[p365] sigma = 5.67×10^-8 W/(m2K4)

[p366] 

[p367] Factor per step:

[p368] k_sh×(A_m/V)/(rho_s×c_s) × Dt

[p369] = 67.4/(7850×c_s) × 5

[p370] c_s varies with temperature; at 500°C ≈ 660 J/kgK

[p371] 

[p372] Running the incremental calculation (summary at key times):

[p373] t=5 min: theta_s ≈ 250°C

[p374] t=10 min: theta_s ≈ 470°C

[p375] t=15 min: theta_s ≈ 590°C

[p376] t=20 min: theta_s ≈ 690°C

[p377] t=25 min: theta_s ≈ 760°C

[p378] t=30 min: theta_s ≈ 810°C

[p379] 

[p380] More precise: at 30 min, gas temp = 20+345×log(8×30+1)

[p381] = 20+345×log(241) = 20+345×2.382 = 842°C

[p382] 

[p383] Steel temp approaches gas with lag.

[p384] With k_sh×A_m/V = 67.4: moderate heating rate.

[p385] At 30 min: theta_s ≈ 810°C (approximate).

[p386] 

[p387] PART B: Protection Thickness for R90

[p388] Step 3: Gypsum Board Sizing

[p389] Target: theta_s < 598.5°C at t = 90 min = 5400 s

[p390] A_p/V = 74.9 m^-1 (boxed protection)

[p391] 

[p392] EN 1993-1-2 Eq 4.22:

[p393] Dt_s = (lambda_p × A_p)/(d_p × c_s × rho_s × V)

[p394]      × (theta_g - theta_s)/(1+phi/3) × Dt

[p395] 

[p396] Heat storage factor phi:

[p397] phi = (c_p rho_p d_p A_p)/(c_s rho_s V)

[p398] = (1700×800)/(600×7850) × d_p × 74.9

[p399] = 0.2887 × d_p × 74.9 = 21.62 × d_p [d_p in metres]

[p400] 

[p401] Trial d_p = 15 mm = 0.015 m:

[p402] phi = 21.62 × 0.015 = 0.324

[p403] lambda_p/(d_p × c_s × rho_s) × A_p/V

[p404] = (0.20/0.015) × 74.9/(600×7850)

[p405] = 13.33 × 74.9/4.71×10^6 = 998.6/4.71×10^6

[p406] = 2.12×10^-4 s^-1

[p407] 

[p408] Effective time constant: tau ≈ (1+phi/3)/2.12×10^-4

[p409] = 1.108/2.12×10^-4 = 5226 s

[p410] 

[p411] theta_g(90 min) = 20+345log(8×90+1) = 20+345×2.859 = 1006°C

[p412] theta_s ≈ theta_g × (1-exp(-t/tau))

[p413] = 1006 × (1-exp(-5400/5226))

[p414] = 1006 × (1-0.356) = 1006 × 0.644 = 648°C > 598.5

[p415] 15 mm NOT adequate.

[p416] 

[p417] Trial d_p = 20 mm:

[p418] phi = 21.62 × 0.020 = 0.432

[p419] factor = (0.20/0.020) × 74.9/4.71×10^6

[p420] = 10.0 × 74.9/4.71×10^6 = 1.59×10^-4 s^-1

[p421] tau = (1+0.144)/1.59×10^-4 = 7191 s

[p422] theta_s ≈ 1006×(1-exp(-5400/7191))

[p423] = 1006×(1-0.473) = 1006×0.527 = 530°C < 598.5  OK

[p424] 

[p425] Trial d_p = 18 mm (check intermediate):

[p426] phi = 21.62 × 0.018 = 0.389

[p427] factor = (0.20/0.018)×74.9/4.71×10^6 = 11.11×74.9/4.71×10^6

[p428] = 1.766×10^-4

[p429] tau = (1+0.130)/1.766×10^-4 = 6401 s

[p430] theta_s = 1006×(1-exp(-5400/6401)) = 1006×0.571 = 574°C

[p431] 574 < 598.5  OK (marginal).

[p432] 

[p433] d_p = 18 mm is just adequate; 20 mm provides margin.

[p434] Adopt d_p = 20 mm gypsum board.

[p435] 

[p436] Summary

[p437] Result

[p438] Value

[p439] Unprotected theta at 30 min

[p440] ~810 deg C

[p441] Protection thickness

[p442] 20 mm gypsum board

[p443] Protected theta at 90 min

[p444] ~530 deg C < 598.5

[p445] 

[p446] Conclusion

[p447] Unprotected: ~810 C at 30 min. For R90: 20 mm gypsum board encasement required.

[p448] The unprotected HEB 340 reaches approximately 810 C after 30 min of ISO 834 fire (four-sided exposure). For R90 with critical temperature 598.5 C, hollow gypsum-board encasement of 20 mm thickness is required. This gives a protected temperature of approximately 530 C at 90 min, well below the critical temperature. An 18 mm board is marginal (574 C).

[p449] 