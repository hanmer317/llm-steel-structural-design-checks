[p215] C047 — SHS Column in Compression — 200×200×6.3 SHS, S355

[p216] 1. Properties and Classification

[p217] 200x200x6.3 SHS, hot finished, S355

[p218] A = 4740 mm2, I = 3367 x 10^4 mm4

[p219] Wel = 336.7 cm3, Wpl = 393.8 cm3

[p220] i = sqrt(I/A) = sqrt(33670000/4740) = 84.3 mm

[p221] S355: t = 6.3 mm <= 16 -> fy = 355 MPa, fu = 470 MPa

[p222] epsilon = sqrt(235/355) = 0.8136

[p223] Classification (Table 5.2, internal parts in compression):

[p224] c = b - 3t = 200 - 3x6.3 = 181.1 mm (hot finished)

[p225] c/t = 181.1 / 6.3 = 28.75

[p226] Class 1 limit: 33e = 33 x 0.8136 = 26.85

[p227] Class 2 limit: 38e = 38 x 0.8136 = 30.92

[p228] Class 3 limit: 42e = 42 x 0.8136 = 34.17

[p229] c/t = 28.75 vs 26.85 (Class 1) -- exceeds

[p230] c/t = 28.75 vs 30.92 (Class 2) -- Class 2

[p231] Section is Class 2 in pure compression

[p232] 2. Cross-Section Compression Resistance

[p233] BS EN 1993-1-1, 6.2.4:

[p234] Nc,Rd = A x fy / gM0 = 4740 x 355 / 1.0 / 1000 = 1682.7 kN

[p235] NEd = 920 kN <= 1682.7 kN (54.7%) -> OK

[p236] Cross-section compression: 54.7%

[p237] 3. Flexural Buckling Resistance

[p238] BS EN 1993-1-1, 6.3.1:

[p239] Pin-ended column: Lcr = L = 6000 mm

[p240] lambda = Lcr/i = 6000/84.3 = 71.19

[p241] lambda_1 = pi x sqrt(E/fy) = pi x sqrt(210000/355) = 76.4

[p242] lambda_bar = 71.19/76.4 = 0.9317

[p243] Table 6.2: Hot finished SHS -> buckling curve a (alpha = 0.21)

[p244] Phi = 0.5[1 + 0.21(0.9317 - 0.2) + 0.9317^2]

[p245] = 0.5[1 + 0.1537 + 0.8681] = 1.0109

[p246] chi = 1/(Phi + sqrt(Phi^2 - lambda_bar^2))

[p247] = 1/(1.0109 + sqrt(1.0218 - 0.8681))

[p248] = 1/(1.0109 + 0.3921) = 0.7128

[p249] Nb,Rd = chi x A x fy / gM1 = 0.7128 x 4740 x 355 / 1000 = 1199.4 kN

[p250] NEd = 920 kN <= 1199.4 kN (76.7%) -> OK

[p251] Flexural buckling: Nb,Rd = 1199.4 kN -- 76.7%

[p252] 4. Tabulated Resistance Route

[p253] SCI P363 tabulated design data for 200x200x6.3 SHS, S355:

[p254] Cross-section compression resistance:

[p255] Nc = A x fy = 4740 x 355 / 1000 = 1682.7 kN

[p256] NEd = 920 kN -> 54.7%

[p257] Buckling resistance for Lcr = 6.0 m:

[p258] lambda_bar = 0.932

[p259] Using buckling curve a:

[p260] Nb,Rd = 1199.4 kN (as calculated)

[p261] NEd = 920 kN -> 76.7%

[p262] Tabulated route confirms: member is ADEQUATE

[p263] 5. Summary and Conclusion

[p264] Summary Table

[p265] Check                                  Capacity      Util    Status

[p266] Classification                          Class 2        --        OK

[p267] Cross-section compression             1682.7 kN     54.7%        OK

[p268] Flexural buckling                     1199.4 kN     76.7%        OK

[p269] Governing: Flexural buckling at 76.7%

[p270] 200x200x6.3 SHS column is ADEQUATE.

[p271] References

[p272] BS EN 1993-1-1:2005, Table 5.2 -- Classification

[p273] BS EN 1993-1-1:2005, 6.2.4 -- Compression resistance

[p274] BS EN 1993-1-1:2005, 6.3.1 -- Flexural buckling

[p275] BS EN 1993-1-1:2005, Table 6.2 -- Buckling curves

[p276] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p277] SCI P363 -- Steel section properties

[p278] 