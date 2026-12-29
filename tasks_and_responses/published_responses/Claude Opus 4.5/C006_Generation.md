[p781] C006 — Beam with Moment Connections — 457×191×67 UKB, S275

[p782] 1. ULS Actions

[p783] 1a. Characteristic actions

[p784] Self-weight UDL:  g_k = 3.0 kN/m (permanent, full span)

[p785] At B: G_1 = 40.0 kN (permanent), Q_1 = 60.0 kN (variable)

[p786] At C: G_2 = 20.0 kN (permanent), Q_2 = 30.0 kN (variable)

[p787] Variable actions are not storage loads and are not independent of each other.

[p788] → Single variable action source; both Q_1 and Q_2 are leading variable actions.

[p789] → ψ_0 = 0.7 (Category A: domestic/residential, BS EN 1990 UK NA Table NA.A1.1)

[p790] 1b. ULS combination (BS EN 1990, Eq 6.10a/b, UK NA)

[p791] Eq 6.10a: 1.35G_k + 1.5 ψ_0 Q_k = 1.35G + 1.05Q

[p792] Eq 6.10b: ξ × 1.35G_k + 1.5Q_k = 1.25G + 1.5Q  (ξ = 0.925 per UK NA)

[p793] Eq 6.10a:  w = 1.35×3.0 = 4.05 kN/m

[p794] P_B = 1.35×40.0 + 1.05×60.0 = 54.0 + 63.0 = 117.0 kN

[p795] P_C = 1.35×20.0 + 1.05×30.0 = 27.0 + 31.5 = 58.5 kN

[p796] Eq 6.10b:  w = 0.925×1.35×3.0 = 3.75 kN/m

[p797] P_B = 1.25×40.0 + 1.5×60.0 = 49.95 + 90.0 = 139.95 kN

[p798] P_C = 1.25×20.0 + 1.5×30.0 = 24.98 + 45.0 = 69.98 kN

[p799] Eq 6.10b governs for the point loads (larger Q contribution).

[p800] The supplied design values (w = 3.7, P_B = 140, P_C = 70) correspond to Eq 6.10b

[p801] with rounding: w = 3.75 ≈ 3.7 kN/m, P_B = 139.95 ≈ 140 kN, P_C = 69.98 ≈ 70 kN

[p802] 1c. Supplied design moments and shears

[p803] UDL (design)     w_Ed = 3.7 kN/m

[p804] Point loads      P_B  = 140.0 kN,  P_C = 70.0 kN

[p805] Hogging:  M_A = 260.0 kNm,  M_D = 223.0 kNm

[p806] Sagging:  M_B = 134.0 kNm,  M_C = 78.0 kNm

[p807] Shears:   V_A = 137.0 kN,   V_D = 106.0 kN

[p808] Shear diagram:

[p809] A to B-:  +137 to +126 kN

[p810] B to C:   -14 to -25 kN

[p811] C to D:   -95 to -106 kN

[p812] Governing moment: M_Ed = 260.0 kNm (hogging at A)

[p813] Governing shear:  V_Ed = 137.0 kN (at A)

[p814] 1d. Unrestrained length

[p815] LTBeam: lateral displacement and twist restrained at both ends;

[p816] lateral-bending rotation and warping free.

[p817] Loads through bottom flange — no LTR.

[p818] Unrestrained length L_cr = 9.0 m

[p819] 2. Length, Properties and Classification

[p820] 2a. Section properties — 457×191×67 UKB (SCI P363)

[p821] h  = 453.4 mm       b  = 189.9 mm

[p822] tw = 8.5 mm       tf = 12.7 mm

[p823] r  = 10.2 mm       d  = 407.6 mm

[p824] A  = 8550 mm²

[p825] Iy = 293.8×10⁶ mm⁴    Iz = 14.52×10⁶ mm⁴

[p826] Wel,y = 1296×10³ mm³   Wpl,y = 1470×10³ mm³

[p827] It = 37.1×10⁴ mm⁴    Iw = 7.050e+11 mm⁶

[p828] 2b. Material — S275 (EN 10025-2, Table 3.1)

[p829] tf = 12.7 mm ≤ 16 mm → fy = 275.0 MPa, fu = 430.0 MPa

[p830] E = 210000.0 MPa, G = 81000.0 MPa

[p831] 2c. Partial factors (UK NA)

[p832] γ_M0 = 1.0   γ_M1 = 1.0

[p833] 2d. Classification (EN 1993-1-1, Table 5.2)

[p834] ε = √(235/275.0) = 0.9244

[p835] Flange: c_f = (189.9 - 8.5)/2 - 10.2 = 80.5 mm

[p836] c_f/t_f = 80.5/12.7 = 6.34

[p837] Class 1 limit: 9ε = 8.32 → 6.34 < 8.32 → Flange Class 1

[p838] Web: c_w/t_w = 407.6/8.5 = 48.0

[p839] Class 1 limit: 72ε = 66.6 → 48.0 < 66.6 → Web Class 1

[p840] Overall: Class 1

[p841] W_y = W_pl,y = 1470×10³ mm³

[p842] 3. Cross-Section Resistance

[p843] 3a. Shear resistance (Cl 6.2.6)

[p844] h_w = 453.4 - 2×12.7 = 428.0 mm

[p845] A_v = 8550 - 2×189.9×12.7 + (8.5+2×10.2)×12.7

[p846] = 8550 - 4823.5 + 367.0 = 4093.6 mm²

[p847] Min: η h_w t_w = 1.0×428.0×8.5 = 3638.0 mm²

[p848] A_v = 4093.6 mm²

[p849] V_pl,Rd = 4093.6×275.0/(√3×1.0)/1000 = 649.9 kN

[p850] V_Ed/V_pl,Rd = 137.0/649.9 = 21.1%

[p851] Shear resistance                        21.1%  ADEQUATE

[p852] 3b. Shear buckling (Cl 6.2.6(6))

[p853] h_w/t_w = 428.0/8.5 = 50.4

[p854] 72ε/η = 66.6

[p855] 50.4 < 66.6 → No shear buckling check required

[p856] 3c. Bending resistance (Cl 6.2.5)

[p857] M_c,Rd = W_pl,y × f_y / γ_M0 = 1470×10³ × 275.0 / 1.0 / 10⁶ = 404.2 kNm

[p858] M_Ed/M_c,Rd = 260.0/404.2 = 64.3%

[p859] Cross-section bending                   64.3%  ADEQUATE

[p860] 3d. Shear-moment interaction (Cl 6.2.8)

[p861] V_Ed = 137.0 kN < 0.5V_pl,Rd = 325.0 kN → no reduction needed

[p862] 4. Lateral-Torsional Buckling — Direct Calculation

[p863] 4a. Supplied elastic critical moments (LTBeam)

[p864] M_cr (actual) = 355.7 kNm

[p865] M_cr (uniform) = 134.2 kNm

[p866] C_1 = 355.7/134.2 = 2.651

[p867] 4b. Non-dimensional slenderness (Cl 6.3.2.2)

[p868] W_y f_y = 1470×10³ × 275.0 / 10⁶ = 404.2 kNm

[p869] λ̄_LT = √(404.2/355.7) = 1.0661

[p870] 4c. Buckling curve (Table 6.5, modified method)

[p871] h/b = 453.4/189.9 = 2.388

[p872] h/b > 2.0, rolled → Curve c → α_LT = 0.49

[p873] 4d. Modified method (Cl 6.3.2.3, UK NA)

[p874] λ̄_LT,0 = 0.4, β = 0.75 (UK NA)

[p875] Φ_LT = 0.5[1 + 0.49(1.0661-0.4) + 0.75×1.0661²]

[p876] = 0.5[1 + 0.3264 + 0.8524]

[p877] = 1.0894

[p878] χ_LT = 1/[1.0894 + √(1.1867 - 0.8524)]

[p879] = 1/[1.0894 + 0.5782] = 0.5997

[p880] 4e. f factor (Eq 6.58)

[p881] k_c = 1/2.651 = 0.3773

[p882] f = 1 - 0.5(1-0.3773)[1 - 2(1.0661-0.8)²]

[p883] = 1 - 0.3114 × [1 - 0.1416]

[p884] = 1 - 0.3114 × 0.8584

[p885] = 0.7327

[p886] χ_LT,mod = 0.5997/0.7327 = 0.8184

[p887] Check: ≤ 1.0 ✓,  ≤ 1/λ̄_LT² = 0.8799 ✓

[p888] 4f. Buckling resistance

[p889] M_b,Rd = χ_LT,mod × W_y × f_y / γ_M1

[p890] = 0.8184 × 1470×10³ × 275.0 / 10⁶ = 330.8 kNm

[p891] M_Ed/M_b,Rd = 260.0/330.8 = 78.6%

[p892] LTB resistance (direct)                 78.6%  ADEQUATE

[p893] 5. Blue Book Approach

[p894] 5a. Blue Book shear and bending

[p895] V_pl,Rd = 649.9 kN → V_Ed/V_pl,Rd = 21.1%  ADEQUATE

[p896] M_c,Rd  = 404.2 kNm → M_Ed/M_c,Rd  = 64.3%  ADEQUATE

[p897] 5b. Blue Book LTB — SN003a

[p898] M_cr,0 = (π²EI_z)/(k_zL)² × √[(k_z/k_w)² I_w/I_z + (k_zL)² GI_t/(π²EI_z)]

[p899] k_z = k_w = 1.0 (fork ends)

[p900] π²EI_z/(k_zL)² = 371535.8 N

[p901] I_w/I_z = 48553.7

[p902] (k_zL)²GI_t/(π²EI_z) = 80883.2

[p903] √(48553.7 + 80883.2) = 359.77

[p904] M_cr,0 (SN003a) = 133.7 kNm   (LTBeam: 134.2 kNm)

[p905] M_cr (BB) = C_1 × M_cr,0 = 2.651 × 133.7 = 354.3 kNm

[p906] λ̄_LT (BB) = √(404.2/354.3) = 1.0682

[p907] Φ_LT = 1.0916

[p908] χ_LT = 0.5984

[p909] f = 0.7334

[p910] χ_LT,mod = 0.8159

[p911] M_b,Rd (BB) = 0.8159 × 1470×10³ × 275.0 / 10⁶ = 329.8 kNm

[p912] M_Ed/M_b,Rd = 260.0/329.8 = 78.8%

[p913] Blue Book LTB resistance                78.8%  ADEQUATE

[p914] 5c. Comparison

[p915] Direct:    M_b,Rd = 330.8 kNm  (LTBeam M_cr = 355.7 kNm)

[p916] Blue Book: M_b,Rd = 329.8 kNm  (SN003a M_cr = 354.3 kNm)

[p917] Difference: 0.3%

[p918] 5d. Transverse force provisions

[p919] Point loads at B and C applied through bottom flange.

[p920] EN 1993-1-5 Section 6 governs transverse-force (web crippling) resistance.

[p921] Applicable but noted for record; full development outside task scope.

[p922] Loads do not provide lateral-torsional restraint (Cl 6.3.2.1).

[p923] 6. Summary

[p924] Summary Table

[p925] Cross-section shear              V_Ed/V_pl,Rd  = 21.1%  ADEQUATE

[p926] Cross-section bending            M_Ed/M_c,Rd   = 64.3%  ADEQUATE

[p927] LTB (direct, LTBeam Mcr)         M_Ed/M_b,Rd   = 78.6%  ADEQUATE

[p928] LTB (Blue Book, SN003a Mcr)      M_Ed/M_b,Rd   = 78.8%  ADEQUATE

[p929] Governing: LTB (direct) at 78.6%

[p930] 457×191×67 UKB in S275: ADEQUATE for the applied loading

[p931] References

[p932] BS EN 1990:2002 + UK NA — Eq 6.10a/b, Table NA.A1.1

[p933] EN 1993-1-1:2005 + UK NA — Table 5.2, Cl 6.2.5, 6.2.6, 6.2.8, 6.3.2.2, 6.3.2.3

[p934] EN 1993-1-1 Table 6.4, Table 6.5, Eq 6.56, 6.57, 6.58

[p935] SCI P363 — Steel Building Design: Design Data

[p936] NCCI SN003a — Elastic critical moment

[p937] EN 10025-2 Table 3.1 — S275 material strengths