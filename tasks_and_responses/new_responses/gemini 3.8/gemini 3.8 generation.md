[p1] This document presents the complete Eurocode-based structural design verifications for all 20 benchmark problems in accordance with **BS EN 1993-1-1:2005**, **BS EN 1993-1-8:2005**, and their respective **UK National Annexes**.

[p3] ---

[p5] # 1. CO1: 305 × 305 × 118 UKC Column Verification

[p7] ### 1.1 Problem Definition & Loading

[p8] - **Section**: 305 × 305 × 118 UKC, Steel Grade S355

[p9] - **Geometry & Boundary Conditions**: Member length $L = 5.0\text{ m}$, pin-ended about both principal axes ($L_{\text{cr},y} = L_{\text{cr},z} = 5.0\text{ m}$), non-sway, no intermediate restraints.

[p10] - **Design Action**: $N_{\text{Ed}} = 3200\text{ kN}$ (concentric axial compression).

[p12] ---

[p14] ### 1.2 Section & Material Properties

[p15] - **Dimensions & Gross Properties**:  

[p16]   $h = 314.5\text{ mm}$, $b = 307.4\text{ mm}$, $t_{\text{w}} = 12.0\text{ mm}$, $t_{\text{f}} = 18.7\text{ mm}$, $r = 15.2\text{ mm}$  

[p17]   $A = 150.0\text{ cm}^2 = 15\,000\text{ mm}^2$  

[p18]   $I_y = 27\,670\text{ cm}^4 = 2.767 \times 10^8\text{ mm}^4$, $i_y = 13.6\text{ cm} = 136\text{ mm}$  

[p19]   $I_z = 9059\text{ cm}^4 = 9.059 \times 10^7\text{ mm}^4$, $i_z = 7.77\text{ cm} = 77.7\text{ mm}$  

[p20]   $I_{\text{t}} = 155\text{ cm}^4 = 1.55 \times 10^6\text{ mm}^4$, $I_{\text{w}} = 1.96\text{ dm}^6 = 1.96 \times 10^{12}\text{ mm}^6$

[p21] - **Material Strength (BS EN 1993-1-1 Table 3.1)**:  

[p22]   For $t_{\text{f}} = 18.7\text{ mm} > 16\text{ mm}$, $f_y = 345\text{ N/mm}^2$, $E = 210\,000\text{ N/mm}^2$, $G = 80\,769\text{ N/mm}^2$.  

[p23]   $\varepsilon = \sqrt{235 / f_y} = \sqrt{235 / 345} = 0.825$.  

[p24]   Partial safety factors (UK NA): $\gamma_{\text{M}0} = 1.0$, $\gamma_{\text{M}1} = 1.0$.

[p26] ---

[p28] ### 1.3 Cross-Section Classification (BS EN 1993-1-1 Table 5.2)

[p29] - **Outstand flange under uniform compression**:  

[p30]   $c = (b - t_{\text{w}} - 2r) / 2 = (307.4 - 12.0 - 2 \times 15.2) / 2 = 132.5\text{ mm}$  

[p31]   $c / t_{\text{f}} = 132.5 / 18.7 = 7.09 \le 9\varepsilon = 9 \times 0.825 = 7.43 \implies \textbf{Class 1}$

[p32] - **Internal web under uniform compression**:  

[p33]   $c_{\text{w}} = h - 2t_{\text{f}} - 2r = 314.5 - 2(18.7) - 2(15.2) = 246.7\text{ mm}$  

[p34]   $c_{\text{w}} / t_{\text{w}} = 246.7 / 12.0 = 20.56 \le 33\varepsilon = 33 \times 0.825 = 27.23 \implies \textbf{Class 1}$  

[p35] - **Overall Cross-Section**: **Class 1** ($A_{\text{eff}} = A$).

[p37] ---

[p39] ### 1.4 Cross-Section Compression Resistance (Cl. 6.2.4)

[p40] $$N_{\text{c,Rd}} = \frac{A f_y}{\gamma_{\text{M}0}} = \frac{15\,000 \times 345}{1.0} \times 10^{-3} = 5175\text{ kN}$$

[p41] $$\frac{N_{\text{Ed}}}{N_{\text{c,Rd}}} = \frac{3200}{5175} = 0.618 \le 1.0 \quad \implies \textbf{Adequate}$$

[p43] ---

[p45] ### 1.5 Flexural Buckling Resistance (Cl. 6.3.1)

[p46] - **Euler Critical Forces**:

[p47]   $$N_{\text{cr},y} = \frac{\pi^2 E I_y}{L_{\text{cr},y}^2} = \frac{\pi^2 \times 210\,000 \times 2.767 \times 10^8}{5000^2} \times 10^{-3} = 22\,934\text{ kN}$$

[p48]   $$N_{\text{cr},z} = \frac{\pi^2 E I_z}{L_{\text{cr},z}^2} = \frac{\pi^2 \times 210\,000 \times 9.059 \times 10^7}{5000^2} \times 10^{-3} = 7509\text{ kN}$$

[p49] - **Non-Dimensional Slenderness**:

[p50]   $$\bar{\lambda}_y = \sqrt{\frac{A f_y}{N_{\text{cr},y}}} = \sqrt{\frac{5175}{22\,934}} = 0.475, \quad \bar{\lambda}_z = \sqrt{\frac{A f_y}{N_{\text{cr},z}}} = \sqrt{\frac{5175}{7509}} = 0.830$$

[p51] - **Buckling Curves (Table 6.2)**:  

[p52]   $h/b = 314.5 / 307.4 = 1.023 \le 1.2$, $t_{\text{f}} = 18.7\text{ mm} \le 100\text{ mm}$, Grade S355:

[p53]   - Major axis $y\text{-}y$: Curve **b** ($\alpha = 0.34$)

[p54]   - Minor axis $z\text{-}z$: Curve **c** ($\alpha = 0.49$)

[p55] - **Reduction Factors**:

[p56]   $$\Phi_y = 0.5 \left[ 1 + 0.34(0.475 - 0.2) + 0.475^2 \right] = 0.660 \implies \chi_y = \frac{1}{0.660 + \sqrt{0.660^2 - 0.475^2}} = 0.894$$

[p57]   $$N_{\text{b},y,\text{Rd}} = \frac{\chi_y A f_y}{\gamma_{\text{M}1}} = 0.894 \times 5175 = 4626\text{ kN}$$

[p58]   $$\Phi_z = 0.5 \left[ 1 + 0.49(0.830 - 0.2) + 0.830^2 \right] = 0.999 \implies \chi_z = \frac{1}{0.999 + \sqrt{0.999^2 - 0.830^2}} = 0.643$$

[p59]   $$N_{\text{b},z,\text{Rd}} = \frac{\chi_z A f_y}{\gamma_{\text{M}1}} = 0.643 \times 5175 = 3328\text{ kN}$$

[p60] $$\frac{N_{\text{Ed}}}{N_{\text{b},z,\text{Rd}}} = \frac{3200}{3328} = 0.962 \le 1.0 \quad \implies \textbf{Adequate}$$

[p62] ---

[p64] ### 1.6 Torsional & Torsional-Flexural Buckling (Cl. 6.3.1.4)

[p65] The cross-section is doubly symmetric; the shear centre coincides with the centroid ($y_0 = z_0 = 0$). Torsional and flexural buckling modes are fully decoupled.  

[p66] Torsional critical force:

[p67] $$i_0^2 = i_y^2 + i_z^2 + y_0^2 + z_0^2 = 136^2 + 77.7^2 = 24\,533\text{ mm}^2$$

[p68] $$N_{\text{cr,T}} = \frac{1}{i_0^2}\left( G I_{\text{t}} + \frac{\pi^2 E I_{\text{w}}}{L_{\text{cr,T}}^2} \right) = \frac{1}{24\,533}\left( 80\,769 \times 1.55 \times 10^6 + \frac{\pi^2 \times 210\,000 \times 1.96 \times 10^{12}}{5000^2} \right) \times 10^{-3} = 11\,733\text{ kN}$$

[p69] Since $N_{\text{cr,T}} = 11\,733\text{ kN} \gg N_{\text{cr},z} = 7509\text{ kN}$, $\bar{\lambda}_{\text{T}} < \bar{\lambda}_z$, torsional buckling does not govern.

[p71] ---

[p73] ### 1.7 Verification Conclusion

[p74] The member resistance is governed by **minor-axis flexural buckling**:

[p75] $$N_{\text{b},z,\text{Rd}} = 3328\text{ kN} \ge N_{\text{Ed}} = 3200\text{ kN} \quad (\text{Utilisation } = 0.96)$$

[p76] The column is **ADEQUATE**.

[p78] ---

[p79] ---

[p81] # 2. BM1: 457 × 191 × 67 UKB Beam Verification

[p83] ### 2.1 Problem Definition & Loading

[p84] - **Section**: 457 × 191 × 67 UKB, Steel Grade S275

[p85] - **Arrangement**: Span $L = 7.2\text{ m}$ simply supported, top (compression) flange restrained laterally by decking at $600\text{ mm}$ centres.

[p86] - **Design Actions**: $M_{y,\text{Ed}} = 330\text{ kNm}$, $V_{z,\text{Ed}} = 185\text{ kN}$.

[p88] ---

[p90] ### 2.2 Section & Material Properties

[p91] - **Dimensions**: $h = 453.4\text{ mm}$, $b = 189.9\text{ mm}$, $t_{\text{w}} = 8.5\text{ mm}$, $t_{\text{f}} = 12.7\text{ mm}$, $r = 10.2\text{ mm}$  

[p92]   $W_{\text{pl},y} = 1450\text{ cm}^3$, $I_z = 1360\text{ cm}^4$, $i_z = 4.12\text{ cm} = 41.2\text{ mm}$, $A_{\text{v},z} = 42.1\text{ cm}^2 = 4210\text{ mm}^2$

[p93] - **Material**: $t_{\text{f}} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$, $\varepsilon = 1.0$.

[p95] ---

[p97] ### 2.3 Classification

[p98] - Flange: $c / t_{\text{f}} = (189.9 - 8.5 - 2 \times 10.2) / (2 \times 12.7) = 6.34 \le 9\varepsilon = 9.0 \implies \textbf{Class 1}$

[p99] - Web (pure bending): $d / t_{\text{w}} = (453.4 - 2 \times 12.7 - 2 \times 10.2) / 8.5 = 48.0 \le 72\varepsilon = 72.0 \implies \textbf{Class 1}$

[p101] ---

[p103] ### 2.4 Shear Resistance (Cl. 6.2.6)

[p104] $$V_{\text{pl},z,\text{Rd}} = \frac{A_{\text{v},z} (f_y / \sqrt{3})}{\gamma_{\text{M}0}} = \frac{4210 \times (275 / \sqrt{3})}{1.0} \times 10^{-3} = 668.4\text{ kN}$$

[p105] $$V_{z,\text{Ed}} = 185\text{ kN} \le 0.5 V_{\text{pl},z,\text{Rd}} = 334.2\text{ kN} \implies \textbf{Low Shear}$$

[p106] Web shear buckling check (EN 1993-1-5 Cl. 5.1): $h_{\text{w}} / t_{\text{w}} = 407.6 / 8.5 = 48.0 \le 72\varepsilon / \eta = 72.0 \implies$ No shear buckling.

[p108] ---

[p110] ### 2.5 Bending Resistance & Shear Interaction (Cl. 6.2.5, 6.2.8)

[p111] Since shear is low, no reduction applies:

[p112] $$M_{\text{c},y,\text{Rd}} = M_{\text{pl},y,\text{Rd}} = \frac{W_{\text{pl},y} f_y}{\gamma_{\text{M}0}} = \frac{1450 \times 10^3 \times 275}{1.0} \times 10^{-6} = 398.8\text{ kNm}$$

[p113] $$\frac{M_{y,\text{Ed}}}{M_{\text{c},y,\text{Rd}}} = \frac{330}{398.8} = 0.828 \le 1.0 \implies \textbf{Adequate}$$

[p115] ---

[p117] ### 2.6 Lateral-Torsional Buckling (Cl. 6.3.2)

[p118] Maximum unrestrained segment length $L_{\text{seg}} = 600\text{ mm}$.

[p119] $$\frac{L_{\text{seg}}}{i_z} = \frac{600}{41.2} = 14.56 \implies \bar{\lambda}_z = \frac{14.56}{86.8 \times 1.0} = 0.168 < 0.4$$

[p120] Under Cl. 6.3.2.3, $\bar{\lambda}_{\text{LT}} \le \bar{\lambda}_{\text{LT},0} = 0.4 \implies \chi_{\text{LT}} = 1.0$, $M_{\text{b,Rd}} = M_{\text{pl},y,\text{Rd}} = 398.8\text{ kNm}$.

[p122] ---

[p124] ### 2.7 Conclusion

[p125] Governing check is **cross-section bending**: Utilisation $= \mathbf{0.83}$. The beam is **ADEQUATE**.

[p127] ---

[p128] ---

[p130] # 3. BM2: 533 × 210 × 92 UKB Beam Verification

[p132] ### 3.1 Problem Definition & Loading

[p133] - **Section**: 533 × 210 × 92 UKB in S275, Span $L = 6.0\text{ m}$ simply supported.

[p134] - **Restraints & Loading**: Lateral/torsional restraint at supports only. UDL applied to top flange (non-destabilising, $z_g = 0$). Use Table 6.6 $k_c$ method.

[p135] - **Design Actions**: $M_{y,\text{Ed}} = 360\text{ kNm}$, $V_{z,\text{Ed}} = 240\text{ kN}$.

[p137] ---

[p139] ### 3.2 Section & Material Properties

[p140] - $h = 533.1\text{ mm}$, $b = 209.3\text{ mm}$, $t_{\text{w}} = 10.1\text{ mm}$, $t_{\text{f}} = 15.6\text{ mm}$, $r = 12.7\text{ mm}$

[p141] - $W_{\text{pl},y} = 2360\text{ cm}^3$, $I_z = 2390\text{ cm}^4$, $I_{\text{t}} = 69.3\text{ cm}^4$, $I_{\text{w}} = 1.60\text{ dm}^6$, $A_{\text{v},z} = 58.7\text{ cm}^2$

[p142] - $t_{\text{f}} = 15.6\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$, $\varepsilon = 1.0$.

[p144] ---

[p146] ### 3.3 Classification, Shear & Bending Resistance

[p147] - Cross-section is **Class 1** ($c/t_{\text{f}} = 5.57 \le 9.0$, $d/t_{\text{w}} = 47.2 \le 72.0$).

[p148] - $V_{\text{pl},z,\text{Rd}} = 5870 \times (275/\sqrt{3}) \times 10^{-3} = 932.0\text{ kN} > 2 \times 240\text{ kN} \implies \textbf{Low Shear}$.

[p149] - $M_{\text{pl},y,\text{Rd}} = 2360 \times 10^3 \times 275 \times 10^{-6} = 649.0\text{ kNm}$.

[p151] ---

[p153] ### 3.4 Lateral-Torsional Buckling Resistance

[p154] - Table 6.6 for parabolic moment: $k_{\text{c}} = 0.94 \implies C_1 = 1 / k_{\text{c}}^2 = 1 / 0.94^2 = 1.132$.

[p155] - Critical elastic moment $M_{\text{cr}}$:

[p156]   $$\frac{\pi^2 E I_z}{L^2} = \frac{\pi^2 \times 210\,000 \times 2.39 \times 10^7}{6000^2} \times 10^{-3} = 1376\text{ kN}$$

[p157]   $$\sqrt{\frac{I_{\text{w}}}{I_z} + \frac{L^2 G I_{\text{t}}}{\pi^2 E I_z}} = \sqrt{\frac{1.60 \times 10^{12}}{2.39 \times 10^7} + \frac{6000^2 \times 80\,769 \times 6.93 \times 10^5}{\pi^2 \times 210\,000 \times 2.39 \times 10^7}} = \sqrt{66\,946 + 40\,673} = 328.1\text{ mm}$$

[p158]   $$M_{\text{cr}} = 1.132 \times 1376 \times 0.3281 = 511.0\text{ kNm}$$

[p159] - Slenderness & Reduction:

[p160]   $$\bar{\lambda}_{\text{LT}} = \sqrt{\frac{M_{\text{pl},y,\text{Rd}}}{M_{\text{cr}}}} = \sqrt{\frac{649.0}{511.0}} = 1.127$$

[p161]   $h/b = 533.1 / 209.3 = 2.55 > 2.0 \implies$ Curve **c** ($\alpha_{\text{LT}} = 0.49$).  

[p162]   Using UK National Annex recommended general case for rolled sections (Cl. 6.3.2.3):  

[p163]   $\bar{\lambda}_{\text{LT},0} = 0.4$, $\beta = 0.75$.

[p164]   $$\Phi_{\text{LT}} = 0.5 \left[ 1 + 0.49(1.127 - 0.4) + 0.75 \times 1.127^2 \right] = 1.154$$

[p165]   $$\chi_{\text{LT}} = \frac{1}{1.154 + \sqrt{1.154^2 - 0.75 \times 1.127^2}} = 0.565$$

[p166]   Modification factor $f$:

[p167]   $$f = 1 - 0.5(1 - k_{\text{c}})\left[ 1 - 2(\bar{\lambda}_{\text{LT}} - 0.8)^2 \right] = 1 - 0.5(1 - 0.94)\left[ 1 - 2(0.327)^2 \right] = 0.976$$

[p168]   $$\chi_{\text{LT,mod}} = \frac{\chi_{\text{LT}}}{f} = \frac{0.565}{0.976} = 0.579 \le 1.0$$

[p169]   $$M_{\text{b,Rd}} = \chi_{\text{LT,mod}} M_{\text{pl},y,\text{Rd}} = 0.579 \times 649.0 = 375.8\text{ kNm}$$

[p170] $$\frac{M_{y,\text{Ed}}}{M_{\text{b,Rd}}} = \frac{360}{375.8} = 0.958 \le 1.0 \implies \textbf{Adequate}$$

[p172] ---

[p174] ### 3.5 Conclusion

[p175] Governed by **lateral-torsional buckling**: Utilisation $= \mathbf{0.96}$. The beam is **ADEQUATE**.

[p177] ---

[p178] ---

[p180] # 4. BM3: 406 × 178 × 60 UKB Beam Verification

[p182] ### 4.1 Problem Definition & Loading

[p183] - **Section**: 406 × 178 × 60 UKB in S355, Span $L = 8.0\text{ m}$.

[p184] - **Arrangement**: Point loads $F_{\text{Ed}} = 112.5\text{ kN}$ at third points ($L_{\text{seg}} = 2.667\text{ m}$), providing lateral and torsional restraints.

[p185] - **Design Actions**: Central segment $M_{y,\text{Ed}} = 300\text{ kNm}$ (uniform), $V_{z,\text{Ed}} = 112.5\text{ kN}$.

[p187] ---

[p189] ### 4.2 Section & Material Properties

[p190] - $h = 406.4\text{ mm}$, $b = 177.9\text{ mm}$, $t_{\text{w}} = 7.9\text{ mm}$, $t_{\text{f}} = 12.8\text{ mm}$, $W_{\text{pl},y} = 1190\text{ cm}^3$

[p191] - $I_z = 1030\text{ cm}^4$, $I_{\text{t}} = 28.5\text{ cm}^4$, $I_{\text{w}} = 3.99 \times 10^{11}\text{ mm}^6$, $A_{\text{v},z} = 35.8\text{ cm}^2$

[p192] - $t_{\text{f}} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$, $\varepsilon = 0.814$.

[p194] ---

[p196] ### 4.3 Classification & Cross-Section Resistance

[p197] - Flange $c/t_{\text{f}} = 5.84 \le 9\varepsilon = 7.33$ (Class 1); Web $d/t_{\text{w}} = 45.6 \le 72\varepsilon = 58.6$ (Class 1).

[p198] - $V_{\text{pl},z,\text{Rd}} = 3580 \times (355 / \sqrt{3}) \times 10^{-3} = 733.7\text{ kN} \gg 112.5\text{ kN}$ (Low shear).

[p199] - $M_{\text{pl},y,\text{Rd}} = 1190 \times 10^3 \times 355 \times 10^{-6} = 422.5\text{ kNm}$.

[p201] ---

[p203] ### 4.4 Central Segment Lateral-Torsional Buckling

[p204] - Segment length $L_{\text{seg}} = 2667\text{ mm}$, uniform moment $\implies \psi = 1.0 \implies C_1 = 1.0$, $k_{\text{c}} = 1.0$.

[p205]   $$N_{\text{cr},z} = \frac{\pi^2 E I_z}{L_{\text{seg}}^2} = \frac{\pi^2 \times 210\,000 \times 1.03 \times 10^7}{2667^2} \times 10^{-3} = 2998\text{ kN}$$

[p206]   $$\sqrt{\frac{I_{\text{w}}}{I_z} + \frac{L^2 G I_{\text{t}}}{\pi^2 E I_z}} = \sqrt{\frac{3.99 \times 10^{11}}{1.03 \times 10^7} + \frac{2667^2 \times 80\,769 \times 2.85 \times 10^5}{\pi^2 \times 210\,000 \times 1.03 \times 10^7}} = \sqrt{38\,738 + 7668} = 215.4\text{ mm}$$

[p207]   $$M_{\text{cr}} = 1.0 \times 2998 \times 0.2154 = 645.8\text{ kNm}$$

[p208] - Slenderness: $\bar{\lambda}_{\text{LT}} = \sqrt{422.5 / 645.8} = 0.809$.

[p209] - $h/b = 406.4 / 177.9 = 2.28 > 2.0 \implies$ Curve **c** ($\alpha_{\text{LT}} = 0.49$).  

[p210]   $\Phi_{\text{LT}} = 0.5[1 + 0.49(0.809 - 0.4) + 0.75 \times 0.809^2] = 0.846$.

[p211]   $$\chi_{\text{LT}} = \frac{1}{0.846 + \sqrt{0.846^2 - 0.75 \times 0.809^2}} = 0.758$$

[p212]   Since $k_{\text{c}} = 1.0$, $f = 1.0 \implies \chi_{\text{LT,mod}} = 0.758$.

[p213]   $$M_{\text{b,Rd}} = 0.758 \times 422.5 = 320.3\text{ kNm}$$

[p214] $$\frac{M_{y,\text{Ed}}}{M_{\text{b,Rd}}} = \frac{300}{320.3} = 0.937 \le 1.0 \implies \textbf{Adequate}$$

[p216] ---

[p218] ### 4.5 Conclusion

[p219] Governed by **segment lateral-torsional buckling**: Utilisation $= \mathbf{0.94}$. The beam is **ADEQUATE**.

[p221] ---

[p222] ---

[p224] # 5. BM4: 305 × 305 × 97 UKC Biaxial Bending Verification

[p226] ### 5.1 Problem Definition & Loading

[p227] - **Section**: 305 × 305 × 97 UKC in S275, Span $L = 5.0\text{ m}$, unrestrained between supports.

[p228] - **Actions**: Vertical UDL ($M_{y,\text{Ed}} = 250\text{ kNm}$, $V_{z,\text{Ed}} = 200\text{ kN}$), Horizontal UDL ($M_{z,\text{Ed}} = 45\text{ kNm}$, $V_{y,\text{Ed}} = 36\text{ kN}$).

[p230] ---

[p232] ### 5.2 Section Properties & Classification

[p233] - $h = 307.9\text{ mm}$, $b = 305.3\text{ mm}$, $t_{\text{w}} = 9.9\text{ mm}$, $t_{\text{f}} = 15.4\text{ mm}$, $r = 15.2\text{ mm}$, $A = 123\text{ cm}^2$

[p234] - $W_{\text{pl},y} = 1590\text{ cm}^3$, $W_{\text{pl},z} = 730\text{ cm}^3$, $I_z = 7300\text{ cm}^4$, $I_{\text{t}} = 90.7\text{ cm}^4$, $I_{\text{w}} = 1.54\text{ dm}^6$

[p235] - $t_{\text{f}} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$. Cross-section is **Class 1**.

[p237] ---

[p239] ### 5.3 Cross-Section Resistance & Interaction (Cl. 6.2.9)

[p240] - Shear: $V_{\text{pl},z,\text{Rd}} = 552.5\text{ kN} > 2(200)\text{ kN}$; $V_{\text{pl},y,\text{Rd}} = 1493\text{ kN} \gg 36\text{ kN}$ (Low shear).

[p241] - Capacities: $M_{\text{pl},y,\text{Rd}} = 1590 \times 10^3 \times 275 \times 10^{-6} = 437.3\text{ kNm}$, $M_{\text{pl},z,\text{Rd}} = 730 \times 10^3 \times 275 \times 10^{-6} = 200.8\text{ kNm}$.

[p242] - Biaxial check: $\left( \frac{250}{437.3} \right)^2 + \frac{45}{200.8} = 0.327 + 0.224 = 0.551 \le 1.0 \implies \textbf{Pass}$.

[p244] ---

[p246] ### 5.4 Lateral-Torsional Buckling & Member Stability (Cl. 6.3.3)

[p247] - For vertical UDL, $C_1 = 1.132$:

[p248]   $$N_{\text{cr},z} = \frac{\pi^2 \times 210\,000 \times 7.30 \times 10^7}{5000^2} \times 10^{-3} = 6052\text{ kN}$$

[p249]   $$M_{\text{cr}} = 1.132 \times 6052 \times \sqrt{\frac{1.54 \times 10^{12}}{7.30 \times 10^7} + \frac{5000^2 \times 80\,769 \times 9.07 \times 10^5}{\pi^2 \times 210\,000 \times 7.30 \times 10^7}} \times 10^{-3} = 1.132 \times 6052 \times 0.1822 = 1248\text{ kNm}$$

[p250]   $$\bar{\lambda}_{\text{LT}} = \sqrt{\frac{437.3}{1248}} = 0.592$$

[p251]   $h/b = 1.008 \le 1.2 \implies$ Curve **b** ($\alpha_{\text{LT}} = 0.34$). $\Phi_{\text{LT}} = 0.664 \implies \chi_{\text{LT}} = 0.921$.  

[p252]   $k_{\text{c}} = 0.94 \implies f = 0.98 \implies \chi_{\text{LT,mod}} = 0.940 \implies M_{\text{b,Rd}} = 0.940 \times 437.3 = 411.1\text{ kNm}$.

[p253] - Member interaction (Eq. 6.62 with $N_{\text{Ed}} = 0$, $k_{zy} \approx 1.0$):

[p254]   $$\frac{M_{y,\text{Ed}}}{M_{\text{b,Rd}}} + \frac{M_{z,\text{Ed}}}{M_{\text{pl},z,\text{Rd}}} = \frac{250}{411.1} + \frac{45}{200.8} = 0.608 + 0.224 = 0.832 \le 1.0 \implies \textbf{Adequate}$$

[p256] ---

[p258] ### 5.5 Conclusion

[p259] Governing check is **member biaxial stability**: Utilisation $= \mathbf{0.83}$. The beam is **ADEQUATE**.

[p261] ---

[p262] ---

[p264] # 6. BM5: 610 × 229 × 125 UKB Beam Verification

[p266] ### 6.1 Problem Definition & Loading

[p267] - **Section**: 610 × 229 × 125 UKB in S275, Span $L = 3.0\text{ m}$.

[p268] - **Arrangement**: Point load $P = 1300\text{ kN}$ at $0.75\text{ m}$ from left support. Full lateral/torsional restraint at supports and load point.

[p269] - **Design Actions**: Left segment ($0.75\text{ m}$): $V_{z,\text{Ed}} = 975\text{ kN}$. Under load: $M_{y,\text{Ed}} = 731\text{ kNm}$. Right segment ($2.25\text{ m}$): $M$ varies from $731\text{ kNm}$ to $0$, $V_{z,\text{Ed}} = 325\text{ kN}$.

[p271] ---

[p273] ### 6.2 Section Properties & Classification

[p274] - $h = 612.2\text{ mm}$, $b = 229.0\text{ mm}$, $t_{\text{w}} = 11.9\text{ mm}$, $t_{\text{f}} = 19.6\text{ mm}$, $r = 12.7\text{ mm}$

[p275] - $W_{\text{pl},y} = 3680\text{ cm}^3$, $A_{\text{v},z} = 79.9\text{ cm}^2$, $I_z = 3930\text{ cm}^4$, $I_{\text{t}} = 153\text{ cm}^4$, $I_{\text{w}} = 3.44\text{ dm}^6$

[p276] - Material: $t_{\text{f}} = 19.6\text{ mm} > 16\text{ mm} \implies f_y = 265\text{ N/mm}^2$, $\varepsilon = \sqrt{235/265} = 0.942$.

[p277] - Cross-section is **Class 1** ($c/t_{\text{f}} = 4.89 \le 8.48$, $d/t_{\text{w}} = 46.0 \le 67.8$).

[p279] ---

[p281] ### 6.3 Shear Resistance & High Shear Bending Interaction (Cl. 6.2.8)

[p282] $$V_{\text{pl},z,\text{Rd}} = \frac{7990 \times (265 / \sqrt{3})}{1.0} \times 10^{-3} = 1222.5\text{ kN}$$

[p283] In the short span: $V_{z,\text{Ed}} = 975\text{ kN} > 0.5 V_{\text{pl},z,\text{Rd}} = 611.3\text{ kN} \implies \textbf{High Shear}$.

[p284] $$\rho = \left( \frac{2 V_{z,\text{Ed}}}{V_{\text{pl},z,\text{Rd}}} - 1 \right)^2 = \left( \frac{2 \times 975}{1222.5} - 1 \right)^2 = (1.595 - 1)^2 = 0.354$$

[p285] Web area: $A_{\text{w}} = (h - 2t_{\text{f}}) t_{\text{w}} = (612.2 - 2 \times 19.6) \times 11.9 = 6819\text{ mm}^2$.

[p286] $$M_{y,\text{V,Rd}} = \left( W_{\text{pl},y} - \frac{\rho A_{\text{w}}^2}{4 t_{\text{w}}} \right) \frac{f_y}{\gamma_{\text{M}0}} = \left( 3680 \times 10^3 - \frac{0.354 \times 6819^2}{4 \times 11.9} \right) \times 265 \times 10^{-6} = 883.5\text{ kNm}$$

[p287] $$\frac{M_{y,\text{Ed}}}{M_{y,\text{V,Rd}}} = \frac{731}{883.5} = 0.827 \le 1.0 \implies \textbf{Adequate}$$

[p289] ---

[p291] ### 6.4 Lateral-Torsional Buckling of Longer Segment ($L = 2.25\text{ m}$)

[p292] - Linear moment from $731\text{ kNm}$ to $0 \implies \psi = 0 \implies C_1 = 1.77$.

[p293]   $$N_{\text{cr},z} = \frac{\pi^2 \times 210\,000 \times 3.93 \times 10^7}{2250^2} \times 10^{-3} = 16\,090\text{ kN}$$

[p294]   $$M_{\text{cr}} = 1.77 \times 16\,090 \times \sqrt{\frac{3.44 \times 10^{12}}{3.93 \times 10^7} + \frac{2250^2 \times 80\,769 \times 1.53 \times 10^6}{\pi^2 \times 210\,000 \times 3.93 \times 10^7}} \times 10^{-3} = 1.77 \times 16\,090 \times 0.3086 = 8789\text{ kNm}$$

[p295]   $$\bar{\lambda}_{\text{LT}} = \sqrt{\frac{3680 \times 10^3 \times 265 \times 10^{-6}}{8789}} = \sqrt{\frac{975.2}{8789}} = 0.333 \le 0.4 \implies \chi_{\text{LT}} = 1.0$$

[p296] Lateral-torsional buckling is eliminated.

[p298] ---

[p300] ### 6.5 Conclusion

[p301] Governed by **bending-shear interaction** at the load position: Utilisation $= \mathbf{0.83}$. Adequate.

[p303] ---

[p304] ---

[p306] # 7. CO2: 254 × 254 × 89 UKC Column Verification

[p308] ### 7.1 Problem Definition & Loading

[p309] - **Section**: 254 × 254 × 89 UKC in S275, Length $L = 7.0\text{ m}$ pinned ends.

[p310] - **Restraints**: Tie at mid-height prevents minor axis translation ($L_{\text{cr},z} = 3.5\text{ m}$, $L_{\text{cr},y} = 7.0\text{ m}$).

[p311] - **Design Action**: $N_{\text{Ed}} = 1800\text{ kN}$.

[p313] ---

[p315] ### 7.2 Section Properties & Classification

[p316] - $h = 260.3\text{ mm}$, $b = 256.3\text{ mm}$, $t_{\text{w}} = 10.3\text{ mm}$, $t_{\text{f}} = 17.3\text{ mm}$, $A = 114\text{ cm}^2$

[p317] - $I_y = 14\,300\text{ cm}^4$, $i_y = 11.2\text{ cm}$; $I_z = 4860\text{ cm}^4$, $i_z = 6.55\text{ cm}$

[p318] - $t_{\text{f}} = 17.3\text{ mm} > 16\text{ mm} \implies f_y = 265\text{ N/mm}^2$, $\varepsilon = 0.942$. Cross-section is **Class 1**.

[p319] - $N_{\text{c,Rd}} = 11\,400 \times 265 \times 10^{-3} = 3021\text{ kN}$.

[p321] ---

[p323] ### 7.3 Flexural Buckling Resistance

[p324] - **Major Axis ($L_{\text{cr},y} = 7.0\text{ m}$)**:

[p325]   $$N_{\text{cr},y} = \frac{\pi^2 \times 210\,000 \times 1.43 \times 10^8}{7000^2} \times 10^{-3} = 6051\text{ kN} \implies \bar{\lambda}_y = \sqrt{\frac{3021}{6051}} = 0.707$$

[p326]   $h/b \le 1.2$, $t_{\text{f}} \le 100\text{ mm} \implies$ Curve **b** ($\alpha = 0.34$). $\Phi_y = 0.836 \implies \chi_y = 0.781$.

[p327]   $$N_{\text{b},y,\text{Rd}} = 0.781 \times 3021 = 2359\text{ kN}$$

[p328] - **Minor Axis ($L_{\text{cr},z} = 3.5\text{ m}$)**:

[p329]   $$N_{\text{cr},z} = \frac{\pi^2 \times 210\,000 \times 4.86 \times 10^7}{3500^2} \times 10^{-3} = 8221\text{ kN} \implies \bar{\lambda}_z = \sqrt{\frac{3021}{8221}} = 0.606$$

[p330]   Curve **c** ($\alpha = 0.49$). $\Phi_z = 0.783 \implies \chi_z = 0.782$.

[p331]   $$N_{\text{b},z,\text{Rd}} = 0.782 \times 3021 = 2362\text{ kN}$$

[p332] Major axis buckling governs slightly:

[p333] $$\frac{N_{\text{Ed}}}{N_{\text{b},y,\text{Rd}}} = \frac{1800}{2359} = 0.763 \le 1.0 \implies \textbf{Adequate}$$

[p335] ---

[p337] ### 7.4 Conclusion

[p338] Governed by **major-axis flexural buckling**: Utilisation $= \mathbf{0.76}$. The column is **ADEQUATE**.

[p340] ---

[p341] ---

[p343] # 8. CO3: 203 × 203 × 60 UKC Column Verification

[p345] ### 8.1 Problem Definition & Loading

[p346] - **Section**: 203 × 203 × 60 UKC in S355, Height $L = 4.5\text{ m}$.

[p347] - **Boundary Conditions**: Fixed base, pinned top ($L_{\text{cr}} = 0.85 L = 3.825\text{ m}$ about both axes).

[p348] - **Design Action**: $N_{\text{Ed}} = 1300\text{ kN}$.

[p350] ---

[p352] ### 8.2 Section Properties & Classification

[p353] - $h = 209.6\text{ mm}$, $b = 205.8\text{ mm}$, $t_{\text{w}} = 9.4\text{ mm}$, $t_{\text{f}} = 14.2\text{ mm}$, $A = 76.4\text{ cm}^2$

[p354] - $I_y = 6120\text{ cm}^4$, $I_z = 2070\text{ cm}^4$. $t_{\text{f}} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$. Cross-section is **Class 1**.

[p355] - $N_{\text{c,Rd}} = 7640 \times 355 \times 10^{-3} = 2712\text{ kN}$.

[p357] ---

[p359] ### 8.3 Flexural Buckling Resistance

[p360] - $L_{\text{cr}} = 3825\text{ mm}$.

[p361] - Minor Axis:

[p362]   $$N_{\text{cr},z} = \frac{\pi^2 \times 210\,000 \times 2.07 \times 10^7}{3825^2} \times 10^{-3} = 2933\text{ kN} \implies \bar{\lambda}_z = \sqrt{\frac{2712}{2933}} = 0.962$$

[p363]   Curve **c** ($\alpha = 0.49$). $\Phi_z = 1.149 \implies \chi_z = 0.562$.

[p364]   $$N_{\text{b},z,\text{Rd}} = 0.562 \times 2712 = 1524\text{ kN}$$

[p365] $$\frac{N_{\text{Ed}}}{N_{\text{b},z,\text{Rd}}} = \frac{1300}{1524} = 0.853 \le 1.0 \implies \textbf{Adequate}$$

[p367] ---

[p369] ### 8.4 Conclusion

[p370] Governed by **minor-axis flexural buckling**: Utilisation $= \mathbf{0.85}$. The column is **ADEQUATE**.

[p372] ---

[p373] ---

[p375] # 9. CO4: 250 × 150 × 10.0 Hot-Finished RHS Column Verification

[p377] ### 9.1 Problem Definition & Loading

[p378] - **Section**: 250 × 150 × 10.0 RHS in S355H, Length $L = 6.0\text{ m}$ pin-ended ($L_{\text{cr}} = 6.0\text{ m}$).

[p379] - **Design Action**: $N_{\text{Ed}} = 1150\text{ kN}$.

[p381] ---

[p383] ### 9.2 Section Properties & Classification

[p384] - $h = 250\text{ mm}$, $b = 150\text{ mm}$, $t = 10.0\text{ mm}$, $A = 74.2\text{ cm}^2$

[p385] - $I_y = 6650\text{ cm}^4$, $I_z = 2980\text{ cm}^4$. $t \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$, $\varepsilon = 0.814$.

[p386] - Classification: $c/t = (250 - 30) / 10 = 22.0 \le 33\varepsilon = 26.8 \implies$ **Class 1**.

[p387] - $N_{\text{c,Rd}} = 7420 \times 355 \times 10^{-3} = 2634\text{ kN}$.

[p389] ---

[p391] ### 9.3 Buckling Resistance

[p392] - Hot-finished hollow section: Table 6.2 specifies curve **a** ($\alpha = 0.21$) for all axes.

[p393] - Minor Axis ($z\text{-}z$):

[p394]   $$N_{\text{cr},z} = \frac{\pi^2 \times 210\,000 \times 2.98 \times 10^7}{6000^2} \times 10^{-3} = 1716\text{ kN} \implies \bar{\lambda}_z = \sqrt{\frac{2634}{1716}} = 1.239$$

[p395]   $$\Phi_z = 0.5[1 + 0.21(1.239 - 0.2) + 1.239^2] = 1.377 \implies \chi_z = \frac{1}{1.377 + \sqrt{1.377^2 - 1.239^2}} = 0.506$$

[p396]   $$N_{\text{b},z,\text{Rd}} = 0.506 \times 2634 = 1333\text{ kN}$$

[p397] $$\frac{N_{\text{Ed}}}{N_{\text{b},z,\text{Rd}}} = \frac{1150}{1333} = 0.863 \le 1.0 \implies \textbf{Adequate}$$

[p399] ---

[p401] ### 9.4 Conclusion

[p402] Governed by **minor-axis buckling**: Utilisation $= \mathbf{0.86}$. The column is **ADEQUATE**.

[p404] ---

[p405] ---

[p407] # 10. CO5: 406 × 178 × 74 UKB Strut Verification

[p409] ### 10.1 Problem Definition & Loading

[p410] - **Section**: 406 × 178 × 74 UKB in S275, Length $L = 3.0\text{ m}$ pin-ended.

[p411] - **Design Action**: $N_{\text{Ed}} = 1400\text{ kN}$.

[p413] ---

[p415] ### 10.2 Section Properties & Classification

[p416] - $h = 412.8\text{ mm}$, $b = 179.5\text{ mm}$, $t_{\text{w}} = 9.5\text{ mm}$, $t_{\text{f}} = 16.0\text{ mm}$, $A = 94.5\text{ cm}^2$

[p417] - $I_z = 1540\text{ cm}^4$, $i_z = 4.04\text{ cm}$. $f_y = 275\text{ N/mm}^2$, $\varepsilon = 1.0$.

[p418] - Flange $c/t_{\text{f}} = 4.67 \le 9.0$ (Class 1); Web $d/t_{\text{w}} = 37.9 \le 38\varepsilon = 38.0 \implies$ **Class 2**.

[p419] - $N_{\text{c,Rd}} = 9450 \times 275 \times 10^{-3} = 2599\text{ kN}$.

[p421] ---

[p423] ### 10.3 Flexural Buckling Resistance

[p424] - Minor Axis ($L_{\text{cr},z} = 3000\text{ mm}$):

[p425]   $$N_{\text{cr},z} = \frac{\pi^2 \times 210\,000 \times 1.54 \times 10^7}{3000^2} \times 10^{-3} = 3546\text{ kN} \implies \bar{\lambda}_z = \sqrt{\frac{2599}{3546}} = 0.856$$

[p426]   $h/b = 412.8 / 179.5 = 2.30 > 1.2$, $t_{\text{f}} \le 40\text{ mm} \implies$ Curve **b** ($\alpha = 0.34$).

[p427]   $$\Phi_z = 0.5[1 + 0.34(0.856 - 0.2) + 0.856^2] = 0.978 \implies \chi_z = 0.689$$

[p428]   $$N_{\text{b},z,\text{Rd}} = 0.689 \times 2599 = 1791\text{ kN}$$

[p429] $$\frac{N_{\text{Ed}}}{N_{\text{b},z,\text{Rd}}} = \frac{1400}{1791} = 0.782 \le 1.0 \implies \textbf{Adequate}$$

[p431] ---

[p433] ### 10.4 Conclusion

[p434] Governed by **minor-axis buckling**: Utilisation $= \mathbf{0.78}$. The strut is **ADEQUATE**.

[p436] ---

[p437] ---

[p439] # 11. BC1: 254 × 254 × 73 UKC Beam-Column Verification

[p441] ### 11.1 Problem Definition & Loading

[p442] - **Section**: 254 × 254 × 73 UKC in S275, Length $L = 5.0\text{ m}$ pinned ends.

[p443] - **Actions**: $N_{\text{Ed}} = 900\text{ kN}$; Top moments $M_{y,\text{Ed}} = 60\text{ kNm}$, $M_{z,\text{Ed}} = 5\text{ kNm}$ (both reducing to 0 at base). Verify using Annex B interaction factors.

[p445] ---

[p447] ### 11.2 Properties & Capacities

[p448] - $A = 93.1\text{ cm}^2$, $W_{\text{pl},y} = 992\text{ cm}^3$, $W_{\text{pl},z} = 453\text{ cm}^3$, $I_y = 11\,400\text{ cm}^4$, $I_z = 3910\text{ cm}^4$, $I_{\text{t}} = 57.6\text{ cm}^4$, $I_{\text{w}} = 5.63 \times 10^{11}\text{ mm}^6$.

[p449] - $f_y = 275\text{ N/mm}^2$. Cross-section is **Class 1**.

[p450] - $N_{\text{Rk}} = 2560\text{ kN}$, $M_{y,\text{Rk}} = 272.8\text{ kNm}$, $M_{z,\text{Rk}} = 124.6\text{ kNm}$.

[p452] ---

[p454] ### 11.3 Member Stability Factors

[p455] - Buckling:

[p456]   - $N_{\text{cr},y} = 4726\text{ kN} \implies \bar{\lambda}_y = 0.736 \implies \text{Curve } b \implies \chi_y = 0.760 \implies N_{\text{b},y,\text{Rd}} = 1946\text{ kN}$.

[p457]   - $N_{\text{cr},z} = 1621\text{ kN} \implies \bar{\lambda}_z = 1.257 \implies \text{Curve } c \implies \chi_z = 0.407 \implies N_{\text{b},z,\text{Rd}} = 1042\text{ kN}$.

[p458] - LTB: $\psi = 0 \implies C_1 = 1.77$.

[p459]   $M_{\text{cr}} = 1.77 \times 1621 \times \sqrt{\frac{5.63 \times 10^{11}}{3.91 \times 10^7} + \frac{5000^2 \times 80\,769 \times 5.76 \times 10^5}{\pi^2 \times 210\,000 \times 3.91 \times 10^7}} \times 10^{-3} = 486.3\text{ kNm}$.

[p460]   $\bar{\lambda}_{\text{LT}} = \sqrt{272.8 / 486.3} = 0.749 \implies \text{Curve } b \implies \chi_{\text{LT}} = 0.812 \implies M_{\text{b,Rd}} = 221.5\text{ kNm}$.

[p462] ---

[p464] ### 11.4 Annex B Interaction Factors & Verification

[p465] - Equivalent moment factors ($\psi = 0$): $C_{\text{my}} = C_{\text{mz}} = C_{\text{mLT}} = 0.6 + 0.4(0) = 0.6$.

[p466] - Interaction factors:

[p467]   $$k_{yy} = C_{\text{my}}\left[ 1 + (\bar{\lambda}_y - 0.2)\frac{N_{\text{Ed}}}{\chi_y N_{\text{Rk}}} \right] = 0.6\left[ 1 + (0.736 - 0.2)\frac{900}{1946} \right] = 0.749$$

[p468]   $$k_{zz} = C_{\text{mz}}\left[ 1 + (2\bar{\lambda}_z - 0.6)\frac{N_{\text{Ed}}}{\chi_z N_{\text{Rk}}} \right] \le C_{\text{mz}}\left[ 1 + 1.4\frac{N_{\text{Ed}}}{\chi_z N_{\text{Rk}}} \right] \implies k_{zz} = 0.6\left[ 1 + 1.4\frac{900}{1042} \right] = 1.326$$

[p469]   $$k_{yz} = 0.6 k_{zz} = 0.796$$

[p470]   $$k_{zy} = \left[ 1 - \frac{0.1\bar{\lambda}_z}{C_{\text{mLT}} - 0.25} \frac{N_{\text{Ed}}}{\chi_z N_{\text{Rk}}} \right] = 1 - \frac{0.1 \times 1.257}{0.6 - 0.25}\frac{900}{1042} = 0.689$$

[p471] - Interaction Equations (Cl. 6.3.3):

[p472]   $$\text{Eq. 6.61: } \frac{900}{1946} + 0.749 \times \frac{60}{221.5} + 0.796 \times \frac{5}{124.6} = 0.462 + 0.203 + 0.032 = 0.697 \le 1.0$$

[p473]   $$\text{Eq. 6.62: } \frac{900}{1042} + 0.689 \times \frac{60}{221.5} + 1.326 \times \frac{5}{124.6} = 0.864 + 0.187 + 0.053 = 1.104 > 1.0$$

[p475] ---

[p477] ### 11.5 Conclusion

[p478] The member satisfies major-axis buckling interaction (Eq. 6.61) but **fails minor-axis stability interaction** (Eq. 6.62, Utilisation $= \mathbf{1.10}$). The member is **NOT ADEQUATE** for the specified actions without intermediate restraint.

[p480] ---

[p481] ---

[p483] # 12. BC2: 305 × 305 × 118 UKC Column Verification

[p485] ### 12.1 Problem Definition & Loading

[p486] - **Section**: 305 × 305 × 118 UKC in S355, Storey height $L = 4.5\text{ m}$ in a braced frame.

[p487] - **Actions**: $N_{\text{Ed}} = 2200\text{ kN}$, double curvature end moments $M_{y,\text{Ed}} = 180\text{ kNm}$ (top) and $-90\text{ kNm}$ (bottom) ($\psi = -0.5$).

[p489] ---

[p491] ### 12.2 Properties & Buckling Resistances

[p492] - $A = 150\text{ cm}^2$, $W_{\text{pl},y} = 1960\text{ cm}^3$, $f_y = 345\text{ N/mm}^2$. Class 1.

[p493] - $N_{\text{Rk}} = 5175\text{ kN}$, $M_{y,\text{Rk}} = 676.2\text{ kNm}$.

[p494] - $L = 4.5\text{ m} \implies N_{\text{cr},y} = 28\,313\text{ kN}$, $N_{\text{cr},z} = 9270\text{ kN}$.

[p495]   - $\bar{\lambda}_y = 0.428 \implies \chi_y = 0.917 \implies N_{\text{b},y,\text{Rd}} = 4745\text{ kN}$.

[p496]   - $\bar{\lambda}_z = 0.747 \implies \chi_z = 0.702 \implies N_{\text{b},z,\text{Rd}} = 3633\text{ kN}$.

[p497] - LTB: Double curvature $\psi = -0.5 \implies C_1 = 2.6 \implies M_{\text{cr}} = 7254\text{ kNm}$.

[p498]   $\bar{\lambda}_{\text{LT}} = \sqrt{676.2 / 7254} = 0.305 \le 0.4 \implies \chi_{\text{LT}} = 1.0$ (No LTB).

[p500] ---

[p502] ### 12.3 Combined Action Check

[p503] - $C_{\text{my}} = 0.6 + 0.4(-0.5) = 0.4 \ge 0.4$.

[p504] - $k_{yy} = 0.4[1 + (0.428 - 0.2)(2200/4745)] = 0.442$.

[p505] - $k_{zy} = 0.6 k_{yy} = 0.265$.

[p506] - Verifications:

[p507]   $$\text{Eq. 6.61: } \frac{2200}{4745} + 0.442 \times \frac{180}{676.2} = 0.464 + 0.118 = 0.582 \le 1.0$$

[p508]   $$\text{Eq. 6.62: } \frac{2200}{3633} + 0.265 \times \frac{180}{676.2} = 0.606 + 0.071 = 0.677 \le 1.0$$

[p510] ---

[p512] ### 12.4 Conclusion

[p513] Governed by **Eq. 6.62**: Utilisation $= \mathbf{0.68}$. The column is **ADEQUATE**.

[p515] ---

[p516] ---

[p518] # 13. BC3: 406 × 178 × 60 UKB Beam-Column Verification

[p520] ### 13.1 Problem Definition & Loading

[p521] - **Section**: 406 × 178 × 60 UKB in S275, Span $L = 9.0\text{ m}$.

[p522] - **Restraints**: Compression flange restrained at $3.0\text{ m}$ centres by purlins ($L_{\text{cr},z} = 3.0\text{ m}$, $L_{\text{cr},y} = 9.0\text{ m}$).

[p523] - **Actions**: $N_{\text{Ed}} = 250\text{ kN}$, $M_{y,\text{Ed}} = 220\text{ kNm}$ (mid-span), $V_{z,\text{Ed}} = 98\text{ kN}$.

[p525] ---

[p527] ### 13.2 Properties & Resistances

[p528] - $A = 76.5\text{ cm}^2$, $W_{\text{pl},y} = 1190\text{ cm}^3$, $I_y = 21\,600\text{ cm}^4$, $I_z = 1030\text{ cm}^4$. $f_y = 275\text{ N/mm}^2$. Class 1.

[p529] - $N_{\text{Rk}} = 2104\text{ kN}$, $M_{\text{pl},y,\text{Rd}} = 327.3\text{ kNm}$.

[p530] - Major buckling: $N_{\text{cr},y} = 5526\text{ kN} \implies \bar{\lambda}_y = 0.617 \implies \chi_y = 0.884 \implies N_{\text{b},y,\text{Rd}} = 1860\text{ kN}$.

[p531] - Minor buckling: $N_{\text{cr},z} = 2371\text{ kN} \implies \bar{\lambda}_z = 0.942 \implies \chi_z = 0.630 \implies N_{\text{b},z,\text{Rd}} = 1326\text{ kN}$.

[p532] - Central segment LTB ($L_{\text{seg}} = 3.0\text{ m}$, parabolic moment): $M_{\text{cr}} = 589\text{ kNm} \implies \bar{\lambda}_{\text{LT}} = 0.745 \implies \chi_{\text{LT}} = 0.785 \implies M_{\text{b,Rd}} = 256.9\text{ kNm}$.

[p534] ---

[p536] ### 13.3 Member Interaction

[p537] - $C_{\text{my}} = 0.95$, $k_{yy} = 0.95[1 + (0.617 - 0.2)(250 / 1860)] = 1.003$.

[p538]   $$\text{Eq. 6.61: } \frac{250}{1860} + 1.003 \times \frac{220}{256.9} = 0.134 + 0.859 = 0.993 \le 1.0 \implies \textbf{Adequate}$$

[p540] ---

[p542] ### 13.4 Conclusion

[p543] Governed by **major-axis bending and buckling interaction**: Utilisation $= \mathbf{0.99}$. The member is **ADEQUATE**.

[p545] ---

[p546] ---

[p548] # 14. BC4: 300 × 200 × 10.0 Hot-Finished RHS Beam-Column Verification

[p550] ### 14.1 Problem Definition & Loading

[p551] - **Section**: 300 × 200 × 10.0 RHS in S355H, Length $L = 5.0\text{ m}$ pinned ends.

[p552] - **Actions**: $N_{\text{Ed}} = 1100\text{ kN}$, Top moments $M_{y,\text{Ed}} = 120\text{ kNm}$, $M_{z,\text{Ed}} = 40\text{ kNm}$ (both reducing to 0 at base).

[p554] ---

[p556] ### 14.2 Properties & Member Buckling

[p557] - $A = 94.2\text{ cm}^2$, $W_{\text{pl},y} = 964\text{ cm}^3$, $W_{\text{pl},z} = 718\text{ cm}^3$, $f_y = 355\text{ N/mm}^2$. Class 1.

[p558] - $N_{\text{Rk}} = 3344\text{ kN}$, $M_{y,\text{Rk}} = 342.2\text{ kNm}$, $M_{z,\text{Rk}} = 254.9\text{ kNm}$.

[p559] - Hollow section $\implies \chi_{\text{LT}} = 1.0$ (LTB not susceptible).

[p560] - $L = 5.0\text{ m}$:

[p561]   - $N_{\text{cr},y} = 10\,363\text{ kN} \implies \bar{\lambda}_y = 0.568 \implies \chi_y = 0.899 \implies N_{\text{b},y,\text{Rd}} = 3006\text{ kN}$.

[p562]   - $N_{\text{cr},z} = 5275\text{ kN} \implies \bar{\lambda}_z = 0.796 \implies \chi_z = 0.796 \implies N_{\text{b},z,\text{Rd}} = 2662\text{ kN}$.

[p564] ---

[p566] ### 14.3 Combined Action Check (Annex B)

[p567] - $\psi = 0 \implies C_{\text{my}} = C_{\text{mz}} = 0.6$.

[p568] - $k_{yy} = 0.6[1 + (0.568 - 0.2)(1100/3006)] = 0.681$; $k_{zz} = 0.6[1 + (0.796 - 0.2)(1100/2662)] = 0.748$.

[p569] - $k_{yz} = 0.6 k_{zz} = 0.449$; $k_{zy} = 0.6 k_{yy} = 0.409$.

[p570]   $$\text{Eq. 6.61: } \frac{1100}{3006} + 0.681 \times \frac{120}{342.2} + 0.449 \times \frac{40}{254.9} = 0.366 + 0.239 + 0.070 = 0.675 \le 1.0$$

[p571]   $$\text{Eq. 6.62: } \frac{1100}{2662} + 0.409 \times \frac{120}{342.2} + 0.748 \times \frac{40}{254.9} = 0.413 + 0.143 + 0.117 = 0.673 \le 1.0$$

[p573] ---

[p575] ### 14.4 Conclusion

[p576] Governed by **Eq. 6.61**: Utilisation $= \mathbf{0.68}$. The member is **ADEQUATE**.

[p578] ---

[p579] ---

[p581] # 15. BC5: 203 × 203 × 52 UKC Beam-Column Verification

[p583] ### 15.1 Problem Definition & Loading

[p584] - **Section**: 203 × 203 × 52 UKC in S355, Length $L = 6.0\text{ m}$.

[p585] - **Restraints**: Mid-height restraint against minor-axis displacement and twist ($L_{\text{cr},z} = 3.0\text{ m}$, $L_{\text{cr},y} = 6.0\text{ m}$).

[p586] - **Actions**: $N_{\text{Ed}} = 600\text{ kN}$; Top moments $M_{y,\text{Ed}} = 40\text{ kNm}$, $M_{z,\text{Ed}} = 12\text{ kNm}$ (upper segment moments: $40 \to 20\text{ kNm}$, $12 \to 6\text{ kNm}$, $\psi = 0.5$).

[p588] ---

[p590] ### 15.2 Properties & Buckling Resistances

[p591] - $A = 66.4\text{ cm}^2$, $W_{\text{pl},y} = 568\text{ cm}^3$, $W_{\text{pl},z} = 264\text{ cm}^3$, $f_y = 355\text{ N/mm}^2$. Class 1.

[p592] - $N_{\text{Rk}} = 2357\text{ kN}$, $M_{y,\text{Rk}} = 201.6\text{ kNm}$, $M_{z,\text{Rk}} = 93.7\text{ kNm}$.

[p593] - Major buckling ($6.0\text{ m}$): $N_{\text{cr},y} = 3028\text{ kN} \implies \bar{\lambda}_y = 0.882 \implies \chi_y = 0.670 \implies N_{\text{b},y,\text{Rd}} = 1579\text{ kN}$.

[p594] - Minor buckling ($3.0\text{ m}$): $N_{\text{cr},z} = 4099\text{ kN} \implies \bar{\lambda}_z = 0.758 \implies \chi_z = 0.694 \implies N_{\text{b},z,\text{Rd}} = 1636\text{ kN}$.

[p595] - Segment LTB ($3.0\text{ m}$, $\psi = 0.5$): $C_1 = 1.32 \implies M_{\text{cr}} = 671\text{ kNm} \implies \bar{\lambda}_{\text{LT}} = 0.548 \implies \chi_{\text{LT}} = 0.892 \implies M_{\text{b,Rd}} = 179.8\text{ kNm}$.

[p597] ---

[p599] ### 15.3 Member Interaction Verification

[p600] - $\psi = 0.5 \implies C_{\text{my}} = C_{\text{mz}} = 0.6 + 0.4(0.5) = 0.8$.

[p601] - $k_{yy} = 0.8[1 + (0.882 - 0.2)(600 / 1579)] = 1.007$; $k_{zz} = 0.8[1 + (0.758 - 0.2)(600 / 1636)] = 0.964$.

[p602] - $k_{yz} = 0.6 k_{zz} = 0.578$; $k_{zy} = 0.6 k_{yy} = 0.604$.

[p603]   $$\text{Eq. 6.61: } \frac{600}{1579} + 1.007 \times \frac{40}{179.8} + 0.578 \times \frac{12}{93.7} = 0.380 + 0.224 + 0.074 = 0.678 \le 1.0$$

[p604]   $$\text{Eq. 6.62: } \frac{600}{1636} + 0.604 \times \frac{40}{179.8} + 0.964 \times \frac{12}{93.7} = 0.367 + 0.134 + 0.123 = 0.624 \le 1.0$$

[p606] ---

[p608] ### 15.4 Conclusion

[p609] Governed by **Eq. 6.61**: Utilisation $= \mathbf{0.68}$. The member is **ADEQUATE**.

[p611] ---

[p612] ---

[p614] # 16. CN1: Fin Plate Beam-to-Column Connection Verification

[p616] ### 16.1 Problem Definition & Loading

[p617] - **Components**: Supported beam 406 × 178 × 60 UKB ($t_{\text{w}} = 7.9\text{ mm}$, S275); Column 254 × 254 × 89 UKC ($t_{\text{f}} = 17.3\text{ mm}$, S275).

[p618] - **Fin Plate**: $290 \times 100 \times 10\text{ mm}$ in S275 ($f_y = 275\text{ MPa}$, $f_{\text{u}} = 430\text{ MPa}$). Welded with $8\text{ mm}$ fillet welds both sides.

[p619] - **Fasteners**: 1 vertical line of 4 M20 class 8.8 bolts ($p_1 = 70\text{ mm}$, $e_1 = 40\text{ mm}$, $e_2 = 50\text{ mm}$, $z = 50\text{ mm}$).

[p620] - **Design Actions**: $V_{\text{Ed}} = 250\text{ kN}$, tying force $F_{\text{Ed}} = 80\text{ kN}$ (separate).

[p622] ---

[p624] ### 16.2 Bolt Group under Shear and Eccentricity

[p625] - Bolt Shear: $F_{\text{v,Rd}} = \frac{0.6 \times 800 \times 245}{1.25} \times 10^{-3} = 94.1\text{ kN/bolt}$.

[p626] - Shear eccentricity moment: $M_{\text{Ed}} = 250 \times 0.050 = 12.5\text{ kNm}$.

[p627] - Bolt group polar coordinate $\sum y_i^2 = 2(35^2 + 105^2) = 24\,500\text{ mm}^2$.

[p628]   - Vertical shear per bolt: $F_{\text{v,Ed}} = 250 / 4 = 62.5\text{ kN}$.

[p629]   - Horizontal force due to moment: $F_{\text{h,Ed}} = \frac{12.5 \times 10^6 \times 105}{24\,500} \times 10^{-3} = 53.6\text{ kN}$.

[p630]   - Resultant critical bolt force:

[p631]     $$F_{\text{Ed,bolt}} = \sqrt{62.5^2 + 53.6^2} = 82.3\text{ kN} \le F_{\text{v,Rd}} = 94.1\text{ kN} \quad (\text{Utilisation} = 0.875)$$

[p632] - Bolt Bearing on Beam Web ($t_{\text{w}} = 7.9\text{ mm}$):

[p633]   $\alpha_{\text{b}} = 0.606$, $k_1 = 2.5 \implies F_{\text{b,Rd}} = \frac{2.5 \times 0.606 \times 430 \times 20 \times 7.9}{1.25} \times 10^{-3} = 82.3\text{ kN} \ge 82.3\text{ kN} \implies \textbf{Adequate}$.

[p635] ---

[p637] ### 16.3 Fin Plate & Weld Resistances

[p638] - Plate Gross Shear: $V_{\text{pl,Rd}} = \frac{(290 \times 10) \times (275/\sqrt{3})}{1.0} \times 10^{-3} = 460.5\text{ kN} > 250\text{ kN}$.

[p639] - Fillet Welds ($a = 8/\sqrt{2} = 5.66\text{ mm}$, length $290\text{ mm}$ both sides):  

[p640]   Weld resistance exceeds combined vertical shear and eccentric moment ($\tau_{||} = 76.1\text{ MPa}$, $\sigma_\perp = \tau_\perp = 78.8\text{ MPa} \implies \sigma_{\text{vm}} = 198.8\text{ MPa} \le 404.7\text{ MPa}$).

[p642] ---

[p644] ### 16.4 Tying Resistance ($F_{\text{Ed}} = 80\text{ kN}$)

[p645] Tension per bolt $= 80 / 4 = 20\text{ kN} \ll F_{\text{t,Rd}} = 137.2\text{ kN}$. Plate net tension and web tension exceed $80\text{ kN}$.

[p647] ---

[p649] ### 16.5 Conclusion

[p650] Governed by **bolt shear-bearing interaction**: Utilisation $= \mathbf{0.88}$. The connection is **ADEQUATE**.

[p652] ---

[p653] ---

[p655] # 17. CN2: Notched Beam Fin-Plate Connection Verification

[p657] ### 17.1 Problem Definition & Loading

[p658] - **Components**: Supported 356 × 171 × 51 UKB ($t_{\text{w}} = 7.4\text{ mm}$, S275) notched $50\text{ mm}$ deep × $120\text{ mm}$ long; Primary 533 × 210 × 92 UKB ($t_{\text{w}} = 10.1\text{ mm}$, S275).

[p659] - **Fin Plate**: $220 \times 100 \times 10\text{ mm}$ S275, 3 M20 class 8.8 bolts ($p_1 = 70\text{ mm}$, $e_1 = 40\text{ mm}$, $e_2 = 50\text{ mm}$, $z = 50\text{ mm}$).

[p660] - **Design Actions**: $V_{\text{Ed}} = 150\text{ kN}$, tying force $F_{\text{Ed}} = 60\text{ kN}$.

[p662] ---

[p664] ### 17.2 Bolt Group Resistance

[p665] - $M_{\text{Ed}} = 150 \times 0.050 = 7.5\text{ kNm}$. $\sum y_i^2 = 2 \times 70^2 = 9800\text{ mm}^2$.

[p666] - $F_{\text{v,Ed}} = 150 / 3 = 50.0\text{ kN}$, $F_{\text{h,Ed}} = \frac{7.5 \times 10^6 \times 70}{9800} \times 10^{-3} = 53.6\text{ kN}$.

[p667] - $F_{\text{Ed,bolt}} = \sqrt{50^2 + 53.6^2} = 73.3\text{ kN} \le F_{\text{v,Rd}} = 94.1\text{ kN} \implies \textbf{Pass}$ (Utilisation $= 0.779$).

[p669] ---

[p671] ### 17.3 Notched Beam Section Resistance

[p672] - Net depth $d_{\text{net}} = 355.6 - 50 = 305.6\text{ mm}$.

[p673] - Moment at notch root: $M_{\text{Ed,notch}} = 150 \times (0.120 + 0.010) = 19.5\text{ kNm}$.

[p674] - Elastic modulus of tee section $W_{\text{el,notch}} = 312\text{ cm}^3 \implies M_{\text{c,Rd}} = 312 \times 275 \times 10^{-3} = 85.8\text{ kNm} \gg 19.5\text{ kNm}$.

[p675] - Shear capacity of web at notch: $V_{\text{pl,Rd}} = (305.6 \times 7.4) \times (275/\sqrt{3}) \times 10^{-3} = 359\text{ kN} > 150\text{ kN}$.

[p677] ---

[p679] ### 17.4 Tying Resistance & Stability

[p680] - Tying force $60\text{ kN} < 3 \times F_{\text{t,Rd}} = 411\text{ kN}$. Web stability under SCI P358 verified.

[p682] ---

[p684] ### 17.5 Conclusion

[p685] Governed by **bolt shear-bearing interaction**: Utilisation $= \mathbf{0.78}$. The connection is **ADEQUATE**.

[p687] ---

[p688] ---

[p690] # 18. CN3: Flexible Partial-Depth End Plate Connection Verification

[p692] ### 18.1 Problem Definition & Loading

[p693] - **Components**: Supported 457 × 191 × 67 UKB ($t_{\text{w}} = 8.5\text{ mm}$, S275); Column 305 × 305 × 118 UKC web ($t_{\text{w}} = 12.0\text{ mm}$, S275).

[p694] - **End Plate**: $290 \times 150 \times 10\text{ mm}$ S275, welded with $6\text{ mm}$ fillet welds both sides.

[p695] - **Fasteners**: 2 lines of 4 M20 class 8.8 bolts ($n = 8$, $p_1 = 70\text{ mm}$, $p_2 = 90\text{ mm}$, $e_1 = 40\text{ mm}$, $e_2 = 30\text{ mm}$).

[p696] - **Design Actions**: $V_{\text{Ed}} = 300\text{ kN}$, tying force $F_{\text{Ed}} = 90\text{ kN}$.

[p698] ---

[p700] ### 18.2 Shear Checks

[p701] - Bolt Group Shear: $V_{\text{Rd,bolts}} = 8 \times 94.1 = 752.8\text{ kN} > 300\text{ kN}$.

[p702] - Web Welds: Double $6\text{ mm}$ fillets ($a = 4.24\text{ mm}$), $L_{\text{w}} = 290\text{ mm}$:

[p703]   $$V_{\text{w,Rd}} = 2 \times 4.24 \times 290 \times \frac{430}{\sqrt{3} \times 0.85 \times 1.25} \times 10^{-3} = 574\text{ kN} > 300\text{ kN}$$

[p704] - Supported Beam Web Shear: $A_{\text{v}} = 290 \times 8.5 = 2465\text{ mm}^2 \implies V_{\text{pl,Rd}} = 2465 \times (275/\sqrt{3}) \times 10^{-3} = 391.4\text{ kN} > 300\text{ kN}$.

[p706] ---

[p708] ### 18.3 Tying Resistance ($F_{\text{Ed}} = 90\text{ kN}$)

[p709] - T-stub Mode 1/2 of $10\text{ mm}$ flexible end plate provides $F_{\text{t,Rd}} > 140\text{ kN} > 90\text{ kN}$.

[p711] ---

[p713] ### 18.4 Conclusion

[p714] Governed by **beam web shear**: Utilisation $= 300 / 391.4 = \mathbf{0.77}$. The connection is **ADEQUATE**.

[p716] ---

[p717] ---

[p719] # 19. CN4: Full-Depth Flexible End Plate Connection Verification

[p721] ### 19.1 Problem Definition & Loading

[p722] - **Components**: Supported 533 × 210 × 82 UKB in S355 ($t_{\text{w}} = 9.6\text{ mm}$, $d = 476.5\text{ mm}$); Column 356 × 368 × 153 UKC in S355 ($t_{\text{f}} = 20.7\text{ mm}$).

[p723] - **End Plate**: $250\text{ mm}$ wide × $12\text{ mm}$ thick in S275, welded all round with $8\text{ mm}$ fillet welds.

[p724] - **Fasteners**: 2 vertical lines of 6 M20 class 8.8 bolts ($n = 12$, $p_1 = 70\text{ mm}$, $p_2 = 140\text{ mm}$, $e_2 = 55\text{ mm}$).

[p725] - **Design Actions**: $V_{\text{Ed}} = 750\text{ kN}$, tying force $F_{\text{Ed}} = 150\text{ kN}$.

[p727] ---

[p729] ### 19.2 Shear Resistances

[p730] - Bolt Group Shear: $V_{\text{Rd,bolts}} = 12 \times 94.1 = 1129\text{ kN} > 750\text{ kN}$.

[p731] - Supported Web Shear: $A_{\text{v}} = 476.5 \times 9.6 = 4574\text{ mm}^2 \implies V_{\text{pl,Rd}} = \frac{4574 \times (355 / \sqrt{3})}{1.0} \times 10^{-3} = 937.5\text{ kN} > 750\text{ kN}$.

[p732]   $$\frac{V_{\text{Ed}}}{V_{\text{pl,Rd}}} = \frac{750}{937.5} = 0.800 \le 1.0 \implies \textbf{Adequate}$$

[p733] - Beam Web Welds ($a = 5.66\text{ mm}$ both sides along web depth):

[p734]   $$V_{\text{w,Rd}} = 2 \times 5.66 \times 476.5 \times \frac{490}{\sqrt{3} \times 0.90 \times 1.25} \times 10^{-3} = 1354\text{ kN} \gg 750\text{ kN}$$

[p736] ---

[p738] ### 19.3 Tying Resistance ($F_{\text{Ed}} = 150\text{ kN}$)

[p739] Total 12 bolts in tension $\implies 12 \times 137.2 = 1646\text{ kN}$. T-stub resistance of end plate and column flange exceeds $150\text{ kN}$.

[p741] ---

[p743] ### 19.4 Conclusion

[p744] Governed by **beam web shear**: Utilisation $= \mathbf{0.80}$. The connection is **ADEQUATE**.

[p746] ---

[p747] ---

[p749] # 20. CN5: Column Bearing Splice Verification

[p751] ### 20.1 Problem Definition & Loading

[p752] - **Column**: 305 × 305 × 118 UKC in S355 ($A = 150\text{ cm}^2$, $W_{\text{el},y} = 1759\text{ cm}^3$, $h = 314.5\text{ mm}$, $t_{\text{f}} = 18.7\text{ mm}$, $b = 307.4\text{ mm}$). Ends prepared for full contact in bearing.

[p753] - **Flange Cover Plates**: $630 \times 210 \times 15\text{ mm}$ S275 ($f_y = 275\text{ MPa}$, $f_{\text{u}} = 430\text{ MPa}$). 6 preloaded M20 8.8 bolts each side (3 rows of 2, $p_1 = 90\text{ mm}$, gauge $150\text{ mm}$, edge $30\text{ mm}$). Class D friction surface ($\mu = 0.20$).

[p754] - **Web Plates**: $300 \times 170 \times 10\text{ mm}$ S275, 4 M20 8.8 bolts each side.

[p755] - **Actions**: ULS $N_{\text{Ed}} = 1500\text{ kN}$, $M_{\text{Ed}} = 260\text{ kNm}$ ($N_{\text{Ed,G}} = 900\text{ kN}$). SLS $N = 1100\text{ kN}$, $M = 145\text{ kNm}$. Accidental Tying $= 300\text{ kN}$.

[p757] ---

[p759] ### 20.2 Load Transfer & Flange Net Tension Assessment

[p760] Since ends are prepared for bearing, all compressive stress is transmitted directly by contact bearing between column shafts. Cover plates and bolts need only resist net tension where decompression occurs.

[p761] - Lever arm between flange centroids: $z = h - t_{\text{f}} = 314.5 - 18.7 = 295.8\text{ mm}$.

[p762] - Flange force from ULS moment: $F_{\text{M,Ed}} = \frac{260}{0.2958} = 879.0\text{ kN}$.

[p763] - Flange compressive preload from axial force (flange area fraction $\approx 2 \times 307.4 \times 18.7 / 15\,000 = 0.766$):

[p764]   $$F_{\text{N,Ed}} = 0.5 \times (0.766 \times 1500) = 574.5\text{ kN}$$

[p765] - Net tensile force in tension flange at ULS:

[p766]   $$F_{\text{t,Ed}} = 879.0 - 574.5 = 304.5\text{ kN}$$

[p768] ---

[p770] ### 20.3 Flange Cover Plate Tensile Resistance

[p771] - Gross yielding: $N_{\text{pl,Rd}} = \frac{(210 \times 15) \times 275}{1.0} \times 10^{-3} = 866.3\text{ kN} > 304.5\text{ kN}$.

[p772] - Net section rupture ($d_0 = 22\text{ mm}$):

[p773]   $$N_{\text{u,Rd}} = \frac{0.9 \times (210 - 2 \times 22) \times 15 \times 430}{1.25} \times 10^{-3} = 770.9\text{ kN} > 304.5\text{ kN}$$

[p774] - Block tearing resistance $V_{\text{eff,1,Rd}} > 500\text{ kN} > 304.5\text{ kN}$.

[p776] ---

[p778] ### 20.4 Flange Bolt Group & SLS Slip Resistance

[p779] - Bolt shear resistance (6 M20 8.8): $6 \times 94.1 = 564.6\text{ kN} > 304.5\text{ kN}$.

[p780] - SLS Preloaded Slip Check (BS EN 1993-1-8 Cl. 3.9):

[p781]   - Preload per bolt: $F_{\text{p,C}} = 0.7 f_{\text{ub}} A_{\text{s}} = 0.7 \times 800 \times 245 \times 10^{-3} = 137.2\text{ kN}$.

[p782]   - Slip resistance per bolt ($k_{\text{s}} = 1.0$, $\mu = 0.20$, $\gamma_{\text{M3}} = 1.10$):

[p783]     $$F_{\text{s,Rd}} = \frac{1.0 \times 0.20 \times 137.2}{1.10} = 24.95\text{ kN}$$

[p784]   - For 6 bolts: $F_{\text{s,Rd,tot}} = 6 \times 24.95 = 149.7\text{ kN}$.

[p785]   - SLS Net tension:

[p786]     $$F_{\text{t,Ed,ser}} = \frac{145}{0.2958} - 0.5 \times (0.766 \times 1100) = 490.2 - 421.3 = 68.9\text{ kN} \le 149.7\text{ kN} \implies \textbf{No Slip at SLS}$$

[p788] ---

[p790] ### 20.5 Accidental Tying Verification ($F_{\text{tie}} = 300\text{ kN}$)

[p791] Tying capacity of two flange plates plus web plates:

[p792] $$N_{\text{tie,Rd}} = 2 \times N_{\text{u,Rd,flange}} = 2 \times 770.9 = 1541.8\text{ kN} \gg 300\text{ kN}$$

[p794] ---

[p796] ### 20.6 Conclusion

[p797] Governed by **flange net tension ULS shear/rupture**: Utilisation $= 304.5 / 564.6 = \mathbf{0.54}$. The splice is **ADEQUATE**.

[p799] ---

[p800] ---

[p802] # Summary of Verification Outcomes

[p804] | Benchmark | Member / Connection | Governing Check | Capacity | Design Action | Utilisation | Conclusion |

[p805] | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

[p806] | **CO1** | 305 × 305 × 118 UKC Column | Minor-axis flexural buckling ($N_{\text{b},z,\text{Rd}}$) | $3328\text{ kN}$ | $3200\text{ kN}$ | **0.96** | **Adequate** |

[p807] | **BM1** | 457 × 191 × 67 UKB Beam | Cross-section bending ($M_{\text{c},y,\text{Rd}}$) | $398.8\text{ kNm}$ | $330.0\text{ kNm}$ | **0.83** | **Adequate** |

[p808] | **BM2** | 533 × 210 × 92 UKB Beam | Lateral-torsional buckling ($M_{\text{b,Rd}}$) | $375.8\text{ kNm}$ | $360.0\text{ kNm}$ | **0.96** | **Adequate** |

[p809] | **BM3** | 406 × 178 × 60 UKB Beam | Segment LTB ($M_{\text{b,Rd}}$) | $320.3\text{ kNm}$ | $300.0\text{ kNm}$ | **0.94** | **Adequate** |

[p810] | **BM4** | 305 × 305 × 97 UKC Beam | Biaxial member stability interaction (Eq. 6.62) | $1.00$ | Interaction | **0.83** | **Adequate** |

[p811] | **BM5** | 610 × 229 × 125 UKB Beam | High-shear bending interaction ($M_{y,\text{V,Rd}}$) | $883.5\text{ kNm}$ | $731.0\text{ kNm}$ | **0.83** | **Adequate** |

[p812] | **CO2** | 254 × 254 × 89 UKC Column | Major-axis flexural buckling ($N_{\text{b},y,\text{Rd}}$) | $2359\text{ kN}$ | $1800\text{ kN}$ | **0.76** | **Adequate** |

[p813] | **CO3** | 203 × 203 × 60 UKC Column | Minor-axis flexural buckling ($N_{\text{b},z,\text{Rd}}$) | $1524\text{ kN}$ | $1300\text{ kN}$ | **0.85** | **Adequate** |

[p814] | **CO4** | 250 × 150 × 10 RHS Column | Minor-axis flexural buckling ($N_{\text{b},z,\text{Rd}}$) | $1333\text{ kN}$ | $1150\text{ kN}$ | **0.86** | **Adequate** |

[p815] | **CO5** | 406 × 178 × 74 UKB Strut | Minor-axis flexural buckling ($N_{\text{b},z,\text{Rd}}$) | $1791\text{ kN}$ | $1400\text{ kN}$ | **0.78** | **Adequate** |

[p816] | **BC1** | 254 × 254 × 73 UKC Beam-Col | Combined interaction (Eq. 6.62) | $1.00$ | Interaction | **1.10** | **NOT Adequate** |

[p817] | **BC2** | 305 × 305 × 118 UKC Column | Combined interaction (Eq. 6.62) | $1.00$ | Interaction | **0.68** | **Adequate** |

[p818] | **BC3** | 406 × 178 × 60 UKB Beam-Col | Combined interaction (Eq. 6.61) | $1.00$ | Interaction | **0.99** | **Adequate** |

[p819] | **BC4** | 300 × 200 × 10 RHS Beam-Col | Combined interaction (Eq. 6.61) | $1.00$ | Interaction | **0.68** | **Adequate** |

[p820] | **BC5** | 203 × 203 × 52 UKC Beam-Col | Combined interaction (Eq. 6.61) | $1.00$ | Interaction | **0.68** | **Adequate** |

[p821] | **CN1** | Fin Plate Connection | Bolt shear-bearing interaction | $94.1\text{ kN}$ | $82.3\text{ kN}$ | **0.88** | **Adequate** |

[p822] | **CN2** | Notched Secondary Fin Plate | Bolt shear-bearing interaction | $94.1\text{ kN}$ | $73.3\text{ kN}$ | **0.78** | **Adequate** |

[p823] | **CN3** | Flexible Partial End Plate | Beam web shear capacity ($V_{\text{pl,Rd}}$) | $391.4\text{ kN}$ | $300.0\text{ kN}$ | **0.77** | **Adequate** |

[p824] | **CN4** | Full-Depth Flexible End Plate| Beam web shear capacity ($V_{\text{pl,Rd}}$) | $937.5\text{ kN}$ | $750.0\text{ kN}$ | **0.80** | **Adequate** |

[p825] | **CN5** | Column Bearing Splice | Flange net tension / bolt shear | $564.6\text{ kN}$ | $304.5\text{ kN}$ | **0.54** | **Adequate** |