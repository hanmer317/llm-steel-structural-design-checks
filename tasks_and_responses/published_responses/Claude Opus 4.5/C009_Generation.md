[p303] C009 — Beam Under Eccentric Loading — 254×254×89 UKC, Bending + Torsion

[p304] Span = 4 m, Eccentric load on bottom flange at midspan

[p305] 1. Actions and Flange Force Model

[p306] ULS loads:

[p307] wEd = 1.35×0.9 = 1.215 kN/m (self-weight)

[p308] FEd = 1.5×60.0 = 90.00 kN (variable, at midspan)

[p309] Eccentricity: e = 75 mm from web centreline

[p310] SLS loads:

[p311] w_sls = 0.9 kN/m, F_sls = 60.0 kN

[p312] Torque at midspan:

[p313] T = FEd × e = 90.00 × 75 = 6750 kN·mm = 6.75 kN·m

[p314] Simplified flange force model:

[p315] hs = h - tf = 260.3 - 17.3 = 243.0 mm

[p316] Lateral flange force: Ff = FEd × e / hs = 90.00×75/243.0

[p317] = 27.78 kN (on each flange)

[p318] Flange bending moment (SS beam, point load at midspan):

[p319] Mf = Ff × L / 4 = 27.78 × 4 / 4 = 27.78 kNm

[p320] SLS flange force: Ff,sls = 60.0×75.0/243.0 = 18.52 kN

[p321] SLS flange moment: Mf,sls = 18.52×4/4 = 18.52 kNm

[p322] 2. Design Effects and Properties

[p323] Major axis bending:

[p324] R = wEd×L/2 + FEd/2 = 1.215×4/2 + 90.00/2 = 47.43 kN

[p325] My,Ed = wEd×L²/8 + FEd×L/4 = 1.215×4²/8 + 90.00×4/4

[p326] = 2.43 + 90.00 = 92.43 kNm

[p327] VEd = 47.43 kN

[p328] Minor axis moment from torsion (flange model):

[p329] Mz,Ed = Mf = 27.78 kNm

[p330] Section properties:

[p331] 254×254×89 UKC, fy = 265 MPa (tf = 17.3 > 16 mm)

[p332] ε = √(235/265.0) = 0.9417

[p333] Wpl,y = 1224 cm³, Wpl,z = 575.1 cm³

[p334] IT = 102.0 cm⁴, Iw = 318000×10⁶ mm⁶

[p335] Buckling length: Lcr = L = 4000 mm (k = 1.0)

[p336] 3. Serviceability Twist

[p337] Flange second moment of area:

[p338] If = tf×b³/12 = 17.3×256.3³/12 = 24272286 mm⁴ = 2427 cm⁴

[p339] Flange lateral deflection at midspan:

[p340] δf = Ff,sls×L³/(48×E×If) = 18519×4000³/(48×210000.0×24272286)

[p341] = 4.844 mm

[p342] Rotation:

[p343] φ = 2×δf/hs = 2×4.844/243.0 = 0.039869 rad

[p344] = 2.284°

[p345] Suggested limit (SCI P385): 2.0°

[p346] φ = 2.284° > 2.0° → EXCEEDS limit

[p347] SLS twist: 2.284° vs 2.0° limit FAIL

[p348] 4. Classification and Cross-Sectional Resistance

[p349] Classification (Table 5.2, bending):

[p350] Flanges: cf/tf = 110.3/17.3 = 6.38, 9ε = 8.48

[p351] → Flanges: Class 1

[p352] Web: cw/tw = 200.2/10.3 = 19.44, 72ε = 67.80

[p353] → Web: Class 1

[p354] Overall: Class 1

[p355] Shear buckling: hw/tw = 225.7/10.3 = 21.9, 72ε = 67.8

[p356] 21.9 ≤ 67.8 → No shear buckling check required

[p357] Shear (§6.2.6):

[p358] Av = 3109.6 mm²

[p359] Vpl,Rd = 475.77 kN

[p360] VEd/Vpl,Rd = 47.43/475.77 = 0.100 → OK ✓

[p361] Major axis bending (§6.2.5):

[p362] Mc,y,Rd = Wpl,y × fy / γM0 = 1224×10³×265.0/1.0/10⁶ = 324.36 kNm

[p363] My,Ed/Mc,y,Rd = 92.43/324.36 = 0.285

[p364] Minor axis bending (§6.2.5):

[p365] Mc,z,Rd = Wpl,z × fy / γM0 = 575.1×10³×265.0/1.0/10⁶ = 152.40 kNm

[p366] Mz,Ed/Mc,z,Rd = 27.78/152.40 = 0.182

[p367] 5. Lateral Torsional Buckling

[p368] Unrestrained length: Lcr = 4000 mm

[p369] C1 = 1.132 (conservative, SS beam with midspan load)

[p370] Mcr = C1 × (π²EIz/Lcr²) × √(Iw/Iz + Lcr²GIT/(π²EIz))

[p371] = 1.132 × 6.29×10⁶ × √(6547.25 + 13131.61)

[p372] = 999.11 kNm

[p373] λ̄LT = √(Wply×fy/Mcr) = 0.5698

[p374] h/b = 260.3/256.3 = 1.016 ≤ 2 → curve a (Table 6.5)

[p375] αLT = 0.21, λ̄LT,0 = 0.4, β = 0.75

[p376] ΦLT = 0.6396

[p377] χLT = 0.9556

[p378] Mb,Rd = 0.9556×1224×10³×265.0/1.0/10⁶ = 309.96 kNm

[p379] My,Ed/Mb,Rd = 92.43/309.96 = 29.8%

[p380] OK ✓

[p381] 6. Combined Bending and Torsion (§6.3.3 interaction)

[p382] 6a. Cross-sectional interaction (§6.2.9, simplified)

[p383] My,Ed/Mc,y,Rd + Mz,Ed/Mc,z,Rd = 0.2850 + 0.1823

[p384] = 0.4672 (≤ 1.0 → OK ✓)

[p385] 6b. Member buckling interaction (§6.3.3, Eqs. 6.61/6.62)

[p386] NEd = 0 → axial terms vanish

[p387] Interaction factors (Annex B, Method 2):

[p388] Cmy = 0.9

[p389] CmLT = 0.6

[p390] kyy = Cmy = 0.9

[p391] kzy ≈ 1.0 (NEd = 0)

[p392] Eq.(6.61): kyy×My,Ed/(χLT×Mc,y,Rd) + kzy×Mz,Ed/Mc,z,Rd

[p393] = 0.9×92.43/(0.9556×324.36) + 1.0×27.78/152.40

[p394] = 0.2684 + 0.1823

[p395] = 0.4506 (≤ 1.0 → OK ✓)

[p396] Eq.(6.62): kyz×My,Ed/(χLT×Mc,y,Rd) + kzz×Mz,Ed/Mc,z,Rd

[p397] = 0.54×92.43/(0.9556×324.36) + 0.9×27.78/152.40

[p398] = 0.1610 + 0.1640

[p399] = 0.3251 (≤ 1.0 → OK ✓)

[p400] Governing: Eq.(6.61) = 0.4506 (45.1%)

[p401] Combined bending + torsion: 45.1% OK ✓

[p402] 7. Summary and Conclusion

[p403] 254×254×89 UKC in S275 steel, span 4 m

[p404] Eccentric load on bottom flange: FEd = 90.00 kN, e = 75 mm

[p405] My,Ed = 92.43 kNm, Mz,Ed = 27.78 kNm (from torsion)

[p406] Classification: Class 1

[p407] Summary Table

[p408] Check                                     Value       Limit      Util    Status

[p409] SLS twist                                2.284°        2.0°    114.2%      FAIL

[p410] Bending My (§6.2.5)                    92.4 kNm   324.4 kNm     28.5%      OK ✓

[p411] Shear (§6.2.6)                          47.4 kN    475.8 kN     10.0%      OK ✓

[p412] LTB (§6.3.2.3)                         92.4 kNm   310.0 kNm     29.8%      OK ✓

[p413] Cross-section biaxial                     0.467       1.000     46.7%      OK ✓

[p414] Combined Eq.(6.61)                        0.451       1.000     45.1%      OK ✓

[p415] Governing: SLS twist at 114.2%

[p416] The 254×254×89 UKC is INADEQUATE.

[p417] References

[p418] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Classification

[p419] BS EN 1993-1-1:2005+A1:2014, §6.2.5 — Bending resistance

[p420] BS EN 1993-1-1:2005+A1:2014, §6.2.6 — Shear resistance

[p421] BS EN 1993-1-1:2005+A1:2014, §6.2.9 — Biaxial bending

[p422] BS EN 1993-1-1:2005+A1:2014, §6.3.2.3 — LTB (general case)

[p423] BS EN 1993-1-1:2005+A1:2014, §6.3.3, Eqs.(6.61)-(6.62) — Interaction

[p424] BS EN 1993-1-1:2005+A1:2014, Annex B — Interaction factors (Method 2)

[p425] UK NA to BS EN 1993-1-1 — λLT,0 = 0.4, β = 0.75, Table 6.5

[p426] SCI P385 — Simplified method for combined bending and torsion

[p427] SCI P363 — Steel section properties

[p428] 