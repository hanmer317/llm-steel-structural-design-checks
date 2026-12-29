[p358] C016 — Beam-to-Beam Joint — 610×229×140 UKB Supporting, S355

[p359] 1. Connection Table Verification (SCI P358)

[p360] 1a. Section Properties

[p361] Supporting beam: 610×229×140 UKB

[p362] h=617.2, b=230.2, tw=13.1, tf=22.1, r=12.7 mm

[p363] Clear web depth d = 617.2 - 2×22.1 - 2×12.7 = 547.6 mm

[p364] S275: fy = 265 MPa (tf = 22.1 > 16 mm)

[p365] Smaller beam: 406×178×74 UKB

[p366] h=412.8, b=179.5, tw=9.5, tf=16.0, r=10.2 mm

[p367] Clear web d = 360.4 mm, S275: fy = 275 MPa

[p368] Larger beam: 533×210×92 UKB

[p369] h=533.1, b=209.3, tw=10.1, tf=15.6, r=12.7 mm

[p370] Clear web d = 476.5 mm, S275: fy = 275 MPa

[p371] fu = 430 MPa (S275), γM0 = 1.0, γM2 = 1.25

[p372] 1b. Connection Details

[p373] End plates: 200 mm wide

[p374] Smaller beam: 200×10 mm, 4 rows × 2 columns = 8 bolts

[p375] Larger beam: 200×12 mm, 6 rows × 2 columns = 12 bolts

[p376] Bolt pattern: M20 class 8.8, d0 = 22 mm

[p377] p₁ = 70 mm (vertical), p₂ = 140 mm (transverse)

[p378] e₁ = 40 mm (top/bottom), e₂ = 30 mm (side)

[p379] Weld: 6 mm leg fillet all round

[p380] End plate heights:

[p381] Smaller: 40 + 3×70 + 40 = 290 mm

[p382] Larger: 40 + 5×70 + 40 = 430 mm

[p383] Design shears: VEd,small = 340 kN, VEd,large = 550 kN

[p384] 1c. P358 Table Verification

[p385] SCI P358 Table: End plate connection, M20 class 8.8, 22 mm holes

[p386] Bolt pattern: 2 columns at 140 mm transverse, 70 mm pitch, 40 mm end dist.

[p387] The specified details (plate widths, thicknesses, bolt pattern) are

[p388] compatible with the supporting beam 610×229×140 UKB (tw = 13.1 mm).

[p389] Both supported beams fit within the supporting beam depth (617.2 mm).

[p390] The 50 mm top-flange notch permits the beams to fit flush against

[p391] the supporting web.

[p392] Supporting web compatibility: tw,support = 13.1 mm > end plate bolt

[p393] size requires → bearing checks required (Section 5).

[p394] 2. Detailing and Welds

[p395] 2a. Detailing Checks

[p396] Minimum spacings (EN 1993-1-8, Table 3.3):

[p397] e₁,min = 1.2d0 = 1.2×22 = 26.4 mm, e₁ = 40 mm ✓

[p398] e₂,min = 1.2d0 = 26.4 mm, e₂ = 30 mm ✓

[p399] p₁,min = 2.2d0 = 48.4 mm, p₁ = 70 mm ✓

[p400] p₂,min = 2.4d0 = 52.8 mm, p₂ = 140 mm ✓

[p401] 2b. Weld Verification

[p402] Weld: 6 mm leg, a = 6/√2 = 4.24 mm throat

[p403] fvw,d = fu/(√3×βw×γM2) = 430/(√3×0.85×1.25) = 233.7 N/mm²

[p404] Smaller beam weld:

[p405] Weld length: 2 × 290 = 580 mm (both sides of web)

[p406] Force/mm: 340×10³/580 = 586.2 N/mm

[p407] Capacity/mm: fvw,d × a = 233.7 × 4.24 = 991.3 N/mm

[p408] Utilisation: 586.2/991.3 = 0.591 (59.1%)

[p409] Weld: ADEQUATE

[p410] Larger beam weld:

[p411] Weld length: 2 × 430 = 860 mm (both sides of web)

[p412] Force/mm: 550×10³/860 = 639.5 N/mm

[p413] Capacity/mm: 991.3 N/mm

[p414] Utilisation: 639.5/991.3 = 0.645 (64.5%)

[p415] Weld: ADEQUATE

[p416] 3. Supported Beams — Notched Section Checks

[p417] 3a. Notch Geometry

[p418] Both beams: top-flange notch, dn = 50 mm

[p419] Smaller beam notch length: ln = 120 mm

[p420] Larger beam notch length: ln = 110 mm

[p421] Notched depths: smaller = 412.8 - 50 = 362.8 mm

[p422] larger = 533.1 - 50 = 483.1 mm

[p423] 3b. Web Shear at Notch

[p424] Smaller beam:

[p425] Av = hn × tw = 362.8 × 9.5 = 3446.6 mm²

[p426] Vpl,Rd = Av×fy/(√3×γM0) = 3446.6×275/(√3×1.0)/10³ = 547.2 kN

[p427] VEd/Vpl,Rd = 340/547.2 = 0.621 (62.1%)

[p428] Shear: ADEQUATE

[p429] Larger beam:

[p430] Av = hn × tw = 483.1 × 10.1 = 4879.3 mm²

[p431] Vpl,Rd = 4879.3×275/(√3×1.0)/10³ = 774.7 kN

[p432] VEd/Vpl,Rd = 550/774.7 = 0.710 (71.0%)

[p433] Shear: ADEQUATE

[p434] 3c. Bending at Notch Root

[p435] Moment at notch root (cantilever): M = VEd × ln

[p436] Smaller: M = 340 × 120/10³ = 40.8 kNm

[p437] Larger: M = 550 × 110/10³ = 60.5 kNm

[p438] Notched section properties (elastic):

[p439] Smaller beam: ȳ = 104.9 mm from bottom

[p440] Iy = 8357 cm⁴, Zel,min = 324.1 cm³

[p441] Larger beam: ȳ = 150.6 mm from bottom

[p442] Iy = 19869 cm⁴, Zel,min = 597.6 cm³

[p443] Elastic moment resistance:

[p444] Smaller: Mel,Rd = Zel,min × fy / γM0 = 324.1×10³×275/1.0/10⁶ = 89.1 kNm

[p445] M/Mel,Rd = 40.8/89.1 = 0.458 (45.8%)

[p446] Bending at notch: ADEQUATE

[p447] Larger: Mel,Rd = 597.6×10³×275/1.0/10⁶ = 164.3 kNm

[p448] M/Mel,Rd = 60.5/164.3 = 0.368 (36.8%)

[p449] Bending at notch: ADEQUATE

[p450] 3d. Local Stability of Notched Section

[p451] Problem states: for short notched beam lengths, full elastic section

[p452] resistance can be reached; no separate section-class check required.

[p453] Smaller: ln/hn = 120/362.8 = 0.331 — short notch ✓

[p454] Larger: ln/hn = 110/483.1 = 0.228 — short notch ✓

[p455] Both beams restrained against LTB → local stability ADEQUATE

[p456] 4. Bolts and End Plates

[p457] (Ref: BS EN 1993-1-8:2005, Table 3.4)

[p458] 4a. Bolt Shear Resistance

[p459] Fv,Rd = αv×fub×As/γM2 = 0.6×800×245/1.25/10³ = 94.1 kN per bolt

[p460] Smaller beam: 8 bolts → VRd = 8×94.1 = 752.6 kN

[p461] VEd/VRd = 340/752.6 = 0.452 (45.2%)

[p462] Bolt shear: ADEQUATE

[p463] Larger beam: 12 bolts → VRd = 12×94.1 = 1129.0 kN

[p464] VEd/VRd = 550/1129.0 = 0.487 (48.7%)

[p465] Bolt shear: ADEQUATE

[p466] 4b. Bolt Bearing on End Plates

[p467] End bolts: αd = e₁/(3d0) = 40/(3×22) = 0.606

[p468] Inner bolts: αd = p₁/(3d0) - 0.25 = 70/(3×22) - 0.25 = 0.811

[p469] αb,end = min(0.606, 1.860, 1.0) = 0.606

[p470] αb,inner = min(0.811, 1.860, 1.0) = 0.811

[p471] k1 = min(2.8×30/22 - 1.7, 2.5) = min(2.12, 2.5) = 2.12

[p472] Smaller beam (tp = 10 mm):

[p473] End bolt: Fb,Rd = 2.12×0.606×430×20×10/1.25/10³ = 88.3 kN

[p474] Inner bolt: Fb,Rd = 2.12×0.811×430×20×10/1.25/10³ = 118.1 kN

[p475] Group bearing: 2×2×88.3 + 2×2×118.1 = 825.8 kN

[p476] VEd/VRd = 340/825.8 = 0.412 (41.2%)

[p477] Plate bearing: ADEQUATE

[p478] Larger beam (tp = 12 mm):

[p479] End bolt: Fb,Rd = 106.0 kN, Inner bolt: Fb,Rd = 141.8 kN

[p480] Group bearing: 2×2×106.0 + 4×2×141.8 = 1558.0 kN

[p481] VEd/VRd = 550/1558.0 = 0.353 (35.3%)

[p482] Plate bearing: ADEQUATE

[p483] 4c. End Plate Shear (Gross and Net)

[p484] Smaller beam end plate:

[p485] Gross shear: 2×290×10×275/(√3×1.0)/10³ = 920.9 kN

[p486] Net area per plane: (290 - 4×22)×10 = 2020 mm²

[p487] Net shear: 2×2020×430/(√3×1.25)/10³ = 802.4 kN

[p488] Governing: 802.4 kN, VEd/VRd = 0.424 (42.4%)

[p489] End plate shear: ADEQUATE

[p490] Larger beam end plate:

[p491] Gross shear: 2×430×12×275/(√3×1.0)/10³ = 1638.5 kN

[p492] Net area per plane: (430 - 6×22)×12 = 3576 mm²

[p493] Net shear: 2×3576×430/(√3×1.25)/10³ = 1420.4 kN

[p494] Governing: 1420.4 kN, VEd/VRd = 0.387 (38.7%)

[p495] End plate shear: ADEQUATE

[p496] 4d. Block Tearing

[p497] (Ref: BS EN 1993-1-8:2005, Clause 3.10.2)

[p498] Smaller beam:

[p499] Ant = (140 - 22)×10 = 1180 mm²

[p500] Anv = 2×[40+3×70 - (4-0.5)×22]×10 = 3460 mm²

[p501] VEff,1,Rd = 430×1180/1.25 + 275×3460/(√3×1.0)

[p502] = 405.9 + 549.3 = 955.3 kN

[p503] VEd/VRd = 340/955.3 = 0.356 (35.6%)

[p504] Block tearing: ADEQUATE

[p505] Larger beam:

[p506] Ant = (140 - 22)×12 = 1416 mm²

[p507] Anv = 2×[40+5×70 - (6-0.5)×22]×12 = 6456 mm²

[p508] VEff,1,Rd = 487.1 + 1025.0 = 1512.1 kN

[p509] VEd/VRd = 550/1512.1 = 0.364 (36.4%)

[p510] Block tearing: ADEQUATE

[p511] 5. Supporting Beam Web

[p512] (Ref: BS EN 1993-1-8, Table 3.4; SCI P358)

[p513] 5a. Supporting Web Bearing

[p514] Supporting web: tw = 13.1 mm, fy = 275 MPa (tw ≤ 16mm)

[p515] Supporting web bolt positions (4-row region):

[p516] Upper boundary: 90 mm, Lower boundary: 357 mm

[p517] Transverse bolt spacing: 140 mm

[p518] Supporting web bearing (4-row group — smaller beam):

[p519] Top bolt: αd = 90/(3×22) = 1.364

[p520] αb = min(1.364, 1.860, 1.0) = 1.000

[p521] Fb,Rd,top = 2.5×1.000×430×20×13.1/1.25/10³ = 225.3 kN

[p522] Inner bolts: αb = 0.811 → Fb,Rd = 182.6 kN

[p523] Bottom bolt: αd = 357/(3×22) = 5.409 → αb = 1.000

[p524] Fb,Rd,bot = 225.3 kN

[p525] Web bearing capacity (smaller beam group):

[p526] = 2×225.3 + 4×182.6 + 2×225.3 = 1631.9 kN

[p527] VEd/VRd = 340/1631.9 = 0.208 (20.8%)

[p528] Supporting web bearing (smaller beam): ADEQUATE

[p529] 5b. Supporting Web Shear

[p530] Supporting web shear area: Av = d × tw = 547.6 × 13.1 = 7173.6 mm²

[p531] Vpl,Rd = Av×fy/(√3×γM0) = 7173.6×275/(√3×1.0)/10³ = 1139.0 kN

[p532] Beams on opposite sides of supporting web:

[p533] Net web shear: |550 - 340| = 210 kN (imbalanced portion)

[p534] V_net/Vpl,Rd = 210/1139.0 = 0.1844 (18.44%)

[p535] Supporting web shear: ADEQUATE

[p536] 6. Conclusion

[p537] Governing check: Notch shear (larger) at 71.0% — ADEQUATE

[p538] Summary Table

[p539] Check                                    Demand       Capacity     Util.      Status

[p540] Bolt shear (smaller)                     340 kN       753 kN       45.2%      ADEQUATE

[p541] Plate bearing (smaller)                  340 kN       826 kN       41.2%      ADEQUATE

[p542] EP shear (smaller)                       340 kN       802 kN       42.4%      ADEQUATE

[p543] Block tearing (smaller)                  340 kN       955 kN       35.6%      ADEQUATE

[p544] Weld (smaller)                           586 N/mm     991 N/mm     59.1%      ADEQUATE

[p545] Notch shear (smaller)                    340 kN       547 kN       62.1%      ADEQUATE

[p546] Notch bending (smaller)                  40.8 kNm     89.1 kNm     45.8%      ADEQUATE

[p547] Bolt shear (larger)                      550 kN       1129 kN      48.7%      ADEQUATE

[p548] Plate bearing (larger)                   550 kN       1558 kN      35.3%      ADEQUATE

[p549] EP shear (larger)                        550 kN       1420 kN      38.7%      ADEQUATE

[p550] Block tearing (larger)                   550 kN       1512 kN      36.4%      ADEQUATE

[p551] Weld (larger)                            640 N/mm     991 N/mm     64.5%      ADEQUATE

[p552] Notch shear (larger)                     550 kN       775 kN       71.0%      ADEQUATE

[p553] Notch bending (larger)                   60.5 kNm     164.3 kNm    36.8%      ADEQUATE

[p554] Supporting web bearing                   340 kN       1632 kN      20.8%      ADEQUATE

[p555] Supporting web shear                     210 kN       1139 kN      18.4%      ADEQUATE

[p556] References

[p557] BS EN 1993-1-8:2005, Clause 3.6 — Bolt shear and bearing resistance

[p558] BS EN 1993-1-8:2005, Table 3.3 — Minimum edge/end distances and spacings

[p559] BS EN 1993-1-8:2005, Table 3.4 — Bearing resistance coefficients

[p560] BS EN 1993-1-8:2005, Clause 3.10.2 — Block tearing

[p561] BS EN 1993-1-1:2005, Clause 6.2.6 — Shear resistance

[p562] BS EN 1993-1-8:2005, Clause 4.5.3.3 — Simplified fillet weld resistance

[p563] SCI P358 — Joints in Steel Construction: Simple Joints to Eurocode 3

[p564] UK NA to BS EN 1993-1-1 — Partial factors γM0 = 1.0, γM2 = 1.25

[p565] 