[p586] Task 80 — C114: Hybrid Beam Splice — Bolted Components

[p587] 

[p588] Verification Route

[p589] Verify bolted components of hybrid beam splice. 533x210x92 UKB S355. M=100kNm, V=100kN. Upper flange welded, lower flange and web bolted. M20 class 8.8 preloaded. ULS slip check. SS EN 1993-1-8.

[p590] 

[p591] Design Data

[p592] Parameter

[p593] Value

[p594] Beams

[p595] 2 x 533 x 210 x 92 UKB, S355

[p596] M_Ed

[p597] 100 kNm (lower flange in tension)

[p598] V_Ed

[p599] 100 kN

[p600] Web cover plate

[p601] 12 mm S355, 440mm deep

[p602] Flange cover plate

[p603] 16 mm S355, full width

[p604] Bolts

[p605] M20 cl 8.8, 22mm holes, preloaded

[p606] Friction

[p607] Class A, mu=0.5, check ULS slip

[p608] Web bolt group

[p609] 10 bolts per side (5 rows x 2 cols)

[p610] Flange bolts

[p611] 8 per side

[p612] 

[p613] 533 x 210 x 92 UKB Properties

[p614] h=533.1, b=209.3, t_f=15.6, t_w=10.1, r=12.7 mm

[p615] A = 11740 mm2, I_y = 55230 cm4

[p616] f_y = 355 N/mm2 (t_f=15.6 ≤ 16)

[p617] f_u = 510 N/mm2

[p618] 

[p619] Step 1: Action Distribution

[p620] Moment distributed by elastic I:

[p621] I_flanges = 2 × 209.3 × 15.6 × (533.1/2-15.6/2)^2 / 10^4

[p622] = 2 × 209.3 × 15.6 × 258.75^2 / 10^4

[p623] = 2 × 209.3 × 15.6 × 66952 / 10^4 = 43674 cm4

[p624] 

[p625] I_web = I_y - I_flanges = 55230 - 43674 = 11556 cm4

[p626] 

[p627] Flange M share = 43674/55230 = 0.791

[p628] Web M share = 11556/55230 = 0.209

[p629] 

[p630] Flange force from M:

[p631] F_f = 0.791 × 100 / (h-t_f) × 10^3

[p632] = 0.791 × 100 × 10^3/(533.1-15.6) = 79100/517.5

[p633] = 152.9 kN (tension in lower flange)

[p634] 

[p635] Web moment M_web = 0.209 × 100 = 20.9 kNm

[p636] Web shear V_web = 100 kN (all shear to web)

[p637] 

[p638] Step 2: ULS Slip — Lower Flange Bolts

[p639] M20 class 8.8: f_ub=800, A_s=245 mm2

[p640] F_p,C = 0.7 × 800 × 245 = 137.2 kN

[p641] 

[p642] ULS slip resistance per bolt (Cl 3.9):

[p643] F_s,Rd = k_s × n × mu × F_p,C / gamma_M3

[p644] = 1.0 × 1.0 × 0.5 × 137.2/1.25 = 54.9 kN

[p645] 

[p646] 8 bolts per side, single friction interface:

[p647] Total slip capacity = 8 × 54.9 = 439.0 kN

[p648] 

[p649] Applied flange tension = 152.9 kN

[p650] Unity = 152.9/439.0 = 0.348  OK

[p651] 

[p652] Step 3: Flange Bolt Bearing (ULS)

[p653] As backup (Category C at ULS after slip):

[p654] F_v,Rd = 0.6 × 800 × 245/(1.25×10^3) = 94.1 kN/bolt

[p655] Per bolt = 152.9/8 = 19.1 kN

[p656] Shear unity = 19.1/94.1 = 0.203  OK

[p657] 

[p658] Bearing on 16mm cover plate:

[p659] e_1 = 50 mm, p_1 = 80 mm, d_0 = 22 mm

[p660] alpha_d(end) = min(50/(3×22), 1.0) = min(0.758, 1.0) = 0.758

[p661] k_1 = 2.5

[p662] F_b,Rd = 2.5×0.758×510×20×16/(1.25×10^3) = 248.7 kN

[p663] Unity = 19.1/248.7 = 0.077  OK

[p664] 

[p665] Step 4: Perforated Tension Flange

[p666] Lower flange: b = 209.3 mm, t_f = 15.6 mm

[p667] 2 bolt lines (assumed 80mm apart): 2 holes

[p668] A_net = (209.3 - 2×22) × 15.6 = 165.3 × 15.6 = 2579 mm2

[p669] 

[p670] N_u,Rd = 0.9 × 2579 × 510/(1.25×10^3) = 947.0 kN

[p671] N_pl,Rd = 209.3 × 15.6 × 355/10^3 = 1159 kN

[p672] 

[p673] N_net,Rd = min(947.0, 1159) = 947.0 kN

[p674] Applied = 152.9 kN

[p675] Unity = 152.9/947.0 = 0.161  OK

[p676] 

[p677] Step 5: Web Bolt Group — ULS Slip

[p678] 10 bolts per side: 5 rows × 2 cols

[p679] Vertical pitch = 80 mm, horizontal pitch = 80 mm

[p680] Joint gap = 110 mm → eccentricity to CL = 55 mm

[p681] 

[p682] Bolt positions from group centroid:

[p683] x: ± 40 mm

[p684] y: -160, -80, 0, +80, +160 mm (5 rows)

[p685] 

[p686] Direct shear per bolt: V/10 = 100/10 = 10.0 kN

[p687] 

[p688] Eccentric moment on bolt group:

[p689] e = 55 mm (from joint CL to bolt group centroid)

[p690] M_total = V×e + M_web = 100×0.055 + 20.9 = 5.5+20.9 = 26.4 kNm

[p691] 

[p692] Sum(r^2) = 10×40^2 + 4×(160^2+80^2) + 2×0

[p693] = 16000 + 4×(25600+6400) = 16000 + 128000 = 144000 mm2

[p694] 

[p695] Wait: all 10 bolts have x = ±40:

[p696] Sum(x^2) = 10 × 40^2 = 16000

[p697] Sum(y^2) = 2×(160^2+80^2+0+80^2+160^2)

[p698] = 2×(25600+6400+0+6400+25600) = 2×64000 = 128000

[p699] Sum(r^2) = 16000+128000 = 144000 mm2

[p700] 

[p701] r_max = sqrt(40^2+160^2) = sqrt(1600+25600) = 165.0 mm

[p702] F_M = M × r_max / Sum(r^2)

[p703] = 26.4×10^3 × 165.0/144000 = 30.3 kN

[p704] 

[p705] Max bolt force (vector sum at corner bolt):

[p706] F_M horizontal = 26.4×10^3×160/144000 = 29.3 kN

[p707] F_M vertical = 26.4×10^3×40/144000 = 7.33 kN

[p708] Total vertical = 10.0+7.33 = 17.33 kN

[p709] Total horizontal = 29.3 kN

[p710] F_resultant = sqrt(17.33^2+29.3^2) = sqrt(300+858) = 34.0 kN

[p711] 

[p712] ULS slip per bolt = 54.9 kN

[p713] Unity = 34.0/54.9 = 0.619  OK

[p714] 

[p715] Step 6: Web Splice Plate Checks

[p716] Web plate: 440 × 12 mm S355

[p717] Gross shear: V_Rd = 440×12×355/(sqrt(3)×1.0×10^3)

[p718] = 1874/1.732 = 1082 kN >> 100  OK

[p719] 

[p720] Net shear (5 holes in a vertical line):

[p721] A_v,net = (440-5×22)×12 = 330×12 = 3960 mm2

[p722] V_Rd,net = 0.9×3960×510/(sqrt(3)×1.25×10^3)

[p723] = 1815.6/2.165 = 838.6 kN >> 100  OK

[p724] 

[p725] Summary

[p726] Check

[p727] Unity

[p728] Status

[p729] Flange ULS slip

[p730] 0.348

[p731] OK

[p732] Flange bolt shear

[p733] 0.203

[p734] OK

[p735] Flange bolt bearing

[p736] 0.077

[p737] OK

[p738] Flange net section

[p739] 0.161

[p740] OK

[p741] Web ULS slip

[p742] 0.619

[p743] OK

[p744] Web plate shear

[p745] <<1.0

[p746] OK

[p747] 

[p748] Conclusion

[p749] All bolted splice components are ADEQUATE.

[p750] The governing check is ULS slip of the web bolt group at unity 0.619, driven by the combined eccentric shear and moment on the 10-bolt group. The lower flange tension bolts pass easily at 0.348. The hybrid arrangement (welded upper flange, bolted lower flange and web) distributes moment 79.1% to flanges and 20.9% to web via elastic I distribution. All bearing, net section and plate checks pass comfortably.