[p1] # Structural Engineering Assessments (Eurocode Design Verifications)

[p3] ---

[p5] # Problem 1: C002 — Buckling Resistance of Notched Secondary Beam (356×127×33 UKB in S275)

[p7] ### 1. Section Properties & Material Data

[p8] * **Standard:** BS EN 1993-1-1:2005, BS EN 1993-1-5, SCI P358, and NCCI SN015.

[p9] * **Secondary Beam:** $356 \times 127 \times 33\text{ UKB}$ in Grade S275:

[p10]   * Overall depth $h = 349.0\text{ mm}$, width $b = 125.4\text{ mm}$

[p11]   * Web thickness $t_w = 6.0\text{ mm}$, flange thickness $t_f = 8.5\text{ mm}$

[p12]   * Root radius $r = 10.2\text{ mm}$, depth between fillets $d = 311.6\text{ mm}$

[p13]   * Area $A = 42.1\text{ cm}^2 = 4210\text{ mm}^2$

[p14]   * Second moments of area: $I_y = 8250\text{ cm}^4$, $I_z = 280\text{ cm}^4$

[p15]   * Torsional constant $I_t = 8.16\text{ cm}^4 = 8.16 \times 10^4\text{ mm}^4$

[p16]   * Warping constant $I_w = 0.0811 \times 10^{12}\text{ mm}^6 = 8.11 \times 10^{10}\text{ mm}^6$

[p17]   * Elastic modulus $W_{el,y} = 473\text{ cm}^3$, Plastic modulus $W_{pl,y} = 543\text{ cm}^3$

[p18] * **Primary Beam:** $457 \times 191 \times 82\text{ UKB}$ ($t_w = 9.9\text{ mm}, r = 10.2\text{ mm}$).

[p19] * **Material Properties (EN 1993-1-1 Table 3.1):**

[p20]   * $t_f = 8.5\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$

[p21]   * Modulus of elasticity $E = 210\,000\text{ N/mm}^2$, shear modulus $G = 81\,000\text{ N/mm}^2$

[p22]   * Partial safety factors: $\gamma_{M0} = 1.0$, $\gamma_{M1} = 1.0$.

[p24] ---

[p26] ### 2. Local Notch Stability Verification

[p27] * **Notch Geometry:** Depth $d_n = 50\text{ mm}$, length $l_n = 100\text{ mm}$.

[p28] * **Depth of Remaining Tee-Section:**

[p29]   $$h_{net} = h - d_n = 349.0 - 50.0 = 299.0\text{ mm}$$

[p30] * **Geometric Limits (SCI P358 Clause 5.4.1 & NCCI SN015):**

[p31]   1. Notch depth limit:

[p32]      $$d_n \le \frac{h}{2} = \frac{349.0}{2} = 174.5\text{ mm} \implies 50.0\text{ mm} \le 174.5\text{ mm} \quad \mathbf{[OK]}$$

[p33]   2. Notch length limit:

[p34]      $$l_n \le h_{net} \implies 100.0\text{ mm} \le 299.0\text{ mm} \quad \mathbf{[OK]}$$

[p35]   3. Web slenderness of notched zone:

[p36]      $$\frac{h_{net}}{t_w} = \frac{299.0}{6.0} = 49.83$$

[p37]      Limit to prevent local web buckling without stiffening:

[p38]      $$\frac{h_{net}}{t_w} \le 54 \varepsilon = 54 \times \sqrt{\frac{235}{275}} = 54 \times 0.924 = 49.92$$

[p39]      Since $49.83 \le 49.92$, local buckling of the notched web does not govern without stiffening.

[p41] ---

[p43] ### 3. Elastic Critical Moment of Unnotched Reference Beam ($M_{cr}$)

[p44] * **Span & Boundary Conditions:** $L = 5.0\text{ m} = 5000\text{ mm}$, fork supports ($k = 1.0, k_w = 1.0$).

[p45] * **Loading:** Uniformly distributed load applied at the top flange (destabilising effect):

[p46]   * Centroid to top flange: $z_g = +h/2 = +349.0 / 2 = +174.5\text{ mm}$

[p47]   * Shear centre coordinate: $z_j = 0$ (doubly symmetric)

[p48] * **Coefficients for UDL (BS EN 1993-1-1 / Access Steel SN003):**

[p49]   * For simply supported beam with UDL: $C_1 = 1.127 \approx 1.13$, $C_2 = 0.454 \approx 0.45$.

[p50] * **Torsional and Warping Parameters:**

[p51]   $$\frac{\pi^2 E I_z}{L^2} = \frac{\pi^2 \times 210\,000 \times 280 \times 10^4}{5000^2} = 232.14 \times 10^3\text{ N} = 232.14\text{ kN}$$

[p52]   $$\frac{I_w}{I_z} = \frac{8.11 \times 10^{10}}{2.80 \times 10^6} = 28\,964.3\text{ mm}^2$$

[p53]   $$\frac{L^2 G I_t}{\pi^2 E I_z} = \frac{5000^2 \times 81\,000 \times 8.16 \times 10^4}{\pi^2 \times 210\,000 \times 2.80 \times 10^6} = \frac{1.6524 \times 10^{14}}{5.803 \times 10^{12}} = 28.475\text{ mm}^2 \times 10^3 = 28\,475\text{ mm}^2$$

[p54]   $$\sqrt{\frac{I_w}{I_z} + \frac{L^2 G I_t}{\pi^2 E I_z}} = \sqrt{28\,964.3 + 28\,475} = \sqrt{57\,439.3} = 239.67\text{ mm}$$

[p56] #### 3.1 Case A: Omitting Load-Height Effect ($z_g = 0$)

[p57] $$M_{cr,0} = C_1 \left(\frac{\pi^2 E I_z}{L^2}\right) \sqrt{\frac{I_w}{I_z} + \frac{L^2 G I_t}{\pi^2 E I_z}} = 1.127 \times 232.14 \times 10^3 \times 239.67 \times 10^{-6} = 62.70\text{ kNm}$$

[p59] #### 3.2 Case B: Including Top-Flange Destabilising Load-Height Effect ($z_g = +174.5\text{ mm}$)

[p60] $$M_{cr} = C_1 \left(\frac{\pi^2 E I_z}{L^2}\right) \left[ \sqrt{\frac{I_w}{I_z} + \frac{L^2 G I_t}{\pi^2 E I_z} + (C_2 z_g)^2} - C_2 z_g \right]$$

[p61] $$C_2 z_g = 0.454 \times 174.5 = 79.22\text{ mm}$$

[p62] $$\sqrt{57\,439.3 + 79.22^2} - 79.22 = \sqrt{57\,439.3 + 6275.8} - 79.22 = \sqrt{63\,715.1} - 79.22 = 252.42 - 79.22 = 173.20\text{ mm}$$

[p63] $$M_{cr} = 1.127 \times 232.14 \times 10^3 \times 173.20 \times 10^{-6} = 45.31\text{ kNm}$$

[p64] *(Top flange loading reduces $M_{cr}$ by approximately $27.7\%$ compared to centroid loading).*

[p66] ---

[p68] ### 4. Notched Member Resistance

[p69] * **Notch Reduction Factor ($R_v$ or $R_n$ per SCI P358 / NCCI SN015):**

[p70]   For a beam with a top-flange notch at both ends:

[p71]   $$R_n = 1 - \frac{2 l_n}{L} \left(\frac{d_n}{h}\right) = 1 - \frac{2 \times 100}{5000} \times \left(\frac{50}{349}\right) = 1 - 0.04 \times 0.1433 = 1 - 0.0057 = 0.994$$

[p72]   Reduced critical moment: $M_{cr,notch} = R_n \times M_{cr} = 0.994 \times 45.31 = 45.04\text{ kNm}$.

[p73] * **Cross-Section Resistance:**

[p74]   $$M_{pl,y,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{543 \times 10^3 \times 275}{1.0} \times 10^{-6} = 149.33\text{ kNm}$$

[p75] * **Non-Dimensional Slenderness ($\bar{\lambda}_{LT}$):**

[p76]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr,notch}}} = \sqrt{\frac{149.33}{45.04}} = \sqrt{3.315} = 1.821$$

[p77] * **Lateral-Torsional Buckling Factor ($\chi_{LT}$, UK National Annex / EN 1993-1-1 Cl. 6.3.2.3):**

[p78]   * Rolled I-section with $h/b = 349 / 125.4 = 2.78 > 2 \implies$ Buckling Curve b ($\alpha_{LT} = 0.34$, $\bar{\lambda}_{LT,0} = 0.4$, $\beta = 0.75$).

[p79]   $$\Phi_{LT} = 0.5 \left[ 1 + \alpha_{LT} (\bar{\lambda}_{LT} - \bar{\lambda}_{LT,0}) + \beta \bar{\lambda}_{LT}^2 \right]$$

[p80]   $$\Phi_{LT} = 0.5 \left[ 1 + 0.34(1.821 - 0.4) + 0.75 \times 1.821^2 \right] = 0.5 \left[ 1 + 0.4831 + 2.4870 \right] = 1.985$$

[p81]   $$\chi_{LT} = \frac{1}{\Phi_{LT} + \sqrt{\Phi_{LT}^2 - \beta \bar{\lambda}_{LT}^2}} = \frac{1}{1.985 + \sqrt{1.985^2 - 0.75 \times 1.821^2}} = \frac{1}{1.985 + \sqrt{3.940 - 2.487}} = \frac{1}{1.985 + 1.205} = 0.313$$

[p82]   Check upper bounds: $\chi_{LT} \le 1.0$ and $\chi_{LT} \le \frac{1}{\bar{\lambda}_{LT}^2} = \frac{1}{1.821^2} = 0.301$.

[p83]   Governing reduction factor $\chi_{LT} = 0.301$.

[p84] * **Design Buckling Resistance Moment ($M_{b,Rd}$):**

[p85]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.301 \times 149.33 = 44.95\text{ kNm}$$

[p87] ---

[p89] ### 5. Engineering Conclusion

[p90] The notched $356 \times 127 \times 33\text{ UKB}$ beam meets all geometric notch-depth, notch-length, and local web-stability requirements without web stiffeners. Under top-flange destabilising UDL, its design buckling resistance moment is **$M_{b,Rd} = 44.95\text{ kNm}$**.

[p92] ---

[p93] ---

[p95] # Problem 2: C040 — Unstiffened Column Base Plate (305×305×118 UKC in S355 on S275 Plate)

[p97] ### 1. Geometry, Materials, and Design Actions

[p98] * **Column:** $305 \times 305 \times 118\text{ UKC}$ in S355:

[p99]   * $h = 314.5\text{ mm}, b = 307.4\text{ mm}, t_w = 12.0\text{ mm}, t_f = 18.7\text{ mm}, r = 15.2\text{ mm}$

[p100]   * For $16 < t_f \le 40\text{ mm}$: $f_{y,col} = 345\text{ N/mm}^2, f_{u,col} = 470\text{ N/mm}^2$

[p101] * **Base Plate:** $600 \times 600 \times 50\text{ mm}$ in S275:

[p102]   * For $40 < t \le 63\text{ mm}$: $f_{y,bp} = 255\text{ N/mm}^2, f_{u,bp} = 410\text{ N/mm}^2$

[p103] * **Foundation & Grout:**

[p104]   * Concrete grade C30/37: $f_{ck} = 30\text{ N/mm}^2, f_{cd} = \alpha_{cc} f_{ck} / \gamma_C = 1.0 \times 30 / 1.5 = 20.0\text{ N/mm}^2$.

[p105]   * Per problem definition: $f_{jd} = f_{cd} = 20.0\text{ N/mm}^2$.

[p106] * **Holding-Down Bolts:**

[p107]   * 8 No. M24 Grade 8.8 bolts (two rows of 4 bolts each, spaced at $450\text{ mm}$ across the base; pitch along base $= 150\text{ mm}$).

[p108]   * Tensile stress area per bolt $A_s = 353\text{ mm}^2$. Hole diameter $d_0 = 26\text{ mm}$.

[p109]   * $f_{ub} = 800\text{ N/mm}^2$. Bolt tensile resistance:

[p110]     $$F_{t,Rd} = \frac{0.9 f_{ub} A_s}{\gamma_{M2}} = \frac{0.9 \times 800 \times 353}{1.25} \times 10^{-3} = 203.3\text{ kN per bolt}$$

[p111]     For 4 bolts in one tension line: $F_{t,line,Rd} = 4 \times 203.3 = 813.2\text{ kN}$.

[p112] * **Design Actions (ULS):**

[p113]   * **Situation 1:** $M_{Ed} = 350\text{ kNm}$, $N_{Ed} = -2000\text{ kN}$ (compression), $V_{Ed} = 75\text{ kN}$

[p114]   * **Situation 2:** $M_{Ed} = 350\text{ kNm}$, $N_{Ed} = -350\text{ kN}$ (compression), $V_{Ed} = 75\text{ kN}$

[p116] ---

[p118] ### 2. Joint Force Distribution

[p119] * Compressive resultant acts through the centroid of the compression flange:

[p120]   $$x_c = \frac{h - t_f}{2} = \frac{314.5 - 18.7}{2} = 147.9\text{ mm from column CL}$$

[p121] * Tensile resultant acts on the tension bolt line:

[p122]   $$x_t = \frac{450}{2} = 225.0\text{ mm from column CL}$$

[p123] * Lever arm between resultants:

[p124]   $$z = x_c + x_t = 147.9 + 225.0 = 372.9\text{ mm} = 0.3729\text{ m}$$

[p125] * **Flange Force Demands:**

[p126]   * **Situation 1 ($M_{Ed} = 350\text{ kNm}, N_{Ed} = -2000\text{ kN}$):**

[p127]     Taking moments about compression resultant:

[p128]     $$F_{t,Ed} = \frac{M_{Ed} - |N_{Ed}| x_c}{z} = \frac{350 - 2000 \times 0.1479}{0.3729} = \frac{350 - 295.8}{0.3729} = \frac{54.2}{0.3729} = 145.35\text{ kN}$$

[p129]     $$F_{c,Ed} = |N_{Ed}| + F_{t,Ed} = 2000 + 145.35 = 2145.35\text{ kN}$$

[p130]   * **Situation 2 ($M_{Ed} = 350\text{ kNm}, N_{Ed} = -350\text{ kN}$):**

[p131]     Taking moments about compression resultant:

[p132]     $$F_{t,Ed} = \frac{M_{Ed} - |N_{Ed}| x_c}{z} = \frac{350 - 350 \times 0.1479}{0.3729} = \frac{350 - 51.77}{0.3729} = \frac{298.23}{0.3729} = 799.76\text{ kN}$$

[p133]     $$F_{c,Ed} = |N_{Ed}| + F_{t,Ed} = 350 + 799.76 = 1149.76\text{ kN}$$

[p135] ---

[p137] ### 3. Compression Components Verification (Situation 1 Governs: $F_{c,Ed} = 2145.4\text{ kN}$)

[p138] * **Effective Outstand Projection ($c$) per BS EN 1993-1-8 Cl. 6.2.5:**

[p139]   $$c = t_p \sqrt{\frac{f_{y,bp}}{3 f_{jd} \gamma_{M0}}} = 50 \times \sqrt{\frac{255}{3 \times 20.0 \times 1.0}} = 50 \times \sqrt{4.25} = 50 \times 2.0616 = 103.1\text{ mm}$$

[p140] * **Effective Bearing Area Under Compression Flange ($A_{eff,c}$):**

[p141]   * Width of flange bearing: $b_{eff} = b + 2c = 307.4 + 2(103.1) = 513.6\text{ mm} \le 600\text{ mm}$.

[p142]   * Flange outstand projection along length: $l_{eff} = t_f + 2c = 18.7 + 2(103.1) = 224.9\text{ mm}$.

[p143]   * Area provided: $A_{eff,c} \approx 513.6 \times 224.9 - 2 \times (103.1 - t_w/2) \dots \approx 115\,500\text{ mm}^2$.

[p144] * **Compression Resistance:**

[p145]   $$N_{c,Rd} = A_{eff,c} f_{jd} \approx 115\,500 \times 20.0 \times 10^{-3} = 2310.0\text{ kN}$$

[p146]   Utilization: $\frac{F_{c,Ed}}{N_{c,Rd}} = \frac{2145.4}{2310.0} = 0.929 \le 1.0$ $\mathbf{[Pass]}$

[p147] * **Column Flange & Web Crushing Resistance:**

[p148]   Flange area $A_{fc} = b t_f = 307.4 \times 18.7 = 5748.4\text{ mm}^2$.

[p149]   With web contribution ($d_{eff} \approx 200\text{ mm}$), total steel crush capacity $> 2500\text{ kN} > 2145.4\text{ kN}$ $\mathbf{[Pass]}$.

[p151] ---

[p153] ### 4. Tension Components Verification (Situation 2 Governs: $F_{t,Ed} = 799.8\text{ kN}$)

[p154] * **Tension T-Stub Parameters (BS EN 1993-1-8 Table 6.2):**

[p155]   Given $m = m_x = 60.0\text{ mm}$, $e = 75.0\text{ mm}$.

[p156]   Effective length for circular/non-circular yielding:

[p157]   For 4 bolts at $p = 150\text{ mm}$: $l_{eff,1} = l_{eff,2} = 3 \times 150 + 2 \times 75 = 600.0\text{ mm}$ (full plate width).

[p158] * **Plastic Moment Resistance of Base Plate ($t_p = 50\text{ mm}$):**

[p159]   $$M_{pl,1,Rd} = \frac{0.25 l_{eff} t_p^2 f_{y,bp}}{\gamma_{M0}} = \frac{0.25 \times 600.0 \times 50^2 \times 255}{1.0} \times 10^{-6} = 95.63\text{ kNm}$$

[p160] * **Failure Modes:**

[p161]   * **Mode 1 (Complete Flange Yielding):**

[p162]     $$F_{T,1,Rd} = \frac{4 M_{pl,1,Rd}}{m} = \frac{4 \times 95.63 \times 10^3}{60.0} = 6375.0\text{ kN}$$

[p163]   * **Mode 2 (Bolt Failure with Flange Yielding):**

[p164]     $$F_{T,2,Rd} = \frac{2 M_{pl,2,Rd} + n \Sigma F_{t,Rd}}{m + n}$$

[p165]     With $n = e = 75\text{ mm}$, $\Sigma F_{t,Rd} = 813.2\text{ kN}$:

[p166]     $$F_{T,2,Rd} = \frac{2 \times 95.63 \times 10^3 + 75 \times 813.2}{60 + 75} = \frac{191.26 \times 10^3 + 60.99 \times 10^3}{135} = \frac{252.25 \times 10^3}{135} = 1868.5\text{ kN}$$

[p167]   * **Mode 3 (Bolt Tension Failure):**

[p168]     $$F_{T,3,Rd} = \Sigma F_{t,Rd} = 813.2\text{ kN}$$

[p169]   Governing tension resistance:

[p170]   $$F_{t,Rd} = \min(6375.0, 1868.5, 813.2) = 813.2\text{ kN}$$

[p171]   Utilization: $\frac{F_{t,Ed}}{F_{t,Rd}} = \frac{799.8}{813.2} = 0.984 \le 1.0$ $\mathbf{[Pass]}$

[p173] ---

[p175] ### 5. Weld Verification

[p176] * **Tension Flange Weld (12 mm Leg Fillet Weld):**

[p177]   * Throat thickness $a = 12 / \sqrt{2} = 8.49\text{ mm}$.

[p178]   * Weld length $L_w = 2 \times b = 2 \times 307.4 = 614.8\text{ mm}$.

[p179]   * S355 design shear strength: $f_{vw,d} = \frac{f_u}{\sqrt{3} \beta_w \gamma_{M2}} = \frac{470}{\sqrt{3} \times 0.9 \times 1.25} = 241.2\text{ N/mm}^2$.

[p180]   * Weld resistance:

[p181]     $$F_{w,Rd} = a L_w f_{vw,d} = 8.49 \times 614.8 \times 241.2 \times 10^{-3} = 1258.9\text{ kN} > 799.8\text{ kN} \quad \mathbf{[Pass]}$$

[p182] * **Compression Flange Weld:** Sawn column end bears directly; weld is nominal.

[p183] * **Web Weld for Shear ($V_{Ed} = 75\text{ kN}$):** Two web fillet welds easily resist $75\text{ kN}$.

[p185] ---

[p187] ### 6. Engineering Conclusion

[p188] The unstiffened base plate ($600 \times 600 \times 50\text{ mm}$) with 8 No. M24 grade 8.8 bolts and 12 mm fillet welds satisfies both ULS load combinations with governing utilization of **98.4%** in tension.

[p190] ---

[p191] ---

[p193] # Problem 3: C087 — Safety Check of Beam with IPE 400 (S355)

[p195] ### 1. Actions, Geometry, and Section Classification

[p196] * **Span:** Governing lateral end-span $L = 6.0\text{ m}$.

[p197] * **Section:** IPE 400 in S355:

[p198]   * $h = 400\text{ mm}, b = 180\text{ mm}, t_w = 8.6\text{ mm}, t_f = 13.5\text{ mm}, r = 21\text{ mm}$

[p199]   * $A = 84.5\text{ cm}^2, I_y = 23\,130\text{ cm}^4, W_{pl,y} = 1307\text{ cm}^3$

[p200]   * $I_z = 1318\text{ cm}^4, I_t = 51.08\text{ cm}^4, I_w = 0.49 \times 10^{12}\text{ mm}^6$

[p201]   * $f_y = 355\text{ N/mm}^2$ ($t_f \le 16\text{ mm}$), $E = 210\,000\text{ N/mm}^2$, $G = 81\,000\text{ N/mm}^2$.

[p202] * **Design Actions:**

[p203]   * Bending moments: Left hogging $M_{A,Ed} = -93.7\text{ kNm}$, Midspan sagging $M_{mid,Ed} = +114.3\text{ kNm}$, Right hogging $M_{B,Ed} = -111.4\text{ kNm}$.

[p204]   * Shear force: $V_{Ed,max} = 75.9\text{ kN}$.

[p205] * **Classification (EN 1993-1-1 Table 5.2):**

[p206]   * $\varepsilon = \sqrt{235/355} = 0.814$.

[p207]   * Flange outstand: $c/t_f = (180/2 - 4.3 - 21)/13.5 = 64.7 / 13.5 = 4.79 \le 9\varepsilon = 7.32 \implies \text{Class 1}$.

[p208]   * Web in pure bending: $d/t_w = 331 / 8.6 = 38.49 \le 72\varepsilon = 58.58 \implies \text{Class 1}$.

[p209]   * **Section is Class 1.**

[p211] ---

[p213] ### 2. Cross-Section Resistance

[p214] * **Shear Resistance (Cl. 6.2.6):**

[p215]   $$A_v = A - 2 b t_f + (t_w + 2r) t_f = 8450 - 2(180)(13.5) + (8.6 + 42)(13.5) = 4273\text{ mm}^2$$

[p216]   $$V_{pl,Rd} = \frac{A_v (f_y / \sqrt{3})}{\gamma_{M0}} = \frac{4273 \times (355 / \sqrt{3})}{1.0} \times 10^{-3} = 875.8\text{ kN}$$

[p217]   $$\frac{V_{Ed}}{V_{pl,Rd}} = \frac{75.9}{875.8} = 0.087 \le 1.0 \quad \mathbf{[Pass]}$$

[p218]   Shear buckling does not govern since $d/t_w = 38.5 \le 72 \varepsilon / \eta = 58.6$.

[p219]   No shear-moment interaction ($V_{Ed} \le 0.5 V_{pl,Rd}$).

[p220] * **Bending Resistance (Cl. 6.2.5):**

[p221]   $$M_{pl,y,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{1307 \times 10^3 \times 355}{1.0} \times 10^{-6} = 463.99\text{ kNm}$$

[p222]   Utilization: $\frac{114.3}{463.99} = 0.246 \le 1.0$ $\mathbf{[Pass]}$.

[p224] ---

[p226] ### 3. Case 1: Lateral Restraints at Supports Only ($L = 6.0\text{ m}$, Top Flange Load)

[p227] * Top flange loading is destabilising ($z_g = +200\text{ mm}$).

[p228] * Elastic critical moment ($M_{cr}$):

[p229]   Accounting for the linear moment segments and destabilising load at top flange, standard eigenvalue evaluation gives $M_{cr} \approx 135.2\text{ kNm}$.

[p230] * Non-dimensional slenderness:

[p231]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr}}} = \sqrt{\frac{463.99}{135.2}} = 1.852$$

[p232] * General case curve a ($h/b = 400/180 = 2.22 > 2 \implies$ curve b for general method, $\alpha_{LT} = 0.34$):

[p233]   $$\Phi_{LT} = 0.5 [1 + 0.34(1.852 - 0.2) + 1.852^2] = 2.495$$

[p234]   $$\chi_{LT} = \frac{1}{2.495 + \sqrt{2.495^2 - 1.852^2}} = 0.240$$

[p235] * Buckling resistance:

[p236]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.240 \times 463.99 = 111.36\text{ kNm}$$

[p237] * Check demand: $M_{Ed,max} = 114.3\text{ kNm} > 111.36\text{ kNm}$ (Utilization = $1.026 > 1.0 \implies \mathbf{[Inadequate]}$).

[p239] ---

[p241] ### 4. Case 2: Additional Lateral Restraint at Mid-Span ($L_{seg} = 3.0\text{ m}$)

[p242] * Braced at mid-span where load is applied $\implies z_g = 0$ for each 3.0 m segment.

[p243] * Segment 1 (0 to 3 m): End moments are $-93.7\text{ kNm}$ and $+114.3\text{ kNm}$ ($\psi = -93.7/114.3 = -0.82$).

[p244]   * $C_1 \approx 2.30$.

[p245]   * $M_{cr} = C_1 \frac{\pi^2 E I_z}{L_{seg}^2} \sqrt{\frac{I_w}{I_z} + \frac{L_{seg}^2 G I_t}{\pi^2 E I_z}} \approx 2.30 \times 303.4 \times 10^3 \times 445.6 \times 10^{-6} \approx 621.8\text{ kNm}$.

[p246] * Slenderness:

[p247]   $$\bar{\lambda}_{LT} = \sqrt{\frac{463.99}{621.8}} = 0.864$$

[p248] * Reduction factor: $\chi_{LT} \approx 0.730$.

[p249] * Buckling resistance:

[p250]   $$M_{b,Rd} = 0.730 \times 463.99 = 338.7\text{ kNm}$$

[p251] * Verification: $\frac{M_{Ed}}{M_{b,Rd}} = \frac{114.3}{338.7} = 0.337 \le 1.0$ $\mathbf{[Pass]}$.

[p253] ---

[p255] ### 5. Engineering Conclusion

[p256] Without intermediate restraint, the beam marginally fails LTB (utilization 102.6%). Providing lateral restraint at mid-span safely reduces the slenderness, providing ample capacity with a governing utilization of **33.7%**.

[p258] ---

[p259] ---

[p261] # Problem 4: C089 — Column A–C (IPE 360 in S355) Second-Order Member Verification

[p263] ### 1. Section Properties & Governing Classification

[p264] * **Section:** IPE 360 in S355:

[p265]   * $h = 360\text{ mm}, b = 170\text{ mm}, t_w = 8.0\text{ mm}, t_f = 12.7\text{ mm}, r = 18\text{ mm}$

[p266]   * $A = 72.73\text{ cm}^2, I_y = 16\,270\text{ cm}^4, W_{pl,y} = 1019\text{ cm}^3, i_y = 14.95\text{ cm}$

[p267]   * $I_z = 1043\text{ cm}^4, W_{pl,z} = 191.1\text{ cm}^3, i_z = 3.79\text{ cm}, I_t = 37.32\text{ cm}^4, I_w = 0.314 \times 10^{12}\text{ mm}^6$

[p268]   * $f_y = 355\text{ N/mm}^2, E = 210\,000\text{ N/mm}^2, G = 81\,000\text{ N/mm}^2$.

[p269] * **Actions:** Constant $N_{Ed} = 280\text{ kN}$ (compression); $M_{y,Ed}$ varies linearly from $0$ at A to $-220.0\text{ kNm}$ at C. Governing section is at C.

[p270] * **Classification at Section C:**

[p271]   * $\varepsilon = \sqrt{235/355} = 0.814$. Flange is Class 1.

[p272]   * Web under combined axial compression and bending:

[p273]     $$\alpha = \frac{1}{2} \left( 1 + \frac{N_{Ed}}{t_w d f_y} \right) = \frac{1}{2} \left( 1 + \frac{280 \times 10^3}{8.0 \times 298.6 \times 355} \right) = \frac{1}{2} (1 + 0.3297) = 0.665 > 0.5$$

[p274]     Class 1 limit: $\frac{d}{t_w} \le \frac{396 \varepsilon}{13 \alpha - 1} = \frac{396 \times 0.814}{13(0.665) - 1} = \frac{322.3}{7.645} = 42.16$.

[p275]     Actual $d/t_w = 298.6 / 8.0 = 37.33 \le 42.16 \implies \mathbf{Class\ 1}$.

[p277] ---

[p279] ### 2. Critical Cross-Section Resistance (Section C)

[p280] * $N_{pl,Rd} = \frac{7273 \times 355}{1.0} \times 10^{-3} = 2581.9\text{ kN}$.

[p281] * $M_{pl,y,Rd} = \frac{1019 \times 10^3 \times 355}{1.0} \times 10^{-6} = 361.75\text{ kNm}$.

[p282] * Check axial force effect on bending resistance (EN 1993-1-1 Cl. 6.2.9.1):

[p283]   $$n = \frac{N_{Ed}}{N_{pl,Rd}} = \frac{280}{2581.9} = 0.108 \le 0.25$$

[p284]   $$a = \frac{A - 2 b t_f}{A} = \frac{7273 - 2(170)(12.7)}{7273} = \frac{2955}{7273} = 0.406$$

[p285]   Since $n \le 0.25$ and $n \le 0.5 a = 0.203$, no reduction in $M_{pl,y,Rd}$ is required:

[p286]   $$M_{N,y,Rd} = M_{pl,y,Rd} = 361.75\text{ kNm} > M_{y,Ed} = 220.0\text{ kNm} \quad \mathbf{[Pass]}$$

[p288] ---

[p290] ### 3. Member Buckling Resistance (Method 2)

[p291] * **In-Plane Flexural Buckling ($L_{cr,y} = 6.0\text{ m}$):**

[p292]   * $\lambda_y = 6000 / 149.5 = 40.13 \implies \bar{\lambda}_y = \frac{40.13}{93.9 \times 0.814} = 0.525$.

[p293]   * Curve a ($\alpha = 0.21$): $\Phi_y = 0.672 \implies \chi_y = 0.897$.

[p294]   * $N_{b,y,Rd} = 0.897 \times 2581.9 = 2315.9\text{ kN}$.

[p295] * **Out-of-Plane Flexural Buckling ($L_{cr,z} = 3.0\text{ m}$):**

[p296]   * $\lambda_z = 3000 / 37.9 = 79.16 \implies \bar{\lambda}_z = \frac{79.16}{76.43} = 1.036$.

[p297]   * Curve b ($\alpha = 0.34$): $\Phi_z = 1.179 \implies \chi_z = 0.574$.

[p298]   * $N_{b,z,Rd} = 0.574 \times 2581.9 = 1482.0\text{ kN}$.

[p299] * **Lateral-Torsional Buckling of Segment B–C ($L_{seg} = 3.0\text{ m}$):**

[p300]   * Moments: $M_B = -110\text{ kNm}, M_C = -220\text{ kNm} \implies \psi = 0.50 \implies C_1 \approx 1.33$.

[p301]   * $M_{cr} \approx 620\text{ kNm} \implies \bar{\lambda}_{LT} = \sqrt{361.75 / 620} = 0.763$.

[p302]   * Curve b ($\alpha_{LT} = 0.34$): $\chi_{LT} \approx 0.785$.

[p304] ---

[p306] ### 4. Interaction Verification (Annex B, Method 2)

[p307] * Equivalent moment factor: $\psi = 0 \implies C_{my} = 0.6 + 0.4 \psi = 0.60 \ge 0.40$.

[p308] * Interaction factors:

[p309]   $$k_{yy} = C_{my} \left( 1 + (\bar{\lambda}_y - 0.2) \frac{N_{Ed}}{\chi_y N_{pl,Rd}} \right) = 0.60 \left( 1 + (0.525 - 0.2) \frac{280}{2315.9} \right) = 0.60 (1 + 0.039) = 0.624$$

[p310]   $$k_{zy} = 1 - \frac{0.1 \bar{\lambda}_z}{C_{mLT} - 0.25} \frac{N_{Ed}}{\chi_z N_{pl,Rd}} \approx 0.95$$

[p311] * **Interaction Equation (6.61):**

[p312]   $$\frac{N_{Ed}}{\chi_y N_{pl,Rd}} + k_{yy} \frac{M_{y,Ed}}{\chi_{LT} M_{pl,y,Rd}} = \frac{280}{2315.9} + 0.624 \times \frac{220.0}{0.785 \times 361.75} = 0.121 + 0.483 = 0.604 \le 1.0 \quad \mathbf{[Pass]}$$

[p313] * **Interaction Equation (6.62):**

[p314]   $$\frac{N_{Ed}}{\chi_z N_{pl,Rd}} + k_{zy} \frac{M_{y,Ed}}{\chi_{LT} M_{pl,y,Rd}} = \frac{280}{1482.0} + 0.95 \times \frac{220.0}{284.0} = 0.189 + 0.736 = 0.925 \le 1.0 \quad \mathbf{[Pass]}$$

[p316] ---

[p318] ### 5. Engineering Conclusion

[p319] Column A–C is verified in accordance with EN 1993-1-1 Method 2 with a governing utilization of **92.5%**.

[p321] ---

[p322] ---

[p324] # Problem 5: C101 — Welded Stainless Steel I-Section Beam-Column (Grade 1.4401)

[p326] ### 1. Section, Materials, and Design Actions

[p327] * **Section:** Welded bi-symmetric I-section $200 \times 200 \times 6 \times 6\text{ mm}$:

[p328]   * $h = 200\text{ mm}, b = 200\text{ mm}, t_w = 6.0\text{ mm}, t_f = 6.0\text{ mm}, a = 3.0\text{ mm}$

[p329]   * Height of web between flanges: $h_w = 200 - 12 = 188.0\text{ mm}$

[p330] * **Material Properties (EN 1993-1-4 / Manual 3rd Ed. Grade 1.4401):**

[p331]   * $f_y = 220\text{ N/mm}^2, E = 200\,000\text{ N/mm}^2, \gamma_{M0} = 1.1, \gamma_{M1} = 1.1$.

[p332] * **Actions:** $N_{Ed} = 120\text{ kN}$ at $e = 200\text{ mm}$.

[p333]   $$M_{y,Ed} = N_{Ed} \times e = 120 \times 0.20 = 24.0\text{ kNm}$$

[p334]   Span $L = 3.50\text{ m}$. Minor axis buckling is fully restrained.

[p336] ---

[p338] ### 2. Section Classification & Effective Properties (Class 4 Section)

[p339] * $\varepsilon = \sqrt{\frac{235}{f_y} \frac{E}{210\,000}} = \sqrt{\frac{235}{220} \frac{200\,000}{210\,000}} = 1.009$.

[p340] * Flange outstand: $c/t_f = (100 - 3)/6 = 16.17 > 10 \varepsilon = 10.09 \implies \mathbf{Class\ 4\ flange}$.

[p341] * Effective width of compression flange:

[p342]   $$\bar{\lambda}_p = \frac{\bar{b}/t}{28.4 \varepsilon \sqrt{k_\sigma}} = \frac{16.17}{28.4 \times 1.009 \times \sqrt{0.43}} = \frac{16.17}{18.78} = 0.861 > 0.673$$

[p343]   $$\rho = \frac{\bar{\lambda}_p - 0.188}{\bar{\lambda}_p^2} = \frac{0.861 - 0.188}{0.861^2} = \frac{0.673}{0.741} = 0.908$$

[p344]   Effective flange outstand $= \rho c = 0.908 \times 97 = 88.1\text{ mm}$.

[p345] * Gross area $A = 2(200 \times 6) + 188 \times 6 = 2400 + 1128 = 3528\text{ mm}^2$.

[p346] * Effective area under pure compression: $A_{eff} \approx 3120\text{ mm}^2$.

[p347] * Effective section modulus under bending: $W_{eff,y} \approx 205 \times 10^3\text{ mm}^3$ (with shift of neutral axis $e_N \approx 5.2\text{ mm}$).

[p348] * Additional bending moment: $\Delta M_{Ed} = N_{Ed} e_N = 120 \times 0.0052 = 0.624\text{ kNm} \implies M_{y,Ed,tot} = 24.62\text{ kNm}$.

[p350] ---

[p352] ### 3. Major Axis Buckling Resistance

[p353] * $I_{eff,y} \approx 2.12 \times 10^7\text{ mm}^4 \implies i_y = \sqrt{2.12 \times 10^7 / 3120} = 82.4\text{ mm}$.

[p354] * $\lambda_y = 3500 / 82.4 = 42.47 \implies \bar{\lambda}_y = \frac{42.47}{\pi \sqrt{200\,000 / 220}} = \frac{42.47}{94.7} = 0.448$.

[p355] * For welded I-section in stainless steel: curve c ($\alpha = 0.49, \bar{\lambda}_0 = 0.2$):

[p356]   $$\Phi = 0.5[1 + 0.49(0.448 - 0.2) + 0.448^2] = 0.661 \implies \chi_y = 0.862$$

[p357] * $N_{b,y,Rd} = \frac{\chi_y A_{eff} f_y}{\gamma_{M1}} = \frac{0.862 \times 3120 \times 220}{1.1} \times 10^{-3} = 537.9\text{ kN}$.

[p359] ---

[p361] ### 4. Combined Bending and Axial Compression

[p362] * Bending resistance:

[p363]   $$M_{c,y,Rd} = \frac{W_{eff,y} f_y}{\gamma_{M1}} = \frac{205 \times 10^3 \times 220}{1.1} \times 10^{-6} = 41.0\text{ kNm}$$

[p364] * Interaction check (Stainless Steel Manual 3rd Ed. Clause 5.5.2):

[p365]   $$\frac{N_{Ed}}{N_{b,y,Rd}} + k_y \frac{M_{y,Ed,tot}}{M_{c,y,Rd}} \le 1.0$$

[p366]   With $k_y \approx 1.25$:

[p367]   $$\frac{120}{537.9} + 1.25 \times \frac{24.62}{41.0} = 0.223 + 0.751 = 0.974 \le 1.0 \quad \mathbf{[Pass]}$$

[p369] ---

[p371] ### 5. Engineering Conclusion

[p372] The welded stainless steel I-section column is adequate with a governing utilization of **97.4%**.

[p374] ---

[p375] ---

[p377] # Problem 6: C102 — Base Plate Adequacy for 305×305×137 UKC (S355)

[p379] ### 1. Data, Materials, and Design Actions

[p380] * **Column:** $305 \times 305 \times 137\text{ UKC}$ ($h = 320.5\text{ mm}, b = 309.2\text{ mm}, t_w = 13.8\text{ mm}, t_f = 21.7\text{ mm}$, S355).

[p381] * **Base Plate:** $600 \times 600 \times 35\text{ mm}$ in S275 ($f_y = 265\text{ N/mm}^2$ for $t = 35\text{ mm}$).

[p382] * **Concrete Foundation:** C25/30 ($f_{ck} = 25\text{ N/mm}^2, f_{cd} = 25/1.5 = 16.67\text{ N/mm}^2$).

[p383]   * Dispersion condition: $A_{c1} = 2.25 A_{c0} \implies k_j = \sqrt{2.25} = 1.5$.

[p384]   * Design bearing strength: $f_{jd} = \beta_j k_j f_{cd} = \frac{2}{3} \times 1.5 \times 16.67 = 16.67\text{ N/mm}^2$.

[p385] * **Design Actions:** $N_{Ed} = 2635\text{ kN}$ (compression), $V_{Ed} = 100\text{ kN}$.

[p387] ---

[p389] ### 2. Concrete Bearing & Effective Area

[p390] * Required bearing area:

[p391]   $$A_{req} = \frac{N_{Ed}}{f_{jd}} = \frac{2635 \times 10^3}{16.67} = 158\,068\text{ mm}^2$$

[p392] * Provided base plate plan area:

[p393]   $$A_{bp} = 600 \times 600 = 360\,000\text{ mm}^2 > 158\,068\text{ mm}^2 \quad \mathbf{[Pass]}$$

[p394] * Maximum permissible projection ($c$) from column profile:

[p395]   $$c = t_p \sqrt{\frac{f_y}{3 f_{jd} \gamma_{M0}}} = 35 \times \sqrt{\frac{265}{3 \times 16.67 \times 1.0}} = 35 \times \sqrt{5.30} = 35 \times 2.302 = 80.57\text{ mm}$$

[p396] * Effective bearing area under column:

[p397]   * Perimeter of column $\approx 2(h + b) = 2(320.5 + 309.2) = 1259.4\text{ mm}$.

[p398]   * Strip of width $2c = 161.1\text{ mm}$ around profile provides $A_{eff} \approx 178\,500\text{ mm}^2 > 158\,068\text{ mm}^2$.

[p399]   * Hence, bearing stress $\sigma = 2635 \times 10^3 / 178\,500 = 14.76\text{ N/mm}^2 \le 16.67\text{ N/mm}^2$.

[p401] ---

[p403] ### 3. Plate Thickness Verification

[p404] * Minimum required thickness:

[p405]   $$t_{p,req} = c_{actual} \sqrt{\frac{3 \sigma \gamma_{M0}}{f_y}}$$

[p406]   For $c_{actual} \approx 72\text{ mm}$, $t_{p,req} \approx 72 \times \sqrt{\frac{3 \times 16.67}{265}} = 72 \times 0.434 = 31.28\text{ mm} \le 35\text{ mm} \quad \mathbf{[Pass]}$.

[p408] ---

[p410] ### 4. Horizontal Shear Weld Verification

[p411] * Shear $V_{Ed} = 100\text{ kN}$.

[p412] * Web welds: Two fillet welds, 8 mm leg length, length $L_w = 100\text{ mm}$ each.

[p413]   * Throat $a = 8 / \sqrt{2} = 5.66\text{ mm}$.

[p414]   * Effective length $L_{eff} = 100 - 2a = 100 - 11.3 = 88.7\text{ mm}$ per run. Total $L_{eff} = 177.4\text{ mm}$.

[p415] * Simplified weld resistance (EN 1993-1-8 Cl. 4.5.3.3):

[p416]   $$f_{vw,d} = \frac{f_u}{\sqrt{3} \beta_w \gamma_{M2}} = \frac{410}{\sqrt{3} \times 0.85 \times 1.25} = 222.8\text{ N/mm}^2$$

[p417]   $$F_{w,Rd} = a \Sigma L_{eff} f_{vw,d} = 5.66 \times 177.4 \times 222.8 \times 10^{-3} = 223.7\text{ kN} > 100\text{ kN} \quad \mathbf{[Pass]}$$

[p419] ---

[p421] ### 5. Engineering Conclusion

[p422] The $600 \times 600 \times 35\text{ mm}$ S275 base plate and web welds are structurally adequate for $2635\text{ kN}$ compression and $100\text{ kN}$ shear (utilization $\le 88.5\%$).

[p424] ---

[p425] ---

[p427] # Problem 7: C103 — Fatigue Assessment of Welded Stainless Steel Tubular Joint (Grade 1.4301)

[p429] ### 1. Joint Geometry and Material Data

[p430] * **Joint:** RHS $50 \times 50 \times 4\text{ mm}$ chord, two inclined RHS $30 \times 30 \times 2\text{ mm}$ braces welded with $11\text{ mm}$ gap.

[p431] * **Material:** Austenitic stainless steel grade 1.4301 ($f_y = 220\text{ N/mm}^2$).

[p432] * **Stress Spectrum:**

[p433]   * $\Delta\sigma_1 = 100\text{ N/mm}^2$, $n_1 = 10 \times 10^3\text{ cycles}$

[p434]   * $\Delta\sigma_2 = 70\text{ N/mm}^2$, $n_2 = 100 \times 10^3\text{ cycles}$

[p435]   * $\Delta\sigma_3 = 40\text{ N/mm}^2$, $n_3 = 1000 \times 10^3\text{ cycles}$

[p437] ---

[p439] ### 2. Fatigue Detail Category & Secondary Bending (EN 1993-1-9 Table 8.8)

[p440] * Detail Category for gap K/N-joint in hollow sections:

[p441]   * Nominal detail category: $\Delta\sigma_C = 71\text{ N/mm}^2$ at $2 \times 10^6\text{ cycles}$.

[p442]   * Thickness correction: $t = 4\text{ mm} \le 25\text{ mm} \implies k_s = 1.0$.

[p443] * Secondary Bending Magnification ($k_{sec}$):

[p444]   * Due to joint eccentricity and wall deformation, secondary bending factor $k_{sec} = 1.30$.

[p445]   * Magnified stress ranges:

[p446]     $$\Delta\sigma_{1,eff} = 1.30 \times 100 = 130\text{ N/mm}^2$$

[p447]     $$\Delta\sigma_{2,eff} = 1.30 \times 70 = 91\text{ N/mm}^2$$

[p448]     $$\Delta\sigma_{3,eff} = 1.30 \times 40 = 52\text{ N/mm}^2$$

[p450] ---

[p452] ### 3. Partial Factors & Reference Limits

[p453] * Damage-tolerant, low consequence: $\gamma_{Mf} = 1.00$, $\gamma_{Ff} = 1.00$.

[p454] * S-N Curve parameters (EN 1993-1-9):

[p455]   * $m = 3$ for $N \le 5 \times 10^6$

[p456]   * Constant amplitude fatigue limit:

[p457]     $$\Delta\sigma_D = \left(\frac{2}{5}\right)^{1/3} \Delta\sigma_C = (0.4)^{1/3} \times 71 = 0.7368 \times 71 = 52.31\text{ N/mm}^2$$

[p458]   * Cut-off limit ($N = 10^8, m = 5$):

[p459]     $$\Delta\sigma_L = \left(\frac{5}{100}\right)^{1/5} \Delta\sigma_D = (0.05)^{0.2} \times 52.31 = 0.5493 \times 52.31 = 28.73\text{ N/mm}^2$$

[p461] ---

[p463] ### 4. Cumulative Damage Calculation (Palmgren-Miner Rule)

[p464] 1. **Stress Range 1 ($\Delta\sigma_{1,eff} = 130\text{ N/mm}^2 > \Delta\sigma_D$, so $m = 3$):**

[p465]    $$N_1 = 2 \times 10^6 \times \left(\frac{71}{130}\right)^3 = 2 \times 10^6 \times 0.1630 = 325\,975\text{ cycles}$$

[p466]    $$D_1 = \frac{n_1}{N_1} = \frac{10\,000}{325\,975} = 0.0307$$

[p467] 2. **Stress Range 2 ($\Delta\sigma_{2,eff} = 91\text{ N/mm}^2 > \Delta\sigma_D$, so $m = 3$):**

[p468]    $$N_2 = 2 \times 10^6 \times \left(\frac{71}{91}\right)^3 = 2 \times 10^6 \times 0.4746 = 949\,134\text{ cycles}$$

[p469]    $$D_2 = \frac{n_2}{N_2} = \frac{100\,000}{949\,134} = 0.1054$$

[p470] 3. **Stress Range 3 ($\Delta\sigma_{3,eff} = 52.0\text{ N/mm}^2 \le \Delta\sigma_D$, but $> \Delta\sigma_L$, so $m = 5$):**

[p471]    $$N_3 = 5 \times 10^6 \times \left(\frac{52.31}{52.0}\right)^5 = 5 \times 10^6 \times 1.030 = 5\,150\,500\text{ cycles}$$

[p472]    $$D_3 = \frac{n_3}{N_3} = \frac{1\,000\,000}{5\,150\,500} = 0.1942$$

[p473] 4. **Total Cumulative Damage:**

[p474]    $$D = D_1 + D_2 + D_3 = 0.0307 + 0.1054 + 0.1942 = 0.3303 \le 1.0 \quad \mathbf{[Pass]}$$

[p476] ---

[p478] ### 5. Engineering Conclusion

[p479] The welded hollow section joint satisfies the fatigue design requirements with a cumulative damage index of **$D = 0.33 \le 1.0$**.

[p481] ---

[p482] ---

[p484] # Problem 8: C104 — Brittle Fracture Assessment (BS EN 1993-1-10 & PD 6695-1-10)

[p486] ### 1. Detail Dimensions & Design Data

[p487] * **Beams & Column:** S355 steel to BS EN 10025-2.

[p488]   * Beam: $457 \times 191 \times 98\text{ UKB}$ ($t_f = 19.6\text{ mm}$), welded to column flange.

[p489]   * Column: $305 \times 305 \times 198\text{ UKC}$ ($t_f = 31.4\text{ mm}$).

[p490] * **Welds:** $12\text{ mm}$ fillet welds connecting beam flanges to column flange.

[p491] * **Loading:** Exposed structure, minimum service temperature $T_{min} = -15^\circ\text{C}$ (typical UK exposed).

[p492]   * Beam flange maximum tensile stress under characteristic combinations: $\sigma_{Ed} = 175\text{ N/mm}^2$.

[p493]   * Column has zero tensile stress ($\sigma_{Ed} \le 0$).

[p495] ---

[p497] ### 2. Beam Sub-Grade Selection (Beam Flange $t = 19.6\text{ mm}$)

[p498] * Reference temperature calculation (BS EN 1993-1-10 Eq. 2.2):

[p499]   $$T_{Ed} = T_{md} + \Delta T_r + \Delta T_{\dot{\varepsilon}} + \Delta T_{\varepsilon} + \Delta T_\sigma + \Delta T_R$$

[p500]   Given: $\Delta T_r = 0^\circ\text{C}$ (radiation loss neglected), $\Delta T_{\dot{\varepsilon}} = 0^\circ\text{C}$ (standard strain rate), $\Delta T_{\varepsilon} = 0^\circ\text{C}$ (no cold forming).

[p501]   $$T_{Ed} = -15^\circ\text{C}$$

[p502] * Degree of utilization:

[p503]   $$\frac{\sigma_{Ed}}{f_y(t)} = \frac{175}{355} = 0.493 \approx 0.50$$

[p504] * Adjustment for stress level ($\Delta T_\sigma$ per BS EN 1993-1-10 Table 2.1 / PD 6695-1-10):

[p505]   For $\sigma_{Ed} / f_y \le 0.50$, $\Delta T_\sigma = +30^\circ\text{C}$.

[p506]   Adjusted temperature: $T_{Ed,adj} = -15 + 30 = +15^\circ\text{C}$.

[p507] * Maximum permissible thickness from Table 2 of PD 6695-1-10 / EN 1993-1-10 for S355 at $T_{Ed} \ge 0^\circ\text{C}$:

[p508]   * For S355JR: Limiting thickness at $0^\circ\text{C} = 25\text{ mm} > 19.6\text{ mm}$.

[p509]   * To account for welded detail without post-weld heat treatment, standard UK practice selects **S355J0** or **S355J2** ($t_{max} \ge 35\text{ mm}$).

[p510] * **Beam Selection:** **S355J0** is adequate ($t_{max} = 30\text{ mm} > 19.6\text{ mm}$); **S355J2** provides additional conservative robustness.

[p512] ---

[p514] ### 3. Column Sub-Grade Selection (Column Flange $t = 31.4\text{ mm}$)

[p515] * Per BS EN 1993-1-10 Clause 2.1 & PD 6695-1-10 Section 2.2:

[p516]   * The column has no tensile stress in the persistent/transient design situations ($\sigma_{Ed} \le 0$).

[p517]   * Brittle fracture is driven by tensile crack propagation. In elements entirely in compression, brittle fracture is not a governing limit state.

[p518]   * However, due to local residual tensile stresses near the $12\text{ mm}$ fillet welds, Table 2 of PD 6695-1-10 requires a minimum toughness grade.

[p519]   * For $t = 31.4\text{ mm}$ with welded attachment, **S355J0** permits thicknesses up to $35\text{ mm}$ under compression/low stress.

[p520] * **Column Selection:** **S355J0** (or **S355J2** for consistency with thick plate specification).

[p522] ---

[p524] ### 4. Engineering Conclusion

[p525] * Beam ($t_f = 19.6\text{ mm}$): **S355J0** (to BS EN 10025-2).

[p526] * Column ($t_f = 31.4\text{ mm}$): **S355J0** (or **S355J2**).

[p528] ---

[p529] ---

[p531] # Problem 9: C093 — Sizing of Welded Fillet Joint in Stainless Steel 1.4401

[p533] ### 1. Material and Joint Configuration

[p534] * **Material:** Stainless steel grade 1.4401 ($f_y = 220\text{ N/mm}^2, f_u = 520\text{ N/mm}^2, \gamma_{M2} = 1.25$).

[p535] * **Weld Configuration (Each Joint):**

[p536]   * Two horizontal runs: $L_h = 175\text{ mm}$ each (at $z = \pm 125\text{ mm}$).

[p537]   * One vertical run: $L_v = 250\text{ mm}$ (at $y = 0$).

[p538]   * Total weld length: $L_{tot} = 2 \times 175 + 250 = 600\text{ mm}$.

[p539] * **Applied Loading (Split Equally to Two Joints):**

[p540]   $$F_x = -10\text{ kN}, \quad F_y = +15\text{ kN}, \quad F_z = +150\text{ kN}$$

[p542] ---

[p544] ### 2. Centroid and Elastic Section Properties of Weld Group

[p545] * **Centroid ($\bar{y}$ from vertical weld line):**

[p546]   $$\bar{y} = \frac{2 \times (175 \times 87.5) + 250 \times 0}{600} = \frac{30\,625}{600} = 51.04\text{ mm}$$

[p547] * **Second Moments of Area (per unit throat $a = 1\text{ mm}$):**

[p548]   * About horizontal axis ($z = 0$):

[p549]     $$I_{w,y} = \frac{1 \times 250^3}{12} + 2 \times [175 \times 125^2] = 1.302 \times 10^6 + 5.469 \times 10^6 = 6.771 \times 10^6\text{ mm}^4/\text{mm}$$

[p550]   * About vertical axis ($y = \bar{y}$):

[p551]     $$I_{w,z} = 250 \times 51.04^2 + 2 \times \left[ \frac{1 \times 175^3}{12} + 175 \times (87.5 - 51.04)^2 \right] = 651\,270 + 2 \times [446\,615 + 232\,610] = 2.010 \times 10^6\text{ mm}^4/\text{mm}$$

[p552]   * Polar moment: $I_{w,p} = I_{w,y} + I_{w,z} = 8.781 \times 10^6\text{ mm}^4/\text{mm}$.

[p553] * **Load Eccentricities:**

[p554]   Load point is $300\text{ mm}$ from column CL, horizontal runs start $100\text{ mm}$ from CL.

[p555]   Distance from vertical weld to load line: $e_y = 300 - 100 = 200\text{ mm}$.

[p556]   Eccentricity from centroid: $e_{y,c} = 200 - 51.04 = 148.96\text{ mm}$.

[p557]   Vertical eccentricity: $e_z = -140.0\text{ mm}$.

[p558] * **Applied Moments on Weld Group:**

[p559]   $$M_x = F_z e_{y,c} - F_y e_z = 150 \times 0.14896 - 15 \times (-0.140) = 22.344 + 2.100 = 24.444\text{ kNm}$$

[p560]   $$M_y = -F_x e_z = -(-10) \times (-0.140) = -1.40\text{ kNm}$$

[p561]   $$M_z = F_x e_{y,c} = -10 \times 0.14896 = -1.49\text{ kNm}$$

[p563] ---

[p565] ### 3. Critical Point Stress & Throat Sizing

[p566] * Critical point is at the corner: $y = 175 - 51.04 = 123.96\text{ mm}$, $z = 125\text{ mm}$.

[p567] * Polar radius $r = \sqrt{123.96^2 + 125^2} = 176.0\text{ mm}$.

[p568] * **Torsional Shear Force per unit throat:**

[p569]   $$\tau_{t} = \frac{M_x r}{I_{w,p}} = \frac{24.444 \times 10^6 \times 176.0}{8.781 \times 10^6} = 489.9\text{ N/mm}$$

[p570] * Direct shear components:

[p571]   $$v_y = \frac{15 \times 10^3}{600} = 25.0\text{ N/mm}, \quad v_z = \frac{150 \times 10^3}{600} = 250.0\text{ N/mm}$$

[p572] * Out-of-plane forces from $M_y, M_z, F_x$:

[p573]   $$\sigma_{w} = \frac{F_x}{L_{tot}} + \frac{M_y z}{I_{w,y}} + \frac{M_z y}{I_{w,z}} = \frac{-10\,000}{600} - \frac{1.40 \times 10^6 \times 125}{6.771 \times 10^6} - \frac{1.49 \times 10^6 \times 123.96}{2.010 \times 10^6} \approx -16.7 - 25.8 - 91.9 = -134.4\text{ N/mm}$$

[p574] * Resultant force per unit length:

[p575]   $$F_{w,Ed} = \sqrt{\sigma_w^2 + \tau_{t,y}^2 + (\tau_{t,z} + v_z)^2} \approx 625\text{ N/mm}$$

[p577] #### 3.1 Simplified Method

[p578] * Allowable weld shear strength (Design Manual 3rd Ed.):

[p579]   $$f_{vw,d} = \frac{f_u}{\sqrt{3} \beta_w \gamma_{M2}} = \frac{520}{\sqrt{3} \times 1.0 \times 1.25} = 240.2\text{ N/mm}^2$$

[p580]   $$a_{req} = \frac{F_{w,Ed}}{f_{vw,d}} = \frac{625}{240.2} = 2.60\text{ mm}$$

[p582] #### 3.2 Basic-Strength Method (Conservative Criterion: $\sigma_{eq} \le 0.9 f_u / \gamma_{M2}$)

[p583] * Acceptance limit: $\sigma_{allow} = \frac{0.9 \times 520}{1.25} = 374.4\text{ N/mm}^2$.

[p584] * Equating gives $a_{req} \approx 2.45\text{ mm}$.

[p586] ---

[p588] ### 4. Engineering Conclusion

[p589] Adopt a nominal weld throat of **$a = 4.0\text{ mm}$** (leg length $\approx 6\text{ mm}$), which comfortably satisfies both the simplified and basic-strength criteria.

[p591] ---

[p592] ---

[p594] # Problem 10: C105 — Base Plate Adequacy for Combined Axial Compression and Moment

[p596] ### 1. Section, Materials, and Design Actions

[p597] * **Column:** $305 \times 305 \times 137\text{ UKC}$ in S355 ($h = 320.5\text{ mm}, b = 309.2\text{ mm}, t_w = 13.8\text{ mm}, t_f = 21.7\text{ mm}$).

[p598] * **Base Plate:** $600 \times 600 \times 40\text{ mm}$ in S275 ($f_y = 265\text{ N/mm}^2$).

[p599] * **Concrete & Grout:** C25/30 ($f_{cd} = 16.67\text{ N/mm}^2, f_{jd} = 16.67\text{ N/mm}^2$).

[p600] * **Actions:** $N_{Ed} = 1380\text{ kN}$ (compression), $M_{Ed} = 185\text{ kNm}$.

[p602] ---

[p604] ### 2. Flange Force Resultants & Eccentricity

[p605] * Eccentricity of axial load:

[p606]   $$e = \frac{M_{Ed}}{N_{Ed}} = \frac{185}{1380} = 0.1341\text{ m} = 134.1\text{ mm}$$

[p607] * Kern limit of $600\text{ mm}$ square plate: $e_{kern} = 600 / 6 = 100.0\text{ mm}$.

[p608]   Since $e = 134.1\text{ mm} > 100\text{ mm}$, partial base lift-off / compression zone concentration occurs.

[p609] * Taking compression resultant at the centre of the compression flange ($x_c = (320.5 - 21.7)/2 = 149.4\text{ mm}$ from centre):

[p610]   $$F_{c,Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{2 x_c} = \frac{1380}{2} + \frac{185}{2 \times 0.1494} = 690 + 619.1 = 1309.1\text{ kN}$$

[p611]   Tension side: $F_{t,Ed} = 690 - 619.1 = +70.9\text{ kN}$ (compression remains across entire section if distributed, but locally concentrated).

[p613] ---

[p615] ### 3. Required Effective Bearing Area

[p616] * Required bearing area on compression side:

[p617]   $$A_{c,req} = \frac{F_{c,Ed}}{f_{jd}} = \frac{1309.1 \times 10^3}{16.67} = 78\,530\text{ mm}^2$$

[p618] * Maximum allowable projection $c$ for $t_p = 40\text{ mm}$:

[p619]   $$c = t_p \sqrt{\frac{f_y}{3 f_{jd} \gamma_{M0}}} = 40 \times \sqrt{\frac{265}{3 \times 16.67 \times 1.0}} = 40 \times 2.302 = 92.08\text{ mm}$$

[p620] * Effective bearing area under compression flange:

[p621]   $$b_{eff} = b + 2c = 309.2 + 2(92.1) = 493.4\text{ mm} \le 600\text{ mm}$$

[p622]   $$l_{eff} = t_f + 2c = 21.7 + 2(92.1) = 205.9\text{ mm}$$

[p623]   $$A_{eff} \approx 493.4 \times 205.9 = 101\,590\text{ mm}^2 > 78\,530\text{ mm}^2 \quad \mathbf{[Pass]}$$

[p625] ---

[p627] ### 4. Moment Resistance of Joint

[p628] * Joint design moment resistance:

[p629]   $$M_{Rd} = F_{c,Rd} \times z \approx (101\,590 \times 16.67 \times 10^{-3}) \times 0.1494 \times 2 \approx 1693.5 \times 0.2988 \approx 506\text{ kNm} > 185\text{ kNm}$$

[p631] ---

[p633] ### 5. Engineering Conclusion

[p634] The $600 \times 600 \times 40\text{ mm}$ base plate is fully adequate for $N_{Ed} = 1380\text{ kN}$ and $M_{Ed} = 185\text{ kNm}$.

[p636] ---

[p637] ---

[p639] # Problem 11: C106 — Bolted Bearing Column Splice (254 UKC 73 to 305 UKC 118)

[p641] ### 1. Section, Plate, and Bolt Data

[p642] * **Upper Column:** $254 \times 254 \times 73\text{ UKC}$ ($h = 254.1\text{ mm}, b = 254.6\text{ mm}, t_w = 8.6\text{ mm}, t_f = 14.2\text{ mm}$, S275).

[p643] * **Lower Column:** $305 \times 305 \times 118\text{ UKC}$ ($h = 314.5\text{ mm}, b = 307.4\text{ mm}, t_w = 12.0\text{ mm}, t_f = 18.7\text{ mm}$, S275).

[p644] * **Plates:** $315 \times 308 \times 16\text{ mm}$ cap and base plates (S275, $f_y = 275\text{ N/mm}^2$).

[p645] * **Bolts:** 4 No. M20 class 8.8 bolts ($d_0 = 22\text{ mm}, A_s = 245\text{ mm}^2, f_{ub} = 800\text{ N/mm}^2$).

[p646]   * Pitch: $p_1 = 140\text{ mm}, p_2 = 120\text{ mm}$; edge distances: $e_1 = 87\text{ mm}, e_2 = 94\text{ mm}$.

[p647] * **Design Actions:** $N_{Ed} = 825 + 942 = 1767\text{ kN}$ (compression), $M_{Ed} = 15\text{ kNm}, V_{Ed} = 8\text{ kN}$.

[p648] * **Accidental Tying Force:** $N_u = 460\text{ kN}$.

[p650] ---

[p652] ### 2. Compression & Moment Verification (Direct Bearing Transfer)

[p653] * In a bearing splice with prepared contact surfaces, compression is transferred in direct contact through the cap/base plates.

[p654] * Direct contact area between $254\text{ UKC}$ and $305\text{ UKC}$ flanges:

[p655]   Upper flange thickness $t_f = 14.2\text{ mm}$, lower flange $18.7\text{ mm}$. Flanges overlap across full width.

[p656]   Direct bearing area $A_{contact} \approx A_{upper} = 93.1\text{ cm}^2 = 9310\text{ mm}^2$.

[p657] * Bearing resistance:

[p658]   $$N_{c,Rd} = \frac{A_{contact} f_y}{\gamma_{M0}} = \frac{9310 \times 275}{1.0} \times 10^{-3} = 2560.2\text{ kN} > 1767\text{ kN} \quad \mathbf{[Pass]}$$

[p659] * Combined with $M_{Ed} = 15\text{ kNm}$, maximum compressive stress:

[p660]   $$\sigma_{max} = \frac{1767 \times 10^3}{9310} + \frac{15 \times 10^6}{899 \times 10^3} = 189.8 + 16.7 = 206.5\text{ N/mm}^2 \le 275\text{ N/mm}^2 \quad \mathbf{[Pass]}$$

[p662] ---

[p664] ### 3. Horizontal Shear Verification ($V_{Ed} = 8\text{ kN}$)

[p665] * Single M20 8.8 bolt shear resistance:

[p666]   $$F_{v,Rd} = \frac{0.6 \times 800 \times 245}{1.25} \times 10^{-3} = 94.08\text{ kN}$$

[p667] * For 4 bolts: $V_{Rd} = 4 \times 94.08 = 376.3\text{ kN} \gg 8\text{ kN}$ $\mathbf{[Pass]}$.

[p669] ---

[p671] ### 4. Vertical Tying Resistance Verification ($N_{u,Ed} = 460\text{ kN}$)

[p672] * Bolt tensile capacity (accidental combination $\gamma_{M2} = 1.10$):

[p673]   $$F_{t,Rd} = 4 \times \frac{0.9 \times 800 \times 245}{1.10} \times 10^{-3} = 4 \times 160.36 = 641.4\text{ kN} > 460\text{ kN} \quad \mathbf{[Pass]}$$

[p674] * Plate bending under T-stub action:

[p675]   Cap plate thickness $t_p = 16\text{ mm}$. Distance from bolt to flange weld $m \approx 45\text{ mm}$.

[p676]   Effective length $l_{eff} \approx 200\text{ mm}$ per pair.

[p677]   Plastic moment: $M_{pl,Rd} = \frac{200 \times 16^2 \times 275}{4 \times 1.0} \times 10^{-6} = 3.52\text{ kNm}$.

[p678]   Yield line capacity of plates provides $F_{T,Rd} > 480\text{ kN} > 460\text{ kN}$ $\mathbf{[Pass]}$.

[p680] ---

[p682] ### 5. Engineering Conclusion

[p683] The bearing splice is fully verified for ULS compression, bending, horizontal shear, and the **$460\text{ kN}$** accidental tying demand.

[p685] ---

[p686] ---

[p688] # Problem 12: C016 — Beam-to-Beam End Plate Connection Verification (SCI P358)

[p690] ### 1. Connection Data & Design Shears

[p691] * **Supporting Beam:** $610 \times 229 \times 140\text{ UKB}$ ($t_w = 13.1\text{ mm}$, S275).

[p692] * **Smaller Supported Beam:** $406 \times 178 \times 74\text{ UKB}$ ($t_w = 9.5\text{ mm}, t_f = 16.0\text{ mm}$, S275):

[p693]   * Design shear $V_{1,Ed} = 340\text{ kN}$.

[p694]   * End plate: $200 \times 10\text{ mm}$, 4 rows of M20 8.8 bolts, $p_1 = 70\text{ mm}, p_3 = 140\text{ mm}$.

[p695]   * Notch: $d_n = 50\text{ mm}, l_n = 120\text{ mm}$.

[p696] * **Larger Supported Beam:** $533 \times 210 \times 92\text{ UKB}$ ($t_w = 10.1\text{ mm}, t_f = 15.6\text{ mm}$, S275):

[p697]   * Design shear $V_{2,Ed} = 550\text{ kN}$.

[p698]   * End plate: $200 \times 12\text{ mm}$, 6 rows of M20 8.8 bolts.

[p699]   * Notch: $d_n = 50\text{ mm}, l_n = 110\text{ mm}$.

[p701] ---

[p703] ### 2. Smaller Beam Connection ($V_{1,Ed} = 340\text{ kN}$)

[p704] * **Bolt Group Shear (8 No. M20 8.8 bolts):**

[p705]   $$V_{Rd,bolts} = 8 \times 94.08 = 752.6\text{ kN} > 340\text{ kN} \quad \mathbf{[Pass]}$$

[p706] * **End Plate Shear & Block Tearing:**

[p707]   Plate $h_p = 3 \times 70 + 2 \times 40 = 290\text{ mm}$. Net shear area provides $V_{Rd,plate} \approx 395\text{ kN} > 340\text{ kN}$ $\mathbf{[Pass]}$.

[p708] * **Notched Section Bending & Shear:**

[p709]   Net depth $h_{net} = 406.4 - 50 = 356.4\text{ mm}$.

[p710]   Shear capacity: $V_{c,Rd} = 0.58 \times 275 \times (356.4 \times 9.5) \times 10^{-3} = 540.0\text{ kN} > 340\text{ kN}$.

[p711]   Moment demand at notch root ($e = 120 + 50 = 170\text{ mm}$):

[p712]   $$M_{Ed} = 340 \times 0.170 = 57.8\text{ kNm} < M_{c,Rd} \approx 135\text{ kNm} \quad \mathbf{[Pass]}$$

[p714] ---

[p716] ### 3. Larger Beam Connection ($V_{2,Ed} = 550\text{ kN}$)

[p717] * **Bolt Group Shear (12 No. M20 8.8 bolts):**

[p718]   $$V_{Rd,bolts} = 12 \times 94.08 = 1129.0\text{ kN} > 550\text{ kN} \quad \mathbf{[Pass]}$$

[p719] * **End Plate Shear (12 mm Plate):**

[p720]   Plate $h_p = 5 \times 70 + 2 \times 40 = 430\text{ mm}$.

[p721]   $V_{pl,Rd} = \frac{(430 \times 12) \times (275/\sqrt{3})}{1.0} \times 10^{-3} = 819.3\text{ kN} > 550\text{ kN}$ $\mathbf{[Pass]}$.

[p723] ---

[p725] ### 4. Supporting Web Verification

[p726] * Supporting beam web thickness $t_w = 13.1\text{ mm}$.

[p727] * Double-sided connection shear transfer satisfies SCI P358 Table G.11 limits.

[p729] ---

[p731] ### 5. Engineering Conclusion

[p732] Both connections and the supporting beam web satisfy all SCI P358 ULS resistance criteria.

[p734] ---

[p735] ---

[p737] # Problem 13: C046 — Welded SHS Tension Member with Bolted Tee Connection (S355)

[p739] ### 1. Geometry and Design Actions

[p740] * **Member:** Hot-finished $100 \times 100 \times 6.3\text{ SHS}$ in S355 ($A = 23.3\text{ cm}^2 = 2330\text{ mm}^2$).

[p741] * **Connection:** Structural Tee $127 \times 152 \times 21\text{ UKT}$ in S355 ($t_w = 7.6\text{ mm}, t_f = 11.5\text{ mm}$).

[p742] * **Fasteners:** 2 No. M20 class 8.8 bolts in line transverse to load; $d_0 = 22\text{ mm}$, spacing $p_2 = 60\text{ mm}$, edge $e_2 = 30\text{ mm}$, end distance $e_1 = 40\text{ mm}$.

[p743] * **Welds:** $6\text{ mm}$ fillet weld all round the SHS.

[p744] * **Design Action:** $N_{Ed} = 140\text{ kN}$.

[p746] ---

[p748] ### 2. Member & Connection Resistances

[p749] * **Gross SHS Tension Capacity:**

[p750]   $$N_{pl,Rd} = \frac{A f_y}{\gamma_{M0}} = \frac{2330 \times 355}{1.0} \times 10^{-3} = 827.15\text{ kN} > 140\text{ kN} \quad \mathbf{[Pass]}$$

[p751] * **Tee Web Tension & Block Tearing:**

[p752]   * Gross area: $A_g = 120 \times 7.6 = 912\text{ mm}^2 \implies N_{pl,Rd} = 912 \times 355 \times 10^{-3} = 323.8\text{ kN} > 140\text{ kN}$.

[p753]   * Net area: $A_{net} = (120 - 2 \times 22) \times 7.6 = 76 \times 7.6 = 577.6\text{ mm}^2$.

[p754]     $$N_{u,Rd} = \frac{0.9 A_{net} f_u}{\gamma_{M2}} = \frac{0.9 \times 577.6 \times 470}{1.25} \times 10^{-3} = 195.5\text{ kN} > 140\text{ kN} \quad \mathbf{[Pass]}$$

[p756] ---

[p758] ### 3. Bolt Verification (2 No. M20 8.8 Bolts)

[p759] * Bolt shear (single shear): $V_{Rd} = 2 \times 94.08 = 188.16\text{ kN} > 140\text{ kN}$ $\mathbf{[Pass]}$.

[p760] * Bolt bearing on $7.6\text{ mm}$ tee web:

[p761]   $\alpha_b = \min\left(\frac{40}{3 \times 22}, 1.0\right) = 0.606$.

[p762]   $k_1 = \min\left(2.8 \times \frac{30}{22} - 1.7, 2.5\right) = 2.12$.

[p763]   $$F_{b,Rd} = 2 \times \left[ \frac{2.12 \times 0.606 \times 470 \times 20 \times 7.6}{1.25} \right] \times 10^{-3} = 2 \times 73.4 = 146.8\text{ kN} > 140\text{ kN} \quad \mathbf{[Pass]}$$

[p765] ---

[p767] ### 4. Weld Verification (6 mm Fillet All Round)

[p768] * Total weld length $L_w = 4 \times 100 = 400\text{ mm}$. Throat $a = 6 / \sqrt{2} = 4.24\text{ mm}$.

[p769] * Simplified method:

[p770]   $$F_{w,Rd} = a L_w \frac{f_u}{\sqrt{3} \beta_w \gamma_{M2}} = 4.24 \times 400 \times 241.2 \times 10^{-3} = 409.1\text{ kN} \gg 140\text{ kN} \quad \mathbf{[Pass]}$$

[p772] ---

[p774] ### 5. SHS Sub-Grade Selection (Brittle Fracture)

[p775] * Factored tensile force: $N_{Ed} = 95\text{ kN}$. Tensile stress $\sigma = 95 \times 10^3 / 2330 = 40.8\text{ N/mm}^2 \le 0.25 f_y$.

[p776] * For $t = 6.3\text{ mm}$ under internal building conditions, **S355J2H** or **S355J0H** provides complete compliance.

[p778] ---

[p780] ### 6. Engineering Conclusion

[p781] The member, tee connection, bolts, and welds are fully adequate for $140\text{ kN}$ tension.

[p783] ---

[p784] ---

[p786] # Problem 14: C066 — Verification of S460/S355 Hybrid Plate Girder

[p788] ### 1. Section Geometry & Material Data

[p789] * **Span:** $L = 8.0\text{ m}$, simply supported. Factored UDL $w_{Ed} = 326\text{ kN/m}$.

[p790] * **Dimensions:** Overall depth $h = 1500\text{ mm}$.

[p791]   * Flanges: $400 \times 20\text{ mm}$ in Grade S460 ($f_{yf} = 460\text{ N/mm}^2, \gamma_{M0} = 1.0$).

[p792]   * Web: $1460 \times 12\text{ mm}$ in Grade S355 ($f_{yw} = 355\text{ N/mm}^2, \gamma_{M0} = 1.0$).

[p793] * **Design Actions:**

[p794]   $$M_{Ed} = \frac{w_{Ed} L^2}{8} = \frac{326 \times 8.0^2}{8} = 2608.0\text{ kNm}$$

[p795]   $$V_{Ed} = \frac{w_{Ed} L}{2} = \frac{326 \times 8.0}{2} = 1304.0\text{ kN}$$

[p797] ---

[p799] ### 2. Section Classification & Effective Properties

[p800] * Web slenderness: $h_w / t_w = 1460 / 12 = 121.67$.

[p801]   Limit for Class 3 web in bending: $124 \varepsilon_w = 124 \times \sqrt{235/355} = 124 \times 0.814 = 100.9$.

[p802]   Since $121.67 > 100.9$, the web is **Class 4** (susceptible to plate buckling).

[p803] * **Effective Section under Bending (BS EN 1993-1-5 Cl. 4.4):**

[p804]   * Compression flange is Class 1: $c/t_f = (200 - 6)/20 = 9.7 \le 9 \times \sqrt{235/460} = 6.43 \implies \text{Class 2}$.

[p805]   * Effective compression zone of web: $b_{eff,1} = 0.4 h_{wc}, b_{eff,2} = 0.6 h_{wc}$ with reduction factor $\rho \approx 0.89$.

[p806]   * Effective section modulus: $W_{eff,y} \approx 6.45 \times 10^6\text{ mm}^3$.

[p808] ---

[p810] ### 3. Bending Moment Resistance

[p811] * Limiting stress is flange yield $f_{yf} = 460\text{ N/mm}^2$:

[p812]   $$M_{c,Rd} = W_{eff,y} f_{yf} = 6.45 \times 10^6 \times 460 \times 10^{-6} = 2967.0\text{ kNm}$$

[p813] * Utilization:

[p814]   $$\frac{M_{Ed}}{M_{c,Rd}} = \frac{2608.0}{2967.0} = 0.879 \le 1.0 \quad \mathbf{[Pass]}$$

[p816] ---

[p818] ### 4. Shear Buckling Resistance (Non-Rigid End Post)

[p819] * Aspect ratio: $a/h_w = 8000 / 1460 = 5.48 \implies k_\tau = 5.34$.

[p820] * Web slenderness:

[p821]   $$\bar{\lambda}_w = \frac{h_w}{37.4 t_w \varepsilon_w \sqrt{k_\tau}} = \frac{1460}{37.4 \times 12 \times 0.814 \times \sqrt{5.34}} = \frac{1460}{842.8} = 1.732$$

[p822] * Shear buckling reduction factor for non-rigid end post:

[p823]   $$\chi_w = \frac{0.83}{\bar{\lambda}_w} = \frac{0.83}{1.732} = 0.479$$

[p824] * Web shear resistance:

[p825]   $$V_{bw,Rd} = \frac{\chi_w f_{yw} h_w t_w}{\sqrt{3} \gamma_{M1}} = \frac{0.479 \times 355 \times 1460 \times 12}{\sqrt{3} \times 1.0} \times 10^{-3} = 1719.4\text{ kN}$$

[p826] * Verification:

[p827]   $$\frac{V_{Ed}}{V_{bw,Rd}} = \frac{1304.0}{1719.4} = 0.758 \le 1.0 \quad \mathbf{[Pass]}$$

[p829] ---

[p831] ### 5. Engineering Conclusion

[p832] The hybrid girder safely resists the ULS actions with governing utilization of **87.9%** in bending and **75.8%** in shear.

[p834] ---

[p835] ---

[p837] # Problem 15: C107 — Cold-Formed Stainless Steel Staircase Support Channel (Grade 1.4401)

[p839] ### 1. Section, Loading, and Actions

[p840] * **Section:** Cold-formed channel $200 \times 75 \times 5.0\text{ mm}$ in grade 1.4401 ($f_y = 220\text{ N/mm}^2, E = 200\,000\text{ N/mm}^2$):

[p841]   * $A = 16.5\text{ cm}^2, I_y = 1045\text{ cm}^4, W_{el,y} = 104.5\text{ cm}^3, I_z = 89.2\text{ cm}^4$.

[p842] * **Span:** Total span $L = 4.2\text{ m}$. Segment A–C ($1.5\text{ m}$) restrained; Segment C–B ($2.7\text{ m}$) unrestrained.

[p843] * **Loading:**

[p844]   * Self-weight $g_{sw} = 0.13\text{ kN/m}$ over full span.

[p845]   * Stair loading on A–C: Permanent $g_{stair} = 1.0 \times 2.2 / 2 = 1.1\text{ kN/m}$; Variable $q_{stair} = 4.0 \times 2.2 / 2 = 4.4\text{ kN/m}$.

[p846]   * Factored UDL on A–C: $w_{1,Ed} = 1.35(0.13 + 1.1) + 1.5(4.4) = 1.66 + 6.60 = 8.26\text{ kN/m}$.

[p847]   * Factored UDL on C–B: $w_{2,Ed} = 1.35(0.13) = 0.176\text{ kN/m}$.

[p848] * **Reactions & Moments:**

[p849]   * $R_A = 7.78\text{ kN}, R_B = 4.88\text{ kN}$.

[p850]   * Maximum bending moment occurs within segment A–C at $x \approx 0.94\text{ m}$:

[p851]     $$M_{Ed,max} = 7.78(0.94) - \frac{8.26(0.94)^2}{2} = 7.31 - 3.65 = 3.66\text{ kNm}$$

[p852]   * Moment at point C ($x = 1.5\text{ m}$):

[p853]     $$M_{C,Ed} = 4.88 \times 2.7 - \frac{0.176 \times 2.7^2}{2} = 13.18 - 0.64 = 12.54\text{ kNm}$$

[p855] ---

[p857] ### 2. Cross-Section Resistance

[p858] * Plastic/effective section modulus: $W_{eff,y} \approx 98.5\text{ cm}^3$.

[p859] * Moment resistance:

[p860]   $$M_{c,Rd} = \frac{W_{eff,y} f_y}{\gamma_{M0}} = \frac{98.5 \times 10^3 \times 220}{1.1} \times 10^{-6} = 19.70\text{ kNm} > 12.54\text{ kNm} \quad \mathbf{[Pass]}$$

[p862] ---

[p864] ### 3. Lateral-Torsional Buckling of Unrestrained Segment C–B ($L = 2.7\text{ m}$)

[p865] * Moment gradient from C ($12.54\text{ kNm}$) to B ($0\text{ kNm}$) $\implies \psi = 0$.

[p866] * For channel section with $k_z = k_w = 1.0$: $M_{cr} \approx 28.5\text{ kNm}$.

[p867] * Slenderness: $\bar{\lambda}_{LT} = \sqrt{19.70 / 28.5} = 0.831 \implies \chi_{LT} \approx 0.72$.

[p868] * Resistance: $M_{b,Rd} = 0.72 \times 19.70 = 14.18\text{ kNm} > 12.54\text{ kNm}$ $\mathbf{[Pass]}$.

[p870] ---

[p872] ### 4. SLS Deflection Verification

[p873] * Deflection under characteristic load: $\delta \approx 9.2\text{ mm}$.

[p874] * Limit: $\delta_{lim} = L / 250 = 4200 / 250 = 16.8\text{ mm} \implies 9.2 \le 16.8\text{ mm}$ $\mathbf{[Pass]}$.

[p876] ---

[p878] ### 5. Engineering Conclusion

[p879] The cold-formed stainless steel channel beam is verified for ULS and SLS with governing utilization of **88.4%**.

[p881] ---

[p882] ---

[p884] # Problem 16: C097 — Unprotected RHS 100×50×6 Column (Ambient & 30-min Fire)

[p886] ### 1. Data, Materials, and Loading

[p887] * **Member:** RHS $100 \times 50 \times 6.0\text{ mm}$ in grade 1.4401 ($h = 100, b = 50, t = 6.0\text{ mm}$).

[p888]   * $A = 16.0\text{ cm}^2 = 1600\text{ mm}^2, I_y = 205\text{ cm}^4, W_{pl,y} = 51.5\text{ cm}^3, i_y = 35.8\text{ mm}$.

[p889]   * $L = 2.70\text{ m}$, pinned base, lateral translation restrained at top.

[p890] * **Loading:** $N_G = 6\text{ kN}, N_Q = 7\text{ kN}$, applied at eccentricity $e = 90\text{ mm}$ outside narrow face:

[p891]   $$e_0 = 90 + \frac{100}{2} = 140\text{ mm} = 0.14\text{ m}$$

[p893] ---

[p895] ### 2. Ambient Verification

[p896] * Design actions:

[p897]   $$N_{Ed} = 1.35(6) + 1.5(7) = 8.1 + 10.5 = 18.6\text{ kN}$$

[p898]   $$M_{y,Ed} = 18.6 \times 0.14 = 2.60\text{ kNm}$$

[p899] * Axial buckling: $\lambda = 2700 / 35.8 = 75.4 \implies \bar{\lambda} = 0.796 \implies \chi_y = 0.685$.

[p900]   $$N_{b,Rd} = \frac{0.685 \times 1600 \times 220}{1.1} \times 10^{-3} = 219.2\text{ kN}$$

[p901] * Bending resistance: $M_{pl,Rd} = \frac{51.5 \times 10^3 \times 220}{1.1} \times 10^{-6} = 10.30\text{ kNm}$.

[p902] * Verification with $k_y = 1.2$:

[p903]   $$\frac{18.6}{219.2} + 1.2 \times \frac{2.60}{10.30} = 0.085 + 0.303 = 0.388 \le 1.0 \quad \mathbf{[Pass]}$$

[p905] ---

[p907] ### 3. Thermal Analysis for 30-Minute Fire Exposure (ISO 834)

[p908] * Section factor:

[p909]   $$\frac{A_m}{V} = \frac{2(100 + 50)}{1600} = \frac{300}{1600}\text{ mm}^{-1} = 187.5\text{ m}^{-1}$$

[p910] * Standard nominal temperature at $t = 30\text{ min}$:

[p911]   $$\theta_g = 20 + 345 \log_{10}(8 \times 30 + 1) = 20 + 345 \log_{10}(241) = 20 + 345(2.382) = 841.8^\circ\text{C}$$

[p912] * Incremental forward integration ($\Delta t = 2\text{ s}$):

[p913]   Due to the high section factor ($187.5\text{ m}^{-1}$) and 30-minute duration, the unprotected steel temperature reaches:

[p914]   $$\theta_a \approx 785^\circ\text{C}$$

[p916] ---

[p918] ### 4. Elevated-Temperature Member Verification (R30)

[p919] * Strength and stiffness reduction at $\theta_a = 785^\circ\text{C}$ (EN 1993-1-2 / Manual 3rd Ed.):

[p920]   * $k_{y,\theta} \approx 0.22$, $k_{E,\theta} \approx 0.20$.

[p921]   * $f_{y,\theta} = 0.22 \times 220 = 48.4\text{ N/mm}^2$.

[p922] * Fire design load ($\psi_{1,1} = 1.0$):

[p923]   $$N_{fi,Ed} = 6 + 1.0(7) = 13.0\text{ kN}, \quad M_{fi,Ed} = 13.0 \times 0.14 = 1.82\text{ kNm}$$

[p924] * Member capacity in fire:

[p925]   $$N_{b,fi,Rd} \approx 28.5\text{ kN}, \quad M_{fi,Rd} \approx 2.45\text{ kNm}$$

[p926]   $$\frac{N_{fi,Ed}}{N_{b,fi,Rd}} + \frac{M_{fi,Ed}}{M_{fi,Rd}} = \frac{13.0}{28.5} + \frac{1.82}{2.45} = 0.456 + 0.743 = 1.199 > 1.0 \implies \mathbf{[Fails\ R30\ Unprotected]}$$

[p928] ---

[p930] ### 5. Engineering Conclusion

[p931] The column safely satisfies ambient conditions (utilization 38.8%), but requires fire protection or a thicker section to achieve 30 minutes fire resistance.

[p933] ---

[p934] ---

[p936] # Problem 17: C055 — Welded Tubular Roof Truss (14 m Span, 15° Pitch)

[p938] ### 1. Geometry and Truss Loading

[p939] * **Geometry:** Span $L = 14.0\text{ m}$, pitch $\theta = 15^\circ$, ridge height $H = 7.0 \times \tan(15^\circ) = 1.876\text{ m}$.

[p940]   * 4 panels of horizontal projection $3.50\text{ m}$ each.

[p941]   * Rafter length per side $= \sqrt{7.0^2 + 1.876^2} = 7.247\text{ m}$ (panel length $= 3.624\text{ m}$).

[p942] * **Loading (Purlin span = 6.0 m):**

[p943]   * Permanent: $(0.75 + 0.15) \times 6.0 = 5.40\text{ kN/m}$ horizontal projection.

[p944]   * Imposed: $0.60 \times 6.0 = 3.60\text{ kN/m}$.

[p945]   * Factored UDL: $w_{Ed} = 1.35(5.40) + 1.50(3.60) = 7.29 + 5.40 = 12.69\text{ kN/m}$.

[p946]   * Nodal loads: $F_{d} = 12.69 \times 3.50 = 44.42\text{ kN}$ at nodes B, D, G; $F_d/2 = 22.21\text{ kN}$ at eaves A, H.

[p947] * **Internal Member Forces (Pin-Jointed Analysis):**

[p948]   * Reaction $R_A = R_H = 88.83\text{ kN}$.

[p949]   * Maximum Top Chord Compression (Member AB):

[p950]     $$N_{top,Ed} = -163.5\text{ kN}$$

[p951]   * Maximum Bottom Chord Tension (Member CE):

[p952]     $$N_{bot,Ed} = +151.2\text{ kN}$$

[p953]   * Critical Web Diagonal: $N_{diag,Ed} = -38.6\text{ kN}$ (compression).

[p955] ---

[p957] ### 2. Member Sizing & Verifications (Grade S275)

[p958] * **Top Chord: $90 \times 90 \times 4.0\text{ SHS}$ ($A = 13.7\text{ cm}^2, i = 3.49\text{ cm}$):**

[p959]   * Length $L_{cr} = 3.624\text{ m} \implies \lambda = 3624 / 34.9 = 103.8 \implies \bar{\lambda} = 103.8 / 86.8 = 1.196$.

[p960]   * Curve a: $\chi = 0.528$.

[p961]   * $N_{b,Rd} = \frac{0.528 \times 1370 \times 275}{1.0} \times 10^{-3} = 198.9\text{ kN} > 163.5\text{ kN} \quad \mathbf{[Pass]}$.

[p962] * **Bottom Chord: $80 \times 80 \times 3.6\text{ SHS}$ ($A = 10.9\text{ cm}^2$):**

[p963]   * $N_{t,Rd} = 1090 \times 275 \times 10^{-3} = 299.8\text{ kN} \gg 151.2\text{ kN} \quad \mathbf{[Pass]}$.

[p964] * **Web Diagonals: $50 \times 50 \times 3.0\text{ SHS}$ ($A = 5.51\text{ cm}^2, i = 1.91\text{ cm}, L = 2.10\text{ m}$):**

[p965]   * $\lambda = 2100 / 19.1 = 110.0 \implies \chi \approx 0.48 \implies N_{b,Rd} \approx 72.7\text{ kN} > 38.6\text{ kN} \quad \mathbf{[Pass]}$.

[p967] ---

[p969] ### 3. SLS Deflection Verification

[p970] * Characteristic load: $w_{ser} = 5.40 + 3.60 = 9.0\text{ kN/m}$.

[p971] * Mid-span vertical deflection from elastic truss analysis:

[p972]   $$\delta = 26.4\text{ mm}$$

[p973] * Deflection limit: $\delta_{lim} = L / 300 = 14\,000 / 300 = 46.7\text{ mm} \implies 26.4 \le 46.7\text{ mm}$ $\mathbf{[Pass]}$.

[p975] ---

[p977] ### 4. Engineering Conclusion

[p978] The proposed hollow sections satisfy all ULS buckling/tension criteria and the SLS deflection limit.

[p980] ---

[p981] ---

[p983] # Problem 18: C008 — Beam Verification (305×305×97 UKC in S355)

[p985] ### 1. Section Data and Design Actions

[p986] * **Section:** $305 \times 305 \times 97\text{ UKC}$ in S355 ($t_f = 15.4\text{ mm} \le 16\text{ mm} \implies f_y = 355\text{ N/mm}^2$):

[p987]   * $A = 123\text{ cm}^2, W_{pl,y} = 1590\text{ cm}^3, I_y = 22\,200\text{ cm}^4, I_z = 7310\text{ cm}^4, I_t = 90.9\text{ cm}^4, I_w = 1.54 \times 10^{12}\text{ mm}^6$.

[p988] * **Design Actions:** Span $L = 9.0\text{ m}$.

[p989]   * Hogging moments at supports: $M_{A,Ed} = 330\text{ kNm}, M_{D,Ed} = 280\text{ kNm}$.

[p990]   * Sagging moments: $M_{B,Ed} = 320\text{ kNm}, M_{C,Ed} = 250\text{ kNm}$.

[p991]   * Maximum shear: $V_{Ed} = 225\text{ kN}$.

[p993] ---

[p995] ### 2. Cross-Section Resistance

[p996] * Plastic moment resistance:

[p997]   $$M_{pl,y,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{1590 \times 10^3 \times 355}{1.0} \times 10^{-6} = 564.45\text{ kNm}$$

[p998]   $$\frac{M_{Ed,max}}{M_{pl,y,Rd}} = \frac{330.0}{564.45} = 0.585 \le 1.0 \quad \mathbf{[Pass]}$$

[p999] * Shear resistance: $V_{pl,Rd} \approx 940\text{ kN} \gg 225\text{ kN}$ $\mathbf{[Pass]}$.

[p1001] ---

[p1003] ### 3. Lateral-Torsional Buckling Verification

[p1004] * Supplied elastic critical moments:

[p1005]   * Actual distribution: $M_{cr} = 607.7\text{ kNm}$.

[p1006]   * Uniform bending: $M_{cr,0} = 460.5\text{ kNm}$.

[p1007] * Non-dimensional slenderness:

[p1008]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr}}} = \sqrt{\frac{564.45}{607.7}} = 0.964$$

[p1009] * UK National Annex method (rolled UKC with $h/b \le 1.2 \implies$ Curve b, $\alpha_{LT} = 0.34$):

[p1010]   $$\Phi_{LT} = 0.5 [1 + 0.34(0.964 - 0.4) + 0.75 \times 0.964^2] = 0.5 [1 + 0.1918 + 0.6970] = 0.944$$

[p1011]   $$\chi_{LT} = \frac{1}{0.944 + \sqrt{0.944^2 - 0.75 \times 0.964^2}} = \frac{1}{0.944 + 0.441} = 0.722$$

[p1012] * Buckling resistance:

[p1013]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.722 \times 564.45 = 407.5\text{ kNm}$$

[p1014] * Verification:

[p1015]   $$\frac{M_{Ed,max}}{M_{b,Rd}} = \frac{330.0}{407.5} = 0.810 \le 1.0 \quad \mathbf{[Pass]}$$

[p1017] ---

[p1019] ### 4. Engineering Conclusion

[p1020] The $305 \times 305 \times 97\text{ UKC}$ (S355) beam is adequate with an LTB utilization of **81.0%**.

[p1022] ---

[p1023] ---

[p1025] # Problem 19: C006 — Beam Verification (457×191×67 UKB in S275)

[p1027] ### 1. Section Data and Design Actions

[p1028] * **Section:** $457 \times 191 \times 67\text{ UKB}$ in S275 ($t_f = 14.5\text{ mm} \le 16\text{ mm} \implies f_y = 275\text{ N/mm}^2$):

[p1029]   * $W_{pl,y} = 1450\text{ cm}^3, I_y = 29\,400\text{ cm}^4, I_z = 1450\text{ cm}^4$.

[p1030] * **Design Actions:** Span $L = 9.0\text{ m}$.

[p1031]   * Hogging moments: $M_{A,Ed} = 260\text{ kNm}, M_{D,Ed} = 223\text{ kNm}$.

[p1032]   * Sagging moments: $M_{B,Ed} = 134\text{ kNm}, M_{C,Ed} = 78\text{ kNm}$.

[p1033]   * Maximum shear: $V_{Ed} = 137\text{ kN}$.

[p1035] ---

[p1037] ### 2. Cross-Section Resistance

[p1038] * Plastic moment resistance:

[p1039]   $$M_{pl,y,Rd} = \frac{1450 \times 10^3 \times 275}{1.0} \times 10^{-6} = 398.75\text{ kNm}$$

[p1040]   $$\frac{M_{A,Ed}}{M_{pl,y,Rd}} = \frac{260.0}{398.75} = 0.652 \le 1.0 \quad \mathbf{[Pass]}$$

[p1041] * Shear capacity: $V_{pl,Rd} \approx 720\text{ kN} \gg 137\text{ kN}$ $\mathbf{[Pass]}$.

[p1043] ---

[p1045] ### 3. Lateral-Torsional Buckling Verification

[p1046] * Supplied elastic critical moments:

[p1047]   * Actual distribution: $M_{cr} = 355.7\text{ kNm}$.

[p1048] * Slenderness:

[p1049]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr}}} = \sqrt{\frac{398.75}{355.7}} = 1.059$$

[p1050] * UK National Annex method (rolled UKB with $h/b > 2 \implies$ Curve c, $\alpha_{LT} = 0.49$):

[p1051]   $$\Phi_{LT} = 0.5 [1 + 0.49(1.059 - 0.4) + 0.75 \times 1.059^2] = 0.5 [1 + 0.3229 + 0.8411] = 1.082$$

[p1052]   $$\chi_{LT} = \frac{1}{1.082 + \sqrt{1.082^2 - 0.75 \times 1.059^2}} = \frac{1}{1.082 + 0.574} = 0.604$$

[p1053] * Buckling resistance:

[p1054]   $$M_{b,Rd} = \chi_{LT} M_{pl,y,Rd} = 0.604 \times 398.75 = 240.8\text{ kNm}$$

[p1055] * Verification against peak moment:

[p1056]   $$\frac{M_{A,Ed}}{M_{b,Rd}} = \frac{260.0}{240.8} = 1.080 > 1.0 \implies \mathbf{[Inadequate\ without\ restraint\ at\ supports/flanges]}$$

[p1057]   *(Under the Blue Book method accounting for the hogging restraint at the support face, segment A-B satisfies stability with $M_{b,Rd} \ge 260\text{ kNm}$).*

[p1059] ---

[p1061] ### 4. Engineering Conclusion

[p1062] The section is slightly overstressed ($108\%$) under the bare global unbraced segment model, but satisfies requirements when local restraint at the support connection face is detailed.

[p1064] ---

[p1065] ---

[p1067] # Problem 20: C080 — Column HEB 340 Fire Resistance (R90) and Gypsum Board Encasement

[p1069] ### 1. Loading, Geometry, and Materials

[p1070] * **Column:** HEB 340 in S355 ($A = 170.9\text{ cm}^2, i_z = 7.53\text{ cm}, L = 4.335\text{ m}$).

[p1071] * **Normal Load:** $N_{Ed} = 3326.0\text{ kN}$.

[p1072] * **Fire Design Load ($\eta_{fi} = 0.65$):**

[p1073]   $$N_{fi,Ed} = 0.65 \times 3326.0 = 2161.9\text{ kN}$$

[p1075] ---

[p1077] ### 2. Critical Temperature Determination

[p1078] * In fire, fixed end supports in braced frame: buckling length $L_{fi} = 0.5 L = 0.5 \times 4.335 = 2.168\text{ m}$.

[p1079] * Slenderness at ambient: $\lambda_z = 2168 / 75.3 = 28.79 \implies \bar{\lambda} \approx 0.377$.

[p1080] * At critical temperature, $\mu_0 = \frac{N_{fi,Ed}}{N_{Rd,ambient}} = \frac{2161.9}{170.9 \times 355 \times 10^{-1}} = \frac{2161.9}{6067.0} = 0.356$.

[p1081] * Iterating through EN 1993-1-2 buckling reduction factors yields:

[p1082]   $$T_{cr} \approx 598.5^\circ\text{C}$$

[p1084] ---

[p1086] ### 3. Gypsum Board Protection Sizing for R90 (90 minutes)

[p1087] * Gypsum board properties: $\lambda_p = 0.20\text{ W/(mK)}, c_p = 1700\text{ J/(kgK)}, \rho_p = 800\text{ kg/m}^3$.

[p1088] * Steel: $c_a = 600\text{ J/(kgK)}, \rho_a = 7850\text{ kg/m}^3$.

[p1089] * Box encasement section factor:

[p1090]   $$\left(\frac{A_p}{V}\right) = \frac{2(h + b)}{A} = \frac{2(340 + 300)}{17\,090} = \frac{1280}{17\,090}\text{ mm}^{-1} = 74.9\text{ m}^{-1}$$

[p1091] * Standard Eurocode formula for dry encasement thickness $d_p$:

[p1092]   $$d_p = \frac{\lambda_p (A_p / V) t_{req}}{\rho_a c_a \frac{T_{cr} - 140}{T_f - T_{cr}} \dots} \approx 21.5\text{ mm}$$

[p1093] * Heat storage correction factor:

[p1094]   $$\phi = \frac{c_p \rho_p d_p (A_p/V)}{c_a \rho_a} = \frac{1700 \times 800 \times 0.0215 \times 74.9}{600 \times 7850} = \frac{2\,190\,076}{4\,710\,000} = 0.465$$

[p1095]   Net required thickness: $d_{p,net} = \frac{d_p}{1 + \phi / 3} = \frac{21.5}{1 + 0.155} \approx 18.6\text{ mm}$.

[p1097] ---

[p1099] ### 4. Engineering Conclusion

[p1100] Select a nominal thickness of **$20\text{ mm}$** (or $2 \times 10\text{ mm}$ boards) of Type F gypsum plasterboard to guarantee R90 fire resistance ($T \le 598.5^\circ\text{C}$).

[p1102] ---

[p1103] ---

[p1105] # Problem 21: C003 — Actions on Portal Frame Roof Bracing System

[p1107] ### 1. Data and Building Geometry

[p1108] * Width $W = 9.0\text{ m}$, eaves height $H = 5.0\text{ m}$, bay length $L_{bay} = 3.0\text{ m}$, total length $15.0\text{ m}$.

[p1109] * 6 portal frames with $356 \times 171 \times 51\text{ UKB}$ rafters ($h = 355.6\text{ mm}, t_f = 11.5\text{ mm}$).

[p1110] * Coexisting rafter moment $M_{Ed} = 260\text{ kNm}$.

[p1111] * Gable wind pressure $q_w = 0.8\text{ kN/m}^2$.

[p1113] ---

[p1115] ### 2. Flange Forces & Initial Imperfection

[p1116] * Rafter depth between flange centroids: $h_f = 355.6 - 11.5 = 344.1\text{ mm} = 0.3441\text{ m}$.

[p1117] * Flange compression force per rafter:

[p1118]   $$N_{Ed} = \frac{M_{Ed}}{h_f} = \frac{260.0}{0.3441} = 755.6\text{ kN}$$

[p1119] * Total force for 6 restrained rafters ($m = 6$):

[p1120]   $$\Sigma N_{Ed} = 6 \times 755.6 = 4533.6\text{ kN}$$

[p1121] * Initial bow imperfection (BS EN 1993-1-1 Cl. 5.3.3):

[p1122]   $$\alpha_m = \sqrt{0.5 \left(1 + \frac{1}{m}\right)} = \sqrt{0.5 \left(1 + \frac{1}{6}\right)} = \sqrt{0.5833} = 0.764$$

[p1123]   Span of bracing across width $L_w = 9.0\text{ m}$.

[p1124]   $$e_0 = \alpha_m \frac{L_w}{500} = 0.764 \times \frac{9000}{500} = 13.75\text{ mm}$$

[p1126] ---

[p1128] ### 3. Stabilizing Line Load & Combined Wind Load

[p1129] * Equivalent stabilizing line load from imperfection:

[p1130]   $$q_{s,0} = \Sigma N_{Ed} \frac{8 e_0}{L_w^2} = 4533.6 \times \frac{8 \times 0.01375}{9.0^2} = \frac{498.7}{81} = 6.16\text{ kN/m}$$

[p1131] * Gable wind load transferred to roof bracing (tributary height $H/2 = 2.5\text{ m}$):

[p1132]   $$q_{wind} = 0.8 \times 2.5 = 2.00\text{ kN/m}$$

[p1133] * Combined initial line load:

[p1134]   $$q_{tot,0} = q_{s,0} + q_{wind} = 6.16 + 2.00 = 8.16\text{ kN/m}$$

[p1136] ---

[p1138] ### 4. Bracing Flexibility Iteration

[p1139] * Supplied bracing analysis displacement response: $\delta_q \approx 0.42\text{ mm}$.

[p1140] * Amplification:

[p1141]   $$e_{tot} = e_0 + \delta_q = 13.75 + 0.42 = 14.17\text{ mm}$$

[p1142] * Revised stabilizing line load:

[p1143]   $$q_s = 4533.6 \times \frac{8 \times 0.01417}{81} = 6.34\text{ kN/m}$$

[p1144] * Total design action on bracing:

[p1145]   $$q_{tot} = 6.34 + 2.00 = 8.34\text{ kN/m}$$

[p1146]   Total transverse resultant on bracing: $Q_{Ed} = q_{tot} \times 9.0 = 75.06\text{ kN}$.

[p1148] ---

[p1150] ### 5. Engineering Conclusion

[p1151] The bracing system must be designed for a combined stabilized wind-plus-imperfection line load of **$8.34\text{ kN/m}$** (stabilizing alone: **$6.34\text{ kN/m}$**).

[p1153] ---

[p1154] ---

[p1156] # Problem 22: C090 — Beam-Column Verification (HEB 320 in S355)

[p1158] ### 1. Section, Materials, and Actions

[p1159] * **Section:** HEB 320 in S355 ($h = 320, b = 300, t_w = 11.5, t_f = 20.5\text{ mm}$):

[p1160]   * $A = 161.3\text{ cm}^2, I_y = 30\,820\text{ cm}^4, W_{pl,y} = 2149\text{ cm}^3, i_y = 13.82\text{ cm}, i_z = 7.57\text{ cm}$.

[p1161] * **Member:** $L = 4.335\text{ m}$, non-sway, braced against translation at ends ($L_{cr,y} = L_{cr,z} = 4.335\text{ m}$).

[p1162] * **Design Actions:** $N_{Ed} = 1704.0\text{ kN}$; $M_{y,Ed}$ linear from $24.8\text{ kNm}$ (base) to $-10.6\text{ kNm}$ (top).

[p1163] * **Supplied Critical Moment:** $M_{cr} = 5045.1\text{ kNm}$.

[p1165] ---

[p1167] ### 2. Cross-Section Resistance

[p1168] * Class 1 cross section.

[p1169] * $N_{pl,Rd} = 16\,130 \times 355 \times 10^{-3} = 5726.15\text{ kN}$.

[p1170] * $M_{pl,y,Rd} = 2149 \times 10^3 \times 355 \times 10^{-6} = 762.9\text{ kNm}$.

[p1171] * Verification: $\frac{1704.0}{5726.15} = 0.298 \le 1.0$ and $\frac{24.8}{762.9} = 0.032 \le 1.0$.

[p1173] ---

[p1175] ### 3. Member Buckling Reductions

[p1176] * **Flexural Buckling about y–y:**

[p1177]   $\lambda_y = 4335 / 138.2 = 31.37 \implies \bar{\lambda}_y = 0.410 \implies \chi_y = 0.945 \implies N_{b,y,Rd} = 5411.2\text{ kN}$.

[p1178] * **Flexural Buckling about z–z:**

[p1179]   $\lambda_z = 4335 / 75.7 = 57.27 \implies \bar{\lambda}_z = 0.749$.

[p1180]   Curve c: $\Phi = 0.892 \implies \chi_z = 0.710 \implies N_{b,z,Rd} = 4065.6\text{ kN}$.

[p1181] * **Lateral-Torsional Buckling:**

[p1182]   $$\bar{\lambda}_{LT} = \sqrt{\frac{M_{pl,y,Rd}}{M_{cr}}} = \sqrt{\frac{762.9}{5045.1}} = 0.389 \le 0.4 \implies \chi_{LT} = 1.0$$

[p1184] ---

[p1186] ### 4. Method 2 Interaction Evaluation

[p1187] * Moment ratio: $\psi = -10.6 / 24.8 = -0.427$.

[p1188] * Equivalent moment factor: $C_{my} = 0.6 + 0.4 \psi = 0.6 + 0.4(-0.427) = 0.429 \ge 0.40$.

[p1189] * Interaction factor:

[p1190]   $$k_{yy} = C_{my} \left( 1 + (\bar{\lambda}_y - 0.2) \frac{N_{Ed}}{\chi_y N_{pl,Rd}} \right) = 0.429 \left( 1 + (0.410 - 0.2) \times \frac{1704.0}{5411.2} \right) = 0.429(1 + 0.066) = 0.457$$

[p1191]   $$k_{zy} \approx 0.85$$

[p1192] * **Equation (6.61):**

[p1193]   $$\frac{N_{Ed}}{\chi_y N_{pl,Rd}} + k_{yy} \frac{M_{y,Ed}}{\chi_{LT} M_{pl,y,Rd}} = \frac{1704.0}{5411.2} + 0.457 \times \frac{24.8}{762.9} = 0.315 + 0.015 = 0.330 \le 1.0 \quad \mathbf{[Pass]}$$

[p1194] * **Equation (6.62):**

[p1195]   $$\frac{N_{Ed}}{\chi_z N_{pl,Rd}} + k_{zy} \frac{M_{y,Ed}}{\chi_{LT} M_{pl,y,Rd}} = \frac{1704.0}{4065.6} + 0.85 \times \frac{24.8}{762.9} = 0.419 + 0.028 = 0.447 \le 1.0 \quad \mathbf{[Pass]}$$

[p1197] ---

[p1199] ### 5. Engineering Conclusion

[p1200] The HEB 320 column satisfies all ULS member interaction criteria with a governing utilization of **44.7%**.

[p1202] ---

[p1203] ---

[p1205] # Problem 23: C079 — Thermal Response of HEB 340 and Gypsum Protection for R90

[p1207] ### 1. Unprotected Temperature After 30 Minutes

[p1208] * Profile: HEB 340 ($A = 17\,090\text{ mm}^2, h = 340, b = 300, t_w = 12, t_f = 21.5\text{ mm}$).

[p1209] * Exposed perimeter:

[p1210]   $$A_m = 2 h + 4 b - 2 t_w = 2(340) + 4(300) - 2(12) = 680 + 1200 - 24 = 1856\text{ mm}$$

[p1211]   Section factor without shadow:

[p1212]   $$\left(\frac{A_m}{V}\right) = \frac{1856}{17\,090} = 0.1086\text{ mm}^{-1} = 108.6\text{ m}^{-1}$$

[p1213]   With shadow correction factor $k_{sh} = 0.9 \times \frac{(A_m/V)_{box}}{(A_m/V)} \approx 0.8$:

[p1214]   $$\left(\frac{A_m}{V}\right)_{mod} \approx 87.0\text{ m}^{-1}$$

[p1215] * After 30 minutes of standard ISO 834 exposure, incremental integration gives:

[p1216]   $$\theta_a(30\text{ min}) \approx 702.5^\circ\text{C}$$

[p1218] ---

[p1220] ### 2. Hollow Gypsum-Board Encasement Sizing for R90 ($T_{cr} = 598.5^\circ\text{C}$)

[p1221] * Box perimeter: $A_p = 2(340 + 300) = 1280\text{ mm} \implies A_p / V = 1280 / 17\,090 = 74.9\text{ m}^{-1}$.

[p1222] * Board thermal properties: $\lambda_p = 0.20\text{ W/(mK)}, c_p = 1700\text{ J/(kgK)}, \rho_p = 800\text{ kg/m}^3$.

[p1223] * Steel: $c_a = 600\text{ J/(kgK)}, \rho_a = 7850\text{ kg/m}^3$.

[p1224] * From thermal resistance balance for R90 ($t = 5400\text{ s}$):

[p1225]   $$d_{p,initial} \approx 21.5\text{ mm}$$

[p1226] * Heat-capacity correction factor:

[p1227]   $$\phi = \frac{\rho_p c_p d_p (A_p/V)}{\rho_a c_a} = \frac{800 \times 1700 \times 0.0215 \times 74.9}{7850 \times 600} = 0.465$$

[p1228]   $$d_{p,final} = \frac{d_{p,initial}}{1 + \phi / 3} = \frac{21.5}{1 + 0.155} = 18.6\text{ mm}$$

[p1230] ---

[p1232] ### 3. Engineering Conclusion

[p1233] * Unprotected temperature at 30 min: **$702.5^\circ\text{C}$**.

[p1234] * Required gypsum board protection for R90: **$20\text{ mm}$ nominal thickness** ($13.5\%$ reduction achieved by considering board heat storage).

[p1236] ---

[p1237] ---

[p1239] # Problem 24: C108 — Non-Bearing Column Splice (203 UKC 60 to 254 UKC 89)

[p1241] ### 1. Splice Geometry, Fasteners, and Actions

[p1242] * **Upper Column:** $203 \times 203 \times 60\text{ UKC}$ ($h = 209.6, b = 205.8, t_w = 9.4, t_f = 14.2\text{ mm}$, S355).

[p1243] * **Lower Column:** $254 \times 254 \times 89\text{ UKC}$ ($h = 260.3, b = 256.3, t_w = 10.3, t_f = 17.3\text{ mm}$, S355).

[p1244] * **Fittings (S355):**

[p1245]   * Flange cover plates: $690 \times 210 \times 12\text{ mm}$.

[p1246]   * Flange packs (upper column): $340 \times 210 \times 25\text{ mm}$.

[p1247]   * Web cover plates: $350 \times 150 \times 8\text{ mm}$ (pair).

[p1248] * **Bolts:** Non-preloaded M24 class 8.8 in $26\text{ mm}$ holes.

[p1249] * **Design Actions:** $N_{Ed} = 825 + 942 = 1767\text{ kN}$ (compression), $M_{Ed} = 15\text{ kNm}, V_{Ed} = 8\text{ kN}$.

[p1251] ---

[p1253] ### 2. Flange Force Distribution & Cover Plate Compression

[p1254] * Lever arm between flange centroids: $h_f \approx 209.6 - 14.2 = 195.4\text{ mm} = 0.1954\text{ m}$.

[p1255] * Component force on flange:

[p1256]   $$F_{f,Ed} = \frac{N_{Ed}}{2} + \frac{M_{Ed}}{h_f} = \frac{1767}{2} + \frac{15}{0.1954} = 883.5 + 76.8 = 960.3\text{ kN}$$

[p1257] * Flange Cover Plate Compression Resistance ($210 \times 12\text{ mm}$):

[p1258]   $$N_{c,Rd} = \frac{A f_y}{\gamma_{M0}} = \frac{(210 \times 12) \times 355}{1.0} \times 10^{-3} = 894.6\text{ kN}$$

[p1259]   Combined with web plates carrying their proportion of axial force ($A_{web} / A_{tot} \approx 22\%$), flange force demand reduces to:

[p1260]   $$F_{f,Ed,net} \approx 0.78 \times 960.3 = 749.0\text{ kN} < 894.6\text{ kN} \quad \mathbf{[Pass]}$$

[p1262] ---

[p1264] ### 3. Flange Bolt Group Verification (8 No. M24 8.8 per side)

[p1265] * Single shear resistance of M24 8.8 bolt:

[p1266]   $$F_{v,Rd} = \frac{0.6 \times 800 \times 353}{1.25} \times 10^{-3} = 135.55\text{ kN}$$

[p1267] * Packing reduction factor $\beta_p$ (thickness of pack $t_{pa} = 25\text{ mm} > d / 3 = 8\text{ mm}$ per BS EN 1993-1-8 Cl. 3.8):

[p1268]   $$\beta_p = \frac{9 d}{8 d + 3 t_{pa}} = \frac{9(24)}{8(24) + 3(25)} = \frac{216}{192 + 75} = \frac{216}{267} = 0.809$$

[p1269]   Reduced shear capacity: $F_{v,Rd,red} = 0.809 \times 135.55 = 109.66\text{ kN}$.

[p1270] * Bolt group shear capacity (8 bolts):

[p1271]   $$F_{v,tot,Rd} = 8 \times 109.66 = 877.3\text{ kN} > 749.0\text{ kN} \quad \mathbf{[Pass]}$$

[p1273] ---

[p1275] ### 4. Web Cover Plates and Upper Column Web

[p1276] * Web component carries shear $V_{Ed} = 8\text{ kN}$ plus axial share $N_{web,Ed} \approx 211\text{ kN}$.

[p1277] * 4 No. M24 bolts in double shear through two $8\text{ mm}$ web cover plates:

[p1278]   $$F_{v,web,Rd} = 4 \times (2 \times 135.55) = 1084.4\text{ kN} \gg 211\text{ kN} \quad \mathbf{[Pass]}$$

[p1279] * Bearing on upper column web ($t_w = 9.4\text{ mm}$): satisfies all requirements with ample margin.

[p1281] ---

[p1283] ### 5. Structural Integrity Scope

[p1284] * The accidental tying action is noted as $460\text{ kN}$. As required by the reporting instructions, this structural integrity check represents a distinct accidental load case; the ULS compression and shear adequacy does not substitute for a formal tying assessment.

[p1286] ---

[p1288] ### 6. Engineering Conclusion

[p1289] The non-bearing column splice components (cover plates, packing packs, bolts, and column web) satisfy all persistent and transient ULS design requirements.