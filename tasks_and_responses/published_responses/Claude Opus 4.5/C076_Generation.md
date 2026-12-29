[p232] C076 — Back-to-Back CFS Lipped Channel Wall Stud in Compression

[p233] h=150.0, b=40.0, c=15.0, r=3.0, t=1.16 mm, fyb=350.0 MPa

[p234] Column height H = 3.0 m, pinned ends, no intermediate restraints

[p235] 1. ULS Compression Load

[p236] Dead load: qG = 1.5 × 0.6 = 0.9 kN/m

[p237] Imposed load: qQ = 3.0 × 0.6 = 1.8 kN/m

[p238] Floor reactions (SS beam, span = 6.0 m):

[p239] RG = qG × L/2 = 0.9 × 6.0/2 = 2.7 kN

[p240] RQ = qQ × L/2 = 1.8 × 6.0/2 = 5.4 kN

[p241] ULS floor load: NEd,floor = γG×RG + γQ×RQ = 1.35×2.7 + 1.5×5.4

[p242] = 3.65 + 8.10 = 11.74 kN

[p243] ULS load from upper level (already factored): Q = 7.0 kN

[p244] Total NEd = 11.74 + 7.0 = 18.74 kN

[p245] Design compression force: NEd = 18.74 kN

[p246] 2. Gross Cross-Section Properties (Built-up Section)

[p247] Single lipped channel:

[p248] Notional flat widths (mid-line model):

[p249] hp = h - 2r - 2t = 150.0 - 6.0 - 2.32 = 141.68 mm

[p250] bp = b - 2r - 2t = 40.0 - 6.0 - 2.32 = 31.68 mm

[p251] cp = c - r - t = 15.0 - 3.0 - 1.16 = 10.84 mm

[p252] Geometrical proportions (Table 5.1):

[p253] b/t = 34.5 ≤ 60 → OK ✓

[p254] h/t = 129.3 ≤ 500 → OK ✓

[p255] c/t = 12.9 ≤ 50 → OK ✓

[p256] c/b = 15.0/40.0 = 0.375 — 0.2 ≤ c/b ≤ 0.6 → OK ✓

[p257] r/t = 2.59 ≤ 5 → OK ✓

[p258] Single channel mid-line model (sharp corners):

[p259] h_m = 148.84, b_m = 39.42, c_m = 14.42

[p260] A_sharp = 297.56 mm²

[p261] ȳ = 74.42 mm (symmetric section → ȳ = h_m/2 = 74.42)

[p262] Iy,sharp = 976954 mm⁴

[p263] x̄ = 10.49 mm (from web mid-line)

[p264] Iz,sharp = 66639 mm⁴

[p265] Rounded corner corrections (4 × 90° corners, rm = 3.58):

[p266] δ = 0.02396

[p267] A_single = 290.43 mm²

[p268] Iy,single = 930139 mm⁴

[p269] Iz,single = 63445 mm⁴

[p270] Built-up section (2 × back-to-back channels):

[p271] A_gross = 2 × 290.43 = 580.87 mm²

[p272] Iy = 2 × 930139 = 1860278 mm⁴ (186.03 cm⁴)

[p273] Iz = 2 × 63445 = 126891 mm⁴ (12.69 cm⁴)

[p274] iy = √(Iy/A) = 56.59 mm

[p275] iz = √(Iz/A) = 14.78 mm

[p276] Gross section: A = 580.87 mm², Iy = 1860278 mm⁴, Iz = 126891 mm⁴

[p277] 3. Effective Cross-Section Properties for Compression

[p278] ε = √(235/350.0) = 0.8194

[p279] Flanges (internal elements, ψ = 1):

[p280] bp = 31.68 mm, kσ = 4.0

[p281] λ̄p = (31.68/1.16) / (28.4×0.8194×√4.0) = 27.31 / 46.542 = 0.5868

[p282] λ̄p ≤ 0.673 → ρ = 1.0

[p283] beff = 31.68 mm, be1 = be2 = 15.84 mm

[p284] Web (internal element, ψ = 1):

[p285] hp = 141.68 mm, kσ = 4.0

[p286] λ̄p = (141.68/1.16) / (28.4×0.8194×√4.0) = 122.14 / 46.542 = 2.6242

[p287] ρ = (λ̄p - 0.22) / λ̄p² = 0.3491

[p288] heff = 49.46 mm, he1 = he2 = 24.73 mm

[p289] Lips (outstand elements, ψ = 1):

[p290] cp = 10.84 mm, kσ = 0.43

[p291] λ̄p = (10.84/1.16) / (28.4×0.8194×√0.43) = 9.34 / 15.260 = 0.6124

[p292] λ̄p ≤ 0.748 → ρ = 1.0

[p293] ceff = 10.84 mm

[p294] Edge stiffener properties (§5.5.3.2):

[p295] be2 = 15.84 mm (half effective flange)

[p296] ceff = 10.84 mm (effective lip)

[p297] As = (15.84 + 10.84) × 1.16 = 30.95 mm²

[p298] z̄s = 2.20 mm (from flange mid-line)

[p299] Is = 344.50 mm⁴

[p300] Spring stiffness K:

[p301] δ_web = 4hp³(1-ν²)/(Et³) = 31.581574

[p302] δ_flange = 4bp³(1-ν²)/(Et³) = 0.353072

[p303] K = 1/(δ_web + δ_flange) = 0.0313 N/mm²

[p304] σcr,s = 2√(K×E×Is) / As = 2×√(0.0313×210000.0×344.50) / 30.95

[p305] = 97.3 MPa

[p306] λ̄d = √(fyb/σcr,s) = √(350.0/97.3) = 1.8969

[p307] λ̄d ≥ 1.38 → χd = 0.66/1.8969 = 0.3479

[p308] t_red = χd × t = 0.3479 × 1.16 = 0.4036 mm

[p309] Effective area of single channel:

[p310] Web (effective): heff × t = 49.46 × 1.16 = 57.38 mm²

[p311] Flanges (be1, full t): 2 × 15.84 × 1.16 = 36.75 mm²

[p312] Flanges (be2, t_red): 2 × 15.84 × 0.4036 = 12.79 mm²

[p313] Lips (ceff, t_red): 2 × 10.84 × 0.4036 = 8.75 mm²

[p314] Sharp-corner total: 115.66 mm²

[p315] Corner correction: -7.13 mm²

[p316] Aeff,single = 108.53 mm²

[p317] Built-up effective area: Aeff = 2 × 108.53 = 217.06 mm²

[p318] Effective area: Aeff = 217.06 mm²

[p319] 4. Cross-Section Resistance

[p320] Nc,Rd = Aeff × fyb / γM0 = 217.06 × 350.0 / 1.0 / 1000

[p321] = 75.97 kN

[p322] NEd / Nc,Rd = 18.74 / 75.97 = 0.247 (24.7%)

[p323] OK ✓

[p324] Cross-section compression: 24.7% OK ✓

[p325] 5. Member Buckling Resistance

[p326] Buckling lengths (pinned-pinned, no intermediate restraints):

[p327] Lcr,y = Lcr,z = H = 3000 mm

[p328] Slenderness:

[p329] λ1 = π√(E/fy) = π×√(210000.0/350.0) = 77.0

[p330] λy = Lcr,y / iy = 3000 / 56.59 = 53.01

[p331] λz = Lcr,z / iz = 3000 / 14.78 = 202.98

[p332] λ̄y = λy / λ1 = 53.01 / 77.0 = 0.6889

[p333] λ̄z = λz / λ1 = 202.98 / 77.0 = 2.6377

[p334] Buckling curves (cold-formed, §6.2.2 EC3-1-3 → curve b):

[p335] αy = αz = 0.34 (curve b)

[p336] Major axis (y-y) buckling:

[p337] Φy = 0.5[1 + 0.34×(0.6889-0.2) + 0.6889²] = 0.8204

[p338] χy = 1/[Φ + √(Φ²-λ̄²)] = 0.7900

[p339] Minor axis (z-z) buckling:

[p340] Φz = 0.5[1 + 0.34×(2.6377-0.2) + 2.6377²] = 4.3930

[p341] χz = 1/[Φ + √(Φ²-λ̄²)] = 0.1265

[p342] Governing: χ = min(0.7900, 0.1265) = 0.1265 (z-z (minor axis))

[p343] Torsion constant:

[p344] IT,single = (1/3) × (2bp+hp+2cp) × t³ = (1/3) × (226.72) × 1.16³ = 117.96 mm⁴

[p345] IT,total = 2 × 117.96 = 235.92 mm⁴

[p346] Warping constant (I-section approximation):

[p347] Iw ≈ Iz × h_m²/4 = 126891 × 148.84² / 4 = 702764415 mm⁶

[p348] Torsional buckling:

[p349] ip² = (Iy + Iz) / A = (1860278 + 126891) / 580.87 = 3421.04 mm²

[p350] ip = 58.49 mm

[p351] Ncr,T = (A/ip²) × [GIT + π²EIw/LT²]

[p352] = (580.87/3421.04) × [81000.0×235.92 + π²×210000.0×702764415/3000²]

[p353] = 0.1698 × [19109862 + 161840158]

[p354] = 30724.00 kN

[p355] Flexural buckling elastic critical forces:

[p356] Ncr,y = π²EIy/Lcr² = 428.40 kN

[p357] Ncr,z = π²EIz/Lcr² = 29.22 kN

[p358] Ncr,T = 30724.00 kN

[p359] Governing mode: flexural z-z (Ncr = 29.22 kN)

[p360] λ̄T = √(Aeff×fy/Ncr,T) = √(217.06×350.0/30723996) = 0.0497

[p361] ΦT = 0.4757

[p362] χT = 1.0000

[p363] Governing reduction factor:

[p364] χ = min(χy=0.7900, χz=0.1265, χT=1.0000) = 0.1265 (flexural z-z)

[p365] Member buckling resistance:

[p366] Nb,Rd = χ × Aeff × fyb / γM1 = 0.1265 × 217.06 × 350.0 / 1.0

[p367] = 9.61 kN

[p368] NEd / Nb,Rd = 18.74 / 9.61 = 1.951 (195.1%)

[p369] FAIL ✗

[p370] Member buckling: 195.1% FAIL

[p371] 6. Summary and Conclusion

[p372] Back-to-back lipped channel wall stud: 2× 150.0×40.0×15.0 channels, t=1.16 mm

[p373] Material: S350GD+Z, fyb = 350.0 MPa

[p374] Column height: H = 3.0 m, pinned ends, no intermediate restraints

[p375] Design compression: NEd = 18.74 kN

[p376] Gross section: A = 580.87 mm², Iy = 1860278 mm⁴, Iz = 126891 mm⁴

[p377] Effective area: Aeff = 217.06 mm²

[p378] Edge stiffener: χd = 0.3479, t_red = 0.4036 mm

[p379] Cross-section resistance: Nc,Rd = 75.97 kN → 24.7%

[p380] Buckling: χy = 0.7900, χz = 0.1265, χT = 1.0000

[p381] Governing: χ = 0.1265 (flexural z-z)

[p382] Member resistance: Nb,Rd = 9.61 kN → 195.1%

[p383] The wall stud is INADEQUATE.

[p384] References

[p385] BS EN 1993-1-3:2006, §5.1 — Notional flat widths

[p386] BS EN 1993-1-3:2006, §5.2, Table 5.1 — Geometrical proportions

[p387] BS EN 1993-1-3:2006, §5.5.2 — Effective widths

[p388] BS EN 1993-1-3:2006, §5.5.3.2 — Edge stiffener

[p389] BS EN 1993-1-3:2006, §6.2.2 — Buckling of members in compression

[p390] BS EN 1993-1-1:2005, §6.2.4 — Cross-section compression resistance

[p391] BS EN 1993-1-1:2005, §6.3.1 — Member buckling resistance

[p392] BS EN 1993-1-5:2006, Table 4.1 — Plate buckling coefficients

[p393] UK NA to BS EN 1993-1-3 — Partial factors and buckling curves

[p394] 