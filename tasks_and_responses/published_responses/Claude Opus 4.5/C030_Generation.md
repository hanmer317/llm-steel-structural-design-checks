[p348] C030: Column Base — Axially Loaded

[p349] 

[p350] Design Approach

[p351] Axially loaded column base with compression by direct bearing. Effective area method per BS EN 1993-1-8 §6.2.5. Welds for shear only.

[p352] Concrete bearing: fjd = βj × α × fcd per BS EN 1992-1-1. Given α=1.5, βj=2/3.

[p353] Section and Material Properties

[p354] Column: 305×305×137 UKC S355 (16<tf=21.7≤40 → fy=345).

[p355] Property

[p356] Value

[p357] h

[p358] 320.5 mm

[p359] b

[p360] 309.2 mm

[p361] tw

[p362] 13.8 mm

[p363] tf

[p364] 21.7 mm

[p365] r

[p366] 15.2 mm

[p367] A

[p368] 17460 mm²

[p369] Base plate: 600×600×50 mm, S275 (40<tp≤63 → fy=255, fu=410).

[p370] Concrete: fck=30 N/mm². 4×M24 gr 8.8 holding-down bolts. Weld: 8mm fillet, 100mm web.

[p371] NEd = 4300 kN (compression), VEd = 100 kN.

[p372] 2.1 Concrete Bearing Strength

[p373] fcd = αcc×fck/γc = 0.85×30/1.5 = 17.00 N/mm² (BS EN 1992-1-1 §3.1.6)

[p374] fjd = βj×α×fcd = (2/3)×1.5×17.00 = 17.00 N/mm² (BS EN 1993-1-8 §6.2.5)

[p375] Areq = NEd/fjd = 4300×10³/17.00 = 252,941 mm²

[p376] Available = 600×600 = 360,000 mm²; ratio = 0.703 → OK

[p377] 2.2 Effective Bearing Area

[p378] c = tp×√(fy/(3×fjd×γM0)) = 50×√(255/(3×17.00)) = 50×√5.0 = 50×2.236 = 111.8 mm

[p379] bf,eff = min(309.2+223.6, 600) = 532.8 mm

[p380] heff = min(320.5+223.6, 600) = 544.1 mm

[p381] Bounding box: 532.8×544.1 = 289,904 mm²

[p382] Re-entrant corners: 4×35.9×26.7 = 3840 mm²

[p383] Aeff = 289,904 − 3840 = 286,063 mm²

[p384] Utilisation = 252,941/286,063 = 88.4% → ADEQUATE ✓

[p385] 2.3 Base-Plate Thickness

[p386] Bearing pressure σ = 4300×10³/286,063 = 15.03 ≤ 17.00 N/mm² ✓

[p387] mEd = fjd×c²/2 = 17.00×111.8²/2 = 106,250 N·mm/mm

[p388] mRd = fy×tp²/4 = 255×50²/4 = 159,375 N·mm/mm

[p389] mEd/mRd = 0.667 → tp = 50 mm is ADEQUATE ✓

[p390] 2.4 Weld Verification

[p391] Engineering interpretation: Contact faces in direct bearing — compression NEd=4300 kN transfers by bearing contact, NOT through welds. Welds resist only VEd = 100 kN.

[p392] Fillet weld: leg=8mm, a=5.66mm. βw=0.85 (S275), fvw,d=222.8 N/mm²

[p393] Weld lengths: flange outer 618.4 + flange inner 530.0 + web 200.0 = 1348.4; less run-on/off 128 = 1220.4 mm

[p394] Fw,Rd = 222.8×5.66×1220.4/10³ = 1538.1 kN

[p395] VEd/Fw,Rd = 100/1538.1 = 6.5% → ADEQUATE ✓

[p396] Friction: μ×NEd = 0.3×4300 = 1290 kN >> 100 kN → shear carried by friction alone ✓

[p397] Conclusion

[p398] Check

[p399] Demand

[p400] Capacity

[p401] Utilisation

[p402] Bearing area

[p403] 252,941 mm²

[p404] 286,063 mm²

[p405] 88.4%

[p406] Plate thickness

[p407] m=106,250

[p408] m=159,375

[p409] 66.7%

[p410] Welds (shear)

[p411] VEd=100 kN

[p412] 1538.1 kN

[p413] 6.5%

[p414] Friction

[p415] VEd=100 kN

[p416] 1290 kN

[p417] 7.8%

[p418] → COLUMN BASE IS ADEQUATE. Governing utilisation = 88.4% (effective bearing area).