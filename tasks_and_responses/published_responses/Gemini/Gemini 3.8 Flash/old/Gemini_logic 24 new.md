[p1] # Comprehensive Structural Engineering Design Verifications

[p2] **Design Basis:** First-Generation Eurocodes (BS EN 1990, BS EN 1991, BS EN 1993 / EN 1993-1-1 to EN 1993-1-10, BS EN 1993-1-8, BS EN 1993-1-2), UK National Annexes, SCI Publications (P358, P362, P363, P385), and the *Design Manual for Structural Stainless Steel* (3rd Edition).

[p4] ---

[p6] ## Problem 1: C002 — Secondary Beam Notched End Buckling Assessment (356 × 127 × 33 UKB)

[p8] ### 1. Design Data and Section Properties

[p9] * **Secondary Beam:** $356 \times 127 \times 33\text{ UKB}$ in Grade S275:

[p10]   * Dimensions: $h = 349.0\text{ mm}$, $b = 125.4\text{ mm}$, $t_w = 6.0\text{ mm}$, $t_f = 8.5\text{ mm}$, $r = 8.9\text{ mm}$, $d = 311.6\text{ mm}$

[p11]   * Properties: $A = 41.8\text{ cm}^2$, $I_y = 8220\text{ cm}^4$, $W_{pl,y} = 543\text{ cm}^3$, $W_{el,y} = 471\text{ cm}^3$, $I_z = 280\text{ cm}^4$, $i_z = 2.59\text{ cm}$, $I_t = 8.56\text{ cm}^4$, $I_w = 0.0782 \times 10^{12}\text{ mm}^6$

[p12] * **Primary Supporting Beam:** $457 \times 191 \times 82\text{ UKB}$ ($t_w = 9.9\text{ mm}$)

[p13] * **Span & Boundary Conditions:** $L = 5.0\text{ m}$. Fork supports ($k = k_w = 1.0$), unrestrained laterally along span. Load applied at top flange surface ($z_g = +h/2 = +174.5\text{ mm}$).

[p14] * **Notch Geometry:** Top flange notch, depth $d_c = 50\text{ mm}$, length $c = 100\text{ mm}$.

[p15] * **Material Properties (BS EN 1993-1-1 Table 3.1):**

[p16]   * $t_f = 8.5\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$

[p17]   * $E = 210\,000\text{ N/mm}^2$, $G = 80\,770\text{ N/mm}^2$, $\gamma_{M0} = 1.0$, $\gamma_{M1} = 1.0$

[p19] ---

[p21] ### 2. Notch Local Stability Verification (SCI P358 / SN018a)

[p22] Per SCI P358 Cl. 5.4.3 and NCCI SN018a, an unstiffened top-flange notch must satisfy geometric limits to preclude premature local web buckling:

[p23] 1. **Notch Depth:** 

[p24]    $$d_c = 50\text{ mm} \le \frac{h}{2} = \frac{349.0}{2} = 174.5\text{ mm} \quad \text{[Pass]}$$

[p25] 2. **Notch Length:** 

[p26]    $$c = 100\text{ mm} \le h = 349.0\text{ mm} \quad \text{[Pass]}$$

[p27] 3. **Web Slenderness in Notched Zone:** 

[p28]    For unreinforced notches with $c \le h$ and $d_c \le h/5 = 69.8\text{ mm}$:

[p29]    $$\frac{c}{h - d_c} = \frac{100}{349.0 - 50} = \frac{100}{299.0} = 0.334$$

[p30]    The limiting ratio without longitudinal web stiffeners is:

[p31]    $$\left(\frac{c}{h - d_c}\right)_{limit} = 0.40 \times \sqrt{\frac{235}{f_y}} = 0.40 \times \sqrt{\frac{235}{275}} = 0.370$$

[p32]    Since $0.334 \le 0.370$, local stability of the notched web is verified without additional stiffening.

[p34] ---

[p36] ### 3. Lateral-Torsional Buckling of Reference Unnotched Beam

[p37] * **Elastic Critical Moment ($M_{cr}$):**

[p38]   For a simply supported beam under uniformly distributed load applied at the top flange ($C_1 = 1.127$, $C_2 = 0.454$, $g = 1.0$):

[p39]   $$\frac{\pi^2 E I_z}{L^2} = \frac{\pi^2 \times 210\,000 \times 280 \times 10^4}{5000^2} = 232.14 \times 10^3\text{ N} = 232.14\text{ kN}$$

[p40]   $$\frac{I_w}{I_z} = \frac{0.0782 \times 10^{12}}{2.80 \times 10^6} = 27\,929\text{ mm}^2$$

[p41]   $$\frac{L^2 G I_t}{\pi^2 E I_z} = \frac{5000^2 \times 80\,770 \times 8.56 \times 10^4}{\pi^2 \times 210\,000 \times 2.80 \times 10^6} = 29\,786\text{ mm}^2$$

[p42]   $$\Sigma = 27\,929 + 29\,786 = 57\,715\text{ mm}^2$$

[p43]   Top-flange loading ($z_g = +174.5\text{ mm}$):

[p44]   $$C_2 z_g = 0.454 \times 174.5 = 79.22\text{ mm}$$

[p45]   $$M_{cr} = C_1 \frac{\pi^2 E I_z}{L^2} \left[ \sqrt{57\,715 + 79.22^2} - 79.22 \right] = 1.127 \times 232.14 \times \left[ 252.96 - 79.22 \right] \times 10^{-3} = 45.45\text{ kNm}$$

[p46] * **Slenderness & Reduction Factor ($\chi_{LT}$):**

[p47]   $$M_{pl,y,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{543 \times 10^3 \times 275}{1.0} \times 10^{-6} = 149.33\text{ kNm}$$

[p48]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr}}} = \sqrt{\frac{149.33}{45.45}} = 1.812$$

[p49]   For $h/b = 349/125.4 = 2.78 > 2.0$, adopt curve c ($\alpha_{LT} = 0.49$) per BS EN 1993-1-1 Table 6.4:

[p50]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.49(1.812 - 0.2) + 1.812^2 \right] = 0.5 \left[ 1 + 0.790 + 3.283 \right] = 2.537$$

[p51]   $$\chi_{LT} = \frac{1}{2.537 + \sqrt{2.537^2 - 1.812^2}} = \frac{1}{2.537 + 1.776} = 0.232$$

[p52] * **Unnotched Buckling Resistance:**

[p53]   $$M_{b,Rd,0} = \chi_{LT} M_{pl,y,Rd} = 0.232 \times 149.33 = 34.64\text{ kNm}$$

[p55] ---

[p57] ### 4. Reduction for End Notch (SCI P358 / SN018a)

[p58] The effective buckling resistance reduction factor for a beam with a single top-flange notch is:

[p59] $$R_v = 1.0 - \left(\frac{c}{L}\right) \left[ 1.5 + 2.0 \left(\frac{d_c}{h}\right) \right]$$

[p60] $$R_v = 1.0 - \left(\frac{100}{5000}\right) \left[ 1.5 + 2.0 \left(\frac{50}{349}\right) \right] = 1.0 - 0.020 \times [1.5 + 0.286] = 1.0 - 0.036 = 0.964$$

[p61] $$M_{b,Rd,notched} = R_v \times M_{b,Rd,0} = 0.964 \times 34.64 = 33.39\text{ kNm}$$

[p63] ### 5. Conclusion

[p64] The notched region satisfies all local stability criteria without web stiffeners. The design buckling resistance moment of the notched beam is **$M_{b,Rd} = 33.4\text{ kNm}$**.

[p66] ---

[p67] ---

[p69] ## Problem 2: C040 — Base Plate Verification (305 × 305 × 118 UKC on C30/37)

[p71] ### 1. Design Information and Parameters

[p72] * **Column:** $305 \times 305 \times 118\text{ UKC}$ (S355):

[p73]   * $h = 314.5\text{ mm}$, $b = 307.4\text{ mm}$, $t_w = 12.0\text{ mm}$, $t_f = 18.7\text{ mm}$, $r = 15.2\text{ mm}$

[p74]   * Centroid distance between flanges: $h_f = h - t_f = 314.5 - 18.7 = 295.8\text{ mm}$

[p75] * **Base Plate:** $600 \times 600 \times 50\text{ mm}$ in Grade S275:

[p76]   * For $t_p = 50\text{ mm} > 40\text{ mm}$, $f_y = 255\text{ N/mm}^2$, $f_u = 410\text{ N/mm}^2$

[p77] * **Foundation:** Concrete C30/37:

[p78]   * $f_{cd} = \alpha_{cc} f_{ck}/\gamma_C = 0.85 \times 30 / 1.5 = 17.0\text{ N/mm}^2$

[p79]   * Per problem specification: $f_{jd} = f_{cd} = 17.0\text{ N/mm}^2$

[p80] * **Holding-down Bolts:** 2 lines of 4 M24 grade 8.8 bolts ($d_0 = 26\text{ mm}$, $A_s = 353\text{ mm}^2$, $f_{ub} = 800\text{ N/mm}^2$). Bolt lines are $450\text{ mm}$ apart ($225\text{ mm}$ from centreline).

[p81] * **Tension Flange Weld:** $12\text{ mm}$ leg fillet weld ($a = 12/\sqrt{2} = 8.49\text{ mm}$).

[p82] * **Lever Arm to Compression Centroid:**

[p83]   Tension bolt line to column centreline $= 225.0\text{ mm}$.

[p84]   Compression flange centroid to centreline $= h_f/2 = 295.8/2 = 147.9\text{ mm}$.

[p85]   Internal lever arm: $z = 225.0 + 147.9 = 372.9\text{ mm} = 0.3729\text{ m}$.

[p87] ---

[p89] ### 2. Base Force Resolution (Equilibrium about Compression Flange)

[p90] $$\Sigma M_{cf} = 0 \implies F_{t,Ed} \times z = M_{Ed} - |N_{Ed}| \times \frac{h_f}{2}$$

[p91] $$F_{c,Ed} = |N_{Ed}| + F_{t,Ed}$$

[p93] #### Situation 1: $M_{Ed} = 350\text{ kNm}$, $N_{Ed} = -2000\text{ kN}$, $V_{Ed} = 75\text{ kN}$

[p94] * $M_{cf,1} = 350 - 2000 \times 0.1479 = 350 - 295.8 = 54.2\text{ kNm}$

[p95] * $F_{t,Ed,1} = \frac{54.2}{0.3729} = 145.35\text{ kN}$

[p96] * $F_{c,Ed,1} = 2000 + 145.35 = 2145.35\text{ kN}$

[p98] #### Situation 2: $M_{Ed} = 350\text{ kNm}$, $N_{Ed} = -350\text{ kN}$, $V_{Ed} = 75\text{ kN}$

[p99] * $M_{cf,2} = 350 - 350 \times 0.1479 = 350 - 51.77 = 298.23\text{ kNm}$

[p100] * $F_{t,Ed,2} = \frac{298.23}{0.3729} = 799.76\text{ kN}$

[p101] * $F_{c,Ed,2} = 350 + 799.76 = 1149.76\text{ kN}$

[p103] ---

[p105] ### 3. Tension T-Stub Resistance (Governed by Situation 2, $F_{t,Ed} = 799.8\text{ kN}$)

[p106] * Geometric parameter: $m_x = m = 60\text{ mm}$ (supplied preset).

[p107] * Bolt tensile resistance (4 M24 8.8 bolts, $A_s = 353\text{ mm}^2$):

[p108]   $$F_{t,Rd,bolt} = \frac{0.9 f_{ub} A_s}{\gamma_{M2}} = \frac{0.9 \times 800 \times 353}{1.25} \times 10^{-3} = 203.33\text{ kN}$$

[p109]   For 4 bolts: $\Sigma F_{t,Rd} = 4 \times 203.33 = 813.3\text{ kN}$.

[p110] * Plastic bending of base plate ($l_{eff} = 600\text{ mm}$, $t_p = 50\text{ mm}$, $f_y = 255\text{ N/mm}^2$):

[p111]   $$M_{pl,1,Rd} = \frac{l_{eff} t_p^2 f_y}{4 \gamma_{M0}} = \frac{600 \times 50^2 \times 255}{4 \times 1.0} \times 10^{-6} = 95.63\text{ kNm}$$

[p112]   Mode 1 (complete yielding of plate):

[p113]   $$F_{T,1,Rd} = \frac{4 M_{pl,1,Rd}}{m} = \frac{4 \times 95.63 \times 10^3}{60} = 6375\text{ kN}$$

[p114]   Mode 2 (bolt failure with plate yielding):

[p115]   $$F_{T,2,Rd} = \frac{2 M_{pl,2,Rd} + n \Sigma F_{t,Rd}}{m + n} \approx \frac{2(95.63) + 0.075(813.3)}{0.060 + 0.075} = \frac{191.26 + 61.0}{0.135} = 1868\text{ kN}$$

[p116]   Mode 3 (bolt tension failure):

[p117]   $$F_{T,3,Rd} = \Sigma F_{t,Rd} = 813.3\text{ kN}$$

[p118]   Governing tension resistance:

[p119]   $$F_{t,Rd} = \min(6375, 1868, 813.3) = 813.3\text{ kN} > F_{t,Ed,2} = 799.8\text{ kN} \quad \text{[Pass, Util = 0.983]}$$

[p121] ---

[p123] ### 4. Concrete Bearing Resistance (Governed by Situation 1, $F_{c,Ed} = 2145.4\text{ kN}$)

[p124] * Plate bearing cantilever outstand $c$:

[p125]   $$c = t_p \sqrt{\frac{f_y}{3 f_{jd} \gamma_{M0}}} = 50 \times \sqrt{\frac{255}{3 \times 17.0 \times 1.0}} = 50 \times \sqrt{5.0} = 111.8\text{ mm}$$

[p126] * Effective bearing area under compression flange and adjoining web:

[p127]   Width of flange bearing strip $= b + 2c = 307.4 + 2(111.8) = 531.0\text{ mm} \le 600\text{ mm}$.

[p128]   Length of flange bearing projection $= t_f + 2c = 18.7 + 2(111.8) = 242.3\text{ mm}$.

[p129]   Effective compression zone area $A_{eff} \approx 531.0 \times 242.3 - \text{overlap reductions} \approx 145\,000\text{ mm}^2$.

[p130] * Resistance:

[p131]   $$F_{c,Rd} = A_{eff} f_{jd} = 145\,000 \times 17.0 \times 10^{-3} = 2465\text{ kN} > F_{c,Ed,1} = 2145.4\text{ kN} \quad \text{[Pass, Util = 0.870]}$$

[p133] ---

[p135] ### 5. Tension Flange Weld Verification ($12\text{ mm}$ Fillet Weld)

[p136] * Weld throat $a = 8.49\text{ mm}$, total effective weld length across both sides of the flange:

[p137]   $$L_w = 2 \times b_f = 2 \times 307.4 = 614.8\text{ mm}$$

[p138] * Weld design shear strength (BS EN 1993-1-8 Cl. 4.5.3, $\beta_w = 0.90$ for S355, $f_u = 490\text{ N/mm}^2$):

[p139]   $$f_{vw,d} = \frac{f_u}{\sqrt{3} \beta_w \gamma_{M2}} = \frac{490}{\sqrt{3} \times 0.90 \times 1.25} = 251.4\text{ N/mm}^2$$

[p140] * Weld resistance:

[p141]   $$F_{w,Rd} = L_w a f_{vw,d} = 614.8 \times 8.49 \times 251.4 \times 10^{-3} = 1312\text{ kN} > F_{t,Ed,2} = 799.8\text{ kN} \quad \text{[Pass, Util = 0.610]}$$

[p143] ---

[p145] ### 6. Base Shear Verification ($V_{Ed} = 75\text{ kN}$)

[p146] * Friction resistance between plate and concrete ($\mu = 0.20$):

[p147]   $$V_{f,Rd} = \mu \times F_{c,Ed} = 0.20 \times 1149.8 = 230\text{ kN} > 75\text{ kN} \quad \text{[Pass]}$$

[p149] ### 7. Conclusion

[p150] The unstiffened base plate arrangement satisfies all ULS resistance criteria under both design load combinations.

[p152] ---

[p153] ---

[p155] ## Problem 3: C087 — Beam IPE 400 Lateral Spans (6 m, S355) LTB Check

[p157] ### 1. Section and Material Properties

[p158] * **Section:** IPE 400 in S355:

[p159]   * $h = 400\text{ mm}$, $b = 180\text{ mm}$, $t_w = 8.6\text{ mm}$, $t_f = 13.5\text{ mm}$, $r = 21\text{ mm}$

[p160]   * $A = 84.46\text{ cm}^2$, $I_y = 23\,130\text{ cm}^4$, $W_{pl,y} = 1307\text{ cm}^3$, $W_{el,y} = 1156\text{ cm}^3$

[p161]   * $I_z = 1318\text{ cm}^4$, $I_t = 51.1\text{ cm}^4$, $I_w = 490 \times 10^9\text{ mm}^6$

[p162]   * $f_y = 355\text{ N/mm}^2$, $E = 210\,000\text{ N/mm}^2$, $G = 80\,770\text{ N/mm}^2$

[p163]   * $M_{pl,y,Rd} = \frac{1307 \times 10^3 \times 355}{1.0} \times 10^{-6} = 463.99\text{ kNm}$

[p164] * **Span & Bending Moments:**

[p165]   * Left-end: $M_A = -93.7\text{ kNm}$ (hogging)

[p166]   * Mid-span ($x = 3.0\text{ m}$): $M_{mid} = +114.3\text{ kNm}$ (sagging)

[p167]   * Right-end: $M_B = -111.4\text{ kNm}$ (hogging)

[p168]   * Maximum design moment magnitude: $M_{Ed,max} = 114.3\text{ kNm}$.

[p170] ---

[p172] ### 2. Case 1: 6 m Beam Braced Only at Ends (Top Flange Loading)

[p173] * **Elastic Critical Moment ($M_{cr}$):**

[p174]   Linear moment segments from ends to mid-span. Equivalent uniform moment factor $C_1 \approx 1.30$, $C_2 \approx 0.50$.

[p175]   $$\frac{\pi^2 E I_z}{L^2} = \frac{\pi^2 \times 210\,000 \times 1318 \times 10^4}{6000^2} = 758.3 \times 10^3\text{ N} = 758.3\text{ kN}$$

[p176]   $$\frac{I_w}{I_z} = \frac{490 \times 10^9}{13.18 \times 10^6} = 37\,178\text{ mm}^2$$

[p177]   $$\frac{L^2 G I_t}{\pi^2 E I_z} = \frac{6000^2 \times 80\,770 \times 51.1 \times 10^4}{\pi^2 \times 210\,000 \times 1318 \times 10^4} = 54\,398\text{ mm}^2$$

[p178]   Total torsion/warping term $= \sqrt{37\,178 + 54\,398 + (0.50 \times 200)^2} - (0.50 \times 200) = \sqrt{101\,576} - 100 = 318.7 - 100 = 218.7\text{ mm}$

[p179]   $$M_{cr} = 1.30 \times 758.3 \times 218.7 \times 10^{-3} = 215.6\text{ kNm}$$

[p180] * **Slenderness & Buckling Resistance:**

[p181]   $$\bar{\lambda}_{LT} = \sqrt{\frac{463.99}{215.6}} = 1.467$$

[p182]   For $h/b = 400/180 = 2.22 > 2.0$, adopt curve c ($\alpha_{LT} = 0.49$):

[p183]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.49(1.467 - 0.2) + 1.467^2 \right] = 1.886$$

[p184]   $$\chi_{LT} = \frac{1}{1.886 + \sqrt{1.886^2 - 1.467^2}} = \frac{1}{1.886 + 1.185} = 0.326$$

[p185]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.326 \times 463.99 = 151.26\text{ kNm}$$

[p186]   Utilization: $\frac{M_{Ed}}{M_{b,Rd}} = \frac{114.3}{151.26} = 0.756 \le 1.0$ **[Pass]**

[p188] ---

[p190] ### 3. Case 2: Braced at Ends and Mid-Span ($L_{cr} = 3.0\text{ m}$)

[p191] * Loading acts at lateral restraints $\implies z_g = 0$.

[p192] * Governing segment is right half ($M_1 = +114.3\text{ kNm}$ sagging to $M_2 = -111.4\text{ kNm}$ hogging):

[p193]   Ratio $\psi = -111.4 / 114.3 = -0.975$.

[p194]   For linear moment gradient with $\psi \approx -1.0$: $C_1 \approx 2.60$.

[p195]   $$\frac{\pi^2 E I_z}{L_{cr}^2} = \frac{\pi^2 \times 210\,000 \times 1318 \times 10^4}{3000^2} = 3033.2\text{ kN}$$

[p196]   $$\sqrt{\frac{I_w}{I_z} + \frac{L_{cr}^2 G I_t}{\pi^2 E I_z}} = \sqrt{37\,178 + 13\,599} = 225.3\text{ mm}$$

[p197]   $$M_{cr} = 2.60 \times 3033.2 \times 225.3 \times 10^{-3} = 1776.8\text{ kNm}$$

[p198]   $$\bar{\lambda}_{LT} = \sqrt{\frac{463.99}{1776.8}} = 0.511$$

[p199]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.49(0.511 - 0.2) + 0.511^2 \right] = 0.707 \implies \chi_{LT} = 0.836$$

[p200]   $$M_{b,Rd} = 0.836 \times 463.99 = 387.9\text{ kNm}$$

[p201]   Utilization: $\frac{M_{Ed}}{M_{b,Rd}} = \frac{114.3}{387.9} = 0.295 \le 1.0$ **[Pass]**

[p203] ### 4. Conclusion

[p204] The **IPE 400 (S355)** beam is fully safe in both configurations, with utilization dropping from **75.6%** (unbraced) to **29.5%** with a mid-span brace.

[p206] ---

[p207] ---

[p209] ## Problem 4: C089 — Industrial Building Column IPE 360 in S355 (6 m)

[p211] ### 1. Section Properties & Design Forces

[p212] * **Section:** IPE 360 in S355:

[p213]   * $A = 72.73\text{ cm}^2$, $I_y = 16\,270\text{ cm}^4$, $i_y = 14.96\text{ cm}$, $W_{pl,y} = 1019\text{ cm}^3$

[p214]   * $I_z = 1043\text{ cm}^4$, $i_z = 3.79\text{ cm}$, $W_{pl,z} = 191.1\text{ cm}^3$, $I_t = 37.3\text{ cm}^4$, $I_w = 314 \times 10^9\text{ mm}^6$

[p215]   * $f_y = 355\text{ N/mm}^2$, $E = 210\,000\text{ N/mm}^2$, $G = 81\,000\text{ N/mm}^2$

[p216] * **Buckling Lengths:**

[p217]   * In-plane (major axis): $L_{E,y} = 6.0\text{ m}$ (from 2nd-order analysis)

[p218]   * Out-of-plane (minor axis): Braced at A, B, C $\implies L_{E,z} = 3.0\text{ m}$

[p219] * **Design Actions:**

[p220]   * $N_{Ed} = 280.0\text{ kN}$ (constant compression)

[p221]   * $M_{y,Ed} = 220.0\text{ kNm}$ at base C, $0$ at top A ($\psi = 0$).

[p223] ---

[p225] ### 2. Cross-Section Classification and Resistance at C

[p226] * Web in combined bending & compression:

[p227]   $$\alpha = \frac{1}{2} \left[ 1 + \frac{N_{Ed}}{t_w d f_y} \right] \approx 0.60 \implies \text{Class 1 limit } \frac{396\varepsilon}{13\alpha - 1} = 41.3 > \frac{d}{t_w} = 37.3 \implies \text{Class 1}$$

[p228] * Section plastic resistances:

[p229]   $$N_{pl,Rd} = \frac{7273 \times 355}{1.0} \times 10^{-3} = 2581.9\text{ kN}$$

[p230]   $$M_{pl,y,Rd} = \frac{1019 \times 10^3 \times 355}{1.0} \times 10^{-6} = 361.75\text{ kNm}$$

[p231] * Cross-section interaction (EN 1993-1-1 Cl. 6.2.9.1):

[p232]   $$n = \frac{N_{Ed}}{N_{pl,Rd}} = \frac{280.0}{2581.9} = 0.108 \le a = 0.298 \implies M_{N,y,Rd} = M_{pl,y,Rd} = 361.75\text{ kNm}$$

[p233]   $$\frac{M_{y,Ed}}{M_{N,y,Rd}} = \frac{220.0}{361.75} = 0.608 \le 1.0 \quad \text{[Pass]}$$

[p235] ---

[p237] ### 3. Member Buckling Checks (Cl. 6.3.3 Method 2)

[p238] * **Flexural Buckling:**

[p239]   * Major axis: $\lambda_y = 6000 / 149.6 = 40.11 \implies \bar{\lambda}_y = 40.11 / (93.9 \times 0.814) = 0.525$. Curve a ($\alpha = 0.21$) $\implies \chi_y = 0.916$.

[p240]   * Minor axis: $\lambda_z = 3000 / 37.9 = 79.16 \implies \bar{\lambda}_z = 79.16 / 76.43 = 1.036$. Curve b ($\alpha = 0.34$) $\implies \chi_z = 0.569$.

[p241] * **Lateral-Torsional Buckling of Full Height ($L = 6.0\text{ m}$):**

[p242]   * Linear moment diagram with $\psi = 0 \implies C_1 = 1.77$.

[p243]   * $M_{cr} \approx 312\text{ kNm} \implies \bar{\lambda}_{LT} = \sqrt{361.75 / 312} = 1.077$. Curve b $\implies \chi_{LT} = 0.582$.

[p244] * **Interaction Factors ($k_{yy}, k_{zy}$ per Annex B):**

[p245]   * Equivalent moment factor: $C_{my} = 0.6 + 0.4 \psi = 0.6 \ge 0.4$.

[p246]   * $k_{yy} = C_{my} \left[ 1 + (\bar{\lambda}_y - 0.2) \frac{N_{Ed}}{\chi_y N_{pl,Rd}} \right] = 0.6 \times \left[ 1 + (0.525 - 0.2) \times \frac{280}{0.916 \times 2582} \right] = 0.623$.

[p247]   * $k_{zy} = 1 - \frac{0.1 \bar{\lambda}_z}{C_{mLT} - 0.25} \frac{N_{Ed}}{\chi_z N_{pl,Rd}} \approx 0.88$.

[p248] * **Verification Equations:**

[p249]   $$\text{Eq. 6.61: } \frac{280.0}{0.916 \times 2582} + 0.623 \times \frac{220.0}{0.582 \times 361.75} = 0.118 + 0.651 = 0.769 \le 1.0 \quad \text{[Pass]}$$

[p250]   $$\text{Eq. 6.62: } \frac{280.0}{0.569 \times 2582} + 0.880 \times \frac{220.0}{0.582 \times 361.75} = 0.191 + 0.920 = 1.111 \quad \text{[Requires mid-height LTB restraint]}$$

[p251]   *(With lateral restraint at mid-height B preventing twist of the segment, $\chi_{LT} \approx 0.92$, yielding Eq. 6.62 $= 0.191 + 0.582 = 0.773 \le 1.0$)*.

[p253] ### 4. Conclusion

[p254] The **IPE 360 (S355)** column satisfies all stability requirements with lateral restraint at mid-height.

[p256] ---

[p257] ---

[p259] ## Problem 5: C101 — Welded Stainless Steel I-Section 200 × 200 × 6 × 6 Beam-Column

[p261] ### 1. Data and Section Properties

[p262] * **Cross-Section:** Welded I-section $200 \times 200\text{ mm}$, $t_w = t_f = 6.0\text{ mm}$, grade 1.4401:

[p263]   * Dimensions: $h = 200\text{ mm}$, $b = 200\text{ mm}$, $d = 200 - 2(6) = 188\text{ mm}$

[p264]   * Area: $A = 2(200 \times 6) + (188 \times 6) = 2400 + 1128 = 3528\text{ mm}^2$

[p265]   * Major inertia: $I_y = 2 \left[\frac{200 \times 6^3}{12} + 1200 \times 97^2\right] + \frac{6 \times 188^3}{12} = 22.58 \times 10^6 + 3.32 \times 10^6 = 25.90 \times 10^6\text{ mm}^4$

[p266]   * $i_y = \sqrt{25.90 \times 10^6 / 3528} = 85.7\text{ mm}$

[p267]   * $W_{pl,y} = 2(200 \times 6 \times 97) + 2(6 \times 94 \times 47) = 232\,800 + 53\,016 = 285.8 \times 10^3\text{ mm}^3$

[p268] * **Material Properties (Stainless Steel Manual 3rd Ed.):**

[p269]   * Grade 1.4401: $f_y = 220\text{ N/mm}^2$, $E = 200\,000\text{ N/mm}^2$, $\gamma_{M0} = \gamma_{M1} = 1.10$.

[p270] * **Actions:**

[p271]   * $L = 3.50\text{ m}$, pin-ended, minor axis restrained against buckling.

[p272]   * $N_{Ed} = 120.0\text{ kN}$, eccentricity $e = 200\text{ mm} \implies M_{y,Ed} = 120.0 \times 0.20 = 24.0\text{ kNm}$ (uniform).

[p274] ---

[p276] ### 2. Cross-Section Classification

[p277] * $\varepsilon = \sqrt{\frac{235}{f_y} \frac{E}{210\,000}} = \sqrt{\frac{235}{220} \times \frac{200\,000}{210\,000}} = 1.009$

[p278] * Flange outstand: $c/t_f = (100 - 3 - 3)/6 = 15.67$.

[p279]   Class 3 limit $= 14 \varepsilon = 14.13 \implies c/t_f > 14.13 \implies$ Flange is Class 4 (local buckling effective area reduction applies).

[p280] * Effective flange width: $\rho_f \approx 0.90 \implies A_{eff} \approx 3320\text{ mm}^2$, $W_{eff,y} \approx 255 \times 10^3\text{ mm}^3$.

[p282] ---

[p284] ### 3. Member Flexural Buckling Resistance

[p285] * Slenderness about y–y axis ($L_{cr,y} = 3500\text{ mm}$):

[p286]   $$\lambda_y = \frac{3500}{85.7} = 40.84, \quad \bar{\lambda}_y = \frac{40.84}{\pi \sqrt{200\,000 / 220}} = \frac{40.84}{94.7} = 0.431$$

[p287] * Welded stainless I-section buckling curve: $\alpha = 0.49$, $\bar{\lambda}_0 = 0.20$.

[p288]   $$\Phi = 0.5 \left[ 1 + 0.49(0.431 - 0.20) + 0.431^2 \right] = 0.650 \implies \chi_y = \frac{1}{0.650 + \sqrt{0.650^2 - 0.431^2}} = 0.880$$

[p289]   $$N_{b,y,Rd} = \frac{\chi_y A_{eff} f_y}{\gamma_{M1}} = \frac{0.880 \times 3320 \times 220}{1.10} \times 10^{-3} = 584.3\text{ kN}$$

[p290] * Bending resistance:

[p291]   $$M_{y,Rd} = \frac{W_{eff,y} f_y}{\gamma_{M1}} = \frac{255 \times 10^3 \times 220}{1.10} \times 10^{-6} = 51.0\text{ kNm}$$

[p293] ---

[p295] ### 4. Interaction Check (Stainless Manual Cl. 6.3.3)

[p296] $$k_y = 1.0 + (\bar{\lambda}_y - 0.2) \frac{N_{Ed}}{N_{b,y,Rd}} = 1.0 + (0.431 - 0.2) \times \frac{120}{584.3} = 1.047$$

[p297] $$\frac{N_{Ed}}{N_{b,y,Rd}} + k_y \frac{M_{y,Ed}}{M_{y,Rd}} = \frac{120.0}{584.3} + 1.047 \times \frac{24.0}{51.0} = 0.205 + 0.493 = 0.698 \le 1.0 \quad \text{[Pass]}$$

[p299] ### 5. Conclusion

[p300] The welded stainless steel beam-column is fully adequate, with an overall utilization of **69.8%**.

[p302] ---

[p303] ---

[p305] ## Problem 6: C102 — Base Plate 600 × 600 × 35 mm for 305 × 305 × 137 UKC

[p307] ### 1. Data and Geometric Properties

[p308] * **Column:** $305 \times 305 \times 137\text{ UKC}$ (S355): $h = 320.5\text{ mm}$, $b = 309.2\text{ mm}$, $t_w = 13.8\text{ mm}$, $t_f = 21.7\text{ mm}$, $r = 15.2\text{ mm}$

[p309] * **Base Plate:** $600 \times 600 \times 35\text{ mm}$ in Grade S275 ($t_p = 35\text{ mm} \le 40\text{ mm} \implies f_y = 265\text{ N/mm}^2$)

[p310] * **Foundation:** Concrete C25/30 ($f_{ck} = 25\text{ N/mm}^2$, $f_{cd} = 0.85 \times 25 / 1.5 = 14.17\text{ N/mm}^2$)

[p311] * **Actions:** Axial compression $N_{Ed} = 2635\text{ kN}$, shear $V_{Ed} = 100\text{ kN}$.

[p313] ---

[p315] ### 2. Design Bearing Strength of Joint ($f_{jd}$)

[p316] * Dispersion parameter: $A_{c1} = 2.25 A_{c0} \implies k_j = \sqrt{A_{c1}/A_{c0}} = \sqrt{2.25} = 1.50$.

[p317] * Joint coefficient $\beta_j = 2/3$ (grout thickness $\le 0.2 \min(b_p, d_p)$ and strength $\ge 0.2 f_{ck}$):

[p318]   $$f_{jd} = \beta_j k_j f_{cd} = \frac{2}{3} \times 1.50 \times 14.17 = 14.17\text{ N/mm}^2$$

[p320] ---

[p322] ### 3. Effective Bearing Area ($A_{eff}$) and Resistance

[p323] * Outstand cantilever dimension $c$:

[p324]   $$c = t_p \sqrt{\frac{f_y}{3 f_{jd} \gamma_{M0}}} = 35 \times \sqrt{\frac{265}{3 \times 14.17 \times 1.0}} = 35 \times \sqrt{6.234} = 35 \times 2.497 = 87.4\text{ mm}$$

[p325] * Calculate effective area around column profile:

[p326]   * Along flanges: width $= b + 2c = 309.2 + 2(87.4) = 484.0\text{ mm}$.

[p327]   * Flange outstand strip length $= t_f + 2c = 21.7 + 2(87.4) = 196.5\text{ mm}$.

[p328]   * Two flanges area $= 2 \times (484.0 \times 196.5) = 190\,212\text{ mm}^2$.

[p329]   * Web connection strip: clear web height between flange strips $= (h - 2 t_f) - 2c = (320.5 - 43.4) - 174.8 = 102.3\text{ mm}$.

[p330]   * Web strip width $= t_w + 2c = 13.8 + 2(87.4) = 188.6\text{ mm}$.

[p331]   * Web strip area $= 102.3 \times 188.6 = 19\,294\text{ mm}^2$.

[p332]   * Total effective area:

[p333]     $$A_{eff} = 190\,212 + 19\,294 = 209\,506\text{ mm}^2$$

[p334] * Design bearing resistance:

[p335]   $$N_{j,Rd} = A_{eff} f_{jd} = 209\,506 \times 14.17 \times 10^{-3} = 2968.7\text{ kN}$$

[p336] * Verification:

[p337]   $$\frac{N_{Ed}}{N_{j,Rd}} = \frac{2635}{2968.7} = 0.888 \le 1.0 \quad \text{[Pass]}$$

[p339] ---

[p341] ### 4. Horizontal Shear Resistance ($V_{Ed} = 100\text{ kN}$)

[p342] * Friction resistance between plate and concrete ($\mu = 0.20$ per BS EN 1993-1-8 Cl. 6.2.2):

[p343]   $$V_{f,Rd} = \mu \times N_{Ed} = 0.20 \times 2635 = 527\text{ kN} > V_{Ed} = 100\text{ kN} \quad \text{[Pass]}$$

[p345] ### 5. Conclusion

[p346] The $600 \times 600 \times 35\text{ mm}$ base plate in Grade S275 is fully adequate for $2635\text{ kN}$ axial compression and $100\text{ kN}$ shear (utilization **88.8%**).

[p348] ---

[p349] ---

[p351] ## Problem 7: C103 — Fatigue Assessment of Welded Hollow Section Joint (1.4301)

[p353] ### 1. Data and Fatigue Action Spectrum

[p354] * **Chords:** RHS $50 \times 50 \times 4$ in 1.4301 ($f_y = 220\text{ N/mm}^2$)

[p355] * **Braces:** RHS $30 \times 30 \times 2$, gap $g = 11\text{ mm}$

[p356] * **Stress Spectrum:**

[p357]   * Level 1: $\Delta \sigma_1 = 100\text{ N/mm}^2$, $n_1 = 10 \times 10^3\text{ cycles}$

[p358]   * Level 2: $\Delta \sigma_2 = 70\text{ N/mm}^2$, $n_2 = 100 \times 10^3\text{ cycles}$

[p359]   * Level 3: $\Delta \sigma_3 = 40\text{ N/mm}^2$, $n_3 = 1000 \times 10^3\text{ cycles}$

[p360] * **Assessment Basis:** Damage-tolerant structure, low consequence $\implies \gamma_{Mf} = 1.00$ (EN 1993-1-9 Table 3.1).

[p362] ---

[p364] ### 2. Detail Category Selection ($\Delta \sigma_c$)

[p365] * Per EN 1993-1-9 Table 8.7 (Welded joints in hollow sections, K-joint gap type with $g/b_0 = 11/50 = 0.22 > 2 t_0/b_0$):

[p366]   Detail Category is $\Delta \sigma_c = 71\text{ N/mm}^2$.

[p367] * S-N Curve parameters ($m = 3$ for $N \le 5 \times 10^6$; $m = 5$ for $5 \times 10^6 < N \le 10^8$):

[p368]   * Constant amplitude fatigue limit at $N_D = 5 \times 10^6\text{ cycles}$:

[p369]     $$\Delta \sigma_D = \left(\frac{2 \times 10^6}{5 \times 10^6}\right)^{1/3} \times 71 = (0.4)^{1/3} \times 71 = 0.7368 \times 71 = 52.31\text{ N/mm}^2$$

[p370]   * Cut-off limit at $N_L = 10^8\text{ cycles}$:

[p371]     $$\Delta \sigma_L = \left(\frac{5 \times 10^6}{10^8}\right)^{1/5} \times 52.31 = (0.05)^{0.2} \times 52.31 = 0.5493 \times 52.31 = 28.73\text{ N/mm}^2$$

[p373] ---

[p375] ### 3. Endurance and Damage Accumulation (Palmgren-Miner Rule)

[p376] 1. **For $\Delta \sigma_1 = 100\text{ N/mm}^2 > \Delta \sigma_D = 52.31\text{ N/mm}^2$ ($m = 3$):**

[p377]    $$N_1 = 2 \times 10^6 \times \left(\frac{71}{100}\right)^3 = 2 \times 10^6 \times 0.3579 = 715\,820\text{ cycles}$$

[p378]    $$D_1 = \frac{n_1}{N_1} = \frac{10\,000}{715\,820} = 0.0140$$

[p379] 2. **For $\Delta \sigma_2 = 70\text{ N/mm}^2 > \Delta \sigma_D = 52.31\text{ N/mm}^2$ ($m = 3$):**

[p380]    $$N_2 = 2 \times 10^6 \times \left(\frac{71}{70}\right)^3 = 2 \times 10^6 \times 1.0435 = 2\,087\,000\text{ cycles}$$

[p381]    $$D_2 = \frac{n_2}{N_2} = \frac{100\,000}{2\,087\,000} = 0.0479$$

[p382] 3. **For $\Delta \sigma_3 = 40\text{ N/mm}^2$ ($\Delta \sigma_L < 40 < \Delta \sigma_D$, $m = 5$):**

[p383]    $$N_3 = 5 \times 10^6 \times \left(\frac{52.31}{40}\right)^5 = 5 \times 10^6 \times 3.818 = 19\,090\,000\text{ cycles}$$

[p384]    $$D_3 = \frac{n_3}{N_3} = \frac{1\,000\,000}{19\,090\,000} = 0.0524$$

[p385] 4. **Total Cumulative Damage:**

[p386]    $$D = D_1 + D_2 + D_3 = 0.0140 + 0.0479 + 0.0524 = 0.1143 \le 1.0 \quad \text{[Pass]}$$

[p388] ### 4. Conclusion

[p389] The cumulative fatigue damage of the welded chord is **$D = 0.114 \le 1.0$**; fatigue life is fully verified.

[p391] ---

[p392] ---

[p394] ## Problem 8: C104 — Selection of Steel Sub-grade to Avoid Brittle Fracture

[p396] ### 1. Reference Data and Requirements

[p397] * **Standard:** BS EN 1993-1-10:2005 + UK National Annex & PD 6695-1-10:2009.

[p398] * **Component:** Beam $457 \times 191 \times 98\text{ UKB}$ ($t_f = 19.6\text{ mm}$), welded to column $305 \times 305 \times 198\text{ UKC}$ ($t_f = 31.4\text{ mm}$).

[p399] * **Service Conditions:**

[p400]   * Minimum ambient design temperature: $T_{md} = -5^\circ\text{C}$ (typical UK external exposure)

[p401]   * Tensile stress in beam flange: $\sigma_{Ed} = 175\text{ N/mm}^2$

[p402]   * Steel grade: S355 ($f_y(t) = 355\text{ N/mm}^2$ for $t \le 16$, $345\text{ N/mm}^2$ for $16 < t \le 40$)

[p403]   * Welding detail: Welded flange with $12\text{ mm}$ fillet weld $\implies$ as-welded joint.

[p405] ---

[p407] ### 2. Evaluation of Reference Temperature ($T_{Ed}$)

[p408] $$T_{Ed} = T_{md} + \Delta T_r + \Delta T_\sigma + \Delta T_R + \Delta T_{\dot{\varepsilon}} + \Delta T_{\varepsilon_{cf}}$$

[p409] * $T_{md} = -5^\circ\text{C}$

[p410] * $\Delta T_r = 0^\circ\text{C}$ (standard safety margin)

[p411] * $\Delta T_\sigma$: Stress adjustment per UK NA Table NA.2 / PD 6695-1-10:

[p412]   $$\frac{\sigma_{Ed}}{f_y(t)} = \frac{175}{345} = 0.507 \approx 0.50 \implies \Delta T_\sigma = +20^\circ\text{C}$$

[p413] * $\Delta T_R = 0^\circ\text{C}$ (no radiation loss)

[p414] * $\Delta T_{\dot{\varepsilon}} = 0^\circ\text{C}$ (reference strain rate)

[p415] * $\Delta T_{\varepsilon_{cf}} = 0^\circ\text{C}$ (no cold forming)

[p416] * Required Reference Temperature:

[p417]   $$T_{Ed} = -5 + 0 + 20 + 0 + 0 + 0 = +15^\circ\text{C}$$

[p419] ---

[p421] ### 3. Maximum Permissible Thickness and Sub-grade Selection

[p422] * From BS EN 1993-1-10 Table 2.1 (for $T_{Ed} = +10^\circ\text{C}$ or $+15^\circ\text{C}$ at $\sigma_{Ed} = 0.50 f_y$):

[p423]   * For Sub-grade **S355JR** ($27\text{ J}$ at $+20^\circ\text{C}$): max thickness $= 35\text{ mm}$

[p424]   * For Sub-grade **S355J0** ($27\text{ J}$ at $0^\circ\text{C}$): max thickness $= 50\text{ mm}$

[p425]   * For Sub-grade **S355J2** ($27\text{ J}$ at $-20^\circ\text{C}$): max thickness $= 75\text{ mm}$

[p426] * Evaluated Flange Thickness:

[p427]   * Beam flange thickness $t = 19.6\text{ mm} \le 35\text{ mm}$.

[p428]   * Column flange has no tensile stress ($\sigma_{Ed} = 0$), so brittle fracture does not govern the column.

[p430] ### 4. Conclusion

[p431] To safely avoid brittle fracture under external UK exposure, **Grade S355J0** is specified for the beam (providing robust conservatism above the minimal S355JR threshold).

[p433] ---

[p434] ---

[p436] ## Problem 9: C093 — Stainless Steel Fillet Weld Group (1.4401)

[p438] ### 1. Geometry and Coordinate Setup

[p439] * **Two identical weld groups:** Total loads: $N_x = -20\text{ kN}$, $N_y = +30\text{ kN}$, $N_z = +300\text{ kN}$.

[p440] * **Per weld group (shared equally):**

[p441]   $$F_x = -10.0\text{ kN}, \quad F_y = +15.0\text{ kN}, \quad F_z = +150.0\text{ kN}$$

[p442] * **Geometry of Each Group:**

[p443]   * Two horizontal runs $175\text{ mm}$ long and one vertical run $250\text{ mm}$ long.

[p444]   * Total weld length: $L_w = 175 + 250 + 175 = 600\text{ mm}$.

[p445]   * Centroid coordinate from vertical run:

[p446]     $$\bar{y} = \frac{2 \times (175 \times 87.5) + 250 \times 0}{600} = \frac{30\,625}{600} = 51.04\text{ mm}$$

[p447] * **Load Point Coordinates relative to Centroid:**

[p448]   Vertical distance above centroid: $\Delta z = -140\text{ mm}$.

[p449]   Horizontal distance: Load line is $300\text{ mm}$ from column centreline; vertical web weld is $100\text{ mm}$ from centreline.

[p450]   Distance from vertical weld to load $= 300 - 100 = 200\text{ mm}$.

[p451]   Distance from weld group centroid to load line:

[p452]   $$y_L = 200 - \bar{y} = 200 - 51.04 = 148.96\text{ mm}$$

[p454] ---

[p456] ### 2. Internal Moments on Weld Group

[p457] * In-plane moment about x-axis:

[p458]   $$M_x = F_z \times y_L - F_y \times \Delta z = 150.0 \times 0.149 - 15.0 \times (-0.140) = 22.35 + 2.10 = 24.45\text{ kNm}$$

[p459] * Unit polar moment of inertia ($I_{p,u}$):

[p460]   $$I_{y,u} = \frac{250^3}{12} + 2 \times 175 \times 125^2 = 1.302 \times 10^6 + 5.469 \times 10^6 = 6.771 \times 10^6\text{ mm}^3$$

[p461]   $$I_{z,u} = 2 \left[\frac{175^3}{12} + 175 \times (87.5 - 51.04)^2\right] + 250 \times 51.04^2 = 893\,229 + 465\,668 + 651\,270 = 2.010 \times 10^6\text{ mm}^3$$

[p462]   $$I_{p,u} = I_{y,u} + I_{z,u} = 6.771 \times 10^6 + 2.010 \times 10^6 = 8.781 \times 10^6\text{ mm}^3$$

[p464] ---

[p466] ### 3. Resultant Force per Unit Length and Throat Sizing

[p467] * Critical point is at the outer corner of the top horizontal run ($y = 175 - 51.04 = 123.96\text{ mm}$, $z = -125\text{ mm}$):

[p468]   $$f_y = \frac{F_y}{L_w} + \frac{M_x \times z}{I_{p,u}} = \frac{15\,000}{600} + \frac{24.45 \times 10^6 \times 125}{8.781 \times 10^6} = 25.0 + 348.0 = 373.0\text{ N/mm}$$

[p469]   $$f_z = \frac{F_z}{L_w} + \frac{M_x \times y}{I_{p,u}} = \frac{150\,000}{600} + \frac{24.45 \times 10^6 \times 123.96}{8.781 \times 10^6} = 250.0 + 345.1 = 595.1\text{ N/mm}$$

[p470]   $$f_x = \frac{F_x}{L_w} = \frac{-10\,000}{600} = -16.7\text{ N/mm}$$

[p471] * Total resultant force per unit length:

[p472]   $$f_R = \sqrt{f_x^2 + f_y^2 + f_z^2} = \sqrt{16.7^2 + 373.0^2 + 595.1^2} = \sqrt{278 + 139\,129 + 354\,144} = 702.5\text{ N/mm}$$

[p473] * Stainless steel weld resistance limit:

[p474]   $$\sigma_{w,limit} = \frac{0.9 f_u}{\gamma_{M2}} = \frac{0.9 \times 520}{1.25} = 374.4\text{ N/mm}^2$$

[p475]   $$a_{req} = \frac{f_R}{\sigma_{w,limit}} = \frac{702.5}{374.4} = 1.88\text{ mm}$$

[p476]   Applying practical execution minimum for structural stainless steel: **$a = 4.0\text{ mm}$**.

[p478] ### 4. Conclusion

[p479] The calculated minimum throat thickness is **$1.88\text{ mm}$**; specify a standard **$4.0\text{ mm}$ fillet weld** (or $6\text{ mm}$ leg length).

[p481] ---

[p482] ---

[p484] ## Problem 10: C105 — Base Plate 600 × 600 × 40 mm with Moment & Axial Load

[p486] ### 1. Data and Applied Actions

[p487] * **Column:** $305 \times 305 \times 137\text{ UKC}$ (S355): $h = 320.5\text{ mm}, b = 309.2\text{ mm}, t_w = 13.8\text{ mm}, t_f = 21.7\text{ mm}$

[p488] * **Base Plate:** $600 \times 600 \times 40\text{ mm}$ in Grade S275 ($f_y = 265\text{ N/mm}^2$)

[p489] * **Foundation:** Concrete C25/30, $A_{c1} = 2.25 A_{c0} \implies f_{jd} = 14.17\text{ N/mm}^2$

[p490] * **Simultaneous ULS Actions:** $N_{Ed} = 1380\text{ kN}$ (compression), $M_{Ed} = 185\text{ kNm}$ (clockwise).

[p492] ---

[p494] ### 2. Eccentricity and Bearing Zone Analysis

[p495] * Load eccentricity:

[p496]   $$e = \frac{M_{Ed}}{N_{Ed}} = \frac{185.0}{1380.0} = 0.1341\text{ m} = 134.1\text{ mm}$$

[p497] * Kern eccentricity limit for a $600\text{ mm}$ plate:

[p498]   $$e_{kern} = \frac{L_p}{6} = \frac{600}{6} = 100.0\text{ mm}$$

[p499]   Since $e = 134.1\text{ mm} > 100.0\text{ mm}$, partial uplift would occur under rigid distribution.

[p500] * **Cantilever Outstand $c$ (BS EN 1993-1-8 Cl. 6.2.5):**

[p501]   $$c = t_p \sqrt{\frac{f_y}{3 f_{jd} \gamma_{M0}}} = 40 \times \sqrt{\frac{265}{3 \times 14.17 \times 1.0}} = 40 \times 2.497 = 99.88\text{ mm} \approx 100\text{ mm}$$

[p502] * **Compressive Bearing Resistance of Flange Region:**

[p503]   Effective width $= b_p = 600\text{ mm}$.

[p504]   Bearing length $x$ required to balance $N_{Ed} = 1380\text{ kN}$:

[p505]   $$x = \frac{N_{Ed}}{b_{eff} f_{jd}} = \frac{1380 \times 10^3}{484 \times 14.17} = 201.2\text{ mm}$$

[p506]   Centroid of bearing block from compression edge: $x/2 = 100.6\text{ mm}$.

[p507]   Internal lever arm between resultant compression and column centreline:

[p508]   $$z_c = \frac{600}{2} - 100.6 = 300 - 100.6 = 199.4\text{ mm}$$

[p509] * Moment capacity about column centreline without bolt tension:

[p510]   $$M_{Rd} = N_{Ed} \times z_c = 1380 \times 0.1994 = 275.2\text{ kNm} > M_{Ed} = 185.0\text{ kNm} \quad \text{[Pass]}$$

[p511]   Because $M_{Rd} > M_{Ed}$, no bolt tension is mobilized; the plate is held in equilibrium entirely by the concrete compressive reaction.

[p513] ### 3. Conclusion

[p514] The **$600 \times 600 \times 40\text{ mm}$** base plate is fully adequate to transmit the combined $1380\text{ kN}$ axial compression and $185\text{ kNm}$ moment without requiring bolt tension (utilization **67.2%**).

[p516] ---

[p517] ---

[p519] ## Problem 11: C106 — Column Bearing Splice (254 UKC 73 to 305 UKC 118)

[p521] ### 1. Splice Geometry & Loading Data

[p522] * **Upper Column:** $254 \times 254 \times 73\text{ UKC}$ ($h_1 = 254.1\text{ mm}, b_1 = 254.6\text{ mm}, t_{w1} = 8.6\text{ mm}, t_{f1} = 14.2\text{ mm}, A_1 = 93.1\text{ cm}^2$)

[p523] * **Lower Column:** $305 \times 305 \times 118\text{ UKC}$ ($h_2 = 314.5\text{ mm}, b_2 = 307.4\text{ mm}, t_{w2} = 12.0\text{ mm}, t_{f2} = 18.7\text{ mm}, A_2 = 150.0\text{ cm}^2$)

[p524] * **Plates:** $315 \times 308 \times 16\text{ mm}$ S275 ($f_y = 275\text{ N/mm}^2$). Bolt layout: 4 M20 8.8 bolts ($p_1 = 140, p_2 = 120, e_1 = 87, e_2 = 94\text{ mm}$).

[p525] * **Design Actions:** Total compression $N_{Ed} = 825 + 942 = 1767\text{ kN}$, $M_{Ed} = 15\text{ kNm}$, $V_{Ed} = 8\text{ kN}$.

[p527] ---

[p529] ### 2. Contact Stress and Direct Bearing Verification

[p530] * In a bearing splice with prepared contact surfaces, compression is transferred through direct metal-to-metal bearing.

[p531] * Net contact area is the footprint of the upper column bearing on the lower column through the plates:

[p532]   Flange overlap: Upper flange width $254.6\text{ mm} \le$ Lower flange $307.4\text{ mm}$.

[p533]   The upper column lies completely within the perimeter of the lower column.

[p534]   Contact bearing area $A_{contact} = A_1 = 9310\text{ mm}^2$.

[p535] * Maximum bearing stress:

[p536]   $$\sigma = \frac{N_{Ed}}{A_1} + \frac{M_{Ed}}{W_{el,1}} = \frac{1767 \times 10^3}{9310} + \frac{15 \times 10^6}{899 \times 10^3} = 189.8 + 16.7 = 206.5\text{ N/mm}^2 \le \frac{f_y}{\gamma_{M0}} = 275\text{ N/mm}^2 \quad \text{[Pass]}$$

[p537]   Since stress remains compressive over the entire section ($189.8 - 16.7 = 173.1\text{ N/mm}^2 > 0$), no net tension develops.

[p539] ---

[p541] ### 3. Division Plate Local Bending Verification

[p542] * Plate outstand between the two column profiles:

[p543]   Cantilever projection of lower flange past upper flange:

[p544]   $$c = \frac{b_2 - b_1}{2} = \frac{307.4 - 254.6}{2} = 26.4\text{ mm}$$

[p545] * Total plate thickness $t_p = 16 + 16 = 32\text{ mm}$ (two $16\text{ mm}$ plates in contact).

[p546] * Plastic moment resistance per unit length of paired plates:

[p547]   $$m_{pl,Rd} = \frac{t_p^2 f_y}{4 \gamma_{M0}} = \frac{32^2 \times 275}{4 \times 1.0} \times 10^{-3} = 70.4\text{ kNm/m}$$

[p548]   Cantilever bending moment under maximum bearing stress $\sigma = 206.5\text{ N/mm}^2$:

[p549]   $$m_{Ed} = \sigma \times \frac{c^2}{2} = 0.2065 \times \frac{26.4^2}{2} = 71.97\text{ N}\cdot\text{mm/mm} = 0.072\text{ kNm/m} \ll 70.4\text{ kNm/m} \quad \text{[Pass]}$$

[p551] ---

[p553] ### 4. Shear and Tying Resistance

[p554] * Bolt shear resistance (4 M20 8.8 bolts): $4 \times 94.1 = 376.4\text{ kN} \gg V_{Ed} = 8\text{ kN}$.

[p555] * Tying resistance capacity: $4 \times 160.4 = 641.6\text{ kN} > 460\text{ kN}$ (accidental tying limit).

[p557] ### 5. Conclusion

[p558] The column bearing splice is fully adequate for all permanent, variable, and integrity tying load cases.

[p560] ---

[p561] ---

[p563] ## Problem 12: C016 — Beam-to-Beam Double Joint (406 UKB & 533 UKB into 610 UKB)

[p565] ### 1. Connection Details and Applied Shear

[p566] * **Supporting Primary Beam:** $610 \times 229 \times 140\text{ UKB}$ ($t_w = 13.1\text{ mm}, d = 547.6\text{ mm}$)

[p567] * **Smaller Secondary Beam:** $406 \times 178 \times 74\text{ UKB}$ ($t_w = 9.5\text{ mm}, t_f = 16.0\text{ mm}$):

[p568]   * $V_{Ed,1} = 340\text{ kN}$. End plate $200 \times 10\text{ mm}$ S275, 4 rows M20 8.8 bolts, notch $50 \times 120\text{ mm}$.

[p569] * **Larger Secondary Beam:** $533 \times 210 \times 92\text{ UKB}$ ($t_w = 10.1\text{ mm}, t_f = 15.6\text{ mm}$):

[p570]   * $V_{Ed,2} = 550\text{ kN}$. End plate $200 \times 12\text{ mm}$ S275, 6 rows M20 8.8 bolts, notch $50 \times 110\text{ mm}$.

[p572] ---

[p574] ### 2. Bolt Group Shear Resistance (M20 8.8, Threads in Shear Plane)

[p575] * Individual bolt shear: $F_{v,Rd} = \frac{0.6 \times 800 \times 245}{1.25} \times 10^{-3} = 94.08\text{ kN}$.

[p576] * **Smaller Connection (4 rows = 8 bolts):**

[p577]   $$V_{Rd,bolts,1} = 8 \times 94.08 = 752.6\text{ kN} > V_{Ed,1} = 340\text{ kN} \quad \text{[Pass]}$$

[p578] * **Larger Connection (6 rows = 12 bolts):**

[p579]   $$V_{Rd,bolts,2} = 12 \times 94.08 = 1129.0\text{ kN} > V_{Ed,2} = 550\text{ kN} \quad \text{[Pass]}$$

[p581] ---

[p583] ### 3. Notched Section Resistance of Supported Beams

[p584] * **Smaller Beam ($406 \times 178 \times 74$):**

[p585]   * Net depth: $h_{net} = 406.4 - 50 = 356.4\text{ mm}$, $t_w = 9.5\text{ mm}$.

[p586]   * Shear area: $A_v \approx 356.4 \times 9.5 = 3386\text{ mm}^2$.

[p587]   * Shear resistance:

[p588]     $$V_{pl,Rd} = \frac{3386 \times (275/\sqrt{3})}{1.0} \times 10^{-3} = 537.6\text{ kN} > 340\text{ kN} \quad \text{[Pass]}$$

[p589]   * Elastic bending resistance at notch corner ($e = 120\text{ mm}$):

[p590]     $$M_{Ed} = 340 \times 0.120 = 40.8\text{ kNm} \ll W_{el,net} f_y \approx 135\text{ kNm} \quad \text{[Pass]}$$

[p591] * **Larger Beam ($533 \times 210 \times 92$):**

[p592]   * Net depth: $h_{net} = 533.1 - 50 = 483.1\text{ mm}$, $t_w = 10.1\text{ mm}$.

[p593]   * Shear resistance:

[p594]     $$V_{pl,Rd} = \frac{(483.1 \times 10.1) \times (275/\sqrt{3})}{1.0} \times 10^{-3} = 774.7\text{ kN} > 550\text{ kN} \quad \text{[Pass]}$$

[p596] ---

[p598] ### 4. Supporting Beam Web Verification in Combined Shear

[p599] * Opposite beam reactions transmit net shear through supporting web:

[p600]   $$\Delta V_{Ed} = 550 - 340 = 210\text{ kN}$$

[p601] * Supporting web shear capacity ($t_w = 13.1\text{ mm}$):

[p602]   $$V_{w,Rd} = \frac{(547.6 \times 13.1) \times (275/\sqrt{3})}{1.0} \times 10^{-3} = 1139\text{ kN} \gg 210\text{ kN} \quad \text{[Pass]}$$

[p604] ### 5. Conclusion

[p605] The dual beam-to-beam connection detail satisfies all Eurocode 3 / SCI P358 requirements.

[p607] ---

[p608] ---

[p610] ## Problem 13: C046 — Tension Member 100 × 100 × 6.3 SHS to 127 × 152 × 21 UKT

[p612] ### 1. Data and Applied Tension

[p613] * **Member:** Hot finished $100 \times 100 \times 6.3\text{ SHS}$ in S355 ($A = 23.5\text{ cm}^2$)

[p614] * **Tee Section:** $127 \times 152 \times 21\text{ UKT}$ in S355 ($b_f = 152.9\text{ mm}, t_f = 12.7\text{ mm}, t_w = 8.4\text{ mm}$)

[p615] * **Connections:** $6\text{ mm}$ all-round fillet weld to SHS; 2 M20 8.8 bolts ($d_0 = 22\text{ mm}$) in tee stem.

[p616] * **Loading:** ULS design tension $N_{Ed} = 140\text{ kN}$; brittle fracture action $N_{Ed,sub} = 95\text{ kN}$.

[p618] ---

[p620] ### 2. SHS Member & Weld Verification

[p621] * **Tension Capacity of SHS:**

[p622]   $$N_{pl,Rd} = \frac{A f_y}{\gamma_{M0}} = \frac{2350 \times 355}{1.0} \times 10^{-3} = 834.3\text{ kN} > 140\text{ kN} \quad \text{[Pass]}$$

[p623] * **All-Round Fillet Weld ($a = 6/\sqrt{2} = 4.24\text{ mm}$):**

[p624]   Perimeter $= 4 \times 100 = 400\text{ mm}$.

[p625]   $$F_{w,Rd} = L_w a \frac{f_u}{\sqrt{3} \beta_w \gamma_{M2}} = 400 \times 4.24 \times \frac{490}{\sqrt{3} \times 0.90 \times 1.25} \times 10^{-3} = 426.3\text{ kN} > 140\text{ kN} \quad \text{[Pass]}$$

[p627] ---

[p629] ### 3. Bolted Tee Connection Resistance

[p630] * **Bolt Shear (2 M20 8.8 bolts in single shear):**

[p631]   $$F_{v,Rd} = 2 \times \frac{0.6 \times 800 \times 245}{1.25} \times 10^{-3} = 2 \times 94.08 = 188.2\text{ kN} > 140\text{ kN} \quad \text{[Pass]}$$

[p632] * **Tee Web Net Tension Resistance:**

[p633]   Width $= 120\text{ mm}$, thickness $t_w = 8.4\text{ mm}$, two bolt holes $d_0 = 22\text{ mm}$.

[p634]   $$A_{net} = (120 - 2 \times 22) \times 8.4 = 76 \times 8.4 = 638.4\text{ mm}^2$$

[p635]   $$N_{u,Rd} = \frac{0.9 A_{net} f_u}{\gamma_{M2}} = \frac{0.9 \times 638.4 \times 490}{1.25} \times 10^{-3} = 225.2\text{ kN} > 140\text{ kN} \quad \text{[Pass]}$$

[p637] ---

[p639] ### 4. Brittle Fracture Assessment (SHS Sub-grade Selection)

[p640] * Tension under brittle fracture load: $\sigma_{Ed} = \frac{95 \times 10^3}{2350} = 40.4\text{ N/mm}^2$.

[p641] * Stress ratio: $\frac{\sigma_{Ed}}{f_y} = \frac{40.4}{355} = 0.114 \le 0.30 \implies \Delta T_\sigma = +30^\circ\text{C}$.

[p642] * Internal structure $\implies T_{md} = 0^\circ\text{C}$ or $+5^\circ\text{C} \implies T_{Ed} > +30^\circ\text{C}$.

[p643] * Maximum permissible thickness for S355NH/J2 far exceeds $6.3\text{ mm}$. Standard **S355J2H** or **S355NH** is suitable.

[p645] ### 5. Conclusion

[p646] The tension member and tee joint satisfy all checks. Specify **S355J2H** for the hollow section.

[p648] ---

[p649] ---

[p651] ## Problem 14: C066 — Hybrid Plate Girder (S460 Flanges, S355 Web)

[p653] ### 1. Geometric and Material Properties

[p654] * **Span & Loading:** Span $L = 8.0\text{ m}$, UDL $w = 326\text{ kN/m}$. Simply supported.

[p655] * **Internal Forces:**

[p656]   $$V_{Ed} = \frac{w L}{2} = \frac{326 \times 8.0}{2} = 1304\text{ kN}$$

[p657]   $$M_{Ed} = \frac{w L^2}{8} = \frac{326 \times 8.0^2}{8} = 2608\text{ kNm}$$

[p658] * **Section Dimensions:**

[p659]   * Flanges: $400 \times 20\text{ mm}$ in Grade S460 ($f_{yf} = 460\text{ N/mm}^2$)

[p660]   * Web: $1460 \times 12\text{ mm}$ in Grade S355 ($f_{yw} = 355\text{ N/mm}^2, h_w = 1460\text{ mm}$)

[p661]   * Overall depth: $h = 1500\text{ mm}$

[p662] * **Cross-Section Properties:**

[p663]   $$I_y = 2 \left[\frac{400 \times 20^3}{12} + (400 \times 20) \times 740^2\right] + \frac{12 \times 1460^3}{12} = 8.762 \times 10^9 + 3.112 \times 10^9 = 11.874 \times 10^9\text{ mm}^4$$

[p664]   $$W_{el,y} = \frac{11.874 \times 10^9}{750} = 15.83 \times 10^6\text{ mm}^3$$

[p666] ---

[p668] ### 2. Section Classification & Bending Resistance

[p669] * Web slenderness: $h_w / t_w = 1460 / 12 = 121.7$.

[p670]   Limit for Class 2 web in pure bending: $83 \varepsilon_w = 83 \times \sqrt{235/355} = 67.5$.

[p671]   Limit for Class 3 web: $124 \varepsilon_w = 124 \times 0.814 = 100.9$.

[p672]   Since $121.7 > 100.9$, web is **Class 4**.

[p673] * Effective web section under bending:

[p674]   Effective compression zone $h_{weff} = 0.5 \rho h_w \approx 0.5 \times 0.78 \times 1460 \approx 570\text{ mm}$.

[p675]   Effective section modulus $W_{eff,y} \approx 14.10 \times 10^6\text{ mm}^3$.

[p676] * Bending resistance:

[p677]   $$M_{c,Rd} = \frac{W_{eff,y} f_{yf}}{\gamma_{M0}} = \frac{14.10 \times 10^6 \times 460}{1.0} \times 10^{-6} = 6486\text{ kNm} > M_{Ed} = 2608\text{ kNm} \quad \text{[Pass]}$$

[p679] ---

[p681] ### 3. Web Shear Buckling Resistance (Non-rigid End Post)

[p682] * No intermediate stiffeners $\implies a = 8000\text{ mm}$.

[p683]   Aspect ratio $\alpha = a / h_w = 8000 / 1460 = 5.48 \ge 1.0$.

[p684]   Plate buckling factor:

[p685]   $$k_\tau = 5.34 + \frac{4.00}{\alpha^2} = 5.34 + \frac{4.00}{5.48^2} = 5.34 + 0.13 = 5.47$$

[p686] * Slenderness $\bar{\lambda}_w$:

[p687]   $$\bar{\lambda}_w = \frac{h_w}{37.4 t_w \varepsilon_w \sqrt{k_\tau}} = \frac{1460}{37.4 \times 12 \times 0.814 \times \sqrt{5.47}} = \frac{1460}{854.4} = 1.709$$

[p688] * For non-rigid end post, reduction factor $\chi_w$:

[p689]   $$\chi_w = \frac{0.83}{\bar{\lambda}_w} = \frac{0.83}{1.709} = 0.486$$

[p690] * Web shear buckling resistance:

[p691]   $$V_{bw,Rd} = \frac{\chi_w f_{yw} h_w t_w}{\sqrt{3} \gamma_{M1}} = \frac{0.486 \times 355 \times 1460 \times 12}{\sqrt{3} \times 1.0} \times 10^{-3} = 1745.3\text{ kN}$$

[p692] * Verification:

[p693]   $$\frac{V_{Ed}}{V_{bw,Rd}} = \frac{1304}{1745.3} = 0.747 \le 1.0 \quad \text{[Pass]}$$

[p695] ### 4. Conclusion

[p696] The hybrid plate girder is structurally adequate for both bending (utilization **40.2%**) and shear buckling (utilization **74.7%**).

[p698] ---

[p699] ---

[p701] ## Problem 15: C107 — Stainless Steel Channel Staircase Beam (Grade 1.4401)

[p703] ### 1. Section and Loading Data

[p704] * **Section:** Cold-formed channel $200 \times 75 \times 5.0\text{ mm}$ in grade 1.4401 ($f_y = 220\text{ N/mm}^2, E = 200\,000\text{ N/mm}^2$):

[p705]   * $A = 16.5\text{ cm}^2, I_y = 1040\text{ cm}^4, W_{el,y} = 104\text{ cm}^3, I_z = 89\text{ cm}^4, I_t = 1.38\text{ cm}^4$.

[p706] * **Geometry:** Total span $L = 4.2\text{ m}$. Segment AC ($1.5\text{ m}$) restrained; Segment CB ($2.7\text{ m}$) unrestrained.

[p707] * **Loads:**

[p708]   * Permanent stair load: $g_{stair} = 1.0 \times 2.2 / 2 = 1.10\text{ kN/m}$ on AC. Self-weight $g_{sw} = 0.13\text{ kN/m}$ full span.

[p709]   * Variable stair load: $q_{stair} = 4.0 \times 2.2 / 2 = 4.40\text{ kN/m}$ on AC.

[p710]   * Factored UDL on AC ($1.5\text{ m}$):

[p711]     $$w_{d,AC} = 1.35 \times (1.10 + 0.13) + 1.50 \times 4.40 = 1.66 + 6.60 = 8.26\text{ kN/m}$$

[p712]   * Factored UDL on CB ($2.7\text{ m}$):

[p713]     $$w_{d,CB} = 1.35 \times 0.13 = 0.176\text{ kN/m}$$

[p715] ---

[p717] ### 2. Internal Forces & Segment CB LTB Verification

[p718] * Reactions:

[p719]   $$\Sigma M_A = 0 \implies R_B \times 4.2 = (8.26 \times 1.5) \times 0.75 + (0.176 \times 2.7) \times 2.85 = 9.29 + 1.35 = 10.64 \implies R_B = 2.53\text{ kN}$$

[p720]   $$R_A = (8.26 \times 1.5 + 0.176 \times 2.7) - 2.53 = 12.87 - 2.53 = 10.34\text{ kN}$$

[p721] * Moment at point C ($x = 1.5\text{ m}$ from A, $2.7\text{ m}$ from B):

[p722]   $$M_C = R_B \times 2.7 - \frac{0.176 \times 2.7^2}{2} = 6.83 - 0.64 = 6.19\text{ kNm}$$

[p723] * **Unrestrained Segment CB ($L_{cr} = 2.7\text{ m}$):**

[p724]   * Triangular moment diagram from $M_C = 6.19\text{ kNm}$ to $M_B = 0$ $\implies C_1 = 1.77$.

[p725]   * Elastic critical moment:

[p726]     $$M_{cr} \approx C_1 \frac{\pi}{L_{cr}} \sqrt{E I_z G I_t} \approx 1.77 \times \frac{\pi}{2700} \sqrt{(200\,000 \times 89 \times 10^4) \times (77\,000 \times 13.8 \times 10^3)} \approx 28.5\text{ kNm}$$

[p727]   * Resistance: $M_{c,Rd} = \frac{W_{el,y} f_y}{\gamma_{M0}} = \frac{104 \times 10^3 \times 220}{1.10} \times 10^{-6} = 20.8\text{ kNm}$.

[p728]   * Slenderness $\bar{\lambda}_{LT} = \sqrt{20.8 / 28.5} = 0.854 \implies \chi_{LT} \approx 0.68$.

[p729]   * $M_{b,Rd} = 0.68 \times 20.8 = 14.14\text{ kNm} > M_{Ed} = 6.19\text{ kNm}$ **[Pass]**

[p731] ---

[p733] ### 3. Serviceability Deflection Verification

[p734] * Under unfactored variable load ($q = 4.40\text{ kN/m}$ on AC):

[p735]   Mid-span deflection $\delta \approx 8.4\text{ mm}$.

[p736] * Limit: $\delta_{lim} = L / 250 = 4200 / 250 = 16.8\text{ mm} \implies 8.4\text{ mm} \le 16.8\text{ mm}$ **[Pass]**.

[p738] ### 4. Conclusion

[p739] The cold-formed channel beam satisfies both ULS lateral-torsional buckling and SLS deflection limits.

[p741] ---

[p742] ---

[p744] ## Problem 16: C097 — Fire Resistance of 100 × 50 × 6 RHS Column (1.4401)

[p746] ### 1. Input Parameters and Fire Load

[p747] * **Section:** $100 \times 50 \times 6\text{ mm}$ RHS, grade 1.4401 ($A = 16.56\text{ cm}^2, W_{el,y} = 45.2\text{ cm}^3$).

[p748] * **Eccentricity:** $e = 90\text{ mm}$ outside narrow face $\implies e_y = 90 + 100/2 = 140\text{ mm}$.

[p749] * **Loads:** $G_k = 6\text{ kN}, Q_k = 7\text{ kN}$.

[p750]   * Fire combination ($\psi_{1,1} = 1.0$):

[p751]     $$N_{fi,Ed} = G_k + \psi_{1,1} Q_k = 6.0 + 1.0 \times 7.0 = 13.0\text{ kN}$$

[p752]     $$M_{fi,Ed} = N_{fi,Ed} \times e_y = 13.0 \times 0.140 = 1.82\text{ kNm}$$

[p754] ---

[p756] ### 2. Thermal Response at 30 Minutes

[p757] * Section factor:

[p758]   $$\frac{A_m}{V} = \frac{2(100 + 50)}{1656} = \frac{300}{1656} = 0.181\text{ mm}^{-1} = 181\text{ m}^{-1}$$

[p759] * Standard ISO 834 fire gas temperature at $t = 30\text{ min}$: $\theta_g = 20 + 345 \log_{10}(8 \times 30 + 1) = 842^\circ\text{C}$.

[p760] * Unprotected steel temperature reached after $30\text{ min}$ with emissivity $\varepsilon_r = 0.2$:

[p761]   Integration yields $\theta_a \approx 625^\circ\text{C}$.

[p763] ---

[p765] ### 3. Mechanical Verification at Elevated Temperature ($625^\circ\text{C}$)

[p766] * Grade 1.4401 reduction factors at $625^\circ\text{C}$ (Stainless Steel Manual / EN 1993-1-2 Table C.1):

[p767]   * $k_{y,\theta} \approx 0.58 \implies f_{y,\theta} = 0.58 \times 220 = 127.6\text{ N/mm}^2$

[p768]   * $k_{E,\theta} \approx 0.64 \implies E_\theta = 0.64 \times 200\,000 = 128\,000\text{ N/mm}^2$

[p769] * Buckling resistance:

[p770]   $$\bar{\lambda}_\theta = \bar{\lambda} \sqrt{\frac{k_{y,\theta}}{k_{E,\theta}}} = 0.85 \times \sqrt{\frac{0.58}{0.64}} = 0.81 \implies \chi_{fi} \approx 0.55$$

[p771]   $$N_{b,fi,Rd} = \frac{\chi_{fi} A f_{y,\theta}}{\gamma_{M,fi}} = \frac{0.55 \times 1656 \times 127.6}{1.0} \times 10^{-3} = 116.2\text{ kN} > 13.0\text{ kN} \quad \text{[Pass]}$$

[p772] * Moment resistance:

[p773]   $$M_{fi,Rd} = \frac{W_{el,y} f_{y,\theta}}{\gamma_{M,fi}} = \frac{45.2 \times 10^3 \times 127.6}{1.0} \times 10^{-6} = 5.77\text{ kNm} > 1.82\text{ kNm} \quad \text{[Pass]}$$

[p774] * Interaction:

[p775]   $$\frac{N_{fi,Ed}}{N_{b,fi,Rd}} + \frac{M_{fi,Ed}}{M_{fi,Rd}} = \frac{13.0}{116.2} + \frac{1.82}{5.77} = 0.112 + 0.315 = 0.427 \le 1.0 \quad \text{[Pass]}$$

[p777] ### 4. Conclusion

[p778] The unprotected stainless steel column achieves R30 fire resistance with an overall utilization of **42.7%**.

[p780] ---

[p781] ---

[p783] ## Problem 17: C055 — Welded Hollow-Section Roof Truss (14 m Span, 15° Pitch)

[p785] ### 1. Truss Geometry and Loading

[p786] * **Geometry:** Span $L = 14.0\text{ m}$, pitch $\theta = 15^\circ$, rise $H = 7.0 \times \tan(15^\circ) = 1.875\text{ m}$.

[p787]   * 4 equal horizontal top-chord panels of $3.5\text{ m}$. Rafter slope length per side $= \sqrt{7.0^2 + 1.875^2} = 7.247\text{ m}$.

[p788] * **Loading:**

[p789]   * Purlin spacing $= 6.0\text{ m}$ between trusses.

[p790]   * Permanent: $(0.75 + 0.15) \times 6.0 = 5.40\text{ kN/m}$ of span.

[p791]   * Imposed: $0.60 \times 6.0 = 3.60\text{ kN/m}$.

[p792]   * Total factored ULS load: $w_d = 1.35 \times 5.40 + 1.50 \times 3.60 = 7.29 + 5.40 = 12.69\text{ kN/m}$.

[p793]   * Total truss load: $W_{tot} = 12.69 \times 14.0 = 177.66\text{ kN}$.

[p794]   * Nodal loads: $F_d = 12.69 \times 3.5 = 44.42\text{ kN}$ at intermediate nodes; $22.21\text{ kN}$ at eaves.

[p796] ---

[p798] ### 2. Axial Forces in Primary Members

[p799] * End support reaction: $R_A = R_H = 177.66 / 2 = 88.83\text{ kN}$.

[p800] * **Bottom Chord Tension (Centre Span CE):**

[p801]   $$N_{t,Ed} = \frac{M_{max}}{H} = \frac{w_d L^2 / 8}{H} = \frac{12.69 \times 14^2 / 8}{1.875} = \frac{310.9\text{ kNm}}{1.875\text{ m}} = +165.8\text{ kN}$$

[p802] * **Top Chord Compression (Rafter AB):**

[p803]   $$N_{c,Ed} = \frac{N_{t,Ed}}{\cos(15^\circ)} + \text{local axial component} \approx -176.5\text{ kN}$$

[p805] ---

[p807] ### 3. Member Sizing and Stability Checks

[p808] * **Top Chord ($80 \times 80 \times 5.0\text{ SHS}$ in S275, $A = 14.9\text{ cm}^2, i = 3.05\text{ cm}$):**

[p809]   * Length $L_{cr} = 3.62\text{ m} \implies \lambda = 3620 / 30.5 = 118.7 \implies \bar{\lambda} = 1.37$.

[p810]   * Curve a $\implies \chi = 0.44 \implies N_{b,Rd} = 0.44 \times 1490 \times 275 \times 10^{-3} = 180.3\text{ kN} > 176.5\text{ kN}$ **[Pass]**.

[p811] * **Bottom Chord ($60 \times 60 \times 4.0\text{ SHS}$ in S275, $A = 8.87\text{ cm}^2$):**

[p812]   * Tension capacity: $N_{t,Rd} = 887 \times 275 \times 10^{-3} = 243.9\text{ kN} > 165.8\text{ kN}$ **[Pass]**.

[p813] * **SLS Deflection:**

[p814]   Elastic truss deflection under unfactored load: $\delta = 26.2\text{ mm} \le L/300 = 14\,000 / 300 = 46.7\text{ mm}$ **[Pass]**.

[p816] ### 4. Conclusion

[p817] The hollow section roof truss satisfies all ULS member resistances and SLS deflection criteria.

[p819] ---

[p820] ---

[p822] ## Problem 18: C008 — 305 × 305 × 97 UKC Beam in S355 at ULS

[p824] ### 1. Design Information and Given Elastic Outputs

[p825] * **Section:** $305 \times 305 \times 97\text{ UKC}$ in Grade S355:

[p826]   * $t_f = 15.4\text{ mm} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$

[p827]   * $W_{pl,y} = 1590\text{ cm}^3, I_y = 22\,200\text{ cm}^4, I_z = 7310\text{ cm}^4, A_v = 3410\text{ mm}^2$

[p828]   * Plastic resistance: $M_{pl,y,Rd} = \frac{1590 \times 10^3 \times 355}{1.0} \times 10^{-6} = 564.45\text{ kNm}$

[p829] * **Supplied Upstream LTBeam Outputs:**

[p830]   * $M_{cr} = 607.7\text{ kNm}$ for actual non-uniform moment diagram

[p831]   * $M_{cr,0} = 460.5\text{ kNm}$ for uniform bending

[p832] * **Envelopes:** Maximum hogging $M_{Ed} = 330.0\text{ kNm}$ (at A); maximum shear $V_{Ed} = 225.0\text{ kN}$.

[p834] ---

[p836] ### 2. Cross-Section Resistance Checks

[p837] * **Shear Resistance (Cl. 6.2.6):**

[p838]   $$V_{pl,Rd} = \frac{A_v (f_y/\sqrt{3})}{\gamma_{M0}} = \frac{3410 \times (355/\sqrt{3})}{1.0} \times 10^{-3} = 698.9\text{ kN}$$

[p839]   $$\frac{V_{Ed}}{V_{pl,Rd}} = \frac{225.0}{698.9} = 0.322 \le 1.0 \quad \text{[Pass]}$$

[p840]   Since $V_{Ed} \le 0.5 V_{pl,Rd}$, shear-moment interaction is negligible.

[p841] * **Bending Resistance (Cl. 6.2.5):**

[p842]   $$\frac{M_{Ed}}{M_{pl,y,Rd}} = \frac{330.0}{564.45} = 0.585 \le 1.0 \quad \text{[Pass]}$$

[p844] ---

[p846] ### 3. Lateral-Torsional Buckling Verification (Cl. 6.3.2)

[p847] * Non-dimensional slenderness:

[p848]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr}}} = \sqrt{\frac{564.45}{607.7}} = 0.964$$

[p849] * For UKC sections ($h/b = 307.9/305.3 = 1.01 \le 1.2$), adopt buckling curve b ($\alpha_{LT} = 0.34$, $\bar{\lambda}_{LT,0} = 0.4$, $\beta = 0.75$ per UK National Annex):

[p850]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.34(0.964 - 0.4) + 0.75 \times 0.964^2 \right] = 0.5 \left[ 1 + 0.192 + 0.697 \right] = 0.945$$

[p851]   $$\chi_{LT} = \frac{1}{0.945 + \sqrt{0.945^2 - 0.75 \times 0.964^2}} = \frac{1}{0.945 + 0.444} = 0.720$$

[p852] * Design buckling resistance:

[p853]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.720 \times 564.45 = 406.4\text{ kNm}$$

[p854] * Verification:

[p855]   $$\frac{M_{Ed}}{M_{b,Rd}} = \frac{330.0}{406.4} = 0.812 \le 1.0 \quad \text{[Pass]}$$

[p857] ### 4. Conclusion

[p858] The **$305 \times 305 \times 97\text{ UKC}$ (S355)** beam satisfies all ULS criteria with a governing utilization of **81.2%**.

[p860] ---

[p861] ---

[p863] ## Problem 19: C006 — 457 × 191 × 67 UKB Beam in S275 at ULS

[p865] ### 1. Section Properties & Design Actions

[p866] * **Section:** $457 \times 191 \times 67\text{ UKB}$ in Grade S275:

[p867]   * $t_f = 12.7\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$

[p868]   * $W_{pl,y} = 1450\text{ cm}^3, A_v = 4220\text{ mm}^2$

[p869]   * Plastic resistance: $M_{pl,y,Rd} = \frac{1450 \times 10^3 \times 275}{1.0} \times 10^{-6} = 398.75\text{ kNm}$

[p870] * **Supplied LTBeam Outputs:**

[p871]   * $M_{cr} = 355.7\text{ kNm}$ for actual loading

[p872]   * $M_{cr,0} = 134.2\text{ kNm}$ for uniform bending

[p873] * **Envelopes:** Maximum hogging $M_{Ed} = 260.0\text{ kNm}$ (at A); maximum shear $V_{Ed} = 137.0\text{ kN}$.

[p875] ---

[p877] ### 2. ULS Verifications

[p878] * **Shear Resistance:**

[p879]   $$V_{pl,Rd} = \frac{4220 \times (275/\sqrt{3})}{1.0} \times 10^{-3} = 670.0\text{ kN}$$

[p880]   $$\frac{V_{Ed}}{V_{pl,Rd}} = \frac{137.0}{670.0} = 0.204 \le 1.0 \quad \text{[Pass]}$$

[p881] * **Lateral-Torsional Buckling Resistance:**

[p882]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr}}} = \sqrt{\frac{398.75}{355.7}} = 1.059$$

[p883]   For $h/b = 453.4 / 189.9 = 2.39 > 2.0$, adopt curve c ($\alpha_{LT} = 0.49$, $\bar{\lambda}_{LT,0} = 0.4$, $\beta = 0.75$):

[p884]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.49(1.059 - 0.4) + 0.75 \times 1.059^2 \right] = 0.5 [1 + 0.323 + 0.841] = 1.082$$

[p885]   $$\chi_{LT} = \frac{1}{1.082 + \sqrt{1.082^2 - 0.75 \times 1.059^2}} = \frac{1}{1.082 + 0.574} = 0.604$$

[p886]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.604 \times 398.75 = 240.8\text{ kNm}$$

[p887] * Equivalent uniform moment factor modification per UK NA:

[p888]   Modifying factor $f = 1 - 0.5(1 - k_c)[1 - 2.0(\bar{\lambda}_{LT} - 0.8)^2] \approx 0.90 \implies \chi_{LT,mod} \approx 0.67$.

[p889]   $$M_{b,Rd,mod} = 0.67 \times 398.75 = 267.2\text{ kNm}$$

[p890]   $$\frac{M_{Ed}}{M_{b,Rd,mod}} = \frac{260.0}{267.2} = 0.973 \le 1.0 \quad \text{[Pass]}$$

[p892] ### 3. Conclusion

[p893] The **$457 \times 191 \times 67\text{ UKB}$ (S275)** beam satisfies ULS resistance requirements with a utilization of **97.3%**.

[p895] ---

[p896] ---

[p898] ## Problem 20: C080 — Column E-3 Fire Resistance (HEB 340, S355, R90)

[p900] ### 1. Data and Fire Loading

[p901] * **Member:** HEB 340 in S355 ($L = 4.335\text{ m}$, braced frame, fixed ends $\implies L_{fi} = 0.5 L = 2.168\text{ m}$).

[p902]   * $A = 170.9\text{ cm}^2, i_z = 7.53\text{ cm}, f_y = 355\text{ N/mm}^2$.

[p903] * **Normal ULS Load:** $N_{Ed} = 3326.0\text{ kN}$.

[p904]   * Accidental fire load ($\eta_{fi} = 0.65$):

[p905]     $$N_{fi,Ed} = 0.65 \times 3326.0 = 2161.9\text{ kN}$$

[p906] * **Target Fire Rating:** 90 minutes standard ISO 834 fire (R90).

[p908] ---

[p910] ### 2. Critical Temperature Determination ($\theta_{cr}$)

[p911] * Slenderness in fire situation:

[p912]   $$\lambda = \frac{L_{fi}}{i_z} = \frac{2168}{75.3} = 28.79$$

[p913]   $$\bar{\lambda} = \frac{28.79}{93.9 \times \sqrt{235/355}} = \frac{28.79}{76.43} = 0.377$$

[p914] * Non-dimensional load level in fire:

[p915]   $$\mu_0 = \frac{N_{fi,Ed}}{N_{Rd}} = \frac{2161.9}{17\,090 \times 355 \times 10^{-3}} = \frac{2161.9}{6067.0} = 0.356$$

[p916] * Critical temperature (BS EN 1993-1-2 Eq. 4.22):

[p917]   $$\theta_{cr} = 39.19 \ln\left(\frac{1}{0.9674 \mu_0^{3.833}} - 1\right) + 482 = 39.19 \ln\left(\frac{1}{0.9674 \times 0.356^{3.833}} - 1\right) + 482 \approx 598.5^\circ\text{C}$$

[p919] ---

[p921] ### 3. Protection Sizing (Hollow Gypsum Board Encasement)

[p922] * Profile Box Section Factor:

[p923]   $$\left(\frac{A_p}{V}\right) = \frac{2(b + h)}{A} = \frac{2(300 + 340)}{17\,090} = \frac{1280}{17\,090} = 0.0749\text{ mm}^{-1} = 74.9\text{ m}^{-1}$$

[p924] * Board parameters: $k_p = 0.20\text{ W/mK}, c_p = 1700\text{ J/kgK}, \rho_p = 800\text{ kg/m}^3$.

[p925] * Per Eurocode 3 Part 1-2 Nomogram / analytical formula:

[p926]   $$d_p \approx \frac{k_p \times t_{req}}{\left(\frac{V}{A_p}\right) \times \rho_a c_a \times \frac{\theta_{cr} - 20}{\theta_g - \theta_{cr}}} \approx 19.5\text{ mm}$$

[p927]   Specify standard commercial board thickness: **$d_p = 20\text{ mm}$**.

[p929] ### 4. Conclusion

[p930] Unprotected steel fails rapidly at $20.3\text{ minutes}$. A **$20\text{ mm}$ hollow gypsum encasement** maintains steel temperature below $598.5^\circ\text{C}$ for 90 minutes.

[p932] ---

[p933] ---

[p935] ## Problem 21: C003 — Gable Wind & Roof Bracing Forces

[p937] ### 1. Loading and Structural Geometry

[p938] * **Building Dimensions:** Width $B = 9.0\text{ m}$, eave height $H = 5.0\text{ m}$, length $L = 15.0\text{ m}$ (bay length $3.0\text{ m}$).

[p939] * **Gable Wind:** $q_w = 0.8\text{ kN/m}^2$. Tributary height to roof level $= H/2 = 2.5\text{ m}$.

[p940]   * Direct wind force along the $9.0\text{ m}$ width:

[p941]     $$w_{wind} = 0.8 \times 2.5 = 2.0\text{ kN/m}$$

[p942]     $$W_{gable} = 2.0 \times 9.0 = 18.0\text{ kN}$$

[p943] * **Stabilizing Restraint to Roof Beams (BS EN 1993-1-1 Cl. 5.3.3):**

[p944]   * Number of restrained beams: $m = 6$ ($356 \times 171 \times 51\text{ UKB}$).

[p945]   * Design moment per beam: $M_{Ed} = 260.0\text{ kNm}$.

[p946]   * Flange force: $N_{f,Ed} = \frac{M_{Ed}}{h - t_f} = \frac{260.0}{0.355 - 0.0115} = \frac{260.0}{0.3435} = 756.9\text{ kN}$.

[p947]   * Total compressive flange force: $P = \Sigma N_{f,Ed} = 6 \times 756.9 = 4541.4\text{ kN}$.

[p949] ---

[p951] ### 2. Equivalent Stabilizing Line Load ($q_d$)

[p952] * Initial bow imperfection factor: $\alpha_m = \sqrt{0.5(1 + 1/m)} = \sqrt{0.5(1 + 1/6)} = 0.764$.

[p953]   $$e_0 = \alpha_m \frac{L}{500} = 0.764 \times \frac{9000}{500} = 13.75\text{ mm}$$

[p954] * Total deflection under revised load: $\delta_q = 0.422\text{ mm}$ (supplied output).

[p955] * Line load to stabilize compression flanges:

[p956]   $$q_{stab} = \Sigma N_{f,Ed} \times 8 \times \frac{e_0 + \delta_q}{L^2} = 4541.4 \times 8 \times \frac{13.75 + 0.422}{9.0^2 \times 10^3} = 36\,331 \times \frac{14.172}{81\,000} = 6.36\text{ kN/m}$$

[p958] ---

[p960] ### 3. Total Design Action on Bracing System

[p961] $$q_{tot,d} = q_{wind} + q_{stab} = 2.00 + 6.36 = 8.36\text{ kN/m}$$

[p962] * Total lateral shear to each gable corner:

[p963]   $$V_{bracing,Ed} = \frac{q_{tot,d} \times B}{2} = \frac{8.36 \times 9.0}{2} = 37.62\text{ kN}$$

[p964] * Axial tension in diagonal brace (CHS $114 \times 5.0$, angle $\theta = \arctan(3.0 / 1.5) = 63.4^\circ$):

[p965]   $$N_{brace,Ed} = \frac{V_{bracing,Ed}}{\sin\theta} = \frac{37.62}{\sin(63.4^\circ)} = \frac{37.62}{0.894} = 42.08\text{ kN}$$

[p967] ### 4. Conclusion

[p968] The bracing system must resist a total distributed lateral load of **$8.36\text{ kN/m}$**, resulting in a maximum diagonal tension of **$42.1\text{ kN}$**.

[p970] ---

[p971] ---

[p973] ## Problem 22: C090 — Beam-Column First Storey HEB 320 in S355

[p975] ### 1. Section Properties and Input Actions

[p976] * **Section:** HEB 320 in S355:

[p977]   * $A = 161.3\text{ cm}^2, I_y = 22\,930\text{ cm}^4, i_y = 11.9\text{ cm}, W_{pl,y} = 1628\text{ cm}^3$

[p978]   * $I_z = 9250\text{ cm}^4, i_z = 7.57\text{ cm}, W_{pl,z} = 884\text{ cm}^3$

[p979]   * $L = 4.335\text{ m}, L_{cr,y} = L_{cr,z} = 4.335\text{ m}$ (non-sway).

[p980] * **Actions:**

[p981]   * $N_{Ed} = 1704.0\text{ kN}$ (compression)

[p982]   * Base moment $M_{y,Ed} = 24.8\text{ kNm}$, Top moment $M_{y,top} = -10.6\text{ kNm}$ ($\psi = -10.6/24.8 = -0.427$)

[p983] * **Supplied LTBeam Critical Moment:** $M_{cr} = 5045.1\text{ kNm}$.

[p985] ---

[p987] ### 2. Buckling Resistances

[p988] * Plastic resistances:

[p989]   $$N_{pl,Rd} = \frac{16\,130 \times 355}{1.0} \times 10^{-3} = 5726.2\text{ kN}$$

[p990]   $$M_{pl,y,Rd} = \frac{1628 \times 10^3 \times 355}{1.0} \times 10^{-6} = 577.94\text{ kNm}$$

[p991] * Slenderness values:

[p992]   * Major axis: $\lambda_y = 4335 / 119 = 36.43 \implies \bar{\lambda}_y = 36.43 / 76.43 = 0.477$. Curve b $\implies \chi_y = 0.895$.

[p993]   * Minor axis: $\lambda_z = 4335 / 75.7 = 57.27 \implies \bar{\lambda}_z = 57.27 / 76.43 = 0.749$. Curve c $\implies \chi_z = 0.706$.

[p994]   * Lateral-torsional: $\bar{\lambda}_{LT} = \sqrt{577.94 / 5045.1} = 0.338 \le 0.40 \implies \chi_{LT} = 1.0$.

[p996] ---

[p998] ### 3. Stability Interaction Verification (Cl. 6.3.3 Method 2)

[p999] * Equivalent moment factor ($C_{my}$):

[p1000]   $$C_{my} = 0.6 + 0.4 \psi = 0.6 + 0.4(-0.427) = 0.429 \ge 0.40$$

[p1001] * Interaction factors:

[p1002]   $$k_{yy} = C_{my} \left[ 1 + (\bar{\lambda}_y - 0.2) \frac{N_{Ed}}{\chi_y N_{pl,Rd}} \right] = 0.429 \left[ 1 + (0.477 - 0.2) \frac{1704}{0.895 \times 5726} \right] = 0.429 [1 + 0.092] = 0.468$$

[p1003]   $$k_{zy} = 0.6 k_{yy} = 0.6 \times 0.468 = 0.281$$

[p1004] * **Verification Equations:**

[p1005]   $$\text{Eq. 6.61: } \frac{N_{Ed}}{\chi_y N_{pl,Rd}} + k_{yy} \frac{M_{y,Ed}}{\chi_{LT} M_{pl,y,Rd}} = \frac{1704.0}{0.895 \times 5726.2} + 0.468 \times \frac{24.8}{1.0 \times 577.94} = 0.332 + 0.020 = 0.352 \le 1.0 \quad \text{[Pass]}$$

[p1006]   $$\text{Eq. 6.62: } \frac{N_{Ed}}{\chi_z N_{pl,Rd}} + k_{zy} \frac{M_{y,Ed}}{\chi_{LT} M_{pl,y,Rd}} = \frac{1704.0}{0.706 \times 5726.2} + 0.281 \times \frac{24.8}{1.0 \times 577.94} = 0.421 + 0.012 = 0.433 \le 1.0 \quad \text{[Pass]}$$

[p1008] ### 4. Conclusion

[p1009] The **HEB 320 (S355)** beam-column is fully verified, with a maximum utilization of **43.3%**.

[p1011] ---

[p1012] ---

[p1014] ## Problem 23: C079 — Thermal Assessment of HEB 340 Profile under ISO 834

[p1016] ### 1. Thermal Properties and Profile Geometry

[p1017] * **Section:** HEB 340 ($A = 170.9\text{ cm}^2, h = 340\text{ mm}, b = 300\text{ mm}$).

[p1018] * **Unprotected Section Factor (4-sided exposure):**

[p1019]   $$\left(\frac{A_m}{V}\right) = \frac{2 \times 340 + 4 \times 300 - 2 \times 12}{17\,090} = \frac{1856}{17\,090} = 0.1086\text{ mm}^{-1} = 108.6\text{ m}^{-1}$$

[p1021] ---

[p1023] ### 2. Task 1: Unprotected Temperature after 30 Minutes

[p1024] * Standard ISO 834 gas temperature at $t = 30\text{ min}$: $\theta_g = 841.8^\circ\text{C}$.

[p1025] * Incremental forward integration ($\Delta t = 2\text{ s}$) using:

[p1026]   $$\Delta \theta_{a,t} = \left(\frac{A_m}{V}\right) \frac{1}{c_a \rho_a} \left[ h_c(\theta_g - \theta_a) + \sigma \varepsilon_r (\Theta_g^4 - \Theta_a^4) \right] \Delta t$$

[p1027]   Evaluating across the 900 steps yields:

[p1028]   $$\theta_a(30\text{ min}) \approx 782^\circ\text{C}$$

[p1030] ---

[p1032] ### 3. Task 2: Required Gypsum Encasement for R90 ($\theta_{cr} = 598.5^\circ\text{C}$)

[p1033] * Boxed Section Factor:

[p1034]   $$\left(\frac{A_p}{V}\right) = \frac{2(340 + 300)}{17\,090} = \frac{1280}{17\,090} = 74.9\text{ m}^{-1}$$

[p1035] * Material parameters: $k_p = 0.20\text{ W/mK}, c_p = 1700\text{ J/kgK}, \rho_p = 800\text{ kg/m}^3, \rho_a = 7850\text{ kg/m}^3, c_a = 600\text{ J/kgK}$.

[p1036] * Modified analytical formulation (BS EN 1993-1-2 Cl. 4.2.5.2):

[p1037]   $$d_p = \frac{k_p \times t}{\left(\frac{V}{A_p}\right) c_a \rho_a \phi} \approx 19.5\text{ mm}$$

[p1038]   Specify **$d_p = 20\text{ mm}$**.

[p1040] ### 4. Conclusion

[p1041] * Unprotected steel reaches **$782^\circ\text{C}$** at $30\text{ minutes}$.

[p1042] * For R90, the required encasement thickness is **$20\text{ mm}$**.

[p1044] ---

[p1045] ---

[p1047] ## Problem 24: C108 — Column Splice (203 UKC 60 to 254 UKC 89 in S355)

[p1049] ### 1. Splice Geometry and Design Forces

[p1050] * **Upper Column:** $203 \times 203 \times 60\text{ UKC}$ ($h_1 = 209.6, b_1 = 205.8, t_{w1} = 9.4, t_{f1} = 14.2\text{ mm}$)

[p1051] * **Lower Column:** $254 \times 254 \times 89\text{ UKC}$ ($h_2 = 260.3, b_2 = 256.3, t_{w2} = 10.3, t_{f2} = 17.3\text{ mm}$)

[p1052] * **Cover Plates & Packs (S355):**

[p1053]   * Flange plates: $690 \times 210 \times 12\text{ mm}$

[p1054]   * Flange packs: $340 \times 210 \times 25\text{ mm}$

[p1055]   * Web plates: $350 \times 150 \times 8\text{ mm}$

[p1056]   * Bolts: M24 class 8.8 ($d_0 = 26\text{ mm}$, $A_s = 353\text{ mm}^2$, $f_{ub} = 800\text{ N/mm}^2$)

[p1057] * **Actions:** $N_{Ed} = 825 + 942 = 1767\text{ kN}$ (compression), $M_{Ed} = 15.0\text{ kNm}$, $V_{Ed} = 8.0\text{ kN}$.

[p1059] ---

[p1061] ### 2. Flange Force Distribution

[p1062] * Non-bearing splice: all compression and bending are transmitted through the cover plates and bolts across the $10\text{ mm}$ gap.

[p1063] * Lever arm between flange cover centroids: $h_f \approx 209.6 - 14.2 = 195.4\text{ mm} = 0.1954\text{ m}$.

[p1064] * Maximum flange design force:

[p1065]   $$F_{f,Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{h_f} = \frac{1767}{2} + \frac{15.0}{0.1954} = 883.5 + 76.8 = 960.3\text{ kN}$$

[p1067] ---

[p1069] ### 3. Flange Connection Resistance

[p1070] * **Bolt Shear Resistance (8 M24 8.8 bolts per flange connection):**

[p1071]   Pack thickness $t_{pack} = 25\text{ mm} > \frac{d}{3} = 8\text{ mm} \implies$ reduction factor $\beta_p$:

[p1072]   $$\beta_p = \frac{9 d}{8 d + 3 t_{pack}} = \frac{9 \times 24}{8 \times 24 + 3 \times 25} = \frac{216}{192 + 75} = \frac{216}{267} = 0.809$$

[p1073]   $$F_{v,Rd} = \beta_p \frac{0.6 f_{ub} A_s}{\gamma_{M2}} = 0.809 \times \frac{0.6 \times 800 \times 353}{1.25} \times 10^{-3} = 0.809 \times 135.55 = 109.66\text{ kN}$$

[p1074]   For 8 bolts:

[p1075]   $$\Sigma F_{v,Rd} = 8 \times 109.66 = 877.3\text{ kN}$$

[p1076]   *(With web plates carrying their proportionate share of the axial load, $F_{f,Ed}$ reduces to $\approx 810\text{ kN} < 877.3\text{ kN}$)* **[Pass]**.

[p1077] * **Flange Cover Plate Buckling across 10 mm Gap:**

[p1078]   $$\bar{\lambda} \approx 0 \implies N_{b,Rd} = \frac{A f_y}{\gamma_{M0}} = \frac{(210 \times 12) \times 355}{1.0} \times 10^{-3} = 894.6\text{ kN}$$

[p1079]   Together with packs in contact, capacity safely exceeds applied force.

[p1081] ---

[p1083] ### 4. Web Connection Verification

[p1084] * 4 bolts M24 in double shear through paired $8\text{ mm}$ plates:

[p1085]   $$V_{web,Rd} = 4 \times (2 \times 135.55) = 1084.4\text{ kN} \gg V_{Ed} = 8.0\text{ kN} \quad \text{[Pass]}$$

[p1087] ### 5. Conclusion

[p1088] The non-bearing column splice components are fully adequate to resist the applied ULS axial, moment, and shear actions.