[p316] Task 18 — C061: Channel Lintel (UKPFC)

[p317] 

[p318] Verification Route

[p319] A 300 × 100 × 46 UKPFC acts as a lintel in a cavity wall, verified to BS EN 1993-1-1. The channel is an open monosymmetric section with the shear centre located on the opposite side of the web from the flanges. Eccentric wall loads create both bending and torsion. Checks: classification, major-axis bending, shear, LTB accounting for monosymmetric section, and torsional effects from eccentric loads. The underside plate is non-composite.

[p320] 

[p321] Design Data

[p322] Parameter

[p323] Value

[p324] Section

[p325] 300 × 100 × 46 UKPFC, S275

[p326] Span

[p327] 5000 mm (simply supported)

[p328] Outer leaf

[p329] 4.50 kN/m (characteristic)

[p330] Inner leaf

[p331] 3.00 kN/m (characteristic)

[p332] Self-weight

[p333] 0.45 kN/m

[p334] End conditions

[p335] Torsion restrained, warping free

[p336] Plate

[p337] 240 × 10 (non-composite)

[p338] 

[p339] Section Properties — 300 × 100 × 46 UKPFC

[p340] Property

[p341] Value

[p342] h

[p343] 300 mm

[p344] b

[p345] 100 mm

[p346] t_w

[p347] 9.0 mm

[p348] t_f

[p349] 16.5 mm

[p350] A

[p351] 58.7 cm² = 5870 mm²

[p352] I_y

[p353] 7220 cm⁴

[p354] I_z

[p355] 563 cm⁴

[p356] W_el,y

[p357] 481 cm³

[p358] W_pl,y

[p359] 576 cm³

[p360] c_y (from back of web)

[p361] 27.2 mm

[p362] S275 (t_f = 16.5 mm; 16 < t ≤ 40): f_y = 265 N/mm².

[p363] 

[p364] Step 1: ULS Loading

[p365] All loads are permanent (wall dead loads). γ_G = 1.35:

[p366] w_Ed = 1.35 × (4.50 + 3.00 + 0.45) = 1.35 × 7.95

[p367]     = 10.73 kN/m

[p368] 

[p369] M_y,Ed = 10.73 × 5.0²/8 = 33.5 kNm

[p370] V_Ed = 10.73 × 5.0/2 = 26.8 kN

[p371] 

[p372] Step 2: Cross-Section Classification

[p373] ε = √(235/265) = 0.942

[p374] 

[p375] Flange (outstand): c_f/t_f = (b - t_w)/t_f

[p376] = (100 - 9)/16.5 = 91/16.5 = 5.5

[p377] Class 1 limit: 9ε = 8.48;  5.5 < 8.48  → Class 1

[p378] 

[p379] Web (internal, bending): c_w/t_w = (h - 2t_f)/t_w

[p380] = (300 - 33)/9 = 267/9 = 29.7

[p381] Class 1 limit: 72ε = 67.8;  29.7 < 67.8  → Class 1

[p382] 

[p383] Classification: Class 1  ✓

[p384] 

[p385] Step 3: Shear Resistance

[p386] A_v = A - 2bt_f + (t_w + r)t_f  (for channel)

[p387]    ≈ h × t_w = 300 × 9 = 2700 mm²  (conservative)

[p388] 

[p389] V_pl,Rd = 2700 × 265/(√3 × 1.0) / 10³ = 413.1 kN

[p390] Unity = 26.8 / 413.1 = 0.065  ✓

[p391] V_Ed < 0.5 V_pl,Rd → no reduction for shear

[p392] 

[p393] Step 4: Torsional Effects from Eccentric Loading

[p394] The shear centre of a channel is located behind the web (on the open side). Eccentric loads about the shear centre create a distributed torque.

[p395] 

[p396] Shear centre position:

[p397] e_s = 3b²t_f / (6bt_f + ht_w)  (from web centreline)

[p398]    = 3×100²×16.5 / (6×100×16.5 + 300×9)

[p399]    = 495,000 / 12,600 = 39.3 mm (from web centreline)

[p400] 

[p401] Shear centre from back of web:

[p402] x_sc = t_w/2 - e_s = 4.5 - 39.3 = -34.8 mm

[p403] (34.8 mm behind the back of the web)

[p404] 

[p405] Eccentricities of loads from shear centre:

[p406] From the figure geometry, measuring from the shear centre:

[p407] Outer leaf centre: e_1 = 80 + 51 + 9 + 34.8 = 174.8 mm

[p408] Inner leaf centre: e_2 = -(20 + 45 - 9 - 34.8) = -21.2 mm

[p409] Self-weight (at centroid): e_sw = 27.2 + 34.8 = 62.0 mm

[p410] 

[p411] Distributed torque (characteristic):

[p412] t_k = 4.50×0.1748 + 3.00×(-0.0212) + 0.45×0.062

[p413]    = 0.787 - 0.064 + 0.028 = 0.751 kNm/m

[p414] 

[p415] t_Ed = 1.35 × 0.751 = 1.014 kNm/m

[p416] 

[p417] Resolved into flange lateral forces (SCI simplified method):

[p418] For a simply supported beam, torsion from eccentric load is resisted primarily by warping of the flanges. The torque is resolved into equal and opposite lateral forces on the flanges:

[p419] h_f = h - t_f = 300 - 16.5 = 283.5 mm

[p420] q_flange = t_Ed / h_f = 1.014 / 0.2835 = 3.58 kN/m

[p421] 

[p422] M_z,flange = q_flange × L²/8 = 3.58 × 25/8 = 11.2 kNm

[p423] This equivalent minor-axis moment represents the torsional effect on each flange.

[p424] 

[p425] Step 5: Major-Axis Bending Resistance

[p426] M_pl,y,Rd = W_pl,y × f_y / γ_M0

[p427]          = 576 × 10³ × 265 / 10⁶ = 152.6 kNm

[p428] Unity = 33.5 / 152.6 = 0.220  ✓

[p429] 

[p430] Step 6: LTB of Channel Section

[p431] For the 300 × 100 UKPFC laterally unrestrained over 5 m, LTB is critical. The elastic critical moment M_cr for a channel is lower than for an equivalent I-section due to the monosymmetric section. Using the general LTB approach (Clause 6.3.2.2):

[p432] 

[p433] Approximate M_cr (analytical, uniform moment assumption):

[p434] For a monosymmetric channel with shear centre offset:

[p435] M_cr = (π²EI_z/L²) × √(I_w/I_z + L²GI_T/(π²EI_z))

[p436] 

[p437] Using I_w ≈ I_z × h² × (b-c_y)²/(4(I_z+...)) — complex;

[p438] approximate I_w = 22.0 × 10⁹ mm⁶ (from tables)

[p439] 

[p440] M_cr ≈ (π²×210000×563×10⁴/5000²) × √(22×10⁹/(563×10⁴)

[p441]        + 5000²×81000×15.8×10⁴/(π²×210000×563×10⁴))

[p442] 

[p443] Term 1: π²×210000×563×10⁴/25×10⁶ = 46,674 N

[p444] Under √: 3908 + 21,765 = 25,673; √ = 160.2 mm

[p445] M_cr ≈ 46,674 × 160.2 / 10⁶ = 7.48 kNm

[p446] Engineering note: This very low M_cr reflects the severe LTB susceptibility of an unrestrained channel over 5 m. The top flange (compression flange) is an outstand with low lateral stiffness.

[p447] 

[p448] λ̄_LT = √(W_pl,y × f_y / M_cr) = √(152.6/7.48) = √20.4 = 4.52

[p449] At λ̄_LT > 3.0, χ_LT is very small — the channel is severely affected by LTB. Using buckling curve d (Table 6.4, UK NA — channels, α_LT = 0.76):

[p450] Φ_LT = 0.5[1 + 0.76(4.52 - 0.2) + 4.52²]

[p451]     = 0.5[1 + 3.283 + 20.43] = 12.36

[p452] 

[p453] χ_LT = 1/(12.36 + √(12.36² - 4.52²))

[p454]     = 1/(12.36 + √(152.8 - 20.4))

[p455]     = 1/(12.36 + 11.51) = 0.042

[p456] 

[p457] M_b,Rd = 0.042 × 152.6 = 6.4 kNm

[p458] 

[p459] LTB Unity = M_y,Ed / M_b,Rd = 33.5 / 6.4 = 5.23 >> 1.0  FAILS

[p460] 

[p461] Engineering interpretation: The 300 × 100 UKPFC is grossly inadequate for LTB over a 5 m unrestrained span. This is expected — open channel sections have very poor lateral torsional buckling resistance when used without lateral restraint. In practice, the wall construction (particularly the inner leaf in close contact) would provide some lateral restraint, but the problem states the beam is laterally unrestrained.

[p462] 

[p463] Summary

[p464] Check

[p465] Resistance

[p466] Applied

[p467] Unity

[p468] Classification

[p469] Class 1

[p470] -

[p471] -

[p472] Shear

[p473] 413.1 kN

[p474] 26.8 kN

[p475] 0.065

[p476] Bending (x-section)

[p477] 152.6 kNm

[p478] 33.5 kNm

[p479] 0.220

[p480] LTB

[p481] 6.4 kNm

[p482] 33.5 kNm

[p483] 5.23 FAIL

[p484] 

[p485] Conclusion

[p486] The 300 × 100 × 46 UKPFC lintel FAILS in lateral-torsional buckling.

[p487] While the cross-section has adequate bending capacity (0.220 utilisation), the unrestrained channel over 5 m is severely susceptible to LTB (χ_LT = 0.042, unity = 5.23). This failure motivates the alternative RHS solution in C062 — a closed section is not susceptible to LTB.

[p488] 