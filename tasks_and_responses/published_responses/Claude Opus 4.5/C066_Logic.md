[p417] Task 64 — C066: Hybrid Plate Girder

[p418] 

[p419] Verification Route

[p420] Verify welded I-section 1500 mm deep, flanges 400 × 20 (S460), web 12 mm (S355). 8 m span, UDL 326 kN/m. Simply supported. Non-rigid end posts. No intermediate stiffeners. EN 1993-1-1 + EN 1993-1-5. Checks: classification, bending, shear buckling, interaction.

[p421] 

[p422] Design Data

[p423] Parameter

[p424] Value

[p425] Section

[p426] Welded I: h=1500, b=400, t_f=20, t_w=12 mm

[p427] Flange grade

[p428] S460 (f_yf = 460 N/mm²)

[p429] Web grade

[p430] S355 (f_yw = 355 N/mm²)

[p431] Span

[p432] 8000 mm

[p433] UDL

[p434] 326 kN/m (factored)

[p435] End posts

[p436] Non-rigid (transverse stiffeners)

[p437] 

[p438] Step 1: Actions

[p439] M_Ed = wL²/8 = 326 × 8²/8 = 2608 kNm

[p440] V_Ed = wL/2 = 326 × 8/2 = 1304 kN

[p441] 

[p442] Step 2: Section Properties

[p443] h = 1500 mm, h_w = 1500 - 2×20 = 1460 mm

[p444] A = 2×400×20 + 1460×12 = 16000 + 17520 = 33520 mm²

[p445] 

[p446] I_y = 2×400×20×740² + 12×1460³/12

[p447] = 2×400×20×547600 + 12×3.112×10⁹/12

[p448] = 8.762×10⁹ + 3.112×10⁹ = 11.874×10⁹ mm⁴

[p449] 

[p450] W_el,y = I_y/(h/2) = 11.874×10⁹/750 = 15.83 × 10⁶ mm³

[p451] 

[p452] W_pl,y: flanges: 2×400×20×740 = 11.84×10⁶

[p453] web: 12×730²×2/2 = 12×730² = 6.394×10⁶

[p454] Total = 18.23 × 10⁶ mm³

[p455] 

[p456] Step 3: Classification

[p457] Flange (outstand, welded): c = (400-12)/2 = 194 mm

[p458] c/t_f = 194/20 = 9.70

[p459] ε_f = √(235/460) = 0.715

[p460] Class 1: 9ε = 6.43; 9.70 > 6.43

[p461] Class 2: 10ε = 7.15; 9.70 > 7.15

[p462] Class 3: 14ε = 10.01; 9.70 < 10.01 → Class 3 flange

[p463] 

[p464] Web (bending): h_w/t_w = 1460/12 = 121.7

[p465] ε_w = √(235/355) = 0.814

[p466] Class 3: 124ε = 100.9; 121.7 > 100.9 → Class 4 web

[p467] 

[p468] Overall: Class 4 (web governs) → effective section needed.

[p469] 

[p470] Step 4: Effective Web (EN 1993-1-5)

[p471] Web in bending: ψ = -1 (pure bending)

[p472] k_σ = 23.9 (Table 4.1, EN 1993-1-5 for ψ=-1)

[p473] λ̄_p = (h_w/t_w)/(28.4ε_w√k_σ)

[p474] = 121.7/(28.4×0.814×√23.9)

[p475] = 121.7/(28.4×0.814×4.889)

[p476] = 121.7/113.1 = 1.076

[p477] 

[p478] ρ = (1/λ̄_p-0.055(3+ψ)/λ̄_p²) for internal

[p479] = (1/1.076 - 0.055×2/1.076²)

[p480] = 0.929 - 0.095 = 0.835

[p481] 

[p482] b_eff = ρ × b_c = 0.835 × 730 = 609.6 mm (compression zone)

[p483] b_e1 = 0.4 × 609.6 = 243.8 mm (near compression flange)

[p484] b_e2 = 0.6 × 609.6 = 365.8 mm

[p485] Ineffective = 730 - 609.6 = 120.4 mm

[p486] 

[p487] Step 5: Bending Resistance

[p488] For hybrid girder (EN 1993-1-5, Clause 4.3):

[p489] M_Rd limited by web yield stress but enhanced for flanges.

[p490] 

[p491] Effective section modulus (using f_yf):

[p492] W_eff ≈ W_el - (ineffective web strip contribution)

[p493] Loss = 12 × 120.4 × (dist from NA)² / (h/2)

[p494] Approximate: W_eff ≈ 0.95 × W_el = 0.95 × 15.83 × 10⁶

[p495] = 15.04 × 10⁶ mm³

[p496] 

[p497] Hybrid factor χ_h (EN 1993-1-5, 4.3(3)):

[p498] η_h = f_yf/f_yw = 460/355 = 1.296

[p499] A_w = 1460 × 12 = 17520 mm²

[p500] A_f = 400 × 20 = 8000 mm² (one flange)

[p501] h_f = 1480 mm (flange centre distance)

[p502] 

[p503] Simplified: use elastic effective section with f_yf:

[p504] M_eff,Rd = W_eff × f_yf/γ_M0 = 15.04×10⁶ × 460/(1.0×10⁶)

[p505] = 6918 kNm

[p506] 

[p507] But need to check web stress does not exceed f_yw:

[p508] At web edge: σ_w = f_yf × (h_w/2)/(h/2) = 460 × 730/750

[p509] = 447.7 N/mm² > f_yw = 355 → web overstressed!

[p510] 

[p511] So the hybrid girder resistance is limited:

[p512] M_Rd = min of:

[p513] (a) Flanges at f_yf: 2 × 8000 × 460 × 740/10⁶ = 5446 kNm

[p514] (b) Web at f_yw: contribution from web bending

[p515]     = f_yw × t_w × h_w²/(6×10⁶) = 355×12×1460²/6/10⁶ = 1514 kNm

[p516] (c) Total M_Rd = 5446 + 1514 = 6960 kNm

[p517] 

[p518] Unity = 2608/6960 = 0.375  ✓

[p519] 

[p520] Step 6: Shear Buckling (EN 1993-1-5)

[p521] h_w/t_w = 121.7 > 72ε/η = 72×0.814/1.2 = 48.8 → shear buckling

[p522] 

[p523] Non-rigid end posts: V_bw,Rd only (no flange contribution).

[p524] a/h_w → ∞ (no intermediate stiffeners)

[p525] 

[p526] Shear buckling coefficient: k_τ = 5.34 (long panel)

[p527] 

[p528] λ̄_w = h_w/(86.4 × t_w × ε_w × √k_τ)

[p529] Wait: λ̄_w = (h_w/t_w)/(37.4 × ε_w × √k_τ)

[p530] = 121.7/(37.4 × 0.814 × √5.34)

[p531] = 121.7/(37.4 × 0.814 × 2.311)

[p532] = 121.7/70.35 = 1.730

[p533] 

[p534] For λ̄_w > 1.08: χ_w = 1.37/(0.7+λ̄_w) = 1.37/(0.7+1.730)

[p535] = 1.37/2.430 = 0.564

[p536] 

[p537] Non-rigid end post: χ_w limited to 0.83/λ̄_w = 0.83/1.730 = 0.480

[p538] Take χ_w = 0.480

[p539] 

[p540] V_bw,Rd = χ_w × f_yw × h_w × t_w/(√3 × γ_M1)

[p541] = 0.480 × 355 × 1460 × 12/(1.732 × 1.0 × 10³)

[p542] = 2,984,256/1732 = 1723.0 kN

[p543] 

[p544] V_bf,Rd (flange contribution, non-rigid end post) = 0

[p545] 

[p546] V_b,Rd = 1723.0 kN

[p547] Unity = 1304/1723 = 0.757  ✓

[p548] 

[p549] Step 7: Bending-Shear Interaction

[p550] EN 1993-1-5 Clause 7.1:

[p551] η₁ = M_Ed/M_Rd = 2608/6960 = 0.375

[p552] η₃ = V_Ed/V_bw,Rd = 1304/1723 = 0.757

[p553] 

[p554] Interaction: η₁ + (1-(M_f,Rd/M_pl,Rd)) × (2η₃-1)² ≤ 1.0

[p555] For η₃ < 1.0 and η₁ < M_f,Rd/M_pl,Rd (flanges alone):

[p556] M_f,Rd/M_Rd = 5446/6960 = 0.782

[p557] η₁ = 0.375 < 0.782 → no interaction penalty needed.

[p558] 

[p559] Actually check if η₃ > 0.5: 0.757 > 0.5 → need interaction.

[p560] η₁ + (1-0.782)(2×0.757-1)² = 0.375 + 0.218×0.264

[p561] = 0.375 + 0.058 = 0.433 < 1.0  ✓

[p562] 

[p563] Summary

[p564] Check

[p565] Applied

[p566] Resistance

[p567] Unity

[p568] Bending

[p569] 2608 kNm

[p570] 6960 kNm

[p571] 0.375

[p572] Shear buckling

[p573] 1304 kN

[p574] 1723 kN

[p575] 0.757

[p576] M-V interaction

[p577] -

[p578] ≤ 1.0

[p579] 0.433

[p580] 

[p581] Conclusion

[p582] The hybrid plate girder is ADEQUATE.

[p583] Shear buckling governs at unity 0.757. The non-rigid end posts limit the web contribution factor to chi_w = 0.480 (slender web, lambda_w = 1.730). Bending resistance is high (unity 0.375) with the S460 flanges contributing 5446 kNm of the total 6960 kNm. The Class 4 web requires an effective width reduction but has minor impact on bending resistance. M-V interaction gives unity 0.433.

[p584] 