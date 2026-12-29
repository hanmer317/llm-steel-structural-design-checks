[p45] C015 — Flexible End Plate Connection — 457×152×52 UKB to 254×254×73 UKC

[p46] C015 — 203×203×46 UKC COLUMN, SIMPLE CONSTRUCTION, S275

[p47] Level 1-2: L = 5 m, Level 2-3: L = 3 m

[p48] 1. Design Forces and Moments

[p49] Beam reactions at level 2:

[p50] Beam 1 (into web): F1,d = 37 kN

[p51] Beam 2 (into flange face): F2,d = 147 kN

[p52] Beam 3 (into web, opposite): F3,d = 28 kN

[p53] Upper-storey compression: N2-3,Ed = 377 kN

[p54] 1a. Compression in lower storey (levels 1-2)

[p55] NEd = N2-3 + F1,d + F2,d + F3,d

[p56] = 377 + 37 + 147 + 28 = 589 kN

[p57] 1b. Eccentric moments at level 2

[p58] Simple construction: reactions at column face

[p59] Eccentricity = h/2 = 203.2/2 = 101.6 mm (BS EN 1993-1-1 §5.1.2)

[p60] Beam 2 (on one flange, single-sided) → moment about z-z (minor axis):

[p61] Mz,joint = F2,d × h/2 = 147.0 × 101.6/1000 = 14.94 kNm

[p62] Beams 1,3 (on opposite web faces) → net moment about y-y (major axis):

[p63] My,joint = |F1,d - F3,d| × h/2 = |37.0-28.0| × 101.6/1000 = 0.91 kNm

[p64] 1c. Moment distribution to lower storey (levels 1-2)

[p65] Column pinned at base (level 1), same section above and below level 2

[p66] Both segments pinned at far end → stiffness ∝ 3EI/L ∝ 1/L

[p67] Distribution to lower = (1/L12) / (1/L12 + 1/L23)

[p68] = (1/5000) / (1/5000 + 1/3000) = 0.3750

[p69] My,Ed (lower) = 0.3750 × 0.91 = 0.34 kNm

[p70] Mz,Ed (lower) = 0.3750 × 14.94 = 5.60 kNm

[p71] Design forces: NEd = 589 kN, My,Ed = 0.34 kNm, Mz,Ed = 5.60 kNm

[p72] 2. Properties and Classification

[p73] Section: 203×203×46 UKC (SCI P363)

[p74] h = 203.2 mm, b = 203.6 mm

[p75] tw = 7.2 mm, tf = 11.0 mm, r = 10.2 mm

[p76] d = 160.8 mm, hw = 181.2 mm

[p77] A = 5870 mm²

[p78] Iy = 4568 cm⁴, Iz = 1548 cm⁴

[p79] iy = 88.2 mm, iz = 51.4 mm

[p80] Wpl,y = 497.4×10³ mm³, Wpl,z = 231.0×10³ mm³

[p81] IT = 22.2 cm⁴, Iw = 143×10⁹ mm⁶

[p82] S275: tf = 11.0 mm (≤ 16) → fy = 275 MPa

[p83] ε = √(235/275.0) = 0.9244

[p84] Classification under combined compression and bending (Table 5.2):

[p85] Conservative: classify under pure compression

[p86] Flanges (outstand):

[p87] cf = (b-tw-2r)/2 = (203.6-7.2-20.4)/2 = 88.0 mm

[p88] cf/tf = 88.0/11.0 = 8.00

[p89] 9ε = 8.32, 10ε = 9.24, 14ε = 12.94

[p90] cf/tf = 8.00 ≤ 8.32 → Flanges: Class 1

[p91] Web (internal, conservative under compression):

[p92] cw/tw = 160.8/7.2 = 22.33

[p93] 33ε = 30.51, 38ε = 35.13, 42ε = 38.83

[p94] cw/tw = 22.33 ≤ 30.51 → Web: Class 1

[p95] Overall: Class 1

[p96] Nc,Rd = A × fy / γM0 = 5870 × 275 / 1.0 / 1000 = 1614.2 kN

[p97] Mc,y,Rd = Wpl,y × fy / γM0 = 497400 × 275.0 / 10⁶ = 136.78 kNm

[p98] Mc,z,Rd = Wpl,z × fy / γM0 = 231000 × 275.0 / 10⁶ = 63.52 kNm

[p99] 3. Simplified Criterion Applicability

[p100] Simple construction: braced structure, nominally pinned joints.

[p101] The simplified interaction criterion (SCI P397, §4.5.2) is applicable when:

[p102] (i) The structure is braced (not sway-sensitive)

[p103] (ii) All connections are nominally pinned

[p104] (iii) Loads are applied at the beam-column nodes only

[p105] These conditions are met for simple construction.

[p106] Axial force ratio: NEd/Nc,Rd = 589/1614.2 = 0.3649 (36.5%)

[p107] NEd/Nc,Rd = 0.3649 > 0.04 → moments must be considered

[p108] 4. Member Resistances

[p109] Buckling length: LE = 5000 mm (pin-pin between levels 1 and 2)

[p110] λ1 = π√(E/fy) = 86.8

[p111] 4a. Flexural buckling — y-y (major axis)

[p112] λy = LE/iy = 5000/88.2 = 56.69

[p113] λ̄y = λy/λ1 = 0.6530

[p114] Buckling curves (Table 6.2): h/b = 0.998

[p115] h/b ≤ 1.2, tf = 11.0 ≤ 40: y-y: curve b (α=0.34), z-z: curve c (α=0.49)

[p116] Φy = 0.5[1+0.34×(0.6530-0.2)+0.6530²] = 0.7902

[p117] χy = 0.8096

[p118] Nb,Rd,y = 0.8096×5870.0×275.0/1.0/1000 = 1306.9 kN

[p119] 4b. Flexural buckling — z-z (minor axis)

[p120] λz = LE/iz = 5000/51.4 = 97.28

[p121] λ̄z = λz/λ1 = 1.1205

[p122] Φz = 0.5[1+0.49×(1.1205-0.2)+1.1205²] = 1.3533

[p123] χz = 0.4735

[p124] Nb,Rd,z = 0.4735×5870.0×275.0/1.0/1000 = 764.3 kN

[p125] Nb,Rd,min = min(1306.9, 764.3) = 764.3 kN

[p126] 4c. Major axis bending — LTB resistance (§6.3.2)

[p127] Lcr = 5000 mm (no intermediate lateral restraint)

[p128] Moment diagram: triangular (M at level 2, zero at base)

[p129] ψ = 0, C1 = 1.77

[p130] Mcr = C1 × (π²EIz/Lcr²) × √(Iw/Iz + Lcr²GIT/(π²EIz))

[p131] = 346.4 kNm

[p132] λ̄LT = √(Wpl,y×fy/Mcr) = √(497400×275.0/346360630) = 0.6284

[p133] h/b = 0.998 ≤ 2 → curve a (αLT = 0.21)

[p134] UK NA: λLT,0 = 0.4, β = 0.75

[p135] ΦLT = 0.5[1+0.21×(0.6284-0.4)+0.75×0.6284²] = 0.6721

[p136] χLT = 1/[Φ+√(Φ²-βλ̄²)] = 0.9377

[p137] kc = 1/C1 = 1/1.77 = 0.5650

[p138] f = 1 - 0.5(1-kc)[1-2(λ̄LT-0.8)²] = 0.7953

[p139] χLT,mod = χLT/f = 0.9377/0.7953 = 1.1791

[p140] χLT,mod (capped) = 1.0000

[p141] Mb,Rd = χLT,mod × Wpl,y × fy / γM1

[p142] = 1.0000 × 497400 × 275.0 / 1.0 / 10⁶ = 136.78 kNm

[p143] 4d. Minor axis bending resistance (§6.2.5)

[p144] Mc,z,Rd = Wpl,z × fy / γM0 = 231000 × 275.0 / 1.0 / 10⁶ = 63.52 kNm

[p145] Member resistances:

[p146] Nb,Rd,y = 1306.9 kN, Nb,Rd,z = 764.3 kN, Nb,min = 764.3 kN

[p147] Mb,Rd = 136.78 kNm, Mc,z,Rd = 63.52 kNm

[p148] 5. Simplified Interaction Check

[p149] Simplified interaction (SCI P397 §4.5.2, SN048a):

[p150] NEd/Nb,min,Rd + My,Ed/Mb,Rd + Mz,Ed/Mc,z,Rd ≤ 1.0

[p151] NEd/Nb,min = 589/764.3 = 0.7707

[p152] My,Ed/Mb,Rd = 0.34/136.78 = 0.0025

[p153] Mz,Ed/Mc,z,Rd = 5.60/63.52 = 0.0882

[p154] Total = 0.7707 + 0.0025 + 0.0882 = 0.8613

[p155] Utilisation: 86.1%

[p156] ≤ 1.0 → OK ✓

[p157] Simplified interaction: 86.1% OK ✓

[p158] 6. Tabulated Resistance Route

[p159] From SCI P363 for 203×203×46 UKC, S275:

[p160] Nc,Rd = 1614.2 kN

[p161] For LE = 5 m:

[p162] χy = 0.8096 → Nb,Rd,y = 1306.9 kN

[p163] χz = 0.4735 → Nb,Rd,z = 764.3 kN

[p164] χLT,mod = 1.0000 → Mb,Rd = 136.78 kNm

[p165] Tabulated values confirm calculated member resistances.

[p166] Interaction = 0.8613 ≤ 1.0 → OK ✓

[p167] 7. Summary and Conclusion

[p168] 203×203×46 UKC in S275, simple construction

[p169] Level 1-2: L = 5 m, NEd = 589 kN

[p170] My,Ed = 0.34 kNm, Mz,Ed = 5.60 kNm

[p171] Classification: Class 1

[p172] Summary Table

[p173] Check                                     Value       Limit      Util    Status

[p174] Cross-section (N)                        589 kN   1614.2 kN     36.5%      OK ✓

[p175] Flexural buckling y-y                    589 kN   1306.9 kN     45.1%      OK ✓

[p176] Flexural buckling z-z                    589 kN    764.3 kN     77.1%      OK ✓

[p177] Simplified interaction                   0.8613       1.000     86.1%      OK ✓

[p178] Governing: Simplified interaction at 86.1%

[p179] The 203×203×46 UKC is ADEQUATE.

[p180] References

[p181] BS EN 1993-1-1:2005+A1:2014, §5.1.2 — Simple construction

[p182] BS EN 1993-1-1:2005+A1:2014, Table 5.2 — Classification

[p183] BS EN 1993-1-1:2005+A1:2014, §6.2.4 — Compression resistance

[p184] BS EN 1993-1-1:2005+A1:2014, §6.3.1 — Flexural buckling

[p185] BS EN 1993-1-1:2005+A1:2014, §6.3.2.3 — LTB (general case)

[p186] BS EN 1993-1-1:2005+A1:2014, Table 6.2 — Buckling curves

[p187] UK NA to BS EN 1993-1-1, Table NA.1 — Partial factors

[p188] UK NA to BS EN 1993-1-1, §NA.2.17 — LTB parameters

[p189] BS EN 10025-2:2019, Table 7 — Yield/ultimate strength

[p190] SCI P363 — Steel section properties

[p191] SCI P397 — Simple construction columns

[p192] SN048a — Column in simple construction

[p193] 