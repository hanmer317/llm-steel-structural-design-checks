[p45] C031 — Column Base: 305×305×283 UKC

[p46] Problem Definition

[p47] Check the column base for a 305×305×283 UKC S355 column centrally located on an 800×800×90 mm S275 base plate. Design forces: NEd = 9000 kN (compression), VEd = 115 kN (shear). Concrete fck = 30 N/mm², α = 1.5, βj = 2/3. M36 grade 8.8 holding-down bolts. 8 mm fillet welds with 150 mm web weld dimension. Contact faces in direct bearing.

[p48] Design Data

[p49] Column: 305×305×283 UKC S355

[p50] h = 365.3 mm, b = 322.2 mm, tw = 26.8 mm, tf = 44.1 mm, r = 15.2 mm

[p51] A = 36,000 mm²

[p52] fy = 335 N/mm² (BS EN 10025 Table 7, 40 < tf = 44.1 ≤ 63 mm)

[p53] Base plate: 800 × 800 × 90 mm, S275

[p54] fy = 235 N/mm² (80 < tp = 90 ≤ 100 mm), fu = 410 N/mm²

[p55] Partial factors (UK NA): γM0 = 1.0, γM2 = 1.25

[p56] 2.1 Required Bearing Area

[p57] Concrete bearing strength per BS EN 1993-1-8 §6.2.5:

[p58] fcd = αcc × fck / γc = 0.85 × 30 / 1.5 = 17.00 N/mm² (BS EN 1992-1-1, UK NA: αcc = 0.85)

[p59] fjd = βj × α × fcd = (2/3) × 1.5 × 17.00 = 17.00 N/mm²

[p60] Required bearing area:

[p61] Areq = NEd / fjd = 9,000 × 10³ / 17.00 = 529,412 mm²

[p62] Available plate area = 800 × 800 = 640,000 mm²

[p63] Areq / Aplate = 0.827 → OK

[p64] 2.2 Effective Bearing Area

[p65] Cantilever outstand per BS EN 1993-1-8 §6.2.5:

[p66] c = tp × √(fy / (3 × fjd × γM0)) = 90 × √(235 / (3 × 17.00 × 1.0)) = 90 × 2.1466 = 193.2 mm

[p67] Effective bounding rectangle:

[p68] bf,eff = min(322.2 + 2 × 193.2, 800) = min(708.6, 800) = 708.6 mm

[p69] hf,eff = min(365.3 + 2 × 193.2, 800) = min(751.7, 800) = 751.7 mm

[p70] Re-entrant corner check (I-section):

[p71] Gap width = (b − tw)/2 − c = (322.2 − 26.8)/2 − 193.2 = 147.7 − 193.2 = −45.5 mm (≤ 0)

[p72] Gap height = (h − 2tf)/2 − c = (365.3 − 88.2)/2 − 193.2 = 138.6 − 193.2 = −54.6 mm (≤ 0)

[p73] Both negative → re-entrant corners fully filled by cantilever extension.

[p74] Aeff = 708.6 × 751.7 − 4 × 0 = 532,634 mm²

[p75] Utilisation = 529,412 / 532,634 = 99.4% → ADEQUATE ✓

[p76] 2.3 Base-Plate Thickness

[p77] Bearing pressure: σ = 9,000 × 10³ / 532,634 = 16.90 N/mm² ≤ fjd = 17.00 ✓

[p78] Cantilever moment per unit width:

[p79] mEd = fjd × c² / 2 = 17.00 × 193.2² / 2 = 317,250 N·mm/mm

[p80] Plate moment resistance:

[p81] mRd = fy × tp² / (4 × γM0) = 235 × 90² / 4 = 475,875 N·mm/mm

[p82] Utilisation = 317,250 / 475,875 = 66.7% → ADEQUATE ✓

[p83] 2.4 Welds

[p84] Engineering interpretation: Contact faces in direct bearing — compression force NEd = 9000 kN transfers by direct bearing contact. Welds resist only the shear force VEd = 115 kN.

[p85] Weld properties: 8 mm fillet, a = 8/√2 = 5.66 mm

[p86] fvw,d = fu / (√3 × βw × γM2) = 410 / (√3 × 0.85 × 1.25) = 222.8 N/mm² (BS EN 1993-1-8 §4.5.3.3, βw = 0.85 for S275)

[p87] Weld lengths:

[p88] Flange outer: 2 × 322.2 = 644.4 mm

[p89] Flange inner: 4 × ((322.2 − 26.8)/2 − 15.2) = 4 × 132.5 = 530.0 mm

[p90] Web (2 × 150 mm): 300 mm

[p91] Gross total: 1,474.4 mm

[p92] Less run-on/off (16 ends × 16 mm): −256 mm

[p93] Net: 1,218.4 mm

[p94] Fw,Rd = 222.8 × 5.66 × 1,218.4 / 10³ = 1,535.5 kN

[p95] Utilisation = 115 / 1,535.5 = 7.5% → ADEQUATE ✓

[p96] Friction check: μ × NEd = 0.3 × 9000 = 2,700 kN >> 115 kN ✓

[p97] Conclusion

[p98] The column base is ADEQUATE. Governing utilisation is 99.4% (bearing area). The 90 mm base plate provides adequate bending resistance (66.7%) and the weld arrangement is satisfactory for shear transfer (7.5%).

[p99] ---

[p100] 