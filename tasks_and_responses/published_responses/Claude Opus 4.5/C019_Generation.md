[p302] C019 — Full Depth End Plate — Shear Resistance — 406×178×74 UKB

[p303] 1. Tabulated Resistance (SCI P358, Table G.11)

[p304] Full depth end plate, beam-to-column web connection.

[p305] Beam: 406x178x74 UKB, 4 bolt rows M20 8.8, p2=90mm, 150x10 plate.

[p306] SCI P358 Table G.11: for 406x178x74 UKB with 4 rows M20:

[p307] Tabulated shear resistance = 461 kN

[p308] Minimum supporting web thickness:

[p309] tw,c = 13.8 mm -- must check against tabulated minimum.

[p310] For M20 at 90mm cross centres, minimum support thickness = 5.9mm

[p311] tw,c = 13.8 mm >= 5.9 mm -> OK

[p312] VEd = 400 kN <= 461 kN -> OK by tabulated route

[p313] 2. Detailing Checks

[p314] Bolt: M20, d0 = 22 mm

[p315] End plate: 150 x 10 mm

[p316] Edge distances (BS EN 1993-1-8 Table 3.3):

[p317] e1 (end) = 90 mm >= 1.2d0 = 26.4 mm -> OK

[p318] e2 (side) = 30 mm >= 1.2d0 = 26.4 mm -> OK

[p319] Pitch:

[p320] p1 (bolt pitch) = 70 mm >= 2.2d0 = 48.4 mm -> OK

[p321] p2 (cross centres) = 90 mm >= 2.4d0 = 52.8 mm -> OK

[p322] 3. Web Welds -- Full Strength Criterion

[p323] Weld throat: a = s/sqrt(2) = 6.0/sqrt(2) = 4.243 mm

[p324] fvw,d = fu/(sqrt(3) x bw x gM2) = 410/(sqrt(3) x 0.85 x 1.25) = 222.8 N/mm2

[p325] Two fillet welds capacity per mm:

[p326] Fw = 2 x a x fvw,d = 2 x 4.243 x 222.8 = 1890.4 N/mm

[p327] Web capacity per mm: tw x fy = 9.5 x 275 = 2612.5 N/mm

[p328] 1890.4 < 2612.5 (72.4%) -> Welds NOT full strength

[p329] Weld capacity governs: VRd,weld = Fw x lw

[p330] VRd,weld = 1890.4 x 412.8/1000 = 780.4 kN

[p331] VEd = 400 kN <= 780.4 kN (51.3%) -> OK

[p332] Web welds: not full strength, capacity OK

[p333] 4. Supported Beam Web -- Shear Resistance

[p334] Full depth end plate: beam web has no bolt holes (welded to plate).

[p335] Shear area per BS EN 1993-1-1, 6.2.6(3):

[p336] Av = A - 2btf + (tw+2r)tf

[p337] = 9450 - 2 x 179.5 x 16.0 + (9.5 + 2 x 10.2) x 16.0

[p338] = 9450 - 5744 + 478.4

[p339] = 4184.4 mm2

[p340] Check: Av >= eta x hw x tw = 1 x 380.8 x 9.5 = 3617.6 mm2

[p341] Av = 4184.4 mm2

[p342] VRd = Av x fy/(sqrt(3) x gM0)

[p343] = 4184.4 x 275/(sqrt(3) x 1.0) / 1000

[p344] = 664.4 kN

[p345] VEd = 400 kN <= 664.4 kN (60.2%) -> OK

[p346] Beam web shear: 664.4 kN -- 60.2%

[p347] 5. Bolt Group -- Shear and Bearing

[p348] 5a. Bolt shear resistance

[p349] av = 0.6 (8.8 bolts, shear plane through threaded part)

[p350] Fv,Rd = av x fub x As / gM2 = 0.6 x 800 x 245 / 1.25

[p351] = 94.1 kN per bolt per shear plane

[p352] Single shear (end plate to column web):

[p353] 8 bolts: Sum Fv,Rd = 8 x 94.1 = 752.6 kN

[p354] 5b. Bearing resistance

[p355] End plate (tp=10mm, fu=410 MPa):

[p356] End bolt: ad = e1/(3d0) = 90/(3 x 22) = 1.364

[p357] ab = min(1.364, 1.951, 1.0) = 1.000

[p358] Inner bolt: ad = p1/(3d0) - 1/4 = 70/(3 x 22) - 0.25 = 0.811

[p359] ab = min(0.811, 1.951, 1.0) = 0.811

[p360] k1 = min(2.8 x e2/d0 - 1.7, 2.5) = min(2.12, 2.5) = 2.12

[p361] Fb,Rd (end) = 2.12 x 1.000 x 410 x 20 x 10 / 1.25 = 139.0 kN

[p362] Fb,Rd (inner) = 2.12 x 0.811 x 410 x 20 x 10 / 1.25 = 112.6 kN

[p363] Column web (tw=13.8mm, fu=410 MPa):

[p364] Fb,Rd (end) = 2.12 x 1.000 x 410 x 20 x 13.8 / 1.25 = 191.8 kN

[p365] Fb,Rd (inner) = 2.12 x 0.811 x 410 x 20 x 13.8 / 1.25 = 155.4 kN

[p366] 5c. Bolt group resistance

[p367] Per bolt: min(Fv,Rd, Fb,Rd,ep, Fb,Rd,cw)

[p368] End bolt: min(94.1, 139.0, 191.8) = 94.1 kN

[p369] Inner bolt: min(94.1, 112.6, 155.4) = 94.1 kN

[p370] Bolt group: 4 end bolts + 4 inner bolts

[p371] VRd = 4 x 94.1 + 4 x 94.1 = 752.6 kN

[p372] VEd = 400 kN <= 752.6 kN (53.1%) -> OK

[p373] Bolt group: 752.6 kN -- 53.1%

[p374] 6. Supporting Column Web -- Gross and Net Shear

[p375] Column web shear resistance (per SCI P358):

[p376] Force in column web = VEd = 400 kN

[p377] Gross shear:

[p378] Lv = e1 + (nr-1) x p = 90 + 210 = 300 mm

[p379] Av,g = tw,c x Lv = 13.8 x 300 = 4140 mm2

[p380] VRd,g = 4140 x 275/(sqrt(3) x 1.0)/1000 = 657.3 kN

[p381] Net shear:

[p382] Lv,net = 300 - 4 x 22 = 212 mm

[p383] Av,n = tw,c x Lv,net = 13.8 x 212 = 2926 mm2

[p384] VRd,n = 2926 x 410/(sqrt(3) x 1.25)/1000 = 554.0 kN

[p385] VRd = min(657.3, 554.0) = 554.0 kN

[p386] VEd = 400 kN <= 554.0 kN (72.2%) -> OK

[p387] Column web shear: 554.0 kN -- 72.2%

[p388] 7. Summary and Conclusion

[p389] Full depth end plate: 406x178x74 UKB to 305x305x137 UKC web

[p390] Design shear VEd = 400 kN

[p391] Summary Table

[p392] Check                                   Resist.       VEd      Util    Status

[p393] Web welds                              780.4 kN    400 kN     51.3%        OK

[p394] Beam web shear                         664.4 kN    400 kN     60.2%        OK

[p395] Bolt group                             752.6 kN    400 kN     53.1%        OK

[p396] Column web shear                       554.0 kN    400 kN     72.2%        OK

[p397] Governing: Column web shear at 72.2%

[p398] Connection is ADEQUATE for shear.

[p399] References

[p400] BS EN 1993-1-8:2005, Table 3.3 -- Bolt detailing limits

[p401] BS EN 1993-1-8:2005, Table 3.4 -- Bolt shear resistance

[p402] BS EN 1993-1-8:2005, Table 3.4 -- Bolt bearing resistance

[p403] BS EN 1993-1-8:2005, 4.5.3.2 -- Fillet weld resistance

[p404] BS EN 1993-1-1:2005, 6.2.6 -- Shear resistance

[p405] UK NA to BS EN 1993-1-8, NA.2.5 -- Partial factors

[p406] SCI P358, Table G.11 -- Full depth end plate connections

[p407] SCI P363 -- Steel section properties

[p408] 