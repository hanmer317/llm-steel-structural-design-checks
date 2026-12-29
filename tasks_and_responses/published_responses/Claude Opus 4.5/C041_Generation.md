[p365] C041 — Welded Beam-to-Column: Local Resistance (Stiffened)

[p366] C041 -- Welded Beam-to-Column Connection: Local Resistance

[p367] 

[p368] 1. Section Data and Resistance Factors

[p369] 

[p370] Beam: 305×165×46 UKB

[p371]   h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm

[p372]   A = 5870.0 mm²

[p373] 

[p374] Column: 533×210×82 UKB

[p375]   h = 528.3 mm, b = 208.8 mm, tw = 9.6 mm, tf = 13.2 mm, r = 12.7 mm

[p376]   A = 10500.0 mm²

[p377]   dc = h - 2tf - 2r = 528.3 - 2×13.2 - 2×12.7 = 476.5 mm

[p378]   Avc = A - 2b×tf + (tw+2r)×tf = 10500.0 - 2×208.8×13.2 + (9.6+2×12.7)×13.2

[p379]       = 10500.0 - 5512.3 + 462.0 = 5449.7 mm²

[p380] 

[p381] Material: S275 (all components)

[p382]   All thicknesses ≤ 16 mm → fy = 275.0 MPa, fu = 430.0 MPa

[p383]   (EN 10025-2, Table 7)

[p384] 

[p385] Partial factors (UK NA):

[p386]   γM0 = 1.0, γM1 = 1.0, γM2 = 1.25

[p387] 

[p388] Design actions:

[p389]   MEd = 170.0 kNm, VEd = 57.0 kN

[p390] 

[p391]   Beam flange fillet weld: leg = 10.0 mm, throat a = 10.0/√2 = 7.07 mm

[p392] 

[p393] 

[p394] 2. Beam Flange Forces

[p395] 

[p396]   Lever arm z = hb - tfb = 306.6 - 11.8 = 294.8 mm

[p397] 

[p398]   Flange force from moment: Fc = Ft = MEd / z = 170.0×10³ / 294.8 = 576.66 kN

[p399] 

[p400]   Tension flange force:     Ft = 576.66 kN

[p401]   Compression flange force: Fc = 576.66 kN

[p402]   (Shear VEd = 57.0 kN transferred through beam web weld)

[p403] 

[p404] 

[p405] 3. Unstiffened Tension Zone

[p406] 

[p407] 3a. Column Web in Transverse Tension

[p408] (EN 1993-1-8, Cl 6.2.6.3, Table 6.3)

[p409] 

[p410]   beff,t,wc = tfb + 2×√2×a + 5×(tfc + rc)

[p411]            = 11.8 + 2×10.00 + 5×(13.2 + 12.7)

[p412]            = 11.8 + 20.00 + 129.5

[p413]            = 161.3 mm

[p414] 

[p415]   β = 1.0 (single-sided moment connection)

[p416]   ω = 1 / √(1 + 1.3×(beff,t,wc × twc / Avc)²)

[p417]     = 1 / √(1 + 1.3×(161.3 × 9.6 / 5449.7)²)

[p418]     = 1 / √(1 + 1.3×0.2841²)

[p419]     = 1 / √(1 + 0.1050)

[p420]     = 1 / √1.1050

[p421]     = 0.9513

[p422]   (EN 1993-1-8, Table 6.3)

[p423] 

[p424]   Ft,wc,Rd = ω × beff,t,wc × twc × fy / γM0

[p425]           = 0.9513 × 161.3 × 9.6 × 275.0 / 1.0 / 1000

[p426]           = 405.10 kN

[p427] 

[p428]   Ft = 576.66 kN, Ft,wc,Rd = 405.10 kN

[p429]   Utilisation = 142.3%

[p430]   Column web in transverse tension (unstiffened): INADEQUATE (142.3%)

[p431] 

[p432] 3b. Column Flange in Transverse Bending

[p433] (EN 1993-1-8, Cl 6.2.6.4 / T-stub model)

[p434] 

[p435]   m = (bc - twc)/2 - 0.8rc = (208.8 - 9.6)/2 - 0.8×12.7

[p436]     = 99.6 - 10.2 = 89.4 mm

[p437] 

[p438]   Mpl,Rd (per unit length) = 0.25 × tfc² × fy = 0.25 × 13.2² × 275.0

[p439]   = 11979.0 N·mm/mm

[p440] 

[p441]   Mode 1 (flange yield lines): FT,1,Rd = 4 × Mpl × leff / m

[p442]   = 4 × 11979.0 × 161.3 / 89.4 / 1000

[p443]   = 86.41 kN

[p444] 

[p445]   Ft = 576.66 kN

[p446]   Utilisation = 667.3%

[p447]   Column flange bending (unstiffened): INADEQUATE (667.3%)

[p448] 

[p449] 

[p450] 4. Unstiffened Compression Zone

[p451] 

[p452] 4a. Column Web in Transverse Compression

[p453] (EN 1993-1-8, Cl 6.2.6.2)

[p454] 

[p455]   beff,c,wc = tfb + 2×√2×a + 5×(tfc + rc)

[p456]            = 161.3 mm (same as tension)

[p457] 

[p458]   dwc = dc = 476.5 mm

[p459]   λ̄p = 0.932 × √(beff × dwc × fy / (E × twc²))

[p460]      = 0.932 × √(161.3 × 476.5 × 275.0 / (210000.0 × 9.6²))

[p461]      = 0.932 × √1.0921

[p462]      = 0.932 × 1.0450

[p463]      = 0.9740

[p464] 

[p465]   λ̄p = 0.9740 > 0.72

[p466]   ρ = (λ̄p - 0.2) / λ̄p² = (0.9740 - 0.2) / 0.9740² = 0.8159

[p467] 

[p468]   ω (compression) = 0.9513 (same formula as tension)

[p469] 

[p470]   kwc = 1.0 (no separately applied column axial compression, as given)

[p471] 

[p472]   Fc,wc,Rd = ω × kwc × ρ × beff,c,wc × twc × fy / γM1

[p473]           = 0.9513 × 1.0 × 0.8159 × 161.3 × 9.6 × 275.0 / 1.0 / 1000

[p474]           = 330.52 kN

[p475] 

[p476]   Fc = 576.66 kN, Fc,wc,Rd = 330.52 kN

[p477]   Utilisation = 174.5%

[p478]   Column web in transverse compression (unstiffened): INADEQUATE (174.5%)

[p479] 

[p480] 

[p481] 5. Column Web Panel Shear

[p482] (EN 1993-1-8, Cl 6.2.6.1)

[p483] 

[p484]   Vwp,Ed = beam flange force = 576.66 kN

[p485]   (Single-sided connection: full beam moment creates panel shear)

[p486] 

[p487]   Vwp,Rd = 0.9 × fy × Avc / (√3 × γM0)

[p488]         = 0.9 × 275.0 × 5449.7 / (√3 × 1.0) / 1000

[p489]         = 778.73 kN

[p490] 

[p491]   Utilisation = 576.66 / 778.73 = 74.1%

[p492]   Column web panel shear: ADEQUATE (74.1%)

[p493] 

[p494] 

[p495] 6. Fixed Tension Stiffeners

[p496] 

[p497] Tension stiffener specification:

[p498]   Pair of partial-depth stiffeners: 90 × 15 mm, 225 mm long

[p499]   Corner chamfers: 15.0 mm

[p500]   Material: S275 (ts = 15.0 mm ≤ 16 → fy = 275 MPa)

[p501] 

[p502]   Net width = 90.0 - 15.0 = 75 mm per stiffener

[p503] 

[p504]   ε = √(235/275.0) = 0.924

[p505]   c/t = 75/15 = 5.00

[p506]   Class 3 limit (outstand): 14ε = 14 × 0.924 = 12.94

[p507]   5.00 ≤ 12.94 → Stiffener outstand is Class 3 or better

[p508] 

[p509]   As = 2 × 75 × 15 = 2250 mm² (pair)

[p510] 

[p511]   Available outstand = (bc-twc)/2 - rc = (208.8-9.6)/2 - 12.7 = 86.9 mm

[p512]   Stiffener gross width = 90.0 mm ≤ 86.9 mm → Fits

[p513] 

[p514]   Fs,t,Rd = As × fy / γM0 = 2250 × 275.0 / 1.0 / 1000 = 618.75 kN

[p515] 

[p516]   Unstiffened tension resistance = min(405.10, 86.41) = 86.41 kN

[p517]   Excess to be carried by stiffeners = max(0, 576.66 - 86.41) = 490.25 kN

[p518] 

[p519]   Stiffener utilisation = 490.25 / 618.75 = 79.2%

[p520]   Tension stiffeners: ADEQUATE (79.2%)

[p521] 

[p522] 

[p523] 7. Fixed Compression Stiffeners

[p524] 

[p525] Compression stiffener specification:

[p526]   Pair of full-depth stiffeners: 80 × 10 mm

[p527]   Extend between column flanges

[p528]   Corner chamfers: 15.0 mm

[p529]   Material: S275 (ts = 10.0 mm ≤ 16 → fy = 275 MPa)

[p530] 

[p531]   Net width = 80.0 - 15.0 = 65 mm per stiffener

[p532] 

[p533]   c/t = 65/10 = 6.50

[p534]   Class 3 limit = 14ε = 12.94

[p535]   6.50 ≤ 12.94 → Class 3 or better

[p536] 

[p537]   Web strip = 15ε × twc = 15 × 0.924 × 9.6 = 133.1 mm (each side)

[p538] 

[p539]   Stiffener area = 2 × 65 × 10 = 1300 mm²

[p540]   Web strip area = 2 × 133.1 × 9.6 = 2555.8 mm²

[p541]   Total cruciform area = 1300 + 2555.8 = 3855.8 mm²

[p542] 

[p543]   I_web = 2 × 133.1 × 9.6³ / 12 = 19629 mm⁴

[p544]   I_stiff = ts × bs³/12 + ts × bs × (twc/2 + bs/2)²

[p545]          = 10.0 × 65³/12 + 10.0 × 65 × (9.6/2 + 65/2)²

[p546]          = 228854 + 904338

[p547]          = 1133193 mm⁴ (per stiffener)

[p548]   I_cruciform = 19629 + 2 × 1133193 = 2286014 mm⁴

[p549] 

[p550]   i = √(I/A) = √(2286014/3855.8) = 24.35 mm

[p551] 

[p552]   Lcr = clear between column flanges = hc - 2tfc = 528.3 - 2×13.2 = 501.9 mm

[p553] 

[p554]   λ₁ = π√(E/fy) = π√(210000.0/275.0) = 86.8

[p555]   λ̄ = Lcr / (i × λ₁) = 501.9 / (24.35 × 86.8) = 0.2374

[p556] 

[p557]   Buckling curve c (welded cruciform): α = 0.49

[p558]   Φ = 0.5 × (1 + α(λ̄ - 0.2) + λ̄²)

[p559]     = 0.5 × (1 + 0.49×(0.2374 - 0.2) + 0.2374²)

[p560]     = 0.5374

[p561]   χ = 1 / (Φ + √(Φ² - λ̄²)) = 1 / (0.5374 + √(0.5374² - 0.2374²))

[p562]     = 0.9810

[p563] 

[p564]   Nb,Rd = χ × A × fy / γM1 = 0.9810 × 3855.8 × 275.0 / 1.0 / 1000

[p565]         = 1040.16 kN

[p566] 

[p567]   Unstiffened compression resistance = 330.52 kN

[p568]   Excess to stiffeners = max(0, 576.66 - 330.52) = 246.14 kN

[p569] 

[p570]   Stiffener utilisation = 246.14 / 1040.16 = 23.7%

[p571]   Compression stiffeners: ADEQUATE (23.7%)

[p572] 

[p573] 

[p574] 8. Verification Conclusion and Scope

[p575] 

[p576] SUMMARY TABLE

[p577] Check                                                 Util.  Verdict

[p578] • -------------------------------------------------  --------  ----------

[p579] Column web transverse tension (unstiff.)             142.3%  INADEQUATE

[p580] Column flange bending (unstiffened)                  667.3%  INADEQUATE

[p581] Column web transverse compression (unstiff.)         174.5%  INADEQUATE

[p582] 

[p583] Unstiffened tension/compression zones exceed capacity → stiffeners required.

[p584] 

[p585] Column web panel shear                                74.1%  ADEQUATE

[p586] Tension stiffeners                                    79.2%  ADEQUATE

[p587] Compression stiffeners (buckling)                     23.7%  ADEQUATE

[p588] 

[p589] Governing stiffened check: Tension stiffeners at 79.2%

[p590] 

[p591]   OVERALL VERDICT: STIFFENED CONNECTION ADEQUATE

[p592]   Unstiffened zones confirm stiffeners are required; with the specified

[p593]   stiffeners, all component checks are satisfied.

[p594] 

[p595] Scope limitations:

[p596] • Beam flange and web welds to column: not verified here

[p597] • Overall column stability: not verified here

[p598] • Beam web shear panel weld: not verified here

[p599] • The assessment is limited to the local column-side component checks

[p600]     for the stated actions and stiffener arrangements.

[p601] 

[p602] REFERENCES

[p603] • EN 1993-1-1:2005 + UK NA: General rules, classification, buckling

[p604] • EN 1993-1-8:2005 + UK NA: Design of joints

[p605] • EN 1993-1-8 Cl 6.2.6.1: Column web panel shear

[p606] • EN 1993-1-8 Cl 6.2.6.2: Column web in transverse compression

[p607] • EN 1993-1-8 Cl 6.2.6.3: Column web in transverse tension

[p608] • EN 1993-1-8 Table 6.3: Effective widths for welded connections

[p609] • EN 1993-1-1 Table 5.2: Outstand classification limits

[p610] • EN 1993-1-1 Table 6.2: Buckling curve selection

[p611] • EN 10025-2: Material properties

[p612] • SCI P363: Section properties (Blue Book)

[p613] 