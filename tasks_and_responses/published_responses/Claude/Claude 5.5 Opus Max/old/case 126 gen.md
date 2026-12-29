[p1] Eurocode Steel Connection Verifications – 15 Cases

[p2] Oct 30, 2026 · @hanmo

[p3] 0 Common design basis (applies to all 15 reports)

[p4] All 15 fixed details are verified by the limit-state partial-factor method of EN 1990, using the component method of EN 1993-1-8 with EN 1993-1-1 and EN 1993-1-5. No worked example or reference solution was used. Utilisation U = action / resistance; U ≤ 1.0 passes.

[p5] Standards set used

[p6] Partial factors (EN 1993-1-1 6.1(1) and EN 1993-1-8 Table 2.1, values as set by the UK NA; the Singapore NA values are taken as identical)

[p7] If the net-section and block-tearing checks were instead made with γM2 = 1.25, every such resistance below would fall by 12 %; no verdict in this report changes, because those checks have large margins.

[p8] Steel strengths (EN 1993-1-1 3.2.1 with the NA reference to EN 10025-2: fy by thickness, fu = lower bound of the range)

[p9] E = 210 000 N/mm²; G = 81 000 N/mm² (EN 1993-1-1 3.2.6).

[p10] Bolts (EN 1993-1-8 Table 3.1, Table 3.4, 3.9; class 8.8: fyb = 640, fub = 800 N/mm²)

[p11] Bearing: Fb,Rd = k1 αb fu d t / γM2 (EN 1993-1-8 Table 3.4). For bolts loaded in two directions, the bearing resistance is evaluated separately for the vertical and horizontal components, each with the end/edge distances in that direction, and combined as √[(Fv,Ed/Fb,ver,Rd)² + (Fh,Ed/Fb,hor,Rd)²] ≤ 1 (SCI P358 directional bearing approach).

[p12] Welds (EN 1993-1-8 4.5.3)

[p13] Simplified method (4.5.3.3): fvw,d = fu / (√3 βw γM2) = 222.8 N/mm² for S275 and 241.2 N/mm² for S355; Fw,Rd = fvw,d a per unit length, independent of force direction (conservative).

[p14] Directional method (4.5.3.2): √[σ⊥² + 3(τ⊥² + τ∥²)] ≤ fu/(βw γM2) and σ⊥ ≤ 0.9 fu/γM2. For a force per unit length w perpendicular to the weld axis at angle θ to the throat plane this gives Fw,T,Rd = K Fw,L,Rd with K = √3 / √(1 + 2cos²θ) (SCI P363 weld tables): K = 1.225 for θ = 45°, 1.095 for θ = 30°, 1.414 for θ = 60°.

[p15] Combined longitudinal (FL) and transverse (FT) actions: (FL/Fw,L,Rd)² + (FT/Fw,T,Rd)² ≤ 1, equivalent to the directional criterion.

[p16] Weld metal is matching unless a case states otherwise; a joint between grades uses the weaker part (EN 1993-1-8 4.2(2)).

[p17] Section data are BS 4-1 / EN 10365 dimensions as tabulated in SCI P363. Root fillets are excluded where a member is idealised as three rectangles (two flanges and a clear web), which is stated in each case.

[p18] C039 – Bolted cover-plate splice, 457 × 191 × 67 UKB (BS EN + UK NA)

[p19] Result: all assessed components pass. Governing check: beam-web bearing at the corner web bolt, U = 0.88. Method: BS EN 1993-1-8 component checks with the UK NA; actions shared per SCI P398 beam-splice practice.

[p20] 2.1 Section data materials and factors

[p21] 457 × 191 × 67 UKB (SCI P363): h = 453.4, b = 189.9, tw = 8.5, tf = 12.7, r = 10.2 mm; A = 8550 mm²; Iy = 29 380 cm⁴.

[p22] S275 (EN 10025-2 via NA): all parts ≤ 16 mm, fy = 275, fu = 410 N/mm². M20 8.8: As = 245 mm², d0 = 22 mm, Fp,C = 0.7 fub As = 137.2 kN (EN 1993-1-8 3.9.1(2)).

[p23] γM0 = γM1 = 1.0; γM2 = 1.10 net section/block tearing (UK NA to BS EN 1993-1-1 NA.2.15); γM2 = 1.25 bolts/bearing; γM3,ser = 1.10 (UK NA to BS EN 1993-1-8, Table 2.1).

[p24] Category B (EN 1993-1-8 3.4.1(1)b, Table 3.2): SLS Fv,Ed,ser ≤ Fs,Rd,ser; ULS Fv,Ed ≤ Fv,Rd and Fv,Ed ≤ Fb,Rd.

[p25] Assumption: for sharing actions the beam is idealised as three rectangles (root fillets excluded). Af = 189.9 × 12.7 = 2412 mm²; Aw = (453.4 − 25.4) × 8.5 = 3638 mm²; ΣA = 8461 mm². If = 23 426 cm⁴, Iw = 8.5 × 428³/12 = 5554 cm⁴, ΣI = 28 980 cm⁴, Iw/ΣI = 0.1916.

[p26] 2.2 Distribution of splice actions

[p27] The web carries all shear V (150 / 100 kN). V acts at the joint centreline, so it is eccentric by e to each web bolt-group centroid.

[p28] 2.3 Bolt strengths and selected arrangement

[p29] Fv,Rd = αv fub As/γM2 = 0.6 × 800 × 245/1.25 = 94.1 kN per threaded plane (EN 1993-1-8 Table 3.4). Web bolts (double shear) 188.2 kN; flange bolts 94.1 kN.

[p30] Fs,Rd,ser = ks n μ Fp,C/γM3,ser (Eq. 3.6), ks = 1.0 (Table 3.6), μ = 0.5 (Table 3.7, Class A): web n = 2 → 1.0 × 2 × 0.5 × 137.2/1.1 = 124.7 kN; flange n = 1 → 62.4 kN.

[p31] Spacing (Table 3.3): smallest e1/e2 = 30 mm ≥ 1.2d0 = 26.4; p1 = 80 ≥ 2.2d0 = 48.4; p2 = 85 ≥ 2.4d0 = 52.8; compression p1 across joint 120 ≤ min(14t, 200) = 168 mm. Long-joint length Lj = 160 mm < 15d = 300 mm → βLf = 1.0 (3.8).

[p32] Flange bolts (compression flange governs, 6 bolts per half): ULS 409.61/6 = 68.3 kN ≤ 94.1 (U = 0.73); SLS 272.46/6 = 45.4 kN ≤ 62.4 (U = 0.73). Bearing is checked in 2.9.

[p33] Preloaded 8.8 bolts with Class A faying surfaces meet the Category B requirements; the arrangement is suitable.

[p34] 2.4 Web bolt group actions at ULS and SLS

[p35] Bolt coordinates from the group centroid: x = ±42.5 mm, y = 0, ±120 mm; Σr² = 6 × 42.5² + 4 × 120² = 68 437.5 mm². Corner bolt (elastic method): Fh = Mt y/Σr² + Nw/6; Fv = V/6 + Mt x/Σr².

[p36] ULS: Fh = 55.20 × 10³ × 120/68 437.5 + 64.49/6 = 96.79 + 10.75 = 107.5 kN; Fv = 150/6 + 55.20 × 10³ × 42.5/68 437.5 = 25.0 + 34.3 = 59.3 kN; FR = 122.8 kN ≤ Fv,Rd = 188.2 kN → U = 0.65. OK.

[p37] SLS: Fh = 64.42 + 7.17 = 71.6 kN; Fv = 16.7 + 22.8 = 39.5 kN; FR = 81.7 kN ≤ Fs,Rd,ser = 124.7 kN → U = 0.66. No slip.

[p38] 2.5 Flange plate tension and block tearing

[p39] Ft = 324.1 kN; plate 180 × 12 mm, two bolt lines at 120 mm gauge, e2 = 30 mm.

[p40] Npl,Rd = A fy/γM0 = 2160 × 275 = 594.0 kN (EN 1993-1-1 6.2.3, Eq. 6.6).

[p41] Nu,Rd = 0.9 Anet fu/γM2 = 0.9 × (180 − 44) × 12 × 410/1.1 = 547.5 kN (Eq. 6.7).

[p42] Block tearing (EN 1993-1-8 3.10.2(2), Eq. 3.9): Anv = 2 × (60 + 160 − 2.5 × 22) × 12 = 3960 mm². Centre block: Ant = (120 − 22) × 12 = 1176 mm² → 410 × 1176/1.1 + 275 × 3960/√3 = 438.3 + 628.7 = 1067 kN. Two edge strips: Ant = 2 × (30 − 11) × 12 = 456 mm² → 170.0 + 628.7 = 798.7 kN.

[p43] Governing Nt,Rd = 547.5 kN ≥ 324.1 kN → U = 0.59. OK.

[p44] 2.6 Flange plate compression buckling

[p45] Fc = 409.6 kN. EN 1993-1-8 Table 3.3 note: buckling between fasteners can be ignored when p1/t < 9ε = 8.32. Pitch 80/12 = 6.7 passes; the cross-joint gap 120/12 = 10.0 does not, so it is checked with Lcr = 0.6 × 120 = 72 mm (as specified).

[p46] i = t/√12 = 3.46 mm; λ̄ = (72/3.46)/(93.9ε) = 20.78/86.80 = 0.239 (EN 1993-1-1 6.3.1.3).

[p47] Curve c for a solid plate (Table 6.2), α = 0.49 (Table 6.1): Φ = 0.5[1 + 0.49(0.239 − 0.2) + 0.239²] = 0.538; χ = 0.980 (Eq. 6.49).

[p48] Nb,Rd = χ A fy/γM1 = 0.980 × 2160 × 275 = 582.1 kN ≥ 409.6 kN → U = 0.70. OK. No strut-action moment is added, as the splice is near a restraint.

[p49] 2.7 Web plates and beam web in shear

[p50] Web cover plates (2 × 340 × 10): gross Vpl,Rd = 6800 × 275/√3 = 1079.6 kN (EN 1993-1-1 Eq. 6.18). Net: Av,net = 2 × (340 − 3 × 22) × 10 = 5480 mm² → 5480 × 410/(√3 × 1.1) = 1179.3 kN. Block tearing per plate (EN 1993-1-8 Eq. 3.10): Anv = (50 + 240 − 2.5 × 22) × 10 = 2350 mm², Ant = (85 + 50 − 1.5 × 22) × 10 = 1020 mm² → 0.5 × 410 × 1020/1.1 + 275 × 2350/√3 = 563.2 kN, two plates 1126 kN. Governing 1079.6 kN ≥ 150 kN → U = 0.14. OK.

[p51] Beam web: Av = A − 2btf + (tw + 2r)tf = 8550 − 4823.5 + 367.0 = 4093.6 mm² ≥ ηhwtw = 3638 mm² (η = 1.0, UK NA). Vpl,Rd = 4093.6 × 275/√3 = 649.9 kN → U = 0.23. hw/tw = 50.4 ≤ 72ε/η = 66.6, so no shear buckling check (6.2.6(6)). Net section at the bolt line = (4093.6 − 3 × 22 × 8.5) × 410/(√3 × 1.1) = 760.2 kN (not governing). Block tearing does not apply to the unnotched web.

[p52] 2.8 Web plates under combined actions

[p53] Actions on the two plates: V = 150 kN, Nw = 64.5 kN, M = Mt = 55.20 kNm. This is conservative: the moment at the inner bolt-line net section is Mw + 0.07V = 48.8 kNm.

[p54] VEd/Vpl,Rd = 0.14 < 0.5, so fy is not reduced (EN 1993-1-1 6.2.8(2)).

[p55] Holes in the tension half (6.2.5(4), (5)): 0.9 × 2740 × 410/1.1 = 919 kN < 3400 × 275 = 935 kN, so holes are deducted.

[p56] Net properties: Inet = 2[10 × 340³/12 − 2 × 220 × 120² − 3 × 10 × 22³/12] = 5278 cm⁴; Wnet = 310.5 cm³; Anet = 5480 mm².

[p57] Elastic check (6.2.1(7)): σ = 55.20 × 10⁶/310 479 + 64 490/5480 = 177.8 + 11.8 = 189.6 N/mm² ≤ fy/γM0 = 275 → U = 0.69. OK.

[p58] 2.9 Separate bearing checks for the beam web and cover plates

[p59] EN 1993-1-8 Table 3.4: Fb,Rd = k1 αb fu d t/γM2; αb = min(αd, fub/fu = 1.95, 1.0), αd = e1/3d0 (end) or p1/3d0 − 1/4 (inner); k1 = min(2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5). Each direction uses that component's own geometry.

[p60] Beam web, combined directions: √[(107.5/139.4)² + (59.3/139.4)²] = 0.88 ≤ 1.0. OK (governs).

[p61] Each web cover plate: √[(53.8/124.2)² + (29.6/124.2)²] = 0.49. OK.

[p62] Flange cover plate 68.3/151.6 = 0.45; beam flange 0.36. OK. End-bolt bearing is used for both flanges, which is conservative for the compression flange.

[p63] Conclusion: the fixed Category B splice passes every assessed check (bolt shear and slip, flange-plate tension, block tearing and buckling, shear, combined actions and bearing). The minimum margin is beam-web bearing (U = 0.88). Not assessed: member resistance away from the splice and fatigue.

[p64] C041 – One-sided welded beam-to-column joint, 305 × 165 × 46 UKB to 533 × 210 × 82 UKB (BS EN + UK NA)

[p65] Result: the unstiffened column fails in both the tension zone (U = 1.42) and the compression zone (U = 1.75). The panel shear (U = 0.74) and the fixed stiffeners (tension U = 0.93, compression U = 0.76) pass, so the stiffened joint is adequate locally. Method: BS EN 1993-1-8 6.2.6 welded-joint components; stiffeners per BS EN 1993-1-5 9.1 and 9.4 with SCI P398 practice.

[p66] 2.1 Section data and resistance factors

[p67] Beam 305 × 165 × 46 UKB (SCI P363): h = 306.6, b = 165.7, tw = 6.7, tf = 11.8, r = 8.9 mm; A = 5875 mm²; Wpl,y = 720 cm³.

[p68] Column 533 × 210 × 82 UKB: hc = 528.3, bc = 208.8, twc = 9.6, tfc = 13.2, rc = 12.7 mm; A = 10 469 mm²; dwc = 476.5 mm.

[p69] S275, all parts ≤ 16 mm: fy = 275, fu = 410 N/mm²; ε = 0.924; E = 210 000 N/mm². γM0 = γM1 = 1.0 (UK NA to BS EN 1993-1-1).

[p70] Avc = A − 2bctfc + (twc + 2rc)tfc = 10 469 − 5512 + 462 = 5419 mm² ≥ ηhwtw = 4818 mm² (EN 1993-1-1 6.2.6(3)).

[p71] One-sided joint: β = 1 (EN 1993-1-8 Table 5.4), so ω = ω1 (Table 6.3). The column flanges are restrained in position, so the sway mode of web buckling is excluded (6.2.6.2(3)).

[p72] 2.2 Beam flange forces

[p73] z = hb − tfb = 294.8 mm (EN 1993-1-8 Figure 6.15, welded joint).

[p74] Ff = MEd/z = 170 × 10³/294.8 = 576.7 kN (tension in one flange, compression in the other).

[p75] Beam check (6.2.6.7): Mc,Rd = 720 × 275 = 198.0 kNm, giving Fc,fb,Rd = 198.0/0.2948 = 671.6 kN ≥ 576.7 kN (U = 0.86). VEd = 57 kN < 0.5Vpl,Rd = 0.5 × 357.7 kN, so Mc,Rd is not reduced.

[p76] 2.3 Unstiffened tension zone

[p77] Column web in transverse tension (6.2.6.3, Eq. 6.15–6.16): ab = 10/√2 = 7.07 mm; beff,t,wc = tfb + 2√2ab + 5(tfc + s) = 11.8 + 20.0 + 5(13.2 + 12.7) = 161.3 mm, with s = rc.

[p78] ω1 = 1/√[1 + 1.3(beff twc/Avc)²] = 1/√[1 + 1.3(161.3 × 9.6/5419)²] = 0.951.

[p79] Ft,wc,Rd = ω beff twc fy/γM0 = 0.951 × 161.3 × 9.6 × 275 = 404.9 kN.

[p80] Column flange in transverse bending (6.2.6.4.3, Eq. 6.20–6.22): k = (tfc/tfb)(fy,fc/fy,fb) = 1.12, so k = 1.0. beff,b,fc = twc + 2s + 7ktfc = 9.6 + 25.4 + 92.4 = 127.4 mm ≥ (fy,fb/fu,fb)bb = 111.1 mm, so the width condition of 6.2.6.4.3(3) is met. Ffc,Rd = 127.4 × 11.8 × 275 = 413.4 kN.

[p81] Governing unstiffened resistance 404.9 kN < 576.7 kN → U = 1.42, fails; tension stiffening is required.

[p82] 2.4 Unstiffened compression zone

[p83] Column web in transverse compression (6.2.6.2, Eq. 6.9): beff,c,wc = 161.3 mm (Eq. 6.10); kwc = 1.0, since no column axial or bending stress acts at the zone (6.2.6.2(2)).

[p84] λ̄p = 0.932√(beff dwc fy/(E twc²)) = 0.932√(161.3 × 476.5 × 275/(210 000 × 9.6²)) = 0.974 > 0.72, so ρ = (λ̄p − 0.2)/λ̄p² = 0.816 (Eq. 6.13–6.14).

[p85] Fc,wc,Rd = min(ωkwc beff twc fy/γM0 = 404.9; ωkwcρ beff twc fy/γM1 = 330.3) = 330.3 kN.

[p86] 330.3 kN < 576.7 kN → U = 1.75, fails; compression stiffening is required. The beam flange itself passes (2.2, U = 0.86).

[p87] 2.5 Column web panel shear

[p88] Applicability: dwc/twc = 476.5/9.6 = 49.6 ≤ 69ε = 63.8 (6.2.6.1(1)).

[p89] Vwp,Rd = 0.9 fy Avc/(√3γM0) = 0.9 × 275 × 5419/√3 = 774.3 kN (Eq. 6.7).

[p90] Vwp,Ed = (Mb1,Ed − Mb2,Ed)/z − (Vc1,Ed − Vc2,Ed)/2 = 170 × 10³/294.8 = 576.7 kN (EN 1993-1-8 5.3(3), Eq. 5.3). Column shears are not supplied and are taken as zero, which is conservative for this one-sided case.

[p91] 576.7 ≤ 774.3 kN → U = 0.74. OK, with no supplementary web plate needed. The stiffener frame bonus Vwp,add,Rd (6.2.6.1(4)) is not needed.

[p92] 2.6 Fixed tension stiffeners

[p93] Pair of partial-depth plates, 90 × 15 mm, 225 mm long, with 15 mm corner chamfers.

[p94] Fit: bs = 90 mm ≤ (bc − twc)/2 = 99.6 mm. The total stiffener width 2 × 90 + 9.6 = 189.6 mm exceeds the beam flange width of 165.7 mm.

[p95] Tension resistance at the chamfered (net) section, carrying the full flange force with no web share (conservative): As,net = 2 × (90 − 15) × 15 = 2250 mm². Ns,Rd = 2250 × 275/γM0 = 618.8 kN ≥ 576.7 kN → U = 0.93. OK.

[p96] Load transfer into the column web along the stiffener length (two web shear planes, EN 1993-1-1 Eq. 6.18): 2 × 225 × 9.6 × 275/√3 = 685.9 kN ≥ 576.7 kN → U = 0.84. OK.

[p97] The arrangement is adequate. Column-flange bending (2.3) is suppressed by the stiffeners.

[p98] 2.7 Fixed compression stiffeners

[p99] Pair of full-depth plates, 80 × 10 mm, between the column flanges, with 15 mm chamfers.

[p100] Outstand: 80/10 = 8.0 ≤ 9ε = 8.32 (EN 1993-1-1 Table 5.2), so Class 1. Torsional buckling (EN 1993-1-5 9.2.1(8)): It/Ip = (10/80)² = 0.0156 ≥ 5.3fy/E = 0.0069. OK.

[p101] Bearing at the loaded flange (net stiffener area plus the unstiffened web yield resistance; web buckling is checked on the cruciform below): 2 × (80 − 15) × 10 × 275 + 404.9 = 357.5 + 404.9 = 762.4 kN ≥ 576.7 kN → U = 0.76. OK.

[p102] Buckling (EN 1993-1-5 9.1(2) and 9.4(2)): the effective section is the stiffeners plus 15εtw = 133.1 mm of web each side, giving a web strip 276.2 mm wide. A = 10 × 169.6 + 266.2 × 9.6 = 4252 mm²; I = 10 × 169.6³/12 + 266.2 × 9.6³/12 = 408.5 cm⁴; i = 31.0 mm.

[p103] Buckling length l = clear distance between flanges = 528.3 − 2 × 13.2 = 501.9 mm (as specified). λ̄ = (501.9/31.0)/86.8 = 0.187 ≤ 0.2, so χ = 1.0 (curve c, EN 1993-1-1 6.3.1.2(4)).

[p104] Nb,Rd = 4252 × 275 = 1169 kN ≥ 576.7 kN → U = 0.49. OK.

[p105] 2.8 Verification conclusion and scope

[p106] With the fixed stiffeners, the local column resistance is adequate for MEd = 170 kNm. The governing component is the tension stiffener section (U = 0.93). Not verified: the beam-flange and beam-web welds, and the stiffener welds, whose sizes are not supplied. These welds must develop the stiffener forces. The column member and the global joint classification are also outside the scope.

[p107] C110 – Tension rod Ø50 to plate: flare-groove and slotted fillet weld options (SS EN + Singapore NA)

[p108] Result: the rod gross section passes (U = 0.37). Option 1 flare-groove welds pass (U = 0.82 by the directional method). Option 2 fillet welds pass (U = 0.90). Method: SS EN 1993-1-1 6.2.3 for the rod; SS EN 1993-1-8 4.5.3 for welds; weld design action 2 × 200 = 400 kN, as specified.

[p109] 2.1 Material and rod resistance

[p110] S275 rod, plate and matching weld metal: fu = 410 N/mm² (EN 10025-2, 3–100 mm); βw = 0.85 (SS EN 1993-1-8 Table 4.1). γM0 = 1.0, γM2 = 1.25 (Singapore NA). fvw,d = fu/(√3βwγM2) = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm² (Eq. 4.4).

[p111] Rod design yield strength fy = 275 N/mm², as specified. EN 10025-2 would give 255 N/mm² for a 40–63 mm bar, which would still give 500.7 kN and pass.

[p112] A = π × 25² = 1963.5 mm²; Npl,Rd = A fy/γM0 = 1963.5 × 275/1.0 = 540.0 kN (Eq. 6.6).

[p113] NEd = 200 kN ≤ 540.0 kN → U = 0.37. OK.

[p114] 2.2 Option 1 flare groove welds

[p115] Model: two longitudinal runs of L = 150 mm, one each side of the rod at the plate surface. Throat a = 3R/8 = 3 × 25/8 = 9.375 mm (assigned, as specified). The amplified action Fw = 400 kN acts along the rod axis at e = R = 25 mm from the plate surface. Treatment: a partial-penetration groove weld designed as a deep-penetration fillet (SS EN 1993-1-8 4.7.2(1)).

[p116] Moment on the weld group: M = 400 × 25 = 10 000 kNmm. It is resisted by forces normal to the plate, varying linearly along the two runs. Weld-line modulus Zw = 2L²/6 = 7500 mm.

[p117] Longitudinal force: fL = 400/(2 × 150) = 1.333 kN/mm.

[p118] Transverse (peel) force at the run ends: fT = M/Zw = 10 000/7500 = 1.333 kN/mm.

[p119] Throat stresses with θ = 45° between fT and the throat plane: σ⊥ = τ⊥ = 1333 × 0.707/9.375 = 100.5 N/mm²; τ∥ = 1333/9.375 = 142.2 N/mm².

[p120] Directional method (4.5.3.2, Eq. 4.1): √[100.5² + 3(100.5² + 142.2²)] = 317.9 N/mm² ≤ fu/(βwγM2) = 385.9 N/mm². Also σ⊥ = 100.5 ≤ 0.9fu/γM2 = 295.2 N/mm². U = 0.82. OK.

[p121] Equivalent per-length form: Fw,L,Rd = 222.8 × 9.375 = 2.089 kN/mm; Fw,T,Rd = K Fw,L,Rd = 1.225 × 2.089 = 2.558 kN/mm, with K = √3/√(1 + 2cos²45°). (1.333/2.089)² + (1.333/2.558)² = 0.679, so √ = 0.82.

[p122] The simplified method (4.5.3.3) is also satisfied: √(1.333² + 1.333²) = 1.886 ≤ 2.089 kN/mm (U = 0.90).

[p123] Detailing: L = 150 mm ≥ max(30 mm, 6a = 56 mm) (4.5.2(2)); L ≤ 150a, so βLw = 1.0 (4.11). Qualifying a procedure to achieve a = 3R/8 with GMAW is outside the task.

[p124] 2.3 Option 2 symmetric fillet welds

[p125] Model: four longitudinal runs of 100 mm with a = 5 mm, symmetric about the 25 mm plate. There is no eccentricity, so the force is shared equally.

[p126] fL = 400/(4 × 100) = 1.000 kN/mm.

[p127] Fw,Rd = fvw,d a = 222.8 × 5 = 1.114 kN/mm (4.5.3.3, Eq. 4.3). As a stress check: τ∥ = 200 N/mm², and √3 × 200 = 346 ≤ 385.9 N/mm².

[p128] 1.000 ≤ 1.114 kN/mm → U = 0.90. OK.

[p129] Detailing: 100 mm ≥ max(30, 6a = 30) mm; a ≥ 3 mm; Lw ≤ 150a, so βLw = 1.0.

[p130] Conclusion: the rod gross section and both fixed weld options are adequate for the specified 400 kN weld design action. Option 1 is the less utilised arrangement (0.82 against 0.90). Outside the stated scope and not verified: the plate, and the slotted-rod net section at the slot end. That net section is not a minor check. For a 25 mm slot through the full diameter, Anet ≈ 768 mm² and Nu,Rd = 0.9Anet fu/γM2 ≈ 258 kN (indicative only, slot geometry not supplied).

[p131] C111 – Rod and turnbuckle assembly: connecting plate, single M24 bolt, support welds (SS EN + Singapore NA)

[p132] Result: all assessed components pass for 80 kN. Governing check: bolt shear, U = 0.59. Method: SS EN 1993-1-1 6.2.3 for the plate; SS EN 1993-1-8 Table 3.4 and 3.6.1(10) for the bolt; 4.3.2.1, 4.5.2 and 4.5.3.2 for skewed fillet welds.

[p133] 2.1 Connecting plate in tension

[p134] Plate 120 × 15 mm, S275 (t ≤ 16 mm): fy = 275, fu = 410 N/mm²; γM0 = 1.0, γM2 = 1.10 (Singapore NA, as stated in the common basis).

[p135] Npl,Rd = 120 × 15 × 275/1.0 = 495.0 kN (Eq. 6.6).

[p136] Nu,Rd = 0.9Anet fu/γM2 = 0.9 × (120 − 26) × 15 × 410/1.1 = 473.0 kN (Eq. 6.7). With γM2 = 1.25 it would be 416.2 kN.

[p137] With one bolt, block tearing reduces to end tear-out: 2(e1 − d0/2)t fy/√3 = 2 × 47 × 15 × 275/√3 = 223.9 kN. This is also covered by αd in bearing (2.2).

[p138] Nt,Rd = 473.0 kN ≥ 80 kN → U = 0.17. OK.

[p139] 2.2 Bolt shear and plate bearing

[p140] M24 8.8, As = 353 mm², d0 = 26 mm. Fv,Rd = 0.6 × 800 × 353/1.25 = 135.6 kN for one threaded plane (Table 3.4). U = 80/135.6 = 0.59. OK.

[p141] Spacing (Table 3.3): e1 = 60 mm and e2 = 60 mm, both ≥ 1.2d0 = 31.2 mm.

[p142] Bearing (Table 3.4): αb = min(e1/3d0 = 60/78 = 0.769; fub/fu = 1.95; 1.0) = 0.769. k1 = min(2.8 × 60/26 − 1.7 = 4.76; 2.5) = 2.5. Fb,Rd = 2.5 × 0.769 × 410 × 24 × 15/1.25 = 227.1 kN.

[p143] Single-lap joint with one bolt row (3.6.1(10)): Fb,Rd ≤ 1.5fu d t/γM2 = 1.5 × 410 × 24 × 15/1.25 = 177.1 kN, which governs. Hardened washers are required under the head and the nut.

[p144] 80 ≤ 177.1 kN → U = 0.45. OK.

[p145] 2.3 Support attachment welds

[p146] Two 120 mm segments with 10 mm equal legs and matching S275 metal: βw = 0.85, fu/(βwγM2) = 385.9 N/mm². Both fusion-face angles, 60° and 120°, lie within the 60–120° range allowed for fillet welds (4.3.2.1(1)).

[p147] Effective throat = height of the inscribed triangle (4.5.2(1), Figure 4.3): a = z cos(ψ/2). Upper (ψ = 60°): a = 10cos30° = 8.66 mm. Lower (ψ = 120°): a = 10cos60° = 5.00 mm.

[p148] Transverse force F at angle θ to the throat plane: σ⊥ = F sinθ/a, τ⊥ = F cosθ/a, τ∥ = 0. Eq. 4.1 then gives Fw,T,Rd = a fu/[βwγM2√(1 + 2cos²θ)].

[p149] The second criterion of Eq. 4.1 is met with a large margin: upper σ⊥ = 381.7 × sin30°/8.66 = 22.0 N/mm² and lower σ⊥ = 285.0 × sin60°/5.0 = 49.4 N/mm², both ≤ 0.9fu/γM2 = 295.2 N/mm².

[p150] Cross-check by the simplified method (4.5.3.3): (8.66 + 5.00) × 222.8 × 120 = 365.2 kN ≥ 80 kN (U = 0.22).

[p151] Detailing: L = 120 mm ≥ max(30, 6a); a ≥ 3 mm. OK.

[p152] Conclusion: the connecting plate (U = 0.17), the M24 bolt in shear (U = 0.59), plate bearing (U = 0.45) and the support welds (U = 0.18) are adequate for 80 kN. As stated in the task, this does not cover the turnbuckle rating, the threaded-rod resistance or the supporting member.

[p153] C112 – Stiffened extended fin plate: classification, L-section moment, welds (SS EN + Singapore NA)

[p154] Result: stiffening changes the fin plate from long to short. The elastic first-yield criterion is not strictly met: MEd = 5.00 kNm against Mel,Rd = 4.99 kNm, U = 1.002, a 0.2 % shortfall. The welds pass (U = 0.40 and 0.44). The plastic resistance (9.03 kNm) is reported as supplementary only and does not change this verdict. Method: SCI P358 fin-plate classification; SS EN 1993-1-1 6.2.5 elastic resistance; SS EN 1993-1-8 4.5.3.

[p155] 2.1 Fin plate classification

[p156] SCI P358 classifies a fin plate as short when tp/zp ≥ 0.15, i.e. zp ≤ 10/0.15 = 66.7 mm here. A long fin plate needs the lateral–torsional buckling check.

[p157] Before stiffening: tp/zp = 10/137.4 = 0.073 < 0.15 → long fin plate.

[p158] After stiffening: tp/zp = 10/50 = 0.20 ≥ 0.15 → short fin plate. Fin-plate LTB no longer governs.

[p159] 2.2 Governing section geometry

[p160] The L is made of the stiffener rectangle (100 × 12 mm) and the clear fin-plate leg (10 × 72.4 mm) directly below it, with no overlap: total depth 84.4 mm, width 100 mm. Axis: the L bends about its axis parallel to the stiffener width. This carries the fin-plate in-plane moment at the new effective support.

[p161] Areas: A1 = 1200 mm² (centroid 78.4 mm above the leg tip); A2 = 724 mm² (36.2 mm); A = 1924 mm².

[p162] Neutral axis: ȳ = (1200 × 78.4 + 724 × 36.2)/1924 = 62.52 mm above the leg tip, 21.88 mm below the stiffener top.

[p163] I = 100 × 12³/12 + 1200 × 15.88² + 10 × 72.4³/12 + 724 × 26.32² = 113.5 cm⁴.

[p164] Wel,min = 113.48 × 10⁴/62.52 = 18.15 cm³ (leg tip); Wel,top = 51.87 cm³.

[p165] Class (SS EN 1993-1-1 Table 5.2): stiffener outstand beyond the leg 90/12 = 7.5 and leg 72.4/10 = 7.24, both ≤ 9ε = 8.32, so Class 1. S275, t ≤ 16 mm: fy = 275 N/mm²; γM0 = 1.0.

[p166] 2.3 Elastic nominal moment check

[p167] MEd = VEd × zeff = 100 × 0.050 = 5.00 kNm, the moment at the effective support line after stiffening. The task reserves the 100 mm arm for the primary attachment welds (2.5).

[p168] Mel,Rd = Wel,min fy/γM0 = 18 151 × 275/1.0 = 4.99 kNm (SS EN 1993-1-1 Eq. 6.14 with Wel).

[p169] U = 5.00/4.99 = 1.002. The first-yield criterion is not met, by 0.2 %. The fixed L reaches first yield at the leg tip at 99.8 kN shear.

[p170] 2.4 Supplementary ideal plastic resistance

[p171] Equal-area plastic neutral axis: 962 mm² each side, so the axis lies 9.62 mm below the stiffener top.

[p172] Wpl = 100 × 9.62²/2 + 100 × 2.38²/2 + 724 × (2.38 + 36.2) = 32.84 cm³. Shape factor 1.81.

[p173] Mpl = 32 842 × 275 = 9.03 kNm, giving U = 0.55. This is supplementary information only. It shows reserve beyond first yield, but it is not the specified acceptance criterion.

[p174] 2.5 Weld resistance

[p175] All welds have an 8 mm leg and a = 5.6 mm, matching S275 (βw = 0.85). Fw,Rd = fu a/(√3βwγM2) = 410 × 5.6/(√3 × 0.85 × 1.25) = 1.248 kN/mm (SS EN 1993-1-8 4.5.3.3).

[p176] Stiffener to fin plate: one 290 mm run only (the internal weld is inaccessible). Longitudinal fL = 100/290 = 0.345 kN/mm. Transverse force from the 5.00 kNm moment, elastic over the run: fT = 6M/L² = 6 × 5000/290² = 0.357 kN/mm. Resultant = 0.496 kN/mm ≤ 1.248 → U = 0.40. OK (directional method gives 0.36). Because this run is single-sided, the eccentricity rule of 4.12(2) applies. Root tension must be prevented by the fin plate's own support weld, which is outside this scope.

[p177] Two primary attachment runs of 100 mm, 446 mm apart: direct shear 100/2 = 50 kN per run, so 0.500 kN/mm. Nominal moment V × 100 mm (stiffener projection) = 10.0 kNm, resisted as a couple: 10 000/446 = 22.4 kN per run, so 0.224 kN/mm along the run. Resultant = 0.548 kN/mm ≤ 1.248 → U = 0.44. OK.

[p178] Conclusion: the stiffener makes the fin plate short (no LTB check needed) and its welds are adequate. The local L-section sits exactly at the specified elastic limit and fails it by 0.2 % (U = 1.002). It is therefore not verified on the governing first-yield criterion, even though the supplementary plastic check passes. Outside the scope: the bolt group and the overall beam resistance.

[p179] C114 – Hybrid beam splice, UB 533 × 210 × 92 S355: welded top flange, bolted web and bottom flange (SS EN + Singapore NA)

[p180] Result: all assessed bolted components pass. Governing check: ULS slip of the corner web bolt, U = 0.67. Method: Category C slip-resistant bolts (SS EN 1993-1-8 3.4.1(1)c); moment shared by elastic second moments; elastic web bolt group.

[p181] 2.1 Reference data and material basis

[p182] UB 533 × 210 × 92 (SCI P363): h = 533.1, b = 209.3, tw = 10.1, tf = 15.6, r = 12.7 mm; A = 11 738 mm².

[p183] S355 (EN 10025-2): t ≤ 16 mm, so fy = 355 and fu = 470 N/mm² for the beam, the 12 mm web plate and the 16 mm flange plate. ε = 0.814.

[p184] M20 8.8 preloaded bolts, d0 = 22 mm; Fp,C = 0.7 × 800 × 245 = 137.2 kN (3.9.1(2)).

[p185] Factors: γM0 = 1.0; γM2 = 1.10 (net/block, SS EN 1993-1-1 NA as adopted); γM2 = 1.25 (bearing); γM3 = 1.25 (ULS slip, SS EN 1993-1-8 Table 2.1).

[p186] Hybrid joint: SS EN 1993-1-8 2.4(3) normally forbids sharing load between fasteners of different stiffness. 3.9.3 permits it for Category C bolts when the final tightening follows welding, which is specified. The bolts are therefore designed not to slip at ULS.

[p187] 2.2 Distribution of actions

[p188] Three-rectangle idealisation, root fillets excluded:

[p189] Af = 209.3 × 15.6 = 3265 mm²; If = 43 734 cm⁴; Iw = 10.1 × 501.9³/12 = 10 641 cm⁴; Iw/ΣI = 0.1957.

[p190] Web moment Mw = 100 × 0.1957 = 19.57 kNm; flange moment Mf = 80.43 kNm.

[p191] Bottom-flange tension Ft = Mf/(h − tf) = 80.43/0.5175 = 155.4 kN. The welded top flange carries an equal compression, outside the scope.

[p192] Web: VEd = 100 kN, NEd = 0. The bolt-group centroid lies 55 + 80/2 = 95 mm from the joint, so Mt = Mw + V e = 19.57 + 100 × 0.095 = 29.07 kNm.

[p193] Web group of 10 bolts (x = ±40 mm; y = 0, ±80, ±160 mm): Σr² = 10 × 40² + 4(80² + 160²) = 144 000 mm².

[p194] Corner bolt: Fh = 29.07 × 10³ × 160/144 000 = 32.3 kN; Fv = 100/10 + 29.07 × 10³ × 40/144 000 = 10.0 + 8.1 = 18.1 kN; FR = 37.0 kN.

[p195] Bottom-flange bolts: 155.4/8 = 19.4 kN per bolt.

[p196] 2.3 Preloaded bolt slip resistance

[p197] Fs,Rd = ks n μ Fp,C/γM3 = 1.0 × 1 × 0.5 × 137.2/1.25 = 54.9 kN (Eq. 3.6; ks from Table 3.6; μ = 0.5 Class A from Table 3.7; one interface).

[p198] Web corner bolt 37.0 ≤ 54.9 kN → U = 0.67. OK.

[p199] Flange bolt 19.4 ≤ 54.9 kN → U = 0.35. OK.

[p200] Long joint: 240 mm < 15d, so βLf = 1.0.

[p201] 2.4 Bolt bearing in web splice components

[p202] SS EN 1993-1-8 Table 3.4 (fub/fu = 1.70). Each direction uses that part's own edge geometry, and the two directions are combined as in the common basis.

[p203] Web plate: √[(32.3/170.9)² + (18.1/205.1)²] = 0.21. OK.

[p204] Beam web: √[(32.3/143.8)² + (18.1/182.7)²] = 0.25. OK.

[p205] 2.5 Lower flange bearing and tension

[p206] Bearing (e1 = e2 = 50 mm, p1 = 80, gauge 109.3 mm, so αb = 0.758 and k1 = 2.5): cover plate 16 mm 227.9 kN; beam flange 15.6 mm 222.2 kN. Per bolt 19.4 kN → U = 0.09. OK.

[p207] Cover plate (209.3 × 16): Npl,Rd = 1188.8 kN; Nu,Rd = 0.9 × 2645 × 470/1.1 = 1017.0 kN. Category C needs Nnet,Rd = Anet fy/γM0 = 2645 × 355 = 938.9 kN (SS EN 1993-1-1 6.2.3(4)), which governs. U = 155.4/938.9 = 0.17. OK.

[p208] Block tearing of the cover plate (Eq. 3.9): Anv = 2(50 + 240 − 3.5 × 22) × 16 = 6816 mm². Edge strips give Ant = 1248 mm² and 1930 kN. OK.

[p209] Perforated beam tension flange: Nnet,Rd = (209.3 − 44) × 15.6 × 355 = 915.4 kN ≥ 155.4 kN (U = 0.17). The 6.2.5(4) test fails: 0.9Af,net fu/γM2 = 991.6 kN < Af fy = 1159.1 kN. The holes must therefore be deducted in any bending resistance of the beam at the splice. This is noted, but member bending is outside the scope.

[p210] 2.6 Web cover plate shear and moment

[p211] Plate 440 × 12 mm, S355; single plate.

[p212] Shear: gross Vpl,Rd = 5280 × 355/√3 = 1082.2 kN; net (5 holes) 3960 × 470/(√3 × 1.1) = 976.9 kN. Block tearing (Eq. 3.10): Anv = (380 − 4.5 × 22) × 12 = 3372 mm², Ant = (130 − 1.5 × 22) × 12 = 1164 mm², giving 939.8 kN.

[p213] Shear check: governing 939.8 kN ≥ 100 kN → U = 0.11. Since V/Vpl = 0.09 < 0.5, fy is not reduced.

[p214] Bending: the tension-zone test (6.2.5(5)) gives 761 < 937 kN, so holes are deducted. Inet = 8518 − 1695 = 6823 cm⁴; Wnet = 310.2 cm³; Mel,net = 110.1 kNm.

[p215] Bending check: Mt = 29.07 kNm ≤ 110.1 kNm → U = 0.26. OK. Mt is conservative; the inner-line value is 25.1 kNm.

[p216] 2.7 Beam web shear at the access hole

[p217] Below the 15 mm access hole, the section is a T: the web over 533.1 − 2 × 15.6 − 15 = 486.9 mm plus the bottom flange. Av = 0.9(A − btf) = 0.9(486.9 × 10.1 + 69) = 4488 mm² (SS EN 1993-1-1 6.2.6(3)e).

[p218] Vpl,Rd = 4488 × 355/√3 = 919.9 kN.

[p219] Net through 5 holes: (486.9 − 110) × 10.1 × 470/(√3 × 1.1) = 939.1 kN.

[p220] hw/tw = 49.7 ≤ 72ε/η = 58.6, so there is no shear buckling (6.2.6(6)).

[p221] 100 ≤ 919.9 kN → U = 0.11. OK.

[p222] 2.8 Conclusion and task boundary

[p223] Within the bolted-component scope, the splice is adequate. Utilisations: slip 0.67 (governs), web bearing 0.25, flange bearing 0.09, flange net tension 0.17, web plate 0.11 in shear and 0.26 in bending, and beam web at the access hole 0.11. Not assessed: the upper-flange weld and the joint's resistance classification. The net-flange deduction affects member bending only.

[p224] C115 – Double fin plate, UB 610 × 229 × 113 secondary to primary, S355 (SS EN + Singapore NA)

[p225] Result: all assessed components pass. Governing check: bolt shear in the eccentric group, U = 0.53. The C-weld follows (U = 0.50). Method: SCI P358 fin-plate checks with SS EN 1993-1-8 resistances. Each assembly carries 300/2 = 150 kN through six bolts.

[p226] 2.1 Reference data and material basis

[p227] UB 610 × 229 × 113 (SCI P363): h = 607.6, b = 228.2, tw = 11.1, tf = 17.3, r = 12.7 mm. S355: web fy = 355 (t ≤ 16), fu = 470 N/mm².

[p228] Plates 12 mm S355: fy = 355, fu = 470 N/mm². M20 8.8 bolts, non-preloaded, threads in the single shear plane, d0 = 22 mm.

[p229] Factors: γM0 = γM1 = 1.0; γM2 = 1.10 (net/block); γM2 = 1.25 (bolts/bearing/welds). Weld βw = 0.90.

[p230] Plate geometry: hp = 430 mm; lower e1 = 50 mm; derived upper e1 = 430 − 50 − 5 × 60 = 80 mm; e2 = 50 mm; z = 120 mm.

[p231] 2.2 Eccentric bolt group shear

[p232] Per assembly: V = 150 kN; M = Vz = 150 × 0.120 = 18.0 kNm. Bolts at y = ±30, ±90, ±150 mm, so Σy² = 63 000 mm².

[p233] Top/bottom bolt: Fh = 18 000 × 150/63 000 = 42.9 kN; Fv = 150/6 = 25.0 kN; FR = 49.6 kN. This equals the SCI P358 form V√[1 + (nβ)²]/n with β = 6z/[n(n + 1)p1] = 0.286.

[p234] Fv,Rd = 0.6 × 800 × 245/1.25 = 94.1 kN (SS EN 1993-1-8 Table 3.4). 49.6 ≤ 94.1 kN → U = 0.53. OK.

[p235] 2.3 Directional bearing in the connected components

[p236] Table 3.4 resistances. Vertical: αb = min(50/66, 60/66 − 1/4, 1.0) = 0.659 (inner bolts govern), k1 = min(2.8 × 50/22 − 1.7, 2.5) = 2.5. Horizontal: αb = e2/3d0 = 0.758, k1 = min(2.8 × 50/22 − 1.7, 1.4 × 60/22 − 1.7, 2.5) = 2.12.

[p237] Both pass; the secondary web governs at U = 0.37.

[p238] 2.4 Plate shear and block tearing

[p239] Gross shear (SCI P358): VRd,g = hp tp fy/(1.27√3γM0) = 430 × 12 × 355/(1.27√3) = 832.7 kN.

[p240] Net shear: tp(hp − 6d0) fu/(√3γM2) = 12 × 298 × 470/(√3 × 1.1) = 882.1 kN.

[p241] Block tearing (Eq. 3.10): the bolts load the plate downwards, so the tension plane is at the top bolt and the shear plane runs down to the plate bottom. Ant = 12(50 − 11) = 468 mm²; Anv = 12(430 − 80 − 5.5 × 22) = 2748 mm². Veff,2,Rd = 0.5 × 470 × 468/1.1 + 355 × 2748/√3 = 663.2 kN. The opposite pattern gives 737.0 kN.

[p242] Governing 663.2 kN ≥ 150 kN → U = 0.23. OK.

[p243] 2.5 Long plate and secondary web checks

[p244] Classification (SCI P358): tp/z = 12/120 = 0.10 < 0.15, so the plate is long and lateral-torsional buckling must be checked. Plate in-plane bending needs no separate check, since hp = 430 ≥ 2.73z = 328 mm.

[p245] Long-plate resistance (SCI P358): VRd = min[Wel/z × fp,LT/(0.6γM1); Wel fy/(zγM0)], with Wel = 12 × 430²/6 = 369.8 cm³. Slenderness λLT = 2.8√(zhp/1.5tp²) = 43.3, giving λ̄LT = 43.3/76.4 = 0.566.

[p246] fp,LT: P358 cites the BS 5950-1 Table 17 value. A conservative stand-in is SS EN 1993-1-1 6.3.2.2, curve d: χLT = 0.733, fp,LT = 260 N/mm². This exceeds 0.6fy = 213 N/mm², so the yield term governs: VRd = 369 800 × 355/120 = 1094 kN (LTB term 1337 kN).

[p247] Long-plate check: 150 kN ≤ 1094 kN → U = 0.14. OK.

[p248] Secondary web (local): both assemblies bolt into the one web, so VEd = 300 kN and MEd = 300 × 0.12 = 36.0 kNm at the bolt line.

[p249] The local web depth is not supplied, which is an unresolved input. The lower bound consistent with the stated ≥ 50 mm end distances is adopted: hw = 50 + 300 + 50 = 400 mm (double-notched rectangle).

[p250] Web shear: Vpl,Rd = 400 × 11.1 × 355/√3 = 910.0 kN; net (6 holes) = 268 × 11.1 × 470/(√3 × 1.1) = 733.8 kN → U = 0.41. OK.

[p251] Interaction (SCI P358): VEd/Vpl,Rd = 0.33 ≤ 0.5, so there is no reduction and Mc,Rd = fy Wel/γM0. With holes deducted (conservative), Wnet = 218.8 cm³ and Mc,Rd = 77.7 kNm. 36.0 ≤ 77.7 kNm → U = 0.46. OK (U = 0.34 on the gross section).

[p252] 2.6 Supporting C shaped weld verification

[p253] Each group takes 150 kN at e = 175 mm (as supplied), so T = 26 250 kNmm. Elastic line method, credited runs only:

[p254] L = 2 × 64.1 + 543 = 671.2 mm; x̄ = b²/L = 6.12 mm from the vertical line.

[p255] Ix = 543³/12 + 2 × 64.1 × 271.5² = 22.79 × 10⁶ mm³; Iy = 0.150 × 10⁶ mm³; Ip = 22.94 × 10⁶ mm³.

[p256] Critical return tip (57.98, ±271.5) mm from the centroid: fv = 150/671.2 + 26 250 × 57.98/Ip = 0.224 + 0.066 = 0.290 kN/mm; fh = 26 250 × 271.5/Ip = 0.311 kN/mm; resultant 0.425 kN/mm.

[p257] Fw,Rd = fu a/(√3βwγM2) = 470 × 3.5/(√3 × 0.9 × 1.25) = 0.844 kN/mm (4.5.3.3).

[p258] 0.425 ≤ 0.844 kN/mm → U = 0.50. OK.

[p259] 2.7 Verification conclusion

[p260] The fixed double fin plate connection is adequate for the 300 kN reaction within this component scope. The assumptions to keep are the 400 mm local web depth (lower bound) and the full 300 kN acting in the one secondary web. Overall member design and joint stiffness are not assessed.

[p261] C116 – Equal-depth moment joint, UB 610 × 229 × 125 S355 (SS EN + Singapore NA)

[p262] Result: all assessed components pass. Governing check: bolt shear, U = 0.87 (including the long-joint factor). The lower-flange PPBW passes by the directional method (U = 0.73), but would not pass by the simplified method (U = 1.02). Method: SCI P358 fin-plate checks for the shear path; flange-couple model for the moment; SS EN 1993-1-8 4.5.3.2 and 4.7.2 for welds.

[p263] 2.1 Reference data and material basis

[p264] UB 610 × 229 × 125 (SCI P363): h = 612.2, b = 229.0, tw = 11.9, tf = 19.6, r = 12.7 mm; A = 15 934 mm².

[p265] S355 (EN 10025-2): web and 15 mm plate fy = 355 N/mm²; flange (19.6 mm > 16) fy = 345 N/mm²; fu = 470 N/mm²; βw = 0.90.

[p266] Factors: γM0 = 1.0; γM2 = 1.10 (net/block); γM2 = 1.25 (bolts, bearing, welds).

[p267] Plate 500 × 15 mm: 7 × M20 8.8 at 60 mm; e1 = 70 mm top and bottom; e2 = 60 mm; z = 80 mm. Bolts are non-preloaded, threads in one shear plane, d0 = 22 mm.

[p268] 2.2 Eccentric bolt group shear

[p269] M = Vz = 400 × 0.080 = 32.0 kNm. Σy² = 2(60² + 120² + 180²) = 100 800 mm².

[p270] End bolt: Fh = 32 000 × 180/100 800 = 57.1 kN; Fv = 400/7 = 57.1 kN; FR = 80.8 kN.

[p271] Long joint (3.8): Lj = 360 mm > 15d = 300 mm, so βLf = 1 − (360 − 300)/(200 × 20) = 0.985. Fv,Rd = 0.985 × 94.1 = 92.7 kN.

[p272] 80.8 ≤ 92.7 kN → U = 0.87. OK.

[p273] 2.3 Directional bearing in the connected components

[p274] Vertical: αb = min(70/66, 60/66 − 1/4, 1.0) = 0.659; k1 = 2.5, since e2 = 60 mm. Horizontal: αb = 60/66 = 0.909; k1 = min(2.8 × 70/22 − 1.7, 1.4 × 60/22 − 1.7, 2.5) = 2.12 (Table 3.4).

[p275] OK.

[p276] 2.4 Plate shear and block tearing

[p277] Plate classification (SCI P358): tp/z = 15/80 = 0.19 ≥ 0.15, so the plate is short and needs no LTB check. hp = 500 ≥ 2.73z = 218 mm, so plate bending is not critical.

[p278] Gross: VRd,g = 500 × 15 × 355/(1.27√3) = 1210.4 kN.

[p279] Net: 15 × (500 − 7 × 22) × 470/(√3 × 1.1) = 1280.3 kN.

[p280] Block tearing (Eq. 3.10; tension plane at the top bolt, shear down to the bottom edge): Ant = 15 × 49 = 735 mm²; Anv = 15 × (500 − 70 − 6.5 × 22) = 4305 mm². Veff,2,Rd = 157.0 + 882.3 = 1039.4 kN.

[p281] Governing 1039.4 ≥ 400 kN → U = 0.38. OK.

[p282] 2.5 Secondary web shear

[p283] The beam is unnotched, since its flanges are welded to the support. No access holes are specified, so none are deducted.

[p284] Av = A − 2btf + (tw + 2r)tf = 7688 mm² ≥ ηhwtw = 6819 mm². Vpl,Rd = 7688 × 355/√3 = 1575.8 kN.

[p285] Local net shear along the bolt line (clear web, 7 holes): (573 − 154) × 11.9 × 470/(√3 × 1.1) = 1230.0 kN.

[p286] hw/tw = 48.2 ≤ 72ε/η = 58.6, so there is no shear buckling.

[p287] 400 ≤ 1230.0 kN → U = 0.33. OK.

[p288] 2.6 Flange force and partial penetration weld

[p289] Flange force: Ff = M/(h − tf) = 400/0.5926 = 675.0 kN. The sense of the moment is not stated, so the PPBW is checked for 675 kN in either sense. The flange itself has bf tf fy = 229 × 19.6 × 345 = 1548.5 kN.

[p290] PPBW (4.7.2(1), deep-penetration fillet model): a = 12 mm, credited because the groove angle is ≥ 60°. L = 229 mm. The flange force acts normal to the throat plane, so σ⊥ = F/(aL) and τ = 0.

[p291] Directional method (4.5.3.2): σ⊥ ≤ min(fu/(βwγM2) = 417.8; 0.9fu/γM2 = 338.4) N/mm². Fw,Rd = 338.4 × 12 × 229 = 929.9 kN.

[p292] 675.0 ≤ 929.9 kN → U = 0.73. OK.

[p293] The simplified method (4.5.3.3) gives 241.2 × 12 × 229 = 662.8 kN (U = 1.02). It is not adopted, because the directional method is the permitted general method.

[p294] The single-sided PPBW is assumed restrained against local root-opening rotation by the continuous flange–web assembly. If the lower flange is in tension and that restraint is absent, the eccentricity rule of 4.12(2) must also be satisfied.

[p295] 2.7 Supporting C shaped weld verification

[p296] Each group takes 200 kN at e = 162.62 mm (as supplied), so T = 32 524 kNmm. Credited runs: vertical 543 mm (15 mm cope at each end), returns 2 × 73.55 mm; L = 690.1 mm.

[p297] x̄ = 11.04 mm; Ix = 25.42 × 10⁶ mm³; Iy = 0.377 × 10⁶ mm³; Ip = 25.79 × 10⁶ mm³.

[p298] Return tip (77.51, ±286.5) mm from the centroid: fv = 200/690.1 + 32 524 × 77.51/Ip = 0.290 + 0.098 = 0.388 kN/mm; fh = 32 524 × 286.5/Ip = 0.361 kN/mm; resultant 0.530 kN/mm.

[p299] Fw,Rd = 241.2 × 4.2 = 1.013 kN/mm.

[p300] 0.530 ≤ 1.013 kN/mm → U = 0.52. OK.

[p301] 2.8 Verification conclusion

[p302] Bolt group 0.87 (governs); bearing 0.40 (plate) and 0.51 (web); plate block tearing 0.38; secondary web shear 0.33; lower-flange PPBW 0.73 (directional method); C-weld 0.52. The joint components are adequate within the assessed scope. The full-penetration upper flange weld is matching and develops the flange; it is not checked numerically. Overall member design and joint classification are not assessed.

[p303] C117 – Unequal-depth moment joint with bottom connecting plate, UB 356 × 171 × 67 to UB 533 × 210 × 92, S355 (SS EN + Singapore NA)

[p304] Result: all assessed components pass. Governing check: bolt shear, U = 0.68. The bottom connecting plate is Class 1. Method: SCI P358 fin-plate checks; flange-couple moment transfer; SS EN 1993-1-8 4.5.3 and 4.7.2; SS EN 1993-1-1 Table 5.2.

[p305] 2.1 Reference data and material basis

[p306] Secondary UB 356 × 171 × 67 (SCI P363): h = 363.4, b = 173.2, tw = 9.1, tf = 15.7, r = 10.2 mm; hw = 332.0 mm. The primary UB 533 × 210 × 92 is the support only.

[p307] S355, all parts ≤ 16 mm: fy = 355, fu = 470 N/mm²; ε = 0.814; βw = 0.90. γM0 = 1.0; γM2 = 1.10 (net/block) and 1.25 (bolts, bearing, welds).

[p308] Fin plate 220 × 12 mm: 3 × M20 8.8 at 60 mm; e1 = 50 mm top and bottom; e2 = 50 mm; z = 65 mm. Bolts are non-preloaded, one threaded shear plane.

[p309] 2.2 Eccentric bolt group shear

[p310] M = 100 × 0.065 = 6.5 kNm; Σy² = 2 × 60² = 7200 mm².

[p311] End bolt: Fh = 6500 × 60/7200 = 54.2 kN; Fv = 100/3 = 33.3 kN; FR = 63.6 kN.

[p312] Fv,Rd = 94.1 kN (Table 3.4). U = 0.68. OK.

[p313] 2.3 Directional bearing in the connected components

[p314] Vertical: αb = min(50/66, 60/66 − 1/4, 1) = 0.659; k1 = 2.5. Horizontal: αb = 50/66 = 0.758; k1 = min(4.66, 1.4 × 60/22 − 1.7 = 2.12, 2.5) = 2.12 (Table 3.4).

[p315] OK.

[p316] 2.4 Plate shear and block tearing

[p317] Plate classification (SCI P358): tp/z = 12/65 = 0.18 ≥ 0.15, so the plate is short. hp = 220 ≥ 2.73z = 177 mm, so plate bending is not critical.

[p318] Gross: 220 × 12 × 355/(1.27√3) = 426.1 kN.

[p319] Net: 12 × (220 − 66) × 470/(√3 × 1.1) = 455.9 kN.

[p320] Block tearing (Eq. 3.10; tension at the top bolt): Ant = 12 × 39 = 468 mm²; Anv = 12 × (220 − 50 − 2.5 × 22) = 1380 mm². Veff,2,Rd = 100.0 + 282.8 = 382.8 kN.

[p321] Governing 382.8 ≥ 100 kN → U = 0.26. OK.

[p322] 2.5 Secondary web shear

[p323] The 25 mm access cutouts at both flange roots leave a web depth of 332.0 − 2 × 25 = 282.0 mm at the cutout section. Vpl,Rd = 282.0 × 9.1 × 355/√3 = 526.0 kN.

[p324] Conservatively, the three bolt holes are also deducted from that depth: (282 − 66) × 9.1 × 470/(√3 × 1.1) = 484.9 kN.

[p325] hw/tw = 36.5 ≤ 72ε/η = 58.6, so there is no shear buckling.

[p326] 100 ≤ 484.9 kN → U = 0.21. OK.

[p327] 2.6 Flange force and partial penetration weld

[p328] Flange force: Ff = M/(h − tf) = 100/0.3477 = 287.6 kN, in either sense.

[p329] Lower-flange PPBW (4.7.2(1)): a = 12 mm, credited because the groove angle is ≥ 60°. L = 173.2 mm, with the force normal to the throat plane.

[p330] Directional method (4.5.3.2): Fw,Rd = 0.9fu aL/γM2 = 338.4 × 12 × 173.2 = 703.3 kN → U = 0.41. OK. The simplified method gives 501.3 kN (U = 0.57) and also passes.

[p331] The weld is assumed restrained against local root opening by the flange–plate assembly; otherwise 4.12(2) also applies.

[p332] Bottom connecting plate classification: it matches tf = 15.7 mm and the rolled compression outstand c = (b − tw − 2r)/2 = 71.85 mm. c/t = 4.58 ≤ 9ε = 7.32 (SS EN 1993-1-1 Table 5.2, outstand in compression), so Class 1. Its squash resistance is 173.2 × 15.7 × 355 = 965.3 kN ≥ 287.6 kN.

[p333] 2.7 Supporting C shaped weld verification

[p334] Each group takes 50 kN at e = 142.76 mm (as supplied), so T = 7138 kNmm. Credited runs: vertical 302 mm, returns 2 × 59.6 mm; L = 421.2 mm.

[p335] x̄ = 12.68 mm; Ix = 5.580 × 10⁶ mm³; Iy = 0.207 × 10⁶ mm³; Ip = 5.787 × 10⁶ mm³.

[p336] Return tip (61.92, ±166) mm from the centroid: fv = 50/421.2 + 7138 × 61.92/Ip = 0.119 + 0.076 = 0.195 kN/mm; fh = 7138 × 166/Ip = 0.205 kN/mm; resultant 0.283 kN/mm.

[p337] Fw,Rd = 241.2 × 3.5 = 0.844 kN/mm.

[p338] 0.283 ≤ 0.844 kN/mm → U = 0.34. OK.

[p339] 2.8 Verification conclusion

[p340] Bolt group 0.68 (governs); bearing 0.44 (plate) and 0.58 (web); plate block tearing 0.26; secondary web shear at the cutouts 0.21; lower-flange PPBW 0.41; C-weld 0.34; bottom connecting plate Class 1. The fixed joint components are adequate within the assessed scope. Not assessed: the full-penetration upper weld (matching), overall member design and joint stiffness classification.

[p341] C118 – Truss joint: UB 457 × 152 × 60 diagonals to UB 762 × 267 × 147 chord, S355 (SS EN + Singapore NA)

[p342] Result: the diagonal flange welds (U = 0.90) and web welds (U = 0.35) pass. The unstiffened chord web passes the SS EN 1993-1-5 transverse-force check (U = 0.62), but fails the local web compression check (U = 1.01). The fixed paired stiffeners therefore govern the local resistance, and they pass (U = 0.34).

[p343] 2.1 Reference data and material basis

[p344] Diagonal UB 457 × 152 × 60: b = 152.9, tw = 8.1, tf = 13.3, r = 10.2 mm.

[p345] Chord UB 762 × 267 × 147: h = 754.0, b = 265.2, tw = 12.8, tf = 17.5, r = 16.5 mm; hw = 719.0 mm; dwc = 686.0 mm (SCI P363).

[p346] S355 (EN 10025-2): chord web and 10 mm stiffeners fy = 355; chord flange (17.5 mm > 16) fy = 345; fu = 470 N/mm²; ε = 0.814; E = 210 000 N/mm².

[p347] γM0 = γM1 = 1.0; γM2 = 1.25. Matching welds: βw = 0.90, fvw,d = 470/(√3 × 0.9 × 1.25) = 241.2 N/mm².

[p348] Actions: each diagonal 800 kN tension, i.e. 400 kN per flange. Chord local load F = ½ × 1600 sin60° = 692.8 kN at one flange position.

[p349] 2.2 Diagonal flange and web welds

[p350] Flange welds: outer run over the full width 152.9 mm; inner run over the clear width b − tw − 2r = 124.4 mm.

[p351] Skewed joint: with the diagonal at 60°, each flange meets the chord at 60° on one face and 120° on the other, both within the 60–120° range of 4.3.2.1. For 10 mm equal legs, a = z cos(ψ/2) (4.5.2(1)): 8.66 mm at 60° and 5.00 mm at 120°.

[p352] Worst flange (outer run on the 120° side), simplified method (4.5.3.3): FRd = 241.2 × (5.00 × 152.9 + 8.66 × 124.4) = 444.3 kN.

[p353] 400 ≤ 444.3 kN → U = 0.90. OK. The other flange gives 469.4 kN (U = 0.85). A 90° idealisation with a = 7.07 mm would give U = 0.85.

[p354] Web welds (checked separately for the full 800 kN, with no sharing with the flanges): two lines of (230 + 440) mm with a = 7.0 mm. FRd = 241.2 × 7.0 × 1340 = 2262.5 kN → U = 0.35. OK.

[p355] The 30°/150° full-penetration diagonal-to-diagonal weld is a specified detail and is not assessed numerically.

[p356] 2.3 Unstiffened chord web under transverse loading

[p357] SS EN 1993-1-5 Section 6, type (a): the load enters through one flange and is resisted by web shear. The panel is long, so a → ∞ and kF = 6 (Figure 6.1).

[p358] Stiff bearing length (unresolved input): the vertical member's section is not given. ss is therefore taken as the footprint of the diagonal flange at that position plus the 10 mm weld legs: ss = 13.3/sin60° + 2 × 10 = 35.4 mm (6.3(1)).

[p359] Fcr = 0.9kF E tw³/hw = 0.9 × 6 × 210 000 × 12.8³/719 = 3308 kN (Eq. 6.5).

[p360] m1 = fyf bf/(fyw tw) = 345 × 265.2/(355 × 12.8) = 20.14; m2 = 0.02(hw/tf)² = 33.76 (Eq. 6.8–6.9).

[p361] ℓy = ss + 2tf(1 + √(m1 + m2)) = 35.4 + 35 × 8.34 = 327.3 mm (Eq. 6.10).

[p362] λ̄F = √(ℓy tw fyw/Fcr) = 0.671 > 0.5, which confirms m2. χF = 0.5/λ̄F = 0.746; Leff = 244.1 mm (Eq. 6.3–6.4).

[p363] FRd = fyw Leff tw/γM1 = 355 × 244.1 × 12.8 = 1109.0 kN (Eq. 6.1).

[p364] η2 = 692.8/1109.0 = 0.62. OK.

[p365] 2.4 Local chord web compression

[p366] SS EN 1993-1-8 6.2.6.2, applied to the welded flange load. ω = 1.0, since no chord web panel shear is specified at the point. kwc = 1.0, since there is no longitudinal compression (as stated).

[p367] beff = ss + 5(tf + r) = 35.4 + 5 × 34.0 = 205.4 mm (Eq. 6.10 form).

[p368] λ̄p = 0.932√(205.4 × 686 × 355/(210 000 × 12.8²)) = 1.124, giving ρ = (1.124 − 0.2)/1.124² = 0.732.

[p369] Fc,Rd = ρ beff tw fy/γM1 = 0.732 × 205.4 × 12.8 × 355 = 682.6 kN. The yield limit is 933.1 kN.

[p370] 692.8 > 682.6 kN → U = 1.01. The unstiffened web is not adequate for local compression buckling, so the stiffeners are required.

[p371] 2.5 Fixed stiffener resistance

[p372] Paired 100 × 10 mm stiffeners with 20 mm corner copes. Height and pin-ended effective length 719 mm.

[p373] Outstand c/t = 10.0: above 10ε = 8.14 but within 14ε = 11.39, so Class 3 and the full section is effective in compression (SS EN 1993-1-1 Table 5.2).

[p374] Torsional buckling (EN 1993-1-5 9.2.1(8)): It/Ip = (10/100)² = 0.0100 ≥ 5.3fy/E = 0.0090. OK.

[p375] End bearing at the copes (stiffeners net plus a web strip of 30εtw + ts = 322.4 mm): A = 2 × 80 × 10 + 322.4 × 12.8 = 5727 mm², so NRd = 5727 × 355 = 2033 kN → U = 0.34. The stiffeners alone (net) give 568 kN, so the web strip is needed.

[p376] Buckling (EN 1993-1-5 9.1(2) and 9.4(2), curve c): A = 6127 mm²; I = 10 × 212.8³/12 + 312.4 × 12.8³/12 = 808.5 cm⁴; i = 36.3 mm.

[p377] λ̄ = (719/36.3)/76.4 = 0.259, giving χ = 0.970. Nb,Rd = 0.970 × 6127 × 355 = 2110 kN → U = 0.33. OK.

[p378] The stiffener welds are not specified, so they are not verified. They must transfer the stiffener force (unresolved input).

[p379] 2.6 Engineering conclusion

[p380] With the fixed paired stiffeners at all four load positions, the assessed local components are adequate. The adopted ss = 35.4 mm is an explicit assumption. The truss system, the member checks and the full-penetration diagonal weld are outside the scope.

[p381] C119 – Haunched moment joint, UB 305 × 165 × 46 to UB 533 × 210 × 101, S355 (SS EN + Singapore NA)

[p382] Result: all assessed components pass. Governing checks: the lower-flange PPBW, U = 0.93, and bearing in the 6.7 mm connected web, U = 0.90. Method: SCI P358 fin-plate checks; SS EN 1993-1-5 Section 5 for haunch shear buckling; SS EN 1993-1-8 4.5.3.2 and 4.7.2 for welds.

[p383] 2.1 Reference data and material basis

[p384] Secondary UB 305 × 165 × 46 (SCI P363): b = 165.7, tw = 6.7, tf = 11.8 mm. The haunch matches it: tw = 6.7, bf = 165.7, tf = 11.8 mm.

[p385] Haunch geometry: overall depth 536.7 mm; maximum clear web depth 513.1 mm; web depth at the bolts 488.1 mm; panel length a = 460.2 mm.

[p386] S355, all parts ≤ 16 mm: fy = 355, fu = 470 N/mm²; ε = 0.814; βw = 0.90. γM0 = γM1 = 1.0; γM2 = 1.10 (net/block) and 1.25 (bolts, bearing, welds). η = 1.0 (taken as in the UK NA; η = 1.2 is not less favourable here).

[p387] Fin plate 400 × 12 mm: 6 × M20 8.8 at 60 mm; e1 = 50 mm top and bottom; e2 = 50 mm; z = 75 mm. Bolts are non-preloaded, one threaded plane.

[p388] 2.2 Eccentric bolt group shear

[p389] M = 300 × 0.075 = 22.5 kNm; Σy² = 63 000 mm².

[p390] End bolt: Fh = 22 500 × 150/63 000 = 53.6 kN; Fv = 300/6 = 50.0 kN; FR = 73.3 kN.

[p391] Lj = 300 mm = 15d, so βLf = 1.0.

[p392] 73.3 ≤ Fv,Rd = 94.1 kN → U = 0.78. OK.

[p393] 2.3 Directional bearing in the connected components

[p394] Vertical: αb = 0.659, k1 = 2.5. Horizontal: αb = 0.758, k1 = 2.12 (Table 3.4, e = 50 mm, p1 = 60 mm).

[p395] OK. The thin web is the critical bearing part.

[p396] 2.4 Plate shear and block tearing

[p397] Classification (SCI P358): tp/z = 12/75 = 0.16 ≥ 0.15, so the plate is short. hp = 400 ≥ 2.73z = 205 mm, so plate bending is not critical.

[p398] Gross: 400 × 12 × 355/(1.27√3) = 774.6 kN → U = 0.39.

[p399] Net: 12 × (400 − 132) × 470/(√3 × 1.1) = 793.3 kN → U = 0.38.

[p400] Block tearing (Eq. 3.10; tension at the top bolt): Ant = 468 mm²; Anv = 12 × (400 − 50 − 5.5 × 22) = 2748 mm². Veff,2,Rd = 663.2 kN → U = 0.45. OK.

[p401] 2.5 Secondary web and haunch shear

[p402] Web at the bolt line, using the supplied 488.1 mm depth, which already reflects the access cutout. Gross: Vpl,Rd = 488.1 × 6.7 × 355/√3 = 670.3 kN. Net (6 holes): (488.1 − 132) × 6.7 × 470/(√3 × 1.1) = 588.6 kN.

[p403] Web check: 300 ≤ 588.6 kN → U = 0.51. OK.

[p404] Haunch panel, slenderness: hw/tw = 513.1/6.7 = 76.6 > 72ε/η = 58.6. With the panel stiffeners, the limit is 31ε√kτ/η = 82.3, so the buckling resistance is evaluated explicitly (SS EN 1993-1-5 5.1(2)).

[p405] Buckling coefficient: a/hw = 0.897 < 1, so kτ = 4.00 + 5.34(hw/a)² = 10.64 (Annex A.3).

[p406] Slenderness: λ̄w = hw/(37.4 tw ε√kτ) = 513.1/(37.4 × 6.7 × 0.814 × 3.262) = 0.772 (Eq. 5.6).

[p407] Non-rigid end post (Table 5.1): λ̄w < 0.83/η, so χw = η = 1.0. The flange contribution is conservatively ignored.

[p408] Vb,Rd = χw fyw hw t/(√3γM1) = 355 × 513.1 × 6.7/√3 = 704.6 kN (Eq. 5.1–5.2). This equals the haunch plastic shear resistance.

[p409] Haunch check: 300 ≤ 704.6 kN → η3 = 0.43. OK.

[p410] 2.6 Supporting C shaped weld verification

[p411] Each group takes 150 kN at e = 144.77 mm (as supplied), so T = 21 716 kNmm. Credited runs: vertical 471.9 mm, returns 2 × 59.6 mm; L = 591.1 mm.

[p412] x̄ = 9.03 mm; Ix = 16.26 × 10⁶ mm³; Iy = 0.226 × 10⁶ mm³; Ip = 16.49 × 10⁶ mm³.

[p413] Return tip (65.57, ±250.95) mm from the centroid: fv = 150/591.1 + 21 716 × 65.57/Ip = 0.254 + 0.086 = 0.340 kN/mm; fh = 21 716 × 250.95/Ip = 0.330 kN/mm; resultant 0.474 kN/mm.

[p414] Fw,Rd = 241.2 × 3.5 = 0.844 kN/mm.

[p415] 0.474 ≤ 0.844 kN/mm → U = 0.56. OK.

[p416] 2.7 Lower flange weld geometry and resistance

[p417] Geometry: credited throat a = 11 mm, against a flange thickness of 11.8 mm. The groove angle is > 60°, so the full penetration depth counts and no 3 mm deduction applies. The root land is 0.8 mm, which makes this a near-full-penetration PPBW.

[p418] Weld width L = 165.7 mm, with the throat ≤ the thinner part (both 11.8 mm). The design is a deep-penetration fillet per 4.7.2(1).

[p419] Flange force: the lever arm at the support is the haunched depth, so Ff = 300/(536.7 − 11.8) = 300/0.5249 = 571.5 kN, normal to the weld. This assumes a horizontal flange at the support face.

[p420] Prescribed normal-force throat model, restrained against local opening (4.12 eccentricity not triggered): σ⊥ = F/(aL), τ = 0. The criterion is min(fu/(βwγM2) = 417.8; 0.9fu/γM2 = 338.4) N/mm² (Eq. 4.1).

[p421] Fw,Rd = 338.4 × 11 × 165.7 = 616.8 kN.

[p422] 571.5 ≤ 616.8 kN → U = 0.93. OK. The flange itself has 165.7 × 11.8 × 355 = 694.1 kN (U = 0.82).

[p423] 2.8 Verification conclusion

[p424] Bolt group 0.78; bearing 0.50 (plate) and 0.90 (web); plate block tearing 0.45; secondary web 0.51; haunch shear buckling 0.43; C-weld 0.56; lower-flange PPBW 0.93, which governs. The fixed haunched joint components are adequate within the assessed scope. Overall member design, the upper flange connection and joint stiffness classification are not assessed.

[p425] C121 – Bracing attachment in tension: UC 152 × 152 × 30 brace, tab, 16 mm gusset, UC 356 × 368 × 129 column, S355 (SS EN + Singapore NA)

[p426] Result: all assessed tension-case components pass for 200 kN. Governing checks: the gusset-to-column C-weld (U = 0.59) and the tab net section (U = 0.51). No compression check applies to this action case.

[p427] 2.1 Reference data

[p428] S355 (EN 10025-2): the 12.5 mm tab and 16 mm gusset have fy = 355, fu = 470 N/mm²; βw = 0.90; fvw,d = 241.2 N/mm².

[p429] The brace UC 152 × 152 × 30 and column UC 356 × 368 × 129 (SCI P363) are not checked as members.

[p430] γM0 = 1.0; γM2 = 1.10 (net/block); γM2 = 1.25 (bolts, bearing, welds).

[p431] Bolts: 6 × M20 8.8, d0 = 22 mm, one threaded plane, concentric with the force. Fv,Rd = 94.1 kN per bolt (Table 3.4).

[p432] Geometry: p1 = 55 ≥ 2.2d0 = 48.4 mm; p2 = 55 ≥ 2.4d0 = 52.8 mm. Tab e1 = 36, e2 = 35 mm; gusset e1 = 40, e2 = 71 mm; all ≥ 1.2d0 = 26.4 mm (Table 3.3).

[p433] 2.2 Bolt group resistance

[p434] Bolt shear: FEd = 200/6 = 33.3 kN per bolt ≤ 94.1 kN → U = 0.35.

[p435] Bearing factor: k1 = min(2.8e2/d0 − 1.7, 1.4p2/d0 − 1.7, 2.5) = min(…, 1.8, 2.5) = 1.8 in both plates, since p2 = 55 mm governs.

[p436] Tab, 12.5 mm: end row αb = 36/66 = 0.545 gives Fb,Rd = 92.3 kN; inner rows αb = 0.583 give 98.7 kN.

[p437] Gusset, 16 mm: end row αb = 0.606 gives 131.3 kN; inner rows give 126.3 kN.

[p438] Group (3.7(1)): Fv,Rd < Fb,Rd for some bolts, so the group resistance is n × the smallest individual value = 6 × 92.3 = 553.7 kN ≥ 200 kN → U = 0.36. OK.

[p439] 2.3 Tab tension and block tearing

[p440] Gross: Npl,Rd = 125 × 12.5 × 355 = 554.7 kN (Eq. 6.6).

[p441] Net: Nu,Rd = 0.9 × (125 − 44) × 12.5 × 470/1.1 = 389.4 kN (Eq. 6.7).

[p442] Block tearing (Eq. 3.9): Anv = 2(36 + 110 − 2.5 × 22) × 12.5 = 2275 mm². Centre block: Ant = (55 − 22) × 12.5 = 412.5 mm², giving 176.3 + 466.3 = 642.5 kN. Outer strips: Ant = 2(35 − 11) × 12.5 = 600 mm², giving 722.7 kN.

[p443] Governing 389.4 ≥ 200 kN → U = 0.51. OK.

[p444] 2.4 Gusset tension

[p445] Effective width with a 30° spread over 2 × 55 = 110 mm: beff = 55 + 2 × 110 tan30° = 182.0 mm, wholly within the gusset (as stated).

[p446] Gross: 182.0 × 16 × 355 = 1033.9 kN.

[p447] Net: 0.9 × (182.0 − 44) × 16 × 470/1.1 = 849.2 kN.

[p448] Block tearing: Anv = 2(40 + 110 − 55) × 16 = 3040 mm². Centre block 848.7 kN; outer strips 1443.4 kN.

[p449] Governing 848.7 kN ≥ 200 kN → U = 0.24. OK.

[p450] 2.5 Tab attachment weld

[p451] Runs: 2 × 190 + 125 = 505 mm, with a = 4.2 mm. Each run ≤ 150a, so βLw = 1.0 (4.11).

[p452] Simplified method (4.5.3.3): Fw,Rd = 241.2 × 4.2 × 505 = 511.6 kN.

[p453] 200 ≤ 511.6 kN → U = 0.39. OK.

[p454] 2.6 Supporting C shaped weld verification

[p455] 200 kN at 47° to the horizontal: Fx = 136.4 kN, Fy = 146.3 kN. e = 159.63 mm (as supplied), so T = 31 926 kNmm. The sense of T is not given, so the worse sense is taken.

[p456] Credited runs: vertical 428.3 mm; returns 2 × 161.1 mm; L = 750.5 mm.

[p457] x̄ = 38.02 mm; Ix = 22.45 × 10⁶ mm³; Iy = 2.14 × 10⁶ mm³; Ip = 24.59 × 10⁶ mm³.

[p458] Critical return tip (131.1, ±222.2) mm from the centroid: fx = 136.4/750.5 + 31 926 × 222.2/Ip = 0.182 + 0.289 = 0.470 kN/mm; fy = 146.3/750.5 + 31 926 × 131.1/Ip = 0.195 + 0.170 = 0.365 kN/mm; resultant 0.595 kN/mm.

[p459] Fw,Rd = 241.2 × 4.2 = 1.013 kN/mm.

[p460] 0.595 ≤ 1.013 kN/mm → U = 0.59. OK.

[p461] 2.7 Compression branch applicability

[p462] The stated action is tension only, and compression buckling is outside the task. Gusset and tab buckling, and compression-direction bearing, are therefore not applicable to this action case and have not been verified. If the brace could reverse into compression, those checks would be required separately.

[p463] 2.8 Verification conclusion

[p464] Bolts 0.36; tab net tension 0.51; gusset 0.24; tab weld 0.39; C-weld 0.59, which governs. The bracing attachment is adequate for 200 kN tension within the assessed components. The column member resistance is outside the scope.

[p465] C122 – Fin plate to stiffener plate at UC 203 × 203 × 86 minor axis: weld and punching hierarchy (SS EN + Singapore NA)

[p466] Result: the attachment welds pass (U = 0.62). The punching hierarchy is satisfied: tp = 10 mm ≤ tp,max = 11.9 mm, so the fin plate yields before the supporting plate punches. Method: elastic weld-line model with SS EN 1993-1-8 4.5.3; SCI P358 punching criterion for a fin plate on a hollow-section wall, cross-checked against SS EN 1993-1-8 Table 7.13.

[p467] 2.1 Weld model and nominal actions

[p468] Eccentricity: e = 50 mm from the weld lines to the line of shear. The 201.2 mm dimension is not used, as instructed.

[p469] Nominal moment: M = 200 × 0.050 = 10.0 kNm, carried by the welds because the welded side is stiffer.

[p470] Model: two vertical fillet lines, one on each fin-plate face, L = 220 mm each, with coincident projections. Each line takes V/2 = 100 kN and M/2 = 5.0 kNm.

[p471] Per line, per unit length: longitudinal (vertical) fv = 100/220 = 0.455 kN/mm.

[p472] Transverse force from the moment, normal to the stiffener face, using the line modulus Zw = L²/6 = 8067 mm: fM = 5000/8067 = 0.620 kN/mm at the line ends.

[p473] Resultant at the line ends: √(0.455² + 0.620²) = 0.769 kN/mm.

[p474] 2.2 Weld resistance

[p475] 8 mm leg, a = 5.6 mm, matching S275: βw = 0.85 (Table 4.1); fvw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm². Fw,Rd = 222.8 × 5.6 = 1.248 kN/mm (4.5.3.3).

[p476] 0.769 ≤ 1.248 kN/mm → U = 0.62. OK.

[p477] The directional method (4.5.3.2, transverse component at 45° to the throat, K = 1.225) gives √[(0.455/1.248)² + (0.620/1.528)²] = 0.55.

[p478] Detailing: L = 220 mm ≥ 6a; double-sided fillets. Leg 8 mm = 0.8tp, which is the SCI P358 full-strength fillet size for an S275 fin plate.

[p479] 2.3 Supporting plate punching hierarchy

[p480] Model (as prescribed): the 10 mm S275 stiffener acts as a hollow-section wall loaded normally by the 10 mm S275 fin plate. The hierarchy requires the fin plate to yield before the wall punches.

[p481] SCI P358 criterion: tp ≤ t0 fu,0/(fy,p γM2) = 10 × 410/(275 × 1.25) = 11.9 mm.

[p482] Provided tp = 10 mm ≤ 11.9 mm, ratio 0.84. Satisfied: fin-plate yielding precedes punching of the supporting plate.

[p483] Cross-check, SS EN 1993-1-8 Table 7.13 (punching of the wall): fy,p tp = 275 × 10 = 2750 N/mm ≤ 2t0 fu,0/(√3γM5) = 2 × 10 × 410/√3 = 4734 N/mm, with γM5 = 1.0. Ratio 0.58.

[p484] Scope: this establishes only the order of mechanisms. It is not a tying-force capacity of the assembly.

[p485] Conclusion: the fixed attachment welds are adequate for 200 kN at 50 mm eccentricity (U = 0.62), and the supporting-plate hierarchy criterion is met (0.84). The UC 203 × 203 × 86 member, the bolt group and any tying resistance are outside the scope.

[p486] C123 – Bottom-flange PPBW (reversed moment) and web shear with access cuts, UB 533 × 210 × 92 splice (SS EN + Singapore NA)

[p487] Result: the bottom-flange PPBW passes (U = 0.65) and the beam web passes in shear at the access-cut section (U = 0.11). Method: moment shared by elastic second moments; transverse-loaded weld resistance per SS EN 1993-1-8 4.5.3.2 with the SCI P363 K factor; shear per SS EN 1993-1-1 6.2.6.

[p488] 2.1 Section and material data

[p489] UB 533 × 210 × 92 (SCI P363): h = 533.1, b = 209.3, tw = 10.1, tf = 15.6 mm; hw = 501.9 mm. S355 parent: fy = 355, fu = 470 N/mm²; ε = 0.814.

[p490] Weld metal S275 (undermatched): design uses the lower grade (SS EN 1993-1-8 4.5.3.2(6)), so fu = 410 N/mm², βw = 0.85, γM2 = 1.25. fvw,d = 410/(√3 × 0.85 × 1.25) = 222.8 N/mm².

[p491] γM0 = 1.0; γM2 = 1.10 for net-section shear.

[p492] 2.2 Flange force from moment

[p493] Three-rectangle idealisation, as in C114: If = 43 734 cm⁴, Iw = 10 641 cm⁴, Iw/ΣI = 0.1957.

[p494] Mf = 100 × (1 − 0.1957) = 80.43 kNm; Mw = 19.57 kNm.

[p495] Bottom-flange tension (reversal case): Ff = Mf/(h − tf) = 80.43/0.5175 = 155.4 kN. NEd = 0.

[p496] 2.3 Bottom flange partial penetration weld

[p497] Throat a = 4.2 mm, credited as the achieved penetration. The effective length is the full flange width, L = 209.3 mm. The design is a deep-penetration fillet per 4.7.2(1).

[p498] Prescribed transverse-loaded model: Fw,T,Rd = K Fw,L,Rd with K = 1.225, i.e. 45° to the throat (SCI P363 weld tables; from Eq. 4.1).

[p499] Fw,L,Rd = 222.8 × 4.2 = 0.936 kN/mm, so Fw,T,Rd = 1.225 × 0.936 = 1.146 kN/mm. Weld resistance = 1.146 × 209.3 = 239.9 kN.

[p500] 155.4 ≤ 239.9 kN → U = 0.65. OK.

[p501] A pure normal-stress reading (σ⊥ ≤ 0.9fu/γM2 = 295.2 N/mm²) gives 259.5 kN (U = 0.60). The prescribed model, being lower, governs.

[p502] The PPBW is single-sided and carries tension in this case. The task's prescribed model excludes the 4.12(2) root-eccentricity effect. That effect is a detailing assumption, kept here as stated.

[p503] 2.4 Beam web shear

[p504] 15 mm access cuts at both roots leave a rectangular web of 501.9 − 2 × 15 = 471.9 mm, with no flange contribution.

[p505] Gross: Av = 471.9 × 10.1 = 4766 mm², so Vpl,Rd = 4766 × 355/√3 = 976.9 kN (Eq. 6.18).

[p506] Net through 5 holes (SS EN 1993-1-1 6.2.6(7), connection zone): Av,net = (471.9 − 110) × 10.1 = 3655 mm², so 3655 × 470/(√3 × 1.1) = 901.7 kN.

[p507] hw/tw = 49.7 ≤ 72ε/η = 58.6, so there is no shear-buckling check.

[p508] 100 ≤ 901.7 kN → U = 0.11. OK.

[p509] Conclusion: within the assessed scope, the bottom-flange PPBW (U = 0.65) and the local beam-web shear section (U = 0.11) are adequate for the reversed case of 100 kNm and 100 kN. The web bolts, the cover plate and the top-flange weld are outside the scope.

[p510] C124 – One-sided joint with a supplementary web plate: 533 × 210 × 92 UKB to 254 × 254 × 107 UKC, S275 (BS EN + UK NA)

[p511] Result: Mj,Rd = 442 kNm, governed by column-web panel shear. With the supplementary web plate (SWP), Vwp,Rd = 910 kN, which caps the bolt-row tension sum at 910 kN (988 kN otherwise). This is 0.68 × Mc,Rd = 649 kNm, so the joint is partial strength. The SWP welds are adequate. However, the 725 mm SWP is about 80 mm too short to span both effective widths (6.2.6.1(10)). The 442 kNm therefore depends on that length issue being resolved; without SWP credit the joint gives 291 kNm. Method: BS EN 1993-1-8 6.2.6 and 6.2.7.2 component method, UK NA, SCI P398.

[p512] 2.1 Section data and plate dimensions

[p513] Column 254 × 254 × 107 UKC (SCI P363): h = 266.7, b = 258.8, tw = 12.8, tf = 20.5, r = 12.7 mm; A = 13 638 mm²; dwc = 200.3 mm.

[p514] Beam 533 × 210 × 92 UKB: h = 533.1, tf = 15.6 mm; Mc,Rd = 649 kNm (given, no shear reduction).

[p515] S275 (EN 10025-2): column web and 15 mm SWP fy = 275 N/mm²; ε = 0.924; E = 210 000 N/mm². γM0 = γM1 = 1.0; γM2 = 1.25 (UK NA).

[p516] M24 8.8: Ft,Rd = 0.9 × 800 × 353/1.25 = 203.3 kN per bolt (Table 3.4).

[p517] Lever arms: the compression centre is the beam bottom-flange centre, 40 + 533.1 − 7.8 = 565.3 mm below row 1 (Figure 6.15). So h1 = 565.3, h2 = 465.3, h3 = 375.3 mm.

[p518] Applicability of 6.2.6.1: dwc/twc = 15.6 ≤ 69ε = 63.8.

[p519] For the (10) check, both effective widths are taken as centred on their bolt rows and on the compression flange. As the task requires, the changed components below credit the SWP in full. That credit is conditional on the length being resolved.

[p520] 2.2 Column web panel shear resistance

[p521] Avc = A − 2btf + (tw + 2r)tf = 13 638 − 10 611 + 783 = 3810.5 mm² ≥ ηhwtw = 2889 mm² (η = 1.0).

[p522] One SWP: Avc,s = Avc + bs twc = 3810.5 + 200 × 12.8 = 6370.5 mm² (6.2.6.1(6)). The increase uses twc, not ts.

[p523] Vwp,Rd = 0.9fy,wc Avc,s/(√3γM0) = 0.9 × 275 × 6370.5/√3 = 910.3 kN (Eq. 6.7). The unreinforced value is 544.5 kN.

[p524] One-sided joint, so β = 1 (Table 5.4) and ΣFt,Rd ≤ Vwp,Rd/β = 910.3 kN (6.2.7.2(7)).

[p525] 2.3 Column web in transverse tension

[p526] The vertical-edge infill welds have a = 15 mm = ts, which meets the full-penetration condition a ≥ ts. For one SWP, teff = 1.5twc = 19.2 mm (6.2.6.3(6)).

[p527] ω = ω1 = 1/√[1 + 1.3(beff twc/Avc,s)²] (Table 6.3, β = 1), with Avc increased only as permitted by 6.2.6.1(6).

[p528] Ft,wc,Rd = ω beff,t,wc teff fy,wc/γM0 (Eq. 6.15).

[p529] A more conservative reading puts teff inside ω, giving 960–1265 kN. Under either reading, column-web tension does not govern any row (2.5).

[p530] 2.4 Web and beam compression

[p531] Column web with SWP: teff = 1.5twc = 19.2 mm (6.2.6.2(6)); beff,c,wc = 248 mm and kwc = 1.0 (given).

[p532] ω = 1/√[1 + 1.3(248 × 12.8/6370.5)²] = 0.869.

[p533] λ̄p = 0.932√(248 × 200.3 × 275/(210 000 × 19.2²)) = 0.39 ≤ 0.72, so ρ = 1.0 (Eq. 6.13). With twc alone, λ̄p = 0.59 and ρ is still 1.0.

[p534] Fc,wc,Rd = ωkwc beff teff fy/γM0 = 0.869 × 248 × 19.2 × 275 = 1138.5 kN (Eq. 6.9). Unreinforced: 632.9 kN. Conservative ω reading: 996.6 kN.

[p535] Beam flange and web in compression (6.2.6.7): Fc,fb,Rd = Mc,Rd/(h − tfb) = 649/0.5175 = 1254.1 kN.

[p536] Compression-side limit = min(910.3; 1138.5; 1254.1) = 910.3 kN, so web-panel shear governs.

[p537] 2.5 Component minima and row forces

[p538] Rows are processed from the top, i.e. the largest lever arm first (6.2.7.2(6)–(8)). CF = column flange, EP = end plate, BW = beam web, CWT = column web in tension.

[p539] The sum is ΣFt,Rd = 377 + 320 + 291 = 988 kN, which exceeds the 910.3 kN limit. The lowest row is reduced (6.2.7.2(7)): Ft3,Rd = 910.3 − 697 = 213.3 kN.

[p540] 6.2.7.2(9): the largest row force, 377 kN, is ≤ 1.9Ft,Rd = 386.3 kN. No triangular limit applies, so the plastic distribution is valid.

[p541] 2.6 Equilibrium and joint moment resistance

[p542] Equilibrium: ΣFtr,Rd = 377 + 320 + 213.3 = 910.3 kN = Fc. This is ≤ Fc,wc,Rd = 1138.5 kN and ≤ Fc,fb,Rd = 1254.1 kN, with NEd = 0.

[p543] Moment resistance (Eq. 6.25): Mj,Rd = Σhr Ftr,Rd = 377 × 0.5653 + 320 × 0.4653 + 213.3 × 0.3753 = 213.1 + 148.9 + 80.1 = 442.1 kNm.

[p544] Mj,Rd/Mc,Rd = 442.1/649 = 0.68, so the joint is partial strength and the beam is not the weak link.

[p545] Effect of the SWP: without it, Vwp,Rd = 544.5 kN caps the rows at 377 + 167.5 + 0 kN, giving Mj,Rd = 291.1 kNm. The SWP adds 52 %, and panel shear still governs.

[p546] 2.7 Supplementary plate weld detail and conclusion

[p547] Vertical edges: the infill welds (a = 15 mm = ts) meet the full-penetration condition of 6.2.6.3(6), so teff = 1.5twc in tension is valid. Fillet welds would need a ≥ ts/√2 = 10.6 mm and would give only 1.4twc. The compression credit of 1.5twc (6.2.6.2(6)) applies either way.

[p548] Horizontal edges: perimeter fillets with 15 mm legs, a = 10.6 mm.

[p549] Weld forces (6.2.6.1(12)): the credited SWP shear (365.8 kN) gives an edge shear flow q = 0.9fy twc/√3 = 0.9 × 275 × 12.8/√3 = 1.829 kN/mm.

[p550] Weld resistances, matching S275 with fvw,d = 222.8 N/mm²: horizontal fillets 222.8 × 10.6 = 2.363 kN/mm → U = 0.77; vertical infills 222.8 × 15 = 3.342 kN/mm → U = 0.55. OK. Continuous welds are assumed (6.2.6.1(14)).

[p551] Conclusion: the fixed supplemented joint has a design moment resistance Mj,Rd = 442 kNm, governed by column-web panel shear. That value assumes full SWP effectiveness. The specified 725 mm plate does not meet the length rule of 6.2.6.1(10). Until that is resolved, the defensible resistance is the unreinforced 291 kNm; lengthening the plate would be a change of detail, outside this verification. No demand-to-capacity verdict is given, since no design moment is supplied. Not assessed: joint stiffness and classification, the column member, and the beam-to-end-plate welds.


Table 1


Cases | Standards | Guidance

C039, C041, C124 | BS EN 1993-1-1, -1-5, -1-8 with UK National Annexes | SCI P358 (simple joints), SCI P398 (moment joints), SCI P363 (section tables, weld K factor)

C110 – C123 | SS EN 1993-1-1, -1-5, -1-8 with Singapore National Annexes; BC1:2012 for steel materials | Same SCI connection guidance, used as applicable connection guidance


Table 2


Factor | Value | Use

γM0 | 1.00 | Yielding of cross-sections, plates, stiffeners

γM1 | 1.00 | Member/plate buckling

γM2 (EN 1993-1-1) | 1.10 | Net-section fracture, block tearing (fracture term)

γM2 (EN 1993-1-8) | 1.25 | Bolts, welds, plates in bearing

γM3 | 1.25 | Slip resistance at ULS (Category C)

γM3,ser | 1.10 | Slip resistance at SLS (Category B)


Table 3


Grade | fy, t ≤ 16 mm | fy, 16 < t ≤ 40 mm | fu | ε = √(235/fy) | Weld βw (EN 1993-1-8 Table 4.1)

S275 | 275 N/mm² | 265 N/mm² | 410 N/mm² | 0.924 | 0.85

S355 | 355 N/mm² | 345 N/mm² | 470 N/mm² | 0.814 | 0.90


Table 4


Bolt | As | d0 (normal hole) | Fv,Rd per threaded plane = 0.6 fub As / γM2 | Fp,C = 0.7 fub As

M20 8.8 | 245 mm² | 22 mm | 94.1 kN | 137.2 kN

M24 8.8 | 353 mm² | 26 mm | 135.6 kN | —


Table 5


Action (kN, kNm) | Expression | ULS | SLS

Web axial Nw | N · Aw/ΣA | 64.49 | 42.99

Axial per flange Nf | N · Af/ΣA | 42.75 | 28.50

Web moment Mw | M · Iw/ΣI | 38.33 | 25.49

Flange moment Mf | M − Mw | 161.67 | 107.51

Flange couple | Mf/(h − tf), lever 440.7 mm | 366.86 | 243.96

Compression flange force Fc | couple + Nf | 409.61 | 272.46

Tension flange force Ft | couple − Nf | 324.10 | 215.46

Web group moment Mt | Mw + V · e, e = 70 + 85/2 = 112.5 mm | 55.20 | 36.74


Table 6


Component | Direction | Governing geometry | αb | k1 | Fb,Rd (kN) | FEd (kN)

Beam web, 8.5 mm | horizontal | e1 = 70 mm to butt face, p1 = 85; no free edge across | 1.00 | 2.50 | 139.4 | 107.5

Beam web, 8.5 mm | vertical | no free edge (unnotched), p1 = 120; e2 = 70 | 1.00 | 2.50 | 139.4 | 59.3

Each web cover plate, 10 mm | horizontal | e1 = 50 to plate end, e2 = 50 | 0.758 | 2.50 | 124.2 | 53.8

Each web cover plate, 10 mm | vertical | e1 = 50 to top/bottom edge, e2 = 50 | 0.758 | 2.50 | 124.2 | 29.6

Flange cover plate, 12 mm | longitudinal | e1 = 60, e2 = 30, p2 = 120 | 0.909 | 2.12 | 151.6 | 68.3

Beam flange, 12.7 mm | longitudinal | e1 = 60 to beam end, e2 = 34.95 | 0.909 | 2.50 | 189.3 | 68.3


Table 7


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


Table 8


Segment | a (mm) | θ | √(1 + 2cos²θ) | Fw,T,Rd (kN/mm) | Segment resistance (kN) | Share of 80 kN | U

Upper | 8.66 | 30° | 1.581 | 2.114 | 253.6 | 45.8 | 0.18

Lower | 5.00 | 60° | 1.225 | 1.575 | 189.0 | 34.2 | 0.18

Total | — | — | — | — | 442.7 | 80.0 | 0.18


Table 9


Part | Direction | Geometry | αb | k1 | Fb,Rd (kN) | FEd (kN)

Web plate, 12 mm | horizontal | e1 = 50 mm free edge, p2 = 80 | 0.758 | 2.5 | 170.9 | 32.3

Web plate, 12 mm | vertical | e1 = 60 mm top/bottom, e2 = 50 | 0.909 | 2.5 | 205.1 | 18.1

Beam web, 10.1 mm | horizontal | e1 = 50 mm loaded end | 0.758 | 2.5 | 143.8 | 32.3

Beam web, 10.1 mm | vertical | p1 = 80 (no free edge; the access hole is 236 mm from the top bolt), e2 = 50 | 0.962 | 2.5 | 182.7 | 18.1


Table 10


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | √[(Fv/Fb,ver)² + (Fh/Fb,hor)²]

Plate, 12 mm (bolts bear toward the 50 mm lower edge and the 50 mm free edge) | 148.7 | 144.8 | 0.34

Secondary web, 11.1 mm (vertical end distance ≥ 50 mm taken as 50 mm; free edge 50 mm) | 137.5 | 133.9 | 0.37


Table 11


Component | U

Bolt group shear | 0.53 (governs)

Bearing: plate / secondary web | 0.34 / 0.37

Plate gross, net, block | 0.18 / 0.17 / 0.23

Long plate (LTB / yield) | 0.14

Secondary web shear / shear–bending | 0.41 / 0.46

Supporting C-weld | 0.50


Table 12


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | Interaction

Plate, 15 mm | 185.9 | 217.2 | √[(57.1/185.9)² + (57.1/217.2)²] = 0.40

Secondary web, 11.9 mm (end distances ≥ 70 mm, edge 60 mm) | 147.5 | 172.3 | 0.51


Table 13


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | √[(33.3/Fb,ver)² + (54.2/Fb,hor)²]

Plate, 12 mm | 148.7 | 144.8 | 0.44

Secondary web, 9.1 mm (end distances ≥ 50 mm, edge 50 mm) | 112.8 | 109.8 | 0.58


Table 14


Component | U | Status

Diagonal flange welds (worst flange) | 0.90 | OK, governs the welds

Diagonal web welds | 0.35 | OK

Chord web, transverse force (1-5 §6) | 0.62 | OK unstiffened

Chord web, local compression (1-8 6.2.6.2) | 1.01 | Not adequate unstiffened

Paired stiffeners, bearing / buckling | 0.34 / 0.33 | OK


Table 15


Part | Fb,ver,Rd (kN) | Fb,hor,Rd (kN) | √[(50.0/Fb,ver)² + (53.6/Fb,hor)²]

Plate, 12 mm | 148.7 | 144.8 | 0.50

Secondary/haunch web, 6.7 mm (end distances ≥ 50 mm, edge 50 mm) | 83.0 | 80.9 | 0.90


Table 16


SWP rule (BS EN 1993-1-8 6.2.6.1) | Requirement | Provided | Result

(8) Grade | Same as column, S275 | S275 | OK

(9) Breadth | Reach the root-radius toes, d = 200.3 mm | bs = 200 mm (0.15 mm short each side) | OK, at the toes within tolerance

(11) Thickness | ts ≥ twc = 12.8 mm | 15 mm | OK

(13) Breadth limit | bs < 40εts = 554.6 mm | 200 mm | OK

(10) Length | Span the tension width of rows 1–3 (from (422 − 190)/2 = 116 mm above row 1) and the compression width (to 565.3 + 248/2 = 689.3 mm below row 1): ≈ 805 mm | 725 mm; position not specified | Not satisfied, ≈ 80 mm short in any position


Table 17


Row set | beff,t,wc (mm) | ω | Ft,wc,Rd (kN) | Unreinforced (kN)

1 | 233 | 0.882 | 1085.3 | 611.9

2 or 3 | 243 | 0.874 | 1121.0 | 626.1

1+2 | 332 | 0.796 | 1395.3 | 722.4

1+2+3 | 422 | 0.719 | 1601.9 | 781.6

2+3 | 323 | 0.804 | 1370.9 | 714.7


Table 18


Row | Individual limits (kN) | Group limits (kN) | Governing | Ftr,Rd (kN)

1 | CF 398; EP 377; CWT 1085.3 | — | EP | 377.0

2 | CF 398; EP 406; BW 675; CWT 1121.0 | 1+2: CF 697 − 377 = 320; CWT 1395.3 − 377 = 1018.3 | CF group 1+2 | 320.0

3 | CF 398; EP 406; BW 675; CWT 1121.0 | 2+3: CF 371, EP 492, BW 732, CWT 1050.9. 1+2+3: CF 988 − 697 = 291; CWT 1601.9 − 697 = 904.9 | CF group 1+2+3 | 291.0, reduced to 213.3


Table 19


Component | Resistance | Status

Column web panel shear with SWP | 910.3 kN | Governs

Column web compression with SWP | 1138.5 kN | Not governing

Beam flange and web in compression | 1254.1 kN | Not governing

Column web tension with SWP | ≥ 1085 kN per row | Not governing

Effective row forces 1 / 2 / 3 | 377 / 320 / 213.3 kN | EP / CF group / panel shear

Joint moment resistance Mj,Rd | 442 kNm | 0.68Mc,Rd

SWP welds | U ≤ 0.77 | Adequate

SWP length, 6.2.6.1(10) | 725 against ≈ 805 mm | Not satisfied