[p1] Eurocode design-check answers — Batch 1 (C001–C017)

[p2] Batch 1 of 5 — cases C001, C005, C007, C009, C011, C012, C013, C014, C015, C017. The cases come from the two prompt files (ACC_24 and ACC_26) and are in case-number order. Each heading names the source file.

[p3] Common basis (unless a case states otherwise):

[p4] Codes: BS EN 1990, BS EN 1993-1-1, -1-5 and -1-8 (first-generation Eurocodes) with their UK National Annexes.

[p5] Material: fy and fu from BS EN 10025-2 / BS EN 10210-1, as the UK NA requires. E = 210 000 N/mm², G = 81 000 N/mm².

[p6] Partial factors (UK NA): γM0 = γM1 = 1.0 and γM2 = 1.1 for member net-section fracture (BS EN 1993-1-1). γM2 = 1.25 for bolts, welds and plates in bearing (BS EN 1993-1-8). γMu = 1.1 for tying.

[p7] Section properties: SCI P363 (Blue Book). The “tabulated route” values are read from the current Blue Book EC3/UK NA tables.

[p8] Each answer follows the numbering of the prompt’s Section 2 (“Required checks and scope”). ✓ means the check is satisfied; × means it is not.

[p10] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)

[p11] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).

[p12] 2.1 Section and material properties

[p13] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.

[p14] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).

[p16] Classification (EN 1993-1-1 Table 5.2):

[p17] Flange outstand:  mm, so  → Class 1.

[p18] Web in bending:  → Class 1.

[p19] The section is Class 1, so :

[p21] 2.2 Design bending moment

[p22] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:

[p24] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.

[p25] 2.3 Case 1 – load suspended from the bottom flange

[p26] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with

[p28] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:

[p30] Elastic critical moment (NCCI SN003, zg = 0):

[p36] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):

[p43] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.

[p44] 2.4 Case 2 – load applied at top-flange level

[p45] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so

[p52] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.

[p53] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.

[p54] Conclusions

[p55] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.

[p56] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.

[p57] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.

[p58] Bearing on the masonry, web bearing and shear are outside the stated scope.

[p60] C005 — Fully restrained simply supported beam, 533 × 210 × 92 UKB in S275 (ACC_26)

[p61] Adopted route. Actions are combined per BS EN 1990 with the UK NA (Expressions 6.10a and 6.10b; the less favourable is used). Cross-section resistance is checked per BS EN 1993-1-1:2005 + UK NA, 6.2. Shear buckling and the resistance to transverse forces follow BS EN 1993-1-5 (5.1 and Section 6). SLS deflection is checked against the stated L/360 limit. The tabulated route uses SCI P363 (Blue Book, S275) design data. The beam is fully laterally restrained, so LTB does not apply (EN 1993-1-1 6.3.2.1).

[p62] 2.1 Actions and design effects

[p63] Combination. q1 and Q2 are not independent, so they act together as a single leading variable action. They are not storage, so ψ0 = 0.7 (UK NA Table NA.A1.1). From UK NA Table NA.A1.2(B): γG = 1.35, ξ = 0.925 and γQ = 1.5, so ξγG = 0.925 × 1.35 ≈ 1.25.

[p64] Expression 6.10b governs: F1,d = 63.75 kN/m and F2,d = 125 kN at mid-span.

[p67] Shear at mid-span: V = F2,d/2 = 62.5 kN.

[p68] 2.2 Section and material properties; classification

[p69] 533 × 210 × 92 UKB (SCI P363): h = 533.1 mm, b = 209.3 mm, tw = 10.1 mm, tf = 15.6 mm, r = 12.7 mm, d = 476.5 mm, A = 117 cm², Iy = 55 200 cm⁴, Wpl,y = 2360 cm³.

[p70] S275 with tf = 15.6 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7, per the UK NA). E = 210 000 N/mm². γM0 = γM1 = 1.0 (UK NA to EN 1993-1-1 6.1(1)). ε = √(235/275) = 0.924.

[p71] Flange:  → Class 1.

[p72] Web (bending):  → Class 1.

[p73] The section is Class 1, so plastic resistances apply.

[p74] 2.3 Cross-sectional resistance

[p75] Shear-buckling applicability (EN 1993-1-1 6.2.6(6); EN 1993-1-5 5.1(2); η = 1.0 per the UK NA):

[p77] No shear-buckling check is required.

[p78] Shear (EN 1993-1-1 6.2.6(3)a, rolled I-section, load parallel to the web):

[p81] Bending (6.2.5, Eq. 6.13):

[p83] Shear–bending interaction (6.2.8(2)). At mid-span V = 62.5 kN, and at the supports (where M = 0) VEd = 269.7 kN. Both are below 0.5Vpl,Rd = 454 kN, so no reduction of Mc,Rd is required.

[p84] 2.4 Web resistance to transverse forces at the unstiffened end support

[p85] BS EN 1993-1-5 Section 6, with ss = 50 mm and c = 0. The force is applied through one flange next to an unstiffened end, which is loading type (c) of Figure 6.1. With no longitudinal stiffeners:

[p90] Effective loaded length, type (c) branch (6.5(3)):

[p94] The smaller value governs: ly = 150.3 mm. The limit le = ss + c = 50 mm controls le.

[p100] 2.5 Serviceability (vertical deflection under variable actions)

[p101] The permanent actions are applied before the brittle finishes, so only q1 = 30 kN/m and Q2 = 50 kN are considered (characteristic values):

[p104] 2.6 Tabulated resistance route (SCI P363 Blue Book, S275, 533 × 210 × 92 UKB)

[p105] Note on the table values: the Blue Book Vc,Rd uses the rounded A = 117 cm², which matches the calculation above. The web-bearing table’s “c = 0” row applies because c (= 0) < clim.

[p106] Conclusions

[p107] ULS design effects (Expression 6.10b governs): MEd = 539.8 kNm and VEd = 269.7 kN.

[p108] Utilisations: bending 0.83, shear 0.30 (no shear buckling, no shear–moment interaction), end-support web bearing/buckling 0.83 (type (c), le limited to ss + c = 50 mm, ly from Eq. 6.11).

[p109] SLS deflection: 8.5 mm against the L/360 limit of 18.1 mm.

[p110] The 533 × 210 × 92 UKB in S275 is adequate. The tabulated (Blue Book) route gives the same conclusion.

[p112] C007 — Beam with lateral restraint at the load points only, 457 × 191 × 82 UKB in S275 (ACC_26)

[p113] Adopted route. Actions per BS EN 1990 + UK NA (6.10a/6.10b). Cross-section checks per BS EN 1993-1-1 6.2 + UK NA. LTB per 6.3.2.3 (rolled-section method with the UK NA parameters) for the governing restrained segment, with C1 from NCCI SN003 and f from 6.3.2.3(2). Transverse-force applicability per BS EN 1993-1-5 Section 6. Tabulated check from SCI P363 (Blue Book, S275).

[p114] 2.1 Actions and design effects

[p115] ψ0 = 0.7 (not storage). Q1 and Q2 are not independent, so they act as one leading variable action. From the UK NA Table NA.A1.2(B): 6.10a uses 1.35Gk + 1.05Qk and 6.10b uses 1.25Gk + 1.5Qk.

[p116] 6.10b gives the larger moments and shears (the 0.3 kN/m higher self weight in 6.10a is far outweighed by the point loads). Simply supported, L = 9.0 m, B at 3.0 m, C at 6.0 m:

[p119] Shears: VA = 133.5 kN; V just left of B = 122.3 kN; just right of B = -17.7 kN; just left of C = -29.0 kN; just right of C = -99.0 kN; VD = −110.2 kN.

[p120] 2.2 Buckling segment, properties and classification

[p121] Lateral restraints at A, B, C and D give three 3.0 m segments.

[p122] AB carries 0 → 383.8 kNm (ψ ≈ 0, C1 ≈ 1.77).

[p123] CD carries 313.8 → 0 kNm (C1 ≈ 1.77).

[p124] BC carries 383.8 → 313.8 kNm, i.e. the largest moments over its whole length with the most nearly uniform diagram.

[p125] BC governs. Its end-moment ratio is ψ = MC/MB = 313.75/383.75 = 0.818. The self weight changes the BC moment diagram by less than 0.3 % and is ignored for C1. Interpolating NCCI SN003 (end moments, k = 1: C1 = 1.00 at ψ = 1 and 1.14 at ψ = 0.75) gives C1 = 1.00 + (1 − 0.818)/0.25 × 0.14 = 1.10. Lcr = 3000 mm (k = kw = 1.0, as specified).

[p126] 457 × 191 × 82 UKB (SCI P363): h = 460.0, b = 191.3, tw = 9.9, tf = 16.0, r = 10.2, d = 407.6 mm; A = 104 cm², Iy = 37 100 cm⁴, Iz = 1870 cm⁴, Wpl,y = 1830 cm³, It = 69.2 cm⁴, Iw = 0.922 dm⁶.

[p127] S275 with tf = 16.0 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0. ε = 0.924.

[p128] Classification (Table 5.2):

[p129] Flange: cf/tf = 80.5/16.0 = 5.03 ≤ 9ε = 8.32 → Class 1.

[p130] Web: cw/tw = 407.6/9.9 = 41.2 ≤ 72ε = 66.6 → Class 1.

[p131] The section is Class 1.

[p132] 2.3 Cross-sectional resistance

[p133] Shear buckling: hw/tw = 428/9.9 = 43.2 ≤ 72ε/η = 66.6 (η = 1.0, UK NA), so no shear-buckling check is required (EN 1993-1-1 6.2.6(6)).

[p134] Shear:

[p137] Bending (Eq. 6.13): Mc,Rd = 1830×10³ × 275 = 503.2 kNm ≥ MEd = 383.8 kNm (0.76) ✓.

[p138] Shear–bending interaction: at B, V = 122.3 kN < 0.5Vpl,Rd = 378 kN, so there is no reduction (6.2.8(2)).

[p139] 2.4 Member buckling resistance (segment BC)

[p141] with  kN,  mm² and  mm².

[p142] h/b = 2.40 > 2, so curve c (αLT = 0.49) applies, with λ̄LT,0 = 0.4 and β = 0.75 (UK NA to 6.3.2.3).

[p144] UK NA: kc = 1/√C1 = 0.953. For comparison, Table 6.6 gives 1/(1.33 − 0.33ψ) = 0.943.

[p147] Segments AB and CD (C1 = 1.77) give Mb,Rd ≈ 503 kNm, which is greater than their maximum moments, so they are not critical.

[p148] 2.5 Transverse-force applicability

[p149] The secondary beams are connected into the web of the primary beam. Their reactions at B and C pass into the web as shear through the bolted connection, not as a force bearing on a flange.

[p150] At A and D, flexible end plates welded to the web carry the reactions into the columns, again without flange bearing.

[p151] There is therefore no transverse force applied through a flange. The patch loading / web bearing check of BS EN 1993-1-5 Section 6 is not needed for this arrangement.

[p152] 2.6 Tabulated resistance route (SCI P363, S275, 457 × 191 × 82 UKB)

[p153] Vc,Rd = 756 kN ≥ 133.5 kN (0.18) ✓

[p154] Mc,y,Rd = 503 kNm ≥ 383.8 kNm (0.76) ✓

[p155] Mb,Rd at L = 3.0 m: 420 kNm (C1 = 1.00) and 445 kNm (C1 = 1.13). Interpolating to C1 = 1.10 gives Mb,Rd ≈ 440 kNm ≥ 383.8 kNm (0.87) ✓. Even the C1 = 1.0 value (420 kNm, 0.91) is adequate.

[p156] Conclusions

[p157] Governing segment: BC (Lcr = 3.0 m, ψ = 0.82, C1 = 1.10).

[p158] Mb,Rd = 440 kNm against MEd = 383.8 kNm (utilisation 0.87).

[p159] Cross-section: bending 0.76 and shear 0.18, with no shear buckling and no shear–bending interaction.

[p160] No web transverse-force check is needed for web-connected secondary beams and end-plate supports.

[p161] The 457 × 191 × 82 UKB in S275 is adequate. The Blue Book values confirm this.

[p163] C009 — Unrestrained 254 × 254 × 89 UKC beam with eccentric bottom-flange load: simplified bending + torsion method (ACC_26)

[p164] Adopted route. BS EN 1990 + UK NA for actions. BS EN 1993-1-1:2005 + UK NA for resistances. The torsion is treated by the prescribed simplified flange-force method:

[p165] St Venant stiffness is ignored, and the torque is carried entirely by lateral bending of the flanges (warping).

[p166] The flange bending is expressed as an equivalent minor-axis moment.

[p167] The member is then verified with the 6.3.3 interaction (Annex B factors) with NEd = 0.

[p168] The LTB slenderness uses the simplified expression λ̄LT = (1/√C1)·U·V·λ̄z·√βw (SCI P362, after NCCI SN002), with U and X from SCI P363.

[p169] 2.1 Actions and flange-force model

[p170] ULS (UK NA Table NA.A1.2(B)): 6.10b gives gd = 1.25 × 0.9 = 1.125 kN/m and Fd = 1.5 × 60 = 90 kN. 6.10a would give 1.215 kN/m and 63 kN, so 6.10b governs.

[p171] SLS (characteristic): Qk = 60 kN applied with e = 75 mm. The self weight acts through the web line and adds no torque.

[p172] Representation of the eccentric load. The load is replaced by:

[p173] a vertical force Fd through the web/shear centre, and

[p174] a torque TEd = Fd·e, carried as a couple of equal and opposite horizontal forces Fh at the two flange centroids, which are hs = h − tf = 260.3 − 17.3 = 243.0 mm apart.

[p177] 2.2 Design effects, buckling length and properties

[p180] Each flange acts as a beam spanning 4.0 m, simply supported laterally. The ends are fixed against torsion (the flanges are held laterally) but free to warp (no flange end moment).

[p182] Each flange provides about half of the minor-axis resistance (Wpl,f ≈ Wpl,z/2). The flange bending is therefore equivalent to a minor-axis moment on the whole section of

[p184] The associated flange (warping) shear is Fh/2 = 13.9 kN per flange, which is negligible compared with the flange shear resistance btf fy/√3 = 678 kN.

[p185] Buckling length. The member is unrestrained between supports. Its ends are restrained against lateral movement and twist and are free to rotate on plan and to warp, so k = kw = 1.0 and Lcr = L = 4.0 m. The load acts on the bottom flange, below the shear centre, so it is not destabilizing.

[p186] Properties: 254 × 254 × 89 UKC (SCI P363): h = 260.3, b = 256.3, tw = 10.3, tf = 17.3, r = 12.7, d = 200.3 mm; A = 113 cm², Iz = 4860 cm⁴, iz = 6.55 cm, Wpl,y = 1220 cm³, Wpl,z = 575 cm³, It = 102 cm⁴, Iw = 0.717 dm⁶, U = 0.850, X = 14.5.

[p187] S275 with tf = 17.3 mm > 16 mm, so fy = 265 N/mm² (BS EN 10025-2 Table 7, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0.

[p188] 2.3 Serviceability twist (simplified flange-bending model)

[p192] The flanges deflect laterally in opposite directions, which gives this rotation.

[p193] Assessment. SCI guidance (P385/P057) suggests limiting the serviceability twist to about 2°. The simplified model gives 2.3°, which is slightly above that limit. This model ignores the St Venant torsional stiffness, so it overestimates the twist. Compliance would need either the more refined torsional analysis (outside the scope of this task) or a change of detail, such as a smaller eccentricity or torsional restraint at mid-span. Deflection is not assessed here, as stated in the task.

[p194] 2.4 Classification and cross-sectional resistance

[p195] ε = √(235/265) = 0.942.

[p196] Flange: cf/tf = 110.3/17.3 = 6.38 ≤ 9ε = 8.48 → Class 1.

[p197] Web: cw/tw = 200.3/10.3 = 19.4 ≤ 72ε = 67.8 → Class 1.

[p198] The section is Class 1.

[p199] Shear buckling: hw/tw = 225.7/10.3 = 21.9 ≤ 72ε/η = 67.8 (η = 1.0), so it is not required.

[p200] Shear:

[p203] VEd < 0.5Vpl,Rd, so there is no moment reduction (6.2.8(2)).

[p204] Bending resistances:

[p205] My,Rd = Wpl,y fy/γM0 = 1220×10³ × 265 = 323.3 kNm.

[p206] Mz,Rd = Wpl,z fy/γM0 = 575×10³ × 265 = 152.4 kNm (equivalently 76.2 kNm per flange).

[p207] Cross-section interaction (NEd = 0). Linear summation, 6.2.1(7):

[p209] Eq. (6.41) with α = 2 and β = 5n = 0 → 1 gives 0.446.

[p210] 2.5 Lateral–torsional buckling (simplified slenderness)

[p211] C1 = 1.35 for a central point load (NCCI SN003). The load is not destabilizing. βw = 1.0 (Class 1). λ1 = π√(E/fy) = 88.4.

[p216] Rolled UKC with h/b ≤ 2: curve b, λ̄LT,0 = 0.4, β = 0.75 (6.3.2.3 + UK NA):

[p219] Check via Mcr (SN003): Mcr = 1419 kNm gives λ̄LT = 0.477 and again χLT,mod = 1.00.

[p220] 2.6 Combined bending and torsion – member interaction (6.3.3 with NEd = 0)

[p221] Equivalent uniform moment factors (Annex B, Table B.3). Both the major-axis moment and the lateral flange moment come mainly from a central point load with zero end moments (αh = 0), so

[p223] Interaction factors for a member susceptible to torsional deformation (Table B.2, Class 1, ny = nz = 0): kyy = Cmy = 0.90, kzz = Cmz = 0.90, kyz = 0.6kzz = 0.54, kzy = 1.0.

[p226] Conclusions

[p227] Flange-force model: TEd = 6.75 kNm, Fh,Ed = 27.8 kN, Mf,Ed = 27.8 kNm per flange (Mz,Ed = 55.6 kNm).

[p228] ULS: cross-section utilisation 0.65, shear 0.10, LTB Mb,Rd = Mc,Rd = 323 kNm, member interaction 0.61 (governing Eq. 6.62). The 254 × 254 × 89 UKC in S275 is adequate at ULS for combined bending and torsion.

[p229] SLS: the simplified twist of 2.3° slightly exceeds the suggested 2° limit. Because the simplified model is conservative (it ignores St Venant stiffness), refined analysis or a detail change would be needed to demonstrate SLS acceptability.

[p231] C011 — Pin-ended column, 356 × 368 × 129 UKC in S355 (ACC_26)

[p232] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p233] Classification per 5.5 (Table 5.2).

[p234] Cross-section compression per 6.2.4.

[p235] Flexural buckling per 6.3.1.1–6.3.1.3 (Tables 6.1 and 6.2).

[p236] Torsional buckling per 6.3.1.4, with Ncr,T from the classical expression (as used in SCI P363).

[p237] Tabulated check against SCI P363 (Blue Book) S355 data.

[p238] NEd = 3500 kN.

[p239] 2.1 Properties and classification

[p240] 356 × 368 × 129 UKC (SCI P363): h = 355.6, b = 368.6, tw = 10.4, tf = 17.5, r = 15.2, d = 290.2 mm; A = 164 cm², iy = 15.6 cm, iz = 9.43 cm, It = 153 cm⁴, Iw = 4.18 dm⁶.

[p241] S355 with tf = 17.5 mm (16 < t ≤ 40 mm), so fy = 345 N/mm² (BS EN 10025-2 Table 7, per the UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0 (UK NA). ε = √(235/345) = 0.825.

[p242] Classification in pure compression (Table 5.2):

[p243] Flange outstand: cf/tf = 163.9/17.5 = 9.37. Since 10ε = 8.25 < 9.37 ≤ 14ε = 11.55, the flange is Class 3.

[p244] Web: cw/tw = 290.2/10.4 = 27.9. Since 33ε = 27.2 < 27.9 ≤ 38ε = 31.4, the web is Class 2.

[p245] The cross-section is Class 3 (governed by the flange). Gross properties apply: Aeff = A, and Nc,Rd uses A fy.

[p246] 2.2 Cross-section compression (6.2.4, Eq. 6.10)

[p248] 2.3 Flexural buckling

[p249] Both ends are pinned about both axes, with no intermediate restraint, so Lcr,y = Lcr,z = 6000 mm (k = 1.0). λ1 = π√(E/fy) = 93.9ε = 77.51.

[p250] Buckling curves (Table 6.2, rolled I/H section with h/b = 0.96 ≤ 1.2 and tf ≤ 100 mm): y–y curve b (α = 0.34), z–z curve c (α = 0.49).

[p256] Minor-axis flexural buckling governs: NEd/Nb,z,Rd = 3500/3672 = 0.953 ≤ 1.0 ✓.

[p257] 2.4 Torsional buckling and torsional–flexural applicability (6.3.1.4)

[p258] The end connections are assumed to prevent twist at both ends, so the torsional buckling length is lT = 6.0 m. For a doubly symmetric section y0 = z0 = 0, so i0² = iy² + iz²:

[p260] where i0² = 156² + 94.3² = 33228 mm².

[p262] Using the z–z curve (curve c, as 6.3.1.4(1) permits): Φ = 0.885 and χT = 0.713.

[p264] Torsional buckling does not govern. Because the shear centre coincides with the centroid of this doubly symmetric section, torsional and flexural modes uncouple and torsional–flexural buckling is not applicable. The pure torsional mode is the only one to check.

[p265] 2.5 Tabulated resistance route (SCI P363, S355, 356 × 368 × 129 UKC, buckling length 6.0 m)

[p266] The governing tabulated value is 3670 kN ≥ 3500 kN (0.95) ✓.

[p267] Conclusions

[p268] The section is Class 3 in compression (flange-governed), so gross area is used.

[p269] Nc,Rd = 5658 kN and Nb,y,Rd = 5012 kN. Nb,z,Rd = 3672 kN governs; Nb,T,Rd = 4037 kN.

[p270] Torsional–flexural buckling is not relevant for this doubly symmetric section.

[p271] The 356 × 368 × 129 UKC in S355 is adequate for NEd = 3500 kN (utilisation 0.95, minor-axis flexural buckling). The Blue Book confirms this.

[p273] C012 — Column with a mid-height tie restraining minor-axis buckling, 305 × 305 × 97 UKC in S275 (ACC_26)

[p274] Adopted route. BS EN 1993-1-1:2005 + UK NA: classification (Table 5.2), cross-section compression (6.2.4), flexural buckling (6.3.1.1–6.3.1.3) with axis-specific buckling lengths, torsional buckling (6.3.1.4), and a tabulated check with SCI P363 (Blue Book) S275 data. NEd = 2850 kN.

[p275] 2.1 Properties and classification

[p276] 305 × 305 × 97 UKC (SCI P363): h = 307.9, b = 305.3, tw = 9.9, tf = 15.4, r = 15.2, d = 246.7 mm; A = 123 cm², iy = 13.4 cm, iz = 7.69 cm, It = 91.2 cm⁴, Iw = 1.56 dm⁶.

[p277] S275 with tf = 15.4 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². γM0 = γM1 = 1.0. ε = 0.924.

[p278] Classification in compression (Table 5.2):

[p279] Flange: cf/tf = 132.5/15.4 = 8.60. Since 9ε = 8.32 < 8.60 ≤ 10ε = 9.24, the flange is Class 2.

[p280] Web: cw/tw = 246.7/9.9 = 24.9 ≤ 33ε = 30.5, so the web is Class 1.

[p281] The section is Class 2, so the gross area is effective.

[p282] 2.2 Cross-section compression (Eq. 6.10)

[p284] 2.3 Restraints and flexural buckling

[p285] Restraint interpretation. The ends hold the column in position but do not restrain its direction, so they are pinned (k = 1.0). The mid-height tie restrains lateral movement for buckling about the z–z axis only and does not restrain direction:

[p286] Major axis (y–y): no intermediate restraint, so Lcr,y = 6000 mm.

[p287] Minor axis (z–z): restrained at mid-height, so Lcr,z = 3000 mm.

[p288] λ1 = π√(E/fy) = 86.81. From Table 6.2 (rolled, h/b = 1.01 ≤ 1.2, tf ≤ 100 mm): y–y curve b, z–z curve c.

[p291] where  and  (Eq. 6.49), with α = 0.34 (b) and 0.49 (c).

[p292] 2.4 Torsional buckling (6.3.1.4)

[p293] The tie also provides torsional restraint at mid-height, and the ends prevent twist, so the torsional buckling length is lT = 3000 mm. With i0² = iy² + iz² = 134² + 76.9² = 23870 mm² (doubly symmetric, y0 = z0 = 0):

[p296] Without the tie’s torsional restraint (lT = 6.0 m), Ncr,T would fall to 6857 kN. The restraint is therefore relevant, but torsional buckling still does not govern.

[p297] Torsional–flexural buckling. The section is doubly symmetric, so its shear centre coincides with its centroid. Flexural and torsional modes are uncoupled, and torsional–flexural buckling does not apply.

[p298] 2.5 Tabulated resistance route (SCI P363, S275, 305 × 305 × 97 UKC)

[p299] The governing tabulated value is 2950 kN ≥ 2850 kN (0.966) ✓.

[p300] Conclusions

[p301] The section is Class 2 in compression.

[p302] Governing resistance: minor-axis flexural buckling over the 3.0 m half-height, Nb,z,Rd = 2946 kN (utilisation 0.97).

[p303] Major-axis buckling over 6.0 m (Nb,y,Rd = 2967 kN) is almost as critical.

[p304] Torsional buckling (Nb,T,Rd = 2978 kN, lT = 3.0 m) is not critical, and torsional–flexural buckling does not apply.

[p305] The 305 × 305 × 97 UKC in S275 is adequate for NEd = 2850 kN.

[p307] C013 — 203 × 203 × 46 UKC in S275 under compression and biaxial bending (ACC_24)

[p308] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p309] Cross-section: 6.2.9.1 for Class 1 (Eq. 6.36, 6.38 and 6.41).

[p310] Member: 6.3.3, Eq. (6.61) and (6.62), with interaction factors by Method 2 (Annex B, Table B.2, member susceptible to torsional deformation). 6.3.3(5) allows Annex A or B and the UK NA does not restrict the choice.

[p311] Flexural buckling per 6.3.1. LTB per 6.3.2.3 (rolled sections, UK NA parameters), with C1 from NCCI SN003.

[p312] 2.1 Design actions

[p313] NEd = 590 kN, axial at both ends; constant along the member.

[p314] My,Ed = 30 kNm, varying linearly from 0 at one end to 30 kNm at the other (ψy = 0).

[p315] Mz,Ed = 1 kNm, varying linearly from 0 to 1 kNm (ψz = 0).

[p316] The accompanying shear (≈ My,Ed/L = 6 kN) is negligible.

[p317] Lcr,y = Lcr,z = 5000 mm. The member is laterally unrestrained over 5.0 m, so the LTB segment is 5.0 m with ψ = 0.

[p318] 2.2 Section and material properties

[p319] 203 × 203 × 46 UKC (SCI P363): h = 203.2, b = 203.6, tw = 7.2, tf = 11.0, r = 10.2, d = 160.8 mm; A = 58.7 cm², Iy = 4570 cm⁴, Iz = 1550 cm⁴, iy = 8.82 cm, iz = 5.13 cm, Wpl,y = 497 cm³, Wpl,z = 231 cm³, It = 22.2 cm⁴, Iw = 0.143 dm⁶.

[p320] S275 with tf = 11.0 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2, UK NA). E = 210 000 N/mm², G = 81 000 N/mm². ε = 0.924.

[p321] 2.3 Cross-section classification

[p322] Flange: cf/tf = 88.0/11.0 = 8.00 ≤ 9ε = 8.32 → Class 1.

[p323] Web: even under pure compression, cw/tw = 160.8/7.2 = 22.3 ≤ 33ε = 30.5 → Class 1.

[p324] The section is Class 1 for any combination of N and M, so plastic resistances apply.

[p325] 2.4 Partial factors

[p326] γM0 = 1.0 and γM1 = 1.0 (BS EN 1993-1-1 6.1(1) with the UK NA).

[p327] 2.5 Cross-section resistance (6.2.9.1)

[p331] NEd = 590 kN exceeds both 0.25Npl,Rd = 404 kN and 0.5hwtwfy = 179 kN, so 6.2.9.1(4) requires allowance for the axial force.

[p335] Biaxial criterion (6.41) for I/H sections: α = 2, β = 5n = 1.83 (≥ 1).

[p337] The conservative linear summation NEd/Npl,Rd + My,Ed/Mpl,y,Rd + Mz,Ed/Mpl,z,Rd = 0.601 also satisfies the check.

[p338] 2.6 Member stability (6.3.3, Method 2 – Annex B)

[p339] Flexural buckling (Table 6.2: rolled, h/b = 1.00 ≤ 1.2, tf ≤ 100 mm; y–y curve b, z–z curve c). λ1 = 86.81.

[p342] Lateral–torsional buckling. The moment is linear with ψ = 0, so C1 = 1.77 (NCCI SN003, k = kw = 1).

[p345] With curve b (h/b ≤ 2, UK NA), λ̄LT,0 = 0.4 and β = 0.75: ΦLT = 0.687 and χLT = 0.904.

[p347] Here kc = 0.752, which agrees with Table 6.6 at ψ = 0.

[p349] Equivalent uniform moment factors (Table B.3, linear diagrams with ψ = 0): Cmy = Cmz = CmLT = 0.6 + 0.4 × 0 = 0.6 (≥ 0.4).

[p350] Interaction factors (Table B.2, Class 1):

[p355] Verification:

[p360] Conclusions

[p361] The section is Class 1. The cross-section interaction (6.41) gives 0.094 (linear summation 0.60).

[p362] Member resistances: Nb,y,Rd = 1307 kN, Nb,z,Rd = 762 kN, Mb,Rd = 136.7 kNm (χLT,mod = 1.0 with C1 = 1.77).

[p363] Member interaction (Annex B): Eq. (6.61) = 0.622 and Eq. (6.62) = 0.964.

[p364] The 203 × 203 × 46 UKC in S275 is adequate. Minor-axis flexural buckling combined with bending (Eq. 6.62) governs, at about 96% utilisation.

[p366] C014 — Beam-column with mid-span lateral and torsional restraint, 457 × 191 × 67 UKB in S355 (ACC_24)

[p367] Adopted route. BS EN 1993-1-1:2005 + UK NA:

[p368] Classification under the actual combination of N and M (Table 5.2).

[p369] Cross-section checks: 6.2.6 shear, 6.2.9.2 Class 3 N + M.

[p370] Shear-buckling applicability per 6.2.6(6) / EN 1993-1-5 5.1.

[p371] Member check per 6.3.3 with Method 2 (Annex B, Tables B.1–B.3) for a member susceptible to torsional deformation. Flexural buckling per 6.3.1. LTB per 6.3.2.3 (UK NA), with C1 from NCCI SN003.

[p372] Section data from SCI P363.

[p373] 2.1 Design actions and internal forces

[p374] The ULS design values are given: Fd,1 = 92 kN at mid-span, Fd,2 = 1.8 kN/m over 6.0 m, and NEd = 1100 kN (constant compression). The beam is simply supported (pinned about both axes).

[p377] 2.2 Section properties and classification

[p378] 457 × 191 × 67 UKB (SCI P363): h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2, c = d = 407.6 mm; A = 85.5 cm², Iy = 29 400 cm⁴, Iz = 1450 cm⁴, iy = 18.5 cm, iz = 4.12 cm, Wel,y = 1300 cm³, Wpl,y = 1470 cm³, It = 37.1 cm⁴, Iw = 0.705 dm⁶.

[p379] S355 with tf = 12.7 mm ≤ 16 mm, so fy = 355 N/mm² (BS EN 10025-2, UK NA). ε = √(235/355) = 0.8136. E = 210 000 N/mm², G = 81 000 N/mm².

[p380] Flange: cf/tf = 80.5/12.7 = 6.34 ≤ 9ε = 7.32 → Class 1.

[p381] Web under the actual N + M at the critical section (B), with c/tw = 407.6/8.5 = 47.95:

[p382] Plastic (Class 1/2) check:

[p384] The Class 2 limit is 456ε/(13α − 1) = 32.8, which is less than 47.95. So the web is not Class 2.

[p385] Elastic (Class 3) check, with stresses at the web ends (±c/2 = ±203.8 mm):

[p390] → Web Class 3 (marginally).

[p391] The cross-section is therefore Class 3 for the stated combination. The elastic modulus Wel,y and the gross area A apply.

[p392] Interpretation note: under compression alone, the web would be Class 4 (c/tw = 48.0 > 42ε = 34.2). This is covered by a sensitivity check at the end.

[p393] 2.3 Partial factors

[p394] γM0 = 1.0 and γM1 = 1.0 (BS EN 1993-1-1 6.1(1), UK NA).

[p395] 2.4 Cross-section resistance

[p396] Shear-buckling applicability: hw/tw = 428.0/8.5 = 50.4 ≤ 72ε/η = 58.6 (η = 1.0, UK NA), so no shear-buckling check is needed.

[p397] Shear (6.2.6):

[p400] Bending + shear + axial (6.2.8 / 6.2.9.2). At B, V = 46.0 kN < 0.5Vpl,Rd = 420 kN, so shear does not reduce the resistance. For a Class 3 section (Eq. 6.42):

[p402] 2.5 Member stability (6.3.3, Method 2)

[p403] Restraint model:

[p404] Major axis: pinned ends, Lcr,y = 6000 mm.

[p405] Minor axis: the secondary beam at B restrains lateral movement, so Lcr,z = 3000 mm.

[p406] LTB: B is restrained laterally and torsionally, giving two 3.0 m segments (A–B and B–C). Each carries 0 → 146.1 kNm (ψ ≈ 0), so C1 = 1.77 (SN003, k = kw = 1). The load is applied through the secondary-beam connection at the restraint point, so it is not destabilizing.

[p407] NRk = A fy = 3035.2 kN. λ1 = 76.41. Table 6.2 (rolled I, h/b = 2.39 > 1.2, tf ≤ 40 mm): y–y curve a (0.21), z–z curve b (0.34).

[p410] LTB (Class 3, so Wy = Wel,y). With My,Rk = 461.5 kNm:

[p413] With curve c (h/b > 2, UK NA), λ̄LT,0 = 0.4 and β = 0.75: ΦLT = 0.664 and χLT = 0.903.

[p415] Equivalent uniform moment factors (Table B.3):

[p416] Cmy (y–y, between the supports, which brace the y-direction): the end moments are zero, so αh = 0. The concentrated load dominates (138 of 146 kNm), so Cmy = 0.90 + 0.10αh = 0.90.

[p417] CmLT (segment A–B): Mh = 146.1 kNm at B, ψMh = 0 at A. Ms at mid-segment = 75.1 kNm, so αs = Ms/Mh = 0.514 and CmLT = 0.2 + 0.8αs = 0.611 (≥ 0.4).

[p418] Mz,Ed = 0, so the minor-axis bending terms vanish.

[p419] Interaction factors (Class 3; Table B.1 for kyy, Table B.2 for kzy):

[p423] Verification:

[p426] Sensitivity – conservative treatment with a Class 4 web. Here the web is taken as Class 4 for the axial term, using the effective area under uniform compression (EN 1993-1-5 4.4: kσ = 4, λ̄p = 1.038, ρ = 0.759):

[p427] Aeff = 7716 mm², so NRk = 2739 kN.

[p428] The web is fully effective in bending (λ̄p = 0.425 < 0.673), so Weff,y = Wel,y.

[p429] The section is doubly symmetric, so eN = 0.

[p430] The cross-section ratio becomes 0.718. The member checks give (6.61) = 0.736 and (6.62) = 0.903. Both remain below 1.0.

[p431] Conclusions

[p432] The section is Class 3 under the actual N + M (web c/tw = 48.0 ≤ 48.2).

[p433] Shear-buckling check is not required. Shear utilisation is 0.06, and shear does not interact with bending.

[p434] Cross-section N + M utilisation: 0.68.

[p435] Member: Nb,y,Rd = 2872 kN, Nb,z,Rd = 1903 kN, Mb,Rd = 462 kNm. Eq. (6.62) governs at 0.87 (Eq. (6.61) = 0.70). The conservative Class 4 axial treatment gives 0.90.

[p436] The 457 × 191 × 67 UKB in S355 is adequate for NEd = 1100 kN combined with the mid-span point load and UDL. Minor-axis buckling combined with bending is the governing mechanism.

[p438] C015 — Column in simple construction between levels 1 and 2, 203 × 203 × 46 UKC in S275 (ACC_26)

[p439] Adopted route.

[p440] Nominal moments per UK practice for simple construction (SCI P362 / NCCI SN048b-EN-GB): beam reactions act 100 mm from the column face. The nominal moment at a level is shared between the column lengths above and below in proportion to their stiffness I/L; it may be shared equally only if the stiffness ratio does not exceed 1.5.

[p441] Member check by the simplified interaction criterion of NCCI SN048b (derived from BS EN 1993-1-1 6.3.3 / Annex B), after confirming its conditions.

[p442] Resistances per BS EN 1993-1-1 + UK NA. Tabulated check with SCI P363 (Blue Book), S275.

[p443] 2.1 Design forces and moments

[p444] Axial force in the lower storey (level 1–2):

[p446] The column self weight is not given and is neglected; it is of the order of 3 kN.

[p447] Eccentric joint moments at level 2 (reactions 100 mm from the face):

[p448] Beam 2 bears on the flange (major axis): ey = h/2 + 100 = 101.6 + 100 = 201.6 mm, so My = 147 × 0.2016 = 29.64 kNm.

[p449] Beams 1 and 3 bear on opposite faces of the web (minor axis): ez = tw/2 + 100 = 3.6 + 100 = 103.6 mm. Only the net out-of-balance moment acts: Mz = (37 − 28) × 0.1036 = 0.932 kNm.

[p450] Distribution. The section is the same above and below level 2:

[p452] The ratio exceeds 1.5, so the moments are shared in proportion to stiffness. The lower storey takes

[p454] These moments act at level 2 and fall to zero at the nominally pinned base: linear diagrams with ψy = ψz = 0.

[p455] 2.2 Properties, resistance factors and classification

[p456] 203 × 203 × 46 UKC (SCI P363): h = 203.2, b = 203.6, tw = 7.2, tf = 11.0, r = 10.2, d = 160.8 mm; A = 58.7 cm², iy = 8.82 cm, iz = 5.13 cm, Wpl,y = 497 cm³, Wpl,z = 231 cm³, Iz = 1550 cm⁴, It = 22.2 cm⁴, Iw = 0.143 dm⁶.

[p457] S275 with tf = 11.0 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2, UK NA). γM0 = γM1 = 1.0 (UK NA). ε = 0.924.

[p458] Classification:

[p459] Flange: cf/tf = 88.0/11.0 = 8.00 ≤ 9ε = 8.32 → Class 1.

[p460] Web: cw/tw = 22.3 ≤ 33ε = 30.5 even in pure compression → Class 1.

[p461] The section is Class 1 under the applied compression and bending.

[p462] 2.3 Simplified criterion applicability (NCCI SN048b)

[p463] The criterion is applicable:

[p465] 2.4 Member resistances (Lcr = 5.0 m about both axes)

[p466] NRk = A fy = 1614.2 kN, λ1 = 86.81. Table 6.2 (h/b ≤ 1.2): y–y curve b, z–z curve c.

[p469] Nmin,b,Rd = min(Nb,y,Rd, Nb,z,Rd) = 762.4 kN. The torsional buckling resistance (lT = 5 m, Ncr,T = 2866 kN) is Nb,T,Rd ≈ 1119 kN, so it does not govern.

[p470] Major-axis buckling resistance moment. The moment is linear with ψ = 0, so C1 = 1.77 (NCCI SN003) and kc = 1/√C1 = 0.752 (UK NA).

[p472] With curve b, λ̄LT,0 = 0.4 and β = 0.75: χLT = 0.904 and f = 0.883, so χLT,mod = min(1.024, 1.0) = 1.00.

[p474] For information, the conservative value with C1 = 1.0 is Mb,Rd = 109.0 kNm.

[p475] Minor-axis bending resistance:

[p477] 2.5 Member interaction (simplified criterion)

[p479] With the conservative C1 = 1.0 value of Mb,Rd the result is 0.883, also ≤ 1.0 ✓.

[p480] 2.6 Tabulated resistance route (SCI P363, S275, 203 × 203 × 46 UKC, L = 5.0 m)

[p481] Tabulated values: Nb,y,Rd = 1310 kN; Nb,z,Rd = 762 kN; Nb,T,Rd = 1120 kN; Mb,Rd = 137 kNm (C1 = 1.77) or 109 kNm (C1 = 1.0); Mc,z,Rd = 63.5 kNm. Axial ratio: NEd/Nb,y,Rd = 0.45 ≤ 0.83 ✓.

[p483] Using Mb,Rd = 109 kNm (C1 = 1.0) gives 0.883 ✓.

[p484] Conclusions

[p485] Lower-storey actions: NEd = 589 kN, My,Ed = 11.11 kNm, Mz,Ed = 0.350 kNm (stiffness ratio 1.67 > 1.5, so a 0.375 share goes to the lower length).

[p486] The SN048b simplified criterion is applicable (Class 1, ψ = 0, NEd/Nb,y,Rd = 0.45 ≤ 0.83).

[p487] Interaction: 0.86 by calculation and 0.86 from tables.

[p488] The 203 × 203 × 46 UKC in S275 is adequate between levels 1 and 2. Minor-axis flexural buckling dominates the utilisation.

[p490] C017 — Partial-depth end plate (beam to column web): tying resistance (ACC_26)

[p491] Adopted route. SCI P358 (Joints in steel construction: simple joints to Eurocode 3) structural-integrity (tying) checks:

[p492] End plate in bending and bolts in tension by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3).

[p493] Beam web in tension.

[p494] Full-strength weld requirement, using the directional method of BS EN 1993-1-8 4.5.3.2.

[p495] Column web in bending, by the yield-line expression used in P358.

[p496] For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). For the full-strength weld criterion the normal ULS factors apply (γM0 = 1.0, γM2 = 1.25).

[p497] 2.1 Resistance table

[p498] The P358 resistance tables for partial-depth end plates give, for the standard detail (S275 beam, M20 8.8 bolts at 90 mm cross-centres, 150 × 10 mm S275 plate, 6 mm welds; four rows for a 406 × 178 × 74 UKB), the beam-side tying resistance. This is the lesser of:

[p499] the end plate/bolt T-stub resistance (Modes 1, 2 and 3), and

[p500] the tensile resistance of the beam web over the plate depth.

[p501] Two points about the table’s scope:

[p502] It assumes full-strength web welds. The weld requirement must be confirmed separately (2.4).

[p503] It does not cover the supporting member. The column web (2.5) must be checked separately.

[p504] The printed figure is not reproduced here. The same beam-side quantity is evaluated explicitly in 2.2–2.3 under the stated no-washer assumption, giving min(380, 1027) = 380 kN.

[p505] Geometry and materials:

[p506] End plate: 150 × 10 mm S275 (fy = 275, fu = 410 N/mm²), depth hp = 40 + 3 × 70 + 40 = 290 mm, top edge 50 mm below the top of the beam.

[p507] Bolts: 4 rows × 2 = 8 × M20 8.8 (fub = 800 N/mm², As = 245 mm², d0 = 22 mm), p1 = 70 mm, e1 = 40 mm, p3 = 90 mm.

[p508] Beam: 406 × 178 × 74 UKB S275, tw = 9.5 mm, fu = 410 N/mm².

[p509] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm, fu = 410 N/mm².

[p510] Tying force FEd = 175 kN.

[p511] 2.2 End plate and bolts – tying resistance (T-stub)

[p512] T-stub geometry (BS EN 1993-1-8 Figure 6.2; s = 6 mm weld leg):

[p516] No washers are assumed, so dw is the M20 nut/head width across points (32.95 mm) and ew = dw/4 = 8.24 mm.

[p517] Effective length (bolt group, patterns of BS EN 1993-1-8 Table 6.6 for the end rows, e1 = 40 mm, and the inner rows):

[p518] Non-circular: Σleff,nc = 2 × min(2m + 0.625e + 0.5p; e1 + 0.5p) + 2p = 2 × min(124.7; 75) + 2 × 70 = 290 mm (= hp).

[p519] Circular: Σleff,cp = 2 × min(πm + p; 2e1 + p) + 2 × 2p = 2 × min(181.4; 150) + 280 = 580 mm.

[p520] This gives Σleff,1 = min(Σcp, Σnc) = 290 mm and Σleff,2 = Σnc = 290 mm.

[p523] Punching shear of the 10 mm plate, with dm = (32.95 + 30)/2 = 31.5 mm: Bp,Rd,u = 0.6π dm tp fu/γMu = 221 kN > Ft,Rd,u, so bolt tension controls Mode 3.

[p524] Failure modes (BS EN 1993-1-8 Table 6.2, with fu and γMu as in P358):

[p529] 2.3 Supported beam web in tension

[p531] 2.4 Web welds – full-strength criterion

[p532] The weld pair carries the web force transversely. With the directional method (BS EN 1993-1-8 4.5.3.2, Eq. 4.1), a transverse fillet weld with σ⊥ = τ⊥ = F/(a√2) has resistance per unit length F = a fu/(√2 βw γM2). For S275, βw = 0.85 (Table 4.1). With a = s/√2 = 4.24 mm:

[p535] Full strength requires Fw,Rd ≥ tw fy/γM0, i.e. a ≥ 0.504tw = 4.79 mm (leg ≥ 6.8 mm). The 6 mm fillets (a = 4.24 mm) give 0.89 of the web resistance, so they are not full strength.

[p536] Their actual tying resistance over lw = hp − 2s = 278 mm is about 644 kN (γM2 = 1.25), well above 175 kN. The welds therefore resist the stated tying force, but they do not meet the full-strength recommendation of P358, which ensures failure occurs in the ductile plate/bolt components. To comply, 8 mm fillet welds (a = 5.7 mm ≥ 4.79 mm) should be specified.

[p537] 2.5 Supporting column web

[p538] The column web is loaded in bending through the bolt group. Yield-line resistance (P358 tying check for a supporting column web):

[p540] with:

[p546] Conclusions

[p547] The joint resists the 175 kN tying force. The governing component is end-plate bending (Mode 1, 380 kN, with the conservative no-washer value of ew). The beam-side resistance 380 kN is the quantity tabulated in P358.

[p548] The specified 6 mm web welds do not satisfy the full-strength criterion (they need a ≥ 4.8 mm). The detail should use 8 mm fillet welds for the tying design to rely on the ductile plate/bolt mechanism.


Table 1


Case | Lcr (mm) | Mcr (kNm) | λ̄LT | χLT,mod | Mb,Rd (kNm) | MEd/Mb,Rd | Result

1 – load suspended from bottom flange | 7613 | 120.7 | 1.281 | 0.555 | 109.8 | 0.88 | Adequate

2 – load at top-flange level (destabilizing) | 9013 | 97.8 | 1.423 | 0.469 | 92.9 | 1.04 | Not adequate


Table 2


 | 6.10a: 1.35Gk + 1.5ψ0Qk | 6.10b: 1.25Gk + 1.5Qk

UDL F1,d (kN/m) | 1.35×15 + 1.05×30 = 51.75 | 1.25×15 + 1.5×30 = 63.75

Point load F2,d (kN) | 1.35×40 + 1.05×50 = 106.5 | 1.25×40 + 1.5×50 = 125.0


Table 3


Check | Tabulated resistance | Design effect | Ratio

Bending, Mc,y,Rd | 649 kNm | 539.8 kNm | 0.83 ✓

Shear, Vc,Rd | 909 kN | 269.7 kN | 0.30 ✓

Unstiffened web, end bearing FRd (c = 0, ss = 50 mm) | 324 kN | 269.7 kN | 0.83 ✓


Table 4


Design load | 6.10a | 6.10b (governs)

Self weight F1,d (kN/m) | 4.05 | 3.75

F2,d at B (kN) | 117 | 140

F3,d at C (kN) | 58.5 | 70


Table 5


Resistance | Blue Book | Calculated

Nc,Rd (Npl,Rd) | 5660 kN | 5658 kN

Nb,y,Rd | 5010 kN | 5012 kN

Nb,z,Rd | 3670 kN | 3672 kN

Nb,T,Rd | 4040 kN | 4037 kN


Table 6


Resistance | Buckling length | Blue Book | Calculated

Nc,Rd | – | 3380 kN | 3382 kN

Nb,y,Rd | 6.0 m | 2970 kN | 2967 kN

Nb,z,Rd | 3.0 m | 2950 kN | 2946 kN

Nb,T,Rd | 3.0 m | 2980 kN | 2978 kN


Table 7


Condition | This column

Hot-rolled I/H section (or RHS) | UKC ✓

Class 1, 2 or 3 under compression | Class 1 ✓

Linear bending-moment diagrams about both axes | Nominal end moments only, ψ = 0 ✓

Laterally restrained in y and z at each floor, unrestrained between | As specified ✓

Minor axis: kzz ≤ 1.5 requires ψz ≤ 0.0625 (I/H, Class 1/2) | ψz = 0 ✓

Major axis with pinned base (ψy = 0): kyy ≤ 1.0 requires NEd/Nb,y,Rd ≤ 0.83 | 589/1307 = 0.451 ≤ 0.83 ✓


Table 8


Component (tying) | Resistance | FEd | Ratio

End plate + bolts (T-stub, Mode 1 governs) | 380 kN | 175 kN | 0.46

Beam web in tension | 1027 kN | 175 kN | 0.17

Column web (yield lines) | 445 kN | 175 kN | 0.39

Web welds (6 mm) | ≈ 644 kN | 175 kN | adequate, but not full strength