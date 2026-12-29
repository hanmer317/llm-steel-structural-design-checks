[p438] Task 5 — C024: Beam-to-CHS Fin Plate Connection

[p439] CHS 244.5×12.5 S355 column. Left: 406×178×74 UKB (V=200kN). Right: 533×210×92 UKB (V=300kN).

[p440] M20 Gr 8.8 bolts, 8 mm fillet welds. Check shear and tying independently.

[p441] 

[p442] LEFT CONNECTION — 406×178×74 UKB, V_Ed = 200 kN

[p443] Connection Data

[p444] Fin plate: 100×10, 4 bolts single line, plate length 290 mm

[p445] t_w (beam) = 9.5 mm, f_u = 410 MPa

[p446] 

[p447] Shear Checks

[p448] Bolt shear:

[p449] 4 × 94.1 = 376.3 kN → 200/376.3 = 0.531  ✓

[p450] Bearing on fin plate:

[p451] End bolt: F_b,Rd = 99.4 kN; Inner bolt: 133.0 kN

[p452] Total = 2×99.4 + 2×133.0 = 464.8 kN → 200/464.8 = 0.430  ✓

[p453] Bearing on beam web:

[p454] Total = 2×94.5 + 2×126.3 = 441.6 kN → 200/441.6 = 0.453  ✓

[p455] Fin plate net shear:

[p456] A_v,net = (290−4×22)×10 = 2020 mm²

[p457] V_Rd,net = 2020×410/(√3×1.25) = 382.6 kN → 200/382.6 = 0.523  ✓

[p458] Fin plate bending (e = 50 mm):

[p459] M_Ed = 200×50 = 10.0 kN·m; M_Rd = 140167×275 = 38.5 kN·m → 0.260  ✓

[p460] Weld:

[p461] F_w,Rd = 2×222.7×5.6×290 = 723.3 kN → 200/723.3 = 0.277  ✓

[p462] 

[p463] Tying Checks (T_Ed = 200 kN)

[p464] Bolt shear: 376.3 kN → 0.531  ✓

[p465] Bearing fin plate: 4×124.7 = 498.9 kN → 0.401  ✓

[p466] Bearing beam web: 4×94.5 = 377.9 kN → 0.529  ✓

[p467] Net section: 595.5 kN → 0.336  ✓

[p468] Weld: 723.3 kN → 0.277  ✓

[p469] Left connection: ADEQUATE for shear and tying.

[p470] 

[p471] RIGHT CONNECTION — 533×210×92 UKB, V_Ed = 300 kN

[p472] Connection Data

[p473] Fin plate: 160×10, 10 bolts (5×2), plate length 360 mm

[p474] t_w (beam) = 10.1 mm, p₂ = 60 mm

[p475] 

[p476] Shear Checks

[p477] Bolt shear:

[p478] 10 × 94.1 = 941 kN → 300/941 = 0.319  ✓

[p479] Bearing on fin plate:

[p480] Min per bolt = 99.4 kN > V/n = 30 kN → 0.302  ✓

[p481] Fin plate net shear:

[p482] A_v,net = (360−5×22)×10 = 2500 mm²

[p483] V_Rd,net = 2500×410/(√3×1.25) = 473.5 kN → 300/473.5 = 0.634  ✓

[p484] Fin plate bending (e = 80 mm to centroid):

[p485] M_Ed = 300×80 = 24.0 kN·m; M_Rd = 216000×275 = 59.4 kN·m → 0.404  ✓

[p486] Weld:

[p487] F_w,Rd = 2×222.7×5.6×360 = 897.3 kN → 300/897.3 = 0.334  ✓

[p488] 

[p489] Tying Checks (T_Ed = 300 kN)

[p490] Bolt shear: 941 kN → 0.319  ✓

[p491] Bearing fin plate: 10×124.7 = 1247 kN → 0.241  ✓

[p492] Bearing beam web: 10×126.0 = 1260 kN → 0.238  ✓

[p493] Net section: 0.9×2500×410/1.25 = 738 kN → 0.407  ✓

[p494] Weld: 897.3 kN → 0.334  ✓

[p495] Right connection: ADEQUATE for shear and tying.

[p496] 

[p497] 3. Conclusions

[p498] Connection

[p499] Governing Check

[p500] Utilisation

[p501] Verdict

[p502] Left (V=200 kN)

[p503] Bolt shear (shear & tying)

[p504] 0.53

[p505] ADEQUATE

[p506] Right (V=300 kN)

[p507] Fin plate net shear

[p508] 0.63

[p509] ADEQUATE

[p510] Both connections satisfy all shear and tying checks independently. Both are ADEQUATE.