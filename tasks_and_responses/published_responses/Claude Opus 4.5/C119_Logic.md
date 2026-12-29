[p572] Task 85 — C119: Haunched Moment Joint

[p573] 

[p574] Verification Route

[p575] Verify haunched moment joint. 305x165x46 UKB (secondary) to 533x210x101 UKB (primary). V=300 kN, M=300 kNm. 12mm fin plate, 400mm deep, 6 bolts. Haunch shear/buckling. PPBW a=11mm. C-weld. SS EN 1993-1-8 + 1-5.

[p576] 

[p577] Design Data

[p578] Parameter

[p579] Value

[p580] Secondary beam

[p581] 305 x 165 x 46 UKB, S355

[p582] Primary beam

[p583] 533 x 210 x 101 UKB, S355

[p584] V_Ed

[p585] 300 kN, M_Ed = 300 kNm

[p586] Fin plate

[p587] 400 x 12 mm S355, 6 bolts, 60mm pitch

[p588] Haunch

[p589] t_w=6.7, t_f=11.8, flange 165.7mm

[p590] Haunch web

[p591] 513.1mm max clear, 488.1mm at bolts

[p592] Panel

[p593] 460.2mm, non-rigid end post

[p594] Lower PPBW

[p595] a=11mm, 165.7mm width

[p596] C-weld

[p597] b=74.6, d=501.9, n=15, a=3.5mm, e=144.77mm

[p598] 

[p599] Step 1: Force Distribution

[p600] Moment by flanges, shear by fin plate.

[p601] 305×165×46: h=306.6, t_f=11.8

[p602] F_f = M/(h_haunch) ... haunch total depth = 536.7 mm

[p603] F_f = 300×10^3/(536.7-11.8) = 300000/524.9 = 571.5 kN

[p604] 

[p605] Step 2: Eccentric Bolt Group

[p606] 6 bolts, 60mm pitch. Bolt span = 300mm.

[p607] Upper end = 50mm. Lower = 400-300-50 = 50mm.

[p608] y: -150,-90,-30,+30,+90,+150 mm. e = 75mm.

[p609] 

[p610] M = 300 × 75 = 22500 kNmm

[p611] Sum(y^2) = 63000 mm2

[p612] Direct: 300/6 = 50.0 kN

[p613] F_M(horiz) = 22500×150/63000 = 53.6 kN

[p614] 

[p615] Resultant: sqrt(50^2+53.6^2) = 73.3 kN

[p616] F_v,Rd = 94.1 kN. Unity = 73.3/94.1 = 0.779  OK

[p617] 

[p618] Step 3: Plate Checks

[p619] Gross shear: 400×12×355/(sqrt(3)×10^3) = 983 kN

[p620] Unity = 300/983 = 0.305  OK

[p621] 

[p622] Net: (400-6×22)×12 = 268×12 = 3216 mm2

[p623] V_net = 0.9×3216×510/(1.732×1.25×10^3) = 1476/2165 = 682 kN

[p624] Unity = 300/682 = 0.440  OK

[p625] 

[p626] Block tearing:

[p627] A_nt = 39×12 = 468 mm2

[p628] A_nv = (400-50-5.5×22)×12 = (400-50-121)×12 = 229×12 = 2748 mm2

[p629] V_eff = 510×468/1250 + 355×2748/1732

[p630] = 190.9 + 563.4 = 754.3 kN. Unity = 300/754 = 0.398  OK

[p631] 

[p632] Step 4: Haunch Shear & Buckling

[p633] Haunch web: t_w = 6.7 mm, clear depth 513.1 mm

[p634] Shear area: A_v = 513.1 × 6.7 = 3438 mm2

[p635] V_pl,Rd = 3438×355/(sqrt(3)×10^3) = 704.8 kN

[p636] Unity = 300/704.8 = 0.426  OK

[p637] 

[p638] Shear buckling (EN 1993-1-5):

[p639] h_w/t_w = 513.1/6.7 = 76.6

[p640] eta = 1.2, e = sqrt(235/355) = 0.814

[p641] 72e/eta = 72×0.814/1.2 = 48.8

[p642] 76.6 > 48.8 → shear buckling check required

[p643] 

[p644] EN 1993-1-5 Cl 5.2: panel aspect a/h_w = 460.2/513.1 = 0.897

[p645] k_tau = 5.34+(4.0/(a/h)^2) = 5.34+4.0/0.804 = 5.34+4.98 = 10.32

[p646] 

[p647] lambda_w = 0.76×sqrt(f_yw/(k_tau×sigma_E))

[p648] sigma_E = 190000×(t_w/h_w)^2 = 190000×(6.7/513.1)^2

[p649] = 190000×1.705×10^-4 = 32.4 N/mm2

[p650] lambda_w = h_w/(37.4×t_w×sqrt(k_tau×e^2))

[p651] = 513.1/(37.4×6.7×sqrt(10.32×0.663))

[p652] = 513.1/(250.6×2.615) = 513.1/655.3 = 0.783

[p653] 

[p654] For 0.83 > lambda_w = 0.783:

[p655] chi_w = 0.83/lambda_w = 0.83/0.783 = 1.06 → take 1.0

[p656] Actually: lambda_w < 0.83: chi_w = eta = 1.0

[p657] Wait: 0.783 < 0.83 → chi_w = eta = 1.2? No.

[p658] For lambda_w ≤ 0.83: chi_w = eta (=1.2 if used) → take 1.0

[p659] 

[p660] V_bw,Rd = chi_w × f_yw × h_w × t_w/(sqrt(3)×gamma_M1)

[p661] = 1.0×355×513.1×6.7/(1.732×1.0×10^3)

[p662] = 1220000/1732 = 704.4 kN

[p663] Non-rigid end post: multiply by ~0.8 factor:

[p664] V_Rd = 0.8×704.4 = 563.5 kN

[p665] Unity = 300/563.5 = 0.533  OK

[p666] 

[p667] Step 5: Lower Flange PPBW

[p668] F_f = 571.5 kN, a = 11 mm, width = 165.7 mm

[p669] A_weld = 11×165.7 = 1823 mm2

[p670] sigma = 571.5×10^3/1823 = 313.5 N/mm2

[p671] 

[p672] Limit (normal force model): f_u/(beta_w×gamma_M2)

[p673] = 510/(0.9×1.25) = 453.3 N/mm2

[p674] Unity = 313.5/453.3 = 0.692  OK

[p675] 

[p676] sigma_perp limit: 0.9×510/1.25 = 367.2

[p677] 313.5 < 367.2  OK

[p678] 

[p679] Step 6: C-Shaped Weld

[p680] V/2 = 150 kN per group, e = 144.77 mm

[p681] b=74.6, d=501.9, n=15, a=3.5 mm

[p682] L_eff = (501.9-30)+2×(74.6-15) = 471.9+119.2 = 591.1 mm

[p683] 

[p684] tau_v = 150×10^3/(3.5×591.1) = 72.5 N/mm2

[p685] M = 150×144.77 = 21716 kNmm

[p686] 

[p687] I_x = 471.9^3/12+2×59.6×(501.9/2)^2

[p688] = 8.77×10^6+2×59.6×63000 = 8.77×10^6+7.51×10^6 = 16.28×10^6

[p689] tau_M = 21716×251/(3.5×16.28×10^6)

[p690] = 5.45×10^6/5.70×10^7 = 95.7 N/mm2

[p691] 

[p692] Resultant: sqrt(72.5^2+95.7^2) = 120.1 N/mm2

[p693] Limit: 261.8. Unity = 120.1/261.8 = 0.459  OK

[p694] 

[p695] Summary

[p696] Check

[p697] Unity

[p698] Status

[p699] Bolt group shear

[p700] 0.779

[p701] OK

[p702] Plate gross shear

[p703] 0.305

[p704] OK

[p705] Plate net shear

[p706] 0.440

[p707] OK

[p708] Block tearing

[p709] 0.398

[p710] OK

[p711] Haunch web shear

[p712] 0.426

[p713] OK

[p714] Haunch shear buckling

[p715] 0.533

[p716] OK

[p717] Lower flange PPBW

[p718] 0.692

[p719] OK

[p720] C-weld

[p721] 0.459

[p722] OK

[p723] 

[p724] Conclusion

[p725] Haunched moment joint is ADEQUATE.

[p726] Governing check is the bolt group eccentric shear at 0.779 (6 bolts, 75 mm eccentricity for 300 kN). The lower flange PPBW passes at 0.692 for 571.5 kN from 300 kNm moment through the haunch. Haunch web shear buckling passes at 0.533 with non-rigid end post. All plate checks and C-weld are satisfactory.