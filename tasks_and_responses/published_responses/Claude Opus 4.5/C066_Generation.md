[p765] C066 — Hybrid Plate Girder — 1500mm Welded I, S460/S355

[p766] 1. Actions, Strengths and Classification

[p767] 1a. Design Actions

[p768] Factored UDL: q = 326 kN/m, Span: L = 8 m

[p769] MEd = qL²/8 = 326×8²/8 = 2608 kNm (midspan)

[p770] VEd = qL/2 = 326×8/2 = 1304 kN (at supports)

[p771] 1b. Section Geometry

[p772] Welded I-section: h = 1500 mm, bf = 400 mm

[p773] Flange thickness: tf = 20 mm, Web thickness: tw = 12 mm

[p774] Clear web depth: hw = 1500 - 2×20 = 1460 mm

[p775] 1c. Material Properties (Hybrid)

[p776] Flanges — S460 (EN 10025-6, Table 1, tf = 20 mm ≤ 40 mm):

[p777] fy,f = 460 MPa, fu,f = 550 MPa

[p778] Web — S355 (EN 10025-2, tw = 12 mm ≤ 16 mm):

[p779] fy,w = 355 MPa, fu,w = 510 MPa

[p780] E = 210000 MPa, G = 81000 MPa

[p781] Partial factors (UK NA): γM0 = 1.0, γM1 = 1.0

[p782] 1d. Classification (EN 1993-1-1, Table 5.2)

[p783] ε_f = √(235/460) = 0.715

[p784] ε_w = √(235/355) = 0.814

[p785] Flange outstand (welded):

[p786] c = (bf - tw)/2 = (400 - 12)/2 = 194 mm

[p787] c/tf = 194/20 = 9.7

[p788] Class 1 limit: 9ε = 6.43

[p789] Class 2 limit: 10ε = 7.15

[p790] Class 3 limit: 14ε = 10.01

[p791] c/tf = 9.7 → Flange is Class 3

[p792] Web (internal, pure bending):

[p793] hw/tw = 1460/12 = 121.7

[p794] Class 1 limit: 72ε = 58.6

[p795] Class 2 limit: 83ε = 67.5

[p796] Class 3 limit: 124ε = 100.9

[p797] hw/tw = 121.7 → Web is Class 4

[p798] Overall cross-section classification: Class 4

[p799] (governed by web — Class 4 effective section analysis required)

[p800] 2. Effective Section

[p801] 2a. Shear Lag (EN 1993-1-5, Cl. 3.2.1, Table 3.1)

[p802] Le = L = 8000 mm (simply supported, sagging)

[p803] b0 = (bf - tw)/2 = 194 mm

[p804] κ = α0×b0/Le = 1.0×194/8000 = 0.02425

[p805] κ > 0.02 → β = 1/(1 + 6.4κ²) = 1/(1 + 6.4×0.02425²) = 0.9963

[p806] beff = β×b0 = 0.9963×194 = 193.3 mm per outstand

[p807] Total effective flange width = tw + 2×beff = 12 + 2×193.3 = 398.5 mm

[p808] → Shear lag reduction is negligible (0.37%)

[p809] 2b. Flange Local Plate Buckling

[p810] Flange c/tf = 9.7, Class 3 limit = 14ε = 10.01

[p811] c/tf = 9.7 < 10.01 → Flange is Class 3, fully effective

[p812] No plate buckling reduction required for flange.

[p813] 2c. Web Effective Widths (EN 1993-1-5, Cl. 4.4, Table 4.1)

[p814] Iterative procedure: effective widths depend on the stress ratio ψ,

[p815] which depends on the effective neutral axis position.

[p816] Iteration 1: ψ = -1.000 (gross section, doubly symmetric)

[p817] Iteration 1 (ψ = -1.000):

[p818] kσ = 7.81 - 6.29×(-1.000) + 9.78×(-1.000)² = 23.88

[p819] bc = hw/(1-ψ) = 1460/(1-(-1.000)) = 730.0 mm

[p820] bt = hw - bc = 730.0 mm

[p821] λ̄p = (hw/tw)/(28.4×εw×√kσ) = 121.7/(28.4×0.814×√23.88)

[p822] = 121.7/112.92 = 1.077

[p823] ρ = (λ̄p - 0.055(3+ψ))/λ̄p² = (1.077 - 0.055×2.000)/1.161 = 0.833

[p824] beff = ρ×bc = 0.833×730.0 = 608.3 mm

[p825] be1 = 0.4×beff = 243.3 mm (near compression flange)

[p826] be2 = 0.6×beff = 365.0 mm (near NA)

[p827] Ineffective zone = 121.7 mm

[p828] Effective NA: ȳ = 730.6 mm (from bottom)

[p829] Ieff = 11595.7 × 10⁶ mm⁴

[p830] New ψ = -(ȳ - tf)/(h-tf - ȳ) = -(730.6 - 20)/(1480 - 730.6) = -0.9482

[p831] Iteration 2 (ψ = -0.948):

[p832] kσ = 7.81 - 6.29×(-0.948) + 9.78×(-0.948)² = 22.57

[p833] bc = hw/(1-ψ) = 1460/(1-(-0.948)) = 749.4 mm

[p834] bt = hw - bc = 710.6 mm

[p835] λ̄p = (hw/tw)/(28.4×εw×√kσ) = 121.7/(28.4×0.814×√22.57)

[p836] = 121.7/109.77 = 1.108

[p837] ρ = (λ̄p - 0.055(3+ψ))/λ̄p² = (1.108 - 0.055×2.052)/1.228 = 0.810

[p838] beff = ρ×bc = 0.810×749.4 = 607.3 mm

[p839] be1 = 0.4×beff = 242.9 mm (near compression flange)

[p840] be2 = 0.6×beff = 364.4 mm (near NA)

[p841] Ineffective zone = 142.1 mm

[p842] Effective NA: ȳ = 727.7 mm (from bottom)

[p843] Ieff = 11560.4 × 10⁶ mm⁴

[p844] New ψ = -(ȳ - tf)/(h-tf - ȳ) = -(727.7 - 20)/(1480 - 727.7) = -0.9407

[p845] Converged effective section (ψ = -0.940):

[p846] kσ = 22.38

[p847] λ̄p = 1.113

[p848] ρ = 0.807

[p849] beff = 607.2 mm, be1 = 242.9 mm, be2 = 364.3 mm

[p850] Ineffective zone = 145.1 mm

[p851] Aeff = 31778 mm²

[p852] ȳNA = 727.3 mm from bottom

[p853] Ieff = 11555.5 × 10⁶ mm⁴ (115.555 × 10⁸ mm⁴)

[p854] Effective section moduli:

[p855] y_top = 772.7 mm, Weff,top = Ieff/y_top = 14954.2 × 10³ mm³

[p856] y_bot = 727.3 mm, Weff,bot = Ieff/y_bot = 15888.6 × 10³ mm³

[p857] y_web,top = 752.7 mm, Weff,web = Ieff/y_web = 15351.5 × 10³ mm³

[p858] 3. Stress Distribution and Bending Resistance

[p859] 3a. Hybrid Stress Distribution

[p860] In the elastic stress distribution (plane sections remain plane, same E):

[p861] σ(y) = M × y_from_NA / Ieff  (linear stress distribution)

[p862] Limiting moments:

[p863] (a) Top flange → fy,f = 460: M = fy,f × Ieff / y_top

[p864] = 460 × 11555.5×10⁶ / 772.7 / 10⁶ = 6878.9 kNm

[p865] (b) Bottom flange → fy,f = 460: M = fy,f × Ieff / y_bot

[p866] = 460 × 11555.5×10⁶ / 727.3 / 10⁶ = 7308.8 kNm

[p867] (c) Web at junction → fy,w = 355: M = fy,w × Ieff / y_web,top

[p868] = 355 × 11555.5×10⁶ / 752.7 / 10⁶ = 5449.8 kNm

[p869] Governing: web (fy,w at flange-web junction)

[p870] The web limits the moment because: fy,w/y_web < fy,f/y_top

[p871] 355/752.7 = 0.472 < 0.595 = 460/772.7

[p872] 3b. Stress-Block Interpretation

[p873] At M = 5449.8 kNm (web-governed moment):

[p874] Top flange (outer): σ = M×y_top/Ieff = 364.4 MPa < fy,f = 460 MPa ✓

[p875] Bottom flange (outer): σ = 343.0 MPa < fy,f = 460 MPa ✓

[p876] Web at top junction: σ = 355.0 MPa = fy,w = 355 MPa ✓

[p877] Web at bottom junction: σ = 333.6 MPa < fy,w = 355 MPa ✓

[p878] Flange utilisation at governing moment: 364.4/460 = 79.2%

[p879] The hybrid penalty prevents full utilisation of the S460 flanges.

[p880] The flange stress is limited to 364.4 MPa vs 460 MPa capacity.

[p881] 3c. Cross-Section Moment Resistance

[p882] Mc,Rd = M_web / γM0 = 5449.8 / 1.0 = 5449.8 kNm

[p883] MEd/Mc,Rd = 2608/5449.8 = 0.479 (47.9%)

[p884] Cross-section bending: ADEQUATE

[p885] 4. Lateral Torsional Buckling

[p886] 4a. Gross Section Properties for Mcr

[p887] Iz = 2×(tf×bf³/12) + hw×tw³/12

[p888] = 2×(20×400³/12) + 1460×12³/12

[p889] = 213.33×10⁶ + 0.2102×10⁶

[p890] = 213.54 × 10⁶ mm⁴

[p891] It = (1/3)×(2×bf×tf³ + hw×tw³)

[p892] = (1/3)×(2×400×20³ + 1460×12³)

[p893] = (1/3)×(6400000 + 2522880)

[p894] = 2974293 mm⁴ (2.974 × 10⁶ mm⁴)

[p895] Iw = hs²×bf³×tf/24 where hs = h - tf = 1480 mm

[p896] = 1480²×400³×20/24

[p897] = 116.821 × 10¹² mm⁶

[p898] 4b. Elastic Critical Moment (SN003a / NCCI)

[p899] C1 = 1.127 (UDL, simply supported, SN003a)

[p900] k = kw = 1.0 (fork supports, free to warp)

[p901] Mcr = C1 × π²EIz/L² × √(Iw/Iz + L²GIt/(π²EIz))

[p902] π²EIz/L² = 9.8696×210000×213.54×10⁶ / 8000²

[p903] = 6915532 N = 6915.5 kN

[p904] Iw/Iz = 547061

[p905] L²GIt/(π²EIz) = 8000²×81000×2974293/(9.8696×210000×213.54×10⁶)

[p906] = 34837

[p907] √(Iw/Iz + L²GIt/(π²EIz)) = √(547061 + 34837) = √581898 = 762.8

[p908] Mcr = 1.127 × 6915.5 × 762.8 / 10³

[p909] = 5945.3 kNm

[p910] 4c. Non-Dimensional Slenderness and Reduction Factor

[p911] λ̄LT = √(Mc,Rd × γM0 / Mcr) = √(5449.8/5945.3) = 0.957

[p912] h/b = 1500/400 = 3.75 > 2

[p913] Welded section → Table 6.5: Buckling curve d

[p914] αLT = 0.76

[p915] UK NA: λ̄LT,0 = 0.4, β = 0.75

[p916] ΦLT = 0.5×(1 + αLT(λ̄LT - λ̄LT,0) + β×λ̄LT²)

[p917] = 0.5×(1 + 0.76×(0.957 - 0.4) + 0.75×0.957²)

[p918] = 0.5×(1 + 0.4236 + 0.6875)

[p919] = 1.0556

[p920] χLT = 1/(ΦLT + √(ΦLT² - β×λ̄LT²))

[p921] = 1/(1.0556 + √(1.1142 - 0.6875))

[p922] = 1/(1.0556 + 0.6532)

[p923] = 0.5852

[p924] Check: χLT ≤ 1.0 and ≤ 1/λ̄LT² = 1.0909

[p925] χLT = 0.5852

[p926] Modification factor f (Eq. 6.58):

[p927] kc = 1/C1 = 1/1.127 = 0.8873

[p928] f = 1 - 0.5(1-kc)(1 - 2(λ̄LT - 0.8)²)

[p929] = 1 - 0.5×(1-0.8873)×(1 - 2×(0.957 - 0.8)²)

[p930] = 0.9464

[p931] f = 0.9464

[p932] χLT,mod = χLT/f = 0.5852/0.9464 = 0.6183

[p933] Check: χLT,mod ≤ 1/0.957² = 1.0909 → χLT,mod = 0.6183

[p934] 4d. LTB Resistance

[p935] Mb,Rd = χLT,mod × Mc,Rd / γM1 = 0.6183 × 5449.8 / 1.0

[p936] = 3369.7 kNm

[p937] MEd/Mb,Rd = 2608/3369.7 = 0.774 (77.4%)

[p938] Lateral torsional buckling: ADEQUATE

[p939] 5. Shear Buckling and Flange-Induced Buckling

[p940] 5a. Shear Buckling Check Requirement (EN 1993-1-5, Cl. 5.1)

[p941] η = 1.0 (UK NA to EN 1993-1-5)

[p942] hw/tw = 121.7

[p943] 72ε/η = 72×0.814/1.0 = 58.6

[p944] 121.7 > 58.6 → Shear buckling verification required

[p945] 5b. Shear Buckling Coefficient (EN 1993-1-5, Annex A)

[p946] No intermediate transverse stiffeners:

[p947] Panel length a = L = 8000 mm (full span)

[p948] a/hw = 5.48 >> 1

[p949] kτ = 5.34 + 4/(a/hw)² = 5.34 + 4/5.48² = 5.34 + 0.1332 = 5.473

[p950] (essentially kτ → 5.34 for very long panels)

[p951] 5c. Web Slenderness for Shear (EN 1993-1-5, Cl. 5.3)

[p952] λ̄w = (hw/tw)/(37.4×ε×√kτ)

[p953] = 121.7/(37.4×0.814×√5.473)

[p954] = 121.7/71.19 = 1.709

[p955] 5d. Shear Buckling Resistance — Non-Rigid End Posts (Table 5.1)

[p956] λ̄w = 1.709 ≥ 0.83/η = 0.830

[p957] Non-rigid end post: χw = 0.83/λ̄w = 0.83/1.709 = 0.486

[p958] Vbw,Rd = χw × fyw × hw × tw / (√3 × γM1)

[p959] = 0.486 × 355 × 1460 × 12 / (√3 × 1.0) / 10³

[p960] = 1743.9 kN

[p961] Flange contribution (EN 1993-1-5, Cl. 5.4(1)):

[p962] At support: MEd = 0 < Mf,Rd → flange contribution available

[p963] c = a×(0.25 + 1.6bftf²fyf/(twhw²fyw))

[p964] = 8000×(0.25 + 0.01297) = 8000×0.26297 = 2103.7 mm

[p965] Vbf,Rd = bf×tf²×fyf/(c×γM1) = 400×20²×460/(2103.7×1.0)/10³

[p966] = 35.0 kN

[p967] Vb,Rd = Vbw,Rd + Vbf,Rd = 1743.9 + 35.0 = 1778.9 kN

[p968] Upper limit: η×fyw×hw×tw/(√3×γM1) = 3590.9 kN

[p969] Vb,Rd = min(1778.9, 3590.9) = 1778.9 kN

[p970] VEd/Vb,Rd = 1304/1778.9 = 0.733 (73.3%)

[p971] Shear buckling: ADEQUATE

[p972] 5e. Flange-Induced Buckling (EN 1993-1-5, Cl. 8)

[p973] k = 0.3 (elastic utilisation of web, Class 4)

[p974] Aw = hw×tw = 1460×12 = 17520 mm²

[p975] Afc = bf×tf = 400×20 = 8000 mm² (compression flange)

[p976] √(Aw/Afc) = √(17520/8000) = 1.480

[p977] Limit: k×E/fyf×√(Aw/Afc) = 0.3×210000/460×1.480

[p978] = 137.0×1.480 = 202.7

[p979] hw/tw = 121.7

[p980] 121.7 ≤ 202.7 → Flange-induced buckling: ADEQUATE

[p981] 6. Conclusion

[p982] Governing check: Lateral torsional buckling at 77.4% — ADEQUATE

[p983] Summary Table

[p984] Check                               Demand       Capacity     Util.      Status

[p985] Classification                      --           --           --         Class 4

[p986] Shear lag (β)                       0.9963       1.0          0.37%      Negligible

[p987] Flange plate buckling               c/t=9.7      14ε=10.01    --         Class 3

[p988] Web plate buckling                  λ̄p=1.113    ρ=0.807      --         Class 4

[p989] Cross-section bending               2608 kNm     5450 kNm     47.9%      ADEQUATE

[p990] LTB (modified method)               2608 kNm     3370 kNm     77.4%      ADEQUATE

[p991] Shear buckling (non-rigid EP)       1304 kN      1779 kN      73.3%      ADEQUATE

[p992] Flange-induced buckling             hw/tw=121.7  limit=202.7  --         ADEQUATE

[p993] References

[p994] BS EN 1993-1-1:2005, Table 5.2 — Classification of cross-sections

[p995] BS EN 1993-1-1:2005, Cl. 6.2.5 — Bending resistance

[p996] BS EN 1993-1-1:2005, Cl. 6.3.2.3 — LTB (modified method), Table 6.5

[p997] BS EN 1993-1-5:2006, Cl. 3.2.1, Table 3.1 — Shear lag

[p998] BS EN 1993-1-5:2006, Cl. 4.4, Table 4.1 — Plate buckling effective widths

[p999] BS EN 1993-1-5:2006, Cl. 4.6 — Hybrid girders

[p1000] BS EN 1993-1-5:2006, Cl. 5.1-5.4, Table 5.1 — Shear buckling resistance

[p1001] BS EN 1993-1-5:2006, Cl. 8 — Flange-induced buckling

[p1002] BS EN 1993-1-5:2006, Annex A.3 — Shear buckling coefficients

[p1003] UK NA to BS EN 1993-1-1 — γM0 = 1.0, γM1 = 1.0

[p1004] UK NA to BS EN 1993-1-5 — η = 1.0

[p1005] SN003a (NCCI) — Elastic critical moment coefficients

[p1006] EN 10025-6 — S460 yield and tensile strengths