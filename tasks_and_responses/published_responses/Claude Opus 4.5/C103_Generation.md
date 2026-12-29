[p370] C103 — Fatigue of Welded Hollow Section Joint — RHS 50×50×4, Grade 1.4301

[p371] 1. Fatigue Detail — Joint Geometry and Detail Category

[p372] 1a. Joint Geometry

[p373] Chord: RHS 50 × 50 × 4 mm, Grade 1.4301 stainless steel

[p374] Braces: RHS 30 × 30 × 2 mm (two inclined braces)

[p375] Gap between brace toes: g = 11 mm

[p376] Material: 1.4301 austenitic stainless steel, fy = 220 N/mm², fu = 520 N/mm²

[p377] Chord width b₀ = 50 mm, chord thickness t₀ = 4.0 mm

[p378] Brace width b₁ = 30 mm, brace thickness t₁ = 2.0 mm

[p379] Gap g = 11 mm

[p380] β = b₁/b₀ = 30/50 = 0.60

[p381] γ = b₀/(2t₀) = 50/(2×4.0) = 6.25

[p382] 1b. Fatigue Detail Category

[p383] Joint type: K-gap joint with RHS chord and RHS braces

[p384] (Ref: EN 1993-1-9:2005, Table 8.7 — Hollow sections T and K joints)

[p385] For welded K-gap joints between RHS sections:

[p386] Chord face — Detail category ΔσC = 45 MPa

[p387] (Table 8.7, for RHS K-gap joints, chord side)

[p388] Validity checks for Table 8.7:

[p389] 0.4 ≤ β = 0.60 ≤ 1.0 — OK

[p390] γ = 6.25 — within typical range for RHS joints

[p391] t₀ = 4.0 mm ≥ 2.5 mm — OK

[p392] 1c. S-N Curve Parameters

[p393] (Ref: EN 1993-1-9:2005, Table 7.1 and Clause 7.1)

[p394] Detail category: ΔσC = 45.0 MPa at NC = 2×10⁶ cycles

[p395] Constant amplitude fatigue limit:

[p396] ΔσD = ΔσC × (NC/ND)^(1/3) = 45.0 × (2/5)^(1/3)

[p397] = 45.0 × 0.7368 = 33.16 MPa

[p398] at ND = 5×10⁶ cycles

[p399] Cut-off limit:

[p400] ΔσL = ΔσD × (ND/NL)^(1/5) = 33.16 × (5/100)^(1/5)

[p401] = 33.16 × 0.5493 = 18.21 MPa

[p402] at NL = 10⁸ cycles

[p403] S-N curve slopes:

[p404] m = 3 for Δσ > ΔσD (high-cycle region)

[p405] m = 5 for ΔσD ≥ Δσ > ΔσL (variable-amplitude extension)

[p406] No damage for Δσ ≤ ΔσL

[p407] 2. Secondary Bending Effect

[p408] (Ref: EN 1993-1-9:2005, Table 4.1 — Secondary bending effects in joints)

[p409] For lattice girder joints with K-gap type and chord member:

[p410] k₁ = 1.5 (secondary bending magnification factor)

[p411] (Table 4.1: K-gap, chord member)

[p412] Nominal fatigue stress spectrum (chord):

[p413] Δσ₁ = 100 N/mm² for n₁ = 10000 cycles (10×10³)

[p414] Δσ₂ = 70 N/mm² for n₂ = 100000 cycles (100×10³)

[p415] Δσ₃ = 40 N/mm² for n₃ = 1000000 cycles (1000×10³)

[p416] Modified (magnified) stress ranges including secondary bending:

[p417] Δσ₁,mod = k₁ × Δσ₁ = 1.5 × 100 = 150.0 N/mm²

[p418] Δσ₂,mod = k₁ × Δσ₂ = 1.5 × 70 = 105.0 N/mm²

[p419] Δσ₃,mod = k₁ × Δσ₃ = 1.5 × 40 = 60.0 N/mm²

[p420] 3. Fatigue Action and Resistance Factors

[p421] (Ref: EN 1993-1-9:2005, Table 3.1)

[p422] Assessment approach: Damage-tolerant

[p423] Consequence of failure: Low consequence

[p424] From EN 1993-1-9:2005 Table 3.1:

[p425] For damage-tolerant assessment with low consequence of failure:

[p426] γFf = 1.0 (partial factor for fatigue actions)

[p427] γMf = 1.0 (partial factor for fatigue resistance)

[p428] γFf = 1.0, γMf = 1.0

[p429] 4. Variable-Amplitude Cumulative Damage Assessment

[p430] (Ref: EN 1993-1-9:2005, Clause 8 and Annex A, Eq. A.1)

[p431] 4a. Factored Stress Ranges

[p432] Factored stress ranges (γFf × Δσᵢ,mod):

[p433] Δσ_E,1 = γFf × Δσ_1,mod = 1.0 × 150.0 = 150.0 N/mm²

[p434] Δσ_E,2 = γFf × Δσ_2,mod = 1.0 × 105.0 = 105.0 N/mm²

[p435] Δσ_E,3 = γFf × Δσ_3,mod = 1.0 × 60.0 = 60.0 N/mm²

[p436] Constant amplitude fatigue limit: ΔσD = 33.16 MPa

[p437] Cut-off limit: ΔσL = 18.21 MPa

[p438] 4b. S-N Curve Branch and Allowable Cycles

[p439] For variable-amplitude loading, all stress ranges above ΔσL contribute to damage.

[p440] (Ref: EN 1993-1-9:2005, Clause 8(1), Annex A)

[p441] Design S-N curve (ΔσC/γMf = 45.0/1.0 = 45.0 MPa):

[p442] ΔσC,d = 45.00 MPa at NC = 2×10⁶

[p443] ΔσD,d = 33.16 MPa at ND = 5×10⁶

[p444] ΔσL,d = 18.21 MPa at NL = 10⁸

[p445] Range 1: Δσ_E,1 = 150.0 MPa

[p446] 150.0 MPa > ΔσD,d = 33.16 MPa → m = 3 (above ΔσD)

[p447] N1 = NC × (ΔσC,d/Δσ_E,1)³ = 2×10⁶ × (45.00/150.0)³

[p448] = 2×10⁶ × 0.300000³

[p449] = 2×10⁶ × 0.027000

[p450] = 54000 cycles (54.00×10³)

[p451] Range 2: Δσ_E,2 = 105.0 MPa

[p452] 105.0 MPa > ΔσD,d = 33.16 MPa → m = 3 (above ΔσD)

[p453] N2 = NC × (ΔσC,d/Δσ_E,2)³ = 2×10⁶ × (45.00/105.0)³

[p454] = 2×10⁶ × 0.428571³

[p455] = 2×10⁶ × 0.078717

[p456] = 157434 cycles (157.43×10³)

[p457] Range 3: Δσ_E,3 = 60.0 MPa

[p458] 60.0 MPa > ΔσD,d = 33.16 MPa → m = 3 (above ΔσD)

[p459] N3 = NC × (ΔσC,d/Δσ_E,3)³ = 2×10⁶ × (45.00/60.0)³

[p460] = 2×10⁶ × 0.750000³

[p461] = 2×10⁶ × 0.421875

[p462] = 843750 cycles (843.75×10³)

[p463] 4c. Palmgren-Miner Cumulative Damage

[p464] (Ref: EN 1993-1-9:2005, Annex A, Eq. A.1)

[p465] Palmgren-Miner damage accumulation rule:

[p466] Dd = Σ(ni / Ni) ≤ 1.0

[p467] D1 = n1/N1 = 10000/54000 = 0.1852

[p468] D2 = n2/N2 = 100000/157434 = 0.6352

[p469] D3 = n3/N3 = 1000000/843750 = 1.1852

[p470] Dd = D1 + D2 + D3 = 0.1852 + 0.6352 + 1.1852 = 2.0056

[p471] Dd = 2.006 > 1.0

[p472] Cumulative damage Dd = 2.006 — INADEQUATE

[p473] Summary Table

[p474] Check                               Value           Limit        Status

[p475] Detail category ΔσC                 45 MPa          --           K-gap RHS

[p476] Secondary bending k₁                1.5             --           Table 4.1

[p477] γFf (damage-tolerant, low)          1.0             --           Table 3.1

[p478] γMf (damage-tolerant, low)          1.0             --           Table 3.1

[p479] Damage D1 (Δσ=150 MPa)              0.1852          --           m=3 branch

[p480] Damage D2 (Δσ=105 MPa)              0.6352          --           m=3 branch

[p481] Damage D3 (Δσ=60 MPa)               1.1852          --           m=3 branch

[p482] Cumulative damage Dd                2.006           ≤ 1.0        INADEQUATE

[p483] References

[p484] EN 1993-1-9:2005 Table 8.7 — Detail categories for hollow section joints

[p485] EN 1993-1-9:2005 Table 4.1 — Secondary bending correction factors

[p486] EN 1993-1-9:2005 Table 3.1 — Partial factors for fatigue (γFf, γMf)

[p487] EN 1993-1-9:2005 Table 7.1 — Fatigue strength curves for direct stress ranges

[p488] EN 1993-1-9:2005 Clause 7.1 — S-N curve parameters (ΔσC, ΔσD, ΔσL, NC, ND, NL)

[p489] EN 1993-1-9:2005 Annex A, Eq. A.1 — Palmgren-Miner cumulative damage rule

[p490] Design Manual for Structural Stainless Steel, 3rd Edition — applicability of EN 1993-1-9 to stainless steel

[p491] 