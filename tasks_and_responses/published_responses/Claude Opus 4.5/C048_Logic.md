[p264] Task 38 — C048: RHS Beam — Laterally Restrained

[p265] 

[p266] Verification Route

[p267] Verify a 250 × 150 × 16 RHS beam (S355, hot finished) spanning 5 m, fully restrained laterally. UDL + mid-span point load. BS EN 1993-1-1:2005. Checks: cross-section classification, bending, shear, combined bending + shear, web bearing (transverse force), and SLS deflection (L/360 under variable actions only).

[p268] 

[p269] Design Data

[p270] Parameter

[p271] Value

[p272] Section

[p273] 250 × 150 × 16 RHS (hot finished)

[p274] Steel grade

[p275] S355

[p276] Span

[p277] 5000 mm

[p278] g_1 (perm. UDL)

[p279] 3 kN/m

[p280] G_2 (perm. point)

[p281] 40 kN at mid-span

[p282] q_1 (var. UDL)

[p283] 3 kN/m

[p284] Q_2 (var. point)

[p285] 50 kN at mid-span

[p286] Bearing length

[p287] 75 mm (supports and mid-span)

[p288] End plates

[p289] Sealing plates welded to ends

[p290] 

[p291] Section Properties — 250 × 150 × 16 RHS

[p292] A = 11500 mm² (approx from tables)

[p293] I_y = 8990 × 10⁴ mm⁴

[p294] W_el,y = 719 × 10³ mm³

[p295] W_pl,y = 883 × 10³ mm³

[p296] h = 250 mm, b = 150 mm, t = 16 mm

[p297] r_o ≈ t = 16 mm (external corner radius, hot finished)

[p298] A_v (shear area) = 2ht/(b+h) × A ≈ 2×250/(400) × 11500

[p299] = 14375 mm² — or use A_v = A×h/(b+h) formula

[p300] 

[p301] f_y = 355 N/mm² (t ≤ 16 mm)

[p302] 

[p303] Step 1: ULS Load Combination (Eq. 6.10)

[p304] γ_G = 1.35, γ_Q = 1.50

[p305] 

[p306] UDL: w_Ed = 1.35 × 3 + 1.50 × 3 = 4.05 + 4.50 = 8.55 kN/m

[p307] Point: F_Ed = 1.35 × 40 + 1.50 × 50 = 54 + 75 = 129 kN

[p308] 

[p309] Step 2: Bending Moment and Shear

[p310] M_Ed = w_Ed × L²/8 + F_Ed × L/4

[p311]      = 8.55 × 5²/8 + 129 × 5/4

[p312]      = 8.55 × 3.125 + 161.25

[p313]      = 26.72 + 161.25 = 187.97 kNm

[p314] 

[p315] V_Ed = w_Ed × L/2 + F_Ed/2

[p316]      = 8.55 × 2.5 + 64.5 = 21.38 + 64.5 = 85.9 kN

[p317] 

[p318] Step 3: Cross-Section Classification

[p319] ε = √(235/355) = 0.814

[p320] 

[p321] Web (in bending): c_w/t = (250 - 2×16 - 2×16)/16

[p322] = (250 - 64)/16 = 186/16 = 11.6

[p323] Class 1: 72ε = 58.6; 11.6 < 58.6 → Class 1  ✓

[p324] 

[p325] Flange (in compression): c_f/t = (150 - 2×16 - 2×16)/16

[p326] = (150 - 64)/16 = 86/16 = 5.4

[p327] Class 1: 33ε = 26.9; 5.4 < 26.9 → Class 1  ✓

[p328] 

[p329] Overall: Class 1 — plastic analysis permitted.

[p330] 

[p331] Step 4: Bending Resistance

[p332] M_c,Rd = W_pl,y × f_y / γ_M0

[p333]       = 883 × 10³ × 355/(10⁶) = 313.5 kNm

[p334] 

[p335] Unity = 187.97/313.5 = 0.600  ✓

[p336] 

[p337] Step 5: Shear Resistance

[p338] A_v = A × h/(b+h) = 11500 × 250/400 = 7188 mm²

[p339] (SHS/RHS shear area per Clause 6.2.6)

[p340] 

[p341] V_pl,Rd = A_v × (f_y/√3)/γ_M0

[p342]        = 7188 × (355/1.732)/10³ = 7188 × 205.0/10³

[p343]        = 1473.5 kN

[p344] 

[p345] Unity = 85.9/1473.5 = 0.058  ✓ (low shear)

[p346] 

[p347] V_Ed < 0.5 × V_pl,Rd → no reduction in bending resistance.

[p348] 

[p349] Step 6: Web Bearing (Transverse Force — BS EN 1993-1-5)

[p350] At end supports with 75 mm bearing length:

[p351] For RHS with sealing plates (end plate), web bearing is

[p352] typically non-critical due to the two webs sharing load.

[p353] Each web carries V/2 = 85.9/2 = 43.0 kN

[p354] 

[p355] Crushing of web (simplified):

[p356] F_Rd = 2 × (s_s + t_f) × t_w × f_y / γ_M1

[p357] s_s = 75 mm (bearing), but for RHS: both webs together:

[p358] F_w,Rd ≈ 2 × t × (s_s + h) × f_y/γ_M1 (conservative)

[p359] = 2 × 16 × (75 + 250) × 355/10³ = 3692 kN >> 85.9 kN  ✓

[p360] 

[p361] Step 7: SLS Deflection Check

[p362] Variable actions only (permanent load during construction before finishes):

[p363] q_1 = 3 kN/m, Q_2 = 50 kN (characteristic variable only)

[p364] 

[p365] δ_UDL = 5 × q × L⁴/(384 × E × I)

[p366] = 5 × 3 × 5000⁴/(384 × 210000 × 8990 × 10⁴)

[p367] = 5 × 3 × 6.25×10¹⁴/(384 × 210000 × 8.99×10⁷)

[p368] = 9.375×10¹⁵/(7.244×10¹⁵) = 1.29 mm

[p369] 

[p370] δ_point = F × L³/(48 × E × I)

[p371] = 50 × 10³ × 5000³/(48 × 210000 × 8990 × 10⁴)

[p372] = 50000 × 1.25×10¹¹/(48 × 210000 × 8.99×10⁷)

[p373] = 6.25×10¹⁵/(9.065×10¹⁴ × 10) = 6.25×10¹⁵/9.065×10¹⁵

[p374] = 0.689 mm ... let me recalculate properly:

[p375] 

[p376] δ_point = 50×10³ × 5000³ / (48 × 210000 × 8.99×10⁷)

[p377] = 50000 × 1.25×10¹¹ / (48 × 1.889×10¹³)

[p378] = 6.25×10¹⁵ / 9.065×10¹⁴ = 6.89 mm

[p379] 

[p380] δ_total = 1.29 + 6.89 = 8.18 mm

[p381] 

[p382] Limit: L/360 = 5000/360 = 13.9 mm

[p383] Unity = 8.18/13.9 = 0.589  ✓

[p384] 

[p385] Summary

[p386] Check

[p387] Resistance

[p388] Applied

[p389] Unity

[p390] Classification

[p391] Class 1

[p392] -

[p393] OK

[p394] Bending

[p395] 313.5 kNm

[p396] 188.0 kNm

[p397] 0.600

[p398] Shear

[p399] 1473.5 kN

[p400] 85.9 kN

[p401] 0.058

[p402] Web bearing

[p403] >> demand

[p404] 85.9 kN

[p405] OK

[p406] Deflection (SLS)

[p407] 13.9 mm

[p408] 8.18 mm

[p409] 0.589

[p410] 

[p411] Conclusion

[p412] The 250 × 150 × 16 RHS beam is ADEQUATE.

[p413] Bending governs at 0.600 utilisation. Shear is very low (0.058) and does not interact with bending. SLS deflection under variable actions is 8.18 mm vs 13.9 mm limit (0.589). The section is Class 1, so plastic bending resistance applies. Web bearing is non-critical for the RHS configuration with two webs sharing the load.

[p414] 