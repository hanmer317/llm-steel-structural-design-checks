[p373] Task 53 — C087: IPE 400 Beam — LTB (Two Bracing Cases)

[p374] 

[p375] Verification Route

[p376] LTB check for IPE 400 (S355) 6 m beam. End moments: 93.7 kNm (left, hogging) and 111.4 kNm (right, hogging), max sagging 114.3 kNm at mid-span. Case (a): braced at ends only; Case (b): braced at ends + mid-span. EN 1993-1-1 Clause 6.3.2.

[p377] 

[p378] Section Properties — IPE 400

[p379] h = 400 mm, b = 180 mm, t_w = 8.6 mm, t_f = 13.5 mm, r = 21 mm

[p380] A = 8450 mm²

[p381] I_y = 23130 × 10⁴ mm⁴, I_z = 1318 × 10⁴ mm⁴

[p382] W_pl,y = 1307 × 10³ mm³, W_el,y = 1156 × 10³ mm³

[p383] I_t = 51.1 × 10⁴ mm⁴, I_w = 0.490 × 10¹² mm⁶

[p384] i_z = 39.5 mm

[p385] f_y = 355 N/mm² (t_f = 13.5 ≤ 16 mm)

[p386] 

[p387] Step 1: Section Resistance

[p388] M_c,Rd = W_pl,y × f_y/γ_M0 = 1307×10³×355/10⁶ = 464.0 kNm

[p389] 

[p390] Case (a): Braced at Ends Only (L_cr = 6 m)

[p391] Elastic critical moment:

[p392] Load at top flange (destabilising) — standard case.

[p393] Moment diagram: hogging at both ends, sagging at mid-span.

[p394] End moments M_A = -93.7, M_B = -111.4 kNm (hogging)

[p395] Max sagging M_max = 114.3 kNm

[p396] 

[p397] For the C_1 factor, use the general formula:

[p398] ψ = M_A/M_B (same sign, both hogging at beam ends):

[p399] Both ends hogging with mid-span sagging: complex moment diagram.

[p400] 

[p401] Using the three-quarter-point method (NCCI SN003):

[p402] M₁ = M at L/4, M₂ = M_max, M₃ = M at 3L/4

[p403] 

[p404] Linear interpolation of the moment diagram:

[p405] Left: -93.7 (hogging), mid: +114.3 (sagging), right: -111.4

[p406] At L/4: -93.7 + (93.7+114.3)/2 = -93.7 + 104.0 = +10.3 kNm

[p407] At 3L/4: +114.3 - (114.3+111.4)/2 = 114.3-112.9 = +1.4 kNm

[p408] 

[p409] Actually with continuous linear variation (propped beam BMD):

[p410] M₁ ≈ 10.3, M₂ = 114.3, M₃ ≈ 1.4 kNm

[p411] 

[p412] C_1 = 1/√(A_factor) where A_factor accounts for moment shape.

[p413] Conservative: C_1 = 1.0

[p414] 

[p415] M_cr = C₁ × π²EI_z/(kL)² × √(I_w/I_z+(kL)²GI_t/(π²EI_z))

[p416] 

[p417] π²EI_z/(kL)² = 9.87×210000×1318×10⁴/6000²

[p418] = 9.87×2.768×10¹²/3.6×10⁷ = 7.585×10⁵ N

[p419] 

[p420] I_w/I_z = 0.490×10¹²/(1318×10⁴) = 37,178 mm²

[p421] 

[p422] (kL)²GI_t/(π²EI_z) = 3.6×10⁷×80769×51.1×10⁴/(2.732×10¹³)

[p423] = 3.6×10⁷×4.127×10¹⁰/2.732×10¹³ = 1.486×10¹⁸/2.732×10¹³

[p424] = 54,393 mm²

[p425] 

[p426] √(37178+54393) = √91571 = 302.6 mm

[p427] 

[p428] M_cr(a) = 1.0 × 7.585×10⁵ × 302.6 / 10⁶ = 229.5 kNm

[p429] 

[p430] LTB check (Case a):

[p431] λ̄_LT = √(W_pl×f_y/M_cr) = √(464.0/229.5) = √2.022 = 1.422

[p432] 

[p433] Rolled section, h/b = 400/180 = 2.22 > 2: curve 'b'

[p434] α_LT = 0.34 (EN recommended), λ̄_LT,0 = 0.4, β = 0.75

[p435] 

[p436] Φ_LT = 0.5[1+0.34(1.422-0.4)+0.75×1.422²]

[p437] = 0.5[1+0.347+1.517] = 1.432

[p438] 

[p439] χ_LT = 1/(1.432+√(1.432²-0.75×1.422²))

[p440] = 1/(1.432+√(2.051-1.517)) = 1/(1.432+√0.534)

[p441] = 1/(1.432+0.731) = 0.462

[p442] 

[p443] M_b,Rd(a) = 0.462 × 464.0 = 214.4 kNm

[p444] 

[p445] Unity = 114.3/214.4 = 0.533  ✓

[p446] 

[p447] Case (b): Braced at Ends + Mid-Span (L_cr = 3 m)

[p448] Two segments, each 3 m:

[p449] Left segment: M = -93.7 to +114.3 kNm (hogging to sagging)

[p450] Right segment: M = +114.3 to -111.4 kNm (sagging to hogging)

[p451] 

[p452] Right segment governs (higher end moment).

[p453] ψ = -111.4/+114.3 = -0.975 (end moment ratio, opposite signs)

[p454] C_1 ≈ 2.55 for ψ = -1 (anti-symmetric), but with load at

[p455] restrained sections → use standard end-moment C_1.

[p456] For ψ = -0.975: C_1 = 2.50 (approximately)

[p457] 

[p458] M_cr(b) per segment (L_cr = 3 m):

[p459] π²EI_z/(kL)² = 9.87×2.768×10¹²/9×10⁶ = 3.034×10⁶ N

[p460] 

[p461] (kL)²GI_t/(π²EI_z) = 9×10⁶×4.127×10¹⁰/2.732×10¹³

[p462] = 3.714×10¹⁷/2.732×10¹³ = 13,594 mm²

[p463] 

[p464] √(37178+13594) = √50772 = 225.3 mm

[p465] 

[p466] M_cr(b) = 2.50 × 3.034×10⁶ × 225.3/10⁶ = 1709 kNm

[p467] 

[p468] λ̄_LT = √(464.0/1709) = √0.271 = 0.521

[p469] 

[p470] Φ_LT = 0.5[1+0.34(0.521-0.4)+0.75×0.521²]

[p471] = 0.5[1+0.041+0.204] = 0.622

[p472] 

[p473] χ_LT = 1/(0.622+√(0.622²-0.75×0.521²))

[p474] = 1/(0.622+√(0.387-0.204))

[p475] = 1/(0.622+√0.183) = 1/(0.622+0.428) = 0.952

[p476] 

[p477] M_b,Rd(b) = 0.952 × 464.0 = 441.7 kNm

[p478] Unity = 114.3/441.7 = 0.259  ✓

[p479] 

[p480] Summary

[p481] Case

[p482] L_cr (m)

[p483] M_cr (kNm)

[p484] lambda_LT

[p485] chi_LT

[p486] M_b,Rd (kNm)

[p487] Unity

[p488] (a) Ends only

[p489] 6.0

[p490] 229.5

[p491] 1.422

[p492] 0.462

[p493] 214.4

[p494] 0.533

[p495] (b) Ends+mid

[p496] 3.0

[p497] 1709

[p498] 0.521

[p499] 0.952

[p500] 441.7

[p501] 0.259

[p502] 

[p503] Conclusion

[p504] IPE 400 is ADEQUATE for both bracing cases.

[p505] Case (a) with 6 m unbraced length: chi_LT = 0.462 gives M_b,Rd = 214.4 kNm (unity = 0.533). Case (b) with mid-span bracing halving L_cr to 3 m: chi_LT = 0.952 gives M_b,Rd = 441.7 kNm (unity = 0.259). Mid-span bracing dramatically improves LTB resistance, almost doubling it. The high C_1 = 2.50 in case (b) from the anti-symmetric moment diagram further raises M_cr.

[p506] 