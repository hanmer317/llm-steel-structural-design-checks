[p148] C038 — Morris (Diagonal) Stiffener — 686×254×125 UKB

[p149] 1. Properties and Strengths

[p150] Column: 686x254x125 UKB

[p151] h = 677.9, b = 253.0, tw = 11.7, tf = 16.2 mm

[p152] d = 615.1 mm (between fillets)

[p153] S275: tf = 16.2 > 16 -> fy = 265 MPa

[p154] Morris stiffener:

[p155] Pair of plates: 100 x 10 mm, S275

[p156] ts = 10 mm <= 16 -> fy,s = 275 MPa

[p157] Angle = 55 deg with horizontal

[p158] Width to web = 90 mm, width to flange cut = 75 mm

[p159] 8mm fillet welds to flanges and web

[p160] 2. Resistance Balancing

[p161] Unstiffened web shear resistance = 1280 kN

[p162] Target stiffened resistance = 1500 kN

[p163] Additional resistance needed: dV = 1500 - 1280 = 220 kN

[p164] Stiffener carries shear deficiency as axial force:

[p165] Angle = 55 deg -> cos(55) = 0.5736

[p166] F_stiff = dV / cos(55) = 220 / 0.5736 = 383.6 kN

[p167] Required area: A_s,req = F_stiff / fy,s = 383.6 x 1000 / 275 = 1395 mm2

[p168] Provided: 2 x 100 x 10 = 2000 mm2

[p169] 1395 / 2000 = 69.7% -> OK

[p170] Required thickness: t_req = A_req / (2 x b) = 1395 / (2 x 100) = 7.0 mm

[p171] Provided: 10 mm -> OK

[p172] Stiffener axial capacity: F_Rd = A x fy / gM0 = 2000 x 275 / 1000 = 550.0 kN

[p173] F_stiff = 383.6 kN <= 550.0 kN (69.7%) -> OK

[p174] Stiffened web shear resistance:

[p175] V_wp,Rd = V_unstiff + F_Rd x cos(55)

[p176] = 1280 + 550.0 x 0.5736 = 1595.5 kN

[p177] VEd = 1344 kN (84.2%) -> OK

[p178] Stiffened web panel shear resistance = 1595.5 kN (84.2%)

[p179] 3. Welds

[p180] 3a. Stiffener to column flange welds

[p181] 8mm fillet welds, throat a = 8/sqrt(2) = 5.66 mm

[p182] fvw,d = fu/(sqrt(3) x Bw x gM2) = 410/(1.732 x 0.85 x 1.25) = 222.8 MPa

[p183] Force in stiffener = 383.6 kN

[p184] Weld length per run at flange = 75 mm

[p185] 4 weld runs (2 stiffeners x 2 faces):

[p186] Force per mm = 383.6 x 1000 / (4 x 75) = 1278.5 N/mm

[p187] Weld capacity = fvw,d x a = 222.8 x 5.66 = 1260.3 N/mm

[p188] Utilisation = 101.4% -> FAIL

[p189] 3b. Stiffener to column web welds

[p190] 8mm nominal fillet welds to web

[p191] Throat a = 5.66 mm

[p192] The Morris stiffener transfers its axial force through the

[p193] flange welds at each end. Web welds provide stability and

[p194] resist secondary effects. 8mm nominal welds are adequate.

[p195] Flange welds: 8mm fillet welds -- 101.4% utilised

[p196] 4. Summary and Conclusion

[p197] Summary Table

[p198] Check                               Capacity        Util

[p199] Stiffener area                      2000 mm2       69.7%

[p200] Stiffener axial                     550.0 kN       69.7%

[p201] Stiffened web shear                1595.5 kN       84.2%

[p202] Flange welds                     1260.3 N/mm      101.4%

[p203] VEd = 1344 kN, V_wp,Rd (stiffened) = 1595.5 kN

[p204] Flange welds are marginally overstressed at 101.4%.

[p205] The prescribed 8mm fillet weld detail to the flanges is INADEQUATE.

[p206] A larger weld leg (e.g. 10mm) or longer contact length is required.

[p207] References

[p208] BS EN 1993-1-8:2005, 6.2.6.1 -- Column web panel shear

[p209] BS EN 1993-1-1:2005, 6.2.4 -- Compression resistance

[p210] BS EN 1993-1-8:2005, Table 4.1 -- Fillet weld correlation factor

[p211] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p212] SCI P398 -- Joints in Steel Construction: Moment-Resisting Joints

[p213] SCI P363 -- Steel section properties

[p214] 