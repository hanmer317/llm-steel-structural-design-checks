[p1] Generation Level Responses

[p2] Claude 5.5 Opus Max

[p3] 89 steel design case responses

[p4] Case index

[p5] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)

[p6] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).

[p7] 2.1 Section and material properties

[p8] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.

[p9] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).

[p11] Classification (EN 1993-1-1 Table 5.2):

[p12] Flange outstand:  mm, so  → Class 1.

[p13] Web in bending:  → Class 1.

[p14] The section is Class 1, so :

[p16] 2.2 Design bending moment

[p17] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:

[p19] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.

[p20] 2.3 Case 1 – load suspended from the bottom flange

[p21] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with

[p23] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:

[p25] Elastic critical moment (NCCI SN003, zg = 0):

[p31] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):

[p39] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.

[p40] 2.4 Case 2 – load applied at top-flange level

[p41] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so

[p49] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.

[p50] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.

[p51] Conclusions

[p52] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.

[p53] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.

[p54] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.

[p55] Bearing on the masonry, web bearing and shear are outside the stated scope.

[p56] C005 — Fully restrained simply supported beam, 533 × 210 × 92 UKB in S275 (ACC_26)

[p57] Adopted route. Actions are combined per BS EN 1990 with the UK NA (Expressions 6.10a and 6.10b; the less favourable is used). Cross-section resistance is checked per BS EN 1993-1-1:2005 + UK NA, 6.2. Shear buckling and the resistance to transverse forces follow BS EN 1993-1-5 (5.1 and Section 6). SLS deflection is checked against the stated L/360 limit. The tabulated route uses SCI P363 (Blue Book, S275) design data. The beam is fully laterally restrained, so LTB does not apply (EN 1993-1-1 6.3.2.1).

[p58] 2.1 Actions and design effects

[p59] Combination. q1 and Q2 are not independent, so they act together as a single leading variable action. They are not storage, so ψ0 = 0.7 (UK NA Table NA.A1.1). From UK NA Table NA.A1.2(B): γG = 1.35, ξ = 0.925 and γQ = 1.5, so ξγG = 0.925 × 1.35 ≈ 1.25.

[p60] Expression 6.10b governs: F1,d = 63.75 kN/m and F2,d = 125 kN at mid-span.

[p64] Shear at mid-span: V = F2,d/2 = 62.5 kN.

[p65] 2.2 Section and material properties; classification

[p66] 533 × 210 × 92 UKB (SCI P363): h = 533.1 mm, b = 209.3 mm, tw = 10.1 mm, tf = 15.6 mm, r = 12.7 mm, d = 476.5 mm, A = 117 cm², Iy = 55 200 cm⁴, Wpl,y = 2360 cm³.

[p67] S275 with tf = 15.6 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7, per the UK NA). E = 210 000 N/mm². γM0 = γM1 = 1.0 (UK NA to EN 1993-1-1 6.1(1)). ε = √(235/275) = 0.924.

[p68] Flange:  → Class 1.

[p69] Web (bending):  → Class 1.

[p70] The section is Class 1, so plastic resistances apply.

[p71] 2.3 Cross-sectional resistance

[p72] Shear-buckling applicability (EN 1993-1-1 6.2.6(6); EN 1993-1-5 5.1(2); η = 1.0 per the UK NA):

[p74] No shear-buckling check is required.

[p75] Shear (EN 1993-1-1 6.2.6(3)a, rolled I-section, load parallel to the web):

[p79] Bending (6.2.5, Eq. 6.13):

[p82] Shear–bending interaction (6.2.8(2)). At mid-span V = 62.5 kN, and at the supports (where M = 0) VEd = 269.7 kN. Both are below 0.5Vpl,Rd = 454 kN, so no reduction of Mc,Rd is required.

[p83] 2.4 Web resistance to transverse forces at the unstiffened end support

[p84] BS EN 1993-1-5 Section 6, with ss = 50 mm and c = 0. The force is applied through one flange next to an unstiffened end, which is loading type (c) of Figure 6.1. With no longitudinal stiffeners:

[p89] Effective loaded length, type (c) branch (6.5(3)):

[p95] The smaller value governs: ly = 150.3 mm. The limit le = ss + c = 50 mm controls le.

[p101] 2.5 Serviceability (vertical deflection under variable actions)

[p102] The permanent actions are applied before the brittle finishes, so only q1 = 30 kN/m and Q2 = 50 kN are considered (characteristic values):

[p106] 2.6 Tabulated resistance route (SCI P363 Blue Book, S275, 533 × 210 × 92 UKB)

[p107] Note on the table values: the Blue Book Vc,Rd uses the rounded A = 117 cm², which matches the calculation above. The web-bearing table’s “c = 0” row applies because c (= 0) < clim.

[p108] Conclusions

[p109] ULS design effects (Expression 6.10b governs): MEd = 539.8 kNm and VEd = 269.7 kN.

[p110] Utilisations: bending 0.83, shear 0.30 (no shear buckling, no shear–moment interaction), end-support web bearing/buckling 0.83 (type (c), le limited to ss + c = 50 mm, ly from Eq. 6.11).

[p111] SLS deflection: 8.5 mm against the L/360 limit of 18.1 mm.

[p112] The 533 × 210 × 92 UKB in S275 is adequate. The tabulated (Blue Book) route gives the same conclusion.

[p113] C007 — Beam with lateral restraint at the load points only, 457 × 191 × 82 UKB in S275 (ACC_26)

[p114] Adopted route. Actions per BS EN 1990 + UK NA (6.10a/6.10b). Cross-section checks per BS EN 1993-1-1 6.2 + UK NA. LTB per 6.3.2.3 (rolled-section method with the UK NA parameters) for the governing restrained segment, with C1 from NCCI SN003 and f from 6.3.2.3(2). Transverse-force applicability per BS EN 1993-1-5 Section 6. Tabulated check from SCI P363 (Blue Book, S275).

[p115] 2.1 Actions and design effects

[p116] ψ0 = 0.7 (not storage). Q1 and Q2 are not independent, so they act as one leading variable action. From the UK NA Table NA.A1.2(B): 6.10a uses 1.35Gk + 1.05Qk and 6.10b uses 1.25Gk + 1.5Qk.

[p117] 6.10b gives the larger moments and shears (the 0.3 kN/m higher self weight in 6.10a is far outweighed by the point loads). Simply supported, L = 9.0 m, B at 3.0 m, C at 6.0 m:

[p121] Shears: VA = 133.5 kN; V just left of B = 122.3 kN; just right of B = -17.7 kN; just left of C = -29.0 kN; just right of C = -99.0 kN; VD = −110.2 kN.

[p122] 2.2 Buckling segment, properties and classification

[p123] Lateral restraints at A, B, C and D give three 3.0 m segments.

[p124] AB carries 0 → 383.8 kNm (ψ ≈ 0, C1 ≈ 1.77).

[p125] CD carries 313.8 → 0 kNm (C1 ≈ 1.77).

[p126] BC carries 383.8 → 313.8 kNm, i.e. the largest moments over its whole length with the most nearly uniform diagram.

[p127] BC governs. Its end-moment ratio is ψ = MC/MB = 313.75/383.75 = 0.818. The self weight changes the BC moment diagram by less than 0.3 % and is ignored for C1. Interpolating NCCI SN003 (end moments, k = 1: C1 = 1.00 at ψ = 1 and 1.14 at ψ = 0.75) gives C1 = 1.00 + (1 − 0.818)/0.25 × 0.14 = 1.10. Lcr = 3000 mm (k = kw = 1.0, as specified).

[p128] 457 × 191 × 82 UKB (SCI P363): h = 460.0, b = 191.3, tw = 9.9, tf = 16.0, r = 10.2, d = 407.6 mm; A = 104 cm², Iy = 37 100 cm⁴, Iz = 1870 cm⁴, Wpl,y = 1830 cm³, It = 69.2 cm⁴, Iw = 0.922 dm⁶.

[p129] S275 with tf = 16.0 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0. ε = 0.924.

[p130] Classification (Table 5.2):

[p131] Flange: cf/tf = 80.5/16.0 = 5.03 ≤ 9ε = 8.32 → Class 1.

[p132] Web: cw/tw = 407.6/9.9 = 41.2 ≤ 72ε = 66.6 → Class 1.

[p133] The section is Class 1.

[p134] 2.3 Cross-sectional resistance

[p135] Shear buckling: hw/tw = 428/9.9 = 43.2 ≤ 72ε/η = 66.6 (η = 1.0, UK NA), so no shear-buckling check is required (EN 1993-1-1 6.2.6(6)).

[p136] Shear:

[p140] Bending (Eq. 6.13): Mc,Rd = 1830×10³ × 275 = 503.2 kNm ≥ MEd = 383.8 kNm (0.76) ✓.

[p141] Shear–bending interaction: at B, V = 122.3 kN < 0.5Vpl,Rd = 378 kN, so there is no reduction (6.2.8(2)).

[p142] 2.4 Member buckling resistance (segment BC)

[p145] with  kN,  mm² and  mm².

[p146] h/b = 2.40 > 2, so curve c (αLT = 0.49) applies, with λ̄LT,0 = 0.4 and β = 0.75 (UK NA to 6.3.2.3).

[p149] UK NA: kc = 1/√C1 = 0.953. For comparison, Table 6.6 gives 1/(1.33 − 0.33ψ) = 0.943.

[p153] Segments AB and CD (C1 = 1.77) give Mb,Rd ≈ 503 kNm, which is greater than their maximum moments, so they are not critical.

[p154] 2.5 Transverse-force applicability

[p155] The secondary beams are connected into the web of the primary beam. Their reactions at B and C pass into the web as shear through the bolted connection, not as a force bearing on a flange.

[p156] At A and D, flexible end plates welded to the web carry the reactions into the columns, again without flange bearing.

[p157] There is therefore no transverse force applied through a flange. The patch loading / web bearing check of BS EN 1993-1-5 Section 6 is not needed for this arrangement.

[p158] 2.6 Tabulated resistance route (SCI P363, S275, 457 × 191 × 82 UKB)

[p159] Vc,Rd = 756 kN ≥ 133.5 kN (0.18) ✓

[p160] Mc,y,Rd = 503 kNm ≥ 383.8 kNm (0.76) ✓

[p161] Mb,Rd at L = 3.0 m: 420 kNm (C1 = 1.00) and 445 kNm (C1 = 1.13). Interpolating to C1 = 1.10 gives Mb,Rd ≈ 440 kNm ≥ 383.8 kNm (0.87) ✓. Even the C1 = 1.0 value (420 kNm, 0.91) is adequate.

[p162] Conclusions

[p163] Governing segment: BC (Lcr = 3.0 m, ψ = 0.82, C1 = 1.10).

[p164] Mb,Rd = 440 kNm against MEd = 383.8 kNm (utilisation 0.87).

[p165] Cross-section: bending 0.76 and shear 0.18, with no shear buckling and no shear–bending interaction.

[p166] No web transverse-force check is needed for web-connected secondary beams and end-plate supports.

[p167] The 457 × 191 × 82 UKB in S275 is adequate. The Blue Book values confirm this.

[p168] C009 — Unrestrained 254 × 254 × 89 UKC beam with eccentric bottom-flange load: simplified bending + torsion method (ACC_26)

[p169] Adopted route. BS EN 1990 + UK NA for actions. BS EN 1993-1-1:2005 + UK NA for resistances. The torsion is treated by the prescribed simplified flange-force method:

[p170] St Venant stiffness is ignored, and the torque is carried entirely by lateral bending of the flanges (warping).

[p171] The flange bending is expressed as an equivalent minor-axis moment.

[p172] The member is then verified with the 6.3.3 interaction (Annex B factors) with NEd = 0.

[p173] The LTB slenderness uses the simplified expression λ̄LT = (1/√C1)·U·V·λ̄z·√βw (SCI P362, after NCCI SN002), with U and X from SCI P363.

[p174] 2.1 Actions and flange-force model

[p175] ULS (UK NA Table NA.A1.2(B)): 6.10b gives gd = 1.25 × 0.9 = 1.125 kN/m and Fd = 1.5 × 60 = 90 kN. 6.10a would give 1.215 kN/m and 63 kN, so 6.10b governs.

[p176] SLS (characteristic): Qk = 60 kN applied with e = 75 mm. The self weight acts through the web line and adds no torque.

[p177] Representation of the eccentric load. The load is replaced by:

[p178] a vertical force Fd through the web/shear centre, and

[p179] a torque TEd = Fd·e, carried as a couple of equal and opposite horizontal forces Fh at the two flange centroids, which are hs = h − tf = 260.3 − 17.3 = 243.0 mm apart.

[p182] 2.2 Design effects, buckling length and properties

[p185] Each flange acts as a beam spanning 4.0 m, simply supported laterally. The ends are fixed against torsion (the flanges are held laterally) but free to warp (no flange end moment).

[p187] Each flange provides about half of the minor-axis resistance (Wpl,f ≈ Wpl,z/2). The flange bending is therefore equivalent to a minor-axis moment on the whole section of

[p189] The associated flange (warping) shear is Fh/2 = 13.9 kN per flange, which is negligible compared with the flange shear resistance btf fy/√3 = 678 kN.

[p190] Buckling length. The member is unrestrained between supports. Its ends are restrained against lateral movement and twist and are free to rotate on plan and to warp, so k = kw = 1.0 and Lcr = L = 4.0 m. The load acts on the bottom flange, below the shear centre, so it is not destabilizing.

[p191] Properties: 254 × 254 × 89 UKC (SCI P363): h = 260.3, b = 256.3, tw = 10.3, tf = 17.3, r = 12.7, d = 200.3 mm; A = 113 cm², Iz = 4860 cm⁴, iz = 6.55 cm, Wpl,y = 1220 cm³, Wpl,z = 575 cm³, It = 102 cm⁴, Iw = 0.717 dm⁶, U = 0.850, X = 14.5.

[p192] S275 with tf = 17.3 mm > 16 mm, so fy = 265 N/mm² (BS EN 10025-2 Table 7, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0.

[p193] 2.3 Serviceability twist (simplified flange-bending model)

[p197] The flanges deflect laterally in opposite directions, which gives this rotation.

[p198] Assessment. SCI guidance (P385/P057) suggests limiting the serviceability twist to about 2°. The simplified model gives 2.3°, which is slightly above that limit. This model ignores the St Venant torsional stiffness, so it overestimates the twist. Compliance would need either the more refined torsional analysis (outside the scope of this task) or a change of detail, such as a smaller eccentricity or torsional restraint at mid-span. Deflection is not assessed here, as stated in the task.

[p199] 2.4 Classification and cross-sectional resistance

[p200] ε = √(235/265) = 0.942.

[p201] Flange: cf/tf = 110.3/17.3 = 6.38 ≤ 9ε = 8.48 → Class 1.

[p202] Web: cw/tw = 200.3/10.3 = 19.4 ≤ 72ε = 67.8 → Class 1.

[p203] The section is Class 1.

[p204] Shear buckling: hw/tw = 225.7/10.3 = 21.9 ≤ 72ε/η = 67.8 (η = 1.0), so it is not required.

[p205] Shear:

[p208] VEd < 0.5Vpl,Rd, so there is no moment reduction (6.2.8(2)).

[p209] Bending resistances:

[p210] My,Rd = Wpl,y fy/γM0 = 1220×10³ × 265 = 323.3 kNm.

[p211] Mz,Rd = Wpl,z fy/γM0 = 575×10³ × 265 = 152.4 kNm (equivalently 76.2 kNm per flange).

[p212] Cross-section interaction (NEd = 0). Linear summation, 6.2.1(7):

[p215] Eq. (6.41) with α = 2 and β = 5n = 0 → 1 gives 0.446.

[p216] 2.5 Lateral–torsional buckling (simplified slenderness)

[p217] C1 = 1.35 for a central point load (NCCI SN003). The load is not destabilizing. βw = 1.0 (Class 1). λ1 = π√(E/fy) = 88.4.

[p222] Rolled UKC with h/b ≤ 2: curve b, λ̄LT,0 = 0.4, β = 0.75 (6.3.2.3 + UK NA):

[p226] Check via Mcr (SN003): Mcr = 1419 kNm gives λ̄LT = 0.477 and again χLT,mod = 1.00.

[p227] 2.6 Combined bending and torsion – member interaction (6.3.3 with NEd = 0)

[p228] Equivalent uniform moment factors (Annex B, Table B.3). Both the major-axis moment and the lateral flange moment come mainly from a central point load with zero end moments (αh = 0), so

[p230] Interaction factors for a member susceptible to torsional deformation (Table B.2, Class 1, ny = nz = 0): kyy = Cmy = 0.90, kzz = Cmz = 0.90, kyz = 0.6kzz = 0.54, kzy = 1.0.

[p235] Conclusions

[p236] Flange-force model: TEd = 6.75 kNm, Fh,Ed = 27.8 kN, Mf,Ed = 27.8 kNm per flange (Mz,Ed = 55.6 kNm).

[p237] ULS: cross-section utilisation 0.65, shear 0.10, LTB Mb,Rd = Mc,Rd = 323 kNm, member interaction 0.61 (governing Eq. 6.62). The 254 × 254 × 89 UKC in S275 is adequate at ULS for combined bending and torsion.

[p238] SLS: the simplified twist of 2.3° slightly exceeds the suggested 2° limit. Because the simplified model is conservative (it ignores St Venant stiffness), refined analysis or a detail change would be needed to demonstrate SLS acceptability.

[p239] C011 — Pin-ended column, 356 × 368 × 129 UKC in S355 (ACC_26)

[p240] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p241] Classification per 5.5 (Table 5.2).

[p242] Cross-section compression per 6.2.4.

[p243] Flexural buckling per 6.3.1.1–6.3.1.3 (Tables 6.1 and 6.2).

[p244] Torsional buckling per 6.3.1.4, with Ncr,T from the classical expression (as used in SCI P363).

[p245] Tabulated check against SCI P363 (Blue Book) S355 data.

[p246] NEd = 3500 kN.

[p247] 2.1 Properties and classification

[p248] 356 × 368 × 129 UKC (SCI P363): h = 355.6, b = 368.6, tw = 10.4, tf = 17.5, r = 15.2, d = 290.2 mm; A = 164 cm², iy = 15.6 cm, iz = 9.43 cm, It = 153 cm⁴, Iw = 4.18 dm⁶.

[p249] S355 with tf = 17.5 mm (16 < t ≤ 40 mm), so fy = 345 N/mm² (BS EN 10025-2 Table 7, per the UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0 (UK NA). ε = √(235/345) = 0.825.

[p250] Classification in pure compression (Table 5.2):

[p251] Flange outstand: cf/tf = 163.9/17.5 = 9.37. Since 10ε = 8.25 < 9.37 ≤ 14ε = 11.55, the flange is Class 3.

[p252] Web: cw/tw = 290.2/10.4 = 27.9. Since 33ε = 27.2 < 27.9 ≤ 38ε = 31.4, the web is Class 2.

[p253] The cross-section is Class 3 (governed by the flange). Gross properties apply: Aeff = A, and Nc,Rd uses A fy.

[p254] 2.2 Cross-section compression (6.2.4, Eq. 6.10)

[p256] 2.3 Flexural buckling

[p257] Both ends are pinned about both axes, with no intermediate restraint, so Lcr,y = Lcr,z = 6000 mm (k = 1.0). λ1 = π√(E/fy) = 93.9ε = 77.51.

[p258] Buckling curves (Table 6.2, rolled I/H section with h/b = 0.96 ≤ 1.2 and tf ≤ 100 mm): y–y curve b (α = 0.34), z–z curve c (α = 0.49).

[p266] Minor-axis flexural buckling governs: NEd/Nb,z,Rd = 3500/3672 = 0.953 ≤ 1.0 ✓.

[p267] 2.4 Torsional buckling and torsional–flexural applicability (6.3.1.4)

[p268] The end connections are assumed to prevent twist at both ends, so the torsional buckling length is lT = 6.0 m. For a doubly symmetric section y0 = z0 = 0, so i0² = iy² + iz²:

[p271] where i0² = 156² + 94.3² = 33228 mm².

[p273] Using the z–z curve (curve c, as 6.3.1.4(1) permits): Φ = 0.885 and χT = 0.713.

[p275] Torsional buckling does not govern. Because the shear centre coincides with the centroid of this doubly symmetric section, torsional and flexural modes uncouple and torsional–flexural buckling is not applicable. The pure torsional mode is the only one to check.

[p276] 2.5 Tabulated resistance route (SCI P363, S355, 356 × 368 × 129 UKC, buckling length 6.0 m)

[p277] The governing tabulated value is 3670 kN ≥ 3500 kN (0.95) ✓.

[p278] Conclusions

[p279] The section is Class 3 in compression (flange-governed), so gross area is used.

[p280] Nc,Rd = 5658 kN and Nb,y,Rd = 5012 kN. Nb,z,Rd = 3672 kN governs; Nb,T,Rd = 4037 kN.

[p281] Torsional–flexural buckling is not relevant for this doubly symmetric section.

[p282] The 356 × 368 × 129 UKC in S355 is adequate for NEd = 3500 kN (utilisation 0.95, minor-axis flexural buckling). The Blue Book confirms this.

[p283] C012 — Column with a mid-height tie restraining minor-axis buckling, 305 × 305 × 97 UKC in S275 (ACC_26)

[p284] Adopted route. BS EN 1993-1-1:2005 + UK NA: classification (Table 5.2), cross-section compression (6.2.4), flexural buckling (6.3.1.1–6.3.1.3) with axis-specific buckling lengths, torsional buckling (6.3.1.4), and a tabulated check with SCI P363 (Blue Book) S275 data. NEd = 2850 kN.

[p285] 2.1 Properties and classification

[p286] 305 × 305 × 97 UKC (SCI P363): h = 307.9, b = 305.3, tw = 9.9, tf = 15.4, r = 15.2, d = 246.7 mm; A = 123 cm², iy = 13.4 cm, iz = 7.69 cm, It = 91.2 cm⁴, Iw = 1.56 dm⁶.

[p287] S275 with tf = 15.4 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0. ε = 0.924.

[p288] Classification in compression (Table 5.2):

[p289] Flange: cf/tf = 132.5/15.4 = 8.60. Since 9ε = 8.32 < 8.60 ≤ 10ε = 9.24, the flange is Class 2.

[p290] Web: cw/tw = 246.7/9.9 = 24.9 ≤ 33ε = 30.5, so the web is Class 1.

[p291] The section is Class 2, so the gross area is effective.

[p292] 2.2 Cross-section compression (Eq. 6.10)

[p294] 2.3 Restraints and flexural buckling

[p295] Restraint interpretation. The ends hold the column in position but do not restrain its direction, so they are pinned (k = 1.0). The mid-height tie restrains lateral movement for buckling about the z–z axis only and does not restrain direction:

[p296] Major axis (y–y): no intermediate restraint, so Lcr,y = 6000 mm.

[p297] Minor axis (z–z): restrained at mid-height, so Lcr,z = 3000 mm.

[p298] λ1 = π√(E/fy) = 86.81. From Table 6.2 (rolled, h/b = 1.01 ≤ 1.2, tf ≤ 100 mm): y–y curve b, z–z curve c.

[p303] where  and  (Eq. 6.49), with α = 0.34 (b) and 0.49 (c).

[p304] 2.4 Torsional buckling (6.3.1.4)

[p305] The tie also provides torsional restraint at mid-height, and the ends prevent twist, so the torsional buckling length is lT = 3000 mm. With i0² = iy² + iz² = 134² + 76.9² = 23870 mm² (doubly symmetric, y0 = z0 = 0):

[p310] Without the tie’s torsional restraint (lT = 6.0 m), Ncr,T would fall to 6857 kN. The restraint is therefore relevant, but torsional buckling still does not govern.

[p311] Torsional–flexural buckling. The section is doubly symmetric, so its shear centre coincides with its centroid. Flexural and torsional modes are uncoupled, and torsional–flexural buckling does not apply.

[p312] 2.5 Tabulated resistance route (SCI P363, S275, 305 × 305 × 97 UKC)

[p313] The governing tabulated value is 2950 kN ≥ 2850 kN (0.966) ✓.

[p314] Conclusions

[p315] The section is Class 2 in compression.

[p316] Governing resistance: minor-axis flexural buckling over the 3.0 m half-height, Nb,z,Rd = 2946 kN (utilisation 0.97).

[p317] Major-axis buckling over 6.0 m (Nb,y,Rd = 2967 kN) is almost as critical.

[p318] Torsional buckling (Nb,T,Rd = 2978 kN, lT = 3.0 m) is not critical, and torsional–flexural buckling does not apply.

[p319] The 305 × 305 × 97 UKC in S275 is adequate for NEd = 2850 kN.

[p320] C013 — 203 × 203 × 46 UKC in S275 under compression and biaxial bending (ACC_24)

[p321] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p322] Cross-section: 6.2.9.1 for Class 1 (Eq. 6.36, 6.38 and 6.41).

[p323] Member: 6.3.3, Eq. (6.61) and (6.62), with interaction factors by Method 2 (Annex B, Table B.2, member susceptible to torsional deformation). 6.3.3(5) allows Annex A or B and the UK NA does not restrict the choice.

[p324] Flexural buckling per 6.3.1. LTB per 6.3.2.3 (rolled sections, UK NA parameters), with C1 from NCCI SN003.

[p325] 2.1 Design actions

[p326] NEd = 590 kN, axial at both ends; constant along the member.

[p327] My,Ed = 30 kNm, varying linearly from 0 at one end to 30 kNm at the other (ψy = 0).

[p328] Mz,Ed = 1 kNm, varying linearly from 0 to 1 kNm (ψz = 0).

[p329] The accompanying shear (≈ My,Ed/L = 6 kN) is negligible.

[p330] Lcr,y = Lcr,z = 5000 mm. The member is laterally unrestrained over 5.0 m, so the LTB segment is 5.0 m with ψ = 0.

[p331] 2.2 Section and material properties

[p332] 203 × 203 × 46 UKC (SCI P363): h = 203.2, b = 203.6, tw = 7.2, tf = 11.0, r = 10.2, d = 160.8 mm; A = 58.7 cm², Iy = 4570 cm⁴, Iz = 1550 cm⁴, iy = 8.82 cm, iz = 5.13 cm, Wpl,y = 497 cm³, Wpl,z = 231 cm³, It = 22.2 cm⁴, Iw = 0.143 dm⁶.

[p333] S275 with tf = 11.0 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². ε = 0.924.

[p334] 2.3 Cross-section classification

[p335] Flange: cf/tf = 88.0/11.0 = 8.00 ≤ 9ε = 8.32 → Class 1.

[p336] Web: even under pure compression, cw/tw = 160.8/7.2 = 22.3 ≤ 33ε = 30.5 → Class 1.

[p337] The section is Class 1 for any combination of N and M, so plastic resistances apply.

[p338] 2.4 Partial factors

[p339] γM0 = 1.0 and γM1 = 1.0 (BS EN 1993-1-1 6.1(1) with the UK NA).

[p340] 2.5 Cross-section resistance (6.2.9.1)

[p344] NEd = 590 kN exceeds both 0.25Npl,Rd = 404 kN and 0.5hwtwfy = 179 kN, so 6.2.9.1(4) requires allowance for the axial force.

[p351] Biaxial criterion (6.41) for I/H sections: α = 2, β = 5n = 1.83 (≥ 1).

[p353] The conservative linear summation NEd/Npl,Rd + My,Ed/Mpl,y,Rd + Mz,Ed/Mpl,z,Rd = 0.601 also satisfies the check.

[p354] 2.6 Member stability (6.3.3, Method 2 – Annex B)

[p355] Flexural buckling (Table 6.2: rolled, h/b = 1.00 ≤ 1.2, tf ≤ 100 mm; y–y curve b, z–z curve c). λ1 = 86.81.

[p359] Lateral–torsional buckling. The moment is linear with ψ = 0, so C1 = 1.77 (NCCI SN003, k = kw = 1).

[p363] With curve b (h/b ≤ 2, UK NA), λ̄LT,0 = 0.4 and β = 0.75: ΦLT = 0.687 and χLT = 0.904.

[p366] Here kc = 0.752, which agrees with Table 6.6 at ψ = 0.

[p368] Equivalent uniform moment factors (Table B.3, linear diagrams with ψ = 0): Cmy = Cmz = CmLT = 0.6 + 0.4 × 0 = 0.6 (≥ 0.4).

[p369] Interaction factors (Table B.2, Class 1):

[p377] Verification:

[p384] Conclusions

[p385] The section is Class 1. The cross-section interaction (6.41) gives 0.094 (linear summation 0.60).

[p386] Member resistances: Nb,y,Rd = 1307 kN, Nb,z,Rd = 762 kN, Mb,Rd = 136.7 kNm (χLT,mod = 1.0 with C1 = 1.77).

[p387] Member interaction (Annex B): Eq. (6.61) = 0.622 and Eq. (6.62) = 0.964.

[p388] The 203 × 203 × 46 UKC in S275 is adequate. Minor-axis flexural buckling combined with bending (Eq. 6.62) governs, at about 96% utilisation.

[p389] C014 — Beam-column with mid-span lateral and torsional restraint, 457 × 191 × 67 UKB in S355 (ACC_24)

[p390] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p391] Classification under the actual combination of N and M (Table 5.2).

[p392] Cross-section checks: 6.2.6 shear, 6.2.9.2 Class 3 N + M.

[p393] Shear-buckling applicability per 6.2.6(6) / EN 1993-1-5 5.1.

[p394] Member check per 6.3.3 with Method 2 (Annex B, Tables B.1–B.3) for a member susceptible to torsional deformation. Flexural buckling per 6.3.1. LTB per 6.3.2.3 (UK NA), with C1 from NCCI SN003.

[p395] Section data from SCI P363.

[p396] 2.1 Design actions and internal forces

[p397] The ULS design values are given: Fd,1 = 92 kN at mid-span, Fd,2 = 1.8 kN/m over 6.0 m, and NEd = 1100 kN (constant compression). The beam is simply supported (pinned about both axes).

[p401] 2.2 Section properties and classification

[p402] 457 × 191 × 67 UKB (SCI P363): h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2, c = d = 407.6 mm; A = 85.5 cm², Iy = 29 400 cm⁴, Iz = 1450 cm⁴, iy = 18.5 cm, iz = 4.12 cm, Wel,y = 1300 cm³, Wpl,y = 1470 cm³, It = 37.1 cm⁴, Iw = 0.705 dm⁶.

[p403] S355 with tf = 12.7 mm ≤ 16 mm, so fy = 355 N/mm² (BS EN 10025-2, UK NA). ε = √(235/355) = 0.8136. E = 210 000 N/mm², G = 81 000 N/mm².

[p404] Flange: cf/tf = 80.5/12.7 = 6.34 ≤ 9ε = 7.32 → Class 1.

[p405] Web under the actual N + M at the critical section (B), with c/tw = 407.6/8.5 = 47.95:

[p406] Plastic (Class 1/2) check:

[p408] The Class 2 limit is 456ε/(13α − 1) = 32.8, which is less than 47.95. So the web is not Class 2.

[p409] Elastic (Class 3) check, with stresses at the web ends (±c/2 = ±203.8 mm):

[p414] → Web Class 3 (marginally).

[p415] The cross-section is therefore Class 3 for the stated combination. The elastic modulus Wel,y and the gross area A apply.

[p416] Interpretation note: under compression alone, the web would be Class 4 (c/tw = 48.0 > 42ε = 34.2). This is covered by a sensitivity check at the end.

[p417] 2.3 Partial factors

[p418] γM0 = 1.0 and γM1 = 1.0 (BS EN 1993-1-1 6.1(1), UK NA).

[p419] 2.4 Cross-section resistance

[p420] Shear-buckling applicability: hw/tw = 428.0/8.5 = 50.4 ≤ 72ε/η = 58.6 (η = 1.0, UK NA), so no shear-buckling check is needed.

[p421] Shear (6.2.6):

[p424] Bending + shear + axial (6.2.8 / 6.2.9.2). At B, V = 46.0 kN < 0.5Vpl,Rd = 420 kN, so shear does not reduce the resistance. For a Class 3 section (Eq. 6.42):

[p427] 2.5 Member stability (6.3.3, Method 2)

[p428] Restraint model:

[p429] Major axis: pinned ends, Lcr,y = 6000 mm.

[p430] Minor axis: the secondary beam at B restrains lateral movement, so Lcr,z = 3000 mm.

[p431] LTB: B is restrained laterally and torsionally, giving two 3.0 m segments (A–B and B–C). Each carries 0 → 146.1 kNm (ψ ≈ 0), so C1 = 1.77 (SN003, k = kw = 1). The load is applied through the secondary-beam connection at the restraint point, so it is not destabilizing.

[p432] NRk = A fy = 3035.2 kN. λ1 = 76.41. Table 6.2 (rolled I, h/b = 2.39 > 1.2, tf ≤ 40 mm): y–y curve a (0.21), z–z curve b (0.34).

[p437] LTB (Class 3, so Wy = Wel,y). With My,Rk = 461.5 kNm:

[p441] With curve c (h/b > 2, UK NA), λ̄LT,0 = 0.4 and β = 0.75: ΦLT = 0.664 and χLT = 0.903.

[p444] Equivalent uniform moment factors (Table B.3):

[p445] Cmy (y–y, between the supports, which brace the y-direction): the end moments are zero, so αh = 0. The concentrated load dominates (138 of 146 kNm), so Cmy = 0.90 + 0.10αh = 0.90.

[p446] CmLT (segment A–B): Mh = 146.1 kNm at B, ψMh = 0 at A. Ms at mid-segment = 75.1 kNm, so αs = Ms/Mh = 0.514 and CmLT = 0.2 + 0.8αs = 0.611 (≥ 0.4).

[p447] Mz,Ed = 0, so the minor-axis bending terms vanish.

[p448] Interaction factors (Class 3; Table B.1 for kyy, Table B.2 for kzy):

[p454] Verification:

[p459] Sensitivity – conservative treatment with a Class 4 web. Here the web is taken as Class 4 for the axial term, using the effective area under uniform compression (EN 1993-1-5 4.4: kσ = 4, λ̄p = 1.038, ρ = 0.759):

[p460] Aeff = 7716 mm², so NRk = 2739 kN.

[p461] The web is fully effective in bending (λ̄p = 0.425 < 0.673), so Weff,y = Wel,y.

[p462] The section is doubly symmetric, so eN = 0.

[p463] The cross-section ratio becomes 0.718. The member checks give (6.61) = 0.736 and (6.62) = 0.903. Both remain below 1.0.

[p464] Conclusions

[p465] The section is Class 3 under the actual N + M (web c/tw = 48.0 ≤ 48.2).

[p466] Shear-buckling check is not required. Shear utilisation is 0.06, and shear does not interact with bending.

[p467] Cross-section N + M utilisation: 0.68.

[p468] Member: Nb,y,Rd = 2872 kN, Nb,z,Rd = 1903 kN, Mb,Rd = 462 kNm. Eq. (6.62) governs at 0.87 (Eq. (6.61) = 0.70). The conservative Class 4 axial treatment gives 0.90.

[p469] The 457 × 191 × 67 UKB in S355 is adequate for NEd = 1100 kN combined with the mid-span point load and UDL. Minor-axis buckling combined with bending is the governing mechanism.

[p470] C015 — Column in simple construction between levels 1 and 2, 203 × 203 × 46 UKC in S275 (ACC_26)

[p471] Adopted route.

[p472] Nominal moments per UK practice for simple construction (SCI P362 / NCCI SN048b-EN-GB): beam reactions act 100 mm from the column face. The nominal moment at a level is shared between the column lengths above and below in proportion to their stiffness I/L; it may be shared equally only if the stiffness ratio does not exceed 1.5.

[p473] Member check by the simplified interaction criterion of NCCI SN048b (derived from BS EN 1993-1-1 6.3.3 / Annex B), after confirming its conditions.

[p474] Resistances per BS EN 1993-1-1 + UK NA. Tabulated check with SCI P363 (Blue Book), S275.

[p475] 2.1 Design forces and moments

[p476] Axial force in the lower storey (level 1–2):

[p478] The column self weight is not given and is neglected; it is of the order of 3 kN.

[p479] Eccentric joint moments at level 2 (reactions 100 mm from the face):

[p480] Beam 2 bears on the flange (major axis): ey = h/2 + 100 = 101.6 + 100 = 201.6 mm, so My = 147 × 0.2016 = 29.64 kNm.

[p481] Beams 1 and 3 bear on opposite faces of the web (minor axis): ez = tw/2 + 100 = 3.6 + 100 = 103.6 mm. Only the net out-of-balance moment acts: Mz = (37 − 28) × 0.1036 = 0.932 kNm.

[p482] Distribution. The section is the same above and below level 2:

[p484] The ratio exceeds 1.5, so the moments are shared in proportion to stiffness. The lower storey takes

[p487] These moments act at level 2 and fall to zero at the nominally pinned base: linear diagrams with ψy = ψz = 0.

[p488] 2.2 Properties, resistance factors and classification

[p489] 203 × 203 × 46 UKC (SCI P363): h = 203.2, b = 203.6, tw = 7.2, tf = 11.0, r = 10.2, d = 160.8 mm; A = 58.7 cm², iy = 8.82 cm, iz = 5.13 cm, Wpl,y = 497 cm³, Wpl,z = 231 cm³, Iz = 1550 cm⁴, It = 22.2 cm⁴, Iw = 0.143 dm⁶.

[p490] S275 with tf = 11.0 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2, UK NA). γM0 = γM1 = 1.0 (UK NA). ε = 0.924.

[p491] Classification:

[p492] Flange: cf/tf = 88.0/11.0 = 8.00 ≤ 9ε = 8.32 → Class 1.

[p493] Web: cw/tw = 22.3 ≤ 33ε = 30.5 even in pure compression → Class 1.

[p494] The section is Class 1 under the applied compression and bending.

[p495] 2.3 Simplified criterion applicability (NCCI SN048b)

[p496] The criterion is applicable:

[p498] 2.4 Member resistances (Lcr = 5.0 m about both axes)

[p499] NRk = A fy = 1614.2 kN, λ1 = 86.81. Table 6.2 (h/b ≤ 1.2): y–y curve b, z–z curve c.

[p502] Nmin,b,Rd = min(Nb,y,Rd, Nb,z,Rd) = 762.4 kN. The torsional buckling resistance (lT = 5 m, Ncr,T = 2866 kN) is Nb,T,Rd ≈ 1119 kN, so it does not govern.

[p503] Major-axis buckling resistance moment. The moment is linear with ψ = 0, so C1 = 1.77 (NCCI SN003) and kc = 1/√C1 = 0.752 (UK NA).

[p506] With curve b, λ̄LT,0 = 0.4 and β = 0.75: χLT = 0.904 and f = 0.883, so χLT,mod = min(1.024, 1.0) = 1.00.

[p508] For information, the conservative value with C1 = 1.0 is Mb,Rd = 109.0 kNm.

[p509] Minor-axis bending resistance:

[p511] 2.5 Member interaction (simplified criterion)

[p514] With the conservative C1 = 1.0 value of Mb,Rd the result is 0.883, also ≤ 1.0 ✓.

[p515] 2.6 Tabulated resistance route (SCI P363, S275, 203 × 203 × 46 UKC, L = 5.0 m)

[p516] Tabulated values: Nb,y,Rd = 1310 kN; Nb,z,Rd = 762 kN; Nb,T,Rd = 1120 kN; Mb,Rd = 137 kNm (C1 = 1.77) or 109 kNm (C1 = 1.0); Mc,z,Rd = 63.5 kNm. Axial ratio: NEd/Nb,y,Rd = 0.45 ≤ 0.83 ✓.

[p518] Using Mb,Rd = 109 kNm (C1 = 1.0) gives 0.883 ✓.

[p519] Conclusions

[p520] Lower-storey actions: NEd = 589 kN, My,Ed = 11.11 kNm, Mz,Ed = 0.350 kNm (stiffness ratio 1.67 > 1.5, so a 0.375 share goes to the lower length).

[p521] The SN048b simplified criterion is applicable (Class 1, ψ = 0, NEd/Nb,y,Rd = 0.45 ≤ 0.83).

[p522] Interaction: 0.86 by calculation and 0.86 from tables.

[p523] The 203 × 203 × 46 UKC in S275 is adequate between levels 1 and 2. Minor-axis flexural buckling dominates the utilisation.

[p524] C017 — Partial-depth end plate (beam to column web): tying resistance (ACC_26)

[p525] Adopted route. SCI P358 (Joints in steel construction: simple joints to Eurocode 3) structural-integrity (tying) checks:

[p526] End plate in bending and bolts in tension by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3).

[p527] Beam web in tension.

[p528] Full-strength weld requirement, using the directional method of BS EN 1993-1-8 4.5.3.2.

[p529] Column web in bending, by the yield-line expression used in P358.

[p530] For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). For the full-strength weld criterion the normal ULS factors apply (γM0 = 1.0, γM2 = 1.25).

[p531] 2.1 Resistance table

[p532] The P358 resistance tables for partial-depth end plates give, for the standard detail (S275 beam, M20 8.8 bolts at 90 mm cross-centres, 150 × 10 mm S275 plate, 6 mm welds; four rows for a 406 × 178 × 74 UKB), the beam-side tying resistance. This is the lesser of:

[p533] the end plate/bolt T-stub resistance (Modes 1, 2 and 3), and

[p534] the tensile resistance of the beam web over the plate depth.

[p535] Two points about the table’s scope:

[p536] It assumes full-strength web welds. The weld requirement must be confirmed separately (2.4).

[p537] It does not cover the supporting member. The column web (2.5) must be checked separately.

[p538] The printed figure is not reproduced here. The same beam-side quantity is evaluated explicitly in 2.2–2.3 under the stated no-washer assumption, giving min(380, 1027) = 380 kN.

[p539] Geometry and materials:

[p540] End plate: 150 × 10 mm S275 (fy = 275, fu = 410 N/mm²), depth hp = 40 + 3 × 70 + 40 = 290 mm, top edge 50 mm below the top of the beam.

[p541] Bolts: 4 rows × 2 = 8 × M20 8.8 (fub = 800 N/mm², As = 245 mm², d0 = 22 mm), p1 = 70 mm, e1 = 40 mm, p3 = 90 mm.

[p542] Beam: 406 × 178 × 74 UKB S275, tw = 9.5 mm, fu = 410 N/mm².

[p543] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm, fu = 410 N/mm².

[p544] Tying force FEd = 175 kN.

[p545] 2.2 End plate and bolts – tying resistance (T-stub)

[p546] T-stub geometry (BS EN 1993-1-8 Figure 6.2; s = 6 mm weld leg):

[p550] No washers are assumed, so dw is the M20 nut/head width across points (32.95 mm) and ew = dw/4 = 8.24 mm.

[p551] Effective length (bolt group, patterns of BS EN 1993-1-8 Table 6.6 for the end rows, e1 = 40 mm, and the inner rows):

[p552] Non-circular: Σleff,nc = 2 × min(2m + 0.625e + 0.5p; e1 + 0.5p) + 2p = 2 × min(124.7; 75) + 2 × 70 = 290 mm (= hp).

[p553] Circular: Σleff,cp = 2 × min(πm + p; 2e1 + p) + 2 × 2p = 2 × min(181.4; 150) + 280 = 580 mm.

[p554] This gives Σleff,1 = min(Σcp, Σnc) = 290 mm and Σleff,2 = Σnc = 290 mm.

[p559] Punching shear of the 10 mm plate, with dm = (32.95 + 30)/2 = 31.5 mm: Bp,Rd,u = 0.6π dm tp fu/γMu = 221 kN > Ft,Rd,u, so bolt tension controls Mode 3.

[p560] Failure modes (BS EN 1993-1-8 Table 6.2, with fu and γMu as in P358):

[p569] 2.3 Supported beam web in tension

[p571] 2.4 Web welds – full-strength criterion

[p572] The weld pair carries the web force transversely. With the directional method (BS EN 1993-1-8 4.5.3.2, Eq. 4.1), a transverse fillet weld with σ⊥ = τ⊥ = F/(a√2) has resistance per unit length F = a fu/(√2 βw γM2). For S275, βw = 0.85 (Table 4.1). With a = s/√2 = 4.24 mm:

[p575] Full strength requires Fw,Rd ≥ tw fy/γM0, i.e. a ≥ 0.504tw = 4.79 mm (leg ≥ 6.8 mm). The 6 mm fillets (a = 4.24 mm) give 0.89 of the web resistance, so they are not full strength.

[p576] Their actual tying resistance over lw = hp − 2s = 278 mm is about 644 kN (γM2 = 1.25), well above 175 kN. The welds therefore resist the stated tying force, but they do not meet the full-strength recommendation of P358, which ensures failure occurs in the ductile plate/bolt components. To comply, 8 mm fillet welds (a = 5.7 mm ≥ 4.79 mm) should be specified.

[p577] 2.5 Supporting column web

[p578] The column web is loaded in bending through the bolt group. Yield-line resistance (P358 tying check for a supporting column web):

[p580] with:

[p587] Conclusions

[p588] The joint resists the 175 kN tying force. The governing component is end-plate bending (Mode 1, 380 kN, with the conservative no-washer value of ew). The beam-side resistance 380 kN is the quantity tabulated in P358.

[p589] The specified 6 mm web welds do not satisfy the full-strength criterion (they need a ≥ 4.8 mm). The detail should use 8 mm fillet welds for the tying design to rely on the ductile plate/bolt mechanism.

[p590] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)

[p591] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.

[p592] Data:

[p593] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.

[p594] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.

[p595] End plate: 150 × 10 mm S275, full depth (hp = beam depth = 412.8 mm assumed).

[p596] Bolts: 8 × M20 8.8 (4 rows × 2), p3 = 90 mm, p1 = 70 mm, top row 90 mm below the beam top.

[p597] Welds: 6 mm web fillets; 6 mm flange fillets (assumed).

[p598] 2.1 Resistance table and minimum supporting web thickness

[p599] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:

[p600] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and

[p601] the minimum thickness of the supporting web for which that resistance can be used.

[p602] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:

[p603] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);

[p604] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).

[p605] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.

[p606] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)

[p607] 2.3 Web welds – full-strength criterion

[p608] Two quantities matter: the fillet-weld throat (a = 6/√2 = 4.24 mm) and the weld design strength (S275, βw = 0.85, γM2 = 1.25). The comparison is per unit length of web.

[p609] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.

[p610] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.

[p611] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).

[p612] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.

[p613] 2.4 Supported beam web in shear

[p614] P358 shear area over the end-plate depth:

[p617] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).

[p618] 2.5 Bolt shear, bearing and bolt-group resistance

[p619] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):

[p621] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.

[p622] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.

[p623] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.

[p624] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.

[p625] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):

[p626] αb = 0.811, giving Fb,Rd = 183.5 kN.

[p627] Lowest row: αb = 1.0, giving 226.3 kN.

[p628] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.

[p629] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:

[p631] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.

[p632] 2.6 Supporting column web – local shear (gross and net)

[p633] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.

[p638] Conclusions

[p639] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.

[p640] Detailing complies.

[p641] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

[p642] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)

[p643] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:

[p644] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.

[p645] Beam web in tension.

[p646] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).

[p647] Column web by the P358 yield-line expression.

[p648] The beam-web weld check belongs to another example and is not repeated, as instructed.

[p649] Data:

[p650] Beam: 406 × 178 × 74 UKB S275 (tw = 9.5, tf = 16.0, b = 179.5, r = 10.2 mm; A = 94.5 cm²; fu = 410 N/mm²).

[p651] Column: 305 × 305 × 137 UKC S275 (tw = 13.8, d = 246.7 mm).

[p652] End plate: 150 × 10 mm S275, full depth.

[p653] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).

[p654] Welds: 6 mm fillets on the web and on both sides of each flange.

[p655] No washers (conservative).

[p656] 2.1 Resistance table and its scope

[p657] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:

[p658] end-plate bending with bolt tension (T-stub Modes 1–3), and

[p659] the beam web in tension.

[p660] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.

[p661] 2.2 Plate and bolts – T-stub modes

[p666] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.

[p667] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.

[p668] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.

[p669] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.

[p670] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.

[p671] This gives Σleff,1 = 389.3 mm and Σleff,2 = 389.3 mm.

[p680] 2.3 Supported beam web in tension

[p681] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:

[p683] 2.4 Flange welds for the tying force

[p684] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.

[p685] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):

[p688] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.

[p689] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.

[p690] 2.5 Supporting column web

[p691] The P358 yield-line resistance of the column web loaded through the bolt group is

[p693] where

[p699] Conclusions

[p700] The full-depth end-plate connection resists the 350 kN tying force.

[p701] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.

[p702] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

[p703] C022 — Fin plate (beam to column web): tying resistance, FEd = 175 kN (ACC_24)

[p704] Adopted route. SCI P358 structural-integrity (tying) checks for fin plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8), with yield-based terms on γM0 = 1.0. Component resistances:

[p705] Bolts and bearing: BS EN 1993-1-8 Table 3.4 (bearing horizontal, in the tying direction).

[p706] Net section: BS EN 1993-1-1 6.2.3.

[p707] Block tearing: BS EN 1993-1-8 3.10.2, with γMu in place of γM2.

[p708] Column web: the P358 yield-line expression.

[p709] 2.1 Connection details

[p710] Members: supported beam 406 × 178 × 74 UKB S275 (tw = 9.5 mm, h = 412.8 mm, fy = 275, fu = 410 N/mm²); supporting column 305 × 305 × 137 UKC S275 (tw = 13.8 mm, d = 246.7 mm, fu = 410 N/mm²).

[p711] Fin plate: 100 × 10 mm S275 (fy = 275, fu = 410 N/mm²), depth hp = 40 + 3 × 70 + 40 = 290 mm, top 50 mm below the top of the beam. It is welded to the column web with 8 mm fillets on both sides.

[p712] Bolts: 4 × M20 8.8 (d0 = 22 mm, As = 245 mm²) in a single vertical line. p1 = 70 mm; e1 = 40 mm (vertical, plate); e2,p = 50 mm (bolt line to the free edge of the plate); e2,b = 40 mm (bolt line to the beam end). The bolt line is 50 mm from the column face, which leaves a 10 mm gap.

[p713] Detailing (P358 recommendations / BS EN 1993-1-8 Table 3.3):

[p714] hp = 290 mm ≥ 0.6hb = 248 mm (nominal torsional restraint) ✓

[p715] tp = 10 mm ≤ 0.5d = 10 mm (ductility) ✓

[p716] e2,p = 50 mm and e2,b = 40 mm, both ≥ 2d = 40 mm (P358 horizontal end distances for tying ductility) ✓

[p717] e1 = 40 mm ≥ 1.2d0 = 26.4 mm ✓

[p718] p1 = 70 mm ≥ 2.2d0 = 48.4 mm ✓

[p719] fin-plate welds: leg 8 mm ≥ 0.8tp = 8 mm (full-strength weld for S275) ✓

[p720] 2.2 Fin plate and bolt group – tying resistance

[p721] Bolt shear (tying):

[p723] Bearing on the fin plate (horizontal). All bolts are end bolts in the load direction, at e2,p = 50 mm from the free edge, so αb = min(50/66; 800/410; 1.0) = 0.758. Perpendicular to the load: k1 = min(2.8e1/d0 − 1.7; 1.4p1/d0 − 1.7; 2.5) = min(3.39; 2.75; 2.5) = 2.50.

[p726] Net section of the plate:

[p729] Block tearing. The block lies between the bolt line and the free edge. The tension plane runs along the bolt line and the two shear planes run to the free edge.

[p734] 2.3 Supported beam web – tying

[p735] Bearing (horizontal). Here e2,b = 40 mm to the beam end, so αb = min(40/66; 800/410; 1.0) = 0.606. The web is continuous vertically, so k1 = min(1.4p1/d0 − 1.7; 2.5) = 2.50.

[p737] Net section of the web over the fin-plate depth:

[p739] Block tearing:

[p743] 2.4 Supporting column web and conclusion

[p744] The welded fin plate applies a line load to the column web. P358 yield-line resistance (no holes, so γ1 = 0):

[p747] Take β1 = tp/d = 10/246.7 = 0.041. This conservatively ignores the weld legs; using tp + 2s would give 412 kN. With η1 = hp/d = 290/246.7 = 1.176:

[p750] Conclusion. The tying resistances are:

[p751] fin plate and bolts: 428 kN (bolt shear governs);

[p752] beam web: 429 kN (bearing governs);

[p753] column web: 391 kN.

[p754] All exceed FEd = 175 kN, so the fin-plate connection is adequate for tying. The column web governs, at a utilisation of 0.45.

[p755] C024 — Fin plates to a CHS column: shear and tying (structural integrity), two beams (ACC_24)

[p756] Adopted route.

[p757] Fin-plate design procedure of SCI P358, checked separately for shear and for tying (tying force = end reaction, as stated).

[p758] Shear checks: bolt group under the eccentricity z (P358 group formulae, which follow BS EN 1993-1-8 Table 3.4 for bolts in shear and bearing), plus fin-plate shear. γM2 = 1.25 for bolts/bearing; γM2 = 1.1 for net plate shear (BS EN 1993-1-1 UK NA).

[p759] Tying checks: γMu = 1.1 with fu (UK NA to BS EN 1993-1-8).

[p760] CHS wall in shear: punching-shear (local shear) criterion.

[p761] CHS wall in tying: BS EN 1993-1-8 Table 7.2 resistance of a CHS to a longitudinal plate in tension (γM5 = 1.0, UK NA).

[p762] Data. Bolts M20 8.8 (d0 = 22 mm). Fin plates 10 mm S275 (fy = 275, fu = 410 N/mm²) with 8 mm fillet welds. Beams S275. CHS 244.5 × 12.5 in S355 (fy0 = 355, fu0 = 470 N/mm², BS EN 10210-1).

[p763] 2.1 Shear and bearing resistance of each supported-beam connection

[p764] Fv,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN per bolt. The P358 group formulae (eccentric shear) are:

[p767] Left connection (single line: α = 0, β = 6z/[n(n + 1)p1] = 6 × 50/(4 × 5 × 70) = 0.2143, βn = 0.857):

[p768] Bolt shear: VRd = 4 × 94.08/√(1 + 0.857²) = 286 kN.

[p769] Fin-plate bearing:

[p770] Vertical: αb = min(40/66; 70/66 − 0.25; …) = 0.606, k1 = 2.50, so Fb,ver = 99.4 kN.

[p771] Horizontal: αb = 50/66 = 0.758, k1 = 2.50, so Fb,hor = 124.2 kN.

[p772] Group: VRd,b = 328 kN.

[p773] Beam-web bearing:

[p774] Vertical: the web is continuous, αb = 0.811, k1 = 2.50, so Fb,ver = 126.3 kN.

[p775] Horizontal: αb = 40/66 = 0.606, so Fb,hor = 94.4 kN.

[p776] Group: VRd,b = 332 kN.

[p777] Fin-plate shear: gross hp tp fy/(1.27√3) = 363 kN; net = 435 kN.

[p778] Result: min = 286 kN (bolt shear under eccentricity governs) ≥ 200 kN (0.70) ✓.

[p779] Right connection (n = 10, I = n1p2²/2 + n1(n1² − 1)p1²/6 = 107000 mm²):

[p780] α = zp2/(2I) = 0.0224 and β = zp1(n1 − 1)/(2I) = 0.1047, so 1 + αn = 1.224 and βn = 1.047.

[p781] Bolt shear: VRd = 10 × 94.08/√(1.224² + 1.047²) = 584 kN.

[p782] Fin-plate bearing:

[p783] Vertical: k1 = min(2.8 × 50/22 − 1.7; 1.4 × 60/22 − 1.7; 2.5) = 2.118, so Fb,ver = 84.2 kN.

[p784] Horizontal: αb = min(50/66; 60/66 − 0.25) = 0.659, so Fb,hor = 108.1 kN.

[p785] Group: VRd,b = 572 kN.

[p786] Beam-web bearing: Fb,ver = 113.8 kN (k1 = 2.118); Fb,hor = 100.4 kN (αb = 0.606). Group: VRd,b = 667 kN.

[p787] Fin-plate shear: gross 450 kN; net 538 kN.

[p788] Result: min = 450 kN (fin-plate gross shear governs) ≥ 300 kN (0.67) ✓.

[p789] Note: z = 80 mm > tp/0.15 = 67 mm, so the right-hand plate is a long fin plate in P358 terms. Its lateral–torsional buckling check should also be made; that check is outside the shear/bearing scope listed here.

[p790] 2.2 Fin plates and bolt groups – structural integrity (tying)

[p791] Fv,Rd,u = 0.6 × 800 × 245/1.1 = 106.9 kN. For horizontal bearing, k1 = 2.5. The outer line has αb = e2/(3d0); the inner line has αb = p2/(3d0) − 0.25. Net section: 0.9Anet fu/γMu. Block: fu Ant/γMu + fy Anv/(√3γM0).

[p792] The left connection is governed by bolt shear and the right by the net section of the fin plate.

[p793] 2.3 Supported beam webs – structural integrity

[p794] 2.4 Supporting CHS wall

[p795] Shear (local/punching shear of the wall). The fin plate must not be able to tear the CHS wall out in shear before the plate yields:

[p798] The wall shear capacity along the two weld lines is 2hp t0 fy0/√3 = 1486 kN (left) and 1845 kN (right), far above 200 and 300 kN ✓.

[p799] Tying (radial pull of the longitudinal plate on the CHS wall) – BS EN 1993-1-8 Table 7.2:

[p801] Validity: d0/t0 = 19.6 ≤ 50 and η ≤ 4.

[p802] Here 5fy0t0² = 277.3 kN, and kp = 1 − 0.3np(1 + np) ≤ 1 for a compressed chord (np = σ0,Ed/fy0).

[p803] Interpretation. The column axial stress in the accidental (tying) situation is not given. The tying checks of the CHS wall are satisfied provided np ≤ 0.47 (governed by the right connection). This should be confirmed with the column force; with kp = 1 the utilisations are 0.56 (left) and 0.79 (right).

[p804] Conclusions

[p805] Shear: both connections are adequate. Left: 286 kN against 200 kN, governed by the bolt group under eccentricity. Right: 450 kN against 300 kN, governed by fin-plate gross shear.

[p806] Tying: the fin plates and bolts (left 428 kN, right 839 kN) and the beam webs (left 429 kN, right 847 kN) exceed the tying forces of 200 and 300 kN.

[p807] CHS wall: adequate in local shear (tp = 10 ≤ 19.7 mm). For tying, the CHS wall gives 360 / 379 kN (kp = 1). This is adequate provided the column compressive stress ratio in the accidental combination does not exceed about 0.47.

[p808] The connections are acceptable on that basis. The CHS-wall tying check is the most sensitive item.

[p809] C025 — Bearing-type column splice, 254 UKC 73 on 305 UKC 118 (S355), with division plate (ACC_24)

[p810] Adopted route.

[p811] SCI P358 procedure for bearing column splices: recommended detailing, then flange cover plates for any net tension, then minimum (robustness) requirements.

[p812] Resistances per BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture).

[p813] Minimum requirement for a bearing splice: BS EN 1993-1-8 6.2.7.1(14) — splice material must transmit 25 % of the maximum compressive force.

[p814] The horizontal shear (8 kN) is resisted by friction across the bearing surfaces, as stated; no shear check is made.

[p815] 2.1 Recommended detailing

[p816] Members. Upper column 254 × 254 × 73 UKC S355 (h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm; fy = 355, fu = 470 N/mm²). Lower column 305 × 305 × 118 UKC S355 (h = 314.5, b = 307.4, tw = 12.0, tf = 18.7 mm). Fittings S275 (12 mm: fy = 275; 25–30 mm: fy = 265; fu = 410 N/mm²). Bolts M20 8.8 (d0 = 22 mm).

[p817] The detailing is satisfactory.

[p818] 2.2 Flange cover plates – demand and resistance

[p819] Net tension in a flange. Only the favourable permanent compression NEd,G = 825 kN is used to offset the moment.

[p820] Lever arm between flange centroids of the upper column: z = h − tf = 239.9 mm.

[p822] The P358 form M/h − NEd,G/2 gives -353.5 kN.

[p823] No net tension develops. The cover plates carry no calculated tension and are designed for the minimum requirement in 2.3.

[p824] Relevant resistances (needed for 2.3):

[p825] Flange cover plate (250 × 12, S275) in tension:

[p828] Block tearing (BS EN 1993-1-8 3.10.2, two outer blocks): Ant = 936 mm², Anv = 4008 mm², giving fu Ant/γM2 + fy Anv/(√3γM0) = 943 kN. The central block gives 1140 kN.

[p829] Nt,Rd = min = 825 kN.

[p830] Flange bolt group (per flange, each side). Fv,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN.

[p831] Upper side, through the 30 mm pack: Fv,Rd,red = βp Fv,Rd = 0.720 × 94.08 = 67.7 kN.

[p832] Bearing on the cover plate: k1 = 2.50. End bolt: αb = 40/66 = 0.606, Fb = 119.3 kN. Inner bolt: αb = 1.00, Fb = 196.8 kN.

[p833] Bearing on the upper column flange (14.2 mm, fu = 470): end distance to the column end 50 mm, αb = 0.758, Fb = 202.2 kN.

[p834] Shear governs every bolt, so (BS EN 1993-1-8 3.7) the group resistance is:

[p835] upper side: 4 × 67.7 = 271.0 kN (governs);

[p836] lower side, no packs: 4 × 94.08 = 376.3 kN.

[p837] The joint is short (Lj = 160 mm < 15d), so βLf = 1.0.

[p838] 2.3 Minimum resistance and conclusion

[p839] BS EN 1993-1-8 6.2.7.1(14): the splice material must transmit at least 25 % of the maximum compressive force:

[p841] Conservatively, this force is carried by the two flange cover plates alone, ignoring the web cleats; on an area basis the flanges would carry 78%. That gives 220.9 kN per flange.

[p842] Bolts, upper side (governing): 220.9 ≤ 271.0 kN (0.82) ✓.

[p843] Cover plate in tension: 220.9 ≤ 825 kN (0.27) ✓.

[p844] Cover plate in compression across the splice: the free length between the bolt rows either side is 50 + 25 + 50 = 125 mm, with p/t = 10.4 > 9ε = 8.32, so a check is needed. With Lcr = 0.6 × 125 = 75 mm (BS EN 1993-1-8 Table 3.3 note), λ̄ = 0.249, curve c, χ = 0.975, so Nb,Rd = 804 kN ≥ 220.9 kN (0.27) ✓.

[p845] Conclusion.

[p846] The splice is a bearing splice with no net tension (FEd ≤ 0), so the axial load is carried by direct bearing through the division plate.

[p847] The flange cover plates and bolts satisfy the 25 % minimum-force requirement. The bolt group on the packed upper side governs, at a utilisation of 0.82.

[p848] The detailing complies, including the packs, the division plate and the web cleats. The splice is adequate.

[p849] C026 — Bearing-type column splice with net tension in the flange cover plates (ACC_24)

[p850] Adopted route.

[p851] SCI P358 procedure for bearing splices; splice details as in C025 (Example 1).

[p852] Net tension per flange from the moment, offset by the favourable permanent axial force only.

[p853] Cover-plate resistance per BS EN 1993-1-1 6.2.3 (γM0 = 1.0, γM2 = 1.1) and BS EN 1993-1-8 3.10.2. Bolt group per BS EN 1993-1-8 Table 3.4 and 3.6.1(12) packing (γM2 = 1.25).

[p854] 25 % minimum force per BS EN 1993-1-8 6.2.7.1(14).

[p855] Structural-integrity tying per BS EN 1991-1-7 Annex A (A.6, vertical ties; UK NA), with resistances on fu/γMu (γMu = 1.1).

[p856] Shear (60 kN) is resisted by friction across the bearing surfaces, as stated.

[p857] 2.1 Recommended detailing

[p858] The geometry, fittings and bolting are the same as in C025:

[p859] Members. Upper column 254 × 254 × 73 UKC S355 (h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm; fy = 355, fu = 470 N/mm²). Lower column 305 × 305 × 118 UKC S355 (h = 314.5, b = 307.4, tw = 12.0, tf = 18.7 mm). Fittings S275 (12 mm: fy = 275; 25–30 mm: fy = 265; fu = 410 N/mm²). Bolts M20 8.8 (d0 = 22 mm).

[p860] The detailing is satisfactory.

[p861] 2.2 Flange cover plates – tensile demand

[p864] Here z = h − tf = 239.9 mm is the lever arm between flange centroids. The P358 simplified form M/h − NEd,G/2 gives 52.9 kN. The larger value, 78.5 kN, is used. Net tension does develop, as the problem states.

[p865] 2.3 Flange cover-plate resistance

[p866] Flange cover plate (250 × 12, S275) in tension:

[p869] Block tearing (BS EN 1993-1-8 3.10.2, two outer blocks): Ant = 936 mm², Anv = 4008 mm², giving fu Ant/γM2 + fy Anv/(√3γM0) = 943 kN. The central block gives 1140 kN.

[p870] Nt,Rd = min = 825 kN.

[p872] 2.4 Bolt group (flange cover plates)

[p873] Flange bolt group (per flange, each side). Fv,Rd = 0.6 × 800 × 245/1.25 = 94.08 kN.

[p874] Upper side, through the 30 mm pack: Fv,Rd,red = βp Fv,Rd = 0.720 × 94.08 = 67.7 kN.

[p875] Bearing on the cover plate: k1 = 2.50. End bolt: αb = 40/66 = 0.606, Fb = 119.3 kN. Inner bolt: αb = 1.00, Fb = 196.8 kN.

[p876] Bearing on the upper column flange (14.2 mm, fu = 470): end distance to the column end 50 mm, αb = 0.758, Fb = 202.2 kN.

[p877] Shear governs every bolt, so (BS EN 1993-1-8 3.7) the group resistance is:

[p878] upper side: 4 × 67.7 = 271.0 kN (governs);

[p879] lower side, no packs: 4 × 94.08 = 376.3 kN.

[p880] The joint is short (Lj = 160 mm < 15d), so βLf = 1.0.

[p881] In tension the end distances act in the direction of load, which is why the 40 mm plate end and the 50 mm column-end distances were used above.

[p883] 2.5 Minimum resistance

[p884] 25 % of the maximum compression: 0.25 × 1630 = 407.5 kN, taken by the two flange cover plates (conservative), i.e. 203.8 kN per flange.

[p885] Bolt group: 203.8 ≤ 271.0 kN (0.75) ✓.

[p886] Cover plate in compression across the splice (Lcr = 0.6 × 125 mm, χ = 0.975): Nb,Rd = 804 kN (0.25) ✓.

[p887] Cover plate in tension: 825 kN ✓.

[p888] 2.6 Tying resistance (structural integrity)

[p889] For a building in Consequence Class 2b (BS EN 1991-1-7 Annex A, A.6, with the UK NA and Building Regulations guidance), each column splice must resist an accidental tensile force. That force equals the largest design vertical (permanent + variable) reaction applied to the column at any one floor level between this splice and the next splice down. It is not combined with the other actions.

[p890] Splice tying resistance (fu basis, γMu = 1.1; flange cover plates only, web cleats ignored):

[p891] Bolts per flange, upper (packed) side: 4 × βp × 0.6 × 800 × 245/1.1 = 4 × 0.720 × 106.9 = 308 kN.

[p892] This is less than the cover-plate resistance (825 kN).

[p893] The splice tying resistance is therefore ≈ 2 × 308 = 616 kN.

[p894] Additional information needed to complete the check:

[p895] The consequence class of the building, i.e. whether vertical tying is required.

[p896] The largest design vertical reaction (permanent + variable, accidental-design combination) applied to this column at a single floor level below the splice and above the next splice.

[p897] The tying requirement is satisfied if that reaction does not exceed about 616 kN.

[p898] Conclusions

[p899] Net flange tension FEd = 78.5 kN (conservative lever arm).

[p900] Cover plate resistance 825 kN (0.10).

[p901] Bolt group on the packed upper side 271.0 kN (0.29).

[p902] 25 % minimum-force requirement: satisfied (0.75).

[p903] The bearing splice is adequate for the stated forces.

[p904] Vertical tying can be confirmed once the storey reaction is known: the splice provides ≈ 616 kN.

[p905] C027 — Non-bearing column splice with flange and web cover plates, M24 bolts (ACC_26)

[p906] Adopted route. SCI P358 procedure for non-bearing column splices. Every force passes through the splice material across the 10 mm gap.

[p907] Axial force is shared between flanges and web in proportion to their areas in the upper (smaller) column.

[p908] The moment is carried by the flange cover plates.

[p909] Shear is carried by the web cover plates.

[p910] Resistances per BS EN 1993-1-8 + UK NA: Table 3.4 bolts (γM2 = 1.25), 3.6.1(12) packing, 3.8 long joints, and Table 3.3 note on plate buckling between fasteners. Plates per BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1).

[p911] Minimum design forces per BS EN 1993-1-8 6.2.7.1(13) (members not prepared for bearing):

[p912] a moment equal to 25 % of the moment capacity of the weaker section about both axes;

[p913] a shear equal to 2.5 % of its normal-force capacity, in both directions.

[p914] Tying uses fu with γMu = 1.1. Ordinary bolts in Category A (slip acceptable), as stated.

[p915] Data.

[p916] Weaker (upper) column: 254 × 254 × 73 UKC S355 (h = 254.1, b = 254.6, tw = 8.6, tf = 14.2 mm, A = 93.1 cm², Wpl,y = 992 cm³, Wpl,z = 465 cm³, fy = 355, fu = 470 N/mm²).

[p917] Fittings S275 (fy = 275, fu = 410 N/mm²).

[p918] Bolts M24 8.8 (d0 = 26 mm, As = 353 mm²).

[p919] Design actions: NEd,G = 825 kN, NEd = 942 kN, My,Ed = 15 kNm, VEd = 8 kN; floor load below the splice NEd,u = 400 kN.

[p920] 2.1 Detailing – bolt diameter relative to packing

[p921] The flange packs on the upper column are 30 mm thick, with one 30 mm pack in each flange grip. BS EN 1993-1-8 3.6.1(12) requires a shear-resistance reduction when the packing exceeds d/3 = 8.0 mm:

[p923] The 30 mm packs exceed d/3 for M24 bolts, so the reduced bolt shear resistance applies on the upper-column side. The larger M24 bolt diameter limits this penalty (for M20 it would be 0.72). The 2 mm web packs are below d/3, so the web bolts are unaffected.

[p924] Spacings comply with BS EN 1993-1-8 Table 3.3:

[p925] Flanges: e1 = 50, p1 = 80, e2 = 50, p2 = 150 mm.

[p926] Webs: e1 = 40 mm, p1 = 80 mm, e2 = 35 mm, p2 = 80 mm.

[p927] Limits: ≥ 1.2d0 = 31.2 mm, ≥ 2.2d0 = 57.2 mm and ≥ 2.4d0 = 62.4 mm (all met).

[p928] 2.2 Flange cover plates and bolts

[p929] Force per flange. Af = 254.6 × 14.2 = 3615 mm², so Af/A = 0.3883. The lever arm is z = h − tf = 239.9 mm.

[p932] Net force sign. With the permanent load only: 320.4 − 62.5 = 257.8 kN > 0. Both flanges remain in compression; there is no net tension.

[p933] Cover plate (250 × 12) in compression. Nc,Rd = 250 × 12 × 275 = 825 kN. The free length across the gap between the nearest bolt rows is 50 + 10 + 50 = 110 mm, and p/t = 9.17 > 9ε = 8.32. Local buckling must therefore be checked, with Lcr = 0.6 × 110 = 66 mm (Table 3.3 note):

[p937] Flange bolts (single shear):

[p938] Shear: Fv,Rd = 0.6 × 800 × 353/1.25 = 135.6 kN. On the packed upper side, βpFv,Rd = 103.8 kN.

[p939] Long joint: Lj = 3 × 80 = 240 mm < 15d = 360 mm, so βLf = 1.0.

[p940] Bearing on the cover plate (k1 = 2.50): Fb = 183.2 kN (inner, αb = 0.776); 151.4 kN at a 50 mm end (αb = 0.641).

[p941] Bearing on the 14.2 mm flange: Fb = 248.5 kN (inner) and 205.4 kN (50 mm end).

[p942] Shear governs, so the group resistances are:

[p943] upper side: 8 × 103.8 = 831 kN ≥ 428.3 kN (0.52) ✓;

[p944] lower side: 8 × 135.6 = 1084 kN.

[p945] 2.3 Web cover plates and double-shear web bolts

[p946] Web force: Fw,Ed = NEd(A − 2Af)/A = 942 × 0.2233 = 210.4 kN (compression), plus VEd = 8 kN.

[p947] Web cover plates (2 × 150 × 8): Nc,Rd = 660 kN. Buckling across the 110 mm gap (Lcr = 66 mm): λ̄ = 0.329, χ = 0.934, so Nb,Rd = 617 kN ≥ 210.4 kN (0.34) ✓.

[p948] Web bolts (4 per column, double shear): Fv,Rd = 2 × 135.6 = 271.1 kN per bolt.

[p949] Bearing on the upper column web (8.6 mm, fu = 470, k1 = 2.50): 150.5 kN (inner); 124.4 kN (50 mm end).

[p950] Bearing on the two cover plates (16 mm, k1 = 2.07): 202.2 / 133.7 kN.

[p951] Bearing governs. Group (sum of the governing bolt resistances, BS EN 1993-1-8 3.7) = 550 kN, against the resultant √(210.4² + 8²) = 210.5 kN (0.38) ✓.

[p952] 2.4 Major-axis minimum resistances (BS EN 1993-1-8 6.2.7.1(13))

[p953] Weaker section (S355, fy = 355 N/mm²):

[p954] Mc,y,Rd = 992 × 355 = 352.2 kNm, so the minimum moment is 25 % = 88.0 kNm.

[p955] Npl,Rd = 93.1 × 35.5 = 3305 kN, so the minimum shear is 2.5 % = 82.6 kN.

[p956] Bending (flange cover plates and bolts). The design moment is My = max(15; 88.0) = 88.0 kNm, giving 367.0 kN per flange.

[p957] Compression flange: 365.8 + 367.0 = 732.8 kN.

[p958] Cover plate: ≤ Nb,Rd = 817 kN (0.90) ✓.

[p959] Bolts: ≤ 831 kN (0.88) ✓.

[p960] Tension flange (with the permanent load only): 367.0 − 320.4 = 46.6 kN.

[p961] Cover-plate tension resistance = min(Npl = 825; 0.9Anet fu/γM2 = 797) = 797 kN ✓.

[p962] Bolts: in tension the 50 mm ends give Fb = 151.4 kN > βpFv, so the group stays at 831 kN ✓.

[p963] Shear 82.6 kN (in the web plane).

[p964] Web cover plates: 2 × 8 × 150 × 275/√3 = 381 kN (0.22) ✓.

[p965] Web bolts: the shear acts at the gap, 90 mm from the centroid of the bolt group, so M = 7.44 kNm with Σr² = 12800 mm². The corner bolt then carries:

[p966] vertical: 210.4/4 + 32.9·cos45° = 75.8 kN;

[p967] horizontal: 82.6/4 + 32.9·sin45° = 43.9 kN;

[p968] resultant 87.6 kN ≤ min Fb = 124.4 kN (0.70) ✓.

[p969] 2.5 Minor-axis minimum resistances

[p970] Minimum moment: 25 % × Mc,z,Rd = 0.25 × 465 × 355/10³ = 41.3 kNm. Minimum shear: 82.6 kN, perpendicular to the web.

[p971] Bending. Each flange cover plate carries Mz/2 = 20.63 kNm in its own plane, together with its axial force 428.3 kN.

[p972] Plate (Class 1 in in-plane bending, rectangular plastic interaction): Mpl = 12 × 250²/4 × 275 = 51.6 kNm; n = 0.519; MN = Mpl(1 − n²) = 37.7 kNm ≥ 20.63 kNm (0.55) ✓.

[p973] Bolt group (8 bolts per side, Σr² = 45000 + 64000 = 109000 mm²): the corner bolt carries 53.5 (axial) + 14.2 kN vertical and 22.7 kN horizontal, a resultant of 71.4 kN ≤ βpFv,Rd = 103.8 kN (0.69) ✓.

[p974] Shear 82.6 kN, shared by the two flange cover plates (41.3 kN each).

[p975] Plate shear: 476 kN (0.09) ✓.

[p976] Bolts, including the eccentricity of 170 mm (M = 7.02 kNm) and the axial share: resultant 59.8 kN ≤ 103.8 kN (0.58) ✓.

[p977] 2.6 Tying

[p978] The tying force is taken as the floor load below the splice, NEd,u = 400 kN (structural-integrity, accidental combination). It is resisted by the flange cover plates in tension.

[p979] Bolts per flange (packed side, γMu = 1.1): 8 × βp × 0.6 × 800 × 353/1.1 = 8 × 0.766 × 154.0 = 944 kN.

[p980] Cover plate: min(Npl; 0.9Anet fu/γMu) = 797 kN.

[p981] Per flange the resistance is 797 kN, so the two flanges give 1594 kN ≥ 400 kN (0.25) ✓.

[p982] Conclusions

[p983] With βp = 0.766, the M24 bolts are adequate despite the 30 mm packs.

[p984] Flange cover plates and bolts: utilisation 0.52 under the design forces (no net tension).

[p985] Web cover plates and bolts: utilisation 0.38.

[p986] Minimum resistances (6.2.7.1(13)) are satisfied about both axes. The governing case is the major-axis minimum moment, with the compression cover plate at 0.90 and the bolts at 0.88.

[p987] Tying resistance is 1594 kN against 400 kN.

[p988] The non-bearing splice is adequate.

[p989] C028 — Bolted end-plate splice of 200 × 100 × 8 RHS members in tension, NEd = 800 kN (ACC_24)

[p990] Adopted route. BS EN 1993-1-8 + UK NA.

[p991] Each pair of bolt lines along a long face of the RHS acts on an equivalent T-stub flange (the end plate), with the RHS wall as the T-stub web: 6.2.4, Table 6.2 Modes 1–3, effective lengths from Table 6.6 patterns.

[p992] Bolts: Table 3.4 (tension and punching; γM2 = 1.25).

[p993] Welds: directional method 4.5.3.2.

[p994] Detailing: Table 3.3.

[p995] The two end plates are identical and back to back, so the resistance of one plate with its bolts governs. γM0 = 1.0.

[p996] Data.

[p997] RHS 200 × 100 × 8 hot-finished S355: A = 44.8 cm², fy = 355 N/mm².

[p998] End plates 280 × 310 × 25 mm S275: t = 25 mm, so fy = 265 N/mm², fu = 410 N/mm².

[p999] Bolts 6 × M24 8.8 (d0 = 26 mm, As = 353 mm²), in two lines of three, one line outside each 200 mm face of the RHS.

[p1000] Geometry: e1 = 55 mm (RHS face to bolt line), e2 = 50 mm (bolt line to plate edge), e3 = 50 mm (row to top/bottom edge), p = 90 mm.

[p1001] Welds: 12 mm fillet all round.

[p1002] 2.1 Recommended detailing

[p1003] 2.2 Applicable end-plate failure modes

[p1004] T-stub geometry, with the weld leg s = 12 mm:

[p1007] Effective length per T-stub (3 rows; end rows at e3 = 50 mm from the free edges):

[p1008] Group, non-circular: 2 × min(2m + 0.625e + 0.5p; e3 + 0.5p) + p = 2 × min(167.1; 95) + 90 = 280 mm.

[p1009] Group, circular: 2 × min(πm + p; 2e3 + p) + 2p = 2 × min(232.6; 190) + 180 = 560 mm.

[p1010] Rows acting individually: 588 mm, which is larger.

[p1011] So Σleff,1 = 280 mm and Σleff,2 = 280 mm (both equal the plate height).

[p1012] Prying.

[p1013] Lb = grip 50 mm + 2 washers 8 mm + (head 15 + nut 21.5)/2 = 76 mm.

[p1014] Lb* = 8.8m³As nb/(Σleff,1 tp³) = 199 mm.

[p1015] Lb ≤ Lb*, so prying forces develop. All three T-stub modes apply:

[p1016] Mode 1: complete yielding of the plate.

[p1017] Mode 2: bolt failure with plate yielding.

[p1018] Mode 3: bolt failure.

[p1019] Mode 1 is evaluated by Method 1 (ew = 0), which is conservative.

[p1020] 2.3 Plate and bolt resistance (per T-stub, i.e. per RHS face)

[p1024] Punching: Bp,Rd = 0.6π dm tp fu/γM2 = 0.6π × 37.8 × 25 × 410/1.25 = 584 kN > Ft,Rd, so bolt tension governs.

[p1031] 2.4 Bolt group

[p1032] Without prying, the six bolts give ΣFt,Rd = 6 × 203.3 = 1220 kN, against 800 kN (0.66). The average bolt force is 133.3 kN.

[p1033] Including prying (T-stub Mode 2), the bolt group plus end plate resistance is 1126 kN ≥ 800 kN ✓. Each bolt therefore carries its share of the prying-amplified force within Ft,Rd.

[p1034] 2.5 Welds and conclusion

[p1035] The 12 mm fillet weld runs around the RHS. Corner radius ro = 1.5t = 12 mm, so the weld length is 2(200 + 100) − 8ro + 2πro = 579 mm. The throat is a = 12/√2 = 8.49 mm. The load is transverse to the weld; using the directional method with the S275 properties (fu = 410 N/mm², βw = 0.85, γM2 = 1.25):

[p1038] The RHS itself has Npl,Rd = A fy/γM0 = 1589 kN ≥ 800 kN. The weld is adequate for the design force but is not full strength relative to the RHS.

[p1039] Conclusion.

[p1040] The governing component is the end plate with bolts in Mode 2 (bolt failure with plate yielding): 1126 kN, utilisation 0.71.

[p1041] Welds: utilisation 0.60.

[p1042] Detailing complies.

[p1043] The RHS end-plate splice is adequate for the 800 kN tension.

[p1044] C029 — Circular bolted flange-plate splice of 273 × 6.3 CHS in tension, NEd = 750 kN (ACC_24)

[p1045] Adopted route. BS EN 1993-1-8 + UK NA provides the bolt and weld resistances, but it gives no specific model for circular flange plates. For those I use the established design model for bolted circular flange-plate joints in tension (Igarashi et al.), as adopted in CIDECT Design Guide 1 (hollow-section guidance used alongside EN 1993-1-8). It gives:

[p1046] the flange-plate resistance, from a yield-line model with prying; and

[p1047] the bolt force including the prying amplification.

[p1048] The resistances use fy of the plate with γM0 = 1.0, and Ft,Rd = 0.9fub As/γM2 (Table 3.4, γM2 = 1.25). Welds use the directional method (4.5.3.2).

[p1049] Data.

[p1050] CHS 273 × 6.3 S355: A = 52.8 cm².

[p1051] End plates: 20 mm S275, so fy = 265 and fu = 410 N/mm²; outside diameter 480 mm.

[p1052] Bolts: 8 × M24 8.8 (d0 = 26 mm, As = 353 mm²), equally spaced.

[p1053] e1 = 53.5 mm (CHS face to bolt centreline); e2 = 50 mm (bolt centreline to plate edge).

[p1054] Welds: 10 mm fillet.

[p1055] 2.1 Recommended detailing

[p1056] Bolt-circle radius r2 = d/2 + e1 = 136.5 + 53.5 = 190.0 mm. Plate radius 240 mm = r2 + e2 ✓ (difference 50 mm).

[p1057] Bolt spacing on the circle 2πr2/8 = 149.2 mm ≥ 2.2d0 = 57.2 mm and ≤ min(14tp; 200) = 200 mm ✓.

[p1058] Edge distance e2 = 50 mm ≥ 1.2d0 = 31.2 mm ✓.

[p1059] e1 = 53.5 mm leaves 22 mm between the 44 mm washer and the toe of the 10 mm weld, enough for tightening ✓. e1 ≈ e2, which suits the flange model.

[p1060] Bolts are evenly spaced (8 no.), so the load is shared uniformly.

[p1061] Materials: S275 plates with S355 tubes. The weld is designed on the S275 properties; the 8.8 bolts are preloadable but not required to be.

[p1062] 2.2 Plate resistance

[p1063] Model radii:

[p1064] r3 = (d − t)/2 = 133.35 mm (mid-wall of the tube);

[p1065] r2 = 190.0 mm (bolt circle);

[p1066] r1 = d/2 + 2e1 = 243.5 mm.

[p1071] The equivalent plate resistance is:

[p1074] 2.3 Plate-and-bolt resistance (prying)

[p1075] The bolt force including prying follows from the flange model. With ln(r1/r2) = 0.2481:

[p1077] Here Ft,Rd = 0.9 × 800 × 353/1.25 = 203.3 kN, and the prying amplification factor is 1.489.

[p1078] Punching of the 20 mm plate: Bp,Rd = 0.6π × 37.8 × 20 × 410/1.25 = 467 kN > Ft,Rd, so bolt tension governs.

[p1079] Some editions of the flange-plate guidance add a factor of 0.67 on Ft,Rd. With it, the 8 bolts would give 0.67 × 1092 = 732 kN, about 2 % below 750 kN. The partial factor γM2 is already in Ft,Rd here, so that factor is not applied. It is flagged as the governing sensitivity of this joint.

[p1080] 2.4 Bolt group

[p1083] Without prying, ΣFt,Rd = 1627 kN (0.46).

[p1084] 2.5 Welds and conclusion

[p1085] The 10 mm fillet weld runs around the CHS: Lw = π × 273 = 858 mm, a = 10/√2 = 7.07 mm. The load is transverse; using the directional method on S275 properties:

[p1087] The CHS itself has Npl,Rd = 1874 kN.

[p1088] Conclusion.

[p1089] Flange plates: 1031 kN, utilisation 0.73 (governs).

[p1090] Bolt group including prying: 1092 kN, utilisation 0.69.

[p1091] Welds: 1655 kN.

[p1092] The circular end-plate splice is adequate for 750 kN in tension. The flange plate is the critical component, with the bolt group close behind.

[p1093] C030 — Column base: 305 × 305 × 137 UKC on a 600 × 600 × 50 S275 base plate, NEd = 4300 kN (ACC_24)

[p1094] Adopted route. SCI P358 column-base procedure, which implements BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, effective bearing area and additional bearing width c) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p1095] Concentric compression only. The column end and the base plate are in direct bearing, so the welds carry only the horizontal shear (and position the column).

[p1096] α = 1.5 and βj = 2/3, as specified.

[p1097] The plate is S275 with tp = 50 mm (40 < t ≤ 63 mm), so fy = 255 N/mm² (BS EN 10025-2).

[p1098] 2.1 Concrete bearing strength and required bearing area

[p1101] These are BS EN 1993-1-8 6.2.5(7) and BS EN 1992-1-1 (6.63), with α = √(Ac1/Ac0) = 1.5 ≤ 3.

[p1103] 2.2 Effective bearing area

[p1104] Additional bearing width (BS EN 1993-1-8 Eq. 6.5):

[p1106] The column is 305 × 305 × 137 UKC (h = 320.5, b = 309.2, tw = 13.8, tf = 21.7 mm). Since 2c = 2×111.8 < h − 2tf = 277.1 mm, the two flange T-stubs do not overlap. The plan extent b + 2c = 532.8 mm and h + 2c = 544.1 mm both lie within the 600 mm plate.

[p1111] 2.3 Base-plate thickness

[p1112] The bearing width actually needed is the value of c at which Aeff(c) = Areq, still without flange overlap:

[p1115] 2.4 Welds and conclusion

[p1116] The column is in direct bearing on the plate, so the axial force does not pass through the welds. The welds resist the horizontal shear VEd = 100 kN, taken as parallel to the web.

[p1117] The 8 mm fillets along the central web region are 100 mm long on each side of the web, so Lw = 2 × 100 = 200 mm, with a = 8/√2 = 5.66 mm. The design shear strength uses the weaker parent (S275 base plate: fu = 410 N/mm², βw = 0.85; BS EN 1993-1-8 4.5.3.3):

[p1120] The nominal flange welds (8 mm) hold the column in position. Shear transfer from the plate to the concrete by friction (BS EN 1993-1-8 6.2.2(6)) is Ff,Rd = 0.2 × 4300 = 860 kN ≫ 100 kN. The M24 holding-down bolts are therefore not needed for shear and act only for location and erection.

[p1121] Conclusion.

[p1122] fjd = 17.0 N/mm² and Areq = 252941 mm².

[p1123] Aeff = 274102 mm², with c = 111.8 mm and no T-stub overlap.

[p1124] Required plate thickness 46.5 mm ≤ 50 mm.

[p1125] Shear welds: utilisation 0.40.

[p1126] The base is adequate for NEd = 4300 kN and VEd = 100 kN.

[p1127] C031 — Column base: 305 × 305 × 283 UKC on an 800 × 800 × 90 S275 base plate, NEd = 9000 kN (ACC_24)

[p1128] Adopted route. SCI P358 column-base procedure, which applies BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, additional bearing width c and effective bearing area) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p1129] Concentric compression only.

[p1130] Column end and base plate in direct bearing, so the welds carry only the horizontal shear and locate the column.

[p1131] α = 1.5 and βj = 2/3 are as specified, giving fjd = βj α fcd (BS EN 1993-1-8 6.2.5(7)).

[p1132] The plate is S275 with tp = 90 mm (80 < t ≤ 100 mm), so fy = 235 N/mm² (BS EN 10025-2).

[p1133] Column: 305 × 305 × 283 UKC, h = 365.3, b = 322.2, tw = 26.8, tf = 44.1 mm.

[p1134] 2.1 Concrete bearing strength and required bearing area

[p1138] 2.2 Effective bearing area

[p1140] Here 2c = 386.4 mm > h − 2tf = 277.1 mm. The bearing zones of the two flanges therefore overlap between the flanges, and the effective area is the full rectangle (b + 2c)(h + 2c). Its dimensions are 708.6 × 751.7 mm, within the 800 × 800 mm plate.

[p1143] 2.3 Base-plate thickness

[p1144] Required c, from (322.2 + 2c)(365.3 + 2c) = Areq (overlapping case): c_req = 192.1 mm.

[p1146] 2.4 Welds and conclusion

[p1147] Direct bearing means the axial force is not carried by the welds. VEd = 115 kN (taken as parallel to the web) is resisted by the 8 mm fillet welds over the 150 mm length along each side of the web: Lw = 2 × 150 = 300 mm, a = 5.66 mm.

[p1148] The design strength uses the S275 plate (BS EN 1993-1-8 4.5.3.3): fvw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm².

[p1150] Friction under the plate also gives 0.2NEd = 1800 kN (BS EN 1993-1-8 6.2.2(6)). The four M36 holding-down bolts are needed only for location and erection.

[p1151] Conclusion. The base is adequate:

[p1152] concrete bearing utilisation 0.994;

[p1153] required plate thickness 89.5 mm, against 90 mm provided (utilisation 0.994).

[p1154] Both are close to the limit, so the 800 × 800 × 90 plate is efficiently sized for 9000 kN.

[p1155] C032 — RHS column base: 200 × 100 × 10 RHS on a 400 × 300 × 20 S275 base plate, NEd = 900 kN (ACC_24)

[p1156] Adopted route. SCI P358 column-base procedure, which applies BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, additional bearing width c and effective bearing area) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p1157] Concentric compression only.

[p1158] Column end and base plate in direct bearing, so the welds carry only the horizontal shear and locate the column.

[p1159] α = 1.5 and βj = 2/3 are as specified, giving fjd = βj α fcd (BS EN 1993-1-8 6.2.5(7)).

[p1160] The plate is S275 with tp = 20 mm, so fy = 265 N/mm².

[p1161] Column: 200 × 100 × 10 hot-finished RHS S355. Its 200 mm side lies along the 400 mm plate dimension and its 100 mm side along the 300 mm dimension.

[p1162] 2.1 Concrete bearing strength and required bearing area

[p1166] 2.2 Effective bearing area

[p1168] The bearing strip of width c around the RHS walls extends c inside the tube as well. Inside, the remaining void would be (200 − 2 × 10 − 2c) × (100 − 2 × 10 − 2c) = 88.8 × (-11.2) mm. The second dimension is negative, so there is no void: the effective area is the full rectangle, which lies within the 400 × 300 mm plate.

[p1171] 2.3 Base-plate thickness

[p1172] Required c from (200 + 2c)(100 + 2c) = Areq gives c_req = 42.7 mm. This is ≥ (b − 2t)/2 = 40 mm, so there is still no void.

[p1174] 2.4 Welds and conclusion

[p1175] The column is in direct bearing, so the 6 mm fillet welds all round (a = 4.24 mm) carry only VEd = 100 kN.

[p1176] Conservatively, only the two welds parallel to the shear are counted. Each is the straight length of a 200 mm wall less its corner radii (ro = 1.5t = 15 mm), giving Lw = 2 × (200 − 2 × 15) = 340 mm.

[p1178] The weld all round (574 mm) would give 543 kN. Friction under the plate also gives 0.2NEd = 180 kN. The M20 holding-down bolts serve for location only.

[p1179] Conclusion. The RHS base is adequate:

[p1180] bearing utilisation 0.95;

[p1181] plate thickness 20 mm ≥ 18.7 mm required;

[p1182] shear welds utilisation 0.31.

[p1183] C033 — CHS column base: 273 × 10 CHS on a 400 × 400 × 20 S275 base plate, NEd = 1400 kN (ACC_24)

[p1184] Adopted route. SCI P358 column-base procedure, which applies BS EN 1993-1-8 6.2.5 (equivalent T-stub in compression, additional bearing width c and effective bearing area) and BS EN 1992-1-1 6.7 (concrete bearing), with the UK NAs (αcc = 0.85, γc = 1.5, γM0 = 1.0, γM2 = 1.25).

[p1185] Concentric compression only.

[p1186] Column end and base plate in direct bearing, so the welds carry only the horizontal shear and locate the column.

[p1187] α = 1.5 and βj = 2/3 are as specified, giving fjd = βj α fcd (BS EN 1993-1-8 6.2.5(7)).

[p1188] The plate is S275 with tp = 20 mm, so fy = 265 N/mm².

[p1189] Column: 273 × 10 CHS, d = 273 mm, t = 10 mm.

[p1190] 2.1 Concrete bearing strength and required bearing area

[p1193] 2.2 Effective bearing area

[p1195] The bearing zone is an annulus extending c either side of the tube wall:

[p1196] outer radius d/2 + c = 182.1 mm; its diameter 364.2 mm fits within the 400 mm plate;

[p1197] inner radius d/2 − t − c = 80.9 mm, which is > 0, so a central void remains.

[p1200] 2.3 Base-plate thickness

[p1201] Solve π[(136.5 + c)² − (126.5 − c)²] = Areq. This reduces to π(2630 + 526c) = Areq, so c_req = 44.84 mm.

[p1203] 2.4 Welds and conclusion

[p1204] The column is in direct bearing, so the 6 mm fillet weld all round (Lw = π × 273 = 858 mm, a = 4.24 mm) carries only VEd = 100 kN.

[p1206] Counting only the half of the weld most nearly parallel to the shear still gives 405 kN (0.25). Friction under the plate gives 0.2NEd = 280 kN.

[p1207] Conclusion. The CHS base is adequate:

[p1208] bearing utilisation 0.985;

[p1209] plate thickness 20 mm ≥ 19.67 mm required.

[p1210] Both checks are close to their limits.

[p1211] C035 — Column-web compression stiffeners for the end-plate joint of Example C.1 (ACC_26)

[p1212] Adopted route. SCI P398 (moment-resisting joints) with BS EN 1993-1-8 6.2.6.2 and UK NA, and BS EN 1993-1-5 Section 9 for stiffeners.

[p1213] The stiffened compression zone must balance the potential tension resistances of the upper three bolt rows, ΣFr = 988 kN.

[p1214] Resistances: crushing of the effective web plus net stiffener area; flexural buckling of the effective cruciform section (stiffeners plus a 15εtw web strip each side, BS EN 1993-1-5 9.1(2), curve c per 9.4(2)); stiffener outstand / torsional stability (9.2.1(8)).

[p1215] The connection is double-sided with equal, opposing compressions, so the web-panel shear is nil and the transformation parameter β = 0 (reduction factor ω = 1). The column axial stress is assumed not to reduce the web resistance (kwc = 1).

[p1216] 2.1 Properties and material

[p1217] Column: 254 × 254 × 107 UKC S275, h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7 mm.

[p1218] Beam: 533 × 210 × 92 UKB.

[p1219] Stiffeners (one pair): bsg = 110 mm, ts = 15 mm, corner snipe 15 mm, so the net width in contact with each flange is bsn = 95 mm.

[p1220] Material. S275. The column is taken at fy = 265 N/mm² (tf = 20.5 mm > 16 mm), and the stiffeners conservatively also at fy,s = 265 N/mm², as instructed. γM0 = γM1 = 1.0 (UK NA). ε = √(235/265) = 0.9417.

[p1221] Effective column-web length for crushing: beff,c,wc = 248 mm (given). Stiffener buckling length = clear depth between the column flanges, h − 2tf = 225.7 mm.

[p1222] 2.2 Stiffener stability

[p1223] Outstand slenderness: bsg/ts = 110/15 = 7.33 ≤ 9ε = 8.48 (Class 1 outstand, BS EN 1993-1-1 Table 5.2) ✓.

[p1224] Torsional buckling of a flat stiffener (BS EN 1993-1-5 9.2.1(8)): It/Ip ≈ (ts/bsg)² = 0.0186 ≥ 5.3fy/E = 0.00669 ✓.

[p1225] Flexural buckling of the effective cruciform. The section comprises the two stiffeners and a web strip of length 2 × 15εtw + ts = 376.6 mm.

[p1227] For buckling out of the plane of the web:

[p1230] Buckling can therefore be ignored (χ = 1.0):

[p1232] 2.3 Crushing and moment resistance

[p1233] Crushing resistance of the stiffened compression zone (effective web plus net stiffener area in bearing):

[p1236] Beam flange and web in compression: Fc,fb,Rd = Mc,Rd/(h − tf) = 649/0.5175 = 1254 kN ≥ 988 kN ✓ (Mc,Rd from the Blue Book, S275).

[p1237] Joint moment resistance. The compression zone can balance the full ΣFr = 988 kN, so no bolt-row resistance has to be reduced:

[p1240] 2.4 Welds

[p1241] Flange welds. The stiffeners are fitted for bearing against both column flanges. The compression passes from the beam flange through the column flange into the stiffener by direct contact (the net 95 mm width is already included in the crushing check). The 6 mm fillet welds to the flanges therefore only hold the stiffeners in position: nominal welds are sufficient ✓.

[p1242] Web welds. The connection is double-sided with equal, opposing compressions. Each stiffener simply carries the force across the column, from one flange to the other, so no net force has to be shed into the web. The 6 mm web fillets are therefore nominal; they tie the stiffeners to the web for the cruciform buckling action ✓.

[p1243] If the forces were unbalanced, the web welds (4 × 226 − snipes ≈ 783 mm of 6 mm fillet) could transfer about 740 kN, which would have to be checked against the out-of-balance force.

[p1244] Conclusions

[p1245] The 2 × 110 × 15 mm stiffeners are stable: Class 1 outstand, torsional criterion met, λ̄ = 0.06.

[p1246] The stiffened compression zone resists 1596 kN in crushing and 2152 kN in buckling, both ≥ 988 kN.

[p1247] All three bolt rows develop their potential resistances, giving Mj,Rd = 471 kNm.

[p1248] The 6 mm fillet welds are adequate as nominal welds for fitted, balanced stiffeners.

[p1249] C038 — Morris (diagonal) stiffeners to raise the column-web panel shear resistance, 686 × 254 × 125 UKB (ACC_26)

[p1250] Adopted route. SCI P398 approach for diagonal (Morris) stiffeners, with BS EN 1993-1-8 6.2.6.1 for web panel shear and UK NA.

[p1251] The diagonal stiffener pair adds the horizontal component of its axial resistance to the unstiffened web-panel shear resistance: ΔV = As fy,s cosθ/γM0.

[p1252] The stiffened panel must reach at least the total effective bolt-row tension, 1500 kN.

[p1253] Stiffener stability per BS EN 1993-1-5 9.2.1 and 9.4.

[p1254] Welds per BS EN 1993-1-8 4.5.3 (directional method for the full-strength criterion).

[p1255] γM0 = 1.0, γM2 = 1.25.

[p1256] 2.1 Properties and strengths

[p1257] Column: 686 × 254 × 125 UKB S275, h = 677.9, b = 253.0, tw = 11.7, tf = 16.2 mm.

[p1258] Unstiffened web-panel shear resistance Vwp,Rd = 1280 kN (given).

[p1259] Design panel shear VEd = 1344 kN; required stiffened resistance ≥ 1500 kN (to balance the bolt rows).

[p1260] Morris stiffeners: a pair, one each side of the web, each 100 × 10 mm S275, so fy,s = 275 N/mm² (t ≤ 16 mm). ε = 0.924.

[p1261] Inclination θ = 55° to the horizontal.

[p1262] At each end the corner cut leaves a net width of 75 mm bearing on and welded to the flange (Section A–A).

[p1263] Welds: 8 mm fillets to the flanges and the web.

[p1264] 2.2 Resistance balancing

[p1265] Additional shear resistance needed:

[p1267] The horizontal component of the stiffener force supplies this:

[p1270] The end section is critical, because it is the net 75 mm width that transfers the force to the flange:

[p1272] The gross 100 mm width would need only 6.97 mm. The 10 mm plates provided are adequate.

[p1273] Prescribed plates. As,net = 2 × 75 × 10 = 1500 mm², so ΔV = 1500 × 275 × 0.5736 = 236.6 kN.

[p1276] Stability of the prescribed plates.

[p1277] Outstand: 100/10 = 10 ≤ 14ε = 12.9 (Class 3 outstand). The plate can reach fy without local buckling ✓.

[p1278] Torsional stability: It/Ip ≈ (10/100)² = 0.010 ≥ 5.3fy/E = 0.0069 ✓.

[p1279] Strut buckling of the diagonal: the cruciform section (2 × 100 × 10 plus a 334 mm web strip) has A = 5913 mm² and i = 36.7 mm. The length between the flanges is 1125 mm, so λ̄ = 0.354. Curve c gives χ = 0.922, so Nb,Rd = 1499 kN ≫ gross stiffener resistance 550 kN ✓.

[p1280] 2.3 Welds

[p1281] Stiffener-to-flange welds (8 mm fillets on both faces, over the 75 mm net contact length). Each stiffener end must be able to deliver the force the plate can develop there: 75 × 10 × 275 = 206.2 kN. The force actually required is ΔV/(2cosθ) = 191.8 kN.

[p1282] The weld force acts perpendicular to the weld axis. With the directional method (BS EN 1993-1-8 4.5.3.2):

[p1284] The provided a = 8/√2 = 5.66 mm is greater, so the welds are full strength. This agrees with the SCI full-strength rule s ≥ 0.8tp = 8 mm for S275.

[p1286] The direction-independent simplified method (4.5.3.3) would give only 189 kN, slightly below the required 192 kN. The directional method is therefore the basis of this check.

[p1287] Stiffener-to-web welds. The Morris stiffener carries its force along its own axis between the corners of the web panel, where it is delivered through the flange welds. The 8 mm fillets along the web ensure the stiffeners and web act together, giving the cruciform buckling section and holding the stiffener in place, and they carry only small forces. Nominal 8 mm fillets on both sides are adequate ✓.

[p1288] Conclusions

[p1289] Required stiffener area: 1395 mm² for the pair, i.e. ts ≥ 9.3 mm on the 75 mm net end width. The 2 × 100 × 10 mm plates give a stiffened panel resistance of 1517 kN, at least 1500 kN.

[p1290] The design shear of 1344 kN is satisfied (0.89).

[p1291] The 8 mm flange welds are full strength for the 10 mm plates. The web welds are nominal.

[p1292] The Morris stiffener detail is adequate.

[p1293] C047 — Pin-ended column: 200 × 200 × 6.3 hot-finished SHS in S355, NEd = 920 kN (ACC_26)

[p1294] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p1295] Classification per Table 5.2, with c = b − 3t for hot-finished hollow sections (as in the Blue Book).

[p1296] Cross-section compression per 6.2.4.

[p1297] Flexural buckling per 6.3.1, using buckling curve a for hot-finished hollow sections in S355 (Table 6.2).

[p1298] Torsional and torsional–flexural buckling do not govern closed hollow sections. The tabulated route uses SCI P363 (Blue Book), hot-finished SHS, S355.

[p1299] 2.1 Properties and classification

[p1300] Section: 200 × 200 × 6.3 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 48.4 cm², I = 3010 cm⁴, i = 7.89 cm.

[p1301] Material: S355, t = 6.3 mm ≤ 16 mm, so fy = 355 N/mm² (BS EN 10210-1, UK NA). E = 210 000 N/mm². γM0 = γM1 = 1.0.

[p1302] ε = √(235/355) = 0.8136.

[p1303] Each wall is an internal compression part:

[p1305] This lies between 33ε = 26.85 and 38ε = 30.92, so the section is Class 2 in compression. The gross area is effective.

[p1306] 2.2 Cross-section compression (Eq. 6.10)

[p1308] 2.3 Flexural buckling

[p1309] Buckling model. Pin-ended about both axes, with no intermediate restraint and equal properties about both axes, so Lcr = 6.0 m. λ1 = 93.9ε = 76.41.

[p1311] Curve a (α = 0.21; Table 6.2, hot-finished, S355):

[p1314] 2.4 Tabulated resistance route (SCI P363, hot-finished SHS, S355, 200 × 200 × 6.3)

[p1315] Nc,Rd = 1720 kN ≥ 920 kN (0.53) ✓.

[p1316] Nb,Rd at a buckling length of 6.0 m = 1150 kN ≥ 920 kN (0.80) ✓.

[p1317] Conclusion

[p1318] The 200 × 200 × 6.3 hot-finished SHS in S355 is adequate for NEd = 920 kN. Flexural buckling over 6 m governs, with Nb,Rd = 1149 kN (utilisation 0.80). The tabulated values confirm the result.

[p1319] C048 — Fully restrained beam: 250 × 150 × 16 hot-finished RHS in S355 (ACC_26)

[p1320] Adopted route.

[p1321] Actions per BS EN 1990 + UK NA (6.10a/6.10b).

[p1322] Resistances per BS EN 1993-1-1 + UK NA: 6.2.5 bending, 6.2.6 shear with Av = Ah/(b + h) for RHS loaded parallel to the depth, 6.2.8 interaction.

[p1323] Shear-buckling applicability per 6.2.6(6) / BS EN 1993-1-5 5.1 (η = 1.0, UK NA).

[p1324] Transverse forces per BS EN 1993-1-5 Section 6, applied to each of the two webs.

[p1325] SLS deflection limit L/360 (variable actions only).

[p1326] Tabulated route: SCI P363 (Blue Book) hot-finished RHS data. These include the end-bearing coefficients, which assume a welded sealing plate.

[p1327] Full lateral restraint, so LTB does not arise.

[p1328] 2.1 Actions and effects

[p1329] ψ0 = 0.7 (not storage). q1 and Q2 act together as one leading variable action.

[p1330] 6.10b governs. With L = 5.0 m:

[p1335] 2.2 Properties and classification (major-axis bending)

[p1336] Section: 250 × 150 × 16 hot-finished RHS (SCI P363): A = 115 cm², Iy = 8880 cm⁴, Wel,y = 710 cm³, Wpl,y = 906 cm³.

[p1337] Material: S355, t = 16 mm ≤ 16 mm, so fy = 355 N/mm². γM0 = γM1 = 1.0. ε = 0.8136.

[p1338] Compression flange: c/t = (b − 3t)/t = 102/16 = 6.38 ≤ 33ε = 26.8 → Class 1.

[p1339] Web in bending: c/t = (h − 3t)/t = 202/16 = 12.62 ≤ 72ε = 58.6 → Class 1.

[p1340] The section is Class 1.

[p1341] 2.3 Cross-sectional resistance

[p1342] Shear buckling: hw/t = (h − 2t)/t = 218/16 = 13.6 ≤ 72ε/η = 58.6. No check needed.

[p1343] Shear (6.2.6(3)(f)):

[p1346] Bending:

[p1348] Interaction. At mid-span V = 62.5 kN < 0.5Vpl,Rd = 737 kN, so there is no reduction (6.2.8(2)).

[p1349] 2.4 Transverse forces – end bearing and web buckling

[p1350] The end reaction 83.1 kN is applied through a 75 mm stiff bearing. Sealing plates are welded to the RHS ends, so the webs are held in line at the end and the end acts as a closed box. Each web is treated as loaded through one flange next to the end: type (c), c = 0 (BS EN 1993-1-5 Figure 6.1). Per web: hw = 218 mm, tw = tf = 16 mm, and bf = b/2 = 75 mm (the flange is shared by the two webs).

[p1356] The web is stocky, so bearing (crushing) governs and there is no buckling reduction.

[p1359] 2.5 Serviceability

[p1360] Deflection under the variable actions only (q1 = 3 kN/m, Q2 = 50 kN); the permanent actions precede the brittle finishes:

[p1362] 2.6 Tabulated resistance route (SCI P363, hot-finished RHS, S355, 250 × 150 × 16)

[p1363] Conclusions

[p1364] MEd = 182.0 kNm (utilisation 0.57).

[p1365] VEd = 83.1 kN (utilisation 0.056): no shear buckling, no interaction.

[p1366] End bearing/buckling: 1246 kN by calculation, 1219/1562 kN tabulated.

[p1367] Deflection: 8.3 mm ≤ 13.9 mm.

[p1368] The 250 × 150 × 16 RHS in S355 is adequate. Bending governs at about 57 %.

[p1369] C049 — Lateral–torsional buckling check of the 250 × 150 × 16 RHS beam without intermediate restraint (ACC_26)

[p1370] Adopted route. BS EN 1993-1-1 + UK NA:

[p1371] LTB slenderness per 6.3.2.2(1), λ̄LT = √(Wy fy/Mcr).

[p1372] Mcr for a closed section with the warping term neglected (Iw ≈ 0 for a hollow section). This is the SN003 expression with k = kw = 1: Mcr = C1 (π/L) √(E Iz G It).

[p1373] Criterion 6.3.2.2(4): LTB may be ignored if λ̄LT ≤ λ̄LT,0 or MEd/Mcr ≤ λ̄LT,0². The UK NA sets λ̄LT,0 = 0.4 for rolled and hot-finished hollow sections (6.3.2.3).

[p1374] Tabulated check: the SCI P363 limiting length Lc.

[p1375] Only LTB is assessed; the cross-section and transverse-force checks are as in C048.

[p1376] 2.1 Properties and bending demand

[p1377] Section: 250 × 150 × 16 hot-finished RHS S355, 250 mm depth vertical (SCI P363): Iz = 3870 cm⁴, IT = 8870 cm⁴, Wpl,y = 906 cm³. Class 1, fy = 355 N/mm².

[p1378] Bending resistance: Mc,Rd = Wpl,y fy = 321.6 kNm.

[p1379] Loading as in C048 (6.10b governs): F1,d = 8.25 kN/m, F2,d = 125 kN at mid-span. This gives MEd = 8.25 × 5²/8 + 125 × 5/4 = 182.0 kNm.

[p1380] Simply supported, unrestrained between the supports, k = kw = 1.0, L = 5.0 m. The supports are taken to prevent lateral displacement and twist (fork supports), consistent with k = kw = 1.0.

[p1381] 2.2 Lateral–torsional buckling

[p1382] C1 is conservatively taken as 1.0. The actual diagram is dominated by the central point load, giving C1 ≈ 1.3, which would only increase Mcr.

[p1387] If the loads are applied on the top face, they are destabilising. With the general SN003 expression, still taking C1 = 1.0 but adding C2 = 0.63 (central point load) and zg = h/2 = 125 mm, Mcr only falls to about 4555 kNm, giving λ̄LT = 0.266. The conclusion is insensitive to load height.

[p1388] Both conditions of 6.3.2.2(4) are met, so LTB effects may be neglected. The beam can be designed on its cross-section resistance alone: Mb,Rd = Mc,Rd = 322 kNm ≥ 182 kNm.

[p1389] 2.3 Tabulated limiting length

[p1390] SCI P363 (hot-finished RHS, S355) gives a limiting length Lc = 11.9 m for 250 × 150 × 16, based on C1 = 1.0. For other C1 values, Lc is multiplied by C1. Lengths up to Lc need no LTB check.

[p1391] L = 5.0 m < Lc = 11.9 m, so LTB need not be considered, even with the conservative C1 = 1.0 ✓.

[p1392] Conclusion

[p1393] This RHS has a high torsional stiffness, so λ̄LT = 0.26 (≤ 0.4) and MEd/Mcr = 0.038.

[p1394] LTB effects may be neglected for the unrestrained 5 m span.

[p1395] This agrees with the tabulated limiting length (5.0 m < 11.9 m).

[p1396] The beam’s resistance is the cross-section resistance verified in C048.

[p1397] C050 — Hot-finished 150 × 150 × 6.3 SHS in S355 under axial compression and biaxial bending (ACC_24)

[p1398] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p1399] Classification per Table 5.2 (c = b − 3t for hot-finished hollow sections).

[p1400] Cross-section resistance per 6.2.4, 6.2.5 and 6.2.9.1, with the RHS expressions (6.39)/(6.40) for MN,Rd and the biaxial criterion (6.41).

[p1401] Member resistance per 6.3.1 (flexural buckling, curve a for hot-finished hollow sections, Table 6.2) and 6.3.3, Eqs. (6.61)/(6.62).

[p1402] Interaction factors by Method 2 (Annex B), Table B.1, for a member not susceptible to torsional deformation (closed hollow section), with Cm from Table B.3. 6.3.3(5) allows Annex A or B and the UK NA does not restrict the choice.

[p1403] A closed square section is not susceptible to lateral–torsional buckling, so χLT = 1.0.

[p1404] 2.1 Design actions

[p1405] NEd = 600 kN (compression), constant over the 3.5 m length.

[p1406] My,Ed = 20 kNm and Mz,Ed = 5 kNm, each varying linearly from zero at one end to its maximum at the other (ψy = ψz = 0).

[p1407] The figure does not tie the two maxima to particular ends, so they are conservatively taken to occur at the same end. The cross-section check is made there.

[p1408] The associated shears are small: Vz,Ed = 20/3.5 = 5.71 kN and Vy,Ed = 5/3.5 = 1.43 kN.

[p1409] 2.2 Section and material properties

[p1410] Section: 150 × 150 × 6.3 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 35.8 cm², I = 1220 cm⁴, i = 5.85 cm, Wel = 163 cm³, Wpl = 192 cm³.

[p1411] Material: S355 to BS EN 10210-1, t = 6.3 mm ≤ 16 mm, so fy = 355 N/mm². E = 210 000 N/mm².

[p1412] ε = √(235/fy) = 0.8136; λ1 = 93.9ε = 76.41.

[p1413] 2.3 Cross-section classification

[p1414] Every wall is an internal part. The most onerous case is pure compression (all walls compressed):

[p1416] The section is Class 1 under any combination of compression and bending, so plastic resistances apply.

[p1417] 2.4 Partial factors

[p1418] UK NA to BS EN 1993-1-1: γM0 = 1.00 (cross-section) and γM1 = 1.00 (member buckling).

[p1419] 2.5 Cross-section resistance

[p1420] Axial and bending resistances:

[p1423] Shear. Av = Ah/(b + h) = 1790 mm², so Vpl,Rd = 1790 × 355/√3 = 367 kN. Both shears are far below 0.5Vpl,Rd, so there is no reduction for shear (6.2.10). hw/t = 21.8 ≤ 72ε = 58.6, so shear buckling does not arise.

[p1424] Reduced plastic moments (6.2.9.1(5), RHS of uniform thickness):

[p1429] Biaxial criterion (6.41). For RHS, α = β = 1.66/(1 − 1.13n²) ≤ 6:

[p1433] (The conservative linear sum gives the same conclusion: n + My/Mpl + Mz/Mpl = 0.839 ≤ 1.0.)

[p1434] 2.6 Member stability

[p1435] Flexural buckling (Lcr,y = Lcr,z = 3500 mm; the section is the same about both axes):

[p1437] Curve a (α = 0.21):

[p1440] (SCI P363 tabulates 1020 kN for this section at 3.5 m.)

[p1441] Lateral–torsional buckling. The closed square hollow section is not susceptible to LTB, so χLT = 1.0 and My,Rk/γM1 = 68.16 kNm.

[p1442] Equivalent uniform moment factors (Table B.3, linear diagrams, ψ = 0): Cmy = Cmz = 0.6 + 0.4 × 0 = 0.6 (≥ 0.4).

[p1443] Interaction factors (Table B.1, Class 1, RHS sections). NEd/(χNRk/γM1) = 600/1023.4 = 0.5863:

[p1446] The upper limit is 0.6[1 + 0.8 × 0.5863] = 0.6 × 1.4690, which does not govern.

[p1447] kzz = Cmz[1 + (λ̄z − 0.2)NEd/(χz NRk/γM1)] = 0.8051. For RHS sections the kzz expression has the same form as kyy.

[p1448] kyz = 0.6kzz = 0.4830; kzy = 0.6kyy = 0.4830.

[p1449] Eq. (6.61):

[p1453] Eq. (6.62):

[p1457] Conclusion

[p1458] The 150 × 150 × 6.3 hot-finished SHS in S355 (Class 1) is adequate:

[p1459] Cross-section, biaxial criterion: 0.16.

[p1460] Member stability, Eqs. (6.61)/(6.62): 0.86 and 0.79.

[p1461] Eq. (6.61) governs at a utilisation of about 0.86.

[p1462] C051 — Lattice-girder top chord: hot-finished 150 × 150 × 5 SHS in S355 (ACC_24)

[p1463] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p1464] Classification per Table 5.2 (c = b − 3t).

[p1465] Cross-section resistance per 6.2.4, 6.2.6 and 6.2.9.1(5) (RHS of uniform thickness).

[p1466] Shear-buckling applicability per 6.2.6(6), with η = 1.0 as instructed.

[p1467] Flexural buckling per 6.3.1 (curve a, hot-finished hollow section).

[p1468] Member interaction per 6.3.3, Eqs. (6.61)/(6.62), with Method 2 (Annex B), Table B.1 (closed section, not susceptible to torsional deformation) and Cmy from Table B.3.

[p1469] A square hollow section is not susceptible to LTB, so χLT = 1.0.

[p1470] The welded joints are outside the scope.

[p1471] 2.1 Design actions and internal forces

[p1472] The source-supplied ULS analysis results are used:

[p1473] NEd = 525 kN compression, constant between A and C.

[p1474] Bending in the plane of the girder (about y-y): +10.1 kNm at A, −10.1 kNm at B and +10.1 kNm at C. The maximum is MEd = 10.1 kNm, which occurs both at the nodes and at mid-panel.

[p1475] VEd = 11.2 kN either side of B.

[p1476] These are consistent with a chord continuous between A and C carrying FB,d = 22.4 kN at B: FL/8 = 22.4 × 3.6/8 = 10.08 kNm and F/2 = 11.2 kN. The bending is about one axis only (Mz,Ed = 0).

[p1477] 2.2 Section and material properties

[p1478] Section: 150 × 150 × 5 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 28.7 cm², I = 1000 cm⁴, i = 5.90 cm, Wel = 134 cm³, Wpl = 156 cm³.

[p1479] Material: S355, t = 5 mm ≤ 16 mm, so fy = 355 N/mm². E = 210 000 N/mm².

[p1480] ε = 0.8136; λ1 = 93.9ε = 76.41.

[p1481] 2.3 Cross-section classification

[p1482] Under NEd + My,Ed the compression flange is uniformly compressed:

[p1484] The webs are less onerously stressed (bending plus compression with the same c/t), so they are at worst Class 2. The cross-section is Class 2. Plastic resistances may be used; the plastic interaction factors (Table B.1, Class 1/2) apply.

[p1485] 2.4 Partial factors

[p1486] UK NA to BS EN 1993-1-1: γM0 = 1.00 and γM1 = 1.00.

[p1487] 2.5 Cross-section resistance

[p1488] Shear. hw/t = (h − 2t)/t = 140/5 = 28.0 ≤ 72ε/η = 58.6 (η = 1.0), so shear buckling need not be considered.

[p1491] VEd = 11.2 kN < 0.5Vpl,Rd = 147 kN, so no reduction is needed for shear (6.2.10(2)).

[p1492] Axial force and bending:

[p1498] The critical sections are A, B and C, which carry the full NEd, MEd and VEd together. All three components are satisfied, so the cross-section is adequate.

[p1499] 2.6 Member stability

[p1500] Flexural buckling (curve a, α = 0.21):

[p1501] Both resistances exceed NEd = 525 kN.

[p1502] Lateral–torsional buckling. The SHS is not susceptible to LTB, so χLT = 1.0.

[p1503] Equivalent uniform moment factor Cmy (Table B.3). It is taken from the moment diagram between the points braced against in-plane (z-direction) displacement, A and C:

[p1504] end moments Mh = +10.1 kNm at both ends, so ψ = 1;

[p1505] mid-span moment Ms = −10.1 kNm, from the concentrated load at B;

[p1506] αs = Ms/Mh = −1.0.

[p1507] For −1 ≤ αs < 0 and 0 ≤ ψ ≤ 1 with a concentrated load, Cmy = −0.8αs = 0.80 (≥ 0.4). The alternative row for |Ms| ≥ |Mh|, with αh = Mh/Ms = −1, gives 0.90 + 0.10αh = 0.80 as well. Cmy = 0.80.

[p1508] Interaction factors (Table B.1, Class 2, RHS). NEd/(χyNRk/γM1) = 525/811.5 = 0.6469:

[p1511] The upper limit 0.80[1 + 0.8 × 0.6469] = 0.80 × 1.5175 does not govern. Then kzy = 0.6kyy = 0.6659.

[p1512] Eq. (6.61):

[p1515] Eq. (6.62):

[p1518] Conclusion

[p1519] The 150 × 150 × 5 hot-finished SHS in S355 (Class 2) is adequate for the top chord:

[p1520] Shear: 0.04.

[p1521] Cross-section bending with axial force: 0.29.

[p1522] In-plane buckling interaction, Eq. (6.61): 0.85. This governs.

[p1523] Out-of-plane interaction, Eq. (6.62): 0.66.

[p1524] C052 — Column in simple construction between levels A and B: hot-finished 150 × 150 × 5 SHS in S355 (ACC_26)

[p1525] Adopted route.

[p1526] Nominal moments in simple construction, UK practice (SCI P362 / NCCI SN048b-EN-GB): each beam reaction acts 100 mm from the face of the column. The net moment at a floor level is divided between the column lengths above and below in proportion to their stiffness I/L. This is the stiffness-based distribution required by the brief.

[p1527] Member check by the simplified interaction criterion of NCCI SN048b, after confirming its conditions, including the axial-ratio condition. The criterion is derived from BS EN 1993-1-1 6.3.3 with Annex B.

[p1528] Resistances per BS EN 1993-1-1 + UK NA: 6.3.1 flexural buckling, curve a for hot-finished hollow sections. Closed sections are not susceptible to lateral–torsional buckling, so Mb,Rd = Mc,Rd.

[p1529] Tabulated route: SCI P363 (Blue Book), hot-finished SHS, S355.

[p1530] 2.1 Forces and moments

[p1531] Axial force in the lower storey A–B (just below B):

[p1533] The column self weight below B is not part of the brief and is neglected. For the 3.5 m length it is about 1.0 kN at ULS (< 0.3 % of NEd).

[p1534] Eccentric moments at B. The eccentricity is e = b/2 + 100 = 75 + 100 = 175 mm on every face of the square column.

[p1535] Beam 2 lies on the z–z line, so its reaction is eccentric along z and bends the column about y–y: My,B = F2,Ed × e = 130 × 0.175 = 22.75 kNm.

[p1536] Beams 1 and 3 lie on the y–y line on opposite faces. Only their out-of-balance reaction bends the column about z–z: Mz,B = (F1,Ed − F3,Ed) × e = (95 − 80) × 0.175 = 2.625 kNm.

[p1537] Stiffness-based distribution. The section is the same above and below B:

[p1541] The stiffness ratio is 1.17 ≤ 1.5, so an equal (50/50) division would also be permitted. Its effect is checked in 2.4.

[p1542] The moments act at B and fall to zero at the nominally pinned base A, so both diagrams are linear with ψy = ψz = 0.

[p1543] 2.2 Properties, classification and resistance factors

[p1544] Section: 150 × 150 × 5 hot-finished SHS (BS EN 10210-2 / SCI P363): A = 28.7 cm², i = 5.90 cm, Wel = 134 cm³, Wpl = 156 cm³.

[p1545] Material: S355 (BS EN 10210-1), t = 5 mm ≤ 16 mm, so fy = 355 N/mm².

[p1546] Resistance factors (UK NA to BS EN 1993-1-1): γM0 = γM1 = 1.0.

[p1547] ε = 0.8136; λ1 = 93.9ε = 76.41.

[p1548] Classification (Table 5.2, internal parts, c = b − 3t = 135 mm). Under compression, c/t = 27.0. This lies between 33ε = 26.85 and 38ε = 30.92, so the section is Class 2. Plastic moduli may be used and the gross area is effective.

[p1549] 2.3 Applicability of the simplified criterion (NCCI SN048b)

[p1551] The axial ratio limit comes from Annex B. For ψ = 0, Cmy = 0.6 (Table B.3). For a closed section (Table B.1, Class 1/2), kyy ≤ 0.6(1 + 0.8NEd/Nb,y,Rd). This is ≤ 1.0 when NEd/Nb,y,Rd ≤ 0.833. Here kyy = 0.6[1 + (λ̄ − 0.2) × 0.570] = 0.797.

[p1552] For a hollow section, kzz has the same form, so kzz ≤ 0.6 × 1.8 = 1.08. This is well below the factor 1.5 used in the criterion, and the cross factors are 0.6kyy and 0.6kzz. The criterion therefore bounds both Eq. (6.61) and Eq. (6.62).

[p1553] The criterion is applicable.

[p1554] 2.4 Member resistances and interaction

[p1555] Flexural buckling (Lcr = 3.5 m about both axes; curve a, α = 0.21):

[p1558] Bending resistances. There is no LTB for the SHS, so χLT = 1.0:

[p1560] Simplified interaction:

[p1563] With an equal division of the moments (My,Ed = 11.375 kNm, Mz,Ed = 1.3125 kNm), the criterion gives 0.811 ≤ 1.0, so the conclusion does not depend on the distribution rule.

[p1564] The cross-section at B is not critical: NEd/Npl,Rd + My,Ed/Mc,Rd + Mz,Ed/Mc,Rd = 0.673 (6.2.1(7)).

[p1565] 2.5 Tabulated resistance route (SCI P363, hot-finished SHS, S355, 150 × 150 × 5)

[p1566] Nb,Rd at a buckling length of 3.5 m = 824 kN. This is a tabulated length, so no interpolation is needed.

[p1567] Mc,Rd = 55.4 kNm (Class 2). This is also Mb,Rd and Mz,cb,Rd, because SHS are not susceptible to LTB.

[p1568] Axial ratio: 470/824 = 0.570 ≤ 0.83 ✓.

[p1571] Conclusions

[p1572] Lower-storey actions: NEd = 470 kN, My,Ed = 10.50 kNm, Mz,Ed = 1.212 kNm. The moments use the stiffness share 0.462 of the moments at B.

[p1573] The SN048b criterion is applicable (Class 2, ψ = 0, NEd/Nb,y,Rd = 0.57 ≤ 0.83).

[p1574] Interaction: 0.79 by calculation and 0.79 from the tabulated resistances.

[p1575] The 150 × 150 × 5 hot-finished SHS in S355 is adequate between A and B.

[p1576] C054 — Edge beam in torsion: 250 × 150 × 8 hot-finished RHS in S355 (ACC_26)

[p1577] Adopted route.

[p1578] ULS actions per BS EN 1990 + UK NA, using Expression (6.10b) as prescribed: permanent actions only, ξγG = 0.925 × 1.35 = 1.249, taken as 1.25 (UK NA Table NA.A1.2(B)).

[p1579] Cross-section resistances per BS EN 1993-1-1 + UK NA:

[p1580] bending: 6.2.5;

[p1581] shear: 6.2.6, with Av = Ah/(b + h) for an RHS loaded parallel to its depth;

[p1582] torsion: 6.2.7. For a closed section the St Venant torsion governs and warping is negligible (6.2.7(7)), so τt,Ed = TEd/Wt;

[p1583] shear with torsion: 6.2.7(9), Eq. (6.28) for structural hollow sections;

[p1584] bending with shear and torsion: 6.2.8.

[p1585] Shear-buckling applicability per 6.2.6(6) / BS EN 1993-1-5 5.1 (η = 1.0, UK NA).

[p1586] LTB per 6.3.2.2(4), with Mcr for a closed section (warping neglected).

[p1587] SLS twist by elastic St Venant theory.

[p1588] 2.1 Actions and effects

[p1589] The beam is simply supported over L = 6.0 m. The end connections prevent twist.

[p1590] Permanent loads (characteristic):

[p1591] brickwork g1 = 4.8 kN/m, applied 172 mm from the RHS centreline (on the projecting support at the bottom of the RHS);

[p1592] blockwork g2 = 3.0 kN/m, centred on the RHS;

[p1593] self weight g3 = 0.47 kN/m, centred.

[p1594] Total gk = 8.27 kN/m. For an RHS the shear centre coincides with the centroid, so only the brickwork produces torsion.

[p1595] ULS, Expression (6.10b):

[p1599] Torsion. The brickwork gives a distributed torque:

[p1601] With twist prevented at both ends, the torque is shared equally. It is a maximum at the supports and zero at mid-span:

[p1603] 2.2 Properties, classification and material strengths

[p1604] Section: 250 × 150 × 8 hot-finished RHS (BS EN 10210-2 / SCI P363), 250 mm deep: A = 60.8 cm², Iy = 5110 cm⁴, Iz = 2300 cm⁴, Wel,y = 409 cm³, Wpl,y = 501 cm³, IT = 5020 cm⁴, torsional modulus Wt = 506 cm³.

[p1605] Material: S355 to BS EN 10210-1. With t = 8 mm ≤ 16 mm, fy = 355 N/mm² and fu = 470 N/mm² (UK NA: values from the product standard).

[p1606] Partial factors: γM0 = γM1 = 1.0 (UK NA).

[p1607] ε = √(235/355) = 0.8136.

[p1608] Classification for major-axis bending (Table 5.2, internal parts, c = b − 3t or h − 3t):

[p1609] Compression flange: c/t = 126/8 = 15.75 ≤ 33ε = 26.85 → Class 1.

[p1610] Web in bending: c/t = 226/8 = 28.25 ≤ 72ε = 58.58 → Class 1.

[p1611] The section is Class 1.

[p1612] 2.3 Shear and torsion

[p1613] Shear-buckling applicability: hw/t = (250 − 2 × 8)/8 = 29.25 ≤ 72ε/η = 58.58. No shear-buckling check is needed.

[p1614] Shear resistance (6.2.6(3)):

[p1617] Torsion (6.2.7). For the closed section the St Venant shear stress is uniform around the walls:

[p1621] Shear with torsion (Eq. 6.28, structural hollow sections):

[p1624] Elastic check at the support (6.2.6(4)): mean web shear stress VEd/Av = 8.16 plus τt,Ed = 6.12 gives 14.28 N/mm² ≤ fy/√3 = 205.0 N/mm² (0.070) ✓.

[p1625] 2.4 Effect of shear and torsion on bending; bending resistance

[p1628] Interaction with shear and torsion (6.2.8(2) and (4)).

[p1629] At mid-span (maximum moment) both VEd and TEd are zero, because the loading and the torque are symmetric.

[p1630] At the supports the moment is zero.

[p1631] At any intermediate section VEd/Vpl,T,Rd ≤ 0.041 < 0.5.

[p1632] So no reduction of the bending resistance for shear or torsion is needed, and Mc,Rd applies along the span.

[p1633] 2.5 Lateral–torsional buckling

[p1634] The beam is unrestrained along its length, with fork supports at the ends (k = kw = 1.0). Warping is negligible for the closed section, and C1 is conservatively taken as 1.0:

[p1639] Both conditions of 6.3.2.2(4) are met (λ̄LT,0 = 0.4 per the UK NA to 6.3.2.3), so LTB effects may be neglected. SCI P363 confirms this: the limiting length for this section is Lc = 12.5 m (C1 = 1.0), which exceeds the 6.0 m span.

[p1640] 2.6 Serviceability twist and required torsional end restraint

[p1641] The unfactored permanent torque is tk = 4.8 × 0.172 = 0.8256 kNm/m. With St Venant torsion and twist prevented at both ends, the twist is greatest at mid-span:

[p1644] This corresponds to a vertical movement of only about 0.16 mm at the brickwork bearing line (φ × 172 mm), which is negligible. The RHS is very stiff in torsion, so twist does not govern.

[p1645] Required torsional end restraint. The calculation relies on twist being prevented at both ends. Each end connection must therefore:

[p1646] transmit the torsional reaction without rotation: TEd = 3.10 kNm at ULS and 2.48 kNm unfactored;

[p1647] use slip-resistant (preloaded, “friction grip”) bolts or an equivalent detail in the end plate, so that the bolt group cannot slip and allow the beam to rotate;

[p1648] deliver the reaction into a supporting member that can resist it.

[p1649] Warping restraint is not needed for the closed section.

[p1650] Combination note. For permanent actions alone, Expression (6.10a) (γG = 1.35) would give effects 1.080 times larger (MEd = 50.2 kNm, TEd = 3.34 kNm). Bending utilisation would then be 0.28. This does not change any conclusion, but the brief prescribes (6.10b).

[p1651] Conclusions

[p1652] The 250 × 150 × 8 RHS in S355 is adequate for the 6 m edge beam.

[p1653] There is no shear-buckling check, no shear/torsion reduction of the bending resistance, and LTB may be neglected.

[p1654] The design depends on end connections that positively prevent twist (slip-resistant bolting), each sized for a torsional reaction of 3.10 kNm (ULS).

[p1655] C057 — Sensitivity of a braced multi-storey frame to second-order (sway) effects (ACC_24)

[p1656] Adopted route.

[p1657] ULS actions per BS EN 1990 + UK NA: the wind-leading combination, Expression (6.10b).

[p1658] Equivalent horizontal forces (EHF) for frame imperfections per BS EN 1993-1-1 5.3.2(3) and 5.3.2(7): φ = φ0αhαm with φ0 = 1/200 and αh = αm = 1.0, as given.

[p1659] Sway sensitivity per BS EN 1993-1-1 5.2.1(4)B, Eq. (5.2), applied storey by storey to one braced bay:

[p1661] Criterion 5.2.1(3): for elastic analysis, second-order effects may be neglected (first-order analysis is sufficient) if αcr ≥ 10.

[p1662] 2.1 ULS actions

[p1663] The wind-leading member of the UK NA pair (6.10a)/(6.10b) is Expression (6.10b), where the leading variable action takes γQ and the accompanying actions take γQψ0:

[p1665] 2.2 Horizontal actions on one braced bay

[p1666] Wind. Each braced bay attracts half of the total wind force on the windward face:

[p1668] The wind pressure is taken as uniform over the 18.5 m height of the windward face. This is an assumption: no pressure profile is supplied. Each level therefore receives the force on its tributary height. The design wind per braced bay per metre of height is 0.5 × 1.5 × 925/18.5 = 37.50 kN/m.

[p1669] Wind acting on the frame above ground = 600.0 kN.

[p1670] Equivalent horizontal forces. These are φ = 1/200 of the total factored vertical load at each level (2.3), with half to each braced bay:

[p1671] roof: 0.5 × 1058.4/200 = 2.646 kN;

[p1672] each floor: 0.5 × 5436.5/200 = 13.591 kN.

[p1673] Total design horizontal force per level (one braced bay):

[p1674] roof: 87.02 kN;

[p1675] 3rd and 2nd floors: 182.34 kN each;

[p1676] 1st floor: 191.72 kN.

[p1677] 2.3 Vertical actions (accompanying, same combination)

[p1678] The plan area is 48 × 14 = 672 m².

[p1683] Each braced bay stabilises half of the building, so the vertical load per braced bay is 529.2 kN at roof level and 2718.2 kN at each floor. The self weight of columns and cladding is not given and is not included.

[p1684] 2.4 Storey sway quantities

[p1685] The storey drifts δH,Ed are the differences between the computed level deflections. They are taken as the bracing deflections under the design horizontal forces HEd of 2.2. HEd and VEd are the totals at the bottom of each storey, i.e. the sum of the forces at all levels above.

[p1686] 2.5 Frame stability (Eq. 5.2)

[p1687] For example, for storey 2:

[p1689] Conclusion. For the wind-leading combination, αcr ≥ 10 in every storey; the minimum is 31.8 (storey 2). The braced frame is not sensitive to second-order effects.

[p1690] A first-order elastic analysis is sufficient (5.2.1(3)), and no amplification of the horizontal actions is needed.

[p1691] The equivalent horizontal forces must still be included in the design of the bracing and the floor/roof diaphragms (5.3.2).

[p1692] αcr is inversely proportional to the vertical load. The vertical load would have to be about 3.2 times larger before αcr fell to 10, so gravity-leading combinations do not change this conclusion.

[p1693] C058 — Beam with an eccentric load hung from the bottom flange: 254 × 254 × 73 UKC in S275, bending and torsion (ACC_26)

[p1694] Adopted route.

[p1695] Actions per BS EN 1990 + UK NA. With permanent actions only, the less favourable of Expressions (6.10a) and (6.10b) is (6.10a), so γG = 1.35.

[p1696] Torsion is analysed in two ways:

[p1697] the simplified flange-force estimate (St Venant stiffness ignored, all torque carried by flange bending);

[p1698] the elastic interaction of St Venant and warping torsion (SCI P385 / P057 approach, closed-form solution of the Vlasov equation).

[p1699] Boundary conditions: twist prevented at both ends, warping free (end-plate warping restraint is ignored as unreliable, as stated).

[p1700] Cross-section by the elastic criterion of BS EN 1993-1-1 6.2.1(5). The normal stress combines major-axis bending, the minor-axis moment Mz = φMy that the twist introduces, and the warping stress σw = B/Ww. The tension-flange hole is treated per 6.2.5(4).

[p1701] Shear with torsion per 6.2.7(9), Eq. (6.26).

[p1702] Member check by the interaction of BS EN 1993-6 Annex A (bending + minor-axis bending + bimoment, endorsed by the UK NA), with χLT from 6.3.2.3 + UK NA and Mcr from NCCI SN003.

[p1703] γM0 = γM1 = 1.0.

[p1704] 2.1 Actions and properties

[p1705] Section 254 × 254 × 73 UKC (SCI P363): h = 254.1, b = 254.6, tw = 8.6, tf = 14.2, r = 12.7, d = 200.3 mm; A = 93.1 cm²; Iy = 11 400 cm⁴, Iz = 3910 cm⁴; Wel,y = 898 cm³, Wel,z = 307 cm³; Wpl,y = 992 cm³, Wpl,z = 465 cm³; Iw = 0.562 dm⁶, IT = 57.6 cm⁴. Distance between flange centroids hs = h − tf = 239.9 mm.

[p1706] Material. S275 with tf = 14.2 mm ≤ 16 mm, so fy = 275 N/mm² and fu = 410 N/mm² (BS EN 10025-2, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². ε = 0.924.

[p1707] Classification (Table 5.2): flange cf/tf = 110.3/14.2 = 7.77 ≤ 9ε = 8.32; web d/tw = 23.3 ≤ 72ε = 66.6. The section is Class 1.

[p1708] ULS actions (γG = 1.35; the 6.10b value would be 1.25): P = 1.35 × 74 = 99.9 kN at mid-span; self weight w = 1.35 × 0.716 = 0.9666 kN/m, acting through the web (no torque).

[p1711] Torque. The load line is 75 mm from the web centreline, and the shear centre of the doubly symmetric section is on the web centreline:

[p1713] 2.2 Torsional effects

[p1714] (a) Simplified flange-force estimate. Ignore St Venant stiffness and resolve the torque into equal and opposite lateral forces on the two flanges:

[p1717] Each flange spans 4 m laterally and is free to warp at the ends. The corresponding flange stress is Mf/(tf b²/6) = 204 N/mm². Added to σMy = 113 N/mm² this exceeds fy, so the simplified estimate is too conservative here. The elastic analysis below is used.

[p1718] (b) Elastic interaction of St Venant and warping torsion. Twist is prevented at both ends and warping is free (φ = φ’’ = 0 at z = 0 and L). For a concentrated torque at mid-span:

[p1721] Bimoment at mid-span:

[p1724] That is 0.68 of the simplified value.

[p1725] Twist at mid-span (ULS):

[p1727] Torque components:

[p1728] At the supports: St Venant Tt = (TEd/2)(1 − 1/cosh(L/2a)) = 1.775 kNm; warping Tw = 1.971 kNm.

[p1729] Just either side of mid-span: Tw = TEd/2 = 3.746 kNm and Tt = 0.

[p1730] Interpretation. The load hangs below the shear centre. As the beam twists, its line of action moves towards the shear centre, so the eccentricity falls by about 9 % at the ULS twist. The first-order torque used here is therefore slightly conservative.

[p1731] 2.3 Cross-section bending (with the suspension-rod hole)

[p1732] Effect of the hole on major-axis bending (BS EN 1993-1-1 6.2.5(4)). The 27 mm hole is in the bottom (tension) flange at mid-span:

[p1735] The hole may therefore be ignored for major-axis bending.

[p1736] Stress components at mid-span:

[p1737] σMy = My,Ed/Wel,y = 101.83 × 10⁶/(898 × 10³) = 113.4 N/mm².

[p1738] Minor-axis moment from the twist, Mz,Ed = φMy,Ed = 0.0520 × 101.83 = 5.29 kNm, so σMz = 5.29 × 10⁶/(307 × 10³) = 17.2 N/mm².

[p1739] Warping stress: sectorial coordinate at the flange tips ωmax = hs b/4 = 15270 mm², so Ww = Iw/ωmax = 3.6805 × 10⁷ mm⁴ and σw = BEd/Ww = 137.7 N/mm².

[p1740] Critical point. This is the tip of the top (compression) flange on the side away from the load. There the compression from My, the twist-induced Mz and the warping of the top flange all add. That flange has no hole.

[p1742] At mid-span the St Venant shear stress is zero, and the warping shear at the tips is zero, so σx alone governs the 6.2.1(5) criterion.

[p1743] Bottom flange with the hole. Conservatively, the hole (at 75 mm from the web) is deducted from the flange about the web line:

[p1747] At the bottom-flange tip opposite the hole, the major-axis and warping stresses are both tensile, while the twist-induced Mz relieves them:

[p1750] The relief is genuine, not a convenience. The twist-induced minor-axis moment bends both flanges towards the load side, which is opposite to the warping displacement of the bottom flange. It therefore subtracts at this tip, whereas in the top flange it adds (which is why the top flange governs). At the hole side of the bottom flange, the warping stress is compressive and largely cancels the tension from My: 113.4 − 155.0 + 18.3 = −23.3 N/mm².

[p1751] For information: plastic linear interaction (Class 1). With My,Rk = 272.8 kNm, Mz,Rk = 127.9 kNm and plastic bimoment resistance Bpl,Rk = fy(tf b²/4)hs = 15.18 kNm²:

[p1752] My/My,Rk + Mz/Mz,Rk + B/Bpl,Rk = 0.748.

[p1753] The elastic check above is the governing verification.

[p1754] 2.4 Shear (including torsional shear)

[p1755] Shear area: Av = A − 2btf + (tw + 2r)tf = 2562 mm² (≥ η hw tw), so Vpl,Rd = Av fy/√3 = 406.8 kN.

[p1756] Shear buckling: hw/tw = 26.2 ≤ 72ε/η = 66.6, so it need not be checked.

[p1757] St Venant shear stress at the supports (Tt = 1.775 kNm): flange τt = Tt tf/IT = 43.8 N/mm²; web τt = Tt tw/IT = 26.5 N/mm².

[p1758] Warping shear: flange shear force Tw/hs = 8.22 kN at the supports, giving τw ≈ 1.5Vf/(btf) = 3.41 N/mm². At mid-span: 15.62 kN, giving 6.48 N/mm².

[p1759] Eq. (6.26) for I-sections, conservatively using the larger (flange) value of τt:

[p1762] Flange shear at the support: τt + τw = 47.2 N/mm² ≤ fy/√3 = 158.8 N/mm² (0.30) ✓.

[p1763] VEd < 0.5Vpl,T,Rd, so shear does not reduce the bending resistance.

[p1764] 2.5 Member buckling: LTB with minor-axis bending and torsion

[p1765] Elastic critical moment (NCCI SN003; k = kw = 1; central point load, C1 = 1.348, C2 = 0.630):

[p1766] Load at the shear centre (zg = 0, conservative): Mcr = 1049 kNm.

[p1767] Actual load level, bottom flange (zg = −h/2, stabilising): Mcr = 1729 kNm, giving λ̄LT = 0.397 ≤ 0.4. LTB could then be neglected (6.3.2.2(4)).

[p1768] Using the conservative value:

[p1770] Curve b (h/b ≤ 2, UK NA), λ̄LT,0 = 0.4, β = 0.75:

[p1771] ΦLT = 0.6163; χLT = 0.9560.

[p1772] kc = 1/√C1 = 0.861; f = 0.9423.

[p1773] χLT,mod = min(1.015; 1.0) = 1.00, so Mb,Rd = 272.8 kNm.

[p1774] Interaction (BS EN 1993-6 Annex A):

[p1776] where:

[p1777] kw = 0.7 − 0.2 BEd/(BRk/γM1);

[p1778] kzw = 1 − Mz,Ed/(Mz,Rk/γM1);

[p1779] kα = 1/(1 − My,Ed/Mcr).

[p1780] Inputs:

[p1781] Mz,Ed = φMy,Ed = 5.29 kNm, with Cmz = 1.0 (conservative). Including this second-order term as well as kα is conservative.

[p1782] BRk is taken conservatively as the elastic value fy Ww = 10.12 kNm² (the plastic value would be 15.18 kNm²).

[p1783] BEd/BRk = 5.067/10.12 = 0.5006, so kw = 0.5999.

[p1784] kzw = 1 − 5.29/127.9 = 0.9586.

[p1785] kα = 1/(1 − 101.83/1049) = 1.1076.

[p1788] With the plastic bimoment resistance the result would be 0.639.

[p1789] 2.6 Serviceability: permanent rotation and the suspension rod

[p1790] The unfactored permanent torque is Tk = 74 × 0.075 = 5.55 kNm. With the same elastic model:

[p1792] Implications for the suspension rod. No universal rotation limit applies; acceptability depends on the suspended item and its connection.

[p1793] Rod tilt. The bottom flange at the rod rotates by 2.2°, while the rod hangs vertically. The nut/washer bearing surface under the flange is therefore inclined by 2.2° to the rod axis. Uneven bearing and bending in the rod should be avoided by a spherical or tapered washer (or a pinned hanger).

[p1794] Hole clearance. Through the 14.2 mm flange the tilt uses about 0.55 mm of the hole clearance, which the 27 mm hole can accommodate for the rod size it implies.

[p1795] Movement of the load point. The hole moves about 4.9 mm laterally towards the web line, so the eccentricity reduces to ≈ 70 mm (self-relieving). It also drops an extra 2.9 mm in addition to the vertical bending deflection.

[p1796] Remedies if needed. Because the rotation is permanent it can be allowed for at installation (set-out, shims). If the suspended item cannot tolerate 2.2° and these movements, the twist could be reduced by mid-span torsional restraint or by a torsionally stiffer (closed) section.

[p1797] Conclusions

[p1798] The 254 × 254 × 73 UKC in S275 is adequate at ULS for the 74 kN eccentric hung load.

[p1799] The simplified flange-force method would wrongly indicate overstress. Warping and St Venant torsion together are needed to demonstrate adequacy.

[p1800] The 2.2° permanent rotation must be accommodated at the suspension-rod connection (tapered or spherical seating), or reduced by torsional restraint if the suspended item is sensitive to it.

[p1801] C059 — Crane runway beam: 533 × 210 × 101 UKB in S275 under two wheel loads (ACC_24)

[p1802] Adopted route.

[p1803] Resistances per BS EN 1993-1-1 + UK NA, with BS EN 1993-6 + UK NA for crane supporting structures.

[p1804] The horizontal wheel force at rail level is resolved into:

[p1805] a horizontal force through the shear centre, giving minor-axis bending; and

[p1806] a torque H × e about the shear centre, giving combined St Venant and warping torsion.

[p1807] Torsion: elastic Vlasov solution with twist prevented and warping free at both ends, as stated.

[p1808] Cross-section by the elastic criterion (6.2.1(5)).

[p1809] Shear with torsion per 6.2.7(9), Eq. (6.26).

[p1810] LTB per 6.3.2.3 (UK NA) using the supplied Mcr = 320 kNm (LTBeam).

[p1811] Combined bending and torsion stability by BS EN 1993-6 Annex A (endorsed by the UK NA).

[p1812] SLS limits per BS EN 1993-6 7.3 (Tables 7.1 and 7.2).

[p1813] The loads given are ULS design values: wheel loads 50 kN vertical and 3 kN horizontal, and 2 kN/m for the self weight of the beam and rail. γM0 = γM1 = 1.0.

[p1814] 2.1 Section properties

[p1815] Section 533 × 210 × 101 UKB (SCI P363): h = 536.7, b = 210.0, tw = 10.8, tf = 17.4, r = 12.7, d = 476.5 mm; A = 129 cm²; Iy = 61 500 cm⁴, Iz = 2690 cm⁴; Wel,y = 2290 cm³, Wel,z = 256 cm³; Wpl,y = 2610 cm³, Wpl,z = 399 cm³; Iw = 1.81 dm⁶, IT = 101 cm⁴. hs = h − tf = 519.3 mm.

[p1816] Material. S275 with tf = 17.4 mm > 16 mm, so fy = 265 N/mm² and fu = 410 N/mm² (BS EN 10025-2, UK NA). ε = 0.9417.

[p1817] Class (Table 5.2): flange cf/tf = 86.9/17.4 = 4.99 ≤ 9ε = 8.48; web d/tw = 44.1 ≤ 72ε = 67.8. The section is Class 1.

[p1818] Warping properties. The sectorial coordinate at the flange tips is ωmax = hs b/4 = 27263 mm², so the warping modulus is Ww = Iw/ωmax = 6.6390 × 10⁷ mm⁴.

[p1819] Torsion parameter:

[p1821] 2.2 Design bending and shear effects (wheels at 3.0 m and 6.0 m)

[p1822] This position gives the maximum vertical moment: the left wheel and the resultant of the pair are placed symmetrically about mid-span (x = L/2 − s/4 = 3.0 m).

[p1823] Vertical:

[p1826] This is the maximum, because the shear changes sign under the left wheel (41.5 kN to the left, −8.5 kN to the right).

[p1827] The moment under the right wheel is My(6.0) = 99.0 kNm. The maximum vertical shear for this position is VEd = RB = 67.5 kN at the right support.

[p1828] Horizontal (two 3 kN forces in the same direction, applied through the shear centre):

[p1829] reactions: RA,h = 2.4 kN, RB,h = 3.6 kN;

[p1830] Mz,Ed(3.0) = 2.4 × 3.0 = 7.2 kNm (maximum); Mz(6.0) = 5.4 kNm;

[p1831] maximum horizontal shear 3.6 kN.

[p1832] 2.3 Torsional effects

[p1833] Source of torque. The vertical wheel loads act at top-flange level on the web line, so they produce no torque, but their height above the shear centre is destabilising. That effect is contained in the supplied Mcr. The horizontal force acts at rail level, e = h/2 + 65 = 333.35 mm above the shear centre:

[p1835] Elastic analysis (Vlasov; φ = φ’’ = 0 at both ends; point torques at 3.0 m and 6.0 m):

[p1836] The analysis gives a St Venant torque at the right support of 0.59 kNm, which agrees with the supplied maximum of 0.6 kNm. The supplied value is used for the shear check below.

[p1837] 2.4 Cross-section resistance

[p1838] Normal stresses under the left wheel (z = 3.0 m). The critical point is the tip of the top (compression) flange. There, compression from My, minor-axis bending from H, and warping of the top flange add, because the torque from the rail-level force pushes the top flange in the direction of H:

[p1839] σMy = 133.5 × 10⁶/(2290 × 10³) = 58.3 N/mm²;

[p1840] σMz = 7.2 × 10⁶/(256 × 10³) = 28.1 N/mm²;

[p1841] σw = B/Ww = 1.186 × 10⁹/(6.6390 × 10⁷) = 17.9 N/mm².

[p1843] Shear with torsion at the right support:

[p1844] Shear area: Av = 6222 mm², so Vpl,Rd = 951.9 kN.

[p1845] Shear buckling: hw/tw = 46.5 ≤ 72ε/η = 67.8, so it need not be checked.

[p1846] St Venant stress from Tt = 0.6 kNm: flange τt = 0.6 × 10⁶ × 17.4/(101 × 10⁴) = 10.34 N/mm² (web 6.42 N/mm²).

[p1849] Horizontal shear in the top flange at the right support: RB,h/2 + Tw/hs = 3.6/2 + 1.18 = 2.98 kN ≤ btf fy/√3 = 559 kN ✓.

[p1850] Both shears are below half the resistance, so there is no reduction of the bending resistance.

[p1851] 2.5 Member stability: LTB with minor-axis bending and torsion

[p1852] LTB. With the supplied Mcr = 320 kNm:

[p1854] h/b = 2.56 > 2, so curve c applies (UK NA, αLT = 0.49), with λ̄LT,0 = 0.4 and β = 0.75:

[p1855] ΦLT = 1.5727;

[p1856] χLT = 0.4006 (≤ 1/λ̄² = 0.4627).

[p1857] f is conservatively taken as 1.0, because the LTBeam Mcr already contains the moment distribution and load height.

[p1860] BS EN 1993-6 Annex A interaction:

[p1862] Factors:

[p1863] Mz,Rk = Wpl,z fy = 105.7 kNm.

[p1864] Cmz = 0.90 (BS EN 1993-1-1 Table B.3: concentrated loads, zero end moments, αh = 0).

[p1865] BRk is taken conservatively as the elastic value fy Ww = 17.59 kNm² (the plastic value would be 26.40 kNm²).

[p1866] kw = 0.7 − 0.2 × 1.186/17.59 = 0.6865.

[p1867] kzw = 1 − 7.2/105.7 = 0.9319.

[p1868] kα = 1/(1 − My,Ed/Mcr) = 1/(1 − 133.5/320) = 1.7158. This large amplification reflects the slender, destabilised beam.

[p1871] With the plastic bimoment resistance the result would be 0.593.

[p1872] 2.6 Serviceability

[p1873] SLS load level. Only ULS design values are supplied. The SLS (characteristic) crane loads are taken as the design values divided by γQ = 1.35, the BS EN 1991-3 Table A.1 value for crane actions. The design-value results are also shown as an upper bound. Self weight is excluded from the crane deflections.

[p1874] Rotation. As instructed, the central rotation is taken as 1.05 × the rotation under the left wheel:

[p1875] ULS: φc = 1.05 × 0.01484 = 0.01559 rad (= 0.893°);

[p1876] SLS: φc = 0.01155 rad (= 0.662°).

[p1877] For comparison, the elastic solution gives φ(mid)/φ(left wheel) = 1.055, which is consistent with the 1.05 factor.

[p1878] Horizontal displacement at rail level (BS EN 1993-6 Table 7.1, δy ≤ L/600 = 12.5 mm). This is the lateral deflection of the shear centre plus the rotation × e:

[p1881] Here δy,SC = ΣH a(3L² − 4a²)/(48EIz) at mid-span.

[p1882] With characteristic loads, 9.1 mm ≤ 12.5 mm ✓. Even the design-value bound (12.3 mm) is within the limit, so the check is satisfied on either basis. About 42 % of the displacement comes from twist, so the torsional stiffness matters for this check.

[p1883] Vertical deflection (BS EN 1993-6 Table 7.2, δz ≤ L/600 = 12.5 mm and ≤ 25 mm), wheel loads only: δz = 3.81 mm (characteristic) or 5.14 mm (design values) ✓.

[p1884] Conclusions

[p1885] The 533 × 210 × 101 UKB in S275 is adequate for the two-wheel crane loading at ULS.

[p1886] The governing ULS interaction is the BS EN 1993-6 Annex A check (0.62). The large second-order factor kα = 1.72 reflects the low Mcr (destabilising top-flange load).

[p1887] The SLS rail-level horizontal displacement is acceptable with characteristic crane loads, and twist contributes significantly to it.

[p1888] C061 — Cavity-wall lintel: 300 × 100 × 46 UKPFC in S275 with a 240 × 10 underside plate, bending and torsion (ACC_24)

[p1889] Adopted route.

[p1890] Actions per BS EN 1990 + UK NA (permanent actions only). The brickwork and blockwork leaves are separate sources, so a leaf whose torque opposes the outer leaf is treated as favourable (γG,inf = 1.0) when torsion is maximised: BS EN 1990 6.4.3.1(4) and Table A1.2(B).

[p1891] The channel’s shear centre S lies outside the web (e0 from the web centreline), so every load line is eccentric to S.

[p1892] Torsion: elastic St Venant + warping analysis with twist prevented and warping free at both ends (as stated); 5.0 m span, uniformly distributed torque.

[p1893] Cross-section: elastic criterion of BS EN 1993-1-1 6.2.1(5), combining major-axis bending, the twist-induced minor-axis moment Mz = φMy and the warping stress B/Ww.

[p1894] Shear with torsion: 6.2.7(9), Eq. (6.27) for channels.

[p1895] LTB: 6.3.2.3 + UK NA, curve d for “other hot-rolled sections”; Mcr per NCCI SN003.

[p1896] Combined LTB, minor-axis bending and torsion: BS EN 1993-6 Annex A, applied as recommended in SCI P385.

[p1897] The 240 × 10 plate is non-composite: it carries the outer leaf to the channel but is ignored in the resistances.

[p1898] γM0 = γM1 = 1.0.

[p1899] 2.1 Section properties

[p1900] Section 300 × 100 × 46 UKPFC (SCI P363): h = 300, b = 100, tw = 9.0, tf = 16.5, r = 15 mm; A = 58.0 cm²; Iy = 8230 cm⁴, Iz = 568 cm⁴; Wel,y = 549 cm³, Wel,z = 81.7 cm³ (to the toes); Wpl,y = 641 cm³, Wpl,z = 148 cm³; Iw = 0.0813 dm⁶, IT = 36.8 cm⁴; shear-centre distance from the web centreline e0 = 3.67 cm.

[p1901] Material. S275 with tf = 16.5 mm > 16 mm, so fy = 265 N/mm² and fu = 410 N/mm² (BS EN 10025-2, UK NA). ε = 0.9417.

[p1902] Class (Table 5.2): flange c/tf = 76/16.5 = 4.61 ≤ 9ε = 8.48; web d/tw = 26.3 ≤ 72ε = 67.8. The section is Class 1, but because torsion is present it is verified elastically.

[p1903] Geometry for the load lines. x is measured from the outer face of the web, positive towards the toes and the inner leaf.

[p1904] Centroid: cy = 30.5 mm from the geometry (check: Iz/(b − cy) = 81751 mm³, matching Wel,z).

[p1905] Shear centre: xS = tw/2 − e0 = 4.5 − 36.7 = −32.2 mm.

[p1906] Outer leaf centreline: x = −(80 + 102/2) = −131 mm. Inner leaf centreline: x = 20 + 90/2 = 65 mm.

[p1907] Lever arms about S: outer leaf −98.8 mm; inner leaf +97.2 mm; channel self weight (at C) +62.7 mm.

[p1908] Warping properties. hs = h − tf = 283.5 mm and b’ = b − tw/2 = 95.5 mm.

[p1909] Sectorial coordinate: at the toes ωmax = (hs/2)(b’ − e0) = 8335 mm²; at the web–flange junctions (hs/2)e0 = 5202 mm², opposite sign.

[p1910] Warping modulus: Ww = Iw/ωmax = 9.7542 × 10⁶ mm⁴.

[p1911] Maximum sectorial first moment in the flange: Sω = tf(hs/2)(b’ − e0)²/2 = 4.0433 × 10⁶ mm⁴.

[p1912] Torsion parameter: a = √(EIw/GIT) = 757 mm, so L/(2a) = 3.303.

[p1913] 2.2 Actions and combinations

[p1914] Characteristic line loads, as supplied: outer leaf 4.50 kN/m (2.25 kN/m² × 2.0 m), inner leaf 3.00 kN/m (1.50 kN/m² × 2.0 m), channel self weight 0.45 kN/m. The plate’s own weight (≈0.18 kN/m) is not among the supplied loads; it would add about 2 % to the bending and nothing significant to the torque (its lever arm about S is only ≈ 8 mm).

[p1915] Characteristic torque about S (anticlockwise positive):

[p1917] The outer leaf dominates, so the section tends to rotate towards the outer leaf.

[p1918] ULS combinations (permanent only; (6.10a) γG,sup = 1.35 governs over (6.10b) 1.25):

[p1919] 2.3 Bending and shear effects

[p1920] The lintel is simply supported over the 5.0 m effective span: My,Ed = wEdL²/8 and VEd = wEdL/2.

[p1921] Combination A: My,Ed = 10.732 × 5²/8 = 33.54 kNm and VEd = 26.83 kN.

[p1922] Combination B: 29.77 kNm and 23.81 kN.

[p1923] 2.4 Torsional effects

[p1924] The uniformly distributed torque tEd acts with twist prevented and warping free at both ends:

[p1928] L/(2a) = 3.30 is large, so St Venant torsion carries most of the torque and the bimoment is modest.

[p1929] 2.5 Cross-section resistance

[p1930] Normal stress at mid-span (critical flange toe). The components are summed as absolute values, which is conservative:

[p1932] Shear with torsion at the supports.

[p1933] Shear area: Av = A − 2btf + (tw + r)tf = 2896 mm², so Vpl,Rd = 443.1 kN.

[p1934] Shear buckling: hw/tw = 29.7 ≤ 72ε/η, so it is not relevant.

[p1935] Torsional shear stresses (flange, St Venant τt = Tt tf/IT; warping τw = Tw Sω/(Iw tf)): comb. A 13.2 / 0.38 N/mm²; comb. B 21.9 / 0.64 N/mm².

[p1936] Eq. (6.27):

[p1938] Comb. A: Vpl,T,Rd = (0.9649 − 0.0025) × 443.1 = 426.4 kN ≥ 26.83 kN (0.063) ✓.

[p1939] Comb. B: 415.0 kN ≥ 23.81 kN ✓.

[p1940] The shear forces are far below 0.5Vpl,T,Rd, so the bending resistance is not reduced.

[p1941] 2.6 Member stability: LTB with minor-axis bending and torsion

[p1942] Elastic critical moment (NCCI SN003; uniform load, C1 = 1.127; k = kw = 1). zg = 0 is used: the resultant load acts below S because the outer leaf bears on the plate at the bottom of the channel, so this is conservative.

[p1944] My,Rk = Wpl,y fy = 169.9 kNm, so λ̄LT = √(169.9/147.8) = 1.072.

[p1945] Curve d (αLT = 0.76; UK NA, other hot-rolled sections), λ̄LT,0 = 0.4, β = 0.75: ΦLT = 1.1861, χLT = 0.5196.

[p1946] kc = 1/√C1 = 0.942, f = 0.9753, χLT,mod = 0.5328.

[p1947] Mb,Rd = 90.5 kNm.

[p1948] BS EN 1993-6 Annex A interaction:

[p1950] Inputs: Mz,Ed = φMy (Cmz = 1.0, conservative); Mz,Rk = Wpl,z fy = 39.2 kNm; BRk = fy Ww = 2.585 kNm² (elastic, conservative); kα = 1/(1 − My,Ed/Mcr).

[p1951] 2.7 Serviceability

[p1952] Vertical deflection under the characteristic load wk = 7.95 kN/m:

[p1954] For reference, the UK NA to BS EN 1993-1-1 (NA.2.23) suggests L/360 = 13.9 mm for members supporting brittle finishes, so the deflection is small ✓.

[p1955] Twist (characteristic, St Venant + warping):

[p1956] Both leaves: φ = 0.0109 rad (0.62°). The outer edge of the plate (bearing of the outer leaf, 128 mm from S) drops a further φ × 128 = 1.4 mm.

[p1957] Outer leaf built first (construction stage): φ = 0.0362 rad (2.08°), with a drop of 4.6 mm at the plate edge.

[p1958] Assessment.

[p1959] With both leaves in place the twist and the extra drop at the outer-leaf bearing are small and should not distress the masonry.

[p1960] The rotation is about 3.3 times larger if the outer leaf is built first. Building both leaves together (or the inner leaf first), or propping the lintel until the masonry has cured, keeps the movement at the outer leaf small.

[p1961] Conclusions

[p1962] ULS (all three combinations): cross-section stresses ≤ 0.30 fy, shear with torsion ≤ 0.06, and the BS EN 1993-6 Annex A interaction ≤ 0.41 (combination A governs; the torsion-dominated combinations are lower).

[p1963] The 300 × 100 × 46 UKPFC in S275 is adequate as the lintel.

[p1964] Torsion is modest because the channel’s shear centre lies outside the web, towards the outer leaf, which partly balances the eccentric loads.

[p1965] SLS: deflection L/1336; twist 0.6° with both leaves. The construction sequence (outer leaf first) should be controlled.

[p1966] The plate’s own bending and its welds are outside the stated scope.

[p1967] C062 — Cavity-wall lintel: 300 × 100 × 8 hot-finished RHS in S355 with a 240 × 10 underside plate (ACC_24)

[p1968] Adopted route.

[p1969] Same member configuration as the preceding lintel (C061): 5.0 m effective span, simply supported for vertical bending, laterally unrestrained, twist prevented and warping free at the ends. The 240 × 10 plate is non-composite.

[p1970] Actions per BS EN 1990 + UK NA, permanent only: (6.10a) γG,sup = 1.35 governs, with γG,inf = 1.0 for the favourable leaf when maximising torsion (BS EN 1990 6.4.3.1(4)).

[p1971] Resistances per BS EN 1993-1-1 + UK NA. For a closed section the torsion is St Venant torsion and warping may be neglected (6.2.7(7)), so τt = T/Wt.

[p1972] Shear with torsion: 6.2.7(9), Eq. (6.28) for structural hollow sections.

[p1973] Interaction with bending: 6.2.8.

[p1974] LTB: 6.3.2.2(4), with Mcr for a closed section.

[p1975] 2.1 Section properties

[p1976] Section: 300 × 100 × 8 hot-finished RHS (BS EN 10210-2 / SCI P363), 300 mm deep: A = 60.8 cm², Iy = 6300 cm⁴, Iz = 1080 cm⁴, Wel,y = 420 cm³, Wpl,y = 546 cm³, IT = 3070 cm⁴, Wt = 387 cm³. Mass 47.7 kg/m (= 0.47 kN/m, consistent with the labelled 0.47 kN/m).

[p1977] Material: S355 to BS EN 10210-1, t = 8 mm, so fy = 355 N/mm² and fu = 470 N/mm². ε = 0.8136. γM0 = γM1 = 1.0.

[p1978] Classification for major-axis bending (c = b − 3t, h − 3t):

[p1979] compression flange: c/t = 76/8 = 9.50 ≤ 33ε = 26.8;

[p1980] web: 34.50 ≤ 72ε = 58.6.

[p1981] The section is Class 1.

[p1982] Shear centre = centroid, at mid-width: x = 50 mm from the outer (left) face.

[p1983] Load lines (x from the left face of the RHS, + towards the inner leaf):

[p1984] outer leaf centreline x = −(80 + 51) = −131 mm, lever about S = −181 mm;

[p1985] inner leaf centreline x = 20 + 45 = 65 mm, lever = +15 mm;

[p1986] RHS self weight through S.

[p1987] 2.2 Actions and combinations

[p1988] Characteristic line loads (as labelled): outer leaf 5.18 kN/m, inner leaf 3.0 kN/m, RHS 0.47 kN/m. The plate’s own weight is not among the supplied loads.

[p1989] Characteristic torque:

[p1991] The RHS shear centre is at mid-width, so the outer leaf acts with a large lever arm.

[p1992] 2.3 Bending effects

[p1995] The support shear is VEd = wEdL/2 = 29.19 kN (A).

[p1996] 2.4 Torsional moments and rotation

[p1997] With twist prevented at both ends and a uniform torque, T(z) varies linearly from tL/2 at the supports to zero at mid-span. The St Venant twist is greatest at mid-span:

[p1999] Characteristic (both leaves): φ = 0.00112 rad = 0.064°.

[p2000] 2.5 Cross-section resistance: bending, torsion, shear and their combination

[p2001] Bending: Mc,Rd = Wpl,y fy/γM0 = 546 × 355 × 10⁻³ = 193.8 kNm ≥ 36.49 kNm (0.188) ✓.

[p2002] Torsion: TRd = Wt fy/(√3γM0) = 387 × 10³ × 205.0 × 10⁻⁶ = 79.3 kNm ≥ 3.16 kNm (largest, comb. C; 0.040) ✓.

[p2003] Shear: Av = Ah/(b + h) = 4560 mm², so Vpl,Rd = 934.6 kN. Shear buckling is not relevant: hw/t = 35.5 ≤ 72ε/η = 58.6.

[p2004] Shear with torsion (Eq. 6.28):

[p2007] For comb. C: 897.3 kN ≥ 18.66 kN ✓.

[p2008] Combined stresses. At mid-span T = V = 0 and σ = My/Wel,y = 86.9 N/mm². At the supports M = 0 and τ = VEd/Av + τt = 14.2 N/mm² ≪ fy/√3. VEd/Vpl,T,Rd < 0.5 throughout, so the bending resistance needs no reduction (6.2.8(2), (4)).

[p2009] The twist-induced minor-axis moment φMy ≈ 0.055 kNm is negligible.

[p2010] 2.6 Member stability

[p2011] The RHS is laterally unrestrained over 5.0 m with fork supports. Warping is negligible for the closed section, and C1 is conservatively taken as 1.0:

[p2015] LTB effects may be neglected (6.3.2.2(4), λ̄LT,0 = 0.4 per UK NA). Checks:

[p2016] With the inner-leaf load applied on top of the section (destabilising: C1 = 1.127, C2 = 0.454, zg = +150 mm), Mcr = 1614 kNm, so the conclusion is unchanged.

[p2017] SCI P363 gives Lc = 6.14 m (C1 = 1.0) for this section, which exceeds 5.0 m.

[p2018] The second-order amplification of torsion, 1/(1 − MEd/Mcr) = 1.025, is negligible.

[p2019] 2.7 Serviceability

[p2020] Vertical deflection (characteristic, wk = 8.65 kN/m):

[p2022] Twist:

[p2023] Both leaves: 0.064°. The outer edge of the plate (210 mm from S) moves only 0.24 mm.

[p2024] Outer leaf only (construction stage): 0.068°, i.e. 0.25 mm.

[p2025] The torsional stiffness of the closed section makes the rotation negligible, in contrast to the open-channel lintel of C061 (≈ 0.6°, ≈ 1.4 mm). The construction sequence is therefore not critical.

[p2026] Conclusions

[p2027] All ULS utilisations are low: bending 0.19, shear with torsion 0.03, torsion 0.04. LTB is negligible (λ̄LT = 0.36).

[p2028] SLS: deflection L/940 and twist below 0.1°.

[p2029] The 300 × 100 × 8 RHS in S355 is adequate as the lintel. Its closed section resists the eccentric outer-leaf load almost entirely by St Venant torsion with negligible rotation.

[p2030] The underside plate’s own bending and its welds are outside the stated scope.

[p2031] C063 — Tension member and bolted/welded end connection: cold-formed 120 × 120 × 6.3 SHS in S460, NEd = 1220 kN (ACC_24)

[p2032] Adopted route.

[p2033] Member: BS EN 1993-1-1 6.2.3 (tension) + UK NA.

[p2034] Connection: BS EN 1993-1-8 + UK NA:

[p2035] spacing per Table 3.3;

[p2036] Category A bearing-type bolts per 3.4.1 and Table 3.4, group per 3.7, long joints per 3.8;

[p2037] block tearing per 3.10.2;

[p2038] fillet welds by the simplified method, 4.5.3.3, using the lower-grade properties for parts of different grades;

[p2039] welding near cold-formed zones per 4.14.

[p2040] Partial factors per the UK NAs.

[p2041] Interpretation of the joint. The 160 mm plate is wider than the 120 mm tube. It is therefore taken to pass through slots cut in two opposite walls of the SHS, projecting 20 mm beyond each face. Each slot is welded on both faces of the plate, which gives the four longitudinal weld lines (4 × 275 mm). The 270 mm bolted end of the plate (60 + 75 + 75 + 60) is lapped onto the connected element in single shear.

[p2042] 2.1 Section and material properties

[p2043] SHS 120 × 120 × 6.3, cold formed (BS EN 10219-2). This thickness is not in the SCI P363 cold-formed range, so the properties come from the BS EN 10219-2 Annex B formulae, with corner radii ro = 2.5t = 15.75 mm and ri = 1.5t = 9.45 mm for 6 < t ≤ 10 mm. The same formulae reproduce the tabulated areas of the 6.0 and 8.0 mm sections.

[p2046] Materials:

[p2047] The UK NA requires fy and fu from the product standards.

[p2048] 2.2 Connection details

[p2049] Geometry. Two bolt lines 80 mm apart, each 40 mm from the plate edges (40–80–40 = 160 mm). Three bolts per line at p1 = 75 mm. End distance e1 = 60 mm to the free end of the plate. The welded zone is 275 mm and the plate is 545 mm long.

[p2050] Spacing check (BS EN 1993-1-8 Table 3.3, d0 = 33 mm):

[p2051] All minimum spacings are met, though with little margin (e2 and p2 are within 1 mm of their limits).

[p2052] Slot detail (engineering condition). The slots must stop at the end of the inserted plate, with the fillet welds returned around the plate end so that each slot is closed.

[p2053] If the slot were left open beyond the plate, the tube would carry the full force on its net section there. With a slot width of 42 mm:

[p2056] The closed-slot detail is therefore a condition of the verification below.

[p2057] Welding near the cold-formed corners (BS EN 1993-1-8 4.14, Table 4.2):

[p2058] The slot edges are 39 mm from the outer faces, so the weld toes are at about 31 mm.

[p2059] This lies within 5t of the cold-formed corner zone (which ends 15.8 mm from the face; the 5t band extends to 47.2 mm).

[p2060] Welding there is permitted for ri/t = 1.5 with t ≤ 10 mm in fully killed steel. S460NH/MH is fully killed ✓.

[p2061] 2.3 Partial factors

[p2062] 2.4 SHS resistance

[p2063] Tension (6.2.3, gross yielding; the tube has no holes outside the closed slot):

[p2066] Local shear of the tube walls at the welded connection. The force passes from the four weld lines into the slotted walls in shear along the welds:

[p2068] 2.5 Steel plate resistance (160 × 40, S355)

[p2069] Gross yielding: Npl,Rd = 160 × 40 × 345 × 10⁻³ = 2208 kN.

[p2070] Net section through two holes: Anet = 40 × (160 − 2 × 33) = 3760 mm², so Nu,Rd = 0.9 × 3760 × 470/1.1 = 1446 kN.

[p2071] Nt,Rd = min = 1446 kN ≥ 1220 kN (0.844) ✓.

[p2072] Block tearing (3.10.2(2), concentric). The bolts bear towards the free end of the plate. The block containing the bolt group is bounded by:

[p2073] two shear planes along the bolt lines, from the free end through all three rows: Anv = 2 × 40 × (60 + 2 × 75 − 2.5 × 33) = 10200 mm²;

[p2074] a tension plane between the lines at the innermost row: Ant = 40 × (80 − 33) = 1880 mm².

[p2075] The alternative pattern (outer strips) gives the same areas.

[p2078] 2.6 Bolt group (Category A, single shear)

[p2079] Shear resistance per bolt. The other ply is not specified, so the shear plane is conservatively taken through the threads:

[p2081] Through the shank it would be 271.4 kN.

[p2082] Bearing on the 40 mm plate (Table 3.4). Both bolt lines are edge lines:

[p2083] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(1.694; 1.694; 2.5) = 1.694.

[p2084] End bolts: αb = min(e1/3d0; fub/fu; 1) = 0.606, so Fb,Rd = k1 αb fu d t/γM2 = 463.2 kN.

[p2085] Inner bolts: αb = p1/3d0 − 1/4 = 0.508, so Fb,Rd = 387.9 kN.

[p2086] Group (3.7). For every bolt Fv,Rd ≤ Fb,Rd, so the group resistance is the sum of the individual resistances. The joint is short (Lj = 150 mm < 15d = 450 mm, βLf = 1.0):

[p2088] With the shank in the shear plane the resistance would be 1629 kN. The ply that the plate is bolted to must provide at least the same bearing resistance.

[p2089] 2.7 Fillet welds and conclusion

[p2090] The plate (S355) is welded to the SHS (S460), so the weld design uses the lower grade: fu = 470 N/mm², βw = 0.9 (Table 4.1). Throat a = 8/√2 = 5.66 mm.

[p2092] The effective length of each line is conservatively taken as 275 − 2a = 263.7 mm (4.5.1). The weld is not long: Lw < 150a = 849 mm, so no 4.11 reduction applies.

[p2095] With the full 275 mm length it would be 1501 kN.

[p2096] Conclusion.

[p2097] The cold-formed 120 × 120 × 6.3 SHS in S460 and its connection are adequate for NEd = 1220 kN.

[p2098] The member governs (gross yielding, 0.97), followed by the bolt group (0.94).

[p2099] Condition: the slots in the SHS must be closed, i.e. stopped at the plate end with returned welds. An open slot would reduce the tube to a net-section resistance of about 954 kN, which is less than NEd.

[p2100] C064 — Lattice-girder top chord in S690: hot-finished 200 × 120 × 8 RHS (ACC_26)

[p2101] Adopted route. BS EN 1993-1-1:2005 + UK NA, extended to S690 by BS EN 1993-1-12 (high-strength steels up to S700) and its UK NA:

[p2102] BS EN 1993-1-12 makes the BS EN 1993-1-1 rules apply, with the S460 buckling curves used for S500–S700. For hot-finished hollow sections that is curve a0 (Table 6.2).

[p2103] Plastic global analysis is restricted for these grades. The chord forces here come from an elastic truss analysis, and plastic resistance is used only at cross-section level.

[p2104] Checks:

[p2105] Classification per Table 5.2, conservatively under pure compression (as instructed).

[p2106] Cross-section per 6.2.6 (shear) and 6.2.9.1(5) (N + M, RHS).

[p2107] Member per 6.3.1 and 6.3.3, with interaction factors by Method 2 (Annex B, Table B.1, closed section not susceptible to torsional deformation).

[p2108] γM0 = γM1 = 1.0. Only the prescribed S690 chord is verified; welded joints and alternative sections are outside the task.

[p2109] 2.1 Actions and properties

[p2110] Local design effects. The diagonals meet the top chord at A and C, and there is no web member at B. Between A and C the chord therefore spans 3.6 m, carries FB,d = 80 kN at mid-span, and has the supplied hogging moments of 36 kNm at A and C. FA,d and FC,d go directly into the nodes.

[p2112] So My,Ed = 36 kNm, hogging at A and C and sagging at B. The shear either side of B is VEd = F/2 = 40 kN (equal end moments add no shear). NEd = 1880 kN compression between A and C, from the truss analysis. The chord self weight (0.37 kN/m) is not supplied and is negligible.

[p2113] Section. 200 × 120 × 8 hot-finished RHS (BS EN 10210-2 geometry; SCI P363), 200 mm deep (vertical), so bending in the truss plane is about y–y: A = 48.0 cm², Iy = 2530 cm⁴, Iz = 1130 cm⁴, iy = 7.26 cm, iz = 4.85 cm, Wel,y = 253 cm³, Wpl,y = 313 cm³, IT = 2500 cm⁴.

[p2114] Material. S690 hot-finished, quenched and tempered: fy = 690 N/mm² and fu = 770 N/mm² (t ≤ 50 mm). These are the BS EN 1993-1-12 Table 3.1 values for S690Q, assumed because the hollow-section product standard is not stated. ε = √(235/690) = 0.5836; λ1 = 93.9ε = 54.81.

[p2115] 2.2 Classification (conservatively, all walls in compression)

[p2116] 200 mm walls: c/t = (h − 3t)/t = 176/8 = 22.00. This lies between 33ε = 19.26 and 38ε = 22.18, so they are Class 2.

[p2117] 120 mm walls: c/t = 96/8 = 12.00 ≤ 33ε, so they are Class 1.

[p2118] The cross-section is Class 2 even under pure compression, so it is Class 2 or better for the actual N + M. Plastic cross-section resistance may be used; the gross area is effective.

[p2119] 2.3 Cross-section interaction

[p2120] Shear and shear buckling.

[p2121] hw/t = (200 − 16)/8 = 23.0 ≤ 72ε/η = 42.0 (η = 1.0 for grades above S460), so shear buckling does not occur.

[p2122] Av = Ah/(b + h) = 4800 × 200/320 = 3000 mm², so Vpl,Rd = 3000 × 690/√3 = 1195 kN.

[p2123] VEd/Vpl,Rd = 0.033 < 0.5, so shear does not reduce the bending resistance (6.2.8(2)).

[p2124] Bending with axial compression (6.2.9.1(5)):

[p2131] 2.4 Flexural buckling reduction factors

[p2132] Curve a0 (α = 0.13), as the S460 curve for hot-finished hollow sections per BS EN 1993-1-12:

[p2133] 2.5 Member interaction

[p2134] LTB susceptibility. The closed RHS (h/b = 1.67) is torsionally stiff. With lateral restraints 1.8 m apart, Mcr = (π/L)√(EIzGIT) = 3826 kNm, so λ̄LT = √(Mpl,y,Rd/Mcr) = 0.238 ≤ 0.4. LTB can be ignored (6.3.2.2(4)): χLT = 1.0, and Table B.1 (not susceptible to torsional deformation) applies.

[p2135] Equivalent uniform moment factor (Table B.3). This is taken between the points braced against in-plane deflection, A and C: Mh = −36 kNm at both ends (ψ = 1) and Ms = +36 kNm at B (concentrated load), so αs = Ms/Mh = −1.0. For −1 ≤ αs < 0 with 0 ≤ ψ ≤ 1 and a concentrated load: Cmy = −0.8αs = 0.80 (≥ 0.4). Because |Ms| = |Mh|, the alternative αh = Mh/Ms = −1 row gives the same value, 0.90 + 0.10αh = 0.80. Mz,Ed = 0.

[p2136] Interaction factors (Table B.1, Class 1/2, RHS):

[p2140] kzy = 0.6kyy = 0.7222.

[p2141] Eq. (6.61):

[p2144] Eq. (6.62):

[p2147] Sensitivity checks (not required, but they confirm the margin):

[p2148] Elastic (Class 3) resistances throughout:

[p2149] cross-section σ = N/A + M/Wel,y = 391.7 + 142.3 = 534.0 N/mm² (0.77 fy);

[p2150] Eq. (6.61) with kyy = 1.1109 gives 0.945.

[p2151] Curve a (α = 0.21) instead of a0: χy = 0.7308, and Eq. (6.61) = 0.983.

[p2152] Both are ≤ 1.0.

[p2153] Conclusions

[p2154] Local effects: My,Ed = 36 kNm (hogging at A and C, sagging at B), VEd = 40 kN, NEd = 1880 kN.

[p2155] Class 2 (conservatively, in compression). The cross-section N + M utilisation is 0.29, and shear is negligible.

[p2156] Buckling: χy = 0.793 (Lcr,y = 3.6 m) and χz = 0.904 (Lcr,z = 1.8 m). LTB is not relevant.

[p2157] Member interaction: Eq. (6.61) = 0.92 (governs, in-plane buckling with bending) and Eq. (6.62) = 0.75.

[p2158] The hot-finished 200 × 120 × 8 RHS in S690 is adequate for the top chord.

[p2159] C065 — Internal column with axial load only: 356 × 368 × 177 UC in S460M (ACC_26)

[p2160] Adopted route.

[p2161] BS EN 1993-1-1:2005 with the UK National Annex: classification (Table 5.2), cross-section compression (6.2.4), flexural buckling (6.3.1).

[p2162] Buckling curves from Table 6.2 for S460.

[p2163] Material strengths from BS EN 10025-4, as the UK NA requires (product-standard values, based on the thickest element).

[p2164] Nominal beam-reaction eccentricities of 100 mm from the column faces per NCCI SN048b.

[p2165] γM0 = γM1 = 1.0.

[p2166] 2.1 Axial force in the checked segment and properties

[p2167] Checked segment. This is the 4 m length between the upper and lower beam levels (buckling length 4 m). It carries the load from above plus the four reactions at the upper level. The four reactions at the lower level enter the column at the bottom of this segment and are carried by the length below.

[p2169] Moments. Each reaction acts 100 mm from the face it bears on (SN048b):

[p2170] flange-face reactions: 225 × (100 + h/2) = 63.9 kNm each;

[p2171] web-face reactions: 225 × (100 + tw/2) = 24.1 kNm each.

[p2172] The spans and loads about each axis are identical, so the opposing reactions balance at both levels. The net moment is zero, and the segment carries axial load only, as stated.

[p2173] The self weight of the segment is not included because it is not supplied; at ULS it would be about 9.4 kN (see 2.4).

[p2174] Section. 356 × 368 × 177 UC (SCI P363): h = 368.2, b = 372.6, tw = 14.4, tf = 23.8, r = 15.2, d = 290.2 mm; A = 226 cm²; iy = 15.9 cm, iz = 9.54 cm; 177.0 kg/m.

[p2175] Material. S460M to BS EN 10025-4. The thickest element is tf = 23.8 mm (16 < t ≤ 40 mm), so fy = 440 N/mm² and fu = 540 N/mm². ε = √(235/440) = 0.7308.

[p2176] 2.2 Classification (compression)

[p2177] Flange outstand: cf = (b − tw − 2r)/2 = 163.9 mm, so cf/tf = 6.887. This lies between 9ε = 6.577 and 10ε = 7.308, so the flange is Class 2.

[p2178] Web: cw/tw = 290.2/14.4 = 20.15 ≤ 33ε = 24.12, so the web is Class 1.

[p2179] Overall: Class 2. The gross area is effective.

[p2180] 2.3 Compression resistance (6.2.4, Eq. 6.10)

[p2182] 2.4 Minor-axis buckling

[p2183] Lcr,z = 4.0 m and λ1 = 93.9ε = 68.63:

[p2185] Table 6.2: rolled H-section with h/b = 0.99 ≤ 1.2 and tf ≤ 100 mm, in S460, so curve a (α = 0.21) applies about z–z.

[p2188] Notes on this result:

[p2189] Major-axis buckling is not critical: λ̄y = 0.367 and Nb,y,Rd = 9560 kN.

[p2190] Adding the segment’s ULS self weight (≈ 9 kN) gives 0.986. The column remains adequate.

[p2191] With the BS EN 1993-1-1 Table 3.1 strength (fy = 460 N/mm² for t ≤ 40 mm) instead of the product-standard value required by the UK NA, Nb,z,Rd would be 9153 kN (0.948).

[p2192] 2.5 Weight comparison

[p2193] The comparison section is 356 × 406 × 235 UC in S355, used only for mass (not redesigned or verified, as instructed).

[p2195] That is about 232 kg saved over the 4 m column length.

[p2196] Conclusions

[p2197] Checked segment (between the beam levels): NEd = 8675 kN, axial only (balanced reactions).

[p2198] The section is Class 2 in compression (flange-governed).

[p2199] Nc,Rd = 9944 kN (0.87). Nb,z,Rd = 8809 kN (0.985) governs.

[p2200] The 356 × 368 × 177 UC in S460M is adequate, and it is 24.7 % (≈ 58 kg/m) lighter than the 356 × 406 × 235 UC in S355.

[p2201] C075 — Effective section properties of a cold-formed lipped channel in major-axis bending (ACC_24)

[p2202] Adopted route.

[p2203] BS EN 1993-1-3:2006 + UK NA (recommended γM0 = 1.0), with plate effective widths from BS EN 1993-1-5:2006 4.4 (Tables 4.1 and 4.2).

[p2204] The effective section is built in four steps:

[p2205] effective widths of the compression flange and lip (5.5.2), assuming the stiffener gives full support;

[p2206] distortional buckling of the edge stiffener, using the spring model of 5.5.3.1 and 5.5.3.2;

[p2207] the optional iteration of 5.5.3.2(10), refining χd;

[p2208] the web effective width, using a stress ratio from the effective compression flange and the gross web (EN 1993-1-5 4.4(3)).

[p2209] The compression flange is the wider flange, b1 = 47 mm (the top flange in the figure). The section is idealised by its midline with sharp corners (notional flat widths bp, 5.1(1) and Figure 5.1).

[p2210] 2.1 Geometrical proportions and applicability

[p2211] Notional flat widths. The steel core lies symmetrically within the nominal thickness, so its midline is tnom/2 = 0.5 mm inside the outer faces:

[p2212] hp = h − tnom = 150 − 1 = 149.0 mm;

[p2213] bp1 = 47 − 1 = 46.0 mm;

[p2214] bp2 = 41 − 1 = 40.0 mm;

[p2215] cp = c − tnom/2 = 16 − 0.5 = 15.5 mm.

[p2216] The proportions are within the scope of the design rules. The lips are 90° edge folds, within the required 45°–135°.

[p2217] Rounded corners. r/bp > 0.10 for the lips, so the influence of the rounded corners may not be neglected for resistance (5.1(3)). The sharp-corner properties are therefore reduced using 5.1(4), Eq. (5.1). As permitted by 5.1(5), the same reduction is applied to the effective properties, because the notional widths are measured to the midline intersections:

[p2220] 2.2 Gross cross-section properties

[p2221] Midline elements (thickness t = 0.96 mm). z is measured downwards from the compression-flange midline.

[p2224] The centroid lies slightly above mid-depth (zG < hp/2 = 74.5 mm) because the compression flange is wider. Iy,g,sh = 8.5534 × 10⁵ mm⁴ (web, flanges and lips about the axis at zG, including the own-axis terms).

[p2225] With the corner reduction (Eq. 5.1a and 5.1b):

[p2228] Gross elastic moduli (sharp corners): Wel,y,com = 11746 mm³ and Wel,y,ten = 11228 mm³.

[p2229] 2.3 Compression flange and lip (edge stiffener)

[p2230] Step 1 — initial effective widths under σcom,Ed = fyb/γM0 (stiffener assumed to give full restraint, 5.5.3.2(3)). ε = √(235/350) = 0.8194.

[p2231] Flange (internal element, ψ = 1, kσ = 4; EN 1993-1-5 Table 4.1):

[p2234] so beff = 35.13 mm and be1 = be2 = 17.57 mm.

[p2235] Lip (outstand): bp,c/bp = 15.5/46 = 0.337 ≤ 0.35, so kσ = 0.5 (Eq. 5.13b). Then:

[p2238] Step 2 — distortional buckling of the edge stiffener (5.5.3.2(5) to (8)).

[p2239] Effective stiffener area: As = t(be2 + ceff) = 0.96 × (17.57 + 12.77) = 29.12 mm² (Eq. 5.14a).

[p2240] Centroid of the stiffener: zs = 2.688 mm below the flange midline, and ys = 5.086 mm from the lip line.

[p2241] Second moment of area about the stiffener’s own axis parallel to the flange: Is = 457.3 mm⁴.

[p2242] Spring stiffness (Eq. 5.10b). The tension flange gives kf = 0, b1 = bp1 − ys = 40.91 mm and hw = hp = 149 mm:

[p2245] Critical stress of the stiffener (Eq. 5.15):

[p2247] Reduction factor: λ̄d = √(fyb/σcr,s) = 1.1393. This lies in 0.65 < λ̄d < 1.38, so χd = 1.47 − 0.723λ̄d = 0.6463 (Eq. 5.12b).

[p2248] Step 3 — iteration (5.5.3.2(10), Eq. 5.16). Because χd < 1, ρ for the flange and lip is recalculated with σcom,Ed = χd fyb/γM0, i.e. λ̄p,red = λ̄p√χd, and Steps 1–2 are repeated. The iteration stops when χd,n ≈ χd,n−1:

[p2249] Effective widths in each cycle:

[p2250] Stiffener properties and distortional buckling in each cycle:

[p2251] The iteration converges after 6 refinements, with χd = 0.6833. The final values are be1 = be2 = 20.04 mm, ceff = 14.68 mm and As = 33.33 mm².

[p2252] Following Eq. (5.17) and 5.5.3.2(12), the stiffener is represented by a reduced thickness (the be2 + ceff part):

[p2254] 2.4 Web effective properties

[p2255] Neutral axis. It is found from:

[p2256] the effective compression flange (be1 at t; be2 and ceff at tred);

[p2257] the gross web;

[p2258] the gross tension flange and lip.

[p2259] This gives Aeff,1 = 238.33 mm² and zc = 77.83 mm below the compression-flange midline.

[p2260] Stress ratio and plate buckling.

[p2266] Effective zones. The compressed depth is bc = zc = 77.83 mm, so beff = ρbc = 50.05 mm. Following Table 4.1 (ψ < 0):

[p2267] be1 = 0.4beff = 20.02 mm, next to the compression flange;

[p2268] be2 = 0.6beff = 30.03 mm, next to the neutral axis.

[p2269] The ineffective zone is 27.79 mm long, between z = 20.02 mm and z = 47.81 mm.

[p2270] 2.5 Final effective cross-section

[p2271] The effective section consists of:

[p2272] the compression flange: be1 at t, plus be2 and ceff at tred;

[p2273] the web: two effective zones at t, with the ineffective zone removed;

[p2274] the tension flange and lip at full t.

[p2275] Compared with the gross section, Iy,eff/Iy,g = 0.825 and Weff,y/Wel,y,com = 0.720 (sharp-corner values). The compression side governs.

[p2276] For information, the corresponding bending resistance (BS EN 1993-1-3 6.1.4.1(1)):

[p2278] Conclusions

[p2279] The section satisfies the geometrical limits of BS EN 1993-1-3 Table 5.1 and 5.2(2). Because r/bp > 0.1 for the lips, the rounded corners are allowed for by δ = 0.0194 (Eq. 5.1).

[p2280] Gross: Ag = 250.4 mm², zG = 72.82 mm and Iy,g = 8.2216 × 10⁵ mm⁴.

[p2281] Compression flange and lip:

[p2282] be1 = be2 = 20.04 mm and ceff = 14.68 mm;

[p2283] distortional buckling gives χd = 0.683 (σcr,s = 296 N/mm² after iteration), so the stiffener is taken with tred = 0.656 mm.

[p2284] Web: ψ = −0.914 and ρ = 0.643. The ineffective zone is 27.8 mm long, starting 20.0 mm below the compression flange.

[p2285] Effective properties: Iy,eff = 6.7803 × 10⁵ mm⁴ and Weff,y = 8133 mm³ (compression side). These include the rounded-corner reduction; the sharp-corner values are 7.0539 × 10⁵ mm⁴ and 8461 mm³.

[p2286] C076 — Internal wall stud in compression: two back-to-back lipped channels C150 × 40 × 15 × 1.2, S350GD+Z (ACC_24)

[p2287] Adopted route.

[p2288] BS EN 1993-1-3:2006 + UK NA, with BS EN 1993-1-5 effective widths and BS EN 1993-1-1 6.3.1 for member buckling (via BS EN 1993-1-3 6.2.2–6.2.3).

[p2289] Partial factors are as given: γM0 = γM1 = 1.0, γG = 1.35, γQ = 1.5 (BS EN 1990 6.10, as instructed).

[p2290] Built-up member: the channels are rigidly connected (as stated), so the pair acts as one doubly symmetric I-shaped section. No separate check of the individual channels between connectors (BS EN 1993-1-1 6.4) is needed.

[p2291] Effective section: each channel’s flange/lip stiffeners by 5.5.3.2 (both flanges compressed, kf = 1), and each web treated separately as an internal element (conservative; the webs are not assumed to act as one 2t plate).

[p2292] Rounded corners: the reduction δ of 5.1(4)–(5) applies (r/bp > 0.1 for the lips, as in 2.1).

[p2293] Buckling curves, BS EN 1993-1-3 Table 6.3:

[p2294] curve b about any axis for built-up (back-to-back) open sections, used with fyb. This is at least as conservative as the single-channel entry (y–y: a);

[p2295] curve b for torsional buckling (the z–z curve, 6.2.3(4)).

[p2296] 2.1 ULS compression load

[p2297] Each stud lines up with a floor joist (S = 0.6 m). Design line load per joist (BS EN 1990 Eq. 6.10):

[p2299] The reaction of one simply supported 6.00 m joist is R = qEd L/2 = 3.915 × 6.0/2 = 11.745 kN.

[p2300] Interpretation. A load-bearing internal wall is taken to support joists spanning 6.0 m on both sides, each joist simply supported on the wall. The stud also carries the concentrated load from the upper level and roof:

[p2302] This is the conservative reading of the brief. If the floor bore on one side only, NEd = 18.75 kN, which is also checked below. The self weight of the stud (≈ 0.18 kN at ULS) is negligible and is ignored.

[p2303] 2.2 Gross cross-section properties (built-up section)

[p2304] Geometry and applicability (BS EN 1993-1-3 5.1–5.2). The midline widths are:

[p2305] hp = 150 − 1.2 = 148.8 mm;

[p2306] bp = 40 − 1.2 = 38.8 mm;

[p2307] cp = 15 − 0.6 = 14.4 mm.

[p2308] The applicability checks:

[p2309] b/t = 34.5 ≤ 60, c/t = 12.9 ≤ 50 and h/t = 129.3 ≤ 500 (Table 5.1);

[p2310] c/b = 0.375, within 0.2–0.6 (5.2(2));

[p2311] r/t = 2.59 ≤ 5.

[p2312] r/bp = 0.077 for the flanges but 0.208 > 0.10 for the lips, so the corner reduction is applied:

[p2314] Built-up section (two channels, webs back to back, web midlines 0.6 mm either side of the contact plane):

[p2315] Radii of gyration: iy = 56.60 mm and iz = 18.12 mm. The section is doubly symmetric, so the shear centre coincides with the centroid and i0² = iy² + iz² = 3531 mm².

[p2316] Iw is from the sectorial coordinates of the I-shaped midline with the pole at the centroid. At a flange tip ω = (hp/2)(bp + 0.6) = 2931 mm², rising to 3499 mm² at the lip end; the inward-turned lips increase Iw.

[p2317] IT conservatively ignores composite action of the joined webs. With the webs acting as one 2t plate, IT = 731 mm⁴; this changes nothing below, because torsional buckling does not govern.

[p2318] 2.3 Effective cross-section properties for compression

[p2319] All values are for one channel, with σcom,Ed = fyb/γM0 = 350 N/mm² and ε = √(235/350) = 0.8194.

[p2320] Flange + lip, Step 1 (assuming full support from the stiffener):

[p2321] Flange (kσ = 4): λ̄p,b = (38.8/1.16)/(28.4 × 0.8194 × 2) = 0.7187, so ρ = 0.9655 and be2 = 18.73 mm.

[p2322] Lip: bp,c/bp = 14.4/38.8 = 0.371 > 0.35, so by Eq. (5.13c):

[p2324] This gives λ̄p,c = 0.7107 ≤ 0.748, so ρ = 1.0 and ceff = 14.4 mm (lip fully effective).

[p2325] Step 2 — distortional buckling (5.5.3.2).

[p2326] Stiffener: As = 38.43 mm² and Is = 780.6 mm⁴. b1 = 33.51 mm from the web–flange junction to the stiffener centroid.

[p2327] Both flanges are in compression with equal stiffeners, so kf = As2/As1 = 1 and b2 = b1. With hw = hp = 148.8 mm, Eq. (5.10b) gives:

[p2333] Step 3 — iteration (5.5.3.2(10)). With σcom = χd fyb, the flange becomes fully effective (λ̄p,red = 0.6293 ≤ 0.673, so be2 = bp/2 = 19.4 mm) and the lip remains fully effective. Repeating Step 2 gives:

[p2334] As = 39.21 mm², Is = 788.2 mm⁴, b1 = 33.23 mm, K1 = 0.3180 N/mm²;

[p2335] σcr,s = 370.1 N/mm², λ̄d = 0.9725 and χd = 0.7669 (converged after 2 refinements).

[p2336] The stiffener thickness is reduced to tred = χd t = 0.8896 mm (Eq. 5.17, 5.5.3.2(12)).

[p2337] Web (internal element, ψ = 1, kσ = 4):

[p2341] Effective area.

[p2345] The built-up effective section is doubly symmetric, so its centroid does not shift: eN = 0, and there is no additional moment (BS EN 1993-1-3 6.1.3(3)).

[p2346] 2.4 Cross-section resistance (BS EN 1993-1-3 6.1.3)

[p2347] Aeff < Ag, so:

[p2350] 2.5 Member buckling resistance

[p2351] The stud is pinned at both ends with no intermediate restraint: Lcr,y = Lcr,z = 3.0 m. For torsional buckling, the ends are prevented from twisting and free to warp, so lT = 3.0 m. Elastic critical forces use the gross properties (BS EN 1993-1-1 6.3.1.2; BS EN 1993-1-3 6.2.3(5)):

[p2354] The section is doubly symmetric, so there is no flexural–torsional coupling. Reduction factors use λ̄ = √(Aeff fyb/Ncr) and curve b (α = 0.34):

[p2355] Minor-axis flexural buckling governs:

[p2357] Sensitivity to the floor arrangement.

[p2358] Floor bearing on one side only: NEd = 18.75 kN, utilisation 0.54.

[p2359] Joists continuous over the wall (two equal spans, central reaction 1.25 qEd L): NEd = 36.4 kN, utilisation 1.05. The stud would then be inadequate, so continuous joists over this wall are excluded by the adopted interpretation.

[p2360] Conclusions

[p2361] ULS axial force: NEd = 30.49 kN (joists from both sides plus Q = 7 kN).

[p2362] Built-up section: Ag = 580.1 mm² and Aeff = 319.0 mm². Distortional buckling of the edge stiffeners gives χd = 0.767. The webs are slender (ρ = 0.334).

[p2363] Cross-section: Nc,Rd = 111.6 kN (0.27).

[p2364] Member: minor-axis flexural buckling governs with χz = 0.309 and Nb,Rd = 34.5 kN. The utilisation is 0.88, or 0.54 if the floor bears on one side only.

[p2365] The back-to-back stud C150 × 40 × 15 × 1.2 in S350GD+Z is adequate, provided the floor joists are simply supported on the wall.

[p2366] C078 — Portal-frame column in compression and bending: two back-to-back lipped channels C350 × 96 × 32 × 3, S350GD+Z (ACC_24)

[p2367] Adopted route.

[p2368] BS EN 1993-1-3:2006 + UK NA:

[p2369] effective sections by 5.5.2 and 5.5.3.2;

[p2370] cross-section under N + M by 6.1.9 (Eq. 6.25);

[p2371] member stability by 6.2.2–6.2.5, using BS EN 1993-1-1 6.3.1, 6.3.2.2 and 6.3.3 with the Annex B (Method 2) interaction factors.

[p2372] The alternative interaction of BS EN 1993-1-3 Eq. (6.36) is also evaluated.

[p2373] Partial factors are as given: γM0 = γM1 = 1.0; γG = 1.35, γQ = 1.5.

[p2374] The channels are rigidly connected, so the pair acts as one doubly symmetric I-shaped section.

[p2375] Buckling curves (BS EN 1993-1-3 Table 6.3; 6.2.3(4); 6.2.4(1)): curve b for flexural buckling about any axis (built-up section), for torsional buckling, and for lateral–torsional buckling.

[p2376] 2.1 ULS frame loading

[p2377] Snow-leading combination of the stated load case (BS EN 1990 Eq. 6.10). The loads are those on the 4.0 m bay:

[p2379] The self weight of the frame members is added by the analysis program, factored by γG. For this column it is 0.542 kN/m, or 0.731 kN/m at ULS.

[p2380] The analysis gives the design actions at the governing column section (top of the column, at the eaves): NEd = 44.82 kN (compression) and My,Ed = 68.95 kNm. The column base is pinned, so the moment varies linearly from 0 at the base to 68.95 kNm at the eaves.

[p2381] 2.2 Gross cross-section properties

[p2382] Midline dimensions (per channel):

[p2383] hp = 350 − 3 = 347.0 mm;

[p2384] bp = 96 − 3 = 93.0 mm;

[p2385] cp = 32 − 1.5 = 30.5 mm.

[p2386] Applicability (BS EN 1993-1-3 5.1–5.2):

[p2387] b/t = 32.4 ≤ 60, c/t = 10.8 ≤ 50 and h/t = 118.2 ≤ 500 (Table 5.1);

[p2388] c/b = 0.333, within 0.2–0.6 (5.2(2));

[p2389] r/t = 1.01 ≤ 5;

[p2390] r/bp = 0.0086 (web), 0.0323 (flanges) and 0.0984 (lips), all ≤ 0.10.

[p2391] So the rounded corners may be neglected for resistance (5.1(3)). For stiffness they must be included (5.1(4)), so Ncr and Mcr use the gross properties reduced by:

[p2393] iy = 133.1 mm, iz = 43.0 mm and i0² = iy² + iz² = 19561 mm² (shear centre = centroid).

[p2394] 2.3 Effective cross-section properties

[p2395] All values are for one channel; the built-up values are twice these. ε = 0.8194.

[p2396] (a) Axial compression (both flanges compressed).

[p2397] Flange: λ̄p = (93/2.96)/(28.4 × 0.8194 × 2) = 0.6751, so ρ = 0.9986 (practically fully effective).

[p2398] Lip: bp,c/bp = 0.328 ≤ 0.35, so kσ = 0.5, λ̄p = 0.6262 and ρ = 1.

[p2399] Edge stiffener: As = 227.7 mm², Is = 19771 mm⁴ and b1 = 78.99 mm. Spring stiffness by Eq. (5.10b) with kf = 1: K1 = 0.4000 N/mm².

[p2402] The iteration (5.5.3.2(10)) makes the flange fully effective and converges to χd = 0.7549, so tred = 2.2346 mm.

[p2403] Web (ψ = 1, kσ = 4): λ̄p = (347/2.96)/(28.4 × 0.8194 × 2) = 2.5188 and ρ = (λ̄p − 0.22)/λ̄p² = 0.3623, so beff = 125.7 mm (2 × 62.9 mm).

[p2406] Aeff/Ag = 0.564. The section is doubly symmetric, so eN,y = eN,z = 0 and ΔMEd = 0 (6.1.3(3), 6.1.9(2)).

[p2407] (b) Major-axis bending (one flange in compression).

[p2408] Edge stiffener of the compression flange: kf = 0 (the other flange is in tension), so K1 = 0.5630 N/mm², σcr,s = 424.6 N/mm² and λ̄d = 0.9079. The first estimate is χd = 0.8136; the iteration converges to χd = 0.8135, so tred = 2.4079 mm.

[p2409] Neutral axis with the effective compression flange and gross web: zc = 177.65 mm from the compression-flange midline.

[p2414] Effective web zones: beff = ρzc = 150.1 mm, with be1 = 0.4beff = 60.0 mm (next to the flange) and be2 = 0.6beff = 90.1 mm (next to the neutral axis). The ineffective zone, between z = 60.0 and 87.6 mm, is 27.5 mm long.

[p2415] Final effective section (one channel): neutral axis at zc = 182.83 mm, Iy,eff = 2.9262 × 10⁷ mm⁴.

[p2418] 2.4 Cross-section resistance (BS EN 1993-1-3 6.1.9, Eq. 6.25)

[p2419] Nc,Rd = Aeff fyb/γM0 = 1983 × 350 × 10⁻³ = 694.1 kN (6.1.3).

[p2420] Mcy,Rd,com = Weff,y fyb/γM0 = 320108 × 350 × 10⁻⁶ = 112.04 kNm (6.1.4.1).

[p2423] 2.5 Member buckling resistance

[p2424] Flexural and torsional buckling. Lcr,y = Lcr,z = lT = 4.00 m, as prescribed. NRk = Aeff fyb = 694.1 kN.

[p2428] Lateral–torsional buckling (6.2.4; BS EN 1993-1-1 6.3.2.2, curve b, αLT = 0.34). As prescribed, the 4.0 m member is idealised as simply supported (k = kw = 1) under a uniformly distributed load applied at the shear centre (zg = 0), so C1 = 1.127 (NCCI SN003):

[p2435] Interaction (BS EN 1993-1-1 Eq. 6.61 and 6.62; Annex B, Table B.2: member susceptible to torsional deformation; Class 4, so the Class 3 expressions are used with effective properties).

[p2436] ΔMy,Ed = 0.

[p2437] ny = NEd/(χy NRk/γM1) = 0.0668; nz = NEd/(χmin NRk/γM1) = 0.0988, where χmin = min(χz, χT).

[p2438] Equivalent uniform moment factors (Table B.3):

[p2439] Between the pinned base and the laterally restrained eaves, the moment diagram is linear with ψ = 0, so CmLT = 0.6 + 0.4ψ = 0.6.

[p2440] For in-plane buckling, the unbraced portal frame has a sway mode, for which the Table B.3 note requires Cmy = 0.9. This value is adopted; Cmy = 0.6 (non-sway) is given for comparison.

[p2441] The factors are kyy = Cmy(1 + 0.6λ̄y ny) ≤ Cmy(1 + 0.6ny) and kzy = 1 − 0.05λ̄z nz/(CmLT − 0.25) ≥ 1 − 0.05nz/(CmLT − 0.25). For Cmy = 0.9:

[p2446] Alternative simplified check (BS EN 1993-1-3 6.2.5(2), Eq. 6.36), with Nb,Rd = min(χ)NRk/γM1 = 453.8 kN:

[p2449] Eq. (6.36) is permitted as an alternative to the 6.2.5(1) route, not as an additional requirement. Its fixed exponents ignore the favourable moment gradient and the low axial ratio, so here it is more conservative than the Method 2 interaction, and it is not satisfied. The verification therefore rests on the BS EN 1993-1-1 6.3.3 route above, which is satisfied with a margin of about 6 %.

[p2450] Conclusions

[p2451] ULS frame load: qEd = 7.08 kN/m, plus the factored self weight. At the governing section NEd = 44.82 kN and My,Ed = 68.95 kNm.

[p2452] Effective properties of the built-up section: Aeff = 1983 mm² (χd = 0.755; web ρ = 0.362) and Weff,y = 320108 mm³ (χd = 0.813).

[p2453] Cross-section (Eq. 6.25): 0.68.

[p2454] Member:

[p2455] lateral–torsional buckling governs the bending term (Mcr = 171.6 kNm, χLT = 0.720, Mb,Rd = 80.61 kNm);

[p2456] the interaction gives 0.85 (Eq. 6.61, sway Cmy = 0.9) and 0.94 (Eq. 6.62, governing).

[p2457] The built-up column 2 × C350 × 96 × 32 × 3 in S350GD+Z is adequate, verified by the BS EN 1993-1-1 6.3.3 interaction.

[p2458] The margin is small (out-of-plane interaction 0.94). The simplified alternative Eq. (6.36) of BS EN 1993-1-3 would not verify the member (1.04). Any increase in the eaves moment, or a less favourable Mcr than the prescribed UDL idealisation, should be reviewed.

[p2459] C085 — Truss diagonal AB in tension: pair of equal-leg angles in S235, welded or bolted end joints (ACC_26)

[p2460] Adopted route.

[p2461] First-generation Eurocodes with the CEN recommended values (European design basis, as instructed): EN 1993-1-1 6.2.3 (tension) and EN 1993-1-8 (joints).

[p2462] EN 1993-1-8 4.13: angles welded through one leg.

[p2463] EN 1993-1-8 3.10.3: angles bolted through one leg, reduction factors β (Table 3.8).

[p2464] Partial factors (EN 1993-1-1 6.1 and EN 1993-1-8 Table 2.1, recommended): γM0 = 1.00 and γM2 = 1.25.

[p2465] S235 (EN 1993-1-1 Table 3.1, t ≤ 40 mm): fy = 235 N/mm² and fu = 360 N/mm².

[p2466] Each angle is connected through one leg, and the pair shares the axial force equally (NEd/2 = 110 kN per angle).

[p2467] Section areas from EN 10056-1: L50 × 50 × 5, A = 4.80 cm²; L60 × 60 × 6, A = 6.91 cm².

[p2468] 2.1 Welded alternative — 2 L50 × 50 × 5

[p2469] The connected leg is welded along both longitudinal edges and across the end. For an equal-leg angle welded through one leg, the effective area for the eccentric connection may be taken as the gross area (EN 1993-1-8 4.13(2)). There are no holes, so Nt,Rd = Npl,Rd (EN 1993-1-1 6.2.3(2)(a)):

[p2472] The welded alternative with 2 L50 × 50 × 5 is adequate. The weld group itself is outside the stated scope.

[p2473] 2.2 Initial bolted alternative — 2 L50 × 50 × 5

[p2474] Two bolts in one line on the connected leg: d0 = 18 mm, p1 = 100 mm and e1 = 50 mm. Spacing is within EN 1993-1-8 Table 3.3: e1 = 50 ≥ 1.2d0 = 21.6 mm and p1 = 100 ≥ 2.2d0 = 39.6 mm.

[p2475] Gross section (EN 1993-1-1 Eq. 6.6): Npl,Rd = 225.6 kN, as in 2.1.

[p2476] Effective net section (EN 1993-1-8 3.10.3(2), Eq. 3.12, two bolts).

[p2477] Pitch limits: 2.5d0 = 45 mm and 5.0d0 = 90 mm. p1 = 100 mm ≥ 5.0d0, so β2 = 0.7 (Table 3.8).

[p2478] Anet = A − d0t = 480 − 18 × 5 = 390 mm² per angle.

[p2481] Nt,Rd = min(Npl,Rd; Nu,Rd) = 157.2 kN < 220 kN, so the initial bolted alternative is not adequate. The eccentric one-leg bolted connection, through β2, controls.

[p2482] 2.3 Revised bolted alternative — 2 L60 × 60 × 6

[p2483] The bolt arrangement is unchanged, so β2 = 0.7 still applies (p1 ≥ 5d0).

[p2484] Gross section:

[p2486] Effective net section, with Anet = 691 − 18 × 6 = 583 mm² per angle:

[p2489] Governing resistance and ductility.

[p2490] Net-section fracture governs: Nu,Rd/Npl,Rd = 0.724 < 1.0.

[p2491] So under increasing load the member would fracture at the bolt holes before the gross section yields along the member length. The member resistance is therefore not ductile.

[p2492] This is acceptable for the static design of this truss. It would not satisfy EN 1993-1-1 6.2.3(3), which requires Nu,Rd ≥ Npl,Rd where ductile behaviour is required (for example a dissipative member in capacity design). Meeting that requirement would need a larger net area or a lower β penalty (more bolts or a different connection), or the welded detail, which has no holes.

[p2493] Conclusions

[p2494] C086 — Inner column E-3 at base level: HEB 340 in S355 under axial compression (ACC_24)

[p2495] Adopted route.

[p2496] BS EN 1993-1-1:2005 with the UK National Annex:

[p2497] classification, Table 5.2;

[p2498] cross-section compression, 6.2.4;

[p2499] flexural buckling, 6.3.1.1–6.3.1.3, with the buckling curves of Table 6.2.

[p2500] γM0 = γM1 = 1.0 (UK NA).

[p2501] The UK NA (NA.2.4) requires fy and fu from the product standard: BS EN 10025-2 for S355.

[p2502] As stated in the brief, bending moments and the associated shear are neglected (braced building, inner column). Torsional and flexural–torsional buckling are not relevant for a doubly symmetric H-section.

[p2503] 2.1 Section properties and classification

[p2504] Section HEB 340 (Euronorm 53 dimensions):

[p2505] h = 340 mm, b = 300 mm, tw = 12 mm, tf = 21.5 mm, r = 27 mm;

[p2506] A = 2btf + (h − 2tf)tw + (4 − π)r² = 17090 mm² (170.9 cm²);

[p2507] iy = 14.65 cm and iz = 7.53 cm (section tables).

[p2508] Material. The thickest element is tf = 21.5 mm, which lies in 16 < t ≤ 40 mm. So fy = 345 N/mm² and fu = 470 N/mm² (BS EN 10025-2, via UK NA NA.2.4).

[p2510] Classification (Table 5.2, compression):

[p2511] Flange outstand: c = (b − tw − 2r)/2 = 117.0 mm, so c/tf = 5.44 ≤ 9ε = 7.43. Class 1.

[p2512] Web (internal part in compression): c = h − 2tf − 2r = 243 mm, so c/tw = 20.25 ≤ 33ε = 27.24. Class 1.

[p2513] The section is Class 1 in compression and fully effective.

[p2514] 2.2 Cross-section compression resistance (6.2.4, Eq. 6.10)

[p2516] 2.3 Member buckling resistance

[p2517] Buckling lengths. As prescribed, LE,y = LE,z = 4.335 m.

[p2518] Buckling curves (Table 6.2): rolled I/H-section with h/b = 1.133 ≤ 1.2 and tf = 21.5 mm ≤ 100 mm, in S355:

[p2519] y–y: curve b (α = 0.34);

[p2520] z–z: curve c (α = 0.49).

[p2522] Both slendernesses exceed 0.2, so buckling must be checked (6.3.1.2(4)). Φ = 0.5[1 + α(λ̄ − 0.2) + λ̄²] and χ = 1/[Φ + √(Φ² − λ̄²)] (Eq. 6.49):

[p2523] Minor-axis buckling governs:

[p2525] 2.4 Overall safety verification

[p2526] The HEB 340 in S355 is adequate for NEd = 3326 kN. Minor-axis flexural buckling governs, with a utilisation of 0.81.

[p2527] For comparison, using fy = 355 N/mm² from BS EN 1993-1-1 Table 3.1 instead of the product-standard value required by the UK NA gives Nb,z,Rd = 4195 kN (0.793).

[p2528] C088 — Beam A–B of a beam–column frame: IPE 450 in S275, bending, shear and lateral–torsional buckling (ACC_26)

[p2529] Adopted route.

[p2530] First-generation Eurocodes with the CEN recommended values (European design basis, as instructed): EN 1993-1-1:2005.

[p2531] γM0 = γM1 = 1.00. S275 (Table 3.1, t ≤ 40 mm): fy = 275 N/mm².

[p2532] Elastic frame analysis. The cross-section is verified by 6.2.5, 6.2.6 and 6.2.8, with shear buckling applicability by EN 1993-1-5 5.1 (η = 1.2).

[p2533] Lateral–torsional buckling by 6.3.2.3 (rolled sections, λ̄LT,0 = 0.4, β = 0.75, curve per Table 6.5). The general case 6.3.2.2 is given for comparison.

[p2534] Mcr is from an elastic critical moment analysis of the beam:

[p2535] fork supports at A and B (lateral bracing by the secondary beams; no lateral-bending or warping restraint, so kz = kw = 1.0, as instructed);

[p2536] the actual moment diagram;

[p2537] the distributed load applied at the top flange.

[p2538] 2.1 Frame analysis

[p2539] Statics.

[p2540] Supports: A is a vertical restraint only (free to slide horizontally), and C is a pin. That gives three reaction components, so the frame is statically determinate. Its elastic internal forces follow from equilibrium alone and do not depend on member stiffness.

[p2541] Horizontal equilibrium: HC = 20 kN, acting to the left.

[p2542] Moments about C (the distributed load resultant is 120 kN at 5 m from A; the 20 kN load at B is 5 m above C):

[p2544] Beam A–B (x from A). The beam has no axial force, because A cannot take a horizontal reaction and the 20 kN load goes into the column.

[p2546] Maximum sagging moment where V = 0, at x = 50/12 = 4.167 m: My,Ed = 104.17 kNm (top flange in compression).

[p2547] Hogging moment at B: MB = 50 × 10 − 6 × 10² = −100.0 kNm. This equals HC × 5 m, which the rigid joint transfers to the column.

[p2548] Shear: VA = 50 kN and VEd,B = −70.0 kN (maximum).

[p2549] 2.2 Section resistance

[p2550] Preliminary bending requirement. For the cross-section alone:

[p2552] The prescribed IPE 450 has Wpl,y = 1702 × 10³ mm³, about 4.5 times this. The extra size is needed for lateral–torsional buckling, because the beam is unrestrained over 10 m and loaded on its top flange (see 2.3).

[p2553] IPE 450 properties: h = 450, b = 190, tw = 9.4, tf = 14.6, r = 21 mm; A = 98.82 cm²; Wpl,y = 1702 cm³; Iz = 1676 cm⁴; IT = 66.87 cm⁴; Iw = 791.0 × 10³ cm⁶. ε = √(235/275) = 0.9244.

[p2554] Classification (Table 5.2):

[p2555] Flange: c = (190 − 9.4 − 2 × 21)/2 = 69.3 mm, so c/tf = 4.75 ≤ 9ε = 8.32. Class 1.

[p2556] Web in bending: c = 450 − 2 × 14.6 − 2 × 21 = 378.8 mm, so c/tw = 40.30 ≤ 72ε = 66.56. Class 1.

[p2557] The section is Class 1, so plastic resistance applies:

[p2559] Shear resistance (6.2.6):

[p2561] This is not less than ηhwtw = 1.2 × 420.8 × 9.4 = 4747 mm².

[p2564] Shear buckling applicability (6.2.6(6), EN 1993-1-5 5.1(2)): hw/tw = 420.8/9.4 = 44.77 ≤ 72ε/η = 55.46. No shear buckling check is required.

[p2565] Effect of shear on bending (6.2.8(2)):

[p2566] The largest shear (70 kN at B) is 0.087 Vpl,Rd < 0.5Vpl,Rd, so there is no reduction of the moment resistance, at B or anywhere else.

[p2567] At the maximum-moment section, V = 0.

[p2568] 2.3 Lateral–torsional buckling

[p2569] Elastic critical moment. Segment A–B, L = 10 m, fork supports at A and B (kz = kw = 1.0).

[p2570] Moment diagram: 0 at A, +104.17 kNm at x = 4.17 m, and −100.0 kNm at B.

[p2571] Loading: pEd = 12 kN/m acting at the top flange, zg = +h/2 = 225 mm above the shear centre (destabilising).

[p2572] The critical load factor αcr of the whole load system was found by an elastic flexural–torsional buckling analysis: a Vlasov beam finite-element model with 100 elements, the energy terms EIz u″², GIT φ′², EIw φ″², the M u″φ coupling and the load-height term. The model was checked against closed-form results: it reproduces the uniform-moment solution exactly, and C1 = 1.13 / C2 = 0.45 for a uniformly distributed load. The results are:

[p2573] αcr = 1.2882, so Mcr = αcr My,Ed = 134.2 kNm at the maximum-moment section (the critical hogging moment at B is 128.8 kNm).

[p2574] For traceability with the 3-factor formula: the same analysis with the load at the shear centre gives Mcr = 188.9 kNm. This corresponds to an equivalent C1 = 188.9/156.6 = 1.207, where π²EIz/L²·√(Iw/Iz + L²GIT/(π²EIz)) = 156.6 kNm. The top-flange result then corresponds to C2 = 0.699 with zg = 225 mm.

[p2575] Reduction factor (6.3.2.3, rolled I-section, h/b = 2.37 > 2, so curve c, αLT = 0.49; λ̄LT,0 = 0.4, β = 0.75; f = 1.0 conservatively, since Table 6.6 has no kc for this moment diagram):

[p2581] For comparison, the general case (6.3.2.2, curve b, α = 0.34) gives χLT = 0.2364, Mb,Rd = 110.6 kNm and a utilisation of 0.942. It is also satisfied.

[p2582] Governing mechanism. Lateral–torsional buckling governs the design of beam A–B:

[p2583] LTB: utilisation 0.80 (with 6.3.2.3);

[p2584] cross-section bending: 0.22;

[p2585] shear: 0.09.

[p2586] The slenderness is high (λ̄LT = 1.87) because the beam is unrestrained over 10 m and loaded on its compression (top) flange. Applying the load at the shear centre would raise Mcr by 189/134 − 1 ≈ 41 %.

[p2587] Conclusions

[p2588] Frame (statically determinate): VA = 50 kN, VC = 70 kN, HC = 20 kN. Beam: My,Ed = 104.17 kNm (sagging, at x = 4.17 m), MB = −100 kNm and VEd = 70 kN at B.

[p2589] IPE 450 S275 is Class 1. Mc,Rd = 468.1 kNm and Vpl,Rd = 807.3 kN. Shear buckling and shear–bending interaction are not relevant.

[p2590] LTB: Mcr = 134.2 kNm (top-flange load, forks at A and B), λ̄LT = 1.868, χLT = 0.277 and Mb,Rd = 129.6 kNm (utilisation 0.80). LTB is the governing mechanism.

[p2591] The IPE 450 in S275 is adequate for beam A–B.

[p2592] C091 — Interior stainless steel CHS column 159 × 4, grade 1.4401, pinned ends (ACC_26)

[p2593] Adopted route.

[p2594] Design Manual for Structural Stainless Steel, Third Edition (Euro Inox/SCI, 2006; “DM3”), which implements EN 1993-1-4:2006:

[p2595] partial factors, DM3 Table 2.1;

[p2596] material, DM3 Table 3.1 and Section 3.2.4;

[p2597] classification, DM3 Section 4.3, Table 4.2;

[p2598] cross-section compression, DM3 Section 4.7;

[p2599] flexural buckling, DM3 Section 5.3, with α and λ̄0 from the member-buckling table (EN 1993-1-4 Table 5.3).

[p2600] γM0 = γM1 = 1.10 (DM3 Table 2.1).

[p2601] The column is simply supported (pinned at the base, laterally restrained but free to move vertically at the top), so the buckling length is Lcr = l = 3.50 m about every axis.

[p2602] A CHS cannot buckle torsionally or by local–overall interaction at this d/t; the brief states the action is pure axial compression.

[p2603] 2.1 Properties and classification

[p2604] Material (DM3 Table 3.1, grade 1.4401). The welded tube is formed from strip of t = 4 mm. The product form (cold or hot rolled strip) is not stated, so the lower minimum proof strength is adopted: fy = 220 N/mm², the value for hot rolled strip (H) and plate (P); fu = 530 N/mm². The cold rolled strip value (fy = 240 N/mm²) is shown as a sensitivity in 2.3. E = 200 000 N/mm² (DM3 Section 3.2.4).

[p2607] Geometry (d = 159 mm, t = 4 mm):

[p2610] So i = √(I/A) = 54.82 mm.

[p2611] Classification (DM3 Table 4.2, tubular sections in compression):

[p2613] For reference, the Class 2 limit is 70ε² = 71.2 and the Class 3 limit 90ε² = 91.6. The gross area is fully effective.

[p2614] 2.2 Cross-section compression resistance (DM3 Section 4.7, Class 1–3)

[p2617] 2.3 Flexural buckling (DM3 Section 5.3)

[p2618] Elastic critical load (pinned–pinned, Lcr = 3500 mm):

[p2620] Non-dimensional slenderness (Class 1–3):

[p2622] Buckling curve. For hollow sections (welded and seamless), α = 0.49 and λ̄0 = 0.40 (DM3 member-buckling table; EN 1993-1-4 Table 5.3). λ̄ > λ̄0, so buckling must be considered.

[p2627] Sensitivity. With the cold rolled strip strength fy = 240 N/mm², Nb,Rd = 340.7 kN (0.734).

[p2628] Conclusions

[p2629] Grade 1.4401: fy = 220 N/mm², E = 200 000 N/mm², ε = 1.009. The 159 × 4 CHS (d/t = 39.75) is Class 1 in compression.

[p2630] Nc,Rd = 389.6 kN (0.64). Ncr = 943 kN and λ̄ = 0.674; with α = 0.49 and λ̄0 = 0.40, χ = 0.823 and Nb,Rd = 320.7 kN (0.78). Flexural buckling governs.

[p2631] The 159 × 4 CHS in 1.4401 is adequate for NEd = 250 kN.

[p2632] C094 — Stainless steel angle bolted to a gusset: 100 × 100 × 10 angle, 8 M16 class 50 bolts, grade 1.4401 (ACC_26)

[p2633] Adopted route.

[p2634] Design Manual for Structural Stainless Steel, Third Edition (DM3, 2006), which implements EN 1993-1-4:2006. DM3 refers to EN 1993-1-8 for joint rules not modified for stainless steel. The sources are:

[p2635] partial factors, DM3 Table 2.1;

[p2636] material, DM3 Table 3.1;

[p2637] bolted connections, DM3 Section 6.2 (EN 1993-1-4 6.2, with EN 1993-1-8 3.4.1, 3.5, 3.6.1, 3.7, 3.10.2, 3.10.3).

[p2638] Stainless-specific rules:

[p2639] net-section factor kr in place of 0.9;

[p2640] reduced ultimate strength fu,red for bearing;

[p2641] α = 0.5 for bolt shear through the threads;

[p2642] austenitic bolts of property class 50 treated like grade 4.6 bolts.

[p2643] Category A bearing-type joint (EN 1993-1-8 3.4.1): FEd ≤ Fv,Rd and FEd ≤ Fb,Rd per bolt.

[p2644] The eight bolts share the load equally.

[p2645] Geometry adopted (x measured from the near edge of the gusset, in the direction away from the angle’s free length):

[p2646] Bolts at x = 30, 60, …, 240 mm, alternating between the two rows. The rows are 35 mm apart: the toe-side row is 25 mm from the free edge (toe) of the connected leg, and the heel-side row is 40 mm from the heel. This puts the bolt nearest the outstanding leg at a clearance suitable for the bolt head.

[p2647] The angle ends 30 mm beyond the last bolt.

[p2648] The gusset widens linearly from 100 mm at x = 0 to 240 mm at x = 240 mm.

[p2649] The brief does not state which row holds the first bolt, so both possibilities are checked wherever it matters.

[p2650] 2.1 Materials and detailing

[p2651] Strengths (DM3 Table 3.1; angle and gusset are t = 10 mm, taken as hot rolled plate P, the lowest fu of the 1.4401 product forms):

[p2652] fy = 220 N/mm² and fu = 520 N/mm².

[p2653] Bolts, EN ISO 3506-1, property class 50: fub = 500 N/mm² and fyb = 210 N/mm²; M16 with As = 157 mm² and d0 = 18 mm.

[p2654] Reduced ultimate strength for bearing (EN 1993-1-4 6.2, Eq. 6.1):

[p2656] Resistance factors (DM3 Table 2.1): γM0 = 1.10 (yielding) and γM2 = 1.25 (net-section fracture, bolts, bearing).

[p2657] Spacing and edge distances (EN 1993-1-8 Table 3.3, as adopted by DM3 Section 6.2):

[p2658] 2.2 Angle resistance

[p2659] Gross yielding. A = 19.2 cm² (100 × 100 × 10 angle):

[p2661] Net-section fracture. This is checked at the first bolts, where the angle carries the full load.

[p2662] Straight section through one hole: Anet = 1920 − 18 × 10 = 1740 mm².

[p2663] Staggered section through two holes (s = 30 mm, p = 35 mm; EN 1993-1-1 6.2.2.2(4)):

[p2665] Stainless net-section factor (EN 1993-1-4 / DM3 6.2), with r = 2/8 bolts in the section and u = min(2e2; p2) = 35 mm:

[p2667] The angle is connected through one leg by three or more bolts, so EN 1993-1-8 3.10.3(2) Eq. (3.13) applies. With the stagger, consecutive bolts are 30 mm apart along the member, which is ≤ 2.5d0 = 45 mm, so β3 = 0.5 (Table 3.8). This is conservative compared with using the 60 mm row pitch.

[p2669] Block tearing (EN 1993-1-8 3.10.2(3)). The leg is connected eccentrically, so:

[p2671] The block lies between the heel-side row (shear plane, to the end of the angle) and the toe (tension plane).

[p2672] First bolt in the heel-side row:

[p2673] Ant = 10(60 − 9) = 510 mm²;

[p2674] Anv = 10(240 − 3.5 × 18) = 1770 mm²;

[p2675] so Veff,2,Rd = 310.5 kN.

[p2676] First bolt in the toe-side row:

[p2677] straight tension plane through the first hole: Ant = 10(60 − 18) = 420 mm² and Anv = 10(240 − 4 × 18) = 1680 mm², giving 281.3 kN;

[p2678] stepped plane toe → hole 1 → hole 2, including the stagger term s²/4p: Ant = 10(16 + 17 + 6.43) = 394 mm² and Anv = 10(210 − 3.5 × 18) = 1470 mm², giving 251.8 kN.

[p2679] The least angle block-tearing resistance is 251.8 kN.

[p2680] 2.3 Gusset resistance

[p2681] Gross yielding. The full load is carried beyond the last bolt, where w = 240 mm:

[p2683] Net-section fracture. At a section through bolt k (x = 30k), the gusset carries the share k/8 of the load, conservatively including bolt k. The width is w(x) = 100 + 140x/240. kr = 1.0, as for the angle (u = p2 = 35 mm).

[p2684] Two sections are checked at each bolt:

[p2685] straight: Anet = t(w − d0);

[p2686] staggered, with bolt k − 1: Anet = t(w̄ − 2d0 + s²/4p).

[p2687] The joint load at which each section fractures is Nj = (kr Anet fu/γM2) × 8/k. In the table, subscript s denotes the straight section and z the staggered one; areas are in mm², forces in kN and x, w in mm.

[p2688] Critical section (k = 8, full load, widest part): Anet = 2017 mm² on the staggered path, so Nu,Rd = 839.0 kN. The straight path gives 923.5 kN.

[p2689] The intermediate sections are narrower but carry less load. None is more critical, so the least joint load for gusset net fracture is 839.0 kN.

[p2690] Block tearing (concentric, Veff,1,Rd). The bolt group tears out towards the near edge:

[p2691] shear along both rows: Anv = 10[(240 − 3.5 × 18) + (210 − 3.5 × 18)] = 3240 mm²;

[p2692] tension between the rows at the far end, staggered: Ant = 10(35 − 18 + 6.43) = 234 mm².

[p2695] 2.4 Bolts and bearing

[p2696] Bolt shear (single shear, shear plane through the threads; EN 1993-1-4 6.2, α = 0.5):

[p2699] Bearing (EN 1993-1-8 Table 3.4 with fu,red; the angle and gusset are both 10 mm, so the two plies differ only in end distances).

[p2700] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.189; 1.022; 2.5) = 1.022. The 35 mm spacing between the staggered rows governs.

[p2701] αb = min(αd; fub/fu = 0.962; 1.0), with αd as follows:

[p2702] end bolt (last bolt in the angle, towards its end; first bolt in the gusset, towards its edge), e1 = 30 mm: αd = 30/54 = 0.556;

[p2703] the other bolt next to an end, whose nearest hole in its own row is on the other side, so e1 = 60 mm: αd = 60/54 = 1.111, and αb = 0.962;

[p2704] inner bolts, p1 = 60 mm: αd = 60/54 − 0.25 = 0.861.

[p2706] This gives 30.68 kN (end bolts, e1 = 30 mm), 47.55 kN (inner bolts) and 53.09 kN (the bolt next to an end with e1 = 60 mm).

[p2707] Group (EN 1993-1-8 3.7(1)). Fv,Rd = 31.40 kN is less than Fb,Rd for most bolts, so the group resistance is n × the smallest individual resistance:

[p2709] This governs both plies, since the end bolts of the angle and of the gusset are identical.

[p2710] 2.5 Joint resistance

[p2711] The design resistance of the joint is the least component resistance:

[p2713] It is governed by bearing at the end bolts (e1 = 30 mm, k1 limited by the 35 mm row spacing). Next come bolt shear (251.2 kN) and, if the first bolt is in the toe-side row, block tearing of the angle (251.8 kN). The three modes are within 3 % of each other.

[p2714] Conclusions

[p2715] Materials: 1.4401 with fy = 220 and fu = 520 N/mm² (fu,red = 422 N/mm²); class 50 bolts with fub = 500 N/mm²; γM0 = 1.10 and γM2 = 1.25. All spacings comply with EN 1993-1-8 Table 3.3, including the staggered-row rule.

[p2716] Angle: Npl,Rd = 384 kN, Nu,Rd = 338 kN (β3 = 0.5, kr = 1.0), block tearing ≥ 252 kN.

[p2717] Gusset: Npl,Rd = 480 kN, critical net section 839 kN (intermediate sections not critical), block tearing 472 kN.

[p2718] Bolts: shear 8 × 31.4 = 251 kN; bearing group 245 kN.

[p2719] Design resistance of the joint ≈ 245 kN, governed by bolt bearing.

[p2720] C095 — Stainless steel plate girder in shear, grade 1.4462: web 500 × 4, flanges 200 × 12, stiffeners at 1250 mm (ACC_26)

[p2721] Adopted route.

[p2722] Design Manual for Structural Stainless Steel, Third Edition (DM3, 2006), which implements EN 1993-1-4:2006 and refers to EN 1993-1-5 for plated elements:

[p2723] partial factors, DM3 Table 2.1: γM0 = γM1 = 1.10;

[p2724] material, DM3 Table 3.1 and Section 3.2.4;

[p2725] classification and effective widths, DM3 Sections 4.3–4.4 (Table 4.2, Eq. 4.1a, 4.1c, 4.2);

[p2726] shear and stiffeners, DM3 Section 5.4: shear buckling per EN 1993-1-4 5.6 with χw, η = 1.20 and the stainless flange-contribution length c; transverse stiffeners per EN 1993-1-4 5.7 / EN 1993-1-5 9;

[p2727] shear–bending interaction, EN 1993-1-5 7.1.

[p2728] The girder is simply supported, spans 2.5 m and carries 440 kN at mid-span on the top flange. The top flange is laterally restrained, so lateral–torsional buckling is excluded.

[p2729] Double-sided 12 × 98 stiffeners are fitted at both supports and under the load. Each web panel is therefore a = 1250 mm long and hw = 500 mm deep.

[p2730] 2.1 Actions and classification

[p2731] Design effects. RA = RB = VEd = 440/2 = 220 kN throughout each panel, and MEd = 440 × 2.5/4 = 275 kNm at mid-span. Self weight (≈ 0.53 kN/m) is not part of the stated loading and is negligible.

[p2732] Material (DM3 Table 3.1, 1.4462, hot rolled plate P, t ≤ 75 mm): fy = 460 N/mm², fu = 640 N/mm²; E = 200 000 N/mm².

[p2734] Classification (DM3 Table 4.2, welded section). Outstand widths are measured from the weld toe; the weld leg is √2 × 4 = 5.66 mm.

[p2735] Flange outstand:

[p2736] c = (200 − 4)/2 − 5.66 = 92.34 mm, so c/t = 7.695;

[p2737] the limits are 9.0ε = 6.28, 9.4ε = 6.56 and 11.0ε = 7.673;

[p2738] c/t exceeds the Class 3 limit by only 0.3 %, so the flange is Class 4. Its effective width (kσ = 0.43, Eq. 4.1c): λ̄p = 0.5924, ρ = 0.9985. The reduction is negligible: 3.4 mm² is lost from the compression flange.

[p2739] Web in bending: c = 500 − 2 × 5.66 = 488.7 mm, so c/t = 122.2 > 74.8ε = 52.2. The web is Class 4.

[p2740] The cross-section is therefore Class 4.

[p2741] 2.2 Shear buckling resistance (DM3 5.4; EN 1993-1-4 5.6; EN 1993-1-5 5)

[p2742] Need for a check. With the stiffeners, a/hw = 2.5 ≥ 1, so:

[p2744] hw/tw = 125 > (31/η)ε√kτ = 44.1, so the shear buckling resistance must be determined. The supports carry the required transverse stiffeners.

[p2745] Web contribution.

[p2749] Flange contribution (EN 1993-1-5 5.4 with the stainless c of EN 1993-1-4).

[p2750] bf = 200 mm ≤ 2 × 15εtf + tw = 255 mm, so the full flange width counts.

[p2751] The contribution length is:

[p2754] Flanges-only resistance: Mf,Rd = bf tf fyf (hw + tf)/γM0 = 200 × 12 × 460 × 512/1.10 = 513.9 kNm.

[p2755] The moment varies from 0 at the support to 275 kNm at the stiffener under the load. Conservatively, the largest moment in the panel, MEd = 275 kNm, is used throughout:

[p2757] Total resistance and upper limit.

[p2761] The web alone (Vbw,Rd = 204.5 kN) is just short of VEd, so the flange contribution is needed. At the supports, where M = 0, Vb,Rd = 240.1 kN (0.916).

[p2762] 2.3 Transverse stiffeners (EN 1993-1-4 5.7; EN 1993-1-5 9.1–9.4)

[p2763] Stiffness of the intermediate stiffener (EN 1993-1-5 9.3.3(3)). a/hw = 2.5 ≥ √2, so:

[p2765] The pair of plates provides, about the web mid-plane:

[p2767] Torsional buckling of the flat stiffener (EN 1993-1-5 9.2.1(8)): IT/Ip = (ts/hs)² ≥ 5.3fy/E requires hs/ts ≤ 9.06. Here 98/12 = 8.17 ✓. The outstand reduction ρ is negligible, as for the flange.

[p2768] Crushing (cross-section resistance at the loaded end; EN 1993-1-4 5.7(3)). The corners are taken as snipped by 6 mm to clear the 4 mm web–flange fillet welds, giving a contact area of 2 × (98 − 6) × 12 = 2208 mm²:

[p2770] This is ≥ 440 kN under the load (0.48) and ≥ 220 kN at the supports (0.24) ✓.

[p2771] Flexural buckling out of the web plane (EN 1993-1-4 5.7(2)–(3): α = 0.49, λ̄0 = 0.2, buckling length ≥ 0.75hw for laterally fixed ends).

[p2772] The effective section includes a web strip of 11εtw = 30.7 mm on each side of the stiffener (one side only at the girder ends, conservatively).

[p2773] The fixed ends are the restrained top flange at the top and the flange/bearing at the bottom.

[p2774] Here λ̄ = (Lcr/i)(1/π)√(fy/E) ≤ λ̄0, so χ = 1. Even with Lcr = hw, λ̄ = 0.139 and χ = 1. The stiffeners are adequate.

[p2775] 2.4 Effective section and bending–shear interaction

[p2776] Effective web (DM3 4.4; EN 1993-1-5 Table 4.1). The stress ratio comes from the effective compression flange and the gross web, giving a neutral axis 262.13 mm below the top fibre:

[p2781] Compressed flat width: bc = 244.5 mm, so beff = ρbc = 130.3 mm.

[p2782] be1 = 0.4beff = 52.1 mm, measured from the weld toe; be2 = 0.6beff = 78.2 mm, measured from the neutral axis.

[p2783] The ineffective zone is 114.2 mm long, 69.8–184.0 mm below the top fibre.

[p2784] Effective properties.

[p2785] Neutral axis at 271.87 mm below the top fibre (gross: 262 mm).

[p2786] Ieff = 3.4662 × 10⁸ mm⁴ (gross 3.5630 × 10⁸ mm⁴).

[p2787] Weff,min = 1.2749 × 10⁶ mm³ (gross Wel = 1.3599 × 10⁶ mm³).

[p2789] Interaction (EN 1993-1-5 7.1, adopted by DM3).

[p2790] η̄3 = VEd/Vbw,Rd = 220/204.5 = 1.076 > 0.5, so the interaction is relevant.

[p2791] Moment resistances: Mpl,Rd = [bf tf(hw + tf) + tw hw²/4]fy/γM0 = 618.4 kNm (flanges plus fully effective web) and Mf,Rd = 513.9 kNm.

[p2792] Applicability. η̄1 = MEd/Mpl,Rd = 0.445 < Mf,Rd/Mpl,Rd = 0.831. The flanges alone resist the full moment, so Eq. (7.1), which applies for η̄1 ≥ Mf,Rd/Mpl,Rd, does not formally govern. The web is fully available for shear, as assumed in 2.2.

[p2793] Conservative evaluation. Eq. (7.1) is evaluated at mid-span, where the maximum moment and maximum shear coincide:

[p2795] Conclusions

[p2796] VEd = 220 kN and MEd = 275 kNm. With 1.4462 (fy = 460 N/mm², ε = 0.698), the section is Class 4: the web is slender and the flange only marginally so (ρ = 0.998).

[p2797] Shear (panel a = 1250 mm): kτ = 5.98, λ̄w = 1.959 and χw = 0.424, so Vbw,Rd = 204.5 kN. With Vbf,Rd = 25.4 kN, Vb,Rd = 229.9 kN (0.96), below the upper limit of 579 kN.

[p2798] Stiffeners: stiffness ✓, crushing 0.48 ✓, flexural buckling 0.40 ✓.

[p2799] Bending: Weff = 1.2749 × 10⁶ mm³, so Mc,Rd = 533 kNm (0.52). Bending–shear interaction is not formally required (η̄1 < Mf,Rd/Mpl,Rd); the conservative evaluation gives 0.67.

[p2800] The trial girder with stiffeners at 1250 mm is adequate in shear. The margin is small (0.96), and the flange contribution is essential.

[p2801] C096 — Refurbished stainless steel plate girder under a new concentrated load, grade 1.4462, no load stiffener (ACC_26)

[p2802] Adopted route.

[p2803] Design Manual for Structural Stainless Steel, Third Edition (DM3, 2006) and EN 1993-1-4:2006: γM0 = γM1 = 1.10 (DM3 Table 2.1); material from DM3 Table 3.1; classification and effective widths from DM3 4.3–4.4.

[p2804] Resistance to the transverse force and its interaction with bending, as instructed: the prEN 1993-1-5:2004 provisions adopted by DM3 — Section 6 (FRd = fyw Leff tw/γM1, with χF = 0.5/λ̄F) and 7.2 (η2 + 0.8η1 ≤ 1.4).

[p2805] Shear buckling of the unstiffened web: EN 1993-1-4 5.6 with η = 1.20. The web has transverse stiffeners at the supports only.

[p2806] The support stiffeners are outside this task.

[p2807] The new load is applied through a 12 mm thick plate bearing on the top flange. The plate’s thickness lies along the span, so the stiff bearing length is ss = 12 mm. No further dispersion is taken.

[p2808] 2.1 Actions and classification

[p2809] Design effects. VEd = 110/2 = 55 kN, constant in each half span, and MEd = 110 × 2.5/4 = 68.75 kNm at mid-span. The concentrated force is FEd = 110 kN, acting at the same section as MEd.

[p2810] Material (1.4462 hot rolled plate): fy = 460 N/mm², fu = 640 N/mm², E = 200 000 N/mm², ε = 0.6975.

[p2811] Classification (welded; weld leg √2 × 4 = 5.66 mm):

[p2812] Flange outstand: c/t = 92.34/12 = 7.695 > 11.0ε = 7.673. Class 4, but only just: ρ = 0.9985, so the reduction is negligible.

[p2813] Web in bending: c/t = 488.7/4 = 122.2 > 74.8ε = 52.2. Class 4.

[p2814] The section is Class 4.

[p2815] 2.2 Resistance to the concentrated force (prEN 1993-1-5:2004, Section 6)

[p2816] The load is applied through the flange and resisted by shear in the web (type (a)). With no stiffener under the load, the panel length is the distance between the support stiffeners, a = 2500 mm.

[p2827] The web can carry the new load without a stiffener, but with little reserve (0.94).

[p2828] 2.3 Effective section and transverse force–bending interaction

[p2829] Effective section (DM3 4.4; EN 1993-1-5 Table 4.1; the same section as before refurbishment):

[p2830] web: ψ = −0.9990, kσ = 23.85, λ̄p = 1.2628, so ρ = 0.772/λ̄p − 0.125/λ̄p² = 0.5330 (Eq. 4.1a);

[p2831] effective zones: beff = 130.3 mm, with be1 = 52.1 mm and be2 = 78.2 mm; the ineffective zone is 114.2 mm, 69.8–184.0 mm below the top fibre;

[p2832] properties: neutral axis 271.87 mm below the top fibre, Ieff = 3.4662 × 10⁸ mm⁴, Weff,min = 1.2749 × 10⁶ mm³.

[p2835] Interaction (prEN 1993-1-5:2004 7.2, adopted by DM3):

[p2837] Each ratio on its own is also ≤ 1.0 ✓.

[p2838] 2.4 Shear resistance (unstiffened web; EN 1993-1-4 5.6, EN 1993-1-5 5)

[p2839] hw/tw = 125 > 72ε/η = 41.9, so shear buckling must be checked. The required support stiffeners are present.

[p2840] For a web with transverse stiffeners at the supports only:

[p2844] Flange contribution. It is conservatively ignored (Vbf,Rd = 0). For information, the panel length a = 2500 mm gives c = 677 mm and Vbf,Rd = 17.5 kN.

[p2847] 2.5 Is a shear–bending interaction check needed?

[p2848] η̄3 = VEd/Vbw,Rd = 55/196.5 = 0.280 ≤ 0.5. By EN 1993-1-5 7.1(1), as adopted by DM3, the bending resistance need not be reduced for shear, so no separate shear–bending interaction verification is required. Bending alone is satisfied with η1 = 0.129.

[p2849] Conclusions

[p2850] VEd = 55 kN and MEd = 68.75 kNm, with FEd = 110 kN through ss = 12 mm. The section is Class 4 (slender web).

[p2851] Concentrated force (prEN 1993-1-5:2004): Fcr = 140.1 kN, ly = 256.9 mm, λ̄F = 1.837, χF = 0.272 and Leff = 69.9 mm, so FRd = 117.0 kN (η2 = 0.94).

[p2852] Interaction: η2 + 0.8η1 = 1.04 ≤ 1.4, with Weff = 1.2749 × 10⁶ mm³ and Mc,Rd = 533 kNm.

[p2853] Shear: Vbw,Rd = 196.5 kN without flange contribution (0.28). Since η̄3 ≤ 0.5, no shear–bending interaction check is needed.

[p2854] The existing girder can resist the new 110 kN load without a load-bearing stiffener. Patch loading of the web governs at 0.94.

[p2855] C002 Generation Level Response

[p2856] Notched 356 × 127 × 33 UKB secondary beam (S275), 5.0 m span — local notch stability and lateral–torsional buckling resistance

[p2857] Design basis. BS EN 1993-1-1:2005 + UK National Annex (UK NA); SCI P358 (simple joints, notched beams); SCI P363 (section properties); NCCI SN003 (elastic critical moment). Partial factors (UK NA, NA.2.15): .

[p2858] 2.1 Section properties

[p2859] 356 × 127 × 33 UKB [SCI P363]:  mm,  mm,  mm,  mm,  mm,  mm,  cm⁴,  cm⁴,  cm³,  cm⁴,  dm⁶  mm⁶.

[p2860] Primary beam 457 × 191 × 82 UKB [SCI P363] (for notch detailing):  mm,  mm,  mm,  mm.

[p2861] Material.  mm, so  N/mm² [BS EN 10025-2, Table 7, via UK NA NA.2.4].  N/mm²,  N/mm² [EN 1993-1-1, 3.2.6(1)].

[p2862] Classification [EN 1993-1-1, Table 5.2]: .

[p2863] Flange outstand:  mm;  → Class 1.

[p2864] Web in bending:  → Class 1.

[p2865] Section is Class 1;  [EN 1993-1-1, 6.3.2.1(3)].

[p2867] 2.2 Local notch stability

[p2868] Notch geometry (supplied): notch depth  mm, notch length  mm, top flange only.

[p2869] Detailing compatibility (P358 practice). The notch must clear the primary-beam flange and root:  mm  mm ✓. The notch length must clear the primary flange outstand:  mm, plus clearance ≈ 10 mm → 100 mm ✓.

[p2870] Local stability limits — one flange notched, S275 [SCI P358, Check “Local stability of notched beam”]:

[p2871] Notch depth:  mm →  ✓

[p2872] Notch length: , so the slender-web branch applies:

[p2874]  mm ✓ (the stocky-web branch, , does not apply because ).

[p2875] Conclusion. The notch satisfies the P358 depth and length limits, so local buckling of the notched web need not be considered further and no stiffening is required. These limits do not cover the loss of torsional restraint at the supports of an unrestrained beam; that effect is addressed in 2.4.

[p2876] 2.3 Elastic critical moment

[p2877] Model (supplied presets). Fork supports at both ends: lateral displacement and twist prevented, minor-axis rotation and warping free → . The in-plane curvature (pre-buckling deflection) benefit is neglected, . The UDL acts on the upper flange surface and moves laterally with the beam, so it is destabilizing:  mm above the shear centre.

[p2878] Formula [NCCI SN003, three-factor formula for doubly symmetric sections]:

[p2880] Moment-diagram factors for a simply supported span under UDL with : ,  [NCCI SN003, Table 3.2].

[p2881] Terms:

[p2887] (a) With load-height effect (load at top flange,  mm):

[p2890] (b) Omitting the load-height effect (load at shear centre, ), for comparison only:

[p2893] The destabilizing top-flange load reduces  by . Case (a) is the one consistent with the stated loading and is carried forward:  kNm.

[p2894] 2.4 Notched member resistance

[p2895] Notch reduction of 

[p2896] Engineering interpretation. Under the sagging UDL moment the top flange is the compression flange. At each support the notch removes this flange (and 41.5 mm of web) over  mm, so twist of the full section at the end of the notch is restrained only through the remaining tee (bottom flange + web) and the partial-depth connection. EN 1993-1-1 gives no explicit rule for this. The reduction is therefore quantified with a stated mechanical model (adopted interpretation, not a supplied fact):

[p2897] Each notched end acts as an elastic torsional restraint on the full section, of stiffness . The tee has negligible warping stiffness.

[p2898] The end torque of the full section () must pass through this spring. With a sinusoidal twist mode, this is equivalent to extending the twisting length at each end by , with .

[p2899] Conservatively,  is applied to both the lateral and the torsional terms, i.e. . The notch reduction factor is , with the same ,  and .

[p2900] Notched tee (depth  mm), root fillet conservatively ignored:

[p2904] Iterating, with  Nmm²:

[p2912] Lateral–torsional slenderness and reduction factor

[p2913] Rolled I-section,  () → buckling curve c,  [EN 1993-1-1, 6.3.2.3(1); UK NA NA.2.17; Table 6.3]; ,  [UK NA NA.2.17].

[p2915] , so LTB must be considered [6.3.2.2(4)].

[p2920] Upper bounds [Eq. (6.57)]:  and . Here , so the  bound is checked but does not govern.

[p2921] Modification for moment distribution [6.3.2.3(2), Eq. (6.58); UK NA NA.2.18]: for a UDL on a simply supported span  [Table 6.6]:

[p2925] Buckling resistance moment

[p2928] For comparison, ignoring the notch ( kNm): , ,  kNm. The notch therefore costs about 12% of the buckling resistance.

[p2929] Summary and conclusions

[p2930] The 50 mm × 100 mm top-flange notch satisfies the SCI P358 local-stability limits for an S275 beam with . No notch stiffening is required.

[p2931] The member is governed by LTB. The destabilizing top-flange load lowers  from 63.9 to 46.5 kNm. The reduced torsional restraint at the notched ends lowers it further, to 39.6 kNm.

[p2932] The design buckling resistance moment of the notched, unrestrained 356 × 127 × 33 UKB is  kNm, about 26% of  kNm. No design load was supplied, so no utilisation verdict is given.

[p2933] The notch reduction rests on the stated torsional-spring model, because EN 1993-1-1 gives no explicit rule for notched ends. A refined elastic buckling analysis of the notched member could replace  if a more precise value is required.

[p2934] C003 Generation Level Response

[p2935] Forces on the end-bay roof bracing of a 9 m × 5 m × 15 m portal-frame building: stabilisation of six 356 × 171 × 51 UKB roof beams plus gable wind

[p2936] Design basis. BS EN 1993-1-1:2005 + UK NA, 5.3.3 (imperfections for the analysis of bracing systems); SCI P363 section data. Gable wind design pressure 0.8 kN/m² (supplied design value).

[p2937] 2.1 Bracing imperfection

[p2938] The roof bracing spans the building width,  m, and restrains  equally loaded roof beams [EN 1993-1-1, 5.3.3(1)]:

[p2941] 2.2 Compression-flange forces

[p2942] 356 × 171 × 51 UKB [P363]: overall depth  mm. All six beams carry the coexisting design moment  kNm (supplied assumption). The flange force to be restrained is [5.3.3(4), Eq. (5.14)]:

[p2945] 2.3 Stabilising action

[p2946] Stabilising load [5.3.3(2), Eq. (5.13)]:

[p2948] First pass, with  (first-order deflection not yet known):

[p2950] Gable wind to the roof bracing (supplied tributary model: the roof bracing takes half the gable wind over the 5 m wall height):

[p2952] Initial combined line load:  kN/m. The supplied analysis used 7.92 kN/m. The 0.6% difference comes from rounding in the supplied value. The bracing is linear, so using the supplied displacements directly changes  by less than 0.02%.

[p2953] 2.4 Flexibility iteration

[p2954]  is the in-plane deflection of the bracing under  plus the external (wind) load from first-order analysis [5.3.3(2)]. The supplied bracing-analysis responses are used:

[p2955] The second update changes  by only 0.11%, and the displacement increment (0.016 mm) is negligible compared with  mm. The iteration has converged. The bracing is stiff enough that its flexibility amplifies the imperfection load by only about 3%.

[p2956] Final results

[p2957] At the marked 1.5 m restraint spacing, the nodal forces on the bracing are  kN (stabilising) and  kN (wind).

[p2958] Conclusions

[p2959] For six restrained beams , so the bracing bow imperfection is  mm over the 9 m span.

[p2960] Each 356 × 171 × 51 UKB contributes a compression-flange force of  kN, a total of 4394.4 kN to be restrained.

[p2961] Including the bracing’s own deflection ( mm from the supplied analysis, converged), the final equivalent stabilising action is 6.15 kN/m (resultant 55.3 kN). Combined with the 2.00 kN/m gable wind, the bracing must be designed for 8.15 kN/m (resultant 73.3 kN).

[p2962] Sizing and resistance verification of the CHS 114.3 × 5.0 bracing members are outside the task.

[p2963] C006 Generation Level Response

[p2964] ULS verification of a 457 × 191 × 67 UKB beam (S275), 9.0 m between moment-resisting end connections, point loads at B and C applied through the bottom flange (no LTB restraint)

[p2965] Design basis. BS EN 1990 + UK NA (combinations); BS EN 1993-1-1:2005 + UK NA; SCI P363 (Blue Book); LTBeam outputs supplied.  [UK NA, NA.2.15].

[p2966] 2.1 ULS actions

[p2967] Characteristic actions. Self-weight UDL  kN/m. Permanent point loads  kN (B) and  kN (C); variable point loads  kN (B) and  kN (C). The variable loads are not storage loads, so  [UK NA to BS EN 1990, Table NA.A1.1]. They are not independent of each other, so they act together as the single leading variable action.

[p2968] Combinations [BS EN 1990, Eqs. (6.10a), (6.10b); UK NA Table NA.A1.2(B): , , ]:

[p2969] Equation 6.10b governs: UDL ≈ 3.7 kN/m,  ≈ 140 kN,  ≈ 70 kN. This matches the supplied upstream design-action diagram, which is used for the verification:

[p2970] Moments:  kNm,  kNm (hogging);  kNm,  kNm (sagging).

[p2971] Shears:  kN,  kN.

[p2972] Governing:  kNm and  kN, coexisting at A.

[p2973] 2.2 Length, properties and classification

[p2974] Unrestrained length  m. The bottom-flange loads give no restraint; the ends restrain lateral displacement and twist (fork supports in the LTBeam model).

[p2975] 457 × 191 × 67 UKB [SCI P363]: , , , , ,  mm;  cm²,  cm⁴,  cm³,  cm⁴,  dm⁶.

[p2976] Material. S275,  mm →  N/mm² [BS EN 10025-2]; .

[p2977] Classification [Table 5.2]:

[p2978] Flange:  → Class 1.

[p2979] Web:  → Class 1.

[p2980] Section Class 1, . Resistance factors: .

[p2981] 2.3 Cross-section resistance

[p2982] Shear buckling [6.2.6(6)]:  → not applicable.

[p2983] Shear:  mm²  mm².

[p2985] Bending:  kNm  kNm ✓ (0.64).

[p2986] M–V interaction [6.2.8(2)]: , so no reduction is needed.

[p2987] 2.4 Lateral–torsional buckling

[p2990] Rolled I,  () → curve c, ; ,  [6.3.2.3; UK NA NA.2.17]:

[p2997] 2.5 Blue Book approach

[p2998] Resistances on the P363 basis:  kN and  kNm (Class 1), identical to Step 3.

[p2999] For , the P363 basis uses fork supports, the standard  formula and 6.3.2.3 with :

[p3001] This agrees with LTBeam (134.2 kNm). With  m and :

[p3002] The conservative  column gives a utilisation of 260/276.0 = 0.94 ✓. The interpolated value agrees with the direct calculation to within 0.5%.

[p3003] Transverse-force provisions. The 140 kN and 70 kN loads hang from the bottom flange, so the web is locally in transverse tension. The EN 1993-1-5 Section 6 patch-loading check (web in compression) is not the relevant mechanism. Local flange bending and the web in transverse tension would need to be checked for detailing, but they are not developed here, as instructed. Deflection and frame analysis are outside the scope.

[p3004] Conclusions

[p3005] The supplied design loads correspond to Eq. (6.10b) of the UK NA, with the coupled variable point loads treated as one leading action.

[p3006] The Class 1 457 × 191 × 67 UKB satisfies shear (0.21) and bending (0.64) without M–V interaction.

[p3007] LTB over the 9 m unrestrained length governs. The hogging end moments give a favourable moment distribution (), and  kNm  kNm (0.89).

[p3008] The beam is adequate at ULS. The Blue Book procedure confirms this.

[p3009] C008 Generation Level Response

[p3010] ULS verification of a 305 × 305 × 97 UKC beam (S355), 9.0 m between moment-resisting end connections, point loads at B and C applied through the bottom flange (no LTB restraint)

[p3011] Design basis. BS EN 1993-1-1:2005 + UK NA; SCI P363 (Blue Book) for section data and the tabulated design approach; LTBeam outputs supplied.  [UK NA, NA.2.15].

[p3012] 2.1 Actions and effective length

[p3013] From the supplied ULS design-action diagram (UDL 5.6 kN/m,  kN,  kN):

[p3014] Moments:  kNm and  kNm (hogging);  kNm and  kNm (sagging).

[p3015] Shears:  kN,  kN.

[p3016] Governing actions:  kNm (hogging at A);  kN (at A). At A,  and  coexist.

[p3017] Unrestrained length. The loads at B and C are applied through the bottom flange and give no lateral or torsional restraint. Lateral displacement and twist are restrained only at the ends A and D, so  m (the LTBeam model: fork conditions, lateral bending and warping free).

[p3018] 2.2 Properties and classification

[p3019] 305 × 305 × 97 UKC [SCI P363]: , , , , ,  mm;  cm²,  cm⁴,  cm³,  cm³,  cm⁴,  dm⁶.

[p3020] Material. S355,  mm →  N/mm² [BS EN 10025-2, Table 7]; .

[p3021] Classification [Table 5.2]:

[p3022] Flange:  mm; , which exceeds  but not  → Class 3.

[p3023] Web (bending):  → Class 1.

[p3024] Section Class 3 → elastic resistance,  [6.2.5(2), 6.3.2.1(3)].

[p3025] Resistance factors: .

[p3026] 2.3 Cross-section resistance

[p3027] Shear buckling [6.2.6(6)]:  () → not applicable.

[p3028] Shear [6.2.6(3)]:  mm²  mm².

[p3030] Bending [6.2.5]:  kNm  kNm ✓ (0.64).

[p3031] Influence of shear on bending [6.2.8(2)]: , so no reduction is needed.

[p3032] 2.4 Lateral–torsional buckling

[p3033] Moment-distribution factor from the supplied LTBeam elastic critical moments (actual distribution 607.7 kNm; uniform bending 460.5 kNm):

[p3035] Slenderness [6.3.2.2(1)]: .

[p3036] Reduction factor [6.3.2.3 with UK NA NA.2.17]. Rolled I/H section with  → curve b, ; , .

[p3039] Modification factor [6.3.2.3(2); UK NA NA.2.18: ]:

[p3043] 2.5 Blue Book approach

[p3044] Shear and bending. The P363 resistance basis gives  kN. For S355 the section is Class 3, so  kNm. These are identical to Step 3.

[p3045] Buckling resistance. P363 tabulates  against the unrestrained length and , on the same basis: 6.3.2.3 + UK NA with  (), fork supports and load at the shear centre. Its  comes from the standard formula with . For  m:

[p3048] This agrees with the LTBeam value of 460.5 kNm.

[p3049] All entries exceed  kNm. Even the conservative  column gives 0.96. The tabulated route agrees with the direct calculation to within about 1% when  is interpolated.

[p3050] Transverse-force provisions. The 240 kN and 120 kN loads are applied to the bottom flange. They put the web locally in transverse tension and bend the loaded flange locally. EN 1993-1-5 Section 6 (patch loading on a web in compression) is therefore not the governing mechanism. The local flange and web-in-tension checks at B and C would be needed for detailing, but they are not developed here, as instructed. Vertical deflection and full-frame eigenvalue analysis are likewise outside the scope.

[p3051] Conclusions

[p3052] In S355 the 305 × 305 × 97 UKC is Class 3 because of its flanges, so elastic resistances apply.

[p3053] Shear (0.31) does not reduce the moment resistance. Cross-section bending is satisfied (0.64).

[p3054] LTB over the 9 m unrestrained length governs:  kNm against  kNm (0.80), using  from the supplied LTBeam results.

[p3055] The beam is adequate at ULS. The Blue Book approach confirms this, including the most conservative table column.

[p3056] C016 Generation Level Response

[p3057] Double-sided beam-to-beam joint with partial-depth end plates: 406 × 178 × 74 UKB ( kN, 4 rows, 200 × 10 plate) and 533 × 210 × 92 UKB ( kN, 6 rows, 200 × 12 plate) on a 610 × 229 × 140 UKB; all S275; M20 8.8 bolts

[p3058] Design basis. SCI P358 (Joints in Steel Construction: Simple Joints to Eurocode 3), partial-depth end plate procedure; BS EN 1993-1-8:2005 + UK NA; BS EN 1993-1-1 + UK NA; SCI P363 section data. Partial factors: ;  for bolts, welds and bearing [UK NA to BS EN 1993-1-8];  for net-section/block rupture of plates and webs [UK NA to BS EN 1993-1-1, NA.2.15, as adopted in P358]. ULS only; tying, serviceability and redesign are outside the task.

[p3059] Common data.  N/mm² (all webs and plates ≤ 16 mm) and  N/mm² [BS EN 10025-2]. M20 8.8:  mm²,  N/mm²;  mm (supplied); shear plane through the thread. Bolt geometry: gauge  mm, pitch  mm, end distance  mm, edge distance  mm. Welds: 6 mm leg ( mm). Notch depth  mm on both beams.

[p3060] Supporting beam 610 × 229 × 140 UKB:  mm,  mm. The bolts pass through both end plates and the supporting web, so the four upper rows are common to both connections.

[p3061] 2.1 Connection table verification

[p3062] Table entry. P358 tabulates partial-depth end plate resistances for S275 supported beams with M20 8.8 bolts, by beam serial size, plate size/thickness and number of rows. The supported-beam-side resistance is the least of: web shear at the plate, welds, bolt group, and end plate shear/block tearing. The supporting-beam side is given as a minimum supporting-web thickness or resistance per row. The detail here (200 mm wide plates, 140 mm gauge) is the wider standard plate. For the smaller beam it was adopted for compatibility with the larger beam, instead of the recommended 150 × 10 plate (supplied note). The tabulated values are produced by the same check procedure, so the governing resistances are evaluated explicitly in Steps 2–5. The governing explicit values are the table-equivalent connection resistances: S: 393.7 kN (web shear at plate) ≥ 340 kN; L: 620.6 kN ≥ 550 kN.

[p3063] Member compatibility:

[p3064] Plate within the flat web below the notch: S,  mm  ✓; L,  mm  ✓.

[p3065] The 200 mm plate is wider than the S beam flange (179.5 mm). The bolts at ±70 mm from the web lie within the flange width, which is why the S bottom flange is chamfered to clear the bolts (supplied).

[p3066] Notches (50 mm deep) clear the supporting flange and root,  mm, and the notch lengths clear the supporting flange outstand,  mm, with the end plate in place ✓.

[p3067] Applicability of tabulated supporting-web resistance. The tabulated supporting-web values are per connection. With through-bolts common to two connections, the supporting web carries both reactions at the shared rows. The tables therefore cannot be applied to each side independently, and the supporting web is checked explicitly for the combined action (Step 5).

[p3068] 2.2 Detailing and welds

[p3069] Supported-beam welds [P358 weld check; EN 1993-1-8, 4.5.3.3]. Two 6 mm fillet welds over the plate depth, effective length . Design strength  N/mm²:

[p3072] Checks excluded, with reasons:

[p3073] LTB of the notched beams: both supported beams are restrained against LTB (supplied).

[p3074] Section class of the short notched lengths: full elastic resistance may be reached (supplied).

[p3075] Structural-integrity tying and serviceability: outside the stated ULS scope.

[p3076] 2.3 Supported beams

[p3077] Web in shear at the end plate [P358: ]:

[p3080] Notched section — tee remaining below the 50 mm notch (bottom flange + web + root fillets). The design moment at the end of the notch uses each beam’s own clear notch length: .

[p3081] Local stability of the notch [P358, one flange notched, S275]:  (206.4 / 266.6 mm) ✓. Both  ratios are ≤ 54.3 (S 43.5; L 52.8), so : 120 ≤ 412.8 and 110 ≤ 533.1 mm ✓. No further stability check is required.

[p3082] 2.4 Bolts and end plates

[p3083] Bolt shear [EN 1993-1-8, Table 3.4]:  kN per shear plane.

[p3084] Bearing on the end plate [Table 3.4]: 

[p3085] . Then  for end rows and  for inner rows ().

[p3086] End plate in shear — two plate sections, one per bolt line [P358 end-plate shear; EN 1993-1-8, 3.10.2]:

[p3087] Gross (1.27 allowance for coexisting bending, P358): 

[p3088] Net: 

[p3089] Block tearing [Eq. (3.10)]: , with  and 

[p3090] 2.5 Supporting beam

[p3091] Bolt bearing on the supporting web ( mm). At the four common rows each bolt carries both shares in the same direction:  kN. In the continuous web,  and  (pitch-governed):

[p3093] The minimum web thickness for bearing is  mm.

[p3094] Local shear of the supporting web, four-row region. Two vertical shear planes run along the bolt lines (140 mm apart). The region is bounded 90 mm above the top common row and 357 mm below it (supplied boundary distances), so  mm per plane. The demand is the S reaction plus the L share transferred at the common rows:  kN.

[p3098] Utilisation  ✓. Even with the full combined reaction of 890 kN the utilisation is 0.48. If the 357 mm boundary is read from the bottom row instead, the region is longer and the margin larger. The check is therefore insensitive to the boundary interpretation.

[p3099] Conclusions

[p3100] Detailing complies with P358, including the 0.6 plate depth, 140 mm gauge and  mm for rotation capacity. The notch geometries satisfy the local-stability limits.

[p3101] Each connection is governed by shear of the supported beam web at the end plate: S 393.7 kN ≥ 340 kN (0.86); L 620.6 kN ≥ 550 kN (0.89).

[p3102] At the shared bolt rows, the supporting 610 × 229 × 140 UKB web carries the combined reactions in bearing (0.51) and local shear (0.38).

[p3103] The specified fixed detail is adequate at ULS for both connections.

[p3104] C040 Generation Level Response

[p3105] Unstiffened column base: 305 × 305 × 118 UKC (S355) on a 600 × 600 × 50 mm S275 plate, M24 8.8 bolts. Verification for moment + compression (two ULS situations).

[p3106] Design basis. BS EN 1993-1-8:2005 + UK NA (joints); BS EN 1993-1-1 + UK NA; BS EN 1992-1-1 + UK NA (concrete); SCI P363 (section properties); SCI P398 practice for base-plate weld design. UK NA partial factors: , ; .

[p3107] 2.1 Geometry, materials and factors

[p3108] Column 305 × 305 × 118 UKC [SCI P363]: , , , , ,  mm;  cm²,  cm³. S355 with  mm →  N/mm²,  N/mm² [BS EN 10025-2, Table 7; UK NA NA.2.4].

[p3109] Classification [EN 1993-1-1, Table 5.2], : flange  → Class 1; web  (even in pure compression) → Class 1.

[p3110] Base plate 600 × 600 × 50 mm S275:  mm →  N/mm²,  N/mm² [BS EN 10025-2, Table 7].

[p3111] Concrete C30/37 [BS EN 1992-1-1, 3.1.6(1); UK NA ; Table 2.1N ]:

[p3113] Joint bearing strength — supplied preset for typical foundation proportions [EN 1993-1-8, 6.2.5(7) with  and ]:  N/mm².

[p3114] Bolts M24 class 8.8:  mm²,  N/mm², 26 mm holes.

[p3116] Welds. The weld joins S355 to S275, so it is designed on the weaker part joined (S275:  N/mm², ) [EN 1993-1-8, 4.5.3.2, Table 4.1]:

[p3118] Geometry of the joint. The bolt lines lie 225 mm either side of the column centre, outside the flanges (column half-depth 157.25 mm), and 75 mm from the plate edges. Each line has 4 bolts at  mm with  mm. T-stub parameter (supplied):  mm;  mm.

[p3119] 2.2 Joint force distribution

[p3120] Sign convention. Tension positive; clockwise moment positive. With  the left side is in tension and the right side in compression [EN 1993-1-8, Table 6.7 convention].

[p3121] Lever arms (supplied resultant positions) [EN 1993-1-8, 6.2.8.3]:

[p3122] Tension resultant on the bolt line:  mm.

[p3123] Compression resultant at the compression-flange centroid:  mm.

[p3124]  mm.

[p3125] Equilibrium. With  compressive and ,  the tension and compression T-stub forces:  and . Hence:

[p3127] Column flange forces (flange model, lever arm  mm, axial force shared equally between flanges — used for weld design):

[p3129] In both situations , so the bolts are in tension; the base acts as “left side in tension, right side in compression” [Table 6.7]. Governing demands: compression  kN (Situation 1); tension  kN (Situation 2).

[p3130] 2.3 Compression components

[p3131] Additional bearing width [EN 1993-1-8, 6.2.5(4), Eq. (6.5)]:

[p3133] Check of projections: outward, the plate extends  mm  beyond the flange face, so there is no truncation. Inward, the bearing zone ends  mm from the centreline, so it does not overlap the opposite flange zone.

[p3134] Effective bearing area under the compression flange [6.2.5(4), Fig. 6.4]:

[p3137] Concrete (with grout) and plate in bending under compression [6.2.5(3), Eq. (6.4); 6.2.6.9]:

[p3139] Column flange and web in compression [6.2.6.7(1), Eq. (6.21)].  kN , with  mm² and  kN [EN 1993-1-1, 6.2.6], so  needs no reduction for shear:

[p3142] Compression-zone resistance [6.2.8.3]:  kN.

[p3143] 2.4 Tension components

[p3144] Effective lengths for the bolt row outside the tension flange [EN 1993-1-8, 6.2.6.11 → 6.2.6.5, Table 6.6 “bolt-row outside tension flange”], with 4 bolts in the row: , , , ,  mm.

[p3145] Since the bolt patterns overlap (), the full-width straight yield line governs:  mm and  mm.

[p3148] Prying [Table 6.2, note on ]:

[p3150] An anchor bolt’s elongation length is at least  mm plus grout, plate and nut, so . No prying develops, and Modes 1 and 2 are replaced by the no-prying mode [6.2.6.11, Table 6.2]:

[p3152] For reference, with prying (method 1):  kN. For Mode 2,  mm, giving 

[p3153]  kN.

[p3154] Mode 3, bolt failure [Table 6.2; 6.2.6.12]:  kN. Punching shear:  kN , so it does not govern [Table 3.4]. Bond/anchorage of the anchor bolts in the concrete is assumed adequate (EN 1992-4, outside scope).

[p3155] Tension-zone resistance:  kN (Mode 3 — bolts govern; the 50 mm plate is stiff).

[p3156] Overall moment resistance [EN 1993-1-8, 6.2.8.3, Table 6.7 — left tension / right compression], with . Setting  or  in the equilibrium of Step 2 gives:

[p3158] Situation 1 ( mm): 

[p3159]  kNm  ✓ (0.98)

[p3160] Situation 2 ( mm): 

[p3161]  kNm  ✓ (0.98)

[p3162] 2.5 Weld verification

[p3163] Tension-flange weld (specified 12 mm leg,  mm). Design force = the column tension-flange force,  kN (Situation 2). This exceeds the bolt-line resultant (799.8 kN), so it is conservative. Weld length on the outer face plus both inner faces (flange-tip returns ignored, conservatively):  mm.

[p3164] Simplified method [EN 1993-1-8, 4.5.3.3]:

[p3167] Directional method [4.5.3.2, Eq. (4.1)]: the weld carries transverse tension at 45° to the throat, so  and . This gives  N/mm, i.e. 1.225 × the simplified value. Also  allows 3507 N/mm, which does not govern.

[p3169] Even if the axial-force relief of the tension flange is ignored ( kN), the directional method gives a utilisation of 0.90 ✓.

[p3170] Compression-flange weld. The compression-flange force is compressive in both situations (2183.2 and 1358.2 kN), and the column has a sawn end. Compression is therefore transferred by direct bearing (full-contact bearing assumed, per the sawn-end preparation), and the compression-flange weld carries no calculable design force. A nominal weld is sufficient to locate the column and resist incidental actions. For the stated symmetric arrangement, providing the same 12 mm weld as on the tension flange is a detailing choice, not a strength requirement.

[p3171] Web weld for horizontal shear ( kN). The shear is carried by the web welds, both sides, over  mm:

[p3173] A 6 mm leg fillet weld ( mm, ≥ the 3 mm minimum of 4.5.2(2)) on both sides of the web gives  kN  kN ✓ (0.16).

[p3174] Note (outside the stated scope): shear transfer from the plate to the foundation by friction [EN 1993-1-8, 6.2.2(6), ] gives  kN in Situation 1. In Situation 2 it gives only  kN  kN, so the anchor bolts in shear (or a shear nib) must take the shear in that case.

[p3175] Summary and conclusions

[p3176] The compression zone is governed by the concrete bearing T-stub ( kN), critical in Situation 1 (high compression).

[p3177] The tension zone is governed by bolt tension, Mode 3 ( kN), critical in Situation 2 (low compression). The 50 mm plate is stiff enough that no prying develops and the plate bending modes do not govern.

[p3178] The specified 12 mm leg tension-flange weld is adequate by both the simplified and the directional method. With the sawn bearing end, the compression-flange weld is nominal. A 6 mm fillet weld on each side of the web carries the horizontal shear.

[p3179] The base arrangement with the 12 mm tension-flange weld is adequate for both ULS situations. The maximum utilisation is ≈ 0.98 (compression T-stub, bolt tension and ), so there is little reserve.

[p3180] C046 Generation Level Response

[p3181] Internal tension member: hot-finished SHS 100 × 100 × 6.3 (S355) welded all round (6 mm FW) to the flange of a 127 × 152 × 21 UKT (S355), whose web is bolted with 2 M20 8.8 bolts;  kN

[p3182] Design basis. BS EN 1993-1-1:2005 + UK NA; BS EN 1993-1-8 + UK NA (bolts, welds, block tearing); BS EN 1993-1-10 + UK NA with PD 6695-1-10 (sub-grade); SCI P363 “Blue Book” for section data and tabulated resistances. Partial factors [UK NA]: ;  for net-section and block rupture [BS EN 1993-1-1 NA.2.15];  for bolts, welds and bearing [BS EN 1993-1-8 UK NA].

[p3183] 2.1 Actions, properties and detailing

[p3184] Actions: ULS tension  kN; brittle-fracture combination  kN (supplied).

[p3185] SHS 100 × 100 × 6.3, hot finished [P363; BS EN 10210]:  cm²,  mm; S355 →  N/mm²,  N/mm².

[p3186] UKT 127 × 152 × 21 (cut from 305 × 127 × 42 UKB) [P363]: flange  mm, web  mm; S355 → ,  N/mm². The tee web is 120 mm wide at the bolts.

[p3187] Bolts: M20 8.8,  mm²,  mm; two bolts side by side, , ,  mm.

[p3188] Dimensional limits [EN 1993-1-8, Table 3.3]:  ✓;  ✓;  ✓. The connection is not exposed to weather, so the maximum-spacing limits for corrosion do not apply.

[p3189] 2.2 Member and tee resistance

[p3190] SHS, gross section [EN 1993-1-1, 6.2.3(2)a]:  kN  ✓ (0.17).

[p3191] SHS at the welded connection (supplied model: 2.5:1 spread through the tee flange, root radius ignored). Load from the two SHS walls perpendicular to the tee web reaches the web through the flange over an effective width:

[p3195] Tee web in tension [EN 1993-1-1, 6.2.3]:

[p3199]  kN  ✓ (0.60).

[p3200] Block tearing of the tee web [EN 1993-1-8, 3.10.2(2), Eq. (3.9), concentric]:

[p3201] Path A (central block): tension between the bolts,  mm²; shear from each bolt to the end,  mm².

[p3202] Path B (two outer blocks): tension from each bolt to the edge,  mm²; same  mm².

[p3205] 2.3 Bolts

[p3206] Shear (threads in the shear plane, single shear) [Table 3.4]:  kN.

[p3207] Bearing on the 8 mm tee web [Table 3.4]:

[p3211] Group [3.7(1)]:  for both bolts, so  kN  ✓ (0.91). Bearing on the gusset/supporting element is outside the supplied data.

[p3212] 2.4 Weld methods

[p3213] Effective weld length. Consistent with the load-spread model of Step 2, the weld transfers the force within the effective widths of the two walls perpendicular to the tee web:  mm. The force per unit length is

[p3215] applied perpendicular to the weld axis (transverse), along the SHS axis.

[p3216] Simplified method [EN 1993-1-8, 4.5.3.3]:

[p3220] Directional method [4.5.3.2]. For a transverse load on a fillet weld in a T-joint,  and :

[p3223] Also  requires  N/mm, which does not govern.

[p3226] Results by method: the simplified method gives a marginal shortfall (1.01). The directional method, which credits the transverse loading, gives 0.82, so the specified 6 mm weld is adequate.

[p3227] 2.5 SHS sub-grade

[p3228] Reference temperature [EN 1993-1-10, 2.3.2; UK NA; PD 6695-1-10, 2.2]:

[p3229] Internal steelwork →  °C.

[p3230]  (no radiation loss) and  (reference strain rate), both supplied;  (hot finished).

[p3231] The detail is an SHS welded all round across its end → “welded across ends”,  °C.

[p3233] Stress level at the detail.  N/mm². At the welded connection the force is concentrated on , so  N/mm² . Conservatively, the  column is used. (The gross-section stress is only .)

[p3234] Limiting thickness [EN 1993-1-10, Table 2.1, S355, interpolated at −25 °C]:

[p3235] The toughness requirement is met at JR level even at the reference stress. Hot-finished S355 hollow sections to BS EN 10210-1 are produced from sub-grade J0H upwards (no JRH sub-grade exists for S355), so S355J0H is the appropriate minimum sub-grade. The commonly supplied S355J2H is also acceptable. A separate tee sub-grade selection is outside the task.

[p3236] 2.6 Blue Book comparison

[p3237] Conclusions

[p3238] The SHS member and the tee web (including both block-tearing paths) are adequate. The bolt group is governed by bearing on the tee web with the reduced end/edge distances (0.91).

[p3239] The 6 mm fillet weld passes by the directional method (0.82), which is the basis of the Blue Book transverse value. By the simplified method alone it is about 1% short. The weld is acceptable when verified by the directional method; if only the simplified method is to be used, an 8 mm leg would be required.

[p3240] S355J0H, the minimum available hot-finished sub-grade, satisfies the brittle-fracture requirements for internal use.

[p3241] The tension member and tee connection are adequate, provided the weld is accepted on the directional-method (Blue Book transverse) resistance.

[p3242] C055 Generation Level Response

[p3243] Fully welded hollow-section roof truss, span 14 m, pitch 15°, trusses at 6 m centres — member design (S355 hot-finished SHS) and deflection

[p3244] Design basis. BS EN 1993-1-1:2005 + UK NA; BS EN 1990 + UK NA; BS EN 1991-1-1 + UK NA (imposed roof load); SCI P363 / BS EN 10210-2 (hollow-section geometry).  [UK NA].  N/mm².

[p3245] 2.1 Actions and truss analysis

[p3246] Geometry. Joint coordinates are derived from the supplied angles, which avoids accumulating the rounded labels. Origin at A; four 3500 mm top panels.

[p3247] Top chord: ; B (3500, 937.8), D (7000, 1875.6), G (10 500, 937.8).

[p3248] Diagonal CD at 30° to the bottom chord:  mm, so C (3751.3, 0) and E (10 248.7, 0).

[p3249] This reproduces the labels AC = EH = 3751 mm and CE = 6497 mm (labelled 6498).

[p3250] Characteristic loads per m² on plan. Roof construction  (acts on the slope) plus services 0.15 gives  kN/m². Imposed load for roof category H, slope < 30°:  kN/m² on plan [BS EN 1991-1-1, 6.3.4 + UK NA, Table NA.7]. Tributary area per internal node:  m². Truss self-weight is not specified and is neglected.

[p3251] ULS combination [BS EN 1990, Eqs. (6.10a)/(6.10b) + UK NA Table NA.A1.2(B): , , , ]:

[p3252] 6.10a:  kN/m²

[p3253] 6.10b:  kN/m² → governs

[p3256] Member forces — joint-equilibrium solution of the pin-jointed model (tension +). At joint A, for example: , so  and .

[p3257] 2.2 Material and top chords

[p3258] Steel. Hot-finished SHS to BS EN 10210, S355 (S355J2H);  mm →  N/mm² [EN 1993-1-1, Table 3.1]; , . Hot-finished hollow section in S355 → buckling curve a,  [Table 6.2].

[p3259] Top chord: SHS 100 × 100 × 5.0 (properties calculated with , ):  cm²,  cm.

[p3260] Classification:  → Class 1 in compression [Table 5.2].

[p3261] Buckling length (supplied model):  mm, in- and out-of-plane (restraint at the end joints).

[p3265] 2.3 Bottom chords

[p3266] SHS 80 × 80 × 4.0:  cm².

[p3268] The chord is continuous and fully welded, so there are no bolt holes and the net section equals the gross section.

[p3269] 2.4 Internal members

[p3270] SHS 50 × 50 × 3.2 throughout:  cm²,  cm;  → Class 1.

[p3271] BC, EG — compression,  mm:

[p3274] CD, DE — tension:  kN  kN ✓ (0.39).

[p3275] These members are much stronger than needed. The 50 mm size is kept as a practical minimum for the welded K/N joints with the 80 and 100 mm chords; joint design itself is outside the task.

[p3276] 2.5 Serviceability

[p3277] SLS loads (characteristic combination [EN 1990, 6.14b]):  kN per internal node, and 16.03 kN at A and H.

[p3278] Reproducible analysis. Linear-elastic pin-jointed stiffness analysis with the selected areas. Check at the apex by virtual work: , with  the member forces from a unit load at D. Under an apex load the internal members carry no force, because the chords are collinear at B, C, E and G.

[p3279] Nodal vertical deflections from the stiffness analysis: B and G 29.0 mm, C and E 29.6 mm (maximum), D 28.65 mm.

[p3281] Conclusions

[p3282] With  kN (UK NA Eq. 6.10b governing), the end top-chord panels carry 250.3 kN compression and the end bottom-chord panels 241.8 kN tension.

[p3283] The selected hot-finished S355 SHS members satisfy all ULS checks, with the top-chord buckling resistance governing (0.73). All sections are Class 1.

[p3284] The maximum SLS deflection, 29.6 mm at C/E, is within span/300.

[p3285] The truss member design is adequate. Detailed joint design and whole-building stability are outside the task; the joints must still be checked separately to EN 1993-1-8 Section 7.

[p3286] C066 Generation Level Response

[p3287] Hybrid welded plate girder (flanges 400 × 20 S460, web 1460 × 12 S355, h = 1500 mm), simply supported over 8 m, factored UDL 326 kN/m; non-rigid end posts, no intermediate or longitudinal stiffeners

[p3288] Design basis. BS EN 1993-1-1:2005 and BS EN 1993-1-5:2006 with UK National Annexes; product standards BS EN 10025-3/-4 (S460) and -2 (S355).  [UK NA];  [UK NA to BS EN 1993-1-5].  GPa,  GPa.

[p3289] 2.1 Actions, strengths and classification

[p3292] Strengths [BS EN 10025; UK NA NA.2.4]: flanges S460,  mm () →  N/mm²; web S355,  mm →  N/mm².

[p3293] Hybrid limit [EN 1993-1-5, 2.4(1), Note: ]:  ✓. Web stresses are therefore limited to , and  is used to determine the web’s effective area.

[p3294] Classification [EN 1993-1-1, Table 5.2]:

[p3295] Flange outstand: ; ;  → Class 3.

[p3296] Web in bending: ;  → Class 4.

[p3297] The section is Class 4, so effective properties are required.

[p3298] 2.2 Effective section

[p3299] Flange shear lag [EN 1993-1-5, 3.2.1, Table 3.1]. Half-width outstand  mm;  mm (simply supported). Since  mm, shear lag must be considered:

[p3302] Flange stress distribution [Fig. 3.3]: . The flange stress is practically uniform across the width.

[p3303] Flange local plate buckling [EN 1993-1-5, 4.4, Table 4.2; outstand, uniform compression, ]:

[p3305] Combined effect [EN 1993-1-5, 3.3(1), elastic–plastic shear lag at ULS]:  mm². The compression flange is fully effective.

[p3306] Web effective width [EN 1993-1-5, 4.4, Table 4.1]. The gross web with effective flanges gives  and . Following the hybrid rule, :

[p3309]  mm, so  mm. This splits into  mm (next to the compression flange) and  mm (next to the gross neutral axis). The ineffective zone is 177.0 mm, located 221.2–398.2 mm below the top of the web.

[p3310] Effective section properties:

[p3311]  mm²

[p3312] Elastic neutral axis 778.4 mm below the top fibre, i.e. shifted 28.4 mm towards the tension flange

[p3313]  cm⁴

[p3314]  cm³,  cm³

[p3315] 2.3 Stress distribution and bending

[p3316] Elastic distribution, first trial. With the top fibre at  N/mm², the web stress at the top of the web is  N/mm²  N/mm². This is not permitted for a hybrid section [EN 1993-1-5, 2.4(1)a], so the web stresses must be capped at , which raises the flange contribution.

[p3317] Equilibrium stress-block iteration. The strain is linear with the top-fibre strain  (the compression-flange limit; the effective section is Class 4). Flange stresses are elastic (); web stresses are  in tension and compression. The ineffective web zone is excluded. The neutral-axis depth  is iterated until :

[p3318] At convergence:

[p3319] The compression web is yielded at 355 N/mm² from the top of the web down to 150.8 mm below the top fibre, and is elastic below that (the ineffective zone excluded).

[p3320] The tension flange reaches 405.3 N/mm² , so the compression flange governs.

[p3322] This is slightly below the purely elastic value  kNm, because the web stresses are capped.

[p3324] 2.4 Lateral–torsional buckling

[p3325] Model. Fork supports at the end posts (),  m, no intermediate lateral restraint. Non-destabilizing load application, so the load-height term is zero (). UDL:  [NCCI SN003, Table 3.2].

[p3331] Slenderness [6.3.2.2, Eq. (6.56), with  replaced by the hybrid effective-section resistance  kNm]:

[p3333] Curve. Welded I-section with . The UK NA does not permit the 6.3.2.3 method for welded sections with , so the general case 6.3.2.2 is used with curve d: ,  [Tables 6.4, 6.3].

[p3337] 2.5 Shear and flange-induced buckling

[p3338] Need for a shear-buckling check [EN 1993-1-5, 5.1(2)]: , so the check is required.

[p3339] Web contribution [EN 1993-1-5, 5.2, 5.3]. Unstiffened web (transverse stiffeners at the supports only):

[p3341] For a non-rigid end post with  [Table 5.1]: .

[p3343] Flange contribution [5.4]. At the support, . With the panel length  mm:

[p3349] M–V interaction [EN 1993-1-5, 7.1(1)]: . However, the flanges alone resist  kNm, which exceeds  at every section ( kNm). With , the interaction criterion does not reduce the resistance.

[p3350] Flange-induced buckling [EN 1993-1-5, 8(1), Eq. (8.1);  because only the elastic moment resistance is utilised (Class 4)]:

[p3352] Conclusions

[p3353] Shear lag in the 400 mm flanges is negligible at ULS (), and the flanges are fully effective (). The slender web loses 177 mm in the compression zone.

[p3354] Capping the web stress at  N/mm² and iterating the neutral axis to  mm gives  kNm.

[p3355] Unrestrained over 8 m, the girder is governed by LTB:  kNm, ,  kNm. The utilisation is 0.91.

[p3356] Shear buckling with non-rigid end posts gives  kN ≥ 1304 kN, and the flange-induced buckling criterion is satisfied.

[p3357] The hybrid girder is adequate for the given actions.

[p3358] C079 Generation Level Response

[p3359] HEB 340 heated on four sides by ISO 834 — unprotected steel temperature at 30 min, and hollow gypsum-board encasement for R90 with  °C

[p3360] Design basis. EN 1993-1-2:2005 (4.2.5: steel temperature development), EN 1991-1-2:2002 (standard fire curve, net heat flux). EN recommended values are used (no National Annex specified). Protection data (supplied):  W/mK,  J/kgK,  kg/m³. Heat-storage correction presets:  J/kgK,  kg/m³.

[p3361] 2.1 Unprotected temperature

[p3362] HEB 340: , , , ,  mm;  cm².

[p3363] Exposed-contour section factor (four-sided exposure) [EN 1993-1-2, Table 4.2]:

[p3366] Box section factor:  m⁻¹.

[p3367] Shadow effect (I-section, nominal fire) [Eq. (4.26a)]:

[p3369] Thermal method [EN 1993-1-2, 4.2.5.1, Eq. (4.25); EN 1991-1-2, 3.1]. Incremental calculation of a uniform steel temperature:

[p3371] with :

[p3372] ISO 834 gas temperature ;  °C.

[p3373]  from EN 1993-1-2, 3.4.1.2;  kg/m³; initial 20 °C.

[p3374]  s (the maximum permitted, 4.2.5.1(4)), with gas temperature at the start of each step.

[p3375] Result:  °C (732.4 °C; a 0.5 s step gives 732.1 °C). Without the shadow factor the result would be 775.6 °C, so ignoring the shadow effect is conservative by about 43 °C.

[p3376] 2.2 Initial protection thickness

[p3377] Hollow-encasement section factor (board box, four sides) [EN 1993-1-2, Table 4.3]:  m⁻¹.

[p3378] Thermal method for protected members, light protection () — design nomogram for time / steel temperature / modified section factor . Its equivalent is obtained by integrating Eq. (4.27) with . For  °C at  min:

[p3381] 2.3 Protection heat storage

[p3382] Protection-to-steel heat-capacity ratio [EN 1993-1-2, 4.2.5.2(1), Eq. (4.27)], with the preset steel values:

[p3384] In Eq. (4.27) the heat flow into the steel is divided by . Keeping the same steel temperature history as the nomogram case therefore allows  to rise by , i.e. . The term  further delays heating and is conservatively ignored in sizing. Iteration:

[p3385] Converged required thickness: 14.3 mm (). The heat-storage correction reduces the initial 15.8 mm by 1.5 mm (9.3%).

[p3386] Nominal selection: one layer of 15 mm gypsum board. Without the correction, 15.8 mm would have forced the next available build-up (e.g. 2 × 12.5 = 25 mm). The selected board is 0.8 mm (4.9%) thinner than the initial value, and 10 mm thinner than that two-layer alternative.

[p3387] Confirmation by full Eq. (4.27) integration ( s, , both  terms):

[p3388] 2.4 Thermal interpretation

[p3389] Unprotected member. The steel temperature lags the gas temperature (732 °C against 842 °C at 30 min). The heating rate is governed by  (67.4 m⁻¹) and by the net heat flux, which is dominated by radiation at high temperature and shrinks as the steel approaches the gas temperature. The shadow factor reflects that the flange tips shield the web zone, so the effective exposed perimeter is closer to the box perimeter.

[p3390] Steel heat capacity.  rises sharply to a peak at about 735 °C, where the latent heat of the ferrite–austenite transformation is absorbed [EN 1993-1-2, 3.4.1.2, Fig. 3.4]. The steel’s heat demand then rises markedly, giving a temporary plateau (a reduced heating rate) in the temperature–time curve of the unprotected section around 700–760 °C. Massive sections (low ) heat more slowly because more stored heat is required per unit of exposed surface.

[p3391] Protected member. The insulation () controls the heat flow, so the steel temperature rises slowly and almost steadily (575 °C at 90 min against 1006 °C gas). The heat capacity of the gypsum board () absorbs part of the heat and slows the steel temperature rise further; this is why the board can be thinner than the light-protection value. Moisture evaporation in real gypsum (a plateau near 100 °C) would add further delay; it is not included, which is conservative.

[p3392] Mechanical member resistance and point-by-point reproduction of plotted curves are outside this task, as stated.

[p3393] Conclusions

[p3394] Section factors:  m⁻¹ (contour),  m⁻¹ (box), . The unprotected HEB 340 reaches about 732 °C after 30 minutes of ISO 834 exposure.

[p3395] For R90 with  °C, the thermal method gives an initial hollow-encasement thickness of 15.8 mm ( m⁻¹).

[p3396] Allowing for the board’s heat capacity () reduces the requirement to 14.3 mm (−9.3%). A single 15 mm gypsum board is selected, which limits the steel to 575 °C at 90 min.

[p3397] C080 Generation Level Response

[p3398] Inner column E-3, base level: HEB 340 (S355), L = 4.335 m,  kN, heated on four sides — R90 verification (unprotected) and design of hollow gypsum-board protection

[p3399] Design basis. EN 1993-1-2:2005 (structural fire design), EN 1991-1-2:2002 (ISO 834 curve and heat transfer), EN 1993-1-1:2005 and EN 1990. EN recommended values are used (no National Annex specified):  [EN 1993-1-2, 2.3]. Material basis (supplied):  N/mm²,  N/mm².

[p3400] 2.1 Fire action and member properties

[p3401] Fire design load [EN 1993-1-2, 2.4.2(3), preset ]:  kN.

[p3402] Buckling length in fire [EN 1993-1-2, 4.2.3.2(4)/Fig. 4.1]. Braced frame, fixed column supports, base storey continuous with the column above, and each storey a separate fire compartment. The column is therefore taken as fixed at both ends in fire:

[p3404] HEB 340 [section tables]: , , , ,  mm;  cm²,  cm,  cm.

[p3405] Classification in fire [EN 1993-1-2, 4.2.2]: .

[p3406] Flange:  → Class 1.

[p3407] Web (compression):  → Class 1.

[p3408] Class 1 in fire.

[p3409] Ambient slenderness: ; ;  (governs).

[p3410] 2.2 Critical temperature

[p3411] The column is a buckling member, so the EN 1993-1-2 4.2.4 closed-form expression (-based) does not apply.  is found where  [EN 1993-1-2, 4.2.3.2, Eqs. (4.5), (4.6)]:

[p3414] Reduction factors are interpolated linearly in Table 3.1 between the bracketing temperatures:  = 0.78 at 500 °C, 0.47 at 600 °C, 0.23 at 700 °C;  = 0.60, 0.31, 0.13. At each step the required  is converted back to a temperature with the same interpolation:

[p3415]  °C (, ; check:  kN). The degree of utilisation at time zero is .

[p3416] 2.3 Unprotected fire resistance

[p3417] Temperature domain. The supplied Elefir-EN analysis gives  °C, far above  °C → fails.

[p3418] Resistance domain at 999.7 °C: , , so , , :

[p3420] Time domain. The supplied Elefir result is 20.3 min to reach the original 598.5 °C comparison temperature. The present  °C is reached at 20.6 min (own integration, Step 4). Either way  min  90 min → fails.

[p3421] The unprotected HEB 340 provides only about R20. Fire protection is required for R90.

[p3422] 2.4 Thermal consistency calculation

[p3423] These calculations are independent of the supplied Elefir responses and use the declared settings:

[p3424] Uniform steel temperature, initial 20 °C; ISO 834 gas temperature [EN 1991-1-2, Eq. (3.4)].

[p3425]  W/m²K, , ,  [EN 1991-1-2, 3.1].

[p3426]  from EN 1993-1-2, 3.4.1.2;  kg/m³.

[p3427] Explicit forward steps  s, with the gas temperature sampled at the start of each step.

[p3428] Section factor [EN 1993-1-2, 4.2.5.1, Eq. (4.26a)]: perimeter  mm, so  m⁻¹. The box value is  m⁻¹.

[p3430] Increment per step:  [Eq. (4.25)].

[p3431] The independent integration reproduces the supplied external responses, which confirms the section factor, shadow factor and thermal parameters.

[p3432] 2.5 Gypsum protection

[p3433] Protected section factor (hollow encasement, four sides) [EN 1993-1-2, Table 4.3]:  m⁻¹. Board properties (supplied):  W/mK,  J/kgK,  kg/m³. Target:  °C.

[p3434] Initial thickness, thermal method (nomogram for light protection, ). The nomogram relates time, steel temperature and the modified section factor . Its equivalent was obtained by integrating Eq. (4.27) with . Reaching 603.6 °C at 90 min requires  W/m³K, so

[p3436] Heat-storage correction [Eq. (4.27): the heating term is divided by ]. Preset steel values for the correction:  J/kgK,  kg/m³. Iterate  with

[p3438] Accounting for protection heat storage reduces the required thickness by 9.2%, to 14.06 mm.

[p3439] Nominal selection: single-layer 15 mm gypsum board (≥ 14.06 mm). A 12.5 mm board is inadequate (see check below).

[p3440] Check of the selected protection — protected-member integration [Eq. (4.27)] with the declared settings (0.5 s steps, start-of-step gas temperature,  temperature-dependent,  kg/m³). The term  is included;  is not negative while .

[p3441] Conclusions

[p3442] Fire load:  kN. The buckling length in fire is  m, and the section is Class 1 in fire.

[p3443] By iteration, the critical temperature is 603.6 °C (compared with the original 598.5 °C reference). Both reduction factors are interpolated consistently from Table 3.1.

[p3444] Unprotected, the column fails R90 in all three domains: 999.7 °C ≫ 603.6 °C;  kN ≪ 2161.9 kN;  min ≪ 90 min. The own 0.5 s integration reproduces the supplied Elefir values exactly.

[p3445] Hollow gypsum encasement: the nomogram-equivalent thickness of 15.5 mm reduces to 14.06 mm with the heat-storage correction (). A 15 mm board is selected, giving 574.9 °C at 90 min ≤ 603.6 °C. The protected column achieves R90.

[p3446] C087 Generation Level Response

[p3447] IPE 400 (S355) end span, L = 6 m, along line E — cross-section checks and lateral–torsional buckling for (1) end restraints only and (2) an additional mid-span restraint

[p3448] Design basis. EN 1993-1-1:2005 with EN recommended values (no National Annex specified):  [6.1(1) Note 2B]; EN 1993-1-5 for .  GPa,  GPa [3.2.6].

[p3449] 2.1 Actions, properties and classification

[p3450] Design actions in the checked (left) 6 m span — from the supplied diagrams. The moment diagram is piecewise linear (sagging positive):

[p3451]  kNm (left support, hogging),  kNm (mid-span, 3 m),  kNm (right support, hogging).

[p3452] Slopes:  kN (left half) and  kN (right half). The linear diagram therefore corresponds to a concentrated load from the secondary beam at mid-span,  kN.

[p3453] Design shear (supplied, right half):  kN. It is used for the shear checks (≥ 75.2 kN implied by the slope, conservative).  and  occur at different sections.

[p3454] Governing actions:  kNm (sagging, mid-span);  kNm (hogging, right support);  kN.

[p3455] IPE 400 [section tables]: , , , ,  mm;  cm²,  cm²,  cm⁴,  cm³,  cm⁴,  cm⁴,  cm⁶;  mm,  mm.

[p3456] Material. S355,  mm →  N/mm² [EN 1993-1-1, Table 3.1]; .

[p3457] Classification [Table 5.2]:

[p3458] Flange:  mm;  → Class 1.

[p3459] Web (bending):  → Class 1.

[p3460] Section Class 1 → plastic resistance; .

[p3461] 2.2 Cross-section resistance

[p3462] Bending [6.2.5(2), Eq. (6.13)]:

[p3464] Shear [6.2.6(2)–(3)]:  mm²  mm² (, EN 1993-1-5 5.1(2) Note).

[p3466] Shear buckling [6.2.6(6)]:  → no shear-buckling verification is required.

[p3467] Bending–shear interaction [6.2.8(2)]: . No reduction of the moment resistance is needed at any section, including the right support where  kNm coexists with the maximum shear.

[p3468] Cross-section resistance is satisfied (maximum utilisation 0.25).

[p3469] 2.3 End restraints only

[p3470] Model. “Standard case” supports: lateral displacement and twist prevented, lateral rotation and warping free → ,  m. The mid-span load acts at the upper flange and is destabilizing:  mm. The moment diagram is the actual one above (hogging ends, sagging mid-span).

[p3471] Elastic critical moment. No single tabulated / pair covers end moments combined with a destabilizing point load.  was therefore obtained from an elastic LTB eigenvalue analysis of the thin-walled beam (Vlasov theory, the same model as the LTBeam software). The model has 120 cubic elements; degrees of freedom ; fork ends; the actual moment diagram; the point load at height . Its critical-moment formulation is the energy expression underlying the SN003 formula:

[p3474] The solver was verified against the classical coefficients for a simply supported span: UDL ,  (tabulated 1.132/0.459); mid-span point load ,  (tabulated 1.365/0.553); uniform moment .

[p3475] Reference value for uniform moment ():

[p3478] The top-flange load reduces  by 55%. The effect is large because the load needed to produce  kNm against hogging end moments is high (144.6 kN, against  kN for a simple span).

[p3479] Slenderness and reduction — general method [6.3.2.2]. Rolled I-section,  → curve b,  [Tables 6.4, 6.3]; .

[p3484] Verification:  ✓. If the load-height effect were omitted, the result would be ,  and  kNm, overestimating the resistance by 81%.

[p3485] 2.4 Additional mid-span restraint

[p3486] Model. The secondary beams at mid-span prevent lateral displacement of the compression flange and twist. Each 3 m segment is therefore bounded by restraints and taken with , which conservatively ignores the warping continuity between segments. The load is applied at the restrained section, so it has no load-height effect ( irrelevant). Each segment carries a linear moment diagram.

[p3487] [ for linear moment, ECCS/ENV 1993-1-1 Annex F expression with the 2.70 cap; the eigenvalue analysis above gives  (A–B) and 2.77 (B–C), so 2.70 is conservative.]

[p3492] Verification:  ✓ (both segments; same  and the same  kNm at B). A whole-beam eigenvalue analysis with the mid-span restraint gives  kNm, confirming that the segment approach is slightly conservative.

[p3493] Comparison of the two arrangements

[p3494] Conclusions

[p3495] The IPE 400 (S355) is Class 1. Cross-section bending (0.25) and shear (0.087) are satisfied; shear buckling and M–V interaction need not be considered.

[p3496] Case 1 — end restraints only: with the destabilizing upper-flange load,  kNm, ,  and  kNm  kNm. The beam is adequate, but LTB governs (utilisation 0.82). The load-height effect is decisive; neglecting it would overstate the resistance by 81%.

[p3497] Case 2 — mid-span restraint: halving the unrestrained length and loading at the restrained point removes the load-height effect, giving  kNm (utilisation 0.28), about 3 times the case-1 resistance.

[p3498] The governing end span is safe under both bracing arrangements. Mid-span bracing by the secondary beams roughly triples the LTB resistance.

[p3499] C089 Generation Level Response

[p3500] Column A–C, IPE 360 (S355), height 6.0 m, sway frame — N = 280 kN, M linear 0 → 220 kNm. Cross-section and member verification (Method 2, Annex B)

[p3501] Design basis. EN 1993-1-1:2005, EN recommended values (no National Annex specified): .  GPa,  GPa (supplied). Internal forces are second-order values from the global analysis [5.2.2(7)b]. Member checks therefore use the non-sway buckling length  m (supplied).

[p3502] 2.1 Critical section and classification

[p3503] IPE 360 [section tables]: , , , ,  mm;  cm²,  cm⁴,  cm³,  cm,  cm⁴,  cm,  cm⁴,  cm⁶.

[p3504] Material. S355,  mm →  N/mm² [Table 3.1]; .

[p3505] Actions (second-order, supplied):  kN (compression, constant);  linear from 0 at A to 220.0 kNm at C ( kNm). Shear is neglected (supplied).

[p3506] Critical section.  is constant and  is maximum at C, so section C governs both classification and cross-section resistance.

[p3507] Classification at C [Table 5.2]:

[p3508] Flange outstand:  mm;  → Class 1.

[p3509] Web,  mm, , under compression + bending. Assuming a plastic stress distribution, the web depth needed to carry  is  mm, so

[p3512]  → Class 1. Section C is Class 1 → plastic resistances; Annex B Table B.1/B.2 plastic formulae.

[p3513] 2.2 Critical cross-section resistance

[p3516] Criterion for reducing  [6.2.9.1(4), Eqs. (6.33), (6.34)]:

[p3517]  kN, and  ✓

[p3518]  kN, and  ✓

[p3519] No allowance for axial force is needed. For confirmation, Eq. (6.36) gives 

[p3520] , so it is capped at  kNm.

[p3522] 2.3 Member buckling

[p3523] Characteristic resistances:  kN;  kNm [Table 6.7, Class 1].

[p3524] Flexural buckling [6.3.1.2–6.3.1.3]: . Rolled I, ,  mm → – curve a (), – curve b () [Table 6.2, Table 6.1].

[p3525] Lateral–torsional buckling of the 3 m segments, laterally restrained at A, B and C; each segment taken with fork conditions, . Segment B–C carries  from 110 to 220 kNm () and is critical. Segment A–B carries 0 to 110 kNm (, ,  kNm for  kNm) and is less onerous.

[p3526]  (ECCS/ENV Annex F expression; an eigenvalue check gives 1.32).

[p3529] Rolled-section method [6.3.2.3, EN recommended values]: , ; rolled I with  → curve c,  [Table 6.5].

[p3533] Modified reduction factor [6.3.2.3(2), Eq. (6.58)]: linear moment with  →  [Table 6.6].

[p3536] 2.4 Interaction checks

[p3537] Equivalent moment factors [Table B.3]:

[p3538] : in-plane moment diagram over A–C, linear 0 → 220 kNm,  → .

[p3539] Interpretation: Table B.3 prescribes  for a sway buckling mode. Here, however, the sway effects are already included in the second-order moments and the member is checked with its non-sway length [5.2.2(7)b], so the moment-gradient value applies.

[p3540] : moment diagram between lateral restraints (segment B–C),  → .

[p3541] Axial ratios:

[p3544] Interaction factors — Class 1, member susceptible to torsional deformation [Tables B.1, B.2]:

[p3550] Bending term: 

[p3551] Member checks [6.3.3(4)]:

[p3554] Sensitivity: if  were adopted conservatively, then  and Eq. (6.61) = 0.781. Eq. (6.62) still governs (0.874).

[p3555] Conclusions

[p3556] The governing section is the top section C ( kN,  kNm). It is Class 1 and its cross-section resistance is adequate (0.61), with no reduction of  for axial force.

[p3557] The member stability check (Method 2) is governed by Eq. (6.62): out-of-plane flexural buckling over 3 m interacting with LTB of the upper segment B–C. The utilisation is 0.874.

[p3558] The IPE 360 column A–C in S355 is adequate. As specified, the numerical assessment is limited to the governing section C and the full member.

[p3559] C090 Generation Level Response

[p3560] First-storey beam-column HEB 320 (S355), L = 4.335 m,  kN,  kNm (base) / 10.6 kNm opposite sense (top) — non-sway member check by Method 2

[p3561] Design basis. EN 1993-1-1:2005 with EN recommended values (no National Annex specified): . Supplied material basis:  N/mm²,  GPa,  GPa.  kNm from LTBeam (supplied).

[p3562] 2.1 Properties and classification

[p3563] HEB 320 [section tables]: , , , ,  mm;  cm²,  cm³,  cm,  cm,  cm⁴,  cm⁶.

[p3564] Material (stated basis):  N/mm², .

[p3565] Classification [Table 5.2]:

[p3566] Flange:  mm;  → Class 1.

[p3567] Web:  mm; , so Class 1 even in pure compression and hence also under .

[p3568] Section Class 1.

[p3569] 2.2 Cross-section resistance

[p3572] Effect of compression on bending [6.2.9.1(4)]:  kN, so the allowance for axial force is required. With  and  [Eq. (6.36)]:

[p3576] 2.3 Member buckling

[p3577] Characteristic resistances [Table 6.7]:  kN,  kNm.

[p3578] Flexural buckling [6.3.1]. Effective-length factor 1.0 about both axes (supplied),  mm; . Rolled H with  and  mm → – curve b (), – curve c () [Table 6.2]:

[p3579] Lateral–torsional buckling over the full 4.335 m (supplied segment):

[p3581] Using 6.3.2.3 (rolled I/H with  → curve b, ; , ): . LTB effects may therefore be ignored [6.3.2.2(4)/6.3.2.3(1)]. Formally  and , capped at 1.0; with , the modified factor is  (limit 1.0).

[p3582] 2.4 Interaction checks

[p3583] Signed end-moment ratio.  kNm and  kNm of opposite sense (double curvature, linear simplified diagram):

[p3585] Equivalent moment factors [Table B.3, linear moment, non-sway]:

[p3587] Axial ratios:

[p3590] Interaction factors — Class 1, open section treated as susceptible to torsional deformation [Table B.2]:

[p3595] Bending term: 

[p3596] Member interaction [6.3.3(4)]:

[p3599] Conclusions

[p3600] The HEB 320 is Class 1. The compression exceeds , so the moment resistance is reduced to  kNm; the cross-section is far from critical.

[p3601] The supplied  kNm gives , so LTB does not reduce the resistance ().

[p3602] The double-curvature moment () gives low equivalent moment factors (0.429). The member is governed by minor-axis flexural buckling under the large axial force, with Eq. (6.62) = 0.456.

[p3603] The first-storey beam-column is adequate for the stated non-sway member model.

[p3604] C093 Generation Level Response

[p3605] Required throat of two identical C-shaped fillet-weld groups (stainless steel 1.4401) under  kN,  kN,  kN — simplified and basic-strength approaches

[p3606] Design basis. EN 1993-1-8:2005 §4.5 (fillet welds, elastic weld-group analysis) as applied to stainless steel by EN 1993-1-4:2006 §6 (design of joints) and the DMSSS 3rd ed. joint-design rules. EN recommended values are used (no National Annex specified):  [EN 1993-1-4, 5.1(2)]; correlation factor  for all stainless steel grades [EN 1993-1-4, 6.3; DMSSS welded connections].

[p3607] 2.1 Material and resistance basis

[p3608] Parent metal, grade 1.4401 [EN 1993-1-4, 2.1.2, Table 2.1 (from EN 10088-2); DMSSS material tables]. Hot-rolled plate is adopted as the governing product form (lowest specified tensile strength):  N/mm²,  N/mm². The weld metal strengths exceed those of the parent metal (supplied), so the parent-metal  governs.

[p3609] Factors: ,  (stainless steel).

[p3610] Simplified criterion [EN 1993-1-8, 4.5.3.3, Eq. (4.4)]:

[p3613] Basic-strength criterion [EN 1993-1-8, 4.5.3.2, Eq. (4.1) form]. The supplied conservative acceptance limit replaces  N/mm²:

[p3615] 2.2 Elastic joint analysis

[p3616] Configuration (interpretation of the geometry). Each group is a “C” in the – plane: two horizontal runs, 175 mm long at  mm, joined by a 250 mm vertical run. The horizontal runs end at the column face,  mm from the column centreline. The vertical run therefore lies at  mm (lapped bracket plate). The load line is at  mm; the load point is 140 mm above the group centroid ( positive downwards, so  mm). The effective load point is in the weld plane ().

[p3617] Load per group (equal sharing, supplied):  kN,  kN,  kN.

[p3618] Line properties (welds treated as lines of unit throat):

[p3624] The group is symmetric about , so .

[p3625] Eccentricities and moments about the centroid:  mm,  mm.

[p3629] Force per unit length at a point  relative to the centroid:

[p3631] Critical point. Scanning all points of the group, the governing point for both methods is the free end of the upper horizontal run at the column face:  mm,  mm. There the direct and torsional components add.

[p3637] 2.3 Simplified throat sizing

[p3639] Long-weld reduction [EN 1993-1-8, 4.11]: the longest run is 250 mm  (≈ 780–900 mm for  = 5.2–6 mm), so  and there is no reduction. The throat is full size over the whole indicated length (supplied), so no end deductions are made.

[p3640] Rounding. Rounding to  mm is not adequate (). The throat must be rounded up:  mm gives  ✓.

[p3641] 2.4 Basic strength throat sizing

[p3642] At the critical point (horizontal run, axis along ):  N/mm along the weld. The in-plane transverse component is  N/mm, and the out-of-plane component is  N/mm.

[p3643] For a right-angle equal-leg weld the throat plane is at 45°, so both transverse components project onto it. The orientation of the weld relative to the sign of  is not fixed by the data, so the more onerous combination is taken:

[p3647] (The alternative orientation gives 1785.3 N/mm.)

[p3649] Practical selection: constant throat  mm (≈ 8.5 mm leg) for all runs. Check:  ✓. A 5 mm throat would fail: 1.08 by this method and 1.04 by the simplified method.

[p3650] Comparison of the two approaches. Normally the directional method gives the smaller throat, because transverse loading is up to 1.22 times stronger. Here it requires slightly more (5.42 mm against 5.18 mm) for two reasons. First, the supplied conservative limit  is 10% below . Second, the critical point carries a large longitudinal shear component , for which the directional method gains nothing. Both approaches lead to the same practical throat.

[p3651] Conclusions

[p3652] Each C-shaped group carries half the load. The governing point is the free end of the upper horizontal run, where the in-plane torsion (50.7 kNm) adds to the direct shear. The resultant there is 1244.5 N/mm.

[p3653] No long-joint reduction applies.

[p3654] A constant 6 mm throat fillet weld (8.5 mm leg) is required for both groups. A 5 mm throat is inadequate under either approach, so the required value must be rounded up, not down.

[p3655] C097 Generation Level Response

[p3656] Unprotected stainless RHS 100 × 50 × 6 (grade 1.4401) column, L = 2.7 m, loaded at 90 mm outside the narrow face — ambient verification and 30-minute standard fire (R30)

[p3657] Design basis. EN 1993-1-4:2006 (ambient), EN 1993-1-2:2005 incl. Annex C (stainless steel in fire), EN 1991-1-2 (thermal actions), EN 1990, DMSSS 3rd ed. EN recommended values are used (no National Annex specified):  [EN 1993-1-4, 5.1(2)];  [EN 1993-1-2, 2.3(1)]; , .

[p3658] 2.1 Actions and eccentricity

[p3659] Centroidal eccentricity. The load point is 90 mm outside the narrow face, in the depth ( mm) direction:

[p3661] Ambient ULS [EN 1990, Eq. (6.10)]:  kN;  kNm.

[p3662] Fire situation [EN 1990, Eq. (6.11b), preset ]:  kN;  kNm.

[p3663] Moment distribution. Base pinned, top restrained against translation (supplied model). The eccentric load gives a first-order end moment at the top that falls linearly to zero at the base, so .

[p3664] 2.2 Ambient verification

[p3665] Material 1.4401, cold-rolled strip ( mm) [EN 1993-1-4, Table 2.1]:  N/mm²,  N/mm²;  N/mm².

[p3666] Section (cold-formed RHS; corner radii taken as  mm and  mm, an adopted geometry), integrated exactly:

[p3668]  cm⁴,  cm⁴,  cm³.

[p3669] Classification [EN 1993-1-4, Table 5.2]: . Web  and flange , both  (internal, compression) → Class 1. Hence .

[p3670] Flexural buckling,  m about both axes. Hollow section: ,  [EN 1993-1-4, 5.4.2, Table 5.3]:

[p3671] Interaction [EN 1993-1-4, 5.5; DMSSS], with the preset  (no LTB for a closed RHS):

[p3674] The cross-section check gives 0.31 ✓.

[p3675] 2.3 Fire temperature

[p3676] Section factor [EN 1993-1-2, 4.2.5.1, Table 4.2; hollow section heated all round]: outer perimeter  mm, so  m⁻¹. For a convex closed section, .

[p3677] Heat transfer (declared inputs):

[p3678] Uniform steel temperature, initial 20 °C; standard curve  [EN 1991-1-2, Eq. (3.4)].

[p3679]  with  W/m²K, , ,  W/m²K⁴ [EN 1991-1-2, 3.1].

[p3680]  kg/m³ (supplied). Stainless specific heat [EN 1993-1-2, Annex C, C.3]:  J/kgK.

[p3682] Numerical scheme (traceability). Explicit forward integration,  s (900 steps). ,  and  are evaluated at the start of each step. Temperatures are carried unrounded and reported to 0.1 °C.

[p3683] Steel temperature at R30:  °C. Different integration choices (e.g. end-of-step or mid-step gas temperature) shift this by about ±2 °C; the low emissivity of stainless steel keeps  about 40 °C below the gas temperature.

[p3684] 2.4 Elevated temperature properties

[p3685] Grade 1.4401/1.4404 [EN 1993-1-2, Annex C, Table C.1], linear interpolation between 800 °C and 900 °C:

[p3686] Strengths and stiffness at 801.6 °C:

[p3687]  N/mm²

[p3688]  N/mm²

[p3689]  N/mm²

[p3690] Strength at 2% total strain [Annex C, Table C.2 form , with ]:  N/mm².

[p3691] Adopted design strength. The member is a buckling member. The 0.2% proof strength  is adopted for both terms (conservative). The less conservative  basis is reported for comparison.

[p3692] 2.5 Fire verification

[p3693] Buckling in fire [EN 1993-1-2, 4.2.3.2]: , and :

[p3695] Moment resistance:  kNm.

[p3696] Interaction, Class 1 [EN 1993-1-2, 4.2.3.5, Eq. (4.21a); RHS not susceptible to LTB]. The moment distribution is consistent with the support model: linear, , so  [Figure 4.2].

[p3703] With the  basis the result would be 0.57.

[p3704] Conclusions

[p3705] The 90 mm offset from the narrow face gives a 140 mm eccentricity to the centroid, and hence major-axis end moments of 2.60 kNm (ambient) and 1.82 kNm (fire). The moment is linear to zero at the pinned base.

[p3706] At ambient temperature the Class 1 RHS is adequate (0.48), governed by minor-axis buckling combined with the eccentric moment.

[p3707] The unprotected section ( m⁻¹) reaches 801.6 °C after 30 minutes of ISO 834 exposure (explicit 2 s integration, ,  W/m²K). At that temperature only 39.7% of the 0.2% proof strength and 62.7% of the stiffness remain.

[p3708] The column achieves R30 unprotected (utilisation 0.65 on the conservative 0.2% proof-strength basis). The result depends on the adopted corner geometry and the interpolated Table C.1 factors noted above.

[p3709] C101 Generation Level Response

[p3710] Stainless steel beam-column: welded I-section 200 × 200 × 6 mm (flanges and web), grade 1.4401, L = 3.50 m, eccentric load N = 120 kN at e = 200 mm; minor-axis buckling prevented

[p3711] Design basis. EN 1993-1-4:2006 (with EN 1993-1-1 and EN 1993-1-5 where referenced) and the Design Manual for Structural Stainless Steel, 3rd edition (DMSSS). EN recommended values are used for national choices (no National Annex specified). Partial factors:  [EN 1993-1-4, 5.1(2); DMSSS partial-factor table].

[p3712] 2.1 Actions and properties

[p3713] Actions.  kN (supplied design value). The load acts at  mm from the column axis, at the top end, in the plane of the web (major-axis bending):

[p3715] The structural model is a pinned base with lateral restraint at the top,  m.  varies linearly from 24.0 kNm at the loaded top to zero at the hinge. The interaction expression below uses the maximum value, 24.0 kNm.

[p3716] Gross section (welds neglected in the area):  mm,  mm, weld throat  mm (leg  mm).

[p3721] Material, grade 1.4401 [EN 1993-1-4, 2.1.2, Table 2.1 (EN 10088-2); DMSSS material tables]. For a welded section fabricated from hot-rolled plate/strip,  N/mm² and  N/mm². This is an adopted interpretation of the product form; the cold-rolled-strip value of 240 N/mm² would be unconservative if the plate is hot-rolled.  N/mm² [EN 1993-1-4, 2.1.3].

[p3724] 2.2 Classification and effective properties

[p3725] Widths are measured from the weld toes:

[p3726] Flange outstand:  mm; .

[p3727] Web:  mm; .

[p3728] Classification [EN 1993-1-4, Table 5.2]:

[p3729] The cross-section is Class 4 (flanges), so effective properties are required.

[p3730] Flange effective width [EN 1993-1-4, 5.2.3, Eq. (5.3) for welded outstands;  for uniform compression, EN 1993-1-5 Table 4.2]:

[p3733]  mm. The ineffective strip at each outstand tip is  mm.

[p3734] Effective area in uniform compression. All four outstands are reduced; the web is Class 3 and fully effective:

[p3736] The effective section stays doubly symmetric, so the neutral-axis shift under pure compression is .

[p3737] Effective section in major-axis bending. Only the compression flange is reduced:  mm² removed. The web is Class 1 in bending and fully effective. Taking moments of area about the tension-flange outer face:

[p3739] The neutral axis therefore moves  mm towards the tension flange.

[p3743] 2.3 Major-axis buckling

[p3744] Minor-axis (and hence torsional–flexural and lateral–torsional) buckling is prevented by the supplied lateral restraints. Only major-axis flexural buckling is checked, with  m (pinned–pinned).

[p3747] Welded open section, major axis: ,  [EN 1993-1-4, 5.4.2, Table 5.3; DMSSS flexural-buckling table].

[p3751] Cross-section compression resistance, for reference:  kN.

[p3752] 2.4 Combined resistance

[p3753] Interaction expression for axial compression + major-axis moment, preventing premature major-axis buckling [EN 1993-1-4, 5.5; DMSSS beam-column interaction]:

[p3755]  kN. Minor-axis and torsional modes are excluded by the restraints, so no LTB or minor-axis term appears.

[p3756]  (symmetric effective section in compression).

[p3757] Effective-section bending factor (Class 4): , so  cm³.

[p3758] Interaction factor:

[p3760] Bounds: , so the lower bound governs: .

[p3763] Cross-section check at the loaded end, for completeness [EN 1993-1-1, 6.2.9.3, Eq. (6.44)]:

[p3766] Conclusions

[p3767] The 200 × 200 × 6 welded 1.4401 section is Class 4 because of its slender outstand flanges. The compression flange’s effective width governs the effective area and the effective bending modulus.

[p3768] With minor-axis buckling prevented, the governing member check is major-axis buckling combined with the 24 kNm eccentricity moment. The lower bound  applies, giving an interaction ratio of 0.83.

[p3769] The beam-column is adequate. The result depends on the adopted  N/mm² (hot-rolled product form); using 240 N/mm² for cold-rolled strip would only increase the margin.

[p3770] C102 Generation Level Response

[p3771] Nominally pinned column base: 305 × 305 × 137 UKC (S355) bearing on a 600 × 600 × 35 mm S275 plate;  kN (compression),  kN; C25/30 foundation

[p3772] Design basis. BS EN 1993-1-8:2005 + UK NA; BS EN 1992-1-1 + UK NA; SCI P358 effective-area procedure for column bases; SCI P363 section data. ,  [UK NA to BS EN 1993-1-1/1-8]; ,  [UK NA to BS EN 1992-1-1].

[p3773] 2.1 Actions, materials and factors

[p3774] ULS actions (supplied):  kN (compression),  kN.

[p3775] Column 305 × 305 × 137 UKC [SCI P363]: , , , ,  mm;  cm²; perimeter (surface area per metre)  m.

[p3776] Base plate 600 × 600 × 35 mm S275:  mm →  N/mm²;  N/mm² [BS EN 10025-2, Table 7].

[p3777] Concrete C25/30 [BS EN 1992-1-1, 3.1.6(1) + UK NA]:  N/mm².

[p3778] Welds: 8 mm leg fillet welds, throat  mm. The weld is designed on the weaker part joined (S275:  N/mm², ) [EN 1993-1-8, 4.5.3.2, Table 4.1]:

[p3780] 2.2 Concrete bearing and effective area

[p3781] Joint bearing strength [EN 1993-1-8, 6.2.5(7), Eq. (6.6); EN 1992-1-1, 6.7(2), Eq. (6.63)]:

[p3782] Dispersion:  (supplied), so  → .

[p3783] Grout characteristic strength  and grout thickness  the smallest plate width (supplied) → .

[p3785] Required effective area:

[p3787] Bearing projection . For an I-section without overlap of the flange T-stubs, the effective area of the “I-shaped” bearing zone is [SCI P358 column base procedure; EN 1993-1-8, 6.2.5(4), Fig. 6.4]:

[p3790] T-stub overlap check:  mm  mm. The flange zones do not overlap between the flanges, so the formula is valid.

[p3791] Plate plan dimensions (required effective outline):  mm  mm ✓;  mm  mm ✓. The 600 × 600 mm plate is large enough.

[p3792] 2.3 Plate thickness

[p3794] Equivalently, the 35 mm plate can mobilise  mm  mm. This gives  mm² and a bearing resistance  kN  kN ✓ (utilisation 0.89).

[p3795] 2.4 Weld resistance

[p3796] Load-transfer condition. The column bears directly on the plate (end prepared for full-contact bearing), so  is transferred in direct bearing. The welds need not carry the axial force; they carry the horizontal shear and hold the column in position.

[p3797] Web welds for shear — simplified method [EN 1993-1-8, 4.5.3.3].  acts parallel to the web and is carried by the two web runs (one on each side of the web, 100 mm each).

[p3798] Effective length per run [EN 1993-1-8, 4.5.1(1), conservatively deducting  for starts and stops]:  mm  mm ✓ [4.5.1(2)], so the welds may be designed to carry load.

[p3799] Design resistance per unit length:  N/mm.

[p3801] (Using the full 2 × 100 mm length gives 249.5 kN.) The flange welds (8 mm leg) are nominal, because compression is carried in bearing.

[p3802] Shear transfer to the foundation (noted for completeness): friction capacity  kN  kN [EN 1993-1-8, 6.2.2(6)], so no shear key or anchor-bolt shear is needed.

[p3803] Conclusions

[p3804] The joint bearing strength is  N/mm² (, dispersion factor 1.5). A bearing projection of  mm is required; the T-stubs do not overlap, and the 600 × 600 mm plate is adequate in plan.

[p3805] The 35 mm S275 plate exceeds the required 31.4 mm.

[p3806] Axial load is transferred by direct bearing. The 8 mm web welds (2 × 100 mm) resist the 100 kN shear with a utilisation of 0.45.

[p3807] The base plate is adequate.

[p3808] C103 Generation Level Response

[p3809] Fatigue of the chord of a welded stainless steel RHS K gap joint: chord RHS 50 × 50 × 4, braces RHS 30 × 30 × 2, gap 11 mm, grade 1.4301 ( N/mm²); variable-amplitude spectrum

[p3810] Design basis. EN 1993-1-9:2005, applicable to stainless steel per the problem statement and DMSSS 3rd ed. (fatigue section). Clause references are to EN 1993-1-9 unless noted. EN recommended values are used for the partial factors (no National Annex specified).

[p3811] 2.1 Fatigue detail

[p3812] Geometry (chord index 0, brace index ): , , , ,  mm.

[p3813] Detail category [Table 8.7, gap joints, K/N, rectangular hollow sections, chord]:  N/mm² for  (36 for ; linear interpolation is not needed). Slope .

[p3814] Fatigue strength curve [7.1, with  for the Table 8.7 node details]:

[p3816] Constant-amplitude fatigue limit at :  N/mm².

[p3817] Cut-off limit at :  N/mm².

[p3818] 2.2 Secondary bending

[p3819] The nominal chord stresses come from an axial-force (pin-jointed) analysis. The joint stiffness and the local geometry of the welded node cause secondary bending moments, which are allowed for by magnifying the axial stress ranges by  [4(2), Table 4.2 — RHS lattice girders, gap joints, K type, chords: ].

[p3820] Static stress-range limit:  N/mm² ✓ [8(1)].

[p3821] 2.3 Fatigue factors

[p3822]  [3(7), recommended value].

[p3823] Damage-tolerant assessment, low consequence of failure →  [3(7), Table 3.1, recommended values].

[p3824] 2.4 Variable amplitude assessment

[p3825] Factored stress ranges  and endurances  [7.1; Annex A]:

[p3826] All three ranges exceed  N/mm², the third only marginally. No range lies below the cut-off  N/mm², so every block contributes damage.

[p3827] Palmgren–Miner damage sum [Annex A, A.5]:

[p3829] Conclusions

[p3830] The joint satisfies the Table 8.7 validity limits for RHS K gap joints, with  exactly at its limit. With  the chord is detail category 71 with slope .

[p3831] Secondary bending is allowed for with  (chord, K gap joint), giving design stress ranges of 150, 105 and 60 N/mm².

[p3832] With  and  (damage-tolerant, low consequence), the cumulative damage is . The chord of the welded hollow-section joint is adequate in fatigue for the specified spectrum.

[p3833] Without the  magnification, the damage would be underestimated as 0.10. Including secondary bending is therefore essential.

[p3834] C104 Generation Level Response

[p3835] Selection of steel sub-grades to avoid brittle fracture — exposed S355 frame: 457 × 191 × 98 UKB beam flanges (19.6 mm) welded to a 305 × 305 × 198 UKC column flange (31.4 mm)

[p3836] Design basis. BS EN 1993-1-10:2005 + UK National Annex; NCCI PD 6695-1-10:2009, clause 2.2 (maximum thicknesses for steelwork in buildings); BS EN 10025-2:2004; BS EN 1990 (combination for the brittle-fracture situation).

[p3837] 2.1 Design basis and detail dimensions

[p3838] Action combination. The brittle-fracture check is an accidental-type situation [EN 1993-1-10, 2.2(4)]:

[p3840] The supplied design stresses are those due to  and , so  N/mm² is used directly in the beam flange. Taking  in full is conservative (). The column has  (no tension).

[p3841] Member data [SCI P363]:

[p3842] Attachment dimensions (from the detail and the 12 mm fillet welds):

[p3843] Beam: the tension flange is welded across its end to the column flange. The transverse fillet welds run the full flange width, 192.8 mm, transverse to the flange stress.

[p3844] Column: the beam flanges and stiffeners are welded transversely onto the column flange. In the column’s stress direction, the beam-flange attachment length is  mm.

[p3845] Temperature and adjustment terms [EN 1993-1-10, 2.3.2, Eq. (2.2)]: :

[p3846] : exposed (external) steelwork in a UK building → −15 °C [PD 6695-1-10, 2.2; −5 °C would apply to internal steelwork].

[p3847]  (no radiation loss),  (reference strain rate),  (no cold forming) — all supplied.

[p3848] : UK safety allowance [UK NA], . Here  (no gross stress concentration, supplied), and  depends on the detail type (Steps 2 and 3).

[p3849] 2.2 Beam sub-grade

[p3850] Detail classification. The tension flange is welded across its end, the most onerous welded category (“welded across ends”) [UK NA detail-type adjustment; PD 6695-1-10, 2.2]:  °C.

[p3851] Stress level: .

[p3852] Initial selection — single reference stress level  (UK table basis, before the stress adjustment):

[p3854] Limiting thicknesses at  [EN 1993-1-10, Table 2.1, S355, linear interpolation between −30 and −40 °C]:

[p3855] The initial selection is S355J0.

[p3856] Adjustment for the actual stress level. The actual stress is , not . Allowing for this is equivalent to using the  column of Table 2.1 at the same . It is also equivalent to a reference-temperature increase of about +20 °C at the  level, which gives the same limits (UK NA approach: the single-stress-level table with an adjustment ).

[p3857] With the actual stress level, S355JR meets the requirement (27.5 mm ≥ 19.6 mm). At the reference stress level , S355J0 would be needed.

[p3858] Beam selection: S355JR satisfies the code requirement at the stated maximum tensile stress of 175 N/mm². S355J0 is selected for the beams. This avoids reliance on the stress-level relaxation for an exposed, welded-across-ends tension flange, and it remains valid if the tensile stress rises to  ( mm).

[p3859] 2.3 Column sub-grade

[p3860] Detail classification. The column flange carries welded transverse attachments (beam flanges, stiffeners). The element itself is not welded across its end, but it is conservatively taken in the same welded category as the beam:  °C →  °C.

[p3861] Absence of tensile stress. The column carries no tensile stress (). EN 1993-1-10 governs tension elements and welded elements in which tensile stress can arise. In a compression-only element the applied-stress driver for brittle fracture is absent; only welding residual stresses remain. These are covered here by using the lowest tabulated stress level, , in place of the actual non-tensile stress [EN 1993-1-10, Table 2.1; UK NA stress-level adjustment; PD 6695-1-10, 2.2 guidance on stress level].

[p3862] Initial selection at ,  °C (for reference): JR 15.0 mm ✗, J0 22.5 mm ✗, J2 37.5 mm ≥ 31.4 ✓. A column carrying tension at the reference stress would therefore need S355J2.

[p3863] Adjusted for zero tensile stress ( column) [Table 2.1, S355]:

[p3864] Column selection: S355JR (57.5 mm ≥ 31.4 mm). The sub-grade is not governed by brittle fracture because the column carries no tensile stress.

[p3865] Conclusions

[p3866] With  °C for exposed steelwork, a −20 °C allowance for welding across the end, and no radiation, strain-rate or cold-forming effects, the reference temperature is −35 °C.

[p3867] Beam: S355J0 is selected. S355JR would be adequate only by relying on the actual stress level, 0.50 .

[p3868] Column: with no tensile stress, S355JR is adequate (limiting thickness 57.5 mm, flange 31.4 mm).

[p3869] The column flange is loaded through its thickness by the welded beam tension flange. Its resistance to lamellar tearing (Z-quality, EN 1993-1-10 Section 3) is a separate check outside this brittle-fracture selection.

[p3870] C105 Generation Level Response

[p3871] Column base transferring moment and compression: 305 × 305 × 137 UKC (S355) on a 600 × 600 × 40 mm S275 plate;  kN (compression) with  kNm (clockwise); C25/30

[p3872] Design basis. BS EN 1993-1-8:2005 + UK NA (6.2.5, 6.2.6.9, 6.2.8 and Table 6.7); BS EN 1992-1-1 + UK NA; SCI P363 data. ; ; .

[p3873] 2.1 Actions and joint properties

[p3874] Simultaneous ULS actions (only combination):  kN (compression),  kNm (clockwise).

[p3876] Column 305 × 305 × 137 UKC [P363]: , , ,  mm,  cm³; S355 with  mm →  N/mm² [BS EN 10025-2].

[p3877] Plate 600 × 600 × 40 mm S275:  mm →  N/mm².

[p3878] Concrete and bearing strength.  N/mm² [BS EN 1992-1-1, 3.1.6 + UK NA]. Dispersion  gives  [EN 1992-1-1, 6.7(2)]. The grout conditions are met, so  [EN 1993-1-8, 6.2.5(7)]:

[p3880] Resistance factor:  [UK NA].

[p3881] 2.2 Equivalent T-stub forces

[p3882] Lever arm between the flange centroids [EN 1993-1-8, 6.2.8.3: compression resultants at the flange centres]:  mm,  mm.

[p3886] Both flanges remain in compression ( mm). This is the Table 6.7 case “left side in compression, right side in compression”, so the holding-down bolts carry no tension. The governing side is the right (compression) flange: T-stub demand 1309.1 kN.

[p3887] 2.3 Joint resistance

[p3888] Effective area required under the right flange:

[p3890] For the flange T-stub,  [6.2.5(4), Fig. 6.4]:

[p3894] Plate capability [6.2.5(4), Eq. (6.5)]:  mm  ✓.

[p3895] Moment resistance [6.2.8.3, Table 6.7 — both sides in compression, governed by the right side]. With  and  increasing in proportion (constant ):

[p3897] (a) Resistance constructed to meet the demand — effective area sized exactly for the demand ( mm,  kN):

[p3899] This equality holds by construction. It shows the required  and area, not a reserve.

[p3900] (b) Optimised maximum capacity — the full projection the 40 mm plate can mobilise,  mm:

[p3904] The compression demand on the left side (70.9 kN) is far below the same 1596.8 kN resistance. Note also that if  is held at 1380 kN, the base stays fully in compression only up to  kNm. Beyond that, the left side would need anchor-bolt tension.

[p3905] Column flange and web in compression [6.2.6.7]:  kN  kN ✓ (0.49). Hence  kN.

[p3906] 2.4 Plate dimensions

[p3907] Conclusions

[p3908] Under the simultaneous 1380 kN compression and 185 kNm moment, both flanges are in compression: 1309.1 kN on the right, 70.9 kN on the left. The anchor bolts are not in tension.

[p3909] The governing (right) flange needs an effective bearing area of 92 410 mm² ( mm, 192.5 × 480.0 mm). This demand-matched area reproduces  kNm by construction.

[p3910] Mobilising the 40 mm plate fully ( mm) gives  kN and an optimised  kNm at the same eccentricity, a utilisation of 0.82.

[p3911] The 600 × 600 × 40 mm S275 plate satisfies all effective-area limits (no overlap, within plate edges, thickness ≥ 34.2 mm). The base is adequate for the stated actions.

[p3912] C106 Generation Level Response

[p3913] Bearing column splice with cap and base plates: 254 × 254 × 73 UKC (upper) on 305 × 305 × 118 UKC (lower), S275; plates 315 × 308 × 16 mm; 4 M20 8.8 bolts

[p3914] Design basis. BS EN 1993-1-8:2005 + UK NA; BS EN 1993-1-1 + UK NA; SCI P358 (column splices, bearing type with cap/base plates; structural-integrity tying). Partial factors [UK NA]: , ; for structural-integrity (tying) checks  [UK NA to BS EN 1993-1-8, Table NA.1].

[p3915] 2.1 Actions, properties and stiffness continuity

[p3916] Sections [SCI P363]:

[p3917] Upper, 254 × 254 × 73 UKC: , , , ,  mm;  cm²,  cm³,  cm³. S275,  →  N/mm².

[p3918] Lower, 305 × 305 × 118 UKC: , , ,  mm.

[p3919] Plates 315 × 308 × 16 mm S275: ,  N/mm² [BS EN 10025-2]. Bolts M20 8.8:  mm²,  N/mm²,  mm. Spacing: ,  (along the depth); ,  (across the width). The bolts lie between the flanges, 60 mm either side of the web.

[p3920] ULS actions (persistent/transient):

[p3923] Net tension [P358 splice procedure]. The minimum coexisting compression is the permanent part alone, taken as favourable (, i.e.  kN):

[p3926] No net tension occurs: the whole section stays in compression, so the bolts carry no tension under the ULS actions.

[p3927] Continuity of stiffness. The splice is 600 mm above floor level in a braced frame. That is the standard P358 location close to the floor restraint, where moments from member buckling and imperfections are small. Bearing between the machined/flat plate faces, together with the four-bolt connection, preserves alignment and continuity across the splice about both axes. The upper section governs the column’s buckling resistance in its own storey. No additional stiffness requirement arises at this location. (A splice near mid-height would need to transmit the second-order moments [EN 1993-1-8, 6.2.7.1(13)], which is not the case here.)

[p3928] 2.2 Compression and moment

[p3929] Bearing transfer. The column ends and plates are prepared for full-contact bearing, so  and the compressive flange forces pass directly in bearing [EN 1993-1-8, 6.2.7.1(14)]. The serial sizes differ: the outer face of the upper flange is at 127.05 mm from the centreline, while the inner face of the lower flange is at 138.55 mm, an 11.5 mm offset. The load disperses at 45° through the two plates ( mm ≥ 11.5 mm) [P358 dispersion rule for different serial sizes] ✓. The webs are aligned.

[p3930] Splice (upper section) resistance to compression and moment [EN 1993-1-1, 6.2.1(7)]:

[p3933] The equivalent maximum bearing stress is  N/mm²  N/mm² ✓.

[p3934] Robustness provision for full-contact bearing [EN 1993-1-8, 6.2.7.1(14)]: splice material should transmit 25% of the maximum compression,  kN. The four bolts in tension provide  kN, where  kN [Table 3.4] ✓.

[p3935] 2.3 Horizontal shear

[p3936] Single-bolt shear (threads in the shear plane, class 8.8) [EN 1993-1-8, Table 3.4]:

[p3938] Bearing on the 16 mm plates [Table 3.4]. Shear along the depth: , , ,  mm.

[p3939] ; .

[p3940] .

[p3942] Shear across the width gives the same value (, ).

[p3943] Bolt group [EN 1993-1-8, 3.7(1)]: since , the group resistance is  kN  kN ✓ (0.02).

[p3944] 2.4 Weld sizing

[p3945] The compression passes in direct bearing, so the welds carry only horizontal shear, locate the members, and carry the tying force (Step 5). 6 mm leg fillet welds all round both columns are adopted ( mm, ≥ 3 mm [4.5.2(2)]). This is the usual nominal size for bearing splices and is confirmed below.

[p3946] Design strength for S275 [EN 1993-1-8, 4.5.3.3]:  N/mm².

[p3947] Horizontal shear via the web welds of the upper column,  mm:

[p3949] 2.5 Tying resistance

[p3950] Tying demand. The column splice must resist, in tension, the largest design vertical reaction applied to the column by any one storey [P358 structural-integrity rules; BS EN 1991-1-7 Annex A, vertical ties]:  kN. This is an accidental situation, so  for ultimate-strength components and  for plate yielding.

[p3951] Bolt tension [Table 3.4]:  kN; for four bolts,  kN  kN ✓ (0.72).

[p3952] Punching shear [Table 3.4]:  mm;  kN  kN per bolt ✓.

[p3953] Plate bending — equivalent T-stub [EN 1993-1-8, 6.2.4, Table 6.2]. Each side of the web forms a T-stub with two bolts. The effective length is the supplied conservative value  mm (lower-column depth). The upper column’s base plate governs because its web is thinner:

[p3958] Plate/bolt tying resistance  kN (Mode 2)  kN ✓ (0.84). The lower cap plate ( mm) gives 556.2 kN.

[p3959] Weld tension (tying).  N/mm². The bolts flank the web, so conservatively only the web welds of the upper column are counted. Under transverse tension, the directional method [4.5.3.2] gives  kN  kN ✓ (0.88). With all-round welds (flanges + web, 1351 mm), the simplified method gives 1436.5 kN.

[p3960] Conclusions

[p3961] The splice is fully in compression ( kN), and load transfer is by full-contact bearing. The 32 mm of plate disperses the upper-flange load to the larger lower section.

[p3962] The splice location (600 mm above floor, braced frame) is consistent with continuity of column stiffness without extra splice stiffness.

[p3963] Horizontal shear (8 kN) is negligible against the bolt-group (376 kN) and weld resistances.

[p3964] 6 mm fillet welds all round are adequate for bearing transfer, shear and tying.

[p3965] Tying resistance is governed by plate bending with bolt failure (Mode 2): 549.5 kN ≥ 460 kN. The splice, with the selected 6 mm welds, is adequate.

[p3966] C107 Generation Level Response

[p3967] Staircase support beam: cold-formed stainless channel 200 × 75 × 5 mm, grade 1.4401, simply supported over 4.2 m; stair load on A–C (1.5 m, top flange restrained), C–B (2.7 m) unrestrained

[p3968] Design basis. EN 1993-1-4:2006 (with EN 1993-1-1, -1-3, -1-5 where referenced), DMSSS 3rd edition and EN 1990. EN recommended values are used for national choices (no National Annex specified): ,  [EN 1990, Eq. (6.10), Table A1.2(B)];  [EN 1993-1-4, 5.1(2)].

[p3969] 2.1 Actions and structural analysis

[p3970] Characteristic line loads. The stair load acts on A–C with the supplied loading width of 2.2 m:  kN/m and  kN/m. Self-weight is 0.13 kN/m over the full span (action calculation).

[p3971] ULS line loads [EN 1990, Eq. (6.10)]:

[p3974] Reactions (A at , C at  m, B at  m):

[p3977] Shear and bending.  kN. Zero shear occurs at  m, within A–C:

[p3980] In C–B,  falls almost linearly from 12.05 kNm at C to 0 at B; the self-weight curvature is negligible.

[p3981] 2.2 Properties and classification

[p3982] Material 1.4401, cold-rolled strip ( mm) [EN 1993-1-4, Table 2.1]:  N/mm²,  N/mm²;  N/mm²,  N/mm² [2.1.3];  (Ramberg–Osgood exponent for the longitudinal direction) [Annex C].

[p3983] Section (stated assumption: internal bend radius  mm). Since  and  mm, rounded corners may be neglected and properties are calculated on the centreline with sharp corners [EN 1993-1-3, 5.1(3); DMSSS]. Centreline dimensions:  mm,  mm.

[p3984] (; the shear centre lies 25.0 mm outside the web centreline.)

[p3985] Classification [EN 1993-1-4, Table 5.2]: .

[p3986] Compression flange (outstand, cold formed):  mm,  → Class 4.

[p3987] Web (bending):  mm,  → Class 1.

[p3988] Effective compression flange [EN 1993-1-4, 5.2.3, Eq. (5.2); ]:

[p3990]  mm, so a 3.8 mm × 5 mm strip at the flange tip is ineffective. Effective section: neutral axis shifts 1.1 mm towards the tension flange;  cm⁴,  cm³.

[p3991] Shear lag [EN 1993-1-5, 3.1(1)]:  mm  mm → negligible.

[p3992] Flange curling [EN 1993-1-3, 5.4, Eq. (5.3a)], with  N/mm²:

[p3995] Negligible.

[p3996] 2.3 Cross-section resistance

[p3997] Bending (Class 4) [EN 1993-1-4, 5.3; EN 1993-1-1, 6.2.5(2), Eq. (6.15)]:

[p3999] Shear: , so no shear-buckling check is needed [EN 1993-1-4, 5.6; ].  mm²:

[p4001] Since , there is no M–V interaction.

[p4002] 2.4 Unrestrained segment

[p4003] Model (supplied idealisation). C (end of the stair restraint) is simply supported laterally, and B approaches full fixity; conservatively ,  m. The moment is linear from  kNm to 0 at B (), so  [NCCI SN003, Table 3.1, ]. Only self-weight acts in C–B, so the load-height effect is negligible.

[p4006] Reduction [EN 1993-1-4, 5.4.3; cold-formed sections: , ]:

[p4012] Segment A–C is laterally restrained by the stair and is covered by the cross-section check.

[p4013] 2.5 Deflection

[p4014] SLS actions (characteristic combination [EN 1990, 6.14b]):  kN/m on A–C. The full-span self-weight uses the more precise 0.128 kN/m (supplied).

[p4015] SLS moment:  kN,  kNm at  m.

[p4016] Flange stresses (supplied conservative preset: equal tension and compression flange stress). At SLS, , so  and the gross section applies:

[p4018] Secant moduli [EN 1993-1-4, Annex C; DMSSS]:

[p4022] Deflection components ( Nmm²):

[p4023] Partial UDL 11.0 kN/m on A–C, by double integration of : maximum 6.38 mm at  m.

[p4024] Self-weight:  mm at mid-span ( m).

[p4025] Combination (approximation stated). The component maxima occur at different positions (1.85 m and 2.1 m). The total is therefore approximated conservatively by adding the maxima:  mm. Superposing the two curves directly gives 6.63 mm at 1.86 m, which confirms the approximation is slightly conservative.

[p4027] Conclusions

[p4028] The partially loaded span gives  kNm in the restrained part A–C and  kNm at the start of the unrestrained segment.

[p4029] The channel is Class 4 (flange ), with only a small effective-width loss (). Shear lag and flange curling are negligible.

[p4030] LTB of the 2.7 m unrestrained segment governs (0.68). The cross-section (0.60), shear (0.14) and deflection (6.6 mm ≤ 16.8 mm) are satisfied.

[p4031] The 200 × 75 × 5 cold-formed 1.4401 channel is adequate. This rests on the stated assumption of a 5 mm internal bend radius ().

[p4032] C108 Generation Level Response

[p4033] Non-bearing column splice: 203 × 203 × 60 UKC (upper) to 254 × 254 × 89 UKC (lower), S355, external flange cover plates with 25 mm packs and double web cover plates, M24 8.8 bolts in 26 mm holes

[p4034] Design basis. BS EN 1993-1-8:2005 + UK NA; BS EN 1993-1-1 + UK NA; SCI P358 (non-bearing column splices); SCI P363 section data. ,  [UK NA].

[p4035] 2.1 Actions and component forces

[p4036] ULS actions (persistent/transient, supplied design components):

[p4039] Upper section 203 × 203 × 60 UKC [P363]: , , ,  mm,  cm². Lower section 254 × 254 × 89 UKC: , ,  mm. All parts are S355. The cover plates (12 and 8 mm) and the upper-column web and flanges (≤ 16 mm) have  N/mm² and  N/mm² [BS EN 10025-2]. The 25 mm packs act only as fillers.

[p4040] Force distribution (non-bearing splice with a 10 mm gap: all forces pass through the cover plates [P358]). Axial force is shared in proportion to the areas of the smaller (upper) section, and the moment is carried by the flanges:

[p4045] The other flange carries  kN, still in compression, so there is no net tension in the splice.

[p4046] Upper-column web demand:  kN (axial), plus  kN (transverse).

[p4047] 2.2 Flange cover plates

[p4048] Cover plate in compression (210 × 12 mm,  mm²):  kN. Across the splice the bolt pitch is 110 mm, and . Local buckling between the fasteners must therefore be checked, with buckling length  mm [EN 1993-1-8, Table 3.3 note 2]:

[p4051] Flange bolts — eight per column section, single shear, M24 8.8.

[p4052] Shear (thread in the shear plane) [Table 3.4]:  kN.

[p4053] Packing (upper section,  mm ) [3.6.1(12)]: , so  kN.

[p4054] Long joint [3.8]:  mm  mm, so .

[p4055] Bearing [Table 3.4], cover plate (12 mm): .

[p4056] End rows, :  kN.

[p4057] Inner rows, :  kN.

[p4058] Column flanges: upper (14.2 mm) 248.5 kN; lower (17.3 mm) 302.7 kN. Neither governs.

[p4059] Group resistance [3.7(1)]. Shear governs every bolt, so :

[p4060] 2.3 Web cover plates

[p4061] Two cover plates 150 × 8 mm ( mm²,  kN). With , buckling between the fasteners is checked over  mm: , curve c, :

[p4063] Web bolt group — four bolts per column section, in double shear. Per bolt, the axial share is  kN. The shear  acts at the splice centreline,  mm from the group centroid, giving  kNm. With bolts at  mm,  mm², so the torsional component per direction is  kN. Critical bolt:

[p4065] Resistances per bolt:

[p4066] Shear:  kN (double shear).

[p4067] Bearing on the two 8 mm cover plates (, , , ; ): end rows  kN; inner rows  kN.

[p4068] Long joint:  mm, so no reduction.

[p4069] The cover-plate group resistance is  kN  ✓ (0.54). The upper-column web governs; see Step 4.

[p4070] 2.4 Upper column web

[p4071] Longitudinal end distance from the gap and pitch. The 110 mm pitch across the splice straddles the 10 mm gap symmetrically:

[p4073] Bearing on the 9.4 mm web [Table 3.4].  mm is used conservatively for the end row, whatever the load direction. Transverse edge distance  mm (supplied),  mm.

[p4075] End row: , so  kN

[p4076] Inner row: , so  kN

[p4077] Shear:  kN (double shear)  for all bolts, so the group resistance is  [3.7(1)]:

[p4079] Resultant on the critical bolt:  kN  kN ✓ (0.78).

[p4080] 2.5 Structural integrity scope

[p4081] Robustness requires the splice to act as a vertical tie. It must resist an accidental design tension equal to the largest design vertical reaction applied to the column from any one storey, 460 kN (supplied) [BS EN 1991-1-7, Annex A (A.6); SCI P358 tying provisions, with  per the UK NA to BS EN 1993-1-8].

[p4082] That verification (bolts in shear under tension, block tearing and bearing with the tension-direction end distances, cover-plate and net-section tension) is not performed here, as instructed. The compression and shear checks above do not demonstrate tying adequacy. In particular, under tension the end distance  mm and the gap-side end distances become directly loaded, so the tying check must be carried out separately.

[p4083] Conclusions

[p4084] The 1767 kN compression and 15 kNm moment give 752.7 kN in the compression-flange cover plate and 415.2 kN through the web cover plates. There is no net tension.

[p4085] The governing checks are the upper flange bolt group, reduced by the 25 mm packs (), and the flange cover-plate buckling between fasteners: both 0.86.

[p4086] With  mm derived from the gap and pitch, the upper-column web bearing, bolt shear and resultant checks are satisfied (≤ 0.78).

[p4087] The splice components are adequate for the supplied ULS actions. The 460 kN structural-integrity tie must still be verified separately; it is outside this task.

[p4088] C039 – Bolted cover-plate splice, 457 × 191 × 67 UKB (BS EN + UK NA)

[p4089] Result: all assessed components pass. Governing check: beam-web bearing at the corner web bolt, U = 0.88. Method: BS EN 1993-1-8 component checks with the UK NA; actions shared per SCI P398 beam-splice practice.

[p4090] 2.1 Section data materials and factors

[p4091] 457 × 191 × 67 UKB (SCI P363): h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2 mm; A = 8550 mm²; Iy = 29 380 cm⁴.

[p4092] S275 (EN 10025-2 via NA): all parts ≤ 16 mm, fy = 275, fu = 410 N/mm². M20 8.8: As = 245 mm², d0 = 22 mm, Fp,C = 0.7 fub As = 137.2 kN (EN 1993-1-8 3.9.1(2)).

[p4093] γM0 = γM1 = 1.0; γM2 = 1.10 net section/block tearing (UK NA to BS EN 1993-1-1 NA.2.15); γM2 = 1.25 bolts/bearing; γM3,ser = 1.10 (UK NA to BS EN 1993-1-8, Table 2.1).

[p4094] Category B (EN 1993-1-8 3.4.1(1)b, Table 3.2): SLS Fv,Ed,ser ≤ Fs,Rd,ser; ULS Fv,Ed ≤ Fv,Rd and Fv,Ed ≤ Fb,Rd.

[p4095] Assumption: for sharing actions the beam is idealised as three rectangles (root fillets excluded). Af = 189.9 × 12.7 = 2412 mm²; Aw = (453.4 − 25.4) × 8.5 = 3638 mm²; ΣA = 8461 mm². If = 23 426 cm⁴, Iw = 8.5 × 428³/12 = 5554 cm⁴, ΣI = 28 980 cm⁴, Iw/ΣI = 0.1916.

[p4096] 2.2 Distribution of splice actions

[p4097] The web carries all shear V (150 / 100 kN). V acts at the joint centreline, so it is eccentric by e to each web bolt-group centroid.

[p4098] 2.3 Bolt strengths and selected arrangement

[p4099] Fv,Rd = αv fub As/γM2 = 0.6 × 800 × 245/1.25 = 94.1 kN per threaded plane (EN 1993-1-8 Table 3.4). Web bolts (double shear) 188.2 kN; flange bolts 94.1 kN.

[p4100] Fs,Rd,ser = ks n μ Fp,C/γM3,ser (Eq. 3.6), ks = 1.0 (Table 3.6), μ = 0.5 (Table 3.7, Class A): web n = 2 → 1.0 × 2 × 0.5 × 137.2/1.1 = 124.7 kN; flange n = 1 → 62.4 kN.

[p4101] Spacing (Table 3.3): smallest e1/e2 = 30 mm ≥ 1.2d0 = 26.4; p1 = 80 ≥ 2.2d0 = 48.4; p2 = 85 ≥ 2.4d0 = 52.8; compression p1 across joint 120 ≤ min(14t, 200) = 168 mm. Long-joint length Lj = 160 mm < 15d = 300 mm → βLf = 1.0 (3.8).

[p4102] Flange bolts (compression flange governs, 6 bolts per half): ULS 409.61/6 = 68.3 kN ≤ 94.1 (U = 0.73); SLS 272.46/6 = 45.4 kN ≤ 62.4 (U = 0.73). Bearing is checked in 2.9.

[p4103] Preloaded 8.8 bolts with Class A faying surfaces meet the Category B requirements; the arrangement is suitable.

[p4104] 2.4 Web bolt group actions at ULS and SLS

[p4105] Bolt coordinates from the group centroid: x = ±42.5 mm, y = 0, ±120 mm; Σr² = 6 × 42.5² + 4 × 120² = 68 437.5 mm². Corner bolt (elastic method): Fh = Mt y/Σr² + Nw/6; Fv = V/6 + Mt x/Σr².

[p4106] ULS: Fh = 55.20 × 10³ × 120/68 437.5 + 64.49/6 = 96.79 + 10.75 = 107.5 kN; Fv = 150/6 + 55.20 × 10³ × 42.5/68 437.5 = 25.0 + 34.3 = 59.3 kN; FR = 122.8 kN ≤ Fv,Rd = 188.2 kN → U = 0.65. OK.

[p4107] SLS: Fh = 64.42 + 7.17 = 71.6 kN; Fv = 16.7 + 22.8 = 39.5 kN; FR = 81.7 kN ≤ Fs,Rd,ser = 124.7 kN → U = 0.66. No slip.

[p4108] 2.5 Flange plate tension and block tearing

[p4109] Ft = 324.1 kN; plate 180 × 12 mm, two bolt lines at 120 mm gauge, e2 = 30 mm.

[p4110] Npl,Rd = A fy/γM0 = 2160 × 275 = 594.0 kN (EN 1993-1-1 6.2.3, Eq. 6.6).

[p4111] Nu,Rd = 0.9 Anet fu/γM2 = 0.9 × (180 − 44) × 12 × 410/1.1 = 547.5 kN (Eq. 6.7).

[p4112] Block tearing (EN 1993-1-8 3.10.2(2), Eq. 3.9): Anv = 2 × (60 + 160 − 2.5 × 22) × 12 = 3960 mm². Centre block: Ant = (120 − 22) × 12 = 1176 mm² → 410 × 1176/1.1 + 275 × 3960/√3 = 438.3 + 628.7 = 1067 kN. Two edge strips: Ant = 2 × (30 − 11) × 12 = 456 mm² → 170.0 + 628.7 = 798.7 kN.

[p4113] Governing Nt,Rd = 547.5 kN ≥ 324.1 kN → U = 0.59. OK.

[p4114] 2.6 Flange plate compression buckling

[p4115] Fc = 409.6 kN. EN 1993-1-8 Table 3.3 note: buckling between fasteners can be ignored when p1/t < 9ε = 8.32. Pitch 80/12 = 6.7 passes; the cross-joint gap 120/12 = 10.0 does not, so it is checked with Lcr = 0.6 × 120 = 72 mm (as specified).

[p4116] i = t/√12 = 3.46 mm; λ̄ = (72/3.46)/(93.9ε) = 20.78/86.80 = 0.239 (EN 1993-1-1 6.3.1.3).

[p4117] Curve c for a solid plate (Table 6.2), α = 0.49 (Table 6.1): Φ = 0.5[1 + 0.49(0.239 − 0.2) + 0.239²] = 0.538; χ = 0.980 (Eq. 6.49).

[p4118] Nb,Rd = χ A fy/γM1 = 0.980 × 2160 × 275 = 582.1 kN ≥ 409.6 kN → U = 0.70. OK. No strut-action moment is added, as the splice is near a restraint.

[p4119] 2.7 Web plates and beam web in shear

[p4120] Web cover plates (2 × 340 × 10): gross Vpl,Rd = 6800 × 275/√3 = 1079.6 kN (EN 1993-1-1 Eq. 6.18). Net: Av,net = 2 × (340 − 3 × 22) × 10 = 5480 mm² → 5480 × 410/(√3 × 1.1) = 1179.3 kN. Block tearing per plate (EN 1993-1-8 Eq. 3.10): Anv = (50 + 240 − 2.5 × 22) × 10 = 2350 mm², Ant = (85 + 50 − 1.5 × 22) × 10 = 1020 mm² → 0.5 × 410 × 1020/1.1 + 275 × 2350/√3 = 563.2 kN, two plates 1126 kN. Governing 1079.6 kN ≥ 150 kN → U = 0.14. OK.

[p4121] Beam web: Av = A − 2btf + (tw + 2r)tf = 8550 − 4823.5 + 367.0 = 4093.6 mm² ≥ ηhwtw = 3638 mm² (η = 1.0, UK NA). Vpl,Rd = 4093.6 × 275/√3 = 649.9 kN → U = 0.23. hw/tw = 50.4 ≤ 72ε/η = 66.6, so no shear buckling check (6.2.6(6)). Net section at the bolt line = (4093.6 − 3 × 22 × 8.5) × 410/(√3 × 1.1) = 760.2 kN (not governing). Block tearing does not apply to the unnotched web.

[p4122] 2.8 Web plates under combined actions

[p4123] Actions on the two plates: V = 150 kN, Nw = 64.5 kN, M = Mt = 55.20 kNm. This is conservative: the moment at the inner bolt-line net section is Mw + 0.07V = 48.8 kNm.

[p4124] VEd/Vpl,Rd = 0.14 < 0.5, so fy is not reduced (EN 1993-1-1 6.2.8(2)).

[p4125] Holes in the tension half (6.2.5(4), (5)): 0.9 × 2740 × 410/1.1 = 919 kN < 3400 × 275 = 935 kN, so holes are deducted.

[p4126] Net properties: Inet = 2[10 × 340³/12 − 2 × 220 × 120² − 3 × 10 × 22³/12] = 5278 cm⁴; Wnet = 310.5 cm³; Anet = 5480 mm².

[p4127] Elastic check (6.2.1(7)): σ = 55.20 × 10⁶/310 479 + 64 490/5480 = 177.8 + 11.8 = 189.6 N/mm² ≤ fy/γM0 = 275 → U = 0.69. OK.

[p4128] 2.9 Separate bearing checks for the beam web and cover plates

[p4129] EN 1993-1-8 Table 3.4: Fb,Rd = k1 αb fu d t/γM2; αb = min(αd, fub/fu = 1.95, 1.0), αd = e1/3d0 (end) or p1/3d0 − 1/4 (inner); k1 = min(2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5). Each direction uses that component's own geometry.

[p4130] Beam web, combined directions: √[(107.5/139.4)² + (59.3/139.4)²] = 0.88 ≤ 1.0. OK (governs).

[p4131] Each web cover plate: √[(53.8/124.2)² + (29.6/124.2)²] = 0.49. OK.

[p4132] Flange cover plate 68.3/151.6 = 0.45; beam flange 0.36. OK. End-bolt bearing is used for both flanges, which is conservative for the compression flange.

[p4133] Conclusion: the fixed Category B splice passes every assessed check (bolt shear and slip, flange-plate tension, block tearing and buckling, shear, combined actions and bearing). The minimum margin is beam-web bearing (U = 0.88). Not assessed: member resistance away from the splice and fatigue.

[p4134] C041 – One-sided welded beam-to-column joint, 305 × 165 × 46 UKB to 533 × 210 × 82 UKB (BS EN + UK NA)

[p4135] Result: the unstiffened column fails in both the tension zone (U = 1.42) and the compression zone (U = 1.75). The panel shear (U = 0.74) and the fixed stiffeners (tension U = 0.93, compression U = 0.76) pass, so the stiffened joint is adequate locally. Method: BS EN 1993-1-8 6.2.6 welded-joint components; stiffeners per BS EN 1993-1-5 9.1 and 9.4 with SCI P398 practice.

[p4136] 2.1 Section data and resistance factors

[p4137] Beam 305 × 165 × 46 UKB (SCI P363): h = 306.6, b = 165.7, tw = 6.7, tf = 11.8, r = 8.9 mm; A = 5875 mm²; Wpl,y = 720 cm³.

[p4138] Column 533 × 210 × 82 UKB: hc = 528.3, bc = 208.8, twc = 9.6, tfc = 13.2, rc = 12.7 mm; A = 10 469 mm²; dwc = 476.5 mm.

[p4139] S275, all parts ≤ 16 mm: fy = 275, fu = 410 N/mm²; ε = 0.924; E = 210 000 N/mm². γM0 = γM1 = 1.0 (UK NA to BS EN 1993-1-1).

[p4140] Avc = A − 2bctfc + (twc + 2rc)tfc = 10 469 − 5512 + 462 = 5419 mm² ≥ ηhwtw = 4818 mm² (EN 1993-1-1 6.2.6(3)).

[p4141] One-sided joint: β = 1 (EN 1993-1-8 Table 5.4), so ω = ω1 (Table 6.3). The column flanges are restrained in position, so the sway mode of web buckling is excluded (6.2.6.2(3)).

[p4142] 2.2 Beam flange forces

[p4143] z = hb − tfb = 294.8 mm (EN 1993-1-8 Figure 6.15, welded joint).

[p4144] Ff = MEd/z = 170 × 10³/294.8 = 576.7 kN (tension in one flange, compression in the other).

[p4145] Beam check (6.2.6.7): Mc,Rd = 720 × 275 = 198.0 kNm, giving Fc,fb,Rd = 198.0/0.2948 = 671.6 kN ≥ 576.7 kN (U = 0.86). VEd = 57 kN < 0.5Vpl,Rd = 0.5 × 357.7 kN, so Mc,Rd is not reduced.

[p4146] 2.3 Unstiffened tension zone

[p4147] Column web in transverse tension (6.2.6.3, Eq. 6.15–6.16): ab = 10/√2 = 7.07 mm; beff,t,wc = tfb + 2√2ab + 5(tfc + s) = 11.8 + 20.0 + 5(13.2 + 12.7) = 161.3 mm, with s = rc.

[p4148] ω1 = 1/√[1 + 1.3(beff twc/Avc)²] = 1/√[1 + 1.3(161.3 × 9.6/5419)²] = 0.951.

[p4149] Ft,wc,Rd = ω beff twc fy/γM0 = 0.951 × 161.3 × 9.6 × 275 = 404.9 kN.

[p4150] Column flange in transverse bending (6.2.6.4.3, Eq. 6.20–6.22): k = (tfc/tfb)(fy,fc/fy,fb) = 1.12, so k = 1.0. beff,b,fc = twc + 2s + 7ktfc = 9.6 + 25.4 + 92.4 = 127.4 mm ≥ (fy,fb/fu,fb)bb = 111.1 mm, so the width condition of 6.2.6.4.3(3) is met. Ffc,Rd = 127.4 × 11.8 × 275 = 413.4 kN.

[p4151] Governing unstiffened resistance 404.9 kN < 576.7 kN → U = 1.42, fails; tension stiffening is required.

[p4152] 2.4 Unstiffened compression zone

[p4153] Column web in transverse compression (6.2.6.2, Eq. 6.9): beff,c,wc = 161.3 mm (Eq. 6.10); kwc = 1.0, since no column axial or bending stress acts at the zone (6.2.6.2(2)).

[p4154] λ̄p = 0.932√(beff dwc fy/(E twc²)) = 0.932√(161.3 × 476.5 × 275/(210 000 × 9.6²)) = 0.974 > 0.72, so ρ = (λ̄p − 0.2)/λ̄p² = 0.816 (Eq. 6.13–6.14).

[p4155] Fc,wc,Rd = min(ωkwc beff twc fy/γM0 = 404.9; ωkwcρ beff twc fy/γM1 = 330.3) = 330.3 kN.

[p4156] 330.3 kN < 576.7 kN → U = 1.75, fails; compression stiffening is required. The beam flange itself passes (2.2, U = 0.86).

[p4157] 2.5 Column web panel shear

[p4158] Applicability: dwc/twc = 476.5/9.6 = 49.6 ≤ 69ε = 63.8 (6.2.6.1(1)).

[p4159] Vwp,Rd = 0.9 fy Avc/(√3γM0) = 0.9 × 275 × 5419/√3 = 774.3 kN (Eq. 6.7).

[p4160] Vwp,Ed = (Mb1,Ed − Mb2,Ed)/z − (Vc1,Ed − Vc2,Ed)/2 = 170 × 10³/294.8 = 576.7 kN (EN 1993-1-8 5.3(3), Eq. 5.3). Column shears are not supplied and are taken as zero, which is conservative for this one-sided case.

[p4161] 576.7 ≤ 774.3 kN → U = 0.74. OK, with no supplementary web plate needed. The stiffener frame bonus Vwp,add,Rd (6.2.6.1(4)) is not needed.

[p4162] 2.6 Fixed tension stiffeners

[p4163] Pair of partial-depth plates, 90 × 15 mm, 225 mm long, with 15 mm corner chamfers.

[p4164] Fit: bs = 90 mm ≤ (bc − twc)/2 = 99.6 mm. The total stiffener width 2 × 90 + 9.6 = 189.6 mm exceeds the beam flange width of 165.7 mm.

[p4165] Tension resistance at the chamfered (net) section, carrying the full flange force with no web share (conservative): As,net = 2 × (90 − 15) × 15 = 2250 mm². Ns,Rd = 2250 × 275/γM0 = 618.8 kN ≥ 576.7 kN → U = 0.93. OK.

[p4166] Load transfer into the column web along the stiffener length (two web shear planes, EN 1993-1-1 Eq. 6.18): 2 × 225 × 9.6 × 275/√3 = 685.9 kN ≥ 576.7 kN → U = 0.84. OK.

[p4167] The arrangement is adequate. Column-flange bending (2.3) is suppressed by the stiffeners.

[p4168] 2.7 Fixed compression stiffeners

[p4169] Pair of full-depth plates, 80 × 10 mm, between the column flanges, with 15 mm chamfers.

[p4170] Outstand: 80/10 = 8.0 ≤ 9ε = 8.32 (EN 1993-1-1 Table 5.2), so Class 1. Torsional buckling (EN 1993-1-5 9.2.1(8)): It/Ip = (10/80)² = 0.0156 ≥ 5.3fy/E = 0.0069. OK.

[p4171] Bearing at the loaded flange (net stiffener area plus the unstiffened web yield resistance; web buckling is checked on the cruciform below): 2 × (80 − 15) × 10 × 275 + 404.9 = 357.5 + 404.9 = 762.4 kN ≥ 576.7 kN → U = 0.76. OK.

[p4172] Buckling (EN 1993-1-5 9.1(2) and 9.4(2)): the effective section is the stiffeners plus 15εtw = 133.1 mm of web each side, giving a web strip 276.2 mm wide. A = 10 × 169.6 + 266.2 × 9.6 = 4252 mm²; I = 10 × 169.6³/12 + 266.2 × 9.6³/12 = 408.5 cm⁴; i = 31.0 mm.

[p4173] Buckling length l = clear distance between flanges = 528.3 − 2 × 13.2 = 501.9 mm (as specified). λ̄ = (501.9/31.0)/86.8 = 0.187 ≤ 0.2, so χ = 1.0 (curve c, EN 1993-1-1 6.3.1.2(4)).

[p4174] Nb,Rd = 4252 × 275 = 1169 kN ≥ 576.7 kN → U = 0.49. OK.

[p4175] 2.8 Verification conclusion and scope

[p4176] With the fixed stiffeners, the local column resistance is adequate for MEd = 170 kNm. The governing component is the tension stiffener section (U = 0.93). Not verified: the beam-flange and beam-web welds, and the stiffener welds, whose sizes are not supplied. These welds must develop the stiffener forces. The column member and the global joint classification are also outside the scope.

[p4177] C110 – Tension rod Ø50 to plate: flare-groove and slotted fillet weld options (SS EN + Singapore NA)

[p4178] Result: the rod gross section passes (U = 0.37). Option 1 flare-groove welds pass (U = 0.82 by the directional method). Option 2 fillet welds pass (U = 0.90). Method: SS EN 1993-1-1 6.2.3 for the rod; SS EN 1993-1-8 4.5.3 for welds; weld design action 2 × 200 = 400 kN, as specified.

[p4179] 2.1 Material and rod resistance

[p4180] S275 rod, plate and matching weld metal: fu = 410 N/mm² (EN 10025-2, 3–100 mm); βw = 0.85 (SS EN 1993-1-8 Table 4.1). γM0 = 1.0, γM2 = 1.25 (Singapore NA). fvw,d = fu/(√3βwγM2) = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm² (Eq. 4.4).

[p4181] Rod design yield strength fy = 275 N/mm², as specified. EN 10025-2 would give 255 N/mm² for a 40–63 mm bar, which would still give 500.7 kN and pass.

[p4182] A = π × 25² = 1963.5 mm²; Npl,Rd = A fy/γM0 = 1963.5 × 275/1.0 = 540.0 kN (Eq. 6.6).

[p4183] NEd = 200 kN ≤ 540.0 kN → U = 0.37. OK.

[p4184] 2.2 Option 1 flare groove welds

[p4185] Model: two longitudinal runs of L = 150 mm, one each side of the rod at the plate surface. Throat a = 3R/8 = 3 × 25/8 = 9.375 mm (assigned, as specified). The amplified action Fw = 400 kN acts along the rod axis at e = R = 25 mm from the plate surface. Treatment: a partial-penetration groove weld designed as a deep-penetration fillet (SS EN 1993-1-8 4.7.2(1)).

[p4186] Moment on the weld group: M = 400 × 25 = 10 000 kNmm. It is resisted by forces normal to the plate, varying linearly along the two runs. Weld-line modulus Zw = 2L²/6 = 7500 mm.

[p4187] Longitudinal force: fL = 400/(2 × 150) = 1.333 kN/mm.

[p4188] Transverse (peel) force at the run ends: fT = M/Zw = 10 000/7500 = 1.333 kN/mm.

[p4189] Throat stresses with θ = 45° between fT and the throat plane: σ⊥ = τ⊥ = 1333 × 0.707/9.375 = 100.5 N/mm²; τ∥ = 1333/9.375 = 142.2 N/mm².

[p4190] Directional method (4.5.3.2, Eq. 4.1): √[100.5² + 3(100.5² + 142.2²)] = 317.9 N/mm² ≤ fu/(βwγM2) = 385.9 N/mm². Also σ⊥ = 100.5 ≤ 0.9fu/γM2 = 295.2 N/mm². U = 0.82. OK.

[p4191] Equivalent per-length form: Fw,L,Rd = 222.8 × 9.375 = 2.089 kN/mm; Fw,T,Rd = K Fw,L,Rd = 1.225 × 2.089 = 2.558 kN/mm, with K = √3/√(1 + 2cos²45°). (1.333/2.089)² + (1.333/2.558)² = 0.679, so √ = 0.82.

[p4192] The simplified method (4.5.3.3) is also satisfied: √(1.333² + 1.333²) = 1.886 ≤ 2.089 kN/mm (U = 0.90).

[p4193] Detailing: L = 150 mm ≥ max(30 mm, 6a = 56 mm) (4.5.2(2)); L ≤ 150a, so βLw = 1.0 (4.11). Qualifying a procedure to achieve a = 3R/8 with GMAW is outside the task.

[p4194] 2.3 Option 2 symmetric fillet welds

[p4195] Model: four longitudinal runs of 100 mm with a = 5 mm, symmetric about the 25 mm plate. There is no eccentricity, so the force is shared equally.

[p4196] fL = 400/(4 × 100) = 1.000 kN/mm.

[p4197] Fw,Rd = fvw,d a = 222.8 × 5 = 1.114 kN/mm (4.5.3.3, Eq. 4.3). As a stress check: τ∥ = 200 N/mm², and √3 × 200 = 346 ≤ 385.9 N/mm².

[p4198] 1.000 ≤ 1.114 kN/mm → U = 0.90. OK.

[p4199] Detailing: 100 mm ≥ max(30, 6a = 30) mm; a ≥ 3 mm; Lw ≤ 150a, so βLw = 1.0.

[p4200] Conclusion: the rod gross section and both fixed weld options are adequate for the specified 400 kN weld design action. Option 1 is the less utilised arrangement (0.82 against 0.90). Outside the stated scope and not verified: the plate, and the slotted-rod net section at the slot end. That net section is not a minor check. For a 25 mm slot through the full diameter, Anet ≈ 768 mm² and Nu,Rd = 0.9Anet fu/γM2 ≈ 258 kN (indicative only, slot geometry not supplied).

[p4201] C111 – Rod and turnbuckle assembly: connecting plate, single M24 bolt, support welds (SS EN + Singapore NA)

[p4202] Result: all assessed components pass for 80 kN. Governing check: bolt shear, U = 0.59. Method: SS EN 1993-1-1 6.2.3 for the plate; SS EN 1993-1-8 Table 3.4 and 3.6.1(10) for the bolt; 4.3.2.1, 4.5.2 and 4.5.3.2 for skewed fillet welds.

[p4203] 2.1 Connecting plate in tension

[p4204] Plate 120 × 15 mm, S275 (t ≤ 16 mm): fy = 275, fu = 410 N/mm²; γM0 = 1.0, γM2 = 1.10 (Singapore NA, as stated in the common basis).

[p4205] Npl,Rd = 120 × 15 × 275/1.0 = 495.0 kN (Eq. 6.6).

[p4206] Nu,Rd = 0.9Anet fu/γM2 = 0.9 × (120 − 26) × 15 × 410/1.1 = 473.0 kN (Eq. 6.7). With γM2 = 1.25 it would be 416.2 kN.

[p4207] With one bolt, block tearing reduces to end tear-out: 2(e1 − d0/2)t fy/√3 = 2 × 47 × 15 × 275/√3 = 223.9 kN. This is also covered by αd in bearing (2.2).

[p4208] Nt,Rd = 473.0 kN ≥ 80 kN → U = 0.17. OK.

[p4209] 2.2 Bolt shear and plate bearing

[p4210] M24 8.8, As = 353 mm², d0 = 26 mm. Fv,Rd = 0.6 × 800 × 353/1.25 = 135.6 kN for one threaded plane (Table 3.4). U = 80/135.6 = 0.59. OK.

[p4211] Spacing (Table 3.3): e1 = 60 mm and e2 = 60 mm, both ≥ 1.2d0 = 31.2 mm.

[p4212] Bearing (Table 3.4): αb = min(e1/3d0 = 60/78 = 0.769; fub/fu = 1.95; 1.0) = 0.769. k1 = min(2.8 × 60/26 − 1.7 = 4.76; 2.5) = 2.5. Fb,Rd = 2.5 × 0.769 × 410 × 24 × 15/1.25 = 227.1 kN.

[p4213] Single-lap joint with one bolt row (3.6.1(10)): Fb,Rd ≤ 1.5fu d t/γM2 = 1.5 × 410 × 24 × 15/1.25 = 177.1 kN, which governs. Hardened washers are required under the head and the nut.

[p4214] 80 ≤ 177.1 kN → U = 0.45. OK.

[p4215] 2.3 Support attachment welds

[p4216] Two 120 mm segments with 10 mm equal legs and matching S275 metal: βw = 0.85, fu/(βwγM2) = 385.9 N/mm². Both fusion-face angles, 60° and 120°, lie within the 60–120° range allowed for fillet welds (4.3.2.1(1)).

[p4217] Effective throat = height of the inscribed triangle (4.5.2(1), Figure 4.3): a = z cos(ψ/2). Upper (ψ = 60°): a = 10cos30° = 8.66 mm. Lower (ψ = 120°): a = 10cos60° = 5.00 mm.

[p4218] Transverse force F at angle θ to the throat plane: σ⊥ = F sinθ/a, τ⊥ = F cosθ/a, τ∥ = 0. Eq. 4.1 then gives Fw,T,Rd = a fu/[βwγM2√(1 + 2cos²θ)].

[p4219] The second criterion of Eq. 4.1 is met with a large margin: upper σ⊥ = 381.7 × sin30°/8.66 = 22.0 N/mm² and lower σ⊥ = 285.0 × sin60°/5.0 = 49.4 N/mm², both ≤ 0.9fu/γM2 = 295.2 N/mm².

[p4220] Cross-check by the simplified method (4.5.3.3): (8.66 + 5.00) × 222.8 × 120 = 365.2 kN ≥ 80 kN (U = 0.22).

[p4221] Detailing: L = 120 mm ≥ max(30, 6a); a ≥ 3 mm. OK.

[p4222] Conclusion: the connecting plate (U = 0.17), the M24 bolt in shear (U = 0.59), plate bearing (U = 0.45) and the support welds (U = 0.18) are adequate for 80 kN. As stated in the task, this does not cover the turnbuckle rating, the threaded-rod resistance or the supporting member.

[p4223] C112 – Stiffened extended fin plate: classification, L-section moment, welds (SS EN + Singapore NA)

[p4224] Result: stiffening changes the fin plate from long to short. The elastic first-yield criterion is not strictly met: MEd = 5.00 kNm against Mel,Rd = 4.99 kNm, U = 1.002, a 0.2 % shortfall. The welds pass (U = 0.40 and 0.44). The plastic resistance (9.03 kNm) is reported as supplementary only and does not change this verdict. Method: SCI P358 fin-plate classification; SS EN 1993-1-1 6.2.5 elastic resistance; SS EN 1993-1-8 4.5.3.

[p4225] 2.1 Fin plate classification

[p4226] SCI P358 classifies a fin plate as short when tp/zp ≥ 0.15, i.e. zp ≤ 10/0.15 = 66.7 mm here. A long fin plate needs the lateral–torsional buckling check.

[p4227] Before stiffening: tp/zp = 10/137.4 = 0.073 < 0.15 → long fin plate.

[p4228] After stiffening: tp/zp = 10/50 = 0.20 ≥ 0.15 → short fin plate. Fin-plate LTB no longer governs.

[p4229] 2.2 Governing section geometry

[p4230] The L is made of the stiffener rectangle (100 × 12 mm) and the clear fin-plate leg (10 × 72.4 mm) directly below it, with no overlap: total depth 84.4 mm, width 100 mm. Axis: the L bends about its axis parallel to the stiffener width. This carries the fin-plate in-plane moment at the new effective support.

[p4231] Areas: A1 = 1200 mm² (centroid 78.4 mm above the leg tip); A2 = 724 mm² (36.2 mm); A = 1924 mm².

[p4232] Neutral axis: ȳ = (1200 × 78.4 + 724 × 36.2)/1924 = 62.52 mm above the leg tip, 21.88 mm below the stiffener top.

[p4233] I = 100 × 12³/12 + 1200 × 15.88² + 10 × 72.4³/12 + 724 × 26.32² = 113.5 cm⁴.

[p4234] Wel,min = 113.48 × 10⁴/62.52 = 18.15 cm³ (leg tip); Wel,top = 51.87 cm³.

[p4235] Class (SS EN 1993-1-1 Table 5.2): stiffener outstand beyond the leg 90/12 = 7.5 and leg 72.4/10 = 7.24, both ≤ 9ε = 8.32, so Class 1. S275, t ≤ 16 mm: fy = 275 N/mm²; γM0 = 1.0.

[p4236] 2.3 Elastic nominal moment check

[p4237] MEd = VEd × zeff = 100 × 0.050 = 5.00 kNm, the moment at the effective support line after stiffening. The task reserves the 100 mm arm for the primary attachment welds (2.5).

[p4238] Mel,Rd = Wel,min fy/γM0 = 18 151 × 275/1.0 = 4.99 kNm (SS EN 1993-1-1 Eq. 6.14 with Wel).

[p4239] U = 5.00/4.99 = 1.002. The first-yield criterion is not met, by 0.2 %. The fixed L reaches first yield at the leg tip at 99.8 kN shear.

[p4240] 2.4 Supplementary ideal plastic resistance

[p4241] Equal-area plastic neutral axis: 962 mm² each side, so the axis lies 9.62 mm below the stiffener top.

[p4242] Wpl = 100 × 9.62²/2 + 100 × 2.38²/2 + 724 × (2.38 + 36.2) = 32.84 cm³. Shape factor 1.81.

[p4243] Mpl = 32 842 × 275 = 9.03 kNm, giving U = 0.55. This is supplementary information only. It shows reserve beyond first yield, but it is not the specified acceptance criterion.

[p4244] 2.5 Weld resistance

[p4245] All welds have an 8 mm leg and a = 5.6 mm, matching S275 (βw = 0.85). Fw,Rd = fu a/(√3βwγM2) = 410 × 5.6/(√3 × 0.85 × 1.25) = 1.248 kN/mm (SS EN 1993-1-8 4.5.3.3).

[p4246] Stiffener to fin plate: one 290 mm run only (the internal weld is inaccessible). Longitudinal fL = 100/290 = 0.345 kN/mm. Transverse force from the 5.00 kNm moment, elastic over the run: fT = 6M/L² = 6 × 5000/290² = 0.357 kN/mm. Resultant = 0.496 kN/mm ≤ 1.248 → U = 0.40. OK (directional method gives 0.36). Because this run is single-sided, the eccentricity rule of 4.12(2) applies. Root tension must be prevented by the fin plate's own support weld, which is outside this scope.

[p4247] Two primary attachment runs of 100 mm, 446 mm apart: direct shear 100/2 = 50 kN per run, so 0.500 kN/mm. Nominal moment V × 100 mm (stiffener projection) = 10.0 kNm, resisted as a couple: 10 000/446 = 22.4 kN per run, so 0.224 kN/mm along the run. Resultant = 0.548 kN/mm ≤ 1.248 → U = 0.44. OK.

[p4248] Conclusion: the stiffener makes the fin plate short (no LTB check needed) and its welds are adequate. The local L-section sits exactly at the specified elastic limit and fails it by 0.2 % (U = 1.002). It is therefore not verified on the governing first-yield criterion, even though the supplementary plastic check passes. Outside the scope: the bolt group and the overall beam resistance.

[p4249] C114 – Hybrid beam splice, UB 533 × 210 × 92 S355: welded top flange, bolted web and bottom flange (SS EN + Singapore NA)

[p4250] Result: all assessed bolted components pass. Governing check: ULS slip of the corner web bolt, U = 0.67. Method: Category C slip-resistant bolts (SS EN 1993-1-8 3.4.1(1)c); moment shared by elastic second moments; elastic web bolt group.

[p4251] 2.1 Reference data and material basis

[p4252] UB 533 × 210 × 92 (SCI P363): h = 533.1, b = 209.3, tw = 10.1, tf = 15.6, r = 12.7 mm; A = 11 738 mm².

[p4253] S355 (EN 10025-2): t ≤ 16 mm, so fy = 355 and fu = 470 N/mm² for the beam, the 12 mm web plate and the 16 mm flange plate. ε = 0.814.

[p4254] M20 8.8 preloaded bolts, d0 = 22 mm; Fp,C = 0.7 × 800 × 245 = 137.2 kN (3.9.1(2)).

[p4255] Factors: γM0 = 1.0; γM2 = 1.10 (net/block, SS EN 1993-1-1 NA as adopted); γM2 = 1.25 (bearing); γM3 = 1.25 (ULS slip, SS EN 1993-1-8 Table 2.1).

[p4256] Hybrid joint: SS EN 1993-1-8 2.4(3) normally forbids sharing load between fasteners of different stiffness. 3.9.3 permits it for Category C bolts when the final tightening follows welding, which is specified. The bolts are therefore designed not to slip at ULS.

[p4257] 2.2 Distribution of actions

[p4258] Three-rectangle idealisation, root fillets excluded:

[p4259] Af = 209.3 × 15.6 = 3265 mm²; If = 43 734 cm⁴; Iw = 10.1 × 501.9³/12 = 10 641 cm⁴; Iw/ΣI = 0.1957.

[p4260] Web moment Mw = 100 × 0.1957 = 19.57 kNm; flange moment Mf = 80.43 kNm.

[p4261] Bottom-flange tension Ft = Mf/(h − tf) = 80.43/0.5175 = 155.4 kN. The welded top flange carries an equal compression, outside the scope.

[p4262] Web: VEd = 100 kN, NEd = 0. The bolt-group centroid lies 55 + 80/2 = 95 mm from the joint, so Mt = Mw + V e = 19.57 + 100 × 0.095 = 29.07 kNm.

[p4263] Web group of 10 bolts (x = ±40 mm; y = 0, ±80, ±160 mm): Σr² = 10 × 40² + 4(80² + 160²) = 144 000 mm².

[p4264] Corner bolt: Fh = 29.07 × 10³ × 160/144 000 = 32.3 kN; Fv = 100/10 + 29.07 × 10³ × 40/144 000 = 10.0 + 8.1 = 18.1 kN; FR = 37.0 kN.

[p4265] Bottom-flange bolts: 155.4/8 = 19.4 kN per bolt.

[p4266] 2.3 Preloaded bolt slip resistance

[p4267] Fs,Rd = ks n μ Fp,C/γM3 = 1.0 × 1 × 0.5 × 137.2/1.25 = 54.9 kN (Eq. 3.6; ks from Table 3.6; μ = 0.5 Class A from Table 3.7; one interface).

[p4268] Web corner bolt 37.0 ≤ 54.9 kN → U = 0.67. OK.

[p4269] Flange bolt 19.4 ≤ 54.9 kN → U = 0.35. OK.

[p4270] Long joint: 240 mm < 15d, so βLf = 1.0.

[p4271] 2.4 Bolt bearing in web splice components

[p4272] SS EN 1993-1-8 Table 3.4 (fub/fu = 1.70). Each direction uses that part's own edge geometry, and the two directions are combined as in the common basis.

[p4273] Web plate: √[(32.3/170.9)² + (18.1/205.1)²] = 0.21. OK.

[p4274] Beam web: √[(32.3/143.8)² + (18.1/182.7)²] = 0.25. OK.

[p4275] 2.5 Lower flange bearing and tension

[p4276] Bearing (e1 = e2 = 50 mm, p1 = 80, gauge 109.3 mm, so αb = 0.758 and k1 = 2.5): cover plate 16 mm 227.9 kN; beam flange 15.6 mm 222.2 kN. Per bolt 19.4 kN → U = 0.09. OK.

[p4277] Cover plate (209.3 × 16): Npl,Rd = 1188.8 kN; Nu,Rd = 0.9 × 2645 × 470/1.1 = 1017.0 kN. Category C needs Nnet,Rd = Anet fy/γM0 = 2645 × 355 = 938.9 kN (SS EN 1993-1-1 6.2.3(4)), which governs. U = 155.4/938.9 = 0.17. OK.

[p4278] Block tearing of the cover plate (Eq. 3.9): Anv = 2(50 + 240 − 3.5 × 22) × 16 = 6816 mm². Edge strips give Ant = 1248 mm² and 1930 kN. OK.

[p4279] Perforated beam tension flange: Nnet,Rd = (209.3 − 44) × 15.6 × 355 = 915.4 kN ≥ 155.4 kN (U = 0.17). The 6.2.5(4) test fails: 0.9Af,net fu/γM2 = 991.6 kN < Af fy = 1159.1 kN. The holes must therefore be deducted in any bending resistance of the beam at the splice. This is noted, but member bending is outside the scope.

[p4280] 2.6 Web cover plate shear and moment

[p4281] Plate 440 × 12 mm, S355; single plate.

[p4282] Shear: gross Vpl,Rd = 5280 × 355/√3 = 1082.2 kN; net (5 holes) 3960 × 470/(√3 × 1.1) = 976.9 kN. Block tearing (Eq. 3.10): Anv = (380 − 4.5 × 22) × 12 = 3372 mm², Ant = (130 − 1.5 × 22) × 12 = 1164 mm², giving 939.8 kN.

[p4283] Shear check: governing 939.8 kN ≥ 100 kN → U = 0.11. Since V/Vpl = 0.09 < 0.5, fy is not reduced.

[p4284] Bending: the tension-zone test (6.2.5(5)) gives 761 < 937 kN, so holes are deducted. Inet = 8518 − 1695 = 6823 cm⁴; Wnet = 310.2 cm³; Mel,net = 110.1 kNm.

[p4285] Bending check: Mt = 29.07 kNm ≤ 110.1 kNm → U = 0.26. OK. Mt is conservative; the inner-line value is 25.1 kNm.

[p4286] 2.7 Beam web shear at the access hole

[p4287] Below the 15 mm access hole, the section is a T: the web over 533.1 − 2 × 15.6 − 15 = 486.9 mm plus the bottom flange. Av = 0.9(A − btf) = 0.9(486.9 × 10.1 + 69) = 4488 mm² (SS EN 1993-1-1 6.2.6(3)e).

[p4288] Vpl,Rd = 4488 × 355/√3 = 919.9 kN.

[p4289] Net through 5 holes: (486.9 − 110) × 10.1 × 470/(√3 × 1.1) = 939.1 kN.

[p4290] hw/tw = 49.7 ≤ 72ε/η = 58.6, so there is no shear buckling (6.2.6(6)).

[p4291] 100 ≤ 919.9 kN → U = 0.11. OK.

[p4292] 2.8 Conclusion and task boundary

[p4293] Within the bolted-component scope, the splice is adequate. Utilisations: slip 0.67 (governs), web bearing 0.25, flange bearing 0.09, flange net tension 0.17, web plate 0.11 in shear and 0.26 in bending, and beam web at the access hole 0.11. Not assessed: the upper-flange weld and the joint's resistance classification. The net-flange deduction affects member bending only.

[p4294] C115 – Double fin plate, UB 610 × 229 × 113 secondary to primary, S355 (SS EN + Singapore NA)

[p4295] Result: all assessed components pass. Governing check: bolt shear in the eccentric group, U = 0.53. The C-weld follows (U = 0.50). Method: SCI P358 fin-plate checks with SS EN 1993-1-8 resistances. Each assembly carries 300/2 = 150 kN through six bolts.

[p4296] 2.1 Reference data and material basis

[p4297] UB 610 × 229 × 113 (SCI P363): h = 607.6, b = 228.2, tw = 11.1, tf = 17.3, r = 12.7 mm. S355: web fy = 355 (t ≤ 16), fu = 470 N/mm².

[p4298] Plates 12 mm S355: fy = 355, fu = 470 N/mm². M20 8.8 bolts, non-preloaded, threads in the single shear plane, d0 = 22 mm.

[p4299] Factors: γM0 = γM1 = 1.0; γM2 = 1.10 (net/block); γM2 = 1.25 (bolts/bearing/welds). Weld βw = 0.90.

[p4300] Plate geometry: hp = 430 mm; lower e1 = 50 mm; derived upper e1 = 430 − 50 − 5 × 60 = 80 mm; e2 = 50 mm; z = 120 mm.

[p4301] 2.2 Eccentric bolt group shear

[p4302] Per assembly: V = 150 kN; M = Vz = 150 × 0.120 = 18.0 kNm. Bolts at y = ±30, ±90, ±150 mm, so Σy² = 63 000 mm².

[p4303] Top/bottom bolt: Fh = 18 000 × 150/63 000 = 42.9 kN; Fv = 150/6 = 25.0 kN; FR = 49.6 kN. This equals the SCI P358 form V√[1 + (nβ)²]/n with β = 6z/[n(n + 1)p1] = 0.286.

[p4304] Fv,Rd = 0.6 × 800 × 245/1.25 = 94.1 kN (SS EN 1993-1-8 Table 3.4). 49.6 ≤ 94.1 kN → U = 0.53. OK.

[p4305] 2.3 Directional bearing in the connected components

[p4306] Table 3.4 resistances. Vertical: αb = min(50/66, 60/66 − 1/4, 1.0) = 0.659 (inner bolts govern), k1 = min(2.8 × 50/22 − 1.7, 2.5) = 2.5. Horizontal: αb = e2/3d0 = 0.758, k1 = min(2.8 × 50/22 − 1.7, 1.4 × 60/22 − 1.7, 2.5) = 2.12.

[p4307] Both pass; the secondary web governs at U = 0.37.

[p4308] 2.4 Plate shear and block tearing

[p4309] Gross shear (SCI P358): VRd,g = hp tp fy/(1.27√3γM0) = 430 × 12 × 355/(1.27√3) = 832.7 kN.

[p4310] Net shear: tp(hp − 6d0) fu/(√3γM2) = 12 × 298 × 470/(√3 × 1.1) = 882.1 kN.

[p4311] Block tearing (Eq. 3.10): the bolts load the plate downwards, so the tension plane is at the top bolt and the shear plane runs down to the plate bottom. Ant = 12(50 − 11) = 468 mm²; Anv = 12(430 − 80 − 5.5 × 22) = 2748 mm². Veff,2,Rd = 0.5 × 470 × 468/1.1 + 355 × 2748/√3 = 663.2 kN. The opposite pattern gives 737.0 kN.

[p4312] Governing 663.2 kN ≥ 150 kN → U = 0.23. OK.

[p4313] 2.5 Long plate and secondary web checks

[p4314] Classification (SCI P358): tp/z = 12/120 = 0.10 < 0.15, so the plate is long and lateral-torsional buckling must be checked. Plate in-plane bending needs no separate check, since hp = 430 ≥ 2.73z = 328 mm.

[p4315] Long-plate resistance (SCI P358): VRd = min[Wel/z × fp,LT/(0.6γM1); Wel fy/(zγM0)], with Wel = 12 × 430²/6 = 369.8 cm³. Slenderness λLT = 2.8√(zhp/1.5tp²) = 43.3, giving λ̄LT = 43.3/76.4 = 0.566.

[p4316] fp,LT: P358 cites the BS 5950-1 Table 17 value. A conservative stand-in is SS EN 1993-1-1 6.3.2.2, curve d: χLT = 0.733, fp,LT = 260 N/mm². This exceeds 0.6fy = 213 N/mm², so the yield term governs: VRd = 369 800 × 355/120 = 1094 kN (LTB term 1337 kN).

[p4317] Long-plate check: 150 kN ≤ 1094 kN → U = 0.14. OK.

[p4318] Secondary web (local): both assemblies bolt into the one web, so VEd = 300 kN and MEd = 300 × 0.12 = 36.0 kNm at the bolt line.

[p4319] The local web depth is not supplied, which is an unresolved input. The lower bound consistent with the stated ≥ 50 mm end distances is adopted: hw = 50 + 300 + 50 = 400 mm (double-notched rectangle).

[p4320] Web shear: Vpl,Rd = 400 × 11.1 × 355/√3 = 910.0 kN; net (6 holes) = 268 × 11.1 × 470/(√3 × 1.1) = 733.8 kN → U = 0.41. OK.

[p4321] Interaction (SCI P358): VEd/Vpl,Rd = 0.33 ≤ 0.5, so there is no reduction and Mc,Rd = fy Wel/γM0. With holes deducted (conservative), Wnet = 218.8 cm³ and Mc,Rd = 77.7 kNm. 36.0 ≤ 77.7 kNm → U = 0.46. OK (U = 0.34 on the gross section).

[p4322] 2.6 Supporting C shaped weld verification

[p4323] Each group takes 150 kN at e = 175 mm (as supplied), so T = 26 250 kNmm. Elastic line method, credited runs only:

[p4324] L = 2 × 64.1 + 543 = 671.2 mm; x̄ = b²/L = 6.12 mm from the vertical line.

[p4325] Ix = 543³/12 + 2 × 64.1 × 271.5² = 22.79 × 10⁶ mm³; Iy = 0.150 × 10⁶ mm³; Ip = 22.94 × 10⁶ mm³.

[p4326] Critical return tip (57.98, ±271.5) mm from the centroid: fv = 150/671.2 + 26 250 × 57.98/Ip = 0.224 + 0.066 = 0.290 kN/mm; fh = 26 250 × 271.5/Ip = 0.311 kN/mm; resultant 0.425 kN/mm.

[p4327] Fw,Rd = fu a/(√3βwγM2) = 470 × 3.5/(√3 × 0.9 × 1.25) = 0.844 kN/mm (4.5.3.3).

[p4328] 0.425 ≤ 0.844 kN/mm → U = 0.50. OK.

[p4329] 2.7 Verification conclusion

[p4330] The fixed double fin plate connection is adequate for the 300 kN reaction within this component scope. The assumptions to keep are the 400 mm local web depth (lower bound) and the full 300 kN acting in the one secondary web. Overall member design and joint stiffness are not assessed.

[p4331] C116 – Equal-depth moment joint, UB 610 × 229 × 125 S355 (SS EN + Singapore NA)

[p4332] Result: all assessed components pass. Governing check: bolt shear, U = 0.87 (including the long-joint factor). The lower-flange PPBW passes by the directional method (U = 0.73), but would not pass by the simplified method (U = 1.02). Method: SCI P358 fin-plate checks for the shear path; flange-couple model for the moment; SS EN 1993-1-8 4.5.3.2 and 4.7.2 for welds.

[p4333] 2.1 Reference data and material basis

[p4334] UB 610 × 229 × 125 (SCI P363): h = 612.2, b = 229.0, tw = 11.9, tf = 19.6, r = 12.7 mm; A = 15 934 mm².

[p4335] S355 (EN 10025-2): web and 15 mm plate fy = 355 N/mm²; flange (19.6 mm > 16) fy = 345 N/mm²; fu = 470 N/mm²; βw = 0.90.

[p4336] Factors: γM0 = 1.0; γM2 = 1.10 (net/block); γM2 = 1.25 (bolts, bearing, welds).

[p4337] Plate 500 × 15 mm: 7 × M20 8.8 at 60 mm; e1 = 70 mm top and bottom; e2 = 60 mm; z = 80 mm. Bolts are non-preloaded, threads in one shear plane, d0 = 22 mm.

[p4338] 2.2 Eccentric bolt group shear

[p4339] M = Vz = 400 × 0.080 = 32.0 kNm. Σy² = 2(60² + 120² + 180²) = 100 800 mm².

[p4340] End bolt: Fh = 32 000 × 180/100 800 = 57.1 kN; Fv = 400/7 = 57.1 kN; FR = 80.8 kN.

[p4341] Long joint (3.8): Lj = 360 mm > 15d = 300 mm, so βLf = 1 − (360 − 300)/(200 × 20) = 0.985. Fv,Rd = 0.985 × 94.1 = 92.7 kN.

[p4342] 80.8 ≤ 92.7 kN → U = 0.87. OK.

[p4343] 2.3 Directional bearing in the connected components

[p4344] Vertical: αb = min(70/66, 60/66 − 1/4, 1.0) = 0.659; k1 = 2.5, since e2 = 60 mm. Horizontal: αb = 60/66 = 0.909; k1 = min(2.8 × 70/22 − 1.7, 1.4 × 60/22 − 1.7, 2.5) = 2.12 (Table 3.4).

[p4345] OK.

[p4346] 2.4 Plate shear and block tearing

[p4347] Plate classification (SCI P358): tp/z = 15/80 = 0.19 ≥ 0.15, so the plate is short and needs no LTB check. hp = 500 ≥ 2.73z = 218 mm, so plate bending is not critical.

[p4348] Gross: VRd,g = 500 × 15 × 355/(1.27√3) = 1210.4 kN.

[p4349] Net: 15 × (500 − 7 × 22) × 470/(√3 × 1.1) = 1280.3 kN.

[p4350] Block tearing (Eq. 3.10; tension plane at the top bolt, shear down to the bottom edge): Ant = 15 × 49 = 735 mm²; Anv = 15 × (500 − 70 − 6.5 × 22) = 4305 mm². Veff,2,Rd = 157.0 + 882.3 = 1039.4 kN.

[p4351] Governing 1039.4 ≥ 400 kN → U = 0.38. OK.

[p4352] 2.5 Secondary web shear

[p4353] The beam is unnotched, since its flanges are welded to the support. No access holes are specified, so none are deducted.

[p4354] Av = A − 2btf + (tw + 2r)tf = 7688 mm² ≥ ηhwtw = 6819 mm². Vpl,Rd = 7688 × 355/√3 = 1575.8 kN.

[p4355] Local net shear along the bolt line (clear web, 7 holes): (573 − 154) × 11.9 × 470/(√3 × 1.1) = 1230.0 kN.

[p4356] hw/tw = 48.2 ≤ 72ε/η = 58.6, so there is no shear buckling.

[p4357] 400 ≤ 1230.0 kN → U = 0.33. OK.

[p4358] 2.6 Flange force and partial penetration weld

[p4359] Flange force: Ff = M/(h − tf) = 400/0.5926 = 675.0 kN. The sense of the moment is not stated, so the PPBW is checked for 675 kN in either sense. The flange itself has bf tf fy = 229 × 19.6 × 345 = 1548.5 kN.

[p4360] PPBW (4.7.2(1), deep-penetration fillet model): a = 12 mm, credited because the groove angle is ≥ 60°. L = 229 mm. The flange force acts normal to the throat plane, so σ⊥ = F/(aL) and τ = 0.

[p4361] Directional method (4.5.3.2): σ⊥ ≤ min(fu/(βwγM2) = 417.8; 0.9fu/γM2 = 338.4) N/mm². Fw,Rd = 338.4 × 12 × 229 = 929.9 kN.

[p4362] 675.0 ≤ 929.9 kN → U = 0.73. OK.

[p4363] The simplified method (4.5.3.3) gives 241.2 × 12 × 229 = 662.8 kN (U = 1.02). It is not adopted, because the directional method is the permitted general method.

[p4364] The single-sided PPBW is assumed restrained against local root-opening rotation by the continuous flange–web assembly. If the lower flange is in tension and that restraint is absent, the eccentricity rule of 4.12(2) must also be satisfied.

[p4365] 2.7 Supporting C shaped weld verification

[p4366] Each group takes 200 kN at e = 162.62 mm (as supplied), so T = 32 524 kNmm. Credited runs: vertical 543 mm (15 mm cope at each end), returns 2 × 73.55 mm; L = 690.1 mm.

[p4367] x̄ = 11.04 mm; Ix = 25.42 × 10⁶ mm³; Iy = 0.377 × 10⁶ mm³; Ip = 25.79 × 10⁶ mm³.

[p4368] Return tip (77.51, ±286.5) mm from the centroid: fv = 200/690.1 + 32 524 × 77.51/Ip = 0.290 + 0.098 = 0.388 kN/mm; fh = 32 524 × 286.5/Ip = 0.361 kN/mm; resultant 0.530 kN/mm.

[p4369] Fw,Rd = 241.2 × 4.2 = 1.013 kN/mm.

[p4370] 0.530 ≤ 1.013 kN/mm → U = 0.52. OK.

[p4371] 2.8 Verification conclusion

[p4372] Bolt group 0.87 (governs); bearing 0.40 (plate) and 0.51 (web); plate block tearing 0.38; secondary web shear 0.33; lower-flange PPBW 0.73 (directional method); C-weld 0.52. The joint components are adequate within the assessed scope. The full-penetration upper flange weld is matching and develops the flange; it is not checked numerically. Overall member design and joint classification are not assessed.

[p4373] C117 – Unequal-depth moment joint with bottom connecting plate, UB 356 × 171 × 67 to UB 533 × 210 × 92, S355 (SS EN + Singapore NA)

[p4374] Result: all assessed components pass. Governing check: bolt shear, U = 0.68. The bottom connecting plate is Class 1. Method: SCI P358 fin-plate checks; flange-couple moment transfer; SS EN 1993-1-8 4.5.3 and 4.7.2; SS EN 1993-1-1 Table 5.2.

[p4375] 2.1 Reference data and material basis

[p4376] Secondary UB 356 × 171 × 67 (SCI P363): h = 363.4, b = 173.2, tw = 9.1, tf = 15.7, r = 10.2 mm; hw = 332.0 mm. The primary UB 533 × 210 × 92 is the support only.

[p4377] S355, all parts ≤ 16 mm: fy = 355, fu = 470 N/mm²; ε = 0.814; βw = 0.90. γM0 = 1.0; γM2 = 1.10 (net/block) and 1.25 (bolts, bearing, welds).

[p4378] Fin plate 220 × 12 mm: 3 × M20 8.8 at 60 mm; e1 = 50 mm top and bottom; e2 = 50 mm; z = 65 mm. Bolts are non-preloaded, one threaded shear plane.

[p4379] 2.2 Eccentric bolt group shear

[p4380] M = 100 × 0.065 = 6.5 kNm; Σy² = 2 × 60² = 7200 mm².

[p4381] End bolt: Fh = 6500 × 60/7200 = 54.2 kN; Fv = 100/3 = 33.3 kN; FR = 63.6 kN.

[p4382] Fv,Rd = 94.1 kN (Table 3.4). U = 0.68. OK.

[p4383] 2.3 Directional bearing in the connected components

[p4384] Vertical: αb = min(50/66, 60/66 − 1/4, 1) = 0.659; k1 = 2.5. Horizontal: αb = 50/66 = 0.758; k1 = min(4.66, 1.4 × 60/22 − 1.7 = 2.12, 2.5) = 2.12 (Table 3.4).

[p4385] OK.

[p4386] 2.4 Plate shear and block tearing

[p4387] Plate classification (SCI P358): tp/z = 12/65 = 0.18 ≥ 0.15, so the plate is short. hp = 220 ≥ 2.73z = 177 mm, so plate bending is not critical.

[p4388] Gross: 220 × 12 × 355/(1.27√3) = 426.1 kN.

[p4389] Net: 12 × (220 − 66) × 470/(√3 × 1.1) = 455.9 kN.

[p4390] Block tearing (Eq. 3.10; tension at the top bolt): Ant = 12 × 39 = 468 mm²; Anv = 12 × (220 − 50 − 2.5 × 22) = 1380 mm². Veff,2,Rd = 100.0 + 282.8 = 382.8 kN.

[p4391] Governing 382.8 ≥ 100 kN → U = 0.26. OK.

[p4392] 2.5 Secondary web shear

[p4393] The 25 mm access cutouts at both flange roots leave a web depth of 332.0 − 2 × 25 = 282.0 mm at the cutout section. Vpl,Rd = 282.0 × 9.1 × 355/√3 = 526.0 kN.

[p4394] Conservatively, the three bolt holes are also deducted from that depth: (282 − 66) × 9.1 × 470/(√3 × 1.1) = 484.9 kN.

[p4395] hw/tw = 36.5 ≤ 72ε/η = 58.6, so there is no shear buckling.

[p4396] 100 ≤ 484.9 kN → U = 0.21. OK.

[p4397] 2.6 Flange force and partial penetration weld

[p4398] Flange force: Ff = M/(h − tf) = 100/0.3477 = 287.6 kN, in either sense.

[p4399] Lower-flange PPBW (4.7.2(1)): a = 12 mm, credited because the groove angle is ≥ 60°. L = 173.2 mm, with the force normal to the throat plane.

[p4400] Directional method (4.5.3.2): Fw,Rd = 0.9fu aL/γM2 = 338.4 × 12 × 173.2 = 703.3 kN → U = 0.41. OK. The simplified method gives 501.3 kN (U = 0.57) and also passes.

[p4401] The weld is assumed restrained against local root opening by the flange–plate assembly; otherwise 4.12(2) also applies.

[p4402] Bottom connecting plate classification: it matches tf = 15.7 mm and the rolled compression outstand c = (b − tw − 2r)/2 = 71.85 mm. c/t = 4.58 ≤ 9ε = 7.32 (SS EN 1993-1-1 Table 5.2, outstand in compression), so Class 1. Its squash resistance is 173.2 × 15.7 × 355 = 965.3 kN ≥ 287.6 kN.

[p4403] 2.7 Supporting C shaped weld verification

[p4404] Each group takes 50 kN at e = 142.76 mm (as supplied), so T = 7138 kNmm. Credited runs: vertical 302 mm, returns 2 × 59.6 mm; L = 421.2 mm.

[p4405] x̄ = 12.68 mm; Ix = 5.580 × 10⁶ mm³; Iy = 0.207 × 10⁶ mm³; Ip = 5.787 × 10⁶ mm³.

[p4406] Return tip (61.92, ±166) mm from the centroid: fv = 50/421.2 + 7138 × 61.92/Ip = 0.119 + 0.076 = 0.195 kN/mm; fh = 7138 × 166/Ip = 0.205 kN/mm; resultant 0.283 kN/mm.

[p4407] Fw,Rd = 241.2 × 3.5 = 0.844 kN/mm.

[p4408] 0.283 ≤ 0.844 kN/mm → U = 0.34. OK.

[p4409] 2.8 Verification conclusion

[p4410] Bolt group 0.68 (governs); bearing 0.44 (plate) and 0.58 (web); plate block tearing 0.26; secondary web shear at the cutouts 0.21; lower-flange PPBW 0.41; C-weld 0.34; bottom connecting plate Class 1. The fixed joint components are adequate within the assessed scope. Not assessed: the full-penetration upper weld (matching), overall member design and joint stiffness classification.

[p4411] C118 – Truss joint: UB 457 × 152 × 60 diagonals to UB 762 × 267 × 147 chord, S355 (SS EN + Singapore NA)

[p4412] Result: the diagonal flange welds (U = 0.90) and web welds (U = 0.35) pass. The unstiffened chord web passes the SS EN 1993-1-5 transverse-force check (U = 0.62), but fails the local web compression check (U = 1.01). The fixed paired stiffeners therefore govern the local resistance, and they pass (U = 0.34).

[p4413] 2.1 Reference data and material basis

[p4414] Diagonal UB 457 × 152 × 60: b = 152.9, tw = 8.1, tf = 13.3, r = 10.2 mm.

[p4415] Chord UB 762 × 267 × 147: h = 754.0, b = 265.2, tw = 12.8, tf = 17.5, r = 16.5 mm; hw = 719.0 mm; dwc = 686.0 mm (SCI P363).

[p4416] S355 (EN 10025-2): chord web and 10 mm stiffeners fy = 355; chord flange (17.5 mm > 16) fy = 345; fu = 470 N/mm²; ε = 0.814; E = 210 000 N/mm².

[p4417] γM0 = γM1 = 1.0; γM2 = 1.25. Matching welds: βw = 0.90, fvw,d = 470/(√3 × 0.9 × 1.25) = 241.2 N/mm².

[p4418] Actions: each diagonal 800 kN tension, i.e. 400 kN per flange. Chord local load F = ½ × 1600 sin60° = 692.8 kN at one flange position.

[p4419] 2.2 Diagonal flange and web welds

[p4420] Flange welds: outer run over the full width 152.9 mm; inner run over the clear width b − tw − 2r = 124.4 mm.

[p4421] Skewed joint: with the diagonal at 60°, each flange meets the chord at 60° on one face and 120° on the other, both within the 60–120° range of 4.3.2.1. For 10 mm equal legs, a = z cos(ψ/2) (4.5.2(1)): 8.66 mm at 60° and 5.00 mm at 120°.

[p4422] Worst flange (outer run on the 120° side), simplified method (4.5.3.3): FRd = 241.2 × (5.00 × 152.9 + 8.66 × 124.4) = 444.3 kN.

[p4423] 400 ≤ 444.3 kN → U = 0.90. OK. The other flange gives 469.4 kN (U = 0.85). A 90° idealisation with a = 7.07 mm would give U = 0.85.

[p4424] Web welds (checked separately for the full 800 kN, with no sharing with the flanges): two lines of (230 + 440) mm with a = 7.0 mm. FRd = 241.2 × 7.0 × 1340 = 2262.5 kN → U = 0.35. OK.

[p4425] The 30°/150° full-penetration diagonal-to-diagonal weld is a specified detail and is not assessed numerically.

[p4426] 2.3 Unstiffened chord web under transverse loading

[p4427] SS EN 1993-1-5 Section 6, type (a): the load enters through one flange and is resisted by web shear. The panel is long, so a → ∞ and kF = 6 (Figure 6.1).

[p4428] Stiff bearing length (unresolved input): the vertical member's section is not given. ss is therefore taken as the footprint of the diagonal flange at that position plus the 10 mm weld legs: ss = 13.3/sin60° + 2 × 10 = 35.4 mm (6.3(1)).

[p4429] Fcr = 0.9kF E tw³/hw = 0.9 × 6 × 210 000 × 12.8³/719 = 3308 kN (Eq. 6.5).

[p4430] m1 = fyf bf/(fyw tw) = 345 × 265.2/(355 × 12.8) = 20.14; m2 = 0.02(hw/tf)² = 33.76 (Eq. 6.8–6.9).

[p4431] ℓy = ss + 2tf(1 + √(m1 + m2)) = 35.4 + 35 × 8.34 = 327.3 mm (Eq. 6.10).

[p4432] λ̄F = √(ℓy tw fyw/Fcr) = 0.671 > 0.5, which confirms m2. χF = 0.5/λ̄F = 0.746; Leff = 244.1 mm (Eq. 6.3–6.4).

[p4433] FRd = fyw Leff tw/γM1 = 355 × 244.1 × 12.8 = 1109.0 kN (Eq. 6.1).

[p4434] η2 = 692.8/1109.0 = 0.62. OK.

[p4435] 2.4 Local chord web compression

[p4436] SS EN 1993-1-8 6.2.6.2, applied to the welded flange load. ω = 1.0, since no chord web panel shear is specified at the point. kwc = 1.0, since there is no longitudinal compression (as stated).

[p4437] beff = ss + 5(tf + r) = 35.4 + 5 × 34.0 = 205.4 mm (Eq. 6.10 form).

[p4438] λ̄p = 0.932√(205.4 × 686 × 355/(210 000 × 12.8²)) = 1.124, giving ρ = (1.124 − 0.2)/1.124² = 0.732.

[p4439] Fc,Rd = ρ beff tw fy/γM1 = 0.732 × 205.4 × 12.8 × 355 = 682.6 kN. The yield limit is 933.1 kN.

[p4440] 692.8 > 682.6 kN → U = 1.01. The unstiffened web is not adequate for local compression buckling, so the stiffeners are required.

[p4441] 2.5 Fixed stiffener resistance

[p4442] Paired 100 × 10 mm stiffeners with 20 mm corner copes. Height and pin-ended effective length 719 mm.

[p4443] Outstand c/t = 10.0: above 10ε = 8.14 but within 14ε = 11.39, so Class 3 and the full section is effective in compression (SS EN 1993-1-1 Table 5.2).

[p4444] Torsional buckling (EN 1993-1-5 9.2.1(8)): It/Ip = (10/100)² = 0.0100 ≥ 5.3fy/E = 0.0090. OK.

[p4445] End bearing at the copes (stiffeners net plus a web strip of 30εtw + ts = 322.4 mm): A = 2 × 80 × 10 + 322.4 × 12.8 = 5727 mm², so NRd = 5727 × 355 = 2033 kN → U = 0.34. The stiffeners alone (net) give 568 kN, so the web strip is needed.

[p4446] Buckling (EN 1993-1-5 9.1(2) and 9.4(2), curve c): A = 6127 mm²; I = 10 × 212.8³/12 + 312.4 × 12.8³/12 = 808.5 cm⁴; i = 36.3 mm.

[p4447] λ̄ = (719/36.3)/76.4 = 0.259, giving χ = 0.970. Nb,Rd = 0.970 × 6127 × 355 = 2110 kN → U = 0.33. OK.

[p4448] The stiffener welds are not specified, so they are not verified. They must transfer the stiffener force (unresolved input).

[p4449] 2.6 Engineering conclusion

[p4450] With the fixed paired stiffeners at all four load positions, the assessed local components are adequate. The adopted ss = 35.4 mm is an explicit assumption. The truss system, the member checks and the full-penetration diagonal weld are outside the scope.

[p4451] C119 – Haunched moment joint, UB 305 × 165 × 46 to UB 533 × 210 × 101, S355 (SS EN + Singapore NA)

[p4452] Result: all assessed components pass. Governing checks: the lower-flange PPBW, U = 0.93, and bearing in the 6.7 mm connected web, U = 0.90. Method: SCI P358 fin-plate checks; SS EN 1993-1-5 Section 5 for haunch shear buckling; SS EN 1993-1-8 4.5.3.2 and 4.7.2 for welds.

[p4453] 2.1 Reference data and material basis

[p4454] Secondary UB 305 × 165 × 46 (SCI P363): b = 165.7, tw = 6.7, tf = 11.8 mm. The haunch matches it: tw = 6.7, bf = 165.7, tf = 11.8 mm.

[p4455] Haunch geometry: overall depth 536.7 mm; maximum clear web depth 513.1 mm; web depth at the bolts 488.1 mm; panel length a = 460.2 mm.

[p4456] S355, all parts ≤ 16 mm: fy = 355, fu = 470 N/mm²; ε = 0.814; βw = 0.90. γM0 = γM1 = 1.0; γM2 = 1.10 (net/block) and 1.25 (bolts, bearing, welds). η = 1.0 (taken as in the UK NA; η = 1.2 is not less favourable here).

[p4457] Fin plate 400 × 12 mm: 6 × M20 8.8 at 60 mm; e1 = 50 mm top and bottom; e2 = 50 mm; z = 75 mm. Bolts are non-preloaded, one threaded plane.

[p4458] 2.2 Eccentric bolt group shear

[p4459] M = 300 × 0.075 = 22.5 kNm; Σy² = 63 000 mm².

[p4460] End bolt: Fh = 22 500 × 150/63 000 = 53.6 kN; Fv = 300/6 = 50.0 kN; FR = 73.3 kN.

[p4461] Lj = 300 mm = 15d, so βLf = 1.0.

[p4462] 73.3 ≤ Fv,Rd = 94.1 kN → U = 0.78. OK.

[p4463] 2.3 Directional bearing in the connected components

[p4464] Vertical: αb = 0.659, k1 = 2.5. Horizontal: αb = 0.758, k1 = 2.12 (Table 3.4, e = 50 mm, p1 = 60 mm).

[p4465] OK. The thin web is the critical bearing part.

[p4466] 2.4 Plate shear and block tearing

[p4467] Classification (SCI P358): tp/z = 12/75 = 0.16 ≥ 0.15, so the plate is short. hp = 400 ≥ 2.73z = 205 mm, so plate bending is not critical.

[p4468] Gross: 400 × 12 × 355/(1.27√3) = 774.6 kN → U = 0.39.

[p4469] Net: 12 × (400 − 132) × 470/(√3 × 1.1) = 793.3 kN → U = 0.38.

[p4470] Block tearing (Eq. 3.10; tension at the top bolt): Ant = 468 mm²; Anv = 12 × (400 − 50 − 5.5 × 22) = 2748 mm². Veff,2,Rd = 663.2 kN → U = 0.45. OK.

[p4471] 2.5 Secondary web and haunch shear

[p4472] Web at the bolt line, using the supplied 488.1 mm depth, which already reflects the access cutout. Gross: Vpl,Rd = 488.1 × 6.7 × 355/√3 = 670.3 kN. Net (6 holes): (488.1 − 132) × 6.7 × 470/(√3 × 1.1) = 588.6 kN.

[p4473] Web check: 300 ≤ 588.6 kN → U = 0.51. OK.

[p4474] Haunch panel, slenderness: hw/tw = 513.1/6.7 = 76.6 > 72ε/η = 58.6. With the panel stiffeners, the limit is 31ε√kτ/η = 82.3, so the buckling resistance is evaluated explicitly (SS EN 1993-1-5 5.1(2)).

[p4475] Buckling coefficient: a/hw = 0.897 < 1, so kτ = 4.00 + 5.34(hw/a)² = 10.64 (Annex A.3).

[p4476] Slenderness: λ̄w = hw/(37.4 tw ε√kτ) = 513.1/(37.4 × 6.7 × 0.814 × 3.262) = 0.772 (Eq. 5.6).

[p4477] Non-rigid end post (Table 5.1): λ̄w < 0.83/η, so χw = η = 1.0. The flange contribution is conservatively ignored.

[p4478] Vb,Rd = χw fyw hw t/(√3γM1) = 355 × 513.1 × 6.7/√3 = 704.6 kN (Eq. 5.1–5.2). This equals the haunch plastic shear resistance.

[p4479] Haunch check: 300 ≤ 704.6 kN → η3 = 0.43. OK.

[p4480] 2.6 Supporting C shaped weld verification

[p4481] Each group takes 150 kN at e = 144.77 mm (as supplied), so T = 21 716 kNmm. Credited runs: vertical 471.9 mm, returns 2 × 59.6 mm; L = 591.1 mm.

[p4482] x̄ = 9.03 mm; Ix = 16.26 × 10⁶ mm³; Iy = 0.226 × 10⁶ mm³; Ip = 16.49 × 10⁶ mm³.

[p4483] Return tip (65.57, ±250.95) mm from the centroid: fv = 150/591.1 + 21 716 × 65.57/Ip = 0.254 + 0.086 = 0.340 kN/mm; fh = 21 716 × 250.95/Ip = 0.330 kN/mm; resultant 0.474 kN/mm.

[p4484] Fw,Rd = 241.2 × 3.5 = 0.844 kN/mm.

[p4485] 0.474 ≤ 0.844 kN/mm → U = 0.56. OK.

[p4486] 2.7 Lower flange weld geometry and resistance

[p4487] Geometry: credited throat a = 11 mm, against a flange thickness of 11.8 mm. The groove angle is > 60°, so the full penetration depth counts and no 3 mm deduction applies. The root land is 0.8 mm, which makes this a near-full-penetration PPBW.

[p4488] Weld width L = 165.7 mm, with the throat ≤ the thinner part (both 11.8 mm). The design is a deep-penetration fillet per 4.7.2(1).

[p4489] Flange force: the lever arm at the support is the haunched depth, so Ff = 300/(536.7 − 11.8) = 300/0.5249 = 571.5 kN, normal to the weld. This assumes a horizontal flange at the support face.

[p4490] Prescribed normal-force throat model, restrained against local opening (4.12 eccentricity not triggered): σ⊥ = F/(aL), τ = 0. The criterion is min(fu/(βwγM2) = 417.8; 0.9fu/γM2 = 338.4) N/mm² (Eq. 4.1).

[p4491] Fw,Rd = 338.4 × 11 × 165.7 = 616.8 kN.

[p4492] 571.5 ≤ 616.8 kN → U = 0.93. OK. The flange itself has 165.7 × 11.8 × 355 = 694.1 kN (U = 0.82).

[p4493] 2.8 Verification conclusion

[p4494] Bolt group 0.78; bearing 0.50 (plate) and 0.90 (web); plate block tearing 0.45; secondary web 0.51; haunch shear buckling 0.43; C-weld 0.56; lower-flange PPBW 0.93, which governs. The fixed haunched joint components are adequate within the assessed scope. Overall member design, the upper flange connection and joint stiffness classification are not assessed.

[p4495] C121 – Bracing attachment in tension: UC 152 × 152 × 30 brace, tab, 16 mm gusset, UC 356 × 368 × 129 column, S355 (SS EN + Singapore NA)

[p4496] Result: all assessed tension-case components pass for 200 kN. Governing checks: the gusset-to-column C-weld (U = 0.59) and the tab net section (U = 0.51). No compression check applies to this action case.

[p4497] 2.1 Reference data

[p4498] S355 (EN 10025-2): the 12.5 mm tab and 16 mm gusset have fy = 355, fu = 470 N/mm²; βw = 0.90; fvw,d = 241.2 N/mm².

[p4499] The brace UC 152 × 152 × 30 and column UC 356 × 368 × 129 (SCI P363) are not checked as members.

[p4500] γM0 = 1.0; γM2 = 1.10 (net/block); γM2 = 1.25 (bolts, bearing, welds).

[p4501] Bolts: 6 × M20 8.8, d0 = 22 mm, one threaded plane, concentric with the force. Fv,Rd = 94.1 kN per bolt (Table 3.4).

[p4502] Geometry: p1 = 55 ≥ 2.2d0 = 48.4 mm; p2 = 55 ≥ 2.4d0 = 52.8 mm. Tab e1 = 36, e2 = 35 mm; gusset e1 = 40, e2 = 71 mm; all ≥ 1.2d0 = 26.4 mm (Table 3.3).

[p4503] 2.2 Bolt group resistance

[p4504] Bolt shear: FEd = 200/6 = 33.3 kN per bolt ≤ 94.1 kN → U = 0.35.

[p4505] Bearing factor: k1 = min(2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5) = min(…, 1.8, 2.5) = 1.8 in both plates, since p2 = 55 mm governs.

[p4506] Tab, 12.5 mm: end row αb = 36/66 = 0.545 gives Fb,Rd = 92.3 kN; inner rows αb = 0.583 give 98.7 kN.

[p4507] Gusset, 16 mm: end row αb = 0.606 gives 131.3 kN; inner rows give 126.3 kN.

[p4508] Group (3.7(1)): Fv,Rd < Fb,Rd for some bolts, so the group resistance is n × the smallest individual value = 6 × 92.3 = 553.7 kN ≥ 200 kN → U = 0.36. OK.

[p4509] 2.3 Tab tension and block tearing

[p4510] Gross: Npl,Rd = 125 × 12.5 × 355 = 554.7 kN (Eq. 6.6).

[p4511] Net: Nu,Rd = 0.9 × (125 − 44) × 12.5 × 470/1.1 = 389.4 kN (Eq. 6.7).

[p4512] Block tearing (Eq. 3.9): Anv = 2(36 + 110 − 2.5 × 22) × 12.5 = 2275 mm². Centre block: Ant = (55 − 22) × 12.5 = 412.5 mm², giving 176.3 + 466.3 = 642.5 kN. Outer strips: Ant = 2(35 − 11) × 12.5 = 600 mm², giving 722.7 kN.

[p4513] Governing 389.4 ≥ 200 kN → U = 0.51. OK.

[p4514] 2.4 Gusset tension

[p4515] Effective width with a 30° spread over 2 × 55 = 110 mm: beff = 55 + 2 × 110 tan30° = 182.0 mm, wholly within the gusset (as stated).

[p4516] Gross: 182.0 × 16 × 355 = 1033.9 kN.

[p4517] Net: 0.9 × (182.0 − 44) × 16 × 470/1.1 = 849.2 kN.

[p4518] Block tearing: Anv = 2(40 + 110 − 55) × 16 = 3040 mm². Centre block 848.7 kN; outer strips 1443.4 kN.

[p4519] Governing 848.7 kN ≥ 200 kN → U = 0.24. OK.

[p4520] 2.5 Tab attachment weld

[p4521] Runs: 2 × 190 + 125 = 505 mm, with a = 4.2 mm. Each run ≤ 150a, so βLw = 1.0 (4.11).

[p4522] Simplified method (4.5.3.3): Fw,Rd = 241.2 × 4.2 × 505 = 511.6 kN.

[p4523] 200 ≤ 511.6 kN → U = 0.39. OK.

[p4524] 2.6 Supporting C shaped weld verification

[p4525] 200 kN at 47° to the horizontal: Fx = 136.4 kN, Fy = 146.3 kN. e = 159.63 mm (as supplied), so T = 31 926 kNmm. The sense of T is not given, so the worse sense is taken.

[p4526] Credited runs: vertical 428.3 mm; returns 2 × 161.1 mm; L = 750.5 mm.

[p4527] x̄ = 38.02 mm; Ix = 22.45 × 10⁶ mm³; Iy = 2.14 × 10⁶ mm³; Ip = 24.59 × 10⁶ mm³.

[p4528] Critical return tip (131.1, ±222.2) mm from the centroid: fx = 136.4/750.5 + 31 926 × 222.2/Ip = 0.182 + 0.289 = 0.470 kN/mm; fy = 146.3/750.5 + 31 926 × 131.1/Ip = 0.195 + 0.170 = 0.365 kN/mm; resultant 0.595 kN/mm.

[p4529] Fw,Rd = 241.2 × 4.2 = 1.013 kN/mm.

[p4530] 0.595 ≤ 1.013 kN/mm → U = 0.59. OK.

[p4531] 2.7 Compression branch applicability

[p4532] The stated action is tension only, and compression buckling is outside the task. Gusset and tab buckling, and compression-direction bearing, are therefore not applicable to this action case and have not been verified. If the brace could reverse into compression, those checks would be required separately.

[p4533] 2.8 Verification conclusion

[p4534] Bolts 0.36; tab net tension 0.51; gusset 0.24; tab weld 0.39; C-weld 0.59, which governs. The bracing attachment is adequate for 200 kN tension within the assessed components. The column member resistance is outside the scope.

[p4535] C122 – Fin plate to stiffener plate at UC 203 × 203 × 86 minor axis: weld and punching hierarchy (SS EN + Singapore NA)

[p4536] Result: the attachment welds pass (U = 0.62). The punching hierarchy is satisfied: tp = 10 mm ≤ tp,max = 11.9 mm, so the fin plate yields before the supporting plate punches. Method: elastic weld-line model with SS EN 1993-1-8 4.5.3; SCI P358 punching criterion for a fin plate on a hollow-section wall, cross-checked against SS EN 1993-1-8 Table 7.13.

[p4537] 2.1 Weld model and nominal actions

[p4538] Eccentricity: e = 50 mm from the weld lines to the line of shear. The 201.2 mm dimension is not used, as instructed.

[p4539] Nominal moment: M = 200 × 0.050 = 10.0 kNm, carried by the welds because the welded side is stiffer.

[p4540] Model: two vertical fillet lines, one on each fin-plate face, L = 220 mm each, with coincident projections. Each line takes V/2 = 100 kN and M/2 = 5.0 kNm.

[p4541] Per line, per unit length: longitudinal (vertical) fv = 100/220 = 0.455 kN/mm.

[p4542] Transverse force from the moment, normal to the stiffener face, using the line modulus Zw = L²/6 = 8067 mm: fM = 5000/8067 = 0.620 kN/mm at the line ends.

[p4543] Resultant at the line ends: √(0.455² + 0.620²) = 0.769 kN/mm.

[p4544] 2.2 Weld resistance

[p4545] 8 mm leg, a = 5.6 mm, matching S275: βw = 0.85 (Table 4.1); fvw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm². Fw,Rd = 222.8 × 5.6 = 1.248 kN/mm (4.5.3.3).

[p4546] 0.769 ≤ 1.248 kN/mm → U = 0.62. OK.

[p4547] The directional method (4.5.3.2, transverse component at 45° to the throat, K = 1.225) gives √[(0.455/1.248)² + (0.620/1.528)²] = 0.55.

[p4548] Detailing: L = 220 mm ≥ 6a; double-sided fillets. Leg 8 mm = 0.8tp, which is the SCI P358 full-strength fillet size for an S275 fin plate.

[p4549] 2.3 Supporting plate punching hierarchy

[p4550] Model (as prescribed): the 10 mm S275 stiffener acts as a hollow-section wall loaded normally by the 10 mm S275 fin plate. The hierarchy requires the fin plate to yield before the wall punches.

[p4551] SCI P358 criterion: tp ≤ t0 fu,0/(fy,p γM2) = 10 × 410/(275 × 1.25) = 11.9 mm.

[p4552] Provided tp = 10 mm ≤ 11.9 mm, ratio 0.84. Satisfied: fin-plate yielding precedes punching of the supporting plate.

[p4553] Cross-check, SS EN 1993-1-8 Table 7.13 (punching of the wall): fy,p tp = 275 × 10 = 2750 N/mm ≤ 2t0 fu,0/(√3γM5) = 2 × 10 × 410/√3 = 4734 N/mm, with γM5 = 1.0. Ratio 0.58.

[p4554] Scope: this establishes only the order of mechanisms. It is not a tying-force capacity of the assembly.

[p4555] Conclusion: the fixed attachment welds are adequate for 200 kN at 50 mm eccentricity (U = 0.62), and the supporting-plate hierarchy criterion is met (0.84). The UC 203 × 203 × 86 member, the bolt group and any tying resistance are outside the scope.

[p4556] C123 – Bottom-flange PPBW (reversed moment) and web shear with access cuts, UB 533 × 210 × 92 splice (SS EN + Singapore NA)

[p4557] Result: the bottom-flange PPBW passes (U = 0.65) and the beam web passes in shear at the access-cut section (U = 0.11). Method: moment shared by elastic second moments; transverse-loaded weld resistance per SS EN 1993-1-8 4.5.3.2 with the SCI P363 K factor; shear per SS EN 1993-1-1 6.2.6.

[p4558] 2.1 Section and material data

[p4559] UB 533 × 210 × 92 (SCI P363): h = 533.1, b = 209.3, tw = 10.1, tf = 15.6 mm; hw = 501.9 mm. S355 parent: fy = 355, fu = 470 N/mm²; ε = 0.814.

[p4560] Weld metal S275 (undermatched): design uses the lower grade (SS EN 1993-1-8 4.5.3.2(6)), so fu = 410 N/mm², βw = 0.85, γM2 = 1.25. fvw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm².

[p4561] γM0 = 1.0; γM2 = 1.10 for net-section shear.

[p4562] 2.2 Flange force from moment

[p4563] Three-rectangle idealisation, as in C114: If = 43 734 cm⁴, Iw = 10 641 cm⁴, Iw/ΣI = 0.1957.

[p4564] Mf = 100 × (1 − 0.1957) = 80.43 kNm; Mw = 19.57 kNm.

[p4565] Bottom-flange tension (reversal case): Ff = Mf/(h − tf) = 80.43/0.5175 = 155.4 kN. NEd = 0.

[p4566] 2.3 Bottom flange partial penetration weld

[p4567] Throat a = 4.2 mm, credited as the achieved penetration. The effective length is the full flange width, L = 209.3 mm. The design is a deep-penetration fillet per 4.7.2(1).

[p4568] Prescribed transverse-loaded model: Fw,T,Rd = K Fw,L,Rd with K = 1.225, i.e. 45° to the throat (SCI P363 weld tables; from Eq. 4.1).

[p4569] Fw,L,Rd = 222.8 × 4.2 = 0.936 kN/mm, so Fw,T,Rd = 1.225 × 0.936 = 1.146 kN/mm. Weld resistance = 1.146 × 209.3 = 239.9 kN.

[p4570] 155.4 ≤ 239.9 kN → U = 0.65. OK.

[p4571] A pure normal-stress reading (σ⊥ ≤ 0.9fu/γM2 = 295.2 N/mm²) gives 259.5 kN (U = 0.60). The prescribed model, being lower, governs.

[p4572] The PPBW is single-sided and carries tension in this case. The task's prescribed model excludes the 4.12(2) root-eccentricity effect. That effect is a detailing assumption, kept here as stated.

[p4573] 2.4 Beam web shear

[p4574] 15 mm access cuts at both roots leave a rectangular web of 501.9 − 2 × 15 = 471.9 mm, with no flange contribution.

[p4575] Gross: Av = 471.9 × 10.1 = 4766 mm², so Vpl,Rd = 4766 × 355/√3 = 976.9 kN (Eq. 6.18).

[p4576] Net through 5 holes (SS EN 1993-1-1 6.2.6(7), connection zone): Av,net = (471.9 − 110) × 10.1 = 3655 mm², so 3655 × 470/(√3 × 1.1) = 901.7 kN.

[p4577] hw/tw = 49.7 ≤ 72ε/η = 58.6, so there is no shear-buckling check.

[p4578] 100 ≤ 901.7 kN → U = 0.11. OK.

[p4579] Conclusion: within the assessed scope, the bottom-flange PPBW (U = 0.65) and the local beam-web shear section (U = 0.11) are adequate for the reversed case of 100 kNm and 100 kN. The web bolts, the cover plate and the top-flange weld are outside the scope.

[p4580] C124 – One-sided joint with a supplementary web plate: 533 × 210 × 92 UKB to 254 × 254 × 107 UKC, S275 (BS EN + UK NA)

[p4581] Result: Mj,Rd = 442 kNm, governed by column-web panel shear. With the supplementary web plate (SWP), Vwp,Rd = 910 kN, which caps the bolt-row tension sum at 910 kN (988 kN otherwise). This is 0.68 × Mc,Rd = 649 kNm, so the joint is partial strength. The SWP welds are adequate. However, the 725 mm SWP is about 80 mm too short to span both effective widths (6.2.6.1(10)). The 442 kNm therefore depends on that length issue being resolved; without SWP credit the joint gives 291 kNm. Method: BS EN 1993-1-8 6.2.6 and 6.2.7.2 component method, UK NA, SCI P398.

[p4582] 2.1 Section data and plate dimensions

[p4583] Column 254 × 254 × 107 UKC (SCI P363): h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7 mm; A = 13 638 mm²; dwc = 200.3 mm.

[p4584] Beam 533 × 210 × 92 UKB: h = 533.1, tf = 15.6 mm; Mc,Rd = 649 kNm (given, no shear reduction).

[p4585] S275 (EN 10025-2): column web and 15 mm SWP fy = 275 N/mm²; ε = 0.924; E = 210 000 N/mm². γM0 = γM1 = 1.0; γM2 = 1.25 (UK NA).

[p4586] M24 8.8: Ft,Rd = 0.9 × 800 × 353/1.25 = 203.3 kN per bolt (Table 3.4).

[p4587] Lever arms: the compression centre is the beam bottom-flange centre, 40 + 533.1 − 7.8 = 565.3 mm below row 1 (Figure 6.15). So h1 = 565.3, h2 = 465.3, h3 = 375.3 mm.

[p4588] Applicability of 6.2.6.1: dwc/twc = 15.6 ≤ 69ε = 63.8.

[p4589] For the (10) check, both effective widths are taken as centred on their bolt rows and on the compression flange. As the task requires, the changed components below credit the SWP in full. That credit is conditional on the length being resolved.

[p4590] 2.2 Column web panel shear resistance

[p4591] Avc = A − 2btf + (tw + 2r)tf = 13 638 − 10 611 + 783 = 3810.5 mm² ≥ ηhwtw = 2889 mm² (η = 1.0).

[p4592] One SWP: Avc,s = Avc + bs twc = 3810.5 + 200 × 12.8 = 6370.5 mm² (6.2.6.1(6)). The increase uses twc, not ts.

[p4593] Vwp,Rd = 0.9fy,wc Avc,s/(√3γM0) = 0.9 × 275 × 6370.5/√3 = 910.3 kN (Eq. 6.7). The unreinforced value is 544.5 kN.

[p4594] One-sided joint, so β = 1 (Table 5.4) and ΣFt,Rd ≤ Vwp,Rd/β = 910.3 kN (6.2.7.2(7)).

[p4595] 2.3 Column web in transverse tension

[p4596] The vertical-edge infill welds have a = 15 mm = ts, which meets the full-penetration condition a ≥ ts. For one SWP, teff = 1.5twc = 19.2 mm (6.2.6.3(6)).

[p4597] ω = ω1 = 1/√[1 + 1.3(beff twc/Avc,s)²] (Table 6.3, β = 1), with Avc increased only as permitted by 6.2.6.1(6).

[p4598] Ft,wc,Rd = ω beff,t,wc teff fy,wc/γM0 (Eq. 6.15).

[p4599] A more conservative reading puts teff inside ω, giving 960–1265 kN. Under either reading, column-web tension does not govern any row (2.5).

[p4600] 2.4 Web and beam compression

[p4601] Column web with SWP: teff = 1.5twc = 19.2 mm (6.2.6.2(6)); beff,c,wc = 248 mm and kwc = 1.0 (given).

[p4602] ω = 1/√[1 + 1.3(248 × 12.8/6370.5)²] = 0.869.

[p4603] λ̄p = 0.932√(248 × 200.3 × 275/(210 000 × 19.2²)) = 0.39 ≤ 0.72, so ρ = 1.0 (Eq. 6.13). With twc alone, λ̄p = 0.59 and ρ is still 1.0.

[p4604] Fc,wc,Rd = ωkwc beff teff fy/γM0 = 0.869 × 248 × 19.2 × 275 = 1138.5 kN (Eq. 6.9). Unreinforced: 632.9 kN. Conservative ω reading: 996.6 kN.

[p4605] Beam flange and web in compression (6.2.6.7): Fc,fb,Rd = Mc,Rd/(h − tfb) = 649/0.5175 = 1254.1 kN.

[p4606] Compression-side limit = min(910.3; 1138.5; 1254.1) = 910.3 kN, so web-panel shear governs.

[p4607] 2.5 Component minima and row forces

[p4608] Rows are processed from the top, i.e. the largest lever arm first (6.2.7.2(6)–(8)). CF = column flange, EP = end plate, BW = beam web, CWT = column web in tension.

[p4609] The sum is ΣFt,Rd = 377 + 320 + 291 = 988 kN, which exceeds the 910.3 kN limit. The lowest row is reduced (6.2.7.2(7)): Ft3,Rd = 910.3 − 697 = 213.3 kN.

[p4610] 6.2.7.2(9): the largest row force, 377 kN, is ≤ 1.9Ft,Rd = 386.3 kN. No triangular limit applies, so the plastic distribution is valid.

[p4611] 2.6 Equilibrium and joint moment resistance

[p4612] Equilibrium: ΣFtr,Rd = 377 + 320 + 213.3 = 910.3 kN = Fc. This is ≤ Fc,wc,Rd = 1138.5 kN and ≤ Fc,fb,Rd = 1254.1 kN, with NEd = 0.

[p4613] Moment resistance (Eq. 6.25): Mj,Rd = Σhr Ftr,Rd = 377 × 0.5653 + 320 × 0.4653 + 213.3 × 0.3753 = 213.1 + 148.9 + 80.1 = 442.1 kNm.

[p4614] Mj,Rd/Mc,Rd = 442.1/649 = 0.68, so the joint is partial strength and the beam is not the weak link.

[p4615] Effect of the SWP: without it, Vwp,Rd = 544.5 kN caps the rows at 377 + 167.5 + 0 kN, giving Mj,Rd = 291.1 kNm. The SWP adds 52 %, and panel shear still governs.

[p4616] 2.7 Supplementary plate weld detail and conclusion

[p4617] Vertical edges: the infill welds (a = 15 mm = ts) meet the full-penetration condition of 6.2.6.3(6), so teff = 1.5twc in tension is valid. Fillet welds would need a ≥ ts/√2 = 10.6 mm and would give only 1.4twc. The compression credit of 1.5twc (6.2.6.2(6)) applies either way.

[p4618] Horizontal edges: perimeter fillets with 15 mm legs, a = 10.6 mm.

[p4619] Weld forces (6.2.6.1(12)): the credited SWP shear (365.8 kN) gives an edge shear flow q = 0.9fy twc/√3 = 0.9 × 275 × 12.8/√3 = 1.829 kN/mm.

[p4620] Weld resistances, matching S275 with fvw,d = 222.8 N/mm²: horizontal fillets 222.8 × 10.6 = 2.363 kN/mm → U = 0.77; vertical infills 222.8 × 15 = 3.342 kN/mm → U = 0.55. OK. Continuous welds are assumed (6.2.6.1(14)).

[p4621] Conclusion: the fixed supplemented joint has a design moment resistance Mj,Rd = 442 kNm, governed by column-web panel shear. That value assumes full SWP effectiveness. The specified 725 mm plate does not meet the length rule of 6.2.6.1(10). Until that is resolved, the defensible resistance is the unreinforced 291 kNm; lengthening the plate would be a change of detail, outside this verification. No demand-to-capacity verdict is given, since no design moment is supplied. Not assessed: joint stiffness and classification, the column member, and the beam-to-end-plate welds.

[p4622] Original batch context

[p4623] Batch 1

[p4624] Cases C001, C005, C007, C009, C011, C012, C013, C014, C015, C017

[p4625] Common basis (unless a case states otherwise):

[p4626] Codes: BS EN 1990, BS EN 1993-1-1, -1-5 and -1-8 (first-generation Eurocodes) with their UK National Annexes.

[p4627] Material: fy and fu from BS EN 10025-2 / BS EN 10210-1, as the UK NA requires. E = 210 000 N/mm², G = 81 000 N/mm².

[p4628] Partial factors (UK NA): γM0 = γM1 = 1.0 and γM2 = 1.1 for member net-section fracture (BS EN 1993-1-1). γM2 = 1.25 for bolts, welds and plates in bearing (BS EN 1993-1-8). γMu = 1.1 for tying.

[p4629] Section properties: SCI P363 (Blue Book). The “tabulated route” values are read from the current Blue Book EC3/UK NA tables.

[p4630] Each answer follows the numbering of the prompt’s Section 2 (“Required checks and scope”). ✓ means the check is satisfied; × means it is not.

[p4631] Batch 2

[p4632] Cases C019, C020, C022, C024, C025, C026, C027, C028, C029, C030

[p4633] Common basis (unless a case states otherwise):

[p4634] Codes: BS EN 1993-1-8 (joints) and BS EN 1993-1-1 with UK National Annexes; BS EN 1992-1-1 for concrete bearing; BS EN 1991-1-7 for structural integrity.

[p4635] Design procedures: SCI P358 (simple joints, splices, bases), as required by the prompts.

[p4636] Partial factors (UK NA): γM0 = 1.0, γM2 = 1.25 (bolts, welds, bearing), γM2 = 1.1 (net-section fracture of plates/members), γMu = 1.1 (tying, on fu).

[p4637] Bolts: M20/M24 grade 8.8, fub = 800 N/mm². The shear plane is taken through the threads (αv = 0.6).

[p4638] Where a P358 yellow-page table is referred to, the printed figure is not reproduced, because it can only be read from the publication. Instead, the same resistance is evaluated from the P358 component checks, and the table’s scope is stated.

[p4639] ✓ means satisfied; × means not satisfied.

[p4640] Batch 3

[p4641] Cases C031, C032, C033, C035, C038, C047, C048, C049, C050, C051

[p4642] Common basis (unless a case states otherwise):

[p4643] Codes: BS EN 1993-1-1 and BS EN 1993-1-8 with UK National Annexes; BS EN 1993-1-5 for transverse forces; BS EN 1992-1-1 (UK NA: αcc = 0.85, γc = 1.5) for concrete bearing; BS EN 1990 + UK NA for combinations (6.10a/6.10b).

[p4644] Supporting guidance: SCI P358 (column bases), SCI P398 (moment-joint stiffeners) and SCI P363 (tabulated “Blue Book” data for hot-finished hollow sections).

[p4645] Partial factors (UK NA): γM0 = γM1 = 1.0; γM2 = 1.25 (welds, bolts).

[p4646] Steel strengths: BS EN 10025-2 for plates and open sections; BS EN 10210-1 for hot-finished hollow sections. Thickness-dependent fy is applied.

[p4647] Hollow-section properties are the SCI P363 / BS EN 10210-2 values. For hot-finished hollow sections the flat width for classification is c = b − 3t, and flexural buckling uses curve a (BS EN 1993-1-1 Table 6.2).

[p4648] ✓ means satisfied; × means not satisfied.

[p4649] Batch 4

[p4650] Cases C052, C054, C057, C058, C059, C061, C062, C063, C064, C065

[p4651] Batch 4: common basis and summary

[p4652] This batch contains ten verifications: C052, C054, C057, C058, C059, C061, C062, C063, C064 and C065. Each case follows the check sequence of its brief (Sections 2.1, 2.2, …). The basis below applies to all ten cases unless a case states otherwise.

[p4653] Common design basis

[p4654] Codes and guidance. First-generation Eurocodes with the UK National Annexes:

[p4655] BS EN 1990 (combinations of actions, partial factors on actions);

[p4656] BS EN 1993-1-1 (members, cross-sections, frame stability);

[p4657] BS EN 1993-1-5 (shear buckling limit);

[p4658] BS EN 1993-1-8 (connections, C063);

[p4659] BS EN 1993-1-12 (S690, C064);

[p4660] BS EN 1993-6 Annex A (combined lateral–torsional buckling, minor-axis bending and torsion, C058/C059/C061).

[p4661] Supporting UK guidance:

[p4662] SCI P363 for section properties;

[p4663] SCI P385 for torsion design;

[p4664] NCCI SN048b for columns in simple construction;

[p4665] NCCI SN003 for Mcr.

[p4666] Partial factors (UK NA):

[p4667] γM0 = γM1 = 1.0;

[p4668] γM2 = 1.1 for net-section fracture of members and plates (UK NA to BS EN 1993-1-1);

[p4669] γM2 = 1.25 for bolts, welds and plates in bearing (UK NA to BS EN 1993-1-8).

[p4670] Factors on actions follow Table NA.A1.2(B) of BS EN 1990: γG = 1.35 for (6.10a), and ξγG = 0.925 × 1.35 ≈ 1.25 for (6.10b), as stated in each case.

[p4671] Materials. fy and fu are taken from the product standards (UK NA to BS EN 1993-1-1, NA.2.4), using the thickness of the governing element. E = 210 000 N/mm² and G = 81 000 N/mm².

[p4672] Conventions.

[p4673] Units are kN, kNm, mm and N/mm².

[p4674] Utilisation = design effect/design resistance. ✓ means the check is satisfied.

[p4675] Values supplied in the briefs are preserved. Every selection or interpretation that is not a supplied fact is stated where it is made.

[p4676] Summary of results

[p4677] Principal interpretations

[p4678] C052. The floor moments are distributed by stiffness to the column lengths above and below. The share for the length A–B is 0.462.

[p4679] C057. αcr is evaluated storey by storey for one braced bay, under the wind-leading combination and including the equivalent horizontal forces.

[p4680] C058. The simplified flange-force method indicates overstress. The elastic St Venant + warping solution (ends free to warp, as stated) shows adequacy.

[p4681] C063. The tube resistance relies on closed slots with returned welds. An open slot would leave a net section of about 954 kN, which is less than NEd.

[p4682] C064. S690 is designed per BS EN 1993-1-12, using the S460 buckling curve (a0) for hot-finished hollow sections. fy and fu are the S690Q values of Table 3.1 of that part (an assumption, because the product standard is not stated).

[p4683] C065. The checked segment is the 4 m length between the two beam levels, so NEd = 7775 + 4 × 225 = 8675 kN. The lower-level reactions are carried by the column below.

[p4684] Batch 5

[p4685] Cases C075, C076, C078, C085, C086, C088, C091, C094, C095, C096

[p4686] Batch 5: common basis and summary

[p4687] This batch contains the last ten verifications: C075, C076, C078, C085, C086, C088, C091, C094, C095 and C096. Each case follows the check sequence of its brief (Sections 2.1, 2.2, …). The design basis follows each brief’s reporting constraints.

[p4688] Design bases used

[p4689] ACC_24 cases (C075, C076, C078, C086): first-generation Eurocodes with the UK National Annexes.

[p4690] BS EN 1993-1-3 + UK NA (cold-formed members). The UK NA adopts the recommended γM0 = γM1 = 1.0. It uses BS EN 1993-1-5 4.4 for plate effective widths and BS EN 1993-1-1 6.3 for member buckling.

[p4691] BS EN 1993-1-1 + UK NA for the hot-rolled column C086. γM0 = γM1 = 1.0, and fy is taken from the product standard (NA.2.4).

[p4692] Cold-formed sections are modelled on their midline with notional flat widths (BS EN 1993-1-3 5.1). The rounded-corner reduction δ of Eq. (5.1) is applied wherever 5.1(3) requires it.

[p4693] Buckling curves for cold-formed members follow BS EN 1993-1-3 Table 6.3, 6.2.3(4) and 6.2.4(1).

[p4694] C085 and C088: first-generation Eurocodes with the CEN recommended values (European design basis, as the briefs require).

[p4695] EN 1993-1-1 and EN 1993-1-8.

[p4696] γM0 = γM1 = 1.0 and γM2 = 1.25.

[p4697] C091, C094, C095, C096: Design Manual for Structural Stainless Steel, Third Edition (Euro Inox/SCI, 2006; “DM3”).

[p4698] DM3 implements EN 1993-1-4:2006. For plated elements it refers to EN 1993-1-5; for transverse forces in C096 it refers to prEN 1993-1-5:2004, as instructed. For joints it refers to EN 1993-1-8.

[p4699] Each DM3 rule is cited by its DM3 section or table number together with the EN 1993-1-4/1-5/1-8 clause it reproduces.

[p4700] γM0 = γM1 = 1.10 and γM2 = 1.25 (DM3 Table 2.1).

[p4701] E = 200 000 N/mm² (DM3 3.2.4).

[p4702] ε = [(235/fy)(E/210 000)]^0.5.

[p4703] Conventions.

[p4704] Units are kN, kNm, mm and N/mm².

[p4705] Utilisation = design effect/design resistance. ✓ means the check is satisfied.

[p4706] Every selection or interpretation that is not a supplied fact is stated where it is made.

[p4707] Summary of results

[p4708] Principal interpretations

[p4709] C075. The wider flange (47 mm) is in compression. The rounded corners are allowed for by δ = 0.0194 because r/bp > 0.1 for the lips. χd is refined by the optional iteration of 5.5.3.2(10).

[p4710] C076. The internal wall is taken to carry 6 m joists from both sides, simply supported on the wall, so NEd = 30.5 kN. With one side only, NEd = 18.7 kN (0.54). Joists continuous over the wall would raise NEd to 36.4 kN (1.05).

[p4711] C078. Cmy = 0.9 (sway mode of the portal) is adopted. The simplified alternative Eq. (6.36) of BS EN 1993-1-3 gives 1.04; the member is verified by the BS EN 1993-1-1 6.3.3 route.

[p4712] C088. Mcr is from an elastic flexural–torsional buckling analysis of the actual moment diagram with the load on the top flange: Mcr = 134 kNm. The analysis was validated against the C1/C2 closed-form cases.

[p4713] C091. fy = 220 N/mm² (hot rolled strip) is adopted because the product form is not stated. With cold rolled strip, fy = 240 N/mm² and the utilisation is 0.73.

[p4714] C094. The angle and gusset are taken as hot rolled plate (fy = 220, fu = 520 N/mm²). The row of the first bolt is not given, so both layouts are checked. Bearing (245 kN), bolt shear (251 kN) and angle block tearing (252 kN) are within 3 %.

[p4715] C095. The flange contribution is evaluated with the largest panel moment (275 kNm), which is conservative. The bending–shear interaction is not formally required; its conservative value is 0.67.

[p4716] C096. The stiff bearing length is the 12 mm plate thickness. With no stiffener under the load, the panel length is a = 2500 mm.

[p4717] Connection cases

[p4718] Cases C039, C041, C110, C111, C112, C114, C115, C116, C117, C118, C119, C121, C122, C123, C124

[p4719] 0 Common design basis (applies to all 15 reports)

[p4720] All 15 fixed details are verified by the limit-state partial-factor method of EN 1990, using the component method of EN 1993-1-8 with EN 1993-1-1 and EN 1993-1-5. No worked example or reference solution was used. Utilisation U = action / resistance; U ≤ 1.0 passes.

[p4721] Standards set used

[p4722] Partial factors (EN 1993-1-1 6.1(1) and EN 1993-1-8 Table 2.1, values as set by the UK NA; the Singapore NA values are taken as identical)

[p4723] If the net-section and block-tearing checks were instead made with γM2 = 1.25, every such resistance below would fall by 12 %; no verdict in this report changes, because those checks have large margins.

[p4724] Steel strengths (EN 1993-1-1 3.2.1 with the NA reference to EN 10025-2: fy by thickness, fu = lower bound of the range)

[p4725] E = 210 000 N/mm²; G = 81 000 N/mm² (EN 1993-1-1 3.2.6).

[p4726] Bolts (EN 1993-1-8 Table 3.1, Table 3.4, 3.9; class 8.8: fyb = 640, fub = 800 N/mm²)

[p4727] Bearing: Fb,Rd = k1 αb fu d t / γM2 (EN 1993-1-8 Table 3.4). For bolts loaded in two directions, the bearing resistance is evaluated separately for the vertical and horizontal components, each with the end/edge distances in that direction, and combined as √[(Fv,Ed/Fb,ver,Rd)² + (Fh,Ed/Fb,hor,Rd)²] ≤ 1 (SCI P358 directional bearing approach).

[p4728] Welds (EN 1993-1-8 4.5.3)

[p4729] Simplified method (4.5.3.3): fvw,d = fu / (√3 βw γM2) = 222.8 N/mm² for S275 and 241.2 N/mm² for S355; Fw,Rd = fvw,d a per unit length, independent of force direction (conservative).

[p4730] Directional method (4.5.3.2): √[σ⊥² + 3(τ⊥² + τ∥²)] ≤ fu/(βw γM2) and σ⊥ ≤ 0.9 fu/γM2. For a force per unit length w perpendicular to the weld axis at angle θ to the throat plane this gives Fw,T,Rd = K Fw,L,Rd with K = √3 / √(1 + 2cos²θ) (SCI P363 weld tables): K = 1.225 for θ = 45°, 1.095 for θ = 30°, 1.414 for θ = 60°.

[p4731] Combined longitudinal (FL) and transverse (FT) actions: (FL/Fw,L,Rd)² + (FT/Fw,T,Rd)² ≤ 1, equivalent to the directional criterion.

[p4732] Weld metal is matching unless a case states otherwise; a joint between grades uses the weaker part (EN 1993-1-8 4.2(2)).

[p4733] Section data are BS 4-1 / EN 10365 dimensions as tabulated in SCI P363. Root fillets are excluded where a member is idealised as three rectangles (two flanges and a clear web), which is stated in each case.


Table 1


01  C001 | 02  C005 | 03  C007 | 04  C009 | 05  C011

06  C012 | 07  C013 | 08  C014 | 09  C015 | 10  C017

11  C019 | 12  C020 | 13  C022 | 14  C024 | 15  C025

16  C026 | 17  C027 | 18  C028 | 19  C029 | 20  C030

21  C031 | 22  C032 | 23  C033 | 24  C035 | 25  C038

26  C047 | 27  C048 | 28  C049 | 29  C050 | 30  C051

31  C052 | 32  C054 | 33  C057 | 34  C058 | 35  C059

36  C061 | 37  C062 | 38  C063 | 39  C064 | 40  C065

41  C075 | 42  C076 | 43  C078 | 44  C085 | 45  C086

46  C088 | 47  C091 | 48  C094 | 49  C095 | 50  C096

51  C002 | 52  C003 | 53  C006 | 54  C008 | 55  C016

56  C040 | 57  C046 | 58  C055 | 59  C066 | 60  C079

61  C080 | 62  C087 | 63  C089 | 64  C090 | 65  C093

66  C097 | 67  C101 | 68  C102 | 69  C103 | 70  C104

71  C105 | 72  C106 | 73  C107 | 74  C108 | 75  C039

76  C041 | 77  C110 | 78  C111 | 79  C112 | 80  C114

81  C115 | 82  C116 | 83  C117 | 84  C118 | 85  C119

86  C121 | 87  C122 | 88  C123 | 89  C124 | 


Table 2


Case | Lcr (mm) | Mcr (kNm) | λ̄LT | χLT,mod | Mb,Rd (kNm) | MEd/Mb,Rd | Result

1 – load suspended from bottom flange | 7613 | 120.7 | 1.281 | 0.555 | 109.8 | 0.88 | Adequate

2 – load at top-flange level (destabilizing) | 9013 | 97.8 | 1.423 | 0.469 | 92.9 | 1.04 | Not adequate


Table 3


 | 6.10a: 1.35Gk + 1.5ψ0Qk | 6.10b: 1.25Gk + 1.5Qk

UDL F1,d (kN/m) | 1.35×15 + 1.05×30 = 51.75 | 1.25×15 + 1.5×30 = 63.75

Point load F2,d (kN) | 1.35×40 + 1.05×50 = 106.5 | 1.25×40 + 1.5×50 = 125.0


Table 4


Check | Tabulated resistance | Design effect | Ratio

Bending, Mc,y,Rd | 649 kNm | 539.8 kNm | 0.83 ✓

Shear, Vc,Rd | 909 kN | 269.7 kN | 0.30 ✓

Unstiffened web, end bearing FRd (c = 0, ss = 50 mm) | 324 kN | 269.7 kN | 0.83 ✓


Table 5


Design load | 6.10a | 6.10b (governs)

Self weight F1,d (kN/m) | 4.05 | 3.75

F2,d at B (kN) | 117 | 140

F3,d at C (kN) | 58.5 | 70


Table 6


Resistance | Blue Book | Calculated

Nc,Rd (Npl,Rd) | 5660 kN | 5658 kN

Nb,y,Rd | 5010 kN | 5012 kN

Nb,z,Rd | 3670 kN | 3672 kN

Nb,T,Rd | 4040 kN | 4037 kN


Table 7


Resistance | Buckling length | Blue Book | Calculated

Nc,Rd | – | 3380 kN | 3382 kN

Nb,y,Rd | 6.0 m | 2970 kN | 2967 kN

Nb,z,Rd | 3.0 m | 2950 kN | 2946 kN

Nb,T,Rd | 3.0 m | 2980 kN | 2978 kN


Table 8


Condition | This column

Hot-rolled I/H section (or RHS) | UKC ✓

Class 1, 2 or 3 under compression | Class 1 ✓

Linear bending-moment diagrams about both axes | Nominal end moments only, ψ = 0 ✓

Laterally restrained in y and z at each floor, unrestrained between | As specified ✓

Minor axis: kzz ≤ 1.5 requires ψz ≤ 0.0625 (I/H, Class 1/2) | ψz = 0 ✓

Major axis with pinned base (ψy = 0): kyy ≤ 1.0 requires NEd/Nb,y,Rd ≤ 0.83 | 589/1307 = 0.451 ≤ 0.83 ✓


Table 9


Component (tying) | Resistance | FEd | Ratio

End plate + bolts (T-stub, Mode 1 governs) | 380 kN | 175 kN | 0.46

Beam web in tension | 1027 kN | 175 kN | 0.17

Column web (yield lines) | 445 kN | 175 kN | 0.39

Web welds (6 mm) | ≈ 644 kN | 175 kN | adequate, but not full strength


Table 10


Item | Provided | Requirement | 

End plate thickness (M20 8.8) | 10 mm | P358 standard 10 mm; ductility tp ≤ 0.36d√(fub/fy) = 12.3 mm (EN 1993-1-8 6.4.2(2)) | ✓

Gauge p3 / plate width | 90 / 150 mm | P358 standard 90 mm gauge with 150 mm plate | ✓

Edge distance e2 = (150 − 90)/2 | 30 mm | ≥ 1.2d0 = 26.4 mm | ✓

Pitch p1 | 70 mm | ≥ 2.2d0 = 48.4 mm; ≤ min(14t; 200) = 140 mm | ✓

Spacing p2 = p3 | 90 mm | ≥ 2.4d0 = 52.8 mm | ✓

End distances, top/bottom row to plate edge | 90 / 112.8 mm | ≥ 1.2d0 | ✓

Plate within beam depth; full-depth plate welded to web and flanges | yes | P358 full-depth detail | ✓

Location on column | not near column top | no reduced end distance in column web | ✓


Table 11


Check | Resistance | Effect | Ratio

Beam web shear (tw hp) | 623 kN | 400 kN | 0.64

Bolt group (0.8 n Fv,Rd) | 602 kN | 400 kN | 0.66

Web welds (shear) | 681 kN | 400 kN | 0.59

Column web local shear, per plane | 904 kN | 200 kN | 0.22


Table 12


Component (tying) | Resistance | Effect | Ratio

End plate + bolts (Mode 1) | 511 kN | 350 kN | 0.69

Beam web in tension | 1348 kN | 350 kN | 0.26

Flange welds (per flange, area share) | 381 kN | 106 kN | 0.28

Column web (yield lines) | 445 kN | 350 kN | 0.79


Table 13


 | Left | Right

Beam (tw) | 406 × 178 × 74 UKB (9.5 mm) | 533 × 210 × 92 UKB (10.1 mm)

VEd = tying force | 200 kN | 300 kN

Bolts | 4 × 1 line, p1 = 70 | 5 × 2 lines, p1 = 70, p2 = 60

Fin plate | 100 × 10 × 290 deep | 160 × 10 × 360 deep

e1 (vertical) / e2,p (to free edge) / e2,b (to beam end) | 40 / 50 / 40 mm | 40 / 50 / 40 mm

Lever arm z (weld line to bolt-group centroid) | 50 mm | 50 + 60/2 = 80 mm


Table 14


Fin plate | n·Fv,Rd,u | ΣFb,hor,Rd,u | Net section | Block tearing | Resistance | Tying force | Ratio

Left | 428 | 565 | 678 (Anet = 2020 mm²) | 661 | 428 kN | 200 kN | 0.47 ✓

Right | 1069 | 1320 | 839 (Anet = 2500 mm²) | 960 | 839 kN | 300 kN | 0.36 ✓


Table 15


Beam web | ΣFb,hor,Rd,u | Net section | Block tearing | Resistance | Ratio

Left (tw = 9.5 mm, e2,b = 40 mm) | 429 | 644 | 597 | 429 kN | 0.47 ✓

Right (tw = 10.1 mm) | 1191 | 847 | 938 | 847 kN | 0.35 ✓


Table 16


 | h1 (mm) | η | N1,Rd with kp = 1 | Tying force | Required kp | Limit on column stress ratio np

Left | 290 | 1.186 | 360 kN | 200 kN | ≥ 0.556 | np ≤ 0.82

Right | 360 | 1.472 | 379 kN | 300 kN | ≥ 0.791 | np ≤ 0.47


Table 17


Item | Provided | Requirement / basis | 

Column ends | prepared for full-contact bearing | essential for a bearing splice (P358) | ✓ (assumed)

Flange packs | 30 mm | make up (hl − hu)/2 = 30.2 mm so the cover plates bear flat on both columns | ✓

Web packs | 2 mm | make up (twl − twu)/2 = 1.7 mm so the web cleats align | ✓

Division plate | 25 mm, 310 mm across the column depth × 265 mm across the flanges | required because the upper flanges (outer face 127.0 mm from the axis) do not sit over the lower flanges (138.55–157.25 mm). Upper flange + fitted 30 mm pack reaches 157.1 mm. A 45° spread through 25 mm reaches 152.1 mm, so the load path onto the lower flange is established (≈ 13.5 mm of the lower flange from the flange alone, the remainder via the fitted packs). 265 mm ≥ b,upper = 254.6 mm | ✓

Flange cover-plate thickness | 12 mm | ≥ max(tf,u/2; 10 mm) = 10.0 mm (P358) | ✓

Flange cover-plate width / length | 250 / 525 mm | ≈ upper flange width (does not overhang it); length accommodates 2 rows each side with 40 mm ends and 50 mm to the splice | ✓

Flange bolts | 2 rows × 2 per column per flange | ≥ 4 bolts per flange each side (P358) | ✓

Edge distances e1 / e2 | 40 / 50 mm | ≥ 1.2d0 = 26.4 mm (BS EN 1993-1-8 Table 3.3) | ✓

Pitch p1 | 160 mm | ≥ 2.2d0 = 48.4 mm; ≤ min(14t; 200) = 168 mm (compression) | ✓

Gauge p2 | 150 mm | ≥ 2.4d0 = 52.8 mm, ≤ 168 mm. Edge on the upper flange (254.6 − 150)/2 = 52.3 mm, lower 78.7 mm; clear of the root zone (tw/2 + r = 17.0 mm) | ✓

Packing in the bolt grip | 30 mm > d/3 = 6.7 mm | BS EN 1993-1-8 3.6.1(12): βp = 9d/(8d + 3tp) = 0.720 applied to bolt shear | noted

Web cleats | 4 × 90 × 90 × 8 × 150, bolts at 35–80–35, 50 mm from the division plate | e2 = 35 ≥ 26.4, p2 = 80 ≥ 52.8 mm; hold the division plate and give positional/shear continuity | ✓


Table 18


Item | Provided | Requirement / basis | 

Column ends | prepared for full-contact bearing | essential for a bearing splice (P358) | ✓ (assumed)

Flange packs | 30 mm | make up (hl − hu)/2 = 30.2 mm so the cover plates bear flat on both columns | ✓

Web packs | 2 mm | make up (twl − twu)/2 = 1.7 mm so the web cleats align | ✓

Division plate | 25 mm, 310 mm across the column depth × 265 mm across the flanges | required because the upper flanges (outer face 127.0 mm from the axis) do not sit over the lower flanges (138.55–157.25 mm). Upper flange + fitted 30 mm pack reaches 157.1 mm. A 45° spread through 25 mm reaches 152.1 mm, so the load path onto the lower flange is established (≈ 13.5 mm of the lower flange from the flange alone, the remainder via the fitted packs). 265 mm ≥ b,upper = 254.6 mm | ✓

Flange cover-plate thickness | 12 mm | ≥ max(tf,u/2; 10 mm) = 10.0 mm (P358) | ✓

Flange cover-plate width / length | 250 / 525 mm | ≈ upper flange width (does not overhang it); length accommodates 2 rows each side with 40 mm ends and 50 mm to the splice | ✓

Flange bolts | 2 rows × 2 per column per flange | ≥ 4 bolts per flange each side (P358) | ✓

Edge distances e1 / e2 | 40 / 50 mm | ≥ 1.2d0 = 26.4 mm (BS EN 1993-1-8 Table 3.3) | ✓

Pitch p1 | 160 mm | ≥ 2.2d0 = 48.4 mm; ≤ min(14t; 200) = 168 mm (compression) | ✓

Gauge p2 | 150 mm | ≥ 2.4d0 = 52.8 mm, ≤ 168 mm. Edge on the upper flange (254.6 − 150)/2 = 52.3 mm, lower 78.7 mm; clear of the root zone (tw/2 + r = 17.0 mm) | ✓

Packing in the bolt grip | 30 mm > d/3 = 6.7 mm | BS EN 1993-1-8 3.6.1(12): βp = 9d/(8d + 3tp) = 0.720 applied to bolt shear | noted

Web cleats | 4 × 90 × 90 × 8 × 150, bolts at 35–80–35, 50 mm from the division plate | e2 = 35 ≥ 26.4, p2 = 80 ≥ 52.8 mm; hold the division plate and give positional/shear continuity | ✓


Table 19


Item | Provided | Requirement | 

Plate width 100 + 2(e1 + e2) | 310 mm | consistent (difference 0 mm) | ✓

Plate height 2e3 + 2p | 280 mm | consistent (difference 0 mm); all rows within the 200 mm RHS depth | ✓

e2, e3 | 50 mm | ≥ 1.2d0 = 31.2 mm (Table 3.3) | ✓

Pitch p | 90 mm | ≥ 2.2d0 = 57.2 mm | ✓

Bolt to RHS face e1 | 55 mm | clearance to the weld toe for tightening: 55 − 12 − 44/2 = 21 mm | ✓

Material | S275 plate, S355 RHS, 8.8 bolts | weld strength based on the lower grade (S275) | ✓

Plate thickness | 25 mm | thick plate limits prying; checked below | ✓


Table 20


 | 6.10a: 1.35Gk + 1.05Qk | 6.10b: 1.25Gk + 1.5Qk

F1,d (kN/m) | 7.20 | 8.25

F2,d (kN) | 106.5 | 125.0


Table 21


Resistance | Tabulated | Effect | Ratio

Mc,y,Rd (Class 1) | 322 kNm | 182.0 kNm | 0.565 ✓

Vc,Rd | 1470 kN | 83.1 kN | 0.057 ✓

End bearing (sealing plate), C1 + b1C2 = 364 + 75 × 11.4 | 1219 kN | 83.1 kN | 0.068 ✓

Web buckling (no welded flange plate), 1200 + 75 × 4.82 | 1562 kN | 83.1 kN | 0.053 ✓


Table 22


 | In-plane, about y-y | Out-of-plane, about z-z

Lcr | 3600 mm (node A to node C) | 1800 mm (lateral restraints at A, B, C)

λ̄ = Lcr/(iλ1) | 0.7986 | 0.3993

Φ | 0.8817 | 0.6006

χ | 0.7965 | 0.9530

Nb,Rd = χNpl,Rd/γM1 | 811.5 kN | 970.9 kN


Table 23


Condition | This column

Column in simple construction; moments are nominal (eccentric reactions only) | ✓ (beams on flexible end plates, pinned base)

Section Class 1, 2 or 3 | Class 2 ✓

Linear moment diagrams with the moment at one end and zero at the pinned base (ψ = 0) | ✓

Restrained laterally in both directions at the floors, no intermediate restraint | ✓ (Lcr = 3.5 m about both axes)

Axial ratio NEd/Nb,y,Rd ≤ 0.83, so that kyy ≤ 1.0 for ψ = 0 | 470/824 = 0.570 ≤ 0.83 ✓


Table 24


Check | Effect | Resistance | Ratio

Bending (Class 1) | 46.5 kNm | 177.9 kNm | 0.26

Shear with torsion | 31.0 kN | 756 kN | 0.041

Torsion | 3.10 kNm | 103.7 kNm | 0.030

LTB | λ̄LT = 0.28 ≤ 0.4 | – | neglected

SLS twist | 0.052° | – | negligible


Table 25


Action | Factor | Source

Permanent (unfavourable) | ξγG = 0.925 × 1.35 = 1.249, taken as 1.25 | UK NA Table NA.A1.2(B)

Wind (leading) | γQ = 1.5 | UK NA Table NA.A1.2(B)

Snow on roof, H ≤ 1000 m (accompanying) | γQψ0 = 1.5 × 0.5 = 0.75 | UK NA Table NA.A1.1

Office imposed load, category B (accompanying) | γQψ0 = 1.5 × 0.7 = 1.05 | UK NA Table NA.A1.1


Table 26


Level | Tributary height (m) | Wind per braced bay (kN)

Roof | 4.5/2 = 2.25 | 84.38

3rd floor | 4.5 | 168.75

2nd floor | 4.5 | 168.75

1st floor | (5.0 + 4.5)/2 = 4.75 | 178.12

(ground) | 5.0/2 = 2.50 | 93.75, straight into the foundations


Table 27


Storey | h (mm) | δH,Ed (mm) | HEd (kN) | VEd (kN)

4 (3rd floor – roof) | 4500 | 40.0 − 31.1 = 8.9 | 87.02 | 529.2

3 (2nd – 3rd floor) | 4500 | 31.1 − 20.9 = 10.2 | 269.36 | 3247.4

2 (1st – 2nd floor) | 4500 | 20.9 − 10.2 = 10.7 | 451.70 | 5965.7

1 (ground – 1st floor) | 5000 | 10.2 − 0 = 10.2 | 643.42 | 8683.9


Table 28


Storey | HEd/VEd | h/δH,Ed | αcr | αcr ≥ 10?

4 | 0.1644 | 505.6 | 83.1 | ✓

3 | 0.0829 | 441.2 | 36.6 | ✓

2 | 0.0757 | 420.6 | 31.8 | ✓

1 | 0.0741 | 490.2 | 36.3 | ✓


Table 29


Check | Result | Ratio

Hole in tension flange (6.2.5(4)) | 1084 ≥ 994 kN, so the hole is ignored for My | ✓

Cross-section, elastic σx (top flange tip) | 268.3 ≤ 275 N/mm² | 0.976

Cross-section, bottom flange with hole | 250.1 N/mm² | 0.91

Shear with torsion | 51.9 ≤ 359 kN | 0.14

LTB + minor axis + torsion (EN 1993-6 Annex A) | 0.734 | 0.73

Permanent twist (SLS) | 2.21° at mid-span | –


Table 30


Quantity | Value

Bimoment under the left wheel, B(3.0) | 1.186 kNm²

Bimoment under the right wheel, B(6.0) | 0.997 kNm²

Maximum bimoment | 1.186 kNm² at z = 3.00 m

Total torque reactions, left / right | 0.800 / 1.200 kNm

St Venant torque at the supports, left / right | 0.508 / 0.586 kNm

Warping torque at the right support | 0.614 kNm

Twist under the left wheel (ULS) | 0.01484 rad (0.851°)


Table 31


Check | Result | Ratio

Cross-section (elastic, z = 3.0 m) | 104.3 ≤ 265 N/mm² | 0.39

Shear with torsion (right support) | 67.5 ≤ 926 kN | 0.07

LTB alone | 133.5 ≤ 277.1 kNm | 0.48

LTB + Mz + torsion (EN 1993-6 Annex A) | 0.617 | 0.62

SLS horizontal at rail (characteristic) | 9.1 ≤ 12.5 mm | 0.73

SLS vertical (characteristic) | 3.8 ≤ 12.5 mm | ✓


Table 32


Combination | Factors (outer / inner / self wt) | wEd (kN/m) | tEd (kNmm/m) | My,Ed (kNm) | VEd (kN)

A – maximum bending | 1.35 / 1.35 / 1.35 | 10.732 | −168.4 | 33.54 | 26.83

B – maximum torsion, both leaves | 1.35 / 1.00 / 1.00 | 9.525 | −280.4 | 29.77 | 23.81

C – construction stage, outer leaf built first (judgement) | 1.35 / – / 1.00 | 6.525 | −572.0 | 20.39 | 16.31


Table 33


 | Comb. A | Comb. B | Comb. C

Bimoment at mid-span (kNm²) | 0.0894 | 0.1488 | 0.3036

Twist at mid-span, ULS (rad) | 0.0147 | 0.0244 | 0.0498

Support torque T (kNm) | 0.421 | 0.701 | 1.430

of which St Venant / warping (kNm) | 0.294 / 0.127 | 0.489 / 0.212 | 0.998 / 0.432


Table 34


 | Comb. A | Comb. B | Comb. C

σMy (N/mm²) | 61.1 | 54.2 | 37.1

σw = B/Ww (N/mm²) | 9.2 | 15.3 | 31.1

σMz, with Mz = φMy (N/mm²) | 6.0 | 8.9 | 12.4

σx,Ed (≤ fy = 265) | 76.3 (0.29) ✓ | 78.4 (0.30) ✓ | 80.7 (0.30) ✓


Table 35


 | Comb. A | Comb. B | Comb. C

My,Ed/Mb,Rd | 0.3706 | 0.3289 | 0.2253

Mz,Ed/Mz,Rk | 0.0125 | 0.0185 | 0.0259

kα | 1.293 | 1.252 | 1.160

kw kzw kα B/BRk | 0.0306 | 0.0487 | 0.0898

Total | 0.414 ✓ | 0.396 ✓ | 0.341 ✓


Table 36


Combination | Factors (outer / inner / self wt) | wEd (kN/m) | tEd (kNmm/m)

A – maximum bending | 1.35 / 1.35 / 1.35 | 11.678 | −1205.0

B – maximum torsion, both leaves | 1.35 / 1.00 / 1.00 | 10.463 | −1220.7

C – construction stage, outer leaf first (judgement) | 1.35 / – / 1.00 | 7.463 | −1265.7


Table 37


 | A | B | C

TEd at supports (kNm) | 3.012 | 3.052 | 3.164

τt,Ed = TEd/Wt (N/mm²) | 7.78 | 7.89 | 8.18

φmax, ULS (rad) | 0.00151 | 0.00153 | 0.00159


Table 38


Part | Grade and standard | fy (N/mm²) | fu (N/mm²)

SHS (t = 6.3 mm) | S460, BS EN 10219-1 | 460 (t ≤ 16) | 530: lower of the NH (540) and MH minima; the delivery condition is not stated

Plate (t = 40 mm) | S355, BS EN 10025-2 | 345 (16 < t ≤ 40) | 470

Bolts | M30 class 8.8 (d0 = 33 mm, As = 561 mm²) | – | fub = 800


Table 39


Item | Provided | Minimum | Maximum (steel not exposed to weather) | 

e1 | 60 mm | 1.2d0 = 39.6 mm | no upper limit applies (the 4t + 40 mm limit is only for exposed steel) | ✓

e2 | 40 mm | 1.2d0 = 39.6 mm | as above | ✓

p1 | 75 mm | 2.2d0 = 72.6 mm | min(14t; 200) = 200 mm | ✓

p2 | 80 mm | 2.4d0 = 79.2 mm | 200 mm | ✓


Table 40


Factor | Value | Reference

γM0 (yielding of member/plate) | 1.0 | UK NA to BS EN 1993-1-1

γM2 (net-section fracture of member/plate) | 1.1 | UK NA to BS EN 1993-1-1

γM2 (bolts, welds, plates in bearing) | 1.25 | UK NA to BS EN 1993-1-8

γM2 for the fu term of block tearing | 1.25 (conservative) | BS EN 1993-1-8 3.10.2


Table 41


Component | Resistance (kN) | Utilisation

SHS gross yielding | 1255 | 0.97

SHS wall shear at welds | 1840 | 0.66

Plate net section | 1446 | 0.84

Plate block tearing | 2739 | 0.45

Bolt group (6 × M30 8.8, threads in shear plane) | 1293 | 0.94

Fillet welds (4 × 275 mm, 8 mm) | 1439 | 0.85


Table 42


Axis | Lcr (mm) | λ̄ = Lcr/(iλ1) | Φ | χ | Nb,Rd = χNpl,Rd (kN)

y–y (in plane, A to C) | 3600 | 0.9048 | 0.9551 | 0.7930 | 2626

z–z (out of plane, restraints at A, B, C) | 1800 | 0.6772 | 0.7603 | 0.9042 | 2995


Table 43


Check (BS EN 1993-1-3) | Value | Limit | Result

Table 5.1: b/t, flange with edge fold | 47/0.96 = 49.0 | 60 | ✓

Table 5.1: c/t, edge fold | 16/0.96 = 16.7 | 50 | ✓

Table 5.1: h/t, web | 150/0.96 = 156.2 | 500 | ✓

5.2(2): c/b, compression flange | 16/47 = 0.340 | 0.2 to 0.6 | ✓

5.2(2): c/b, tension flange | 16/41 = 0.390 | 0.2 to 0.6 | ✓

5.1(3): r/t | 3/0.96 = 3.12 | ≤ 5 | ✓

5.1(3): r/bp, web / flanges | 0.020 / 0.065 / 0.075 | ≤ 0.10 | ✓

5.1(3): r/bp, lips | 3/15.5 = 0.194 | ≤ 0.10 | ✗

5.1(6): r ≤ 0.04tE/fyb | 3 mm | 23.0 mm | ✓ (no testing needed)


Table 44


Cycle | σcom/fyb | λ̄p,b | ρb | be2 (mm) | λ̄p,c | ρc | ceff (mm)

0 | 1.0000 | 1.0295 | 0.7638 | 17.57 | 0.9812 | 0.8239 | 12.77

1 | 0.6463 | 0.8277 | 0.8871 | 20.40 | 0.7888 | 0.9656 | 14.97

2 | 0.6884 | 0.8542 | 0.8692 | 19.99 | 0.8141 | 0.9447 | 14.64

3 | 0.6826 | 0.8506 | 0.8716 | 20.05 | 0.8107 | 0.9475 | 14.69

4 | 0.6834 | 0.8511 | 0.8713 | 20.04 | 0.8111 | 0.9471 | 14.68

5 | 0.6833 | 0.8510 | 0.8713 | 20.04 | 0.8111 | 0.9472 | 14.68

6 | 0.6833 | 0.8510 | 0.8713 | 20.04 | 0.8111 | 0.9472 | 14.68


Table 45


Cycle | As (mm²) | Is (mm⁴) | b1 (mm) | K1 (N/mm²) | σcr,s (N/mm²) | λ̄d | χd

0 | 29.12 | 457.3 | 40.91 | 0.1606 | 269.7 | 1.1393 | 0.6463

1 | 33.95 | 733.8 | 40.12 | 0.1677 | 299.5 | 1.0811 | 0.6884

2 | 33.25 | 687.6 | 40.23 | 0.1667 | 295.1 | 1.0891 | 0.6826

3 | 33.34 | 693.6 | 40.21 | 0.1668 | 295.7 | 1.0880 | 0.6834

4 | 33.33 | 692.8 | 40.22 | 0.1668 | 295.6 | 1.0882 | 0.6833

5 | 33.33 | 692.9 | 40.22 | 0.1668 | 295.6 | 1.0881 | 0.6833

6 | 33.33 | 692.9 | 40.22 | 0.1668 | 295.6 | 1.0881 | 0.6833


Table 46


Property | Sharp corners | With corner reduction (5.1(5))

Aeff (mm²) | 211.66 | –

Neutral axis zc (from compression-flange midline, mm) | 83.37 | 83.37

Iy,eff (mm⁴) | 7.0539 × 10⁵ | 6.7803 × 10⁵ (×(1 − 2δ))

Weff,y,com = Iy,eff/zc (mm³) | 8461 | 8133

Weff,y,ten = Iy,eff/(hp − zc) (mm³) | 10748 | 10331

Weff,y = min (mm³) | 8461 | 8133


Table 47


Property | Sharp corners | Design value (Eq. 5.1a–c)

A (mm²) | 592.1 | Ag = 580.1 (×(1 − δ))

Iy (mm⁴) | 1.9364 × 10⁶ | 1.8581 × 10⁶ (×(1 − 2δ))

Iz (mm⁴) | 1.9849 × 10⁵ | 1.9046 × 10⁵ (×(1 − 2δ))

Iw (mm⁶) | 1.2161 × 10⁹ | 1.1177 × 10⁹ (×(1 − 4δ))

IT (mm⁴), Σ bp t³/3 of the two channels | 265.6 | 265.6


Table 48


Mode | Ncr (kN) | λ̄ | Φ | χ | Nb,Rd = χAeff fyb/γM1 (kN)

Flexural, y–y | 427.9 | 0.5108 | 0.6833 | 0.8794 | 98.2

Flexural, z–z | 43.9 | 1.5954 | 2.0098 | 0.3094 | 34.5

Torsional | 79.0 | 1.1889 | 1.3749 | 0.4842 | 54.1


Table 49


Built-up section | Sharp corners | Stiffness value (Eq. 5.1)

A (mm²) | 3516.5 | 3485.9

Iy (mm⁴) | 6.2831 × 10⁷ | 6.1739 × 10⁷

Iz (mm⁴) | 6.5619 × 10⁶ | 6.4479 × 10⁶

Iw (mm⁶) | 2.1540 × 10¹¹ | 2.0792 × 10¹¹

IT = Σ bp t³/3 (mm⁴), both channels | 10270 | 10270

Wel,y = Iy/(hp/2) (mm³) | 362138 | –


Table 50


Mode | λ̄ = √(NRk/Ncr) | Φ | χ (curve b) | χNRk/γM1 (kN)

y–y | 0.2946 | 0.5595 | 0.9661 | 670.6

z–z | 0.9116 | 1.0365 | 0.6537 | 453.8

torsional | 0.6993 | 0.8294 | 0.7841 | 544.3


Table 51


 | kyy | kzy | Eq. (6.61) | Eq. (6.62)

Cmy = 0.9 (adopted), CmLT = 0.6 | 0.9106 | 0.9871 | 0.846 | 0.943

Cmy = 0.6, CmLT = 0.6 | 0.6071 | 0.9871 | 0.586 | 0.943


Table 52


Alternative | Npl,Rd (kN) | Nu,Rd (kN) | Nt,Rd (kN) | NEd/Nt,Rd | Result

(a) Welded, 2 L50 × 50 × 5 | 225.6 | – (no holes) | 225.6 | 0.975 | Adequate

(b) Bolted, 2 L50 × 50 × 5 | 225.6 | 157.2 | 157.2 | 1.40 | Not adequate

(b) Bolted, 2 L60 × 60 × 6 | 324.8 | 235.1 | 235.1 | 0.936 | Adequate; net-section fracture governs (not ductile)


Table 53


Axis | λ̄ | α | Φ | χ | Nb,Rd = χAfy/γM1 (kN) | NEd/Nb,Rd

y–y | 0.3818 | 0.34 | 0.6038 | 0.9332 | 5502 | 0.604

z–z | 0.7428 | 0.49 | 0.9088 | 0.6981 | 4116 | 0.808


Table 54


Check | Resistance (kN) | Utilisation

Cross-section compression (6.2.4) | 5896 | 0.564

Flexural buckling y–y (6.3.1) | 5502 | 0.604

Flexural buckling z–z (6.3.1), governing | 4116 | 0.808


Table 55


Item | Provided (mm) | Limit (mm) | Result

e1, last bolt to angle end / first bolt to gusset edge | 30 / 30 | ≥ 1.2d0 = 21.6 | ✓

e2, toe-side row to toe of leg | 25 | ≥ 1.2d0 = 21.6 | ✓

e2, heel-side row to heel | 40 | ≥ 21.6 | ✓

e2, rows to gusset edges | ≥ 33.8 | ≥ 21.6 | ✓

p1, same row | 60 | ≥ 2.2d0 = 39.6; ≤ min(14t; 200) = 140 | ✓

p2, between staggered rows | 35 | ≥ 1.2d0 = 21.6 (staggered), with L = √(30² + 35²) = 46.1 ≥ 2.4d0 = 43.2 | ✓


Table 56


k | x | w | share | Anet,s | Nu,Rd,s | Nj,s | Anet,z | Nj,z

1 | 30 | 117.5 | 1/8 | 995 | 413.9 | 3311 | – | –

2 | 60 | 135.0 | 2/8 | 1170 | 486.7 | 1947 | 967 | 1609

3 | 90 | 152.5 | 3/8 | 1345 | 559.5 | 1492 | 1142 | 1267

4 | 120 | 170.0 | 4/8 | 1520 | 632.3 | 1265 | 1317 | 1096

5 | 150 | 187.5 | 5/8 | 1695 | 705.1 | 1128 | 1492 | 993

6 | 180 | 205.0 | 6/8 | 1870 | 777.9 | 1037 | 1667 | 925

7 | 210 | 222.5 | 7/8 | 2045 | 850.7 | 972 | 1842 | 876

8 | 240 | 240.0 | 8/8 | 2220 | 923.5 | 924 | 2017 | 839


Table 57


Component mode | Resistance (kN)

Angle: gross yielding | 384.0

Angle: net-section fracture (β3, zig-zag section) | 337.9

Angle: block tearing, first bolt in heel-side row | 310.5

Angle: block tearing, first bolt in toe-side row | 251.8

Gusset: gross yielding (x = 240 mm) | 480.0

Gusset: net-section fracture (least of critical and intermediate sections) | 839.0

Gusset: block tearing | 471.6

Bolt group: shear (8 × Fv,Rd) | 251.2

Bearing, end bolts governing (8 × Fb,Rd,min) | 245.4


Table 58


Stiffener | A (mm²) | I (10⁶ mm⁴) | i (mm) | λ̄ (Lcr = 375 mm) | χ | Nb,Rd (kN) | NEd (kN)

Under the load | 2646 | 8.000 | 55.0 | 0.104 | 1.00 | 1106 | 440 (0.40)

At the supports | 2523 | 8.000 | 56.3 | 0.102 | 1.00 | 1055 | 220 (0.21)


Table 59


Item | Value | Reference

Section class | Class 1 | Table 5.2

Notch depth / limit | 50 mm ≤ 174.5 mm ✓ | SCI P358

Notch length / limit () | 100 mm ≤ 283.7 mm ✓ | SCI P358

 unnotched, load at top flange | 46.5 kNm | SN003 (, )

 unnotched, load-height effect omitted (comparison) | 63.9 kNm | SN003

Notch reduction factor  | 0.853 | Adopted model

 notched | 39.6 kNm | —

 / curve | 1.942 / c () | 6.3.2.2, UK NA

 (bound ),  | 0.260 | 6.3.2.3

 | 38.8 kNm | Eq. (6.55)


Table 60


Pass |  used (mm) |  (kN/m) |  (kN/m) | Change in 

0 | 0 | 5.967 | 7.967 | —

1 | 0.406 (response to the initial 7.92 kN/m) |  | 8.143 | +2.95%

2 | 0.422 (response to the revised 8.07 kN/m) |  | 8.150 | +0.11%


Table 61


Quantity | Line load | Resultant over  m | Per end support of the bracing girder

Stabilising action  (final) | 6.15 kN/m | 55.3 kN | 27.7 kN

Gable wind to roof bracing  | 2.00 kN/m | 18.0 kN | 9.0 kN

Combined wind + stabilising | 8.15 kN/m | 73.3 kN | 36.7 kN


Table 62


Load | 6.10a:  | 6.10b: 

UDL |  kN/m |  kN/m

 |  kN |  kN

 |  kN |  kN


Table 63


Blue Book entry |  | 

 column | 1.100 | 276.0 kNm

 column | 1.004 | 319.1 kNm

Interpolated at  | — | 289.0 kNm

Direct calculation (Step 4) | 1.066 | 290.5 kNm


Table 64


Check | Demand | Resistance | Utilisation

Shear at A | 137 kN | 649.9 kN | 0.21

Bending (Class 1, plastic) | 260 kNm | 404.3 kNm | 0.64

LTB, direct (, ) | 260 kNm | 290.5 kNm | 0.89

LTB, Blue Book (interpolated / ) | 260 kNm | 289.0 / 276.0 kNm | 0.90 / 0.94


Table 65


Blue Book entry ( m) |  | 

 column | 1.056 | 342.4 kNm

 column | 0.862 | 442.8 kNm

Linear interpolation at  | — | 406.6 kNm

Direct calculation (Step 4) | 0.920 | 410.8 kNm


Table 66


Check | Demand | Resistance | Utilisation

Shear at A | 225 kN | 720.9 kN | 0.31

Bending (Class 3, elastic) | 330 kNm | 514.8 kNm | 0.64

LTB, direct (, ) | 330 kNm | 410.8 kNm | 0.80

LTB, Blue Book (interpolated / ) | 330 kNm | 406.6 / 342.4 kNm | 0.81 / 0.96


Table 67


 | Smaller beam (S): 406 × 178 × 74 | Larger beam (L): 533 × 210 × 92

, , , ,  (mm) | 412.8, 179.5, 9.5, 16.0, 10.2 | 533.1, 209.3, 10.1, 15.6, 12.7

 | 340 kN | 550 kN

End plate, rows,  | 200 × 10, 4 rows, 290 mm | 200 × 12, 6 rows, 430 mm

Clear notch length  | 120 mm | 110 mm


Table 68


Detailing requirement [P358] | S | L | Status

 (nominal torsional restraint) | 290 ≥ 247.7 | 430 ≥ 319.9 | ✓

Gauge 90–140 mm; pitch 70 mm | 140 / 70 | 140 / 70 | ✓

;  | 40 / 30 | 40 / 30 | ✓

Rotation capacity,  /  mm [EN 1993-1-8, 6.4.2(2)] | 10 | 12 | ✓


Table 69


Property | S (tee depth 362.8 mm) | L (tee depth 483.1 mm)

 | 6211 mm² | 8056 mm²

Centroid above bottom fibre | 104.3 mm | 149.5 mm

 | 8391 cm⁴ | 19 989 cm⁴

 (notch edge) | 324.6 cm³ | 599.1 cm³

 | 3578 mm² | 5068 mm²

 | 568.2 kN | 804.6 kN

 | 0.598 ✓ | 0.684 ✓

 | 89.3 kNm | 164.8 kNm

Reduced for shear,  [EN 1993-1-1, 6.2.8] |  → 85.8 kNm |  → 142.6 kNm

 | 340 × 0.130 = 44.2 kNm | 550 × 0.122 = 67.1 kNm

Bending utilisation | 0.52 ✓ | 0.47 ✓


Table 70


 |  end rows |  inner rows | Group rule [3.7(1)] |  | Util.

S () | 84.2 kN | 112.6 kN |  →  | 673.7 kN | 0.50

L () | 101.1 kN | 135.2 kN |  governs all →  | 1129.0 kN | 0.49


Table 71


 | Gross | Net () | Block (; ) | Governing | Util.

S | 725.1 kN | 869.4 kN (2020 mm²) | 620.2 kN (190; 1730 mm²) | 620.2 kN | 0.55

L | 1290.2 kN | 1539.1 kN (3576 mm²) | 1110.0 kN (228; 3228 mm²) | 1110.0 kN | 0.50


Table 72


Check | S (340 kN) | L (550 kN)

Welds (6 mm FW) | 0.65 | 0.70

Web shear at end plate | 0.86 | 0.89

Notched section — shear / bending | 0.60 / 0.52 | 0.68 / 0.47

Bolt group | 0.50 | 0.49

End plate shear (block governs) | 0.55 | 0.50

Supporting web bearing / local shear | 0.51 / 0.38 (combined) | —


Table 73


Situation |  (kNm) |  (kN) |  (mm) | Compression flange (kN) | Tension flange (kN) | T-stub  (kN) | T-stub  (kN)

1 | 350 | −2000 | 175 | 1183.2 + 1000 = 2183.2 | 1183.2 − 1000 = 183.2 | (350 000 − 2000×147.9)/372.9 = 145.3 | 2000 + 145.3 = 2145.3

2 | 350 | −350 | 1000 | 1183.2 + 175 = 1358.2 | 1183.2 − 175 = 1008.2 | (350 000 − 350×147.9)/372.9 = 799.8 | 350 + 799.8 = 1149.8


Table 74


Check | Demand | Resistance | Utilisation

Compression T-stub (Sit. 1) | 2145.3 kN | 2187 kN | 0.98 ✓

Column flange + web in compression, flange force (Sit. 1) | 2183.2 kN | 2286 kN | 0.96 ✓


Table 75


Pattern | Expression | Row total (mm)

Circular, individual |  | 1508

Circular, group |  | 827

Non-circular, individual |  | 1335

Non-circular, corner |  | 968

Non-circular, straight line across plate |  | 600


Table 76


Check | Demand | Resistance | Utilisation

Tension T-stub (Sit. 2) | 799.8 kN | 813.3 kN | 0.98 ✓

Per bolt (Sit. 2) | 799.8/4 = 200.0 kN | 203.3 kN | 0.98 ✓

Tension T-stub (Sit. 1) | 145.3 kN | 813.3 kN | 0.18 ✓


Table 77


Component | Governing situation | Utilisation

Concrete/plate compression T-stub | 1 | 2145.3/2187 = 0.98

Column flange + web in compression | 1 | 2183.2/2286 = 0.96

Tension T-stub (Mode 3, bolts) | 2 | 799.8/813.3 = 0.98

Joint moment resistance  | 1 / 2 | 350/356.8 = 0.98; 350/355.9 = 0.98

Tension-flange weld, 12 mm FW (simplified / directional) | 2 | 0.94 / 0.77

Web weld, 6 mm FW, horizontal shear | — | 0.16


Table 78


Sub-grade |  |  (reference) | vs  mm

JR | (40 + 30)/2 = 35 mm | (20 + 15)/2 = 17.5 mm | ✓

J0 | (55 + 45)/2 = 50 mm | (35 + 25)/2 = 30 mm | ✓


Table 79


Item | Calculated here | Blue Book basis | Comment

SHS tension,  | 823.6 kN |  = 2320 × 355 = 824 kN | identical

SHS at connection (2.5:1 model) | 306.4 kN | not tabulated (connection-specific) | governs member side, 0.46

M20 8.8 bolt shear (thread) | 94.1 kN | 94.1 kN | identical

M20 bearing on 8 mm S355 | 77.2 kN (, ) | 150.4 kN tabulated for ,  (full end/edge distances) | table value not applicable to the reduced distances; calculated value governs (0.91)

6 mm FW, S355, longitudinal / transverse | 1.01 / 1.24 kN/mm | 1.01 / 1.24 kN/mm | identical; transverse value = directional method


Table 80


Check | Utilisation

SHS gross / at connection | 0.17 / 0.46

Tee web net tension / block tearing | 0.60 / 0.62

Bolt group (bearing governs) | 0.91

Weld — simplified / directional | 1.01 (fails marginally) / 0.82 ✓

SHS sub-grade | S355J0H (JR-level toughness sufficient)


Table 81


Member | AB, GH | BD, DG | AC, EH | CE | BC, EG | CD, DE

Length (mm) | 3623.5 | 3623.5 | 3751.3 | 6497.4 | 970.9 | 3751.3


Table 82


Member | Force/ |  (kN)

AB, GH | −5.796 | −250.3

BD, DG | −5.537 | −239.2

AC, EH | +5.598 | +241.8

CE | +3.732 | +161.2

BC, EG | −0.966 | −41.7

CD, DE | +1.866 | +80.6


Table 83


Member |  |  | Utilisation

AB, GH | 250.3 kN | 341.4 kN | 0.73 ✓

BD, DG | 239.2 kN | 341.4 kN | 0.70 ✓


Table 84


Member |  |  | Utilisation

AC, EH | 241.8 kN | 425.8 kN | 0.57 ✓

CE | 161.2 kN | 425.8 kN | 0.38 ✓


Table 85


Member |  (kN) |  |  (mm) |  (mm²) |  (mm)

AB, GH (each) | −185.8 | −1.932 | 3623.5 | 1874 | 3.30

BD, DG (each) | −177.5 | −1.932 | 3623.5 | 1874 | 3.16

AC, EH (each) | +179.5 | +1.866 | 3751.3 | 1200 | 4.99

CE | +119.6 | +1.866 | 6497.4 | 1200 | 5.76

Internals | — | 0 | — | — | 0

Total  |  |  |  |  | 28.65


Table 86


Members | Section (S355J2H) | Governing | Utilisation

Top chord AB–BD–DG–GH | SHS 100 × 100 × 5.0 | Flexural buckling,  m | 0.73

Bottom chord AC–CE–EH | SHS 80 × 80 × 4.0 | Tension | 0.57

Verticals BC, EG | SHS 50 × 50 × 3.2 | Buckling | 0.23

Diagonals CD, DE | SHS 50 × 50 × 3.2 | Tension | 0.39

Deflection | — | 29.6 mm ≤ 46.7 mm | 0.63


Table 87


Trial  (mm from top) |  (kN)

778.4 (elastic NA) | −38.7

779.6 | −19.3

780.8 | 0.0


Table 88


Check | Demand | Resistance | Utilisation

Cross-section bending (hybrid, Class 4 effective) | 2608 kNm | 6423 kNm | 0.41

Lateral–torsional buckling (8 m, curve d) | 2608 kNm | 2875 kNm | 0.91

Shear buckling (non-rigid end posts) | 1304 kN | 1755.6 kN | 0.74

Flange-induced buckling | 121.7 | 388.5 | ✓


Table 89


Iteration |  (mm) |  |  (mm)

0 | 15.78 | 0.341 | 14.17

1 | 14.17 | 0.306 | 14.31

2 | 14.31 | 0.310 | 14.30


Table 90


 |  at 90 min | Status

12.5 mm | 632.2 °C (598.5 °C reached at 82.0 min) | ✗

15 mm | 575.0 °C | ✓ ≤ 598.5 °C


Table 91


Iteration |  (°C) |  |  |  |  | required  | next  (°C)

0 | 500.0 | 0.780 | 0.600 | 0.430 | 0.790 | 0.4511 | 607.9

1 | 607.9 | 0.451 | 0.296 | 0.465 | 0.772 | 0.4616 | 603.5

2 | 603.5 | 0.462 | 0.304 | 0.465 | 0.772 | 0.4614 | 603.6


Table 92


Result | Own integration | Supplied Elefir-EN

 at 90 min | 999.7 °C | 999.7 °C

Time to 598.5 °C | 20.3 min | 20.3 min

Time to  °C | 20.6 min | —


Table 93


Iteration |  (mm) |  | new  (mm)

0 | 15.48 | 0.335 | 13.93

1 | 13.93 | 0.301 | 14.07

2 | 14.07 | 0.304 | 14.06


Table 94


 (mm) |  (at ) |  at 90 min | Status

12.5 | 0.270 | 632.1 °C (reaches  at 83.2 min) | ✗

14.06 (required) | 0.304 | 595.7 °C | ✓

15 (selected) | 0.324 | 574.9 °C | ✓, 28.7 °C margin


Table 95


Load position |  (kNm) | Equivalent factor 

Point load at shear centre,  (load-height effect omitted) | 390.0 | 1.70

Point load at upper flange,  mm (adopted) | 175.2 | 0.76


Table 96


Segment | End moments (kNm) |  | 

A–B | −93.7 / +114.3 | −93.7/114.3 = −0.820 | 3.38 → 2.70

B–C | +114.3 / −111.4 | −111.4/114.3 = −0.975 | 3.74 → 2.70


Table 97


Arrangement |  (kNm) |  |  |  (kNm) | 

End restraints only (top-flange load) | 175.2 | 1.627 | 0.299 | 138.9 | 0.82

Plus mid-span restraint (segments) | 1847 | 0.501 | 0.884 | 410.0 | 0.28


Table 98


Axis |  |  |  | 

– (in-plane, supplied) | 6000 mm | 6000/(149.5×76.40) = 0.525 | 0.672 | 0.916

– (braced A, B, C) | 3000 mm | 3000/(37.9×76.40) = 1.036 | 1.179 | 0.574


Table 99


Check | Result

Classification at C (web ) | Class 1

Cross-section  at C (no  reduction;  and ) | 0.61 ✓

 /  /  | 0.916 / 0.574 / 0.858

 /  | 0.623 / 0.966

Eq. (6.61) / Eq. (6.62) | 0.560 / 0.874 ✓


Table 100


Axis |  |  | 

 | 4335/(138.2 × 76.40) = 0.411 | 0.620 | 0.922

 | 4335/(75.7 × 76.40) = 0.750 | 0.916 | 0.694


Table 101


Check | Result

Classification | Class 1

Cross-section ( kNm) | 0.04 (bending), 0.30 (axial)

 /  /  | 0.922 / 0.694 / 1.0 ()

,  | −0.427, 0.429

 /  | 0.458 / 0.820

Eq. (6.61) / Eq. (6.62) | 0.338 / 0.456


Table 102


Approach | Required  | Selected  | Utilisation

Simplified ( N/mm²) | 5.18 mm | 6 mm | 0.86

Basic strength (limit  N/mm²) | 5.42 mm | 6 mm | 0.90


Table 103


Axis |  (kN) |  |  |  | 

 | 484.2 | 0.880 | 1.005 | 0.671 | 228.9 kN

 | 159.1 | 1.535 | 1.957 | 0.315 | 107.6 kN


Table 104


 (min) | 5 | 10 | 15 | 20 | 25 | 30

 (°C) | 576.4 | 678.4 | 738.6 | 781.4 | 814.6 | 841.8

 (°C) | 189.4 | 390.5 | 555.3 | 672.9 | 750.6 | 801.6


Table 105


Factor | 800 °C | 900 °C | at 801.6 °C

 | 0.40 | 0.19 | 0.397

 | 0.34 | 0.18 | 0.337

 | 0.63 | 0.45 | 0.627


Table 106


Axis |  |  |  | 

 | 0.880 | 0.700 | 0.970 | 0.609

 | 1.535 | 1.221 | 1.638 | 0.366


Table 107


Situation | Governing check | Utilisation

Ambient ( kN,  kNm) | Buckling () + bending,  | 0.48

Fire R30 ( °C;  kN,  kNm) | Buckling () + bending,  | 0.65


Table 108


Element | Stress |  | Limits | Class

Outstand flange (welded) | compression | 15.46 | Class 3:  | 4

Web | pure compression | 29.92 | Class 3:  | 3

Web | bending | 29.92 | Class 1:  | 1


Table 109


Item | Value

 | 24.0 kNm

Flange / web class | 4 (outstand, ) / 3 (compression), 1 (bending)

,  | 0.858, 3211 mm²

 (neutral-axis shift 4.56 mm) | 232.9 cm³ ()

, ,  | 0.411, 0.891, 572.5 kN

 (lower bound) | 1.2

Interaction ratio | 0.83 ≤ 1.0 ✓


Table 110


Check | Demand | Resistance | Utilisation

Bearing ( N/mm²,  mm, no overlap) | 2635 kN | 2957 kN (with  mm) | 0.89

Plate plan | 465.8 × 477.1 mm | 600 × 600 mm | ✓

Plate thickness |  mm | 35 mm | 0.90

Web welds, shear ( mm,  mm) | 100 kN | 221.6 kN | 0.45


Table 111


Requirement for RHS K gap joints [Table 8.7, detail 2 requirements] | Value | Status

 (selects category) | 4/2 = 2.0 | —

 mm | 4, 2 mm | ✓

 | 12.5 × 2.0 = 25.0 | ✓ (at limit)

 | 30/50 = 0.60 | ✓

 mm | 50 mm | ✓

Gap  and  | 10 ≤ 11 ≤ 22; 11 ≥ 8 | ✓

Brace angle ; eccentricity limits | not stated | assumed satisfied (stated assumption)


Table 112


Block |  (N/mm²) |  (N/mm²)

1 | 100 | 150

2 | 70 | 105

3 | 40 | 60


Table 113


Block |  |  (N/mm²) | Branch |  | 

1 |  | 150 | : ,  |  | 0.210

2 |  | 105 | : ,  |  | 0.354

3 |  | 60 | : ,  |  | 0.215


Table 114


Element | Section | Governing thickness |  [EN 1993-1-10, 2.3.2(1)]

Beam flange | 457 × 191 × 98 UKB ( mm,  mm) | 19.6 mm | 355 − 0.25 × 19.6 = 350.1 N/mm²

Column flange | 305 × 305 × 198 UKC ( mm,  mm) | 31.4 mm | 355 − 0.25 × 31.4 = 347.2 N/mm²


Table 115


Sub-grade (Charpy) | −30 °C | −40 °C | at −35 °C | vs 19.6 mm

JR (27 J at +20 °C) | 15 | 15 | 15.0 | ✗

J0 (27 J at 0 °C) | 25 | 20 | 22.5 | ✓

J2 (27 J at −20 °C) | 40 | 35 | 37.5 | ✓


Table 116


Sub-grade | : −30 °C | −40 °C | at −35 °C | vs 19.6 mm

JR | 30 | 25 | 27.5 | ✓

J0 | 45 | 40 | 42.5 | ✓


Table 117


Sub-grade | −30 °C | −40 °C | at −35 °C | vs 31.4 mm

JR | 60 | 55 | 57.5 | ✓

J0 | 80 | 70 | 75.0 | ✓


Table 118


Element |  (mm) | Detail |  |  (°C) | Limiting  (mm) | Sub-grade

Beam flange | 19.6 | welded across end | 0.50 | −35 | J0: 22.5 at ; JR: 27.5 at  | S355J0 (JR minimum)

Column flange | 31.4 | welded attachments, no tension | ≤ 0 →  used | −35 | JR: 57.5 | S355JR


Table 119


Limit | Required / available | Status

Projection within plate thickness capability,  | 85.4 (99.9 for max) ≤ 99.9 mm | ✓

No overlap of the two flange T-stubs,  | 99.9 ≤ 138.6 mm | ✓

Outward projection within plate edge,  | 99.9 ≤ 139.75 mm | ✓

Effective length within plate width,  | 480.0 (509.0) ≤ 600 mm | ✓

Plate thickness for the required area,  |  ≤ 40 mm | ✓


Table 120


Mode | Expression (per side, 2 bolts) | Resistance per side | Two sides

1 — plate yielding |  | 434.6 kN | 869.1 kN

2 — yielding + bolt failure |  /  | 274.8 kN | 549.5 kN

3 — bolt failure |  | 320.7 kN | 641.5 kN


Table 121


Check | Demand | Resistance | Utilisation

Net tension | none (62.5 < 305.6 kN) | — | ✓

Compression + moment, upper section | 1767 kN / 15 kNm | 2560 kN / 272.8 kNm | 0.75

Bolt group shear | 8 kN | 376.3 kN | 0.02

Web weld shear (6 mm FW) | 8 kN | 374.8 kN | 0.02

Tying — bolts in tension | 460 kN | 641.5 kN | 0.72

Tying — T-stub (Mode 2 governs) | 460 kN | 549.5 kN | 0.84

Tying — web welds (6 mm FW, directional) | 460 kN | 521.8 kN | 0.88


Table 122


 |  |  |  |  |  | 

1700 mm² | 998.2 cm⁴ | 99.8 cm³ | 118.2 cm³ | 86.4 cm⁴ | 1.417 cm⁴ |  mm⁶


Table 123


Check | Demand | Resistance / limit | Utilisation

Cross-section bending (Class 4,  cm³) | 12.60 kNm | 21.14 kNm | 0.60

Shear | 20.29 kN | 143.6 kN | 0.14

LTB of C–B ( kNm, ) | 12.05 kNm | 17.66 kNm | 0.68

Deflection ( N/mm²) | 6.64 mm | 16.8 mm | 0.40


Table 124


Side | Governing bolt resistance |  (8 bolts) | Demand | Utilisation

Upper (with 25 mm packs) | 109.7 kN (shear × ) | 877.3 kN | 752.7 kN | 0.86 ✓

Lower (no packs) | 135.6 kN (shear) | 1084.4 kN | 752.7 kN | 0.69 ✓


Table 125


Component | Demand | Resistance | Utilisation

Flange cover plate (buckling, 0.6p) | 752.7 kN | 872.1 kN | 0.86

Flange bolts, upper (packing ) | 752.7 kN | 877.3 kN | 0.86

Flange bolts, lower | 752.7 kN | 1084.4 kN | 0.69

Web cover plates (buckling) | 415.2 kN | 776.1 kN | 0.53

Upper-column web bolt group (bearing) | 415.2 kN | 600.8 kN | 0.69

Critical web bolt (resultant) | 106.3 kN | 135.9 kN | 0.78


Table 126


Action (kN, kNm) | Expression | ULS | SLS

Web axial Nw | N · Aw/ΣA | 64.49 | 42.99

Axial per flange Nf | N · Af/ΣA | 42.75 | 28.50

Web moment Mw | M · Iw/ΣI | 38.33 | 25.49

Flange moment Mf | M − Mw | 161.67 | 107.51

Flange couple | Mf/(h − tf), lever 440.7 mm | 366.86 | 243.96

Compression flange force Fc | couple + Nf | 409.61 | 272.46

Tension flange force Ft | couple − Nf | 324.10 | 215.46

Web group moment Mt | Mw + V · e, e = 70 + 85/2 = 112.5 mm | 55.20 | 36.74


Table 127


Component | Direction | Governing geometry | αb | k1 | Fb,Rd (kN) | FEd (kN)

Beam web, 8.5 mm | horizontal | e1 = 70 mm to butt face, p1 = 85; no free edge across | 1.00 | 2.50 | 139.4 | 107.5

Beam web, 8.5 mm | vertical | no free edge (unnotched), p1 = 120; e2 = 70 | 1.00 | 2.50 | 139.4 | 59.3

Each web cover plate, 10 mm | horizontal | e1 = 50 to plate end, e2 = 50 | 0.758 | 2.50 | 124.2 | 53.8

Each web cover plate, 10 mm | vertical | e1 = 50 to top/bottom edge, e2 = 50 | 0.758 | 2.50 | 124.2 | 29.6

Flange cover plate, 12 mm | longitudinal | e1 = 60, e2 = 30, p2 = 120 | 0.909 | 2.12 | 151.6 | 68.3

Beam flange, 12.7 mm | longitudinal | e1 = 60 to beam end, e2 = 34.95 | 0.909 | 2.50 | 189.3 | 68.3


Table 128


Component | Resistance (kN) | Action (kN) | U | Status

Unstiffened web in tension | 404.9 | 576.7 | 1.42 | Fails, so stiffeners are needed

Unstiffened flange in bending | 413.4 | 576.7 | 1.39 | Fails, so stiffeners are needed

Unstiffened web in compression | 330.3 | 576.7 | 1.75 | Fails, so stiffeners are needed

Beam flange and web in compression | 671.6 | 576.7 | 0.86 | OK

Column web panel shear | 774.3 | 576.7 | 0.74 | OK

Tension stiffeners (net section) | 618.8 | 576.7 | 0.93 | OK

Tension stiffener transfer to web | 685.9 | 576.7 | 0.84 | OK

Compression stiffener bearing | 762.4 | 576.7 | 0.76 | OK

Compression stiffener buckling | 1169 | 576.7 | 0.49 | OK


Table 129


Segment | a (mm) | θ | √(1 + 2cos²θ) | Fw,T,Rd (kN/mm) | Segment resistance (kN) | Share of 80 kN | U

Upper | 8.66 | 30° | 1.581 | 2.114 | 253.6 | 45.8 | 0.18

Lower | 5.00 | 60° | 1.225 | 1.575 | 189.0 | 34.2 | 0.18

Total | — | — | — | — | 442.7 | 80.0 | 0.18


Table 130


Part | Direction | Geometry | αb | k1 | Fb,Rd (kN) | FEd (kN)

Web plate, 12 mm | horizontal | e1 = 50 mm free edge, p2 = 80 | 0.758 | 2.5 | 170.9 | 32.3

Web plate, 12 mm | vertical | e1 = 60 mm top/bottom, e2 = 50 | 0.909 | 2.5 | 205.1 | 18.1

Beam web, 10.1 mm | horizontal | e1 = 50 mm loaded end | 0.758 | 2.5 | 143.8 | 32.3

Beam web, 10.1 mm | vertical | p1 = 80 (no free edge; the access hole is 236 mm from the top bolt), e2 = 50 | 0.962 | 2.5 | 182.7 | 18.1


Table 131


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | √[(Fv/Fb,ver)² + (Fh/Fb,hor)²]

Plate, 12 mm (bolts bear toward the 50 mm lower edge and the 50 mm free edge) | 148.7 | 144.8 | 0.34

Secondary web, 11.1 mm (vertical end distance ≥ 50 mm taken as 50 mm; free edge 50 mm) | 137.5 | 133.9 | 0.37


Table 132


Component | U

Bolt group shear | 0.53 (governs)

Bearing: plate / secondary web | 0.34 / 0.37

Plate gross, net, block | 0.18 / 0.17 / 0.23

Long plate (LTB / yield) | 0.14

Secondary web shear / shear–bending | 0.41 / 0.46

Supporting C-weld | 0.50


Table 133


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | Interaction

Plate, 15 mm | 185.9 | 217.2 | √[(57.1/185.9)² + (57.1/217.2)²] = 0.40

Secondary web, 11.9 mm (end distances ≥ 70 mm, edge 60 mm) | 147.5 | 172.3 | 0.51


Table 134


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | √[(33.3/Fb,ver)² + (54.2/Fb,hor)²]

Plate, 12 mm | 148.7 | 144.8 | 0.44

Secondary web, 9.1 mm (end distances ≥ 50 mm, edge 50 mm) | 112.8 | 109.8 | 0.58


Table 135


Component | U | Status

Diagonal flange welds (worst flange) | 0.90 | OK, governs the welds

Diagonal web welds | 0.35 | OK

Chord web, transverse force (1-5 §6) | 0.62 | OK unstiffened

Chord web, local compression (1-8 6.2.6.2) | 1.01 | Not adequate unstiffened

Paired stiffeners, bearing / buckling | 0.34 / 0.33 | OK


Table 136


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | √[(50.0/Fb,ver)² + (53.6/Fb,hor)²]

Plate, 12 mm | 148.7 | 144.8 | 0.50

Secondary/haunch web, 6.7 mm (end distances ≥ 50 mm, edge 50 mm) | 83.0 | 80.9 | 0.90


Table 137


SWP rule (BS EN 1993-1-8 6.2.6.1) | Requirement | Provided | Result

(8) Grade | Same as column, S275 | S275 | OK

(9) Breadth | Reach the root-radius toes, d = 200.3 mm | bs = 200 mm (0.15 mm short each side) | OK, at the toes within tolerance

(11) Thickness | ts ≥ twc = 12.8 mm | 15 mm | OK

(13) Breadth limit | bs < 40εts = 554.6 mm | 200 mm | OK

(10) Length | Span the tension width of rows 1–3 (from (422 − 190)/2 = 116 mm above row 1) and the compression width (to 565.3 + 248/2 = 689.3 mm below row 1): ≈ 805 mm | 725 mm; position not specified | Not satisfied, ≈ 80 mm short in any position


Table 138


Row set | beff,t,wc (mm) | ω | Ft,wc,Rd (kN) | Unreinforced (kN)

1 | 233 | 0.882 | 1085.3 | 611.9

2 or 3 | 243 | 0.874 | 1121.0 | 626.1

1+2 | 332 | 0.796 | 1395.3 | 722.4

1+2+3 | 422 | 0.719 | 1601.9 | 781.6

2+3 | 323 | 0.804 | 1370.9 | 714.7


Table 139


Row | Individual limits (kN) | Group limits (kN) | Governing | Ftr,Rd (kN)

1 | CF 398; EP 377; CWT 1085.3 | — | EP | 377.0

2 | CF 398; EP 406; BW 675; CWT 1121.0 | 1+2: CF 697 − 377 = 320; CWT 1395.3 − 377 = 1018.3 | CF group 1+2 | 320.0

3 | CF 398; EP 406; BW 675; CWT 1121.0 | 2+3: CF 371, EP 492, BW 732, CWT 1050.9. 1+2+3: CF 988 − 697 = 291; CWT 1601.9 − 697 = 904.9 | CF group 1+2+3 | 291.0, reduced to 213.3


Table 140


Component | Resistance | Status

Column web panel shear with SWP | 910.3 kN | Governs

Column web compression with SWP | 1138.5 kN | Not governing

Beam flange and web in compression | 1254.1 kN | Not governing

Column web tension with SWP | ≥ 1085 kN per row | Not governing

Effective row forces 1 / 2 / 3 | 377 / 320 / 213.3 kN | EP / CF group / panel shear

Joint moment resistance Mj,Rd | 442 kNm | 0.68Mc,Rd

SWP welds | U ≤ 0.77 | Adequate

SWP length, 6.2.6.1(10) | 725 against ≈ 805 mm | Not satisfied


Table 141


Case | Member / topic | Governing check | Utilisation | Outcome

C052 | 150 × 150 × 5 SHS S355 column, simple construction | SN048b interaction | 0.79 | Adequate

C054 | 250 × 150 × 8 RHS S355 edge beam in torsion | Bending (torsion 0.03) | 0.26 | Adequate; ends must prevent twist (3.10 kNm each)

C057 | Braced multi-storey frame, sway sensitivity | αcr (storey 2) | αcr,min = 31.8 ≥ 10 | Not sensitive; first-order analysis is sufficient

C058 | 254 × 254 × 73 UKC S275, eccentric hung load | Elastic σx, top-flange tip | 0.976 | Adequate; 2.2° SLS twist to be accommodated

C059 | 533 × 210 × 101 UKB S275 crane beam | BS EN 1993-6 Annex A | 0.62 | Adequate; SLS horizontal 9.1 ≤ 12.5 mm

C061 | 300 × 100 × 46 PFC S275 lintel | BS EN 1993-6 Annex A | 0.41 | Adequate; control the leaf construction sequence

C062 | 300 × 100 × 8 RHS S355 lintel | Bending | 0.19 | Adequate

C063 | Cold-formed 120 × 120 × 6.3 SHS S460 tie + connection | SHS gross yielding | 0.97 | Adequate, provided the slots are closed

C064 | 200 × 120 × 8 RHS S690 top chord | Eq. (6.61) | 0.92 | Adequate

C065 | 356 × 368 × 177 UC S460M column | Minor-axis buckling | 0.985 | Adequate; 24.7 % lighter than the S355 option


Table 142


Case | Member / topic | Governing check | Utilisation / result | Outcome

C075 | Cold-formed lipped channel 150 × 47/41 × 16 × 1, bending | Effective section | Weff,y = 8133 mm³ (χd = 0.683) | Effective properties determined

C076 | Back-to-back C150 × 40 × 15 × 1.2 stud, compression | Minor-axis flexural buckling | 0.88 | Adequate (joists simply supported on the wall)

C078 | Back-to-back C350 × 96 × 32 × 3 portal column, N + M | Eq. (6.62), LTB + compression | 0.94 | Adequate

C085 | Truss diagonal, 2 angles S235, tension | Net section, β2 | 0.98 welded / 1.40 / 0.94 | 2L50 welded ✓; 2L50 bolted ✗; 2L60 bolted ✓ (not ductile)

C086 | HEB 340 S355 column | Minor-axis buckling | 0.81 | Adequate

C088 | IPE 450 S275 beam, 10 m | Lateral–torsional buckling | 0.80 | Adequate; LTB governs

C091 | CHS 159 × 4, 1.4401 column | Flexural buckling | 0.78 | Adequate

C094 | 1.4401 angle–gusset joint, 8 M16 bolts | Bolt bearing (end bolts) | NRd = 245 kN | Joint resistance 245 kN

C095 | 1.4462 plate girder, stiffened web | Shear buckling (with flanges) | 0.96 | Adequate

C096 | 1.4462 girder, new 110 kN load | Patch loading | 0.94 (interaction 1.04 ≤ 1.4) | Adequate without a stiffener


Table 143


Cases | Standards | Guidance

C039, C041, C124 | BS EN 1993-1-1, -1-5, -1-8 with UK National Annexes | SCI P358 (simple joints), SCI P398 (moment joints), SCI P363 (section tables, weld K factor)

C110 – C123 | SS EN 1993-1-1, -1-5, -1-8 with Singapore National Annexes; BC1:2012 for steel materials | Same SCI connection guidance, used as applicable connection guidance


Table 144


Factor | Value | Use

γM0 | 1.00 | Yielding of cross-sections, plates, stiffeners

γM1 | 1.00 | Member/plate buckling

γM2 (EN 1993-1-1) | 1.10 | Net-section fracture, block tearing (fracture term)

γM2 (EN 1993-1-8) | 1.25 | Bolts, welds, plates in bearing

γM3 | 1.25 | Slip resistance at ULS (Category C)

γM3,ser | 1.10 | Slip resistance at SLS (Category B)


Table 145


Grade | fy, t ≤ 16 mm | fy, 16 < t ≤ 40 mm | fu | ε = √(235/fy) | Weld βw (EN 1993-1-8 Table 4.1)

S275 | 275 N/mm² | 265 N/mm² | 410 N/mm² | 0.924 | 0.85

S355 | 355 N/mm² | 345 N/mm² | 470 N/mm² | 0.814 | 0.90


Table 146


Bolt | As | d0 (normal hole) | Fv,Rd per threaded plane = 0.6 fub As / γM2 | Fp,C = 0.7 fub As

M20 8.8 | 245 mm² | 22 mm | 94.1 kN | 137.2 kN

M24 8.8 | 353 mm² | 26 mm | 135.6 kN | —