[p504] Task 25 — C005: Simply Supported Beam

[p505] 

[p506] Verification Route

[p507] Design verification of a fully laterally restrained simply supported beam under UDL plus midspan point load. 533 × 210 × 92 UKB in S275 steel, span 6500 mm. Checks: classification, bending (Clause 6.2.5), shear (Clause 6.2.6), web bearing/buckling at supports (BS EN 1993-1-5, Clause 6), and SLS deflection (L/360 under variable actions).

[p508] 

[p509] Design Data

[p510] Parameter

[p511] Value

[p512] Section

[p513] 533 × 210 × 92 UKB, S275

[p514] Span

[p515] 6500 mm (simply supported)

[p516] UDL: g_1 / q_1

[p517] 15 / 30 kN/m

[p518] Point load: G_2 / Q_2

[p519] 40 / 50 kN (at midspan)

[p520] Bearing (supports)

[p521] 50 mm (unstiffened, c = 0)

[p522] Bearing (midspan)

[p523] 75 mm

[p524] SLS limit

[p525] L/360 (variable actions only)

[p526] 

[p527] Section Properties — 533 × 210 × 92 UKB

[p528] Property

[p529] Value

[p530] h

[p531] 533.1 mm

[p532] b

[p533] 209.3 mm

[p534] t_w

[p535] 10.1 mm

[p536] t_f

[p537] 15.6 mm

[p538] r

[p539] 12.7 mm

[p540] A

[p541] 117 cm² = 11,700 mm²

[p542] I_y

[p543] 55,200 cm⁴

[p544] W_el,y

[p545] 2072 cm³

[p546] W_pl,y

[p547] 2360 cm³

[p548] S275 (t_f = 15.6 mm ≤ 16 mm): f_y = 275 N/mm², f_u = 430 N/mm².

[p549] 

[p550] Check 1: Cross-Section Classification

[p551] ε = √(235/275) = 0.924

[p552] 

[p553] Flange: c_f/t_f = (209.3/2-10.1/2-12.7)/15.6

[p554] = (104.65-5.05-12.7)/15.6 = 86.9/15.6 = 5.57

[p555] Class 1: 9ε = 8.32;  5.57 < 8.32  → Class 1

[p556] 

[p557] Web: c_w/t_w = (533.1-2×15.6-2×12.7)/10.1

[p558] = 476.5/10.1 = 47.2

[p559] Class 1: 72ε = 66.5;  47.2 < 66.5  → Class 1

[p560] 

[p561] Classification: Class 1  ✓

[p562] 

[p563] Check 2: ULS Actions

[p564] BS EN 1990, Eq 6.10b (UK NA, ξ = 0.925): governs for this load ratio.

[p565] UDL:  w_Ed = 1.25 × 15 + 1.5 × 30 = 18.75 + 45 = 63.75 kN/m

[p566] Point: F_Ed = 1.25 × 40 + 1.5 × 50 = 50 + 75 = 125.0 kN

[p567] 

[p568] Maximum moment (midspan):

[p569] M_Ed = w_Ed L²/8 + F_Ed L/4

[p570]     = 63.75 × 6.5²/8 + 125.0 × 6.5/4

[p571]     = 63.75 × 5.281 + 203.1

[p572]     = 336.6 + 203.1 = 539.7 kNm

[p573] 

[p574] Maximum shear (support):

[p575] V_Ed = w_Ed × L/2 + F_Ed/2

[p576]     = 63.75 × 3.25 + 62.5 = 207.2 + 62.5 = 269.7 kN

[p577] 

[p578] Check 3: Bending Resistance (Clause 6.2.5)

[p579] Fully laterally restrained — no LTB check required.

[p580] M_pl,Rd = W_pl,y × f_y / γ_M0

[p581]        = 2360 × 10³ × 275 / 10⁶ = 649.0 kNm

[p582] 

[p583] Unity = M_Ed / M_pl,Rd = 539.7 / 649.0 = 0.832  ✓

[p584] 

[p585] Check 4: Shear Resistance (Clause 6.2.6)

[p586] A_v = A - 2bt_f + (t_w+2r)t_f

[p587]    = 11700 - 2(209.3)(15.6) + (10.1+25.4)(15.6)

[p588]    = 11700 - 6530 + 554 = 5724 mm²

[p589] 

[p590] V_pl,Rd = A_v × f_y/(√3 × γ_M0)

[p591]        = 5724 × 275/1732 = 909.0 kN

[p592] 

[p593] Unity = 269.7 / 909.0 = 0.297  ✓

[p594] V_Ed < 0.5V_pl,Rd → no shear-bending interaction

[p595] 

[p596] Check 5: Web Bearing at Support

[p597] BS EN 1993-1-5, Clause 6 — resistance to transverse forces. End support, unstiffened web, bearing length s_s = 50 mm, c = 0 mm.

[p598] h_w = h - 2t_f = 533.1 - 31.2 = 501.9 mm

[p599] 

[p600] Type c loading (end support):

[p601] k_F = 2 + 6(s_s+c)/h_w = 2 + 6(50)/501.9 = 2.597

[p602] 

[p603] F_cr = 0.9 × k_F × E × t_w³/h_w

[p604]     = 0.9 × 2.597 × 210000 × 10.1³/501.9

[p605]     = 0.9 × 2.597 × 210000 × 1030/501.9

[p606]     = 1,008,400 N = 1008 kN

[p607] 

[p608] m_1 = f_yf × b_f/(f_yw × t_w) = 275×209.3/(275×10.1) = 20.72

[p609] m_2 = 0.02(h_w/t_f)² = 0.02(501.9/15.6)² = 20.71

[p610] 

[p611] l_e = min(k_F Et_w²/(2f_yw h_w), s_s+c)

[p612]    = min(2.597×210000×102.0/(2×275×501.9), 50)

[p613]    = min(201, 50) = 50 mm

[p614] 

[p615] l_y = l_e + t_f√(m_1/2 + (l_e/t_f)² + m_2)

[p616]    = 50 + 15.6√(10.36 + 10.28 + 20.71)

[p617]    = 50 + 15.6 × √41.35 = 50 + 15.6 × 6.43 = 150.3 mm

[p618] 

[p619] λ̄_F = √(l_y × t_w × f_yw / F_cr)

[p620]    = √(150.3 × 10.1 × 275 / 1,008,400)

[p621]    = √(417,584 / 1,008,400) = √0.414 = 0.643

[p622] 

[p623] χ_F = 0.5/λ̄_F = 0.5/0.643 = 0.778 (≤ 1.0)

[p624] 

[p625] F_Rd = χ_F × l_y × t_w × f_yw / γ_M1

[p626]     = 0.778 × 150.3 × 10.1 × 275 / 10³ = 324.8 kN

[p627] 

[p628] Unity = V_Ed/F_Rd = 269.7/324.8 = 0.830  ✓

[p629] 

[p630] Check 6: SLS Deflection (Variable Actions Only)

[p631] q_1 = 30 kN/m (= 30 N/mm), Q_2 = 50 kN, L = 6500 mm

[p632] EI = 210000 × 55200×10⁴ = 1.159 × 10¹⁴ Nmm²

[p633] 

[p634] δ_UDL = 5q₁L⁴/(384EI)

[p635]      = 5×30×6500⁴/(384×1.159×10¹⁴)

[p636]      = 2.678×10¹⁷/(4.451×10¹⁶) = 6.02 mm

[p637] 

[p638] δ_point = Q₂L³/(48EI)

[p639]        = 50000×6500³/(48×1.159×10¹⁴)

[p640]        = 1.373×10¹⁶/(5.564×10¹⁵) = 2.47 mm

[p641] 

[p642] δ_total = 6.02 + 2.47 = 8.49 mm

[p643] δ_limit = L/360 = 6500/360 = 18.06 mm

[p644] 

[p645] Unity = 8.49/18.06 = 0.470  ✓

[p646] 

[p647] Summary

[p648] Check

[p649] Resistance

[p650] Applied

[p651] Unity

[p652] Classification

[p653] Class 1

[p654] -

[p655] -

[p656] Bending (midspan)

[p657] 649.0 kNm

[p658] 539.7 kNm

[p659] 0.832

[p660] Shear (support)

[p661] 909.0 kN

[p662] 269.7 kN

[p663] 0.297

[p664] Web bearing

[p665] 324.8 kN

[p666] 269.7 kN

[p667] 0.830

[p668] SLS deflection

[p669] 18.06 mm

[p670] 8.49 mm

[p671] 0.470

[p672] 

[p673] Conclusion

[p674] The 533 × 210 × 92 UKB beam is ADEQUATE.

[p675] Governing checks: midspan bending at 0.832 and web bearing at support at 0.830 — both near the same utilisation level. The beam is efficiently designed. SLS deflection under variable actions is 8.49 mm (L/766), well within the L/360 limit. The fully laterally restrained condition eliminates any LTB concern.