[p6] Task 31 — C017: Beam-to-Column Tying (Partial-Depth End Plate)

[p7] 

[p8] Verification Route

[p9] Check a partial-depth flexible end plate connection for a tying force of 175 kN to SCI P358 / BS EN 1993-1-8. The beam (406 × 178 × 74 UKB) is connected to the column web (305 × 305 × 137 UKC) via 4 bolt rows of M20 Grade 8.8 bolts. Checks: bolt tension, end plate bending (T-stub), weld resistance.

[p10] 

[p11] Design Data

[p12] Parameter

[p13] Value

[p14] Beam

[p15] 406 × 178 × 74 UKB, S275

[p16] Column

[p17] 305 × 305 × 137 UKC, S275

[p18] Tying force

[p19] 175 kN

[p20] Bolts

[p21] M20 Grade 8.8, 90 mm cross-centres

[p22] End plate

[p23] 150 × 10 mm (partial depth)

[p24] Welds

[p25] 6 mm leg fillet to beam web

[p26] Bolt rows

[p27] 4, spaced at 70 mm

[p28] No washers

[p29] Conservative assumption

[p30] 

[p31] Bolt and Material Properties

[p32] M20 Grade 8.8: A_s = 245 mm², f_ub = 800 N/mm²

[p33] F_t,Rd = 0.9 × f_ub × A_s / γ_M2

[p34]      = 0.9 × 800 × 245 / (1.25 × 10³) = 141.1 kN per bolt

[p35] 

[p36] End plate: S275, t_p = 10 mm, f_y,p = 275 N/mm²

[p37] 

[p38] Check 1: Bolt Tension Resistance

[p39] Total bolt tension (all 8 bolts resisting tying force):

[p40] n_bolts = 4 rows × 2 bolts/row = 8 bolts

[p41] F_t,Ed per bolt = 175/8 = 21.9 kN

[p42] 

[p43] F_t,Rd = 141.1 kN per bolt

[p44] Unity = 21.9/141.1 = 0.155  ✓

[p45] 

[p46] Check 2: End Plate Bending (T-Stub Model)

[p47] BS EN 1993-1-8, Table 6.2: T-stub model for end plate in bending under tying (axial tension). Bolt gauge p = 90 mm, end plate width = 150 mm, no washers.

[p48] m = (p - t_w - 2×0.8×s_w) / 2

[p49]   = (90 - 9.5 - 2×0.8×6) / 2 = (90 - 9.5 - 9.6)/2 = 35.45 mm

[p50] where t_w = 9.5 mm (beam web), s_w = 6 mm (weld leg)

[p51] 

[p52] e = (150 - 90)/2 = 30 mm

[p53] n = min(e, 1.25m) = min(30, 44.3) = 30 mm

[p54] 

[p55] l_eff (per bolt row, non-circular): 2m + 0.625e + ... 

[p56] For end plate: l_eff = min(2πm, αm) per bolt row

[p57] 2πm = 2π × 35.45 = 222.8 mm

[p58] 

[p59] Conservative: l_eff = p₁ = 70 mm (bolt pitch) per row

[p60] (governs for inner rows)

[p61] 

[p62] Mode 1 (plate yielding):

[p63] M_pl,Rd = 0.25 × l_eff × t_p² × f_y / γ_M0

[p64]        = 0.25 × 70 × 10² × 275/10³ = 48.1 kN.mm/mm × ... 

[p65] 

[p66] For complete yielding (Mode 1):

[p67] F_T,1,Rd = 4 × M_pl,Rd / m per bolt row

[p68]         = 4 × (0.25 × 70 × 100 × 275)/(35.45 × 10³)

[p69]         = 4 × 481,250/(35450) = 54.3 kN per bolt row

[p70] 

[p71] Mode 2 (bolt failure + plate yielding):

[p72] F_T,2,Rd = (2 M_pl,Rd + n × ΣF_t,Rd) / (m + n)

[p73]         = (2×481.25 + 30 × 2×141.1)/(35.45 + 30)

[p74]         = (962.5 + 8466)/(65.45) = 143.9 kN per bolt row

[p75] 

[p76] Mode 3 (bolt failure):

[p77] F_T,3,Rd = Σ F_t,Rd = 2 × 141.1 = 282.2 kN per bolt row

[p78] 

[p79] F_T,Rd = min(54.3, 143.9, 282.2) = 54.3 kN (Mode 1 governs)

[p80] 

[p81] Total tying resistance = 4 × 54.3 = 217.2 kN

[p82] Unity = 175/217.2 = 0.806  ✓

[p83] 

[p84] Check 3: Weld Resistance (Tying)

[p85] 6 mm leg fillet weld, both sides of beam web.

[p86] a = 0.7 × 6 = 4.2 mm (throat)

[p87] f_vw,d = f_u/(√3 × β_w × γ_M2)

[p88]       = 430/(√3 × 0.85 × 1.25) = 430/1.839 = 233.8 N/mm²

[p89] 

[p90] Total weld length (both sides of web, plate depth):

[p91] Plate depth = 50 + 3×70 + 40 = 300 mm

[p92] Effective length = 300 - 2×6 = 288 mm per side

[p93] Total = 2 × 288 = 576 mm

[p94] 

[p95] F_w,Rd = a × l × f_vw,d = 4.2 × 576 × 233.8/10³ = 565.8 kN

[p96] Unity = 175/565.8 = 0.309  ✓

[p97] 

[p98] Summary

[p99] Check

[p100] Resistance (kN)

[p101] Applied (kN)

[p102] Unity

[p103] Bolt tension

[p104] 8 × 141.1 = 1129

[p105] 175

[p106] 0.155

[p107] End plate T-stub

[p108] 217.2

[p109] 175

[p110] 0.806

[p111] Web weld

[p112] 565.8

[p113] 175

[p114] 0.309

[p115] 

[p116] Conclusion

[p117] The partial-depth end plate connection is ADEQUATE for the 175 kN tying force.

[p118] Governing check: end plate bending (T-stub Mode 1) at 0.806 utilisation. The thin 10 mm end plate yields before the bolts can develop their full tension capacity. Bolt tension is very low at 0.155 utilisation.

[p119] 