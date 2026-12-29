[p395] C078 — Portal Frame Column — Back-to-Back CFS Channels, Combined N + M

[p396] Combined compression + uniaxial bending

[p397] h=350.0, b=96.0, c=32.0, r=3.0, t=2.96 mm, fyb=350.0 MPa

[p398] NEd = 44.82 kN (compression), My,Ed = 68.95 kNm

[p399] 1. ULS Frame Loading

[p400] Dead load on roof: 0.2 kN/m²

[p401] qG = 0.2 × 4.0 = 0.8 kN/m

[p402] Snow load: 1.0 kN/m²

[p403] qs = 1.0 × 4.0 = 4.0 kN/m

[p404] ULS distributed load on rafter:

[p405] wEd = γG×qG + γQ×qs = 1.35×0.8 + 1.5×4.0

[p406] = 1.08 + 6.00 = 7.08 kN/m

[p407] Design actions at governing column section (from static analysis):

[p408] NEd  = 44.82 kN (compression)

[p409] My,Ed = 68.95 kNm

[p410] ULS: NEd = 44.82 kN, My,Ed = 68.95 kNm

[p411] 2. Gross Cross-Section Properties

[p412] Single lipped channel:

[p413] Notional flat widths:

[p414] hp = h - 2r - 2t = 350.0 - 6.0 - 5.92 = 338.08 mm

[p415] bp = b - 2r - 2t = 96.0 - 6.0 - 5.92 = 84.08 mm

[p416] cp = c - r - t = 32.0 - 3.0 - 2.96 = 26.04 mm

[p417] Geometrical proportions (Table 5.1):

[p418] b/t = 32.4 ≤ 60 → OK ✓

[p419] h/t = 118.2 ≤ 500 → OK ✓

[p420] c/t = 10.8 ≤ 50 → OK ✓

[p421] c/b = 32.0/96.0 = 0.333 — 0.2 ≤ c/b ≤ 0.6 → OK ✓

[p422] Mid-line model: h_m=347.04, b_m=94.52, c_m=30.52

[p423] A_sharp = 1767.48 mm²

[p424] ȳ = 173.52 mm (= h_m/2 = 173.52 by symmetry)

[p425] x̄ = 24.62 mm (from web mid-line)

[p426] Iy,sharp = 31697368 mm⁴

[p427] Iz,sharp = 2209738 mm⁴

[p428] Rounded corner corrections (rm = 4.48):

[p429] δ = 0.01288

[p430] A_single = 1744.71 mm²

[p431] Iy,single = 30880799 mm⁴

[p432] Iz,single = 2152812 mm⁴

[p433] Wel,y,single = Iy/(h_m/2) = 177967 mm³

[p434] Built-up section (2 × back-to-back channels):

[p435] A_gross = 3489.42 mm²

[p436] Iy = 61761598 mm⁴ (6176.2 cm⁴)

[p437] Iz = 4305625 mm⁴ (430.6 cm⁴)

[p438] iy = 133.04 mm, iz = 35.13 mm

[p439] Wel,y = 355934 mm³ (355.9 cm³)

[p440] Gross: A=3489.4mm², Iy=61761598mm⁴, Iz=4305625mm⁴, Wel,y=355934mm³

[p441] 3. Effective Cross-Section Properties

[p442] ε = √(235/350.0) = 0.8194

[p443] 3a. Effective properties for uniform compression

[p444] Flanges: λ̄p = 0.6103, ρ = 1.0000, beff = 84.08

[p445] Web: λ̄p = 2.4540, ρ = 0.3710, heff = 125.41

[p446] Lips: λ̄p = 0.5765, ρ = 1.0000, ceff = 26.04

[p447] Edge stiffener (compression):

[p448] As = 201.52, Is = 12514.90 mm⁴

[p449] K = 0.0381 N/mm²

[p450] σcr,s = 99.4 MPa

[p451] λ̄d = 1.8769, χd = 0.3516

[p452] t_red = 1.0409 mm

[p453] Aeff,single (compression) = 739.06 mm²

[p454] Aeff (built-up) = 1478.13 mm²

[p455] 3b. Effective properties for major-axis bending

[p456] Compression flange: λ̄p = 0.6103, ρ = 1.0000

[p457] beff = 84.08, be1 = be2 = 42.04 mm

[p458] Web in bending (ψ = -1, kσ = 23.9):

[p459] λ̄p = 1.0039, ρ = 0.8869

[p460] heff = 299.85 mm

[p461] he1 = 0.4×heff = 119.94 mm (comp. side)

[p462] he2 = 0.6×heff = 179.91 mm (tension side)

[p463] Compression lip: ceff = 26.04 mm (same as compression case)

[p464] Edge stiffener: χd = 0.3516 (same as compression case)

[p465] t_red = 1.0409 mm

[p466] he1 + he2 = 299.85 ≥ hp/2 = 169.04

[p467] → Web is fully effective under bending

[p468] Neutral axis shift (from gross centroid): ey = -14.468 mm

[p469] (Negative = shift toward tension side)

[p470] Iy,eff (built-up, bending) = 47661227 mm⁴

[p471] y_comp = 187.99 mm, y_tens = 159.05 mm

[p472] Weff,comp = 253533 mm³

[p473] Weff,tens = 299659 mm³

[p474] Weff,min = 253533 mm³

[p475] Effective: Aeff = 1478.1 mm², Weff,y = 253533 mm³

[p476] 4. Cross-Section Resistance

[p477] Nc,Rd = Aeff × fyb / γM0 = 1478.13 × 350.0 / 1.0 / 1000 = 517.34 kN

[p478] Mc,y,Rd = Weff,min × fyb / γM0 = 253533 × 350.0 / 1.0 / 10⁶ = 88.74 kNm

[p479] Cross-section interaction (linear interaction, §6.2.9.1 EC3-1-1):

[p480] NEd/Nc,Rd + My,Ed/Mc,y,Rd ≤ 1.0

[p481] 44.82/517.34 + 68.95/88.74

[p482] = 0.0866 + 0.7770 = 0.8637

[p483] OK ✓

[p484] Cross-section: 86.4% OK ✓

[p485] 5. Member Buckling Resistance

[p486] 5a. Flexural buckling reduction factors

[p487] λ1 = π√(E/fy) = 77.0

[p488] y-y axis: λy = 4000/133.04 = 30.07

[p489] λ̄y = 0.3907

[p490] Φy = 0.6087, χy = 0.9297

[p491] z-z axis: λz = 4000/35.13 = 113.87

[p492] λ̄z = 1.4798

[p493] Φz = 1.8124, χz = 0.3498

[p494] Nb,Rd,y = 481.00 kN

[p495] Nb,Rd,z = 180.96 kN

[p496] Nb,Rd = min = 180.96 kN

[p497] 5b. Lateral-torsional buckling

[p498] IT = 2 × (1/3)×ΣLi×t³ = 9653.11 mm⁴

[p499] Iw ≈ Iz×h_m²/4 = 129638880079 mm⁶

[p500] Mcr (SS beam, UDL, C1 = 1.132):

[p501] π²EIz/L² = 557744 N

[p502] Iw/Iz = 30109.19 mm²

[p503] L²GIT/(π²EIz) = 1401.90 mm²

[p504] Mcr = C1 × (π²EIz/L²) × √(Iw/Iz + L²GIT/(π²EIz))

[p505] = 112.08 kNm

[p506] λ̄LT = √(Weff×fy/Mcr) = √(253533×350.0/112076198)

[p507] = 0.8898

[p508] Buckling curve b: α_LT = 0.34

[p509] Φ_LT = 1.0131

[p510] χ_LT = 0.6677

[p511] Mb,Rd = χLT × Weff × fy / γM1 = 0.6677 × 253533 × 350.0 / 1.0

[p512] = 59.25 kNm

[p513] 5c. Combined N + My interaction (§6.3.3 EC3-1-1)

[p514] NRk = Aeff × fy = 517.34 kN

[p515] My,Rk = Weff × fy = 88.74 kNm

[p516] Equivalent moment factor:

[p517] Column: moment varies from 68.95 kNm (eave) to 0 (pinned base)

[p518] ψ = 0 → Cmy = 0.6 + 0.4×0 = 0.6

[p519] kyy (Table B.1, not susceptible to torsional deformation):

[p520] kyy = Cmy×(1 + (λ̄y-0.2)×NEd/(χy×NRk/γM1))

[p521] = 0.6×(1 + (0.3907-0.2)×44.82/(0.9297×517.34/1.0))

[p522] = 0.6107

[p523] ≤ Cmy×(1 + 0.8×NEd/(χy×NRk/γM1))

[p524] = 0.6×(1 + 0.8×44.82/(0.9297×517.34/1.0))

[p525] = 0.6447

[p526] kyy = 0.6107

[p527] kzy (Table B.2, not susceptible):

[p528] nz = NEd/(χz×NRk/γM1) = 44.82/(0.3498×517.34/1.0) = 0.2477

[p529] kzy = 1 - 0.05λ̄z/(CmLT-0.25) × nz = 0.9476

[p530] ≥ 1 - 0.05/(CmLT-0.25) × nz = 0.9646

[p531] kzy = 0.9646

[p532] Eq. (6.61): NEd/(χy×NRk/γM1) + kyy×My,Ed/(χLT×My,Rk/γM1)

[p533] = 44.82/(0.9297×517.34/1.0) + 0.6107×68.95/(0.6677×88.74/1.0)

[p534] = 0.0932 + 0.7106

[p535] = 0.8038 ≤ 1.0 → OK ✓

[p536] Eq. (6.62): NEd/(χz×NRk/γM1) + kzy×My,Ed/(χLT×My,Rk/γM1)

[p537] = 44.82/(0.3498×517.34/1.0) + 0.9646×68.95/(0.6677×88.74/1.0)

[p538] = 0.2477 + 1.1225

[p539] = 1.3702 > 1.0 → FAIL ✗

[p540] Governing: Eq. (6.62) = 1.3702 (137.0%)

[p541] FAIL ✗

[p542] Member buckling interaction: 137.0% FAIL

[p543] 6. Summary and Conclusion

[p544] Back-to-back lipped channel portal frame column

[p545] Section: 2 × 350.0×96.0×32.0 channels, t = 2.96 mm

[p546] Material: S350GD+Z, fyb = 350.0 MPa

[p547] Column height: 4.0 m

[p548] Design actions: NEd = 44.82 kN, My,Ed = 68.95 kNm

[p549] Gross: A = 3489.4 mm², Iy = 61761598 mm⁴, Wel,y = 355934 mm³

[p550] Effective: Aeff = 1478.1 mm², Weff,y = 253533 mm³

[p551] Edge stiffener: χd = 0.3516

[p552] Cross-section: Nc,Rd = 517.34 kN, Mc,y,Rd = 88.74 kNm

[p553] N+M interaction: 86.4%

[p554] Buckling: χy = 0.9297, χz = 0.3498, χLT = 0.6677

[p555] Nb,Rd = 180.96 kN, Mb,Rd = 59.25 kNm

[p556] Eq. (6.61): 80.4%, Eq. (6.62): 137.0%

[p557] Governing: Eq. (6.62) = 137.0%

[p558] The column is INADEQUATE.

[p559] References

[p560] BS EN 1993-1-3:2006, §5.1-5.5 — Effective section properties

[p561] BS EN 1993-1-3:2006, §6.1.9 — Cross-section resistance (N+M)

[p562] BS EN 1993-1-3:2006, §6.2 — Buckling resistance

[p563] BS EN 1993-1-1:2005, §6.2.9 — Bending and axial force interaction

[p564] BS EN 1993-1-1:2005, §6.3.1 — Flexural buckling

[p565] BS EN 1993-1-1:2005, §6.3.2 — Lateral-torsional buckling

[p566] BS EN 1993-1-1:2005, §6.3.3, Eqs. (6.61)-(6.62) — N+M interaction

[p567] BS EN 1993-1-1:2005, Annex B — Interaction factors (Method 2)

[p568] BS EN 1993-1-5:2006, Table 4.1 — Plate buckling coefficients

[p569] UK NA to BS EN 1993-1-3 — Partial factors and buckling curves

[p570] SCI P360 / NCCI SN003 — Elastic critical moment Mcr

[p571] 