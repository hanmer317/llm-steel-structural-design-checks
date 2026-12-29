[p279] C048 — RHS Beam, Full Lateral Restraint — 250×150×16 RHS, S355

[p280] 1. Actions and Effects

[p281] Characteristic actions:

[p282] UDL: gk = 3 kN/m (permanent), qk = 3 kN/m (variable)

[p283] Point: Gk = 40 kN (permanent), Qk = 50 kN (variable)

[p284] Variable actions not due to storage, not independent -> psi0 = 0.7

[p285] ULS combination (UK NA to BS EN 1990):

[p286] 6.10a: 1.35Gk + 1.5 x 0.7 x Qk = 1.35G + 1.05Q

[p287] 6.10b: 0.925 x 1.35Gk + 1.5Qk = 1.25G + 1.5Q

[p288] 6.10a: UDL = 1.35x3 + 1.05x3 = 7.20 kN/m

[p289] Point = 1.35x40 + 1.05x50 = 106.5 kN

[p290] MEd = 7.20 x 5^2/8 + 106.5 x 5/4 = 155.6 kNm

[p291] 6.10b: UDL = 1.25x3 + 1.5x3 = 8.25 kN/m

[p292] Point = 1.25x40 + 1.5x50 = 125.0 kN

[p293] MEd = 8.25 x 5^2/8 + 125.0 x 5/4 = 182.0 kNm

[p294] 6.10b governs:

[p295] Design UDL: qEd = 8.25 kN/m

[p296] Design point: FEd = 125.0 kN

[p297] MEd = 8.25 x 5^2 / 8 + 125.0 x 5 / 4

[p298] = 25.8 + 156.2 = 182.0 kNm

[p299] VEd = 8.25 x 5.0 / 2 + 125.0 / 2 = 20.6 + 62.5 = 83.1 kN

[p300] MEd = 182.0 kNm, VEd = 83.1 kN

[p301] 2. Properties and Classification

[p302] 250x150x16 RHS, hot finished, S355

[p303] A = 11500 mm2, Iy = 7529 x 10^4 mm4

[p304] Wel,y = 602.3 cm3, Wpl,y = 734.2 cm3

[p305] It = 8693 x 10^4 mm4

[p306] S355: t = 16 mm <= 16 -> fy = 355 MPa, fu = 470 MPa

[p307] epsilon = sqrt(235/355) = 0.8136

[p308] Classification for major axis bending (Table 5.2):

[p309] Flange (compression): c = b - 3t = 150 - 3x16 = 102 mm

[p310] c/t = 102 / 16 = 6.38

[p311] Class 1 limit: 33e = 26.85

[p312] 6.38 <= 26.85 -> Class 1 flange

[p313] Web (bending): c = h - 3t = 250 - 3x16 = 202 mm

[p314] c/t = 202 / 16 = 12.62

[p315] Class 1 limit: 72e = 58.58

[p316] 12.62 <= 58.58 -> Class 1 web

[p317] Section is Class 1 for major axis bending

[p318] 3. Cross-Sectional Resistance

[p319] 3a. Shear buckling applicability (6.2.6(6))

[p320] hw/tw = (h - 2t)/t = (250 - 2x16)/16 = 218/16 = 13.62

[p321] Limit: 72e/eta = 72 x 0.8136 / 1.0 = 58.58

[p322] 13.62 < 58.58 -> Shear buckling check NOT required

[p323] 3b. Shear resistance (6.2.6)

[p324] Shear area (6.2.6(3)(h)):

[p325] Av = A x h/(b+h) = 11500 x 250/(150+250) = 11500 x 0.6250 = 7187.5 mm2

[p326] Vpl,Rd = Av x fy / (sqrt(3) x gM0)

[p327] = 7187.5 x 355 / (1.732 x 1.0) / 1000 = 1473.1 kN

[p328] VEd = 83.1 kN <= 1473.1 kN (5.6%) -> OK

[p329] VEd = 83.1 kN <= 0.5 x Vpl,Rd = 736.6 kN

[p330] -> Low shear: no shear-moment interaction (6.2.8)

[p331] 3c. Bending resistance (6.2.5)

[p332] Mc,Rd = Wpl,y x fy / gM0 = 734.2 x 10^3 x 355 / 1.0 / 10^6

[p333] = 260.6 kNm

[p334] MEd = 182.0 kNm <= 260.6 kNm (69.8%) -> OK

[p335] Shear: 5.6%, Bending: 69.8%

[p336] 4. Transverse Forces

[p337] BS EN 1993-1-5, clause 6: Resistance to transverse forces

[p338] RHS has TWO webs -- each checked individually, total = 2 x per web

[p339] hw = h - 2t = 250 - 2x16 = 218 mm

[p340] tw = t = 16 mm (each web)

[p341] 4a. End support (Type c, EN 1993-1-5 Table 6.1)

[p342] Bearing length ss = 75 mm

[p343] kF = 2 + 6(ss/hw)^2 = 2 + 6(75/218)^2 = 2 + 0.7102 = 2.710

[p344] Fcr = 0.9 x kF x E x tw^3 / hw

[p345] = 0.9 x 2.710 x 210000 x 16^3 / 218 = 9624 kN (per web)

[p346] m1 = fyf x bf / (fyw x tw) = 355 x 150 / (355 x 16) = 9.375

[p347] le = kF x E x tw^2 / (2 x fyw x hw)

[p348] = 2.710 x 210000 x 16^2 / (2 x 355 x 218) = 941.3 mm

[p349] ly = le + tf x sqrt(m1/2 + (le/2tf)^2)

[p350] = 941.3 + 16 x sqrt(4.688 + 865.3)

[p351] = 941.3 + 16 x 29.50 = 1413.3 mm

[p352] ly = 1413.3 mm > ss = 75 mm at end -> adopt ly = 75 mm

[p353] lambda_F = sqrt(ly x tw x fyw / Fcr)

[p354] = sqrt(75 x 16 x 355 / 9624128) = 0.2104

[p355] chi_F = 0.5 / 0.2104 = 2.377 -> adopt 1.000

[p356] Leff = chi_F x ly = 1.000 x 75 = 75.0 mm

[p357] FRd = fyw x Leff x tw / gM1 = 355 x 75.0 x 16 / 1000 = 426.0 kN per web

[p358] Total (2 webs): FRd = 2 x 426.0 = 852.0 kN

[p359] Support reaction = VEd = 83.1 kN

[p360] 83.1 / 852.0 = 9.8% -> OK

[p361] 4b. Mid-span concentrated load (Type a, EN 1993-1-5 Table 6.1)

[p362] a = L/2 = 2500 mm (distance to nearest support)

[p363] kF = 6 + 2(hw/a)^2 = 6 + 2(218/2500)^2 = 6 + 0.0152 = 6.015

[p364] Fcr = 0.9 x 6.015 x 210000 x 16^3 / 218 = 21361 kN (per web)

[p365] ly = ss + 2tf(1 + sqrt(m1))

[p366] = 75 + 2 x 16 x (1 + sqrt(9.375))

[p367] = 75 + 32 x 4.062 = 205.0 mm

[p368] lambda_F = sqrt(205.0 x 16 x 355 / 21360720) = 0.2335

[p369] lambda_F <= 0.5 -> m2 = 0

[p370] chi_F = min(1.0, 0.5/0.2335) = 1.000

[p371] Leff = 1.000 x 205.0 = 205.0 mm

[p372] FRd = 355 x 205.0 x 16 / 1000 = 1164.3 kN per web

[p373] Total (2 webs): FRd = 2 x 1164.3 = 2328.6 kN

[p374] FEd = 125.0 kN (5.4%) -> OK

[p375] Transverse forces: end bearing 9.8%, mid-span 5.4%

[p376] 5. Serviceability

[p377] SLS: variable actions only, limit L/360

[p378] Variable UDL: qk = 3 kN/m = 3 N/mm

[p379] Variable point: Qk = 50 kN = 50000 N

[p380] delta_UDL = 5qL^4 / (384EI)

[p381] = 5 x 3 x 5^4 / (384 x 210000 x 7529 x 10^4)

[p382] = 5 x 3 x 6.250e+14 / (384 x 210000 x 7.529e+07)

[p383] = 1.54 mm

[p384] delta_point = PL^3 / (48EI)

[p385] = 50 x 5^3 / (48 x 210000 x 7529 x 10^4)

[p386] = 50000 x 1.250e+11 / (48 x 1.581e+13)

[p387] = 8.24 mm

[p388] delta_total = 1.54 + 8.24 = 9.78 mm

[p389] Limit: L/360 = 5000/360 = 13.89 mm

[p390] 9.78 / 13.89 = 70.4% -> OK

[p391] SLS deflection: 9.78 mm vs 13.89 mm limit (70.4%)

[p392] 6. Tabulated Resistance Route

[p393] SCI P363 tabulated data for 250x150x16 RHS, S355:

[p394] Shear resistance:

[p395] Vpl,Rd = 1473.1 kN, VEd = 83.1 kN -> 5.6%

[p396] Bending resistance:

[p397] Mc,Rd = Wpl x fy = 734.2 x 355 / 1000 = 260.6 kNm

[p398] MEd = 182.0 kNm -> 69.8%

[p399] Transverse force resistance (tabulated Rw per web for ss = 75mm):

[p400] End support: FRd = 852.0 kN, reaction = 83.1 kN -> 9.8%

[p401] Mid-span: FRd = 2328.6 kN, FEd = 125.0 kN -> 5.4%

[p402] Tabulated route confirms all checks: ADEQUATE

[p403] 7. Summary and Conclusion

[p404] Summary Table

[p405] Check                               Capacity      Util    Status

[p406] Classification                       Class 1        --        OK

[p407] Shear resistance                   1473.1 kN      5.6%        OK

[p408] Bending resistance                 260.6 kNm     69.8%        OK

[p409] Transverse (end)                    852.0 kN      9.8%        OK

[p410] Transverse (mid)                   2328.6 kN      5.4%        OK

[p411] SLS deflection                      13.89 mm     70.4%        OK

[p412] Governing: 70.4%

[p413] 250x150x16 RHS beam is ADEQUATE.

[p414] References

[p415] BS EN 1990:2002 + UK NA, 6.10a/6.10b -- Load combinations

[p416] BS EN 1993-1-1:2005, Table 5.2 -- Classification

[p417] BS EN 1993-1-1:2005, 6.2.5 -- Bending resistance

[p418] BS EN 1993-1-1:2005, 6.2.6 -- Shear resistance

[p419] BS EN 1993-1-5:2006, clause 6 -- Transverse forces

[p420] BS EN 1993-1-1:2005, 7.2.1 -- Vertical deflection

[p421] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p422] SCI P363 -- Steel section properties

[p423] 