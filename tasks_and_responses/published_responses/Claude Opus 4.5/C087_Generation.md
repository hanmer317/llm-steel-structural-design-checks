[p690] C087 — IPE 400 Beam LTB — Two Bracing Cases, S355

[p691] 6 m span, S355, two lateral bracing configurations

[p692] 1. Actions, Properties, Materials and Classification

[p693] 1a. IPE 400 cross-section properties

[p694] h   = 400 mm       b   = 180 mm

[p695] tw  = 8.6 mm       tf  = 13.5 mm

[p696] r   = 21 mm        hw  = h - 2tf = 373 mm

[p697] A   = 8446 mm2

[p698] Iy  = 23130 cm4      Iz  = 1318 cm4

[p699] Wpl,y = 1307 cm3   Wel,y = 1156 cm3

[p700] It  = 51.08 cm4     Iw  = 490 x10^9 mm6

[p701] 1b. Material: S355 (tf = 13.5 mm <= 16 mm)

[p702] fy = 355 MPa, fu = 510 MPa

[p703] E  = 210000 MPa, G = 81000 MPa

[p704] epsilon = sqrt(235/355) = 0.8136

[p705] 1c. Design actions (governing end span, 6 m)

[p706] M(x=0)   = -93.7 kNm (hogging)

[p707] M(x=3m)  = 114.3 kNm (sagging)

[p708] M(x=6m)  = -111.4 kNm (hogging)

[p709] VEd = 75.9 kN

[p710] Maximum moment: M_max = 114.3 kNm

[p711] 1d. Cross-section classification (EN 1993-1-1, Table 5.2)

[p712] epsilon = 0.8136

[p713] Flange (outstand, Table 5.2 Sheet 2):

[p714] c = b/2 - tw/2 - r = 90.0 - 4.3 - 21 = 64.7 mm

[p715] c/tf = 64.7/13.5 = 4.79

[p716] Class 1 limit: 9*epsilon = 7.32

[p717] 4.79 <= 7.32 -> Flange is Class 1

[p718] Web (internal, bending, Table 5.2 Sheet 1):

[p719] c = h - 2tf - 2r = 400 - 27 - 42 = 331 mm

[p720] c/tw = 331/8.6 = 38.49

[p721] Class 1 limit: 72*epsilon = 58.58

[p722] 38.49 <= 58.58 -> Web is Class 1

[p723] Cross-section is Class 1 -> Use Wpl,y

[p724] 2. Cross-section Resistance

[p725] 2a. Bending resistance (EN 1993-1-1, 6.2.5)

[p726] Mc,Rd = Wpl,y x fy / gamma_M0

[p727] = 1307 x 10^3 x 355 / 1.0

[p728] = 463985000 Nmm

[p729] = 464.0 kNm

[p730] MEd / Mc,Rd = 114.3 / 464.0 = 0.2463 = 24.6%

[p731] -> ADEQUATE

[p732] 2b. Shear resistance (EN 1993-1-1, 6.2.6)

[p733] Av = A - 2btf + (tw + 2r)tf

[p734] = 8446 - 2 x 180 x 13.5 + (8.6 + 2 x 21) x 13.5

[p735] = 8446 - 4860 + 683.1

[p736] = 4269.1 mm2

[p737] Check: >= hw x tw = 373 x 8.6 = 3207.8 mm2 -> OK

[p738] Vpl,Rd = Av x (fy/sqrt(3)) / gamma_M0

[p739] = 4269.1 x (355/1.732) / 1.0

[p740] = 4269.1 x 204.96

[p741] = 874992 N = 875.0 kN

[p742] VEd / Vpl,Rd = 75.9 / 875.0 = 0.0867 = 8.7%

[p743] VEd / Vpl,Rd = 8.7% < 50% -> No M-V interaction required

[p744] 2c. Web shear buckling (EN 1993-1-5, 5.1)

[p745] hw/tw = 373/8.6 = 43.37

[p746] Limit = 72*epsilon/eta = 72 x 0.8136 / 1.0 = 58.58

[p747] 43.37 < 58.58 -> No shear buckling check required

[p748] 3. Case (a): End Restraints Only -- LTB Check

[p749] 3a. Moment distribution (piecewise linear)

[p750] M(0)   = -93.7 kNm (hogging)

[p751] M(L/4) = 10.3 kNm

[p752] M(L/2) = 114.3 kNm (sagging, maximum)

[p753] M(3L/4)= 1.5 kNm

[p754] M(L)   = -111.4 kNm (hogging)

[p755] 3b. Equivalent moment factor C1

[p756] Using numerical integration (Galea approximation):

[p757] kappa = (1/L) x integral[M(x)/Mmax]^2 dx

[p758] = 0.304587

[p759] C1 = 1/sqrt(kappa) = 1/sqrt(0.304587) = 1.812

[p760] C2 = 0.553 (concentrated load at midspan, ENV 1993-1-1 Table F.1.2)

[p761] Load at upper flange: zg = h/2 = 200 mm (destabilizing)

[p762] 3c. Elastic critical moment Mcr (3-factor formula)

[p763] Mcr = C1 x (pi^2.E.Iz/L^2) x [sqrt(Iw/Iz + L^2.G.It/(pi^2.E.Iz) + (C2.zg)^2) - C2.zg]

[p764] pi^2.E.Iz/L^2 = 758808 Nmm

[p765] Iw/Iz = 4.900e+11/1.318e+07 = 37177.54 mm^2

[p766] L^2.G.It/(pi^2.E.Iz) = 54526.04 mm^2

[p767] (C2.zg)^2 = (0.553 x 200)^2 = 12232 mm^2

[p768] sqrt(sum) = sqrt(37177.54 + 54526.04 + 12232)

[p769] = sqrt(103935.94)

[p770] = 322.39 mm

[p771] Mcr,a = 1.812 x 758808 x (322.39 - 110.6)

[p772] = 291195097 Nmm = 291.2 kNm

[p773] Without load-height effect:

[p774] Mcr,a,0 = 1.812 x 758808 x sqrt(37177.54 + 54526.04)

[p775] = 416360724 Nmm = 416.4 kNm

[p776] Load-height reduction: 30.1%

[p777] 3d. LTB slenderness (EN 1993-1-1, Eq 6.56)

[p778] lambda_LT = sqrt(Wpl,y x fy / Mcr)

[p779] = sqrt(1307e3 x 355 / 291195097)

[p780] = sqrt(463985000 / 291195097)

[p781] = sqrt(1.593382)

[p782] = 1.2623

[p783] 3e. LTB curve selection (EN 1993-1-1, Table 6.4)

[p784] h/b = 400/180 = 2.22 > 2

[p785] Rolled I-section -> Buckling curve b

[p786] alpha_LT = 0.34

[p787] 3f. Buckling reduction factor (EN 1993-1-1, Eq 6.56)

[p788] Phi_LT = 0.5 x [1 + alpha_LT x (lambda_LT - 0.2) + lambda_LT^2]

[p789] = 0.5 x [1 + 0.34 x (1.2623 - 0.2) + 1.2623^2]

[p790] = 0.5 x [1 + 0.3612 + 1.5934]

[p791] = 0.5 x 2.9546

[p792] = 1.4773

[p793] chi_LT = 1 / (Phi_LT + sqrt(Phi_LT^2 - lambda_LT^2))

[p794] = 1 / (1.4773 + sqrt(2.1824 - 1.5934))

[p795] = 1 / (1.4773 + 0.7674)

[p796] = 1 / 2.2447

[p797] = 0.4455

[p798] 3g. Buckling resistance

[p799] Mb,Rd = chi_LT x Wpl,y x fy / gamma_M1

[p800] = 0.4455 x 1307e3 x 355 / 1.0

[p801] = 206.7 kNm

[p802] MEd / Mb,Rd = 114.3 / 206.7 = 55.3%

[p803] -> ADEQUATE

[p804] 4. Case (b): Additional Mid-span Restraint -- LTB Check

[p805] 4a. Segment geometry and moment distribution

[p806] Each segment length: L_seg = L/2 = 3000 mm

[p807] Load applied at braced sections -> no transverse load between bracing

[p808] -> C2 = 0 (no load-height effect for between-brace segments)

[p809] Left segment (0 to 3000 mm):

[p810] M1 = -93.7 kNm, M2 = 114.3 kNm

[p811] M_max = 114.3 kNm

[p812] psi = -93.7/114.3 = -0.820 (double curvature)

[p813] Right segment (3000 to 6000 mm):

[p814] M1 = 114.3 kNm, M2 = -111.4 kNm

[p815] M_max = 114.3 kNm

[p816] psi = -111.4/114.3 = -0.975 (double curvature)

[p817] 4b. Equivalent moment factor C1 (ENV 1993-1-1, Eq F.1)

[p818] C1 = 1.75 - 1.05.psi + 0.3.psi^2 (limited to 2.578)

[p819] Left segment:

[p820] C1 = 1.75 - 1.05 x (-0.820) + 0.3 x (-0.820)^2

[p821] = 1.75 + 0.861 + 0.202

[p822] = 2.812 -> min(_, 2.578) = 2.578

[p823] Right segment:

[p824] C1 = 1.75 - 1.05 x (-0.975) + 0.3 x (-0.975)^2

[p825] = 1.75 + 1.023 + 0.285

[p826] = 3.058 -> min(_, 2.578) = 2.578

[p827] 4c. Elastic critical moment (3-factor formula, C2 = 0)

[p828] pi^2.E.Iz/L_seg^2 = 3035232 Nmm

[p829] Iw/Iz = 37177.54 mm^2

[p830] L_seg^2.G.It/(pi^2.E.Iz) = 13631.51 mm^2

[p831] sqrt(Iw/Iz + L^2.G.It/(pi^2.E.Iz)) = sqrt(50809.05) = 225.41 mm

[p832] Left segment:

[p833] Mcr,left = 2.578 x 3035232 x 225.41

[p834] = 1763784001 Nmm = 1763.8 kNm

[p835] Right segment:

[p836] Mcr,right = 2.578 x 3035232 x 225.41

[p837] = 1763784001 Nmm = 1763.8 kNm

[p838] Governing: left segment, Mcr = 1763.8 kNm

[p839] 4d. LTB slenderness (EN 1993-1-1, Eq 6.56)

[p840] lambda_LT = sqrt(Wpl,y x fy / Mcr)

[p841] = sqrt(463985000 / 1763784001)

[p842] = 0.5129

[p843] 4e. Buckling reduction factor

[p844] Phi_LT = 0.5 x [1 + 0.34 x (0.5129 - 0.2) + 0.5129^2]

[p845] = 0.5 x [1 + 0.1064 + 0.2631]

[p846] = 0.6847

[p847] chi_LT = 1 / (0.6847 + sqrt(0.4688 - 0.2631))

[p848] = 1 / (0.6847 + 0.4536)

[p849] = 0.8785

[p850] 4f. Buckling resistance

[p851] Mb,Rd = chi_LT x Wpl,y x fy / gamma_M1

[p852] = 0.8785 x 1307e3 x 355 / 1.0

[p853] = 407.6 kNm

[p854] MEd / Mb,Rd = 114.3 / 407.6 = 28.0%

[p855] -> ADEQUATE

[p856] 5. Comparison of Restraint Arrangements

[p857] Summary Table

[p858] Check                      Case (a)           Case (b)

[p859] Span                      6 m (unbraced)   3.0 m segments

[p860] C1                        1.812              2.578 / 2.578

[p861] Load height (C2.zg)       Included (C2=0.553) Not applicable

[p862] Mcr                       291.2 kNm        1763.8 kNm

[p863] lambda_LT                 1.2623            0.5129

[p864] chi_LT                    0.4455            0.8785

[p865] Mb,Rd                     206.7 kNm        407.6 kNm

[p866] MEd/Mb,Rd                 55.3%             28.0%

[p867] Cross-section bending:    MEd/Mc,Rd = 24.6%

[p868] Shear:                    VEd/Vpl,Rd = 8.7%

[p869] Adding mid-span lateral restraint increases LTB resistance by 97%.

[p870] This is due to:

[p871] 1. Halving the unbraced length (6 m to 3 m), increasing Mcr significantly

[p872] 2. Eliminating the destabilizing load-height effect (load at braced points)

[p873] 3. High C1 values from double-curvature moment in each half-span

[p874] Case (a): MEd/Mb,Rd = 55.3% -- ADEQUATE

[p875] Case (b): MEd/Mb,Rd = 28.0% -- ADEQUATE

[p876] References

[p877] EN 1993-1-1:2005, 5.5 -- Cross-section classification

[p878] EN 1993-1-1:2005, 6.2.5 -- Bending resistance

[p879] EN 1993-1-1:2005, 6.2.6 -- Shear resistance

[p880] EN 1993-1-1:2005, 6.3.2.2 -- LTB, general case (Eq 6.56)

[p881] EN 1993-1-1:2005, Table 6.3 -- Imperfection factors

[p882] EN 1993-1-1:2005, Table 6.4 -- Buckling curves for LTB

[p883] EN 1993-1-5:2006, 5.1 -- Web shear buckling criterion

[p884] ENV 1993-1-1:1992, Annex F, Table F.1.1 -- C1 for end moments

[p885] ENV 1993-1-1:1992, Annex F, Table F.1.2 -- C2 for load height

[p886] EN 10025-2 -- Material properties for S355

[p887] 