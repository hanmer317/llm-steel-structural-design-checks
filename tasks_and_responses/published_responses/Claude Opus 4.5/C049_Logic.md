[p415] Task 39 — C049: RHS Beam — LTB Check (Unrestrained)

[p416] 

[p417] Verification Route

[p418] Check lateral torsional buckling (LTB) of a 250 × 150 × 16 RHS beam (S355) spanning 5 m without lateral restraint (except at supports). Same loading as C048. BS EN 1993-1-1:2005, Clause 6.3.2. Only LTB assessment required.

[p419] 

[p420] Design Data

[p421] Parameter

[p422] Value

[p423] Section

[p424] 250 × 150 × 16 RHS (hot finished)

[p425] Steel grade

[p426] S355

[p427] Span

[p428] 5000 mm

[p429] End conditions

[p430] k = k_w = 1.0

[p431] Loading

[p432] UDL + mid-span point (as C048)

[p433] M_Ed

[p434] 188.0 kNm (from C048)

[p435] M_c,Rd

[p436] 313.5 kNm (from C048)

[p437] 

[p438] Section Properties for LTB

[p439] 250 × 150 × 16 RHS (hot finished):

[p440] I_y = 8990 × 10⁴ mm⁴ (major axis, about which bending occurs)

[p441] I_z = 4340 × 10⁴ mm⁴ (minor axis)

[p442] I_t = 9870 × 10⁴ mm⁴ (St Venant torsion constant)

[p443] W_pl,y = 883 × 10³ mm³

[p444] i_z = 61.4 mm (minor axis gyration)

[p445] 

[p446] Step 1: Elastic Critical Moment M_cr

[p447] For a closed hollow section, the elastic critical moment is very high due to the large torsional stiffness. For a simply supported beam with uniform moment (conservative):

[p448] M_cr = (π²EI_z)/(k×L)² × √[(I_w/I_z) + (k×L)²×G×I_t/(π²×E×I_z)]

[p449] 

[p450] For RHS: I_w ≈ 0 (negligible warping for closed sections)

[p451] 

[p452] M_cr = π/(k×L) × √(E×I_z × G×I_t)

[p453]      = π/5000 × √(210000 × 4340×10⁴ × 80769 × 9870×10⁴)

[p454] 

[p455] E×I_z = 210000 × 4.34×10⁷ = 9.114 × 10¹² N.mm²

[p456] G×I_t = 80769 × 9.87×10⁷ = 7.972 × 10¹² N.mm²

[p457] 

[p458] √(E×I_z × G×I_t) = √(9.114 × 7.972 × 10²⁴)

[p459] = √(72.67 × 10²⁴) = 8.525 × 10¹² N.mm²

[p460] 

[p461] M_cr = π/5000 × 8.525 × 10¹² = 5352 × 10⁶ Nmm = 5352 kNm

[p462] 

[p463] Adjusting for actual load distribution (C1 factor):

[p464] For UDL + central point load, C_1 ≈ 1.1 (conservative)

[p465] M_cr = 1.1 × 5352 = 5887 kNm

[p466] 

[p467] Step 2: Non-Dimensional Slenderness

[p468] λ̄_LT = √(W_pl × f_y / M_cr)

[p469]      = √(883 × 10³ × 355 / (5887 × 10⁶))

[p470]      = √(313.5 × 10⁶ / 5887 × 10⁶)

[p471]      = √0.0532 = 0.231

[p472] 

[p473] Step 3: LTB Reduction Factor

[p474] BS EN 1993-1-1 Clause 6.3.2.2, UK NA: For rolled or equivalent welded sections, use method in Clause 6.3.2.3:

[p475] For hot finished hollow sections: buckling curve 'a'

[p476] α_LT = 0.21

[p477] λ̄_LT,0 = 0.4 (UK NA, Table NA.1)

[p478] β = 0.75 (UK NA)

[p479] 

[p480] Since λ̄_LT = 0.231 < λ̄_LT,0 = 0.4:

[p481] 

[p482] χ_LT = 1.0 (no LTB reduction required)

[p483] 

[p484] This is consistent with the well-known result that

[p485] closed hollow sections have very high torsional stiffness

[p486] and are generally not susceptible to LTB.

[p487] 

[p488] Step 4: LTB Resistance

[p489] M_b,Rd = χ_LT × W_pl,y × f_y / γ_M1

[p490]       = 1.0 × 883 × 10³ × 355/(1.0 × 10⁶)

[p491]       = 313.5 kNm

[p492] 

[p493] Unity = M_Ed/M_b,Rd = 188.0/313.5 = 0.600  ✓

[p494] 

[p495] Summary

[p496] Parameter

[p497] Value

[p498] M_cr

[p499] 5887 kNm

[p500] lambda_LT

[p501] 0.231

[p502] lambda_LT,0

[p503] 0.4

[p504] chi_LT

[p505] 1.0

[p506] M_b,Rd

[p507] 313.5 kNm

[p508] M_Ed

[p509] 188.0 kNm

[p510] Unity

[p511] 0.600

[p512] 

[p513] Conclusion

[p514] The 250 × 150 × 16 RHS beam is NOT susceptible to LTB.

[p515] The non-dimensional LTB slenderness is 0.231, well below the plateau value of 0.4 (UK NA). The elastic critical moment M_cr = 5887 kNm is extremely large compared to the plastic moment (313.5 kNm), confirming that the high torsional stiffness of the closed RHS section prevents lateral buckling. The full plastic bending resistance may be used (chi_LT = 1.0).

[p516] 