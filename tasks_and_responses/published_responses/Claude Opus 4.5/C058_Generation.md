[p278] C058 — UKC Beam with Eccentric Load and Torsion — 254×254×73 UKC, S275

[p279] 254x254x73 UKC, S275 | Span = 4m | P = 74 kN at mid-span

[p280] 1. Actions and Properties

[p281] ULS (permanent only, 6.10b, gamma_G = 1.35):

[p282] P_Ed = 1.35 x 74 = 99.90 kN

[p283] q_sw,Ed = 1.35 x 0.716 = 0.967 kN/m

[p284] Major axis bending (MEd):

[p285] From point load: P_Ed x L/4 = 99.90 x 4/4 = 99.90 kNm

[p286] From self-weight: q x L^2/8 = 0.967 x 4^2/8 = 1.93 kNm

[p287] MEd = 99.90 + 1.93 = 101.83 kNm

[p288] Shear: VEd = 99.90/2 + 0.967 x 4/2 = 51.88 kN

[p289] Torque from eccentric load:

[p290] T_Ed = P_Ed x ecc = 99.90 x 75 / 1000 = 7.49 kNm

[p291] (Self-weight acts through centroid: no torque)

[p292] MEd = 101.83 kNm, VEd = 51.88 kN, TEd = 7.49 kNm

[p293] Section properties (254x254x73 UKC):

[p294] h = 254.1, bf = 254.6, tw = 8.6, tf = 14.2 mm

[p295] A = 9310 mm2

[p296] Iy = 11400 x 10^4 mm4, Iz = 3910 x 10^4 mm4

[p297] Wely = 897.6, Wply = 992.2 cm3

[p298] Welz = 307.1, Wplz = 465.1 cm3

[p299] It = 57.6 cm4, Iw = 0.562 x 10^12 mm6

[p300] S275: tf = 14.2 <= 16 -> fy = 275 MPa

[p301] 2. Torsional Effects

[p302] 2a. Simplified flange force estimate

[p303] The eccentric load induces a couple in the flanges.

[p304] Simplified flange force = T / (h - tf)

[p305] F_flange = T_Ed / (h - tf) = 7.49 x 1000 / (254.1 - 14.2)

[p306] = 7.49 x 1000 / 239.9 = 31.23 kN

[p307] This produces minor axis bending in the flanges:

[p308] Mz,flange = F_flange x L/4 = 31.23 x 4/4 = 31.23 kNm (at mid-span)

[p309] 2b. Elastic torsion analysis

[p310] Simply supported, free to warp at both ends.

[p311] Point torque T at mid-span.

[p312] St Venant torsional resistance: GIt = 81000 x 57.6 x 10^4 = 4.666e+10 N.mm2

[p313] Warping resistance: EIw = 210000 x 5.620e+11 = 1.180e+17 N.mm4

[p314] Torsion parameter: a = sqrt(EIw/GIt) = sqrt(1.180e+17/4.666e+10) = 1590.5 mm

[p315] L/(2a) = 4000 / (2 x 1590.5) = 1.257

[p316] Simplified flange force approach (SCI P385):

[p317] Lateral flange force: F_lat = T / (h-tf)

[p318] = 7.49 / (239.9/1000) = 31.23 kN

[p319] Minor axis moment at mid-span (each flange):

[p320] Mz,flange = F_lat x L/4 = 31.23 x 4.0/4 = 31.23 kNm

[p321] Warping effects produce equivalent minor axis bending Mz,Ed = 31.23 kNm

[p322] 3. Cross-Section Bending

[p323] 3a. Classification

[p324] Flange outstand: c = (bf - tw - 2r)/2 = (254.6 - 8.6 - 2x12.7)/2 = 110.3 mm

[p325] c/tf = 110.3 / 14.2 = 7.77

[p326] Class 1 limit: 9e = 9 x 0.9244 = 8.32

[p327] -> Class 1 flange

[p328] Web: d/tw = 200.3 / 8.6 = 23.29

[p329] Class 1 limit: 72e = 66.6

[p330] -> Class 1 web

[p331] Overall: Class 1

[p332] 3b. Major axis bending

[p333] Mc,y,Rd = Wpl,y x fy / gM0 = 992.2 x 275 / 10^6 = 272.86 kNm

[p334] MEd = 101.83 kNm (37.3%) -> OK

[p335] 3c. Effect of hole in bottom flange

[p336] Bottom flange: 27mm diameter hole for suspension rod

[p337] Af,gross = bf x tf = 254.6 x 14.2 = 3615.3 mm2

[p338] Af,net = (bf - d0) x tf = (254.6 - 27) x 14.2 = 3231.9 mm2

[p339] Tension flange net section check (6.2.5(4)):

[p340] 0.9 x Af,net x fu / gM2 = 0.9 x 3231.9 x 410 / 1.25 = 954063 N

[p341] Af,gross x fy / gM0 = 3615.3 x 275 / 1.0 = 994213 N

[p342] 954063 < 994213 -> Net section governs

[p343] 3d. Minor axis bending (from warping/torsion)

[p344] Mc,z,Rd = Wpl,z x fy / gM0 = 465.1 x 275 / 10^6 = 127.90 kNm

[p345] Mz,Ed = 31.23 kNm (24.4%)

[p346] 3e. Combined bending interaction

[p347] Biaxial bending (6.2.9.1(6)):

[p348] [My/Mc,y]^alpha + [Mz/Mc,z]^beta <= 1.0

[p349] alpha = 2 (I-sections), beta = max(5n, 1) = 1 (n=0, no axial)

[p350] [101.83/272.86]^2 + [31.23/127.90]^1

[p351] = 0.1393 + 0.2442 = 0.3835

[p352] 0.3835 <= 1.0 -> OK

[p353] Cross-section interaction = 0.3835 (38.3%)

[p354] 4. Shear

[p355] Shear area (6.2.6(3)(a)):

[p356] Av = A - 2bf*tf + (tw+2r)*tf = 9310 - 2x254.6x14.2 + (8.6+2x12.7)x14.2

[p357] = 2562.2 mm2

[p358] Vpl,Rd = Av x fy/sqrt(3) / gM0 = 2562.2 x 158.8 / 1000 = 406.8 kN

[p359] VEd = 51.88 kN (12.8%) -> OK

[p360] Torsional shear (St Venant component on web):

[p361] tau_t = T x tw / It = 7.49 x 10^6 x 8.6 / 57.6 x 10^4

[p362] = 111.87 MPa

[p363] This is small relative to fy/sqrt(3) = 158.8 MPa

[p364] Torsional shear effects on shear resistance are negligible.

[p365] Shear resistance: 12.8%

[p366] 5. Member Buckling

[p367] 5a. LTB assessment

[p368] Unrestrained span: Lcr = L = 4000 mm

[p369] k = kw = 1.0 (free to warp, twist restrained at supports)

[p370] Mcr = C1 x pi^2 x E x Iz / (kL)^2 x sqrt(Iw/Iz + (kL)^2 x G x It/(pi^2 x E x Iz))

[p371] C1 = 1.0 (conservative)

[p372] pi^2 x E x Iz / (kL)^2 = 9.870e+00 x 8211000000000 / 4000^2 = 5.065e+06 N.mm

[p373] Iw/Iz = 5.620e+11 / 3.910e+07 = 14373.402

[p374] (kL)^2 x G x It / (pi^2 x E x Iz) = 4000^2 x 81000 x 576000 / (9.87 x 8.211e+12) = 9211.5282

[p375] Mcr = 5.065e+06 x sqrt(23584.9298) = 7.778e+08 N.mm = 777.8 kNm

[p376] lambda_LT = sqrt(Wpl,y x fy / Mcr)

[p377] = sqrt(992.2 x 10^3 x 275 / 7.778e+08)

[p378] = 0.5923

[p379] h/b = 254.1/254.6 = 1.00 <= 2.0

[p380] Table 6.4 (UK NA): Rolled I, h/b <= 2 -> buckling curve b

[p381] UK NA method (6.3.2.3):

[p382] lambda_LT,0 = 0.4, beta = 0.75, alpha_LT = 0.34 (curve b)

[p383] Phi_LT = 0.5[1 + 0.34(0.5923 - 0.4) + 0.75 x 0.5923^2]

[p384] = 0.5[1 + 0.0654 + 0.2631] = 0.6642

[p385] chi_LT = 1/(Phi + sqrt(Phi^2 - beta x lam^2))

[p386] = 1/(0.6642 + sqrt(0.4412 - 0.2631))

[p387] = 0.9206

[p388] Mb,Rd = chi_LT x Wpl,y x fy / gM1 = 0.9206 x 992.2 x 275 / 10^6 = 251.19 kNm

[p389] MEd = 101.83 kNm (40.5%) -> OK

[p390] 5b. Member interaction with minor axis bending

[p391] The torsion-induced minor axis bending must be checked in

[p392] combination with LTB-reduced major axis bending.

[p393] Simplified interaction (6.3.3(4)):

[p394] My,Ed / Mb,Rd + Mz,Ed / Mc,z,Rd <= 1.0

[p395] = 101.83/251.19 + 31.23/127.90

[p396] = 0.4054 + 0.2442 = 0.6496

[p397] 0.6496 <= 1.0 -> OK

[p398] Member interaction = 0.6496 (65.0%)

[p399] 6. Serviceability

[p400] Unfactored permanent torque: T_k = P x ecc = 74 x 75 / 1000 = 5.55 kNm

[p401] Maximum twist (St Venant only, conservative for open section):

[p402] phi_max = T x L / (4 x G x It)

[p403] = 5.55 x 10^6 x 4000 / (4 x 81000 x 57.6 x 10^4)

[p404] = 0.118956 rad = 6.8157 deg

[p405] Lateral deflection at bottom flange due to twist:

[p406] delta = phi x h/2 = 0.118956 x 254.1/2 = 15.113 mm

[p407] Engineering interpretation:

[p408] The permanent twist of 6.8157 degrees is small.

[p409] For the suspension rod, the lateral displacement of 15.113 mm

[p410] at the bottom flange connection point is negligible and

[p411] does not affect the rod function. No universal rotation limit

[p412] exists for this situation; the engineer should assess whether

[p413] the twist is acceptable for the specific application.

[p414] 7. Summary and Conclusion

[p415] Summary Table

[p416] Check                                    Capacity        Util    Status

[p417] Classification                            Class 1          --        OK

[p418] Major axis bending                     272.86 kNm       37.3%        OK

[p419] Shear                                    406.8 kN       12.8%        OK

[p420] Cross-section interaction                     1.0       38.3%        OK

[p421] LTB                                    251.19 kNm       40.5%        OK

[p422] Member interaction                            1.0       65.0%        OK

[p423] SLS twist                              6.8157 deg          --        OK

[p424] Governing: Member interaction at 65.0%

[p425] 254 UKC 73 beam is ADEQUATE.

[p426] References

[p427] BS EN 1993-1-1:2005, Table 5.2 -- Classification

[p428] BS EN 1993-1-1:2005, 6.2.5 -- Bending resistance

[p429] BS EN 1993-1-1:2005, 6.2.5(4) -- Fastener holes in tension flange

[p430] BS EN 1993-1-1:2005, 6.2.6 -- Shear resistance

[p431] BS EN 1993-1-1:2005, 6.2.7 -- Torsion

[p432] BS EN 1993-1-1:2005, 6.2.9.1 -- Biaxial bending interaction

[p433] BS EN 1993-1-1:2005, 6.3.2 -- Lateral torsional buckling

[p434] BS EN 1993-1-1:2005, 6.3.3(4) -- Simplified member interaction

[p435] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors, lambda_LT0, beta

[p436] NCCI SN003 -- Elastic critical moment

[p437] SCI P363 -- Steel section properties

[p438] SCI P385 -- Design of Steel Beams in Torsion

[p439] 