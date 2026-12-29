[p199] Task 87 — C122: Fin Plate Weld & Stiffener Punching Shear

[p200] 

[p201] Verification Route

[p202] Verify fin plate attachment weld under V=200 kN at 50mm eccentricity, and the stiffener punching-shear hierarchy. S275 10mm plate to S275 10mm stiffener at UC 203x203x86. SS EN 1993-1-8.

[p203] 

[p204] Design Data

[p205] Parameter

[p206] Value

[p207] Column

[p208] UC 203 x 203 x 86, S355

[p209] Fin plate

[p210] 220 x 10 mm, S275

[p211] Stiffener

[p212] 10 mm, S275

[p213] V_Ed

[p214] 200 kN at 50 mm eccentricity

[p215] Weld

[p216] 2 x 220mm vert, 8mm leg, 5.6mm throat, S275

[p217] Model

[p218] Stiffener as hollow-section wall

[p219] 

[p220] Step 1: Weld Direct Shear

[p221] Two parallel welds, each L = 220 mm, a = 5.6 mm.

[p222] Each weld takes half the direct shear:

[p223] V per weld = 200/2 = 100 kN

[p224] 

[p225] tau_parallel = V/(a x L) = 100x10^3/(5.6x220) = 81.2 N/mm2

[p226] 

[p227] Step 2: Weld Eccentric Moment

[p228] M = V x e = 200 x 50 = 10000 kNmm = 10.0 kNm

[p229] Each weld takes half the moment: M/2 = 5.0 kNm

[p230] 

[p231] Section modulus per weld (vertical line):

[p232] I_w = L^3/12 = 220^3/12 = 887333 mm3 (per unit throat)

[p233] S_w = I_w/(L/2) = 887333/110 = 8067 mm2

[p234] 

[p235] Bending stress per weld:

[p236] tau_moment = M/(a x S_w) = 5.0x10^6/(5.6x8067)

[p237] = 5.0x10^6/45175 = 110.7 N/mm2

[p238] 

[p239] This acts normal to the weld line (horizontal direction)

[p240] 

[p241] Step 3: Combined Weld Stress

[p242] At ends of weld (max moment stress):

[p243] tau_parallel (vertical) = 81.2 N/mm2

[p244] tau_perp (horizontal, from moment) = 110.7 N/mm2

[p245] 

[p246] Resultant: tau_r = sqrt(81.2^2+110.7^2)

[p247] = sqrt(6593+12254) = sqrt(18848) = 137.3 N/mm2

[p248] 

[p249] Weld strength: S275: beta_w = 0.85, f_u = 430 N/mm2

[p250] f_vw,d = 430/(sqrt(3)x0.85x1.25) = 430/1.839 = 233.8 N/mm2

[p251] Unity = 137.3/233.8 = 0.587  OK

[p252] 

[p253] Directional method (Cl 4.5.3.2):

[p254] Parallel shear: tau_parallel = 81.2 N/mm2 (on throat)

[p255] Normal to throat from moment:

[p256] sigma_perp = tau_perp = 110.7/sqrt(2) = 78.3 N/mm2 each

[p257] 

[p258] Eq 4.1: sqrt(78.3^2+3(78.3^2+81.2^2))

[p259] = sqrt(6131+3(6131+6593)) = sqrt(6131+38172) = sqrt(44303)

[p260] = 210.5 N/mm2

[p261] Limit: f_u/(beta_w x gamma_M2) = 430/(0.85x1.25) = 404.7

[p262] Unity = 210.5/404.7 = 0.520  OK

[p263] 

[p264] sigma_perp limit: 0.9x430/1.25 = 309.6

[p265] 78.3 < 309.6  OK

[p266] 

[p267] Step 4: Stiffener Punching Shear Hierarchy

[p268] Idealise stiffener as hollow-section wall, t_0 = 10 mm.

[p269] Fin plate: t_1 = 10 mm, b_1 = 220 mm (depth).

[p270] 

[p271] EN 1993-1-8 Table 7.13 (or equivalent for RHS branch):

[p272] Punching shear of chord face vs plate yielding.

[p273] 

[p274] Punching shear resistance (chord face/wall):

[p275] V_p = f_y0 x t_0 x l_eff / (sqrt(3) x gamma_M5)

[p276] where l_eff is effective punching perimeter

[p277] 

[p278] For fin plate normal to wall:

[p279] l_eff = 2 x (t_1 + 2 x t_0) + 2 x h_1

[p280] where h_1 = depth of fin plate bearing = 220 mm, t_1 = 10 mm

[p281] = 2x(10+20) + 2x220 = 60+440 = 500 mm

[p282] 

[p283] V_p,Rd = 275 x 10 x 500/(sqrt(3)x1.0x10^3) = 794.0 kN

[p284] 

[p285] Plate yielding (fin plate):

[p286] N_pl = f_y1 x t_1 x b_1 / gamma_M0

[p287] = 275 x 10 x 220 / (1.0x10^3) = 605.0 kN

[p288] 

[p289] Hierarchy: plate yielding (605) < punching shear (794)

[p290] The plate yields before the stiffener punches through.

[p291] Ratio = 605/794 = 0.762

[p292] 

[p293] This is the correct hierarchy: ductile plate mechanism

[p294] governs over brittle punching shear failure.

[p295] 

[p296] Summary

[p297] Check

[p298] Unity/Result

[p299] Status

[p300] Weld simplified

[p301] 0.587

[p302] OK

[p303] Weld directional

[p304] 0.520

[p305] OK

[p306] sigma_perp

[p307] 78.3 < 309.6

[p308] OK

[p309] Hierarchy

[p310] Plate yields first (605 < 794)

[p311] OK

[p312] 

[p313] Conclusion

[p314] Fin plate attachment weld and stiffener punching-shear hierarchy are ADEQUATE.

[p315] The twin vertical fillet welds pass at 0.52-0.59 for 200 kN at 50 mm eccentricity. The punching-shear hierarchy confirms that fin plate yielding (605 kN) governs over stiffener wall punching (794 kN), ensuring a ductile mechanism.

[p316] 