[p1] Eurocode Steel Connection Verifications – 15 Cases

[p2] Oct 30, 2026 · @hanmo

[p3] At a glance: all 14 verification cases pass for their fixed details (C041 only with its fixed stiffeners), and the C124 supplemented joint resistance is Mj,Rd ≈ 428 kNm. Each case section below gives the route, calculation sequence, equations with substitution, clause references and component conclusions.

[p4] Common basis (applies to all 15 cases)

[p5] Each case is a verification of a fixed detail: actions, geometry, materials and prescribed models are kept exactly as stated, utilisation = Ed/Rd, and a check passes when utilisation ≤ 1.00. Each case section gives the adopted route, the calculation sequence, every check with equation, substitution and result, and a component-level conclusion.

[p6] Codes and guidance

[p7] C039, C041, C124: BS EN 1993-1-1, BS EN 1993-1-5 and BS EN 1993-1-8 with the UK National Annexes (NA); SCI P358 (simple joints), SCI P398 (moment-resisting joints), SCI P363 (section properties, weld tables).

[p8] C110 to C123: SS EN 1993-1-1, SS EN 1993-1-5 and SS EN 1993-1-8 with the Singapore NAs; SCI P358/P398 are used as the applicable connection guidance; BS 4-1 section properties from SCI P363.

[p9] Partial factors and materials

[p10] Standard resistance expressions (cited by number in the case sections)

[p11] C039 – Category B cover-plate splice, 457×191×67 UKB, S275 (UK NA)

[p12] Conclusion: the fixed splice passes every ULS and SLS (non-slip) check. Governing component: web bolts bearing on the 8.5 mm beam web, utilisation 0.91; next are SLS slip and ULS shear of the flange bolts (0.72).

[p13] Calculation sequence: section data and force split → detailing limits → flange splice (SLS slip, ULS shear, bearing, plate compression buckling, plate net tension, block tearing) → web splice (bolt-group forces with eccentricity, SLS slip, ULS shear, bearing in plates and beam web, web plates in bending + axial and shear) → conclusion.

[p14] Verification route and interpretations

[p15] Category B (EN 1993-1-8 3.4.1(1)b and Table 3.2): SLS Fv,Ed,ser ≤ Fs,Rd,ser; ULS Fv,Ed ≤ Fv,Rd and Fv,Ed ≤ Fb,Rd. Slip is permitted at ULS, so ULS is a bearing-type check.

[p16] Cover-plate splice model (SCI P398 beam-splice approach): compression flange plate as a compression member, tension flange plate as a tension member, web plates carry the shear, the web share of moment and axial force, plus the moment from the bolt-group eccentricity. No contact bearing between beam ends is credited.

[p17] Stated scope: the splice is near a restraint, so no additional strut-action moment is added (SCI P398). Sign relationships between N, M and V are not given, so the web components are combined at the corner bolt where they add (conservative).

[p18] Section (SCI P363): h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2 mm, A = 8550 mm², Iy = 29 400 cm⁴. All plates and beam elements ≤ 16 mm, so fy = 275, fu = 410 N/mm².

[p19] 1. Force distribution (prescribed model)

[p20] Af = 189.9 × 12.7 = 2412 mm² per flange; Aw = 8550 − 2 × 2412 = 3727 mm².

[p21] If = 2[b tf³/12 + Af((h − tf)/2)²] = 2[3.2 + 2412 × 220.35²] = 23 426 cm⁴; Iw = 29 400 − 23 426 = 5 974 cm⁴ (20.3 %).

[p22] 2. Detailing limits (EN 1993-1-8 Table 3.3, d0 = 22 mm)

[p23] Minima: e1, e2 ≥ 1.2d0 = 26.4 mm; p1 ≥ 2.2d0 = 48.4 mm; p2 ≥ 2.4d0 = 52.8 mm. Maximum compression pitch min(14t; 200 mm). Flange plate: e1 = 60, e2 = 30, p1 = 80, p2 = 120 and cross-joint 120 ≤ 14 × 12 = 168 mm, all OK. Web plates: e = 50, p = 85 and 120, cross-joint 140 ≤ 14 × 10 = 140 mm (at the limit), OK. Beam flange e2 = (189.9 − 120)/2 = 34.95 mm, OK. The 340 mm web plate fits within d = 407.6 mm.

[p24] 3. Flange splice (6 bolts per flange per half, single shear)

[p25] Fv,Rd = 0.6 × 800 × 245/1.25 = 94.1 kN (R1). Fp,C = 0.7 × 800 × 245 = 137.2 kN; Fs,Rd,ser = 1.0 × 1 × 0.5 × 137.2/1.10 = 62.4 kN (R3; μ = 0.5 Class A, EN 1993-1-8 Table 3.7).

[p26] Joint length 160 mm < 15d = 300 mm, so no long-joint reduction (EN 1993-1-8 3.8).

[p27] Bearing (R2): cover plate t = 12, e2 = 30 gives k1 = min(2.8 × 30/22 − 1.7; 1.4 × 120/22 − 1.7; 2.5) = 2.12; end bolt αb = 60/66 = 0.909, so Fb,Rd = 2.12 × 0.909 × 410 × 20 × 12/1.25 = 151.6 kN (inner bolt αb = 80/66 − 0.25 = 0.962, 160.4 kN). Beam flange t = 12.7, e2 = 34.95 gives k1 = 2.5, end Fb,Rd = 189.3 kN.

[p28] Flange plate compression: p1/t = 80/12 = 6.7 < 9ε = 9 × 0.924 = 8.3, so no buckling between bolts within a half; across the joint 120/12 = 10 > 8.3, so check with Lcr = 0.6 × 120 = 72 mm (EN 1993-1-8 Table 3.3 note 2, as prescribed). i = 12/√12 = 3.46 mm; λ̄ = (72/3.46)/(93.9 × 0.924) = 0.239; solid section, curve c, α = 0.49 (EN 1993-1-1 Table 6.2, 6.1); Φ = 0.538; χ = 0.980. Holes are filled, so gross area is used (EN 1993-1-1 6.2.4).

[p29] Note: 621.6 kN < Af fy = 663.2 kN, so per EN 1993-1-1 6.2.5(4) flange holes cannot be ignored in the beam's own net-section bending resistance at the splice (member check, outside this connection scope).

[p30] 4. Web splice (6 bolts per half, double shear, two 10 mm plates)

[p31] Elastic group about its centroid (prescribed): Σr² = 6 × 42.5² + 4 × 120² = 68 438 mm². Corner bolt (x = 42.5, y = 120 mm):

[p32] ULS: Fh = 57.5 × 10⁶ × 120/68 438 + 65.4/6 = 100.8 + 10.9 = 111.7 kN; Fv = 57.5 × 10⁶ × 42.5/68 438 + 150/6 = 35.7 + 25.0 = 60.7 kN; FR = √(111.7² + 60.7²) = 127.2 kN.

[p33] SLS: Fh = 67.1 + 7.3 = 74.4 kN; Fv = 23.8 + 16.7 = 40.4 kN; FR,ser = 84.7 kN.

[p34] Bearing (R2) with resolved components and SCI P358 elliptical interaction (Fh/Fb,hor)² + (Fv/Fb,ver)² ≤ 1. Beam web t = 8.5: e1 to butt face = 70 mm gives αb = min(1.06; 1.04; 1.95; 1.0) = 1.0, k1 = 2.5 both directions, Fb,Rd = 2.5 × 1.0 × 410 × 20 × 8.5/1.25 = 139.4 kN. Each web plate t = 10: e = 50 mm gives αb = 50/66 = 0.758, k1 = 2.5, Fb,Rd = 124.2 kN per plate, carrying FR/2.

[p35] Web plates: gross Wel = 2 × 10 × 340²/6 = 385 333 mm³; at the inner bolt line (70 mm from joint), M = 40.6 + 150 × 0.070 = 51.1 kNm on the net section, Inet = 2[10 × 340³/12 − 2 × 22 × 10 × 120² − 3 × 10 × 22³/12] = 5278 cm⁴, Wnet = 310 479 mm³, Anet = 2(3400 − 660) = 5480 mm². The tension-zone check of EN 1993-1-1 6.2.5(5) (459.6 < 467.5 kN) means holes must be deducted.

[p36] VEd/Vpl,Rd = 0.14 < 0.5, so no shear reduction of plate bending resistance (EN 1993-1-1 6.2.8(2)).

[p37] Component conclusions: flange bolts (slip 0.72, shear 0.72), flange cover plates (buckling 0.69, net tension 0.58, block tearing 0.40), web bolts (slip 0.68, shear 0.68, bearing on beam web 0.91), web cover plates (0.64) all satisfy Category B at SLS and resistance at ULS. Out of scope as stated: strut-action moment, beam member resistance.

[p38] C041 – Welded one-sided beam-to-column joint, 305×165×46 UKB to 533×210×82 UKB, S275 (UK NA)

[p39] Conclusion: the unstiffened column fails in both the tension zone (405 kN < 577 kN) and the compression zone (331 kN < 577 kN), so stiffeners are required; with the fixed stiffeners every checked component passes. Governing: tension stiffeners (0.93) and their web anchorage (0.90). Column web panel shear passes unstiffened (0.74). Stiffened joint Mj,Rd = 182 kNm ≥ 170 kNm.

[p40] Calculation sequence: flange force from moment → beam compression component → unstiffened column tension zone (web, flange) → unstiffened compression zone (web) → web panel shear → tension stiffeners (net tension, web anchorage) → compression stiffeners (bearing, class, buckling) → joint resistance.

[p41] Route and interpretations

[p42] Component method of EN 1993-1-8 6.2.6, with SCI P398 stiffener practice. Welded joint: lever arm z = hb − tfb (EN 1993-1-8 6.2.7.1, Fig. 6.15), flange force F = M/z.

[p43] One-sided joint: β = 1.0 (EN 1993-1-8 5.3(8), Table 5.4), so ω = ω1 (Table 6.3).

[p44] No column axial or bending stress at the zone (stated), so kwc = 1.0 (6.2.6.2(2)). Column flanges are restrained in position, which validates the web-crushing model and the pin-ended stiffener buckling model.

[p45] Column shears are not supplied, so they are taken as zero in Eq (5.3). Stiffener weld sizes are not supplied: the welds are an unresolved input and only the required weld force is stated.

[p46] Sections (SCI P363): beam h = 306.6, b = 165.7, tw = 6.7, tf = 11.8, r = 8.9 mm, Wpl,y = 720 cm³. Column h = 528.3, b = 208.8, tw = 9.6, tf = 13.2, r = 12.7 mm, A = 105 cm², dwc = 476.5 mm. All elements ≤ 16 mm, so fy = 275 N/mm²; ε = 0.924.

[p47] 1. Design flange force and beam component

[p48] z = 306.6 − 11.8 = 294.8 mm; F = 170 × 10³/294.8 = 576.7 kN (tension top, compression bottom).

[p49] Beam shear: Av = 5870 − 2 × 165.7 × 11.8 + (6.7 + 2 × 8.9)11.8 = 2249 mm²; Vpl,Rd = 2249 × 275/√3 = 357.0 kN; 57/357 = 0.16 < 0.5, so no shear reduction (EN 1993-1-1 6.2.6, 6.2.8).

[p50] Beam flange and web in compression (6.2.6.7, Eq 6.21): Fc,fb,Rd = Mc,Rd/(h − tfb) = (720 × 275 × 10⁻³)/0.2948 = 198.0/0.2948 = 671.6 kN ≥ 576.7 kN, utilisation 0.86 OK.

[p51] 2. Unstiffened column components

[p52] Avc = A − 2btf + (tw + 2r)tf = 10 500 − 5512 + 35.0 × 13.2 = 5450 mm² ≥ ηhwtw = 4818 mm² (EN 1993-1-1 6.2.6(3)a, η = 1.0 UK NA).

[p53] Effective width, welded joint (6.2.6.2 Eq 6.10; 6.2.6.3 Eq 6.16): ab = 10/√2 = 7.07 mm; beff,c,wc = beff,t,wc = tfb + 2√2 ab + 5(tfc + rc) = 11.8 + 20.0 + 5 × 25.9 = 161.3 mm.

[p54] ω1 = 1/√[1 + 1.3(beff twc/Avc)²] = 1/√[1 + 1.3(161.3 × 9.6/5450)²] = 0.951 (Table 6.3).

[p55] Web plate slenderness (Eq 6.13c): λ̄p = 0.932√(161.3 × 476.5 × 275/(210 000 × 9.6²)) = 0.974 > 0.72, so ρ = (0.974 − 0.2)/0.974² = 0.816 (Eq 6.13b).

[p56] Column flange, welded (6.2.6.4.3 with 4.10, Eqs 4.6, 4.7): k = (tfc/tfb)(fy,fc/fy,fb) = 1.12, limited to 1.0; beff,b,fc = twc + 2s + 7k tfc = 9.6 + 25.4 + 92.4 = 127.4 mm ≥ (fy,b/fu,b)bb = 0.671 × 165.7 = 111.1 mm, so the 4.10 width criterion is met.

[p57] Both the tension and the compression zones need stiffening; the panel needs none.

[p58] 3. Tension stiffeners (pair, partial depth, 90 × 15 mm, 225 mm long, 15 mm chamfers)

[p59] Conservative route: the stiffener pair carries the full flange force, with no credit for the unstiffened web or flange.

[p60] If only the excess over the unstiffened resistance is assigned (576.7 − 405.1 = 171.6 kN), utilisation drops to 0.28. Required stiffener-to-flange weld (unresolved, not given): 288.4 kN per stiffener over 2 × 75 mm of transverse fillet means a ≥ 288.4 × 10³/(150 × 1.225 × 222.8) = 7.0 mm throat (R6, R8).

[p61] 4. Compression stiffeners (pair, full depth, 80 × 10 mm, 15 mm chamfers)

[p62] Bearing at the loaded flange: the stiffener net area acts with the unstiffened web, so the stiffener is designed for the excess force (SCI P398 stiffener practice). As,net = 2(80 − 15) × 10 = 1300 mm²; Fsc,Rd = 1300 × 275 = 357.5 kN.

[p63] Outstand: c/t = 80/10 = 8.0 ≤ 9ε = 8.3, Class 1 (EN 1993-1-1 Table 5.2). Torsional buckling: (t/b)² = 0.0156 ≥ 5.3fy/E = 0.0069, OK (EN 1993-1-5 9.2.1(8)).

[p64] Buckling (EN 1993-1-5 9.1(2) and 9.4): cruciform of the stiffeners plus web strip 15εtw = 133.1 mm each side, so A = 1600 + 276.2 × 9.6 = 4252 mm², I = 10 × 169.6³/12 + 266.2 × 9.6³/12 = 408.5 cm⁴, i = 31.0 mm. Prescribed l = 528.3 − 2 × 13.2 = 501.9 mm; λ̄ = (501.9/31.0)/86.8 = 0.187 ≤ 0.2, so χ = 1.0 (curve c, EN 1993-1-1 6.3.1.2).

[p65] Note: the stiffener net area alone (357.5 kN) cannot carry the full 576.7 kN; the web contribution must be relied on. Compression stiffeners should be fitted for bearing or welded for the 246 kN excess (weld size not supplied).

[p66] 5. Joint moment resistance with the fixed stiffeners

[p67] Mj,Rd = z × min(618.8; 688.0; 778.7/β; 671.6) = 0.2948 × 618.8 = 182.4 kNm ≥ MEd = 170 kNm (0.93) OK.

[p68] Component conclusions: unstiffened column tension zone and compression zone fail; web panel OK (0.74). Tension stiffeners OK (0.93); compression stiffeners OK (bearing 0.69, buckling 0.49); beam compression component OK (0.86). Stiffener welds and beam-flange weld strength are outside the supplied data (the 10 mm weld was used only for beff).

[p69] C110 – Tension rod Ø50 to plate, two weld options, S275 (SG NA)

[p70] Conclusion: the rod gross section (0.37) and both weld arrangements pass. Option 1 flare-bevel welds: 0.82 by the directional method (0.90 by the simplified method). Option 2 slotted-rod fillet welds: 0.90. A supplementary note flags the slotted rod's reduced section (0.95), which lies outside the stated scope.

[p71] Calculation sequence: rod gross tension under 200 kN → weld action 2 × 200 = 400 kN → Option 1 (throat, eccentric moment, stresses on the throat, directional and simplified checks) → Option 2 (concentric longitudinal fillets) → detailing limits → conclusion.

[p72] Route and interpretations

[p73] Rod: EN 1993-1-1 6.2.3 with the specified fy = 275 N/mm² (stated, although a 50 mm product would otherwise take a lower fy).

[p74] Welds: matching S275 metal, fu = 410 N/mm², βw = 0.85 (EN 1993-1-8 Table 4.1). Weld design action NEd,w = 2 × 200 = 400 kN, as prescribed.

[p75] Option 1: flare-bevel groove welds on a solid bar (EN 1993-1-8 4.3.6, Fig. 4.4), designed with fillet-weld resistance rules (4.5.3) on the specified conservative throat a = 3R/8 = 9.375 mm. Procedure qualification for that throat is outside scope (stated).

[p76] Option 1 eccentricity e = R = 25 mm between the rod axis and the weld plane produces M = 400 × 25 = 10 000 kNmm. It is resisted elastically by the two 150 mm runs as transverse line forces varying linearly along the runs (EN 1993-1-8 4.9(1), elastic distribution).

[p77] 1. Rod gross section

[p78] A = π × 25² = 1963.5 mm²; Npl,Rd = A fy/γM0 = 1963.5 × 275/1.0 = 540.0 kN ≥ 200 kN, utilisation 0.37 OK. Even under the amplified 400 kN it would be 0.74.

[p79] 2. Option 1 – eccentric flare-bevel groove welds (2 runs × 150 mm, a = 9.375 mm)

[p80] Longitudinal force per unit length: qL = 400 × 10³/(2 × 150) = 1333.3 N/mm.

[p81] Elastic line modulus of the two runs about the transverse axis: Zw = 2L²/6 = 2 × 150²/6 = 7500 mm². Peak transverse force at the run ends: qT = M/Zw = 10 000 × 10³/7500 = 1333.3 N/mm.

[p82] qT at 45° to the throat plane (prescribed): σ⊥ = τ⊥ = qT sin45°/a = 1333.3 × 0.707/9.375 = 100.6 N/mm². τ∥ = qL/a = 1333.3/9.375 = 142.2 N/mm².

[p83] Without the eccentric moment the utilisation would be only 0.64, so the R eccentricity governs Option 1.

[p84] 3. Option 2 – slotted rod, 4 longitudinal fillet runs × 100 mm, a = 5 mm

[p85] The layout is symmetric about the plate (prescribed), so the action is concentric and each run carries an equal longitudinal shear.

[p86] 4. Detailing

[p87] Effective lengths 150 mm and 100 mm ≥ max(30 mm; 6a) (EN 1993-1-8 4.5.1(2)) and ≤ 150a, so there is no long-joint reduction (4.11).

[p88] Supplementary note (outside stated scope): in Option 2 a 25 mm through-slot (taken equal to the plate thickness) leaves 1963.5 − 1195.8 = 767.7 mm² of rod. Npl = 767.7 × 275 = 211.1 kN ≥ 200 kN (0.95). It passes, but with little margin; the designer should confirm the slot width and this section.

[p89] Component conclusions: rod gross section OK (0.37); Option 1 weld OK (0.82 directional, 0.90 simplified); Option 2 weld OK (0.90). Both options are adequate for the doubled weld action; the 25 mm plate itself was not specified and is not checked.

[p90] C111 – Rod and turnbuckle assembly: connecting plate, single M24 bolt, skewed attachment welds (SG NA)

[p91] Conclusion: all checks pass for 80 kN. Governing: M24 bolt shear, utilisation 0.59. Bearing is capped by the single-lap rule (0.45), the plate is lightly loaded (0.17 to 0.36) and the skewed welds have 0.18. Turnbuckle rating, threaded rod and the supporting member are outside scope (stated).

[p92] Calculation sequence: bolt shear → bearing in the connecting plate (with single-lap cap) → plate gross and net tension → block tearing (tear-out) → weld throats for 60°/120° skewed joints → directional transverse resistances and load sharing → conclusion.

[p93] Route and interpretations

[p94] Single bolt in single shear connecting two 15 mm S275 plates: a single-lap joint with one bolt row, so the bearing cap Fb,Rd ≤ 1.5 fu d t/γM2 applies and washers are required under head and nut (EN 1993-1-8 3.6.1(10)).

[p95] Plate: 120 mm wide, hole d0 = 26 mm centred (e2 = 60 mm), e1 = 60 mm; t = 15 ≤ 16 mm, so fy = 275 and fu = 410 N/mm².

[p96] Welds: fusion-face angles of 60° and 120° are within the fillet-weld range (EN 1993-1-8 4.3.2.1(1)). Throat is the height of the largest inscribed isosceles triangle (4.5.2(1), Fig. 4.3): a = s cos(ψ/2).

[p97] Unresolved input: the hole position in the support plate is not given. Its bearing passes provided k1αb ≥ 80/(410 × 24 × 15/1.25 × 10⁻³) = 0.678, for example with e1 ≥ 60 mm and e2 ≥ 40 mm as in the connecting plate. Table 3.3 minimum distances alone (1.2d0 = 31.2 mm) would give only 78.4 kN.

[p98] 1. Bolt and connecting plate

[p99] Detailing: e1 = e2 = 60 mm ≥ 1.2d0 = 31.2 mm (EN 1993-1-8 Table 3.3), OK.

[p100] 2. Support attachment welds (two segments, 10 mm legs, 120 mm each, matching S275)

[p101] Transverse directional resistance per unit length (R8, derived from Eq 4.1): q = K a fvw,d with K = √3/√(1 + 2cos²θ), fvw,d = 222.8 N/mm². The σ⊥ limit of 0.9fu/γM2 = 295.2 N/mm² is checked at that capacity.

[p102] Sharing by transverse resistance (prescribed): upper takes 80 × 253.6/442.7 = 45.8 kN, lower takes 34.2 kN; each segment is at 0.18.

[p103] Group: ΣFw,Rd = 253.6 + 189.0 = 442.7 kN ≥ 80 kN, utilisation 0.18 OK.

[p104] Simplified cross-check (R6): (8.66 + 5.00) × 222.8 × 120 = 365.2 kN, utilisation 0.22 OK.

[p105] Component conclusions: bolt shear OK (0.59, governs); bearing OK (0.45, single-lap cap); connecting plate tension OK (0.17); tear-out OK (0.36); attachment welds OK (0.18). Support-plate bearing depends on its unsupplied hole edge distances (requirement stated above).

[p106] C112 – Stiffened extended fin plate: classification, L-section moment, welds (SG NA)

[p107] Conclusion: the revised detail passes. The stiffener converts a long fin plate (zp = 137.4 mm > 66.7 mm) into a short one (50 mm ≤ 66.7 mm). The nominal L section reaches first yield at Mel = 5.05 kNm against MEd = 5.00 kNm (utilisation 0.99, marginal). The welds are lightly loaded (0.28 to 0.44). Bolt group and overall beam resistance are outside scope (stated).

[p108] Calculation sequence: SCI P358 short/long classification before and after stiffening → local design moment → L-section element classes → elastic L-section properties and first-yield moment (plastic as supplementary) → stiffener-to-fin-plate weld → primary attachment welds → conclusion.

[p109] Route and interpretations

[p110] Classification uses SCI P358 (fin plates): short if zp ≤ tp/0.15. A long fin plate needs a lateral-torsional buckling check of the plate; a short one does not.

[p111] Local nominal moment: MEd = VEd × zp,eff = 100 × 0.050 = 5.00 kNm, with the effective support-to-bolt-line distance 50 mm after stiffening. The required resistance is first yield of the elastic L, Mel = fy Wel,min (EN 1993-1-1 6.2.5(2), Eq 6.14). Bending is taken about the geometric axis parallel to the stiffener, as a restrained nominal model.

[p112] L geometry adopted (literal reading of the fixed data): stiffener 100 × 12 mm projecting 100 mm from the fin-plate face; fin-plate leg 10 mm thick, 72.4 mm clear below the stiffener plus the 12 mm strip beside it (10 × 84.4 mm). The rectangles touch along the 12 mm common face without overlap. Sensitivity: if the 10 × 12 strip is excluded (leg 72.4 mm only), Mel = 4.99 kNm and utilisation becomes 1.002, so the criterion is satisfied only on the literal geometry.

[p113] Welds: matching S275, a = 5.6 mm, fvw,d = 222.8 N/mm² (R6). The internal side weld is not counted (stated). Primary attachment: two equal 100 mm runs, 446 mm apart, share V equally; moment arm = stiffener projection 100 mm (prescribed).

[p114] Materials: fin plate 10 mm and stiffener 12 mm S275, fy = 275 N/mm², ε = 0.924. The S355 UB 457×152×67 support is not checked locally (outside scope).

[p115] 1. Fin plate classification (SCI P358)

[p116] 2. L-section element classes (EN 1993-1-1 Table 5.2, outstands)

[p117] Stiffener outstand c/t = 100/12 = 8.33 > 9ε = 8.32 but ≤ 10ε = 9.24, so Class 2 (if in compression). Fin-plate leg c/t = 72.4/10 = 7.24 ≤ 8.32, Class 1. Section Class 2, so both elastic and plastic resistances are valid.

[p118] 3. Local nominal moment resistance

[p119] A = 10 × 84.4 + 100 × 12 = 844 + 1200 = 2044 mm².

[p120] Centroid from the leg tip: ȳ = (844 × 42.2 + 1200 × 78.4)/2044 = 63.45 mm.

[p121] I = 10 × 84.4³/12 + 844 × 21.25² + 100 × 12³/12 + 1200 × 14.95² = 116.47 × 10⁴ mm⁴.

[p122] Wel,min = I/63.45 = 18 356 mm³ (leg tip); Wel,top = I/20.95 = 55 602 mm³.

[p123] The shape factor Wpl/Wel = 1.82 shows that substantial reserve exists beyond first yield, but only the elastic criterion is used for acceptance.

[p124] 4. Welds (a = 5.6 mm, Fw,Rd = 5.6 × 222.8 = 1247.6 N/mm)

[p125] Effective lengths 100 and 290 mm ≥ max(30; 6a = 34) mm (EN 1993-1-8 4.5.1(2)), so they are valid.

[p126] Component conclusions: classification changes from long to short (no plate LTB check needed); L-section first-yield moment satisfied (0.99) on the literal L geometry, with Mpl = 9.16 kNm as supplementary information; stiffener-to-fin-plate weld OK (0.28; 0.40 with moment); attachment welds OK (0.44).

[p127] C114 – Hybrid splice UB 533×210×92 S355: welded top flange, bolted web and bottom flange (SG NA)

[p128] Conclusion: all developed bolted components pass. Governing: slip of the most-loaded web corner bolt at ULS (utilisation 0.70). Flange bolts slip at 0.35; bearing at 0.26 or less; tension flange and cover plate at 0.17; web plate at 0.24 or less. Upper-flange weld and joint classification are outside scope (stated).

[p129] Calculation sequence: section data → moment split by second moments → flange force → flange bolts (ULS slip, bearing) → perforated tension flange and cover plate (holes criterion, Nnet,Rd, block tearing) → web bolt group (eccentric moment, corner bolt slip, bearing) → web splice plate (shear gross and net, block tearing, bending) → conclusion.

[p130] Route and interpretations

[p131] Slip checked at ULS: Category C (EN 1993-1-8 3.4.1(1)c, Table 3.2): Fv,Ed ≤ Fs,Rd, Fv,Ed ≤ Fb,Rd and ΣFv,Ed ≤ Nnet,Rd = Anet fy/γM0 (EN 1993-1-1 6.2.3(4)). Fs,Rd uses γM3 = 1.25 and n = 1 (one friction interface, stated).

[p132] Hybrid action: load sharing between the welded top flange and the slip-resistant bolts is permitted only because bolts are Category C and final tightening follows welding (EN 1993-1-8 3.9.3(1)). This sequence is a mandatory site requirement.

[p133] Prescribed model: M shared by elastic second moments; N = 0; the web takes all V; web bolts act elastically about their centroid under V and Mw + Ve.

[p134] Section (SCI P363): h = 533.1, b = 209.3, tw = 10.1, tf = 15.6, r = 12.7 mm, A = 117 cm², Iy = 55 200 cm⁴. All parts ≤ 16 mm: fy = 355, fu = 470 N/mm².

[p135] Geometry: flange bolts 4 rows × 2 per side, gauge = 209.3 − 2 × 50 = 109.3 mm, e1 = e2 = 50, p1 = 80 mm. Web bolts 5 × 2 per side, inner column 55 mm from the joint (110 across), group centroid e = 55 + 40 = 95 mm; plate 440 × 12 × 370 mm long; beam-web end distance 50 mm.

[p136] 1. Action distribution

[p137] If = 2[209.3 × 15.6³/12 + 3265.1 × 258.75²] = 43 734 cm⁴; Iw = 55 200 − 43 734 = 11 466 cm⁴ (20.8 %). Mf = 100 × 0.792 = 79.2 kNm; Mw = 20.8 kNm. Bottom-flange tension Ff = 79.2/(0.5331 − 0.0156) = 153.1 kN. Web group moment = 20.8 + 100 × 0.095 = 30.3 kNm.

[p138] 2. Bottom flange bolts and perforated tension flange

[p139] Fs,Rd = ks n μ Fp,C/γM3 = 1.0 × 1 × 0.5 × 137.2/1.25 = 54.9 kN (R3). Bearing (R2): e1 = 50 gives αb = 0.758; e2 = 50 gives k1 = min(4.66; 5.26; 2.5) = 2.5. Holes criterion (EN 1993-1-1 6.2.5(4)): Af,net 0.9fu/γM2 = 0.9 × 2578.7 × 470/1.10 = 991.6 kN < Af fy/γM0 = 1159.1 kN. Holes in the tension flange therefore cannot be ignored in the beam's net-section bending resistance (effective flange area 2793 mm²); this is far from critical at M = 100 kNm.

[p140] Joint length 240 mm < 15d = 300 mm, so no long-joint reduction (EN 1993-1-8 3.8).

[p141] 3. Web bolt group (10 bolts per side, n = 1)

[p142] Σr² = 10 × 40² + 4(160² + 80²) = 144 000 mm². Corner bolt (40, 160): Fh = 30.27 × 10⁶ × 160/144 000 = 33.6 kN; Fv = 30.27 × 10⁶ × 40/144 000 + 100/10 = 8.4 + 10.0 = 18.4 kN; FR = 38.3 kN.

[p143] Bearing values (R2), with SCI P358 elliptical interaction: beam web 10.1 mm: horizontal Fb = 2.5 × 0.758 × 470 × 20 × 10.1/1.25 = 143.8 kN (e1 = 50 to beam end); vertical Fb = 182.7 kN (αb = 80/66 − 0.25 = 0.962, no free edge; the 15 mm access hole lies outside the bolt columns). Plate 12 mm: horizontal 170.9 kN (e1 = 50), vertical 205.1 kN (e1 = 60).

[p144] The vertical bolt span of 320 mm slightly exceeds 15d; βLf = 1 − 20/4000 = 0.995 would apply to Fv,Rd only (EN 1993-1-8 3.8), which is negligible and does not affect the slip check.

[p145] 4. Web splice resistance (12 mm S355 plate, 440 mm deep)

[p146] VEd/Vpl,Rd = 0.09 < 0.5, so there is no bending–shear interaction (EN 1993-1-1 6.2.8(2)).

[p147] Component conclusions: action distribution as prescribed; flange bolts slip-resistant at ULS (0.35); web bolts slip-resistant at ULS (0.70, governing); bearing OK (≤ 0.26); perforated tension flange and cover plate OK (0.17), with holes to be deducted in member bending; web splice plate OK (≤ 0.24). Welding must be completed before final bolt tightening (EN 1993-1-8 3.9.3).

[p148] C115 – Double fin plate, UB 610×229×113 to UB 610×229×113, S355, V = 300 kN (SG NA)

[p149] Conclusion: every component check passes. Governing: eccentric bolt-group shear (0.53 per assembly), then the C-shaped attachment weld (0.50). Bearing is 0.37 or less, plate shear 0.20 or less, the long-plate LTB check 0.14 and the local web shear–bending check 0.38. A detailing note on plate thickness and ductility is flagged. Member design and stiffness classification are outside scope (stated).

[p150] Calculation sequence: geometry (derived upper end distance) → per-assembly action → bolt group shear (eccentric) → directional bearing in plate and web → plate gross shear, net shear, block tearing → short/long classification and long-plate LTB → local secondary web shear and bending interaction → C-shaped weld group → conclusion.

[p151] Route and interpretations

[p152] SCI P358 fin-plate method with EN 1993-1-8 resistances. Each assembly carries VEd = 300/2 = 150 kN with six bolts in single shear, eccentricity z = 120 mm (support line to bolt line).

[p153] Derived upper end distance: 430 − 50 − 5 × 60 = 80 mm. The governing bottom end distance is e1 = 50 mm and the horizontal edge is e2 = 50 mm. Plate and web are ≤ 16 mm S355: fy = 355, fu = 470 N/mm².

[p154] Secondary web (SCI P363: h = 607.6, b = 228.2, tw = 11.1, tf = 17.3, r = 12.7 mm, A = 144 cm²). Web vertical end distance taken as 50 mm (minimum stated, conservative).

[p155] Local web check: the secondary web carries the full 300 kN through both assemblies, with the bolt-group moment 300 × 0.12 = 36 kNm on a local web strip of the plate depth (430 mm) with six holes. This is conservative for an unnotched beam.

[p156] C weld: each of two equal groups carries 150 kN at the prescribed e = 175 mm. The force line is assumed on the return side of the centroid, which is the worst case (return-tip components add).

[p157] 1. Bolt group (per assembly, single line n1 = 6, p1 = 60, z = 120 mm)

[p158] α = 0 (single line), β = 6z/[n1(n1 + 1)p1] = 6 × 120/(6 × 7 × 60) = 0.286 (SCI P358 Check 2).

[p159] Bearing directional values (R2), plate t = 12: vertical αb = min(50/66; 60/66 − 0.25; 1.70; 1) = 0.659, k1 = min(2.8 × 50/22 − 1.7; 2.5) = 2.5, Fb,ver = 148.7 kN. Horizontal αb = 50/66 = 0.758, k1 = min(4.66; 1.4 × 60/22 − 1.7 = 2.12; 2.5) = 2.12, Fb,hor = 144.8 kN. Web t = 11.1: Fb,ver = 137.5 kN, Fb,hor = 133.9 kN.

[p160] Elastic cross-check: M = 18 kNm, Σy² = 63 000 mm², top bolt Fh = 42.9 kN, Fv = 25.0 kN, FR = 49.6 kN = 0.53 Fv,Rd, consistent.

[p161] 2. Fin plate (12 mm, 430 deep)

[p162] EC3 cross-check of LTB: cantilever plate Mcr = 4.013√(EIz GIt)/zp = 540 kNm, λ̄LT = 0.49, curve d χLT = 0.78, giving VRd = 858 kN (0.17), also OK. The primary member is laterally restrained at the joint (stated), as the long-plate model assumes.

[p163] 3. Local secondary web shear and bending interaction (V = 300 kN, M = 36 kNm)

[p164] 4. C-shaped attachment weld (per group: 150 kN, e = 175 mm, a = 3.5 mm, S355)

[p165] Lines: L = 543 + 2 × 64.1 = 671.2 mm; x̄ = b²/L = 6.12 mm; ȳ = 271.5 mm.

[p166] Ip = d³/12 + 2b(d/2)² + d x̄² + 2[b³/12 + b(b/2 − x̄)²] = 22.94 × 10⁶ mm³; M = 150 × 175 = 26.25 kNm.

[p167] Return tip (64.1, 543): q = √[(M × 271.5/Ip)² + (V/L + M × 57.98/Ip)²] = √[310.6² + (223.5 + 66.3)²] = 424.8 N/mm.

[p168] Fw,Rd = a fvw,d = 3.5 × 241.2 = 844.2 N/mm (R6), so utilisation = 424.8/844.2 = 0.50 OK.

[p169] Detailing notes: EN 1993-1-8 Table 3.3 minima are met (e1 = 50, e2 = 50 ≥ 26.4 mm; p1 = 60 ≥ 48.4 mm). SCI P358 rotation-capacity guidance limits fin-plate (or web) thickness to about 0.42d = 8.4 mm for S355 with M20. The fixed 12 mm plate and 11.1 mm web exceed this, so adequate rotation capacity is not demonstrated by the P358 rule. This is flagged for the designer; it is not one of the stated numerical checks.

[p170] Component conclusions: bolt group shear OK (0.53, governing); bearing in plate (0.34) and web (0.37) OK; plate gross, net and block shear OK (≤ 0.20); long-plate LTB OK (0.14); local web shear–bending OK (0.38); C-weld OK (0.50).

[p171] C116 – Equal-depth moment joint, UB 610×229×125 S355 both sides, V = 400 kN, M = 400 kNm per side (SG NA)

[p172] Conclusion: all component checks pass. Governing: eccentric bolt-group shear (0.86), then the lower-flange PPBW (0.73 by the directional method) and the C-shaped attachment weld (0.52). Bearing 0.51 or less, plate shear 0.39 or less, secondary web shear 0.28, flange force 0.44.

[p173] Calculation sequence: geometry (derived lower end distance) → bolt group shear → directional bearing in plate and web → plate gross, net and block shear → secondary web shear → flange force from moment → lower-flange PPBW (upper CPBW by rule) → C-shaped weld → conclusion.

[p174] Route and interpretations

[p175] The fin plate and its bolts carry the full 400 kN shear; the 400 kNm moment is carried by the flanges as a couple (stated). SCI P358 fin-plate method for the shear path, EN 1993-1-8 4.7 for the flange welds.

[p176] Derived lower end distance: 500 − 70 − 6 × 60 = 70 mm. z = 80 mm ≤ tp/0.15 = 100 mm, so the plate is short (no LTB check), and hp = 500 ≥ 2.73z = 218 mm, so no plate bending check (SCI P358).

[p177] Moment sense: the full-penetration weld is specified at the top and the partial-penetration weld at the bottom, consistent with a hogging support moment: top flange in tension, bottom flange in compression. The PPBW is therefore in transverse compression with no root-opening eccentricity (EN 1993-1-8 4.12(2) not triggered). If the moment could reverse, the PPBW would need an eccentric tension check; this is not supplied.

[p178] Section (SCI P363): h = 612.2, b = 229.0, tw = 11.9, tf = 19.6, r = 12.7 mm, A = 159 cm², Wpl,y = 3680 cm³. Section fy taken from the thickest element (tf = 19.6 > 16): 345 N/mm². Plate 15 mm S355: fy = 355; fu = 470 N/mm².

[p179] 1. Bolt group and bearing (n = 7, p1 = 60, z = 80 mm)

[p180] β = 6z/[n(n + 1)p1] = 480/3360 = 0.143, so βn = 1.00 (SCI P358). Bearing (R2): plate t = 15: vertical αb = min(70/66; 60/66 − 0.25; 1.70; 1) = 0.659, k1 = min(2.8 × 60/22 − 1.7; 2.5) = 2.5, Fb,ver = 185.9 kN; horizontal αb = 60/66 = 0.909, k1 = min(7.21; 1.4 × 60/22 − 1.7 = 2.12; 2.5) = 2.12, Fb,hor = 217.2 kN. Web t = 11.9: Fb,ver = 147.5 kN, Fb,hor = 172.3 kN.

[p181] Elastic cross-check: M = 32 kNm, Σy² = 100 800 mm², top bolt Fh = 57.1 kN, Fv = 57.1 kN, FR = 80.8 kN = 0.86 Fv,Rd.

[p182] 2. Plate shear (15 × 500 mm)

[p183] 3. Secondary beam web and flange force

[p184] VEd/Vpl,Rd = 0.26 < 0.5, so no moment–shear interaction (EN 1993-1-1 6.2.8(2)); Mc,Rd = 3680 × 345 × 10⁻³ = 1269.6 kNm ≥ 400 kNm.

[p185] 4. Flange welds

[p186] Upper flange full-penetration butt weld, matching: resistance equals that of the flange, 1548.5 kN ≥ 675.0 kN (EN 1993-1-8 4.7.1).

[p187] Lower flange PPBW: a = 12 mm (groove ≥ 60°, so the full preparation depth is credited; EN 1993-1-8 4.7.2 with 4.5.2), L = 229 mm. The force is normal to the throat plane: σ⊥ = 675.0 × 10³/(12 × 229) = 245.6 N/mm², τ = 0.

[p188] The simplified method (R6: 12 × 229 × 241.2 = 662.8 kN) would give 1.02; it is a conservative bound that ignores the normal-stress orientation, so the directional method is adopted as the verification route for this butt weld.

[p189] 5. C-shaped attachment weld (each group 200 kN, e = 162.62 mm, a = 4.2 mm, S355)

[p190] Credited lines: vertical 15 to 558 mm (543 mm); returns 15 to 88.55 mm (73.55 mm each); L = 690.1 mm; x̄ = 11.04 mm, ȳ = 286.5 mm; Ip = 25.79 × 10⁶ mm³. M = 200 × 162.62 = 32.52 kNm.

[p191] Return tip (88.55; 0): qh = M × 286.5/Ip = 361.3 N/mm; qv = 200 × 10³/690.1 + M × 77.5/Ip = 289.8 + 97.8 = 387.6 N/mm; q = 529.8 N/mm.

[p192] Fw,Rd = 4.2 × 241.2 = 1013.1 N/mm, so utilisation = 0.52 OK.

[p193] Component conclusions: bolt group shear OK (0.86, governing); bearing in plate and web OK (0.40, 0.51); plate gross, net and block shear OK (≤ 0.38); secondary web shear OK (0.28); flange force OK (0.44); lower-flange PPBW OK in compression (0.73); upper CPBW full strength; C-weld OK (0.52).

[p194] C117 – Unequal-depth moment joint with bottom connecting plate, UB 356×171×67 to UB 533×210×92, S355 (SG NA)

[p195] Conclusion: all component checks pass. Governing: eccentric bolt-group shear (0.68), then web bearing (0.58). Lower-flange PPBW 0.41, C-weld 0.34, flange force 0.30, local web shear with access cut-outs 0.21. The bottom connecting plate outstand is Class 1.

[p196] Calculation sequence: geometry (derived lower end distance) → bolt group shear → directional bearing → plate gross, net and block shear (short plate) → local secondary web shear with 25 mm cut-outs → flange force → lower-flange PPBW → bottom connecting plate classification → C-shaped weld → conclusion.

[p197] Route and interpretations

[p198] Same route as C116: the fin plate carries the shear on the assessed side (100 kN), and the flanges carry the 100 kNm as a couple. Full-penetration weld top, PPBW bottom, interpreted as a hogging moment with the PPBW in transverse compression.

[p199] Derived lower end distance: 220 − 50 − 2 × 60 = 50 mm; e2 = 50 mm; z = 65 mm ≤ tp/0.15 = 80 mm, so the plate is short. hp = 220 ≥ 2.73z = 177.4 mm, so no plate bending check (SCI P358).

[p200] Local web: the 25 mm access cut-outs at both flange roots remove web from the shear area at the joint, so local shear uses (hw − 2 × 25)tw.

[p201] Bottom connecting plate: same thickness and outstand as the secondary flange (stated), so it is classified as a rolled-section compression outstand c = (b − tw − 2r)/2 (EN 1993-1-1 Table 5.2).

[p202] Section (SCI P363): h = 363.4, b = 173.2, tw = 9.1, tf = 15.7, r = 10.2 mm, A = 85.5 cm², Wpl,y = 1210 cm³. All ≤ 16 mm: fy = 355, fu = 470 N/mm²; ε = 0.814.

[p203] 1. Bolt group and bearing (n = 3, p1 = 60, z = 65 mm)

[p204] β = 6 × 65/(3 × 4 × 60) = 0.542, βn = 1.625 (SCI P358). Plate t = 12: Fb,ver = 2.5 × 0.659 × 470 × 20 × 12/1.25 = 148.7 kN; Fb,hor = 2.12 × 0.758 × 470 × 20 × 12/1.25 = 144.8 kN. Web t = 9.1: Fb,ver = 112.8 kN, Fb,hor = 109.8 kN (R2; αb,ver = min(50/66; 60/66 − 0.25) = 0.659; k1,hor = 1.4 × 60/22 − 1.7 = 2.12).

[p205] Elastic cross-check: M = 6.5 kNm, Σy² = 7200 mm², Fh = 54.2 kN, Fv = 33.3 kN, FR = 63.6 kN = 0.68 Fv,Rd.

[p206] 2. Plate shear (12 × 220 mm)

[p207] 3. Secondary beam: local web shear, flange force, lower-flange weld, connecting plate class

[p208] The upper-flange CPBW (matching) develops the full flange, 965.3 kN ≥ 287.6 kN (EN 1993-1-8 4.7.1). The beam moment resistance Mc,Rd = 1210 × 355 × 10⁻³ = 429.6 kNm ≥ 100 kNm.

[p209] 4. C-shaped attachment weld (each group 50 kN, e = 142.76 mm, a = 3.5 mm, S355)

[p210] Credited lines: vertical 15 to 317 mm (302 mm), returns 15 to 74.6 mm (59.6 mm each); L = 421.2 mm; x̄ = 12.68 mm, ȳ = 166.0 mm; Ip = 5.787 × 10⁶ mm³. M = 50 × 142.76 = 7.14 kNm.

[p211] Return tip (74.6; 332): qh = M × 166/Ip = 204.8 N/mm; qv = 50 × 10³/421.2 + M × 61.9/Ip = 118.7 + 76.4 = 195.1 N/mm; q = 282.8 N/mm.

[p212] Fw,Rd = 3.5 × 241.2 = 844.2 N/mm, so utilisation = 0.34 OK.

[p213] Component conclusions: bolt group OK (0.68, governing); bearing OK (plate 0.44, web 0.58); plate shear OK (≤ 0.26); local web shear with cut-outs OK (0.21); flange force OK (0.30); lower PPBW OK (0.41); bottom connecting plate Class 1; C-weld OK (0.34).

[p214] C118 – Truss joint: UB 457×152×60 tension diagonals to UB 762×267×147 bottom chord, S355 (SG NA)

[p215] Conclusion: all assessed components pass. Governing: the diagonal flange-to-chord fillet welds (0.90 by the simplified method with geometric throats). The chord web resists the local transverse load even unstiffened by EN 1993-1-5 (0.65), and the paired stiffeners have large reserve (0.35 or less). The diagonal web weld is at 0.35. The diagonal-to-diagonal CPBW is a specified detail, not assessed (stated).

[p216] Calculation sequence: actions (flange share, web check force, chord patch load) → diagonal flange welds (throat by joint angle, simplified, directional) → diagonal web weld → chord web transverse resistance (EN 1993-1-5 Section 6) → paired stiffeners (class, torsional criterion, bearing, buckling) → conclusion.

[p217] Route and interpretations

[p218] Flange welds: 400 kN per flange (800/2, prescribed), shared by the outer full-width weld (152.9 mm) and the inner weld over the clear width b − tw − 2r = 152.9 − 8.1 − 20.4 = 124.4 mm. A plastic (resistance-proportional) distribution of the ductile fillet welds is used (EN 1993-1-8 4.9(1)).

[p219] The diagonal meets the chord at 60°, so each flange has one 60° and one 120° fusion-face corner (within the fillet range of 4.3.2.1). With 10 mm equal legs, a = s cos(ψ/2) = 8.66 mm (60°) or 5.00 mm (120°) (4.5.2(1)). The force acts along the flange, at θ = ψ/2 to the throat plane.

[p220] Web weld: two lines of 230 + 440 mm, a = 7.0 mm, against the full 800 kN, not added to the flange welds (prescribed).

[p221] Chord web: transverse force F = 1600 sin60°/2 = 692.8 kN at one flange position (prescribed). Type (a) loading through one flange, EN 1993-1-5 Section 6, long panel so kF = 6. No longitudinal stress, so no 7.2 interaction. The vertical member's section is not supplied: stiff bearing ss is taken conservatively as the diagonal flange thickness 13.3 mm (FRd is insensitive to ss).

[p222] Chord (SCI P363): h = 754.0, b = 265.2, tw = 12.8, tf = 17.5, r = 16.5 mm. Section fy taken from tf = 17.5 > 16: fyw = fyf = 345 N/mm². Diagonal: b = 152.9, tw = 8.1, tf = 13.3, r = 10.2 mm. Stiffeners 10 mm: fy = 355 N/mm² (345 used in the combined section, conservative).

[p223] 1. Diagonal flange-to-chord fillet welds (per flange 400 kN, S355 matching, fvw,d = 241.2 N/mm²)

[p224] σ⊥ at directional capacity for θ = 60°: 1.414 × 241.2 × sin60° = 295.4 ≤ 0.9fu/γM2 = 338.4 N/mm², OK. The diagonal flange itself (152.9 × 13.3 × 355 = 721.9 kN) exceeds 400 kN.

[p225] 2. Diagonal web weld (separate check, 800 kN)

[p226] Fw,Rd = a fvw,d ΣL = 7.0 × 241.2 × 2(230 + 440) = 7.0 × 241.2 × 1340 = 2262.5 kN ≥ 800 kN, utilisation 0.35 OK (R6).

[p227] 3. Chord web under the local transverse force (EN 1993-1-5 Section 6)

[p228] hw = 754 − 2 × 17.5 = 719.0 mm. Fcr = 0.9 kF E tw³/hw = 0.9 × 6 × 210 000 × 12.8³/719 = 3307.6 kN (Eq 6.5, Fig. 6.1 type (a)).

[p229] m1 = fyf bf/(fyw tw) = 265.2/12.8 = 20.72 (Eq 6.8); m2 = 0.02(hw/tf)² = 0.02 × 41.09² = 33.76 (Eq 6.9, valid since λ̄F > 0.5).

[p230] ly = ss + 2tf[1 + √(m1 + m2)] = 13.3 + 35 × (1 + 7.38) = 306.6 mm (Eq 6.10).

[p231] λ̄F = √(ly tw fyw/Fcr) = √(306.6 × 12.8 × 345/3 307 600) = 0.640; χF = 0.5/λ̄F = 0.781 (Eqs 6.4, 6.3); Leff = χF ly = 239.6 mm.

[p232] FRd = fyw Leff tw/γM1 = 345 × 239.6 × 12.8/1.0 = 1058.2 kN (Eq 6.1). η2 = 692.8/1058.2 = 0.65 OK (Eq 6.14). With ss = 0, FRd = 1035.0 kN (0.67).

[p233] Cross-check: the EN 1993-1-8 6.2.6.2 joint-crushing model (beff = 203.3 mm, ρ = 0.743) gives 666.8 kN (1.04). That model is more conservative and intended for column webs in beam-to-column joints, but it supports the specified stiffeners as a sound detail.

[p234] 4. Paired stiffeners 100 × 10 mm both sides, 20 mm copes, at all four load positions

[p235] Outstand c/t = 100/10 = 10.0: > 10ε = 8.14 and ≤ 14ε = 11.39, so Class 3 (EN 1993-1-1 Table 5.2), fully effective in compression. Torsional buckling: (t/b)² = 0.0100 ≥ 5.3fy/E = 0.0090, OK (EN 1993-1-5 9.2.1(8)), with little margin.

[p236] Effective section (EN 1993-1-5 9.1(2)): web strip 15εtw = 15 × 0.825 × 12.8 = 158.5 mm each side, so A = 2000 + 326.9 × 12.8 = 6185 mm²; I = 10 × 212.8³/12 + 316.9 × 12.8³/12 = 808.6 cm⁴; i = 36.2 mm.

[p237] Buckling (EN 1993-1-5 9.4(2), curve c, pin-ended l = hw = 719 mm, prescribed): λ̄ = (719/36.2)/(93.9 × 0.825) = 0.257; χ = 0.971.

[p238] The stiffener net area alone (1600 × 355 = 568.0 kN) is below 692.8 kN, so the web strip is relied on, consistent with EN 1993-1-5 9.1. Stiffener welds are not specified and are not checked.

[p239] Component conclusions: diagonal flange welds OK (0.90 governing; 0.73 directional); diagonal web weld OK (0.35); chord web transverse resistance OK (0.65); paired stiffeners OK (bearing 0.35, buckling 0.33, Class 3). The diagonal-to-diagonal CPBW (fusion faces 30°/150°) is a specified full-strength detail, and complete-truss design is outside scope.

[p240] C119 – Haunched moment joint, UB 305×165×46 with haunch to UB 533×210×101, S355, V = 300 kN, M = 300 kNm (SG NA)

[p241] Conclusion: all shear-path components and the specified lower-flange weld pass, several with modest margin. Governing: the lower-flange PPBW under the prescribed normal-force model (0.93), then bearing on the 6.7 mm web (0.90) and bolt-group shear (0.78). The C-weld is at 0.56. Haunch shear buckling is not critical: χw = 1.0, utilisation 0.45.

[p242] Calculation sequence: geometry (derived lower end distance) → bolt group shear → directional bearing in plate and 6.7 mm web → plate gross, net and block shear (short plate) → web shear at the bolt line and in the plain secondary section → haunch slenderness and shear buckling → flange force from moment → lower-flange PPBW → C-shaped weld → conclusion.

[p243] Route and interpretations

[p244] The fin plate and bolts carry the full 300 kN; the flanges carry 300 kNm (stated). SCI P358 shear path; EN 1993-1-5 Section 5 for haunch shear buckling; EN 1993-1-8 4.7.2 for the PPBW.

[p245] Derived lower end distance: 400 − 50 − 5 × 60 = 50 mm; z = 75 mm ≤ tp/0.15 = 80 mm, so the plate is short; hp = 400 ≥ 2.73z = 205 mm, so no plate bending check.

[p246] Web for shear at the bolts: the stated 488.1 mm depth (which reflects the access cut-out) × 6.7 mm. Haunch buckling: maximum clear depth 513.1 mm (conservative for slenderness), panel a = 460.2 mm, stiffeners at panel supports, non-rigid end post (EN 1993-1-5 Table 5.1). η = 1.0 is adopted (conservative; equal to the UK NA value, and no higher value is relied on).

[p247] PPBW: the prescribed normal-force throat model with restraint against local opening rotation means the force is normal to the 11 mm throat with no root eccentricity (EN 1993-1-8 4.12 not triggered). Lever arm for the haunched section = 536.7 − 11.8 = 524.9 mm.

[p248] Sections (SCI P363): UB 305×165×46: b = 165.7, tw = 6.7, tf = 11.8, r = 8.9 mm, A = 58.7 cm². All parts ≤ 16 mm: fy = 355, fu = 470 N/mm², ε = 0.814.

[p249] 1. Bolt group and bearing (n = 6, p1 = 60, z = 75 mm)

[p250] β = 6 × 75/(6 × 7 × 60) = 0.179, βn = 1.071 (SCI P358). Plate t = 12: Fb,ver = 148.7 kN, Fb,hor = 144.8 kN. Web t = 6.7: Fb,ver = 2.5 × 0.659 × 470 × 20 × 6.7/1.25 = 83.0 kN, Fb,hor = 2.12 × 0.758 × 470 × 20 × 6.7/1.25 = 80.9 kN (R2).

[p251] Elastic cross-check: M = 22.5 kNm, Σy² = 63 000 mm², Fh = 53.6 kN, Fv = 50.0 kN, FR = 73.3 kN = 0.78 Fv,Rd.

[p252] 2. Plate shear (12 × 400 mm)

[p253] 3. Secondary web, haunch shear and haunch shear buckling

[p254] Buckling is relevant: hw/tw = 513.1/6.7 = 76.6 > 72ε/η = 58.6 (EN 1993-1-5 5.1(2)).

[p255] a/hw = 460.2/513.1 = 0.897 < 1, so kτ = 4.00 + 5.34(hw/a)² = 4.00 + 5.34 × 1.243 = 10.64 (Annex A.3, Eq A.5; no longitudinal stiffeners).

[p256] λ̄w = hw/(37.4 tw ε √kτ) = 513.1/(37.4 × 6.7 × 0.814 × 3.262) = 0.772 (Eq 5.6). For a non-rigid end post with λ̄w < 0.83/η, χw = η = 1.0 (Table 5.1). The flange contribution Vbf,Rd is conservatively ignored.

[p257] VEd/Vpl,Rd ≤ 0.51 at the bolt line; the moment is carried by the flanges (stated), so no web bending interaction is needed.

[p258] 4. Lower-flange PPBW (a = 11 mm, L = 165.7 mm, S355 matching)

[p259] Flange force Ff = 300/0.5249 = 571.5 kN; flange capacity 165.7 × 11.8 × 355 = 694.1 kN (0.82). Normal throat stress σ⊥ = 571.5 × 10³/(11 × 165.7) = 313.6 N/mm².

[p260] The simplified method (11 × 165.7 × 241.2 = 439.6 kN) would give 1.30. Adequacy therefore depends on the prescribed normal-force model and on the 11 mm penetration being achieved and restrained against opening; both are stated conditions of this verification.

[p261] 5. C-shaped attachment weld (each group 150 kN, e = 144.77 mm, a = 3.5 mm)

[p262] Credited lines: vertical 15 to 486.9 mm (471.9 mm), returns 15 to 74.6 mm (59.6 mm each); L = 591.1 mm; x̄ = 9.03 mm, ȳ = 250.95 mm; Ip = 16.49 × 10⁶ mm³; M = 150 × 144.77 = 21.72 kNm.

[p263] Return tip (74.6; 501.9): qh = 330.5 N/mm; qv = 253.8 + 86.4 = 340.1 N/mm; q = 474.2 N/mm.

[p264] Fw,Rd = 3.5 × 241.2 = 844.2 N/mm, so utilisation = 0.56 OK.

[p265] Component conclusions: bolt group OK (0.78); bearing OK (plate 0.50, web 0.90); plate shear OK (≤ 0.45); web and haunch shear OK (≤ 0.65); haunch shear buckling OK (0.45, χw = 1.0); lower PPBW OK (0.93, model-dependent); C-weld OK (0.56).

[p266] C121 – Bracing attachment in tension: UC 152×152×30 brace, tab, 16 mm gusset, UC 356×368×129 column, S355, 200 kN (SG NA)

[p267] Conclusion: all tension-path components pass. Governing: the gusset-to-column C-weld (0.59), then tab net tension (0.51). Tab-to-brace weld 0.39; bearing in the tab 0.36 (bolt group); bolt shear 0.35; tab block tearing 0.31; gusset tension 0.24. Compression buckling and column member resistance are outside scope (stated).

[p268] Calculation sequence: bolt shear → bearing in tab and gusset (group rule) → tab gross, net and block tearing → gusset tension on the 30° spread width (plus block tearing) → tab-to-brace weld → inclined eccentric C-weld → conclusion.

[p269] Route and interpretations

[p270] Concentric six-bolt group in single shear (tab lapped on gusset), threads in the shear plane, 22 mm holes. Bearing per EN 1993-1-8 Table 3.4 (with the AC:2009 p2 term for edge bolts); group per 3.7(1). Lj = 110 mm < 15d, so no long-joint reduction.

[p271] Tab: 125 × 12.5 mm, e1 = 36, e2 = 35, p1 = p2 = 55 mm. Gusset: t = 16, e1 = 40, e2 = 71 mm. All ≤ 16 mm S355: fy = 355, fu = 470 N/mm².

[p272] Gusset tension: spread width bw = p2 + 2(2p1)tan30° (prescribed 30° dispersion, fully within the gusset), net of two holes on the last row.

[p273] C-weld: one group, 200 kN at 47°, so Fx = 200cos47° = 136.4 kN and Fy = 200sin47° = 146.3 kN, with M = 200 × 159.63 = 31.93 kNm (prescribed lever). Force and moment senses are not given, so all sign combinations are enveloped.

[p274] 1. Bolts, bearing, tab and gusset plates

[p275] Fv,Rd = 94.1 kN (R1). Tab bearing (R2): k1 = min(2.8 × 35/22 − 1.7 = 2.75; 1.4 × 55/22 − 1.7 = 1.80; 2.5) = 1.80; end bolt αb = 36/66 = 0.545 gives Fb,Rd = 1.80 × 0.545 × 470 × 20 × 12.5/1.25 = 92.3 kN; inner bolt αb = 55/66 − 0.25 = 0.583 gives 98.7 kN. Gusset: k1 = 1.80 (p2 governs), Fb,Rd = 126.3 kN (inner) and 131.3 kN (end, αb = 40/66 = 0.606). Because Fv,Rd (94.1 kN) < Fb,Rd for the tab's inner bolts, the group rule takes n × the smallest individual resistance (3.7(1)).

[p276] Detailing (EN 1993-1-8 Table 3.3): e1 = 36 and 40 ≥ 26.4 mm; e2 = 35 ≥ 26.4 mm; p1 = 55 ≥ 48.4 mm; p2 = 55 ≥ 52.8 mm, OK.

[p277] 2. Tab-to-brace weld (a = 4.2 mm, 2 × 190 + 125 = 505 mm, S355)

[p278] Simplified (R6): Fw,Rd = 4.2 × 241.2 × 505 = 511.6 kN ≥ 200 kN, utilisation 0.39 OK. Directional with K = 1.225 on the transverse end line (R8): 4.2 × 241.2 × (380 + 1.225 × 125) = 540.1 kN (0.37). The tab is concentric with the brace axis, so there is no in-plane eccentricity.

[p279] 3. Gusset-to-column C-weld (a = 4.2 mm, S355)

[p280] Credited lines: vertical 8 to 436.3 mm (428.3 mm), returns 8 to 169.1 mm (161.1 mm each); L = 750.5 mm; x̄ = 38.02 mm, ȳ = 222.15 mm; Ip = 24.59 × 10⁶ mm³.

[p281] Direct: qx = 136.4 × 10³/750.5 = 181.7 N/mm; qy = 146.3 × 10³/750.5 = 194.9 N/mm.

[p282] Worst point, return tip (169.1; 0 or 444.3): moment components M × 222.15/Ip = 288.5 N/mm and M × 131.1/Ip = 170.2 N/mm add to the direct terms, so q = √(470.2² + 365.1²) = 595.3 N/mm.

[p283] Fw,Rd = 4.2 × 241.2 = 1013.1 N/mm (R6), so utilisation = 0.59 OK (governs).

[p284] Component conclusions: bolt shear OK (0.35); bearing OK (tab 0.36, gusset 0.35); tab gross, net and block tearing OK (0.36, 0.51, 0.31); gusset tension OK (0.24); tab-to-brace weld OK (0.39); C-weld OK (0.59, governing). Brace compression buckling and column resistance remain outside this verification.

[p285] C122 – Fin plate attachment weld and stiffener-plate punching hierarchy, S275 plates on UC 203×203×86 (SG NA)

[p286] Conclusion: the attachment weld passes (0.62 simplified, 0.55 directional), and the hierarchy condition is satisfied. The 10 mm fin plate yields before the 10 mm supporting plate punches (demand/limit 0.84 to 0.87). No tying capacity is derived (stated).

[p287] Calculation sequence: weld actions per line (V/2 and M/2, with e = 50 mm) → elastic line stresses → simplified and directional weld checks → full-strength weld rule → punching-shear hierarchy (fin-plate yield vs wall punching) → conclusion.

[p288] Route and interpretations

[p289] The weld is stiffer than the bolted side, so it carries M = VEd × 50 = 200 × 0.050 = 10 kNm (stated). The 201.2 mm dimension is not the eccentricity and is not used.

[p290] Two coincident vertical lines, one per fin-plate face, each 220 mm, a = 5.6 mm (8 mm leg), matching S275; each takes V/2 = 100 kN and M/2 = 5 kNm (prescribed). Elastic line analysis (EN 1993-1-8 4.9(1)).

[p291] Hierarchy: the 10 mm S275 stiffener plate is idealised as a hollow-section wall loaded normally by the 10 mm fin plate (prescribed). The fin plate's tension yield per unit length is compared with the wall's punching-shear resistance per unit length along the two lines either side of the plate. This uses the punching-shear basis of EN 1993-1-8 Table 7.13 (plate-to-RHS, γM5 = 1.0) and the SCI P358/CIDECT fin-plate-to-hollow-section limit tp ≤ t fu/(fy,p γM2).

[p292] Materials: fin plate and stiffener 10 mm S275: fy = 275, fu = 410 N/mm²; fvw,d = 222.8 N/mm². The S355 UC itself is not assessed.

[p293] 1. Attachment weld (per line: 100 kN, 5 kNm, L = 220 mm, a = 5.6 mm)

[p294] Direct (longitudinal) shear: q∥ = 100 × 10³/220 = 454.5 N/mm.

[p295] Moment (transverse, peak at line ends): Zw = L²/6 = 8067 mm², so q⊥ = 5 × 10⁶/8067 = 619.8 N/mm.

[p296] Full-strength detailing (SCI P358 fin-plate guidance, leg ≥ 0.8tp for S275): 8 mm ≥ 0.8 × 10 = 8 mm, OK. The double weld transverse resistance (2 × 1.225 × 5.6 × 222.8 = 3057 N/mm) exceeds the plate yield force of 2750 N/mm, so the weld is not the weak link.

[p297] 2. Supporting-plate punching-shear hierarchy (identifies the first mechanism)

[p298] With γM2 = 1.10 the limit becomes 13.55 mm (0.74), so the conclusion does not depend on the factor chosen.

[p299] Component conclusions: attachment weld OK (0.62 simplified; 0.55 directional) and full-strength by the P358 rule. The hierarchy condition is met: the fin plate yields before the supporting 10 mm plate (idealised as a hollow-section wall) punches. The complete tying-force capacity is not determined, as stated in the scope.

[p300] C123 – Welded-flange splice UB 533×210×92 S355: bottom-flange PPBW (reversed moment) and web shear with access cuts (SG NA)

[p301] Conclusion: both assessed components pass under the prescribed models. The bottom-flange PPBW (a = 4.2 mm, S275 weld metal) carries the 153.1 kN tension at 0.64 (transverse-loaded directional model) or 0.78 (simplified). The beam web with 15 mm access cuts and five holes is at 0.11 in net shear. Two specification notes on the weld are flagged.

[p302] Calculation sequence: moment split by second moments → bottom-flange tension → PPBW transverse resistance (prescribed model, S275 weld metal) → web shear area with both access cuts → gross and net shear (five holes) → web buckling exemption → conclusion.

[p303] Route and interpretations

[p304] Same action split as C114 (identical section and actions): If/Iy = 43 734/55 200, so Mf = 79.2 kNm, Mw = 20.8 kNm; reversed case puts the bottom flange in tension, Ff = 79.2/(0.5331 − 0.0156) = 153.1 kN. The web carries all V = 100 kN.

[p305] PPBW: effective throat a = 4.2 mm (= achieved penetration, stated) over L = 209.3 mm (full flange width). Designed as a deep-penetration fillet-type throat (EN 1993-1-8 4.7.2(1)) with the prescribed transverse-loaded model: force perpendicular to the weld axis at 45° to the throat, K = 1.225 (R8; SCI P363 transverse value).

[p306] S275 weld metal is specified, so the weld is checked with fu = 410 N/mm² and βw = 0.85, giving fvw,d = 222.8 N/mm² (the weaker material governs).

[p307] Web: hw = 533.1 − 2 × 15.6 = 501.9 mm; the 15 mm cuts at both roots leave 471.9 mm; tw = 10.1 mm, fy = 355, fu = 470 N/mm²; five 22 mm holes on the checked section (stated).

[p308] 1. Bottom-flange PPBW (tension 153.1 kN)

[p309] Demand per unit length q = 153.1 × 10³/209.3 = 731.5 N/mm.

[p310] Specification notes for the designer (not changing the fixed verification):

[p311] EN 1993-1-8 4.2(2) expects filler metal at least matching the parent S355. The specified S275 consumable is undermatched, and the check above is based on the S275 values.

[p312] In this reversed (tension) case, a single-sided PPBW with a 4.2 mm root on a 15.6 mm flange would have a local eccentricity of about (15.6 − 4.2)/2 = 5.7 mm. That produces root tension, which EN 1993-1-8 4.12(2) requires to be considered. The prescribed transverse-loaded model presumes this eccentricity is absent: a double-sided or root-restrained detail. That assumption should be confirmed.

[p313] 2. Beam web shear with access cuts (VEd = 100 kN)

[p314] Shear buckling need not be checked: hw/tw = 501.9/10.1 = 49.7 ≤ 72ε/η = 58.6 (EN 1993-1-5 5.1(2), η = 1.0). VEd/Vpl,Rd = 0.10 < 0.5, so web bending resistance is not reduced (EN 1993-1-1 6.2.8(2)).

[p315] Component conclusions: bottom-flange PPBW OK for the reversed moment (0.64 prescribed model; 0.78 simplified), subject to the two specification notes; local beam-web shear section with both access cuts OK (gross 0.10, net 0.11).

[p316] C124 – Resistance of a one-sided extended end-plate joint with a supplementary column-web plate, S275 (UK NA)

[p317] Result: Mj,Rd = 428 kNm, governed by the reinforced column web panel in shear (Vwp,Rd = 871.9 kN). Bolt-row forces are 377 / 320 / 175 kN at lever arms 565 / 465 / 375 mm. Without the plate the same joint gives 279 kNm, so the plate adds about 53 %. Mj,Rd/Mc,Rd = 428/649 = 0.66, a partial-strength joint (EN 1993-1-8 5.2.3.3). No design moment is supplied, so no demand/capacity verdict is given.

[p318] Calculation sequence: plate dimension rules → enhanced shear area and web panel shear → web in compression (teff) → web in tension per row and group (teff, ω) → row-by-row assembly with group, compression and shear limits → Mj,Rd → weld detail assessment → conclusion.

[p319] Route and interpretations

[p320] Component method, EN 1993-1-8 6.2.7.2 with SCI P398 assembly practice. Supplied upstream values (column flange, end plate, beam web, effective widths, Mc,Rd = 649 kNm, kwc = 1.0) are used unchanged. Only the column-web components are recalculated.

[p321] Column UKC 254×254×107 (SCI P363): h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7, d = 200.3 mm, A = 136 cm². Section fy taken from tf = 20.5 > 16 mm: fy,wc = 265 N/mm². One-sided joint: β = 1 (Table 5.4).

[p322] Supplementary plate effects: shear area Avc + bs twc (6.2.6.1(6)). Compression teff = 1.5twc for one plate (6.2.6.2(6)). Tension teff from the weld condition of 6.2.6.3(8): the 15 mm-leg infill welds give a = 15/√2 = 10.6 mm = ts/√2, so teff = 1.4twc (S275). Treating them as full-penetration welds (a ≥ ts) would give 1.5twc, which does not change the result. ω (Table 6.3) is computed conservatively with teff and the enhanced Avc.

[p323] Lever arms are measured from the centre of compression at the beam bottom-flange mid-thickness (6.2.7.1, Fig. 6.15): 533.1 − 7.8 = 525.3 mm below the beam top. Row 1 is 40 mm above, rows 2 and 3 are 60 mm and 150 mm below the beam top.

[p324] Bolts M24 8.8: Ft,Rd = 0.9 × 800 × 353/1.25 = 203.3 kN; 1.9Ft,Rd = 386.3 kN (6.2.7.2(9) check).

[p325] 1. Fixed plate dimensions (EN 1993-1-8 6.2.6.1(8) to (13))

[p326] Interpretation for (10), since the vertical position is not specified: the plate is taken with its bottom at 649 mm below the beam top, so its top is 76 mm above. It then covers the compression width, the web panel and the rows 2, 3 and 2+3 tension widths (tops at 61.5 and 56.5 mm above the beam top). Only the upper 81 mm of the row-1 group widths is uncovered. Groups containing row 1 are therefore also assessed with the plate thickness ignored; the result does not change (section 3).

[p327] 2. Recalculated column-web components

[p328] Avc = 13 600 − 2 × 258.8 × 20.5 + (12.8 + 25.4)20.5 = 3772 mm²; Avc,eff = 3772 + 200 × 12.8 = 6332 mm². dc/tw = 15.6 ≤ 69ε = 65.0, so 6.2.6.1 applies.

[p329] Web panel shear (Eq 6.7): Vwp,Rd = 0.9 fy,wc Avc,eff/(√3 γM0) = 0.9 × 265 × 6332/√3 = 871.9 kN (unreinforced 519.4 kN).

[p330] Web in compression (Eq 6.9): teff = 19.2 mm; λ̄p = 0.932√(248 × 200.3 × 265/(210 000 × 19.2²)) = 0.384 ≤ 0.72, so ρ = 1. ω = 1/√[1 + 1.3(248 × 19.2/6332)²] = 0.759. Fc,wc,Rd = 0.759 × 1.0 × 248 × 19.2 × 265 = 957.9 kN (unreinforced 607.0 kN).

[p331] Beam flange and web in compression (6.2.6.7): Fc,fb,Rd = 649/(0.5331 − 0.0156) = 1254.1 kN.

[p332] Web in tension (Eq 6.15), Ft,wc,Rd = ω beff teff fy,wc, with teff = 17.92 mm:

[p333] 3. Bolt-row assembly (EN 1993-1-8 6.2.7.2(6) to (9))

[p334] No row exceeds 1.9Ft,Rd = 386.3 kN, so no triangular limitation applies (6.2.7.2(9)). Mj,Rd = ΣFtr,Rd hr = 213.1 + 148.9 + 65.6 = 427.7 kNm (Eq 6.25).

[p335] Robustness: with the row-1 groups taken without the plate (twc only), the CW limits become 696.3 / 894.4 / 1026.1 kN, still above the assembled 377 / 697 / 871.9 kN, so Mj,Rd stays 427.7 kNm. Without any plate, Vwp,Rd = 519.4 kN governs: rows 377 / 142.4 / 0 kN, Mj,Rd = 279.4 kNm.

[p336] 4. Supplementary-plate weld detail (6.2.6.1(12), 6.2.6.3(8))

[p337] Tension engagement: vertical-edge infill welds with a = 10.6 mm ≥ ts/√2 = 10.6 mm satisfy the fillet condition exactly (teff = 1.4twc credited). Horizontal 15 mm-leg perimeter welds close the plate ends (a = 10.6 mm, 200 mm long: 472.6 kN each, simplified).

[p338] Shear flow on the vertical edges: plate share of panel shear = (200 × 12.8/6332) × 871.9 = 352.5 kN, so q = 352.5 × 10³/200 = 1763 N/mm vs a fvw,d = 10.6 × 222.8 = 2363 N/mm (0.75). Even at full plate shear yield, 0.9 × 275/√3 × 15 = 2143 N/mm < 2363 N/mm, so the weld develops the plate.

[p339] Combined with transverse shares at the edge: compression share (1.5 − 1)/1.5 × 871.9 = 290.6 kN over 248 mm = 1172 N/mm, so √(1763² + 1172²) = 2117 N/mm (0.90). Tension share 0.4/1.4 × 871.9 = 249.1 kN over 422 mm = 590 N/mm, so 1859 N/mm (0.79). Both OK by the conservative simplified method (R6).

[p340] Conclusion: the supplemented joint's design moment resistance is Mj,Rd ≈ 428 kNm, governed by web panel shear; the compression zone (958 kN) and all tension groups have reserve. The plate passes all dimension rules except a literal reading of the length rule (10). The result relies on the plate being placed to cover the compression zone and rows 2–3, as described, and is insensitive to the uncovered top of the row-1 zone. The weld detail meets the 6.2.6.3(8) condition and the force-transfer checks. Overall demand/capacity is not assessed because no design moment is supplied.


Table 1


Case | Fixed detail | Governing check | Max utilisation | Outcome

C039 | Cover-plate splice, 457×191×67 UKB, Category B | Web bolts bearing on beam web | 0.91 | Pass

C041 | Welded beam-to-column, 533×210×82 column | Tension stiffeners (unstiffened zones fail at 1.42 and 1.74) | 0.93 | Pass with fixed stiffeners

C110 | Ø50 rod to plate, two weld options | Option 2 fillets; Option 1 simplified | 0.90 | Pass

C111 | Rod/turnbuckle plate, M24 bolt, skewed welds | Bolt shear | 0.59 | Pass

C112 | Stiffened extended fin plate | L-section first yield | 0.99 | Pass (marginal)

C114 | Hybrid splice, slip at ULS (Category C) | Web corner bolt slip | 0.70 | Pass

C115 | Double fin plate, 300 kN | Bolt group shear | 0.53 | Pass (ductility note)

C116 | Equal-depth moment joint | Bolt group shear | 0.86 | Pass

C117 | Unequal-depth moment joint | Bolt group shear | 0.68 | Pass

C118 | Truss diagonals to chord | Diagonal flange welds | 0.90 | Pass

C119 | Haunched moment joint | Lower-flange PPBW (normal-force model) | 0.93 | Pass

C121 | Bracing attachment in tension | Gusset-to-column C-weld | 0.59 | Pass

C122 | Fin plate weld and punching hierarchy | Hierarchy ratio (fin plate yields first) | 0.87 | Pass

C123 | PPBW reversed moment, web with access cuts | PPBW, simplified cross-check | 0.78 | Pass (weld specification notes)

C124 | Joint with supplementary web plate | Reinforced web panel shear | – | Mj,Rd = 427.7 kNm


Table 2


Item | Value used | Source

γM0, γM1 | 1.00, 1.00 | EN 1993-1-1 6.1(1); UK NA and SG NA

γM2 for net section and block tearing | 1.10 | EN 1993-1-1 6.1(1); UK NA and SG NA (SG NA confirmed: γM2 = 1.1)

γM2 for bolts, welds, plates in bearing | 1.25 | EN 1993-1-8 Table 2.1; UK and SG NA (recommended value retained)

γM3 (slip at ULS), γM3,ser (slip at SLS) | 1.25, 1.10 | EN 1993-1-8 Table 2.1 + NA

S275 fy | 275 N/mm² (t ≤ 16), 265 N/mm² (16 < t ≤ 40) | EN 10025-2 via EN 1993-1-1 3.2.1 and NA

S355 fy | 355 N/mm² (t ≤ 16), 345 N/mm² (16 < t ≤ 40) | EN 10025-2 via EN 1993-1-1 3.2.1 and NA

fu (S275, S355) | 410, 470 N/mm² | EN 10025-2 product-standard minima (UK NA requirement; adopted for the SS EN cases too, which is conservative against EN 1993-1-1 Table 3.1 values 430/490)

Bolts class 8.8 | fyb = 640, fub = 800 N/mm² | EN 1993-1-8 Table 3.1

Tensile stress area As (M20, M24) | 245, 353 mm² | EN ISO 898-1 / SCI P363

Normal holes d0 | 22 mm (M20), 26 mm (M24) | EN 1090-2 Table 11 (d + 2 mm)

Weld correlation factor βw | 0.85 (S275), 0.90 (S355) | EN 1993-1-8 Table 4.1

E, G | 210 000, 81 000 N/mm² | EN 1993-1-1 3.2.6


Table 3


Ref | Resistance | Expression | Clause

R1 | Bolt shear, per shear plane | Fv,Rd = αv fub As / γM2, αv = 0.6 (class 8.8, threads in shear plane) | EN 1993-1-8 Table 3.4

R2 | Bolt bearing | Fb,Rd = k1 αb fu d t / γM2; αb = min(e1/3d0; p1/3d0 − 1/4; fub/fu; 1.0); edge k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5), inner k1 = min(1.4p2/d0 − 1.7; 2.5) | EN 1993-1-8 Table 3.4

R3 | Slip | Fs,Rd = ks n μ Fp,C / γM3 with Fp,C = 0.7 fub As; ks = 1.0 normal holes | EN 1993-1-8 3.9.1, Eqs (3.6), (3.7), Table 3.6

R4 | Bolt group | Σ Fb,Rd if Fv,Rd ≥ Fb,Rd for every bolt, otherwise n × min(Fv,Rd, Fb,Rd) | EN 1993-1-8 3.7(1)

R5 | Block tearing | Veff,1,Rd = fu Ant/γM2 + fy Anv/(√3 γM0) (concentric); Veff,2,Rd = 0.5 fu Ant/γM2 + fy Anv/(√3 γM0) (eccentric) | EN 1993-1-8 3.10.2, Eqs (3.9), (3.10)

R6 | Fillet weld, simplified method | Fw,Rd = a fvw,d; fvw,d = fu/(√3 βw γM2) = 222.8 N/mm² (S275), 241.2 N/mm² (S355) | EN 1993-1-8 4.5.3.3, Eqs (4.3), (4.4)

R7 | Fillet weld, directional method | [σ⊥² + 3(τ⊥² + τ∥²)]^0.5 ≤ fu/(βw γM2) = 385.9 (S275), 417.8 (S355) N/mm²; σ⊥ ≤ 0.9 fu/γM2 = 295.2 (S275), 338.4 (S355) N/mm² | EN 1993-1-8 4.5.3.2, Eq (4.1)

R8 | Transverse weld factor | Force at angle θ to the throat plane: Fw,Rd = K a fvw,d with K = √3/√(1 + 2cos²θ); θ = 45° gives K = 1.225 (as SCI P363 weld tables), 30° gives 1.095, 60° gives 1.414 | Derived from R7 (EN 1993-1-8 4.5.3.2)

R9 | Butt welds | Full penetration: resistance of the weaker connected part (4.7.1); partial penetration: as a deep-penetration fillet weld with throat a (4.7.2) | EN 1993-1-8 4.7

R10 | Shear, plates | Vpl,Rd = Av fy/(√3 γM0); net Vu = Av,net fu/(√3 γM2) | EN 1993-1-1 6.2.6 (6.18); SCI P358


Table 4


Quantity | ULS | SLS

Flange moment Mf = M If/Iy | 200 × 0.797 = 159.4 kNm | 133 × 0.797 = 106.0 kNm

Web moment Mw = M Iw/Iy | 40.6 kNm | 27.0 kNm

Flange axial Nf = N Af/A | 150 × 0.282 = 42.3 kN | 28.2 kN

Web axial Nw = N Aw/A | 65.4 kN | 43.6 kN

Flange couple Mf/(h − tf), lever 440.7 mm | 361.6 kN | 240.5 kN

Compression flange force Fc | 361.6 + 42.3 = 403.9 kN | 268.7 kN

Tension flange force Ft | 361.6 − 42.3 = 319.3 kN | 212.3 kN

Web group moment Mw + V e, e = 70 + 85/2 = 112.5 mm | 40.6 + 150 × 0.1125 = 57.5 kNm | 27.0 + 100 × 0.1125 = 38.3 kNm


Table 5


Check | Equation and substitution | Ed | Rd | Util.

SLS slip, compression flange | Fc,ser/6 = 268.7/6 | 44.8 kN | 62.4 kN | 0.72 OK

ULS bolt shear (group, R4: Fv,Rd < Fb,Rd) | 6 × min(94.1; 151.6) = 564.5 kN | 403.9 kN | 564.5 kN | 0.72 OK

ULS bearing, cover plate end bolt | Fc/6 = 67.3 kN vs 151.6 | 67.3 kN | 151.6 kN | 0.44 OK

ULS bearing, beam flange end bolt | 67.3 vs 189.3 | 67.3 kN | 189.3 kN | 0.36 OK

Cover plate buckling across joint | Nb,Rd = χ A fy/γM1 = 0.980 × 2160 × 275/1.0 | 403.9 kN | 582.1 kN | 0.69 OK

Tension plate, gross | Npl,Rd = 2160 × 275/1.0 = 594.0 kN (EN 1993-1-1 6.2.3 (6.6)) | 319.3 kN | 594.0 kN | 0.54 OK

Tension plate, net | Nu,Rd = 0.9 Anet fu/γM2 = 0.9 × (180 − 44) × 12 × 410/1.10 (6.7) | 319.3 kN | 547.5 kN | 0.58 OK

Block tearing, cover plate, edge blocks | Ant = 2(30 − 11)12 = 456; Anv = 2(220 − 2.5 × 22)12 = 3960 mm²; 410 × 456/1.10 + 275 × 3960/√3 (R5) | 319.3 kN | 798.7 kN | 0.40 OK

Block tearing, cover plate, central block | Ant = (120 − 22)12 = 1176 mm²; 438.3 + 628.7 | 319.3 kN | 1067.0 kN | 0.30 OK

Block tearing, beam flange edge blocks | Ant = 2(34.95 − 11)12.7 = 608 mm²; Anv = 4191 mm² (beam end 60 mm from bolts) | 319.3 kN | 892.1 kN | 0.36 OK

Beam flange net tension | 0.9 × (189.9 − 44) × 12.7 × 410/1.10 = 621.6 kN | 319.3 kN | 621.6 kN | 0.51 OK


Table 6


Check | Equation and substitution | Ed | Rd | Util.

SLS slip, corner bolt (n = 2) | Fs,Rd,ser = 1.0 × 2 × 0.5 × 137.2/1.10 (R3) | 84.7 kN | 124.7 kN | 0.68 OK

ULS bolt shear (2 planes) | 2 × 94.1 (R1) | 127.2 kN | 188.2 kN | 0.68 OK

ULS bearing, beam web | √[(111.7/139.4)² + (60.7/139.4)²] | – | – | 0.91 OK (governs)

ULS bearing, each web plate | √[(55.9/124.2)² + (30.4/124.2)²] | – | – | 0.51 OK

Web plates, bending + axial at inner bolt line | σ = 51.1 × 10⁶/310 479 + 65.4 × 10³/5480 = 164.7 + 11.9 (EN 1993-1-1 6.2.1(7)) | 176.6 N/mm² | 275 N/mm² | 0.64 OK

Web plates, gross shear | Vpl,Rd = 2 × 340 × 10 × 275/√3 (R10) | 150 kN | 1079.6 kN | 0.14 OK

Web plates, net shear | 2(340 − 3 × 22)10 × 410/(√3 × 1.10) (R10) | 150 kN | 1179.3 kN | 0.13 OK

Web plates, compression across 140 mm joint gap (supplementary, same Table 3.3 rule) | Lcr = 0.6 × 140 = 84 mm, λ̄ = 0.335, χ = 0.931; σ at joint = 40.6 × 10⁶/385 333 + 65.4 × 10³/6800 | 115.1 N/mm² | 256 N/mm² | 0.45 OK


Table 7


Component | Equation and substitution | Rd (kN) | Ed (kN) | Util.

Column web in transverse tension (6.2.6.3, Eq 6.15) | ω beff twc fy/γM0 = 0.951 × 161.3 × 9.6 × 275 | 405.1 | 576.7 | 1.42 FAILS unstiffened

Column flange in bending, tension side (6.2.6.4.3) | beff,b,fc tfb fy/γM0 = 127.4 × 11.8 × 275 | 413.4 | 576.7 | 1.40 FAILS unstiffened

Column web in transverse compression (6.2.6.2, Eq 6.9) | min(ω kwc beff twc fy/γM0 = 405.1; ω kwc ρ beff twc fy/γM1 = 0.816 × 405.1) | 330.5 | 576.7 | 1.74 FAILS unstiffened

Column flange in bending, compression side (6.2.6.4.3) | as tension side | 413.4 | 576.7 | 1.40 FAILS unstiffened

Column web panel in shear (6.2.6.1, Eq 6.7); dc/tw = 49.6 ≤ 69ε = 63.8 | Vwp,Rd = 0.9 fy Avc/(√3 γM0) = 0.9 × 275 × 5450/√3; Vwp,Ed = M/z (Eq 5.3, β = 1) | 778.7 | 576.7 | 0.74 OK


Table 8


Check | Equation and substitution | Rd (kN) | Ed (kN) | Util.

Net tension at flange contact | Fst,Rd = 2(90 − 15) × 15 × 275/1.0 (EN 1993-1-1 6.2.3) | 618.8 | 576.7 | 0.93 OK (governs)

Anchorage into web by shear, two planes over 225 − 15 = 210 mm | 2 × 210 × 9.6 × 275/√3 (EN 1993-1-1 6.2.6) | 640.2 | 576.7 | 0.90 OK


Table 9


Check | Equation and substitution | Rd (kN) | Ed (kN) | Util.

Stiffener bearing for the excess force | F − Fc,wc,Rd = 576.7 − 330.5 = 246.1 vs 357.5 | 357.5 | 246.1 | 0.69 OK

Stiffened compression zone, total | 330.5 + 357.5 | 688.0 | 576.7 | 0.84 OK

Stiffener buckling, full force | Nb,Rd = χ A fy/γM1 = 1.0 × 4252 × 275 | 1169.3 | 576.7 | 0.49 OK


Table 10


Check | Equation and substitution | Ed | Rd | Util.

Directional, combined (R7, Eq 4.1) | √[100.6² + 3(100.6² + 142.2²)] | 318.0 N/mm² | fu/(βwγM2) = 410/(0.85 × 1.25) = 385.9 N/mm² | 0.82 OK

Directional, normal stress (R7) | σ⊥ ≤ 0.9fu/γM2 | 100.6 N/mm² | 295.2 N/mm² | 0.34 OK

Simplified, supplementary (R6, Eq 4.3) | resultant √(1333.3² + 1333.3²) vs a fvw,d = 9.375 × 222.8 | 1885.6 N/mm | 2088.6 N/mm | 0.90 OK


Table 11


Check | Equation and substitution | Ed | Rd | Util.

Longitudinal fillet resistance (R6) | q = 400 × 10³/(4 × 100) vs a fvw,d = 5 × 222.8 | 1000 N/mm | 1113.9 N/mm | 0.90 OK

Group | Fw,Rd = 1113.9 × 400 × 10⁻³ | 400 kN | 445.6 kN | 0.90 OK

Directional cross-check (R7) | √3 τ∥ = √3 × 200 | 346.4 N/mm² | 385.9 N/mm² | 0.90 OK


Table 12


Check | Equation and substitution | Ed (kN) | Rd (kN) | Util.

Bolt shear, threaded plane (R1) | 0.6 × 800 × 353/1.25 | 80 | 135.6 | 0.59 OK (governs)

Bearing, Table 3.4 (R2) | αb = min(60/78; 1.95; 1.0) = 0.769; k1 = min(2.8 × 60/26 − 1.7 = 4.76; 2.5) = 2.5; 2.5 × 0.769 × 410 × 24 × 15/1.25 = 227.1 | – | – | –

Bearing with single-lap cap (3.6.1(10)) | min(227.1; 1.5 × 410 × 24 × 15/1.25 = 177.1) | 80 | 177.1 | 0.45 OK

Plate gross tension (EN 1993-1-1 6.2.3, Eq 6.6) | 120 × 15 × 275/1.0 | 80 | 495.0 | 0.16 OK

Plate net tension (Eq 6.7) | 0.9 × (120 − 26) × 15 × 410/1.10 | 80 | 473.0 | 0.17 OK

Block tearing, single-bolt tear-out (R5, Ant = 0) | Anv = 2(60 − 13) × 15 = 1410 mm²; 275 × 1410/√3 | 80 | 223.9 | 0.36 OK


Table 13


Segment | Throat a = 10cos(ψ/2) | θ to throat | K | q (N/mm) | Fw,T,Rd = q × 120 (kN) | σ⊥ at capacity (N/mm²)

Upper, ψ = 60° | 10cos30° = 8.66 mm | 30° | 1.095 | 2113.6 | 253.6 | 122.0 ≤ 295.2

Lower, ψ = 120° | 10cos60° = 5.00 mm | 60° | 1.414 | 1575.4 | 189.0 | 272.9 ≤ 295.2


Table 14


Condition | zp (mm) | Limit tp/0.15 = 10/0.15 (mm) | Class

Before stiffener | 137.4 | 66.7 | Long: LTB check of plate would be required

After stiffener (fixed detail) | 50.0 | 66.7 | Short: no plate LTB check needed


Table 15


Check | Equation and substitution | MEd (kNm) | MRd (kNm) | Util.

Required criterion: first yield | Mel = Wel,min fy/γM0 = 18 356 × 275/1.0 | 5.00 | 5.05 | 0.99 OK (marginal)

Supplementary only: ideal plastic | PNA 9.29 mm below stiffener top; Wpl = 33 321 mm³; Mpl = 33 321 × 275 | 5.00 | 9.16 | 0.55 (information)


Table 16


Weld | Model | Ed (N/mm) | Rd (N/mm) | Util.

Stiffener to fin plate, 290 mm | Direct shear: 100 × 10³/290 (R6) | 344.8 | 1247.6 | 0.28 OK

Stiffener to fin plate, supplementary | Adds the local moment V × 50 on the line, Zw = 290²/6: √(344.8² + 356.7²) | 496.1 | 1247.6 | 0.40 OK

Primary attachment, each 100 mm run | Direct V/2 = 50 kN; couple H = 100 × 100/446 = 22.4 kN; R = √(50² + 22.4²) = 54.8 kN over 100 mm (R6) | 548.0 | 1247.6 | 0.44 OK


Table 17


Check | Equation and substitution | Ed (kN) | Rd (kN) | Util.

ULS slip per bolt (8 bolts) | 153.1/8 vs 54.9 | 19.1 | 54.9 | 0.35 OK

Bearing, 16 mm cover plate | 2.5 × 0.758 × 470 × 20 × 16/1.25 | 19.1 | 227.9 | 0.08 OK

Bearing, 15.6 mm beam flange | as above, t = 15.6 | 19.1 | 222.2 | 0.09 OK

Beam tension flange, Category C net | Nnet,Rd = (209.3 − 44) × 15.6 × 355/1.0 | 153.1 | 915.4 | 0.17 OK

Cover plate, Category C net | (209.3 − 44) × 16 × 355 | 153.1 | 938.9 | 0.16 OK

Cover plate block tearing, edge blocks (R5) | Ant = 2(50 − 11)16 = 1248; Anv = 2(290 − 3.5 × 22)16 = 6816 mm² | 153.1 | 1930.2 | 0.08 OK

Beam flange block tearing, edge blocks | Ant = 1216.8, Anv = 6645.6 mm² | 153.1 | 1882.0 | 0.08 OK


Table 18


Check | Equation and substitution | Ed | Rd | Util.

ULS slip, corner bolt | FR vs Fs,Rd | 38.3 kN | 54.9 kN | 0.70 OK (governs)

Bearing, beam web | √[(33.6/143.8)² + (18.4/182.7)²] | – | – | 0.26 OK

Bearing, web plate | √[(33.6/170.9)² + (18.4/205.1)²] | – | – | 0.22 OK


Table 19


Check | Equation and substitution | Ed | Rd | Util.

Gross shear (R10) | 440 × 12 × 355/√3 | 100 kN | 1082.2 kN | 0.09 OK

Net shear (R10), 5 holes | (440 − 110) × 12 × 470/(√3 × 1.10) | 100 kN | 976.9 kN | 0.10 OK

Block tearing, eccentric (R5, Veff,2) | Anv = 12(380 − 4.5 × 22) = 3372; Ant = 12(130 − 1.5 × 22) = 1164 mm²; 0.5 × 470 × 1164/1.10 + 355 × 3372/√3 | 100 kN | 939.8 kN | 0.11 OK

Bending at inner bolt column, net | M = 20.8 + 100 × 0.055 = 26.3 kNm; Wnet = 310 158 mm³; Mel = 110.1 kNm (EN 1993-1-1 6.2.5) | 26.3 kNm | 110.1 kNm | 0.24 OK

Beam web net shear at splice (with 15 mm access hole) | (501.9 − 15) × 10.1 − 5 × 22 × 10.1 = 3807 mm²; Vu = 3807 × 470/(√3 × 1.10) | 100 kN | 939 kN | 0.11 OK


Table 20


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Bolt shear | n Fv,Rd/√[(1 + αn)² + (βn)²] = 6 × 94.1/√(1 + 1.714²) | 150 | 284.4 | 0.53 OK

Bearing, fin plate | n/√[((1 + αn)/Fb,ver)² + (βn/Fb,hor)²] = 6/√[(1/148.7)² + (1.714/144.8)²] | 150 | 440.7 | 0.34 OK

Bearing, secondary web | 6/√[(1/137.5)² + (1.714/133.9)²] | 150 | 407.6 | 0.37 OK


Table 21


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Gross shear (SCI P358, with 1.27 bending allowance) | (hp tp/1.27) fy/(√3 γM0) = (430 × 12/1.27) × 355/√3 | 150 | 832.7 | 0.18 OK

Net shear (R10) | 12(430 − 6 × 22) × 470/(√3 × 1.10) | 150 | 882.1 | 0.17 OK

Block tearing (R5, Veff,2) | Ant = 12(50 − 11) = 468; Anv = 12(430 − 50 − 5.5 × 22) = 3108 mm²; 0.5 × 470 × 468/1.10 + 355 × 3108/√3 | 150 | 737.0 | 0.20 OK

In-plane bending | hp = 430 ≥ 2.73z = 327.6 mm, so bending need not be checked (SCI P358) | – | – | n/a

Long-plate LTB (SCI P358): zp = 120 > tp/0.15 = 80 mm, so the plate is long | λLT = 2.8√[zp hp/(1.5tp²)] = 43.3; fp,LT (BS 5950-1 Table 17, py = 355; Annex B.2 value ≈ 314 N/mm²) > 0.6fy = 213 N/mm², so VRd = Wel,p fy/zp = (12 × 430²/6) × 355/120 | 150 | 1094.0 | 0.14 OK


Table 22


Check | Equation and substitution | Ed | Rd | Util.

Beam web gross shear, whole section | Av = 14 400 − 2 × 228.2 × 17.3 + 36.5 × 17.3 = 7136 mm²; Vpl = 7136 × 355/√3 (EN 1993-1-1 6.2.6) | 300 kN | 1462.5 kN | 0.21 OK

Local strip gross shear | 430 × 11.1 × 355/√3 | 300 kN | 978.3 kN | 0.31 (< 0.5)

Local strip net shear | (430 − 132) × 11.1 × 470/(√3 × 1.10) | 300 kN | 816.0 kN | 0.37 OK

Local strip bending, net | Wnet = 270 234 mm³; Mel = 95.9 kNm | 36.0 kNm | 95.9 kNm | 0.38 OK

Interaction (EN 1993-1-1 6.2.8(2)) | VEd/Vpl,Rd = 0.31 ≤ 0.5, so no reduction of bending resistance | – | – | OK


Table 23


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Bolt group shear | 7 × 94.1/√(1 + 1.00²) | 400 | 465.7 | 0.86 OK (governs)

Bearing, plate | 7/√[(1/185.9)² + (1.00/217.2)²] | 400 | 988.5 | 0.40 OK

Bearing, secondary web | 7/√[(1/147.5)² + (1.00/172.3)²] | 400 | 784.2 | 0.51 OK


Table 24


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Gross (SCI P358) | (500 × 15/1.27) × 355/√3 | 400 | 1210.4 | 0.33 OK

Net (R10) | 15(500 − 7 × 22) × 470/(√3 × 1.10) | 400 | 1280.3 | 0.31 OK

Block tearing (R5, Veff,2) | Ant = 15(60 − 11) = 735; Anv = 15(500 − 70 − 6.5 × 22) = 4305 mm² | 400 | 1039.4 | 0.38 OK


Table 25


Check | Equation and substitution | Ed | Rd | Util.

Web gross shear | Av = 15 900 − 2 × 229 × 19.6 + 37.3 × 19.6 = 7654 mm²; 7654 × 345/√3 (EN 1993-1-1 6.2.6) | 400 kN | 1524.6 kN | 0.26 OK

Web net shear (7 holes) | (7654 − 7 × 22 × 11.9) × 470/(√3 × 1.10) | 400 kN | 1436.1 kN | 0.28 OK

Flange force | Ff = M/(h − tf) = 400/0.5926 = 675.0 kN vs Af fy = 229 × 19.6 × 345 | 675.0 kN | 1548.5 kN | 0.44 OK


Table 26


Check | Equation and substitution | Ed (N/mm²) | Rd (N/mm²) | Util.

Directional normal limit (R7) | σ⊥ ≤ 0.9fu/γM2 = 0.9 × 470/1.25 | 245.6 | 338.4 | 0.73 OK

Directional combined (R7) | √(σ⊥²) ≤ fu/(βwγM2) = 470/(0.9 × 1.25) | 245.6 | 417.8 | 0.59 OK


Table 27


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Bolt group shear | 3 × 94.1/√(1 + 1.625²) | 100 | 147.9 | 0.68 OK (governs)

Bearing, plate | 3/√[(1/148.7)² + (1.625/144.8)²] | 100 | 229.3 | 0.44 OK

Bearing, secondary web | 3/√[(1/112.8)² + (1.625/109.8)²] | 100 | 173.9 | 0.58 OK


Table 28


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Gross (SCI P358) | (220 × 12/1.27) × 355/√3 | 100 | 426.1 | 0.23 OK

Net (R10) | 12(220 − 66) × 470/(√3 × 1.10) | 100 | 455.9 | 0.22 OK

Block tearing (R5, Veff,2) | Ant = 12(50 − 11) = 468; Anv = 12(220 − 50 − 2.5 × 22) = 1380 mm² | 100 | 382.8 | 0.26 OK


Table 29


Check | Equation and substitution | Ed | Rd | Util.

Local web gross shear with cut-outs | hw = 363.4 − 31.4 = 332.0; Av = (332 − 50) × 9.1 = 2566 mm²; 2566 × 355/√3 | 100 kN | 526.0 kN | 0.19 OK

Local web net shear (3 holes) | (282 − 66) × 9.1 × 470/(√3 × 1.10) | 100 kN | 484.9 kN | 0.21 OK

Flange force | Ff = 100/(0.3634 − 0.0157) = 287.6 kN vs 173.2 × 15.7 × 355 | 287.6 kN | 965.3 kN | 0.30 OK

Lower PPBW, directional normal limit (R7) | σ⊥ = 287.6 × 10³/(12 × 173.2) vs 0.9fu/γM2 | 138.4 N/mm² | 338.4 N/mm² | 0.41 OK

Lower PPBW, simplified (R6) cross-check | 12 × 173.2 × 241.2 | 287.6 kN | 501.3 kN | 0.57 OK

Bottom connecting plate class (EN 1993-1-1 Table 5.2) | c = (173.2 − 9.1 − 2 × 10.2)/2 = 71.85 mm; c/t = 71.85/15.7 = 4.58 ≤ 9ε = 7.32 | – | – | Class 1


Table 30


Model | Resistance per flange | Rd (kN) | Util.

Simplified (R6), geometric throats, flange with 120° outer and 60° inner corners | (5.00 × 152.9 + 8.66 × 124.4) × 241.2 | 444.3 | 0.90 OK (governs)

Simplified (R6), flange with 60° outer and 120° inner corners | (8.66 × 152.9 + 5.00 × 124.4) × 241.2 | 469.4 | 0.85 OK

Simplified, nominal a = 0.7s = 7.0 mm (as used for the web weld) | 7.0 × 277.3 × 241.2 | 468.2 | 0.85 OK

Directional (R8): K = 1.095 at θ = 30°, 1.414 at θ = 60° | (1.414 × 5.00 × 152.9 + 1.095 × 8.66 × 124.4) × 241.2 | 545.4 | 0.73 OK


Table 31


Check | Equation and substitution | Ed (kN) | Rd (kN) | Util.

Bearing at the coped ends | (2 × 80 × 10 + 4185) × 345 | 692.8 | 1995.7 | 0.35 OK

Stiffener + web strip buckling | χ A fy/γM1 = 0.971 × 6185 × 345 | 692.8 | 2072.3 | 0.33 OK


Table 32


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Bolt group shear | 6 × 94.1/√(1 + 1.071²) | 300 | 385.2 | 0.78 OK

Bearing, plate | 6/√[(1/148.7)² + (1.071/144.8)²] | 300 | 600.1 | 0.50 OK

Bearing, 6.7 mm web | 6/√[(1/83.0)² + (1.071/80.9)²] | 300 | 335.0 | 0.90 OK


Table 33


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Gross (SCI P358) | (400 × 12/1.27) × 355/√3 | 300 | 774.6 | 0.39 OK

Net (R10) | 12(400 − 132) × 470/(√3 × 1.10) | 300 | 793.3 | 0.38 OK

Block tearing (R5, Veff,2) | Ant = 468; Anv = 12(400 − 50 − 5.5 × 22) = 2748 mm² | 300 | 663.2 | 0.45 OK


Table 34


Check | Equation and substitution | VEd (kN) | VRd (kN) | Util.

Web at bolt line, gross | 488.1 × 6.7 × 355/√3 (EN 1993-1-1 6.2.6) | 300 | 670.3 | 0.45 OK

Web at bolt line, net (6 holes) | (488.1 − 132) × 6.7 × 470/(√3 × 1.10) | 300 | 588.6 | 0.51 OK

Plain secondary section beyond haunch | Av = 5870 − 2 × 165.7 × 11.8 + 24.5 × 11.8 = 2249 mm²; Vpl = 2249 × 355/√3 | 300 | 460.9 | 0.65 OK

Haunch shear buckling | Vb,Rd = Vbw,Rd = χw fyw hw tw/(√3 γM1) = 1.0 × 355 × 488.1 × 6.7/√3 (depth at bolts, conservative; 704.6 kN with 513.1 mm) (Eqs 5.1, 5.2) | 300 | 670.3 | 0.45 OK


Table 35


Check | Equation and substitution | Ed (N/mm²) | Rd (N/mm²) | Util.

Directional normal limit (R7) | σ⊥ ≤ 0.9fu/γM2 = 0.9 × 470/1.25 | 313.6 | 338.4 | 0.93 OK (governs)

Directional combined (R7) | σ⊥ ≤ fu/(βwγM2) | 313.6 | 417.8 | 0.75 OK


Table 36


Check | Equation and substitution | Ed (kN) | Rd (kN) | Util.

Bolt shear, group | 6 × 94.1 | 200 | 564.5 | 0.35 OK

Bearing, tab (group rule) | 6 × min(94.1; 92.3; 98.7) | 200 | 553.7 | 0.36 OK

Bearing, gusset | 6 × min(94.1; 126.3) | 200 | 564.5 | 0.35 OK

Tab gross tension (EN 1993-1-1 Eq 6.6) | 125 × 12.5 × 355/1.0 | 200 | 554.7 | 0.36 OK

Tab net tension (Eq 6.7) | 0.9 × (125 − 44) × 12.5 × 470/1.10 | 200 | 389.4 | 0.51 OK

Tab block tearing, central (R5, Veff,1) | Ant = (55 − 22)12.5 = 412.5; Anv = 2(36 + 110 − 2.5 × 22)12.5 = 2275 mm²; 470 × 412.5/1.10 + 355 × 2275/√3 | 200 | 642.5 | 0.31 OK

Tab block tearing, edge blocks | Ant = 2(35 − 11)12.5 = 600 mm² | 200 | 722.6 | 0.28 OK

Gusset tension, 30° spread width | bw = 55 + 2 × 110 × tan30° = 182.0 mm; net 182.0 − 44 = 138.0 mm; 0.9 × 138.0 × 16 × 470/1.10 (gross: 182 × 16 × 355 = 1033.9 kN) | 200 | 849.2 | 0.24 OK

Gusset block tearing, supplementary | Ant = 33 × 16 = 528; Anv = 2(150 − 55)16 = 3040 mm² | 200 | 848.7 | 0.24 OK


Table 37


Check | Equation and substitution | Ed | Rd | Util.

Simplified (R6) | √(454.5² + 619.8²) vs a fvw,d = 5.6 × 222.8 | 768.6 N/mm | 1247.6 N/mm | 0.62 OK

Directional (R7), 90° T-fillet, q⊥ at 45° to throat | σ⊥ = τ⊥ = 619.8/(5.6√2) = 78.3; τ∥ = 454.5/5.6 = 81.2; √[78.3² + 3(78.3² + 81.2²)] | 210.4 N/mm² | 385.9 N/mm² | 0.55 OK

Directional normal limit | σ⊥ ≤ 0.9fu/γM2 | 78.3 N/mm² | 295.2 N/mm² | 0.27 OK


Table 38


Criterion | Expression and substitution | Fin-plate demand | Wall limit | Ratio | First mechanism

Per unit length, EN 1993-1-8 Table 7.13 punching basis (fy0/√3, two shear lines, γM5 = 1.0) | np = tp fy,p/γM0 = 10 × 275 = 2750 N/mm vs vp = 2t0 fy0/(√3 γM5) = 2 × 10 × 275/√3 | 2750 N/mm | 3175 N/mm | 0.87 | Fin-plate yield

SCI P358/CIDECT thickness limit (γM2 = 1.25, conservative) | tp ≤ t fu/(fy,p γM2) = 10 × 410/(275 × 1.25) | tp = 10 mm | 11.93 mm | 0.84 | Fin-plate yield


Table 39


Check | Equation and substitution | Ed | Rd | Util.

Prescribed transverse model, directional (R7/R8) | Fw,T,Rd = K a fvw,d L = 1.225 × 4.2 × 222.8 × 209.3; equivalently σ⊥ = τ⊥ = 123.2 N/mm², √(σ⊥² + 3τ⊥²) = 246.3 ≤ 385.9 N/mm² | 153.1 kN | 239.9 kN | 0.64 OK

Simplified cross-check (R6) | a fvw,d L = 4.2 × 222.8 × 209.3 | 153.1 kN | 195.8 kN | 0.78 OK

Normal-stress limit | σ⊥ = 123.2 ≤ 0.9fu/γM2 = 295.2 N/mm² | 123.2 | 295.2 | 0.42 OK


Table 40


Check | Equation and substitution | Ed (kN) | Rd (kN) | Util.

Gross shear (EN 1993-1-1 6.2.6) | Av = (501.9 − 2 × 15) × 10.1 = 4766 mm²; 4766 × 355/√3 | 100 | 976.9 | 0.10 OK

Net shear, five holes (EN 1993-1-8 connection zone; SCI P358 net-shear form) | Av,net = 4766 − 5 × 22 × 10.1 = 3655 mm²; 3655 × 470/(√3 × 1.10) | 100 | 901.7 | 0.11 OK


Table 41


Rule | Requirement | Fixed detail | Result

(8) Grade | Same as column | S275 = S275 | OK

(9) Width to root toe or weld toe | bs ≥ d = 200.3 mm | 200 mm, infill welds reach the root radius | OK (0.15 mm per side bridged by the weld)

(11) Thickness | ts ≥ twc = 12.8 mm | 15 mm | OK

(13) Slenderness | bs < 40εts = 40 × 0.924 × 15 = 554.6 mm | 200 mm | OK

(10) Length over effective widths | Cover row-1 tension width top (40 + 233/2 = 156.5 mm above beam top) to the compression width bottom (525.3 + 248/2 = 649.3 mm below): 805.8 mm | 725 mm | Not fully met: 81 mm short


Table 42


Row set | beff,t,wc (mm) | ω | Ft,wc,Rd reinforced (kN) | With twc only, row-1 groups (kN) | Unreinforced reference (kN)

1 | 233 | 0.799 | 884.4 | 696.3 | 587.0

2 | 243 | 0.787 | 908.1 | – | 600.5

3 | 243 | 0.787 | 908.1 | – | 600.5

1+2 | 332 | 0.682 | 1075.8 | 894.4 | 691.8

1+2+3 | 422 | 0.592 | 1186.2 | 1026.1 | 747.7

2+3 | 323 | 0.692 | 1062.0 | – | 684.6


Table 43


Row | Individual limit (kN) | Group limits (kN) | Ftr,Rd (kN) | hr (mm) | Ftr hr (kNm)

1 | min(CF 398; CW 884.4; EP 377) = 377 (end plate) | – | 377.0 | 565.3 | 213.1

2 | min(398; 908.1; 406; BW 675) = 398 | CF(1+2) 697 − 377 = 320; CW(1+2) 1075.8 − 377 = 698.8 | 320.0 | 465.3 | 148.9

3 | 398 | CF(2+3) 691 − 320 = 371; EP(2+3) 492; BW(2+3) 732; CW(2+3) 742; CF(1+2+3) 988 − 697 = 291; CW(1+2+3) 489 → 291 | 291.0, reduced to 174.9 | 375.3 | 65.6

Limits | ΣFt ≤ min(Fc,Rd = min(957.9; 1254.1); Vwp,Rd/β = 871.9) = 871.9 kN, so Σ = 988 is reduced by 116.1 kN at row 3 | – | Σ = 871.9 | – | Mj,Rd = 427.7