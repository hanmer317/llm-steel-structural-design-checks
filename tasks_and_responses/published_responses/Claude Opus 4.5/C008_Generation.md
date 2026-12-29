[p600] C008 — Beam with Moment Connections — 305×305×97 UKC, S355

[p601] 1. Actions and Effective Length

[p602] 1a. Supplied design actions (ULS)

[p603] The upstream analysis provides the following design values:

[p604] UDL (design)           w_Ed = 5.6 kN/m

[p605] Point load at B        P_B  = 240.0 kN

[p606] Point load at C        P_C  = 120.0 kN

[p607] Hogging moment at A    M_A  = 330.0 kNm

[p608] Hogging moment at D    M_D  = 280.0 kNm

[p609] Sagging moment at B    M_B  = 320.0 kNm

[p610] Sagging moment at C    M_C  = 250.0 kNm

[p611] Support shear at A     V_A  = 225.0 kN

[p612] Support shear at D     V_D  = 185.0 kN

[p613] Shear diagram (from supplied data):

[p614] A to B-:  +225 kN to +208 kN

[p615] B to C:   -32 kN to -48 kN

[p616] C to D:   -168 kN to -185 kN

[p617] Governing design moment: M_Ed = 330.0 kNm (hogging at A)

[p618] Governing design shear:  V_Ed = 225.0 kN (at A)

[p619] 1b. Unrestrained length

[p620] LTBeam model: lateral displacement and twist restrained at A and D (ends).

[p621] Lateral-bending rotation and warping free at both ends.

[p622] Loads applied through bottom flange — not providing LTR.

[p623] Unrestrained length L_cr = L = 9.0 m

[p624] 2. Properties and Classification

[p625] 2a. Section properties — 305×305×97 UKC (SCI P363)

[p626] h   = 307.9 mm      b  = 305.3 mm

[p627] tw  = 9.9 mm      tf = 15.4 mm

[p628] r   = 15.2 mm       d  = 246.7 mm

[p629] A   = 12300 mm²      Iy = 222.5 × 10⁶ mm⁴

[p630] Iz  = 73.08 × 10⁶ mm⁴

[p631] Wel,y = 1445 × 10³ mm³   Wpl,y = 1592 × 10³ mm³

[p632] Wel,z = 478.7 × 10³ mm³   Wpl,z = 728.4 × 10³ mm³

[p633] It  = 91.2 × 10⁴ mm⁴   Iw = 1.26e+12 mm⁶

[p634] 2b. Material properties — S355 (EN 10025-2, Table 3.1)

[p635] tf = 15.4 mm ≤ 16 mm → fy = 355.0 MPa, fu = 510.0 MPa

[p636] E = 210000 MPa, G = 81000 MPa

[p637] 2c. Partial factors (UK NA)

[p638] γ_M0 = 1.0   γ_M1 = 1.0

[p639] 2d. Cross-section classification (EN 1993-1-1, Table 5.2)

[p640] ε = √(235/355.0) = 0.8136

[p641] Flange outstand: c_f = (b - tw)/2 - r = (305.3 - 9.9)/2 - 15.2 = 132.5 mm

[p642] c_f/t_f = 132.5/15.4 = 8.60

[p643] Class 1 limit: 9ε = 7.32

[p644] Class 2 limit: 10ε = 8.14

[p645] Class 3 limit: 14ε = 11.39

[p646] 8.60 > 8.14 (10ε) but ≤ 11.39 (14ε) → Flange is Class 3

[p647] Web in bending: c_w/t_w = 246.7/9.9 = 24.9

[p648] Class 1 limit: 72ε = 58.6

[p649] 24.9 < 58.6 → Web is Class 1

[p650] Overall cross-section: Class 3 (flange governs)

[p651] Section modulus for bending: Wy = Wel,y = 1445 × 10³ mm³

[p652] 3. Cross-Section Resistance

[p653] 3a. Shear resistance (EN 1993-1-1, Cl 6.2.6)

[p654] h_w = h - 2t_f = 307.9 - 2×15.4 = 277.1 mm

[p655] A_v = A - 2bt_f + (t_w + 2r)t_f

[p656] = 12300 - 2×305.3×15.4 + (9.9 + 2×15.2)×15.4

[p657] = 12300 - 9403.2 + 620.6 = 3517.4 mm²

[p658] Minimum: η×h_w×t_w = 1.0×277.1×9.9 = 2743.3 mm²

[p659] A_v = max(3517.4, 2743.3) = 3517.4 mm²

[p660] V_pl,Rd = A_v × f_y / (√3 × γ_M0)

[p661] = 3517.4 × 355.0 / (√3 × 1.0) / 1000

[p662] = 720.9 kN

[p663] V_Ed / V_pl,Rd = 225.0 / 720.9 = 31.2%

[p664] Shear resistance                        31.2%  ADEQUATE

[p665] 3b. Shear buckling check (EN 1993-1-1, Cl 6.2.6(6))

[p666] h_w/t_w = 277.1/9.9 = 28.0

[p667] 72ε/η = 72×0.8136/1.0 = 58.6

[p668] 28.0 < 58.6 → No shear buckling check required

[p669] 3c. Bending resistance (EN 1993-1-1, Cl 6.2.5)

[p670] M_c,Rd = W_y × f_y / γ_M0

[p671] = 1445 × 10³ × 355.0 / 1.0 / 10⁶

[p672] = 513.0 kNm

[p673] M_Ed / M_c,Rd = 330.0 / 513.0 = 64.3%

[p674] Cross-section bending resistance          64.3%  ADEQUATE

[p675] 3d. Shear-moment interaction (EN 1993-1-1, Cl 6.2.8)

[p676] V_Ed = 225.0 kN < 0.5 × V_pl,Rd = 360.5 kN

[p677] Low shear — no reduction of bending resistance required (Cl 6.2.8(2))

[p678] 4. Lateral-Torsional Buckling — Direct Calculation

[p679] 4a. Supplied elastic critical moments (LTBeam)

[p680] M_cr (actual moment distribution) = 607.7 kNm

[p681] M_cr (uniform bending)            = 460.5 kNm

[p682] 4b. Moment distribution factor

[p683] C_1 = M_cr,actual / M_cr,uniform = 607.7 / 460.5 = 1.320

[p684] 4c. Non-dimensional slenderness (EN 1993-1-1, Cl 6.3.2.2)

[p685] W_y × f_y = 1445 × 10³ × 355.0 / 10⁶ = 513.0 kNm

[p686] λ̄_LT = √(W_y f_y / M_cr) = √(513.0 / 607.7) = 0.9188

[p687] 4d. Buckling curve selection (EN 1993-1-1, Table 6.5 — modified method)

[p688] h/b = 307.9/305.3 = 1.009

[p689] h/b ≤ 2.0, rolled section → Curve b → α_LT = 0.34

[p690] 4e. Modified method (EN 1993-1-1, Cl 6.3.2.3, UK NA)

[p691] λ̄_LT,0 = 0.4 (UK NA to BS EN 1993-1-1)

[p692] β = 0.75 (UK NA to BS EN 1993-1-1)

[p693] Φ_LT = 0.5 × [1 + α_LT(λ̄_LT - λ̄_LT,0) + β × λ̄_LT²]

[p694] = 0.5 × [1 + 0.34×(0.9188 - 0.4) + 0.75×0.9188²]

[p695] = 0.5 × [1 + 0.1764 + 0.6331]

[p696] = 0.9047

[p697] χ_LT = 1 / [Φ_LT + √(Φ_LT² - β × λ̄_LT²)]

[p698] = 1 / [0.9047 + √(0.8185 - 0.6331)]

[p699] = 1 / [0.9047 + 0.4306]

[p700] = 0.7488

[p701] Check: χ_LT ≤ 1.0 ✓   χ_LT ≤ 1/λ̄_LT² = 1.1847 ✓

[p702] 4f. f factor (EN 1993-1-1, Cl 6.3.2.3, Eq 6.58)

[p703] k_c = 1/C_1 = 1/1.320 = 0.7578

[p704] f = 1 - 0.5(1 - k_c)[1 - 2(λ̄_LT - 0.8)²]

[p705] = 1 - 0.5×(1 - 0.7578) × [1 - 2×(0.9188 - 0.8)²]

[p706] = 1 - 0.5×0.2422 × [1 - 2×0.014105]

[p707] = 1 - 0.1211 × 0.9718

[p708] = 0.8823

[p709] χ_LT,mod = χ_LT / f = 0.7488 / 0.8823 = 0.8487

[p710] Check: χ_LT,mod ≤ 1.0 ✓   χ_LT,mod ≤ 1/λ̄_LT² = 1.1847 ✓

[p711] 4g. Buckling resistance moment

[p712] M_b,Rd = χ_LT,mod × W_y × f_y / γ_M1

[p713] = 0.8487 × 1445 × 10³ × 355.0 / 1.0 / 10⁶

[p714] = 435.4 kNm

[p715] M_Ed / M_b,Rd = 330.0 / 435.4 = 75.8%

[p716] LTB resistance (direct calculation)      75.8%  ADEQUATE

[p717] 5. Blue Book Approach

[p718] 5a. Blue Book shear resistance (SCI P363)

[p719] V_pl,Rd = 720.9 kN (same as Section 3a)

[p720] V_Ed / V_pl,Rd = 225.0/720.9 = 31.2%

[p721] Blue Book shear resistance              31.2%  ADEQUATE

[p722] 5b. Blue Book bending resistance (SCI P363)

[p723] M_c,Rd = 513.0 kNm (same as Section 3c)

[p724] M_Ed / M_c,Rd = 330.0/513.0 = 64.3%

[p725] Blue Book bending resistance            64.3%  ADEQUATE

[p726] 5c. Blue Book LTB resistance — SN003a/NCCI method

[p727] Calculate M_cr from section properties using SN003a (NCCI SN003):

[p728] M_cr = C_1 × (π²EI_z)/(k_z L)² × √[(k_z/k_w)² × I_w/I_z + (k_z L)² × GI_t/(π²EI_z)]

[p729] k_z = 1.0,  k_w = 1.0 (fork ends, free warping)

[p730] L = 9000 mm

[p731] π²EI_z / (k_z L)² = π² × 210000 × 73.08×10⁶ / (1.0×9000)²

[p732] = 1869961.0 N = 1869.96 kN

[p733] (k_z/k_w)² × I_w/I_z = (1.0/1.0)² × 1.26e+12/73.08×10⁶ = 17241.4

[p734] (k_z L)² × GI_t / (π²EI_z) = (1.0×9000)² × 81000×912000.0 / (π²×210000×73.08×10⁶)

[p735] = 39504.6

[p736] √(17241.4 + 39504.6) = √56745.9 = 238.21

[p737] M_cr,0 (calculated) = 1869961.0 × 238.21 / 10⁶ = 445.5 kNm

[p738] M_cr,0 (supplied LTBeam) = 460.5 kNm

[p739] Difference: 3.3% — the SN003a formula gives a close result

[p740] M_cr (Blue Book) = C_1 × M_cr,0 = 1.320 × 445.5 = 587.8 kNm

[p741] λ̄_LT (BB) = √(W_y f_y / M_cr) = √(513.0 / 587.8) = 0.9342

[p742] Φ_LT = 0.5 × [1 + 0.34×(0.9342 - 0.4) + 0.75×0.9342²]

[p743] = 0.9180

[p744] χ_LT = 1 / [0.9180 + √(0.8428 - 0.6545)]

[p745] = 0.7396

[p746] f = 1 - 0.5×(1 - 0.7578) × [1 - 2×(0.9342 - 0.8)²] = 0.8832

[p747] χ_LT,mod = 0.7396 / 0.8832 = 0.8374

[p748] M_b,Rd (BB) = χ_LT,mod × W_y × f_y / γ_M1

[p749] = 0.8374 × 1445×10³ × 355.0 / 1.0 / 10⁶

[p750] = 429.6 kNm

[p751] M_Ed / M_b,Rd = 330.0 / 429.6 = 76.8%

[p752] Blue Book LTB resistance                76.8%  ADEQUATE

[p753] 5d. Comparison of direct calculation and Blue Book approaches

[p754] Direct calc:  M_b,Rd = 435.4 kNm  (Mcr from LTBeam: 607.7 kNm)

[p755] Blue Book:    M_b,Rd = 429.6 kNm  (Mcr from SN003a: 587.8 kNm)

[p756] Difference in M_b,Rd: 5.8 kNm (1.3%)

[p757] The SN003a analytical formula gives a conservative M_cr

[p758] compared to the LTBeam finite-element analysis.

[p759] 5e. Transverse force provisions

[p760] The point loads at B and C are applied through the bottom flange.

[p761] EN 1993-1-5, Section 6 governs transverse-force (web crippling/crushing) resistance.

[p762] These provisions are applicable but are noted here for record only;

[p763] the problem scope does not require their full development.

[p764] The loads do not provide lateral-torsional restraint (Cl 6.3.2.1).

[p765] 6. Summary

[p766] Summary Table

[p767] Cross-section shear              V_Ed/V_pl,Rd  = 31.2%  ADEQUATE

[p768] Cross-section bending            M_Ed/M_c,Rd   = 64.3%  ADEQUATE

[p769] LTB (direct, LTBeam Mcr)         M_Ed/M_b,Rd   = 75.8%  ADEQUATE

[p770] LTB (Blue Book, SN003a Mcr)      M_Ed/M_b,Rd   = 76.8%  ADEQUATE

[p771] Governing check: LTB (direct calculation) at 75.8%

[p772] 305×305×97 UKC in S355: ADEQUATE for the applied loading

[p773] References

[p774] EN 1993-1-1:2005 + UK NA — Cl 5.5, Table 5.2, Cl 6.2.5, 6.2.6, 6.2.8, 6.3.2.2, 6.3.2.3

[p775] EN 1993-1-1 Table 6.4, Table 6.5 — LTB buckling curves

[p776] EN 1993-1-1 Eq 6.56, 6.57, 6.58 — Modified χ_LT method

[p777] SCI P363 — Steel Building Design: Design Data (section properties)

[p778] NCCI SN003a — Elastic critical moment formula

[p779] EN 10025-2 Table 3.1 — Material strengths for S355

[p780] 