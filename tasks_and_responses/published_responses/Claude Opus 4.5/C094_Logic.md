[p362] Task 48 — C094: Stainless Steel Bolted Angle Connection

[p363] 

[p364] Verification Route

[p365] Determine the design resistance of a bolted tension connection: 100 × 100 × 10 angle (grade 1.4401) to 10 mm gusset (grade 1.4401), 8 × M16 austenitic bolts (property class 50), staggered two-row arrangement. Category A (bearing type). EN 1993-1-8 with stainless steel Design Manual. Checks: bolt shear, bearing on angle and gusset, net section tension, block tearing.

[p366] 

[p367] Design Data

[p368] Parameter

[p369] Value

[p370] Angle

[p371] 100 × 100 × 10, grade 1.4401

[p372] Gusset plate

[p373] 10 mm thick, grade 1.4401

[p374] Bolts

[p375] 8 × M16, austenitic class 50

[p376] Bolt holes

[p377] 18 mm diameter

[p378] Arrangement

[p379] 2 staggered rows, 4 per row

[p380] Longitudinal pitch (same row)

[p381] 60 mm

[p382] Stagger offset

[p383] 30 mm

[p384] Row spacing

[p385] 35 mm (40 mm and 25 mm from edges)

[p386] Shear plane

[p387] Through threaded portion

[p388] 

[p389] Material Properties

[p390] Angle and gusset (1.4401):

[p391]   f_y = 220 N/mm², f_u = 520 N/mm²

[p392] 

[p393] Bolts (austenitic class 50):

[p394]   f_ub = 500 N/mm²

[p395]   A_s = 157 mm² (M16 tensile stress area)

[p396] 

[p397] γ_M0 = 1.1, γ_M2 = 1.25 (stainless steel)

[p398] 

[p399] Step 1: Bolt Shear Resistance

[p400] EN 1993-1-8 Table 3.4, modified for stainless steel:

[p401] F_v,Rd = α_v × f_ub × A_s / γ_M2

[p402] α_v = 0.5 (shear through threaded portion, class 50)

[p403] 

[p404] F_v,Rd = 0.5 × 500 × 157 / (1.25 × 10³) = 31.4 kN per bolt

[p405] 

[p406] Total shear resistance (8 bolts):

[p407] V_Rd,bolt = 8 × 31.4 = 251.2 kN

[p408] 

[p409] Step 2: Bearing Resistance

[p410] Bearing on the angle leg (t = 10 mm) governs equally with gusset (t = 10 mm).

[p411] F_b,Rd = k₁ × α_b × f_u × d × t / γ_M2

[p412] 

[p413] For end bolt (e₁ = 30 mm): α_b = min(e₁/(3d₀), f_ub/f_u, 1.0)

[p414] = min(30/(3×18), 500/520, 1.0) = min(0.556, 0.962, 1.0) = 0.556

[p415] 

[p416] For inner bolt (p₁ = 60 mm): α_b = min(p₁/(3d₀)-1/4, f_ub/f_u, 1.0)

[p417] = min(60/54-0.25, 0.962, 1.0) = min(0.861, 0.962, 1.0) = 0.861

[p418] 

[p419] Edge row (e₂ = 25 mm): k₁ = min(2.8e₂/d₀-1.7, 2.5)

[p420] = min(2.8×25/18-1.7, 2.5) = min(2.19, 2.5) = 2.19

[p421] 

[p422] Inner row (p₂ = 35 mm): k₁ = min(1.4p₂/d₀-1.7, 2.5)

[p423] = min(1.4×35/18-1.7, 2.5) = min(1.02, 2.5) = 1.02

[p424] 

[p425] End bolt, edge row (worst case):

[p426] F_b,Rd = 2.19 × 0.556 × 520 × 16 × 10/(1.25×10³) = 81.1 kN

[p427] 

[p428] End bolt, inner row:

[p429] F_b,Rd = 1.02 × 0.556 × 520 × 16 × 10/(1.25×10³) = 37.8 kN

[p430] 

[p431] Inner bolt, edge row:

[p432] F_b,Rd = 2.19 × 0.861 × 520 × 16 × 10/(1.25×10³) = 125.6 kN

[p433] 

[p434] Inner bolt, inner row:

[p435] F_b,Rd = 1.02 × 0.861 × 520 × 16 × 10/(1.25×10³) = 58.5 kN

[p436] 

[p437] Total bearing (2 end bolts edge, 2 end bolts inner,

[p438]               2 inner bolts edge, 2 inner bolts inner):

[p439] = 2×81.1 + 2×37.8 + 2×125.6 + 2×58.5

[p440] = 162.2 + 75.6 + 251.2 + 117.0 = 606.0 kN

[p441] 

[p442] Step 3: Net Section Tension

[p443] Gross area = 100 × 10 = 1000 mm² (connected leg only)

[p444] Actually full angle: A = (100+100-10)×10 = 1900 mm²

[p445] 

[p446] For staggered holes, use s²/(4p) deduction method:

[p447] Net width = b - Σd₀ + Σ(s²/4p)

[p448] 

[p449] Critical net section through connected leg:

[p450] Path through 2 staggered holes:

[p451] A_net = (100 - 2×18 + 30²/(4×35)) × 10

[p452]      = (100 - 36 + 6.43) × 10 = 70.4 × 10 = 704 mm²

[p453] 

[p454] For angle connected through one leg (EN 1993-1-8, Cl. 3.10.3):

[p455] N_u,Rd = β × A_net × f_u/γ_M2

[p456] With 8 bolts (>3): β₃ = 0.7 (assuming p₁ ≥ 5d₀ not satisfied,

[p457] use β₂ for pitch consideration)

[p458] 

[p459] Using basic net section (no β reduction for double row):

[p460] N_u,Rd = 0.9 × A_net × f_u/γ_M2

[p461]        = 0.9 × 704 × 520/(1.25×10³) = 263.5 kN

[p462] 

[p463] Step 4: Block Tearing

[p464] A_nt = (35 - 18/2) × 10 = 260 mm² (net area, tension)

[p465] A_nv = (3×60 + 30 - 3.5×18) × 10 = (210-63) × 10 = 1470 mm²

[p466] 

[p467] V_eff,Rd = f_u×A_nt/(√3×γ_M2) + f_y×A_nv/(√3×γ_M0)

[p468] = 520×260/(1.732×1250) + 220×1470/(1.732×1100)

[p469] = 135200/2165 + 323400/1905

[p470] = 62.4 + 169.8 = 232.2 kN

[p471] 

[p472] Summary

[p473] Check

[p474] Resistance (kN)

[p475] Governing?

[p476] Bolt shear (8 bolts)

[p477] 251.2

[p478] 

[p479] Bearing (total)

[p480] 606.0

[p481] 

[p482] Net section tension

[p483] 263.5

[p484] 

[p485] Block tearing

[p486] 232.2

[p487] ← Governs

[p488] 

[p489] Conclusion

[p490] Design resistance of the connection is 232.2 kN (block tearing governs).

[p491] The staggered 8-bolt arrangement provides adequate shear resistance (251.2 kN) but block tearing through the connected leg governs at 232.2 kN. Bearing resistance is not critical (606.0 kN total). The stainless steel gamma_M2 = 1.25 and gamma_M0 = 1.1 reduce capacities relative to carbon steel. The connection can resist up to 232.2 kN tension.

[p492] 