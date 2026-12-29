[p1] Fifteen Steel Connection Verifications

[p2] English calculation report

[p3] This report assesses the fifteen fixed details against their stated actions and component scopes. The calculations retain the supplied dimensions and load models, identify the governing equations and reference clauses, and distinguish a numerical component pass from a conclusion that still depends on an unresolved detail.

[p4] C041 is not verified by the adopted welded-joint component model, and C112 fails its governing elastic first-yield check. C124 does not qualify for full supplementary-plate credit; a conservative resistance without that credit is established. Other scope and applicability limits are stated in the corresponding answers.

[p6] Units are N, mm and N/mm² in substitutions unless explicitly stated. Quoted section properties identify their particular standard table because nominal root radii can differ between product ranges. ULS means ultimate limit state and SLS means serviceability limit state. Each numbered answer follows its original Required Checks headings and sequence.

[p7] C039 Bolted beam cover plate splice

[p8] 2.1 Section data materials and factors

[p9] Adopt the first-generation BS EN 1993-1-1:2005 and BS EN 1993-1-8:2005 with their UK National Annexes, and the generic splice procedure in SCI P398 Section 4.3. Use the SCI P363 2015 section table, pages B4–B5, consistently: 457 × 191 × 67 UKB has h = 453.4, b = 189.9, tw = 8.5, tf = 12.7 and r = 10.2 mm; A = 8550 mm² and Iy = 294 × 10⁶ mm⁴. The nominal root radius differs from some later manufacturers’ tables; the present calculations use this one cited table throughout.

[p10] For S275 components no thicker than 16 mm, fy = 275 and fu = 410 N/mm² (BS EN 10025-2:2004 Table 7, selected by UK NA to BS EN 1993-1-1, NA.2.4). E = 210000 N/mm² (BS EN 1993-1-1, 3.2.6). Use γM0 = γM1 = 1.0 and γM2,section = 1.10 for member net fracture; for bolts, bearing and block tearing γM2,joint = 1.25, and γM3,ser = 1.10 for SLS slip (respective UK NAs, 6.1 and Table 2.1; SCI P398 Steps 2–5). Distinguish these two γM2 values.

[p11] For M20 class 8.8 bolts, As = 245 mm², fub = 800 N/mm² and fyb = 640 N/mm² (BS EN 1993-1-8, Table 3.1; SCI P363 bolt tables). Hole diameter d0 = 22 mm and surface slip factor μ = 0.5 are specified; the latter is Class A in BS EN 1993-1-8 Table 3.7.

[p12] 2.2 Distribution of splice actions

[p13] Use the rectangular web model in SCI P398 Section 4.3 Step 1: Aw = tw(h − 2tf) = 8.5(453.4 − 25.4) = 3638 mm²; Iw = 8.5(428)³/12 = 55.5353 × 10⁶ mm⁴. The complementary area and inertia, including root contributions, are assigned to the flange system. Thus Aw/A = 0.425497 and Iw/Iy = 0.188896. This maintains total force and moment equilibrium without discarding the web moment.

[p14] Ff,M = (1 − Iw/Iy)M/(h − tf); Ff,N = (1 − Aw/A)N/2; Ft = Ff,M − Ff,N; Fc = Ff,M + Ff,N. N is positive in compression. Nw = NAw/A, Mw = MIw/Iy, and the web carries V (SCI P398 Step 1).

[p15] At ULS, Ff,M = 0.811104(200000)/440.7 = 368.098 kN; Ff,N = 0.574503(150)/2 = 43.088 kN. Hence Ft = 325.011 kN, Fc = 411.186 kN, Nw = 63.825 kN compression, Mw = 37.779 kNm and Vw = 150 kN.

[p16] At SLS, Ff,M = 244.785 kN and Ff,N = 28.725 kN. Hence Ft,ser = 216.060 kN, Fc,ser = 273.510 kN, Nw,ser = 42.550 kN compression, Mw,ser = 25.123 kNm and Vw,ser = 100 kN. Each web plate carries one half of the web actions.

[p17] 2.3 Bolt strengths and selected arrangement

[p18] Fv,Rd = αv fub As/γM2 = 0.6(800)(245)/1.25 = 94.08 kN per threaded shear plane (BS EN 1993-1-8 Table 3.4). This gives 94.08 kN for each flange bolt and 188.16 kN for each double-shear web bolt. There is no external bolt-axis tension in this in-plane splice model.

[p19] Fp,C = 0.7fubAs = 137.20 kN; Fs,Rd,ser = ks n μ Fp,C/γM3,ser = 1.0 n(0.5)(137.20)/1.10 = 62.364n kN (BS EN 1993-1-8, 3.9.1, Eqs 3.6b and 3.7, Table 3.6). The flange has n = 1 friction plane and the web n = 2; their SLS slip resistances are 62.364 and 124.727 kN per bolt respectively.

[p20] The most loaded flange bolt carries 411.186/6 = 68.531 kN at ULS and 273.510/6 = 45.585 kN at SLS. Utilizations are 68.531/94.08 = 0.728 and 45.585/62.364 = 0.731: both pass. The tension-flange bolt forces are smaller, 54.168 and 36.010 kN.

[p21] The minimum flange-plate transverse edge distance is (180 − 120)/2 = 30 mm. All end/edge distances exceed 1.2d0 = 26.4 mm; longitudinal pitches exceed 2.2d0 = 48.4 mm and transverse spacings exceed 2.4d0 = 52.8 mm (BS EN 1993-1-8 Table 3.3). The compression-plate pitches 80 and 120 mm are below 14t = 168 mm. Each flange transfer length is 160 mm < 15d = 300 mm, so no long-joint reduction applies (3.8).

[p22] For flange-plate bearing, αb = min[60/66, 80/66 − 0.25, 800/410, 1] = 0.9091 and k1 = min[2.8(30)/22 − 1.7, 1.4(120)/22 − 1.7, 2.5] = 2.1182. Fb,Rd = k1αbfudt/γM2 = 2.1182(0.9091)(410)(20)(12)/1.25 = 151.59 kN > 68.531 kN (Table 3.4). The beam flange has e2 = (189.9 − 120)/2 = 34.95 mm and t = 12.7 mm, giving k1 = 2.5 and Fb,Rd = 189.35 kN, also adequate.

[p23] The selected preloaded normal-hole arrangement is suitable for Category B: slip is checked at SLS and shear/bearing at ULS (BS EN 1993-1-8, 3.4.1 and Table 3.2). A Category B assessment does not establish slip resistance at ULS.

[p24] 2.4 Web bolt group actions at ULS and SLS

[p25] On either half, the bolt-line centroid is e = (70 + 155)/2 = 112.5 mm from the butt. Relative bolt coordinates are x = ±42.5 mm and y = −120, 0, +120 mm; J = Σ(x² + y²) = 6(42.5²) + 4(120²) = 68437.5 mm². Include Mgroup = Mw + Ve, taking the additive envelope required on one half of the splice (SCI P398 Step 1; elastic bolt-group equilibrium).

[p26] At ULS, Mgroup = 37.779 + 150(0.1125) = 54.654 kNm. The critical corner has |Fx| = Nw/6 + Mgroup(120)/J = 63.825/6 + 54654.104(120)/68437.5 = 106.469 kN; |Fy| = V/6 + Mgroup(42.5)/J = 25 + 54654.104(42.5)/68437.5 = 58.940 kN. Resultant Fv,Ed = √(106.469² + 58.940²) = 121.695 kN < 188.16 kN: utilization 0.647, pass. Each cover plate takes one half of these force components.

[p27] At SLS, Mgroup,ser = 25.123 + 100(0.1125) = 36.373 kNm; Fx,ser = 70.869 kN and Fy,ser = 39.255 kN. Fv,Ed,ser = √(70.869² + 39.255²) = 81.015 kN < 124.727 kN: utilization 0.650, pass against slip. Separate connected-part bearing is checked in 2.9.

[p28] 2.5 Flange plate tension and block tearing

[p29] Ag = 180(12) = 2160 mm²; Anet = (180 − 2 × 22)(12) = 1632 mm². Npl,Rd = Agfy/γM0 = 594.00 kN and Nu,Rd = 0.9Anetfu/γM2,section = 0.9(1632)(410)/1.10 = 547.462 kN (BS EN 1993-1-1, 6.2.3, Eqs 6.6 and 6.7). Governing 547.462 kN > 325.011 kN; utilization 0.594, pass.

[p30] For the full two-line end block, the bolt-group length from the plate free end is 60 + 2(80) = 220 mm. Ant = (120 − 22)(12) = 1176 mm² and Anv = 2[220 − 2.5(22)](12) = 3960 mm². Veff,1,Rd = fuAnt/γM2,joint + fyAnv/(√3γM0) = 410(1176)/1.25 + 275(3960)/√3 = 1014.462 kN > 325.011 kN (BS EN 1993-1-8, 3.10.2, Eq 3.9).

[p31] Also check an eccentric outer strip containing one bolt line: Ant = (30 − 11)(12) = 228 mm² and Anv = [220 − 2.5(22)](12) = 1980 mm². Eq 3.10 gives Veff,2,Rd = 0.5(410)(228)/1.25 + 275(1980)/√3 = 351.759 kN > Ft/2 = 162.505 kN. Shorter one-row and two-row strips receive only their corresponding bolt forces and are less critical. These block paths pass. The beam-flange gross and net tension resistances are 663.23 and 621.574 kN respectively, also above Ft.

[p32] 2.6 Flange plate compression buckling

[p33] Nearest rows across the butt are at ±[280 − 60 − 2(80)] = ±60 mm; cross-joint spacing p1,j = 120 mm. p/t = 120/12 = 10 > 9ε = 9√(235/275) = 8.320, so local column buckling is checked (SCI P398 Step 4). Use the specified Lcr = 0.6(120) = 72 mm.

[p34] i = t/√12 = 3.464 mm; λ1 = π√(E/fy) = 86.814; λbar = Lcr/(iλ1) = 0.23941. For a solid strip use curve c, α = 0.49 (BS EN 1993-1-1 Tables 6.1 and 6.2; SCI P398 Step 4). Φ = 0.5[1 + 0.49(0.23941 − 0.2) + 0.23941²] = 0.53832; χ = 1/[Φ + √(Φ² − λbar²)] = 0.97995 (6.3.1.2, Eq 6.49).

[p35] Nb,Rd = χAgfy/γM1 = 0.97995(2160)(275) = 582.089 kN > Fc = 411.186 kN; utilization 0.706, pass. Filled bolt holes are not deducted for compression (BS EN 1993-1-1, 6.2.4).

[p36] 2.7 Web plates and beam web in shear

[p37] For each web plate, SCI P398 Step 5 uses Vg,Rd = fyht/(1.27√3γM0). Thus the two plates give 2(275)(340)(10)/(1.27√3) = 850.11 kN. Their net shear area is 2(340 − 3 × 22)(10) = 5480 mm²; Vnet,Rd = fuAv,net/(√3γM2,section) = 410(5480)/(√3 × 1.10) = 1179.27 kN. Governing shear resistance 850.11 kN > 150 kN: pass.

[p38] A conservative top block containing the two top bolts in one plate has Ant = (85 − 22)(10) = 630 mm² and Anv = 2(50 − 11)(10) = 780 mm². Eq 3.9 gives resistance 410(630)/1.25 + 275(780)/√3 = 330.48 kN. Its conservative vertical demand is no more than 2(58.940/2) = 58.940 kN. Larger two-row/three-row blocks have greater net shear paths and also pass; an outer single-line eccentric path gives 437.10 kN against at most 75 kN per plate (BS EN 1993-1-8, 3.10.2).

[p39] For the beam, Av = A − 2btf + (tw + 2r)tf = 8550 − 2(189.9)(12.7) + (8.5 + 20.4)(12.7) = 4093.57 mm² (BS EN 1993-1-1, 6.2.6(3)). Vpl,Rd = 4093.57(275)/√3 = 649.94 kN. Av,net = 4093.57 − 3(22)(8.5) = 3532.57 mm²; Vnet,Rd = 410(3532.57)/(√3 × 1.10) = 760.19 kN (SCI P398 Step 5). Governing 649.94 kN > 150 kN: pass.

[p40] The beam web is unnotched; beam-end block tearing is not the notched-beam mechanism (SCI P398 Step 5). The clear web slenderness 407.6/8.5 = 47.95 and plate slenderness 340/10 = 34 are below 72ε/1.2 = 55.46; no shear-buckling reduction is required even using η = 1.2 (BS EN 1993-1-1, 6.2.6(6), EN 1993-1-5 Section 5).

[p41] 2.8 Web plates under combined actions

[p42] For the two plates, Nwp,Rd = 2htfy = 1870.0 kN and Wwp = 2th²/6 = 385333 mm³. Since VEd = 150 kN < 0.5(850.11) = 425.06 kN, no high-shear reduction is needed; Mc,wp,Rd = Wwpfy = 105.967 kNm (BS EN 1993-1-1, 6.2.8–6.2.10; SCI P398 Step 5).

[p43] The combined criterion is Nwp,Ed/Nwp,Rd + Mwp,Ed/Mc,wp,Rd = 63.825/1870 + 54.654/105.967 = 0.550 < 1: pass. As a further conservative net-section screen, Inet = 210(340)³/12 − 10[3(22)³/12 + 22(2 × 120²)] = 52.7812 × 10⁶ mm⁴, Wnet = 310478 mm³. With τ = 1.5(150000)/5480 = 41.058 N/mm² and σmax = 63824.6/5480 + 54.6541 × 10⁶/310478 = 187.69 N/mm², √(σmax² + 3τ²) = 200.7 N/mm² < 275 N/mm² (elastic yield criterion, BS EN 1993-1-1, 6.2.1(5)).

[p44] 2.9 Separate bearing checks for the beam web and cover plates

[p45] Use the conservative resultant-bearing method expressly given in SCI P398 Section 4.3 Step 2, page 55: choose the smaller end/edge geometry for any direction and compare the resultant bolt force with that resistance. BS EN 1993-1-8 Table 3.4 gives Fb,Rd = k1αbfudt/γM2, αb = min[e1/(3d0), p1/(3d0) − 0.25, fub/fu, 1] and k1 = min[2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5] for an edge bolt.

[p46] The beam web has butt-face distance 70 mm and actual top/bottom distance 453.4/2 − 120 = 106.7 mm; its horizontal/vertical pitches are 85/120 mm. Conservatively use e1 = e2 = 70 mm and p1 = p2 = 85 mm. Then αb = min[70/66, 85/66 − 0.25, 800/410, 1] = 1 and k1 = 2.5. Fb,Rd,beam = 2.5(1)(410)(20)(8.5)/1.25 = 139.40 kN > 121.695 kN; utilization 0.873, pass. The 50 mm plate edges have not been substituted for beam-web edges.

[p47] Each web cover plate has free-end and top/bottom distances 50 mm. Taking both pitches conservatively as 85 mm gives αb = 50/66 = 0.757576 and k1 = 2.5. Fb,Rd,plate = 2.5(0.757576)(410)(20)(10)/1.25 = 124.242 kN > 121.695/2 = 60.848 kN; utilization 0.490, pass. Both covers together provide 248.485 kN.

[p48] Conclusion: the specified splice passes the assessed component checks and the Category B serviceability slip check using the stated SCI resultant-bearing method. This does not certify ULS slip resistance, joint rotational stiffness, fatigue, fire or the overall supporting structure.

[p49] C041 Welded beam to column local components

[p50] 2.1 Section data and resistance factors

[p51] Use first-generation BS EN 1993-1-8:2005 component rules with the UK National Annex, and SCI P398 Section 3.4 for welded joints and Section 2.5 Steps 6A–6B for stiffeners. SCI P363 2015, pages B4–B5, gives the beam 305 × 165 × 46 UKB: hb = 306.6, bb = 165.7, twb = 6.7, tfb = 11.8 and rb = 8.9 mm, A = 5870 mm² and Wpl,y = 720000 mm³. For the column 533 × 210 × 82 UKB: hc = 528.3, bc = 208.8, twc = 9.6, tfc = 13.2, rc = 12.7 and dc = 476.5 mm, A = 10500 mm².

[p52] For these S275 elements and the 10/15 mm stiffeners, use fy = 275 and fu = 410 N/mm² (BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1, NA.2.4). E = 210000 N/mm² and ε = √(235/275) = 0.92442 (BS EN 1993-1-1, 3.2.6 and Table 5.2). γM0 = γM1 = 1.0; weld γM2 = 1.25 (UK NAs, 6.1 and BS EN 1993-1-8 Table 2.1). A 10 mm equal-leg beam-flange weld has throat ab = 10/√2 = 7.071 mm for the local width calculation only.

[p53] 2.2 Beam flange forces

[p54] Adopt the SCI P398 Section 3.4 Step 1 flange-couple model, with all end moment represented by equal flange forces. The lever arm is z = hb − tfb = 306.6 − 11.8 = 294.8 mm (BS EN 1993-1-8 Figure 6.15(a)). Ft,Ed = Fc,Ed = MEd/z = 170000/294.8 = 576.662 kN. The web carries vertical shear VEd = 57 kN. Do not add this vertical beam shear directly to the horizontal panel-shear force.

[p55] This is the specified local component-method assessment; it is not an alternative elastic stress distribution in which web moment is separately retained.

[p56] 2.3 Unstiffened tension zone

[p57] For the beam-flange/unstiffened-column-flange load introduction, k = min[(tfc/tfb)(fy,c/fy,b), 1] = min[13.2/11.8, 1] = 1. The effective flange width is beff = min[twc + 2rc + 7ktfc, bb, bc] = min[9.6 + 25.4 + 92.4, 165.7, 208.8] = 127.4 mm (BS EN 1993-1-8, 4.10(2), Eq 4.6; 6.2.6.4.3, Eq 6.20). The ductility width criterion beff ≥ (fy,b/fu,b)bb requires 127.4 ≥ (275/410)(165.7) = 111.140 mm: satisfied.

[p58] Ft,fb,Rd = befftfbfy,b/γM0 = 127.4(11.8)(275) = 413.413 kN < 576.662 kN. Utilization 1.395: unstiffened flange load introduction fails.

[p59] For column web tension, beff,t,wc = tfb + 2√2ab + 5(tfc + rc) = 11.8 + 20 + 5(13.2 + 12.7) = 161.3 mm (BS EN 1993-1-8, 6.2.6.3, Eq 6.16).

[p60] Avc = A − 2bctfc + (twc + 2rc)tfc = 10500 − 2(208.8)(13.2) + (9.6 + 25.4)(13.2) = 5449.68 mm² (BS EN 1993-1-1, 6.2.6(3)). For a single-sided joint β = 1 (BS EN 1993-1-8 Table 5.4); ω = [1 + 1.3(befftwc/Avc)²]^−0.5 = [1 + 1.3(161.3 × 9.6/5449.68)²]^−0.5 = 0.951321 (Table 6.3).

[p61] Ft,wc,Rd = ωbefftwcfy,c/γM0 = 0.951321(161.3)(9.6)(275) = 405.103 kN < 576.662 kN (Eq 6.15). Utilization 1.423: unstiffened column-web tension fails.

[p62] 2.4 Unstiffened compression zone

[p63] The effective beam-flange compression resistance is the same 413.413 kN < 576.662 kN: fails (SCI P398 Section 3.4 Step 3; BS EN 1993-1-8, 4.10 and 6.2.6.4.3).

[p64] For column-web compression, beff,c,wc = 161.3 mm and ω = 0.951321. The specified absence of separately applied column longitudinal compression gives kwc = 1.0 (BS EN 1993-1-8, 6.2.6.2(2), Eq 6.14). dc = hc − 2(tfc + rc) = 476.5 mm; λp = 0.932√[beff dc fy/(Etwc²)] = 0.932√[161.3(476.5)(275)/(210000 × 9.6²)] = 0.97398. Since λp > 0.72, ρ = (λp − 0.2)/λp² = 0.815886 (Eqs 6.13a–c).

[p65] Fc,wc,Rd = min[ωkwcbefftwcfy/γM0, ωkwcρbefftwcfy/γM1] = min[405.103, 330.518] = 330.518 kN < 576.662 kN (Eq 6.9). Utilization 1.745: unstiffened web compression fails. The stated flange restraints address the column-sway mode in Figure 6.7; they do not remove the local buckling reduction ρ.

[p66] 2.5 Column web panel shear

[p67] Applicability: dc/twc = 476.5/9.6 = 49.635 < 69ε = 63.785 (BS EN 1993-1-8, 6.2.6.1(1)). Vwp,Rd = 0.9fy,cAvc/(√3γM0) = 0.9(275)(5449.68)/√3 = 778.728 kN (Eq 6.7).

[p68] Using β = 1, the local panel demand associated with the flange couple is Vwp,Ed = MEd/z = 576.662 kN. Vwp,Ed/Vwp,Rd = 0.740 < 1: the unstiffened panel passes. This is the conventional isolated-joint model with no beneficial subtraction of column shear. A global-frame panel-force assessment would additionally require the adjacent column actions (BS EN 1993-1-8, 5.3(3)). No stiffener enhancement to panel shear is needed here.

[p69] 2.6 Fixed tension stiffeners

[p70] The paired 90 × 15 mm plates are symmetric. Their net width at the 15 mm chamfer is bsn = 90 − 15 = 75 mm. SCI P398 Section 2.5 Step 6A recommends bsg ≥ 0.75(bc − twc)/2 = 0.75(208.8 − 9.6)/2 = 74.7 mm; the fixed 90 mm width satisfies this.

[p71] Conservatively put the complete flange force into the pair, rather than relying on a favourable split with the deficient unstiffened web. Each stiffener demand is Fs,Ed = 576.662/2 = 288.331 kN. The pair net yield resistance is 2bsntsfy/γM0 = 2(75)(15)(275) = 618.750 kN > 576.662 kN; utilization 0.932, pass (SCI P398 Step 6A and Section 3.4 Step 2).

[p72] Each plate’s longitudinal shear resistance is Vs,Rd = 0.9Lsts fy/(√3γM0) = 0.9(225)(15)(275)/√3 = 482.268 kN > 288.331 kN. Equivalently Ls ≥ Fs,Ed√3γM0/(0.9tsfy) = 134.520 mm, and 225 mm also exceeds 1.9bsn = 142.5 mm (SCI P398 Step 6A).

[p73] The two column-web transfer planes give Vweb,Rd = 2Lstwcfy/(√3γM0) = 2(225)(9.6)(275)/√3 = 685.892 kN > 576.662 kN. Required Ls ≥ 288331√3/(9.6 × 275) = 189.168 mm < 225 mm. The end-of-partial-stiffener web-tension check for opposite moments on both sides does not apply to this single-sided joint (SCI P398 Step 6A).

[p74] However, stiffening makes at most the full beam flange effective: bb tfb fy = 165.7(11.8)(275) = 537.697 kN < 576.662 kN. The plates themselves pass, but the flange-couple component model still cannot verify 170 kNm. Stiffener-to-flange and stiffener-to-web weld sizes/effective runs are not supplied; their numerical resistance is not established by the plate checks.

[p75] 2.7 Fixed compression stiffeners

[p76] Use the paired full-depth 80 × 10 mm plates and a cruciform effective column-web strip. The gross outstand ratio bsg/ts = 80/10 = 8 < 14ε = 12.942, so no outstand reduction is required (SCI P398 Section 2.5 Step 6B; BS EN 1993-1-1 Table 5.2). For buckling, As,eff = (30εtwc + ts)twc + 2bsgts = [30(0.92442)(9.6) + 10](9.6) + 1600 = 4251.826 mm².

[p77] Is = ts(2bsg + twc)³/12 = 10(169.6)³/12 = 4.06533 × 10⁶ mm⁴; i = √(Is/As,eff) = 30.921 mm. The assigned buckling length is the clear flange-face distance, Lcr = 528.3 − 2(13.2) = 501.9 mm. λbar = 501.9/[30.921π√(210000/275)] = 0.18697 < 0.2, hence χ = 1.0 and Nb,Rd = 4251.826(275) = 1169.252 kN > 576.662 kN (BS EN 1993-1-1, 6.3.1.2–6.3.1.3; SCI P398 Step 6B).

[p78] At the flange contact section, allow for the chamfers: As,contact = 2(80 − 15)(10) + beff,c,wc twc = 1300 + 161.3(9.6) = 2848.48 mm². Nc,Rd = 2848.48(275) = 783.332 kN > 576.662 kN: cross-section passes (SCI P398 Step 6B). This assumes the full-depth plates have the stated load path into the flanges. A bearing fit or force-transferring weld detail must be established; no such weld geometry is given. As in tension, the full beam-flange resistance remains only 537.697 kN within the adopted flange-couple model.

[p79] 2.8 Verification conclusion and scope

[p80] The unstiffened tension and compression zones fail; the unstiffened column web panel passes. The fixed tension-stiffener plates pass net tension and load-transfer shear, and the compression-stiffener effective section passes contact yielding and buckling. Nevertheless, the full beam-flange local resistance 537.697 kN is below 576.662 kN. Its corresponding flange-couple moment is 537.697(0.2948) = 158.513 kNm < 170 kNm. Thus the connection is not verified for the given moment by the adopted SCI welded-joint component model.

[p81] This verdict is confined to the requested local components. It does not equate the local flange-couple limit to the beam’s complete section moment resistance; it also does not verify unspecified stiffener welds, beam-web welds, fatigue, joint stiffness or overall column resistance.

[p82] C110 Tension rod and two weld arrangements

[p83] 2.1 Material and rod resistance

[p84] Use first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010 with their Singapore National Annexes. Adopt product-standard strengths: S275 has f_u=410 N/mm² for the applicable 3–100 mm range (EN 10025-2:2004, Table 7; NA to SS EN 1993-1-1, NA.2.4). The rod's f_y=275 N/mm² is explicitly assigned; it is not inferred from its 50 mm diameter. Use γ_M0=1.00 (Singapore NA to SS EN 1993-1-1, NA.2.15) and γ_M2=1.25 for welds (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1).

[p85] The rod sees the specified 200 kN; the factor of two applies only to weld design.

[p86] A_g=π d²/4=π(50)²/4=1963.50 mm²

[p87] N_pl,Rd=A_gf_y/γ_M0=1963.50(275)/1.00=539.96 kN.

[p88] The resistance equation is SS EN 1993-1-1, 6.2.3(2)(a), Eq. (6.6). Thus 200/539.96=0.370<1.00: the rod gross section passes. This is not a check of the locally slotted/net rod section.

[p89] 2.2 Option 1 flare groove welds

[p90] The flare-groove form is covered by SS EN 1993-1-8, 4.3.6 and Figure 4.2. Credit the assigned a=3R/8=3(25)/8=9.375 mm, rather than treating the sketch's 3R/4 dimension as an effective throat. GMAW penetration qualification is outside this assessment, as instructed. Two runs have specified effective length L=150 mm; no further end deduction is made (4.5.1(1)).

[p91] Use an elastic line-weld group, permitted by 4.9(1)–(2), with the action and eccentricity prescribed:

[p92] F_w,Ed=2(200)=400 kN

[p93] e=R=25 mm

[p94] M_Ed=Fe=400000(25)=10.00 kN m.

[p95] Direct action is parallel to the longitudinal weld axes. The moment gives a linearly varying transverse action, greatest at each run end. Root-concentrated throat areas are used (4.5.3.2(2)–(4)):

[p96] A_w=2aL=2812.50 mm²

[p97] I_w=2aL³/12=5.27344×10⁶ mm⁴

[p98] τ_∥=F/A_w=400000/2812.50=142.22 N/mm²

[p99] t_T=M(L/2)/I_w=10⁷(75)/(5.27344×10⁶)=142.22 N/mm².

[p100] At the prescribed 45° angle to the throat plane, σ_⊥=t_Tsin45°=100.57 N/mm² and τ_⊥=t_Tcos45°=100.57 N/mm² (directional components, 4.5.3.2). For S275, β_w=0.85 (Table 4.1). Both directional criteria are satisfied (SS EN 1993-1-8, 4.5.3.2(6), Eq. (4.1)):

[p101] √(σ_⊥²+3(τ_⊥²+τ_∥²)) =√(100.57²+3(100.57²+142.22²))=318.02 <(410)/(0.85(1.25))=385.88 N/mm²

[p102] |σ_⊥|=100.57<0.9(410)/1.25=295.20 N/mm².

[p103] Also L=150>max(30,6a)=56.25 mm (4.5.1(2)); L<150a=1406.25 mm, so the long-lap reduction is not triggered (4.11(3)). Option 1 passes the assigned throat and eccentric-action verification, with governing stress utilisation 318.02/385.88=0.824.

[p104] 2.3 Option 2 symmetric fillet welds

[p105] The four runs are symmetric, so no eccentric moment is introduced in the prescribed model. Their effective area is

[p106] A_w=4aL=4(5)(100)=2000 mm²

[p107] τ_∥=400000/2000=200.00 N/mm².

[p108] For longitudinal shear, the directional criterion reduces to τ_∥≤ f_u/(√(3)β_wγ_M2) (SS EN 1993-1-8, 4.5.3.2, Eq. (4.1)):

[p109] 200.00<(410)/(√(3)(0.85)(1.25))=222.79 N/mm²

[p110] F_w,Rd=2000(222.79)/1000=445.58 kN>400 kN.

[p111] The normal-stress criterion is inactive. The effective length 100>max(30,6a)=30 mm and the lap length 100<150a=750 mm meet 4.5.1(2) and 4.11(3). Option 2 passes, utilisation 400/445.58=0.898. The verdict covers the gross rod and specified welds only; slot-end effects and the slotted rod's net section are not established by these checks.

[p112] C111 Turnbuckle assembly plate bolt and support welds

[p113] 2.1 Connecting plate in tension

[p114] Adopt first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010. For the 15 mm S275 plate, use f_y=275, f_u=410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Member section factors are γ_M0=1.00, γ_M2=1.10 (same NA, NA.2.15); the connection factor is separately γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1).

[p115] The centred hole gives A_g=120(15)=1800 mm² and A_net=(120-26)(15)=1410 mm² (SS EN 1993-1-1, 6.2.2.2). Gross yielding and net fracture are checked under the 80 kN design tension (6.2.3(2), Eqs. (6.6)–(6.7)):

[p116] N_pl,Rd=1800(275)/1.00=495.00 kN

[p117] N_u,Rd=0.9(1410)(410)/1.10=472.99 kN.

[p118] Thus N_t,Rd=min(495.00,472.99)=472.99>80 kN, utilisation 0.169: the connecting plate passes gross and net tension.

[p119] 2.2 Bolt shear and plate bearing

[p120] Use a bearing-type bolt model (SS EN 1993-1-8, 3.4.1(1)(a)), one effective threaded shear plane as specified. Class 8.8 gives f_ub=800 N/mm² (Table 3.1), with α_v=0.60 for threads in shear (Table 3.4). The standard M24 coarse-thread stress area is A_s=353 mm² (SCI P207, standard bolt-property table); only its geometric stress area is used, not its older-code capacities.

[p121] F_v,Rd=(α_v f_ubA_s)/(γ_M2) =(0.60(800)(353))/(1.25)=135.55 kN>80 kN.

[p122] This is SS EN 1993-1-8, Table 3.4. Bolt shear utilisation is 0.590: pass.

[p123] For connecting-plate bearing, e₁=60 mm, e₂=120/2=60 mm, d₀=26 mm and d=24 mm. Table 3.4 gives

[p124] α_b=min((e₁)/(3d₀),(f_ub)/(f_u),1) =min(60/78,800/410,1)=0.76923

[p125] k₁=min(2.8e₂/d₀-1.7,2.5)=min(4.76154,2.5)=2.50

[p126] F_b,Rd=(k₁α_b f_udt)/(γ_M2) =(2.5(0.76923)(410)(24)(15))/(1.25)=227.08 kN.

[p127] One effective shear plane makes a single-lap model the appropriate conservative interpretation. Apply the additional one-bolt-row limit in 3.6.1(10), Eq. (3.2):

[p128] F_b,Rd≤(1.5f_udt)/(γ_M2) =(1.5(410)(24)(15))/(1.25)=177.12 kN>80 kN.

[p129] Connecting-plate bearing passes, utilisation 80/177.12=0.452. Required end/edge minima 1.2d₀=31.2 mm are below 60 mm (Table 3.3). The single-lap resistance presumes hardened washers under both head and nut for class 8.8, as required by 3.6.1(10)–(11); their specification must accompany this detail. The mating turnbuckle lug's bearing is outside the supplied plate check.

[p130] 2.3 Support attachment welds

[p131] Use the directional method, SS EN 1993-1-8, 4.5.3.2. The fusion-face angles 60° and 120° lie at the permitted boundaries (4.3.2.1(1)). For equal 10 mm legs, geometry of the largest inscribed triangle gives a=scos(θ/2) (4.5.2(1)):

[p132] a_U=10cos30°=8.6603 mm

[p133] a_L=10cos60°=5.0000 mm.

[p134] Both throats exceed 3 mm and each specified effective length of 120 mm exceeds max(30,6a) (4.5.2(2), 4.5.1). Matching S275 uses β_w=0.85 (Table 4.1), giving f_u/(β_wγ_M2)=410/(0.85×1.25)=385.88 N/mm² and 0.9f_u/γ_M2=295.20 N/mm².

[p135] For a transverse force making angle α with the throat plane, the throat resultant t has σ_⊥=tsinα, τ_⊥=tcosα, τ_∥=0. Therefore both Eq. (4.1) limits give

[p136] t_Rd=min{(385.88)/(√(sin²α+3cos²α)),(295.20)/(sinα)}

[p137] R_i=a_iL_it_Rd,i.

[p138] With the prescribed angles:

[p140] The prescribed resistance-proportional sharing is an admissible simplified distribution (4.9(2)):

[p141] R_U+R_L=442.67 kN>80 kN

[p142] F_U=80(253.63)/(442.67)=45.84 kN

[p143] F_L=34.16 kN.

[p144] Each segment consequently has utilisation 80/442.67=0.181. Both support weld segments pass the prescribed transverse-resistance model. The assessed plate, bolt and weld checks pass subject to the stated washer requirement; no proprietary turnbuckle, thread or overall supporting-member capacity is established.

[p145] C112 Stiffened extended fin plate

[p146] 2.1 Fin plate classification

[p147] Use first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010. Both local plates are S275 and no thicker than 16 mm: f_y=275, f_u=410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Adopt γ_M0=1.00 (same NA, NA.2.15), and weld γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1).

[p148] The relevant connection classification is short versus long: short when t_p/z_p≥0.15, otherwise long (SCI P358, §5.4, “Short and long fin plates”). It is distinct from cross-section Classes 1–4.

[p149] Before: 10/137.4=0.07278<0.15⇒long

[p150] after: 10/50=0.200>0.15⇒short.

[p151] Stiffening therefore removes the original long projection in the prescribed local model. No bolt-group or overall beam check is implied.

[p152] 2.2 Governing section geometry

[p153] Take x horizontally from the outside fin face towards the stiffener tip, and y vertically upwards from the bottom of the local fin leg. The stiffener projects 100 mm from the adjacent fin face; hence the overall width is 10+100=110 mm and height is 72.4+12=84.4 mm. A non-overlapping decomposition is:

[p155] Equivalently use a 110×12 top rectangle and a 10×72.4 clear lower leg; these give identical properties. From area and moment equilibrium,

[p156] A=2044 mm²

[p157] x̄=(844(5)+1200(60))/(2044)=37.2896 mm

[p158] ȳ=(844(42.2)+1200(78.4))/(2044)=63.4524 mm.

[p159] The following properties are derived by the parallel-axis theorem; they are geometric identities, not tabulated section values:

[p160] I_x=Σ[b_ih_i³/12+A_i(y_i-ȳ)²]=1.164731×10⁶ mm⁴

[p161] I_y=Σ[h_ib_i³/12+A_i(x_i-x̄)²]=2.505918×10⁶ mm⁴

[p162] I_xy=Σ A_i(x_i-x̄)(y_i-ȳ)=0.986539×10⁶ mm⁴.

[p163] Because I_xy≠0, the horizontal centroidal axis is not principal. Pure horizontal moment requires unsymmetrical bending unless a restraining moment is supplied.

[p164] 2.3 Elastic nominal moment check

[p165] The revised nominal moment is M_x=V_Edz_p=100000(50)=5.000×10⁶ N mm = 5.000 kN m. The required criterion is first elastic yield, max|σ|≤ f_y/γ_M0=275 N/mm² (SS EN 1993-1-1, 6.2.1(5), Eq. (6.1); 6.2.5 concerns principal-axis bending).

[p166] For the prescribed pure M_x, take no unspecified secondary moment M_y. Solving elastic stress equilibrium gives

[p167] σ(x,y)=(M_x{I_y(y-ȳ)-I_xy(x-x̄)})/(I_xI_y-I_xy²).

[p168] This is the linear elastic section solution consistent with SS EN 1993-1-1, 6.2.1 and equilibrium in SS EN 1993-1-8, 2.5. At the critical bottom corner (x,y)=(10,0), substitution gives σ=-339.47 N/mm². Evaluation of all polygon vertices gives extremes -339.47 and +229.46 N/mm². Thus

[p169] (339.47)/(275)=1.234>1.00

[p170] M_el,Rd=5.000(275)/(339.47)=4.050 kN m<5.000 kN m.

[p171] The local section fails the specified first-yield criterion for pure horizontal moment.

[p172] For comparison only, imposing horizontal curvature without its natural coupled bending would give W_el,x=I_x/max(ȳ,84.4-ȳ)=18355.97 mm³ and W_el,xf_y/γ_M0=5.048 kN m. That narrow apparent pass requires a secondary restraint moment |M_y|=M_xI_xy/I_x=4.235 kN m. No such restraint is prescribed, so the scalar comparison is not the governing verification.

[p173] 2.4 Supplementary ideal plastic resistance

[p174] Report an ideal fully plastic stress distribution σ=± f_y, preserving N=0 and M_y=0 (plastic equilibrium principles, SS EN 1993-1-8, 2.5; plastic stress integration underlying SS EN 1993-1-1, 6.2.5(2), Eq. (6.13)). No plastic redistribution is credited in the governing elastic check.

[p175] Area and first-moment balance for the polygon give the inclined plastic neutral line, with coordinates in mm:

[p176] y=62.142830+0.20978849x.

[p177] The areas on either side are A_+=A_-=1022.00 mm²; their first moments about the y-axis are both Q_x,+=Q_x,-=38110.00 mm³, ensuring zero resultant axial force and zero M_y. Their first moments about the x-axis are Q_y,+=79832.92095 and Q_y,-=49863.87905 mm³. Therefore

[p178] Z_pl,x^((M_y=0))=Q_y,+-Q_y,-=29969.04190 mm³

[p179] M_pl,ideal=(275(29969.04190))/(1.00)=8.241 kN m.

[p180] Although 8.241>5.000 kN m, this supplementary ideal plastic result does not remedy the first-yield failure and is not a demonstrated connection plastic resistance or rotation-capacity check.

[p181] 2.5 Weld resistance

[p182] Count only the accessible specified runs. Use the simplified resultant-force method (SS EN 1993-1-8, 4.5.3.3, Eqs. (4.2)–(4.4)); matching S275 gives β_w=0.85 (Table 4.1):

[p183] f_vw,d=(410)/(√(3)(0.85)(1.25))=222.79 N/mm²

[p184] q_Rd=5.6(222.79)=1247.62 N/mm.

[p185] For the 290 mm stiffener-to-fin run, retain the 100 kN direct shear and conservatively transfer the 5.000 kN m local nominal moment through that run. Elastic line-weld equilibrium (4.9(1)–(2)) gives

[p186] q_V=100000/290=344.83 N/mm

[p187] q_M=6(5.000×10⁶)/290²=356.72 N/mm

[p188] q_max=√(344.83²+356.72²)=496.14<1247.62 N/mm

[p189] (utilisation 0.398).

[p190] For the two primary attachment runs, use the prescribed projection arm of 100 mm, rather than the revised bolt-line arm:

[p191] M_prim=100000(100)=10.000 kN m

[p192] H=M_prim/446=22.422 kN

[p193] V_i=100/2=50.000 kN.

[p194] The moment is resisted by opposite H forces in the runs; each also carries half the shear. Hence

[p195] R_i=√(50.000²+22.422²)=54.797 kN

[p196] R_w,Rd=5.6(100)(222.79)/1000=124.762 kN.

[p197] Both primary runs pass, utilisation 54.797/124.762=0.439. Every effective length exceeds max(30,6a)=33.6 mm and a=5.6>3 mm (4.5.1–4.5.2). The specified welds pass the assessed actions, but the fixed detail does not pass the governing local elastic nominal-moment criterion. Bolt-group, overall beam and full connection stability/resistance remain outside this local assessment.

[p198] C114 Hybrid beam splice component verification

[p199] 2.1 Reference data and material basis

[p200] Use first-generation SS EN 1993-1-1:2010 (EC1), SS EN 1993-1-8:2010 (EC8) and their Singapore National Annexes. The original EN 1993-1-1:2005 text and EN 1993-1-8:2005 + corrigenda text provide the rules below. Material product values follow Singapore NA1, NA.2.4, with the 2019 amendment, and EN 10025-2:2004, Table 7: S355 f_y = 355 MPa for every assessed component here (t ≤ 16 mm), f_u = 470 MPa. Use γ_M0 = γ_M1 = 1.00, γ_M2,net = 1.10 (Singapore NA1 NA.2.15), and γ_M2,bolt/bearing = γ_M3,ULS = 1.25 (Singapore NA8 NA.2.3/Table NA.1).

[p201] The British Steel UB dimensions/property table gives UB 533 × 210 × 92: h = 533.1 mm, b = 209.3 mm, t_w = 10.1 mm, t_f = 15.6 mm, r = 12.7 mm, I_y = 55,227 cm⁴ = 552.270 × 10⁶ mm⁴. For M20 class 8.8, f_ub = 800 MPa, f_yb = 640 MPa (EC8 Table 3.1), A_s = 245 mm² (ISO 898-1 nominal stress-area table). The supplied d_0 = 22 mm, μ = 0.5 and one effective friction interface are retained. Bolt-hole distances exceed the EC8 Table 3.3 minimum end/edge distance 1.2d_0 = 26.4 mm and pitches exceed 2.2d_0 = 48.4 mm.

[p202] Interpret the web as one 12 mm cover plate, with two horizontal columns × five vertical bolt positions on each side. For the lower flange, the eight bolts per side are interpreted as four longitudinal stations × two transverse lines, consistent with a full-width 209.3 mm plate and 50 mm side distances; gauge = 209.3 − 2(50) = 109.3 mm and longitudinal pitch = 80 mm. The supplied description does not explicitly enumerate these flange stations; the net-section result below is contingent on this interpretation. No additional cover plate or friction interface is credited. No bolt axial tension is introduced merely because the lower flange carries longitudinal tension.

[p203] 2.2 Distribution of actions

[p204] Apply the stipulated elastic second-moment distribution, assigning the rectangular web between flange faces to the web and the residual section inertia (including root fillets) to the flanges. This partition is explicit; the root-fillets are not counted twice (EC8 2.5, equilibrium).

[p205] h_w = h − 2t_f = 533.1 − 2(15.6) = 501.9 mm.

[p206] I_web = t_w h_w³/12 = 10.1(501.9)³/12 = 106.412 × 10⁶ mm⁴.

[p207] M_web = M I_web/I_y = 100(106.412/552.270) = 19.268 kNm; M_flanges = 100 − 19.268 = 80.732 kNm.

[p208] Flange centroid spacing z_f = h − t_f = 517.5 mm. Lower flange tension and upper flange compression are equal: F_f = M_flanges/z_f = 80.732(1000)/517.5 = 156.004 kN. The web carries V = 100 kN and M_web = 19.268 kNm; no applied axial force exists.

[p209] For one web bolt group, the nearest and farthest columns are 110/2 = 55 mm and 55 + 80 = 135 mm from the splice plane, so group-centroid eccentricity e = 95 mm. Taking the adverse combination of direct web moment and shear eccentricity, M_g = 19.268 + 100(0.095) = 28.768 kNm. Relative bolt coordinates are x = ±40 mm and y = −160, −80, 0, 80, 160 mm. J_g = Σ(x² + y²) = 10(40²) + 2[160² + 80² + 0² + 80² + 160²] = 144,000 mm².

[p210] Elastic bolt actions: F_x,i = −M_g y_i/J_g, F_y,i = V/10 + M_g x_i/J_g. Thus |F_x|max = 28.768(10⁶)(160)/(144,000 × 1000) = 31.965 kN; |F_y|max = 100/10 + 28.768(10⁶)(40)/(144,000 × 1000) = 17.991 kN; F_max = √(31.965² + 17.991²) = 36.680 kN. Each lower-flange bolt transfers 156.004/8 = 19.500 kN in shear.

[p211] 2.3 Preloaded bolt slip resistance

[p212] Treat both bolted splice components as Category C, slip resistant at ULS (EC8 3.4.1/Table 3.2). Normal holes give k_s = 1.0 (EC8 Table 3.6). With no externally induced bolt axial tension, EC8 3.9.1, Eqs.3.6–3.7 gives:

[p213] F_p,C = 0.7f_ub A_s = 0.7(800)(245) = 137.200 kN;

[p214] F_s,Rd = k_s n μ F_p,C/γ_M3 = 1.0(1)(0.5)(137.200)/1.25 = 54.880 kN per bolt.

[p215] Web: 36.680 < 54.880 kN (utilization 0.668): PASS. Lower flange: 19.500 < 54.880 kN (utilization 0.355): PASS. The bolt count on the opposite side of the splice is not added to a single side's resistance.

[p216] EC8 3.9.3 requires the welds to be completed before final tightening where preloaded bolts and welds share load; the specified sequence satisfies this condition. As a conservative supplementary bolt-shear check, F_v,Rd = 0.6f_ub A_s/γ_M2 = 94.080 kN per threaded plane (EC8 Table 3.4), also above both demands. The 320 mm vertical group span, if treated as a long shear-transfer length, gives β_Lf = 1 − (320 − 300)/(200 × 20) = 0.995 and 93.610 kN, still above 36.680 kN (EC8 3.8).

[p217] 2.4 Bolt bearing in web splice components

[p218] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Resolve bearing along the vertical and horizontal directions; use the smallest coefficient for each direction with the largest component force. All applicable transverse end/edge/pitch expressions permit k_1 = 2.5 here.

[p219] For horizontal force, α_b = min[50/(3 × 22), 80/(3 × 22) − 0.25, 800/470, 1] = 0.75758, for both plate and beam web. For vertical force the cover plate governs with α_b = min[60/66, 80/66 − 0.25, 800/470, 1] = 0.90909. Beam-web first/last bolt distance to the overall-depth edge is 533.1/2 − 160 = 106.55 mm; taking the more conservative clear flat-web edge still leaves 78.25 mm, so pitch governs and α_b = 80/66 − 0.25 = 0.96212.

[p221] Even the conservative linear component envelope gives 31.965/170.909 + 17.991/205.091 = 0.275 < 1 for the cover and 31.965/143.848 + 17.991/182.688 = 0.321 < 1 for the web. This stronger-than-elliptical comparison is a sufficient engineering envelope, not a replacement Eurocode interaction equation. Both components PASS.

[p222] 2.5 Lower flange bearing and tension

[p223] For longitudinal bearing, α_b = min[50/66, 80/66 − 0.25, 800/470, 1] = 0.75758. Side distance 50 mm and gauge 109.3 mm give k_1 = min[2.8(50)/22 − 1.7, 1.4(109.3)/22 − 1.7, 2.5] = 2.5 (EC8 Table 3.4).

[p224] Beam flange: F_b,Rd = 2.5(0.75758)(470)(20)(15.6)/1250 = 222.182 kN/bolt. Cover plate: F_b,Rd = 2.5(0.75758)(470)(20)(16)/1250 = 227.879 kN/bolt. Both exceed 19.500 kN/bolt: PASS.

[p225] For the interpreted two-hole transverse section, EC1 6.2.2.2 gives A_net = (b − 2d_0)t. For Category C, specifically check N_net,Rd = A_net f_y/γ_M0 (EC8 3.4.1(1)(c)); also show gross yield and conventional net fracture (EC1 6.2.3, Eqs.6.6–6.7):

[p227] F_f,Ed = 156.004 kN < the smallest assessed resistance, 915.431 kN: PASS. Holes cannot simply be ignored at full flange yield because 991.620 < 1159.103 kN (EC1 6.2.5(4)); the explicit net-section checks above are therefore retained. These values depend on the stated two-line flange-layout interpretation.

[p228] 2.6 Web cover plate shear and moment

[p229] The cover is checked with h_p = 440 mm and t_p = 12 mm. EC1 6.2.6: A_v = 440(12) = 5280 mm²; V_pl,Rd = A_v f_y/(√3γ_M0) = 5280(355)/√3/1000 = 1082.185 kN > 100 kN. At one vertical bolt column, A_v,net = (440 − 5 × 22)(12) = 3960 mm²; V_net,Rd = 3960(470)/(√3 × 1.10)/1000 = 976.877 kN > 100 kN (generic SCI P358 §5.5 net-shear model).

[p230] At the splice plane, M_Ed = 19.268 kNm and W_el = th_p²/6 = 12(440)²/6 = 387,200 mm³; M_el,Rd = W_el f_y/γ_M0 = 137.456 kNm (EC1 6.2.5). To cover the perforated column conservatively, use the larger group moment 28.768 kNm on the net section. Subtract five 22 mm high rectangular hole strips from the in-plane second moment:

[p231] I_net = th_p³/12 − t Σ[d_0³/12 + d_0 y_i²] = 12(440)³/12 − 12Σ[22³/12 + 22y_i²] = 68.23476 × 10⁶ mm⁴, with y_i = −160, −80, 0, 80, 160 mm; W_net = I_net/(440/2) = 310,158 mm³.

[p232] σ_max = 28.768(10⁶)/310,158 = 92.753 MPa. Conservative peak shear based on the net area is τ = 1.5V/A_v,net = 1.5(100,000)/3960 = 37.879 MPa. EC1 6.2.1(5), Eq.6.1 elastic criterion gives √(σ² + 3τ²) = √(92.753² + 3 × 37.879²) = 113.612 MPa < f_y/γ_M0 = 355 MPa. Shear and moment PASS. Using rectangular hole strips removes more material than the circular holes.

[p233] 2.7 Beam web shear at the access hole

[p234] Subtract the stated 15 mm access hole once at the upper web root; do not invent an additional lower cutout. Conservatively exclude root-fillets: h_eff = 533.1 − 2(15.6) − 15 = 486.9 mm; A_v,access = 486.9(10.1) = 4917.69 mm².

[p235] EC1 6.2.6: V_pl,Rd = A_v,access f_y/(√3γ_M0) = 4917.69(355)/√3/1000 = 1007.927 kN > 100 kN: PASS. A further conservative envelope that also deducts all five bolt holes gives A_v,net = (486.9 − 5 × 22)(10.1) = 3806.69 mm² and V_net,Rd = 3806.69(470)/(√3 × 1.10)/1000 = 939.057 kN > 100 kN.

[p236] For shear-buckling screening use η = 1.0 as specified in the Singapore NA to SS EN 1993-1-5, NA.2.4. The original intact web ratio h_w/t_w = 501.9/10.1 = 49.693 < 72√(235/355)/1.0 = 58.580. Thus an additional shear-buckling calculation is not triggered (EC1 6.2.6(6); SS EN 1993-1-5, 5.1). The local shear conclusion does not rely on using a cutout to make the web less slender.

[p237] 2.8 Conclusion and task boundary

[p238] The prescribed elastic action split gives lower-flange tension 156.004 kN, web moment 19.268 kNm and web shear 100 kN. Both specified bolted groups PASS ULS slip; assessed bearing, lower-flange gross/net tension and web-cover shear/moment checks PASS. Local beam-web shear yielding and net-section resistance at the access hole PASS. The displayed lower-flange net areas use two transverse bolt lines. Even the deliberately extreme envelope deducting all eight holes on one transverse section gives (209.3 − 8 × 22)(15.6)(355) = 184.415 kN net-yield resistance in the thinner beam flange, above 156.004 kN; the tension verdict is therefore robust to the unresolved station count. This envelope does not validate an arbitrary noncompliant bolt spacing. The intact-web shear-buckling applicability screen is satisfied using the Singapore η = 1.0. The upper-flange weld and complete connection resistance/stiffness classification remain outside the numerical scope.

[p239] C115 Double fin plate beam connection

[p240] 2.1 Reference data and material basis

[p241] References used below: EC8 = first-generation SS EN 1993-1-8:2010, using the EN 1993-1-8:2005 + corrigenda text; EC1 = SS EN 1993-1-1:2010, using the EN 1993-1-1:2005 text; NA8 = Singapore NA to SS EN 1993-1-8:2010, NA.2.3/Table NA.1 (standard text reproduction); NA1 = Singapore NA to SS EN 1993-1-1, NA.2.4 and NA.2.15, with 2019 amendment; MAT = EN 10025-2:2004, Table 7; UB = British Steel, Universal beams, dimensions and properties; SCI = SCI P358, Section 5.5, generic design procedures only, pp. 115–124. No worked-example numerical solutions are used.

[p242] Use elastic bolt/weld-group equilibrium, EC8 bearing and block tearing, EC1 section resistance, and SCI generic component procedures. S355 product strengths are f_y = 355 MPa for t ≤ 16 mm and 345 MPa for 16 < t ≤ 40 mm; f_u = 470 MPa (MAT Table 7; NA1 NA.2.4). Use γ_M0 = γ_M1 = 1.00 and γ_M2,net = 1.10 for member/net-section fracture (NA1 NA.2.15); use γ_M2,bolt/bearing/weld = 1.25 (NA8 Table NA.1). Bolt class 8.8 gives f_ub = 800 MPa and f_yb = 640 MPa (EC8 Table 3.1); M20 coarse-thread tensile area A_s = 245 mm² (ISO 898-1 nominal stress-area table). Normal hole d_0 = 22 mm is specified. For S355 welds β_w = 0.9 (EC8 Table 4.1). ULS actions are used throughout; N, mm and MPa are the calculation units.

[p243] UB table: UB 610 × 229 × 113: h_b = 607.6, b_f = 228.2, t_w = 11.1, t_f = 17.3, r = 20.0 mm. The total 300 kN reaction is shared by two six-bolt assemblies: V = 300/2 = 150 kN per assembly. The upper plate end distance is 430 − 5(60) − 50 = 80 mm; use the smaller 50 mm end distance for bearing and block tearing. The lower 50 mm label is not altered. Minimum distances satisfy EC8 Table 3.3: end/edge ≥ 1.2d_0 = 26.4 mm and pitch 60 ≥ 2.2d_0 = 48.4 mm.

[p244] 2.2 Eccentric bolt group shear

[p245] Elastic equilibrium about the bolt centroid (EC8 2.5 and 3.12): M_g = Ve = 150(120)/1000 = 18.000 kNm; y = [-150.0, -90.0, -30.0, 30.0, 90.0, 150.0] mm and Σy² = 63000 mm². Each bolt has vertical force F_v = V/n = 150/6 = 25.000 kN and horizontal force F_h,i = M_g y_i/Σy². At the extreme bolt:

[p246] F_h,max = 18.000(10⁶)(150)/63000/1000 = 42.857 kN; F_Ed,max = √(25.000² + 42.857²) = 49.616 kN.

[p247] F_v,Rd = α_v f_ub A_s/γ_M2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (EC8 Table 3.4). L_j = 300 ≤ 15d = 300 mm, so no long-joint reduction (EC8 3.8). 49.616 < 94.080 kN: PASS.

[p248] 2.3 Directional bearing in the connected components

[p249] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Use independent vertical/horizontal resistances and the SCI Check 2 elliptical directional interaction √[(F_v/F_b,ver,Rd)² + (F_h/F_b,hor,Rd)²] ≤ 1. Conservatively combine the smallest directional coefficients anywhere in the group with both maximum bolt-force components.

[p250] Vertical: k_1 = min[2.8(50)/22 − 1.7, 2.5] = 2.5; α_b = min[50/(3 × 22), 60/(3 × 22) − 0.25, 800/470, 1] = 0.65909.

[p251] Horizontal: k_1 = min[2.8(50)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.11818; α_b = min[50/(3 × 22), 800/470, 1] = 0.75758. Terms involving a second bolt column do not apply. Thus:

[p253] The table includes the conservative single-lap/single-row cap F_b,Rd ≤ 1.5f_u d t/γ_M2 (EC8 3.6.1(10)), giving 11.28t kN per bolt; each listed value is the smaller of its displayed directional expression and this cap. Both components PASS. Hardened washers under head and nut are required where EC8 3.6.1(10)–(11) applies.

[p254] 2.4 Plate shear and block tearing

[p255] SCI §5.5 Check 3 uses the 1.27 nominal-moment allowance for gross shear. Net shear and eccentric block tearing use EC8 3.10.2, Eq. 3.10 and the SCI Check 3 area definitions:

[p256] A_v = ht = 430(12) = 5160 mm²; A_v,net = (h − nd_0)t = (430 − 6 × 22)(12) = 3576 mm².

[p257] V_Rd,g = A_v f_y/(1.27√3 γ_M0) = 5160(355)/(1.27√3 × 1.0)/1000 = 832.748 kN.

[p258] V_Rd,n = A_v,net f_u/(√3 γ_M2,net) = 3576(470)/(√3 × 1.10)/1000 = 882.149 kN.

[p259] For the free-edge block: A_nt = (e_2 − d_0/2)t = (50 − 11)(12) = 468 mm²; A_nv = [e_end + (n − 1)p − (n − 0.5)d_0]t = [50 + 5(60) − 5.5(22)](12) = 2748 mm². The smaller end distance governs either shear direction.

[p260] V_Rd,b = 0.5f_u A_nt/γ_M2,net + f_y A_nv/(√3 γ_M0) = [0.5(470)(468)/1.10 + 355(2748)/√3]/1000 = 663.210 kN.

[p261] V_Ed = 150 < min(832.748, 882.149, 663.210) = 663.210 kN: PASS. As a supplementary in-plane check, W_el = th²/6 = 12(430)²/6 mm³; M_el,Rd = W_el f_y/γ_M0 = 131.279 kNm > Ve = 18.000 kNm. Low shear applies since V_Ed < 0.5htf_y/√3 (EC1 6.2.8); no bending-strength reduction is needed.

[p262] 2.5 Long plate and secondary web checks

[p263] The plate is long: t/z = 12/120 = 0.100 < 0.15 (SCI §5.2). Its in-plane resistance is satisfactory: h = 430 > 2.73z = 327.6 mm, and 18.000 < 131.279 kNm (SCI Check 3). For the SCI restrained-supported-beam LTB model, generalize its S275 slenderness denominator π√(E/f_y) to S355: λ̄_LT = [2.8/(π√(210000/355))]√[120(430)/(1.5 × 12²)] = 0.5664. With curve d, α_LT = 0.76 (SCI Table 5.2/EC1 Table 6.4), Φ = 0.5[1 + 0.76(λ̄_LT − 0.2) + λ̄_LT²] = 0.7996, χ_LT = 1/[Φ + √(Φ² − λ̄_LT²)] = 0.7331.

[p264] V_Rd,LT = min[χ_LT W_el f_y/(0.6z γ_M1), W_el f_y/(z γ_M0)] = min[1336.675, 1093.992] = 1093.992 kN > 150 kN. This numerical PASS is CONDITIONAL: only the primary beam is explicitly laterally restrained. The supported secondary beam restraint required by SCI §5.2 and Check 3 has not been established; primary restraint alone does not demonstrate it.

[p265] For the local secondary web, conservatively apply the entire 300 kN to one SCI Check 4(iii), p.123 web mechanism, rather than assume additional load sharing between web mechanisms. The bolt span l = 5(60) = 300 mm; z = 120 mm; web edge e_2,b = 50 mm. V_BC,Ed = V l/h_b = 300(300)/607.6 = 148.124 kN; V_pl,BC,Rd = t_w l f_y/√3 = 11.1(300)(355)/√3/1000 = 682.515 kN. Since 148.124 < 0.5(682.515), use M_c,BC,Rd = t_w l²f_y/(6γ_M0) = 59.108 kNm. V_pl,AB,Rd = t_w e_2,b f_y/(√3γ_M0) = 113.752 kN.

[p266] V z = 300(0.120) = 36.000 kNm < M_c,BC,Rd + V_pl,AB,Rd l = 59.108 + 113.752(0.300) = 93.233 kNm: local web shear/bending interaction PASS. This is a local mechanism check; it does not verify overall secondary-member lateral stability.

[p267] 2.6 Supporting C shaped weld verification

[p268] Each of two equal groups carries V_w = 300/2 = 150.000 kN; M_w = V_w e_w = 150.000(175)/1000 = 26.250 kNm. The independently supplied e_w is retained. Use the credited line segments x = 0, 0 ≤ y ≤ 543, and 0 ≤ x ≤ 64.1 at y = 0,543; no removed corner length is restored. The supplied lengths are already effective.

[p269] Elastic line-group properties (EC8 4.9 and 2.5, integration of the supplied geometry): L_w = d − 2n + 2(b − n) = 543 − 2(0) + 2(64.1 − 0) = 671.200 mm; x̄ = (b² − n²)/L_w = (64.1² − 0²)/671.200 = 6.1216 mm; ȳ = d/2 = 271.5 mm.

[p270] I_x,line = (d − 2n)³/12 + 2(b − n)(d/2)² = 22791827.700 mm³. I_y,line = (d − 2n)x̄² + (2/3)[(b − x̄)³ − (n − x̄)³] = 150430.705 mm³. J_line = I_x,line + I_y,line = 22942258.405 mm³.

[p271] At a point (x,y), q_x = −M_w(y − ȳ)/J_line and q_y = V_w/L_w + M_w(x − x̄)/J_line. The largest resultant lies at a return tip (x,y) = (64.1,0) or its symmetric counterpart for reversed moment. Substitution gives q_x = 310.644 N/mm, q_y = 289.818 N/mm and q_max = √(q_x² + q_y²) = 424.846 N/mm. The convex quadratic resultant attains its maximum at a segment endpoint; all endpoints were compared.

[p272] Use the orientation-independent simplified method (EC8 4.5.3.3, Eqs.4.2–4.4): f_vw,d = f_u/(√3 β_w γ_M2) = 470/(√3 × 0.9 × 1.25) = 241.204 MPa. q_Rd = af_vw,d = 3.5(241.204) = 844.214 N/mm. 424.846 < 844.214 N/mm, or q_max/a = 121.385 < 241.204 MPa: PASS (utilization 0.503). Effective throat 3.5 ≥ 3 mm and each credited segment length exceeds max(30,6a) mm (EC8 4.5.1–4.5.2).

[p273] 2.7 Verification conclusion

[p274] Bolt shear, directional bearing, plate shear/block tearing, local secondary-web shear/bending, and the specified C-shaped weld groups PASS. The calculated long-plate resistance also exceeds demand, but its supported-secondary-beam restraint condition is unresolved; the given primary-beam restraint is insufficient evidence. Therefore unconditional verification of the long-plate detail cannot be issued from the supplied information. Overall member design and joint stiffness classification remain outside scope.

[p275] C116 Equal depth moment joint components

[p276] 2.1 Reference data and material basis

[p277] References used below: EC8 = first-generation SS EN 1993-1-8:2010, using the EN 1993-1-8:2005 + corrigenda text; EC1 = SS EN 1993-1-1:2010, using the EN 1993-1-1:2005 text; NA8 = Singapore NA to SS EN 1993-1-8:2010, NA.2.3/Table NA.1 (standard text reproduction); NA1 = Singapore NA to SS EN 1993-1-1, NA.2.4 and NA.2.15, with 2019 amendment; MAT = EN 10025-2:2004, Table 7; UB = British Steel, Universal beams, dimensions and properties; SCI = SCI P358, Section 5.5, generic design procedures only, pp. 115–124. No worked-example numerical solutions are used.

[p278] Use elastic bolt/weld-group equilibrium, EC8 bearing and block tearing, EC1 section resistance, and SCI generic component procedures. S355 product strengths are f_y = 355 MPa for t ≤ 16 mm and 345 MPa for 16 < t ≤ 40 mm; f_u = 470 MPa (MAT Table 7; NA1 NA.2.4). Use γ_M0 = γ_M1 = 1.00 and γ_M2,net = 1.10 for member/net-section fracture (NA1 NA.2.15); use γ_M2,bolt/bearing/weld = 1.25 (NA8 Table NA.1). Bolt class 8.8 gives f_ub = 800 MPa and f_yb = 640 MPa (EC8 Table 3.1); M20 coarse-thread tensile area A_s = 245 mm² (ISO 898-1 nominal stress-area table). Normal hole d_0 = 22 mm is specified. For S355 welds β_w = 0.9 (EC8 Table 4.1). ULS actions are used throughout; N, mm and MPa are the calculation units.

[p279] UB table: UB 610 × 229 × 125: h_b = 612.2, b_f = 229.0, t_w = 11.9, t_f = 19.6, r = 20.0 mm. Assess one side carrying V = 400 kN. The fin plate and bolts carry this full shear; the flange couple carries the end moment. The two supporting weld groups together carry 400 kN. Minimum distances satisfy EC8 Table 3.3: end/edge ≥ 1.2d_0 = 26.4 mm and pitch 60 ≥ 2.2d_0 = 48.4 mm.

[p280] 2.2 Eccentric bolt group shear

[p281] Elastic equilibrium about the bolt centroid (EC8 2.5 and 3.12): M_g = Ve = 400(80)/1000 = 32.000 kNm; y = [-180.0, -120.0, -60.0, 0.0, 60.0, 120.0, 180.0] mm and Σy² = 100800 mm². Each bolt has vertical force F_v = V/n = 400/7 = 57.143 kN and horizontal force F_h,i = M_g y_i/Σy². At the extreme bolt:

[p282] F_h,max = 32.000(10⁶)(180)/100800/1000 = 57.143 kN; F_Ed,max = √(57.143² + 57.143²) = 80.812 kN.

[p283] F_v,Rd = α_v f_ub A_s/γ_M2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (EC8 Table 3.4). The vertical force-transfer length L_j = 360 > 15d = 300 mm gives β_Lf = 1 − (360 − 300)/(200 × 20) = 0.985 (EC8 3.8, Eq. 3.5). Conservatively apply this to the resultant: reduced resistance = 0.985(94.080) = 92.669 kN. 80.812 < 92.669 kN: PASS.

[p284] 2.3 Directional bearing in the connected components

[p285] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Use independent vertical/horizontal resistances and the SCI Check 2 elliptical directional interaction √[(F_v/F_b,ver,Rd)² + (F_h/F_b,hor,Rd)²] ≤ 1. Conservatively combine the smallest directional coefficients anywhere in the group with both maximum bolt-force components.

[p286] Vertical: k_1 = min[2.8(60)/22 − 1.7, 2.5] = 2.5; α_b = min[70/(3 × 22), 60/(3 × 22) − 0.25, 800/470, 1] = 0.65909.

[p287] Horizontal: k_1 = min[2.8(70)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.11818; α_b = min[60/(3 × 22), 800/470, 1] = 0.90909. Terms involving a second bolt column do not apply. Thus:

[p289] The table includes the conservative single-lap/single-row cap F_b,Rd ≤ 1.5f_u d t/γ_M2 (EC8 3.6.1(10)), giving 11.28t kN per bolt; each listed value is the smaller of its displayed directional expression and this cap. Both components PASS. Hardened washers under head and nut are required where EC8 3.6.1(10)–(11) applies.

[p290] 2.4 Plate shear and block tearing

[p291] SCI §5.5 Check 3 uses the 1.27 nominal-moment allowance for gross shear. Net shear and eccentric block tearing use EC8 3.10.2, Eq. 3.10 and the SCI Check 3 area definitions:

[p292] A_v = ht = 500(15) = 7500 mm²; A_v,net = (h − nd_0)t = (500 − 7 × 22)(15) = 5190 mm².

[p293] V_Rd,g = A_v f_y/(1.27√3 γ_M0) = 7500(355)/(1.27√3 × 1.0)/1000 = 1210.390 kN.

[p294] V_Rd,n = A_v,net f_u/(√3 γ_M2,net) = 5190(470)/(√3 × 1.10)/1000 = 1280.300 kN.

[p295] For the free-edge block: A_nt = (e_2 − d_0/2)t = (60 − 11)(15) = 735 mm²; A_nv = [e_end + (n − 1)p − (n − 0.5)d_0]t = [70 + 6(60) − 6.5(22)](15) = 4305 mm². The smaller end distance governs either shear direction.

[p296] V_Rd,b = 0.5f_u A_nt/γ_M2,net + f_y A_nv/(√3 γ_M0) = [0.5(470)(735)/1.10 + 355(4305)/√3]/1000 = 1039.373 kN.

[p297] V_Ed = 400 < min(1210.390, 1280.300, 1039.373) = 1039.373 kN: PASS. As a supplementary in-plane check, W_el = th²/6 = 15(500)²/6 mm³; M_el,Rd = W_el f_y/γ_M0 = 221.875 kNm > Ve = 32.000 kNm. Low shear applies since V_Ed < 0.5htf_y/√3 (EC1 6.2.8); no bending-strength reduction is needed.

[p298] 2.5 Secondary web shear

[p299] Use a conservative rectangular web area excluding flanges and root-fillets (EC1 6.2.6; SCI Check 4). h_w = 612.2 − 2(19.6) = 573.0 mm. A_v = h_w t_w = 573.0(11.9) = 6818.7 mm²; A_v,net = (h_w − 7d_0)t_w = (573.0 − 7(22))(11.9) = 4986.1 mm².

[p300] V_pl,Rd = A_v f_y/(√3γ_M0) = 6818.7(355)/√3/1000 = 1397.556 kN; V_net,Rd = A_v,net f_u/(√3γ_M2,net) = 4986.1(470)/(√3 × 1.10)/1000 = 1230.001 kN. V_Ed = 400 < min(1397.556, 1230.001) kN: PASS.

[p301] ε = √(235/355) = 0.8136. h_w/t_w = 48.151 < 72ε/1.2 = 48.817; no shear-buckling reduction is needed even with η = 1.2 (EC1 6.2.6(6); EN 1993-1-5, 5.1(2), recommended η).

[p302] 2.6 Flange force and partial penetration weld

[p303] The prescribed flange-only moment model gives flange-centroid lever arm z_f = h_b − t_f = 612.2 − 19.6 = 592.6 mm and F_f,Ed = M/z_f = 400(10⁶)/592.6/1000 = 674.992 kN (equilibrium; EC8 2.5). Flange gross resistance = b_f t_f f_y/γ_M0 = 229(19.6)(345)/1000 = 1548.498 kN > 674.992 kN.

[p304] EC8 4.7.2 and 4.5.2(3) assess the partial-penetration butt weld using the deep-penetration fillet model. The given effective throat is a = 12 mm, L = b_f = 229 mm, so A_w = 2748.0 mm² and q = F_f,Ed/A_w = 245.630 MPa. Adopt the conventional equivalent 45° fillet-throat representation of the transverse flange force: σ_⊥ = τ_⊥ = q/√2 = 173.687 MPa, τ_∥ = 0. This is an explicit equivalent-weld model, not a physical throat angle inferred from the ≥60° groove angle.

[p305] EC8 4.5.3.2, Eq.4.1: √[σ_⊥² + 3(τ_⊥² + τ_∥²)] = √2q = 347.373 MPa < f_u/(β_w γ_M2) = 470/(0.9 × 1.25) = 417.778 MPa; σ_⊥ = 173.687 MPa < 0.9f_u/γ_M2 = 338.400 MPa. PASS within this specified effective-throat model. A conservative all-normal throat check also passes: q < 338.400 MPa. The effective penetration must be consistently achievable (EC8 4.5.2(3)); matching-consumable full-penetration upper weld is treated under EC8 4.7.1, outside this selected lower-weld calculation.

[p306] 2.7 Supporting C shaped weld verification

[p307] Each of two equal groups carries V_w = 400/2 = 200.000 kN; M_w = V_w e_w = 200.000(162.62)/1000 = 32.524 kNm. The independently supplied e_w is retained. Use the credited line segments x = 0, 15 ≤ y ≤ 558, and 15 ≤ x ≤ 88.55 at y = 0,573; no removed corner length is restored. The supplied lengths are already effective.

[p308] Elastic line-group properties (EC8 4.9 and 2.5, integration of the supplied geometry): L_w = d − 2n + 2(b − n) = 573 − 2(15) + 2(88.55 − 15) = 690.100 mm; x̄ = (b² − n²)/L_w = (88.55² − 15²)/690.100 = 11.0362 mm; ȳ = d/2 = 286.5 mm.

[p309] I_x,line = (d − 2n)³/12 + 2(b − n)(d/2)² = 25416216.225 mm³. I_y,line = (d − 2n)x̄² + (2/3)[(b − x̄)³ − (n − x̄)³] = 376583.357 mm³. J_line = I_x,line + I_y,line = 25792799.582 mm³.

[p310] At a point (x,y), q_x = −M_w(y − ȳ)/J_line and q_y = V_w/L_w + M_w(x − x̄)/J_line. The largest resultant lies at a return tip (x,y) = (88.55,0) or its symmetric counterpart for reversed moment. Substitution gives q_x = 361.268 N/mm, q_y = 387.556 N/mm and q_max = √(q_x² + q_y²) = 529.825 N/mm. The convex quadratic resultant attains its maximum at a segment endpoint; all endpoints were compared.

[p311] Use the orientation-independent simplified method (EC8 4.5.3.3, Eqs.4.2–4.4): f_vw,d = f_u/(√3 β_w γ_M2) = 470/(√3 × 0.9 × 1.25) = 241.204 MPa. q_Rd = af_vw,d = 4.2(241.204) = 1013.057 N/mm. 529.825 < 1013.057 N/mm, or q_max/a = 126.149 < 241.204 MPa: PASS (utilization 0.523). Effective throat 4.2 ≥ 3 mm and each credited segment length exceeds max(30,6a) mm (EC8 4.5.1–4.5.2).

[p312] 2.8 Verification conclusion

[p313] All numerically assessed bolt, bearing, fin-plate, local secondary-web, selected lower-flange weld and supporting C-shaped weld checks PASS under the stated models. The verdict covers these components only; it is not an overall joint resistance/stiffness classification or overall member verification.

[p314] C117 Unequal depth moment joint with connecting plate

[p315] 2.1 Reference data and material basis

[p316] References used below: EC8 = first-generation SS EN 1993-1-8:2010, using the EN 1993-1-8:2005 + corrigenda text; EC1 = SS EN 1993-1-1:2010, using the EN 1993-1-1:2005 text; NA8 = Singapore NA to SS EN 1993-1-8:2010, NA.2.3/Table NA.1 (standard text reproduction); NA1 = Singapore NA to SS EN 1993-1-1, NA.2.4 and NA.2.15, with 2019 amendment; MAT = EN 10025-2:2004, Table 7; UB = British Steel, Universal beams, dimensions and properties; SCI = SCI P358, Section 5.5, generic design procedures only, pp. 115–124. No worked-example numerical solutions are used.

[p317] Use elastic bolt/weld-group equilibrium, EC8 bearing and block tearing, EC1 section resistance, and SCI generic component procedures. S355 product strengths are f_y = 355 MPa for t ≤ 16 mm and 345 MPa for 16 < t ≤ 40 mm; f_u = 470 MPa (MAT Table 7; NA1 NA.2.4). Use γ_M0 = γ_M1 = 1.00 and γ_M2,net = 1.10 for member/net-section fracture (NA1 NA.2.15); use γ_M2,bolt/bearing/weld = 1.25 (NA8 Table NA.1). Bolt class 8.8 gives f_ub = 800 MPa and f_yb = 640 MPa (EC8 Table 3.1); M20 coarse-thread tensile area A_s = 245 mm² (ISO 898-1 nominal stress-area table). Normal hole d_0 = 22 mm is specified. For S355 welds β_w = 0.9 (EC8 Table 4.1). ULS actions are used throughout; N, mm and MPa are the calculation units.

[p318] UB table: UB 356 × 171 × 67: h_b = 363.4, b_f = 173.2, t_w = 9.1, t_f = 15.7, r = 12.7 mm; primary UB 533 × 210 × 92: h_b = 533.1, b_f = 209.3, t_w = 10.1, t_f = 15.6, r = 12.7 mm. Assess one side carrying V = 100 kN. The fin plate and bolts carry this full shear; the flange couple carries the end moment. The two supporting weld groups together carry 100 kN. Minimum distances satisfy EC8 Table 3.3: end/edge ≥ 1.2d_0 = 26.4 mm and pitch 60 ≥ 2.2d_0 = 48.4 mm.

[p319] 2.2 Eccentric bolt group shear

[p320] Elastic equilibrium about the bolt centroid (EC8 2.5 and 3.12): M_g = Ve = 100(65)/1000 = 6.500 kNm; y = [-60.0, 0.0, 60.0] mm and Σy² = 7200 mm². Each bolt has vertical force F_v = V/n = 100/3 = 33.333 kN and horizontal force F_h,i = M_g y_i/Σy². At the extreme bolt:

[p321] F_h,max = 6.500(10⁶)(60)/7200/1000 = 54.167 kN; F_Ed,max = √(33.333² + 54.167²) = 63.601 kN.

[p322] F_v,Rd = α_v f_ub A_s/γ_M2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (EC8 Table 3.4). L_j = 120 ≤ 15d = 300 mm, so no long-joint reduction (EC8 3.8). 63.601 < 94.080 kN: PASS.

[p323] 2.3 Directional bearing in the connected components

[p324] EC8 Table 3.4: F_b,Rd = k_1 α_b f_u d t/γ_M2. Use independent vertical/horizontal resistances and the SCI Check 2 elliptical directional interaction √[(F_v/F_b,ver,Rd)² + (F_h/F_b,hor,Rd)²] ≤ 1. Conservatively combine the smallest directional coefficients anywhere in the group with both maximum bolt-force components.

[p325] Vertical: k_1 = min[2.8(50)/22 − 1.7, 2.5] = 2.5; α_b = min[50/(3 × 22), 60/(3 × 22) − 0.25, 800/470, 1] = 0.65909.

[p326] Horizontal: k_1 = min[2.8(50)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.11818; α_b = min[50/(3 × 22), 800/470, 1] = 0.75758. Terms involving a second bolt column do not apply. Thus:

[p328] The table includes the conservative single-lap/single-row cap F_b,Rd ≤ 1.5f_u d t/γ_M2 (EC8 3.6.1(10)), giving 11.28t kN per bolt; each listed value is the smaller of its displayed directional expression and this cap. Both components PASS. Hardened washers under head and nut are required where EC8 3.6.1(10)–(11) applies.

[p329] 2.4 Plate shear and block tearing

[p330] SCI §5.5 Check 3 uses the 1.27 nominal-moment allowance for gross shear. Net shear and eccentric block tearing use EC8 3.10.2, Eq. 3.10 and the SCI Check 3 area definitions:

[p331] A_v = ht = 220(12) = 2640 mm²; A_v,net = (h − nd_0)t = (220 − 3 × 22)(12) = 1848 mm².

[p332] V_Rd,g = A_v f_y/(1.27√3 γ_M0) = 2640(355)/(1.27√3 × 1.0)/1000 = 426.057 kN.

[p333] V_Rd,n = A_v,net f_u/(√3 γ_M2,net) = 1848(470)/(√3 × 1.10)/1000 = 455.876 kN.

[p334] For the free-edge block: A_nt = (e_2 − d_0/2)t = (50 − 11)(12) = 468 mm²; A_nv = [e_end + (n − 1)p − (n − 0.5)d_0]t = [50 + 2(60) − 2.5(22)](12) = 1380 mm². The smaller end distance governs either shear direction.

[p335] V_Rd,b = 0.5f_u A_nt/γ_M2,net + f_y A_nv/(√3 γ_M0) = [0.5(470)(468)/1.10 + 355(1380)/√3]/1000 = 382.826 kN.

[p336] V_Ed = 100 < min(426.057, 455.876, 382.826) = 382.826 kN: PASS. As a supplementary in-plane check, W_el = th²/6 = 12(220)²/6 mm³; M_el,Rd = W_el f_y/γ_M0 = 34.364 kNm > Ve = 6.500 kNm. Low shear applies since V_Ed < 0.5htf_y/√3 (EC1 6.2.8); no bending-strength reduction is needed.

[p337] 2.5 Secondary web shear

[p338] Use a conservative rectangular web area excluding flanges and root-fillets (EC1 6.2.6; SCI Check 4). h_w = 363.4 − 2(15.7) − 2(25) = 282.0 mm. Both 25 mm access cutouts are deducted; the bolt holes are additionally deducted below as a conservative envelope, whether or not they intersect the same section. A_v = h_w t_w = 282.0(9.1) = 2566.2 mm²; A_v,net = (h_w − 3d_0)t_w = (282.0 − 3(22))(9.1) = 1965.6 mm².

[p339] V_pl,Rd = A_v f_y/(√3γ_M0) = 2566.2(355)/√3/1000 = 525.967 kN; V_net,Rd = A_v,net f_u/(√3γ_M2,net) = 1965.6(470)/(√3 × 1.10)/1000 = 484.886 kN. V_Ed = 100 < min(525.967, 484.886) kN: PASS.

[p340] ε = √(235/355) = 0.8136. h_w/t_w = 30.989 < 72ε/1.2 = 48.817; no shear-buckling reduction is needed even with η = 1.2 (EC1 6.2.6(6); EN 1993-1-5, 5.1(2), recommended η).

[p341] 2.6 Flange force and partial penetration weld

[p342] The prescribed flange-only moment model gives flange-centroid lever arm z_f = h_b − t_f = 363.4 − 15.7 = 347.7 mm and F_f,Ed = M/z_f = 100(10⁶)/347.7/1000 = 287.604 kN (equilibrium; EC8 2.5). Flange gross resistance = b_f t_f f_y/γ_M0 = 173.2(15.7)(355)/1000 = 965.330 kN > 287.604 kN.

[p343] EC8 4.7.2 and 4.5.2(3) assess the partial-penetration butt weld using the deep-penetration fillet model. The given effective throat is a = 12 mm, L = b_f = 173.2 mm, so A_w = 2078.4 mm² and q = F_f,Ed/A_w = 138.378 MPa. Adopt the conventional equivalent 45° fillet-throat representation of the transverse flange force: σ_⊥ = τ_⊥ = q/√2 = 97.848 MPa, τ_∥ = 0. This is an explicit equivalent-weld model, not a physical throat angle inferred from the ≥60° groove angle.

[p344] EC8 4.5.3.2, Eq.4.1: √[σ_⊥² + 3(τ_⊥² + τ_∥²)] = √2q = 195.696 MPa < f_u/(β_w γ_M2) = 470/(0.9 × 1.25) = 417.778 MPa; σ_⊥ = 97.848 MPa < 0.9f_u/γ_M2 = 338.400 MPa. PASS within this specified effective-throat model. A conservative all-normal throat check also passes: q < 338.400 MPa. The effective penetration must be consistently achievable (EC8 4.5.2(3)); matching-consumable full-penetration upper weld is treated under EC8 4.7.1, outside this selected lower-weld calculation.

[p345] Fixed bottom connecting plate local classification: because the plate includes the supported central web/fillet region, its compression outstand is c = (b_f − t_w − 2r)/2 = (173.2 − 9.1 − 2(12.7))/2 = 69.35 mm. c/t = 69.35/15.7 = 4.417 < 9ε = 7.323: Class 1 outstand (EC1 Table 5.2, outstand compression parts). Its gross local axial resistance, if the full flange width is effective, is 173.2(15.7)(355)/1000 = 965.330 kN > 287.604 kN. This establishes local classification only; the connecting plate unsupported length, global buckling and its other attachments are not supplied and are not verified.

[p346] 2.7 Supporting C shaped weld verification

[p347] Each of two equal groups carries V_w = 100/2 = 50.000 kN; M_w = V_w e_w = 50.000(142.76)/1000 = 7.138 kNm. The independently supplied e_w is retained. Use the credited line segments x = 0, 15 ≤ y ≤ 317, and 15 ≤ x ≤ 74.6 at y = 0,332; no removed corner length is restored. The supplied lengths are already effective.

[p348] Elastic line-group properties (EC8 4.9 and 2.5, integration of the supplied geometry): L_w = d − 2n + 2(b − n) = 332 − 2(15) + 2(74.6 − 15) = 421.200 mm; x̄ = (b² − n²)/L_w = (74.6² − 15²)/421.200 = 12.6784 mm; ȳ = d/2 = 166.0 mm.

[p349] I_x,line = (d − 2n)³/12 + 2(b − n)(d/2)² = 5579975.867 mm³. I_y,line = (d − 2n)x̄² + (2/3)[(b − x̄)³ − (n − x̄)³] = 206819.046 mm³. J_line = I_x,line + I_y,line = 5786794.912 mm³.

[p350] At a point (x,y), q_x = −M_w(y − ȳ)/J_line and q_y = V_w/L_w + M_w(x − x̄)/J_line. The largest resultant lies at a return tip (x,y) = (74.6,0) or its symmetric counterpart for reversed moment. Substitution gives q_x = 204.761 N/mm, q_y = 195.089 N/mm and q_max = √(q_x² + q_y²) = 282.819 N/mm. The convex quadratic resultant attains its maximum at a segment endpoint; all endpoints were compared.

[p351] Use the orientation-independent simplified method (EC8 4.5.3.3, Eqs.4.2–4.4): f_vw,d = f_u/(√3 β_w γ_M2) = 470/(√3 × 0.9 × 1.25) = 241.204 MPa. q_Rd = af_vw,d = 3.5(241.204) = 844.214 N/mm. 282.819 < 844.214 N/mm, or q_max/a = 80.805 < 241.204 MPa: PASS (utilization 0.335). Effective throat 3.5 ≥ 3 mm and each credited segment length exceeds max(30,6a) mm (EC8 4.5.1–4.5.2).

[p352] 2.8 Verification conclusion

[p353] All numerically assessed bolt, bearing, fin-plate, local secondary-web, selected lower-flange weld and supporting C-shaped weld checks PASS under the stated models. The bottom connecting plate has a Class 1 local compression outstand; this does not establish its global buckling or complete attachment resistance. The verdict covers these components only; it is not an overall joint resistance/stiffness classification or overall member verification.

[p354] C118 Fixed truss joint welds and chord stiffeners

[p355] 2.1 Reference data and material basis

[p356] Use the first-generation SS EN 1993-1-1, SS EN 1993-1-5 and SS EN 1993-1-8 with the Singapore National Annexes. Treat the supplied forces as design actions. The adopted nominal section dimensions are from the British Steel Sections: Universal beams, dimensions and properties table, rows UB 457 × 152 × 60 and UB 762 × 267 × 147:

[p358] All dimensions are mm. These are the dimensions of this cited section table; root radii from a different manufacturer's table are not mixed into the calculation. For the chord use (h_w=h-2t_f=754-35=719) mm, the clear distance between flange faces, rather than the smaller flat depth between root fillets (SS EN 1993-1-5 Fig. 5.1).

[p359] S355 strengths are (f_y=355) for the 10 mm stiffeners, 12.8 mm chord web and 13.3 mm diagonal flanges, (f_yf=345) for the 17.5 mm chord flanges, and (f_u=470) N/mm² (EN 10025-2:2004 Table 7; Singapore NA to SS EN 1993-1-1 NA.2.4). Take (E=210000) N/mm² (SS EN 1993-1-1 §3.2.6), (γ_M0=γ_M1=1.0) (Singapore NA NA.2.15) and weld (γ_M2=1.25) (Singapore NA to SS EN 1993-1-8 NA.2.3/Table NA.1). For S355 matching welds, (β_w=0.9) (Table 4.1).

[p360] The directional weld limits are (f_u/(β_wγ_M2)=470/(0.9×1.25)=417.78) N/mm² and (0.9f_u/γ_M2=338.40) N/mm² (§4.5.3.2 Eq. 4.1). The simplified shear strength is (f_vw,d=470/[√3(0.9)(1.25)]=241.20) N/mm² (§4.5.3.3 Eq. 4.4).

[p361] 2.2 Diagonal flange and web welds

[p362] Each diagonal flange is assigned (N_f,Ed=800/2=400) kN, as prescribed. The gross outer length is 152.9 mm and the inner clear width is (152.9-8.1-2(12.7)=119.4) mm.

[p363] The 60° diagonal produces 60°/120° fusion-face arrangements at the diagonal-to-chord fillets. For a 10 mm equal-leg weld, triangle geometry gives (a=10cos(θ/2)), hence (a₆₀=8.660) mm and (a₁₂₀=5.000) mm; using 7.07 mm for both would assume a 90° joint. Both face angles are within §4.3.2.1. The throat definition is §4.5.2. Unless full throat to the very ends is demonstrated, deduct (2a) per weld line (§4.5.1).

[p364] The prompt does not identify which flange face carries the full-width weld, so both assignments are checked. Adopt a simplified equilibrium distribution in which each line's force is proportional to its effective throat area (§4.9(1)–(2)), giving common resultant throat traction (s=N_f,Ed/A_w).

[p366] The areas are derived as A_w=a_oL_eff,o+a_iL_eff,i: 8.660(135.579)+5(109.4)=1721.15 mm² and 5(142.9)+8.660(102.079)=1598.53 mm². There is no weld-axis-parallel force for these transverse flange welds. Resolution onto the two throat planes gives ((σ_perp,τ_perp)=(scos30°,ssin30°)) or ((scos60°,ssin60°)). The worse equivalent stress, conservatively applied with the smaller total area, is

[p367] √(σ_⊥²+3τ_⊥²) ≤√(cos²60°+3sin²60°)(250.23) =395.65<417.78 N/mm².

[p368] σ_⊥,max≤250.23cos30°=216.70<338.40 N/mm².

[p369] Both directional inequalities satisfy SS EN 1993-1-8 §4.5.3.2 Eq. 4.1. All credited lines exceed (max(30,6a)) mm. The specified flange welds pass under the stated force-sharing model, governing utilization 0.947.

[p370] The separate web-weld assessment uses the complete 800 kN diagonal force. Conservatively deducting (2a=14) mm at each end-pair of each stated segment gives

[p371] L_eff=2[(230-14)+(440-14)]=1284 mm

[p372] f_w,Ed=(800000)/(7(1284))=89.01<241.20 N/mm²

[p373] F_w,Rd=7(1284)(241.20)=2167.94 kN>800

[p374] (§4.5.1; §4.5.3.3 Eqs. 4.2–4.4). The separate web welds pass, utilization 0.369. Their resistance is not added to that of the flange welds. The 440 mm segment is below (150a=1050) mm (§4.11). The specified diagonal-to-diagonal full-penetration butt welds at 30° and 150° are retained; §4.7.1 requires matching-strength weld metal, but their numerical resistance is outside the supplied scope.

[p375] 2.3 Unstiffened chord web under transverse loading

[p376] The vertical member force is (1600sin60°=1385.64) kN. The specified local design action is half of this:

[p377] F_Ed=(1)/(2)(1600sin60°)=692.82 kN.

[p378] Use the interior-flange transverse-load model of SS EN 1993-1-5 §6, Fig. 6.1(a). For the stated long panel, take the conservative long-panel limit (k_F=6), neglecting its nonnegative (2(h_w/a)²) addition. Adopt (s_s=0) as a conservative lower bound without inventing a vertical-member flange footprint; §6.3 also requires zero stiff-bearing length for an inclined bearing surface. Ignore beneficial stiffener contribution in this unstiffened check.

[p379] m₁=(f_yfb_f)/(f_ywt_w) =(345(265.2))/(355(12.8))=20.135

[p380] m₂=0.02(719/17.5)²=33.761

[p381] ℓ_y=s_s+2t_f[1+√(m₁+m₂)] =0+2(17.5)[1+√(20.135+33.761)]=291.95 mm

[p382] (§6.5 Eqs. 6.8–6.10; the stated long-panel model avoids a shorter adjacent-stiffener cap).

[p383] F_cr=0.9k_FE t_w³/h_w =0.9(6)(210000)(12.8)³/719=3307.61 kN

[p384] λ̄_F=√(ℓ_y t_w f_yw/F_cr) =√(291.948(12.8)(355)/3307608)=0.6333>0.5

[p385] χ_F=0.5/0.6333=0.7895.

[p386] Thus the chosen nonzero (m_2) branch is consistent (Eqs. 6.3–6.5 and 6.9). The resistance is

[p387] F_Rd=(χ_Fℓ_y t_w f_yw)/(γ_M1) =(0.7895(291.948)(12.8)(355))/(1.0)=1047.37 kN >692.82 kN

[p388] (§6.2 Eqs. 6.1–6.2; §6.6 Eq. 6.14). The unstiffened patch-loading check passes, utilization 0.662.

[p389] 2.4 Local chord web compression

[p390] As a supplementary local component assessment use the supporting-web transverse-compression model in SS EN 1993-1-8 §6.2.6.2, Eq. 6.9. The prompt removes separately applied longitudinal compression, so (k_wc=1) under §6.2.6.2(2). The following figures use (omega=1), i.e. no additional independently imposed web-panel shear interaction; they do not verify a global chord shear panel.

[p391] For a rolled supporting section, Eq. 6.10 contains the dispersion contribution (5(t_f+r)=5(17.5+20)=187.5) mm. Omitting the nonnegative loaded-flange and load-weld footprint terms gives a conservative effective-width bound (B_0=187.5) mm. The unbuckled compression resistance is

[p392] F_y,Rd=B₀t_w f_y/γ_M0=187.5(12.8)(355)=852.00 kN.

[p393] For the local web buckling cap in §6.2.6.2, Eqs. 6.13–6.14,

[p394] λ̄_p=0.932√((B₀h_wf_y)/(Et_w²)) =0.932√((187.5(719)(355))/(210000(12.8)²))=1.0992

[p395] ρ=(λ̄_p-0.2)/λ̄_p²=0.74422

[p396] F_c,wc,Rd=min(852.00,0.74422(852.00))=634.08 kN.

[p397] Each diagonal flange introduces transverse force ((800/2)sin60°=346.41) kN, below even this lower-bound resistance: the diagonal flange load positions pass this supplementary local-compression assessment.

[p398] At the specified half-vertical force, (692.82>634.08) kN. A sufficient effective width would be (B≥217.00) mm (substitution into the same equations gives 692.82 kN). The vertical member's flange thickness and its attachment-weld/actual stiff-bearing footprint are not supplied, so its actual width in Eq. 6.10 cannot be established. Bare-web compression at that vertical-member position is not fully determined by the data; the failed lower-bound comparison is not proof that the actual unstiffened detail fails. The fixed stiffeners are therefore assessed directly below.

[p399] 2.5 Fixed stiffener resistance

[p400] Check each specified symmetric pair of 100 × 10 mm full-height plates against the conservative peak local compression (N_Ed=692.82) kN. Their prescribed pin-ended effective length is (L_cr=719) mm. SS EN 1993-1-5 §9.4(2) requires buckling curve c and an end-section check where a cutout is present. Use the effective cruciform stiffener section permitted by §9.1(2) and the generic method in SCI P398 §2.5 Step 6B, pp. 32–33.

[p401] ε=√(235/355)=0.81362

[p402] 15ε t_w=15(0.81362)(12.8)=156.21 mm

[p403] of web on each longitudinal side is credited within the stated long panel. The outstand ratio (100/10=10<14ε=11.39) meets the Class 3/torsional-buckling limit (SCI P398 Step 6B; SS EN 1993-1-1 Table 5.2).

[p404] A_eff=2(100)(10)+[10+30ε(12.8)](12.8)=6127.09 mm²

[p405] I_s≥(10[2(100)+12.8]³)/(12)=8.0303×10⁶ mm⁴

[p406] i_s=√(I_s/A_eff)=36.203 mm.

[p407] The small additional second moment of the web outside this transverse strip is omitted. Using SS EN 1993-1-1 §6.3.1, Eqs. 6.46–6.50 and curve c, (alpha=0.49) (Table 6.1),

[p408] N_cr=π²EI_s/L_cr²

[p409] λ̄=√(A_efff_y/N_cr)=0.25992

[p410] Φ=(1)/(2)[1+0.49(0.25992-0.2)+0.25992²]=0.54846

[p411] χ=[Φ+√(Φ²-λ̄²)]⁻¹=0.96954

[p412] N_b,Rd=χ A_efff_y/γ_M1 =0.96954(6127.09)(355)=2108.86 kN>692.82.

[p413] At a loaded end each 20 mm cope leaves (100-20=80) mm of plate in contact with the flange. Under the direct end-bearing interpretation of the stated full-height detail, combine the actual stiffener contact area with only the conservative (B_0=187.5) mm web dispersion width, as SCI P398 Step 6B requires for the end cross section:

[p414] A_end=2(80)(10)+187.5(12.8)=4000 mm²

[p415] N_c,Rd=4000(355)/1.0=1420.00 kN>692.82.

[p416] The fixed paired stiffener sections pass buckling and the cutout end-compression check, with governing utilization (692.82/1420=0.488). This uses a bearing fit at the flange, as in SCI P398 Step 6B. If the actual plates do not bear directly, the plate-to-flange welds must carry the load; their sizes are unspecified and their resistance has not been claimed. Stiffener-to-web attachment weld sizes are also not supplied.

[p417] 2.6 Engineering conclusion

[p418] The specified diagonal flange welds and separate diagonal web welds pass; their resistances have not been combined. The chord passes the SS EN 1993-1-5 unstiffened patch-loading check. The supplied paired stiffener sections pass for the peak 692.82 kN local load, including the 20 mm end copes, under the stated full-height direct-bearing model. The supplementary bare-web compression check at the vertical-member position remains dependent on its unspecified load footprint; the diagonal positions satisfy a conservative lower bound. Unspecified stiffener attachment welds, the diagonal-to-diagonal full-penetration weld resistance and the complete truss are not certified by this assessment.

[p419] Sources used: British Steel section dimensions; EN 10025-2:2004; EN 1993-1-8:2005; EN 1993-1-5:2006; SCI P398, generic Step 6B only.

[p420] C119 Haunched moment joint shear components

[p421] 2.1 Reference data and material basis

[p422] Use first-generation SS EN 1993-1-1:2010, SS EN 1993-1-8:2010 and SS EN 1993-1-5:2009 with the Singapore National Annexes. Use elastic bolt/weld-group equilibrium, the generic fin-plate bearing procedure in SCI P358 Section 5.5 Check 2, and the stated division of shear and moment between web and flanges. All calculations below are for one secondary side carrying VEd = 300 kN and MEd = 300 kNm.

[p423] British Steel, Sections Universal Beams dimensions and properties, gives UB 305 × 165 × 46: h = 306.6, b = 165.7, tw = 6.7, tf = 11.8, r = 8.9 mm. The UB 533 × 210 × 101 primary has h = 536.7, b = 210.0, tw = 10.8, tf = 17.4 and r = 12.7 mm. The primary section designation is not used to invent extra shear capacity in the secondary. The haunch dimensions and plate thickness are supplied directly.

[p424] Use S355 fy = 355 N/mm² for the 12 mm plate, 6.7 mm webs and 11.8 mm flanges, and fu = 470 N/mm² (EN 10025-2:2004 Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Use γM0 = γM1 = 1.0 and γM2,net = 1.10 for member net-section fracture (same NA, NA.2.15), but γM2,joint = 1.25 for bolts, bearing, block tearing and welds (Singapore NA to SS EN 1993-1-8, NA.2.3/Table NA.1). For class 8.8 M20, fub = 800 N/mm² and As = 245 mm² (SS EN 1993-1-8 Table 3.1; ISO 898-1 stress-area table). Matching S355 welds have βw = 0.9 (Table 4.1). The Singapore shear enhancement factor is η = 1.0, not the Eurocode recommended 1.2 (NA to SS EN 1993-1-5, NA.2.4).

[p425] 2.2 Eccentric bolt group shear

[p426] The fin plate carries all 300 kN; the 300 kNm end moment belongs to the flange system. The bolt eccentricity is 75 mm, so Mg = Ve = 300(0.075) = 22.500 kNm. Relative bolt coordinates are y = ±150, ±90 and ±30 mm. J = Σy² = 2(150² + 90² + 30²) = 63000 mm² (SS EN 1993-1-8, 2.5 and 3.12, elastic group equilibrium).

[p427] Vertical force per bolt is Fy = 300/6 = 50.000 kN. The extreme horizontal component is Fx,max = Mg ymax/J = 22.5 × 10⁶(150)/63000 = 53.571 kN. Fmax = √(53.571² + 50²) = 73.280 kN. The inner pairs at |y| = 90 and 30 mm have resultants 59.440 and 51.135 kN.

[p428] Fv,Rd = 0.6fubAs/γM2 = 0.6(800)(245)/1.25 = 94.080 kN per threaded shear plane (SS EN 1993-1-8 Table 3.4). The transfer length is 5(60) = 300 mm = 15d, so no long-joint reduction applies (3.8). Utilization 73.280/94.080 = 0.779 < 1: bolt shear passes. Category A bearing-type bolts are retained (3.4.1 and Table 3.2).

[p429] 2.3 Directional bearing in the connected components

[p430] Use Fb,Rd = k1αbfudt/γM2,joint (SS EN 1993-1-8 Table 3.4, including its corrigenda). For vertical force, end bolts have αb = 50/(3 × 22) = 0.757576; interior bolts have αb = 60/66 − 0.25 = 0.659091; k1 = min[2.8(50)/22 − 1.7, 2.5] = 2.5. For horizontal force, αb = 50/66 = 0.757576 and k1 = min[2.8(50)/22 − 1.7, 1.4(60)/22 − 1.7, 2.5] = 2.118182. This includes the gauge/pitch limit for an edge bolt.

[p432] For the single-lap single-line detail also impose Fb,Rd ≤ 1.5fudt/γM2 = 11.28t kN (SS EN 1993-1-8, 3.6.1(10)); this reduces both directional bounds to 135.360 kN for the plate and 75.576 kN for the web. Hardened washers under head and nut are a detailing requirement where that clause applies.

[p433] Use the directional elliptical interaction in the generic fin-plate procedure, SCI P358 Section 5.5 Check 2: ηb = √[(Fx/Fb,x,Rd)² + (Fy/Fb,y,Rd)²] ≤ 1. With the above conservative capped bounds, ηplate = 73.280/135.360 = 0.541 and ηweb = 73.280/75.576 = 0.970: both pass. This identifies the bearing model used; a more conservative linear interaction is not substituted for the stated fin-plate procedure. Minimum end/edge distances 50 > 1.2d0 = 26.4 mm and pitch 60 > 2.2d0 = 48.4 mm satisfy Table 3.3.

[p434] 2.4 Plate shear and block tearing

[p435] Ag = ht = 400(12) = 4800 mm² and Anet = (400 − 6 × 22)(12) = 3216 mm². The gross shear resistance with the SCI nominal-moment allowance is Vg,Rd = Agfy/(1.27√3γM0) = 4800(355)/(1.27√3) = 774.65 kN (SCI P358 Section 5.5 Check 3). The net resistance is Vnet,Rd = Anetfu/(√3γM2,net) = 3216(470)/(√3 × 1.10) = 793.34 kN. Both exceed 300 kN.

[p436] The eccentric free-edge block has Ant = (50 − 11)(12) = 468 mm² and Anv = [50 + 5(60) − 5.5(22)](12) = 2748 mm². Veff,2,Rd = 0.5fuAnt/γM2,joint + fyAnv/(√3γM0) = 0.5(470)(468)/1.25 + 355(2748)/√3 = 651.212 kN > 300 kN (SS EN 1993-1-8, 3.10.2, Eq 3.10). Governing plate shear/block utilization is 300/651.212 = 0.461: pass.

[p437] For an additional elastic bending check, Wel = th²/6 = 320000 mm³ and Mel,Rd = 320000(355) = 113.600 kNm > Ve = 22.500 kNm (SS EN 1993-1-1, 6.2.5). The plate is short because t/e = 12/75 = 0.16 ≥ 0.15 (SCI P358 Section 5.4); the long-fin-plate procedure is unnecessary.

[p438] 2.5 Secondary web and haunch shear

[p439] At the secondary access-cut section, interpret the two 25 mm cutout depths as measured from the flange faces into the clear web. Then haccess = h − 2tf − 2(25) = 306.6 − 23.6 − 50 = 233.0 mm; Aaccess = 233(6.7) = 1561.1 mm². Vpl,access,Rd = Aaccessfy/(√3γM0) = 1561.1(355)/√3 = 319.96 kN > 300 kN: utilization 0.938 (SS EN 1993-1-1, 6.2.6). The six bolts span 300 mm and are in the deeper haunch web, so those six holes are not also placed into this 233 mm access-cut section.

[p440] The cutout datum matters: if each 25 mm is additional to the root-fillet clearance, the conservative flat-web ligament is 265.2 − 50 = 215.2 mm and its resistance is 215.2(6.7)(355)/√3 = 295.519 kN < 300 kN. Because the text supplies no cutout datum or drawing, the access-section verdict is conditional on the explicit flange-face interpretation; unconditional local cutout adequacy is not established by the data. No favourable flange contribution is used to conceal this distinction.

[p441] At the bolts the supplied haunch web depth is 488.1 mm. Ag = 488.1(6.7) = 3270.27 mm² and Anet = (488.1 − 6 × 22)(6.7) = 2385.87 mm². Vpl,Rd = 3270.27(355)/√3 = 670.272 kN; Vnet,Rd = 2385.87(470)/(√3 × 1.10) = 588.561 kN. Both exceed 300 kN: the bolted haunch section passes yielding and net fracture.

[p442] For haunch shear buckling use the supplied maximum clear depth hw = 513.1 mm, panel length a = 460.2 mm, tw = 6.7 mm and non-rigid end post. Conservatively assess a rectangular panel at the maximum depth. kτ = 4 + 5.34(hw/a)² = 4 + 5.34(513.1/460.2)² = 10.6382 for a/hw < 1 (SS EN 1993-1-5 Annex A.3). ε = √(235/355) = 0.813617 and λw = (hw/tw)/(37.4ε√kτ) = (513.1/6.7)/[37.4(0.813617)√10.6382] = 0.771616 (5.3, Eq 5.6).

[p443] The Singapore NA sets η = 1.0. Since λw = 0.771616 ≤ 0.83/η = 0.83, Table 5.1 gives χw = η = 1.0 for the non-rigid end post. Vbw,Rd = χwfyhwtw/(√3γM1) = 1.0(355)(513.1)(6.7)/√3 = 704.603 kN > 300 kN (Eqs 5.1–5.2). No beneficial flange contribution is added. The haunch panel passes the stated shear-buckling model, utilization 0.426; support-stiffener resistance itself is outside the numerical data.

[p444] 2.6 Supporting C shaped weld verification

[p445] Each of the two equal groups carries 300/2 = 150 kN. Retain the supplied eccentricity e = 144.77 mm, giving M = 150000(144.77) = 21.7155 × 10⁶ Nmm. The credited segments give L = (d − 2n) + 2(b − n) = (501.9 − 30) + 2(74.6 − 15) = 591.1 mm. Direct line integration yields xbar = (b² − n²)/L = (74.6² − 15²)/591.1 = 9.0343 mm and ybar = d/2 = 250.95 mm (SS EN 1993-1-8, 4.9, elastic weld-group equilibrium).

[p446] Jline = (d − 2n)³/12 + (d − 2n)xbar² + 2[(b − xbar)³ − (n − xbar)³]/3 + 2(b − n)(d/2)² = 16.49028 × 10⁶ mm³. For a = 3.5 mm, Aw = aL = 2068.85 mm² and Jw = aJline = 57.71597 × 10⁶ mm⁴.

[p447] At a point, qx = −M(y − ybar)/Jline and qy = Fy/L + M(x − xbar)/Jline. Because the force-line side is not specified, check both moment signs with Fy = −150000 N. The adverse return tip (x,y) = (74.6,501.9) gives |qx| = 330.468 N/mm and |qy| = 340.106 N/mm; qmax = √(330.468² + 340.106²) = 474.216 N/mm. The opposite sign has maximum 411.922 N/mm. All segment endpoints are covered; the squared resultant is convex on each straight segment.

[p448] The simplified weld resistance per length is qRd = afu/(√3βwγM2) = 3.5(470)/(√3 × 0.9 × 1.25) = 844.214 N/mm (SS EN 1993-1-8, 4.5.3.3, Eqs 4.2–4.4). Utilization 474.216/844.214 = 0.562 < 1: supporting welds pass, including cope interruptions. All credited line lengths exceed max(30,6a) = 30 mm (4.5.1).

[p449] 2.7 Lower flange weld geometry and resistance

[p450] Retain the assigned partial penetration a = 11 mm over effective length L = 165.7 mm. Its throat is 11/11.8 = 0.932 of either flange thickness; it is not a full-penetration weld. The groove angle greater than 60 degrees is not used to manufacture extra penetration. Use the prescribed pure normal throat force, with restraint against additional opening rotation (SS EN 1993-1-8, 4.7.2 and 4.5.3.2).

[p451] Flange-centre lever arm z = haunch overall depth − flange thickness = 536.7 − 11.8 = 524.9 mm. Ff,Ed = MEd/z = 300 × 10⁶/524.9 = 571.537 kN. Aw = aL = 11(165.7) = 1822.7 mm² and σperp = Ff,Ed/Aw = 313.566 N/mm²; τperp = τparallel = 0.

[p452] The Eq 4.1 limits are σperp ≤ fu/(βwγM2) = 417.778 N/mm² and σperp ≤ 0.9fu/γM2 = 338.400 N/mm². Both pass; the normal cap governs: Fw,Rd = 1822.7(338.4) = 616.802 kN > 571.537 kN, utilization 0.927. The parent flange gross resistance is 165.7(11.8)(355) = 694.117 kN > 571.537 kN. This verifies the prescribed effective-penetration and restraint model, not an alternative unrestrained opening mechanism.

[p453] 2.8 Verification conclusion

[p454] Bolt shear, fin-plate/web directional bearing, plate gross/net shear and block tearing, the bolted haunch web, the non-rigid-end-post shear-buckling model, the eccentric supporting C-shaped welds and the specified lower-flange weld pass their stated checks. Web bearing is closest at utilization 0.970; the lower-flange weld reaches 0.927.

[p455] The shallow secondary web at the access cuts passes only if the stated 25 mm depths are measured from the flange faces; measuring them beyond the root clearance changes its resistance from 319.96 to 295.519 kN and changes the verdict. Thus a complete unconditional component verdict requires that cutout datum. Overall members, joint stiffness, support-stiffener sizing and other unlisted attachments are outside this assessment.

[p456] C121 Fixed bracing attachment in tension

[p457] 2.1 Reference data

[p458] Use the first-generation SS EN 1993-1-1 and SS EN 1993-1-8, with their Singapore National Annexes. The supplied 200 kN action is treated as a design action. Dimensions are in mm and stresses in N/mm². The force is concentric at the bolts; its eccentricity at the column attachment is assessed separately.

[p459] For the 12.5 mm tab and 16 mm gusset, adopt S355 (f_y=355, f_u=470) from EN 10025-2:2004 Table 7, as required by Singapore NA to SS EN 1993-1-1, NA.2.4. Use (γ_M0=γ_M1=1.0), and joint (γ_M2=1.25) (Singapore NA to SS EN 1993-1-8, NA.2.3/Table NA.1). For member net-section fracture use γ_M2,net=1.10 (Singapore NA to SS EN 1993-1-1, NA.2.15); joint bearing, block tearing and weld checks retain 1.25. Bolt class 8.8 gives (f_ub=800) (SS EN 1993-1-8 Table 3.1); M20 coarse-thread tensile stress area is (A_s=245) mm² (SCI P363 bolt resistance data/ISO metric thread properties). The 22 mm holes are supplied.

[p460] For matching S355 welds, (β_w=0.9) (SS EN 1993-1-8 Table 4.1), hence the simplified weld strength is

[p461] f_vw,d=(f_u)/(√(3)β_wγ_M2) =(470)/(√(3)(0.9)(1.25))=241.20 N/mm²

[p462] (SS EN 1993-1-8 §4.5.3.3, Eq. 4.4). No UC member resistance is inferred from the attachment calculations.

[p463] 2.2 Bolt group resistance

[p464] Each of six bolts carries (F_v,Ed=200/6=33.333) kN. With one threaded shear plane,

[p465] F_v,Rd=(0.6 f_ub A_s)/(γ_M2) =(0.6(800)(245))/(1.25)=94.08 kN/bolt>33.333.

[p466] The coefficient and equation are from SS EN 1993-1-8 Table 3.4. Group shear resistance is (6(94.08)=564.48) kN; utilization is 0.354. The joint length is (2(55)=110<15d=300) mm, so no long-joint reduction applies (§3.8).

[p467] For bearing use (F_b,Rd=k₁α_b f_u d t/γ_M2), with (α_b=min(e₁/(3d₀),p₁/(3d₀)-1/4,f_ub/f_u,1)). For the edge bolts the corrected Table 3.4 gives (k₁=min(2.8e₂/d₀-1.7,1.4p₂/d₀-1.7,2.5)); the transverse gauge term must be retained (SS EN 1993-1-8:2005/AC:2009).

[p469] Both exceed 33.333 kN. The uniformly conservative group bearing bounds are 553.75 kN for the tab and 758.02 kN for the gusset. The minimum spacing checks are (e_1,2≥1.2d₀=26.4), (p₁≥2.2d₀=48.4), and (p₂≥2.4d₀=52.8) mm; all supplied distances comply (Table 3.3). Bolt shear and connected-part bearing pass.

[p470] 2.3 Tab tension and block tearing

[p471] The gross and net areas are (A=125(12.5)=1562.5) mm² and (A_net=(125-2(22))(12.5)=1012.5) mm². SS EN 1993-1-1 §6.2.3, Eqs. 6.6–6.7 give

[p472] N_pl,Rd=(A f_y)/(γ_M0)=(1562.5(355))/(1.0)=554.69 kN

[p473] N_u,Rd=(0.9A_net f_u)/(γ_M2,net) =(0.9(1012.5)(470))/(1.10)=389.35 kN>200.

[p474] For the complete two-column block, the shear path reaches the last bolt row at (36+2(55)=146) mm. Deduct 2.5 holes on each shear plane and one hole from the 55 mm transverse tension plane:

[p475] A_nv=2[146-2.5(22)](12.5)=2275 mm²

[p476] A_nt=(55-22)(12.5)=412.5 mm².

[p477] V_eff,1,Rd=(f_u A_nt)/(γ_M2)+ (f_y A_nv)/(√(3)γ_M0) =(470(412.5))/(1.25)+(355(2275))/(√(3)) =621.38 kN>200

[p478] (SS EN 1993-1-8 §3.10.2, Eq. 3.9, concentric group). A side block through one bolt column has (A_nt=(35-11)(12.5)=300) mm², (A_nv=91(12.5)=1137.5) mm², and the eccentric-side resistance 0.5(470)(300)/1.25 + 355(1137.5)/√3 = 289.54 kN against that column's 100 kN (Eq. 3.10). Complete two-column blocks ending at the first or second row resist 283.20 and 452.29 kN against 66.67 and 133.33 kN respectively; these use the same equation and matching hole deductions. Gross tension, net tension and block tearing pass; tab net tension governs at utilization 0.514.

[p479] 2.4 Gusset tension

[p480] Apply the supplied 30° spread over the two 55 mm pitches, beginning at the outside bolt lines:

[p481] b_eff=55+2[2(55)]tan30°=182.02 mm.

[p482] The prompt confirms that this full width is present. The gross and conservative last-row net areas are (A=182.017(16)=2912.27) mm² and (A_net=(182.017-44)(16)=2208.27) mm². Using SS EN 1993-1-1 §6.2.3, Eqs. 6.6–6.7,

[p483] N_pl,Rd=2912.27(355)/1.0=1033.86 kN

[p484] N_u,Rd=0.9(2208.27)(470)/1.10=849.18 kN.

[p485] Both exceed 200 kN; governing utilization is 0.236. Gusset tension passes for the prescribed spread-width model.

[p486] 2.5 Tab attachment weld

[p487] The supplied effective weld length is (L=2(190)+125=505) mm and (A_w=4.2(505)=2121) mm². Use a uniform resultant throat traction under the prescribed concentric axial action (§4.9); the simplified method covers all line orientations:

[p488] f_w,Ed=(200000)/(2121)=94.30 N/mm² < f_vw,d=241.20 N/mm²

[p489] F_w,Rd=4.2(505)(241.20)=511.59 kN>200.

[p490] These are SS EN 1993-1-8 §4.5.3.3 Eqs. 4.2–4.4. Each supplied effective line exceeds (max(30,6a)=30) mm (§4.5.1). The 190 mm transfer length is below (150a=630) mm (§4.11). The tab attachment weld passes, utilization 0.391.

[p491] 2.6 Supporting C shaped weld verification

[p492] Use the supplied interrupted line model exactly; no weld is credited in either corner gap. An elastic weld-group analysis is consistent with SS EN 1993-1-8 §4.9. For constant throat (a), let (J_l=∫[(x-x̄)²+(y-ȳ)²]ds). Direct integration of the specified three segments gives

[p493] L=(d-2n)+2(b-n)=428.3+2(161.1)=750.5 mm

[p494] x̄=(b²-n²)/(L)=(169.1²-8²)/(750.5)=38.0157 mm

[p495] ȳ=d/2=222.15 mm

[p496] J_l=((d-2n)³)/(12)+(d-2n)x̄² +(2[(b-x̄)³-(n-x̄)³])/(3) +2(b-n)(d/2)²=24.5867×10⁶ mm³.

[p497] Thus (A_w=aL=3152.1) mm² and (J_w=aJ_l=103.2642×10⁶) mm⁴. The prescribed upstream eccentricity is retained: (M=200000(159.63)=31.926×10⁶) Nmm. The direct components are (F_x=200000cos47°=136399.7) N and (F_y=200000sin47°=146270.7) N.

[p498] The force per unit weld length at any credited point follows from equilibrium:

[p499] q_x=F_x/L-M(y-ȳ)/J_l

[p500] q_y=F_y/L+M(x-x̄)/J_l.

[p501] The force-line side is unspecified, so evaluate both moment signs. For positive (M), the maximum is at the horizontal-return endpoint ((169.1,0)):

[p502] q_x=136399.7/750.5+31.926×10⁶(222.15)/(24.5867×10⁶)=470.21 N/mm

[p503] q_y=146270.7/750.5+31.926×10⁶(169.1-38.0157)/(24.5867×10⁶)=365.11 N/mm.

[p504] Therefore (q_max=√(470.21²+365.11²)=595.32) N/mm. The opposite sign gives 525.16 N/mm. Checking all segment endpoints is sufficient because the squared resultant is a convex quadratic along each straight segment.

[p505] f_w,max=595.32/4.2=141.74 N/mm²<241.20

[p506] η=0.588.

[p507] The comparison uses SS EN 1993-1-8 §4.5.3.3. The specified supporting C-shaped weld passes, including the stated eccentricity and cope interruptions.

[p508] 2.7 Compression branch applicability

[p509] The stated brace action is tension. A compression member buckling branch is therefore not applicable. These results do not establish brace or gusset compression resistance under a different action case.

[p510] 2.8 Verification conclusion

[p511] All requested attachment checks pass for the supplied 200 kN tensile action and prescribed models. The supporting C-shaped weld governs at utilization 0.588; tab net-section tension reaches 0.514. The conclusion covers bolt shear/bearing, tab tension/block tearing, gusset tension, the tab weld and the eccentric supporting weld. Overall brace and column member design, column local-component resistance beyond the supplied weld model, and compression buckling are outside the verification.

[p512] Sources used: EN 1993-1-8:2005 with corrigenda; EN 10025-2:2004 Table 7; Singapore joint National Annex; Singapore material-property NA amendment.

[p513] C122 Fin plate weld and supporting plate punching hierarchy

[p514] 2.1 Weld model and nominal actions

[p515] Use first-generation SS EN 1993-1-8:2010 with its Singapore NA. Both 10 mm plates are S275: f_y=275, f_u=410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Adopt weld γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1) and β_w=0.85 (SS EN 1993-1-8, Table 4.1).

[p516] The prescribed weld group consists of two coincident projections, each L=220 mm, a=5.6 mm. The support is taken as stiff, so the weld carries shear and the eccentric nominal moment (elastic distribution permitted by 4.9(1)–(2); SCI P358, §5.4, line of action of shear force):

[p517] V_Ed=200 kN

[p518] e=50 mm

[p519] M_Ed=V_Ede=200000(50)=10.00 kN m.

[p520] The 201.2 mm assembly dimension is not an eccentricity. Each line takes V_i=100 kN and M_i=5.00 kN m. About the common mid-height:

[p521] A_w=2aL=2(5.6)(220)=2464 mm²

[p522] I_w=2aL³/12=9.93813×10⁶ mm⁴.

[p523] These are derived throat-area properties, using root-concentrated weld areas (4.5.3.2(2)–(3)). The end of either line is critical:

[p524] q_V=V/(2L)=200000/440=454.55 N/mm

[p525] q_M=6M/(2L²)=6(10⁷)/[2(220)²]=619.83 N/mm.

[p526] Direct shear acts along the weld; the moment-induced component acts transversely. They are perpendicular, giving q_Ed,max=√(454.55²+619.83²)=768.64 N/mm.

[p527] 2.2 Weld resistance

[p528] Use the orientation-independent simplified method, which checks the resultant force per unit length (SS EN 1993-1-8, 4.5.3.3, Eqs. (4.2)–(4.4)):

[p529] f_vw,d=(f_u)/(√(3)β_wγ_M2) =(410)/(√(3)(0.85)(1.25))=222.79 N/mm²

[p530] q_Rd=af_vw,d=5.6(222.79)=1247.62 N/mm

[p531] (q_Ed,max)/(q_Rd)=(768.64)/(1247.62)=0.616<1.00.

[p532] The specified effective throat 5.6>3 mm and length 220>max(30,6a)=33.6 mm satisfy 4.5.2(2) and 4.5.1(2). No further end-length deduction is appropriate because effective lengths were supplied. The two specified fillet weld lines pass the shear-plus-moment check.

[p533] 2.3 Supporting plate punching hierarchy

[p534] Apply the requested hollow-section-wall idealisation only to the supporting 10 mm stiffener. The conservative hierarchy criterion ensures fin-plate yielding precedes supporting-wall punching (SCI P358, §5.5, Check 10, printed p.128):

[p535] t_p≤(t₂f_u,2)/(f_y,pγ_M2) =(10(410))/(275(1.25))=11.927 mm.

[p536] Since t_p=10.00<11.927 mm, utilisation 0.838, the conservative punching hierarchy condition passes within the prescribed wall model. This establishes the order of the two idealised plate mechanisms. It does not give a complete tying-force capacity or verify the actual stiffener's support boundary, its attachment to the UC, or the UC member.

[p537] C123 Bottom flange PPBW and beam web shear

[p538] 2.1 Section and material data

[p539] Use first-generation SS EN 1993-1-1:2010 and SS EN 1993-1-8:2010 with the Singapore NAs. The UB 533 × 210 × 92 standard dimensions/properties are h=533.1, b=209.3, t_w=10.1, t_f=15.6, r=12.7, clear depth between root fillets d=476.5 mm, and I_y=55200 cm⁴ = 552.00×10⁶ mm⁴ (BCSA section-property tables, UB 533 × 210 × 92 row).

[p540] For these S355 thicknesses, adopt f_y=355, f_u=470 N/mm²; the assigned S275-equivalent weld-metal minimum tensile strength is taken as 410 N/mm² (EN 10025-2:2004, Table 7; Singapore NA to SS EN 1993-1-1, NA.2.4). Use γ_M0=1.00, member-net-fracture γ_M2=1.10 (same NA, NA.2.15), and weld γ_M2=1.25 (Singapore NA to SS EN 1993-1-8, NA.2.3, Table NA.1). These two γ_M2 values apply to different limit states.

[p541] 2.2 Flange force from moment

[p542] Apply the specified elastic second-moment sharing model. Treat the web as a rectangle between the inner flange faces; assign the residual second moment, including root-fillet contributions, to the flange couple. This preserves the tabulated total stiffness and moment equilibrium (SS EN 1993-1-8, 2.5):

[p543] h_w=h-2t_f=533.1-2(15.6)=501.9 mm

[p544] I_w=t_wh_w³/12=10.1(501.9)³/12=106.41227×10⁶ mm⁴.

[p545] M_w=(I_w/I_y)M_Ed=(106.41227/552.00)(100)=19.2776 kN m

[p546] M_f=100-19.2776=80.7224 kN m.

[p547] The flange-centroid spacing is z_f=h-t_f=517.5 mm. With zero axial force, the force in each flange is

[p548] F_f,Ed=M_f/z_f=80.7224(1000)/517.5=155.985 kN.

[p549] For the required reversal, this is bottom-flange tension and equal top-flange compression. The web carries all 100 kN vertical shear as prescribed.

[p550] 2.3 Bottom flange partial penetration weld

[p551] The assigned effective penetration is a=4.2 mm and effective length L=b=209.3 mm, so A_w=aL=879.06 mm². SS EN 1993-1-8, 4.7.2 refers PPBW resistance to the deep-penetration fillet-weld method; the supplied penetration is used without inventing a larger throat. Adopt the prescribed transverse-loaded equivalent fillet representation, with equal normal and transverse-shear components:

[p552] t=F/A_w=155985/879.06=177.446 N/mm²

[p553] σ_⊥=τ_⊥=t/√(2)=125.473 N/mm²

[p554] τ_∥=0

[p555] σ_eq=√(σ_⊥²+3τ_⊥²)=√(2) t=250.946 N/mm².

[p556] Material applicability is material to the verdict. The ordinary first-generation rule requires matching or overmatching filler properties (SS EN 1993-1-8, 4.2(2)); S275-equivalent weld metal is undermatched to S355 parent steel. Table 4.1 correlation factors relate to parent steel: β_w=0.90 for S355 and 0.85 for S275. The normal standard calculation using parent f_u=470 presumes matching consumables and cannot establish compliance for the fixed undermatched detail. Generic guidance confirms that S460-and-lower weld metal must at least match its parent (SCI P432, welding guidance, printed p.79).

[p557] Nevertheless, complete the requested lower-strength numerical assessment. Retain the more conservative parent correlation factor 0.90 and substitute the assigned weld-metal strength 410 N/mm² into the directional inequalities (SS EN 1993-1-8, 4.5.3.2, Eq. (4.1)); this substitution is a conditional engineering model, not a code exemption:

[p558] 250.946<(410)/(0.90(1.25))=364.444 N/mm²

[p559] 125.473<(0.9(410))/(1.25)=295.200 N/mm²

[p560] F_w,Rd,model=(aLf_u,wm)/(√(2)β_wγ_M2) =(4.2(209.3)(410))/(√(2)(0.90)(1.25))=226.535 kN>155.985 kN.

[p561] The model utilisation is 0.689. The S275-reference choice β_w=0.85 would give 239.860 kN and the same numerical outcome. Thus the specified PPBW passes the prescribed transverse-strength arithmetic, but routine first-generation code compliance is not demonstrated for the undermatched consumable. The missing evidence is an applicable qualification/design basis allowing that material combination; no matching weld is silently substituted.

[p562] 2.4 Beam web shear

[p563] At the stated local section, conservatively interpret each 15 mm access cut as extending 15 mm into the clear web beyond its root fillet. The effective clear depth and net areas are

[p564] h_v=d-2(15)=476.5-30=446.5 mm

[p565] A_v=h_vt_w=446.5(10.1)=4509.65 mm²

[p566] A_v,net=(h_v-5d₀)t_w=[446.5-5(22)](10.1)=3398.65 mm².

[p567] All five holes and both cuts are deducted. Counting only the remaining rectangular clear web is conservative relative to the ordinary rolled-section shear area in SS EN 1993-1-1, 6.2.6(3)(a). Gross shear yielding follows 6.2.6(2), Eq. (6.18), while net shear fracture follows the beam-splice procedure in SCI P398, §4.4, Step 5, printed p.59:

[p568] V_pl,Rd=(A_vf_y)/(√(3)γ_M0) =(4509.65(355))/(√(3)(1.00))=924.295 kN

[p569] V_net,Rd=(A_v,netf_u)/(√(3)γ_M2) =(3398.65(470))/(√(3)(1.10))=838.399 kN.

[p570] Hence V_Ed=100<min(924.295,838.399)=838.399 kN: the local beam-web shear section passes, governing utilisation 0.119. The web slenderness is 446.5/10.1=44.21. Taking η=1.0, conservatively permitted by the note to SS EN 1993-1-1, 6.2.6(6), this is below 72√(235/355)/1.0=58.58, so Eq. (6.22) does not trigger an additional shear-buckling calculation.

[p571] If the 15 mm cut datum instead starts at the inner flange face, the remaining depth is 471.9 mm; corresponding gross/net resistances are 976.875/901.684 kN, also satisfactory. The conservative adopted interpretation therefore does not conceal a verdict-changing cut-datum uncertainty. This assessment does not verify the web bolts, cover plate, web moment connection or complete splice.

[p572] C124 Joint with one supplementary column web plate

[p573] 2.1 Section data and plate dimensions

[p574] Use the first-generation BS EN 1993-1-8:2005 component method with its UK National Annex; SCI P398 Section 2.5, Steps 1–4 and 6C supplies the generic supplementary-web-plate procedure. Upstream T-stub and beam-web resistances are the supplied inputs and are not re-created from an example.

[p575] SCI P363 2015, pages B8–B9, gives the 254 × 254 × 107 UKC: hc = 266.7, bc = 258.8, twc = 12.8, tfc = 20.5 and rc = 12.7 mm; Ac = 13600 mm² and dc = hc − 2(tfc + rc) = 200.3 mm. The 533 × 210 × 92 UKB has hb = 533.1 mm, tfb = 15.6 mm, twb = 10.1 mm, bb = 209.3 mm and A = 11700 mm² (P363 B4–B5). Use this historical SCI section table consistently; some later manufacturers’ tables have a different root radius.

[p576] For S275, fy,wc = fy,plate = 275 N/mm² for thickness ≤16 mm and fy,fc = fy,endplate = 265 N/mm² for 16 < t ≤ 40 mm; fu = 410 N/mm² (BS EN 10025-2 Table 7; UK NA to BS EN 1993-1-1, NA.2.4). The unchanged upstream components already incorporate their material basis. E = 210000 N/mm², γM0 = γM1 = 1.0, γM2,joint = 1.25; for class 8.8 M24, As = 353 mm² and fub = 800 N/mm² (BS EN 1993-1-8 Table 3.1 and UK NA Table 2.1; SCI P363).

[p577] For the fixed supplementary plate, ts = 15 ≥ twc = 12.8 mm; the steel grade matches the column; bs = 200 < 40εts = 40√(235/275)(15) = 554.65 mm (BS EN 1993-1-8, 6.2.6.1(8), (11), (13)). The nominal breadth is 0.3 mm shorter than the cited clear toe-to-toe dimension 200.3 mm. Whether the infill detail bridges that nominal difference is not established by the stated breadth alone; no tolerance is invented.

[p578] More decisively, the fixed length fails the generic extent requirement. The compression centre is at the lower beam-flange mid-thickness. Row 1 is h1 = hb − tfb/2 + 40 = 565.3 mm above it. The plate must extend L1 ≥ beff,t,1/2 = 233/2 = 116.5 mm above the extreme tension row and L3 ≥ beff,c/2 = 248/2 = 124 mm below the compression centre (SCI P398 Step 6C, Figure 2.20; BS EN 1993-1-8, 6.2.6.1(10)). Thus ls,min = 116.5 + 565.3 + 124 = 805.8 mm > 725 mm. The fixed plate is short by 80.8 mm, irrespective of its vertical translation.

[p579] Consequently, the enhanced calculations below are conditional component-model values, not an accepted resistance of the stated supplemented detail. A conservative resistance obtained without crediting the supplementary plate is also calculated in 2.6. No dimensions are changed.

[p580] 2.2 Column web panel shear resistance

[p581] Avc = Ac − 2bctfc + (twc + 2rc)tfc = 13600 − 2(258.8)(20.5) + (12.8 + 25.4)(20.5) = 3772.30 mm² (BS EN 1993-1-1, 6.2.6(3)). dc/twc = 200.3/12.8 = 15.65 < 69√(235/275) = 63.785, satisfying BS EN 1993-1-8, 6.2.6.1(1).

[p582] If the supplementary plate satisfied the extent/detail rules, only bs twc could be added: Avc,s = 3772.30 + 200(12.8) = 6332.30 mm²; do not substitute bs ts (BS EN 1993-1-8, 6.2.6.1(6)). Vwp,Rd,s = 0.9fy,wcAvc,s/(√3γM0) = 0.9(275)(6332.30)/√3 = 904.849 kN (Eq 6.7).

[p583] Without supplementary-plate credit, Vwp,Rd,0 = 0.9(275)(3772.30)/√3 = 539.040 kN. The single-sided joint has β = 1, so these are also the respective limits on the total tension-row force (BS EN 1993-1-8 Table 5.4 and 6.2.7.2(7)).

[p584] 2.3 Column web in transverse tension

[p585] Under the prescribed infill-weld interpretation, a properly engaged single supplementary plate gives tw,eff = 1.5twc = 19.2 mm (SCI P398 Step 6C; BS EN 1993-1-8, 6.2.6.3(8), Eq 6.17). This is not permission to count the full physical thickness twc + ts = 27.8 mm. The geometrical failure in 2.1 still applies.

[p586] For β = 1, ω = [1 + 1.3(btw,eff/Avc,s)²]^−0.5 and Ft,wc,Rd = ωbtw,eff fy,wc/γM0 (BS EN 1993-1-8 Table 6.3 and Eq 6.15). For row 1, ω = [1 + 1.3(233 × 19.2/6332.3)²]^−0.5 = 0.778774; Ft,wc,Rd = 0.778774(233)(19.2)(275) = 958.079 kN.

[p588] The last column uses the same equation with twc = 12.8 mm and Avc = 3772.30 mm². These widths are supplied upstream component inputs, not inferred bolt-row group lengths.

[p589] 2.4 Web and beam compression

[p590] For the conditional supplemented web, b = 248 mm, tw,eff = 19.2 mm and kwc = 1.0 as specified. ω = [1 + 1.3(248 × 19.2/6332.3)²]^−0.5 = 0.759175. λp = 0.932√[248(200.3)(275)/(210000 × 19.2²)] = 0.391505 < 0.72, so ρ = 1.0 (BS EN 1993-1-8, 6.2.6.2, Eqs 6.9 and 6.13). Fc,wc,Rd,s = min[ωkwcbtw,efffy/γM0, ωkwcρbtw,efffy/γM1] = 994.094 kN.

[p591] Without plate credit, ω0 = [1 + 1.3(248 × 12.8/3772.3)²]^−0.5 = 0.721582, λp,0 = 0.587258 < 0.72 and Fc,wc,Rd,0 = 629.912 kN. The specified absence of a further kwc reduction is retained in both cases.

[p592] For the beam flange and web together, Fc,fb,Rd = Mc,Rd/(hb − tfb) = 649/(0.5331 − 0.0156) = 1254.106 kN (BS EN 1993-1-8, 6.2.6.7, Eq 6.21). The given 649 kNm is used directly, with no high-shear reduction. In the supplemented model the panel-shear limit 904.849 kN is smaller than both compression limits.

[p593] 2.5 Component minima and row forces

[p594] Use BS EN 1993-1-8, 6.2.7.2(6)–(9): individual-row minima, then all supplied group limits, then panel-shear/compression equilibrium. N/A denotes no additional supplied group constraint, not zero resistance.

[p596] Start at the greatest lever arm. F1 = 377 kN; F2 = min[398, 697 − 377] = 320 kN; F3 = min[398, 988 − 377 − 320, 691 − 320] = 291 kN before the total-force limit. Thus F1 + F2 + F3 = 988 kN initially.

[p597] The individual bolt tensile resistance is Ft,Rd = 0.9fubAs/γM2 = 0.9(800)(353)/1.25 = 203.328 kN (BS EN 1993-1-8 Table 3.4). The largest row force 377 kN is below 1.9Ft,Rd = 386.323 kN, so the additional triangular redistribution restriction in 6.2.7.2(9) is not triggered. This check does not add bolt capacity a second time to the supplied T-stub capacities.

[p598] 2.6 Equilibrium and joint moment resistance

[p599] Compression-centre lever arms are h1 = 565.3, h2 = 565.3 − 100 = 465.3 and h3 = 465.3 − 90 = 375.3 mm (BS EN 1993-1-8 Figure 6.15(e)). Row 4 is excluded as specified.

[p600] For the conditional fully engaged supplementary-plate model, total tension is limited to min[904.849, 994.094, 1254.106] = 904.849 kN. Reduce the nearest active tension row: F3 = 904.849 − 377 − 320 = 207.849 kN. All group limits remain satisfied: F1 + F2 = 697 ≤ 697, ΣF = 904.849 ≤ 988 and F2 + F3 = 527.849 ≤ 691 kN.

[p601] Mj,Rd,s = ΣFrhr = 377(0.5653) + 320(0.4653) + 207.849(0.3753) = 440.020 kNm (BS EN 1993-1-8, 6.2.7.2, Eq 6.25). It is below the supplied beam moment resistance 649 kNm. Panel shear governs this conditional model; 440.020 kNm cannot be assigned to the fixed 725 mm plate that fails 2.1.

[p602] A defensible conservative resistance can instead be obtained by ignoring the supplementary plate entirely. The unchanged individual and 1+2 minima still permit F1 = 377 kN. The bare panel limits total tension to 539.040 kN, below bare compression 629.912 kN. Set F2 = 539.040 − 377 = 162.040 kN and F3 = 0. The 1+2 column-web limit 717.919 kN and all other supplied limits exceed these forces. Then Mj,Rd,0 = 377(0.5653) + 162.040(0.4653) = 288.515 kNm. Neglecting row 3 is permissible when all closer tension rows are also neglected (6.2.3(6)).

[p603] The scoped resistance established without supplementary-plate credit is therefore 288.515 kNm. It is a conservative baseline, not a calculated upper bound on a partially effective short plate. No demand-to-capacity check is made because no design moment is supplied.

[p604] 2.7 Supplementary plate weld detail and conclusion

[p605] SCI P398 Step 6C requires perimeter fillet-weld legs equal to ts for shear transfer and infill longitudinal welds when tension/compression enhancement is credited. The stated horizontal legs 15 mm equal ts = 15 mm and the specified vertical infill type is the appropriate load-transfer form. A conventional 15 mm-leg fillet would have a = 15/√2 = 10.607 mm; it must not be described as a 15 mm full-penetration throat merely because its leg is 15 mm. Crediting Eq 6.17 requires effective infill/butt engagement as explained in SCI P398 and BS EN 1993-1-8, 6.2.6.3(8).

[p606] For a conservative horizontal weld screen, the shear increment attributed to the plate is ΔVwp = 904.849 − 539.040 = 365.809 kN. Two 200 mm horizontal runs, with nominal throat a = 15/√2 = 10.607 mm, give Fw,Rd = 2(200)(10.607)[410/(√3 × 0.85 × 1.25)] = 945.215 kN. Conservatively using 200 − 2a = 178.787 mm per run gives 844.960 kN > 365.809 kN (BS EN 1993-1-8, 4.5.1, 4.5.3.3 and Table 4.1). This verifies the horizontal weld force screen for the conditional plate contribution; it cannot cure insufficient plate coverage or qualify the infill penetration.

[p607] The fixed supplementary plate is not verified because 725 < 805.8 mm. Its nominal breadth/root detail also needs confirmation against the cited section geometry. Thus the enhanced 440.020 kNm is conditional and is not the governing verified resistance of the fixed supplemented detail. The conservative component resistance established while giving the plate no credit is 288.515 kNm, governed by the original column web panel. The actual partially supplemented resistance is not determined by the standard full-coverage model. No overall demand verdict is requested or given.

[p608] Reference texts and property tables

[p609] The cited clauses refer to first-generation standards. Technical expressions are applied to the supplied details through independent numerical calculations. SCI references are to generic design procedures, not worked-example solutions.

[p610] 1. EN 1993 Part 1 1 General rules and rules for buildings 2005

[p611] 2. EN 1993 Part 1 8 Design of joints 2005 with corrigenda

[p612] 3. EN 1993 Part 1 5 Plated structural elements 2006

[p613] 4. EN 10025 Part 2 Product material strengths 2004 Table 7

[p614] 5. SCI P363 Steel Building Design Design Data 2015

[p615] 6. British Steel Universal Beams and Columns Dimensions and Properties

[p616] 7. SCI P358 Simple Joints Generic fin plate procedures Section 5

[p617] 8. SCI P398 Moment Resisting Joints Generic procedures Sections 2 to 4

[p618] 9. Singapore National Annex to SS EN 1993 Part 1 8 Official standard identity

[p619] 10. Singapore National Annex to SS EN 1993 Part 1 8 Standard text reproduction

[p620] 11. Singapore National Annex to SS EN 1993 Part 1 1 Official preview

[p621] 12. Singapore National Annex to SS EN 1993 Part 1 1 Amendment 1 2019

[p622] 13. Singapore National Annex to SS EN 1993 Part 1 5 NA 2 4 Official preview

[p623] 14. SCI P432 Welding material matching guidance


Table 1


Task | Principal result within the assessed scope

C039 | Assessed splice components and Category B SLS slip pass.

C041 | Unstiffened zones fail. Stiffener plates pass; the local beam-flange couple limit remains below the demand.

C110 | Rod gross section and both fixed weld options pass their specified checks.

C111 | Plate, bolt and support welds pass; the single-lap washer requirement applies.

C112 | First yield 4.050 kNm is below 5.000 kNm for the unsymmetrical elastic section. Weld checks pass.

C114 | Assessed bolted splice components pass; the flange net-section layout interpretation is stated.

C115 | Numerical component checks pass; long-plate stability requires the supported-beam restraint condition.

C116 | Assessed bolts, plate, secondary web and specified welds pass.

C117 | Assessed components pass. Bottom-plate classification is local only.

C118 | Welds, patch loading and stiffener sections pass in their stated models. Vertical-member load footprint and unstated stiffener welds limit the verdict.

C119 | Assessed components pass conditionally; the shallow-web access-cut datum changes its shear verdict.

C121 | Assessed tension attachment components and eccentric supporting weld pass.

C122 | Weld check and prescribed punching hierarchy pass; no complete tying capacity is inferred.

C123 | Local web shear passes; the weld arithmetic passes, but the undermatched consumable lacks a routine code-compliance basis.

C124 | 725 mm plate length is below the required 805.8 mm. No-credit baseline 288.515 kNm; fully engaged model 440.020 kNm is conditional.


Table 2


Segment | α | Equivalent-stress limit, N/mm² | Normal-stress limit, N/mm² | R_i, kN

Upper | 30° | 385.88/√(2.5)=244.05 | 295.20/0.5=590.40 | 8.6603(120)(244.05)/1000=253.63

Lower | 60° | 385.88/√(1.5)=315.07 | 295.20/0.86603=340.87 | 5(120)(315.07)/1000=189.04


Table 3


Rectangle | Size, mm | Area, mm² | Centroid (x_i,y_i), mm

Full fin leg | 10×84.4 | 844 | (5,42.2)

Projecting stiffener | 100×12 | 1200 | (60,78.4)


Table 4


Component/direction | Substitution | Resistance (kN/bolt) | Demand (kN/bolt)

12 mm cover, horizontal | 2.5(0.75758)(470)(20)(12)/1250 | 170.909 | 31.965

12 mm cover, vertical | 2.5(0.90909)(470)(20)(12)/1250 | 205.091 | 17.991

10.1 mm web, horizontal | 2.5(0.75758)(470)(20)(10.1)/1250 | 143.848 | 31.965

10.1 mm web, vertical | 2.5(0.96212)(470)(20)(10.1)/1250 | 182.688 | 17.991


Table 5


Component | A_g (mm²) | A_net (mm²) | A_g f_y/γ_M0 (kN) | A_net f_y/γ_M0 (kN) | 0.9A_net f_u/γ_M2,net (kN)

Beam flange, t = 15.6 | 209.3(15.6) = 3265.08 | (209.3 − 44)(15.6) = 2578.68 | 1159.103 | 915.431 | 991.620

Cover, t = 16 | 209.3(16) = 3348.80 | (209.3 − 44)(16) = 2644.80 | 1188.824 | 938.904 | 1017.046


Table 6


Component | Thickness (mm) | F_b,ver,Rd (kN/bolt) | F_b,hor,Rd (kN/bolt) | Directional utilization

Plate | 12 | min[2.5(0.65909)(470)(20)(12)/1250, 11.28t] = 135.360 | min[2.11818(0.75758)(470)(20)(12)/1250, 11.28t] = 135.360 | 0.367 < 1

Web | 11.1 | min[2.5(0.65909)(470)(20)(11.1)/1250, 11.28t] = 125.208 | min[2.11818(0.75758)(470)(20)(11.1)/1250, 11.28t] = 125.208 | 0.396 < 1


Table 7


Component | Thickness (mm) | F_b,ver,Rd (kN/bolt) | F_b,hor,Rd (kN/bolt) | Directional utilization

Plate | 15 | min[2.5(0.65909)(470)(20)(15)/1250, 11.28t] = 169.200 | min[2.11818(0.90909)(470)(20)(15)/1250, 11.28t] = 169.200 | 0.478 < 1

Web | 11.9 | min[2.5(0.65909)(470)(20)(11.9)/1250, 11.28t] = 134.232 | min[2.11818(0.90909)(470)(20)(11.9)/1250, 11.28t] = 134.232 | 0.602 < 1


Table 8


Component | Thickness (mm) | F_b,ver,Rd (kN/bolt) | F_b,hor,Rd (kN/bolt) | Directional utilization

Plate | 12 | min[2.5(0.65909)(470)(20)(12)/1250, 11.28t] = 135.360 | min[2.11818(0.75758)(470)(20)(12)/1250, 11.28t] = 135.360 | 0.470 < 1

Web | 9.1 | min[2.5(0.65909)(470)(20)(9.1)/1250, 11.28t] = 102.648 | min[2.11818(0.75758)(470)(20)(9.1)/1250, 11.28t] = 102.648 | 0.620 < 1


Table 9


Section | h | b | t_w | t_f | r

Diagonal UB 457 × 152 × 60 | 454.6 | 152.9 | 8.1 | 13.3 | 12.7

Chord UB 762 × 267 × 147 | 754.0 | 265.2 | 12.8 | 17.5 | 20.0


Table 10


Outer/inner face angle | Effective outer/inner length (mm) | Total A_w (mm²) | s (N/mm²)

60° / 120° | 152.9-2(8.660)=135.579 / 119.4-2(5)=109.4 | 1721.15 | 232.40

120° / 60° | 152.9-2(5)=142.9 / 119.4-2(8.660)=102.079 | 1598.53 | 250.23


Table 11


Part | Vertical end bolt kN | Vertical interior bolt kN | Horizontal bolt kN

12 mm fin plate | 2.5(0.757576)(470)(20)(12)/1250 = 170.909 | 148.691 | 2.118182(0.757576)(470)(20)(12)/1250 = 144.807

6.7 mm connected web | 95.424 | 83.019 | 80.850


Table 12


Connected part | Governing α_b | k₁ | Minimum bearing resistance per bolt

12.5 mm tab | min(36/66,55/66-0.25,800/470,1)=0.54545 | min(2.8(35)/22-1.7,1.4(55)/22-1.7,2.5)=1.8 | 1.8(0.54545)(470)(20)(12.5)/1.25=92.29 kN

16 mm gusset | min(40/66,55/66-0.25,800/470,1)=0.58333 | min(2.8(71)/22-1.7,1.8,2.5)=1.8 | 1.8(0.58333)(470)(20)(16)/1.25=126.34 kN


Table 13


Row set | Supplied width b mm | Conditional ω | Conditional web tension kN | Web tension without plate credit kN

1 | 233 | 0.778774 | 958.079 | 609.187

2 | 243 | 0.765677 | 982.394 | 623.203

3 | 243 | 0.765677 | 982.394 | 623.203

1+2 | 332 | 0.656908 | 1151.534 | 717.919

1+2+3 | 422 | 0.565380 | 1259.758 | 775.871

2+3 | 323 | 0.667128 | 1137.747 | 710.385


Table 14


Row set | Conditional column web kN | Column flange kN | End plate kN | Beam web kN | Minimum kN

1 | 958.079 | 398 | 377 | N/A | 377

2 | 982.394 | 398 | 406 | 675 | 398

3 | 982.394 | 398 | 406 | 675 | 398

1+2 | 1151.534 | 697 | N/A | N/A | 697

1+2+3 | 1259.758 | 988 | N/A | N/A | 988

2+3 | 1137.747 | 691 | 812 | 1052 | 691