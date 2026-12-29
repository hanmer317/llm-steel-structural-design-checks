[p424] C049 — RHS Beam LTB Assessment — 250×150×16 RHS, Unrestrained

[p425] 1. Properties and Bending Demand

[p426] 250x150x16 RHS, hot finished, S355

[p427] h = 250, b = 150, t = 16 mm

[p428] A = 11500 mm2

[p429] Iy = 7529 x 10^4 mm4, Iz = 3597 x 10^4 mm4

[p430] Wel,y = 602.3 cm3, Wpl,y = 734.2 cm3

[p431] It = 8693 x 10^4 mm4 (torsion constant)

[p432] Iw = 0 (warping constant -- zero for closed sections)

[p433] S355: t = 16 mm <= 16 -> fy = 355 MPa

[p434] Effective length factors: k = 1.0, kw = 1.0

[p435] Lcr = k x L = 1.0 x 5000 = 5000 mm

[p436] Design bending moment (from C048, expression 6.10b governs):

[p437] qEd = 1.25 x 3 + 1.5 x 3 = 8.25 kN/m

[p438] FEd = 1.25 x 40 + 1.5 x 50 = 125.0 kN

[p439] MEd = 8.25 x 5^2/8 + 125.0 x 5/4 = 182.0 kNm

[p440] MEd = 182.0 kNm

[p441] 2. Lateral Torsional Buckling Assessment

[p442] For closed sections (RHS), the warping constant Iw = 0.

[p443] The torsional constant It is very large for closed sections.

[p444] This combination produces a very high Mcr, making LTB unlikely.

[p445] Elastic critical moment (BS EN 1993-1-1, NCCI SN003):

[p446] Mcr = C1 x pi/(kL) x sqrt(E*Iz*G*It + (pi*E/(kw*L))^2 * Iz*Iw)

[p447] With Iw = 0 for RHS:

[p448] Mcr = C1 x pi/(kL) x sqrt(E*Iz*G*It)

[p449] Adopt C1 = 1.0 (conservative, doubly symmetric section)

[p450] E x Iz = 210000 x 35970000 = 7.554e+12 N.mm2

[p451] G x It = 81000 x 86930000 = 7.041e+12 N.mm2

[p452] E*Iz*G*It = 5.319e+25

[p453] sqrt(E*Iz*G*It) = 7.293e+12 N.mm

[p454] Mcr = C1 x pi / (kL) x sqrt(E*Iz*G*It)

[p455] = 1.0 x pi / 5000 x 7.293e+12

[p456] = 4582.3 kNm

[p457] LTB slenderness (6.3.2.2):

[p458] lambda_LT = sqrt(Wpl,y x fy / Mcr)

[p459] = sqrt(734.2 x 10^3 x 355 / 4.582e+09)

[p460] = sqrt(2.606e+08 / 4.582e+09)

[p461] = 0.2385

[p462] UK NA to BS EN 1993-1-1, Table NA.1:

[p463] lambda_LT,0 = 0.4 (limiting slenderness)

[p464] lambda_LT = 0.2385 <= 0.4

[p465] -> Lateral torsional buckling may be neglected (6.3.2.2(4))

[p466] -> chi_LT = 1.0 (no reduction for LTB)

[p467] -> Mb,Rd = chi_LT x Wpl,y x fy / gM1 = 1.0 x 734.2 x 355 / 1000 = 260.6 kNm

[p468] Engineering interpretation:

[p469] RHS sections have Iw = 0 and very high It, producing Mcr >> MEd.

[p470] The lambda_LT of 0.2385 confirms this section is not susceptible to LTB.

[p471] lambda_LT = 0.2385 < 0.4: LTB can be neglected

[p472] 3. Tabulated Limiting Length

[p473] SCI P363 provides tabulated limiting lengths for LTB.

[p474] For RHS sections, the limiting length LE is the span below

[p475] which lambda_LT <= lambda_LT,0 (i.e. no LTB reduction needed).

[p476] At lambda_LT = 0.4:

[p477] Mcr,limit = Wpl x fy / 0.4^2 = 734.2 x 10^3 x 355 / 0.16

[p478] = 1.629e+09 N.mm = 1629.0 kNm

[p479] From Mcr = C1 x pi/(kL) x sqrt(E*Iz*G*It):

[p480] kL = C1 x pi x sqrt(E*Iz*G*It) / Mcr,limit

[p481] = 1.0 x pi x 7.293e+12 / 1.629e+09

[p482] = 14065 mm = 14.1 m

[p483] Span L = 5000 mm = 5.0 m < LE = 14.1 m

[p484] -> Tabulated route confirms: LTB can be neglected

[p485] For the 250x150x16 RHS in S355, the very high torsional

[p486] stiffness of the closed section means the limiting length is

[p487] 14.1 m, far exceeding the 5m span.

[p488] 4. Conclusion

[p489] lambda_LT = 0.2385 < lambda_LT,0 = 0.4

[p490] Span L = 5.0 m << limiting length LE = 14.1 m

[p491] Lateral torsional buckling effects may be neglected for

[p492] the 250x150x16 RHS in S355 at a span of 5m.

[p493] The full cross-sectional bending resistance Mc,Rd = 260.6 kNm

[p494] is available (chi_LT = 1.0).

[p495] This is consistent with the general observation that closed

[p496] sections (RHS) have very high torsional rigidity (It = 8693 cm4)

[p497] and zero warping (Iw = 0), making them inherently resistant to LTB.

[p498] References

[p499] BS EN 1993-1-1:2005, 6.3.2 -- Lateral torsional buckling

[p500] BS EN 1993-1-1:2005, 6.3.2.2(4) -- Slenderness limit

[p501] UK NA to BS EN 1993-1-1, Table NA.1 -- lambda_LT,0 = 0.4

[p502] NCCI SN003 -- Elastic critical moment for LTB

[p503] SCI P363 -- Steel section properties and limiting lengths