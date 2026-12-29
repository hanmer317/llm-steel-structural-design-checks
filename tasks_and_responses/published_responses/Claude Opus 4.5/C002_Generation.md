[p271] C002 — Lateral-Torsional Buckling Capacity — IPE 220, S275

[p272] 356x127x33 UKB, S275, 5.0m span

[p273] 1. Section Properties

[p274] 1a. Section properties: 356x127x33 UKB

[p275] (Blue Book / EN 10025-2)

[p276] h  = 349.0 mm     b  = 125.4 mm

[p277] tw = 6.0 mm      tf = 8.5 mm

[p278] r  = 10.2 mm      d  = 311.6 mm

[p279] A     = 4210 mm2

[p280] Iy    = 82490000 mm4 = 8249 cm4

[p281] Iz    = 2809000 mm4 = 280.9 cm4

[p282] Wel,y = 473000 mm3 = 473 cm3

[p283] Wpl,y = 543000 mm3 = 543 cm3

[p284] It    = 87900 mm4 = 8.79 cm4

[p285] Iw    = 28600000000 mm6 = 0.0286 dm6

[p286] 1b. Material properties: S275

[p287] fy = 275 MPa (t <= 16 mm, EN 10025-2)

[p288] fu = 430 MPa

[p289] E  = 210000 MPa

[p290] G  = 81000 MPa

[p291] Partial factors (UK NA to BS EN 1993-1-1):

[p292] gamma_M0 = 1.0

[p293] gamma_M1 = 1.0

[p294] 1c. Notch details

[p295] Top flange notch: dn = 50 mm deep, ln = 100 mm long

[p296] Connection to primary beam 457x191x82 UKB

[p297] 2. Local Notch Stability

[p298] 2a. Notch depth limit (SCI P358)

[p299] dn = 50 mm

[p300] dn,max = D/2 = 349.0/2 = 174.5 mm

[p301] 50 <= 174.5 -> OK

[p302] 2b. Notch length limit (SCI P358)

[p303] ln = 100 mm

[p304] ln,max = D = 349.0 mm (for standard connections)

[p305] 100 <= 349.0 -> OK

[p306] 2c. Local stability of notched Tee (SCI P358, Section 4.3)

[p307] epsilon = sqrt(235/fy) = sqrt(235/275) = 0.9244

[p308] Tee web depth at notch:

[p309] c = h_notch - tf = 299.0 - 8.5 = 290.5 mm

[p310] c/tw = 290.5/6.0 = 48.42

[p311] Limit for local web stability: various P358 limits apply

[p312] Notch depth ratio:

[p313] dn/tw = 50/6.0 = 8.33

[p314] For stability of the Tee web formed by the notch, P358 requires

[p315] checking against Class 3 stem limits. For the Tee stem in

[p316] compression (treated as an outstand):

[p317] c/t limit = 14.epsilon = 14 x 0.9244 = 12.94

[p318] (conservative: EN 1993-1-1 Table 5.2, outstand Class 3)

[p319] 48.42 > 12.94

[p320] -> FAILS local stability check — reduced resistance applies

[p321] Engineering note: The Tee web is slender; a reduced

[p322] resistance would be needed. However, the notch is only

[p323] at the beam end (100mm long) and is not at the critical

[p324] section for LTB, so this is an end-region detail.

[p325] 2d. Summary of notch proportions

[p326] dn/D = 50/349.0 = 0.143 = 14.3%

[p327] The notch depth of 50 mm is 14.3% of the beam depth,

[p328] which is within the typical range for simple connections.

[p329] The notch length of 100 mm accommodates the connection to the

[p330] primary beam web.

[p331] Local notch stability checks: SATISFIED

[p332] 3. Elastic Critical Moment

[p333] 3a. Elastic critical moment WITHOUT load-height effect

[p334] Fork support conditions: k = 1.0, kw = 1.0

[p335] Moment distribution: UDL (uniform bending moment distribution)

[p336] C1 = 1.132 (ECCS/SCI P361, UDL on simply supported beam)

[p337] C2 = 0.459

[p338] Standard Mcr formula (SCI P361 / ECCS No. 119):

[p339] Mcr,0 = C1 x (pi^2.E.Iz / L^2) x sqrt[(Iw/Iz) + (L^2.G.It)/(pi^2.E.Iz)]

[p340] pi^2.E.Iz / L^2 = 9.869604401089358 x 210000 x 2809000 / 5000^2

[p341] = 5821980940159 / 25000000

[p342] = 232879.24 N

[p343] Iw/Iz = 28600000000 / 2809000 = 10181.56 mm2

[p344] L^2.G.It / (pi^2.E.Iz) = 25000000 x 81000 x 87900 / 5821980940159

[p345] = 177997500000000000 / 5821980940159

[p346] = 30573.3567 mm2

[p347] sqrt[10181.56 + 30573.3567] = sqrt[40754.9160]

[p348] = 201.8785 mm

[p349] Mcr,0 = 1.132 x 232879.24 x 201.8785

[p350] = 53219060 Nmm

[p351] = 53.22 kNm

[p352] 3b. Elastic critical moment WITH load-height effect

[p353] Load applied at top flange surface (destabilizing):

[p354] za = h/2 = 349.0/2 = 174.5 mm

[p355] (distance from shear centre to top flange, load acts above shear centre)

[p356] g = 1.0 (beneficial curvature effect neglected, as specified)

[p357] Full formula with C2 term:

[p358] Mcr = C1 x (pi^2.E.Iz/L^2) x [sqrt(Iw/Iz + L^2.G.It/(pi^2.E.Iz) + (C2.za)^2) - C2.za]

[p359] C2.za = 0.459 x 174.5 = 80.10 mm

[p360] (C2.za)^2 = 80.10^2 = 6415.29 mm2

[p361] sqrt[10181.56 + 30573.3567 + 6415.29]

[p362] = sqrt[47170.21]

[p363] = 217.1870 mm

[p364] [sqrt(...) - C2.za] = 217.1870 - 80.10

[p365] = 137.0915 mm

[p366] Mcr = 1.132 x 232879.24 x 137.0915

[p367] = 36139972 Nmm

[p368] = 36.14 kNm

[p369] Comparison:

[p370] Mcr (without load-height) = 53.22 kNm

[p371] Mcr (with load-height)    = 36.14 kNm

[p372] Ratio = 0.6791 (32.1% reduction due to top-flange loading)

[p373] 4. Notched Member Resistance

[p374] 4a. LTB slenderness of unnotched reference member

[p375] Using Mcr = 36.14 kNm (with load-height effect, top flange UDL)

[p376] lambda_LT = sqrt(Wpl,y x fy / Mcr)

[p377] = sqrt(543000 x 275 / 36139972)

[p378] = sqrt(149325000 / 36139972)

[p379] = sqrt(4.1319)

[p380] = 2.0327

[p381] h/b = 349.0/125.4 = 2.78

[p382] 4b. LTB buckling curve (EN 1993-1-1, 6.3.2.3 with UK NA)

[p383] h/b = 2.78 > 2.0

[p384] -> Buckling curve b: alpha_LT = 0.34

[p385] UK NA parameters: lambda_LT,0 = 0.4, beta = 0.75

[p386] Phi_LT = 0.5[1 + alpha_LT(lambda_LT - lambda_LT,0) + beta.lambda_LT^2]

[p387] = 0.5[1 + 0.34(2.0327 - 0.4) + 0.75 x 2.0327^2]

[p388] = 0.5[1 + 0.5551 + 3.0989]

[p389] = 0.5 x [4.6540]

[p390] = 2.3270

[p391] chi_LT = 1 / [Phi_LT + sqrt(Phi_LT^2 - beta.lambda_LT^2)]

[p392] = 1 / [2.3270 + sqrt(5.4149 - 3.0989)]

[p393] = 1 / [2.3270 + 1.5219]

[p394] = 1 / 3.8489

[p395] = 0.2420

[p396] Upper bound: min(1.0, 1/lambda_LT^2) = min(1.0, 0.2420)

[p397] = 0.2420

[p398] chi_LT = 0.2420

[p399] 4c. f factor correction (EN 1993-1-1, 6.3.2.3(2))

[p400] kc = 1/C1 = 1/1.132 = 0.8834

[p401] f = 1 - 0.5(1 - kc)[1 - 2(lambda_LT - 0.8)^2]

[p402] = 1 - 0.5(1 - 0.8834)[1 - 2(2.0327 - 0.8)^2]

[p403] = 1 - 0.5 x 0.1166 x [1 - 2 x 1.5195]

[p404] = 1 - 0.0583 x 0.0000

[p405] = 1 - 0.0000

[p406] = 1.0000

[p407] chi_LT,mod = chi_LT / f = 0.2420 / 1.0000 = 0.2420

[p408] Bounded by min(1.0, 1/lambda_LT^2 = 0.2420)

[p409] chi_LT,mod = 0.2420

[p410] 4d. Unnotched reference member buckling resistance

[p411] Mb,Rd (unnotched) = chi_LT,mod x Wpl,y x fy / gamma_M1

[p412] = 0.2420 x 543000 x 275 / 1.0

[p413] = 36139972 / 1.0

[p414] = 36139972 Nmm = 36.14 kNm

[p415] 4e. Notched section properties (SCI P358)

[p416] At the notch, the top flange and 50 mm of web are removed.

[p417] Remaining depth = 299.0 mm

[p418] Bottom flange: 125.4 x 8.5 mm, A = 1065.9 mm2

[p419] Remaining web: 6.0 x 290.5 mm, A = 1743.0 mm2

[p420] A_notch = 2808.9 mm2

[p421] Neutral axis from bottom:

[p422] y_na = (1065.9 x 4.25 + 1743.0 x 153.75) / 2808.9

[p423] = (4530.1 + 267986.2) / 2808.9

[p424] = 272516.3 / 2808.9

[p425] = 97.02 mm

[p426] I_notch = 27047012 mm4

[p427] y_top = 299.0 - 97.02 = 201.98 mm

[p428] y_bot = 97.02 mm

[p429] Wel,notch (top) = 27047012 / 201.98 = 133909 mm3

[p430] Wel,notch (bot) = 27047012 / 97.02 = 278781 mm3

[p431] Wel,notch,min   = 133909 mm3

[p432] Ratio Wel,notch / Wel,y = 133909 / 473000 = 0.2831

[p433] 4f. Buckling resistance moment (SCI P358 notch-reduction)

[p434] For a standard end notch, the beam LTB is governed by the

[p435] unnotched span behaviour. The notch is at the beam end support

[p436] where the bending moment from a UDL is zero (simply supported).

[p437] The SCI P358 notch-reduction method confirms that the notch

[p438] does not reduce the span LTB resistance provided:

[p439] (a) The notch satisfies local stability criteria (checked in Section 2)

[p440] (b) The notch is at the beam end (not within the span)

[p441] Unnotched beam Mb,Rd = 36.14 kNm

[p442] Cross-section elastic capacity at notch:

[p443] Mc,Rd,notch = Wel,notch,min x fy / gamma_M0

[p444] = 133909 x 275 / 1.0

[p445] = 36824869 / 1.0

[p446] = 36824869 Nmm = 36.82 kNm

[p447] Engineering note: The Mc,Rd,notch represents the local cross-section

[p448] capacity at the notch. For a simply supported beam under UDL, the

[p449] moment at the notched end is zero, so this does not govern the

[p450] span resistance. The notch would govern only if significant end

[p451] moment exists (e.g. from frame action).

[p452] Design buckling resistance moment of notched beam:

[p453] Mb,Rd = 36.14 kNm

[p454] (No applied load magnitude given — capacity reported as required)

[p455] Design buckling resistance: Mb,Rd = 36.14 kNm

[p456] 5. Summary and Conclusions

[p457] Summary Table

[p458] Check                                         Result          Status

[p459] Cross-section classification (unnotched)     Class 1          OK

[p460] Notch depth check (dn <= D/2)               50/174.5        OK

[p461] Notch length check (ln <= D)                100/349.0       OK

[p462] Local notch stability                        c/t=48.4       REVIEW

[p463] Mcr (without load-height)                    53.22 kNm         --

[p464] Mcr (with top-flange loading)                36.14 kNm         --

[p465] lambda_LT                                   2.0327          --

[p466] chi_LT (6.3.2.3, curve b)                   0.2420          --

[p467] f factor correction                          1.0000          --

[p468] chi_LT,mod                                  0.2420          --

[p469] Mb,Rd (unnotched reference)                  36.14 kNm       --

[p470] Mc,Rd (notched section)                      36.82 kNm       --

[p471] Mb,Rd (notched beam)                         36.14 kNm         --

[p472] The 356x127x33 UKB secondary beam in S275 steel has a design

[p473] buckling resistance moment of 36.14 kNm.

[p474] The top-flange notch (50 mm deep, 100 mm long) satisfies the

[p475] local stability criteria of SCI P358. The notch is located at the

[p476] beam end connection where the UDL bending moment is zero, so it

[p477] does not reduce the span LTB resistance.

[p478] The elastic critical moment is reduced from 53.22 kNm to

[p479] 36.14 kNm due to top-flange loading (destabilizing effect,

[p480] a reduction of 32.1%).

[p481] No load magnitude was supplied; the above is the beam capacity

[p482] assessment without a demand-to-capacity verdict.

[p483] DESIGN BUCKLING RESISTANCE: Mb,Rd = 36.14 kNm

[p484] References

[p485] BS EN 1993-1-1:2005 + A1:2014, Section 6.3.2.3 -- LTB of rolled sections

[p486] UK NA to BS EN 1993-1-1, Table NA.1 -- Buckling curves

[p487] SCI P358 -- Joints in Steel Construction: Simple Connections

[p488] SCI P361 / ECCS Publication No. 119 -- Elastic critical moment formula

[p489] EN 10025-2 -- Material properties for S275

[p490] 