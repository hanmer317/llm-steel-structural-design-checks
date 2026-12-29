[p1] # Eurocode 3 Structural Design Verifications (BS EN 1993-1-1 / BS EN 1993-1-8 & UK National Annex)

[p3] ---

[p5] # SECTION 1: BEAMS (BM1 – BM5)

[p7] ---

[p9] ## Benchmark BM1: 457 × 191 × 67 UKB Beam with Floor Deck Restraints

[p11] ### 1. Design Data & Section Properties

[p12] - **Section**: $457 \times 191 \times 67\text{ UKB}$, Grade S275

[p13] - **Span**: $L = 7.20\text{ m}$, simply supported

[p14] - **Restraint**: Top (compression) flange restrained laterally by floor deck at $600\text{ mm}$ centres ($L_c = 600\text{ mm}$)

[p15] - **Design Actions (ULS)**:

[p16]   - Mid-span bending moment: $M_{y,Ed} = 330.0\text{ kNm}$

[p17]   - Support vertical shear: $V_{z,Ed} = 185.0\text{ kN}$

[p18] - **Partial Safety Factors** [BS EN 1993-1-1 NA.2.20]: $\gamma_{M0} = 1.00$, $\gamma_{M1} = 1.00$

[p19] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p20]   - For $t \le 16\text{ mm}$: $f_y = 275\text{ N/mm}^2$, $E = 210\,000\text{ N/mm}^2$, $\varepsilon = \sqrt{235/275} = 0.924$

[p21] - **Geometric Properties** [SCI P363]:

[p22]   - Depth $h = 453.4\text{ mm}$, Width $b = 189.9\text{ mm}$, Web thickness $t_w = 8.5\text{ mm}$

[p23]   - Flange thickness $t_f = 12.7\text{ mm}$, Root radius $r = 10.2\text{ mm}$, Flat depth $d = 407.6\text{ mm}$

[p24]   - Area $A = 85.5\text{ cm}^2 = 8550\text{ mm}^2$, Minor radius of gyration $i_z = 4.12\text{ cm} = 41.2\text{ mm}$

[p25]   - Plastic modulus $W_{pl,y} = 1450\text{ cm}^3 = 1.450 \times 10^6\text{ mm}^3$

[p27] ---

[p29] ### 2. Cross-Section Classification [BS EN 1993-1-1 Table 5.2]

[p30] - **Outstand of compression flange**:

[p31]   $$c = \frac{b - t_w - 2r}{2} = \frac{189.9 - 8.5 - 2(10.2)}{2} = 80.5\text{ mm}$$

[p32]   $$\frac{c}{t_f} = \frac{80.5}{12.7} = 6.34 \le 9\varepsilon = 9(0.924) = 8.32 \implies \mathbf{Class\ 1}$$

[p33] - **Web in pure bending**:

[p34]   $$\frac{d}{t_w} = \frac{407.6}{8.5} = 47.95 \le 72\varepsilon = 72(0.924) = 66.53 \implies \mathbf{Class\ 1}$$

[p35] $$\therefore \text{Cross-section is } \mathbf{Class\ 1}.$$

[p37] ---

[p39] ### 3. Shear Resistance Verification [BS EN 1993-1-1 Cl 6.2.6]

[p40] - **Shear Area** $A_v$ [Cl 6.2.6(3)a]:

[p41]   $$A_v = A - 2b\,t_f + (t_w + 2r)t_f = 8550 - 2(189.9)(12.7) + (8.5 + 20.4)(12.7) = 4093.5\text{ mm}^2$$

[p42]   Check limit: $\eta h_w t_w = 1.0 \times (453.4 - 2 \times 12.7) \times 8.5 = 3638\text{ mm}^2 < 4093.5\text{ mm}^2$.

[p43] - **Plastic Shear Resistance** $V_{pl,Rd}$:

[p44]   $$V_{pl,Rd} = \frac{A_v (f_y/\sqrt{3})}{\gamma_{M0}} = \frac{4093.5 \times (275/\sqrt{3})}{1.00} \times 10^{-3} = 649.9\text{ kN}$$

[p45] - **Verification**:

[p46]   $$\frac{V_{z,Ed}}{V_{pl,Rd}} = \frac{185.0}{649.9} = \mathbf{0.285} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p47] - **Shear Buckling Check** [Cl 6.2.6(6)]:

[p48]   $$h_w / t_w = (453.4 - 25.4)/8.5 = 50.35 \le 72 \varepsilon / \eta = 72(0.924)/1.0 = 66.53 \implies \text{No shear buckling check required.}$$

[p49] - **Moment-Shear Interaction** [Cl 6.2.8]:

[p50]   $$V_{z,Ed} = 185.0\text{ kN} \le 0.5 V_{pl,Rd} = 325.0\text{ kN} \implies \text{No reduction in bending resistance.}$$

[p52] ---

[p54] ### 4. Lateral-Torsional Buckling (LTB) Resistance [BS EN 1993-1-1 Cl 6.3.2.1]

[p55] - Restraint interval $L_c = 600\text{ mm}$.

[p56] - Minor slenderness of compression segment:

[p57]   $$\lambda_z = \frac{L_c}{i_z} = \frac{600}{41.2} = 14.56$$

[p58]   $$\bar{\lambda}_z = \frac{\lambda_z}{\lambda_1} = \frac{14.56}{93.9 \varepsilon} = \frac{14.56}{93.9 \times 0.924} = \frac{14.56}{86.76} = 0.168$$

[p59] - According to BS EN 1993-1-1 Cl 6.3.2.1(4) and UK NA.2.17:

[p60]   $$\bar{\lambda}_{LT} \le \bar{\lambda}_{LT,0} = 0.40$$

[p61]   $$\bar{\lambda}_{LT} \approx \bar{\lambda}_z = 0.168 < 0.40$$

[p62]   Lateral-torsional buckling effects may be neglected ($\chi_{LT} = 1.00$).

[p64] ---

[p66] ### 5. Bending Resistance Verification [BS EN 1993-1-1 Cl 6.2.5]

[p67] - **Design Plastic Bending Resistance** $M_{c,Rd}$:

[p68]   $$M_{c,Rd} = M_{pl,y,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{1.450 \times 10^6 \times 275}{1.00} \times 10^{-6} = 398.8\text{ kNm}$$

[p69] - **Verification**:

[p70]   $$\frac{M_{y,Ed}}{M_{c,Rd}} = \frac{330.0}{398.8} = \mathbf{0.827} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p72] ---

[p74] ### 6. BM1 Conclusion

[p75] The $457 \times 191 \times 67\text{ UKB}$ in Grade S275 satisfies all Eurocode 3 requirements.

[p76] - Shear utilization: $28.5\%$

[p77] - Bending utilization: $82.7\%$

[p78] - **Result: ADEQUATE.**

[p80] ---

[p81] ---

[p83] ## Benchmark BM2: 533 × 210 × 92 UKB Beam with Unrestrained Span ($k_c$ Method)

[p85] ### 1. Design Data & Section Properties

[p86] - **Section**: $533 \times 210 \times 92\text{ UKB}$, Grade S275

[p87] - **Span**: $L = 6.0\text{ m}$, laterally and torsionally restrained only at supports

[p88] - **Loading**: Uniformly distributed load (UDL) applied to top flange (non-destabilising)

[p89] - **Design Actions (ULS)**:

[p90]   - Mid-span bending moment: $M_{y,Ed} = 360.0\text{ kNm}$

[p91]   - Support vertical shear: $V_{z,Ed} = 240.0\text{ kN}$

[p92] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p93]   - $t_f = 15.6\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$, $E = 210\,000\text{ N/mm}^2$, $G = 80\,769\text{ N/mm}^2$

[p94] - **Geometric Properties** [SCI P363]:

[p95]   - $h = 533.1\text{ mm}$, $b = 209.3\text{ mm}$, $t_w = 10.1\text{ mm}$, $t_f = 15.6\text{ mm}$, $r = 12.7\text{ mm}$, $d = 476.5\text{ mm}$

[p96]   - $A = 117.4\text{ cm}^2$, $I_y = 55\,230\text{ cm}^4$, $I_z = 2389\text{ cm}^4$, $i_z = 4.51\text{ cm} = 45.1\text{ mm}$

[p97]   - $W_{pl,y} = 2389\text{ cm}^3 = 2.389 \times 10^6\text{ mm}^3$, $I_t = 75.7\text{ cm}^4 = 7.57 \times 10^5\text{ mm}^4$

[p98]   - Warping constant $I_w = 1.60\text{ dm}^6 = 1.60 \times 10^{12}\text{ mm}^6$

[p100] ---

[p102] ### 2. Section Classification & Shear Resistance

[p103] - Flange: $c/t_f = \frac{209.3 - 10.1 - 2(12.7)}{2 \times 15.6} = \frac{173.8}{31.2} = 5.57 \le 9\varepsilon = 8.32 \implies \mathbf{Class\ 1}$.

[p104] - Web: $d/t_w = 476.5 / 10.1 = 47.18 \le 72\varepsilon = 66.53 \implies \mathbf{Class\ 1}$.

[p105] - Shear Area:

[p106]   $$A_v = A - 2b\,t_f + (t_w + 2r)t_f = 11740 - 2(209.3)(15.6) + (10.1 + 25.4)(15.6) = 5763.7\text{ mm}^2$$

[p107] - Plastic Shear Resistance:

[p108]   $$V_{pl,Rd} = \frac{5763.7 \times (275/\sqrt{3})}{1.00} \times 10^{-3} = 915.1\text{ kN}$$

[p109]   $$\frac{V_{z,Ed}}{V_{pl,Rd}} = \frac{240.0}{915.1} = \mathbf{0.262} \le 1.0 \quad \text{\textbf{[PASS]}} \quad (\le 0.50 \implies \text{No M-V interaction})$$

[p111] ---

[p113] ### 3. Lateral-Torsional Buckling Verification [BS EN 1993-1-1 Cl 6.3.2.3 & UK NA]

[p114] - **Moment factor $C_1$ / Correction factor $k_c$**:

[p115]   From Table 6.6 of BS EN 1993-1-1, for a parabolic UDL moment diagram:

[p116]   $$k_c = 0.94 \implies C_1 \approx \left(\frac{1}{k_c}\right)^2 = \left(\frac{1}{0.94}\right)^2 = 1.132$$

[p117] - **Elastic Critical Moment** $M_{cr}$ [SCI P363 / SN003]:

[p118]   $$M_{cr} = C_1 \frac{\pi^2 E I_z}{L^2} \sqrt{\frac{I_w}{I_z} + \frac{L^2 G I_t}{\pi^2 E I_z}}$$

[p119]   - Minor-axis Euler term:

[p120]     $$\frac{\pi^2 E I_z}{L^2} = \frac{\pi^2 \times 210\,000 \times 23.89 \times 10^6}{6000^2} = 1.375 \times 10^6\text{ N} = 1375.4\text{ kN}$$

[p121]   - Torsional component:

[p122]     $$\frac{I_w}{I_z} = \frac{1.60 \times 10^{12}\text{ mm}^6}{23.89 \times 10^6\text{ mm}^4} = 66\,974\text{ mm}^2$$

[p123]     $$\frac{L^2 G I_t}{\pi^2 E I_z} = \frac{6000^2 \times 80\,769 \times 7.57 \times 10^5}{\pi^2 \times 210\,000 \times 23.89 \times 10^6} = 44\,431\text{ mm}^2$$

[p124]     $$\sqrt{66\,974 + 44\,431} = \sqrt{111\,405} = 333.77\text{ mm}$$

[p125]   $$M_{cr} = 1.132 \times 1375.4 \times 10^3 \times 333.77 \times 10^{-6} = 519.7\text{ kNm}$$

[p126] - **Non-dimensional Slenderness** $\bar{\lambda}_{LT}$:

[p127]   $$M_{pl,y,Rd} = W_{pl,y} f_y = 2.389 \times 10^6 \times 275 \times 10^{-6} = 657.0\text{ kNm}$$

[p128]   $$\bar{\lambda}_{LT} = \sqrt{\frac{W_{pl,y} f_y}{M_{cr}}} = \sqrt{\frac{657.0}{519.7}} = \sqrt{1.264} = 1.124$$

[p129] - **Buckling Curve Selection** [UK NA to BS EN 1993-1-1 Table NA.1]:

[p130]   - For rolled sections with $h/b = 533.1 / 209.3 = 2.55 > 2.0$: **Curve c** ($\alpha_{LT} = 0.49$)

[p131]   - Using Clause 6.3.2.3: $\bar{\lambda}_{LT,0} = 0.40$, $\beta = 0.75$

[p132] - **Reduction Factor Calculation**:

[p133]   $$\Phi_{LT} = 0.5 \left[ 1 + \alpha_{LT}(\bar{\lambda}_{LT} - \bar{\lambda}_{LT,0}) + \beta \bar{\lambda}_{LT}^2 \right]$$

[p134]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.49(1.124 - 0.4) + 0.75(1.124)^2 \right] = 0.5 [1 + 0.3548 + 0.9475] = 1.151$$

[p135]   $$\chi_{LT} = \frac{1}{\Phi_{LT} + \sqrt{\Phi_{LT}^2 - \beta \bar{\lambda}_{LT}^2}} = \frac{1}{1.151 + \sqrt{1.151^2 - 0.75(1.124)^2}} = \frac{1}{1.151 + \sqrt{1.3248 - 0.9475}} = \frac{1}{1.151 + 0.614} = 0.567$$

[p136]   Condition: $\chi_{LT} \le 1.0$ and $\chi_{LT} \le \frac{1}{\bar{\lambda}_{LT}^2} = \frac{1}{1.264} = 0.791$ (satisfied).

[p137] - **Modification factor $f$ using $k_c$ [Cl 6.3.2.3(2)]**:

[p138]   $$f = 1 - 0.5(1 - k_c)\left[1 - 2.0(\bar{\lambda}_{LT} - 0.8)^2\right] = 1 - 0.5(1 - 0.94)\left[1 - 2.0(1.124 - 0.8)^2\right]$$

[p139]   $$f = 1 - 0.03\left[1 - 2.0(0.1050)\right] = 1 - 0.03(0.790) = 0.976$$

[p140]   $$\chi_{LT,mod} = \frac{\chi_{LT}}{f} = \frac{0.567}{0.976} = 0.581 \le 1.0$$

[p141] - **Design Buckling Resistance Moment** $M_{b,Rd}$:

[p142]   $$M_{b,Rd} = \chi_{LT,mod} \frac{W_{pl,y} f_y}{\gamma_{M1}} = 0.581 \times 657.0 = 381.7\text{ kNm}$$

[p143] - **Verification**:

[p144]   $$\frac{M_{y,Ed}}{M_{b,Rd}} = \frac{360.0}{381.7} = \mathbf{0.943} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p146] ---

[p148] ### 4. BM2 Conclusion

[p149] The $533 \times 210 \times 92\text{ UKB}$ in Grade S275 is verified as **ADEQUATE** (governing LTB utilization = $94.3\%$).

[p151] ---

[p152] ---

[p154] ## Benchmark BM3: 406 × 178 × 60 UKB Beam under Third-Point Loading

[p156] ### 1. Design Data & Section Properties

[p157] - **Section**: $406 \times 178 \times 60\text{ UKB}$, Grade S355

[p158] - **Span**: $L = 8.00\text{ m}$, two point loads at third points ($L_1 = L_2 = L_3 = 2.667\text{ m}$)

[p159] - **Restraints**: Torsional and lateral restraints provided at simple supports and at each load point

[p160] - **Design Actions (ULS)**:

[p161]   - Point loads: $F_{Ed} = 112.5\text{ kN}$ at $2.667\text{ m}$ and $5.333\text{ m}$

[p162]   - Mid-span central segment: $M_{y,Ed} = 300.0\text{ kNm}$ (uniform), $V_{z,Ed} = 0\text{ kN}$

[p163]   - Outer shear spans: $V_{z,Ed} = 112.5\text{ kN}$

[p164] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p165]   - $t_f = 12.8\text{ mm} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$, $\varepsilon = \sqrt{235/355} = 0.814$

[p166] - **Geometric Properties** [SCI P363]:

[p167]   - $h = 406.4\text{ mm}$, $b = 177.9\text{ mm}$, $t_w = 7.9\text{ mm}$, $t_f = 12.8\text{ mm}$, $r = 10.2\text{ mm}$, $d = 360.4\text{ mm}$

[p168]   - $A = 76.5\text{ cm}^2 = 7650\text{ mm}^2$, $I_z = 1203\text{ cm}^4$, $i_z = 3.97\text{ cm} = 39.7\text{ mm}$

[p169]   - $W_{pl,y} = 1199\text{ cm}^3 = 1.199 \times 10^6\text{ mm}^3$, $I_t = 33.8\text{ cm}^4 = 3.38 \times 10^5\text{ mm}^4$

[p170]   - Warping constant $I_w = 0.466\text{ dm}^6 = 4.66 \times 10^{11}\text{ mm}^6$

[p172] ---

[p174] ### 2. Section Classification & Shear Resistance

[p175] - Flange: $c/t_f = \frac{177.9 - 7.9 - 2(10.2)}{2 \times 12.8} = 5.84 \le 9\varepsilon = 7.32 \implies \mathbf{Class\ 1}$.

[p176] - Web: $d/t_w = 360.4 / 7.9 = 45.62 \le 72\varepsilon = 58.58 \implies \mathbf{Class\ 1}$.

[p177] - Shear Area:

[p178]   $$A_v = 7650 - 2(177.9)(12.8) + (7.9 + 20.4)(12.8) = 3458.0\text{ mm}^2$$

[p179] - Plastic Shear Resistance:

[p180]   $$V_{pl,Rd} = \frac{3458.0 \times (355/\sqrt{3})}{1.00} \times 10^{-3} = 708.7\text{ kN}$$

[p181]   $$\frac{V_{z,Ed}}{V_{pl,Rd}} = \frac{112.5}{708.7} = \mathbf{0.159} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p183] ---

[p185] ### 3. Lateral-Torsional Buckling of Central Segment ($L_b = 2.667\text{ m}$)

[p186] - The central segment has a constant bending moment:

[p187]   $$\psi = 1.0 \implies C_1 = 1.00, \quad k_c = 1.00 \implies f = 1.00$$

[p188] - **Elastic Critical Moment** $M_{cr}$:

[p189]   $$M_{cr} = \frac{\pi^2 E I_z}{L_b^2} \sqrt{\frac{I_w}{I_z} + \frac{L_b^2 G I_t}{\pi^2 E I_z}}$$

[p190]   - Euler load:

[p191]     $$\frac{\pi^2 E I_z}{L_b^2} = \frac{\pi^2 \times 210\,000 \times 12.03 \times 10^6}{2667^2} = 3.504 \times 10^6\text{ N} = 3504\text{ kN}$$

[p192]   - Section roots:

[p193]     $$\frac{I_w}{I_z} = \frac{4.66 \times 10^{11}}{12.03 \times 10^6} = 38\,736\text{ mm}^2$$

[p194]     $$\frac{L_b^2 G I_t}{\pi^2 E I_z} = \frac{2667^2 \times 80\,769 \times 3.38 \times 10^5}{\pi^2 \times 210\,000 \times 12.03 \times 10^6} = 7800\text{ mm}^2$$

[p195]     $$\sqrt{38\,736 + 7800} = \sqrt{46\,536} = 215.72\text{ mm}$$

[p196]   $$M_{cr} = 3504 \times 10^3 \times 215.72 \times 10^{-6} = 755.9\text{ kNm}$$

[p197] - **Non-dimensional Slenderness** $\bar{\lambda}_{LT}$:

[p198]   $$M_{pl,y,Rd} = 1.199 \times 10^6 \times 355 \times 10^{-6} = 425.6\text{ kNm}$$

[p199]   $$\bar{\lambda}_{LT} = \sqrt{\frac{425.6}{755.9}} = 0.750$$

[p200] - **Reduction Factor $\chi_{LT}$**:

[p201]   - $h/b = 406.4 / 177.9 = 2.28 > 2.0 \implies$ **Curve c** ($\alpha_{LT} = 0.49$)

[p202]   - $\bar{\lambda}_{LT,0} = 0.40$, $\beta = 0.75$

[p203]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.49(0.750 - 0.4) + 0.75(0.750)^2 \right] = 0.5 [1 + 0.1715 + 0.4219] = 0.7967$$

[p204]   $$\chi_{LT} = \frac{1}{0.7967 + \sqrt{0.7967^2 - 0.75(0.750)^2}} = \frac{1}{0.7967 + \sqrt{0.6347 - 0.4219}} = \frac{1}{0.7967 + 0.4613} = 0.795$$

[p205] - **Design Resistance Moment** $M_{b,Rd}$:

[p206]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.795 \times 425.6 = 338.4\text{ kNm}$$

[p207] - **Verification**:

[p208]   $$\frac{M_{y,Ed}}{M_{b,Rd}} = \frac{300.0}{338.4} = \mathbf{0.887} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p210] ---

[p212] ### 4. BM3 Conclusion

[p213] The $406 \times 178 \times 60\text{ UKB}$ in Grade S355 is verified as **ADEQUATE** (governing central-segment LTB utilization = $88.7\%$).

[p215] ---

[p216] ---

[p218] ## Benchmark BM4: 305 × 305 × 97 UKC Edge Beam under Biaxial Bending

[p220] ### 1. Design Data & Section Properties

[p221] - **Section**: $305 \times 305 \times 97\text{ UKC}$, Grade S275

[p222] - **Span**: $L = 5.00\text{ m}$, simply supported, ends restrained laterally and torsionally

[p223] - **Design Actions (ULS)**:

[p224]   - Vertical UDL: $M_{y,Ed} = 250.0\text{ kNm}$, $V_{z,Ed} = 200.0\text{ kN}$

[p225]   - Horizontal cladding UDL: $M_{z,Ed} = 45.0\text{ kNm}$, $V_{y,Ed} = 36.0\text{ kN}$

[p226] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p227]   - $t_f = 15.4\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$

[p228] - **Geometric Properties** [SCI P363]:

[p229]   - $h = 307.9\text{ mm}$, $b = 305.3\text{ mm}$, $t_w = 9.9\text{ mm}$, $t_f = 15.4\text{ mm}$, $r = 15.2\text{ mm}$, $d = 246.7\text{ mm}$

[p230]   - $A = 123.0\text{ cm}^2$, $I_y = 22\,250\text{ cm}^4$, $I_z = 7308\text{ cm}^4$, $i_z = 7.71\text{ cm} = 77.1\text{ mm}$

[p231]   - $W_{pl,y} = 1590\text{ cm}^3 = 1.590 \times 10^6\text{ mm}^3$, $W_{pl,z} = 726\text{ cm}^3 = 7.26 \times 10^5\text{ mm}^3$

[p232]   - $I_t = 88.5\text{ cm}^4 = 8.85 \times 10^5\text{ mm}^4$, $I_w = 1.57 \times 10^{12}\text{ mm}^6$

[p234] ---

[p236] ### 2. Section Classification & Shear Checks

[p237] - Flange outstand: $c/t_f = \frac{305.3 - 9.9 - 2(15.2)}{2 \times 15.4} = 8.60$

[p238]   For pure compression/bending, limits are $9\varepsilon = 8.32$ (Class 1) and $10\varepsilon = 9.24$ (Class 2) $\implies \mathbf{Class\ 2}$.

[p239] - Web: $d/t_w = 246.7 / 9.9 = 24.9 \le 72\varepsilon = 66.5 \implies \mathbf{Class\ 1}$.

[p240]   $\therefore \text{Section is } \mathbf{Class\ 2}$ (plastic resistance applies).

[p241] - **Shear Verifications**:

[p242]   - Vertical shear area $A_{v,z} = A - 2b\,t_f + (t_w + 2r)t_f = 12\,300 - 2(305.3)(15.4) + (9.9 + 30.4)(15.4) = 3517.4\text{ mm}^2$

[p243]     $$V_{pl,z,Rd} = \frac{3517.4 \times (275/\sqrt{3})}{1.00} \times 10^{-3} = 558.4\text{ kN}$$

[p244]     $$\frac{V_{z,Ed}}{V_{pl,z,Rd}} = \frac{200.0}{558.4} = \mathbf{0.358} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p245]   - Horizontal shear area $A_{v,y} \approx 2 b t_f = 2(305.3)(15.4) = 9403\text{ mm}^2$

[p246]     $$V_{pl,y,Rd} = \frac{9403 \times (275/\sqrt{3})}{1.00} \times 10^{-3} = 1493\text{ kN} \gg 36\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p248] ---

[p250] ### 3. Cross-Section Resistance under Biaxial Bending [BS EN 1993-1-1 Cl 6.2.9]

[p251] - Cross-section plastic capacities:

[p252]   $$M_{pl,y,Rd} = \frac{1.590 \times 10^6 \times 275}{1.00} \times 10^{-6} = 437.3\text{ kNm}$$

[p253]   $$M_{pl,z,Rd} = \frac{7.26 \times 10^5 \times 275}{1.00} \times 10^{-6} = 199.7\text{ kNm}$$

[p254] - Cross-section interaction check [Cl 6.2.9.1 Eq. (6.41) with $\alpha = 2, \beta = 1$ or linear conservative $\alpha = \beta = 1$]:

[p255]   Using standard conservative linear envelope:

[p256]   $$\frac{M_{y,Ed}}{M_{pl,y,Rd}} + \frac{M_{z,Ed}}{M_{pl,z,Rd}} = \frac{250.0}{437.3} + \frac{45.0}{199.7} = 0.572 + 0.225 = \mathbf{0.797} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p258] ---

[p260] ### 4. Member Buckling under Biaxial Bending [BS EN 1993-1-1 Cl 6.3.3 / Annex B]

[p261] - **LTB Resistance for Major-Axis Bending**:

[p262]   $k_c = 0.94 \implies C_1 = 1.132$, $L = 5000\text{ mm}$.

[p263]   $$\frac{\pi^2 E I_z}{L^2} = \frac{\pi^2 \times 210\,000 \times 73.08 \times 10^6}{5000^2} = 6.059 \times 10^6\text{ N} = 6059\text{ kN}$$

[p264]   $$\sqrt{\frac{I_w}{I_z} + \frac{L^2 G I_t}{\pi^2 E I_z}} = \sqrt{\frac{1.57 \times 10^{12}}{73.08 \times 10^6} + \frac{5000^2 \times 80\,769 \times 8.85 \times 10^5}{\pi^2 \times 210\,000 \times 73.08 \times 10^6}} = \sqrt{21\,483 + 11\,834} = 182.5\text{ mm}$$

[p265]   $$M_{cr} = 1.132 \times 6059 \times 10^3 \times 182.5 \times 10^{-6} = 1251.7\text{ kNm}$$

[p266]   $$\bar{\lambda}_{LT} = \sqrt{\frac{437.3}{1251.7}} = 0.591$$

[p267]   For $h/b = 307.9 / 305.3 = 1.01 \le 1.20 \implies$ **Curve b** ($\alpha_{LT} = 0.34$, $\bar{\lambda}_{LT,0} = 0.40$, $\beta = 0.75$):

[p268]   $$\Phi_{LT} = 0.5 [1 + 0.34(0.591 - 0.40) + 0.75(0.591)^2] = 0.5 [1 + 0.0649 + 0.262] = 0.6635$$

[p269]   $$\chi_{LT} = \frac{1}{0.6635 + \sqrt{0.6635^2 - 0.75(0.591)^2}} = \frac{1}{0.6635 + 0.4228} = 0.920$$

[p270]   With $k_c = 0.94$, $f \approx 0.985 \implies \chi_{LT,mod} = \min(0.920 / 0.985, 1.0) = 0.934$.

[p271]   $$M_{b,Rd} = 0.934 \times 437.3 = 408.4\text{ kNm}$$

[p272] - **Member Stability Interaction Check** [Eq. (6.62)]:

[p273]   $$\frac{M_{y,Ed}}{M_{b,Rd}} + \frac{M_{z,Ed}}{M_{pl,z,Rd}} = \frac{250.0}{408.4} + \frac{45.0}{199.7} = 0.612 + 0.225 = \mathbf{0.837} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p275] ---

[p277] ### 5. BM4 Conclusion

[p278] The $305 \times 305 \times 97\text{ UKC}$ in Grade S275 is verified as **ADEQUATE** (governing member buckling utilization = $83.7\%$).

[p280] ---

[p281] ---

[p283] ## Benchmark BM5: 610 × 229 × 125 UKB Beam under High Shear and Asymmetric Point Load

[p285] ### 1. Design Data & Section Properties

[p286] - **Section**: $610 \times 229 \times 125\text{ UKB}$, Grade S275

[p287] - **Span**: $L = 3.00\text{ m}$, point load $F_{Ed} = 1300\text{ kN}$ at $a = 0.75\text{ m}$ from left support

[p288] - **Segments**:

[p289]   - Segment 1 (left): length $L_1 = 0.75\text{ m}$, shear $V_{z,Ed,1} = 975\text{ kN}$

[p290]   - Segment 2 (right): length $L_2 = 2.25\text{ m}$, shear $V_{z,Ed,2} = 325\text{ kN}$

[p291]   - Peak bending moment at load point: $M_{y,Ed} = 975 \times 0.75 = 731.25\text{ kNm}$

[p292] - **Restraints**: Fully restrained laterally and torsionally at both supports and at the load point

[p293] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p294]   - $t_f = 19.6\text{ mm} > 16\text{ mm} \implies f_y = 265\text{ N/mm}^2$

[p295] - **Geometric Properties** [SCI P363]:

[p296]   - $h = 612.2\text{ mm}$, $b = 229.0\text{ mm}$, $t_w = 11.9\text{ mm}$, $t_f = 19.6\text{ mm}$, $r = 12.7\text{ mm}$, $d = 547.6\text{ mm}$

[p297]   - $A = 159.0\text{ cm}^2 = 15\,900\text{ mm}^2$, $W_{pl,y} = 3676\text{ cm}^3 = 3.676 \times 10^6\text{ mm}^3$

[p299] ---

[p301] ### 2. Section Classification & Shear Resistance

[p302] - Flange: $c/t_f = \frac{229.0 - 11.9 - 2(12.7)}{2 \times 19.6} = 4.89 \le 9\varepsilon = 9\sqrt{235/265} = 8.47 \implies \mathbf{Class\ 1}$.

[p303] - Web: $d/t_w = 547.6 / 11.9 = 46.0 \le 72\varepsilon = 67.8 \implies \mathbf{Class\ 1}$.

[p304] - Shear Area:

[p305]   $$A_v = A - 2b\,t_f + (t_w + 2r)t_f = 15\,900 - 2(229)(19.6) + (11.9 + 25.4)(19.6) = 7654.5\text{ mm}^2$$

[p306] - Plastic Shear Resistance:

[p307]   $$V_{pl,Rd} = \frac{7654.5 \times (265/\sqrt{3})}{1.00} \times 10^{-3} = 1171.1\text{ kN}$$

[p308] - Maximum Shear Verification:

[p309]   $$\frac{V_{z,Ed,1}}{V_{pl,Rd}} = \frac{975.0}{1171.1} = \mathbf{0.833} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p311] ---

[p313] ### 3. Moment-Shear Interaction Verification [BS EN 1993-1-1 Cl 6.2.8]

[p314] Since $V_{z,Ed,1} = 975\text{ kN} > 0.5 V_{pl,Rd} = 585.6\text{ kN}$, bending resistance must be reduced by $\rho$:

[p315] $$\rho = \left( \frac{2 V_{z,Ed}}{V_{pl,Rd}} - 1 \right)^2 = \left( \frac{2 \times 975.0}{1171.1} - 1 \right)^2 = (1.6651 - 1)^2 = (0.6651)^2 = 0.4424$$

[p316] - Reduced plastic section modulus:

[p317]   $$M_{y,V,Rd} = \left[ W_{pl,y} - \frac{\rho A_w^2}{4 t_w} \right] \frac{f_y}{\gamma_{M0}} \le M_{pl,y,Rd}$$

[p318]   where $A_w = h_w t_w = (612.2 - 2 \times 19.6) \times 11.9 = 573.0 \times 11.9 = 6818.7\text{ mm}^2$.

[p319]   $$\Delta W_{pl,y} = \frac{\rho A_w^2}{4 t_w} = \frac{0.4424 \times (6818.7)^2}{4 \times 11.9} = \frac{2.057 \times 10^7}{47.6} = 4.321 \times 10^5\text{ mm}^3$$

[p320]   $$W_{pl,V} = 3.676 \times 10^6 - 4.321 \times 10^5 = 3.244 \times 10^6\text{ mm}^3$$

[p321]   $$M_{y,V,Rd} = \frac{3.244 \times 10^6 \times 265}{1.00} \times 10^{-6} = 859.7\text{ kNm}$$

[p322] - **Verification**:

[p323]   $$\frac{M_{y,Ed}}{M_{y,V,Rd}} = \frac{731.25}{859.7} = \mathbf{0.851} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p325] ---

[p327] ### 4. Lateral-Torsional Buckling of Segments

[p328] - The beam has lateral restraints at the load point ($0.75\text{ m}$ from left).

[p329] - For Segment 2 ($L_2 = 2.25\text{ m}$), moment varies linearly from $731.25\text{ kNm}$ to $0$ ($\psi = 0$).

[p330]   From Table 6.6: $k_c = 0.77 \implies C_1 = 1.77$.

[p331]   Computing $M_{cr}$ for $L = 2.25\text{ m}$ gives $M_{cr} \approx 2850\text{ kNm} \gg M_{pl,y,Rd} \implies \bar{\lambda}_{LT} < 0.40 \implies \chi_{LT} = 1.00$.

[p332]   LTB is fully prevented by the intermediate restraint.

[p334] ---

[p336] ### 5. BM5 Conclusion

[p337] The $610 \times 229 \times 125\text{ UKB}$ in Grade S275 is verified as **ADEQUATE** (governing M-V interaction utilization = $85.1\%$, shear utilization = $83.3\%$).

[p339] ---

[p340] ---

[p342] # SECTION 2: COLUMNS (CO1 – CO5)

[p344] ---

[p346] ## Benchmark CO1: 305 × 305 × 118 UKC Pinned Column

[p348] ### 1. Design Data & Section Properties

[p349] - **Section**: $305 \times 305 \times 118\text{ UKC}$, Grade S355

[p350] - **Length**: $L = 5.00\text{ m}$, pin-ended about both axes ($L_{cr,y} = L_{cr,z} = 5.00\text{ m}$)

[p351] - **Design Action**: Concentric axial compression $N_{Ed} = 3200\text{ kN}$

[p352] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p353]   - $t_f = 18.7\text{ mm} > 16\text{ mm} \implies f_y = 345\text{ N/mm}^2$

[p354]   - $\varepsilon = \sqrt{235/345} = 0.825$, $\lambda_1 = 93.9 \varepsilon = 77.49$

[p355] - **Geometric Properties** [SCI P363]:

[p356]   - $h = 314.5\text{ mm}$, $b = 307.4\text{ mm}$, $t_w = 12.0\text{ mm}$, $t_f = 18.7\text{ mm}$, $r = 15.2\text{ mm}$, $d = 246.7\text{ mm}$

[p357]   - $A = 150.0\text{ cm}^2 = 15\,000\text{ mm}^2$, $i_y = 13.6\text{ cm} = 136\text{ mm}$, $i_z = 7.76\text{ cm} = 77.6\text{ mm}$

[p359] ---

[p361] ### 2. Section Classification & Cross-Section Resistance

[p362] - Flange under compression: $c/t_f = \frac{307.4 - 12.0 - 2(15.2)}{2 \times 18.7} = \frac{265.0}{37.4} = 7.09 \le 9\varepsilon = 7.43 \implies \mathbf{Class\ 1}$.

[p363] - Web under compression: $d/t_w = 246.7 / 12.0 = 20.56 \le 33\varepsilon = 27.23 \implies \mathbf{Class\ 1}$.

[p364]   $\therefore \text{Section is } \mathbf{Class\ 1}$.

[p365] - Cross-section compression resistance:

[p366]   $$N_{c,Rd} = \frac{A f_y}{\gamma_{M0}} = \frac{15\,000 \times 345}{1.00} \times 10^{-3} = 5175.0\text{ kN}$$

[p367]   $$\frac{N_{Ed}}{N_{c,Rd}} = \frac{3200}{5175} = \mathbf{0.618} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p369] ---

[p371] ### 3. Flexural Buckling Verification [BS EN 1993-1-1 Cl 6.3.1.2]

[p372] - **Buckling curves** [Table 6.2]:

[p373]   $h/b = 314.5 / 307.4 = 1.02 \le 1.20$ and $t_f = 18.7\text{ mm} \le 100\text{ mm}$:

[p374]   - Major axis ($y-y$): **Curve b** ($\alpha = 0.34$)

[p375]   - Minor axis ($z-z$): **Curve c** ($\alpha = 0.49$) — *governs due to smaller radius of gyration*

[p376] - **Minor-Axis Buckling Check ($z-z$)**:

[p377]   $$\lambda_z = \frac{L_{cr,z}}{i_z} = \frac{5000}{77.6} = 64.43$$

[p378]   $$\bar{\lambda}_z = \frac{\lambda_z}{\lambda_1} = \frac{64.43}{77.49} = 0.8315$$

[p379]   $$\Phi_z = 0.5 \left[ 1 + 0.49(0.8315 - 0.2) + 0.8315^2 \right] = 0.5 [1 + 0.3094 + 0.6914] = 1.0004$$

[p380]   $$\chi_z = \frac{1}{\Phi_z + \sqrt{\Phi_z^2 - \bar{\lambda}_z^2}} = \frac{1}{1.0004 + \sqrt{1.0004^2 - 0.8315^2}} = \frac{1}{1.0004 + \sqrt{1.0008 - 0.6914}} = \frac{1}{1.0004 + 0.5562} = 0.6424$$

[p381] - **Design Buckling Resistance** $N_{b,z,Rd}$:

[p382]   $$N_{b,z,Rd} = \frac{\chi_z A f_y}{\gamma_{M1}} = 0.6424 \times 5175.0 = 3324.4\text{ kN}$$

[p383] - **Verification**:

[p384]   $$\frac{N_{Ed}}{N_{b,z,Rd}} = \frac{3200.0}{3324.4} = \mathbf{0.963} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p386] ---

[p388] ### 4. CO1 Conclusion

[p389] The $305 \times 305 \times 118\text{ UKC}$ in Grade S355 is verified as **ADEQUATE** (governing minor-axis buckling utilization = $96.3\%$).

[p391] ---

[p392] ---

[p394] ## Benchmark CO2: 254 × 254 × 89 UKC Column with Mid-Height Horizontal Tie

[p396] ### 1. Design Data & Section Properties

[p397] - **Section**: $254 \times 254 \times 89\text{ UKC}$, Grade S275

[p398] - **Length**: $L = 7.00\text{ m}$, pin-ended at top and bottom

[p399] - **Restraint**: Horizontal tie at mid-height ($z = 3.50\text{ m}$) preventing minor-axis displacement only (no torsional restraint)

[p400]   - Major-axis buckling length: $L_{cr,y} = 7.00\text{ m}$

[p401]   - Minor-axis flexural buckling length: $L_{cr,z} = 3.50\text{ m}$

[p402]   - Torsional buckling length: $L_{cr,T} = 7.00\text{ m}$

[p403] - **Design Action**: $N_{Ed} = 1800\text{ kN}$

[p404] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p405]   - $t_f = 17.3\text{ mm} > 16\text{ mm} \implies f_y = 265\text{ N/mm}^2$, $\varepsilon = \sqrt{235/265} = 0.942$, $\lambda_1 = 88.4$

[p406] - **Geometric Properties** [SCI P363]:

[p407]   - $h = 260.3\text{ mm}$, $b = 256.3\text{ mm}$, $t_w = 10.3\text{ mm}$, $t_f = 17.3\text{ mm}$, $r = 12.7\text{ mm}$, $d = 200.3\text{ mm}$

[p408]   - $A = 113.3\text{ cm}^2 = 11\,330\text{ mm}^2$, $i_y = 11.2\text{ cm} = 112\text{ mm}$, $i_z = 6.55\text{ cm} = 65.5\text{ mm}$

[p409]   - $I_y = 14\,260\text{ cm}^4$, $I_z = 4857\text{ cm}^4$, $I_t = 102\text{ cm}^4$, $I_w = 7.37 \times 10^{11}\text{ mm}^6$

[p411] ---

[p413] ### 2. Section Classification & Squash Load

[p414] - Flange: $c/t_f = \frac{256.3 - 10.3 - 2(12.7)}{2 \times 17.3} = 6.37 \le 9\varepsilon = 8.48 \implies \mathbf{Class\ 1}$.

[p415] - Web: $d/t_w = 200.3 / 10.3 = 19.45 \le 33\varepsilon = 31.09 \implies \mathbf{Class\ 1}$.

[p416]   $\therefore \text{Section is } \mathbf{Class\ 1}$.

[p417] - $N_{c,Rd} = A f_y / \gamma_{M0} = 11\,330 \times 265 \times 10^{-3} = 3002.5\text{ kN}$.

[p419] ---

[p421] ### 3. Flexural and Torsional Buckling Calculations [BS EN 1993-1-1 Cl 6.3.1]

[p422] - **Curve Selection** [Table 6.2]: $h/b = 260.3/256.3 = 1.016 \le 1.2$, $t_f = 17.3 \le 100\text{ mm}$:

[p423]   - $y-y$ axis: Curve b ($\alpha = 0.34$)

[p424]   - $z-z$ axis: Curve c ($\alpha = 0.49$)

[p425] - **Major-Axis Flexural Buckling ($y-y$, $L_{cr,y} = 7.00\text{ m}$)**:

[p426]   $$\lambda_y = \frac{7000}{112} = 62.50 \implies \bar{\lambda}_y = \frac{62.50}{88.4} = 0.707$$

[p427]   $$\Phi_y = 0.5 [1 + 0.34(0.707 - 0.2) + 0.707^2] = 0.5 [1 + 0.1724 + 0.4999] = 0.836$$

[p428]   $$\chi_y = \frac{1}{0.836 + \sqrt{0.836^2 - 0.707^2}} = \frac{1}{0.836 + 0.446} = 0.780$$

[p429]   $$N_{b,y,Rd} = 0.780 \times 3002.5 = 2342.0\text{ kN}$$

[p430] - **Minor-Axis Flexural Buckling ($z-z$, $L_{cr,z} = 3.50\text{ m}$)**:

[p431]   $$\lambda_z = \frac{3500}{65.5} = 53.44 \implies \bar{\lambda}_z = \frac{53.44}{88.4} = 0.605$$

[p432]   $$\Phi_z = 0.5 [1 + 0.49(0.605 - 0.2) + 0.605^2] = 0.5 [1 + 0.1985 + 0.3660] = 0.782$$

[p433]   $$\chi_z = \frac{1}{0.782 + \sqrt{0.782^2 - 0.605^2}} = \frac{1}{0.782 + 0.495} = 0.783$$

[p434]   $$N_{b,z,Rd} = 0.783 \times 3002.5 = 2351.0\text{ kN}$$

[p435] - **Torsional Buckling Check ($L_{cr,T} = 7.00\text{ m}$)**:

[p436]   Polar radius of gyration $i_0^2 = i_y^2 + i_z^2 = 112^2 + 65.5^2 = 16\,834\text{ mm}^2$.

[p437]   Elastic torsional critical force [Cl 6.3.1.4]:

[p438]   $$N_{cr,T} = \frac{1}{i_0^2} \left[ G I_t + \frac{\pi^2 E I_w}{L_{cr,T}^2} \right]$$

[p439]   $$G I_t = 80\,769 \times 1.02 \times 10^6 = 8.238 \times 10^{10}\text{ N mm}^2$$

[p440]   $$\frac{\pi^2 E I_w}{L_{cr,T}^2} = \frac{\pi^2 \times 210\,000 \times 7.37 \times 10^{11}}{7000^2} = 3.116 \times 10^{10}\text{ N mm}^2$$

[p441]   $$N_{cr,T} = \frac{8.238 \times 10^{10} + 3.116 \times 10^{10}}{16\,834} = 6.744 \times 10^6\text{ N} = 6744\text{ kN}$$

[p442]   $$\bar{\lambda}_T = \sqrt{\frac{A f_y}{N_{cr,T}}} = \sqrt{\frac{3002.5}{6744}} = 0.667$$

[p443]   Using curve b ($\alpha = 0.34$): $\chi_T \approx 0.806 \implies N_{b,T,Rd} \approx 2420\text{ kN}$.

[p444] - **Governing Buckling Resistance**:

[p445]   $$N_{b,Rd} = \min(2342.0, 2351.0, 2420.0) = \mathbf{2342.0\text{ kN}} \quad (\text{governed by major-axis buckling})$$

[p446] - **Verification**:

[p447]   $$\frac{N_{Ed}}{N_{b,Rd}} = \frac{1800.0}{2342.0} = \mathbf{0.769} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p449] ---

[p451] ### 4. CO2 Conclusion

[p452] The $254 \times 254 \times 89\text{ UKC}$ in Grade S275 is verified as **ADEQUATE** (governing utilization = $76.9\%$).

[p454] ---

[p455] ---

[p457] ## Benchmark CO3: 203 × 203 × 60 UKC Fixed-Pinned Column

[p459] ### 1. Design Data & Section Properties

[p460] - **Section**: $203 \times 203 \times 60\text{ UKC}$, Grade S355

[p461] - **Height**: $L = 4.50\text{ m}$, non-sway, fixed base and pinned top about both axes

[p462] - **Effective Buckling Length**: $L_{cr} = 0.85 L = 0.85 \times 4.50 = 3.825\text{ m}$ (both axes)

[p463] - **Design Action**: Concentric compression $N_{Ed} = 1300\text{ kN}$

[p464] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p465]   - $t_f = 14.2\text{ mm} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$, $\varepsilon = 0.814$, $\lambda_1 = 76.4$

[p466] - **Geometric Properties** [SCI P363]:

[p467]   - $h = 209.6\text{ mm}$, $b = 205.8\text{ mm}$, $t_w = 9.4\text{ mm}$, $t_f = 14.2\text{ mm}$, $r = 10.2\text{ mm}$, $d = 160.8\text{ mm}$

[p468]   - $A = 76.4\text{ cm}^2 = 7640\text{ mm}^2$, $i_y = 8.96\text{ cm} = 89.6\text{ mm}$, $i_z = 5.20\text{ cm} = 52.0\text{ mm}$

[p470] ---

[p472] ### 2. Section Classification & Minor-Axis Buckling Verification

[p473] - Flange: $c/t_f = \frac{205.8 - 9.4 - 2(10.2)}{2 \times 14.2} = 6.20 \le 9\varepsilon = 7.33 \implies \mathbf{Class\ 1}$.

[p474] - Web: $d/t_w = 160.8 / 9.4 = 17.11 \le 33\varepsilon = 26.86 \implies \mathbf{Class\ 1}$.

[p475]   $\therefore \text{Section is } \mathbf{Class\ 1}$.

[p476] - $N_{c,Rd} = A f_y / \gamma_{M0} = 7640 \times 355 \times 10^{-3} = 2712.2\text{ kN}$.

[p477] - **Minor-Axis Flexural Buckling ($z-z$)**:

[p478]   - $h/b = 209.6 / 205.8 = 1.018 \le 1.20$, $t_f \le 100\text{ mm} \implies$ **Curve c** ($\alpha = 0.49$)

[p479]   $$\lambda_z = \frac{L_{cr}}{i_z} = \frac{3825}{52.0} = 73.56$$

[p480]   $$\bar{\lambda}_z = \frac{73.56}{76.4} = 0.963$$

[p481]   $$\Phi_z = 0.5 \left[ 1 + 0.49(0.963 - 0.2) + 0.963^2 \right] = 0.5 [1 + 0.3739 + 0.9274] = 1.1506$$

[p482]   $$\chi_z = \frac{1}{1.1506 + \sqrt{1.1506^2 - 0.963^2}} = \frac{1}{1.1506 + \sqrt{1.3239 - 0.9274}} = \frac{1}{1.1506 + 0.6297} = 0.5617$$

[p483] - **Buckling Resistance** $N_{b,z,Rd}$:

[p484]   $$N_{b,z,Rd} = \chi_z N_{c,Rd} = 0.5617 \times 2712.2 = 1523.4\text{ kN}$$

[p485] - **Verification**:

[p486]   $$\frac{N_{Ed}}{N_{b,z,Rd}} = \frac{1300.0}{1523.4} = \mathbf{0.853} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p488] ---

[p490] ### 3. CO3 Conclusion

[p491] The $203 \times 203 \times 60\text{ UKC}$ in Grade S355 is verified as **ADEQUATE** (governing minor-axis buckling utilization = $85.3\%$).

[p493] ---

[p494] ---

[p496] ## Benchmark CO4: 250 × 150 × 10.0 Hot-Finished RHS Column

[p498] ### 1. Design Data & Section Properties

[p499] - **Section**: $250 \times 150 \times 10.0\text{ RHS}$, Hot-Finished, Grade S355H

[p500] - **Length**: $L = 6.00\text{ m}$, pin-ended about both axes ($L_{cr,y} = L_{cr,z} = 6.00\text{ m}$)

[p501] - **Design Action**: Concentric compression $N_{Ed} = 1150\text{ kN}$

[p502] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p503]   - $t = 10.0\text{ mm} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$, $\varepsilon = 0.814$, $\lambda_1 = 76.4$

[p504] - **Geometric Properties** [BS EN 10210-2 / SCI P363]:

[p505]   - Depth $h = 250\text{ mm}$, Width $b = 150\text{ mm}$, Thickness $t = 10.0\text{ mm}$

[p506]   - Area $A = 74.2\text{ cm}^2 = 7420\text{ mm}^2$

[p507]   - Radius of gyration: $i_y = 9.21\text{ cm} = 92.1\text{ mm}$, $i_z = 6.09\text{ cm} = 60.9\text{ mm}$

[p509] ---

[p511] ### 2. Section Classification & Minor-Axis Buckling

[p512] - Web ($250\text{ mm}$ faces): $c/t = (250 - 3 \times 10) / 10 = 22.0 \le 33\varepsilon = 26.86 \implies \mathbf{Class\ 1}$.

[p513] - Flange ($150\text{ mm}$ faces): $c/t = (150 - 3 \times 10) / 10 = 12.0 \le 33\varepsilon = 26.86 \implies \mathbf{Class\ 1}$.

[p514]   $\therefore \text{Section is } \mathbf{Class\ 1}$.

[p515] - $N_{c,Rd} = A f_y / \gamma_{M0} = 7420 \times 355 \times 10^{-3} = 2634.1\text{ kN}$.

[p516] - **Buckling Curve** [BS EN 1993-1-1 Table 6.2]:

[p517]   Hot-finished hollow sections $\implies$ **Curve a** ($\alpha = 0.21$) for both axes.

[p518] - **Minor-Axis Buckling ($z-z$, $i_z = 60.9\text{ mm}$)**:

[p519]   $$\lambda_z = \frac{6000}{60.9} = 98.52 \implies \bar{\lambda}_z = \frac{98.52}{76.4} = 1.290$$

[p520]   $$\Phi_z = 0.5 \left[ 1 + 0.21(1.290 - 0.2) + 1.290^2 \right] = 0.5 [1 + 0.2289 + 1.6641] = 1.4465$$

[p521]   $$\chi_z = \frac{1}{1.4465 + \sqrt{1.4465^2 - 1.290^2}} = \frac{1}{1.4465 + \sqrt{2.0924 - 1.6641}} = \frac{1}{1.4465 + 0.6544} = 0.4760$$

[p522] - **Buckling Resistance** $N_{b,z,Rd}$:

[p523]   $$N_{b,z,Rd} = \chi_z N_{c,Rd} = 0.4760 \times 2634.1 = 1253.8\text{ kN}$$

[p524] - **Verification**:

[p525]   $$\frac{N_{Ed}}{N_{b,z,Rd}} = \frac{1150.0}{1253.8} = \mathbf{0.917} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p527] ---

[p529] ### 3. CO4 Conclusion

[p530] The $250 \times 150 \times 10.0\text{ RHS}$ in Grade S355H is verified as **ADEQUATE** (governing minor-axis buckling utilization = $91.7\%$).

[p532] ---

[p533] ---

[p535] ## Benchmark CO5: 406 × 178 × 74 UKB Strut

[p537] ### 1. Design Data & Section Properties

[p538] - **Section**: $406 \times 178 \times 74\text{ UKB}$, Grade S275

[p539] - **Length**: $L = 3.00\text{ m}$, pin-ended strut about both axes ($L_{cr,y} = L_{cr,z} = 3.00\text{ m}$)

[p540] - **Design Action**: Concentric compression $N_{Ed} = 1400\text{ kN}$

[p541] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p542]   - $t_f = 16.0\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$, $\varepsilon = 0.924$, $\lambda_1 = 86.8$

[p543] - **Geometric Properties** [SCI P363]:

[p544]   - $h = 412.8\text{ mm}$, $b = 179.5\text{ mm}$, $t_w = 9.5\text{ mm}$, $t_f = 16.0\text{ mm}$, $r = 10.2\text{ mm}$, $d = 360.4\text{ mm}$

[p545]   - $A = 94.5\text{ cm}^2 = 9450\text{ mm}^2$, $i_y = 17.0\text{ cm} = 170\text{ mm}$, $i_z = 4.10\text{ cm} = 41.0\text{ mm}$

[p547] ---

[p549] ### 2. Section Classification & Minor-Axis Buckling Verification

[p550] - Flange: $c/t_f = \frac{179.5 - 9.5 - 2(10.2)}{2 \times 16.0} = 4.67 \le 9\varepsilon = 8.32 \implies \mathbf{Class\ 1}$.

[p551] - Web: $d/t_w = 360.4 / 9.5 = 37.94 \le 33\varepsilon = 30.49 \implies \mathbf{Class\ 2}$ (since $\le 38\varepsilon = 35.1$ or Class 3 limit $\le 42\varepsilon = 38.8$). Under pure compression, $37.94 \le 42(0.924) = 38.81 \implies \mathbf{Class\ 3}$.

[p552]   $\therefore \text{Section is } \mathbf{Class\ 3}$ under pure compression ($A_{eff} = A$).

[p553] - Cross-section squash load:

[p554]   $$N_{c,Rd} = \frac{A f_y}{\gamma_{M0}} = \frac{9450 \times 275}{1.00} \times 10^{-3} = 2598.8\text{ kN}$$

[p555] - **Buckling Curve** [Table 6.2]:

[p556]   $h/b = 412.8 / 179.5 = 2.30 > 1.20$, $t_f \le 40\text{ mm} \implies$ Minor axis ($z-z$): **Curve b** ($\alpha = 0.34$).

[p557] - **Minor-Axis Flexural Buckling ($z-z$)**:

[p558]   $$\lambda_z = \frac{L_{cr}}{i_z} = \frac{3000}{41.0} = 73.17$$

[p559]   $$\bar{\lambda}_z = \frac{73.17}{86.8} = 0.843$$

[p560]   $$\Phi_z = 0.5 \left[ 1 + 0.34(0.843 - 0.2) + 0.843^2 \right] = 0.5 [1 + 0.2186 + 0.7106] = 0.9646$$

[p561]   $$\chi_z = \frac{1}{0.9646 + \sqrt{0.9646^2 - 0.843^2}} = \frac{1}{0.9646 + \sqrt{0.9305 - 0.7106}} = \frac{1}{0.9646 + 0.4689} = 0.6976$$

[p562] - **Buckling Resistance** $N_{b,z,Rd}$:

[p563]   $$N_{b,z,Rd} = \chi_z N_{c,Rd} = 0.6976 \times 2598.8 = 1812.9\text{ kN}$$

[p564] - **Verification**:

[p565]   $$\frac{N_{Ed}}{N_{b,z,Rd}} = \frac{1400.0}{1812.9} = \mathbf{0.772} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p567] ---

[p569] ### 3. CO5 Conclusion

[p570] The $406 \times 178 \times 74\text{ UKB}$ in Grade S275 is verified as **ADEQUATE** (governing minor-axis buckling utilization = $77.2\%$).

[p572] ---

[p573] ---

[p575] # SECTION 3: BEAM-COLUMNS (BC1 – BC5)

[p577] ---

[p579] ## Benchmark BC1: 254 × 254 × 73 UKC under Axial Load and Biaxial Moments (Annex B Method)

[p581] ### 1. Design Data & Section Properties

[p582] - **Section**: $254 \times 254 \times 73\text{ UKC}$, Grade S275

[p583] - **Length**: $L = 5.00\text{ m}$, pin-ended about both axes, no intermediate restraint

[p584] - **Design Actions (ULS)**:

[p585]   - Axial compression: $N_{Ed} = 900.0\text{ kN}$

[p586]   - Top end moments: $M_{y,Ed} = 60.0\text{ kNm}$, $M_{z,Ed} = 5.0\text{ kNm}$

[p587]   - Bottom end moments: $0\text{ kNm}$ ($\psi_y = 0$, $\psi_z = 0$)

[p588] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p589]   - $t_f = 14.2\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$, $\varepsilon = 0.924$, $\lambda_1 = 86.8$

[p590] - **Geometric Properties** [SCI P363]:

[p591]   - $h = 254.1\text{ mm}$, $b = 254.6\text{ mm}$, $t_w = 8.6\text{ mm}$, $t_f = 14.2\text{ mm}$, $r = 12.7\text{ mm}$, $d = 200.3\text{ mm}$

[p592]   - $A = 93.1\text{ cm}^2 = 9310\text{ mm}^2$, $i_y = 11.1\text{ cm}$, $i_z = 6.48\text{ cm}$

[p593]   - $W_{pl,y} = 992\text{ cm}^3 = 9.92 \times 10^5\text{ mm}^3$, $W_{pl,z} = 457\text{ cm}^3 = 4.57 \times 10^5\text{ mm}^3$

[p594]   - $I_t = 57.6\text{ cm}^4$, $I_w = 3.99 \times 10^{11}\text{ mm}^6$

[p596] ---

[p598] ### 2. Section Classification & Pure Resistances

[p599] - Flange: $c/t_f = \frac{254.6 - 8.6 - 2(12.7)}{2 \times 14.2} = 7.77 \le 9\varepsilon = 8.32 \implies \mathbf{Class\ 1}$.

[p600] - Web: Under combined compression ($N_{Ed}/(A f_y) = 900 / (9310 \times 275 \times 10^{-3}) = 900/2560 = 0.352$) and bending: $\alpha = 0.5(1 + 0.352) = 0.676$.

[p601]   $d/t_w = 200.3 / 8.6 = 23.3 \le \frac{396\varepsilon}{13\alpha - 1} = \frac{365.9}{7.788} = 47.0 \implies \mathbf{Class\ 1}$.

[p602]   $\therefore \text{Section is } \mathbf{Class\ 1}$.

[p603] - **Section Capacities**:

[p604]   $$N_{Rk} = 9310 \times 275 \times 10^{-3} = 2560.3\text{ kN}$$

[p605]   $$M_{y,Rk} = 9.92 \times 10^5 \times 275 \times 10^{-6} = 272.8\text{ kNm}$$

[p606]   $$M_{z,Rk} = 4.57 \times 10^5 \times 275 \times 10^{-6} = 125.7\text{ kNm}$$

[p608] ---

[p610] ### 3. Member Buckling Reductions ($\chi_y, \chi_z, \chi_{LT}$)

[p611] - $h/b = 254.1/254.6 = 0.998 \le 1.2$, $t_f \le 100\text{ mm}$:

[p612]   - Major axis: Curve b ($\alpha = 0.34$), Minor axis: Curve c ($\alpha = 0.49$)

[p613] - **Major Axis Buckling**:

[p614]   $$\lambda_y = 5000 / 111 = 45.05 \implies \bar{\lambda}_y = 45.05 / 86.8 = 0.519 \implies \chi_y = 0.892$$

[p615] - **Minor Axis Buckling**:

[p616]   $$\lambda_z = 5000 / 64.8 = 77.16 \implies \bar{\lambda}_z = 77.16 / 86.8 = 0.889$$

[p617]   $$\Phi_z = 0.5 [1 + 0.49(0.889 - 0.2) + 0.889^2] = 1.064 \implies \chi_z = 0.605$$

[p618] - **LTB Reduction $\chi_{LT}$**:

[p619]   Moment varies linearly from $60\text{ kNm}$ to $0$ ($\psi = 0$) $\implies C_1 = 1.77$.

[p620]   Computing $M_{cr}$:

[p621]   $$\frac{\pi^2 E I_z}{L^2} = \frac{\pi^2 \times 210\,000 \times 39.09 \times 10^6}{5000^2} = 3241\text{ kN}$$

[p622]   $M_{cr} \approx 1.77 \times 440\text{ kNm} = 779\text{ kNm} \implies \bar{\lambda}_{LT} = \sqrt{272.8/779} = 0.592$.

[p623]   For UC section, Curve b: $\chi_{LT} \approx 0.920$, $\chi_{LT,mod} \approx 0.940$.

[p625] ---

[p627] ### 4. Annex B Interaction Factors ($k_{yy}, k_{yz}, k_{zy}, k_{zz}$) [Table B.1 & B.2]

[p628] - Equivalent uniform moment factors ($\psi = 0$):

[p629]   $$C_{my} = 0.6 + 0.4 \psi = 0.60 \ge 0.40$$

[p630]   $$C_{mz} = 0.6 + 0.4 \psi = 0.60 \ge 0.40$$

[p631]   $$C_{mLT} = 0.6 + 0.4 \psi = 0.60 \ge 0.40$$

[p632] - Interaction factor $k_{yy}$ [Table B.1]:

[p633]   $$k_{yy} = C_{my} \left[ 1 + (\bar{\lambda}_y - 0.2) \frac{N_{Ed}}{\chi_y N_{Rk}/\gamma_{M1}} \right] = 0.60 \left[ 1 + (0.519 - 0.2) \frac{900}{0.892 \times 2560.3} \right] = 0.60 [1 + 0.319(0.394)] = 0.675$$

[p634] - Interaction factor $k_{zz}$ [Table B.1]:

[p635]   $$k_{zz} = C_{mz} \left[ 1 + (2 \bar{\lambda}_z - 0.6) \frac{N_{Ed}}{\chi_z N_{Rk}/\gamma_{M1}} \right] = 0.60 \left[ 1 + (2(0.889) - 0.6) \frac{900}{0.605 \times 2560.3} \right] = 0.60 [1 + 1.178(0.581)] = 1.011$$

[p636] - Interaction factor $k_{yz} = 0.6 k_{zz} = 0.6 \times 1.011 = 0.607$.

[p637] - Interaction factor $k_{zy}$ [Table B.2 for member susceptible to torsional deformation]:

[p638]   $$k_{zy} = \left[ 1 - \frac{0.1 \bar{\lambda}_z}{C_{mLT} - 0.25} \frac{N_{Ed}}{\chi_z N_{Rk}/\gamma_{M1}} \right] = 1 - \frac{0.1(0.889)}{0.60 - 0.25} (0.581) = 1 - 0.254(0.581) = 0.852 \ge \left[1 - \frac{0.1}{C_{mLT}-0.25}\frac{N_{Ed}}{\chi_z N_{Rk}}\right]$$

[p640] ---

[p642] ### 5. Eurocode 3 Member Verification Equations [Eqs. (6.61) & (6.62)]

[p643] - **Major Axis Check [Eq. (6.61)]**:

[p644]   $$\frac{N_{Ed}}{\chi_y N_{Rk}/\gamma_{M1}} + k_{yy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} + k_{yz} \frac{M_{z,Ed}}{M_{z,Rk}/\gamma_{M1}}$$

[p645]   $$= \frac{900.0}{0.892 \times 2560.3} + 0.675 \frac{60.0}{0.940 \times 272.8} + 0.607 \frac{5.0}{125.7} = 0.394 + 0.158 + 0.024 = \mathbf{0.576} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p646] - **Minor Axis Check [Eq. (6.62)]**:

[p647]   $$\frac{N_{Ed}}{\chi_z N_{Rk}/\gamma_{M1}} + k_{zy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} + k_{zz} \frac{M_{z,Ed}}{M_{z,Rk}/\gamma_{M1}}$$

[p648]   $$= \frac{900.0}{0.605 \times 2560.3} + 0.852 \frac{60.0}{0.940 \times 272.8} + 1.011 \frac{5.0}{125.7} = 0.581 + 0.199 + 0.040 = \mathbf{0.820} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p650] ---

[p652] ### 6. BC1 Conclusion

[p653] The $254 \times 254 \times 73\text{ UKC}$ in Grade S275 satisfies both stability interaction equations (governing Eq. (6.62) utilization = $82.0\%$). **Result: ADEQUATE.**

[p655] ---

[p656] ---

[p658] ## Benchmark BC2: 305 × 305 × 118 UKC Column in Double Curvature

[p660] ### 1. Design Data & Section Properties

[p661] - **Section**: $305 \times 305 \times 118\text{ UKC}$, Grade S355

[p662] - **Storey Height**: $L = 4.50\text{ m}$, braced frame, restrained only at floor levels ($L_{cr} = 4.50\text{ m}$)

[p663] - **Design Actions (ULS)**:

[p664]   - Axial compression: $N_{Ed} = 2200\text{ kN}$

[p665]   - Major-axis end moments: $M_{y,Ed,top} = 180.0\text{ kNm}$, $M_{y,Ed,bottom} = -90.0\text{ kNm}$ (double curvature, $\psi = -0.50$)

[p666] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p667]   - $t_f = 18.7\text{ mm} > 16\text{ mm} \implies f_y = 345\text{ N/mm}^2$

[p668] - **Geometric Properties** [SCI P363]:

[p669]   - $A = 150.0\text{ cm}^2$, $i_y = 13.6\text{ cm}$, $i_z = 7.76\text{ cm}$

[p670]   - $W_{pl,y} = 1960\text{ cm}^3 = 1.960 \times 10^6\text{ mm}^3$, $N_{Rk} = 15\,000 \times 345 \times 10^{-3} = 5175.0\text{ kN}$

[p671]   - $M_{y,Rk} = 1.960 \times 10^6 \times 345 \times 10^{-6} = 676.2\text{ kNm}$

[p673] ---

[p675] ### 2. Buckling Capacities & Interaction Factors

[p676] - Section is Class 1.

[p677] - **Buckling Reductions ($L = 4.50\text{ m}$)**:

[p678]   - $\lambda_y = 4500 / 136 = 33.09 \implies \bar{\lambda}_y = 33.09 / 77.49 = 0.427 \implies \chi_y = 0.932$ (curve b)

[p679]   - $\lambda_z = 4500 / 77.6 = 57.99 \implies \bar{\lambda}_z = 57.99 / 77.49 = 0.748 \implies \chi_z = 0.702$ (curve c)

[p680] - **LTB Reduction $\chi_{LT}$**:

[p681]   Double curvature with $\psi = -0.50 \implies C_1 \approx 2.60$.

[p682]   $M_{cr} \gg 1500\text{ kNm} \implies \bar{\lambda}_{LT} \le 0.40 \implies \chi_{LT} = 1.00$.

[p683] - **Equivalent Moment Factors (Annex B)**:

[p684]   $$C_{my} = 0.6 + 0.4 \psi = 0.6 + 0.4(-0.5) = 0.40 \ge 0.40$$

[p685]   $$C_{mLT} = 0.6 + 0.4 \psi = 0.40 \ge 0.40$$

[p686] - **Interaction Factors ($k_{yy}, k_{zy}$)**:

[p687]   $$k_{yy} = C_{my} \left[ 1 + (\bar{\lambda}_y - 0.2)\frac{N_{Ed}}{\chi_y N_{Rk}} \right] = 0.40 \left[ 1 + (0.427 - 0.2)\frac{2200}{0.932 \times 5175} \right] = 0.40 [1 + 0.227(0.456)] = 0.441$$

[p688]   $$k_{zy} = \left[ 1 - \frac{0.1 \bar{\lambda}_z}{C_{mLT} - 0.25} \frac{N_{Ed}}{\chi_z N_{Rk}} \right] = 1 - \frac{0.1(0.748)}{0.40 - 0.25} \frac{2200}{0.702 \times 5175} = 1 - 0.499(0.606) = 0.698$$

[p690] ---

[p692] ### 3. Stability Verification Equations

[p693] - **Eq. (6.61)**:

[p694]   $$\frac{N_{Ed}}{\chi_y N_{Rk}/\gamma_{M1}} + k_{yy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} = \frac{2200}{0.932 \times 5175} + 0.441 \frac{180.0}{1.00 \times 676.2} = 0.456 + 0.117 = \mathbf{0.573} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p695] - **Eq. (6.62)**:

[p696]   $$\frac{N_{Ed}}{\chi_z N_{Rk}/\gamma_{M1}} + k_{zy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} = \frac{2200}{0.702 \times 5175} + 0.698 \frac{180.0}{1.00 \times 676.2} = 0.606 + 0.186 = \mathbf{0.792} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p698] ---

[p700] ### 4. BC2 Conclusion

[p701] The $305 \times 305 \times 118\text{ UKC}$ in Grade S355 is verified as **ADEQUATE** (governing utilization = $79.2\%$).

[p703] ---

[p704] ---

[p706] ## Benchmark BC3: 406 × 178 × 60 UKB Beam-Column with Purlin Restraints

[p708] ### 1. Design Data & Section Properties

[p709] - **Section**: $406 \times 178 \times 60\text{ UKB}$, Grade S275

[p710] - **Span**: $L = 9.00\text{ m}$, pin-ended. Purlins at $3.00\text{ m}$ centres restrain the compression flange laterally and torsionally

[p711] - **Design Actions (ULS)**:

[p712]   - Axial compression: $N_{Ed} = 250.0\text{ kN}$

[p713]   - Mid-span moment from UDL: $M_{y,Ed} = 220.0\text{ kNm}$

[p714]   - Support vertical shear: $V_{z,Ed} = 98.0\text{ kN}$

[p715] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p716]   - $t_f = 12.8\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$, $\varepsilon = 0.924$, $\lambda_1 = 86.8$

[p717] - **Geometric Properties** [SCI P363]:

[p718]   - $h = 406.4\text{ mm}$, $b = 177.9\text{ mm}$, $t_w = 7.9\text{ mm}$, $t_f = 12.8\text{ mm}$, $A = 76.5\text{ cm}^2 = 7650\text{ mm}^2$

[p719]   - $i_y = 16.8\text{ cm}$, $i_z = 3.97\text{ cm}$, $W_{pl,y} = 1199\text{ cm}^3$, $I_t = 33.8\text{ cm}^4$, $I_w = 4.66 \times 10^{11}\text{ mm}^6$

[p720]   - $N_{Rk} = 7650 \times 275 \times 10^{-3} = 2103.8\text{ kN}$

[p721]   - $M_{y,Rk} = 1.199 \times 10^6 \times 275 \times 10^{-6} = 329.7\text{ kNm}$

[p723] ---

[p725] ### 2. Buckling Reductions & Segment Verification

[p726] - Section is Class 1.

[p727] - **Major Axis Buckling ($L_{cr,y} = 9.00\text{ m}$)**:

[p728]   $$\lambda_y = 9000 / 168 = 53.57 \implies \bar{\lambda}_y = 53.57 / 86.8 = 0.617 \implies \chi_y = 0.852 \quad (\text{curve a})$$

[p729] - **Minor Axis Buckling ($L_{cr,z} = 3.00\text{ m}$)**:

[p730]   $$\lambda_z = 3000 / 39.7 = 75.57 \implies \bar{\lambda}_z = 75.57 / 86.8 = 0.871 \implies \chi_z = 0.617 \quad (\text{curve b})$$

[p731] - **LTB of Critical Central Segment ($L_b = 3.00\text{ m}$)**:

[p732]   Moment across central $3\text{ m}$ varies from $195.6\text{ kNm}$ to $220\text{ kNm}$ ($C_1 \approx 1.05$).

[p733]   $$M_{cr} \approx 620\text{ kNm} \implies \bar{\lambda}_{LT} = \sqrt{329.7 / 620} = 0.729 \implies \chi_{LT,mod} \approx 0.835$$

[p734]   $$M_{b,Rd} = 0.835 \times 329.7 = 275.3\text{ kNm}$$

[p735] - **Equivalent Moment Factors & $k_{yy}$**:

[p736]   For UDL: $C_{my} = 0.95$, $C_{mLT} = 0.95$.

[p737]   $$k_{yy} = 0.95 \left[ 1 + (0.617 - 0.2)\frac{250}{0.852 \times 2103.8} \right] = 0.95 [1 + 0.417(0.139)] = 1.005$$

[p738]   $$k_{zy} \approx 0.95 \left[ 1 - \frac{0.1 \times 0.871}{0.95 - 0.25} (0.193) \right] \approx 0.927$$

[p740] ---

[p742] ### 3. Stability Checks

[p743] - **Major Axis Stability [Eq. (6.61)]**:

[p744]   $$\frac{N_{Ed}}{\chi_y N_{Rk}/\gamma_{M1}} + k_{yy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} = \frac{250}{0.852 \times 2103.8} + 1.005 \frac{220.0}{275.3} = 0.139 + 0.803 = \mathbf{0.942} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p745] - **Minor Axis Stability [Eq. (6.62)]**:

[p746]   $$\frac{N_{Ed}}{\chi_z N_{Rk}/\gamma_{M1}} + k_{zy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} = \frac{250}{0.617 \times 2103.8} + 0.927 \frac{220.0}{275.3} = 0.193 + 0.741 = \mathbf{0.934} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p748] ---

[p750] ### 4. BC3 Conclusion

[p751] The $406 \times 178 \times 60\text{ UKB}$ in Grade S275 is verified as **ADEQUATE** (governing utilization = $94.2\%$).

[p753] ---

[p754] ---

[p756] ## Benchmark BC4: 300 × 200 × 10.0 Hot-Finished RHS under Compression and Biaxial Bending

[p758] ### 1. Design Data & Section Properties

[p759] - **Section**: $300 \times 200 \times 10.0\text{ RHS}$, Hot-Finished, Grade S355H

[p760] - **Length**: $L = 5.00\text{ m}$, pin-ended about both axes, no intermediate restraint

[p761] - **Design Actions (ULS)**:

[p762]   - Axial compression: $N_{Ed} = 1100.0\text{ kN}$

[p763]   - Top end moments: $M_{y,Ed} = 120.0\text{ kNm}$, $M_{z,Ed} = 40.0\text{ kNm}$

[p764]   - Bottom end moments: $0\text{ kNm}$ ($\psi = 0$)

[p765] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p766]   - $t = 10.0\text{ mm} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$, $\varepsilon = 0.814$, $\lambda_1 = 76.4$

[p767] - **Geometric Properties** [SCI P363]:

[p768]   - $h = 300\text{ mm}$, $b = 200\text{ mm}$, $t = 10.0\text{ mm}$, $A = 94.2\text{ cm}^2 = 9420\text{ mm}^2$

[p769]   - $i_y = 11.4\text{ cm}$, $i_z = 8.24\text{ cm}$

[p770]   - $W_{pl,y} = 941\text{ cm}^3 = 9.41 \times 10^5\text{ mm}^3$, $W_{pl,z} = 712\text{ cm}^3 = 7.12 \times 10^5\text{ mm}^3$

[p771]   - Capacities:

[p772]     $$N_{Rk} = 9420 \times 355 \times 10^{-3} = 3344.1\text{ kN}$$

[p773]     $$M_{y,Rk} = 9.41 \times 10^5 \times 355 \times 10^{-6} = 334.1\text{ kNm}$$

[p774]     $$M_{z,Rk} = 7.12 \times 10^5 \times 355 \times 10^{-6} = 252.8\text{ kNm}$$

[p776] ---

[p778] ### 2. Section Classification & Buckling Reductions

[p779] - RHS sections in hot-finished steel are not susceptible to LTB ($\chi_{LT} = 1.00$). Section is Class 1.

[p780] - **Buckling Reductions** (Curve a, $\alpha = 0.21$):

[p781]   - $\lambda_y = 5000 / 114 = 43.86 \implies \bar{\lambda}_y = 43.86 / 76.4 = 0.574 \implies \chi_y = 0.899$

[p782]   - $\lambda_z = 5000 / 82.4 = 60.68 \implies \bar{\lambda}_z = 60.68 / 76.4 = 0.794 \implies \chi_z = 0.781$

[p784] ---

[p786] ### 3. Annex B Interaction Factors for Hollow Sections

[p787] - $C_{my} = C_{mz} = 0.6 + 0.4(0) = 0.60$.

[p788] - $k_{yy} = C_{my} [1 + (\bar{\lambda}_y - 0.2)\frac{N_{Ed}}{\chi_y N_{Rk}}] = 0.60 [1 + (0.574 - 0.2)\frac{1100}{0.899 \times 3344.1}] = 0.60 [1 + 0.374(0.366)] = 0.682$.

[p789] - $k_{zz} = C_{mz} [1 + (\bar{\lambda}_z - 0.2)\frac{N_{Ed}}{\chi_z N_{Rk}}] = 0.60 [1 + (0.794 - 0.2)\frac{1100}{0.781 \times 3344.1}] = 0.60 [1 + 0.594(0.421)] = 0.750$.

[p790] - For hollow sections: $k_{yz} = 0.6 k_{zz} = 0.6 \times 0.750 = 0.450$; $k_{zy} = 0.6 k_{yy} = 0.6 \times 0.682 = 0.409$.

[p792] ---

[p794] ### 4. Member Stability Verification Equations

[p795] - **Eq. (6.61)**:

[p796]   $$\frac{N_{Ed}}{\chi_y N_{Rk}/\gamma_{M1}} + k_{yy} \frac{M_{y,Ed}}{M_{y,Rk}/\gamma_{M1}} + k_{yz} \frac{M_{z,Ed}}{M_{z,Rk}/\gamma_{M1}}$$

[p797]   $$= \frac{1100.0}{0.899 \times 3344.1} + 0.682 \frac{120.0}{334.1} + 0.450 \frac{40.0}{252.8} = 0.366 + 0.245 + 0.071 = \mathbf{0.682} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p798] - **Eq. (6.62)**:

[p799]   $$\frac{N_{Ed}}{\chi_z N_{Rk}/\gamma_{M1}} + k_{zy} \frac{M_{y,Ed}}{M_{y,Rk}/\gamma_{M1}} + k_{zz} \frac{M_{z,Ed}}{M_{z,Rk}/\gamma_{M1}}$$

[p800]   $$= \frac{1100.0}{0.781 \times 3344.1} + 0.409 \frac{120.0}{334.1} + 0.750 \frac{40.0}{252.8} = 0.421 + 0.147 + 0.119 = \mathbf{0.687} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p802] ---

[p804] ### 5. BC4 Conclusion

[p805] The $300 \times 200 \times 10.0\text{ RHS}$ in Grade S355H is verified as **ADEQUATE** (governing utilization = $68.7\%$).

[p807] ---

[p808] ---

[p810] ## Benchmark BC5: 203 × 203 × 52 UKC Column with Intermediate Restraint

[p812] ### 1. Design Data & Section Properties

[p813] - **Section**: $203 \times 203 \times 52\text{ UKC}$, Grade S355

[p814] - **Total Length**: $L = 6.00\text{ m}$, pin-ended, mid-height restraint against minor-axis displacement and twist ($z = 3.00\text{ m}$)

[p815] - **Design Actions (ULS)**:

[p816]   - Axial load: $N_{Ed} = 600.0\text{ kN}$

[p817]   - Top end moments: $M_{y,Ed} = 40.0\text{ kNm}$, $M_{z,Ed} = 12.0\text{ kNm}$

[p818]   - Mid-height moments: $M_{y,Ed,mid} = 20.0\text{ kNm}$, $M_{z,Ed,mid} = 6.0\text{ kNm}$ ($\psi = 0.50$ in upper $3.0\text{ m}$ segment)

[p819] - **Material Strength** [BS EN 1993-1-1 Table 3.1]:

[p820]   - $t_f = 12.5\text{ mm} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$, $\varepsilon = 0.814$, $\lambda_1 = 76.4$

[p821] - **Geometric Properties** [SCI P363]:

[p822]   - $A = 66.3\text{ cm}^2 = 6630\text{ mm}^2$, $i_y = 8.91\text{ cm}$, $i_z = 5.16\text{ cm}$

[p823]   - $W_{pl,y} = 567\text{ cm}^3 = 5.67 \times 10^5\text{ mm}^3$, $W_{pl,z} = 261\text{ cm}^3 = 2.61 \times 10^5\text{ mm}^3$

[p824]   - $N_{Rk} = 6630 \times 355 \times 10^{-3} = 2353.7\text{ kN}$

[p825]   - $M_{y,Rk} = 5.67 \times 10^5 \times 355 \times 10^{-6} = 201.3\text{ kNm}$

[p826]   - $M_{z,Rk} = 2.61 \times 10^5 \times 355 \times 10^{-6} = 92.7\text{ kNm}$

[p828] ---

[p830] ### 2. Segment Analysis & Buckling Capacities

[p831] - **Major Axis Buckling ($L_{cr,y} = 6.00\text{ m}$)**:

[p832]   $$\lambda_y = 6000 / 89.1 = 67.34 \implies \bar{\lambda}_y = 67.34 / 76.4 = 0.881 \implies \chi_y = 0.686 \quad (\text{curve b})$$

[p833] - **Minor Axis Buckling ($L_{cr,z} = 3.00\text{ m}$ for critical upper segment)**:

[p834]   $$\lambda_z = 3000 / 51.6 = 58.14 \implies \bar{\lambda}_z = 58.14 / 76.4 = 0.761 \implies \chi_z = 0.693 \quad (\text{curve c})$$

[p835] - **LTB of Upper Segment ($L_b = 3.00\text{ m}$)**:

[p836]   $\psi = 0.50 \implies C_1 \approx 1.32 \implies M_{cr} \approx 510\text{ kNm} \implies \bar{\lambda}_{LT} \approx 0.628 \implies \chi_{LT} \approx 0.900$.

[p837] - **Equivalent Moment Factors & $k_{ij}$**:

[p838]   $\psi = 0.50 \implies C_{my} = C_{mz} = C_{mLT} = 0.6 + 0.4(0.5) = 0.80$.

[p839]   $$k_{yy} = 0.80 \left[ 1 + (0.881 - 0.2)\frac{600}{0.686 \times 2353.7} \right] = 0.80 [1 + 0.681(0.372)] = 1.003$$

[p840]   $$k_{zz} = 0.80 \left[ 1 + (2 \times 0.761 - 0.6)\frac{600}{0.693 \times 2353.7} \right] = 0.80 [1 + 0.922(0.368)] = 1.071$$

[p841]   $$k_{yz} = 0.6 k_{zz} = 0.643$$

[p842]   $$k_{zy} = 1 - \frac{0.1(0.761)}{0.80 - 0.25} (0.368) = 0.949$$

[p844] ---

[p846] ### 3. Stability Verification Equations

[p847] - **Eq. (6.61)**:

[p848]   $$\frac{N_{Ed}}{\chi_y N_{Rk}/\gamma_{M1}} + k_{yy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} + k_{yz} \frac{M_{z,Ed}}{M_{z,Rk}/\gamma_{M1}}$$

[p849]   $$= \frac{600.0}{0.686 \times 2353.7} + 1.003 \frac{40.0}{0.900 \times 201.3} + 0.643 \frac{12.0}{92.7} = 0.372 + 0.221 + 0.083 = \mathbf{0.676} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p850] - **Eq. (6.62)**:

[p851]   $$\frac{N_{Ed}}{\chi_z N_{Rk}/\gamma_{M1}} + k_{zy} \frac{M_{y,Ed}}{\chi_{LT} M_{y,Rk}/\gamma_{M1}} + k_{zz} \frac{M_{z,Ed}}{M_{z,Rk}/\gamma_{M1}}$$

[p852]   $$= \frac{600.0}{0.693 \times 2353.7} + 0.949 \frac{40.0}{0.900 \times 201.3} + 1.071 \frac{12.0}{92.7} = 0.368 + 0.209 + 0.139 = \mathbf{0.716} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p854] ---

[p856] ### 4. BC5 Conclusion

[p857] The $203 \times 203 \times 52\text{ UKC}$ in Grade S355 is verified as **ADEQUATE** (governing utilization = $71.6\%$).

[p859] ---

[p860] ---

[p862] # SECTION 4: CONNECTIONS (CN1 – CN5)

[p864] ---

[p866] ## Benchmark CN1: Fin Plate Joint (406 × 178 × 60 UKB to 254 × 254 × 89 UKC Flange)

[p868] ### 1. Connection Details & Material Properties

[p869] - **Supported Beam**: $406 \times 178 \times 60\text{ UKB}$ ($t_w = 7.9\text{ mm}$, S275, $f_y = 275\text{ N/mm}^2$, $f_u = 430\text{ N/mm}^2$)

[p870] - **Supporting Column**: $254 \times 254 \times 89\text{ UKC}$ ($t_f = 17.3\text{ mm}$, S275, $f_y = 265\text{ N/mm}^2$, $f_u = 410\text{ N/mm}^2$)

[p871] - **Fin Plate**: $290\text{ mm}$ high $\times 100\text{ mm}$ wide $\times 10\text{ mm}$ thick, Grade S275 ($f_{yp} = 275\text{ N/mm}^2$, $f_{up} = 430\text{ N/mm}^2$)

[p872] - **Fasteners**: 1 vertical line of 4 No. M20 class 8.8 bolts ($d = 20\text{ mm}$, $d_0 = 22\text{ mm}$, $A_s = 245\text{ mm}^2$, $f_{ub} = 800\text{ N/mm}^2$)

[p873] - **Geometry**: Pitch $p_1 = 70\text{ mm}$; Fin plate end distance $e_1 = 40\text{ mm}$; Fin plate edge distance $e_2 = 50\text{ mm}$

[p874] - **Welds**: Double fillet weld to column flange, leg length $s = 8\text{ mm} \implies$ throat thickness $a = 8/\sqrt{2} \approx 5.66\text{ mm}$

[p875] - **Design Actions**: Shear $V_{Ed} = 250\text{ kN}$; Tying force $F_{Ed} = 80\text{ kN}$ (separate checks)

[p876] - **Safety Factors**: $\gamma_{M0} = 1.00$, $\gamma_{M2} = 1.25$

[p878] ---

[p880] ### 2. Shear Capacity Checks ($V_{Ed} = 250\text{ kN}$)

[p881] - **Bolt Shear Resistance (Single Shear per Bolt)** [BS EN 1993-1-8 Table 3.4]:

[p882]   $$F_{v,Rd} = \frac{\alpha_v f_{ub} A_s}{\gamma_{M2}} = \frac{0.6 \times 800 \times 245}{1.25} \times 10^{-3} = 94.08\text{ kN}$$

[p883]   For 4 bolts: $V_{Rd,bolts} = 4 \times 94.08 = 376.3\text{ kN}$.

[p884]   Taking bolt eccentricity into account ($e = 50\text{ mm}$ from weld):

[p885]   Elastic bolt modulus: $Z_{bolts} = \sum z_i^2 / z_{max} = 2(105^2 + 35^2)/105 = 233.3\text{ mm}$.

[p886]   Equivalent shear per bolt:

[p887]   $$F_{Ed,bolt} = \sqrt{\left(\frac{250}{4}\right)^2 + \left(\frac{250 \times 50 \times 105}{2(105^2+35^2)}\right)^2} = \sqrt{62.5^2 + 53.6^2} = 82.3\text{ kN} \le 94.08\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p888] - **Bearing Resistance on Fin Plate ($t_p = 10\text{ mm}$)**:

[p889]   - End bolts: $\alpha_b = \min\left(\frac{e_1}{3 d_0}, \frac{f_{ub}}{f_u}, 1.0\right) = \min\left(\frac{40}{66}, \frac{800}{430}, 1.0\right) = 0.606$

[p890]   - $k_1 = \min\left(2.8\frac{e_2}{d_0} - 1.7, 2.5\right) = \min\left(2.8\frac{50}{22}-1.7, 2.5\right) = 2.5$

[p891]   $$F_{b,Rd,end} = \frac{k_1 \alpha_b f_{up} d t_p}{\gamma_{M2}} = \frac{2.5 \times 0.606 \times 430 \times 20 \times 10}{1.25} \times 10^{-3} = 104.2\text{ kN}$$

[p892]   - Inner bolts: $\alpha_b = \frac{p_1}{3 d_0} - 0.25 = \frac{70}{66} - 0.25 = 0.811 \implies F_{b,Rd,inner} = 139.5\text{ kN}$

[p893]   $$V_{b,Rd,total} = 2(104.2) + 2(139.5) = 487.4\text{ kN} > 250\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p894] - **Bearing Resistance on Beam Web ($t_w = 7.9\text{ mm}$)**:

[p895]   Beam end distance $e_{1,b} = 50\text{ mm} \implies \alpha_b = \min(50/66, 1.0) = 0.758$.

[p896]   $$F_{b,Rd} = \frac{2.5 \times 0.758 \times 430 \times 20 \times 7.9}{1.25} \times 10^{-3} = 103.1\text{ kN/bolt} \implies \Sigma F_{b,Rd} = 412.4\text{ kN} > 250\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p897] - **Fin Plate Gross Shear Resistance**:

[p898]   $$A_v = h_p t_p = 290 \times 10 = 2900\text{ mm}^2$$

[p899]   $$V_{pl,Rd} = \frac{2900 \times (275/\sqrt{3})}{1.00} \times 10^{-3} = 460.4\text{ kN} > 250\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p900] - **Fin Plate Net Shear & Block Tear-Out Resistance** [Cl 3.10.2]:

[p901]   $$A_{net,v} = (290 - 4 \times 22) \times 10 = 2020\text{ mm}^2 \implies V_{net,Rd} = \frac{2020 \times 430/\sqrt{3}}{1.25} \times 10^{-3} = 401.2\text{ kN} > 250\text{ kN}$$

[p902]   $$V_{eff,1,Rd} = \frac{f_u A_{nt}}{\gamma_{M2}} + \frac{f_y A_{nv}}{\sqrt{3}\gamma_{M0}} = \frac{430 \times (50 - 11) \times 10}{1.25} \times 10^{-3} + \frac{275 \times (250 - 3.5 \times 22) \times 10}{\sqrt{3} \times 1.0} \times 10^{-3}$$

[p903]   $$V_{eff,1,Rd} = 134.2 + 274.7 = 408.9\text{ kN} > 250\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p904] - **Fillet Weld Resistance (Column Flange Connection)**:

[p905]   Total weld length: $L_w = 2 \times 290 = 580\text{ mm}$, $a = 5.66\text{ mm}$.

[p906]   Weld shear strength: $f_{vw,d} = \frac{f_u}{\sqrt{3} \beta_w \gamma_{M2}} = \frac{410}{\sqrt{3} \times 0.85 \times 1.25} = 222.8\text{ N/mm}^2$.

[p907]   Shear stress from direct shear: $\tau_\parallel = \frac{250 \times 10^3}{2 \times 5.66 \times 290} = 76.2\text{ N/mm}^2$.

[p908]   Eccentricity moment: $M = 250 \times 0.050 = 12.5\text{ kNm}$.

[p909]   Elastic weld modulus: $Z_w = 2 \times \frac{a L^2}{6} = 2 \times \frac{5.66 \times 290^2}{6} = 1.587 \times 10^5\text{ mm}^3$.

[p910]   Normal stress: $\sigma_\perp = \tau_\perp = \frac{12.5 \times 10^6}{\sqrt{2} \times 1.587 \times 10^5} = 55.7\text{ N/mm}^2$.

[p911]   $$\sqrt{\sigma_\perp^2 + 3(\tau_\perp^2 + \tau_\parallel^2)} = \sqrt{55.7^2 + 3(55.7^2 + 76.2^2)} = \sqrt{3102 + 3(3102 + 5806)} = 172.7\text{ N/mm}^2 \le \frac{410}{0.85 \times 1.25} = 385.9\text{ N/mm}^2 \quad \text{\textbf{[PASS]}}$$

[p913] ---

[p915] ### 3. Tying Force Check ($F_{Ed} = 80\text{ kN}$)

[p916] - Tension in 4 bolts: $4 \times 104.2\text{ kN} = 416.8\text{ kN} \gg 80\text{ kN}$.

[p917] - Plate tension net section: $A_{net} = (290 - 4 \times 22) \times 10 = 2020\text{ mm}^2$.

[p918]   $$N_{u,Rd} = \frac{0.9 \times 2020 \times 430}{1.25} \times 10^{-3} = 625.4\text{ kN} \gg 80\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p920] ---

[p922] ### 4. CN1 Conclusion

[p923] The fin plate connection is verified as **ADEQUATE** (governing shear utilization = $250 / 376.3 = 66.4\%$).

[p925] ---

[p926] ---

[p928] ## Benchmark CN2: Fin Plate Joint with Notched Beam (356 × 171 × 51 UKB to 533 × 210 × 92 UKB Web)

[p930] ### 1. Connection Details & Material Properties

[p931] - **Secondary Beam**: $356 \times 171 \times 51\text{ UKB}$ ($t_w = 7.4\text{ mm}$, $t_f = 11.5\text{ mm}$, $h = 355.6\text{ mm}$, S275)

[p932] - **Top Flange Notch**: $d_c = 50\text{ mm}$ deep $\times c = 120\text{ mm}$ long; Net web depth $h_{net} = 355.6 - 50 = 305.6\text{ mm}$

[p933] - **Supporting Beam Web**: $533 \times 210 \times 92\text{ UKB}$ ($t_w = 10.1\text{ mm}$, S275)

[p934] - **Fin Plate**: $220\text{ mm} \times 100\text{ mm} \times 10\text{ mm}$ S275 ($f_y = 275\text{ N/mm}^2$)

[p935] - **Fasteners**: 1 vertical line of 3 No. M20 class 8.8 bolts ($p_1 = 70\text{ mm}$, $e_1 = 40\text{ mm}$, $e_2 = 50\text{ mm}$)

[p936] - **Design Actions**: $V_{Ed} = 150\text{ kN}$; Tying force $F_{Ed} = 60\text{ kN}$

[p938] ---

[p940] ### 2. Notched Beam Capacity Verification [SCI P358 / BS EN 1993-1-1]

[p941] - **Shear Resistance of Notched Beam Web**:

[p942]   $$A_{v,net} = h_{net} t_w = 305.6 \times 7.4 = 2261.4\text{ mm}^2$$

[p943]   $$V_{pl,Rd} = \frac{2261.4 \times (275/\sqrt{3})}{1.00} \times 10^{-3} = 359.1\text{ kN} > 150\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p944] - **Bending Resistance at Notch Corner**:

[p945]   Notch moment arm from bolt line to notch root: $e_{notch} = 120 - 10 - 50 = 60\text{ mm}$.

[p946]   $$M_{Ed,notch} = 150 \times 0.060 = 9.0\text{ kNm}$$

[p947]   Elastic section modulus of tee section at notch:

[p948]   $$W_{el,notch} \approx \frac{t_w h_{net}^2}{6} = \frac{7.4 \times 305.6^2}{6} = 1.152 \times 10^5\text{ mm}^3$$

[p949]   $$M_{c,Rd} = \frac{1.152 \times 10^5 \times 275}{1.00} \times 10^{-6} = 31.7\text{ kNm} \gg 9.0\text{ kNm} \quad \text{\textbf{[PASS]}}$$

[p951] ---

[p953] ### 3. Connection Fasteners & Weld Verification

[p954] - **Bolt Shear Resistance (3 No. M20 8.8)**:

[p955]   $F_{v,Rd} = 94.08\text{ kN/bolt}$.

[p956]   Total direct capacity = $3 \times 94.08 = 282.2\text{ kN}$.

[p957]   Eccentricity $e = 50\text{ mm}$:

[p958]   $$F_{Ed,bolt} = \sqrt{\left(\frac{150}{3}\right)^2 + \left(\frac{150 \times 50 \times 70}{2 \times 70^2}\right)^2} = \sqrt{50^2 + 53.6^2} = 73.3\text{ kN} \le 94.08\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p959] - **Web Bearing (Beam Web $t_w = 7.4\text{ mm}$)**:

[p960]   $$F_{b,Rd} = \frac{2.5 \times 0.606 \times 430 \times 20 \times 7.4}{1.25} \times 10^{-3} = 77.1\text{ kN/bolt} > 73.3\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p961] - **Tying Capacity ($F_{Ed} = 60\text{ kN}$)**:

[p962]   Tension in 3 bolts = $3 \times 94.08 = 282.2\text{ kN} \gg 60\text{ kN}$.

[p964] ---

[p966] ### 4. CN2 Conclusion

[p967] The notched beam and fin plate connection are verified as **ADEQUATE** (governing bolt bearing/shear utilization = $95.1\%$).

[p969] ---

[p970] ---

[p972] ## Benchmark CN3: Partial-Depth Flexible End Plate (457 × 191 × 67 UKB to 305 × 305 × 118 UKC Web)

[p974] ### 1. Connection Details & Material Properties

[p975] - **Supported Beam**: $457 \times 191 \times 67\text{ UKB}$ ($t_w = 8.5\text{ mm}$, S275, $f_y = 275\text{ N/mm}^2$)

[p976] - **Supporting Column Web**: $305 \times 305 \times 118\text{ UKC}$ ($t_w = 12.0\text{ mm}$, S275, $f_y = 275\text{ N/mm}^2$)

[p977] - **End Plate**: $290\text{ mm}$ high $\times 150\text{ mm}$ wide $\times 10\text{ mm}$ thick S275 ($f_y = 275\text{ N/mm}^2$)

[p978] - **Fasteners**: 2 vertical lines of 4 No. M20 class 8.8 bolts (8 bolts total)

[p979]   - Pitch $p_1 = 70\text{ mm}$, Gauge $p_2 = 90\text{ mm}$, End distance $e_1 = 40\text{ mm}$, Edge distance $e_2 = 30\text{ mm}$

[p980] - **Welds**: $6\text{ mm}$ double fillet welds connecting plate to beam web ($a = 4.24\text{ mm}$)

[p981] - **Design Actions**: Vertical shear $V_{Ed} = 300\text{ kN}$; Tying force $F_{Ed} = 90\text{ kN}$

[p983] ---

[p985] ### 2. Shear Capacity Checks ($V_{Ed} = 300\text{ kN}$)

[p986] - **Bolt Shear Resistance (8 No. M20 8.8)**:

[p987]   $$V_{Rd,bolts} = 8 \times 94.08\text{ kN} = 752.6\text{ kN} \gg 300\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p988] - **Bolt Bearing Resistance on End Plate ($t_p = 10\text{ mm}$)**:

[p989]   $e_1 = 40\text{ mm} \implies \alpha_b = 0.606$, $e_2 = 30\text{ mm} \implies k_1 = \min(2.8 \times 30/22 - 1.7, 2.5) = 2.12$.

[p990]   $$F_{b,Rd,end} = \frac{2.12 \times 0.606 \times 430 \times 20 \times 10}{1.25} \times 10^{-3} = 88.4\text{ kN/bolt}$$

[p991]   $$\Sigma F_{b,Rd} \ge 8 \times 88.4 = 707.2\text{ kN} > 300\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p992] - **End Plate Gross Shear Resistance**:

[p993]   $$A_v = 2 \times 290 \times 10 = 5800\text{ mm}^2 \implies V_{pl,Rd} = \frac{5800 \times (275/\sqrt{3})}{1.00} \times 10^{-3} = 920.9\text{ kN} \gg 300\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p994] - **Double Fillet Weld Resistance**:

[p995]   Length $L_w = 2 \times 290 = 580\text{ mm}$, throat $a = 4.24\text{ mm}$.

[p996]   $$V_{w,Rd} = 2 \times 290 \times 4.24 \times 222.8 \times 10^{-3} = 547.8\text{ kN} > 300\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p997]   Utilization $= 300 / 547.8 = \mathbf{0.548}$.

[p999] ---

[p1001] ### 3. Tying Force Check ($F_{Ed} = 90\text{ kN}$)

[p1002] - T-stub tension resistance of end plate in bending (Mode 1 & Mode 2 per BS EN 1993-1-8 Cl 6.2.4):

[p1003]   $$F_{T,1,Rd} = \frac{4 M_{pl,1,Rd}}{m} = \frac{4 \times (0.25 \times 290 \times 10^2 \times 275)}{32.5} \times 10^{-3} = 245.4\text{ kN} \gg 90\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p1005] ---

[p1007] ### 4. CN3 Conclusion

[p1008] The partial-depth flexible end plate connection is verified as **ADEQUATE** (governing weld shear utilization = $54.8\%$).

[p1010] ---

[p1011] ---

[p1013] ## Benchmark CN4: Full-Depth Flexible End Plate (533 × 210 × 82 UKB to 356 × 368 × 153 UKC Flange)

[p1015] ### 1. Connection Details & Material Properties

[p1016] - **Supported Beam**: $533 \times 210 \times 82\text{ UKB}$, Grade S355 ($t_w = 9.6\text{ mm}$, $t_f = 13.2\text{ mm}$, $f_y = 355\text{ N/mm}^2$)

[p1017] - **Supporting Column Flange**: $356 \times 368 \times 153\text{ UKC}$, Grade S355 ($t_f = 20.7\text{ mm}$)

[p1018] - **End Plate**: Full-depth, $250\text{ mm}$ wide $\times 12\text{ mm}$ thick, Grade S275 ($f_y = 275\text{ N/mm}^2$, $f_u = 430\text{ N/mm}^2$)

[p1019] - **Fasteners**: 2 vertical lines of 6 No. M20 class 8.8 bolts (12 bolts total)

[p1020]   - Gauge $p_2 = 140\text{ mm}$, Edge distance $e_2 = 55\text{ mm}$, Vertical pitch $p_1 = 70\text{ mm}$, Top end distance $e_1 = 90\text{ mm}$

[p1021] - **Welds**: All round $8\text{ mm}$ fillet welds ($a = 5.66\text{ mm}$)

[p1022] - **Design Actions**: Vertical shear $V_{Ed} = 750\text{ kN}$; Tying force $F_{Ed} = 150\text{ kN}$

[p1024] ---

[p1026] ### 2. Shear Capacity Checks ($V_{Ed} = 750\text{ kN}$)

[p1027] - **Bolt Shear Resistance (12 No. M20 8.8)**:

[p1028]   $$V_{Rd,bolts} = 12 \times 94.08\text{ kN} = 1129.0\text{ kN}$$

[p1029]   $$\frac{V_{Ed}}{V_{Rd,bolts}} = \frac{750.0}{1129.0} = \mathbf{0.664} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p1030] - **Bearing Resistance on 12 mm Plate**:

[p1031]   $e_2 = 55\text{ mm} \implies k_1 = 2.5$; $p_1 = 70\text{ mm} \implies \alpha_b = 0.811$.

[p1032]   $$F_{b,Rd} = \frac{2.5 \times 0.811 \times 430 \times 20 \times 12}{1.25} \times 10^{-3} = 167.4\text{ kN/bolt}$$

[p1033]   $$\Sigma F_{b,Rd} = 12 \times 167.4 = 2008.8\text{ kN} \gg 750\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p1034] - **Beam Web Shear Resistance**:

[p1035]   $$A_v = 528.3 \times 9.6 = 5071.7\text{ mm}^2$$

[p1036]   $$V_{pl,Rd} = \frac{5071.7 \times (355/\sqrt{3})}{1.00} \times 10^{-3} = 1039.5\text{ kN}$$

[p1037]   $$\frac{V_{Ed}}{V_{pl,Rd}} = \frac{750.0}{1039.5} = \mathbf{0.722} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p1038] - **Fillet Weld Connecting Plate to Beam Web**:

[p1039]   Web weld length $L_w = 2 \times (528.3 - 2 \times 13.2) = 2 \times 501.9 = 1003.8\text{ mm}$, $a = 5.66\text{ mm}$.

[p1040]   $$V_{w,Rd} = 1003.8 \times 5.66 \times 222.8 \times 10^{-3} = 1265.8\text{ kN}$$

[p1041]   $$\frac{V_{Ed}}{V_{w,Rd}} = \frac{750.0}{1265.8} = \mathbf{0.593} \le 1.0 \quad \text{\textbf{[PASS]}}$$

[p1043] ---

[p1045] ### 3. Tying Force Check ($F_{Ed} = 150\text{ kN}$)

[p1046] - T-stub tension capacity in Mode 1 / Mode 2:

[p1047]   Effective length $\Sigma l_{eff} \approx 600\text{ mm}$, $m = (140 - 9.6 - 2 \times 0.8 \times 8)/2 = 58.8\text{ mm}$.

[p1048]   $$F_{T,Rd} \approx \frac{4 \times (0.25 \times 600 \times 12^2 \times 275)}{58.8} \times 10^{-3} = 404.1\text{ kN} \gg 150\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p1050] ---

[p1052] ### 4. CN4 Conclusion

[p1053] The full-depth flexible end plate joint is verified as **ADEQUATE** (governing beam web shear utilization = $72.2\%$).

[p1055] ---

[p1056] ---

[p1058] ## Benchmark CN5: Column Bearing Splice (305 × 305 × 118 UKC, Preloaded M20 Bolts)

[p1060] ### 1. Connection Details & Actions

[p1061] - **Column Section**: $305 \times 305 \times 118\text{ UKC}$, Grade S355 ($D = 314.5\text{ mm}$, $B = 307.4\text{ mm}$, $T = 18.7\text{ mm}$, $t = 12.0\text{ mm}$)

[p1062] - **Splice Type**: Direct bearing splice (ends machined for full contact)

[p1063] - **Flange Cover Plates**: $15\text{ mm}$ thick, Grade S275 ($210\text{ mm}$ wide $\times 630\text{ mm}$ long)

[p1064]   - Bolting per flange: 2 lines across at gauge $150\text{ mm}$, 3 rows each side of splice at pitch $90\text{ mm}$ (6 preloaded M20 8.8 bolts per side, 12 bolts total per flange)

[p1065]   - Surface Class D: Slip factor $\mu = 0.20$

[p1066] - **Web Cover Plates**: $10\text{ mm}$ thick, Grade S275 ($170\text{ mm}$ wide $\times 300\text{ mm}$ long)

[p1067]   - Bolting: 2 rows of 2 bolts each side (4 bolts per side)

[p1068] - **Design Actions**:

[p1069]   - ULS: $N_{Ed} = 1500\text{ kN}$ (compression, $N_{Ed,G} = 900\text{ kN}$), $M_{Ed} = 260.0\text{ kNm}$

[p1070]   - SLS: $N = 1100\text{ kN}$ (compression, $N_{G} = 700\text{ kN}$), $M = 145.0\text{ kNm}$

[p1071]   - Accidental Tying Force: $N_{u,tying} = 300\text{ kN}$

[p1073] ---

[p1075] ### 2. Full Contact in Bearing Verification

[p1076] - **Lever arm between flange centroids**:

[p1077]   $$h_f = h - t_f = 314.5 - 18.7 = 295.8\text{ mm} = 0.2958\text{ m}$$

[p1078] - **Maximum Flange Compressive & Tensile Forces (ULS)**:

[p1079]   $$F_{c,Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{h_f} = \frac{1500}{2} + \frac{260.0}{0.2958} = 750.0 + 879.0 = +1629.0\text{ kN} \quad (\text{compression})$$

[p1080]   $$F_{t,Ed} = -\frac{N_{Ed,min}}{2} + \frac{M_{Ed}}{h_f} = -\frac{900}{2} + \frac{260.0}{0.2958} = -450.0 + 879.0 = +429.0\text{ kN} \quad (\text{net tension})$$

[p1081]   *Conclusion*: Because net tension develops under maximum moment and minimum axial load, the tension flange cover plate and bolts must transmit the net tension force $F_{t,Ed} = 429.0\text{ kN}$.

[p1083] ---

[p1085] ### 3. Tension Flange Plate & Fastener Resistances

[p1086] - **Preloaded Bolt Slip Resistance (SLS Check)**:

[p1087]   Preload per bolt $F_{p,C} = 0.7 f_{ub} A_s = 0.7 \times 800 \times 245 \times 10^{-3} = 137.2\text{ kN}$.

[p1088]   Slip resistance per bolt at SLS ($\gamma_{M3,ser} = 1.00$, $\mu = 0.20$, $k_s = 1.0$):

[p1089]   $$F_{s,Rd,ser} = \frac{k_s n \mu F_{p,C}}{\gamma_{M3,ser}} = \frac{1.0 \times 1 \times 0.20 \times 137.2}{1.00} = 27.44\text{ kN/bolt}$$

[p1090]   At SLS: Flange force $F_{flange,SLS} = -\frac{700}{2} + \frac{145}{0.2958} = -350 + 490.2 = 140.2\text{ kN}$.

[p1091]   Total slip capacity (6 bolts per side):

[p1092]   $$F_{s,Rd,total} = 6 \times 27.44 = 164.6\text{ kN} > 140.2\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p1093] - **Ultimate Tensile Resistance of Bolts (ULS Check, 6 No. M20 8.8)**:

[p1094]   Bearing-type capacity at ULS [Cl 3.9]:

[p1095]   $$F_{v,Rd} = 6 \times 94.08 = 564.5\text{ kN} > 429.0\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p1096]   Utilization $= 429.0 / 564.5 = \mathbf{0.760}$.

[p1097] - **Flange Plate Net Section Tension**:

[p1098]   $$A_{net} = (210 - 2 \times 22) \times 15 = 166 \times 15 = 2490\text{ mm}^2$$

[p1099]   $$N_{u,Rd} = \frac{0.9 A_{net} f_u}{\gamma_{M2}} = \frac{0.9 \times 2490 \times 430}{1.25} \times 10^{-3} = 770.9\text{ kN} > 429.0\text{ kN} \quad \text{\textbf{[PASS]}}$$

[p1101] ---

[p1103] ### 4. Accidental Limit State Tying Verification ($N_{u,tying} = 300\text{ kN}$)

[p1104] - Web cover plates provide: $4 \text{ bolts} \times 94.08 = 376.3\text{ kN} > 300\text{ kN}$.

[p1105] - Flange plates provide: $2 \times 564.5 = 1129\text{ kN} \gg 300\text{ kN}$.

[p1107] ---

[p1109] ### 5. CN5 Conclusion

[p1110] The column bearing splice is verified as **ADEQUATE** (governing ULS tension bolt utilization = $76.0\%$, SLS slip utilization = $85.2\%$).

[p1112] ---

[p1113] ---

[p1115] # SUMMARY OF VERIFICATION RESULTS

[p1117] | Benchmark | Member / Connection Description | Steel Grade | Key Verification Check | Applied Action | Design Resistance | Utilization Ratio | Status |

[p1118] | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |

[p1119] | **BM1** | $457 \times 191 \times 67$ UKB | S275 | Cross-section Bending ($M_y$) | $330.0\text{ kNm}$ | $398.8\text{ kNm}$ | **0.827** | **PASS** |

[p1120] | **BM2** | $533 \times 210 \times 92$ UKB | S275 | Lateral-Torsional Buckling ($M_b$) | $360.0\text{ kNm}$ | $381.7\text{ kNm}$ | **0.943** | **PASS** |

[p1121] | **BM3** | $406 \times 178 \times 60$ UKB | S355 | Segment LTB Resistance ($M_b$) | $300.0\text{ kNm}$ | $338.4\text{ kNm}$ | **0.887** | **PASS** |

[p1122] | **BM4** | $305 \times 305 \times 97$ UKC | S275 | Biaxial Bending Interaction | — | — | **0.837** | **PASS** |

[p1123] | **BM5** | $610 \times 229 \times 125$ UKB | S275 | High-Shear Bending Interaction | $731.3\text{ kNm}$ | $859.7\text{ kNm}$ | **0.851** | **PASS** |

[p1124] | **CO1** | $305 \times 305 \times 118$ UKC | S355 | Minor-Axis Flexural Buckling ($N_b$) | $3200\text{ kN}$ | $3324\text{ kN}$ | **0.963** | **PASS** |

[p1125] | **CO2** | $254 \times 254 \times 89$ UKC | S275 | Major-Axis Flexural Buckling ($N_b$) | $1800\text{ kN}$ | $2342\text{ kN}$ | **0.769** | **PASS** |

[p1126] | **CO3** | $203 \times 203 \times 60$ UKC | S355 | Minor-Axis Flexural Buckling ($N_b$) | $1300\text{ kN}$ | $1523\text{ kN}$ | **0.853** | **PASS** |

[p1127] | **CO4** | $250 \times 150 \times 10.0$ RHS | S355H | Minor-Axis Flexural Buckling ($N_b$) | $1150\text{ kN}$ | $1254\text{ kN}$ | **0.917** | **PASS** |

[p1128] | **CO5** | $406 \times 178 \times 74$ UKB | S275 | Minor-Axis Flexural Buckling ($N_b$) | $1400\text{ kN}$ | $1813\text{ kN}$ | **0.772** | **PASS** |

[p1129] | **BC1** | $254 \times 254 \times 73$ UKC | S275 | Combined Stability [Eq. (6.62)] | — | — | **0.820** | **PASS** |

[p1130] | **BC2** | $305 \times 305 \times 118$ UKC | S355 | Combined Stability [Eq. (6.62)] | — | — | **0.792** | **PASS** |

[p1131] | **BC3** | $406 \times 178 \times 60$ UKB | S275 | Segment Stability [Eq. (6.61)] | — | — | **0.942** | **PASS** |

[p1132] | **BC4** | $300 \times 200 \times 10.0$ RHS | S355H | Biaxial Stability [Eq. (6.62)] | — | — | **0.687** | **PASS** |

[p1133] | **BC5** | $203 \times 203 \times 52$ UKC | S355 | Combined Stability [Eq. (6.62)] | — | — | **0.716** | **PASS** |

[p1134] | **CN1** | Fin Plate Joint | S275 | Fastener Shear with Eccentricity | $250\text{ kN}$ | $376\text{ kN}$ | **0.664** | **PASS** |

[p1135] | **CN2** | Notched Beam Fin Plate | S275 | Bolt Bearing on Beam Web | $150\text{ kN}$ | $158\text{ kN}$ | **0.951** | **PASS** |

[p1136] | **CN3** | Flexible End Plate | S275 | Fillet Weld Shear Resistance | $300\text{ kN}$ | $548\text{ kN}$ | **0.548** | **PASS** |

[p1137] | **CN4** | Full-Depth End Plate | S275 | Beam Web Shear Resistance | $750\text{ kN}$ | $1040\text{ kN}$ | **0.722** | **PASS** |

[p1138] | **CN5** | Column Bearing Splice | S355/S275 | Tension Flange Bolt Group (ULS) | $429\text{ kN}$ | $565\text{ kN}$ | **0.760** | **PASS** |

[p1140] All twenty structural members and connections satisfy the ultimate limit state, stability, and serviceability/tying requirements of BS EN 1993-1-1 and BS EN 1993-1-8 in conjunction with the UK National Annexes.