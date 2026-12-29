[p340] Task 4 — C022: Fin Plate Tying Check

[p341] 406×178×74 UKB to 305×305×137 UKC, S275, M20 Gr 8.8, fin plate 100×10 mm

[p342] Tying force F_Ed = 175 kN (horizontal, along beam axis)

[p343] 

[p344] 1. Verification Route

[p345] Design basis: SCI P358 + BS EN 1993-1-8

[p346] Tying checks: 1) Bolt shear; 2) Bearing on fin plate; 3) Bearing on beam web; 4) Net section of fin plate; 5) Block tearing of beam web; 6) Weld resistance

[p347] 

[p348] 2. Numerical Calculations

[p349] Connection Data

[p350] Item

[p351] Value

[p352] Beam web t_w

[p353] 9.5 mm

[p354] Fin plate

[p355] 100 × 10 mm, S275

[p356] Bolts

[p357] M20, Gr 8.8 (f_ub = 800 MPa, A_s = 245 mm²)

[p358] d₀ (hole)

[p359] 22 mm

[p360] No. bolts

[p361] 4 in single vertical line

[p362] Spacing

[p363] p₁ = 70 mm, e₁ = 40 mm (top/bottom)

[p364] Horizontal

[p365] 50 mm each side of bolt line

[p366] Weld

[p367] 8 mm fillet (a = 5.6 mm)

[p368] f_u (S275)

[p369] 410 MPa

[p370] 

[p371] Fin plate length = 40 + 3×70 + 40 = 290 mm

[p372] 

[p373] Check 1: Bolt Shear

[p374] F_v,Rd = 0.6 × 800 × 245 / 1.25 = 94.1 kN per bolt

[p375] Total = 4 × 94.1 = 376.3 kN

[p376] 175/376.3 = 0.465 ≤ 1.0  ✓

[p377] 

[p378] Check 2: Bearing on Fin Plate

[p379] e₂ = 50 mm (in tying direction)

[p380] α_b = min(50/(3×22), 800/410, 1.0) = 0.758

[p381] k₁ = 2.5

[p382] F_b,Rd = 2.5 × 0.758 × 410 × 20 × 10 / 1.25 = 124.7 kN/bolt

[p383] Total = 4 × 124.7 = 498.9 kN → 175/498.9 = 0.351  ✓

[p384] 

[p385] Check 3: Bearing on Beam Web

[p386] e₁ = 40 mm (beam end to bolt, tying direction)

[p387] α_b = min(40/(3×22), 1.0) = 0.606

[p388] F_b,Rd = 2.5 × 0.606 × 410 × 20 × 9.5 / 1.25 = 94.5 kN/bolt

[p389] Total = 4 × 94.5 = 377.9 kN → 175/377.9 = 0.463  ✓

[p390] 

[p391] Check 4: Net Section of Fin Plate

[p392] A_net = (290 − 4×22) × 10 = 2020 mm²

[p393] N_u,Rd = 0.9 × 2020 × 410 / 1.25 = 595.5 kN

[p394] 175/595.5 = 0.294  ✓

[p395] 

[p396] Check 5: Block Tearing — Beam Web

[p397] A_nv = [3×70 − 3×22] × 9.5 = 144 × 9.5 = 1368 mm²

[p398] A_nt = (40 − 11) × 9.5 = 275.5 mm²

[p399] V_eff,1 = 410×275.5/1.25 + 0.577×275×1368 = 90.4 + 217.1 = 307.5 kN

[p400] V_eff,2 = 0.5×410×275.5/1.25 + 0.577×410×1368/1.25 = 45.2 + 258.8 = 304.0 kN

[p401] V_eff,Rd = min(307.5, 304.0) = 304.0 kN → 175/304.0 = 0.576  ✓

[p402] 

[p403] Check 6: Weld

[p404] f_vw,d = 410/(√3 × 0.85 × 1.25) = 222.7 N/mm²

[p405] F_w,Rd = 2 × 222.7 × 5.6 × 290 = 723.3 kN → 175/723.3 = 0.242  ✓

[p406] 

[p407] 3. Conclusions

[p408] Check

[p409] Resistance (kN)

[p410] Utilisation

[p411] Status

[p412] Bolt shear

[p413] 376.3

[p414] 0.47

[p415] PASS

[p416] Bearing fin plate

[p417] 498.9

[p418] 0.35

[p419] PASS

[p420] Bearing beam web

[p421] 377.9

[p422] 0.46

[p423] PASS

[p424] Net section

[p425] 595.5

[p426] 0.29

[p427] PASS

[p428] Block tearing

[p429] 304.0

[p430] 0.58

[p431] PASS (governs)

[p432] Weld

[p433] 723.3

[p434] 0.24

[p435] PASS

[p436] All tying checks satisfied. Governing: beam web block tearing (58%). Connection is ADEQUATE.

[p437] 