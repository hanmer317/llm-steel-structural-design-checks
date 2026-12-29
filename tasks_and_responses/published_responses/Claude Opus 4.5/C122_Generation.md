[p51] C122 — Fin Plate Attachment Weld + Punching Hierarchy

[p52] C122 -- Fin Plate Attachment Weld and Punching Hierarchy

[p53] Design shear: V_Ed = 200.0 kN

[p54] Eccentricity (weld to load line): e = 50.0 mm

[p55] Fin plate: 220.0 × 10.0 mm, S275

[p56] Stiffener plate: 10.0 mm, S275

[p57] Supporting column: UC 203×203×86, S355

[p58] **Weld: leg = 8.0 mm, throat a = 5.6 mm, S275 matching**

[p59] **γM0 = 1.0, γM2 = 1.25**

[p60] 

[p61] 

[p62] 1. Weld Model and Nominal Actions

[p63] 

[p64] Model: Two parallel vertical fillet weld lines, one on each

[p65] fin-plate face, each 220.0 mm effective length.

[p66] Projections coincide in the in-plane model; each line carries

[p67] half the direct shear and half the moment.

[p68] 

[p69]   M_nom = V_Ed × e = 200.0 × 50.0 = 10000 kN·mm

[p70] 

[p71]   Per weld line:

[p72]     V = 200.0/2 = 100.0 kN

[p73]     M = 10000/2 = 5000 kN·mm

[p74] 

[p75]   Direct shear per mm: f_v = 100.0×10³/220.0 = 454.5 N/mm

[p76]   Moment stress per mm at extreme: f_m = 6×5000.0×10³/220.0² = 619.8 N/mm

[p77] 

[p78]   Resultant at weld end: f_R = √(454.5² + 619.8²) = 768.6 N/mm

[p79] 

[p80] 

[p81] 2. Weld Resistance

[p82] (SS EN 1993-1-8, Cl 4.5.3.3 — Simplified Method)

[p83] 

[p84]   fvw,d = fu/(√3×βw×γM2) = 430.0/(√3×0.85×1.25)

[p85]         = 430.0/1.8403 = 233.7 N/mm²

[p86] 

[p87]   Fw,Rd = fvw,d × a = 233.7 × 5.6 = 1308.5 N/mm

[p88] 

[p89]   f_R / Fw,Rd = 768.6 / 1308.5 = 58.7%

[p90]   Attachment weld: ADEQUATE (58.7%)

[p91] 

[p92]   (Average direct shear utilisation = 454.5/1308.5 = 34.7%)

[p93] 

[p94] 

[p95] 3. Supporting Plate Punching-Shear Hierarchy

[p96] (SS EN 1993-1-8, Table 7.13 / EN 1993-1-8 Cl 7.5 — Hollow section analogy)

[p97] 

[p98] Model: The 10mm stiffener plate is idealised as a hollow-section wall.

[p99] The 10mm fin plate meets that wall normally.

[p100] Both plates are S275.

[p101] 

[p102]   Fin plate gross shear area: Av = 220.0 × 10.0 = 2200 mm²

[p103]   Vpl,Rd (fin plate) = Av×fy/(√3×γM0) = 2200.0×275.0/(√3×1.0)

[p104]                      = 349.3 kN

[p105] 

[p106]   Weld footprint transverse dimension: b = t_fp + 2×a_leg = 10.0 + 2×8.0 = 26 mm

[p107]   Effective punching perimeter: p = 2×L_w + 2×b = 2×220.0 + 2×26 = 492 mm

[p108] 

[p109]   Vp,Rd = p×t_stiff×fy/(√3×γM0) = 492×10.0×275.0/(√3×1.0)

[p110]         = 781.2 kN

[p111] 

[p112] Hierarchy assessment:

[p113]   Punching shear of stiffener: Vp,Rd = 781.2 kN

[p114]   Fin plate gross shear: Vpl,Rd = 349.3 kN

[p115] 

[p116]   Vp,Rd = 781.2 kN ≥ Vpl,Rd = 349.3 kN

[p117]   Ratio Vp,Rd/Vpl,Rd = 2.24

[p118]   The fin plate will yield in gross shear before the stiffener

[p119]   punches through. The hierarchy is satisfied (ductile mechanism

[p120]   governs over brittle punching).

[p121]   Punching-shear hierarchy: SATISFIED

[p122] 

[p123]   V_Ed / Vpl,Rd = 200.0/349.3 = 57.3%

[p124]   V_Ed / Vp,Rd = 200.0/781.2 = 25.6%

[p125] 

[p126] 

[p127] 4. Summary

[p128] 

[p129] SUMMARY TABLE

[p130] Check                                                   Value  Status

[p131] • -------------------------------------------------  ----------  ---------------

[p132] Attachment weld (with eccentricity)                     58.7%  ADEQUATE

[p133] Punching-shear hierarchy                                    —  SATISFIED

[p134]   Fin plate gross shear utilisation                     57.3%  —

[p135]   Stiffener punching utilisation                        25.6%  —

[p136] 

[p137]   ALL CHECKS ADEQUATE (governing: Attachment weld at 58.7%)

[p138] 

[p139] REFERENCES

[p140] • SS EN 1993-1-1:2005 + Singapore NA: General rules

[p141] • SS EN 1993-1-8:2005 + Singapore NA: Design of joints

[p142] • SS EN 1993-1-8 Cl 4.5.3.3: Simplified weld method

[p143] • SS EN 1993-1-8 Table 4.1: Correlation factor βw

[p144] • SS EN 1993-1-8 Cl 7.5 / Table 7.13: Punching shear for plate connections

[p145] 