[p347] C091 — CHS Column, Stainless Steel — 159×4 CHS, Grade 1.4401

[p348] 159x4 CHS, Grade 1.4401 (Austenitic)

[p349] 1. Properties and Classification

[p350] Material: Stainless steel grade 1.4401 (Austenitic)

[p351] (Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.2)

[p352] fy  = 220 MPa   (0.2% proof strength, t <= 12 mm)

[p353] fu  = 520 MPa   (ultimate tensile strength)

[p354] E   = 200000 MPa (Young's modulus, Table 2.3)

[p355] G   = 76900 MPa  (shear modulus)

[p356] Partial factors (Design Manual 3rd Ed, Section 2.3.1):

[p357] gamma_M0 = 1.1  (cross-section resistance)

[p358] gamma_M1 = 1.1  (member buckling resistance)

[p359] 1a. Geometric properties of CHS 159x4

[p360] (EN 10219-2 / EN 10297-1 -- cold-formed stainless steel CHS)

[p361] Outside diameter d = 159.0 mm

[p362] Wall thickness   t = 4.0 mm

[p363] Inside diameter  di = 151.0 mm

[p364] Cross-sectional area:

[p365] A = pi(d-t)t = pi x (159.0-4.0) x 4.0 = 1947.8 mm2

[p366] Second moment of area:

[p367] I = pi/64 x (d^4 - di^4)

[p368] = pi/64 x (159.0^4 - 151.0^4)

[p369] = pi/64 x (639128961 - 519885601)

[p370] = 5853345 mm4 = 585.3 cm4

[p371] Radius of gyration:

[p372] i = sqrt(I/A) = sqrt(5853345/1947.8) = 54.82 mm

[p373] Elastic section modulus:

[p374] Wel = I/(d/2) = 5853345/79.5 = 73627 mm3 = 73.6 cm3

[p375] Plastic section modulus (CHS):

[p376] Wpl = (d^3 - di^3)/6 = (159.0^3 - 151.0^3)/6

[p377] = (4019679 - 3442951)/6 = 96121 mm3 = 96.1 cm3

[p378] 1b. Cross-section classification (Design Manual 3rd Ed, Table 5.2)

[p379] Modified epsilon for stainless steel (Section 5.3.2):

[p380] epsilon = sqrt[(235/fy) x (E/210000)]

[p381] = sqrt[(235/220) x (200000/210000)]

[p382] = sqrt[1.0682 x 0.9524]

[p383] = sqrt[1.0173] = 1.0086

[p384] epsilon^2 = 1.0173

[p385] CHS d/t ratio:

[p386] d/t = 159.0/4.0 = 39.75

[p387] Classification limits for CHS in compression (Table 5.2):

[p388] Class 1:  d/t <= 50.epsilon^2 = 50 x 1.0173 = 50.87

[p389] Class 2:  d/t <= 70.epsilon^2 = 70 x 1.0173 = 71.21

[p390] Class 3:  d/t <= 280.epsilon^2 = 280 x 1.0173 = 284.8

[p391] 39.75 <= 50.87

[p392] -> CHS 159x4 is Class 1 in pure compression

[p393] 2. Cross-Section Compression Resistance

[p394] Design compression force: NEd = 250.0 kN

[p395] Column length: L = 3500 mm = 3.5 m

[p396] 2a. Compression resistance (Design Manual 3rd Ed, Section 5.4.4)

[p397] For Class 1 cross-sections:

[p398] Nc,Rd = A x fy / gamma_M0

[p399] = 1947.8 x 220 / 1.1

[p400] = 428513 / 1.1

[p401] = 389557 N = 389.6 kN

[p402] NEd / Nc,Rd = 250.0 / 389.6 = 64.2%

[p403] Cross-section compression: NEd/Nc,Rd = 64.2% -> ADEQUATE

[p404] 3. Flexural Buckling

[p405] End conditions: pinned at base, lateral restraint at top

[p406] (permitting vertical movement)

[p407] -> Effective length factor k = 1.0

[p408] -> Lcr = k x L = 1.0 x 3500 = 3500 mm

[p409] 3a. Slenderness ratio

[p410] L/i = 3500 / 54.82 = 63.85

[p411] 3b. Elastic critical load (Euler load)

[p412] Ncr = pi^2 x E x I / Lcr^2

[p413] = pi^2 x 200000 x 5853345 / 3500^2

[p414] = 11554039413902 / 12250000

[p415] = 943187 N = 943.2 kN

[p416] 3c. Non-dimensional slenderness

[p417] lambda_bar = sqrt(A x fy / Ncr)

[p418] = sqrt(1947.8 x 220 / 943187)

[p419] = sqrt(428513 / 943187)

[p420] = sqrt(0.4543) = 0.6740

[p421] 3d. Buckling curve selection (Design Manual 3rd Ed, Table 6.1)

[p422] CHS section, assumed cold-formed (standard for stainless steel CHS):

[p423] -> Buckling curve: alpha = 0.49, lambda_bar_0 = 0.4

[p424] Engineering interpretation: Stainless steel CHS sections are

[p425] predominantly manufactured by cold-forming processes. In the

[p426] absence of a specific statement that the section is hot-finished,

[p427] the cold-formed buckling curve is adopted per Table 6.1.

[p428] 3e. Buckling reduction factor (Design Manual 3rd Ed, Eq 6.2-6.4)

[p429] Phi = 0.5[1 + alpha(lambda_bar - lambda_0) + lambda_bar^2]

[p430] = 0.5[1 + 0.49(0.6740 - 0.4) + 0.6740^2]

[p431] = 0.5[1 + 0.49 x 0.2740 + 0.4543]

[p432] = 0.5[1 + 0.1343 + 0.4543]

[p433] = 0.5 x 1.5886

[p434] = 0.7943

[p435] chi = 1 / [Phi + sqrt(Phi^2 - lambda_bar^2)]

[p436] = 1 / [0.7943 + sqrt(0.6309 - 0.4543)]

[p437] = 1 / [0.7943 + sqrt(0.1766)]

[p438] = 1 / [0.7943 + 0.4202]

[p439] = 1 / 1.2145

[p440] = 0.8234

[p441] Check: chi <= 1.0:  0.8234 <= 1.0 OK

[p442] Check: chi <= 1/lambda_bar^2 = 2.2011: 0.8234 <= 2.2011 OK

[p443] 3f. Flexural buckling resistance (Design Manual 3rd Ed, Eq 6.1)

[p444] Nb,Rd = chi x A x fy / gamma_M1

[p445] = 0.8234 x 1947.8 x 220 / 1.1

[p446] = 352823 / 1.1

[p447] = 320748 N = 320.7 kN

[p448] NEd / Nb,Rd = 250.0 / 320.7 = 77.9%

[p449] Flexural buckling: NEd/Nb,Rd = 77.9% -> ADEQUATE

[p450] 4. Summary and Conclusions

[p451] Summary Table

[p452] Check                                         Capacity        Util    Status

[p453] Cross-section classification                   Class 1          --        OK

[p454] Cross-section compression (Eq 5.17)         389.6 kN     64.2%  ADEQUATE

[p455] Flexural buckling (Eq 6.1)                  320.7 kN     77.9%  ADEQUATE

[p456] Governing design mechanism: Flexural buckling (77.9%)

[p457] The CHS 159x4 column in stainless steel grade 1.4401 is adequate

[p458] for the design compression force of 250 kN with a governing

[p459] utilisation of 77.9% in flexural buckling.

[p460] The column length of 3.5 m with pinned-pinned end conditions

[p461] gives a non-dimensional slenderness of 0.674, placing the

[p462] column in the intermediate slenderness range where the buckling

[p463] reduction factor chi = 0.823 provides significant capacity

[p464] reduction from the cross-section resistance.

[p465] Design uses stainless steel partial factors gamma_M0 = gamma_M1 = 1.1,

[p466] which are higher than the carbon steel values (1.0) to account for

[p467] the greater variability of stainless steel mechanical properties.

[p468] OVERALL VERDICT: ADEQUATE (governing utilisation 77.9%)

[p469] References

[p470] Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.2 -- Material properties for 1.4401

[p471] Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.3 -- Elastic moduli

[p472] Design Manual for Structural Stainless Steel, 3rd Edition, Section 2.3.1 -- Partial factors

[p473] Design Manual for Structural Stainless Steel, 3rd Edition, Section 5.3.2, Table 5.2 -- Classification

[p474] Design Manual for Structural Stainless Steel, 3rd Edition, Section 5.4.4, Eq 5.17 -- Compression resistance

[p475] Design Manual for Structural Stainless Steel, 3rd Edition, Section 6.2, Table 6.1, Eq 6.1-6.4 -- Flexural buckling

[p476] EN 10219-2 -- Cold formed stainless steel CHS dimensions

[p477] 